CREATE OR REPLACE FUNCTION schule.zusatz_route_ausloesen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if new.art = 'normal' and new.status <> 'entfernt' and pg_trigger_depth() < 2 then
    perform schule.zusatz_geschafft_buchen(new.lernender_id, bt.thema_id) from schule.block_thema bt
      where bt.block_id = new.block_id and schule.zusatz_eingeplant(new.lernender_id, bt.thema_id);
  end if;
  return null;
end $function$
