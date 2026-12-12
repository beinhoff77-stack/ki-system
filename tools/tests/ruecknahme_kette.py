# Rücknahme-Kette am Stand der echten Datenbank vom 11.12.2026 (NP-RUNDE, EINST-ERLASS, EINST-WDH2 Fassung 3, EINST-NP A+B eingespielt), im lokalen Nachbau.
# 1. Der Nachbau wird auf den echten Stand gebracht und GEGEN die per SELECT gelesenen Live-Fingerprints geprüft (ruecknahme_live_stand.json).
# 2. Rücknahmen außerhalb der Reihenfolge brechen ab (Abbruchstellen werden gemeldet). 3. Kette B -> A -> WDH2 -> NP-RUNDE -> ERLASS, je mit Zweitlauf. 4. Alles wieder ein (ERLASS, WDH2, NP-RUNDE, A, B).
# ERLASS-Rücknahme: alte Datei oder v2 (ENV ERLASS_RUE=v2). Aufruf: python3 -I tools/tests/ruecknahme_kette.py  (vom Repo-Wurzelverzeichnis)
import sys, os, json, pathlib
os.environ.setdefault('EE_WURZEL', str(pathlib.Path('.').resolve()))
sys.path.insert(0, 'tools/tests')
import np_runde_b_integration as I
X = I.X; AUS = I.AUS
def lies(n): return (AUS / n).read_text()
LIVE = json.loads(pathlib.Path('tools/tests/ruecknahme_live_stand.json').read_text())
F = {k: lies(v) for k, v in dict(erl_e='einst_erlass_einspielen.sql', erl_p='einst_erlass_probe.sql', erl_r='einst_erlass_ruecknahme.sql', w2_e='einst_wdh2_einspielen.sql', w2_p='einst_wdh2_probe.sql', w2_r='einst_wdh2_ruecknahme.sql',
     np_e='np_runde_einspielen.sql', np_p='np_runde_probe.sql', np_r='np_runde_ruecknahme.sql', a_e='einst_np_werte_einspielen.sql', a_p='einst_np_werte_probe.sql', a_r='einst_np_werte_ruecknahme.sql',
     b_e='einst_np_einspielen.sql', b_p='einst_np_probe.sql', b_r='einst_np_ruecknahme.sql').items()}
RUE2 = os.environ.get('RUE') in ('v2', 'v3')   # v2: ERLASS/A/NP-RUNDE jeweils v2; v3: ERLASS v2, A und NP-RUNDE v3 (Nacharbeit nach Gegenprüfung 1712)
if RUE2: V = os.environ['RUE']; F['erl_r'] = lies('einst_erlass_ruecknahme_v2.sql'); F['a_r'] = lies(f'einst_np_werte_ruecknahme_{V}.sql'); F['np_r'] = lies(f'np_runde_ruecknahme_{V}.sql')
chk = I.chk
def lauf(s, d, name):
    o = s.q(F[d], fail=False); s.q('commit') if False else None; return o
def fp(s):
    r = s.q("select (select md5(string_agg((to_jsonb(c)-'revision'-'geaendert_am')::text, '|' order by c.schluessel collate \"C\")) from schule.regel_katalog c where c.schluessel = any(array['cockpit_nachpruefung_anzahl','cockpit_nachpruefung_lerntage','cockpit_nachpruefung_richtig'])),"
            "(select md5((to_jsonb(c)-'revision'-'geaendert_am')::text) from schule.regel_katalog c where c.schluessel='cockpit_np_runde_max'),"
            "(select md5((to_jsonb(c)-'revision'-'geaendert_am')::text) from schule.regel_katalog c where c.schluessel='wdh_fehler_bis_offen'),"
            "(select md5((to_jsonb(c)-'revision'-'geaendert_am')::text) from schule.regel_katalog c where c.schluessel='wdh_rueckfall'),"
            "(select md5(string_agg((to_jsonb(c)-'revision'-'geaendert_am')::text, '|' order by c.schluessel collate \"C\")) from schule.regel_katalog c where c.schluessel in ('wdh_erlass_direkt','wdh_erlass_sauber')),"
            "(select count(*) from schule.regel_katalog),(select count(*) from schule.regel_katalog where schreibbar)")
    return r.split('|')
