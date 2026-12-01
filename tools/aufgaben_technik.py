#!/usr/bin/env python3
"""Technische Vollprüfung aller Aufgaben des Registers (Werkstatt 1295/1297). Nur sichere Regeln; liest nur, ändert nichts.

Aufruf:  python3 -I tools/aufgaben_technik.py                 -> Zahlen je Regel (alle Aufgaben des Registers)
         python3 -I tools/aufgaben_technik.py --schreiben     -> dazu inhalte/aufgabenpruefung/erzeugt/technik.jsonl (alle Treffer) und
                                                                 inhalte/aufgabenpruefung/technik-lauf.md (Zahlen je Regel, Treffer T2 und T3 vollständig)
         python3 -I tools/aufgaben_technik.py --regel T2      -> nur die Treffer einer Regel (Präfix) ausgeben
         --ohne-bestehende                                    -> nur die eigenen Regeln T1–T6 (schneller, für Tests)
         --mit-gesperrten                                     -> auch live gesperrte Aufgaben prüfen (Vorgabe: auslassen, Zahl wird ausgewiesen;
                                                                 Live-Stand aus inhalte/aufgabenpruefung/freigabe-stand.json)

Jeder Treffer: {schluessel, regel, art, beleg[, sichtbar]}. art: FEHLER (sicher falsch) | LESEFALL (von Hand lesen, kann gewollt sein) |
HINWEIS (Meldung eines bestehenden Prüfers, der selbst nur Hinweise gibt).

Eigene Regeln
  T1_INDEX         FEHLER   Sollindex (auswahl/markierung) fehlt oder liegt außerhalb der Optionen bzw. Striche.
  T1_LUECKEN       FEHLER   Anzahl □ in der Schablone ≠ Anzahl Sollwerte.
  T1_DOPPELT       FEHLER   zwei Optionen sind nach Anzeigeformatierung gleich (Leerraum, Minuszeichen, ⟦⟧-Markierung, Tausender-Leerzeichen).
  T2_AUSSAGEN      FEHLER   Auswahl, Frage nach der wahren/richtigen Aussage, Optionen sind reine Zahlenaussagen (Vergleich, Gleichung, Teilbarkeit,
                            Primzahl, gerade/ungerade): ausgerechnet ist nicht genau eine Option wahr (bei „Welche ist falsch?“: nicht genau eine falsch).
                            Mindestens zwei vollständig verstandene wahre Optionen genügen auch, wenn andere Optionen nicht verstanden werden.
                            Fragen nach der passenden Rechnung, dem Weg, Schritt, Ansatz, der Begründung („Welche Rechnung ist richtig?“) zählen nicht
                            als Wahrheitsfrage – dort ist eine für sich wahre Rechnung keine zweite Lösung.
  T2_SOLL          FEHLER   genau eine Option wahr (bzw. falsch), aber der Sollindex zeigt auf eine andere.
                            Alle anderen Auswahl-Aufgaben zählen als „nicht entscheidbar“ (nicht gemeldet).
  T3_TOLERANZ      FEHLER   Toleranz > 0 und der Text verlangt eine Grenze oder Rundungsrichtung (höchstens, mindestens, abrunden, aufrunden, maximal,
                            minimal, nicht mehr als, nicht weniger als): die Toleranz lässt Werte jenseits der Grenze gelten (Fall gleichungen.ungleichungen 32,7/32,8).
  T4_VERWEIS       LESEFALL Text spricht von einer vorhandenen Darstellung, die Aufgabe hat keine Grafikdaten: benannte Darstellung mit Artikel
                            („die Tabelle“, „im Kreisdiagramm“, „der Skizze“) oder ein allgemeines Wort (Graph, Bild, Figur, Koordinatensystem,
                            Zahlenstrahl) nur mit Zeige-Wort („Der Graph zeigt“, „gezeichnete Gerade“, „am Graphen ablesen“). „auf dem Graphen von f“,
                            „wird abgebildet“, „das Bild von B“ (Abbildungsgeometrie) sind kein Verweis.
                            Aufforderungen zum Selbermachen („Zeichne …“, „Erstelle eine Tabelle“) sind kein Fund. Schließt den Hinweis H von
                            inhalte/mathe-profi/pruefen-aufgabentexte.py ein (Beleg nennt, ob er auch trifft).
  T5_GANZZAHL      FEHLER   Lücken-Sollwert ist keine ganze Zahl – schule.antwort_bewerten nimmt in Lücken nur ganze Zahlen an (Migration 20261116_w150_r2).
  T5_TEXT          FEHLER   Text-Soll enthält Leerraum – die Eingabe wird vor dem Vergleich von Leerraum befreit, das Soll nicht.
  T5_TERM          FEHLER   Term-Vorlage (freie Term-Eingabe der App): der richtig getippte Term ergibt mit dem echten Lese-Code der App (lernen.js,
                            lernTermWerte) nicht die Sollwerte (z. B. zwei □ für dasselbe Glied).
  T5_STELLEN       LESEFALL Zahl-Soll mit mehr als 3 Nachkommastellen und ohne Toleranz.
  T6_TIPP_SOLL     LESEFALL Hinweis im Feld oder Tipp enthält den Sollwert (Zahl, die im Aufgabentext und in den Optionen nicht vorkommt) oder den
                            Wortlaut der richtigen Option; „sichtbar“ sagt, ob/wann das Kind den Text in der App sieht.
  T7_PI            FEHLER   Soll mit exaktem π gerechnet; mit π ≈ 3,14 (wie die Lernkarten lehren) landet das Kind außerhalb der Toleranz
                            (Lücken: anderer Wert). Der Aufgabentext sagt nicht, dass mit der π-Taste zu rechnen ist.
  T7_PI_TASTE      LESEFALL dasselbe, aber der Aufgabentext verlangt die π-Taste/den Taschenrechner (wer der Anweisung folgt, liegt richtig).
                            Entscheidbar nur, wo die π-Potenz sicher ist: (a) die Rechnung c enthält π als Zahl (3,14159…) -> π dort durch 3,14
                            ersetzen und c mit derselben Rundung neu rechnen (jede Potenz von π, auch im Nenner); (b) c ist nur die fertige Zahl
                            (round(x, n)) und der Lösungsweg enthält genau ein π als Faktor (nicht 28π, nicht π², nicht „: π“/„/π“) ->
                            Soll_3,14 = round(x · 3,14/π, n). Alle anderen Aufgaben mit π zählen als „nicht entscheidbar“.
Bestehende Prüfer (aufgerufen, nicht nachgebaut; Meldungen übernommen)
  IP_FEHLER/IP_WARN  tools/inhalt_pruefen.py (Themen und Expeditionen; nur Meldungen, die eine Aufgabe nennen – die übrigen als Schlüssel <thema>)
  VP_i … VP_iv       tools/vorrat_pruefen.py – Standardumfang nur rollend-1 … rollend-4 und fachwoerter; hier über ALLE rollend-* und fachwoerter
  VT_FEHLER/VT_HINWEIS tools/vtest_pruefen.py, jede Runde aus vtest-1/auswahl.json
  PA_R1/PA_R2        inhalte/mathe-profi/pruefen-aufgabentexte.py (Standardumfang nur rollend-*; hier über alle Aufgaben des Registers);
                     als LESEFALL geführt (Textmuster, von Hand bestätigen)
  Gleiche Treffer (Schlüssel, Regel, Beleg) werden nur einmal gezählt.
"""
import importlib.util
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import aufgaben_register as AR  # noqa: E402

