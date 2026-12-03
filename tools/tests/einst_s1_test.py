"""Test für EINST-S1: tools/tests/einst_s1_einspielen.py, Migration 20261226_einst_s1.sql, Pakete und Lese-Datei unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; Katalog = JSON (64 Schlüssel), schreibbar genau die 15 Stufe-1-Werte; eine do-Anweisung ohne DROP/DELETE/Trigger; Lese-Datei nur
  SELECT; Edge kennt die zwei Aktionen.
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten – NICHT die echte Datenbank): schule.regel mit den heutigen Werten, Lern-Zugänge und Council-Stummel,
  die Rechte-Funktionen WÖRTLICH aus den Migrationen (damit die md5-Bindung greift).
  Abbruch bei anderem Stand einer Rechte-Funktion; Probe bestanden und zurückgerollt; Einspielen, Zweitlauf; Berechtigung (Eltern/Lehrer für alle Kinder ja;
  an ein Kind gebundener Lehrer, Kind, Council ohne „leiten“ nein; ohne Anmeldung nein); setzen: A→B→A mit Revision, Wiederholung, andere Nutzlast,
  Gleichzeitigkeit (zwei Aufrufe mit alter Revision, echt parallel), falscher Typ/Ganzzahl/Schritt/Bereich/null, fremder Schlüssel, gesperrt, nicht
  freigegebene Stufe, alles oder nichts, Abhängigkeit am Zielzustand (Block), weicher Hinweis, Bestätigung bei hohem Risiko; Änderung von außen über den
  Trigger (Gegenprüfung 1409: zwei Außenwerte mit Lesen dazwischen, Rückkehr zum Ausgangswert, Verlauf, mehrere Regeln, neuer Schlüssel); Sperre (EINST_BESETZT);
  Zweitlauf mit tatsächlichen Metadaten, RLS, Rechten, SECURITY DEFINER, search_path, Eigentümer; fremder Trigger -> Abbruch; Herkunft nur über den
  Schreibauftrag (fremder Schreiber mit gefälschter/ungültiger Kennung -> aussen, kein Abbruch, Tabelle für ihn gesperrt); Konflikt beim Wiederanlegen -> EINST_BESETZT.
Aufruf: python3 -I tools/tests/einst_s1_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import einst_s1_einspielen as E  # noqa: E402
import cockpit_s1_test as C1T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j, fehlerzeile, funktion = C1T.text, C1T.j, C1T.fehlerzeile, C1T.funktion


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/einst_s1_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    einsp = (AUS / 'einst_s1_einspielen.sql').read_text(encoding='utf-8')
    probe = (AUS / 'einst_s1_probe.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'PROBELAUF' not in einsp
    k, z = E.zeilen()
    assert len(z) == len(k['regeln']) == 64 and sorted(x['schluessel'] for x in z if x['schreibbar']) == sorted(E.STUFE1) and len(E.STUFE1) == 15
    assert all(x['typ'] == 'zahl' for x in z if x['schreibbar'])
    for t in (einsp, probe):
        code = ohne_kommentar(t)
        assert code.strip().startswith('do $e1s$') and code.strip().endswith('end $e1s$;')
        assert not re.search(r'(?i)\bdrop\s+\w+|\btruncate\s+(table\s+)?\w+\.|\bdelete\s+from\b', code)
        assert re.findall(r'create trigger \w+', code) == ['create trigger regel_einst_revision'], 'genau ein Trigger (Gegenprüfung 1409)'
        assert not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', code)
    le = ohne_kommentar((AUS / 'einst_s1_lesen.sql').read_text(encoding='utf-8'))
    assert le.strip().startswith('select') and not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|truncate|perform)\b', le)
    edge = (WURZEL / 'supabase/functions/lernen-api/index.ts').read_text(encoding='utf-8')
    assert "schule_einstellungen_lesen: []," in edge and "schule_einstellungen_setzen: ['aenderungen', 'anfrage_id', 'bestaetigt?']," in edge
    print('Teil 1 bestanden: Dateien auf dem Stand, Katalog 64 aus dem JSON, schreibbar genau die 15 Stufe-1-Werte, eine do-Anweisung ohne DROP/DELETE, genau ein Trigger, '
          'Lese-Datei nur SELECT, Edge kennt beide Aktionen')
    return probe, einsp


W150 = 'supabase/migrations/20261114_w150_lern_zugaenge_plan.sql'


def nachbau_sql():
    s = (WURZEL / W150).read_text(encoding='utf-8')
    ddl = s[s.index('create table if not exists schule.lern_login'):s.index('create table if not exists schule.lern_fehlversuch')]
    fn = '\n'.join(funktion(Path(v[0]).name if '/' in v[0] else v[0], v[1]) for v in E.VORAUS.values())
    werte = ',\n'.join(f"  ({E.sq(r['schluessel'])}, {E.jq(r['heutiger_wert'])}, 'Nachbau')" for r in E.katalog()['regeln'] if r['schluessel'] != 'leitplanke')
    return f"""
