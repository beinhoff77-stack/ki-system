#!/usr/bin/env python3
"""H3-Luecken Tranche 3/4: schreibt das Gesamtmanifest inhalte/plan/h3-luecken-t3-manifest.md aus den Bindungswerten der Pakete (tools/h3_luecken_t3.py), den Paketdateien (md5/Bytes),
dem Soll des Abgleichs (abgleich_t3.py), der Nachrechen-Datei (nw2_t3.py) und den Zahlen des Wege-Tests (t3_wege_zahlen.json). Feste Textteile (Befunde, Reihenfolge, Offenes) stehen hier im Skript.
Aufruf: python3 -I tools/h3_nachweis/manifest_t3.py [--pruefen]"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t3 as G  # noqa: E402
import abgleich_t3 as A  # noqa: E402

ZIEL = W / 'inhalte/plan/h3-luecken-t3-manifest.md'
PAKET_COMMIT = 'c9906d34d35a94c525bc6bb83e574587d271b171'
GRUPPEN_307 = 'Pflicht für rs_I, rs_II_III, myp_extended, myp_standard; Kür für gym_by'


def md5b(p):
    b = p.read_bytes(); return len(b), hashlib.md5(b).hexdigest()


def bauen():
    Zw = json.loads((W / 'tools/h3_nachweis/t3_wege_zahlen.json').read_text(encoding='utf-8'))['zahlen']
    soll = A.soll()
    nr = json.loads((W / 'inhalte/plan/h3-luecken-t3-nachrechnen.json').read_text(encoding='utf-8'))
    o = []; w = o.append
    w('# Tranche 3 und 4 – Gesamtmanifest (neun Etappen in sechs freigegebenen Einheiten)')
    w('')
    w('Stand 17.12.2026 abends. Erzeugt von `tools/h3_nachweis/manifest_t3.py`. Ergänzt `h3-luecken-t3.md` (Bauplan). **Nichts davon ist eingespielt.** Echte Datenbank: nur SELECT.')
    w(f'Die 36 Paketdateien sind unverändert seit Commit `{PAKET_COMMIT}` (md5 unten = md5 im Bauplan = md5 des Abrufs von raw.githubusercontent.com).')
    w('')
    w('## 1 Inhalt je Einheit und Lernziel')
    w('| Einheit | Etappe | Platz | Pflicht/Kür | Stadt (GeoNames) | Übung S1/S2/S3 | Test | Korrektur | Sicherung | Bonus | Summe | Fehlbilder | nicht schwer (Plätze) | Regel (weitere) |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    kann = []; summe = Counter()
    for k in G.FERTIG:
        G.use(k); P = G.P; neu = [x['lernziel'] for x in P['inhalt_neu']['etappen']]; b1 = P['inhalt_neu']['bewertung']
        for e in P['etappen']:
            lz = e['lz']; rows = [r for r in P['rows'] if r['l'] == lz]; c = Counter(r['p'] for r in rows); s = Counter(r['s'] for r in rows if r['p'] == 'uebung')
            pk = GRUPPEN_307 if k == '307' else 'Pflicht' if lz in (b1.get('lernziele_pflicht') or []) else 'Kür (lernziele_vertiefung)'
            fb = sum(1 for f in P['fb'] if f[0] == lz); ns = ', '.join(str(x['r']) for x in P['ns'] if x['l'] == lz) or '–'
            st = e['stadt']
            w(f"| {k} {P['schl']} | {lz} | {neu.index(lz) + 1} von {len(neu)} | {pk} | {st['name']} ({st['geonames_id']}, {st['breite']} / {st['laenge']}) | {s[1]}/{s[2]}/{s[3]} | {c['test']} | {c['korrektur']} | {c['sicherung']} | {c['bonus']} | {len(rows)} | {fb} | {ns} | {e['regel']}{' (' + ', '.join(e['weitere']) + ')' if e['weitere'] else ''} |")
            kann.append(f"- {k}/{lz}: {e['kann']}")
            summe['aufgaben'] += len(rows); summe['fb'] += fb; summe['ns'] += sum(1 for x in P['ns'] if x['l'] == lz); summe['uebung'] += c['uebung']
            for p in ('test', 'korrektur', 'sicherung', 'bonus'): summe[p] += c[p]
    w('')
    w(f"Summe: {summe['aufgaben']} Aufgaben ({summe['uebung']} Übung, {summe['test']} Test, {summe['korrektur']} Korrektur, {summe['sicherung']} Sicherung, {summe['bonus']} Bonus), {summe['aufgaben']} Regelzeilen (eine je Aufgabe), "
      f"{summe['fb']} Fehlbilder, {summe['ns']} Kennzeichnungen „nicht schwer“. Bei „Übung“ zählt die Tabelle nur den Pool uebung.")
    w('')
    w('Kann-Sätze (Tabelle etappe_text, je Thema und Etappe):')
    o.extend(kann)
    w('')
    w('## 2 Paketdateien (je Einheit sechs, unter `tools/tests/aus/`)')
    w('| Datei | Bytes (= octet_length) | md5 |')
    w('|---|---|---|')
    for k in G.FERTIG:
        for p in ('u', 's'):
            for m in ('probe', 'einspielen', 'ruecknahme'):
                f = G.AUS / f'h3_luecken_t3_e{k}_{p}_{m}.sql'; n, h = md5b(f); w(f'| {f.name} | {n} | {h} |')
    for name in ('h3_luecken_t3_sicherung_abfragen.sql', 'h3_luecken_t3_abgleich_abfragen.sql'):
        n, h = md5b(G.AUS / name); w(f'| {name} (nur SELECT) | {n} | {h} |')
    w('')
    w('## 3 Ausgangs- und Zielhashes')
    w('| Einheit | Inhalt md5 vorher (= Datenbank 17.12.) | Inhalt md5 nach Paket S | Etappen-Städte des Landes md5 vorher | nachher | neue Aufgaben: Anzahl, Satz-md5 unsichtbar | Satz-md5 sichtbar |')
    w('|---|---|---|---|---|---|---|')
    for k in G.FERTIG:
        G.use(k); P = G.P
        w(f"| {k} | {P['m_alt']} | {P['m_neu']} | {P['st_alt']} | {P['st_neu']} | {P['hz'][1][0]}, {P['hz'][1][1]} | {P['hz'][2][1]} |")
    w('')
    w(f"Gemeinsam gebunden: Auslöser-md5 `{G.TRG_MD5}` (acht Tabellen); Einheiten im Zustand freigegeben, Version 1. Funktionen der Wertungssperre vom 17.12. (im Nachbau md5-gleich): "
      '`uebung_pruefen_intern` 2ae0d814a2afc3cb700610bc55b11745, `wdh_aufgabe_waehlen` 2c3d5198dfbd724c06d0349a22a01689.')
    w('Die Satz-md5 sind die der Pakete (md5 über die sortierten md5 der kanonischen Aufgabenzeilen ohne id).')
    w('')
    w('## 4 Flugtest und Pflicht vorher/nachher')
    w('Fakten aus dem Wege-Test (Nachbau mit echten Funktionstexten, erfundene Kinder) und aus SELECT an der Datenbank (Zahl der Flugtest-Fragen heute).')
    w('| Einheit | Etappen | Pflichtziele (gym_by) | Kür-Liste | Flugtest-Fragen (Erstflug) | davon neu | neue Pflicht-Etappen (gym_by) | neue Kür-Etappen (gym_by) | Nachtragstest für Kind mit bestandenem Flugtest (gym_by) |')
    w('|---|---|---|---|---|---|---|---|---|')
    for k in G.FERTIG:
        z = Zw[k]; s = soll[k]
        nt = f"ja, {z['nachtrag_fragen[gym_by]']} Frage(n), erst nach Landung der neuen Pflicht-Etappen" if z['nachtrag_fragen[gym_by]'] else 'nein („Der Blocktest ist schon abgeschlossen“)'
        w(f"| {k} | {z['etappen'].replace('->', '→')} | {z['pflichtziele[gym_by]'].replace('->', '→')} | {s['vor']['kuer']} → {s['s']['kuer']} | {s['vor']['flugtest_fragen']} → {s['s']['flugtest_fragen']} | {z['flugtest_neue_fragen[gym_by]']} | "
          f"{', '.join(z['neue_pflicht[gym_by]']) or '–'} | {', '.join(z['neue_kuer[gym_by]']) or '–'} | {nt} |")
    z = Zw['307']
    w('')
    w(f"Einheit 307 für rs_I (ebenso rs_II_III, myp_*): Pflichtziele {z['pflichtziele[rs_I]'].replace('->', '→')}, Nachtragstest ja ({z['nachtrag_fragen[rs_I]']} Frage). Beide echten Kinder sind gym_by: für sie ist die neue Etappe in 307 Kür.")
    w('')
    w('## 5 Wirkung von Paket S (Befunde, im Nachbau gemessen)')
    w('1. **Flugtest (Erstflug):** je neuer Etappe eine Frage mehr, auch bei Kür-Etappen (der Flugtest nimmt alle freigegebenen Test-Aufgaben der Einheit). Zahlen in Abschnitt 4.')
    w('2. **Flugtest wartet auf alle Etappen, auch Kür:** Ein Kind, das alle alten Etappen gelandet, den Flugtest aber noch nicht gemacht hat, bekommt nach Paket S „etappen_offen“ mit ALLEN neuen Etappen (Pflicht und Kür) und muss sie erst landen. '
      'Grund: Regel FT-A in `test_bereit` („Flugtest erst, wenn ALLE Etappen der Einheit geschafft sind“). Gemessen in allen sechs Einheiten.')
    w('3. **Kind mit bestandenem Flugtest, neue PFLICHT-Etappe (25, 60, 17; 307 nur rs/myp):** Flug springt von „erledigt“ auf „läuft“, der Ort ist nicht mehr abgeschlossen, Testart „nachtrag“. Nach Landung der neuen Pflicht-Etappen genau ein Nachtragstest '
      'mit einer Frage je neuer Pflicht-Etappe; nach Bestehen ist alles wieder „erledigt“/abgeschlossen. Sterne für Flug/Ort werden dabei nicht erneut geprüft (nicht gemessen).')
    w('4. **Kind mit bestandenem Flugtest, nur neue KÜR-Etappen (85, 33; 307 für gym_by):** Flug bleibt „erledigt“, Ort-Stand unverändert, kein Nachtragstest. Die Kür-Etappe erscheint offen in der Etappenliste.')
    w('5. **Kür-Frage im Flugtest falsch, sonst alles richtig:** Einheit trotzdem abgeschlossen (85: 8 von 10, 33: 11 von 12), Zielstand der Kür-Etappe „fehler“ (pflicht false), Flug „erledigt“. '
      'Einheit 307 für gym_by hat keine Pflicht-Etappe: dort ist „einheit_abgeschlossen“ schon heute false (vor und nach dem Paket gleich).')
    w('6. **Zielstände:** Das Lesen der Einheit legt je Kind und neuer Etappe eine Zeile „offen“ an (Pflicht wie die Liste der Gruppe); alte Zielstände, Karten, Versuche, Sterne bleiben unverändert (Fingerabdruck aller Kinderzeilen gleich).')
    w('7. **Wiederholung, Mischkarten, Nachprüfung:** für die alten Etappen unverändert. Neue Aufgaben kommen erst in Wiederholung und Mischkarten, wenn die Karte der neuen Etappe sitzt (dann ja: gemessen). '
      'Vorher enthält die Mischkarten-Wahl keine neue Aufgabe.')
    w('8. **Expeditionen:** Keine der 37 Expeditionen nennt eine der neun neuen Etappen (SELECT 17.12.; in den sechs Themen nennen 7 Expeditionen nur verschiebung, zwei_punkte, aufstellen, graph_ablesen, schnittpunkte). '
      'Im Nachbau mit genau diesen Voraussetzungen: Angebote, Zustände, Staffel und Katalog vor und nach Paket S gleich.')
    w('9. **Route/Reisekarte:** neue Stadt je Etappe am vorgesehenen Platz; der Ort eines Kindes mit bestandenem Flugtest wird bei neuer Pflicht-Etappe wieder „nicht abgeschlossen“ (Punkt 3).')
    w('')
    w('### Die drei Konten in der echten Datenbank (SELECT 17.12.2026, nur Anzahlen)')
    w('| Konto | Einheit im Plan (Route-Zeile des Ortes) | Zielstände / Karten / Tests / Versuche in den sechs Einheiten |')
    w('|---|---|---|')
    w('| Kind 1 (gym_by, Klasse 5) | Ort der Einheit 85 als Zusatz (offen); die anderen fünf nicht | keine (0 / 0 / 0 / 0) |')
    w('| Kind 2 (gym_by, Klasse 8) | Ort der Einheit 17 (normal, offen), Ort der Einheit 307 (normal, offen; Thema als Zusatz eingeplant), Ort der Einheit 85 als Zusatz (offen); 25, 60, 33 nicht | keine (0 / 0 / 0 / 0) |')
    w('| Testkonto | keine der sechs | keine (0 / 0 / 0 / 0) |')
    w('')
    w('Folge (Annahme, solange das so bleibt): Kein Konto hat in den sechs Einheiten einen bestandenen Flugtest oder eine Landung, also entsteht durch Paket S heute kein Nachtragstest und kein Rückfall eines Fluges. '
      'Die Route-Zeile gilt je Ort (Block); ob das Thema innerhalb des Ortes ausgelassen ist, wurde mitgelesen (bei keinem ausgelassen). Vor Paket S erneut prüfen: Abgleich-Abfrage, Spalten versuche_neu, staende_neu, laufende_tests.')
    w('')
    w('## 6 Unsichtbar-Nachweis nach Paket U')
    w('Am Nachbau (je Einheit vier bis acht erfundene Kinder: Flugtest bestanden / alles gelandet / mittendrin mit Fehlern / neu):')
    w('- Alle Lese-Auskünfte sind nach Paket U WORTGLEICH zum Stand davor (je Einheit 397 bis 651 Aufrufe, zusammen 3 065): `einheit_lesen_intern` (Etappenliste, Übungsauswahl, Bonus, Erklärkarten, Kann-Sätze), `etappen_stand`, `etappen_alle`, `etappe_jetzt`, `stufe_etappen`, '
      '`pflicht_lernziele`, `test_bereit`, `nachtest_stand`, `nachtest_auswahl`, `thema_stand`, `thema_stufe`, `ort_stand`, `flug_karte`, `cockpit_lesen`, `cockpit_bearbeitungen`, `cockpit_np_karten`, `cockpit_besprechung_lesen`, `cockpit_s3_flug`, `cockpit_s3_etappe`, '
      '`cockpit_neue_aufgabe`, `cockpit_nachpruefung`, `ueb_s1_etappen`, `ueb_s2_etappen`, `ueb_s2_karte`, `ueb_s3_pruefung`, `reise_karte`, `reiseoptionen`, `lehrplan_thema`, `lehrplan_matrix`, Expeditionen, `nachbessern`, `wdh_aufgabe_da`, `karte_ziel`.')
    w('- In keiner Antwort steht die Kennung einer neuen Aufgabe (Suche über alle Zahlen; neue Aufgaben haben im Test Kennungen ab 5 000 001). Das gilt auch für die Wege mit Zufallswahl und die schreibenden Wege: '
      '`mischkarten_waehlen`, `mischkarten`, `wdh_aufgabe_waehlen`, `wiederholung_intern`, Flugtest-Start und -Ergebnis, Korrektur-Start, Nachtest-Start; keine Zeile in misch_ausgabe zeigt auf eine neue Aufgabe.')
    w('- Gezielte Abfrage der NEUEN Etappe liefert nichts: `wdh_aufgabe_da` false, `wdh_aufgabe_waehlen` null, Nachtest-Auswahl leer, Nachprüfung/neue Aufgabe leer.')
    w('- Flugtest nach Paket U: weiter eine Frage je alter Etappe; Kind mit bestandenem Flugtest: kein Nachtragstest.')
    w('- **Wertungssperre:** Die Antwort eines echten Kindes auf die Kennung einer unsichtbaren Aufgabe wird abgewiesen („Diese Aufgabe ist noch nicht freigegeben“ bei Übung und Bonus, „Keine Übungsaufgabe“ bei Test/Korrektur/Sicherung); alle Tabellen md5-gleich.')
    w('- **Befund Testkonto:** Das Testkonto darf eine unsichtbare Aufgabe weiter beantworten (Sperre gilt nur für echte Kinder; so gewollt am 17.12.). Geschieht das zwischen U und S, bricht Paket S ab (Wächter „Versuch auf neue Aufgabe“). '
      'Die Kennung bekommt das Testkonto über keinen Leseweg; trotzdem zwischen U und S mit dem Testkonto nichts in den sechs Einheiten beantworten.')
    w('')
    w('Am Funktionstext (215 Funktionen des Nachbaus, 212 davon md5-gleich zur Datenbank): 67 lesen `schule.aufgabe`. 33 davon filtern selbst auf `freigegeben` (darunter alle, die Aufgaben einer Etappe AUSWÄHLEN: '
      '`einheit_lesen_intern`, `etappen_stand`, `mischkarten`, `wdh_aufgabe_da`, `wdh_aufgabe_waehlen(_np0)`, `nachtest_auswahl`, `test_starten_intern`, `test_bereit`, `cockpit_neue_aufgabe`, `karte_ziel`, `karte_typen_noetig`, `karte_schwer_noetig`, `uebung_pruefen_intern`). '
      'Die übrigen 34 greifen nur über eine Kennung zu, die aus einem Versuch, einer Testsitzung oder einer Karte des Kindes stammt (Cockpit, Überblick, Buchung, Auslöser) – ohne Versuch auf eine neue Aufgabe erreichen sie keine; '
      '`np_runde_ergaenzen` wählt über `cockpit_np_aufgabe` (filtert freigegeben) und nur für Etappen mit sitzender Karte. Diese Einteilung ist maschinell nach Textmuster erstellt, nicht Zeile für Zeile gelesen; maßgeblich ist der Wortvergleich oben.')
    w('')
    w('## 7 Reihenfolge des Einspielens und Abgleich')
    w('Abruf-Weg je Datei (getestet für alle 36): `net.http_get` auf `https://raw.githubusercontent.com/beinhoff77-stack/ki-system/<commit>/tools/tests/aus/<datei>`, danach in einer EIGENEN frischen Transaktion:')
    w('```sql')
    w("begin; set local statement_timeout='120s'; set local lock_timeout='3s';")
    w("do $abs$ declare t text; begin select content into t from net._http_response where id = <ID>;")
    w("  if md5(t) is distinct from '<MD5>' or octet_length(t) <> <BYTES> then raise exception 'RAHMEN: Text weicht ab'; end if;")
    w("  <Lernpause prüfen>; if pg_current_xact_id_if_assigned() is not null then raise exception 'RAHMEN: Transaktions-ID schon vergeben'; end if;")
    w('  execute t; end $abs$; commit;')
    w('```')
    w('MD5 und BYTES aus Abschnitt 2. Die Lernpause-Prüfung darf nur lesen. Die Probe endet gewollt mit dem Fehler „PROBELAUF bestanden … Bericht: {…}“ (Transaktion wird zurückgerollt).')
    w('')
    w('Schritte (jede Einheit ist unabhängig; Reihenfolge der Einheiten beliebig, im Test 25, 60, 85, 307, 17, 33):')
    w('1. Sicherung: `h3_luecken_t3_sicherung_abfragen.sql` (Ergebnis privat ablegen, nicht ins Repository). Abgleich: alle sechs Zeilen = SOLL „vor“.')
    w('2. Je Einheit: U Probe → U Einspielen → Abgleich (diese Einheit = SOLL „nach U“, alle anderen unverändert).')
    w(f"3. Kontrolle nach allen U: {summe['aufgaben']} neue Aufgaben, 0 sichtbar; Inhalt-md5 aller sechs Einheiten wie vorher; App-Stichprobe (nichts Neues sichtbar).")
    w('4. Später, wieder mit Lernpause: Sicherung erneut. Abgleich: versuche_neu, staende_neu, laufende_tests = 0 (sonst bricht Paket S ab).')
    w('5. Je Einheit: S Probe → S Einspielen → Abgleich (diese Einheit = SOLL „nach S“).')
    w('6. Rücknahme, falls nötig: je Einheit S-Rücknahme, dann U-Rücknahme (bricht ab, sobald ein Kind die neue Etappe berührt hat; unberührte offene Zielstände werden mit entfernt).')
    w('')
    w('Abgleich-Abfrage: `tools/tests/aus/h3_luecken_t3_abgleich_abfragen.sql` (eine SELECT-Abfrage, je Einheit eine Zeile). SOLL (auch als `h3-luecken-t3-abgleich-soll.json`); in allen Ständen status = freigegeben, version = 1, versuche_neu = staende_neu = laufende_tests = 0 '
      '(staende_neu wächst nach Paket S durch Lesen von selbst):')
    w('| Einheit | Stand | inhalt_md5 | etappen | pflicht | kuer | neu_aufgaben | neu_sichtbar | neu_regel | neu_fehlbild | neu_nicht_schwer | neu_kann | staedte | neu_test_sichtbar | flugtest_fragen |')
    w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for k in G.FERTIG:
        for st, nm in (('vor', 'vor'), ('u', 'nach U'), ('s', 'nach S')):
            x = soll[k][st]
            w(f"| {k} | {nm} | {x['inhalt_md5']} | {x['etappen']} | {x['pflicht']} | {x['kuer']} | {x['neu_aufgaben']} | {x['neu_sichtbar']} | {x['neu_regel']} | {x['neu_fehlbild']} | {x['neu_nicht_schwer']} | {x['neu_kann']} | {x['staedte']} | {x['neu_test_sichtbar']} | {x['flugtest_fragen']} |")
    w('')
    w('Das SOLL „vor“ wurde am 17.12.2026 mit genau dieser Abfrage an der echten Datenbank bestätigt (alle sechs Zeilen gleich).')
    w('')
    w('## 8 Sicherungs-Abfragen')
    w('`tools/tests/aus/h3_luecken_t3_sicherung_abfragen.sql` (nur SELECT): je Einheit ein JSON mit Einheitszeile samt Inhalt, neuen Aufgaben, Regel-/Fehlbild-/Nicht-schwer-Zeilen, Kann-Sätzen des Themas, Städten des Landes und Zählern (Versuche, Stände, laufende Tests), dazu md5. '
      'Zweimal ausführen: vor Paket U und vor Paket S. Enthält Aufgaben- und Einheitsinhalt, keine Namen.')
    w('')
    w('## 9 Nachrechnen der Aufgaben')
    s = nr['summe']
    c = Counter(tuple(sorted(set(a['nachweise']))) for a in nr['aufgaben'])
    w(f"`tools/h3_nachweis/nw2_t3.py`, Nachweis-Datei `h3-luecken-t3-nachrechnen.json`: **{s['zwei']} von {s['n']} Aufgaben mindestens zweifach bestätigt**, einfach {s['eins']}, ohne {s['ohne']}; Abweichungen 0. "
      f"{s['z_genutzt']} Aufgaben über die neue Gegenprobe (Rechner Z: Einsetzen, Durchzählen, Nachstellen; exakte Brüche), die übrigen {s['n'] - s['z_genutzt']} wie bisher (Rechner C + Rechner T bzw. Auswahl über die Fehlbilder).")
    w('Bei Auswahl-Aufgaben ist jede Option einzeln rechnerisch als wahr oder falsch belegt; genau die gespeicherte Lösung bleibt übrig. Schärfe-Probe: 261 absichtlich veränderte Lösungen (Zahl ± 1, jede Lücke + 1, jeder andere Index) werden alle abgelehnt.')
    w('Grenzen: (a) Rechner C wertet die Rechnung der Entwurfs-Datei aus – unabhängig im Auswerter, nicht im Ansatz. (b) Bei den acht Ablese-Aufgaben (Einheit 17, parallelenschar 25, 27, 102, 204, 205, 308, 311, 312) prüft die Gegenprobe die Zeichnungs-ANGABE '
      '(Steigung = Schar im Text, t ganzzahlig und im Bildausschnitt), nicht das gezeichnete Bild in der App. (c) Sprache, Altersangemessenheit und Tipp-Texte sind nicht Teil des Nachrechnens.')
    w('')
    w('Keine falsche Lösung gefunden. Hinweise auf Wortlaut (nicht geändert, Vorschlag):')
    w('| Einheit | Etappe | Platz | Hinweis | Vorschlag |')
    w('|---|---|---|---|---|')
    w('| 307 | verschiebung_eigenschaften | 403 | „fünfmal hintereinander verschoben … alle Dreiecke zusammen“: Lösung 36 zählt das Original mit (6 Dreiecke). Ein Kind kann 30 rechnen; das Fehlbild dazu ist vorhanden („Original nicht mitgezählt“). Leicht mehrdeutig. | Text ergänzen: „Welche Fläche bedecken das Original und die fünf Bilder zusammen?“ |')
    w('| 17 | sachaufgabe | 104, 105 | „Bei welcher Menge kosten beide gleich viel?“ – „Menge“ ist ungenau (Kilometer bzw. Stunden), Rechnung eindeutig. | „Bei wie vielen Kilometern/Stunden …“ |')
    w('| 33 | bedingung_lesen | 500–502 | „Also gehören 60 % aller mit „Helm“ zur Gruppe „Radfahrer“.“ – holprig, aber eindeutig. | „Also sind 60 % aller Helmträger Radfahrer.“ |')
    w('')
    w('## 10 Überschneidungen (nur gelesen, Vorschlag)')
    w('**Einheit 60, exp_log gegen logfunktion.** Von den 24 Übungen von exp_log sind 9 nach Aufgabenart und Rechnung nahezu gleich zu logfunktion: 6 × „f⁻¹(v) = log_b v berechnen“ (Stufe 1; logfunktion: „f(v) für f(x) = log_b(x)“), '
      '2 × „Punkt auf bˣ gegeben, Punkt auf log_b gesucht“ (Plätze 87, 90), 1 × „Basis b aus einem Punkt“ (Platz 390; logfunktion mit anderen Zahlen). Wortgleich in den Zahlen:')
    w('- Platz 90 (Übung, Stufe 2: P(2 | 9) auf 3ˣ → Punkt auf log₃) hat dieselben Zahlen wie die freigegebene FLUGTEST-Aufgabe von logfunktion (Datenbank-Aufgabe 10069, SELECT 17.12.). **Empfehlung: diese eine Aufgabe sperren** (sonst übt das Kind die Testfrage vorab).')
    w('- Platz 87 (P(2 | 100) auf 10ˣ) hat dieselben Zahlen wie eine freigegebene Übung von logfunktion (10016). Empfehlung: so lassen (Übung gegen Übung, unschädlich) oder mit sperren.')
    w('- Plätze 74, 75 (log₅ 125, log₃ 27): die gleichlautenden logfunktion-Aufgaben sind in der Datenbank nicht freigegeben – kein Doppel.')
    w('Eigenständig sind 15 Übungen (Umkehrwert mit Verschiebung wie 2ˣ + 4, Umkehrfunktion angeben, Einkleidung, Rückwärts, Begründen, Prüfungsaufgabe) ; die 12 Test-/Korrektur-/Sicherungs-/Bonus-Aufgaben haben kein Zahlen-Doppel in der Themen-Datei. '
      'Sperren heißt hier: nach Paket S ein eigener kleiner Schritt (freigegeben = false für Platz 90), NICHT Paket ändern; danach Landbarkeit von exp_log neu prüfen (Stufe 2 hätte dann 8 statt 9 Übungen, der Typ „darstellung“ bliebe über Platz 87).')
    w('')
    w('**Einheit 17, sachaufgabe Stufe 1 gegen deuten.** sachaufgabe hat 7 Übungen in Stufe 1: 6 × „Grundgebühr + m je Einheit, Kosten für x berechnen“, 1 × „welcher Term“. In deuten gibt es dieselbe Rechnung (Wert einsetzen) nur zweimal '
      '(Kerze, Stufe 1; Lieferdienst, Stufe 3) und immer mit fertiger Formel; deuten Stufe 1 fragt sonst nach der Bedeutung von m und t. Kein Paar mit gleichen Zahlen oder gleichem Kontext-Wortlaut. '
      'Nahezu gleich nach Art: 6 (die Einstiegs-Rechnungen); wortgleich: 0. **Empfehlung: so lassen** – der Text-zu-Term-Schritt ist neu, und Stufe 1 ist der Einstieg der Etappe. '
      'Am Rand ähnlich: sachaufgabe 104/105 (zwei Tarife gleich teuer) und deuten Stufe 3 (Taxi A/B, Kerze A/B) – andere Zahlen, so lassen.')
    w('')
    w('## 11 Testzahlen (17.12.2026)')
    w('| Test | Ergebnis |')
    w('|---|---|')
    w('| `tools/tests/h3_luecken_t3_test.py` (Pakete: Probe, Einspielen, Zweitlauf, Rücknahme, Abbrüche, Wächter, Nicht-Superuser) | @T3TEST@ |')
    w('| dieselbe Datei, alle Reihenfolgen der Einheiten | 720 Reihenfolgen + verschränkt OK (Lauf des Bau-Helfers, Commit c9906d34; hier nicht wiederholt) |')
    w('| `tools/tests/h3_luecken_t3_rahmen_test.py --netz` (Abruf-Weg, 36 Dateien, Gegenproben; Abruf von raw.githubusercontent.com md5-gleich) | 211 OK, 0 Fehler (ohne --netz 175) |')
    w('| `tools/tests/h3_luecken_t3_wege_test.py` (Unsichtbar nach U, Wirkung von S; 212 von 215 Funktionen md5-gleich zur Datenbank) | 233 OK, 0 Fehler |')
    w('| `tools/tests/h3_luecken_t3_abgleich_test.py` (Abgleich nach jedem der 12 Schritte) | 25 OK, 0 Fehler |')
    w(f"| `tools/h3_nachweis/nw2_t3.py --pruefen --mutation` | {s['zwei']} von {s['n']} zweifach; 261 veränderte Lösungen abgelehnt |")
    w(f"| `tools/h3_nachweis/nw_fb_t3.py` (Fehlbilder, zwei Rechner) | {summe['fb']} Fehlbilder, 0 Abweichungen |")
    w('| `tools/h3_luecken_t3.py --pruefen` | 36 Dateien deckungsgleich mit dem Erzeuger |')
    w('')
    w('## 12 Was nicht geprüft ist')
    w('- Kein Lauf an der echten Datenbank (auch keine Probe). `pg_net` selbst ist nicht nachgebaut: Im Nachbau ersetzt eine Tabelle `net._http_response(id, content)` die Antwort; dass `net.http_get` den Text unverändert ablegt, ist nur über den Abruf per curl belegt (md5/Bytes gleich).')
    w('- Der Nachbau hat die echten Funktionstexte (212 von 215; nicht echt: `aufgabe_bedingung_schutz`, `bed_gueltig`, `flug_abschluss`), aber nachgebaute Tabellen und nur 215 der 338 Funktionen. Nicht nachgebaut und damit nicht geprüft: '
      'Zusatz-Flüge (`zusatz_*`, Auslöser karte_zusatz_abschluss – betrifft Kind 2 in Einheit 307 und beide Kinder in Einheit 85, dort heute ohne Stände), Sterne nach Tests (`sterne_aus_test`), Routen-Auslöser, `wackelt_*`, `schuljahr_*`, `kind_s1_*`, `plan_setzen_intern`, die api.*-Schicht und die App selbst.')
    w('- Die alten Etappen des Nachbaus haben erfundene Aufgaben (je Etappe drei Übungen, eine Test-, eine Korrektur-Aufgabe). In Einheit 17 hat die Datenbank je alter Etappe zwei Test-Aufgaben mit Verstehens-Ersatz (aufgabe_vtest); der Nachbau hat eine – die Zahl der Flugtest-Fragen ist gleich (11, per SELECT bestätigt), die Auswahl der alten Fragen nicht nachgestellt.')
    w('- Lehrplan-Ansichten (`thema_lage*`): Kein Lehrplan-Eintrag nennt eine der neun Etappen (SELECT); die Ansichten selbst sind nur als Gerüst vorhanden.')
    w('- Städte: aus der lokalen GeoNames-Kopie, nicht online gegengeprüft (wie im Bauplan).')
    w('- Wortlaut, Tipps, Erklärkarten und Fehlbild-Texte sind nicht erneut gelesen; das Nachrechnen betrifft nur Lösung und Optionen.')
    w('- Die Überschneidungs-Bewertung vergleicht mit der Themen-Datei im Zweig; gegen die Datenbank geprüft wurden nur die genannten Einzelaufgaben der Einheit 60.')
    w('')
    return '\n'.join(o)


if __name__ == '__main__':
    t = bauen()
    alt = ZIEL.read_text(encoding='utf-8') if ZIEL.exists() else ''
    import re
    m = re.search(r'\| `tools/tests/h3_luecken_t3_test\.py` \(Pakete[^|]*\| ([^|]*) \|', alt)
    t = t.replace('@T3TEST@', (sys.argv[sys.argv.index('--t3test') + 1] if '--t3test' in sys.argv else m.group(1) if m else 'siehe Bauplan'))
    if '--pruefen' in sys.argv:
        print('Manifest deckungsgleich' if alt == t else 'ABWEICHUNG'); sys.exit(0 if alt == t else 1)
    ZIEL.write_text(t, encoding='utf-8'); print('geschrieben:', ZIEL.relative_to(W), len(t))
