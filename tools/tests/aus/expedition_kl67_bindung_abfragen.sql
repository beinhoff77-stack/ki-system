-- Abfragen zur Bindung der 13 Entwurfs-Pakete (Klasse 6 und 7). Erzeugt von tools/expedition_kl67_paket.py --abfragen. NUR LESEN: jede Abfrage ist ein einzelnes SELECT.
-- Reihenfolge und Ablauf:
--   1. Abfragen A, C, D, E einzeln ausführen und die Ergebnisse dem Helfer / Prüfer geben (sie ändern nichts am Paket, zeigen aber, ob der Zustand wie erwartet ist).
--   2. Abfrage B ausführen. Sie liefert GENAU EINE Zeile mit EINER Spalte "bindung" (JSON). Den Inhalt dieser einen Zelle unverändert (nichts ergänzen, nichts umbrechen,
--      nichts kürzen) als Datei tools/expedition_kl67_bindung.json speichern (UTF-8) oder dem Helfer als Text geben.
--   3. Mit der Datei: python3 -I -B tools/expedition_kl67_paket.py --pakete   (schreibt die 52 Pakete nach tools/tests/aus/expedition_kl67_*.sql).
--   4. Die Werte in B ändern sich, sobald irgendeine Expedition oder ein Expedition-Teil verändert wird (auch von anderen Paketen). Dann B erneut ausführen und neu erzeugen;
--      ein veraltetes Paket bricht von selbst mit "übrige Expeditionen: Paket erwartet ..." ab, ohne etwas zu schreiben.
--   5. STATIONEN UND FREIGABE (erst NACH dem Einspielen der 13 Entwürfe): Abfrage F ausführen (Ergebnis dem Helfer / Prüfer geben), dann Abfrage G. G liefert GENAU EINE Zeile mit EINER Spalte
--      "bindung_stationen" (JSON). Den Inhalt dieser einen Zelle unverändert als Datei tools/expedition_kl67_bindung_stationen.json speichern (UTF-8) oder dem Helfer als Text geben.
--      Mit der Datei: python3 -I -B tools/expedition_kl67_paket.py --stationen   (schreibt die 8 Pakete expedition_kl67_stationen_* und expedition_kl67_freigabe_*).
-- Stand des Messwerts vom Projektleiter am 15.12.: 24 Expeditionen, alle 24 freigegeben (darunter 7-spielplatz, 7-preisentwicklung, 7-pflasterplatz), 24 Stationen;
-- danach 13 Entwürfe eingespielt: 37 Expeditionen (24 freigegeben, 13 entwurf, je 5 Teile), 170 Expedition-Teile, 24 Stationen, 24 Zuordnungen, 1 Angebot.

-- A. Zustand je Status und Zahl der Expedition-Teile, Stationen, Zuordnungen und Angebote. Erwartet (nach Messung 15.12.): 24 Expeditionen, 24 freigegeben, 0 entwurf; Stationen 24; Zuordnungen 24;
--    Teile mit pool 'expedition': 105 (= 21 mal Bestand 90 + 3 mal 5); sind die Zahlen anders, bitte melden, bevor B ausgewertet wird.
--    Nach dem Einspielen der 13 Entwürfe (Stand 15.12.): 37 Expeditionen, 24 freigegeben, 0 geprueft, 13 entwurf, 170 Expedition-Teile, 24 Stationen, 24 Zuordnungen, 1 Angebot.
select (select count(*) from schule.expedition) as expeditionen,
       (select count(*) from schule.expedition where status = 'freigegeben') as freigegeben,
       (select count(*) from schule.expedition where status = 'geprueft') as geprueft,
       (select count(*) from schule.expedition where status = 'entwurf') as entwurf,
       (select count(*) from schule.aufgabe where pool = 'expedition') as expedition_teile,
       (select count(*) from schule.reise_station) as stationen,
       (select count(*) from schule.reise_station_expedition) as zuordnungen,
       (select count(*) from schule.expedition_angebot) as angebote;