create schema schule; create schema council; create schema api;
create role council_mcp nologin;
create table schule.lernender (id bigint primary key, ist_test boolean not null default false, aktiv boolean not null default true);
insert into schule.lernender values (1, false, true), (2, false, true), (3, true, true), (4, false, false);
create table schule.zugang (lernender_id bigint, nutzer_ref text);
create table schule.regel (schluessel text primary key, wert jsonb not null, hinweis text);
insert into schule.regel (schluessel, wert, hinweis) values
{werte};
create table council.zugaenge (id bigint primary key, schluessel_hash text, aktiv boolean, rechte text[]);
insert into council.zugaenge values (10, 'app-leiten', true, '{{teilnehmen,leiten}}'), (11, 'app-nur-teilnehmen', true, '{{teilnehmen}}');
create function council.zugang(p text, p_recht text) returns bigint language plpgsql stable set search_path to '' as $$
declare v bigint;
begin select z.id into v from council.zugaenge z where z.schluessel_hash = p and z.aktiv and p_recht = any(z.rechte);
  if v is null then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if; return v; end $$;
{ddl}
insert into schule.lern_login (name, rolle, lernender_id, code_hash) values ('Elternteil', 'eltern', null, 'c1'), ('Lehrkraft fuer ein Kind', 'lehrer', 1, 'c2'),
  ('Kind 1', 'kind', 1, 'c3'), ('Lehrkraft', 'lehrer', null, 'c4');
