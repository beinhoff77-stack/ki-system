-- H3-T3/4: Soll-/Ist-Abgleich nach jedem Einspiel-Schritt - reine SELECT-Abfrage, nichts wird geschrieben, keine Namen, keine Lerndaten (nur Anzahlen).
-- Erzeugt von tools/h3_nachweis/abgleich_t3.py. Je Einheit eine Zeile; das SOLL je Stand (vor / nach U / nach S) steht in inhalte/plan/h3-luecken-t3-manifest.md und h3-luecken-t3-abgleich-soll.json.
-- neu_* zaehlt nur die Aufgaben der neuen Etappen der Einheit, erfasst wie in Paket und Sicherung ueber variante_gruppe ODER teilfaehigkeit (Auflage 2243 A3);
-- neu_abweichend zaehlt davon die Zeilen, bei denen variante_gruppe und teilfaehigkeit verschieden sind (Soll immer 0). flugtest_fragen = Zahl der Fragen eines ersten Flugtests nach der Regel von test_starten_intern (Schalter verstehen_test_an an).
-- versuche_neu, staende_neu, laufende_tests muessen vor Paket S 0 sein (sonst bricht Paket S ab); nach Paket S entstehen staende_neu durch das Lesen der Kinder von selbst.
with cfg(einheit_id, thema_id, land_id, lz) as (values (25::bigint, 8::bigint, 34::bigint, array['gerundet', 'klammer']::text[]),
  (60::bigint, 37::bigint, 46::bigint, array['exp_log']::text[]),
  (85::bigint, 76::bigint, 49::bigint, array['explizit', 'erkennen']::text[]),
  (307::bigint, 279::bigint, 55::bigint, array['verschiebung_eigenschaften']::text[]),
  (17::bigint, 33::bigint, 42::bigint, array['parallelenschar', 'sachaufgabe']::text[]),
  (33::bigint, 63::bigint, 85::bigint, array['bedingung_lesen']::text[])),
neu as (select c.einheit_id, a.id, a.pool, a.freigegeben, a.variante_gruppe is distinct from a.teilfaehigkeit as abw from cfg c join schule.aufgabe a on a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
ft as (select a.einheit_id, a.id, k.ersetzt_test is not null ist_v, k.aufgabe_id is not null ist_neu, bool_or(k.ersetzt_test is not null) over (partition by a.einheit_id, a.variante_gruppe) ev,
              row_number() over (partition by a.einheit_id, a.variante_gruppe, k.ersetzt_test is not null order by a.reihenfolge, a.id) rn
         from schule.aufgabe a left join schule.aufgabe_vtest k on k.aufgabe_id = a.id where a.einheit_id in (select einheit_id from cfg) and a.pool = 'test' and a.freigegeben)
select c.einheit_id, e.status, e.version, md5(e.inhalt::text) as inhalt_md5,
  jsonb_array_length(e.inhalt->'etappen') as etappen,
  jsonb_array_length(coalesce(e.inhalt#>'{bewertung,lernziele_pflicht}', '[]')) as pflicht,
  jsonb_array_length(coalesce(e.inhalt#>'{bewertung,lernziele_vertiefung}', '[]')) as kuer,
  (select count(*) from neu n where n.einheit_id = c.einheit_id) as neu_aufgaben,
  (select count(*) from neu n where n.einheit_id = c.einheit_id and n.freigegeben) as neu_sichtbar,
  (select count(*) from neu n join schule.aufgabe_regel r on r.aufgabe_id = n.id where n.einheit_id = c.einheit_id) as neu_regel,
  (select count(*) from neu n join schule.aufgabe_fehlbild f on f.aufgabe_id = n.id where n.einheit_id = c.einheit_id) as neu_fehlbild,
  (select count(*) from neu n join schule.aufgabe_nicht_schwer s on s.aufgabe_id = n.id where n.einheit_id = c.einheit_id) as neu_nicht_schwer,
  (select count(*) from schule.etappe_text t where t.thema_id = c.thema_id and t.lernziel = any(c.lz)) as neu_kann,
  (select count(*) from schule.reise_stadt s where s.land_id = c.land_id and s.art = 'etappe') as staedte,
  (select count(*) from neu n where n.einheit_id = c.einheit_id and n.pool = 'test' and n.freigegeben) as neu_test_sichtbar,
  (select count(*) from ft where ft.einheit_id = c.einheit_id and case when ft.ev then ft.ist_v and ft.rn = 1 else not ft.ist_neu end) as flugtest_fragen,
  (select count(*) from neu n join schule.versuch v on v.aufgabe_id = n.id where n.einheit_id = c.einheit_id) as versuche_neu,
  (select count(*) from schule.lernziel_stand l where l.einheit_id = c.einheit_id and l.lernziel = any(c.lz)) + (select count(*) from schule.karte_stand k where k.einheit_id = c.einheit_id and k.lernziel = any(c.lz)) as staende_neu,
  (select count(*) from schule.testsitzung t where t.einheit_id = c.einheit_id and t.status = 'laeuft') as laufende_tests,
  (select count(*) from neu n where n.einheit_id = c.einheit_id and n.abw) as neu_abweichend
from cfg c join schule.einheit e on e.id = c.einheit_id order by c.einheit_id;
