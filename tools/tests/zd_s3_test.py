"""Test für ZD-S3 „Zieldatum mit festem Grundtempo“: tools/tests/zd_s3_einspielen.py, Migration 20261221_zd_s3_grundtempo.sql, Pakete tools/tests/aus/zd_s3_*.sql.

Teil 1: Pakete auf dem Stand, eine do-Anweisung, kein DROP/DELETE, alte md5 = ZD-S2.
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten): Nachbau ZD-S1 + ZD-S2 eingespielt + zwei Ziele mit Starttag heute (wie live);
  Probelauf (execute und direkt, rollt zurück); Einspielen (Grundtempo nachgetragen); zweiter Lauf ändert nichts; Fälle: Prognose ab dem ersten Tag
  = Zieldatum; Landungen ziehen die Prognose vor (unabhängig nachgerechnet); neue Etappe schiebt sie nach hinten; Pause schiebt; gemessenes Tempo ohne
  Einfluss; Neubestimmung nur bei neuem Ziel / neu_zaehlen / Zieldatum / Bedingungen / Lerntage je Woche; Vorschau = Setzen; nicht bestimmbar;
  erreicht; Kind-Feld ohne tempo_seit_start; Abbruchfälle.
Aufruf: python3 -I tools/tests/zd_s3_test.py   (endet mit OK)
"""
import datetime as dt
import json
import math
import re
import subprocess
import tempfile
import sys
import time
from decimal import Decimal
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import zd_s3_einspielen as E  # noqa: E402
import zd_s2_test as Z2T  # noqa: E402
import zd_s1_test as Z1T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j = Z1T.text, Z1T.j
B6 = [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 100}]


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/zd_s3_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'zd_s3_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'zd_s3_einspielen.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'PROBELAUF bestanden' in probe and 'PROBELAUF' not in einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b', code)
        assert not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', code)
        assert code.strip().startswith('do $zd3$') and code.strip().endswith('end $zd3$;')
        assert "perform set_config('lock_timeout', '3s', true)" in code
    code = '\n'.join(z for z in (AUS / 'zd_s3_md5_lesen.sql').read_text(encoding='utf-8').split('\n') if not z.lstrip().startswith('--'))
    assert code.strip().startswith('select') and not re.search(r'(?i)\b(insert|update|delete|drop|create|alter|perform)\b', code)
    st = E.stand()
    for f in E.GEAENDERT:
        assert st[f][0] == E.ALT_ERWARTET[f] and st[f][0] in einsp and st[f][1] in einsp
    # ausgelieferte Dateien: kein Platzhalter, genau die zwei eingetragenen Live-Fingerabdrücke (Werkstatt 03.12.)
    live = ('3c39dc9161dc5029369b8719b670236e', 'a7974eec0bade6b60d996927148fd1e5')
    assert (E.BEDINGUNGEN_MD5_ZIEL_1, E.BEDINGUNGEN_MD5_ZIEL_2) == live
    for t in (einsp, probe):
        assert 'BITTE_EINTRAGEN' not in t
        assert re.findall(r"c_bedingungen_md5_ziel_(\d) constant text := '([^']*)'", t) == [('1', live[0]), ('2', live[1])]
    print('Teil 1 bestanden: Pakete auf dem Stand, alt = ZD-S2, eine do-Anweisung, kein DROP/DELETE, md5-Lese-Datei nur SELECT')
    return probe, einsp


def setzen(pg, daten, fehler=None):
    if fehler:
        return pg.sql("select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps(daten)) + "::jsonb);", fehler)
    return j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps(daten)) + "::jsonb);")


def vorschau(pg, daten):
    return j(pg, "select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps(daten)) + "::jsonb);")


def grundzustand(pg):
    """Nachbau ZD-S1 + ZD-S2 eingespielt; zwei Ziele wie live: gesetzt 02.12.2026, Zieldatum 28.02.2027, 5 Lerntage je Woche, seitdem unverändert."""
    h = Z2T.grundzustand(pg)
    pg.paket((AUS / 'zd_s2_einspielen.sql').read_text(encoding='utf-8'))
    pg.sql("""update schule.ziel z set start_tag = date '2026-12-02', am = '2026-12-02 10:00'::timestamp at time zone coalesce(l.zeitzone, 'UTC'),
                zieldatum = date '2027-02-28', lerntage_woche = 5, geaendert_am = null
              from schule.lernender l where l.id = z.lernender_id and z.status <> 'abgeloest';""")
    pg.sql("select schule.ziel_pflegen(lernender_id) from schule.ziel where status <> 'abgeloest';")
    return h


