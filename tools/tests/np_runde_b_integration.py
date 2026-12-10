# EINST-NP Teil B mit den ECHTEN Teil-A-Dateien und dem ECHTEN Trigger im ECHTEN NP-RUNDE-Nachbau (np_runde_e2e: echte Buchungskette, echte Pakettexte), dazu der echte EINST-S1-Katalog (Migration 20261226 + EINST-WDH 7.12.)
# aus dem Nachbau von EINST-ERLASS/-WDH2 (Arbeitskopie EE_WURZEL, Standard /home/claude/np-ursache/ee). Kein Stellvertreter für Teil A.
# Geprüft: B nach A (Einspielen, Probe, Zweitlauf); B bei fehlendem Trigger, deaktiviertem Trigger, Trigger nur auf INSERT, nur BEFORE UPDATE, FOR EACH STATEMENT, falscher Triggerfunktion, fehlender Spalte -> je Abbruch ohne Änderung;
# über die Seiten-Schnittstelle (api.schule_einstellungen_setzen) Werte ändern: neue Besprechung hält sie fest, Altfall kippt nicht; Rücknahme B; Rücknahme A erst nach B.
# Aufruf: python3 -I tools/tests/np_runde_b_integration.py  (vom Repo-Wurzelverzeichnis)
import sys, os, json, pathlib, subprocess
EE = pathlib.Path(os.environ.get('EE_WURZEL', '/home/claude/np-ursache/ee'))
sys.path.insert(0, str(EE / 'tools/tests')); sys.path.insert(1, 'tools/tests')
import np_runde_e2e as X
import einst_s1_einspielen as S1E, einst_s1_test as S1T, einst_erl_nachbau as N
AUS = X.T / 'aus'
A_EIN, A_RUE = (AUS / 'einst_np_werte_einspielen.sql').read_text(), (AUS / 'einst_np_werte_ruecknahme.sql').read_text()
B_EIN, B_PRO, B_RUE = (AUS / 'einst_np_einspielen.sql').read_text(), (AUS / 'einst_np_probe.sql').read_text(), (AUS / 'einst_np_ruecknahme.sql').read_text()
ZAHL = [0]; FAIL = []
def chk(name, cond, info=''):
    ZAHL[0] += 1
    if not cond: FAIL.append(name); print('FAIL', name, str(info)[:600])
def paket(t): return 'do $rbpaket$ begin execute $rbpaketinhalt$' + t + '$rbpaketinhalt$; end $rbpaket$'
def datei(db, sql, name='/tmp/np-ursache-x.sql'):
    pathlib.Path(name).write_text(sql); X.pf(db, name)
