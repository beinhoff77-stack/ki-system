"""Test für tools/ganz_subtrahieren.py (Karte Etappe subtrahieren und 16 Übungen in der Themen-Datei; die Test-Aufgabe bleibt die bisherige). Aufruf: python3 -I tools/tests/ganz_subtrahieren_test.py (endet mit OK)

Teil 1: Wortlaute (Längenregeln der Erklärkarten aus inhalte/README.md), Themen-Datei (5 Felder + 16 Aufgaben; die bisherigen 465 Aufgaben unverändert, auch die Test-Aufgabe), unabhängiges Nachrechnen
  aller neuen Aufgaben und Fehlbilder, Generator erzeugt dieselbe Datei (vorher/nachher-Vergleich), Bindungs-Abfrage nur lesend, Abbruch ohne Bindung, Paketgrößen < 19000 Bytes,
  Probe/Einspielen bzw. Rücknahme-Probe/Rücknahme nur im Schalter v_probe verschieden.
Teil 2 (lokaler Postgres, NACHBAU, nicht die echte Datenbank; Bindung ist eine Pseudo-Bindung aus dem Snapshot): Probe, Einspielen, zweites Einspielen, Rücknahme, Abbrüche.
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
sys.path.insert(0, str(WURZEL / 'inhalte/generatoren'))
import ganz_subtrahieren as N  # noqa: E402
import _ganz_subtrahieren_neu as G  # noqa: E402
import erklaerung_sql as E  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

IDS = {'zahlen.ganz': 39}
ALT_AUFGABEN_MD5 = 'b150f58fa870ee7955e2260904397814'   # die 465 bisherigen Aufgaben, auch die Test-Aufgabe der Etappe subtrahieren (Stand 8988e519)


def py(*a):
    p = subprocess.run([sys.executable, '-I', *a], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout + p.stderr


def wz(t):
    return len(re.findall(r'\S+', re.sub(r'[⟦⟧]', '', str(t or ''))))


def saetze(t):
    return [x for x in re.split(r'(?<=[.!?])\s+', re.sub(r'[⟦⟧]', '', str(t or ''))) if x.strip()]


def nachrechnen():
    """Unabhängig von _ganz_subtrahieren_neu.ev: Ausdruck c mit Fraction auswerten (eigene kleine Auswertung über ast), Lösung und jedes Fehlbild vergleichen."""
    import ast
    from fractions import Fraction as Fr

    def auswerten(n):
        if isinstance(n, ast.Expression): return auswerten(n.body)
        if isinstance(n, ast.Constant): return Fr(n.value)
        if isinstance(n, ast.UnaryOp): return -auswerten(n.operand) if isinstance(n.op, ast.USub) else auswerten(n.operand)
        if isinstance(n, ast.BinOp):
            x, y = auswerten(n.left), auswerten(n.right)
            return {ast.Add: lambda: x + y, ast.Sub: lambda: x - y, ast.Mult: lambda: x * y}[type(n.op)]()
        raise ValueError(ast.dump(n))
    ev = lambda c: auswerten(ast.parse(c, mode='eval'))
    d = E.lesen(E.datei('zahlen.ganz'))
    assert d['aufgaben'][465:] == G.NEU and len(G.NEU) == 16 and len(G.ALLE) == 16 and d['aufgaben'][242]['f']['text'] == G.ALT_TEST_TEXT
    neu = G.ALLE
    n_fb = 0
    for a in neu:
        fbs = G.FEHLBILD[a['f']['text']]
        assert fbs, a['f']['text']
        if a['y'] == 'zahl':
            assert ev(a['c']) == a['o']['wert'], a['f']['text']
            assert len({f['antwort'] for f in fbs} | {a['o']['wert']}) == len(fbs) + 1
            for f in fbs: assert ev(f['c']) == f['antwort'] != a['o']['wert'], f
        elif a['y'] == 'luecken':
            assert [ev(c) for c in a['c']] == a['o']['werte']
            for f in fbs: assert ev(f['c']) == f['antwort'] != a['o']['werte'][f['luecke'] - 1], f
        else:
            assert 3 <= len(a['a']) <= 4 and 0 <= a['o']['index'] < len(a['a'])
            for f in fbs: assert f['index'] != a['o']['index'] and f['antwort'] == a['a'][f['index']], f
        n_fb += len(fbs)
        for f in fbs: assert f['beschreibung'].startswith(('Prüfe', 'Kann es sein')) and f['beschreibung'].count('?') <= 2
        assert a['p'] in ('test', 'uebung') and a['l'] in ('subtrahieren', 'umkehraufgabe') and (a['p'] == 'test' or a.get('g')), a['f']['text']
    # Auswahl-Aufgaben: genau eine Option erfüllt die Behauptung (eigene Prüfung je Aufgabe)
    def opt(text, i): return [a for a in neu if a['f']['text'] == text][0]['a'][i]
    f1 = 'Welche Rechnung hat dasselbe Ergebnis wie (−25) − (−6)?'
    vals = [ev(x.replace('−', '-')) for x in ['-25 + 6', '-25 - 6', '25 + 6', '-6 - (-25)']]
    assert vals == [-19, -31, 31, 19] and len(set(vals)) == 4 and vals.count(ev('-25 - (-6)')) == 1 and vals.index(ev('-25 - (-6)')) == [a for a in neu if a['f']['text'] == f1][0]['o']['index']
    f2 = 'Welche Rechnung löst die Gleichung x − (−12) = 5?'
    lös = [5 + 12, 5 - 12, 12 - 5, -5 - 12]
    assert [x for x in lös if x - (-12) == 5] == [-7] and lös.index(-7) == [a for a in neu if a['f']['text'] == f2][0]['o']['index']
    # Gleichungen: eindeutig lösbar (lineare Gleichung x + b = c hat genau eine Lösung); Probe der Lösung
    assert -5 + 9 == 4 and -11 + 18 == 7 and -35 + 16 == -7 - 12 and -29 + 21 == -8 and -43 + 9 + 14 == -20 and 3 + 7 == 10 and -11 + 8 == -3
    assert (-32) + 19 == -13 and 5 - 12 == -7 and -3 + 8 == 5
    # neue S3-Aufgaben der Etappe subtrahieren
    assert (-18) - (-41) == 23 and (-24) - (-38) == 14 and 23 - 14 == 9 and (-18 - 41) - (-24 - 38) == 3 and 14 - 23 == -9 and 23 + 14 == 37
    f4 = 'Jemand rechnet (−34) − (−51) = 34 + 51 = 85. Was ist falsch?'
    assert (-34) - (-51) == 17 and 34 + 51 == 85 and -34 - 51 == -85 and [a for a in neu if a['f']['text'] == f4][0]['o']['index'] == 1 and [a for a in neu if a['f']['text'] == f4][0]['a'][1] == 'Die erste Zahl bleibt −34, richtig ist (−34) + 51 = 17.'
    assert (-12) + 30 - 25 == -7 and -12 - 30 - 25 == -67 and any('danach noch − 25 rechnen' in f['beschreibung'] for f in G.FEHLBILD['Berechne (−12) − (−30) − 25.'])
    w = [a for a in neu if a['f']['text'] == 'Berechne (−9) − (−14).'][0]['w']
    assert 'Der größere Betrag 14 gehört zur positiven Zahl +14, also ist das Ergebnis +5.' in w and 'ist positiv' not in w
    return n_fb


def teil1(tmp):
    k = G.KARTE
    # Längenregeln der Erklärkarten (inhalte/README.md, Vorgabe seit 16.11.)
    assert wz(k['einstieg']) <= 35 and 2 <= len(saetze(k['einstieg'])) <= 3 and wz(k['regel']) <= 25 and wz(saetze(k['regel'])[0]) <= 12 and wz(k['fehler']) <= 30
    assert 2 <= len(k['schritte']) <= 5 and all(wz(s['text']) <= 15 for s in k['schritte'])
    for f in ('einstieg', 'regel', 'fehler'):
        assert k[f].count('⟦') <= 2 and all(wz(x) <= 15 for x in saetze(k[f])), f
    assert all(s['text'].count('⟦') <= 2 and all(wz(x) <= 15 for x in saetze(s['text'])) for s in k['schritte'])
    assert all(s.get('bild') for s in k['schritte'])
    # Inhalt: Musterreihe stimmt, alle Rechnungen der Karte nachgerechnet
    assert [5 - x for x in (2, 1, 0, -1, -2)] == [3, 4, 5, 6, 7] and 3 - 8 == -5 and 5 - (-2) == 5 + 2 == 7 and 5 - (-3) == 8 and -4 - (-6) == -4 + 6 == 2 and -18 - (-21) == 3 != -39
    assert '−18 − (−21)' in k['fehler'] and k['fehler'].endswith('−18 + 21 = 3.') and '−39' not in k['fehler'] and 'Gebühr' in k['fehler'] and 'erlassen' in k['schritte'][3]['text']
    tb = k['schritte'][1]['bild']
    assert tb['typ'] == 'tabelle' and [5 - x for x in (2, 1, 0, -1, -2)] == [int(v) for v in tb['zeilen'][0][1:]] and len(tb['kopf']) == len(tb['zeilen'][0])
    for s in k['schritte']:   # Bildpunkte und Bögen stimmen mit der Rechnung überein (Start + Bogen = Ziel)
        b = s['bild']
        if b.get('typ') == 'tabelle': continue
        bo = b['boegen'][0]
        assert b['punkte'][0]['wert'] == bo['von'] and b['punkte'][1]['wert'] == bo['bis']
        assert bo['bis'] - bo['von'] == int(bo['name'].replace('−', '-').replace('+', ''))
    assert 'Minus mal Minus' not in json.dumps(k, ensure_ascii=False) and ' · ' not in json.dumps(k, ensure_ascii=False)
    n_fb = nachrechnen()
    rc, out = py('tools/ganz_subtrahieren.py', '--themen', '--pruefen')
    assert rc == 0 and out.startswith('5 Karten-Felder und 16 Aufgaben'), out
    rc, out = py('tools/ganz_subtrahieren.py', '--fehlbilder', '--pruefen')
    assert rc == 0, out
    # Themen-Datei: übrige Karten und die bisherigen 465 Aufgaben unverändert (Fingerabdruck vom Stand vor dieser Arbeit)
    d = E.lesen(E.datei('zahlen.ganz'))
    assert hashlib.md5(json.dumps(d['aufgaben'][:465], ensure_ascii=False, sort_keys=True).encode()).hexdigest() == ALT_AUFGABEN_MD5
    e = E.etappe(d, 'subtrahieren')
    assert e['woerter'] == [['subtrahieren', 'minus rechnen, abziehen'], ['5 − (−3)', 'gelesen „fünf minus minus drei“: Die −3 wird abgezogen'],
                            ['erlassen', 'Du musst einen Betrag nicht mehr bezahlen.']] and e['woerter'] == k['woerter'] and e['titel'] == 'Ganze Zahlen subtrahieren'
    assert N.alt_snapshot()['GS/woerter'][:2] == e['woerter'][:2] and N.alt_snapshot()['GS/woerter'][2] == ['erlassen', 'Schulden streichen: Du musst sie nicht mehr zurückzahlen']
    # jedes Wort der Wörterliste kommt in Einstieg oder Schritten vor (ohne Lückenklammern)
    text = re.sub(r'[⟦⟧]', '', k['einstieg'] + ' ' + ' '.join(s_['text'] for s_ in k['schritte']))
    assert all(w[0] in text for w in e['woerter']), [w[0] for w in e['woerter'] if w[0] not in text]
    assert all(len(w) == 2 and wz(w[1]) <= 15 for w in e['woerter'])
    # ketten bleibt unverändert und setzt „erlassen“ weiter voraus
    assert E.etappe(d, 'ketten')['woerter'] == [['Rechenkette', 'mehrere Plus- und Minusrechnungen hintereinander'], ['Klammer auflösen', '„+ (−9)“ als „− 9“ schreiben und „− (−5)“ als „+ 5“']]
    assert e['fehler_bild']['boegen'][0]['bis'] == 2 and e['bild']['abschnitte'] == 20
    assert 'Schulden erlassen' in json.dumps(E.etappe(d, 'ketten')['einstieg'], ensure_ascii=False) and 'Schuld' not in json.dumps([e[f] for f in ('einstieg', 'regel', 'schritte', 'fehler')], ensure_ascii=False)   # ketten setzt „erlassen“ voraus: Wort bleibt in woerter (oben geprüft); die Karte selbst nutzt kein Schulden-Bild mehr (Nutzerentscheidung 15.12.: Zahlenreihe + Abo)
    # Generator: vorher/nachher in einer Kopie (bestehende Aufgaben unverändert, nur Karte und 16 Übungen und den Test-Tausch, Rest der Datei gleich)
    kopie = tmp / 'gen'
    shutil.copytree(WURZEL / 'inhalte/generatoren', kopie / 'inhalte/generatoren', ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copytree(WURZEL / 'inhalte/themen', kopie / 'inhalte/themen')
    for n in ('tools', 'daten'):
        if (WURZEL / n).is_dir(): shutil.copytree(WURZEL / n, kopie / n, ignore=shutil.ignore_patterns('__pycache__', 'aus', 'node_modules'))
    ziel = kopie / 'inhalte/themen/zahlen.ganz.json'
    neu_gen = {}
    for nm, quelle in (('vorher', subprocess.run(['git', 'show', 'f4889aa7~1:inhalte/generatoren/zahlen_ganz.py'], capture_output=True, text=True, cwd=str(WURZEL)).stdout),
                       ('nachher', (WURZEL / 'inhalte/generatoren/zahlen_ganz.py').read_text(encoding='utf-8'))):
        (kopie / 'inhalte/generatoren/zahlen_ganz.py').write_text(quelle, encoding='utf-8')
        p = subprocess.run([sys.executable, 'zahlen_ganz.py'], capture_output=True, text=True, cwd=str(kopie / 'inhalte/generatoren'))
        assert p.returncode == 0, p.stderr[-1500:]
        neu_gen[nm] = json.loads(ziel.read_text(encoding='utf-8'))
    v, n = neu_gen['vorher'], neu_gen['nachher']
    assert len(v['aufgaben']) == 465 and n['aufgaben'][:465] == v['aufgaben'] and v['aufgaben'][242]['f']['text'] == G.ALT_TEST_TEXT and n['aufgaben'][465:] == G.NEU, 'Generator: bestehende Aufgaben (auch die Test-Aufgabe) verändert oder neue abweichend'
    for x, y in zip(v['inhalt']['etappen'], n['inhalt']['etappen']):
        assert (x == y) == (x['lernziel'] != 'subtrahieren'), x['lernziel']
    assert {kk for kk in E.etappe(n, 'subtrahieren') if E.etappe(n, 'subtrahieren')[kk] != E.etappe(v, 'subtrahieren')[kk]} == set(G.KARTE_FELDER)
    assert n['aufgaben'] == d['aufgaben']                      # Generator und Themen-Datei: gleiche Aufgaben
    # zweiter Lauf des Generators hängt nichts doppelt an
    p = subprocess.run([sys.executable, 'zahlen_ganz.py'], capture_output=True, text=True, cwd=str(kopie / 'inhalte/generatoren'))
    assert len(json.loads(ziel.read_text(encoding='utf-8'))['aufgaben']) == 481
    # Abfrage enthält alle 5 Felder, nur lesend, genau ein Statement
    sql = (WURZEL / 'tools/tests/aus/ganz_subtrahieren_bindung_abfragen.sql').read_text(encoding='utf-8')
    assert sum(1 for it in N.ITEMS if f"('GS', 'zahlen.ganz', 'subtrahieren', '{it['feld']}')" in sql) == 5 == len(N.ITEMS)
    code = re.sub(r'--[^\n]*', '', sql)
    assert not re.search(r'\b(insert|update|delete|drop|alter|create|truncate|grant|set|do|call|perform)\b', code, re.I) and code.count(';') == 1, 'Abfrage nicht rein lesend'
    # ohne Bindung: Abbruch mit Meldung
    rc, out = py('tools/ganz_subtrahieren.py', '--pakete', '--bindung', str(tmp / 'gibtsnicht.json'))
    assert rc != 0 and 'ABBRUCH' in out and 'ganz_subtrahieren_bindung_abfragen.sql' in out, out
    print(f'Teil 1: Karte (Längenregeln, Rechnungen, Bilder), 16 Übungen (alle in der Themen-Datei, Test-Aufgabe unverändert) und {n_fb} Fehlbilder unabhängig nachgerechnet, 465 bisherige Aufgaben unverändert, Generator vorher/nachher, Abfrage nur lesend, Abbruch ohne Bindung')


def pakete_bauen(tmp):
    b = tmp / 'bindung.json'
    N.bindung_nachbau(b, IDS)
    bs = N.bindungen(b)
    pk = dict(N.pakete(bs))
    for n, t in pk.items():
        by = t.encode('utf-8')
        assert len(by) < 19000 and b'\r' not in by and not re.search(r'^\s*(begin|commit)\s*;', t, re.M | re.I) and 'exception when' not in t.lower(), n
    a = lambda n: pk[f'ganz_subtrahieren_{n}.sql']
    assert a('probe').replace('v_probe boolean := true', 'v_probe boolean := false') == a('einspielen')
    assert a('ruecknahme_probe').replace('v_probe boolean := true', 'v_probe boolean := false') == a('ruecknahme')
    # Bindungsfehler
    d = json.loads(b.read_text(encoding='utf-8'))
    d['felder'][0]['treffer'][0]['md5'] = '0' * 32
    (tmp / 'x.json').write_text(json.dumps(d), encoding='utf-8')
    rc, out = py('tools/ganz_subtrahieren.py', '--pakete', '--bindung', str(tmp / 'x.json'))
    assert rc != 0 and 'md5' in out
    d['felder'][0]['treffer'] = []
    (tmp / 'x.json').write_text(json.dumps(d), encoding='utf-8')
    rc, out = py('tools/ganz_subtrahieren.py', '--pakete', '--bindung', str(tmp / 'x.json'))
    assert rc != 0 and '0 Treffer' in out
    print('Pakete (Pseudo-Bindung): ' + ', '.join(f"{n[18:-4]} {len(t.encode('utf-8'))} B" for n, t in pk.items()))
    return {n[18:-4]: t for n, t in pk.items()}, bs


def run(pg, paket, vor='', erwartet=None):
    """Wie der Projektleiter: begin; set local ...; do-Block mit execute des Pakettextes; commit; (eigene Transaktion, kein -1)."""
    assert '$rbpaketinhalt$' not in paket
    f = Path(pg.dir) / 'y.sql'
    f.write_text(f"begin; set local statement_timeout = '120s'; {vor}\ndo $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;\ncommit;", encoding='utf-8')
    f.chmod(0o644)
    p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-f', str(f)], capture_output=True, text=True)
    if erwartet is None:
        assert p.returncode == 0, p.stderr[-2500:]
    else:
        assert p.returncode != 0 and erwartet in p.stderr, (erwartet, p.stderr[-1500:])
    return p.stdout + p.stderr


def q1(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def alles(pg):
    """Fingerabdruck aller Tabellen von schule (jede Zeile als Text, sortiert)."""
    tabs = q1(pg, "select relname from pg_class where relnamespace = 'schule'::regnamespace and relkind = 'r' order by 1;").split()
    return {t: q1(pg, f'select md5(coalesce(string_agg(x::text, \'|\' order by x::text), \'\')) from schule.{t} x;') for t in tabs}


def feld_lesen(pg, th, lz, feld):
    return q1(pg, f"select (et->'{feld}')::text from schule.einheit, jsonb_array_elements(inhalt->'etappen') et where id = {IDS[th]} and et->>'lernziel' = '{lz}';")


def einheiten(pg):
    return json.loads(q1(pg, "select coalesce(jsonb_agg(to_jsonb(e) order by id), '[]') from schule.einheit e;"))


def aufbauen(pg):
    pg.sql("""create schema if not exists schule;
