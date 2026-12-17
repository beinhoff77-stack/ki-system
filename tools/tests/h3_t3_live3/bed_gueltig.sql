CREATE OR REPLACE FUNCTION schule.bed_gueltig(p_frage jsonb, p_loesung jsonb)
 RETURNS text
 LANGUAGE plpgsql
 IMMUTABLE
 SET search_path TO ''
AS $function$
declare v_felder jsonb := p_frage->'felder'; v_beds jsonb := p_loesung->'bedingungen'; v_f jsonb; v_b jsonb; v_r jsonb;
  v_namen text[] := '{}'; v_name text; i int; k int; n int; mn numeric; mx numeric;
begin
  if jsonb_typeof(v_felder) is distinct from 'array' or jsonb_array_length(v_felder) not between 1 and 6 then return 'felder: 1 bis 6 Felder nötig'; end if;
  k := jsonb_array_length(v_felder);
  for i in 0 .. k - 1 loop
    v_f := v_felder->i;
    if jsonb_typeof(v_f) <> 'object' or coalesce(v_f->>'art', '') not in ('ganz', 'rational') or jsonb_typeof(v_f->'art') <> 'string' then return 'Feld ' || (i + 1) || ': art muss ganz oder rational sein'; end if;
    mn := -999999; mx := 999999;
    if v_f ? 'min' then
      if jsonb_typeof(v_f->'min') <> 'number' or (v_f->>'min')::numeric <> trunc((v_f->>'min')::numeric) then return 'Feld ' || (i + 1) || ': min/max müssen ganze Zahlen sein'; end if;
      mn := (v_f->>'min')::numeric;
    end if;
    if v_f ? 'max' then
      if jsonb_typeof(v_f->'max') <> 'number' or (v_f->>'max')::numeric <> trunc((v_f->>'max')::numeric) then return 'Feld ' || (i + 1) || ': min/max müssen ganze Zahlen sein'; end if;
      mx := (v_f->>'max')::numeric;
    end if;
    if not (-999999 <= mn and mn <= mx and mx <= 999999) then return 'Feld ' || (i + 1) || ': min/max außerhalb der Grenzen'; end if;
  end loop;
  if jsonb_typeof(v_beds) is distinct from 'array' or jsonb_array_length(v_beds) not between 1 and 8 then return 'bedingungen: 1 bis 8 nötig'; end if;
  for i in 0 .. jsonb_array_length(v_beds) - 1 loop
    v_b := v_beds->i;
    v_name := case when jsonb_typeof(v_b) = 'object' and jsonb_typeof(v_b->'name') = 'string' then nullif(v_b->>'name', '') end;
    if v_name is null or v_name = any (v_namen) then return 'Bedingung ohne eigenen Namen (nichtleerer Text)'; end if;
    v_namen := v_namen || v_name;
    if v_b ? 'hinweis' and jsonb_typeof(v_b->'hinweis') <> 'string' then return v_name || ': hinweis muss Text sein'; end if;
    begin
      v_r := schule.bed_baum(v_b->'pruefe', k, 1);
      if v_r->>'t' <> 'wahr' then return v_name || ': pruefe muss wahr oder falsch liefern'; end if;
      n := (v_r->>'n')::int;
      if position('{}' in coalesce(v_b->>'hinweis', '')) > 0 then
        v_r := schule.bed_baum(v_b->'zeige', k, 1);
        if v_r->>'t' <> 'zahl' then return v_name || ': zeige muss eine Zahl liefern'; end if;
        n := n + (v_r->>'n')::int;
      elsif v_b ? 'zeige' then return v_name || ': zeige ohne {} im hinweis';
      end if;
      if n > 60 then return v_name || ': mehr als 60 Knoten'; end if;
    exception when sqlstate 'BG003' then return v_name || ': ' || sqlerrm;
    end;
  end loop;
  if jsonb_typeof(p_loesung->'beispiel') is distinct from 'array' then return 'beispiel fehlt'; end if;
  v_r := schule.bed_bewerten(v_felder, v_beds, jsonb_build_object('werte', p_loesung->'beispiel'));
  if not ((v_r->>'format_ok')::boolean and coalesce((v_r->>'richtig')::boolean, false)) then return 'beispiel besteht nicht'; end if;
  return null;
end $function$
