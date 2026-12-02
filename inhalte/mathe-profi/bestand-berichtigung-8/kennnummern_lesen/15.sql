-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 15 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-109', 38::bigint, 'trigo.rechtwinklig', 'uebung', 'beziehungen', 'auswahl', 'a863c32676edb1a3c8a67ef15b16f8f9', 'df2710417c59f41a684bd7dad866e507', '3', 'a1a772f6b33f82ac7b576764158aa255', '5018fbf96c6f385404292ced048cae4f'),
('BB8-110', 38::bigint, 'trigo.rechtwinklig', 'uebung', 'anwendung', 'auswahl', 'e919b2e0c3e988ba05d2624a6bdf6a7a', '006813cb77149cb466ee4e29726e4017', '1', 'a5470797d4e5a05cf25791f022757612', '3c1b0e790585c8b25584ecfef024cc5f'),
('BB8-111', 39::bigint, 'zahlen.ganz', 'uebung', 'verstehen', 'auswahl', '30cde32a138a5bf116551286546b3bed', '890289778640743d5758f0e4cbb1a229', '1', '9d65369946613e4968259a3142b40d46', 'b8d819dbd2816d8a839ee5d7da27a080'),
('BB8-112', 39::bigint, 'zahlen.ganz', 'uebung', 'verstehen', 'auswahl', '6e9a8e9118d52ed661bcc3837b3fe2c3', '13e8399f20250c6ca17b2d2246de39c2', '2', '9d65369946613e4968259a3142b40d46', '608a07d4328daaa1eb47e459cd4456cc'),
('BB8-113', 39::bigint, 'zahlen.ganz', 'uebung', 'zahlengerade', 'auswahl', 'feb1f06e70b14696d0d6ff242056d477', 'c16790b957350a920a612f916fd88cd3', '1', 'cdc8960057579cc343eddc08a40104c7', '1c183e6c6af0b7f6195367321af01f6a'),
('BB8-114', 41::bigint, 'zahlen.potenzen_basis', 'uebung', 'vertauschen', 'auswahl', '7f44d61e96f68212126272299858a328', '0912427fcdeeac514d8110dac009cfa4', '1', 'b1e7c7c06495508ad44d6e2cd204f8b2', 'a31494bc2c75c6f7dbf385e6caab0c59'),
('BB8-115', 42::bigint, 'zahlen.potenzen_zehner', 'uebung', 'zehnerpotenz', 'auswahl', 'e9a5783bd1930a740946bf793062323f', 'd2a1853753d705a9153ed958c35b0e3b', '2', '8dc855e800557124eff92d7266cdd399', '0774628d5a5ea2414c7b7733ce13f7a3'),
('BB8-116', 42::bigint, 'zahlen.potenzen_zehner', 'uebung', 'vorsilben_gross', 'auswahl', 'a0d8bfdb7c1fff52b095e0baab919e60', '72122131eb1710eb560e41378b0d278d', '1', '85ce0e42286b02e0af650e018ac18d3e', '7fb5ae44913bd3d1dbbc5c371dd608ca')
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
