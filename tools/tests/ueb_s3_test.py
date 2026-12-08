"""Test für UEB-S3 (Lesefeld `arten`): tools/tests/ueb_s3_einspielen.py, Migration 20270102_ueb_s3.sql, Pakete unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; je eine do-Anweisung ohne DROP/DELETE/Trigger/Index/Schreibzugriff; Lese-Datei nur SELECT; api und Edge unberührt.
Teil 2 (lokales PostgreSQL, NACHBAU – NICHT die echte Datenbank): Mini-Nachbau von schule (versuch, aufgabe, karte_stand, regel_protokoll, lernender) mit Platzhaltern für die Innenfunktionen von
  UEB-S1/S2; ueb_s2_karte steht im LIVE-Wortlaut (md5 01baa145…). Fälle: Zählweise (Tipp kein Fehler, Zweitversuche einzeln, Test, Bonus, Misch, Zähler A–E, seit), Summe = Gesamt = Zahl der
  Antworten (Aufgaben UND Fehler), unzuverlässige Zähler (zu groß 2147483648 und 1e30, negativ, Bruch, Text, Boolean, null, Liste/Zahl statt Objekt, unbekannter Buchstabe/Unterfeld, Überlauf erst in der Summe),
  Zähler größer als Übungsantworten (Aufgaben und falsch), Etappe/Misch unstimmig, Stufe außerhalb 1-3, kaputtes Regelprotokoll, unerwarteter Fehler: jeweils ueb_s3_arten NULL, `arten` fehlt, übrige Leiter-Antwort
  und Kind-Ansicht unverändert, nichts wirft. Dazu Probe (rollt zurück), Einspielen, Zweitlauf, Rücknahme (Wortlaut wie live), Abbruch bei fremdem Stand.
Aufruf: python3 -I tools/tests/ueb_s3_test.py   (endet mit OK; Teil 2 wird übersprungen, wenn kein Postgres da ist)
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
os.environ.setdefault('RB_PG_PORT', '55471')
import regelbezug_sql_test as T  # noqa: E402
import ueb_s3_einspielen as E  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
Z = {'faelle': 0}


def check(b, t):
    Z['faelle'] += 1
    assert b, t


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/ueb_s3_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    for name in ('ueb_s3_einspielen.sql', 'ueb_s3_probe.sql', 'ueb_s3_ruecknahme.sql'):
        t = (AUS / name).read_text(encoding='utf-8')
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert code.strip().startswith('do $ub3') and not re.search(r'(?i)\b(drop|delete|truncate|insert)\b|\balter\s+(table|function|schema|index|system)|create (unique )?index|create trigger|create table', code), name
        assert len(re.findall(r'(?m)^do \$', t)) == 1, name
    assert (WURZEL / 'supabase/migrations/20270102_ueb_s3.sql').read_text(encoding='utf-8') == (AUS / 'ueb_s3_einspielen.sql').read_text(encoding='utf-8')
    code = '\n'.join(z for z in (AUS / 'ueb_s3_lesen.sql').read_text(encoding='utf-8').split('\n') if not z.lstrip().startswith('--'))
    assert code.strip().startswith('select') and not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|perform)\b', code)
    for text in (E.pruefung_text(E.SEIT), E.arten_text(), E.NEU_KARTE2):   # die Funktionen selbst: nur lesend (Kommentare ausgenommen)
        c = '\n'.join(z.split('--')[0] for z in text.split('\n'))
        assert not re.search(r'(?i)\b(insert|update|delete|drop|truncate)\b|\balter\s+(table|function)', c)
    paket = (AUS / 'ueb_s3_einspielen.sql').read_text(encoding='utf-8')
    assert 'create or replace function api.' not in paket and 'create or replace function schule.ueb_s1_karte' not in paket and 'create or replace function schule.reise_karte' not in paket
    edge = (WURZEL / 'supabase/functions/lernen-api/index.ts').read_text(encoding='utf-8')
    assert 'UEB-S3' not in edge
    print('Teil 1 bestanden: Dateien auf dem Stand, je eine do-Anweisung ohne DROP/DELETE/Trigger/Index, nur lesend, api und Edge unberührt')


NACHBAU = r"""
create extension if not exists pgcrypto;
create schema schule; create schema api;
create table schule.lernender (id bigint primary key, aktiv boolean not null default true, ist_test boolean not null default false);
create table schule.aufgabe (id bigint primary key, pool text, stufe smallint);
create table schule.versuch (id bigserial primary key, lernender_id bigint not null, aufgabe_id bigint, testsitzung_id bigint, richtig boolean, misch boolean not null default false, hilfe smallint not null default 0);
create table schule.karte_stand (lernender_id bigint, einheit_id bigint, lernziel text, wdh_fragen jsonb, primary key (lernender_id, einheit_id, lernziel));
create table schule.regel_protokoll (id bigserial primary key, am timestamptz not null default now(), schluessel text not null, neu jsonb);
-- Platzhalter für die Innenfunktionen und die Kette api -> ueb_s1_karte -> ueb_s2_karte (nur Kopf und Weitergabe wie live)
create function schule.reise_karte(p_l bigint) returns jsonb language sql stable set search_path to '' as $$ select jsonb_build_object('kontinente', '[]'::jsonb, 'kind', p_l) $$;
create function schule.ueb_s2_etappen(p_l bigint) returns jsonb language sql stable set search_path to '' as $$ select '{}'::jsonb $$;
create function schule.ueb_s2_wdh_tage(p_l bigint) returns jsonb language sql stable set search_path to '' as $$ select jsonb_build_object('x', 1) $$;
create function schule.thema_einheit(p_t bigint) returns bigint language sql stable set search_path to '' as $$ select p_t $$;
create function schule.ueb_s1_karte(p_leiter boolean, p_l bigint) returns jsonb language plpgsql stable set search_path to '' set jit to 'off' as $f$
begin
  return schule.ueb_s2_karte(p_leiter, p_l);
