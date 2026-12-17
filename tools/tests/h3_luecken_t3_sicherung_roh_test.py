#!/usr/bin/env python3
"""Test der Rohdaten-Sicherung (Auflage 2243 B/U1) am Wege-Nachbau (lokales PostgreSQL, Port PGPORT, Standard 54329; KEINE echte Datenbank, erfundene Kinderzeilen):
  - beide Abfragen sind reine SELECT-Abfragen (Fingerabdruck aller Tabellen gleich), alle 28 Tabellen je Einheit vorhanden,
  - Ruecklesen einer gespeicherten Sicherung: gleich -> 0; nach Paket U weichen GENAU aufgabe, aufgabe_regel, aufgabe_fehlbild der Einheit ab; nach U-Ruecknahme wieder gleich;
    eine geaenderte Kinderzeile wird erkannt; eine veraenderte Datei wird erkannt.
Aufruf: python3 -I tools/tests/h3_luecken_t3_sicherung_roh_test.py"""
import json
import os
import subprocess
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t3_test as T  # noqa: E402
import h3_luecken_t3_wege_nachbau as WN  # noqa: E402
import sicherung_roh_t3 as R  # noqa: E402

check, G = T.check, T.G
DB = 'h3t3_roh' + T.SUF
CI = f"host={os.environ.get('PGHOST', '/tmp')} port={os.environ.get('PGPORT', '54329')} user={os.environ.get('PGUSER', 'postgres')} dbname={DB}"


def vergleich(datei):
    p = subprocess.run([sys.executable, '-I', str(W / 'tools/h3_nachweis/sicherung_roh_vergleich.py'), str(datei), '--psql', CI], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def main():
    check('Abfragen deckungsgleich mit dem Erzeuger', R.ROH.read_text(encoding='utf-8') == R.sql(True) and R.PRUEF.read_text(encoding='utf-8') == R.sql(False))
    for f in (R.ROH, R.PRUEF):
        t = '\n'.join(x for x in f.read_text(encoding='utf-8').split('\n') if not x.startswith('--')).lower()
        check(f'{f.name}: nur SELECT (kein insert/update/delete/create/drop/alter/truncate/do)', not any(w in t.replace('_', ' ').split() for w in ('insert', 'update', 'delete', 'create', 'drop', 'alter', 'truncate', 'do', 'grant')))
    T.sh(['dropdb'] + T.PG + T.SU + ['--if-exists', DB]); T.sh(['createdb'] + T.PG + T.SU + [DB])
    for s in WN.basis_sql():
        p = subprocess.run(['psql'] + T.PG + T.SU + ['-d', DB, '-X', '-q', '-v', 'ON_ERROR_STOP=1'], input=s, text=True, capture_output=True); assert p.returncode == 0, p.stderr[-400:]
    T.psql_ok(DB, "insert into schule.lernender (id, ist_test, zeitzone, schulart, klasse) values (9901, false, 'Europe/Berlin', 'gym_by', 7);"
                  "insert into schule.karte_stand (lernender_id, einheit_id, lernziel) select 9901, e.id, e.inhalt->'etappen'->0->>'lernziel' from schule.einheit e where e.id in (25, 60, 85, 307, 17, 33);")
    f0 = T.fp(DB)
    q = R.ROH.read_text(encoding='utf-8'); body = '\n'.join(x for x in q.split('\n') if not x.startswith('--')).rstrip().rstrip(';')
    sich = Path(f'/tmp/h3t3_roh_{os.getpid()}.json'); sich.write_text(T.psql_ok(DB, f'select json_agg(x) from ({body}) x'), encoding='utf-8')
    d = json.loads(sich.read_text(encoding='utf-8'))
    check(f'Sicherung: 6 Einheiten x {len(R.TEILE)} Tabellen = {6 * len(R.TEILE)} Zeilen; Abfrage schreibt nichts', len(d) == 6 * len(R.TEILE) and T.fp(DB) == f0, len(d))
    check('Sicherung enthaelt die Kinderzeilen (karte_stand je Einheit 1)', all(r['anzahl'] == 1 for r in d if r['tabelle'] == 'karte_stand'))
    rc, o = vergleich(sich); check('Ruecklesen direkt danach: alles gleich (Rueckgabe 0)', rc == 0 and 'alle gleich' in o, o[-300:])
    rc, t = T.lauf(DB, '60', 'u', 'einspielen'); assert T.ok(rc, t), t
    rc, o = vergleich(sich); anders = sorted(x.split()[1].rstrip(':') for x in o.split('\n') if x.strip().startswith('ANDERS'))
    check('nach Paket U (Einheit 60): genau aufgabe, aufgabe_fehlbild, aufgabe_regel der Einheit 60 weichen ab', rc == 1 and anders == ['60/aufgabe', '60/aufgabe_fehlbild', '60/aufgabe_regel'], o[-400:])
    rc, t = T.lauf(DB, '60', 'u', 'ruecknahme'); assert T.ok(rc, t), t
    rc, o = vergleich(sich); check('nach der U-Ruecknahme: wieder alles gleich', rc == 0, o[-300:])
    T.psql_ok(DB, "update schule.karte_stand set zuletzt = now() where lernender_id = 9901 and einheit_id = 307")
    rc, o = vergleich(sich); check('geaenderte Kinderzeile wird erkannt (307/karte_stand)', rc == 1 and 'ANDERS 307/karte_stand' in o, o[-300:])
    d[0]['zeilen'][0]['inhalt'] = None; sich.write_text(json.dumps(d), encoding='utf-8')
    rc, o = vergleich(sich); check('veraenderte Sicherungsdatei wird erkannt (md5 aus den Zeilen)', rc == 1 and 'DATEI' in o, o[-300:])
    sich.unlink(); T.sh(['dropdb'] + T.PG + T.SU + [DB])
    print(f"ERGEBNIS Sicherung roh: {T.N['ok']} OK, {T.N['bad']} Fehler")
    sys.exit(1 if T.N['bad'] else 0)


if __name__ == '__main__':
    main()
