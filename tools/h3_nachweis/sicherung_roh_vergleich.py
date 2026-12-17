#!/usr/bin/env python3
"""H3-T3/4, Auflage 2243 B (U1): Ruecklese-Skript fuer die Rohdaten-Sicherung (tools/tests/aus/h3_luecken_t3_sicherung_roh_abfrage.sql).
Vergleicht eine GESPEICHERTE Sicherung (Ergebnis der Abfrage mit zeilen) mit der Datenbank: je (Einheit, Tabelle) Anzahl und md5.
  1. Pruefung der Datei selbst: anzahl = Zahl der zeilen; md5 aus den zeilen nachgerechnet (jsonb-Text, Sortierung wie collate "C").
  2. Vergleich mit dem Stand der Datenbank: Ergebnis von tools/tests/aus/h3_luecken_t3_sicherung_roh_pruefen.sql (nur Anzahl + md5, keine Zeilen),
     entweder als zweite Datei oder direkt per --psql "<Verbindung>" (fuehrt NUR diese SELECT-Abfrage aus).
Dateiformate: JSON (Liste von Objekten mit einheit_id, tabelle, anzahl, md5[, zeilen]; auch {"rows": [...]} oder [{"result": ...}]),
CSV mit Kopfzeile, oder psql -At -F'|' (einheit_id|tabelle|anzahl|md5).
Aufruf: python3 -I tools/h3_nachweis/sicherung_roh_vergleich.py SICHERUNG.json [DB_STAND.(json|csv|txt) | --psql "host=… dbname=…"]
Rueckgabe 0 = alles gleich, 1 = Abweichung. Die Sicherung enthaelt Kinderdaten: nur lokal/privat verwenden, nichts davon ins Repository."""
import csv
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
PRUEF = W / 'tools/tests/aus/h3_luecken_t3_sicherung_roh_pruefen.sql'


class Zahl(str):
    """Zahl im Originaltext (jsonb gibt numeric unveraendert aus, z. B. 9.10)"""


def jstr(s):
    o = '"'
    for ch in s:
        o += {'"': '\\"', '\\': '\\\\', '\n': '\\n', '\r': '\\r', '\t': '\\t', '\b': '\\b', '\f': '\\f'}.get(ch, ch if ord(ch) >= 0x20 else '\\u%04x' % ord(ch))
    return o + '"'


def jb(v):
    """Text wie jsonb::text (Schluessel nach Laenge, dann Bytes; ', ' und ': ')"""
    if v is None: return 'null'
    if v is True: return 'true'
    if v is False: return 'false'
    if isinstance(v, Zahl): return str(v)
    if isinstance(v, str): return jstr(v)
    if isinstance(v, list): return '[' + ', '.join(jb(x) for x in v) + ']'
    if isinstance(v, dict):
        return '{' + ', '.join(jstr(k) + ': ' + jb(v[k]) for k in sorted(v, key=lambda k: (len(k.encode()), k.encode()))) + '}'
    raise TypeError(type(v))


def laden(text):
    t = text.strip()
    if t.startswith('[') or t.startswith('{'):
        d = json.loads(t, parse_float=Zahl, parse_int=Zahl)
        if isinstance(d, dict): d = d.get('rows') or d.get('result') or d.get('data') or [d]
        if len(d) == 1 and isinstance(d[0], dict) and 'result' in d[0] and 'tabelle' not in d[0]: d = d[0]['result']
        out = []
        for r in d:
            z = r.get('zeilen')
            if isinstance(z, str): z = json.loads(z, parse_float=Zahl, parse_int=Zahl)
            out.append({'einheit_id': str(r['einheit_id']), 'tabelle': str(r['tabelle']), 'anzahl': int(str(r['anzahl'])), 'md5': str(r['md5']), 'zeilen': z})
        return out
    if '|' in t.split('\n')[0] and ',' not in t.split('\n')[0]:
        return [{'einheit_id': a, 'tabelle': b, 'anzahl': int(c), 'md5': m, 'zeilen': None} for a, b, c, m in (x.split('|')[:4] for x in t.split('\n') if x.strip())]
    csv.field_size_limit(1 << 30)
    out = []
    for r in csv.DictReader(io.StringIO(text)):
        z = r.get('zeilen'); z = json.loads(z, parse_float=Zahl, parse_int=Zahl) if z else None
        out.append({'einheit_id': r['einheit_id'], 'tabelle': r['tabelle'], 'anzahl': int(r['anzahl']), 'md5': r['md5'], 'zeilen': z})
    return out


def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if not a: print(__doc__); sys.exit(2)
    sich = laden(Path(a[0]).read_text(encoding='utf-8')); bad = 0
    print(f'Sicherung: {len(sich)} Zeilen (Einheit, Tabelle), Einheiten {sorted({r["einheit_id"] for r in sich}, key=int)}')
    # 1. Datei in sich stimmig
    for r in sich:
        if r['zeilen'] is None: continue
        texte = sorted((jb(z) for z in r['zeilen']), key=lambda s: s.encode('utf-8'))
        m = hashlib.md5('\n'.join(texte).encode('utf-8')).hexdigest() if texte else hashlib.md5(b'').hexdigest()
        if len(r['zeilen']) != r['anzahl']: bad += 1; print(f"  DATEI {r['einheit_id']}/{r['tabelle']}: anzahl {r['anzahl']}, aber {len(r['zeilen'])} Zeilen")
        elif m != r['md5']: bad += 1; print(f"  DATEI {r['einheit_id']}/{r['tabelle']}: md5 aus den Zeilen {m} statt {r['md5']} (Datei veraendert oder Zahlen beim Export umgeschrieben)")
    print('Datei in sich: ' + ('stimmig (anzahl und md5 aus den Zeilen nachgerechnet)' if not bad else f'{bad} Abweichung(en)'))
    # 2. gegen die Datenbank
    if '--psql' in sys.argv:
        ci = sys.argv[sys.argv.index('--psql') + 1]
        p = subprocess.run(['psql', ci, '-X', '-At', '-F', '|', '-v', 'ON_ERROR_STOP=1', '-c', 'begin transaction read only;', '-f', str(PRUEF), '-c', 'rollback;'], capture_output=True, text=True)
        if p.returncode: print('psql:', p.stderr[-500:]); sys.exit(1)
        db = laden('\n'.join(x for x in p.stdout.split('\n') if x.count('|') >= 3))
    elif len(a) > 1:
        db = laden(Path(a[1]).read_text(encoding='utf-8'))
    else:
        print('Kein Datenbank-Stand angegeben: nur die Datei geprueft.'); sys.exit(1 if bad else 0)
    s = {(r['einheit_id'], r['tabelle']): (r['anzahl'], r['md5']) for r in sich}; d = {(r['einheit_id'], r['tabelle']): (r['anzahl'], r['md5']) for r in db}
    ab = sorted(set(s) | set(d), key=lambda k: (int(k[0]), k[1]))
    n_ab = 0
    for k in ab:
        if s.get(k) != d.get(k):
            n_ab += 1; print(f"  ANDERS {k[0]}/{k[1]}: Sicherung {s.get(k)}  Datenbank {d.get(k)}")
    print(f'Vergleich mit der Datenbank: {len(ab)} (Einheit, Tabelle), ' + ('alle gleich (Anzahl und md5)' if not n_ab else f'{n_ab} verschieden'))
    sys.exit(1 if bad or n_ab else 0)


if __name__ == '__main__':
    main()
