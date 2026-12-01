-- Testaufgaben 1 / BBT1 (PROBELAUF (rollt am Ende ALLES zurück)): 4 Paare (alte Aufgabe -> berichtigte neue), 0 Regeln, 18 Fehlbilder, 3 Einheiten.
-- Gleiches Verfahren wie Bestands-Berichtigung 1 bis 6 (tools/testaufgaben1_sql.py; Paket von tools/bestand_berichtigung3_sql.py übernommen). Alle 4 Paare sind Pflicht, keins wird übersprungen.
-- Inhaltsprobe je Paar: die über Einheit, Vorrat, Lernkarte, Antworttyp, Frage-JSON, Antworten, Lösung (Runden-Aufgaben: Platz) erkannte alte Aufgabe muss
-- auch Tipp, Lösungsweg und genau die alten Fehlbilder haben, ihr Platz darf nicht mit gleichem Vorrat, Lernkarte und Inhalt doppelt belegt sein (BB6); Gegenprobe Einheit/Stufe/Vorrat/Antworttyp/Teilfähigkeit und Kennnummer.
-- Kennnummer-Probe je Paar vor der Erkennung: die Zeile mit der live gelesenen Kennnummer muss da sein und den erwarteten Stand haben.
-- ALLE ODER KEINS (Urteil 1264): ein offener Verweis (Mischkarte, laufende Testsitzung, falscher 1. Anlauf ohne Folgeversuch) auf eine alte Aufgabe
-- bricht den GANZEN Lauf ab (Meldung nennt Paar und Verweis); „zurueckgestellt“ im Bericht ist darum immer []. statement_timeout 170 s (wie Bestands-Berichtigung 3:
-- Fingerabdruck über die ganzen Tabellen; dort lief der Live-Probelauf mit 60 Paaren unter 120 s; hier 4 Paare), lock_timeout 3 s.
-- Zählprüfungen am Ende: neu = gesperrt, Regeln/Fehlbilder = Soll, neu + fertig + zurückgestellt = alle Paare.
-- BETRIEB: in einer Lernpause, EIN Transaktionsaufruf (die ganze Datei), keine parallelen Inhaltsimporte. Erwarteter Bericht am Live-Stand:
-- neu_eingefuegt 4, alte_gesperrt 4, regeln_neu 0, fehlbilder_neu 18, einheiten_geaendert 3, zurueckgestellt [] (zweiter Lauf: schon_berichtigt 4).
-- TEST-AUFGABEN: Jede neue Aufgabe kommt in den Vorrat test derselben Etappe (1:1, Zahl freigegebener Test-Aufgaben je Etappe gleich, auch neben
-- der Verstehens-Test-Aufgabe VT1B-170 in Einheit 27/umdrehen). Stufe 2 -> 3, Typ und bei BBT1-01/-02 Antworttyp auswahl -> zahl ändern sich: die
-- alte Aufgabe wird mit IHREM Antworttyp und IHRER Stufe erkannt (Inhalts- und Kennnummer-Probe), die neue mit ihren eigenen Werten geprüft.
-- Kennung und Platz: die für BB4-03, BB5-06, BB5-17, BB5-24 reservierten (abbildung.json der beiden Pakete, Feld ausgesetzt).
-- VORAUSSETZUNG: NF-S UND VTEST-S (supabase/migrations/20261212_vtest_s.sql) eingespielt: test_starten_intern, nachtest_auswahl, nachtest_stand exakt in der VTEST-S-Fassung
-- (nur freigegebene Aufgaben, auch im Verstehens-Modus), Tabelle schule.aufgabe_vtest vorhanden – sonst Abbruch. Der reine NF-S-Stand wird nicht mehr angenommen.
-- Kein Vorgänger darf in schule.aufgabe_vtest stehen (aufgabe_id oder ersetzt_test) – mit GENAU EINER Ausnahme (Entscheidung des Nutzers): BBT1-01. Die Zeile
-- VT1B-170 (aufgabe_id 52098) muss vorher ersetzt_test = alter Vorgänger von BBT1-01 haben; das Paket setzt ersetzt_test auf die neue berichtigte Aufgabe
-- (genau 1 Zeile, sonst nichts in aufgabe_vtest; die neue Aufgabe selbst kommt nicht in aufgabe_vtest). Fingerabdruck über aufgabe_vtest ohne diese Zeile,
-- die Zeile selbst Spalte für Spalte (nur ersetzt_test anders); Schreibprüfung erwartet in aufgabe_vtest genau diese 1 Zeile (zweiter Lauf: 0).
-- LERNPAUSE: von VOR der Verweisprüfung bis zum Ende dieses Aufrufs (Mischkarten-Fenster, siehe inhalte/mathe-profi/testaufgaben-1/README.md).
-- Ein Aufruf, eine Transaktion, kein BEGIN/COMMIT. Jede Abweichung = Abbruch, ALLES zurück. Wiederholbar: ein zweiter Lauf erkennt „schon berichtigt“ (voller Sollvergleich) und schreibt nichts.
-- Je Paar: Zustand neu (alte freigegeben, neue fehlt) | fertig (alte gesperrt, neue da und gleich dem Soll in ALLEN Feldern, Regel und Fehlbildern) | zurueckgestellt (offener Verweis:
-- das Paar bleibt UNBERÜHRT – weder neue Aufgabe noch Sperre, damit die Lernkarte nie eine Aufgabe mehr zählt) | sonst Abbruch (nicht erkannt, Zwischenstand, Einheit nicht freigegeben).
-- Reihenfolge: Einheitszeilen sperren (FOR NO KEY UPDATE) -> Verweisprüfung 1 -> einfügen -> Antwortprobe (alle Soll-Antworten richtig, alle Fehlantworten gültig und falsch, Fehlbild erkannt)
-- -> je Einheit: Verweisprüfung 2 unmittelbar vor dem Sperren (neuer Verweis = Abbruch) -> Einheit 'geprueft', freigegeben = false, Einheit 'freigegeben' -> Nachprüfungen.
-- Offener Verweis auf die alte Aufgabe: ausgegebene, nicht eingelöste Mischkarte (<24 h), laufende Testsitzung mit der Aufgabe, falscher 1. Anlauf ohne Folgeversuch (<2 h).
-- Nebenwirkungsprüfung: (1) Trigger auf einheit/aufgabe/aufgabe_regel/aufgabe_fehlbild: Textsuche in der Funktion (kein Schreiben/Melden); (2) Trigger-Satz samt Funktionstext vorher = nachher;
-- (3) in KEINER Tabelle des Schemas schule steht eine von dieser Transaktion geschriebene Zeile (xmin) außer aufgabe (neu + gesperrt), aufgabe_regel, aufgabe_fehlbild, einheit
--     und der einen Zeile VT1B-170 in aufgabe_vtest;
-- (4) Fingerabdruck (md5 über die Zeilen) der UNBERÜHRTEN Zeilen von aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild vorher = nachher; (5) karte_ziel / karte_typen_noetig /
-- karte_schwer_noetig / karte_anwenden_noetig (alle vier Pflicht) je betroffener Lernkarte vorher = nachher; (6) Zahl freigegebener Aufgaben je Einheit/Vorrat/Lernkarte gleich;
-- (7) Einheitszeile nach dem Statuswechsel Spalte für Spalte gleich. GRENZEN (ehrlich): xmin sieht keine Löschungen, Sequenzänderungen, externe Effekte, fremde Schemas und nicht
-- zuverlässig Untertransaktionen; die Trigger-Textsuche sieht delegierte/dynamische Schreibvorgänge nicht (dafür (3)); versuch/karte_stand/… haben wegen laufender Kinder-Aktivität
-- keinen Fingerabdruck, nur (3); eine nach Verweisprüfung 2 gezogene Mischkarte schließt nur die Lernpause aus.
select set_config('lock_timeout', '3s', true), set_config('statement_timeout', '170s', true);
do $bbt1$
declare vt_vor jsonb; vt_nach jsonb; n_vt int := 0; zv record; n_soll_regel int; n_soll_fb int; zw record; ka schule.aufgabe; z record; z2 record; alt schule.aufgabe; neu schule.aufgabe; fehler text[] := '{}'; zurueck text[] := '{}';
  n_alt int; n_neu int; cnt bigint; f jsonb; v jsonb; b jsonb; v_vor jsonb; v_nach jsonb; xid_ xid := pg_current_xact_id()::xid; d text;
  n_neu_ges int := 0; n_gesperrt int := 0; n_fertig int := 0; n_regel_neu int := 0; n_fb_neu int := 0; tr record; trg text; trg_vor text; trg_nach text; gef text[] := '{}';
  v_bericht jsonb; audit jsonb := '{}'; erw jsonb; tab text; kk record; wert text; fn text; fp_vor text[]; fp_nach text[]; n_soll_ok int := 0; n_fb_ok int := 0;
