"""Hilfsskript zur Lesepruefung Bestand 2 (Kind 2; H bis 170, W bis 230 Zeichen): gibt fuer ein Thema die Erklaerung (e)
oder die Aufgaben je Geruest (t) als Text aus. Nur lesend.
Aufruf (aus dem Repo-Wurzelordner):
    python3 -I inhalte/mathe-profi/lesepruefung-bestand-2-dump.py terme.bruchterme t
Geruest = Aufgabentext + Antwortoptionen + Schablone, alle Ziffernfolgen durch # ersetzt.
"""
import json, re, sys, os

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "themen") + os.sep


def flat(x):
    if isinstance(x, str):
        return x
    if isinstance(x, list):
        return " / ".join(flat(i) for i in x)
    if isinstance(x, dict):
        return "{" + ", ".join(f"{k}:{flat(v)}" for k, v in x.items()) + "}"
    return str(x)


def erkl(t):
    d = json.load(open(BASE + t + ".json"))
    out = ["ZIEL: " + d["inhalt"]["ziel"], "MERKE: " + flat(d["inhalt"]["merke"])]
    for e in d["inhalt"]["etappen"]:
        out.append(f"## ETAPPE {e['lernziel']} | {e.get('titel')}")
        out.append("REGEL: " + e.get("regel", ""))
        out.append("EINSTIEG: " + e.get("einstieg", ""))
        for s in e.get("schritte", []):
            out.append("  SCHRITT: " + s["text"] + ("  [bild]" if "bild" in s else ""))
        out.append("FEHLER: " + e.get("fehler", ""))
        out.append("WOERTER: " + flat(e.get("woerter", [])))
        b = e.get("bild")
        if b:
            out.append("BILD: " + (b.get("typ", "?") if isinstance(b, dict) else str(b)))
    return "\n".join(out)


def tasks(t):
    d = json.load(open(BASE + t + ".json"))
    sk = {}
    for i, a in enumerate(d["aufgaben"]):
        f = a["f"]
        key = re.sub(r"\d+", "#", f["text"] + "|" + flat(a.get("a", "")) + "|" + flat(f.get("schablone", "")))
        if key in sk:
            sk[key][0] += 1
        else:
            sk[key] = [1, i]
    out, cur = [], None
    for key, (n, i) in sorted(sk.items(), key=lambda kv: kv[1][1]):
        a = d["aufgaben"][i]
        f = a["f"]
        if a["l"] != cur:
            cur = a["l"]
            out.append(f"\n=== {cur}")
        s = f"[{i}|{a['p'][:3]}|s{a['s']}|{a['y']}|x{n}] {f['text']}"
        if "schablone" in f:
            s += " SCHAB:" + flat(f["schablone"])
        if "hinweis" in f:
            s += " HINW:" + flat(f["hinweis"])
        if "grafik" in f:
            s += " GRAFIK:" + flat(f["grafik"])[:150]
        if "a" in a:
            s += " OPT:" + flat(a["a"])
        s += " || ANTW:" + flat(a["o"])
        if "h" in a:
            s += " ||H:" + a["h"][:170]
        s += " ||W:" + a["w"][:230]
        out.append(s)
    return "\n".join(out), len(sk)


if __name__ == "__main__":
    thema, was = sys.argv[1], sys.argv[2]
    if was == "e":
        print(erkl(thema))
    else:
        text, n = tasks(thema)
        print(text)
        print("#GERUESTE", n)
