#!/usr/bin/env python3
"""Tests für tools/aufgaben_kennzahlen.py.  Aufruf: python3 -I tools/tests/aufgaben_kennzahlen_test.py
  1. Gebautes Thema mit zwei Etappen: Vollständigkeit (6 zählende Übungen, 2 Typen, Stufe 3, Test/Korrektur/Sicherung), Prüfstand (Hash-Bindung,
     offen/behoben), Verstehens-Modus, „was wäre, wenn“.
  2. Echter Bestand: Kennzahlen laufen über alle Themen; jede Etappe aus inhalte/themen wird gezählt.
"""
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import aufgaben_kennzahlen as KZ  # noqa: E402
import aufgaben_register as AR  # noqa: E402


def Z(k, pool, l='a', typ='direkt', stufe=1, zaehlt=None, freigabe='ja', quelle='thema', ersetzt_test=None):
    return {'schluessel': k, 'quelle': quelle, 'thema': 'th', 'lernziel': l, 'pool': pool, 'typ': typ, 'stufe': stufe, 'zaehlt': zaehlt,
            'freigabe': freigabe, 'hash': 'h-' + k, 'ersetzt_test': ersetzt_test}


def gebaut():
    z = [Z(f'u{i}', 'uebung', typ='direkt' if i % 2 else 'umkehr', stufe=3 if i == 0 else 1) for i in range(6)]
    z += [Z('t', 'test'), Z('k', 'korrektur'), Z('s', 'sicherung')]
    z += [Z(f'b{i}', 'uebung', l='b', typ='direkt') for i in range(7)] + [Z('bt', 'test', l='b'), Z('bk', 'korrektur', l='b'), Z('bs', 'sicherung', l='b')]
    return z


def test_gebaut():
    KZ.etappen_alle = lambda: [('th', 'a'), ('th', 'b')]
    z = gebaut()
    je, et = KZ.kennzahlen(z, [], set())
    assert et[('th', 'a')] == (True, '') and et[('th', 'b')] == (False, '1 Typ(en)'), et
    assert je['th']['etappen_voll'] == 1 and je['th']['pools']['uebung']['auswaehlbar'] == 13
    # Stufe 3 gesperrt -> Etappe a unvollständig; eine Übung „zählt nicht“ -> nur noch 5
    _, et = KZ.kennzahlen(z, [], set(), frozenset({'u0'}))
    assert et[('th', 'a')] == (False, '5 zählende Übungen, keine Stufe 3'), et[('th', 'a')]
    z2 = [dict(x, zaehlt='nein') if x['schluessel'] == 'u1' else x for x in z]
    assert KZ.kennzahlen(z2, [], set())[1][('th', 'a')][1] == '5 zählende Übungen'
    # Prüfstand: gilt nur für den aktuellen Hash; offener kritischer Fehler sperrt, „behoben“ hebt auf
    E = lambda k, art, erg, h=None, **x: {'schluessel': k, 'pruefart': art, 'ergebnis': erg, 'hash': h or 'h-' + k, 'datum': x.pop('datum', '2026-12-01'), **x}
    ein = [E('u1', 'kinderansicht', 'ok'), E('u2', 'kinderansicht', 'ok', h='alt'), E('u3', 'blindloesung', 'mangel', schwere='normal'),
           E('t', 'gegenpruefung', 'fehler', schwere='kritisch', bestaetigt=True)]
    je, et = KZ.kennzahlen(z, ein, set())
    assert je['th']['pools']['uebung']['kinderansicht'] == 1 and je['th']['pools']['uebung']['blindloesung'] == 1
    assert je['th']['offen_kritisch'] == 1 and et[('th', 'a')] == (False, 'kein test')
    je, et = KZ.kennzahlen(z, ein + [E('t', 'gegenpruefung', 'behoben', datum='2026-12-02')], set())
    assert je['th']['offen_kritisch'] == 0 and et[('th', 'a')][0]
    # unbestätigter Fehler sperrt nicht
    assert KZ.kennzahlen(z, [E('t', 'gegenpruefung', 'fehler', schwere='kritisch')], set())[1][('th', 'a')][0]
    # Technik: FEHLER-Treffer zählen als nicht bestanden
    je, _ = KZ.kennzahlen(z, [], {'u1', 't'})
    assert je['th']['pools']['uebung']['technik'] == 12 and je['th']['technik_fehler'] == 2
    # Verstehens-Modus: vtest-Test ersetzt den alten Test; ohne Modus ist er nicht auswählbar
    z3 = z + [Z('vt', 'test', quelle='vtest', freigabe='verstehensmodus', ersetzt_test=True)]
    assert KZ.auswaehlbar(z3) == KZ.auswaehlbar(z)
    v = KZ.auswaehlbar(z3, 'verstehen')
    assert 'vt' in v and 't' not in v and 'bt' in v
    # was wäre, wenn
    text, kippt = KZ.was_waere(z, [], set(), {'t'}, 'bisher')
    assert kippt == [(('th', 'a'), 'kein test')] and 'es kippen 1' in text
    print('gebautes Thema: Vollständigkeit, Prüfstand, Modus, Sperrliste ok')


def test_bestand():
    import importlib
    importlib.reload(KZ)
    z = AR.lade()
    je, et = KZ.kennzahlen(z, [], set())
    assert len(et) == len(KZ.etappen_alle()) > 600
    assert sum(k['etappen'] for k in je.values()) == len(et)
    assert sum(p['auswaehlbar'] for k in je.values() for p in k['pools'].values()) == sum(1 for x in z if x['freigabe'] == 'ja')
    print(f'Bestand: {len(et)} Etappen, davon vollständig {sum(v for v, _ in et.values())}')


if __name__ == '__main__':
    test_gebaut()
    test_bestand()
    print('OK')
