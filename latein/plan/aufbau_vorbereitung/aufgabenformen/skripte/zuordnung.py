# -*- coding: utf-8 -*-
"""Ordnet die 886 Buch-Uebungen und die 496 Kann-Ziele (+67 Wortschatz-Ziele) den App-Aufgabenformen zu.
Aufruf: python3 -I zuordnung.py   (liest nur; schreibt ../zuordnung.json und ../zuordnung_tabellen.json)
Trennung: GEZAEHLT = aus den Daten; URTEIL = Regeln dieses Skripts (Schluesselwoerter) und die Einstufung der Formen.
Nur Standardbibliothek."""
import collections
import json
import re
import sys

B = "/home/claude/latein/bestand/"
OUT = "/home/claude/latein/plan/aufbau_vorbereitung/aufgabenformen/"

# ---------------------------------------------------------------- Formen (URTEIL, siehe katalog.md)
FORMEN = {
    "A01": ("Auswahl (eine richtige)", "S"),
    "A02": ("Auswahl (mehrere richtige)", "S"),
    "A03": ("Zuordnen (Paare, Gruppen, Bild)", "S"),
    "A04": ("Reihenfolge", "S"),
    "A05": ("Lückentext mit Auswahl", "S"),
    "A06": ("Form bestimmen (antippen)", "S"),
    "A07": ("Form tippen (genau eine Lösung)", "S"),
    "A08": ("Satzglieder/Wörter im lateinischen Satz markieren", "S"),
    "A09": ("Übersetzung aus deutschen Bausteinen (mit Störbausteinen)", "S+"),
    "A10": ("Wort-für-Wort-Gitter", "S"),
    "A11": ("Kurze freie Eingabe, geschlossene Lösungsmenge", "S+"),
    "A12": ("Freie Übersetzung eines Satzes", "K"),
    "A13": ("Freie Übersetzung eines Textes", "K"),
    "A14": ("Freie Erklärung/Begründung", "K"),
    "A15": ("Fragen zum Text, geschlossen (ankreuzen, Textstelle antippen, ordnen)", "S"),
    "A16": ("Fragen zum Text, frei beantworten", "K"),
    "A17": ("Übersetzung korrigieren (Fehler antippen, Ersatz wählen)", "S"),
    "A18": ("Lateinischen Satz aus Wortbausteinen bauen", "S+"),
    "A19": ("Karteikarte aufdecken + Selbsteinschätzung", "S"),
    "A20": ("Außerhalb der App (Recherche, Gruppe, mündlich, Basteln)", "N"),
}
# Nächstbeste S/S+-Form, wenn die Hauptform K ist (misst weniger, aber ohne Sprachmodell)
ERSATZ = {"A12": "A09", "A13": "A09", "A14": "A15", "A16": "A15"}

RANG = {"S": 0, "S+": 1, "K": 2}

# ---------------------------------------------------------------- Aktionen aus der Loesungsart (URTEIL)
AKT = [  # (Aktion, Regex auf das Teilstueck, Reihenfolge wichtig: erster Treffer)
    ("EXT", r"recherch|nachschlag|gruppen|präsent|mündlich|spiel|rollen|szenisch|plakat|gestalt|planen|partnerarbeit|karte lesen|^lesen|zusammenstell|zusammentrag|auswerten|produkt|kreativ|^sammeln|^sammeln$"),
    ("KORR", r"korrigier|berichtig|überprüf"),
    ("UEBL", r"hinübersetz|ins lateinische"),
    ("UEB", r"übersetz"),
    ("BEST", r"bestimm|unterscheid"),
    ("ERG", r"ergänz|lückentext|lückensätze"),
    ("FORM", r"form bilden|formen bilden|^bilden|umform|ersetz|umschreib|stammform|\bbilden\b|sätze bilden|berechn|rechnen"),
    ("ZUORD", r"zuordn|paarbild|kombinier|zerleg|außenseiter"),
    ("ORDN", r"ordnen|sortier"),
    ("AUSW", r"auswähl"),
    ("MARK", r"heraussuch|markier|suchen|belegen"),
    ("ERSCH", r"erschließ"),
    ("VERM", r"vermut"),
    ("FREI", r"frei schreib|schreiben|formulier|kreativ"),
    ("NENN", r"nennen|antworten|beantworten|angeben"),
    ("ERKL", r"erklär|begründ|erläuter|vergleich|beschreib|deut|urteil|stellungnahme|analysier|zusammenfass|herausarbeit|reflektier|anwenden|zeigen|bildanalyse|textdeutung|gliedern|methode"),
    ("EXT", r"sammeln|planen|karte"),
]


