-- FT-A: Stand live gegenlesen (reine SELECT-Abfrage, ändert nichts). Erzeugt von tools/tests/fta_einspielen.py.
-- Vor dem Einspielen erwartet: test_starten_intern fd87f0545441a31dd83d309d8dc73867, test_bereit: keine Zeile.
select p.oid::regprocedure::text as name, md5(p.prosrc) as md5 from pg_proc p
 where p.oid in (to_regprocedure('schule.test_starten_intern(bigint, jsonb)'), to_regprocedure('schule.test_bereit(bigint, bigint)')) order by 1;
