-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 12 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-086', 304::bigint, 'groessen.proportional', 'uebung', 'erkennen', 'auswahl', '8c6af196eeac6cd7b3df6271bc132de9', '28dbdf6c4211189b75a86cf38948e749', '3', 'ddc5635b8b214f7e02c2017c5267bbc1', '52920cc8b04339c4428dffb2879a0c4f'),
('BB8-087', 67::bigint, 'groessen.proportional', 'uebung', 'sach', 'auswahl', 'fe7784eb800ad9a9cde13ff41cdbe644', 'b5ec3aed4ec9a423329c82c1b15d6f85', '0', '372129370261a97664d25bcfcbc69210', '6809acf1b89b04ea1fa10c66dc3e2c0f'),
('BB8-088', null::bigint, 'groessen.verhaeltnisse', 'uebung', 'kuerzen', 'auswahl', 'efea5c3e5adc04aaf4ec7edd6bf04c7d', '980cadb25b2eb226994b304a1605f8c5', '1', '4d4c07d008106826ff18542b7363f352', '20c8796fc13925ee804637ea117ea049'),
('BB8-089', 51::bigint, 'messen.flaechen', 'uebung', 'rechteck', 'auswahl', 'def1277adfdc1609251a24a2ccbfe7fc', 'fe8726870e8b9ae334cabb89ed462753', '0', '892ae69e56c4b7ed2acb2613cb3ca71b', '0d1576e9ed462773dd182bdd5805542a'),
('BB8-090', 93::bigint, 'messen.flaechen_vielecke', 'uebung', 'verstehen', 'auswahl', '4e51391be44d2c3e736d693145e23595', '33a81f34a32b9a9a5b87ad163fa5bf71', '1', 'e535955780064259d03a4f9d3c5d584c', 'f74c31d0648fc6bc5f4b923b10aeeea2'),
('BB8-091', 65::bigint, 'raum.pyramide_kegel_kugel', 'uebung', 'kugel', 'auswahl', 'a37f22ae19dea3d1749c8eaa9ab60123', 'c6d74cda90ddbc3a1b76b552b41bec9f', '0', '4a18db7f0345a622e42cac1018c658f2', '2a2996dc4fc8789cd1b34da596638403'),
('BB8-092', 310::bigint, 'raum.schraegbilder', 'uebung', 'rotation', 'auswahl', '7d12b98d07ef97f2ce1ff60ead2842ac', '28d7db2843a5a5799746b53c75ad0c85', '0', '864ebb70a681c6579743bb6775b69888', '49751d31ecac8f78709b49ac3172f1be'),
('BB8-093', null::bigint, 'sonder.logik', 'uebung', 'verknuepfen', 'auswahl', '7403033e5ce0f27c01bfb8ec0e92126a', '92114de46bf716057d3c1ff8bef4f7d4', '3', '5e5d9b674aefda42d6442c04765f3256', 'c068c7f782efe132f51c89e8ca7a67f5')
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
