# -*- coding: utf-8 -*-
"""Erzeugt zuordnung.md aus zuordnung.json. Aufruf: python3 -I zuordnung_md.py"""
import json

OUT = "/home/claude/latein/plan/aufbau_vorbereitung/aufgabenformen/"
z = json.load(open(OUT + "zuordnung.json"))
Z = z["zaehlung"]


def pct(a, n):
    return f"{100 * a / n:.0f} %" if n else "-"


def zeile(name, c):
    n = c["n"]
    return f"| {name} | {n} | {c['S']} ({pct(c['S'], n)}) | {c['Sp']} ({pct(c['Sp'], n)}) | {c['K']} ({pct(c['K'], n)}) | {c['N']} ({pct(c['N'], n)}) |"


kopf = "| | Anzahl | S | S+ | K | N (nicht in App) |\n|---|---|---|---|---|---|"
L = []
A = L.append
A("# Zuordnung der Buch-Übungen und Lernziele zu App-Aufgabenformen")
A("")
A("Stand 13.12.2026. Skripte: `skripte/zuordnung.py` (Rechnung), `skripte/zuordnung_md.py` (diese Datei). Alle Einzelzuordnungen: `zuordnung.json`. Formen und Einstufung: `katalog.md`.")
A("")
A("**Kennzeichnung:** *gezählt* = aus den Daten per Skript gezählt; *Urteil* = meine Regeln und Einstufungen (Schlüsselwörter in Tätigkeit/Lösungsart); *Annahme* = nicht aus den Daten.")
A("")
A("## 0. So wurde zugeordnet (Urteil)")
A("")
A("- Aus `loesungsart` jeder Übung werden die Tätigkeiten herausgelesen (übersetzen, bestimmen, zuordnen, …). Jede Tätigkeit ist ein **Teil**. Aus dem Text `taetigkeit` wird je Teil verfeinert: Wird ein Wort, ein Satz oder ein Text übersetzt? Ist es eine Funktion im Satz oder eine Form? Ist es Recherche oder Gruppenarbeit?")
A("- Jeder Teil bekommt eine Form A01–A20 (Katalog) und damit S, S+, K oder N. **N** ist eine vierte Klasse, die der Auftrag nicht nannte: Recherche, Gruppenarbeit, mündlich, Basteln, Vermutungen ohne Soll-Lösung. Das lässt sich nicht sinnvoll in der App prüfen, hat aber auch nichts mit dem Sprachmodell zu tun. Ohne N würden diese Übungen die Anteile verfälschen.")
A("- **Klasse der Übung = schwerste Klasse ihrer Teile** (K vor S+ vor S; N nur, wenn alle Teile N sind). Das ist streng: Eine Übung mit neun einfachen Teilen und einer Satzübersetzung zählt als K.")
A("- **Mit Ersatz:** Für jeden K-Teil gibt es eine nächstbeste S/S+-Form (z. B. Satzübersetzung → Baustein-Übersetzung A09). Sie übt dasselbe nur teilweise (siehe Katalog). Die Spalte „mit Ersatz“ zeigt, wie viele Übungen ohne Sprachmodell wenigstens ersatzweise übbar sind.")
A("- **Eigene Stichprobe (Urteil):** 45 zufällig gezogene Übungen von Hand gesichtet: 41 stimmig, 4 diskutabel (9 %), z. B. Fremdwort-Rückführung (nach der Sichtung verbessert), Mindmap-Teil, Berichtigen auf Deutsch oder Latein. Nicht alle 886 sind von Hand geprüft; die Anteile haben deshalb eine Unsicherheit von grob ±5 Prozentpunkten (Annahme).")
A("")
A("## 1. Gesamt (gezählt)")
A("")
A("**Übungen** (Klasse = schwerste Klasse der Teile):")
A("")
A(kopf)
A(zeile("alle 886 Übungen", Z["uebungen_gesamt"]))
A("")
A("**Teile** (1 475 Teile aus 886 Übungen):")
A("")
t = Z["teile_gesamt"]
A("| | Teile | S | S+ | K | N |\n|---|---|---|---|---|---|")
A(f"| alle Teile | {t['teile']} | {t['S']} ({pct(t['S'], t['teile'])}) | {t['Sp']} ({pct(t['Sp'], t['teile'])}) | {t['K']} ({pct(t['K'], t['teile'])}) | {t['N']} ({pct(t['N'], t['teile'])}) |")
A("")
e = Z["mit_ersatz"]
A(f"**Mit Ersatzformen** (jeder K-Teil durch seine nächstbeste S/S+-Form ersetzt): S {e['S']}, S+ {e['Sp']}, K {e['K']}, N {e['N']}. Das heißt: Für **jede** app-taugliche Übung gibt es eine Form ohne Sprachmodell, aber bei {Z['uebungen_gesamt']['K']} Übungen prüft sie nur einen Teil dessen, was das Buch verlangt (freie Formulierung, Begründung).")
A("")
A("## 2. Je Band (gezählt)")
A("")
A(kopf)
for b in ("1", "2", "3"):
    A(zeile(f"Band {b}", Z["je_band"][b]))
