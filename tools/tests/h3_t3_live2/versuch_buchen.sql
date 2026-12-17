CREATE OR REPLACE FUNCTION schule.versuch_buchen(v schule.versuch)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_alt text := coalesce(current_setting('schule.np_frage', true), ''); v_np text;
begin
  select r.einheit_id || '/' || r.lernziel into v_np from schule.wdh_runde_etappe r where r.lernender_id = v.lernender_id and r.np_aufgabe_id = v.aufgabe_id and r.bearbeitet_am is null
     and r.tag = schule.lern_datum(v.lernender_id, v.am) and not coalesce(v.misch, false) and v.testsitzung_id is null
     and not exists (select 1 from schule.karte_stand k where k.lernender_id = r.lernender_id and k.einheit_id = r.einheit_id and k.lernziel = r.lernziel and schule.karte_faellig(k));
  perform set_config('schule.np_frage', coalesce(v_np, ''), true);   -- NP-RUNDE: gilt nur für diese Buchung (auch eine später nachgebuchte erste Antwort)
  perform schule.versuch_buchen_np0(v);
  perform set_config('schule.np_frage', v_alt, true);
end $function$
