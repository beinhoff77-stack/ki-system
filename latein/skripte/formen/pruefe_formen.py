#!/usr/bin/env python3
# Aufruf: python3 -I /home/claude/skripte/formen/pruefe_formen.py
# Test 1: jede Formentabelle der Schritte L1-L3 (lernziele.json, Feld formen) wird zellenweise mit dem Generator
#         reproduziert (Musterwort -> Generator -> Zelle). Abweichungen einzeln.
# Test 2: Buchtabellen S.240/247/248 (band1_formen_buch_konsens.json), soweit bis L3 eingefuehrt.
# Test 3: jede Wortform im Wortschatz L1-L3 (Nennform, esse-Formen) muss in der erzeugten Menge sein.
# Ergebnis wird in formen_L01-L03.json unter "tests" und in testergebnis.json abgelegt.
import json, os, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import erzeuge_formen as E

nfc = E.nfc
AUS = E.AUS


def bau_muster(gen, art, nennform, genus=None):
    if art == 'n':
        res, info = gen.nomen(nennform, genus)
    else:
        res, info = gen.verb(nennform)
    assert res is not None, (nennform, info)
    return {f['kat']: f['seg'] for f in res}


# ---------------------------------------------------------------- Test 1
def test_tabellen(gen, schritte):
    M = {}   # Muster -> Segmente je Kategorie
    for nf, g in (('domina', 'f'), ('dominus', 'm'), ('negōtium', 'n'), ('verbum', 'n')):
        M[nf] = bau_muster(gen, 'n', nf, g)
    for nf in ('clāmāre', 'sedēre', 'audīre', 'cēnāre', 'monēre', 'vocāre'):
        M[nf] = bau_muster(gen, 'v', nf)
    # Tullius ist kein Lemma im Wortschatz L1-L3: Musterwort der Tabelle L2-G1F, Eingabe nur zum Test
    M['Tullius'] = bau_muster(gen, 'n', 'Tullius', 'm')

    erg = []   # je Tabelle: dict
    E_ = lambda sid, ti, **k: erg.append(dict(schritt=sid, tabelle=ti, **k))

    def S(*seg):   # Segmente -> 'a-b'
        return E.seg_str(list(seg))

    def stamm(seg):
        return seg[0] + '-'

    def ende(seg, i=-1):
        return '-' + seg[i]

    # Hilfe: Zeilen/Zellen als Soll lesen und Ist je Zelle liefern. Handler liefern Ist-Zellen (r,c)->Text und Skip-Zellen.
    def handler(sid, ti):
        if sid == 'G-B1-L01-G1F':
            nf = ['sedēre', 'clāmāre', 'sedēre'][ti]
            s = M[nf]['inf']
            return {(0, 0): stamm(s), (0, 1): ende(s)}, 'Bausteine/Infinitiv ' + nf, {(1, 0): 'dt', (1, 1): 'dt'}
        if sid == 'G-B1-L01-G2F':
            if ti == 0:
                s = M['domina']['nom_sg']
                return {(0, 0): stamm(s), (0, 1): ende(s)}, 'domina', {(1, 0): 'dt', (1, 1): 'leer'}
            ist = {}
            for r, nf, g in ((0, 'domina', 'f'), (1, 'dominus', 'm'), (2, 'negōtium', 'n')):
                ist[(r, 1)] = seg_s(M[nf]['nom_sg'])
                ist[(r, 3)] = g
            skip = {(r, c): 'dt/Etikett' for r in range(3) for c in (0, 2)}
            return ist, 'domina, dominus, negōtium (Nom. Sg., Genus)', skip
        if sid == 'G-B1-L01-G3Fa':
            if ti in (0, 1):
                nf = 'clāmāre' if ti == 0 else 'sedēre'
                return {(0, 1): seg_s(M[nf]['p3_sg']), (0, 2): seg_s(M[nf]['p3_pl'])}, nf, {(0, 0): 'Etikett'}
            nf = 'clāmāre'
            if ti == 2:
                s = M[nf]['p3_sg']
                return {(0, 0): stamm(s), (0, 1): ende(s)}, nf, {(1, 0): 'leer', (1, 1): 'dt'}
            s = M[nf]['p3_pl']
            return {(0, 0): stamm(s), (0, 1): ende(s)}, nf, {(1, 0): 'leer', (1, 1): 'dt'}
        if sid == 'G-B1-L01-G3Fb':
            return None, None, None   # esse: Tabelle selbst ist die Quelle (Test 3: est/sunt aus Tabelle gelesen und gegen Wortschatz geprueft)
        if sid == 'G-B1-L01-G4F':
            if ti == 0:
                return {(0, 0): '-' + E.KASUS_ENDUNG['a']['nom_pl'], (0, 1): '-' + E.KASUS_ENDUNG['o_m']['nom_pl'], (0, 2): '-' + E.KASUS_ENDUNG['o_n']['nom_pl']}, 'Endungstabelle', {}
            nf = ['domina', 'dominus', 'negōtium'][ti - 1]
            return {(0, 1): seg_s(M[nf]['nom_sg']), (0, 3): seg_s(M[nf]['nom_pl'])}, nf, {(0, 0): 'Etikett', (0, 2): 'dt', (0, 4): 'dt'}
        if sid == 'G-B1-L02-G1F':
            return {(0, 0): seg_s(M['dominus']['nom_sg']), (0, 1): seg_s(M['dominus']['vok_sg']),
                    (1, 0): seg_s(M['Tullius']['nom_sg']), (1, 1): seg_s(M['Tullius']['vok_sg'])}, 'dominus, Tullius (Eingabe nur zum Test)', {}
        if sid == 'G-B1-L02-G2F':
            sg, pl = M['cēnāre']['imp_sg'], M['cēnāre']['imp_pl']
            return {(0, 0): stamm(pl), (0, 1): '– (keine Endung)' if len(sg) == 1 else '??', (0, 2): ende(pl)}, 'cēnāre', {}
        if sid == 'G-B1-L02-G3F':
            if ti == 0:
                s = M['audīre']['p3_sg']
                return {(0, 0): stamm(s), (0, 1): ende(s)}, 'audīre', {(1, 0): 'leer', (1, 1): 'dt'}
            if ti == 1:
                s = M['audīre']['p3_pl']
                return {(0, 0): stamm(s), (0, 1): '-' + s[1] + '-', (0, 2): ende(s)}, 'audīre', {(1, 0): 'leer', (1, 1): 'leer', (1, 2): 'dt'}
            return {(0, 1): seg_s(M['audīre']['p3_sg']), (0, 2): seg_s(M['audīre']['p3_pl'])}, 'audīre', {(0, 0): 'Etikett'}
        if sid == 'G-B1-L03-G1F':
            if ti == 0:
                m = M['monēre']
                ist = {}
                for r, (a, b) in enumerate((('p1_sg', 'p1_pl'), ('p2_sg', 'p2_pl'), ('p3_sg', 'p3_pl'))):
                    ist[(r, 1)] = seg_s(m[a]); ist[(r, 3)] = seg_s(m[b])
                skip = {(r, c): 'dt/Etikett' for r in range(3) for c in (0, 2, 4)}
                return ist, 'monēre', skip
            if ti in (1, 2):
                nf = 'audīre' if ti == 1 else 'vocāre'
                m = M[nf]
                ist = {}
                for r, (a, b) in enumerate((('p1_sg', 'p1_pl'), ('p2_sg', 'p2_pl'), ('p3_sg', 'p3_pl'))):
                    ist[(r, 1)] = seg_s(m[a]); ist[(r, 2)] = seg_s(m[b])
                return ist, nf, {(r, 0): 'Etikett' for r in range(3)}
            m = M['monēre']
            e = lambda k: '-' + m[k][-1]
            return {(0, 0): stamm(m['p2_sg']),
                    (0, 1): '%s (1. P.), %s (2. P.)' % (e('p1_sg'), e('p2_sg')),
                    (0, 2): '%s (1. P.), %s (2. P.)' % (e('p1_pl'), e('p2_pl'))}, 'monēre', {}
        if sid == 'G-B1-L03-G2F':
            if ti == 0:
                K = E.KASUS_ENDUNG
                return {(0, 1): '-' + K['a']['akk_sg'], (0, 2): '-' + K['o_m']['akk_sg'], (0, 3): '-' + K['o_n']['akk_sg'],
                        (1, 1): '-' + K['a']['akk_pl'], (1, 2): '-' + K['o_m']['akk_pl'], (1, 3): '-' + K['o_n']['akk_pl']}, 'Endungstabelle', {(0, 0): 'Etikett', (1, 0): 'Etikett'}
            nf = ['domina', 'dominus', 'verbum'][ti - 1]
            m = M[nf]
            return {(0, 1): seg_s(m['nom_sg']), (0, 2): seg_s(m['nom_pl']), (1, 1): seg_s(m['akk_sg']), (1, 2): seg_s(m['akk_pl'])}, nf, {(0, 0): 'Etikett', (1, 0): 'Etikett'}
        return None, None, None

    def seg_s(seg):
        return E.seg_str(seg)

    abw = []
    zellen_ok = zellen_falsch = zellen_skip = zellen_ungedeckt = 0
    tabellen_ok = tabellen_gesamt = 0
    ohne_handler = []
    for sid, st in sorted(schritte.items()):
        if st['band'] != 1 or st['lektion'] > E.MAXL:
            continue
        for ti, t in enumerate(st.get('formen') or []):
            tabellen_gesamt += 1
            ist, muster, skip = handler(sid, ti)
            if ist is None:
                ohne_handler.append((sid, ti, t['titel']))
                continue
            ok = True
            alle = {(r, c) for r, z in enumerate(t['zeilen']) for c, _ in enumerate(z)}
            for (r, c), v in sorted(ist.items()):
                soll = t['zeilen'][r][c]
                if nfc(soll) == nfc(v):
                    zellen_ok += 1
                else:
                    zellen_falsch += 1; ok = False
                    abw.append(dict(schritt=sid, tabelle=t['titel'], zelle=[r, c], soll=soll, ist=v, muster=muster))
            skips = set(skip)
            zellen_skip += len(skips & alle)
            ungedeckt = alle - set(ist) - skips
            if ungedeckt:
                zellen_ungedeckt += len(ungedeckt)
                ok = False
                abw.append(dict(schritt=sid, tabelle=t['titel'], zelle='ungeprueft', ungeprueft=sorted(ungedeckt)))
            if ok:
                tabellen_ok += 1
    return dict(tabellen_gesamt=tabellen_gesamt, tabellen_reproduziert=tabellen_ok, zellen_gleich=zellen_ok, zellen_abweichend=zellen_falsch,
                zellen_nicht_lateinisch_uebersprungen=zellen_skip, zellen_ungedeckt=zellen_ungedeckt,
                tabellen_ohne_generator_handler=ohne_handler, abweichungen=abw)


