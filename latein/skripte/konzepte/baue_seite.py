"""Baut aus den fuenf Konzeptdateien eine HTML-Seite (ohne Fremdbibliotheken).
Aufruf: python3 -I baue_seite.py <roh-ordner> <uebersicht.html> <ausgabe.html>"""
import sys, re, html, os

ROH, UEB, AUS = sys.argv[1], sys.argv[2], sys.argv[3]
# Reihenfolge der Anzeige (anonym): Nummer -> Datei
FOLGE = [("1", "konzept_D.md"), ("2", "konzept_A.md"), ("3", "konzept_E.md"),
         ("4", "konzept_B.md"), ("5", "konzept_C.md")]
NAMEN = {"1": "Forum", "2": "Das gläserne Getriebe", "3": "Die falsche Premiere",
         "4": "Die Officina", "5": "Clavis"}


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    return t


def vorbereiten_e(text):
    """Konzept 3 kommt ohne Markdown-Zeichen: Ueberschriften und Skizzen kennzeichnen."""
    aus, im_bild = [], False
    for z in text.split("\n"):
        ist_bild = z.startswith("+") or z.startswith("|")
        if ist_bild and not im_bild:
            aus.append("```"); im_bild = True
        if not ist_bild and im_bild:
            aus.append("```"); im_bild = False
        if re.match(r"^\d{1,2}\. \S", z) and len(z) < 60 and not z.rstrip().endswith("."):
            aus.append("## " + z)
        elif re.match(r"^[AB]\. „", z):
            aus.append("### " + z)
        elif re.match(r"^Bild \d", z) or re.match(r"^Tag \d+\. ", z):
            m = re.match(r"^(Bild \d[^\n]*|Tag \d+\.)(.*)$", z)
            aus.append("**" + m.group(1) + "**" + m.group(2))
        elif re.match(r"^\d{1,2}\. \S", z):
            m = re.match(r"^(\d{1,2}\. [^.]+\.)(.*)$", z)
            aus.append("**" + m.group(1) + "**" + m.group(2) if m else z)
        else:
            aus.append(z)
    if im_bild:
        aus.append("```")
    return "\n".join(aus)


def md(text, nr):
    zeilen = text.split("\n")
    out, i, n = [], 0, len(zeilen)
    liste = None  # 'ul' oder 'ol'

    def liste_zu():
        nonlocal liste
        if liste:
            out.append("</%s>" % liste); liste = None

    absatz = []

    def absatz_zu():
        if absatz:
            out.append("<p>" + inline(" ".join(absatz)) + "</p>"); absatz.clear()

    while i < n:
        z = zeilen[i]
        s = z.strip()
        if s.startswith("```"):
            absatz_zu(); liste_zu()
            block = []
            i += 1
            while i < n and not zeilen[i].strip().startswith("```"):
                block.append(zeilen[i]); i += 1
            i += 1
            out.append('<div class="skizze"><pre>' + html.escape("\n".join(block), quote=False) + "</pre></div>")
            continue
        if not s:
            absatz_zu(); liste_zu(); i += 1; continue
        if re.match(r"^-{3,}$", s):
            absatz_zu(); liste_zu(); i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            absatz_zu(); liste_zu()
            tiefe = len(m.group(1))
            if tiefe == 1:
                i += 1; continue  # Titel setzt die Seite selbst
            tag = "h3" if tiefe == 2 else "h4"
            out.append("<%s>%s</%s>" % (tag, inline(m.group(2)), tag))
            i += 1; continue
        if s.startswith(">"):
            absatz_zu(); liste_zu()
            block = []
            while i < n and zeilen[i].strip().startswith(">"):
                block.append(zeilen[i].strip()[1:].strip()); i += 1
            teile, akt = [], []
            for b in block:
                if b:
                    akt.append(b)
                elif akt:
                    teile.append(" ".join(akt)); akt = []
            if akt:
                teile.append(" ".join(akt))
            out.append("<blockquote>" + "".join("<p>%s</p>" % inline(t) for t in teile) + "</blockquote>")
            continue
        m = re.match(r"^\s*([-*•]|\d{1,2}\.)\s+(.*)$", z)
        if m and not re.match(r"^\*\*\d", s):
            absatz_zu()
            art = "ol" if m.group(1)[0].isdigit() else "ul"
            if liste != art:
                liste_zu(); out.append("<%s>" % art); liste = art
            punkt = [m.group(2)]
            i += 1
            while i < n and zeilen[i].strip() and re.match(r"^\s{2,}\S", zeilen[i]) \
                    and not re.match(r"^\s*([-*•]|\d{1,2}\.)\s+", zeilen[i]) \
                    and not zeilen[i].strip().startswith("```"):
                punkt.append(zeilen[i].strip()); i += 1
            out.append("<li>" + inline(" ".join(punkt)) + "</li>")
            # eingerueckte Unterpunkte bleiben einfache Punkte derselben Liste
            continue
        liste_zu()
        absatz.append(s)
        i += 1
    absatz_zu(); liste_zu()
    return "\n".join(out)


teile = []
for nr, datei in FOLGE:
    text = open(os.path.join(ROH, datei), encoding="utf-8").read()
    if datei == "konzept_E.md":
        text = vorbereiten_e(text)
    woerter = len(text.split())
    koerper = md(text, nr)
    teile.append(
        '<section class="konzept k%s" id="konzept-%s">\n'
        '<header class="kkopf"><span class="knr">Konzept %s</span><h2>%s</h2>'
        '<p class="kmeta">Volltext, etwa %s Wörter</p></header>\n%s\n'
        '<p class="hoch"><a href="#vergleich">Zurück zum Vergleich</a></p></section>'
        % (nr, nr, nr, html.escape(NAMEN[nr]), f"{round(woerter, -2):,}".replace(",", "."), koerper))

seite = open(UEB, encoding="utf-8").read().replace("<!--KONZEPTE-->", "\n".join(teile))
open(AUS, "w", encoding="utf-8").write(seite)
print(len(seite), "Zeichen")
