-- Bestands-Berichtigung 2 (PROBELAUF (rollt am Ende ALLES zurück)): 5 Paare (alte Aufgabe -> berichtigte neue), 0 Regeln, 13 Fehlbilder, 3 Einheiten.
-- Gleiches Verfahren wie Bestands-Berichtigung 1 (tools/bestand_berichtigung2_sql.py), Stand nach Urteil 1250. Alle 5 Paare sind Pflicht.
-- Kennnummer-Probe je Paar: die Zeile mit der live gelesenen Kennnummer muss da sein und den erwarteten Stand haben (Einheit, Vorrat, Lernkarte, Antworttyp,
-- Frage-JSON, Antworten, Lösung, Tipp, Lösungsweg, alte Fehlbilder, bei Runden-Aufgaben Platz; alter Platz nicht doppelt belegt), danach die über den INHALT
-- erkannte alte Aufgabe = diese Kennnummer mit Einheit/Stufe/Vorrat/Antworttyp (ggf. Teilfähigkeit) wie live gelesen. Jede Abweichung = Abbruch.
-- Zählprüfungen am Ende: neu = gesperrt, Regeln/Fehlbilder = Soll, neu + fertig + zurückgestellt = alle Paare.
-- BETRIEB: in einer Lernpause, EIN Transaktionsaufruf (die ganze Datei), keine parallelen Inhaltsimporte. Erwarteter Bericht am Live-Stand (Urteil 1250):
-- neu_eingefuegt 5, alte_gesperrt 5, regeln_neu 0, fehlbilder_neu 13, einheiten_geaendert 3, zurueckgestellt [] (zweiter Lauf: schon_berichtigt 5).
-- VORAUSSETZUNG: NF-S (nachtest_auswahl/nachtest_stand/test_starten_intern nur mit freigegebenen Aufgaben, tools/tests/aus/nf_s_einspielen.sql) ist eingespielt – sonst Abbruch.
-- LERNPAUSE: von VOR der Verweisprüfung bis zum Ende dieses Aufrufs (Mischkarten-Fenster, siehe inhalte/mathe-profi/bestand-berichtigung-2/README.md).
-- Ein Aufruf, eine Transaktion, kein BEGIN/COMMIT. Jede Abweichung = Abbruch, ALLES zurück. Wiederholbar: ein zweiter Lauf erkennt „schon berichtigt“ (voller Sollvergleich) und schreibt nichts.
-- Je Paar: Zustand neu (alte freigegeben, neue fehlt) | fertig (alte gesperrt, neue da und gleich dem Soll in ALLEN Feldern, Regel und Fehlbildern) | zurueckgestellt (offener Verweis:
-- das Paar bleibt UNBERÜHRT – weder neue Aufgabe noch Sperre, damit die Lernkarte nie eine Aufgabe mehr zählt) | sonst Abbruch (nicht erkannt, Zwischenstand, Einheit nicht freigegeben).
-- Reihenfolge: Einheitszeilen sperren (FOR NO KEY UPDATE) -> Verweisprüfung 1 -> einfügen -> Antwortprobe (alle Soll-Antworten richtig, alle Fehlantworten gültig und falsch, Fehlbild erkannt)
-- -> je Einheit: Verweisprüfung 2 unmittelbar vor dem Sperren (neuer Verweis = Abbruch) -> Einheit 'geprueft', freigegeben = false, Einheit 'freigegeben' -> Nachprüfungen.
-- Offener Verweis auf die alte Aufgabe: ausgegebene, nicht eingelöste Mischkarte (<24 h), laufende Testsitzung mit der Aufgabe, falscher 1. Anlauf ohne Folgeversuch (<2 h).
-- Nebenwirkungsprüfung: (1) Trigger auf einheit/aufgabe/aufgabe_regel/aufgabe_fehlbild: Textsuche in der Funktion (kein Schreiben/Melden); (2) Trigger-Satz samt Funktionstext vorher = nachher;
-- (3) in KEINER Tabelle des Schemas schule steht eine von dieser Transaktion geschriebene Zeile (xmin) außer aufgabe (neu + gesperrt), aufgabe_regel, aufgabe_fehlbild, einheit;
-- (4) Fingerabdruck (md5 über die Zeilen) der UNBERÜHRTEN Zeilen von aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild vorher = nachher; (5) karte_ziel / karte_typen_noetig /
-- karte_schwer_noetig / karte_anwenden_noetig (alle vier Pflicht) je betroffener Lernkarte vorher = nachher; (6) Zahl freigegebener Aufgaben je Einheit/Vorrat/Lernkarte gleich;
-- (7) Einheitszeile nach dem Statuswechsel Spalte für Spalte gleich. GRENZEN (ehrlich): xmin sieht keine Löschungen, Sequenzänderungen, externe Effekte, fremde Schemas und nicht
-- zuverlässig Untertransaktionen; die Trigger-Textsuche sieht delegierte/dynamische Schreibvorgänge nicht (dafür (3)); versuch/karte_stand/… haben wegen laufender Kinder-Aktivität
-- keinen Fingerabdruck, nur (3); eine nach Verweisprüfung 2 gezogene Mischkarte schließt nur die Lernpause aus.
select set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
do $bb2$
declare n_soll_regel int; n_soll_fb int; zw record; ka schule.aufgabe; z record; z2 record; alt schule.aufgabe; neu schule.aufgabe; fehler text[] := '{}'; zurueck text[] := '{}';
  n_alt int; n_neu int; cnt bigint; f jsonb; v jsonb; b jsonb; v_vor jsonb; v_nach jsonb; xid_ xid := pg_current_xact_id()::xid; d text;
  n_neu_ges int := 0; n_gesperrt int := 0; n_fertig int := 0; n_regel_neu int := 0; n_fb_neu int := 0; tr record; trg text; trg_vor text; trg_nach text; gef text[] := '{}';
  v_bericht jsonb; audit jsonb := '{}'; erw jsonb; tab text; kk record; wert text; fn text; fp_vor text[]; fp_nach text[]; n_soll_ok int := 0; n_fb_ok int := 0;
