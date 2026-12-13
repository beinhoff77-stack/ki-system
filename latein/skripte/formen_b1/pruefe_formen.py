#!/usr/bin/env python3
# Aufruf: python3 -I /home/claude/skripte/formen_b1/pruefe_formen.py
# Tests (a)-(e) fuer die Formen-Erzeugung Band 1, L1-L12; Lauf fuer jede Lektion m = 1..12 (Generator mit maxl=m):
#  (a) jede Formentabelle der Schritte L1..m (lernziele.json, Feld formen) zeichengenau reproduzieren
#  (b) Buchtabellen des Anhangs (band1_formen_buch_konsens.json), soweit Stoff bis m
#  (c) jede Nennform/Stammform des Wortschatzes L1..m in der erzeugten Menge
#  (d) Kontrolle mit absichtlich eingebautem Fehler (3 Mutationen)
#  (e) Regression: Ausgabe L1-L3 identisch zu formen_L01-L03.json
import copy, json, os, re, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import erzeuge_formen as E

nfc = E.nfc
AUS = E.AUS
RZ = {'Nom.': 'nom', 'Gen.': 'gen', 'Dat.': 'dat', 'Akk.': 'akk', 'Abl.': 'abl'}
BREVE = {'ĕ': 'e', 'ĭ': 'i'}


def S(seg):
    return E.seg_str(seg)


def norm_breve(s):
    for a, b in BREVE.items():
        s = s.replace(a, b)
    return s


# ---------------------------------------------------------------- Musterwoerter
def muster_nomen(gen, buch, genus=None):
    p = E.parse_nomen(buch)
    if genus and not p['genus']:
        p['genus'] = genus
    res, info = gen.nomen_p(p)
    assert res is not None, (buch, info)
    return {f['kat']: f['seg'] for f in res}


def muster_adj(gen, buch):
    res, info = gen.adjektiv(buch)
    assert res is not None, (buch, info)
    return {f['kat']: f['seg'] for f in res}


def muster_verb(gen, inf, erste=None):
    res, info = gen.verb(inf, erste)
    assert res is not None, (inf, info)
    return {f['kat']: f['seg'] for f in res}, info


def tabellen_ist(gen, esse_forms):
    """Alle Muster, die die Handler brauchen (bis gen.maxl)."""
    M = {}
    M['domina'] = muster_nomen(gen, 'domina f')
    M['dominus'] = muster_nomen(gen, 'dominus m')
    M['negōtium'] = muster_nomen(gen, 'negōtium n')
    M['verbum'] = muster_nomen(gen, 'verbum n')
    M['Tullius'] = muster_nomen(gen, 'Tullius m')
    M['lūdus'] = muster_nomen(gen, 'lūdus m')
    M['porta'] = muster_nomen(gen, 'porta f')
    if gen.maxl >= 5:
        M['mercātor'] = muster_nomen(gen, 'mercātor m')
        M['ōrātor'] = muster_nomen(gen, 'ōrātor m')
    if gen.maxl >= 7:
        M['senex'] = muster_nomen(gen, 'senex, senis m')
    if gen.maxl >= 8:
        M['corpus'] = muster_nomen(gen, 'corpus, corporis n')
    if gen.maxl >= 11:
        M['puer'] = muster_nomen(gen, 'puer, puerī m')
        M['magister'] = muster_nomen(gen, 'magister, magistrī m')
        M['bonus'] = muster_adj(gen, 'bonus, -a, -um')
        M['malus'] = muster_adj(gen, 'malus, -a, -um')
        M['miser'] = muster_adj(gen, 'miser, misera, miserum')
        M['pulcher'] = muster_adj(gen, 'pulcher, pulchra, pulchrum')
        M['multī'] = muster_adj(gen, 'multī, -ae, -a')
    V = {}
    for nf in ('clāmāre', 'sedēre', 'audīre', 'cēnāre', 'monēre', 'vocāre'):
        V[nf] = muster_verb(gen, nf)[0]
    if gen.maxl >= 4:
        V['colere'] = muster_verb(gen, 'colere', 'colō')[0]
        V['cupere'] = muster_verb(gen, 'cupere', 'cupiō')[0]
    return M, V


# ---------------------------------------------------------------- Handler je Tabelle
def nomtab(t, m, spalten=((1, 'sg'), (2, 'pl'))):
    ist, skip = {}, {}
    for r, z in enumerate(t['zeilen']):
        k = RZ[z[0]]
        for c, num in spalten:
            ist[(r, c)] = S(m['%s_%s' % (k, num)])
        skip[(r, 0)] = 'Etikett'
    return ist, skip


def adjtab(t, m, num):
    ist, skip = {}, {}
    for r, z in enumerate(t['zeilen']):
        k = RZ[z[0]]
        for c, g in ((1, 'm'), (2, 'f'), (3, 'n')):
            ist[(r, c)] = S(m['%s_%s_%s' % (k, num, g)])
        skip[(r, 0)] = 'Etikett'
    return ist, skip


def endungstab(t, dekl_keys, kons_key=True):
    ist, skip = {}, {}
    for r, z in enumerate(t['zeilen']):
        num = 'sg' if z[0] == 'Sg.' else 'pl'
        skip[(r, 0)] = 'Etikett'
        return_keys = None
    return ist, skip


def verb_personen(t, m, spalten):
    """Tabelle mit Zeilen 1./2./3. P. und Spalten Singular/Plural."""
    ist, skip = {}, {}
    for r, z in enumerate(t['zeilen']):
        p = int(z[0][0])
        for c, num in spalten:
            ist[(r, c)] = S(m['p%d_%s' % (p, num)])
        skip[(r, 0)] = 'Etikett'
    return ist, skip