end;
$f$;
create function api.schule_reise_karte(p_schluessel text, p_daten jsonb) returns jsonb language plpgsql security definer set search_path to '' as $f$
begin
  return schule.ueb_s1_karte(true, 1);
end;
$f$;
"""

DATEN = r"""
insert into schule.lernender (id, aktiv, ist_test) values (1, true, false), (2, true, false), (3, true, true), (4, true, false), (5, true, false), (6, false, false);
insert into schule.aufgabe (id, pool, stufe) values (1, 'uebung', 1), (2, 'uebung', 2), (3, 'uebung', 3), (4, 'bonus', 3), (5, 'test', 2), (6, 'korrektur', 2), (7, 'uebung', null), (8, 'uebung', 7), (9, 'uebung', 0);
-- Kind 1: Übung 10 (3 falsch, davon 1 Misch falsch; 1 richtig MIT Tipp = kein Fehler; 1 Zweitversuch falsch), Bonus 2 (1 falsch), Test 3 (1 falsch), Korrektur 1 (falsch); Stufen 1,2,3
insert into schule.versuch (lernender_id, aufgabe_id, testsitzung_id, richtig, misch, hilfe) values
 (1, 1, null, true, false, 0), (1, 1, null, false, false, 0), (1, 1, null, false, false, 0), (1, 2, null, true, false, 1), (1, 2, null, true, false, 0), (1, 2, null, false, true, 0),
 (1, 3, null, true, true, 0), (1, 3, null, true, false, 0), (1, 3, null, true, false, 0), (1, 7, null, true, false, 0),
 (1, 4, null, false, false, 0), (1, 4, null, true, false, 0),
 (1, 5, 11, true, false, 0), (1, 5, 11, false, false, 0), (1, 5, 12, true, false, 0), (1, 6, 12, false, false, 0);
-- Kind 1: Zähler (mehrere Karten): A richtig 2 falsch 1 tipp 1, B richtig 1, C falsch 1; leere Zähler und SQL-NULL sind gültig
insert into schule.karte_stand values (1, 10, 'a', '{"A": {"richtig": 1, "falsch": 1}, "B": {"richtig": 1}}'), (1, 10, 'b', '{"A": {"richtig": 1, "tipp": 1}, "C": {"falsch": 1}, "D": {}}'),
 (1, 10, 'd', null), (1, 10, 'e', '{}');
