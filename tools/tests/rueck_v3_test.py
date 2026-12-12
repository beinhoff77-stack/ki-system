# Negativtests der Rücknahme-Fassungen v3 (EINST-NP Teil A, NP-RUNDE) im lokalen Nachbau am echten Stand (siehe ruecknahme_kette.py). Jede Lage: Abbruch „nichts geändert“, Zustand (Funktionen, Trigger, Katalog, Regeln, Etappen) unverändert.
# Gegenprobe: die v2-Dateien laufen in den Lagen NULL/Sicherungsstand fälschlich weiter (belegt die Lücke). Aufruf: python3 -I tools/tests/rueck_v3_test.py (vom Repo-Wurzelverzeichnis)
import sys, os
os.environ['RUE'] = 'v3'
sys.path.insert(0, 'tools/tests')
import ruecknahme_kette as K
I = K.I; X = K.X; F = K.F; chk = I.chk
A3 = F['a_r']; N3 = F['np_r']; A2 = K.lies('einst_np_werte_ruecknahme_v2.sql'); N2 = K.lies('np_runde_ruecknahme_v2.sql')
HUELLE = 'cockpit_nachpruefung(bigint, bigint, text, timestamptz, smallint, bigint[])'
def aend(sig): return f"do $x$ declare d text := pg_get_functiondef('schule.{sig}'::regprocedure); begin execute regexp_replace(d, '\\$function\\$\\s*$', E'\\n-- fremd\\n$function$'); end $x$"
def versuch(s, vorher, prep, sql):
    s.q('savepoint lage')
    for d in vorher:
        o = s.q(F[d], fail=False); assert 'ERROR' not in o, (d, o[-300:])
    s.q(prep); z = K.zust(s); s.q('savepoint v'); o = s.q(sql, fail=False); fehler = 'ABBRUCH' in o or 'ERROR' in o
    if fehler: s.q('rollback to savepoint v')
    gleich = K.zust(s) == z; s.q('rollback to savepoint lage'); return o, fehler, gleich
def abbruch(s, name, vorher, prep, sql, muss=''):
    o, fehler, gleich = versuch(s, vorher, prep, sql); chk(name, fehler and 'ABBRUCH' in o and 'nichts geändert' in o and muss in o and gleich, o[-300:]); print('  ', name, '->', o.strip().splitlines()[-2][:120] if fehler else 'LAUF')
