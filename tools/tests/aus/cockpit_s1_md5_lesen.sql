-- COCKPIT-S1: Stand live gegenlesen (reine SELECT-Abfrage). Erzeugt von tools/tests/cockpit_s1_einspielen.py. Vor dem Einspielen: keine Zeile.
select 'funktion' art, p.oid::regprocedure::text name, md5(p.prosrc) wert from pg_proc p
 where p.oid in (to_regprocedure('schule.cockpit_zahlendreher(jsonb, jsonb)'), to_regprocedure('schule.cockpit_fenster(bigint)'), to_regprocedure('schule.cockpit_bearbeitungen(bigint, date)'), to_regprocedure('schule.cockpit_ueblich(bigint, bigint, text, smallint)'), to_regprocedure('schule.cockpit_lesen(bigint)'), to_regprocedure('schule.cockpit_beobachten_setzen(bigint, bigint, text, boolean, text, text, bigint)'), to_regprocedure('api.schule_cockpit_lesen(text, jsonb)'), to_regprocedure('api.schule_cockpit_beobachten(text, jsonb)'))
union all select 'tabelle', c.relname, null from pg_class c where c.oid = to_regclass('schule.cockpit_beobachten')
union all select 'regel', r.schluessel, r.wert::text from schule.regel r where r.schluessel like 'cockpit\_%'
order by 1, 2;
