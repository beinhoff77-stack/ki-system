#!/usr/bin/env python3
# Rueckwaerts-Suche: zu einer Wortform alle moeglichen Bestimmungen (Lemma, Kasus/Numerus/Genus bzw. Person/Numerus/Tempus ...),
# begrenzt auf Stoff bis zu einer angegebenen Lektion (Band 1, L1-L12). Nur Standardbibliothek, nur lesend.
#
# Aufruf:  python3 -I /home/claude/skripte/formen_b1/erkenne_form.py <Form> [--bis N] [--json] [--datei PFAD]
#   Beispiele:  erkenne_form.py dominae --bis 7      erkenne_form.py "domínae"  (Akzent wird ignoriert)
#               erkenne_form.py mercatores           (ohne Laengenzeichen: alle Schreibungen mit beliebiger Laenge)
#               erkenne_form.py ōrātōrēs             (mit Laengenzeichen: nur genau diese Laengen)
# Regeln: Enthaelt die Eingabe mindestens ein Laengen-/Kurzzeichen (ā ē ī ō ū, ă ĕ ...), wird genau (NFC) verglichen.
#         Enthaelt sie keines, wird ohne Laengenzeichen verglichen (alle Treffer, die nach Entfernen der Zeichen gleich sind).
#         Gross-/Kleinschreibung und Trennstriche der Eingabe werden ignoriert.
# Als Python-Funktion:  erkenne(eingabe, bis=12, daten=None) -> Liste von Treffern (dict).
import json, os, sys, unicodedata

PFAD = '/home/claude/latein/plan/formen_erzeugung/formen_L01-L12.json'
LAENGE = set('̄̆')   # kombinierendes Makron/Breve


def nfc(s):
    return unicodedata.normalize('NFC', s)


def ohne_laenge(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return unicodedata.normalize('NFC', s)


def hat_laengenzeichen(s):
    return any(c in LAENGE for c in unicodedata.normalize('NFD', s))


def norm_eingabe(s):
    return nfc(s.strip().replace('-', '')).casefold()


def laden(pfad=PFAD):
    with open(pfad, encoding='utf-8') as f:
        d = json.load(f)
    lem = {l['lemma_id']: l for l in d['lemmata']}
    exakt, lose = {}, {}
    for f in d['formen']:
        l = lem[f['lemma_id']]
        eff = min(f['ab_lektion'], f.get('ab_lektion_wortschatz', 99))
        eintrag = dict(lemma_id=f['lemma_id'], lemma=l['nennform'], wortart=l['wortart'], form=f['form'], segmentiert=f['segmentiert'],
                       bestimmung=f['bestimmung'], struktur=f['bestimmung_struktur'], ab_lektion=eff, ab_lektion_tabelle=f['ab_lektion'],
                       lemma_lektion=f['lemma_lektion'], herkunft=f['herkunft'], status=f['status'], art='form')
        if f.get('hinweis'):
            eintrag['hinweis'] = f['hinweis']
        k = nfc(f['form']).casefold()
        exakt.setdefault(k, []).append(eintrag)
        lose.setdefault(ohne_laenge(k), []).append(eintrag)
    # unveraenderliche Woerter und nur-Nennform-Lemmata (zur Vollstaendigkeit der Antwort)
    for u in d['unveraenderlich']:
        l = lem[u['lemma_id']]
        e = dict(lemma_id=u['lemma_id'], lemma=u['nennform'], wortart=u['wortart'], form=u['nennform'], segmentiert=u['nennform'],
                 bestimmung='unveränderlich', struktur={}, ab_lektion=l['lektion'], ab_lektion_tabelle=l['lektion'], lemma_lektion=l['lektion'],
                 herkunft='wortschatz', status='Nennform aus Wortschatz', art='unveraenderlich')
        for teil in set(u['nennform'].replace('(', ' ').replace(')', ' ').replace('/', ' ').split()):
            if teil.startswith('m.') or teil in ('Abl.', 'Akk.', 'Dat.', 'Inf.', 'und', 'nachgestellt', 'Adv.'):
                continue
            k = nfc(teil).casefold()
            exakt.setdefault(k, []).append(dict(e, form=teil))
            lose.setdefault(ohne_laenge(k), []).append(dict(e, form=teil))
    return dict(exakt=exakt, lose=lose, lemmata=lem, roh=d)


_CACHE = {}


def daten_laden(pfad=PFAD):
    if pfad not in _CACHE:
        _CACHE[pfad] = laden(pfad)
    return _CACHE[pfad]


def erkenne(eingabe, bis=12, daten=None, nur_formen=False):
    """Alle Bestimmungen zu einer Wortform. Rueckgabe: Liste von dicts (nach Lemma, dann Bestimmung sortiert).
    bis: nur Lemmata mit Wortschatz-Lektion <= bis und Formen, deren Formenlehre-Schritt (bzw. Wortschatz-Auftreten) <= bis."""
    d = daten or daten_laden()
    k = norm_eingabe(eingabe)
    treffer = d['exakt'].get(k, []) if hat_laengenzeichen(k) else d['lose'].get(ohne_laenge(k), [])
    out, gesehen = [], set()
    for t in treffer:
        if t['lemma_lektion'] > bis or t['ab_lektion'] > bis:
            continue
        if nur_formen and t['art'] != 'form':
            continue
        key = (t['lemma_id'], t['form'], t['bestimmung'])
        if key in gesehen:
            continue
        gesehen.add(key)
        out.append(t)
    out.sort(key=lambda t: (t['lemma_id'], t['bestimmung'], t['form']))
    return out


def ausgeben(eingabe, bis, treffer):
    mit = hat_laengenzeichen(norm_eingabe(eingabe))
    print('Eingabe: %s | Stoff bis L%d | Vergleich: %s' % (eingabe, bis, 'genau (mit Längenzeichen)' if mit else 'ohne Längenzeichen'))
    if not treffer:
        print('  keine Bestimmung gefunden (Form nicht erzeugt oder erst nach L%d eingeführt)' % bis)
        return
    for t in treffer:
        print('  %-14s %-22s %-34s [ab L%d, %s]%s' % (t['form'], t['lemma'] + ' (' + t['lemma_id'] + ')', t['bestimmung'], t['ab_lektion'], t['herkunft'],
                                                        ('  Hinweis: ' + t['hinweis']) if t.get('hinweis') else ''))
    print('  = %d Bestimmung(en), %d Lemma/Lemmata' % (len(treffer), len({t['lemma_id'] for t in treffer})))


def main(argv):
    bis, pfad, als_json, eing = 12, PFAD, False, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--bis':
            bis = int(argv[i + 1]); i += 2; continue
        if a == '--datei':
            pfad = argv[i + 1]; i += 2; continue
        if a == '--json':
            als_json = True; i += 1; continue
        eing.append(a); i += 1
    if not eing:
        print(__doc__); return 2
    d = daten_laden(pfad)
    for e in eing:
        t = erkenne(e, bis, d)
        if als_json:
            print(json.dumps(dict(eingabe=e, bis=bis, treffer=t), ensure_ascii=False))
        else:
            ausgeben(e, bis, t)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
