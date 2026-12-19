-- Sperre: einheit_abgleichen läuft nur noch über schule.einheit_abgleichen_geschuetzt (Drift-Prüfung davor). Ändert nur die Funktion einheit_abgleichen
-- (eine Zeile am Anfang). Erst NACH 20261219_abgleich_drift.sql und nach erfolgreichem Rauchtest einspielen. Rückweg: Zeile "abgleich_geprueft" aus der Funktion nehmen.
-- Erzeugt von tools/abgleich_sql.py --migration sperre. Nicht ausgeführt.

do $$
declare d text; alt text := E'begin\n  if p_fehlende not in';
  neu text := E'begin\n  if coalesce(current_setting(''schule.abgleich_geprueft'', true), '''') <> ''ja'' then raise exception ''einheit_abgleichen nur über einheit_abgleichen_geschuetzt (Drift-Prüfung)''; end if;\n  if p_fehlende not in';
begin
  d := pg_get_functiondef('schule.einheit_abgleichen(jsonb, text)'::regprocedure);
  if position('abgleich_geprueft' in d) > 0 then raise exception 'einheit_abgleichen ist schon gesperrt'; end if;
  if (length(d) - length(replace(d, alt, ''))) / length(alt) <> 1 then raise exception 'einheit_abgleichen: Anfang nicht gefunden'; end if;
  execute replace(d, alt, neu);
end $$;
