-- Nachbildung der Lese-Teile der App für Einheit 9 (die echte schule.einheit_lesen_intern schreibt per lernziele_anlegen und hängt an vielen weiteren Funktionen -> nur lokal nachgebaut)
-- 1. Etappen-Reihenfolge, Kann-Satz, Übungen je Etappe (freigegeben, Pool uebung) wie etappen_stand: gesamt je variante_gruppe
select 'etappen' k, string_agg(o || ':' || (x->>'lernziel') || ':' || coalesce((select count(*) from schule.aufgabe a where a.einheit_id = 9 and a.pool = 'uebung' and a.freigegeben and a.variante_gruppe = (x->>'lernziel')), 0) || ':' || (select t.kann is not null from schule.etappe_text t where t.thema_id = 21 and t.lernziel = x->>'lernziel')::text, ' | ' order by o) v
  from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') with ordinality q(x, o) where e.id = 9 and o between 7 and 10;
-- 2. Reisekarte: der Teil von reise_karte (Städte je Flug über den Join auf die Etappen der Einheit)
select 'karte' k, string_agg(et.nr || ':' || s.name || ':' || s.lernziel, ' | ' order by et.nr) v from schule.reise_stadt s join (select x->>'lernziel' lz, o::int nr from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') with ordinality q(x, o) where e.id = 9) et on et.lz = s.lernziel where s.art = 'etappe' and s.thema_id = 21 and et.nr between 8 and 11;
-- 3. Bewertung: Pflicht (Entscheidung 12.12.), nicht Vertiefung; Zahl der Pflicht-Etappen vorher 12, jetzt 13
select 'bewertung' k, 'Vertiefung ' || (e.inhalt#>'{bewertung,lernziele_vertiefung}')::text || ' / Pflicht enthält aufteilen: ' || ((e.inhalt#>'{bewertung,lernziele_pflicht}') ? 'aufteilen')::text || ' / Zahl Pflicht: ' || jsonb_array_length(e.inhalt#>'{bewertung,lernziele_pflicht}') v from schule.einheit e where e.id = 9;
-- 4. lernziele_anlegen (echte Logik, ohne pflicht_je_schulart): ein Lernender bekäme eine neue Zeile nur für die neue Etappe, Pflicht = ja; bestehende Stände unberührt
with v as (select e.inhalt vi from schule.einheit e where e.id = 9), ziele as (select distinct lz from (select jsonb_array_elements_text(vi#>'{bewertung,lernziele_pflicht}') lz from v union all select jsonb_array_elements_text(vi#>'{bewertung,lernziele_vertiefung}') from v) x)
select 'neue_stand_zeilen_fuer_kind3' k, string_agg(lz || ':pflicht=' || ((v.vi#>'{bewertung,lernziele_pflicht}') ? lz)::text, ', ') v from ziele, v where not exists (select 1 from schule.lernziel_stand s where s.lernender_id = 3 and s.einheit_id = 9 and s.lernziel = ziele.lz);
-- 5. Kinder: Karten-Stände unberührt (7 Zeilen für Kind 3, 1 für Kind 2 in Einheit 20)
select 'karte_stand' k, (select count(*) from schule.karte_stand where einheit_id = 9)::text || ' in Einheit 9, ' || (select count(*) from schule.karte_stand where einheit_id = 20) || ' in Einheit 20' v;

-- 6. Flugtest (Nachbildung von test_starten_intern): je Pflicht-Etappe die erste Aufgabe aus Pool test, sonst korrektur (nach reihenfolge); die neue Pflicht-Etappe braucht mindestens eine
select 'flugtest_aufgabe_aufteilen' k, (select a.pool || ':' || a.reihenfolge from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool in ('test', 'korrektur') and a.freigegeben order by (a.pool = 'test') desc, a.reihenfolge limit 1) v;
-- 7. Nachtragstest-Bedingung (thema_stufe/test_bereit): wer in Einheit 9 Zeilen hat und die neue Pflicht-Zeile bekäme, hätte eine offene Pflicht-Zeile (hier: Kind 3 hat 8 offene Pflicht-Zeilen, also vorher schon offen)
select 'pflicht_zeilen_kind3' k, count(*) filter (where pflicht)::text || ' Pflicht von ' || count(*) v from schule.lernziel_stand where lernender_id = 3 and einheit_id = 9;
