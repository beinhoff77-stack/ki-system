-- UEB-S2H: Stand vor dem Einspielen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/ueb_s2h_einspielen.py.
-- Erwartet: je Funktion md5_prosrc = ALT (siehe ueb_s2h_einspielen.sql, Kopfzeilen); Hilfsfunktionen noch nicht vorhanden; fehlende_funktionen leer.
select jsonb_build_object(
  'funktionen', (select coalesce(jsonb_object_agg(f, jsonb_build_object('md5_prosrc', md5(p.prosrc), 'md5_funktionstext', md5(pg_get_functiondef(p.oid)))), '{}'::jsonb) from unnest(array['schule.ueb_s2_etappen(bigint)', 'schule.ueb_s2_schleifen(bigint)', 'schule.ueb_s1_r3(bigint)', 'schule.ueb_s1_wdh_tage(bigint)']) f join pg_proc p on p.oid = to_regprocedure(f)),
  'erwartet_alt', '{"ueb_s2_etappen": "2d86cd2074a3e9b50e7ff39d4af3f7f7", "ueb_s2_schleifen": "8b42f7d296698cfb21d0db9c1358f09d", "ueb_s1_r3": "84b996383696c81fe4ef6442aec00458", "ueb_s1_wdh_tage": "0286ace01690a5dc41f2454d189825ac"}',
  'fehlende_funktionen', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array['schule.ueb_s2_etappen(bigint)', 'schule.ueb_s2_schleifen(bigint)', 'schule.ueb_s1_r3(bigint)', 'schule.ueb_s1_wdh_tage(bigint)', 'schule.ueb_s2_karte(boolean, bigint)', 'schule.ueb_s1_karte(boolean, bigint)', 'api.schule_reise_karte(text, jsonb)', 'schule.versuch_wertung(schule.versuch)', 'schule.karte_ziel(bigint, text)', 'schule.ueb_s2_spruenge(bigint)', 'schule.ueb_s2_wdh_tage(bigint)', 'schule.thema_stufe(bigint, bigint)']) f where to_regprocedure(f) is null),
  'hilfsfunktionen_vorhanden', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array['schule.ueb_ganz(text)', 'schule.ueb_zaehler_zahl(jsonb)', 'schule.ueb_zeit(text)']) f where to_regprocedure(f) is not null),
  'kinder', (select count(*) from schule.lernender l where l.aktiv)
)::text ueb_s2h;
