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
    def close(s): s.p.stdin.close(); s.p.wait()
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
        nd = min(bis, 2)   # die Nachprüfung endet nach 2 falschen von 3 (nicht mehr bestehbar): mehr als 2 falsche NP-Fragen gibt es nicht
        d0 = dump(pkg); aid = npaid(zeilen(pkg), '1/e1'); zeilen(ref)
        for n in range(nd):
            for s in (ref, pkg): ans(s, aid, False, 0, 1); ans(s, aid, False, 0, 2)
            if n < nd - 1:
                aid = tage_bis_np(pkg, '1/e1'); chk('a', f'{L} {nd}x falsch gesetzt={gesetzt}: Tag {n + 2} NP-Frage da', aid is not None)
                if aid is None: break
                tag(ref); zeilen(ref)
        d1 = dump(pkg); r1 = dump(ref)
        st = pkg.q("select s.np->>'status' from schule.cockpit_besprochen_stand(1) s where s.lernziel = 'e1'"); chk('a', f'{L} nach {nd} falschen NP-Antworten ist die Nachprüfung nicht mehr offen (Status {st}) – keine dritte Frage', st != 'offen', st)
        kp, kr = kd(d1), kd(r1)
        chk('a', f'{L} {nd}x falsch gesetzt={gesetzt}: Paket bleibt gelandet, Takt unverändert', kp['sitzt'] is True and all(kp[c] == kd(d0)[c] for c in ('wdh_stufe', 'wdh_fehler', 'wdh_lerntage') ) and kp['wdh_erlass'] == kd(d0)['wdh_erlass'], (kp, kd(d0)))
        chk('a', f'{L} {nd}x falsch gesetzt={gesetzt}: ohne Paket ' + ('wird die Etappe wieder offen' if bis <= nd else f'steht wdh_fehler auf {nd} (Schwelle {bis})') + ' (Gegenprobe)', (kr['sitzt'] is False) if bis <= nd else (kr['sitzt'] is True and kr['wdh_fehler'] == nd), (kr['sitzt'], kr['wdh_fehler']))
        chk('a', f'{L} {nd}x falsch: Zähler falsch +{nd}, keine Wdh-Sterne', kp['falsch'] == kd(d0)['falsch'] + nd and wdh_sterne(d1) == wdh_sterne(d0))
        if gesetzt: chk('a', f'{L} gesetzt: folge 0, fehler_folge wie ohne Wiederöffnen (+{nd}), stufe_senkung wie ohne Paket', kp['folge'] == 0 and kp['fehler_folge'] == kd(d0)['fehler_folge'] + nd and kp['stufe_senkung'] == kr['stufe_senkung'], (kp['fehler_folge'], kp['stufe_senkung'], kr['stufe_senkung']))
        for s in (ref, pkg): ende(s)
    # abgelegte Etappe (Rückfall-Zweig von karte_wdh_ereignis)
    for s in (ref, pkg):
        neu(s); s.q("update schule.karte_stand set wdh_ab = null, faellig_am = null, wdh_lerntage = null, wdh_stufe = 4 where lernziel = 'e1'"); s.q("insert into schule.abgelegt values (1, 'etappe:1:e1')")
    d0 = dump(pkg); aid = npaid(zeilen(pkg), '1/e1'); zeilen(ref); np_antworten(pkg, ref, aid, 'falsch'); d1 = dump(pkg); r1 = dump(ref)
    chk('a', f'{L} abgelegte Etappe: falsche NP-Antwort löst keinen Rückfall aus', kd(d1)['wdh_stufe'] == 4 and kd(d1)['wdh_ab'] is None and kd(d1)['faellig_am'] is None, kd(d1))
    chk('a', f'{L} abgelegte Etappe: ohne Paket Rückfall (Gegenprobe)', kd(r1)['wdh_ab'] is not None, kd(r1))
    for s in (ref, pkg): ende(s)