def main():
    I.bauen(); s = X.Sess('npe'); X.neu(s)
    for d in ('erl_e', 'w2_e', 'a_e', 'b_e'):
        o = s.q(F[d], fail=False); chk('Aufbau ' + d, 'ABBRUCH' not in o and 'ERROR' not in o, o[-300:])
    # ---- Teil A v3
    pre = ['b_r']
    abbruch(s, 'A v3: Hülle cockpit_nachpruefung fehlt (v_z NULL) -> Abbruch', pre, f"drop function schule.{HUELLE}", A3, 'Hülle: fehlt')
    abbruch(s, 'A v3: Hülle fremd (Text geändert) -> Abbruch', pre, aend(HUELLE), A3, 'Hülle: fremd')
    abbruch(s, 'A v3: Auslöser fehlt -> Abbruch', pre, "drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe", A3)
    abbruch(s, 'A v3: Triggerhelfer np_werte_festhalten geändert -> Abbruch', pre, aend('np_werte_festhalten()'), A3)
    abbruch(s, 'A v3: Sicherungsstand cockpit_nachpruefung_np0 verändert -> Abbruch', pre, aend('cockpit_nachpruefung_np0(bigint, bigint, text, timestamptz, smallint, bigint[])'), A3, 'Sicherungsstand')
    abbruch(s, 'A v3: Sicherungsstand cockpit_nachpruefung_np0 fehlt -> Abbruch', pre, 'drop function schule.cockpit_nachpruefung_np0(bigint, bigint, text, timestamptz, smallint, bigint[])', A3, 'Sicherungsstand')
    abbruch(s, 'A v3: np_runde_ab verändert -> Abbruch', pre, aend('np_runde_ab()'), A3, 'Sicherungsstand')
    # Gegenprobe v2 (Lücke): fehlende Hülle bei intaktem Trigger -> v2 läuft durch und leert Werte / legt Funktion an
    o, fehler, gleich = versuch(s, pre, f"drop function schule.{HUELLE}", A2); chk('Gegenprobe: A v2 bricht bei fehlender Hülle NICHT ab (belegt die Lücke)', not fehler and not gleich, o[-200:])
    o, fehler, gleich = versuch(s, pre, aend('cockpit_nachpruefung_np0(bigint, bigint, text, timestamptz, smallint, bigint[])'), A2); chk('Gegenprobe: A v2 prüft den Sicherungsstand nicht', not fehler, o[-200:])
    # Zweitlauf-Lagen A v3: nichts zu tun nur ohne Auslöser gleichen Namens
    s.q('savepoint z'); s.q(F['b_r']); s.q(A3); z = K.zust(s); o = s.q(A3, fail=False); chk('A v3 Zweitlauf: nichts zu tun, nichts geändert', 'nichts zu tun' in o and K.zust(s) == z, o[-200:])
    s.q("create function schule.np_fremd() returns trigger language plpgsql set search_path = '' as $f$ begin return new; end $f$; create trigger np_werte_festhalten before update on schule.cockpit_besprechung_etappe for each row execute function schule.np_fremd()")
    z = K.zust(s); s.q('savepoint v'); o = s.q(A3, fail=False)
    if 'ERROR' in o: s.q('rollback to savepoint v')
    chk('A v3 Zweitlauf mit fremdem Auslöser gleichen Namens -> Abbruch statt „nichts zu tun“', 'ABBRUCH' in o and 'nichts zu tun' not in o and K.zust(s) == z, o[-200:]); s.q('rollback to savepoint z')
    # ---- NP-RUNDE v3
    pre = ['b_r', 'a_r']
    NP0 = {'versuch_buchen': 'versuch_buchen_np0(schule.versuch)', 'wdh_runde_holen': 'wdh_runde_holen_np0(bigint, date)', 'wdh_aufgabe_waehlen': 'wdh_aufgabe_waehlen_np0(bigint, bigint, text, boolean)',
           'cockpit_np_karten': 'cockpit_np_karten_np0(bigint, bigint)', 'cockpit_nachpruefung': 'cockpit_nachpruefung_np0(bigint, bigint, text, timestamptz, smallint, bigint[])'}
    for n, sig in NP0.items():
        abbruch(s, f'NP-RUNDE v3: Sicherungsstand {n}_np0 verändert -> Abbruch', pre, aend(sig), N3, 'Sicherungsstand schule.' + sig.split('(')[0])
        abbruch(s, f'NP-RUNDE v3: Sicherungsstand {n}_np0 fehlt -> Abbruch', pre, 'drop function schule.' + sig, N3, 'Sicherungsstand schule.' + sig.split('(')[0])
    o, fehler, gleich = versuch(s, pre, aend(NP0['wdh_runde_holen']), N2); chk('Gegenprobe: NP-RUNDE v2 prüft die np0-Funktionen nur auf Existenz (läuft trotz verändertem Stand)', not fehler, o[-200:])
    abbruch(s, 'NP-RUNDE v3: Hülle versuch_buchen fehlt -> Abbruch', pre, 'drop function schule.versuch_buchen(schule.versuch)', N3, 'versuch_buchen')
    abbruch(s, 'NP-RUNDE v3: Hülle fremd -> Abbruch', pre, aend('wdh_runde_holen(bigint, date)'), N3, 'wdh_runde_holen')
    abbruch(s, 'NP-RUNDE v3: Auslöser karte_np_takt fehlt -> Abbruch', pre, 'drop trigger karte_np_takt on schule.karte_stand', N3, 'karte_np_takt')
    abbruch(s, 'NP-RUNDE v3: Triggerfunktion karte_np_takt geändert -> Abbruch', pre, aend('karte_np_takt()'), N3, 'karte_np_takt')
    abbruch(s, 'NP-RUNDE v3: np_runde_ergaenzen geändert -> Abbruch', pre, aend('np_runde_ergaenzen(bigint, date)'), N3, 'np_runde_ergaenzen')
    abbruch(s, 'NP-RUNDE v3: np_runde_ab geändert -> Abbruch', pre, aend('np_runde_ab()'), N3, 'np_runde_ab')
    abbruch(s, 'NP-RUNDE v3: np_runde_ab fehlt -> Abbruch', pre, 'drop function schule.np_runde_ab() cascade', N3)
    # Zweitlauf
    s.q('savepoint z'); s.q(F['b_r']); s.q(F['a_r']); s.q(N3); z = K.zust(s); o = s.q(N3, fail=False); chk('NP-RUNDE v3 Zweitlauf: nichts zu tun, nichts geändert', 'nichts zu tun' in o and K.zust(s) == z, o[-200:]); s.q('rollback to savepoint z')
    for nm, t in (('A v3', A3), ('NP-RUNDE v3', N3), ('Text-Rücknahme', None)):
        if t: chk(f'{nm}: unter 20.000 Bytes, genau eine do-Anweisung, lock_timeout 3 s', len(t.encode()) < 20000 and t.count('\ndo $') + t.startswith('do $') == 1 and "'lock_timeout', '3s'" in t)
    X.ende(s)
    print('ZAHL', I.ZAHL[0], 'FAIL', len(I.FAIL)); return not I.FAIL
if __name__ == '__main__': sys.exit(0 if main() else 1)
