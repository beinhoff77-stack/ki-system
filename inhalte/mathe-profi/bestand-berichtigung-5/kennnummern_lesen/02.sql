-- Bestands-Berichtigung 5: Kennnummern lesen, Abfrage 2 von 3 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1), kennnummer, einheit,
-- freigegeben (true), tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), vorrat, in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung; exakte Gleichheit prüft der Probelauf.
with p(bb, e, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB5-13', 309::bigint, 'sicherung', 'laplace_pruefen', 'zahl', '10b501eef5b41f0187326be03a9a956e', null, '0.25', 'd41d8cd98f00b204e9800998ecf8427e', 'c39e60e526af88bcae0056dd781da5e1'),
('BB5-14', 309::bigint, 'uebung', 'laplace_pruefen', 'zahl', 'e1586a21bc4e7efb07824d994bac35d6', null, '0.125', '739ac40ac469eb45d41265120bfd2c1f', 'db62486bcac4a76c4ae3408e45f94cf7'),
('BB5-15', 50::bigint, 'uebung', 'verstehen', 'zahl', '4115194b529b83328b9c3e159f7b5378', null, '83', '9bb0fdf3f2655c4d512f6807b312ac87', '19d925fdfb3fd342476748d1eab64ee7'),
('BB5-16', 29::bigint, 'uebung', 'umfang', 'zahl', 'fe20dacc59f0989d7f0abceade3351ba', null, '370.7', 'b4d042cd7bbea2b03265cf92145ff006', '79f5cc274558ceda23e9de7613cdca55'),
('BB5-18', 29::bigint, 'sicherung', 'umfang', 'zahl', '5a551e466b6e2cdb7bf420e4a97247ce', null, '465', 'd41d8cd98f00b204e9800998ecf8427e', '0575d434b348b6f75ac861615e674a3b'),
('BB5-19', 29::bigint, 'uebung', 'flaeche', 'zahl', '65ce365110286d3788527d372f355f4e', null, '706.9', '254decbb55cee00f0d94c24b56288649', 'ecbf154fc8d0b94d35842eb3cd5485b2'),
('BB5-20', 29::bigint, 'korrektur', 'flaeche', 'zahl', '7cd2592a1b29254b006d0b1d37e4d3d6', null, '1385.4', 'd41d8cd98f00b204e9800998ecf8427e', 'a6860f328260b74cfe42f8b0c64e86fa'),
('BB5-21', 29::bigint, 'korrektur', 'flaeche', 'zahl', 'b744310b14326eae2967b5c0383b4a4b', null, '2463', 'd41d8cd98f00b204e9800998ecf8427e', '94418b3a4127133e3d86c83ee9655853'),
('BB5-23', 29::bigint, 'uebung', 'flaeche', 'zahl', '62b0c41adccefc620b38f1ae6d762788', null, '907.9', '2d07e6cfa8371afb3f426f9bb95160a1', 'ff4f11cadc3032050899239c4f85df46'),
('BB5-25', 29::bigint, 'sicherung', 'flaeche', 'zahl', '24825d6c09cadb5644da0af184930f29', null, '2123.7', 'd41d8cd98f00b204e9800998ecf8427e', '5db06aedfc863b656222b0f8e9654722'),
('BB5-28', 29::bigint, 'korrektur', 'sektor', 'zahl', '5c831653fce2595789c087476c00964e', null, '316.8', 'd41d8cd98f00b204e9800998ecf8427e', 'cb5b0bbb4a4d22a04799df0f34eda764'),
('BB5-29', 29::bigint, 'sicherung', 'sektor', 'zahl', '5a48fe4e5020fbcf5f15209b1053f924', null, '307.9', 'd41d8cd98f00b204e9800998ecf8427e', '6e26a2da2c67776ece8ca68a3146e7d9')
), t as (
  select p.bb, x.id, x.einheit_id, x.freigegeben, md5(coalesce(x.tipp, '')) = p.mh as tipp_gleich, md5(coalesce(x.loesungsweg, '')) = p.mw as weg_gleich,
         not exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as keine_fb,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as in_vtest
    from p join schule.aufgabe x on (p.e is null or x.einheit_id = p.e) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and (case when p.ma is null then x.antworten is null else md5(x.antworten::text) = p.ma end)
     and (p.lo is null or coalesce(x.loesung->>'index', x.loesung->>'wert') = p.lo)
)
select p.bb, count(t.id) as treffer, min(t.id) as kennnummer, min(t.einheit_id) as einheit, bool_and(t.freigegeben) as freigegeben,
       bool_and(t.tipp_gleich) as tipp_gleich, bool_and(t.weg_gleich) as weg_gleich, bool_and(t.keine_fb) as keine_fehlbilder, min(p.pool) as vorrat,
       bool_or(t.in_vtest) as in_aufgabe_vtest, format('"%s": %s,', p.bb, coalesce(case when count(t.id) = 1 then min(t.id)::text end, 'null')) as eintrag
  from p left join t on t.bb = p.bb group by p.bb order by p.bb collate "C";
