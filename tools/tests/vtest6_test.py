"""Test des Einspiel-Pakets 6 „Verstehen in Tests“ (tools/vtest_sql.py --paket 6): tools/tests/aus/vtest6_{probe,einspielen}.sql.
Inhalt (Urteil 1374): 13 Themendateien aus vtest-3 (6), vtest-4 (2), vtest-5 (5), je Lernziel 1 Test, 2 Korrektur, 2 Sicherung; Vorrat-Aufgaben nicht dabei;
je Etappe (Einheit + Teilfähigkeit) höchstens ein Lernziel – schon versorgte Etappen werden beim Einspielen übersprungen und gemeldet.

Teil 1 (immer): Pakete auf dem Stand, Wellen 1 bis 3 auf dem Stand UND byte-gleich zu origin/lernen-app (diese Änderung darf sie nicht berühren); Quelldateien unverändert
  (md5, wenn die Commits im Repo liegen: auch gegen `git show <commit>:<pfad>`); Abgrenzung (Einheiten, 53 Lernziele, 265 Aufgaben, keine Vorrat-Kennung, keine ausgeschlossene Datei,
  je Lernziel 1/2/2, je Etappe ein Lernziel); Vorrat-Auswertung im Werkzeug (mit Gegenprobe); Paket-Text (nur INSERT, kein DROP/DELETE/UPDATE auf Tabellen, keine Sperre).
Teil 2 (nur mit lokalem Postgres; NACHBAU wie vtest_w3_test.py, NICHT die echte Datenbank), je Kollation C und ICU de-DE (zwei Fälle): Bestand der 13 Einheiten + Wellen 1 und 2;
  ohne VTEST-S Abbruch, mit VTEST-S aber ohne FT-A (test_starten_intern 4c31…) Abbruch, Nachbau dann auf FT-A-Stand (Funktionstext der Migration 20261218); Zwischenstand = Abbruch, nichts geblieben; fremde Zeilen, die NICHT als Versorgung zählen (Schema, gesperrt, andere Einheit) überspringen nichts;
  Fall „mit“: zwei fremde Verstehens-Aufgaben in zwei Etappen -> genau diese zwei Lernziele werden übersprungen (Probe rollt zurück; Einspielen; Zweitlauf „fertig“, nichts geändert);
  Fall „ohne“: alle 53 Lernziele werden eingespielt; Bestand byteidentisch; Flugtest je Einheit: Schalter 0 = nur Bestand, Schalter 1 = je eingespieltem Lernziel die ersetzende Aufgabe.
Aufruf: python3 -I tools/tests/vtest6_test.py   (endet mit OK; RB_PG_PORT=… wählt einen anderen Port, wenn ein fremder Testlauf 55433 belegt)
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
import fta_einspielen as FA  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
NAME = 'vtest6'
EINHEITEN = {'messen.volumen': 95, 'daten.darstellen': 13, 'daten.kennwerte': 14, 'geometrie.winkel': 49, 'zahlen.ganz': 39, 'zahlen.potenzen_basis': 41,
             'funktionen.linear': 17, 'terme.umformen_teil2': 305,
             'stochastik.kombinatorik': 53, 'groessen.proportional': 67, 'groessen.proportional_teil2': 304, 'messen.koerper_darstellung': 28, 'messen.koerper_berechnung': 52}
AUSGESCHLOSSEN = ('funktionen.grundbegriffe', 'gleichungen.formeln', 'stochastik.grundbegriffe')
QUELLEN = {'vtest-3': ('f8e99447', ['messen.volumen', 'daten.darstellen', 'daten.kennwerte', 'geometrie.winkel', 'zahlen.ganz', 'zahlen.potenzen_basis']),
           'vtest-4': ('10a0b168', ['funktionen.linear', 'terme.umformen_teil2']),
           'vtest-5': ('814ae9de', ['stochastik.kombinatorik', 'groessen.proportional', 'groessen.proportional_teil2_b', 'messen.koerper_darstellung', 'messen.koerper_berechnung'])}
err, wert, flug, py = W1.err, W1.wert, W1.flug, W2.py


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    for nr in ('1', '2', '3'):
        p = py('tools/vtest_sql.py', '--welle', nr, '--pakete', '--pruefen')
        assert p.returncode == 0, (nr, p.stderr)
    for n in [f'vtest_w1_{x}.sql' for x in ('probe', 'einspielen', 'ueberschlag_probe', 'ueberschlag_einspielen')] + [f'vtest_w{i}_{x}.sql' for i in (2, 3) for x in ('probe', 'einspielen')]:
        alt = subprocess.run(['git', 'show', f'origin/lernen-app:tools/tests/aus/{n}'], capture_output=True, cwd=str(WURZEL), check=True).stdout
        assert (AUS / n).read_bytes() == alt, f'{n} nicht byte-gleich zu origin/lernen-app'
    p = py('tools/vtest_sql.py', '--paket', '6', '--pakete', '--pruefen')
    assert p.returncode == 0 and 'OK' in p.stdout, p.stderr
    # Quelldateien unverändert
    md5 = {}
    for ordner, (commit, stems) in QUELLEN.items():
        git_da = subprocess.run(['git', 'cat-file', '-e', f'{commit}^{{commit}}'], cwd=str(WURZEL), capture_output=True).returncode == 0
        for st in stems:
            f = WURZEL / 'inhalte/mathe-profi' / ordner / f'{st}.json'
            h = hashlib.md5(f.read_bytes()).hexdigest()
            assert W.PAKETE['6']['md5'][f'{ordner}/{st}'] == h, (ordner, st, h)
            md5[f'{ordner}/{st}.json'] = h
            if git_da:
                roh = subprocess.run(['git', 'show', f'{commit}:inhalte/mathe-profi/{ordner}/{st}.json'], cwd=str(WURZEL), capture_output=True, check=True).stdout
                assert hashlib.md5(roh).hexdigest() == h, f'{ordner}/{st}.json weicht von {commit} ab'
    for u in AUSGESCHLOSSEN + ('groessen.proportional_teil2',):
        assert u not in ' '.join(sum((v[1] for v in QUELLEN.values()), [])) or u == 'groessen.proportional_teil2' and 'groessen.proportional_teil2_b' in QUELLEN['vtest-5'][1]
    assert 'groessen.proportional_teil2' not in QUELLEN['vtest-5'][1]
    # Abgrenzung
    gruppen, kontexte = W.paket_daten('6', [])
    assert len(gruppen) == 53 and sum(len(g['items']) for g in gruppen) == 265
    assert {g['s']: g['e'] for g in gruppen} == EINHEITEN, {g['s']: g['e'] for g in gruppen}
    assert not {g['s'] for g in gruppen} & set(AUSGESCHLOSSEN)
    assert sorted(g['l'] for g in gruppen if g['s'] == 'groessen.proportional_teil2') == ['faktor', 'graph']       # nicht erkennen, vervielfachen, pruefen (Datei ohne _b)
    kn = {it['k'] for g in gruppen for it in g['items']}
    vorrat = set()
    for ordner, (_, stems) in QUELLEN.items():
        for st in stems:
            for x in json.loads((WURZEL / 'inhalte/mathe-profi' / ordner / f'{st}.json').read_text(encoding='utf-8'))['aufgaben']:
                if x.get('vorrat') is True: vorrat.add(x['kennung'])
    assert len(vorrat) == 51 and not vorrat & kn, 'Vorrat darf nie im Paket stehen'
    assert not {'VT3-137', 'VT3-142'} & kn      # Beispiele aus zahlen.ganz (deuten, ordnen)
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
    assert {it['k'] for g in gruppen for it in g['items']} == kn and len(kn) == 265
    frueher = {it['k'] for nr in ('1', '2', '3') for g in W.welle_daten(nr, [])[0] for it in g['items']}
    assert not frueher & kn
    # Etappen-Regel im Erzeuger: zwei Lernziele in einer Etappe = Abbruch beim Bau
    try:
        W.paket(kontexte[0], [dict(gruppen[0]), dict(gruppen[0], l='doppelt', gk='VTP6:x:doppelt')], False, 'VTP6', 'x', None, 'x', etappe=True)
        raise AssertionError('hätte abbrechen müssen')
    except SystemExit as ex:
        assert 'je Etappe höchstens eines' in str(ex), ex
    # Texte
    texte = {n: (AUS / n).read_text(encoding='utf-8') for n in (f'{NAME}_probe.sql', f'{NAME}_einspielen.sql')}
    n_fb = sum(len(it['fb']) for g in gruppen for it in g['items'])
    n_rg = sum(1 for g in gruppen for it in g['items'] if it['regel'])
    for n, t in texte.items():
        c = ohne_kommentar(t)
        assert "'aufgaben', 265, 'fehlbilder', %d, 'regeln', %d, 'schema', 0" % (n_fb, n_rg) in t and '53 Verstehens-Lernziele, 265 neue Aufgaben' in t, n
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', c) and ' exception when ' not in c.lower() and 'for update' not in c.lower() and 'advisory' not in c, n
        assert 'freigegeben = false' not in c and 'set status' not in c, n
        # nur Einfügen: kein DROP (außer „on commit drop“ der eigenen Temp-Tabellen), kein DELETE, kein TRUNCATE, kein UPDATE auf Tabellen des Schemas schule
        rest = re.sub(r'on commit drop', '', c)
        assert not re.search(r'(?i)\bdrop\s+(table|function|trigger|schema|column|index|view|constraint)', rest), n
        assert not re.search(r'(?i)(^|;|\s)delete\s+from\s+(schule\.|vt_)', c) and not re.search(r'(?i)\btruncate\s+(table\s+)?(schule\.|vt_)', c), n
        assert not re.search(r'(?i)\bupdate\s+schule\.', c) and not re.search(r'(?i)\balter\s+table', c), n
        assert set(re.findall(r'(?i)insert\s+into\s+(schule\.\w+)', c)) == {'schule.aufgabe_regel', 'schule.aufgabe_fehlbild', 'schule.aufgabe_vtest'}, n
        assert 'ETAPPEN-REGEL' in t and "'uebersprungen'" in t and "'je_thema'" in t and "'uebersprungene_paare'" in t, n
        assert 'Inhalts-Commit vtest-3 f8e99447, vtest-4 10a0b168, vtest-5 814ae9de' in t, n
    assert 'PROBELAUF bestanden' in texte[f'{NAME}_probe.sql'] and 'PROBELAUF' not in texte[f'{NAME}_einspielen.sql']
    teil1_vorrat()
    print(f'Teil 1: Paket 6 auf dem Stand, Wellen 1 bis 3 byte-gleich zu origin/lernen-app, 13 Quelldateien unverändert (md5), 53 Lernziele, 265 Aufgaben, {n_fb} Fehlbilder, '
          f'{n_rg} Regeln, 51 Vorrat-Aufgaben nicht dabei, je Etappe ein Lernziel; Vorrat-Auswertung im Werkzeug geprüft')
    return gruppen, texte, n_fb, n_rg, md5


def teil1_vorrat():
    """Werkzeug: Aufgaben mit „vorrat“: true werden nicht gelesen; ein Lernziel nur aus Vorrat entfällt; ohne Markierung kämen sie ins Paket (Gegenprobe)."""
    k = P.kontext(runde='3', nur_dateien={'zahlen.ganz'})
    assert len(k['vorrat']) == 15 and len(k['eintraege']) == 10, (len(k['vorrat']), len(k['eintraege']))
    assert k['nur_vorrat'] == {('zahlen.ganz', 'deuten'), ('zahlen.ganz', 'ordnen'), ('zahlen.ganz', 'sach')}, k['nur_vorrat']
    assert all(x.get('vorrat') is not True for _, x in k['eintraege'])
    with tempfile.TemporaryDirectory() as d:
        t = json.loads((WURZEL / 'inhalte/mathe-profi/vtest-3/zahlen.ganz.json').read_text(encoding='utf-8'))
        for x in t['aufgaben']: x.pop('vorrat', None)
        (Path(d) / 'zahlen.ganz.json').write_text(json.dumps(t, ensure_ascii=False), encoding='utf-8')
        k2 = P.kontext(runde='3', ordner=d, nur_dateien={'zahlen.ganz'})
        assert not k2['vorrat'] and len(k2['eintraege']) == 25 and not k2['nur_vorrat']
        # nur_dateien: andere Dateien des Ordners werden nicht gelesen
        shutil.copyfile(WURZEL / 'inhalte/mathe-profi/vtest-3/zahlen.potenzen_basis.json', Path(d) / 'zahlen.potenzen_basis.json')
        assert len(P.kontext(runde='3', ordner=d, nur_dateien={'zahlen.ganz'})['eintraege']) == 25
        assert len(P.kontext(runde='3', ordner=d)['eintraege']) == 30
    # Das Paket enthält keine Vorrat-Aufgabe: Zählung je Datei (vtest-3: nur nicht markierte)
    g, _ = W.paket_daten('6', [])
    n3 = sum(len(x['items']) for x in g if x['gk'].startswith('VT3:'))
    assert n3 == 80 and sum(len(x['items']) for x in g if x['gk'].startswith('VT4:')) == 65 and sum(len(x['items']) for x in g if x['gk'].startswith('VT5:')) == 120
    # Vorrat-Datei gegen auswahl.json: Ergänzungsrunde 3 mit ganz/potenzen läuft ohne FEHLER wegen der Vorrat-Lernziele
    fehler, _, je, _ = P.runde_pruefen(W.paket_kontext('6', '3', []))
    assert not fehler, fehler


def fta_nachbau(pg):
    """Nachbau-Stand NACH FT-A (Paket tools/tests/aus/fta_einspielen.sql, live eingespielt): test_starten_intern mit dem Text der Migration 20261218 (md5 4c31…, gleiche Eigenschaften
    wie vorher); test_bereit als Platzhalter ohne offene Etappen (das Tor selbst prüft tools/tests/fta_test.py; hier geht es um die Auswahl der Verstehens-Aufgaben dahinter)."""
    eig = ("select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) "
           "from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure('schule.test_starten_intern(bigint, jsonb)')")
    vor = wert(pg, eig)
    s = (WURZEL / 'supabase/migrations/20261218_fta_flugtest_alle_etappen.sql').read_text(encoding='utf-8')
    i = s.index('create or replace function schule.test_starten_intern(')
    stmt = s[i:s.index('$ftx$', i)]
    pg.sql("create or replace function schule.test_bereit(p_l bigint, p_e bigint) returns jsonb language sql as $$ select jsonb_build_object('offene_etappen', '[]'::jsonb, 'test_art', 'blocktest') $$;\n" + stmt + ';')
    assert wert(pg, "select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.test_starten_intern(bigint, jsonb)')") == W.TS_FTA_MD5 == FA.stand()[FA.TS][1]
    assert wert(pg, eig) == vor, 'Eigenschaften der Funktion haben sich geändert'


def bestand6(pg):
    """Bestand der 13 Einheiten aus inhalte/themen (alle Pools, nur Lernziele der Einheit), wie live über aufgaben_einfuegen; dazu Wellen 1 und 2 (eingespielt)."""
    k = P.kontext(runde='3')
    fertig = set()
    for s in list(W2.W1_EINHEITEN) + list(W2.EINHEITEN) + list(EINHEITEN):
        e = k['plan'][s]['id'] if s in k['plan'] else P.kontext(runde='1a')['plan'][s]['id']
        if e in fertig: continue
        fertig.add(e)
        th = json.loads((WURZEL / 'inhalte/themen' / f'{P.basis(s)}.json').read_text(encoding='utf-8'))
        lz = k['plan'][s]['lz'] if s in k['plan'] else None
        rows = []
        for i, a in enumerate(th['aufgaben'], 1):
            if lz is not None and a.get('l') not in lz: continue
            r = {f: a[f] for f in P.FELDER if a.get(f) is not None}
            r['r'] = i
            rows.append(r)
        pg.sql(f"select schule.aufgaben_einfuegen({e}, $j${json.dumps(rows, ensure_ascii=False)}$j$::jsonb);")
    pg.sql("alter table schule.aufgabe disable trigger aufgabe_schutz;\nupdate schule.aufgabe a set thema_id = e.thema_id from schule.einheit e where e.id = a.einheit_id and a.thema_id is distinct from e.thema_id;\n"
           "alter table schule.aufgabe enable trigger aufgabe_schutz;")


def fremd(pg, gruppen, schluessel, lz_neu, kennung, schema=False, gesperrt=False, einheit=None, r=70000):
    """Eine „fremde“ Verstehens-Aufgabe (Kennzeichen in aufgabe_vtest) in der Etappe (Teilfähigkeit) des Lernziels `schluessel`/…: wie eine früher eingespielte Welle."""
    g = next(x for x in gruppen if x['s'] == schluessel[0] and x['l'] == schluessel[1])
    row = json.loads(json.dumps(g['items'][1]['row']))
    row['l'] = lz_neu
    row['f'] = {'text': f'Fremde Aufgabe {kennung} (Test)'}
    row['r'] = r
    e = einheit or g['e']
    pg.sql(f"select schule.aufgaben_einfuegen({e}, $j${json.dumps([row], ensure_ascii=False)}$j$::jsonb);")
    aid = wert(pg, f"select id from schule.aufgabe where einheit_id = {e} and frage->>'text' = 'Fremde Aufgabe {kennung} (Test)'")
    pg.sql(f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, schema) values ({aid}, '{kennung}', {'true' if schema else 'false'});")
    if gesperrt:
        pg.sql(f"alter table schule.aufgabe disable trigger aufgabe_schutz;\nupdate schule.aufgabe set freigegeben = false where id = {aid};\nalter table schule.aufgabe enable trigger aufgabe_schutz;")
    return int(aid), row['t']


def summe(pg):
    return wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x") + '/' + wert(pg, "select count(*) from schule.aufgabe_vtest")


def teil2(gruppen, texte, n_fb, n_rg, icu, fall):
    if icu: os.environ['RB_PG_ICU'] = icu
    else: os.environ.pop('RB_PG_ICU', None)
    pg = T.PG(T.pg_bin())
    name = icu or 'C'
    try:
        BT.aufbauen(pg, [])
        bestand6(pg)
        probe, einsp = texte[f'{NAME}_probe.sql'], texte[f'{NAME}_einspielen.sql']
        assert 'erst VTEST-S einspielen' in err(pg.paket(einsp, erwartet_fehler='erst VTEST-S einspielen'))      # Tabelle aufgabe_vtest fehlt
        pg.sql(VSE.kern_sql())
        # Stand VTEST-S ohne FT-A: das Paket verlangt FT-A (test_starten_intern 4c31…) und bricht ab, nichts geschrieben
        vor = summe(pg)
        assert 'erst VTEST-S und FT-A einspielen' in err(pg.paket(einsp, erwartet_fehler='erst VTEST-S und FT-A einspielen')) and summe(pg) == vor
        assert 'erst VTEST-S und FT-A einspielen' in err(pg.paket(probe, erwartet_fehler='erst VTEST-S und FT-A einspielen'))
        for n in ('vtest_w1_einspielen.sql', 'vtest_w2_einspielen.sql'):      # diese Pakete verlangen noch den Stand VTEST-S (fd87…): vor FT-A einspielen, wie live geschehen
            pg.paket((AUS / n).read_text(encoding='utf-8'))
        assert 'schon fertig 25' in pg.paket((AUS / 'vtest_w1_einspielen.sql').read_text(encoding='utf-8'))
        assert 'schon fertig 27' in pg.paket((AUS / 'vtest_w2_einspielen.sql').read_text(encoding='utf-8'))
        fta_nachbau(pg)
        best = wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x where not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id)")
        flug0 = {e: flug(pg, e, 0) for e in EINHEITEN.values()}
        # Alle-oder-keins: eine Aufgabe einer (nicht übersprungenen) Gruppe schon da -> Abbruch, nichts geblieben
        g0 = next(g for g in gruppen if (g['s'], g['l']) == ('daten.kennwerte', 'mittel_rueckwaerts'))
        vor = summe(pg)
        out = pg.sql(f"select schule.aufgaben_einfuegen({g0['e']}, $j${json.dumps([g0['items'][1]['row']], ensure_ascii=False)}$j$::jsonb);\n"
                     f'do $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='VTP6 ABBRUCH')
        assert 'Zwischenstand' in err(out), err(out)[:400]
        assert summe(pg) == vor
        # Fremde Zeilen, die nicht als Versorgung zählen: Schema-Aufgabe (daten.kennwerte/mittelwert), gesperrte Verstehens-Aufgabe (geometrie.winkel/uhr), gleiche Teilfähigkeit in anderer Einheit
        fremd(pg, gruppen, ('daten.kennwerte', 'mittelwert'), 'mittel_rueckwaerts', 'VTF-001', schema=True)
        fremd(pg, gruppen, ('geometrie.winkel', 'uhr'), 'kreuzung', 'VTF-002', gesperrt=True, r=70001)
        fremd(pg, gruppen, ('messen.koerper_berechnung', 'quader'), 'deuten', 'VTF-003', einheit=EINHEITEN['zahlen.ganz'], r=70002)   # Teilfähigkeit quader, aber in Einheit 39: Einheit 52 und 95 bleiben unberührt
        vor = summe(pg)
        out = err(pg.paket(probe, erwartet_fehler='PROBELAUF bestanden'))
        L = len(gruppen)
        assert f'VTP6 BERICHT: Lernziele {L} (neu {L}, schon fertig 0, übersprungen 0)' in out and 'übersprungen: keine' in out, out[:900]
        assert summe(pg) == vor
        skip = []
        if fall == 'mit':
            # zwei Etappen mit fremden, freigegebenen Verstehens-Aufgaben (wie von einer früheren Welle): zahlen.potenzen_basis/negativ und funktionen.linear/deuten
            for s, l, lz_neu, k in (('zahlen.potenzen_basis', 'negativ', 'schreibweise', 'VTF-004'), ('funktionen.linear', 'deuten', 'ablesen', 'VTF-005')):
                aid, t = fremd(pg, gruppen, (s, l), lz_neu, k, r=70010 + len(skip))
                skip.append((s, l, t, k, aid))
        n = L - len(skip)
        vor = summe(pg)
        kopf = (f'VTP6 BERICHT: Lernziele {L} (neu {n}, schon fertig 0, übersprungen {len(skip)}) | Aufgaben neu {5 * n} (test {n}, korrektur {2 * n}, sicherung {2 * n}), '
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
        assert summe(pg) == vor
        # Einspielen, Zweitlauf, Wellen weiter fertig, Bestand byteidentisch
        out = pg.paket(einsp)
        assert kopf in out and 'eingespielt' in out, out[-1200:]
        assert wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x where not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id) "
                        "and x.frage->>'text' not like 'Fremde Aufgabe VTF-%'") == best
        assert wert(pg, "select count(*) from schule.aufgabe_vtest where kennung ~ '^VT[345]-'") == str(5 * n)
        assert wert(pg, "select count(*) from schule.aufgabe a join schule.aufgabe_vtest k on k.aufgabe_id = a.id where k.kennung ~ '^VT[345]-' and a.freigegeben and a.zaehlt = 'ja'") == str(5 * n)
        for s, l, t, k, aid in skip:   # nichts von den übersprungenen Lernzielen in der Datenbank
            g = next(x for x in gruppen if x['s'] == s and x['l'] == l)
            assert wert(pg, f"select count(*) from schule.aufgabe_vtest where kennung in ({', '.join(chr(39) + it['k'] + chr(39) for it in g['items'])})") == '0', (s, l)
        nach = summe(pg)
        out = pg.paket(einsp)
        assert f'VTP6 BERICHT: Lernziele {L} (neu 0, schon fertig {n}, übersprungen {len(skip)}) | Aufgaben neu 0' in out, out[-1200:]
        assert summe(pg) == nach
        for e in EINHEITEN.values():
            assert flug(pg, e, 0) == flug0[e], e
            f1 = flug(pg, e, 1)
            q = f"from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id where a.einheit_id = {e} and k.ersetzt_test is not null"
            neu = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.aufgabe_id::text, ','), '') {q}").split(',') if x}
            ersetzt = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.ersetzt_test::text, ','), '') {q}").split(',') if x}
            assert neu and ersetzt <= set(flug0[e]) and set(f1) == (set(flug0[e]) - ersetzt) | neu and len(f1) == len(flug0[e]), (e, f1, flug0[e])
        print(f'[{name}/{fall}] ohne VTEST-S Abbruch; Zwischenstand bricht ab; nicht zählende Fremdzeilen überspringen nichts; {len(skip)} übersprungen, {n} Lernziele eingespielt ({5 * n} Aufgaben); '
              'Zweitlauf fertig, nichts geändert; Wellen 1/2 vorher fertig; Stand FT-A im Nachbau; Bestand byteidentisch; Flugtest je Modus')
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
                teil2(*a[:4], icu, fall)
        finally:
            if alt is None: os.environ.pop('RB_PG_ICU', None)
            else: os.environ['RB_PG_ICU'] = alt
    print('OK')


if __name__ == '__main__':
    main()
