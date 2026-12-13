#!/usr/bin/env python3
# Aufruf: python3 -I /home/claude/skripte/formen_b1/erzeuge_formen.py
# Formen-Erzeugung Band 1, Lektion 1-12 (Erweiterung der Probe L1-L3). Nur Standardbibliothek, nur lesend auf bestand/.
# Schreibt: /home/claude/latein/plan/formen_erzeugung/formen_L01-L12.json
# Alle Endungen/Sonderformen stammen aus Bestandstabellen (lernziele.json, Feld formen; Anhang S.240-249 in
# band1/formen/band1_formen_buch_konsens.json) oder Regeltexten der Schritte. Was der Bestand nicht hergibt -> Luecke.
import json, os, re, unicodedata

ROOT = '/home/claude/latein'
BESTAND = ROOT + '/bestand'
AUS = ROOT + '/plan/formen_erzeugung'
MAXL = 12
STATUS = 'erzeugt, nur gegen Bestandstabellen getestet'


def nfc(s):
    return unicodedata.normalize('NFC', s)


def laden(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


# ---------------------------------------------------------------- Regeldaten (aus Bestandstabellen abgelesen)
# a-/o-Deklination: Nom/Akk/Vok L1-L3 (wie Probe); Dat G-B1-L06-G1F, Gen G-B1-L07-G1F, Abl G-B1-L08-G1F (Endungstabellen + Musterwoerter)
KASUS_ENDUNG = {
    'a':   {'nom_sg': 'a',  'nom_pl': 'ae', 'akk_sg': 'am', 'akk_pl': 'ās', 'vok_sg': 'a',
            'dat_sg': 'ae', 'dat_pl': 'īs', 'gen_sg': 'ae', 'gen_pl': 'ārum', 'abl_sg': 'ā', 'abl_pl': 'īs'},
    'o_m': {'nom_sg': 'us', 'nom_pl': 'ī',  'akk_sg': 'um', 'akk_pl': 'ōs', 'vok_sg': 'e',
            'dat_sg': 'ō',  'dat_pl': 'īs', 'gen_sg': 'ī',  'gen_pl': 'ōrum', 'abl_sg': 'ō', 'abl_pl': 'īs'},
    'o_n': {'nom_sg': 'um', 'nom_pl': 'a',  'akk_sg': 'um', 'akk_pl': 'a',  'vok_sg': 'um',
            'dat_sg': 'ō',  'dat_pl': 'īs', 'gen_sg': 'ī',  'gen_pl': 'ōrum', 'abl_sg': 'ō', 'abl_pl': 'īs'},
}
# konsonantische Deklination: L5-G1F (Nom/Akk), L6-G1F (Dat), L7-G1F (Gen), L8-G1F (Abl), L8-G+F (Neutra)
KONS_ENDUNG = {'gen_sg': 'is', 'dat_sg': 'ī', 'akk_sg': 'em', 'abl_sg': 'e',
               'nom_pl': 'ēs', 'gen_pl': 'um', 'dat_pl': 'ibus', 'akk_pl': 'ēs', 'abl_pl': 'ibus'}
KONS_ENDUNG_N = {'nom_pl': 'a', 'akk_pl': 'a'}   # Neutra: Nom=Akk Sg = Nennform, Pl. -a (L8-G+F)

SCHRITT_AO = {'nom_sg': 'G-B1-L01-G2F', 'nom_pl': 'G-B1-L01-G4F', 'vok_sg': 'G-B1-L02-G1F',
              'akk_sg': 'G-B1-L03-G2F', 'akk_pl': 'G-B1-L03-G2F',
              'dat_sg': 'G-B1-L06-G1F', 'dat_pl': 'G-B1-L06-G1F', 'gen_sg': 'G-B1-L07-G1F', 'gen_pl': 'G-B1-L07-G1F',
              'abl_sg': 'G-B1-L08-G1F', 'abl_pl': 'G-B1-L08-G1F'}
SCHRITT_KONS = {'nom_sg': 'G-B1-L05-G1F', 'nom_pl': 'G-B1-L05-G1F', 'akk_sg': 'G-B1-L05-G1F', 'akk_pl': 'G-B1-L05-G1F',
                'dat_sg': 'G-B1-L06-G1F', 'dat_pl': 'G-B1-L06-G1F', 'gen_sg': 'G-B1-L07-G1F', 'gen_pl': 'G-B1-L07-G1F',
                'abl_sg': 'G-B1-L08-G1F', 'abl_pl': 'G-B1-L08-G1F'}
SCHRITT_KONS_N_PL = 'G-B1-L08-G+F'
SCHRITT_ADJ = 'G-B1-L11-G1F'
SCHRITT_ADJ_ER = 'G-B1-L11-G2F'
KATEGORIE_SCHRITT = {  # Verben (Praesens, Inf., Imp.)
    'inf': {'a': 'G-B1-L01-G1F', 'e': 'G-B1-L01-G1F', 'i': 'G-B1-L02-G3F', 'k': 'G-B1-L04-G1F', 'ki': 'G-B1-L04-G2F'},
    'p3': {'a': 'G-B1-L01-G3Fa', 'e': 'G-B1-L01-G3Fa', 'i': 'G-B1-L02-G3F', 'k': 'G-B1-L04-G1F', 'ki': 'G-B1-L04-G2F'},
    'p12': {'a': 'G-B1-L03-G1F', 'e': 'G-B1-L03-G1F', 'i': 'G-B1-L03-G1F', 'k': 'G-B1-L04-G1F', 'ki': 'G-B1-L04-G2F'},
    'imp': {'a': 'G-B1-L02-G2F', 'e': 'G-B1-L02-G2F', 'i': 'G-B1-L02-G3F', 'k': 'G-B1-L04-G1F', 'ki': 'G-B1-L04-G2F'},
}
KASUS_NAME = {'nom': 'Nom.', 'gen': 'Gen.', 'dat': 'Dat.', 'akk': 'Akk.', 'abl': 'Abl.', 'vok': 'Vok.'}
GENUS_VON_DEKL = {'a': 'f', 'o_m': 'm', 'o_n': 'n'}
KURZ = {'ā': 'a', 'ē': 'e', 'ī': 'i', 'ō': 'o', 'ū': 'u'}
KASUS_REIHE = ['nom_sg', 'nom_pl', 'akk_sg', 'akk_pl', 'vok_sg', 'dat_sg', 'dat_pl', 'gen_sg', 'gen_pl', 'abl_sg', 'abl_pl']
KLASSE_NAME = {'a': 'a-Deklination', 'o_m': 'o-Deklination (m)', 'o_n': 'o-Deklination (n)',
               'kons_mf': 'kons. Deklination (m/f)', 'kons_n': 'kons. Deklination (n)'}


def kuerzen(s):
    return s[:-1] + KURZ.get(s[-1], s[-1])


def seg_str(seg):
    return '-'.join(seg)


def form_str(seg):
    return ''.join(seg)


def ohne_laenge(s):
    s = unicodedata.normalize('NFD', s)
    return unicodedata.normalize('NFC', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))


