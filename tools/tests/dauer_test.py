"""Test für DAUER-S (Bearbeitungszeit je Antwort): tools/tests/dauer_einspielen.py, Migration 20261219_dauer_s_antwortdauer.sql, Pakete aus/dauer_*.sql,
Edge-Funktion supabase/functions/lernen-api/index.ts (Textprüfung).

Teil 1: Pakete auf dem Stand, eine do-Anweisung, kein DROP/DELETE, Edge-Funktion setzt die Einstellungen nur für die zwei Antwort-Aktionen.
Teil 2 (lokales PostgreSQL, kleiner NACHBAU: schule.versuch mit den Live-Spalten und einem bestehenden BEFORE-INSERT-Trigger; erfundene Daten):
  Probelauf (direkt und in einer umschließenden Untertransaktion: gleiche Meldung, alles zurückgerollt); Einspielen; Zweitlauf; alte Zeilen bleiben null;
  Werte 0, 3 600 000, zu groß, negativ, Komma, Text, ohne Einstellung, zweite Zeile; Wie die Edge-Funktion: set_config in derselben Transaktion; Abbruchfälle.
Aufruf: python3 -I tools/tests/dauer_test.py   (endet mit OK)
"""
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import dauer_einspielen as E  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'


def text(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def fehlerzeile(out):
    z = [x for x in out.split('\n') if 'ERROR:' in x]
    return z[0] if z else ''


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/dauer_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'dauer_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'dauer_einspielen.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'DAUER-S PROBELAUF %s' in probe and "when n_ok = 11 then 'bestanden'" in probe and 'PROBELAUF' not in einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b', code)
        assert not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', code)
        assert code.strip().startswith('do $ds$') and code.strip().endswith('end $ds$;')
        assert "perform set_config('lock_timeout', '3s', true)" in code and 'create or replace function schule.' in code
        assert code.count('create or replace function') == 1      # keine bestehende Funktion wird ersetzt
    ts = (WURZEL / 'supabase/functions/lernen-api/index.ts').read_text(encoding='utf-8')
    assert "if (name === 'schule_uebung_pruefen' || name === 'schule_test_antwort') {" in ts
    assert "await tx`select set_config('schule.antwort_dauer', ${d}, true), set_config('schule.antwort_unterbrochen', ${u}, true)`" in ts
    assert "String(daten.dauer_ms) : '-'" in ts and "neu_zaehlen: true setzt den Starttag auf heute" in ts and 'Soll/Ist) heute neu' not in ts
    vm = re.search(r"^const VERSION = '0\.10\.(\d+)'$", ts, re.M)
    assert "// v0.10.0 (ausgeliefert" in ts and vm and int(vm.group(1)) >= 1 and '// v0.10.1 ' in ts   # 0.10.1 (DAUER-S) oder später
    assert ts.index("set local role council_mcp") < ts.index("set_config('schule.antwort_dauer'") < ts.index("select api.${name}")
    assert "const daten = b?.daten && typeof b.daten === 'object'" in ts   # unbekannte Felder gehen unverändert an die Datenbank (wie bisher)
    print('Teil 1 bestanden: Pakete auf dem Stand, eine do-Anweisung, kein DROP/DELETE, keine bestehende Funktion ersetzt, Edge-Funktion setzt die Einstellung')
    return probe, einsp


NACHBAU = """
create role anon nologin; create role authenticated nologin;
create schema schule;
create table schule.lernender (id bigint primary key, ist_test boolean not null default false);
create table schule.einheit (id bigint primary key, status text not null default 'freigegeben');
create table schule.aufgabe (id bigint primary key, einheit_id bigint references schule.einheit(id), pool text not null default 'uebung', freigegeben boolean not null default true);
create table schule.versuch (id bigserial primary key, lernender_id bigint not null references schule.lernender(id), aufgabe_id bigint not null references schule.aufgabe(id),
  testsitzung_id bigint, client_id text, antwort jsonb, richtig boolean not null, punkte int, punkte_max int, hilfe smallint, versuch_nr int, am timestamptz not null default now(),
  anlauf smallint, misch boolean not null default false, wertung_offen boolean, wertung_fest text, fehlbild_nr int, fehlbild text);
create function schule.versuch_hilfe_merken() returns trigger language plpgsql set search_path to '' as $$
begin perform set_config('schule.antwort_hilfe', coalesce(new.hilfe, 0)::text, true); return new; end $$;
create trigger versuch_hilfe_merken before insert on schule.versuch for each row execute function schule.versuch_hilfe_merken();
insert into schule.lernender values (1, false), (3, true);
insert into schule.einheit values (10, 'freigegeben');
insert into schule.aufgabe values (101, 10, 'uebung', true), (102, 10, 'test', true);
insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf) values (1, 101, true, 0, 1), (1, 102, false, 0, 1);
"""


def antwort(pg, dauer=None, unterbrochen=None, aufgabe=101):
    """Wie Edge-Funktion + Antwort-Funktion: in EINER Transaktion set_config, dann die Zeile."""
    d = '-' if dauer is None else str(dauer)            # wie die Edge-Funktion: '-' = nicht gemessen
    u = '-' if unterbrochen is None else str(unterbrochen).lower()
    return text(pg, f"select set_config('schule.antwort_dauer', '{d}', true), set_config('schule.antwort_unterbrochen', '{u}', true);\n"
                    f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf) values (1, {aufgabe}, true, 0, 1) "
                    f"returning coalesce(dauer_ms::text, '-') || '|' || coalesce(dauer_unterbrochen::text, '-');").split('\n')[-1]


