#!/usr/bin/env python3
"""Tests der H3-Lücken-Pakete Tranche 3/4 (je Einheit 6 Dateien: Paket U und Paket S, je Probe/Einspielen/Rücknahme) am lokalen PostgreSQL-16-Nachbau (h3_luecken_t3_nachbau.py).
Voraussetzung: laufender Server (PGHOST/PGPORT/PGUSER). Die Vorlage-Datenbank h3_tpl3 baut der Test selbst. Keine echte Datenbank, keine Lerndaten.
Aufruf: python3 -I tools/tests/h3_luecken_t3_test.py [Einheit ...] [--ohne-ordnungen | --nur-ordnungen] [--teil=i/n]   (H3_SUF=<Kürzel> gibt jedem Lauf eigene Datenbanknamen; --teil verteilt die Reihenfolgen auf n Läufe)
Jeder Fall läuft in einer frischen Kopie (createdb -T h3_tpl3). Fingerabdruck = md5 je Tabelle über alle Zeilen. Abbruch-Tests verlangen Rückgabewert != 0 und die Kennung ABBRUCH."""
import hashlib, itertools, json, os, re, subprocess, sys, time
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
AUS = W / 'tools/tests/aus'
PG = ['-h', os.environ.get('PGHOST', '/tmp'), '-p', os.environ.get('PGPORT', '54329')]
SU = ['-U', os.environ.get('PGUSER', 'postgres')]
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t3 as G  # noqa: E402
import h3_luecken_t3_nachbau as NB  # noqa: E402
N = {'ok': 0, 'bad': 0}; ZEIT = {}
KEYS = [a for a in sys.argv[1:] if a in G.CFG] or list(G.FERTIG)
SUF = os.environ.get('H3_SUF', '')   # eigener Namensraum je Lauf (mehrere Läufe nebeneinander)
TPL = 'h3_tpl3' + SUF


class Werkzeugfehler(Exception):
    pass


def sh(args, **kw): return subprocess.run(args, capture_output=True, text=True, **kw)


def psql_rc(db, sql=None, f=None, user=None):
    a = ['psql'] + PG + (['-U', user] if user else SU) + ['-d', db, '-X', '-v', 'ON_ERROR_STOP=1', '-At']
    t0 = time.time(); r = sh(a + (['-f', str(f)] if f else ['-c', sql]))
    if f: ZEIT[Path(f).name] = max(ZEIT.get(Path(f).name, 0), time.time() - t0)
    return r.returncode, re.split(r'\n(?:CONTEXT|QUERY):', (r.stdout + r.stderr).strip())[0]   # ohne den zitierten Pakettext


def psql_ok(db, sql=None, f=None):
    rc, t = psql_rc(db, sql, f)
    if rc != 0: raise Werkzeugfehler(f'psql rc={rc}: {t[:300]}')
    return t


def neu(db):
    db = db + SUF if not db.endswith(SUF) or not SUF else db
    sh(['dropdb'] + PG + SU + ['--if-exists', db]); r = sh(['createdb'] + PG + SU + ['-T', TPL, db])
    if r.returncode != 0: raise Werkzeugfehler(r.stderr)
    return db


FPQ = """select string_agg(t || '=' || h, ' ' order by t) from (select c.relname t, (xpath('/row/c/text()', query_to_xml(format('select md5(coalesce(string_agg(md5(x::text), ''|'' order by md5(x::text)), '''')) c from schule.%I x', c.relname), false, true, '')))[1]::text h
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r') q"""


def fp(db):
    t = psql_ok(db, FPQ)
    if not re.fullmatch(r'([a-z_0-9]+=[0-9a-f]{32}\s?)+', t): raise Werkzeugfehler('fp: unerwartete Ausgabe: ' + t[:80])
    return dict(x.split('=') for x in t.split())


def anders(a, b): return sorted(k for k in a if a[k] != b[k])


def check(name, cond, info=''):
    N['ok' if cond else 'bad'] += 1
    if not cond: print('  FEHLER ' + name + (('  [' + str(info).replace(chr(10), ' ')[-400:] + ']') if info else ''))
    return cond


def Z(key, p, m): return AUS / f"h3_luecken_t3_e{key}_{p}_{m}.sql"
def probe_ok(rc, t): return rc != 0 and 'PROBELAUF bestanden' in t and 'ABBRUCH' not in t
def abbruch(rc, t, wort=''): return rc != 0 and 'ABBRUCH' in t and 'PROBELAUF' not in t and wort in t
FNQ = r"""select coalesce(jsonb_object_agg(p.oid::regprocedure::text, md5(pg_get_functiondef(p.oid))), '{}'::jsonb)::text from pg_proc p join pg_namespace n on n.oid = p.pronamespace
   where n.nspname in ('schule', 'api') and p.prokind = 'f' and pg_get_functiondef(p.oid) ~ 'schule\.(aufgabe|aufgabe_regel|aufgabe_fehlbild)\M'"""


