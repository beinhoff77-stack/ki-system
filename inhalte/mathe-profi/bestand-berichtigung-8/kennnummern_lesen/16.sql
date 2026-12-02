-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 16 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-117', null::bigint, 'zahlen.rationale_exponenten', 'uebung', 'gleichung_exp', 'auswahl', 'cd283685be4e1975091d785d1ed215a4', '0dc47afdaff9813eca1d32d1028e16de', '0', '90b3dec34dc3cecd43c1e91fd41358b7', '5eb84d878a6497ad36b6c9f37fe3c677'),
('BB8-118', 44::bigint, 'zahlen.rechengesetze', 'uebung', 'ueberschlag', 'auswahl', '4007e5b226acc390366e87f4d6398e4f', '7a45f5c3f16f348ee821fdb2abb403dc', '1', '02ea9e78265b88d218fcc481094105c0', '9618fbb6c3e2f0e726edc52e727b64d4'),
('BB8-119', 44::bigint, 'zahlen.rechengesetze', 'uebung', 'umkehraufgabe_mal', 'auswahl', 'a2f032f11c96d9a883eedb611fddf104', 'f69a86e365a24978b72fe5ff9c0f6620', '2', '85c41aeea33ea61d87c80d6282db2d48', '0d8dc57c2588f971e815389e3d91df8c'),
('BB8-120', 4::bigint, 'zahlen.teilbarkeit', 'uebung', 'endziffer', 'auswahl', 'f8f0a00881c447267fd51b05d679716f', 'e8790d7434172e6cf325e7d2e3a65764', '3', '96c3ee468d87c7116f5b31e81eca4150', 'b460c671c7f096e329bcbee06f3ef621'),
('BB8-121', 4::bigint, 'zahlen.teilbarkeit', 'uebung', 'neunerregel', 'auswahl', '43f80ecff9a01ddce7aaf59e4ddcb42e', '2e1f63e654d6a76967f441e3aa71a730', '3', '70a9d2c53320651b3515af453cf24001', '1f38c0297ca3f557c3d45c6fc7168628'),
('BB8-122', 46::bigint, 'zahlen.wurzeln_basis', 'uebung', 'wurzel_dezimal', 'auswahl', 'c2325b3718dd1aeee4142991405634bf', 'fc65d0669cbdfbadacee724c6fe677a3', '1', '129ca0ee8d65832e773d0b80e657ef03', '344385943dcf5cde250df19e7502c4ef'),
('BB8-123', 12::bigint, 'bruch.rechnen', 'uebung', 'dezimal_plus_minus', 'auswahl', '2a5550c49db42cf108a7314490592458', 'faace0e31d36270c12b6062603801594', '0', 'e535955780064259d03a4f9d3c5d584c', '350a5d162796b5af8d7519141bf14445')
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
