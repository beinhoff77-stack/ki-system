-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 1 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-001', 8::bigint, 'abbildungen.aehnlichkeit', 'uebung', 'bildgerade', 'auswahl', '580fa41db22de9fd0cc528bc4c8cc2b9', '2f6351ba8c08258fc50b0f7d07d03485', '0', '0d202dbfdd89bf561d7eabe314c98074', '453caf29baa2f71ae8a1f565b96380b8'),
('BB8-002', 68::bigint, 'abbildungen.determinanten2', 'uebung', 'dreieck', 'auswahl', '060eee272afac1e0658649810a44aa6b', '0d24ebef64224114cd57c24b2d966319', '3', '3983b6741edb79aa53d151754cd23722', '4fab578f85bda681ea4f27232cbe4f39'),
('BB8-003', 68::bigint, 'abbildungen.determinanten2', 'uebung', 'vieleck', 'auswahl', '73213916a9e379e92d6a89de5852bc10', 'd2919954b08aeb7613920813a28eddb0', '1', '76e84140a26383cf1307fc3ffe588ad6', '8929bade7b365688dfdfa886f4ca42ed'),
('BB8-004', 68::bigint, 'abbildungen.determinanten2', 'uebung', 'vieleck', 'auswahl', '490272fbf221358306455d910205f051', '4ddd5f2e8a9660a869bfb1cf976e8135', '0', '38c3fd124fcf47c4c34c9b0803409d97', '5086b8e93cb850ec58e6895512b1e026'),
('BB8-005', 54::bigint, 'abbildungen.kongruenz', 'uebung', 'symmetrie', 'auswahl', 'b31991beb89f0a281cafd211e9cd56aa', 'b13dc832ef460fb0afda882a6eb8efb5', '0', 'b72e0590449bc87799fe565aaf7eda33', 'd848cd6f9fbd594d6d7b410c4e4603d6'),
('BB8-006', null::bigint, 'abbildungen.vektoren', 'uebung', 'bildpunkt', 'auswahl', 'a6d9e8c0f187821a5f1c984cf7b0f84d', '1256ff0f9dabb3df255b10c334756774', '0', '8493ee21172e10345a8335c18350deeb', '8d5127f4c82efa1ec0e96b0d2770143d'),
('BB8-007', 9::bigint, 'bruch.brueche', 'uebung', 'zahlbereiche', 'auswahl', 'ef5027c435aace66df486a4c1bd2af41', '6cf1d0b6b524c21fdff90c084814b715', '0', 'b62add298c23cf0431a2f865bf8a2fc3', '98ddffba34f0c6cd0e92c4c224e8e4b1')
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
