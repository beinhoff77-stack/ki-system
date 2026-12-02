#!/usr/bin/env python3
"""Bestands-Berichtigung 8 (Begründen-Aufgaben ohne Verrat): baut vorschlag.json und prüft alles (nur LESEND; keine Quelldatei wird geändert).

Aufruf:  python3 -I inhalte/mathe-profi/bestand-berichtigung-8/bauen.py [--pruefen | --blind ORDNER SOLL.json]
Muster: bestand-berichtigung-6/bauen.py. Alle 124 Paare sind Art „berichtigt“: neue Aufgabe in derselben Etappe (Einheit, Lernkarte, Teilfähigkeit,
Vorrat uebung, Stufe 3, Denk-Art begruenden, Antwortform auswahl) mit derselben Idee, die alte wird gesperrt. Inhalt: inhalt.py.
Geprüft wird:
  * Rahmen gleich dem Vorgänger (l, t, p, s, g, y); vier verschiedene Optionen; genau ein Index; je falsche Option ein Fehlbild (tools/regelbezug_sql.fehlbilder
    übernimmt alle drei); Fehlbild-Beschreibung 20–600 Zeichen.
  * NEUE PRÜFREGEL als FEHLER (tools/inhalt_pruefen.verrat_meldungen, streng): Länge richtig ≤ 1,3 × Schnitt falsch, keine falsche < 35 % der richtigen,
    kein Etikett mit nur einer abweichenden Option, keine zwei fast gleichen falschen Optionen.
  * Gegenrechnung: jedes Paar (Ausdruck, Soll) in inhalt.py exakt (tools/inhalt_pruefen.rechne); jede Zahl mit Rechenzeichen in Optionen, Lösungsweg und
    Fehlbildern, die als „a op b = c“ dasteht, wird zusätzlich nachgerechnet (gegenrechnung.py).
  * pruefe_antwort (Antwortform), pruefen-aufgabentexte (R1, R2, H), Tipp und Lösungsweg vorhanden, neuer Fragetext nirgends im Bestand und in der Runde einmalig,
    alter Text eindeutig über den Suchschlüssel, keine Vornamen.
  * Stelle der richtigen Option über die Runde gleich verteilt (je Stelle 30 oder 31); richtige Option höchstens in 35 % der Aufgaben die einzige längste;
    keine Aufgabe, in der alle falschen Optionen mit demselben Wort beginnen und die richtige anders.
Einheit je Lernkarte wie BB6 (rollend-einheiten.json, Teil-Einheiten; frühere kennnummern.json). Teil a = Einheit bekannt (Paket sofort baubar),
Teil b = Einheit erst aus den Lese-Abfragen (kennnummern.json, Feld einheiten).
"""
import copy
import glob
import importlib.util
import json
import random
import re
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent.parent
HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(WURZEL / 'tools'))
import inhalt_pruefen as IP  # noqa: E402
import regelbezug_sql as R  # noqa: E402

STAND = '2026-12-02'
N = 124                                 # 123 mit ≥ 4 Verrat-Punkten + T:bruch.rechnen#293; T:abbildungen.kongruenz#417 seit KL7-L live (BB8-124)
ROLLE = {'uebung': 'uebung', 'test': 'test', 'sicherung': 'sicherung', 'korrektur': 'korrektur', 'bonus': 'bonus'}
# Vornamen, die in Aufgaben nicht stehen dürfen (Entscheidung BB7 Punkt 5: keine Vornamen); nur eine Probe gegen Rückfälle
VORNAMEN = re.compile(r'\b(Lea|Mia|Ben|Tom|Lina|Tim|Anna|Max|Paul|Emma|Lena|Finn|Noah|Mila|Jonas|Sophie|Lukas|Marie)\b')


