CREATE OR REPLACE FUNCTION schule.np_runde_ergaenzen(p_l bigint, p_tag date)
 RETURNS integer
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_max int := greatest(schule.wd_regel('cockpit_np_runde_max', 4), 0); v_nr int; v_n int := 0; v_ab date := schule.np_runde_ab(); r record;
begin
  if schule.wd_regel('cockpit_np_runde', 0) <> 1 or v_max = 0
     or not exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = p_l and x.besprochen_am is not null and x.entfernt_am is null) then return 0; end if;
  select coalesce(max(nr), 0) into v_nr from schule.wdh_runde_etappe where lernender_id = p_l and tag = p_tag;
  for r in select s.einheit_id, s.lernziel, a.id aid from (select b.*, row_number() over (order by b.besprochen_am, b.einheit_id, b.lernziel) rn from schule.cockpit_besprochen_stand(p_l) b) s
      join schule.karte_stand k on k.lernender_id = p_l and k.einheit_id = s.einheit_id and k.lernziel = s.lernziel and k.sitzt
      cross join lateral (select x.id from schule.aufgabe x where x.einheit_id = s.einheit_id and x.variante_gruppe = s.lernziel and x.pool = 'uebung' and x.stufe in (2, 3)
                             and schule.cockpit_np_aufgabe(x, array_remove(s.fehler_aufgaben || s.neue_aufgabe_id, null))
                             and not exists (select 1 from jsonb_array_elements(s.np->'antworten') g where (g->>'aufgabe_id')::bigint = x.id)
                             and not exists (select 1 from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = x.id and schule.lern_datum(p_l, v.am) >= schule.wdh_sperre_ab(p_l))
                           order by x.stufe < s.stufe, x.stufe, x.id limit 1) a
     where s.np->>'status' = 'offen' and (s.np->>'heute')::int = 0 and schule.wdh_aufgabe_da(p_l, s.einheit_id, s.lernziel)
       and not exists (select 1 from schule.wdh_runde_etappe y where y.lernender_id = p_l and y.tag = p_tag and y.einheit_id = s.einheit_id and y.lernziel = s.lernziel)
       and not schule.etappe_heute_beantwortet(p_l, s.einheit_id, s.lernziel)
       and 1 + (select count(*) from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik' and d.datum < p_tag
                   and d.datum > greatest(schule.lern_datum(p_l, s.besprochen_am), coalesce(v_ab, '-infinity'::date)))
           >= 1 + (s.rn - 1) % 3 + 2 * least((s.np->>'gezaehlt')::int, 2)
     order by (s.np->>'gezaehlt')::int > 0, s.besprochen_am, s.einheit_id, s.lernziel limit v_max loop
    v_n := v_n + 1;
    insert into schule.wdh_runde_etappe (lernender_id, tag, nr, einheit_id, lernziel, np_aufgabe_id) values (p_l, p_tag, v_nr + v_n, r.einheit_id, r.lernziel, r.aid);
  end loop;
  if v_n > 0 then update schule.wdh_runde set ziel = ziel + v_n, fertig_am = null where lernender_id = p_l and tag = p_tag; end if;
  return v_n;
end $function$
