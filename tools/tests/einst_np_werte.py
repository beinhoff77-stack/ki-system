"""EINST-NP Fassung 2, Teil A – „Werte festhalten“: Anzahl, nötige Richtige und Frist einer Nachprüfung werden beim Anlegen der Besprechung (Setzen von besprochen_am) je Etappenzeile festgehalten
und gelten für diese Nachprüfung bis zu ihrem Ende. Klasse 3 (Tabellenspalten, Trigger, Funktion), verlangt NP-RUNDE (20270111, unverändert).

Was das Paket tut (und nur das):
  1. schule.cockpit_besprechung_etappe: drei neue Spalten np_anzahl, np_richtig, np_lerntage (smallint, leer erlaubt).
  2. Trigger np_werte_festhalten (BEFORE INSERT OR UPDATE): wird besprochen_am neu gesetzt oder ändert es sich, schreibt er die heute geltenden Regelwerte (wd_regel) in die drei Spalten.
  3. Altfälle: alle schon besprochenen Zeilen ohne Werte bekommen beim Einspielen die heute geltenden Werte fest eingetragen.
  4. schule.cockpit_nachpruefung (die NP-RUNDE-Hülle, md5 d4d8d985…) wird durch EINE Funktion ersetzt: Text von cockpit_nachpruefung_np0 (live, md5 9bc59733…) mit den Änderungen:
     Anzahl/Richtige/Frist aus der Etappenzeile (ersatzweise die Regel, wenn die Zeile leer ist), Lerntage-Zählung wie die Hülle. np0 selbst und alle anderen Funktionen bleiben unverändert.
Rücknahme: Hülle wieder wie vor dem Paket (md5 d4d8d985…), Trigger und Triggerfunktion weg, die festgehaltenen Werte werden GELEERT (die drei leeren Spalten bleiben, nichts liest sie; Nachprüfungen gelten wieder
nach den Regelwerten; beim erneuten Einspielen werden sie wie bei Altfällen mit den dann geltenden Werten gefüllt). Bricht ab, solange Teil B (Katalogzeile cockpit_np_runde_max) eingespielt ist.
Erzeugt  supabase/migrations/20270112_einst_np_werte.sql = tools/tests/aus/einst_np_werte_einspielen.sql | _probe.sql (= Einspielen mit v_probe = true) | _ruecknahme.sql
Aufruf: python3 -I tools/tests/einst_np_werte.py
"""
import hashlib
import re
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20270112_einst_np_werte.sql'
SIG = 'schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])'
SIG0 = 'schule.cockpit_nachpruefung_np0(bigint, bigint, text, timestamp with time zone, smallint, bigint[])'
KOPF = 'schule.cockpit_nachpruefung(p_l bigint, p_e bigint, p_lz text, p_seit timestamptz, p_stufe smallint, p_ohne bigint[]) returns jsonb language plpgsql stable set search_path = \'\' set jit = off'
NP0_MD5 = '9bc59733d448a4bb0cc3428e1b1d7e43'      # live 9.12.2026 (= cockpit_nachpruefung_np0 nach NP-RUNDE)
HUELLE_MD5 = 'd4d8d985103b850c9d64efe22a39db78'   # NP-RUNDE-Hülle um cockpit_nachpruefung


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


_np0 = (WURZEL / 'tools/tests/np_runde_live/cockpit_nachpruefung.sql').read_text(encoding='utf-8')
NP0 = _np0[_np0.index('AS $function$') + len('AS $function$'):_np0.rindex('$function$')]
assert md5(NP0) == NP0_MD5, 'np0 = live'
_vor = (WURZEL / 'tools/tests/np_runde_vorlage.sql').read_text(encoding='utf-8')
HUELLE = re.search(r'\$w4\$(.*?)\$w4\$', _vor, re.S).group(1)
assert md5(HUELLE) == HUELLE_MD5, 'Hülle = NP-RUNDE'


def ersetze(t, a, b):
    assert t.count(a) == 1, a
    return t.replace(a, b)


NEU = NP0
NEU = ersetze(NEU, "declare v_soll int := schule.wd_regel('cockpit_nachpruefung_anzahl', 3); v_frist int := schule.wd_regel('cockpit_nachpruefung_lerntage', 10);\n",
              "-- EINST-NP: Anzahl, nötige Richtige und Frist stehen je Etappenzeile (beim Besprechen festgehalten); ist die Zeile leer, gilt die Regel. Lerntage-Zählung wie die NP-RUNDE-Hülle.\n"
              "declare v_soll int; v_frist int; v_rl int; v_ab date := schule.np_runde_ab();\n")
