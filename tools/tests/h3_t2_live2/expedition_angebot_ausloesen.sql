CREATE OR REPLACE FUNCTION schule.expedition_angebot_ausloesen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if new.sitzt and (tg_op = 'INSERT' or old.sitzt is distinct from true) then
    perform schule.expedition_angebot_pruefen(new.lernender_id, (select e.thema_id from schule.einheit e where e.id = new.einheit_id));
  end if;
  return null;
end $function$