-- Kind 2: nur Übung 2 (1 falsch); Zähler (7) größer als die Übungsantworten -> keine Aufteilung (zaehler_groesser_als_uebung)
insert into schule.versuch (lernender_id, aufgabe_id, richtig) values (2, 1, true), (2, 2, false);
insert into schule.karte_stand values (2, 20, 'a', '{"A": {"richtig": 3, "falsch": 4}}');
-- Kind 3 (Testkind): nur Tests
insert into schule.versuch (lernender_id, aufgabe_id, testsitzung_id, richtig) values (3, 5, 31, false), (3, 5, 32, false);
-- Kind 5: Versuch auf eine fehlende Aufgabe (Stufe unbekannt, zählt als Übung)
insert into schule.versuch (lernender_id, aufgabe_id, richtig) values (5, 99, true), (5, 99, false);
-- Kinder 11-29: je drei Übungsantworten (alle richtig), dazu ein unzuverlässiger oder unstimmiger Zähler
insert into schule.lernender (id) select g from generate_series(11, 40) g;
insert into schule.versuch (lernender_id, aufgabe_id, richtig) select g, 1, true from generate_series(11, 29) g, generate_series(1, 3);
insert into schule.karte_stand values
 (11, 1, 'k', '{"A": {"richtig": 2147483648}}'), (12, 1, 'k', '{"A": {"richtig": 1e30}}'), (13, 1, 'k', '{"A": {"richtig": -1}}'), (14, 1, 'k', '{"A": {"richtig": 1.5}}'),
 (15, 1, 'k', '{"A": {"richtig": "3"}}'), (16, 1, 'k', '{"A": {"richtig": true}}'), (17, 1, 'k', '{"A": {"richtig": null}}'), (18, 1, 'k', '[]'), (19, 1, 'k', '5'),
 (20, 1, 'k', '{"F": {"richtig": 1}}'), (21, 1, 'k', '{"A": {"foo": 1}}'), (22, 1, 'k', '{"A": 5}'), (23, 1, 'k', 'null'),
 (24, 1, 'k', '{"A": {"richtig": 4}}'),                       -- 4 gezählte > 3 Übungsantworten
 (25, 1, 'k', '{"A": {"falsch": 1, "richtig": 1}}'),           -- 2 <= 3, aber falsch 1 > Übungs-falsch 0
 (26, 1, 'k', '{"A": {"richtig": 2}}'),                        -- wird unten (Kind 26) mit lauter Fehlern kombiniert: Etappe falsch > Etappe Aufgaben
 (28, 1, 'k', '{"A": {"richtig": 1000000}}'), (29, 1, 'k', '{"A": {"richtig": 1000001}}');   -- 1000000 gültig (aber größer als Übung), 1000001 ungültig
