"""Trägt die Einheiten der Runde 9 in vtest-1/auswahl.json ein (idempotent). Aufruf: python3 -I auswahl_eintragen.py
Legt die Runde „9“ (VT9, Ordner vtest-9, Block 10) und drei Ergänzungs-Einheiten an. funktionen.gebrochen steht nicht in rollend-einheiten.json und trägt deshalb „plan_zusatz“."""
import json
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "vtest-1/auswahl.json"
d = json.loads(p.read_text(encoding="utf-8"))
d["runden"]["9"] = {"kuerzel": "VT9", "ordner": "inhalte/mathe-profi/vtest-9", "block": 10}
LZ = {
    "gleichungen.lgs2": ("pruefen grafisch einsetzen gleichsetzen addition verfahren loesbarkeit loesung_parameter sachaufgabe".split(), 22, None),
    "messen.kreisberechnung": ("umfang flaeche exakt verstehen sektor zusammengesetzt".split(), 29, None),
    "funktionen.gebrochen": ("definitionsmenge asymptoten achsenpunkte parameter beurteilen".split(), None,
                             {"id": None, "lz": "definitionsmenge asymptoten achsenpunkte parameter beurteilen".split(), "tf": "definitionsmenge asymptoten achsenpunkte parameter beurteilen".split(), "lernbereich": "M8 3 Elementare gebrochen-rationale Funktionen"}),
}
d["einheiten"] = [e for e in d["einheiten"] if str(e.get("runde")) != "9"]
for s, (lz, i, pz) in LZ.items():
    e = {"runde": "9", "schluessel": s, "id": i, "verstehen": lz,
         "begruendung": "Runde 9 (Klasse 8): alle Etappen der Einheit, keine frühere Runde hat Verstehens-Aufgaben dazu.", "ergaenzung": True}
    if pz: e["plan_zusatz"] = pz
    d["einheiten"].append(e)
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
