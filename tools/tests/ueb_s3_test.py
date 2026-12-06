"""Test für UEB-S3 (Lesefeld `arten`): tools/tests/ueb_s3_einspielen.py, Migration 20270102_ueb_s3.sql, Pakete unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; je eine do-Anweisung ohne DROP/DELETE/Trigger/Index/Schreibzugriff; Lese-Datei nur SELECT; api und Edge unberührt.
Teil 2 (lokales PostgreSQL, NACHBAU – NICHT die echte Datenbank): Mini-Nachbau von schule (versuch, aufgabe, karte_stand, regel_protokoll, lernender) mit Platzhaltern für die Innenfunktionen von
  UEB-S1/S2; ueb_s2_karte steht im LIVE-Wortlaut (md5 01baa145…). Fälle: Zählweise (Tipp kein Fehler, Zweitversuche einzeln, Test, Bonus, Misch, Zähler A–E, seit), Summe = Gesamt = Zahl der
  Antworten, Etappenfragen nie negativ (Zähler größer als Übungsantworten), kaputte Zählerwerte, Kind ohne Antworten, Kind-Ansicht Byte für Byte gleich und ohne `arten`, Leiter-Antwort = bisher + arten,
  Probe (rollt zurück), Einspielen, Zweitlauf, Rücknahme (Wortlaut wie live), Abbruch bei fremdem Stand, Probe ohne Regelprotokoll-Eintrag.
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
    for text in (E.arten_text(E.SEIT), E.NEU_KARTE2):   # die Funktionen selbst: nur lesend (Kommentare ausgenommen)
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
insert into schule.aufgabe (id, pool, stufe) values (1, 'uebung', 1), (2, 'uebung', 2), (3, 'uebung', 3), (4, 'bonus', 3), (5, 'test', 2), (6, 'korrektur', 2), (7, 'uebung', null);
-- Kind 1: Übung 10 (3 falsch, davon 1 Misch falsch; 1 richtig MIT Tipp = kein Fehler; 1 Zweitversuch falsch), Bonus 2 (1 falsch), Test 3 (1 falsch), Korrektur 1 (falsch); Stufen 1,2,3
insert into schule.versuch (lernender_id, aufgabe_id, testsitzung_id, richtig, misch, hilfe) values
 (1, 1, null, true, false, 0), (1, 1, null, false, false, 0), (1, 1, null, false, false, 0), (1, 2, null, true, false, 1), (1, 2, null, true, false, 0), (1, 2, null, false, true, 0),
 (1, 3, null, true, true, 0), (1, 3, null, true, false, 0), (1, 3, null, true, false, 0), (1, 7, null, true, false, 0),
 (1, 4, null, false, false, 0), (1, 4, null, true, false, 0),
 (1, 5, 11, true, false, 0), (1, 5, 11, false, false, 0), (1, 5, 12, true, false, 0), (1, 6, 12, false, false, 0);
-- Kind 1: Zähler (zwei Karten): A richtig 2 falsch 1 tipp 1, B richtig 1, C falsch 1; kaputte Werte werden ignoriert
insert into schule.karte_stand values (1, 10, 'a', '{"A": {"richtig": 1, "falsch": 1}, "B": {"richtig": 1}}'), (1, 10, 'b', '{"A": {"richtig": 1, "tipp": 1}, "C": {"falsch": 1}, "D": {"richtig": "x", "falsch": -3}, "E": 5}'),
 (1, 10, 'c', '[]'), (1, 10, 'd', null), (1, 10, 'e', '{}');
-- Kind 2: nur Übung 2 (1 falsch); Zähler größer als die Übungsantworten (Etappenfragen darf nicht negativ werden)
insert into schule.versuch (lernender_id, aufgabe_id, richtig) values (2, 1, true), (2, 2, false);
insert into schule.karte_stand values (2, 20, 'a', '{"A": {"richtig": 3, "falsch": 4}}');
-- Kind 3 (Testkind): nur Tests
insert into schule.versuch (lernender_id, aufgabe_id, testsitzung_id, richtig) values (3, 5, 31, false), (3, 5, 32, false);
-- Kind 5: Versuch auf eine fehlende Aufgabe (Stufe unbekannt, zählt als Übung)
insert into schule.versuch (lernender_id, aufgabe_id, richtig) values (5, 99, true), (5, 99, false);
"""


