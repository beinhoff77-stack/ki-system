"""1. Schulaufgabe Mathematik, Klasse 7 Gymnasium – Nachbau nach dem Muster einer echten Arbeit.

Aufruf: python3 -I inhalte/mathe-profi/schulaufgabe-k7/bauen.py
Rechnet jede Lösung nach und schreibt k7-schulaufgabe.html (Aufgabenblatt + Lösungen zum Abtrennen).

Aufbau, Aufgabenarten und Punkteverteilung folgen einer echten Arbeit vom November 2026.
Alle Zahlen, Terme und Texte sind neu geschrieben – nichts ist wörtlich übernommen, und es steht
kein Name und keine Schule darauf. Nur Inhalte, nichts eingespielt.
"""
import os
import sys
from fractions import Fraction as F

HIER = os.path.dirname(os.path.abspath(__file__))
fehler = []


def pruefe(name, ist, soll):
    if ist != soll:
        fehler.append(f"{name}: {ist} statt {soll}")
    return ist


# ---------------------------------------------------------------- Lösungen nachrechnen
# Aufgabe 2: Q(a;b) = 5a² − (2b − a/5), Q(6; −0,4)
a_, b_ = F(6), F(-4, 10)
q = 5 * a_**2 - (2 * b_ - a_ / 5)
pruefe("A2 Termwert", q, F(182))

# Aufgabe 3: T-Figur, 12 breit, Balken 3 hoch, Stiel 6 hoch, seitlich je x frei
# ergänzend: 12·9 − 2·x·6   zerlegend: 3·12 + 6·(12 − 2x)   beide: 108 − 12x
pruefe("A3 fest", 12 * 9, 108)
pruefe("A3 Faktor vor x", 2 * 6, 12)
pruefe("A3 zerlegt fest", 3 * 12 + 6 * 12, 108)

# Aufgabe 4
pruefe("A4a y-Anteil", 8 - 12, -4)
pruefe("A4a Zahl", -5 + 9, 4)
pruefe("A4b Exponent", 3 * 4, 12)
pruefe("A4c Zahl", 4 * 3, 12)
pruefe("A4c u", 1 + 2, 3)
pruefe("A4c v", 1 + 2 + 1, 4)
pruefe("A4c w", 2, 2)
pruefe("A4d Klammer", F(3, 8) + F(5, 8), F(1))
pruefe("A4d Zahl", (-4) * (-3), 12)
pruefe("A4d p", 5 + 3, 8)
pruefe("A4d q", 1 + 2 + 1, 4)

# Aufgabe 5: 20x²y − (8xy² + 12x²y) → 8x²y − 8xy²
pruefe("A5 x2y", 20 - 12, 8)
pruefe("A5 falscher Weg", 20 - 8 + 12, 24)

# Aufgabe 6: 4·0,25 + 13/19 · (2,75 − 2¾) · 0,36 = 1
pruefe("A6 Klammer", F(275, 100) - F(11, 4), F(0))
pruefe("A6 Wert", 4 * F(25, 100) + F(13, 19) * (F(275, 100) - F(11, 4)) * F(36, 100), F(1))

# Aufgabe 7: (2a³)³ · (ab)² = 8a¹¹b²
pruefe("A7 Zahl", 2**3, 8)
pruefe("A7 a", 3 * 3 + 2, 11)
pruefe("A7 b", 2, 2)

# Aufgabe 8: Platte n lang, m breit
flaechen = lambda mm, nn: mm * nn
streifen = lambda mm, nn: mm * (nn - 1) + nn * (mm - 1)
pruefe("A8 Probe Fliesen", flaechen(3, 4), 12)
pruefe("A8 Probe Streifen", streifen(3, 4), 17)
pruefe("A8 Term", streifen(3, 4), 2 * 3 * 4 - 3 - 4)

