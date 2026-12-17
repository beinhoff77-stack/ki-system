CREATE OR REPLACE FUNCTION schule.wdh_aufgabe_waehlen(p_l bigint, p_e bigint, p_lz text, p_misch boolean)
 RETURNS bigint
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v bigint;
begin
  select r.np_aufgabe_id into v from schule.wdh_runde_etappe r where not p_misch and r.np_aufgabe_id is not null and r.bearbeitet_am is null
     and r.lernender_id = p_l and r.tag = schule.heute_tag(p_l) and r.einheit_id = p_e and r.lernziel = p_lz
     and exists (select 1 from schule.aufgabe a where a.id = r.np_aufgabe_id and schule.aufgabe_zaehlt(a) and a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben);
     -- WL: die gespeicherte Karte nur, solange sie regulär zulässig ist (dieselben Bedingungen wie wdh_aufgabe_waehlen_np0); sonst Rückfall unten, ohne Treffer null = heute keine Aufgabe
  return coalesce(v, schule.wdh_aufgabe_waehlen_np0(p_l, p_e, p_lz, p_misch));
end $function$
