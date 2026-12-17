-- H3-T2: Sicherung der Zeilen schule.einheit 67 und 19 VOR dem ETAPPE-Paket - reine SELECT-Abfragen (nichts wird geschrieben).
-- Zweck: Ausgangszustand der beiden Zeilen festhalten, damit sie nach dem ETAPPE-Paket aus dem JSON zurückgeschrieben werden könnten
-- (Entwurf des Rückwegs: h3_luecken_t2_einheit_wiederherstellen_entwurf.sql).
-- Hinweise:
--  * Ergebnis je Zeile (id, zeile_json, md5_json, abgefragt_am) UNVERÄNDERT als Text sichern (zeile_json ganz, nicht gekürzt, nicht umformatiert); md5_json und abgefragt_am dazuschreiben.
--  * Der md5 gilt für den Text von zeile_json (jsonb, Schlüssel sortiert, Ausgabe wie to_jsonb(e)::text); er muss beim Zurückschreiben wieder genau herauskommen.
--  * Die Sicherung gehört NICHT ins öffentliche Repository (die Zeile enthält den Inhalt der Einheit); an einem privaten Ort ablegen.

-- S1. Beide Zeilen vollständig (alle Spalten als ein JSON), md5 des JSON-Textes, Zeitpunkt der Abfrage.
select e.id, to_jsonb(e) as zeile_json, md5(to_jsonb(e)::text) as md5_json, now() as abgefragt_am
  from schule.einheit e
 where e.id in (19, 67)
 order by e.id;
-- SOLL: genau 2 Zeilen (id 19 und 67).

-- S2. Kontrolle, dass die Sicherung vollständig ist: Zahl der Spalten der Tabelle gegen Zahl der Schlüssel im JSON je Zeile.
select e.id, (select count(*) from pg_attribute a where a.attrelid = 'schule.einheit'::regclass and a.attnum > 0 and not a.attisdropped) as spalten_tabelle,
       (select count(*) from jsonb_object_keys(to_jsonb(e))) as schluessel_json
  from schule.einheit e
 where e.id in (19, 67)
 order by e.id;
-- SOLL: je Zeile spalten_tabelle = schluessel_json.