PUNKTE = [("1", 4), ("2", 4), ("3", 5), ("4a", 1), ("4b", 2), ("4c", 2.5), ("4d", 2.5),
          ("5", 3), ("6", 1), ("7", 2), ("8a", 1), ("8b", 2)]
pruefe("Punktsumme", sum(p for _, p in PUNKTE), 30)


# ---------------------------------------------------------------- Zeichnungen
def t_figur(mit_rahmen):
    """T-Figur: 12 breit, oberer Balken 3 hoch, Stiel 6 hoch, seitlich je x frei."""
    e = 17  # Pixel je Einheit
    br, ob, un = 12 * e, 3 * e, 6 * e
    lx = 4 * e  # linker Rand des Stiels in der Zeichnung
    rahmen = (f'<rect x="0" y="0" width="{br}" height="{ob+un}" fill="none" stroke="#b00" '
              f'stroke-width="1.4" stroke-dasharray="5 4"/>') if mit_rahmen else ""
    return f'''<svg viewBox="-34 -26 {br+70} {ob+un+54}" width="250" xmlns="http://www.w3.org/2000/svg">
 <g fill="none" stroke="#111" stroke-width="1.8">
  {rahmen}
  <rect x="0" y="0" width="{br}" height="{ob}"/>
  <rect x="{lx}" y="{ob}" width="{br-2*lx}" height="{un}"/>
 </g>
 <g font-family="Georgia,serif" font-size="13" fill="#111" text-anchor="middle">
  <text x="{br/2}" y="-9">12</text>
  <text x="-13" y="{ob/2+5}">3</text>
  <text x="-13" y="{ob+un/2+5}">6</text>
  <text x="{lx/2}" y="{ob+un/2+5}">x</text>
  <text x="{br-lx/2}" y="{ob+un/2+5}">x</text>
 </g>
</svg>'''


def platte(spalten=4, zeilen=3):
    k = 30
    felder = "".join(
        f'<rect x="{s*k}" y="{z*k}" width="{k}" height="{k}" fill="#d9e2ef" stroke="#111" stroke-width="1.6"/>'
        for z in range(zeilen) for s in range(spalten))
    br, ho = spalten * k, zeilen * k
    return f'''<svg viewBox="-12 -14 {br+80} {ho+46}" width="215" xmlns="http://www.w3.org/2000/svg">
 {felder}
 <g font-family="Georgia,serif" font-size="13" fill="#111">
  <text x="{br/2-18}" y="{ho+30}">n = {spalten}</text>
  <text x="{br+10}" y="{ho/2+5}">m = {zeilen}</text>
 </g>
</svg>'''


# ---------------------------------------------------------------- Blatt
def kaesten(hoehe_mm):
    return f'<div class="raster" style="height:{hoehe_mm}mm"></div>'


def aufgabe(nr, titel, koerper, punkte):
    return f'''<section class="auf">
 <div class="kopf"><span class="nr">Aufgabe {nr}</span><span class="pk">/ {punkte}</span></div>
 <div class="txt">{titel}</div>
 {koerper}
</section>'''