def gruppe_b(ref, pkg, L):
    G = 'b'
    for art in ('richtig', 'falsch', 'tipp', 'zweiter'):
        for s in (ref, pkg): neu(s, due=True)
        zl = zeilen(pkg); zeilen(ref)
        chk(G, f'{L} {art}: e4 (fällig + besprochen) genau eine Zeile, ohne NP-Frage', [z[0] for z in zl].count('1/e4') == 1 and npaid(zl, '1/e4') is None, zl)
        np_antworten(pkg, ref, 4005, art); d1 = dump(pkg); r1 = dump(ref)
        chk(G, f'{L} {art}: alles wie ohne Paket (Karten, Sterne, Versuche)', d1['karte'] == r1['karte'] and d1['sterne'] == r1['sterne'] and d1['versuch'] == r1['versuch'], diffcols(kd(d1, '1/e4'), kd(r1, '1/e4')))
        if art == 'richtig': chk(G, f'{L} richtig: Wiederholung gebucht (Stufe +1, ein Wdh-Stern)', kd(d1, '1/e4')['wdh_stufe'] == 3 and len(wdh_sterne(d1)) == 1, (kd(d1, '1/e4')['wdh_stufe'], d1['sterne']))
        if art == 'falsch': chk(G, f'{L} falsch: Fehler der fälligen Wiederholung gebucht wie bisher (wdh_fehler 1)', kd(d1, '1/e4')['wdh_fehler'] == 1, kd(d1, '1/e4'))
        for s in (ref, pkg): ende(s)
def gruppe_c(ref, pkg, L):
    G = 'c'
    for variante in ('ohne Besprechung', 'Regel aus'):
        for s in (ref, pkg):
            neu(s, due=True)
            if variante == 'ohne Besprechung': s.q('delete from schule.cockpit_besprechung_etappe')
            else: s.q("update schule.regel set wert = '0' where schluessel = 'cockpit_np_runde'") if s is pkg else None
            s.q('select setseed(0.25)')
        j = [s.j("select schule.wiederholung_intern(1, '{}', false)") for s in (pkg, ref)]
        ids = [[a['id'] for a in x['aufgaben']] for x in j]
        chk(G, f'{L} {variante}: gleiche Aufgaben (Auswahl, Reihenfolge) mit setseed', ids[0] == ids[1] and len(ids[0]) == 2, ids)
        d1, r1 = dump(pkg), dump(ref)
        chk(G, f'{L} {variante}: Runde und Etappenzeilen gleich', d1['runde'] == r1['runde'] and d1['etappe'] == r1['etappe'], (d1['etappe'], r1['etappe']))
        for i, aid in enumerate(ids[0]):
            for s in (pkg, ref): ans(s, aid, i % 2 == 0, 0, 1); (ans(s, aid, False, 0, 2) if i % 2 else None)
        d1, r1 = dump(pkg), dump(ref)
        chk(G, f'{L} {variante}: nach den Antworten alles gleich (Karten, Sterne, Runde, Etappen, Versuche)', d1 == r1, [k for k in d1 if d1[k] != r1[k]])
        chk(G, f'{L} {variante}: Runde gemacht', d1['runde'][0]['fertig'] is True)
        for s in (ref, pkg): ende(s)
