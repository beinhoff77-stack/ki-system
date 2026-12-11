"""EINST-TEXTE-B5 – drei Katalogzeilen, nur Texte (Nacharbeit B5, 11.12.2026), Revision unverändert:
  wdh_erlass_direkt, wdh_erlass_sauber: Satz am Ende von wirkung_hinweis („Ist die erste fällige Wiederholung falsch oder mit Tipp gelöst, ist der Erlass für diese Etappe verbraucht.“)
  cockpit_nachpruefung_je_lerntag (gesperrt): erklaerung, stufe_grund, wirkung_hinweis, risiko_grund neu („wirkt nicht mehr, seit die Nachprüfung in der Wiederholungsrunde läuft“); risiko mittel -> niedrig.
Erzeugt  supabase/migrations/20270114_einst_texte_b5.sql = tools/tests/aus/einst_texte_b5_einspielen.sql, aus/einst_texte_b5_probe.sql (rollt alles zurück), aus/einst_texte_b5_ruecknahme.sql.
Zustand wird EXAKT geprüft (v3 nach Gegenprüfung 1712): Einspielen nur bei Fingerabdruck FP_ALT der drei Zeilen, Zweitlauf und Rücknahme nur bei Fingerabdruck FP_NEU; kein Normalisieren, kein Abschneiden von Zeichen.
Die Rücknahme setzt die gespeicherten Alt-Texte (ALT_H, JE_ALT) wörtlich ein und prüft danach FP_ALT. Andere Zeilen, schule.regel, Zeilenzahlen, Revisionen: vorher = nachher.
Reihenfolge der Rücknahmen: dieses Paket ZUERST (es ändert die Erlass-Zeilen, die EINST-ERLASS/-WDH2 in der Rücknahme am Fingerabdruck prüfen).
Aufruf: python3 -I tools/tests/einst_texte_b5.py [--pruefen]"""
import sys, hashlib
from pathlib import Path
WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'; MIGRATION = WURZEL / 'supabase/migrations/20270114_einst_texte_b5.sql'
KEYS = ['wdh_erlass_direkt', 'wdh_erlass_sauber', 'cockpit_nachpruefung_je_lerntag']; ERL = KEYS[:2]; JE = KEYS[2]
FP_ALT = '0d4f77467cbcae61d688c4d43f4f7955'   # live 11.12.2026: md5 der drei Zeilen (to_jsonb(c) - revision - geaendert_am, '|', nach Schlüssel)
FP_NEU = '1de06f6a1ea5b1be060ff9f13c79ab2c'   # Fingerabdruck der drei Zeilen im Zustand des Pakets (im Nachbau am echten Stand gemessen, vom Test gegengeprüft)
ALT_H = 'Gilt ab der nächsten bestandenen ersten Wiederholung einer Etappe – auch für Etappen, die schon gelandet sind, deren erste Wiederholung aber noch aussteht. Schon gebuchte Erlasse bleiben. Nur bei eigener Landung (nicht gesetzt, nicht wieder gelandet); je Landung entfallen insgesamt höchstens 2 Wiederholungen (nicht einstellbar).'   # live gelesen 12.12.2026, beide Erlass-Zeilen
SATZ = 'Ist die erste fällige Wiederholung falsch oder mit Tipp gelöst, ist der Erlass für diese Etappe verbraucht.'
JE_ALT = {'erklaerung': 'So viele Etappen werden an einem Lerntag höchstens nachgeprüft. Mehr: Nachprüfungen sind schneller durch, verdrängen aber neue Aufgaben; weniger: ruhiger für das Kind.',
          'stufe_grund': 'Erst nachdem Kriterien und Frist beim Anlegen einer Besprechung gespeichert werden; heute werden alte Besprechungen bei einer Änderung neu gewertet.',
          'wirkung_hinweis': 'Wirkt schon bei der nächsten Ausgabe, gerechnet gegen das heutige Budget.',
          'risiko_grund': 'mehr Nachprüfungskarten verdrängen am selben Tag neue Aufgaben'}
JE_NEU = {'erklaerung': 'Wirkt nicht mehr: Seit die Nachprüfung in der täglichen Wiederholungsrunde läuft, gibt es keine eigenen Nachprüfungskarten je Lerntag mehr. Wie viele Nachprüf-Fragen in die Runde kommen, stellst du unter „Nachprüfung in der Wiederholungsrunde: höchstens … Fragen je Tag“ ein.',
          'stufe_grund': 'Der Wert wirkt nicht mehr, seit die Nachprüfung in der täglichen Wiederholungsrunde läuft; er bleibt gesperrt und wird nicht mehr gelesen.',
          'wirkung_hinweis': 'Keine Wirkung mehr.',
          'risiko_grund': 'keine, der Wert wird nicht mehr gelesen'}
