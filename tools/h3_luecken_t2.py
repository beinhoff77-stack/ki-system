#!/usr/bin/env python3
"""H3-Lücken, Tranche 2: zwei Etappen aus den Entwurfs-Einheiten in freigegebene Themen (Entscheidung „Nur Lücken nachholen“):
  Teil ER  Etappe `einheitsrate` (Einheitsraten und Stückpreise, Entwurf groessen.verhaeltnisse) -> Einheit 67 (groessen.proportional Teil 1), hinter `verhaeltnis`
  Teil ST  Etappe `strecken` (Streckfaktor a, Entwurf funktionen.transformation)               -> Einheit 19 (funktionen.quadratisch), hinter `parameter`
Je Teil fünf Pakete (je Datei EINE do-Anweisung, unter 20 KB), gleiche ATOMARE AKTIVIERUNG wie Tranche 1 (tools/h3_luecken_t1.py):
  AUF_A, AUF_B, AUF_C  Aufgaben UNSICHTBAR einfügen; RF  Regel und Fehlbilder an den unsichtbaren Aufgaben; ETAPPE  schaltet alles in EINER Transaktion sichtbar.
Reihenfolge Einspielen je Teil: AUF_A -> AUF_B -> AUF_C -> RF -> ETAPPE; Rücknahme umgekehrt. Die beiden Teile sind voneinander unabhängig (andere Einheit, anderes Thema, anderes Reise-Land).
Erzeugt tools/tests/aus/h3_luecken_t2{er,st}_{auf_a,auf_b,auf_c,rf,etappe}_{probe,einspielen,ruecknahme}.sql und h3_luecken_t2{er,st}_kette_probe.psql.
Aufruf: python3 -I tools/h3_luecken_t2.py [--pruefen]     Themen-Dateien nachziehen: python3 -I tools/h3_luecken_t2.py --themen [--pruefen]
"""
import copy, hashlib, json, re, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(W / 'tools/h3_nachweis'))
from jsonb_text import jb  # noqa: E402

AUS = W / 'tools/tests/aus'
md5 = lambda s: hashlib.md5(s.encode('utf-8')).hexdigest()
DB = json.loads((W / 'tools/h3_nachweis/t2_stand.json').read_text(encoding='utf-8'))   # per SELECT gelesen am 14.12.2026
TRG_TABS = ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')
TRG_MD5 = DB['gemeinsam']['trg_md5']
SCHWER = ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')
PFLICHT_FUNKTIONEN = ('antwort_bewerten(schule.aufgabe, jsonb)', 'fehlbild_finden(schule.aufgabe, jsonb)', 'fehlbild_probeantwort(schule.aufgabe, text, integer, text)',
                      'aufgabe_schwer_zaehlt(schule.aufgabe)', 'aufgabe_zaehlt(schule.aufgabe)', 'wd_regel(text, integer)', 'karte_ziel(bigint, text)', 'karte_typen_noetig(bigint, text)', 'karte_schwer_noetig(bigint, text)')
TABS = ['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung',
        'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel',
        'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe']
NS_QUELLE = 'h3-luecken-t2: nicht schwer'

# Plätze (reihenfolge) der Entwurfs-Aufgaben: md5(jsonb-Text der Frage)[:6] -> Platz; in der Datenbank gesperrte (G) fehlen absichtlich. Gelesen 14.12.2026.
PLATZ = {
 'er': dict(t.split(':') for t in "d9639f:73 339534:74 46719c:75 e61b9f:76 8922ec:77 871181:78 c54510:80 ff7225:81 430835:82 fb24fa:83 9073bd:84 3a7bd0:85 8fc343:86 23e761:87 a58521:89 c03ec1:105 69b8b3:213 966671:214 b20160:215 93f1b1:325 db0e88:326 816537:327 9fe613:328 b865e3:329 6bb16d:330 66ea4c:350 db0756:351 6c7c6f:352 fa3e52:353 297b3e:354 15a1be:355 2e5118:393 ea524e:394 d1b58d:395 1352b8:396 bb7464:397 97fffc:398".split()),
 'st': dict(t.split(':') for t in "829ef5:37 9963ea:38 097f5f:43 38c6c5:44 f13c27:45 e8ee43:46 db962f:49 b02bf0:50 2783d6:51 9c6cb8:52 c48b73:103 e8f53b:207 782b5b:208 8fa0b9:209 b95691:313 4b993e:314 dd2db5:315 8956fb:316 ec0e13:317 0b062e:318 51dd6f:348 ddb3f5:349 869aef:373 8b50e5:374 538a2c:375 e3427c:376 19a767:377 ae341b:378 a32937:379 d35786:380".split())}
GESPERRT = {'er': {'a262d7', 'd01e46', 'f85bfe'}, 'st': {'8f7cd9', 'd3b924', '64a564', 'e1b472', '9ef14d', '9683f1', '3d5d21', '974123'}}
CFG = {
 'er': dict(key='er', tag='H3-T2ER', pre='h3_luecken_t2er', lz='einheitsrate', anker='verhaeltnis', eid=67, th=26, land=15, schl='groessen.proportional', draft='groessen.verhaeltnisse', ziel=6,
            regel='id.verhaeltnisse.wert_fuer_eins', ns_pre='H3T2ER:groessen.proportional#',
            kann='Preise und Geschwindigkeiten pro Einheit ausrechnen und Angebote über den Preis pro 100 g oder pro kg vergleichen',
            stadt=dict(name='Bayamo', breite=20.37368, laenge=-76.64272, geonames_id=3567597, geonames_name='Bayamo'),
            tf={'k': 'einheitsrate', 'text': 'Einheitsraten und Stückpreise', 'lernziele': ['einheitsrate']},
            ns=[(82, 'Zwei Angebote umrechnen und vergleichen genügt; wie in Stufe 2.'), (83, 'Zwei Angebote umrechnen und vergleichen genügt; wie in Stufe 2.')]),
 'st': dict(key='st', tag='H3-T2ST', pre='h3_luecken_t2st', lz='strecken', anker='parameter', eid=19, th=35, land=44, schl='funktionen.quadratisch', draft='funktionen.transformation', ziel=6,
            regel='id.funktionen.gleichung_form', ns_pre='H3T2ST:funktionen.quadratisch#',
            kann='bei y = a · x² den Streckfaktor a aus einem Punkt berechnen und Parabeln nach ihrer Enge vergleichen',
            stadt=dict(name='Kirkuk', breite=35.46806, laenge=44.39222, geonames_id=94787, geonames_name='Kirkuk'),
            tf={'k': 'strecken', 'text': 'Streckfaktor a bestimmen und vergleichen', 'lernziele': ['strecken']},
            ns=[(52, 'Zwei Beträge von a vergleichen genügt; ein Schritt.')]),
}
P = {}   # aktiver Teil (von use() gesetzt)


def use(key):
    c = CFG[key]; d = DB[key]
    P.clear(); P.update(c)
    P['db'] = d
    pos = (d['etappen_alt'] if key == 'er' else [s[4] for s in d['staedte']]).index(c['anker']) + 2   # Platz der neuen Etappe = Platz des Ankers + 1 (Etappen und Städte laufen gleich; Liste ist 0-basiert)
    P['pos'] = pos
    P['stadt_full'] = {'art': 'etappe', 'land_id': c['land'], 'thema_id': c['th'], 'einheit_id': c['eid'], 'lernziel': c['lz'], 'name': c['stadt']['name'], 'breite': c['stadt']['breite'], 'laenge': c['stadt']['laenge'],
                       'geonames_id': c['stadt']['geonames_id'], 'geonames_name': c['stadt']['geonames_name'], 'reihenfolge': pos, 'kuer_vorschlag': None}
    P['n_alt'] = len(d['staedte'])
    ns = [{'r': r, 'k': c['ns_pre'] + str(r), 'g': g} for r, g in c['ns']]
    P['ns_list'] = ns
    P['ns_h'] = md5(';'.join(f"{n['r']}|{n['k']}|{n['g']}|{NS_QUELLE}" for n in sorted(ns, key=lambda n: n['r'])))
    rows, et = daten()
    P['rows'] = rows; P['et'] = et
    P['inhalt_alt'] = inhalt_alt(); P['m_alt'] = md5(jb(P['inhalt_alt'])); assert P['m_alt'] == d['md5_inhalt'], (key, P['m_alt'])
    sw = lambda s1: [r['r'] for r in rows if r['p'] == 'uebung' and r['s'] == 3 and r.get('g') in SCHWER and not (s1 and r['r'] in {n['r'] for n in ns})]
    P['schwer1'] = sw(True); P['schwer0'] = sw(False)
    alt_st = [stadt_zeile(*z, pos=k + 1) for k, z in enumerate(d['staedte'])]
    neu_st = [stadt_zeile(*z, pos=k + 1 + (1 if k + 1 >= pos else 0)) for k, z in enumerate(d['staedte'])]
    P['st_alt'] = md5('|'.join(jb(x) for x in alt_st)); P['st_neu'] = md5('|'.join(jb(x) for x in neu_st))
    return P


