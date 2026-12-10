# EINST-NP Teil A (Werte festhalten) im ECHTEN NP-RUNDE-Nachbau (echte Buchungskette und echte Pakettexte, np_runde_e2e): Paket A = tools/tests/aus/einst_np_werte_{einspielen,probe,ruecknahme}.sql.
# Gruppen: k1 ohne Wertänderung verhält sich A wie die NP-RUNDE-Hülle (Vergleich Tag für Tag, Antworten richtig/falsch); k2 Altfall: laufende Nachprüfung behält ihre Werte nach Änderung JEDES einzelnen Werts
# (Gegenprobe ohne A kippt); k3 neue Besprechung nimmt die neuen Werte; k4 erneute Besprechung derselben Etappe; k5 Trigger-Bedingungen; k6 Rücknahme/Zweitlauf/erneut/Probe; k7 fremde Zustände;
# k8 Antwortweg mit festgehaltenen Werten; k9 NP-RUNDE-Rücknahme bei eingespieltem A abgelehnt. Aufruf: python3 -I tools/tests/np_runde_werte_test.py  (vom Repo-Wurzelverzeichnis)
import sys, json, pathlib
sys.path.insert(0, 'tools/tests')
import np_runde_e2e as X
T = X.T; AUS = T / 'aus'
EIN = (AUS / 'einst_np_werte_einspielen.sql').read_text(); PRO = (AUS / 'einst_np_werte_probe.sql').read_text(); RUE = (AUS / 'einst_np_werte_ruecknahme.sql').read_text()
NPR = (AUS / 'np_runde_ruecknahme.sql').read_text()
ZAHL = {}; FAIL = []
def chk(g, name, cond, info=''):
    ZAHL[g] = ZAHL.get(g, 0) + 1
    if not cond: FAIL.append((g, name)); print('FAIL', g, name, str(info)[:500])
def tag(s, n=1): s.q('set local session_replication_role = replica'); X.tag(s, n); s.q('set local session_replication_role = origin')   # die Testhilfe verschiebt besprochen_am: ohne Trigger
def ohne_zeit(d): return {k: {a: b for a, b in v.items() if a != 'entschieden_am'} for k, v in d.items()}
def nps(s):
    return {r[0]: r[1] for r in json.loads(s.q("select coalesce(jsonb_agg(jsonb_build_array(lernziel, np) order by lernziel), '[]') from schule.cockpit_besprochen_stand(1)"))}
def wk(np): return (np['soll'], np['richtig_noetig'], np['frist_lerntage'])
def regel(s, k, w): s.q(f"insert into schule.regel values ('{k}', '{w}', 'x') on conflict (schluessel) do update set wert = excluded.wert")
def besprochen(s, lz, vor='0 minutes'):
    s.q(f"insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am, stufe, neue_aufgabe_id, fehler_aufgaben, besprochen_am) values (2, 1, 1, '{lz}', now(), 3, 1000 * {lz[1:]} + 3, array[1000 * {lz[1:]} + 1, 1000 * {lz[1:]} + 2], now() - interval '{vor}')")
def spalten(s): return json.loads(s.q("select coalesce(jsonb_agg(jsonb_build_array(id, lernziel, np_anzahl, np_richtig, np_lerntage) order by id), '[]') from schule.cockpit_besprechung_etappe"))
def fehl(s, sql):
    s.q('savepoint fx'); o = s.q(sql, fail=False); s.q('rollback to savepoint fx'); return o
