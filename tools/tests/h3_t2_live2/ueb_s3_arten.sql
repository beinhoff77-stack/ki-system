CREATE OR REPLACE FUNCTION schule.ueb_s3_arten(p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- UEB-S3: nur die Liste für `arten` (siehe schule.ueb_s3_pruefung); null, wenn keine verlässliche Aufteilung möglich ist. Wirft nie.
declare v jsonb;
begin
  v := schule.ueb_s3_pruefung(p_l)->'arten';   -- die Prüfung läuft nur EINMAL
  return case when jsonb_typeof(v) = 'array' then v end;
exception when others then
  return null;
end;
$function$