# ---------------------------------------------------------------- Test 2
def test_buch(gen):
    d = E.laden(E.ROOT + '/band1/formen/band1_formen_buch_konsens.json')
    tab = {(t['seite'], t['titel']): t for t in d['tabellen']}

    def zeile(t, bez):
        for z in t['zeilen']:
            if z['bezeichnung'] == bez:
                return {f['spalte']: f['wert'] for f in z['formen'] if 'spalte' in f}
        raise KeyError(bez)

    t240 = next(t for t in d['tabellen'] if t['seite'] == 240 and t['titel'].startswith('1 Substantive – a-Dekl.'))
    sp = t240['spalten']
    muster = {sp[0]: ('domina', 'f'), sp[1]: ('dominus', 'm'), sp[2]: ('verbum', 'n')}
    kat_zeile = {'nom_sg': 'Nom. Sg.', 'akk_sg': 'Akk. Sg.', 'nom_pl': 'Nom. Pl.', 'akk_pl': 'Akk. Pl.'}
    ok = n = 0; abw = []
    for spalte, (nf, g) in muster.items():
        res, _ = gen.nomen(nf, g)
        gm = {f['kat']: E.seg_str(f['seg']) for f in res}
        for kat, bez in kat_zeile.items():
            soll = zeile(t240, bez)[spalte]
            n += 1
            if nfc(soll) == nfc(gm[kat]):
                ok += 1
            else:
                abw.append(dict(tabelle='S.240', muster=nf, kat=kat, soll=soll, ist=gm[kat]))
    t247 = next(t for t in d['tabellen'] if t['seite'] == 247)
    vmap = {'a-Konj.': 'vocāre', 'e-Konj.': 'monēre', 'i-Konj.': 'audīre'}
    zl = {'p1_sg': 'Präs. / Perf. 1. Sg.', 'p2_sg': 'Präs. / Perf. 2. Sg.', 'p3_sg': 'Präs. / Perf. 3. Sg.',
          'p1_pl': 'Präs. / Perf. 1. Pl.', 'p2_pl': 'Präs. / Perf. 2. Pl.', 'p3_pl': 'Präs. / Perf. 3. Pl.'}
    for spalte, nf in vmap.items():
        res, _ = gen.verb(nf)
        gm = {f['kat']: E.seg_str(f['seg']) for f in res}
        vergleich = [(k, zeile(t247, b)[spalte]) for k, b in zl.items()]
        vergleich.append(('inf', zeile(t247, 'Inf.')[spalte]))
        vergleich.append(('imp_sg', zeile(t247, 'Imp. Sg.')[spalte].rstrip('!')))
        vergleich.append(('imp_pl', zeile(t247, 'Imp. Pl.')[spalte].rstrip('!')))
        for kat, soll in vergleich:
            n += 1
            if nfc(soll) == nfc(gm[kat]):
                ok += 1
            else:
                abw.append(dict(tabelle='S.247', muster=nf, kat=kat, soll=soll, ist=gm[kat]))
    # esse 3. Pers. (S.248) gegen L1-G3Fb-Tabelle
    t248 = next(t for t in d['tabellen'] if t['seite'] == 248 and t['titel'].startswith('9.2.1'))
    s = zeile(t248, 'Präs. / Perf. 3. Sg.')[t248['spalten'][0]]
    p = zeile(t248, 'Präs. / Perf. 3. Pl.')[t248['spalten'][0]]
    est = gen_esse()
    for soll, ist, kat in ((s, est['p3_sg'], 'p3_sg'), (p, est['p3_pl'], 'p3_pl')):
        n += 1
        if nfc(soll) == nfc(ist):
            ok += 1
        else:
            abw.append(dict(tabelle='S.248', muster='esse', kat=kat, soll=soll, ist=ist))
    return dict(zellen_verglichen=n, gleich=ok, abweichend=len(abw), abweichungen=abw)


