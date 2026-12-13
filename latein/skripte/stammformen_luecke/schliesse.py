#!/usr/bin/env python3
# Aufruf: python3 -I /home/claude/skripte/stammformen_luecke/schliesse.py
# Nur lesen aus /home/claude/latein/bestand und band1-3. Schreibt nur
# plan/formen_erzeugung/stammformen_luecke.json und .md (Zaehlung + Abgleich, kein Latein erzeugt).
import json, re, unicodedata, collections, os, sys

ROOT = '/home/claude/latein'
AUS = ROOT + '/plan/formen_erzeugung'
nfc = lambda s: unicodedata.normalize('NFC', s or '')


def ohne_laenge(s):
    """Nur fuer den zweiten Durchgang: Laengenzeichen und Kurzzeichen entfernen, Kleinschreibung."""
    d = unicodedata.normalize('NFD', nfc(s))
    d = ''.join(c for c in d if unicodedata.category(c) != 'Mn')
    return d.lower().strip()


def haupt(a):
    a = re.sub(r'\s+', ' ', (a or '').replace('\n', ' ')).strip()
    a = re.split(r';', a)[0]
    a = re.sub(r'\([^)]*\)', '', a)
    return a.strip().rstrip(',').strip()


def toks(a):
    return [t.strip() for t in haupt(a).split(',') if t.strip()]


def gueltig(x):
    return bool(x) and x.strip() not in ('–', '-', '—', '')


def _lage(a, b):
    if nfc(a) == nfc(b):
        return 'gleich'
    return 'nur_Laenge_oder_Akzent' if ohne_laenge(a) == ohne_laenge(b) else 'verschieden'


def ink(s):
    """Erste Form eines Feldes: Klammern, Sternchen und Zusatz wie '(m. Akk.)' weg (Anhang-Infinitive)."""
    t = re.sub(r'[()*]', ' ', s or '').split()
    return t[0] if t else ''


def form(tok):
    """Eine Formangabe ohne Klammerzusatz wie '(m. Akk.)' oder '(in m. Abl.)'."""
    s = re.sub(r'\([^)]*\)?', '', tok or '')
    return re.sub(r'\s+', ' ', s).strip()


def teile(buch):
    """Teile einer Wortschatzzeile; 'veritus sum' wird zu 'veritus' (Deponens-Konvention des Anhangs)."""
    return [ink(p) for p in (buch or '').split(',') if ink(p)]


def wortzeile_unklar(buch):
    """Wortschatzzeile mit Doppelpunkt oder Zusatzhinweis: Teile nicht sicher zuordenbar."""
    return ':' in (buch or '')


# ---------------- Eingaben
lem = json.load(open(ROOT + '/bestand/lemmata.json', encoding='utf-8'))['lemmata']
W = json.load(open(ROOT + '/bestand/woerter.json', encoding='utf-8'))
ANH = {
    1: [dict(r, _quelle='band1/formen/band1_formen_buch_konsens.json') for r in
        json.load(open(ROOT + '/band1/formen/band1_formen_buch_konsens.json', encoding='utf-8'))['stammformen']],
    2: [dict(r, _quelle='band2/formen/band2_stammformen_B.json') for r in
        json.load(open(ROOT + '/band2/formen/band2_stammformen_B.json', encoding='utf-8'))['stammformen']],
    3: [dict(r, _quelle='band3/formen/band3_stammformen_B.json') for r in
        json.load(open(ROOT + '/band3/formen/band3_stammformen_B.json', encoding='utf-8'))['stammformen']],
}
# Band 1 Anhang hat kein PPP-Feld (geprueft: nur infinitiv/praesens/perfekt)
for b in ANH:
    for r in ANH[b]:
        r.setdefault('ppp', None)

# Band-1-Anhang: ppp fehlt im Buch; ppp=None heisst "nicht im Anhang", "" heisst "Feld leer"
ANH_PPP_VORHANDEN = {1: False, 2: True, 3: True}

ANH_INDEX = collections.defaultdict(list)   # Nennform exakt
ANH_INDEX_OL = collections.defaultdict(list)  # Nennform ohne Laenge
UNPERS_AUSGESCHLOSSEN = []  # Zeilen 'Unpersoenliche Ausdruecke' (3. Sg.) sind eigene Eintraege, kein Verb-Lemma
for b in ANH:
    for r in ANH[b]:
        if 'npers' in (r.get('gruppe') or ''):
            UNPERS_AUSGESCHLOSSEN.append((b, r['infinitiv']))
            continue
        ANH_INDEX[nfc(ink(r['infinitiv']))].append((b, r))
        ANH_INDEX_OL[ohne_laenge(ink(r['infinitiv']))].append((b, r))

