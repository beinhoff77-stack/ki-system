-- Abgleich Aufgaben-Register <-> Datenbank (Werkstatt 1295/1297). NUR SELECT, ändert nichts.
-- Register: python3 -I tools/aufgaben_register.py --schreiben  (Zusammenfassung je Thema: inhalte/aufgabenpruefung/register-themen.json)
--
-- Hash je Aufgabe (gleich tools/aufgaben_register.py, Funktion inhalt_hash):
--   md5( frage::text ␟ antworten::text ␟ loesung::text ␟ tipp ␟ loesungsweg ),  ␟ = chr(31), null -> '' (leere Zeichenkette)
--   jsonb::text ist die Normalform von Postgres (Schlüssel nach Länge, dann bytweise; Trenner ", " und ": "; Umlaute wörtlich; Zahlen wie numeric).
-- Hash-Summe je Gruppe: md5( string_agg(h, ',' order by h) ) über die Einzel-Hashes, sortiert mit collate "C" (Hex-Zeichen, also wie Python sorted()).
-- Gruppe: Thema-Schlüssel der Einheit; Teil-Themen (TL-S, thema.teil_stamm) zählen zum Ausgangsthema; Expeditionsteile: 'expedition:' || Schlüssel.
-- Einheiten mit status 'ersetzt' fehlen (sie werden nicht mehr gezeigt). freigegeben = false (z. B. von Berichtigungen gesperrte Aufgaben) zählt in
-- „anzahl“ und „hash_summe“ mit; „anzahl_frei“/„hash_summe_frei“ nur die freigegebenen.
--
-- Abfrage 1: je Gruppe Zahl und Hash-Summe. Ergebnis als CSV (Kopfzeile) an tools/aufgaben_register.py --abgleich-themen DATEI.csv
with z as (
  select coalesce('expedition:' || x.schluessel, st.schluessel, t.schluessel, 'thema_id:' || a.thema_id) as thema,
         a.id, a.pool, a.variante_gruppe as lernziel, a.reihenfolge, a.freigegeben,
         md5(coalesce(a.frage::text, '') || chr(31) || coalesce(a.antworten::text, '') || chr(31) || coalesce(a.loesung::text, '') || chr(31)
             || coalesce(a.tipp, '') || chr(31) || coalesce(a.loesungsweg, '')) as h
  from schule.aufgabe a
  left join schule.einheit e on e.id = a.einheit_id
  left join schule.thema t on t.id = coalesce(e.thema_id, a.thema_id)
  left join schule.thema st on st.id = t.teil_stamm
  left join schule.expedition x on x.id = a.expedition_id
  where a.expedition_id is not null or e.status is distinct from 'ersetzt'
)
select thema,
       count(*) as anzahl,
       count(*) filter (where freigegeben) as anzahl_frei,
       md5(string_agg(h, ',' order by h collate "C")) as hash_summe,
       md5(coalesce(string_agg(h, ',' order by h collate "C") filter (where freigegeben), '')) as hash_summe_frei,
       count(*) filter (where pool = 'uebung') as uebung,
       count(*) filter (where pool = 'test') as test,
       count(*) filter (where pool = 'korrektur') as korrektur,
       count(*) filter (where pool = 'sicherung') as sicherung,
       count(*) filter (where pool = 'bonus') as bonus,
       count(*) filter (where pool = 'expedition') as expedition
from z
group by thema
order by thema;

-- Abfrage 2: je Aufgabe der Hash (für die Themen, deren Hash-Summe abweicht; Filter in der letzten Zeile anpassen oder weglassen = alle, ca. 30 000 Zeilen).
-- Ergebnis als CSV (Kopfzeile) an tools/aufgaben_register.py --abgleich DATEI.csv: ordnet über (Thema, Hash) zu und nennt, was nur im Register
-- (z. B. noch nicht eingespielte Runde oder in der Datenbank geänderte Aufgabe) und was nur in der Datenbank steht.
with z as (
  select coalesce('expedition:' || x.schluessel, st.schluessel, t.schluessel, 'thema_id:' || a.thema_id) as thema,
         a.id, a.pool, a.variante_gruppe as lernziel, a.reihenfolge, a.freigegeben,
         md5(coalesce(a.frage::text, '') || chr(31) || coalesce(a.antworten::text, '') || chr(31) || coalesce(a.loesung::text, '') || chr(31)
             || coalesce(a.tipp, '') || chr(31) || coalesce(a.loesungsweg, '')) as h
  from schule.aufgabe a
  left join schule.einheit e on e.id = a.einheit_id
  left join schule.thema t on t.id = coalesce(e.thema_id, a.thema_id)
  left join schule.thema st on st.id = t.teil_stamm
  left join schule.expedition x on x.id = a.expedition_id
  where a.expedition_id is not null or e.status is distinct from 'ersetzt'
)
select thema, id, pool, lernziel, reihenfolge, freigegeben, h
from z
where thema in ('funktionen.linear')   -- anpassen
order by thema, pool, lernziel, reihenfolge, id;
