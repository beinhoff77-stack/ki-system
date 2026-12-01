#!/usr/bin/env python3
"""Bestands-Berichtigung 6 (π-Paket Klasse 9/10, Grenzfälle T3): baut vorschlag.json (Paare und nur-Sperren) und prüft alles (nur LESEND; keine Quelldatei wird geändert).

Aufruf:  python3 -I inhalte/mathe-profi/bestand-berichtigung-6/bauen.py [--pruefen | --woerter | --blind ORDNER]
Muster: bestand-berichtigung-4/bauen.py. Arten: berichtigt (Text/Optionen), toleranz (Toleranz + ggf. ein Satz), tipp (Tipp; Text minimal, weil das Paket
die neue Fassung über Frage/Antworten erkennt), nur sperren (Liste nur_sperren mit Vorratsnachweis).
Geprüft wird wie bei BB4: Lernkarte, Teilfähigkeit, Vorrat, Stufe, Typ, Antworttyp gleich dem Vorgänger; Lösung gleich – Ausnahmen nur mit o_grund
(Art toleranz: Wert gleich, nur die Toleranz anders; Art berichtigt: neue Lösung); Nachrechnung; Fehlbilder (≠ Lösung, auch nicht innerhalb der Toleranz);
pruefe_antwort; Typ/Stufe; alter Text genau einmal, neue Frage nirgends im Bestand; pruefen-aufgabentexte (R1, R2, H); weg-Wörter; kein neuer Tipp in
test/korrektur/sicherung; nachrechnen.py (jede Option, jede Toleranz).
Einheiten ohne Eintrag in inhalte/plan/rollend-einheiten.json (funktionen.gebrochen) bzw. ohne max_r (gleichungen.formeln): kennnummern.json, Feld einheiten.
"""
import copy
import importlib.util
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent.parent
HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(WURZEL / 'tools'))
import inhalt_pruefen as IP  # noqa: E402
import regelbezug_sql as R  # noqa: E402

