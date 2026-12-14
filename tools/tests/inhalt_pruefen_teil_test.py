"""Test: tools/inhalt_pruefen.py kennt Teil-Themen (`<thema>_teil2`, `_teil3`) wie die Familie in schule.expedition_voraussetzungen_ok.
Aufruf: python3 -I tools/tests/inhalt_pruefen_teil_test.py   (endet mit OK; sonst Abbruch mit Rückgabewert ≠ 0)
"""
import json
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import inhalt_pruefen as ip  # noqa: E402


def teil(k, bezug, text):
    return {'k': k, 'y': 'zahl', 'f': {'text': text}, 'o': {'wert': 2}, 'c': '1 + 1', 'w': 'Gegeben: 1 und 1. Gesucht: Summe. Rechnung: 1 + 1 = 2.', 'h': 'Addiere.', 'bezug': bezug}


def datei(ordner, voraus, name='7-testteil'):
    teile = [teil(c, v, f'Teil {c}: Was ist 1 + 1 ({v["thema_schluessel"]})?') for c, v in zip('abc', voraus)]
    d = {'schluessel': name, 'klasse': {'gym_by': 8}, 'titel': 'Test', 'autor': 'Test', 'einleitung': 'Das ist nur ein Testtext für die Prüfung der Teil-Themen im Prüfer.',
         'voraussetzungen': voraus, 'teile': teile}
    p = Path(ordner) / f'{name}.json'
    p.write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')
    return p


def fehler(voraus):
    with tempfile.TemporaryDirectory() as t:
        f, _w, _i = ip.pruefe_expedition(datei(t, voraus, '8-testteil'))
        return f


B = lambda t, lz: {'thema_schluessel': t, 'lernziel': lz}  # noqa: E731
OK3 = [B('terme.umformen', 'ausmultiplizieren'), B('terme.umformen_teil2', 'summe_mal_summe'), B('messen.flaechen_vielecke', 'zusammengesetzt')]

# 1 richtige Teil-Themen: keine Fehler
f = fehler(OK3); assert f == [], f
# 2 Lernziel des Teils 2 am Stamm-Thema: würde beim Einspielen scheitern ("Lernkarte gibt es nicht") -> Fehler
f = fehler([B('terme.umformen', 'ausmultiplizieren'), B('terme.umformen', 'summe_mal_summe'), B('messen.flaechen_vielecke', 'zusammengesetzt')]); assert any('Lernkarte gibt es in diesem Thema nicht' in x for x in f), f
# 3 Lernziel des Stamms am Teil-Thema -> Fehler
f = fehler([B('terme.umformen_teil2', 'ausmultiplizieren'), B('terme.umformen', 'zusammenfassen'), B('messen.flaechen_vielecke', 'zusammengesetzt')]); assert any('terme.umformen_teil2/ausmultiplizieren' in x for x in f), f
# 4 Teil-Thema ohne Stamm-Datei -> Thema fehlt
f = fehler([B('gibtes.nicht_teil2', 'x'), B('terme.umformen', 'zusammenfassen'), B('messen.flaechen_vielecke', 'zusammengesetzt')]); assert any('Thema gibt es nicht' in x for x in f), f
# 5 ungeteiltes Thema mit _teil2-Namen: nicht in der Teil-Zuordnung -> FEHLER (kein Rückfall auf die Lernziele des Stamms)
f = fehler([B('bruch.prozent_teil2', 'rabatt_aufschlag'), B('terme.umformen', 'zusammenfassen'), B('messen.flaechen_vielecke', 'zusammengesetzt')]); assert any('nicht eingetragen' in x for x in f), f
# 5b unbekannter Teil _teil999 mit einem Lernziel, das der Stamm hat -> FEHLER
f = fehler([B('terme.umformen_teil999', 'ausmultiplizieren'), B('terme.umformen', 'zusammenfassen'), B('messen.flaechen_vielecke', 'zusammengesetzt')]); assert any('terme.umformen_teil999' in x and 'nicht eingetragen' in x for x in f), f
# 5c Teil-Zuordnung fehlt / defekt / leer / ohne Einträge -> FEHLER statt Rückfall auf alle Lernziele des Stamms
orig = ip.PLAN_PFAD
try:
    with tempfile.TemporaryDirectory() as t:
        for name, inhalt in (('fehlt.json', None), ('defekt.json', '{kaputt'), ('leer.json', '{"einheiten": {}}'), ('ohne.json', '{}')):
            if inhalt is not None: (Path(t) / name).write_text(inhalt, encoding='utf-8')
            ip.PLAN_PFAD = Path(t) / name
            f = fehler(OK3); assert any('Teil-Zuordnung' in x for x in f), (name, f)
            f = fehler([B('bruch.prozent', 'rabatt_aufschlag'), B('terme.umformen', 'zusammenfassen'), B('messen.flaechen_vielecke', 'zusammengesetzt')]); assert any('Teil-Zuordnung' in x for x in f), (name, f)
finally:
    ip.PLAN_PFAD = orig
f = fehler(OK3); assert f == [], f
# 6 Bestand: 8-schulfest (Teil-Thema stochastik.grundbegriffe_teil2) ohne Fehler
fe, _w, _i = ip.pruefe_expedition(WURZEL / 'inhalte/expeditionen/8-schulfest.json'); assert fe == [], fe
# 7 Bestand gesamt: keine Datei mit FEHLER
for p in sorted((WURZEL / 'inhalte/expeditionen').glob('*.json')):
    fe, _w, _i = ip.pruefe_expedition(p); assert fe == [], (p.name, fe)
print('inhalt_pruefen_teil_test: OK (11 Fälle, %d Expeditionen ohne Fehler)' % len(list((WURZEL / 'inhalte/expeditionen').glob('*.json'))))
