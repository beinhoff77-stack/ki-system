"""Test für ZD-S2 „Ab dem Setzen zählen“: tools/tests/zd_s2_einspielen.py, Migration 20261215_zd_s2_start_tag.sql, Pakete tools/tests/aus/zd_s2_*.sql.

Teil 1: Pakete auf dem Stand, eine do-Anweisung, kein DROP/DELETE, alte md5 = ZD-S1 Fassung 7 (live).
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten): Nachbau aus zd_s1_test + ZD-S1 eingespielt + zwei Ziele (wie live: Kind 1, Kind 2);
  Probelauf (rollt zurück, zeigt vorher/nachher); Einspielen; zweiter Lauf ändert nichts; Fälle: Starttag heute; 1, 2, mindest Lerntage nach Start;
  Mindestspanne „woche“; Landungen vor Start zählen nicht; Pause nach Start; Ändern ohne/mit Neubeginn; erreicht; Vorschau mit tempo_bisher;
  Konto/Übersicht unverändert verdrahtet; Abbruchfälle.
Aufruf: python3 -I tools/tests/zd_s2_test.py   (endet mit OK)
"""
import datetime as dt
import json
import re
import subprocess
import sys
import time
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import zd_s2_einspielen as E  # noqa: E402
import zd_s1_test as Z1T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j = Z1T.text, Z1T.j


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/zd_s2_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'zd_s2_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'zd_s2_einspielen.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'PROBELAUF bestanden' in probe and 'PROBELAUF' not in einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b', code)
        assert not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', code)
        assert code.strip().startswith('do $zd2$') and code.strip().endswith('end $zd2$;')
        assert "perform set_config('lock_timeout', '3s', true)" in code
    st = E.stand()
    for f in E.GEAENDERT:
        assert st[f][0] == E.ALT_LIVE[f] and st[f][0] in einsp and st[f][1] in einsp
    print('Teil 1 bestanden: Pakete auf dem Stand, alt = ZD-S1 Fassung 7 (live), eine do-Anweisung, kein DROP/DELETE')
    return probe, einsp


def setzen(pg, daten, fehler=None):
    return pg.sql(f"select api.schule_ziel_setzen('leiter', {E.sq(json.dumps(daten))}::jsonb);", fehler)


def grundzustand(pg):
    """Nachbau ZD-S1 + zwei Ziele, gesetzt „gestern“ (am zurückdatiert) – wie die zwei live vorhandenen Ziele."""
    Z1T.nachbau(pg)
    pg.paket((AUS / 'zd_s1_einspielen.sql').read_text(encoding='utf-8'))
    h = dt.date.fromisoformat(text(pg, 'select schule.kind_heute(1);'))
    setzen(pg, {'lernender_id': 1, 'zieldatum': (h + dt.timedelta(60)).isoformat(), 'bedingungen': [{'schulart': 'gym_by', 'klasse': 7, 'prozent': 100}]})
    setzen(pg, {'lernender_id': 2, 'zieldatum': (h + dt.timedelta(90)).isoformat(), 'tempo_art': 'lerntag',
                'bedingungen': [{'schulart': 'gym_by', 'klasse': 5, 'prozent': 100}, {'schulart': 'rs_by', 'klasse': 6, 'prozent': 50}]})
    pg.sql("update schule.ziel set am = am - interval '1 day' where status <> 'abgeloest';")
    return h


def katalog(pg):
    return text(pg, ' union all '.join(f"select coalesce((select md5(prosrc) from pg_proc where oid = to_regprocedure('{f}')), 'fehlt')" for f in E.GEAENDERT)
                + " union all select count(*)::text from information_schema.columns where table_schema = 'schule' and table_name = 'ziel' and column_name in ('start_tag', 'start_offen', 'start_offen_am', 'start_umfang');")