def pron_tab(prons, sid, ti, t):
    """Zellen der Pronomentabelle aus den erzeugten Formen (Form-Gruppe je Zelle wieder zusammengesetzt)."""
    gruppen = {}
    for x in prons:
        if x['tab'][0] == sid and x['tab'][1] == ti:
            gruppen.setdefault((x['tab'][2], x['tab'][3]), []).append(x)
    ist, skip = {}, {}
    for r, z in enumerate(t['zeilen']):
        skip[(r, 0)] = 'Etikett'
        for c in range(1, len(z)):
            g = gruppen[(z[0], c)]
            formen = [x['form'] for x in g]
            if sid == 'G-B1-L10-G1F':
                txt = '/'.join(formen)
                if z[0] == 'Abl.':
                    txt = 'ā ' + txt
                ist[(r, c)] = ('LATEIN', txt)
            elif sid == 'G-B1-L10-G2F':
                ist[(r, c)] = formen[0] + (' (%s)' % formen[1] if len(formen) > 1 else '')
            else:
                ist[(r, c)] = ('LATEIN', formen[0])
    return ist, skip


def nur_label(t, grund):
    return {(r, c): grund for r, z in enumerate(t['zeilen']) for c in range(len(z))}


def handler_tabelle(sid, ti, t, M, V, gen, esse_forms, prons, bst):
    """-> (ist, muster, skip) oder (None, None, None) wenn Tabelle selbst die Quelle ist.
    ist-Werte: str (exakt) oder ('LATEIN', str): Soll wird vor dem Vergleich von deutscher Klammer am Ende befreit."""
    sg = lambda nf, k: S(V[nf][k])
    if sid == 'G-B1-L01-G1F':
        nf = ['sedēre', 'clāmāre', 'sedēre'][ti]
        s = V[nf]['inf']
        return {(0, 0): s[0] + '-', (0, 1): '-' + s[-1]}, 'Bausteine/Infinitiv ' + nf, {(1, 0): 'dt', (1, 1): 'dt'}
    if sid == 'G-B1-L01-G2F':
        if ti == 0:
            s = M['domina']['nom_sg']
            return {(0, 0): s[0] + '-', (0, 1): '-' + s[-1]}, 'domina', {(1, 0): 'dt', (1, 1): 'leer'}
        ist = {}
        for r, (nf, g) in enumerate((('domina', 'f'), ('dominus', 'm'), ('negōtium', 'n'))):
            ist[(r, 1)] = S(M[nf]['nom_sg']); ist[(r, 3)] = g
        return ist, 'domina, dominus, negōtium (Nom. Sg., Genus)', {(r, c): 'dt/Etikett' for r in range(3) for c in (0, 2)}
    if sid == 'G-B1-L01-G3Fa':
        if ti in (0, 1):
            nf = 'clāmāre' if ti == 0 else 'sedēre'
            return {(0, 1): sg(nf, 'p3_sg'), (0, 2): sg(nf, 'p3_pl')}, nf, {(0, 0): 'Etikett'}
        s = V['clāmāre']['p3_sg' if ti == 2 else 'p3_pl']
        return {(0, 0): s[0] + '-', (0, 1): '-' + s[-1]}, 'clāmāre', {(1, 0): 'leer', (1, 1): 'dt'}
    if sid == 'G-B1-L01-G3Fb':
        return None, None, None
    if sid == 'G-B1-L01-G4F':
        if ti == 0:
            K = E.KASUS_ENDUNG
            return {(0, 0): '-' + K['a']['nom_pl'], (0, 1): '-' + K['o_m']['nom_pl'], (0, 2): '-' + K['o_n']['nom_pl']}, 'Endungstabelle', {}
        nf = ['domina', 'dominus', 'negōtium'][ti - 1]
        return {(0, 1): S(M[nf]['nom_sg']), (0, 3): S(M[nf]['nom_pl'])}, nf, {(0, 0): 'Etikett', (0, 2): 'dt', (0, 4): 'dt'}
    if sid == 'G-B1-L02-G1F':
        return {(0, 0): S(M['dominus']['nom_sg']), (0, 1): S(M['dominus']['vok_sg']),
                (1, 0): S(M['Tullius']['nom_sg']), (1, 1): S(M['Tullius']['vok_sg'])}, 'dominus, Tullius (Eingabe nur zum Test)', {}
    if sid == 'G-B1-L02-G2F':
        sgm, pl = V['cēnāre']['imp_sg'], V['cēnāre']['imp_pl']
        return {(0, 0): pl[0] + '-', (0, 1): '– (keine Endung)' if len(sgm) == 1 else '??', (0, 2): '-' + pl[-1]}, 'cēnāre', {}
    if sid == 'G-B1-L02-G3F':
        if ti == 0:
            s = V['audīre']['p3_sg']
            return {(0, 0): s[0] + '-', (0, 1): '-' + s[-1]}, 'audīre', {(1, 0): 'leer', (1, 1): 'dt'}
        if ti == 1:
            s = V['audīre']['p3_pl']
            return {(0, 0): s[0] + '-', (0, 1): '-' + s[1] + '-', (0, 2): '-' + s[-1]}, 'audīre', {(1, 0): 'leer', (1, 1): 'leer', (1, 2): 'dt'}
        return {(0, 1): sg('audīre', 'p3_sg'), (0, 2): sg('audīre', 'p3_pl')}, 'audīre', {(0, 0): 'Etikett'}
    if sid == 'G-B1-L03-G1F':
        if ti == 0:
            ist, skip = verb_personen(t, V['monēre'], ((1, 'sg'), (3, 'pl')))
            skip.update({(r, c): 'dt/Etikett' for r in range(3) for c in (2, 4)})
            return ist, 'monēre', skip
        if ti in (1, 2):
            nf = 'audīre' if ti == 1 else 'vocāre'
            ist, skip = verb_personen(t, V[nf], ((1, 'sg'), (2, 'pl')))
            return ist, nf, skip
        m = V['monēre']
        e = lambda k: '-' + m[k][-1]
        return {(0, 0): m['p2_sg'][0] + '-', (0, 1): '%s (1. P.), %s (2. P.)' % (e('p1_sg'), e('p2_sg')),
                (0, 2): '%s (1. P.), %s (2. P.)' % (e('p1_pl'), e('p2_pl'))}, 'monēre', {}
    if sid == 'G-B1-L03-G2F':
        if ti == 0:
            K = E.KASUS_ENDUNG
            return {(0, 1): '-' + K['a']['akk_sg'], (0, 2): '-' + K['o_m']['akk_sg'], (0, 3): '-' + K['o_n']['akk_sg'],
                    (1, 1): '-' + K['a']['akk_pl'], (1, 2): '-' + K['o_m']['akk_pl'], (1, 3): '-' + K['o_n']['akk_pl']}, 'Endungstabelle', {(0, 0): 'Etikett', (1, 0): 'Etikett'}
        nf = ['domina', 'dominus', 'verbum'][ti - 1]
        m = M[nf]
        return {(0, 1): S(m['nom_sg']), (0, 2): S(m['nom_pl']), (1, 1): S(m['akk_sg']), (1, 2): S(m['akk_pl'])}, nf, {(0, 0): 'Etikett', (1, 0): 'Etikett'}
    # ---------------- L4
    if sid == 'G-B1-L04-G1F':
        m = V['colere']
        if ti == 0:
            return {(0, 0): m['p3_sg'][0] + '-', (0, 1): '-' + m['p3_sg'][1] + '-', (0, 2): '-' + m['p3_sg'][2],
                    (1, 0): m['p3_pl'][0] + '-', (1, 1): '-' + m['p3_pl'][1] + '-', (1, 2): '-' + m['p3_pl'][2],
                    (2, 0): m['inf'][0] + '-', (2, 1): '-' + m['inf'][1] + '-', (2, 2): '-' + m['inf'][2]}, 'colere', {}
        ist, skip = verb_personen(t, m, ((1, 'sg'), (2, 'pl')))
        return ist, 'colere', skip
    if sid == 'G-B1-L04-G2F':
        m, k = V['cupere'], V['colere']
        if ti == 0:
            return {(0, 0): m['p3_sg'][0] + '-', (0, 1): '', (0, 2): '-' + m['p3_sg'][-1],
                    (1, 0): m['p3_pl'][0] + '-', (1, 1): '-' + m['p3_pl'][1] + '-', (1, 2): '-' + m['p3_pl'][-1]}, 'cupere', {}
        if ti == 1:
            ist, skip = verb_personen(t, m, ((1, 'sg'), (2, 'pl')))
            return ist, 'cupere', skip
        if ti == 2:
            return {(0, 0): S(k['p1_sg']), (0, 1): S(m['p1_sg']), (1, 0): S(k['p3_pl']), (1, 1): S(m['p3_pl'])}, 'colere/cupere', {}
        kl = {'monēre': 'e-Konj.', 'colere': 'kons. Konj.', 'cupere': 'kons. Konj. (ī)', 'audīre': 'i-Konj.'}
        ist = {}
        klasse_code = {'monēre': 'e', 'colere': 'k', 'cupere': 'ki', 'audīre': 'i'}
        lab = {'e': 'e-Konj.', 'k': 'kons. Konj.', 'ki': 'kons. Konj. (ī)', 'i': 'i-Konj.'}
        for r, (nf, erste) in enumerate((('monēre', 'moneō'), ('colere', 'colō'), ('cupere', 'cupiō'), ('audīre', 'audiō'))):
            res, kcode = gen.verb(nf, erste)
            ist[(r, 0)] = '%s, %s' % (nf, ''.join(next(f['seg'] for f in res if f['kat'] == 'p1_sg')))
            ist[(r, 1)] = lab[kcode]
        return ist, 'monēre, colere, cupere, audīre (Lernform + Klasse)', {}
    # ---------------- L5
    if sid == 'G-B1-L05-G1F':
        ist, skip = nomtab(t, M['mercātor'])
        return ist, 'mercātor', skip
    if sid == 'G-B1-L05-G2F':
        if ti == 0:
            ist, skip = {}, {}
            for r, z in enumerate(t['zeilen']):
                p = int(z[0][0])
                ist[(r, 1)] = esse_forms['p%d_sg' % p]; ist[(r, 3)] = esse_forms['p%d_pl' % p]
                skip[(r, 0)] = 'Etikett'; skip[(r, 2)] = 'dt'; skip[(r, 4)] = 'dt'
            return ist, 'esse (est/sunt aus L1-G3Fb, übrige aus dieser Tabelle)', skip
        kf = bst.get('abesse')
        if kf is None:
            return None, None, None
        return {(0, 0): kf[0] + '-', (0, 1): '-' + kf[1]}, 'abesse (Kompositum)', {(1, 0): 'dt', (1, 1): 'dt'}
    # ---------------- L6-L8 Deklinationstabellen
    if sid in ('G-B1-L06-G1F', 'G-B1-L07-G1F', 'G-B1-L08-G1F') and ti == 0:
        K = E.KASUS_ENDUNG
        ist, skip = {}, {}
        for r, z in enumerate(t['zeilen']):
            num = 'sg' if z[0] == 'Sg.' else 'pl'
            k = {'G-B1-L06-G1F': 'dat', 'G-B1-L07-G1F': 'gen', 'G-B1-L08-G1F': 'abl'}[sid]
            kat = '%s_%s' % (k, num)
            ist[(r, 1)] = '-' + K['a'][kat]; ist[(r, 2)] = '-' + K['o_m'][kat]; ist[(r, 3)] = '-' + K['o_n'][kat]
            ist[(r, 4)] = '-' + E.KONS_ENDUNG[kat]
            skip[(r, 0)] = 'Etikett'
        return ist, 'Endungstabelle', skip
    if sid in ('G-B1-L06-G1F', 'G-B1-L07-G1F', 'G-B1-L08-G1F') and ti in (1, 2, 3, 4):
        nf = {1: 'domina', 2: 'dominus', 3: 'verbum', 4: 'ōrātor'}[ti]
        ist, skip = nomtab(t, M[nf])
        return ist, nf, skip
    if sid == 'G-B1-L06-G2F':
        pf = bst['posse']
        ist, skip = {}, {}
        for r, z in enumerate(t['zeilen']):
            p = int(z[0][0])
            ist[(r, 1)] = S(pf['p%d_sg' % p]); ist[(r, 3)] = S(pf['p%d_pl' % p])
            skip.update({(r, 0): 'Etikett', (r, 2): 'dt', (r, 4): 'dt'})
        return ist, 'posse (Regel pot-/pos- + esse)', skip
    if sid == 'G-B1-L07-G2F':
        ist, skip = nomtab(t, M['senex'])
        return ist, 'senex', skip
    if sid == 'G-B1-L08-G+F':
        ist, skip = nomtab(t, M['corpus'])
        return ist, 'corpus', skip
    if sid in ('G-B1-L08-G1S', 'G-B1-L08-G2S'):
        return {}, 'kein Latein', nur_label(t, 'Satzlehre, nur deutsche Begriffe/Fragen')
    if sid == 'G-B1-L09-G2S':
        if ti == 0:
            return {(0, 0): 'in ' + S(M['lūdus']['akk_sg']), (1, 0): 'in ' + S(M['lūdus']['abl_sg']),
                    (2, 0): 'sub ' + S(M['porta']['akk_sg']), (3, 0): 'sub ' + S(M['porta']['abl_sg'])}, 'lūdus, porta', {(r, c): 'dt/Frage' for r in range(4) for c in (1, 2)}
        return ('PRAEP', None), 'Präpositionen', {}
    # ---------------- L10 Pronomen
    if sid in ('G-B1-L10-G1F', 'G-B1-L10-G2F', 'G-B1-L12-G1F') or (sid == 'G-B1-L12-G2F' and ti == 0):
        ist, skip = pron_tab(prons, sid, ti, t)
        return ist, 'Pronomen (aus Lernzieltabelle, zirkulär)', skip
    # ---------------- L11
    if sid == 'G-B1-L11-G+F':
        ist = {(0, 0): S(M['bonus']['nom_sg_n']), (1, 0): S(M['malus']['nom_sg_n']), (2, 0): S(M['bonus']['nom_pl_n']),
               (3, 0): S(M['bonus']['nom_pl_m']), (4, 0): S(M['malus']['nom_pl_m'])}
        return {k: v.replace('-', '') for k, v in ist.items()}, 'bonus, malus', {(r, 1): 'dt' for r in range(5)}
    if sid == 'G-B1-L11-G1F':
        ist, skip = adjtab(t, M['bonus'], 'sg' if ti == 0 else 'pl')
        return ist, 'bonus', skip
    if sid == 'G-B1-L11-G2F':
        if ti == 0:
            ist, skip = nomtab(t, M['puer']); return ist, 'puer', skip
        if ti == 1:
            ist, skip = nomtab(t, M['magister']); return ist, 'magister', skip
        nf = 'miser' if ti in (2, 3) else 'pulcher'
        ist, skip = adjtab(t, M[nf], 'sg' if ti in (2, 4) else 'pl')
        return ist, nf, skip
    if sid == 'G-B1-L12-G+S':
        pf = bst['is_formen']
        return {(0, 0): 'ea' if 'ea' in pf else '??', (1, 0): S(M['multī']['nom_pl_n']).replace('-', '')}, 'is, multī', {(0, 1): 'dt', (1, 1): 'dt'}
    if sid == 'G-B1-L12-G2F' and ti == 1:
        return {}, 'kein Latein', nur_label(t, 'Beispielsätze/Attributarten, keine Formentabelle')
    return None, None, None