KASTEN = [w for w in W if w['art'] == 'kasten_stammform']
KAST_INDEX = collections.defaultdict(list)
KAST_INDEX_OL = collections.defaultdict(list)
for w in KASTEN:
    t = teile(w['buch_latein'])
    KAST_INDEX[nfc(t[0])].append((w, t))
    KAST_INDEX_OL[ohne_laenge(t[0])].append((w, t))

WORT_BY_LEMMA = collections.defaultdict(list)
for w in W:
    if w['art'] == 'lernwort':
        WORT_BY_LEMMA[w['lemma_id']].append(w)


# ---------------- Verb-Klassen wie abdeckung_gesamt.py
def verb_klasse(x):
    """Gibt (kategorie, zusatz-liste) zurueck; kategorie entspricht den Zeilen von abdeckung_gesamt.py."""
    a = x['stammformen_voll']['angabe']
    st = x['stammformen_voll']['stufe']
    t = toks(a)
    inf = t[0] if t else ''
    if inf.endswith('īre') and len(t) > 1 and re.search(r'eō$', t[1]):
        return 'NICHT_ire_komposita'
    if inf.endswith(('āre', 'ēre', 'īre')):
        kl = 'ok'
    elif inf.endswith('ere') and len(t) > 1 and t[1].endswith(('ō', 'iō')):
        kl = 'ok'
    elif inf.endswith('ī') and len(t) > 1 and t[1].endswith('or'):
        kl = 'ok'
    else:
        kl = 'nein'
    if kl == 'nein':
        return 'NICHT_klasse'
    if st == 'nur_infinitiv':
        return 'TEIL_nur_infinitiv'
    if st == 'praesens':
        return 'TEIL_nur_praesensstamm'
    if st == 'perfekt':
        ppp = t[3] if len(t) > 3 else None
        return 'LESBAR' if gueltig(ppp) else 'TEIL_perfekt_ohne_ppp'
    if st == 'ppp':
        return 'LESBAR'
    return 'UNBEKANNT_' + st


def noun_klasse(x):
    a = x['stammformen_voll']['angabe']
    h = haupt(a)
    tk = [s.strip() for s in h.split(',')]
    gen = x['genus']
    nom = re.split(r'[ ,]', h)[0]
    if len(tk) >= 2 and gen:
        gt = tk[1].split(' ')[0]
        if gt.startswith('-'):
            return 'LESBAR'
        if len(gt) > 1 and gt not in ('–',):
            return 'LESBAR'
        return 'NICHT_genitiv_feld_unlesbar'
    if gen and len(gen) == 1:
        g0 = gen[0]
        if (g0 == 'f' and nom.endswith('a')) or (g0 == 'm' and nom.endswith('us')) or (g0 == 'n' and nom.endswith('um')):
            return 'LESBAR'
        return 'NICHT_kein_genitiv'
    return 'NICHT_genus_fehlt_kein_genitiv'


def sonderzeichen(a):
    if re.search(r'\n', a):
        return 'Zeilenumbruch'
    if re.search(r'\(', a):
        return 'Klammer'
    if re.search(r'/', a):
        return 'Schraegstrich'
    return None


# ---------------- Zaehlung Verben
verben = [x for x in lem if x['wortart'] == 'verb']
klassen = {x['lemma_id']: verb_klasse(x) for x in verben}
zaehl = collections.Counter(klassen.values())
ZIEL = {'TEIL_nur_infinitiv': 30, 'TEIL_nur_praesensstamm': 110, 'TEIL_perfekt_ohne_ppp': 70,
        'NICHT_klasse': 31, 'NICHT_ire_komposita': 11, 'LESBAR': 205}
for k, v in ZIEL.items():
    assert zaehl[k] == v, (k, zaehl[k], v)
UNVOLLST = [x for x in verben if klassen[x['lemma_id']] != 'LESBAR']
assert len(UNVOLLST) == 252, len(UNVOLLST)

