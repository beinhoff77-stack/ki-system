-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 9 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-063', 22::bigint, 'gleichungen.lgs2', 'uebung', 'gleichsetzen', 'auswahl', '7288265190d62c6df6431da7296c7043', '4cd06638ab649b488626b41f1773761b', '3', '8a2806d06ae66dd63edf848261c6aac6', '1ec77e9cf4a99bc426a3cbbc9f5bc14e'),
('BB8-064', null::bigint, 'gleichungen.lgs3', 'uebung', 'eliminieren', 'auswahl', '97730065f3e2c24a233d3970af93c075', '8c423af5659069af3090a7e5899f3db1', '2', '25e31ad8e2af26a98da68add841442a3', '38b6ed25c2545371f1222bfc0a6b728f'),
('BB8-065', 5::bigint, 'gleichungen.linear', 'uebung', 'waage', 'auswahl', '8ba07da41a5956aa1cb38eb3feffd80b', '28fb810483ca098bba72ac3271a71d4a', '3', '32b46be1709440c9bab0d0be9713826b', 'c0d451c402801c4ddbc590d895e3475c'),
('BB8-066', null::bigint, 'gleichungen.polynom', 'uebung', 'nullprodukt', 'auswahl', 'e33f23a092abc7c1ed978a5cb4841ab5', '166dfb7489bc6f4346f15a454ac4a0f9', '3', 'e6fa9583f8e4d526537e6c6220d7e842', '2253ac8884bc6ff73ccc614918516435'),
('BB8-067', null::bigint, 'gleichungen.polynom', 'uebung', 'vielfachheit', 'auswahl', '83ab6f087bf95af120ec9969aed25bc9', '966f3f162d033475015bbdda9fcc32c4', '3', 'bb37c98afb5285e2f2be834005099904', 'f07edd6913f31c5cbec7a7cfa3a2cfa9'),
('BB8-068', null::bigint, 'gleichungen.polynom', 'uebung', 'verstehen', 'auswahl', 'cb98c514a662baf309384032b18923a9', '4178a8d67a5bfee8b4957b2196098471', '0', 'e2ae8d465277023bb1cb70154a5c9ce7', '9ed7ae50a375aee2b9770395a714697a'),
('BB8-069', null::bigint, 'gleichungen.polynom', 'uebung', 'verstehen', 'auswahl', '5df7b06d83f346b73996dd9516de0f85', '7a7948a1de3ffd38b8951aeeccdb72d3', '2', 'ecd05679a2f5f7936ebd5e8a3e4870bd', 'd14a2006b4cf1ecf69a12112e33b99b5'),
('BB8-070', null::bigint, 'gleichungen.polynom', 'uebung', 'verstehen', 'auswahl', '305e68458663d0f5bed097a9403bd0a9', '5e635c76d7c3a42af7aa1347eaad00e2', '2', '7f1ae56f9c0d8dee274ee1efaceb5881', '57cec52c63f6bd1b5ee8ecbd0f3f74e4')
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