create table schule.thema (id bigint primary key, schluessel text not null unique);
create table schule.einheit (id bigint primary key, thema_id bigint references schule.thema(id), status text not null default 'freigegeben', version int not null default 3, inhalt jsonb);
create table schule.aufgabe (id bigserial primary key, einheit_id bigint, frage jsonb);
create table schule.aufgabe_fehlbild (aufgabe_id bigint, nr int, text text);
create table schule.aufgabe_regel (aufgabe_id bigint, regel text);
create table schule.etappe_text (thema_id bigint, lernziel text, kann text);
create function schule.einheit_schutz() returns trigger language plpgsql as $$ begin
  if old.status = 'freigegeben' and new.status = 'freigegeben' and new.inhalt is distinct from old.inhalt then raise exception 'freigegebene Einheit: inhalt unveränderlich'; end if;
  return new; end $$;
create trigger einheit_schutz before update on schule.einheit for each row execute function schule.einheit_schutz();""")
    snap = N.alt_snapshot()
    for th, eid in IDS.items():
        d = E.lesen(E.datei(th))
        inh = json.loads(json.dumps(d['inhalt']))
        for it in N.ITEMS:
            if it['thema'] == th: E.etappe(dict(inhalt=inh), it['lz'])[it['feld']] = snap[it['fk']]
        pg.sql(f"insert into schule.thema values ({eid}, '{th}'); insert into schule.einheit (id, thema_id, status, inhalt) values ({eid}, {eid}, 'freigegeben', $j${json.dumps(inh, ensure_ascii=False)}$j$::jsonb);")
    pg.sql("""insert into schule.thema values (500, 'fremd'); insert into schule.einheit (id, thema_id, status, inhalt) values (500, 500, 'geprueft', '{"etappen": [{"lernziel": "x", "regel": "r"}]}');
