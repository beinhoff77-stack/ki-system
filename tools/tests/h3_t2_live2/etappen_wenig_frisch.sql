CREATE OR REPLACE FUNCTION schule.etappen_wenig_frisch(p_grenze integer DEFAULT 3)
 RETURNS TABLE(lernender_id bigint, einheit_id bigint, lernziel text, etappe text, frisch integer, gesamt integer)
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select k.lernender_id, k.einheit_id, k.lernziel,
         (select et->>'titel' from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') et where e.id = k.einheit_id and et->>'lernziel' = k.lernziel limit 1),
         count(a.id) filter (where not exists (select 1 from schule.versuch v where v.lernender_id = k.lernender_id and v.aufgabe_id = a.id))::int,
         count(a.id)::int
    from schule.karte_stand k join schule.lernender l on l.id = k.lernender_id and l.aktiv
    left join schule.aufgabe a on a.einheit_id = k.einheit_id and a.variante_gruppe = k.lernziel and a.pool = 'uebung' and a.freigegeben and a.stufe in (2, 3)
   where k.sitzt
   group by k.lernender_id, k.einheit_id, k.lernziel
  having count(a.id) filter (where not exists (select 1 from schule.versuch v where v.lernender_id = k.lernender_id and v.aufgabe_id = a.id)) < p_grenze
   order by 1, 2, 3;
$function$
