CREATE OR REPLACE FUNCTION schule.wdh_aufgabe_da(p_l bigint, p_e bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.einheit e where e.id = p_e and e.status in ('geprueft', 'freigegeben'))
     and exists (select 1 from schule.aufgabe a
                  where schule.aufgabe_zaehlt(a) and a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben
                    and not exists (select 1 from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id
                                      and schule.lern_datum(p_l, v.am) >= schule.wdh_sperre_ab(p_l)));
$function$;
