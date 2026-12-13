#!/usr/bin/env python3
# Aufruf: python3 -I /home/claude/skripte/formen_b1/pruefe_erkenne.py   (nach pruefe_formen.py)
# Test der Rueckwaerts-Suche (erkenne_form.py):
#  1. 30 zufaellige erzeugte Formen hin und zurueck (Seed fest): mit Laengenzeichen, ohne Laengenzeichen, mit Lektionsgrenze genau an der Form
#     und eine Lektion darunter (darf nicht mehr gefunden werden).
#  2. Vollstaendiger Hin-und-Rueck-Lauf ueber alle erzeugten Formen (Zusatz).
#  3. Mehrdeutigkeit: wie viele Schreibungen haben 1, 2, 3, mehr Bestimmungen (mit und ohne Laengenzeichen), fuer Stoff bis L3/L6/L9/L12.
# Ergebnis wird in testergebnis_L01-L12.json unter "f_rueckwaerts_suche" abgelegt.
import json, os, random, sys, unicodedata
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import erkenne_form as R

AUS = '/home/claude/latein/plan/formen_erzeugung'
SEED = 20261214


def hin_zurueck(d, f):
    """Gibt (ok_mit, ok_ohne, ok_grenze, ok_unter) fuer eine erzeugte Form zurueck."""
    eff = min(f['ab_lektion'], f.get('ab_lektion_wortschatz', 99))
    grenze = max(eff, f['lemma_lektion'])

    def hat(treffer):
        return any(t['lemma_id'] == f['lemma_id'] and t['bestimmung'] == f['bestimmung'] and t['form'] == f['form'] for t in treffer)
    ok_mit = hat(R.erkenne(f['form'], 12, d))
    ok_ohne = hat(R.erkenne(R.ohne_laenge(f['form']), 12, d))
    ok_grenze = hat(R.erkenne(f['form'], grenze, d)) and hat(R.erkenne(R.ohne_laenge(f['form']), grenze, d))
    ok_unter = (not hat(R.erkenne(f['form'], grenze - 1, d))) if grenze > 1 else True
    return ok_mit, ok_ohne, ok_grenze, ok_unter, grenze


def zaehle(d, bis):
    """Mehrdeutigkeit je Schreibung bei Stoff bis `bis`; nur erzeugte Formen (keine unveraenderlichen)."""
    mit, ohne = {}, {}
    for k, ts in d['exakt'].items():
        for t in ts:
            if t['art'] != 'form' or t['lemma_lektion'] > bis or t['ab_lektion'] > bis:
                continue
            mit.setdefault(k, set()).add((t['lemma_id'], t['bestimmung']))
    for k, ts in d['lose'].items():
        for t in ts:
            if t['art'] != 'form' or t['lemma_lektion'] > bis or t['ab_lektion'] > bis:
                continue
            ohne.setdefault(k, set()).add((t['lemma_id'], t['bestimmung']))

    def verteilung(m):
        c = Counter()
        for v in m.values():
            n = len(v)
            c['1' if n == 1 else '2' if n == 2 else '3' if n == 3 else '4 und mehr'] += 1
        lemmata = Counter()
        for v in m.values():
            lemmata['1 Lemma' if len({x[0] for x in v}) == 1 else '2 Lemmata' if len({x[0] for x in v}) == 2 else '3 und mehr Lemmata'] += 1
        return dict(schreibungen=len(m), bestimmungen_je_schreibung={k: c.get(k, 0) for k in ('1', '2', '3', '4 und mehr')},
                    mehrdeutig_gesamt=sum(v for k, v in c.items() if k != '1'),
                    lemmata_je_schreibung=dict(lemmata), maximum=max((len(v) for v in m.values()), default=0))
    return dict(mit_laengenzeichen=verteilung(mit), ohne_laengenzeichen=verteilung(ohne),
                beispiele_maximum_mit=sorted(((len(v), k) for k, v in mit.items()), reverse=True)[:6],
                beispiele_maximum_ohne=sorted(((len(v), k) for k, v in ohne.items()), reverse=True)[:6])


def main():
    d = R.laden()
    formen = d['roh']['formen']
    rnd = random.Random(SEED)
    stichprobe = rnd.sample(formen, 30)
    zeilen, fehl = [], []
    for f in stichprobe:
        a, b, c, e, g = hin_zurueck(d, f)
        zeilen.append(dict(form=f['form'], lemma_id=f['lemma_id'], bestimmung=f['bestimmung'], grenze_lektion=g, mit_laenge=a, ohne_laenge=b,
                           mit_lektionsgrenze=c, eine_lektion_darunter_nicht_mehr_gefunden=e,
                           anzahl_bestimmungen_mit=len(R.erkenne(f['form'], 12, d, True)), anzahl_bestimmungen_ohne=len(R.erkenne(R.ohne_laenge(f['form']), 12, d, True))))
        if not (a and b and c and e):
            fehl.append(zeilen[-1])
    # alle Formen
    alle = Counter()
    alle_fehl = []
    for f in formen:
        a, b, c, e, g = hin_zurueck(d, f)
        alle['gesamt'] += 1
        alle['mit_laenge_ok'] += a; alle['ohne_laenge_ok'] += b; alle['grenze_ok'] += c; alle['darunter_nicht_gefunden_ok'] += e
        if not (a and b and c and e):
            alle_fehl.append(dict(form=f['form'], lemma_id=f['lemma_id'], bestimmung=f['bestimmung'], a=a, b=b, c=c, e=e))
    mehr = {('L%d' % m): zaehle(d, m) for m in (3, 6, 9, 12)}
    # Eingabe mit Akzent/Grossschreibung
    zusatz = {}
    zusatz['Grossbuchstabe_Trennstrich'] = [t['bestimmung'] for t in R.erkenne('Domin-ae', 12, d)]
    ergebnis = dict(seed=SEED, stichprobe_30=zeilen, stichprobe_fehler=fehl, stichprobe_ok=(30 - len(fehl)),
                    alle_formen=dict(alle), alle_formen_fehler=alle_fehl[:20], mehrdeutigkeit=mehr, zusatz=zusatz)
    pfad = AUS + '/testergebnis_L01-L12.json'
    t = json.load(open(pfad, encoding='utf-8')) if os.path.exists(pfad) else {}
    t['f_rueckwaerts_suche'] = ergebnis
    with open(pfad, 'w', encoding='utf-8') as fh:
        json.dump(t, fh, ensure_ascii=False, indent=1)
    print('Stichprobe 30: %d ok, %d Fehler' % (30 - len(fehl), len(fehl)))
    for z in zeilen:
        print('  %-14s %-18s %-22s Grenze L%-2d mit %s ohne %s grenze %s darunter %s | #Best. mit %d ohne %d' % (
            z['form'], z['lemma_id'], z['bestimmung'], z['grenze_lektion'], z['mit_laenge'], z['ohne_laenge'], z['mit_lektionsgrenze'],
            z['eine_lektion_darunter_nicht_mehr_gefunden'], z['anzahl_bestimmungen_mit'], z['anzahl_bestimmungen_ohne']))
    print('Alle Formen:', dict(alle), 'Fehler:', len(alle_fehl))
    for k, v in mehr.items():
        print(k, 'mit Länge:', v['mit_laengenzeichen'], '| ohne Länge:', v['ohne_laengenzeichen'])
    print('Max (L12) mit:', mehr['L12']['beispiele_maximum_mit'])
    print('Max (L12) ohne:', mehr['L12']['beispiele_maximum_ohne'])
    print('Zusatz', zusatz)


if __name__ == '__main__':
    main()
