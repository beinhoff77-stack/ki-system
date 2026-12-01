#!/usr/bin/env python3
"""Kennzahlen der Aufgabenprüfung je Thema (Werkstatt 1295/1297). Liest Register, Technikprüfung und Prüfstand; ändert nichts.

Aufruf:  python3 -I tools/aufgaben_kennzahlen.py                       -> Tabelle je Thema (Markdown nach stdout)
         python3 -I tools/aufgaben_kennzahlen.py --schreiben           -> dazu inhalte/aufgabenpruefung/kennzahlen.md
         python3 -I tools/aufgaben_kennzahlen.py --sperren LISTE.txt   -> „Was wäre, wenn diese Aufgaben gesperrt würden?“ (ein Schlüssel je Zeile,
                                                                          # = Kommentar): Etappen vorher/nachher, jede Etappe, die unvollständig würde
         --sperren-technik                                             -> wie --sperren mit allen Aufgaben, die die Technikprüfung als FEHLER meldet
         --modus verstehen                                             -> Auswählbarkeit im Verstehens-Modus (vtest-Aufgaben zählen, die von ihnen
                                                                          ersetzte alte Test-Aufgabe nicht); Vorgabe: bisheriger Modus
         --json                                                        -> Kennzahlen als JSON statt Markdown

Begriffe
  auswählbar   Mit Live-Stand (freigabe-stand.json): live „aktiv“ (mindestens eine passende Live-Zeile freigegeben); gesperrt, fehlt, unbekannt
               zählen nicht (Zahlen stehen im Kopf). Ohne Live-Stand: Aufgabe, die die App für ihre Rolle (Pool) ziehen kann: freigabe laut Register „ja“ (im Verstehens-Modus auch „verstehensmodus“,
               ohne die ersetzte alte Test-Aufgabe), nicht in der Sperrliste. Pools: uebung, test, korrektur, sicherung, bonus, expedition.
  geprüft      je Prüfart:
               technik       die Technikprüfung lief über die Aufgabe (immer alle) und meldet keinen FEHLER (Lesefälle zählen nicht dagegen);
               kinderansicht Prüfstand-Eintrag pruefart kinderansicht mit Ergebnis ok oder mangel (nicht kritisch) auf den AKTUELLEN Hash;
                             „einzeln“ = selbst gelesen, sonst auch „über Vorlage abgedeckt“ (abdeckung vorlage: Geschwister einer gelesenen
                             Vorlage, nur Zahlen anders) – beide Zahlen werden getrennt ausgewiesen;
               blindloesung  dito pruefart blindloesung.
  offen kritisch  Prüfstand: ergebnis fehler, schwere kritisch, bestaetigt true, und danach (Datum, dann Dateireihenfolge) kein „behoben“ für
               diese Aufgabe. Daneben gezählt: kritische Befunde der Leser (unbestätigt, aktueller Hash) und Aufgaben mit maschinell
               sicherem FEHLER der Technikprüfung (unbestätigt). Nur bestätigte Fehler sperren in (3).
  Etappe vollständig  (Etappe = Lernkarte eines Themas; alle Etappen aus inhalte/themen/*.json inhalt.etappen)
               Übung: mindestens 6 zählende (zaehlt ≠ „nein“) auswählbare Übungen ohne offenen kritischen Fehler, darunter mindestens 2 verschiedene
               Aufgabentypen (Feld g; Aufgaben ohne g zählen als Aufgabe, nicht als Typ), und – wenn die Etappe überhaupt Übungen der Stufe 3 hat –
               mindestens eine davon; dazu je mindestens eine auswählbare Test-, Korrektur- und Sicherungs-Aufgabe ohne offenen kritischen Fehler.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import aufgaben_register as AR  # noqa: E402

POOLS = ('uebung', 'test', 'korrektur', 'sicherung', 'bonus', 'expedition')
PRUEFARTEN = ('technik', 'kinderansicht', 'blindloesung')
AUS = WURZEL / 'inhalte/aufgabenpruefung/kennzahlen.md'
MIN_UEBUNG, MIN_TYPEN = 6, 2


def basis(t):
    return re.sub(r'_teil\d+$', '', t or '')


def etappen_alle():
    out = []
    for p in sorted((WURZEL / 'inhalte/themen').glob('*.json')):
        d = json.loads(p.read_text(encoding='utf-8'))
        out += [(d['thema_schluessel'], e['lernziel']) for e in d['inhalt']['etappen']]
    return out


def technik_fehler(zeilen=None, datei=None):
    """Schlüssel mit FEHLER der Technikprüfung: aus der erzeugten technik.jsonl, sonst frisch gerechnet."""
    datei = Path(datei or WURZEL / 'inhalte/aufgabenpruefung/erzeugt/technik.jsonl')
    if datei.exists():
        tr = [json.loads(t) for t in datei.read_text(encoding='utf-8').splitlines() if t.strip()]
    else:
        import aufgaben_technik as T
        tr, _ = T.pruefe(zeilen if zeilen is not None else AR.lade(mit_aufgabe=True))
    return {t['schluessel'] for t in tr if t['art'] == 'FEHLER'}


def pruefstand_auswerten(zeilen, eintraege):
    """-> (geprueft: {pruefart: set(schluessel)}, offen_kritisch: set(schluessel))"""
    h = {z['schluessel']: z['hash'] for z in zeilen}
    geprueft = defaultdict(set)
    folge = sorted(enumerate(eintraege), key=lambda ie: (ie[1].get('datum') or '', ie[0]))
    offen = {}
    for _, e in folge:
        s = e['schluessel']
        if e['ergebnis'] == 'behoben': offen.pop(s, None); continue
        if e['ergebnis'] == 'fehler' and e.get('schwere') == 'kritisch' and e.get('bestaetigt'): offen[s] = e
        if e['pruefart'] in ('kinderansicht', 'blindloesung') and h.get(s) == e['hash'] and (
                e['ergebnis'] == 'ok' or (e['ergebnis'] == 'mangel' and e.get('schwere') != 'kritisch')):
            geprueft[e['pruefart']].add(s)
            if e.get('abdeckung', 'einzeln') == 'einzeln': geprueft[e['pruefart'] + '_einzeln'].add(s)
    return geprueft, set(offen)


def kritisch_unbestaetigt(zeilen, eintraege):
    """Aufgaben mit kritischem Befund (fehler + kritisch) auf den aktuellen Hash, nicht bestätigt und nicht behoben."""
    h = {z['schluessel']: z['hash'] for z in zeilen}
    offen = {}
    for _, e in sorted(enumerate(eintraege), key=lambda ie: (ie[1].get('datum') or '', ie[0])):
        if e['ergebnis'] == 'behoben': offen.pop(e['schluessel'], None)
        elif e['ergebnis'] == 'fehler' and e.get('schwere') == 'kritisch' and not e.get('bestaetigt') and h.get(e['schluessel']) == e['hash']:
            offen[e['schluessel']] = e
    return set(offen)


def auswaehlbar(zeilen, modus='bisher', live=None):
    """live: schluessel -> Live-Stand (aktiv/gesperrt/fehlt/unbekannt) aus freigabe-stand.json; dann zählt nur „aktiv“ statt der Freigabe laut Datei
    (vtest weiter nur im Verstehens-Modus)."""
    frei = {'ja', 'verstehensmodus'} if modus == 'verstehen' else {'ja'}
    if live:
        frei_ok = lambda z: live.get(z['schluessel'], 'aktiv') == 'aktiv' and (modus == 'verstehen' or z['quelle'] != 'vtest')
    else:
        frei_ok = lambda z: z['freigabe'] in frei
    raus = set()
    if modus == 'verstehen':      # die neue Verstehens-Test-Aufgabe ersetzt die alte Test-Aufgabe ihres Lernziels
        ersetzt = {(basis(z['thema']), z['lernziel']) for z in zeilen if z['quelle'] == 'vtest' and z['ersetzt_test']}
        raus = {z['schluessel'] for z in zeilen if z['pool'] == 'test' and z['quelle'] != 'vtest' and (basis(z['thema']), z['lernziel']) in ersetzt}
    return {z['schluessel'] for z in zeilen if frei_ok(z) and z['schluessel'] not in raus}


def etappen_stand(zeilen, nutzbar):
    """-> {(thema, lernziel): (vollständig, Grund)} über alle Etappen der Themen."""
    je = defaultdict(list)
    for z in zeilen:
        if z['pool'] != 'expedition': je[(basis(z['thema']), z['lernziel'])].append(z)
    out = {}
    for et in etappen_alle():
        xs = je.get(et, [])
        ue_alle = [z for z in xs if z['pool'] == 'uebung']
        ue = [z for z in ue_alle if z['schluessel'] in nutzbar and z['zaehlt'] != 'nein']
        typen = {z['typ'] for z in ue if z['typ']}
        gruende = []
        if len(ue) < MIN_UEBUNG: gruende.append(f'{len(ue)} zählende Übungen')
        if len(typen) < MIN_TYPEN: gruende.append(f'{len(typen)} Typ(en)')
        if any(z['stufe'] == 3 for z in ue_alle) and not any(z['stufe'] == 3 for z in ue): gruende.append('keine Stufe 3')
        for p in ('test', 'korrektur', 'sicherung'):
            if not any(z['pool'] == p and z['schluessel'] in nutzbar for z in xs): gruende.append(f'kein {p}')
        out[et] = (not gruende, ', '.join(gruende))
    return out


def kennzahlen(zeilen, eintraege, tfehler, sperre=frozenset(), modus='bisher', live=None):
    ausw = auswaehlbar(zeilen, modus, live) - set(sperre)
    geprueft, offen = pruefstand_auswerten(zeilen, eintraege)
    geprueft['technik'] = {z['schluessel'] for z in zeilen} - tfehler
    kunb = kritisch_unbestaetigt(zeilen, eintraege)
    nutzbar = ausw - offen
    et = etappen_stand(zeilen, nutzbar)
    je = defaultdict(lambda: {'pools': {p: {'auswaehlbar': 0, 'kinderansicht_einzeln': 0, **{a: 0 for a in PRUEFARTEN}} for p in POOLS},
                              'offen_kritisch': 0, 'kritisch_unbestaetigt': 0, 'technik_fehler': 0, 'etappen': 0, 'etappen_voll': 0, 'unvollstaendig': []})
    for z in zeilen:
        g = AR.gruppe(z) if z['quelle'] == 'expedition' else basis(z['thema'])
        k = je[g]
        if z['schluessel'] in offen: k['offen_kritisch'] += 1
        if z['schluessel'] in tfehler: k['technik_fehler'] += 1
        if z['schluessel'] in kunb: k['kritisch_unbestaetigt'] += 1
        if z['schluessel'] not in ausw or z['pool'] not in POOLS: continue
        p = k['pools'][z['pool']]
        p['auswaehlbar'] += 1
        for a in PRUEFARTEN + ('kinderansicht_einzeln',):
            if z['schluessel'] in geprueft[a]: p[a] += 1
    for (t, l), (voll, grund) in et.items():
        je[t]['etappen'] += 1
        if voll: je[t]['etappen_voll'] += 1
        else: je[t]['unvollstaendig'].append(f'{l} ({grund})')
    return dict(sorted(je.items())), et


def markdown(je, titel):
    L = [f'# {titel}', '', 'Erzeugt von `tools/aufgaben_kennzahlen.py` (Begriffe: Kopf des Skripts; Verfahren: `inhalte/plan/aufgabenpruefung-verfahren.md`).', '',
         '(1) geprüft/auswählbar je Prüfart über alle Pools (T = Technik ohne FEHLER, K = Kinderansicht gesamt, davon Ke = einzeln gelesen, '
         'der Rest über die gelesene Vorlage abgedeckt; B = Blindlösung); (2) offen kritisch bestätigt / kritisch laut Leser unbestätigt / maschinell sichere '
         'Technik-FEHLER; (3) Etappen vollständig / alle.', '',
         '| Thema | auswählbar | T | K | Ke | B | Übung T/K/B | Test T/K/B | kritisch best./unbest. | Technik-FEHLER | Etappen voll/alle |',
         '|---|---|---|---|---|---|---|---|---|---|---|']
    summe = Counter()
    for g, k in je.items():
        a = sum(p['auswaehlbar'] for p in k['pools'].values())
        s = {x: sum(p[x] for p in k['pools'].values()) for x in PRUEFARTEN + ('kinderansicht_einzeln',)}
        u, t = k['pools']['uebung'], k['pools']['test']
        L.append(f'| {g} | {a} | {s["technik"]} | {s["kinderansicht"]} | {s["kinderansicht_einzeln"]} | {s["blindloesung"]} | '
                 f'{u["technik"]}/{u["kinderansicht"]}/{u["blindloesung"]} von {u["auswaehlbar"]} '
                 f'| {t["technik"]}/{t["kinderansicht"]}/{t["blindloesung"]} von {t["auswaehlbar"]} | {k["offen_kritisch"]}/{k["kritisch_unbestaetigt"]} | {k["technik_fehler"]} | '
                 f'{k["etappen_voll"]}/{k["etappen"]} |')
        summe.update({'a': a, **s, 'ok': k['offen_kritisch'], 'ku': k['kritisch_unbestaetigt'], 'tf': k['technik_fehler'], 'ev': k['etappen_voll'], 'e': k['etappen']})
    L.append(f'| **Summe** | {summe["a"]} | {summe["technik"]} | {summe["kinderansicht"]} | {summe["kinderansicht_einzeln"]} | {summe["blindloesung"]} | | | '
             f'{summe["ok"]}/{summe["ku"]} | {summe["tf"]} | {summe["ev"]}/{summe["e"]} |')
    L += ['', '## Pools je Prüfart (alle Themen)', '', '| Pool | auswählbar | Technik | Kinderansicht gesamt | davon einzeln | Blindlösung |', '|---|---|---|---|---|---|']
    for p in POOLS:
        v = {x: sum(k['pools'][p][x] for k in je.values()) for x in ('auswaehlbar', 'kinderansicht_einzeln') + PRUEFARTEN}
        L.append(f'| {p} | {v["auswaehlbar"]} | {v["technik"]} | {v["kinderansicht"]} | {v["kinderansicht_einzeln"]} | {v["blindloesung"]} |')
    L += ['', '## Unvollständige Etappen', '']
    for g, k in je.items():
        if k['unvollstaendig']: L.append(f'- {g}: ' + '; '.join(k['unvollstaendig']))
    return '\n'.join(L) + '\n'


def was_waere(zeilen, eintraege, tfehler, sperre, modus, live=None):
    _, vor = kennzahlen(zeilen, eintraege, tfehler, frozenset(), modus, live)
    _, nach = kennzahlen(zeilen, eintraege, tfehler, frozenset(sperre), modus, live)
    kippt = [(et, nach[et][1]) for et in vor if vor[et][0] and not nach[et][0]]
    L = [f'# Was wäre, wenn {len(sperre)} Aufgaben gesperrt würden', '',
         f'Etappen vollständig vorher: {sum(v for v, _ in vor.values())} von {len(vor)}; nachher: {sum(v for v, _ in nach.values())} von {len(nach)}; '
         f'es kippen {len(kippt)}.', '']
    je = Counter(z['pool'] for z in zeilen if z['schluessel'] in sperre)
    L.append('Gesperrt je Pool: ' + ', '.join(f'{p} {n}' for p, n in sorted(je.items())))
    if kippt:
        L += ['', '| Thema | Etappe | Grund danach |', '|---|---|---|'] + [f'| {t} | {l} | {g} |' for (t, l), g in sorted(kippt)]
    return '\n'.join(L) + '\n', kippt


def main(argv):
    zeilen = AR.lade(mit_aufgabe=False)
    eintraege = AR.pruefstand_lesen()
    modus = argv[argv.index('--modus') + 1] if '--modus' in argv else 'bisher'
    tfehler = technik_fehler() & {z['schluessel'] for z in zeilen}
    live = AR.live_stand(zeilen)
    lz = Counter(live.values())
    hinweis_live = (f'Live-Stand: {dict(sorted(lz.items()))} (inhalte/aufgabenpruefung/freigabe-stand.json) – auswählbar = live aktiv'
                    if live else 'Live-Stand fehlt: auswählbar = Freigabe laut Datei')     # Meldungen ohne Aufgabe (z. B. Kopf einer Expedition) zählen hier nicht
    if '--sperren' in argv or '--sperren-technik' in argv:
        if '--sperren-technik' in argv: sperre = set(tfehler)
        else:
            sperre = {t.strip() for t in Path(argv[argv.index('--sperren') + 1]).read_text(encoding='utf-8').splitlines()
                      if t.strip() and not t.strip().startswith('#')}     # Schlüssel enthalten „#“: Kommentar nur am Zeilenanfang
        bekannt = {z['schluessel'] for z in zeilen}
        fremd = sorted(sperre - bekannt)
        if fremd: raise SystemExit(f'nicht im Register: {fremd[:10]}')
        text, _ = was_waere(zeilen, eintraege, tfehler, sperre, modus, live)
        print(text); return 0
    je, _ = kennzahlen(zeilen, eintraege, tfehler, frozenset(), modus, live)
    if '--json' in argv: print(json.dumps(je, ensure_ascii=False, indent=1)); return 0
    text = markdown(je, f'Kennzahlen der Aufgabenprüfung je Thema (Modus {modus})').replace('\n\n', '\n\n' + hinweis_live + '\n\n', 1)
    print(text)
    if '--schreiben' in argv: AUS.write_text(text, encoding='utf-8')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
