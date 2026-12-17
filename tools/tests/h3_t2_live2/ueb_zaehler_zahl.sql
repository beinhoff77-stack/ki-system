CREATE OR REPLACE FUNCTION schule.ueb_zaehler_zahl(j jsonb)
 RETURNS integer
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  -- UEB-S2H: Zählerwert aus karte_stand.wdh_fragen (je Buchstabe richtig/falsch/tipp). Feld fehlt (SQL-NULL) oder JSON null: 0 (wie bisher). JSON-Zahl, ganzzahlig (nur Ziffern, 1 bis 7), 0 bis 1000000: diese Zahl.
  -- Alles andere (zu groß, negativ, Bruch, Text, Boolean, Liste, Objekt): NULL = nicht verlässlich gezählt. Kein Fehler, kein Überlauf; Summen von drei Feldern bleiben weit unter int.
  select case when j is null then 0
              else case jsonb_typeof(j)
                     when 'null' then 0
                     when 'number' then case when (j #>> '{}') ~ '^[0-9]{1,7}$' then case when (j #>> '{}')::int <= 1000000 then (j #>> '{}')::int end end
                   end
         end;
$function$