NEU = ersetze(NEU, "  v_noetig := least(greatest(schule.wd_regel('cockpit_nachpruefung_richtig', 2), 1), v_soll);\n",
              "  select coalesce(e.np_anzahl, schule.wd_regel('cockpit_nachpruefung_anzahl', 3)), coalesce(e.np_richtig, schule.wd_regel('cockpit_nachpruefung_richtig', 2)),\n"
              "         coalesce(e.np_lerntage, schule.wd_regel('cockpit_nachpruefung_lerntage', 10)) into v_soll, v_rl, v_frist\n"
              "    from (select 1) o left join lateral (select b.np_anzahl, b.np_richtig, b.np_lerntage from schule.cockpit_besprechung_etappe b where b.lernender_id = p_l and b.einheit_id = p_e\n"
              "      and b.lernziel = p_lz and b.besprochen_am = p_seit order by (b.entfernt_am is null) desc, b.id desc limit 1) e on true;\n"
              "  v_noetig := least(greatest(v_rl, 1), v_soll);\n")
NEU = ersetze(NEU, "     and d.datum >= schule.lern_datum(p_l, p_seit) and d.datum <= v_heute;\n",
              "     and (case when v_ab is null then d.datum >= schule.lern_datum(p_l, p_seit) else d.datum > greatest(schule.lern_datum(p_l, p_seit), v_ab) end) and d.datum <= v_heute;\n")
NEU_MD5 = md5(NEU)
TRG = """
begin
  if new.besprochen_am is not null and (tg_op = 'INSERT' or old.besprochen_am is distinct from new.besprochen_am or new.np_anzahl is null or new.np_richtig is null or new.np_lerntage is null) then
    new.np_anzahl := schule.wd_regel('cockpit_nachpruefung_anzahl', 3); new.np_richtig := schule.wd_regel('cockpit_nachpruefung_richtig', 2); new.np_lerntage := schule.wd_regel('cockpit_nachpruefung_lerntage', 10);
  end if;   -- EINST-NP: Werte der Nachprüfung beim Besprechen festhalten
  return new;
end
"""
TRG_MD5 = md5(TRG)
assert '$fn$' not in NEU + HUELLE + TRG
TRIGGER_OK = ("exists (select 1 from pg_trigger t where t.tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and t.tgname = 'np_werte_festhalten' and t.tgenabled = 'O' and not t.tgisinternal "
              "and t.tgfoid = to_regprocedure('schule.np_werte_festhalten()') and t.tgtype = 23)")   # 23 = ROW | BEFORE | INSERT | UPDATE
STAND = ("(select coalesce(jsonb_agg(jsonb_build_array(l.id, s.einheit_id, s.lernziel, s.np) order by l.id, s.einheit_id, s.lernziel), '[]') from schule.lernender l "
         "cross join lateral schule.cockpit_besprochen_stand(l.id) s)")


