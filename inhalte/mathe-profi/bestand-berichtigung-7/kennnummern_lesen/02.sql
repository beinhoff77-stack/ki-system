-- Bestands-Berichtigung 7: Vorgänger lesen, Abfrage 2 von 5 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1), kennnummer,
-- kn_gleich (= vom Projektleiter genannte id, sonst null), einheit, freigegeben (true), tipp_gleich/weg_gleich (md5, true), fehlbilder (Zahl), vorrat,
-- in_aufgabe_vtest (false), platz. Suche über Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung.
-- BB7-11 (live 30971): md5 des ALTEN Fragetexts (die Altfassung steht nicht im Repo).
with p(bb, kn, e, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB7-11', 30971::bigint, 86::bigint, 'uebung', 'verstehen', 'auswahl', '16dfbaf9062ce47f98747caae92723e9', '223ba8345809c2e0c3b814f954d08208', '2', '1899e77772185cc330df8327ec1327a4', 'f0b46f46468da5bb61bc2dec2e667cbf'),
('BB7-12', null::bigint, 29::bigint, 'uebung', 'zusammengesetzt', 'zahl', 'e27de590bec38f86bfae9f52d9b86b9e', null, '55.9', '040fd7662f22fbb1d91f1bc4fb1501ce', 'ff510dea41418ec886258132226640de'),
('BB7-13', null::bigint, 29::bigint, 'uebung', 'zusammengesetzt', 'zahl', '6afc8e84eff561136d12e6c75d2cb963', null, '34.5', '040fd7662f22fbb1d91f1bc4fb1501ce', 'a3c9f7f92d63baa6776a034d9b9d44eb'),
('BB7-14', null::bigint, 29::bigint, 'test', 'zusammengesetzt', 'zahl', 'c64abde87b227e8c5163126d4a7daf1f', null, '18.3', 'd41d8cd98f00b204e9800998ecf8427e', '2b424bbe5b8258b53d79ebf1f199795c'),
('BB7-15', null::bigint, 29::bigint, 'korrektur', 'zusammengesetzt', 'zahl', '5a74ba18831ee2ef448ba89626c21f4f', null, '2.6', 'd41d8cd98f00b204e9800998ecf8427e', '4f3ef70d81aa52e23d8182412f7b120e'),
('BB7-16', null::bigint, 29::bigint, 'korrektur', 'zusammengesetzt', 'zahl', 'b4bfa1fdbfe473a56f835546b8006f6d', null, '64.2', 'd41d8cd98f00b204e9800998ecf8427e', '0cd2c8fc58876b99517a0127a2b99cdc'),
('BB7-17', null::bigint, 29::bigint, 'korrektur', 'zusammengesetzt', 'zahl', '0e1b3107d44874984ca2e6934092b606', null, '48.2', 'd41d8cd98f00b204e9800998ecf8427e', '1d1c215dfadc13dddf5a95165965aa6c'),
('BB7-18', null::bigint, 29::bigint, 'sicherung', 'zusammengesetzt', 'zahl', '1743492d6f4ab1d4e47da16b2339ae2d', null, '14', 'd41d8cd98f00b204e9800998ecf8427e', 'c0ac6c1e26febc578bab1ad51be46886'),
('BB7-19', null::bigint, 29::bigint, 'sicherung', 'zusammengesetzt', 'zahl', '634afec94c9a90b8422a6b1afc76fbd8', null, '23.1', 'd41d8cd98f00b204e9800998ecf8427e', 'a009210328382fafe0cb4cdbebfff294'),
('BB7-20', null::bigint, 29::bigint, 'sicherung', 'zusammengesetzt', 'zahl', '42f6489496bfa3420181f8b280f41498', null, '7.1', 'd41d8cd98f00b204e9800998ecf8427e', 'c6b3782694f0a27e56ebf569b307f90c')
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
