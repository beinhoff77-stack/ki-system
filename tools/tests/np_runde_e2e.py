# NP-RUNDE Ende-zu-Ende-Test über den echten Antwortweg (uebung_pruefen_wd -> uebung_pruefen_intern -> versuch-Trigger -> versuch_karte -> versuch_buchen -> karte_buchen/misch_buchen -> karte_stand-Trigger).
# Alle Buchungsfunktionen sind die Live-Texte (np_runde_live/, md5(prosrc) gegen Live geprüft); Attrappen siehe np_runde_nachbau.sql (nur Antwort-Anzeige, Expeditionen, Aufgabenbewertung).
# Je Szenario laufen zwei Datenbanken gleichzeitig: OHNE und MIT Paket; jedes Szenario ist EINE Transaktion (now() fest), am Ende Rollback. Aufruf: python3 -I tools/tests/np_runde_e2e.py
import subprocess, json, pathlib, os, shutil, re, hashlib, sys
R = pathlib.Path('.'); T = R / 'tools/tests'; LIVE = T / 'np_runde_live'
PG = '/usr/lib/postgresql/16/bin'; D = '/tmp/np-pg'; S = '/tmp/np-pg-sock'; PORT = '54329'
def sh(c): return subprocess.run(c, shell=True, capture_output=True, text=True)
def start():
    sh(f'su postgres -c "{PG}/pg_ctl -D {D} stop -m immediate" 2>/dev/null'); shutil.rmtree(D, ignore_errors=True); shutil.rmtree(S, ignore_errors=True); os.makedirs(S); sh(f'chown postgres {S}')
    r = sh(f'su postgres -c "{PG}/initdb -D {D} -A trust -E UTF8 >/dev/null && {PG}/pg_ctl -D {D} -o \'-k {S} -p {PORT} -c fsync=off\' -l /tmp/np-pg.log -w start >/dev/null"'); assert r.returncode == 0, r.stderr
    for rolle in ('anon', 'authenticated', 'service_role'): sh(f'psql -X -q -h {S} -p {PORT} -U postgres -c "create role {rolle}"')