def katalog(pg):
    return text(pg, ' union all '.join(f"select coalesce((select md5(prosrc) from pg_proc where oid = to_regprocedure('{f}')), 'fehlt')" for f in E.GEAENDERT)
                + " union all select count(*)::text from information_schema.columns where table_schema = 'schule' and table_name = 'ziel' and column_name like 'grund\\_%';")


def freie_tage(pg, l, von, bis):
    pausen = [(dt.date.fromisoformat(a), dt.date.fromisoformat(b)) for a, b in
              (q.split('|') for q in text(pg, f"select von, bis from schule.pause where lernender_id = {l} and geloescht_am is null;").split('\n') if q)]
    return [von + dt.timedelta(i) for i in range((bis - von).days + 1) if not any(a <= von + dt.timedelta(i) <= b for a, b in pausen)]


def nachrechnen(pg, l, z, h, lw=5):
    """Prognose unabhängig: k = ⌈offen ÷ (Grundtempo × n/7)⌉ Tage ohne Pause ab heute, Grundtempo = grund_offen ÷ grund_lerntage (gespeichert)."""
    g = text(pg, f"select grund_tempo from schule.ziel where lernender_id = {l} and status <> 'abgeloest';")
    gt = Decimal(g)
    lt = Decimal(z['offene_etappen']) / gt
    k = math.ceil(round(lt / (Decimal(lw) / 7), 6))
    frei = freie_tage(pg, l, h, h + dt.timedelta(1600))
    prog = frei[k - 1]
    assert z['prognose_datum'] == prog.isoformat(), (z['prognose_datum'], prog, k)
    assert z['prognosen']['grundtempo']['tage_ohne_pause_noetig'] == k
    return prog


def neu_kind8(pg):
    pg.sql("insert into schule.lernender (id, schulart, klasse) values (8, 'gym_by', 6) on conflict do nothing;")
    pg.sql("update schule.ziel set status = 'abgeloest', abgeloest_am = now() where lernender_id = 8 and status <> 'abgeloest';")
    pg.sql("update schule.karte_stand set sitzt = false, landung_art = null, landung = null where lernender_id = 8;")
    pg.sql("update schule.lernender set zeitzone = 'Europe/Berlin' where id = 8;")
    pg.sql("delete from schule.pause where lernender_id = 8;")


def landen(pg, lz, d):
    for x in lz:
        pg.sql(f"insert into schule.lerntag (lernender_id, fach, datum, zeitzone) values (8, 'Mathematik', '{d}', 'Europe/Berlin') on conflict do nothing;")
        pg.sql(f"""insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, landung_art, landung) values
                   (8, 13, '{x}', true, '{d} 10:00'::timestamp at time zone 'Europe/Berlin', 'direkt', jsonb_build_object('am', '{d} 10:00'::timestamp at time zone 'Europe/Berlin'))
                   on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = excluded.sitzt_am, landung_art = 'direkt', landung = excluded.landung;""")


def variante(m):
    """Einspiel- und Probedatei mit anderen Fingerabdrücken – über den Parameter --variante des Erzeugers in ein temporäres Verzeichnis
    (die ausgelieferten Dateien bleiben unberührt)."""
    with tempfile.TemporaryDirectory() as d:
        p = subprocess.run([sys.executable, '-I', 'tools/tests/zd_s3_einspielen.py', '--variante', m[0], m[1], d], capture_output=True, text=True, cwd=str(WURZEL))
        assert p.returncode == 0, p.stderr
        return (Path(d) / 'zd_s3_einspielen.sql').read_text(encoding='utf-8'), (Path(d) / 'zd_s3_probe.sql').read_text(encoding='utf-8')