# ---------------------------------------------------------------- Verben (a/e/i wie Probe; kons.)
def verb_segmente(klasse, stamm_lang, kat):
    """a/e/i: stamm_lang = Infinitivstamm mit Laengenzeichen. k/ki: stamm = Stamm ohne -ere (col-, cup-)."""
    if klasse in ('k', 'ki'):
        st = stamm_lang
        pst = st + 'i' if klasse == 'ki' else st      # cupi- (i-Erweiterung)
        if kat == 'inf':
            return [st, 'e', 're']                      # col-e-re (Anhang S.247: ag-e-re; Tabelle L4 druckt Breve)
        if kat == 'p1_sg':
            return [pst, 'ō']
        if klasse == 'k':
            return {'p2_sg': [st, 'i', 's'], 'p3_sg': [st, 'i', 't'], 'p1_pl': [st, 'i', 'mus'], 'p2_pl': [st, 'i', 'tis'],
                    'p3_pl': [st, 'u', 'nt'], 'imp_sg': [st + 'e'], 'imp_pl': [st, 'i', 'te']}[kat]
        return {'p2_sg': [pst, 's'], 'p3_sg': [pst, 't'], 'p1_pl': [pst, 'mus'], 'p2_pl': [pst, 'tis'],
                'p3_pl': [pst, 'u', 'nt'], 'imp_sg': [st + 'e'], 'imp_pl': [pst, 'te']}[kat]
    kurz = kuerzen(stamm_lang)
    if kat == 'inf':
        return [stamm_lang, 're']
    if kat == 'p3_sg':
        return [kurz, 't']
    if kat == 'p3_pl':
        return [kurz, 'u', 'nt'] if klasse == 'i' else [kurz, 'nt']
    if kat == 'p1_sg':
        return [stamm_lang[:-1], 'ō'] if klasse == 'a' else [kurz, 'ō']
    if kat == 'p2_sg':
        return [stamm_lang, 's']
    if kat == 'p1_pl':
        return [stamm_lang, 'mus']
    if kat == 'p2_pl':
        return [stamm_lang, 'tis']
    if kat == 'imp_sg':
        return [stamm_lang]
    if kat == 'imp_pl':
        return [stamm_lang, 'te']
    raise ValueError(kat)


VERB_KATS = [
    ('inf', 'inf', None, None, 'Inf. Präs. Akt.'),
    ('p3_sg', 'p3', 3, 'Sg.', 'Präs. Ind. Akt.'),
    ('p3_pl', 'p3', 3, 'Pl.', 'Präs. Ind. Akt.'),
    ('p1_sg', 'p12', 1, 'Sg.', 'Präs. Ind. Akt.'),
    ('p2_sg', 'p12', 2, 'Sg.', 'Präs. Ind. Akt.'),
    ('p1_pl', 'p12', 1, 'Pl.', 'Präs. Ind. Akt.'),
    ('p2_pl', 'p12', 2, 'Pl.', 'Präs. Ind. Akt.'),
    ('imp_sg', 'imp', 2, 'Sg.', 'Imp. Präs. Akt.'),
    ('imp_pl', 'imp', 2, 'Pl.', 'Imp. Präs. Akt.'),
]
# Imperativ irregulaer (Bestand L49-Ue7: dic!, fac!): in L1-12 nicht eingefuehrt -> nicht erzeugen (Luecke)
IMP_AUSNAHME = {'L-dicere', 'L-facere'}


def verb_struktur(kat, person, num, text):
    n = None if num is None else ('sg' if num == 'Sg.' else 'pl')
    if person is None:
        return text, dict(modus='Infinitiv', tempus='Präsens', genus_verbi='Aktiv')
    if kat.startswith('imp'):
        return '%s %s' % (text, num), dict(person=2, numerus=n, tempus='Präsens', modus='Imperativ', genus_verbi='Aktiv')
    return '%d. P. %s %s' % (person, num, text), dict(person=person, numerus=n, tempus='Präsens', modus='Indikativ', genus_verbi='Aktiv')


def klasse_verb_regulaer(inf, erste):
    """Klasse aus Infinitiv (+ 1. Sg.). Rueckgabe (klasse, stamm) oder (None, grund)."""
    for suf, k in (('āre', 'a'), ('ēre', 'e'), ('īre', 'i')):
        if inf.endswith(suf):
            return k, inf[:-2]
    if inf.endswith('ere'):
        stamm = inf[:-3]
        if erste is None:
            return None, 'kons. Konjugation: ohne 1. P. Sg. nicht von i-Erweiterung unterscheidbar'
        e = ohne_akzent(erste)
        if e == stamm + 'iō':
            return 'ki', stamm
        if e == stamm + 'ō':
            return 'k', stamm
        return None, 'kons. Konjugation: 1. P. Sg. "%s" passt nicht zum Infinitivstamm' % erste
    return None, 'Klasse nicht aus Infinitiv ableitbar'


AKZENT = str.maketrans({'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u'})


def ohne_akzent(s):
    return nfc(s).translate(AKZENT)


# ---------------------------------------------------------------- Wortangaben lesen
def parse_nomen(buch):
    t = nfc(buch).strip()
    genpl = None
    m = re.search(r';\s*Gen\. Pl\.\s*(\S+)', t)
    if m:
        genpl = m.group(1)
        t = t[:m.start()].strip()
    pl_nur = '(Pl.)' in t
    t = t.replace('(Pl.)', '').strip()
    gm = re.search(r'\s(m/f|m|f|n)$', t)
    genus = gm.group(1) if gm else None
    if gm:
        t = t[:gm.start()].strip()
    teile = [p.strip() for p in t.split(',')]
    return dict(nenn=teile[0], gen=teile[1] if len(teile) > 1 else None, genus=genus, pl_nur=pl_nur, genpl=genpl)