insert into schule.aufgabe (einheit_id, frage) select 500, '{"text": "a"}' from generate_series(1, 50); insert into schule.aufgabe_fehlbild values (1, 1, 'f'); insert into schule.aufgabe_regel values (1, 'r');
insert into schule.etappe_text values (101, 'x', 'kann');""")


def erwartet_neu(vor, bs, rueck=False):
    """Soll-Zustand der Einheiten: vor mit den Karten-Feldern (neu bzw. alt) ersetzt."""
    out = json.loads(json.dumps(vor))
    for b in bs:
        for e in out:
            if e['id'] == b['e_id']:
                et = [x for x in e['inhalt']['etappen'] if x['lernziel'] == b['lz']][0]
                et[b['feld']] = json.loads(N.jtext(b['alt'] if rueck else b['neu']))
    return out


def teil2(pk, bs):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    pg = T.PG(b)
    try:
        aufbauen(pg)
        v0, f0 = einheiten(pg), alles(pg)
        n = len(bs)
        out = run(pg, pk['probe'], erwartet='PROBELAUF bestanden')
        assert f'"geaendert": {n}' in out and '"fehler": 0' in out and '"einheiten_geaendert": 1' in out and '"einheit": 1' in out, out[:900]
        assert einheiten(pg) == v0 and alles(pg) == f0
        print(f'Probe: bestanden ({n} Felder, 1 Einheit), danach alle {len(f0)} Tabellen unverändert')
        # Einspielen
        out = run(pg, pk['einspielen'])
        assert 'Einspielen fertig' in out and f'"geaendert": {n}' in out and '"schreibzeilen_je_tabelle": {"einheit": 1}' in out, out[-900:]
        v1, f1 = einheiten(pg), alles(pg)
        assert v1 == erwartet_neu(v0, bs), 'Einheiten weichen vom Soll ab'
        assert {t: h for t, h in f1.items() if t != 'einheit'} == {t: h for t, h in f0.items() if t != 'einheit'}
        assert all(e['status'] == o['status'] and e['version'] == o['version'] for e, o in zip(v1, v0))
        changed = [(e['id'], x['lernziel'], k) for e, o in zip(v1, v0) for x, y in zip(e['inhalt']['etappen'], o['inhalt']['etappen']) for k in x if x[k] != y.get(k)]
        assert len(changed) == n, changed
        for b_ in bs:  # jedes Feld einzeln: neuer Wert
            assert json.loads(feld_lesen(pg, b_['thema'], b_['lz'], b_['feld'])) == json.loads(N.jtext(b_['neu'])), b_['fk']
        print(f'Einspielen: genau {n} Felder geändert (je Feld gegen Soll geprüft), alle anderen Tabellen und Einheitsspalten gleich, Status/Version gleich')
        # Zweites Einspielen und zweite Probe: nichts
        out = run(pg, pk['einspielen'])
        assert '"geaendert": 0' in out and f'"schon_im_zielzustand": {n}' in out and '"schreibzeilen_je_tabelle": {}' in out
        out = run(pg, pk['probe'], erwartet='PROBELAUF bestanden')
        assert einheiten(pg) == v1 and alles(pg) == f1
        print('Zweites Einspielen: 0 geändert, alle schon im Zielzustand, keine Schreibzeile; zweite Probe nichts')
        # Rücknahme-Probe, Rücknahme
        run(pg, pk['ruecknahme_probe'], erwartet='PROBELAUF bestanden')
        assert einheiten(pg) == v1 and alles(pg) == f1
        run(pg, pk['ruecknahme'])
        assert einheiten(pg) == v0 and alles(pg) == f0
        out = run(pg, pk['ruecknahme'])
        assert '"geaendert": 0' in out and alles(pg) == f0
        for b_ in bs:  # Rollback-Kontrolle JEDES betroffenen Felds einzeln: alter Wert
            assert json.loads(feld_lesen(pg, b_['thema'], b_['lz'], b_['feld'])) == json.loads(N.jtext(b_['alt'])), b_['fk']
        print(f'Rücknahme ({n} Felder einzeln gegen alt geprüft): Vorzustand md5-gleich in allen {len(f0)} Tabellen; zweite Rücknahme ändert nichts; Rücknahme-Probe rollt zurück')
        # Rücknahme im Vorzustand zählt als schon zurückgenommen, Einspielen wieder identisch
        run(pg, pk['einspielen'])
        assert einheiten(pg) == v1 and alles(pg) == f1
        run(pg, pk['ruecknahme'])
        # ---- Abbrüche
        fall = 0
        def abbruch(vorbereiten, zurueck, paket, text, vor=''):
            nonlocal fall
            fall += 1
            pg.sql(vorbereiten)
            s0, g0 = einheiten(pg), alles(pg)
            run(pg, paket, vor=vor, erwartet=text)
            assert einheiten(pg) == s0 and alles(pg) == g0, f'Abbruchfall {fall}: etwas geändert'
            pg.sql(zurueck)
        e_ = lambda th: IDS[th]
        def setze(th, lz, feld, wert):
            return (f"update schule.einheit set status = 'geprueft' where id = {e_(th)}; update schule.einheit set inhalt = jsonb_set(inhalt, "
                    f"(select array['etappen', (o - 1)::text, '{feld}'] from jsonb_array_elements(inhalt->'etappen') with ordinality x(et, o) where et->>'lernziel' = '{lz}'), $w${wert}$w$::jsonb) "
                    f"where id = {e_(th)}; update schule.einheit set status = 'freigegeben' where id = {e_(th)};")
        def hole(th, lz, feld):
            return q1(pg, f"select (et->'{feld}')::text from schule.einheit, jsonb_array_elements(inhalt->'etappen') et where id = {e_(th)} and et->>'lernziel' = '{lz}';")
        for it in N.ITEMS:
            o = hole(it['thema'], it['lz'], it['feld'])
            anders = json.dumps(json.loads(o) + ' x') if o.startswith('"') else json.dumps(json.loads(o)[:-1] if len(json.loads(o)) > 1 else [])
            abbruch(setze(it['thema'], it['lz'], it['feld'], anders), setze(it['thema'], it['lz'], it['feld'], o), pk['einspielen'], 'weicht vom erwarteten Zustand ab')
        # Feld JSON-null
        abbruch(setze('zahlen.ganz', 'subtrahieren', 'regel', 'null'), setze('zahlen.ganz', 'subtrahieren', 'regel', hole('zahlen.ganz', 'subtrahieren', 'regel')), pk['einspielen'], 'weicht vom erwarteten Zustand ab')
        # Version abweichend
        abbruch("update schule.einheit set version = 4 where id = 39;", "update schule.einheit set version = 3 where id = 39;", pk['einspielen'], 'Version der Einheit')
        # andere Einheit mit gleicher Etappe (zwei Treffer)
        abbruch(f"insert into schule.thema values (600, 'zahlen.ganz_teil2'); insert into schule.einheit select 600, 600, 'geprueft', 1, inhalt from schule.einheit where id = {e_('zahlen.ganz')};",
                "delete from schule.einheit where id = 600; delete from schule.thema where id = 600;", pk['einspielen'], 'erwartet genau 1')
        # Etappe fehlt (0 Treffer)
        abbruch(f"update schule.thema set schluessel = 'weg' where id = {e_('zahlen.ganz')};", f"update schule.thema set schluessel = 'zahlen.ganz' where id = {e_('zahlen.ganz')};", pk['einspielen'], '0 Treffer')
        # Transaktions-ID schon vergeben (Schreibvorgang vor dem Paket)
        for nm in ('probe', 'einspielen', 'ruecknahme_probe', 'ruecknahme'):
            abbruch('select 1;', 'select 1;', pk[nm], 'schon eine Transaktions-ID', vor="insert into schule.etappe_text values (1, 'y', 'z');")
        assert q1(pg, "select count(*) from schule.etappe_text;") == '1'
        # Rücknahme im falschen Zustand (Vorzustand ist gesetzt) und gemischter Zustand
        run(pg, pk['einspielen'])
        o = hole('zahlen.ganz', 'subtrahieren', 'schritte')
        abbruch(setze('zahlen.ganz', 'subtrahieren', 'schritte', '[]'), setze('zahlen.ganz', 'subtrahieren', 'schritte', o), pk['ruecknahme'], 'weicht vom erwarteten Zustand ab')
        run(pg, pk['ruecknahme'])
        # gemischt: ein Feld schon im Zielzustand, die anderen im Ausgangszustand
        a1 = hole('zahlen.ganz', 'subtrahieren', 'einstieg')
        abbruch(setze('zahlen.ganz', 'subtrahieren', 'einstieg', json.dumps(G.KARTE['einstieg'])), setze('zahlen.ganz', 'subtrahieren', 'einstieg', a1), pk['einspielen'], 'gemischter Zustand')
        # Nebenwirkung: AFTER-Trigger löscht eine Aufgabenzeile
        pg.sql("create function schule.boese() returns trigger language plpgsql as $$ begin delete from schule.aufgabe where id = (select min(id) from schule.aufgabe); return null; end $$; "
               "create trigger boese after update on schule.einheit for each statement execute function schule.boese();")
        abbruch('select 1;', 'select 1;', pk['einspielen'], 'Fingerabdruck verändert: aufgabe')
        pg.sql("drop trigger boese on schule.einheit; drop function schule.boese();")
        pg.sql("create function schule.boese2() returns trigger language plpgsql as $$ begin insert into schule.etappe_text values (9, 'n', 'n'); return null; end $$; "
               "create trigger boese2 after update on schule.einheit for each statement execute function schule.boese2();")
        abbruch('select 1;', 'select 1;', pk['einspielen'], 'Schreibprüfung')
        pg.sql("drop trigger boese2 on schule.einheit; drop function schule.boese2();")
        # nach allen Abbrüchen: Einspielen und Rücknahme laufen unverändert
        run(pg, pk['einspielen'])
        assert einheiten(pg) == v1 and alles(pg) == f1
        run(pg, pk['ruecknahme'])
        assert einheiten(pg) == v0 and alles(pg) == f0
        print(f'Abbrüche: {fall} Fälle (abweichender Text je Feld {len(N.ITEMS)}x, null, Version, zwei Treffer, 0 Treffer, Transaktions-ID in allen 4 Paketen, Rücknahme falscher Zustand, gemischt, Nebenwirkung 2x): jeweils nichts geändert')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        teil1(tmp)
        pk, bs = pakete_bauen(tmp)
        teil2(pk, bs)
    print('OK')


if __name__ == '__main__':
    main()
