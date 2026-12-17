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
end $function$