def gruppe_d(ref, pkg, L):
    G = 'd'
    for art in ('üben richtig', 'üben falsch', 'mischkarte', 'flugtest'):
        for s in (ref, pkg): neu(s)
        zl = zeilen(pkg); zeilen(ref); chk(G, f'{L} {art}: NP-Frage offen', npaid(zl, '1/e1') == 1005)
        for s in (ref, pkg):
            if art == 'üben richtig': ans(s, 1007, True)
            elif art == 'üben falsch': ans(s, 1007, False, 0, 1); ans(s, 1007, False, 0, 2)
            elif art == 'mischkarte':
                s.q("insert into schule.misch_ausgabe (lernender_id, aufgabe_id, einheit_id, lernziel) values (1, 1008, 1, 'e5')")
                r = ans(s, 1008, True, 0, 1, extra=", 'misch', true"); chk(G, f'{L} Mischkarte gültig gebucht', r.get('misch', {}).get('gueltig') is True, r)
            else:
                s.q("insert into schule.testsitzung values (1, 1, 'blocktest', 'laeuft', null)")
                s.q("insert into schule.versuch (lernender_id, aufgabe_id, testsitzung_id, client_id, antwort, richtig, hilfe, anlauf) values (1, 1005, 1, 'x', '{\"r\": false}', false, 0, 1)")
        d1, r1 = dump(pkg), dump(ref)
        chk(G, f'{L} {art}: Karten, Sterne, Versuche wie ohne Paket', d1['karte'] == r1['karte'] and d1['sterne'] == r1['sterne'] and d1['versuch'] == r1['versuch'], [k for k in d1['karte'] if d1['karte'][k] != r1['karte'][k]])
        chk(G, f'{L} {art}: Zeile der Etappe wie jede Zeile durch eine Antwort auf die Etappe bearbeitet (wie heute)' if art != 'flugtest' else f'{L} flugtest: Zeile bleibt offen', [e['bearbeitet'] for e in d1['etappe'] if e['lernziel'] == 'e1'] == [art != 'flugtest'], d1['etappe'])
        if art == 'üben falsch': chk(G, f'{L} üben falsch: bucht wie heute (wdh_fehler 1)', kd(d1)['wdh_fehler'] == 1, kd(d1))
        for s in (ref, pkg): ende(s)
def gruppe_e(ref, pkg, L):
    G = 'e'
    for art in ('später im selben Lerntag', 'am nächsten Lerntag'):
        for s in (ref, pkg): neu(s)
        zl = zeilen(pkg); zeilen(ref); aid = npaid(zl, '1/e1'); d0 = dump(pkg)
        for s in (ref, pkg): ans(s, aid, False, 0, 1)
        dm = dump(pkg)
        chk(G, f'{L} {art}: erste falsche Antwort offen, noch nichts gebucht', kd(dm) == kd(d0) and dm['versuch'][0][-1] is True, dm['versuch'])
        if art.startswith('am'): tag(pkg); tag(ref)
        for s in (ref, pkg): ans(s, 1007, True)
        d1, r1 = dump(pkg), dump(ref)
        chk(G, f'{L} {art}: nachgebuchte falsche Antwort gezählt (falsch+1), Takt unverändert, gelandet', kd(d1)['falsch'] == kd(d0)['falsch'] + 1 and kd(d1)['wdh_fehler'] == 0 and kd(d1)['wdh_lerntage'] == 30 and kd(d1)['sitzt'] is True, kd(d1))
        chk(G, f'{L} {art}: ohne Paket kippt der Takt durch die Nachbuchung (Gegenprobe)', kd(r1)['wdh_lerntage'] != 30 or kd(r1)['wdh_fehler'] != 0, kd(r1))
        chk(G, f'{L} {art}: Antwort auf die andere Aufgabe (7) gebucht wie ohne Paket, keine Wdh-Sterne', wdh_sterne(d1) == [] and kd(d1)['richtig'] == kd(d0)['richtig'] + 1)
        for s in (ref, pkg): ende(s)
    for s in (ref, pkg): neu(s)
    zl = zeilen(pkg); zeilen(ref); aid = npaid(zl, '1/e1'); d0 = dump(pkg)
    for s in (ref, pkg): ans(s, aid, False, 0, 1); ans(s, aid, True, 0, 2)
    d1 = dump(pkg)
    chk(G, f'{L} erste falsch, zweiter Anlauf richtig: nur richtig gebucht (falsch unverändert), Takt unverändert', kd(d1)['falsch'] == kd(d0)['falsch'] and kd(d1)['richtig'] == kd(d0)['richtig'] + 1 and kd(d1)['wdh_lerntage'] == 30, kd(d1))
    for s in (ref, pkg): ende(s)
