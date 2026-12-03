"""Trägt die Ergänzungs-Einheiten von Runde 3 in vtest-1/auswahl.json ein (idempotent). Aufruf: python3 -I auswahl_eintragen.py <schluessel> <id> <lernziel,lernziel> <Begründung>"""
import json, sys
from pathlib import Path
p = Path(__file__).resolve().parents[2] / "vtest-1/auswahl.json"
d = json.loads(p.read_text(encoding="utf-8"))
s, i, lz, b = sys.argv[1], int(sys.argv[2]), sys.argv[3].split(","), sys.argv[4]
d["einheiten"] = [e for e in d["einheiten"] if not (e["schluessel"] == s and e.get("ergaenzung"))]
d["einheiten"].append({"runde": "5", "schluessel": s, "id": i, "verstehen": lz, "begruendung": b, "ergaenzung": True})
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
