CREATE OR REPLACE FUNCTION schule.wdh_runde_pruefen(p_l bigint, p_tag date)
 RETURNS integer
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_offen int;
begin
  -- WD-S 4: Abschluss je Kind und Tag serialisieren – erst die Runden-Zeile sperren, dann zählen (gleichzeitige letzte Antworten sehen einander)
  perform 1 from schule.wdh_runde w where w.lernender_id = p_l and w.tag = p_tag for update;
  select count(*) into v_offen from schule.wdh_runde_etappe r
   where r.lernender_id = p_l and r.tag = p_tag and r.bearbeitet_am is null and schule.wdh_aufgabe_da(p_l, r.einheit_id, r.lernziel);
  if v_offen = 0 then
    update schule.wdh_runde set fertig_am = now() where lernender_id = p_l and tag = p_tag and fertig_am is null;
  end if;
  return v_offen;
end $function$;