def gruppe_f(pkg, spaet, L):
    G = 'f'
    tr = pkg.q("select string_agg(tgname, ' < ' order by tgname) from pg_trigger where tgrelid = 'schule.karte_stand'::regclass and not tgisinternal and (tgtype & 2) = 2 and (tgtype & 16) = 16")
    chk(G, f'{L} Reihenfolge der BEFORE-UPDATE-Trigger (Name): {tr}', tr == 'karte_np_takt < karte_wdh_ereignis < karte_wdh_zaehler', tr)
    tr2 = spaet.q("select string_agg(tgname, ' < ' order by tgname) from pg_trigger where tgrelid = 'schule.karte_stand'::regclass and not tgisinternal and (tgtype & 2) = 2 and (tgtype & 16) = 16")
    chk(G, f'{L} Gegenprobe-Datenbank: Trigger feuert zuletzt ({tr2})', tr2.endswith('karte_zz_np_takt'), tr2)
    for art in ('richtig', 'falsch', 'tipp', 'zweiter', 'zweimal falsch (zwei Tage)', 'abgelegt falsch'):
        for s in (pkg, spaet):
            neu(s)
            if art.startswith('abgelegt'): s.q("update schule.karte_stand set wdh_ab = null, faellig_am = null, wdh_lerntage = null, wdh_stufe = 4 where lernziel = 'e1'"); s.q("insert into schule.abgelegt values (1, 'etappe:1:e1')")
        zeilen(spaet); aid = npaid(zeilen(pkg), '1/e1')
        for s in (pkg, spaet):
            if art.startswith('richtig'): ans(s, aid, True)
            elif art == 'tipp': ans(s, aid, True, 1)
            elif art == 'zweiter': ans(s, aid, False, 0, 1); ans(s, aid, True, 0, 2)
            else: ans(s, aid, False, 0, 1); ans(s, aid, False, 0, 2)
        if art.startswith('zweimal'):
            aid2 = tage_bis_np(pkg, '1/e1'); tag(spaet); zeilen(spaet)
            for s in (pkg, spaet): ans(s, aid2, False, 0, 1); ans(s, aid2, False, 0, 2)
        a, b = dump(pkg), dump(spaet)
        chk(G, f'{L} {art}: Trigger davor/danach (Namensreihenfolge) gibt dasselbe Ergebnis', a == b, [k for k in a if a[k] != b[k]] or diffcols(kd(a), kd(b)))
        for s in (pkg, spaet): ende(s)
def gruppe_g(ref, pkg, kein, L, einspielen_sql):
    G = 'g'
    # g1: Runde ist beim Einspielen schon angelegt (Datenbank 'kein' ohne Paket)
    neu(kein); zeilen(kein); v = dump(kein)
    kein.q(einspielen_sql); n = zeilen(kein); nach = dump(kein)
    chk(G, f'{L} Runde schon angelegt: beim Einspielen unverändert, keine NP-Zeilen heute', nach['runde'] == v['runde'] and nach['etappe'] == v['etappe'] and nach['karte'] == v['karte'] and n == [], (v['etappe'], nach['etappe']))
    n2 = tage_bis_np(kein, '1/e1'); chk(G, f'{L} Runde angelegt vor Einspielen: am nächsten Lerntag NP-Fragen', n2 is not None)
    ende(kein)
    # g2: Runde „gemacht“ (alles beantwortet), dann Einspielen
    neu(kein, due=True); kein.q('delete from schule.cockpit_besprechung_etappe'); zeilen(kein)
    for aid in (4005, 6005): ans(kein, aid, True)
    v = dump(kein); chk(G, f'{L} gemachte Runde vor dem Einspielen: fertig', v['runde'][0]['fertig'] is True)
    kein.q("insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am, stufe, neue_aufgabe_id, fehler_aufgaben, besprochen_am) select 1, 1, 1, 'e1', now(), 3, 1003, array[1001, 1002], now() - interval '4 days'")
    kein.q(einspielen_sql); zeilen(kein); nach = dump(kein)
    chk(G, f'{L} gemachte Runde nach dem Einspielen: weder Zeilen noch Sterne noch fertig_am geändert', nach['runde'] == v['runde'] and nach['etappe'] == v['etappe'] and nach['sterne'] == v['sterne'], (v['etappe'], nach['etappe']))
    ende(kein)
    # g3: neue Runde ohne fällige Etappen: von np0 gleich „gemacht“, danach NP-Zeilen -> wieder offen, einmal fertig, keine doppelten Sterne
    neu(pkg); zeilen(pkg); d = dump(pkg)
    chk(G, f'{L} Runde nur mit NP-Zeilen: offen (nicht „gemacht“), ziel = Zeilen', d['runde'][0]['fertig'] is False and d['runde'][0]['ziel'] == len(d['etappe']) == 4, d['runde'])
    zl = zeilen(pkg)
    for i, (e, aid) in enumerate(zl):
        ans(pkg, aid, True); x = dump(pkg)
        chk(G, f'{L} NP-Frage {i + 1}/4: Runde fertig erst nach der letzten', x['runde'][0]['fertig'] is (i == len(zl) - 1), x['runde'])
    f1 = pkg.q("select fertig_am::text from schule.wdh_runde where lernender_id = 1"); zeilen(pkg); f2 = pkg.q("select fertig_am::text from schule.wdh_runde where lernender_id = 1")
    x = dump(pkg); chk(G, f'{L} erneutes Holen: fertig_am unverändert, keine zusätzlichen Zeilen/Sterne', f1 == f2 and len(x['etappe']) == 4 and wdh_sterne(x) == [] , (f1, f2, x['sterne']))
    ende(pkg)
    # g4: Runde mit fälliger Etappe plus NP-Zeilen: genau ein Wdh-Stern, Abschluss einmal
    neu(pkg, due=True); zl = zeilen(pkg); n_np = len([z for z in zl if z[1]])
    for e, aid in zl: ans(pkg, aid or 6005, True) if e != '1/e4' else ans(pkg, 4005, True)
    x = dump(pkg)
    chk(G, f'{L} fällige Etappen + NP-Zeilen: Runde fertig, Wdh-Sterne nur für die 2 fälligen, NP-Zeilen ohne Wdh-Stern', x['runde'][0]['fertig'] is True and len(wdh_sterne(x)) == 2 and n_np == 3, (x['runde'], x['sterne'], zl))
    ende(pkg)

