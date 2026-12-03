-- KIND-S1: Stand vor dem Einspielen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/kind_s1_einspielen.py.
-- Je geänderter Funktion: md5, wie oft der Anker und die neue Stelle vorkommen (vor dem Einspielen 1/0), Einstellungen. Je aktivem Kind (nur ID):
-- Ortstag heute, Zeitzone gesetzt?, Versuche/Lerntage der letzten 14 Ortstage (dieselbe Rechnung wie das neue Feld tage, hier ausgeschrieben),
-- gespeicherte Landungen, Flüge mit „Kann er“-Datum.
select jsonb_build_object(
  'api.schule_lernstand(text, jsonb)', (select jsonb_build_object('md5', md5(p.prosrc), 'anker', ((length(p.prosrc) - length(replace(p.prosrc, '''woche'', (select jsonb_build_object(''aufgaben'', count(*), ''richtig'', count(*) filter (where v.richtig), ''mit_tipp'', count(*) filter (where v.hilfe > 0))', ''))) / 152), 'neu', ((length(p.prosrc) - length(replace(p.prosrc, '''tage'', schule.kind_s1_tage(v_l, null), ''landungen'', schule.kind_s1_landungen(v_l), /* KIND-S1 */
    ''woche'', (select jsonb_build_object(''aufgaben'', count(*), ''richtig'', count(*) filter (where v.richtig), ''mit_tipp'', count(*) filter (where v.hilfe > 0))', ''))) / 254),
              'jit', p.proconfig) from pg_proc p where p.oid = to_regprocedure('api.schule_lernstand(text, jsonb)')),
  'schule.reise_karte(bigint)', (select jsonb_build_object('md5', md5(p.prosrc), 'anker', ((length(p.prosrc) - length(replace(p.prosrc, '''stempel'', v_stempel is not null, ''stempel_am'', v_stempel, ''golden'', v_golden,', ''))) / 78), 'neu', ((length(p.prosrc) - length(replace(p.prosrc, '''stempel'', v_stempel is not null, ''stempel_am'', v_stempel, ''golden'', v_golden, ''test_offen'', coalesce((v_stufe->>''test_offen'')::boolean, false), /* KIND-S1 */
        ''kann_schon_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''kann_schon_am'', ''wdh_gesetzt_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''wdh_gesetzt_am'',', ''))) / 314),
              'jit', p.proconfig) from pg_proc p where p.oid = to_regprocedure('schule.reise_karte(bigint)')),
  'kinder', (select coalesce(jsonb_agg(jsonb_build_object('id', l.id, 'zeitzone_gesetzt', l.zeitzone is not null, 'heute', schule.heute_tag(l.id),
       'versuche_14_ortstage', (select count(*) from schule.versuch v where v.lernender_id = l.id and schule.lern_datum(l.id, v.am) > schule.heute_tag(l.id) - 14),
       'lerntage_14', (select count(distinct lt.datum) from schule.lerntag lt where lt.lernender_id = l.id and lt.datum > schule.heute_tag(l.id) - 14),
       'lerntag_ohne_versuch_14', (select count(distinct lt.datum) from schule.lerntag lt where lt.lernender_id = l.id and lt.datum > schule.heute_tag(l.id) - 14
                                      and not exists (select 1 from schule.versuch v where v.lernender_id = l.id and schule.lern_datum(l.id, v.am) = lt.datum)),
       'versuchstage_ohne_lerntag_14', (select count(distinct schule.lern_datum(l.id, v.am)) from schule.versuch v where v.lernender_id = l.id
                                           and schule.lern_datum(l.id, v.am) > schule.heute_tag(l.id) - 14
                                           and not exists (select 1 from schule.lerntag lt where lt.lernender_id = l.id and lt.datum = schule.lern_datum(l.id, v.am))),
       'landungen_gespeichert', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and k.sitzt_am is not null),
       'fluege_mit_gesetzt_am', (select count(distinct k.einheit_id) from schule.karte_stand k where k.lernender_id = l.id and k.gesetzt_am is not null))
       order by l.id), '[]'::jsonb) from schule.lernender l where l.aktiv))::text kind_s1;
