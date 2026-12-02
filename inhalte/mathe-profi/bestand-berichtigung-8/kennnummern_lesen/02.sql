-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 2 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-008', 9::bigint, 'bruch.brueche', 'uebung', 'verhaeltnis_kuerzen', 'auswahl', 'efea5c3e5adc04aaf4ec7edd6bf04c7d', '980cadb25b2eb226994b304a1605f8c5', '1', '4d4c07d008106826ff18542b7363f352', '20c8796fc13925ee804637ea117ea049'),
('BB8-009', 10::bigint, 'bruch.dezimal', 'uebung', 'stellenwerte', 'auswahl', '3101382eeb842a2797b315720f796f30', '16a38b2e489edbbf554c1732546fb8f8', '2', 'a100e04de9ca28b2db16df9cb9aa26a3', '36b619fd68a72ea1b9a202889cb84c9f'),
('BB8-010', 10::bigint, 'bruch.dezimal', 'uebung', 'verstehen', 'auswahl', '9ba8eaea7f1a0cd457abfd1d59f3273e', '2e75824dd5c405276d86bfd05a60e290', '0', 'fd1675ace4dd27d9ae5acbc7980adc38', '5d31c31ed5604d9e5444952961d0d843'),
('BB8-011', 11::bigint, 'bruch.prozent', 'uebung', 'prozentsatz', 'auswahl', 'd2959780ea52bc2b9dfb89ad030aed42', '972345a436f66c9a72366a9b2b976553', '2', 'f5ff118b6c9f20f094736c8f950ed2be', '0af3e15d956429f80cc0ad2d3d660992'),
('BB8-012', 12::bigint, 'bruch.rechnen', 'uebung', 'vorzeichen', 'auswahl', '41f2a8941901688fad60e62a63a75e07', '6110a1dbb63c38e6919ff1bbd1b9f421', '0', '5e577fcf2a3c12e8b745f74a74623b4d', 'e19f9b7c580e7dd74837f85114551b6a'),
('BB8-013', 12::bigint, 'bruch.rechnen', 'uebung', 'dezimal_mal', 'auswahl', 'e8abbcdedc67b97871fc03dd23e3b2e2', '08287411d76bf7cba3975a44bea4125f', '1', 'c6178b284597203e9d5505781724a731', '70466c530683f6e248b78bbd43c5fa59'),
('BB8-014', 12::bigint, 'bruch.rechnen', 'uebung', 'gemischt', 'auswahl', 'bfc1fda16ebbec8a7675952315c14c9f', '56b7302e8e86d2237d8ea05151568bdd', '2', 'f4eaa82dc654e2a7ae01b97d4d83f810', 'a27b38df729eb089c1d7db1701cb03e4'),
('BB8-015', 12::bigint, 'bruch.rechnen', 'uebung', 'brueche_mal', 'auswahl', '24866503d03eb473bad01e7c16c8cd47', '02ba3f3d1ab0aebd6916e21862176c58', '1', 'a8b588f6c7b0a754b3531d167f638b31', '8d1b67815dc4647630fb69f80c387784')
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
