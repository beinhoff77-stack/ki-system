CREATE OR REPLACE FUNCTION schule.cockpit_ueblich(p_l bigint, p_e bigint, p_lz text, p_stufe smallint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- üblich = Median der ungestörten Messungen DES KINDES (1. Anlauf bzw. Testantwort, alle Zeiten): zuerst dieselbe Etappe und Stufe (ab 5 Messungen),
  -- sonst dieselbe Stufe über alle Etappen des Flugs (ab 5), sonst keine Angabe (keine Ampel). Knobel und Expedition zählen nicht.
  with m as (select a.variante_gruppe lz, v.dauer_ms from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
              where v.lernender_id = p_l and a.einheit_id = p_e and least(greatest(coalesce(a.stufe, 2), 1), 3) = p_stufe and v.dauer_ms is not null
                and not coalesce(v.dauer_unterbrochen, false) and coalesce(v.anlauf, 1) <> 2 and a.pool in ('uebung', 'test', 'korrektur', 'sicherung')
                and coalesce(a.typ, '') <> 'knobel'),
  e as (select count(*) n, percentile_cont(0.5) within group (order by m.dauer_ms) md from m where m.lz = p_lz),
  f as (select count(*) n, percentile_cont(0.5) within group (order by m.dauer_ms) md from m)
  select case when e.n >= 5 then jsonb_build_object('ms', round(e.md)::int, 'basis', 'etappe', 'messungen', e.n)
              when f.n >= 5 then jsonb_build_object('ms', round(f.md)::int, 'basis', 'flug', 'messungen', f.n) end
    from e, f;
$function$