def aktionen(loesungsart):
    s = loesungsart.lower()
    # Klammerzusaetze behalten, aber Teile an / + , ; trennen
    teile = [t.strip() for t in re.split(r"\s*[/+;]\s*|,\s*", s) if t.strip()]
    out = []
    for t in teile:
        for a, rx in AKT:
            if re.search(rx, t):
                out.append((a, t))
                break
    # Reihenfolge behalten, Dopplungen gleicher Aktion zusammenfassen
    res, seen = [], set()
    for a, t in out:
        if a not in seen:
            seen.add(a)
            res.append((a, t))
    return res


def klausel(taet, rx):
    """Der Teil der Taetigkeit, in dem die Aktion vorkommt (an ';' und '(a)' getrennt)."""
    cl = [c for c in re.split(r";|\([a-h]\)|\b[a-h]\)\s", taet) if c and c.strip()]
    for c in cl:
        if re.search(rx, c, re.I):
            return c
    return taet


RX_TEXT = r"Text|Geschichte|Fabel|Erzählung|Abschnitt|Absatz|Gespräch|Dialog|Brief|Lesestück|Bericht|Rede|Zeilen|Z\.\s?\d|Szene|Mythos|Anekdote"
RX_SATZ = r"Satz|Sätze|Sentenz|Sprüche|Sprichwört|Orakel|Zitat|Gedanken|Befehle|Aussagen|Wünsche|Inschrift|Schlagzeil|Werbesprüche|Fragen|Überschrift|Beispiele|Aufschrift|Slogan"
RX_WORT = r"Wort|Wörter|Formen|Form\b|Wendung|Ausdrück|Vokabel|Verben|Partizip|Fremdwörter|Bedeutung|Stammform|Substantiv|Adjektiv|Namen|Zahlen|Endung|Pronomen|Zahlzeichen|Präposition|Ablativ|Dativ|Genitiv|Akkusativ"