def ohne_id(j):
    for a in j.get('antworten', []): a.pop('versuch_id', None)
    for k in ('lerntage_seit', 'ueberfaellig', 'frist_lerntage'): j.pop(k, None)   # gewollt anders (Hülle: Lerntage NACH dem Besprechungstag, Frist 7)
    return j
def gleich_ohne_runde(a, b): return a['karte'] == b['karte'] and a['sterne'] == b['sterne'] and a['versuch'] == b['versuch']
def gruppe_i(ref, pkg, kein, L, bis):
    G = 'i'
    # i1 Landung einer anderen Etappe (letzte nötige richtige Antwort, echte Landeregel) am selben Tag wie eine Nachprüf-Frage
    for art in ('richtig', 'falsch'):
        for reihe in ('Landung zuerst', 'Nachprüf-Frage zuerst'):
            for s in (ref, pkg):
                neu(s); s.q("insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, richtig, folge, eigene_loesungen, typen, schwer_ok) values (1, 1, 'e9', false, 5, 2, 5, '{x}', true)")
            aid = npaid(zeilen(pkg), '1/e1'); zeilen(ref)
            def landen(s): ans(s, 9005, True)
            for s in (pkg, ref):
                if reihe.startswith('Landung'): landen(s); np_antworten(pkg, ref, aid, art) if False else None
            if reihe.startswith('Landung'):
                for s in (pkg, ref): np_antworten_ein(s, aid, art)
            else:
                for s in (pkg, ref): np_antworten_ein(s, aid, art)
                for s in (pkg, ref): landen(s)
            d1, r1 = dump(pkg), dump(ref)
            chk(G, f'{L} Landung + NP {art} ({reihe}): Etappe e9 gelandet, Landungs-Bonus gebucht, in beiden gleich', kd(d1, '1/e9')['sitzt'] is True and kd(d1, '1/e9') == kd(r1, '1/e9') and [x for x in d1['sterne'] if x[0] == 'landung'] == [x for x in r1['sterne'] if x[0] == 'landung'] != [], (kd(d1, '1/e9'), kd(r1, '1/e9')))
            chk(G, f'{L} Landung + NP {art} ({reihe}): Sterne und Versuche wie ohne Paket; e1 nur Zähler/zuletzt', d1['sterne'] == r1['sterne'] and d1['versuch'] == r1['versuch'] and (art == 'falsch' or kd(d1) == kd(r1)) and (art == 'richtig' or (kd(d1)['wdh_fehler'] == 0 and kd(d1)['sitzt'] is True)), (kd(d1), kd(r1)))
            for s in (ref, pkg): ende(s)
    # i3 Wiederöffnen (Schwelle bis): falsche NP-Antwort trägt nicht bei, falsche echte Wiederholung weiter
    for s in (pkg, ref, kein):
        neu(s); s.q("update schule.karte_stand set wdh_fehler = 1, wdh_ab = now(), wdh_lerntage = 1, faellig_am = now() + interval '1 day' where lernziel = 'e1'")
        if bis != 2: s.q(f"insert into schule.regel values ('wdh_fehler_bis_offen', '{bis}', 'x')")
    aid = npaid(zeilen(pkg), '1/e1'); zeilen(ref); zeilen(kein)
    chk(G, f'{L} Schwelle {bis}: e1 mit wdh_fehler 1, heute nicht fällig, NP-Frage da', aid is not None and kd(dump(pkg))['wdh_fehler'] == 1)
    for s in (pkg, ref): ans(s, aid, False, 0, 1); ans(s, aid, False, 0, 2)
    p0, r0, k0 = kd(dump(pkg)), kd(dump(ref)), kd(dump(kein))
    chk(G, f'{L} Schwelle {bis}: falsche NP-Antwort trägt nicht bei (Paket wie Lauf ganz ohne die Antwort)', {c: p0[c] for c in TAKT} == {c: k0[c] for c in TAKT}, (p0, k0))
    chk(G, f'{L} Schwelle {bis}: ohne Paket würde die falsche NP-Antwort beitragen (Gegenprobe)', {c: r0[c] for c in TAKT} != {c: k0[c] for c in TAKT}, (r0, k0))
    offen = False
    for tg in range(1, 4):
        for s in (pkg, kein): tag(s, 1); zeilen(s)
        for s in (pkg, kein): ans(s, 1007, False, 0, 1); ans(s, 1007, False, 0, 2)
        p1, k1 = kd(dump(pkg)), kd(dump(kein))
        chk(G, f'{L} Schwelle {bis}: falsche echte Wiederholung Tag {tg}: Takt wie im Lauf ohne NP-Antwort (wdh_fehler {p1["wdh_fehler"]}, sitzt {p1["sitzt"]})', {c: p1[c] for c in TAKT} == {c: k1[c] for c in TAKT}, (p1, k1))
        if p1['sitzt'] is False: offen = True; break
    chk(G, f'{L} Schwelle {bis}: die falsche echte Wiederholung öffnet die Etappe wieder (nach {tg} Tag(en))', offen and tg == bis - 1, (tg, offen))
    for s in (pkg, ref, kein): ende(s)
    # i4 Flugtest über die echten Test-Trigger (versuch_test_wdh): fälliger Flugtest auf Etappe mit laufender Nachprüfung, nicht fälliger, falscher
    for art in ('richtig, e4 fällig und e1 nicht fällig (NP offen)', 'falsch'):
        for s in (ref, pkg):
            neu(s, due=True); s.q("insert into schule.aufgabe values (91004, 1, 'e4', 'test', 2, 'x', true, null, null, null, null, null, null, null, null), (91001, 1, 'e1', 'test', 2, 'x', true, null, null, null, null, null, null, null, null)")
            s.q("insert into schule.testsitzung values (1, 1, 'blocktest', 'laeuft', null)")
        zeilen(pkg); zeilen(ref); ri = art.startswith('richtig')
        for s in (ref, pkg):
            for a in (91004, 91001): s.q(f"insert into schule.versuch (lernender_id, aufgabe_id, testsitzung_id, client_id, antwort, richtig, hilfe, anlauf) values (1, {a}, 1, 'tt{a}', '{{\"r\": {str(ri).lower()}}}', {str(ri).lower()}, 0, 1)")
            s.q("update schule.testsitzung set status = 'abgeschlossen', abgeschlossen_am = now() where id = 1")
        d1, r1 = dump(pkg), dump(ref)
        chk(G, f'{L} Flugtest {art}: Karten, Sterne, Versuche wie ohne Paket', gleich_ohne_runde(d1, r1), [k for k in d1['karte'] if d1['karte'][k] != r1['karte'][k]])
        if ri: chk(G, f'{L} Flugtest {art}: e4 (fällig) Stufe + 1 mit Wdh-Stern, e1 (nicht fällig) Sprung ohne Stern', kd(d1, '1/e4')['wdh_stufe'] == 3 and kd(d1)['wdh_sprung'] == 1 and len(wdh_sterne(d1)) == 1, (kd(d1, '1/e4')['wdh_stufe'], kd(d1)['wdh_sprung'], d1['sterne']))
        npw = lambda s: s.q("select s.np::text from schule.cockpit_besprochen_stand(1) s where s.lernziel = 'e1'")
        chk(G, f'{L} Flugtest {art}: Nachprüfungs-Zählung (cockpit_besprochen_stand e1) wie ohne Paket', ohne_id(json.loads(npw(pkg))) == ohne_id(json.loads(npw(ref))), [(k, ohne_id(json.loads(npw(pkg))).get(k), ohne_id(json.loads(npw(ref))).get(k)) for k in json.loads(npw(pkg)) if ohne_id(json.loads(npw(pkg))).get(k) != ohne_id(json.loads(npw(ref))).get(k)])
        for s in (ref, pkg): ende(s)
