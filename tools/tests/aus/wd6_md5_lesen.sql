-- WD-6: Stand live gegenlesen (reine SELECT-Abfrage, ändert nichts). Erzeugt von tools/tests/wd6_einspielen.py.
-- Vor dem Einspielen erwartet: md5 „alt“ laut Kopf von wd6_einspielen.sql; misch_takt, versuch_test_wdh, Trigger und neue Regeln: keine Zeile.
select 'funktion' as art, p.oid::regprocedure::text as name, md5(p.prosrc) as wert
  from pg_proc p
 where p.oid in (to_regprocedure('schule.mischkarten_waehlen(bigint, bigint, integer)'), to_regprocedure('schule.mischkarten(bigint, bigint, integer)'), to_regprocedure('schule.karte_wdh_ereignis()'), to_regprocedure('schule.misch_takt(bigint)'), to_regprocedure('schule.versuch_test_wdh()'))
union all
select 'trigger', t.tgname, t.tgfoid::regprocedure::text || ' ' || t.tgenabled from pg_trigger t
 where t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_test_wdh'
union all
select 'regel', r.schluessel, r.wert::text from schule.regel r
 where r.schluessel in ('misch_jede', 'misch_jede_bis_kl6', 'misch_ab_gelandet', 'wdh_runde_max', 'wdh_runde_max_bis_kl6', 'misch_jede_stau', 'misch_stau_ab', 'misch_ab_stau', 'wdh_test_arten', 'wdh_erlass_direkt', 'wdh_erlass_sauber', 'wdh_spruenge_max', 'wdh_erlass_sterne')
 order by 1, 2;
