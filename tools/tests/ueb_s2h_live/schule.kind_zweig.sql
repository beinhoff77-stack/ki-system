CREATE OR REPLACE FUNCTION schule.kind_zweig(p_schulart text, p_zweig text)
 RETURNS text
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select case p_schulart when 'rs_by' then coalesce(p_zweig, 'rs_I') when 'ib_myp' then coalesce(p_zweig, 'myp_standard') else 'allgemein' end;   -- TL-S: IB Standard/Extended
$function$;