KOPF = """<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">
<title>1. Schulaufgabe Mathematik – Klasse 7</title>
<style>
 @page { size: A4; margin: 14mm 13mm; }
 body { font-family: Georgia, 'Times New Roman', serif; color:#111; font-size:11.3pt; line-height:1.38; margin:0; }
 .blatt { max-width: 180mm; margin: 0 auto; }
 h1 { font-size: 15pt; text-align:center; margin:0 0 1mm; }
 .unterzeile { text-align:center; font-size:11pt; margin-bottom:3mm; }
 .namenszeile { display:flex; justify-content:space-between; align-items:flex-end; gap:6mm;
   border-bottom:1px solid #111; padding-bottom:1mm; margin-bottom:2mm; }
 .hinweis { font-size:10.2pt; text-align:center; font-weight:bold; margin:3mm 0 1mm; }
 .hinweis2 { font-size:9.6pt; text-align:center; margin-bottom:4mm; }
 .gesamt { border:1.4px solid #111; padding:2mm 4mm; font-size:11pt; text-align:center; white-space:nowrap; }
 .auf { border-top:1px solid #111; padding:2.5mm 0 3mm; page-break-inside:avoid; }
 .kopf { display:flex; justify-content:space-between; font-weight:bold; margin-bottom:1.5mm; }
 .nr { font-size:11.5pt; }
 .pk { font-weight:normal; border-left:1px solid #111; padding-left:4mm; min-width:14mm; text-align:right; }
 .txt { margin-bottom:2mm; }
 .term { text-align:center; font-size:13pt; margin:3mm 0; }
 .raster { border:1px solid #888; margin-top:2mm;
   background-image:repeating-linear-gradient(#cfd6de 0 .35px, transparent .35px 5mm),
                    repeating-linear-gradient(90deg,#cfd6de 0 .35px, transparent .35px 5mm); }
 .teil { margin:2.5mm 0 1mm; }
 .zeichnungen { text-align:center; margin:3mm 0 1mm; }
 .zeichnungen figure { display:inline-block; margin:0 6mm; vertical-align:top; }
 .zeichnungen figcaption { text-align:center; font-size:10pt; margin-top:1mm; }
 .br { display:inline-block; vertical-align:-0.45em; text-align:center; font-size:.92em; margin:0 .15em; }
 .br .z { display:block; border-bottom:1px solid #111; padding:0 .25em; line-height:1.15; }
 .br .n { display:block; padding:0 .25em; line-height:1.15; }
 .lueck { display:inline-block; min-width:13mm; border-bottom:1px solid #111; }
 .neu { page-break-before: always; }
 .loes { font-size:10.6pt; }
 .loes h2 { font-size:13pt; border-bottom:1.4px solid #111; padding-bottom:1mm; margin:0 0 3mm; }
 .loes table { width:100%; border-collapse:collapse; margin-top:3mm; }
 .loes th, .loes td { border:1px solid #999; padding:1.4mm 2mm; text-align:left; vertical-align:top; }
 .loes th { background:#eef1f5; }
 .loes .p { text-align:center; white-space:nowrap; width:16mm; }
 sup { font-size:.72em; }
 .fuss { font-size:9pt; color:#555; margin-top:6mm; text-align:center; }
</style></head><body><div class="blatt">"""


