#!/usr/bin/env python3
"""App-Pruefung der Tranche 2 mit lokalen Testdaten (kein echtes Konto, keine echte Datenbank).
Die echte Kinder-App (Stand origin/lernen-app, Ordner APP_ROOT) laeuft im Headless-Chrome (Playwright, tools/tests/h3_luecken_t2_app_nachweis.cjs) gegen eine BRUECKE: ein kleiner lokaler HTTP-Server nimmt die
Aufrufe der App (lernen-api, Aktionen schule_*) an und beantwortet sie mit den ECHTEN Datenbankfunktionen im Nachbau (h3_luecken_t2_echt_nachbau + Lesewege-Aufsatz, ECHTES ETAPPE-Paket eingespielt):
  schule_einheit_lesen -> einheit_lesen_intern, schule_uebung_pruefen -> uebung_pruefen_wd, schule_test_starten -> test_starten_intern / test_bereit (Auskunft art = bereit), schule_test_antwort -> test_antwort_intern,
  schule_test_abschliessen -> test_abschliessen_intern, schule_reise_karte -> reise_karte. Alle uebrigen Aktionen antworten leer (Attrappe). Die Anmeldung ist vorgetaeuscht (synthetischer Token).
Nachgestellt (Attrappe / Nachbau, nicht echt): Anmeldung und Rollenpruefung der api.*-Huellen, schule_konto/schule_ich/Expeditionen/Wiederholung (leer), Fuell-Aufgaben der alten Etappen (erfunden), nachtest_einstufung, flug_abschluss.
Aufruf: APP_ROOT=/home/claude/repo/t2-app NODE_PATH=/opt/node-tools/node_modules PW_TEST_EXECUTABLE=/usr/bin/google-chrome python3 -I tools/tests/h3_luecken_t2_app_nachweis.py [er|st] [OUT=/tmp/t2-nachweis]"""
import json
import os
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools/tests'))
os.environ.setdefault('RB_PG_PORT', '55474')
import h3_luecken_t2_lesewege_test as X  # noqa: E402

T, G, AUS = X.T, X.G, X.AUS
KID = 7001
EID = [0, 0]


def fkt(S, db, aktion, d):
    """Aktion der App -> SQL (Echtfunktion im Nachbau). Rueckgabe: (Statuscode, JSON-Antwort)"""
    kid = KID
    j = lambda x: T.lit(json.dumps(x))
    if aktion == 'schule_ich': return 200, {'ok': True, 'ergebnis': {'ok': True, 'rolle': 'kind', 'name': 'Testkind', 'lernender_id': kid, 'app': False}}
    if aktion == 'schule_konto': return 200, {'ok': True, 'ergebnis': {'ok': True, 'konto': {'sterne': 0, 'sterne_gesamt': 0, 'stempel': 0, 'lerntage': 3, 'jahrgang': {'schulart': 'gym_by', 'klasse': 5, 'themen': 14, 'mit_inhalt': 2, 'geschafft': 0}},
                                                      'look': {'stil': 'entdecker', 'welt': 'Ozean'}, 'belohnungen': [], 'einloesungen': []}}
    if aktion == 'schule_uebersicht':  # Attrappe: eine Einheit, ein Kind (Block/Titel aus dem Nachbau)
        e = int(d.get('einheit_id') or EID[0]); b = S.ok(db, f'select block_id from schule.einheit where id = {e}')
        return 200, {'ok': True, 'ergebnis': {'ok': True, 'leitung': False, 'einheiten': [{'id': e, 'thema_id': EID[1], 'status': 'freigegeben', 'block_id': int(b), 'ort': 'x1', 'stadt': 'Havanna', 'land': 'Kuba', 'lat': 23.1, 'lon': -82.4, 'kontinent': 'Geld', 'erdteil': 'Nordamerika', 'ort_titel': 'Testort', 'titel': 'Testeinheit', 'ziel': 'Test', 'pflicht_anzahl': 4, 'ziel_klasse': 5}],
                                                          'orte': [], 'lernende': [{'id': kid, 'name': 'Testkind', 'klasse': 5, 'stil': 'entdecker', 'welt': 'Ozean', 'ist_test': True, 'route': [{'block_id': int(b), 'position': 3, 'status': 'offen', 'art': 'normal'}], 'stand': []}]}}
    if aktion == 'schule_einheit_lesen': sql = f"select schule.einheit_lesen_intern({kid}, {int(d['einheit_id'])})::text;"
    elif aktion == 'schule_uebung_pruefen': sql = f"select schule.uebung_pruefen_wd({kid}, {j(d)}::jsonb)::text;"
    elif aktion == 'schule_test_starten' and d.get('art') == 'bereit': sql = f"select schule.test_bereit({kid}, {int(d['einheit_id'])})::text;"
    elif aktion == 'schule_test_starten': sql = f"select schule.test_starten_intern({kid}, {j(d)}::jsonb)::text;"
    elif aktion == 'schule_test_antwort': sql = f"select schule.test_antwort_intern({kid}, {j(d)}::jsonb)::text;"
    elif aktion == 'schule_test_abschliessen': sql = f"select schule.test_abschliessen_intern({kid}, {j(d)}::jsonb)::text;"
    elif aktion == 'schule_reise_karte': sql = f"select schule.reise_karte({kid})::text;"
    else: return 200, {'ok': True, 'ergebnis': {}}
    rc, o, e = S.run(db, sql)
    if rc != 0:
        m = [x for x in e.split('\n') if 'ERROR:' in x]
        return 400, {'ok': False, 'fehler': (m[0].split('ERROR:')[-1].strip() if m else e[-200:])}
    return 200, {'ok': True, 'ergebnis': json.loads(o.split('\n')[-1])}


