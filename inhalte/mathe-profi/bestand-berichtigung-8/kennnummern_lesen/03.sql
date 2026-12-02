-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 3 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-016', 56::bigint, 'daten.boxplot', 'uebung', 'kennwerte', 'auswahl', '1162f6d64847d25e113c8039db720a78', '9bf57521aee7f03b158fdb4484a1bc6c', '1', '2b978295883e01c8e94b3e2ed179de98', '757ddfe1d6dc68b3de819aa1dd427e74'),
('BB8-017', 56::bigint, 'daten.boxplot', 'uebung', 'kennwerte', 'auswahl', 'b9e783b7f05ed517b62d8f8b2f27b6bb', '992d3bc28c7f1471beb64bdb7a9f3c85', '2', '44de8fca5b79ed0c777e740266af7823', 'ff388426f365605d32437383a867ea5f'),
('BB8-018', 56::bigint, 'daten.boxplot', 'uebung', 'mittel_median', 'auswahl', '4029ea8ac10e2dea5b75a3dffd224b0a', 'a9fd6b90ba53891975cc4db0deb31c52', '0', '667f253c31befeb9dee00a895a7db356', '5e4e728ff34d3d94afa4503e57cceb94'),
('BB8-019', 56::bigint, 'daten.boxplot', 'uebung', 'mittel_median', 'auswahl', '3023fc38546d20e35cfe648179b942ed', 'c5ea14edfe8772805b50238c75a6fe8d', '0', '51c0ae888051715b51d94f7da89eba18', '3a69c07dabd671bff9758fd0774c4d2e'),
('BB8-020', 56::bigint, 'daten.boxplot', 'uebung', 'quartile', 'auswahl', '3c0f8ade53d39bcf4905c8348155c82f', 'd7c691ac4565140e3325428f6ff23e52', '3', '6d1e52238317d34cef5d4a757728f018', '75e10cefedcceed07323c7db6576b03f'),
('BB8-021', 13::bigint, 'daten.darstellen', 'uebung', 'irrefuehrend', 'auswahl', '17155e277780bb733f29f2cb8b195524', '186d61275991f04f05a8485beb492b73', '2', 'd7e75e38d9396d0b28fb8e22f2549f4d', 'e132c983411924fe41be93226efa4531'),
('BB8-022', 14::bigint, 'daten.kennwerte', 'uebung', 'mittel_tabelle', 'auswahl', 'e127f3d10e90be9cc54181041810c1a9', '975aa27793e1763f1deceb3af01c25ca', '2', 'c201a87fb25b631e852b4641bda40eca', '4646dd2dbc4357232fc235bf9bf9ab27'),
('BB8-023', 14::bigint, 'daten.kennwerte', 'uebung', 'mittel_rueckwaerts', 'auswahl', '4785fde8e76982be02573329e4b7711a', 'f0b30c43c5bcd87778ec85d359590452', '2', '5e577fcf2a3c12e8b745f74a74623b4d', 'b09cdcc65c390c1f86757c718429d51c')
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