def stadt_zeile(i, n, b, l, lz, g, gn, kv, pos):
    return {'id': i, 'art': 'etappe', 'name': n, 'breite': b, 'laenge': l, 'land_id': P['land'], 'lernziel': lz, 'thema_id': P['th'], 'einheit_id': P['eid'], 'geonames_id': g, 'reihenfolge': pos, 'geonames_name': gn, 'kuer_vorschlag': kv}


def fb_daten():
    """Fehlbilder (Platz, nr, art, luecke, wert, text) aus tools/h3_nachweis/fb_t2.py; geprüft mit regelbezug_sql.fehlbilder"""
    sys.path.insert(0, str(W / 'tools'))
    import fb_t2
    return sorted(fb_t2.zeilen(P['key']), key=lambda x: (x[0], x[1]))


def fb_hash(z):
    return md5(';'.join('%d%s' % (p, jb({'nr': n, 'art': a, 'luecke': l, 'wert': str(w), 'beschreibung': t, 'fehlbild': None, 'regel': None})) for p, n, a, l, w, t in z))


def text_neu(platz, t):
    """Textkorrekturen: bisher keine nötig (Eingabereihenfolge steht bei den Mehrfeld-Aufgaben im Text; Gegenprüfung der Aufgaben durch zwei Rechner, tools/h3_nachweis/nw_t2.py)"""
    return t


def karte_neu():
    """Erklärkarte der Etappe (Entwurfskarte, für die Einheit angepasst)"""
    if P['key'] == 'er':
        d = json.loads((W / f"inhalte/themen/{P['draft']}.json").read_text(encoding='utf-8'))
        et = copy.deepcopy([e for e in d['inhalt']['etappen'] if e['lernziel'] == P['lz']][0])
        et['schritte'].append({'text': 'Auch Geschwindigkeit ist eine Einheitsrate: 150 km in 3 Stunden sind 150 km : 3 h = ⟦50 km/h⟧.'})
        et['schritte'].append({'text': 'Kennst du die Rate, rechnest du mit mal weiter: 50 km/h · 4 h = ⟦200 km⟧.'})
        return et
    return {'lernziel': 'strecken', 'titel': 'Der Streckfaktor a', 'regel': 'Bei y = a · x² gilt a = y : x². Je größer |a|, desto ⟦enger⟧ ist die Parabel; ein negatives a öffnet sie nach unten.',
            'bild': {'typ': 'koordinaten', 'x': [-4, 4], 'y': [-9, 9], 'graphen': [{'art': 'poly', 'k': [0, 0, 1], 'name': 'y = x²'}, {'art': 'poly', 'k': [0, 0, 2], 'name': 'y = 2x²'}, {'art': 'poly', 'k': [0, 0, -0.5], 'name': 'y = −0,5x²'}]},
            'schritte': [{'text': 'Gegeben: Die Parabel y = a · x² geht durch P(2 | 6). Setze P ein: 6 = a · 2² = a · 4.', 'bild': {'punkte': [{'x': 2, 'y': 6, 'name': 'P(2 | 6)'}]}},
                         {'text': 'Teile durch x²: a = 6 : 4 = ⟦1,5⟧. Wegen 1,5 > 1 ist die Parabel enger als y = x².', 'bild': {'graphen': [{'art': 'poly', 'k': [0, 0, 1], 'name': 'y = x²'}, {'art': 'poly', 'k': [0, 0, 1.5], 'name': 'y = 1,5x²'}], 'punkte': [{'x': 2, 'y': 6, 'name': 'P(2 | 6)'}]}},
                         {'text': 'Umgekehrt: Für y = 1,5x² an der Stelle x = −2 quadrierst du zuerst: (−2)² = 4. Dann mal 1,5: y = ⟦6⟧.'},
                         {'text': 'Zwei Parabeln vergleichst du über den Betrag von a: Bei y = −4x² und y = 3x² ist |−4| = 4 größer als 3. Also ist y = −4x² die engere (und nach unten geöffnet).'}],
            'fehler': 'y = 2x² für x = −2 nicht als (2 · (−2))² = 16 rechnen. Erst ⟦quadrieren⟧: (−2)² = 4, dann mal 2: y = 8.',
            'einstieg': 'Zwei Scheinwerfer-Spiegel haben beide die Form y = a · x², aber der eine ist viel enger gebogen. Die Zahl a, der ⟦Streckfaktor⟧, legt fest, wie eng oder weit die Parabel ist. Du lernst, a aus einem Punkt zu berechnen.',
            'woerter': [['Streckfaktor', 'die Zahl a in y = a · x²; sie bestimmt, wie eng oder weit die Parabel ist'], ['enger und weiter', 'enger: |a| > 1, die y-Werte wachsen schneller; weiter: |a| < 1'], ['Betrag', 'der Abstand zur 0 ohne Vorzeichen: |−4| = 4']]}


def roh():
    """[(platz, Aufgabe als Themen-Eintrag mit korrigiertem Text)] der freigegebenen Entwurfs-Aufgaben"""
    d = json.loads((W / f"inhalte/themen/{P['draft']}.json").read_text(encoding='utf-8'))
    out = []
    for a in d['aufgaben']:
        if a['l'] != P['lz']: continue
        k = md5(jb(a['f']))[:6]
        if k in GESPERRT[P['key']]: continue
        platz = int(PLATZ[P['key']][k]); b = copy.deepcopy(a)
        b['f']['text'] = text_neu(platz, b['f']['text'])
        out.append((platz, b))
    assert len(out) == len(PLATZ[P['key']]), (len(out), len(PLATZ[P['key']]))
    out.sort(key=lambda x: x[0])
    return out, d


def daten():
    rows = []
    for platz, a in roh()[0]:
        r = {'r': platz, 'p': a['p'], 's': a['s'], 'y': a['y'], 'f': a['f'], 'o': a['o'], 'w': a['w']}
        if a.get('g'): r['g'] = a['g']
        if a.get('h') is not None: r['h'] = a['h']
        if 'a' in a: r['a'] = a['a']
        rows.append(r)
    return rows, karte_neu()


def teil_von(r):
    """0 = Paket AUF_A (Übung Stufe 1/2), 1 = AUF_B (Übung Stufe 3), 2 = AUF_C (Bonus, Test, Korrektur, Sicherung)"""
    return 0 if r['p'] == 'uebung' and r['s'] in (1, 2) else 1 if r['p'] == 'uebung' else 2
PART_SQL = ["a.pool = 'uebung' and a.stufe in (1, 2)", "a.pool = 'uebung' and a.stufe = 3", "a.pool <> 'uebung'"]
PART_NAME = ['AUF_A', 'AUF_B', 'AUF_C']


def kanon(r, frei):
    """komplette Zeile ohne id, wie to_jsonb(aufgabe) sie liefert (alle 21 Spalten; Defaults eingesetzt)"""
    return {'einheit_id': P['eid'], 'thema_id': P['th'], 'teilfaehigkeit': P['lz'], 'art': {'uebung': 'uebung', 'bonus': 'uebung', 'test': 'blocktest'}.get(r['p'], 'nachtest'), 'stufe': r['s'], 'variante_gruppe': P['lz'],
            'antworttyp': r['y'], 'frage': r['f'], 'antworten': r.get('a'), 'loesung': r['o'], 'tipp': r.get('h'), 'loesungsweg': r['w'], 'punkte_max': 1, 'reihenfolge': r['r'], 'pool': r['p'],
            'freigegeben': frei, 'typ': r.get('g'), 'expedition_id': None, 'form': None, 'teil': None, 'zaehlt': None}


def satzhash(rows, frei):
    hs = sorted(md5(jb(kanon(r, frei))) for r in rows)
    return [len(hs), md5(','.join(hs)) if hs else '']


def zustaende(rows):
    te = lambda k: [r for r in rows if teil_von(r) <= k]
    return [satzhash([], False)] + [satzhash(te(k), False) for k in range(3)] + [satzhash(rows, True)]