-- B. DIE BINDUNG (Ergebnis als tools/expedition_kl67_bindung.json speichern). Eine Zeile, eine Spalte "bindung":
--    fremd_expedition = [Anzahl, md5] der Zeilen ALLER Expeditionen außer den 13 neuen; fremd_aufgabe = [Anzahl, md5] der Expedition-Teile aller Expeditionen außer den 13 neuen;
--    bezug = je Thema [thema_id, einheit_id] der besten nicht ersetzten Einheit; funktion = md5(pg_get_functiondef) der drei gebundenen Funktionen.
--    Ist bei einem Thema oder einer Funktion null gemeldet, fehlt sie in der Datenbank: dann nichts speichern, melden.
select jsonb_build_object(
 'fremd_expedition', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), ''))) from schule.expedition x where x.schluessel <> all(array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt'])),
 'fremd_aufgabe', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), ''))) from schule.aufgabe a where a.pool = 'expedition'
                    and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt']))),
 'bezug', (select jsonb_object_agg(b.sch, jsonb_build_array(th.id, ei.id)) from unnest(array['abbildungen.kongruenz', 'abbildungen.kongruenz_teil2', 'bruch.brueche', 'bruch.dezimal', 'bruch.prozent', 'bruch.rechnen', 'daten.boxplot', 'daten.darstellen', 'daten.kennwerte', 'finanzen.zinsen', 'geometrie.grundbegriffe', 'geometrie.konstruktion', 'geometrie.kreis', 'gleichungen.linear', 'groessen.einheiten', 'groessen.proportional', 'messen.flaechen', 'messen.flaechen_vielecke', 'messen.volumen', 'terme.aufstellen', 'terme.potenzgesetze', 'terme.potenzgesetze_natuerlich', 'terme.umformen', 'zahlen.potenzen_basis', 'zahlen.potenzen_zehner', 'zahlen.teilbarkeit']) b(sch)
             left join schule.thema th on th.schluessel = b.sch
             left join lateral (select e.id, e.status from schule.einheit e where e.thema_id = th.id and e.status <> 'ersetzt' order by (e.status in ('freigegeben', 'geprueft')) desc, e.version desc limit 1) ei on true),
 'funktion', (select jsonb_object_agg(g, md5(pg_get_functiondef(to_regprocedure(g)))) from unnest(array['schule.expedition_importieren(jsonb, text)', 'schule.expedition_sichtbar(bigint, schule.expedition)', 'schule.expedition_voraussetzungen_ok(bigint, schule.expedition)']) g)
) as bindung;

-- C. Voraussetzungs-Paare (Thema, Lernziel): 47 Zeilen, eine je Paar. Spalte ok muss überall true sein.
--    ok = Thema vorhanden, beste Einheit hat Status freigegeben, und es gibt mindestens eine Übungskarte (pool 'uebung') mit variante_gruppe = Lernziel in einer nicht ersetzten Einheit des Themas
--    (genau die Prüfung der Importfunktion). karten_freigegeben_in_einheit zeigt zusätzlich die freigegebenen Karten in der gebundenen Einheit.
select p.thema, p.lernziel, p.expeditionen, th.id as thema_id, th.teil_stamm, ei.id as einheit_id, ei.status as einheit_status,
       (select count(*) from schule.aufgabe a where a.einheit_id = ei.id and a.pool = 'uebung' and a.freigegeben and a.variante_gruppe = p.lernziel) as karten_freigegeben_in_einheit,
       (select count(*) from schule.aufgabe a join schule.einheit e2 on e2.id = a.einheit_id
         where e2.thema_id = th.id and e2.status <> 'ersetzt' and a.pool = 'uebung' and a.variante_gruppe = p.lernziel) as karten_importfunktion,
       (th.id is not null and ei.status = 'freigegeben' and exists (select 1 from schule.aufgabe a join schule.einheit e2 on e2.id = a.einheit_id
         where e2.thema_id = th.id and e2.status <> 'ersetzt' and a.pool = 'uebung' and a.variante_gruppe = p.lernziel)) as ok
  from (values
    ('abbildungen.kongruenz', 'achsenspiegelung', '7-fliesenornament'),
    ('abbildungen.kongruenz', 'mittelsenkrechte', '7-treffpunkt'),
    ('abbildungen.kongruenz', 'symmetrie', '7-fliesenornament'),
    ('abbildungen.kongruenz_teil2', 'verschiebung', '7-fliesenornament'),
    ('bruch.brueche', 'bruchteil_von', '6-pizzaabend'),
    ('bruch.brueche', 'gemischte_zahlen', '6-rezept'),
    ('bruch.brueche', 'vergleichen', '6-pizzaabend, 6-preisschilder'),
    ('bruch.dezimal', 'dezimal_zu_bruch', '6-preisschilder'),
    ('bruch.dezimal', 'runden', '6-preisschilder, 6-sparbuch'),
    ('bruch.prozent', 'prozentsatz', '6-klassenumfrage'),
    ('bruch.prozent', 'rabatt_aufschlag', '6-sparbuch'),
    ('bruch.rechnen', 'brueche_mal', '6-rezept'),
    ('bruch.rechnen', 'dezimal_mal', '6-rezept, 6-teppichboden'),
    ('daten.boxplot', 'median', '7-sportfest'),
    ('daten.boxplot', 'quartile', '7-sportfest'),
    ('daten.darstellen', 'kreisdiagramm', '6-klassenumfrage'),
    ('daten.darstellen', 'relative_haeufigkeit', '6-klassenumfrage, 7-sportfest'),
    ('daten.kennwerte', 'mittel_tabelle', '7-sportfest'),
    ('daten.kennwerte', 'mittelwert', '6-klassenumfrage'),
    ('finanzen.zinsen', 'jahreszinsen', '6-sparbuch'),
    ('finanzen.zinsen', 'zinssatz', '6-sparbuch'),
    ('geometrie.grundbegriffe', 'koordinaten', '7-fliesenornament'),
    ('geometrie.konstruktion', 'planfigur', '7-treffpunkt'),
    ('geometrie.kreis', 'thales', '7-treffpunkt'),
    ('geometrie.kreis', 'umkreis_inkreis', '7-treffpunkt'),
    ('gleichungen.linear', 'beide_seiten', '7-taxi_leihrad'),
    ('gleichungen.linear', 'sach', '7-taxi_leihrad'),
    ('groessen.einheiten', 'masse', '6-preisschilder'),
    ('groessen.einheiten', 'zeit', '6-regentonne'),
    ('groessen.proportional', 'dreisatz', '6-pizzaabend, 6-rezept'),
    ('messen.flaechen', 'rechteck', '6-teppichboden'),
    ('messen.flaechen_vielecke', 'oberflaeche', '6-regentonne'),
    ('messen.flaechen_vielecke', 'trapez', '6-teppichboden'),
    ('messen.flaechen_vielecke', 'zusammengesetzt', '6-teppichboden'),
    ('messen.volumen', 'liter', '6-regentonne'),
    ('messen.volumen', 'zusammengesetzt', '6-regentonne'),
    ('terme.aufstellen', 'muster', '7-seerosenteich'),
    ('terme.aufstellen', 'sachsituation', '7-seerosenteich'),
    ('terme.aufstellen', 'uebersetzen', '7-taxi_leihrad'),
    ('terme.potenzgesetze', 'negativer_exponent', '6-groessenordnungen'),
    ('terme.potenzgesetze_natuerlich', 'anwenden', '7-seerosenteich'),
    ('terme.umformen', 'ausmultiplizieren', '7-taxi_leihrad'),
    ('terme.umformen', 'zusammenfassen', '7-seerosenteich'),
    ('zahlen.potenzen_basis', 'zehner', '6-groessenordnungen'),
    ('zahlen.potenzen_zehner', 'gross_wissenschaftlich', '6-groessenordnungen'),
    ('zahlen.potenzen_zehner', 'klein_wissenschaftlich', '6-groessenordnungen'),
    ('zahlen.teilbarkeit', 'vielfache', '6-pizzaabend')
  ) p(thema, lernziel, expeditionen)
  left join schule.thema th on th.schluessel = p.thema
  left join lateral (select e.id, e.status from schule.einheit e where e.thema_id = th.id and e.status <> 'ersetzt' order by (e.status in ('freigegeben', 'geprueft')) desc, e.version desc limit 1) ei on true
 order by p.thema, p.lernziel;