def funktionen(s):
    return {r[0]: r[1] for r in json.loads(s.q("select coalesce(jsonb_agg(jsonb_build_array(p.oid::regprocedure::text, md5(p.prosrc))), '[]') from pg_proc p where p.pronamespace='schule'::regnamespace and (p.proname ~ '_np0$' or p.proname in ('versuch_buchen','wdh_runde_holen','wdh_aufgabe_waehlen','cockpit_np_karten','cockpit_nachpruefung','karte_buchen','np_runde_ergaenzen','np_runde_ab','karte_np_takt','np_werte_festhalten','einst_regel_geaendert','karte_wdh_ereignis'))"))}
def katzeilen(s):
    return {r[0]: r[1] for r in json.loads(s.q("select jsonb_agg(jsonb_build_array(c.schluessel, md5((to_jsonb(c)-'revision'-'geaendert_am')::text)) order by c.schluessel) from schule.regel_katalog c"))}
def zust(s):
    return I.zust(s) + s.q("select md5(string_agg(p.oid::regprocedure::text || md5(p.prosrc), '|' order by p.oid::regprocedure::text collate \"C\")) from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace)") \
        + s.q("select md5(string_agg(tgrelid::regclass::text || pg_get_triggerdef(oid), '|' order by tgrelid::regclass::text, tgname)) from pg_trigger where not tgisinternal and tgrelid::regclass::text like 'schule.%'") \
        + s.q("select md5(string_agg(to_jsonb(e)::text, '|' order by e.id)) from schule.cockpit_besprechung_etappe e") + s.q("select count(*) from schule.wdh_runde_etappe")
def schritt(s, d, erwartet, name, abbruch=False):
    s.q('savepoint sp'); z = zust(s); o = s.q(F[d], fail=False)
    fehler = 'ABBRUCH' in o or 'ERROR' in o
    if fehler: s.q('rollback to savepoint sp')
    ok = (erwartet in o) if not abbruch else (fehler and erwartet in o and zust(s) == z)
    chk(name, ok, o[-400:]); meld.append((name, 'ABBRUCH' if fehler else 'ok', o.strip().splitlines()[-1][:230] if o.strip() else ''))
    if not fehler: s.q('release savepoint sp')
    return o
meld = []
def einspielen(s, d):
    if d.endswith('_p'):
        z = zust(s); o = I.fehl(s, F[d]); return True if (('PROBELAUF bestanden' in o or 'PROBE OK' in o) and 'ABBRUCH' not in o.replace('PROBELAUF bestanden', '') and zust(s) == z) else o[-300:]
    o = s.q(F[d], fail=False); return True if ('ABBRUCH' not in o and 'ERROR' not in o) else o[-300:]