def lesen(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def modul(name, pfad):
    spec = importlib.util.spec_from_file_location(name, pfad)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def plan_lesen(ohne_bb8=False):
    """rollend-einheiten.json, ergänzt um Einheiten aus den kennnummern.json von BB1–BB8 (Feld einheiten: {thema: id oder {id, max_r}})."""
    plan = lesen(WURZEL / 'inhalte/plan/rollend-einheiten.json')['einheiten']
    for p in sorted(glob.glob(str(WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-*/kennnummern.json'))):
        if ohne_bb8 and Path(p).parent == HIER: continue                  # Teil a/b richtet sich nach dem Repo-Stand VOR den Lese-Abfragen von BB8
        for th, e in (lesen(p).get('einheiten') or {}).items():
            e = e if isinstance(e, dict) else {'id': e}
            if e.get('id') is None: continue
            alt = plan.get(th, {})
            plan[th] = {**alt, 'id': e['id'], 'max_r': alt.get('max_r', e.get('max_r', 0))}
    return plan


# KL7-L (tools/kl7l_sql.py, live seit 02.12.): neue Etappen in Teil-Einheiten, die rollend-einheiten.json noch nicht kennt
KL7L_LZ = {'abbildungen.kongruenz_teil2': ['verketten', 'mittelpunkt'], 'geometrie.konstruktion': ['seite_winkel']}


def einheit_thema(plan, thema, l):
    """wie bestand-berichtigung-6/bauen.py: Planeintrag, dessen lz die Lernkarte enthält; Themen ohne lz: das Thema."""
    teile = lesen(WURZEL / 'inhalte/plan/regelbezug-lernkarten.json')['teile']
    kand = [thema] + sorted(k for k, v in teile.items() if v == thema)
    mit_lz = [k for k in kand if plan.get(k, {}).get('lz') is not None]
    if not mit_lz: return thema
    treffer = [k for k in mit_lz if l in plan[k]['lz'] + KL7L_LZ.get(k, [])]
    assert len(treffer) == 1, (thema, l, treffer)
    return treffer[0]


def regel_der_karte(thema, l):
    """Hauptregel der Lernkarte aus inhalte/plan/regelbezug-lernkarten.json (RB-S); keine Regel wird geraten."""
    t = lesen(WURZEL / 'inhalte/plan/regelbezug-lernkarten.json')['themen'].get(thema) or {}
    r = ((t.get('lernkarten') or {}).get(l) or {}).get('regel')
    return r if r and R.KENNUNG.match(r) else None


def stellen():
    """Stelle der richtigen Option je Paar (0–3): je Stelle genau N/4, Reihenfolge fest gemischt (Saat 8)."""
    s = [n % 4 for n in range(123)]        # die ersten 123 wie in der ersten Fassung (Blindlösung), BB8-124 auf die seltenste Stelle 3
    random.Random(8).shuffle(s)
    return s + [3]


def bauen():
    M = modul('bb8_inhalt', HIER / 'inhalt.py')
    assert len({x['q'] for x in M.A}) == len(M.A), 'Vorgänger doppelt'
    assert len(M.A) == N, len(M.A)
    P = [(n, x) for n, x in enumerate(M.A) if not x.get('aus')]           # Kennung BB8-nnn = Stelle in inhalt.py (ausgesetzte behalten ihre Nummer)
    kj = lesen(HIER / 'kennnummern.json')
    kn = kj.get('kennnummern') or {}
    plan = plan_lesen()
    plan_repo = plan_lesen(ohne_bb8=True)
    pos = stellen()
    out = []
    aus = []
    for n, x in P:
        k = f'BB8-{n + 1:03d}'
        thema, idx = x['q'][2:].split('#'); idx = int(idx)
        datei = f'inhalte/themen/{thema}.json'
        alt = lesen(WURZEL / datei)['aufgaben'][idx]
        opts = [o for o, _ in x['x']]
        opts.insert(pos[n], x['r'])
        neu = {'l': alt['l'], 't': alt['t'], 'p': alt['p'], 's': alt['s'], 'g': alt['g'], 'y': alt['y'],
               'f': {'text': x['f'], **({'grafik': copy.deepcopy(x['g'])} if x.get('g') else {})},
               'a': opts, 'o': {'index': pos[n]}, 'w': x['w'], 'h': x['h']}
        fbs = [{'antwort': o, 'fehlbild': None, 'regel_des_fehlbilds': None, 'beschreibung': b, 'index': opts.index(o)} for o, b in x['x']]
        et = einheit_thema(plan, thema, alt['l'])
        e_id = plan.get(et, {}).get('id')
        live = {'id': kn.get(k), 'einheit_id': e_id, 'stufe': alt['s'], 'pool': alt['p'], 'antworttyp': alt['y']}
        if alt.get('t') is not None: live['teilfaehigkeit'] = alt['t']
        ers = {'kennung': None, 'schluessel': x['q'], 'datei': datei, 'index_in_datei': idx, 'thema': thema, 'einheit_thema': et, 'einheit_id': e_id,
               'lernkarte': alt['l'], 'pool': alt['p'], 'stufe': alt['s'], 'alter_fragetext': alt['f']['text'], 'alte_frage_json': alt['f'],
               'alte_antworten': alt.get('a'), 'alte_loesung': alt['o'], 'soll_alt': {'tipp': alt.get('h'), 'loesungsweg': alt.get('w')}, 'live': live}
        out.append({'kennung': k, 'teil': 'a' if plan_repo.get(et, {}).get('id') is not None else 'b', 'gruppe': 'berichtigt', 'art': 'berichtigt',
                    'quelle': 'Auswertung Begründen-Aufgaben 2.12. (≥ 4 Verrat-Punkte)' if x['q'] != 'T:bruch.rechnen#293' else 'Auswertung 2.12., Lesung: zwei vertretbare Antworten',
                    'ersetzt': ers, 'thema': thema, 'einheit_thema': et, 'lernkarte': alt['l'], 'stufe': alt['s'], 'antwortform': alt['y'],
                    'pool_alt': alt['p'], 'pool_neu': neu['p'], 'typ': None, 'form': None, 'regel': regel_der_karte(thema, alt['l']), 'zaehlt': 'ja',
                    'fehlbilder': fbs, 'nachrechnung': [list(t) for t in x.get('c', [])], 'aufgabe': neu})
    return {'stand': STAND, 'paket': 'bestand-berichtigung-8',
            'hinweis': 'VORSCHLÄGE, nichts eingespielt, keine Quelldatei geändert. Format wie bestand-berichtigung-6/vorschlag.json. Jede neue Aufgabe ersetzt die '
                       'alte in derselben Etappe (gleiche Einheit, Lernkarte, Teilfähigkeit, Vorrat, Stufe, Denk-Art, Antwortform); die alte wird gesperrt. '
                       'teil a: Einheit bekannt; teil b: Einheit kommt aus den Lese-Abfragen (kennnummern.json, Feld einheiten). ersetzt.live.id = Kennnummer '
                       '(null, bis der Projektleiter sie mit kennnummern_lesen/ an der echten Datenbank gelesen und eingetragen hat). BB8-* sind Platzhalter; '
                       'die endgültigen Kennungen vergibt tools/bestand_berichtigung8_sql.py (abbildung.json).',
            'anzahl': len(out), 'aufgaben': out, 'nur_sperren': [], 'entfallen': [],
            'ausgesetzt': ausgesetzt(M.A, plan, plan_repo)}


def ausgesetzt(A, plan, plan_repo):
    """Ausgesetzte Paare (Feld aus): nicht im Paket; Kennung, Einheit und Teil, damit der Paket-Erzeuger Kennung und Platz reserviert."""
    out = []
    for n, x in enumerate(A):
        if not x.get('aus'): continue
        thema, idx = x['q'][2:].split('#')
        alt = lesen(WURZEL / f'inhalte/themen/{thema}.json')['aufgaben'][int(idx)]
        et = einheit_thema(plan, thema, alt['l'])
        e_id = plan.get(et, {}).get('id')
        out.append({'kennung': f'BB8-{n + 1:03d}', 'schluessel': x['q'], 'thema': thema, 'einheit_thema': et, 'einheit_id': e_id,
                    'teil': 'a' if plan_repo.get(et, {}).get('id') is not None else 'b', 'grund': x['aus']})
    return out


def wert(x):
    return IP.rechne(x) if isinstance(x, str) else Fraction(str(x))


def suchschluessel(a):
    import hashlib
    md5 = lambda t: hashlib.md5(t.encode('utf-8')).hexdigest()
    return (a['l'], a['p'], a['y'], md5(a['f']['text']), md5(json.dumps(a.get('a'), ensure_ascii=False)), str((a['o'] or {}).get('index')))


def pruefen(vs):
    fehler = []
    F = fehler.append
    PA = modul('pat', WURZEL / 'inhalte/mathe-profi/pruefen-aufgabentexte.py')
    GR = modul('bb8_gegenrechnung', HIER / 'gegenrechnung.py')
    texte = [f.read_text(encoding='utf-8') for f in sorted((WURZEL / 'inhalte').rglob('*.json')) if HIER not in f.parents]
    alles = '\n'.join(texte)
    neue_texte = Counter(v['aufgabe']['f']['text'] for v in vs['aufgaben'])
    for t, z in neue_texte.items():
        if z > 1: F(f'neuer Fragetext {z}× in der Runde: {t[:60]}')
    for v in vs['aufgaben']:
        k, a, er = v['kennung'], v['aufgabe'], v['ersetzt']
        alt = lesen(WURZEL / er['datei'])['aufgaben'][er['index_in_datei']]
        for f in ('l', 't', 'p', 's', 'g', 'y'):
            if alt.get(f) != a.get(f): F(f'{k}: Feld {f} weicht vom Vorgänger ab')
        if (a['p'], a['s'], a['g'], a['y']) != ('uebung', 3, 'begruenden', 'auswahl'): F(f'{k}: Rahmen nicht uebung/3/begruenden/auswahl')
        if len(a['a']) != 4 or len(set(a['a'])) != 4: F(f'{k}: vier verschiedene Optionen nötig')
        IP.pruefe_antwort(k, a, F, lambda m: None)
        for m in IP.verrat_meldungen(a):
            F(f'{k}: Prüfregel Verrat: {m}')
        for ausdr, soll in v['nachrechnung']:
            try:
                if wert(ausdr) != wert(soll): F(f'{k}: Nachrechnung {ausdr} = {wert(ausdr)} ≠ {soll}')
            except Exception as e:  # noqa: BLE001
                F(f'{k}: Nachrechnung {ausdr} nicht rechenbar: {e}')
        idx = set()
        for f in v['fehlbilder']:
            if f['index'] == a['o']['index']: F(f'{k}: Fehlbild auf der richtigen Option')
            if a['a'][f['index']] != f['antwort']: F(f'{k}: Fehlbild-Text ≠ Option {f["index"]}')
            if not 20 <= len(f['beschreibung']) <= 600: F(f'{k}: Fehlbild-Beschreibung {len(f["beschreibung"])} Zeichen')
            idx.add(f['index'])
        if len(idx) != 3: F(f'{k}: je falsche Option genau ein Fehlbild')
        row = {f: a[f] for f in ('l', 't', 'p', 's', 'g', 'y', 'f', 'a', 'o', 'h', 'w') if a.get(f) is not None}
        gut, weg = R.fehlbilder(v, row)
        if weg or len(gut) != 3: F(f'{k}: Fehlbilder nicht übernehmbar: {dict(weg)}')
        if v['regel'] is not None and not R.KENNUNG.match(v['regel']): F(f'{k}: Regel {v["regel"]} keine Kennung')
        A = lesen(WURZEL / er['datei'])['aufgaben']
        if sum(1 for y in A if suchschluessel(y) == suchschluessel(alt)) != 1: F(f'{k}: Vorgänger im Thema nicht eindeutig')
        if alles.count(json.dumps(a['f']['text'], ensure_ascii=False)): F(f'{k}: neuer Text steht schon im Bestand')
        for regel, m in PA.pruefe(v):
            F(f'{k}: {regel} {m}')
        if not a.get('h') or len(a.get('w') or '') < 40: F(f'{k}: Tipp fehlt oder Lösungsweg zu kurz')
        sicht = ' '.join([a['f']['text'], *a['a'], a['h'], a['w'], *[f['beschreibung'] for f in v['fehlbilder']]])
        if VORNAMEN.search(sicht): F(f'{k}: Vorname „{VORNAMEN.search(sicht).group(0)}“')
        if a['f']['text'] == er['alter_fragetext'] and a['a'] == er['alte_antworten']: F(f'{k}: gleicht der alten Aufgabe')
        if bool(alt['f'].get('grafik')) != bool(a['f'].get('grafik')): F(f'{k}: Zeichnung nur, wo die alte eine hatte')
    # Über die Runde (Auswertung 2.12.: „längste Option“ traf 60 %, Anfangswort-Ausreißer 54 %): richtige Option höchstens in 35 % die einzige längste,
    # nie die einzige mit anderem Anfangswort, wenn alle falschen gleich beginnen
    laengste, anfang = 0, []
    for v in vs['aufgaben']:
        a = v['aufgabe']; i = a['o']['index']; c = a['a'][i]; w = [o for j, o in enumerate(a['a']) if j != i]
        laengste += all(len(c) > len(o) for o in w)
        erstes = lambda t: (re.match(r'[A-Za-zÄÖÜäöüß]+', t.strip()) or re.match(r'\S+', t.strip())).group(0).lower()
        if len({erstes(o) for o in w}) == 1 and erstes(c) != erstes(w[0]): anfang.append(v['kennung'])
    if laengste > 0.35 * len(vs['aufgaben']): F(f'richtige Option in {laengste} von {len(vs["aufgaben"])} Aufgaben die einzige längste (höchstens 35 %)')
    if anfang: F(f'alle falschen Optionen beginnen gleich, die richtige anders: {", ".join(anfang)}')
    vs['_laengste'] = laengste
    st = Counter(v['aufgabe']['o']['index'] for v in vs['aufgaben'])
    # ausgesetzte Paare behalten ihre Stelle (BB8-048/-049, acht aus BB8B): je Stelle höchstens 3 Abstand, keine Stelle unter 22 %
    if len(st) != 4 or max(st.values()) - min(st.values()) > 3 or min(st.values()) < 0.22 * len(vs['aufgaben']):
        F(f'Stellen der richtigen Option nicht gleich verteilt: {dict(st)}')
    for m in GR.pruefen(vs):
        F(f'Gegenrechnung: {m}')
    return fehler


def blind(vs, ordner, soll_pfad):
    """Blind-Dateien wie /home/claude/arbeit/blind-kl7-luecken/a.json: je Thema die Lernkarten bis zur letzten betroffenen Etappe, die neuen Aufgaben OHNE
    Lösung, Lösungsweg, Tipp und Fehlbilder. Soll (Index, Lösungsweg) getrennt in soll_pfad (nicht im Ordner)."""
    ordner = Path(ordner); ordner.mkdir(parents=True, exist_ok=True)
    je_thema, soll = {}, []
    for v in vs['aufgaben']:
        a, th = v['aufgabe'], v['thema']
        if th not in je_thema:
            d = lesen(WURZEL / f'inhalte/themen/{th}.json')
            je_thema[th] = {'thema': th, 'klasse': d.get('klasse'), '_et': d['inhalt']['etappen'], 'aufgaben': []}
        je_thema[th]['aufgaben'].append({'kennung': v['kennung'], 'etappe': v['lernkarte'], 'rolle': ROLLE[a['p']], 'stufe': a['s'], 'antwortform': a['y'],
                                         'frage': a['f'], 'optionen': a['a']})
        soll.append({'kennung': v['kennung'], 'schluessel': v['ersetzt']['schluessel'], 'o': a['o'], 'w': a['w']})
    out = []
    for th, x in je_thema.items():
        et = x.pop('_et')
        namen = [e['lernziel'] for e in et]
        bis = max(namen.index(y['etappe']) for y in x['aufgaben'])
        x['lernkarte_etappen_in_reihenfolge'] = [{k: e[k] for k in ('lernziel', 'titel', 'einstieg', 'regel', 'schritte', 'fehler', 'woerter') if e.get(k) is not None}
                                                for e in et[:bis + 1]]
        out.append({'thema': x['thema'], 'klasse': x['klasse'], 'lernkarte_etappen_in_reihenfolge': x['lernkarte_etappen_in_reihenfolge'], 'aufgaben': x['aufgaben']})
    (ordner / 'a.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    Path(soll_pfad).write_text(json.dumps(soll, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(soll)} Aufgaben in {len(out)} Themen -> {ordner}/a.json; Soll -> {soll_pfad}')


def main():
    vs = bauen()
    fehler = pruefen(vs)
    if fehler:
        print('\n'.join(fehler)); print(f'{len(fehler)} FEHLER'); sys.exit(1)
    if '--blind' in sys.argv:
        i = sys.argv.index('--blind'); blind(vs, sys.argv[i + 1], sys.argv[i + 2]); return
    laengste = vs.pop('_laengste')
    text = json.dumps(vs, ensure_ascii=False, indent=1) + '\n'
    ziel = HIER / 'vorschlag.json'
    if '--pruefen' in sys.argv:
        if not ziel.exists() or ziel.read_text(encoding='utf-8') != text: print('vorschlag.json nicht auf dem Stand'); sys.exit(1)
    else:
        ziel.write_text(text, encoding='utf-8')
    t = Counter(v['teil'] for v in vs['aufgaben'])
    print(f'{len(vs["aufgaben"])} Paare geprüft (Teil a {t["a"]}, Teil b {t["b"]}; Prüfregel Verrat streng 0 Befunde, Gegenrechnung, Fehlbilder 3 je Aufgabe, '
          f'R1/R2/H, neuer Text 0× im Bestand); richtige Option einzige längste {laengste}×, Anfangswort-Ausreißer 0; Stellen der richtigen Option {dict(sorted(Counter(v["aufgabe"]["o"]["index"] for v in vs["aufgaben"]).items()))}; '
          f'Regeln {sum(1 for v in vs["aufgaben"] if v["regel"])}; Kennnummern eingetragen {sum(1 for v in vs["aufgaben"] if v["ersetzt"]["live"]["id"] is not None)}')
    print('OK')


if __name__ == '__main__':
    main()