def paket(probe):
    return f"""-- EINST-NP Teil A (9.12.2026): Anzahl, nötige Richtige und Frist der Nachprüfung werden beim Besprechen je Etappenzeile festgehalten und gelten für diese Nachprüfung bis zum Ende. Probelauf = v_probe true.
-- Erzeugt von tools/tests/einst_np_werte.py. Ändert: 3 Spalten an schule.cockpit_besprechung_etappe, Trigger np_werte_festhalten (+ Funktion), schule.cockpit_nachpruefung (NP-RUNDE-Hülle md5 {HUELLE_MD5} -> {NEU_MD5};
-- Text von cockpit_nachpruefung_np0 {NP0_MD5} mit 3 Änderungen). Verlangt NP-RUNDE. Altfälle bekommen die heute geltenden Werte. Selbstprüfung: Nachprüfungs-Stand aller Etappen vorher = nachher.
do $enw$
declare v_probe boolean := {'true' if probe else 'false'}; fehler text[] := '{{}}'; r record; v_z text; v_vor jsonb; v_nach jsonb; v_n int; v_m int; v_msg text; v_t boolean; v_c int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.cockpit_besprechung_etappe') is null or to_regprocedure('schule.np_runde_ab()') is null or to_regprocedure('{SIG0}') is null then
    raise exception 'EINST-NP A ABBRUCH – nichts geändert: NP-RUNDE (20270111) ist nicht eingespielt'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values ('{SIG0}', '{NP0_MD5}'), ('schule.wd_regel(text, integer)', 'b2e045da0269f7c06d0c89e96fea1dcf')) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  v_z := (select case md5(p.prosrc) when '{HUELLE_MD5}' then 'alt' when '{NEU_MD5}' then 'neu' else 'fremd' end from pg_proc p where p.oid = to_regprocedure('{SIG}'));
  v_t := {TRIGGER_OK};
  if v_z is distinct from 'alt' and v_z is distinct from 'neu' then fehler := fehler || text 'cockpit_nachpruefung weder im NP-RUNDE-Stand noch im Stand dieses Pakets'; end if;
  if v_z = 'alt' and (v_t or to_regprocedure('schule.np_werte_festhalten()') is not null) then fehler := fehler || text 'Trigger/Funktion np_werte_festhalten vorhanden, obwohl cockpit_nachpruefung im NP-RUNDE-Stand ist'; end if;
  if v_z = 'neu' and (not v_t or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.np_werte_festhalten()')) is distinct from '{TRG_MD5}') then fehler := fehler || text 'Trigger np_werte_festhalten nicht wie vom Paket'; end if;
  if (select count(*) from pg_trigger t where t.tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and not t.tgisinternal) <> (case when v_z = 'neu' then 1 else 0 end) then fehler := fehler || text 'andere Trigger an cockpit_besprechung_etappe'; end if;
  for r in select c.column_name, c.data_type, c.is_nullable from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'cockpit_besprechung_etappe' and c.column_name in ('np_anzahl', 'np_richtig', 'np_lerntage') loop
    if r.data_type <> 'smallint' or r.is_nullable <> 'YES' then fehler := fehler || format('Spalte %s ist nicht smallint/leer erlaubt', r.column_name); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'EINST-NP A ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  lock table schule.cockpit_besprechung_etappe in share row exclusive mode;
  v_vor := {STAND};
  v_n := (select count(*) from schule.cockpit_besprechung_etappe);
  if v_z = 'alt' then
    alter table schule.cockpit_besprechung_etappe add column if not exists np_anzahl smallint, add column if not exists np_richtig smallint, add column if not exists np_lerntage smallint;
    execute $fn$create or replace function schule.np_werte_festhalten() returns trigger language plpgsql set search_path = ''
as $function${TRG}$function$$fn$;
    revoke all on function schule.np_werte_festhalten() from public, anon, authenticated, service_role;
    create trigger np_werte_festhalten before insert or update on schule.cockpit_besprechung_etappe for each row execute function schule.np_werte_festhalten();
    execute $fn$create or replace function {KOPF}
as $function${NEU}$function$$fn$;
    v_msg := 'Spalten, Trigger und Funktion angelegt';
  else v_msg := 'schon eingespielt'; end if;
  -- Altfälle (und leere Reste nach einer Rücknahme): heute geltende Werte fest eintragen
  update schule.cockpit_besprechung_etappe b set np_anzahl = coalesce(b.np_anzahl, schule.wd_regel('cockpit_nachpruefung_anzahl', 3)), np_richtig = coalesce(b.np_richtig, schule.wd_regel('cockpit_nachpruefung_richtig', 2)),
         np_lerntage = coalesce(b.np_lerntage, schule.wd_regel('cockpit_nachpruefung_lerntage', 10))
   where b.besprochen_am is not null and (b.np_anzahl is null or b.np_richtig is null or b.np_lerntage is null);
  get diagnostics v_c = row_count;
  v_msg := v_msg || format('; %s Zeilen mit Werten gefüllt', v_c);
  -- Selbstprüfung
  v_nach := {STAND};
  if v_vor is distinct from v_nach then raise exception 'EINST-NP A ABBRUCH – nichts geändert: Selbstprüfung: Nachprüfungs-Stand (Ergebnis, Zähler, Frist, Antworten) hat sich geändert'; end if;
  if exists (select 1 from schule.cockpit_besprechung_etappe b where b.besprochen_am is not null and (b.np_anzahl is null or b.np_richtig is null or b.np_lerntage is null))
     or (select count(*) from schule.cockpit_besprechung_etappe) <> v_n or not {TRIGGER_OK}
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('{SIG}')) is distinct from '{NEU_MD5}' then
    raise exception 'EINST-NP A ABBRUCH – nichts geändert: Selbstprüfung: Werte, Trigger oder Funktion nicht wie erwartet'; end if;
  if v_probe then raise exception 'EINST-NP A PROBELAUF bestanden – ALLES zurückgerollt (%)', v_msg; end if;
  raise notice 'EINST-NP A: %', v_msg;
end $enw$;
"""


