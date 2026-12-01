-- Bestands-Berichtigung 7: Vorgänger lesen, Abfrage 3 von 5 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1), kennnummer,
-- kn_gleich (= vom Projektleiter genannte id, sonst null), einheit, freigegeben (true), tipp_gleich/weg_gleich (md5, true), fehlbilder (Zahl), vorrat,
-- in_aufgabe_vtest (false), platz. Suche über Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung.
-- BB7-11 (live 30971): md5 des ALTEN Fragetexts (die Altfassung steht nicht im Repo).
with p(bb, kn, e, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB7-21', null::bigint, 29::bigint, 'sicherung', 'zusammengesetzt', 'zahl', 'de0d703eb6eb1bbd51c345e5ca7a4103', null, '41.1', 'd41d8cd98f00b204e9800998ecf8427e', '31a69bfff123ad3a867322795aadf36a'),
('BB7-22', null::bigint, 29::bigint, 'sicherung', 'zusammengesetzt', 'zahl', '1c7569437d420e9d939625a226791daa', null, '10.3', 'd41d8cd98f00b204e9800998ecf8427e', '4c472c035dbf34089a66e2da647c1b54'),
('BB7-23', null::bigint, 29::bigint, 'sicherung', 'zusammengesetzt', 'zahl', '81b21be6b3fb877a750325888ab57971', null, '28.5', 'd41d8cd98f00b204e9800998ecf8427e', '1a0189392a1f03aff62e6a2c0d6b49b5'),
('BB7-S1', 16543::bigint, 28::bigint, 'uebung', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', 'ea7c9c1dab20d9d5abb99a7affab142e', '0', 'f397438dc84c1bdb71752b9967427ab6', 'c0258b91a0486521930b9718356b62c4'),
('BB7-S2', 16650::bigint, 28::bigint, 'uebung', 'netz', 'auswahl', '48bb18ca9854d27c64009adc95455ee7', '8c6278fea37e34e7693ee29b6bca1b1a', '0', '68335c5dd8d3d1a3043006c8cbb8390b', '1425a8caeb860c0f137ae6fd2dc185e4'),
('BB7-S3', 25855::bigint, 28::bigint, 'uebung', 'netz', 'zahl', '022411190f0ea0d748bde2df97fa3f3d', null, '5', 'adb18f7696d6ca2ca5325c1b1d328be6', '29f5ead6b8e1531bffcffb1ec8fb16e1'),
('BB7-S4', 16598::bigint, 28::bigint, 'uebung', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', 'f55cdf98c72d06846a0d0dbcce0bf7e8', '2', 'f397438dc84c1bdb71752b9967427ab6', '3aa40781e5e7b42f48ae29c2b07e5b3f'),
('BB7-S5', 25873::bigint, 28::bigint, 'uebung', 'netz', 'zahl', '48e6e264da1d1e9dd4be5a99dbd0ba47', null, '4', '43b804aade3b8c5c8d0948fe67624012', '7f2844b4a859652fc48c836fe1803776'),
('BB7-S6', 16656::bigint, 28::bigint, 'korrektur', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', '5d39e5434fc45ff090c7b5e7fa66464c', '1', 'd41d8cd98f00b204e9800998ecf8427e', 'c0258b91a0486521930b9718356b62c4'),
('BB7-V1', null::bigint, 52::bigint, 'uebung', 'quader', 'zahl', '3d562d8b588c720883b0ad3a84f513b6', null, '80', 'f627cf18ba542cc31419ec7cfb31d4c1', 'a40fa29dab28e010340cc128d695cc79')
), t as (
  select p.bb, x.id, x.einheit_id, x.freigegeben, x.reihenfolge, md5(coalesce(x.tipp, '')) = p.mh as tipp_gleich, md5(coalesce(x.loesungsweg, '')) = p.mw as weg_gleich,
         (select count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as fbs,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as in_vtest
    from p join schule.aufgabe x on (p.e is null or x.einheit_id = p.e) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and (case when p.ma is null then x.antworten is null else md5(x.antworten::text) = p.ma end)
     and (p.lo is null or coalesce(x.loesung->>'index', x.loesung->>'wert', x.loesung->>'werte') = p.lo)
)
select p.bb, count(t.id) as treffer, min(t.id) as kennnummer, case when p.kn is null then null else min(t.id) = p.kn end as kn_gleich,
       min(t.einheit_id) as einheit, bool_and(t.freigegeben) as freigegeben, bool_and(t.tipp_gleich) as tipp_gleich, bool_and(t.weg_gleich) as weg_gleich,
       max(t.fbs) as fehlbilder, min(p.pool) as vorrat, bool_or(t.in_vtest) as in_aufgabe_vtest, min(t.reihenfolge) as platz
  from p left join t on t.bb = p.bb group by p.bb, p.kn order by p.bb collate "C";
