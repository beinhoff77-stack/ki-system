CREATE OR REPLACE FUNCTION schule.zusatz_landung_ausloesen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_t bigint;
begin
  if new.sitzt and (tg_op = 'INSERT' or old.sitzt is distinct from true or old.gesetzt_am is distinct from new.gesetzt_am) then
    select e.thema_id into v_t from schule.einheit e where e.id = new.einheit_id;
    if schule.zusatz_eingeplant(new.lernender_id, v_t) then perform schule.zusatz_geschafft_buchen(new.lernender_id, v_t); end if;
  end if;
  return null;
end $function$