def bruecke(S, db, loesungen, P_):
    log = []

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def _send(self, code, obj):
            b = json.dumps(obj).encode('utf-8')
            self.send_response(code); self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)

        def do_GET(self):
            if self.path.endswith('/loesungen'): self._send(200, loesungen); return
            if self.path.endswith('/lande'):
                self._send(200, {'gelandet': bool(T.lande(S, db, KID, P_['eid'], P_['lz']))}); return
            if self.path.endswith('/log'): self._send(200, log); return
            if self.path.endswith('/hilfe'): self._send(200, {'ok': True, 'version': 'test', 'aktionen': []}); return
            self._send(404, {})

        def do_POST(self):
            n = int(self.headers.get('Content-Length') or 0)
            b = json.loads(self.rfile.read(n) or b'{}')
            a, d = b.get('aktion'), b.get('daten') or {}
            code, o = fkt(S, db, a, d)
            log.append({'aktion': a, 'art': d.get('art'), 'ok': o.get('ok'), 'code': code})
            self._send(code, o)
    srv = HTTPServer(('127.0.0.1', 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, log


def vorbereiten(S, key):
    """Nachbau im Zustand FT-A, Kind mit allen alten Etappen gelandet und echt bestandenem Blocktest, danach das ECHTE ETAPPE-Paket"""
    tpls = X.basis_bauen(S)
    G.use(key); P = G.P; e, lz = P['eid'], P['lz']
    alt_lz = [x['lernziel'] for x in G.inhalt_alt()['etappen']]
    db = S.klon(tpls[(key, True)])
    T.kind(S, db, KID, 'gym_by')
    X.karte_vorbereiten(S, db, e, [KID])
    # Kartengeometrie der Laender (Nachbau hat nur Skelett-Zeilen): grobe Koordinaten, nur damit die App die Pins zeichnet
    S.ok(db, "update schule.reise_land set mitte_breite = 21.5, mitte_laenge = -79.5, hauptstadt_name = 'Havanna', hauptstadt_breite = 23.13, hauptstadt_laenge = -82.38 where iso = 'CU';"
             "update schule.reise_land set mitte_breite = 33.2, mitte_laenge = 43.7, hauptstadt_name = 'Bagdad', hauptstadt_breite = 33.31, hauptstadt_laenge = 44.36 where iso = 'IQ';")
    T.lesen(S, db, KID, e)
    assert all(T.lande(S, db, KID, e, l) for l in alt_lz)
    r = T.start(S, db, KID, e); ab = T.abgeben(S, db, r['sitzung_id'], KID); assert ab.get('einheit_abgeschlossen') is True, ab
    rc, out = S.datei(db, AUS / f"{P['pre']}_etappe_einspielen.sql"); assert rc == 0 and 'eingespielt' in out, out[-300:]
    return db, P


def main():
    key = next((a for a in sys.argv[1:] if a in ('er', 'st')), 'er')
    out = next((a[4:] for a in sys.argv[1:] if a.startswith('OUT=')), '/tmp/t2-nachweis')
    app = os.environ.get('APP_ROOT', '/home/claude/repo/t2-app')
    S = T.Srv()
    try:
        db, P = vorbereiten(S, key)
        EID[0] = P['eid']; EID[1] = P['th']
        loes = {}
        for a, ty, lo, fr in (x.split('\t') for x in S.ok(db, f"select id || E'\\t' || antworttyp || E'\\t' || loesung::text || E'\\t' || pool from schule.aufgabe where einheit_id = {P['eid']};").split('\n') if x):
            loes[a] = {'typ': ty, 'loesung': json.loads(lo), 'pool': fr}
        srv, log = bruecke(S, db, loes, P)
        env = dict(os.environ, API=f'http://127.0.0.1:{srv.server_address[1]}', APP_ROOT=app, KID=str(KID), EID=str(P['eid']), LZ=P['lz'], KEY=key, OUT=out, POS=str(P['pos']),
                   STADT=P['stadt']['name'], TH=str(P['th']), LAND=S.ok(db, f"select name from schule.reise_land where id = {P['land']}"), TITEL=P['et']['titel'], KANN=P['kann'], REGELBEZUG_NEU=str(W / 'daten/regelbezug.json'), N_UEB=str(sum(1 for x in P['rows'] if x['p'] == 'uebung')))
        os.makedirs(out, exist_ok=True)
        r = subprocess.run(['node', str(W / 'tools/tests/h3_luecken_t2_app_nachweis.cjs')], env=env, text=True)
        print('Brueckenaufrufe:', json.dumps({a: sum(1 for x in log if x['aktion'] == a) for a in sorted({x['aktion'] for x in log})}))
        return r.returncode
    finally:
        S.ende()


if __name__ == '__main__':
    sys.exit(main())
