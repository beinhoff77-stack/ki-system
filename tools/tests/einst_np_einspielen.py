"""EINST-NP – die Werte der Nachprüfung auf der Einstellungsseite (reines Katalogpaket, nach dem Muster von EINST-ERLASS/-WDH2).

Teil B von EINST-NP Fassung 2; verlangt Teil A (einst_np_werte.py) und damit NP-RUNDE (20270111). Ändert NUR schule.regel_katalog: 3 Zeilen (cockpit_nachpruefung_anzahl / _richtig / _lerntage: jetzt schreibbar, Stufe 1, engere Bereiche, neue Texte,
Revision + 1) und 1 neue Zeile (cockpit_np_runde_max, Regel steht schon durch NP-RUNDE in schule.regel). cockpit_nachpruefung_je_lerntag bleibt gesperrt (wirkt nur im alten Mischkarten-Weg,
der mit NP-RUNDE aus ist). Keine Funktion, kein Trigger, keine Regel wird geändert.
Erzeugt  supabase/migrations/20270112_einst_np.sql = tools/tests/aus/einst_np_einspielen.sql | einst_np_probe.sql (= Einspielen mit v_probe = true) | einst_np_ruecknahme.sql
Aufruf: python3 -I tools/tests/einst_np_einspielen.py  (Teil A: einst_np_werte.py)
"""
import copy
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import einst_np_werte as A  # noqa: E402  (nur der Funktions-md5 von Teil A)
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20270113_einst_np.sql'
VORLAGE = (WURZEL / 'tools/tests/einst_np_vorlage.sql').read_text(encoding='utf-8')
KA, KR, KL, MX = 'cockpit_nachpruefung_anzahl', 'cockpit_nachpruefung_richtig', 'cockpit_nachpruefung_lerntage', 'cockpit_np_runde_max'
FP_ALT_LIVE = '1e01adbbe7afd620fae3b36edc44182d'   # md5 der drei Zeilen live 9.12.2026 (ohne revision, geaendert_am; nach Schlüssel, '|')

_ST = 'Erst nachdem Kriterien und Frist beim Anlegen einer Besprechung gespeichert werden; heute werden alte Besprechungen bei einer Änderung neu gewertet.'
_BED = [{'op': '<=', 'art': 'hart', 'text': 'Die geforderte Zahl richtiger Antworten darf nicht größer sein als die Zahl der Aufgaben.', 'links': KR, 'rechts': KA,
         'bedingung': KR + ' <= ' + KA, 'links_tage': 0, 'rechts_tage': 0}]
_BED_R = [dict(_BED[0], text='Nicht mehr richtige verlangen, als es Aufgaben gibt (der Server kappt sonst auf die Aufgabenzahl).')]


def _zeile(k, gruppe, typ_info, mn, mx, std, risiko, wirk, bed, block, info):
    return {'schluessel': k, 'gruppe': gruppe, 'untergruppe': None, 'einstellbar': 'ja', 'stufe': 3, 'block': block, 'typ': 'zahl', 'json_typ': None, 'min': mn, 'max': mx, 'schritt': 1,
            'standard': std, 'aus_wert': None, 'hat_aus': False, 'risiko': risiko, 'wirkung_ab': wirk, 'bedingungen': bed, 'info': info, 'schreibbar': False}


