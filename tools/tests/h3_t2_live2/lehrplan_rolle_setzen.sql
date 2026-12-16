CREATE OR REPLACE FUNCTION schule.lehrplan_rolle_setzen(p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare x jsonb; v_e bigint; v_t bigint; v_r text; v_et text[]; v_bekannt text[]; v_n int; v_gesetzt int := 0; v_gleich int := 0;
  v_fehlt jsonb := '[]'::jsonb; v_unbekannt jsonb := '[]'::jsonb; v_hat_et boolean;
begin
  if jsonb_typeof(p_daten) is distinct from 'array' then raise exception 'Liste erwartet' using errcode = 'P0001'; end if;
  for x in select * from jsonb_array_elements(p_daten) loop
    v_e := (x->>'eintrag_id')::bigint; v_t := coalesce(x->>'thema_id', x->>'thema')::bigint; v_r := x->>'rolle';
    if v_r is not null and v_r not in ('neu', 'weitergefuehrt') then raise exception 'rolle % unbekannt (Eintrag %)', v_r, v_e using errcode = 'P0001'; end if;
    v_hat_et := x ? 'etappen' or coalesce((x->>'ganzes_thema')::boolean, false);
    v_et := case when coalesce((x->>'ganzes_thema')::boolean, false) then array['*']
                 when jsonb_typeof(x->'etappen') = 'array' then array(select jsonb_array_elements_text(x->'etappen'))
                 when jsonb_typeof(x->'etappen') = 'string' then array(select trim(s) from unnest(string_to_array(x->>'etappen', ',')) s where trim(s) <> '') end;
    if not exists (select 1 from schule.zuordnung z where z.eintrag_id = v_e and z.thema_id = v_t) then
      v_fehlt := v_fehlt || jsonb_build_object('eintrag_id', v_e, 'thema_id', v_t); continue;
    end if;
    if v_hat_et then
      select array_agg(q->>'lernziel') into v_bekannt from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q
       where e.id = schule.thema_einheit(v_t);
      if v_et is null or cardinality(v_et) = 0 or ('*' = any(v_et) and cardinality(v_et) > 1)
         or exists (select 1 from unnest(v_et) s where s <> '*' and not s = any(coalesce(v_bekannt, '{}'))) then
        v_unbekannt := v_unbekannt || jsonb_build_object('eintrag_id', v_e, 'thema_id', v_t,
                         'etappen', to_jsonb(array(select s from unnest(coalesce(v_et, '{}')) s where s <> '*' and not s = any(coalesce(v_bekannt, '{}')))),
                         'grund', case when v_et is null or cardinality(v_et) = 0 then 'leer' when '*' = any(v_et) and cardinality(v_et) > 1 then '* nur allein'
                                       else 'unbekannter Schlüssel' end);
        continue;   -- B5: diese Zuordnung bleibt ganz unverändert
      end if;
    end if;
    update schule.zuordnung z set rolle = case when x ? 'rolle' then v_r else z.rolle end,
                                  etappen = case when v_hat_et then v_et else z.etappen end
     where z.eintrag_id = v_e and z.thema_id = v_t
       and (z.rolle is distinct from case when x ? 'rolle' then v_r else z.rolle end or z.etappen is distinct from case when v_hat_et then v_et else z.etappen end);
    get diagnostics v_n = row_count;
    if v_n > 0 then v_gesetzt := v_gesetzt + 1; else v_gleich := v_gleich + 1; end if;
  end loop;
  return jsonb_build_object('gesetzt', v_gesetzt, 'gleich', v_gleich, 'ohne_zuordnung', v_fehlt, 'unbekannte_etappen', v_unbekannt);
end $function$
