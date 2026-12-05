"""Test für COCKPIT-S4: tools/tests/cockpit_s4_einspielen.py, Migration 20261227_cockpit_s4.sql, Paket/Probe/Rücknahme unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; alter Stand = Live-md5 (5.12.); eine do-Anweisung ohne DROP/DELETE/Trigger; Edge unverändert.
Teil 2 (lokales PostgreSQL, NACHBAU – NICHT die echte Datenbank): Nachbau von COCKPIT-S3 (cockpit_s3_test.nachbau + S3 eingespielt).
  Vor S4: Verhalten der App 0.99.8 festhalten. Abbruch bei anderem Stand; Probe zurückgerollt; Einspielen (mit Selbsttest am Testkind), Zweitlauf.
  Danach: Einzelaufruf wie 0.99.8 (gleiche Felder + rest/abgelegt/aufgeloest/besprechung_offen); besprechung_id passend/anders; Sammelaufruf aufnehmen/entfernen
  (Duplikat, Fehler einer Etappe hält die übrigen nicht auf); letzte heraus -> leer aufgelöst, nicht „frühere“, Zurücknehmen in der vorigen weiter möglich;
  Wiederholung mit ursprünglichem geaendert; Eingabefehler; von im Cockpit; Rücknahme und Zweitlauf der Rücknahme.
Aufruf: python3 -I tools/tests/cockpit_s4_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import cockpit_s4_einspielen as E  # noqa: E402
import cockpit_s3_test as C3T  # noqa: E402
import cockpit_s2_test as C2T  # noqa: E402
import cockpit_s1_test as C1T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j, fehlerzeile = C1T.text, C1T.j, C1T.fehlerzeile


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/cockpit_s4_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    einsp = (AUS / 'cockpit_s4_einspielen.sql').read_text(encoding='utf-8')
    probe = (AUS / 'cockpit_s4_probe.sql').read_text(encoding='utf-8')
    rueck = (AUS / 'cockpit_s4_ruecknahme.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'PROBELAUF' not in einsp
    for t in (einsp, probe, rueck):
        code = ohne_kommentar(t)
        assert code.strip().startswith('do $ck4') and code.strip().endswith(';')
        assert not re.search(r'(?i)\bdrop\s+\w+|\bdelete\s+from\b|\btruncate\s|create trigger', code)
    assert (WURZEL / 'supabase/functions/lernen-api/index.ts').read_bytes().__len__() > 0
    print('Teil 1 bestanden: Dateien auf dem Stand, alter Stand = Live-md5, eine do-Anweisung ohne DROP/DELETE/Trigger')
    return einsp, probe, rueck


def api(pg, daten, fehler=None):
    return C2T.api(pg, 'schule_cockpit_besprechung_etappe', daten, fehler=fehler)


def teil2(einsp, probe, rueck):
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(T.pg_bin())
    try:
        C3T.nachbau(pg)
        pg.paket((AUS / 'cockpit_s3_einspielen.sql').read_text(encoding='utf-8'))
        assert text(pg, "select md5(prosrc) from pg_proc where oid = 'schule.cockpit_lesen(bigint)'::regprocedure;") == E.ALT_MD5_LIVE[E.F_LESEN]
        pg.sql(C2T.v(1, 101, False, tage=2) + C2T.v(1, 101, False, tage=3) + C2T.v(1, 111, False, tage=3))
        # Live-Lage 5.12. nachstellen: Testkind mit offener Besprechung (3 Etappen, nichts besprochen); Kind 1 mit abgelegter Besprechung,
        # in der fast alle Etappen entfernt sind und eine besprochen ist (dazu die offene von oben, damit Kind 1 auch eine offene hat)
        pg.sql(C2T.v(3, 101, False, tage=2))
        for i, lz in enumerate(('A', 'B', 'C')):
            api(pg, {'lernender_id': 3, 'anfrage_id': f'testkind-{i:04d}', 'einheit_id': 10, 'lernziel': lz})
        pg.sql("""insert into schule.cockpit_besprechung (lernender_id, von, angelegt_am, abgelegt_am) values (1, 'eltern:App', now() - interval '3 days', now() - interval '1 day');
insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_von, stufe, entfernt_am, besprochen_am)
select (select max(id) from schule.cockpit_besprechung where lernender_id = 1 and abgelegt_am is not null), 1, 11, lz, 'eltern:App', 2,
       case when lz = 'X' then null else now() - interval '1 day' end, case when lz = 'X' then now() - interval '2 days' end
  from unnest(array['X', 'Y']) lz;""")
        # Vorher (Stand 0.99.8): Kind 1 – Etappe A aufnehmen, Antwortform
        a0 = api(pg, {'lernender_id': 1, 'anfrage_id': 'vorher-0001', 'einheit_id': 10, 'lernziel': 'A'})
        assert a0['geaendert'] and set(a0) == {'ok', 'stand', 'geaendert', 'besprechung_id', 'etappe_id'}, a0
        b1 = a0['besprechung_id']
        # Abbrüche
        out = pg.sql("create or replace function schule.cockpit_besprechung_ablegen(p_b bigint) returns boolean language sql set search_path to '' as $$ select false $$;\n" + einsp, 'ERROR:')
        assert 'cockpit_besprechung_ablegen(bigint) nicht im geprüften Stand' in fehlerzeile(out), fehlerzeile(out)
        out = pg.sql("create or replace function schule.cockpit_besprechung_etappe_setzen(p_l bigint, p_e bigint, p_lz text, p_entfernen boolean, p_von text) returns jsonb "
                     "language sql set search_path to '' as $$ select '{}'::jsonb $$;\n" + einsp, 'ERROR:')
        assert 'cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text) nicht im geprüften Stand' in fehlerzeile(out), fehlerzeile(out)
        # Probe, Einspielen, Zweitlauf
        o = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'COCKPIT-S4 PROBELAUF bestanden – eingespielt; 2 Kinder gleich' in o and 'Selbsttest Testkind bestanden' in o and len(o) < 700, o
        assert text(pg, "select count(*) from information_schema.columns where table_name = 'cockpit_besprechung' and column_name = 'aufgeloest_am';") == '0'
        assert 'COCKPIT-S4 eingespielt' in pg.paket(einsp)
        assert 'COCKPIT-S4 schon eingespielt, nichts geändert' in pg.paket(einsp)
        assert text(pg, "select count(*) || '/' || count(*) filter (where abgelegt_am is null) from schule.cockpit_besprechung where lernender_id = 3;") == '1/1', 'Selbsttest hat nichts hinterlassen'
        print('Abbrüche, Probe (zurückgerollt), Einspielen mit Selbsttest, Zweitlauf bestanden:', o[o.index('COCKPIT-S4'):][:160])
        # Einzelaufruf wie 0.99.8 – zusätzliche Felder
        a = api(pg, {'lernender_id': 1, 'anfrage_id': 'einzel-0001', 'einheit_id': 10, 'lernziel': 'B'})
        assert a['geaendert'] and a['rest'] == 2 and a['besprechung_offen'] and not a['abgelegt'] and not a['aufgeloest'] and a['besprechung_id'] == b1, a
        c = j(pg, "select schule.cockpit_lesen(1)::text;")['besprechung']['offen']
        assert c['von'] == 'eltern:App' and c['etappen'] == 2, c
        # erwartete Besprechung: anders -> nichts; passend -> wirkt
        x = api(pg, {'lernender_id': 1, 'anfrage_id': 'erwartet-01', 'besprechung_id': b1 + 99, 'einheit_id': 10, 'lernziel': 'C'})
        assert x == {'ok': True, 'stand': 2, 'geaendert': False, 'grund': 'andere_besprechung', 'besprechung_id': b1, 'besprechung_offen': True}, x
        x = api(pg, {'lernender_id': 1, 'anfrage_id': 'erwartet-02', 'besprechung_id': b1, 'einheit_id': 10, 'lernziel': 'B', 'entfernen': True})
        assert x['geaendert'] and x['rest'] == 1 and x['besprechung_offen'], x
        # Wiederholung: ursprüngliches geaendert (true) + wiederholt
        w = api(pg, {'lernender_id': 1, 'anfrage_id': 'erwartet-02', 'besprechung_id': b1, 'einheit_id': 10, 'lernziel': 'B', 'entfernen': True})
        assert w['wiederholt'] and w['geaendert'] and w['rest'] == 1, w
        n = api(pg, {'lernender_id': 1, 'anfrage_id': 'erwartet-03', 'einheit_id': 10, 'lernziel': 'B', 'entfernen': True})
        assert not n['geaendert'] and n['grund'] == 'nicht in der Besprechung' and n['rest'] == 1
        w = api(pg, {'lernender_id': 1, 'anfrage_id': 'erwartet-03', 'einheit_id': 10, 'lernziel': 'B', 'entfernen': True})
        assert w['wiederholt'] and not w['geaendert'], 'nichts geändert bleibt nichts geändert'
        print('Einzelaufruf, besprechung_id (anders/passend), Wiederholung mit ursprünglichem geaendert bestanden')
        # Sammel aufnehmen: B, C, X, B doppelt, unbekannte Etappe
        s = api(pg, {'lernender_id': 1, 'anfrage_id': 'sammel-0001', 'etappen': [{'einheit_id': 10, 'lernziel': 'B'}, {'einheit_id': 10, 'lernziel': 'C'},
                                                                                 {'einheit_id': 11, 'lernziel': 'X'}, {'einheit_id': 10, 'lernziel': 'B'},
                                                                                 {'einheit_id': 10, 'lernziel': 'ZZ'}]})
        assert s['sammel'] and s['geaendert_anzahl'] == 3 and s['unveraendert_anzahl'] == 1 and s['fehler_anzahl'] == 1 and s['rest'] == 4, s
        assert s['ergebnisse'][4] == {'einheit_id': 10, 'lernziel': 'ZZ', 'ok': False, 'geaendert': False, 'fehler': 'Etappe nicht gefunden'}, s['ergebnisse'][4]
        # A besprechen; Sammel entfernen aller übrigen -> Besprechung abgelegt (A besprochen bleibt), nicht aufgelöst
        C2T.api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'anfrage_id': 'bespr-00001', 'besprechung_id': b1, 'einheit_id': 10, 'lernziel': 'A'})
        s = api(pg, {'lernender_id': 1, 'anfrage_id': 'sammel-0002', 'entfernen': True, 'etappen': [{'einheit_id': 10, 'lernziel': x} for x in ('B', 'C', 'A')]
                     + [{'einheit_id': 11, 'lernziel': 'X'}]})
        assert s['geaendert_anzahl'] == 3 and s['fehler_anzahl'] == 1 and 'schon besprochen' in s['ergebnisse'][2]['fehler'], s
        assert s['abgelegt'] and not s['aufgeloest'] and not s['besprechung_offen'] and s['rest'] == 1 and s['besprechung_id'] == b1, s
        # neue Besprechung, letzte heraus -> leer aufgelöst
        a = api(pg, {'lernender_id': 1, 'anfrage_id': 'neu-000001', 'einheit_id': 10, 'lernziel': 'B'})
        b2 = a['besprechung_id']; assert b2 != b1
        x = api(pg, {'lernender_id': 1, 'anfrage_id': 'neu-000002', 'einheit_id': 10, 'lernziel': 'B', 'entfernen': True})
        assert x['aufgeloest'] and not x['abgelegt'] and not x['besprechung_offen'] and x['rest'] == 0, x
        assert text(pg, f"select (aufgeloest_am is not null and abgelegt_am is not null)::text from schule.cockpit_besprechung where id = {b2};") == 'true'
        bl = C2T.api(pg, 'schule_cockpit_besprechung_lesen', {'lernender_id': 1})
        assert bl['besprechung'] is None and b2 not in [f['id'] for f in bl['fruehere']] and b1 in [f['id'] for f in bl['fruehere']], bl['fruehere']
        assert j(pg, "select schule.cockpit_lesen(1)::text;")['besprechung'] == {'offen': None, 'fruehere': 2}
        assert C2T.api(pg, 'schule_cockpit_besprechung_lesen', {'lernender_id': 1, 'besprechung_id': b2})['besprechung']['leer_aufgeloest'] is True
        # Zurücknehmen in b1 weiter möglich (b2 zählt nicht als zuletzt angelegte)
        z = C2T.api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'anfrage_id': 'zurueck-001', 'besprechung_id': b1, 'einheit_id': 10, 'lernziel': 'A', 'zurueck': True})
        assert z['geaendert'] and z['offen'], z
        print('Sammelaufruf (Duplikat, Fehler je Etappe), Ablegen, leer aufgelöst (nicht frühere, Kennzeichen, Zurücknehmen in der vorigen) bestanden')
        # Eingabefehler
        for d, f in (({'etappen': [], 'anfrage_id': 'fehler-0001'}, 'etappen: Liste'), ({'etappen': [{'einheit_id': 10}], 'anfrage_id': 'fehler-0002'}, 'jeder Eintrag'),
                     ({'etappen': [{'einheit_id': 10, 'lernziel': 'A'}], 'einheit_id': 10, 'anfrage_id': 'fehler-0003'}, 'entweder'),
                     ({'etappen': [{'einheit_id': 10, 'lernziel': 'A'}] * 61, 'anfrage_id': 'fehler-0004'}, 'etappen: Liste'),
                     ({'einheit_id': 10, 'lernziel': 'A', 'besprechung_id': 'x', 'anfrage_id': 'fehler-0005'}, 'besprechung_id: Zahl')):
            assert f in fehlerzeile(api(pg, dict(d, lernender_id=1), fehler='ERROR:')), d
        print('Eingabefehler bestanden')
        # Rücknahme, Zweitlauf der Rücknahme, Wiedereinspielen
        assert 'COCKPIT-S4 RÜCKNAHME zurückgenommen; leer aufgelöste Besprechungen: 1' in pg.paket(rueck)
        assert 'war schon zurückgenommen' in pg.paket(rueck)
        assert all(text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure({E.sq(f)});") == m for f, m in E.ALT_MD5_LIVE.items())
        assert 'COCKPIT-S4 eingespielt' in pg.paket(einsp)   # mit schon vorhandenen leer aufgelösten (der Vergleich rechnet sie heraus)
        print('Rücknahme (zurück auf Live-md5), Zweitlauf der Rücknahme, erneutes Einspielen bestanden')
    finally:
        pg.ende()


if __name__ == '__main__':
    e, p, r = teil1()
    teil2(e, p, r)
    print('OK')