begin
  -- Voraussetzungen (RB-S, FT-S, NF-S, Karten-Funktionen, Tabellen)
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null
     or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null
     or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null then
    raise exception 'BB2: erst RB-S (20261204_rb_s_regelbezug.sql) und FT-S einspielen'; end if;
  if (select count(*) from pg_attribute where attrelid = 'schule.aufgabe'::regclass and attname in ('form', 'zaehlt', 'freigegeben', 'typ', 'expedition_id', 'teil') and not attisdropped) <> 6
     or position('x->>''form''' in pg_get_functiondef('schule.aufgaben_einfuegen(bigint, jsonb)'::regprocedure)) = 0 then
    raise exception 'BB2: erst FT-S einspielen (Spalten form/zaehlt, aufgaben_einfuegen)'; end if;
  if to_regclass('schule.misch_ausgabe') is null or to_regclass('schule.testsitzung') is null or to_regclass('schule.versuch') is null then
    raise exception 'BB2 ABBRUCH: Tabellen misch_ausgabe/testsitzung/versuch fehlen (Verweisprüfung nicht möglich)'; end if;
  foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
    if to_regprocedure('schule.' || fn || '(bigint, text)') is null then raise exception 'BB2 ABBRUCH: schule.%(bigint, text) fehlt (Pflichtprüfung der Lernkarten-Regeln)', fn; end if;
  end loop;
  if to_regprocedure('schule.nachtest_auswahl(bigint, bigint, text, integer)') is null or to_regprocedure('schule.nachtest_stand(bigint, bigint)') is null
     or to_regprocedure('schule.test_starten_intern(bigint, jsonb)') is null
     or md5((select prosrc from pg_proc where oid = to_regprocedure('schule.test_starten_intern(bigint, jsonb)'))) <> '7abcd2918f5042142d8720ae044b36c1'
     or md5((select prosrc from pg_proc where oid = to_regprocedure('schule.nachtest_auswahl(bigint, bigint, text, integer)'))) <> 'ca0c30a1913c27b5de0a5505a76a53e5'
     or md5((select prosrc from pg_proc where oid = to_regprocedure('schule.nachtest_stand(bigint, bigint)'))) <> '971ea734cc6cf986e438a29995cb66cf' then
    raise exception 'BB2 ABBRUCH: erst NF-S einspielen (nachtest_auswahl, nachtest_stand und test_starten_intern müssen exakt die neue Fassung mit Freigabefilter haben)'; end if;
  create temp table bb2_p on commit drop as
    select x.*, null::bigint alt_id, null::bigint neu_id, null::text zustand, null::text grund_zurueck from (values
    ('BB2-1', 'K8-V184', 34, 'uebung', 'multiplizieren', 'zahl', $bbj${"text": "Ein Zug fährt 90/x km pro Minute, und zwar 2x Minuten lang. Wie weit fährt er?"}$bbj$::jsonb, null::jsonb, $bbj${"wert": 180, "einheit": "km"}$bbj$::jsonb, null, $bbj${"l": "multiplizieren", "t": "multiplizieren", "p": "uebung", "s": 2, "g": "einkleidung", "y": "zahl", "f": {"text": "Ein Zug fährt mit gleichbleibendem Tempo. Für 90 km braucht er genau x Minuten. Seine ganze Fahrt dauert doppelt so lange, also 2x Minuten. Wie weit fährt er auf der ganzen Fahrt?"}, "o": {"wert": 180, "einheit": "km"}, "h": "Rechne zuerst, wie weit er in einer Minute kommt.", "w": "Für 90 km braucht er x Minuten, pro Minute fährt er also 90/x km. Die ganze Fahrt dauert 2x Minuten: (90/x) · 2x = 180x/x = 180. Antwort: Er fährt 180 km.", "r": 90668, "form": null, "zaehlt": null}$bbj$::jsonb, 90668, $bbj${"text": "Ein Zug fährt mit gleichbleibendem Tempo. Für 90 km braucht er genau x Minuten. Seine ganze Fahrt dauert doppelt so lange, also 2x Minuten. Wie weit fährt er auf der ganzen Fahrt?"}$bbj$::jsonb, null::jsonb, null, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "90", "text": "nur die 90 km genommen, nicht mit der doppelten Fahrzeit malgenommen", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "45", "text": "90 : 2 gerechnet statt 90 · 2", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB2-2', 'K8-V185', 34, 'uebung', 'multiplizieren', 'zahl', $bbj${"text": "Ein Drucker druckt 60/x Seiten pro Sekunde, und zwar 5x/2 Sekunden lang. Das Papier wiegt 80 g pro m². Wie viele Seiten druckt er?"}$bbj$::jsonb, null::jsonb, $bbj${"wert": 150}$bbj$::jsonb, null, $bbj${"l": "multiplizieren", "t": "multiplizieren", "p": "uebung", "s": 3, "g": "pruefung", "y": "zahl", "f": {"text": "Ein Drucker druckt mit gleichbleibendem Tempo. Für 60 Seiten braucht er genau x Sekunden. Er läuft zweieinhalbmal so lange, also 5x/2 Sekunden. Das Papier wiegt 80 g pro m². Wie viele Seiten druckt er?"}, "o": {"wert": 150}, "h": "Welche Angabe brauchst du nicht?", "w": "Für 60 Seiten braucht er x Sekunden, pro Sekunde druckt er also 60/x Seiten. In 5x/2 Sekunden sind das (60/x) · (5x/2) = 300x/(2x) = 150. Das Papiergewicht wird nicht gebraucht. Antwort: Er druckt 150 Seiten.", "r": 90669, "form": null, "zaehlt": null}$bbj$::jsonb, 90669, $bbj${"text": "Ein Drucker druckt mit gleichbleibendem Tempo. Für 60 Seiten braucht er genau x Sekunden. Er läuft zweieinhalbmal so lange, also 5x/2 Sekunden. Das Papier wiegt 80 g pro m². Wie viele Seiten druckt er?"}$bbj$::jsonb, null::jsonb, null, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "300", "text": "mit 5 malgenommen, das Teilen durch 2 vergessen", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "24", "text": "60 durch 2,5 geteilt, statt mit 2,5 malzunehmen", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB2-3', 'K8-V186', 34, 'uebung', 'multiplizieren', 'zahl', $bbj${"text": "Ein Becken wird erst 2x/3 Minuten lang mit 300/x Litern pro Minute gefüllt, danach 4 Minuten mit 50 Litern pro Minute. Wie viele Liter sind dann darin?"}$bbj$::jsonb, null::jsonb, $bbj${"wert": 400, "einheit": "l"}$bbj$::jsonb, null, $bbj${"l": "multiplizieren", "t": "multiplizieren", "p": "uebung", "s": 3, "g": "transfer", "y": "zahl", "f": {"text": "Ein Becken wird mit zwei Pumpen gefüllt. Das Becken ist anfangs leer. Die erste Pumpe pumpt in jeder Minute gleich viel Wasser hinein; für 300 Liter braucht sie genau x Minuten. Sie läuft zwei Drittel dieser Zeit, also 2x/3 Minuten. Danach pumpt die zweite Pumpe 4 Minuten lang 50 Liter pro Minute hinein. Wie viele Liter sind dann im Becken?"}, "o": {"wert": 400, "einheit": "l"}, "h": "Rechne die beiden Abschnitte getrennt.", "w": "Die erste Pumpe schafft pro Minute 300/x Liter. In 2x/3 Minuten sind das (300/x) · (2x/3) = 600x/(3x) = 200 Liter. Die zweite Pumpe bringt 4 · 50 = 200 Liter. Das Becken war leer, also sind es zusammen 200 + 200 = 400. Antwort: Es sind 400 Liter im Becken.", "r": 90670, "form": null, "zaehlt": null}$bbj$::jsonb, 90670, $bbj${"text": "Ein Becken wird mit zwei Pumpen gefüllt. Das Becken ist anfangs leer. Die erste Pumpe pumpt in jeder Minute gleich viel Wasser hinein; für 300 Liter braucht sie genau x Minuten. Sie läuft zwei Drittel dieser Zeit, also 2x/3 Minuten. Danach pumpt die zweite Pumpe 4 Minuten lang 50 Liter pro Minute hinein. Wie viele Liter sind dann im Becken?"}$bbj$::jsonb, null::jsonb, null, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "200", "text": "nur einen der beiden Abschnitte gerechnet", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "800", "text": "mit 2x malgenommen, das Teilen durch 3 vergessen", "fehlbild": null, "regel": null}, {"nr": 3, "art": "zahl", "luecke": null, "wert": "500", "text": "die ganzen 300 Liter genommen statt zwei Drittel davon", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB2-4', 'S3-V066', 44, 'uebung', 'schriftlich', 'zahl', $bbj${"text": "Das Malgitter gehört zu einer schriftlichen Multiplikation. Die Zahlen am Rand fehlen, das Feld unten rechts ist verdeckt. Die linke Spalte gehört zum Zehnerwert des zweiten Faktors, die rechte Spalte zum Einerwert. Kim rechnet dieselbe Aufgabe schriftlich. Seine erste Zeile (die Multiplikation mit dem Zehnerwert) ergibt 1 380. Welche Zahl gehört in das Feld mit dem Fragezeichen?", "grafik": {"typ": "tabelle", "kopf": ["Feld", "linke Spalte", "rechte Spalte"], "zeilen": [["oben", "1 200", "320"], ["unten", "?", "verdeckt"]]}}$bbj$::jsonb, null::jsonb, $bbj${"wert": 180}$bbj$::jsonb, 11896, $bbj${"l": "schriftlich", "t": "verfahren", "p": "uebung", "s": 3, "g": "verknuepfen", "y": "zahl", "f": {"text": "Kim rechnet 46 · 38 schriftlich. Seine erste Zeile, das Teilprodukt 46 · 30, ergibt 1 380. Diese Zeile lässt sich in zwei kleinere Teilprodukte zerlegen. Eines davon ist 40 · 30 = 1 200. Wie groß ist das andere?"}, "o": {"wert": 180}, "h": "Zerlege 46 in Zehner und Einer. Welcher Teil von 46 fehlt neben der 40 noch?", "w": "46 = 40 + 6. Darum besteht die Zeile 46 · 30 aus den Teilprodukten 40 · 30 = 1 200 und 6 · 30 = 180. Probe: 1 200 + 180 = 1 380. Antwort: Das andere Teilprodukt ist 180.", "r": 90892, "form": "bruecke", "zaehlt": "ja"}$bbj$::jsonb, 90892, $bbj${"text": "Kim rechnet 46 · 38 schriftlich. Seine erste Zeile, das Teilprodukt 46 · 30, ergibt 1 380. Diese Zeile lässt sich in zwei kleinere Teilprodukte zerlegen. Eines davon ist 40 · 30 = 1 200. Wie groß ist das andere?"}$bbj$::jsonb, null::jsonb, null, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "1380", "text": "die ganze erste Zeile 46 · 30 genannt statt des zweiten, kleineren Teilprodukts", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "1200", "text": "das schon genannte Teilprodukt 40 · 30 noch einmal genannt", "fehlbild": null, "regel": null}, {"nr": 3, "art": "zahl", "luecke": null, "wert": "48", "text": "6 · 8 gerechnet: die Einerziffer 8 von 38 statt des Zehnerwerts 30 genommen", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB2-5', 'R5-V212', 49, 'uebung', 'um_punkt', 'zahl', $bbj${"text": "Ein Kreisdiagramm zeigt, welches Obst eine Klasse am liebsten mag. Die Tabelle nennt die Winkel von drei Sektoren. Der übrige Teil des Kreises heißt „Sonstiges“. Wie groß ist der Winkel des Sektors „Sonstiges“?", "grafik": {"typ": "tabelle", "kopf": ["Obst", "Winkel im Kreisdiagramm"], "zeilen": [["Äpfel", "120°"], ["Bananen", "90°"], ["Trauben", "45°"]]}}$bbj$::jsonb, null::jsonb, $bbj${"wert": 105, "einheit": "°"}$bbj$::jsonb, 12564, $bbj${"l": "um_punkt", "t": "um_punkt", "p": "uebung", "s": 2, "g": "darstellung", "y": "zahl", "f": {"text": "Eine Klasse hat abgestimmt, welches Obst sie am liebsten mag. Für jede Antwortkategorie gibt es ein Stück einer runden Torte: Äpfel, Bananen, Trauben und Sonstiges. Die Stücke stoßen in der Mitte zusammen und füllen die Torte lückenlos. Die Tabelle nennt die Winkel von drei Stücken an der Spitze in der Mitte. Wie groß ist der Winkel des Stücks „Sonstiges“?", "grafik": {"typ": "tabelle", "kopf": ["Obst", "Winkel in der Mitte"], "zeilen": [["Äpfel", "120°"], ["Bananen", "90°"], ["Trauben", "45°"]]}}, "o": {"wert": 105, "einheit": "°"}, "h": "Alle Stücke zusammen füllen den Vollwinkel, also 360°. Wie viel Grad sind schon vergeben?", "w": "Die drei genannten Stücke sind zusammen 120° + 90° + 45° = 255° groß. Der Rest bis 360° ist 360° − 255° = 105°.", "r": 90561, "form": "bruecke", "zaehlt": "ja"}$bbj$::jsonb, 90561, $bbj${"text": "Eine Klasse hat abgestimmt, welches Obst sie am liebsten mag. Für jede Antwortkategorie gibt es ein Stück einer runden Torte: Äpfel, Bananen, Trauben und Sonstiges. Die Stücke stoßen in der Mitte zusammen und füllen die Torte lückenlos. Die Tabelle nennt die Winkel von drei Stücken an der Spitze in der Mitte. Wie groß ist der Winkel des Stücks „Sonstiges“?", "grafik": {"typ": "tabelle", "kopf": ["Obst", "Winkel in der Mitte"], "zeilen": [["Äpfel", "120°"], ["Bananen", "90°"], ["Trauben", "45°"]]}}$bbj$::jsonb, null::jsonb, null, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "255", "text": "die Summe der drei Winkel genannt", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "150", "text": "das Stück der Trauben vergessen: 360° − 120° − 90°", "fehlbild": null, "regel": null}, {"nr": 3, "art": "zahl", "luecke": null, "wert": "195", "text": "das Stück der Bananen vergessen: 360° − 120° − 45°", "fehlbild": null, "regel": null}]$bbj$::jsonb)
  ) x(bb, k, e, pool, l, y, af, aa, ao, ar, nrow, nr, nf, na, regel, fb);
  create temp table bb2_z on commit drop as select x.* from (values
    ('BB2-1', $bbj${"id": 36862, "einheit_id": 34, "stufe": 2, "pool": "uebung", "antworttyp": "zahl"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": "Strecke = Geschwindigkeit · Zeit.", "loesungsweg": "Gegeben: (90/x) · 2x. Gesucht: Strecke. Ansatz: Multiplizieren, kürzen. Rechnung: 180x/x = 180. Antwort: Er fährt 180 km."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB2-2', $bbj${"id": 36867, "einheit_id": 34, "stufe": 3, "pool": "uebung", "antworttyp": "zahl"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": "Welche Angabe brauchst du nicht?", "loesungsweg": "Gegeben: (60/x) · (5x/2); das Papiergewicht spielt keine Rolle. Gesucht: Seitenzahl. Ansatz: Multiplizieren, kürzen. Rechnung: 300x/(2x) = 150. Antwort: Er druckt 150 Seiten."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB2-3', $bbj${"id": 36851, "einheit_id": 34, "stufe": 3, "pool": "uebung", "antworttyp": "zahl"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": "Rechne die beiden Abschnitte getrennt.", "loesungsweg": "Gegeben: (300/x) · (2x/3) + 50 · 4. Gesucht: Gesamtmenge. Ansatz: Beide Abschnitte berechnen, addieren. Rechnung: 200 + 200 = 400. Antwort: Es sind 400 Liter darin."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB2-4', $bbj${"id": 48605, "einheit_id": 44, "stufe": 3, "pool": "uebung", "antworttyp": "zahl", "teilfaehigkeit": "verfahren"}$bbj$::jsonb, 'S3-V013', $bbj${"tipp": "Welche Felder des Gitters gehören zu Kims erster Zeile? Was muss ihre Summe ergeben?", "loesungsweg": "Kims erste Zeile ist die Summe der Felder der linken Spalte: 1 200 + ? = 1 380. Also ist ? = 1 380 − 1 200 = 180. Die rechte Spalte (320 und 48) gehört zur zweiten Zeile, der Multiplikation mit dem Einerwert."}$bbj$::jsonb, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "1380", "text": "die ganze erste Zeile genannt statt des einen Feldes", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "2580", "text": "1 200 zu 1 380 dazugezählt statt abgezogen", "fehlbild": null, "regel": null}, {"nr": 3, "art": "zahl", "luecke": null, "wert": "1060", "text": "ein Feld der rechten Spalte (320) statt des Feldes 1 200 abgezogen", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB2-5', $bbj${"id": 49509, "einheit_id": 49, "stufe": 2, "pool": "uebung", "antworttyp": "zahl"}$bbj$::jsonb, 'R5-V123', $bbj${"tipp": "Alle Sektoren zusammen füllen den Vollwinkel. Wie viel Grad sind schon vergeben?", "loesungsweg": "Die drei genannten Sektoren sind zusammen 120° + 90° + 45° = 255° groß. Der Rest bis 360° ist 360° − 255° = 105°."}$bbj$::jsonb, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "255", "text": "die Summe der drei Winkel genannt", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "150", "text": "den Sektor der Trauben vergessen: 360° − 120° − 90°", "fehlbild": null, "regel": null}, {"nr": 3, "art": "zahl", "luecke": null, "wert": "195", "text": "den Sektor der Bananen vergessen: 360° − 120° − 45°", "fehlbild": null, "regel": null}]$bbj$::jsonb)
  ) x(bb, live, vorgaenger, soll_alt, fb_alt);
  if (select count(*) from bb2_z) <> (select count(*) from bb2_p) or exists (select 1 from bb2_p p where not exists (select 1 from bb2_z w where w.bb = p.bb)) then
    raise exception 'BB2 ABBRUCH: Zusatzdaten (Kennnummer/erwarteter Stand) passen nicht zu den Paaren'; end if;
  -- 1. Erkennen und Zustand je Paar
  for z in select * from bb2_p order by bb collate "C" loop
    -- Kennnummer-Probe (Urteil 1250): Zeile mit der live gelesenen Kennnummer, erwarteter Stand, alter Platz eindeutig
    select w.* into zw from bb2_z w where w.bb = z.bb;
    select * into ka from schule.aufgabe where id = (zw.live->>'id')::bigint;
    if ka.id is null then fehler := fehler || format('%s: Kennnummer %s (%s) nicht vorhanden', z.bb, zw.live->>'id', zw.vorgaenger); continue; end if;
    d := concat_ws(', ', case when ka.einheit_id is distinct from z.e then 'Einheit' end, case when ka.pool is distinct from z.pool then 'Vorrat' end,
      case when ka.variante_gruppe is distinct from z.l then 'Lernkarte' end, case when ka.antworttyp is distinct from z.y then 'Antworttyp' end,
      case when ka.frage is distinct from z.af then 'Frage' end, case when ka.antworten is distinct from z.aa then 'Antworten' end,
      case when ka.loesung is distinct from z.ao then 'Lösung' end, case when ka.tipp is distinct from zw.soll_alt->>'tipp' then 'Tipp' end,
      case when ka.loesungsweg is distinct from zw.soll_alt->>'loesungsweg' then 'Lösungsweg' end,
      case when z.ar is not null and ka.reihenfolge is distinct from z.ar then 'Platz' end,
      case when (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = ka.id) <> jsonb_array_length(zw.fb_alt)
             or exists (select 1 from jsonb_array_elements(zw.fb_alt) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = ka.id
               and x.nr = (y->>'nr')::smallint and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel)
               is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel'))) then 'alte Fehlbilder' end);
    if d <> '' then fehler := fehler || format('%s: Kennnummer %s (%s) hat nicht den erwarteten Stand, abweichend: %s', z.bb, ka.id, zw.vorgaenger, d); continue; end if;
    if exists (select 1 from schule.aufgabe x where x.einheit_id = ka.einheit_id and x.reihenfolge = ka.reihenfolge and x.id <> ka.id) then
      fehler := fehler || format('%s: alter Platz %s in Einheit %s ist außer von %s noch von einer anderen Aufgabe belegt', z.bb, ka.reihenfolge, ka.einheit_id, ka.id); continue; end if;
    select count(*), min(x.id) into n_alt, cnt from schule.aufgabe x
     where x.einheit_id = z.e and x.pool is not distinct from z.pool and x.variante_gruppe is not distinct from z.l and x.antworttyp is not distinct from z.y
       and x.frage is not distinct from z.af and x.antworten is not distinct from z.aa and x.loesung is not distinct from z.ao and (z.ar is null or x.reihenfolge is not distinct from z.ar);
    update bb2_p set alt_id = cnt where bb = z.bb;
    select count(*), min(x.id) into n_neu, cnt from schule.aufgabe x where x.einheit_id = z.e and x.frage is not distinct from z.nf and x.antworten is not distinct from z.na;
    update bb2_p set neu_id = cnt where bb = z.bb;
    if n_alt > 1 or n_neu > 1 then fehler := fehler || format('%s: %s alte / %s neue Aufgaben gefunden (erwartet höchstens je eine)', z.bb, n_alt, n_neu); continue; end if;
    select * into alt from schule.aufgabe where id = (select alt_id from bb2_p where bb = z.bb);
    select * into neu from schule.aufgabe where id = (select neu_id from bb2_p where bb = z.bb);
    if n_alt = 1 and exists (select 1 from bb2_z w, jsonb_each_text(w.live) g where w.bb = z.bb and (to_jsonb(alt)->>g.key) is distinct from g.value) then
      fehler := fehler || format('%s: alte Aufgabe %s über den Inhalt erkannt, weicht aber von der Gegenprobe ab (erwartet %s, gefunden %s)', z.bb, alt.id,
        (select w.live::text from bb2_z w where w.bb = z.bb), (select jsonb_object_agg(g.key, to_jsonb(alt)->g.key)::text from bb2_z w, jsonb_each(w.live) g where w.bb = z.bb)); continue; end if;
    -- gemeinsame Voraussetzung für „neu“ UND „fertig“: die Einheit ist freigegeben (ein Paar ohne Fund wird unten ohnehin gemeldet)
    if (n_alt + n_neu) > 0 and (select status from schule.einheit where id = z.e) is distinct from 'freigegeben' then
      fehler := fehler || format('%s: Einheit %s ist nicht freigegeben', z.bb, z.e); continue; end if;
    if n_alt = 1 and n_neu = 0 then
      if not alt.freigegeben then fehler := fehler || format('%s: alte Aufgabe %s ist schon gesperrt, die neue fehlt', z.bb, alt.id); continue; end if;
      if exists (select 1 from schule.aufgabe x where x.einheit_id = z.e and x.reihenfolge = z.nr) then fehler := fehler || format('%s: Platz %s in Einheit %s schon belegt', z.bb, z.nr, z.e); continue; end if;
      update bb2_p set zustand = 'neu' where bb = z.bb;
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
      update bb2_p set zustand = 'fertig' where bb = z.bb;
    elsif n_alt = 0 and n_neu = 1 then
      fehler := fehler || format('%s: neue Aufgabe %s steht da, die alte wird nicht erkannt (verändert?)', z.bb, neu.id);
    else
      fehler := fehler || format('%s: weder alte noch neue Aufgabe gefunden (Einheit %s, Vorrat %s, Lernkarte %s)', z.bb, z.e, z.pool, z.l);
    end if;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB2 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 1b. Einheitszeilen der zu ändernden Paare sperren (FOR NO KEY UPDATE: Fremdschlüssel-Einfügungen der Kinder werden nicht blockiert); erst DANACH die Verweisprüfung
  perform 1 from schule.einheit where id in (select e from bb2_p where zustand = 'neu') order by id for no key update;
  -- 2. Verweisprüfung 1 -> Paar zurückstellen
  for z in select * from bb2_p where zustand = 'neu' order by bb collate "C" loop
    gef := '{}';
    if exists (select 1 from schule.misch_ausgabe m where m.aufgabe_id = z.alt_id and m.eingeloest_am is null and m.verfallen_am is null and m.ausgegeben_am > now() - interval '24 hours') then gef := gef || 'offene Mischkarte'::text; end if;
    if exists (select 1 from schule.testsitzung s where z.alt_id = any(s.aufgaben) and s.status <> 'abgeschlossen' and s.abgeschlossen_am is null) then gef := gef || 'laufende Testsitzung'::text; end if;
    if exists (select 1 from schule.versuch v where v.aufgabe_id = z.alt_id and v.anlauf = 1 and not v.richtig and v.testsitzung_id is null and v.am > now() - interval '2 hours'
         and not exists (select 1 from schule.versuch w where w.lernender_id = v.lernender_id and w.aufgabe_id = v.aufgabe_id and w.am > v.am)) then gef := gef || 'falscher 1. Anlauf ohne zweiten Versuch'::text; end if;
    if array_length(gef, 1) > 0 then
      update bb2_p set zustand = 'zurueckgestellt', grund_zurueck = array_to_string(gef, ', ') where bb = z.bb;
      zurueck := zurueck || (z.bb || ' (Aufgabe ' || z.alt_id || '): ' || array_to_string(gef, ', '));
    end if;
  end loop;
  select count(*) into n_neu_ges from bb2_p where zustand = 'neu';
  select count(*) into n_fertig from bb2_p where zustand = 'fertig';
  -- 3. Vorher-Stand (nur für Paare, die geändert werden)
  create temp table bb2_k on commit drop as select distinct e, l, pool from bb2_p where zustand = 'neu';
  create temp table bb2_v on commit drop as select kx.e, kx.l, kx.pool, null::text karte_vor, null::text karte_nach,
    (select count(*) from schule.aufgabe x where x.einheit_id = kx.e and x.pool = kx.pool and x.variante_gruppe = kx.l and x.freigegeben) frei_vor, null::bigint frei_nach from bb2_k kx;
  for kk in select * from bb2_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    update bb2_v set karte_vor = wert where e = kk.e and l = kk.l and pool = kk.pool;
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
  if array_length(fehler, 1) > 0 then raise exception 'BB2 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  create temp table bb2_e on commit drop as select x.id from (select distinct e id from bb2_p where zustand = 'neu') x;
  create temp table bb2_a on commit drop as select x.id, to_jsonb(x) - 'freigegeben' vor, null::jsonb nach from schule.aufgabe x where x.id in (select alt_id from bb2_p where zustand = 'neu');
  -- Fingerabdruck der unberührten Zeilen (vorher)
  fp_vor := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bb2_p where zustand = 'neu')),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select id from bb2_e)),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x)];
  -- 4. Neue Aufgaben einfügen, Regel und Fehlbilder schreiben
  for z in select * from bb2_p where zustand = 'neu' order by bb collate "C" loop
    select * into alt from schule.aufgabe where id = z.alt_id;
    n_neu := schule.aufgaben_einfuegen(z.e, jsonb_build_array(z.nrow));
    if n_neu <> 1 then fehler := fehler || format('%s: %s statt 1 Aufgabe eingefügt', z.bb, n_neu); continue; end if;
    select * into neu from schule.aufgabe x where x.einheit_id = z.e and x.frage is not distinct from z.nf and x.antworten is not distinct from z.na;
    update bb2_p set neu_id = neu.id where bb = z.bb;
    if neu.id is null or (neu.einheit_id, neu.freigegeben, neu.pool, neu.variante_gruppe, neu.antworttyp, neu.loesung, neu.reihenfolge, neu.frage, neu.antworten, neu.stufe, neu.typ, neu.form, neu.zaehlt,
          neu.teilfaehigkeit, neu.tipp, neu.loesungsweg, neu.expedition_id, neu.teil)
         is distinct from (z.e, true, z.pool, z.l, z.y, z.nrow->'o', z.nr, z.nf, z.na, (z.nrow->>'s')::smallint, z.nrow->>'g', z.nrow->>'form', z.nrow->>'zaehlt',
          z.nrow->>'t', z.nrow->>'h', z.nrow->>'w', null::bigint, null::text) then
      fehler := fehler || format('%s: eingefügte Aufgabe %s hat nicht die Werte des Pakets', z.bb, neu.id); continue; end if;
    -- Alt/Neu-Gleichheit: zählt NULL und 'ja' gelten als gleich (fachlich: schule.aufgabe_zaehlt = „zaehlt is distinct from 'nein'“, FT-S Regel 5); alles andere exakt
    if (alt.thema_id, alt.art, alt.stufe, alt.variante_gruppe, alt.antworttyp, alt.pool, alt.punkte_max, coalesce(alt.zaehlt, 'ja'), alt.expedition_id, alt.teil)
       is distinct from (neu.thema_id, neu.art, neu.stufe, neu.variante_gruppe, neu.antworttyp, neu.pool, neu.punkte_max, coalesce(neu.zaehlt, 'ja'), neu.expedition_id, neu.teil) then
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
  if array_length(fehler, 1) > 0 then raise exception 'BB2 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 4b. Antwortprobe über die Bewertungsfunktion (neue UND schon vorhandene neue): Soll-Antwort richtig, jede Fehlantwort gültig und falsch und als genau dieses Fehlbild erkannt
  for z in select * from bb2_p where zustand in ('neu', 'fertig') order by bb collate "C" loop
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
  if array_length(fehler, 1) > 0 then raise exception 'BB2 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 5. Alte Aufgaben sperren (je Einheit: Verweisprüfung 2, dann kurz 'geprueft', freigegeben = false, zurück 'freigegeben'; Einheitszeile danach unverändert)
  for tr in select id from bb2_e order by id loop
    perform 1 from schule.einheit where id = tr.id for no key update;
    for z2 in select * from bb2_p where zustand = 'neu' and e = tr.id order by bb collate "C" loop
    gef := '{}';
    if exists (select 1 from schule.misch_ausgabe m where m.aufgabe_id = z2.alt_id and m.eingeloest_am is null and m.verfallen_am is null and m.ausgegeben_am > now() - interval '24 hours') then gef := gef || 'offene Mischkarte'::text; end if;
    if exists (select 1 from schule.testsitzung s where z2.alt_id = any(s.aufgaben) and s.status <> 'abgeschlossen' and s.abgeschlossen_am is null) then gef := gef || 'laufende Testsitzung'::text; end if;
    if exists (select 1 from schule.versuch v where v.aufgabe_id = z2.alt_id and v.anlauf = 1 and not v.richtig and v.testsitzung_id is null and v.am > now() - interval '2 hours'
         and not exists (select 1 from schule.versuch w where w.lernender_id = v.lernender_id and w.aufgabe_id = v.aufgabe_id and w.am > v.am)) then gef := gef || 'falscher 1. Anlauf ohne zweiten Versuch'::text; end if;
      if array_length(gef, 1) > 0 then
        raise exception 'BB2 ABBRUCH, alles zurückgerollt: % hat nach der ersten Prüfung einen offenen Verweis bekommen (Aufgabe %: %) – Lernpause einhalten und nochmals ausführen', z2.bb, z2.alt_id, array_to_string(gef, ', ');
      end if;
    end loop;
    select to_jsonb(x) into v_vor from schule.einheit x where x.id = tr.id;
    if v_vor->>'status' <> 'freigegeben' then fehler := fehler || format('Einheit %s ist nicht freigegeben', tr.id); continue; end if;
    update schule.einheit set status = 'geprueft' where id = tr.id;
    update schule.aufgabe set freigegeben = false where id in (select alt_id from bb2_p where zustand = 'neu' and e = tr.id) and freigegeben;
    get diagnostics cnt = row_count;
    n_gesperrt := n_gesperrt + cnt;
    if cnt <> (select count(*) from bb2_p where zustand = 'neu' and e = tr.id) then fehler := fehler || format('Einheit %s: %s statt %s Aufgaben gesperrt', tr.id, cnt, (select count(*) from bb2_p where zustand = 'neu' and e = tr.id)); end if;
    update schule.einheit set status = 'freigegeben' where id = tr.id;
    select to_jsonb(x) into v_nach from schule.einheit x where x.id = tr.id;
    if v_nach is distinct from v_vor then fehler := fehler || format('Einheit %s hat sich durch den Statuswechsel verändert (Nebenwirkung): vorher %s, nachher %s', tr.id, left(v_vor::text, 300), left(v_nach::text, 300)); end if;
  end loop;
  update bb2_a set nach = (select to_jsonb(x) - 'freigegeben' from schule.aufgabe x where x.id = bb2_a.id);
  if exists (select 1 from bb2_a x where x.nach is distinct from x.vor) or exists (select 1 from schule.aufgabe x where x.id in (select id from bb2_a) and x.freigegeben) then
    fehler := fehler || 'eine alte Aufgabe ist nicht gesperrt oder hat sich in einer anderen Spalte als freigegeben verändert'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB2 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 6. Nachher: Lernkarten-Regeln, Zählungen, Trigger, Fingerabdruck, Schreib-Prüfung über das ganze Schema
  for kk in select * from bb2_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    select count(*) into cnt from schule.aufgabe x where x.einheit_id = kk.e and x.pool = kk.pool and x.variante_gruppe = kk.l and x.freigegeben;
    update bb2_v set karte_nach = wert, frei_nach = cnt where e = kk.e and l = kk.l and pool = kk.pool;
  end loop;
  if exists (select 1 from bb2_v where karte_vor is distinct from karte_nach or frei_vor <> frei_nach) then
    fehler := fehler || ('Lernkarten-Regeln ändern sich: ' || (select string_agg(format('Einheit %s/%s/%s: %s -> %s (freigegeben %s -> %s)', e, l, pool, karte_vor, karte_nach, frei_vor, frei_nach), ' | ')
                                                                from bb2_v where karte_vor is distinct from karte_nach or frei_vor <> frei_nach)); end if;
  select coalesce(string_agg(cl.relname || ':' || g.tgname || ':' || md5(pg_get_triggerdef(g.oid)) || ':' || md5(p.prosrc), ',' order by cl.relname, g.tgname), '') into trg_nach
    from pg_trigger g join pg_class cl on cl.oid = g.tgrelid join pg_proc p on p.oid = g.tgfoid
   where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild');
  if trg_vor <> trg_nach then fehler := fehler || 'der Trigger-Satz hat sich während des Pakets verändert'::text; end if;
  fp_nach := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bb2_p where zustand = 'neu')
                      and x.id not in (select neu_id from bb2_p where zustand = 'neu')),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select id from bb2_e)),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x where x.aufgabe_id not in (select neu_id from bb2_p where zustand = 'neu')),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x where x.aufgabe_id not in (select neu_id from bb2_p where zustand = 'neu'))];
  if fp_vor is distinct from fp_nach then fehler := fehler || 'Fingerabdruck der unberührten Zeilen (aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild) hat sich geändert (fremde Änderung oder Nebenwirkung)'::text; end if;
  erw := jsonb_build_object('aufgabe', n_neu_ges * 2, 'aufgabe_regel', n_regel_neu, 'aufgabe_fehlbild', n_fb_neu, 'einheit', (select count(*) from bb2_e));
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using xid_;
    if cnt > 0 or erw ? tab then audit := audit || jsonb_build_object(tab, cnt); end if;
    if cnt <> coalesce((erw->>tab)::int, 0) then fehler := fehler || format('Tabelle schule.%s: %s von diesem Paket geschriebene Zeilen, erwartet %s (Nebenwirkung?)', tab, cnt, coalesce((erw->>tab)::int, 0)); end if;
  end loop;
  if n_neu_ges > 0 and (select count(*) from schule.aufgabe x join bb2_p p on p.neu_id = x.id where p.zustand = 'neu' and x.freigegeben) <> n_neu_ges then fehler := fehler || 'Zahl der neuen gültigen Aufgaben stimmt nicht'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB2 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  select coalesce(sum(case when regel is not null then 1 else 0 end), 0), coalesce(sum(jsonb_array_length(fb)), 0) into n_soll_regel, n_soll_fb from bb2_p where zustand = 'neu';
  if n_gesperrt <> n_neu_ges then fehler := fehler || format('Zählprüfung: %s neu eingefügt, aber %s alte gesperrt', n_neu_ges, n_gesperrt); end if;
  if n_regel_neu <> n_soll_regel or n_fb_neu <> n_soll_fb then fehler := fehler || format('Zählprüfung: Regeln %s (Soll %s), Fehlbilder %s (Soll %s)', n_regel_neu, n_soll_regel, n_fb_neu, n_soll_fb); end if;
  if n_neu_ges + n_fertig + coalesce(array_length(zurueck, 1), 0) <> (select count(*) from bb2_p)
     or exists (select 1 from bb2_p where zustand is distinct from 'neu' and zustand is distinct from 'fertig' and zustand is distinct from 'zurueckgestellt') then
    fehler := fehler || 'Zählprüfung: Zustände der Paare ergeben nicht die Gesamtzahl'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB2 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  v_bericht := jsonb_build_object('paare', (select count(*) from bb2_p), 'neu_eingefuegt', n_neu_ges, 'alte_gesperrt', n_gesperrt, 'schon_berichtigt', n_fertig, 'zurueckgestellt', to_jsonb(zurueck),
    'regeln_neu', n_regel_neu, 'fehlbilder_neu', n_fb_neu, 'einheiten_geaendert', (select count(*) from bb2_e), 'sollantworten_richtig', n_soll_ok, 'fehlantworten_gueltig_und_falsch', n_fb_ok,
    'trigger', trg_nach, 'schreibzeilen_je_tabelle', audit, 'lernkarten_regeln_gleich', true, 'fingerabdruck_unberuehrter_zeilen_gleich', true, 'nf_s_vorhanden', true,
    'grenzen', 'xmin sieht keine Löschungen, Sequenzänderungen, externe Effekte, fremde Schemas, nicht zuverlässig Untertransaktionen; Trigger-Textsuche sieht delegierte/dynamische Schreibvorgänge nicht; kein Fingerabdruck für versuch/karte_stand (laufende Kinder-Aktivität); Mischkarte nach Verweisprüfung 2 nur durch Lernpause ausgeschlossen',
    'fehler', 0);
  raise exception 'PROBELAUF bestanden, ALLES zurückgerollt (nichts eingespielt): %', v_bericht::text;
end $bb2$;
select count(*) filter (where freigegeben) as neu_gueltig, count(*) as neu_gesamt from schule.aufgabe where (einheit_id, reihenfolge) in ((34, 90668), (34, 90669), (34, 90670), (44, 90892), (49, 90561));
