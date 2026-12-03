"""Test für ZD-S3b (Grundtempo aus dem Stand am Beginn des Starttags): tools/tests/zd_s3b_einspielen.py, tools/tests/aus/zd_s3b_*.sql.

Teil 1: Dateien auf dem Stand, Lese-Abfrage nur SELECT, Paket eine do-Anweisung ohne DROP/DELETE, Konstante oben, Bindung an die Live-Fingerabdrücke.
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten, aufbauend auf tools/tests/zd_s3_test.py): ZD-S3 eingespielt (belegte Werte 142/166);
  Lese-Abfrage: „offen jetzt“ = Feld ziel.offene_etappen (gleiche Regel wie ziel_rechnen_aus); eine neue eigene Landung heute senkt „offen jetzt“, aber
  nicht „offen am Beginn“; Paket-Variante mit den nachgerechneten Werten: Probelauf bestanden, Einspielen ändert nur Ziel 1, Zweitlauf nichts;
  falscher Startwert und falscher Fingerabdruck -> Abbruch, nichts geändert.
Aufruf: python3 -I tools/tests/zd_s3b_test.py   (endet mit OK)
"""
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


def variante(s1, s2, m1, m2):
    """Paket und Probe mit anderen Werten über --variante des Erzeugers in ein temporäres Verzeichnis (ausgelieferte Dateien bleiben unberührt)."""
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p = subprocess.run([sys.executable, '-I', 'tools/tests/zd_s3b_einspielen.py', '--variante', str(s1), str(s2), m1, m2, d], capture_output=True, text=True, cwd=str(WURZEL))
        assert p.returncode == 0, p.stderr
        return (Path(d) / 'zd_s3b_einspielen.sql').read_text(encoding='utf-8'), (Path(d) / 'zd_s3b_probe.sql').read_text(encoding='utf-8')


def lesen(pg):
    out = text(pg, (AUS / 'zd_s3b_startstand_lesen.sql').read_text(encoding='utf-8'))
    return {x['ziel_id']: x for x in (json.loads(z) for z in out.split('\n') if z.startswith('{'))}