def faelle(pg, h, einsp):
    lz = json.loads(text(pg, "select jsonb_agg(x->>'lernziel') from schule.einheit, jsonb_array_elements(inhalt->'etappen') x where id = 13;"))
    neu_kind8(pg)
    zd = h + dt.timedelta(40)
    # Vorschau eines neuen Ziels = Setzen (gleiches Grundtempo, gleiche Prognose)
    vs = vorschau(pg, {'lernender_id': 8, 'zieldatum': zd.isoformat(), 'bedingungen': B6})
    r = setzen(pg, {'lernender_id': 8, 'zieldatum': zd.isoformat(), 'bedingungen': B6})
    z = r['ziel']
    assert r['grund_neu'] is True and vs['grund_neu'] is True
    for k in ('prognose_datum', 'lage', 'offene_etappen', 'lerntage_noetig'):
        assert vs['ziel'][k] == z[k], (k, vs['ziel'][k], z[k])
    assert {**vs['ziel']['grundtempo'], 'gespeichert': True} == z['grundtempo'] and vs['ziel']['grundtempo']['gespeichert'] is False
    # ab dem ersten Tag: Prognose = Zieldatum (keine Anlaufzeit, kein 'gestartet'), Grundtempo = offen ÷ (Tage ohne Pause × 5/7)
    offen0 = z['offene_etappen']
    assert offen0 >= 6, offen0
    frei = len(freie_tage(pg, 8, h, zd))
    assert z['lage'] == 'im_plan' and z['prognose_datum'] == zd.isoformat() and z['tage_abstand'] == 0 and z['grund'] is None, (z['lage'], z['prognose_datum'])
    assert z['prognose_art'] == 'grundtempo' and z['grundtempo']['gespeichert'] is True
    assert z['tempo'] == z['prognosen'][z['tempo_art']]['tempo'] and 'landungen' in z['tempo'], 'tempo bleibt das gemessene (alte Clients)'
    assert abs(Decimal(str(z['grundtempo']['etappen_je_lerntag'])) - Decimal(offen0) / (Decimal(frei) * 5 / 7)) < Decimal('0.000001'), z['grundtempo']
    assert z['grundtempo']['offen_am_start'] == offen0 and z['grundtempo']['tag'] == h.isoformat()
    nachrechnen(pg, 8, z, h)
    gt0 = text(pg, "select grund_tempo from schule.ziel where lernender_id = 8 and status <> 'abgeloest';")
    # Landungen heute: offen sinkt, Prognose rückt vor (Tempo-Messung ohne Einfluss); Grundtempo bleibt
    landen(pg, lz[:3], h)
    z = j(pg, 'select schule.ziel_pflegen(8);')
    assert z['offene_etappen'] == offen0 - 3 and dt.date.fromisoformat(z['prognose_datum']) <= zd and z['lage'] in ('im_plan', 'schneller'), (offen0, z['offene_etappen'], z['prognose_datum'], z['lage'])
    nachrechnen(pg, 8, z, h)
    assert text(pg, "select grund_tempo from schule.ziel where lernender_id = 8 and status <> 'abgeloest';") == gt0
    assert z['seit_start']['landungen'] == 3 and z['prognosen']['grundtempo']['tempo_seit_start'] == round(3 / z['seit_start']['lerntage'], 1), (z['seit_start'], z['prognosen']['grundtempo']['tempo_seit_start'])
    assert isinstance(z['prognosen']['grundtempo']['tempo_seit_start'], (int, float))   # Zahl (Landungen ÷ Lerntage seit Start), nicht der Fensterwert
    assert z['tempo']['landungen'] == z['prognosen'][z['tempo_art']]['tempo']['landungen']
    # Etappen wieder offen: Prognose = Zieldatum
    pg.sql("update schule.karte_stand set sitzt = false where lernender_id = 8;")
    z = j(pg, 'select schule.ziel_pflegen(8);')
    assert z['prognose_datum'] == zd.isoformat()
    # neue Etappe im Inhalt: offen + 1, Prognose später als Zieldatum (gewollt)
    pg.sql("""update schule.einheit set inhalt = jsonb_set(inhalt, '{etappen}', (inhalt->'etappen') || jsonb_build_array(
                 (inhalt->'etappen'->0) || jsonb_build_object('lernziel', 'ZD-S3 Testetappe neu'))) where id = 13;""")
    z = j(pg, 'select schule.ziel_pflegen(8);')
    assert z['offene_etappen'] == offen0 + 1 and dt.date.fromisoformat(z['prognose_datum']) >= zd
    nachrechnen(pg, 8, z, h)
    pg.sql("""update schule.einheit set inhalt = jsonb_set(inhalt, '{etappen}', (select jsonb_agg(e) from jsonb_array_elements(inhalt->'etappen') e
                 where e->>'lernziel' <> 'ZD-S3 Testetappe neu')) where id = 13;""")
    # Pause nach dem Setzen: Grundtempo bleibt, Prognose wandert um die Pausentage nach hinten
    pg.sql(f"insert into schule.pause (lernender_id, von, bis) values (8, '{h + dt.timedelta(5)}', '{h + dt.timedelta(11)}');")
    z = j(pg, 'select schule.ziel_pflegen(8);')
    assert z['prognose_datum'] == (zd + dt.timedelta(7)).isoformat() and z['lage'] == 'hinterher', (z['prognose_datum'], z['lage'])
    nachrechnen(pg, 8, z, h)
    # Titel/Schwelle/Tempo-Art ändern: kein neues Grundtempo
    zid = z['ziel_id']
    r = setzen(pg, {'lernender_id': 8, 'ziel_id': zid, 'titel': 'neu', 'schwelle_tage': 10, 'tempo_art': 'lerntag'})
    assert r['grund_neu'] is False and r['ziel']['lage'] == 'im_plan' and r['ziel']['prognose_art'] == 'grundtempo'
    assert text(pg, "select grund_tempo from schule.ziel where lernender_id = 8 and status <> 'abgeloest';") == gt0
    va = vorschau(pg, {'lernender_id': 8, 'ziel_id': zid, 'titel': 'x'})
    assert va['grund_neu'] is False and va['ziel']['prognose_datum'] == r['ziel']['prognose_datum']
    # Zieldatum ändern: Grundtempo neu aus dem Stand von jetzt (mit Pause) -> Prognose wieder am (letzten freien Tag bis zum) Zieldatum
    zd2 = h + dt.timedelta(60)
    va = vorschau(pg, {'lernender_id': 8, 'ziel_id': zid, 'zieldatum': zd2.isoformat()})
    r = setzen(pg, {'lernender_id': 8, 'ziel_id': zid, 'zieldatum': zd2.isoformat()})
    assert r['grund_neu'] is True and va['grund_neu'] is True and r['ziel']['prognose_datum'] == zd2.isoformat() == va['ziel']['prognose_datum']
    assert r['neu_gezaehlt'] is False and r['ziel']['start_tag'] == z['start_tag']
    gt1 = text(pg, "select grund_tempo from schule.ziel where lernender_id = 8 and status <> 'abgeloest';")
    assert Decimal(gt1) < Decimal(gt0)
    # Lerntage je Woche ändern: neu bestimmt; Bedingungen ändern: neu bestimmt; neu_zaehlen: neu bestimmt
    for aend in ({'lerntage_woche': 4}, {'bedingungen': [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 50}]}, {'neu_zaehlen': True}):
        r = setzen(pg, {'lernender_id': 8, 'ziel_id': zid, **aend})
        assert r['grund_neu'] is True and dt.date.fromisoformat(r['ziel']['prognose_datum']) <= zd2 and r['ziel']['lage'] == 'im_plan', (aend, r['ziel']['lage'])
        nachrechnen(pg, 8, r['ziel'], h, lw=r['ziel']['kalender']['lerntage_woche'])
    v = j(pg, "select api.schule_ziel_lesen('leiter', '{\"lernender_id\": 8}');")['verlauf'][0]
    assert v['grund_tag'] == h.isoformat() and v['grund_tempo'] is not None and v['grund_offen'] is not None
    # Kind-Feld: Grundtempo sichtbar, gemessenes Tempo (prognosen.fest.tempo_seit_start) nicht
    k = j(pg, "select api.schule_konto('kind:8', '{\"lernender_id\": 8}');")['ziel']
    assert 'grundtempo' in k and 'prognosen' not in k and 'tempo_seit_start' not in json.dumps(k) and 'landungen' in k['tempo']
    # nicht bestimmbar: bis zum Zieldatum nur Pause -> keine_prognose / kein_grundtempo (gespeichert: grund_tag gesetzt, Tempo null)
    neu_kind8(pg)
    pg.sql(f"insert into schule.pause (lernender_id, von, bis) values (8, '{h}', '{h + dt.timedelta(5)}');")
    z = setzen(pg, {'lernender_id': 8, 'zieldatum': (h + dt.timedelta(5)).isoformat(), 'bedingungen': B6})['ziel']
    assert z['lage'] == 'keine_prognose' and z['grund'] == 'kein_grundtempo' and z['prognose_datum'] is None and z['grundtempo']['etappen_je_lerntag'] is None
    assert text(pg, "select grund_tag is not null and grund_tempo is null from schule.ziel where lernender_id = 8 and status <> 'abgeloest';") == 't'
    assert z['grundtempo']['nicht_bestimmbar_weil'] == 'keine_lerntage_bis_ziel' and z['keine_lerntage_bis_ziel'] is True
    # Gegenprüfung 1361 (a): dasselbe Ziel nach Ablauf gepflegt (Zieldatum gestern): hinterher/zieldatum_vorbei, Ankunftsdatum leer; Grund historisch bleibt
    pg.sql(f"update schule.ziel set zieldatum = '{h - dt.timedelta(1)}' where lernender_id = 8 and status <> 'abgeloest';")
    z = j(pg, 'select schule.ziel_pflegen(8);')
    assert z['lage'] == 'hinterher' and z['grund'] == 'zieldatum_vorbei' and z['prognose_datum'] is None, (z['lage'], z['grund'])
    assert z['grundtempo']['etappen_je_lerntag'] is None and z['grundtempo']['nicht_bestimmbar_weil'] == 'keine_lerntage_bis_ziel'
    assert 'schon eingespielt' in pg.sql(einsp), 'Zweitlauf mit abgelaufenem Ziel ohne Grundtempo'
    # Gegenprüfung 1361 (b): positives Grundtempo, abgelaufen, Prognose jenseits von 1500 Tagen -> hinterher/zieldatum_vorbei ohne Datum; Zweitlauf besteht
    neu_kind8(pg)
    zid = setzen(pg, {'lernender_id': 8, 'zieldatum': (h + dt.timedelta(10)).isoformat(), 'bedingungen': B6})['ziel_id']
    pg.sql(f"update schule.ziel set zieldatum = '{h - dt.timedelta(1)}', grund_tempo = 0.0001 where id = {zid};")
    z = j(pg, 'select schule.ziel_pflegen(8);')
    assert z['lage'] == 'hinterher' and z['grund'] == 'zieldatum_vorbei' and z['prognose_datum'] is None and z['prognosen']['grundtempo']['jenseits_horizont'] is True, z['lage']
    assert 'schon eingespielt' in pg.sql(einsp), 'Zweitlauf mit Prognose jenseits des Horizonts'
    # nicht abgelaufen, jenseits des Horizonts: keine_prognose/zu_weit
    pg.sql(f"update schule.ziel set zieldatum = '{h + dt.timedelta(10)}' where id = {zid};")
    z = j(pg, 'select schule.ziel_pflegen(8);')
    assert z['lage'] == 'keine_prognose' and z['grund'] == 'zu_weit', (z['lage'], z['grund'])
    # Gegenprüfung 1359: Zieldatum gestern, Prognose heute (Abstand +1, Schwelle 5) -> hinterher, nicht im_plan
    neu_kind8(pg)
    zid = setzen(pg, {'lernender_id': 8, 'zieldatum': (h + dt.timedelta(10)).isoformat(), 'bedingungen': B6})['ziel_id']
    pg.sql(f"update schule.ziel set zieldatum = '{h - dt.timedelta(1)}', grund_tempo = 1000 where id = {zid};")
    z = j(pg, 'select schule.ziel_pflegen(8);')
    assert z['prognose_datum'] == h.isoformat() and z['tage_abstand'] == 1 and z['lage'] == 'hinterher' and z['grund'] == 'zieldatum_vorbei', (z['lage'], z['tage_abstand'])
    pg.sql(f"update schule.ziel set zieldatum = '{h}' where id = {zid};")   # Zieldatum heute: noch nicht abgelaufen
    z = j(pg, 'select schule.ziel_pflegen(8);')
    assert z['lage'] == 'im_plan' and z['grund'] is None, z['lage']
    # erreicht: geschafft, keine Prognose
    neu_kind8(pg)
    landen(pg, lz[:2], h)
    z = setzen(pg, {'lernender_id': 8, 'zieldatum': (h + dt.timedelta(20)).isoformat(), 'bedingungen': [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 1}]})['ziel']
    assert z['lage'] == 'geschafft' and z['prognose_datum'] is None
    print('Fälle bestanden: Vorschau = Setzen; ab Tag 1 Prognose = Zieldatum (im Plan); Landungen ziehen vor, neue Etappe und Pause schieben nach hinten '
          '(unabhängig nachgerechnet); Grundtempo fest bei Titel/Schwelle/Tempo-Art, neu bei Zieldatum/Lerntage je Woche/Bedingungen/neu_zaehlen; '
          'Verlauf; Kind-Feld ohne gemessenes Tempo; nicht bestimmbar; erreicht')


