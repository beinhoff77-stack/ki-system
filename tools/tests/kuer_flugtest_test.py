#!/usr/bin/env python3
"""Test fuer tools/kuer_flugtest.py (KF: Kuer-/Vertiefungs-Etappen sperren den ERSTEN Flugtest nicht mehr). Aufruf: python3 -I tools/tests/kuer_flugtest_test.py   (endet mit "ERGEBNIS KF: N OK, 0 Fehler")

Teil 1 (ohne Datenbank): Pakete aktuell, < 19000 Bytes, ein do-Block, kein begin/commit/exception, Probe = Einspielen bis auf v_probe, Ruecknahme stellt beide Texte byte-gleich her,
  Ausgangstexte md5-gleich zur Datenbank (18.12.2026), api.schule_test_starten (kuer_flugtest_live) md5-gleich.
Teil 2 (lokaler PostgreSQL 16, Wege-Nachbau tools/tests/h3_luecken_t3_wege_nachbau.py mit den ECHTEN Funktionstexten, Stand 17./18.12.2026; Einheiten 17, 25, 33, 60, 307 mit echtem Inhalt,
  Fuell-Aufgaben und Kinder erfunden): je Fall derselbe Ablauf im Stand ALT (heutige Texte) und NEU (Paket eingespielt), Landungen ueber die echte Antwort-Funktion, Testabschluss ueber
  test_antwort_intern/test_abschliessen_intern (echt). Beide Verstehens-Varianten (Regel verstehen_test_an 1 und 0; Einheit 33 mit zwei ersetzenden Testaufgaben in aufgabe_vtest).
Teil 3: Paketlauf (Probe, Einspielen, Zweitlauf, Ruecknahme-Probe, Ruecknahme byte-gleich, Abbruchfaelle, Tabellen unveraendert) als postgres und als Nicht-Superuser-Besitzerrolle.
KEINE echte Datenbank, keine Lerndaten.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
os.environ.setdefault('RB_PG_PORT', '55493')
import kuer_flugtest as K  # noqa: E402
import h3_luecken_t2_echt_test as E  # noqa: E402
import h3_luecken_t3_wege_nachbau as WN  # noqa: E402
import h3_luecken_t3_wege_test as WT  # noqa: E402

AUS = W / 'tools/tests/aus'
API = W / 'tools/tests/kuer_flugtest_live/api_schule_test_starten.sql'
check = E.check
ROLLE = 'paket_besitzer'
TX = K.texte()
M_ALT = [t[3] for t in TX]
M_NEU = [t[4] for t in TX]
ZAHLEN = {}


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


# ---------------- Teil 1 ----------------
def teil1():
    ps = dict(K.pakete())
    for n, t in ps.items():
        check(f'T1 {n}: aktuell, {len(t.encode())} Bytes < 19000', (AUS / n).read_text(encoding='utf-8') == t and len(t.encode('utf-8')) < 19000)
        code = re.sub(r'--[^\n]*', '', t)
        code_ohne_konst = re.sub(r'\$kf([vn]\d+)\$.*?\$kf\1\$', "''", code, flags=re.S)
        check(f'T1 {n}: ein do-Block, kein begin;/commit/rollback, kein exception when, keine drop/delete/update/insert ausserhalb der Ersatztexte',
              code.count('do $kf$') == 1 and not re.search(r'\b(begin\s*;|commit|rollback)\b', code_ohne_konst, re.I) and not re.search(r'exception\s+when|\bwhen\s+others', code_ohne_konst, re.I)
              and not re.search(r'\b(drop|delete|update|insert|truncate|alter)\b', code_ohne_konst, re.I) and 'pg_current_xact_id_if_assigned' in t)
    check('T1 Probe = Einspielen bis auf die Zeile v_probe', ps['kuer_flugtest_probe.sql'].replace('v_probe boolean := true;', 'v_probe boolean := false;') == ps['kuer_flugtest_einspielen.sql'])
    check('T1 Ruecknahme-Probe = Ruecknahme bis auf die Zeile v_probe', ps['kuer_flugtest_ruecknahme_probe.sql'].replace('v_probe boolean := true;', 'v_probe boolean := false;') == ps['kuer_flugtest_ruecknahme.sql'])
    check(f'T1 Ausgangstexte md5 = Datenbank 18.12.: {M_ALT}', M_ALT == ['70d15ceea0b61ee7a4d2ef3476ff6698', '61b22bb14e01ae6a076cf78e54ef4db1'])
    ok = True
    for i, (sig, alt, neu, _, _) in enumerate(TX):
        r = neu
        for f, a, n in K.ERSATZ:
            if f == i: r = r.replace(n, a)
        ok = ok and r == alt
    check('T1 Ruecknahme der Ersatzstellen ergibt die Ausgangstexte byte-gleich', ok)
    check('T1 api.schule_test_starten (Nachbau-Ergaenzung) md5 = Datenbank 30a6418a…', md5(API.read_text(encoding='utf-8')) == '30a6418a3ab603ad839de3691c7dc65a')


# ---------------- Hilfen ----------------
def paket(S, db, name, rolle=False):
    t = (AUS / name).read_text(encoding='utf-8')
    f = Path(S.pg.dir) / 'pk.sql'
    vor = f"\\set VERBOSITY verbose\nset role {ROLLE};\n" if rolle else ''
    f.write_text(vor + f"do $rbpaket$ begin execute $rbpaketinhalt${t}$rbpaketinhalt$; end $rbpaket$;\n", encoding='utf-8'); os.chmod(f, 0o644)
    p = subprocess.run([f'{S.pg.bin}/psql', '-h', S.pg.dir, '-p', S.pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-1', '-d', db, '-f', str(f)], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def fmd5(S, db):
    return S.ok(db, "select md5(pg_get_functiondef('schule.test_bereit(bigint,bigint)'::regprocedure)) || ',' || md5(pg_get_functiondef('schule.test_starten_intern(bigint,jsonb)'::regprocedure));").split(',')


def tab_fp(S, db):
    return S.ok(db, E.FPQ)


def kind(S, db, kid, e, gruppe='gym_by'):
    E.kind(S, db, kid, gruppe)
    blk = S.ok(db, f'select block_id from schule.einheit where id = {e}')
    S.ok(db, f"insert into schule.lerntag (lernender_id, fach, datum, zeitzone) select {kid}, 'Mathematik', current_date - n, 'Europe/Berlin' from generate_series(1, 8) n on conflict do nothing;"
             f"insert into schule.route (lernender_id, block_id, position, art, status) values ({kid}, {blk}, 3, 'normal', 'offen');")
    E.lesen(S, db, kid, e)


def lande(S, db, kid, e, lzs):
    for lz in lzs:
        assert E.lande(S, db, kid, e, lz), ('Landung', kid, e, lz)


def etappen(S, db, e):
    return [x for x in S.ok(db, f"select x->>'lernziel' from schule.einheit, jsonb_array_elements(inhalt->'etappen') x where id = {e}").split('\n') if x]


def pflicht(S, db, kid, e):
    return [x for x in S.ok(db, f"select unnest(schule.stufe_etappen({kid}, {e}))").split('\n') if x]


def lz_von(S, db, ids):
    if not ids: return []
    return sorted(S.ok(db, f"select variante_gruppe from schule.aufgabe where id in ({','.join(str(i) for i in ids)})").split('\n'))


def ids(r):
    return sorted(a['id'] for a in r.get('aufgaben', []))


def vt(S, db, an):
    S.ok(db, f"insert into schule.regel (schluessel, wert) values ('verstehen_test_an', '{1 if an else 0}'::jsonb) on conflict (schluessel) do update set wert = excluded.wert;")


def erwartet_ids(S, db, e, lzs, an):
    """Testaufgaben, die der Flugtest fuer die Etappen lzs ziehen muss (wie die heutige Auswahl, nur auf lzs beschraenkt)"""
    l = ','.join("'" + x + "'" for x in lzs)
    if an:
        q = (f"select q.id from (select a.id, k.ersetzt_test is not null ist_v, k.aufgabe_id is not null ist_neu, bool_or(k.ersetzt_test is not null) over (partition by a.variante_gruppe) ev,"
             f" row_number() over (partition by a.variante_gruppe, k.ersetzt_test is not null order by a.reihenfolge, a.id) rn from schule.aufgabe a left join schule.aufgabe_vtest k on k.aufgabe_id = a.id"
             f" where a.einheit_id = {e} and a.pool = 'test' and a.freigegeben and a.variante_gruppe in ({l})) q where case when q.ev then q.ist_v and q.rn = 1 else not q.ist_neu end")
    else:
        q = f"select a.id from schule.aufgabe a where a.einheit_id = {e} and a.pool = 'test' and a.freigegeben and a.variante_gruppe in ({l}) and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)"
    return sorted(int(x) for x in S.ok(db, q).split('\n') if x)


def abgeben_mit(S, db, sid, kid, falsch_lz=None):
    """echter Abschluss; Aufgaben der Etappe falsch_lz falsch beantwortet, alle anderen richtig"""
    for a in S.ok(db, f"select unnest(aufgaben) from schule.testsitzung where id = {sid};").split('\n'):
        lz = S.ok(db, f'select variante_gruppe from schule.aufgabe where id = {a}')
        ant = f"'{E.falsch_antwort(S, db, a)}'::jsonb" if lz == falsch_lz else f"(select {E.ANTW} from schule.aufgabe a where a.id = {a})"
        S.ok(db, f"select schule.test_antwort_intern({kid}, jsonb_build_object('sitzung_id', {sid}, 'aufgabe_id', {a}, 'antwort', {ant}));")
    return S.j(db, f"select schule.test_abschliessen_intern({kid}, jsonb_build_object('sitzung_id', {sid}))::text;")


def kopie(S, db, aid, neu_id, **ueber):
    d = json.dumps(dict({'id': neu_id}, **ueber))
    S.ok(db, f"insert into schule.aufgabe overriding system value select (jsonb_populate_record(null::schule.aufgabe, to_jsonb(a) || '{d}'::jsonb)).* from schule.aufgabe a where a.id = {aid};")


# ---------------- Aufbau ----------------
def aufbau(S):
    S.ok('postgres', 'create database basis')
    for s in WN.basis_sql(): S.ok('basis', s)
    S.ok('basis', '\n'.join(f"insert into schule.regel (schluessel, wert) values ('{k}', '{json.dumps(v)}'::jsonb) on conflict (schluessel) do update set wert = excluded.wert;" for k, v in WT.REGELN.items()))
    S.ok('basis', 'create schema if not exists api;\nset check_function_bodies = off;\n' + API.read_text(encoding='utf-8').rstrip() + ';')
    S.ok('basis', "insert into schule.block_thema (block_id, thema_id, reihenfolge) select e.block_id, e.thema_id, 1 from schule.einheit e where not exists (select 1 from schule.block_thema b where b.block_id = e.block_id and b.thema_id = e.thema_id) and e.block_id is not null;")
    # Nachbau-Korrektur: aufgabe_vtest.schema ist in der Datenbank boolean default false not null (Schema-Abfrage 17.12., luecke_wertung_schema.sql); im Wege-Geruest text
    if S.ok('basis', "select data_type from information_schema.columns where table_schema = 'schule' and table_name = 'aufgabe_vtest' and column_name = 'schema'") != 'boolean':
        S.ok('basis', "alter table schule.aufgabe_vtest alter column schema drop default; alter table schule.aufgabe_vtest alter column schema type boolean using coalesce(schema::boolean, false); "
                      "alter table schule.aufgabe_vtest alter column schema set default false; alter table schule.aufgabe_vtest alter column schema set not null;")
    # Verstehens-Variante: in Einheit 33 je eine ERSETZENDE Testaufgabe fuer die Pflicht-Etappe verknuepfen und die Kuer-Etappe bedingt (aufgabe_vtest.ersetzt_test)
    for lz, nid in (('verknuepfen', 990001), ('bedingt', 990002)):
        alt = S.ok('basis', f"select id from schule.aufgabe where einheit_id = 33 and pool = 'test' and variante_gruppe = '{lz}'")
        kopie(S, 'basis', alt, nid, reihenfolge=999)
        S.ok('basis', f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test) values ({nid}, 'kf-{lz}', {alt});")
    # Bindung: alle gebundenen Funktionen im Nachbau md5-gleich zur Datenbank
    ist = dict(x.split('|') for x in S.ok('basis', "select p.oid::regprocedure::text || '|' || md5(pg_get_functiondef(p.oid)) from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace)").split('\n'))
    soll = dict(K.ABH, **{K.FUNK[0][0]: M_ALT[0], K.FUNK[1][0]: M_ALT[1]})
    check(f'Nachbau: alle {len(soll)} gebundenen Funktionen (2 geaenderte + {len(K.ABH)} abhaengige) md5-gleich zur Datenbank 18.12.', all(ist.get(k) == v for k, v in soll.items()),
          [k for k, v in soll.items() if ist.get(k) != v])
    # laufender Test im Stand ALT (vor dem Paket gestartet): Kind 151, Einheit 60, alle 7 Etappen gelandet, Flugtest mit 7 Fragen laeuft
    kind(S, 'basis', 151, 60); lande(S, 'basis', 151, 60, etappen(S, 'basis', 60))
    r = E.start(S, 'basis', 151, 60); assert r.get('ok'), r
    ZAHLEN['laufend_vorher'] = r


def zwei(S):
    """Stand ALT und Stand NEU (Paket eingespielt, unveraenderter Dateitext) als Klone der Basis"""
    a = S.klon('basis'); n = S.klon('basis')
    rc, out = paket(S, n, 'kuer_flugtest_einspielen.sql')
    assert rc == 0 and 'KF Einspielen fertig' in out, out[-600:]
    return a, n


# ---------------- Teil 2: Verhalten ----------------
def faelle(S, an):
    tag = f'[verstehen_test_an={1 if an else 0}]'
    a, n = zwei(S)
    for d in (a, n): vt(S, d, an)
    R = {}

    def beide(f):
        return f(a), f(n)

    # F1: Einheit 25, nur Pflicht-Etappen
    def f1(d):
        kind(S, d, 101, 25); lande(S, d, 101, 25, etappen(S, d, 25)[:-1])
        o1 = E.start(S, d, 101, 25)
        lande(S, d, 101, 25, etappen(S, d, 25)[-1:])
        return o1, E.bereit(S, d, 101, 25), E.start(S, d, 101, 25)
    (a1, ab, as_), (n1, nb, ns) = beide(f1)
    check(f'{tag} F1 Einheit 25 (nur Pflicht): eine Etappe offen -> ALT und NEU gleich gesperrt (etappen_offen, dieselbe Liste)', a1.get('grund') == n1.get('grund') == 'etappen_offen' and a1['offene_etappen'] == n1['offene_etappen'])
    check(f'{tag} F1 Einheit 25: alle gelandet -> test_bereit gleich, Flugtest mit denselben {len(ids(as_))} Fragen', ab == nb and as_.get('ok') and ids(as_) == ids(ns) and len(ids(as_)) == 8)

    # F2/F3: Einheit 60 (Kuer: punkte)
    def f2(d):
        kind(S, d, 111, 60); pf = pflicht(S, d, 111, 60)
        lande(S, d, 111, 60, pf)
        return pf, E.bereit(S, d, 111, 60), E.start(S, d, 111, 60)
    (pf, ab, as_), (_, nb, ns) = beide(f2)
    kuer = [x for x in etappen(S, a, 60) if x not in pf]
    check(f'{tag} F2 Einheit 60: Pflicht {len(pf)}, Kuer {kuer}; ALT: Kuer offen sperrt (etappen_offen = Kuer)', as_.get('grund') == 'etappen_offen' and [x['lernziel'] for x in as_['offene_etappen']] == kuer and not ab['test_bereit'])
    check(f'{tag} F2 Einheit 60 NEU: test_bereit = true, Flugtest startet sofort, Fragen genau die der Pflicht-Etappen ({len(ids(ns))}), keine Kuer-Frage',
          nb['test_bereit'] and nb['offene_etappen'] == [] and ns.get('ok') and ids(ns) == erwartet_ids(S, n, 60, pf, an) and not set(kuer) & set(lz_von(S, n, ids(ns))), (nb, ns))
    R['e60_weg'] = len(erwartet_ids(S, n, 60, etappen(S, n, 60), an)) - len(ids(ns))

    def f3(d):
        kind(S, d, 112, 60); lande(S, d, 112, 60, etappen(S, d, 60))
        return E.bereit(S, d, 112, 60), E.start(S, d, 112, 60)
    (ab, as_), (nb, ns) = beide(f3)
    check(f'{tag} F3 Einheit 60: Kuer gelandet -> ALT und NEU gleich, Kuer-Frage dabei ({len(ids(ns))} Fragen)', ab == nb and ids(as_) == ids(ns) and set(kuer) <= set(lz_von(S, n, ids(ns))))

    # F4/F5: Einheit 33 (5 Pflicht, 6 Kuer; ersetzende Testaufgaben fuer verknuepfen (Pflicht) und bedingt (Kuer))
    def f4(d):
        kind(S, d, 121, 33); pf = pflicht(S, d, 121, 33)
        lande(S, d, 121, 33, pf + ['venn'])
        return pf, E.bereit(S, d, 121, 33), E.start(S, d, 121, 33)
    (pf33, ab, as_), (_, nb, ns) = beide(f4)
    soll = erwartet_ids(S, n, 33, pf33 + ['venn'], an)
    check(f'{tag} F4 Einheit 33: ALT gesperrt durch die 5 nicht gelandeten Kuer-Etappen', as_.get('grund') == 'etappen_offen' and len(as_['offene_etappen']) == 5)
    check(f'{tag} F4 Einheit 33 NEU: startet; Fragen = Pflicht + gelandete Kuer venn ({len(soll)}), keine Frage der 5 offenen Kuer-Etappen; Verstehens-Auswahl wie bisher '
          f'(verknuepfen: {"ersetzende 990001" if an else "bisherige"} Aufgabe)', ns.get('ok') and ids(ns) == soll and (990001 in soll) == an and 990002 not in ids(ns) and nb['test_bereit'], (ns, soll))
    R['e33_weg'] = len(erwartet_ids(S, n, 33, etappen(S, n, 33), an)) - len(ids(ns))

    def f5(d):
        kind(S, d, 122, 33); lande(S, d, 122, 33, etappen(S, d, 33))
        return E.bereit(S, d, 122, 33), E.start(S, d, 122, 33)
    (ab, as_), (nb, ns) = beide(f5)
    check(f'{tag} F5 Einheit 33: alles gelandet -> ALT und NEU dieselben {len(ids(ns))} Fragen (Kuer bedingt: {"ersetzende 990002" if an else "bisherige"})',
          ab == nb and ids(as_) == ids(ns) and (990002 in ids(ns)) == an)

    # F6/F7: Einheit 307: gym_by leere Pflichtliste -> wie heute; rs_I alle Pflicht -> wie heute
    def f6(d):
        kind(S, d, 131, 307); et = etappen(S, d, 307); pfl = pflicht(S, d, 131, 307)
        lande(S, d, 131, 307, et[:-1]); o1 = (E.bereit(S, d, 131, 307), E.start(S, d, 131, 307))
        lande(S, d, 131, 307, et[-1:]); return pfl, o1, (E.bereit(S, d, 131, 307), E.start(S, d, 131, 307))
    (pfl, a1, a2), (_, n1, n2) = beide(f6)
    check(f'{tag} F6 Einheit 307 gym_by (stufe_etappen leer = {pfl}): eine Etappe offen -> ALT und NEU gleich gesperrt', pfl == [] and a1 == n1 and a1[1].get('grund') == 'etappen_offen')
    check(f'{tag} F6 Einheit 307 gym_by: alles gelandet -> ALT und NEU dieselben {len(ids(n2[1]))} Fragen (alle Testfragen wie heute)', a2[0] == n2[0] and ids(a2[1]) == ids(n2[1]) and len(ids(n2[1])) == 5)

    def f7(d):
        kind(S, d, 132, 307, 'rs_I'); et = etappen(S, d, 307)
        lande(S, d, 132, 307, et[:-1]); o1 = E.start(S, d, 132, 307)
        lande(S, d, 132, 307, et[-1:]); return o1, E.start(S, d, 132, 307)
    (a1, a2), (n1, n2) = beide(f7)
    check(f'{tag} F7 Einheit 307 rs_I (alle 5 Pflicht): ALT und NEU gleich (gesperrt, dann dieselben Fragen)', a1 == n1 and ids(a2) == ids(n2) and len(ids(n2)) == 5)

    # F8: Einheit 17 (8 Pflicht, 3 Kuer)
    def f8(d):
        kind(S, d, 141, 17); pf = pflicht(S, d, 141, 17); lande(S, d, 141, 17, pf)
        return pf, E.start(S, d, 141, 17)
    (pf17, as_), (_, ns) = beide(f8)
    check(f'{tag} F8 Einheit 17: ALT gesperrt (3 Kuer), NEU startet mit den {len(ids(ns))} Pflicht-Fragen', as_.get('grund') == 'etappen_offen' and len(as_['offene_etappen']) == 3
          and ns.get('ok') and ids(ns) == erwartet_ids(S, n, 17, pf17, an))
    R['e17_weg'] = len(erwartet_ids(S, n, 17, etappen(S, n, 17), an)) - len(ids(ns))

    # F9: laufender Test (vor dem Paket gestartet, 7 Fragen) bleibt unveraendert, auch wenn die Kuer-Etappe inzwischen wieder offen ist
    def f9(d):
        S.ok(d, "update schule.karte_stand set sitzt = false where lernender_id = 151 and einheit_id = 60 and lernziel = 'punkte';")
        return E.bereit(S, d, 151, 60), E.start(S, d, 151, 60)
    (ab, as_), (nb, ns) = beide(f9)
    v = ZAHLEN['laufend_vorher']
    check(f'{tag} F9 laufender Test: ALT und NEU liefern dieselbe Sitzung {v["sitzung_id"]} mit denselben {len(ids(v))} Fragen (auch die Kuer-Frage); test_bereit ALT = NEU',
          as_.get('sitzung_id') == ns.get('sitzung_id') == v['sitzung_id'] and ids(as_) == ids(ns) == ids(v) and ab == nb and ab['laeuft'])
    ab_a, ab_n = abgeben_mit(S, a, v['sitzung_id'], 151), abgeben_mit(S, n, v['sitzung_id'], 151)
    check(f'{tag} F9 laufender Test: Abschluss ALT und NEU gleich (richtig/gesamt/lernziele/einheit_abgeschlossen)',
          all(ab_a[k] == ab_n[k] for k in ('richtig', 'gesamt', 'lernziele', 'einheit_abgeschlossen', 'flug_geschafft')))

    # F10: Abschluss NEU ohne Kuer, spaeter Kuer gelandet -> kein Nachtragstest; neue Pflicht-Etappe -> Nachtragstest nur fuer sie
    kind(S, n, 161, 33); lande(S, n, 161, 33, pf33)
    r = E.start(S, n, 161, 33); ab = abgeben_mit(S, n, r['sitzung_id'], 161)
    kind(S, a, 162, 33); lande(S, a, 162, 33, etappen(S, a, 33))
    r2 = E.start(S, a, 162, 33); ab2 = abgeben_mit(S, a, r2['sitzung_id'], 162)
    lz161 = {x['lernziel']: (x['pflicht'], x['status']) for x in ab['lernziele']}
    check(f'{tag} F10 NEU Flugtest ohne Kuer bestanden: einheit_abgeschlossen und flug_geschafft wie ALT mit Kuer; ungetestete Kuer bleibt (pflicht=false, offen)',
          ab['einheit_abgeschlossen'] and ab['flug_geschafft'] and ab2['einheit_abgeschlossen'] and ab2['flug_geschafft'] and lz161['bedingt'] == (False, 'offen') and lz161['verknuepfen'] == (True, 'nachgewiesen'), (ab, ab2))
    lande(S, n, 161, 33, ['bedingt'])
    b, s = E.bereit(S, n, 161, 33), E.start(S, n, 161, 33)
    nt_n = S.j(n, 'select schule.nachtest_stand(161, 33)::text'); nt_a = S.j(a, 'select schule.nachtest_stand(162, 33)::text')
    check(f'{tag} F10 NEU: spaeter gelandete Kuer erzwingt KEINEN Nachtragstest (test_art null, Start: schon abgeschlossen); nachtest_stand gleich wie ALT ({nt_n.get("grund")})',
          b['test_art'] is None and not b['test_bereit'] and 'schon abgeschlossen' in s.get('fehler', '') and nt_n.get('grund') == nt_a.get('grund') and nt_n.get('faellig') == nt_a.get('faellig'), (b, s, nt_n, nt_a))
    # neue Pflicht-Etappe nach dem Flugtest (Nachtrag): Etappe neu_pf mit Aufgaben (Kopien von verknuepfen), in lernziele_pflicht
    for d in (a, n):
        S.ok(d, "set session_replication_role = replica; update schule.einheit set inhalt = jsonb_set(jsonb_set(inhalt, '{etappen}', inhalt->'etappen' || '[{\"lernziel\": \"neu_pf\", \"titel\": \"Neu\"}]'), "
                "'{bewertung,lernziele_pflicht}', inhalt#>'{bewertung,lernziele_pflicht}' || '[\"neu_pf\"]') where id = 33;")
        nid = 991000
        for aid in S.ok(d, "select id from schule.aufgabe where einheit_id = 33 and variante_gruppe = 'verknuepfen' and pool in ('uebung', 'test', 'korrektur') and id < 990000 order by id").split('\n'):
            nid += 1; kopie(S, d, aid, nid, variante_gruppe='neu_pf')
    bn, ba = E.bereit(S, n, 161, 33), E.bereit(S, a, 162, 33)
    check(f'{tag} F10 Nachtrag: neue Pflicht-Etappe sperrt in ALT und NEU gleich (offene_etappen = [neu_pf], test_art nachtrag); offene Kuer (NEU) sperrt nicht',
          [x['lernziel'] for x in bn['offene_etappen']] == ['neu_pf'] == [x['lernziel'] for x in ba['offene_etappen']] and bn['test_art'] == ba['test_art'] == 'nachtrag', (bn, ba))
    lande(S, n, 161, 33, ['neu_pf']); lande(S, a, 162, 33, ['neu_pf'])
    sn, sa = E.start(S, n, 161, 33), E.start(S, a, 162, 33)
    check(f'{tag} F10 Nachtragstest: NEU und ALT ziehen nur die Frage der neuen Pflicht-Etappe', sn.get('ok') and sa.get('ok') and lz_von(S, n, ids(sn)) == ['neu_pf'] == lz_von(S, a, ids(sa)), (sn, sa))

    # F11: Korrektur nach Fehler in einer Pflicht-Etappe: gleich
    kind(S, n, 171, 60); lande(S, n, 171, 60, pf); r = E.start(S, n, 171, 60); abn = abgeben_mit(S, n, r['sitzung_id'], 171, 'werte')
    kind(S, a, 172, 60); lande(S, a, 172, 60, etappen(S, a, 60)); r = E.start(S, a, 172, 60); aba = abgeben_mit(S, a, r['sitzung_id'], 172, 'werte')
    kn, ka = E.start(S, n, 171, 60, 'korrektur'), E.start(S, a, 172, 60, 'korrektur')
    check(f'{tag} F11 Korrektur: Fehler in Pflicht-Etappe werte -> NEU und ALT Korrektur nur fuer werte; einheit_abgeschlossen false in beiden',
          not abn['einheit_abgeschlossen'] and not aba['einheit_abgeschlossen'] and kn.get('ok') and lz_von(S, n, ids(kn)) == ['werte'] == lz_von(S, a, ids(ka)), (kn, ka))

    # F12: Zusatzflug (Thema als Zusatz eingeplant): kein Test, ALT und NEU gleich
    def f12(d):
        z0 = S.ok(d, "select zusatz::text from schule.thema where id = (select thema_id from schule.einheit where id = 60)")
        S.ok(d, "update schule.thema set zusatz = array['gym_by'] where id = (select thema_id from schule.einheit where id = 60);")
        kind(S, d, 181, 60); lande(S, d, 181, 60, pf)
        r = (E.bereit(S, d, 181, 60), E.start(S, d, 181, 60))
        S.ok(d, f"update schule.thema set zusatz = '{z0}' where id = (select thema_id from schule.einheit where id = 60);")
        return r
    (ab, as_), (nb, ns) = beide(f12)
    check(f'{tag} F12 Zusatzflug: ALT und NEU gleich (ohne_test, nichts_zu_testen)', ab == nb and as_ == ns and as_.get('grund') == 'nichts_zu_testen' and nb['ohne_test'])

    # F13: art 'bereit' schreibt nichts (NEU)
    vor = tab_fp(S, n)
    r = S.j(n, """select schule.test_starten_intern(111, '{"einheit_id": 60, "art": "bereit"}')::text""")
    check(f'{tag} F13 art bereit (NEU): liest nur (Tabellen-Fingerabdruck gleich), Antwort wie test_bereit', vor == tab_fp(S, n) and r.get('ok') and r.get('test_bereit') is not None)
    return R


# ---------------- Teil 3: Paketlauf ----------------
def rolle_einrichten(S, db):
    S.ok(db, f"do $r$ begin if not exists (select 1 from pg_roles where rolname = '{ROLLE}') then create role {ROLLE} nosuperuser nocreaterole nocreatedb nologin noinherit; end if; end $r$;\n" + """do $o$ declare r record; begin
  for r in select nspname from pg_namespace where nspname in ('schule', 'api', 'council') loop execute format('alter schema %I owner to paket_besitzer', r.nspname); end loop;
  for r in select c.oid::regclass::text n, c.relkind k from pg_class c where c.relnamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and c.relkind in ('r', 'p', 'v', 'm', 'S') and not exists (select 1 from pg_depend d where d.objid = c.oid and d.deptype in ('a', 'i') and d.classid = 'pg_class'::regclass and c.relkind = 'S') loop
    execute format('alter %s %s owner to paket_besitzer', case r.k when 'S' then 'sequence' when 'v' then 'view' when 'm' then 'materialized view' else 'table' end, r.n); end loop;
  for r in select p.oid::regprocedure::text n, p.prokind k from pg_proc p where p.pronamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) loop
    execute format('alter %s %s owner to paket_besitzer', case r.k when 'p' then 'procedure' else 'function' end, r.n); end loop;
  for r in select t.oid::regtype::text n from pg_type t where t.typnamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and t.typtype in ('e', 'd') loop
    execute format('alter type %s owner to paket_besitzer', r.n); end loop;