def blatt():
    t = [KOPF]
    t.append('<h1>1. Schulaufgabe aus der Mathematik</h1>')
    t.append('<div class="unterzeile">Klasse 7 · Gymnasium · Terme</div>')
    t.append('<div class="namenszeile"><div style="flex:1">Name: '
             '<span style="display:inline-block;width:70mm;border-bottom:1px solid #111">&nbsp;</span></div>'
             '<div>Note: <span style="display:inline-block;width:20mm;border-bottom:1px solid #111">&nbsp;</span></div>'
             '<div class="gesamt">Gesamt<br>/ 30</div></div>')
    t.append('<div class="hinweis">Achte auf einen vollständigen und nachvollziehbaren Lösungsweg '
             'sowie eine saubere äußere Form!</div>')
    t.append('<div class="hinweis2">Hilfsmittel sind nicht zugelassen. Arbeitszeit: 45 Minuten.</div>')

    t.append(aufgabe("1", "Erstelle einen Gliederungsbaum zu"
                     '<div class="term">T(a) = a<sup>4</sup> − ( (2,5 + a) : 6 )</div>', kaesten(58), 4))

    t.append(aufgabe("2", "Gegeben ist der Term "
                     '<span class="term" style="display:inline">Q(a; b) = 5a<sup>2</sup> − ( 2b − a : 5 )</span>. '
                     "Berechne den Termwert Q(6; −0,4).", kaesten(44), 4))

    zeichn = ('<div class="zeichnungen">'
              f'<figure>{t_figur(True)}<figcaption>Mira</figcaption></figure>'
              f'<figure>{t_figur(False)}<figcaption>Jan</figcaption></figure></div>')
    t.append(aufgabe("3",
                     "Mira und Jan zeichnen ein großes T auf den Schulhof. Beide stellen einen Term für den "
                     "Flächeninhalt in Abhängigkeit von x auf."
                     '<div class="term">Mira: &nbsp; M(x) = 12 · 9 − 2 · x · 6<br><br>'
                     'Jan: &nbsp; J(x) = 3 · 12 + 6 · (12 − 2x)</div>'
                     "<b>Erkläre in Worten</b>, wie Mira und Jan jeweils auf ihren Term kommen. "
                     "Veranschauliche deine Erklärung <b>zusätzlich</b> durch passende farbige Markierungen "
                     "an den beiden Skizzen und an den Termen."
                     + zeichn, kaesten(42), 5))

    t.append('<div class="neu"></div>')
    teile = (
        '<div class="teil">a) &nbsp; 8y − 5 − 12y + 9</div>' + kaesten(20) +
        '<div class="teil">b) &nbsp; ( (−m)<sup>3</sup> )<sup>4</sup></div>' + kaesten(24) +
        '<div class="teil">c) &nbsp; 4u · 3v · (uvw)<sup>2</sup> · v</div>' + kaesten(28) +
        '<div class="teil">d) &nbsp; p<sup>5</sup> · q · (−4) · q<sup>2</sup> · (−3) · p<sup>3</sup>q · '
        '( <span class="br"><span class="z">3</span><span class="n">8</span></span> + <span class="br"><span class="z">5</span><span class="n">8</span></span> )</div>' + kaesten(30))
    t.append('<section class="auf"><div class="kopf"><span class="nr">Aufgabe 4</span>'
             '<span class="pk">/ 8</span></div>'
             '<div class="txt">Vereinfache die Terme so weit wie möglich. '
             '<span style="font-size:9.6pt">(a: 1 · b: 2 · c: 2,5 · d: 2,5)</span></div>'
             + teile + '</section>')

    t.append(aufgabe("5",
                     "Clemens hat sich verrechnet. <b>Markiere seine Fehler mit grüner Farbe.</b> "
                     "Beschreibe kurz, was er falsch gemacht hat."
                     '<div class="term">20x<sup>2</sup>y − (8xy<sup>2</sup> + 12x<sup>2</sup>y) '
                     '&nbsp;=&nbsp; 20x<sup>2</sup>y − 8xy<sup>2</sup> + 12x<sup>2</sup>y '
                     '&nbsp;=&nbsp; 24x<sup>2</sup>y</div>', kaesten(34), 3))

    t.append('<div class="neu"></div>')
    t.append(aufgabe("6", "Setze in den untenstehenden Term <b>genau ein Klammerpaar</b>, sodass sein Wert "
                     "gleich 1 ist."
                     '<div class="term">4 · 0,25 &nbsp;+&nbsp; <span class="br"><span class="z">13</span>'
                     '<span class="n">19</span></span> · 2,75 &nbsp;−&nbsp; 2<span class="br">'
                     '<span class="z">3</span><span class="n">4</span></span> · 0,36</div>', kaesten(18), 1))

    t.append(aufgabe("7", "Ergänze die Lücken so, dass das Gleichheitszeichen zu Recht steht. "
                     "In jede Lücke gehört genau eine Zahl oder genau eine Variable."
                     '<div class="term">( 2a<span class="lueck"></span> )<sup>3</sup> · '
                     '( a<span class="lueck"></span> )<sup>2</sup> &nbsp;=&nbsp; '
                     '<span class="lueck"></span> a<sup>11</sup>b<sup>2</sup></div>', kaesten(20), 2))

    t.append('<section class="auf"><div class="kopf"><span class="nr">Aufgabe 8</span>'
             '<span class="pk">/ 3</span></div>'
             '<div class="txt">Quadratische Fliesen werden zu einer rechteckigen Platte zusammengelegt. '
             'Die Platte ist <i>n</i> Fliesen lang und <i>m</i> Fliesen breit. Rechts ist eine solche Platte '
             'beispielhaft abgebildet. Zwischen <b>allen</b> Fliesenkanten, die aneinanderstoßen, wird ein '
             'Streifen Fugenband eingelegt.</div>'
             f'<div class="zeichnungen">{platte()}</div>'
             '<div class="teil">a) &nbsp; Gib den Term F(m; n) an, der die Anzahl der benötigten Fliesen '
             'beschreibt. &nbsp;<span style="font-size:9.6pt">(1)</span></div>' + kaesten(16) +
             '<div class="teil">b) &nbsp; Der Term B(m; n) soll angeben, wie viele Streifen Fugenband '
             'nötig sind. Stelle den Term B(m; n) auf. &nbsp;<span style="font-size:9.6pt">(2)</span></div>'
             + kaesten(30) + '</section>')
    t.append('<div class="fuss">Viel Erfolg!</div>')

    # --------------------------------------------------- Lösungen
    t.append('<div class="neu loes">')
    t.append('<h2>Lösungen und Bewertungsvorschlag</h2>')
    t.append('<table><tr><th>Nr.</th><th>Lösung</th><th class="p">BE</th></tr>')
    zeilen = [
        ("1", "Differenz. &nbsp;<b>Minuend:</b> Potenz (Basis a, Exponent 4). &nbsp;<b>Subtrahend:</b> Quotient "
              "– Dividend ist die Summe aus dem 1. Summanden 2,5 und dem 2. Summanden a, Divisor ist 6.<br>"
              "<i>1 BE Differenz &middot; 1 BE Potenz mit Basis und Exponent &middot; 1 BE Quotient mit Dividend "
              "und Divisor &middot; 1 BE Summe mit beiden Summanden</i>", "4"),
        ("2", "Q(6; −0,4) = 5 · 6<sup>2</sup> − ( 2 · (−0,4) − 6 : 5 ) = 180 − ( −0,8 − 1,2 ) "
              "= 180 − (−2) = <b>182</b><br><i>1 BE Einsetzen &middot; 1 BE Potenz vor Punkt vor Strich &middot; "
              "1 BE Minusklammer &middot; 1 BE Ergebnis</i>", "4"),
        ("3", "<b>Mira ergänzt:</b> Sie denkt sich das T zu einem Rechteck 12 · 9 ergänzt und zieht die beiden "
              "leeren Ecken wieder ab – je x breit und 6 hoch, also 2 · x · 6.<br>"
              "<b>Jan zerlegt:</b> Er teilt das T in zwei Rechtecke: oben 3 · 12, unten 6 · (12 − 2x), "
              "weil der Stiel an beiden Seiten um x schmaler ist.<br>"
              "Beide Terme sind gleich: M(x) = J(x) = 108 − 12x.<br>"
              "<i>2 BE je Erklärung &middot; 1 BE passende Markierungen in Skizze und Term</i>", "5"),
        ("4a", "8y − 12y = −4y; −5 + 9 = 4 &nbsp;→&nbsp; <b>−4y + 4</b>", "1"),
        ("4b", "Exponenten malnehmen: 3 · 4 = 12. Der Exponent 12 ist gerade, das Minus fällt weg: "
               "<b>m<sup>12</sup></b>", "2"),
        ("4c", "4 · 3 = 12; u: 1 + 2 = 3; v: 1 + 2 + 1 = 4; w: 2 &nbsp;→&nbsp; "
               "<b>12u<sup>3</sup>v<sup>4</sup>w<sup>2</sup></b>", "2,5"),
        ("4d", "Die Klammer ist 3/8 + 5/8 = 1. "
               "(−4) · (−3) = 12; p: 5 + 3 = 8; q: 1 + 2 + 1 = 4 &nbsp;→&nbsp; "
               "<b>12p<sup>8</sup>q<sup>4</sup></b>", "2,5"),
        ("5", "Zwei Fehler. <b>Erstens:</b> Vor der Klammer steht ein Minus, also müssen <i>beide</i> Glieder "
              "ihr Vorzeichen wechseln – es muss −12x<sup>2</sup>y heißen, nicht +12x<sup>2</sup>y. "
              "<b>Zweitens:</b> 20x<sup>2</sup>y und 8xy<sup>2</sup> sind nicht gleichartig und dürfen nicht "
              "zusammengefasst werden.<br>Richtig: 20x<sup>2</sup>y − 8xy<sup>2</sup> − 12x<sup>2</sup>y = "
              "<b>8x<sup>2</sup>y − 8xy<sup>2</sup></b><br><i>je 1 BE pro markiertem Fehler &middot; "
              "1 BE richtige Beschreibung</i>", "3"),
        ("6", "4 · 0,25 + 13/19 · <b>(</b> 2,75 − 2 3/4 "
              "<b>)</b> · 0,36 = 1 + 13/19 · 0 · 0,36 = <b>1</b><br>"
              "<i>Trick: 2,75 und 2¾ sind dieselbe Zahl, die Klammer wird null.</i>", "1"),
        ("7", "( 2a<sup>3</sup> )<sup>3</sup> · ( ab )<sup>2</sup> = 8a<sup>9</sup> · a<sup>2</sup>b<sup>2</sup> "
              "= <b>8</b>a<sup>11</sup>b<sup>2</sup> &nbsp;→&nbsp; Lücken: <b>3</b>, <b>b</b>, <b>8</b><br>"
              "<i>Häufiger Fehler: 2<sup>3</sup> = 8 wird vergessen und 2 eingetragen.</i>", "2"),
        ("8a", "<b>F(m; n) = m · n</b> &nbsp; (Probe: 3 · 4 = 12 Fliesen)", "1"),
        ("8b", "Quer: in jeder der m Reihen gibt es (n − 1) Stoßkanten → m · (n − 1).<br>"
               "Längs: zwischen den Reihen gibt es (m − 1) Fugen über n Spalten → n · (m − 1).<br>"
               "<b>B(m; n) = m(n − 1) + n(m − 1) = 2mn − m − n</b><br>"
               "Probe mit m = 3, n = 4: 3 · 3 + 4 · 2 = 17 Streifen.<br>"
               "<i>1 BE für eine der beiden Richtungen &middot; 1 BE für den vollständigen Term</i>", "2"),
    ]
    for nr, loesung, be in zeilen:
        t.append(f'<tr><td><b>{nr}</b></td><td>{loesung}</td><td class="p">{be}</td></tr>')
    t.append('<tr><th>Summe</th><th></th><th class="p">30</th></tr></table>')
    t.append('<p style="margin-top:4mm"><b>Notenschlüssel</b> (bayerisches Gymnasium, Richtwert): '
             '1 ab 25,5 BE · 2 ab 21 BE · 3 ab 16,5 BE · 4 ab 12 BE · 5 ab 6 BE.</p>')
    t.append('<p style="font-size:9.4pt;color:#555">Aufbau, Aufgabenarten und Punkteverteilung sind einer '
             'echten Arbeit nachgebildet. Alle Zahlen, Terme und Texte sind neu geschrieben.</p>')
    t.append('</div>')

    t.append("</div></body></html>")
    return "\n".join(t)


ziel = os.path.join(HIER, "k7-schulaufgabe.html")
with open(ziel, "w", encoding="utf-8") as f:
    f.write(blatt())

for nr, p in PUNKTE:
    print(f"  Aufgabe {nr:3s} {p:4} BE")
print(f"\nSumme: {sum(p for _, p in PUNKTE)} BE")
print("geschrieben:", ziel)
if fehler:
    print("\nFEHLER:")
    for e in fehler:
        print(" -", e)
    sys.exit(1)
print("OK")
