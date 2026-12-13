#!/usr/bin/env python3
# Aufruf: python3 -I /home/claude/skripte/formen/abdeckung_gesamt.py
# Zaehlt ueber den ganzen Bestand (1.272 Lemmata, 205 Grammatikschritte), wie viele Lemmata je Wortart die fuer
# eine regelbasierte Formen-Erzeugung noetigen Angaben maschinenlesbar haben. Nur lesend.
# Schreibt /home/claude/latein/plan/formen_erzeugung/abdeckung_gesamt.json
import json, re, collections, unicodedata, glob, os

ROOT = '/home/claude/latein'
AUS = ROOT + '/plan/formen_erzeugung'
nfc = lambda s: unicodedata.normalize('NFC', s)

lem = json.load(open(ROOT + '/bestand/lemmata.json', encoding='utf-8'))['lemmata']
LZ = json.load(open(ROOT + '/bestand/lernziele.json', encoding='utf-8'))

LAT = set('abcdefghijklmnopqrstuvwxyzāēīōū')   # ĕ ĭ ŏ ŭ: Kurzzeichen (selten); Akzente (á é ó ...) = Druckakzent, kein Laengenzeichen
KURZZ = set('ĕĭŏŭ')
AKZENT = set('áéíóúëý')


def norm(a):
    return re.sub(r'\s+', ' ', a.replace('\n', ' ')).strip()


def haupt(a):
    """Angabe ohne Klammerzusatz/Semikolon-Teil."""
    a = norm(a)
    a = re.split(r';', a)[0]
    a = re.sub(r'\([^)]*\)', '', a)
    return a.strip().rstrip(',').strip()


def hat_akzent(a):
    return any(ch in AKZENT for ch in nfc(a))


def hat_kurzzeichen(a):
    return any(ch in KURZZ for ch in nfc(a))