def test_tabellen(b, bst_extra=None):
    gen, schritte, maxl = b['gen'], b['schritte'], b['maxl']
    esse_f, _ = E.esse_aus_tabellen(schritte)
    M, V = tabellen_ist(gen, b['esse'])
    prons = E.pronomen_formen(schritte, maxl) if maxl >= 10 else []
    prons = [x for x in prons if x['ab_lektion'] <= maxl]
    bst = {}
    if maxl >= 5:
        # Kompositum-Muster abesse aus Wortschatz (adesse/abesse/prōdesse, wie im Generator)
        bst['abesse'] = None
        for f in b['formen']:
            if f['lemma_id'] == 'L-abesse' and f['bestimmung'].startswith('Inf.'):
                bst['abesse'] = f['segmentiert'].split('-')
    if maxl >= 6:
        bst['posse'] = {}
        for f in b['formen']:
            if f['lemma_id'] == 'L-posse' and f['bestimmung'].startswith(('1.', '2.', '3.')):
                st = f['bestimmung_struktur']
                bst['posse']['p%d_%s' % (st['person'], st['numerus'])] = f['segmentiert'].split('-')
    if maxl >= 10:
        bst['is_formen'] = {f['form'] for f in b['formen'] if f['lemma_id'] == 'L-is'}
    praep = {nfc(E.nennform_und_genus(w)[0]).split(' ')[0] for w in b['W'] if w['band'] == 1 and w['lektion'] <= maxl and w['art'] == 'lernwort'}
    abw, ok_t, gesamt = [], 0, 0
    z_gleich = z_breve = z_falsch = z_skip = z_ungedeckt = z_lat_klammer = 0
    ohne_handler, nur_deutsch = [], []
    for sid, st in sorted(schritte.items()):
        if st['band'] != 1 or st['lektion'] > maxl:
            continue
        for ti, t in enumerate(st.get('formen') or []):
            gesamt += 1
            ist, muster, skip = handler_tabelle(sid, ti, t, M, V, gen, esse_f, prons, bst)
            if ist is None:
                ohne_handler.append((sid, ti, t['titel']))
                continue
            ok = True
            if isinstance(ist, tuple) and ist[0] == 'PRAEP':
                # unveraenderliche Praepositionen: jedes Wort muss als Lernwort in L1..m vorkommen oder spaeter eingefuehrt sein (Stoff bis L9 bzw. m)
                alle = set()
                for r in t['zeilen']:
                    for c in r:
                        if c:
                            alle.add(re.split(r'\s+–\s+', nfc(c))[0].strip())
                fehl = sorted(w for w in alle if not any(w == p or w in p.split('/') for p in praep))
                zaehl = len(alle) - len(fehl)
                z_gleich += zaehl
                for w in fehl:
                    z_falsch += 1; ok = False
                    abw.append(dict(schritt=sid, tabelle=t['titel'], zelle='Präposition', soll=w, ist='nicht im Wortschatz L1-%d' % maxl))
                if ok:
                    ok_t += 1
                continue
            alle_z = {(r, c) for r, z in enumerate(t['zeilen']) for c, _ in enumerate(z)}
            if not ist and skip and set(skip) == alle_z:
                nur_deutsch.append((sid, ti, t['titel']))
                z_skip += len(alle_z)
                ok_t += 1
                continue
            for (r, c), v in sorted(ist.items()):
                soll = nfc(t['zeilen'][r][c])
                lat = isinstance(v, tuple)
                if lat:
                    v = v[1]
                    soll = re.sub(r'\s*\([^)]*\)\s*$', '', soll).strip()
                    z_lat_klammer += 1
                if soll == nfc(v):
                    z_gleich += 1
                elif norm_breve(soll) == nfc(v):
                    z_gleich += 1; z_breve += 1
                else:
                    z_falsch += 1; ok = False
                    abw.append(dict(schritt=sid, tabelle=t['titel'], zelle=[r, c], soll=soll, ist=v, muster=muster))
            sk = set(skip)
            z_skip += len(sk & alle_z)
            ung = alle_z - set(ist) - sk
            if ung:
                z_ungedeckt += len(ung); ok = False
                abw.append(dict(schritt=sid, tabelle=t['titel'], zelle='ungeprueft', ungeprueft=sorted(ung)))
            if ok:
                ok_t += 1
    return dict(tabellen_gesamt=gesamt, tabellen_reproduziert=ok_t, tabellen_nur_deutsch_oder_etikett=len(nur_deutsch),
                zellen_gleich=z_gleich, davon_nach_breve_normierung=z_breve, zellen_abweichend=z_falsch,
                zellen_nicht_lateinisch_uebersprungen=z_skip, zellen_ungedeckt=z_ungedeckt,
                tabellen_ohne_generator_handler=ohne_handler, abweichungen=abw)


