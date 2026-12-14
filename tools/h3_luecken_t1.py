#!/usr/bin/env python3
"""H3-Lücken, Tranche 1: Etappe `aufteilen` (Im Verhältnis aufteilen) aus dem Entwurf groessen.verhaeltnisse in die freigegebene Einheit 9 (bruch.brueche).

Fünf Pakete (je Datei EINE do-Anweisung, unter 20 KB), ATOMARE AKTIVIERUNG (Gegenprüfung 13.12.):
  AUF_A, AUF_B, AUF_C  fügen die 34 Aufgaben UNSICHTBAR ein (freigegeben = false). Kein Weg der App liefert sie so aus (belegt an den Funktionsquellen, siehe inhalte/plan/h3-luecken-t1.md).
  RF                   Regel (aufgabe_regel, 34) und Fehlbilder (aufgabe_fehlbild, Übungen) an den unsichtbaren Aufgaben.
  ETAPPE               schaltet in EINER Transaktion alles sichtbar: Aufgaben freigegeben, Etappe im Inhalt (PFLICHT), Kann-Satz, Stadt, Kennzeichnung "nicht schwer".
Reihenfolge Einspielen: AUF_A -> AUF_B -> AUF_C -> RF -> ETAPPE (jedes Paket erzwingt sie über den Fingerabdruck der GANZEN Aufgabenmenge). Rücknahme umgekehrt (zuerst unsichtbar schalten, dann abbauen).
Erzeugt tools/tests/aus/h3_luecken_t1_{auf_a,auf_b,auf_c,rf,etappe}_{probe,einspielen,ruecknahme}.sql  (Probe/Einspielen byte-gleich bis auf v_probe).
Aufruf: python3 -I tools/h3_luecken_t1.py [--pruefen]     Themen-Dateien nachziehen: python3 -I tools/h3_luecken_t1.py --themen
"""
import copy, hashlib, json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(W / 'tools/h3_nachweis'))
from jsonb_text import jb  # noqa: E402

AUS = W / 'tools/tests/aus'
md5 = lambda s: hashlib.md5(s.encode('utf-8')).hexdigest()
E_ID, TH, LAND, ANKER, LZ = 9, 21, 6, 'gleichwertig', 'aufteilen'
M_ALT = '2a405ba7eec76c4086f27b3c3e8f5037'     # md5(inhalt::text) von Einheit 9, gelesen 12.12.2026
# Auslöser der acht Tabellen: md5 über relname.tgname.tgenabled.triggerdef.md5(prosrc) (gelesen 13.12.2026; 6 Auslöser)
TRG_TABS = ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')
TRG_MD5 = '1f900da7cccc361d207f1dce89c849a0'
QUELLEN9 = {"aufgaben": "Programmgesteuert erzeugt, Lösungen berechnet und nachgerechnet (Claude (Opus), Paket Klasse 6). Keine Schulbuchaufgaben.",
            "begriffe": "Fachbegriffe nach LehrplanPLUS Bayern (Gymnasium, Jahrgangsstufe 6).", "erklaerungen": "Eigene Fassung (Claude), alle Aufgaben programmgeneriert."}
# Platz (reihenfolge) der Entwurfs-Aufgaben: md5(jsonb-Text der ORIGINAL-Frage)[:6] -> Platz; 5 in der Datenbank gesperrte (39-42, 54) fehlen absichtlich
PLATZ = dict(t.split(':') for t in "68d8fe:37 dd278f:38 b55058:43 5da431:44 dab630:45 5f963b:46 4a6c63:47 988296:48 506d5f:49 3c3a66:50 dd671d:51 c1600a:52 66d4f8:53 9baf10:103 c73c76:207 b89d08:208 3e2aaa:209 13a9b0:313 155076:314 7ffd1a:315 94c5d8:316 32d5d1:317 d0864b:318 bff167:344 64ed9d:345 b55c76:379 489d3d:380 ac645c:381 594058:382 84864f:383 bdb16b:384 adfeb0:385 601a81:386 4a1afb:387".split())
GESPERRT = {'d6cb26', '0cbd5a', '296660', 'a01657', '724eab'}
KANN = 'eine Gesamtmenge im Verhältnis aufteilen, zum Beispiel 220 im Verhältnis 8 : 3'   # Beispiel kommt in keiner der 34 Aufgaben vor (Gegenprüfung 13.12.)
STADT = {'art': 'etappe', 'land_id': 6, 'thema_id': 21, 'einheit_id': 9, 'lernziel': 'aufteilen', 'name': 'Oldenburg', 'breite': 53.14118, 'laenge': 8.21467,
         'geonames_id': 2857458, 'geonames_name': 'Oldenburg', 'reihenfolge': 9, 'kuer_vorschlag': None}   # GeoNames 2857458 und Koordinaten von der Gegenprüfung 13.12. bestätigt
TF = {"k": LZ, "text": "Im Verhältnis aufteilen", "lernziele": [LZ]}
# Kennzeichnung "nicht schwer" (aufgabe_nicht_schwer) für drei Aufgaben der Etappe (Entscheidung Gegenprüfung 13.12.); Schlüssel mit eigenem Präfix, damit sie von den 380 Zweitdurchsicht-Zeilen unterscheidbar sind
NS_QUELLE = 'h3-luecken-t1 (Gegenprüfung 13.12.2026): nicht schwer'
NS = [{'r': 381, 'k': 'H3T1:bruch.brueche#381', 'g': 'Zwei Teilrechnungen nachrechnen genügt; keine Gedankenkette.'},
      {'r': 382, 'k': 'H3T1:bruch.brueche#382', 'g': 'Eine Aussage prüfen: Teile zählen, ein Schritt.'},
      {'r': 384, 'k': 'H3T1:bruch.brueche#384', 'g': 'Bekannter Ablauf; Einsätze nur vorher als Verhältnis aufschreiben.'}]
NS_H = md5(';'.join(f"{n['r']}|{n['k']}|{n['g']}|{NS_QUELLE}" for n in sorted(NS, key=lambda n: n['r'])))
SCHWER = ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')
PFLICHT_FUNKTIONEN = ('antwort_bewerten(schule.aufgabe, jsonb)', 'fehlbild_finden(schule.aufgabe, jsonb)', 'fehlbild_probeantwort(schule.aufgabe, text, integer, text)',
                      'aufgabe_schwer_zaehlt(schule.aufgabe)', 'aufgabe_zaehlt(schule.aufgabe)', 'wd_regel(text, integer)', 'karte_ziel(bigint, text)', 'karte_typen_noetig(bigint, text)', 'karte_schwer_noetig(bigint, text)')