def kind8(pg, h, start_vor, lerntage_vor_start, lerntage_nach_start, landungen_vor=3, landungen_nach=None, tempo_art='lerntag'):
    """Kind 8: Ziel mit Starttag h - start_vor; Lerntage und eigene Landungen vor und nach dem Start gezielt angelegt."""
    pg.sql("update schule.ziel set status = 'abgeloest', abgeloest_am = now() where lernender_id = 8 and status <> 'abgeloest';")
    pg.sql("update schule.karte_stand set sitzt = false, landung_art = null, landung = null where lernender_id = 8;")
    pg.sql("update schule.lerntag set datum = datum - 10000 where lernender_id = 8;")   # alte Lerntage weit weg (Nachbau)
    start = h - dt.timedelta(start_vor)
    tage = [start - dt.timedelta(i + 1) for i in range(lerntage_vor_start)] + [start + dt.timedelta(i) for i in range(lerntage_nach_start)]
    for d in tage:
        pg.sql(f"insert into schule.lerntag (lernender_id, fach, datum, zeitzone) values (8, 'Mathematik', '{d}', 'Europe/Berlin');")
    lz = json.loads(text(pg, "select jsonb_agg(x->>'lernziel') from schule.einheit, jsonb_array_elements(inhalt->'etappen') x where id = 13;"))
    vor = [d for d in tage if d < start][:landungen_vor]
    nach = [d for d in tage if d >= start][: (landungen_nach if landungen_nach is not None else len(tage))]
    plan = [(x, d) for x, d in zip(lz, vor + nach)]
    for x, d in plan:
        pg.sql(f"""insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, landung_art, landung) values
                   (8, 13, '{x}', true, '{d} 10:00'::timestamp at time zone 'Europe/Berlin', 'direkt', jsonb_build_object('am', '{d} 10:00'::timestamp at time zone 'Europe/Berlin'))
                   on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = excluded.sitzt_am, landung_art = 'direkt', landung = excluded.landung;""")
    r = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'zieldatum': (h + dt.timedelta(40)).isoformat(), 'tempo_art': tempo_art,
              'bedingungen': [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 100}]})) + "::jsonb);")
    pg.sql(f"update schule.ziel set start_tag = '{start}', start_offen = null where lernender_id = 8 and status <> 'abgeloest';")
    return j(pg, 'select schule.ziel_pflegen(8);'), start, len([d for d in vor]), len(nach)


