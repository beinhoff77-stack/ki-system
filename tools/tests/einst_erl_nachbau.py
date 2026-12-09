"""Gemeinsamer Nachbau für EINST-ERLASS und EINST-WDH2 (lokales PostgreSQL, erfundene Daten – NICHT die echte Datenbank).

Gebaut wird der Live-Stand vom 9.12.2026, soweit er für die zwei Pakete zählt:
  - Fach-Nachbau: WD-6-Nachbau + wd6_einspielen.sql + STUFE3-REGEL-Stelle + echtes WDH-R2-Paket (Zweig origin/helfer-wdh-r2) -> echte Texte von karte_buchen, karte_wdh_ereignis,
    karte_wdh_zaehler (md5 gegen live in LIVE unten)
  - EINST-S1 (Migration 20261226 wörtlich) mit Stummeln, Logins, den echten Leser-Funktionen
  - EINST-WDH vom 7.12. (Zweig origin/helfer-katalog-wdh-schalter, Einspiel-Datei): wdh_rueckfall, wdh_fragen_zaehlen, wd_regel/sterne_regel/einst_wert_fehler neu
  - die Katalogzeilen der Erlass-Regeln im Live-Zustand (Prüfsumme LIVE_ERLASS gegen live)
"""
import os
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import einst_s1_einspielen as S1E  # noqa: E402
import einst_s1_test as S1T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import wd6_test as W6T  # noqa: E402
import stufe3_regel_einspielen as S3  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
KB = 'schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'
LIVE = {KB: '0c3226bf108a394158edb286a86e6fe6', 'schule.karte_wdh_ereignis()': '80e2d20d3df01cae6795a2be342f19ad'}
LIVE_ERLASS = '14fb6315891b3019bb0cd3be0f64097a'      # md5 der zwei Katalogzeilen wdh_erlass_direkt/_sauber, live 9.12.2026 (ohne revision, geaendert_am)
LIVE_RF = '59d379bdb8ade83d7370f5201d230608'          # dito wdh_rueckfall
ROWMD5 = "(select md5(string_agg((to_jsonb(k) - 'revision' - 'geaendert_am')::text, '|' order by k.schluessel collate \"C\")) from schule.regel_katalog k where k.schluessel = any(array[{}]))"


def git_show(ref, pfad):
    p = subprocess.run(['git', '-C', str(WURZEL), 'show', f'{ref}:{pfad}'], capture_output=True, text=True)
    return p.stdout if p.returncode == 0 and p.stdout.strip() else None


def rowmd5(*keys):
    return ROWMD5.format(', '.join("'" + k + "'" for k in keys))


def bauen(port):
    """Startet das lokale PostgreSQL und baut den Live-Nachbau. Rückgabe: pg (am Ende pg.ende() rufen)."""
    r2 = git_show('origin/helfer-wdh-r2', 'supabase/migrations/20261229_wdh_r2.sql')
    wdh = git_show('origin/helfer-katalog-wdh-schalter', 'tools/tests/aus/einst_wdh_einspielen.sql')
    assert r2 and wdh, 'Zweige origin/helfer-wdh-r2 und origin/helfer-katalog-wdh-schalter müssen lesbar sein'
    os.environ['RB_PG_PORT'] = str(port)
    pg = T.PG(T.pg_bin())
    try:
        pg.sql(W6T.nachbau_sql() + W6T.GRUND)
        pg.paket((AUS / 'wd6_einspielen.sql').read_text(encoding='utf-8'))
        pg.sql("create or replace function schule.aufgabe_schwer_zaehlt(a schule.aufgabe) returns boolean language sql stable set search_path to '' as $$ select true $$;\n"
               f"do $x$ declare d text := pg_get_functiondef(to_regprocedure('{KB}')); begin execute replace(d, {S1E.sq(S3.ANKER)}, {S1E.sq(S3.NEU)}); end $x$;")
        pg.paket(r2)
        s = (WURZEL / S1T.W150).read_text(encoding='utf-8')
        ddl = s[s.index('create table if not exists schule.lern_login'):s.index('create table if not exists schule.lern_fehlversuch')]
        fn = '\n'.join(S1T.funktion(Path(v[0]).name if '/' in v[0] else v[0], v[1]) for v in S1E.VORAUS.values())
        werte = ',\n'.join(f"  ({S1E.sq(r['schluessel'])}, {S1E.jq(r['heutiger_wert'])}, 'Nachbau')" for r in S1E.katalog()['regeln'] if r['schluessel'] != 'leitplanke')
        pg.sql("create schema if not exists council; create schema if not exists api;\n"
               "do $r$ begin if not exists (select 1 from pg_roles where rolname = 'council_mcp') then create role council_mcp nologin; end if; end $r$;\n"
               "alter table schule.lernender add column if not exists aktiv boolean not null default true;\n"
               "create table if not exists schule.zugang (lernender_id bigint, nutzer_ref text);\n"
               "create table council.zugaenge (id bigint primary key, schluessel_hash text, aktiv boolean, rechte text[]);\n"
               "insert into council.zugaenge values (10, 'app-leiten', true, '{teilnehmen,leiten}'), (11, 'app-nur-teilnehmen', true, '{teilnehmen}');\n"
               "create function council.zugang(p text, p_recht text) returns bigint language plpgsql stable set search_path to '' as $$\n"
               "declare v bigint;\nbegin select z.id into v from council.zugaenge z where z.schluessel_hash = p and z.aktiv and p_recht = any(z.rechte);\n"
               "  if v is null then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if; return v; end $$;\n" + ddl + "\n"
               "insert into schule.lern_login (name, rolle, lernender_id, code_hash) values ('Elternteil', 'eltern', null, 'c1'), ('Lehrkraft fuer ein Kind', 'lehrer', 1, 'c2'), ('Kind 1', 'kind', 1, 'c3'), ('Lehrkraft', 'lehrer', null, 'c4');\n"
               "insert into schule.lern_sitzung (token_hash, login_id, laeuft_ab) select 't' || id, id, now() + interval '1 day' from schule.lern_login;\n"
               + fn + "\ninsert into schule.regel (schluessel, wert, hinweis) values\n" + werte + "\non conflict (schluessel) do update set wert = excluded.wert;\n"
               "create or replace function schule.wd_regel(p text, p_std integer) returns integer language sql stable set search_path to '' as $wd$\n  select coalesce((select (r.wert #>> '{}')::int from schule.regel r where r.schluessel = p), p_std);\n$wd$;\n"
               "create or replace function schule.sterne_regel(p text) returns integer language sql stable set search_path to '' as $st$\n  select coalesce((select (wert #>> '{}')::int from schule.regel where schluessel = p), 0) $st$;")
        pg.paket((WURZEL / 'supabase/migrations/20261226_einst_s1.sql').read_text(encoding='utf-8'))
        pg.paket(wdh)
        return pg
    except BaseException:
        pg.ende()
        raise


def scalar(pg, sql):
    p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-A', '-t', '-v', 'ON_ERROR_STOP=1', '-c', sql], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr[-2000:]
    return p.stdout.strip()


if __name__ == '__main__':
    pg = bauen(55480)
    try:
        for f, m in LIVE.items():
            print(f, scalar(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{f}')") == m)
        print('erlass', scalar(pg, 'select ' + rowmd5('wdh_erlass_direkt', 'wdh_erlass_sauber')), LIVE_ERLASS)
        print('rf', scalar(pg, 'select ' + rowmd5('wdh_rueckfall')), LIVE_RF)
        print(scalar(pg, "select count(*) from schule.regel_katalog"), scalar(pg, "select count(*) from schule.regel"))
    finally:
        pg.ende()
