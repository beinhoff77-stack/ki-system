-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 11 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-078', null::bigint, 'gleichungen.reinquadratisch', 'uebung', 'umformen', 'auswahl', '8f8ff48bc4baca00a5eb9cd38ccfbcf5', '09c438ee42770a761f8ca9bb5d702da8', '0', 'aececab4e4445cd01c5c5ac84f653a0b', '63262fa7fd573f6cc49f6ae8273fc892'),
('BB8-079', null::bigint, 'gleichungen.trig', 'uebung', 'kosinus', 'auswahl', '3292c4fa32558ce1d5f7d90c13f7feae', '1d8327bc5d5820eefadae6dfbef05271', '0', '6f57516398ab6e080a8f624d2c7e1437', '739aa0df2ea7dac51f6b8e50e193177f'),
('BB8-080', 27::bigint, 'gleichungen.ungleichungen', 'uebung', 'umformen', 'auswahl', '52279a62ed79e50b6d49f018b7b80bac', 'c5a49c3e0257832f4c119bef4ad6d021', '3', 'ad3c634dcb7dcc844ab36604aff2d082', '4854081b677b36595065a78635cb205d'),
('BB8-081', 27::bigint, 'gleichungen.ungleichungen', 'uebung', 'sachaufgabe', 'auswahl', '12d017c2a4bb8be481276d8b03419fed', 'dc10a2cfc3d16fefa4437516aab88d14', '3', '9c8e53b374aa0873daaab0f0298a87ed', 'c6a856af67b7ce27bfd4383634f57b35'),
('BB8-082', 75::bigint, 'gleichungen.wurzel', 'uebung', 'quadrieren', 'auswahl', '8abb26f00c96499a36ee343399212ed7', '8d444806a8ddfea573e2b08bfa959527', '0', '64b388abc14f7f5600063a8b90755271', '7a6db5c393d34c7ec8c12a3b3f71b9b5'),
('BB8-083', 75::bigint, 'gleichungen.wurzel', 'uebung', 'isolieren', 'auswahl', '50f788b77be9b964dd23e40405f05f12', 'e48a36c7222c9d297166bb17bac27593', '0', '6eb1fb09ac68bc48a0bda04641b17035', 'e98ed00a0de35d6677f20df57a8ef1f5'),
('BB8-084', 75::bigint, 'gleichungen.wurzel', 'uebung', 'probe', 'auswahl', '1b7cde6b8b8d53558c15db5c9dc88acf', 'bd8887b9a40696a224956ea606698d75', '3', '488f8509dd08170d6bbe8165bb01c831', '123557edc8abe148491631cd6ea73606'),
('BB8-085', 7::bigint, 'groessen.indirekt', 'uebung', 'graph', 'auswahl', '3b06c0e06a3f6cf23c8c662cb39bcde9', '71168e5ddd896870fe06de863b2cf727', '3', 'cbf7a1f21ad46d3b946b8a28a79ebc81', '318260a9438086d385f53c2874b5eb40')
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
