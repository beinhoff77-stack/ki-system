-- EINST-NP Teil A RÜCKNAHME v3 (NULL-sicher: fehlende Hülle = Abbruch, Sicherungsstand np0/np_runde_ab per md5; v2: Auslöser mit voller Definition geprüft: pg_get_triggerdef statt tgtype = 23; sonst wie die erste Fassung) – schule.cockpit_nachpruefung wieder die NP-RUNDE-Hülle (md5 d4d8d985103b850c9d64efe22a39db78), Trigger np_werte_festhalten und seine Funktion weg. Die festgehaltenen Werte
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
  v_z := coalesce((select case md5(p.prosrc) when 'd4d8d985103b850c9d64efe22a39db78' then 'alt' when '4b1b40cd22577e8dfcb9408f01aa5937' then 'neu' else 'fremd' end from pg_proc p where p.oid = to_regprocedure('schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])')), 'fehlt');
  if v_z = 'alt' and to_regprocedure('schule.np_werte_festhalten()') is null and not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and t.tgname = 'np_werte_festhalten') then raise notice 'EINST-NP A RÜCKNAHME: nichts zu tun'; return; end if;
  if v_z is distinct from 'neu' or not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and t.tgname = 'np_werte_festhalten' and t.tgenabled = 'O' and not t.tgisinternal and t.tgfoid = to_regprocedure('schule.np_werte_festhalten()') and pg_get_triggerdef(t.oid) = 'CREATE TRIGGER np_werte_festhalten BEFORE INSERT OR UPDATE ON schule.cockpit_besprechung_etappe FOR EACH ROW EXECUTE FUNCTION schule.np_werte_festhalten()') or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.np_werte_festhalten()')) is distinct from 'ecd9825f1f62f4e3965e17a0c101914a' then
    raise exception 'EINST-NP A RÜCKNAHME ABBRUCH – nichts geändert: Zustand weder eingespielt noch wie vor dem Paket (Hülle: %)', v_z; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_nachpruefung_np0(bigint, bigint, text, timestamp with time zone, smallint, bigint[])')) is distinct from '9bc59733d448a4bb0cc3428e1b1d7e43'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.np_runde_ab()')) is distinct from '7fd4be9326e6524c2aa3fbae8d3d641c' then
    raise exception 'EINST-NP A RÜCKNAHME ABBRUCH – nichts geändert: Sicherungsstand cockpit_nachpruefung_np0 oder np_runde_ab nicht wie von NP-RUNDE angelegt'; end if;
  lock table schule.cockpit_besprechung_etappe in share row exclusive mode;
  drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe;
  drop function schule.np_werte_festhalten();
  update schule.cockpit_besprechung_etappe set np_anzahl = null, np_richtig = null, np_lerntage = null where np_anzahl is not null or np_richtig is not null or np_lerntage is not null;
  execute $fn$create or replace function schule.cockpit_nachpruefung(p_l bigint, p_e bigint, p_lz text, p_seit timestamptz, p_stufe smallint, p_ohne bigint[]) returns jsonb language plpgsql stable set search_path = '' set jit = off
as $function$
declare v jsonb := schule.cockpit_nachpruefung_np0(p_l, p_e, p_lz, p_seit, p_stufe, p_ohne); v_lt int; v_f int := schule.wd_regel('cockpit_nachpruefung_lerntage', 10); v_ab date := schule.np_runde_ab();
begin
  if v_ab is null then return v; end if;   -- NP-RUNDE: Lerntage NACH dem Besprechungstag (Altfälle: nach dem Einspiel-Datum)
  select count(*)::int into v_lt from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik'
     and d.datum > greatest(schule.lern_datum(p_l, p_seit), v_ab) and d.datum <= schule.heute_tag(p_l);
  return v || jsonb_build_object('lerntage_seit', v_lt, 'frist_lerntage', v_f, 'ueberfaellig', v->>'status' = 'offen' and v_lt > v_f);
end $function$$fn$;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])')) is distinct from 'd4d8d985103b850c9d64efe22a39db78' or to_regprocedure('schule.np_werte_festhalten()') is not null
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and not t.tgisinternal) then
    raise exception 'EINST-NP A RÜCKNAHME ABBRUCH – nichts geändert: Selbstprüfung nicht bestanden'; end if;
  raise notice 'EINST-NP A RÜCKNAHME: Hülle wie NP-RUNDE, Trigger weg, festgehaltene Werte geleert (Spalten bleiben)';
end $enwr$;
