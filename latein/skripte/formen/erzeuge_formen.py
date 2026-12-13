#!/usr/bin/env python3
# Aufruf: python3 -I /home/claude/skripte/formen/erzeuge_formen.py
# Machbarkeitsprobe Formen-Erzeugung Band 1, Lektion 1-3. Nur Standardbibliothek, nur lesend auf bestand/.
# Schreibt: /home/claude/latein/plan/formen_erzeugung/formen_L01-L03.json
import json, os, unicodedata

ROOT = '/home/claude/latein'
BESTAND = ROOT + '/bestand'
AUS = ROOT + '/plan/formen_erzeugung'
MAXL = 3
STATUS = 'erzeugt, nur gegen Buchtabellen L1-L3 getestet'


def nfc(s):
    return unicodedata.normalize('NFC', s)


def laden(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


# ---------------------------------------------------------------- Regeldaten
# Endungen: aus den Bestandstabellen abgelesen (lernziele.json L1-G4F, L3-G2F; Buchtabelle S.240 in
# band1/formen/band1_formen_buch_konsens.json). Kein eigenes Wissen; Quelle je Zeile im Kommentar.
KASUS_ENDUNG = {
    'a':   {'nom_sg': 'a',  'nom_pl': 'ae', 'akk_sg': 'am', 'akk_pl': 'ās', 'vok_sg': 'a'},   # L1-G2F, L1-G4F, L3-G2F; Vok = Nom (Regeltext L2-G1F)
    'o_m': {'nom_sg': 'us', 'nom_pl': 'ī',  'akk_sg': 'um', 'akk_pl': 'ōs', 'vok_sg': 'e'},   # Vok -e: Tabelle L2-G1F (domin-us -> domin-e)
    'o_n': {'nom_sg': 'um', 'nom_pl': 'a',  'akk_sg': 'um', 'akk_pl': 'a',  'vok_sg': 'um'},  # Vok = Nom (Regeltext L2-G1F)
}
KATEGORIE_SCHRITT = {  # Kategorie -> Schritt, der sie einfuehrt (Lektion wird aus lernziele.json gelesen)
    'nom_sg': 'G-B1-L01-G2F', 'nom_pl': 'G-B1-L01-G4F', 'vok_sg': 'G-B1-L02-G1F',
    'akk_sg': 'G-B1-L03-G2F', 'akk_pl': 'G-B1-L03-G2F',
    'inf': {'a': 'G-B1-L01-G1F', 'e': 'G-B1-L01-G1F', 'i': 'G-B1-L02-G3F'},
    'p3': {'a': 'G-B1-L01-G3Fa', 'e': 'G-B1-L01-G3Fa', 'i': 'G-B1-L02-G3F'},
    'p12': {'a': 'G-B1-L03-G1F', 'e': 'G-B1-L03-G1F', 'i': 'G-B1-L03-G1F'},
    'imp': {'a': 'G-B1-L02-G2F', 'e': 'G-B1-L02-G2F', 'i': 'G-B1-L02-G3F'},
}
KASUS_NAME = {'nom': 'Nom.', 'akk': 'Akk.', 'vok': 'Vok.'}
GENUS_VON_DEKL = {'a': 'f', 'o_m': 'm', 'o_n': 'n'}
KURZ = {'ā': 'a', 'ē': 'e', 'ī': 'i', 'ō': 'o', 'ū': 'u'}


def kuerzen(s):
    """Langen Vokal am Ende kuerzen (voca-t, mone-t, audi-t)."""
    return s[:-1] + KURZ.get(s[-1], s[-1])


def verb_segmente(klasse, stamm_lang, kat):
    """stamm_lang: Infinitivstamm mit Laengenzeichen ('clāmā', 'sedē', 'audī').
    Zeichengenau nach L1-G3Fa, L2-G2F, L2-G3F, L3-G1F und Buchtabelle S.247 (9.1)."""
    kurz = kuerzen(stamm_lang)
    if kat == 'inf':
        return [stamm_lang, 're']
    if kat == 'p3_sg':
        return [kurz, 't']
    if kat == 'p3_pl':
        return [kurz, 'u', 'nt'] if klasse == 'i' else [kurz, 'nt']
    if kat == 'p1_sg':
        return [stamm_lang[:-1], 'ō'] if klasse == 'a' else [kurz, 'ō']   # voc-ō / mone-ō / audi-ō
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


VERB_KATS = [  # (kat, Schritt-Schluessel, Person, Numerus, Text)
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


# ---------------------------------------------------------------- Wortzerlegung
def nennform_und_genus(w):
    t = nfc(w['buch_latein']).strip()
    g = w.get('genus') or None
    if g and t.endswith(' ' + g):
        t = t[:-(len(g) + 1)].strip()
    return t, g


def klasse_nomen(nennform, genus):
    """Ableitung aus Nennform + Genus (der Bestand nennt in L1-3 weder Klasse noch Genitiv)."""
    if genus == 'f' and nennform.endswith('a'):
        return 'a', nennform[:-1]
    if genus == 'm' and nennform.endswith('us'):
        return 'o_m', nennform[:-2]
    if genus == 'n' and nennform.endswith('um'):
        return 'o_n', nennform[:-2]
    return None, None


def klasse_verb(infinitiv):
    for suf, k in (('āre', 'a'), ('ēre', 'e'), ('īre', 'i')):
        if infinitiv.endswith(suf):
            return k, infinitiv[:-2]   # Stamm mit langem Vokal (clāmā)
    return None, None


class Generator:
    def __init__(self, lektion_je_schritt):
        self.lek = lektion_je_schritt

    def ab(self, schluessel, klasse=None):
        s = KATEGORIE_SCHRITT[schluessel]
        if isinstance(s, dict):
            s = s[klasse]
        return self.lek[s], s

    def nomen(self, nennform, genus, maxl=MAXL):
        dekl, stamm = klasse_nomen(nennform, genus)
        if dekl is None:
            return None, 'Klasse aus Nennform+Genus nicht ableitbar (belegt: -a f, -us m, -um n)'
        out = []
        for kat, end in KASUS_ENDUNG[dekl].items():
            lek, schritt = self.ab(kat)
            if lek > maxl:
                continue
            kasus, num = kat.split('_')
            seg = [stamm, end]
            if kat == 'vok_sg' and nennform.endswith('ius') and dekl == 'o_m':
                seg = [stamm[:-1], 'ī']   # -ius: Tull-ī (Tabelle L2-G1F)
            out.append(dict(kat=kat, seg=seg, bestimmung='%s %s' % (KASUS_NAME[kasus], 'Sg.' if num == 'sg' else 'Pl.'),
                            struktur=dict(kasus=kasus, numerus=num, genus=GENUS_VON_DEKL[dekl]),
                            ab_lektion=lek, ab_schritt=schritt))
        return out, dekl

    def verb(self, infinitiv, maxl=MAXL):
        klasse, stamm = klasse_verb(infinitiv)
        if klasse is None:
            return None, 'Klasse nicht aus Infinitiv ableitbar (a/e/i-Konjugation bis L3; kons. Konjugation erst L4)'
        out = []
        for kat, sk, person, num, text in VERB_KATS:
            lek, schritt = self.ab(sk, klasse)
            if lek > maxl:
                continue
            seg = verb_segmente(klasse, stamm, kat)
            n = None if num is None else ('sg' if num == 'Sg.' else 'pl')
            if person is None:
                best = text
                struktur = dict(modus='Infinitiv', tempus='Präsens', genus_verbi='Aktiv')
            elif kat.startswith('imp'):
                best = '%s %s' % (text, num)
                struktur = dict(person=2, numerus=n, tempus='Präsens', modus='Imperativ', genus_verbi='Aktiv')
            else:
                best = '%d. P. %s %s' % (person, num, text)
                struktur = dict(person=person, numerus=n, tempus='Präsens', modus='Indikativ', genus_verbi='Aktiv')
            out.append(dict(kat=kat, seg=seg, bestimmung=best, struktur=struktur, ab_lektion=lek, ab_schritt=schritt))
        return out, klasse


def seg_str(seg):
    return '-'.join(seg)


def form_str(seg):
    return ''.join(seg)


# ---------------------------------------------------------------- Bestand lesen
def bestand_lesen():
    L = laden(BESTAND + '/lernziele.json')
    schritte = {e['id']: e for e in L if e['typ'] == 'schritt'}
    lek = {k: v['lektion'] for k, v in schritte.items()}
    W = laden(BESTAND + '/woerter.json')
    lem = {x['lemma_id']: x for x in laden(BESTAND + '/lemmata.json')['lemmata']}
    return schritte, lek, W, lem


def esse_aus_tabelle(schritte):
    """est/sunt aus der Tabelle von G-B1-L01-G3Fb (Herkunft buchtabelle)."""
    z = schritte['G-B1-L01-G3Fb']['formen'][0]['zeilen'][0]
    assert z[0] == '3. P.'
    return {'p3_sg': z[1], 'p3_pl': z[3]}


def lemmata_L1_bis_3(W, maxl=MAXL):
    gesehen, res = set(), []
    for w in W:
        if w['band'] == 1 and w['lektion'] <= maxl and w['art'] == 'lernwort' and w.get('lemma_id'):
            if w['lemma_id'] in gesehen:
                continue
            gesehen.add(w['lemma_id'])
            res.append(w)
    return res


def bauen():
    schritte, lek, W, lem = bestand_lesen()
    gen = Generator(lek)
    esse = esse_aus_tabelle(schritte)
    formen, nicht, unveraend, lemma_liste = [], [], [], []
    for w in lemmata_L1_bis_3(W):
        lid = w['lemma_id']
        lm = lem[lid]
        nenn, genus = nennform_und_genus(w)
        art = lm['wortart']
        sf = lm['stammformen_voll']
        eintrag = dict(lemma_id=lid, nennform=nenn, wortart=art, genus=genus, formangaben=w.get('formangaben', ''),
                       stammformen_angabe=sf['angabe'], stammformen_stufe=sf['stufe'], lektion=w['lektion'], wort_id=w['id'],
                       genitiv_im_bestand=False, klasse=None, klasse_quelle=None)
        if lid == 'L-esse':
            eintrag['klasse'] = 'esse (unregelmäßig)'
            eintrag['klasse_quelle'] = 'Formen nur aus Bestandstabelle L1-G3Fb'
            for kat, bez in (('p3_sg', '3. P. Sg. Präs. Ind. Akt.'), ('p3_pl', '3. P. Pl. Präs. Ind. Akt.')):
                formen.append(dict(lemma_id=lid, form=nfc(esse[kat]), segmentiert=nfc(esse[kat]), bestimmung=bez,
                                   bestimmung_struktur=dict(person=3, numerus='sg' if 'sg' in kat else 'pl', tempus='Präsens', modus='Indikativ', genus_verbi='Aktiv'),
                                   ab_lektion=lek['G-B1-L01-G3Fb'], ab_schritt='G-B1-L01-G3Fb', herkunft='buchtabelle',
                                   status=STATUS, lemma_lektion=w['lektion']))
            lemma_liste.append(eintrag)
            continue
        if art == 'substantiv':
            res, info = gen.nomen(nenn, genus)
            if res is None:
                nicht.append(dict(lemma_id=lid, nennform=nenn, grund=info)); lemma_liste.append(eintrag); continue
            eintrag['klasse'] = {'a': 'a-Deklination', 'o_m': 'o-Deklination (m)', 'o_n': 'o-Deklination (n)'}[info]
            eintrag['klasse_quelle'] = 'abgeleitet aus Nennform+Genus (Bestand nennt weder Klasse noch Genitiv)'
        elif art.startswith('verb'):
            if '/' in nenn:
                res, info = None, 'Nennform ohne Infinitiv (defektives Verb quaesō/quaesumus); Bestand gibt weder Stammformen noch Klasse her'
            else:
                res, info = gen.verb(nenn)
            if res is None:
                nicht.append(dict(lemma_id=lid, nennform=nenn, grund=info)); lemma_liste.append(eintrag); continue
            eintrag['klasse'] = {'a': 'a-Konjugation', 'e': 'e-Konjugation', 'i': 'i-Konjugation'}[info]
            eintrag['klasse_quelle'] = 'abgeleitet aus Infinitiv-Ausgang (Bestand nennt keine Klasse in den Wortangaben)'
        elif art == 'pronomen' or lid == 'L-quis':
            nicht.append(dict(lemma_id=lid, nennform=nenn, grund='Pronomen: Kasusformen in L1-L3 nicht eingeführt (Buchtabelle S.241 existiert, Schritt später); nur Nennform'))
            lemma_liste.append(eintrag); continue
        else:
            unveraend.append(dict(lemma_id=lid, nennform=nenn, wortart=art))
            lemma_liste.append(eintrag); continue
        for f in res:
            formen.append(dict(lemma_id=lid, form=nfc(form_str(f['seg'])), segmentiert=nfc(seg_str(f['seg'])), bestimmung=f['bestimmung'],
                               bestimmung_struktur=f['struktur'], ab_lektion=f['ab_lektion'], ab_schritt=f['ab_schritt'],
                               herkunft='regel', status=STATUS, lemma_lektion=w['lektion']))
        lemma_liste.append(eintrag)
    return dict(schritte=schritte, lek=lek, W=W, lem=lem, formen=formen, nicht=nicht, unveraend=unveraend,
                lemma_liste=lemma_liste, gen=gen)


def schritte_L1_3(schritte):
    return [dict(id=s['id'], lektion=s['lektion'], titel=s['titel'], art=s.get('art_des_schritts'), seite=s.get('seite'),
                 tabellen=[dict(titel=t['titel'], spalten=t['spalten'], zeilen=t['zeilen']) for t in (s.get('formen') or [])])
            for s in schritte.values() if s['band'] == 1 and s['lektion'] <= MAXL]


def main():
    b = bauen()
    os.makedirs(AUS, exist_ok=True)
    pfad = AUS + '/formen_L01-L03.json'
    out = dict(
        beschreibung='Formen-Erzeugung Machbarkeitsprobe Band 1, L1-L3. Formen: ' + STATUS + '. Kein eigenes Latein ergänzt; Endungen aus Bestandstabellen abgelesen.',
        erzeugt_mit='/home/claude/skripte/formen/erzeuge_formen.py', quelle_bestand='bestand/lernziele.json, woerter.json, lemmata.json (Fassung 9)',
        lemmata=b['lemma_liste'], formen=b['formen'], nicht_erzeugbar=b['nicht'], unveraenderlich=b['unveraend'],
        grammatikschritte_L1_L3=schritte_L1_3(b['schritte']),
    )
    if os.path.exists(pfad):
        try:
            alt = laden(pfad)
            if 'tests' in alt:
                out['tests'] = alt['tests']
        except Exception:
            pass
    with open(pfad, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print('Lemmata (Lernwoerter L1-L3):', len(b['lemma_liste']), '| mit Formen:', len({f['lemma_id'] for f in b['formen']}),
          '| Formen:', len(b['formen']), '| nicht erzeugbar:', len(b['nicht']), '| unveraenderlich:', len(b['unveraend']))
    for n in b['nicht']:
        print('  nicht erzeugbar:', n['lemma_id'], n['nennform'], '-', n['grund'])


if __name__ == '__main__':
    main()