def bauen():
    X.start(); X.lade('npe', False, True)
    s = (N.WURZEL / S1T.W150).read_text(encoding='utf-8')
    ddl = s[s.index('create table if not exists schule.lern_login'):s.index('create table if not exists schule.lern_fehlversuch')]
    fn = '\n'.join(S1T.funktion(pathlib.Path(v[0]).name if '/' in v[0] else v[0], v[1]) for v in S1E.VORAUS.values())
    werte = ',\n'.join(f"  ({S1E.sq(r['schluessel'])}, {S1E.jq(r['heutiger_wert'])}, 'Nachbau')" for r in S1E.katalog()['regeln'] if r['schluessel'] != 'leitplanke')
    wdh = N.git_show('origin/helfer-katalog-wdh-schalter', 'tools/tests/aus/einst_wdh_einspielen.sql'); assert wdh
    datei('npe', "create schema if not exists council; create schema if not exists api;\n"
          "do $r$ begin if not exists (select 1 from pg_roles where rolname = 'council_mcp') then create role council_mcp nologin; end if; end $r$;\n"
          "alter table schule.lernender add column if not exists aktiv boolean not null default true;\n"
          "create table if not exists schule.zugang (lernender_id bigint, nutzer_ref text);\n"
          "create table council.zugaenge (id bigint primary key, schluessel_hash text, aktiv boolean, rechte text[]);\n"
          "insert into council.zugaenge values (10, 'app-leiten', true, '{teilnehmen,leiten}'), (11, 'app-nur-teilnehmen', true, '{teilnehmen}');\n"
          "create function council.zugang(p text, p_recht text) returns bigint language plpgsql stable set search_path to '' as $$\n"
          "declare v bigint;\nbegin select z.id into v from council.zugaenge z where z.schluessel_hash = p and z.aktiv and p_recht = any(z.rechte);\n"
          "  if v is null then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if; return v; end $$;\n" + ddl + "\n"
          "insert into schule.lern_login (name, rolle, lernender_id, code_hash) values ('Elternteil', 'eltern', null, 'c1'), ('Lehrkraft', 'lehrer', null, 'c4');\n"
          "insert into schule.lern_sitzung (token_hash, login_id, laeuft_ab) select 't' || id, id, now() + interval '1 day' from schule.lern_login;\n"
          + fn + "\ninsert into schule.regel (schluessel, wert, hinweis) values\n" + werte + "\non conflict (schluessel) do nothing;\n"
          "update schule.regel set wert = '7' where schluessel = 'cockpit_nachpruefung_lerntage' and wert = '10'::jsonb;\n"
          "drop function if exists schule.wd_regel(text, integer); drop function if exists schule.sterne_regel(text);\n"
          "create or replace function schule.wd_regel(p text, p_std integer) returns integer language sql stable set search_path to '' as $wd$\n  select coalesce((select (r.wert #>> '{}')::int from schule.regel r where r.schluessel = p), p_std);\n$wd$;\n"
          "create or replace function schule.sterne_regel(p text) returns integer language sql stable set search_path to '' as $st$\n  select coalesce((select (wert #>> '{}')::int from schule.regel where schluessel = p), 0) $st$;")
    datei('npe', paket((N.WURZEL / 'supabase/migrations/20261226_einst_s1.sql').read_text(encoding='utf-8')))
    datei('npe', "insert into schule.regel (schluessel, wert, hinweis) values ('wdh_rueckfall', '0', 'Nachbau'), ('wdh_fragen_zaehlen', '1', 'Nachbau') on conflict do nothing;")
    datei('npe', paket(wdh))
    datei('npe', "do $x$ declare d text := pg_get_functiondef('t.seed(boolean)'::regprocedure); begin execute replace(d, '''[\"blocktest\"]'', ''x'');', '''[\"blocktest\"]'', ''x'') on conflict (schluessel) do nothing;'); end $x$;")   # Seed trifft auf die dauerhaften Regeln
def api(s, f, daten): return json.loads(s.q(f"select api.{f}('lern:t1', '{json.dumps(daten, ensure_ascii=False)}'::jsonb)::text"))
def setzen(s, aend, nr): return api(s, 'schule_einstellungen_setzen', {'aenderungen': [{'schluessel': k, 'wert': w, 'revision': r} for k, w, r in aend], 'anfrage_id': f'bi-{nr}-xxxx', 'bestaetigt': True})
def katalog(s): return {r['schluessel']: r for r in api(s, 'schule_einstellungen_lesen', {})['regeln']}
def rev(s, k): return katalog(s)[k]['revision']
def wert(s, k): return json.loads(s.q(f"select wert::text from schule.regel where schluessel = '{k}'"))
def fehl(s, sql):
    s.q('savepoint fx'); o = s.q(sql, fail=False); s.q('rollback to savepoint fx'); return o
def zust(s): return s.q("select md5(string_agg(to_jsonb(c)::text, '|' order by c.schluessel)) from schule.regel_katalog c") + s.q("select md5(string_agg(to_jsonb(x)::text, '|' order by x.schluessel)) from schule.regel x")
def nps(s):
    return {r[0]: r[1] for r in json.loads(s.q("select coalesce(jsonb_agg(jsonb_build_array(lernziel, np) order by lernziel), '[]') from schule.cockpit_besprochen_stand(1)"))}
def wk(np): return (np['soll'], np['richtig_noetig'], np['frist_lerntage'])
def besprochen(s, lz):
    s.q(f"insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am, stufe, neue_aufgabe_id, fehler_aufgaben, besprochen_am) values (2, 1, 1, '{lz}', now(), 3, 1000 * {lz[1:]} + 3, array[1000 * {lz[1:]} + 1, 1000 * {lz[1:]} + 2], now())")