def bestimme_nomen(p):
    """-> (dekl, stamm, hinweis) oder (None, grund, None). dekl: a, o_m, o_n, kons_mf, kons_n. Quelle der Ableitung wird mitgegeben."""
    n, g, gen = p['nenn'], p['gen'], p['genus']
    if g is None:
        if gen == 'f' and n.endswith('a'):
            return 'a', n[:-1], 'Klasse aus Nennform+Genus (Bestand nennt keinen Genitiv)'
        if gen == 'm' and n.endswith('us'):
            return 'o_m', n[:-2], 'Klasse aus Nennform+Genus (Bestand nennt keinen Genitiv)'
        if gen == 'n' and n.endswith('um'):
            return 'o_n', n[:-2], 'Klasse aus Nennform+Genus (Bestand nennt keinen Genitiv)'
        if gen == 'm' and p['pl_nur'] and n.endswith('ī'):
            return 'o_m', n[:-1], 'Plurale tantum auf -ī m: o-Deklination (Nom. Pl. -ī m nur dort belegt)'
        if gen == 'm' and n.endswith('or'):
            return 'kons_mf', n[:-2] + 'ōr', 'Stamm -ōr- nach Muster mercātor/ōrātor (Tabellen L5-G1F, L6-G1F) und Wortschatz-Genitiven (timōris, labōris, auctōris); Genitiv selbst steht nicht im Bestand'
        return None, 'Genitiv fehlt im Bestand, Klasse/Stamm nicht ableitbar (%s %s)' % (n, gen), None
    if g == '-ae' and n.endswith('a'):
        return 'a', n[:-1], 'Genitiv -ae aus Wortschatz'
    if g == '-ī' and gen == 'm' and n.endswith('us'):
        return 'o_m', n[:-2], 'Genitiv -ī aus Wortschatz'
    if g == '-ī' and gen == 'n' and n.endswith('um'):
        return 'o_n', n[:-2], 'Genitiv -ī aus Wortschatz'
    if g == '-ōrum' and gen == 'n' and n.endswith('a') and p['pl_nur']:
        return 'o_n', n[:-1], 'Plurale tantum, Gen. Pl. -ōrum aus Wortschatz'
    if g == '-is':
        return ('kons_n' if gen == 'n' else 'kons_mf'), n, 'Genitiv -is aus Wortschatz (Stamm = Nominativ)'
    if g.endswith('um') and '(' in g:
        return 'kons_mf', g.split('(')[0], 'Plurale tantum, Gen. Pl. aus Wortschatz'
    if g.endswith('is') and len(g) > 2:
        return ('kons_n' if gen == 'n' else 'kons_mf'), g[:-2], 'Stamm aus Genitiv des Wortschatzes'
    if g.endswith('ī') and gen == 'm' and not g.startswith('-'):
        return 'o_m', g[:-1], 'Stamm aus Genitiv des Wortschatzes (-er-Typ, Tabelle L11-G2F)'
    return None, 'Genitivangabe "%s" nicht auswertbar' % g, None


# ---------------------------------------------------------------- Generator
class Generator:
    def __init__(self, lektion_je_schritt, maxl=MAXL):
        self.lek = lektion_je_schritt
        self.maxl = maxl

    def lk(self, schritt):
        return self.lek[schritt]

    # ---- Substantive
    def nomen(self, nennform, genus, gen=None, pl_nur=False, genpl=None, buch=None):
        """Wie Probe: nomen(nennform, genus). Neu: gen (Genitivangabe), pl_nur, genpl. Rueckgabe (liste, dekl) oder (None, grund)."""
        p = dict(nenn=nennform, gen=gen, genus=genus, pl_nur=pl_nur, genpl=genpl)
        return self.nomen_p(p)

    def nomen_p(self, p):
        dekl, stamm, hinweis = bestimme_nomen(p)
        if dekl is None:
            return None, stamm
        out = []
        n = p['nenn']
        kons = dekl.startswith('kons')
        for kat in KASUS_REIHE:
            if kat == 'vok_sg' and kons:
                continue   # Bestand: Vokativ nur fuer a-/o-Deklination (L2-G1F)
            if p['pl_nur'] and kat.endswith('_sg'):
                continue
            if kons:
                if kat == 'nom_sg':
                    seg = [n]
                elif kat == 'akk_sg' and dekl == 'kons_n':
                    seg = [n]
                elif kat in ('nom_pl', 'akk_pl') and dekl == 'kons_n':
                    seg = [stamm, KONS_ENDUNG_N[kat]]
                else:
                    seg = [stamm, KONS_ENDUNG[kat]]
                if dekl == 'kons_n' and kat in ('nom_pl', 'akk_pl'):
                    schritt = SCHRITT_KONS_N_PL
                else:
                    schritt = SCHRITT_KONS[kat]
                genus_f = p['genus']
                varianten = [seg]
                if kat == 'gen_pl':
                    gp = p['genpl']
                    if gp:
                        if gp != stamm + 'ium':
                            return None, 'Gen. Pl. "%s" passt nicht zum Stamm %s' % (gp, stamm)
                        varianten = [[stamm, 'ium']]
                    elif p['gen'] and '(' in p['gen']:    # parent(i)um: beide Formen
                        varianten = [[stamm, 'um'], [stamm, 'ium']]
                lek = self.lk(schritt)
                if lek > self.maxl:
                    continue
                kasus, num = kat.split('_')
                for vi, sg in enumerate(varianten):
                    d = dict(kat=kat, seg=sg, bestimmung='%s %s' % (KASUS_NAME[kasus], 'Sg.' if num == 'sg' else 'Pl.'),
                             struktur=dict(kasus=kasus, numerus=num, genus=genus_f), ab_lektion=lek, ab_schritt=schritt)
                    if len(varianten) > 1:
                        d['hinweis'] = 'Gen. Pl. im Wortschatz als parent(i)um angegeben: beide Formen erzeugt'
                    out.append(d)
                continue
            end = KASUS_ENDUNG[dekl][kat]
            schritt = SCHRITT_AO[kat]
            lek = self.lk(schritt)
            if lek > self.maxl:
                continue
            kasus, num = kat.split('_')
            seg = [stamm, end]
            hw = None
            if dekl == 'o_m' and kat == 'nom_sg' and p['gen'] and not p['gen'].startswith('-'):
                # -er-Typ: puer/puerī (e bleibt), magister/magistrī (e faellt aus: magist-e-r, Tabelle L11-G2F)
                if n[:-2] + 'r' == stamm and n.endswith('er'):
                    seg = [n[:-2], 'e', 'r']
                else:
                    seg = [n]
            if dekl == 'o_m' and kat == 'nom_sg' and p['gen'] and p['gen'].endswith('ī') and not p['gen'].startswith('-'):
                pass
            if kat == 'vok_sg' and dekl == 'o_m' and n.endswith('ius'):
                seg = [stamm[:-1], 'ī']   # -ius: Tull-ī (Tabelle L2-G1F)
                hw = 'Vok. -ī nach Regeltext L2-G1F für Wörter auf -ius; Anwendung auf Gattungswörter (z. B. gladius) im Bestand nicht ausdrücklich belegt'
            if kat == 'vok_sg' and n == 'deus':
                continue   # deus: Vokativ im Bestand nicht belegt (Luecke), -e-Regel gilt nicht
            if kat == 'vok_sg' and dekl == 'o_m' and not n.endswith('us'):
                seg = [n] if not (n[:-2] + 'r' == stamm and n.endswith('er')) else [n[:-2], 'e', 'r']   # -er/vir: Vok = Nom (Regeltext L2-G1F "wie Nominativ")
            d = dict(kat=kat, seg=seg, bestimmung='%s %s' % (KASUS_NAME[kasus], 'Sg.' if num == 'sg' else 'Pl.'),
                     struktur=dict(kasus=kasus, numerus=num, genus=GENUS_VON_DEKL[dekl]), ab_lektion=lek, ab_schritt=schritt)
            if hw:
                d['hinweis'] = hw
            out.append(d)
        return out, dekl

    # ---- Adjektive a-/o-Deklination
    def adjektiv(self, buch):
        t = nfc(buch).strip()
        teile = [x.strip() for x in t.split(',')]
        nenn = teile[0]
        pl_nur = False
        if len(teile) == 3 and teile[1].startswith('-'):
            # bonus, -a, -um  oder  multī, -ae, -a
            if nenn.endswith('us'):
                stamm = nenn[:-2]
            elif nenn.endswith('ī') and teile[1] == '-ae' and teile[2] == '-a':
                stamm, pl_nur = nenn[:-1], True
            else:
                return None, 'Adjektivangabe nicht auswertbar: ' + t
        elif len(teile) == 3 and teile[1].endswith('a') and teile[2].endswith('um'):
            stamm = teile[1][:-1]      # pulcher, pulchra, pulchrum / miser, misera, miserum
            if teile[2] != stamm + 'um' or not (nenn == stamm or nenn[:-2] + 'r' == stamm):
                return None, 'Adjektivangabe widerspruechlich: ' + t
        else:
            return None, 'Adjektivangabe nicht auswertbar: ' + t
        er_typ = not nenn.endswith('us')
        schritt = SCHRITT_ADJ_ER if er_typ else SCHRITT_ADJ
        lek = self.lk(schritt)
        out = []
        if lek > self.maxl:
            return out, 'adj'
        for gen_, dekl in (('m', 'o_m'), ('f', 'a'), ('n', 'o_n')):
            for kat in KASUS_REIHE:
                if kat == 'vok_sg':
                    continue
                if pl_nur and kat.endswith('_sg'):
                    continue
                kasus, num = kat.split('_')
                seg = [stamm, KASUS_ENDUNG[dekl][kat]]
                if gen_ == 'm' and kat == 'nom_sg':
                    if nenn.endswith('us'):
                        seg = [stamm, 'us']
                    elif nenn == stamm:
                        seg = [nenn]
                    else:
                        seg = [nenn[:-2], 'e', 'r']   # pulch-e-r (Tabelle L11-G2F)
                out.append(dict(kat=kat + '_' + gen_, seg=seg,
                                bestimmung='%s %s %s' % (KASUS_NAME[kasus], 'Sg.' if num == 'sg' else 'Pl.', gen_),
                                struktur=dict(kasus=kasus, numerus=num, genus=gen_), ab_lektion=lek, ab_schritt=schritt))
        return out, 'adj'

    # ---- Verben a/e/i/k/ki
    def verb(self, infinitiv, erste=None, lemma_id=None):
        klasse, stamm = klasse_verb_regulaer(infinitiv, erste)
        if klasse is None:
            return None, stamm
        out = []
        for kat, sk, person, num, text in VERB_KATS:
            if kat.startswith('imp') and lemma_id in IMP_AUSNAHME:
                continue
            lek, schritt = self.ab_verb(sk, klasse)
            if lek > self.maxl:
                continue
            seg = verb_segmente(klasse, stamm, kat)
            best, struktur = verb_struktur(kat, person, num, text)
            out.append(dict(kat=kat, seg=seg, bestimmung=best, struktur=struktur, ab_lektion=lek, ab_schritt=schritt))
        return out, klasse

    def ab_verb(self, sk, klasse):
        s = KATEGORIE_SCHRITT[sk][klasse]
        return self.lek[s], s


