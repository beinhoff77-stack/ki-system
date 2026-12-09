CREATE OR REPLACE FUNCTION schule.versuch_wertung(v schule.versuch)
 RETURNS text
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case
    when v.testsitzung_id is not null then 'test'
    when v.wertung_fest is not null then v.wertung_fest            -- I-3: einmal entschieden, bleibt es
    when v.anlauf = 2 and coalesce((select p.anlauf = 1 and p.wertung_fest = 'falsch' from schule.versuch p
                                      where p.lernender_id = v.lernender_id and p.aufgabe_id = v.aufgabe_id and p.testsitzung_id is null
                                        and (p.am, p.id) < (v.am, v.id) order by p.am desc, p.id desc limit 1), false) then 'neutral' -- I-3: 2. Anlauf nach endgültig gebuchtem 1. Anlauf
    when v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1 then 'eigen'
    when v.richtig then 'neutral'                                   -- Tipp oder 2. Anlauf richtig: zählt nicht, bricht nichts
    when coalesce(v.anlauf, 0) <> 1 then 'falsch'                   -- ohne zweite Chance oder 2. Anlauf: endgültig
    when exists (select 1 from schule.versuch n where n.lernender_id = v.lernender_id and n.aufgabe_id = v.aufgabe_id and n.testsitzung_id is null
                   and n.anlauf = 2 and (n.am, n.id) > (v.am, v.id) and n.am <= v.am + interval '30 minutes') then 'ersetzt' -- der 2. Anlauf entscheidet
    when v.am < now() - interval '30 minutes'
      or exists (select 1 from schule.versuch n where n.lernender_id = v.lernender_id and n.testsitzung_id is null and n.id <> v.id
                   and (n.am, n.id) > (v.am, v.id) and not (n.aufgabe_id = v.aufgabe_id and n.anlauf = 2)) then 'falsch' -- weitergegangen: endgültig
    else 'offen' end;
$function$;