# wie abdeckung_gesamt.py: Sonderzeichen nur fuer Verben, die nicht als NICHT_klasse/NICHT_ire aussortiert wurden
SONDER = [x for x in verben if klassen[x['lemma_id']] not in ('NICHT_klasse', 'NICHT_ire_komposita') and sonderzeichen(x['stammformen_voll']['angabe'])]
assert len(SONDER) == 49, len(SONDER)

# ---------------- Nennform, Abgleich
def nennform(x):
    return toks(x['stammformen_voll']['angabe'])[0] if toks(x['stammformen_voll']['angabe']) else ''


def quellen_fuer(x):
    """Sammelt Perfekt/PPP-Angaben je Quelle fuer ein Verblemma.
    Pass 1: exakte Nennform (Laengenzeichen). Pass 2: ohne Laengenzeichen, nur wenn Pass 1 nichts traf."""
    n = nennform(x)
    treffer = []
    p1_anh = [(b, r) for b, r in ANH_INDEX.get(nfc(n), [])]
    p1_kas = KAST_INDEX.get(nfc(n), [])
    p1_wort = [(w, teile(w['buch_latein'])) for w in WORT_BY_LEMMA.get(x['lemma_id'], [])
               if w['buch_latein'] and teile(w['buch_latein'])[0] == n]
    pass_ = 1
    anh, kas, wort = p1_anh, p1_kas, p1_wort
    if not (anh or kas):
        ol = ohne_laenge(n)
        anh2 = ANH_INDEX_OL.get(ol, [])
        kas2 = KAST_INDEX_OL.get(ol, [])
        if anh2 or kas2:
            pass_ = 2
            anh, kas = anh2, kas2
    return pass_, anh, kas, p1_wort


def perfekt_ppp(x):
    pass_, anh, kas, wort = quellen_fuer(x)
    fund = dict(perf=[], ppp=[], praes=[])
    for b, r in anh:
        if r['perfekt'] and gueltig(ink(r['perfekt'])):
            fund['perf'].append(('Anhang B%d' % b, ink(r['perfekt'])))
        if ANH_PPP_VORHANDEN[b] and gueltig(ink(r.get('ppp') or '')):
            fund['ppp'].append(('Anhang B%d' % b, ink(r['ppp'])))
        if r.get('praesens') and gueltig(ink(r['praesens'])):
            fund['praes'].append(('Anhang B%d' % b, ink(r['praesens'])))
    for w, t in kas:
        if len(t) >= 3 and gueltig(t[2]):
            fund['perf'].append(('Kasten B%d' % w['band'], t[2]))
        if len(t) >= 4 and gueltig(t[3]):
            fund['ppp'].append(('Kasten B%d' % w['band'], t[3]))
        if len(t) >= 2:
            fund['praes'].append(('Kasten B%d' % w['band'], t[1]))
    return pass_, fund, anh, kas, wort


def sicher_eindeutig(vals):
    return sorted(set(v for _, v in vals))


# Kreuz-Pruefung: Kasten-lemma_id gegen Lemma-lemma_id
KAST_ID_FEHL = []
lem_by_id = {x['lemma_id']: x for x in lem}
for w in KASTEN:
    t = [s.strip() for s in w['buch_latein'].split(',') if s.strip()]
    lid = w['lemma_id']
    x = lem_by_id.get(lid)
    if x is None or nfc(nennform(x)) != nfc(t[0]):
        KAST_ID_FEHL.append((w['id'], lid, t[0], nennform(x) if x else None))