def pflicht_pfade(b):
    """alle Listen der Pflicht-Lernziele einer Bewertung (Pfade als jsonb-Pfad-Text)"""
    return ['{bewertung,lernziele_pflicht}'] + ['{bewertung,pflicht_je_schulart,%s}' % g for g in b.get('pflicht_je_schulart', {})]


def liste_pfad(b, pfad):
    p = pfad.strip('{}').split(',')[1:]
    for k in p: b = b[k]
    return b


def inhalt_alt():
    d = DB[P['key']]
    if P['key'] == 'er':
        p = json.loads((W / 'inhalte/themen/groessen.proportional.json').read_text(encoding='utf-8'))['inhalt']
        ink = {k: copy.deepcopy(d['db'][k]) for k in ('ziel', 'merke', 'quellen', 'abschnitte', 'teilfaehigkeiten', 'bewertung')}
        ink['etappen'] = [e for e in p['etappen'] if e['lernziel'] in d['etappen_alt']]
        assert [e['lernziel'] for e in ink['etappen']] == d['etappen_alt']
        return ink
    ink = json.loads((W / 'inhalte/themen/funktionen.quadratisch.json').read_text(encoding='utf-8'))['inhalt']
    ink['quellen'] = d['db']['quellen']   # Stand der Datenbank (die Datei hat andere Quellentexte)
    lz = P['lz']   # Datei schon nachgezogen (--themen)? Dann die neue Etappe wieder herausnehmen: Vorzustand = Stand der Datenbank
    ink['etappen'] = [e for e in ink['etappen'] if e['lernziel'] != lz]
    for ab in ink['abschnitte']: ab['lernziele'] = [x for x in ab['lernziele'] if x != lz]
    ink['teilfaehigkeiten'] = [t for t in ink['teilfaehigkeiten'] if t['k'] != lz]
    for pf in pflicht_pfade(ink['bewertung']): liste_pfad(ink['bewertung'], pf)[:] = [x for x in liste_pfad(ink['bewertung'], pf) if x != lz]
    return ink


def inhalt_neu(alt, et):
    n = json.loads(json.dumps(alt)); ets = n['etappen']; lz = P['lz']
    i = [e['lernziel'] for e in ets].index(P['anker'])
    ets.insert(i + 1, et)
    for ab in n['abschnitte']:
        if P['anker'] in ab['lernziele']: ab['lernziele'].insert(ab['lernziele'].index(P['anker']) + 1, lz)
    n['teilfaehigkeiten'].append(P['tf'])
    reihe = [e['lernziel'] for e in ets]
    for pf in pflicht_pfade(n['bewertung']):   # Pflicht in der Standardliste und in jeder Schulart-Liste, in der Reihenfolge der Etappen (Entscheidung nach Vorbild Tranche 1: Pflicht, nicht Vertiefung)
        l = liste_pfad(n['bewertung'], pf)
        assert l == [x for x in reihe if x in l], (pf, l)
        l[:] = [x for x in reihe if x == lz or x in l]
    return n


def fill(s, **kw):
    for k, v in kw.items(): s = s.replace('@' + k + '@', str(v))
    return s


def fin(s):
    """Platzhalter des Teils einsetzen (nach dem Zusammenbau jeder Datei); Zeilenkommentare im SQL-Text außerhalb der Kopfzeilen entfallen (Größe < 20 000 Bytes)"""
    kopf, _, rest = s.partition('\ndo $')
    rest = re.sub(r"[ \t]+-- [^'\n]*$", '', rest, flags=re.M); rest = re.sub(r'^[ \t]*-- [^\n]*\n', '', rest, flags=re.M)
    s = kopf + '\ndo $' + rest.replace(' ABBRUCH – nichts geändert: ', ' ABBRUCH, unverändert: ')
    for k, v in (('TAG', P['tag']), ('E', P['eid']), ('TH', P['th']), ('LAND', P['land']), ('LZ', P['lz']), ('ANKER', P['anker']), ('NALT', P['n_alt']), ('NNEU', P['n_alt'] + 1), ('ZIEL', P['ziel']), ('POS', P['pos']), ('SCHL', P['schl'])):
        s = s.replace('@' + k + '@', str(v))
    assert '@' not in s.replace('@@', ''), [x for x in s.split('\n') if '@' in x][:2]
    return s

KOPF = """-- H3-Lücken Tranche 2 (@LZ@) ({paket}): {was}
-- Erzeugt von tools/h3_luecken_t2.py. Ein do-Block; nur auf ausdrücklichen Satz des Projektleiters. Probe = Einspielen bis auf v_probe. Reihenfolge A, B, C, RF, ETAPPE; Rücknahme umgekehrt.
"""

# Eingangsprüfung: Tabellen, Auslöser (Definition, Funktionskörper, Aktivierung), genau Einheit @E@, Eingangsstatus freigegeben/Version 1
VORBED = """  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception '@T@ ABBRUCH – nichts geändert: eine der 34 geprüften Tabellen fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in (@TRGTABS@)) is distinct from '@TRG@' then
    raise exception '@T@ ABBRUCH – nichts geändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = @TH@ and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[@E@]::bigint[] then raise exception '@T@ ABBRUCH – nichts geändert: Thema @TH@ hat nicht nur Einheit @E@ (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = @E@ for no key update;   -- sperren; ID-Menge danach noch einmal
  if array(select e.id from schule.einheit e where e.thema_id = @TH@ and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception '@T@ ABBRUCH – nichts geändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception '@T@ ABBRUCH – nichts geändert: Einheit @E@ nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);"""

# Zustand der ganzen Aufgabenmenge: Anzahl + md5 über die md5 der KOMPLETTEN Zeilen (ohne id), sortiert; Treffer in der Zustandsliste v_hz (0..4)
ZUSTAND = """  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = @E@ and (a.variante_gruppe = '@LZ@' or a.teilfaehigkeit = '@LZ@');
  @V@ := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if @V@ is null then raise exception '@T@ ABBRUCH – nichts geändert: Aufgaben der Etappe @LZ@ (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (@V@ = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = '@LZ@') then
    raise exception '@T@ ABBRUCH – nichts geändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', @V@; end if;"""

ZUSTAND2 = """  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), '') into v_n, v_h from schule.aufgabe a where a.einheit_id = @E@ and (a.variante_gruppe = '@LZ@' or a.teilfaehigkeit = '@LZ@');
  if (v_n::text, v_h) is distinct from (v_hz->@S@->>0, v_hz->@S@->>1) then v_f := v_f || format('Aufgaben nicht im Zustand @S@ (%s Zeilen)', v_n); end if;"""

AUDIT = """  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;"""



STM_SQL = "select md5(string_agg((to_jsonb(s) || jsonb_build_object('breite', trim_scale(s.breite), 'laenge', trim_scale(s.laenge)))::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = @LAND@ and s.art = 'etappe' and s.id is distinct from $1"   # die alten Städte (ohne die neue); Skala der Koordinaten normalisiert (Datenbank liefert numeric(9,5): 6.95000)


def FP(excl=None, einheit=False, stadt=False):
    """Fingerabdruck aller Tabellen (je Zeile md5, sortiert nach md5; reine Löschungen fallen auf). excl: Tabelle -> where-Text mit $1 (IDs), $2 (Stadt-IDs), $3 (Schwelle)"""
    txt = "case t.n"
    if stadt: txt += """ when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = @LAND@ and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text'"""
    if einheit: txt += """ when 'einheit' then '(case when x.id = @E@ then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text'"""
    txt += " else 'x::text' end"
    if txt == "case t.n else 'x::text' end": txt = "'x::text'"
    wh = "case t.n" + ''.join(f" when '{t}' then ' {w}'" for t, w in (excl or {}).items()) + " else '' end"
    if not excl: wh = "''"
    return ("  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)', " + txt + ", '|', " + txt + ", '', t.n, " + wh + "), ', ' order by t.o)\n"
            "            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';")


# Verweise von Kinder-/Test-/Rückmelde-Daten auf die Aufgaben (Rücknahme gesperrt statt gelöscht); @EIGENE@ = eigene Tabellen des Pakets, die vorher schon abgebaut sein müssen/dürfen
REFS = """  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe'@EIGENE@) loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\\m(' || array_to_string(v_ids, '|') || ')\\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;"""


def kopf_decl(name, probe, daten_sql, hz, extra_decl=''):
    return ("do $" + name + "$\ndeclare\n  v_chain boolean;\n  v_probe boolean := " + ('true' if probe else 'false') + ";\n" + daten_sql +
            "  v_hz constant jsonb := '" + json.dumps(hz) + "'::jsonb;\n"
            "  v_tabs constant text[] := array[" + ', '.join("'" + t + "'" for t in TABS) + "];\n"
            "  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_pre bigint[] := '{}';\n"
            "  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_inh jsonb; v_pos int; v_nst bigint; v_nsh int; v_land bigint[]; v_st_id bigint; v_nrg int; v_nfb int;" + extra_decl + "\n"
            "begin\n  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);\n  v_chain := pg_current_xact_id_if_assigned() is not null; v_xid := pg_current_xact_id()::xid;\n")