def teil_zu_form(akt, stueck, taet):
    """Gibt (Form, Begruendung, Zusatz) zurueck."""
    T = taet
    if akt == "EXT":
        if re.search(r"sammeln", stueck) and re.search(r"Wörter|Wortschatz|Vokabel", T):
            return "A11", "Wörter sammeln: Prüfung gegen Liste der Wortschatz-Lemmata (offen, daher S+)"
        return "A20", "Recherche/Gruppe/mündlich/Basteln: nicht sinnvoll in der App prüfbar"
    if akt == "KORR":
        return "A17", "fehlerhafte Übersetzung vorgeben, Fehler antippen und Ersatz wählen"
    if akt in ("UEB", "UEBL"):
        c = klausel(T, r"übersetz")
        ins_lat = akt == "UEBL" or bool(re.search(r"ins Lateinische|Hinübersetz", T))
        text = bool(re.search(RX_TEXT, c))
        satz = bool(re.search(RX_SATZ, c))
        wort = bool(re.search(RX_WORT, c))
        if ins_lat:
            if wort and not satz and not text:
                return "A07", "Einzelwort/Form ins Lateinische: tippen, genau eine Lösung"
            return "A12", "Übersetzung ins Lateinische (frei): Sprachmodell; Ersatz A18"
        if text and not wort:
            return "A13", "zusammenhängender Text: freie Übersetzung"
        if satz or (not wort and not text):
            return "A12", "Satz(e) ins Deutsche: freie Übersetzung"
        if wort and not satz:
            return "A11", "Wörter/Formen deutsch wiedergeben: Prüfung gegen Buchbedeutungen"
        if text:
            return "A13", "Text: freie Übersetzung"
        return "A12", "Satz(e): freie Übersetzung"
    if akt == "BEST":
        c = klausel(T, r"bestimm|unterscheid")
        if re.search(r"Satzglied|Subjekt|Prädikat|Objekt|Funktion|Bezugswort|Konstruktion|Abl\. abs|PC\b|AcI|Satzgliedfunktion|Sinnrichtung|Zeitverhältnis", c):
            return "A08", "Funktion/Konstruktion im lateinischen Satz markieren bzw. wählen"
        if re.search(r"Stammform", c):
            return "A07", "Stammformen angeben: tippen"
        return "A06", "Kasus/Numerus/Genus bzw. Person/Tempus/Modus antippen"
    if akt == "AUSW":
        if re.search(r"alle|Wörter|Aussagen|Personen|Orte|mehrere|Liste|Ablative|Dative|Formen|Genitive", T):
            return "A02", "Mehrfachauswahl"
        return "A01", "Einfachauswahl"
    if akt == "ZUORD":
        if re.search(r"Bild|Karte|Plan|Zeitstrahl|Gebäude|Fresko|Foto", T):
            return "A03", "Zuordnen (mit Bild/Karte/Zeitstrahl hinterlegt)"
        return "A03", "Zuordnen"
    if akt == "ORDN":
        if re.search(r"Reihenfolge|Zeitstrahl|chronolog|Abfolge|Zeitlich", T):
            return "A04", "Reihenfolge"
        return "A03", "in Gruppen sortieren (Zuordnen)"
    if akt == "ERG":
        if re.search(r"Vokale|Endung|Formen|Verben|Imperative|Substantiv", T) and not re.search(r"Kasten|aus der Liste|Auswahl", T):
            return "A07", "Lücke tippen, genau eine Lösung"
        return "A05", "Lückentext mit Auswahl (Kasten)"
    if akt == "FORM":
        if re.search(r"Fragen bilden|Relativsätze|Sätze bilden|Befehle|AcI-Kombinationen|Satz aus|Werbesprüche|Kombinationen", T):
            return "A18", "lateinische Sätze aus Wortbausteinen bauen (mehrere Reihenfolgen erlaubt)"
        if re.search(r"berechn|Zeitstrahl", T):
            return "A07", "Zahl tippen"
        return "A07", "Form bilden: tippen, genau eine Lösung (Längenzeichen tippt das Kind nicht)"
    if akt == "MARK":
        return "A08", "Wörter/Textstellen im lateinischen Text markieren"
    if akt == "ERSCH":
        if re.search(r"Fremdwörter|Bedeutung|Wörter|Vokabel", T):
            return "A11", "Bedeutung erschließen: Prüfung gegen hinterlegte Bedeutungen"
        return "A14", "Erschließen mit freier Begründung"
    if akt == "VERM":
        return "A20", "Vermutung ohne Soll-Lösung (Gesprächsanlass)"
    if akt == "FREI":
        if re.search(r"Wörter|Wort\b|Wortfamilie|Sachfeld|Antonym|Gegensatz|bedeutungsähnlich|Lernform|Wendung|kurz|Stichwort", T) and not re.search(r"Geschichte|Sätze|Werbe|Text", T):
            return "A11", "Wörter nennen: Prüfung gegen Liste (Wortschatz/Wortfamilie)"
        return "A14", "freies Schreiben (Sätze/Geschichte): Sprachmodell"
    if akt == "NENN":
        return "A11", "kurzes Nennen: Prüfung gegen hinterlegte Lösungsmenge"
    if akt == "ERKL":
        if re.search(r"Fremdwört|Lehnwört|Ursprung|zurückführ|Wortfamilie|Wortbildung|Komposita", T):
            return "A11", "Fremdwort/Wortfamilie: lateinisches Ausgangswort nennen oder zuordnen (Brücke frei erklären wäre K)"
        if re.search(r"Stellungnahme|Urteil|beurteil|Wirkung|Meinung", T):
            return "A14", "Meinung/Wirkung begründen: freie Begründung"
        return "A14", "Erklären/Begründen: frei"
    return "A20", "nicht zugeordnet"


def ziel_ersatz(form):
    return ERSATZ.get(form)


