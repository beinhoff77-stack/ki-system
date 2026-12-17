CREATE OR REPLACE FUNCTION schule.expedition_lerntag_ausloesen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  -- STAFFEL: zweiter Anstoß beim ersten Versuch eines Lerntags
  if new.fach = 'Mathematik' then perform schule.expedition_staffel_nachziehen(new.lernender_id); end if;
  return null;
end $function$
