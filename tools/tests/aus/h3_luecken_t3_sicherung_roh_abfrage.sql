-- H3-T3/4: VOLLSTAENDIGE Rohdaten-Sicherung der sechs Einheiten (Auflage 2243 B/U1) - reine SELECT-Abfrage, nichts wird geschrieben.
-- Erzeugt von tools/h3_nachweis/sicherung_roh_t3.py. Je (Einheit, Tabelle) eine Zeile: anzahl, md5 = md5 der mit Zeilenumbruch verbundenen jsonb-Texte (sortiert), zeilen = alle Rohzeilen (jsonb, gleiche Reihenfolge).
-- ENTHAELT KINDERDATEN (Karten, Zielstaende, Versuche, Testsitzungen, Sterne, Route): Ergebnis PRIVAT ablegen, NIE ins Repository. Vor Paket U und erneut vor Paket S ausfuehren.
-- Ruecklesen: python3 -I tools/h3_nachweis/sicherung_roh_vergleich.py <gespeicherte Datei> [<Ergebnis von h3_luecken_t3_sicherung_roh_pruefen.sql>]
-- Tabellen: einheit, aufgabe, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest, aufgabe_nicht_schwer, etappe_text, reise_stadt, reise_land, block_thema, karte_stand, lernziel_stand, versuch, testsitzung, misch_ausgabe, abgelegt, besprochen, cockpit_besprechung_etappe, cockpit_np_ausgabe, cockpit_np_erstwert, flug_erstabschluss, rueckmeldung, wdh_runde_etappe, wdh_staffel_sicherung, wiederholung, sterne, route, zusatz_geschafft
with cfg(einheit_id, thema_id, land_id, block_id) as (values
    (25::bigint, 8::bigint, 34::bigint, 58::bigint),
    (60::bigint, 37::bigint, 46::bigint, 68::bigint),
    (85::bigint, 76::bigint, 49::bigint, 65::bigint),
    (307::bigint, 279::bigint, 55::bigint, 234::bigint),
    (17::bigint, 33::bigint, 42::bigint, 72::bigint),
    (33::bigint, 63::bigint, 85::bigint, 91::bigint)),