def np_antworten_ein(s, aid, art):
    if art == 'richtig': ans(s, aid, True)
    else: ans(s, aid, False, 0, 1); ans(s, aid, False, 0, 2)

FUNKT = ['versuch_buchen(schule.versuch)', 'wdh_runde_holen(bigint,date)', 'wdh_aufgabe_waehlen(bigint,bigint,text,boolean)', 'cockpit_np_karten(bigint,bigint)', 'cockpit_nachpruefung(bigint,bigint,text,timestamptz,smallint,bigint[])', 'karte_buchen(bigint,bigint,boolean,smallint,timestamptz)']
def zust(s):
    m = s.q("select string_agg(md5(p.prosrc), ',' order by o.n) from unnest(array[" + ','.join("'schule.%s'" % f for f in FUNKT) + "]) with ordinality o(f, n) join pg_proc p on p.oid = to_regprocedure(o.f)")
    return (m, s.q("select count(*) from pg_trigger where tgrelid = 'schule.karte_stand'::regclass and not tgisinternal"), s.q("select count(*) from schule.regel where schluessel like 'cockpit_np_runde%'"),
            s.q("select count(*) from pg_attribute where attrelid = 'schule.wdh_runde_etappe'::regclass and attname = 'np_aufgabe_id' and not attisdropped"), s.q("select count(*) from pg_proc where pronamespace = 'schule'::regnamespace and proname like '%np0' or proname like 'np_runde%' or proname = 'karte_np_takt'"))