def zaehle():
    Z = collections.defaultdict(collections.Counter)
    beispiele = collections.defaultdict(lambda: collections.defaultdict(list))

    def reg(art, kat, lid):
        Z[art][kat] += 1
        if len(beispiele[art][kat]) < 4:
            beispiele[art][kat].append(lid)

    for x in lem:
        art = x['wortart']
        a = x['stammformen_voll']['angabe']
        lid = x['lemma_id']
        g = x['grundform']
        n = norm(a)
        if hat_akzent(a) or hat_akzent(g):
            reg(art, 'LAENGE: Druckakzent statt Laengenzeichen (zusaetzlich)', lid)
        if hat_kurzzeichen(a) or hat_kurzzeichen(g):
            reg(art, 'LAENGE: Kurzzeichen im Stamm (zusaetzlich, z. B. capĕre)', lid)
        # ---------------- Substantive
        if art == 'substantiv':
            h = haupt(a)
            toks = [t.strip() for t in h.split(',')]
            gen = x['genus']
            sonder = bool(re.search(r'\(|;|Pl\.', n))
            if sonder:
                reg(art, 'Zusatz: Sonderhinweis in Angabe (Pl./Gen. Pl./Klammer)', lid)
            nom = re.split(r'[ ,]', h)[0]
            if len(toks) >= 2 and gen:
                gt = toks[1].split(' ')[0]
                if gt.startswith('-'):
                    if nom.endswith('er') and gt == '-ī':
                        reg(art, 'lesbar: Genitiv angegeben, aber er-Typ (puer/ager) nicht eindeutig', lid)
                    else:
                        reg(art, 'LESBAR: Genitivendung angegeben', lid)
                elif len(gt) > 1 and gt not in ('–',):
                    reg(art, 'LESBAR: Genitiv voll angegeben', lid)
                else:
                    reg(art, 'NICHT: Genitiv-Feld unlesbar', lid)
            elif gen and len(gen) == 1:
                g0 = gen[0]
                if (g0 == 'f' and nom.endswith('a')) or (g0 == 'm' and nom.endswith('us')) or (g0 == 'n' and nom.endswith('um')):
                    reg(art, 'LESBAR: ohne Genitiv, Klasse aus Nennform+Genus (a-/o-Dekl.)', lid)
                else:
                    reg(art, 'NICHT: kein Genitiv, Klasse nicht aus Nennform ableitbar', lid)
            else:
                reg(art, 'NICHT: Genus fehlt/mehrfach, kein Genitiv', lid)
        # ---------------- Verben
        elif art.startswith('verb'):
            st = x['stammformen_voll']['stufe']
            h = haupt(a)
            toks = [t.strip() for t in h.split(',') if t.strip()]
            inf = toks[0] if toks else ''
            if art != 'verb':
                reg(art, 'NICHT: defektiv/unpersoenlich - Einzelfall-Tabelle noetig', lid)
                continue
            if inf.endswith('īre') and len(toks) > 1 and re.search(r'eō$', toks[1]):
                reg(art, 'NICHT: Klasse nicht ableitbar (ire und Komposita, 1. Sg. auf -eo)', lid)
                continue
            if inf.endswith('ī') and not inf.endswith(('īre',)):
                reg(art, 'Zusatz: Deponens (Infinitiv auf -ī)', lid)
            if re.search(r'(esse|posse|velle|nōlle|mālle|ferre|fierī)$', inf):
                reg(art, 'Zusatz: unregelmaessig (esse/posse/velle/nolle/malle/ferre/fieri + Komposita)', lid)
            if inf.endswith(('āre', 'ēre', 'īre')):
                kl = 'ok'
            elif inf.endswith('ere') and len(toks) > 1 and toks[1].endswith(('ō', 'iō')):
                kl = 'ok'
            elif inf.endswith('ī') and len(toks) > 1 and toks[1].endswith('or'):
                kl = 'ok'
            else:
                kl = 'nein'
            if kl == 'nein':
                reg(art, 'NICHT: Klasse nicht ableitbar (Infinitiv/1. Sg. unklar)', lid)
                continue
            n_toks = len(toks)
            perf = toks[2] if n_toks > 2 else None
            ppp = toks[3] if n_toks > 3 else None
            if st == 'nur_infinitiv':
                if inf.endswith(('āre', 'ēre', 'īre')):
                    reg(art, 'TEIL: nur Infinitiv - Praesensformen ja, Perfekt/PPP fehlen', lid)
                else:
                    reg(art, 'NICHT: nur Infinitiv, kons./i-Erweiterung nicht unterscheidbar', lid)
            elif st == 'praesens':
                reg(art, 'TEIL: Praesensstamm (Inf.+1. Sg.), Perfekt/PPP fehlen', lid)
            elif st == 'perfekt':
                if ppp and ppp not in ('–', ''):
                    reg(art, 'LESBAR: komplett (Perfekt+PPP) [Stufe perfekt mit PPP-Token]', lid)
                else:
                    reg(art, 'TEIL: Perfekt ja, PPP fehlt ("–" oder nicht angegeben)', lid)
            elif st == 'ppp':
                reg(art, 'LESBAR: komplett (Inf., 1. Sg., Perfekt, PPP)', lid)
            else:
                reg(art, 'NICHT: Stufe unbekannt ' + st, lid)
            if re.search(r'\n|\(|/', a):
                reg(art, 'Zusatz: Sonderzeichen in Angabe (Zeilenumbruch/Klammer/Schraegstrich)', lid)
        # ---------------- Adjektive
        elif art == 'adjektiv':
            h = haupt(a)
            toks = [t.strip() for t in h.split(',') if t.strip()]
            if len(toks) == 3 and (toks[1].startswith('-') or True):
                reg(art, 'LESBAR: 3 Endungen (a/o-Typ, auch -er-Typ)', lid)
            elif len(toks) == 2:
                reg(art, 'LESBAR: 2 Endungen (zweiendig, i-Dekl.)', lid)
            elif len(toks) == 1 and re.search(r'Gen\.', norm(a)):
                reg(art, 'LESBAR: einendig mit Genitiv', lid)
            else:
                reg(art, 'NICHT: Muster nicht erkennbar', lid)
            if re.search(r'\(|/|\n', a):
                reg(art, 'Zusatz: Sonderzeichen in Angabe', lid)
        # ---------------- Pronomen, Numerale
        elif art in ('pronomen', 'numerale'):
            reg(art, 'TABELLE: Einzeltabelle noetig (Buchtabelle pruefen)', lid)
        # ---------------- unveraenderlich
        elif art in ('adverb', 'adverb/praeposition'):
            reg(art, 'KEINE FORMEN (unveraenderlich; Komparation/Adverbbildung braucht Verknuepfung zum Adjektiv)', lid)
        elif art in ('konjunktion', 'subjunktion', 'praeposition', 'partikel', 'interjektion'):
            reg(art, 'KEINE FORMEN (unveraenderlich)', lid)
        elif art == 'mehrwortausdruck':
            reg(art, 'NICHT: Mehrwortausdruck - Einzelfall', lid)
        else:
            reg(art, 'UNBEKANNT', lid)
    return Z, beispiele


