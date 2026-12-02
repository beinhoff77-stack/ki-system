-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 5 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-032', null::bigint, 'funktionen.ganzrational', 'uebung', 'graph_term', 'auswahl', '5e320f952daacd7197540ab3befad1b4', '05e8ca280d6841a920338efd5f4f862c', '1', 'fc49b9cf48c04642ceab85133d1f1d3d', 'bfe9a595e04ddaf9ea6b78e97fc79fa0'),
('BB8-033', 15::bigint, 'funktionen.gebrochen', 'uebung', 'achsenpunkte', 'auswahl', 'a8c4b05a2ecd72913b6077c36bdc3354', '8655d3fa8ae56e23360790439f00c800', '2', '78c04d11fa522f1422865bff869eb137', 'ed23b9a52e424a112e0c4a52fc1f2fbc'),
('BB8-034', 15::bigint, 'funktionen.gebrochen', 'uebung', 'achsenpunkte', 'auswahl', '29bd0bf665253597fa7a57247522ac0b', 'abbc88b377875da39502d75e55cec067', '0', '78c04d11fa522f1422865bff869eb137', '2eefff72ce35bc96394f5a65857e15b1'),
('BB8-035', 17::bigint, 'funktionen.linear', 'uebung', 'zwei_punkte', 'auswahl', '3e21b13edb54a93b3735676a1f5dca46', 'b7ac35e6056ef950c68503d1c51725a1', '0', '01a09e859e3e87c7aacec17db7412299', '963e22e639239e307e84ef26d5a99bc9'),
('BB8-036', 17::bigint, 'funktionen.linear', 'uebung', 'zwei_punkte', 'auswahl', '3bf27d7280bcdf29f8fcefac3879b1f7', '18ef6f43ea0bd037ef4eddb6178bbb78', '2', 'ec4aeb6989225216352b8001c648123e', 'f1bc497d8b24d7fb4a4a8eb28459ab75'),
('BB8-037', 17::bigint, 'funktionen.linear', 'uebung', 'aufstellen', 'auswahl', 'ed78985cc33bb6cee3ae7fcc30964359', '11344ed3f6e4b0053a3dd421c08a9c97', '2', 'b7808a22e30292057c9d7ad5861115e5', 'c1829d38bc0f10f3c07c9458f100eacd'),
('BB8-038', 17::bigint, 'funktionen.linear', 'uebung', 'lage', 'auswahl', '03814b9079c7d996d1e7bf282acd1350', '9b54b77720e73e48128eec02c2fd57f9', '1', 'b732c21f7838bb9bd15e819363b4a851', '53493b9e8469dacd6ac251ef20475899'),
('BB8-039', 17::bigint, 'funktionen.linear', 'uebung', 'bueschel', 'auswahl', 'c536788f3b1cd11fa61f639b40a22a23', 'a49eff3d69dace828039c369721aacba', '1', '9953a6ec4cd81d71a1ea9b823bb95f6e', '68d8db60ac22e9d3e4106148b65de104')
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