ALT = {
    KA: _zeile(KA, 'besprechen', 0, 1, 5, 3, 'mittel', 'sofort', _BED, 'nachpruefung', {
        'titel': 'Nachprüfung: so viele Aufgaben insgesamt', 'einheit': 'Aufgaben', 'stufe_grund': _ST, 'heutiger_wert': 3, 'bereich_geschaetzt': False,
        'erklaerung': 'Nach „Besprochen“ prüft die App mit so vielen Aufgaben nach (höchstens eine je Lerntag), ob die Etappe sitzt. Mehr: gründlicher, aber länger offen; weniger: schnelleres Urteil.',
        'risiko_grund': 'kann laufende Nachprüfungen von „offen“ zu „bestanden“ oder „nicht bestanden“ drehen',
        'wirkung_hinweis': 'Das Ergebnis einer Nachprüfung wird beim Abruf gerechnet; laufende Nachprüfungen können dadurch kippen.'}),
    KR: _zeile(KR, 'besprechen', 0, 1, 5, 2, 'mittel', 'sofort', _BED_R, 'nachpruefung', {
        'titel': 'Nachprüfung bestanden bei … richtigen Antworten', 'einheit': 'richtige', 'stufe_grund': _ST, 'heutiger_wert': 2, 'bereich_geschaetzt': False,
        'erklaerung': 'So viele richtige Antworten braucht die Nachprüfung zum Bestehen. Höher: strenger; niedriger: schneller bestanden. Ist es nicht mehr erreichbar, kommt die Etappe wieder nach oben.',
        'risiko_grund': 'entscheidet, wann eine besprochene Etappe als erledigt gilt oder wiederkommt',
        'wirkung_hinweis': 'Das Ergebnis wird beim Abruf gerechnet; laufende Nachprüfungen können kippen.'}),
    KL: _zeile(KL, 'besprechen', 0, 3, 60, 10, 'niedrig', 'sofort', [], None, {
        'titel': 'Frist der Nachprüfung in Lerntagen', 'einheit': 'Lerntage', 'stufe_grund': _ST, 'heutiger_wert': 10, 'bereich_geschaetzt': False, 'wirkung_hinweis': '',
        'erklaerung': 'Nach so vielen Lerntagen ab dem Besprechungstag gilt die Nachprüfung als „überfällig“, aber erst bei MEHR als dieser Frist (sie bleibt trotzdem offen). Länger: mehr Zeit; kürzer: früher ein Hinweis an den Lehrer.',
        'risiko_grund': 'ändert nur die Kennzeichnung „überfällig“'}),
}

N = {k: copy.deepcopy(v) for k, v in ALT.items()}
for z in N.values():
    z['stufe'], z['schreibbar'] = 1, True
    z['info'].pop('stufe_grund')
N[KA].update(min=1, max=3, standard=3)
N[KR].update(min=1, max=3, standard=2)
N[KL].update(min=7, max=30, standard=7)
N[KA]['info'].update(
    erklaerung='Nach „Besprochen“ prüft die App mit so vielen Aufgaben nach, ob die Etappe sitzt. Die Fragen kommen als Teil der täglichen Wiederholungsrunde, höchstens eine je Lerntag, die dritte frühestens am 5. bis 7. Lerntag '
               'nach dem Besprechungstag. Mehr: gründlicher, aber länger offen; weniger: schnelleres Urteil.',
    anmerkung='Bereich 1 bis 3, nie kleiner als „bestanden bei … richtigen Antworten“. Mehr als 3 gibt es nicht: Die Fragen kämen im Abstand von einem Lerntag, eine vierte läge hinter der kürzesten Frist (7 Lerntage).',
    wirkung_hinweis='Gilt für Besprechungen ab jetzt (beim Besprechen festgehalten); laufende Nachprüfungen behalten ihre Werte.',
    repo_standard=3)
N[KR]['info'].update(
    erklaerung='So viele richtige Antworten braucht die Nachprüfung zum Bestehen (von den Aufgaben insgesamt). Höher: strenger; niedriger: schneller bestanden. Ist es nicht mehr erreichbar, kommt die Etappe wieder nach oben.',
    anmerkung='Bereich 1 bis 3, nie größer als „Aufgaben insgesamt“ (beide zusammen in einem Schritt ändern, wenn nötig).',
    wirkung_hinweis='Gilt für Besprechungen ab jetzt (beim Besprechen festgehalten); laufende Nachprüfungen behalten ihre Werte.',
    repo_standard=2)
N[KL]['info'].update(
    erklaerung='Nach so vielen gezählten Mathe-Lerntagen (nach dem Besprechungstag) gilt die Nachprüfung als „überfällig“ – aber erst bei MEHR als dieser Frist; sie bleibt trotzdem offen und bekommt weiter Fragen. '
               'Länger: mehr Zeit; kürzer: früher ein Hinweis an den Lehrer.',
    heutiger_wert=7, repo_standard=7,
    anmerkung='Bereich 7 bis 30. Unter 7 gibt es nicht: Die dritte Frage kommt frühestens am 7. Lerntag, die Nachprüfung wäre schon überfällig, bevor sie fertig sein kann. Im Programmtext steht 10 nur als Ersatzwert, falls die Regel fehlt.',
    wirkung_hinweis='Gilt für Besprechungen ab jetzt (beim Besprechen festgehalten); laufende Nachprüfungen behalten ihre Frist.')