def faelle(pg, h):
    pg.sql("insert into schule.lernender (id, schulart, klasse) values (8, 'gym_by', 6) on conflict do nothing;")
    assert text(pg, "select (schule.thema_jahrgang(13)->>'gym_by')::int;") == '6'
    # Starttag heute (neues Ziel): neutral, keine Prognose, soll_ist 0
    z, start, nv, nn = kind8(pg, h, 0, 5, 0)
    z = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'zieldatum': (h + dt.timedelta(40)).isoformat(),
              'bedingungen': [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 100}]})) + "::jsonb);")['ziel']
    assert z['start_tag'] == h.isoformat() and z['lage'] == 'gestartet' and z['grund'] == 'seit_start_zu_wenig' and z['prognose_datum'] is None
    assert z['noetig_je_lerntag'] is not None and z['seit_start']['landungen'] == 0 and z['soll_ist']['ist_bis_heute'] == 0
    assert z['tempo']['landungen'] == 0, 'Landungen vor dem Start (5 Lerntage, 3 Landungen) zählen nicht'
    # 1, 2 Lerntage nach Start: gestartet; mindest (3): Prognose (lerntag)
    for n_nach, erwartet in ((1, 'gestartet'), (2, 'gestartet'), (3, None)):
        z, start, nv, nn = kind8(pg, h, 5, 4, n_nach)
        assert z['start_tag'] == start.isoformat() and z['seit_start']['lerntage'] == n_nach and z['seit_start']['landungen'] == nn, z['seit_start']
        assert z['prognosen']['lerntag']['tempo']['landungen'] == nn and z['prognosen']['lerntag']['tempo']['lerntage'] == n_nach, z['prognosen']['lerntag']['tempo']
        assert dt.date.fromisoformat(z['prognosen']['lerntag']['tempo']['von']) >= start
        if erwartet:
            assert z['lage'] == erwartet and z['prognose_datum'] is None, (n_nach, z['lage'], z['grund'])
        else:
            assert z['lage'] not in ('gestartet',) and z['prognose_datum'] is not None, (z['lage'], z['grund'])
    # Mindestspanne „woche“: 3 Lerntage, aber erst 3 Tage seit Start -> gestartet; 8 Tage seit Start -> Prognose
    z, start, nv, nn = kind8(pg, h, 2, 4, 3, tempo_art='woche')
    assert z['lage'] == 'gestartet' and z['prognosen']['woche']['grund'] == 'seit_start_zu_wenig' and z['prognosen']['lerntag']['prognose_datum'] is not None
    z, start, nv, nn = kind8(pg, h, 8, 4, 3, tempo_art='woche')
    assert z['prognosen']['woche']['prognose_datum'] is not None and dt.date.fromisoformat(z['prognosen']['woche']['tempo']['von']) == start
    assert z['prognosen']['woche']['tempo']['landungen'] == nn
    # nach Start keine Landung, aber genug Grundlage: hinterher (kein Tempo), nicht gestartet
    z, start, nv, nn = kind8(pg, h, 5, 4, 3, landungen_nach=0)
    assert z['lage'] == 'hinterher' and z['grund'] == 'keine_landung' and z['seit_start']['landungen'] == 0
    # Pause nach Start: weniger Tage ohne Pause seit Start und im Woche-Fenster
    z, start, nv, nn = kind8(pg, h, 10, 2, 4, tempo_art='woche')
    frei0 = z['seit_start']['tage_ohne_pause']
    pg.sql(f"insert into schule.pause (lernender_id, von, bis) values (8, '{start + dt.timedelta(1)}', '{start + dt.timedelta(3)}');")
    z2 = j(pg, 'select schule.ziel_pflegen(8);')
    assert z2['seit_start']['tage_ohne_pause'] == frei0 - 3 and z2['prognosen']['woche']['tempo']['tage_ohne_pause'] == frei0 - 3, (frei0, z2['seit_start'], z2['prognosen']['woche']['tempo'], z['prognosen']['woche']['tempo'])
    # Soll-Ist: start_offen bei der ersten Pflege festgehalten; ist = start_offen - offen
    so = int(text(pg, "select start_offen from schule.ziel where lernender_id = 8 and status <> 'abgeloest';"))
    assert z2['soll_ist']['start_offen'] == so and z2['soll_ist']['ist_bis_heute'] == so - z2['offene_etappen'] and z2['soll_ist']['soll_bis_heute'] is not None
    # Ändern ohne Neubeginn: Starttag bleibt; mit neu_zaehlen: Starttag heute, start_offen neu
    zid = z2['ziel_id']
    r = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'ziel_id': zid, 'zieldatum': (h + dt.timedelta(45)).isoformat()})) + "::jsonb);")
    assert r['neu_gezaehlt'] is False and r['ziel']['start_tag'] == start.isoformat() and r['ziel']['zieldatum'] == (h + dt.timedelta(45)).isoformat()
    pg.sql("select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'ziel_id': zid, 'neu_zaehlen': 'ja'})) + "::jsonb);", 'neu_zaehlen')
    r = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'ziel_id': zid, 'neu_zaehlen': True})) + "::jsonb);")
    assert r['neu_gezaehlt'] is True and r['ziel']['start_tag'] == h.isoformat() and r['ziel']['lage'] == 'gestartet' and r['ziel']['soll_ist']['ist_bis_heute'] == 0
    assert int(text(pg, f"select start_offen from schule.ziel where id = {zid};")) == r['ziel']['offene_etappen']
    v = j(pg, "select api.schule_ziel_lesen('leiter', '{\"lernender_id\": 8}');")['verlauf'][0]
    assert v['start_tag'] == h.isoformat() and v['start_offen'] == r['ziel']['offene_etappen']
    # Vorschau eines neuen Ziels: Start heute, neutral, tempo_bisher getrennt (aus der Vergangenheit, geht in nichts ein)
    z, start, nv, nn = kind8(pg, h, 5, 4, 3)
    vs = j(pg, "select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'zieldatum': (h + dt.timedelta(30)).isoformat(),
               'bedingungen': [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 100}]})) + "::jsonb);")
    assert vs['neu_gezaehlt'] is True and vs['ziel']['start_tag'] == h.isoformat() and vs['ziel']['lage'] == 'gestartet' and vs['ziel']['prognose_datum'] is None
    assert vs['tempo_bisher']['lerntag']['landungen'] == nv + nn and vs['tempo_bisher']['lerntag']['lerntage'] >= 7, vs['tempo_bisher']
    # Vorschau einer Änderung ohne Neubeginn = Rechnung des gespeicherten Ziels
    zid = z['ziel_id']
    va = j(pg, "select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'ziel_id': zid})) + "::jsonb);")['ziel']
    assert va['start_tag'] == start.isoformat() and va['lage'] == z['lage'] and va['prognose_datum'] == z['prognose_datum']
    # erreicht: Ziel mit 1 % ist sofort geschafft, unabhängig vom Start
    r = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'zieldatum': (h + dt.timedelta(10)).isoformat(),
              'bedingungen': [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 1}]})) + "::jsonb);")['ziel']
    assert r['lage'] == 'geschafft' and r['status'] == 'erreicht' and r['start_tag'] == h.isoformat()
    # abgelaufenes Ziel bleibt hinterher (keine_lerntage_mehr), auch kurz nach dem Start
    z, start, nv, nn = kind8(pg, h, 1, 0, 1)
    pg.sql(f"update schule.ziel set zieldatum = '{h - dt.timedelta(1)}' where lernender_id = 8 and status <> 'abgeloest';")
    z = j(pg, 'select schule.ziel_pflegen(8);')
    assert z['lage'] == 'hinterher' and z['grund'] == 'keine_lerntage_mehr'
    # Kind-Feld im Konto: neue Felder da, Lehrer-Felder weiterhin nicht
    k = j(pg, "select api.schule_konto('kind:8', '{\"lernender_id\": 8}');")['ziel']
    assert 'start_tag' in k and 'seit_start' in k and 'soll_ist' in k and 'prognosen' not in k
    print('Fälle bestanden: Start heute neutral; 1/2 Lerntage nach Start gestartet, ab mindest Prognose; Mindestspanne woche (7 Tage); Landungen vor Start '
          'zählen nicht; keine Landung trotz Grundlage -> hinterher; Pause nach Start; Ändern ohne/mit Neubeginn; Vorschau mit tempo_bisher; erreicht; abgelaufen')