end $o$;""")


def paketlauf(S, rolle):
    tag = '[Nicht-Superuser]' if rolle else '[postgres]'
    d = S.klon('basis')
    if rolle:
        rolle_einrichten(S, d)
        check(f'{tag} Rolle {ROLLE}: kein Superuser, Besitzer aller Funktionen', S.ok(d, f"select rolsuper::text from pg_roles where rolname = '{ROLLE}'") == 'false'
              and S.ok(d, f"select count(*) from pg_proc where pronamespace = 'schule'::regnamespace and proowner <> '{ROLLE}'::regrole") == '0')
    eig = lambda: S.ok(d, "select string_agg(proowner::regrole::text || proconfig::text || coalesce(proacl::text, '-') || prosecdef, '|' order by oid) from pg_proc where oid in ('schule.test_bereit(bigint,bigint)'::regprocedure, 'schule.test_starten_intern(bigint,jsonb)'::regprocedure)")
    e0, fp0 = eig(), tab_fp(S, d)
    rc, out = paket(S, d, 'kuer_flugtest_probe.sql', rolle)
    check(f'{tag} Probe: PROBELAUF-Meldung, nichts geaendert', rc != 0 and 'PROBELAUF bestanden (KF Einspielen)' in out and fmd5(S, d) == M_ALT, out[-400:])
    rc, out = paket(S, d, 'kuer_flugtest_einspielen.sql', rolle)
    check(f'{tag} Einspielen: md5 neu {M_NEU}, Tabellen unveraendert, Eigenschaften gleich', rc == 0 and '"geaendert": true' in out and fmd5(S, d) == M_NEU and tab_fp(S, d) == fp0 and eig() == e0, out[-400:])
    check(f'{tag} Einspielen: Funktionstexte byte-gleich zum Erzeuger', S.ok(d, "select pg_get_functiondef('schule.test_bereit(bigint,bigint)'::regprocedure)") + '\n' == TX[0][2]
          and S.ok(d, "select pg_get_functiondef('schule.test_starten_intern(bigint,jsonb)'::regprocedure)") + '\n' == TX[1][2])
    rc, out = paket(S, d, 'kuer_flugtest_einspielen.sql', rolle)
    check(f'{tag} Zweitlauf Einspielen: schon im Zielzustand, nichts geschrieben', rc == 0 and '"schon_im_zielzustand": true' in out and fmd5(S, d) == M_NEU, out[-300:])
    rc, out = paket(S, d, 'kuer_flugtest_ruecknahme_probe.sql', rolle)
    check(f'{tag} Ruecknahme-Probe: PROBELAUF, nichts geaendert', rc != 0 and 'PROBELAUF bestanden (KF Ruecknahme)' in out and fmd5(S, d) == M_NEU, out[-300:])
    rc, out = paket(S, d, 'kuer_flugtest_ruecknahme.sql', rolle)
    ok = (S.ok(d, "select pg_get_functiondef('schule.test_bereit(bigint,bigint)'::regprocedure)") + '\n' == TX[0][1]
          and S.ok(d, "select pg_get_functiondef('schule.test_starten_intern(bigint,jsonb)'::regprocedure)") + '\n' == TX[1][1])
    check(f'{tag} Ruecknahme: alte Texte byte-gleich (md5 {M_ALT}), Tabellen und Eigenschaften unveraendert', rc == 0 and fmd5(S, d) == M_ALT and ok and tab_fp(S, d) == fp0 and eig() == e0, out[-300:])
    rc, out = paket(S, d, 'kuer_flugtest_ruecknahme.sql', rolle)
    check(f'{tag} Zweitlauf Ruecknahme: nichts zu tun', rc == 0 and '"schon_im_zielzustand": true' in out and fmd5(S, d) == M_ALT, out[-300:])
    # Abbruchfaelle
    S.ok(d, "set check_function_bodies = off;\n" + TX[0][2].rstrip() + ';')           # gemischter Zustand: nur test_bereit neu
    rc, out = paket(S, d, 'kuer_flugtest_einspielen.sql', rolle)
    check(f'{tag} Abbruch bei gemischtem Zustand (nur eine Funktion neu), nichts geaendert', rc != 0 and 'gemischter Zustand' in out and fmd5(S, d) == [M_NEU[0], M_ALT[1]], out[-300:])
    S.ok(d, "set check_function_bodies = off;\n" + TX[0][1].rstrip() + ';')
    st = S.ok(d, "select pg_get_functiondef('schule.stufe_etappen(bigint,bigint)'::regprocedure)")
    S.ok(d, st.replace('-- keine Liste festgelegt: alle Etappen', '-- keine Liste festgelegt: alle Etappen (geaendert)') + ';')
    rc, out = paket(S, d, 'kuer_flugtest_einspielen.sql', rolle)
    check(f'{tag} Abbruch, wenn eine abhaengige Funktion (stufe_etappen) abweicht, nichts geaendert', rc != 0 and 'abhaengige Funktion schule.stufe_etappen' in out and fmd5(S, d) == M_ALT, out[-300:])
    S.ok(d, st + ';')
    S.ok(d, "set check_function_bodies = off;\n" + TX[1][1].rstrip().replace("-- FT-A: nur lesen", "-- FT-A:  nur lesen") + ';')
    rc, out = paket(S, d, 'kuer_flugtest_einspielen.sql', rolle)
    check(f'{tag} Abbruch bei fremdem Ausgangstext (test_starten_intern weicht ab)', rc != 0 and 'weicht ab' in out, out[-300:])
    S.ok(d, "set check_function_bodies = off;\n" + TX[1][1].rstrip() + ';')
    f = Path(S.pg.dir) / 'xa.sql'
    f.write_text("insert into schule.regel (schluessel, wert) values ('kf_x', '1');\n" + f"do $rbpaket$ begin execute $rbpaketinhalt${(AUS / 'kuer_flugtest_einspielen.sql').read_text(encoding='utf-8')}$rbpaketinhalt$; end $rbpaket$;\n", encoding='utf-8'); os.chmod(f, 0o644)
    p = subprocess.run([f'{S.pg.bin}/psql', '-h', S.pg.dir, '-p', S.pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-1', '-d', d, '-f', str(f)], capture_output=True, text=True)
    check(f'{tag} Abbruch, wenn die Transaktion vorher geschrieben hat', p.returncode != 0 and 'Transaktions-ID' in p.stderr and fmd5(S, d) == M_ALT, p.stderr[-300:])


def main():
    teil1()
    S = E.Srv()
    R = {}
    try:
        aufbau(S)
        for an in (True, False):
            R[an] = faelle(S, an)
        paketlauf(S, False)
        paketlauf(S, True)
    finally:
        S.ende()
    print('ZAHLEN je Einheit (Testfragen, die im ersten Flugtest wegfallen, wenn keine Kuer gelandet ist): ' + json.dumps({('vt1' if k else 'vt0'): v for k, v in R.items()}))
    print(f"ERGEBNIS KF: {E.N['ok']} OK, {E.N['bad']} Fehler")
    sys.exit(1 if E.N['bad'] else 0)


if __name__ == '__main__':
    main()
