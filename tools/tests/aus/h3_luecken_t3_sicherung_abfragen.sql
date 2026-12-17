-- H3-T3/4: Sicherung (Vorzustand ALLER Zeilen, die die Pakete U und S je Einheit ändern oder neu anlegen) - reine SELECT-Abfrage, nichts wird geschrieben.
-- Erzeugt von tools/h3_luecken_t3.py --sicherung. Ergebnis: je Einheit eine Zeile mit EINEM JSON (Spalte sicherung) und dessen md5. Zweimal ausführen: vor Paket U und vor Paket S.
-- Paket U legt neu an: schule.aufgabe (unsichtbar), schule.aufgabe_regel, schule.aufgabe_fehlbild (nur zu den neuen Aufgaben).
-- Paket S ändert: schule.einheit (inhalt; Status kurz geprueft), schule.aufgabe (freigegeben der neuen Aufgaben), schule.reise_stadt (Reihenfolge der Etappen-Städte des Landes);
--   legt neu an: schule.etappe_text, schule.reise_stadt (neue Städte), schule.aufgabe_nicht_schwer. Nebenwirkung, nicht rücknehmbar: die Zähler der IDs (aufgabe, reise_stadt) laufen weiter.
-- Nach dem Sichtbarschalten entstehen durch Lesen Zeilen in schule.lernziel_stand (je Kind und neuer Etappe); hier steht nur ihre ANZAHL, keine Kinderdaten.
-- Die Sicherung enthält Aufgaben- und Einheitsinhalt: privat ablegen, NICHT ins öffentliche Repository. Zeilen nicht umformatieren (md5 gilt für den jsonb-Text).
with cfg(einheit_id, thema_id, land_id, lz) as (values (25::bigint, 8::bigint, 34::bigint, array['gerundet', 'klammer']::text[]),
  (60::bigint, 37::bigint, 46::bigint, array['exp_log']::text[]),
  (85::bigint, 76::bigint, 49::bigint, array['explizit', 'erkennen']::text[]),
  (307::bigint, 279::bigint, 55::bigint, array['verschiebung_eigenschaften']::text[]),
  (17::bigint, 33::bigint, 42::bigint, array['parallelenschar', 'sachaufgabe']::text[]),
  (33::bigint, 63::bigint, 85::bigint, array['bedingung_lesen']::text[])),
s as (select c.einheit_id, jsonb_build_object(
    'zeit', now(), 'einheit_id', c.einheit_id, 'etappen_neu', to_jsonb(c.lz),
    'einheit', (select to_jsonb(x) from schule.einheit x where x.id = c.einheit_id),
    'einheit_inhalt_md5', (select md5(x.inhalt::text) from schule.einheit x where x.id = c.einheit_id),
    'aufgaben_neu', (select coalesce(jsonb_agg(to_jsonb(a) order by a.id), '[]') from schule.aufgabe a where a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
    'aufgabe_regel_neu', (select coalesce(jsonb_agg(to_jsonb(r) order by r.aufgabe_id), '[]') from schule.aufgabe_regel r join schule.aufgabe a on a.id = r.aufgabe_id where a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
    'aufgabe_fehlbild_neu', (select coalesce(jsonb_agg(to_jsonb(f) order by f.aufgabe_id, f.nr), '[]') from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
    'aufgabe_nicht_schwer_neu', (select coalesce(jsonb_agg(to_jsonb(n) order by n.aufgabe_id), '[]') from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
    'etappe_text_thema', (select coalesce(jsonb_agg(to_jsonb(t) order by t.lernziel), '[]') from schule.etappe_text t where t.thema_id = c.thema_id),
    'reise_stadt_land', (select coalesce(jsonb_agg(to_jsonb(r) order by r.art, r.reihenfolge, r.id), '[]') from schule.reise_stadt r where r.land_id = c.land_id),
    'aufgaben_der_einheit', (select count(*) from schule.aufgabe a where a.einheit_id = c.einheit_id),
    'zaehler', jsonb_build_object(
      'versuche_auf_neuen_aufgaben', (select count(*) from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
      'karte_stand_neue_etappen', (select count(*) from schule.karte_stand k where k.einheit_id = c.einheit_id and k.lernziel = any(c.lz)),
      'lernziel_stand_neue_etappen', (select count(*) from schule.lernziel_stand l where l.einheit_id = c.einheit_id and l.lernziel = any(c.lz)),
      'lernziel_stand_einheit', (select count(*) from schule.lernziel_stand l where l.einheit_id = c.einheit_id),
      'laufende_testsitzungen_einheit', (select count(*) from schule.testsitzung t where t.einheit_id = c.einheit_id and t.status = 'laeuft'))) sicherung
  from cfg c)
select s.einheit_id, md5(s.sicherung::text) md5_sicherung, s.sicherung from s order by s.einheit_id;