def aufg(mode, rows, hz, k):
    """Paket AUF_A/B/C (k = 0, 1, 2): fügt die Aufgaben des Teils UNSICHTBAR ein bzw. löscht sie"""
    probe = mode == 'probe'; T = '@TAG@-' + PART_NAME[k]; P = k + 1
    mine = [r for r in rows if teil_von(r) == k]
    dj = json.dumps(mine, ensure_ascii=False, separators=(',', ':')); assert '$h3j$' not in dj
    decl = kopf_decl('h3a', probe, "  v_d constant jsonb := $h3j$" + dj + "$h3j$::jsonb;\n", hz, ' v_new bigint[] := \'{}\';')
    vorb = fill(VORBED, T=T, TRG=TRG_MD5, TRGTABS=', '.join("'" + t + "'" for t in TRG_TABS))
    zu = lambda v: fill(ZUSTAND, T=T, V=v)
    part = PART_SQL[k]
    FPA = FP({'aufgabe': 'where x.id <> all($1)'})
    if mode == 'ruecknahme':
        body = f"""
{zu('v_i')}
  if v_i > {P} then raise exception '{T} ABBRUCH – nichts geändert: erst die späteren Pakete zurücknehmen (Zustand %)', v_i; end if;
  v_pre := array(select a.id from schule.aufgabe a where a.einheit_id = @E@ and (a.variante_gruppe = '@LZ@' or a.teilfaehigkeit = '@LZ@') and {part} order by a.id);   -- die ganze Kette: IDs aller vorhandenen Aufgaben
{fill(REFS, EIGENE='')}
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
{FPA}
  execute v_sql into v_fp_vor using v_pre;
  if v_i = {P} then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = @E@; end if;   -- aufgabe_schutz: freigegebene Einheit nur kurz (Vorbild: ee1-29, bestand_berichtigung)
    delete from schule.aufgabe where id = any(v_pre) and einheit_id = @E@;
    get diagnostics v_nrg = row_count;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = @E@; end if;
    if v_nrg <> jsonb_array_length(v_d) then v_f := v_f || format('%s statt {len(mine)} Aufgaben gelöscht', v_nrg); end if;
  end if;
{zu('v_j')}
  if v_j is distinct from least(v_i, {k}) then v_f := v_f || format('Zustand nach der Rücknahme %s statt %s', v_j, least(v_i, {k})); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = @E@;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile @E@ verändert'); end if;
  execute v_sql into v_fp_nach using '{{}}'::bigint[];
  if v_fp_vor is distinct from v_fp_nach then v_f := array_append(v_f, 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur die Aufgaben des Pakets entfernen)'); end if;
{AUDIT}
  if not v_chain and v_audit is distinct from (case when v_i = {P} then jsonb_build_object('einheit', 1) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', case when v_i = {P} then 'neu' else 'alt' end, 'geloescht', case when v_i = {P} then v_nrg else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{T} Rücknahme fertig: %', v_bericht::text;
end $h3a$;
"""
        return KOPF.format(paket=PART_NAME[k], was=f'löscht die {len(mine)} (unsichtbaren) Aufgaben dieses Teils (nur im erwarteten Zustand, nicht solange spätere Pakete oder Verweise da sind)') + decl + vorb + body
    body = f"""
{zu('v_i')}
  if v_i < {k} then raise exception '{T} ABBRUCH – nichts geändert: Reihenfolge verletzt, erst die Pakete davor einspielen (Zustand %)', v_i; end if;
  v_pre := case when v_i >= {P} then array(select a.id from schule.aufgabe a where a.einheit_id = @E@ and (a.variante_gruppe = '@LZ@' or a.teilfaehigkeit = '@LZ@') and {part} order by a.id) else '{{}}' end;
{FPA}
  execute v_sql into v_fp_vor using v_pre;
  if v_i = {k} then   -- Einspielen: UNSICHTBAR (freigegeben = false), nichts davon liefert eine Funktion der App aus
    insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, punkte_max, reihenfolge, pool, freigegeben, typ, form, zaehlt)
      select @E@, @TH@, '@LZ@', case x->>'p' when 'uebung' then 'uebung' when 'bonus' then 'uebung' when 'test' then 'blocktest' else 'nachtest' end, (x->>'s')::smallint, '@LZ@', x->>'y', x->'f', x->'a', x->'o',
             x->>'h', x->>'w', 1, (x->>'r')::int, x->>'p', false, x->>'g', null, null from jsonb_array_elements(v_d) x order by (x->>'r')::int;
  end if;
{zu('v_j')}
  if v_j is distinct from greatest(v_i, {P}) then v_f := v_f || format('Zustand nach dem Einspielen %s statt %s', v_j, greatest(v_i, {P})); end if;
  if exists (select 1 from schule.aufgabe a where a.id = any(v_ids) and a.freigegeben) and v_j < 4 then v_f := array_append(v_f, 'sichtbare Aufgabe vor der Etappe'); end if;
  v_new := array(select a.id from schule.aufgabe a where a.id = any(v_ids) and {part} order by a.id);
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = @E@;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile @E@ verändert'); end if;
  execute v_sql into v_fp_nach using v_new;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s von {len(TABS)})', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
{AUDIT}
  if not v_chain and v_audit is distinct from (case when v_i = {k} then jsonb_build_object('aufgabe', jsonb_array_length(v_d)) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur aufgabe)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', case when v_i = {k} then 'alt' else 'neu' end, 'aufgaben_dieses_teils', cardinality(v_new), 'zustand_nachher', v_j, 'sichtbar', exists (select 1 from schule.aufgabe a where a.id = any(v_new) and a.freigegeben), 'schreibzeilen_je_tabelle', v_audit,
    'je_pool', (select jsonb_object_agg(pool, n) from (select a.pool, count(*) n from schule.aufgabe a where a.id = any(v_new) group by 1) q));
  if v_probe then raise exception 'PROBELAUF bestanden ({T}): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice '{T} eingespielt (Sichtbarkeit: siehe Bericht, vor ETAPPE unsichtbar): %', v_bericht::text;
end $h3a$;
"""
    return KOPF.format(paket=PART_NAME[k], was=f'{len(mine)} Aufgaben der Entwurfs-Etappe @LZ@ UNSICHTBAR in Einheit @E@ (bruch.brueche); Plätze wie im Entwurf') + decl + vorb + body


def rf_pruefung(T, rows, fbz, ids='v_ids'):
    return f"""  select count(*) into v_nrg from schule.aufgabe_regel q0 where q0.aufgabe_id = any({ids}) and q0.regel = '{P['regel']}';
  select count(*), md5(string_agg(a.reihenfolge || (to_jsonb(f) - 'am' - 'aufgabe_id')::text, ';' order by a.reihenfolge, f.nr)) into v_nfb, v_ist_h from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any({ids});"""