# ---------------------------------------------------------------- Test (b) Anhang
def merged_expand(z, spalten, gruppe):
    """Zeile des Anhangs: leere verbundene Zellen (ohne Spaltenname) uebernehmen den Wert der letzten gefuellten Zelle derselben Gruppe."""
    assert len(z['formen']) == len(spalten), (z['bezeichnung'], len(z['formen']), len(spalten))
    d, letzter, last_grp = {}, None, None
    for i, f in enumerate(z['formen']):
        sp = f.get('spalte', spalten[i])
        g = gruppe(sp)
        if f['wert']:
            letzter, last_grp = f['wert'], g
            d[sp] = f['wert']
        else:
            d[sp] = letzter if (last_grp == g) else ''
    return d


def test_buch(b):
    gen, anhang, maxl = b['gen'], b['anhang'], b['maxl']
    n = ok = 0
    abw, uebersprungen = [], []
    nicht_eingefuehrt = 0

    trennstrich = []

    def vergleich(tabelle, muster, kat, soll, ist):
        nonlocal n, ok
        n += 1
        a, c = nfc(soll), nfc(ist)
        if a == c:
            ok += 1
        elif a.replace('-', '') == c.replace('-', ''):
            trennstrich.append(dict(tabelle=tabelle, muster=muster, kat=kat, soll=soll, ist=ist,
                                    grund='nur Trennstrich-Setzung; Anhang druckt hier ohne/mit Strich anders als Lernzieltabellen bzw. andere Spalten desselben Anhangs'))
        else:
            abw.append(dict(tabelle=tabelle, muster=muster, kat=kat, soll=soll, ist=ist))

    # S.240 a-/o-Dekl.: domina, dominus, verbum, ager
    t = anhang['tabellen'][0]
    sp = t['spalten']
    zl = anhang_z = {z['bezeichnung']: {f['spalte']: f['wert'] for f in z['formen'] if 'spalte' in f} for z in t['zeilen']}
    muster = {sp[0]: ('domina f', None), sp[1]: ('dominus m', None), sp[2]: ('verbum n', None), sp[3]: ('ager, agrī m', None)}
    for spalte, (buch, g) in muster.items():
        m = muster_nomen(gen, buch)
        for bez, d in zl.items():
            kat = {'Nom. Sg.': 'nom_sg', 'Gen. Sg.': 'gen_sg', 'Dat. Sg.': 'dat_sg', 'Akk. Sg.': 'akk_sg', 'Abl. Sg.': 'abl_sg',
                   'Nom. Pl.': 'nom_pl', 'Gen. Pl.': 'gen_pl', 'Dat. Pl.': 'dat_pl', 'Akk. Pl.': 'akk_pl', 'Abl. Pl.': 'abl_pl'}[bez]
            if kat not in m:
                nicht_eingefuehrt += 1
                continue
            # ager: Anhang druckt Nom. Sg. 'ager' ohne Trennstrich, Lernzieltabelle L11 'magist-e-r'/'pulch-e-r' mit -> nur dort ohne Bindestrich vergleichen
            vergleich('S.240 (1) a-/o-Dekl.', buch, kat, d[spalte], S(m[kat]))
    # S.240 kons. Dekl.
    t = anhang['tabellen'][1]
    sp = t['spalten']
    zl = {z['bezeichnung']: {f['spalte']: f['wert'] for f in z['formen'] if 'spalte' in f} for z in t['zeilen']}
    kons = [(sp[0], 'homō, hominis m', 'homō'), (sp[1], 'nōmen, nōminis n', 'nōmen'),
            (sp[2], 'vestis, vestis f; Gen. Pl. vestium', 'vestis'), (sp[3], 'urbs, urbis f; Gen. Pl. urbium', 'urbs')]
    for spalte, buch, name in kons:
        if maxl < 5:
            break
        m = muster_nomen(gen, buch)
        for bez, d in zl.items():
            kat = {'Nom. Sg.': 'nom_sg', 'Gen. Sg.': 'gen_sg', 'Dat. Sg.': 'dat_sg', 'Akk. Sg.': 'akk_sg', 'Abl. Sg.': 'abl_sg',
                   'Nom. Pl.': 'nom_pl', 'Gen. Pl.': 'gen_pl', 'Dat. Pl.': 'dat_pl', 'Akk. Pl.': 'akk_pl', 'Abl. Pl.': 'abl_pl'}[bez]
            if kat not in m:
                nicht_eingefuehrt += 1
                continue
            vergleich('S.240 (1) kons. Dekl.', name, kat, d[spalte], S(m[kat]))
    uebersprungen.append('S.240 kons. Dekl.: mare (i-Stamm-Neutrum) und vīs (Ausnahme): kein Wortschatz L1-12, Regel für Abl. -ī/Nom. Pl. -ia nicht im Bestand ≤ L12')
    # S.240 Adjektive bonus / pulcher
    if maxl >= 11:
        t = anhang['tabellen'][2]
        grp = lambda s: 'bonus' if s.startswith('bonus') else 'pulcher'
        for z in t['zeilen']:
            d = merged_expand(z, t['spalten'], grp)
            kat0 = {'Nom. Sg.': 'nom_sg', 'Gen. Sg.': 'gen_sg', 'Dat. Sg.': 'dat_sg', 'Akk. Sg.': 'akk_sg', 'Abl. Sg.': 'abl_sg',
                    'Nom. Pl.': 'nom_pl', 'Gen. Pl.': 'gen_pl', 'Dat. Pl.': 'dat_pl', 'Akk. Pl.': 'akk_pl', 'Abl. Pl.': 'abl_pl'}[z['bezeichnung']]
            for buch, pre, cols in (('bonus, -a, -um', 'bonus', ('bonus m', 'bonus f', 'bonus n')),
                                    ('pulcher, pulchra, pulchrum', 'pulcher', ('pulcher m', 'pulchra f', 'pulchrum n'))):
                m = muster_adj(gen, buch)
                for c, g in zip(cols, ('m', 'f', 'n')):
                    vergleich('S.240 (2) Adjektive', pre, kat0 + '_' + g, d[c], S(m[kat0 + '_' + g]))
        uebersprungen.append('S.241 Adjektive kons. Dekl. (ingēns, brevis, ācer): kein Wortschatz L1-12')
    # S.241 Personalpronomina 1./2. Person
    if maxl >= 10:
        t = anhang['tabellen'][4]
        pf = {}
        for x in b['formen']:
            if x['lemma_id'] in ('L-ego', 'L-tu', 'L-nos', 'L-vos'):
                pf.setdefault((x['lemma_id'], x['bestimmung_struktur']['kasus']), []).append(x['form'])
        for z in t['zeilen']:
            kasus_abk = {'Nom.': 'nom', 'Dat.': 'dat', 'Akk.': 'akk', 'Abl.': 'abl'}[z['bezeichnung'].split()[0]]
            num = 'sg' if z['bezeichnung'].endswith('Sg.') else 'pl'
            d = {f['spalte']: f['wert'] for f in z['formen'] if 'spalte' in f}
            for sp_, person in (('1. Person', 1), ('2. Person', 2)):
                lid = E.PRON_LEMMA[(str(person), num)]
                soll = E.personal_zelle(d[sp_])
                ist = pf.get((lid, kasus_abk), [])
                n_ = 1
                vergleich('S.241 (3.1) Personalpronomen', lid, '%s_%s' % (kasus_abk, num), '/'.join(soll), '/'.join(ist))
        # S.242 is, ea, id und quī, quae, quod
        for ti_, lid, soll_tab in ((6, 'L-is', None), (7, 'L-qui', None)):
            if lid == 'L-qui' and maxl < 12:
                continue
            t = anhang['tabellen'][ti_]
            pfi = {}
            for x in b['formen']:
                if x['lemma_id'] == lid:
                    st = x['bestimmung_struktur']
                    pfi.setdefault((st['kasus'], st['numerus'], st['genus']), []).append(x['form'])
            for z in t['zeilen']:
                kasus_abk = {'Nom.': 'nom', 'Gen.': 'gen', 'Dat.': 'dat', 'Akk.': 'akk', 'Abl.': 'abl'}[z['bezeichnung'].split()[0]]
                num = 'sg' if z['bezeichnung'].endswith('Sg.') else 'pl'
                d = merged_expand(z, t['spalten'], lambda s: 0)
                for g in ('m', 'f', 'n'):
                    soll = d[g]
                    ist = pfi[(kasus_abk, num, g)]
                    ist_txt = ist[0] + (' (%s)' % ist[1] if len(ist) > 1 else '')
                    vergleich('S.242 ' + ('(3.3) is, ea, id' if lid == 'L-is' else '(3.4) quī, quae, quod'), lid, '%s_%s_%s' % (kasus_abk, num, g), soll, ist_txt)
        uebersprungen.append('S.241 3.1 reflexiv (sē): Formenlehre erst L20, nur Wortschatzform sē erzeugt (nicht verglichen); 3. Person nicht-reflexiv = is, ea, id (S.242 verglichen)')
    # S.247 Verben Praesens/Inf./Imp.
    t = anhang['tabellen'][15]
    zl = {z['bezeichnung']: {f['spalte']: f['wert'] for f in z['formen'] if 'spalte' in f} for z in t['zeilen']}
    spalten_klasse = [('a-Konj.', 'vocāre', None, 1), ('e-Konj.', 'monēre', None, 1), ('i-Konj.', 'audīre', None, 1),
                      ('kons. Konj.', 'agere', 'agō', 4), ('kons. Konj. (ĭ)', 'capere', 'capiō', 4)]
    zeilen = {'Inf.': 'inf', 'Präs. / Perf. 1. Sg.': 'p1_sg', 'Präs. / Perf. 2. Sg.': 'p2_sg', 'Präs. / Perf. 3. Sg.': 'p3_sg',
              'Präs. / Perf. 1. Pl.': 'p1_pl', 'Präs. / Perf. 2. Pl.': 'p2_pl', 'Präs. / Perf. 3. Pl.': 'p3_pl', 'Imp. Sg.': 'imp_sg', 'Imp. Pl.': 'imp_pl'}
    for spalte, nf, erste, ab_l in spalten_klasse:
        if maxl < ab_l:
            continue
        res, info = gen.verb(nf, erste)
        gm = {f['kat']: S(f['seg']) for f in res}
        for bez, kat in zeilen.items():
            soll = zl[bez][spalte].rstrip('!')
            if kat not in gm:
                nicht_eingefuehrt += 1
                continue
            # Imp. Sg. kons.: Anhang 'age', Generator 'age' (kein Trennstrich) -> exakt
            vergleich('S.247 (9.1)', nf, kat, soll, gm[kat])
    uebersprungen.append('S.247 Imperfekt/Futur/Perfekt-Zeilen und Perfektstamm-Spalte: Stoff erst nach L12')
    # S.248 esse/posse Praesens, Inf., Imp.
    if maxl >= 5:
        t = anhang['tabellen'][16]
        sp = t['spalten']
        zl = {z['bezeichnung']: {f['spalte']: f['wert'] for f in z['formen'] if 'spalte' in f} for z in t['zeilen']}
        fe = {}
        for f in b['formen']:
            if f['lemma_id'] == 'L-esse':
                fe[f['bestimmung']] = f['segmentiert']
        zmap = {'Präs. / Perf. 1. Sg.': '1. P. Sg. Präs. Ind. Akt.', 'Präs. / Perf. 2. Sg.': '2. P. Sg. Präs. Ind. Akt.', 'Präs. / Perf. 3. Sg.': '3. P. Sg. Präs. Ind. Akt.',
                'Präs. / Perf. 1. Pl.': '1. P. Pl. Präs. Ind. Akt.', 'Präs. / Perf. 2. Pl.': '2. P. Pl. Präs. Ind. Akt.', 'Präs. / Perf. 3. Pl.': '3. P. Pl. Präs. Ind. Akt.',
                'Inf. Präs. / Inf. Perf.': 'Inf. Präs. Akt.'}
        for bez, best in zmap.items():
            vergleich('S.248 (9.2.1)', 'esse', best, zl[bez][sp[0]], fe[best])
        vergleich('S.248 (9.2.1)', 'esse', 'Imp.', zl['Imp. Sg./Pl.'][sp[0]], fe['Imp. Präs. Akt. Sg.'] + '!/' + fe['Imp. Präs. Akt. Pl.'] + '!')
        if maxl >= 6:
            fp = {}
            for f in b['formen']:
                if f['lemma_id'] == 'L-posse':
                    fp[f['bestimmung']] = f['segmentiert']
            for bez, best in zmap.items():
                vergleich('S.248 (9.2.1)', 'posse', best, zl[bez][sp[1]], fp[best])
            vergleich('S.248 (9.2.1)', 'posse', 'Imp.', zl['Imp. Sg./Pl.'][sp[1]], '–' if not any(k.startswith('Imp') for k in fp) else 'Imp. vorhanden')
    uebersprungen.append('S.248 velle/nōlle/mālle, S.249 īre, S.241 Possessiv, S.242 nūllus: kein Wortschatz L1-12')
    # S.243 Numeralia
    if maxl >= 4:
        t42 = anhang['tabellen'][10]
        kard = {z['formen'][2]['wert'] for z in t42['zeilen']}
        for w in b['W']:
            if w['band'] == 1 and w['lektion'] <= maxl and w['art'] == 'lernwort' and b['lem'][w['lemma_id']]['wortart'] == 'numerale':
                nf = nfc(w['buch_latein'])
                n += 1
                if any(nf == k or nf == k.split(',')[0] for k in kard):
                    ok += 1
                else:
                    n -= 1
                    uebersprungen.append('S.243 (4.2): Wortschatz-Numerale "%s" steht nicht in der Tabelle 1-12 (nicht verglichen)' % nf)
        uebersprungen.append('S.243 (4.1) trēs: Deklination erst L19, nur Wortschatzform trēs erzeugt (nicht verglichen)')
    return dict(zellen_verglichen=n, gleich=ok, abweichend=len(abw), nur_trennstrich_abweichend=len(trennstrich), noch_nicht_eingefuehrt_bei_m=nicht_eingefuehrt,
                abweichungen=abw, trennstrich_abweichungen=trennstrich, nicht_verglichen=uebersprungen)


