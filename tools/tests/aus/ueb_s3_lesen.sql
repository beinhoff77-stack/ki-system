-- UEB-S3: Stand vor dem Einspielen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/ueb_s3_einspielen.py.
-- Erwartet: ueb_s2_karte md5_prosrc 01baa1452615f2fe81d0d07d087f1fee (md5_funktionstext 14411503b458862d535b2325cb9afdb3); ueb_s3_arten noch nicht vorhanden; fehlende_funktionen leer.
select jsonb_build_object(
  'funktionen', (select coalesce(jsonb_object_agg(f, jsonb_build_object('md5_prosrc', md5(p.prosrc), 'md5_funktionstext', md5(pg_get_functiondef(p.oid)))), '{}'::jsonb)
                   from unnest(array['schule.ueb_s2_karte(boolean, bigint)', 'api.schule_reise_karte(text, jsonb)']) f join pg_proc p on p.oid = to_regprocedure(f)),
  'fehlende_funktionen', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array['schule.ueb_s2_karte(boolean, bigint)', 'schule.ueb_s1_karte(boolean, bigint)', 'schule.reise_karte(bigint)', 'api.schule_reise_karte(text, jsonb)']) f where to_regprocedure(f) is null),
  'ueb_s3_vorhanden', (select coalesce(jsonb_agg(p.proname), '[]'::jsonb) from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname = 'schule' and p.proname like 'ueb\_s3\_%'),
  'kinder', (select count(*) from schule.lernender l where l.aktiv)
)::text ueb_s3;
