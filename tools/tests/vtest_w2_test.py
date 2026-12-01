"""Test der Einspiel-Pakete Welle 2 „Verstehen in Tests“ (tools/vtest_sql.py --welle 2): tools/tests/aus/vtest_w2_{probe,einspielen}.sql.
Sieben Einheiten: vtest-1a zahlen.ganz (39), geometrie.grundbegriffe (47), geometrie.ortslinien (48), zahlen.teilbarkeit (4; ohne die in den Vorrat gelegten
VT1A-131…135); vtest-1b terme.bruchterme (34), gleichungen.formeln (21), terme.potenzgesetze_ganzzahlig (112).

Teil 1 (immer): Pakete auf dem Stand (--pruefen), Welle 1 weiter auf dem Stand und byte-gleich zu origin/lernen-app; Abgrenzung (Einheiten, 135 Aufgaben,
  Kennungen VT1A-056…145 ohne 131…135 und VT1B-120…169, keine doppelt, keine aus Welle 1); je Lernziel genau eine Test-Aufgabe, höchstens ein Schema, nie
  die Test-Aufgabe; alle Regel-Kennungen im Katalog (sonst bricht der Bau mit Liste ab – geprüft mit einer erfundenen Kennung); feste Zählung im Paket.
Teil 2 (nur mit lokalem Postgres; NACHBAU wie vtest_w1_test.py mit dem Bestand der zwölf Einheiten beider Wellen – NICHT die echte Datenbank), C und ICU de-DE:
  ohne VTEST-S Abbruch; Welle 1 eingespielt; Welle 2: Zwischenstand (eine Aufgabe schon da) = Abbruch, nichts geblieben; Probelauf rollt zurück;
  Einspielen; Zweitlauf „fertig“; Welle 1 weiter „fertig“; Bestand byteidentisch; Flugtest je Einheit Schalter 0 = nur Bestand, Schalter 1 = je
  Verstehens-Lernziel genau die ersetzende Aufgabe.
Aufruf: python3 -I tools/tests/vtest_w2_test.py   (endet mit OK)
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
import vtest_w1_test as W1  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
EINHEITEN = {'zahlen.ganz': 39, 'geometrie.grundbegriffe': 47, 'geometrie.ortslinien': 48, 'zahlen.teilbarkeit': 4,
             'terme.bruchterme': 34, 'gleichungen.formeln': 21, 'terme.potenzgesetze_ganzzahlig': 112}
W1_EINHEITEN = ('zahlen.potenzen_basis', 'zahlen.rechengesetze', 'gleichungen.bruch', 'zahlen.natuerlich', 'terme.umformen')
err, wert, flug = W1.err, W1.wert, W1.flug


def py(*args):
    return subprocess.run([sys.executable, '-I', *args], capture_output=True, text=True, cwd=str(WURZEL))


def teil1():
    for nr in ('1', '2'):
        p = py('tools/vtest_sql.py', '--welle', nr, '--pakete', '--pruefen')
        assert p.returncode == 0, (nr, p.stderr)
    # Welle 1 byte-gleich zum Arbeitsstand (diese Änderung darf Welle 1 nicht berühren)
    for n in ('vtest_w1_probe.sql', 'vtest_w1_einspielen.sql', 'vtest_w1_ueberschlag_probe.sql', 'vtest_w1_ueberschlag_einspielen.sql'):
        alt = subprocess.run(['git', 'show', f'origin/lernen-app:tools/tests/aus/{n}'], capture_output=True, cwd=str(WURZEL), check=True).stdout
        assert (AUS / n).read_bytes() == alt, f'{n} nicht byte-gleich zu origin/lernen-app'
    gruppen, kontexte = W.welle_daten('2', [])
    kn = [it['k'] for g in gruppen for it in g['items']]
    soll_kn = [f'VT1A-{i:03d}' for i in range(56, 146) if not 131 <= i <= 135] + [f'VT1B-{i}' for i in range(120, 170)]
    assert sorted(kn) == sorted(soll_kn) and len(kn) == 135, sorted(set(kn) ^ set(soll_kn))
    w1 = {it['k'] for g in W.welle_daten('1', [])[0] for it in g['items']}
    assert not w1 & set(kn), 'keine Aufgabe aus Welle 1'
    assert {g['e'] for g in gruppen} == set(EINHEITEN.values()) and {g['s'] for g in gruppen} == set(EINHEITEN)
    for g in gruppen:
        assert [it['pool'] for it in g['items']].count('test') == 1 and sum(it['schema'] for it in g['items']) <= 1, g['gk']
        assert not any(it['schema'] and it['pool'] == 'test' for it in g['items']), g['gk']
    ohne_schema = [g['gk'] for g in gruppen if not any(it['schema'] for it in g['items'])]
    assert not W.regel_ohne_katalog(gruppen), W.regel_ohne_katalog(gruppen)
    # fehlende Katalog-Kennung -> Bau bricht mit Liste ab (Probe an einer Kopie im Speicher)
    alt = W.regel_ohne_katalog
    try:
        W.regel_ohne_katalog = lambda gr: {'rr.erfunden'}
        try: W.welle_daten('2', []); raise AssertionError('hätte abbrechen müssen')
        except SystemExit as ex: assert 'nicht im Katalog' in str(ex) and 'rr.erfunden' in str(ex), ex
    finally:
        W.regel_ohne_katalog = alt
    texte = {n: (AUS / n).read_text(encoding='utf-8') for n in ('vtest_w2_probe.sql', 'vtest_w2_einspielen.sql')}
    n_fb = sum(len(it['fb']) for g in gruppen for it in g['items'])
    n_rg = sum(1 for g in gruppen for it in g['items'] if it['regel'])
    n_sch = sum(1 for g in gruppen for it in g['items'] if it['schema'])
    quelle = W.quelle_commit(kontexte)
    for n, t in texte.items():
        assert f'Inhalts-Commit {quelle}' in t and f"'aufgaben', 135, 'fehlbilder', {n_fb}, 'regeln', {n_rg}, 'schema', {n_sch}" in t, n
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', t) and ' exception when ' not in t.lower() and 'for update' not in t.lower(), n
        assert 'freigegeben = false' not in t and 'set status' not in t and 'VT1A-131' not in t, n
    assert 'PROBELAUF bestanden' in texte['vtest_w2_probe.sql'] and 'PROBELAUF' not in texte['vtest_w2_einspielen.sql']
    assert not (AUS / 'vtest_w2_ueberschlag_einspielen.sql').exists()
    print(f'Teil 1: Welle 2 auf dem Stand (Inhalts-Commit {quelle}), {len(gruppen)} Lernziele, 135 Aufgaben, {n_fb} Fehlbilder, {n_rg} Regeln, {n_sch} Schema-Kennzeichen; '
          f'Lernziele ohne Schema-Aufgabe: {ohne_schema}; Welle 1 byte-gleich; fehlende Katalog-Kennung bricht ab')
    return gruppen, texte, n_fb, n_rg, n_sch


def bestand(pg, einheiten=None):
    k = P.kontext(runde='1a')
    for s in (einheiten if einheiten is not None else list(W1_EINHEITEN) + list(EINHEITEN)):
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


def teil2(gruppen, texte, n_fb, n_rg, n_sch, icu):
    if icu: os.environ['RB_PG_ICU'] = icu
    else: os.environ.pop('RB_PG_ICU', None)
    pg = T.PG(T.pg_bin())
    name = icu or 'C'
    try:
        BT.aufbauen(pg, [])
        bestand(pg)
        probe, einsp = texte['vtest_w2_probe.sql'], texte['vtest_w2_einspielen.sql']
        assert 'erst VTEST-S einspielen' in err(pg.paket(einsp, erwartet_fehler='erst VTEST-S einspielen'))
        pg.sql(VSE.kern_sql())
        pg.paket((AUS / 'vtest_w1_einspielen.sql').read_text(encoding='utf-8'))
        best = wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x where not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id)")
        alles = wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x") + wert(pg, "select count(*) from schule.aufgabe_vtest")
        flug0 = {e: flug(pg, e, 0) for e in EINHEITEN.values()}
        # alle-oder-keins: eine neue Aufgabe schon da -> Abbruch, nichts geblieben
        g0 = gruppen[0]
        out = pg.sql(f"select schule.aufgaben_einfuegen({g0['e']}, $j${json.dumps([g0['items'][1]['row']], ensure_ascii=False)}$j$::jsonb);\n"
                     f'do $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='VTW2 ABBRUCH')
        assert 'Zwischenstand' in err(out), err(out)[:400]
        assert wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x") + wert(pg, "select count(*) from schule.aufgabe_vtest") == alles
        # Probelauf
        kopf = (f'VTW2 BERICHT: Lernziele {len(gruppen)} (neu {len(gruppen)}, schon fertig 0) | Aufgaben neu 135 (test {len(gruppen)}, korrektur {2 * len(gruppen)}, '
                f'sicherung {2 * len(gruppen)}), Kennzeichen 135 (Schema {n_sch}) | Regeln {n_rg}, Fehlbilder {n_fb} | Einheiten 7 | Bestand unverändert, nichts gesperrt')
        out = err(pg.paket(probe, erwartet_fehler='PROBELAUF bestanden'))
        assert 'PROBELAUF bestanden' in out and kopf in out and '"sollantworten_richtig": 135' in out and f'"fehlantworten_gueltig_und_falsch": {n_fb}' in out, out[:1500]
        assert wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x") + wert(pg, "select count(*) from schule.aufgabe_vtest") == alles
        # Einspielen, Zweitlauf, Welle 1 weiter fertig
        out = pg.paket(einsp)
        assert kopf in out and 'eingespielt' in out, out[-800:]
        assert wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x where not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id)") == best
        assert wert(pg, "select count(*) || '/' || count(*) filter (where schema) || '/' || count(ersetzt_test) from schule.aufgabe_vtest where kennung like 'VT1_-%' "
                        "and (kennung >= 'VT1A-056' and kennung like 'VT1A-%' or kennung >= 'VT1B-120' and kennung like 'VT1B-%')") == f'135/{n_sch}/{len(gruppen)}'
        assert f'Lernziele {len(gruppen)} (neu 0, schon fertig {len(gruppen)}) | Aufgaben neu 0' in pg.paket(einsp)
        assert 'schon fertig 25' in pg.paket((AUS / 'vtest_w1_einspielen.sql').read_text(encoding='utf-8'))
        # Wirkung je Modus
        for e in EINHEITEN.values():
            assert flug(pg, e, 0) == flug0[e], e
            f1 = flug(pg, e, 1)
            neu = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.aufgabe_id::text, ','), '') from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id "
                                            f"where a.einheit_id = {e} and k.ersetzt_test is not null").split(',') if x}
            ersetzt = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.ersetzt_test::text, ','), '') from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id "
                                               f"where a.einheit_id = {e} and k.ersetzt_test is not null").split(',') if x}
            assert neu and ersetzt <= set(flug0[e]) and set(f1) == (set(flug0[e]) - ersetzt) | neu and len(f1) == len(flug0[e]), (e, f1, flug0[e])
        print(f'[{name}] ohne VTEST-S Abbruch; Zwischenstand bricht ab (nichts geblieben); Probe/Einspielen/Zweitlauf; Welle 1 weiter fertig; Bestand byteidentisch; '
              'Flugtest Schalter 0 wie vorher, Schalter 1 je Verstehens-Lernziel die ersetzende Aufgabe')
    finally:
        pg.ende()


def main():
    a = teil1()
    if not T.pg_bin():
        print('Teil 2 übersprungen (kein Postgres)')
    else:
        alt = os.environ.get('RB_PG_ICU')
        try:
            for icu in (None, 'de-DE'):
                teil2(*a, icu)
        finally:
            if alt is None: os.environ.pop('RB_PG_ICU', None)
            else: os.environ['RB_PG_ICU'] = alt
    print('OK')


if __name__ == '__main__':
    main()