-- D. Sind die 13 Schlüssel schon vergeben? Erwartet VOR dem Einspielen: 0 Zeilen (sonst melden; das Paket bricht in dem Fall ab, wenn die Zeile nicht genau der Datei entspricht). Erwartet NACH dem Einspielen: 13 Zeilen, status entwurf, teile 5.
select id, schluessel, status, version, (select count(*) from schule.aufgabe a where a.expedition_id = x.id) as teile
  from schule.expedition x where x.schluessel = any(array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt']) order by schluessel;

-- E. Trigger (nicht systeminterne) auf den vom Paket geschriebenen und gelesenen Tabellen; reine Information, damit Nebenwirkungen beim Einspielen vorab bekannt sind
--    (das Paket prüft ohnehin, dass außer expedition und aufgabe nichts geschrieben wird, und bricht sonst ab).
select c.relname as tabelle, t.tgname as trigger, t.tgenabled as aktiv, pg_get_triggerdef(t.oid) as definition
  from pg_trigger t join pg_class c on c.oid = t.tgrelid
 where not t.tgisinternal and c.relnamespace = 'schule'::regnamespace and c.relname in ('expedition', 'aufgabe', 'expedition_angebot', 'reise_station', 'reise_station_expedition')
 order by 1, 2;

-- F. Vorprüfung für das Stationen- und Freigabe-Paket: Zeilenzahl und md5 aller Stationen und Zuordnungen, md5 der Zustandsfunktion, ob einer der 13 Stationsnamen schon vergeben ist
--    (erwartet: 0) und ob eine vorhandene Station näher als 1 Grad in Breite UND Länge an einer der 13 neuen liegt (erwartet: 0; sonst melden, die Karte wäre dort unleserlich).
select (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.id), ''))) from schule.reise_station t) as stationen,
       (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.expedition_id), ''))) from schule.reise_station_expedition t) as zuordnungen,
       md5(pg_get_functiondef(to_regprocedure('schule.expedition_zustand(bigint, schule.expedition)'))) as zustand_md5,
       (select count(*) from schule.reise_station where name = any(array['Orcadas-Station', 'Mirny-Station', 'Matienzo-Station', 'Taishan-Station', 'Aboa-Station', 'SANAE IV', 'Molodjoschnaja-Station', 'Tor-Station', 'Svea-Station', 'Logistikstützpunkt Fossil Bluff', 'Gabriel-de-Castilla-Station', 'Logistikstützpunkt Sky Blu', 'Belgrano-II-Station'])) as namen_schon_vergeben,
       (select count(*) from schule.reise_station s, (values (-60.73796::numeric, -44.73789::numeric), (-66.55312::numeric, 93.00972::numeric), (-64.96667::numeric, -60.06667::numeric), (-73.86389::numeric, 76.97417::numeric), (-73.04228::numeric, -13.40735::numeric), (-71.67361::numeric, -2.82861::numeric), (-67.66590::numeric, 45.84114::numeric), (-71.88948::numeric, 5.15955::numeric), (-74.58333::numeric, -11.21667::numeric), (-71.33333::numeric, -68.28333::numeric), (-62.97695::numeric, -60.67531::numeric), (-74.85634::numeric, -71.58682::numeric), (-77.87370::numeric, -34.62759::numeric)) v(b, l) where abs(s.breite - v.b) < 1 and abs(s.laenge - v.l) < 1) as nahe_bestehende;

