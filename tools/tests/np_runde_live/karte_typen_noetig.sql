CREATE OR REPLACE FUNCTION schule.karte_typen_noetig(p_einheit bigint, p_lz text)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select least(2, count(distinct a.typ))::int from schule.aufgabe a
   where schule.aufgabe_zaehlt(a) and a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben and a.typ is not null;
$function$;
