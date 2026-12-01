"""Test der Einspiel-Pakete Welle 1 „Verstehen in Tests“ (tools/vtest_sql.py --welle 1): tools/tests/aus/vtest_w1_{probe,einspielen}.sql und
vtest_w1_ueberschlag_{probe,einspielen}.sql. Fünf Einheiten (44, 41, 1, 20, 3), 125 Aufgaben aus inhalte/mathe-profi/vtest-1a, vtest-1b (gleichungen.bruch),
vtest-2 (zahlen.natuerlich, terme.umformen).

Teil 1 (immer): Pakete auf dem Stand (--pruefen), Zählung 125 / 25 Lernziele / 25 Schema-Kennzeichen (je Lernziel genau eines, nie die Test-Aufgabe),
  Inhalts-Commit in der Kopfzeile, kein BEGIN/COMMIT, keine Sperre/kein Statuswechsel im Paket, rr.ueberschlag nur im eigenen Paket.
Teil 2 (nur mit lokalem Postgres; NACHBAU wie tools/tests/vtest_sql_test.py mit dem Bestand der fünf Einheiten aus inhalte/themen – NICHT die echte Datenbank),
  in Kollation C und ICU de-DE: ohne VTEST-S Abbruch; Probelauf rollt zurück; Einspielen; Zweitlauf „fertig“; Regel-Paket vor den Aufgaben = Abbruch, danach
  Probe/Einspielen/Zweitlauf; Aufgaben-Paket nach dem Regel-Paket weiter „fertig“; Flugtest je Einheit: Schalter 0 = nur Bestand (wie vorher), Schalter 1 =
  je Verstehens-Lernziel genau die ersetzende Aufgabe; Bestand byteidentisch.
Aufruf: python3 -I tools/tests/vtest_w1_test.py   (endet mit OK)
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import vtest_pruefen as P  # noqa: E402
import vtest_sql as W  # noqa: E402
import vtest_s_einspielen as VSE  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import bestand_berichtigung1_test as BT  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
DATEIEN = ['vtest_w1_probe.sql', 'vtest_w1_einspielen.sql', 'vtest_w1_ueberschlag_probe.sql', 'vtest_w1_ueberschlag_einspielen.sql']


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/vtest_sql.py', '--welle', '1', '--pakete', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    gruppen, kontexte = W.welle_daten('1', [])
    texte = {n: (AUS / n).read_text(encoding='utf-8') for n in DATEIEN}
    assert len(gruppen) == 25 and sum(len(g['items']) for g in gruppen) == 125
    assert sorted({g['e'] for g in gruppen}) == [1, 3, 20, 41, 44]
    for g in gruppen:
        assert [it['pool'] for it in g['items']].count('test') == 1 and sum(it['schema'] for it in g['items']) == 1, g['gk']
        assert not any(it['schema'] and it['pool'] == 'test' for it in g['items']), g['gk']
    # Welle 1 ist eingespielt und eingefroren: Zahlen und Inhalts-Commit aus dem eingespielten Stand (die heutigen Quellen enthalten die Berichtigung --austausch w1)
    alt = json.loads(W.abzug(W.EINGEFROREN['1'], '--welle', '1', '--items-json'))
    assert sorted(k for k, x in W.items_json(gruppen).items() if x != alt[k]) == sorted(W.AUSTAUSCH['w1']['kennungen'])
    n_fb = sum(len(x['fb']) for x in alt.values())
    n_rg = sum(1 for x in alt.values() if x['regel'])
    quelle = W.EINGEFROREN['1'][:12]
    for n, t in texte.items():
        assert quelle and f'Inhalts-Commit {quelle}' in t, n
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', t), n
        assert ' exception when ' not in t.lower() and 'for update' not in t.lower() and 'advisory' not in t, n
        assert t.split('\n')[[i for i, z in enumerate(t.split('\n')) if not z.startswith('--')][0]].startswith("select set_config('lock_timeout'"), n
    e = texte['vtest_w1_einspielen.sql']
    assert 'freigegeben = false' not in e and "set status" not in e, 'keine Sperre, kein Statuswechsel'
    assert f"'aufgaben', 125, 'fehlbilder', {n_fb}, 'regeln', {n_rg}, 'schema', 25" in e
    assert texte['vtest_w1_ueberschlag_einspielen.sql'].count("'VT1A-04") == 4 and "'VT1A-050'" in texte['vtest_w1_ueberschlag_einspielen.sql']
    assert 'PROBELAUF bestanden' in texte['vtest_w1_probe.sql'] and 'PROBELAUF' not in e
    print(f'Teil 1: Pakete auf dem Stand (Inhalts-Commit {quelle}), 25 Lernziele, 125 Aufgaben, {n_fb} Fehlbilder, {n_rg} Regeln, 25 Schema-Kennzeichen (je Lernziel eines, nie Test)')
    return gruppen, texte, n_fb, n_rg


def err(out):
    """Text der Fehlermeldung (nur die ERROR-Zeile; psql gibt danach den Paket-Text mit aus, der die Meldungstexte ebenfalls enthält)."""
    z = [x for x in out.splitlines() if 'ERROR:' in x]
    assert z, out[-600:]
    return z[0]


def wert(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def bestand(pg):
    """Bestand der fünf Einheiten aus inhalte/themen (alle Pools), wie live über aufgaben_einfuegen."""
    k = P.kontext(runde='1a')
    for s in ('zahlen.potenzen_basis', 'zahlen.rechengesetze', 'gleichungen.bruch', 'zahlen.natuerlich', 'terme.umformen'):
        e = k['plan'][s]['id']
        th = json.loads((WURZEL / 'inhalte/themen' / f'{P.basis(s)}.json').read_text(encoding='utf-8'))
        rows = []
        for i, a in enumerate(th['aufgaben'], 1):
            r = {f: a[f] for f in P.FELDER if a.get(f) is not None}
            r['r'] = i
            rows.append(r)
        pg.sql(f"select schule.aufgaben_einfuegen({e}, $j${json.dumps(rows, ensure_ascii=False)}$j$::jsonb);")
    pg.sql("alter table schule.aufgabe disable trigger aufgabe_schutz;\nupdate schule.aufgabe a set thema_id = e.thema_id from schule.einheit e where e.id = a.einheit_id and a.thema_id is distinct from e.thema_id;\n"
           "alter table schule.aufgabe enable trigger aufgabe_schutz;")


def flug(pg, e, schalter):
    pg.sql(f"update schule.regel set wert = '{schalter}' where schluessel = 'verstehen_test_an';")
    out = wert(pg, f"select schule.test_starten_intern(1, '{{\"einheit_id\": {e}, \"art\": \"blocktest\"}}');\nrollback;")
    return [a['id'] for a in json.loads(out.splitlines()[0])['aufgaben']]


def teil2(gruppen, texte, n_fb, n_rg, icu):
    if icu: os.environ['RB_PG_ICU'] = icu
    else: os.environ.pop('RB_PG_ICU', None)
    pg = T.PG(T.pg_bin())
    name = icu or 'C'
    try:
        BT.aufbauen(pg, [])
        bestand(pg)
        probe, einsp, rp, re_ = (texte[n] for n in DATEIEN)
        assert 'erst VTEST-S einspielen' in err(pg.paket(einsp, erwartet_fehler='erst VTEST-S einspielen'))
        VSE_kern = VSE.kern_sql()
        pg.sql(VSE_kern)
        best = wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x")
        flug0 = {e: flug(pg, e, 0) for e in (1, 3, 20, 41, 44)}
        assert 'erst das Aufgaben-Paket der Welle 1 einspielen' in err(pg.paket(re_, erwartet_fehler='erst das Aufgaben-Paket der Welle 1 einspielen'))
        out = err(pg.paket(probe, erwartet_fehler='PROBELAUF bestanden'))
        kopf = ('VTW1 BERICHT: Lernziele 25 (neu 25, schon fertig 0) | Aufgaben neu 125 (test 25, korrektur 50, sicherung 50), Kennzeichen 125 (Schema 25) | '
                f'Regeln {n_rg}, Fehlbilder {n_fb} | Einheiten 5 | Bestand unverändert, nichts gesperrt')
        assert 'PROBELAUF bestanden' in out and kopf in out and f'"sollantworten_richtig": 125' in out and f'"fehlantworten_gueltig_und_falsch": {n_fb}' in out, out[-1200:]
        assert wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x") == best and wert(pg, 'select count(*) from schule.aufgabe_vtest') == '0'
        out = pg.paket(einsp)
        assert kopf in out and 'eingespielt' in out, out[-800:]
        assert wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x where not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id)") == best
        assert wert(pg, 'select count(*) || \'/\' || count(*) filter (where schema) || \'/\' || count(ersetzt_test) from schule.aufgabe_vtest') == '125/25/25'
        out = pg.paket(einsp)
        assert 'Lernziele 25 (neu 0, schon fertig 25) | Aufgaben neu 0' in out, out[-800:]
        # Regel rr.ueberschlag: Probe, Einspielen, Zweitlauf; danach bleibt das Aufgaben-Paket „fertig“
        out = err(pg.paket(rp, erwartet_fehler='PROBELAUF bestanden'))
        assert 'rr.ueberschlag 5 Aufgaben zugeordnet' in out, out[:700]
        assert 'zugeordnet' in pg.paket(re_)
        assert 'schon zugeordnet, nichts geändert' in pg.paket(re_)
        assert wert(pg, "select string_agg(k.kennung, ',' order by k.kennung) from schule.aufgabe_regel r join schule.aufgabe_vtest k on k.aufgabe_id = r.aufgabe_id where r.regel = 'rr.ueberschlag'") \
            == 'VT1A-046,VT1A-047,VT1A-048,VT1A-049,VT1A-050'
        out = pg.paket(einsp)
        assert 'schon fertig 25' in out, out[-800:]
        out = err(pg.paket(probe, erwartet_fehler='PROBELAUF bestanden'))
        assert 'schon fertig 25' in out
        # Wirkung: Schalter 0 = Flugtest wie vor dem Paket; Schalter 1 = je Verstehens-Lernziel genau die ersetzende Aufgabe
        for e in (1, 3, 20, 41, 44):
            assert flug(pg, e, 0) == flug0[e], e
            f1 = flug(pg, e, 1)
            neu = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.aufgabe_id::text, ','), '') from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id "
                                            f"where a.einheit_id = {e} and k.ersetzt_test is not null").split(',') if x}
            ersetzt = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.ersetzt_test::text, ','), '') from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id "
                                               f"where a.einheit_id = {e} and k.ersetzt_test is not null").split(',') if x}
            assert not neu & set(flug0[e]) and ersetzt <= set(flug0[e]), e
            assert set(f1) == (set(flug0[e]) - ersetzt) | neu and len(f1) == len(flug0[e]), (e, f1, flug0[e])
        print(f'[{name}] ohne VTEST-S Abbruch; Probe/Einspielen/Zweitlauf; Regel-Paket vor den Aufgaben Abbruch, danach Probe/Einspielen/Zweitlauf; Bestand byteidentisch; '
              'Flugtest Schalter 0 wie vorher, Schalter 1 je Verstehens-Lernziel die ersetzende Aufgabe (gleiche Länge)')
    finally:
        pg.ende()


def main():
    gruppen, texte, n_fb, n_rg = teil1()
    if not T.pg_bin():
        print('Teil 2 übersprungen (kein Postgres)')
    else:
        alt = os.environ.get('RB_PG_ICU')
        try:
            for icu in (None, 'de-DE'):
                teil2(gruppen, texte, n_fb, n_rg, icu)
        finally:
            if alt is None: os.environ.pop('RB_PG_ICU', None)
            else: os.environ['RB_PG_ICU'] = alt
    print('OK')


if __name__ == '__main__':
    main()
