-- WDH-R2 RÜCKNAHME der Regel OHNE Funktionswechsel: Schalter wdh_rueckfall = 1 (alte Regel: die Stufe sinkt nach dem ersten Fehler um eins).
-- Erzeugt von tools/tests/wdh_r2_einspielen.py. Bleibt (kein DROP): Spalte wdh_fragen, Funktion/Trigger karte_wdh_zaehler, die geänderte karte_buchen (mit Schalter).
-- Zähler stoppen: zusätzlich wdh_fragen_zaehlen = 0 (hier nicht gesetzt: die Zahlen sind harmlos und für die Anzeige nützlich).
-- Zweitlauf: nichts mehr zu tun. Eine do-Anweisung, lock_timeout 3 s.
do $wr2r$
declare v_alt text; n int;
begin
  perform set_config('lock_timeout', '3s', true);
  if not exists (select 1 from schule.regel where schluessel = 'wdh_rueckfall') then raise exception 'WDH-R2 RÜCKNAHME ABBRUCH – nichts geändert: WDH-R2 ist nicht eingespielt (Regel fehlt)'; end if;
  v_alt := (select wert #>> '{}' from schule.regel where schluessel = 'wdh_rueckfall');
  update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_rueckfall' and wert is distinct from '1'::jsonb;
  get diagnostics n = row_count;
  raise notice 'WDH-R2 RÜCKNAHME wdh_rueckfall % -> 1 (%): neue Fehler senken die Stufe wieder um eins', v_alt, case when n = 0 then 'war schon zurückgenommen' else 'gesetzt' end;
end $wr2r$;