STAND = '2026-12-02'
TYP_STUFE = {1: ('direkt', 'erkennen'), 2: ('mehrschritt', 'einkleidung', 'umkehr', 'darstellung'),
             3: ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')}
ARTEN = ('berichtigt', 'toleranz', 'tipp')


def lesen(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def modul(name, pfad):
    spec = importlib.util.spec_from_file_location(name, pfad)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def fb(antwort, beschreibung, **mehr):
    d = {'antwort': antwort, 'fehlbild': None, 'regel_des_fehlbilds': None, 'beschreibung': beschreibung}
    d.update(mehr)
    return d


def plan_lesen():
    """rollend-einheiten.json, ergänzt um Einheiten, die dort fehlen (kennnummern.json, Feld einheiten: {thema: {id, max_r}})."""
    plan = lesen(WURZEL / 'inhalte/plan/rollend-einheiten.json')['einheiten']
    for th, e in lesen(HIER / 'kennnummern.json').get('einheiten', {}).items():
        plan[th] = {**plan.get(th, {}), **{k: v for k, v in e.items() if v is not None or k not in plan.get(th, {})}}
    return plan


def einheit_thema(plan, thema, l):
    """Planeintrag (Einheit) einer Lernkarte. Geteilte Themen: eine Themen-Datei verteilt ihre Lernkarten auf mehrere Einheiten
    (rollend-einheiten.json: X und X_teil2/_teil3 mit eigener id und eigener Liste lz; regelbezug-lernkarten.json, Feld teile: X_teilN -> X).
    Maßgeblich ist der Eintrag, dessen lz die Lernkarte enthält – genau einer. Einheiten ohne lz (nicht im Plan, z. B. funktionen.gebrochen): das Thema."""
    teile = lesen(WURZEL / 'inhalte/plan/regelbezug-lernkarten.json')['teile']
    kand = [thema] + sorted(k for k, v in teile.items() if v == thema)
    mit_lz = [k for k in kand if plan.get(k, {}).get('lz') is not None]
    if not mit_lz: return thema
    treffer = [k for k in mit_lz if l in plan[k]['lz']]
    assert len(treffer) == 1, (thema, l, 'Lernkarte in', treffer, 'von', mit_lz)
    return treffer[0]


def bauen():
    M = modul('bb6_inhalt', HIER / 'inhalt.py')
    P = M.PAARE
    kn = lesen(HIER / 'kennnummern.json')['kennnummern']
    kn_e = lesen(HIER / 'kennnummern.json').get('schon_gesperrt', {})
    ein_live = lesen(HIER / 'kennnummern.json').get('einheiten_live', {})
    assert not set(kn) & {x['bb'] for x in M.ENTFALLEN}, 'entfallener Vorgänger mit Kennnummer'
    plan = plan_lesen()
    assert len(P) == len({json.dumps(x['q']) for x in P}), 'Vorgänger doppelt'
    out = []
    for n, x in enumerate(P, 1):
        k = x.get('bb', f'BB6-{n:02d}')
        assert x['q'][0] == 'th', (k, 'nur Themen-Aufgaben in diesem Paket')
        _, thema, idx = x['q']
        datei = f'inhalte/themen/{thema}.json'
        alt = lesen(WURZEL / datei)['aufgaben'][idx]
        neu = copy.deepcopy(alt)
        if 'text' in x: neu['f']['text'] = x['text']
        neu['f'].update(x.get('fx') or {})
        for feld in x.get('f_ohne', ()): neu['f'].pop(feld, None)
        for feld in ('h', 'w', 'a', 'c'):
            if feld in x: neu[feld] = x[feld]
        if 'o' in x:
            assert x.get('o_grund'), (k, 'Lösung geändert ohne Begründung')
            neu['o'] = x['o']
            if x['art'] == 'toleranz': assert x['o']['wert'] == alt['o']['wert'], (k, 'Toleranz-Fall mit anderem Wert')
        y = alt['y']
        fbs = []
        for t in x['fb']:
            if y == 'zahl': fbs.append(fb(t[0], t[1], c=t[2]))
            elif y == 'auswahl': fbs.append(fb(neu['a'][t[0]], t[1], index=t[0]))
            else: raise SystemExit(f'{k}: Antworttyp {y}')
        geaendert = {f for f in set(alt) | set(neu) if alt.get(f) != neu.get(f)}
        assert geaendert and geaendert <= {'f', 'h', 'w', 'a', 'o', 'c'}, (k, geaendert)
        assert alt['f'] != neu['f'] or alt.get('a') != neu.get('a'), k
        et = einheit_thema(plan, thema, alt['l'])
        live = {'id': kn.get(k), 'einheit_id': plan[et]['id'], 'stufe': alt['s'], 'pool': alt['p'], 'antworttyp': alt['y']}
        if alt.get('t') is not None: live['teilfaehigkeit'] = alt['t']
        assert live['id'] is None or isinstance(live['id'], int), (k, 'Kennnummer muss eine ganze Zahl oder null sein')
        assert ein_live.get(k, live['einheit_id']) == live['einheit_id'], (k, 'Einheit live', ein_live.get(k), '≠ bestimmt', live['einheit_id'])
        vl = lesen(HIER / 'kennnummern.json').get('vorrat_live')
        if vl and live['id'] is not None:
            assert f"{live['einheit_id']}/{alt['l']}/{alt['p']}" in vl, (k, 'Etappe/Vorrat nicht in der Live-Meldung', live['einheit_id'], alt['l'], alt['p'])
        ers = {'kennung': None, 'datei': datei, 'index_in_datei': idx, 'thema': thema, 'einheit_thema': et, 'einheit_id': plan[et]['id'], 'lernkarte': alt['l'],
               'pool': alt['p'], 'stufe': alt['s'], 'alter_fragetext': alt['f']['text'], 'alte_frage_json': alt['f'], 'alte_antworten': alt.get('a'),
               'alte_loesung': alt['o'], 'live': live}
        v = {'kennung': k, 'gruppe': x['art'], 'art': x['art'], 'quelle': x['quelle'], 'ersetzt': ers, 'grund': x['grund'], 'aenderung': x['aenderung'],
             'thema': thema, 'einheit_thema': et, 'lernkarte': alt['l'], 'stufe': alt['s'], 'antwortform': alt['y'], 'pool_alt': alt['p'], 'pool_neu': neu['p'],
             'typ': None, 'form': None, 'regel': None, 'regel_name': None, 'zaehlt': 'ja',
             'fehlbilder': fbs, 'nachrechnung': [list(t) for t in x['r']], 'weg': list(x['weg']), 'aufgabe': neu}
        if 'o' in x: v['loesung_geaendert'] = x['o_grund']
        if 'pi' in x: v['pi'] = x['pi']
        if 'grenze' in x: v['grenze'] = x['grenze']
        out.append(v)
    sperren = []
    for m, x in enumerate(M.SPERREN, len(P) + 1):
        k, (_, thema, idx) = x['bb'], x['q']
        datei = f'inhalte/themen/{thema}.json'
        alt = lesen(WURZEL / datei)['aufgaben'][idx]
        et = einheit_thema(plan, thema, alt['l'])
        live = {'id': kn.get(k), 'einheit_id': plan[et]['id'], 'stufe': alt['s'], 'pool': alt['p'], 'antworttyp': alt['y']}
        if alt.get('t') is not None: live['teilfaehigkeit'] = alt['t']
        assert ein_live.get(k, live['einheit_id']) == live['einheit_id'], (k, 'Einheit live', ein_live.get(k), '≠ bestimmt', live['einheit_id'])
        sperren.append({'kennung': k, 'gruppe': 'sperren', 'art': 'nur_sperren', 'quelle': x['quelle'], 'grund': x['grund'], 'thema': thema, 'einheit_thema': et, 'lernkarte': alt['l'], 'pool': alt['p'],
                        'ersetzt': {'datei': datei, 'index_in_datei': idx, 'einheit_id': plan[et]['id'], 'alte_frage_json': alt['f'],
                                    'alte_antworten': alt.get('a'), 'alte_loesung': alt['o'], 'soll_alt': {'tipp': alt.get('h'), 'loesungsweg': alt.get('w')},
                                    'live': live},
                        'vorrat': vorrat(thema, plan[et]['id'], alt['l'], alt['p'],
                                         [y['q'][2] for y in M.SPERREN if y['q'][1] == thema and _lesen_alt(y)['l'] == alt['l'] and _lesen_alt(y)['p'] == alt['p']])})
    out.sort(key=lambda v: v['kennung'])
    return {'stand': STAND, 'paket': 'bestand-berichtigung-6',
            'hinweis': 'VORSCHLÄGE, nichts eingespielt, keine Quelldatei geändert. Format wie bestand-berichtigung-3/vorschlag.json; ersetzt.live = Gegenprobe '
                       '(Einheit, Stufe, Vorrat, Antworttyp, Teilfähigkeit aus dem Bestand; id = Kennnummer, vom Projektleiter mit kennnummern_lesen.sql an der '
                       'echten Datenbank gelesen und in kennnummern.json eingetragen, bis dahin null). Die Kennungen BB6-* sind Platzhalter; die endgültigen '
                       'vergibt tools/bestand_berichtigung6_sql.py (abbildung.json, erst mit eingetragenen Kennnummern). pool_alt = pool_neu je Paar.',
            'anzahl': len(out), 'aufgaben': out, 'nur_sperren': sperren,
            'entfallen': [{**x, 'kennnummer_live': kn_e.get(x['bb'], x['kennnummer_live'])} for x in M.ENTFALLEN]}


def karte(rows):
    """Lernkarten-Regeln wie in der Datenbank (karte_ziel, karte_typen_noetig, karte_schwer_noetig, karte_anwenden_noetig) über die freigegebenen Übungen."""
    return {'karte_ziel': min(6, max(2, len(rows))), 'karte_typen_noetig': min(2, len({r.get('g') for r in rows if r.get('g')})),
            'karte_schwer_noetig': any(r['s'] == 3 for r in rows),
            'karte_anwenden_noetig': any(r.get('g') in ('einkleidung', 'transfer', 'pruefung') and r.get('zaehlt') != 'nein' for r in rows)}


MINDEST = {'uebung': 6, 'sicherung': 5, 'korrektur': 2}   # uebung: karte_ziel voll; sicherung: größte Nachtest-Menge (nachtest_min_aufgaben 5); korrektur: 2 (Vorgabe Projektleiter)


def _lesen_alt(y):
    return lesen(WURZEL / f'inhalte/themen/{y["q"][1]}.json')['aufgaben'][y['q'][2]]


def vorrat(thema, e, l, pool, weg_idx):
    """Vorratsnachweis aus dem Bestand im Repo: Aufgaben der Etappe im Vorrat pool (Themen-Datei + eingespielte Runden-Pakete; die Paare von BB1–BB5
    tauschen 1:1 und ändern Zahl, Stufe und Typ nicht) vorher und nach dem Sperren ALLER nur-Sperren-Fälle derselben Etappe und desselben Vorrats (weg_idx).
    Lernkarten-Regeln (nur Übungen) vorher = nachher; Mindestzahl danach: MINDEST[pool]."""
    A = lesen(WURZEL / f'inhalte/themen/{thema}.json')['aufgaben']
    aus, _ = R.eingespielt()
    ro = [r for (ee, _), r in aus.items() if ee == e and r.get('l') == l and r.get('p') == pool]
    th = [a for a in A if a['l'] == l and a['p'] == pool]
    nach_th = [a for i, a in enumerate(A) if a['l'] == l and a['p'] == pool and i not in weg_idx]
    ue = [a for a in A if a['l'] == l and a['p'] == 'uebung'] + [r for (ee, _), r in aus.items() if ee == e and r.get('l') == l and r.get('p') == 'uebung']
    ue_nach = [a for i, a in enumerate(A) if a['l'] == l and a['p'] == 'uebung' and not (pool == 'uebung' and i in weg_idx)] + \
              [r for (ee, _), r in aus.items() if ee == e and r.get('l') == l and r.get('p') == 'uebung']
    return {'vorrat': pool, 'anzahl_vorher': len(th) + len(ro), 'anzahl_nachher': len(nach_th) + len(ro), 'davon_runden': len(ro),
            'mindest': MINDEST[pool], 'gesperrt_in_dieser_etappe': len(weg_idx),
            'stufe3_nachher': sum(1 for r in nach_th + ro if r['s'] == 3),
            'anwenden_nachher': sum(1 for r in nach_th + ro if r.get('g') in ('einkleidung', 'transfer', 'pruefung')),
            'typen_nachher': len({r.get('g') for r in nach_th + ro if r.get('g')}), 'karte_vorher': karte(ue), 'karte_nachher': karte(ue_nach)}


def suchschluessel(a):
    """Suchschlüssel wie in kennnummern_lesen/: Lernkarte, Vorrat, Antworttyp, md5(Fragetext), md5(Antworten als jsonb-Text), Lösung (index bzw. wert)."""
    import hashlib
    md5 = lambda t: hashlib.md5(t.encode('utf-8')).hexdigest()
    o = a['o']
    return (a['l'], a['p'], a['y'], md5(a['f']['text']), md5(json.dumps(a['a'], ensure_ascii=False)) if a.get('a') is not None else None,
            str(o.get('index')) if 'index' in o else None, json.dumps(o['wert']) if 'wert' in o else None)


def eindeutig(er):
    """Der Vorgänger ist im Thema über den Suchschlüssel genau einmal zu finden (gleich lautende Texte, z. B. Würfelnetze, unterscheiden sich in
    Antworten oder Lösung)."""
    A = lesen(WURZEL / er['datei'])['aufgaben']
    s = suchschluessel(A[er['index_in_datei']])
    return sum(1 for x in A if suchschluessel(x) == s) == 1


def wert(x):
    return IP.rechne(x) if isinstance(x, str) else Fraction(str(x))


def pruefen(vs):
    fehler = []
    F = fehler.append
    PA = modul('pat', WURZEL / 'inhalte/mathe-profi/pruefen-aufgabentexte.py')
    NR = modul('bb6_nachrechnen', HIER / 'nachrechnen.py')
    texte = [f.read_text(encoding='utf-8') for f in sorted((WURZEL / 'inhalte').rglob('*.json')) if HIER not in f.parents]
    alles = '\n'.join(texte)
    for v in vs['aufgaben']:
        k, a, er = v['kennung'], v['aufgabe'], v['ersetzt']
        alt = lesen(WURZEL / er['datei'])['aufgaben'][er['index_in_datei']]
        for f in ('l', 't', 'p', 's', 'g', 'y'):
            if alt.get(f) != a.get(f): F(f'{k}: Feld {f} weicht vom Vorgänger ab')
        if v['pool_alt'] != v['pool_neu']: F(f'{k}: Vorrat alt {v["pool_alt"]} ≠ neu {v["pool_neu"]}')
        if alt['o'] != a['o']:
            if not v.get('loesung_geaendert'): F(f'{k}: Lösung weicht vom Vorgänger ab')
            elif v['art'] == 'toleranz' and {f: w for f, w in alt['o'].items() if f != 'toleranz'} != {f: w for f, w in a['o'].items() if f != 'toleranz'}:
                F(f'{k}: Toleranz-Fall darf nur die Toleranz ändern')
        IP.pruefe_antwort(k, a, F, lambda m: None)
        if 'g' in a and a['g'] not in TYP_STUFE[a['s']] and not (a['p'] == 'bonus' and a['g'] == alt.get('g')): F(f'{k}: Typ {a["g"]} passt nicht zur Stufe {a["s"]}')
        for ausdr, soll in v['nachrechnung']:
            if wert(ausdr) != wert(soll): F(f'{k}: Nachrechnung {ausdr} = {wert(ausdr)} ≠ {soll}')
        y, o = a['y'], a['o']
        schluessel = set()
        for f in v['fehlbilder']:
            if y == 'zahl':
                if abs(Fraction(str(f['antwort'])) - Fraction(str(o['wert']))) <= Fraction(str(o.get('toleranz', 0))): F(f'{k}: Fehlbild innerhalb der Toleranz')
                key = ('z', Fraction(str(f['antwort'])))
                if wert(f['c']) != Fraction(str(f['antwort'])): F(f'{k}: Fehlbild-Rechnung {f["c"]} = {wert(f["c"])} ≠ {f["antwort"]}')
            else:
                if f['index'] == o['index']: F(f'{k}: Fehlbild ist die richtige Option')
                if a['a'][f['index']] != f['antwort']: F(f'{k}: Fehlbild-Text ≠ Option {f["index"]}')
                key = ('i', f['index'])
            if key in schluessel: F(f'{k}: Fehlbild doppelt')
            schluessel.add(key)
        if y == 'auswahl' and len(v['fehlbilder']) != len(a['a']) - 1: F(f'{k}: jede falsche Option braucht ein Fehlbild')
        if not 2 <= len(v['fehlbilder']) <= 4: F(f'{k}: {len(v["fehlbilder"])} Fehlbilder (erwartet 2–4)')
        row = {f: a[f] for f in ('l', 't', 'p', 's', 'g', 'y', 'f', 'a', 'o', 'h', 'w') if a.get(f) is not None}
        gut, weg = R.fehlbilder(v, row)
        if weg or len(gut) != len(v['fehlbilder']): F(f'{k}: Fehlbilder nicht übernehmbar: {dict(weg)}')
        alt_t = json.dumps(er['alter_fragetext'], ensure_ascii=False)
        if alles.count(alt_t) != 1 and not eindeutig(er):
            F(f'{k}: alter Text {alles.count(alt_t)}× im Bestand und nicht eindeutig über Frage/Antworten/Lösung im Thema')
        if a['f']['text'] != er['alter_fragetext']:
            if alles.count(json.dumps(a['f']['text'], ensure_ascii=False)): F(f'{k}: neuer Text steht schon im Bestand')
        elif alles.count(json.dumps(a['a'], ensure_ascii=False)): F(f'{k}: Text gleich und neue Optionen stehen schon im Bestand')
        for regel, m in PA.pruefe(v):
            F(f'{k}: {regel} {m}')
        sicht = json.dumps([a['f'], a.get('a'), a.get('h'), a.get('w'), [[f['antwort'], f['beschreibung']] for f in v['fehlbilder']]], ensure_ascii=False).lower()
        for w in v['weg']:
            if w.lower() in sicht: F(f'{k}: „{w}“ steht noch in Text/Optionen/Hinweis/Lösungsweg/Fehlbild')
        if not a.get('w') or (alt.get('h') and not a.get('h')): F(f'{k}: Lösungsweg fehlt oder Hinweis gestrichen')
        if a.get('h') and not alt.get('h'): F(f'{k}: neuer Hinweis in Vorrat {a["p"]} (Bestand: test/korrektur/sicherung ohne Hinweis)')
    for v in vs['nur_sperren']:
        k, er = v['kennung'], v['ersetzt']
        alt_t = json.dumps(er['alte_frage_json']['text'], ensure_ascii=False)
        if alles.count(alt_t) != 1 and not eindeutig(er):
            F(f'{k}: alter Text {alles.count(alt_t)}× im Bestand und nicht eindeutig über Frage/Antworten/Lösung im Thema')
        vr = v['vorrat']
        if vr['karte_vorher'] != vr['karte_nachher'] or vr['anzahl_nachher'] < vr['mindest']: F(f'{k}: Vorrat trägt das Sperren nicht: {vr}')
    for m in NR.pruefen(vs):
        F(f'nachrechnen: {m}')
    return fehler


def woerter(vs):
    for v in vs['aufgaben']:
        er, a = v['ersetzt'], v['aufgabe']
        inh = json.dumps(lesen(WURZEL / f'inhalte/themen/{v["thema"]}.json')['inhalt'], ensure_ascii=False).lower()
        alt = json.dumps([er['alte_frage_json'], er['alte_antworten']], ensure_ascii=False).lower()
        neu = ' '.join([a['f']['text'], ' '.join(a.get('a') or []), a.get('h', ''), a.get('w', '')])
        neu_w = sorted({w for w in re.findall(r'[A-Za-zÄÖÜäöüß]{4,}', neu) if w.lower() not in inh and w.lower() not in alt})
        print(f'{v["kennung"]} {v["thema"]}/{v["lernkarte"]}: {", ".join(neu_w)}')


ROLLE = {'uebung': 'Übung', 'test': 'Test', 'sicherung': 'Sicherung', 'korrektur': 'Korrektur', 'bonus': 'Bonus'}


def blind(vs, ordner):
    """Blindlösung: blind.json (neue Fassungen OHNE Lösung, Lösungsweg, Tipp, Fehlbilder; dazu die Erklärungen der betroffenen Etappen) und soll.json
    (nicht an den Leser) nach ORDNER (außerhalb des Repos)."""
    ordner = Path(ordner); ordner.mkdir(parents=True, exist_ok=True)
    auf, soll, erk = [], {}, {}
    for v in vs['aufgaben']:
        a, th = v['aufgabe'], v['thema']
        d = lesen(WURZEL / f'inhalte/themen/{th}.json')
        et = next((e for e in d['inhalt']['etappen'] if (e.get('etappe') or e.get('lernziel')) == v['lernkarte']), {})
        auf.append({'kennung': v['kennung'], 'rolle': ROLLE[a['p']], 'vorrat': a['p'], 'thema': th, 'klasse': d.get('klasse'), 'etappe': v['lernkarte'],
                    'etappe_titel': et.get('titel'), 'antwortform': a['y'], 'fragetext': a['f']['text'],
                    'feld': {'art': a['y'], 'einheit': a['o'].get('einheit')}, 'hinweis_im_feld': a['f'].get('hinweis')})
        soll[v['kennung']] = {'antwortform': a['y'], 'wert': a['o']['wert'], 'einheit': a['o'].get('einheit'), 'toleranz': a['o'].get('toleranz')}
        e = erk.setdefault(th, {'ziel': d['inhalt'].get('ziel'), 'merke': d['inhalt'].get('merke'), 'etappen': []})
        if v['lernkarte'] not in [x['etappe'] for x in e['etappen']]:
            e['etappen'].append({'etappe': v['lernkarte'], **{k: et.get(k) for k in ('titel', 'einstieg', 'regel', 'fehler', 'woerter') if et.get(k)},
                                 'schritte': [s.get('text') if isinstance(s, dict) else s for s in et.get('schritte') or []]})
    hinweis = (f'Blindlösung Bestands-Berichtigung 6 (π-Paket Klasse 9/10 und Grenzfälle): alle {len(auf)} neuen Fassungen OHNE Lösung, Lösungsweg, Tipp und '
               'Fehlbilder. Bitte wie ein Kind mit Taschenrechner lösen – bei π-Aufgaben einmal mit der π-Taste und einmal mit 3,14 (beide Ergebnisse '
               'angeben, gerundet wie verlangt). Je Aufgabe: Antwort(en), unbekannte Wörter, zweite Lesart, ratbar ja/nein; bei „mindestens/höchstens“: '
               'Ist klar, in welche Richtung gerundet wird? Unter „erklaerungen“ die Karten der Etappen: Sagt die Karte, womit gerechnet wird?')
    (ordner / 'blind.json').write_text(json.dumps({'hinweis': hinweis, 'aufgaben': auf, 'erklaerungen': erk}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    (ordner / 'soll.json').write_text(json.dumps({'hinweis': 'NICHT an den Leser geben.', 'soll': soll}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(auf)} Aufgaben -> {ordner}/blind.json, soll.json')


def main():
    vs = bauen()
    if '--woerter' in sys.argv:
        woerter(vs); return
    if '--blind' in sys.argv:
        fehler = pruefen(vs)
        if fehler: print('\n'.join(fehler)); sys.exit(1)
        blind(vs, sys.argv[sys.argv.index('--blind') + 1]); return
    fehler = pruefen(vs)
    if fehler:
        print('\n'.join(fehler)); sys.exit(1)
    text = json.dumps(vs, ensure_ascii=False, indent=1) + '\n'
    ziel = HIER / 'vorschlag.json'
    if '--pruefen' in sys.argv:
        if not ziel.exists() or ziel.read_text(encoding='utf-8') != text: print('vorschlag.json nicht auf dem Stand'); sys.exit(1)
    else:
        ziel.write_text(text, encoding='utf-8')
    g = {x: sum(1 for v in vs['aufgaben'] if v['art'] == x) for x in ARTEN}
    print(f'{len(vs["aufgaben"])} Paare und {len(vs["nur_sperren"])} nur-Sperren geprüft ({", ".join(f"{x}: {g[x]}" for x in ARTEN)}; Nachrechnung, genau eine wahre Option, '
          f'Fehlbilder, Typ/Stufe, R1/R2/H, Wörter, alter Text 1× / neue Frage 0× im Bestand, Vorrat alt = neu); '
          f'Kennnummern eingetragen: {sum(1 for v in vs["aufgaben"] + vs["nur_sperren"] if v["ersetzt"]["live"]["id"] is not None)} von '
          f'{len(vs["aufgaben"]) + len(vs["nur_sperren"])}')
    for v in vs['aufgaben']:
        print(f'  {v["kennung"]}  {v["thema"]} [{v["ersetzt"]["index_in_datei"]}]  {v["lernkarte"]:12} Vorrat alt {v["pool_alt"]:9} = neu {v["pool_neu"]}')
    for v in vs['nur_sperren']:
        vr = v['vorrat']
        print(f'  {v["kennung"]}  {v["thema"]} [{v["ersetzt"]["index_in_datei"]}]  {v["lernkarte"]:12} NUR SPERREN; {vr["vorrat"]} {vr["anzahl_vorher"]} -> {vr["anzahl_nachher"]} (mind. {vr["mindest"]}), '
              f'Stufe 3 danach {vr["stufe3_nachher"]}, anwenden danach {vr["anwenden_nachher"]}, Typen danach {vr["typen_nachher"]}; Lernkarten-Regeln gleich')
    print('OK')


if __name__ == '__main__':
    main()