TABS = ['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung',
        'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel',
        'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe']
REGEL = 'rr.verhaeltnis'   # Hauptregel der Etappe (Entscheidung des Nutzers); weitere Regel id.verhaeltnisse.wert_fuer_eins nur in der Lernkarten-Datei
# die 14 Städte des Deutschland-Flugs (Land 6) wie am 13.12.2026 gelesen: md5 über to_jsonb(Zeile)::text in Reihenfolge (aus dem Nachbau-Stand, der die echten Zeilen enthält)
ST14_ROWS = [(53, 'München', 48.13743, 11.57549, 'bruchteil_von', 2867714, 'Munich'), (54, 'Augsburg', 48.37154, 10.89851, 'anteil_bestimmen', 2954172, 'Augsburg'),
             (55, 'Stuttgart', 48.78232, 9.17702, 'ganzes_bestimmen', 2825297, 'Stuttgart'), (56, 'Heidelberg', 49.40768, 8.69079, 'erweitern', 2907911, 'Heidelberg'),
             (57, 'Frankfurt am Main', 50.11552, 8.68417, 'ggt', 2925533, 'Frankfurt am Main'), (58, 'Köln', 50.93333, 6.95, 'kuerzen', 2886242, 'Köln'),
             (59, 'Münster', 51.96236, 7.62571, 'verhaeltnis_kuerzen', 2867543, 'Münster'), (60, 'Bremen', 53.07582, 8.80717, 'gleichwertig', 2944388, 'Bremen'),
             (61, 'Hamburg', 53.55073, 9.99302, 'gemischte_zahlen', 2911298, 'Hamburg'), (62, 'Lübeck', 53.86893, 10.68729, 'kgv', 2875601, 'Lübeck'),
             (63, 'Berlin', 52.52437, 13.41053, 'vergleichen', 2950159, 'Berlin'), (64, 'Dresden', 51.05089, 13.73832, 'zahlenstrahl', 2935022, 'Dresden'),
             (65, 'Leipzig', 51.33962, 12.37129, 'zahlbereiche', 2879139, 'Leipzig'), (66, 'Nürnberg', 49.45421, 11.07752, 'verstehen', 2861650, 'Nuremberg')]


def stadt_zeile(i, n, b, l, lz, g, gn, pos):
    return {'id': i, 'art': 'etappe', 'name': n, 'breite': b, 'laenge': l, 'land_id': 6, 'lernziel': lz, 'thema_id': 21, 'einheit_id': 9, 'geonames_id': g, 'reihenfolge': pos, 'geonames_name': gn, 'kuer_vorschlag': None}


ST_ALT = md5('|'.join(jb(stadt_zeile(*z, pos=k + 1)) for k, z in enumerate(ST14_ROWS)))
ST_NEU = md5('|'.join(jb(stadt_zeile(*z, pos=k + 1 + (1 if k + 1 >= STADT['reihenfolge'] else 0))) for k, z in enumerate(ST14_ROWS)))


def fb_daten():
    """Fehlbilder (Platz, nr, art, luecke, wert, text) aus tools/h3_nachweis/fb_t1.py; geprüft mit regelbezug_sql.fehlbilder"""
    sys.path.insert(0, str(W / 'tools'))
    import fb_t1
    return sorted(fb_t1.zeilen(), key=lambda x: (x[0], x[1]))


def fb_hash(z):
    """md5 über Platz + kanonischen JSON-Text der Fehlbild-Zeile (ohne aufgabe_id, am), sortiert nach Platz, nr"""
    return md5(';'.join('%d%s' % (p, jb({'nr': n, 'art': a, 'luecke': l, 'wert': str(w), 'beschreibung': t, 'fehlbild': None, 'regel': None})) for p, n, a, l, w, t in z))


ORD_A = ' Trage die Anteile in der Reihenfolge des Verhältnisses ein.'
ORD_B = ' Trage die Beträge in der Reihenfolge des Verhältnisses ein.'


def text_neu(platz, t):
    """Textkorrekturen der Gegenprüfung 13.12. (Reihenfolge der Eingabefelder, 'größter Anteil', Alter bei Platz 386); ohne neue Ziffern (der Nachrechner liest Zahlen aus dem Text)"""
    if platz in (37, 38, 380): return t + ORD_A
    if platz in (44, 46, 53, 207, 209, 313, 316, 317): return t + ORD_B
    if platz == 382: return 'Stimmt: Teilt man einen Betrag im Verhältnis 1 : 1 : 2, ist der größte Anteil genau die Hälfte des Betrags?'
    if platz == 385: return t.replace('b) Wie viel bekommt der Größte? c) Wie viel mehr bekommt der Größte als der Kleinste?', 'b) Wie groß ist der größte Anteil? c) Um wie viel Euro ist der größte Anteil größer als der kleinste?')
    if platz == 386: return 'Drei Geschwister teilen Bonbons. Vom jüngsten zum ältesten Kind sind die Anteile 2 : 3 : 4. Das jüngste bekommt 12 Bonbons weniger als das älteste. Wie viele Bonbons sind es insgesamt?'
    return t


def karte_neu(et):
    """Erklärkarte der Gegenprüfung: Schritt 2 färbt 1 von 8 Feldern, zweiter Streifen in Schritt 4 beschriftet, die drei Fälle (Summe, Unterschied, ein Anteil) unterschieden"""
    et = copy.deepcopy(et)
    s = et['schritte']
    s[0]['text'] = 'Ist die Summe gegeben (hier 120 €): 3 + 5 = 8 Teile.'
    s[1]['bild'] = {'gefaerbt': 1, 'teil_text': '1 Teil = 15 €'}
    s[3]['bild'] = {'teil_text': '45 €', 'zeilen': [{'teile': 8, 'gefaerbt': 5, 'teil_text': '75 €'}]}
    s.append({'text': 'Unterschied gegeben (30 € mehr)? Er gehört zu 5 − 3 = 2 Teilen: 30 € : 2 = ⟦15 €⟧ ein Teil.', 'bild': {'gefaerbt': 2, 'teil_text': '30 €'}})
    s.append({'text': 'Ein Anteil gegeben (45 € für 3 Teile)? 45 € : 3 = ⟦15 €⟧ ein Teil, alle 8 Teile: 8 · 15 € = ⟦120 €⟧.', 'bild': {'gefaerbt': 3, 'teil_text': '45 €'}})
    return et


