"""Test des Einspiel-Pakets 8 „Verstehen in Tests“ (tools/vtest_sql.py --paket 8): tools/tests/aus/vtest8_{probe,einspielen}.sql.
Inhalt (Urteile 1392/1394): fünf Themendateien an festen Commits – bruch.brueche (Einheit 9) und bruch.dezimal (10) aus vtest-8 (e6ecb4e3), gleichungen.lgs2 (22),
messen.kreisberechnung (29) und funktionen.gebrochen (15) aus vtest-9 (f4cc87fb); 42 Lernziele, 210 Aufgaben (je Lernziel 1 Test, 2 Korrektur, 2 Sicherung). Pakete 6 und 7 dürfen eingespielt sein.

Teil 1 (immer): Wellen 1 bis 3, Paket 6 und Paket 7 auf dem Stand UND byte-gleich zu origin/lernen-app; die fünf Quelldateien unverändert (md5, `git show`); auswahl.json = Stand von
  origin/lernen-app + genau die Zusätze der beiden Schreiber-Zweige (Runde 8 und 9), vtest_pruefen.py = Stand + genau die zwei Zeilen von Zweig 9; Abgrenzung (5 Einheiten, 42 Lernziele,
  210 Aufgaben, je Lernziel 1/2/2, je Etappe ein Lernziel); Plätze und Kennungen gegen die TEXTE von Paket 6, 7 und den Wellen UND gegen die Berichtigungs-Pakete (BB3, BB5, BB7, BB8, BBT1;
  mit dem Block 10 der Zweige lägen elf Aufgaben auf deren Plätzen – darum Block 11 und 12); Einheit 29: die drei live aktiven Alt-Tests (umfang, flaeche, zusammengesetzt) aus BBT1 und BB7
  bytegenau wie vom Prüfer gelesen und nicht die historische Fassung; Paket-Text (nur INSERT, keine gebundene Funktion außer den fünf bekannten; karte_buchen, einheit_lesen_intern,
  schule_lernstand, reise_karte kommen nicht als Code vor).
Teil 2 (nur mit lokalem Postgres; NACHBAU wie vtest7_test.py, NICHT die echte Datenbank), C und ICU de-DE, je „mit“ / „ohne“ fremde Verstehens-Aufgaben: Bestand der Einheiten + Wellen 1/2,
  VTEST-S, FT-A, Fall Einheit 28/netz (historischer Test gesperrt, unmarkierter Test, VT5-056: beide Auswahlmodi), Pakete 6 und 7 EINGESPIELT; Paket 8 gegen den historischen Stand von Einheit 29 =
  Abbruch (drei alte Test-Aufgaben nicht gefunden); dann Stand wie live (BBT1/BB7 nachgespielt, historische gesperrt); Zwischenstand, Platz- und Kennungs-Prüfung, Block 10 gegen Einheit 29 = Abbruch;
  nicht zählende Fremdzeilen; Probe, Einspielen, Zweitlauf; ersetzt_test der drei Lernziele = die LIVE-Aufgaben; alles übrige byteidentisch; Flugtest je Einheit und Modus.
Aufruf: python3 -I tools/tests/vtest8_test.py   (endet mit OK; RB_PG_PORT=… wählt einen anderen Port, wenn ein fremder Testlauf 55433 belegt)
"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter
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
import vtest_w2_test as W2  # noqa: E402
import vtest6_test as V6  # noqa: E402
import vtest7_test as V7  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
NAME = 'vtest8'
EINHEITEN = {'bruch.brueche': 9, 'bruch.dezimal': 10, 'gleichungen.lgs2': 22, 'messen.kreisberechnung': 29, 'funktionen.gebrochen': 15}
LERNZIELE = {'bruch.brueche': 14, 'bruch.dezimal': 8, 'gleichungen.lgs2': 9, 'messen.kreisberechnung': 6, 'funktionen.gebrochen': 5}
QUELLEN = {'vtest-8': ('e6ecb4e3', ['bruch.brueche', 'bruch.dezimal']), 'vtest-9': ('f4cc87fb', ['gleichungen.lgs2', 'messen.kreisberechnung', 'funktionen.gebrochen'])}
MD5 = {'vtest-9/gleichungen.lgs2': 'cf371900d53aee6d2d3b5227f4c8cdd4', 'vtest-9/messen.kreisberechnung': '389f332cf236eafe7d5ced42101e868e',
       'vtest-9/funktionen.gebrochen': '91b5aee80daec21b7be3e2aaf339f2fe', 'vtest-8/bruch.brueche': '3a64054127a6fe9c09805712ddf336a2', 'vtest-8/bruch.dezimal': 'd052d09a41f3f0b46d02b4b870db5b5a'}
BLOCK = {'vtest-8': 11, 'vtest-9': 12}
ALT_LIVE = {'umfang': ('bbt1/testaufgaben1_einspielen.sql', 'BBT1-03', 90630), 'flaeche': ('bbt1/testaufgaben1_einspielen.sql', 'BBT1-04', 90637),
            'zusammengesetzt': ('bb7/bestand_berichtigung7_einspielen.sql', 'BB7-14', 90660)}
err, wert, flug, py = W1.err, W1.wert, W1.flug, W2.py
ohne_kommentar = V6.ohne_kommentar
sql_zeilen = V7.sql_zeilen


def bb_plaetze(einheiten):
    """(Einheit, Platz) aller Aufgaben-Zeilen der Berichtigungs-Pakete (nicht der vtest-Pakete) in den genannten Einheiten – aus den Texten der Paket-Dateien."""
    out = set()
    for f in glob.glob(str(AUS / '**/*.sql'), recursive=True):
        n = os.path.basename(f)
        if 'probe' in n or n.startswith('vtest'): continue
        t = Path(f).read_text(encoding='utf-8', errors='ignore')
        for m in re.finditer(r"^\s+\('([A-Za-z0-9_-]+)', '[^']*', (\d+), '(\w+)', '(\w+)',.*?\"r\": (-?\d+)", t, re.M):
            if int(m.group(2)) in einheiten: out.add((int(m.group(2)), int(m.group(5))))
    return out


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, cwd=str(WURZEL))


def paket8_mit_block_10():
    """Paket 8 mit dem Block 10 der Schreiber-Zweige (nur im Speicher): Gegenprobe für die Platz-Prüfung."""
    blk = W.PAKETE['8']['block']
    W.PAKETE['8']['block'] = {'8': 10, '9': 10}
    try:
        g, k = W.paket_daten('8', [])
        einsp = W.paket_pakete('8', g, k)[1][1]
    finally:
        W.PAKETE['8']['block'] = blk
    return g, einsp


def teil1():
    for nr in ('1', '2', '3'):
        p = py('tools/vtest_sql.py', '--welle', nr, '--pakete', '--pruefen')
        assert p.returncode == 0, (nr, p.stderr)
    fest = [f'vtest_w1_{x}.sql' for x in ('probe', 'einspielen', 'ueberschlag_probe', 'ueberschlag_einspielen')] + [f'vtest_w{i}_{x}.sql' for i in (2, 3) for x in ('probe', 'einspielen')] \
        + [f'vtest{i}_{x}.sql' for i in (6, 7) for x in ('probe', 'einspielen')]
    for n in fest:
        alt = subprocess.run(['git', 'show', f'origin/lernen-app:tools/tests/aus/{n}'], capture_output=True, cwd=str(WURZEL), check=True).stdout
        assert (AUS / n).read_bytes() == alt, f'{n} nicht byte-gleich zu origin/lernen-app'
    for nr in ('6', '7', '8'):
        p = py('tools/vtest_sql.py', '--paket', nr, '--pakete', '--pruefen')
        assert p.returncode == 0 and 'OK' in p.stdout, (nr, p.stderr)
    # Quelldateien: md5 und gegen den festen Commit; die Quellen von Paket 6 und 7 sind unberührt
    for ordner, (commit, stems) in QUELLEN.items():
        assert git('cat-file', '-e', f'{commit}^{{commit}}').returncode == 0, f'Commit {commit} fehlt im Repo'
        for st in stems:
            f = WURZEL / 'inhalte/mathe-profi' / ordner / f'{st}.json'
            h = hashlib.md5(f.read_bytes()).hexdigest()
            assert MD5[f'{ordner}/{st}'] == h == W.PAKETE['8']['md5'][f'{ordner}/{st}'], (ordner, st, h)
            roh = subprocess.run(['git', 'show', f'{commit}:inhalte/mathe-profi/{ordner}/{st}.json'], cwd=str(WURZEL), capture_output=True, check=True).stdout
            assert roh == f.read_bytes(), f'{ordner}/{st}.json weicht von {commit} ab'
    for q in (V6.QUELLEN, V7.QUELLEN):
        for ordner, (_, stems) in q.items():
            for st in stems:
                assert git('diff', '--quiet', 'origin/lernen-app', '--', f'inhalte/mathe-profi/{ordner}/{st}.json').returncode == 0, f'{ordner}/{st}.json verändert'
    W.paket_quellen('8')
    # auswahl.json: Stand von origin/lernen-app + genau die Zusätze der beiden Zweige; vtest_pruefen.py: + genau die zwei Zeilen von Zweig 9
    aw_alt = json.loads(git('show', 'origin/lernen-app:inhalte/mathe-profi/vtest-1/auswahl.json').stdout)
    aw = json.loads((WURZEL / 'inhalte/mathe-profi/vtest-1/auswahl.json').read_text(encoding='utf-8'))
    z8 = json.loads(git('show', 'e6ecb4e3:inhalte/mathe-profi/vtest-1/auswahl.json').stdout)
    z9 = json.loads(git('show', 'f4cc87fb:inhalte/mathe-profi/vtest-1/auswahl.json').stdout)
    assert {k: v for k, v in aw['runden'].items() if k not in ('8', '9')} == aw_alt['runden'] and aw['runden']['8'] == z8['runden']['8'] and aw['runden']['9'] == z9['runden']['9']
    assert aw['runden']['8']['block'] == aw['runden']['9']['block'] == 10      # Stand der Zweige, unverändert (das Paket vergibt eigene Blöcke)
    assert aw['einheiten'][:len(aw_alt['einheiten'])] == aw_alt['einheiten'] and len(aw['einheiten']) == len(aw_alt['einheiten']) + 5
    assert [e for e in aw['einheiten'] if e['runde'] == '8'] == [e for e in z8['einheiten'] if e['runde'] == '8'] and [e for e in aw['einheiten'] if e['runde'] == '9'] == [e for e in z9['einheiten'] if e['runde'] == '9']
    assert {k: v for k, v in aw.items() if k not in ('runden', 'einheiten')} == {k: v for k, v in aw_alt.items() if k not in ('runden', 'einheiten')}
    d = git('diff', 'origin/lernen-app', '--', 'tools/vtest_pruefen.py').stdout.decode()
    d9 = git('diff', git('merge-base', 'origin/lernen-app', 'f4cc87fb').stdout.decode().strip(), 'f4cc87fb', '--', 'tools/vtest_pruefen.py').stdout.decode()
    norm = lambda t: [x for x in t.split('\n') if x and x[0] in '+-' and not x.startswith(('+++', '---'))]      # noqa: E731
    assert norm(d) == norm(d9) and len(norm(d)) == 2, (norm(d), norm(d9))
    # Abgrenzung
    gruppen, kontexte = W.paket_daten('8', [])
    assert len(gruppen) == 42 and sum(len(g['items']) for g in gruppen) == 210
    assert {g['s']: g['e'] for g in gruppen} == EINHEITEN, {g['s']: g['e'] for g in gruppen}
    assert {s: sum(1 for g in gruppen if g['s'] == s) for s in EINHEITEN} == LERNZIELE
    kn = {it['k'] for g in gruppen for it in g['items']}
    assert len(kn) == 210
    alle, vorrat = set(), set()
    for ordner, (_, stems) in QUELLEN.items():
        for st in stems:
            for x in json.loads((WURZEL / 'inhalte/mathe-profi' / ordner / f'{st}.json').read_text(encoding='utf-8'))['aufgaben']:
                alle.add(x['kennung'])
                if x.get('vorrat') is True: vorrat.add(x['kennung'])
    assert not vorrat and kn == alle, 'die fünf Dateien tragen keine Vorrat-Aufgaben: alles ist im Paket'
    for g in gruppen:
        c = Counter(it['pool'] for it in g['items'])
        assert (c['test'], c['korrektur'], c['sicherung']) == (1, 2, 2), g['gk']
        assert sum(it['schema'] for it in g['items']) == 0
    teil = {}
    for g in gruppen:
        t = {it['row']['t'] for it in g['items']}
        assert len(t) == 1, g['gk']
        assert (g['e'], t.copy().pop()) not in teil, f'zwei Lernziele in einer Etappe: {g["gk"]}'
        teil[(g['e'], t.copy().pop())] = g['l']
    assert not W.regel_ohne_katalog(gruppen)
    # Einheit 29: die drei live aktiven Alt-Tests (aus BBT1 und BB7), bytegenau wie vom Prüfer gelesen
    live = [g for g in gruppen if 'hist' in g]
    assert sorted(g['l'] for g in live) == sorted(ALT_LIVE) and all(g['e'] == 29 for g in live), [g['gk'] for g in live]
    for g in live:
        datei, kennung, platz = ALT_LIVE[g['l']]
        assert g['alt_quelle'] == f'{datei} {kennung}' and g['alt_platz'] == platz
        assert (g['af'], g['aa'], g['ao']) != (g['hist']['af'], g['hist']['aa'], g['hist']['ao']), 'live-Fassung muss von der historischen abweichen'
    um, fl, zs = (next(g for g in live if g['l'] == l) for l in ('umfang', 'flaeche', 'zusammengesetzt'))
    a_um, a_fl, a_zs = (W.alt_live(*ALT_LIVE[l][:2]) for l in ('umfang', 'flaeche', 'zusammengesetzt'))
    assert um['af']['text'].startswith('Ein Fahrrad mit 70 cm Raddurchmesser zieht einen Kinderanhänger. Auf derselben Strecke macht ein Rad des Fahrrads 500 Umdrehungen, ein Rad des Anhängers 700 Umdrehungen. '
                                       'Welchen Durchmesser hat ein Anhängerrad? Runde auf ganze Zentimeter.') and set(um['af']) == {'text'}
    assert (a_um['s'], a_um['g'], a_um['y'], a_um['r']) == (3, 'transfer', 'zahl', 90630) and um['ao'] == {'wert': 50, 'einheit': 'cm'} and um['aa'] is None
    assert fl['af'] == {'text': 'Ein Kreis hat den Umfang 31,4 cm. Ein Quadrat hat denselben Flächeninhalt wie dieser Kreis. Wie lang ist eine Seite des Quadrats? Runde auf eine Nachkommastelle. '
                                'Rechne mit der π-Taste oder mit 3,14.'}
    assert (a_fl['s'], a_fl['g'], a_fl['y'], a_fl['r']) == (3, 'verknuepfen', 'zahl', 90637) and fl['ao'] == {'wert': 8.9, 'einheit': 'cm'} and fl['aa'] is None
    assert zs['af']['text'] == 'Ein Viertelkreis hat r = 8 cm. Man schneidet das rechtwinklige Dreieck aus den beiden Radien und der Sehne ab. Wie groß ist der Rest (Kreisabschnitt)? Runde auf eine Nachkommastelle.'
    gr = zs['af']['grafik']
    assert gr['typ'] == 'figur' and set(gr['punkte']) == {'M', 'A', 'B'} | {f'_{i}' for i in range(1, 18)} and ['A', 'B', '', 'gestrichelt'] in gr['linien']
    assert (a_zs['s'], a_zs['g'], a_zs['y'], a_zs['r']) == (2, None, 'zahl', 90660) and zs['ao'] == {'wert': 18.3, 'einheit': 'cm²', 'toleranz': 0.1} and zs['aa'] is None
    # Blöcke und Plätze: Block 11 (vtest-8) und 12 (vtest-9)
    plan = P.kontext(runde='3')['plan']
    for g in gruppen:
        b = BLOCK['vtest-8' if g['gk'].startswith('VT8') else 'vtest-9']
        mr = 0 if g['s'] == 'funktionen.gebrochen' else plan[g['s']]['max_r']
        for it in g['items']:
            if it['pool'] == 'test': assert 0 < it['nr'] - mr - 80000 - 1000 * b < 1000, (it['k'], it['nr'])
            else: assert 0 < it['nr'] + 100000 - 1000 * b < 1000, (it['k'], it['nr'])
    frueher = []
    for n in ('vtest6_einspielen.sql', 'vtest7_einspielen.sql', 'vtest_w1_einspielen.sql', 'vtest_w2_einspielen.sql', 'vtest_w3_einspielen.sql'):
        frueher += sql_zeilen(n)
    assert len(frueher) == 265 + 60 + 125 + 135 + 105
    plaetze8 = {(g['e'], it['nr']): it['k'] for g in gruppen for it in g['items']}
    assert len(plaetze8) == 210
    assert not {(e, r) for _, e, r in frueher} & set(plaetze8) and not {k for k, _, _ in frueher} & kn
    assert not {e for g in gruppen for e in [g['e']]} & {e for _, e, _ in frueher}, 'die Einheiten von Paket 8 überschneiden sich nicht mit früheren Paketen'
    bb = bb_plaetze(set(EINHEITEN.values()))
    assert len(bb) == 36 and {e for e, _ in bb} == set(EINHEITEN.values())
    assert not bb & set(plaetze8), sorted(bb & set(plaetze8))
    gruppen10, einsp10 = paket8_mit_block_10()
    koll = {(g['e'], it['nr']) for g in gruppen10 for it in g['items']} & bb
    assert koll == {(9, 90862), (9, 90863), (15, 90001), (22, 90738), (22, 90739), (29, 90627), (29, 90628), (29, 90629), (29, 90630), (29, 90631), (29, 90632)}, sorted(koll)
    # Texte
    texte = {n: (AUS / n).read_text(encoding='utf-8') for n in (f'{NAME}_probe.sql', f'{NAME}_einspielen.sql')}
    n_fb = sum(len(it['fb']) for g in gruppen for it in g['items'])
    n_rg = sum(1 for g in gruppen for it in g['items'] if it['regel'])
    assert (n_fb, n_rg) == (673, 210), (n_fb, n_rg)
    for n, t in texte.items():
        c = ohne_kommentar(t)
        assert "'aufgaben', 210, 'fehlbilder', %d, 'regeln', %d, 'schema', 0" % (n_fb, n_rg) in t and '42 Verstehens-Lernziele, 210 neue Aufgaben' in t, n
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', c) and ' exception when ' not in c.lower() and 'for update' not in c.lower() and 'advisory' not in c, n
        assert 'freigegeben = false' not in c and 'set status' not in c, n
        rest = re.sub(r'on commit drop', '', c)
        assert not re.search(r'(?i)\bdrop\s+(table|function|trigger|schema|column|index|view|constraint)', rest), n
        assert not re.search(r'(?i)(^|;|\s)delete\s+from\s+(schule\.|vt_)', c) and not re.search(r'(?i)\btruncate\s+(table\s+)?(schule\.|vt_)', c), n
        assert not re.search(r'(?i)\bupdate\s+schule\.', c) and not re.search(r'(?i)\balter\s+table', c), n
        assert set(re.findall(r'(?i)insert\s+into\s+(schule\.\w+)', c)) == {'schule.aufgabe_regel', 'schule.aufgabe_fehlbild', 'schule.aufgabe_vtest'}, n
        # gebundene Funktionen: genau die fünf bekannten (Stand VTEST-S / FT-A), dazu nur Hilfsfunktionen zum Prüfen; die Funktionen von STUFE3-REGEL und KIND-S1 kommen im Code nicht vor
        gebunden = set(re.findall(r"md5\(\(select prosrc from pg_proc where oid = to_regprocedure\('([^']+)'\)\)\)", c))
        assert gebunden == {'schule.etappen_stand(bigint, bigint)', 'schule.karte_landet(schule.karte_stand)', 'schule.nachtest_auswahl(bigint, bigint, text, integer)',
                            'schule.nachtest_stand(bigint, bigint)', 'schule.test_starten_intern(bigint, jsonb)'}, gebunden
        for nm in ('karte_buchen', 'einheit_lesen_intern', 'schule_lernstand', 'reise_karte', 'aufgabe_nicht_schwer', 'aufgabe_schwer_zaehlt', 'kind_s1'): assert nm not in c, (n, nm)
        assert 'ETAPPEN-REGEL' in t and "'uebersprungen'" in t and "'je_thema'" in t and "'uebersprungene_paare'" in t, n
        assert 'ein Platz (reihenfolge) des Pakets ist in Einheit %s schon belegt' in t and 'eine Kennung des Pakets ist in schule.aufgabe_vtest schon vergeben' in t, n
        assert 'Inhalts-Commit vtest-8 e6ecb4e3, vtest-9 f4cc87fb' in t and 'inhalte/plan/vtest-paket-8.md' in t and 'PAKET 8 (Urteile 1392/1394)' in t, n
        assert 'Kinderanhänger' in t and 'denselben Flächeninhalt wie dieser Kreis' in t and 'Kreisabschnitt' in t and '4c310a915ec15a6149dfecb1813ab3f3' in t, n
        for hist in (um['hist'], fl['hist'], zs['hist']):      # die historische Fassung ist KEIN Fingerabdruck der alten Test-Aufgabe im Paket
            assert json.dumps(hist['af'], ensure_ascii=False) not in t, n
    assert 'PROBELAUF bestanden' in texte[f'{NAME}_probe.sql'] and 'PROBELAUF' not in texte[f'{NAME}_einspielen.sql']
    print(f'Teil 1: Wellen 1 bis 3, Paket 6 und 7 byte-gleich zu origin/lernen-app, 5 Quelldateien unverändert (md5, git show), auswahl.json und vtest_pruefen.py = Stand + Zweige, 5 Einheiten, '
          f'42 Lernziele, 210 Aufgaben, {n_fb} Fehlbilder, {n_rg} Regeln, je Etappe ein Lernziel, Plätze/Kennungen frei (Block 10 hätte 11 Kollisionen mit Berichtigungs-Plätzen), '
          'Einheit 29: drei Live-Alt-Tests wie gelesen')
    return gruppen, texte, einsp10


def bestand8(pg):
    """Bestand wie vtest6_test.bestand6 für alle Einheiten der Pakete 6, 7 und 8 (funktionen.gebrochen: eigene Zeile, die Einheit steht nicht in rollend-einheiten.json)."""
    alt = V6.EINHEITEN
    V6.EINHEITEN = {**alt, **V7.EINHEITEN, **{s: e for s, e in EINHEITEN.items() if s != 'funktionen.gebrochen'}}
    try:
        V6.bestand6(pg)
    finally:
        V6.EINHEITEN = alt
    pg.sql("insert into schule.thema values (15, 'funktionen.gebrochen') on conflict do nothing; insert into schule.einheit values (15, 15, 'freigegeben');")      # Einheit 15 fehlt im Nachbau (nicht in rollend-einheiten.json)
    th = json.loads((WURZEL / 'inhalte/themen/funktionen.gebrochen.json').read_text(encoding='utf-8'))
    rows = []
    for i, a in enumerate(th['aufgaben'], 1):
        r = {f: a[f] for f in P.FELDER if a.get(f) is not None}
        r['r'] = i
        rows.append(r)
    pg.sql(f"select schule.aufgaben_einfuegen(15, $j${json.dumps(rows, ensure_ascii=False)}$j$::jsonb);\n"
           "alter table schule.aufgabe disable trigger aufgabe_schutz;\nupdate schule.aufgabe a set thema_id = e.thema_id from schule.einheit e where e.id = a.einheit_id and a.thema_id is distinct from e.thema_id;\n"
           "alter table schule.aufgabe enable trigger aufgabe_schutz;")


def sperren(pg, aid):
    pg.sql(f"alter table schule.aufgabe disable trigger aufgabe_schutz;\nupdate schule.aufgabe set freigegeben = false where id = {aid};\nalter table schule.aufgabe enable trigger aufgabe_schutz;")


def netz_fall(pg, g6):
    """Einheit 28, Etappe netz (Nacharbeit 1384): die historische Test-Aufgabe ist gesperrt, die App zieht dort eine andere, unmarkierte freigegebene Test-Aufgabe (live 52512);
    Paket 6 erkennt trotzdem die historische als „alte Test-Aufgabe“ (live 16541), VT5-056 ist der neue Test (live 55585). Hier: der Stand VOR Paket 6."""
    g = next(x for x in g6 if (x['s'], x['l']) == ('messen.koerper_darstellung', 'netz'))
    hist = int(wert(pg, f"select id from schule.aufgabe where einheit_id = 28 and pool = 'test' and variante_gruppe = 'netz' and frage = $j${json.dumps(g['af'], ensure_ascii=False)}$j$::jsonb"))
    sperren(pg, hist)
    row = json.loads(json.dumps(g['items'][1]['row']))
    row['p'], row['f'], row['r'] = 'test', {'text': 'Unmarkierter Test der Etappe netz (Nachbau)'}, 70050
    pg.sql(f"select schule.aufgaben_einfuegen(28, $j${json.dumps([row], ensure_ascii=False)}$j$::jsonb);")
    unmarkiert = int(wert(pg, "select id from schule.aufgabe where einheit_id = 28 and frage->>'text' = 'Unmarkierter Test der Etappe netz (Nachbau)'"))
    assert wert(pg, f"select freigegeben::text || '/' || pool || '/' || variante_gruppe || '/' || teilfaehigkeit from schule.aufgabe where id = {unmarkiert}") == f'true/test/netz/{g["items"][0]["row"]["t"]}'
    return hist, unmarkiert


def netz_pruefen(pg, hist, unmarkiert):
    """Nach Paket 6: beide Auswahlmodi in Einheit 28 (Schalter 0 = bisheriger Modus, Schalter 1 = Verstehens-Modus)."""
    vt = int(wert(pg, "select aufgabe_id from schule.aufgabe_vtest where kennung = 'VT5-056'"))
    assert wert(pg, f"select ersetzt_test from schule.aufgabe_vtest where aufgabe_id = {vt}") == str(hist), 'VT5-056 ersetzt die (gesperrte) historische Test-Aufgabe'
    assert wert(pg, f"select freigegeben::text from schule.aufgabe where id = {hist}") == 'false' and wert(pg, f"select count(*) from schule.aufgabe_vtest where aufgabe_id = {unmarkiert}") == '0'
    f0, f1 = flug(pg, 28, 0), flug(pg, 28, 1)
    assert unmarkiert in f0 and hist not in f0 and vt not in f0, 'bisheriger Modus: die unmarkierte Test-Aufgabe'
    assert vt in f1 and hist not in f1 and unmarkiert not in f1, 'Verstehens-Modus: VT5-056'
    return vt


def teil2(gruppen, texte, einsp10, g6, icu, fall):
    if icu: os.environ['RB_PG_ICU'] = icu
    else: os.environ.pop('RB_PG_ICU', None)
    pg = T.PG(T.pg_bin())
    name = icu or 'C'
    try:
        BT.aufbauen(pg, [])
        bestand8(pg)
        probe, einsp = texte[f'{NAME}_probe.sql'], texte[f'{NAME}_einspielen.sql']
        kennungen8 = {it['k'] for g in gruppen for it in g['items']}
        liste8 = ', '.join(f"'{k}'" for k in sorted(kennungen8))
        assert 'erst VTEST-S einspielen' in err(pg.paket(einsp, erwartet_fehler='erst VTEST-S einspielen'))
        pg.sql(VSE.kern_sql())
        vor = V6.summe(pg)
        assert 'erst VTEST-S und FT-A einspielen' in err(pg.paket(einsp, erwartet_fehler='erst VTEST-S und FT-A einspielen')) and V6.summe(pg) == vor
        assert 'erst VTEST-S und FT-A einspielen' in err(pg.paket(probe, erwartet_fehler='erst VTEST-S und FT-A einspielen'))
        for n in ('vtest_w1_einspielen.sql', 'vtest_w2_einspielen.sql'):
            pg.paket((AUS / n).read_text(encoding='utf-8'))
        V6.fta_nachbau(pg)
        hist28, unmarkiert28 = netz_fall(pg, g6)
        out = pg.paket((AUS / 'vtest6_einspielen.sql').read_text(encoding='utf-8'))
        assert 'VTP6 BERICHT: Lernziele 53 (neu 53, schon fertig 0, übersprungen 0) | Aufgaben neu 265' in out, out[-800:]
        vt56 = netz_pruefen(pg, hist28, unmarkiert28)
        out = pg.paket((AUS / 'vtest7_einspielen.sql').read_text(encoding='utf-8'))
        assert 'VTP7 BERICHT: Lernziele 12 (neu 12, schon fertig 0, übersprungen 0) | Aufgaben neu 60' in out, out[-800:]
        assert wert(pg, "select count(*) from schule.aufgabe_vtest where kennung ~ '^VT[345]-'") == '325'
        # Paket 8 gegen den HISTORISCHEN Stand der Einheit 29: die drei live aktiven Alt-Tests fehlen -> Abbruch, nichts geschrieben
        vor = V6.summe(pg)
        out = err(pg.paket(probe, erwartet_fehler='VTP8 ABBRUCH'))
        for l in ALT_LIVE: assert f'VT9:29:{l}: alte Test-Aufgabe 0-mal gefunden' in out, out[:900]
        assert V6.summe(pg) == vor
        # Stand wie live: BBT1/BB7 nachgespielt (neue Aufgabe auf dem Platz 90630/90637/90660), die historische gesperrt
        live_id = {}
        for g in (x for x in gruppen if 'hist' in x):
            a = W.alt_live(*ALT_LIVE[g['l']][:2])
            h = int(wert(pg, f"select id from schule.aufgabe where einheit_id = 29 and pool = 'test' and variante_gruppe = '{g['l']}' and frage = $j${json.dumps(g['hist']['af'], ensure_ascii=False)}$j$::jsonb"))
            row = {f: v for f, v in a['row'].items() if v is not None}
            pg.sql(f"select schule.aufgaben_einfuegen(29, $j${json.dumps([row], ensure_ascii=False)}$j$::jsonb);")
            live_id[g['l']] = int(wert(pg, f"select id from schule.aufgabe where einheit_id = 29 and pool = 'test' and variante_gruppe = '{g['l']}' and reihenfolge = {a['r']}"))
            sperren(pg, h)
            assert live_id[g['l']] != h
        best = V7.md5_rest(pg, kennungen8)
        flug0 = {e: flug(pg, e, 0) for e in EINHEITEN.values()}
        flug1v = {e: flug(pg, e, 1) for e in EINHEITEN.values()}
        assert all(i in flug0[29] for i in live_id.values()), 'bisheriger Modus: die live aktiven Alt-Tests'
        # Zwischenstand
        g0 = next(g for g in gruppen if (g['s'], g['l']) == ('bruch.dezimal', 'periodisch'))
        vor = V6.summe(pg)
        out = pg.sql(f"select schule.aufgaben_einfuegen({g0['e']}, $j${json.dumps([g0['items'][1]['row']], ensure_ascii=False)}$j$::jsonb);\n"
                     f'do $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='VTP8 ABBRUCH')
        assert 'Zwischenstand' in err(out), err(out)[:400]
        assert V6.summe(pg) == vor
        # Harte Prüfung der Plätze (Test- und Korrektur-Plätze in vier Einheiten) und der Kennungen
        for schl, lz_neu, r, ei in ((('gleichungen.lgs2', 'sachaufgabe'), 'pruefen', 92746, 22), (('bruch.brueche', 'bruchteil_von'), 'ggt', -88999, 9),
                                    (('funktionen.gebrochen', 'beurteilen'), 'parameter', 92005, 15), (('bruch.dezimal', 'verstehen'), 'periodisch', 91599, 10)):
            t = V7.fremd_im_selben_lauf(pg, gruppen, schl, lz_neu, r)
            out = pg.sql(t + f'do $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler=f'ein Platz (reihenfolge) des Pakets ist in Einheit {ei} schon belegt')
            assert V6.summe(pg) == vor, err(out)[:300]
        t = V7.fremd_im_selben_lauf(pg, gruppen, ('bruch.dezimal', 'stellenwerte'), 'runden', 70777, kennung='VT8-072')
        pg.sql(t + f'do $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='eine Kennung des Pakets ist in schule.aufgabe_vtest schon vergeben')
        assert V6.summe(pg) == vor
        # Gegenprobe: Block 10 der Schreiber-Zweige gegen Einheit 29 (BBT1-03 auf 90630, wie live) = Abbruch, nichts geschrieben
        pg.paket(einsp10, erwartet_fehler='ein Platz (reihenfolge) des Pakets ist in Einheit 29 schon belegt')
        assert V6.summe(pg) == vor
        # Fremdzeilen, die NICHT als Versorgung zählen: Schema, gesperrt, gleiche Teilfähigkeit in anderer Einheit
        V6.fremd(pg, gruppen, ('gleichungen.lgs2', 'pruefen'), 'grafisch', 'VTF-001', schema=True)
        V6.fremd(pg, gruppen, ('bruch.brueche', 'kgv'), 'ggt', 'VTF-002', gesperrt=True, r=70001)
        V6.fremd(pg, gruppen, ('messen.kreisberechnung', 'sektor'), 'addition', 'VTF-003', einheit=EINHEITEN['gleichungen.lgs2'], r=70002)
        vor = V6.summe(pg)
        out = err(pg.paket(probe, erwartet_fehler='PROBELAUF bestanden'))
        L = len(gruppen)
        assert f'VTP8 BERICHT: Lernziele {L} (neu {L}, schon fertig 0, übersprungen 0)' in out and 'übersprungen: keine' in out, out[:900]
        assert V6.summe(pg) == vor
        skip = []
        if fall == 'mit':
            for s, l, lz_neu, k in (('bruch.dezimal', 'runden', 'stellenwerte', 'VTF-004'), ('funktionen.gebrochen', 'asymptoten', 'definitionsmenge', 'VTF-005')):
                aid, t = V6.fremd(pg, gruppen, (s, l), lz_neu, k, r=70010 + len(skip))
                skip.append((s, l, t, k, aid))
        n = L - len(skip)
        vor = V6.summe(pg)
        kopf = (f'VTP8 BERICHT: Lernziele {L} (neu {n}, schon fertig 0, übersprungen {len(skip)}) | Aufgaben neu {5 * n} (test {n}, korrektur {2 * n}, sicherung {2 * n}), '
                f'Kennzeichen {5 * n} (Schema 0) | Regeln ')
        out = err(pg.paket(probe, erwartet_fehler='PROBELAUF bestanden'))
        assert 'PROBELAUF bestanden' in out and kopf in out and f'"sollantworten_richtig": {5 * n}' in out, out[:1800]
        if skip:
            for s, l, t, k, aid in skip: assert f'{s}/{l} (Etappe {t}, belegt durch {k} (Aufgabe {aid}, Lernziel ' in out, out[:2500]
            assert '"uebersprungen": 2' in out and '"uebersprungene_paare": [{' in out
        else:
            assert '"uebersprungene_paare": []' in out and 'übersprungen: keine' in out
        je = {}
        for m in re.finditer(r'"([a-z_.0-9]+)": \{"neu": (\d+), "fertig": (\d+), "einheit": (\d+), "lernziele": (\d+), "aufgaben_neu": (\d+), "uebersprungen": (\d+)\}', out):
            je[m.group(1)] = tuple(int(x) for x in m.groups()[1:])
        assert set(je) == set(EINHEITEN), (sorted(je), out[:3000])
        for s, e in EINHEITEN.items():
            lz = [g for g in gruppen if g['s'] == s]
            sk = sum(1 for x in skip if x[0] == s)
            assert je[s] == (len(lz) - sk, 0, e, len(lz), 5 * (len(lz) - sk), sk), (s, je[s])
        assert V6.summe(pg) == vor
        # Einspielen, Zweitlauf, alles übrige byteidentisch
        out = pg.paket(einsp)
        assert kopf in out and 'eingespielt' in out, out[-1200:]
        assert V7.md5_rest(pg, kennungen8) == best, 'Bestand, Wellen oder Pakete 6/7 verändert'
        assert wert(pg, f"select count(*) from schule.aufgabe_vtest where kennung in ({liste8})") == str(5 * n)
        assert wert(pg, "select count(*) from schule.aufgabe_vtest where kennung ~ '^VT[3-9]-'") == str(325 + 5 * n)
        assert wert(pg, f"select count(*) from schule.aufgabe a join schule.aufgabe_vtest k on k.aufgabe_id = a.id where k.kennung in ({liste8}) and a.freigegeben and a.zaehlt = 'ja'") == str(5 * n)
        # Einheit 29: ersetzt_test der drei Lernziele = die LIVE aktiven Alt-Tests, nicht die gesperrten historischen
        for l, aid in live_id.items():
            kz = next(it['k'] for g in gruppen if (g['s'], g['l']) == ('messen.kreisberechnung', l) for it in g['items'] if it['pool'] == 'test')
            assert wert(pg, f"select ersetzt_test from schule.aufgabe_vtest where kennung = '{kz}'") == str(aid), (l, kz)
        # Paket 6 / netz weiter wie vorher (beide Auswahlmodi)
        assert netz_pruefen(pg, hist28, unmarkiert28) == vt56
        for s, l, t, k, aid in skip:
            g = next(x for x in gruppen if x['s'] == s and x['l'] == l)
            assert wert(pg, f"select count(*) from schule.aufgabe_vtest where kennung in ({', '.join(chr(39) + it['k'] + chr(39) for it in g['items'])})") == '0', (s, l)
        nach = V6.summe(pg)
        out = pg.paket(einsp)
        assert f'VTP8 BERICHT: Lernziele {L} (neu 0, schon fertig {n}, übersprungen {len(skip)}) | Aufgaben neu 0' in out, out[-1200:]
        assert V6.summe(pg) == nach
        # Flugtest je Einheit: Schalter 0 unverändert; Schalter 1 = je eingespieltem Lernziel die ersetzende Aufgabe
        for e in EINHEITEN.values():
            assert flug(pg, e, 0) == flug0[e], e
            f1 = flug(pg, e, 1)
            q = f"from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id where a.einheit_id = {e} and k.ersetzt_test is not null and k.kennung in ({liste8})"
            neu = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.aufgabe_id::text, ','), '') {q}").split(',') if x}
            ersetzt = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.ersetzt_test::text, ','), '') {q}").split(',') if x}
            assert neu and ersetzt <= set(flug1v[e]) and set(f1) == (set(flug1v[e]) - ersetzt) | neu and len(f1) == len(flug1v[e]), (e, f1, flug1v[e])
        print(f'[{name}/{fall}] Pakete 6 und 7 vorher eingespielt (Einheit 28/netz: bisheriger Modus = unmarkierter Test, Verstehens-Modus = VT5-056); Einheit 29 historisch = Abbruch, live-Stand = ok, '
              f'ersetzt_test = Live-Aufgaben; Zwischenstand/Platz/Kennung/Block 10 hart; {len(skip)} übersprungen, {n} Lernziele eingespielt ({5 * n} Aufgaben); Zweitlauf fertig; '
              'alles übrige byteidentisch; Flugtest je Modus')
    finally:
        pg.ende()


def main():
    gruppen, texte, einsp10 = teil1()
    if not T.pg_bin():
        print('Teil 2 übersprungen (kein Postgres)')
    else:
        g6, _ = W.paket_daten('6', [])
        alt = os.environ.get('RB_PG_ICU')
        try:
            for icu, fall in ((None, 'mit'), ('de-DE', 'ohne'), (None, 'ohne'), ('de-DE', 'mit')):
                teil2(gruppen, texte, einsp10, g6, icu, fall)
        finally:
            if alt is None: os.environ.pop('RB_PG_ICU', None)
            else: os.environ['RB_PG_ICU'] = alt
    print('OK')


if __name__ == '__main__':
    main()
