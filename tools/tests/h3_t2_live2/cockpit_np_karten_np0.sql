CREATE OR REPLACE FUNCTION schule.cockpit_np_karten_np0(p_l bigint, p_einheit bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- Nachprüfungskarten für mischkarten (Vorrang vor allen übrigen Mischkarten): je offener Nachprüfung höchstens EINE Karte, nur gelandete Etappen.
  -- Tagesbudget (Gegenprüfung 1372) je Kind und Lerntag: höchstens cockpit_nachpruefung_je_lerntag Etappen, gezählt aus dem Ausgabe-Log
  -- schule.cockpit_np_ausgabe (jede heute ausgegebene Nachprüfungskarte, auch verfallen, eingelöst oder aus einem anderen Flug) und den heute gezählten
  -- Nachprüfungsantworten aller besprochenen Etappen (auch heute abgeschlossener). Je Etappe und Lerntag höchstens eine: nicht, wenn die Etappe heute im
  -- Budget steht, heute schon dran war oder eine gültige offene Mischkarte hat (dieser Flug, jünger als 24 Stunden – Nachtrag 03.12.).
  -- Aufgabe: Übung, Stufe 2/3 (als Mischkarte zulässig) aus der Menge schule.cockpit_np_aufgabe, nicht schon gezählt; Reihenfolge: Stufe >= Fehlerstufe,
  -- ungesehene, niedrigere Stufe. Format wie mischkarten_waehlen, dazu nachpruefung: true.
  with bs as (select s.* from schule.cockpit_besprochen_stand(p_l) s),
  o as (select bs.* from bs where bs.np->>'status' = 'offen'),
  hd as (select schule.heute_tag(p_l) d),
  heute_et as (select n.einheit_id, n.lernziel from schule.cockpit_np_ausgabe n, hd where n.lernender_id = p_l and n.tag = hd.d
               union
               select bs.einheit_id, bs.lernziel from bs, hd where exists (select 1 from jsonb_array_elements(bs.np->'antworten') g where (g->>'tag')::date = hd.d)),
  k as (
    select o.besprochen_am, o.einheit_id, o.lernziel, a.id aufgabe_id,
           schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', o.einheit_id,
             'quelle', case when o.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 'kontinent' else 'aelter' end,
             'faellig', coalesce(schule.karte_faellig(ks), false), 'stadt', b.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = o.lernziel limit 1),
             'nachpruefung', true) j
      from o join schule.karte_stand ks on ks.lernender_id = p_l and ks.einheit_id = o.einheit_id and ks.lernziel = o.lernziel and ks.sitzt
      join schule.einheit e on e.id = o.einheit_id join schule.block b on b.id = e.block_id
      cross join lateral (select a.* from schule.aufgabe a
                           where a.einheit_id = o.einheit_id and a.variante_gruppe = o.lernziel and a.pool = 'uebung' and a.stufe in (2, 3)
                             and schule.cockpit_np_aufgabe(a, array_remove(o.fehler_aufgaben || o.neue_aufgabe_id, null))
                             and not exists (select 1 from jsonb_array_elements(o.np->'antworten') g where (g->>'aufgabe_id')::bigint = a.id)   -- schon gezählt
                           order by a.stufe < o.stufe, exists (select 1 from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id), a.stufe, a.id limit 1) a
     where e.status in ('geprueft', 'freigegeben')
       and not exists (select 1 from heute_et h where h.einheit_id = o.einheit_id and h.lernziel = o.lernziel)
       and not schule.etappe_heute_beantwortet(p_l, o.einheit_id, o.lernziel)
       and not exists (select 1 from schule.misch_ausgabe m join schule.aufgabe a2 on a2.id = m.aufgabe_id
                        where m.lernender_id = p_l and m.eingeloest_am is null and m.verfallen_am is null and a2.einheit_id = o.einheit_id and a2.variante_gruppe = o.lernziel
                          and m.einheit_id is not distinct from p_einheit and m.ausgegeben_am >= now() - interval '24 hours'))
  select coalesce(jsonb_agg(q.j order by q.besprochen_am, q.einheit_id, q.lernziel), '[]'::jsonb)
    from (select k.* from k order by k.besprochen_am, k.einheit_id, k.lernziel
           limit greatest(schule.wd_regel('cockpit_nachpruefung_je_lerntag', 3) - (select count(*) from heute_et), 0)) q;
$function$
