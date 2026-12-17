-- Abschrift der drei Bewertungsfunktionen der echten Datenbank (per SELECT pg_get_functiondef gelesen am 17.12.2026), für den lokalen Nachbau.
-- Einzige Abweichung vom Quelltext: die Leerzeichen-Klasse [\s<geschütztes><schmales geschütztes Leerzeichen>] ist als [\s  ] geschrieben (gleiche Wirkung). schule.bed_bewerten ist ein Platzhalter (wird für diese Aufgaben nie gerufen).
create function schule.bed_bewerten(f jsonb, b jsonb, a jsonb) returns jsonb language sql as $$ select '{}'::jsonb $$;
CREATE OR REPLACE FUNCTION schule.antwort_bewerten(p_aufgabe schule.aufgabe, p_antwort jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 IMMUTABLE
 SET search_path TO ''
AS $function$
declare s text; e text; n int; v numeric; w numeric; tol numeric; i int; v_soll jsonb; v_ok boolean := true; v_grund text;
  v_ant numeric[] := '{}'; v_sol numeric[] := '{}';
begin
  if p_aufgabe.antworttyp = 'bedingung' then
    return schule.bed_bewerten(p_aufgabe.frage->'felder', p_aufgabe.loesung->'bedingungen', p_antwort);
  end if;
  if p_aufgabe.antworttyp = 'luecken' then
    v_soll := p_aufgabe.loesung->'werte';
    if jsonb_typeof(p_antwort->'werte') is distinct from 'array' or jsonb_array_length(p_antwort->'werte') <> jsonb_array_length(v_soll) then
      return jsonb_build_object('format_ok', false, 'hinweis', 'Bitte fülle alle Felder aus.');
    end if;
    for i in 0 .. jsonb_array_length(v_soll) - 1 loop
      s := regexp_replace(coalesce(p_antwort->'werte'->>i, ''), '[\s  ]', '', 'g');
      s := replace(replace(s, '−', '-'), '–', '-');
      if left(s, 1) = '+' then s := substr(s, 2); end if;
      if s = '' then return jsonb_build_object('format_ok', false, 'hinweis', 'Bitte fülle alle Felder aus. Fehlt ein Glied, trage 0 ein.'); end if;
      if position('.' in s) > 0 or position(',' in s) > 0 then
        return jsonb_build_object('format_ok', false, 'hinweis', 'In jedes Feld gehört eine ganze Zahl mit Vorzeichen, zum Beispiel −3.');
      end if;
      if s !~ '^-?\d+$' then return jsonb_build_object('format_ok', false, 'hinweis', 'In jedes Feld gehört eine ganze Zahl mit Vorzeichen, zum Beispiel −3.'); end if;
      if s::numeric <> (v_soll->>i)::numeric then v_ok := false; end if;
      v_ant := v_ant || s::numeric; v_sol := v_sol || (v_soll->>i)::numeric;
    end loop;
    if v_ok then return jsonb_build_object('format_ok', true, 'richtig', true); end if;
    if (select array_agg(x order by x) from unnest(v_ant) x) = (select array_agg(x order by x) from unnest(v_sol) x) then v_grund := 'vertauscht';
    elsif (select bool_and(abs(a.x) = abs(b.x)) from unnest(v_ant) with ordinality a(x, o) join unnest(v_sol) with ordinality b(x, o) using (o)) then v_grund := 'vorzeichen';
    end if;
    return jsonb_strip_nulls(jsonb_build_object('format_ok', true, 'richtig', false, 'grund', v_grund));
  end if;

  if p_aufgabe.antworttyp in ('auswahl','markierung') then
    if coalesce(p_antwort->>'index','') !~ '^\d+$' then
      return jsonb_build_object('format_ok', false, 'hinweis', 'Bitte wähle eine Antwort aus.');
    end if;
    n := (p_antwort->>'index')::int;
    if p_aufgabe.antworttyp = 'auswahl' and n >= jsonb_array_length(p_aufgabe.antworten) then
      return jsonb_build_object('format_ok', false, 'hinweis', 'Bitte wähle eine Antwort aus.');
    end if;
    if p_aufgabe.antworttyp = 'markierung' and n > coalesce((p_aufgabe.frage->'grafik'->>'abschnitte')::int, 0) then
      return jsonb_build_object('format_ok', false, 'hinweis', 'Bitte tippe eine Markierung an.');
    end if;
    return jsonb_build_object('format_ok', true, 'richtig', n = (p_aufgabe.loesung->>'index')::int);
  end if;

  s := regexp_replace(coalesce(p_antwort->>'wert',''), '[\s  ]', '', 'g');
  if s = '' then
    return jsonb_build_object('format_ok', false, 'hinweis', 'Bitte gib eine Antwort ein.');
  end if;
  if p_aufgabe.antworttyp = 'text' then
    return jsonb_build_object('format_ok', true, 'richtig', upper(s) = upper(p_aufgabe.loesung->>'text'));
  end if;
  if position('.' in s) > 0 then
    return jsonb_build_object('format_ok', false, 'hinweis', 'Bitte schreibe Dezimalzahlen mit Komma und Tausender mit Leerzeichen, zum Beispiel 4,5 oder 1 200.');
  end if;
  e := p_aufgabe.loesung->>'einheit';
  if e = '€' and position('%' in s) > 0 then return jsonb_build_object('format_ok', true, 'richtig', false, 'grund', 'falsche_einheit'); end if;
  if e = '%' and position('€' in s) > 0 then return jsonb_build_object('format_ok', true, 'richtig', false, 'grund', 'falsche_einheit'); end if;
  if e is not null then s := replace(s, e, ''); end if;
  s := replace(replace(s, '−', '-'), ',', '.');
  if s !~ '^-?\d+(\.\d+)?$' then
    return jsonb_build_object('format_ok', false, 'hinweis', 'Bitte gib nur die Zahl ein.');
  end if;
  v := s::numeric; w := (p_aufgabe.loesung->>'wert')::numeric;
  tol := greatest(1e-9, coalesce((p_aufgabe.loesung->>'toleranz')::numeric, 0));
  if abs(v - w) <= tol then return jsonb_build_object('format_ok', true, 'richtig', true); end if;
  if abs(abs(v) - abs(w)) <= tol then v_grund := 'vorzeichen';
  elsif v <> 0 and w <> 0 and (v / w) in (10, 100, 1000, 0.1, 0.01, 0.001) then v_grund := 'komma';
  elsif (w <> 0 and abs(v - w) <= abs(w) * 0.01) or (scale(v) < scale(w) and round(w, scale(v)) = v) then v_grund := 'gerundet';
  end if;
  return jsonb_strip_nulls(jsonb_build_object('format_ok', true, 'richtig', false, 'grund', v_grund));
end $function$;
CREATE OR REPLACE FUNCTION schule.fehlbild_finden(a schule.aufgabe, p_antwort jsonb)
 RETURNS smallint
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare s text; e text; v numeric; tol numeric; i int; n int := 0; v_nr smallint; v_soll jsonb;
begin
  if a.id is null or jsonb_typeof(p_antwort) is distinct from 'object' then return null; end if;
  if not exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id) then return null; end if;
  if a.antworttyp in ('auswahl', 'markierung') then
    if coalesce(p_antwort->>'index', '') !~ '^\d{1,4}$' or (p_antwort->>'index')::int = (a.loesung->>'index')::int then return null; end if;
    select min(f.nr), count(*) into v_nr, n from schule.aufgabe_fehlbild f
     where f.aufgabe_id = a.id and f.art = 'index' and f.wert::int = (p_antwort->>'index')::int;
  elsif a.antworttyp = 'luecken' then
    v_soll := a.loesung->'werte';
    if jsonb_typeof(p_antwort->'werte') is distinct from 'array' or jsonb_typeof(v_soll) is distinct from 'array'
       or jsonb_array_length(p_antwort->'werte') <> jsonb_array_length(v_soll) then return null; end if;
    for i in 0 .. jsonb_array_length(v_soll) - 1 loop
      s := replace(replace(regexp_replace(coalesce(p_antwort->'werte'->>i, ''), '[\s  ]', '', 'g'), '−', '-'), '–', '-');
      if left(s, 1) = '+' then s := substr(s, 2); end if;
      if s !~ '^-?\d{1,15}$' then return null; end if;
      if s::numeric <> (v_soll->>i)::numeric then   -- erste falsche Lücke: nur sie zählt
        select min(f.nr), count(*) into v_nr, n from schule.aufgabe_fehlbild f
         where f.aufgabe_id = a.id and f.art = 'luecke' and f.luecke = i + 1 and f.wert::numeric = s::numeric;
        exit;
      end if;
    end loop;
  elsif a.antworttyp = 'text' then
    s := upper(regexp_replace(coalesce(p_antwort->>'wert', ''), '[\s  ]', '', 'g'));
    if s = '' or s = upper(a.loesung->>'text') then return null; end if;
    select min(f.nr), count(*) into v_nr, n from schule.aufgabe_fehlbild f
     where f.aufgabe_id = a.id and f.art = 'text' and upper(regexp_replace(f.wert, '[\s  ]', '', 'g')) = s;
  elsif a.antworttyp = 'zahl' then
    s := regexp_replace(coalesce(p_antwort->>'wert', ''), '[\s  ]', '', 'g');
    if s = '' or position('.' in s) > 0 then return null; end if;
    e := a.loesung->>'einheit';
    if e is not null then s := replace(s, e, ''); end if;
    s := replace(replace(s, '−', '-'), ',', '.');
    if s !~ '^-?\d{1,15}(\.\d{1,15})?$' then return null; end if;
    v := s::numeric;
    tol := greatest(1e-9, coalesce((a.loesung->>'toleranz')::numeric, 0));
    if abs(v - (a.loesung->>'wert')::numeric) <= tol then return null; end if;
    select min(f.nr), count(*) into v_nr, n from schule.aufgabe_fehlbild f
     where f.aufgabe_id = a.id and f.art = 'zahl' and abs(f.wert::numeric - v) <= tol;
  end if;
  return case when n = 1 then v_nr end;
exception when others then
  return null;   -- die Bewertung darf an der Fehlbild-Suche nie scheitern
end $function$;
CREATE OR REPLACE FUNCTION schule.fehlbild_probeantwort(a schule.aufgabe, p_art text, p_luecke integer, p_wert text)
 RETURNS jsonb
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select case p_art
    when 'index' then jsonb_build_object('index', p_wert::int)
    when 'text' then jsonb_build_object('wert', p_wert)
    when 'zahl' then jsonb_build_object('wert', replace(p_wert, '.', ','))
    when 'luecke' then jsonb_build_object('werte', (select jsonb_agg(case when o = p_luecke then to_jsonb(p_wert::numeric) else x end order by o)
                                                     from jsonb_array_elements(a.loesung->'werte') with ordinality t(x, o)))
  end;
$function$;
