"""Test des Einspiel-Pakets 7 „Verstehen in Tests“ (tools/vtest_sql.py --paket 7): tools/tests/aus/vtest7_{probe,einspielen}.sql.
Inhalt (Urteil 1379): vier Themendateien an festen Commits – funktionen.grundbegriffe und gleichungen.formeln (vtest-3, 7f8788f1), stochastik.grundbegriffe (vtest-4, 0e830812),
groessen.proportional_teil2 (vtest-5, b9c2bdf3); je Lernziel 1 Test, 2 Korrektur, 2 Sicherung; Vorrat-Aufgaben nicht dabei. Paket 6 darf als eingespielt vorausgesetzt werden.

Teil 1 (immer): Wellen 1 bis 3 und Paket 6 auf dem Stand UND byte-gleich zu origin/lernen-app; die vier Quelldateien unverändert (md5 und `git show <commit>:<pfad>`), die dreizehn
  Quelldateien von Paket 6 unberührt; Abgrenzung (4 Einheiten, 12 Lernziele, 60 Aufgaben, je Lernziel 1/2/2, je Etappe ein Lernziel, 15 Vorrat-Aufgaben nicht im Paket);
  besonderer Nachweis zu groessen.proportional_teil2: VT5-036 bis 040 sind Vorrat (VT5-036 trägt trotzdem pool test und ersetzt_test) und NICHT im Paket, für die Etappe „begriff“
  ist VT5-046 der einzige Test (Gegenprobe: ohne Vorrat-Kennzeichen kämen sie ins Paket und der Erzeuger bräche an der Etappen-Regel ab);
  Kennungen und Plätze (reihenfolge) gegen die TEXTE der Dateien von Paket 6 und der Wellen 1 bis 3 (keine Überschneidung; mit den Blöcken von Paket 6 gäbe es in Einheit 304 zehn);
  Paket-Text (nur INSERT, kein DROP/DELETE/UPDATE, keine Sperre).
Teil 2 (nur mit lokalem Postgres; NACHBAU wie vtest6_test.py, NICHT die echte Datenbank), je Kollation C und ICU de-DE (zwei Fälle): Bestand der Einheiten + Wellen 1 und 2, VTEST-S, FT-A,
  Paket 6 EINGESPIELT (53 Lernziele, 265 Aufgaben); ohne VTEST-S / ohne FT-A Abbruch; Zwischenstand = Abbruch; harte Prüfung der Plätze (fremde Aufgabe auf einem Platz des Pakets, auch ein
  Paket 7 mit den Blöcken von Paket 6 gegen das eingespielte Paket 6) und der Kennungen: Abbruch, nichts geblieben; nicht zählende Fremdzeilen überspringen nichts;
  Fall „mit“: zwei fremde Verstehens-Aufgaben -> genau diese zwei Lernziele übersprungen; Fall „ohne“: alle 12 Lernziele; Zweitlauf „fertig“; alles übrige (auch Paket 6) byteidentisch;
  Flugtest je Einheit: Schalter 0 unverändert, Schalter 1 = je eingespieltem Lernziel die ersetzende Aufgabe; Vorrat nirgends in der Datenbank.
Aufruf: python3 -I tools/tests/vtest7_test.py   (endet mit OK; RB_PG_PORT=… wählt einen anderen Port, wenn ein fremder Testlauf 55433 belegt)
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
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

AUS = WURZEL / 'tools/tests/aus'
NAME = 'vtest7'
EINHEITEN = {'funktionen.grundbegriffe': 16, 'gleichungen.formeln': 21, 'stochastik.grundbegriffe': 31, 'groessen.proportional_teil2': 304}
LERNZIELE = {'funktionen.grundbegriffe': ['mengen', 'stelle', 'graph_lesen', 'punkt_graph', 'sachzusammenhang'], 'gleichungen.formeln': ['zwei_schritte', 'einsetzen'],
             'stochastik.grundbegriffe': ['begriffe', 'rel_haeufigkeit', 'darstellen'], 'groessen.proportional_teil2': ['vervielfachen', 'pruefen']}
QUELLEN = {'vtest-3': ('7f8788f1', ['funktionen.grundbegriffe', 'gleichungen.formeln']), 'vtest-4': ('0e830812', ['stochastik.grundbegriffe']),
           'vtest-5': ('b9c2bdf3', ['groessen.proportional_teil2'])}
MD5 = {'vtest-3/funktionen.grundbegriffe.json': 'cc08c66336be26d5bebffc49c0b62a8e', 'vtest-3/gleichungen.formeln.json': '4e794840a871c1f7187a3cb388830866',
       'vtest-4/stochastik.grundbegriffe.json': '320648fa84cabe6a2a6d4da3a0e3a769', 'vtest-5/groessen.proportional_teil2.json': '451cc23452c716ab7f32de58a4da719b'}
BLOCK = {'vtest-3': 7, 'vtest-4': 8, 'vtest-5': 9}
VORRAT = {'VT3-065', 'VT3-070', 'VT3-074', 'VT3-077', 'VT3-080', 'VT3-084', 'VT3-088', 'VT3-091', 'VT3-095', 'VT3-098', 'VT5-036', 'VT5-037', 'VT5-038', 'VT5-039', 'VT5-040'}
err, wert, flug, py = W1.err, W1.wert, W1.flug, W2.py
ohne_kommentar = V6.ohne_kommentar
ZEILE = re.compile(r"^    \('(VT\d[A-Z]?-\d+)', '([^']+)', (\d+), '([^']+)', '(\w+)', \$vtj\$.*?\$vtj\$::jsonb, (-?\d+), ", re.M)


def sql_zeilen(datei):
    """Kennungen und Plätze (Einheit, reihenfolge) aus dem TEXT einer Paket-Datei (Tabelle vt_n)."""
    t = (AUS / datei).read_text(encoding='utf-8')
    return [(m.group(1), int(m.group(3)), int(m.group(6))) for m in ZEILE.finditer(t)]


def git_oder_none(*args):
    return subprocess.run(['git', *args], capture_output=True, cwd=str(WURZEL))


def teil1():
    for nr in ('1', '2', '3'):
        p = py('tools/vtest_sql.py', '--welle', nr, '--pakete', '--pruefen')
        assert p.returncode == 0, (nr, p.stderr)
    # Wellen 1 bis 3 und Paket 6 byte-gleich zu origin/lernen-app (diese Änderung darf sie nicht berühren)
    fest = [f'vtest_w1_{x}.sql' for x in ('probe', 'einspielen', 'ueberschlag_probe', 'ueberschlag_einspielen')] + [f'vtest_w{i}_{x}.sql' for i in (2, 3) for x in ('probe', 'einspielen')] \
        + ['vtest6_probe.sql', 'vtest6_einspielen.sql']
    for n in fest:
        alt = subprocess.run(['git', 'show', f'origin/lernen-app:tools/tests/aus/{n}'], capture_output=True, cwd=str(WURZEL), check=True).stdout
        assert (AUS / n).read_bytes() == alt, f'{n} nicht byte-gleich zu origin/lernen-app'
    p = py('tools/vtest_sql.py', '--paket', '6', '--pakete', '--pruefen')
    assert p.returncode == 0 and 'OK' in p.stdout, p.stderr
    p = py('tools/vtest_sql.py', '--paket', '7', '--pakete', '--pruefen')
    assert p.returncode == 0 and 'OK' in p.stdout, p.stderr
    # Quelldateien: md5 und gegen den festen Commit; die Quelldateien von Paket 6 sind unberührt (gleich origin/lernen-app)
    md5 = {}
    for ordner, (commit, stems) in QUELLEN.items():
        assert git_oder_none('cat-file', '-e', f'{commit}^{{commit}}').returncode == 0, f'Commit {commit} fehlt im Repo'
        for st in stems:
            f = WURZEL / 'inhalte/mathe-profi' / ordner / f'{st}.json'
            h = hashlib.md5(f.read_bytes()).hexdigest()
            assert MD5[f'{ordner}/{st}.json'] == h == W.PAKETE['7']['md5'][f'{ordner}/{st}'], (ordner, st, h)
            roh = subprocess.run(['git', 'show', f'{commit}:inhalte/mathe-profi/{ordner}/{st}.json'], cwd=str(WURZEL), capture_output=True, check=True).stdout
            assert hashlib.md5(roh).hexdigest() == h and roh == f.read_bytes(), f'{ordner}/{st}.json weicht von {commit} ab'
            md5[f'{ordner}/{st}.json'] = h
    for ordner, (_, stems) in V6.QUELLEN.items():
        for st in stems:
            pfad = f'inhalte/mathe-profi/{ordner}/{st}.json'
            assert git_oder_none('diff', '--quiet', 'origin/lernen-app', '--', pfad).returncode == 0, f'{pfad} (Quelle von Paket 6) verändert'
    W.paket_quellen('6')
    W.paket_quellen('7')
    # Abgrenzung
    gruppen, kontexte = W.paket_daten('7', [])
    assert len(gruppen) == 12 and sum(len(g['items']) for g in gruppen) == 60
    assert {g['s']: g['e'] for g in gruppen} == EINHEITEN, {g['s']: g['e'] for g in gruppen}
    for s, lz in LERNZIELE.items():
        assert [g['l'] for g in gruppen if g['s'] == s] == lz, (s, [g['l'] for g in gruppen if g['s'] == s])
    kn = {it['k'] for g in gruppen for it in g['items']}
    assert len(kn) == 60
    vorrat, alle = set(), set()
    for ordner, (_, stems) in QUELLEN.items():
        for st in stems:
            for x in json.loads((WURZEL / 'inhalte/mathe-profi' / ordner / f'{st}.json').read_text(encoding='utf-8'))['aufgaben']:
                alle.add(x['kennung'])
                if x.get('vorrat') is True: vorrat.add(x['kennung'])
    assert vorrat == VORRAT and not vorrat & kn and len(alle) == 75 and kn == alle - vorrat, 'Vorrat darf nie im Paket stehen'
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
    # Besonderer Nachweis: groessen.proportional_teil2 – VT5-036 bis 040 Vorrat, Etappe „begriff“ hat genau VT5-046 als Test
    quelle5 = json.loads((WURZEL / 'inhalte/mathe-profi/vtest-5/groessen.proportional_teil2.json').read_text(encoding='utf-8'))['aufgaben']
    v36 = next(x for x in quelle5 if x['kennung'] == 'VT5-036')
    assert v36['pool'] == 'test' and v36['ersetzt_test'] is True and v36['vorrat'] is True and v36['lernkarte'] == 'erkennen', 'VT5-036: Test mit ersetzt_test, aber Vorrat'
    assert [x['kennung'] for x in quelle5 if x.get('vorrat') is True] == [f'VT5-0{i}' for i in range(36, 41)]
    assert not {f'VT5-0{i}' for i in range(36, 41)} & kn
    g304 = [g for g in gruppen if g['e'] == 304]
    assert [g['l'] for g in g304] == ['vervielfachen', 'pruefen'] and not any(g['l'] == 'erkennen' for g in gruppen)
    begriff_tests = [it['k'] for g in g304 for it in g['items'] if it['pool'] == 'test' and it['row']['t'] == 'begriff']
    assert begriff_tests == ['VT5-046'], begriff_tests
    assert [it['k'] for g in g304 if g['l'] == 'pruefen' for it in g['items'] if it['pool'] == 'test'] == ['VT5-046']
    assert {it['row']['t'] for g in g304 if g['l'] == 'pruefen' for it in g['items']} == {'begriff'}
    teil1_vorrat()
    # Blöcke und Plätze: eigene Blöcke 7, 8, 9
    plan = P.kontext(runde='3')['plan']
    for g in gruppen:
        b = BLOCK[{'VT3': 'vtest-3', 'VT4': 'vtest-4', 'VT5': 'vtest-5'}[g['gk'][:3]]]
        for it in g['items']:
            if it['pool'] == 'test':
                assert 0 < it['nr'] - plan[g['s']].get('max_r', 0) - 80000 - 1000 * b < 1000, (it['k'], it['nr'])
            else:
                assert 0 < it['nr'] + 100000 - 1000 * b < 1000, (it['k'], it['nr'])
    # Kennungen und Plätze gegen die TEXTE von Paket 6 und der Wellen 1 bis 3
    p6 = sql_zeilen('vtest6_einspielen.sql')
    assert len(p6) == 265 and sql_zeilen('vtest6_probe.sql') == p6
    frueher = list(p6)
    for n in ('vtest_w1_einspielen.sql', 'vtest_w2_einspielen.sql', 'vtest_w3_einspielen.sql'):
        z = sql_zeilen(n)
        assert len(z) == {'vtest_w1_einspielen.sql': 125, 'vtest_w2_einspielen.sql': 135, 'vtest_w3_einspielen.sql': 105}[n], n
        frueher += z
    plaetze7 = {(g['e'], it['nr']): it['k'] for g in gruppen for it in g['items']}
    assert len(plaetze7) == 60, 'doppelter Platz im Paket selbst'
    assert not {(e, r) for _, e, r in frueher} & set(plaetze7), sorted({(e, r) for _, e, r in frueher} & set(plaetze7))
    assert not {k for k, _, _ in frueher} & kn
    for ordner, (_, stems) in V6.QUELLEN.items():      # auch gegen ALLE Kennungen der Quelldateien von Paket 6 (Vorrat eingeschlossen)
        for st in stems:
            ks = {x['kennung'] for x in json.loads((WURZEL / 'inhalte/mathe-profi' / ordner / f'{st}.json').read_text(encoding='utf-8'))['aufgaben']}
            assert not ks & kn, (ordner, st)
    # Gegenstück: mit den Blöcken von Paket 6 (4, 5, 6) lägen zehn Aufgaben von Paket 7 auf Plätzen von Paket 6 (Einheit 304) – darum die eigenen Blöcke
    gruppen_alt, einsp_alt = paket7_mit_blocks_von_6()
    plaetze_alt = {(g['e'], it['nr']) for g in gruppen_alt for it in g['items']}
    kollision = plaetze_alt & {(e, r) for _, e, r in frueher}
    assert len(kollision) == 10 and {e for e, _ in kollision} == {304}, sorted(kollision)
    # Texte
    texte = {n: (AUS / n).read_text(encoding='utf-8') for n in (f'{NAME}_probe.sql', f'{NAME}_einspielen.sql')}
    n_fb = sum(len(it['fb']) for g in gruppen for it in g['items'])
    n_rg = sum(1 for g in gruppen for it in g['items'] if it['regel'])
    assert (n_fb, n_rg) == (178, 60), (n_fb, n_rg)
    for n, t in texte.items():
        c = ohne_kommentar(t)
        assert "'aufgaben', 60, 'fehlbilder', %d, 'regeln', %d, 'schema', 0" % (n_fb, n_rg) in t and '12 Verstehens-Lernziele, 60 neue Aufgaben' in t, n
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', c) and ' exception when ' not in c.lower() and 'for update' not in c.lower() and 'advisory' not in c, n
        assert 'freigegeben = false' not in c and 'set status' not in c, n
        rest = re.sub(r'on commit drop', '', c)
        assert not re.search(r'(?i)\bdrop\s+(table|function|trigger|schema|column|index|view|constraint)', rest), n
        assert not re.search(r'(?i)(^|;|\s)delete\s+from\s+(schule\.|vt_)', c) and not re.search(r'(?i)\btruncate\s+(table\s+)?(schule\.|vt_)', c), n
        assert not re.search(r'(?i)\bupdate\s+schule\.', c) and not re.search(r'(?i)\balter\s+table', c), n
        assert set(re.findall(r'(?i)insert\s+into\s+(schule\.\w+)', c)) == {'schule.aufgabe_regel', 'schule.aufgabe_fehlbild', 'schule.aufgabe_vtest'}, n
        assert 'ETAPPEN-REGEL' in t and "'uebersprungen'" in t and "'je_thema'" in t and "'uebersprungene_paare'" in t, n
        assert 'ein Platz (reihenfolge) des Pakets ist in Einheit %s schon belegt' in t and 'eine Kennung des Pakets ist in schule.aufgabe_vtest schon vergeben' in t, n
        assert 'Inhalts-Commit vtest-3 7f8788f1, vtest-4 0e830812, vtest-5 b9c2bdf3' in t and 'inhalte/plan/vtest-paket-7.md' in t and 'PAKET 7 (Urteil 1379)' in t, n
        assert 'VT5-046' in t and 'VT5-036 bis 040' in t and '4c310a915ec15a6149dfecb1813ab3f3' in t, n
        for b in range(1, 7): assert f'Block {b}' not in t.replace('Block 1 bis 6', ''), n
        assert not any(f"'{k}'" in t for k in VORRAT), n      # keine Vorrat-Kennung als Datenwert im Paket
    assert 'PROBELAUF bestanden' in texte[f'{NAME}_probe.sql'] and 'PROBELAUF' not in texte[f'{NAME}_einspielen.sql']
    print(f'Teil 1: Wellen 1 bis 3 und Paket 6 byte-gleich zu origin/lernen-app, 4 Quelldateien unverändert (md5 und git show), 4 Einheiten, 12 Lernziele, 60 Aufgaben, {n_fb} Fehlbilder, '
          f'{n_rg} Regeln, 15 Vorrat-Aufgaben nicht dabei (VT5-036 bis 040 nicht; Etappe begriff: VT5-046 einziger Test), je Etappe ein Lernziel, Plätze/Kennungen frei gegen Paket 6 und Wellen')
    return gruppen, texte, n_fb, n_rg, einsp_alt


def paket7_mit_blocks_von_6():
    """Paket 7 so gebaut, als hätte es die Blöcke 4, 5, 6 von Paket 6 (nur im Speicher; die Datei bleibt, wie sie ist): Gegenprobe für die Platz-Prüfung."""
    blk = W.PAKETE['7'].pop('block')
    try:
        g, k = W.paket_daten('7', [])
        einsp = W.paket_pakete('7', g, k)[1][1]
    finally:
        W.PAKETE['7']['block'] = blk
    assert W.PAKETE['7']['block'] == {'3': 7, '4': 8, '5': 9}
    return g, einsp


def teil1_vorrat():
    """Vorrat im Werkzeug: VT5-036 bis 040 werden nicht als Paket-Aufgaben gelesen; ohne Kennzeichen kämen sie ins Paket (Gegenprobe) und der Erzeuger bräche an der Etappen-Regel ab."""
    k = P.kontext(runde='5', nur_dateien={'groessen.proportional_teil2'})
    assert sorted(x for _, _, x in k['vorrat']) == [f'VT5-0{i}' for i in range(36, 41)], k['vorrat']
    assert k['nur_vorrat'] == {('groessen.proportional_teil2', 'erkennen')} and len(k['eintraege']) == 10
    assert all(x.get('vorrat') is not True for _, x in k['eintraege'])
    k3 = P.kontext(runde='3', nur_dateien={'funktionen.grundbegriffe'})
    assert len(k3['vorrat']) == 10 and len(k3['eintraege']) == 25 and not k3['nur_vorrat']
    with tempfile.TemporaryDirectory() as d:
        t = json.loads((WURZEL / 'inhalte/mathe-profi/vtest-5/groessen.proportional_teil2.json').read_text(encoding='utf-8'))
        for x in t['aufgaben']: x.pop('vorrat', None)
        (Path(d) / 'groessen.proportional_teil2.json').write_text(json.dumps(t, ensure_ascii=False), encoding='utf-8')
        k2 = P.kontext(runde='5', ordner=d, nur_dateien={'groessen.proportional_teil2'})
        assert not k2['vorrat'] and len(k2['eintraege']) == 15 and not k2['nur_vorrat']
        # ohne Kennzeichen: Lernziel erkennen käme mit VT5-036 als Test ins Paket und läge mit pruefen in derselben Etappe „begriff“ -> Abbruch des Erzeugers
        kk = W.paket_kontext('7', '5', ['--ordner', d])
        gr = W.daten(kk)
        assert sorted(g['l'] for g in gr) == ['erkennen', 'pruefen', 'vervielfachen']
        assert [it['k'] for g in gr if g['l'] == 'erkennen' for it in g['items'] if it['pool'] == 'test'] == ['VT5-036']
        try:
            W.paket(kk, gr, False, 'VTP7', 'x', None, 'x', etappe=True)
            raise AssertionError('hätte abbrechen müssen')
        except SystemExit as ex:
            assert 'je Etappe höchstens eines' in str(ex) and 'begriff' in str(ex), ex
    fehler, _, _, _ = P.runde_pruefen(W.paket_kontext('7', '5', []))
    assert not fehler, fehler


def bestand7(pg):
    """Bestand wie vtest6_test.bestand6, dazu die Einheiten dieses Pakets (16, 31; 21 und 304 stehen schon über Welle 2 und Paket 6)."""
    alt = V6.EINHEITEN
    V6.EINHEITEN = {**alt, **EINHEITEN}
    try:
        V6.bestand6(pg)
    finally:
        V6.EINHEITEN = alt


def md5_rest(pg, kennungen):
    """Fingerabdruck von allem AUSSER den Aufgaben dieses Pakets und den Fremdzeilen des Tests: aufgabe, aufgabe_vtest, Regeln, Fehlbilder (auch Paket 6 darin)."""
    liste = ', '.join(f"'{k}'" for k in sorted(kennungen))
    aus = (f"not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id and k.kennung in ({liste})) and x.frage->>'text' not like 'Fremde Aufgabe VTF-%'")
    ids = f"select x.id from schule.aufgabe x where {aus}"
    return '/'.join([
        wert(pg, f"select md5(string_agg(x::text, '|' order by x.id)) from schule.aufgabe x where {aus}"),
        wert(pg, f"select md5(string_agg(k::text, '|' order by k.aufgabe_id)) from schule.aufgabe_vtest k where k.aufgabe_id in ({ids})"),
        wert(pg, f"select md5(coalesce(string_agg(r::text, '|' order by r.aufgabe_id), '')) from schule.aufgabe_regel r where r.aufgabe_id in ({ids})"),
        wert(pg, f"select md5(coalesce(string_agg(f::text, '|' order by f.aufgabe_id, f.nr), '')) from schule.aufgabe_fehlbild f where f.aufgabe_id in ({ids})")])


def fremd_im_selben_lauf(pg, gruppen, schluessel, lz_neu, r, einheit=None, kennung=None):
    """SQL-Text: eine fremde Aufgabe (Platz r, optional mit Kennung) – im SELBEN Lauf wie das Paket (-1: eine Transaktion), alles rollt mit dem erwarteten Fehler zurück."""
    g = next(x for x in gruppen if x['s'] == schluessel[0] and x['l'] == schluessel[1])
    row = json.loads(json.dumps(g['items'][1]['row']))
    row['l'], row['r'], row['f'] = lz_neu, r, {'text': 'Fremde Platzaufgabe (Test)'}
    e = einheit or g['e']
    t = f"select schule.aufgaben_einfuegen({e}, $j${json.dumps([row], ensure_ascii=False)}$j$::jsonb);\n"
    if kennung:
        t += f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, schema) select id, '{kennung}', false from schule.aufgabe where einheit_id = {e} and frage->>'text' = 'Fremde Platzaufgabe (Test)';\n"
    return t


def teil2(gruppen, texte, n_fb, n_rg, einsp_alt, icu, fall):
    if icu: os.environ['RB_PG_ICU'] = icu
    else: os.environ.pop('RB_PG_ICU', None)
    pg = T.PG(T.pg_bin())
    name = icu or 'C'
    try:
        BT.aufbauen(pg, [])
        bestand7(pg)
        probe, einsp = texte[f'{NAME}_probe.sql'], texte[f'{NAME}_einspielen.sql']
        p6 = (AUS / 'vtest6_einspielen.sql').read_text(encoding='utf-8')
        kennungen7 = {it['k'] for g in gruppen for it in g['items']}
        assert 'erst VTEST-S einspielen' in err(pg.paket(einsp, erwartet_fehler='erst VTEST-S einspielen'))
        pg.sql(VSE.kern_sql())
        vor = V6.summe(pg)
        assert 'erst VTEST-S und FT-A einspielen' in err(pg.paket(einsp, erwartet_fehler='erst VTEST-S und FT-A einspielen')) and V6.summe(pg) == vor
        assert 'erst VTEST-S und FT-A einspielen' in err(pg.paket(probe, erwartet_fehler='erst VTEST-S und FT-A einspielen'))
        for n in ('vtest_w1_einspielen.sql', 'vtest_w2_einspielen.sql'):      # verlangen noch den Stand VTEST-S: vor FT-A
            pg.paket((AUS / n).read_text(encoding='utf-8'))
        V6.fta_nachbau(pg)
        # Paket 6 EINGESPIELT (Voraussetzung dieses Pakets)
        out = pg.paket(p6)
        assert 'VTP6 BERICHT: Lernziele 53 (neu 53, schon fertig 0, übersprungen 0) | Aufgaben neu 265' in out, out[-800:]
        assert wert(pg, "select count(*) from schule.aufgabe_vtest where kennung ~ '^VT[345]-'") == '265'
        assert wert(pg, f"select count(*) from schule.aufgabe_vtest where kennung in ({', '.join(chr(39) + k + chr(39) for k in sorted(kennungen7 | VORRAT))})") == '0'
        best = md5_rest(pg, kennungen7)
        flug0 = {e: flug(pg, e, 0) for e in EINHEITEN.values()}
        flug1v = {e: flug(pg, e, 1) for e in EINHEITEN.values()}
        # Zwischenstand: eine Aufgabe einer Gruppe schon da -> Abbruch, nichts geblieben
        g0 = next(g for g in gruppen if (g['s'], g['l']) == ('stochastik.grundbegriffe', 'darstellen'))
        vor = V6.summe(pg)
        out = pg.sql(f"select schule.aufgaben_einfuegen({g0['e']}, $j${json.dumps([g0['items'][1]['row']], ensure_ascii=False)}$j$::jsonb);\n"
                     f'do $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='VTP7 ABBRUCH')
        assert 'Zwischenstand' in err(out), err(out)[:400]
        assert V6.summe(pg) == vor
        # Harte Prüfung der Plätze: eine fremde Aufgabe auf einem Platz des Pakets (Test- und Korrektur-Platz, Einheit 304 und 21), alles zurück
        for schl, lz_neu, r, ei in ((('groessen.proportional_teil2', 'pruefen'), 'erkennen', 89575, 304), (('groessen.proportional_teil2', 'vervielfachen'), 'erkennen', -90998, 304),
                                    (('gleichungen.formeln', 'einsetzen'), 'ein_schritt', 87002, 21), (('funktionen.grundbegriffe', 'stelle'), 'eindeutig', -92993, 16)):
            t = fremd_im_selben_lauf(pg, gruppen, schl, lz_neu, r)
            out = pg.sql(t + f'do $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;',
                         erwartet_fehler=f'ein Platz (reihenfolge) des Pakets ist in Einheit {ei} schon belegt')
            assert 'VTP7 ABBRUCH' in err(out) and V6.summe(pg) == vor, err(out)[:300]
        # Harte Prüfung der Kennungen: eine fremde Aufgabe trägt schon die Kennung VT4-067
        t = fremd_im_selben_lauf(pg, gruppen, ('stochastik.grundbegriffe', 'begriffe'), 'rel_haeufigkeit', 70777, kennung='VT4-067')
        out = pg.sql(t + f'do $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='eine Kennung des Pakets ist in schule.aufgabe_vtest schon vergeben')
        assert V6.summe(pg) == vor
        # Gegenprobe: Paket 7 mit den Blöcken von Paket 6 gegen das EINGESPIELTE Paket 6 – Abbruch an Einheit 304 (Plätze von faktor/graph), nichts geschrieben
        out = pg.paket(einsp_alt, erwartet_fehler='ein Platz (reihenfolge) des Pakets ist in Einheit 304 schon belegt')
        assert V6.summe(pg) == vor
        # Fremde Zeilen, die NICHT als Versorgung zählen: Schema-Aufgabe, gesperrte Verstehens-Aufgabe, gleiche Teilfähigkeit in anderer Einheit
        V6.fremd(pg, gruppen, ('stochastik.grundbegriffe', 'begriffe'), 'rel_haeufigkeit', 'VTF-001', schema=True)
        V6.fremd(pg, gruppen, ('funktionen.grundbegriffe', 'mengen'), 'eindeutig', 'VTF-002', gesperrt=True, r=70001)
        V6.fremd(pg, gruppen, ('groessen.proportional_teil2', 'pruefen'), 'ein_schritt', 'VTF-003', einheit=EINHEITEN['gleichungen.formeln'], r=70002)   # Teilfähigkeit begriff, aber in Einheit 21
        vor = V6.summe(pg)
        out = err(pg.paket(probe, erwartet_fehler='PROBELAUF bestanden'))
        L = len(gruppen)
        assert f'VTP7 BERICHT: Lernziele {L} (neu {L}, schon fertig 0, übersprungen 0)' in out and 'übersprungen: keine' in out, out[:900]
        assert V6.summe(pg) == vor
        skip = []
        if fall == 'mit':
            # zwei Etappen mit fremden, freigegebenen Verstehens-Aufgaben (wie von einer früheren Lieferung): stochastik.grundbegriffe/rel_haeufigkeit und funktionen.grundbegriffe/stelle
            for s, l, lz_neu, k in (('stochastik.grundbegriffe', 'rel_haeufigkeit', 'begriffe', 'VTF-004'), ('funktionen.grundbegriffe', 'stelle', 'eindeutig', 'VTF-005')):
                aid, t = V6.fremd(pg, gruppen, (s, l), lz_neu, k, r=70010 + len(skip))
                skip.append((s, l, t, k, aid))
        n = L - len(skip)
        vor = V6.summe(pg)
        kopf = (f'VTP7 BERICHT: Lernziele {L} (neu {n}, schon fertig 0, übersprungen {len(skip)}) | Aufgaben neu {5 * n} (test {n}, korrektur {2 * n}, sicherung {2 * n}), '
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
        # Einspielen, Zweitlauf, alles übrige (Bestand, Wellen, Paket 6) byteidentisch
        out = pg.paket(einsp)
        assert kopf in out and 'eingespielt' in out, out[-1200:]
        assert md5_rest(pg, kennungen7) == best, 'Bestand, Wellen oder Paket 6 verändert'
        assert wert(pg, f"select count(*) from schule.aufgabe_vtest where kennung in ({', '.join(chr(39) + k + chr(39) for k in sorted(kennungen7))})") == str(5 * n)
        assert wert(pg, "select count(*) from schule.aufgabe_vtest where kennung ~ '^VT[345]-'") == str(265 + 5 * n)
        assert wert(pg, f"select count(*) from schule.aufgabe a join schule.aufgabe_vtest k on k.aufgabe_id = a.id where k.kennung in ({', '.join(chr(39) + k + chr(39) for k in sorted(kennungen7))}) "
                        "and a.freigegeben and a.zaehlt = 'ja'") == str(5 * n)
        # Vorrat nirgends in der Datenbank (VT5-036 bis 040 und die zehn Zusatzaufgaben der Funktionen)
        assert wert(pg, f"select count(*) from schule.aufgabe_vtest where kennung in ({', '.join(chr(39) + k + chr(39) for k in sorted(VORRAT))})") == '0'
        assert wert(pg, "select count(*) from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id where a.einheit_id = 304 and a.variante_gruppe = 'erkennen'") == '0'
        for s, l, t, k, aid in skip:   # nichts von den übersprungenen Lernzielen in der Datenbank
            g = next(x for x in gruppen if x['s'] == s and x['l'] == l)
            assert wert(pg, f"select count(*) from schule.aufgabe_vtest where kennung in ({', '.join(chr(39) + it['k'] + chr(39) for it in g['items'])})") == '0', (s, l)
        nach = V6.summe(pg)
        out = pg.paket(einsp)
        assert f'VTP7 BERICHT: Lernziele {L} (neu 0, schon fertig {n}, übersprungen {len(skip)}) | Aufgaben neu 0' in out, out[-1200:]
        assert V6.summe(pg) == nach
        # Etappe „begriff“ der Einheit 304: der einzige ersetzende Test ist VT5-046
        ersetzende = wert(pg, "select coalesce(string_agg(k.kennung, ',' order by k.kennung), '') from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id "
                              "where a.einheit_id = 304 and a.pool = 'test' and a.teilfaehigkeit = 'begriff' and k.ersetzt_test is not null and a.freigegeben")
        assert ersetzende == 'VT5-046', ersetzende
        vt46 = int(wert(pg, "select aufgabe_id from schule.aufgabe_vtest where kennung = 'VT5-046'"))
        alt_erkennen = {int(x) for x in wert(pg, "select string_agg(id::text, ',') from schule.aufgabe a where a.einheit_id = 304 and a.pool = 'test' and a.variante_gruppe = 'erkennen' and a.freigegeben "
                                                "and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)").split(',')}
        f304 = flug(pg, 304, 1)
        assert vt46 in f304 and alt_erkennen <= set(f304), 'Verstehens-Modus: VT5-046 für pruefen; erkennen behält seine alte Test-Aufgabe (VT5-036 ist Vorrat)'
        # Flugtest je Einheit: Schalter 0 unverändert; Schalter 1 = je eingespieltem Lernziel die ersetzende Aufgabe
        liste = ', '.join(f"'{k}'" for k in sorted(kennungen7))
        for e in EINHEITEN.values():
            assert flug(pg, e, 0) == flug0[e], e
            f1 = flug(pg, e, 1)
            q = f"from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id where a.einheit_id = {e} and k.ersetzt_test is not null and k.kennung in ({liste})"
            neu = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.aufgabe_id::text, ','), '') {q}").split(',') if x}
            ersetzt = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.ersetzt_test::text, ','), '') {q}").split(',') if x}
            assert neu and ersetzt <= set(flug1v[e]) and set(f1) == (set(flug1v[e]) - ersetzt) | neu and len(f1) == len(flug1v[e]), (e, f1, flug1v[e])
        print(f'[{name}/{fall}] Paket 6 vorher eingespielt; ohne VTEST-S/FT-A Abbruch; Zwischenstand bricht ab; Platz- und Kennungs-Prüfung hart (auch Paket 7 mit Blöcken von 6 gegen Paket 6); '
              f'{len(skip)} übersprungen, {n} Lernziele eingespielt ({5 * n} Aufgaben); Zweitlauf fertig; Bestand, Wellen, Paket 6 byteidentisch; Vorrat nicht da; Etappe begriff = VT5-046; Flugtest je Modus')
    finally:
        pg.ende()


def main():
    a = teil1()
    if not T.pg_bin():
        print('Teil 2 übersprungen (kein Postgres)')
    else:
        alt = os.environ.get('RB_PG_ICU')
        try:
            for icu, fall in ((None, 'mit'), ('de-DE', 'ohne'), (None, 'ohne'), ('de-DE', 'mit')):
                teil2(*a[:4], a[4], icu, fall)
        finally:
            if alt is None: os.environ.pop('RB_PG_ICU', None)
            else: os.environ['RB_PG_ICU'] = alt
    print('OK')


if __name__ == '__main__':
    main()
