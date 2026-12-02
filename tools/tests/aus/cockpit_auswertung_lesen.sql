-- COCKPIT: Auswertung der Eingangsregel an den echten Daten – REINE SELECT-Abfrage, ändert nichts, braucht das Cockpit-Paket NICHT (nur live vorhandene
-- Funktionen heute_tag, lern_datum, fehler_endgueltig_am). Erzeugt von tools/tests/cockpit_s1_einspielen.py. Je aktivem Kind vier JSON-Zeilen (nur lernender_id):
--   oben       Etappen „Zu besprechen“ nach der Hauptregel (2 gewichtete Fehler in 10 Lerntagen ODER dieselbe Aufgabe an zwei Tagen falsch; Flugtest/Nachtragstest
--              doppelt; selbst berichtigte, Zahlendreher, Knobel, Expedition nicht): Flug, Etappe (Titel wie in der App, dazu „kann“), Grund, Fehler gewichtet/
--              ungewichtet, Antworten, je Stufe [falsch, bearbeitet]
--   knapp      Etappen knapp darunter (genau 1 gewichteter Fehler, sonst nicht oben)
--   varianten  Zahl der Etappen oben: haupt; schwelle_3; fenster_20; selbst_mit (selbst berichtigte zählen als Fehler); fenster_20_selbst_mit
--   wegfall    Fehler im Fenster, die nicht zählen: zahlendreher, knobel, selbst_berichtigt, expedition
-- Ohne „Beobachten“ (gibt es erst mit dem Paket). Keine Aufgabentexte, keine Antworten der Kinder.
with k as (select l.id from schule.lernender l where l.aktiv),
f as (select k.id l, (select min(x.d) from (select t.datum d from schule.lerntag t where t.lernender_id = k.id and t.fach = 'Mathematik' and t.datum <= schule.heute_tag(k.id) order by t.datum desc limit 10) x) von10, (select min(x.d) from (select t.datum d from schule.lerntag t where t.lernender_id = k.id and t.fach = 'Mathematik' and t.datum <= schule.heute_tag(k.id) order by t.datum desc limit 20) x) von20 from k),
b0 as (
  select f.l, v.id, v.am, v.aufgabe_id, a.einheit_id, a.variante_gruppe lz, least(greatest(coalesce(a.stufe, 2), 1), 3) stufe, a.pool, coalesce(a.typ, '') typ, a.loesung,
         v.richtig, v.antwort, (select t.art from schule.testsitzung t where t.id = v.testsitzung_id) test_art, schule.fehler_endgueltig_am(v) end_am,
         n.richtig n_richtig, n.antwort n_antwort, n.id n_id, schule.lern_datum(f.l, v.am) tag, f.von10
    from f join schule.versuch v on v.lernender_id = f.l join schule.aufgabe a on a.id = v.aufgabe_id
    left join lateral (select n.id, n.richtig, n.antwort from schule.versuch n
                        where v.testsitzung_id is null and v.anlauf = 1 and not v.richtig   -- nur ein falscher 1. Anlauf mit zweiter Chance hat einen 2. Anlauf (Gegenprüfung 1359)
                          and schule.versuch_wertung(v) = 'ersetzt'   -- Gegenprüfung 1361: nur ein regulär ersetzter 1. Anlauf; festgeschrieben „falsch“ bleibt falsch
                          and n.lernender_id = v.lernender_id and n.aufgabe_id = v.aufgabe_id and n.testsitzung_id is null and n.anlauf = 2
                          and (n.am, n.id) > (v.am, v.id) and n.am <= v.am + interval '30 minutes'
                          and not exists (select 1 from schule.versuch m where m.lernender_id = v.lernender_id and m.aufgabe_id = v.aufgabe_id and m.testsitzung_id is null
                                            and (m.am, m.id) > (v.am, v.id) and (m.am, m.id) < (n.am, n.id))   -- direkt der nächste Versuch dieser Aufgabe: jeder 2. Anlauf höchstens einmal
                        order by n.am, n.id limit 1) n on true
   where f.von20 is not null and v.am >= f.von20::timestamp - interval '2 days' and schule.lern_datum(f.l, v.am) >= f.von20 and coalesce(v.anlauf, 1) <> 2),
