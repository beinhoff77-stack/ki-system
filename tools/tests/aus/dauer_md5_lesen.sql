-- DAUER-S: Stand live gegenlesen (reine SELECT-Abfrage, ändert nichts). Erzeugt von tools/tests/dauer_einspielen.py.
-- Vor dem Einspielen erwartet: keine Zeile.
select 'funktion' art, p.oid::regprocedure::text name, md5(p.prosrc) wert from pg_proc p where p.oid = to_regprocedure('schule.versuch_dauer_merken()')
union all select 'spalte', c.column_name, c.data_type from information_schema.columns c
 where c.table_schema = 'schule' and c.table_name = 'versuch' and c.column_name in ('dauer_ms', 'dauer_unterbrochen')
union all select 'trigger', t.tgname, t.tgfoid::regprocedure::text from pg_trigger t where t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_dauer'
order by 1, 2;