AUS = WURZEL / 'inhalte/aufgabenpruefung/erzeugt'
LAUF = WURZEL / 'inhalte/aufgabenpruefung/technik-lauf.md'
ART = {'T1_INDEX': 'FEHLER', 'T1_LUECKEN': 'FEHLER', 'T1_DOPPELT': 'FEHLER', 'T2_AUSSAGEN': 'FEHLER', 'T2_SOLL': 'FEHLER', 'T3_TOLERANZ': 'FEHLER',
       'T4_VERWEIS': 'LESEFALL', 'T5_GANZZAHL': 'FEHLER', 'T5_TEXT': 'FEHLER', 'T5_TERM': 'FEHLER', 'T5_STELLEN': 'LESEFALL', 'T6_TIPP_SOLL': 'LESEFALL',
       'T7_PI': 'FEHLER', 'T7_PI_TASTE': 'LESEFALL'}


# ---------- Sichtbarkeit in der App (Spiegel von lernAufgabe in lernen.js; Gegenprobe in tools/tests/kinderansicht_test.cjs) ----------
GANZER_TERM = re.compile(r'^\s*tipp(e|t)?\s+(den|die|das)\s+(ganzen?\s+)?(term|ausdruck|gleichung)', re.I)  # App-19: auch ohne „ganzen“ (Spiegel von LERN_HINWEIS_GANZER_TERM)


def ist_term_vorlage(s):
    # App-19: Spiegel von lernIstTermVorlage (lernen.js) – Zeichenvorrat UND jeder Buchstabe direkt nach □/Buchstabe/Hochzahl UND kein „−“ direkt vor □
    t = str(s or '')
    return (bool(re.search(r'[a-z]', t)) and bool(re.fullmatch(r'[\s□+\-−·()a-z²³]*', t))
            and not re.search(r'(^|[^□a-z²³])[a-z]', t) and not re.search(r'[−-]\s*□', t))


def hinweis_sichtbar(a):
    f = a.get('f') or {}
    if not f.get('hinweis'): return False
    if a.get('y') != 'luecken': return True
    if ist_term_vorlage(f.get('schablone')): return False
    return not GANZER_TERM.search(f['hinweis'])


def tipp_sichtbar(a):
    """Tipp: in Übung, Bonus und Expedition auf Knopfdruck „Tipp“ (und nach einem Fehlversuch als Rückmeldung); in Test/Korrektur/Sicherung nicht."""
    if not a.get('h'): return None
    return 'nach Knopfdruck' if a.get('p') in ('uebung', 'bonus', 'expedition') else 'nein (Test-Vorrat)'


# ---------- Hilfen ----------
def anzeige(s):
    s = str(s)
    s = re.sub(r'[⟦⟧]', '', s)
    s = re.sub(r'(?<=\d)[   ](?=\d{3}(?!\d))', '', s)
    s = s.replace('−', '-').replace('–', '-')
    return re.sub(r'\s+', ' ', s).strip()


def zahl(v):
    if isinstance(v, bool) or not isinstance(v, (int, float)): return None
    return Fraction(str(v)) if isinstance(v, float) else Fraction(v)


# ---------- T2: Zahlenaussagen ----------
HOCH = {'⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9'}
VGL = re.compile(r'(<=|>=|≤|≥|≠|<|>|=)')
REL = {'<': lambda a, b: a < b, '>': lambda a, b: a > b, '≤': lambda a, b: a <= b, '<=': lambda a, b: a <= b, '≥': lambda a, b: a >= b,
       '>=': lambda a, b: a >= b, '=': lambda a, b: a == b, '≠': lambda a, b: a != b}