def main():
    bauen(); s = X.Sess('npe')
    # Ausgangslage: A real eingespielt, in einer Transaktion mit den vier besprochenen Etappen (Altfälle) – wie live (A kommt nach den Besprechungen)
    X.neu(s)
    o = s.q(B_EIN, fail=False) if False else fehl(s, B_EIN)
    chk('B ohne A: Abbruch, nichts geändert', 'ABBRUCH' in o and 'Teil A' in o and 'nichts geändert' in o, o[-300:])
    s.q(A_EIN)   # echte Teil-A-Datei: Spalten, Trigger, Funktion, Altfälle gefüllt
    z0 = zust(s)
    # Trigger-Mängel -> Abbruch
    MAENGEL = [("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe;", 'Trigger np_werte_festhalten hängt nicht richtig'),
               ("alter table schule.cockpit_besprechung_etappe disable trigger np_werte_festhalten;", 'hängt nicht richtig'),
               ("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten before insert on schule.cockpit_besprechung_etappe for each row execute function schule.np_werte_festhalten();", 'hängt nicht richtig'),
               ("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten before update on schule.cockpit_besprechung_etappe for each row execute function schule.np_werte_festhalten();", 'hängt nicht richtig'),
               ("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten after insert or update on schule.cockpit_besprechung_etappe for each row execute function schule.np_werte_festhalten();", 'hängt nicht richtig'),
               ("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten before insert or update on schule.cockpit_besprechung_etappe for each statement execute function schule.np_werte_festhalten();", 'hängt nicht richtig'),
               ("alter table schule.cockpit_besprechung_etappe disable trigger np_werte_festhalten; alter table schule.cockpit_besprechung_etappe enable replica trigger np_werte_festhalten;", 'hängt nicht richtig'),
               ("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten before insert or update on schule.cockpit_besprechung_etappe for each row when (false) execute function schule.np_werte_festhalten();", 'hängt nicht richtig'),
               ("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten before insert or update of stufe on schule.cockpit_besprechung_etappe for each row execute function schule.np_werte_festhalten();", 'hängt nicht richtig'),
               ("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten before insert or update of besprochen_am, np_anzahl on schule.cockpit_besprechung_etappe for each row execute function schule.np_werte_festhalten();", 'hängt nicht richtig'),
               ("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten before insert or update on schule.cockpit_besprechung_etappe for each row when (new.lernziel is not null) execute function schule.np_werte_festhalten();", 'hängt nicht richtig'),
               ("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten before insert or update on schule.cockpit_besprechung_etappe for each row execute function schule.np_werte_festhalten('x');", 'hängt nicht richtig'),
               ("create function schule.np_fremd() returns trigger language plpgsql set search_path = '' as $$ begin return new; end $$; drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten before insert or update on schule.cockpit_besprechung_etappe for each row execute function schule.np_fremd();", 'hängt nicht richtig'),
               ("create or replace function schule.np_werte_festhalten() returns trigger language plpgsql set search_path = '' as $$ begin return new; end $$;", 'nicht im Stand von Teil A'),
               ("alter table schule.cockpit_besprechung_etappe drop column np_lerntage;", 'Spalten np_anzahl'),
               ("alter table schule.cockpit_besprechung_etappe drop column np_anzahl cascade;", 'Spalten np_anzahl')]
    for sql, f in MAENGEL:
        s.q('savepoint m'); s.q(sql); z = zust(s)
        for pk in (B_EIN, B_PRO):
            o = fehl(s, pk); chk(f'Mangel „{sql[:70]}“: Abbruch ({"Einspielen" if pk is B_EIN else "Probe"})', 'ABBRUCH' in o and f in o and 'nichts geändert' in o and zust(s) == z, o[-300:])
        s.q('rollback to savepoint m')
    # Probe, Einspielen, Zweitlauf
    o = fehl(s, B_PRO); chk('Probe: PROBELAUF bestanden', 'PROBELAUF bestanden' in o and zust(s) == z0, o[-300:])
    s.q(B_EIN); z1 = zust(s); chk('B eingespielt: schreibbar, Bereiche', katalog(s)['cockpit_nachpruefung_richtig']['schreibbar'] and (katalog(s)['cockpit_np_runde_max']['min'], katalog(s)['cockpit_np_runde_max']['max']) == (3, 6))
    o = s.q(B_EIN, fail=False); chk('Zweitlauf: schon eingespielt, nichts geändert', 'schon eingespielt' in o and zust(s) == z1, o[-300:])
    # Seite: Werte ändern; Altfall kippt nicht, neue Besprechung hält fest
    alt = nps(s); chk('Altfälle: 4 Etappen mit 3/2/7', len(alt) == 4 and all(wk(v) == (3, 2, 7) for v in alt.values()), [wk(v) for v in alt.values()])
    for k, w in (('cockpit_nachpruefung_anzahl', 2), ('cockpit_nachpruefung_richtig', 1)):
        r = setzen(s, [(k, w, rev(s, k))], k); chk(f'Seite: {k}={w} angenommen', r['ok'], r)
    r = setzen(s, [('cockpit_nachpruefung_lerntage', 30, rev(s, 'cockpit_nachpruefung_lerntage'))], 'l'); chk('Seite: lerntage=30 angenommen', r['ok'], r)
    r = setzen(s, [('cockpit_nachpruefung_anzahl', 1, rev(s, 'cockpit_nachpruefung_anzahl'))], 'x'); chk('Seite: anzahl=1 bei richtig=1 ok, bei 2 wäre abgelehnt', r['ok'], r)
    r = setzen(s, [('cockpit_nachpruefung_richtig', 2, rev(s, 'cockpit_nachpruefung_richtig'))], 'y'); chk('Seite: richtig=2 > anzahl=1 abgelehnt (EINST_ABHAENGIGKEIT)', not r['ok'] and 'EINST_ABHAENGIGKEIT' in [f['code'] for f in r['fehler']], r)
    chk('Altfälle kippen nicht (immer noch 3/2/7)', all(wk(v) == (3, 2, 7) for v in nps(s).values()) and nps(s) == alt, [wk(v) for v in nps(s).values()])
    besprochen(s, 'e9'); neu = nps(s)['e9']
    chk('neue Besprechung hält 1/1/30 fest', wk(neu) == (1, 1, 30), wk(neu))
    chk('Altfälle weiter 3/2/7 nach der neuen Besprechung', all(wk(nps(s)[f'e{i}']) == (3, 2, 7) for i in range(1, 5)))
    r = setzen(s, [('cockpit_nachpruefung_anzahl', 3, rev(s, 'cockpit_nachpruefung_anzahl'))], 'z'); chk('Seite: anzahl=3', r['ok'], r)
    chk('e9 behält 1/1/30 auch nach neuer Einstellung', wk(nps(s)['e9']) == (1, 1, 30))
    besprochen(s, 'e10'); chk('weitere Besprechung e10 nimmt 3/1/30', wk(nps(s)['e10']) == (3, 1, 30), wk(nps(s)['e10']))
    s.q("update schule.cockpit_besprechung_etappe set besprochen_am = null where lernziel = 'e10'"); s.q("update schule.cockpit_besprechung_etappe set besprochen_am = now() where lernziel = 'e10'")
    r = setzen(s, [('cockpit_nachpruefung_lerntage', 14, rev(s, 'cockpit_nachpruefung_lerntage'))], 'w')
    s.q("update schule.cockpit_besprechung_etappe set besprochen_am = null where lernziel = 'e10'"); s.q("update schule.cockpit_besprechung_etappe set besprochen_am = now() where lernziel = 'e10'")
    chk('erneutes Markieren als Besprochen hält die dann geltenden Werte fest (3/1/14)', wk(nps(s)['e10']) == (3, 1, 14), wk(nps(s)['e10']))
    # Rücknahme: A erst nach B
    o = fehl(s, A_RUE); chk('Rücknahme A bei eingespieltem B: Abbruch', 'ABBRUCH' in o and 'Teil B' in o, o[-300:])
    o = s.q(B_RUE, fail=False); chk('Rücknahme B', 'Katalogzeilen wie live' in o, o[-300:])
    o = s.q(A_RUE, fail=False); chk('Rücknahme A danach ok', 'Trigger weg' in o, o[-300:])
    X.ende(s)
    print('ZAHL', ZAHL[0], 'FAIL', len(FAIL))
    return not FAIL
if __name__ == '__main__': sys.exit(0 if main() else 1)