# ---------------- Auswertung 252 Verben
ausgabe_verben = []
cnt = collections.Counter()
widerspruch = []
for x in UNVOLLST:
    lid = x['lemma_id']
    pass_, fund, anh, kas, wort = perfekt_ppp(x)
    perf_vals = sicher_eindeutig(fund['perf'])
    ppp_vals = sicher_eindeutig(fund['ppp'])
    praes_vals = sicher_eindeutig(fund['praes'])
    eig = x['stammformen_voll']
    perf_eig = ink(toks(eig['angabe'])[2]) if len(toks(eig['angabe'])) > 2 else None
    ppp_eig = ink(toks(eig['angabe'])[3]) if len(toks(eig['angabe'])) > 3 else None
    for vals in (perf_vals, ppp_vals):
        if any(_lage(vals[0], v) == 'verschieden' for v in vals[1:]):
            cnt['innerer_widerspruch_Anhang_Kasten'] += 1
        elif len(vals) > 1:
            cnt['innerer_nur_laenge_Anhang_Kasten'] += 1
    hat_perf = bool(perf_vals)
    hat_ppp = bool(ppp_vals)
    if hat_perf and hat_ppp:
        status = 'geschlossen'
    elif hat_perf and not hat_ppp:
        status = 'offen_PPP'
    elif hat_ppp and not hat_perf:
        status = 'offen_Perfekt'
    else:
        status = 'offen_beide'
    # Ein Widerspruch: Anhang/Kasten nennt Perfekt, das Lemma eigene Angabe anders
    if perf_eig and perf_vals and perf_eig not in perf_vals:
        widerspruch.append((lid, nennform(x), 'Perfekt', perf_eig, perf_vals, [_lage(perf_eig, v) for v in perf_vals]))
    if ppp_eig and ppp_vals and ppp_eig not in ppp_vals:
        widerspruch.append((lid, nennform(x), 'PPP', ppp_eig, ppp_vals, [_lage(ppp_eig, v) for v in ppp_vals]))
    cnt['status_' + status] += 1
    cnt['pass_' + str(pass_) + ('_treffer' if (anh or kas) else '_kein_treffer')] += 1
    if pass_ == 2 and (hat_perf or hat_ppp):
        cnt['geschlossen_oder_teil_nur_ohne_laenge'] += 1
    if not eig.get('angabe') or not toks(eig['angabe']):
        pass
    ausgabe_verben.append(dict(
        lemma_id=lid, nennform=nennform(x), klasse=klassen[lid], stufe=eig['stufe'], angabe_bestand=eig['angabe'],
        pass_=pass_, status=status,
        perfekt_quellen=fund['perf'], ppp_quellen=fund['ppp'], praesens_quellen=fund['praes'],
        wortschatzzeile=[w['buch_latein'] for w, _ in wort],
        kasten_ids=[w['id'] for w, _ in kas],
    ))

# Wortschatzzeile gegen Anhang/Kasten (alle Verben mit Treffer, nicht nur die 252)
WIDERSPRUCH_ALLE = []
WORT_UNKLAR = 0
def _lage(a, b):
    if nfc(a) == nfc(b):
        return 'gleich'
    return 'nur_Laenge_oder_Akzent' if ohne_laenge(a) == ohne_laenge(b) else 'verschieden'
for x in verben:
    n = nennform(x)
    wort = [w for w in WORT_BY_LEMMA.get(x['lemma_id'], []) if w['buch_latein'] and teile(w['buch_latein'])[0] == n]
    if not wort:
        continue
    if any(wortzeile_unklar(w['buch_latein']) for w in wort):
        WORT_UNKLAR += 1
        continue
    t = teile(wort[0]['buch_latein'])
    for b, r in ANH_INDEX.get(nfc(n), []):
        if len(t) >= 3 and r['perfekt'] and _lage(t[2], ink(r['perfekt'])) != 'gleich':
            WIDERSPRUCH_ALLE.append((x['lemma_id'], n, 'Perfekt', 'Wortschatz=' + t[2], 'Anhang B%d=%s' % (b, ink(r['perfekt'])), _lage(t[2], ink(r['perfekt']))))
        if len(t) >= 4 and ANH_PPP_VORHANDEN[b] and gueltig(ink(r.get('ppp') or '')) and _lage(t[3], ink(r['ppp'])) != 'gleich':
            WIDERSPRUCH_ALLE.append((x['lemma_id'], n, 'PPP', 'Wortschatz=' + t[3], 'Anhang B%d=%s' % (b, ink(r['ppp'])), _lage(t[3], ink(r['ppp']))))
    for w, kt in KAST_INDEX.get(nfc(n), []):
        if len(t) >= 3 and len(kt) >= 3 and _lage(t[2], kt[2]) != 'gleich':
            WIDERSPRUCH_ALLE.append((x['lemma_id'], n, 'Perfekt', 'Wortschatz=' + t[2], 'Kasten=' + kt[2], _lage(t[2], kt[2])))
        if len(t) >= 4 and len(kt) >= 4 and _lage(t[3], kt[3]) != 'gleich':
            WIDERSPRUCH_ALLE.append((x['lemma_id'], n, 'PPP', 'Wortschatz=' + t[3], 'Kasten=' + kt[3], _lage(t[3], kt[3])))