def zust(s): return s.q("select md5(string_agg(p.oid::regprocedure::text || md5(p.prosrc), ',' order by p.oid::regprocedure::text)) from pg_proc p where p.pronamespace = 'schule'::regnamespace") + s.q("select count(*) from pg_trigger where tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and not tgisinternal")
def k1(ref, neu, L):
    for s in (ref, neu): X.neu(s)
    for t in range(4):
        zr, zn = X.zeilen(ref), X.zeilen(neu); chk('k1', f'{L} Tag {t}: gleiche Runde', zr == zn, (zr, zn))
        for z in zn:
            if z[1] is not None:
                for s in (ref, neu):
                    if (t + int(z[0][-1])) % 3 == 0: X.ans(s, z[1], False, 0, 1); X.ans(s, z[1], False, 0, 2)
                    else: X.ans(s, z[1], True)
        chk('k1', f'{L} Tag {t}: np-Stand aller Etappen gleich wie ohne A', ohne_zeit(nps(ref)) == ohne_zeit(nps(neu)), (nps(ref), nps(neu)))
        for s in (ref, neu): tag(s)
    for s in (ref, neu): X.ende(s)
WERTE = [('cockpit_nachpruefung_anzahl', 2, 0), ('cockpit_nachpruefung_richtig', 1, 1), ('cockpit_nachpruefung_lerntage', 30, 2)]
def main():
    X.start()
    ref = X.lade('npwr', False, True); neu = X.lade('npwn', False, True); X.pf('npwn', AUS / 'einst_np_werte_einspielen.sql')
    alt = X.lade('npwa', False, True)   # NP-RUNDE, Paket A kommt erst nach den Altfällen (in der Transaktion)
    k1(ref, neu, 'kb alt')
    for L, reih in (('kb WDH2 vor NP-RUNDE', 'vorher'), ('kb WDH2 nach NP-RUNDE', 'nachher')):
        r2 = X.lade('npwr2', True, True, reih); n2 = X.lade('npwn2', True, True, reih); X.pf('npwn2', AUS / 'einst_np_werte_einspielen.sql')
        k1(r2, n2, L); r2.close(); n2.close()
    # k2 Altfall: A wird erst nach den besprochenen Etappen eingespielt; danach jeden Wert einzeln ändern
    for name, w, i in WERTE:
        for s in (ref, alt): X.neu(s)
        vor = nps(alt); o = alt.q(EIN, fail=False)
        chk('k2', f'{name}: Einspielen mit Altfällen ok', 'ERROR' not in o and nps(alt) == vor == nps(ref), o[:300])
        chk('k2', f'{name}: Altfälle haben die heute geltenden Werte fest (3/2/7)', all(x[2:] == [3, 2, 7] for x in spalten(alt)) and len(spalten(alt)) == 4, spalten(alt))
        for s in (ref, alt): regel(s, name, w)
        a, r_ = nps(alt), nps(ref)
        chk('k2', f'{name}={w}: Altfall behält seine Werte', all(wk(v) == (3, 2, 7) for v in a.values()) and a == vor, [wk(v) for v in a.values()])
        chk('k2', f'{name}={w}: Gegenprobe ohne A rechnet sofort mit dem neuen Wert', all(wk(v) != (3, 2, 7) for v in r_.values()), [wk(v) for v in r_.values()])
        for s in (ref, alt): X.ende(s)
    # k3 neue Besprechung nimmt die neuen Werte, Altfall nicht
    for s in (ref, alt): X.neu(s)
    alt.q(EIN)
    for n, w, _ in WERTE: regel(alt, n, w)
    regel(alt, 'cockpit_nachpruefung_richtig', 1)
    besprochen(alt, 'e9'); a = nps(alt)
    chk('k3', 'neue Besprechung (e9): 2/1/30', wk(a['e9']) == (2, 1, 30), wk(a['e9']))
    chk('k3', 'Altfälle e1..e4 weiter 3/2/7', all(wk(a[f'e{i}']) == (3, 2, 7) for i in range(1, 5)), [wk(a[f'e{i}']) for i in range(1, 5)])
    # k4 erneute Besprechung derselben Etappe (e1): neue Zeile, spätere besprochen_am -> neue Werte; alte Zeile behält ihre
    besprochen(alt, 'e1', '0 minutes'); a = nps(alt)
    chk('k4', 'erneute Besprechung e1: nimmt 2/1/30', wk(a['e1']) == (2, 1, 30), wk(a['e1']))
    sp = [x for x in spalten(alt) if x[1] == 'e1']; chk('k4', 'alte Zeile von e1 behält 3/2/7, neue 2/1/30', sorted(x[2:] for x in sp) == [[2, 1, 30], [3, 2, 7]], sp)
    # k5 Trigger-Bedingungen
    alt.q("update schule.cockpit_besprechung_etappe set stufe = stufe where lernziel = 'e2'"); chk('k5', 'unbeteiligte Änderung lässt Werte', [x for x in spalten(alt) if x[1] == 'e2'][0][2:] == [3, 2, 7])
    alt.q("update schule.cockpit_besprechung_etappe set besprochen_am = null where lernziel = 'e2'"); chk('k5', 'besprochen_am leer: Werte bleiben stehen', [x for x in spalten(alt) if x[1] == 'e2'][0][2:] == [3, 2, 7])
    alt.q("update schule.cockpit_besprechung_etappe set besprochen_am = now() where lernziel = 'e2'"); chk('k5', 'wieder besprochen: Werte werden neu festgehalten (2/1/30)', [x for x in spalten(alt) if x[1] == 'e2'][0][2:] == [2, 1, 30])
    alt.q("insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am) values (2, 1, 1, 'e10', now())")
    chk('k5', 'nicht besprochene Zeile bleibt leer', [x for x in spalten(alt) if x[1] == 'e10'][0][2:] == [None, None, None])
    alt.q("update schule.cockpit_besprechung_etappe set besprochen_am = now() where lernziel = 'e10'"); chk('k5', 'beim Besprechen gefüllt', [x for x in spalten(alt) if x[1] == 'e10'][0][2:] == [2, 1, 30])
    for s in (ref, alt): X.ende(s)
    # k8 Antwortweg: Altfall-Etappe mit festgehaltenen 3/2/7, danach richtig=3 und anzahl=1 geändert; Antworten werden nach 3/2 beurteilt
    for s in (ref, neu): X.neu(s)
    for n, w in (('cockpit_nachpruefung_anzahl', 1), ('cockpit_nachpruefung_richtig', 1)): regel(neu, n, w); regel(ref, n, w)
    for t in range(4):
        zn = X.zeilen(neu); X.zeilen(ref)
        for z in zn:
            if z[0] == '1/e1' and z[1] is not None: X.ans(neu, z[1], True)
        tag(neu); tag(ref)
    a, r_ = nps(neu)['e1'], nps(ref)['e1']
    chk('k8', 'festgehalten 3/2: nach den richtigen Antworten bestanden mit 2 Antworten', wk(a)[:2] == (3, 2) and a['status'] == 'bestanden' and a['gezaehlt'] == 2, a)
    chk('k8', 'Gegenprobe ohne A: Regelwerte 1/1 gelten', wk(r_)[:2] == (1, 1), r_)
    for s in (ref, neu): X.ende(s)
    # k6 Rücknahme, Zweitlauf, erneut, Probe (in einer Transaktion mit Seed)
    s = alt; X.neu(s); z0 = zust(s)
    o = fehl(s, PRO); chk('k6', 'Probe ohne A: PROBELAUF bestanden, nichts geändert', 'PROBELAUF bestanden' in o and zust(s) == z0, o[:300])
    o = (s.q(RUE, fail=False)); chk('k6', 'Rücknahme im Ausgangszustand: nichts zu tun', 'nichts zu tun' in o, o[:300])
    s.q(EIN); z1 = zust(s); chk('k6', 'Einspielen ändert den Stand', z1 != z0)
    o = s.q(EIN, fail=False); chk('k6', 'Zweitlauf: schon eingespielt, nichts geändert', 'schon eingespielt' in o and zust(s) == z1, o[:300])
    o = fehl(s, PRO); chk('k6', 'Probe nach Einspielen: nichts geändert', 'PROBELAUF bestanden' in o and zust(s) == z1, o[:300])
    for n, w, _ in WERTE: regel(s, n, w)
    spA = spalten(s); o = (s.q(RUE, fail=False))
    chk('k6', 'Rücknahme: Funktionen (md5) und Trigger wie vor A', 'ERROR' not in o and zust(s) == z0, o[:300])
    chk('k6', 'Rücknahme: Spalten bleiben, festgehaltene Werte geleert', len(spalten(s)) == len(spA) and all(x[2:] == [None, None, None] for x in spalten(s)), spalten(s))
    chk('k6', 'nach Rücknahme gelten wieder die Regelwerte', all(wk(v) == (2, 1, 30) for v in nps(s).values()), [wk(v) for v in nps(s).values()])
    o = (s.q(RUE, fail=False)); chk('k6', 'zweite Rücknahme: nichts zu tun', 'nichts zu tun' in o and zust(s) == z0, o[:300])
    besprochen(s, 'e9')   # während der Rücknahme besprochen: leer
    chk('k6', 'ohne Trigger bleibt neue Zeile leer', [x for x in spalten(s) if x[1] == 'e9'][0][2:] == [None, None, None])
    o = s.q(EIN); chk('k6', 'erneut einspielen: alle besprochenen Zeilen mit den dann geltenden Werten (2/1/30) gefüllt', 'ERROR' not in o and [x for x in spalten(s) if x[1] == 'e1'][0][2:] == [2, 1, 30] and [x for x in spalten(s) if x[1] == 'e9'][0][2:] == [2, 1, 30], (o[:300], spalten(s)))
    chk('k6', 'erneut: Stand wie nach dem ersten Einspielen', zust(s) == z1)
    X.ende(s)
    # k7 fremde Zustände
    X.neu(s := alt)
    for sql, f in (("create or replace function schule.wd_regel(p text, p_std integer) returns integer language sql stable set search_path to '' as $$ select 1 $$;", 'md5'),
                   ("do $x$ declare d text := pg_get_functiondef(to_regprocedure('schule.cockpit_nachpruefung_np0(bigint, bigint, text, timestamp with time zone, smallint, bigint[])')); begin execute replace(d, 'AS $function$', 'AS $function$ /* x */ '); end $x$;", 'md5'),
                   ("do $x$ declare d text := pg_get_functiondef(to_regprocedure('schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])')); begin execute replace(d, 'AS $function$', 'AS $function$ /* x */ '); end $x$;", 'weder im NP-RUNDE-Stand'),
                   ("alter table schule.cockpit_besprechung_etappe add column np_anzahl integer;", 'nicht smallint'),
                   ("create trigger fremd before update on schule.cockpit_besprechung_etappe for each row execute function schule.np_runde_ab() ;", None),):
        if f is None: continue
        s.q('savepoint k7'); s.q(sql); z = zust(s); o = fehl(s, EIN)
        chk('k7', f'{f}: Abbruch, nichts geändert', 'ABBRUCH' in o and f in o and 'nichts geändert' in o and zust(s) == z, o[:300]); s.q('rollback to savepoint k7')
    s.q('savepoint k7'); s.q("create function schule.fremd_t() returns trigger language plpgsql as $$ begin return new; end $$; create trigger fremd before update on schule.cockpit_besprechung_etappe for each row execute function schule.fremd_t();")
    o = fehl(s, EIN); chk('k7', 'fremder Trigger: Abbruch', 'andere Trigger' in o, o[:300]); s.q('rollback to savepoint k7')
    X.ende(s)
    # k9 NP-RUNDE-Rücknahme bei eingespieltem A abgelehnt
    X.neu(s := alt); s.q(EIN); z = zust(s)
    o = fehl(s, NPR); chk('k9', 'NP-RUNDE-Rücknahme bei eingespieltem A: Abbruch, nichts geändert', 'ABBRUCH' in o and 'nichts geändert' in o and zust(s) == z, o[:300])
    X.ende(s)
    print('ZAHL', ZAHL, 'FAIL', len(FAIL))
    for f in FAIL: print(f)
    return not FAIL
if __name__ == '__main__': sys.exit(0 if main() else 1)