def pronomen_in_buchtabellen():
    texte = ''
    for b in (1, 2, 3):
        d = json.load(open(ROOT + '/band%d/formen/band%d_formen_buch_konsens.json' % (b, b), encoding='utf-8'))
        for t in d['tabellen']:
            texte += ' ' + json.dumps(t, ensure_ascii=False)
    texte = nfc(texte)
    res = {}
    for x in lem:
        if x['wortart'] in ('pronomen', 'numerale'):
            first = nfc(x['grundform'].split(',')[0].split('/')[0].strip())
            res[x['lemma_id']] = first in texte
    return res


def grammatik():
    schr = [e for e in LZ if e['typ'] == 'schritt']
    out = collections.OrderedDict()
    for b in (1, 2, 3):
        S = [e for e in schr if e['band'] == b]
        fl = [e for e in S if e.get('art_des_schritts') == 'formenlehre']
        out[b] = dict(
            schritte=len(S),
            formenlehre=len(fl),
            formenlehre_mit_tabelle=sum(1 for e in fl if (e.get('formen') or [])),
            formenlehre_ohne_tabelle=[e['id'] for e in fl if not (e.get('formen') or [])],
            tabellen_gesamt=sum(len(e.get('formen') or []) for e in S),
            schritte_tabellenwunsch=[e['id'] for e in S if e.get('darstellung') == 'tabelle' and not (e.get('formen') or [])],
        )
    return out


def main():
    Z, bsp = zaehle()
    pron = pronomen_in_buchtabellen()
    G = grammatik()
    # Zusammenfassung "ausreichend fuer Regelerzeugung": LESBAR / KEINE FORMEN
    tab = {}
    for art, c in Z.items():
        tab[art] = dict(kategorien=dict(c), beispiele=bsp[art])
    pron_ok = sum(1 for v in pron.values() if v)
    erg = dict(lemmata_gesamt=len(lem), je_wortart=tab, pronomen_numerale_grundform_in_buchtabellen=dict(gesamt=len(pron), gefunden=pron_ok, nicht_gefunden=[k for k, v in pron.items() if not v]),
               grammatik=G)
    os.makedirs(AUS, exist_ok=True)
    with open(AUS + '/abdeckung_gesamt.json', 'w', encoding='utf-8') as f:
        json.dump(erg, f, ensure_ascii=False, indent=1)
    print('Lemmata gesamt', len(lem))
    for art in sorted(Z):
        c = Z[art]
        print('\n##', art)
        for k, v in sorted(c.items()):
            print('   %4d  %s   %s' % (v, k, bsp[art][k][:3]))
    print('\nPronomen/Numerale mit Grundform in Buchtabellen: %d von %d; nicht: %s' % (pron_ok, len(pron), erg['pronomen_numerale_grundform_in_buchtabellen']['nicht_gefunden']))
    for b, v in G.items():
        print('Band', b, {k: (v[k] if not isinstance(v[k], list) else (len(v[k]), v[k])) for k in v})


if __name__ == '__main__':
    main()