insert into schule.lern_sitzung (token_hash, login_id, laeuft_ab) select 't' || id, id, now() + interval '1 day' from schule.lern_login;
{fn}
"""


def api(pg, f, schl, daten, fehler=None):
    sql = f"select api.{f}({E.sq(schl)}, {E.sq(json.dumps(daten, ensure_ascii=False))}::jsonb)::text;"
    return pg.sql(sql, fehler) if fehler else j(pg, sql)


def setzen(pg, aend, anfrage, schl='lern:t1', bestaetigt=None):
    d = {'aenderungen': [{'schluessel': s, 'wert': w, 'revision': r} for s, w, r in aend], 'anfrage_id': anfrage}
    if bestaetigt is not None:
        d['bestaetigt'] = bestaetigt
    return api(pg, 'schule_einstellungen_setzen', schl, d)


def regeln(pg, schl='lern:t1'):
    return {r['schluessel']: r for r in api(pg, 'schule_einstellungen_lesen', schl, {})['regeln']}


def wert(pg, s):
    return json.loads(text(pg, f"select wert::text from schule.regel where schluessel = '{s}';"))


def code(a):
    return [f['code'] for f in a.get('fehler', [])]


def teil2(probe, einsp):
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(T.pg_bin())
    try:
        pg.sql(nachbau_sql())
        le = j(pg, (AUS / 'einst_s1_lesen.sql').read_text(encoding='utf-8'))
        assert all(v['gleich'] for v in le['rechte_funktionen'].values()), le['rechte_funktionen']
        assert le['stufe1_fehlt'] == [] and le['lern_logins'] == {'eltern:alle': 1, 'lehrer:ein_kind': 1, 'kind:ein_kind': 1, 'lehrer:alle': 1}, le
        assert le['katalog_fehlt_in_regel'] == ['leitplanke'] and le['council_leiten'] == 1 and not le['einst_s1']['katalog'], le
        # Abbruch: Rechte-Funktion nicht im gebundenen Stand (eine Transaktion: alles zurück)
        out = pg.sql("create or replace function schule.ist_leiter(p_schluessel text) returns boolean language sql as $$ select true $$;\n" + einsp, 'ERROR:')
        assert 'schule.ist_leiter(text) nicht im geprüften Stand' in fehlerzeile(out), fehlerzeile(out)
        out = pg.sql("update schule.regel set wert = '61' where schluessel = 'cockpit_lerntage';\n" + einsp, 'ERROR:')
        assert 'heutige Werte passen nicht zum Katalog: cockpit_lerntage: EINST_BEREICH' in fehlerzeile(out), fehlerzeile(out)
        out = pg.sql("create function schule.fremd_t() returns trigger language plpgsql as $$ begin return null; end $$; "
                     "create trigger fremd after update on schule.regel for each row execute function schule.fremd_t();\n" + einsp, 'ERROR:')
        assert 'schule.regel hat fremde Trigger: fremd' in fehlerzeile(out), fehlerzeile(out)
        print('Abbrüche bestanden: Rechte-Funktion anders, heutiger Wert außerhalb des Katalogs, fremder Trigger auf schule.regel')
        # Probe
        o = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'EINST-S1 PROBELAUF bestanden – eingespielt; Katalog 64 (schreibbar 15); nicht in schule.regel: 1; berechtigt-Logins: 2; Trigger an; A>B>A 15/15' in o \
            and '(aussen 3)' in o and len(o) < 700, o
        assert not j(pg, (AUS / 'einst_s1_lesen.sql').read_text(encoding='utf-8'))['einst_s1']['katalog'], 'Probe zurückgerollt'
        print('Probe bestanden und zurückgerollt:', o[o.index('EINST-S1'):][:220])
        # Einspielen, Zweitlauf
        assert 'EINST-S1 eingespielt; Katalog 64 (schreibbar 15)' in pg.paket(einsp)
        assert 'EINST-S1 schon eingespielt, nichts geändert' in pg.paket(einsp)
        assert 'PROBELAUF bestanden – schon eingespielt' in fehlerzeile(pg.paket(probe, 'ERROR:'))
        # Zweitlauf prüft die TATSÄCHLICHEN Metadaten, RLS und Rechte (je eine Transaktion, alles zurück)
        for sql, f in (("update schule.regel_katalog set max = '70' where schluessel = 'cockpit_lerntage';", 'Metadaten weichen vom Katalog ab'),
                       ("update schule.regel_katalog set schreibbar = true where schluessel = 'misch_jede';", 'Metadaten weichen vom Katalog ab'),
                       ("grant select on schule.regel_protokoll to council_mcp;", 'Rechte-Verstöße'),
                       ("alter table schule.regel_anfrage disable row level security;", 'Rechte-Verstöße'),
                       ("grant execute on function schule.einst_setzen(bigint, text, jsonb) to public;", 'Rechte-Verstöße'),
                       ("alter table schule.regel disable trigger regel_einst_revision;", 'Trigger regel_einst_revision vorhanden, aber anders gebaut oder abgeschaltet')):
            assert f in fehlerzeile(pg.sql(sql + '\n' + einsp, 'ERROR:')), sql
        pg.sql("create role regelschreiber nologin;")
        for sql, f in (("alter function schule.einst_setzen(bigint, text, jsonb) security definer;", 'Abweichungen bei SECURITY DEFINER'),
                       ("alter function api.schule_einstellungen_lesen(text, jsonb) security invoker;", 'Abweichungen bei SECURITY DEFINER'),
                       ("alter function schule.einst_regel_geaendert() reset search_path;", 'Abweichungen bei SECURITY DEFINER, search_path'),
                       ("alter function schule.einst_lesen() owner to regelschreiber;", 'Eigentümer'),
                       ("alter table schule.regel_schreibauftrag owner to regelschreiber;", 'Eigentümer')):
            assert f in fehlerzeile(pg.sql(sql + '\n' + einsp, 'ERROR:')), sql
        print('Zweitlauf bestanden: Metadaten (Grenze, Freigabe), RLS, Tabellen- und Funktionsrechte, Trigger abgeschaltet, SECURITY DEFINER, search_path, '
              'Eigentümer -> Abbruch')
        # Berechtigung
        for schl in ('lern:t1', 'lern:t4', 'app-leiten'):
            assert api(pg, 'schule_einstellungen_lesen', schl, {})['ok'], schl
        for schl, f in (('lern:t2', 'EINST_NICHT_BERECHTIGT'), ('lern:t3', 'EINST_NICHT_BERECHTIGT'), ('app-nur-teilnehmen', 'EINST_NICHT_BERECHTIGT'),
                        ('lern:falsch', 'Nicht angemeldet'), ('gibt-es-nicht', 'Nicht angemeldet')):
            assert f in fehlerzeile(api(pg, 'schule_einstellungen_lesen', schl, {}, 'ERROR:')), schl
            assert f in fehlerzeile(api(pg, 'schule_einstellungen_setzen', schl, {'aenderungen': [{'schluessel': 'cockpit_fehler', 'wert': 3, 'revision': 0}],
                                                                                  'anfrage_id': 'a-berechtigt-' + schl}, 'ERROR:')), schl
        assert text(pg, "select count(*) from schule.regel_protokoll;") == '0' and wert(pg, 'cockpit_fehler') == 2
        print('Berechtigung bestanden: Eltern/Lehrer für alle Kinder und Council „leiten“ ja; an ein Kind gebundener Lehrer, Kind, Council ohne „leiten“, '
              'ohne Anmeldung nein (lesen und setzen)')
        # Lesen
        le = api(pg, 'schule_einstellungen_lesen', 'lern:t1', {})
        assert le['freigegeben_stufen'] == [1] and len(le['regeln']) == 48 and le['weitere'] == {'spaeter': 4, 'nein-innere-Regel': 9, 'nein-technisch': 3}, le['weitere']
        r = {x['schluessel']: x for x in le['regeln']}
        assert r['cockpit_lerntage']['wert'] == 20 and r['cockpit_lerntage']['revision'] == 0 and r['cockpit_lerntage']['schreibbar'] and r['cockpit_lerntage']['titel']
        assert not r['misch_jede']['schreibbar'] and r['stufe3_nicht_schwer_an']['einstellbar'] == 'nein-gesperrt' and le['verlauf'] == []
        # A -> B -> A
        a = setzen(pg, [('cockpit_lerntage', 30, 0)], 'anfrage-0001')
        assert a['ok'] and a['geaendert'] and a['aenderungen'] == [{'schluessel': 'cockpit_lerntage', 'alt': 20, 'alt_vorhanden': True, 'neu': 30,
                                                                      'revision_vorher': 0, 'revision': 1, 'wirkung_ab': 'sofort'}], a
        w = setzen(pg, [('cockpit_lerntage', 30, 0)], 'anfrage-0001')            # Wiederholung: gleiche Antwort, nichts geändert
        assert w['wiederholt'] and not w['geaendert'] and {k: v for k, v in w.items() if k not in ('wiederholt', 'geaendert')} == {k: v for k, v in a.items() if k != 'geaendert'}
        assert code(setzen(pg, [('cockpit_lerntage', 25, 0)], 'anfrage-0001')) == ['EINST_ANFRAGE_ANDERS']
        assert code(setzen(pg, [('cockpit_lerntage', 30, 0)], 'anfrage-0001', schl='lern:t4')) == ['EINST_ANFRAGE_ANDERS'], 'andere Kennung, gleiche Nummer'
        b = setzen(pg, [('cockpit_lerntage', 20, 1)], 'anfrage-0002')
        assert b['ok'] and b['aenderungen'][0]['revision'] == 2 and wert(pg, 'cockpit_lerntage') == 20
        x = setzen(pg, [('cockpit_lerntage', 20, 0)], 'anfrage-0003')            # gleicher Wert wie Revision 0, aber Revision veraltet (A->B->A)
        assert code(x) == ['EINST_STAND_VERALTET'] and x['fehler'][0]['aktuell'] == {'wert': 20, 'wert_vorhanden': True, 'revision': 2}, x
        u = setzen(pg, [('cockpit_lerntage', 20, 2)], 'anfrage-0004')            # gleicher Wert: keine neue Revision
        assert u['ok'] and not u['geaendert'] and u['aenderungen'][0]['unveraendert'] and regeln(pg)['cockpit_lerntage']['revision'] == 2
        assert text(pg, "select count(*) from schule.regel_protokoll where schluessel = 'cockpit_lerntage';") == '2'
        print('A→B→A bestanden: Revision 0→1→2, Wiederholung liefert die ursprüngliche Antwort, andere Nutzlast/andere Kennung abgelehnt, alte Revision abgelehnt')
        # Gleichzeitigkeit: zwei Aufrufe mit derselben (alten) Revision, echt parallel – der erste hält die Sperre 2 s
        erg = {}

        def lauf(name, sql):
            erg[name] = pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip().split('\n')[-1]
        eins = ("select (api.schule_einstellungen_setzen('lern:t1', '{\"aenderungen\": [{\"schluessel\": \"cockpit_fehler\", \"wert\": 3, \"revision\": 0}], "
                "\"anfrage_id\": \"parallel-0001\"}'::jsonb))::text; select pg_sleep(2);")
        zwei = ("select (api.schule_einstellungen_setzen('lern:t4', '{\"aenderungen\": [{\"schluessel\": \"cockpit_fehler\", \"wert\": 4, \"revision\": 0}], "
                "\"anfrage_id\": \"parallel-0002\"}'::jsonb))::text;")
        t1 = threading.Thread(target=lauf, args=('eins', eins)); t1.start(); time.sleep(0.7)
        t0 = time.time(); t2 = threading.Thread(target=lauf, args=('zwei', zwei)); t2.start(); t1.join(); t2.join()
        assert time.time() - t0 > 1.0, 'der zweite Aufruf hat auf die Sperre gewartet'
        e1 = json.loads(pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + "select antwort::text from schule.regel_anfrage where anfrage_id = 'parallel-0001';").strip())
        e2 = json.loads(erg['zwei'])
        assert e1['ok'] and code(e2) == ['EINST_STAND_VERALTET'] and e2['fehler'][0]['aktuell']['wert'] == 3 and wert(pg, 'cockpit_fehler') == 3, (e1, e2)
        print('Gleichzeitigkeit bestanden: zweiter Aufruf mit alter Revision wartet auf die Sperre und wird mit „Stand veraltet“ (aktueller Wert 3) abgelehnt')
        # Ablehnungen (alles oder nichts)
        for s, w, c in (('cockpit_fehler', '3', 'EINST_TYP'), ('cockpit_fehler', True, 'EINST_TYP'), ('cockpit_fehler', 2.5, 'EINST_GANZZAHL'),
                        ('cockpit_fehler', None, 'EINST_NULL_NICHT_ERLAUBT'), ('sterne_wdh_richtig', 12, 'EINST_SCHRITT'), ('cockpit_lerntage', 2, 'EINST_BEREICH'),
                        ('sterne_ort_geschafft', 255, 'EINST_BEREICH'), ('gibt_es_nicht', 1, 'EINST_UNBEKANNT'), ('stufe3_nicht_schwer_an', 1, 'EINST_GESPERRT'),
                        ('misch_jede', 5, 'EINST_STUFE_NICHT_FREIGEGEBEN'), ('wdh_sperre_lerntage', 2, 'EINST_GESPERRT'), ('nachtest_abstaende_lerntage', [1, 2], 'EINST_GESPERRT')):
            x = setzen(pg, [(s, w, regeln(pg).get(s, {}).get('revision', 0))], 'ablehnung-' + s + '-' + c)
            assert code(x) == [c] and not x['geaendert'], (s, w, x)
        x = setzen(pg, [('sterne_wdh_richtig', 15, 0), ('cockpit_lerntage', 99, 2)], 'alles-oder-nichts')
        assert code(x) == ['EINST_BEREICH'] and wert(pg, 'sterne_wdh_richtig') == 10, x
        for d, f in (({'aenderungen': [], 'anfrage_id': 'leer-00001'}, 'EINST_EINGABE'), ({'aenderungen': [{'schluessel': 'cockpit_fehler', 'wert': 3}], 'anfrage_id': 'x-000001'}, 'EINST_EINGABE'),
                     ({'aenderungen': [{'schluessel': 'cockpit_fehler', 'wert': 3, 'revision': 1}], 'anfrage_id': 'kurz'}, 'EINST_EINGABE'),
                     ({'aenderungen': [{'schluessel': 'cockpit_fehler', 'wert': 3, 'revision': 1}] * 2, 'anfrage_id': 'doppelt-01'}, 'mehrfach')):
            assert f in fehlerzeile(api(pg, 'schule_einstellungen_setzen', 'lern:t1', d, 'ERROR:')), d
        print('Ablehnungen bestanden: Typ (Text, Boolean), Ganzzahl, null, Schritt, Bereich, unbekannt, gesperrt/innere/später, nicht freigegebene Stufe, '
              'alles oder nichts, Eingabefehler')
        # weicher Hinweis (keine Ablehnung)
        h = setzen(pg, [('sterne_uebung_mit_hilfe', 20, 0)], 'weich-00001')
        assert h['ok'] and h['hinweise'] == [{'bedingung': 'sterne_uebung_mit_hilfe <= sterne_uebung_richtig',
                                              'text': 'Mit Hilfe sollte nicht mehr bringen als selbst gelöst.'}], h
        # Abhängigkeit am Zielzustand und Bestätigung: nur im Nachbau Stufe 2 kurz freigeben (das Paket schaltet nur Stufe 1 frei)
        pg.sql("update schule.regel_katalog set schreibbar = true where schluessel in ('wdh_runde_min', 'wdh_runde_max_bis_kl6', 'wdh_runde_max', 'anwenden_pflicht');")
        x = setzen(pg, [('wdh_runde_min', 11, 0)], 'block-00001')
        assert code(x) == ['EINST_BEREICH'], x          # min höchstens 10
        x = setzen(pg, [('wdh_runde_max_bis_kl6', 13, 0)], 'block-00002')
        assert code(x) == ['EINST_ABHAENGIGKEIT'] and x['fehler'][0]['bedingung'] == 'wdh_runde_max_bis_kl6 <= wdh_runde_max', x
        x = setzen(pg, [('wdh_runde_max_bis_kl6', 13, 0), ('wdh_runde_max', 14, 0)], 'block-00003')   # gemeinsam: Zielzustand gültig
        assert x['ok'] and wert(pg, 'wdh_runde_max') == 14, x
        x = setzen(pg, [('anwenden_pflicht', 1, 0)], 'hoch-00001')
        assert code(x) == ['EINST_BESTAETIGUNG_FEHLT'], x
        x = setzen(pg, [('anwenden_pflicht', 1, 0)], 'hoch-00002', bestaetigt=True)
        assert x['ok'] and text(pg, "select bestaetigt::text from schule.regel_protokoll where schluessel = 'anwenden_pflicht';") == 'true'
        pg.sql("update schule.regel_katalog set schreibbar = false where schluessel in ('wdh_runde_min', 'wdh_runde_max_bis_kl6', 'wdh_runde_max', 'anwenden_pflicht');")
        print('Abhängigkeit (Zielzustand, Block gemeinsam), weicher Hinweis, Bestätigung bei hohem Risiko bestanden')
        # Änderung von außen (Gegenprüfung 1409): zwei verschiedene Außenwerte mit Lesen dazwischen -> Auftrag auf Basis des ersten abgelehnt
        rev = regeln(pg)['cockpit_lerntage']['revision']
        pg.sql("update schule.regel set wert = '25' where schluessel = 'cockpit_lerntage';")          # Paket 1
        gelesen = regeln(pg)['cockpit_lerntage']
        assert gelesen['wert'] == 25 and gelesen['revision'] == rev + 1
        pg.sql("update schule.regel set wert = '30' where schluessel = 'cockpit_lerntage';")          # Paket 2
        x = setzen(pg, [('cockpit_lerntage', 40, gelesen['revision'])], 'aussen-0001')
        assert code(x) == ['EINST_STAND_VERALTET'] and x['fehler'][0]['aktuell'] == {'wert': 30, 'wert_vorhanden': True, 'revision': rev + 2}, x
        # Rückkehr von außen auf den Ausgangswert: Revision sinkt nie
        pg.sql("update schule.regel set wert = '20' where schluessel = 'cockpit_lerntage';")
        assert regeln(pg)['cockpit_lerntage']['revision'] == rev + 3
        assert code(setzen(pg, [('cockpit_lerntage', 40, rev)], 'aussen-0002')) == ['EINST_STAND_VERALTET']   # gleicher Wert wie bei rev, trotzdem veraltet
        # gleicher Wert von außen: keine Revision
        pg.sql("update schule.regel set wert = '20' where schluessel = 'cockpit_lerntage';")
        assert regeln(pg)['cockpit_lerntage']['revision'] == rev + 3
        x = setzen(pg, [('cockpit_lerntage', 40, rev + 3)], 'aussen-0003')
        assert x['ok'] and x['aenderungen'][0]['revision'] == rev + 4
        # im Verlauf: alle drei Außenwerte, mit Datenbank-Nutzer statt Seiten-Akteur
        v = [e for e in api(pg, 'schule_einstellungen_lesen', 'lern:t1', {})['verlauf'] if e['schluessel'] == 'cockpit_lerntage']
        assert [(e['art'], e['neu'], e['revision']) for e in v[:4]] == [('seite', 40, rev + 4), ('aussen', 20, rev + 3), ('aussen', 30, rev + 2), ('aussen', 25, rev + 1)], v[:4]
        assert v[1]['wer'] == 'aussen:postgres' and v[1]['anfrage_id'] is None and v[0]['wer'] == 'eltern:Elternteil' and v[0]['anfrage_id'] == 'aussen-0003'
        # Paket mit mehreren Regeln in einer Transaktion: je Zeile eine Revision und eine Protokollzeile
        rv = {s: regeln(pg)[s]['revision'] for s in ('sterne_flug_abgelegt', 'sterne_ort_geschafft')}
        pg.sql("update schule.regel set wert = to_jsonb((wert #>> '{}')::int + 5) where schluessel in ('sterne_flug_abgelegt', 'sterne_ort_geschafft');")
        assert all(regeln(pg)[s]['revision'] == rv[s] + 1 for s in rv)
        # Schlüssel außerhalb des Katalogs: kein Fehler, nur Protokoll (nicht im Verlauf der Seite); umbenennen: abgelehnt
        pg.sql("insert into schule.regel values ('neue_regel_test', '1', 'Test'); update schule.regel set wert = '2' where schluessel = 'neue_regel_test';")
        assert text(pg, "select string_agg(coalesce(revision_nachher::text, '-') || ':' || im_katalog::text, ',' order by id) from schule.regel_protokoll where schluessel = 'neue_regel_test';") \
            == '-:false,-:false'
        assert all(e['schluessel'] != 'neue_regel_test' for e in api(pg, 'schule_einstellungen_lesen', 'lern:t1', {})['verlauf'])
        assert 'nicht umbenennen' in fehlerzeile(pg.sql("update schule.regel set schluessel = 'x_test' where schluessel = 'neue_regel_test';", 'ERROR:'))
        # Kennung der Seite gilt nur für die Schlüssel der Anfrage und nur bis zu ihrem Ende
        assert text(pg, "select count(*) from schule.regel_protokoll where art = 'seite' and anfrage_id is null;") == '0'
        print('Änderung von außen bestanden: zwei Außenwerte mit Lesen dazwischen -> abgelehnt; Rückkehr zum Ausgangswert -> Revision steigt weiter; '
              'gleicher Wert -> keine Revision; Verlauf mit Datenbank-Nutzer; mehrere Regeln je Transaktion; neuer Schlüssel nur Protokoll; umbenennen abgelehnt')
        # Herkunft (Gegenprüfung 1413): gewöhnlicher Regelschreiber (eigene Rolle, Schreibrecht nur auf schule.regel) setzt die alte Kennung bzw. eine
        # ungültige -> Änderung geht durch, als „aussen“ gebucht, kein Abbruch; die Zuordnungstabelle kann er weder lesen noch beschreiben
        pg.sql("grant usage on schema schule to regelschreiber; grant select, insert, update on schule.regel to regelschreiber;")
        echt = json.dumps({'anfrage_id': 'gefaelscht-01', 'gruppe_nr': 1, 'wer_tn': -1, 'wer': 'eltern:Elternteil', 'bestaetigt': True, 'schluessel': ['sterne_bonus_richtig']})
        for kennung, w in ((echt, 35), ('kaputt{', 40), ('', 45)):
            pg.sql(f"set session authorization regelschreiber; set schule.einst_anfrage = {E.sq(kennung)}; "
                   f"update schule.regel set wert = '{w}' where schluessel = 'sterne_bonus_richtig'; reset session authorization;")
            z = text(pg, "select art || '|' || wer || '|' || coalesce(anfrage_id, '-') || '|' || (neu->>'w') from schule.regel_protokoll "
                         "where schluessel = 'sterne_bonus_richtig' order by id desc limit 1;")
            assert z == f'aussen|aussen:regelschreiber|-|{w}', (kennung, z)
        for sql in ("insert into schule.regel_schreibauftrag (txid, anfrage_id, gruppe_nr, schluessel, alt, neu, wer, bestaetigt) "
                    "values (txid_current(), 'gefaelscht-02', 1, 'sterne_bonus_richtig', '{\"w\": 45}', '{\"w\": 50}', 'eltern:Elternteil', true);",
                    "select count(*) from schule.regel_schreibauftrag;", "select schule.einst_setzen(-1, 'eltern:Elternteil', '{}'::jsonb);",
                    "update schule.regel_katalog set revision = 0;", "insert into schule.regel_protokoll (wer, schluessel, art, im_katalog, db_nutzer) values ('x', 'y', 'seite', true, 'x');"):
            assert 'permission denied' in fehlerzeile(pg.sql("set session authorization regelschreiber; " + sql, 'ERROR:')), sql
        assert text(pg, "select count(*) from schule.regel_protokoll where art = 'seite' and anfrage_id like 'gefaelscht%';") == '0'
        # Seite: Schreibaufträge verbraucht, Akteur aus dem Auftrag
        assert text(pg, "select count(*) from schule.regel_schreibauftrag where verbraucht_am is null;") == '0'
        assert text(pg, "select count(*) from schule.regel_schreibauftrag;") == text(pg, "select count(*) from schule.regel_protokoll where art = 'seite';")
        print('Herkunft bestanden: fremder Schreiber mit alter, ungültiger oder leerer Kennung -> „aussen“, kein Abbruch; Zuordnungstabelle, Katalog, Protokoll '
              'und einst_setzen für ihn gesperrt; jeder Seiten-Eintrag hat genau einen verbrauchten Schreibauftrag')
        # Sperre: ein Paket hält die Zeile (offene Transaktion) -> Seite wartet höchstens 3 s, dann EINST_BESETZT, nichts geändert
        erg = {}

        def halten():
            erg['paket'] = pg.sql("update schule.regel set wert = '3' where schluessel = 'cockpit_fehler'; select pg_sleep(5);")
        th = threading.Thread(target=halten); th.start(); time.sleep(0.8)
        t0 = time.time()
        out = api(pg, 'schule_einstellungen_setzen', 'lern:t1', {'aenderungen': [{'schluessel': 'cockpit_fehler', 'wert': 4, 'revision': regeln(pg)['cockpit_fehler']['revision']}],
                                                                'anfrage_id': 'besetzt-0001'}, 'ERROR:')
        dauer = time.time() - t0
        th.join()
        assert 'EINST_BESETZT' in fehlerzeile(out) and 2.5 < dauer < 4.8, (fehlerzeile(out), dauer)
        assert text(pg, "select count(*) from schule.regel_anfrage where anfrage_id = 'besetzt-0001';") == '0'
        print(f'Sperre bestanden: Paket hält die Zeile -> EINST_BESETZT nach {dauer:.1f} s, nichts geändert')
        # Protokoll und Verlauf: Kennung und Rolle, keine Zugangsschlüssel
        v = api(pg, 'schule_einstellungen_lesen', 'app-leiten', {})['verlauf']
        assert len(v) <= E.VERLAUF_MAX and {x['wer'] for x in v} == {'eltern:Elternteil', 'aussen:postgres', 'aussen:regelschreiber'}
        assert text(pg, "select count(*) from schule.regel_protokoll p where p::text ~ '(lern:|app-leiten|t1)';") == '0'
        assert text(pg, "select string_agg(distinct coalesce(wer_tn::text, '-'), ',' order by coalesce(wer_tn::text, '-')) from schule.regel_protokoll;") == '-,-1'   # außen: keine Kennung
        # Rechte: keine direkten Client-Rechte, api nur für council_mcp
        assert text(pg, "select has_table_privilege('council_mcp', 'schule.regel_protokoll', 'select')::text || has_function_privilege('council_mcp', "
                        "'schule.einst_setzen(bigint, text, jsonb)', 'execute')::text || has_function_privilege('council_mcp', 'api.schule_einstellungen_setzen(text, jsonb)', 'execute')::text;") \
            == 'falsefalsetrue'
        print('Protokoll/Rechte bestanden: Kennung und Rolle, keine Zugangsschlüssel; Tabellen ohne Client-Rechte, nur api für council_mcp')
        # Konflikt erst beim INSERT: Zeile extern gelöscht; ein Paket legt sie gleichzeitig wieder an (hier nachgestellt: der Eintrag scheitert mit unique_violation,
        # wie bei einem gleichzeitig angelegten gleichen Schlüssel) -> EINST_BESETZT, nichts geändert (nur im Nachbau, am Ende des Tests)
        pg.sql("delete from schule.regel where schluessel = 'sterne_ort_geschafft';")
        rv = regeln(pg)['sterne_ort_geschafft']
        assert rv['wert_vorhanden'] is False
        pg.sql("create function schule.test_konflikt() returns trigger language plpgsql as $$ begin "
               "raise exception 'doppelter Schlüssel (nachgestellt)' using errcode = '23505'; end $$; "
               "create trigger test_konflikt before insert on schule.regel for each row when (new.schluessel = 'sterne_ort_geschafft') execute function schule.test_konflikt();")
        vorher = text(pg, "select (select count(*) from schule.regel_anfrage) || '/' || (select count(*) from schule.regel_schreibauftrag) || '/' || (select count(*) from schule.regel_protokoll);")
        out = api(pg, 'schule_einstellungen_setzen', 'lern:t1', {'aenderungen': [{'schluessel': 'sterne_ort_geschafft', 'wert': 100, 'revision': rv['revision']}],
                                                                'anfrage_id': 'konflikt-0001'}, 'ERROR:')
        assert 'EINST_BESETZT' in fehlerzeile(out), fehlerzeile(out)
        assert text(pg, "select (select count(*) from schule.regel_anfrage) || '/' || (select count(*) from schule.regel_schreibauftrag) || '/' || (select count(*) from schule.regel_protokoll);") == vorher
        assert regeln(pg)['sterne_ort_geschafft']['wert_vorhanden'] is False
        print('Konflikt beim Wiederanlegen bestanden: EINST_BESETZT, keine Anfrage, kein Schreibauftrag, kein Protokoll, Zeile weiter fehlend')
    finally:
        pg.ende()


if __name__ == '__main__':
    pr, ei = teil1()
    teil2(pr, ei)
    print('OK')
