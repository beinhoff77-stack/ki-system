"""Test des Austausch-Pakets Welle 1 (tools/vtest_sql.py --austausch w1): tools/tests/aus/vtest_w1_austausch{_probe,}.sql – sieben eingespielte Verstehens-Test-Aufgaben
(VT1A-031, VT1A-051, VT1B-027, VT1B-032, VT1B-037, VT2-098, VT2-038) werden nach dem Muster der Bestands-Berichtigung berichtigt: neue Aufgabe einfügen, alte sperren, Kennzeichen umhängen, nichts löschen
(Bericht inhalte/mathe-profi/vtest-1/bericht-welle1-nachbesserung.md).

Teil 1 (immer): Pakete auf dem Stand und deterministisch; Welle 1/2 eingefroren und auf dem Stand; genau die sieben Kennungen mit den Live-ids; kein DELETE im Paket;
  neue Plätze = alte + 100.
Teil 2 (nur mit lokalem Postgres; NACHBAU, NICHT die echte Datenbank), C und ICU de-DE: VTEST-S, Welle 1 (eingefrorenes Paket) eingespielt; Versuche an VT2-038;
  Paket mit den ids des Nachbaus (sonst byte-gleich); falsche Kennnummer -> Abbruch; laufende Sitzung -> Abbruch; Probe rollt zurück; Einspielen: 7 neu, 7 gesperrt,
  7 Kennzeichen umgehängt; alte Zeilen bis auf freigegeben unverändert; Versuche, Sitzungen, übrige Zeilen byteidentisch; Flugtest Schalter 0 unverändert, Schalter 1
  je Etappe genau eine (die neue) Verstehens-Aufgabe, gesperrte nie; Zweitlauf „schon berichtigt“.
Aufruf: python3 -I tools/tests/vtest_w1_austausch_test.py   (endet mit OK)
"""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import vtest_sql as W  # noqa: E402
import vtest_s_einspielen as VSE  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import bestand_berichtigung1_test as BT  # noqa: E402
import vtest_w1_test as W1  # noqa: E402
import vtest_w2_test as W2  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
K = ['VT1A-031', 'VT1A-051', 'VT1B-027', 'VT1B-032', 'VT1B-037', 'VT2-038', 'VT2-098']
err, wert, flug = W1.err, W1.wert, W1.flug


def teil1():
    for a in (['--austausch', 'w1'], ['--welle', '1', '--pakete'], ['--welle', '2', '--pakete']):
        p = W2.py('tools/vtest_sql.py', *a, '--pruefen')
        assert p.returncode == 0, (a, p.stderr[-500:])
    p = W2.py('tools/vtest_sql.py', '--welle', '1', '--pakete')
    assert p.returncode != 0 and 'eingefroren' in p.stderr, 'Welle 1 darf nicht neu geschrieben werden'
    e1, e2 = W.austausch_paket('w1', False), W.austausch_paket('w1', False)
    assert e1 == e2 == (AUS / 'vtest_w1_austausch.sql').read_text(encoding='utf-8'), 'nicht deterministisch'
    pr = (AUS / 'vtest_w1_austausch_probe.sql').read_text(encoding='utf-8')
    assert 'PROBELAUF bestanden' in pr and 'PROBELAUF' not in e1
    alt = e1[e1.index('create temp table vt_a'):e1.index('create temp table vt_x')]
    paare = re.findall(r"^    \('(VT[^']+)', (\d+), ", alt, re.M)
    assert sorted(paare) == sorted((k, str(W.AUSTAUSCH['w1']['ids'][k])) for k in K), paare
    neu = e1[e1.index('create temp table vt_x'):e1.index('update vt_x x set alt_id')]
    alt_nr = dict(re.findall(r"^    \('(VT[^']+)', \d+, \d+, '[^']+', 'test', \$vtj\$.*?\$vtj\$::jsonb, (-?\d+), ", alt, re.M))
    neu_nr = dict(re.findall(r"^    \('(VT[^']+)', null::bigint, \d+, '[^']+', 'test', \$vtj\$.*?\$vtj\$::jsonb, (-?\d+), ", neu, re.M))
    assert sorted(alt_nr) == sorted(neu_nr) == sorted(K) and all(int(neu_nr[k]) == int(alt_nr[k]) + W.PLATZ_VERSATZ for k in K), (alt_nr, neu_nr)
    assert not re.search(r'(?im)^\s*delete\s', e1 + pr), 'kein DELETE'
    assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', e1 + pr)
    md = {n: hashlib.md5((AUS / n).read_bytes()).hexdigest() for n in ('vtest_w1_austausch_probe.sql', 'vtest_w1_austausch.sql')}
    print(f'Teil 1: Pakete auf dem Stand und deterministisch {md}; Welle 1/2 eingefroren; 7 Kennungen mit Live-ids; neue Plätze = alte + 100; kein DELETE')