def zeilen(j):
    return {x['art']: x for x in j}


def teil2():
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(bindir)
    try:
        def abfrage(sql):
            return json.loads(pg.sql(f"\\pset tuples_only on\n\\pset format unaligned\n{sql}").strip().splitlines()[-1]) if False else None

        def holen(sql):
            f = Path(pg.dir) / 'q.sql'; f.write_text(sql, encoding='utf-8'); os.chmod(f, 0o644)
            p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-t', '-A', '-v', 'ON_ERROR_STOP=1', '-f', str(f)], capture_output=True, text=True)
            assert p.returncode == 0, p.stderr[-2000:]
            return p.stdout.strip()

        def kmd5():
            return holen("select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')")

        pg.sql(NACHBAU)
        # ueb_s2_karte im LIVE-Wortlaut
        pg.sql('create or replace function ' + E.KOPF_KARTE2.split('function ', 1)[1] + 'as $function$' + E.ALT + '$function$;')
        check(kmd5() == E.ALT_MD5, 'Nachbau: ueb_s2_karte md5 wie live')
        pg.sql(DATEN)
        # Vorbedingung: Lese-Datei (nur SELECT) im Nachbau
        les = json.loads(holen((AUS / 'ueb_s3_lesen.sql').read_text(encoding='utf-8')))
        check(les['fehlende_funktionen'] == [] and les['ueb_s3_vorhanden'] == [] and les['funktionen']['schule.ueb_s2_karte(boolean, bigint)']['md5_prosrc'] == E.ALT_MD5, 'Lesen: Stand wie erwartet')
        vor = {k: holen(f"select schule.ueb_s2_karte(true, {k})::text") for k in (1, 2, 3, 4, 5)}
        vor_kind = {k: holen(f"select schule.ueb_s2_karte(false, {k})::text") for k in (1, 2, 3, 4, 5)}
        api0 = holen("select md5(pg_get_functiondef('api.schule_reise_karte(text, jsonb)'::regprocedure))")
        s1_0 = holen("select md5(pg_get_functiondef('schule.ueb_s1_karte(boolean, bigint)'::regprocedure))")
        # Probe: rollt zurück, ändert nichts
        out = pg.sql((AUS / 'ueb_s3_probe.sql').read_text(encoding='utf-8'), erwartet_fehler='UEB-S3 PROBELAUF bestanden')
        check(kmd5() == E.ALT_MD5 and holen("select to_regprocedure('schule.ueb_s3_arten(bigint)') is null") == 't', 'Probe ändert nichts')
        check('K1 ges 16' in out and 'K2 ges 2 (Etappenfragen auf 0 begrenzt)' in out, 'Probe meldet je Kind')
        # Einspielen
        out = pg.sql((AUS / 'ueb_s3_einspielen.sql').read_text(encoding='utf-8'))
        check('UEB-S3 eingespielt' in out and kmd5() == E.stand()['karte2_neu'], 'Einspielen')
        check(holen("select md5(pg_get_functiondef('api.schule_reise_karte(text, jsonb)'::regprocedure))") == api0 and holen("select md5(pg_get_functiondef('schule.ueb_s1_karte(boolean, bigint)'::regprocedure))") == s1_0,
              'api und ueb_s1_karte unberührt')
        check(holen("select count(*) from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname = 'schule' and p.proname like 'ueb\\_s3\\_%'") == '1', 'genau eine neue Funktion')
        check(holen("select string_agg(has_function_privilege(r, 'schule.ueb_s3_arten(bigint)', 'execute')::text, ',') from (values ('public'), ('postgres')) x(r)").startswith('false'), 'ueb_s3_arten für public gesperrt')
        # Kind-Ansicht unverändert, Leiter-Antwort = bisher + arten
        for k in (1, 2, 3, 4, 5):
            check(holen(f"select schule.ueb_s2_karte(false, {k})::text") == vor_kind[k], f'Kind-Ansicht {k} Byte für Byte gleich')
            check(holen(f"select (schule.ueb_s2_karte(true, {k}) - 'arten')::text") == holen(f"select ('{vor[k]}'::jsonb)::text"), f'Leiter-Antwort {k}: außer arten unverändert')
            check(holen(f"select schule.ueb_s2_karte(false, {k}) ? 'arten'") == 'f', f'Kind {k}: kein arten in der Kind-Ansicht')
        a = {k: json.loads(holen(f"select schule.ueb_s2_karte(true, {k})->'arten'")) for k in (1, 2, 3, 4, 5)}
        for k, arten in a.items():
            check([x['art'] for x in arten] == ['etappe', 'bonus', 'wdh_a', 'wdh_b', 'wdh_c', 'wdh_d', 'wdh_e', 'misch', 'test', 'gesamt'], f'Reihenfolge Kind {k}')
            n = {x['art']: x['aufgaben'] for x in arten}
            su = n['etappe'] + n['bonus'] + n['test'] + sum(n[f'wdh_{b}'] for b in 'abcde')
            check(su == n['gesamt'] or (k == 2 and n['etappe'] == 0 and su > n['gesamt']), f'Summe = Gesamt Kind {k}')
            check(all(x['falsch'] <= x['aufgaben'] for x in arten) and all(('seit' in x) == x['art'].startswith('wdh_') for x in arten), f'falsch <= aufgaben, seit nur bei A-E, Kind {k}')
            check(all(x['stufe_mittel'] is None for x in arten if x['art'].startswith('wdh_')), f'A-E ohne Stufe Kind {k}')
        r1 = zeilen(a[1])
        # Kind 1: gesamt 16 (6 falsch): Übung ohne Test/Bonus = 10, Bonus 2, Test 4 (3 Test + 1 Korrektur); A: 1+1+1+1=... A richtig 2, falsch 1, tipp 1 = 4; B 1; C 1
        check((r1['gesamt']['aufgaben'], r1['gesamt']['falsch']) == (16, 6), r1['gesamt'])
        check((r1['test']['aufgaben'], r1['test']['falsch']) == (4, 2) and (r1['bonus']['aufgaben'], r1['bonus']['falsch']) == (2, 1), 'Test und Bonus')
        check((r1['misch']['aufgaben'], r1['misch']['falsch']) == (2, 1), 'Misch')
        check([(r1[f'wdh_{b}']['aufgaben'], r1[f'wdh_{b}']['falsch']) for b in 'abcde'] == [(4, 1), (1, 0), (1, 1), (0, 0), (0, 0)], 'Zähler A-E, kaputte Werte ignoriert')
        check(all(r1[f'wdh_{b}']['seit'] == '2026-12-05' for b in 'abcde'), 'seit: Rückfallwert ohne Regelprotokoll')
        check((r1['etappe']['aufgaben'], r1['etappe']['falsch']) == (4, 1), 'Etappe = 10 - 6 Zähler; falsch = 4 - 3')
        check(r1['etappe']['stufe_mittel'] == 2.0 and r1['gesamt']['stufe_mittel'] == round(32 / 15, 4), (r1['etappe'], r1['gesamt']))
        # Tipp: die richtige Antwort mit Tipp (Kind 1, Aufgabe 2) ist kein Fehler: falsch gesamt = 6 (nicht 7)
        check(holen("select count(*) from schule.versuch where lernender_id = 1 and richtig is false") == '6', 'Fehler = richtig false')
        # Kind 2: Zähler (7) größer als Übungsantworten (2): Etappe 0, nie negativ, falsch <= aufgaben
        r2 = zeilen(a[2])
        check((r2['etappe']['aufgaben'], r2['etappe']['falsch']) == (0, 0) and r2['gesamt']['aufgaben'] == 2 and r2['wdh_a']['aufgaben'] == 7, r2)
        # Kind 3 (Testkind): nur Tests; Etappe 0 und ohne Stufe
        r3 = zeilen(a[3])
        check((r3['test']['aufgaben'], r3['test']['falsch'], r3['gesamt']['aufgaben'], r3['etappe']['aufgaben'], r3['etappe']['stufe_mittel']) == (2, 2, 2, 0, None), r3)
        # Kind 4: keine Antworten: alles 0, stufe null
        r4 = zeilen(a[4])
        check(all(x['aufgaben'] == 0 and x['falsch'] == 0 and x['stufe_mittel'] is None for x in a[4]), r4)
        # Kind 5: Aufgabe fehlt: Stufe unbekannt (null), Antworten zählen
        r5 = zeilen(a[5])
        check((r5['etappe']['aufgaben'], r5['etappe']['falsch'], r5['etappe']['stufe_mittel'], r5['gesamt']['aufgaben']) == (2, 1, None, 2), r5)
        # Zweitlauf: nichts geändert
        out = pg.sql((AUS / 'ueb_s3_einspielen.sql').read_text(encoding='utf-8'))
        check('schon eingespielt, nichts geändert' in out, 'Zweitlauf')
        # seit aus dem Regelprotokoll (erster Eintrag w = 1); Eintrag w = 0 und andere Schlüssel zählen nicht
        pg.sql("insert into schule.regel_protokoll (am, schluessel, neu) values ('2026-12-03 10:00+00', 'wdh_fragen_zaehlen', '{\"w\": 0}'), ('2026-12-01 10:00+00', 'andere', '{\"w\": 1}'), ('2026-12-07 22:30+00', 'wdh_fragen_zaehlen', '{\"w\": 1}')")
        check(zeilen(json.loads(holen("select schule.ueb_s2_karte(true, 1)->'arten'")))['wdh_a']['seit'] == '2026-12-07', 'seit aus dem Protokoll')
        # Rücknahme: Wortlaut wie live; ueb_s3_arten bleibt
        out = pg.sql((AUS / 'ueb_s3_ruecknahme.sql').read_text(encoding='utf-8'))
        check(kmd5() == E.ALT_MD5 and 'zurückgenommen' in out, 'Rücknahme stellt den live-Wortlaut her')
        check(holen("select to_regprocedure('schule.ueb_s3_arten(bigint)') is not null") == 't', 'ueb_s3_arten bleibt (kein DROP)')
        for k in (1, 2, 3, 4, 5):
            check(holen(f"select schule.ueb_s2_karte(true, {k})::text") == holen(f"select ('{vor[k]}'::jsonb)::text"), f'nach Rücknahme Antwort {k} wie vorher')
        out = pg.sql((AUS / 'ueb_s3_ruecknahme.sql').read_text(encoding='utf-8'))
        check('war schon zurückgenommen' in out, 'Rücknahme zweimal')
        # erneut einspielen (ueb_s3_arten schon da, ueb_s2_karte alt): erlaubt
        pg.sql((AUS / 'ueb_s3_einspielen.sql').read_text(encoding='utf-8'))
        check(kmd5() == E.stand()['karte2_neu'], 'erneut einspielen nach Rücknahme')
        # Abbrüche: fremder Stand von ueb_s2_karte, fremde ueb_s3_arten, Voraussetzung fehlt – jeweils nichts geändert
        pg.sql((AUS / 'ueb_s3_ruecknahme.sql').read_text(encoding='utf-8'))
        pg.sql("create or replace function schule.ueb_s2_karte(p_leiter boolean, p_l bigint) returns jsonb language sql stable set search_path to '' as $$ select '{}'::jsonb $$;")
        fremd = kmd5()
        pg.sql((AUS / 'ueb_s3_einspielen.sql').read_text(encoding='utf-8'), erwartet_fehler='nichts geändert')
        pg.sql((AUS / 'ueb_s3_ruecknahme.sql').read_text(encoding='utf-8'), erwartet_fehler='nichts geändert')
        check(kmd5() == fremd, 'Abbruch ändert nichts (fremder Stand)')
        pg.sql('create or replace function ' + E.KOPF_KARTE2.split('function ', 1)[1] + 'as $function$' + E.ALT + '$function$;')
        pg.sql("create or replace function schule.ueb_s3_arten(p_l bigint) returns jsonb language sql stable set search_path to '' as $$ select '[]'::jsonb $$;")
        pg.sql((AUS / 'ueb_s3_einspielen.sql').read_text(encoding='utf-8'), erwartet_fehler='nicht im geprüften Stand')
        check(kmd5() == E.ALT_MD5, 'Abbruch ändert nichts (fremde ueb_s3_arten)')
        pg.sql("drop function schule.ueb_s3_arten(bigint); alter table schule.versuch rename column misch to misch_x;")
        pg.sql((AUS / 'ueb_s3_einspielen.sql').read_text(encoding='utf-8'), erwartet_fehler='Voraussetzung fehlt')
        check(kmd5() == E.ALT_MD5, 'Abbruch ändert nichts (Spalte fehlt)')
        print(f'Teil 2 bestanden ({Z["faelle"]} Prüfungen)')
    finally:
        pg.ende()


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