# Lemma-Kennung der Wortschatzzeile vs. Anhang: Kennungen ohne Treffer zaehlen
# ---------------- Substantive ohne Genitiv (11) und Sonderfall
subst_luecke = [x for x in lem if x['wortart'] == 'substantiv' and noun_klasse(x) != 'LESBAR']
assert len(subst_luecke) == 11, len(subst_luecke)

def textsuche(begriff):
    """Sucht das Nominativ-Lemma in Band-Dateien und Wortschatz (nur lesend)."""
    import glob
    treffer = []
    for f in sorted(glob.glob(ROOT + '/band[123]/**/*.json', recursive=True)):
        s = nfc(open(f, encoding='utf-8').read())
        n = s.count(begriff)
        if n:
            treffer.append((os.path.relpath(f, ROOT), n))
    wt = [w for w in W if begriff in nfc(w.get('buch_latein') or '')]
    return treffer, [(w['id'], w['buch_latein']) for w in wt]

SUBST = []
for x in subst_luecke:
    nom = re.split(r'[ ,]', haupt(x['stammformen_voll']['angabe']))[0]
    dateien, wort = textsuche(nfc(nom))
    SUBST.append(dict(lemma_id=x['lemma_id'], nominativ=nom, angabe_bestand=x['stammformen_voll']['angabe'],
                      grund=noun_klasse(x), dateien_treffer=dateien, wortschatz_zeilen=wort))

# ---------------- 49 Verbangaben mit Sonderzeichen
SON = []
for x in SONDER:
    a = x['stammformen_voll']['angabe']
    art = sonderzeichen(a)
    lid = x['lemma_id']
    SON.append(dict(lemma_id=lid, nennform=nennform(x), angabe=a, muster=art, klasse=klassen[lid],
                    in_252=klassen[lid] != 'LESBAR'))
son_muster = collections.Counter(s['muster'] for s in SON)
son_in252 = sum(1 for s in SON if s['in_252'])
# Abgleich der 49 mit Anhang/Kasten (Pass 1/2)
SON_ABGLEICH = collections.Counter()
for s in SON:
    x = lem_by_id[s['lemma_id']]
    pass_, fund, anh, kas, wort = perfekt_ppp(x)
    s['quelle_gefunden'] = bool(anh or kas)
    s['perf_ppp_aus_quelle'] = bool(sicher_eindeutig(fund['perf'])) and bool(sicher_eindeutig(fund['ppp']))
    SON_ABGLEICH['mit_quelle' if s['quelle_gefunden'] else 'ohne_quelle'] += 1
    if s['perf_ppp_aus_quelle']:
        SON_ABGLEICH['perf_und_ppp_aus_quelle'] += 1

# ---------------- Ausgabe JSON
erg = dict(
    stand='2026-12-13',
    eingaben=dict(
        lemmata=len(lem), woerter=len(W), anhang=dict((str(b), len(ANH[b])) for b in ANH),
        kasten_stammform=len(KASTEN), kasten_je_band=dict(collections.Counter(str(w['band']) for w in KASTEN)),
        anhang_dateien={str(b): ANH[b][0]['_quelle'] for b in ANH},
    ),
    verben=dict(
        klassen=dict(zaehl), unvollstaendig=len(UNVOLLST),
        pass1_treffer=sum(1 for v in ausgabe_verben if v['pass_'] == 1 and (v['perfekt_quellen'] or v['ppp_quellen'] or v['praesens_quellen'] or v['kasten_ids'])),
        kasten_lemma_id_fehl=KAST_ID_FEHL,
        unpersoenlich_anhang_zeilen_ausgeschlossen=len(UNPERS_AUSGESCHLOSSEN),
        status=dict((k[7:], v) for k, v in cnt.items() if k.startswith('status_')),
        pass_zaehl=dict((k, v) for k, v in cnt.items() if k.startswith('pass_')),
        widerspruch_lemma_eigen=widerspruch,
        widerspruch_wortschatz_anhang_kasten=WIDERSPRUCH_ALLE,
        wortschatzzeilen_unklar_nicht_verglichen=WORT_UNKLAR,
        einzelfaelle=ausgabe_verben,
    ),
    substantive_ohne_genitiv=SUBST,
    verbangaben_sonderzeichen=dict(gesamt=len(SONDER), muster=dict(son_muster), in_252=son_in252, abgleich=dict(SON_ABGLEICH), einzelfaelle=SON),
)
os.makedirs(AUS, exist_ok=True)
json.dump(erg, open(AUS + '/stammformen_luecke.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(ausgabe_verben), dict(cnt))