b1 as (select b0.*, case when b0.n_id is not null then not coalesce(b0.n_richtig, false) else b0.end_am is not null and b0.end_am <= now() end roh,
              case when b0.n_id is not null and not coalesce(b0.n_richtig, false) then b0.n_antwort else b0.antwort end antw from b0),
b2 as (select b1.*, b1.pool in ('uebung', 'test', 'korrektur', 'sicherung') and b1.typ <> 'knobel' zaehlt, b1.roh and (select coalesce(length(x.a) >= 2 and x.a <> x.l
           and (select string_agg(c, '' order by c) from regexp_split_to_table(x.a, '') c) = (select string_agg(c, '' order by c) from regexp_split_to_table(x.l, '') c), false)
    from (select regexp_replace(coalesce(b1.antw->>'wert', case when jsonb_typeof(b1.antw) in ('string', 'number') then b1.antw #>> '{}' end, ''), '[^0-9]', '', 'g') a,
                 regexp_replace(coalesce(b1.loesung->>'wert', case when jsonb_typeof(b1.loesung) in ('string', 'number') then b1.loesung #>> '{}' end, ''), '[^0-9]', '', 'g') l) x) dreher,
              not b1.richtig and b1.n_id is not null and coalesce(b1.n_richtig, false) selbst, b1.tag >= b1.von10 in10,
              case when b1.test_art = 'blocktest' then 2 else 1 end gewicht from b1),
b as (select b2.*, b2.roh and not b2.dreher falsch from b2),
ga as (select b.l, b.einheit_id, b.lz, b.aufgabe_id,
              count(distinct b.tag) filter (where b.in10 and b.falsch) t10, count(distinct b.tag) filter (where b.falsch) t20,
              count(distinct b.tag) filter (where b.in10 and (b.falsch or b.selbst)) ts10, count(distinct b.tag) filter (where b.falsch or b.selbst) ts20
         from b where b.zaehlt group by 1, 2, 3, 4),
e as (select b.l, b.einheit_id, b.lz,
             coalesce(sum(b.gewicht) filter (where b.in10 and b.falsch), 0) g10, count(*) filter (where b.in10 and b.falsch) n10, count(*) filter (where b.in10) a10,
             coalesce(sum(b.gewicht) filter (where b.falsch), 0) g20, coalesce(sum(b.gewicht) filter (where b.in10 and (b.falsch or b.selbst)), 0) gs10,
             coalesce(sum(b.gewicht) filter (where b.falsch or b.selbst), 0) gs20,
             jsonb_build_object('1', jsonb_build_array(count(*) filter (where b.in10 and b.falsch and b.stufe = 1), count(*) filter (where b.in10 and b.stufe = 1)), '2', jsonb_build_array(count(*) filter (where b.in10 and b.falsch and b.stufe = 2), count(*) filter (where b.in10 and b.stufe = 2)), '3', jsonb_build_array(count(*) filter (where b.in10 and b.falsch and b.stufe = 3), count(*) filter (where b.in10 and b.stufe = 3))) stufen
        from b where b.zaehlt group by 1, 2, 3),
eg as (select e.*, coalesce(g.t10 >= 2, false) gl10, coalesce(g.t20 >= 2, false) gl20, coalesce(g.ts10 >= 2, false) gls10, coalesce(g.ts20 >= 2, false) gls20
         from e left join (select ga.l, ga.einheit_id, ga.lz, max(ga.t10) t10, max(ga.t20) t20, max(ga.ts10) ts10, max(ga.ts20) ts20 from ga group by 1, 2, 3) g
           on g.l = e.l and g.einheit_id = e.einheit_id and g.lz = e.lz),
ev as (select eg.*, eg.g10 >= 2 or eg.gl10 haupt, eg.g10 >= 3 or eg.gl10 s3, eg.g20 >= 2 or eg.gl20 f20, eg.gs10 >= 2 or eg.gls10 sm, eg.gs20 >= 2 or eg.gls20 f20sm,
              (select coalesce(t.unterthema, t.schluessel) from schule.einheit x join schule.thema t on t.id = x.thema_id where x.id = eg.einheit_id) flug,
              (select q->>'titel' from schule.einheit x, jsonb_array_elements(coalesce(x.inhalt->'etappen', '[]'::jsonb)) q where x.id = eg.einheit_id and q->>'lernziel' = eg.lz limit 1) etappe,
              (select y.kann from schule.einheit x join schule.etappe_text y on y.thema_id = x.thema_id and y.lernziel = eg.lz where x.id = eg.einheit_id) kann
         from eg),
aus as (
  select k.id l, 1 nr, jsonb_build_object('lernender_id', k.id, 'teil', 'oben', 'regel', jsonb_build_object('fehler', 2, 'lerntage', 10),
           'anzahl', (select count(*) from ev where ev.l = k.id and ev.haupt),
           'etappen', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('einheit_id', ev.einheit_id, 'lernziel', ev.lz, 'flug', ev.flug, 'etappe', ev.etappe,
                         'kann', ev.kann, 'grund', to_jsonb(array_remove(array[case when ev.g10 >= 2 then 'fehler' end, case when ev.gl10 then 'gleiche_aufgabe' end], null)),
                         'fehler_gewichtet', ev.g10, 'fehler', ev.n10, 'antworten', ev.a10, 'stufen', ev.stufen)) order by ev.g10 desc, ev.flug, ev.lz), '[]'::jsonb)
                         from ev where ev.l = k.id and ev.haupt)) j from k
  union all
  select k.id, 2, jsonb_build_object('lernender_id', k.id, 'teil', 'knapp', 'fehler_gewichtet', 1,
           'anzahl', (select count(*) from ev where ev.l = k.id and not ev.haupt and ev.g10 = 1),
           'etappen', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('einheit_id', ev.einheit_id, 'lernziel', ev.lz, 'flug', ev.flug, 'etappe', ev.etappe,
                         'antworten', ev.a10)) order by ev.flug, ev.lz), '[]'::jsonb) from ev where ev.l = k.id and not ev.haupt and ev.g10 = 1)) from k
  union all
  select k.id, 3, jsonb_build_object('lernender_id', k.id, 'teil', 'varianten',
           'haupt', (select count(*) from ev where ev.l = k.id and ev.haupt), 'schwelle_3', (select count(*) from ev where ev.l = k.id and ev.s3),
           'fenster_20', (select count(*) from ev where ev.l = k.id and ev.f20), 'selbst_mit', (select count(*) from ev where ev.l = k.id and ev.sm),
           'fenster_20_selbst_mit', (select count(*) from ev where ev.l = k.id and ev.f20sm)) from k
  union all
  select k.id, 4, jsonb_build_object('lernender_id', k.id, 'teil', 'wegfall', 'fenster_von', (select f.von10 from f where f.l = k.id),
           'zahlendreher', (select count(*) from b where b.l = k.id and b.in10 and b.zaehlt and b.dreher),
           'knobel', (select count(*) from b where b.l = k.id and b.in10 and b.roh and (b.pool = 'bonus' or b.typ = 'knobel')),
           'selbst_berichtigt', (select count(*) from b where b.l = k.id and b.in10 and b.zaehlt and b.selbst),
           'expedition', (select count(*) from b where b.l = k.id and b.in10 and b.roh and b.pool = 'expedition')) from k)
select aus.j::text auswertung from aus order by aus.l, aus.nr;
