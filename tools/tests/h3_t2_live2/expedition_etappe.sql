CREATE OR REPLACE FUNCTION schule.expedition_etappe(p_l bigint, a schule.aufgabe)
 RETURNS bigint
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select k.einheit_id from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.thema t on t.id = e.thema_id
                    where k.lernender_id = p_l and coalesce(t.teil_stamm, t.id) = schule.thema_familie(a.thema_id) and k.lernziel = a.variante_gruppe   -- RD-S 2: Familie
                    order by k.sitzt desc, k.sitzt_am desc nulls last, e.version desc limit 1), a.einheit_id);
$function$