def nb_text(db, s):
    """Paket-Text fuer den Nachbau: GENAU die eine Zeile der Funktionsbindung (v_fn) wird durch die Werte des Nachbaus ersetzt (der Nachbau hat nicht alle 103 Funktionen der Datenbank).
    Alles andere bleibt Byte fuer Byte gleich (geprueft). Die echte Bindung pruefen die Tests in bindung()."""
    z = [i for i, x in enumerate(s.split('\n')) if x.startswith(G.FUNK_ZEILE)]
    if not z: return s
    assert len(z) == 1
    a = s.split('\n'); a[z[0]] = G.FUNK_ZEILE + "'" + json.dumps(json.loads(psql_ok(db, FNQ)), separators=(',', ':')).replace("'", "''") + "'::jsonb;"
    t = '\n'.join(a); assert [x for x, y in zip(s.split('\n'), a) if x != y] == [s.split('\n')[z[0]]]
    return t


def Znb(db, key, p, m):
    d = Path(f'/tmp/h3t3nb{SUF}_{db}'); d.mkdir(exist_ok=True); os.chmod(d, 0o755); q = d / Z(key, p, m).name; q.write_text(nb_text(db, Z(key, p, m).read_text(encoding='utf-8')), encoding='utf-8'); return q


def lauf(db, key, p, m, user=None, echt=False):
    if echt: return psql_rc(db, f=Z(key, p, m), user=user)
    q = Znb(db, key, p, m); os.chmod(q, 0o644); r = psql_rc(db, f=q, user=user); q.unlink(); return r
def ok(rc, t): return rc == 0 and 'ABBRUCH' not in t
TRGQ = """select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')"""


def vorlage():
    sql = Path('/tmp/h3_t3_nachbau' + SUF + '.sql')
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        print(NB.N1.DDL); print('drop function schule.aufgabe_zaehlt(schule.aufgabe) cascade; drop function schule.wd_regel(text, integer) cascade;'); print(NB.echt_sql()); print(NB.daten_sql(KEYS))
    sql.write_text(buf.getvalue(), encoding='utf-8')
    # Auflage 2243 C: die zwei ausdruecklich gebundenen Funktionen mit ihren echten Texten (pg_get_functiondef der Datenbank, tools/tests/h3_t3_live2), damit die Paketpruefung auf sie im Nachbau greift
    sql.write_text(sql.read_text(encoding='utf-8') + '\nset check_function_bodies = off;\n' + '\n'.join((W / 'tools/tests/h3_t3_live2' / f).read_text(encoding='utf-8').rstrip().rstrip(';') + ';' for f in ('uebung_pruefen_intern.sql', 'wdh_aufgabe_waehlen.sql')) + '\nreset check_function_bodies;\n', encoding='utf-8')
    sh(['dropdb'] + PG + SU + ['--if-exists', TPL]); sh(['createdb'] + PG + SU + [TPL]); psql_ok(TPL, f=sql)
    check('Nachbau: Auslöser-md5 = Paketkonstante (= Datenbank)', psql_ok(TPL, TRGQ) == G.TRG_MD5)
    ist = dict(x.split('|', 1) for x in psql_ok(TPL, "select p.proname || '|' || md5(pg_get_functiondef(p.oid)) || ',' || length(pg_get_functiondef(p.oid)) from pg_proc p where p.pronamespace = 'schule'::regnamespace").split('\n'))
    for n_ in ('antwort_bewerten', 'fehlbild_finden', 'fehlbild_probeantwort', 'aufgabe_schwer_zaehlt', 'aufgabe_zaehlt', 'wd_regel', 'karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig'):
        m, l = G.DB['gemeinsam']['funktionen_md5_def'][n_]
        check(f'Nachbau: {n_} md5/Länge von pg_get_functiondef = Datenbank', ist.get(n_) == f'{m},{l}', ist.get(n_))


