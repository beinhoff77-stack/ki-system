#!/usr/bin/env python3
"""Bestands-Berichtigung 4: baut vorschlag.json (13 Paare) und prüft alles (nur LESEND; keine Quelldatei wird geändert).

Zweite Fassung (nach der Blindlösung): 11 Paare (neu + sperren) und 2 nur-Sperren-Fälle (BB4-11, BB4-12; Liste nur_sperren mit Vorratsnachweis).

Aufruf:  python3 -I inhalte/mathe-profi/bestand-berichtigung-4/bauen.py            -> schreibt vorschlag.json, prüft alles, meldet OK
         python3 -I inhalte/mathe-profi/bestand-berichtigung-4/bauen.py --pruefen  -> prüft nur (vorschlag.json muss dem Neuaufbau gleichen)
         python3 -I inhalte/mathe-profi/bestand-berichtigung-4/bauen.py --woerter  -> listet je Paar die Wörter des neuen Textes, die weder im
                                                                                  alten Text noch in der Erklärung des Themas stehen (Lesehilfe)

Gleiches Muster wie bestand-berichtigung-3/bauen.py (dort: Themen- und Runden-Aufgaben; hier nur Themen-Aufgaben).
Daten: inhalt.py. Kennnummern der Vorgänger: kennnummern.json (zunächst alle null; der Projektleiter liest sie mit kennnummern_lesen.sql an der echten
Datenbank und trägt sie ein; sie landen in ersetzt.live.id und werden vom Paket als Gegenprobe verlangt).
Geprüft wird: Lernkarte, Teilfähigkeit, Vorrat (Pool), Stufe, Typ, Antworttyp und Lösung gleich dem Vorgänger – einzige erlaubte Ausnahme ist eine in
inhalt.py mit o_grund begründete Lösung mit GLEICHEM Wert (BB4-10: Toleranz gestrichen); Nachrechnung mit Brüchen (tools/inhalt_pruefen.rechne) für jede
Zeile in r und jedes Fehlbild; Fehlbilder ≠ Lösung, paarweise verschieden, Optionstext = Index, übernehmbar (regelbezug_sql.fehlbilder);
tools/inhalt_pruefen.pruefe_antwort; Typ passt zur Stufe; alter Fragetext genau einmal im Bestand (inhalte/**/*.json ohne diesen
Ordner), neue Frage (Text bzw. Text + Optionen) nirgends; inhalte/mathe-profi/pruefen-aufgabentexte.py (R1, R2, Hinweis H)
ohne Treffer; die Wörter aus „weg“ stehen nirgends mehr; bei Auswahl-Aufgaben genau eine wahre Option und jede Option nachgerechnet (nachrechnen.py);
Lösungsweg da; ein Hinweis (Tipp) bleibt, wo der Vorgänger einen hatte, und kommt nicht neu hinzu (Bestand: test/korrektur/sicherung haben nie einen Tipp).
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

STAND = '2026-12-01'
TYP_STUFE = {1: ('direkt', 'erkennen'), 2: ('mehrschritt', 'einkleidung', 'umkehr', 'darstellung'),
             3: ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')}
GRUPPEN = '123456'



def aufgabenquelle(f):
    """Datei mit echten Aufgaben (Themen, Runden, vtest …), nicht der Vorschlag/Bericht eines Berichtigungs- oder Testaufgaben-Pakets."""
    teile = f.relative_to(WURZEL / 'inhalte').parts
    return not (len(teile) > 2 and teile[0] == 'mathe-profi' and re.fullmatch(r'bestand-berichtigung-\d+|testaufgaben-\d+', teile[1]))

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


def bauen():
    M = modul('bb4_inhalt', HIER / 'inhalt.py')
    P = M.PAARE
    kn = lesen(HIER / 'kennnummern.json')['kennnummern']
    plan = lesen(WURZEL / 'inhalte/plan/rollend-einheiten.json')['einheiten']
    assert len(P) == len({json.dumps(x['q']) for x in P}), 'Vorgänger doppelt'
    out = []
    for n, x in enumerate(P, 1):
        k = x.get('bb', f'BB4-{n:02d}')
        assert x['q'][0] == 'th', (k, 'nur Themen-Aufgaben in diesem Paket')
        _, thema, idx = x['q']
        datei = f'inhalte/themen/{thema}.json'
        alt = lesen(WURZEL / datei)['aufgaben'][idx]
        neu = copy.deepcopy(alt)
        if 'text' in x: neu['f']['text'] = x['text']
        neu['f'].update(x.get('fx') or {})
        for feld in ('h', 'w', 'a', 'c'):
            if feld in x: neu[feld] = x[feld]
        if 'o' in x:
            assert x.get('o_grund'), (k, 'Lösung geändert ohne Begründung')
            neu['o'] = x['o']
        y = alt['y']
        fbs = []
        for t in x['fb']:
            if y == 'zahl': fbs.append(fb(t[0], t[1], c=t[2]))
            elif y == 'auswahl': fbs.append(fb(neu['a'][t[0]], t[1], index=t[0]))
            else: raise SystemExit(f'{k}: Antworttyp {y}')
        geaendert = {f for f in set(alt) | set(neu) if alt.get(f) != neu.get(f)}
        assert geaendert and geaendert <= {'f', 'h', 'w', 'a', 'o', 'c'}, (k, geaendert)
        assert alt['f'] != neu['f'] or alt.get('a') != neu.get('a'), k
        live = {'id': kn.get(k), 'einheit_id': plan[thema]['id'], 'stufe': alt['s'], 'pool': alt['p'], 'antworttyp': alt['y']}
        if alt.get('t') is not None: live['teilfaehigkeit'] = alt['t']
        assert live['id'] is None or isinstance(live['id'], int), (k, 'Kennnummer muss eine ganze Zahl oder null sein')
        ers = {'kennung': None, 'datei': datei, 'index_in_datei': idx, 'thema': thema, 'einheit_id': plan[thema]['id'], 'lernkarte': alt['l'],
               'pool': alt['p'], 'stufe': alt['s'], 'alter_fragetext': alt['f']['text'], 'alte_frage_json': alt['f'], 'alte_antworten': alt.get('a'),
               'alte_loesung': alt['o'], 'live': live}
        v = {'kennung': k, 'gruppe': x['gruppe'], 'ersetzt': ers, 'grund': x['grund'], 'aenderung': x['aenderung'],
             'thema': thema, 'lernkarte': alt['l'], 'stufe': alt['s'], 'antwortform': alt['y'], 'pool_alt': alt['p'], 'pool_neu': neu['p'],
             'typ': None, 'form': None, 'regel': None, 'regel_name': None, 'zaehlt': 'ja',
             'fehlbilder': fbs, 'nachrechnung': [list(t) for t in x['r']], 'weg': list(x['weg']), 'aufgabe': neu}
        if 'o' in x: v['loesung_geaendert'] = x['o_grund']
        out.append(v)
    sperren = []
    for x in M.SPERREN:
        k, (_, thema, idx) = x['bb'], x['q']
        datei = f'inhalte/themen/{thema}.json'
        alt = lesen(WURZEL / datei)['aufgaben'][idx]
        live = {'id': kn.get(k), 'einheit_id': plan[thema]['id'], 'stufe': alt['s'], 'pool': alt['p'], 'antworttyp': alt['y']}
        if alt.get('t') is not None: live['teilfaehigkeit'] = alt['t']
        sperren.append({'kennung': k, 'gruppe': x['gruppe'], 'art': 'nur_sperren', 'grund': x['grund'], 'thema': thema, 'lernkarte': alt['l'], 'pool': alt['p'],
                        'ersetzt': {'datei': datei, 'index_in_datei': idx, 'einheit_id': plan[thema]['id'], 'alte_frage_json': alt['f'],
                                    'alte_antworten': alt.get('a'), 'alte_loesung': alt['o'], 'soll_alt': {'tipp': alt.get('h'), 'loesungsweg': alt.get('w')},
                                    'live': live},
                        'vorrat': vorrat(thema, plan[thema]['id'], alt['l'], [idx])})
    out.sort(key=lambda v: v['kennung'])
    return {'stand': STAND, 'paket': 'bestand-berichtigung-4',
            'hinweis': 'VORSCHLÄGE, nichts eingespielt, keine Quelldatei geändert. Format wie bestand-berichtigung-3/vorschlag.json; ersetzt.live = Gegenprobe '
                       '(Einheit, Stufe, Vorrat, Antworttyp, Teilfähigkeit aus dem Bestand; id = Kennnummer, vom Projektleiter mit kennnummern_lesen.sql an der '
                       'echten Datenbank gelesen und in kennnummern.json eingetragen, bis dahin null). Die Kennungen BB4-* sind Platzhalter; die endgültigen '
                       'vergibt tools/bestand_berichtigung4_sql.py (abbildung.json, erst mit eingetragenen Kennnummern). pool_alt = pool_neu je Paar.',
            'anzahl': len(out), 'aufgaben': out, 'nur_sperren': sperren}


def karte(rows):
    """Lernkarten-Regeln wie in der Datenbank (karte_ziel, karte_typen_noetig, karte_schwer_noetig, karte_anwenden_noetig) über die freigegebenen Übungen."""
    return {'karte_ziel': min(6, max(2, len(rows))), 'karte_typen_noetig': min(2, len({r.get('g') for r in rows if r.get('g')})),
            'karte_schwer_noetig': any(r['s'] == 3 for r in rows),
            'karte_anwenden_noetig': any(r.get('g') in ('einkleidung', 'transfer', 'pruefung') and r.get('zaehlt') != 'nein' for r in rows)}


def vorrat(thema, e, l, weg_idx):
    """Vorratsnachweis aus dem Bestand im Repo: Übungen der Etappe (Themen-Datei + eingespielte Runden-Pakete; die Paare von BB1–BB4 tauschen 1:1 und
    ändern Zahl, Stufe und Typ nicht) vorher und nach dem Sperren der Aufgaben weg_idx (Index in der Themen-Datei)."""
    th = [dict(a) for i, a in enumerate(lesen(WURZEL / f'inhalte/themen/{thema}.json')['aufgaben']) if a['l'] == l and a['p'] == 'uebung']
    nach_th = [a for i, a in enumerate(lesen(WURZEL / f'inhalte/themen/{thema}.json')['aufgaben']) if a['l'] == l and a['p'] == 'uebung' and i not in weg_idx]
    aus, _ = R.eingespielt()
    ro = [r for (ee, _), r in aus.items() if ee == e and r.get('l') == l and r.get('p') == 'uebung']
    vor, nach = karte(th + ro), karte(nach_th + ro)
    return {'uebung_vorher': len(th) + len(ro), 'uebung_nachher': len(nach_th) + len(ro), 'davon_runden': len(ro),
            'stufe3_nachher': sum(1 for r in nach_th + ro if r['s'] == 3),
            'anwenden_nachher': sum(1 for r in nach_th + ro if r.get('g') in ('einkleidung', 'transfer', 'pruefung')),
            'typen_nachher': len({r.get('g') for r in nach_th + ro if r.get('g')}), 'karte_vorher': vor, 'karte_nachher': nach}


def wert(x):
    return IP.rechne(x) if isinstance(x, str) else Fraction(str(x))


def pruefen(vs):
    fehler = []
    F = fehler.append
    PA = modul('pat', WURZEL / 'inhalte/mathe-profi/pruefen-aufgabentexte.py')
    NR = modul('bb4_nachrechnen', HIER / 'nachrechnen.py')
    texte = [f.read_text(encoding='utf-8') for f in sorted((WURZEL / 'inhalte').rglob('*.json')) if HIER not in f.parents]
    alles = '\n'.join(texte)
    # „alter Text genau einmal“ zählt nur in Aufgabenquellen (Themen-, Runden-, vtest-Dateien …), nicht in Vorschlags-/Berichtsdateien anderer Pakete
    # (z. B. inhalte/mathe-profi/testaufgaben-1/vorschlag.json dokumentiert den Vorgängertext von BB4-03; Gegenprüfung 1312)
    quellen = '\n'.join(f.read_text(encoding='utf-8') for f in sorted((WURZEL / 'inhalte').rglob('*.json')) if HIER not in f.parents and aufgabenquelle(f))
    for v in vs['aufgaben']:
        k, a, er = v['kennung'], v['aufgabe'], v['ersetzt']
        alt = lesen(WURZEL / er['datei'])['aufgaben'][er['index_in_datei']]
        for f in ('l', 't', 'p', 's', 'g', 'y'):
            if alt.get(f) != a.get(f): F(f'{k}: Feld {f} weicht vom Vorgänger ab')
        if v['pool_alt'] != v['pool_neu']: F(f'{k}: Vorrat alt {v["pool_alt"]} ≠ neu {v["pool_neu"]}')
        if alt['o'] != a['o']:
            if not v.get('loesung_geaendert'): F(f'{k}: Lösung weicht vom Vorgänger ab')
            elif {f: w for f, w in alt['o'].items() if f != 'toleranz'} != a['o']: F(f'{k}: Lösung darf sich nur um die gestrichene Toleranz unterscheiden')
        IP.pruefe_antwort(k, a, F, lambda m: None)
        if 'g' in a and a['g'] not in TYP_STUFE[a['s']]: F(f'{k}: Typ {a["g"]} passt nicht zur Stufe {a["s"]}')
        for ausdr, soll in v['nachrechnung']:
            if wert(ausdr) != wert(soll): F(f'{k}: Nachrechnung {ausdr} = {wert(ausdr)} ≠ {soll}')
        y, o = a['y'], a['o']
        schluessel = set()
        for f in v['fehlbilder']:
            if y == 'zahl':
                if Fraction(str(f['antwort'])) == Fraction(str(o['wert'])): F(f'{k}: Fehlbild gleich Lösung')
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
        if quellen.count(alt_t) != 1: F(f'{k}: alter Text {quellen.count(alt_t)}× in den Aufgabenquellen (erwartet 1)')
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
        if quellen.count(alt_t) != 1: F(f'{k}: alter Text {quellen.count(alt_t)}× in den Aufgabenquellen (erwartet 1)')
        vr = v['vorrat']
        if vr['karte_vorher'] != vr['karte_nachher'] or vr['uebung_nachher'] < 6: F(f'{k}: Vorrat trägt das Sperren nicht: {vr}')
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


def main():
    vs = bauen()
    if '--woerter' in sys.argv:
        woerter(vs); return
    fehler = pruefen(vs)
    if fehler:
        print('\n'.join(fehler)); sys.exit(1)
    text = json.dumps(vs, ensure_ascii=False, indent=1) + '\n'
    ziel = HIER / 'vorschlag.json'
    if '--pruefen' in sys.argv:
        if not ziel.exists() or ziel.read_text(encoding='utf-8') != text: print('vorschlag.json nicht auf dem Stand'); sys.exit(1)
    else:
        ziel.write_text(text, encoding='utf-8')
    g = {x: sum(1 for v in vs['aufgaben'] + vs['nur_sperren'] if v['gruppe'] == x) for x in GRUPPEN}
    print(f'{len(vs["aufgaben"])} Paare und {len(vs["nur_sperren"])} nur-Sperren geprüft (Auftragspunkte {", ".join(f"{x}: {g[x]}" for x in GRUPPEN)}; Nachrechnung, genau eine wahre Option, '
          f'Fehlbilder, Typ/Stufe, R1/R2/H, Wörter, alter Text 1× / neue Frage 0× im Bestand, Vorrat alt = neu); '
          f'Kennnummern eingetragen: {sum(1 for v in vs["aufgaben"] + vs["nur_sperren"] if v["ersetzt"]["live"]["id"] is not None)} von '
          f'{len(vs["aufgaben"]) + len(vs["nur_sperren"])}')
    for v in vs['aufgaben']:
        print(f'  {v["kennung"]}  {v["thema"]} [{v["ersetzt"]["index_in_datei"]}]  {v["lernkarte"]:12} Vorrat alt {v["pool_alt"]:9} = neu {v["pool_neu"]}')
    for v in vs['nur_sperren']:
        vr = v['vorrat']
        print(f'  {v["kennung"]}  {v["thema"]} [{v["ersetzt"]["index_in_datei"]}]  {v["lernkarte"]:12} NUR SPERREN; Übungen {vr["uebung_vorher"]} -> {vr["uebung_nachher"]}, '
              f'Stufe 3 danach {vr["stufe3_nachher"]}, anwenden danach {vr["anwenden_nachher"]}, Typen danach {vr["typen_nachher"]}; Lernkarten-Regeln gleich')
    print('OK')


if __name__ == '__main__':
    main()