def roh():
    """[(platz, Aufgabe als Themen-Eintrag mit korrigiertem Text)] der 34 freigegebenen Entwurfs-Aufgaben"""
    d = json.loads((W / 'inhalte/themen/groessen.verhaeltnisse.json').read_text(encoding='utf-8'))
    out = []
    for a in d['aufgaben']:
        if a['l'] != LZ: continue
        k = md5(jb(a['f']))[:6]
        if k in GESPERRT: continue
        platz = int(PLATZ[k]); b = copy.deepcopy(a)
        b['f']['text'] = text_neu(platz, b['f']['text'])
        if platz == 382: b['w'] = b['w'].replace('Der Größte bekommt 2 davon', 'Der größte Anteil umfasst 2 der 4 Teile')
        assert platz != 382 or 'Der größte Anteil umfasst' in b['w']
        out.append((platz, b))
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
    et = karte_neu([e for e in roh()[1]['inhalt']['etappen'] if e['lernziel'] == LZ][0])
    return rows, et


def teil_von(r):
    """0 = Paket AUF_A (Übung Stufe 1/2), 1 = AUF_B (Übung Stufe 3), 2 = AUF_C (Bonus, Test, Korrektur, Sicherung)"""
    return 0 if r['p'] == 'uebung' and r['s'] in (1, 2) else 1 if r['p'] == 'uebung' else 2
PART_SQL = ["a.pool = 'uebung' and a.stufe in (1, 2)", "a.pool = 'uebung' and a.stufe = 3", "a.pool <> 'uebung'"]
PART_NAME = ['AUF_A', 'AUF_B', 'AUF_C']


def kanon(r, frei):
    """komplette Zeile ohne id, wie to_jsonb(aufgabe) sie liefert (alle 21 Spalten; Defaults eingesetzt)"""
    return {'einheit_id': 9, 'thema_id': 21, 'teilfaehigkeit': LZ, 'art': {'uebung': 'uebung', 'bonus': 'uebung', 'test': 'blocktest'}.get(r['p'], 'nachtest'), 'stufe': r['s'], 'variante_gruppe': LZ,
            'antworttyp': r['y'], 'frage': r['f'], 'antworten': r.get('a'), 'loesung': r['o'], 'tipp': r.get('h'), 'loesungsweg': r['w'], 'punkte_max': 1, 'reihenfolge': r['r'], 'pool': r['p'],
            'freigegeben': frei, 'typ': r.get('g'), 'expedition_id': None, 'form': None, 'teil': None, 'zaehlt': None}


def satzhash(rows, frei):
    hs = sorted(md5(jb(kanon(r, frei))) for r in rows)
    return [len(hs), md5(','.join(hs)) if hs else '']


def zustaende(rows):
    """Zustand 0 = keine Aufgaben, 1 = A unsichtbar, 2 = A+B, 3 = A+B+C (alle unsichtbar), 4 = alle sichtbar"""
    te = lambda k: [r for r in rows if teil_von(r) <= k]
    return [satzhash([], False)] + [satzhash(te(k), False) for k in range(3)] + [satzhash(rows, True)]


def inhalt_neu(alt, et):
    n = json.loads(json.dumps(alt)); ets = n['etappen']
    i = [e['lernziel'] for e in ets].index(ANKER)
    ets.insert(i + 1, et)
    for ab in n['abschnitte']:
        if ANKER in ab['lernziele']: ab['lernziele'].insert(ab['lernziele'].index(ANKER) + 1, LZ)
    n['teilfaehigkeiten'].append(TF)
    n['bewertung']['lernziele_pflicht'].append(LZ)   # Entscheidung 12.12.: Pflicht-Etappe (nicht Vertiefung)
    return n


def inhalt_alt():
    d = json.loads((W / 'inhalte/themen/bruch.brueche.json').read_text(encoding='utf-8'))['inhalt']
    d['quellen'] = QUELLEN9   # Stand der Datenbank (die Datei hat quellen.aufgaben noch nicht)
    d['etappen'] = [e for e in d['etappen'] if e['lernziel'] != LZ]
    for ab in d['abschnitte']: ab['lernziele'] = [l for l in ab['lernziele'] if l != LZ]
    d['teilfaehigkeiten'] = [t for t in d['teilfaehigkeiten'] if t['k'] != LZ]
    d['bewertung']['lernziele_pflicht'] = [l for l in d['bewertung']['lernziele_pflicht'] if l != LZ]
    return d


def fill(s, **kw):
    for k, v in kw.items(): s = s.replace('@' + k + '@', str(v))
    return s


KOPF = """-- H3-Lücken Tranche 1 ({paket}): {was}
-- Erzeugt von tools/h3_luecken_t1.py. Ein do-Block, eine Transaktion; nur auf ausdrücklichen Satz des Projektleiters. Probe und Einspielen gleich bis auf die Zeile v_probe. Reihenfolge AUF_A, AUF_B, AUF_C, RF, ETAPPE; Rücknahme umgekehrt.
"""

# Eingangsprüfung: Tabellen, Auslöser (Definition, Funktionskörper, Aktivierung), genau Einheit 9, Eingangsstatus freigegeben/Version 1
VORBED = """  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception '@T@ ABBRUCH – nichts geändert: eine der 34 geprüften Tabellen fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in (@TRGTABS@)) is distinct from '@TRG@' then
    raise exception '@T@ ABBRUCH – nichts geändert: Auslöser (Definition, Funktion, Aktivierung) nicht wie geprüft'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[9]::bigint[] then raise exception '@T@ ABBRUCH – nichts geändert: Thema 21 hat nicht nur Einheit 9 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 9 for no key update;   -- sperren; ID-Menge danach noch einmal
  if array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception '@T@ ABBRUCH – nichts geändert: Einheiten nach dem Sperren andere'; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception '@T@ ABBRUCH – nichts geändert: Einheit 9 nicht freigegeben/Version 1 (Status %, Version %)', v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);"""

# Zustand der ganzen Aufgabenmenge: Anzahl + md5 über die md5 der KOMPLETTEN Zeilen (ohne id), sortiert; Treffer in der Zustandsliste v_hz (0..4)
ZUSTAND = """  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen');
  @V@ := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if @V@ is null then raise exception '@T@ ABBRUCH – nichts geändert: Aufgaben der Etappe aufteilen (alle, auch gesperrte) in keinem erwarteten Zustand (% Zeilen, md5 %)', v_n, v_h; end if;
  if (@V@ = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'aufteilen') then
    raise exception '@T@ ABBRUCH – nichts geändert: Etappe im Inhalt und Sichtbarkeit der Aufgaben passen nicht zusammen (Zustand %)', @V@; end if;"""

