-- Ganz-subtrahieren-Nacharbeit: Ist-Stand der Etappen subtrahieren und umkehraufgabe in Einheit 39. NUR LESEND (nur SELECT). Jede Abfrage einzeln ausführen.
-- Q1 Zahlen je Etappe und Pool (alle / freigegeben / mit „− (−“ im Fragetext oder in den Optionen)
select variante_gruppe l, pool, count(*) alle, count(*) filter (where freigegeben) frei,
       count(*) filter (where (frage::text || coalesce(antworten::text, '')) ~ '[−-] ?\(\s*[−-]') mit_neg_alle,
       count(*) filter (where freigegeben and (frage::text || coalesce(antworten::text, '')) ~ '[−-] ?\(\s*[−-]') mit_neg_frei
  from schule.aufgabe where einheit_id = 39 and variante_gruppe in ('subtrahieren', 'umkehraufgabe') group by 1, 2 order by 1, 2;
-- Q2 alle Aufgaben beider Etappen (Pool, Stufe, freigegeben, Typ, Text, Optionen, Lösung, Regel, Zahl der Fehlbilder)
select a.id, a.variante_gruppe l, a.pool p, a.stufe s, a.freigegeben fr, a.reihenfolge r, a.typ, a.antworttyp y, a.frage->>'text' f, a.frage->>'schablone' sch, a.antworten, a.loesung,
       (select regel from schule.aufgabe_regel x where x.aufgabe_id = a.id) rg, (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = a.id) nfb
  from schule.aufgabe a where a.einheit_id = 39 and a.variante_gruppe in ('subtrahieren', 'umkehraufgabe') order by a.variante_gruppe, a.pool, a.reihenfolge, a.id;
-- Q3 Test-Aufgaben der Etappe subtrahieren samt Regel, Fehlbildern und Kennzeichen aus aufgabe_vtest
select a.id, a.pool, a.stufe, a.freigegeben, a.art, a.typ, a.reihenfolge, a.frage, a.antworten, a.loesung, a.loesungsweg,
       (select regel from schule.aufgabe_regel r where r.aufgabe_id = a.id) regel,
       (select jsonb_agg(jsonb_build_object('nr', f.nr, 'art', f.art, 'wert', f.wert, 'b', f.beschreibung) order by f.nr) from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id) fb,
       (select jsonb_build_object('kennung', k.kennung, 'ersetzt_test', k.ersetzt_test, 'schema', k.schema) from schule.aufgabe_vtest k where k.aufgabe_id = a.id) vtest
  from schule.aufgabe a where a.einheit_id = 39 and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' order by a.id;
-- Q4 Blocktest-Zusammensetzung: freigegebene Test-Aufgaben je Etappe, davon mit Kennzeichen aus aufgabe_vtest
select a.variante_gruppe, count(*) filter (where a.freigegeben) frei, count(*) filter (where a.freigegeben and k.aufgabe_id is not null) mit_vtest, count(*) filter (where k.ersetzt_test is not null) ersetzend
  from schule.aufgabe a left join schule.aufgabe_vtest k on k.aufgabe_id = a.id where a.einheit_id = 39 and a.pool = 'test' group by 1 order by 1;
-- Q5 Schalter und Funktionen des Blocktests (Quelltext: schule.test_starten_intern, verstehen_an, aufgabe_verstehen)
select schluessel, wert::text from schule.regel where schluessel in ('verstehen_test_an', 'verstehen_landung_an');
select p.proname, pg_get_functiondef(p.oid) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ('test_starten_intern', 'verstehen_an', 'aufgabe_verstehen');
-- Q6 Beantwortungen der Test-Aufgaben der Etappe subtrahieren (nur Summen, keine Kinder-Kennungen weitergeben): Versuche, Kinder, Testsitzungen (alle / laufend), andere Verweise
select a.id, (select count(*) from schule.versuch v where v.aufgabe_id = a.id) versuche, (select count(distinct v.lernender_id) from schule.versuch v where v.aufgabe_id = a.id) kinder,
       (select count(*) from schule.testsitzung t where a.id = any(t.aufgaben)) sitzungen, (select count(*) from schule.testsitzung t where a.id = any(t.aufgaben) and t.status = 'laeuft') laufend,
       (select count(*) from schule.misch_ausgabe m where m.aufgabe_id = a.id) misch, (select count(*) from schule.rueckmeldung r where r.aufgabe_id = a.id) rueck,
       (select count(*) from schule.wiederholung w where w.aufgabe_id = a.id) wdh, (select count(*) from schule.aufgabe_vtest k where k.ersetzt_test = a.id or k.aufgabe_id = a.id) vt
  from schule.aufgabe a where a.einheit_id = 39 and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' order by a.id;
-- Q7 Höchster Platz (reihenfolge) je Pool in der Einheit; Einheitszeile ohne Inhalt
select pool, max(reihenfolge) mx, count(*) n, count(distinct reihenfolge) verschieden from schule.aufgabe where einheit_id = 39 group by 1 order by 1;
select e.id, e.status, e.thema_id, t.schluessel, to_jsonb(e)->>'version' ver, jsonb_array_length(e.inhalt->'etappen') etappen from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id = 39;
-- Q8 Auslöser und Einschränkungen an aufgabe, aufgabe_fehlbild, aufgabe_regel, aufgabe_vtest
select c.relname, t.tgname, pg_get_triggerdef(t.oid) from pg_trigger t join pg_class c on c.oid = t.tgrelid where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'lernziel_stand') order by 1, 2;
select conrelid::regclass, conname, pg_get_constraintdef(oid) from pg_constraint where conrelid in ('schule.aufgabe'::regclass, 'schule.aufgabe_fehlbild'::regclass, 'schule.aufgabe_regel'::regclass, 'schule.aufgabe_vtest'::regclass) order by 1, 2;