def pf(db, path):
    r = subprocess.run(['psql', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-h', S, '-p', PORT, '-U', 'postgres', '-d', db, '-f', str(path)], capture_output=True, text=True)
    if r.returncode: raise RuntimeError(f'{path}: {r.stderr[:600]}')
    return r
class Sess:
    def __init__(s, db):
        s.p = subprocess.Popen(['psql', '-X', '-q', '-A', '-t', '-h', S, '-p', PORT, '-U', 'postgres', '-d', db], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
    def q(s, sql, fail=True):
        s.p.stdin.write(sql.strip().rstrip(';') + ';\n\\echo @@END@@\n'); s.p.stdin.flush(); out = []
        while True:
            l = s.p.stdout.readline()
            if l.strip() == '@@END@@' or l == '': break
            out.append(l.rstrip('\n'))
        o = '\n'.join(out)
        if fail and re.search(r'(^|\n)ERROR:', o): raise RuntimeError(o[:700] + '\n--- ' + sql[:300])
        return o.strip()
    def j(s, sql): return json.loads(s.q(sql))
LIVE_NAMES = [n.stem for n in sorted(LIVE.glob('*.sql')) if n.stem not in ('karte_buchen', 'karte_buchen_wdh2')]
def lade(db, wdh2, pkg, reihenfolge='vorher'):
    """Datenbank neu: Nachbau, Live-Funktionen, Live-Trigger; Paket je nach pkg; reihenfolge 'vorher' (EINST-WDH2 vor dem Paket) oder 'nachher' (danach)."""
    sh(f'psql -X -q -h {S} -p {PORT} -U postgres -c "drop database if exists {db}"'); sh(f'psql -X -q -h {S} -p {PORT} -U postgres -c "create database {db}"')
    pf(db, T / 'np_runde_nachbau.sql')
    kb = 'karte_buchen_wdh2' if (wdh2 and reihenfolge == 'vorher') else 'karte_buchen'
    sql = 'set check_function_bodies = off;\n' + ''.join((LIVE / (n + '.sql')).read_text() for n in LIVE_NAMES + [kb])
    pathlib.Path('/tmp/np-live.sql').write_text(sql); pf(db, '/tmp/np-live.sql')
    pf(db, T / 'np_runde_tr.sql')
    if pkg:
        pf(db, T / 'aus/np_runde_einspielen.sql')
    if wdh2 and reihenfolge == 'nachher': pf(db, LIVE / 'karte_buchen_wdh2.sql')
    pf(db, T / 'np_runde_hilfen.sql')
    return Sess(db)

# ---------- Prüfungen und Hilfen ----------
ZAHL = {}; FAIL = []
def chk(gruppe, name, cond, info=''):
    ZAHL[gruppe] = ZAHL.get(gruppe, 0) + 1
    if not cond: FAIL.append((gruppe, name, str(info)[:600])); print('FAIL', gruppe, name, str(info)[:400])
def ans(s, aid, r, h=0, anlauf=1, l=1, extra=''):
    return s.j(f"select schule.uebung_pruefen_wd({l}, jsonb_build_object('aufgabe_id', {aid}, 'antwort', jsonb_build_object('r', {str(r).lower()}), 'hilfe', {h}, 'anlauf', {anlauf}{extra}))")
def runde(s, l=1):
    s.q(f"select schule.wiederholung_intern({l}, '{{}}', false)")
    return s.q(f"select coalesce(jsonb_agg(jsonb_build_array(r.einheit_id || '/' || r.lernziel, to_jsonb(r)->'np_aufgabe_id') order by r.nr), '[]') from schule.wdh_runde_etappe r where r.lernender_id = {l} and r.tag = schule.heute_tag({l})")
def zeilen(s, l=1): return json.loads(runde(s, l))
def dump(s, l=1): return s.j(f"select t.dump({l})")
def tag(s, n=1): s.q(f"select t.shift({n})")
def neu(s, due=False):
    s.q('begin'); s.q(f"select t.seed({str(due).lower()})"); s.q('select setseed(0.5)')
def ende(s): s.q('rollback')
def kd(d, e='1/e1'): return d['karte'][e]
def diffcols(a, b):
    return sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
def npaid(zl, e):
    for z in zl:
        if z[0] == e: return z[1]
def lsg(s, e): return s.q(f"select aufgabe_id from (select 1000 * {e[1:]} + 5 aufgabe_id) x")
TAKT = {'sitzt', 'sitzt_am', 'wdh_stufe', 'faellig_am', 'wdh_ab', 'wdh_lerntage', 'wdh_fehler', 'geoeffnet_am', 'folge', 'fehler_folge', 'wdh_fragen', 'wdh_erlass', 'wdh_sprung'}
ERLAUBT_NP = {'richtig', 'falsch', 'zuletzt'}          # das darf eine Nachprüf-Antwort auf nicht fälliger Etappe ändern (Zähler der Antworten)
def rest_gleich(a, b, ohne=('karte',)):
    return all(a[k] == b[k] for k in a if k not in ohne)
def wdh_sterne(d): return [x for x in d['sterne'] if x[0] == 'wdh']
def np_antworten(pkg, ref, aid, art):
    for s in (pkg, ref):
        if art == 'richtig': ans(s, aid, True)
        elif art == 'falsch': ans(s, aid, False, 0, 1); ans(s, aid, False, 0, 2)
        elif art == 'tipp': ans(s, aid, True, 1)
        elif art == 'zweiter': ans(s, aid, False, 0, 1); ans(s, aid, True, 0, 2)
def tage_bis_np(s, e, maxt=6):
    """Tage weiterschalten, bis die Runde eine Nachprüf-Frage für e enthält; liefert aufgabe_id oder None"""
    for _ in range(maxt):
        tag(s); a = npaid(zeilen(s), e)
        if a: return a
    return None
def gruppe_a(ref, pkg, L, bis=2, spaet=None):
    G = 'a'
    for art in ('richtig', 'falsch', 'tipp', 'zweiter'):
        for s in (ref, pkg): neu(s)
        zl = zeilen(pkg); zeilen(ref); aid = npaid(zl, '1/e1'); chk(G, f'{L} {art}: NP-Frage da', aid is not None, zl)
        d0 = dump(pkg); np_antworten(pkg, ref, aid, art); d1 = dump(pkg); r1 = dump(ref)
        chk(G, f'{L} {art}: karte_stand nur Zähler/zuletzt', set(diffcols(kd(d0), kd(d1))) <= ERLAUBT_NP, diffcols(kd(d0), kd(d1)))
        chk(G, f'{L} {art}: keine neuen Wiederholungs-Sterne, wdh_fehler gleich, gelandet', wdh_sterne(d0) == wdh_sterne(d1) and kd(d1)['wdh_fehler'] == kd(d0)['wdh_fehler'] and kd(d1)['sitzt'] is True)
        dc = diffcols(kd(r1), kd(d1))
        chk(G, f'{L} {art}: Unterschied zur Läufen ohne Paket nur in Takt-Feldern', set(dc) <= TAKT, dc)
        chk(G, f'{L} {art}: Sterne, Versuche, andere Karten gleich wie ohne Paket; Etappenzeile der NP-Frage bearbeitet', d1['sterne'] == r1['sterne'] and d1['versuch'] == r1['versuch'] and all(d1['karte'][k] == r1['karte'][k] for k in d1['karte'] if k != '1/e1') and [e['bearbeitet'] for e in d1['etappe'] if e['lernziel'] == 'e1'] == [True], d1['etappe'])
        if art in ('richtig', 'tipp', 'zweiter'): chk(G, f'{L} {art}: auch Takt wie ohne Paket (nicht fällig, nichts zu ändern)', kd(d1) == kd(r1) or art == 'zweiter' and set(dc) <= TAKT, dc)
        else: chk(G, f'{L} falsch: ohne Paket würde der Takt kippen (Gegenprobe)', kd(r1)['wdh_fehler'] == 1 and kd(r1)['faellig_am'] != kd(d1)['faellig_am'], (kd(r1)['wdh_fehler'], kd(r1)['faellig_am']))
        for s in (ref, pkg): ende(s)
    # zwei/bis falsche Nachprüf-Antworten an aufeinanderfolgenden Tagen (ohne Paket kippt die Etappe wieder auf offen)
    for gesetzt in (False, True):
        for s in (ref, pkg):
            neu(s)
            if gesetzt: s.q("update schule.karte_stand set gesetzt_am = now() - interval '10 days', gesetzt_von = 'x' where lernziel = 'e1'")
            if bis != 2: s.q(f"insert into schule.regel values ('wdh_fehler_bis_offen', '{bis}', 'x')")
        d0 = dump(pkg); aid = npaid(zeilen(pkg), '1/e1'); zeilen(ref)
        for n in range(bis):
            for s in (ref, pkg): ans(s, aid, False, 0, 1); ans(s, aid, False, 0, 2)
            if n < bis - 1:
                aid = tage_bis_np(pkg, '1/e1'); chk('a', f'{L} {bis}x falsch gesetzt={gesetzt}: Tag {n + 2} NP-Frage da', aid is not None)
                if aid is None: break
                tag(ref); zeilen(ref)
        d1 = dump(pkg); r1 = dump(ref)
        kp, kr = kd(d1), kd(r1)
        chk('a', f'{L} {bis}x falsch gesetzt={gesetzt}: Paket bleibt gelandet, Takt unverändert', kp['sitzt'] is True and all(kp[c] == kd(d0)[c] for c in ('wdh_stufe', 'wdh_fehler', 'wdh_lerntage') ) and kp['wdh_erlass'] == kd(d0)['wdh_erlass'], (kp, kd(d0)))
        chk('a', f'{L} {bis}x falsch gesetzt={gesetzt}: ohne Paket wird die Etappe wieder offen (Gegenprobe)', kr['sitzt'] is False, kr['sitzt'])
        chk('a', f'{L} {bis}x falsch: Zähler falsch +{bis}, keine Wdh-Sterne', kp['falsch'] == kd(d0)['falsch'] + bis and wdh_sterne(d1) == wdh_sterne(d0))
        if gesetzt: chk('a', f'{L} gesetzt: folge 0, fehler_folge wie ohne Wiederöffnen (+{bis}), stufe_senkung wie ohne Paket', kp['folge'] == 0 and kp['fehler_folge'] == kd(d0)['fehler_folge'] + bis and kp['stufe_senkung'] == kr['stufe_senkung'], (kp['fehler_folge'], kp['stufe_senkung'], kr['stufe_senkung']))
        for s in (ref, pkg): ende(s)
    # abgelegte Etappe (Rückfall-Zweig von karte_wdh_ereignis)
    for s in (ref, pkg):
        neu(s); s.q("update schule.karte_stand set wdh_ab = null, faellig_am = null, wdh_lerntage = null, wdh_stufe = 4 where lernziel = 'e1'"); s.q("insert into schule.abgelegt values (1, 'etappe:1:e1')")
    d0 = dump(pkg); aid = npaid(zeilen(pkg), '1/e1'); zeilen(ref); np_antworten(pkg, ref, aid, 'falsch'); d1 = dump(pkg); r1 = dump(ref)
    chk('a', f'{L} abgelegte Etappe: falsche NP-Antwort löst keinen Rückfall aus', kd(d1)['wdh_stufe'] == 4 and kd(d1)['wdh_ab'] is None and kd(d1)['faellig_am'] is None, kd(d1))
    chk('a', f'{L} abgelegte Etappe: ohne Paket Rückfall (Gegenprobe)', kd(r1)['wdh_ab'] is not None, kd(r1))
    for s in (ref, pkg): ende(s)
