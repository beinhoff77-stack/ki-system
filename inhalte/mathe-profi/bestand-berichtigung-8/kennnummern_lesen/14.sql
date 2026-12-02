-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 14 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-102', 35::bigint, 'terme.potenzgesetze', 'uebung', 'potenz_begriff', 'auswahl', '09e4329b00e1b893fbec1198b6b93988', '0521456e26b8d3a0546cff81d1819e5e', '0', '7c60aa39fc5e74ba479302e3c08d50db', '4f2885a2d2933dd02e68e0c4afb41d81'),
('BB8-103', 112::bigint, 'terme.potenzgesetze_ganzzahlig', 'uebung', 'exponent_und_potenz', 'auswahl', 'ebac1e42a1cf41fc6b9f9e3f6ee4a72a', '8c8e1cde068aa2d93110303842f2ceea', '0', 'a8d24a544abea3bb1e9e38cd79a2bb70', 'c3c57fba36c2d1aadd6c2844733c694b'),
('BB8-104', 111::bigint, 'terme.potenzgesetze_natuerlich', 'uebung', 'mal_gleiche_basis', 'auswahl', 'bfb294151ec339d918d0491fa7651bc9', 'c097f13ccd011f05f18be938d48d7b06', '0', 'ccf4663127db81a19c4db5f99d9ae529', 'f786fd1bd76b38892f1a29a1c0406865'),
('BB8-105', 72::bigint, 'terme.quadratische_extreme', 'uebung', 'optimierung', 'auswahl', 'a560d4aad5dceaa10be945bc2fefae65', 'ae2808b9ab8a85da592de7df4eafe865', '2', '58c199afbf2cdff023f856487a905f0d', 'c4d5914f806233095c241eb6075caa20'),
('BB8-106', null::bigint, 'trigo.allgemein', 'uebung', 'additionstheoreme', 'auswahl', '07dea17bb022cfd3b07d221f470854ae', '0b7c5f1ec8e054c4f119f1cce7a41410', '2', 'a14807567c121f030024fec37225111b', '3590307a55ce24e7a6c6ac7d8eda3b80'),
('BB8-107', null::bigint, 'trigo.allgemein', 'uebung', 'kosinussatz_seite', 'auswahl', '238f7ef6b5ceb524b857f03bec71425d', 'a3591070f40f183893bf437574a9ec29', '1', '695f699f70b7c4c2bf483070baaa9e45', '4d2b550909b36eba61bcfd1d12436a61'),
('BB8-108', null::bigint, 'trigo.allgemein', 'uebung', 'kosinussatz_winkel', 'auswahl', '97a3552e4360fa7eedd6f4007f79cbb9', '11c0633abce25ca561743c3294673095', '3', '29bd0bc6d58c3207ef50c3b9550a00fa', '7eed5cb0fee6c38679b9498f7c613194')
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