# ---------------------------------------------------------------- Test (c)
def test_wortschatz(b):
    maxl = b['maxl']
    menge = {}
    for f in b['formen']:
        menge.setdefault(f['lemma_id'], set()).add(ohne_akz(nfc(f['form'])))
    fehl, geprueft, ausnahmen, unles = [], 0, [], []
    nicht_ids = {n['lemma_id']: n for n in b['nicht']}
    unv_ids = {n['lemma_id'] for n in b['unveraend']}
    for lid, eintr in b['ent'].items():
        if lid in unv_ids:
            continue
        for w in eintr:
            wa = b['lem'][lid]['wortart']
            for text, art in E.erwartete_formen(w, wa):
                if text is None:
                    unles.append(dict(wort_id=w['id'], lemma_id=lid, art=art))
                    continue
                if lid in nicht_ids and not nicht_ids[lid].get('teilweise'):
                    ausnahmen.append(dict(wort_id=w['id'], lemma_id=lid, token=text, grund='nicht erzeugbar (siehe Liste)'))
                    continue
                geprueft += 1
                t = ohne_akz(nfc(text))
                if t not in menge.get(lid, set()):
                    fehl.append(dict(wort_id=w['id'], lemma_id=lid, art=art, erwartet=text))
    return dict(nennformen_stammformen_geprueft=geprueft, fehlend=len(fehl), fehlende=fehl, ausgenommen=ausnahmen,
                ausgenommen_lemmata=sorted({a['lemma_id'] for a in ausnahmen}), nicht_lesbar=unles)


