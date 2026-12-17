CREATE OR REPLACE FUNCTION schule.fehlbild_probeantwort(a schule.aufgabe, p_art text, p_luecke integer, p_wert text)
 RETURNS jsonb
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select case p_art
    when 'index' then jsonb_build_object('index', p_wert::int)
    when 'text' then jsonb_build_object('wert', p_wert)
    when 'zahl' then jsonb_build_object('wert', replace(p_wert, '.', ','))
    when 'luecke' then jsonb_build_object('werte', (select jsonb_agg(case when o = p_luecke then to_jsonb(p_wert::numeric) else x end order by o)
                                                     from jsonb_array_elements(a.loesung->'werte') with ordinality t(x, o)))
  end;
$function$
