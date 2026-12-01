-- ZD-S1: md5 der berührten Funktionen live gegenlesen (reine SELECT-Abfrage, ändert nichts). Erzeugt von tools/tests/zd_s1_einspielen.py.
-- Vor dem Einspielen: schuljahr_stand / schuljahr_fluege_alle = SJ-S3 Fassung 2; neue ziel-Funktionen keine Zeile; schule_konto / schule_uebersicht:
-- anker_sj_s = 1, zd_s1 = false. Nach dem Einspielen: zd_s1 = true, md5 wie in der Schlussmeldung des Pakets.
select p.oid::regprocedure as funktion, md5(p.prosrc) as md5, length(p.prosrc) as laenge,
       (length(p.prosrc) - length(replace(p.prosrc, 'schule.schuljahr_stand(', ''))) / length('schule.schuljahr_stand(') as anker_sj_s,
       position('ZD-S1' in p.prosrc) > 0 as zd_s1
  from pg_proc p
 where p.oid in (to_regprocedure('schule.schuljahr_stand(bigint)'), to_regprocedure('schule.schuljahr_fluege_alle(bigint, boolean)'),
                 to_regprocedure('api.schule_konto(text, jsonb)'), to_regprocedure('api.schule_uebersicht(text, jsonb)'),
                 to_regprocedure('schule.ziel_rechnen(bigint)'), to_regprocedure('schule.ziel_abruf(bigint, timestamp with time zone, text)'),
                 to_regprocedure('api.schule_ziel_setzen(text, jsonb)'), to_regprocedure('api.schule_ziel_lesen(text, jsonb)'),
                 to_regprocedure('api.schule_ziel_abloesen(text, jsonb)'), to_regprocedure('api.schule_ziel_vorschau(text, jsonb)'),
                 to_regprocedure('schule.ziel_eingabe(bigint, jsonb, schule.ziel, date)'), to_regprocedure('schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)'),
                 to_regprocedure('schule.ziel_pflegen(bigint, timestamp with time zone)'), to_regprocedure('api.schule_ziel_pflegen(text, jsonb)'),
                 to_regprocedure('schule.ziel_freie_tage(date, date, datemultirange)'), to_regprocedure('schule.ziel_nter_freier_tag(date, integer, datemultirange, date)'))
 order by 1;