def faelle_1337(pg, h):
    """Gegenprüfung 1337: drei Fälle (mit der Fassung vor dem Commit rot, jetzt grün). Liefert Liste der Fehlschläge (leer = grün)."""
    fehl = []
    pg.sql("insert into schule.lernender (id, schulart, klasse) values (8, 'gym_by', 6) on conflict do nothing;")
    b6 = [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 100}]
    lz = json.loads(text(pg, "select jsonb_agg(x->>'lernziel') from schule.einheit, jsonb_array_elements(inhalt->'etappen') x where id = 13;"))

    def neu_kind8():
        pg.sql("update schule.ziel set status = 'abgeloest', abgeloest_am = now() where lernender_id = 8 and status <> 'abgeloest';")
        pg.sql("update schule.karte_stand set sitzt = false, landung_art = null, landung = null where lernender_id = 8;")
        pg.sql("update schule.lerntag set datum = datum - 10000 where lernender_id = 8 and datum > '2000-01-01';")
        pg.sql("update schule.lernender set zeitzone = 'Europe/Berlin' where id = 8;")

    def landung(d, x):
        pg.sql(f"insert into schule.lerntag (lernender_id, fach, datum, zeitzone) values (8, 'Mathematik', '{d}', 'Europe/Berlin') on conflict do nothing;")
        pg.sql(f"""insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, landung_art, landung) values
                   (8, 13, '{x}', true, '{d} 10:00'::timestamp at time zone 'Europe/Berlin', 'direkt', jsonb_build_object('am', '{d} 10:00'::timestamp at time zone 'Europe/Berlin'))
                   on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = excluded.sitzt_am, landung_art = 'direkt', landung = excluded.landung;""")

    # Fall 1: Tempo lerntag, mindest_lerntage 1, eigene Landung am Setztag -> am Starttag neutral (gestartet), keine Prognose
    neu_kind8()
    landung(h, lz[0])
    z = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'zieldatum': (h + dt.timedelta(40)).isoformat(), 'bedingungen': b6,
              'tempo_art': 'lerntag', 'tempo_lerntage': 3, 'mindest_lerntage': 1})) + "::jsonb);")['ziel']
    if not (z['lage'] == 'gestartet' and z['prognose_datum'] is None and z['seit_start']['landungen'] == 1):
        fehl.append(f"Fall 1: lage {z['lage']}, prognose {z['prognose_datum']}")
    # Fall 2: Ziel seit 41 Tagen, drei Lerntage mit drei Landungen seit Start, Wochenfenster 1, letzte Woche ohne Versuch
    #         -> keine Startphase mehr: hinterher ohne Prognose (Grund keine_landung_im_fenster), nicht gestartet
    neu_kind8()
    start = h - dt.timedelta(41)
    for i in range(3):
        landung(start + dt.timedelta(i + 1), lz[i])
    pg.sql("select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'zieldatum': (h + dt.timedelta(40)).isoformat(), 'bedingungen': b6,
           'tempo_art': 'woche', 'tempo_wochen': 1, 'mindest_lerntage': 3})) + "::jsonb);")
    pg.sql(f"update schule.ziel set start_tag = '{start}' where lernender_id = 8 and status <> 'abgeloest';")
    z = j(pg, 'select schule.ziel_pflegen(8);')
    if not (z['lage'] == 'hinterher' and z['grund'] == 'keine_landung_im_fenster' and z['prognose_datum'] is None and z['seit_start']['landungen'] == 3):
        fehl.append(f"Fall 2: lage {z['lage']}, grund {z['grund']}")
    # ... und ohne jede Landung seit Start (genug Lerntage): hinterher / keine_landung bleibt
    pg.sql("update schule.karte_stand set sitzt = false where lernender_id = 8;")
    z = j(pg, 'select schule.ziel_pflegen(8);')
    if not (z['lage'] == 'hinterher' and z['grund'] == 'keine_landung'):
        fehl.append(f"Fall 2b: lage {z['lage']}, grund {z['grund']}")
    # Fall 3: Zeitzone nach Westen – gespeicherter Starttag liegt nach dem neuen Ortsdatum: unverändert ausgeben, Zeit davor leer
    neu_kind8()
    landung(h - dt.timedelta(1), lz[0])
    pg.sql("select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'zieldatum': (h + dt.timedelta(40)).isoformat(), 'bedingungen': b6})) + "::jsonb);")
    pg.sql(f"update schule.ziel set start_tag = '{h + dt.timedelta(1)}' where lernender_id = 8 and status <> 'abgeloest';")   # wie Ortsdatum 1 Tag zurück
    z = j(pg, 'select schule.ziel_pflegen(8);')
    if not (z['start_tag'] == (h + dt.timedelta(1)).isoformat() and z['seit_start'] == {'lerntage': 0, 'landungen': 0, 'tage_ohne_pause': 0}
            and z['lage'] == 'gestartet' and z['tempo']['landungen'] == 0):
        fehl.append(f"Fall 3: start {z['start_tag']}, seit_start {z['seit_start']}, lage {z['lage']}")
    return fehl


