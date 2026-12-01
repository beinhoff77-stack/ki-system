-- Bestands-Berichtigung 7: Vorgänger lesen, Abfrage 1 von 5 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1), kennnummer,
-- kn_gleich (= vom Projektleiter genannte id, sonst null), einheit, freigegeben (true), tipp_gleich/weg_gleich (md5, true), fehlbilder (Zahl), vorrat,
-- in_aufgabe_vtest (false), platz. Suche über Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung.
-- BB7-11 (live 30971): md5 des ALTEN Fragetexts (die Altfassung steht nicht im Repo).
with p(bb, kn, e, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB7-01', null::bigint, null::bigint, 'uebung', 'einsetzen', 'zahl', '89653fa46cd14f29eed9208c4302f65e', null, '7.8', 'c26bd968bc707ea4d03373dd15aad34f', 'fe2de4c3f6588447a57dfe629fa93c30'),
('BB7-02', null::bigint, 7::bigint, 'uebung', 'sach', 'zahl', 'e01cc2135df4fb7bbcf36d864df91e6d', null, '50', '7284974c1bde05db07625ab820475237', '76e1219fa6173f71d4ed4e962e6c8be7'),
('BB7-03', null::bigint, 7::bigint, 'bonus', 'sach', 'zahl', 'd5fa92329cc31cae3b78bf723ffa8de0', null, '30', 'd3bea60febb4a7c8ecc880532faf4c7e', '5fe727ebd1cb6cdc02e61021117c9807'),
('BB7-04', null::bigint, 7::bigint, 'uebung', 'sach', 'zahl', '180fb48133ddaee6e9c6cef660e326b3', null, '40', '9d64cf488abe874ce85a2922ea74febf', 'a59dc8c25b90ff13baea7e0a49c17421'),
('BB7-05', null::bigint, null::bigint, 'uebung', 'ein_schritt', 'auswahl', 'f238243c8d43bf63a12d2f74de15f08d', 'da5dcf85cba77659a071407e96540521', '1', '4b72569be83eeeb10d4da519e090fb73', 'c13f3d9c4c454cf122488987b02b4f6a'),
('BB7-06', null::bigint, null::bigint, 'korrektur', 'ein_schritt', 'auswahl', 'c369f753ded359344098d78ad0049947', '80ec8f7846d60fbaa48c4e80b86db1a3', '0', 'd41d8cd98f00b204e9800998ecf8427e', '6800113d68d69d408ea025126cac17c7'),
('BB7-07', null::bigint, null::bigint, 'uebung', 'ein_schritt', 'auswahl', '6e4f85d1dca33daee29ba8fbb404e2d7', 'd59c97dfe30f70ca04e97670490a41b2', '3', '4b72569be83eeeb10d4da519e090fb73', '6e8e7d6ed3fa8cbbe30b9aa1897ba754'),
('BB7-08', null::bigint, null::bigint, 'sicherung', 'ein_schritt', 'auswahl', '608a811b48ef87d6486f817744f87116', '5bdd30cc46ad43fac128d2ac584f787b', '1', 'd41d8cd98f00b204e9800998ecf8427e', '9353814f4a9061d09545b6a741a24941'),
('BB7-09', null::bigint, 94::bigint, 'uebung', 'prisma_volumen', 'auswahl', '64c393018fa25311d141ec63addf23c4', 'a75459394abf5734e3ae6fe8f468d518', '1', '1c426329837c4162b2db2b2cfdc82361', '9f1a17019b9190c9f96fdfdef3130b89'),
('BB7-10', 13228::bigint, 19::bigint, 'korrektur', 'scheitel', 'luecken', '0a8a5de4569c05011d8df9944ed1b183', null, null, 'd41d8cd98f00b204e9800998ecf8427e', '629ee77ec6b0cae3b9d5084972959be4')
), t as (
  select p.bb, x.id, x.einheit_id, x.freigegeben, x.reihenfolge, md5(coalesce(x.tipp, '')) = p.mh as tipp_gleich, md5(coalesce(x.loesungsweg, '')) = p.mw as weg_gleich,
         (select count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as fbs,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as in_vtest
    from p join schule.aufgabe x on (p.e is null or x.einheit_id = p.e) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and (case when p.ma is null then x.antworten is null else md5(x.antworten::text) = p.ma end)
     and (p.lo is null or coalesce(x.loesung->>'index', x.loesung->>'wert', x.loesung->>'werte') = p.lo)
)
select p.bb, count(t.id) as treffer, min(t.id) as kennnummer, case when p.kn is null then null else min(t.id) = p.kn end as kn_gleich,
       min(t.einheit_id) as einheit, bool_and(t.freigegeben) as freigegeben, bool_and(t.tipp_gleich) as tipp_gleich, bool_and(t.weg_gleich) as weg_gleich,
       max(t.fbs) as fehlbilder, min(p.pool) as vorrat, bool_or(t.in_vtest) as in_aufgabe_vtest, min(t.reihenfolge) as platz
  from p left join t on t.bb = p.bb group by p.bb, p.kn order by p.bb collate "C";
