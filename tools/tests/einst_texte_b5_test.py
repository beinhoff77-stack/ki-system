# Test des Text-Pakets EINST-TEXTE-B5 im Nachbau am echten Stand (ruecknahme_kette.py): Einspielen, Probe, Zweitlauf, Rücknahme, Abbrüche, Seiten-Lesefunktion, Wechselwirkung mit den anderen Rücknahmen.
# Aufruf: python3 -I tools/tests/einst_texte_b5_test.py (vom Repo-Wurzelverzeichnis)
import sys, os, json
os.environ['RUE'] = 'v3'
sys.path.insert(0, 'tools/tests')
import ruecknahme_kette as K
import einst_texte_b5 as T
I = K.I; X = K.X; F = K.F; chk = I.chk
F['t_e'] = (K.AUS / 'einst_texte_b5_einspielen.sql').read_text(); F['t_p'] = (K.AUS / 'einst_texte_b5_probe.sql').read_text(); F['t_r'] = (K.AUS / 'einst_texte_b5_ruecknahme.sql').read_text()
chk('Dateien sind der Generatorstand', all((K.AUS / n).read_text() == t for n, t in (('einst_texte_b5_einspielen.sql', T.einspielen(False)), ('einst_texte_b5_probe.sql', T.einspielen(True)), ('einst_texte_b5_ruecknahme.sql', T.ruecknahme()))))
chk('Migration = Einspielen', (K.AUS.parent.parent.parent / 'supabase/migrations/20270114_einst_texte_b5.sql').read_text() == F['t_e'])
chk('Einspielen unter 20.000 Bytes', len(F['t_e'].encode()) < 20000)
def lauf(s, sql):
    s.q('savepoint t'); z = K.zust(s); o = s.q(sql, fail=False); fehler = 'ABBRUCH' in o or 'ERROR' in o
    if fehler: s.q('rollback to savepoint t')
    return o, fehler, z
