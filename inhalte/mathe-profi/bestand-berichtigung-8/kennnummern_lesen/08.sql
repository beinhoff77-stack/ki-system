-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 8 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-055', 49::bigint, 'geometrie.winkel', 'uebung', 'ergaenzen', 'auswahl', '1036eb8fdb07fa149a9851d0b3f8caed', 'baa55ebb3fa127d89ae6933e4ccfa7d8', '1', 'bf4f2adcd67aaa6fa60768a9865f602f', '4caa8d196f8ef8cdab3c4c879cd8e46a'),
('BB8-056', 49::bigint, 'geometrie.winkel', 'uebung', 'verstehen', 'auswahl', 'fa19d0ae938ba40a130034f8ede35824', '5ec8322d17a90b3a635695b23f3cca64', '1', '30815e2c7d55eb8d12a4e0ce0e78d815', '7a3665ee47b8a47e891ec99db07ce9aa'),
('BB8-057', 92::bigint, 'geometrie.winkelsaetze', 'uebung', 'vieleck', 'auswahl', 'b176893f4b30004040bd6ca180e3b785', 'ff7ac261d4816ccba3a52a6e16ac4766', '0', 'd5b3f1a663ed4bc84bf7f7f6e757cdbb', 'edd9bf153eeed697f9fe42c6c9f1eda2'),
('BB8-058', 20::bigint, 'gleichungen.bruch', 'uebung', 'scheinloesung', 'auswahl', '1ccae98a8c38f0b049c2b78feeaf1d95', '14a054b1ec6a5812530db16dfb7de74d', '2', '4930f34c49415de30ac139600d5a6a8c', '5d8beff4f85c8f419d7ba71705a7e0c3'),
('BB8-059', 20::bigint, 'gleichungen.bruch', 'uebung', 'scheinloesung', 'auswahl', '7f76c3fc2e94bf38b62fa83e69bde0f4', '1bcd6119bb085a88525df740d931bd52', '3', '4930f34c49415de30ac139600d5a6a8c', '990e1eb093ff51f17434bfd017a36427'),
('BB8-060', 20::bigint, 'gleichungen.bruch', 'uebung', 'verhaeltnis', 'auswahl', '396321d63374b23022407296b0558723', 'dd2655f75e913e5480e410093051ea34', '1', '13bc7a905de0abe3b661c2b2c75f1d70', 'e03434ced7e86180cbcab04a1c646e42'),
('BB8-061', null::bigint, 'gleichungen.exponential', 'uebung', 'mit_log_loesen', 'auswahl', 'e1a1736abe331bcca066e6ca81d2bbaa', 'bb69d2fb76cb60f7cc629cb4047e63d4', '2', '0ce2eb067d1ed7b74886ac8262a2605c', '375cc0d259478f2a8014c8fc2428bc02'),
('BB8-062', 22::bigint, 'gleichungen.lgs2', 'uebung', 'pruefen', 'auswahl', 'a75786c4385d33a20df490031b503de0', '0d567d3076beee4e589b3f6affe4d8a4', '1', '868f481d9fa176d8029c13751c6b2031', '555f6d9e857fb027230f9897055bec6a')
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