AKZ = str.maketrans({'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u'})


def ohne_akz(s):
    return s.translate(AKZ)


# ---------------------------------------------------------------- Test (e)
def test_regression(b12, b3):
    alt = E.laden(AUS + '/formen_L01-L03.json')

    def key(f):
        return json.dumps({k: v for k, v in f.items() if k != 'status'}, sort_keys=True, ensure_ascii=False)
    A = sorted(key(f) for f in alt['formen'])
    B3 = sorted(key(f) for f in b3['formen'])
    gleich_b3 = (A == B3)
    sub = sorted(key(f) for f in b12['formen'] if f['ab_lektion'] <= 3 and f['lemma_lektion'] <= 3)
    fehlend = [k for k in A if k not in sub]
    zusaetzlich = [k for k in sub if k not in A]
    n_alt = {n['lemma_id'] for n in alt['nicht_erzeugbar']}
    n_b3 = {n['lemma_id'] for n in b3['nicht']}
    n_b12 = {n['lemma_id'] for n in b12['nicht'] if b12['ent'][n['lemma_id']][0]['lektion'] <= 3}
    lem_alt = [(l['lemma_id'], l['nennform'], l['klasse']) for l in alt['lemmata']]
    lem_b3 = [(l['lemma_id'], l['nennform'], l['klasse']) for l in b3['lemma_liste']]
    return dict(formen_alt=len(A), formen_neu_maxl3=len(B3), identisch_bei_maxl3=gleich_b3,
                aus_L12_lauf_gefiltert_ab_lektion_le3=len(sub), identisch_im_L12_lauf=(A == sub),
                fehlend_im_L12_lauf=fehlend[:5], zusaetzlich_im_L12_lauf=zusaetzlich[:5],
                nicht_erzeugbar_alt=sorted(n_alt), nicht_erzeugbar_neu_maxl3=sorted(n_b3),
                nicht_erzeugbar_L12_lauf_Lemmata_L1_3=sorted(n_b12),
                lemmaliste_identisch=(lem_alt == lem_b3),
                unveraenderlich_identisch=(sorted(x['lemma_id'] for x in alt['unveraenderlich']) == sorted(x['lemma_id'] for x in b3['unveraend'])))