def gen_esse():
    schritte, _, _, _ = E.bestand_lesen()
    return E.esse_aus_tabelle(schritte)


# ---------------------------------------------------------------- Test 3
def test_wortschatz(b):
    menge = {(f['lemma_id'], nfc(f['form'])) for f in b['formen']}
    menge_formen = {nfc(f['form']) for f in b['formen']}
    fehl, geprueft, ausnahmen = [], 0, []
    nicht_ids = {n['lemma_id'] for n in b['nicht']}
    unv_ids = {n['lemma_id'] for n in b['unveraend']}
    for w in b['W']:
        if w['band'] != 1 or w['lektion'] > E.MAXL or w['art'] != 'lernwort' or not w.get('lemma_id'):
            continue
        lid = w['lemma_id']
        nenn, _ = E.nennform_und_genus(w)
        if lid in unv_ids:
            continue   # keine Beugung
        if lid in nicht_ids:
            ausnahmen.append(dict(lemma_id=lid, nennform=nenn, grund='nicht erzeugbar (siehe Liste)'))
            continue
        # Verben/Substantive/esse: Nennform muss in der Menge sein
        geprueft += 1
        if (lid, nfc(nenn)) not in menge:
            fehl.append(dict(wort_id=w['id'], lemma_id=lid, nennform=nenn))
    return dict(nennformen_geprueft=geprueft, fehlend=len(fehl), fehlende=fehl, ausgenommen=ausnahmen)