BIND = {'schule.einst_lesen()': '5f28b5757c2c35c5814626710917db4a', 'schule.einst_regel_geaendert()': '6a5f10cd9d5cdd43f068fea30ad622b9'}
TRG = 'CREATE TRIGGER regel_einst_revision AFTER INSERT OR DELETE OR UPDATE ON schule.regel FOR EACH ROW EXECUTE FUNCTION schule.einst_regel_geaendert()'
def sq(s): return "'" + str(s).replace("'", "''") + "'"
NEU_H = ALT_H + ' ' + SATZ
def md5(t): return hashlib.md5(t.encode('utf-8')).hexdigest()
KA = "array[" + ", ".join(sq(k) for k in KEYS) + "]"
def objekt(d): return 'jsonb_build_object(' + ', '.join(f'{sq(k)}, {sq(v)}' for k, v in d.items()) + ')'
Z_DIREKT = f"(select md5(string_agg((to_jsonb(c) - 'revision' - 'geaendert_am')::text, '|' order by c.schluessel collate \"C\")) from schule.regel_katalog c where c.schluessel = any({KA}))"
ANDERE = f"(select md5(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate \"C\")) from schule.regel_katalog c where c.schluessel <> all({KA}))"
REGEL = "(select md5(string_agg(to_jsonb(x)::text, '|' order by x.schluessel collate \"C\")) from schule.regel x)"
ABFRAGE = ('select ' + Z_DIREKT + ', ' + ANDERE + ', ' + REGEL + ", array(select c.revision from schule.regel_katalog c order by c.schluessel collate \"C\")::text, (select count(*) from schule.regel_katalog), (select count(*) from schule.regel_katalog where schreibbar)").replace("'", "''")
KOPF = f"""declare k constant text[] := {KA}; v_d text; v_a text; v_b text; v_rv text; v_n int; v_s int; v_z text; v_d1 text; v_a1 text; v_b1 text; v_rv1 text; v_n1 int; v_s1 int;
  v_alt constant text := '{FP_ALT}'; v_neu constant text := '{FP_NEU}'; v_q constant text := '{ABFRAGE}';"""
PRUEF = f"""  if to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null then raise exception '@@N@@ ABBRUCH – nichts geändert: EINST-S1 ist nicht eingespielt'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel for update;
  if (select count(*) from schule.regel_katalog c where c.schluessel = any(k)) is distinct from 3 then raise exception '@@N@@ ABBRUCH – nichts geändert: die drei Zeilen fehlen'; end if;
  execute v_q into v_d, v_a, v_b, v_rv, v_n, v_s;
  v_z := case when v_d is not distinct from v_alt then 'alt' when v_d is not distinct from v_neu then 'neu' else 'abweichend' end;
  if v_z = 'abweichend' then raise exception '@@N@@ ABBRUCH – nichts geändert: die drei Zeilen sind weder exakt wie live (Fingerabdruck alt) noch exakt wie vom Paket (Fingerabdruck neu)'; end if;"""