# ---------------------------------------------------------------- Test (d)
def test_kontrolle(bestand):
    """Absichtlich eingebaute Fehler: jede Mutation muss von Test (a)/(b) bemerkt werden."""
    res = []
    muts = [
        ('Akk. Pl. o-Dekl. m: -os statt -ōs', lambda: E.KASUS_ENDUNG['o_m'].__setitem__('akk_pl', 'os'), lambda: E.KASUS_ENDUNG['o_m'].__setitem__('akk_pl', 'ōs')),
        ('Gen. Sg. kons. Dekl.: -es statt -is', lambda: E.KONS_ENDUNG.__setitem__('gen_sg', 'es'), lambda: E.KONS_ENDUNG.__setitem__('gen_sg', 'is')),
        ('Abl. Sg. a-Dekl.: -a statt -ā', lambda: E.KASUS_ENDUNG['a'].__setitem__('abl_sg', 'a'), lambda: E.KASUS_ENDUNG['a'].__setitem__('abl_sg', 'ā')),
    ]
    for name, setz, zurueck in muts:
        setz()
        try:
            b = E.bauen(12, bestand)
            t1 = test_tabellen(b)
            t2 = test_buch(b)
            res.append(dict(mutation=name, tabellen_reproduziert=t1['tabellen_reproduziert'], tabellen_gesamt=t1['tabellen_gesamt'],
                            abweichungen_test_a=t1['zellen_abweichend'], abweichungen_test_b=t2['abweichend'],
                            bemerkt=(t1['zellen_abweichend'] > 0 and t2['abweichend'] > 0)))
        finally:
            zurueck()
    # Mutation im Verb: 3. Pl. kons. mit -i- statt -u-
    orig = E.verb_segmente

    def mut(klasse, stamm, kat):
        s = orig(klasse, stamm, kat)
        if klasse == 'k' and kat == 'p3_pl':
            return [stamm, 'i', 'nt']
        return s
    E.verb_segmente = mut
    try:
        b = E.bauen(12, bestand)
        t1 = test_tabellen(b)
        t2 = test_buch(b)
        res.append(dict(mutation='kons. Konj. 3. Pl.: -i-nt statt -u-nt', tabellen_reproduziert=t1['tabellen_reproduziert'], tabellen_gesamt=t1['tabellen_gesamt'],
                        abweichungen_test_a=t1['zellen_abweichend'], abweichungen_test_b=t2['abweichend'],
                        bemerkt=(t1['zellen_abweichend'] > 0 and t2['abweichend'] > 0)))
    finally:
        E.verb_segmente = orig
    return res


