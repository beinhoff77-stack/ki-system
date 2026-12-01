-- Bestands-Berichtigung 5: Kennnummern lesen, Abfrage 1 von 4 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1), kennnummer, einheit,
-- freigegeben (true), tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), vorrat, in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung; exakte Gleichheit prüft der Probelauf.
with p(bb, e, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB5-01', null::bigint, 'uebung', 'achsenpunkte', 'zahl', 'ecbd7e0607782e577a756407fc64e2d8', null, '161', '7d3ad09307de2f7ab374d28f3aebc126', 'ca82ae37f1032711f78a6ca1ce8a96ec'),
('BB5-02', 6::bigint, 'uebung', 'ohne_loesung', 'zahl', 'eb740599b7330f7930f6a40fa2fb1a8e', null, '0', '38003a94170ae7c0a22630e02b52602a', '07177240620ba6f872a93e920912a1d9'),
('BB5-03', 21::bigint, 'uebung', 'ein_schritt', 'auswahl', '46272ffd2fa70107c17eba3a56f64862', 'e574d65021e5eb39fb8bbdaab9a020cc', '3', '4b72569be83eeeb10d4da519e090fb73', 'cc8d548a61d9a0b512e88319ae6dc724'),
('BB5-04', 67::bigint, 'bonus', 'dreisatz', 'zahl', 'f4639e212392761f7b6804b047815bfb', null, '8', 'c886974b53c9a444e66b37870be51750', '728db440332704d5d8b2f084845f1268'),
('BB5-05', 29::bigint, 'uebung', 'sektor', 'auswahl', '5bc547d8b480978abc963e3eaf9dedcb', 'e15d436efcfb75ad4517f80abd5e6d4e', '1', 'd75c8c5d97af6aaddf44555f304ed452', '0db79fd9e4619d861412cd5484b1e663'),
('BB5-06', 28::bigint, 'test', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', 'f55cdf98c72d06846a0d0dbcce0bf7e8', '0', 'd41d8cd98f00b204e9800998ecf8427e', '05c435b7e33fb18b0e2bd39a860bd9ac'),
('BB5-07', 28::bigint, 'korrektur', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', '4b42ec31a067fb8ce50eb41c27ed8c5f', '3', 'd41d8cd98f00b204e9800998ecf8427e', '05c435b7e33fb18b0e2bd39a860bd9ac'),
('BB5-08', 28::bigint, 'sicherung', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', 'd06dd7e6d37b3a1e8514fed16636e083', '2', 'd41d8cd98f00b204e9800998ecf8427e', '05c435b7e33fb18b0e2bd39a860bd9ac'),
('BB5-09', 28::bigint, 'sicherung', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', 'cd07959791ff5859d55b7a6d3db83fd8', '0', 'd41d8cd98f00b204e9800998ecf8427e', '05c435b7e33fb18b0e2bd39a860bd9ac'),
('BB5-10', 31::bigint, 'sicherung', 'rel_haeufigkeit', 'zahl', 'beb31ec0fa82775fc63b097630679814', null, '0.37', 'd41d8cd98f00b204e9800998ecf8427e', 'c37701e738763125e1c6adc638619e8c'),
('BB5-11', 31::bigint, 'uebung', 'rel_haeufigkeit', 'zahl', 'e536392d910464bf8469d08dff3caa42', null, '0.25', '9a8dbe012a3ad2eb8555abea29bf7406', '4620991ab74bb97227181efffe20e249')
), t as (
  select p.bb, x.id, x.einheit_id, x.freigegeben, md5(coalesce(x.tipp, '')) = p.mh as tipp_gleich, md5(coalesce(x.loesungsweg, '')) = p.mw as weg_gleich,
         not exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as keine_fb,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as in_vtest
    from p join schule.aufgabe x on (p.e is null or x.einheit_id = p.e) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and (case when p.ma is null then x.antworten is null else md5(x.antworten::text) = p.ma end)
     and (p.lo is null or coalesce(x.loesung->>'index', x.loesung->>'wert') = p.lo)
)
select p.bb, count(t.id) as treffer, min(t.id) as kennnummer, min(t.einheit_id) as einheit, bool_and(t.freigegeben) as freigegeben,
       bool_and(t.tipp_gleich) as tipp_gleich, bool_and(t.weg_gleich) as weg_gleich, bool_and(t.keine_fb) as keine_fehlbilder, min(p.pool) as vorrat,
       bool_or(t.in_vtest) as in_aufgabe_vtest, format('"%s": %s,', p.bb, coalesce(case when count(t.id) = 1 then min(t.id)::text end, 'null')) as eintrag
  from p left join t on t.bb = p.bb group by p.bb order by p.bb collate "C";
