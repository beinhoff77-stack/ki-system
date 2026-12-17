CREATE OR REPLACE FUNCTION schule.cockpit_lesen(p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
declare v_von date := schule.cockpit_fenster(p_l); v_erg jsonb;
  v_schwelle int := schule.wd_regel('cockpit_fehler', 2); v_lt int := schule.wd_regel('cockpit_lerntage', 10);
begin
  with b as (select * from schule.cockpit_bearbeitungen(p_l, v_von)),
  -- COCKPIT-S2: letzter „Besprochen“-Vermerk je Etappe (mit Nachprüfung) und Etappen der offenen Besprechung; Fehler bis „Besprochen“ sind erledigt
  bs as (select * from schule.cockpit_besprochen_stand(p_l)),
  ib as (select x.besprechung_id, x.einheit_id, x.lernziel from schule.cockpit_besprechung_etappe x join schule.cockpit_besprechung y on y.id = x.besprechung_id
          where y.lernender_id = p_l and y.abgelegt_am is null and x.entfernt_am is null and x.besprochen_am is null),
  -- nach bestandener Nachprüfung gilt für spätere Fehler (nach der entscheidenden Antwort) wieder die normale Eingangsregel
  be as (select b.* from b left join bs on bs.einheit_id = b.einheit_id and bs.lernziel = b.lernziel
          where bs.besprochen_am is null or b.am > case when bs.np->>'status' = 'bestanden' then (bs.np->>'entschieden_am')::timestamptz else bs.besprochen_am end),
  bo as (select x.* from schule.cockpit_beobachten x where x.lernender_id = p_l and x.zurueck_am is null),
  -- je Etappe (im Fenster bearbeitet oder beobachtet)
  ep as (select b.einheit_id, b.lernziel lz from be b union select bo.einheit_id, bo.lernziel from bo
         union select bs.einheit_id, bs.lernziel from bs where bs.np->>'status' <> 'bestanden' union select ib.einheit_id, ib.lernziel from ib),
  ea as (select ep.einheit_id, ep.lz,
                (select count(*) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) bearbeitet,
                (select count(*) filter (where b.falsch) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) falsch,
                (select coalesce(sum(b.gewicht) filter (where b.falsch), 0) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) gewicht,
                (select count(*) filter (where b.selbst_berichtigt) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) selbst,
                (select max(b.am) filter (where b.falsch) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) letzter_fehler,
                exists (select 1 from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz and b.falsch group by b.aufgabe_id having count(distinct b.tag) >= 2) gleiche_aufgabe,
                (select jsonb_build_object('id', bo.id, 'am', bo.am, 'von', bo.von) from bo where bo.einheit_id = ep.einheit_id and bo.lernziel = ep.lz) beob,
                (select to_jsonb(bs) from bs where bs.einheit_id = ep.einheit_id and bs.lernziel = ep.lz) bsp,
                (select ib.besprechung_id from ib where ib.einheit_id = ep.einheit_id and ib.lernziel = ep.lz) ib_id
           from ep),
  eb as (select ea.*,
                array_remove(array[case when ea.gewicht >= v_schwelle then 'fehler' end,   -- Regel cockpit_fehler (Standard 2)
                                   case when ea.gleiche_aufgabe then 'gleiche_aufgabe' end], null) gruende,
                coalesce(ea.beob is not null and ea.letzter_fehler > (ea.beob->>'am')::timestamptz, false) neu_nach_beob
           from ea),
  -- COCKPIT-S2: Besprochen (neuer als ein Beobachten-Vermerk) geht vor, solange die Nachprüfung nicht bestanden ist: nicht bestanden (2 von 3 falsch)
  -- -> wieder da (oben); laufend -> unten mit Nachprüfung, auch bei einem einzelnen neuen Fehler; bestanden -> normale Eingangsregel für spätere Fehler,
  -- ohne solche nicht mehr gezeigt (Verlauf bleibt gespeichert). Etappe in der offenen Besprechung: Zustand in_besprechung.
  ed as (select eb.*, eb.bsp is not null and (eb.beob is null or (eb.beob->>'am')::timestamptz < (eb.bsp->>'besprochen_am')::timestamptz)
                      and eb.bsp->'np'->>'status' <> 'bestanden' mit_bsp
           from eb),
  ec0 as (select eb.*,
                case when eb.mit_bsp then case when eb.bsp->'np'->>'status' = 'nicht_bestanden' then 'oben' else 'unten' end
                     when eb.beob is not null then case when eb.neu_nach_beob then 'oben' else 'unten' end
                     when cardinality(eb.gruende) > 0 then 'oben'
                     when eb.falsch > 0 or eb.selbst > 0 then 'unten' end bereich,
                case when eb.mit_bsp then case when eb.bsp->'np'->>'status' = 'nicht_bestanden' then 'wieder_da'
                                               when (eb.bsp->'np'->>'ueberfaellig')::boolean then 'nachpruefung_ueberfaellig'
                                               when (eb.bsp->'np'->>'gezaehlt')::int > 0 then 'nachpruefung' else 'besprochen' end
                     when eb.beob is not null and not eb.neu_nach_beob then 'beobachtet'
                     when eb.beob is not null then 'neu_nach_beobachten'
                     when cardinality(eb.gruende) > 0 then 'zu_besprechen'
                     when eb.falsch > 0 then 'einzelne_fehler'
                     when eb.selbst > 0 then 'nur_selbst_berichtigt' end zustand
           from ed eb),
  ec as (select ec0.*, case when ec0.ib_id is not null then coalesce(ec0.bereich, 'unten') else ec0.bereich end bereich2,
                case when ec0.ib_id is not null then 'in_besprechung' else ec0.zustand end zustand2 from ec0),
  ej as (select ec.einheit_id, ec.lz, ec.bereich2 bereich, ec.gewicht, ec.falsch,
                jsonb_strip_nulls(jsonb_build_object('lernziel', ec.lz,
                  'titel', (select q->>'titel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = ec.einheit_id and q->>'lernziel' = ec.lz limit 1),
                  'kann', (select x.kann from schule.einheit e join schule.etappe_text x on x.thema_id = e.thema_id and x.lernziel = ec.lz where e.id = ec.einheit_id),
                  'bereich', ec.bereich2, 'zustand', ec.zustand2, 'gruende', to_jsonb(ec.gruende),
                  'besprechung', case when ec.ib_id is not null then jsonb_build_object('id', ec.ib_id, 'zustand_vorher', ec.zustand) end,
                  'verlauf', case when ec.bsp is not null then jsonb_build_object('besprochen_anzahl', ec.bsp->'anzahl', 'besprochen_am', ec.bsp->'besprochen_am',
                                    'besprechung_id', ec.bsp->'besprechung_id', 'nachpruefung', ec.bsp->'np') end,
                  'beobachtet', ec.beob, 'falsch', ec.falsch, 'gewicht', ec.gewicht, 'bearbeitet', ec.bearbeitet, 'selbst_berichtigt', ec.selbst,
                  'stufen', (select jsonb_object_agg(s::text, jsonb_build_object(
                                 'falsch', (select count(*) from be b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.falsch and b.stufe = s),
                                 'bearbeitet', (select count(*) from be b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.stufe = s))) from generate_series(1, 3) s),
                  'fehler', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('versuch_id', b.versuch_id, 'am', b.am, 'tag', b.tag, 'stufe', b.stufe,
                                    'test', b.test_art, 'gewicht', b.gewicht, 'selbst_berichtigt', case when b.selbst_berichtigt then true end,
                                    'aufgabe', jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                                                  'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg),
                                    'antwort', b.antwort, 'erst_antwort', case when not b.selbst_berichtigt then b.erst_antwort end,
                                    'dauer_ms', case when not coalesce(b.dauer_unterbrochen, false) then b.dauer_ms end,
                                    'dauer_unterbrochen', case when b.dauer_unterbrochen then true end,
                                    'ueblich_ms', u.ms, 'ueblich_basis', u.basis,
                                    'ampel', case when b.dauer_ms is null or coalesce(b.dauer_unterbrochen, false) or u.ms is null or u.ms = 0 then null
                                                  when b.dauer_ms <= u.ms * 1.3 then 'gruen' when b.dauer_ms <= u.ms * 2.0 then 'gelb' else 'rot' end))
                                    order by b.am desc, b.versuch_id desc), '[]'::jsonb)
                               from be b join schule.aufgabe a on a.id = b.aufgabe_id
                               cross join lateral (select (x->>'ms')::int ms, x->>'basis' basis from schule.cockpit_ueblich(p_l, b.einheit_id, b.lernziel, b.stufe) x) u
                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt))))
                || schule.cockpit_s3_etappe(p_l, ec.einheit_id, ec.lz) j   -- COCKPIT-S3: Zusatzfelder je Etappe (auch Beobachten/Besprechung)
           from ec where ec.bereich2 is not null),
  -- je Flug (Einheit): Zahlen über den GANZEN Flug im Fenster, Etappen-Zahlen über den Katalog
  fl as (select b.einheit_id, count(*) bearbeitet, count(*) filter (where b.falsch) falsch from b group by b.einheit_id),
  ges as (select count(*) bearbeitet, count(*) filter (where b.falsch) falsch from b),
  fx as (select e.id einheit_id, e.thema_id, (select coalesce(t.unterthema, t.schluessel) from schule.thema t where t.id = e.thema_id) titel,
                jsonb_array_length(coalesce(e.inhalt->'etappen', '[]'::jsonb)) etappen_gesamt
           from schule.einheit e where e.id in (select ej.einheit_id from ej))
  select jsonb_build_object('ok', true, 'stand', 2, 'lernender_id', p_l,
    'besprechung', jsonb_build_object('offen', (select jsonb_build_object('id', y.id, 'angelegt_am', y.angelegt_am, 'von', y.von,
                       'etappen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = y.id and x.entfernt_am is null),
                       'besprochen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = y.id and x.entfernt_am is null and x.besprochen_am is not null))
                     from schule.cockpit_besprechung y where y.lernender_id = p_l and y.abgelegt_am is null),
                   'fruehere', (select count(*) from schule.cockpit_besprechung y where y.lernender_id = p_l and y.abgelegt_am is not null and y.aufgeloest_am is null)), 'heute', schule.heute_tag(p_l), 'fenster', jsonb_build_object('lerntage', v_lt, 'von', v_von),
    'regeln', jsonb_build_object('fehler', v_schwelle, 'lerntage', v_lt, 'flugtest_gewicht', 2,
                                 'ampel', jsonb_build_object('gelb_ab', 1.3, 'rot_ab', 2.0), 'ueblich_ab_messungen', 5,
                                 'ueblich_basis', jsonb_build_array('etappe', 'flug')),
    'zahlen', jsonb_build_object('oben', (select count(*) from ej where ej.bereich = 'oben'), 'unten', (select count(*) from ej where ej.bereich = 'unten')),
    'gesamt', (select jsonb_build_object('falsch', ges.falsch, 'bearbeitet', ges.bearbeitet) from ges),
    'fluege', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('einheit_id', fx.einheit_id, 'thema_id', fx.thema_id, 'titel', fx.titel,
                 'etappen_gesamt', fx.etappen_gesamt,
                 'etappen_oben', (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'oben'),
                 'etappen_unten', (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'unten'),
                 'etappen_ohne_fehler', greatest(fx.etappen_gesamt - (select count(*) from ej where ej.einheit_id = fx.einheit_id), 0),
                 'falsch', coalesce(fl.falsch, 0), 'bearbeitet', coalesce(fl.bearbeitet, 0),
                 'schnitt_ohne_flug', jsonb_build_object('falsch', ges.falsch - coalesce(fl.falsch, 0), 'bearbeitet', ges.bearbeitet - coalesce(fl.bearbeitet, 0)),
                 'stufen', (select jsonb_object_agg(s::text, jsonb_build_object(
                                'falsch', (select count(*) from b where b.einheit_id = fx.einheit_id and b.falsch and b.stufe = s),
                                'bearbeitet', (select count(*) from b where b.einheit_id = fx.einheit_id and b.stufe = s))) from generate_series(1, 3) s)))
                 || jsonb_build_object('etappen', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id),
                                       'stand', schule.cockpit_s3_flug(p_l, fx.einheit_id, fx.thema_id))   -- COCKPIT-S3: Stand des Flugs; Etappen mit null-Feldern
               order by (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'oben') desc, coalesce(fl.falsch, 0) desc, fx.einheit_id)
             from fx left join fl on fl.einheit_id = fx.einheit_id cross join ges), '[]'::jsonb))
    into v_erg;
  return v_erg;
end $function$
