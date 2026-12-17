CREATE OR REPLACE FUNCTION schule.versuch_dauer_merken()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_d text := coalesce(current_setting('schule.antwort_dauer', true), ''); v_u text := coalesce(current_setting('schule.antwort_unterbrochen', true), '');
  v_offen text := coalesce(current_setting('schule.antwort_dauer_offen', true), '');
begin
  -- DAUER-S: Bearbeitungszeit der Antwort (von der App über die Edge-Funktion als transaktionslokale Einstellung; '-' = nicht gemessen).
  --          Nur eine ganze Zahl 0 … 3600000 ms wird übernommen, sonst null. Wertung, Sterne, Karten: unberührt.
  if tg_op = 'INSERT' then
    if v_d = '' and v_u = '' then return new; end if;   -- nicht über eine Antwort-Aktion der Edge-Funktion
    new.dauer_ms := case when length(v_d) between 1 and 7 and (v_d collate "C") !~ '[^0-9]' and v_d::int <= 3600000 then v_d::int end;
    new.dauer_unterbrochen := case when v_u in ('true', 'false') then v_u::boolean end;
    -- Gegenprüfung 1351: Gibt es die Testantwort schon, überschreibt test_antwort_intern die vorhandene Zeile (Konfliktzweig) – die vorgeschlagene Zeile
    -- wird dann nicht angelegt. Darum die Werte für GENAU diese Zeile (Kind, Aufgabe, Testsitzung) merken; der Update-Zweig unten übernimmt sie.
    perform set_config('schule.antwort_dauer', '', true), set_config('schule.antwort_unterbrochen', '', true),
            set_config('schule.antwort_dauer_offen', concat_ws('|', new.lernender_id, new.aufgabe_id, coalesce(new.testsitzung_id::text, '')) || '#'
                       || coalesce(new.dauer_ms::text, '') || '#' || coalesce(new.dauer_unterbrochen::text, ''), true);
    return new;
  end if;
  -- UPDATE OF antwort: nur die Zeile dieser Antwort, nur bei einer echten Antwortänderung; dann beide Felder gemeinsam
  if v_offen = '' or split_part(v_offen, '#', 1) <> concat_ws('|', old.lernender_id, old.aufgabe_id, coalesce(old.testsitzung_id::text, '')) then return new; end if;
  if new.antwort is not distinct from old.antwort then return new; end if;   -- unveränderter Wiederholungsaufruf: Dauer bleibt
  new.dauer_ms := nullif(split_part(v_offen, '#', 2), '')::int;
  new.dauer_unterbrochen := nullif(split_part(v_offen, '#', 3), '')::boolean;
  perform set_config('schule.antwort_dauer_offen', '', true);
  return new;
end $function$
