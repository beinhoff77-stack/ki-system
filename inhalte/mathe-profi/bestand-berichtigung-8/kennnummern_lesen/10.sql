-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 10 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-071', null::bigint, 'gleichungen.potenz', 'uebung', 'gerade', 'auswahl', '90edc0033883a9ed555ffade5b19bedf', 'af93a4f614a98259a7ecd8dc7ffdb269', '0', '8341d046315faeac571327507763f3ef', 'aaa0af875cb5b193ca934666713cca78'),
('BB8-072', null::bigint, 'gleichungen.potenz', 'uebung', 'sachaufgabe', 'auswahl', 'ec8e0eaffc00c98006cd4f973556c683', '207caf4f84f308fe1cf385958331077b', '1', '966161b477a9966dc075983216d99e5b', 'f16683987a304569b08c2f59c51d5a26'),
('BB8-073', 25::bigint, 'gleichungen.quadratisch', 'uebung', 'faktorisieren', 'auswahl', '1efedd5c3c36b508dae7f26a2d3d1cd4', '77ee4a8b99b4953fa07c6e9917a69321', '0', '4e9378b22679492f2289271cc52f830b', '34a3dfdc9a153b9f93a97841de4c6226'),
('BB8-074', 25::bigint, 'gleichungen.quadratisch', 'uebung', 'ergaenzung', 'auswahl', '2921d8d41a6333501cb89619c0e22187', '7c4fb3020631fa6feead2b47bd364288', '2', '6ca1f8fe4a91dec84b40e3adc98dab21', 'eca8ee59e0577cb1e7a9ac1a1e18f234'),
('BB8-075', 25::bigint, 'gleichungen.quadratisch', 'uebung', 'loesungsformel', 'auswahl', '06ed4610a0fac719fb205927303229ab', '9d0eb7948d83aba501f6fbe514bc326c', '0', '2e580631427b5115d088aba3b168c53d', '850860adb54ccf775a80b13c7da1f45d'),
('BB8-076', 25::bigint, 'gleichungen.quadratisch', 'uebung', 'sachaufgabe', 'auswahl', '1ee998a3eba18c9f24e6424bf7a91722', '1dee10146afa3c8dfab60efd97afeea1', '1', '6a0e0a227a22d680d40248b0f4f12022', '5673949c51aa5eb7a352c9d7a138c1f5'),
('BB8-077', null::bigint, 'gleichungen.reinquadratisch', 'uebung', 'schaetzen', 'auswahl', 'dfe918ffb576fdf6b06a80c7f339b2eb', '56e61eec7e8b19b90401b5d449a89720', '3', 'd619d6523801b8b7d6a1888fb6d7313d', 'ed71d1520f73d94abc9cdedb74b448ab')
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