NEU_MX = _zeile(MX, 'besprechen', 0, 3, 6, 4, 'mittel', 'nächster Lerntag', [], None, {
    'titel': 'Nachprüfung in der Wiederholungsrunde: höchstens … Fragen je Tag', 'einheit': 'Fragen', 'heutiger_wert': 4, 'repo_standard': 4, 'bereich_geschaetzt': False,
    'erklaerung': 'So viele Nachprüf-Fragen (aus besprochenen Etappen, je Etappe höchstens eine) kommen höchstens in die tägliche Wiederholungsrunde eines Kindes. Mehr: Nachprüfungen sind schneller durch, die Runde wird länger; '
                  'weniger: ruhiger, aber bei vielen besprochenen Etappen werden Nachprüfungen eher überfällig.',
    'risiko_grund': 'mehr Fragen verlängern die tägliche Runde; zu wenige lassen Nachprüfungen überfällig werden',
    'anmerkung': 'Bereich 3 bis 6. Mit 2 (und erst recht 0 oder 1) bekommen bei vier gleichzeitig besprochenen Etappen nicht alle rechtzeitig ihre Fragen und gelten als überfällig; ausschalten geht nur mit der Rücknahme von NP-RUNDE. Bei noch mehr gleichzeitig besprochenen Etappen kann das auch bei höheren Werten passieren.',
    'wirkung_hinweis': 'Gilt sofort für Runden, die ab dem nächsten Lerntag neu angelegt werden (kein Bewertungsmaßstab, nur wie viele Fragen kommen); die heutige Runde, schon eingetragene Fragen und laufende Nachprüfungen bleiben, wie sie sind.'})
NEU_MX.update(stufe=1, schreibbar=True)


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def pgj(v):
    if isinstance(v, dict):
        return '{' + ', '.join(json.dumps(k, ensure_ascii=False) + ': ' + pgj(v[k]) for k in sorted(v, key=lambda s: (len(s.encode()), s.encode()))) + '}'
    if isinstance(v, list):
        return '[' + ', '.join(pgj(x) for x in v) + ']'
    return json.dumps(v, ensure_ascii=False)


def fp(d):
    return md5('|'.join(pgj(d[k]) for k in sorted(d)))


FP_ALT, FP_NEU, FP_MAX = fp(ALT), fp(N), md5(pgj(NEU_MX))
assert FP_ALT == FP_ALT_LIVE, 'ALT-Zeilen = live'


def sq(s):
    return "'" + str(s).replace("'", "''") + "'"


def jl(v):
    return sq(json.dumps(v, ensure_ascii=False)) + '::jsonb'


def upd(d, ersterwert=True):
    zs = []
    for i, k in enumerate(sorted(d)):
        r = d[k]
        zs.append('(' + ', '.join([sq(k), jl(r['min']), jl(r['max']), jl(r['standard']), jl(r['info'])]) + ')')
    return ',\n'.join(zs)


def ins_zeile(r):
    return ('(' + ', '.join([sq(r['schluessel']), sq(r['gruppe']), 'null', sq(r['einstellbar']), '1::smallint', 'null', sq(r['typ']), 'null', jl(r['min']), jl(r['max']), jl(r['schritt']), jl(r['standard']), 'null',
                            'false', sq(r['risiko']), sq(r['wirkung_ab']), "'[]'::jsonb", jl(r['info']), 'true']) + ')')


# Trigger von Teil A: die VOLLE Definition wird verglichen (deckt WHEN, UPDATE OF <Spalte>, Argumente, Zeitpunkt, Ereignisse, je Zeile, Funktion ab; ein Einzelvergleich von tgtype ließe WHEN (false) und UPDATE OF durch)
TRIGGER_DEF = 'CREATE TRIGGER np_werte_festhalten BEFORE INSERT OR UPDATE ON schule.cockpit_besprechung_etappe FOR EACH ROW EXECUTE FUNCTION schule.np_werte_festhalten()'
TRIGGER_B = ("exists (select 1 from pg_trigger t where t.tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and t.tgname = 'np_werte_festhalten' and t.tgenabled = 'O' and not t.tgisinternal "
             "and t.tgfoid = to_regprocedure('schule.np_werte_festhalten()') and pg_get_triggerdef(t.oid) = '" + TRIGGER_DEF + "')")
Q = re.search(r"v_q constant text := '(.*?)';\n", VORLAGE, re.S).group(1)