A("")
A("Je Band und Art der Aufgabe:")
A("")
A(kopf)
namen = {"lektionsuebung": "Lektionsübung", "zwischen_uebung": "Üben und Vertiefen (zwischen den Lektionen)", "sach_oder_textaufgabe": "Sach-/Textaufgabe (Zusatzlesetexte)"}
for b in ("1", "2", "3"):
    for a, nm in namen.items():
        c = Z["je_band_und_art"][b][a]
        if c["n"]:
            A(zeile(f"Band {b}: {nm}", c))
A("")
A("## 3. Je Lektion (nur Lektionsübungen, gezählt)")
A("")
A("Zahlen in Klammern: Anteil an den Übungen der Lektion. Zwischenabschnitte (Üben/Vertiefen) stehen in Abschnitt 4.")
A("")
A("| Lektion | Übungen | S | S+ | K | N |\n|---|---|---|---|---|---|")
for k, c in Z["je_lektion"].items():
    n = c["n"]
    A(f"| {k} | {n} | {c['S']} ({pct(c['S'], n)}) | {c['Sp']} ({pct(c['Sp'], n)}) | {c['K']} ({pct(c['K'], n)}) | {c['N']} ({pct(c['N'], n)}) |")
A("")
A("## 4. Zwischenabschnitte (Üben und Vertiefen, Sach-/Textaufgaben; gezählt)")
A("")
A("Kennung = Band und Seitenangabe des Abschnitts im Buch (Z26-30 = Abschnitt zu den Lektionen 26–30 usw.).")
A("")
A("| Abschnitt | Aufgaben | S | S+ | K | N |\n|---|---|---|---|---|---|")
for k, c in Z["je_zwischenabschnitt"].items():
    n = c["n"]
    A(f"| {k} | {n} | {c['S']} | {c['Sp']} | {c['K']} | {c['N']} |")
A("")
A("## 5. Welche Formen kommen wie oft vor (gezählt: Teile)")
A("")
A("| Form | Name | Klasse | Teile |\n|---|---|---|---|")
for f, nn in Z["haeufigkeit_formen"].items():
    A(f"| {f} | {z['formen'][f]['name']} | {z['formen'][f]['klasse']} | {nn} |")
A("")
A("A09, A10, A15, A16 und A19 kommen in dieser Zählung nicht als Hauptform vor: Sie sind App-Neuschöpfungen ohne Gegenstück im Buch und dienen als Ersatz- oder Zusatzformen (A09, A15 als Ersatz für K-Teile).")
A("")
A("## 6. Lernziele: Welche S-Form übt und misst sie, wo braucht es K?")
A("")
A("**Regel (Urteil):** Je Kann-Ziel entscheidet seine Stufe (erkennen/bilden/übersetzen) und die Art des Schritts (Formenlehre = *form*, Satzlehre = *satz*) über die Hauptform.")
A("")
A("| Stufe | Schritt | Hauptform (Messung) | Zusatzformen (Einüben) | Klasse | Braucht zusätzlich K? |\n|---|---|---|---|---|---|")
A("| erkennen | Form | A06 Form bestimmen | A03 Zuordnen, A01 Auswahl der Lesart | S | nein |")
A("| erkennen | Satz | A08 Markieren / A01, A02 Auswahl der Konstruktion | | S | nein |")
A("| bilden | Form | A07 Form tippen | A05 Lücke mit Auswahl (vorher), A03 | S | nein |")
A("| bilden | Satz (lateinisch) | A18 lateinischen Satz aus Bausteinen bauen | A05, A04 | S+ | nein |")
A("| bilden | Satz (deutsche Wiedergabe) | A09 Baustein-Übersetzung | A18, A05 | S+ | teilweise (eigene Formulierung) |")
A("| übersetzen | Form | A11 kurze Eingabe gegen Buchbedeutungen / A01 | A03, A10 | S+ | nein |")
A("| übersetzen | Satz | A09 Baustein-Übersetzung (misst die Entscheidung) | A10 Gitter, A01, A17 Übersetzung korrigieren | S+ | teilweise: freie Formulierung und Einbettung im Text nur mit K (A12/A13) |")
A("| übersetzen | Satz, Ziel verlangt freie Wiedergabe | A09 prüft nur vorgegebene Wiedergaben | | S+ | **nur K** (5 Ziele, Liste unten) |")
A("")
A("Gezählt über 496 Kann-Ziele:")
A("")
A("| Stufe | Ziele | Hauptform S | Hauptform S+ | K nein | K teilweise | nur K |\n|---|---|---|---|---|---|---|")
for a in ("erkennen", "bilden", "uebersetzen", "gesamt"):
    c = Z["ziele"][a]
    A(f"| {a} | {c['n']} | {c['S']} | {c['Sp']} | {c['k_nein']} | {c['k_teilweise']} | {c['k_nur']} |")
