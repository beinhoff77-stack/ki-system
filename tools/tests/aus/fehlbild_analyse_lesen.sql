-- Fehlbild-Analyse: Warum treffen so wenige falsche Antworten ein hinterlegtes Fehlbild? REINE SELECT-Abfrage, ändert nichts, braucht kein Paket.
-- Liest schule.versuch, schule.aufgabe, schule.aufgabe_fehlbild, schule.einheit, schule.wdh_runde_etappe, pg_trigger und ruft die live vorhandenen,
-- rein lesenden Funktionen schule.fehlbild_finden (RB-S), schule.fehler_endgueltig_am (LW-S 2) und schule.thema_jahrgang auf.
-- Ausgabe: wenige JSON-Zeilen (Spalte „analyse“), nur Zählungen, Kennnummern und Aufgaben-IDs – keine Aufgabentexte, keine Antworten der Kinder.
-- Gruppen: lernender_id 1, lernender_id 2, „gesamt“ (alle Lernenden ohne Testkind).
-- Begriffe:
--   fehler          = falsche Versuche (richtig = false), alle Wege, auch erste Anläufe mit zweiter Chance
--   endgueltig      = davon endgültig falsch (schule.fehler_endgueltig_am)
--   mit_fb          = an einer Aufgabe, für die mindestens ein Fehlbild hinterlegt ist
--   gespeichert     = am Versuch steht ein Fehlbild (fehlbild_nr)
--   finden_jetzt    = schule.fehlbild_finden findet HEUTE für diese Antwort ein Fehlbild (dieselbe Regel wie der Trigger)
--   einfach         = einfache Nachrechnung trifft mindestens ein hinterlegtes Fehlbild: Leerzeichen weg, Einheit weg, − → -, Komma ODER Punkt als
--                     Dezimalzeichen, Zahl im Toleranzbereich; Auswahl: Index gleich; Lücken: IRGENDEINE Lücke gleich (nicht nur die erste falsche);
--                     Text: ohne Leerzeichen, Groß/Klein egal
--   haette          = einfach, aber nicht gespeichert („hätte treffen müssen“); aufgeteilt nach Grund
--   weg             = test (Testsitzung) | misch (Mischkarte) | expedition | bonus (Knobel) | wiederholung (Antwort auf eine Etappe der Wiederholungs-
--                     Runde desselben Augenblicks, ±5 s, angenähert) | uebung (sonst)
with
gr as (select l.id, l.ist_test from schule.lernender l),
v0 as (
  select v.id, v.lernender_id l, v.am, v.aufgabe_id, v.antwort, v.fehlbild_nr, v.anlauf, v.testsitzung_id, coalesce(v.misch, false) misch,
         a.antworttyp, a.pool, coalesce(a.typ, '') typ, a.loesung, a.einheit_id, a.variante_gruppe lz,
         schule.fehler_endgueltig_am(v) is not null endgueltig,
         (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = a.id) n_fb,
         case when v.testsitzung_id is not null then 'test' when coalesce(v.misch, false) then 'misch'
              when a.pool = 'expedition' then 'expedition' when a.pool = 'bonus' or a.typ = 'knobel' then 'bonus'
              when exists (select 1 from schule.wdh_runde_etappe w where w.lernender_id = v.lernender_id and w.einheit_id = a.einheit_id
                             and w.lernziel = a.variante_gruppe and w.bearbeitet_am between v.am - interval '5 seconds' and v.am + interval '5 seconds')
                then 'wiederholung'
              else 'uebung' end weg,
         schule.fehlbild_finden(a, v.antwort) finden_nr,
         -- Form der Antwort: nur die Schlüssel (z. B. wert, index, werte), nie der Inhalt
         case when jsonb_typeof(v.antwort) = 'object' then (select string_agg(k, '+' order by k) from jsonb_object_keys(v.antwort) k)
              else coalesce(jsonb_typeof(v.antwort), 'null') end form,
         (case when a.antworttyp = 'zahl' then
            coalesce(position('.' in coalesce(v.antwort->>'wert', '')) > 0, false) end) punkt_in_zahl
    from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id join gr on gr.id = v.lernender_id
   where v.richtig = false and (not gr.ist_test or v.lernender_id in (1, 2))),
