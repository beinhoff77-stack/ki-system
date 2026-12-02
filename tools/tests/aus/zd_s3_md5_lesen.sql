-- ZD-S3: Stand live gegenlesen (reine SELECT-Abfrage, ändert nichts). Erzeugt von tools/tests/zd_s3_einspielen.py.
-- Vor dem Einspielen erwartet (ZD-S2): siehe Kopf von zd_s3_einspielen.sql („alt“); grund_*: keine Zeile.
select 'funktion' as art, p.oid::regprocedure::text as name, md5(p.prosrc) as md5
  from pg_proc p
 where p.oid in (to_regprocedure('schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)'), to_regprocedure('api.schule_ziel_setzen(text, jsonb)'), to_regprocedure('api.schule_ziel_vorschau(text, jsonb)'), to_regprocedure('api.schule_ziel_lesen(text, jsonb)'))
union all
select 'spalte', c.column_name, c.data_type from information_schema.columns c
 where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name in ('grund_tempo', 'grund_offen', 'grund_lerntage', 'grund_tag')
union all
select 'ziel', z.lernender_id::text, concat_ws(' ', z.start_tag, z.zieldatum, z.lerntage_woche, z.tempo_art) from schule.ziel z where z.status <> 'abgeloest'
 order by 1, 2;