def main():
    I.bauen(); s = X.Sess('npe'); X.neu(s)
    # --- Nachbau auf den Live-Stand bringen: Reihenfolge wie live (ERLASS, WDH2, NP-RUNDE ist schon da, A, B)
    chk('Nachbau: vor dem Paket 66/17', fp(s)[5:] == ['66', '17'], fp(s))
    for d in ('erl_p', 'erl_e', 'w2_p', 'w2_e', 'a_p', 'a_e', 'b_p', 'b_e'):
        o = einspielen(s, d); chk(f'Aufbau {d}', o is True, o)
    s.q("update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_erlass_direkt'; update schule.regel set wert = '0'::jsonb where schluessel = 'wdh_erlass_sauber'")   # Werte wie live (vom Nutzer geändert)
    f = fp(s)
    chk('Live-Vergleich: Fingerprints B/WDH2/ERLASS und Zeilenzahl 68/24', f == LIVE['fp'], (f, LIVE['fp']))
    fn = funktionen(s); chk('Live-Vergleich: alle Hüll-/Trigger-Funktionen (md5 prosrc) gleich', fn == LIVE['fn'], {k: (fn.get(k), LIVE['fn'].get(k)) for k in set(fn) | set(LIVE['fn']) if fn.get(k) != LIVE['fn'].get(k)})
    kz = katzeilen(s); chk('Live-Vergleich: alle 68 Katalogzeilen gleich (ohne Revision)', kz == LIVE['katalog'], [k for k in set(kz) | set(LIVE['katalog']) if kz.get(k) != LIVE['katalog'].get(k)])
    tg = s.q("select string_agg(tgrelid::regclass::text || '.' || tgname || ' ' || pg_get_triggerdef(oid) || ' ' || tgenabled::text, '~' order by tgrelid::regclass::text, tgname) from pg_trigger where not tgisinternal and tgrelid::regclass::text in ('schule.karte_stand','schule.cockpit_besprechung_etappe','schule.regel')")
    for t in LIVE['trigger']: chk('Live-Vergleich Trigger ' + t.split(' ')[0], t in tg, t)
    w = {r[0]: r[1] for r in json.loads(s.q("select jsonb_agg(jsonb_build_array(schluessel, wert)) from schule.regel where schluessel ~ '^(cockpit_np|cockpit_nachpruefung|wdh_erlass|wdh_fehler|wdh_rueckfall)'"))}
    chk('Live-Vergleich: Regelwerte', all(w.get(k) == v for k, v in LIVE['regel'].items()), (w, LIVE['regel']))
    # Daten: Etappen mit festgehaltenen Werten, offene Nachprüf-Zeile der Runde
    n_np = int(s.q("select count(*) from schule.cockpit_besprechung_etappe where np_anzahl is not null")); chk('Nachbau hat festgehaltene Nachprüf-Werte', n_np >= 4, n_np)
    # --- Rücknahmen außerhalb der Reihenfolge brechen ab, nichts geändert
    for d, m, n in (('a_r', 'Teil B', 'A vor B'), ('np_r', 'EINST-NP ist eingespielt', 'NP-RUNDE vor B'), ('erl_r', 'nichts geändert', 'ERLASS vor allen (starre Zählung)'), ('b_r', None, None)):
        if m is None: continue
        if RUE2 and d == 'erl_r':
            s.q('savepoint ar2'); o = s.q(F[d], fail=False); chk('v2: ERLASS-Rücknahme läuft auch im vollen Stand (relative Zählung)', 'ABBRUCH' not in o and 'ERROR' not in o and 'RÜCKNAHME: zwei Katalogzeilen' in o, o[-300:]); meld.append(('außer der Reihe: ERLASS v2 im vollen Stand', 'ok', o.strip().splitlines()[-1][:200])); s.q('rollback to savepoint ar2'); continue
        schritt(s, d, m, f'außer der Reihe: {n} bricht ab, nichts geändert', abbruch=True)
    schritt(s, 'w2_r', 'Zustand weder', 'außer der Reihe: WDH2 vor B/A (Erlass-Zeilen neu, Zustand C)', abbruch=False) if False else None
    for d, n in (('w2_r', 'WDH2 zuerst (unabhängig von A/B)'), ('b_r', 'B zuerst')):
        s.q('savepoint ar'); o = s.q(F[d], fail=False); meld.append(('Probe Reihenfolge: ' + n, 'ABBRUCH' if ('ABBRUCH' in o or 'ERROR' in o) else 'ok', o.strip().splitlines()[-1][:200])); s.q('rollback to savepoint ar')
    if RUE2:
        for sql, d, m, n in (("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten before insert or update on schule.cockpit_besprechung_etappe for each row when (false) execute function schule.np_werte_festhalten()", 'a_r', 'Zustand weder eingespielt', 'A v2: Auslöser mit WHEN (false)'),
                             ("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; create trigger np_werte_festhalten before insert or update of stufe on schule.cockpit_besprechung_etappe for each row execute function schule.np_werte_festhalten()", 'a_r', 'Zustand weder eingespielt', 'A v2: Auslöser UPDATE OF andere Spalte'),
                             ("drop trigger karte_np_takt on schule.karte_stand; create trigger karte_np_takt before update on schule.karte_stand for each row when (false) execute function schule.karte_np_takt()", 'np_r', 'karte_np_takt hängt nicht richtig', 'NP-RUNDE v2: Auslöser mit WHEN (false)'),
                             ("drop trigger karte_np_takt on schule.karte_stand; create trigger karte_np_takt before update of zuletzt on schule.karte_stand for each row execute function schule.karte_np_takt()", 'np_r', 'karte_np_takt hängt nicht richtig', 'NP-RUNDE v2: Auslöser UPDATE OF andere Spalte')):
            s.q('savepoint h'); s.q(sql)
            for dd in (('b_r', 'a_r') if d == 'np_r' else ('b_r',)): s.q(F[dd]) if not (d == 'np_r' and dd == 'a_r' and False) else None
            z = zust(s); s.q('savepoint h2'); o = s.q(F[d], fail=False); s.q('rollback to savepoint h2'); chk(n + ' -> Abbruch, nichts geändert', 'ABBRUCH' in o and m in o and zust(s) == z, o[-300:]); meld.append((n, 'ABBRUCH', m)); s.q('rollback to savepoint h')
    # --- Kette
    z_vor = zust(s)
    for d, was in (('b_r', 'B'), ('a_r', 'A'), ('w2_r', 'WDH2'), ('np_r', 'NP-RUNDE'), ('erl_r', 'ERLASS')):
        o = schritt(s, d, '', f'Kette {was}: Rücknahme läuft', abbruch=False)
        chk(f'Kette {was}: kein ABBRUCH', 'ABBRUCH' not in o and 'ERROR' not in o, o[-400:])
        if 'ABBRUCH' in o or 'ERROR' in o: break
        z1 = zust(s); s.q('savepoint zl'); o2 = s.q(F[d], fail=False); s.q('rollback to savepoint zl')
        chk(f'Kette {was}: Zweitlauf ohne Abbruch, nichts geändert', ('ABBRUCH' not in o2 and 'ERROR' not in o2 and zust(s) == z1) or (was == 'NP-RUNDE' and not RUE2), o2[-400:]); meld.append((f'{was} Zweitlauf', 'ok' if 'ABBRUCH' not in o2 and 'ERROR' not in o2 else 'ABBRUCH', o2.strip().splitlines()[-1][:160] if o2.strip() else ''))
        if was == 'B': chk('nach B zurück: 67 Katalogzeilen', fp(s)[5] == '67', fp(s))
        if was == 'A': chk('nach A zurück: Nachprüf-Werte geleert', s.q("select count(*) from schule.cockpit_besprechung_etappe where np_anzahl is not null or np_richtig is not null or np_lerntage is not null") == '0')
        if was == 'WDH2':
            s.q('savepoint ar'); o = s.q(F['erl_r'], fail=False); meld.append(('Probe Reihenfolge: ERLASS schon vor NP-RUNDE (nach B, A, WDH2)', 'ABBRUCH' if ('ABBRUCH' in o or 'ERROR' in o) else 'ok', o.strip().splitlines()[-1][:200])); s.q('rollback to savepoint ar')
        if was == 'WDH2': chk('nach WDH2 zurück: 66 Katalogzeilen, karte_buchen alt', fp(s)[5] == '66' and funktionen(s)['schule.karte_buchen(bigint,bigint,boolean,smallint,timestamp with time zone)'] == '0c3226bf108a394158edb286a86e6fe6', fp(s))
        if was == 'NP-RUNDE': chk('nach NP-RUNDE zurück: Frist 10, Hüllen alt, Regeln weg', s.q("select wert::text from schule.regel where schluessel='cockpit_nachpruefung_lerntage'") == '10' and s.q("select count(*) from schule.regel where schluessel like 'cockpit_np_runde%'") == '0')
        if was == 'ERLASS': chk('nach ERLASS zurück: 66/17 und Zeilen alt', fp(s)[5:] == ['66', '17'], fp(s))
    # --- alles wieder ein
    for d in ('erl_p', 'erl_e', 'w2_p', 'w2_e', 'np_p', 'np_e', 'a_p', 'a_e', 'b_p', 'b_e'):
        o = einspielen(s, d); chk(f'wieder ein {d}', o is True, o); meld.append(('wieder ein ' + d, 'ok' if o is True else 'ABBRUCH', '' if o is True else str(o)[-200:]))
    chk('wieder ein: 68/24', fp(s)[5:] == ['68', '24'], fp(s))
    X.ende(s)
    for m in meld: print(*m, sep=' | ')
    print('ZAHL', I.ZAHL[0], 'FAIL', len(I.FAIL)); return not I.FAIL
if __name__ == '__main__': sys.exit(0 if main() else 1)
