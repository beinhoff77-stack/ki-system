CREATE OR REPLACE FUNCTION schule.ueb_s1_karte(p_leiter boolean, p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- UEB-S2: die Reisekarte kommt jetzt aus schule.ueb_s2_karte (UEB-S1-Wortlaut: siehe Rücknahme). Rechte wie bisher: nur wenn p_leiter.
begin
  return schule.ueb_s2_karte(p_leiter, p_l);
end;
$function$;