def teil2(icu):
    if icu: os.environ['RB_PG_ICU'] = icu
    else: os.environ.pop('RB_PG_ICU', None)
    pg = T.PG(T.pg_bin())
    try:
        BT.aufbauen(pg, [])
        W2.bestand(pg, list(W2.W1_EINHEITEN))
        pg.sql(VSE.kern_sql())
        pg.paket((AUS / 'vtest_w1_einspielen.sql').read_text(encoding='utf-8'))
        ids = {k: int(wert(pg, f"select aufgabe_id from schule.aufgabe_vtest where kennung = '{k}'")) for k in K}
        pr, ein = W.austausch_paket('w1', True, ids), W.austausch_paket('w1', False, ids)
        live = W.austausch_paket('w1', False)
        for k in K: live = live.replace(f"('{k}', {W.AUSTAUSCH['w1']['ids'][k]}, ", f"('{k}', {ids[k]}, ")
        assert live == ein, 'Testpaket unterscheidet sich vom gelieferten nicht nur in den ids'
        pg.sql(f"insert into schule.testsitzung (lernender_id, art, einheit_id, aufgaben, status, abgeschlossen_am) values (2, 'blocktest', 3, array[{ids['VT2-038']}], 'abgeschlossen', now());\n"
               f"insert into schule.versuch (lernender_id, aufgabe_id, client_id, antwort, richtig, anlauf, testsitzung_id, fehlbild_nr) values (2, {ids['VT2-038']}, 'a1', '{{}}', false, 1, "
               "(select max(id) from schule.testsitzung), 1);")
        sig = lambda t, wo='true': wert(pg, f"select md5(coalesce(string_agg(x::text, '|' order by x::text), '')) from schule.{t} x where {wo}")   # noqa: E731
        idl = ','.join(map(str, ids.values()))
        alt_ohne_frei = lambda: wert(pg, f"select md5(string_agg((to_jsonb(x) - 'freigegeben')::text, '|' order by x.id)) from schule.aufgabe x where id in ({idl})")   # noqa: E731
        mx = int(wert(pg, 'select max(id) from schule.aufgabe'))
        fest = lambda: (sig('aufgabe', f'id not in ({idl}) and id <= {mx}'), sig('aufgabe_fehlbild', f'aufgabe_id <= {mx}'), sig('aufgabe_regel', f'aufgabe_id <= {mx}'),   # noqa: E731
                        sig('aufgabe_vtest', "kennung not in ('" + "','".join(K) + "')"), sig('einheit'), sig('versuch'), sig('testsitzung'), alt_ohne_frei())
        alles = lambda: (sig('aufgabe'), sig('aufgabe_fehlbild'), sig('aufgabe_regel'), sig('aufgabe_vtest'), sig('einheit'), sig('versuch'), sig('testsitzung'))   # noqa: E731
        a0 = alles()
        flug0 = {e: flug(pg, e, 0) for e in (1, 3, 20, 44)}
        falsch = W.austausch_paket('w1', False, {**ids, 'VT2-098': ids['VT2-098'] + 1})
        out = err(pg.paket(falsch, erwartet_fehler='VTA1 ABBRUCH'))
        assert 'VT2-098' in out and ('nicht den eingespielten Inhalt' in out or 'Einheit/Etappe/Pool' in out), out[:400]
        out = pg.sql(f"insert into schule.testsitzung (lernender_id, art, einheit_id, aufgaben, status) values (2, 'blocktest', 20, array[{ids['VT1B-027']}], 'laeuft');\n"
                     f'do $rbpaket$ begin execute $rbpaketinhalt${ein}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='VTA1 ABBRUCH')
        assert 'laufende Testsitzung' in err(out), err(out)[:400]
        assert alles() == a0
        out = err(pg.paket(pr, erwartet_fehler='PROBELAUF bestanden'))
        assert 'PROBELAUF bestanden' in out and 'alt -> berichtigt | neu eingefügt 7, alte gesperrt 7, Kennzeichen umgehängt 7' in out, out[:800]
        assert alles() == a0
        f0 = fest()
        out = pg.paket(ein)
        m = re.search(r'neu eingefügt (\d+), alte gesperrt (\d+), Kennzeichen umgehängt (\d+), Fehlbilder neu (\d+), Regeln neu (\d+)', out)
        assert m and m.groups()[:3] == ('7', '7', '7') and 'eingespielt' in out, out[-800:]
        assert fest() == f0, 'übrige Zeilen, Versuche, Sitzungen oder die alten Zeilen (außer freigegeben) verändert'
        assert wert(pg, f"select count(*) from schule.aufgabe where id in ({idl}) and not freigegeben") == '7'
        neu_ids = {k: int(wert(pg, f"select aufgabe_id from schule.aufgabe_vtest where kennung = '{k}'")) for k in K}
        assert not set(neu_ids.values()) & set(ids.values())
        assert wert(pg, f"select antworttyp || '/' || coalesce(antworten::text, '-') from schule.aufgabe where id = {neu_ids['VT1B-027']}") == 'luecken/-'
        for e in (1, 3, 20, 44):
            assert flug(pg, e, 0) == flug0[e], e
            f1 = flug(pg, e, 1)
            assert not set(ids.values()) & set(f1) and len(f1) == len(flug0[e]), (e, f1)
            assert {x for x in neu_ids.values() if x in f1} == {neu_ids[k] for k in K if int(wert(pg, f"select einheit_id from schule.aufgabe where id = {neu_ids[k]}")) == e}, e
        assert 'schon berichtigt, nichts geändert' in pg.paket(ein)
        print(f'[{icu or "C"}] falsche Kennnummer / laufende Sitzung -> Abbruch; Probe; Berichtigung: 7 neu, 7 gesperrt, 7 umgehängt, Fehlbilder {m.group(4)}, Regeln {m.group(5)}; '
              'übrige Zeilen und Versuche byteidentisch; Flugtest Schalter 0 unverändert, Schalter 1 nimmt die neuen; Zweitlauf nichts')
    finally:
        pg.ende()


def main():
    teil1()
    if T.pg_bin():
        alt = os.environ.get('RB_PG_ICU')
        try:
            for icu in (None, 'de-DE'): teil2(icu)
        finally:
            if alt is None: os.environ.pop('RB_PG_ICU', None)
            else: os.environ['RB_PG_ICU'] = alt
    print('OK')


if __name__ == '__main__':
    main()
