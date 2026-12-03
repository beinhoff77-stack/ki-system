-- COCKPIT-S3: Gegenprüfen an der echten Datenbank – REINE SELECT-Abfrage, ändert nichts. Ein JSON.
-- Erzeugt von tools/tests/cockpit_s3_einspielen.py. Inhalt: md5 von schule.cockpit_lesen(bigint) (erwartet vorher 12ab7e2d22446b70baba35b1265f46bd, nachher 3d6dd3d3c2512b4c7b963f6cfad08eb4), beide Stellen,
-- Voraussetzungen, je aktivem Kind (nur IDs) die gespeicherten Landungen nach Art, Flüge im Cockpit ohne passende Einheit des Themas, Indizes auf schule.versuch,
-- und – nur wenn COCKPIT-S3 schon eingespielt ist – je Kind die Zahl der Etappen/Flüge mit neuen Feldern.
select jsonb_build_object(
  'cockpit_lesen', (select jsonb_build_object('md5', md5(p.prosrc), 'erwartet_vorher', md5(p.prosrc) = '12ab7e2d22446b70baba35b1265f46bd', 'erwartet_nachher', md5(p.prosrc) = '3d6dd3d3c2512b4c7b963f6cfad08eb4',
                                              'stelle1_alt', ((length(p.prosrc) - length(replace(p.prosrc, '                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt)))) j
           from ec where ec.bereich2 is not null),', ''))) / 181), 'stelle2_alt', ((length(p.prosrc) - length(replace(p.prosrc, 'from generate_series(1, 3) s),
                 ''etappen'', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id)))
               order by', ''))) / 213),
                                              'config', p.proconfig, 'eigentuemer', pg_get_userbyid(p.proowner))
                      from pg_proc p where p.oid = to_regprocedure('schule.cockpit_lesen(bigint)')),
  'voraussetzungen_fehlen', (select coalesce(jsonb_agg(x), '[]') from unnest(array['schule.cockpit_bearbeitungen(bigint, date)', 'schule.lern_datum(bigint, timestamp with time zone)', 'schule.karte_faellig(schule.karte_stand)', 'schule.karte_wdh_in(schule.karte_stand)', 'schule.thema_stufe(bigint, bigint)', 'schule.thema_einheit(bigint)', 'schule.kind_s1_flug_gesetzt(bigint, bigint)']) x where to_regprocedure(x) is null),
  'neu_vorhanden', jsonb_build_object('schule.cockpit_s3_etappe(bigint, bigint, text)', to_regprocedure('schule.cockpit_s3_etappe(bigint, bigint, text)') is not null, 'schule.cockpit_s3_flug(bigint, bigint, bigint)', to_regprocedure('schule.cockpit_s3_flug(bigint, bigint, bigint)') is not null),
  'kinder', (select coalesce(jsonb_object_agg(l.id, jsonb_build_object(
       'sitzt', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and k.sitzt_am is not null),
       'eigene', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and k.sitzt_am is not null and k.gesetzt_am is null
                    and k.landung_art is not null and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am),
       'gesetzt', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and k.sitzt_am is not null and k.gesetzt_am is not null),
       'eigene_mit_bordkarten', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and k.gesetzt_am is null and k.landung_art is not null
                    and (k.landung->>'am')::timestamptz = k.sitzt_am and coalesce(k.landung->>'bordkarten', '') ~ '^[0-9]+$'),
       'faellig', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and schule.karte_faellig(k)),
       'leere_testzeilen', (select count(*) from schule.versuch v where v.lernender_id = l.id and (coalesce(v.client_id, '') like 'srv:leer%' or (v.testsitzung_id is not null and v.antwort is null))),
       'testzeilen', (select count(*) from schule.versuch v where v.lernender_id = l.id and v.testsitzung_id is not null),
       'wdh_lerntage_null', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and (k.wdh_lerntage is null or k.wdh_ab is null)),
       'fluege_ohne_eigene_einheit', (select count(distinct k.einheit_id) from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id
                    where k.lernender_id = l.id and schule.thema_einheit(e.thema_id) is distinct from e.id),
       'cockpit_s3', case when to_regprocedure('schule.cockpit_s3_etappe(bigint, bigint, text)') is not null and md5((select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.cockpit_lesen(bigint)'))) = '3d6dd3d3c2512b4c7b963f6cfad08eb4'
                     then (select jsonb_build_object('fluege', count(distinct f->>'einheit_id'), 'etappen', count(e), 'ohne_stand', count(distinct f->>'einheit_id') filter (where f->'stand' = 'null'::jsonb))
                             from jsonb_array_elements(schule.cockpit_lesen(l.id)->'fluege') f left join lateral jsonb_array_elements(f->'etappen') e on true) end)
     order by l.id), '{}') from schule.lernender l where l.aktiv),
  'indizes_versuch', (select coalesce(jsonb_agg(i.indexdef order by i.indexname), '[]') from pg_indexes i where i.schemaname = 'schule' and i.tablename = 'versuch'))::text cockpit_s3;