def teil2():
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(T.pg_bin())
    try:
        Z3T.grundzustand(pg)
        pg.sql("alter table schule.testsitzung add column if not exists flug_geschafft boolean;")   # live seit AB-S Nachtrag
        m = [text(pg, f"select md5(bedingungen::text) from schule.ziel where id = {i};") for i in (1, 2)]
        e3, _ = Z3T.variante(m)
        pg.paket(e3)
        assert text(pg, "select string_agg(grund_offen::text, ',' order by id) from schule.ziel where status <> 'abgeloest';") == '142,166'
        r = lesen(pg)
        for zid in (1, 2):
            assert r[zid]['offen_jetzt'] == r[zid]['offen_jetzt_laut_ziel'], ('gleiche Regel wie ziel_rechnen_aus', r[zid])
        # eine eigene Landung jetzt in einem nicht gutgeschriebenen Pflicht-Flug von Ziel 1: offen jetzt -1, offen am Beginn unverändert
        kand = text(pg, """select f.thema_id || '|' || schule.thema_einheit(f.thema_id) || '|' || (q->>'lernziel')
                             from schule.schuljahr_fluege_alle(1, false) f
                             cross join lateral jsonb_array_elements((select e.inhalt->'etappen' from schule.einheit e where e.id = schule.thema_einheit(f.thema_id))) q
                            where f.mit_einheit and f.pflicht and f.schulart = 'gym_by' and f.klasse = 7 and not f.fertig and f.gelandet < f.etappen
                              and not exists (select 1 from schule.karte_stand k where k.lernender_id = 1 and k.einheit_id = schule.thema_einheit(f.thema_id)
                                                and k.lernziel = q->>'lernziel' and k.sitzt)
                            order by f.thema_id limit 1;""")
        if kand:
            th, e, lz = kand.split('|')
            pg.sql(f"""insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, landung_art, landung) values
                       (1, {e}, '{lz}', true, now(), 'direkt', jsonb_build_object('am', now()))
                       on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = now(), landung_art = 'direkt', landung = jsonb_build_object('am', now());""")
            pg.sql("select schule.ziel_pflegen(1);")
            r2 = lesen(pg)
            assert r2[1]['offen_jetzt'] == r[1]['offen_jetzt'] - 1 == r2[1]['offen_jetzt_laut_ziel'], (r[1], r2[1])
            assert r2[1]['offen_beim_setzen'] == r[1]['offen_beim_setzen'], (r[1], r2[1])
            assert any(int(x['einheit_id']) == int(e) and x['lernziel'] == lz and x['zaehlt'] and x['warum'] == 'zaehlt' for x in r2[1]['seit_setzen_gelandet']), r2[1]['seit_setzen_gelandet']
            r = r2
            print(f'Lese-Abfrage bestanden: offen jetzt = Ziel-Feld; Landung heute (Flug {e}, {lz}) senkt offen jetzt, nicht offen am Beginn')
        else:
            print('Lese-Abfrage: kein offener Pflicht-Flug im Nachbau für die Landungs-Prüfung')
        s1, s2 = r[1]['offen_beim_setzen'], r[2]['offen_beim_setzen']
        ziele = [(1, 1, m[0]), (2, 2, m[1])]
        # Fall Kind 2 wie live: gespeicherter Abendwert 166, aktueller Bestand eine Etappe weniger – die Weiche liest den gespeicherten Wert
        einsp, probe = variante(s1, s2, m[0], m[1])
        assert r[2]['offen_jetzt'] != 166 and r[2]['grund_offen_gespeichert'] == 166   # gespeicherter Abendwert ≠ aktueller Bestand (wie live 166/165)
        katalog = lambda: text(pg, "select string_agg(id || ':' || grund_offen || ':' || round(grund_tempo, 9), ',' order by id) from schule.ziel where status <> 'abgeloest';")  # noqa: E731
        k0 = katalog()
        # Platzhalter, falscher Startwert, falscher Fingerabdruck -> Abbruch, nichts geändert
        for t in variante('BITTE_EINTRAGEN', 'BITTE_EINTRAGEN', m[0], m[1]):
            pg.sql(t, 'Startwerte nicht eingetragen')
        pg.sql(variante(s1, s2 + 1, m[0], m[1])[0], 'nachgerechneter Bestand beim Setzen')
        pg.sql(variante(s1, s2, 'f' * 32, m[1])[0], 'ist nicht eines der belegten Ziele')
        for t in ((AUS / 'zd_s3b_einspielen.sql').read_text(encoding='utf-8'), (AUS / 'zd_s3b_probe.sql').read_text(encoding='utf-8')):
            pg.sql(t, 'ist nicht eines der belegten Ziele')     # ausgelieferte Dateien (Live-Fingerabdrücke, 147/171) gegen den Nachbau
        assert katalog() == k0
        out = pg.sql(probe, 'ZD-S3b PROBELAUF bestanden')
        assert katalog() == k0 and 'Kind-ID 1' in out
        out = pg.sql(einsp)
        assert 'ZD-S3b geändert' in out, out[-500:]
        assert katalog() == f"1:{s1}:{round(s1 * 7 / 445, 9):.9f},2:{s2}:{round(s2 * 7 / 445, 9):.9f}", katalog()
        assert j(pg, 'select schule.ziel_abruf(2);')['grundtempo']['offen_am_start'] == s2
        a = j(pg, 'select schule.ziel_abruf(1);')
        assert a['grundtempo']['offen_am_start'] == s1
        assert 'schon berichtigt, nichts geändert' in pg.sql(einsp)
        print(f'Paket bestanden: Variante mit nachgerechneten Startwerten ({s1}/{s2}), Probelauf zurückgerollt, beide Ziele berichtigt, Zweitlauf nichts; '
              'Platzhalter / falscher Startwert / Fingerabdruck -> Abbruch')
    finally:
        pg.ende()


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