ZUSTAND2 = """  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), '') into v_n, v_h from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen');
  if (v_n::text, v_h) is distinct from (v_hz->@S@->>0, v_hz->@S@->>1) then v_f := v_f || format('Aufgaben nicht im Zustand @S@ (%s Zeilen)', v_n); end if;"""

AUDIT = """  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;"""



STM_SQL = "select md5(string_agg((to_jsonb(s) || jsonb_build_object('breite', trim_scale(s.breite), 'laenge', trim_scale(s.laenge)))::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' and s.id is distinct from $1"   # die 14 alten Städte (ohne die neue); Skala der Koordinaten normalisiert (Datenbank liefert numeric(9,5): 6.95000)


def FP(excl=None, einheit=False, stadt=False):
    """Fingerabdruck aller Tabellen (je Zeile md5, sortiert nach md5; reine Löschungen fallen auf). excl: Tabelle -> where-Text mit $1 (IDs), $2 (Stadt-IDs), $3 (Schwelle)"""
    txt = "case t.n"
    if stadt: txt += """ when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'' || jsonb_build_object(''rf'', x.reihenfolge - (case when x.land_id = 6 and x.art = ''etappe'' and x.reihenfolge > $3 then 1 else 0 end)))::text'"""
    if einheit: txt += """ when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text'"""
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
    probe = mode == 'probe'; T = 'H3-T1-' + PART_NAME[k]; P = k + 1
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
  v_pre := array(select a.id from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen') and {part} order by a.id);   -- die ganze Kette: IDs aller vorhandenen Aufgaben
{fill(REFS, EIGENE='')}
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
{FPA}
  execute v_sql into v_fp_vor using v_pre;
  if v_i = {P} then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 9; end if;   -- aufgabe_schutz: freigegebene Einheit nur kurz (Vorbild: ee1-29, bestand_berichtigung)
    delete from schule.aufgabe where id = any(v_pre) and einheit_id = 9;
    get diagnostics v_nrg = row_count;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 9; end if;
    if v_nrg <> jsonb_array_length(v_d) then v_f := v_f || format('%s statt {len(mine)} Aufgaben gelöscht', v_nrg); end if;
  end if;
{zu('v_j')}
  if v_j is distinct from least(v_i, {k}) then v_f := v_f || format('Zustand nach der Rücknahme %s statt %s', v_j, least(v_i, {k})); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 9 verändert'); end if;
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
  v_pre := case when v_i >= {P} then array(select a.id from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen') and {part} order by a.id) else '{{}}' end;
{FPA}
  execute v_sql into v_fp_vor using v_pre;
  if v_i = {k} then   -- Einspielen: UNSICHTBAR (freigegeben = false), nichts davon liefert eine Funktion der App aus
    insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, punkte_max, reihenfolge, pool, freigegeben, typ, form, zaehlt)
      select 9, 21, 'aufteilen', case x->>'p' when 'uebung' then 'uebung' when 'bonus' then 'uebung' when 'test' then 'blocktest' else 'nachtest' end, (x->>'s')::smallint, 'aufteilen', x->>'y', x->'f', x->'a', x->'o',
             x->>'h', x->>'w', 1, (x->>'r')::int, x->>'p', false, x->>'g', null, null from jsonb_array_elements(v_d) x order by (x->>'r')::int;
  end if;
{zu('v_j')}
  if v_j is distinct from greatest(v_i, {P}) then v_f := v_f || format('Zustand nach dem Einspielen %s statt %s', v_j, greatest(v_i, {P})); end if;
  if exists (select 1 from schule.aufgabe a where a.id = any(v_ids) and a.freigegeben) and v_j < 4 then v_f := array_append(v_f, 'sichtbare Aufgabe vor der Etappe'); end if;
  v_new := array(select a.id from schule.aufgabe a where a.id = any(v_ids) and {part} order by a.id);
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 9 verändert'); end if;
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
    return KOPF.format(paket=PART_NAME[k], was=f'{len(mine)} Aufgaben der Entwurfs-Etappe aufteilen UNSICHTBAR in Einheit 9 (bruch.brueche); Plätze wie im Entwurf') + decl + vorb + body


def rf_pruefung(T, rows, fbz, ids='v_ids'):
    return f"""  select count(*) into v_nrg from schule.aufgabe_regel q0 where q0.aufgabe_id = any({ids}) and q0.regel = '{REGEL}';
  select count(*), md5(string_agg(a.reihenfolge || (to_jsonb(f) - 'am' - 'aufgabe_id')::text, ';' order by a.reihenfolge, f.nr)) into v_nfb, v_ist_h from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any({ids});"""


def rf(mode, rows, hz):
    """Paket RF: Regel (aufgabe_regel) für alle Aufgaben der Etappe und Fehlbilder (aufgabe_fehlbild) der Übungen, an den unsichtbaren Aufgaben. Einspielen = reine Einfügungen / Rücknahme = reine Löschungen."""
    probe = mode == 'probe'; T = 'H3-T1-RF'
    fbz = fb_daten()
    dj = json.dumps([[p_, n, art, l, w, t] for p_, n, art, l, w, t in fbz], ensure_ascii=False, separators=(',', ':')); assert '$h3j$' not in dj
    decl = kopf_decl('h3r', probe, "  v_d constant jsonb := $h3j$" + dj + "$h3j$::jsonb;\n  v_n_fb constant int := " + str(len(fbz)) + "; v_fbh constant text := '" + fb_hash(fbz) + "'; v_regel constant text := '" + REGEL + "';\n", hz)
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
""" + grund.split("(Zustand %)', v_i; end if;\n",1)[1] + f"""  if v_i = 4 then raise exception '{T} ABBRUCH – nichts geändert: Etappe aufteilen ist sichtbar (erst Rücknahme H3-T1-ETAPPE)'; end if;
  if exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = any(v_ids) and f.regel is not null) then v_f := array_append(v_f, 'Fehlbild mit eigener Regel'); end if;
{fill(REFS, EIGENE=", 'aufgabe_regel', 'aufgabe_fehlbild'")}
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
  if v_z = 'neu' then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 9; end if;   -- regelbezug_schutz: freigegebene Einheit nur kurz
    delete from schule.aufgabe_fehlbild where aufgabe_id = any(v_ids);
    delete from schule.aufgabe_regel where aufgabe_id = any(v_ids);
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 9; end if;
  end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 9 verändert'); end if;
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
        return KOPF.format(paket='RF', was=f'entfernt Regel ({len(rows)}) und Fehlbilder ({len(fbz)}) der Aufgaben der Etappe aufteilen (nur im Zustand "unsichtbar", ohne Etappe im Inhalt)') + decl + vorb + body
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
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 9 verändert'); end if;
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
    return KOPF.format(paket='RF', was=f'Regel ({REGEL}) für alle {len(rows)} Aufgaben und {len(fbz)} Fehlbilder der Übungen der Etappe aufteilen in Einheit 9 (unsichtbare Aufgaben)') + decl + vorb + body


