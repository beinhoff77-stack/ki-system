CREATE OR REPLACE FUNCTION schule.zusatz_gruppe_ausloesen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_alt text; v_neu text; v_auf bigint[];
begin
  if new.schulart is distinct from old.schulart or new.zweig is distinct from old.zweig then
    v_alt := case coalesce(old.schulart, 'gym_by') when 'gym_by' then 'gym_by' else schule.kind_zweig(old.schulart, old.zweig) end;
    v_neu := schule.kind_gruppe(new.id);
    select coalesce(array_agg(distinct bt.block_id), '{}') into v_auf from schule.block_thema bt join schule.thema t on t.id = bt.thema_id
     where v_alt = any(t.zusatz) and not (v_neu = any(t.zusatz));
    perform schule.zusatz_plan_abgleich(new.id, null, v_auf);
  end if;
  return null;
end $function$
