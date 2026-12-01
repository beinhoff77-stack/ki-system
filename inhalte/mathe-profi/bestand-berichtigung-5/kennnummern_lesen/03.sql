-- Bestands-Berichtigung 5: Kennnummern lesen, Abfrage 3 von 4 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1), kennnummer, einheit,
-- freigegeben (true), tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), vorrat, in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung; exakte Gleichheit prüft der Probelauf.
with p(bb, e, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB5-25', 29::bigint, 'sicherung', 'flaeche', 'zahl', '24825d6c09cadb5644da0af184930f29', null, '2123.7', 'd41d8cd98f00b204e9800998ecf8427e', '5db06aedfc863b656222b0f8e9654722'),
('BB5-28', 29::bigint, 'korrektur', 'sektor', 'zahl', '5c831653fce2595789c087476c00964e', null, '316.8', 'd41d8cd98f00b204e9800998ecf8427e', 'cb5b0bbb4a4d22a04799df0f34eda764'),
('BB5-29', 29::bigint, 'sicherung', 'sektor', 'zahl', '5a48fe4e5020fbcf5f15209b1053f924', null, '307.9', 'd41d8cd98f00b204e9800998ecf8427e', '6e26a2da2c67776ece8ca68a3146e7d9'),
('BB5-30', 29::bigint, 'uebung', 'sektor', 'zahl', '4b898c337dd356f0e01833fb13ed50b8', null, '3017', '9f59e4f01a9742b7310727a90a49b9af', 'ff1582ad3ed1e7f2fdbd22cd5a3029be'),
('BB5-33', 29::bigint, 'uebung', 'zusammengesetzt', 'zahl', '3b6ad2d4fbca794ab73929716bf785cd', null, '452.4', '6c9f31e5cd80f335a07d2666cd3ea948', 'd76e57b79c70270cb03054bb65170508'),
('BB5-35', 29::bigint, 'uebung', 'zusammengesetzt', 'zahl', '4308af0d4fcb9e13bbde4c34754eff02', null, '603.2', '6c9f31e5cd80f335a07d2666cd3ea948', '97634c3f45edba790f725cb0f5144993'),
('BB5-36', 29::bigint, 'sicherung', 'zusammengesetzt', 'zahl', '0978597f9fdc97283e50d3794a9ea4c6', null, '9617', 'd41d8cd98f00b204e9800998ecf8427e', 'fac97d3d47975c2df4821e01ebf52b59'),
('BB5-37', 94::bigint, 'uebung', 'zylinder_oberflaeche', 'zahl', 'f9e81b63bc2e98a2ada43fc233ce7302', null, '5655', 'b8d37f4f17ddc7e70134ab6ae2eb9ed9', '9d2dc7ab5212092cbc03d50bac47ea7a'),
('BB5-38', 304::bigint, 'uebung', 'erkennen', 'auswahl', 'e1053c90df2bbdfc3399d7898ce33ea9', '42bd95aae92ef14c56b1cce647b77651', '1', '1ce68275bc5a993847cfe25b05c3a804', '7bc81e18ff4d1f12b27ce3df2866c7b1'),
('BB5-39', 67::bigint, 'bonus', 'geschickt', 'zahl', '6722179dcf60a1bd7ca4690a2ad38221', null, '63', '7ac77fbc2b95a3807249ffdec0a5f725', '2f8d3a262eb8fbc16837edfd539724c7'),
('BB5-40', 21::bigint, 'uebung', 'pruefen', 'auswahl', '631f63bd616da37b89d4cfec1e3dd5b6', '9b9fed17d06ede077c81a7719029552d', '2', '6f2d50e0197c2b3ff3d6783dce57939e', 'c1b0d9743cfceae8bf205fcb2002deff'),
('BB5-41', 53::bigint, 'uebung', 'grenzen', 'zahl', '33db3dcb3a870dbded6bdb33cd43208d', null, '4', '66220fe2db5ad9c95cbb65977498b274', '047105229ad36057cc9536336c56f5fe')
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