-- einfache Nachrechnung: welche hinterlegten Fehlbilder (nr) passen
v1 as (
  select v0.*,
         (select count(distinct x.nr) from schule.aufgabe_fehlbild x
           where x.aufgabe_id = v0.aufgabe_id and v0.n_fb > 0 and coalesce(case x.art   -- CASE: Umwandlungen nur im passenden Zweig
             when 'index' then case when coalesce(v0.antwort->>'index', '') ~ '^\d{1,4}$' then x.wert::int = (v0.antwort->>'index')::int end
             when 'text' then upper(regexp_replace(x.wert, '[\s  ]', '', 'g')) = upper(regexp_replace(coalesce(v0.antwort->>'wert', ''), '[\s  ]', '', 'g'))
             when 'luecke' then case when x.luecke <= coalesce(cardinality(z.lk), 0) then z.lk[x.luecke] = x.wert::numeric end
             when 'zahl' then case when z.zw is not null then abs(x.wert::numeric - z.zw) <= z.tol end end, false)) n_einfach
    from v0 cross join lateral (
      select case when v0.antworttyp = 'zahl' then
               (select case when t ~ '^-?\d{1,15}([.,]\d{1,15})?$' then replace(t, ',', '.')::numeric end
                  from (select replace(replace(replace(regexp_replace(coalesce(v0.antwort->>'wert', ''), '[\s  ]', '', 'g'),
                                                     coalesce(v0.loesung->>'einheit', '§§'), ''), '−', '-'), '–', '-') t) q) end zw,
             greatest(1e-9, case when coalesce(v0.loesung->>'toleranz', '') ~ '^\d{1,9}(\.\d{1,12})?$' then (v0.loesung->>'toleranz')::numeric else 0 end) tol,
             case when jsonb_typeof(v0.antwort->'werte') = 'array' then
               array(select case when t ~ '^-?\d{1,15}$' then t::numeric end
                       from jsonb_array_elements_text(v0.antwort->'werte') with ordinality e(x, o)
                       cross join lateral (select regexp_replace(replace(replace(regexp_replace(e.x, '[\s  ]', '', 'g'), '−', '-'), '–', '-'), '^\+', '') t) q
                      order by o) end lk) z),
v as (
  select v1.*, v1.n_einfach > 0 einfach, v1.fehlbild_nr is not null gespeichert, v1.finden_nr is not null finden,
         -- Grund, warum ein einfacher Treffer nicht gespeichert ist
         case when v1.n_einfach = 0 or v1.fehlbild_nr is not null then null
              when v1.finden_nr is not null then 'trigger_nicht_gelaufen'          -- die Funktion findet es heute: beim Speichern fehlte Trigger/Daten
              when v1.n_einfach > 1 then 'mehrdeutig'                             -- mehrere Fehlbilder passen -> fehlbild_finden liefert null
              when v1.punkt_in_zahl then 'punkt_als_dezimal'                      -- „2.5“ wird von der App als Formatfehler behandelt
              when v1.antworttyp = 'luecken' then 'nicht_erste_falsche_luecke'    -- nur die erste falsche Lücke zählt
              else 'sonst' end grund
    from v1),
g as (select x.g, v.* from v cross join lateral (select unnest(array[case when v.l in (1, 2) then v.l::text end, 'gesamt']) g) x where x.g is not null),
z as (
  select g, count(*) fehler, count(*) filter (where endgueltig) endgueltig, count(*) filter (where n_fb > 0) mit_fb, count(*) filter (where n_fb = 0) ohne_fb,
         count(*) filter (where gespeichert) gespeichert, count(*) filter (where finden) finden_jetzt, count(*) filter (where einfach) einfach,
         count(*) filter (where einfach and not gespeichert) haette,
         count(*) filter (where endgueltig and n_fb > 0) endgueltig_mit_fb, count(*) filter (where endgueltig and gespeichert) endgueltig_gespeichert
    from g group by g)