# ---------------------------------------------------------------- Bestand lesen
def bestand_lesen():
    L = laden(BESTAND + '/lernziele.json')
    schritte = {e['id']: e for e in L if e['typ'] == 'schritt'}
    lek = {k: v['lektion'] for k, v in schritte.items()}
    W = laden(BESTAND + '/woerter.json')
    lem = {x['lemma_id']: x for x in laden(BESTAND + '/lemmata.json')['lemmata']}
    anhang = laden(ROOT + '/band1/formen/band1_formen_buch_konsens.json')
    return schritte, lek, W, lem, anhang


def eintraege(W, maxl):
    """lemma_id -> Liste der Lernwort-Eintraege (Band 1, Lektion <= maxl) in Bestandsreihenfolge; Reihenfolge der Lemmata = erstes Auftreten."""
    res, reihe = {}, []
    for w in W:
        if w['band'] == 1 and w['lektion'] <= maxl and w['art'] == 'lernwort' and w.get('lemma_id'):
            if w['lemma_id'] not in res:
                res[w['lemma_id']] = []
                reihe.append(w['lemma_id'])
            res[w['lemma_id']].append(w)
    return res, reihe


def nennform_und_genus(w):
    t = nfc(w['buch_latein']).strip()
    g = w.get('genus') or None
    if g and t.endswith(' ' + g):
        t = t[:-(len(g) + 1)].strip()
    return t, g


def bestes_eintrag(eintr, art):
    """Der aussagekraeftigste Eintrag bis maxl: Substantive/Verben mit Genitiv/1. Sg. (Komma), sonst der erste."""
    if art == 'substantiv' or art.startswith('verb') or art == 'adjektiv':
        mit = [w for w in eintr if ',' in w['buch_latein'] or ';' in w['buch_latein']]
        if mit:
            return mit[-1]
    return eintr[0]


# ---------------------------------------------------------------- Tabellen als Daten (Pronomen, esse, posse)
KASUS_ABK = {'Nom.': 'nom', 'Gen.': 'gen', 'Dat.': 'dat', 'Akk.': 'akk', 'Abl.': 'abl'}


def zelle_formen(z):
    """'ā mē/mēcum (von mir/mit mir)' -> ['mē','mēcum'] ; 'eī (iī)' wird vom Aufrufer behandelt."""
    z = nfc(z).strip()
    return z


def personal_zelle(z):
    z = re.sub(r'\s*\([^)]*\)\s*$', '', nfc(z)).strip()      # deutsche Klammer entfernen
    z = re.sub(r'^ā\s+', '', z)
    return [x.strip() for x in z.split('/') if x.strip()]


def is_zelle(z):
    """'eī (iī)' -> ['eī','iī'] ; 'eius' -> ['eius']  (Klammer enthaelt hier lateinische Nebenform)"""
    z = nfc(z).strip()
    m = re.match(r'^(\S+)\s*\((\S+)\)$', z)
    return [m.group(1), m.group(2)] if m else [z]


def rel_zelle(z):
    return [re.sub(r'\s*\([^)]*\)\s*$', '', nfc(z)).strip()]


PRON_LEMMA = {('1', 'sg'): 'L-ego', ('1', 'pl'): 'L-nos', ('2', 'sg'): 'L-tu', ('2', 'pl'): 'L-vos'}