def rf(mode, rows, hz):
    """Paket RF: Regel (aufgabe_regel) für alle Aufgaben der Etappe und Fehlbilder (aufgabe_fehlbild) der Übungen, an den unsichtbaren Aufgaben. Einspielen = reine Einfügungen / Rücknahme = reine Löschungen."""
    probe = mode == 'probe'; T = '@TAG@-RF'
    fbz = fb_daten()
    dj = json.dumps([[p_, n, art, l, w, t] for p_, n, art, l, w, t in fbz], ensure_ascii=False, separators=(',', ':')); assert '$h3j$' not in dj
    decl = kopf_decl('h3r', probe, "  v_d constant jsonb := $h3j$" + dj + "$h3j$::jsonb;\n  v_n_fb constant int := " + str(len(fbz)) + "; v_fbh constant text := '" + fb_hash(fbz) + "'; v_regel constant text := '" + P['regel'] + "';\n", hz)
    vorb = fill(VORBED, T=T, TRG=TRG_MD5, TRGTABS=', '.join("'" + t + "'" for t in TRG_TABS))
    zu = fill(ZUSTAND, T=T, V='v_i')
    grund = f"""
{zu}
  if v_i < 3 then raise exception '{T} ABBRUCH – nichts geändert: erst die Pakete AUF_A, AUF_B und AUF_C (Zustand %)', v_i; end if;
{rf_pruefung(T, rows, fbz)}
  if v_nrg = 0 and v_nfb = 0 and not exists (select 1 from schule.aufgabe_regel q0 where q0.aufgabe_id = any(v_ids)) then v_z := 'alt';
  elsif v_nrg = {len(rows)} and v_nfb = v_n_fb and v_ist_h = v_fbh then v_z := 'neu';
  else raise exception '{T} ABBRUCH – nichts geändert: Regel/Fehlbilder der Aufgaben weder leer noch wie im Paket (% Regeln, % Fehlbilder)', v_nrg, v_nfb; end if;
{FP({'aufgabe_fehlbild': 'where x.aufgabe_id <> all($1)', 'aufgabe_regel': 'where x.aufgabe_id <> all($1)'})}
  execute v_sql into v_fp_vor using v_ids;
"""
    if mode == 'ruecknahme':
        body = f"""
{zu}
  if v_i = 0 then if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): schon zurückgenommen, nichts zu tun'; end if; raise notice '{T} Rücknahme: schon zurückgenommen, nichts zu tun'; return; end if;
  if v_i < 3 then raise exception '{T} ABBRUCH – nichts geändert: erst die Pakete AUF_A, AUF_B und AUF_C (Zustand %)', v_i; end if;
""" + grund.split("(Zustand %)', v_i; end if;\n",1)[1] + f"""  if v_i = 4 then raise exception '{T} ABBRUCH – nichts geändert: Etappe @LZ@ ist sichtbar (erst Rücknahme @TAG@-ETAPPE)'; end if;
  if exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = any(v_ids) and f.regel is not null) then v_f := array_append(v_f, 'Fehlbild mit eigener Regel'); end if;
{fill(REFS, EIGENE=", 'aufgabe_regel', 'aufgabe_fehlbild'")}
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
  if v_z = 'neu' then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = @E@; end if;   -- regelbezug_schutz: freigegebene Einheit nur kurz
    delete from schule.aufgabe_fehlbild where aufgabe_id = any(v_ids);
    delete from schule.aufgabe_regel where aufgabe_id = any(v_ids);
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = @E@; end if;
  end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = @E@;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile @E@ verändert'); end if;
  if (select count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = any(v_ids)) > 0 or (select count(*) from schule.aufgabe_regel q0 where q0.aufgabe_id = any(v_ids)) > 0 then v_f := array_append(v_f, 'Regel/Fehlbilder noch da'); end if;
  execute v_sql into v_fp_nach using v_ids;
  if v_fp_vor is distinct from v_fp_nach then v_f := array_append(v_f, 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur Regel und Fehlbilder des Pakets entfernen)'); end if;
{AUDIT}
  if not v_chain and v_audit is distinct from (case when v_z = 'neu' then jsonb_build_object('einheit', 1) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'regeln_geloescht', case when v_z = 'neu' then v_nrg else 0 end, 'fehlbilder_geloescht', case when v_z = 'neu' then v_nfb else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{T} Rücknahme fertig: %', v_bericht::text;
end $h3r$;
"""
        return KOPF.format(paket='RF', was=f'entfernt Regel ({len(rows)}) und Fehlbilder ({len(fbz)}) der Aufgaben der Etappe @LZ@ (nur im Zustand "unsichtbar", ohne Etappe im Inhalt)') + decl + vorb + body
    body = grund + f"""  -- Einspielen: reine Einfügungen an den UNSICHTBAREN Aufgaben (aufgabe_regel_schutz/aufgabe_fehlbild_schutz sperren nur Ändern und Löschen)
  if v_z = 'alt' and v_i = 4 then raise exception '{T} ABBRUCH – nichts geändert: Aufgaben sind schon sichtbar, aber Regel/Fehlbilder fehlen'; end if;
  if v_z = 'alt' then
    insert into schule.aufgabe_regel (aufgabe_id, regel) select i, v_regel from unnest(v_ids) i;
    insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung)
      select a.id, (x->>1)::smallint, x->>2, (x->>3)::smallint, x->>4, x->>5 from jsonb_array_elements(v_d) x join schule.aufgabe a on a.id = any(v_ids) and a.pool = 'uebung' and a.reihenfolge = (x->>0)::int;
  end if;
  -- Selbstprüfung
{rf_pruefung(T, rows, fbz)}
  if v_nrg <> {len(rows)} then v_f := v_f || format('Regel: %s statt {len(rows)}', v_nrg); end if;
  if v_nfb <> v_n_fb or v_ist_h is distinct from v_fbh then v_f := v_f || format('Fehlbilder: %s statt {len(fbz)} oder Inhalt weicht ab', v_nfb); end if;
  if (select count(*) from schule.aufgabe_regel x) < v_nrg then v_f := array_append(v_f, 'Regelzeilen verschwunden'); end if;
  if to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null then
    v_f := array_append(v_f, 'Funktion fehlbild_finden, fehlbild_probeantwort oder antwort_bewerten fehlt (nicht prüfbar)');
  else
    -- jede gespeicherte Fehlantwort: als Antwort falsch UND von fehlbild_finden genau diesem Fehlbild zugeordnet; jede Lösung wird als richtig gewertet
    for v_g in select f.* from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any(v_ids) order by a.reihenfolge, f.nr loop
      select * into v_a from schule.aufgabe a where a.id = v_g.aufgabe_id;
      v_b := schule.fehlbild_probeantwort(v_a, v_g.art, v_g.luecke, v_g.wert);
      if coalesce((schule.antwort_bewerten(v_a, v_b)->>'richtig')::boolean, true) then v_f := v_f || format('Aufgabe %s Fehlbild %s: die Fehlantwort wird als richtig gewertet', v_a.id, v_g.nr); end if;
      if schule.fehlbild_finden(v_a, v_b) is distinct from v_g.nr then v_f := v_f || format('Aufgabe %s Fehlbild %s: wird von fehlbild_finden nicht erkannt', v_a.id, v_g.nr); end if;
    end loop;
    for v_a in select a.* from schule.aufgabe a where a.id = any(v_ids) order by a.id loop
      v_b := case v_a.antworttyp when 'zahl' then jsonb_build_object('wert', replace(v_a.loesung->>'wert', '.', ',')) when 'auswahl' then jsonb_build_object('index', v_a.loesung->'index') when 'luecken' then jsonb_build_object('werte', v_a.loesung->'werte') end;
      if not coalesce((schule.antwort_bewerten(v_a, v_b)->>'richtig')::boolean, false) then v_f := v_f || format('Aufgabe %s: Lösung wird nicht als richtig bewertet', v_a.id); end if;
    end loop;
  end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = @E@;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile @E@ verändert'); end if;
  execute v_sql into v_fp_nach using v_ids;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s von {len(TABS)})', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
{AUDIT}
  if not v_chain and v_audit is distinct from (case when v_z = 'alt' then jsonb_build_object('aufgabe_regel', {len(rows)}, 'aufgabe_fehlbild', v_n_fb) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur aufgabe_regel und aufgabe_fehlbild)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'regeln', v_nrg, 'fehlbilder', v_nfb, 'aufgaben_mit_fehlbild', (select count(distinct f.aufgabe_id) from schule.aufgabe_fehlbild f where f.aufgabe_id = any(v_ids)), 'sichtbar', v_i = 4, 'schreibzeilen_je_tabelle', v_audit, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden ({T}): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice '{T} eingespielt: %', v_bericht::text;
end $h3r$;
"""
    return KOPF.format(paket='RF', was=f'Regel ({P['regel']}) für alle {len(rows)} Aufgaben und {len(fbz)} Fehlbilder der Übungen der Etappe @LZ@ in Einheit @E@ (unsichtbare Aufgaben)') + decl + vorb + body