def main():
    b = E.bauen()
    t1 = test_tabellen(b['gen'], b['schritte'])
    t2 = test_buch(b['gen'])
    t3 = test_wortschatz(b)
    tests = dict(
        hinweis='Alle erzeugten Formen: ' + E.STATUS + '.',
        test1_lernziele_tabellen=t1, test2_buchtabellen=t2, test3_wortschatz=t3)
    pfad = AUS + '/formen_L01-L03.json'
    d = E.laden(pfad)
    d['tests'] = tests
    with open(pfad, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    with open(AUS + '/testergebnis.json', 'w', encoding='utf-8') as f:
        json.dump(tests, f, ensure_ascii=False, indent=1)
    print('TEST 1 Tabellen aus lernziele (L1-L3): %d von %d reproduziert; Zellen gleich %d, abweichend %d, ungedeckt %d, nicht-lateinisch uebersprungen %d; ohne Handler: %s' % (
        t1['tabellen_reproduziert'], t1['tabellen_gesamt'], t1['zellen_gleich'], t1['zellen_abweichend'], t1['zellen_ungedeckt'],
        t1['zellen_nicht_lateinisch_uebersprungen'], t1['tabellen_ohne_generator_handler']))
    for a in t1['abweichungen']:
        print('   ABW', a)
    print('TEST 2 Buchtabellen S.240/247/248: %d von %d Zellen gleich' % (t2['gleich'], t2['zellen_verglichen']))
    for a in t2['abweichungen']:
        print('   ABW', a)
    print('TEST 3 Wortschatz: %d Nennformen geprueft, fehlend %d, ausgenommen %d' % (t3['nennformen_geprueft'], t3['fehlend'], len(t3['ausgenommen'])))
    for a in t3['fehlende']:
        print('   FEHLT', a)


if __name__ == '__main__':
    main()
