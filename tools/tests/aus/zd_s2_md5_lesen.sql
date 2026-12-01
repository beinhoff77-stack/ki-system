-- ZD-S2: Stand live gegenlesen (reine SELECT-Abfrage, ändert nichts). Erzeugt von tools/tests/zd_s2_einspielen.py.
-- Vor dem Einspielen erwartet (ZD-S1 Fassung 7): siehe Kopf von zd_s2_einspielen.sql („alt“); start_tag/start_offen/start_offen_am/start_umfang: keine Zeile.
select 'funktion' as art, p.oid::regprocedure::text as name, md5(p.prosrc) as md5
  from pg_proc p
 where p.oid in (to_regprocedure('schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)'), to_regprocedure('schule.ziel_pflegen(bigint, timestamp with time zone)'), to_regprocedure('api.schule_ziel_setzen(text, jsonb)'), to_regprocedure('api.schule_ziel_vorschau(text, jsonb)'), to_regprocedure('api.schule_ziel_lesen(text, jsonb)'))
union all
select 'spalte', c.column_name, c.data_type from information_schema.columns c
 where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name in ('start_tag', 'start_offen', 'start_offen_am', 'start_umfang')
 order by 1, 2;
