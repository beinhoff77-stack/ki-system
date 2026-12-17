CREATE OR REPLACE FUNCTION schule.wdh_aufgabe_da(p_e bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
                  where schule.aufgabe_zaehlt(a) and a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben and e.status in ('geprueft', 'freigegeben'));
$function$