def einspielen(probe):
    bind = ', '.join(f"({sq(f)}, {sq(m)})" for f, m in BIND.items())
    return f"""-- EINST-TEXTE-B5 (11.12.2026): nur Texte in drei Katalogzeilen: Zusatz „{SATZ}“ in den Hinweisen von wdh_erlass_direkt/-sauber; cockpit_nachpruefung_je_lerntag (gesperrt) „wirkt nicht mehr“. Revision unverändert.
-- Erzeugt von tools/tests/einst_texte_b5.py. Probelauf = diese Datei mit v_probe = true (rollt alles zurück). Bindung: zwei Funktionen im geprüften Stand, Auslöser regel_einst_revision mit voller Definition,
-- kein Auslöser auf regel_katalog, die drei Zeilen exakt wie live ({FP_ALT}) oder schon wie vom Paket (Zweitlauf: nichts geändert). Relative Zählung. Rücknahme VOR EINST-ERLASS/-WDH2 (siehe inhalte/plan/ruecknahme-reihenfolge.md).
do $et$
{KOPF}
  v_probe boolean := {'true' if probe else 'false'};
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if exists (select 1 from (values {bind}) b(f, m) where (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) is distinct from b.m)
     or (select count(*) from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and not t.tgisinternal and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()') and pg_get_triggerdef(t.oid) = {sq(TRG)}) is distinct from 1
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then
    raise exception 'EINST-TEXTE-B5 ABBRUCH – nichts geändert: Funktionen oder Auslöser regel_einst_revision nicht im geprüften Stand'; end if;
{PRUEF.replace('@@N@@', 'EINST-TEXTE-B5')}
  if v_z = 'alt' then
    update schule.regel_katalog c set info = jsonb_set(c.info, '{{wirkung_hinweis}}', to_jsonb({sq(NEU_H)}::text)) where c.schluessel = any({KA}) and c.schluessel <> {sq(JE)};
    update schule.regel_katalog c set risiko = 'niedrig', info = c.info || {objekt(JE_NEU)} where c.schluessel = {sq(JE)};
  end if;
  execute v_q into v_d1, v_a1, v_b1, v_rv1, v_n1, v_s1;
  if v_d1 is distinct from v_neu or v_a1 is distinct from v_a or v_b1 is distinct from v_b or v_rv1 is distinct from v_rv or v_n1 is distinct from v_n or v_s1 is distinct from v_s then
    raise exception 'EINST-TEXTE-B5 ABBRUCH – nichts geändert: Selbstprüfung (drei Zeilen exakt wie vom Paket, andere Zeilen, schule.regel, Revisionen, Zeilenzahl, schreibbar) nicht bestanden'; end if;
  if (select count(*) from jsonb_array_elements(schule.einst_lesen()->'regeln') e where (e->>'schluessel' = any(k) and e->>'schluessel' <> {sq(JE)} and e->>'wirkung_hinweis' is not distinct from {sq(NEU_H)})
        or (e->>'schluessel' = {sq(JE)} and e->>'wirkung_hinweis' is not distinct from {sq(JE_NEU['wirkung_hinweis'])} and e->>'risiko' is not distinct from 'niedrig')) <> 3 then
    raise exception 'EINST-TEXTE-B5 ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt die Texte nicht wie erwartet'; end if;
  if v_probe then raise exception 'EINST-TEXTE-B5 PROBELAUF bestanden – ALLES zurückgerollt (% )', v_z; end if;
  raise notice 'EINST-TEXTE-B5: %; drei Zeilen, nur Texte (Revision unverändert)', case v_z when 'alt' then 'Texte gesetzt' else 'schon eingespielt, nichts geändert' end;
end $et$;
"""
def ruecknahme():
    erl = ', '.join(f"({sq(k)})" for k in ERL)
    return f"""-- EINST-TEXTE-B5 RÜCKNAHME – die drei Katalogzeilen wieder wie live am 11.12.2026 (Texte; je_lerntag: risiko mittel). Revision unverändert. Zustand „wie live“: nichts zu tun. Abbruch „nichts geändert“: weder wie live noch wie vom Paket.
-- Reihenfolge: ZUERST zurücknehmen (vor EINST-NP B/A, EINST-WDH2, NP-RUNDE, EINST-ERLASS), weil EINST-ERLASS/-WDH2 die Erlass-Zeilen am Fingerabdruck prüfen. Erzeugt von tools/tests/einst_texte_b5.py. Eine do-Anweisung; lock_timeout 3 s.
do $etr$
{KOPF}
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
{PRUEF.replace('@@N@@', 'EINST-TEXTE-B5 RÜCKNAHME')}
  if v_z = 'alt' then raise notice 'EINST-TEXTE-B5 RÜCKNAHME: nichts zu tun (Zeilen exakt wie live)'; return; end if;
  if v_z is distinct from 'neu' then raise exception 'EINST-TEXTE-B5 RÜCKNAHME ABBRUCH – nichts geändert: Ist-Zustand ist nicht exakt der Neu-Zustand des Pakets'; end if;
  update schule.regel_katalog c set info = jsonb_set(c.info, '{{wirkung_hinweis}}', to_jsonb({sq(ALT_H)}::text)) where c.schluessel = any({KA}) and c.schluessel <> {sq(JE)};
  update schule.regel_katalog c set risiko = 'mittel', info = c.info || {objekt(JE_ALT)} where c.schluessel = {sq(JE)};
  execute v_q into v_d1, v_a1, v_b1, v_rv1, v_n1, v_s1;
  if v_d1 is distinct from v_alt or v_a1 is distinct from v_a or v_b1 is distinct from v_b or v_rv1 is distinct from v_rv or v_n1 is distinct from v_n or v_s1 is distinct from v_s then
    raise exception 'EINST-TEXTE-B5 RÜCKNAHME ABBRUCH – nichts geändert: Selbstprüfung (Zeilen exakt wie live, andere Zeilen, schule.regel, Revisionen, Zeilenzahl, schreibbar) nicht bestanden'; end if;
  raise notice 'EINST-TEXTE-B5 RÜCKNAHME: drei Zeilen wie live (Revision unverändert)';
end $etr$;
"""
def dateien():
    e = einspielen(False)
    return {MIGRATION: e, AUS / 'einst_texte_b5_einspielen.sql': e, AUS / 'einst_texte_b5_probe.sql': einspielen(True), AUS / 'einst_texte_b5_ruecknahme.sql': ruecknahme()}
def main():
    falsch = 0
    for p, t in dateien().items():
        if '--pruefen' in sys.argv:
            if not p.exists() or p.read_text(encoding='utf-8') != t: print('nicht auf dem Stand', p, file=sys.stderr); falsch += 1
        else: p.write_text(t, encoding='utf-8'); print(p.relative_to(WURZEL), len(t.encode()), md5(t))
    return 1 if falsch else 0
if __name__ == '__main__': sys.exit(main())
