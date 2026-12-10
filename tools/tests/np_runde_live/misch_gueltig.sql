CREATE OR REPLACE FUNCTION schule.misch_gueltig(p_lernender bigint, a schule.aufgabe, p jsonb)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when coalesce(current_setting('schule.misch_entscheid', true), '') like a.id || ':%'   -- FP-S 2: einmal entschieden
              then coalesce((p->>'misch')::boolean, false) and split_part(current_setting('schule.misch_entscheid', true), ':', 2) = 't'
              else coalesce(coalesce((p->>'misch')::boolean, false) and a.pool = 'uebung' and a.stufe in (2, 3) and a.freigegeben
     and exists (select 1 from schule.karte_stand k where k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe and k.sitzt)
     and exists (select 1 from schule.misch_ausgabe m where m.lernender_id = p_lernender and m.aufgabe_id = a.id and m.eingeloest_am is null and m.verfallen_am is null -- I-4
                   and m.ausgegeben_am >= now() - interval '24 hours'
                   and not exists (select 1 from schule.versuch v join schule.aufgabe b on b.id = v.aufgabe_id -- WD-S 4: seit der Ausgabe eine andere Aufgabe der Etappe
                                    where v.lernender_id = p_lernender and b.einheit_id = a.einheit_id and b.variante_gruppe = a.variante_gruppe
                                      and v.aufgabe_id <> a.id and v.am > m.ausgegeben_am)
                   and case when m.einheit_id is not null
                            then not (m.einheit_id = a.einheit_id and m.lernziel is not distinct from a.variante_gruppe) -- I-3: gespeicherte Lage
                            else nullif(p->>'aktuell_einheit', '') is not null and nullif(p->>'aktuell_lernziel', '') is not null
                                 and not ((p->>'aktuell_einheit')::bigint = a.einheit_id and p->>'aktuell_lernziel' = a.variante_gruppe) end), false) end; -- Ausgabe aus 0.81.1
$function$;