def gruppe_h(s, L, einsp, probe, rueck):
    G = 'h'; z0 = zust(s)
    o = s.q(probe, fail=False); chk(G, f'{L} Probe meldet PROBE OK', 'PROBE OK' in o, o[:300]); chk(G, f'{L} Probe ändert nichts', zust(s) == z0)
    s.q("create or replace function schule.karte_buchen(p_l bigint, p_aufgabe bigint, p_richtig boolean, p_hilfe smallint, p_zeit timestamptz) returns void language plpgsql set search_path = '' as $$ begin null; end $$"); zf = zust(s)
    o = s.q(einsp, fail=False); chk(G, f'{L} fremde karte_buchen: Abbruch, nichts geändert', 'ABBRUCH' in o and 'karte_buchen' in o and zust(s) == zf, o[:300])
    pf_sql = (LIVE / ('karte_buchen_wdh2.sql' if '090da56f' in z0[0] else 'karte_buchen.sql')).read_text(); s.q(pf_sql)
    chk(G, f'{L} karte_buchen wiederhergestellt', zust(s) == z0)
    o = s.q(einsp, fail=False); z1 = zust(s); chk(G, f'{L} Einspielen: eingespielt, fünf Hüllen (md5 geändert), np0-Funktionen da', 'ERROR' not in o and z1[0] != z0[0] and z1[4] != z0[4], o[:300])
    orig = dict(zip(['versuch_buchen', 'wdh_runde_holen', 'wdh_aufgabe_waehlen', 'cockpit_np_karten', 'cockpit_nachpruefung'], z0[0].split(',')))
    np0 = dict(r.split('|') for r in s.q("select replace(proname, '_np0', '') || '|' || md5(prosrc) from pg_proc where pronamespace = 'schule'::regnamespace and proname like '%\\_np0'").splitlines())
    chk(G, f'{L} Original-Funktionen als *_np0 byte-gleich erhalten (md5)', np0 == orig, (np0, orig))
    chk(G, f'{L} Hüllen nur für den Eigentümer (anon/authenticated/service_role ohne Recht)', s.q("select bool_or(has_function_privilege(r, f, 'execute')) from unnest(array['anon','authenticated','service_role']) r, unnest(array['schule.wdh_runde_holen(bigint,date)','schule.wdh_aufgabe_waehlen(bigint,bigint,text,boolean)','schule.cockpit_np_karten(bigint,bigint)','schule.np_runde_ergaenzen(bigint,date)']) f") == 'f')
    o = s.q(einsp, fail=False); chk(G, f'{L} Zweitlauf: schon eingespielt, nichts geändert', 'schon eingespielt' in o and zust(s) == z1, o[:300])
    o = s.q(probe, fail=False); chk(G, f'{L} Probe nach dem Einspielen: PROBE OK, nichts geändert', 'PROBE OK' in o and zust(s) == z1, o[:300])
    o = s.q(rueck, fail=False); chk(G, f'{L} Rücknahme: Funktionen (md5), Trigger, Regeln, np0 und Hilfsfunktionen wie vorher', 'ERROR' not in o and zust(s)[0] == z0[0] and zust(s)[1:3] == z0[1:3] and zust(s)[4] == z0[4], (o[:300], zust(s), z0))
    o = s.q(rueck, fail=False); chk(G, f'{L} zweite Rücknahme: Abbruch, nichts geändert', 'ABBRUCH' in o, o[:300])
    o = s.q(einsp, fail=False); chk(G, f'{L} Einspielen nach Rücknahme wieder möglich', zust(s)[0] == z1[0], o[:300])