begin
  -- Voraussetzungen (RB-S, FT-S, NF-S, Karten-Funktionen, Tabellen)
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null
     or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null
     or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null then
    raise exception 'BBT1: erst RB-S (20261204_rb_s_regelbezug.sql) und FT-S einspielen'; end if;
  if (select count(*) from pg_attribute where attrelid = 'schule.aufgabe'::regclass and attname in ('form', 'zaehlt', 'freigegeben', 'typ', 'expedition_id', 'teil') and not attisdropped) <> 6
     or position('x->>''form''' in pg_get_functiondef('schule.aufgaben_einfuegen(bigint, jsonb)'::regprocedure)) = 0 then
    raise exception 'BBT1: erst FT-S einspielen (Spalten form/zaehlt, aufgaben_einfuegen)'; end if;
  if to_regclass('schule.misch_ausgabe') is null or to_regclass('schule.testsitzung') is null or to_regclass('schule.versuch') is null then
    raise exception 'BBT1 ABBRUCH: Tabellen misch_ausgabe/testsitzung/versuch fehlen (Verweisprüfung nicht möglich)'; end if;
  foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
    if to_regprocedure('schule.' || fn || '(bigint, text)') is null then raise exception 'BBT1 ABBRUCH: schule.%(bigint, text) fehlt (Pflichtprüfung der Lernkarten-Regeln)', fn; end if;
  end loop;
  if to_regprocedure('schule.nachtest_auswahl(bigint, bigint, text, integer)') is null or to_regprocedure('schule.nachtest_stand(bigint, bigint)') is null
     or to_regprocedure('schule.test_starten_intern(bigint, jsonb)') is null
     or md5((select prosrc from pg_proc where oid = to_regprocedure('schule.test_starten_intern(bigint, jsonb)'))) is distinct from 'fd87f0545441a31dd83d309d8dc73867'
     or md5((select prosrc from pg_proc where oid = to_regprocedure('schule.nachtest_auswahl(bigint, bigint, text, integer)'))) is distinct from 'fe77413f22a7575844100f0ff0b38d29'
     or md5((select prosrc from pg_proc where oid = to_regprocedure('schule.nachtest_stand(bigint, bigint)'))) is distinct from 'a0c9666e3ce1bb5bc8426a38c3192155' then
    raise exception 'BBT1 ABBRUCH: erst VTEST-S einspielen (nachtest_auswahl, nachtest_stand und test_starten_intern müssen exakt die Fassung NACH NF-S und VTEST-S haben, mit Freigabefilter; der reine NF-S-Stand gilt nicht mehr)'; end if;
  if to_regclass('schule.aufgabe_vtest') is null then raise exception 'BBT1 ABBRUCH: Tabelle schule.aufgabe_vtest fehlt (erst VTEST-S einspielen)'; end if;
  create temp table bbt1_p on commit drop as
    select x.*, null::bigint alt_id, null::bigint neu_id, null::text zustand, null::text grund_zurueck from (values
    ('BBT1-01', 'A4-V040', 27, 'test', 'umdrehen', 'zahl', $bbj${"text": "Es gilt 2 < 5. Multipliziere beide Seiten mit (−5). Was stimmt dann?"}$bbj$::jsonb, $bbj$["−10 > −25", "−10 = −25", "10 < 25", "−10 < −25"]$bbj$::jsonb, $bbj${"index": 0}$bbj$::jsonb, null::int, $bbj${"l": "umdrehen", "t": "umdrehen", "p": "test", "s": 3, "g": "verknuepfen", "y": "zahl", "f": {"text": "Für wie viele ganze Zahlen x gilt zugleich −2x + 7 > 1 und 5 − 4x < 21?"}, "o": {"wert": 6}, "w": "Erste Ungleichung: −2x + 7 > 1 ⇒ −2x > −6 ⇒ x < 3 (durch −2 geteilt, Zeichen umgedreht). Zweite: 5 − 4x < 21 ⇒ −4x < 16 ⇒ x > −4 (durch −4 geteilt, Zeichen umgedreht). Beides zugleich: −4 < x < 3. Beide Grenzen gehören nicht dazu, also −3, −2, −1, 0, 1, 2. Das sind 6 ganze Zahlen.", "r": 90649, "form": null, "zaehlt": null}$bbj$::jsonb, 90649, $bbj${"text": "Für wie viele ganze Zahlen x gilt zugleich −2x + 7 > 1 und 5 − 4x < 21?"}$bbj$::jsonb, null::jsonb, null, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "7", "text": "eine Grenze mitgezählt – oder einfach die Differenz der Grenzen 3 − (−4) genommen", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "8", "text": "beide Grenzen mitgezählt (< wie ≤ gelesen)", "fehlbild": null, "regel": null}, {"nr": 3, "art": "zahl", "luecke": null, "wert": "0", "text": "nicht umgedreht: x > 3 und x < −4 – dann passt keine Zahl", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BBT1-02', 'K5A-V180', 28, 'test', 'netz', 'zahl', $bbj${"text": "Lässt sich das Netz aus 6 Quadraten zu einem Würfel falten?", "grafik": {"typ": "figur", "punkte": {"_0_0": [0, 0], "_0_1": [0, 1], "_1_0": [1, 0], "_0_2": [0, 2], "_1_1": [1, 1], "_0_3": [0, 3], "_1_2": [1, 2], "_1_3": [1, 3], "_2_0": [2, 0], "_2_1": [2, 1], "_2_2": [2, 2], "_2_3": [2, 3]}, "linien": [["_0_0", "_0_1"], ["_0_0", "_1_0"], ["_0_1", "_0_2"], ["_0_1", "_1_1"], ["_0_2", "_0_3"], ["_0_2", "_1_2"], ["_0_3", "_1_3"], ["_1_0", "_1_1"], ["_1_0", "_2_0"], ["_1_1", "_1_2"], ["_1_1", "_2_1"], ["_1_2", "_1_3"], ["_1_2", "_2_2"], ["_1_3", "_2_3"], ["_2_0", "_2_1"], ["_2_1", "_2_2"], ["_2_2", "_2_3"]]}}$bbj$::jsonb, $bbj$["Nein, vier Quadrate bilden einen Block – sie können nicht alle um eine Ecke herum liegen.", "Nein, ein Würfelnetz muss genau vier Quadrate in einer Reihe haben.", "Ja, beim Falten wird jede Würfelfläche genau einmal bedeckt.", "Nein, beim Falten überlappen zwei Quadrate, und eine Würfelfläche bleibt offen."]$bbj$::jsonb, $bbj${"index": 0}$bbj$::jsonb, null::int, $bbj${"l": "netz", "t": "netz", "p": "test", "s": 3, "g": "pruefung", "y": "zahl", "f": {"text": "Ein Prisma wird aus einem Streifen aus drei Rechtecken und zwei gleichen Dreiecken gefaltet. Die Rechtecke sind 9 cm, 12 cm und 15 cm breit und alle gleich hoch. Zur Wahl stehen drei Dreiecke: Bei Dreieck A sind zwei Seiten 9 cm und 12 cm lang, der Umfang ist 30 cm (Fläche etwa 40,2 cm²). Bei Dreieck B sind zwei Seiten 6 cm und 15 cm lang, der Umfang ist 36 cm (Fläche etwa 44,1 cm²). Bei Dreieck C sind zwei Seiten 9 cm und 15 cm lang, der Umfang ist 36 cm (Fläche 54 cm²). Mit dem passenden Dreieck hat das ganze Netz die Fläche 468 cm². Wie hoch sind die Rechtecke (in cm)?"}, "o": {"wert": 10, "einheit": "cm"}, "w": "Beim Falten kommt jedes Rechteck an eine Dreiecksseite: Das Dreieck braucht genau die Seiten 9 cm, 12 cm und 15 cm. Dritte Seiten: A 30 − 9 − 12 = 9 cm (9, 9, 12 – passt nicht), B 36 − 6 − 15 = 15 cm (6, 15, 15 – passt nicht, obwohl der Umfang 36 cm gleich der Streifenlänge ist), C 36 − 9 − 15 = 12 cm (9, 12, 15 – passt). Zwei Dreiecke C: 2 · 54 cm² = 108 cm². Für den Streifen bleiben 468 cm² − 108 cm² = 360 cm². Der Streifen ist 9 + 12 + 15 = 36 cm lang, also ist er 360 : 36 = 10 cm hoch.", "r": 90592, "form": null, "zaehlt": null}$bbj$::jsonb, 90592, $bbj${"text": "Ein Prisma wird aus einem Streifen aus drei Rechtecken und zwei gleichen Dreiecken gefaltet. Die Rechtecke sind 9 cm, 12 cm und 15 cm breit und alle gleich hoch. Zur Wahl stehen drei Dreiecke: Bei Dreieck A sind zwei Seiten 9 cm und 12 cm lang, der Umfang ist 30 cm (Fläche etwa 40,2 cm²). Bei Dreieck B sind zwei Seiten 6 cm und 15 cm lang, der Umfang ist 36 cm (Fläche etwa 44,1 cm²). Bei Dreieck C sind zwei Seiten 9 cm und 15 cm lang, der Umfang ist 36 cm (Fläche 54 cm²). Mit dem passenden Dreieck hat das ganze Netz die Fläche 468 cm². Wie hoch sind die Rechtecke (in cm)?"}$bbj$::jsonb, null::jsonb, null, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "10.77", "text": "Dreieck A genommen (zwei Seiten passen, die dritte nicht)", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "10.55", "text": "Dreieck B genommen (nur der Umfang passt)", "fehlbild": null, "regel": null}, {"nr": 3, "art": "zahl", "luecke": null, "wert": "11.5", "text": "nur ein Dreieck abgezogen", "fehlbild": null, "regel": null}, {"nr": 4, "art": "zahl", "luecke": null, "wert": "13", "text": "die Dreiecke nicht abgezogen", "fehlbild": null, "regel": null}, {"nr": 5, "art": "zahl", "luecke": null, "wert": "8.7", "text": "die Netzfläche wie ein Volumen durch die Grundfläche geteilt", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BBT1-03', 'K9B-V115', 29, 'test', 'umfang', 'zahl', $bbj${"text": "Ein runder Esstisch hat den Radius 70,5 cm. Wie lang ist der Umfang? Runde auf eine Nachkommastelle."}$bbj$::jsonb, null::jsonb, $bbj${"wert": 443, "einheit": "cm", "toleranz": 0.1}$bbj$::jsonb, null::int, $bbj${"l": "umfang", "t": "umfang", "p": "test", "s": 3, "g": "transfer", "y": "zahl", "f": {"text": "Ein Fahrrad mit 70 cm Raddurchmesser zieht einen Kinderanhänger. Auf derselben Strecke macht ein Rad des Fahrrads 500 Umdrehungen, ein Rad des Anhängers 700 Umdrehungen. Welchen Durchmesser hat ein Anhängerrad? Runde auf ganze Zentimeter."}, "o": {"wert": 50, "einheit": "cm"}, "w": "Strecke: 500 · π · 70 cm ≈ 109 956 cm (mit 3,14: 109 900 cm). Ein Anhängerrad legt pro Umdrehung 109 956 cm : 700 ≈ 157,1 cm zurück – das ist sein Umfang. d = u : π ≈ 157,1 : π ≈ 50 cm (mit 3,14 ebenso). Kürzer: Der Umfang ist proportional zum Durchmesser, also d = 70 cm · 500 : 700 = 50 cm.", "r": 90630, "form": null, "zaehlt": null}$bbj$::jsonb, 90630, $bbj${"text": "Ein Fahrrad mit 70 cm Raddurchmesser zieht einen Kinderanhänger. Auf derselben Strecke macht ein Rad des Fahrrads 500 Umdrehungen, ein Rad des Anhängers 700 Umdrehungen. Welchen Durchmesser hat ein Anhängerrad? Runde auf ganze Zentimeter."}$bbj$::jsonb, null::jsonb, null, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "98", "text": "das Verhältnis falsch herum: 70 · 700 : 500", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "157", "text": "den Umfang statt des Durchmessers angegeben", "fehlbild": null, "regel": null}, {"nr": 3, "art": "zahl", "luecke": null, "wert": "25", "text": "den Radius statt des Durchmessers angegeben", "fehlbild": null, "regel": null}, {"nr": 4, "art": "zahl", "luecke": null, "wert": "219.9", "text": "nur den Umfang des Fahrradrads berechnet", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BBT1-04', 'K9B-V121', 29, 'test', 'flaeche', 'zahl', $bbj${"text": "Berechne den Flächeninhalt eines Kreises mit r = 12,7 cm. Runde auf eine Nachkommastelle."}$bbj$::jsonb, null::jsonb, $bbj${"wert": 506.7, "einheit": "cm²", "toleranz": 0.1}$bbj$::jsonb, null::int, $bbj${"l": "flaeche", "t": "flaeche", "p": "test", "s": 3, "g": "verknuepfen", "y": "zahl", "f": {"text": "Ein Kreis hat den Umfang 31,4 cm. Ein Quadrat hat denselben Flächeninhalt wie dieser Kreis. Wie lang ist eine Seite des Quadrats? Runde auf eine Nachkommastelle. Rechne mit der π-Taste oder mit 3,14."}, "o": {"wert": 8.9, "einheit": "cm"}, "w": "r = u : (2 · π) = 31,4 : (2 · π) ≈ 5 cm (mit 3,14 genau 5 cm). A = π · 5² ≈ 78,5 cm². Die Quadratseite s erfüllt s · s ≈ 78,5: 8,8 · 8,8 = 77,44 und 8,9 · 8,9 = 79,21; 78,5 liegt näher an 79,21, also s ≈ 8,9 cm.", "r": 90637, "form": null, "zaehlt": null}$bbj$::jsonb, 90637, $bbj${"text": "Ein Kreis hat den Umfang 31,4 cm. Ein Quadrat hat denselben Flächeninhalt wie dieser Kreis. Wie lang ist eine Seite des Quadrats? Runde auf eine Nachkommastelle. Rechne mit der π-Taste oder mit 3,14."}$bbj$::jsonb, null::jsonb, null, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "7.9", "text": "gleichen Umfang statt gleicher Fläche genommen: 31,4 : 4", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "19.6", "text": "die Fläche durch 4 geteilt statt die Seite gesucht", "fehlbild": null, "regel": null}, {"nr": 3, "art": "zahl", "luecke": null, "wert": "17.7", "text": "den Durchmesser 10 cm als Radius genommen", "fehlbild": null, "regel": null}, {"nr": 4, "art": "zahl", "luecke": null, "wert": "78.5", "text": "die Fläche statt der Seite angegeben (Wurzel vergessen)", "fehlbild": null, "regel": null}, {"nr": 5, "art": "zahl", "luecke": null, "wert": "8.8", "text": "abgeschnitten statt gerundet (8,85… -> 8,8)", "fehlbild": null, "regel": null}, {"nr": 6, "art": "zahl", "luecke": null, "wert": "9", "text": "auf ganze Zentimeter gerundet statt auf eine Nachkommastelle", "fehlbild": null, "regel": null}]$bbj$::jsonb)
  ) x(bb, k, e, pool, l, y, af, aa, ao, ar, nrow, nr, nf, na, regel, fb);
  create temp table bbt1_z on commit drop as select x.* from (values
    ('BBT1-01', $bbj${"id": 16393, "einheit_id": 27, "stufe": 2, "pool": "test", "antworttyp": "auswahl", "teilfaehigkeit": "umdrehen"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": null, "loesungsweg": "2 → −10 und 5 → −25. −10 liegt rechts von −25 auf dem Zahlenstrahl, also −10 > −25. Das Zeichen hat sich umgedreht."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BBT1-02', $bbj${"id": 16541, "einheit_id": 28, "stufe": 2, "pool": "test", "antworttyp": "auswahl", "teilfaehigkeit": "netz"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": null, "loesungsweg": "Nein, vier Quadrate bilden einen Block – sie können nicht alle um eine Ecke herum liegen. Probe: Falte in Gedanken – lege ein Quadrat als Boden fest und klappe die Nachbarn hoch."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BBT1-03', $bbj${"id": 16680, "einheit_id": 29, "stufe": 2, "pool": "test", "antworttyp": "zahl", "teilfaehigkeit": "umfang"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": null, "loesungsweg": "u = 2 · π · 70,5 ≈ 443,0 cm."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BBT1-04', $bbj${"id": 16736, "einheit_id": 29, "stufe": 2, "pool": "test", "antworttyp": "zahl", "teilfaehigkeit": "flaeche"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": null, "loesungsweg": "A = π · 12,7² = π · 161,29 ≈ 506,7 cm²."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb)
  ) x(bb, live, vorgaenger, soll_alt, fb_alt);
  if (select count(*) from bbt1_z) <> (select count(*) from bbt1_p) or exists (select 1 from bbt1_p p where not exists (select 1 from bbt1_z w where w.bb = p.bb)) then
    raise exception 'BBT1 ABBRUCH: Zusatzdaten (Kennnummer/erwarteter Stand) passen nicht zu den Paaren'; end if;
  -- 1. Erkennen und Zustand je Paar
  for z in select * from bbt1_p order by bb collate "C" loop
    select w.* into zw from bbt1_z w where w.bb = z.bb;
    -- Kennnummer-Probe: Zeile mit der live gelesenen Kennnummer, erwarteter Stand, alter Platz eindeutig
    if zw.live ? 'id' then
    select * into ka from schule.aufgabe where id = (zw.live->>'id')::bigint;
    if ka.id is null then fehler := fehler || format('%s: Kennnummer %s (%s) nicht vorhanden', z.bb, zw.live->>'id', zw.vorgaenger); continue; end if;
    d := concat_ws(', ', case when ka.einheit_id is distinct from z.e then 'Einheit' end, case when ka.pool is distinct from z.pool then 'Vorrat' end,
      case when ka.variante_gruppe is distinct from z.l then 'Lernkarte' end, case when ka.antworttyp is distinct from (case z.bb when 'BBT1-01' then 'auswahl' when 'BBT1-02' then 'auswahl' when 'BBT1-03' then 'zahl' when 'BBT1-04' then 'zahl' end) then 'Antworttyp' end,
      case when ka.stufe is distinct from (case z.bb when 'BBT1-01' then 2 when 'BBT1-02' then 2 when 'BBT1-03' then 2 when 'BBT1-04' then 2 end) then 'Stufe' end,
      case when ka.frage is distinct from z.af then 'Frage' end, case when ka.antworten is distinct from z.aa then 'Antworten' end,
      case when ka.loesung is distinct from z.ao then 'Lösung' end, case when ka.tipp is distinct from zw.soll_alt->>'tipp' then 'Tipp' end,
      case when ka.loesungsweg is distinct from zw.soll_alt->>'loesungsweg' then 'Lösungsweg' end,
      case when z.ar is not null and ka.reihenfolge is distinct from z.ar then 'Platz' end,
      case when (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = ka.id) <> jsonb_array_length(zw.fb_alt)
             or exists (select 1 from jsonb_array_elements(zw.fb_alt) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = ka.id
               and x.nr = (y->>'nr')::smallint and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel)
               is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel'))) then 'alte Fehlbilder' end);
    if d <> '' then fehler := fehler || format('%s: Kennnummer %s (%s) hat nicht den erwarteten Stand, abweichend: %s', z.bb, ka.id, zw.vorgaenger, d); continue; end if;
    end if;
    select count(*), min(x.id) into n_alt, cnt from schule.aufgabe x
     where x.einheit_id = z.e and x.pool is not distinct from z.pool and x.variante_gruppe is not distinct from z.l and x.antworttyp is not distinct from (case z.bb when 'BBT1-01' then 'auswahl' when 'BBT1-02' then 'auswahl' when 'BBT1-03' then 'zahl' when 'BBT1-04' then 'zahl' end)
       and x.frage is not distinct from z.af and x.antworten is not distinct from z.aa and x.loesung is not distinct from z.ao and (z.ar is null or x.reihenfolge is not distinct from z.ar);
    update bbt1_p set alt_id = cnt where bb = z.bb;
    select count(*), min(x.id) into n_neu, cnt from schule.aufgabe x where x.einheit_id = z.e and x.frage is not distinct from z.nf and x.antworten is not distinct from z.na;
    update bbt1_p set neu_id = cnt where bb = z.bb;
    if n_alt > 1 or n_neu > 1 then fehler := fehler || format('%s: %s alte / %s neue Aufgaben gefunden (erwartet höchstens je eine)', z.bb, n_alt, n_neu); continue; end if;
    select * into alt from schule.aufgabe where id = (select alt_id from bbt1_p where bb = z.bb);
    select * into neu from schule.aufgabe where id = (select neu_id from bbt1_p where bb = z.bb);
    if n_alt = 1 then
      d := concat_ws(', ', case when alt.tipp is distinct from zw.soll_alt->>'tipp' then 'Tipp' end,
        case when alt.loesungsweg is distinct from zw.soll_alt->>'loesungsweg' then 'Lösungsweg' end,
        case when (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = alt.id) <> jsonb_array_length(zw.fb_alt)
               or exists (select 1 from jsonb_array_elements(zw.fb_alt) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = alt.id
                 and x.nr = (y->>'nr')::smallint and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel)
                 is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel'))) then 'alte Fehlbilder' end,
        case when exists (select 1 from schule.aufgabe x where x.einheit_id = alt.einheit_id and x.reihenfolge = alt.reihenfolge and x.id <> alt.id
          and x.pool is not distinct from alt.pool and x.variante_gruppe is not distinct from alt.variante_gruppe and x.antworttyp is not distinct from alt.antworttyp
          and x.frage is not distinct from alt.frage and x.antworten is not distinct from alt.antworten and x.loesung is not distinct from alt.loesung)
          then 'alter Platz doppelt belegt mit gleichem Inhalt (Erkennung mehrdeutig)' end);
      if d <> '' then fehler := fehler || format('%s: alte Aufgabe %s (%s) über den Inhalt erkannt, aber abweichend: %s', z.bb, alt.id, zw.vorgaenger, d); continue; end if;
      if exists (select 1 from schule.aufgabe_vtest k where (k.aufgabe_id = alt.id or k.ersetzt_test = alt.id)
                   and not (z.bb = 'BBT1-01' and k.kennung = 'VT1B-170' and k.aufgabe_id = 52098 and k.ersetzt_test = alt.id)) then   -- einzige erlaubte Ausnahme
        fehler := fehler || format('%s: alte Aufgabe %s (%s) steht in schule.aufgabe_vtest (als neue Verstehens-Aufgabe oder als ersetzte Test-Aufgabe) – nicht sperren, erst klären', z.bb, alt.id, zw.vorgaenger); continue; end if;
      if exists (select 1 from jsonb_each_text(zw.live) g where (to_jsonb(alt)->>g.key) is distinct from g.value) then
        fehler := fehler || format('%s: alte Aufgabe %s über den Inhalt erkannt, weicht aber von der Gegenprobe ab (erwartet %s, gefunden %s)', z.bb, alt.id,
          zw.live::text, (select jsonb_object_agg(g.key, to_jsonb(alt)->g.key)::text from jsonb_each(zw.live) g)); continue; end if;
    end if;
    -- gemeinsame Voraussetzung für „neu“ UND „fertig“: die Einheit ist freigegeben (ein Paar ohne Fund wird unten ohnehin gemeldet)
    if (n_alt + n_neu) > 0 and (select status from schule.einheit where id = z.e) is distinct from 'freigegeben' then
      fehler := fehler || format('%s: Einheit %s ist nicht freigegeben', z.bb, z.e); continue; end if;
    if n_alt = 1 and n_neu = 0 then
      if not alt.freigegeben then fehler := fehler || format('%s: alte Aufgabe %s ist schon gesperrt, die neue fehlt', z.bb, alt.id); continue; end if;
      if exists (select 1 from schule.aufgabe x where x.einheit_id = z.e and x.reihenfolge = z.nr) then fehler := fehler || format('%s: Platz %s in Einheit %s schon belegt', z.bb, z.nr, z.e); continue; end if;
      update bbt1_p set zustand = 'neu' where bb = z.bb;
    elsif n_alt = 1 and n_neu = 1 then
      if alt.freigegeben then fehler := fehler || format('%s: alte (%s) und neue (%s) Aufgabe sind beide gültig – Zwischenstand, nicht von diesem Paket', z.bb, alt.id, neu.id); continue; end if;
      -- fertig: neue Aufgabe VOLLSTÄNDIG gleich dem Soll (alle Felder), Regel und Fehlbilder gleich dem Soll
      if (neu.einheit_id, neu.freigegeben, neu.pool, neu.variante_gruppe, neu.antworttyp, neu.loesung, neu.reihenfolge, neu.frage, neu.antworten, neu.stufe, neu.typ, neu.form, neu.zaehlt,
          neu.teilfaehigkeit, neu.tipp, neu.loesungsweg, neu.expedition_id, neu.teil)
         is distinct from (z.e, true, z.pool, z.l, z.y, z.nrow->'o', z.nr, z.nf, z.na, (z.nrow->>'s')::smallint, z.nrow->>'g', z.nrow->>'form', z.nrow->>'zaehlt',
          z.nrow->>'t', z.nrow->>'h', z.nrow->>'w', null::bigint, null::text)
         or (neu.thema_id, neu.art, neu.punkte_max, neu.expedition_id, neu.teil) is distinct from (alt.thema_id, alt.art, alt.punkte_max, alt.expedition_id, alt.teil) then
        fehler := fehler || format('%s: neue Aufgabe %s steht schon da, weicht aber vom Soll ab (Einheit, Vorrat, Lernkarte, Antworttyp, Frage, Antworten, Lösung, Platz, Stufe, Typ, Form, zählt, Teilfähigkeit, Tipp, Lösungsweg, Expedition, Teil)', z.bb, neu.id); continue; end if;
      if (select r.regel from schule.aufgabe_regel r where r.aufgabe_id = neu.id) is distinct from z.regel
         or (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = neu.id) <> jsonb_array_length(z.fb)
         or exists (select 1 from jsonb_array_elements(z.fb) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = neu.id and x.nr = (y->>'nr')::smallint
              and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel) is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel'))) then
        fehler := fehler || format('%s: neue Aufgabe %s hat andere Regel/Fehlbilder als das Soll', z.bb, neu.id); continue; end if;
      update bbt1_p set zustand = 'fertig' where bb = z.bb;
    elsif n_alt = 0 and n_neu = 1 then
      fehler := fehler || format('%s: neue Aufgabe %s steht da, die alte wird nicht erkannt (verändert?)', z.bb, neu.id);
    else
      fehler := fehler || format('%s: weder alte noch neue Aufgabe gefunden (Einheit %s, Vorrat %s, Lernkarte %s)', z.bb, z.e, z.pool, z.l);
    end if;
  end loop;
  -- 1c. VTEST-Verweis (nur BBT1-01): VT1B-170 (aufgabe_id 52098) muss genau einmal da sein; ersetzt_test = alte Aufgabe (Zustand neu) bzw. = neue Aufgabe (fertig)
  select to_jsonb(k) into vt_vor from schule.aufgabe_vtest k where k.kennung = 'VT1B-170';
  select * into zv from bbt1_p where bb = 'BBT1-01';
  if vt_vor is null or (vt_vor->>'aufgabe_id')::bigint is distinct from 52098
     or (select count(*) from schule.aufgabe_vtest k where k.kennung = 'VT1B-170' or k.aufgabe_id = 52098) <> 1 then
    fehler := fehler || format('BBT1-01: Zeile VT1B-170 (aufgabe_id 52098) in schule.aufgabe_vtest nicht genau einmal wie erwartet (gefunden %s)', coalesce(vt_vor::text, 'keine'));
  elsif zv.zustand = 'neu' and (vt_vor->>'ersetzt_test')::bigint is distinct from zv.alt_id then
    fehler := fehler || format('BBT1-01: VT1B-170.ersetzt_test ist %s, erwartet die alte Aufgabe %s', vt_vor->>'ersetzt_test', zv.alt_id);
  elsif zv.zustand = 'fertig' and (vt_vor->>'ersetzt_test')::bigint is distinct from zv.neu_id then
    fehler := fehler || format('BBT1-01: schon berichtigt, aber VT1B-170.ersetzt_test ist %s statt der neuen Aufgabe %s', vt_vor->>'ersetzt_test', zv.neu_id);
  elsif zv.zustand = 'fertig' and exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = zv.neu_id or k.aufgabe_id = zv.alt_id or k.ersetzt_test = zv.alt_id) then
    fehler := fehler || format('BBT1-01: neue (%s) oder alte (%s) Aufgabe steht zusätzlich in schule.aufgabe_vtest', zv.neu_id, zv.alt_id);
  end if;
  if array_length(fehler, 1) > 0 then raise exception 'BBT1 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 1b. Einheitszeilen der zu ändernden Paare sperren (FOR NO KEY UPDATE: Fremdschlüssel-Einfügungen der Kinder werden nicht blockiert); erst DANACH die Verweisprüfung
  perform 1 from schule.einheit where id in (select e from bbt1_p where zustand = 'neu') order by id for no key update;
  -- 2. Verweisprüfung 1 -> Paar zurückstellen
  for z in select * from bbt1_p where zustand = 'neu' order by bb collate "C" loop
    gef := '{}';
    if exists (select 1 from schule.misch_ausgabe m where m.aufgabe_id = z.alt_id and m.eingeloest_am is null and m.verfallen_am is null and m.ausgegeben_am > now() - interval '24 hours') then gef := gef || 'offene Mischkarte'::text; end if;
    if exists (select 1 from schule.testsitzung s where z.alt_id = any(s.aufgaben) and s.status <> 'abgeschlossen' and s.abgeschlossen_am is null) then gef := gef || 'laufende Testsitzung'::text; end if;
    if exists (select 1 from schule.versuch v where v.aufgabe_id = z.alt_id and v.anlauf = 1 and not v.richtig and v.testsitzung_id is null and v.am > now() - interval '2 hours'
         and not exists (select 1 from schule.versuch w where w.lernender_id = v.lernender_id and w.aufgabe_id = v.aufgabe_id and w.am > v.am)) then gef := gef || 'falscher 1. Anlauf ohne zweiten Versuch'::text; end if;
    if array_length(gef, 1) > 0 then
      update bbt1_p set zustand = 'zurueckgestellt', grund_zurueck = array_to_string(gef, ', ') where bb = z.bb;
      zurueck := zurueck || (z.bb || ' (Aufgabe ' || z.alt_id || '): ' || array_to_string(gef, ', '));
    end if;
  end loop;
  -- ALLE ODER KEINS (Urteil 1264): ein offener Verweis auf eine alte Aufgabe bricht den ganzen Lauf ab, kein Teillauf
  if array_length(zurueck, 1) > 0 then raise exception 'BBT1 ABBRUCH, alles zurückgerollt: offener Verweis – es werden alle % Paare oder keins berichtigt. Lernpause abwarten und nochmals ausführen. Betroffen: %', (select count(*) from bbt1_p), array_to_string(zurueck, ' | '); end if;
  select count(*) into n_neu_ges from bbt1_p where zustand = 'neu';
  select count(*) into n_fertig from bbt1_p where zustand = 'fertig';
  -- 3. Vorher-Stand (nur für Paare, die geändert werden)
  create temp table bbt1_k on commit drop as select distinct e, l, pool from bbt1_p where zustand = 'neu';
  create temp table bbt1_v on commit drop as select kx.e, kx.l, kx.pool, null::text karte_vor, null::text karte_nach,
    (select count(*) from schule.aufgabe x where x.einheit_id = kx.e and x.pool = kx.pool and x.variante_gruppe = kx.l and x.freigegeben) frei_vor, null::bigint frei_nach from bbt1_k kx;
  for kk in select * from bbt1_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    update bbt1_v set karte_vor = wert where e = kk.e and l = kk.l and pool = kk.pool;
  end loop;
  select coalesce(string_agg(cl.relname || ':' || g.tgname || ':' || md5(pg_get_triggerdef(g.oid)) || ':' || md5(p.prosrc), ',' order by cl.relname, g.tgname), '') into trg_vor
    from pg_trigger g join pg_class cl on cl.oid = g.tgrelid join pg_proc p on p.oid = g.tgfoid
   where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild');
  -- Trigger auf einheit/aufgabe/aufgabe_regel/aufgabe_fehlbild dürfen weder schreiben noch melden (Textsuche in der Funktion); die bekannten Schutz-Trigger sind harmlos
  for tr in select cl.relname, tg.tgname, p.proname, p.prosrc from pg_trigger tg join pg_class cl on cl.oid = tg.tgrelid join pg_proc p on p.oid = tg.tgfoid
            where not tg.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild') loop
    if tr.prosrc ~* '(insert\s+into|delete\s+from|update\s+[a-z_.]+\s+set|pg_notify|net\.http|http_|dblink|truncate)' then
      fehler := fehler || format('Trigger %s.%s (Funktion %s) schreibt oder meldet vielleicht – von Hand prüfen (select prosrc from pg_proc where proname = ''%s'')', tr.relname, tr.tgname, tr.proname, tr.proname); end if;
  end loop;
  -- FESTE Soll-Liste der Schutz-Trigger (Tabelle:Name): genau diese fünf, keine weiteren, keine fehlenden
  if exists (select 1 from (select cl.relname || ':' || g.tgname as n from pg_trigger g join pg_class cl on cl.oid = g.tgrelid
                             where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild')) ist
              full join (select unnest(array['einheit:einheit_schutz', 'aufgabe:aufgabe_schutz', 'aufgabe:aufgabe_bedingung_schutz', 'aufgabe_regel:aufgabe_regel_schutz', 'aufgabe_fehlbild:aufgabe_fehlbild_schutz']) as n) soll
                     on ist.n = soll.n where ist.n is null or soll.n is null) then   -- Mengenvergleich in beide Richtungen: unabhängig von der Kollation der Datenbank
    fehler := fehler || format('Trigger auf einheit/aufgabe/aufgabe_regel/aufgabe_fehlbild weichen von der festen Soll-Liste ab (erwartet einheit_schutz, aufgabe_schutz, aufgabe_bedingung_schutz, aufgabe_regel_schutz, aufgabe_fehlbild_schutz); gefunden: %s',
      coalesce((select string_agg(cl.relname || ':' || g.tgname, ', ' order by cl.relname, g.tgname) from pg_trigger g join pg_class cl on cl.oid = g.tgrelid
       where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild')), '(keine)')); end if;
  if array_length(fehler, 1) > 0 then raise exception 'BBT1 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  create temp table bbt1_e on commit drop as select x.id from (select distinct e id from bbt1_p where zustand = 'neu') x;
  create temp table bbt1_a on commit drop as select x.id, to_jsonb(x) - 'freigegeben' vor, null::jsonb nach from schule.aufgabe x where x.id in (select alt_id from bbt1_p where zustand = 'neu');
  -- Fingerabdruck der unberührten Zeilen (vorher)
  fp_vor := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bbt1_p where zustand = 'neu')),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select id from bbt1_e)),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x where x.kennung is distinct from 'VT1B-170')];
  -- 4. Neue Aufgaben einfügen, Regel und Fehlbilder schreiben
  for z in select * from bbt1_p where zustand = 'neu' order by bb collate "C" loop
    select * into alt from schule.aufgabe where id = z.alt_id;
    n_neu := schule.aufgaben_einfuegen(z.e, jsonb_build_array(z.nrow));
    if n_neu <> 1 then fehler := fehler || format('%s: %s statt 1 Aufgabe eingefügt', z.bb, n_neu); continue; end if;
    select * into neu from schule.aufgabe x where x.einheit_id = z.e and x.frage is not distinct from z.nf and x.antworten is not distinct from z.na;
    update bbt1_p set neu_id = neu.id where bb = z.bb;
    if neu.id is null or (neu.einheit_id, neu.freigegeben, neu.pool, neu.variante_gruppe, neu.antworttyp, neu.loesung, neu.reihenfolge, neu.frage, neu.antworten, neu.stufe, neu.typ, neu.form, neu.zaehlt,
          neu.teilfaehigkeit, neu.tipp, neu.loesungsweg, neu.expedition_id, neu.teil)
         is distinct from (z.e, true, z.pool, z.l, z.y, z.nrow->'o', z.nr, z.nf, z.na, (z.nrow->>'s')::smallint, z.nrow->>'g', z.nrow->>'form', z.nrow->>'zaehlt',
          z.nrow->>'t', z.nrow->>'h', z.nrow->>'w', null::bigint, null::text) then
      fehler := fehler || format('%s: eingefügte Aufgabe %s hat nicht die Werte des Pakets', z.bb, neu.id); continue; end if;
    -- Alt/Neu-Gleichheit: zählt NULL und 'ja' gelten als gleich (fachlich: schule.aufgabe_zaehlt = „zaehlt is distinct from 'nein'“, FT-S Regel 5); alles andere exakt
    if (alt.thema_id, alt.art, alt.stufe, alt.variante_gruppe, alt.antworttyp, alt.pool, alt.punkte_max, coalesce(alt.zaehlt, 'ja'), alt.expedition_id, alt.teil)
       is distinct from (neu.thema_id, neu.art, (case z.bb when 'BBT1-01' then 2 when 'BBT1-02' then 2 when 'BBT1-03' then 2 when 'BBT1-04' then 2 end)::smallint, neu.variante_gruppe, (case z.bb when 'BBT1-01' then 'auswahl' when 'BBT1-02' then 'auswahl' when 'BBT1-03' then 'zahl' when 'BBT1-04' then 'zahl' end), neu.pool, neu.punkte_max, coalesce(neu.zaehlt, 'ja'), neu.expedition_id, neu.teil) then
      fehler := fehler || format('%s: neue Aufgabe %s unterscheidet sich von der alten %s in Thema/Art/Stufe/Lernkarte/Typ/Vorrat/Punkte/zählt', z.bb, neu.id, alt.id); continue; end if;
    if z.regel is not null then
      insert into schule.aufgabe_regel (aufgabe_id, regel) values (neu.id, z.regel) on conflict do nothing;
      get diagnostics cnt = row_count; n_regel_neu := n_regel_neu + cnt;
    end if;
    for f in select * from jsonb_array_elements(z.fb) loop
      insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
      values (neu.id, (f->>'nr')::smallint, f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel') on conflict do nothing;
      get diagnostics cnt = row_count; n_fb_neu := n_fb_neu + cnt;
    end loop;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BBT1 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 4b. Antwortprobe über die Bewertungsfunktion (neue UND schon vorhandene neue): Soll-Antwort richtig, jede Fehlantwort gültig und falsch und als genau dieses Fehlbild erkannt
  for z in select * from bbt1_p where zustand in ('neu', 'fertig') order by bb collate "C" loop
    select * into neu from schule.aufgabe where id = z.neu_id;
    v := case z.y when 'zahl' then jsonb_build_object('wert', replace(z.nrow->'o'->>'wert', '.', ',')) when 'luecken' then jsonb_build_object('werte', z.nrow->'o'->'werte')
                  when 'auswahl' then jsonb_build_object('index', z.nrow->'o'->'index') end;
    b := schule.antwort_bewerten(neu, v);
    if coalesce((b->>'format_ok')::boolean, false) and coalesce((b->>'richtig')::boolean, false) then n_soll_ok := n_soll_ok + 1;
    else fehler := fehler || format('%s: die Soll-Antwort %s wird nicht als richtig bewertet (%s)', z.bb, v, b); end if;
    for f in select * from jsonb_array_elements(z.fb) loop
      v := schule.fehlbild_probeantwort(neu, f->>'art', (f->>'luecke')::int, f->>'wert');
      b := schule.antwort_bewerten(neu, v);
      if not coalesce((b->>'format_ok')::boolean, false) or coalesce((b->>'richtig')::boolean, true) then
        fehler := fehler || format('%s: Fehlbild %s – Antwort %s wird nicht als gültig und falsch bewertet (%s)', z.bb, f->>'nr', v, b); continue; end if;
      if schule.fehlbild_finden(neu, v) is distinct from (f->>'nr')::smallint then fehler := fehler || format('%s: Fehlbild %s wird an der Antwort %s nicht wiedererkannt', z.bb, f->>'nr', v); continue; end if;
      n_fb_ok := n_fb_ok + 1;
    end loop;
    if (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = neu.id) <> jsonb_array_length(z.fb)
       or (select r.regel from schule.aufgabe_regel r where r.aufgabe_id = neu.id) is distinct from z.regel then
      fehler := fehler || format('%s: Aufgabe %s hat andere Regel/Fehlbilder in der Datenbank als im Paket', z.bb, neu.id); end if;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BBT1 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 5. Alte Aufgaben sperren (je Einheit: Verweisprüfung 2, dann kurz 'geprueft', freigegeben = false, zurück 'freigegeben'; Einheitszeile danach unverändert)
  for tr in select id from bbt1_e order by id loop
    perform 1 from schule.einheit where id = tr.id for no key update;
    for z2 in select * from bbt1_p where zustand = 'neu' and e = tr.id order by bb collate "C" loop
    gef := '{}';
    if exists (select 1 from schule.misch_ausgabe m where m.aufgabe_id = z2.alt_id and m.eingeloest_am is null and m.verfallen_am is null and m.ausgegeben_am > now() - interval '24 hours') then gef := gef || 'offene Mischkarte'::text; end if;
    if exists (select 1 from schule.testsitzung s where z2.alt_id = any(s.aufgaben) and s.status <> 'abgeschlossen' and s.abgeschlossen_am is null) then gef := gef || 'laufende Testsitzung'::text; end if;
    if exists (select 1 from schule.versuch v where v.aufgabe_id = z2.alt_id and v.anlauf = 1 and not v.richtig and v.testsitzung_id is null and v.am > now() - interval '2 hours'
         and not exists (select 1 from schule.versuch w where w.lernender_id = v.lernender_id and w.aufgabe_id = v.aufgabe_id and w.am > v.am)) then gef := gef || 'falscher 1. Anlauf ohne zweiten Versuch'::text; end if;
      if array_length(gef, 1) > 0 then
        raise exception 'BBT1 ABBRUCH, alles zurückgerollt: % hat nach der ersten Prüfung einen offenen Verweis bekommen (Aufgabe %: %) – Lernpause einhalten und nochmals ausführen', z2.bb, z2.alt_id, array_to_string(gef, ', ');
      end if;
    end loop;
    select to_jsonb(x) into v_vor from schule.einheit x where x.id = tr.id;
    if v_vor->>'status' <> 'freigegeben' then fehler := fehler || format('Einheit %s ist nicht freigegeben', tr.id); continue; end if;
    update schule.einheit set status = 'geprueft' where id = tr.id;
    update schule.aufgabe set freigegeben = false where id in (select alt_id from bbt1_p where zustand = 'neu' and e = tr.id) and freigegeben;
    get diagnostics cnt = row_count;
    n_gesperrt := n_gesperrt + cnt;
    if cnt <> (select count(*) from bbt1_p where zustand = 'neu' and e = tr.id) then fehler := fehler || format('Einheit %s: %s statt %s Aufgaben gesperrt', tr.id, cnt, (select count(*) from bbt1_p where zustand = 'neu' and e = tr.id)); end if;
    update schule.einheit set status = 'freigegeben' where id = tr.id;
    select to_jsonb(x) into v_nach from schule.einheit x where x.id = tr.id;
    if v_nach is distinct from v_vor then fehler := fehler || format('Einheit %s hat sich durch den Statuswechsel verändert (Nebenwirkung): vorher %s, nachher %s', tr.id, left(v_vor::text, 300), left(v_nach::text, 300)); end if;
  end loop;
  -- 5b. VTEST-Verweis umhängen (nur BBT1-01, nur wenn eben berichtigt): VT1B-170.ersetzt_test alte -> neue Aufgabe, genau 1 Zeile, sonst Spalte für Spalte gleich
  select * into zv from bbt1_p where bb = 'BBT1-01';
  if zv.zustand = 'neu' then
    update schule.aufgabe_vtest set ersetzt_test = zv.neu_id where kennung = 'VT1B-170' and aufgabe_id = 52098 and ersetzt_test = zv.alt_id;
    get diagnostics n_vt = row_count;
    select to_jsonb(k) into vt_nach from schule.aufgabe_vtest k where k.kennung = 'VT1B-170';
    if n_vt <> 1 or (vt_nach - 'ersetzt_test') is distinct from (vt_vor - 'ersetzt_test') or (vt_nach->>'ersetzt_test')::bigint is distinct from zv.neu_id then
      fehler := fehler || format('BBT1-01: VT1B-170 nicht wie erwartet umgehängt (%s Zeilen; vorher %s, nachher %s)', n_vt, vt_vor::text, coalesce(vt_nach::text, 'keine')); end if;
    if exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = zv.neu_id or k.aufgabe_id = zv.alt_id or k.ersetzt_test = zv.alt_id) then
      fehler := fehler || format('BBT1-01: nach dem Umhängen steht die neue (%s) oder alte (%s) Aufgabe noch in schule.aufgabe_vtest', zv.neu_id, zv.alt_id); end if;
  end if;
  update bbt1_a set nach = (select to_jsonb(x) - 'freigegeben' from schule.aufgabe x where x.id = bbt1_a.id);
  if exists (select 1 from bbt1_a x where x.nach is distinct from x.vor) or exists (select 1 from schule.aufgabe x where x.id in (select id from bbt1_a) and x.freigegeben) then
    fehler := fehler || 'eine alte Aufgabe ist nicht gesperrt oder hat sich in einer anderen Spalte als freigegeben verändert'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BBT1 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 6. Nachher: Lernkarten-Regeln, Zählungen, Trigger, Fingerabdruck, Schreib-Prüfung über das ganze Schema
  for kk in select * from bbt1_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    select count(*) into cnt from schule.aufgabe x where x.einheit_id = kk.e and x.pool = kk.pool and x.variante_gruppe = kk.l and x.freigegeben;
    update bbt1_v set karte_nach = wert, frei_nach = cnt where e = kk.e and l = kk.l and pool = kk.pool;
  end loop;
  if exists (select 1 from bbt1_v where karte_vor is distinct from karte_nach or frei_vor <> frei_nach) then
    fehler := fehler || ('Lernkarten-Regeln ändern sich: ' || (select string_agg(format('Einheit %s/%s/%s: %s -> %s (freigegeben %s -> %s)', e, l, pool, karte_vor, karte_nach, frei_vor, frei_nach), ' | ')
                                                                from bbt1_v where karte_vor is distinct from karte_nach or frei_vor <> frei_nach)); end if;
  select coalesce(string_agg(cl.relname || ':' || g.tgname || ':' || md5(pg_get_triggerdef(g.oid)) || ':' || md5(p.prosrc), ',' order by cl.relname, g.tgname), '') into trg_nach
    from pg_trigger g join pg_class cl on cl.oid = g.tgrelid join pg_proc p on p.oid = g.tgfoid
   where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild');
  if trg_vor <> trg_nach then fehler := fehler || 'der Trigger-Satz hat sich während des Pakets verändert'::text; end if;
  fp_nach := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bbt1_p where zustand = 'neu')
                      and x.id not in (select neu_id from bbt1_p where zustand = 'neu')),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select id from bbt1_e)),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x where x.aufgabe_id not in (select neu_id from bbt1_p where zustand = 'neu')),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x where x.aufgabe_id not in (select neu_id from bbt1_p where zustand = 'neu')),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x where x.kennung is distinct from 'VT1B-170')];
  if fp_vor is distinct from fp_nach then fehler := fehler || 'Fingerabdruck der unberührten Zeilen (aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest) hat sich geändert (fremde Änderung oder Nebenwirkung)'::text; end if;
  erw := jsonb_build_object('aufgabe', n_neu_ges * 2, 'aufgabe_regel', n_regel_neu, 'aufgabe_fehlbild', n_fb_neu, 'einheit', (select count(*) from bbt1_e), 'aufgabe_vtest', n_vt);
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using xid_;
    if cnt > 0 or erw ? tab then audit := audit || jsonb_build_object(tab, cnt); end if;
    if cnt <> coalesce((erw->>tab)::int, 0) then fehler := fehler || format('Tabelle schule.%s: %s von diesem Paket geschriebene Zeilen, erwartet %s (Nebenwirkung?)', tab, cnt, coalesce((erw->>tab)::int, 0)); end if;
  end loop;
  if n_neu_ges > 0 and (select count(*) from schule.aufgabe x join bbt1_p p on p.neu_id = x.id where p.zustand = 'neu' and x.freigegeben) <> n_neu_ges then fehler := fehler || 'Zahl der neuen gültigen Aufgaben stimmt nicht'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BBT1 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  select coalesce(sum(case when regel is not null then 1 else 0 end), 0), coalesce(sum(jsonb_array_length(fb)), 0) into n_soll_regel, n_soll_fb from bbt1_p where zustand = 'neu';
  if n_gesperrt <> n_neu_ges then fehler := fehler || format('Zählprüfung: %s neu eingefügt, aber %s alte gesperrt', n_neu_ges, n_gesperrt); end if;
  if n_regel_neu <> n_soll_regel or n_fb_neu <> n_soll_fb then fehler := fehler || format('Zählprüfung: Regeln %s (Soll %s), Fehlbilder %s (Soll %s)', n_regel_neu, n_soll_regel, n_fb_neu, n_soll_fb); end if;
  if n_neu_ges + n_fertig + coalesce(array_length(zurueck, 1), 0) <> (select count(*) from bbt1_p)
     or exists (select 1 from bbt1_p where zustand is distinct from 'neu' and zustand is distinct from 'fertig' and zustand is distinct from 'zurueckgestellt') then
    fehler := fehler || 'Zählprüfung: Zustände der Paare ergeben nicht die Gesamtzahl'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BBT1 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  v_bericht := jsonb_build_object('paare', (select count(*) from bbt1_p), 'neu_eingefuegt', n_neu_ges, 'alte_gesperrt', n_gesperrt, 'schon_berichtigt', n_fertig, 'zurueckgestellt', to_jsonb(zurueck),
    'regeln_neu', n_regel_neu, 'fehlbilder_neu', n_fb_neu, 'einheiten_geaendert', (select count(*) from bbt1_e), 'sollantworten_richtig', n_soll_ok, 'fehlantworten_gueltig_und_falsch', n_fb_ok,
    'trigger', trg_nach, 'schreibzeilen_je_tabelle', audit, 'lernkarten_regeln_gleich', true, 'fingerabdruck_unberuehrter_zeilen_gleich', true, 'nf_s_vorhanden', true,
    'grenzen', 'xmin sieht keine Löschungen, Sequenzänderungen, externe Effekte, fremde Schemas, nicht zuverlässig Untertransaktionen; Trigger-Textsuche sieht delegierte/dynamische Schreibvorgänge nicht; kein Fingerabdruck für versuch/karte_stand (laufende Kinder-Aktivität); Mischkarte nach Verweisprüfung 2 nur durch Lernpause ausgeschlossen',
    'vtest_umgehaengt', n_vt, 'vt1b_170_ersetzt_test', jsonb_build_object('vorher', vt_vor->'ersetzt_test', 'nachher', (select to_jsonb(k.ersetzt_test) from schule.aufgabe_vtest k where k.kennung = 'VT1B-170')),
    'kennnummern_geprueft', true, 'alte_ids', (select jsonb_object_agg(bb, alt_id order by bb) from bbt1_p), 'fehler', 0);
  raise exception 'PROBELAUF bestanden, ALLES zurückgerollt (nichts eingespielt): %', v_bericht::text;
end $bbt1$;
select count(*) filter (where freigegeben) as neu_gueltig, count(*) as neu_gesamt from schule.aufgabe where (einheit_id, reihenfolge) in ((27, 90649), (28, 90592), (29, 90630), (29, 90637));