def etappe(mode, rows, et, hz):
    """Paket ETAPPE: schaltet in EINER Transaktion alles sichtbar (Aufgaben, Etappe im Inhalt als PFLICHT, Kann-Satz, Stadt, Kennzeichnung nicht schwer)"""
    probe = mode == 'probe'; T = '@TAG@-ETAPPE'
    PFAD = 'array[' + ', '.join("'" + p_ + "'" for p_ in pflicht_pfade(P['inhalt_alt']['bewertung'])) + ']'; SW1 = ', '.join(map(str, P['schwer1'])); SW0 = ', '.join(map(str, P['schwer0']))
    alt = inhalt_alt(); neu = inhalt_neu(alt, et)
    assert md5(jb(alt)) == P['m_alt']
    assert neu['bewertung']['lernziele_pflicht'].count(P['lz']) == 1 and P['lz'] not in neu['bewertung']['lernziele_vertiefung']
    X = {'et': et, 'tf': P['tf'], 'kann': P['kann'], 'stadt': P['stadt_full'], 'ns': P['ns_list'], 'q': NS_QUELLE}
    if mode == 'ruecknahme': X = {'kann': P['kann'], 'stadt': P['stadt_full']}   # die Rücknahme braucht Karte, Teilfähigkeit und Kennzeichnung nicht (Inhalt per md5 gebunden)
    xj = json.dumps(X, ensure_ascii=False, separators=(',', ':')); assert '$h3j$' not in xj
    fbz = fb_daten()
    decl = kopf_decl('h3e', probe, "  v_x constant jsonb := $h3j$" + xj + "$h3j$::jsonb;\n  v_m_alt constant text := '" + P['m_alt'] + "'; v_m_neu constant text := '" + md5(jb(neu)) + "'; v_sn constant text := $s$" + STM_SQL + "$s$; v_n_auf constant int := " + str(len(rows)) + "; v_fbh constant text := '" + fb_hash(fbz) + "';\n"
                     "  v_st_alt constant text := '" + P['st_alt'] + "'; v_st_neu constant text := '" + P['st_neu'] + "'; v_nsx constant text := '" + P['ns_h'] + "';\n", hz, ' v_nls int; v_p text;')
    vorb = fill(VORBED, T=T, TRG=TRG_MD5, TRGTABS=', '.join("'" + t + "'" for t in TRG_TABS))
    zu = lambda v: fill(ZUSTAND, T=T, V=v)
    funk = "  if exists (select 1 from unnest(array[" + ', '.join("'" + f + "'" for f in PFLICHT_FUNKTIONEN) + f"]) f where to_regprocedure('schule.' || f) is null) then raise exception '{T} ABBRUCH – nichts geändert: Pflichtfunktion der App fehlt (antwort_bewerten, fehlbild_*, aufgabe_schwer_zaehlt, karte_*)'; end if;"
    land = f"""  v_land := array(select l.id from schule.reise_land l where l.thema_id = @TH@ and l.art = 'flug' order by l.id);
  if v_land is distinct from array[@LAND@]::bigint[] then raise exception '{T} ABBRUCH – nichts geändert: Reise-Land von Thema @TH@ nicht eindeutig (%)', v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = @LAND@ order by s.id for update;   
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = @TH@ and s.lernziel = '@LZ@');
  v_pos := (select o from jsonb_array_elements(v_row.inhalt->'etappen') with ordinality q(x, o) where x->>'lernziel' = '@ANKER@') + 1;"""
    stm = "execute v_sn into v_h using v_nst"
    stfull = "(select to_jsonb(s) - 'id' from schule.reise_stadt s where s.id = v_nst)"
    ns_ok = "(select md5(string_agg(a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids)) is not distinct from v_nsx"
    fpx = {'aufgabe': 'where x.id <> all($1)', 'etappe_text': "where (x.thema_id, x.lernziel) is distinct from (@TH@, ''@LZ@'')", 'reise_stadt': 'where x.id <> all($2)', 'aufgabe_nicht_schwer': 'where x.aufgabe_id <> all($1)'}
    fpe = FP(fpx, einheit=True, stadt=True)
    fpr = FP(dict(fpx, lernziel_stand="where not (x.einheit_id = @E@ and x.lernziel = ''@LZ@'')"), einheit=True, stadt=True)
    if mode == 'ruecknahme':
        body = f"""
{zu('v_i')}
{land}
  v_z := case when v_i = 4 then 'neu' else 'alt' end;
  if v_i = 3 and md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_alt then raise exception '{T} ABBRUCH – nichts geändert: Inhalt von Einheit @E@ weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
  if v_i = 0 and v_nst is null and not exists (select 1 from schule.etappe_text t where t.thema_id = @TH@ and t.lernziel = '@LZ@') then if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): schon zurückgenommen, nichts zu tun'; end if; raise notice '{T} Rücknahme: schon zurückgenommen, nichts zu tun'; return; end if;
  if v_i < 3 then raise exception '{T} ABBRUCH – nichts geändert: Zustand % (Aufgaben unvollständig); die Rücknahme der Aufgaben-Pakete steht an', v_i; end if;
  if v_z = 'alt' and (v_nst is not null or exists (select 1 from schule.etappe_text t where t.thema_id = @TH@ and t.lernziel = '@LZ@') or exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = any(v_ids))) then
    raise exception '{T} ABBRUCH – nichts geändert: Etappe nicht aktiv, aber Stadt, Kann-Satz oder Kennzeichnung noch da (Teilstand)'; end if;
  -- Zeilen sperren (konkurrierende App-Zugriffe, z. B. Antworten auf gesperrte Aufgaben, warten oder scheitern am Fremdschlüssel), dann Vorabprüfung der ganzen Kette
  perform 1 from schule.aufgabe a where a.id = any(v_ids) order by a.id for update;
  perform 1 from schule.lernziel_stand l where l.einheit_id = @E@ and l.lernziel = '@LZ@' order by l.lernender_id for update;
{fill(REFS, EIGENE=", 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_nicht_schwer'")}
  for r in select c.table_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name = 'lernziel' and c.table_name not in ('etappe_text', 'reise_stadt', 'lernziel_stand') loop
    if exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.table_name and c.column_name = 'einheit_id') then
      execute format('select count(*) from schule.%I where einheit_id = @E@ and lernziel = ''@LZ@''', r.table_name) into cnt;
      if cnt > 0 then v_f := v_f || format('%s: %s Zeilen zur Etappe @LZ@ (Kinderdaten) – Rücknahme gesperrt', r.table_name, cnt); end if; end if;
  end loop;
  -- lernziel_stand: beim ersten Lesen der Einheit legt lernziele_anlegen je Kind eine Zeile an. Unberührte Zeilen (offen, 0 Fehler, 0 Sicherungen, keine Sitzung) entstehen von selbst neu und werden mit entfernt; berührte sperren.
  select count(*) filter (where status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null), count(*) filter (where not (status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null))
    into v_n, cnt from schule.lernziel_stand where einheit_id = @E@ and lernziel = '@LZ@';
  if cnt > 0 then v_f := v_f || format('lernziel_stand: %s Zeilen mit Fortschritt zur Etappe @LZ@ – Rücknahme gesperrt (Kind hat schon geübt)', cnt); end if;
  if v_z = 'neu' then
{rf_pruefung(T, rows, fbz)}
    if v_nrg <> v_n_auf or v_nfb <> {len(fbz)} or v_ist_h is distinct from v_fbh then v_f := v_f || format('Regel/Fehlbilder (RF) weichen vom Sollbestand ab (%s Regeln, %s Fehlbilder)', v_nrg, v_nfb); end if;
  end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
  {stm};
  if v_z = 'neu' then
    if md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_neu then raise exception '{T} ABBRUCH – nichts geändert: Inhalt von Einheit @E@ weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
    if {stfull} is distinct from v_x->'stadt' or v_pos is distinct from (v_x#>>'{{stadt,reihenfolge}}')::int
       or (select t.kann from schule.etappe_text t where t.thema_id = @TH@ and t.lernziel = '@LZ@') is distinct from v_x->>'kann'
       or v_h is distinct from v_st_neu or not ({ns_ok}) then
      raise exception '{T} ABBRUCH – nichts geändert: Stadt (alle Felder), Kann-Satz, Städte-Reihenfolge oder Kennzeichnung nicht wie im Paket (fremd verändert?)'; end if;
  elsif v_h is distinct from v_st_alt then raise exception '{T} ABBRUCH – nichts geändert: die @NALT@ Städte des Fluges nicht wie bei der Prüfung'; end if;
{fpr}
  execute v_sql into v_fp_vor using v_ids, array[coalesce(v_nst, 0)], v_pos;
  if v_z = 'neu' then
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{{etappen}}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) where q.x->>'lernziel' <> '@LZ@'));
    v_inh := jsonb_set(v_inh, '{{abschnitte}}', (select jsonb_agg(jsonb_set(ab, '{{lernziele}}', (select coalesce(jsonb_agg(l), '[]') from jsonb_array_elements(ab->'lernziele') l where l#>>'{{}}' <> '@LZ@')) order by o) from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{{teilfaehigkeiten}}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'teilfaehigkeiten') with ordinality q(x, o) where q.x->>'k' <> '@LZ@'));
    foreach v_p in array {PFAD} loop v_inh := jsonb_set(v_inh, v_p::text[], (select coalesce(jsonb_agg(l order by o), '[]') from jsonb_array_elements(v_inh#>v_p::text[]) with ordinality q(l, o) where l#>>'{{}}' <> '@LZ@')); end loop;
    if md5(v_inh::text) is distinct from v_m_alt then raise exception '{T} ABBRUCH – nichts geändert: zurückgebauter Inhalt ergibt nicht den Vorzustand (md5 %)', md5(v_inh::text); end if;
    -- zuerst unsichtbar schalten, dann abbauen (alles in dieser einen Transaktion)
    update schule.einheit set status = 'geprueft' where id = @E@;
    update schule.aufgabe set freigegeben = false where id = any(v_ids);
    update schule.einheit set inhalt = v_inh where id = @E@;
    update schule.einheit set status = 'freigegeben' where id = @E@;
    delete from schule.aufgabe_nicht_schwer where aufgabe_id = any(v_ids);
    delete from schule.reise_stadt where id = v_nst;
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = @LAND@ and art = 'etappe' and reihenfolge > v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 1001 where land_id = @LAND@ and art = 'etappe' and reihenfolge >= 1000;
    delete from schule.etappe_text where thema_id = @TH@ and lernziel = '@LZ@';
  end if;
  delete from schule.lernziel_stand where einheit_id = @E@ and lernziel = '@LZ@' and status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null;
  get diagnostics v_nls = row_count;
  if v_nls <> v_n or exists (select 1 from schule.lernziel_stand l where l.einheit_id = @E@ and l.lernziel = '@LZ@') then v_f := v_f || format('lernziel_stand: %s Zeilen entfernt, erwartet %s, oder neue/berührte Zeilen (konkurrierende Änderung)', v_nls, v_n); end if;
{fill(ZUSTAND2, S=3)}
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = @E@;
  if v_z = 'neu' and (md5((v_nach->'inhalt')::text) is distinct from v_m_alt or (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt')) then v_f := array_append(v_f, 'Einheit @E@ nicht im Vorzustand'); end if;
  if v_z = 'alt' and v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile @E@ verändert'); end if;
  {stm};
  if v_h is distinct from v_st_alt then v_f := array_append(v_f, 'Städte 1 bis @NALT@ nicht wie vorher'); end if;
  execute v_sql into v_fp_nach using v_ids, '{{}}'::bigint[], 2147483647;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
{AUDIT}
  if not v_chain and v_audit is distinct from (case when v_z = 'neu' then jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'reise_stadt', (select count(*) from schule.reise_stadt s where s.land_id = @LAND@ and s.art = 'etappe' and s.reihenfolge >= v_pos)) else '{{}}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'lernziel_stand_entfernt', v_nls, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{T} Rücknahme fertig: %', v_bericht::text;
end $h3e$;
"""
        return KOPF.format(paket='ETAPPE', was='nimmt Etappe @LZ@ zurück: zuerst Aufgaben unsichtbar, Etappe aus Inhalt, Stadt, Kann-Satz, Kennzeichnung; Vorzustand md5-gleich') + decl + vorb + body
    body = f"""
{zu('v_i')}
{funk}
  if v_i < 3 then raise exception '{T} ABBRUCH – nichts geändert: die {len(rows)} Aufgaben (AUF_A/B/C) fehlen oder weichen ab (Zustand %)', v_i; end if;
  v_z := case when v_i = 3 then 'alt' else 'neu' end;
  if md5(coalesce(v_row.inhalt::text, '')) is distinct from (case v_z when 'alt' then v_m_alt else v_m_neu end) then
    raise exception '{T} ABBRUCH – nichts geändert: Inhalt von Einheit @E@ weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
{rf_pruefung(T, rows, fbz)}
  if v_nrg <> v_n_auf or v_nfb <> {len(fbz)} or v_ist_h is distinct from v_fbh then
    raise exception '{T} ABBRUCH – nichts geändert: Regel/Fehlbilder der Aufgaben (Paket RF) fehlen oder weichen ab (% Regeln, % Fehlbilder)', v_nrg, v_nfb; end if;
{land}
  {stm};
  if v_z = 'alt' then
    if v_nst is not null or exists (select 1 from schule.etappe_text t where t.thema_id = @TH@ and t.lernziel = '@LZ@') or exists (select 1 from schule.reise_stadt s where s.geonames_id = (v_x#>>'{{stadt,geonames_id}}')::bigint)
       or exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = any(v_ids)) or v_pos is distinct from (v_x#>>'{{stadt,reihenfolge}}')::int or v_h is distinct from v_st_alt then
      raise exception '{T} ABBRUCH – nichts geändert: Stadt, Kann-Satz, GeoNames-Nr. oder Kennzeichnung schon da, Position ungleich @POS@ oder die @NALT@ Städte nicht wie geprüft'; end if;
  elsif {stfull} is distinct from v_x->'stadt' or (select t.kann from schule.etappe_text t where t.thema_id = @TH@ and t.lernziel = '@LZ@') is distinct from v_x->>'kann' or v_h is distinct from v_st_neu or not ({ns_ok}) then
    raise exception '{T} ABBRUCH – nichts geändert: Etappe schon aktiv, aber Stadt (alle Felder), Kann-Satz, Städte oder Kennzeichnung nicht wie im Paket (Teilstand)'; end if;
{fpe}
  execute v_sql into v_fp_vor using v_ids, array[coalesce(v_nst, 0)], case when v_z = 'neu' then v_pos else 2147483647 end;
  v_nsh := (select count(*) from schule.reise_stadt s where s.land_id = @LAND@ and s.art = 'etappe' and s.reihenfolge >= v_pos);
  if v_z = 'alt' then   -- alles in einer Transaktion; Status nur kurz geprueft (einheit_schutz/aufgabe_schutz)
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{{etappen}}', (select jsonb_agg(q.x order by q.k) from (select x, o * 2 k from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) union all select v_x->'et', (v_pos - 1) * 2 + 1) q));
    v_inh := jsonb_set(v_inh, '{{abschnitte}}', (select jsonb_agg(case when ab->'lernziele' ? '@ANKER@' and not ab->'lernziele' ? '@LZ@'
        then jsonb_set(ab, '{{lernziele}}', (select jsonb_agg(l order by k) from (select l, o * 2 k from jsonb_array_elements(ab->'lernziele') with ordinality q2(l, o) union all select to_jsonb('@LZ@'::text), (select o * 2 + 1 from jsonb_array_elements_text(ab->'lernziele') with ordinality q3(l, o) where l = '@ANKER@')) z)) else ab end order by o)
        from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{{teilfaehigkeiten}}', (v_inh->'teilfaehigkeiten') || jsonb_build_array(v_x->'tf'));
    foreach v_p in array {PFAD} loop v_inh := jsonb_set(v_inh, v_p::text[], (select coalesce(jsonb_agg(x->>'lernziel' order by o), '[]') from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) where x->>'lernziel' = '@LZ@' or (v_inh#>v_p::text[]) ? (x->>'lernziel'))); end loop;
    update schule.einheit set status = 'geprueft' where id = @E@;
    update schule.aufgabe set freigegeben = true where id = any(v_ids);
    update schule.einheit set inhalt = v_inh where id = @E@;
    update schule.einheit set status = 'freigegeben' where id = @E@;
    insert into schule.etappe_text (thema_id, lernziel, kann, geaendert_am) values (@TH@, '@LZ@', v_x->>'kann', now());
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = @LAND@ and art = 'etappe' and reihenfolge >= v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 999 where land_id = @LAND@ and art = 'etappe' and reihenfolge >= 1000;
    insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag)
      select s.art, s.land_id, s.thema_id, s.einheit_id, s.lernziel, s.name, s.breite, s.laenge, s.geonames_id, s.geonames_name, s.reihenfolge, s.kuer_vorschlag from jsonb_populate_record(null::schule.reise_stadt, v_x->'stadt') s returning id into v_st_id;
    insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, grund, quelle, am)
      select a.id, x->>'k', x->>'g', v_x->>'q', now() from jsonb_array_elements(v_x->'ns') x join schule.aufgabe a on a.id = any(v_ids) and a.reihenfolge = (x->>'r')::int and a.pool = 'uebung';
  else v_st_id := v_nst; end if;
  v_nst := v_st_id;
  -- Selbstprüfung
{fill(ZUSTAND2, S=4)}
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = @E@;
  if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := array_append(v_f, 'Einheitszeile @E@ außer inhalt verändert'); end if;
  if md5((v_nach->'inhalt')::text) is distinct from v_m_neu then v_f := v_f || format('Inhalt nicht wie erwartet (md5 %s)', md5((v_nach->'inhalt')::text)); end if;
  {stm};
  if {stfull} is distinct from v_x->'stadt' or v_h is distinct from v_st_neu
     or (select array_agg(s.reihenfolge order by s.reihenfolge) from schule.reise_stadt s where s.land_id = @LAND@ and s.art = 'etappe') is distinct from (select array_agg(g) from generate_series(1, @NNEU@) g) then v_f := array_append(v_f, 'Stadt (alle Felder), Städte 1 bis @NALT@ oder Reihenfolge 1..15 nicht wie erwartet'); end if;
  if (select t.kann from schule.etappe_text t where t.thema_id = @TH@ and t.lernziel = '@LZ@') is distinct from v_x->>'kann' then v_f := array_append(v_f, 'Kann-Satz fehlt'); end if;
  if not ({ns_ok}) then v_f := array_append(v_f, 'Kennzeichnung nicht schwer nicht wie im Paket'); end if;
  -- landbar: Ziel, Typen, schwere Übung, und EXAKT die schweren Übungen (Schalter 1 und Schalter 0, Plätze siehe Plan)
  if schule.karte_ziel(@E@, '@LZ@') is distinct from @ZIEL@ or schule.karte_typen_noetig(@E@, '@LZ@') is distinct from 2 or not schule.karte_schwer_noetig(@E@, '@LZ@')
     or (select array_agg(a.reihenfolge order by a.reihenfolge) from schule.aufgabe a where a.id = any(v_ids) and a.pool = 'uebung' and a.stufe = 3 and a.freigegeben and a.typ in ({', '.join("'" + t + "'" for t in SCHWER)}) and schule.aufgabe_schwer_zaehlt(a))
        is distinct from (case when schule.wd_regel('stufe3_nicht_schwer_an', 0) = 1 then array[{SW1}] else array[{SW0}] end) then
    v_f := array_append(v_f, 'Etappe nicht landbar (Ziel/Typen/schwere Übungen)'); end if;
  execute v_sql into v_fp_nach using v_ids, array[v_st_id], v_pos;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
{AUDIT}
  if not v_chain and v_audit is distinct from (case when v_z = 'alt' then jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'etappe_text', 1, 'reise_stadt', 1 + v_nsh, 'aufgabe_nicht_schwer', jsonb_array_length(v_x->'ns')) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'stadt_platz', v_pos, 'schreibzeilen_je_tabelle', v_audit, 'pflicht', jsonb_array_length(v_nach->'inhalt'->'bewertung'->'lernziele_pflicht'),
    'flugtest_fragen', (select count(*) from schule.aufgabe a where a.einheit_id = @E@ and a.pool = 'test' and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)));
  if v_probe then raise exception 'PROBELAUF bestanden ({T}): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice '{T} eingespielt: %', v_bericht::text;
end $h3e$;
"""
    return KOPF.format(paket='ETAPPE', was='schaltet sichtbar: Aufgaben, Etappe @LZ@ (Pflicht, nach @ANKER@), Kann-Satz, Stadt, nicht-schwer-Kennzeichnung') + decl + vorb + body



