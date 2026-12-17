#!/usr/bin/env python3
"""Test des Soll-/Ist-Abgleichs der Tranche 3/4 am Nachbau (h3_luecken_t3_nachbau.py, lokales PostgreSQL 16): Die Abfrage tools/tests/aus/h3_luecken_t3_abgleich_abfragen.sql liefert in der vorgesehenen
Reihenfolge (erst alle U, dann alle S) nach JEDEM Schritt genau das SOLL aus inhalte/plan/h3-luecken-t3-abgleich-soll.json: die bearbeitete Einheit im neuen Stand, alle anderen unveraendert.
Zusaetzlich: Die Abfrage schreibt nichts (Fingerabdruck aller Tabellen gleich). KEINE echte Datenbank. Aufruf: python3 -I tools/tests/h3_luecken_t3_abgleich_test.py"""
import json
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t3_test as T  # noqa: E402
import abgleich_t3 as A  # noqa: E402
G, check = T.G, T.check


def ist(db):
    q = A.SQL.read_text(encoding='utf-8')
    body = q[q.index('with cfg'):].rstrip().rstrip(';')
    return {str(r['einheit_id']): r for r in json.loads(T.psql_ok(db, f"select coalesce(json_agg(row_to_json(x)), '[]') from ({body}) x"))}


def main():
    T.vorlage()
    check('Abgleich-Dateien deckungsgleich mit dem Erzeuger', A.SQL.read_text(encoding='utf-8') == A.sql())
    soll = json.loads(A.SOLL.read_text(encoding='utf-8'))['soll']; keys = list(G.FERTIG)
    db = T.neu('h3t3_abgl'); stand = {k: 'vor' for k in keys}
    f0 = T.fp(db); i = ist(db)
    check('Abfrage schreibt nichts (Fingerabdruck aller Tabellen gleich)', T.fp(db) == f0)
    check('vor allen Paketen: IST = SOLL (vor) fuer alle sechs Einheiten', all(i[k] == soll[k]['vor'] for k in keys), [(k, {x: (i[k][x], soll[k]['vor'][x]) for x in i[k] if i[k][x] != soll[k]['vor'].get(x)}) for k in keys if i[k] != soll[k]['vor']])
    for p in ('u', 's'):
        for k in keys:
            rc, t = T.lauf(db, k, p, 'einspielen'); assert T.ok(rc, t), t
            stand[k] = p; i = ist(db)
            ab = [(x, {y: (i[x][y], soll[x][stand[x]][y]) for y in i[x] if i[x][y] != soll[x][stand[x]].get(y)}) for x in keys if i[x] != soll[x][stand[x]]]
            check(f'nach Paket {p.upper()} der Einheit {k}: IST = SOLL fuer alle sechs Einheiten (Einheit {k} im Stand {p}, uebrige unveraendert)', not ab, ab)
    T.sh(['dropdb'] + T.PG + T.SU + [db])
    print(f"ERGEBNIS Abgleich: {T.N['ok']} OK, {T.N['bad']} Fehler")
    sys.exit(1 if T.N['bad'] else 0)


if __name__ == '__main__':
    main()
