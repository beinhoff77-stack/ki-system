"""Gemeinsame Helfer für die Expeditionen Klasse 7 (Zweig helfer-expeditionen-k7a). Bausteine und Rechner wie `_exp8.py`;
nur Klasse und Autor sind anders. Jede Expedition hat ihren eigenen Generator expedition_<name>.py."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _exp8 import B, PI, WURZEL, Fr, auswahl, jw, luecken, zahl, zt  # noqa: E402,F401

AUTOR = 'Claude (Auftrag Expeditionen Klasse 7)'


def schreibe(exp):
    ziel = WURZEL / 'inhalte' / 'expeditionen' / f'{exp["schluessel"]}.json'
    exp = {'schluessel': exp['schluessel'], 'klasse': {'gym_by': 7}, 'titel': exp['titel'], 'autor': AUTOR, **{k: v for k, v in exp.items() if k not in ('schluessel', 'titel')}}
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(json.dumps(exp, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'geschrieben: {ziel.name} ({len(exp["teile"])} Teile)')
