# Test der EINST-ERLASS-Rücknahme v2 in allen Lagen (lokaler Nachbau am echten Stand, siehe ruecknahme_kette.py). Die alte Datei dient als Gegenprobe (bricht bei starrer Zählung ab).
# Aufruf: python3 -I tools/tests/einst_erlass_ruecknahme_v2_test.py (vom Repo-Wurzelverzeichnis)
import sys, os, pathlib
os.environ['RUE'] = 'v2'
sys.path.insert(0, 'tools/tests')
import ruecknahme_kette as K
I = K.I; X = K.X; F = K.F; chk = I.chk
ALT = (K.AUS / 'einst_erlass_ruecknahme.sql').read_text(); V2 = F['erl_r']
def versuch(s, vorher, sql, nach=None):
    """Lage herstellen (Rücknahmen in vorher), Datei laufen lassen; (Ausgabe, Zustandsfingerprint vorher/nachher); alles zurückgerollt"""
    s.q('savepoint lage')
    for d in vorher:
        o = s.q(F[d], fail=False); assert 'ERROR' not in o, (d, o[-300:])
    if nach: s.q(nach)
    z = K.zust(s); s.q('savepoint v'); o = s.q(sql, fail=False); fehler = 'ABBRUCH' in o or 'ERROR' in o
    if fehler: s.q('rollback to savepoint v')
    z2 = K.zust(s); f = K.fp(s); s.q('rollback to savepoint lage'); return o, fehler, z == z2, f
def main():
    I.bauen(); s = X.Sess('npe'); X.neu(s)
    for d in ('erl_e', 'w2_e', 'a_e', 'b_e'):
        o = s.q(F[d], fail=False); chk('Aufbau ' + d, 'ABBRUCH' not in o and 'ERROR' not in o, o[-300:])
    LAGEN = [('voller Stand (ERLASS, WDH2, NP-RUNDE, A, B; 68/24)', []), ('B zurück (67)', ['b_r']), ('B, A zurück', ['b_r', 'a_r']), ('nur WDH2 zurück (67)', ['w2_r']),
             ('B, A, WDH2 zurück (66/19)', ['b_r', 'a_r', 'w2_r']), ('alles außer ERLASS zurück (66/19)', ['b_r', 'a_r', 'w2_r', 'np_r'])]
    for name, vor in LAGEN:
        o, fehler, gleich, f = versuch(s, vor, V2)
        chk(f'v2 läuft in Lage: {name}', not fehler and 'schreibbar' in o, o[-300:])
        o2, fehler2, gleich2, f2 = versuch(s, vor, ALT)
        print(f'  Lage {name}: v2 {"ok" if not fehler else "ABBRUCH"}; alte Datei {"ok" if not fehler2 else "ABBRUCH (starre Zählung)"}')
    o, fehler, gleich, f = versuch(s, [], V2, "insert into schule.regel_katalog select * from schule.regel_katalog where schluessel = 'wdh_runde_min' limit 0")
    # zusätzliche (künftige) Katalogzeile: Kopie einer Zeile unter neuem Schlüssel
    o, fehler, gleich, f = versuch(s, ['b_r', 'a_r', 'w2_r'], V2, "insert into schule.regel_katalog select (jsonb_populate_record(null::schule.regel_katalog, to_jsonb(c) || '{\"schluessel\": \"zukunft_test\"}')).* from schule.regel_katalog c where c.schluessel = 'wdh_runde_min'")
    chk('v2 läuft mit einer zusätzlichen (künftigen) Katalogzeile', not fehler and 'schreibbar' in o, o[-300:])
    o, fehler, gleich, f = versuch(s, ['b_r', 'a_r', 'w2_r'], ALT, "insert into schule.regel_katalog select (jsonb_populate_record(null::schule.regel_katalog, to_jsonb(c) || '{\"schluessel\": \"zukunft_test\"}')).* from schule.regel_katalog c where c.schluessel = 'wdh_runde_min'")
    chk('Gegenprobe: alte Datei bricht dort ab', fehler and 'nichts geändert' in o and gleich, o[-300:])
    # Abbrüche
    o, fehler, gleich, f = versuch(s, [], V2, "update schule.regel_katalog set min = '0'::jsonb, max = '5'::jsonb where schluessel = 'wdh_erlass_direkt'")
    chk('v2: Zeile inzwischen geändert -> Abbruch, nichts geändert', fehler and 'weder wie vom Paket noch wie vorher' in o and gleich, o[-300:])
    o, fehler, gleich, f = versuch(s, [], V2, "delete from schule.regel_katalog where schluessel = 'wdh_erlass_sauber'")
    chk('v2: Zeile fehlt -> Abbruch, nichts geändert', fehler and 'fehlen' in o and gleich, o[-300:])
    o, fehler, gleich, f = versuch(s, [], V2, "create function schule.zz_fremd() returns trigger language plpgsql set search_path = '' as $f$ begin if pg_trigger_depth() > 1 then return null; end if; update schule.regel_katalog set revision = revision + 1 where schluessel = 'wdh_runde_min'; return new; end $f$; create trigger zz_fremd after update on schule.regel_katalog for each statement execute function schule.zz_fremd()")
    chk('v2: Fremdtrigger, der andere Zeilen ändert -> Abbruch durch Selbstprüfung, nichts geändert', fehler and 'Selbstprüfung' in o and gleich, o[-300:])
    # Zweitlauf in jeder Lage und alter Zustand
    s.q('savepoint z'); s.q(V2); z = K.zust(s); o = s.q(V2, fail=False)
    chk('v2 Zweitlauf: nichts zu tun, nichts geändert', 'nichts zu tun' in o and K.zust(s) == z, o[-300:]); s.q('rollback to savepoint z')
    X.ende(s)
    print('ZAHL', I.ZAHL[0], 'FAIL', len(I.FAIL)); return not I.FAIL
if __name__ == '__main__': sys.exit(0 if main() else 1)