def pronomen_formen(schritte, maxl):
    """Alle Pronomenformen aus den Lernziel-Tabellen. Rueckgabe: Liste von dicts (lemma_id, kat, form, ...)."""
    out = []
    # Personalpronomina 1./2. Person: G-B1-L10-G1F, Tabelle 0
    s = schritte['G-B1-L10-G1F']
    t = s['formen'][0]
    spalten = t['spalten']
    for r in t['zeilen']:
        kasus = KASUS_ABK[r[0]]
        for c in range(1, 5):
            person = '1' if c in (1, 2) else '2'
            num = 'sg' if c in (1, 3) else 'pl'
            for f in personal_zelle(r[c]):
                out.append(dict(lemma_id=PRON_LEMMA[(person, num)], kat='%s_%s' % (kasus, num), form=f, genus=None,
                                bestimmung='%s %s' % (KASUS_NAME[kasus], 'Sg.' if num == 'sg' else 'Pl.'),
                                struktur=dict(kasus=kasus, numerus=num, person=int(person)),
                                ab_lektion=s['lektion'], ab_schritt=s['id'], tab=(s['id'], 0, KASUS_NAME[kasus], c)))
    # is, ea, id: G-B1-L10-G2F Tabellen 0 (Sg) und 1 (Pl)
    s = schritte['G-B1-L10-G2F']
    for ti, num in ((0, 'sg'), (1, 'pl')):
        for r in s['formen'][ti]['zeilen']:
            kasus = KASUS_ABK[r[0]]
            for c, g in ((1, 'm'), (2, 'f'), (3, 'n')):
                for vi, f in enumerate(is_zelle(r[c])):
                    d = dict(lemma_id='L-is', kat='%s_%s_%s' % (kasus, num, g), form=f, genus=g,
                             bestimmung='%s %s %s' % (KASUS_NAME[kasus], 'Sg.' if num == 'sg' else 'Pl.', g),
                             struktur=dict(kasus=kasus, numerus=num, genus=g), ab_lektion=s['lektion'], ab_schritt=s['id'],
                             tab=(s['id'], ti, KASUS_NAME[kasus], c))
                    if vi:
                        d['hinweis'] = 'in der Tabelle eingeklammerte Nebenform'
                    out.append(d)
    # quī, quae, quod: G-B1-L12-G1F (Sg), G-B1-L12-G2F Tabelle 0 (Pl)
    for sid, num in (('G-B1-L12-G1F', 'sg'), ('G-B1-L12-G2F', 'pl')):
        s = schritte[sid]
        for r in s['formen'][0]['zeilen']:
            kasus = KASUS_ABK[r[0]]
            for c, g in ((1, 'm'), (2, 'f'), (3, 'n')):
                for f in rel_zelle(r[c]):
                    out.append(dict(lemma_id='L-qui', kat='%s_%s_%s' % (kasus, num, g), form=f, genus=g,
                                    bestimmung='%s %s %s' % (KASUS_NAME[kasus], 'Sg.' if num == 'sg' else 'Pl.', g),
                                    struktur=dict(kasus=kasus, numerus=num, genus=g), ab_lektion=s['lektion'], ab_schritt=s['id'],
                                    tab=(sid, 0, KASUS_NAME[kasus], c)))
    return out


def anhang_tabelle(anhang, seite, titel_start):
    return next(t for t in anhang['tabellen'] if t['seite'] == seite and t['titel'].startswith(titel_start))


def anhang_zeilen(t):
    """bezeichnung -> {spalte: wert}; leere verbundene Zellen bekommen den Wert der linken Nachbarspalte derselben Gruppe."""
    res = {}
    for z in t['zeilen']:
        d, letzter = {}, None
        for f in z['formen']:
            if 'spalte' in f:
                letzter = f['wert']
                d[f['spalte']] = f['wert']
        res[z['bezeichnung']] = d
    return res


def reflexiv_formen(anhang):
    """sē (3. Person reflexiv): Anhang S.241 (3.1). Kein Lernzielschritt <= L12 fuehrt die 3. Person ein."""
    t = anhang_tabelle(anhang, 241, '3.1')
    sp = '3. Person reflexiv'
    z = anhang_zeilen(t)
    out = []
    for bez, kasus, num in (('Dat. Sg.', 'dat', 'sg'), ('Akk. Sg.', 'akk', 'sg'), ('Abl. Sg.', 'abl', 'sg'),
                            ('Dat. Pl.', 'dat', 'pl'), ('Akk. Pl.', 'akk', 'pl'), ('Abl. Pl.', 'abl', 'pl')):
        for f in personal_zelle(z[bez][sp]):
            out.append(dict(kat='%s_%s' % (kasus, num), form=f, bestimmung='%s %s' % (KASUS_NAME[kasus], 'Sg.' if num == 'sg' else 'Pl.'),
                            struktur=dict(kasus=kasus, numerus=num, person=3, reflexiv=True), anhang_zeile=bez))
    return out


def tres_formen(anhang):
    """trēs, tria: Anhang S.243 (4.1)."""
    t = anhang_tabelle(anhang, 243, '4.1')
    out = []
    for bez, kasus in (('Nom.', 'nom'), ('Gen.', 'gen'), ('Dat.', 'dat'), ('Akk.', 'akk'), ('Abl.', 'abl')):
        d = {f['spalte']: f['wert'] for f in next(z for z in t['zeilen'] if z['bezeichnung'] == bez)['formen'] if 'spalte' in f}
        vm, vn = d['trēs m'], d.get('trēs n') or d['trēs m']
        # f = m, wenn die f-Zelle verbunden/leer ist
        out.append(dict(kat=kasus + '_m', form=vm, genus='m', kasus=kasus))
        out.append(dict(kat=kasus + '_f', form=d.get('trēs f') or vm, genus='f', kasus=kasus))
        out.append(dict(kat=kasus + '_n', form=d.get('trēs n') or vm, genus='n', kasus=kasus))
    return out


# ---------------------------------------------------------------- esse / posse / Komposita
ESSE_KATS = [('p1_sg', 1, 'Sg.'), ('p2_sg', 2, 'Sg.'), ('p3_sg', 3, 'Sg.'), ('p1_pl', 1, 'Pl.'), ('p2_pl', 2, 'Pl.'), ('p3_pl', 3, 'Pl.')]


def esse_aus_tabellen(schritte):
    """Praesens esse: L5-G2F (alle 6), est/sunt zusaetzlich aus L1-G3Fb (ab L1)."""
    t5 = schritte['G-B1-L05-G2F']['formen'][0]
    rows = {z[0]: z for z in t5['zeilen']}
    f = {}
    for kat, person, num in ESSE_KATS:
        z = rows['%d. P.' % person]
        f[kat] = nfc(z[1] if num == 'Sg.' else z[3])
    z1 = schritte['G-B1-L01-G3Fb']['formen'][0]['zeilen'][0]
    assert z1[0] == '3. P.'
    f1 = {'p3_sg': nfc(z1[1]), 'p3_pl': nfc(z1[3])}
    return f, f1


def esse_formen_dict(schritte):
    f, f1 = esse_aus_tabellen(schritte)
    assert f['p3_sg'] == f1['p3_sg'] and f['p3_pl'] == f1['p3_pl']
    return f


def posse_formen(esse):
    """Regel L6-G2F: pot- vor esse-Formen; vor s- wird pot- zu pos-."""
    res = {}
    for kat, f in esse.items():
        res[kat] = ['pos' if f.startswith('s') else 'pot', f]
    return res


def kompositum_formen(esse, praefix, mit_d):
    res = {}
    for kat, f in esse.items():
        if f.startswith('s'):
            res[kat] = [praefix, f]
        else:
            res[kat] = [praefix + ('d' if mit_d else ''), f]
    return res


