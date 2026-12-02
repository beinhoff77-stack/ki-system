-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 7 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-048', 57::bigint, 'geometrie.konstruktion', 'uebung', 'kongruenzsatz', 'auswahl', '253a6217aec9b191f243baddf29b750e', 'f96c756fc48608b3e7be5b25c106db77', '3', 'b0bf4a8b52afc7ca86b7faca08759a7c', 'f631ef9097b7a27ddd6a0cb824d4e9e1'),
('BB8-049', 57::bigint, 'geometrie.konstruktion', 'uebung', 'kongruenzsatz', 'auswahl', '7adf24caba3ea3aff16652a89d1c95ba', 'aedc937a422c2a5dab2de1e66729b133', '1', '04d87006fddce770c91a930a7e159f18', 'c065f09c9ee24f836ee105c45f504baa'),
('BB8-050', 57::bigint, 'geometrie.konstruktion', 'uebung', 'satz_kehrsatz', 'auswahl', 'f1d5d7730f12c9689c9236048ff18f3c', 'c901a77ea7db19ab746c40b282da5edd', '3', 'd0b52ab5b7f0c011412ee576ab535a58', 'c4ebc5459b7d6f3194e5194a10770f62'),
('BB8-051', 58::bigint, 'geometrie.kreis', 'uebung', 'thales', 'auswahl', '35f1b1b7cba03933ed25dbfd3942c127', '8a82e125f6efa0e1498bde651079e3e0', '1', 'd13368673aa5b49b9cc338e50353fb43', '669bd0f90b9f76ceb1a83ca145143002'),
('BB8-052', 48::bigint, 'geometrie.ortslinien', 'uebung', 'sachsituationen', 'auswahl', '0225f48cb825ce7f49207ae1538d9ecf', 'b8f1a51ddcd84e740ea4fd9fe071e2f0', '3', '2ae36eda51cd4ec2df842139564df060', 'c85c615f212ef18e7ba3a924d8cb1513'),
('BB8-053', 48::bigint, 'geometrie.ortslinien', 'uebung', 'verstehen', 'auswahl', '49becb8aba7350d5fef7c0151b211bb5', 'bab744f2181eeeab4c89bfb27319dd87', '2', '5d44aa68cb0b2defaf355d791b3464b7', '26386c12d197e746ed3749743426c422'),
('BB8-054', 48::bigint, 'geometrie.ortslinien', 'uebung', 'verstehen', 'auswahl', '823f8b75f389c10a4dec2e786d079ef5', 'f6fb247038790726599e96e8c45384ea', '0', '5d44aa68cb0b2defaf355d791b3464b7', 'e5176f21e180bc278d1df00bce02fd03')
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
