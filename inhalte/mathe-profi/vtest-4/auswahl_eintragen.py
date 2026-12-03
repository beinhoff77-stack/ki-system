"""Trägt die Einheiten der Runde 4 in vtest-1/auswahl.json ein (idempotent). Aufruf: python3 -I auswahl_eintragen.py <schluessel> <id> <lernziel,lernziel> <Begründung>
Legt beim ersten Aufruf auch die Runde „4“ (VT4, Ordner vtest-4) an."""
import json
import sys
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "vtest-1/auswahl.json"
d = json.loads(p.read_text(encoding="utf-8"))
d["runden"].setdefault("4", {"kuerzel": "VT4", "ordner": "inhalte/mathe-profi/vtest-4", "block": 5})
s, i, lz, b = sys.argv[1], int(sys.argv[2]), sys.argv[3].split(","), sys.argv[4]
d["einheiten"] = [e for e in d["einheiten"] if not (e["schluessel"] == s and str(e.get("runde")) == "4")]
d["einheiten"].append({"runde": "4", "schluessel": s, "id": i, "verstehen": lz, "begruendung": b, "ergaenzung": True})
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
