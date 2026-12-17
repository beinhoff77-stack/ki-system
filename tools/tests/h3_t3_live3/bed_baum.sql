CREATE OR REPLACE FUNCTION schule.bed_baum(p_baum jsonb, p_felder integer, p_tiefe integer)
 RETURNS jsonb
 LANGUAGE plpgsql
 IMMUTABLE
 SET search_path TO ''
AS $function$
declare t text := jsonb_typeof(p_baum); s text; op text; c int; lo int; hi int; soll text; erg text; n int := 1; r jsonb; z numeric; m text[]; i int;
begin
  if p_tiefe > 8 then raise exception 'Baum zu tief' using errcode = 'BG003'; end if;
  if t = 'number' then
    z := (p_baum#>>'{}')::numeric;
    if z <> trunc(z) or abs(z) > 999999 then raise exception 'Konstante muss eine ganze Zahl bis 999 999 sein' using errcode = 'BG003'; end if;
    return jsonb_build_object('n', 1, 't', 'zahl');
  elsif t = 'string' then
    s := p_baum#>>'{}';
    if s = '$alle' then return jsonb_build_object('n', 1, 't', 'liste'); end if;
    if s ~ '^\$[1-6]$' then
      if substr(s, 2)::int > p_felder then raise exception '%: so viele Felder gibt es nicht', s using errcode = 'BG003'; end if;
      return jsonb_build_object('n', 1, 't', 'zahl');
    end if;
    if s ~ '^[+-]?[0-9]{1,6}(,[0-9]{1,3})?$' then return jsonb_build_object('n', 1, 't', 'zahl'); end if;
    m := regexp_match(s, '^([+-]?[0-9]{1,6})/([0-9]{1,6})$');
    if m is not null and m[2]::numeric <> 0 then return jsonb_build_object('n', 1, 't', 'zahl'); end if;
    raise exception 'unbekannter Name' using errcode = 'BG003';
  elsif t is distinct from 'array' or jsonb_array_length(p_baum) = 0 or jsonb_typeof(p_baum->0) <> 'string' then
    raise exception 'nicht erlaubt' using errcode = 'BG003';
  end if;
  op := p_baum->>0; c := jsonb_array_length(p_baum) - 1;
  if op in ('+', '*') then lo := 2; hi := 6; soll := 'zahl'; erg := 'zahl';
  elsif op in ('-', '/', 'hoch') then lo := 2; hi := 2; soll := 'zahl'; erg := 'zahl';
  elsif op in ('neg', 'betrag') then lo := 1; hi := 1; soll := 'zahl'; erg := 'zahl';
  elsif op = 'liste' then lo := 1; hi := 6; soll := 'zahl'; erg := 'liste';
  elsif op in ('summe','produkt','min','max','median','mittelwert','anzahl','anzahl_positiv','anzahl_negativ') then lo := 1; hi := 1; soll := 'liste'; erg := 'zahl';
  elsif op = 'verschieden' then lo := 1; hi := 1; soll := 'liste'; erg := 'wahr';
  elsif op = 'ganzzahlig' then lo := 1; hi := 1; soll := 'zahl'; erg := 'wahr';
  elsif op in ('teilbar', '=', '!=', '<', '<=', '>', '>=') then lo := 2; hi := 2; soll := 'zahl'; erg := 'wahr';
  elsif op in ('und', 'oder') then lo := 2; hi := 6; soll := 'wahr'; erg := 'wahr';
  elsif op = 'nicht' then lo := 1; hi := 1; soll := 'wahr'; erg := 'wahr';
  else raise exception 'unbekannte Operation' using errcode = 'BG003';
  end if;
  if c < lo or c > hi then raise exception '%: falsche Zahl von Argumenten', op using errcode = 'BG003'; end if;
  for i in 1 .. c loop
    r := schule.bed_baum(p_baum->i, p_felder, p_tiefe + 1);
    if r->>'t' <> soll then raise exception '%: Operand muss % sein', op, soll using errcode = 'BG003'; end if;
    n := n + (r->>'n')::int;
  end loop;
  return jsonb_build_object('n', n, 't', erg);
end $function$