def kette_text():
    pre = P['pre']; n = len(P['rows'])
    return (f"-- Ketten-Probe {P['tag']} (nur mit psql, aus diesem Ordner: psql -X -f {pre}_kette_probe.psql): die fünf EINSPIEL-Dateien nacheinander in EINER Transaktion, am Ende ROLLBACK.\n"
            "-- Nichts davon bleibt bestehen. Ein Fehler in einer Stufe beendet psql (ON_ERROR_STOP), die offene Transaktion wird beim Beenden zurückgerollt.\n"
            "-- In der Kette überspringen die Pakete die Schreibprüfung per xmin (alle Stufen teilen sich eine Transaktions-ID); Fingerabdrücke, Zustandsketten und Endkontrollen laufen weiter.\n"
            "-- Ersetzt NICHT die Einzel-Proben: Ablauf im Betrieb: Probe A, Einspielen A, Probe B, Einspielen B, Probe C, Einspielen C, Probe RF, Einspielen RF, Probe ETAPPE, Einspielen ETAPPE.\n"
            "\\set ON_ERROR_STOP on\nbegin;\n" + ''.join(f"\\ir {pre}_{pk}_einspielen.sql\n" for pk in ('auf_a', 'auf_b', 'auf_c', 'rf', 'etappe')) +
            f"do $k$ begin\n  if (select count(*) from schule.aufgabe where einheit_id = {P['eid']} and variante_gruppe = '{P['lz']}' and freigegeben) <> {n} then raise exception 'KETTEN-PROBE FEHLER: nicht alle {n} Aufgaben sichtbar'; end if;\n"
            "  raise notice 'KETTEN-PROBE: alle fünf Stufen laufen in einer Transaktion durch (Zustand 4)';\nend $k$;\nrollback;\n\\echo KETTEN-PROBE bestanden: alles zurückgerollt\n")