A("")
A("Je Band:")
A("")
A("| Band | Ziele | Hauptform S | Hauptform S+ | K nein | K teilweise | nur K |\n|---|---|---|---|---|---|---|")
for b in ("1", "2", "3"):
    c = Z["ziele_je_band"][b]
    A(f"| {b} | {c['n']} | {c['S']} | {c['Sp']} | {c['k_nein']} | {c['k_teilweise']} | {c['k_nur']} |")
A("")
A(f"**Wortschatz-Ziele ({Z['wortschatz_ziele']}):** Hauptform A19 Karteikarte (Selbsteinschätzung, nicht prüfend), geprüft mit A11 (deutsche Bedeutung tippen, Buchbedeutungen), A01, A03, A07 (lateinisches Wort tippen), im Satz A09. Alle S/S+; K nicht nötig.")
A("")
A("**Zusatzziele (5 aufgenommene, `zusatzziele.json`):**")
A("")
A("| Kürzel | Ziel | Formen | Klasse |\n|---|---|---|---|")
for q in z["zusatzziele"]:
    A(f"| {q['kuerzel']} | {q['bezeichnung']} | {', '.join(q['formen'])} | {q['klasse']} |")
A("")
A("### Ziele, die sich nur mit K sinnvoll messen lassen (Urteil, 5 von 496)")
A("")
A("Kriterium: Das Ziel verlangt ausdrücklich eine freie oder sinngemäße deutsche Wiedergabe, für die es keine geschlossene Lösungsmenge gibt. Die S-Formen können dann nur prüfen, ob das Kind aus vorgegebenen Möglichkeiten eine passende wählt, nicht, ob es selbst eine gute findet.")
A("")
A("| Ziel-ID | Stufe | Wortlaut |\n|---|---|---|")
for n in z["nur_k_ziele"]:
    A(f"| {n['id']} | {n['art']} | {n['text']} |")
A("")
kt = [k for k in z["kann_ziele"] if k["k_noetig"] == "teilweise"]
A(f"### Ziele, bei denen K das Ziel ergänzt, aber nicht ersetzt ({len(kt)}, „teilweise“)")
A("")
A("Alle Übersetzungsziele der Satzlehre (Stufe übersetzen) plus vier Ziele „deutsche Wiedergabe bilden“. Die S+-Form (Baustein-Übersetzung) misst, ob das Kind die richtige Konstruktion und das richtige Tempus/Kasus-Ergebnis wählt. K braucht man erst für die eigene Formulierung im ganzen Satz/Text (Stufe „anwenden im Text“ und Probe-Schulaufgabe). Einzelliste in `zuordnung.json` (Feld `k_noetig`).")
A("")
A("### Ziele, die im Buch nur durch K-Übungen geübt werden (gezählt)")
A("")
nk = z["ziele_nur_k_uebungen_im_buch"]
A(f"Von den 496 Kann-Zielen haben {len(z['ziele_ohne_buchuebung'])} keine zugeordnete Buchübung und {len(nk)} nur Buchübungen der Klasse K (also nur Satz-/Textübersetzung oder freies Erklären). Für diese {len(nk)} Ziele muss die App eigene S-Aufgaben liefern, wenn das Sprachmodell wegfällt. Alle IDs: `zuordnung.json`, Feld `ziele_nur_k_uebungen_im_buch`.")
A("")
from collections import Counter
cb = Counter(i.split("-")[1] for i in nk)
A("| Band | Ziele nur mit K-Buchübungen | Ziele ohne Buchübung |\n|---|---|---|")
co = Counter(i.split("-")[1] for i in z["ziele_ohne_buchuebung"])
for b in ("B1", "B2", "B3"):
    A(f"| {b[1]} | {cb[b]} | {co[b]} |")
A("")
A("Grenze: Die Zuordnung Übung ↔ Ziel (Fassung 2) ist teils „mittel“ sicher; „keine Übung“ heißt nicht „nie geübt“, nur „nicht zugeordnet“.")
A("")
A("## 7. Grenzen")
A("")
A("- Die Klassen S/S+/K sind **Urteil** über die Form, nicht über die tatsächliche Verlässlichkeit. Gemessen ist nur die Variantenliste (51 von 120 richtigen Antworten erkannt) und die Baustein-Probe (bausteine.md); S-Formen wie A07 oder A06 sind nicht an Kinderantworten erprobt.")
A("- Der Teil „frei schreiben/erklären“ ist oft ein Gesprächsanlass ohne richtig/falsch (Stellungnahme, Wirkung, Vermutung); ein Sprachmodell kann ihn zwar bewerten, es gibt aber keine Soll-Lösung. Er ist hier als K gezählt (Stellungnahme/Wirkung) oder N (Vermutung).")
A("- Die Zuordnung nutzt nur `loesungsart` und `taetigkeit`; den Buchtext der Aufgaben gibt es nicht.")
open(OUT + "zuordnung.md", "w").write("\n".join(L) + "\n")
print(len(L), "Zeilen")