def kz(s): return s.q("select md5(string_agg((to_jsonb(c) - 'revision' - 'geaendert_am')::text, '|' order by c.schluessel collate \"C\")) from schule.regel_katalog c where c.schluessel = any(array['wdh_erlass_direkt','wdh_erlass_sauber','cockpit_nachpruefung_je_lerntag'])")
def seite(s): return {r['schluessel']: r for r in I.api(s, 'schule_einstellungen_lesen', {})['regeln']}
def main():
    I.bauen(); s = X.Sess('npe'); X.neu(s)
    for d in ('erl_e', 'w2_e', 'a_e', 'b_e'):
        o = s.q(F[d], fail=False); chk('Aufbau ' + d, 'ABBRUCH' not in o and 'ERROR' not in o, o[-300:])
    s.q("update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_erlass_direkt'; update schule.regel set wert = '0'::jsonb where schluessel = 'wdh_erlass_sauber'")
    chk('Nachbau: drei Zeilen = Live-Fingerprint', kz(s) == T.FP_ALT, kz(s))
    z0 = K.zust(s); rev0 = s.q("select string_agg(revision::text, ',' order by schluessel) from schule.regel_katalog")
    o = I.fehl(s, F['t_p']); chk('Probe: bestanden, nichts geändert', 'PROBELAUF bestanden' in o and K.zust(s) == z0, o[-300:])
    # Abbrüche vor dem Einspielen
    for sql, n in (("update schule.regel_katalog set info = info || '{\"titel\": \"x\"}' where schluessel = 'wdh_erlass_sauber'", 'Zeile inzwischen geändert'),
                   ("delete from schule.regel_katalog where schluessel = 'cockpit_nachpruefung_je_lerntag'", 'Zeile fehlt'),
                   ("drop trigger regel_einst_revision on schule.regel; create trigger regel_einst_revision after insert or delete or update on schule.regel for each row when (false) execute function schule.einst_regel_geaendert()", 'Auslöser mit WHEN (false)'),
                   ("drop trigger regel_einst_revision on schule.regel; create trigger regel_einst_revision after insert or update on schule.regel for each row execute function schule.einst_regel_geaendert()", 'Auslöser ohne DELETE'),
                   ("create function schule.zz() returns trigger language plpgsql set search_path = '' as $f$ begin return new; end $f$; create trigger zz before update on schule.regel_katalog for each row execute function schule.zz()", 'fremder Auslöser auf regel_katalog'),
                   ("create or replace function schule.einst_lesen() returns jsonb language sql stable set search_path = '' as $f$ select '{}'::jsonb $f$", 'einst_lesen geändert')):
        s.q('savepoint a'); s.q(sql)
        for pk in (F['t_e'], F['t_p']):
            o, fehler, z = lauf(s, pk); chk(f'Abbruch ({n})', fehler and 'ABBRUCH' in o and 'nichts geändert' in o and K.zust(s) == z, o[-300:])
        s.q('rollback to savepoint a')
    # Abbrüche im Alt-Zustand: fremde Texte (auch gleich lang), geänderte Erklärung, fehlende Funktion/Auslöser
    SATZ_LEN = len(T.SATZ)
    for sql, n in (("update schule.regel_katalog set info = jsonb_set(info, '{wirkung_hinweis}', to_jsonb(info->>'wirkung_hinweis' || ' ' || repeat('x', %d))) where schluessel = 'wdh_erlass_direkt'" % SATZ_LEN, 'fremder gleich langer Anhang (Alt-Zustand)'),
                   ("update schule.regel_katalog set info = jsonb_set(info, '{erklaerung}', to_jsonb('Anders: ' || (info->>'erklaerung'))) where schluessel = 'cockpit_nachpruefung_je_lerntag'", 'abweichende Erklärung (Alt-Zustand)'),
                   ("drop function schule.einst_lesen()", 'Funktion einst_lesen fehlt'),
                   ("drop function schule.einst_regel_geaendert() cascade", 'Auslöserfunktion fehlt (Auslöser mit weg)'),
                   ("drop trigger regel_einst_revision on schule.regel", 'Auslöser regel_einst_revision fehlt')):
        s.q('savepoint a'); s.q(sql)
        for pk, pn in ((F['t_e'], 'Einspielen'), (F['t_p'], 'Probe'), (F['t_r'], 'Rücknahme')):
            if pn == 'Rücknahme' and 'fehlt' in n: continue   # Rücknahme braucht Funktionen/Auslöser nicht (ändert nur Katalogzeilen); im exakten Alt-Zustand: nichts zu tun
            o, fehler, z = lauf(s, pk); chk(f'Abbruch {pn} ({n})', fehler and 'ABBRUCH' in o and 'nichts geändert' in o and K.zust(s) == z, o[-300:])
        s.q('rollback to savepoint a')
    # Einspielen, Zweitlauf
    o = s.q(F['t_e'], fail=False); chk('Einspielen läuft', 'Texte gesetzt' in o, o[-300:])
    z1 = K.zust(s); chk('Revisionen unverändert', s.q("select string_agg(revision::text, ',' order by schluessel) from schule.regel_katalog") == rev0)
    o = s.q(F['t_e'], fail=False); chk('Zweitlauf: schon eingespielt, nichts geändert', 'schon eingespielt' in o and K.zust(s) == z1, o[-300:])
    chk('Neu-Zustand: exakter Neu-Fingerabdruck', kz(s) == T.FP_NEU, kz(s))
    # Abbrüche im Neu-Zustand (Zweitlauf und Rücknahme): spätere Änderungen, fremde gleich lange Anhänge, geänderte Erklärung
    for sql, n in (("update schule.regel_katalog set info = jsonb_set(info, '{wirkung_hinweis}', to_jsonb(left(info->>'wirkung_hinweis', length(info->>'wirkung_hinweis') - %d) || repeat('x', %d))) where schluessel = 'wdh_erlass_sauber'" % (len(T.SATZ), len(T.SATZ)), 'Satz durch fremden gleich langen Text ersetzt'),
                   ("update schule.regel_katalog set info = jsonb_set(info, '{erklaerung}', to_jsonb('Später geändert: ' || (info->>'erklaerung'))) where schluessel = 'cockpit_nachpruefung_je_lerntag'", 'Erklärung nachträglich geändert'),
                   ("update schule.regel_katalog set info = jsonb_set(jsonb_set(info, '{wirkung_hinweis}', to_jsonb(left(info->>'wirkung_hinweis', length(info->>'wirkung_hinweis') - %d) || repeat('y', %d))), '{titel}', to_jsonb('Fremd'::text)) where schluessel = 'wdh_erlass_direkt'" % (len(T.SATZ), len(T.SATZ)), 'zugleich fremder Anhang und Titel'),
                   ("update schule.regel_katalog set max = '99'::jsonb where schluessel = 'wdh_erlass_direkt'", 'Spalte max geändert'),
                   ("update schule.regel_katalog set info = jsonb_set(info, '{wirkung_hinweis}', to_jsonb(info->>'wirkung_hinweis' || ' Nachtrag.')) where schluessel = 'wdh_erlass_direkt'", 'Nachtrag hinter dem Satz')):
        s.q('savepoint a'); s.q(sql)
        for pk, pn in ((F['t_e'], 'Zweitlauf Einspielen'), (F['t_r'], 'Rücknahme')):
            o, fehler, z = lauf(s, pk); chk(f'Abbruch {pn} ({n})', fehler and 'ABBRUCH' in o and 'nichts geändert' in o and K.zust(s) == z, o[-300:])
        s.q('rollback to savepoint a')
    e = seite(s)
    chk('Seite: Erlass-Hinweise enden mit dem Zusatz', all(e[k]['wirkung_hinweis'].endswith(T.SATZ) and e[k]['wirkung_hinweis'].startswith('Gilt ab der nächsten bestandenen ersten Wiederholung') for k in T.ERL), [e[k]['wirkung_hinweis'][-120:] for k in T.ERL])
    j = e[T.JE]; chk('Seite: je_lerntag neu, gesperrt, Risiko niedrig', j['erklaerung'] == T.JE_NEU['erklaerung'] and not j['schreibbar'] and j['risiko'] == 'niedrig' and j['wirkung_hinweis'] == 'Keine Wirkung mehr.', j)
    chk('Seite: Erlass-Zeilen weiter einstellbar und Werte unverändert', all(e[k]['schreibbar'] for k in T.ERL) and s.q("select wert::text from schule.regel where schluessel = 'wdh_erlass_direkt'") == '1')
    r = I.setzen(s, [('wdh_erlass_direkt', 2, I.rev(s, 'wdh_erlass_direkt'))], 'et'); chk('Seite: Erlass-Wert ändern geht weiter', r['ok'], r)
    r = I.setzen(s, [('wdh_erlass_direkt', 1, I.rev(s, 'wdh_erlass_direkt'))], 'et2'); chk('Seite: Erlass-Wert zurück', r['ok'], r)
    # Wechselwirkung: ERLASS-/WDH2-Rücknahmen brechen mit dem Text-Paket ab (Texte zuerst zurücknehmen)
    for d, n in (('erl_r', 'ERLASS v2'), ('w2_r', 'WDH2')):
        o, fehler, z = lauf(s, F[d]); chk(f'Wechselwirkung: {n}-Rücknahme bricht ab, solange das Text-Paket drin ist (nichts geändert)', fehler and 'nichts geändert' in o and K.zust(s) == z, o[-300:])
    # Rücknahme, Zweitlauf
    o = s.q(F['t_r'], fail=False); chk('Rücknahme läuft', 'drei Zeilen wie live' in o and kz(s) == T.FP_ALT, o[-300:])
    o = s.q(F['t_r'], fail=False); chk('Rücknahme Zweitlauf: nichts zu tun', 'nichts zu tun' in o and kz(s) == T.FP_ALT, o[-300:])
    o = s.q(F['t_e'], fail=False); chk('wieder einspielen', 'Texte gesetzt' in o, o[-300:]); s.q(F['t_r'])
    # volle Kette mit dem Paket zuerst
    s.q(F['t_e'])
    for d, was in (('t_r', 'TEXTE'), ('b_r', 'B'), ('a_r', 'A'), ('w2_r', 'WDH2'), ('np_r', 'NP-RUNDE'), ('erl_r', 'ERLASS v2')):
        o = s.q(F[d], fail=False); chk(f'Kette mit Text-Paket zuerst: {was}', 'ABBRUCH' not in o and 'ERROR' not in o, o[-300:])
        if 'ERROR' in o: break
    chk('Kette zu Ende: 66 Katalogzeilen', K.fp(s)[5] == '66', K.fp(s))
    X.ende(s)
    print('ZAHL', I.ZAHL[0], 'FAIL', len(I.FAIL)); return not I.FAIL
if __name__ == '__main__': sys.exit(0 if main() else 1)