def faelle_1339(pg, h):
    """Gegenprüfung 1339: (1) Pause deckt alle Tage bis zum Zieldatum – am Starttag neutral, ab dem Tag danach hinterher; erreicht bleibt geschafft.
    (2) Umfang des Ziels wächst (neue Etappe) – Ist bleibt, Basis zieht mit. Liefert Liste der Fehlschläge (leer = grün)."""
    fehl = []
    b6 = [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 100}]
    pg.sql("update schule.ziel set status = 'abgeloest', abgeloest_am = now() where lernender_id = 8 and status <> 'abgeloest';")
    pg.sql("update schule.karte_stand set sitzt = false, landung_art = null, landung = null where lernender_id = 8;")
    pg.sql("delete from schule.pause where lernender_id = 8;")
    pg.sql("update schule.lernender set zeitzone = 'Europe/Berlin' where id = 8;")
    zd = h + dt.timedelta(5)
    pg.sql(f"insert into schule.pause (lernender_id, von, bis) values (8, '{h}', '{zd}');")
    z = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'zieldatum': zd.isoformat(), 'bedingungen': b6})) + "::jsonb);")['ziel']
    if not (z['lage'] == 'gestartet' and z['grund'] == 'seit_start_zu_wenig' and z['noetig_je_lerntag'] is None
            and z.get('keine_lerntage_bis_ziel') is True and z['prognose_datum'] is None):
        fehl.append(f"Pause am Starttag: lage {z['lage']}, grund {z['grund']}, nötig {z['noetig_je_lerntag']}, keine_lerntage_bis_ziel {z.get('keine_lerntage_bis_ziel')}")
    pg.sql(f"update schule.ziel set start_tag = '{h - dt.timedelta(1)}' where lernender_id = 8 and status <> 'abgeloest';")
    z = j(pg, 'select schule.ziel_pflegen(8);')
    if not (z['lage'] == 'hinterher' and z['grund'] == 'keine_lerntage_mehr' and z.get('keine_lerntage_bis_ziel') is True):
        fehl.append(f"Pause Tag nach Start: lage {z['lage']}, grund {z['grund']}")
    z = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'zieldatum': zd.isoformat(),
              'bedingungen': [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 1}]})) + "::jsonb);")['ziel']
    lz = json.loads(text(pg, "select jsonb_agg(x->>'lernziel') from schule.einheit, jsonb_array_elements(inhalt->'etappen') x where id = 13;"))
    if z['lage'] != 'geschafft' and z['status'] != 'erreicht':
        # 1 % braucht zwei Landungen (Etappen ÷ 100 aufgerundet): setzen und neu pflegen
        for x in lz[:2]:
          pg.sql(f"""insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, landung_art, landung) values
                   (8, 13, '{x}', true, now(), 'direkt', jsonb_build_object('am', now()))
                   on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = excluded.sitzt_am, landung_art = 'direkt', landung = excluded.landung;""")
        z = j(pg, 'select schule.ziel_pflegen(8);')
    if not (z['lage'] == 'geschafft' and z.get('keine_lerntage_bis_ziel') is True):
        fehl.append(f"erreicht mit Pause: lage {z['lage']}")
    pg.sql("delete from schule.pause where lernender_id = 8;")
    pg.sql("update schule.karte_stand set sitzt = false, landung_art = null, landung = null where lernender_id = 8;")
    # (2) Umfang: Ziel seit 5 Tagen, Basis festgehalten; dann bekommt eine Einheit eine Etappe mehr
    pg.sql("select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'zieldatum': (h + dt.timedelta(40)).isoformat(), 'bedingungen': b6,
           'neu_zaehlen': True})) + "::jsonb);")
    z0 = j(pg, 'select schule.ziel_pflegen(8);')
    pg.sql(f"update schule.ziel set start_tag = '{h - dt.timedelta(5)}', start_offen_am = '{h - dt.timedelta(5)}' where lernender_id = 8 and status <> 'abgeloest';")
    z1 = j(pg, 'select schule.ziel_pflegen(8);')
    pg.sql("""update schule.einheit set inhalt = jsonb_set(inhalt, '{etappen}', (inhalt->'etappen') || jsonb_build_array(
                 (inhalt->'etappen'->0) || jsonb_build_object('lernziel', 'ZD-S2 Testetappe neu'))) where id = 13;""")
    z2 = j(pg, 'select schule.ziel_pflegen(8);')
    si1, si2 = z1['soll_ist'], z2['soll_ist']
    if not (z2['offene_etappen'] == z1['offene_etappen'] + 1 and si2['ist_bis_heute'] == si1['ist_bis_heute'] == 0
            and si2['start_offen'] == si1['start_offen'] == z0['offene_etappen'] and si2['umfang_aenderung'] == 1 and si2['umfang'] == si1['umfang'] + 1
            and si2['soll_bis_heute'] >= si1['soll_bis_heute']):
        fehl.append(f"Umfang +1: offen {z1['offene_etappen']}->{z2['offene_etappen']}, soll_ist {si1} -> {si2}")
    pg.sql("""update schule.einheit set inhalt = jsonb_set(inhalt, '{etappen}', (select jsonb_agg(e) from jsonb_array_elements(inhalt->'etappen') e
                 where e->>'lernziel' <> 'ZD-S2 Testetappe neu')) where id = 13;""")
    z3 = j(pg, 'select schule.ziel_pflegen(8);')
    if not (z3['offene_etappen'] == z1['offene_etappen'] and z3['soll_ist']['ist_bis_heute'] == 0 and z3['soll_ist']['umfang_aenderung'] == 0):
        fehl.append(f"Umfang zurück: {z3['soll_ist']}")
    return fehl