def etappe(mode, rows, et, hz):
    """Paket ETAPPE: schaltet in EINER Transaktion alles sichtbar (Aufgaben, Etappe im Inhalt als PFLICHT, Kann-Satz, Stadt, Kennzeichnung nicht schwer)"""
    probe = mode == 'probe'; T = 'H3-T1-ETAPPE'
    alt = inhalt_alt(); neu = inhalt_neu(alt, et)
    assert md5(jb(alt)) == M_ALT
    assert neu['bewertung']['lernziele_pflicht'].count(LZ) == 1 and LZ not in neu['bewertung']['lernziele_vertiefung']
    X = {'et': et, 'tf': TF, 'kann': KANN, 'stadt': STADT, 'ns': NS, 'q': NS_QUELLE}
    if mode == 'ruecknahme': X = {'kann': KANN, 'stadt': STADT}   # die Rücknahme braucht Karte, Teilfähigkeit und Kennzeichnung nicht (Inhalt per md5 gebunden)
    xj = json.dumps(X, ensure_ascii=False, separators=(',', ':')); assert '$h3j$' not in xj
    fbz = fb_daten()
    decl = kopf_decl('h3e', probe, "  v_x constant jsonb := $h3j$" + xj + "$h3j$::jsonb;\n  v_m_alt constant text := '" + M_ALT + "'; v_m_neu constant text := '" + md5(jb(neu)) + "'; v_sn constant text := $s$" + STM_SQL + "$s$; v_n_auf constant int := " + str(len(rows)) + "; v_fbh constant text := '" + fb_hash(fbz) + "';\n"
                     "  v_st_alt constant text := '" + ST_ALT + "'; v_st_neu constant text := '" + ST_NEU + "'; v_nsx constant text := '" + NS_H + "';\n", hz, ' v_nls int;')
    vorb = fill(VORBED, T=T, TRG=TRG_MD5, TRGTABS=', '.join("'" + t + "'" for t in TRG_TABS))
    zu = lambda v: fill(ZUSTAND, T=T, V=v)
    funk = "  if exists (select 1 from unnest(array[" + ', '.join("'" + f + "'" for f in PFLICHT_FUNKTIONEN) + f"]) f where to_regprocedure('schule.' || f) is null) then raise exception '{T} ABBRUCH – nichts geändert: Pflichtfunktion der App fehlt (antwort_bewerten, fehlbild_*, aufgabe_schwer_zaehlt, karte_*)'; end if;"
    land = f"""  v_land := array(select l.id from schule.reise_land l where l.thema_id = 21 and l.art = 'flug' order by l.id);
  if v_land is distinct from array[6]::bigint[] then raise exception '{T} ABBRUCH – nichts geändert: Reise-Land von Thema 21 nicht eindeutig (%)', v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = 6 order by s.id for update;   
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen');
  v_pos := (select o from jsonb_array_elements(v_row.inhalt->'etappen') with ordinality q(x, o) where x->>'lernziel' = 'gleichwertig') + 1;"""
    stm = "execute v_sn into v_h using v_nst"
    stfull = "(select to_jsonb(s) - 'id' from schule.reise_stadt s where s.id = v_nst)"
    ns_ok = "(select md5(string_agg(a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids)) is not distinct from v_nsx"
    fpx = {'aufgabe': 'where x.id <> all($1)', 'etappe_text': "where (x.thema_id, x.lernziel) is distinct from (21, ''aufteilen'')", 'reise_stadt': 'where x.id <> all($2)', 'aufgabe_nicht_schwer': 'where x.aufgabe_id <> all($1)'}
    fpe = FP(fpx, einheit=True, stadt=True)
    fpr = FP(dict(fpx, lernziel_stand="where not (x.einheit_id = 9 and x.lernziel = ''aufteilen'')"), einheit=True, stadt=True)
    if mode == 'ruecknahme':
        body = f"""
{zu('v_i')}
{land}
  v_z := case when v_i = 4 then 'neu' else 'alt' end;
  if v_i = 3 and md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_alt then raise exception '{T} ABBRUCH – nichts geändert: Inhalt von Einheit 9 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
  if v_i = 0 and v_nst is null and not exists (select 1 from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') then if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): schon zurückgenommen, nichts zu tun'; end if; raise notice '{T} Rücknahme: schon zurückgenommen, nichts zu tun'; return; end if;
  if v_i < 3 then raise exception '{T} ABBRUCH – nichts geändert: Zustand % (Aufgaben unvollständig); die Rücknahme der Aufgaben-Pakete steht an', v_i; end if;
  if v_z = 'alt' and (v_nst is not null or exists (select 1 from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') or exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = any(v_ids))) then
    raise exception '{T} ABBRUCH – nichts geändert: Etappe nicht aktiv, aber Stadt, Kann-Satz oder Kennzeichnung noch da (Teilstand)'; end if;
  -- Zeilen sperren (konkurrierende App-Zugriffe, z. B. Antworten auf gesperrte Aufgaben, warten oder scheitern am Fremdschlüssel), dann Vorabprüfung der ganzen Kette
  perform 1 from schule.aufgabe a where a.id = any(v_ids) order by a.id for update;
  perform 1 from schule.lernziel_stand l where l.einheit_id = 9 and l.lernziel = 'aufteilen' order by l.lernender_id for update;
{fill(REFS, EIGENE=", 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_nicht_schwer'")}
  for r in select c.table_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name = 'lernziel' and c.table_name not in ('etappe_text', 'reise_stadt', 'lernziel_stand') loop
    if exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.table_name and c.column_name = 'einheit_id') then
      execute format('select count(*) from schule.%I where einheit_id = 9 and lernziel = ''aufteilen''', r.table_name) into cnt;
      if cnt > 0 then v_f := v_f || format('%s: %s Zeilen zur Etappe aufteilen (Kinderdaten) – Rücknahme gesperrt', r.table_name, cnt); end if; end if;
  end loop;
  -- lernziel_stand: beim ersten Lesen der Einheit legt lernziele_anlegen je Kind eine Zeile an. Unberührte Zeilen (offen, 0 Fehler, 0 Sicherungen, keine Sitzung) entstehen von selbst neu und werden mit entfernt; berührte sperren.
  select count(*) filter (where status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null), count(*) filter (where not (status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null))
    into v_n, cnt from schule.lernziel_stand where einheit_id = 9 and lernziel = 'aufteilen';
  if cnt > 0 then v_f := v_f || format('lernziel_stand: %s Zeilen mit Fortschritt zur Etappe aufteilen – Rücknahme gesperrt (Kind hat schon geübt)', cnt); end if;
  if v_z = 'neu' then
{rf_pruefung(T, rows, fbz)}
    if v_nrg <> v_n_auf or v_nfb <> {len(fbz)} or v_ist_h is distinct from v_fbh then v_f := v_f || format('Regel/Fehlbilder (RF) weichen vom Sollbestand ab (%s Regeln, %s Fehlbilder)', v_nrg, v_nfb); end if;
  end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
  {stm};
  if v_z = 'neu' then
    if md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_neu then raise exception '{T} ABBRUCH – nichts geändert: Inhalt von Einheit 9 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
    if {stfull} is distinct from v_x->'stadt' or v_pos is distinct from (v_x#>>'{{stadt,reihenfolge}}')::int
       or (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann'
       or v_h is distinct from v_st_neu or not ({ns_ok}) then
      raise exception '{T} ABBRUCH – nichts geändert: Stadt (alle Felder), Kann-Satz, Städte-Reihenfolge oder Kennzeichnung nicht wie im Paket (fremd verändert?)'; end if;
  elsif v_h is distinct from v_st_alt then raise exception '{T} ABBRUCH – nichts geändert: die 14 Städte des Deutschland-Flugs nicht wie bei der Prüfung'; end if;
{fpr}
  execute v_sql into v_fp_vor using v_ids, array[coalesce(v_nst, 0)], v_pos;
  if v_z = 'neu' then
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{{etappen}}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) where q.x->>'lernziel' <> 'aufteilen'));
    v_inh := jsonb_set(v_inh, '{{abschnitte}}', (select jsonb_agg(jsonb_set(ab, '{{lernziele}}', (select coalesce(jsonb_agg(l), '[]') from jsonb_array_elements(ab->'lernziele') l where l#>>'{{}}' <> 'aufteilen')) order by o) from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{{teilfaehigkeiten}}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'teilfaehigkeiten') with ordinality q(x, o) where q.x->>'k' <> 'aufteilen'));
    v_inh := jsonb_set(v_inh, '{{bewertung,lernziele_pflicht}}', (select coalesce(jsonb_agg(l order by o), '[]') from jsonb_array_elements(v_inh#>'{{bewertung,lernziele_pflicht}}') with ordinality q(l, o) where l#>>'{{}}' <> 'aufteilen'));
    if md5(v_inh::text) is distinct from v_m_alt then raise exception '{T} ABBRUCH – nichts geändert: zurückgebauter Inhalt ergibt nicht den Vorzustand (md5 %)', md5(v_inh::text); end if;
    -- zuerst unsichtbar schalten, dann abbauen (alles in dieser einen Transaktion)
    update schule.einheit set status = 'geprueft' where id = 9;
    update schule.aufgabe set freigegeben = false where id = any(v_ids);
    update schule.einheit set inhalt = v_inh where id = 9;
    update schule.einheit set status = 'freigegeben' where id = 9;
    delete from schule.aufgabe_nicht_schwer where aufgabe_id = any(v_ids);
    delete from schule.reise_stadt where id = v_nst;
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 6 and art = 'etappe' and reihenfolge > v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 1001 where land_id = 6 and art = 'etappe' and reihenfolge >= 1000;
    delete from schule.etappe_text where thema_id = 21 and lernziel = 'aufteilen';
  end if;
  delete from schule.lernziel_stand where einheit_id = 9 and lernziel = 'aufteilen' and status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null;
  get diagnostics v_nls = row_count;
  if v_nls <> v_n or exists (select 1 from schule.lernziel_stand l where l.einheit_id = 9 and l.lernziel = 'aufteilen') then v_f := v_f || format('lernziel_stand: %s Zeilen entfernt, erwartet %s, oder neue/berührte Zeilen (konkurrierende Änderung)', v_nls, v_n); end if;
{fill(ZUSTAND2, S=3)}
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_z = 'neu' and (md5((v_nach->'inhalt')::text) is distinct from v_m_alt or (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt')) then v_f := array_append(v_f, 'Einheit 9 nicht im Vorzustand'); end if;
  if v_z = 'alt' and v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 9 verändert'); end if;
  {stm};
  if v_h is distinct from v_st_alt then v_f := array_append(v_f, 'Städte 1 bis 14 nicht wie vorher'); end if;
  execute v_sql into v_fp_nach using v_ids, '{{}}'::bigint[], 2147483647;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
{AUDIT}
  if not v_chain and v_audit is distinct from (case when v_z = 'neu' then jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'reise_stadt', (select count(*) from schule.reise_stadt s where s.land_id = 6 and s.reihenfolge >= v_pos)) else '{{}}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'lernziel_stand_entfernt', v_nls, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{T} Rücknahme fertig: %', v_bericht::text;
end $h3e$;
"""
        return KOPF.format(paket='ETAPPE', was='nimmt Etappe aufteilen zurück: zuerst Aufgaben unsichtbar, Etappe aus Inhalt, Stadt, Kann-Satz, Kennzeichnung; Vorzustand md5-gleich') + decl + vorb + body
    body = f"""
{zu('v_i')}
{funk}
  if v_i < 3 then raise exception '{T} ABBRUCH – nichts geändert: die {len(rows)} Aufgaben (AUF_A/B/C) fehlen oder weichen ab (Zustand %)', v_i; end if;
  v_z := case when v_i = 3 then 'alt' else 'neu' end;
  if md5(coalesce(v_row.inhalt::text, '')) is distinct from (case v_z when 'alt' then v_m_alt else v_m_neu end) then
    raise exception '{T} ABBRUCH – nichts geändert: Inhalt von Einheit 9 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
{rf_pruefung(T, rows, fbz)}
  if v_nrg <> v_n_auf or v_nfb <> {len(fbz)} or v_ist_h is distinct from v_fbh then
    raise exception '{T} ABBRUCH – nichts geändert: Regel/Fehlbilder der Aufgaben (Paket RF) fehlen oder weichen ab (% Regeln, % Fehlbilder)', v_nrg, v_nfb; end if;
{land}
  {stm};
  if v_z = 'alt' then
    if v_nst is not null or exists (select 1 from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') or exists (select 1 from schule.reise_stadt s where s.geonames_id = (v_x#>>'{{stadt,geonames_id}}')::bigint)
       or exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = any(v_ids)) or v_pos is distinct from (v_x#>>'{{stadt,reihenfolge}}')::int or v_h is distinct from v_st_alt then
      raise exception '{T} ABBRUCH – nichts geändert: Stadt, Kann-Satz, GeoNames-Nr. oder Kennzeichnung schon da, Position ungleich 9 oder die 14 Städte nicht wie geprüft'; end if;
  elsif {stfull} is distinct from v_x->'stadt' or (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann' or v_h is distinct from v_st_neu or not ({ns_ok}) then
    raise exception '{T} ABBRUCH – nichts geändert: Etappe schon aktiv, aber Stadt (alle Felder), Kann-Satz, Städte oder Kennzeichnung nicht wie im Paket (Teilstand)'; end if;
{fpe}
  execute v_sql into v_fp_vor using v_ids, array[coalesce(v_nst, 0)], case when v_z = 'neu' then v_pos else 2147483647 end;
  v_nsh := (select count(*) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' and s.reihenfolge >= v_pos);
  if v_z = 'alt' then   -- alles in einer Transaktion; Status nur kurz geprueft (einheit_schutz/aufgabe_schutz)
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{{etappen}}', (select jsonb_agg(q.x order by q.k) from (select x, o * 2 k from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) union all select v_x->'et', (v_pos - 1) * 2 + 1) q));
    v_inh := jsonb_set(v_inh, '{{abschnitte}}', (select jsonb_agg(case when ab->'lernziele' ? 'gleichwertig' and not ab->'lernziele' ? 'aufteilen'
        then jsonb_set(ab, '{{lernziele}}', (select jsonb_agg(l order by k) from (select l, o * 2 k from jsonb_array_elements(ab->'lernziele') with ordinality q2(l, o) union all select to_jsonb('aufteilen'::text), (select o * 2 + 1 from jsonb_array_elements_text(ab->'lernziele') with ordinality q3(l, o) where l = 'gleichwertig')) z)) else ab end order by o)
        from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{{teilfaehigkeiten}}', (v_inh->'teilfaehigkeiten') || jsonb_build_array(v_x->'tf'));
    v_inh := jsonb_set(v_inh, '{{bewertung,lernziele_pflicht}}', (v_inh#>'{{bewertung,lernziele_pflicht}}') || to_jsonb('aufteilen'::text));
    update schule.einheit set status = 'geprueft' where id = 9;
    update schule.aufgabe set freigegeben = true where id = any(v_ids);
    update schule.einheit set inhalt = v_inh where id = 9;
    update schule.einheit set status = 'freigegeben' where id = 9;
    insert into schule.etappe_text (thema_id, lernziel, kann, geaendert_am) values (21, 'aufteilen', v_x->>'kann', now());
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 6 and art = 'etappe' and reihenfolge >= v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 999 where land_id = 6 and art = 'etappe' and reihenfolge >= 1000;
    insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag)
      select s.art, s.land_id, s.thema_id, s.einheit_id, s.lernziel, s.name, s.breite, s.laenge, s.geonames_id, s.geonames_name, s.reihenfolge, s.kuer_vorschlag from jsonb_populate_record(null::schule.reise_stadt, v_x->'stadt') s returning id into v_st_id;
    insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, grund, quelle, am)
      select a.id, x->>'k', x->>'g', v_x->>'q', now() from jsonb_array_elements(v_x->'ns') x join schule.aufgabe a on a.id = any(v_ids) and a.reihenfolge = (x->>'r')::int and a.pool = 'uebung';
  else v_st_id := v_nst; end if;
  v_nst := v_st_id;
  -- Selbstprüfung
{fill(ZUSTAND2, S=4)}
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := array_append(v_f, 'Einheitszeile 9 außer inhalt verändert'); end if;
  if md5((v_nach->'inhalt')::text) is distinct from v_m_neu then v_f := v_f || format('Inhalt nicht wie erwartet (md5 %s)', md5((v_nach->'inhalt')::text)); end if;
  {stm};
  if {stfull} is distinct from v_x->'stadt' or v_h is distinct from v_st_neu
     or (select array_agg(s.reihenfolge order by s.reihenfolge) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe') is distinct from (select array_agg(g) from generate_series(1, 15) g) then v_f := array_append(v_f, 'Stadt (alle Felder), Städte 1 bis 14 oder Reihenfolge 1..15 nicht wie erwartet'); end if;
  if (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann' then v_f := array_append(v_f, 'Kann-Satz fehlt'); end if;
  if not ({ns_ok}) then v_f := array_append(v_f, 'Kennzeichnung nicht schwer nicht wie im Paket'); end if;
  -- landbar: Ziel, Typen, schwere Übung, und EXAKT die schweren Übungen: Schalter 1 = 49, 52, 344, 345, 383, 385; Schalter 0 = alle neun
  if schule.karte_ziel(9, 'aufteilen') is distinct from 6 or schule.karte_typen_noetig(9, 'aufteilen') is distinct from 2 or not schule.karte_schwer_noetig(9, 'aufteilen')
     or (select array_agg(a.reihenfolge order by a.reihenfolge) from schule.aufgabe a where a.id = any(v_ids) and a.pool = 'uebung' and a.stufe = 3 and a.freigegeben and a.typ in ({', '.join("'" + t + "'" for t in SCHWER)}) and schule.aufgabe_schwer_zaehlt(a))
        is distinct from (case when schule.wd_regel('stufe3_nicht_schwer_an', 0) = 1 then array[49, 52, 344, 345, 383, 385] else array[49, 52, 344, 345, 381, 382, 383, 384, 385] end) then
    v_f := array_append(v_f, 'Etappe nicht landbar (Ziel/Typen/schwere Übungen)'); end if;
  execute v_sql into v_fp_nach using v_ids, array[v_st_id], v_pos;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
{AUDIT}
  if not v_chain and v_audit is distinct from (case when v_z = 'alt' then jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'etappe_text', 1, 'reise_stadt', 1 + v_nsh, 'aufgabe_nicht_schwer', jsonb_array_length(v_x->'ns')) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'stadt_platz', v_pos, 'schreibzeilen_je_tabelle', v_audit, 'pflicht', jsonb_array_length(v_nach->'inhalt'->'bewertung'->'lernziele_pflicht'),
    'flugtest_fragen', (select count(*) from schule.aufgabe a where a.einheit_id = 9 and a.pool = 'test' and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)));
  if v_probe then raise exception 'PROBELAUF bestanden ({T}): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice '{T} eingespielt: %', v_bericht::text;
end $h3e$;
"""
    return KOPF.format(paket='ETAPPE', was='schaltet alles in einer Transaktion sichtbar: Aufgaben, Etappe aufteilen (PFLICHT, nach gleichwertig), Kann-Satz, Stadt, Kennzeichnung nicht schwer') + decl + vorb + body


