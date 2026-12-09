CREATE OR REPLACE FUNCTION schule.karte_ziel(p_einheit bigint, p_lz text)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select least(6, greatest(2, count(*)))::int from schule.aufgabe a
   where schule.aufgabe_zaehlt(a) and a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben;
$function$;
