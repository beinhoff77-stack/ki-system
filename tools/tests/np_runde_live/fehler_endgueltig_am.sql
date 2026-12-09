CREATE OR REPLACE FUNCTION schule.fehler_endgueltig_am(v schule.versuch)
 RETURNS timestamp with time zone
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
begin
  if v.richtig then return null; end if;
  if v.testsitzung_id is not null then return v.am; end if;                       -- falsche Testantwort
  if schule.versuch_wertung(v) <> 'falsch' then return null; end if;              -- neutral, ersetzt, offen
  if coalesce(v.anlauf, 0) <> 1 then return v.am; end if;                         -- 2. Anlauf oder ohne zweite Chance: sofort endgültig
  return least(v.am + interval '30 minutes',                                       -- 1. Anlauf: nach 30 Minuten oder beim Weitergehen
               (select min(n.am) from schule.versuch n where n.lernender_id = v.lernender_id and n.testsitzung_id is null and n.id <> v.id
                   and (n.am, n.id) > (v.am, v.id) and not (n.aufgabe_id = v.aufgabe_id and n.anlauf = 2)));
end $function$;