def main():
    uebungen = json.load(open(B + "uebungen.json"))
    lern = json.load(open(B + "lernziele.json"))
    zuo = json.load(open(B + "uebung_ziel_zuordnung.json"))["zuordnungen"]
    ziel_von_uebung = {}
    for z in zuo:
        ids = list(z.get("ziele_zugeordnet", [])) + list(z.get("ergaenzte_ziele", []))
        for e in z.get("entfernte_ziele", []) or []:
            if e in ids:
                ids.remove(e)
        ziel_von_uebung[z["uebung_id"]] = (ids, z.get("wortschatz_bereich"), z.get("sicherheit"))

    res = []
    ohne_aktion = []
    for u in uebungen:
        T = u["taetigkeit"]
        acts = aktionen(u["loesungsart"])
        if not acts:
            ohne_aktion.append(u["id"])
            acts = [("ERKL", "")]
        teile = []
        for a, stueck in acts:
            f, why = teil_zu_form(a, stueck, T)
            kl = FORMEN[f][1]
            teile.append(dict(aktion=a, form=f, klasse=kl, begruendung=why, ersatz_form=ziel_ersatz(f)))
        # Gesamtklasse: schwerste Klasse der nicht-externen Teile
        app = [t for t in teile if t["klasse"] != "N"]
        if not app:
            kl = "N"
            ersatz_kl = "N"
        else:
            kl = max((t["klasse"] for t in app), key=lambda k: RANG[k])
            ek = []
            for t in app:
                ek.append(FORMEN[t["ersatz_form"]][1] if t["ersatz_form"] else t["klasse"])
            ersatz_kl = max(ek, key=lambda k: RANG[k])
        r = dict(id=u["id"], band=u["band"], lektion=u.get("lektion"), art=u["art"], seite=u.get("seite"),
                 loesungsart=u["loesungsart"], taetigkeit=T, teile=teile, klasse=kl, klasse_mit_ersatz=ersatz_kl,
                 ziele=ziel_von_uebung.get(u["id"], ([], None, None))[0])
        res.append(r)

    # ---------------- Zaehlung
    def zaehle(rows):
        c = collections.Counter(r["klasse"] for r in rows)
        n = len(rows)
        return dict(n=n, S=c["S"], Sp=c["S+"], K=c["K"], N=c["N"])

    def zaehle_teile(rows):
        c = collections.Counter(t["klasse"] for r in rows for t in r["teile"])
        return dict(teile=sum(c.values()), S=c["S"], Sp=c["S+"], K=c["K"], N=c["N"])

    z_gesamt = zaehle(res)
    z_teile = zaehle_teile(res)
    z_band = {b: zaehle([r for r in res if r["band"] == b]) for b in (1, 2, 3)}
    z_band_art = {b: {a: zaehle([r for r in res if r["band"] == b and r["art"] == a])
                      for a in ("lektionsuebung", "zwischen_uebung", "sach_oder_textaufgabe")} for b in (1, 2, 3)}
    z_lek = {}
    for r in res:
        if r["art"] == "lektionsuebung":
            z_lek.setdefault((r["band"], r["lektion"]), []).append(r)
    z_lek = {f"B{b}-L{l:02d}": zaehle(v) for (b, l), v in sorted(z_lek.items())}
    z_zw = {}
    for r in res:
        if r["art"] != "lektionsuebung":
            m = re.match(r"U-B(\d)-(Z[\d-]+)-", r["id"])
            z_zw.setdefault(f"B{m.group(1)}-{m.group(2)}", []).append(r)
    z_zw = {k: zaehle(v) for k, v in sorted(z_zw.items(), key=lambda kv: (kv[0][:2], int(re.findall(r"\d+", kv[0])[1])))}
    z_ersatz = dict(
        S=sum(1 for r in res if r["klasse_mit_ersatz"] == "S"), Sp=sum(1 for r in res if r["klasse_mit_ersatz"] == "S+"),
        K=sum(1 for r in res if r["klasse_mit_ersatz"] == "K"), N=sum(1 for r in res if r["klasse_mit_ersatz"] == "N"))
    formen_haeufig = collections.Counter(t["form"] for r in res for t in r["teile"])

    # ---------------- Ziele
    kann = [e for e in lern if e["typ"] == "kann"]
    wort = [e for e in lern if e["typ"] == "wortschatz"]
    schritte = {e["id"]: e for e in lern if e["typ"] == "schritt"}
    ueb_by_id = {r["id"]: r for r in res}
    ziel_ueb = collections.defaultdict(list)
    for r in res:
        for z in r["ziele"]:
            ziel_ueb[z].append(r["id"])
    # Wortschatzbereiche
    for u_id, (ids, wb, sich) in ziel_von_uebung.items():
        if wb:
            band = int(re.match(r"U-B(\d)", u_id).group(1))
            for w in wort:
                if w["band"] == band and wb[0] <= w["lektion"] <= wb[1]:
                    ziel_ueb[w["id"]].append(u_id)

    # NUR K: Das Ziel verlangt ausdruecklich freie/sinngemaesse deutsche Wiedergabe ohne geschlossene Loesungsmenge
    RX_NURK = re.compile(r"frei übersetzen|erweiterte Gerundium frei|sinngemäß|freier mit", re.I)
    zlist = []
    for e in kann:
        art = e["art"]
        sch = e.get("art_des_schritts") or ""
        txt = e["text"]
        kind = "satz" if sch in ("satzlehre",) else "form" if sch == "formenlehre" else None
        if kind is None:  # wiederholung, uebersicht, leer: nach Wortlaut
            kind = "satz" if re.search(r"Satz|Sätze|Konstruktion|Abl\. abs|PC|AcI|Nebensatz|Relativ|cum|ut|nē|Gerund|Subjunktion", txt) else "form"
        if art == "erkennen":
            if kind == "satz":
                prim, zus = "A08", ["A01", "A02"]
                grund = "Konstruktion/Satzglied im lateinischen Satz markieren oder aus Lesarten wählen"
            else:
                prim, zus = "A06", ["A03", "A01"]
                grund = "Form antippen; mehrdeutige Endungen über Auswahl der passenden Lesart im Satz"
            k_noetig = "nein"
            kl = "S"
        elif art == "bilden":
            if kind == "satz":
                if re.search(r"deutsch", txt):
                    prim, zus = "A09", ["A18", "A05"]
                    grund = "deutsche Wiedergabe aus Bausteinen setzen (frei formulieren wäre K)"
                    kl, k_noetig = "S+", "teilweise"
                else:
                    prim, zus = "A18", ["A05", "A04"]
                    grund = "lateinischen Satz/Nebensatz aus Wortbausteinen bauen oder Lücke füllen"
                    kl, k_noetig = "S+", "nein"
            else:
                prim, zus = "A07", ["A05", "A03"]
                grund = "Form tippen (genau eine Lösung), vorher Lücke mit Auswahl"
                kl, k_noetig = "S", "nein"
        else:  # uebersetzen
            if kind == "satz":
                prim, zus = "A09", ["A10", "A01", "A17"]
                grund = "deutsche Wiedergabe der Konstruktion aus Bausteinen setzen (Entscheidung messbar, Formulierung nur eingeschränkt)"
                kl, k_noetig = "S+", "teilweise"
            else:
                prim, zus = "A11", ["A01", "A03", "A10"]
                grund = "deutsche Wiedergabe der Form: kurze Eingabe gegen hinterlegte Wiedergaben oder Auswahl"
                kl, k_noetig = "S+", "nein"
        if art == "uebersetzen" and RX_NURK.search(txt):
            k_noetig = "nur K"
            grund += " | Ziel verlangt freie/sinngemäße Formulierung ohne feste Lösungsmenge"
        bu = ziel_ueb.get(e["id"], [])
        bk = collections.Counter(ueb_by_id[b]["klasse"] for b in bu)
        # beste S-Form im Buch? (Uebung, deren ALLE app-Teile S/S+ sind)
        s_im_buch = [b for b in bu if ueb_by_id[b]["klasse"] in ("S", "S+")]
        zlist.append(dict(id=e["id"], band=e["band"], lektion=e["lektion"], art=art, schritt_art=sch, text=txt,
                          schritt_id=e["schritt_id"], form_primaer=prim, formen_zusatz=zus, klasse_system=kl,
                          k_noetig=k_noetig, begruendung=grund, buch_uebungen=len(bu),
                          buch_klassen=dict(bk), buch_s_uebungen=len(s_im_buch)))
    wlist = []
    for w in wort:
        bu = ziel_ueb.get(w["id"], [])
        wlist.append(dict(id=w["id"], band=w["band"], lektion=w["lektion"], text=w["text"], form_primaer="A19",
                          formen_zusatz=["A11", "A01", "A03", "A07", "A09"], klasse_system="S/S+", k_noetig="nein",
                          buch_uebungen=len(bu)))

    def zz(rows):
        c = collections.Counter(r["k_noetig"] for r in rows)
        k = collections.Counter(r["klasse_system"] for r in rows)
        return dict(n=len(rows), k_nein=c["nein"], k_teilweise=c["teilweise"], k_nur=c["nur K"], S=k["S"], Sp=k["S+"])

    z_ziel = {a: zz([z for z in zlist if z["art"] == a]) for a in ("erkennen", "bilden", "uebersetzen")}
    z_ziel["gesamt"] = zz(zlist)
    z_ziel_band = {b: zz([z for z in zlist if z["band"] == b]) for b in (1, 2, 3)}
    nur_k = [z for z in zlist if z["k_noetig"] == "nur K"]
    # Ziele, deren Buchuebungen ALLE K sind (oder gar keine)
    nur_k_im_buch = [z["id"] for z in zlist if z["buch_uebungen"] > 0 and z["buch_s_uebungen"] == 0]
    ohne_ueb = [z["id"] for z in zlist if z["buch_uebungen"] == 0]

    zus = json.load(open(B + "zusatzziele.json"))
    ZF = {"FW": (["A03", "A01", "A11"], "S/S+"), "WA": (["A01", "A03", "A06"], "S"), "WB": (["A03", "A08", "A07", "A11"], "S/S+"),
          "RW": (["A03", "A01", "A09", "A11"], "S/S+"), "IN": (["A07", "A01", "A03"], "S")}
    zusl = [dict(kuerzel=e["kuerzel"], bezeichnung=e["bezeichnung"], kennung=e["kennung"], formen=ZF[e["kuerzel"]][0],
                 klasse=ZF[e["kuerzel"]][1], k_noetig="nein") for e in zus["aufgenommen"]]
    out = dict(
        meta=dict(stand="13.12.2026", skript="skripte/zuordnung.py",
                  quelle="bestand/uebungen.json (886), lernziele.json (496 Kann, 67 Wortschatz), uebung_ziel_zuordnung.json (Fassung 2)",
                  hinweis=("GEZAEHLT: Zahlen je Klasse (aus den Zuordnungsergebnissen). URTEIL: Regeln (Schluesselwoerter) und Einstufung der "
                           "Formen. Klasse einer Uebung = schwerste Klasse ihrer Teile; N = nicht in der App pruefbar (Recherche, Gruppe, muendlich)."),
                  ohne_erkannte_aktion=ohne_aktion),
        formen={k: dict(name=v[0], klasse=v[1]) for k, v in FORMEN.items()},
        ersatz_formen=ERSATZ,
        zaehlung=dict(uebungen_gesamt=z_gesamt, teile_gesamt=z_teile, je_band=z_band, je_band_und_art=z_band_art,
                      je_lektion=z_lek, je_zwischenabschnitt=z_zw, mit_ersatz=z_ersatz,
                      haeufigkeit_formen=dict(formen_haeufig.most_common()),
                      ziele=z_ziel, ziele_je_band=z_ziel_band, wortschatz_ziele=len(wlist)),
        nur_k_ziele=[dict(id=z["id"], art=z["art"], text=z["text"]) for z in nur_k],
        ziele_nur_k_uebungen_im_buch=nur_k_im_buch,
        ziele_ohne_buchuebung=ohne_ueb,
        zusatzziele=zusl, uebungen=res, kann_ziele=zlist, wortschatz_ziele=wlist)
    json.dump(out, open(OUT + "zuordnung.json", "w"), ensure_ascii=False, indent=1)
    print("Uebungen", z_gesamt, "Teile", z_teile)
    print("Band", z_band)
    print("mit Ersatz", z_ersatz)
    print("Ziele", z_ziel)
    print("nur K", len(nur_k), "nur_k_im_buch", len(nur_k_im_buch), "ohne Uebung", len(ohne_ueb), "ohne aktion", len(ohne_aktion))
    print(formen_haeufig.most_common())


if __name__ == "__main__":
    main()