-- G. DIE BINDUNG FÜR STATIONEN UND FREIGABE (Ergebnis als tools/expedition_kl67_bindung_stationen.json speichern). Nur ausführen, wenn die 13 Entwürfe eingespielt sind. Eine Zeile, eine Spalte "bindung_stationen":
--    wie B (fremd_expedition, fremd_aufgabe, bezug), dazu fremd_station = [Anzahl, md5] der Stationszeilen außer den 13 Namen, fremd_station_expedition = [Anzahl, md5] der Zuordnungen außer denen der 13
--    Expeditionen, und funktion = md5(pg_get_functiondef) von expedition_sichtbar, expedition_voraussetzungen_ok und expedition_zustand (die Freigabe bindet auch die Zustandsfunktion mit der Staffelung).
--    Ist bei einem Thema oder einer Funktion null gemeldet, fehlt sie in der Datenbank: dann nichts speichern, melden. Nur lesend.
select jsonb_build_object(
 'fremd_expedition', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), ''))) from schule.expedition x where x.schluessel <> all(array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt'])),
 'fremd_aufgabe', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), ''))) from schule.aufgabe a where a.pool = 'expedition'
                    and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt']))),
 'fremd_station', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.id), ''))) from schule.reise_station t where t.name <> all(array['Orcadas-Station', 'Mirny-Station', 'Matienzo-Station', 'Taishan-Station', 'Aboa-Station', 'SANAE IV', 'Molodjoschnaja-Station', 'Tor-Station', 'Svea-Station', 'Logistikstützpunkt Fossil Bluff', 'Gabriel-de-Castilla-Station', 'Logistikstützpunkt Sky Blu', 'Belgrano-II-Station'])),
 'fremd_station_expedition', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.expedition_id), ''))) from schule.reise_station_expedition t
                    where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = any(array['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage', '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt']))),
 'bezug', (select jsonb_object_agg(b.sch, jsonb_build_array(th.id, ei.id)) from unnest(array['abbildungen.kongruenz', 'abbildungen.kongruenz_teil2', 'bruch.brueche', 'bruch.dezimal', 'bruch.prozent', 'bruch.rechnen', 'daten.boxplot', 'daten.darstellen', 'daten.kennwerte', 'finanzen.zinsen', 'geometrie.grundbegriffe', 'geometrie.konstruktion', 'geometrie.kreis', 'gleichungen.linear', 'groessen.einheiten', 'groessen.proportional', 'messen.flaechen', 'messen.flaechen_vielecke', 'messen.volumen', 'terme.aufstellen', 'terme.potenzgesetze', 'terme.potenzgesetze_natuerlich', 'terme.umformen', 'zahlen.potenzen_basis', 'zahlen.potenzen_zehner', 'zahlen.teilbarkeit']) b(sch)
             left join schule.thema th on th.schluessel = b.sch
             left join lateral (select e.id, e.status from schule.einheit e where e.thema_id = th.id and e.status <> 'ersetzt' order by (e.status in ('freigegeben', 'geprueft')) desc, e.version desc limit 1) ei on true),
 'funktion', (select jsonb_object_agg(g, md5(pg_get_functiondef(to_regprocedure(g)))) from unnest(array['schule.expedition_sichtbar(bigint, schule.expedition)', 'schule.expedition_voraussetzungen_ok(bigint, schule.expedition)', 'schule.expedition_zustand(bigint, schule.expedition)']) g)
) as bindung_stationen;
