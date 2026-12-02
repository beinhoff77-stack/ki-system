-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 4 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-024', null::bigint, 'daten.normalverteilung', 'uebung', 'anteile', 'auswahl', '743d900f01e5e7f158f589a5058178d4', '2ee462475cb9f5cde2f60198e6ceec39', '0', 'ffb868b876ab418cd3bf17c7fd0837f9', 'a5a29e29e801551f796b077ac851c44a'),
('BB8-025', null::bigint, 'daten.standardabweichung', 'uebung', 'abweichung', 'auswahl', '237d9a6b2f6018d1af6b5291896017b5', '12b3801771d16b0ed512e3625b268527', '0', 'e85b8ac4888a1bd016e3f5cd57572f52', '498f22e4d8a0906e2d818057b9a89dbe'),
('BB8-026', null::bigint, 'daten.zweidimensional', 'uebung', 'kausal', 'auswahl', '2d2e8670bd4cebc2e5e19d1a92a56004', '13f4fe81a789b1f7f7c75c4c69173b7a', '3', 'ec44830f250f4dc6e85e82a84ab29b3b', '5a00ba3175841f842a8199eb4a58f585'),
('BB8-027', null::bigint, 'daten.zweidimensional', 'uebung', 'kausal', 'auswahl', '74e4b7460e1d29b3d88cf6821a3fd4d3', 'c26b505948f3736453c81b114a2b13b4', '0', '2aa76f1c9dd0d1a6ade0895adb35881b', '14e02dc750918ef6e44158c889b2b9fd'),
('BB8-028', 2::bigint, 'finanzen.zinsen', 'uebung', 'zinssatz', 'auswahl', '97eff0c3b980763dd88de843dc0a359e', '1f807aba249cf9c8a3f58656dfd993af', '0', '152e07139112e4a1a18629184433a701', '16510a8540f77b74a119428d44b01f3e'),
('BB8-029', 2::bigint, 'finanzen.zinsen', 'uebung', 'kapital', 'auswahl', '42818abbcdac00b4764ace12c8a2839c', '22d082fa928beb3439d0fd84163e215d', '0', '99b2eebf94a6c6879c25333117578a46', '8a868a34bab8bc7cf8c6668c407b809f'),
('BB8-030', null::bigint, 'funktionen.exponential_log', 'uebung', 'graph', 'auswahl', '719de8c0f74d1bf477581ac690ec64bc', '5fdfaf52710015bc8152165e408bc569', '1', '4f3a2b7b042b2d22193628981899b00d', '8e5d21ade406b8071ed8b75b1c074a07'),
('BB8-031', null::bigint, 'funktionen.exponential_log', 'uebung', 'punkte', 'auswahl', 'f37a28895eb132aabec9d72a27215b94', '25e2def4d74167d387d5e5f3a3d4cb59', '0', 'ea2553d3ee1dd8408a02e37d3e8b6157', '4f8a31a3a492d14513541aad9e334c56')
), t as (
  select p.bb, x.id, x.einheit_id, x.freigegeben, md5(coalesce(x.tipp, '')) = p.mh as tipp_gleich, md5(coalesce(x.loesungsweg, '')) = p.mw as weg_gleich,
         not exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as keine_fb,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as in_vtest
    from p join schule.aufgabe x on (x.einheit_id = p.e or p.e is null and x.einheit_id in (select ee.id from schule.einheit ee join schule.thema h on h.id = ee.thema_id
           where h.schluessel = p.th)) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and md5(x.antworten::text) = p.ma and x.loesung->>'index' = p.lo
)
select p.bb, count(t.id) as treffer, count(t.id) filter (where t.freigegeben) as treffer_frei, min(t.id) filter (where t.freigegeben) as kennnummer,
       min(t.einheit_id) as einheit, bool_and(t.tipp_gleich) as tipp_gleich, bool_and(t.weg_gleich) as weg_gleich, bool_and(t.keine_fb) as keine_fehlbilder,
       bool_or(t.in_vtest) as in_aufgabe_vtest,
       format('"%s": %s,', p.bb, coalesce(case when count(t.id) filter (where t.freigegeben) = 1 then (min(t.id) filter (where t.freigegeben))::text end, 'null')) as eintrag
  from p left join t on t.bb = p.bb group by p.bb order by p.bb collate "C";