def hauptlauf():
    start()
    kombis = [('kb alt', False, 'vorher', 2), ('kb WDH2 (vor dem Paket)', True, 'vorher', 2), ('kb WDH2 (nach dem Paket)', True, 'nachher', 2), ('kb WDH2, wdh_fehler_bis_offen=3', True, 'vorher', 3)]
    einsp = (T / 'aus/np_runde_einspielen.sql').read_text()
    for L, w2, reih, bis in kombis:
        ref = lade('npa', w2, False); pkg = lade('npb', w2, True, reih)
        kein = lade('npk', w2, False); spaet = lade('npc', w2, True, reih)
        spaet.q("drop trigger karte_np_takt on schule.karte_stand; create trigger karte_zz_np_takt before update on schule.karte_stand for each row execute function schule.karte_np_takt()")
        for fn in (gruppe_a, ):
            gruppe_a(ref, pkg, L, bis=bis)
        for fn in (gruppe_b, gruppe_c, gruppe_d, gruppe_e): fn(ref, pkg, L)
        gruppe_f(pkg, spaet, L)
        gruppe_g(ref, pkg, kein, L, einsp)
        gruppe_i(ref, pkg, kein, L, bis)
        gruppe_h(kein, L, einsp, (T / 'aus/np_runde_probe.sql').read_text(), (T / 'aus/np_runde_ruecknahme.sql').read_text())
        for x in (ref, pkg, kein, spaet): x.close()
        # Install-Reihenfolge: Paket zuerst, danach EINST-WDH2 (karte_buchen ersetzt): Bindung des Pakets prüft karte_buchen nicht
    print('ZAHL', ZAHL, 'FAIL', len(FAIL))
    for f in FAIL: print(f)
    return not FAIL
if __name__ == '__main__': sys.exit(0 if hauptlauf() else 1)
