CREATE OR REPLACE FUNCTION schule.versuch_buchen_np0(v schule.versuch)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
begin
  if v.wertung_fest = 'neutral' and not v.richtig then return; end if; -- I-3: 2. Anlauf nach endgültigem Fehler bucht nichts (Aufrufer gibt die Wertung im Datensatz mit)
  if coalesce(v.misch, false) then perform schule.misch_buchen(v.lernender_id, v.aufgabe_id, v.richtig, v.hilfe, now());
    if current_setting('schule.misch_ausgang', true) = v.aufgabe_id || ':f' then update schule.versuch set misch = false where id = v.id; end if; -- FP-S 3
  else perform schule.karte_buchen(v.lernender_id, v.aufgabe_id, v.richtig, v.hilfe, now()); end if;
  perform schule.expedition_buchen(v.lernender_id, v.aufgabe_id, v.richtig, v.hilfe, v.anlauf, now()); -- prüft selbst den Pool
end $function$
