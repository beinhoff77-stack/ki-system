CREATE OR REPLACE FUNCTION schule.cockpit_np_seither(p_l bigint, p_e bigint, p_lz text, p_seit timestamp with time zone)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- Gegenprüfung 1378: hat das Kind in der Etappe nach p_seit geantwortet? Dieselbe Grundlage wie die Nachprüfung: nur Antworten mit Erstwert (beim
  -- Eintragen nach dem Einspielen festgehalten; Zeilen ohne Erstwert stammen von vorher), Ereigniszeit des Erstwerts, leere Server-Testzeilen zählen nicht.
  -- Eine echte Antwort mit Tipp zählt hier (sperrt die Rücknahme), auch wenn sie in der Nachprüfung ausgelassen wird.
  select exists (select 1 from schule.cockpit_np_erstwert ew join schule.aufgabe a on a.id = ew.aufgabe_id
                  where ew.lernender_id = p_l and a.einheit_id = p_e and a.variante_gruppe = p_lz and not ew.leer and ew.am > p_seit);
$function$