def teil2(probe, einsp):
    pg = T.PG(T.pg_bin())
    fa = []
    try:
        pg.sql(NACHBAU)
        z = lambda: text(pg, "select md5(string_agg(v::text, '|' order by v.id)) || (select count(*) from pg_proc where pronamespace = 'schule'::regnamespace)::text "
                             "|| (select count(*) from information_schema.columns where table_name = 'versuch') from schule.versuch v;")
        z0 = z()
        out = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'DAUER-S PROBELAUF bestanden – angewandt; 11 von 11 Fällen ok; Zeilen mit Dauer: 0' in out, out
        # kein Testkind: Fälle ungeprüft -> NICHT vollständig, nie „bestanden“ (Gegenprüfung 1353)
        pg.sql("update schule.lernender set ist_test = false where id = 3;")
        o3 = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'DAUER-S PROBELAUF NICHT vollständig – angewandt; 0 von 11' in o3 and 'bestanden' not in o3, o3
        pg.sql("update schule.lernender set ist_test = true where id = 3;")
        meldung = out[out.index('DAUER-S PROBELAUF'):]
        assert len(meldung) < 600 and z() == z0
        out2 = fehlerzeile(pg.sql(f"do $u$ begin begin execute $p${probe}$p$; exception when others then raise exception '%', sqlerrm; end; end $u$;", 'ERROR:'))
        assert out2[out2.index('DAUER-S PROBELAUF'):] == meldung and z() == z0
        fa.append('Probelauf: 11 von 11 Fällen, Meldung < 600 Zeichen, gleich in einer Untertransaktion, alles zurückgerollt')
        assert 'DAUER-S eingespielt (Zeilen mit Dauer: 0)' in pg.paket(einsp)
        assert text(pg, "select count(*) from schule.versuch where dauer_ms is not null or dauer_unterbrochen is not null;") == '0'
        z1 = z()
        assert 'schon eingespielt, nichts geändert' in pg.paket(einsp) and z() == z1
        assert 'war schon eingespielt; 11 von 11' in fehlerzeile(pg.paket(probe, 'ERROR:')) and z() == z1
        fa.append('Einspielen; alte Zeilen bleiben null; Zweitlauf und Probe danach ändern nichts')
        for (d, u), soll in [((12345, False), '12345|false'), ((0, None), '0|-'), ((3600000, True), '3600000|true'), ((3600001, None), '-|-'),
                             ((-5, None), '-|-'), (('12.5', None), '-|-'), (('abc', 'ja'), '-|-'), ((None, None), '-|-'), ((None, True), '-|true'),
                             (('00042', None), '42|-')]:
            assert antwort(pg, d, u) == soll, (d, u, antwort(pg, d, u))
        assert antwort(pg, 900, aufgabe=102) == '900|-'        # Test-Aufgabe: derselbe Weg
        # zweite Zeile in derselben Transaktion bekommt den Wert nicht; neue Transaktion ohne Einstellung: null
        r = text(pg, "select set_config('schule.antwort_dauer', '777', true);\n"
                     "insert into schule.versuch (lernender_id, aufgabe_id, richtig) values (1, 101, true);\n"
                     "insert into schule.versuch (lernender_id, aufgabe_id, richtig) values (1, 101, false) returning coalesce(dauer_ms::text, '-');").split('\n')[-1]
        assert r == '-' and text(pg, "select dauer_ms from schule.versuch order by id desc offset 1 limit 1;") == '777'
        assert text(pg, "insert into schule.versuch (lernender_id, aufgabe_id, richtig) values (1, 101, true) returning coalesce(dauer_ms::text, '-');").split('\n')[-1] == '-'
        # Gegenprüfung 1351: test_antwort_intern überschreibt eine vorhandene Testantwort im Konfliktzweig -> beide Felder gemeinsam erneuern
        pg.sql("create unique index versuch_test_einmal on schule.versuch (testsitzung_id, aufgabe_id) where testsitzung_id is not null;")

        def test_antwort(ts, a, antw, dauer=None, unterbrochen=None):
            d = '-' if dauer is None else str(dauer); u = '-' if unterbrochen is None else str(unterbrochen).lower()
            return text(pg, f"select set_config('schule.antwort_dauer', '{d}', true), set_config('schule.antwort_unterbrochen', '{u}', true);\n"
                            f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, testsitzung_id, antwort) values (1, {a}, true, {ts}, '\"{antw}\"') "
                            "on conflict (testsitzung_id, aufgabe_id) where testsitzung_id is not null do update set antwort = excluded.antwort, "
                            "richtig = excluded.richtig, punkte = excluded.punkte, am = excluded.am "
                            "returning coalesce(dauer_ms::text, '-') || '|' || coalesce(dauer_unterbrochen::text, '-');").split('\n')[-1]
        assert test_antwort(77, 102, 'a', 1000, True) == '1000|true'
        assert test_antwort(77, 102, 'b', 4200, False) == '4200|false'       # geänderte Antwort: beide Felder neu
        assert test_antwort(77, 102, 'b', 9999, True) == '4200|false'        # unveränderter Wiederholungsaufruf: bleibt
        assert test_antwort(77, 102, 'c') == '-|-'                           # geändert, ohne Messung: beide leer (nicht die alte Dauer)
        assert test_antwort(77, 101, 'x', 500) == '500|-' and test_antwort(78, 102, 'y', 600) == '600|-'   # andere Zeilen: eigene Werte
        assert text(pg, "select dauer_ms from schule.versuch where testsitzung_id = 77 and aufgabe_id = 102;") == ''
        # eine andere Zeile, deren Antwort in derselben Transaktion geändert wird, bekommt den gemerkten Wert nicht; Updates anderer Spalten: nichts
        r = text(pg, "select set_config('schule.antwort_dauer', '321', true), set_config('schule.antwort_unterbrochen', '-', true);\n"
                     "insert into schule.versuch (lernender_id, aufgabe_id, richtig, testsitzung_id, antwort) values (1, 101, true, 79, '\"z\"');\n"
                     "update schule.versuch set antwort = '\"q\"' where testsitzung_id = 78 and aufgabe_id = 102;\n"
                     "update schule.versuch set wertung_fest = 'eigen' where testsitzung_id = 79;\n"
                     "select string_agg(coalesce(dauer_ms::text, '-'), ',' order by testsitzung_id) from schule.versuch where testsitzung_id in (78, 79);").split('\n')[-1]
        assert r == '600,321', r
        fa.append('geänderte Testantwort (Konfliktzweig): beide Felder gemeinsam erneuert; unverändert: bleibt; ohne Messung: leer; fremde Zeilen unberührt')
        fa.append('Werte: 0 … 3 600 000 gespeichert, sonst null; unterbrochen nur true/false; Test-Aufgabe gleich; zweite Zeile und neue Transaktion: null')

        def negativ(vor, erwartet, was):
            out = pg.sql(f"do $n$ begin {vor} execute $p${einsp}$p$; raise exception 'NEGATIV DURCHGELAUFEN'; end $n$;", 'ERROR:')
            assert erwartet in fehlerzeile(out), (was, fehlerzeile(out)[:1500])
            fa.append(f'Abbruch: {was}')
        negativ("alter trigger versuch_dauer on schule.versuch rename to versuch_dauer_x;", 'Zwischenzustand', 'Trigger fehlt bei vorhandenen Spalten')
        negativ("alter table schule.versuch alter column dauer_ms set default 0;", 'nur teilweise', 'Spalte mit Default')
        negativ("create or replace function schule.versuch_dauer_merken() returns trigger language plpgsql set search_path to '' as $f$ begin return new; end $f$;",
                'nicht im neuen Stand', 'Funktion fremd')
    finally:
        pg.ende()
    return fa


def main():
    probe, einsp = teil1()
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    for z in teil2(probe, einsp):
        print('  ok –', z)
    print('OK')


if __name__ == '__main__':
    main()
