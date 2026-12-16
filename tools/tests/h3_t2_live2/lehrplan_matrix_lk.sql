CREATE OR REPLACE FUNCTION schule.lehrplan_matrix_lk(p_r jsonb, p_kind bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare v_sa text; v_zw text;
begin
  if p_kind is not null then   -- Kindsicht: nur Schulart und Zweig des Kindes, kurz
    select coalesce(l.schulart, 'gym_by'), schule.kind_zweig(coalesce(l.schulart, 'gym_by'), l.zweig) into v_sa, v_zw from schule.lernender l where l.id = p_kind;
    return jsonb_set(p_r, '{themen}', coalesce((select jsonb_agg(t.j || schule.thema_teil_json((t.j->>'thema_id')::bigint) || jsonb_build_object('klassen_kind',
             coalesce(coalesce(tk.j, '{}'::jsonb)->v_sa->v_zw, '[]'::jsonb)) order by t.o)
             from jsonb_array_elements(p_r->'themen') with ordinality t(j, o)
             left join schule.thema_klassen_alle(v_sa, v_zw, true) tk on tk.thema_id = (t.j->>'thema_id')::bigint), '[]'::jsonb))   -- LZ-S
           || jsonb_build_object('zweig', v_zw)
           || jsonb_build_object('verbindungen_kind', (select coalesce(jsonb_agg(jsonb_build_array(o.thema_id, o.braucht_id, case o.art when 'hart' then 'h' else 'e' end)
                                                     order by o.thema_id, o.braucht_id), '[]'::jsonb) from schule.voraussetzung_schulart o where o.gruppe = case when v_sa = 'gym_by' then 'gym_by' else v_zw end));   -- TL-S
  end if;
  return jsonb_set(jsonb_set(p_r, '{themen}', coalesce((select jsonb_agg(t.j || schule.thema_teil_json((t.j->>'thema_id')::bigint) || jsonb_build_object('klassen', coalesce(tk.j, '{}'::jsonb)) order by t.o)
           from jsonb_array_elements(p_r->'themen') with ordinality t(j, o)
           left join schule.thema_klassen_alle(null, null, false) tk on tk.thema_id = (t.j->>'thema_id')::bigint), '[]'::jsonb)),   -- LZ-S
         '{kinder}', coalesce((select jsonb_agg(k.j || jsonb_build_object('zweig', schule.kind_zweig(coalesce(l.schulart, 'gym_by'), l.zweig)) order by k.o)
           from jsonb_array_elements(p_r->'kinder') with ordinality k(j, o) left join schule.lernender l on l.id = (k.j->>'id')::bigint), '[]'::jsonb))
         || jsonb_build_object('lehrplan_zuordnung', schule.lehrplan_zuordnung_json())
         || jsonb_build_object('verbindungen_schulart', (select coalesce(jsonb_agg(jsonb_build_array(o.thema_id, o.braucht_id, o.gruppe, case o.art when 'hart' then 'h' else 'e' end)
                                                         order by o.thema_id, o.braucht_id, o.gruppe), '[]'::jsonb) from schule.voraussetzung_schulart o));   -- TL-S
end $function$
