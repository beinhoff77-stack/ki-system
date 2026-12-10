CREATE OR REPLACE FUNCTION schule.cockpit_zahlendreher(p_antwort jsonb, p_loesung jsonb)
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  -- Zahlendreher: dieselben Ziffern (mindestens zwei) in anderer Reihenfolge als die Lösung
  select coalesce(length(x.a) >= 2 and x.a <> x.l
           and (select string_agg(c, '' order by c) from regexp_split_to_table(x.a, '') c) = (select string_agg(c, '' order by c) from regexp_split_to_table(x.l, '') c), false)
    from (select regexp_replace(coalesce(p_antwort->>'wert', case when jsonb_typeof(p_antwort) in ('string', 'number') then p_antwort #>> '{}' end, ''), '[^0-9]', '', 'g') a,
                 regexp_replace(coalesce(p_loesung->>'wert', case when jsonb_typeof(p_loesung) in ('string', 'number') then p_loesung #>> '{}' end, ''), '[^0-9]', '', 'g') l) x;
$function$;