def teil2(probe, einsp):
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(bindir)
    try:
        h = grundzustand(pg)
        k0 = katalog(pg)
        st = E.stand()
        assert k0.split('\n')[:5] == [st[f][0] for f in E.GEAENDERT] and k0.split('\n')[5] == '0', k0
        vorher = {l: j(pg, f'select schule.ziel_abruf({l});') for l in (1, 2)}
        out = pg.paket(probe, 'ZD-S2 PROBELAUF bestanden – {Änderung: angewandt, Ziele geprüft: 2')
        out = pg.sql(probe, 'ZD-S2 PROBELAUF bestanden')
        assert 'Probe-Ziel Kind-ID' in out and 'gestartet' in out, out[-600:]
        assert katalog(pg) == k0 and all(j(pg, f'select schule.ziel_abruf({l});') == vorher[l] for l in (1, 2))
        m = re.search(r'PROBELAUF bestanden – (\{.*?\})%?\s', out) or re.search(r'PROBELAUF bestanden – (.{0,400})', out)
        print('Probelauf bestanden (execute und direkt), alles zurückgerollt:', m.group(1)[:300] if m else '')
        out = pg.paket(einsp)
        assert 'ZD-S2 eingespielt – 2 Ziele gepflegt' in out, out
        k1 = katalog(pg).split('\n')
        assert k1[:5] == [st[f][1] for f in E.GEAENDERT] and k1[5] == '4', k1
        for l in (1, 2):
            a = j(pg, f'select schule.ziel_abruf({l});')
            assert a['start_tag'] == (h - dt.timedelta(1)).isoformat() and a['gerechnet_am'] != vorher[l]['gerechnet_am'], a['start_tag']
            assert dt.date.fromisoformat(a['tempo']['von'] or a['start_tag']) >= h - dt.timedelta(1)
            assert a['lage'] == 'gestartet' or a['grund'] in ('keine_lerntage_mehr', 'keine_landung', 'keine_landung_im_fenster') or a['prognose_datum'], a
        cache0 = text(pg, 'select string_agg(gerechnet_am::text, \',\' order by lernender_id) from schule.ziel_cache;')
        out = pg.sql(einsp)
        assert 'ZD-S2 schon eingespielt, nichts geändert (Funktionen und Spalten unverändert, keine Ziele neu gepflegt' in out and katalog(pg).split('\n') == k1
        assert text(pg, 'select string_agg(gerechnet_am::text, \',\' order by lernender_id) from schule.ziel_cache;') == cache0, 'Zweitlauf pflegt nicht'
        pg.paket(probe, 'ZD-S2 PROBELAUF bestanden – {Änderung: war schon eingespielt')
        print('Einspielen bestanden: 2 vorhandene Ziele mit start_tag = Tag des Setzens, gepflegt nach neuer Regel; zweiter Lauf ändert nichts')
        faelle(pg, h)
        f = faelle_1337(pg, h)
        assert not f, f
        f = faelle_1339(pg, h)
        assert not f, f
        print('Gegenprüfung 1339 bestanden: Pause bis Zieldatum am Starttag neutral (gestartet, nötig null, keine_lerntage_bis_ziel), '
              'ab dem Tag danach hinterher, erreicht bleibt geschafft; neue Etappe ändert das Ist nicht (Basis zieht mit), Rücknahme ebenso')
        # Nacharbeit (a): Soll/Ist-Basis – beim Ändern der Bedingungen neu festgehalten, mit basis_tag
        z = j(pg, 'select schule.ziel_abruf(8);')
        zid = z['ziel_id']
        r = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 8, 'ziel_id': zid, 'bedingungen': [{'schulart': 'gym_by', 'klasse': 5, 'prozent': 100}]})) + "::jsonb);")['ziel']
        assert r['soll_ist']['basis_tag'] == h.isoformat() and r['soll_ist']['ist_bis_heute'] == 0 and r['start_tag'] == z['start_tag'] and r['neu_gezaehlt'] is False if 'neu_gezaehlt' in r else True
        assert text(pg, f"select start_offen_am from schule.ziel where id = {zid};") == h.isoformat()
        print('Gegenprüfung 1337 bestanden: Fall 1 (Starttag neutral trotz Landung, mindest 1), Fall 2 (Startphase über gesamte Zeit seit Start; '
              'leeres Fenster -> hinterher/keine_landung_im_fenster), Fall 3 (Starttag nicht zurückdatiert); Soll/Ist-Basis bei geänderten Bedingungen neu')
    finally:
        pg.ende()
    for name, vorb, meldung in [
        ('rechnen_aus anderer Stand', "do $x$ declare d text := pg_get_functiondef('schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)'::regprocedure); "
         "begin execute replace(d, 'geschafft: keine Prognose', 'geschafft – keine Prognose'); end $x$;", 'hat nicht den geprüften Stand'),
        ('Spalte allein', "alter table schule.ziel add column start_tag date;", 'nur ein Teil der Spalten')]:
        pg = T.PG(bindir)
        try:
            grundzustand(pg)
            pg.sql(vorb)
            k0 = katalog(pg)
            pg.sql(einsp, meldung)
            pg.sql(probe, meldung)
            assert katalog(pg) == k0, name
        finally:
            pg.ende()
    print('Abbruchfälle bestanden (2): anderer md5, halbe Spalten – nichts geändert')


def main():
    t0 = time.time()
    probe, einsp = teil1()
    teil2(probe, einsp)
    print(f'OK ({round(time.time() - t0)} s)')


if __name__ == '__main__':
    main()
