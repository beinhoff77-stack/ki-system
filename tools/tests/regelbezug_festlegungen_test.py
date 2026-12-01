"""Test für die redaktionellen Festlegungen in tools/regelbezug_lernkarten.py (inhalte/plan/regelbezug-festlegungen.json).

Prüft: (1) die Datei ist gültig; (2) jede festgelegte Karte steht mit quelle „redaktion“ in der erzeugten Datei, „keine Regel“ mit regel null und keine_regel;
(3) ALLE anderen Karten sind byte-gleich zum Lauf ohne Festlegungen, und jede festgelegte Karte war ohne Festlegung „offen“; (4) eine Festlegung überschreibt nie
eine Zuordnung aus Aufgaben oder Thema; (5) ungültige Festlegungen brechen ab; (6) die Datei im Repo entspricht dem Stand (--pruefen).
Aufruf: python3 -I tools/tests/regelbezug_festlegungen_test.py   (endet mit OK)
"""
import copy
import io
import json
import subprocess
import sys
from contextlib import redirect_stderr
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import regelbezug_lernkarten as L  # noqa: E402

FEST = json.loads((WURZEL / 'inhalte/plan/regelbezug-festlegungen.json').read_text(encoding='utf-8'))
paare = [(t, l) for t, v in FEST.items() if not t.startswith('_') for l in v]
assert paare, 'keine Festlegungen'

ohne, _, _ = L.bauen({})
mit, zahlen, _ = L.bauen(None)
assert mit == L.bauen(FEST)[0]

# (2) festgelegte Karten
for t, l in paare:
    e, f = mit['themen'][t]['lernkarten'][l], FEST[t][l]
    assert e['quelle'] == 'redaktion' and e['regel'] == f['regel'] and e['weitere'] == (f.get('weitere') or []) and e['begruendung'] == f['begruendung'].strip(), (t, l, e)
    assert bool(e.get('keine_regel')) == (f['regel'] is None), (t, l, e)
    assert not any(r['thema'] == t and r['lernkarte'] == l for r in mit['redaktion']), (t, l, 'noch in redaktion')

# (3) alles andere unverändert
fest = set(paare)
andere = 0
for t, v in ohne['themen'].items():
    assert v['klasse_gym_by'] == mit['themen'][t]['klasse_gym_by'] and v['thema_id'] == mit['themen'][t]['thema_id']
    for l, e in v['lernkarten'].items():
        if (t, l) in fest:
            assert e['quelle'] == 'offen', (t, l, 'Festlegung auf eine Karte, die schon eine Regel hat', e)
        else:
            assert mit['themen'][t]['lernkarten'][l] == e, (t, l)
            andere += 1
assert [r for r in ohne['redaktion'] if (r['thema'], r['lernkarte']) not in fest] == mit['redaktion']
assert ohne['teile'] == mit['teile']
assert andere + len(fest) == sum(len(v['lernkarten']) for v in mit['themen'].values())

# (4) keine Überschreibung einer vorhandenen Zuordnung
t0, l0, e0 = next((t, l, e) for t, v in ohne['themen'].items() for l, e in v['lernkarten'].items() if e['quelle'] == 'aufgaben')
f4 = copy.deepcopy(FEST)
f4.setdefault(t0, {})[l0] = {'regel': 'rr.potenz' if e0['regel'] != 'rr.potenz' else 'rr.waage', 'weitere': [], 'begruendung': 'Versuch, eine vorhandene Zuordnung zu überschreiben.'}
puffer = io.StringIO()
with redirect_stderr(puffer):
    o4, _, _ = L.bauen(f4)
assert o4 == mit and f'{t0}/{l0}' in puffer.getvalue(), 'Festlegung darf eine vorhandene Zuordnung nicht überschreiben und muss gemeldet werden'

# (5) ungültige Festlegungen
t1, l1 = paare[0]
gut = {'regel': 'rr.potenz', 'weitere': [], 'begruendung': 'Ein ausreichend langer Satz zur Begründung.'}


def abbruch(f, text):
    try:
        L.bauen(f)
    except SystemExit as ex:
        assert text in str(ex), (text, str(ex))
        return
    raise AssertionError(f'kein Abbruch: {text}')


abbruch({'gibt.es.nicht': {'x': gut}}, 'Thema gibt.es.nicht gibt es nicht')
abbruch({t1: {'gibt_es_nicht': gut}}, 'Lernkarte gibt es nicht')
abbruch({t1: {l1: {**gut, 'regel': 'rr.gibt_es_nicht'}}}, 'steht nicht in kennungen.json')
abbruch({t1: {l1: {**gut, 'weitere': ['rr.waage', 'rr.plusminus', 'rr.kuerzen']}}}, 'höchstens zwei')
abbruch({t1: {l1: {**gut, 'weitere': ['rr.potenz']}}}, 'nicht die Hauptregel')
abbruch({t1: {l1: {**gut, 'weitere': ['rr.waage', 'rr.waage']}}}, 'höchstens zwei')
abbruch({t1: {l1: {**gut, 'regel': None, 'weitere': ['rr.waage']}}}, 'keine Regel')
abbruch({t1: {l1: {'regel': 'rr.potenz'}}}, 'genau regel, weitere, begruendung')
abbruch({t1: {l1: {**gut, 'begruendung': ''}}}, 'begruendung fehlt')
abbruch({t1: {l1: {**gut, 'sonst': 1}}}, 'genau regel, weitere, begruendung')

# (6) Datei im Repo auf dem Stand
p = subprocess.run([sys.executable, '-I', str(WURZEL / 'tools/regelbezug_lernkarten.py'), '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
assert p.returncode == 0, p.stderr
print(f'Festlegungen: {len(paare)} Karten, davon {sum(1 for t, l in paare if FEST[t][l]["regel"] is None)} „keine Regel“; andere Karten unverändert: {andere}')
print('OK')
