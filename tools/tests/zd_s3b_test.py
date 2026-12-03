"""Test für ZD-S3b (Grundtempo aus dem Stand am Beginn des Starttags): tools/tests/zd_s3b_einspielen.py, tools/tests/aus/zd_s3b_*.sql.

Teil 1: Dateien auf dem Stand, Lese-Abfrage nur SELECT, Paket eine do-Anweisung ohne DROP/DELETE, Konstante oben, Bindung an die Live-Fingerabdrücke.
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten, aufbauend auf tools/tests/zd_s3_test.py): ZD-S3 eingespielt (belegte Werte 142/166);
  Lese-Abfrage: „offen jetzt“ = Feld ziel.offene_etappen (gleiche Regel wie ziel_rechnen_aus); eine neue eigene Landung heute senkt „offen jetzt“, aber
  nicht „offen am Beginn“; Paket-Variante mit den nachgerechneten Werten: Probelauf bestanden, Einspielen ändert nur Ziel 1, Zweitlauf nichts;
  falscher Startwert und falscher Fingerabdruck -> Abbruch, nichts geändert.
Aufruf: python3 -I tools/tests/zd_s3b_test.py   (endet mit OK)
"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import zd_s3b_einspielen as E  # noqa: E402
import zd_s3_test as Z3T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j = Z3T.text, Z3T.j


def teil1():
    import subprocess
    p = subprocess.run([sys.executable, '-I', 'tools/tests/zd_s3b_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    lesen = (AUS / 'zd_s3b_startstand_lesen.sql').read_text(encoding='utf-8')
    code = '\n'.join(z for z in lesen.split('\n') if not z.lstrip().startswith('--'))
    assert code.strip().startswith('with') and not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|truncate|perform)\b', code)
    for t in ((AUS / 'zd_s3b_einspielen.sql').read_text(encoding='utf-8'), (AUS / 'zd_s3b_probe.sql').read_text(encoding='utf-8')):
        c = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert c.strip().startswith('do $zd3b$') and c.strip().endswith('end $zd3b$;') and not re.search(r'(?i)\b(drop|delete|truncate|create|alter)\b', c)
        assert 'BITTE_EINTRAGEN' not in t and re.findall(r"c_startwert_ziel_(\d) constant text := '([^']*)'", t) == [('1', '147'), ('2', '171')], 'ausgelieferte Werte 147/171'
        assert '3c39dc9161dc5029369b8719b670236e' in t and 'a7974eec0bade6b60d996927148fd1e5' in t
    print('Teil 1 bestanden: Dateien auf dem Stand, Lese-Abfrage nur SELECT, Paket ohne DROP/DELETE/DDL, Startwert-Konstante und Live-Fingerabdrücke drin')


def variante(s1, s2, m1, m2, am=None, neu=None):
    """Paket, Probe und Lese-Abfrage mit anderen Werten über --variante des Erzeugers in ein temporäres Verzeichnis (ausgelieferte Dateien bleiben unberührt)."""
    import subprocess
    import tempfile
    v = {'s1': s1, 's2': s2, 'm1': m1, 'm2': m2}
    if am:
        v['am1'], v['am2'] = am
    if neu is not None:
        v['neu'] = neu
    with tempfile.TemporaryDirectory() as d:
        p = subprocess.run([sys.executable, '-I', 'tools/tests/zd_s3b_einspielen.py', '--variante', json.dumps(v), d], capture_output=True, text=True, cwd=str(WURZEL))
        assert p.returncode == 0, p.stderr
        return tuple((Path(d) / f).read_text(encoding='utf-8') for f in ('zd_s3b_einspielen.sql', 'zd_s3b_probe.sql', 'zd_s3b_startstand_lesen.sql'))


def lesen(pg, sql=None):
    out = text(pg, sql or (AUS / 'zd_s3b_startstand_lesen.sql').read_text(encoding='utf-8'))
    return {x['ziel_id']: x for x in (json.loads(z) for z in out.split('\n') if z.startswith('{'))}


def probe_kern(out):
    m = re.search(r'(ZD-S3b PROBELAUF bestanden.*?nichts eingespielt\))', out, re.S)
    assert m and len(m.group(1)) < 600, (len(m.group(1)) if m else None, out[-900:])
    return m.group(1)


def teil2():
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(T.pg_bin())
    try:
        Z3T.grundzustand(pg)
        pg.sql("alter table schule.testsitzung add column if not exists flug_geschafft boolean;")   # live seit AB-S Nachtrag
        pg.sql("update schule.pause set geloescht_am = now() where lernender_id in (1, 2) and geloescht_am is null;")   # live: keine aktive Pause (89 Tage ohne Pause)
        # Fall Ziel 2 live (172 statt 171): ein Pflicht-Flug von Ziel 2 war beim Setzen schon fertig (alle Etappen gelandet, Blocktest abgeschlossen ->
        # „wiederholung“), eine Etappe wurde seither erneut gelandet (zählt nicht: Flug schon vorher gutgeschrieben). Später kommt eine neue Etappe dazu.
        f_w = text(pg, """select schule.thema_einheit(f.thema_id) || '|' || f.thema_id from schule.schuljahr_fluege_alle(2, false) f
                            where f.mit_einheit and f.pflicht and f.schulart = 'gym_by' and f.klasse = 5 and not f.fertig order by f.thema_id desc limit 1;""")
        e_w, th_w = f_w.split('|')
        lz_w = json.loads(text(pg, f"select jsonb_agg(x->>'lernziel') from schule.einheit, jsonb_array_elements(inhalt->'etappen') x where id = {e_w};"))
        start2 = text(pg, "select am from schule.ziel where id = 2;")
        for i, x in enumerate(lz_w):
            zeit = f"'{start2}'::timestamptz - interval '3 days'" if i else "now() - interval '1 hour'"     # erste Etappe seither erneut gelandet
            pg.sql(f"""insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, landung_art, landung) values
                       (2, {e_w}, '{x}', true, {zeit}, 'direkt', jsonb_build_object('am', {zeit}))
                       on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = excluded.sitzt_am, landung_art = 'direkt', landung = excluded.landung;""")
        pg.sql(f"insert into schule.testsitzung (lernender_id, einheit_id, art, status) values (2, {e_w}, 'blocktest', 'abgeschlossen');")
        assert j(pg, f"select schule.thema_stufe(2, {th_w});")['stufe'] == 'wiederholung'
        m = [text(pg, f"select md5(bedingungen::text) from schule.ziel where id = {i};") for i in (1, 2)]
        am = tuple(text(pg, f"select to_char(am at time zone 'UTC', 'YYYY-MM-DD HH24:MI') from schule.ziel where id = {i};") for i in (1, 2))
        e3, _ = Z3T.variante(m)
        pg.paket(e3)
        assert text(pg, "select string_agg(grund_offen::text, ',' order by id) from schule.ziel where status <> 'abgeloest';") == '142,166'
        lesen0 = variante(0, 0, m[0], m[1], am, [])[2]
        r = lesen(pg, lesen0)
        for zid in (1, 2):
            assert r[zid]['offen_jetzt'] == r[zid]['offen_jetzt_laut_ziel'], ('gleiche Regel wie ziel_rechnen_aus', r[zid])
            assert r[zid]['offen_beim_setzen_katalog_damals'] == r[zid]['offen_beim_setzen'] and r[zid]['nach_setzen_hinzugekommen'] == []
        # eine eigene Landung jetzt in einem nicht gutgeschriebenen Pflicht-Flug von Ziel 1: offen jetzt -1, offen am Beginn unverändert
        kand = text(pg, """select f.thema_id || '|' || schule.thema_einheit(f.thema_id) || '|' || (q->>'lernziel')
                             from schule.schuljahr_fluege_alle(1, false) f
                             cross join lateral jsonb_array_elements((select e.inhalt->'etappen' from schule.einheit e where e.id = schule.thema_einheit(f.thema_id))) q
                            where f.mit_einheit and f.pflicht and f.schulart = 'gym_by' and f.klasse = 7 and not f.fertig and f.gelandet < f.etappen
                              and not exists (select 1 from schule.karte_stand k where k.lernender_id = 1 and k.einheit_id = schule.thema_einheit(f.thema_id)
                                                and k.lernziel = q->>'lernziel' and k.sitzt)
                            order by f.thema_id limit 1;""")
        assert kand, 'Nachbau braucht einen offenen Pflicht-Flug'
        th, e, lz = kand.split('|')
        pg.sql(f"""insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, landung_art, landung) values
                   (1, {e}, '{lz}', true, now(), 'direkt', jsonb_build_object('am', now()))
                   on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = now(), landung_art = 'direkt', landung = jsonb_build_object('am', now());""")
        pg.sql("select schule.ziel_pflegen(1);")
        r2 = lesen(pg, lesen0)
        assert r2[1]['offen_jetzt'] == r[1]['offen_jetzt'] - 1 == r2[1]['offen_jetzt_laut_ziel'], (r[1], r2[1])
        assert r2[1]['offen_beim_setzen'] == r[1]['offen_beim_setzen'], (r[1], r2[1])
        assert any(int(x['einheit_id']) == int(e) and x['lernziel'] == lz and x['zaehlt'] and x['warum'] == 'zaehlt' for x in r2[1]['seit_setzen_gelandet'])
        r = r2
        s1, s2 = r[1]['offen_beim_setzen'], r[2]['offen_beim_setzen']   # „belegte“ Startwerte des Nachbaus (wie 147/171 live)
        print(f'Lese-Abfrage bestanden: offen jetzt = Ziel-Feld; Landung heute (Flug {e}, {lz}) senkt offen jetzt, nicht offen am Beginn; Startwerte {s1}/{s2}')

        # ---------- Fall LUECKEN58: Etappen NACH ziel.am in den Katalog gekommen (je eine in einem offenen Pflicht-Flug beider Ziele) ----------
        neu = [f'{e_w}/neuw']
        pg.sql(f"""update schule.einheit set inhalt = jsonb_set(inhalt, '{{etappen}}', inhalt->'etappen' || jsonb_build_array(jsonb_build_object('lernziel', 'neuw', 'titel', 'Neu')))
                    where id = {e_w};""")
        assert j(pg, f"select schule.thema_stufe(2, {th_w});")['stufe'] == 'dran'   # heute nicht mehr fertig – nur wegen der neuen Etappe
        for l, kl in ((1, 7), (2, 5)):   # 100-%-Bedingung des Ziels: gym_by Klasse 7 bzw. 5
            e_n = text(pg, f"""select schule.thema_einheit(f.thema_id) from schule.schuljahr_fluege_alle({l}, false) f
                                where f.mit_einheit and f.pflicht and f.schulart = 'gym_by' and f.klasse = {kl} and not f.fertig and f.stufe is distinct from 'wiederholung'
                                  and schule.thema_einheit(f.thema_id) <> {e_w}
                                order by f.thema_id limit 1;""")
            assert e_n, l
            pg.sql(f"""update schule.einheit set inhalt = jsonb_set(inhalt, '{{etappen}}', inhalt->'etappen' || jsonb_build_array(jsonb_build_object('lernziel', 'neu{l}', 'titel', 'Neue Etappe')))
                        where id = {e_n};""")
            neu.append(f'{e_n}/neu{l}')
        pg.sql("select schule.ziel_pflegen(1); select schule.ziel_pflegen(2);")
        lesen_n = variante(0, 0, m[0], m[1], am, neu)[2]
        r3 = lesen(pg, lesen_n)
        for zid, s_ in ((1, s1), (2, s2)):
            n_neu = 1 if zid == 1 else 2
            # heute: neue Etappen offen; bei Ziel 2 zusätzlich die erneute Landung im nicht mehr fertigen Flug (wie live 175: Rückrechnung zieht sie ab)
            assert r3[zid]['offen_beim_setzen'] > s_, ('heutiger Katalog rechnet die neuen Etappen mit', s_, r3[zid])
            assert r3[zid]['offen_beim_setzen_katalog_damals'] == s_, ('Katalog beim Setzen', s_, r3[zid])        # vorher bei Ziel 2: s_ + 1 (wie live 172)
            assert r[zid]['offen_jetzt'] < r3[zid]['offen_jetzt'] <= r[zid]['offen_jetzt'] + n_neu and r3[zid]['offen_jetzt'] == r3[zid]['offen_jetzt_laut_ziel'], (r[zid], r3[zid])
            assert sorted(r3[zid]['nach_setzen_hinzugekommen']) == sorted([neu[zid]] + ([neu[0]] if zid == 2 else [])), r3[zid]   # nur Flüge der Bedingungen
            for x in r3[zid]['neu_etappen']:
                assert x['gehoert_zum_ziel'] == (x['etappe'] in r3[zid]['nach_setzen_hinzugekommen']), x
        assert any(x['lernziel'] == lz_w[0] and x['warum'] == 'flug_schon_vorher_gutgeschrieben' for x in r3[2]['seit_setzen_gelandet']), r3[2]['seit_setzen_gelandet']
        fw = next(f for f in r3[2]['fluege_mit_neuen'] if int(f['einheit_id']) == int(e_w))
        assert fw['damals_fertig'] and fw['g_damals'] == fw['etappen_damals'] and fw['g_heute'] == fw['etappen_damals'] - 1, fw   # heute: erneute Landung abgezogen
        d1, d2 = r3[1]['offen_beim_setzen'] - s1, r3[2]['offen_beim_setzen'] - s2
        print(f'Etappen nach ziel.am: heutiger Katalog {r3[1]["offen_beim_setzen"]}/{r3[2]["offen_beim_setzen"]} (+{d1}/+{d2}), Katalog beim Setzen {s1}/{s2}; offen jetzt enthält sie')

        einsp, probe, _ = variante(s1, s2, m[0], m[1], am, neu)
        katalog = lambda: text(pg, "select string_agg(id || ':' || grund_offen || ':' || round(grund_tempo, 9), ',' order by id) from schule.ziel where status <> 'abgeloest';")  # noqa: E731
        cache = lambda: text(pg, "select string_agg(lernender_id || ':' || gerechnet_am, ',' order by lernender_id) from schule.ziel_cache;")  # noqa: E731
        k0 = katalog()
        # Platzhalter, falscher Fingerabdruck, falsches ziel.am, ausgelieferte Dateien, repeatable read, aktive Pause, drittes Ziel -> Abbruch, nichts geändert
        for t in variante('BITTE_EINTRAGEN', 'BITTE_EINTRAGEN', m[0], m[1], am, neu)[:2]:
            pg.sql(t, 'Startwerte nicht eingetragen')
        pg.sql(variante(s1, s2, 'f' * 32, m[1], am, neu)[0], 'ist nicht eines der belegten Ziele')
        pg.sql(variante(s1, s2, m[0], m[1], ('2026-12-01 13:54', am[1]), neu)[0], 'ist nicht eines der belegten Ziele')
        for t in ((AUS / 'zd_s3b_einspielen.sql').read_text(encoding='utf-8'), (AUS / 'zd_s3b_probe.sql').read_text(encoding='utf-8')):
            pg.sql(t, 'ist nicht eines der belegten Ziele')     # ausgelieferte Dateien (Live-Fingerabdrücke, 147/171, ziel.am live) gegen den Nachbau
        pg.sql('set transaction isolation level repeatable read;\n' + einsp, 'nur unter read committed')
        pg.sql("insert into schule.pause (lernender_id, von, bis) values (2, date '2027-01-10', date '2027-01-12');\n" + einsp, 'aktive Pause')
        pg.sql("insert into schule.lernender (id, schulart, klasse) values (8, 'gym_by', 6); insert into schule.ziel (lernender_id, zieldatum, bedingungen, wer, start_tag, am) "
               "select 8, zieldatum, bedingungen, 'x', start_tag, am from schule.ziel where id = 1;\n" + einsp, 'erwartet genau die 2 belegten Ziele')
        assert katalog() == k0
        print('Abbrüche bestanden: Platzhalter, Fingerabdruck, ziel.am, ausgelieferte Dateien, repeatable read, aktive Pause, drittes Ziel')

        # ---------- Konkurrenz: eine zweite Sitzung setzt das Ziel neu (api.schule_ziel_setzen, hält die Sperre des Kindes) ----------
        neu_datum = '2027-03-15'
        aendern = ("begin; select api.schule_ziel_setzen('leiter', '{\"lernender_id\": 1, \"ziel_id\": 1, \"zieldatum\": \"" + neu_datum + "\"}'::jsonb); "
                   "select pg_sleep(%s); %s;")
        # (a) die zweite Sitzung hält die Sperre länger als lock_timeout: Paket wartet 3 s und bricht ab, nichts geändert
        s2p = sitzung(pg, aendern % (6, 'rollback'))
        out = pg.sql(probe, 'lock timeout')
        s2p.wait(30)
        assert katalog() == k0 and text(pg, "select zieldatum from schule.ziel where id = 1;") == '2027-02-28'
        # (b) die zweite Sitzung ändert das Zieldatum und schreibt fest, während das Paket wartet: Paket liest danach den neuen Stand -> Abbruch,
        #     schreibt nie die für das alte Datum berechnete Basis
        s2p = sitzung(pg, aendern % (1.5, 'commit'))
        out = pg.sql(einsp, 'ist nicht eines der belegten Ziele')
        s2p.wait(30)
        assert text(pg, "select zieldatum || ':' || grund_offen from schule.ziel where id = 1;").startswith(neu_datum), 'zweite Sitzung hat geschrieben'
        assert text(pg, "select grund_offen from schule.ziel where id = 1;") != str(s1), 'Paket hat die alte Basis nicht eingetragen'
        # Nachbau zurück auf den belegten Stand (wie vor dem Neusetzen)
        pg.sql(f"""update schule.ziel set zieldatum = date '2027-02-28', grund_tag = date '2026-12-02', grund_offen = 142, grund_tempo = 142 * 7 / 445.0,
                      grund_lerntage = 63.57, geaendert_am = null where id = 1; select schule.ziel_pflegen(1);""")
        k0 = katalog()
        print('Konkurrenz bestanden: Sperre gehalten -> Paket wartet 3 s und bricht ab; Ziel währenddessen geändert -> Paket bricht nach dem Warten ab')

        # ---------- Probelauf, Einspielen, Zweitlauf, Cache ----------
        kern = probe_kern(pg.sql(probe, 'ZD-S3b PROBELAUF bestanden'))
        assert katalog() == k0 and 'Kind-ID 1' in kern and f'damals {s1}' in kern and f'(+{d1})' in kern, kern
        print('Probe:', kern)
        out = pg.sql(einsp)
        assert 'ZD-S3b geändert (2 Ziele)' in out and f'damals {s2}' in out, out[-700:]
        assert katalog() == f"1:{s1}:{round(s1 * 7 / 445, 9):.9f},2:{s2}:{round(s2 * 7 / 445, 9):.9f}", katalog()
        for l, s_ in ((1, s1), (2, s2)):
            a = j(pg, f'select schule.ziel_abruf({l});')
            assert a['grundtempo']['offen_am_start'] == s_ and a['offene_etappen'] == r3[l]['offen_jetzt'], (a['grundtempo'], a['offene_etappen'])   # Grundtempo ohne, offen jetzt mit den neuen Etappen
            Z3T.nachrechnen(pg, l, j(pg, f'select schule.ziel_pflegen({l});'), dt.date.fromisoformat(a['heute']))
        c0 = cache()
        out = pg.sql(einsp)
        assert 'schon berichtigt, nichts geändert' in out and 'Cache gepflegt' not in out and cache() == c0, out[-400:]
        # Zweitlauf mit fehlendem Cache: ziel_abruf liefert „wird_berechnet“ -> das Paket pflegt gezielt und prüft erneut
        pg.sql("delete from schule.ziel_cache where lernender_id = 2;")
        assert j(pg, 'select schule.ziel_abruf(2);')['lage'] == 'wird_berechnet'
        out = pg.sql(einsp)
        assert 'schon berichtigt, nichts geändert; Cache gepflegt (Kind-ID 2)' in out, out[-400:]
        assert j(pg, 'select schule.ziel_abruf(2);')['grundtempo']['offen_am_start'] == s2
        # widersprüchlicher Cache (alter Startwert): ebenso gepflegt
        pg.sql("update schule.ziel_cache set ergebnis = jsonb_set(ergebnis, '{grundtempo,offen_am_start}', '166') where lernender_id = 2;")
        assert 'Cache gepflegt (Kind-ID 2)' in pg.sql(einsp)
        assert 'Cache gepflegt' not in pg.sql(einsp) and katalog() == f"1:{s1}:{round(s1 * 7 / 445, 9):.9f},2:{s2}:{round(s2 * 7 / 445, 9):.9f}"
        print(f'Paket bestanden: Startwerte {s1}/{s2} trotz neuer Etappen (Plausibilität +{d1}/+{d2}), Zweitlauf nichts, fehlender/widersprüchlicher Cache gepflegt')
    finally:
        pg.ende()


def sitzung(pg, sql):
    """zweite Sitzung im Hintergrund (eigene Verbindung); kehrt zurück, sobald sie die Sperre hält"""
    import subprocess
    import time
    f = Path(pg.dir) / 'zweite.sql'
    f.write_text(sql, encoding='utf-8')
    f.chmod(0o644)
    p = subprocess.Popen([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-f', str(f)],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    for _ in range(100):
        if text(pg, "select count(*) from pg_locks l join pg_class c on c.oid = l.relation where c.relname = 'lernender' and l.mode = 'RowShareLock' and l.pid <> pg_backend_pid();") != '0':
            break
        time.sleep(0.05)
    time.sleep(0.2)
    return p


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
