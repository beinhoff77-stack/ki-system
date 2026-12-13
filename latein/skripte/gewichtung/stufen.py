import json, unicodedata, collections, random, re, os, sys
B = '/home/claude/latein/'
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return s.replace('v', 'u').replace('j', 'i')

lem = json.load(open(B + 'bestand/lemmata.json', encoding='utf8'))
LEM = {x['lemma_id']: x for x in lem['lemmata']}
ab = json.load(open(B + 'plan/wortschatz_abgleich_kernlisten.json', encoding='utf8'))
AB = {x['lemma_id']: x for x in ab['adeamus_lemmata']}
wo = json.load(open(B + 'bestand/woerter.json', encoding='utf8'))
dcc_rows = {}
for line in open('/home/claude/skripte/kernwortschatz/dcc_roh.tsv', encoding='utf8'):
    p = line.rstrip('\n').split('|')
    if len(p) >= 4:
        dcc_rows.setdefault(int(p[-1]), []).append(p[0])

SCHLUESSEL = {1: 'Kern', 2: 'wichtig', 3: 'Rand'}
CLOSED = {'praeposition', 'konjunktion', 'subjunktion', 'pronomen', 'adverb/praeposition'}
PARTIKEL = {'partikel', 'interjektion'}
FUNKTIONSVERBEN = {'L-esse', 'L-posse', 'L-velle', 'L-nolle', 'L-malle', 'L-ire', 'L-ferre', 'L-fieri'}

# (b) Musterwörter aus den Formentabellen (Konsens-Dateien Band 1-3, Feld "musterwort"/Tabellentitel), von Hand auf Lemma-Ebene gesammelt
MUSTER_GRUND = ['domina', 'dominus', 'verbum', 'ager', 'homō', 'nōmen', 'vestis', 'urbs', 'mare', 'vīs', 'rēs', 'exercitus', 'domus',
                'bonus', 'pulcher', 'ingēns', 'brevis', 'ācer', 'dīves',
                'vocāre', 'monēre', 'audīre', 'agere', 'capere', 'patior', 'esse', 'posse', 'velle', 'nōlle', 'mālle', 'īre', 'ferre', 'fierī',
                'ego', 'tū', 'is', 'quī', 'quis', 'nūllus', 'ūnus', 'trēs', 'hic', 'ille', 'iste', 'īdem', 'ipse', 'aliquis', 'quīdam', 'nēmō', 'nihil', 'quīcumque',
                'meus', 'tuus', 'noster', 'vester', 'suus']
# Dichtersprache-Verdacht (fachliche Setzung, siehe md): Rang <=300 nur wegen Dichter-Korpus
DICHTER = {'L-fatum': 'Dichterwort (Vergil/Ovid-lastig)', 'L-umbra': 'Dichterwort', 'L-carmen': 'Dichterwort', 'L-ferus': 'Dichterwort (ferus/fera)'}
# Wortfamilien-Hinweise (Stufe NICHT geändert, nur gekennzeichnet): Form gehört zu häufigem Wort, das als eigenes Lemma anders geführt wird
FAMILIE = {'L-serva': 'servus', 'L-primo': 'prīmus (DCC 91, bei uns kein Lemma)', 'L-primum': 'prīmus (DCC 91, bei uns kein Lemma)',
           'L-domum': 'domus (DCC 73)', 'L-domi': 'domus (DCC 73)', 'L-multo': 'multus', 'L-superior': 'superus (DCC 99, kein Lemma)',
           'L-supremus': 'superus (DCC 99, kein Lemma)', 'L-inferior': 'īnferus', 'L-futurus': 'esse', 'L-propius': 'prope',
           'L-cenare': 'cena', 'L-maxime': 'magnus/maximus', 'L-facile': 'facilis', 'L-sanare': 'sānus', 'L-vastare': 'vastus',
           'L-philosophari': 'philosophus/philosophia (Wortgruppe)', 'L-philosophia': 'philosophus/philosophari (Wortgruppe)',
           'L-philosophus': 'philosophia/philosophari (Wortgruppe)', 'L-constat': 'cōnstāre (KWS, DCC 731)', 'L-verum': 'vērus/vērō',
           'L-conscius': 'scīre', 'L-cito': 'citus', 'L-sero': 'sērus', 'L-valetudo': 'valēre', 'L-iustitia': 'iūstus', 'L-diligentia': 'dīligēns'}
