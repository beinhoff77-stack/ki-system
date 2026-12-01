-- BBT1 (Testaufgaben), Lese-Abfrage 1 von 2: die vier alten Test-Aufgaben. NUR SELECT.
-- Je Zeile: kennnummer, gefunden (Inhalt = Repo: md5 Fragetext, Einheit, Lernkarte, Vorrat test, Antworttyp), freigegeben, tipp_leer, fehlbilder (Zahl),
-- vtest (Verweise in aufgabe_vtest: erwartet nur bei BBT1-01 die Zeile VT1B-170, aufgabe_id 52098, ersetzt_test = 16393), test_frei_etappe (freigegebene
-- Test-Aufgaben der Etappe; erwartet 1).
with p(bb, id, e, l, y, mt) as (values
('BBT1-01', 16393, 27, 'umdrehen', 'auswahl', '575c94bb215b3cef5c404a8289d89b37'),
('BBT1-02', 16541, 28, 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9'),
('BBT1-03', 16680, 29, 'umfang', 'zahl', '4b074ff62d1ac849b29119741d56bc4e'),
('BBT1-04', 16736, 29, 'flaeche', 'zahl', '706368511dd3b7fa5ad85a6f0f21a0a5')
)
select p.bb, p.id as kennnummer, (a.id is not null and a.einheit_id = p.e and a.variante_gruppe = p.l and a.pool = 'test' and a.antworttyp = p.y
         and md5(a.frage->>'text') = p.mt) as gefunden, a.freigegeben, a.tipp is null as tipp_leer,
       (select count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = p.id) as fehlbilder,
       (select coalesce(string_agg(k.kennung || ':' || k.aufgabe_id || '->' || coalesce(k.ersetzt_test::text, '-'), ', '), '') from schule.aufgabe_vtest k
         where k.aufgabe_id = p.id or k.ersetzt_test = p.id) as vtest,
       (select count(*) from schule.aufgabe x where x.einheit_id = p.e and x.variante_gruppe = p.l and x.pool = 'test' and x.freigegeben) as test_frei_etappe
  from p left join schule.aufgabe a on a.id = p.id order by p.bb;
