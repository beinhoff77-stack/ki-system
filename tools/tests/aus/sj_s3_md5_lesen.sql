-- SJ-S3: live gültige md5 der Funktionskörper gegenlesen (reine SELECT-Abfrage, ändert nichts).
-- Erwartet VOR dem Einspielen: schuljahr_stand(bigint) = f65ea53a8b5dfb2a96cb6fd30ed5fb31, schuljahr_fluege(bigint) = bcbc2a453fb4d5c66f1552b01d211642;
-- schuljahr_fluege_alle und schuljahr_gruppe: keine Zeile. Nach dem Einspielen: Werte wie im Kopf von sj_s3_einspielen.sql.
select p.oid::regprocedure as funktion, md5(p.prosrc) as md5, length(p.prosrc) as laenge
  from pg_proc p
 where p.oid in (to_regprocedure('schule.schuljahr_stand(bigint)'), to_regprocedure('schule.schuljahr_fluege(bigint)'),
                 to_regprocedure('schule.schuljahr_fluege_alle(bigint, boolean)'), to_regprocedure('schule.schuljahr_gruppe(bigint, text)'))
 order by 1;