KETTE = """-- Ketten-Probe H3-T1 (nur mit psql, aus diesem Ordner: psql -X -f h3_luecken_t1_kette_probe.psql): die fünf EINSPIEL-Dateien nacheinander in EINER Transaktion, am Ende ROLLBACK.
-- Nichts davon bleibt bestehen. Ein Fehler in einer Stufe beendet psql (ON_ERROR_STOP), die offene Transaktion wird beim Beenden zurückgerollt.
-- In der Kette überspringen die Pakete die Schreibprüfung per xmin (alle Stufen teilen sich eine Transaktions-ID); Fingerabdrücke, Zustandsketten und Endkontrollen laufen weiter.
-- Ersetzt NICHT die Einzel-Proben: Ablauf im Betrieb: Probe A, Einspielen A, Probe B, Einspielen B, Probe C, Einspielen C, Probe RF, Einspielen RF, Probe ETAPPE, Einspielen ETAPPE.
\\set ON_ERROR_STOP on
begin;
\\ir h3_luecken_t1_auf_a_einspielen.sql
\\ir h3_luecken_t1_auf_b_einspielen.sql
\\ir h3_luecken_t1_auf_c_einspielen.sql
\\ir h3_luecken_t1_rf_einspielen.sql
\\ir h3_luecken_t1_etappe_einspielen.sql
do $k$ begin
  if (select count(*) from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and freigegeben) <> 34 then raise exception 'KETTEN-PROBE FEHLER: nicht alle 34 Aufgaben sichtbar'; end if;
  raise notice 'KETTEN-PROBE: alle fünf Stufen laufen in einer Transaktion durch (Zustand 4)';
end $k$;
rollback;
\\echo KETTEN-PROBE bestanden: alles zurückgerollt
"""


