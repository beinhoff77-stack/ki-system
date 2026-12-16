CREATE OR REPLACE FUNCTION schule.wdh_aufgabe_waehlen_np0(p_l bigint, p_e bigint, p_lz text, p_misch boolean)
 RETURNS bigint
 LANGUAGE sql
 SET search_path TO ''
AS $function$
  with c as (
    select a.id, coalesce(a.stufe, 2) stufe, (select max(v.am) from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id) zuletzt
      from schule.aufgabe a
     where schule.aufgabe_zaehlt(a) and a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben and (not p_misch or a.stufe in (2, 3)))
  select c.id from c
   where c.zuletzt is null or schule.lern_datum(p_l, c.zuletzt) < schule.wdh_sperre_ab(p_l)
   order by schule.fehlerkarte_faellig(p_l, c.id, c.zuletzt) desc, c.zuletzt nulls first, (c.stufe = 1), random() limit 1;
$function$
