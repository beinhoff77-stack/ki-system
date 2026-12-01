-- Abgleich Register <-> Datenbank in kleinen Stücken (Werkstatt 1295/1297). NUR SELECT. Je Abfrage unter 4 kB, Ergebnis kompakt.
-- Hash je Aufgabe wie tools/aufgaben_register_abgleich.sql: md5(frage::text ␟ antworten::text ␟ loesung::text ␟ tipp ␟ loesungsweg), ␟ = chr(31), null = ''.
-- Rückgabe: jede Ergebniszeile als eine JSON-Zeile in eine Datei unter /home/claude/arbeit/ (z. B. abgleich-themen.jsonl), dann
--   python3 -I tools/aufgaben_register.py --abgleich-themen /home/claude/arbeit/abgleich-themen.jsonl
--   python3 -I tools/aufgaben_register.py --abgleich /home/claude/arbeit/abgleich-<thema>.jsonl

-- Abfrage 1: eine Zeile je Thema. t = Thema (Teil-Themen beim Ausgangsthema, Expedition als x:<Schlüssel>), n = Aufgaben, f = davon freigegeben,
-- s = die ersten 16 Zeichen von md5(string_agg(h, ',' order by h)) über alle Aufgaben des Themas.
select json_build_object('t', t, 'n', count(*), 'f', count(*) filter (where fr), 's', left(md5(string_agg(h, ',' order by h collate "C")), 16)) as z
from (
  select coalesce('x:' || x.schluessel, st.schluessel, th.schluessel, 'id:' || a.thema_id) as t, a.freigegeben as fr,
         md5(coalesce(a.frage::text, '') || chr(31) || coalesce(a.antworten::text, '') || chr(31) || coalesce(a.loesung::text, '') || chr(31)
             || coalesce(a.tipp, '') || chr(31) || coalesce(a.loesungsweg, '')) as h
  from schule.aufgabe a
  left join schule.einheit e on e.id = a.einheit_id
  left join schule.thema th on th.id = coalesce(e.thema_id, a.thema_id)
  left join schule.thema st on st.id = th.teil_stamm
  left join schule.expedition x on x.id = a.expedition_id
  where a.expedition_id is not null or e.status is distinct from 'ersetzt'
) q
group by t
order by t;

-- Abfrage 2: Einzel-Hashes EINES Themas, seitenweise (für Themen, deren s abweicht). Thema und Seite in der letzten Zeile setzen
-- (je Seite 400 Aufgaben; weiter mit offset 400, 800, … bis keine Zeile mehr kommt). i = id, p = Pool, l = Lernziel, r = reihenfolge,
-- f = freigegeben, h = die ersten 12 Zeichen des Hashes.
select json_build_object('t', t, 'i', id, 'p', pool, 'l', l, 'r', r, 'f', fr, 'h', left(h, 12)) as z
from (
  select coalesce('x:' || x.schluessel, st.schluessel, th.schluessel, 'id:' || a.thema_id) as t, a.id, a.pool, a.variante_gruppe as l,
         a.reihenfolge as r, a.freigegeben as fr,
         md5(coalesce(a.frage::text, '') || chr(31) || coalesce(a.antworten::text, '') || chr(31) || coalesce(a.loesung::text, '') || chr(31)
             || coalesce(a.tipp, '') || chr(31) || coalesce(a.loesungsweg, '')) as h
  from schule.aufgabe a
  left join schule.einheit e on e.id = a.einheit_id
  left join schule.thema th on th.id = coalesce(e.thema_id, a.thema_id)
  left join schule.thema st on st.id = th.teil_stamm
  left join schule.expedition x on x.id = a.expedition_id
  where a.expedition_id is not null or e.status is distinct from 'ersetzt'
) q
where t = 'funktionen.linear'
order by id limit 400 offset 0;