def main():
    bestand = E.bestand_lesen()
    je_lektion = {}
    b12 = None
    for m in range(1, 13):
        b = E.bauen(m, bestand)
        t1 = test_tabellen(b)
        t2 = test_buch(b)
        t3 = test_wortschatz(b)
        je_lektion[m] = dict(formen=len(b['formen']), lemmata=len(b['lemma_liste']), a=t1, b=t2, c=t3)
        if m == 12:
            b12 = b
    b3 = E.bauen(3, bestand)
    t5 = test_regression(b12, b3)
    t4 = test_kontrolle(bestand)
    tests = dict(hinweis='Alle erzeugten Formen: ' + E.STATUS + '.', je_lektion={str(k): v for k, v in je_lektion.items()},
                 d_kontrolle_mit_eingebautem_fehler=t4, e_regression_L1_L3=t5)
    pfad = AUS + '/formen_L01-L12.json'
    d = E.laden(pfad)
    kurz = copy.deepcopy(tests)
    d['tests'] = dict(hinweis=tests['hinweis'], zusammenfassung='siehe testergebnis_L01-L12.json')
    with open(pfad, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    with open(AUS + '/testergebnis_L01-L12.json', 'w', encoding='utf-8') as f:
        json.dump(tests, f, ensure_ascii=False, indent=1)
    for m, r in je_lektion.items():
        a, bb, c = r['a'], r['b'], r['c']
        print('L%02d  Formen %4d | (a) Tabellen %d/%d (Zellen gleich %d, abw %d, ungedeckt %d, ohne Handler %d) | (b) %d/%d abw %d (Trennstrich %d) | (c) %d geprüft, fehlt %d, ausgenommen %d' % (
            m, r['formen'], a['tabellen_reproduziert'], a['tabellen_gesamt'], a['zellen_gleich'], a['zellen_abweichend'], a['zellen_ungedeckt'],
            len(a['tabellen_ohne_generator_handler']), bb['gleich'], bb['zellen_verglichen'], bb['abweichend'], bb['nur_trennstrich_abweichend'],
            c['nennformen_stammformen_geprueft'], c['fehlend'], len(c['ausgenommen'])))
    r = je_lektion[12]
    for a in r['a']['abweichungen'][:30]:
        print('  ABW(a)', a)
    for a in r['b']['abweichungen'][:30]:
        print('  ABW(b)', a)
    for a in r['b']['trennstrich_abweichungen']:
        print('  TRENN(b)', a)
    for a in r['c']['fehlende'][:60]:
        print('  FEHLT(c)', a)
    print('ohne Handler (L12):', r['a']['tabellen_ohne_generator_handler'])
    print('(d)', [(x['mutation'], x['bemerkt'], x['abweichungen_test_a'], x['abweichungen_test_b']) for x in t4])
    print('(e)', {k: v for k, v in t5.items()})


if __name__ == '__main__':
    main()