def ruecknahme():
    return f"""-- EINST-NP Teil A RÜCKNAHME – schule.cockpit_nachpruefung wieder die NP-RUNDE-Hülle (md5 {HUELLE_MD5}), Trigger np_werte_festhalten und seine Funktion weg. Die festgehaltenen Werte
-- werden GELEERT (die Spalten bleiben, nichts liest sie mehr): sonst kämen veraltete Werte beim erneuten Einspielen zurück. Folge: Nachprüfungen werden wieder mit den heutigen Regelwerten gerechnet; beim erneuten Einspielen
-- bekommen alle besprochenen Zeilen die dann geltenden Werte (wie Altfälle).
-- Bricht ab, solange Teil B (Katalogzeile cockpit_np_runde_max) eingespielt ist. Zustand „wie vor dem Paket“: nichts zu tun. Eine do-Anweisung; lock_timeout 3 s.
do $enwr$
declare v_z text; v_ee boolean := false; v_vor jsonb; v_nach jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel_katalog') is not null then
    execute 'select exists (select 1 from schule.regel_katalog c where c.schluessel = ''cockpit_np_runde_max'')' into v_ee;
    if v_ee then raise exception 'EINST-NP A RÜCKNAHME ABBRUCH – nichts geändert: Teil B (Katalogzeile cockpit_np_runde_max) ist eingespielt; zuerst Teil B zurücknehmen'; end if;
  end if;
  v_z := (select case md5(p.prosrc) when '{HUELLE_MD5}' then 'alt' when '{NEU_MD5}' then 'neu' else 'fremd' end from pg_proc p where p.oid = to_regprocedure('{SIG}'));
  if v_z = 'alt' and to_regprocedure('schule.np_werte_festhalten()') is null then raise notice 'EINST-NP A RÜCKNAHME: nichts zu tun'; return; end if;
  if v_z <> 'neu' or not {TRIGGER_OK} or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.np_werte_festhalten()')) is distinct from '{TRG_MD5}' then
    raise exception 'EINST-NP A RÜCKNAHME ABBRUCH – nichts geändert: Zustand weder eingespielt noch wie vor dem Paket'; end if;
  lock table schule.cockpit_besprechung_etappe in share row exclusive mode;
  drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe;
  drop function schule.np_werte_festhalten();
  update schule.cockpit_besprechung_etappe set np_anzahl = null, np_richtig = null, np_lerntage = null where np_anzahl is not null or np_richtig is not null or np_lerntage is not null;
  execute $fn$create or replace function {KOPF}
as $function${HUELLE}$function$$fn$;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('{SIG}')) is distinct from '{HUELLE_MD5}' or to_regprocedure('schule.np_werte_festhalten()') is not null
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and not t.tgisinternal) then
    raise exception 'EINST-NP A RÜCKNAHME ABBRUCH – nichts geändert: Selbstprüfung nicht bestanden'; end if;
  raise notice 'EINST-NP A RÜCKNAHME: Hülle wie NP-RUNDE, Trigger weg, festgehaltene Werte geleert (Spalten bleiben)';
end $enwr$;
"""


def main():
    ein, pro, rue = paket(False), paket(True), ruecknahme()
    for pfad, t in ((MIGRATION, ein), (AUS / 'einst_np_werte_einspielen.sql', ein), (AUS / 'einst_np_werte_probe.sql', pro), (AUS / 'einst_np_werte_ruecknahme.sql', rue)):
        pfad.write_text(t, encoding='utf-8')
        print(pfad.name, len(t.encode()), md5(t))
    print('neu', NEU_MD5, 'trigger', TRG_MD5)


if __name__ == '__main__':
    main()