def ausdruck(t):
    """Reiner Zahlausdruck -> Fraction, sonst None (nicht verstanden)."""
    t = t.strip()
    if not t or re.search(r'[A-Za-zÄÖÜäöüß√π%€°…]', t): return None
    t = re.sub(r'(?<=\d)[   ](?=\d{3}(?!\d))', '', t)
    t = re.sub(r'([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: '**' + ''.join(HOCH[c] for c in m.group(1)), t)
    t = re.sub(r'(?<![\d.,/])(\d+(?:[.,]\d+)?)/(\d+(?:[.,]\d+)?)(?![\d.,/]|\*\*)', r'(\1/\2)', t)   # Bruch a/b bindet stärker als „:“ und „·“
    t = t.replace('−', '-').replace('–', '-').replace('·', '*').replace('×', '*').replace('⋅', '*').replace(':', '/').replace('^', '**')
    if re.search(r'\d,\d', t): t = re.sub(r'(?<=\d),(?=\d)', '.', t)
    if ',' in t or re.search(r'\d\s+\d', t) or re.search(r'\d\(|\)\d|\)\(', t): return None
    if not re.fullmatch(r'[\d.\s+\-*/()]+', t): return None
    try:
        import inhalt_pruefen as IP
        return IP.rechne(t)
    except Exception:  # noqa: BLE001
        return None


def _ganz(t):
    v = ausdruck(t)
    return int(v) if v is not None and v.denominator == 1 else None


def aussage(opt):
    """Wahrheitswert einer Option, wenn sie eine vollständig verstandene Zahlenaussage ist; sonst None."""
    s = anzeige(opt).strip(' .;')
    s = re.sub(r'^[„"»]|[“"«]$', '', s).strip()
    m = re.fullmatch(r'(\S+) ist (nicht )?durch (\S+) teilbar', s)
    if m:
        a, b = _ganz(m.group(1)), _ganz(m.group(3))
        if a is None or not b: return None
        return (a % b == 0) != bool(m.group(2))
    m = re.fullmatch(r'(\S+) (ist (k?ein) Teiler von|teilt) (\S+)', s)
    if m:
        a, b = _ganz(m.group(1)), _ganz(m.group(4))
        if not a or b is None: return None
        return (b % a == 0) != (m.group(3) == 'kein')
    m = re.fullmatch(r'(\S+) ist (k?ein) Vielfaches von (\S+)', s)
    if m:
        a, b = _ganz(m.group(1)), _ganz(m.group(3))
        if a is None or not b: return None
        return (a % b == 0) != (m.group(2) == 'kein')
    m = re.fullmatch(r'(\d+) ist (k?eine) Primzahl', s)
    if m:
        n = int(m.group(1))
        prim = n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
        return prim != (m.group(2) == 'keine')
    m = re.fullmatch(r'(\S+) ist (gerade|ungerade)', s)
    if m:
        a = _ganz(m.group(1))
        if a is None: return None
        return (a % 2 == 0) == (m.group(2) == 'gerade')
    teile = VGL.split(s)
    if len(teile) < 3: return None
    werte = [ausdruck(x) for x in teile[0::2]]
    if any(w is None for w in werte): return None
    return all(REL[op](werte[i], werte[i + 1]) for i, op in enumerate(teile[1::2]))


def frageart(text):
    """'wahr' | 'falsch' | None (Frage nicht sicher als Wahrheitsfrage erkannt)."""
    saetze = [x for x in re.split(r'(?<=[.?!:])\s+', str(text).strip()) if x.strip()]
    if not saetze: return None
    q = saetze[-1].lower()
    if not q.endswith('?'): return None
    if re.search(r'^(in )?welche[rm]? (rechnung|gleichung|aussage)\w* (steckt|ist) (ein )?(fehler|falsch)', q): return 'falsch'
    # „Welche Rechnung/welcher Weg ist richtig?“ fragt, was zur Aufgabe passt – nicht, ob die Rechnung für sich stimmt: nicht entscheidbar
    if re.search(r'(rechnung|rechenweg|\bweg\b|schritt|umformung|ansatz|zeigt|berechn|lösung|vorgehen|begründung|erklärung|grund)', q): return None
    if re.search(r'\b(falsch|stimmt nicht|nicht richtig|gilt nicht|nicht wahr|trifft nicht zu)\b', q): return 'falsch'
    if re.search(r'\b(nicht|kein\w*|falsch\w*)\b', q): return None
    if re.search(r'\b(stimmt|stimmen|richtig|wahr|gilt|gelten|korrekt|trifft zu|treffen zu)\b', q): return 'wahr'
    return None


def t2(a):
    """-> ('entscheidbar'|'teilweise'|'nicht', treffer oder None)"""
    if a.get('y') != 'auswahl' or not isinstance(a.get('a'), list): return 'keine_auswahl', None
    art = frageart((a.get('f') or {}).get('text', ''))
    werte = [aussage(o) for o in a['a']]
    soll = (a.get('o') or {}).get('index')
    if art is None: return 'nicht', None
    if all(w is not None for w in werte):
        ziel = [i for i, w in enumerate(werte) if w == (art == 'wahr')]
        beleg = f'Frage „{art}“; ' + '; '.join(f'[{i}] {o} → {"wahr" if w else "falsch"}' for i, (o, w) in enumerate(zip(a['a'], werte))) + f'; Soll [{soll}]'
        if len(ziel) != 1: return 'entscheidbar', ('T2_AUSSAGEN', f'{len(ziel)} Optionen {art}: ' + beleg)
        if ziel[0] != soll: return 'entscheidbar', ('T2_SOLL', 'einzige passende Option ist nicht das Soll: ' + beleg)
        return 'entscheidbar', None
    if art == 'wahr' and sum(1 for w in werte if w is True) >= 2:
        beleg = '; '.join(f'[{i}] {o} → {"wahr" if w else "falsch" if w is False else "nicht verstanden"}' for i, (o, w) in enumerate(zip(a['a'], werte)))
        return 'teilweise', ('T2_AUSSAGEN', f'mindestens 2 Optionen wahr (übrige nicht verstanden): {beleg}; Soll [{soll}]')
    return 'nicht', None


# ---------- T3 ----------
GRENZE = re.compile(r'\b(höchstens|mindestens|abrunden|aufrunden|abgerundet|aufgerundet|maximal|minimal|nicht mehr als|nicht weniger als|nicht über|nicht unter)\b', re.I)


def t3(a):
    o = a.get('o') or {}
    tol = zahl(o.get('toleranz'))
    if not tol or tol <= 0: return None
    m = GRENZE.findall(str((a.get('f') or {}).get('text', '')))
    if not m: return None
    w = zahl(o.get('wert'))
    return f'Toleranz {o["toleranz"]} bei Soll {o.get("wert")} (angenommen {float(w - tol):g} … {float(w + tol):g}); Text: {", ".join(sorted(set(x.lower() for x in m)))}'


# ---------- T4 ----------
DARST = r'(Abbildung|Skizze|Zeichnung|Tabelle|Wertetabelle|\w*[Dd]iagramm|Schaubild|Boxplot)'   # benannte Darstellung: Verweis schon mit Artikel
ALLG = r'(Graph(?:en)?|Bild|Figur|Koordinatensystem|Zahlenstrahl|Zahlengerade|Grafik)'               # allgemeine Wörter: nur mit Zeige-Wort
VERWEIS = re.compile(r'\b(die|das|der|dem|den|im|in der|in dem|am|an der|aus der|aus dem|auf der|auf dem|zur|zum|vom|von der)\s+' + DARST + r'\b'
                     r'|\b(gezeichnete[nmrs]?|abgebildete[nmrs]?|dargestellte[nmrs]?|obige[nmrs]?|folgende[nmrs]?|nebenstehende[nmrs]?|unten\s+stehende[nmrs]?)\s+(' + DARST[1:-1] + '|' + ALLG[1:-1] + r')\b'
                     r'|\b(' + DARST[1:-1] + '|' + ALLG[1:-1] + r')\s+(zeigt|zeigen|unten|oben|daneben|rechts|links)\b'
                     r'|\b(siehe|wie abgebildet|im Bild|in der Abbildung|in der Grafik|in der Zeichnung|in der Skizze)\b'
                     r'|\b(lies|liest|ablesen|abgelesen|abzulesen)\b[^.?!]{0,40}\b(am|im|aus dem|aus der|vom|von der|an der|in der)\s+' + ALLG + r'\b'
                     r'|\b(am|im|aus dem|aus der|vom|an der|in der)\s+' + ALLG + r'\b[^.?!]{0,40}\b(ablesen|abgelesen|abzulesen|lies|liest)\b', re.I)
SELBER = re.compile(r'^\s*(Zeichne|Erstelle|Skizziere|Lege|Fülle|Vervollständige|Ergänze|Trage|Male|Baue|Konstruiere)\b'
                    r'|\b(zeichnest|erstellst|skizzierst|zeichnen|erstellen|anlegen|skizzieren|würde|könnte|sollte)\b', re.I)


def t4(a, pa):
    f = a.get('f') or {}
    if f.get('grafik'): return None
    t = str(f.get('text', ''))
    m = VERWEIS.search(t)
    if not m: return None
    satz = next((s for s in re.split(r'(?<=[.?!])\s+', t) if m.group(0) in s), t)
    if SELBER.search(satz): return None
    if re.search(r'abbildung', m.group(0), re.I) and re.search(r'Abbildung (mit|durch|\w+ ↦)|\bbildet\b|↦|Matrix', t): return None   # Abbildungsgeometrie
    auch = ' (auch pruefen-aufgabentexte H)' if pa.VERWEIS.search(t) else ''
    return f'„{m.group(0)}“ ohne Grafik{auch}: {satz[:140]}'


# ---------- T5 ----------
TERM_JS = r"""
const fs = require('node:fs');
const q = fs.readFileSync(process.argv[1], 'utf8');
const a = q.indexOf('const lernTermNorm = '); const b = q.indexOf('const LERN_HINWEIS_GANZER_TERM');
if (a < 0 || b < 0) throw new Error('Term-Block in lernen.js nicht gefunden');
// Gegenprüfung 1308/P2: Definitionen, die der Term-Block braucht, aber außerhalb steht (N4: Strich-Vereinheitlichung) – aus lernen.js gelesen, nicht kopiert.
// Jede Abhängigkeit ist eine einzeilige Konstante „const NAME = …;“. Fehlt eine (oder braucht der Block künftig eine weitere), bricht der Lauf mit klarer Meldung ab.
const ABH = ['LERN_STRICHE', 'lernStrichMinus'];
const abh = ABH.map((n) => { const m = q.match(new RegExp('^const ' + n + ' = .*$', 'm')); if (!m) throw new Error('Abhängigkeit des Term-Blocks fehlt in lernen.js: ' + n); return m[0]; });
const T = new Function(abh.join('\n') + '\n' + q.slice(a, b) + '\nreturn { lernTermWerte, lernVorlageFuellen, lernZahlText, lernIstTermVorlage };')();
const ein = JSON.parse(fs.readFileSync(0, 'utf8'));
const lauf = (f) => { try { return f(); } catch (e) { if (e instanceof ReferenceError) throw new Error('Term-Block aus lernen.js braucht eine Definition, die nicht mitgeladen ist (' + e.message + ') – in TERM_JS (tools/aufgaben_technik.py) unter ABH ergänzen'); throw e; } };
const aus = lauf(() => ein.map(([s, w]) => { const getippt = T.lernVorlageFuellen(s, w.map(T.lernZahlText)); const r = T.lernTermWerte(s, getippt);
  return { vorlage: T.lernIstTermVorlage(s), getippt, werte: r.werte || null, fehler: r.fehler || null }; }));
process.stdout.write(JSON.stringify(aus));
"""


def term_pruefen(liste, quelle=None):
    """liste: [(schablone, werte)] -> Ergebnis des echten App-Codes je Eintrag. quelle: anderer Pfad statt lernen.js (nur Tests)."""
    if not liste: return []
    p = subprocess.run(['node', '-e', TERM_JS, str(quelle or (WURZEL / 'lernen.js'))], input=json.dumps(liste, ensure_ascii=False), capture_output=True, text=True)
    if p.returncode != 0: raise SystemExit('node (Term-Lesen) fehlgeschlagen: ' + next((z[7:] for z in p.stderr.splitlines() if z.startswith('Error: ')), p.stderr[-500:]))
    return json.loads(p.stdout)


def _f(x):
    try: return Fraction(str(x).replace('−', '-').replace(',', '.'))
    except (ValueError, ZeroDivisionError): return None


# ---------- T7: π mit 3,14 ----------
PI_ZAHL = re.compile(r'(?<![\d.])3\.14159\d*(?!\d)|\bmath\.pi\b|\bpi\b')
RUNDE = re.compile(r'^\s*round\(\s*(-?\d+(?:\.\d+)?)\s*(?:,\s*(\d+)\s*)?\)\s*$|^\s*(-?\d+(?:\.\d+)?)\s*$')
TASTE = re.compile(r'π-Taste|Pi-Taste|Taschenrechner|exakte[nm]? (Wert|π)|genaue[nm]? Wert von π', re.I)
DREI14 = re.compile(r'3,14|π\s*≈|π\s*=\s*3', re.I)


def pi_vorgabe(text):
    if TASTE.search(text): return 'π-Taste'
    if DREI14.search(text): return '3,14'
    return 'nichts'


def t7(a):
    """-> (Status, Treffer oder None); Status: kein_pi | entscheidbar | nicht."""
    y, o, f = a.get('y'), a.get('o') or {}, a.get('f') or {}
    if y not in ('zahl', 'luecken'): return 'kein_pi', None
    c = a.get('c'); w = str(a.get('w') or '')
    cs = c if isinstance(c, list) else [c] if c is not None else []
    hat_c = any(PI_ZAHL.search(str(x)) for x in cs)
    if not hat_c and 'π' not in w and not re.search(r'\bpi\b', w): return 'kein_pi', None
    import inhalt_pruefen as IP
    soll = [zahl(v) for v in (o.get('werte') or [])] if y == 'luecken' else [zahl(o.get('wert'))]
    if any(v is None for v in soll) or not cs: return 'nicht', None
    tol = zahl(o.get('toleranz')) or Fraction(0) if y == 'zahl' else Fraction(0)
    ist = []
    if hat_c:
        try:
            ist = [IP.rechne(PI_ZAHL.sub('3.14', str(x))) for x in cs]
        except Exception:  # noqa: BLE001
            return 'nicht', None
        weg = 'c mit 3,14'
    else:
        if y != 'zahl' or len(cs) != 1: return 'nicht', None
        m = RUNDE.match(str(cs[0]))
        if not m or not m.group(1): return 'nicht', None     # nur round(x, n): eine bloße Zahl kann ein π-freies Ergebnis sein (π gekürzt)
        x, n = Fraction(m.group(1) or m.group(3)), m.group(2)
        pis = [mm.start() for mm in re.finditer('π', w)]
        if len(pis) != 1: return 'nicht', None
        i = pis[0]
        vor, nach = w[max(0, i - 3):i], w[i + 1:i + 3]
        if re.search(r'\d\s?$|[:/]\s?$', vor) or re.match(r'\s?[²³/^]', nach): return 'nicht', None
        import math
        v = x * Fraction(314, 100) / Fraction(math.pi)
        ist = [Fraction(str(round(float(v), int(n)))) if m.group(1) and n is not None else (Fraction(round(float(v))) if m.group(1) else v)]
        weg = 'Soll · 3,14/π'
    ab = [abs(s_ - i_) for s_, i_ in zip(soll, ist)]
    if not any(d > tol and d > Fraction(1, 10 ** 9) for d in ab): return 'entscheidbar', None
    vg = pi_vorgabe(str(f.get('text', '')))
    tipp = ' (Tipp nennt π-Taste – erst nach Knopfdruck)' if a.get('h') and TASTE.search(str(a['h'])) else ''
    regel = 'T7_PI_TASTE' if vg == 'π-Taste' else 'T7_PI'
    s_txt = ', '.join(f'{float(v):g}' for v in soll); i_txt = ', '.join(f'{float(v):.6g}' for v in ist)
    return 'entscheidbar', (regel, f'Soll {s_txt}, mit π ≈ 3,14: {i_txt} ({weg}); Toleranz {o.get("toleranz", 0)}; Text sagt: {vg}{tipp}', vg)


# ---------- T6 ----------
def t6(a, VP):
    f, o, y = a.get('f') or {}, a.get('o') or {}, a.get('y')
    quellen = []
    if f.get('hinweis'): quellen.append(('Hinweis', f['hinweis'], 'ja' if hinweis_sichtbar(a) else 'nein (App blendet aus)'))
    if a.get('h'): quellen.append(('Tipp', a['h'], tipp_sichtbar(a)))
    if not quellen: return []
    kontext = ' '.join([str(f.get('text', '')), ' '.join(map(str, a.get('a') or [])), str(f.get('schablone', ''))])
    in_kontext = VP.zahlen_in(kontext)
    soll_zahlen = []
    if y == 'zahl' and zahl(o.get('wert')) is not None: soll_zahlen = [zahl(o['wert'])]
    elif y == 'luecken': soll_zahlen = [z for z in (zahl(v) for v in o.get('werte') or []) if z is not None]
    out = []
    for name, text, sicht in quellen:
        zs = VP.zahlen_in(str(text))
        for v in soll_zahlen:
            if abs(v) in zs and abs(v) not in in_kontext and not (v.denominator == 1 and abs(v) <= 1):
                out.append((f'{name} enthält den Sollwert {float(v):g}: „{str(text)[:120]}“', sicht))
        if y == 'auswahl' and isinstance(o.get('index'), int) and isinstance(a.get('a'), list) and 0 <= o['index'] < len(a['a']):
            r = anzeige(a['a'][o['index']]).strip(' .').lower()
            andere = [anzeige(x).strip(' .').lower() for i, x in enumerate(a['a']) if i != o['index']]
            if len(r) >= 4 and r in anzeige(text).lower() and r not in anzeige(f.get('text', '')).lower() and not any(r in x for x in andere):
                out.append((f'{name} enthält den Wortlaut der richtigen Option „{a["a"][o["index"]]}“: „{str(text)[:120]}“', sicht))
    return out


# ---------- Bestehende Prüfer ----------
def _modul(name, pfad):
    sp = importlib.util.spec_from_file_location(name, pfad)
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m


def bestehende(zeilen, treffer, zaehl):
    import inhalt_pruefen as IP
    import vorrat_pruefen as VP
    import vtest_pruefen as VT
    nach_datei = defaultdict(dict)
    for z in zeilen: nach_datei[z['datei']][z['index']] = z
    # inhalt_pruefen
    for d in sorted({z['datei'] for z in zeilen if z['quelle'] in ('thema', 'expedition')}):
        pfad = WURZEL / d
        exp = d.startswith('inhalte/expeditionen/')
        fehler, warn, _ = IP.pruefe_expedition(pfad) if exp else IP.pruefe(pfad)
        thema = f'X:{Path(d).stem}' if exp else json.loads(pfad.read_text(encoding='utf-8')).get('thema_schluessel') or d
        for art, liste in (('IP_FEHLER', fehler), ('IP_WARN', warn)):
            for m in liste:
                zaehl[art + '_alle'] += 1
                schl = None
                if exp:
                    mm = re.match(r'Teil (\S+):', m)
                    if mm: schl = f'X:{Path(d).stem}:{mm.group(1)}'
                else:
                    mm = re.match(r'Aufgabe (\d+) \(', m)
                    if mm: z = nach_datei[d].get(int(mm.group(1)) - 1); schl = z['schluessel'] if z else None
                if schl is None:
                    if art == 'IP_WARN': continue          # Lernkarten-Zählwerte u. ä. – keine Aussage über eine Aufgabe
                    schl = thema
                treffer.append({'schluessel': schl, 'regel': art, 'art': 'FEHLER' if art == 'IP_FEHLER' else 'HINWEIS', 'beleg': m})
    # vorrat_pruefen: über alle rollend-* und fachwoerter (Standardumfang: nur rollend-1 … 4 und fachwoerter)
    zaehl['VP_standardumfang_dateien'] = len(VP.DATEIEN)
    def melde(art, e, text):
        treffer.append({'schluessel': f'R:{e["kennung"]}', 'regel': f'VP_{art}', 'art': 'HINWEIS', 'beleg': text})
    for z in zeilen:
        if z['quelle'] not in ('rollend', 'fachwoerter'): continue
        e = _eintrag(z)
        for p in (VP.pruefe_i, VP.pruefe_ii, VP.pruefe_iii, VP.pruefe_iv):
            try: p(z['datei'], e, melde)
            except Exception as ex:  # noqa: BLE001
                treffer.append({'schluessel': z['schluessel'], 'regel': 'VP_ABBRUCH', 'art': 'HINWEIS', 'beleg': f'{p.__name__}: {type(ex).__name__} {ex}'})
    # vtest_pruefen: jede Runde
    aw = json.loads((WURZEL / 'inhalte/mathe-profi/vtest-1/auswahl.json').read_text(encoding='utf-8'))
    kenn = {z['kennung']: z['schluessel'] for z in zeilen if z['quelle'] == 'vtest'}
    for r in aw['runden']:
        k = VT.kontext(runde=r)
        fehler, hinweise, _, _ = VT.runde_pruefen(k)
        for art, liste in (('VT_FEHLER', fehler), ('VT_HINWEIS', hinweise)):
            for m in liste:
                ks = [kenn[x] for x in re.findall(r'\b[A-Z0-9]+-\d{3,4}\b', m) if x in kenn]
                treffer.append({'schluessel': ks[0] if ks else f'vtest-runde-{r}', 'regel': art, 'art': 'FEHLER' if art == 'VT_FEHLER' else 'HINWEIS', 'beleg': m})
    # pruefen-aufgabentexte R1, R2 (H geht in T4 auf)
    PA = _modul('pruefen_aufgabentexte', WURZEL / 'inhalte/mathe-profi/pruefen-aufgabentexte.py')
    for z in zeilen:
        for regel, text in PA.pruefe({'aufgabe': z['_a'], 'thema': z['thema'] or '', 'lernkarte': z['lernziel'] or ''}):
            if regel in ('R1', 'R2'): treffer.append({'schluessel': z['schluessel'], 'regel': f'PA_{regel}', 'art': 'LESEFALL', 'beleg': text})


_EINTRAEGE = {}


def _eintrag(z):
    if z['datei'] not in _EINTRAEGE: _EINTRAEGE[z['datei']] = json.loads((WURZEL / z['datei']).read_text(encoding='utf-8'))['aufgaben']
    return _EINTRAEGE[z['datei']][z['index']]


# ---------- Lauf ----------
def pruefe(zeilen, mit_bestehenden=True):
    import vorrat_pruefen as VP
    PA = _modul('pruefen_aufgabentexte', WURZEL / 'inhalte/mathe-profi/pruefen-aufgabentexte.py')
    treffer, zaehl = [], Counter()

    def T(z, regel, beleg, **x):
        treffer.append({'schluessel': z['schluessel'], 'regel': regel, 'art': ART[regel], 'beleg': beleg, **x})
    terme = []
    for z in zeilen:
        a = z['_a']; f, o, y = a.get('f') or {}, a.get('o') or {}, a.get('y')
        opts = a.get('a') if isinstance(a.get('a'), list) else None
        # T1
        if y == 'auswahl':
            i = o.get('index')
            if not isinstance(i, int) or isinstance(i, bool) or not opts or not 0 <= i < len(opts): T(z, 'T1_INDEX', f'index {i!r}, {len(opts or [])} Optionen')
            if opts:
                c = Counter(anzeige(x) for x in opts)
                for x, n in c.items():
                    if n > 1: T(z, 'T1_DOPPELT', f'Option „{x}“ {n}-mal (nach Anzeigeformatierung)')
        elif y == 'markierung':
            i, n = o.get('index'), (f.get('grafik') or {}).get('abschnitte')
            if not isinstance(i, int) or not isinstance(n, int) or not 0 <= i <= n: T(z, 'T1_INDEX', f'index {i!r}, abschnitte {n!r}')
        elif y == 'luecken':
            s, w = f.get('schablone'), o.get('werte')
            if not isinstance(w, list) or str(s or '').count('□') != len(w): T(z, 'T1_LUECKEN', f'{str(s or "").count("□")} □ in „{s}“, {len(w) if isinstance(w, list) else "keine"} Sollwerte')
        # T2
        st, tr = t2(a)
        zaehl['T2_' + st] += 1
        if tr: T(z, tr[0], tr[1])
        # T3
        b = t3(a) if y == 'zahl' else None
        if b: T(z, 'T3_TOLERANZ', b)
        if y == 'zahl' and zahl(o.get('toleranz')): zaehl['T3_mit_toleranz'] += 1
        # T4
        b = t4(a, PA)
        if b: T(z, 'T4_VERWEIS', b)
        # T5
        if y == 'luecken' and isinstance(o.get('werte'), list):
            nicht = [v for v in o['werte'] if zahl(v) is None or zahl(v).denominator != 1]
            if nicht: T(z, 'T5_GANZZAHL', f'Sollwerte {o["werte"]}: {nicht} keine ganze Zahl (Lücken nehmen nur ganze Zahlen an)')
            elif ist_term_vorlage(f.get('schablone')): terme.append((z, f['schablone'], o['werte']))
        if y == 'text' and re.search(r'\s', str(o.get('text', ''))): T(z, 'T5_TEXT', f'Soll „{o.get("text")}“ enthält Leerraum')
        if y == 'zahl' and zahl(o.get('wert')) is not None and not zahl(o.get('toleranz')):
            st_ = str(o['wert']).split('.')
            if len(st_) == 2 and len(st_[1]) > 3 and 'e' not in st_[1]: T(z, 'T5_STELLEN', f'Soll {o["wert"]} ohne Toleranz')
        # T6
        for beleg, sicht in t6(a, VP): T(z, 'T6_TIPP_SOLL', beleg, sichtbar=sicht)
        # T7
        st7, tr7 = t7(a)
        if st7 != 'kein_pi': zaehl['T7_' + st7] += 1
        if tr7: T(z, tr7[0], tr7[1], text_vorgabe=tr7[2])
    zaehl['T5_term_vorlagen'] = len(terme)
    for (z, s, w), r in zip(terme, term_pruefen([(s, w) for _, s, w in terme])):
        ist = [_f(x) for x in r['werte']] if r['werte'] else None
        if not r['vorlage'] or ist is None or ist != [zahl(x) for x in w]:
            T(z, 'T5_TERM', f'Schablone „{s}“, Soll {w}: getippt „{r["getippt"]}“ ergibt {r["werte"] or r["fehler"]}')
    if mit_bestehenden: bestehende(zeilen, treffer, zaehl)
    gesehen, eindeutig = set(), []
    for t in treffer:
        k = (t['schluessel'], t['regel'], t['beleg'])
        if k not in gesehen: gesehen.add(k); eindeutig.append(t)
    return eindeutig, zaehl


def bericht(zeilen, treffer, zaehl):
    je = Counter(t['regel'] for t in treffer)
    auf = defaultdict(set)
    for t in treffer: auf[t['regel']].add(t['schluessel'])
    reg = {z['schluessel']: z for z in zeilen}
    L = ['# Technikprüfung – Lauf über alle Aufgaben', '',
         f'Erzeugt von `tools/aufgaben_technik.py --schreiben` (Regeln: Kopf des Skripts; Verfahren: `inhalte/plan/aufgabenpruefung-verfahren.md`). '
         f'Register: {len(zeilen)} Aufgaben. Alle Treffer: `inhalte/aufgabenpruefung/erzeugt/technik.jsonl` (nicht im Repo, erzeugbar).', '',
         '## Zahlen je Regel', '', '| Regel | Art | Treffer | Aufgaben |', '|---|---|---|---|']
    for r in sorted(je):
        art = Counter(t['art'] for t in treffer if t['regel'] == r).most_common(1)[0][0]
        L.append(f'| {r} | {art} | {je[r]} | {len(auf[r])} |')
    for r in ('T1_INDEX', 'T1_LUECKEN', 'T1_DOPPELT', 'T2_AUSSAGEN', 'T2_SOLL', 'T3_TOLERANZ', 'T4_VERWEIS', 'T5_GANZZAHL', 'T5_TEXT', 'T5_TERM', 'T5_STELLEN', 'T6_TIPP_SOLL', 'T7_PI', 'T7_PI_TASTE'):
        if r not in je: L.append(f'| {r} | {ART[r]} | 0 | 0 |')
    L += ['', 'Zählwerte: ' + ', '.join(f'{k} {v}' for k, v in sorted(zaehl.items())), '']
    sicht = Counter(t.get('sichtbar') for t in treffer if t['regel'] == 'T6_TIPP_SOLL')
    L += [f'T6 nach Sichtbarkeit: ' + ', '.join(f'{k}: {v}' for k, v in sicht.most_common()), '']
    for r, titel in (('T2', 'Regel 2 – Zahlenaussagen in Auswahl-Aufgaben (vollständig)'), ('T3', 'Regel 3 – Toleranz bei Grenze/Rundungsrichtung (vollständig)'),
                     ('T7', 'Regel 7 – Soll mit exaktem π, Kind rechnet mit 3,14 (vollständig; „Text sagt“ = Vorgabe im Aufgabentext)')):
        L += [f'## {titel}', '', '| Schlüssel | Lernziel | Pool | Regel | Beleg |', '|---|---|---|---|---|']
        for t in sorted((t for t in treffer if t['regel'].startswith(r + '_')), key=lambda t: t['schluessel']):
            z = reg.get(t['schluessel'], {})
            L.append(f'| {t["schluessel"]} | {z.get("lernziel")} | {z.get("pool")} | {t["regel"]} | {t["beleg"].replace("|", "∣")} |')
        L.append('')
    t5 = [t for t in treffer if t['regel'] == 'T5_TERM']
    if t5:
        L += ['## Regel 5 – Term-Eingabe nicht lesbar (T5_TERM), nach Schablone', '',
              'Die App zeigt für diese Schablonen das freie Term-Feld (lernIstTermVorlage in lernen.js); der richtig getippte Term ergibt mit lernTermWerte '
              'nicht die Sollwerte, die Aufgabe ist so nicht lösbar.', '', '| Schablone (Ziffern → #) | Ergebnis der App | Aufgaben | Beispiel |', '|---|---|---|---|']
        g = defaultdict(list)
        for t in t5:
            m = re.search(r'Schablone „(.*?)“, Soll .*ergibt (.*)$', t['beleg'])
            erg = m.group(2) if m.group(2) in ('lesen', 'klammer', 'form', 'doppelt', 'ohneklammer') else 'andere Zahl der Werte/andere Werte'
            g[(re.sub(r'\d', '#', m.group(1)), erg)].append(t['schluessel'])
        for (sch, erg), ks in sorted(g.items(), key=lambda kv: -len(kv[1])):
            L.append(f'| {sch} | {erg} | {len(ks)} | {", ".join(sorted(ks)[:3])}{" …" if len(ks) > 3 else ""} |')
        L.append('')
    return '\n'.join(L)


def main(argv):
    alle = AR.lade(mit_aufgabe=True)
    mit = '--mit-gesperrten' in argv
    zeilen = AR.ohne_gesperrte(alle, mit, 'Technikprüfung: ')
    treffer, zaehl = pruefe(zeilen, mit_bestehenden='--ohne-bestehende' not in argv)
    if not mit:        # die bestehenden Prüfer lesen ganze Dateien: ihre Meldungen zu live gesperrten Aufgaben ebenfalls weglassen
        raus = {z['schluessel'] for z in alle} - {z['schluessel'] for z in zeilen}
        vor = len(treffer); treffer = [t for t in treffer if t['schluessel'] not in raus]
        zaehl['live_gesperrt_ausgelassen'] = len(raus); zaehl['treffer_zu_gesperrten_weggelassen'] = vor - len(treffer)
    if '--regel' in argv:
        p = argv[argv.index('--regel') + 1]
        for t in treffer:
            if t['regel'].startswith(p): print(json.dumps(t, ensure_ascii=False))
        return 0
    je = Counter(t['regel'] for t in treffer)
    print(f'{len(zeilen)} Aufgaben, {len(treffer)} Treffer')
    for r, n in sorted(je.items()): print(f'  {r:14} {n:6}  ({len({t["schluessel"] for t in treffer if t["regel"] == r})} Aufgaben)')
    print('  Zählwerte:', dict(sorted(zaehl.items())))
    if '--schreiben' in argv:
        AUS.mkdir(parents=True, exist_ok=True)
        (AUS / 'technik.jsonl').write_text(''.join(json.dumps(t, ensure_ascii=False) + '\n' for t in treffer), encoding='utf-8')
        LAUF.write_text(bericht(zeilen, treffer, zaehl) + '\n', encoding='utf-8')
        print('geschrieben:', AR._rel(AUS / 'technik.jsonl'), AR._rel(LAUF))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