c as (select g.*, array(select a.id from schule.aufgabe a where a.einheit_id = g.einheit_id order by a.id) a from cfg g),
t as (select c.einheit_id, 'einheit'::text tabelle, to_jsonb(x) j from c join schule.einheit x on (x.id = c.einheit_id)
  union all select c.einheit_id, 'aufgabe'::text tabelle, to_jsonb(x) j from c join schule.aufgabe x on (x.einheit_id = c.einheit_id)
  union all select c.einheit_id, 'aufgabe_regel'::text tabelle, to_jsonb(x) j from c join schule.aufgabe_regel x on (x.aufgabe_id = any(c.a))
  union all select c.einheit_id, 'aufgabe_fehlbild'::text tabelle, to_jsonb(x) j from c join schule.aufgabe_fehlbild x on (x.aufgabe_id = any(c.a))
  union all select c.einheit_id, 'aufgabe_vtest'::text tabelle, to_jsonb(x) j from c join schule.aufgabe_vtest x on (x.aufgabe_id = any(c.a) or x.ersetzt_test = any(c.a))
  union all select c.einheit_id, 'aufgabe_nicht_schwer'::text tabelle, to_jsonb(x) j from c join schule.aufgabe_nicht_schwer x on (x.aufgabe_id = any(c.a))
  union all select c.einheit_id, 'etappe_text'::text tabelle, to_jsonb(x) j from c join schule.etappe_text x on (x.thema_id = c.thema_id)
  union all select c.einheit_id, 'reise_stadt'::text tabelle, to_jsonb(x) j from c join schule.reise_stadt x on (x.land_id = c.land_id or x.einheit_id = c.einheit_id or x.thema_id = c.thema_id)
  union all select c.einheit_id, 'reise_land'::text tabelle, to_jsonb(x) j from c join schule.reise_land x on (x.id = c.land_id)
  union all select c.einheit_id, 'block_thema'::text tabelle, to_jsonb(x) j from c join schule.block_thema x on (x.block_id = c.block_id)
  union all select c.einheit_id, 'karte_stand'::text tabelle, to_jsonb(x) j from c join schule.karte_stand x on (x.einheit_id = c.einheit_id)
  union all select c.einheit_id, 'lernziel_stand'::text tabelle, to_jsonb(x) j from c join schule.lernziel_stand x on (x.einheit_id = c.einheit_id)
  union all select c.einheit_id, 'versuch'::text tabelle, to_jsonb(x) j from c join schule.versuch x on (x.aufgabe_id = any(c.a))
  union all select c.einheit_id, 'testsitzung'::text tabelle, to_jsonb(x) j from c join schule.testsitzung x on (x.einheit_id = c.einheit_id or cardinality(c.a) > 0 and x.aufgaben::text ~ ('\m(' || array_to_string(c.a, '|') || ')\M'))
  union all select c.einheit_id, 'misch_ausgabe'::text tabelle, to_jsonb(x) j from c join schule.misch_ausgabe x on (x.einheit_id = c.einheit_id or x.aufgabe_id = any(c.a))
  union all select c.einheit_id, 'abgelegt'::text tabelle, to_jsonb(x) j from c join schule.abgelegt x on (x.einheit_id = c.einheit_id)
  union all select c.einheit_id, 'besprochen'::text tabelle, to_jsonb(x) j from c join schule.besprochen x on (x.einheit_id = c.einheit_id)
  union all select c.einheit_id, 'cockpit_besprechung_etappe'::text tabelle, to_jsonb(x) j from c join schule.cockpit_besprechung_etappe x on (x.einheit_id = c.einheit_id or x.neue_aufgabe_id = any(c.a))
  union all select c.einheit_id, 'cockpit_np_ausgabe'::text tabelle, to_jsonb(x) j from c join schule.cockpit_np_ausgabe x on (x.einheit_id = c.einheit_id or x.aufgabe_id = any(c.a))
  union all select c.einheit_id, 'cockpit_np_erstwert'::text tabelle, to_jsonb(x) j from c join schule.cockpit_np_erstwert x on (x.aufgabe_id = any(c.a))
  union all select c.einheit_id, 'flug_erstabschluss'::text tabelle, to_jsonb(x) j from c join schule.flug_erstabschluss x on (x.einheit_id = c.einheit_id)
  union all select c.einheit_id, 'rueckmeldung'::text tabelle, to_jsonb(x) j from c join schule.rueckmeldung x on (x.einheit_id = c.einheit_id or x.aufgabe_id = any(c.a))
  union all select c.einheit_id, 'wdh_runde_etappe'::text tabelle, to_jsonb(x) j from c join schule.wdh_runde_etappe x on (x.einheit_id = c.einheit_id or x.np_aufgabe_id = any(c.a))
  union all select c.einheit_id, 'wdh_staffel_sicherung'::text tabelle, to_jsonb(x) j from c join schule.wdh_staffel_sicherung x on (x.einheit_id = c.einheit_id)
  union all select c.einheit_id, 'wiederholung'::text tabelle, to_jsonb(x) j from c join schule.wiederholung x on (x.aufgabe_id = any(c.a))
  union all select c.einheit_id, 'sterne'::text tabelle, to_jsonb(x) j from c join schule.sterne x on (x.bezug in (select 'aufgabe:' || u from unnest(c.a) u) or x.bezug in (select 'sitzung:' || t.id from schule.testsitzung t where t.einheit_id = c.einheit_id) or x.bezug = 'block:' || c.block_id)
  union all select c.einheit_id, 'route'::text tabelle, to_jsonb(x) j from c join schule.route x on (x.block_id = c.block_id)
  union all select c.einheit_id, 'zusatz_geschafft'::text tabelle, to_jsonb(x) j from c join schule.zusatz_geschafft x on (x.thema_id = c.thema_id or x.einheit_id = c.einheit_id)),
n(tabelle, nr) as (values ('einheit', 1), ('aufgabe', 2), ('aufgabe_regel', 3), ('aufgabe_fehlbild', 4), ('aufgabe_vtest', 5), ('aufgabe_nicht_schwer', 6), ('etappe_text', 7), ('reise_stadt', 8), ('reise_land', 9), ('block_thema', 10), ('karte_stand', 11), ('lernziel_stand', 12), ('versuch', 13), ('testsitzung', 14), ('misch_ausgabe', 15), ('abgelegt', 16), ('besprochen', 17), ('cockpit_besprechung_etappe', 18), ('cockpit_np_ausgabe', 19), ('cockpit_np_erstwert', 20), ('flug_erstabschluss', 21), ('rueckmeldung', 22), ('wdh_runde_etappe', 23), ('wdh_staffel_sicherung', 24), ('wiederholung', 25), ('sterne', 26), ('route', 27), ('zusatz_geschafft', 28))
select c.einheit_id, n.tabelle, count(t.j) anzahl, md5(coalesce(string_agg(t.j::text, E'\n' order by t.j::text collate "C"), '')) md5, coalesce(jsonb_agg(t.j order by t.j::text collate "C") filter (where t.j is not null), '[]'::jsonb) zeilen
  from c cross join n left join t on t.einheit_id = c.einheit_id and t.tabelle = n.tabelle
 group by c.einheit_id, n.tabelle, n.nr order by c.einheit_id, n.nr;