select jsonb_build_object('teil', 'stand', 'aufgabe_fehlbild_zeilen', (select count(*) from schule.aufgabe_fehlbild),
         'aufgaben_mit_fehlbild', (select count(distinct aufgabe_id) from schule.aufgabe_fehlbild),
         'trigger_versuch_fehlbild', exists (select 1 from pg_trigger t where t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_fehlbild' and t.tgenabled <> 'D'),
         'erster_gespeicherter_treffer', (select min(am)::date from schule.versuch where fehlbild_nr is not null),
         'fehlbild_daten_seit', (select min(am)::date from schule.aufgabe_fehlbild),
         'fehlbild_daten_tage', (select jsonb_object_agg(d, n) from (select am::date d, count(*) n from schule.aufgabe_fehlbild group by 1) q))::text analyse
union all
select jsonb_build_object('teil', 'summe', 'gruppe', z.g, 'fehler', z.fehler, 'endgueltig', z.endgueltig, 'mit_fb', z.mit_fb, 'ohne_fb', z.ohne_fb,
         'gespeichert', z.gespeichert, 'finden_jetzt', z.finden_jetzt, 'einfach', z.einfach, 'haette', z.haette,
         'endgueltig_mit_fb', z.endgueltig_mit_fb, 'endgueltig_gespeichert', z.endgueltig_gespeichert,
         'haette_gruende', (select jsonb_object_agg(grund, n) from (select grund, count(*) n from g where g.g = z.g and grund is not null group by grund) q),
         'haette_aufgaben', (select jsonb_agg(aufgabe_id order by n desc, aufgabe_id) from (select aufgabe_id, count(*) n from g where g.g = z.g and grund is not null
                                                                                      group by aufgabe_id order by n desc, aufgabe_id limit 20) q))::text
  from z
union all
-- je Antwortform, je Weg, je Woche (Montag) und je Pool: [fehler, mit_fb, gespeichert, finden_jetzt, einfach]
select jsonb_build_object('teil', t.art, 'gruppe', t.g, 'werte', jsonb_object_agg(t.k, t.w))::text
  from (select g.g, x.art, x.k, jsonb_build_array(count(*), count(*) filter (where n_fb > 0), count(*) filter (where gespeichert), count(*) filter (where finden),
               count(*) filter (where einfach)) w
          from g cross join lateral (values ('je_antwortform', g.antworttyp), ('je_weg', g.weg), ('je_pool', g.pool || case when g.typ = 'knobel' then '/knobel' else '' end),
                                            ('je_woche', to_char(date_trunc('week', g.am at time zone 'Europe/Berlin'), 'YYYY-MM-DD')),
                                            ('je_form', g.weg || ':' || g.antworttyp || ':' || g.form)) x(art, k)
         group by g.g, x.art, x.k) t
 group by t.art, t.g
union all
-- Abdeckung: alle freigegebenen Aufgaben nach Pool und Antworttyp [Aufgaben, davon mit Fehlbild] und nach Klasse (gym_by) des Themas
select jsonb_build_object('teil', 'abdeckung_alle_aufgaben', 'je_pool_typ', (select jsonb_object_agg(k, w) from (
         select a.pool || ':' || a.antworttyp k, jsonb_build_array(count(*), count(*) filter (where exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = a.id))) w
           from schule.aufgabe a where coalesce(a.freigegeben, true) group by 1) q),
       'je_klasse_gym', (select jsonb_object_agg(k, w) from (
         select coalesce(ej.k, '–') k,
                jsonb_build_array(count(*), count(*) filter (where exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = a.id))) w
           from schule.aufgabe a join (select e.id, schule.thema_jahrgang(e.thema_id)->>'gym_by' k from schule.einheit e) ej on ej.id = a.einheit_id
          where coalesce(a.freigegeben, true) group by 1) q))::text
union all
-- Abdeckung der Aufgaben, an denen die Kinder Fehler gemacht haben: Aufgaben (verschieden) [gesamt, mit Fehlbild] je Gruppe
select jsonb_build_object('teil', 'abdeckung_fehleraufgaben', 'gruppe', g.g, 'aufgaben', count(distinct g.aufgabe_id),
         'davon_mit_fb', count(distinct g.aufgabe_id) filter (where g.n_fb > 0),
         'einheiten', count(distinct g.einheit_id), 'einheiten_mit_fb', count(distinct g.einheit_id) filter (where g.n_fb > 0))::text
  from g group by g.g
order by 1;
