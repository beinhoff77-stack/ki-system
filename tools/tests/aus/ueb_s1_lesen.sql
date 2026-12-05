-- UEB-S1: Stand vor dem Einspielen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/ueb_s1_einspielen.py.
-- Liefert md5(prosrc) und md5(pg_get_functiondef) von api.schule_reise_karte(text, jsonb) (--live-md5 erwartet md5(prosrc)), wie oft Anker und neue Stelle vorkommen (vor dem Einspielen 1/0),
-- fehlende Funktionen, Zahl aktiver Kinder, Zahl Runden und Etappen im Takt.
select jsonb_build_object(
  'api', (select jsonb_build_object('md5_prosrc', md5(p.prosrc), 'md5_funktionstext', md5(pg_get_functiondef(p.oid)), 'anker', ((length(p.prosrc) - length(replace(p.prosrc, 'schule.reise_karte(v_l);', ''))) / 24), 'neu', ((length(p.prosrc) - length(replace(p.prosrc, 'schule.ueb_s1_karte(schule.ist_leiter(p_schluessel), v_l); /* UEB-S1 */', ''))) / 71), 'jit', p.proconfig)
            from pg_proc p where p.oid = to_regprocedure('api.schule_reise_karte(text, jsonb)')),
  'fehlende_funktionen', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array['api.schule_reise_karte(text, jsonb)', 'schule.reise_karte(bigint)', 'schule.karte_faellig(schule.karte_stand)', 'schule.karte_wdh_in(schule.karte_stand)', 'schule.heute_tag(bigint)', 'schule.lern_datum(bigint, timestamp with time zone)', 'schule.wdh_runde_groesse(bigint, integer)', 'schule.wd_regel(text, integer)', 'schule.versuch_wertung(schule.versuch)', 'schule.thema_einheit(bigint)', 'schule.ist_leiter(text)']) f where to_regprocedure(f) is null),
  'kinder', (select count(*) from schule.lernender l where l.aktiv),
  'runden', (select count(*) from schule.wdh_runde), 'etappen_im_takt', (select count(*) from schule.karte_stand k where k.sitzt)
)::text ueb_s1;
