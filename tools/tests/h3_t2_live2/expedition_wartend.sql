CREATE OR REPLACE FUNCTION schule.expedition_wartend(p_l bigint)
 RETURNS TABLE(id bigint, schluessel text, bereit timestamp with time zone)
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- STAFFEL: wartend = bereit, nicht begonnen/geschafft, ohne Angebotszeile; bereit = späteste Landung
  select x.id, x.schluessel, coalesce((select max(k.sitzt_am) from jsonb_array_elements(x.voraussetzungen) v
                     join schule.thema t on coalesce(t.teil_stamm, t.id) = schule.thema_familie((v->>'thema_id')::bigint)
                     join schule.einheit e on e.thema_id = t.id
                     join schule.karte_stand k on k.einheit_id = e.id and k.lernender_id = p_l and k.lernziel = v->>'lernziel' and k.sitzt), 'infinity'::timestamptz) bereit
    from schule.expedition x
   where schule.expedition_sichtbar(p_l, x) and schule.expedition_voraussetzungen_ok(p_l, x)
     and not exists (select 1 from schule.expedition_angebot a where a.lernender_id = p_l and a.expedition_id = x.id)
     and coalesce(schule.expedition_zustand(p_l, x), 'angeboten') = 'angeboten';
$function$