def bauen(maxl=MAXL, bestand=None):
    schritte, lek, W, lem, anhang = bestand if bestand else bestand_lesen()
    gen = Generator(lek, maxl)
    ent, reihe = eintraege(W, maxl)
    esse = esse_formen_dict(schritte)
    esse_f, esse_f1 = esse_aus_tabellen(schritte)
    pron = [x for x in pronomen_formen(schritte, maxl) if x['ab_lektion'] <= maxl]
    pron_je_lemma = {}
    for x in pron:
        pron_je_lemma.setdefault(x['lemma_id'], []).append(x)
    formen, nicht, unveraend, lemma_liste, luecken = [], [], [], [], []

    def add(lid, lm, seg_or_form, bestimmung, struktur, ab, ab_schritt, herkunft, lemma_lektion, hinweis=None, segmentiert=None):
        form = form_str(seg_or_form) if isinstance(seg_or_form, list) else seg_or_form
        d = dict(lemma_id=lid, form=nfc(form), segmentiert=nfc(seg_str(seg_or_form) if isinstance(seg_or_form, list) else (segmentiert or form)),
                 bestimmung=bestimmung, bestimmung_struktur=struktur, ab_lektion=ab, ab_schritt=ab_schritt,
                 herkunft=herkunft, status=STATUS, lemma_lektion=lemma_lektion)
        if hinweis:
            d['hinweis'] = hinweis
        formen.append(d)

    for lid in reihe:
        eintr = ent[lid]
        w = eintr[0]
        lm = lem[lid]
        art = lm['wortart']
        nenn, genus = nennform_und_genus(w)
        sf = lm['stammformen_voll']
        eintrag = dict(lemma_id=lid, nennform=nenn, wortart=art, genus=genus, formangaben=w.get('formangaben', ''),
                       stammformen_angabe=sf['angabe'], stammformen_stufe=sf['stufe'], lektion=w['lektion'], wort_id=w['id'],
                       genitiv_im_bestand=False, klasse=None, klasse_quelle=None)
        ll = w['lektion']
        wb = bestes_eintrag(eintr, art)
        ntext = nfc(wb['buch_latein']).strip()

        def abschliessen():
            lemma_liste.append(eintrag)

        def nichts(grund):
            nicht.append(dict(lemma_id=lid, nennform=nenn, grund=grund))
            abschliessen()

        # --- esse und Verwandte
        if lid == 'L-esse':
            eintrag['klasse'] = 'esse (unregelmäßig)'
            eintrag['klasse_quelle'] = 'Formen aus Bestandstabellen L1-G3Fb (est, sunt) und L5-G2F (alle Personen); Imperativ aus Regeltext L5-G2F'
            for kat, person, num in ESSE_KATS:
                if kat in esse_f1:
                    a, sch = lek['G-B1-L01-G3Fb'], 'G-B1-L01-G3Fb'
                else:
                    a, sch = lek['G-B1-L05-G2F'], 'G-B1-L05-G2F'
                if a > maxl:
                    continue
                best, struktur = verb_struktur(kat, person, num, 'Präs. Ind. Akt.')
                add(lid, lm, esse_f[kat], best, struktur, a, sch, 'buchtabelle', ll)
            a = lek['G-B1-L05-G2F']
            if a <= maxl:
                for form, kat, person, num, text, seg in (('esse', 'inf', None, None, 'Inf. Präs. Akt.', None),
                                                          ('es', 'imp_sg', 2, 'Sg.', 'Imp. Präs. Akt.', None),
                                                          ('este', 'imp_pl', 2, 'Pl.', 'Imp. Präs. Akt.', ['es', 'te'])):
                    best, struktur = verb_struktur(kat, person, num, text)
                    add(lid, lm, seg if seg else form, best, struktur, a, 'G-B1-L05-G2F' if kat != 'inf' else 'ANHANG-S248', 'buchtabelle', ll,
                        hinweis='Inf. esse: Anhang S.248 / Wortschatz L5' if kat == 'inf' else 'Imperativ aus Regeltext L5-G2F')
            abschliessen()
            continue
        if lid == 'L-posse':
            eintrag['klasse'] = 'posse (unregelmäßig)'
            eintrag['klasse_quelle'] = 'Regel L6-G2F: pot- + esse-Formen, vor s- pos-; Tabelle L6-G2F; Inf. posse: Anhang S.248'
            a = lek['G-B1-L06-G2F']
            if a <= maxl:
                pf = posse_formen(esse)
                for kat, person, num in ESSE_KATS:
                    best, struktur = verb_struktur(kat, person, num, 'Präs. Ind. Akt.')
                    add(lid, lm, pf[kat], best, struktur, a, 'G-B1-L06-G2F', 'regel', ll)
                best, struktur = verb_struktur('inf', None, None, 'Inf. Präs. Akt.')
                add(lid, lm, 'posse', best, struktur, a, 'ANHANG-S248', 'buchtabelle', ll, hinweis='Inf. posse aus Anhang S.248 / Wortschatz L6')
            abschliessen()
            continue
        if lid in ('L-adesse', 'L-abesse', 'L-prodesse'):
            toks = [x.strip() for x in ntext.split(',')]
            inf, erste = toks[0], toks[1]
            pre = erste[:-3] if erste.endswith('sum') else None
            mit_d = 'prōdes' in ntext
            if not pre or inf != pre + ('d' if mit_d else '') + 'esse':
                nichts('Kompositum von esse: Präfix nicht eindeutig aus Wortschatz ableitbar')
                continue
            eintrag['klasse'] = 'Kompositum von esse'
            eintrag['klasse_quelle'] = 'Regeltext L5-G2F („meist wie das Verbum simplex“) + Wortschatzangabe; nur Präsens/Infinitiv'
            a = lek['G-B1-L05-G2F']
            if a <= maxl:
                kf = kompositum_formen(esse, pre, mit_d)
                for kat, person, num in ESSE_KATS:
                    best, struktur = verb_struktur(kat, person, num, 'Präs. Ind. Akt.')
                    add(lid, lm, kf[kat], best, struktur, a, 'G-B1-L05-G2F', 'regel', ll)
                best, struktur = verb_struktur('inf', None, None, 'Inf. Präs. Akt.')
                add(lid, lm, [pre + ('d' if mit_d else ''), 'esse'], best, struktur, a, 'G-B1-L05-G2F', 'regel', ll)
            abschliessen()
            continue
        if lid == 'L-dare':
            eintrag['klasse'] = 'a-Konjugation, Vokalquantität unregelmäßig (nur Wortschatzformen)'
            eintrag['klasse_quelle'] = 'Anhang S.250 stellt dare unter a-Konjugation; Länge/Kürze der Stammvokale im Bestand nicht angegeben'
            nicht.append(dict(lemma_id=lid, nennform=nenn, grund='dare: Formen nur Inf. dare und 1. Sg. dō aus Wortschatz; übrige Präsensformen (dās, damus, ...) – Vokalquantität nicht im Bestand, Lücke', teilweise=True))
            a = lek['G-B1-L01-G1F']
            for form, kat, person, num, text in (('dare', 'inf', None, None, 'Inf. Präs. Akt.'), ('dō', 'p1_sg', 1, 'Sg.', 'Präs. Ind. Akt.')):
                best, struktur = verb_struktur(kat, person, num, text)
                add(lid, lm, form, best, struktur, ll, 'WORTSCHATZ', 'wortschatz', ll, hinweis='nur Wortschatzform, nicht erzeugt')
            abschliessen()
            continue
        if lid == 'L-licet':
            nichts('unpersönlich/defektiv: nur licet im Bestand, keine Stammformen und keine Klasse')
            continue
        # --- Substantive
        if art == 'substantiv':
            p = parse_nomen(wb['buch_latein'])
            if p['genus'] is None and wb.get('genus'):
                p['genus'] = wb['genus']
            res, info = gen.nomen_p(p)
            if res is None:
                nichts(info)
                luecken.append(dict(lemma_id=lid, art='substantiv', text=info))
                continue
            dekl = info
            _, _, hinw = bestimme_nomen(p)
            eintrag['klasse'] = KLASSE_NAME[dekl]
            eintrag['klasse_quelle'] = hinw
            eintrag['genitiv_im_bestand'] = bool(p['gen'])
            for f in res:
                add(lid, lm, f['seg'], f['bestimmung'], f['struktur'], f['ab_lektion'], f['ab_schritt'], 'regel', ll, hinweis=f.get('hinweis'))
            abschliessen()
            continue
        # --- Adjektive
        if art == 'adjektiv':
            res, info = gen.adjektiv(wb['buch_latein'])
            if res is None:
                nichts(info)
                luecken.append(dict(lemma_id=lid, art='adjektiv', text=info))
                continue
            eintrag['klasse'] = 'Adjektiv a-/o-Deklination'
            eintrag['klasse_quelle'] = 'Nennform mit -a, -um bzw. -a/-um-Formen aus Wortschatz; Endungen = Substantivendungen (Regeltext L11-G1F)'
            for f in res:
                add(lid, lm, f['seg'], f['bestimmung'], f['struktur'], f['ab_lektion'], f['ab_schritt'], 'regel', ll)
            abschliessen()
            continue
        # --- Verben (regulaer)
        if art.startswith('verb'):
            toks = [x.strip() for x in re.sub(r'\([^)]*\)', '', ntext).split(',')]
            if '/' in ntext:
                nichts('Nennform ohne Infinitiv (defektives Verb quaesō/quaesumus); Bestand gibt weder Stammformen noch Klasse her')
                continue
            inf = toks[0]
            erste = toks[1] if len(toks) > 1 and toks[1] else None
            res, info = gen.verb(inf, erste, lid)
            if res is None:
                nichts(info)
                luecken.append(dict(lemma_id=lid, art='verb', text=info))
                continue
            eintrag['klasse'] = {'a': 'a-Konjugation', 'e': 'e-Konjugation', 'i': 'i-Konjugation',
                                 'k': 'kons. Konjugation', 'ki': 'kons. Konjugation (i-Erweiterung)'}[info]
            eintrag['klasse_quelle'] = ('abgeleitet aus Infinitiv-Ausgang (Bestand nennt keine Klasse in den Wortangaben)' if info in 'aei'
                                        else 'Infinitiv auf kurzes -ere + 1. P. Sg. (-ō bzw. -iō) laut Lernform in L4-G2F')
            if erste and ohne_akzent(erste) != nfc(erste):
                eintrag['klasse_quelle'] += '; Druckakzent im Wortschatz ("%s"), Form ohne Akzent erzeugt' % erste
                luecken.append(dict(lemma_id=lid, art='druckakzent', text='Wortschatz druckt "%s" mit Akzent statt Längenzeichen' % erste))
            for f in res:
                herk = 'regel'
                add(lid, lm, f['seg'], f['bestimmung'], f['struktur'], f['ab_lektion'], f['ab_schritt'], herk, ll,
                    hinweis=('Imperativ kons. Konjugation: Regeltext L4-G1F/G2F und Anhang S.247' if f['kat'].startswith('imp') and info in ('k', 'ki') else None))
            if lid in IMP_AUSNAHME:
                luecken.append(dict(lemma_id=lid, art='imperativ', text='Imperativ unregelmäßig (dīc!/fac!, Bestand L49), in L1-12 nicht eingeführt: nicht erzeugt'))
            abschliessen()
            continue
        # --- Pronomen
        if art == 'pronomen' or lid == 'L-quis':
            if lid in pron_je_lemma:
                eintrag['klasse'] = 'Pronomen (Tabellenwerte)'
                eintrag['klasse_quelle'] = 'Formen aus Lernzieltabellen ' + ', '.join(sorted({x['ab_schritt'] for x in pron_je_lemma[lid]}))
                for x in pron_je_lemma[lid]:
                    add(lid, lm, x['form'], x['bestimmung'], x['struktur'], x['ab_lektion'], x['ab_schritt'], 'buchtabelle', ll, hinweis=x.get('hinweis'))
                abschliessen()
                continue
            if lid == 'L-se':
                eintrag['klasse'] = 'Reflexivpronomen (3. Person)'
                eintrag['klasse_quelle'] = 'Wortschatz L8 nennt nur sē; Formenlehre des Reflexivpronomens erst G-B1-L20-G2F (Anhang S.241 3.1 hat sibi/sē/sēcum)'
                add(lid, lm, 'sē', 'Akk. (reflexiv)', dict(kasus='akk', person=3, reflexiv=True), ll, 'WORTSCHATZ', 'wortschatz', ll,
                    hinweis='nur Wortschatzform; übrige Formen (sibi, sēcum) erst ab L20 (G-B1-L20-G2F)')
                nicht.append(dict(lemma_id=lid, nennform=nenn, teilweise=True,
                                  grund='sē: Dat./Abl. (sibi, sēcum) erst ab L20-G2F eingeführt; bis L12 nur die Wortschatzform sē erzeugt'))
                luecken.append(dict(lemma_id=lid, art='pronomen', text='Reflexivpronomen: Formenlehre erst L20 (Anhang S.241 vorhanden)'))
                abschliessen()
                continue
            if lid == 'L-nihil':
                nichts('nihil: kein Lernzielschritt/Anhangtabelle; nur Nennform')
                continue
            if maxl < 10 and lid in ('L-ego', 'L-tu', 'L-nos', 'L-vos'):
                nichts('Pronomen: Kasusformen in L1-L3 nicht eingeführt (Buchtabelle S.241 existiert, Schritt später); nur Nennform' if maxl <= 3 else
                       'Pronomen: Kasusformen erst ab L10 (G-B1-L10-G1F); nur Nennform')
                continue
            nichts('Pronomen: Kasusformen weder im Lernziel-Schritt (bis L%d) noch im Anhang 3.x; nur Nennform' % maxl)
            luecken.append(dict(lemma_id=lid, art='pronomen', text='keine Tabelle im Bestand'))
            continue
        # --- trēs
        if lid == 'L-tres':
            eintrag['klasse'] = 'Numerale trēs, tria'
            eintrag['klasse_quelle'] = 'Wortschatz L4 nennt nur trēs; Deklination erst G-B1-L19-G2F (Anhang S.243 4.1 vorhanden)'
            for kasus in ('nom', 'akk'):
                add(lid, lm, 'trēs', '%s Pl. m/f' % KASUS_NAME[kasus], dict(kasus=kasus, numerus='pl', genus='m/f'), ll, 'WORTSCHATZ', 'wortschatz', ll,
                    hinweis='nur Wortschatzform; übrige Formen (tria, trium, tribus) erst ab L19 (G-B1-L19-G2F)')
            nicht.append(dict(lemma_id=lid, nennform=nenn, teilweise=True, grund='trēs: Deklination (tria, trium, tribus) erst ab L19-G2F; bis L12 nur trēs'))
            luecken.append(dict(lemma_id=lid, art='numerale', text='Deklination von trēs erst L19 (Anhang S.243 vorhanden)'))
            abschliessen()
            continue
        # --- unveraenderlich
        unveraend.append(dict(lemma_id=lid, nennform=nenn, wortart=art))
        abschliessen()
    # Wortschatz-Lektion fuer Formen, die als Lernwort frueher stehen als ihre Tabelle (z. B. mē in L6, Tabelle L10)
    for f in formen:
        lid = f['lemma_id']
        fr = None
        for w in ent[lid]:
            for text, art_ in erwartete_formen(w, lem[lid]['wortart']):
                if (lem[lid]['wortart'] == 'pronomen' and text and ohne_akzent(nfc(text)) == ohne_akzent(f['form']) and w['lektion'] < f['ab_lektion']
                        and not ('(Akk.)' in w['buch_latein'] and f['bestimmung_struktur'].get('kasus') != 'akk')
                        and not (f['bestimmung_struktur'].get('kasus') != 'nom' and '(Akk.)' not in w['buch_latein'])):
                    fr = w['lektion'] if fr is None else min(fr, w['lektion'])
        if fr is not None:
            f['ab_lektion_wortschatz'] = fr
        if lid == 'L-dea' and f['bestimmung'] in ('Dat. Pl.', 'Abl. Pl.'):
            f['hinweis'] = 'regelmäßig -īs nach Bestandstabelle; klassisch bei dea auch deābus (im Bestand L1-12 nicht genannt) – fachlich prüfen lassen'
    return dict(schritte=schritte, lek=lek, W=W, lem=lem, anhang=anhang, formen=formen, nicht=nicht, unveraend=unveraend,
                lemma_liste=lemma_liste, luecken=luecken, gen=gen, ent=ent, maxl=maxl, esse=esse)