def paket(probe):
    t = VORLAGE.replace('@@FP_ALT@@', FP_ALT).replace('@@FP_NEU@@', FP_NEU).replace('@@FP_MAX@@', FP_MAX).replace('@@FN_A@@', A.NEU_MD5).replace('@@TRG_A@@', A.TRG_MD5).replace('@@TRIGGER_A@@', TRIGGER_B).replace('@@UPD@@', upd(N)).replace('@@INS@@', ins_zeile(NEU_MX))
    t = t.replace('v_probe boolean := false;', 'v_probe boolean := %s;' % ('true' if probe else 'false'))
    assert '@@' not in t
    return t


def ruecknahme():
    return f"""-- EINST-NP RÜCKNAHME – die drei Katalogzeilen wieder wie live (Stufe 3, nicht schreibbar, alte Bereiche und Texte), die Zeile {MX} GELÖSCHT (nicht abgeschaltet: eine übrig bleibende Zeile würde die
-- starre Zeilenzählung von EINST-ERLASS/-WDH2 blockieren). schule.regel wird nicht angefasst (Werte bleiben, {MX} gehört NP-RUNDE). Revisionen bleiben um 1 erhöht (zählen nur aufwärts).
-- Alle Werte liegen auch im alten, weiteren Bereich. Zustand „wie live“: nichts zu tun. Weicht ein Zustand ab: Abbruch, nichts geändert. Eine do-Anweisung; lock_timeout 3 s.
do $enr$
declare k constant text[] := array['{KA}', '{KL}', '{KR}']; mx constant text := '{MX}'; v_f3 text; v_fm text; v_o text; v_x text; v_nk int; v_ns int; v_o1 text; v_x1 text; v_nk1 int; v_ns1 int; v_rev int[];
  v_q constant text := '{Q}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel_katalog') is null then raise exception 'EINST-NP RÜCKNAHME ABBRUCH – nichts geändert: EINST-S1 fehlt'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel x where x.schluessel = any(k || mx) order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel = any(k || mx) order by c.schluessel for update;
  execute v_q into v_f3, v_fm, v_o, v_x, v_nk, v_ns;
  if v_f3 = '{FP_ALT}' and v_fm = '-' then raise notice 'EINST-NP RÜCKNAHME: nichts zu tun (Zeilen wie live)'; return; end if;
  if v_f3 is distinct from '{FP_NEU}' or v_fm is distinct from '{FP_MAX}' then
    raise exception 'EINST-NP RÜCKNAHME ABBRUCH – nichts geändert: die Katalogzeilen sind weder wie eingespielt noch wie live (Zeilen %, {MX} %)', left(v_f3, 8), left(v_fm, 8); end if;
  v_rev := array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C");
  update schule.regel_katalog c set einstellbar = 'ja', stufe = 3, min = v.mi, max = v.ma, standard = v.sd, schreibbar = false, info = v.info from (values
{upd(ALT)}) v(k, mi, ma, sd, info) where c.schluessel = v.k;
  delete from schule.regel_katalog c where c.schluessel = mx;
  execute v_q into v_f3, v_fm, v_o1, v_x1, v_nk1, v_ns1;
  if v_f3 is distinct from '{FP_ALT}' or v_fm is distinct from '-' or v_o1 is distinct from v_o or v_x1 is distinct from v_x or v_nk1 <> v_nk - 1 or v_ns1 <> v_ns - 4
     or array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C") is distinct from v_rev then
    raise exception 'EINST-NP RÜCKNAHME ABBRUCH – nichts geändert: Selbstprüfung (Zeilen wie live, andere Zeilen, schule.regel, Revisionen, Zahlen) nicht bestanden'; end if;
  raise notice 'EINST-NP RÜCKNAHME: Katalogzeilen wie live, {MX} gelöscht; Katalog %, schreibbar %', v_nk1, v_ns1;
end $enr$;
"""


def main():
    ein, pro, rue = paket(False), paket(True), ruecknahme()
    for pfad, t in ((MIGRATION, ein), (AUS / 'einst_np_einspielen.sql', ein), (AUS / 'einst_np_probe.sql', pro), (AUS / 'einst_np_ruecknahme.sql', rue)):
        pfad.write_text(t, encoding='utf-8')
        print(pfad.name, len(t.encode()), md5(t))
    print('FP alt/neu/max', FP_ALT, FP_NEU, FP_MAX)


if __name__ == '__main__':
    main()