def dateien(key):
    G.use(key)
    for p in ('u', 's'):
        t = {m: Z(key, p, m).read_bytes() for m in ('probe', 'einspielen', 'ruecknahme')}
        for m, b in t.items():
            s = b.decode('utf-8')
            check(f'{key} {p}_{m}: unter 400 000 Bytes, LF, eine do-Anweisung, kein exception-Block', len(b) < 400000 and b'\r' not in b and len(re.findall(r'(?m)^do \$', s)) == 1 and not re.search(r'(?im)^\s*exception\b', s) and s.rstrip().endswith(('$h3u$;', '$h3s$;')), len(b))
            check(f'{key} {p}_{m}: Wächter Transaktions-ID und Zeitgrenze', 'pg_current_xact_id_if_assigned() is not null' in s and "'statement_timeout', '120s'" in s)
        a, b = t['probe'].decode().split('\n'), t['einspielen'].decode().split('\n')
        d = [(x, y) for x, y in zip(a, b) if x != y]
        check(f'{key} {p}: Probe und Einspielen nur in v_probe (und der Kopfzeile) verschieden', len(a) == len(b) and len(d) == 2 and d[0][0].startswith('-- ') and d[1] == ('  v_probe boolean := true;', '  v_probe boolean := false;'), d)
    check(f'{key}: Erzeuger --pruefen deckungsgleich', all((AUS / n_).read_text(encoding='utf-8') == s for n_, s in G.bauen(key).items()))


def kette(key, user=None, db=None):
    """Probe, Einspielen, Zweitlauf, Rücknahme bis zum Ausgangszustand, Wiedereinspielen"""
    G.use(key); u = ' (Nicht-Superuser)' if user else ''; db = db or neu('h3t3_k' + key); f0 = fp(db); e = G.P['eid']; lzs = "array['" + "','".join(G.P['lz']) + "']"
    rc, t = lauf(db, key, 'u', 'probe', user); check(f'{key} U Probe bestanden{u}', probe_ok(rc, t), t); check(f'{key} U Probe ändert nichts{u}', fp(db) == f0)
    if not user:
        rc, t = lauf(db, key, 's', 'probe'); check(f'{key} S vor U: Abbruch', abbruch(rc, t, 'erst Paket'), t)
        rc, t = lauf(db, key, 's', 'einspielen'); check(f'{key} S Einspielen vor U: Abbruch, nichts geändert', abbruch(rc, t) and fp(db) == f0, t)
        rc, t = lauf(db, key, 'u', 'ruecknahme'); check(f'{key} U Rücknahme im Ausgangszustand: nichts zu tun', rc == 0 and 'nichts zu tun' in t and fp(db) == f0, t)
        rc, t = lauf(db, key, 's', 'ruecknahme'); check(f'{key} S Rücknahme im Ausgangszustand: nichts zu tun', rc == 0 and 'nichts zu tun' in t and fp(db) == f0, t)
    rc, t = lauf(db, key, 'u', 'einspielen', user); f1 = fp(db)
    check(f'{key} U eingespielt{u}', ok(rc, t) and 'eingespielt' in t, t); check(f'{key} U ändert nur aufgabe, aufgabe_regel, aufgabe_fehlbild{u}', anders(f0, f1) == ['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel'], anders(f0, f1))
    q = psql_ok(db, f"select count(*) || ',' || count(*) filter (where a.freigegeben) || ',' || (select count(*) from schule.aufgabe_regel r join schule.aufgabe b on b.id = r.aufgabe_id where b.einheit_id = {e} and b.variante_gruppe = any({lzs})) || ',' || (select count(*) from schule.aufgabe_fehlbild r join schule.aufgabe b on b.id = r.aufgabe_id where b.einheit_id = {e} and b.variante_gruppe = any({lzs})) from schule.aufgabe a where a.einheit_id = {e} and a.variante_gruppe = any({lzs})")
    check(f'{key} nach U: alle Aufgaben unsichtbar, Regel und Fehlbilder vollständig{u}', q == f"{len(G.P['rows'])},0,{len(G.P['rows'])},{len(G.P['fb'])}", q)
    check(f'{key} nach U: Etappen-Ziel der neuen Etappen noch 2 (keine sichtbare Übung){u}', psql_ok(db, f"select bool_and(schule.karte_ziel({e}, l) = 2) from unnest({lzs}) l") == 't')
    rc, t = lauf(db, key, 'u', 'einspielen', user); check(f'{key} U Zweitlauf: erkennt neu, ändert nichts{u}', ok(rc, t) and '"zustand_vorher": "neu"' in t and fp(db) == f1, t)
    rc, t = lauf(db, key, 'u', 'probe', user); check(f'{key} U Probe nach dem Einspielen{u}', probe_ok(rc, t) and fp(db) == f1, t)
    rc, t = lauf(db, key, 's', 'probe', user); check(f'{key} S Probe bestanden, ändert nichts{u}', probe_ok(rc, t) and fp(db) == f1, t)
    rc, t = lauf(db, key, 's', 'einspielen', user); f2 = fp(db)
    soll = ['aufgabe', 'einheit', 'etappe_text', 'reise_stadt'] + (['aufgabe_nicht_schwer'] if G.P['ns'] else [])
    check(f'{key} S eingespielt{u}', ok(rc, t) and 'eingespielt' in t, t); check(f'{key} S ändert nur {sorted(soll)}{u}', anders(f1, f2) == sorted(soll), anders(f1, f2))
    q = psql_ok(db, f"select md5(inhalt::text) || ',' || status || ',' || (select count(*) from schule.aufgabe a where a.einheit_id = {e} and a.variante_gruppe = any({lzs}) and a.freigegeben) from schule.einheit where id = {e}")
    check(f'{key} nach S: Inhalt md5 wie berechnet, freigegeben, alle Aufgaben sichtbar{u}', q == f"{G.P['m_neu']},freigegeben,{len(G.P['rows'])}", q)
    q = psql_ok(db, f"select string_agg(s.lernziel, ',' order by s.reihenfolge) from schule.reise_stadt s where s.land_id = {G.P['land']} and s.art = 'etappe'")
    check(f'{key} nach S: Städte laufen wie die Etappen{u}', q == ','.join(x['lernziel'] for x in G.P['inhalt_neu']['etappen']), q)
    for lb in G.P['landbar']:
        q = psql_ok(db, f"select schule.karte_ziel({e}, '{lb['l']}') || ',' || schule.karte_typen_noetig({e}, '{lb['l']}') || ',' || schule.karte_schwer_noetig({e}, '{lb['l']}') || ',' || (select count(*) from schule.aufgabe a where a.einheit_id = {e} and a.variante_gruppe = '{lb['l']}' and a.pool = 'uebung' and a.stufe = 3 and a.typ = any(array{list(G.SCHWER)}) and schule.aufgabe_schwer_zaehlt(a))")
        check(f"{key} nach S: {lb['l']} landbar (Ziel {lb['z']}, 2 Typen, schwere Übungen {len(lb['s1'])}){u}", q == f"{lb['z']},{lb['t']},true,{len(lb['s1'])}", q)
    rc, t = lauf(db, key, 's', 'einspielen', user); check(f'{key} S Zweitlauf: erkennt neu, ändert nichts{u}', ok(rc, t) and '"zustand_vorher": "neu"' in t and fp(db) == f2, t)
    rc, t = lauf(db, key, 'u', 'einspielen', user); check(f'{key} U nach S: erkennt neu, ändert nichts{u}', ok(rc, t) and fp(db) == f2, t)
    rc, t = lauf(db, key, 'u', 'ruecknahme', user); check(f'{key} U Rücknahme bei sichtbaren Etappen: Abbruch{u}', abbruch(rc, t, 'erst Rücknahme') and fp(db) == f2, t)
    rc, t = lauf(db, key, 's', 'ruecknahme', user); check(f'{key} S Rücknahme: Zustand wie nach U (md5-gleich){u}', ok(rc, t) and fp(db) == f1, (t, anders(f1, fp(db))))
    rc, t = lauf(db, key, 'u', 'ruecknahme', user); check(f'{key} U Rücknahme: Ausgangszustand md5-gleich{u}', ok(rc, t) and fp(db) == f0, (t, anders(f0, fp(db))))
    for p in ('u', 's'):
        rc, t = lauf(db, key, p, 'einspielen', user); check(f'{key} Wiedereinspielen {p.upper()}{u}', ok(rc, t), t)
    f3 = fp(db); check(f'{key} nach Wiedereinspielen: gleiche Tabellen wie beim ersten Mal bis auf IDs{u}', anders(f0, f3) == sorted(set(anders(f0, f1)) | set(soll)), anders(f0, f3))
    return db