# ---------------------------------------------------------------- Erwartete Nennformen/Stammformen je Wortschatz-Eintrag
def erwartete_formen(w, wa):
    """Aus einem Wortschatz-Eintrag: Liste (text, art). Unabhaengig von der Klassenlogik (nur Zeichenketten-Arithmetik)."""
    t = nfc(w['buch_latein']).strip()
    erg = []
    if '(nachgestellt)' in t:
        return [(t.replace('(nachgestellt)', '').strip(), 'nennform')]
    t0 = re.sub(r'\([^)]*\)', lambda m: m.group(0) if m.group(0) == '(i)' else '', t)  # Klammern weg, ausser parent(i)um
    if wa.startswith('substantiv'):
        m = re.search(r';\s*Gen\. Pl\.\s*(\S+)', t0)
        if m:
            erg.append((m.group(1), 'gen_pl'))
            t0 = t0[:m.start()]
        t0 = re.sub(r'\s(m/f|m|f|n)\s*$', '', t0.strip())
        teile = [x.strip() for x in t0.split(',') if x.strip()]
        n = teile[0]
        erg.append((n, 'nennform'))
        if len(teile) > 1:
            g = teile[1]
            if g.startswith('-'):
                if g in ('-ae',):
                    erg.append((n[:-1] + g[1:], 'gen'))
                elif g == '-ī':
                    erg.append((n[:-2] + 'ī', 'gen'))
                elif g == '-ōrum':
                    erg.append((n[:-1] + 'ōrum', 'gen'))
                elif g == '-is':
                    erg.append((n + 'is', 'gen'))
                else:
                    erg.append((None, 'unlesbar:' + g))
            elif '(i)' in g:
                erg.append((g.replace('(i)', ''), 'gen_pl'))
                erg.append((g.replace('(i)', 'i'), 'gen_pl'))
            else:
                erg.append((g, 'gen'))
        return erg
    teile = [x.strip() for x in t0.split(',') if x.strip()]
    if wa.startswith('verb'):
        if '/' in t:
            return [(x, 'nennform') for x in t.split('/')]
        for i, x in enumerate(teile):
            x = x.replace('aber: ', '').strip()
            erg.append((x.split(' ')[0] if ' ' in x else x, 'nennform' if i == 0 else 'stammform'))
        return erg
    if wa == 'adjektiv':
        n = teile[0]
        if len(teile) == 3 and teile[1].startswith('-'):
            if n.endswith('us'):
                return [(n, 'nennform'), (n[:-2] + teile[1][1:], 'f'), (n[:-2] + teile[2][1:], 'n')]
            return [(n, 'nennform'), (n[:-1] + teile[1][1:], 'f'), (n[:-1] + teile[2][1:], 'n')]
        return [(x, 'nennform') for x in teile]
    if wa == 'pronomen':
        return [(x, 'nennform') for x in teile if x]
    return []


