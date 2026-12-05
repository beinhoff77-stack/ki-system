-- UEB-S2: Stand vor dem Einspielen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/ueb_s2_einspielen.py.
-- Liefert md5(prosrc) und md5(pg_get_functiondef) der vier UEB-S1-Funktionen (erwartet: 58d9a5d3dbfa679c5bc918cf8d42b404 / 0286ace01690a5dc41f2454d189825ac / 84b996383696c81fe4ef6442aec00458 / ueb_s1_karte fc6697048a259ce84258827dc47b4426),
-- md5 der api.schule_reise_karte, fehlende Voraussetzungen, vorhandene ueb_s2-Funktionen, Zahl aktiver Kinder, Etappen mit Zählerdaten (wdh_fragen nicht leer).
select jsonb_build_object(
  'funktionen', (select coalesce(jsonb_object_agg(f, jsonb_build_object('md5_prosrc', md5(p.prosrc), 'md5_funktionstext', md5(pg_get_functiondef(p.oid)))), '{}'::jsonb)
                   from unnest(array['schule.ueb_s1_etappen(bigint)', 'schule.ueb_s1_wdh_tage(bigint)', 'schule.ueb_s1_r3(bigint)', 'schule.ueb_s1_karte(boolean, bigint)', 'api.schule_reise_karte(text, jsonb)']) f
                   join pg_proc p on p.oid = to_regprocedure(f)),
  'fehlende_funktionen', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array['api.schule_reise_karte(text, jsonb)', 'schule.reise_karte(bigint)', 'schule.karte_ziel(bigint, text)', 'schule.versuch_wertung(schule.versuch)', 'schule.thema_einheit(bigint)', 'schule.ist_leiter(text)', 'schule.karte_wdh_in(schule.karte_stand)', 'schule.ueb_s1_etappen(bigint)', 'schule.ueb_s1_wdh_tage(bigint)', 'schule.ueb_s1_r3(bigint)', 'schule.ueb_s1_karte(boolean, bigint)']) f where to_regprocedure(f) is null),
  'ueb_s2_vorhanden', (select coalesce(jsonb_agg(p.proname), '[]'::jsonb) from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname = 'schule' and p.proname like 'ueb\_s2\_%'),
  'kinder', (select count(*) from schule.lernender l where l.aktiv),
  'etappen_mit_zaehler', (select count(*) from schule.karte_stand k where k.wdh_fragen is distinct from '{}'::jsonb)
)::text ueb_s2;