def abbrueche(key):
    G.use(key); e = G.P['eid']; th = G.P['th']; lz0 = G.P['lz'][0]; land = G.P['land']
    ida = f"(select min(id) from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz0}' and pool = 'uebung')"
    # Eingangszustand verändert: jedes Paket bricht ab und ändert nichts
    for name, sql, wort in (('Inhalt verändert', f"update schule.einheit set status = 'geprueft' where id = {e}; update schule.einheit set inhalt = inhalt || '{{\"x\": 1}}' where id = {e}; update schule.einheit set status = 'freigegeben' where id = {e}", 'Inhalt'),
                            ('Status geprueft', f"update schule.einheit set status = 'geprueft' where id = {e}", 'nicht freigegeben'),
                            ('Auslöser abgeschaltet', "alter table schule.aufgabe disable trigger aufgabe_schutz", 'Auslöser'),
                            ('Tabelle fehlt', "drop table schule.wdh_runde", 'Tabellen fehlt'),
                            ('Fremd-Aufgabe mit dem Schlüssel der neuen Etappe', f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool, freigegeben) values ({e}, {th}, '{lz0}', 'uebung', 1, '{lz0}', 'zahl', '{{\"text\": \"fremd\"}}', '{{\"wert\": 1}}', 1, 'uebung', false)", 'keinem erwarteten Zustand')):
        db = neu('h3t3_a' + key); psql_ok(db, sql); f = fp(db)
        for p, m in (('u', 'probe'), ('u', 'einspielen'), ('s', 'einspielen'), ('u', 'ruecknahme'), ('s', 'ruecknahme')):
            rc, t = lauf(db, key, p, m); check(f'{key} {name}: {p}_{m} bricht ab, nichts geändert', abbruch(rc, t, wort) and fp(db) == f, t)
    # nach U: Versuch / Stand / Sitzung auf den unsichtbaren Aufgaben sperrt S UND die U-Rücknahme
    for name, sql in (('Versuch auf neuer Aufgabe', f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) values (3, {ida}, true, now())"),
                      ('Erstwert auf neuer Aufgabe', f"insert into schule.cockpit_np_erstwert values (1, 3, {ida}, true)"),
                      ('Karten-Stand zur neuen Etappe', f"insert into schule.karte_stand values (3, {e}, '{lz0}', 1, 1, 0, false)"),
                      ('Zielstand zur neuen Etappe', f"insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht) values (3, {e}, '{lz0}', true)"),
                      ('Testsitzung mit neuer Aufgabe', f"insert into schule.testsitzung (lernender_id, einheit_id, aufgaben, art, status) select 3, {e}, jsonb_build_array({ida}), 'blocktest', 'abgeschlossen'"),
                      ('Misch-Ausgabe einer neuen Aufgabe', f"insert into schule.misch_ausgabe (lernender_id, aufgabe_id, einheit_id, lernziel) values (3, {ida}, {e}, 'x')")):
        db = neu('h3t3_a' + key); rc, t = lauf(db, key, 'u', 'einspielen'); psql_ok(db, sql); f = fp(db)
        rc, t = lauf(db, key, 's', 'probe'); check(f'{key} {name}: S Probe bricht ab', abbruch(rc, t, 'Versuche, Sitzungen oder Stände') and fp(db) == f, t)
        rc, t = lauf(db, key, 's', 'einspielen'); check(f'{key} {name}: S Einspielen bricht ab, nichts geändert', abbruch(rc, t, 'Versuche, Sitzungen oder Stände') and fp(db) == f, t)
        rc, t = lauf(db, key, 'u', 'ruecknahme'); check(f'{key} {name}: U Rücknahme gesperrt, nichts geändert', abbruch(rc, t, 'Rücknahme gesperrt') and fp(db) == f, t)
    # nach U: Fremdeingriffe an Stadt, Kann-Satz, Regel, Fehlbild
    for name, sql, pakete in (('GeoNames-Nr. schon vergeben', f"insert into schule.reise_stadt (art, land_id, name, breite, laenge, geonames_id, reihenfolge) values ('reserve', {land}, 'x', 1, 1, {G.P['staedte_neu'][0]['geonames_id']}, 1)", ('s',)),
                              ('Stadt des Landes verändert', f"update schule.reise_stadt set name = name || 'x' where id = {G.P['db']['staedte'][0][0]}", ('s',)),
                              ('Kann-Satz schon da', f"insert into schule.etappe_text values ({th}, '{lz0}', 'x', now())", ('s', 'ur')),
                              ('Regel einer neuen Aufgabe fehlt', f"update schule.einheit set status = 'geprueft' where id = {e}; delete from schule.aufgabe_regel where aufgabe_id = {ida}; update schule.einheit set status = 'freigegeben' where id = {e}", ('s', 'u', 'ur')),
                              ('Fehlbild zusätzlich', f"insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, wert, beschreibung) values ({ida}, 9, 'zahl', '123456', 'Prüfe x')", ('s', 'u', 'ur'))):
        db = neu('h3t3_a' + key); lauf(db, key, 'u', 'einspielen'); psql_ok(db, sql); f = fp(db)
        for p in pakete:
            rc, t = lauf(db, key, p[0], 'ruecknahme' if p == 'ur' else 'einspielen'); check(f'{key} {name}: {p} bricht ab, nichts geändert', abbruch(rc, t) and fp(db) == f, t)
    # nach S: Rücknahme-Sperren
    db0 = neu('h3t3_b' + key); lauf(db0, key, 'u', 'einspielen'); f1 = fp(db0); lauf(db0, key, 's', 'einspielen')
    global TPL
    alt_tpl = TPL; TPL = db0
    try:
        for name, sql, wort in (('Versuch', f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) values (3, {ida}, true, now())", 'versuch'),
                                ('Karten-Stand', f"insert into schule.karte_stand values (3, {e}, '{lz0}', 1, 1, 0, false)", 'karte_stand'),
                                ('Zielstand mit Fortschritt', f"insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht, status) values (3, {e}, '{lz0}', true, 'nachgewiesen')", 'lernziel_stand'),
                                ('Zielstand mit Sitzungsbezug', f"insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht, letzte_sitzung_id) values (3, {e}, '{lz0}', true, 5)", 'lernziel_stand'),
                                ('laufende Testsitzung der Einheit', f"insert into schule.testsitzung (lernender_id, einheit_id, aufgaben, art, status) values (3, {e}, '[]', 'blocktest', 'laeuft')", 'laufende Testsitzung'),
                                ('Wiederholung', f"insert into schule.wiederholung (lernender_id, aufgabe_id) values (3, {ida})", 'wiederholung'),
                                ('Stadt der neuen Etappe umbenannt', f"update schule.reise_stadt set name = 'x' where thema_id = {th} and lernziel = '{lz0}'", 'nicht wie im Paket'),
                                ('Kann-Satz geändert', f"update schule.etappe_text set kann = 'x' where thema_id = {th} and lernziel = '{lz0}'", 'nicht wie im Paket')):
            db = neu('h3t3_c' + key); psql_ok(db, sql); f = fp(db)
            rc, t = lauf(db, key, 's', 'ruecknahme'); check(f'{key} nach S, {name}: S Rücknahme gesperrt, nichts geändert', abbruch(rc, t, wort) and fp(db) == f, t)
            rc, t = lauf(db, key, 's', 'probe'); check(f'{key} nach S, {name}: S Probe (Zweitlauf) ' + ('bricht ab' if 'nicht wie im Paket' in wort else 'bestanden'), (abbruch(rc, t) if 'nicht wie im Paket' in wort else probe_ok(rc, t)) and fp(db) == f, t)
        db = neu('h3t3_c' + key); psql_ok(db, f"insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht) select l.id, {e}, z, true from schule.lernender l, unnest(array['" + "','".join(G.P['lz']) + "']) z")
        rc, t = lauf(db, key, 's', 'ruecknahme'); check(f'{key} nach S: unberührte offene Zielstände der neuen Etappen werden mit entfernt, sonst Zustand wie nach U', ok(rc, t) and f'"lernziel_stand_entfernt": {3 * len(G.P["lz"])}' in t and fp(db) == f1, (t, anders(f1, fp(db))))
    finally:
        TPL = alt_tpl


def waechter(key):
    G.use(key)
    for p, m in itertools.product(('u', 's'), ('probe', 'einspielen', 'ruecknahme')):
        db = neu('h3t3_w' + key); f = fp(db)
        s = nb_text(db, Z(key, p, m).read_text(encoding='utf-8')); q = Path('/tmp/h3t3_w' + SUF + '.sql'); q.write_text('begin;\ncreate temp table h3_x (a int);\ninsert into h3_x values (1);\n' + s + '\ncommit;\n', encoding='utf-8')
        rc, t = psql_rc(db, f=q); check(f'{key} {p}_{m}: Abbruch, wenn die Transaktion schon eine ID hat', abbruch(rc, t, 'Transaktions-ID') and fp(db) == f, t)
    # dokumentierter Aufruf: Text aus einer Tabelle lesen (wie nach net.http_get), md5 prüfen, per execute ausführen
    db = neu('h3t3_w' + key); psql_ok(db, 'create schema h3_post; create table h3_post.antwort (name text primary key, content text)')
    for p, m in itertools.product(('u', 's'), ('probe', 'einspielen', 'ruecknahme')):
        s = nb_text(db, Z(key, p, m).read_text(encoding='utf-8')); assert '$zz$' not in s
        psql_ok(db, f"insert into h3_post.antwort values ('{p}_{m}', $zz${s}$zz$)")
        check(f'{key} {p}_{m}: md5 des Textes in der Datenbank = md5 der Datei', psql_ok(db, f"select md5(content) from h3_post.antwort where name = '{p}_{m}'") == hashlib.md5(s.encode()).hexdigest())
    ruf = lambda n_: "begin; set local statement_timeout = '120s'; do $ruf$ declare t text; begin select content into t from h3_post.antwort where name = '%s'; if md5(t) is distinct from '%s' then raise exception 'md5 falsch'; end if; execute t; end $ruf$; commit;" % (n_, hashlib.md5(nb_text(db, Z(key, *n_.split('_')).read_text(encoding='utf-8')).encode()).hexdigest())
    f0 = fp(db)
    rc, t = psql_rc(db, ruf('u_probe')); check(f'{key} Aufruf über execute: U Probe', probe_ok(rc, t) and fp(db) == f0, t)
    rc, t = psql_rc(db, ruf('u_einspielen')); check(f'{key} Aufruf über execute: U Einspielen', ok(rc, t), t)
    rc, t = psql_rc(db, ruf('s_probe')); check(f'{key} Aufruf über execute: S Probe', probe_ok(rc, t), t)
    rc, t = psql_rc(db, ruf('s_einspielen')); check(f'{key} Aufruf über execute: S Einspielen', ok(rc, t), t)
    rc, t = psql_rc(db, ruf('s_ruecknahme')); check(f'{key} Aufruf über execute: S Rücknahme', ok(rc, t), t)
    rc, t = psql_rc(db, ruf('u_ruecknahme')); check(f'{key} Aufruf über execute: U Rücknahme, Ausgangszustand md5-gleich', ok(rc, t) and fp(db) == f0, t)


ENDQ = """select md5(concat_ws('#', (select string_agg(md5(e::text), ',' order by e.id) from schule.einheit e),
  (select string_agg(md5((to_jsonb(a) - 'id')::text || coalesce((select r.regel from schule.aufgabe_regel r where r.aufgabe_id = a.id), '') || coalesce((select string_agg((to_jsonb(f) - 'aufgabe_id' - 'am')::text, ';' order by f.nr) from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id), '')
     || coalesce((select n.schluessel || n.grund || n.quelle from schule.aufgabe_nicht_schwer n where n.aufgabe_id = a.id), '')), ',' order by a.einheit_id, a.variante_gruppe, a.reihenfolge, a.pool, md5(a.frage::text)) from schule.aufgabe a),
  (select string_agg(md5((to_jsonb(s) - 'id')::text), ',' order by s.land_id, s.art, s.reihenfolge) from schule.reise_stadt s), (select string_agg(t.thema_id || t.lernziel || t.kann, ',' order by t.thema_id, t.lernziel) from schule.etappe_text t)))"""
TEIL = (0, 1)
for _a in sys.argv[1:]:
    if _a.startswith('--teil='): TEIL = tuple(int(x) for x in _a[7:].split('/'))


def ordnungen(keys):
    """alle Reihenfolgen der Einheiten (je Einheit U dann S), danach alle Rücknahmen in umgekehrter und in gleicher Reihenfolge; Endzustände gleich"""
    end = None; n = 0
    for nr, perm in enumerate(itertools.permutations(keys)):
        if nr % TEIL[1] != TEIL[0]: continue
        db = neu('h3t3_o'); f0 = fp(db); gut = True
        for k in perm:
            for p in ('u', 's'):
                rc, t = lauf(db, k, p, 'einspielen'); gut &= ok(rc, t)
        f = psql_ok(db, ENDQ)   # Endzustand ohne laufende IDs und Zeitstempel: Inhalte der Einheiten, Aufgaben, Regeln, Fehlbilder, Städte, Kann-Sätze, Kennzeichnungen
        if end is None: end = f
        gut &= f == end
        for k in (perm if n % 2 else perm[::-1]):
            for p in ('s', 'u'):
                rc, t = lauf(db, k, p, 'ruecknahme'); gut &= ok(rc, t)
        gut &= fp(db) == f0; n += 1
        check(f'Reihenfolge {perm}: alles eingespielt, gleicher Endzustand, Rücknahme bis zum Ausgangszustand', gut)
    if TEIL[0] != 0: return n
    # verschränkt: erst alle U, dann alle S
    db = neu('h3t3_o'); f0 = fp(db); gut = True
    for p in ('u', 's'):
        for k in keys: rc, t = lauf(db, k, p, 'einspielen'); gut &= ok(rc, t)
    for p in ('s', 'u'):
        for k in keys: rc, t = lauf(db, k, p, 'ruecknahme'); gut &= ok(rc, t)
    check('verschränkt (alle U, dann alle S; zurück alle S, dann alle U): Ausgangszustand md5-gleich', gut and fp(db) == f0)
    return n


def bindung(key):
    """Auflage 2243 C: Funktionsbindung der Pakete U und S (md5 von pg_get_functiondef aller Funktionen, die Aufgaben lesen)"""
    G.use(key); fn = json.loads((W / 'tools/h3_nachweis/t3_funktionen.json').read_text(encoding='utf-8'))['funktionen']
    for p, m in itertools.product(('u', 's'), ('probe', 'einspielen', 'ruecknahme')):
        z = [x for x in Z(key, p, m).read_text(encoding='utf-8').split('\n') if x.startswith(G.FUNK_ZEILE)]
        if m == 'ruecknahme': check(f'{key} {p}_{m}: Rücknahme ohne Funktionsbindung (muss auch nach einem App-Update laufen)', z == [])
        else: check(f'{key} {p}_{m}: Funktionsbindung = {len(fn)} Funktionen wie SELECT 18.12. (t3_funktionen.json), darunter uebung_pruefen_intern 2ae0d814… und wdh_aufgabe_waehlen 2c3d5198…',
                    len(z) == 1 and json.loads(z[0][len(G.FUNK_ZEILE) + 1:-len("'::jsonb;")]) == fn and fn['schule.uebung_pruefen_intern(bigint,jsonb)'] == '2ae0d814a2afc3cb700610bc55b11745'
                    and fn['schule.wdh_aufgabe_waehlen(bigint,bigint,text,boolean)'] == '2c3d5198dfbd724c06d0349a22a01689')
    db = neu('h3t3_f' + key); f0 = fp(db)
    for p, m in (('u', 'probe'), ('u', 'einspielen')):
        rc, t = lauf(db, key, p, m, echt=True); check(f'{key} {p}_{m} UNVERÄNDERT am Nachbau (andere Funktionen als die Datenbank): Abbruch „Funktionen, die Aufgaben lesen, nicht wie geprüft“, nichts geändert', abbruch(rc, t, 'Funktionen, die Aufgaben lesen') and fp(db) == f0, t)
    rc, t = lauf(db, key, 'u', 'einspielen'); f1 = fp(db)
    rc, t = lauf(db, key, 's', 'probe', echt=True); check(f'{key} s_probe UNVERÄNDERT am Nachbau: Abbruch, nichts geändert', abbruch(rc, t, 'Funktionen, die Aufgaben lesen') and fp(db) == f1, t)
    fall = {'eine gebundene Funktion geändert (karte_ziel, nur ein Kommentar)': ("select pg_get_functiondef('schule.karte_ziel(bigint,text)'::regprocedure)", 'md5 anders'),
            'neue Funktion, die schule.aufgabe liest': ("create function schule.h3_neu_liest() returns bigint language sql as $f$ select count(*) from schule.aufgabe $f$", 'neu')}
    for name, (sql, wort) in fall.items():
        d = neu('h3t3_f' + key)
        q = Znb(d, key, 'u', 'probe')   # Bindung = Nachbau VOR der Änderung
        if 'karte_ziel' in name: psql_ok(d, psql_ok(d, sql).replace('$function$\n', '$function$\n-- geaendert\n', 1))
        else: psql_ok(d, sql)
        f = fp(d); os.chmod(q, 0o644); rc, t = psql_rc(d, f=q); q.unlink()
        check(f'{key} U Probe: {name} -> Abbruch ({wort}), nichts geändert', abbruch(rc, t, wort) and fp(d) == f, t)
    d = neu('h3t3_f' + key); q = Znb(d, key, 'u', 'einspielen')
    psql_ok(d, "select pg_get_functiondef('schule.uebung_pruefen_intern(bigint,jsonb)'::regprocedure)")
    psql_ok(d, psql_ok(d, "select pg_get_functiondef('schule.uebung_pruefen_intern(bigint,jsonb)'::regprocedure)").replace('$function$\n', '$function$\n-- ohne Sperre\n', 1))
    f = fp(d); os.chmod(q, 0o644); rc, t = psql_rc(d, f=q); q.unlink()
    check(f'{key} U Einspielen: uebung_pruefen_intern geändert -> Abbruch (Wertungssperre), nichts geändert', abbruch(rc, t, 'Wertungssperre') and fp(d) == f, t)


if __name__ == '__main__':
    vorlage()
    if '--nur-ordnungen' not in sys.argv:
        for k in KEYS:
            dateien(k); kette(k); kette(k, user='h3_app'); abbrueche(k); waechter(k); bindung(k)
    if '--ohne-ordnungen' not in sys.argv and len(KEYS) > 1: print('Reihenfolgen geprüft:', ordnungen(KEYS), 'Teil', TEIL)
    for d in sh(['psql'] + PG + SU + ['-d', 'postgres', '-At', '-c', "select datname from pg_database where datname like 'h3t3_%" + SUF + "'"]).stdout.split(): sh(['dropdb'] + PG + SU + [d])
    print('Laufzeit je Paket (längster Lauf, Sekunden):', {k: round(v, 2) for k, v in sorted(ZEIT.items()) if k.startswith('h3_luecken_t3')})
    print(f"ERGEBNIS: {N['ok']} OK, {N['bad']} Fehler (Einheiten {KEYS})")
    sys.exit(1 if N['bad'] else 0)
