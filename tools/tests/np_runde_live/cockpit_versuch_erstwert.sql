CREATE OR REPLACE FUNCTION schule.cockpit_versuch_erstwert()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
-- COCKPIT-S2 (Gegenprüfungen 1372, 1374, 1378), Trigger AFTER INSERT auf schule.versuch, für JEDE neue Antwort (1378): hält den Erstwert der
-- tatsächlich eingetragenen Antwort fest (richtig, Tipp, Anlauf, leer) mit der EREIGNISZEIT clock_timestamp() – nicht new.am (= Beginn der Transaktion).
-- Feuert nur beim echten INSERT (ein UPSERT, der eine vorhandene Zeile ändert, feuert ihn nicht). Nimmt KEINE Sperre: Antwortwege bekommen durch S2 keine
-- neue Sperrfolge. Die Ereigniszeit entsteht, während die Antwort die Tabellensperre ROW EXCLUSIVE auf schule.versuch hält; „Besprochen“/„Zurücknehmen“
-- nehmen ihre Zeit unter SHARE auf schule.versuch – so sind beide eindeutig geordnet. Leer = Server-Zeile für eine unbeantwortete Testaufgabe
-- (client_id 'srv:leer…' oder Testantwort ohne antwort). Zeilen OHNE Erstwert sind vor dem Einspielen entstanden und zählen nie (1378).
begin
  insert into schule.cockpit_np_erstwert (versuch_id, lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, zeile_am, testsitzung_id, leer)
  values (new.id, new.lernender_id, new.aufgabe_id, new.richtig, new.hilfe, new.anlauf, clock_timestamp(), new.am, new.testsitzung_id,
          coalesce(new.client_id, '') like 'srv:leer%' or (new.testsitzung_id is not null and new.antwort is null))
  on conflict (versuch_id) do nothing;
  return null;
end $function$;