# (d) Sachwortschatz Römerleben/Kultur (Kennzeichnung, Stufe nicht geändert), Eigennamen-nahe
SACH = ['theatrum', 'ludus', 'gladiator', 'bestia', 'tunica', 'toga', 'vicus', 'lectus', 'aquaeductus', 'thermae', 'statua', 'columna', 'oliva',
        'panis', 'auspicium', 'oraculum', 'cella', 'fossa', 'crux', 'ecclesia', 'libellus', 'forum', 'villa', 'senator', 'consul', 'tribunus', 'legio',
        'templum', 'sacerdos', 'taberna', 'insula', 'hortus', 'porta', 'senatus', 'provincia', 'ara', 'vinum', 'mercator', 'cena', 'imperator', 'orator',
        'sacrificium', 'triumphus', 'ianua', 'atrium', 'servus', 'serva', 'domina', 'dominus', 'libertus', 'patronus', 'cliens', 'mensa', 'cubiculum',
        'christianus', 'venenum', 'versus', 'oppidum', 'urbs', 'murus', 'miles']
ZAHL = {'L-unus', 'L-tres', 'L-sex', 'L-novem', 'L-mille', 'L-centum'}  # 1-12, 100, 1000 (Tabelle 4.1/4.2 Adeamus)

# Wendungen
nl = lem['nicht_lemmatisiert']
kasten = {}
for x in wo:
    if x['art'] == 'kasten_stammform' and x.get('lemma_id'):
        kasten[x['lemma_id']] = x['id']
muster_ids = {}
G = collections.defaultdict(list)
for lid, x in LEM.items():
    G[norm(x['grundform'])].append(lid)
EXTRA = {'patior': ['L-pati'], 'quis': ['L-quis'], 'aliquis': ['L-aliquis']}
for m in MUSTER_GRUND:
    ids = G.get(norm(m), []) or EXTRA.get(m, [])
    for i in ids:
        muster_ids[i] = m
MUSTER_FEHLT = [m for m in MUSTER_GRUND if not (G.get(norm(m)) or EXTRA.get(m))]

def eff_rank(il):
    if il['DCC-1000'] is not None: return il['DCC-1000'], 'DCC'
    if il['RLP-500'] is not None: return il['RLP-500'], 'RLP'
    return None, None

def basis(il):
    r, q = eff_rank(il)
    kws, ocr = bool(il['KWS-900']), bool(il['OCR-AS'])
    schul = kws or ocr
    unabh = (r is not None) + kws + ocr
    if r is not None and ((r <= 300 and schul) or (r <= 500 and kws and ocr)):
        return 1, 'Rang %s<=300 und mind. 1 Schulliste' % r if r <= 300 else 'Rang %s<=500 und KWS+OCR' % r, unabh
    if r is not None and r <= 1000: return 2, ('Rang %d<=1000' % r) + ('' if schul else ' (nur Häufigkeitsliste, keine Schulliste)') + (' [RLP-Ersatzrang]' if q == 'RLP' else ''), unabh
    if kws or ocr: return 2, 'nur Schulliste(n): ' + '+'.join(n for n, v in (('KWS', kws), ('OCR', ocr)) if v) + ', kein Häufigkeitsrang', unabh
    return 3, 'in keiner Liste', unabh

def dcc_alias(grund, rank):
    if rank is None: return False
    rows = dcc_rows.get(rank, [])
    for h in rows:
        alts = [a.strip() for a in re.split(r'\bor\b', h)]
        if len(alts) > 1:
            first = norm(alts[0].split()[0])
            g = norm(grund)
            if g != first and any(norm(a.split()[0]) == g for a in alts[1:]): return True
    return False

