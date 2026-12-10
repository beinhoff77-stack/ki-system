CREATE OR REPLACE FUNCTION schule.wiederholung_intern(p_l bigint, p_daten jsonb, p_leiter boolean, p_tag date DEFAULT NULL::date)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_l bigint := p_l; v_n int := least(coalesce(nullif(p_daten->>'anzahl', '')::int, 60), 60); v_tag date := coalesce(p_tag, schule.heute_tag(p_l));
  v_test boolean; v_erg jsonb; v_faellig int; v_r schule.wdh_runde; v_offen int;
begin
  select ist_test into v_test from schule.lernender where id = v_l;
  perform schule.wdh_runde_holen(v_l, v_tag);
  v_offen := schule.wdh_runde_pruefen(v_l, v_tag);
  select * into v_r from schule.wdh_runde where lernender_id = v_l and tag = v_tag;
  select count(*) into v_faellig from schule.karte_stand k where k.lernender_id = v_l and schule.karte_faellig(k);
  select coalesce(jsonb_agg(x.j || jsonb_build_object('pflicht', x.pflicht) order by x.rang, x.nr), '[]'::jsonb) into v_erg from (
    select q.* from (
      select case when r.nr is not null then 0 else 1 end rang,
             coalesce(r.nr, 1000 + row_number() over (order by schule.wdh_fehler(k) desc, k.faellig_am nulls first, k.wdh_stufe, k.einheit_id, k.lernziel)) nr,
             r.nr is not null pflicht,
             schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', k.einheit_id, 'stadt', b.stadt, 'lernziel', k.lernziel, 'wdh_stufe', k.wdh_stufe,
               'etappe', (select et->>'titel' from jsonb_array_elements(e.inhalt->'etappen') et where et->>'lernziel' = k.lernziel limit 1)) j
        from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.block b on b.id = e.block_id
        left join schule.wdh_runde_etappe r on r.lernender_id = k.lernender_id and r.tag = v_tag and r.einheit_id = k.einheit_id and r.lernziel = k.lernziel
        cross join lateral (select schule.wdh_aufgabe_waehlen(v_l, k.einheit_id, k.lernziel, false) id) w   -- WD-S 3: frische Aufgabe, sonst keine
        join schule.aufgabe a on a.id = w.id
       where k.lernender_id = v_l
         and ((r.nr is not null and r.bearbeitet_am is null) or (r.nr is null and schule.karte_faellig(k)))
         and (e.status in ('geprueft','freigegeben') or (e.status = 'entwurf' and coalesce(v_test, false) and p_leiter))) q
     order by q.rang, q.nr limit v_n) x;
  return jsonb_build_object('ok', true, 'aufgaben', v_erg, 'faellig', v_faellig, 'runde', coalesce(v_r.ziel, 0),
    'runde_offen', v_offen, 'runde_bearbeitet', greatest(coalesce(v_r.ziel, 0) - v_offen, 0), 'runde_gemacht', v_r.fertig_am is not null,
    'gestaffelt', (select count(*) from schule.karte_stand k where k.lernender_id = v_l and k.sitzt and k.wdh_gesetzt_am is not null and k.wdh_stufe = 0
                     and k.wdh_fehler = 0 and k.wdh_lerntage > 1 and not schule.karte_faellig(k)));
end $function$;