def lesen_status():
    return STATUS


def main():
    b = bauen(MAXL)
    os.makedirs(AUS, exist_ok=True)
    pfad = AUS + '/formen_L01-L12.json'
    out = dict(
        beschreibung='Formen-Erzeugung Band 1, L1-L12 (Erweiterung der Probe L1-L3). Formen: ' + STATUS + '. Kein eigenes Latein ergänzt; Endungen aus Bestandstabellen/Regeltexten abgelesen.',
        erzeugt_mit='/home/claude/skripte/formen_b1/erzeuge_formen.py', quelle_bestand='bestand/lernziele.json, woerter.json, lemmata.json (Fassung 9); band1/formen/band1_formen_buch_konsens.json (Anhang)',
        lemmata=b['lemma_liste'], formen=b['formen'], nicht_erzeugbar=b['nicht'], unveraenderlich=b['unveraend'], luecken=b['luecken'])
    if os.path.exists(pfad):
        try:
            alt = laden(pfad)
            if 'tests' in alt:
                out['tests'] = alt['tests']
        except Exception:
            pass
    with open(pfad, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print('Lemmata (Lernwoerter L1-L12):', len(b['lemma_liste']), '| mit Formen:', len({f['lemma_id'] for f in b['formen']}),
          '| Formen:', len(b['formen']), '| nicht erzeugbar:', len(b['nicht']), '| unveraenderlich:', len(b['unveraend']))
    for n in b['nicht']:
        print('  nicht erzeugbar:', n['lemma_id'], n['nennform'], '-', n['grund'])


if __name__ == '__main__':
    main()