def bauen():
    rows, et = daten()
    hz = zustaende(rows)
    out = {}
    for pk, fn in (('auf_a', lambda m: aufg(m, rows, hz, 0)), ('auf_b', lambda m: aufg(m, rows, hz, 1)), ('auf_c', lambda m: aufg(m, rows, hz, 2)), ('rf', lambda m: rf(m, rows, hz)), ('etappe', lambda m: etappe(m, rows, et, hz))):
        for mode in ('probe', 'einspielen', 'ruecknahme'):
            out[f'h3_luecken_t1_{pk}_{mode}.sql'] = fn(mode)
    out['h3_luecken_t1_kette_probe.psql'] = KETTE
    return out


def themen(pruefen):
    """Themen-Datei bruch.brueche.json nachziehen (nach dem Einspielen): Etappe, Abschnitt, Teilfähigkeit, Pflicht, 34 Aufgaben nach der letzten Aufgabe von gleichwertig.
    quellen bleibt unberührt (die Datei hat quellen.aufgaben noch nicht – eigene, bekannte Abweichung zur Datenbank; kein blinder Vollabgleich mit einheit_abgleichen)."""
    p = W / 'inhalte/themen/bruch.brueche.json'
    d = json.loads(p.read_text(encoding='utf-8'))
    rows, et = daten()
    neu_a = [a for _, a in roh()[0]]
    assert len(neu_a) == len(rows)
    if any(a['l'] == LZ for a in d['aufgaben']):
        # schon nachgezogen: Etappe und Aufgaben auf den jetzigen Stand bringen (Textkorrekturen)
        d['aufgaben'] = [a for a in d['aufgaben'] if a['l'] != LZ]
        d['inhalt']['etappen'] = [e for e in d['inhalt']['etappen'] if e['lernziel'] != LZ]
        for ab in d['inhalt']['abschnitte']: ab['lernziele'] = [l for l in ab['lernziele'] if l != LZ]
        d['inhalt']['teilfaehigkeiten'] = [t for t in d['inhalt']['teilfaehigkeiten'] if t['k'] != LZ]
        d['inhalt']['bewertung']['lernziele_pflicht'] = [l for l in d['inhalt']['bewertung']['lernziele_pflicht'] if l != LZ]
    ink = d['inhalt']
    quellen = ink.pop('quellen', None)
    n = inhalt_neu(dict(ink, quellen={}), et)
    n.pop('quellen', None)
    if quellen is not None: n['quellen'] = quellen
    d['inhalt'] = {k: n[k] for k in d['inhalt']} | {k: n[k] for k in n if k not in d['inhalt']}
    last = max(i for i, a in enumerate(d['aufgaben']) if a['l'] == ANKER)
    d['aufgaben'][last + 1:last + 1] = neu_a
    s = json.dumps(d, ensure_ascii=False, indent=1) + '\n'
    if pruefen:
        print('bruch.brueche.json', 'OK' if p.read_text(encoding='utf-8') == s else 'ABWEICHUNG'); return 0
    p.write_text(s, encoding='utf-8'); print('bruch.brueche.json: Etappe + %d Aufgaben nachgezogen' % len(neu_a)); return 0


if __name__ == '__main__':
    if '--themen' in sys.argv: sys.exit(themen('--pruefen' in sys.argv))
    pr = '--pruefen' in sys.argv
    for name, s in bauen().items():
        p = AUS / name
        if pr:
            print(name, len(s.encode()), hashlib.md5(s.encode()).hexdigest(), 'OK' if p.exists() and p.read_text(encoding='utf-8') == s else 'ABWEICHUNG')
        else:
            p.write_text(s, encoding='utf-8'); print(name, len(s.encode()), hashlib.md5(s.encode()).hexdigest())