update schule.versuch set richtig = false where lernender_id = 26;
insert into schule.karte_stand select 27, g, 'k', '{"A": {"richtig": 1000000, "falsch": 1000000, "tipp": 1000000}, "E": {"tipp": 1000000}}'::jsonb from generate_series(1, 3000) g;   -- Überlauf erst in der Summe (int-Bereich)
insert into schule.versuch (lernender_id, aufgabe_id, richtig, misch) values (27, 1, true, false);
insert into schule.versuch (lernender_id, aufgabe_id, richtig, misch) values (30, 4, true, true), (31, 8, true, false), (31, 9, false, false), (31, 1, true, false);
-- Kind 30: nur eine Bonus-Mischantwort (Misch > Übung -> misch_unstimmig); Kind 31: Stufen 7 und 0 zählen nicht in den Mittelwert, nur Stufe 1
"""

FEHLER = {11: 'zaehler_ungueltig', 12: 'zaehler_ungueltig', 13: 'zaehler_ungueltig', 14: 'zaehler_ungueltig', 15: 'zaehler_ungueltig', 16: 'zaehler_ungueltig', 17: 'zaehler_ungueltig', 18: 'zaehler_ungueltig',
          19: 'zaehler_ungueltig', 20: 'zaehler_ungueltig', 21: 'zaehler_ungueltig', 22: 'zaehler_ungueltig', 23: 'zaehler_ungueltig', 24: 'zaehler_groesser_als_uebung', 25: 'zaehler_falsch_groesser_als_uebung',
          26: 'etappe_unstimmig', 27: 'zaehler_groesser_als_uebung', 28: 'zaehler_groesser_als_uebung', 29: 'zaehler_ungueltig', 30: 'misch_unstimmig', 2: 'zaehler_groesser_als_uebung'}
ALLE = (1, 2, 3, 4, 5, 30, 31) + tuple(range(11, 30)) + (40,)


def zeilen(j):
    return {x['art']: x for x in j}


def teil2():
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(bindir)
    try:
        def holen(sql):
            f = Path(pg.dir) / 'q.sql'; f.write_text(sql, encoding='utf-8'); os.chmod(f, 0o644)
            p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-t', '-A', '-v', 'ON_ERROR_STOP=1', '-f', str(f)], capture_output=True, text=True)
            assert p.returncode == 0, p.stderr[-2000:]
            return p.stdout.strip()

        def kmd5():
            return holen("select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')")

        def paket(name, fehler=None):
            return pg.sql((AUS / name).read_text(encoding='utf-8'), erwartet_fehler=fehler)

        def prue(k):
            return json.loads(holen(f"select schule.ueb_s3_pruefung({k})::text"))

        pg.sql(NACHBAU)
        pg.sql('create or replace function ' + E.KOPF_KARTE2.split('function ', 1)[1] + 'as $function$' + E.ALT + '$function$;')
        check(kmd5() == E.ALT_MD5, 'Nachbau: ueb_s2_karte md5 wie live')
        pg.sql(DATEN)
        les = json.loads(holen((AUS / 'ueb_s3_lesen.sql').read_text(encoding='utf-8')))
        check(les['fehlende_funktionen'] == [] and les['ueb_s3_vorhanden'] == [] and les['funktionen']['schule.ueb_s2_karte(boolean, bigint)']['md5_prosrc'] == E.ALT_MD5, 'Lesen: Stand wie erwartet')
        vor = {k: holen(f"select schule.ueb_s2_karte(true, {k})::text") for k in ALLE}
        vor_kind = {k: holen(f"select schule.ueb_s2_karte(false, {k})::text") for k in ALLE}
        api0 = holen("select md5(pg_get_functiondef('api.schule_reise_karte(text, jsonb)'::regprocedure))")
        s1_0 = holen("select md5(pg_get_functiondef('schule.ueb_s1_karte(boolean, bigint)'::regprocedure))")
        # Probe: rollt zurück, ändert nichts, meldet je Kind Aufteilung oder Grund
        out = pg.sql((AUS / 'ueb_s3_probe.sql').read_text(encoding='utf-8'), erwartet_fehler='UEB-S3 PROBELAUF bestanden')
        check(kmd5() == E.ALT_MD5 and holen("select count(*) from pg_proc where proname like 'ueb\\_s3\\_%'") == '0', 'Probe ändert nichts')
        check('K1 arten ok, ges 16/6 falsch' in out and 'K2 keine Aufteilung (zaehler_groesser_als_uebung)' in out and 'K11 keine Aufteilung (zaehler_ungueltig)' in out and 'Kinder mit Aufteilung' in out, 'Probe meldet je Kind: ' + out[-900:])
        # Einspielen (mit den kaputten Zählern im Bestand: kein Abbruch)
        out = paket('ueb_s3_einspielen.sql')
        check('UEB-S3 eingespielt' in out and kmd5() == E.stand()['karte2_neu'], 'Einspielen')
        check(holen("select md5(pg_get_functiondef('api.schule_reise_karte(text, jsonb)'::regprocedure))") == api0 and holen("select md5(pg_get_functiondef('schule.ueb_s1_karte(boolean, bigint)'::regprocedure))") == s1_0, 'api und ueb_s1_karte unberührt')
        check(holen("select count(*) from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname = 'schule' and p.proname like 'ueb\\_s3\\_%'") == '2', 'genau zwei neue Funktionen')
        check(holen("select count(*) from pg_proc p where p.proname like 'ueb\\_s3\\_%' and (p.provolatile <> 's' or p.prosecdef or p.proconfig is distinct from array['search_path=\"\"', 'jit=off'])") == '0', 'stable, nicht definer, search_path leer, jit off')
        check(holen("select string_agg(has_function_privilege('public', f, 'execute')::text, ',') from unnest(array['schule.ueb_s3_arten(bigint)', 'schule.ueb_s3_pruefung(bigint)']) f") == 'false,false', 'für public gesperrt')
        # Kind-Ansicht und Leiter-Antwort: Kind-Ansicht Byte für Byte gleich; Leiter-Antwort außer arten wie vorher
        for k in ALLE:
            check(holen(f"select schule.ueb_s2_karte(false, {k})::text") == vor_kind[k], f'Kind-Ansicht {k} gleich')
            check(holen(f"select (schule.ueb_s2_karte(true, {k}) - 'arten')::text") == holen(f"select ('{vor[k]}'::jsonb)::text"), f'Leiter-Antwort {k}: außer arten unverändert')
        # Kinder mit Aufteilung
        a = {k: json.loads(holen(f"select coalesce(schule.ueb_s2_karte(true, {k})->'arten', 'null'::jsonb)::text")) for k in ALLE}
        for k in ALLE:
            p = prue(k)
            if k in FEHLER:
                check(a[k] is None and p['arten'] is None and p['grund'] == FEHLER[k], f'Kind {k}: keine Aufteilung ({FEHLER[k]}), war {p}')
                check(holen(f"select schule.ueb_s3_arten({k}) is null") == 't' and holen(f"select schule.ueb_s2_karte(true, {k}) ? 'arten'") == 'f', f'Kind {k}: arten fehlt in der Antwort')
                continue
            arten = a[k]
            check(p['grund'] is None and p['arten'] == arten, f'Kind {k}: Aufteilung')
            check([x['art'] for x in arten] == ['etappe', 'bonus', 'wdh_a', 'wdh_b', 'wdh_c', 'wdh_d', 'wdh_e', 'misch', 'test', 'gesamt'], f'Reihenfolge Kind {k}')
            n = {x['art']: x['aufgaben'] for x in arten}; fl = {x['art']: x['falsch'] for x in arten}
            for nm, d in (('Aufgaben', n), ('Fehler', fl)):
                check(d['etappe'] + d['bonus'] + d['test'] + sum(d[f'wdh_{b}'] for b in 'abcde') == d['gesamt'], f'Summe = Gesamt ({nm}) Kind {k}')
            check(all(x['falsch'] <= x['aufgaben'] for x in arten) and all(('seit' in x) == x['art'].startswith('wdh_') for x in arten), f'falsch <= aufgaben, seit nur bei A-E, Kind {k}')
            check(all(x['stufe_mittel'] is None for x in arten if x['art'].startswith('wdh_')) and all(x['stufe_mittel'] is None or 1 <= x['stufe_mittel'] <= 3 for x in arten), f'Stufen Kind {k}')
        check(ALLE and sorted(k for k in ALLE if a[k] is not None) == [1, 3, 4, 5, 31, 40], 'genau diese Kinder haben eine Aufteilung')
        r1 = zeilen(a[1])
        check((r1['gesamt']['aufgaben'], r1['gesamt']['falsch']) == (16, 6), r1['gesamt'])
        check((r1['test']['aufgaben'], r1['test']['falsch']) == (4, 2) and (r1['bonus']['aufgaben'], r1['bonus']['falsch']) == (2, 1) and (r1['misch']['aufgaben'], r1['misch']['falsch']) == (2, 1), 'Test, Bonus, Misch')
        check([(r1[f'wdh_{b}']['aufgaben'], r1[f'wdh_{b}']['falsch']) for b in 'abcde'] == [(4, 1), (1, 0), (1, 1), (0, 0), (0, 0)], 'Zähler A-E')
        check(all(r1[f'wdh_{b}']['seit'] == '2026-12-05' for b in 'abcde'), 'seit: Rückfallwert ohne Regelprotokoll')
        check((r1['etappe']['aufgaben'], r1['etappe']['falsch']) == (4, 1), 'Etappe = 10 - 6 Zähler; falsch = 3 - 2')
        check(r1['etappe']['stufe_mittel'] == 2.0 and r1['gesamt']['stufe_mittel'] == round(32 / 15, 4), (r1['etappe'], r1['gesamt']))
        check(holen("select count(*) from schule.versuch where lernender_id = 1 and richtig is false") == '6', 'Fehler = richtig false (Tipp kein Fehler)')
        r3 = zeilen(a[3])
        check((r3['test']['aufgaben'], r3['test']['falsch'], r3['gesamt']['aufgaben'], r3['etappe']['aufgaben'], r3['etappe']['stufe_mittel']) == (2, 2, 2, 0, None), r3)
        check(all(x['aufgaben'] == 0 and x['falsch'] == 0 and x['stufe_mittel'] is None for x in a[4]), 'Kind ohne Antworten')
        r5 = zeilen(a[5])
        check((r5['etappe']['aufgaben'], r5['etappe']['falsch'], r5['etappe']['stufe_mittel'], r5['gesamt']['aufgaben']) == (2, 1, None, 2), r5)
        r31 = zeilen(a[31])
        check((r31['etappe']['aufgaben'], r31['etappe']['stufe_mittel'], r31['gesamt']['stufe_mittel']) == (3, 1.0, 1.0), 'Stufen 7 und 0 zählen nicht in den Mittelwert')
        # Zweitlauf
        check('schon eingespielt, nichts geändert' in paket('ueb_s3_einspielen.sql'), 'Zweitlauf')
        # seit aus dem Regelprotokoll; kaputte Einträge werfen nie (Rückfallwert)
        pg.sql("insert into schule.regel_protokoll (am, schluessel, neu) values ('2026-12-03 10:00+00', 'wdh_fragen_zaehlen', '{\"w\": 0}'), ('2026-12-01 10:00+00', 'andere', '{\"w\": 1}'), ('2026-12-07 22:30+00', 'wdh_fragen_zaehlen', '{\"w\": 1}')")
        seit = lambda: zeilen(json.loads(holen("select schule.ueb_s2_karte(true, 1)->'arten'")))['wdh_a']['seit']
        check(seit() == '2026-12-07', 'seit aus dem Protokoll')
        pg.sql("insert into schule.regel_protokoll (am, schluessel, neu) values ('infinity', 'wdh_fragen_zaehlen', '{\"w\": 1}'), ('1999-01-01 00:00+00', 'wdh_fragen_zaehlen', '\"x\"'), ('2026-12-06 00:00+00', 'wdh_fragen_zaehlen', '[1]')")
        check(seit() == '2026-12-07', 'seit: unendliche, Text- und Listeneinträge werden übergangen')
        pg.sql("insert into schule.regel_protokoll (am, schluessel, neu) values ('1999-01-01 00:00+00', 'wdh_fragen_zaehlen', '{\"w\": 1}')")
        check(seit() == '2026-12-05', 'seit: unplausibles Datum -> fester Wert')
        pg.sql("alter table schule.regel_protokoll rename column neu to neu_x")
        check(seit() == '2026-12-05' and prue(1)['arten'] is not None, 'seit: kaputte Tabelle (Spalte fehlt) -> fester Wert, Tabelle bleibt')
        pg.sql("alter table schule.regel_protokoll rename column neu_x to neu; delete from schule.regel_protokoll")
        # unerwarteter Fehler: nie nach oben, Leiter-Antwort bleibt, arten fehlt
        pg.sql("alter table schule.aufgabe rename column stufe to stufe_x")
        check(prue(1) == {'arten': None, 'grund': 'fehler'} and holen("select schule.ueb_s3_arten(1) is null") == 't', 'unerwarteter Fehler: grund fehler, ohne Wurf')
        check(holen("select (schule.ueb_s2_karte(true, 1) - 'arten')::text") == holen(f"select ('{vor[1]}'::jsonb)::text") and holen("select schule.ueb_s2_karte(true, 1) ? 'arten'") == 'f', 'unerwarteter Fehler: Leiter-Antwort ohne arten, sonst unverändert')
        pg.sql("alter table schule.aufgabe rename column stufe_x to stufe")
        check(prue(1)['arten'] is not None, 'nach dem Zurücksetzen wieder Aufteilung')
        # Rücknahme
        out = paket('ueb_s3_ruecknahme.sql')
        check(kmd5() == E.ALT_MD5 and 'zurückgenommen' in out, 'Rücknahme stellt den live-Wortlaut her')
        check(holen("select count(*) from pg_proc where proname like 'ueb\\_s3\\_%'") == '2', 'ueb_s3-Funktionen bleiben (kein DROP)')
        for k in ALLE:
            check(holen(f"select schule.ueb_s2_karte(true, {k})::text") == holen(f"select ('{vor[k]}'::jsonb)::text"), f'nach Rücknahme Antwort {k} wie vorher')
        check('war schon zurückgenommen' in paket('ueb_s3_ruecknahme.sql'), 'Rücknahme zweimal')
        paket('ueb_s3_einspielen.sql')
        check(kmd5() == E.stand()['karte2_neu'], 'erneut einspielen nach Rücknahme')
        # Abbrüche: nichts geändert
        paket('ueb_s3_ruecknahme.sql')
        pg.sql("create or replace function schule.ueb_s2_karte(p_leiter boolean, p_l bigint) returns jsonb language sql stable set search_path to '' as $$ select '{}'::jsonb $$;")
        fremd = kmd5()
        paket('ueb_s3_einspielen.sql', 'nichts geändert'); paket('ueb_s3_ruecknahme.sql', 'nichts geändert')
        check(kmd5() == fremd, 'Abbruch ändert nichts (fremder Stand)')
        pg.sql('create or replace function ' + E.KOPF_KARTE2.split('function ', 1)[1] + 'as $function$' + E.ALT + '$function$;')
        pg.sql("create or replace function schule.ueb_s3_arten(p_l bigint) returns jsonb language sql stable set search_path to '' as $$ select '[]'::jsonb $$;")
        paket('ueb_s3_einspielen.sql', 'nicht im geprüften Stand')
        check(kmd5() == E.ALT_MD5, 'Abbruch ändert nichts (fremde ueb_s3_arten)')
        pg.sql("drop function schule.ueb_s3_arten(bigint), schule.ueb_s3_pruefung(bigint);")
        # unerwarteter technischer Fehler (grund fehler) beim Einspielen ist ein MISSERFOLG: Probe und Einspielen brechen ab, nichts geändert
        pg.sql("alter table schule.aufgabe alter column stufe type text using stufe::text")
        paket('ueb_s3_probe.sql', 'unerwarteter technischer Fehler in der Prüfung (grund fehler)')
        paket('ueb_s3_einspielen.sql', 'unerwarteter technischer Fehler in der Prüfung (grund fehler)')
        check(kmd5() == E.ALT_MD5 and holen("select count(*) from pg_proc where proname like 'ueb\\_s3\\_%'") == '0', 'grund fehler beim Einspielen: Abbruch, nichts geändert')
        pg.sql("alter table schule.aufgabe alter column stufe type smallint using stufe::smallint; alter table schule.versuch rename column misch to misch_x;")
        paket('ueb_s3_einspielen.sql', 'Voraussetzung fehlt')
        check(kmd5() == E.ALT_MD5, 'Abbruch ändert nichts (Spalte fehlt)')
        print(f'Teil 2 bestanden ({Z["faelle"]} Prüfungen)')
    finally:
        pg.ende()


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