def bauen(key):
    use(key)
    rows, et = P['rows'], P['et']
    hz = zustaende(rows)
    out = {}
    for pk, fn in (('auf_a', lambda m: aufg(m, rows, hz, 0)), ('auf_b', lambda m: aufg(m, rows, hz, 1)), ('auf_c', lambda m: aufg(m, rows, hz, 2)), ('rf', lambda m: rf(m, rows, hz)), ('etappe', lambda m: etappe(m, rows, et, hz))):
        for mode in ('probe', 'einspielen', 'ruecknahme'):
            out[f"{P['pre']}_{pk}_{mode}.sql"] = fin(fn(mode))
    out[f"{P['pre']}_kette_probe.psql"] = fin(kette_text())
    return out


def themen(key, pruefen):
    """Themen-Datei nachziehen (nach dem Einspielen): Etappe, Abschnitt, Teilfähigkeit, Pflicht, Aufgaben nach der letzten Aufgabe der Anker-Etappe. quellen bleibt unberührt."""
    use(key); lz = P['lz']
    p = W / f"inhalte/themen/{P['schl']}.json"
    d = json.loads(p.read_text(encoding='utf-8'))
    et = P['et']
    neu_a = [a for _, a in roh()[0]]
    ink = d['inhalt']
    ink['etappen'] = [e for e in ink['etappen'] if e['lernziel'] != lz]
    d['aufgaben'] = [a for a in d['aufgaben'] if a['l'] != lz]
    for ab in ink['abschnitte']: ab['lernziele'] = [l for l in ab['lernziele'] if l != lz]
    ink['teilfaehigkeiten'] = [t for t in ink['teilfaehigkeiten'] if t['k'] != lz]
    b = ink['bewertung']
    b['lernziele_pflicht'] = [l for l in b['lernziele_pflicht'] if l != lz]
    for g in b.get('pflicht_je_schulart', {}): b['pflicht_je_schulart'][g] = [l for l in b['pflicht_je_schulart'][g] if l != lz]
    i = [e['lernziel'] for e in ink['etappen']].index(P['anker']); ink['etappen'].insert(i + 1, et)
    for ab in ink['abschnitte']:
        if P['anker'] in ab['lernziele']: ab['lernziele'].insert(ab['lernziele'].index(P['anker']) + 1, lz)
    ink['teilfaehigkeiten'].append(P['tf'])
    reihe = [e['lernziel'] for e in ink['etappen']]
    for pf in pflicht_pfade(b):
        l = liste_pfad(b, pf); l[:] = sorted(l + [lz], key=reihe.index)
    last = max(i for i, a in enumerate(d['aufgaben']) if a['l'] == P['anker'])
    d['aufgaben'][last + 1:last + 1] = neu_a
    s = json.dumps(d, ensure_ascii=False, indent=1) + '\n'
    if pruefen:
        print(p.name, 'OK' if p.read_text(encoding='utf-8') == s else 'ABWEICHUNG'); return 0
    p.write_text(s, encoding='utf-8'); print('%s: Etappe + %d Aufgaben nachgezogen' % (p.name, len(neu_a))); return 0


if __name__ == '__main__':
    teile = [a for a in sys.argv[1:] if a in CFG] or list(CFG)
    if '--themen' in sys.argv:
        sys.exit(max(themen(k, '--pruefen' in sys.argv) for k in teile))
    pr = '--pruefen' in sys.argv
    for k in teile:
        for name, s in bauen(k).items():
            p = AUS / name
            if pr:
                print(name, len(s.encode()), hashlib.md5(s.encode()).hexdigest(), 'OK' if p.exists() and p.read_text(encoding='utf-8') == s else 'ABWEICHUNG')
            else:
                p.write_text(s, encoding='utf-8'); print(name, len(s.encode()), hashlib.md5(s.encode()).hexdigest())