def teil2(probe, einsp):
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(bindir)
    try:
        h = grundzustand(pg)
        assert text(pg, "select string_agg(id || '/' || lernender_id, ',' order by id) from schule.ziel where status <> 'abgeloest';") == '1/1,2/2'
        m = [text(pg, f"select md5(bedingungen::text) from schule.ziel where id = {i};") for i in (1, 2)]
        assert m[0] != '3c39dc9161dc5029369b8719b670236e'   # Nachbau hat andere Bedingungen als live
        k_vor = katalog(pg)
        # Variante Platzhalter: Paket und Probe brechen sofort ab
        e_p, p_p = variante(('BITTE_EINTRAGEN', 'BITTE_EINTRAGEN'))
        pg.sql(e_p, 'Fingerabdruck der Bedingungen für Ziel 1 / Kind 1 fehlt')
        pg.sql(p_p, 'Fingerabdruck der Bedingungen für Ziel 1 / Kind 1 fehlt')
        # ausgelieferte Dateien (Live-Fingerabdrücke) und Variante „Fingerabdruck passt nicht“: Abbruch, nichts geändert
        for t in (einsp, probe) + variante((m[0], 'f' * 32)):
            pg.sql(t, 'ist nicht eines der belegten Ziele')
        assert katalog(pg) == k_vor
        einsp, probe = variante(m)   # Variante mit den Fingerabdrücken der Nachbau-Ziele
        k0 = katalog(pg)
        st = E.stand()
        assert k0.split('\n')[:-1] == [st[f][0] for f in E.GEAENDERT] and k0.split('\n')[-1] == '0', k0
        vorher = {l: j(pg, f'select schule.ziel_abruf({l});') for l in (1, 2)}
        pg.paket(probe, 'ZD-S3 PROBELAUF bestanden – Änderung angewandt, 2 Ziele geprüft')
        out = pg.sql(probe, 'ZD-S3 PROBELAUF bestanden')
        m = re.search(r'(ZD-S3 PROBELAUF bestanden.*?nichts eingespielt\))', out, re.S)
        assert m and 'Probe-Ziel Kind-ID' in m.group(1) and len(m.group(1)) < 600, out[-800:]
        assert katalog(pg) == k0 and all(j(pg, f'select schule.ziel_abruf({l});') == vorher[l] for l in (1, 2))
        print('Probelauf bestanden (execute und direkt), alles zurückgerollt:', m.group(1))
        out = pg.paket(einsp)
        assert 'ZD-S3 eingespielt – Grundtempo bei 2 Zielen nachgetragen, 2 Ziele geprüft' in out, out
        k1 = katalog(pg).split('\n')
        assert k1[:-1] == [st[f][1] for f in E.GEAENDERT] and k1[-1] == '4', k1
        for l, offen, gt in ((1, 142, '2.233708'), (2, 166, '2.611236')):   # belegte Anfangsdaten (Gegenprüfung 1359), nicht der Bestand am Einspieltag
            a = j(pg, f'select schule.ziel_abruf({l});')
            assert a['grundtempo']['tag'] == '2026-12-02' and a['grundtempo']['offen_am_start'] == offen and a['grundtempo']['lerntage'] == 63.57, a['grundtempo']
            assert f"{a['grundtempo']['etappen_je_lerntag']:.6f}" == gt and a['grundtempo']['gespeichert'] and a['lage'] != 'gestartet', a['grundtempo']
            assert a['offene_etappen'] != offen   # Nachbau: anderer Bestand – das Grundtempo kommt trotzdem aus den Anfangsdaten
            nachrechnen(pg, l, j(pg, f'select schule.ziel_pflegen({l});'), h)
        cache0 = text(pg, 'select string_agg(gerechnet_am::text, \',\' order by lernender_id) from schule.ziel_cache;')
        g0 = text(pg, 'select string_agg(grund_tempo::text, \',\' order by id) from schule.ziel;')
        out = pg.sql(einsp)
        assert 'ZD-S3 schon eingespielt, nichts geändert (2 Ziele geprüft)' in out and katalog(pg).split('\n') == k1
        assert text(pg, 'select string_agg(gerechnet_am::text, \',\' order by lernender_id) from schule.ziel_cache;') == cache0, 'Zweitlauf pflegt nicht'
        assert text(pg, 'select string_agg(grund_tempo::text, \',\' order by id) from schule.ziel;') == g0
        pg.paket(probe, 'ZD-S3 PROBELAUF bestanden – Änderung war schon eingespielt')
        print('Einspielen bestanden: 2 vorhandene Ziele mit den belegten Anfangsdaten (142/166, 89 Tage × 5/7 -> 2,233708/2,611236); zweiter Lauf ändert nichts')
        faelle(pg, h, einsp)
    finally:
        pg.ende()
    for name, vorb, meldung in [
        ('Bedingungen geändert', "update schule.ziel set bedingungen = jsonb_build_array(jsonb_build_object('schulart', 'gym_by', 'klasse', 9, 'prozent', 100)) where id = 2;",
         'ist nicht eines der belegten Ziele'),
        ('1361: Kind 2 ersetzt, passendes Ziel für Kind 88', "update schule.ziel set status = 'abgeloest', abgeloest_am = now() where id = 2; "
         "insert into schule.lernender (id, schulart, klasse) values (88, 'gym_by', 6); insert into schule.ziel (lernender_id, zieldatum, bedingungen, wer, start_tag, am) "
         "select 88, zieldatum, bedingungen, 'x', start_tag, am from schule.ziel where id = 1;", 'ist nicht eines der belegten Ziele'),
        ('rechnen_aus anderer Stand', "do $x$ declare d text := pg_get_functiondef('schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)'::regprocedure); "
         "begin execute replace(d, 'geschafft: keine Prognose', 'geschafft – keine Prognose'); end $x$;", 'hat nicht den geprüften Stand'),
        ('Spalte allein', "alter table schule.ziel add column grund_tag date;", 'nur teilweise'),
        ('alle Spalten ohne Funktionen', "alter table schule.ziel add column grund_tempo numeric, add column grund_offen int, add column grund_lerntage numeric, add column grund_tag date;",
         'Zwischenzustand'),
        ('anderes Zieldatum', "update schule.ziel set zieldatum = '2027-03-01' where lernender_id = 1 and status <> 'abgeloest';", 'ist nicht eines der belegten Ziele'),
        ('drittes Ziel', "insert into schule.lernender (id, schulart, klasse) values (8, 'gym_by', 6); insert into schule.ziel (lernender_id, zieldatum, bedingungen, wer, start_tag, am) "
         "select 8, zieldatum, bedingungen, 'x', start_tag, am from schule.ziel where lernender_id = 1 and status <> 'abgeloest';", 'ist nicht eines der belegten Ziele'),
        ('nur ein Ziel', "update schule.ziel set status = 'abgeloest', abgeloest_am = now() where lernender_id = 2;", 'erwartet die 2 belegten Ziele')]:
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
    print('Abbruchfälle bestanden (8): Bedingungen geändert, Ziel 2 ersetzt + passendes Ziel für Kind 88 (1361), anderer md5, Spalten teilweise, Spalten ohne Funktionen, '
          'anderes Zieldatum, drittes Ziel, nur ein Ziel – nichts geändert; Platzhalter: Paket und Probe brechen sofort ab')


def main():
    t0 = time.time()
    probe, einsp = teil1()
    teil2(probe, einsp)
    print(f'OK ({round(time.time() - t0)} s)')


if __name__ == '__main__':
    main()