def bewerte(lid, grund, wortart, il, ist_dcc_wortart=None, status_unsicher=False, homonym=False, sicher_mittel=False):
    st, gr, unabh = basis(il)
    r, q = eff_rank(il)
    sond, ug = [], []
    stufe_basis = st
    grund_t = [gr]
    # (a) Funktionswörter
    art = wortart
    closed = art in CLOSED or (ist_dcc_wortart in ('Preposition', 'Conjunction', 'Pronoun'))
    if lid in FUNKTIONSVERBEN:
        sond.append('funktionswort');
        if st != 1: st = 1; grund_t.append('Funktionsverb esse/posse/velle/nolle/malle/ire/ferre/fieri -> Stufe 1')
    elif closed:
        sond.append('funktionswort')
        if st != 1 and (r is not None or il['KWS-900'] or il['OCR-AS']):
            st = 1; grund_t.append('Signalwort (Präp./Konj./Subj./Pronomen), in mind. einer Liste -> Stufe 1')
        elif st == 3:
            st = 2; grund_t.append('Signalwort ohne Listentreffer -> mind. Stufe 2'); ug.append('Funktionswort ohne Listentreffer')
    elif art in PARTIKEL:
        sond.append('funktionswort_partikel')
        if st == 3: st = 2; grund_t.append('Partikel/Satzwort -> mind. Stufe 2'); ug.append('Partikel ohne Listentreffer, Stufe 2 ist Setzung')
    # (b) Muster
    if lid in muster_ids and wortart != 'adverb':
        sond.append('musterwort:' + muster_ids[lid])
        if st == 3: st = 2; grund_t.append('Musterwort der Formentabellen -> mind. Stufe 2')
    # (c) Dichter
    if lid in DICHTER and st == 1:
        sond.append('dichtersprache'); st = 2; grund_t.append('Rang vermutlich durch Dichterkorpus erhöht (%s) -> Stufe 2' % DICHTER[lid]); ug.append('Dichtersprache-Setzung')
    # (d)
    if lid in ZAHL or art == 'numerale':
        sond.append('zahlwort')
        if lid in ZAHL and st == 3: st = 2; grund_t.append('Kardinalzahl 1-12/100/1000 (Tabelle 4) -> mind. Stufe 2')
    if grund.split()[0] and (grund[:1].isupper()): sond.append('eigenname_nah')
    base = norm(grund)
    if lid in ('L-christianus', 'L-romanus'): sond.append('eigenname_nah')
    if any(norm(s) == base for s in SACH): sond.append('sachwortschatz')
    if lid in kasten: sond.append('stammform_kasten')
    # unsicher
    if status_unsicher: ug.append('DCC-Zuordnung unsicher (Homonym/Alias/Plural/Wortart)')
    if homonym: ug.append('Homonym (-1/-2)')
    if q == 'RLP': ug.append('Rang nur aus RLP-500 (Homonym-/Zuordnungslücke in DCC)')
    if sicher_mittel: ug.append('Lemmabildung im Bestand "mittel"')
    if lid in FAMILIE:
        ug.append('Wortfamilie: gehört zu ' + FAMILIE[lid] + ' (Stufe nicht angepasst, bitte prüfen)'); sond.append('wortfamilie')
    if r is not None and dcc_alias(grund, il['DCC-1000']): ug.append('DCC-Rang stammt von Alternativform in "x or y"-Zeile')
    if r is not None and unabh == 1 and r <= 300: ug.append('hoher Rang, aber keine Schulliste bestätigt')
    return st, stufe_basis, '; '.join(grund_t), unabh, sond, ug

if __name__ == '__main__':
    out = []
    for x in lem['lemmata']:
        lid = x['lemma_id']; a = AB[lid]; il = a['in_listen']
        st, sb, gr, unabh, sond, ug = bewerte(lid, x['grundform'], x['wortart'], il,
            status_unsicher=('unsicher' in (a.get('englisch_status') or '')),
            homonym=bool(re.search(r'-\d$', lid)), sicher_mittel=(x['sicherheit'] != 'hoch'))
        r, q = eff_rank(il)
        ei = x['erste_einfuehrung']
        out.append({'lemma_id': lid, 'grundform': x['grundform'], 'wortart': x['wortart'], 'bedeutung': x['bedeutungen_gesamt'][0]['deutsch'] if x['bedeutungen_gesamt'] else '',
                    'band': ei['band'], 'lektion': ei['lektion'], 'stufe': st, 'stufe_name': SCHLUESSEL[st], 'stufe_nur_rangregel': sb, 'grund': gr,
                    'dcc_rang': il['DCC-1000'], 'rlp_rang': il['RLP-500'], 'listen': {'DCC': il['DCC-1000'] is not None, 'RLP500': il['RLP-500'] is not None, 'KWS900': bool(il['KWS-900']), 'OCR_AS': bool(il['OCR-AS'])},
                    'unabhaengige_quellen': unabh, 'sonderfall': sond, 'unsicher': bool(ug), 'unsicher_gruende': ug,
                    'homonym': bool(re.search(r'-\d$', lid))})
    json.dump(out, open('/home/claude/skripte/gewichtung/zwischen_lemmata.json', 'w'), ensure_ascii=False)
    c = collections.Counter(o['stufe'] for o in out)
    print(c, MUSTER_FEHLT, len(muster_ids))
    print(collections.Counter(o['stufe_nur_rangregel'] for o in out))
