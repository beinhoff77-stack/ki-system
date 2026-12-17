#!/usr/bin/env python3
"""H3-Lücken, Tranche 3 und 4: Etappen aus den Entwurfs-Einheiten in freigegebene Einheiten (Entscheidung „Nur Lücken nachholen“), GEBÜNDELT:
je Ziel-Einheit genau ZWEI Pakete (je Probe / Einspielen / Rücknahme), jede Datei EINE do-Anweisung:
  Paket U  fügt ALLES UNSICHTBAR ein: Aufgaben aller neuen Etappen der Einheit (freigegeben = false), Regel-Zuordnung (aufgabe_regel), Fehlbilder (aufgabe_fehlbild).
  Paket S  schaltet in EINER Transaktion sichtbar: Aufgaben freigeben, Etappen-Karten im Inhalt, Pflicht/Kür, Kann-Sätze, neue Städte samt Verschieben, Nicht-schwer-Kennzeichnung.
Reihenfolge je Einheit: U, dann S; Rücknahme S, dann U. Die Einheiten sind voneinander unabhängig (andere Einheit, anderes Thema, anderes Reise-Land).
Verallgemeinert aus tools/h3_luecken_t2.py: Quell- und Zielschlüssel getrennt, Position „Platz 1“, mehrere Etappen je Einheit, Kür (lernziele_vertiefung) statt Pflicht.
Härtung wie Tranche 2: v_probe-Schalter (Probe = Einspielen bis auf diese Zeile), Wächter Transaktions-ID, Auslöser-md5, Eingangszustand md5-gebunden (NULL-sicher),
Fingerabdrücke von 34 Tabellen vorher/nachher, Schreibprüfung per xmin, kein begin/exception-Block, lauffähig ohne Superuser-Rechte.
NEU: Paket S bricht ab, wenn es auf den neuen Aufgaben schon einen Versuch, eine Sitzung oder einen Stand gibt; jede Rücknahme bricht bei Versuchen/Ständen ab.
Erzeugt tools/tests/aus/h3_luecken_t3_e<Einheit>_{u,s}_{probe,einspielen,ruecknahme}.sql.
Aufruf: python3 -I tools/h3_luecken_t3.py [--pruefen] [Einheit ...]     Themen-Dateien nachziehen: python3 -I tools/h3_luecken_t3.py --themen [--pruefen] [Einheit ...]     Sicherungs-Abfragen: … --sicherung [--pruefen]
"""
import copy, hashlib, json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(W / 'tools/h3_nachweis'))
from jsonb_text import jb  # noqa: E402

AUS = W / 'tools/tests/aus'
md5 = lambda s: hashlib.md5(s.encode('utf-8')).hexdigest()
DB = json.loads((W / 'tools/h3_nachweis/t3_stand.json').read_text(encoding='utf-8'))   # per SELECT gelesen am 17.12.2026
TRG_TABS = ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')
TRG_MD5 = DB['gemeinsam']['trg_md5']
SCHWER = ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')
PFLICHT_FUNKTIONEN = ('antwort_bewerten(schule.aufgabe, jsonb)', 'fehlbild_finden(schule.aufgabe, jsonb)', 'fehlbild_probeantwort(schule.aufgabe, text, integer, text)',
                      'aufgabe_schwer_zaehlt(schule.aufgabe)', 'aufgabe_zaehlt(schule.aufgabe)', 'wd_regel(text, integer)', 'karte_ziel(bigint, text)', 'karte_typen_noetig(bigint, text)', 'karte_schwer_noetig(bigint, text)')
TABS = ['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung',
        'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel',
        'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe']
NS_QUELLE = 'h3-luecken-t3: nicht schwer'
ART = {'uebung': 'uebung', 'bonus': 'uebung', 'test': 'blocktest'}
STADT_HASH = {34: 'c77b09c8c0b7ab3c4f25297c5880f434', 42: '180d7f8830afb0c390a8980e82589711', 46: 'ec9ea7b5f7f4452a394f22dc4ffece60', 49: '4fcd2a4c7816f737ea44fdc5244bfc81',
              55: '69e4ff2ee8b6e7e6f9d45866b2a11bff', 85: 'bbb01c5c46a0409e337338e8de1bff74'}   # md5 der Etappen-Städte je Land, am 17.12.2026 per SELECT gelesen (Abfrage wie STM_SQL)
FUNK = json.loads((W / 'tools/h3_nachweis/t3_funktionen.json').read_text(encoding='utf-8'))['funktionen']   # Auflage 2243 C: md5 von pg_get_functiondef, SELECT 18.12.2026
FUNK_ZEILE = '  v_fn constant jsonb := '   # Anfang der EINEN Zeile mit der Bindung (Tests am Nachbau ersetzen genau diese Zeile durch die Werte des Nachbaus)
FUNKBIND = """  -- Funktionsbindung (Auflage 2243 C/U2): ALLE Funktionen in schule und api, die schule.aufgabe, aufgabe_regel oder aufgabe_fehlbild nennen, md5 von pg_get_functiondef wie geprüft; keine neue, keine fehlende
  if md5(coalesce(pg_get_functiondef(to_regprocedure('schule.uebung_pruefen_intern(bigint, jsonb)')), '')) is distinct from '""" + FUNK['schule.uebung_pruefen_intern(bigint,jsonb)'] + """'
     or md5(coalesce(pg_get_functiondef(to_regprocedure('schule.wdh_aufgabe_waehlen(bigint, bigint, text, boolean)')), '')) is distinct from '""" + FUNK['schule.wdh_aufgabe_waehlen(bigint,bigint,text,boolean)'] + """' then
    raise exception '% Wertungssperre/Wiederholung: uebung_pruefen_intern oder wdh_aufgabe_waehlen nicht wie geprüft', v_t; end if;
  select coalesce(jsonb_object_agg(p.oid::regprocedure::text, md5(pg_get_functiondef(p.oid))), '{}'::jsonb) into v_fn_ist from pg_proc p join pg_namespace n on n.oid = p.pronamespace
   where n.nspname in ('schule', 'api') and p.prokind = 'f' and pg_get_functiondef(p.oid) ~ 'schule\\.(aufgabe|aufgabe_regel|aufgabe_fehlbild)\\M';
  if v_fn_ist is distinct from v_fn then raise exception '% Funktionen, die Aufgaben lesen, nicht wie geprüft (md5 von pg_get_functiondef; % gebunden, % vorhanden): %', v_t, (select count(*) from jsonb_object_keys(v_fn)), (select count(*) from jsonb_object_keys(v_fn_ist)),
    (select left(string_agg(k || case when v_fn ? k and v_fn_ist ? k then ' (md5 anders)' when v_fn ? k then ' (fehlt)' else ' (neu)' end, ', ' order by k), 900) from (select jsonb_object_keys(v_fn) k union select jsonb_object_keys(v_fn_ist)) q
      where (v_fn->>k) is distinct from (v_fn_ist->>k)); end if;"""
PF = '{bewertung,lernziele_pflicht}'; KUER = '{bewertung,lernziele_vertiefung}'


def SA(g): return '{bewertung,pflicht_je_schulart,%s}' % g


def ET(lz, quelle, draft, eid_src, nach, listen, kann, stadt, regel, weitere, begruendung, ns=(), titel=None, karte=None, weg=(), wort=None, alle=None):
    """eine neue Etappe: Zielschlüssel lz, Quelle (Schlüssel im Entwurf), Entwurfs-Thema, Entwurfs-Einheit, nach = Etappe davor (None = Platz 1), listen = Pfade der Pflicht-/Kür-Listen,
    weg = Plätze der Entwurfs-Etappe, die NICHT übernommen werden, wort = {Platz: [(alt, neu) oder Funktion(Aufgabe) -> Aufgabe, ...]} Wortlaut-Ersetzungen (Auflagen 2243, Durchsicht 132f6ef6;
    jede Ersetzung muss genau einmal greifen), alle = Funktion(Aufgabe) -> Aufgabe für jede Aufgabe der Etappe (z. B. einheitliche Schreibweise)"""
    return dict(lz=lz, quelle=quelle, draft=draft, eid_src=eid_src, nach=nach, listen=list(listen), kann=kann, stadt=stadt, regel=regel, weitere=list(weitere), begruendung=begruendung, ns=list(ns), titel=titel, karte=karte,
                weg=list(weg), wort=dict(wort or {}), alle=alle)


def ST(name, breite, laenge, gid, gname, kuer=None): return dict(name=name, breite=breite, laenge=laenge, geonames_id=gid, geonames_name=gname, kuer_vorschlag=kuer)


def k_klammer(et):
    et['schritte'].insert(0, {'text': 'Gegeben: (x − 3)² = 16. Das Quadrat der Klammer ist 16, also ist die Klammer 4 oder −4.'})
    return et


def k_ersetze(*paare):
    def f(et):
        s = json.dumps(et, ensure_ascii=False)
        for a, b in paare:
            assert a in s, a
            s = s.replace(a, b)
        return json.loads(s)
    return f


def k_kette(*fs):
    def f(et):
        for g in fs: et = g(et)
        return et
    return f


def k_schritt(text):
    def f(et):
        et['schritte'].append({'text': text}); return et
    return f


def k_woerter(*paare):
    def f(et):
        et['woerter'].extend([list(x) for x in paare]); return et
    return f


def k_bild(**kw):
    def f(et):
        et['bild'].update(kw); return et
    return f


def a_tol(t):   # Toleranz der Bewertung (antwort_bewerten wertet |Antwort − Lösung| <= Toleranz als richtig, also einschließlich)
    def f(a):
        assert 'toleranz' in a['o']; a['o']['toleranz'] = t; return a
    return f


def a_grafik(**kw):
    def f(a):
        a['f']['grafik'].update(kw); return a
    return f


def a_strich(a):   # Durchsicht St1: Bildpunkte einheitlich mit ′ statt Apostroph
    import re
    return json.loads(re.sub(r"(?<=[A-Z])'", '′', json.dumps(a, ensure_ascii=False)))


TOL1 = a_tol(0.05); TOL2 = a_tol(0.005)   # Durchsicht St10: „auf eine Dezimale“ / „auf zwei Dezimalen“ – nur die Lösung selbst gilt, nicht ±1 in der letzten Stelle

CFG = {
 '25': dict(land=34, etappen=[
    ET('gerundet', 'gerundet', 'gleichungen.reinquadratisch', 74, 'reinquadratisch', [PF], 'eine Gleichung wie x² = 7 lösen, wenn die Wurzel nicht aufgeht, und beide Lösungen gerundet angeben',
       ST('Bucheon', 37.49889, 126.78306, 1838716, 'Bucheon-si'), 'id.algebra.gleichung_loesen', ['id.zahlen.hoch_zurueck'],
       'Wie reinquadratisch: x² allein stellen und die Wurzel ziehen (Gegenrechnung zum Quadrieren); neu ist nur, dass die Wurzel gerundet angegeben wird.',
       ns=[(349, 'Eine Einsicht ohne Rechnung (gerundeter Wert gibt im Quadrat nur ungefähr 50); ein Schritt.'), (394, 'Eine Einsicht mit einer Probe-Rechnung (1,41 ist gerundet); ein Schritt.')],
       karte=k_ersetze(('Ist a keine Quadratzahl, gibt es nur gerundete Werte. Exakt schreibst du ⟦±√a⟧.',
                        'Ist bei x² = a die Zahl a keine Quadratzahl, gibst du die Lösungen als Dezimalzahl gerundet an. Exakt schreibst du ⟦±√a⟧.')),   # Durchsicht S2
       wort={55: [TOL1], 56: [TOL1], 61: [TOL2], 62: [TOL2], 63: [TOL2], 64: [TOL2], 68: [TOL2], 104: [TOL2], 210: [TOL2], 211: [TOL2], 212: [TOL2], 319: [TOL2], 320: [TOL2], 321: [TOL2], 322: [TOL2], 323: [TOL2], 324: [TOL2], 347: [TOL2], 348: [TOL2],
             67: [TOL2, ('≈ 9,1.', '≈ 9,10.')],   # St6
             395: [('(5,92 als 592)', '(z. B. 3,47 als 347)')]}),   # Durchsicht M1, St6, St10
    ET('klammer', 'klammer', 'gleichungen.reinquadratisch', 74, 'gerundet', [PF], 'eine Gleichung wie (x − 3)² = 16 durch Wurzelziehen lösen und beide Lösungen angeben',
       ST('Goyang', 37.65639, 126.835, 1842485, 'Goyang-si'), 'id.algebra.gleichung_loesen', ['id.zahlen.hoch_zurueck'],
       'Die Klammer wird wie eine Unbekannte behandelt: Wurzel ziehen (Gegenrechnung zum Quadrieren), dann nach x auflösen.',
       karte=k_kette(k_klammer, k_ersetze(('Bei (x − p)² = q direkt die Wurzel ziehen. Dann ist ⟦x = p − √q oder x = p + √q⟧.',
                                           'Bei (x − p)² = q mit q ≥ 0 direkt die Wurzel ziehen: ⟦x = p − √q oder x = p + √q⟧. Ist q negativ, gibt es keine Lösung.'))),   # Durchsicht S1
       wort={401: [('t − 1 = 2 (die Zeit nach dem Wurf) ⇒ t = 3 s. Die Lösung t = −1 passt nicht.',
                    't − 1 = 2 oder t − 1 = −2 ⇒ t = 3 oder t = −1. Nur t = 3 s passt, t = −1 läge vor dem Wurf.')]})]),   # Durchsicht S3

 '60': dict(land=46, etappen=[
    ET('exp_log', 'exp_log', 'funktionen.umkehr', 77, 'logfunktion', [PF], 'die Umkehrfunktion von bˣ mit dem Logarithmus angeben und Werte wie f⁻¹(68) für f(x) = 2ˣ + 4 berechnen',
       ST('Al-Ain', 24.19167, 55.76056, 292913, 'Al Ain City'), 'id.zahlen.hoch_zurueck', ['id.funktionen.zuordnung'],
       'Der Logarithmus ist die Umkehrung von bˣ und fragt „b hoch wie viel?“; die Umkehrfunktion liest die Zuordnung rückwärts (wie logfunktion).', titel='Umkehrfunktion von bˣ: der Logarithmus',
       ns=[(85, 'Eine Probe genügt (5 hoch 2 ist 25); ein Schritt.'), (356, 'Eine Einsicht ohne Rechnung (2ˣ ist nie negativ); ein Schritt.')],
       weg=[90],
       karte=k_kette(k_ersetze(('log_b x fragt: b hoch wie viel ergibt x?', 'Der Logarithmus zur Basis b von x fragt: b hoch wie viel ergibt x?')),   # Durchsicht S5
                     k_schritt('f(x) = 2ˣ + 4, gesucht f⁻¹(68): erst 4 abziehen, 2ˣ = 64, dann log₂ 64 = ⟦6⟧.')),   # Durchsicht S4
       wort={390: [('geht der Graph von y = log_b x durch den Punkt (49 | 2)?', 'geht der Graph des Logarithmus zur Basis b durch (49 | 2)?')],   # Durchsicht S5
             356: [('Weil −4 keine Zweierpotenz ist, aber 4 schon.', 'Weil man −4 nicht durch 2 teilen kann.')]})]),   # Durchsicht S6   # Auflage 2243 A1: Platz 90 (P(2 | 9) auf 3ˣ) hat dieselben Zahlen wie die freigegebene Flugtest-Aufgabe 10069 von logfunktion
 '85': dict(land=49, etappen=[
    ET('explizit', 'explizit', 'funktionen.folgen', 84, None, [KUER], 'mit einer Formel wie aₙ = 3n − 2 jedes Glied einer Folge direkt berechnen und prüfen, ob eine Zahl in der Folge vorkommt',
       ST('Sumgait', 40.58972, 49.66861, 584923, 'Sumgayit'), 'id.funktionen.wachstum', [], 'Wie die übrigen Folgen-Karten des Themas: Die Formel aₙ = d · n + c beschreibt gleichen Zuwachs je Platz.',
       karte=k_schritt('Kommt 40 vor? 3n − 2 = 40 ⇒ n = 14. n ist eine natürliche Zahl, also ist 40 = a₁₄.')),   # Durchsicht S7
    ET('erkennen', 'erkennen', 'funktionen.folgen', 84, 'geometrisch', [KUER], 'an Differenzen und Quotienten erkennen, ob eine Folge arithmetisch oder geometrisch ist, und sie fortsetzen',
       ST('Göyçay', 40.65055, 47.74219, 586427, 'Göyçay'), 'id.funktionen.wachstum', [], 'Gleiche Differenz gegen gleichen Quotienten ist wörtlich die Regel „plus gleich viel oder mal gleich viel“.',
       karte=k_ersetze(('Ergebnis von „Nachbar minus Glied“', 'Ergebnis von „nächstes Glied minus Glied davor“'), ('Ergebnis von „Nachbar geteilt durch Glied“', 'Ergebnis von „nächstes Glied geteilt durch Glied davor“')),   # Durchsicht St4
       wort={438: [('Quotienten: 16/19; 0,8125; 10/13.', 'Quotienten: 16/19; 13/16; 10/13.')]})]),   # Durchsicht St9

 '307': dict(land=55, etappen=[
    ET('verschiebung_eigenschaften', 'eigenschaften', 'abbildungen.vektoren', 69, 'mittelpunkt', [SA('rs_I'), SA('rs_II_III'), SA('myp_extended'), SA('myp_standard'), KUER],
       'begründen, dass beim Verschieben Längen, Winkel und Flächen gleich bleiben und jede Strecke parallel zu ihrer Bildstrecke ist',
       ST('Tébessa', 35.40417, 8.12417, 2477461, 'Tébessa', ['gym_by']), 'id.geometrie.deckungsgleich', [],
       'Die Verschiebung ist eine Deckungsabbildung: Bild und Original sind deckungsgleich, nur die Lage ändert sich (wie die übrigen Verschiebungs-Karten des Themas).',
       ns=[(364, 'Die gegebene Länge wird übernommen (alle Punkte wandern gleich weit); ein Schritt.'), (402, 'Eine Einsicht ohne Rechnung (Längen bleiben gleich); ein Schritt.')],
       karte=k_woerter(('Umlaufsinn', 'Reihenfolge A → B → C im oder gegen den Uhrzeigersinn'), ('Urbild', 'die Figur vor dem Verschieben (Original)'),
                       ('winkeltreu, flächentreu', 'Winkel bzw. Fläche bleiben gleich')),   # Durchsicht S9
       alle=a_strich,   # Durchsicht St1 (A' -> A′)
       wort={405: [('A = □ FE; A′B′ = □', 'Fläche = □ FE; A′B′ = □ LE')],   # Durchsicht S11
             403: [('Ein Fries entsteht, indem ein Dreieck mit 6 cm² Fläche fünfmal hintereinander um (4 | 0) cm verschoben wird. Die Dreiecke überlappen nicht. Welche Fläche bedecken alle Dreiecke zusammen?',
                    'Für einen Fries wird ein Dreieck mit 6 cm² Flächeninhalt fünfmal hintereinander um (4 | 0) cm verschoben; so entstehen fünf Bilder. Wie groß ist die Summe der Flächeninhalte des Originals und der fünf Bilder?')]})]),   # Auflage 2243 A2
 '17': dict(land=42, etappen=[
    ET('parallelenschar', 'parallelenschar', 'funktionen.scharen', 71, 'einsetzen', [PF], 'bei einer Schar paralleler Geraden y = m · x + t das t für die Gerade durch einen Punkt berechnen',
       ST('Aksaray', 38.37255, 34.02537, 324496, 'Aksaray'), 'id.funktionen.gleichung_form', [],
       'In y = m · x + t legt der Parameter t die Lage fest, die Steigung bleibt gleich: Die Gleichung verrät die Form (wie einsetzen, wirkung, bueschel).',
       ns=[(347, 'Den y-Achsenabschnitt um 3 verkleinern genügt; ein Schritt.'), (369, 'Eine Einsicht ohne Rechnung (gleiche Steigung heißt parallel); ein Schritt.')],
       wort={x: [a_grafik(schritt_y=1)] for x in (25, 27, 102, 204, 205, 308, 311, 312)}),   # Durchsicht S13
    ET('sachaufgabe', 'sachaufgabe', 'funktionen.scharen', 71, 'bueschel', [PF], 'bei Tarifen mit Grundgebühr aus einer Angabe den Preis pro Einheit oder die Grundgebühr berechnen und zwei Tarife vergleichen',
       ST('Çankırı', 40.59995, 33.6153, 749748, 'Çankırı'), 'id.funktionen.wachstum', ['id.algebra.gleichung_loesen'],
       'Ein Tarif mit Grundgebühr wächst je Einheit um gleich viel (wie deuten); der fehlende Parameter wird aus einer Bedingung durch Lösen einer Gleichung bestimmt.',
       ns=[(393, 'Eine Einsicht mit einer Rechnung (Grundgebühr nur einmal); ein Schritt.')],
       karte=k_kette(k_bild(streckung=1),   # Durchsicht M2
                     k_ersetze(('Bedingung in den Tarif einsetzen und nach dem Parameter auflösen. Die ⟦Grundgebühr⟧ zuerst abziehen.',
                                'Bedingung in den Tarif einsetzen und nach dem gesuchten Parameter auflösen. Ist der Preis pro Einheit gesucht, ziehst du zuerst die ⟦Grundgebühr⟧ ab.'))),   # Durchsicht S12
       wort={97: [('m = 0,35 €.', 'm = 0,35 € pro kWh.')], 217: [('m = 0,35 €.', 'm = 0,35 € pro kWh.')],   # Durchsicht St8
             104: [('Bei welcher Menge kosten beide gleich viel?', 'Bei wie vielen Kilometern kosten beide Tarife gleich viel?')],
             105: [('Bei welcher Menge kosten beide gleich viel?', 'Bei wie vielen Stunden Leihdauer kosten beide Tarife gleich viel?')]})]),   # Auflage 2243 A2
 '33': dict(land=85, etappen=[
    ET('bedingung_lesen', 'verstehen', 'stochastik.bedingt', 82, 'bedingt', [KUER], 'an einer Aussage wie „70 % der Hundebesitzer gehen spazieren“ erkennen, welche Gruppe die Bedingung ist, und P(A | B) nicht mit P(B | A) verwechseln',
       ST('Mount Isa', -20.72523, 139.49727, 2065594, 'Mount Isa'), 'id.daten.anteil', [],
       'Eine bedingte Wahrscheinlichkeit ist ein Anteil innerhalb einer Gruppe; entscheidend ist, durch welche Gruppe geteilt wird (wie bedingt).',
       ns=[(485, 'Die passende Division auswählen; ein Schritt wie in Stufe 2.'), (488, 'Die passende Division auswählen; ein Schritt wie in Stufe 2.')],
       wort={500: [('„Also gehören 60 % aller mit „Helm“ zur Gruppe „Radfahrer“.“', '„Also sind 60 % aller Helmträger Radfahrer.“')],
             501: [('„Also gehören 90 % aller mit „geht täglich spazieren“ zur Gruppe „Hundebesitzer“.“', '„Also sind 90 % aller, die täglich spazieren gehen, Hundebesitzer.“')],
             502: [('„Also gehören 30 % aller mit „kommt zu spät“ zur Gruppe „fährt Zug“.“', '„Also fahren 30 % aller, die zu spät kommen, mit dem Zug.“')],
             # gleiche Satzform in drei Übungen derselben Etappe, mit geglättet:
             107: [('„Also gehören 70 % aller mit „Schnee“ zur Gruppe „verspätet“.“', '„Also waren 70 % aller Flüge bei Schnee verspätet.“'),
                   ('Ja, wenn mehr als 70 Personen befragt wurden.', 'Ja, wenn mehr als 70 Flüge gezählt wurden.')],   # Durchsicht S15
             481: [('„Also gehören 40 % aller mit „zahlt mit dem Handy“ zur Gruppe „Kundenkarte“.“', '„Also haben 40 % aller, die mit dem Handy zahlen, eine Kundenkarte.“')],
             483: [('„Also gehören 80 % aller mit „täglich trainiert“ zur Gruppe „Gewinner“.“', '„Also sind 80 % aller, die täglich trainiert haben, Gewinner.“')]})]),   # Auflage 2243 A2
}
FERTIG = ['25', '60', '85', '307', '17', '33']
P = {}   # aktive Einheit (von use() gesetzt)


def lade_entwurf(e):
    """[(platz, Aufgabe)] der in der Datenbank FREIGEGEBENEN Entwurfs-Aufgaben der Etappe (Schlüssel: md5 über alle Inhaltsfelder), dazu die Entwurfs-Datei"""
    d = json.loads((W / f"inhalte/themen/{e['draft']}.json").read_text(encoding='utf-8'))
    frei = dict(t.split(':') for t in DB['entwurf_frei'][f"{e['eid_src']}:{e['quelle']}"].split())
    key = lambda a: md5('|'.join([jb(a['f']), jb(a['a']) if a.get('a') is not None else 'null', jb(a['o']), a['p'], str(a['s']), a.get('g') or '', a.get('h') or '', a.get('w') or '', a['y'], ART.get(a['p'], 'nachtest')]))[:8]
    out = [(int(frei[key(a)]), copy.deepcopy(a)) for a in d['aufgaben'] if a['l'] == e['quelle'] and key(a) in frei]
    assert len(out) == len(frei) and len({p for p, _ in out}) == len(out), (e['lz'], len(out), len(frei))
    out.sort(key=lambda x: x[0])
    pl = {p for p, _ in out}
    assert set(e['weg']) <= pl and set(e['wort']) <= pl and not set(e['weg']) & set(e['wort']), (e['lz'], 'weg/wort: Platz nicht in der Etappe')
    out = [(p, a) for p, a in out if p not in e['weg']]   # Auflage 2243 A1: nicht übernommen
    for i, (p, a) in enumerate(out):
        if e['alle']: a = e['alle'](copy.deepcopy(a))
        for x in e['wort'].get(p, []):
            if callable(x): a = x(copy.deepcopy(a)); continue
            alt, neu = x; t = json.dumps(a, ensure_ascii=False)
            assert t.count(json.dumps(alt, ensure_ascii=False)[1:-1]) == 1, (e['lz'], p, alt)
            a = json.loads(t.replace(json.dumps(alt, ensure_ascii=False)[1:-1], json.dumps(neu, ensure_ascii=False)[1:-1]))
        out[i] = (p, a)
    return out, d


def karte_von(e, d):
    et = copy.deepcopy([x for x in d['inhalt']['etappen'] if x['lernziel'] == e['quelle']][0])
    et['lernziel'] = e['lz']
    if e['titel']: et['titel'] = e['titel']
    return e['karte'](et) if e['karte'] else et


def kanon(r, frei):
    """komplette Zeile ohne id, wie to_jsonb(aufgabe) sie liefert (21 Spalten; Defaults eingesetzt)"""
    return {'einheit_id': P['eid'], 'thema_id': P['th'], 'teilfaehigkeit': r['l'], 'art': ART.get(r['p'], 'nachtest'), 'stufe': r['s'], 'variante_gruppe': r['l'],
            'antworttyp': r['y'], 'frage': r['f'], 'antworten': r.get('a'), 'loesung': r['o'], 'tipp': r.get('h'), 'loesungsweg': r['w'], 'punkte_max': 1, 'reihenfolge': r['r'], 'pool': r['p'],
            'freigegeben': frei, 'typ': r.get('g'), 'expedition_id': None, 'form': None, 'teil': None, 'zaehlt': None}


def satzhash(rows, frei):
    hs = sorted(md5(jb(kanon(r, frei))) for r in rows)
    return [len(hs), md5(','.join(hs)) if hs else '']


def liste_pfad(b, pfad):
    for k in pfad.strip('{}').split(','): b = b[k]
    return b


def inhalt_alt():
    d = DB[P['key']]
    p = json.loads((W / f"inhalte/themen/{d['schl']}.json").read_text(encoding='utf-8'))['inhalt']
    alt = [s[4] for s in d['staedte']]
    ets = sorted([copy.deepcopy(e) for e in p['etappen'] if e['lernziel'] in alt], key=lambda e: alt.index(e['lernziel']))   # Datei schon nachgezogen (--themen)? Die neuen Etappen bleiben außen vor: Vorzustand = Stand der Datenbank
    kopf = d.get('kopf', p)
    neu_lz = [e['lz'] for e in CFG[P['key']]['etappen']]
    ab = [{**a, 'lernziele': [x for x in a['lernziele'] if x not in neu_lz or 'kopf' in d]} for a in copy.deepcopy(kopf['abschnitte'])]
    tf = [t for t in copy.deepcopy(kopf['teilfaehigkeiten']) if t['k'] not in neu_lz or 'kopf' in d]
    return {'ziel': p['ziel'], 'merke': p['merke'], 'quellen': d['quellen'], 'abschnitte': ab, 'teilfaehigkeiten': tf, 'bewertung': copy.deepcopy(d['bewertung']), 'etappen': ets}


def einfuegen(ink, e, karte):
    """eine Etappe in einen Inhalt einfügen (für Datenbank-Inhalt und Themen-Datei gleich): Karte, Abschnitt, Teilfähigkeit, Pflicht-/Kür-Listen"""
    lz = e['lz']; ets = ink['etappen']
    i = 0 if e['nach'] is None else [x['lernziel'] for x in ets].index(e['nach']) + 1
    nachbar = ets[0]['lernziel'] if e['nach'] is None else e['nach']
    ets.insert(i, karte)
    for ab in ink['abschnitte']:
        if nachbar in ab['lernziele'] and lz not in ab['lernziele']: ab['lernziele'].insert(ab['lernziele'].index(nachbar) + (0 if e['nach'] is None else 1), lz)
    if not any(t['k'] == lz for t in ink['teilfaehigkeiten']): ink['teilfaehigkeiten'].append({'k': lz, 'text': karte['titel'], 'lernziele': [lz]})
    reihe = [x['lernziel'] for x in ets]
    for pf in e['listen']:
        l = liste_pfad(ink, pf)
        assert lz not in l, (pf, lz)
        if l == [x for x in reihe if x in l]: l[:] = [x for x in reihe if x == lz or x in l]   # Liste in Etappen-Reihenfolge: einsortieren
        else: l.append(lz)                                                                     # sonst (Liste hat eine eigene Reihenfolge): anhängen
    return ink


def fb_daten():
    """Fehlbilder (lz, Platz, nr, art, luecke, wert, text) aus tools/h3_nachweis/fb_t3.py"""
    import fb_t3
    return sorted(fb_t3.zeilen(P['key']), key=lambda x: (x[0], x[1], x[2]))


def fb_hash(z):
    return md5(';'.join('%s#%d%s' % (lz, p, jb({'nr': n, 'art': a, 'luecke': l, 'wert': str(w), 'beschreibung': t, 'fehlbild': None, 'regel': None})) for lz, p, n, a, l, w, t in z))


def stadt_zeile(i, n, b, l, lz, g, gn, kv, pos):
    return {'id': i, 'art': 'etappe', 'name': n, 'breite': b, 'laenge': l, 'land_id': P['land'], 'lernziel': lz, 'thema_id': P['th'], 'einheit_id': P['eid'], 'geonames_id': g, 'reihenfolge': pos, 'geonames_name': gn, 'kuer_vorschlag': kv}


def use(key):
    c = CFG[key]; d = DB[key]
    P.clear(); P.update(key=key, eid=d['eid'], th=d['th'], land=c['land'], schl=d['schl'], tag='H3-T3E' + key, pre='h3_luecken_t3_e' + key, etappen=c['etappen'], db=d)
    rows = []; karten = {}
    for e in c['etappen']:
        roh, dr = lade_entwurf(e)
        karten[e['lz']] = karte_von(e, dr)
        for platz, a in roh:
            r = {'l': e['lz'], 'r': platz, 'p': a['p'], 's': a['s'], 'y': a['y'], 'f': a['f'], 'o': a['o'], 'w': a['w']}
            if a.get('g'): r['g'] = a['g']
            if a.get('h') is not None: r['h'] = a['h']
            if 'a' in a: r['a'] = a['a']
            rows.append(r)
    P['rows'] = rows; P['karten'] = karten; P['lz'] = [e['lz'] for e in c['etappen']]
    alt = inhalt_alt(); P['inhalt_alt'] = alt; P['m_alt'] = md5(jb(alt)); assert P['m_alt'] == d['md5_inhalt'], (key, P['m_alt'])
    neu = copy.deepcopy(alt)
    for e in c['etappen']: einfuegen(neu, e, karten[e['lz']])
    P['inhalt_neu'] = neu; P['m_neu'] = md5(jb(neu))
    reihe = [x['lernziel'] for x in neu['etappen']]; assert len(set(reihe)) == len(reihe)
    assert not set(P['lz']) & set(s[4] for s in d['staedte'])
    # Städte: alte in neuer Lage, neue Städte
    alt_st = [stadt_zeile(*z, pos=k + 1) for k, z in enumerate(d['staedte'])]
    P['st_alt'] = md5('|'.join(jb(x) for x in alt_st)); assert P['st_alt'] == STADT_HASH[c['land']], (key, 'Städte nicht wie in der Datenbank')
    neu_st = [stadt_zeile(*z, pos=reihe.index(z[4]) + 1) for z in d['staedte']]
    P['st_neu'] = md5('|'.join(jb(x) for x in sorted(neu_st, key=lambda x: x['reihenfolge'])))
    P['st_map_neu'] = {str(z[0]): reihe.index(z[4]) + 1 for z in d['staedte']}; P['st_map_alt'] = {str(z[0]): k + 1 for k, z in enumerate(d['staedte'])}
    P['n_shift'] = sum(1 for k in P['st_map_neu'] if P['st_map_neu'][k] != P['st_map_alt'][k])
    P['staedte_neu'] = sorted([{'art': 'etappe', 'land_id': c['land'], 'thema_id': d['th'], 'einheit_id': d['eid'], 'lernziel': e['lz'], 'name': e['stadt']['name'], 'breite': e['stadt']['breite'], 'laenge': e['stadt']['laenge'],
                                'geonames_id': e['stadt']['geonames_id'], 'geonames_name': e['stadt']['geonames_name'], 'reihenfolge': reihe.index(e['lz']) + 1, 'kuer_vorschlag': e['stadt']['kuer_vorschlag']} for e in c['etappen']], key=lambda s: s['reihenfolge'])
    assert len({s['geonames_id'] for s in P['staedte_neu']} | {z[5] for z in d['staedte']}) == len(reihe)
    # nicht schwer, landbar
    P['ns'] = sorted([{'l': e['lz'], 'r': r, 'k': f"H3T3:{d['schl']}#{e['lz']}#{r}", 'g': g} for e in c['etappen'] for r, g in e['ns']], key=lambda n: (n['l'], n['r']))
    P['ns_h'] = md5(';'.join(f"{n['l']}#{n['r']}|{n['k']}|{n['g']}|{NS_QUELLE}" for n in P['ns'])) if P['ns'] else None
    P['landbar'] = []
    for e in c['etappen']:
        ue = [r for r in rows if r['l'] == e['lz'] and r['p'] == 'uebung']; nsr = {n['r'] for n in P['ns'] if n['l'] == e['lz']}
        s3 = [r for r in ue if r['s'] == 3 and r.get('g') in SCHWER]
        rest = [r for r in ue if r['s'] == 3 and (r.get('g') is None or r.get('g') in SCHWER) and r['r'] not in nsr]
        sw1 = [r['r'] for r in s3 if not (r['r'] in nsr and rest)]; sw0 = [r['r'] for r in s3]
        st = [sum(1 for r in ue if r['s'] == k) for k in (1, 2, 3)]
        assert len(sw1) >= 1 and st[0] >= 4 and st[1] >= 6 and st[2] >= 8, (e['lz'], st, sw1)
        assert all(any(r['r'] == n and r['s'] == 3 for r in ue) for n in nsr), (e['lz'], nsr)
        P['landbar'].append({'l': e['lz'], 'z': min(6, max(2, len(ue))), 't': min(2, len({r['g'] for r in ue if r.get('g')})), 's1': sw1, 's0': sw0, 'stufen': st})
    P['fb'] = fb_daten()
    ue_keys = {(r['l'], r['r']) for r in rows if r['p'] == 'uebung'}
    assert all((z[0], z[1]) in ue_keys for z in P['fb']), 'Fehlbild an einer Aufgabe, die keine Übung der Etappe ist'
    P['hz'] = [satzhash([], False), satzhash(rows, False), satzhash(rows, True)]
    P['regel'] = {e['lz']: e['regel'] for e in c['etappen']}; P['kann'] = {e['lz']: e['kann'] for e in c['etappen']}
    return P


def fill(s, **kw):
    for k, v in kw.items(): s = s.replace('@' + k + '@', str(v))
    return s


def fin(s):
    for k, v in (('TAG', P['tag']), ('E', P['eid']), ('TH', P['th']), ('LAND', P['land']), ('SCHL', P['schl']), ('LZT', ', '.join(P['lz'])), ('NTAB', len(TABS))):
        s = s.replace('@' + k + '@', str(v))
    assert '@' not in s.replace('@@', ''), [x for x in s.split('\n') if '@' in x][:2]
    return s


def lit(x):
    return "'" + str(x).replace("'", "''") + "'"


def J(x, tag='h3j'):
    s = json.dumps(x, ensure_ascii=False, separators=(',', ':')); assert '$' + tag + '$' not in s
    return '$' + tag + '$' + s + '$' + tag + '$::jsonb'


KOPF = """-- @TAG@-{paket} ({modus}), Einheit @E@ (@SCHL@), Etappen: @LZT@
-- {was}
-- Erzeugt von tools/h3_luecken_t3.py. Nur auf Ansage des Projektleiters. Probe = Einspielen bis auf die Zeile v_probe. Reihenfolge: U, dann S; Rücknahme: S, dann U.
"""

VORBED = """  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then raise exception '% eine der @NTAB@ geprüften Tabellen fehlt', v_t; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in (@TRGTABS@)) is distinct from '@TRG@' then raise exception '% Auslöser nicht wie geprüft', v_t; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = @TH@ and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[@E@]::bigint[] then raise exception '% Thema @TH@ hat nicht nur Einheit @E@ (%)', v_t, v_e; end if;
  select * into v_row from schule.einheit e where e.id = @E@ for no key update;
  if array(select e.id from schule.einheit e where e.thema_id = @TH@ and e.status <> 'ersetzt' order by e.id) is distinct from v_e then raise exception '% Einheiten nach dem Sperren andere', v_t; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then raise exception '% Einheit @E@ nicht freigegeben/Version 1 (Status %, Version %)', v_t, v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  if md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_alt and md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_neu then raise exception '% Inhalt von Einheit @E@ weder Vorzustand noch Paketzustand (md5 %)', v_t, md5(coalesce(v_row.inhalt::text, '')); end if;"""

# Zustand der ganzen Aufgabenmenge der neuen Etappen: 0 = keine, 1 = alle unsichtbar (nach U), 2 = alle sichtbar (nach S); Anzahl + md5 über die md5 der KOMPLETTEN Zeilen (ohne id)
ZUSTAND = """  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = @E@ and (a.variante_gruppe = any(v_lz) or a.teilfaehigkeit = any(v_lz));
  @V@ := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if @V@ is null then raise exception '@A@ Aufgaben der neuen Etappen in keinem erwarteten Zustand (% Zeilen, md5 %)', v_t, v_n, v_h; end if;
  select count(*) into v_net from jsonb_array_elements(coalesce((select e.inhalt->'etappen' from schule.einheit e where e.id = @E@), '[]'::jsonb)) q where q->>'lernziel' = any(v_lz);
  if v_net is distinct from (case when @V@ = 2 then cardinality(v_lz) else 0 end) then raise exception '@A@ Etappen im Inhalt passen nicht zur Sichtbarkeit der Aufgaben (Zustand %, % Etappen im Inhalt)', v_t, @V@, v_net; end if;"""

RF = """  select count(*) into v_nrg from schule.aufgabe_regel q0 join schule.aufgabe a on a.id = q0.aufgabe_id where a.id = any(v_ids) and q0.regel is not distinct from v_rg->>a.variante_gruppe;
  select count(*) into v_nrx from schule.aufgabe_regel q0 where q0.aufgabe_id = any(v_ids);
  select count(*), coalesce(md5(string_agg(a.variante_gruppe || '#' || a.reihenfolge || (to_jsonb(f) - 'am' - 'aufgabe_id')::text, ';' order by a.variante_gruppe, a.reihenfolge, f.nr)), '') into v_nfb, v_ist_h
    from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any(v_ids);"""

AUDIT = """  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;"""

# Verweise von Kinder-/Test-/Rückmelde-Daten auf die Aufgaben und Stände zu den neuen Etappen; @EIGENE@ = eigene Tabellen des Pakets
REFS = """  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe'@EIGENE@) order by 1, 2 loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die neuen Aufgaben', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\\m(' || array_to_string(v_ids, '|') || ')\\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  for r in select c.table_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name = 'lernziel' and c.table_name not in ('etappe_text', 'reise_stadt'@STAND@)
              and exists (select 1 from information_schema.columns c2 where c2.table_schema = 'schule' and c2.table_name = c.table_name and c2.column_name = 'einheit_id') order by 1 loop
    execute format('select count(*) from schule.%I where einheit_id = @E@ and lernziel = any($1)', r.table_name) into cnt using v_lz;
    if cnt > 0 then v_f := v_f || format('%s: %s Zeilen (Stand/Kinderdaten) zu den neuen Etappen', r.table_name, cnt); end if;
  end loop;"""

STM_SQL = "select md5(string_agg((to_jsonb(s) || jsonb_build_object('breite', trim_scale(s.breite), 'laenge', trim_scale(s.laenge)))::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = @LAND@ and s.art = 'etappe' and s.id <> all($1)"


def FP(excl=None, einheit=False, stadt=False):
    """Fingerabdruck aller 34 Tabellen als fester SQL-Text (je Zeile md5, sortiert; reine Löschungen fallen auf). excl: Tabelle -> where-Text mit $1 (Aufgaben-IDs), $2 (Stadt-IDs), $3 (Lernziele)"""
    teile = []
    for t in TABS:
        x = 'x::text'
        if t == 'einheit' and einheit: x = "(case when x.id = @E@ then to_jsonb(x) - 'inhalt' else to_jsonb(x) end)::text"
        if t == 'reise_stadt' and stadt: x = "(case when x.land_id = @LAND@ and x.art = 'etappe' then to_jsonb(x) - 'reihenfolge' else to_jsonb(x) end)::text"
        teile.append(f"(select md5(coalesce(string_agg(md5({x}), '|' order by md5({x})), '')) from schule.{t} x{(' where ' + excl[t]) if excl and t in excl else ''})")
    s = 'select array[' + ', '.join(teile) + ']'; assert '$q$' not in s
    return '$q$' + s + '$q$'


def decl(name, T, probe, daten, bind=True):
    return ("do $" + name + "$\ndeclare\n  v_probe boolean := " + ('true' if probe else 'false') + ";\n  v_t constant text := '" + T + " ABBRUCH, unverändert:';\n" + daten +
            "  v_hz constant jsonb := '" + json.dumps(P['hz'], separators=(',', ':')) + "'::jsonb;\n"
            "  v_lz constant text[] := array[" + ', '.join(lit(x) for x in P['lz']) + "];\n"
            "  v_rg constant jsonb := '" + json.dumps(P['regel'], separators=(',', ':')) + "'::jsonb;\n"
            "  v_m_alt constant text := '" + P['m_alt'] + "'; v_m_neu constant text := '" + P['m_neu'] + "';\n"
            "  v_n_auf constant int := " + str(len(P['rows'])) + "; v_n_fb constant int := " + str(len(P['fb'])) + "; v_fbh constant text := '" + fb_hash(P['fb']) + "';\n"
            "  v_tabs constant text[] := array[" + ','.join("'" + t + "'" for t in TABS) + "];\n"
            + (FUNK_ZEILE + "'" + json.dumps(FUNK, separators=(',', ':')) + "'::jsonb;\n  v_fn_ist jsonb;\n" if bind else '')
            + "  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_j int; v_h text; v_ids bigint[]; v_net int;\n"
            "  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_nrg int; v_nrx int; v_nfb int; v_land bigint[]; v_nst bigint[]; v_nls int; v_x2 jsonb; v_sh text;\n"
            "begin\n  if pg_current_xact_id_if_assigned() is not null then raise exception '% Transaktions-ID schon vergeben, Paket nur in frischer Transaktion ausführen', v_t; end if;\n"
            "  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);\n  v_xid := pg_current_xact_id()::xid;\n"
            + (FUNKBIND + "\n" if bind else '')
            + fill(VORBED, TRG=TRG_MD5, TRGTABS=', '.join("'" + t + "'" for t in TRG_TABS)) + "\n")


def zu(v, a='%'): return fill(ZUSTAND, V=v, A=a)
ENDE = "  if array_length(v_f, 1) > 0 then raise exception '@T@ ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;"
FPDIFF = "  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s von @NTAB@)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;"
SELBST = """  if to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null then
    v_f := array_append(v_f, 'Funktion fehlbild_finden, fehlbild_probeantwort oder antwort_bewerten fehlt (nicht prüfbar)');
  else
    for v_g in select f.* from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any(v_ids) order by a.variante_gruppe, a.reihenfolge, f.nr loop
      select * into v_a from schule.aufgabe a where a.id = v_g.aufgabe_id;
      v_b := schule.fehlbild_probeantwort(v_a, v_g.art, v_g.luecke, v_g.wert);
      if coalesce((schule.antwort_bewerten(v_a, v_b)->>'richtig')::boolean, true) then v_f := v_f || format('%s Platz %s Fehlbild %s: die Fehlantwort wird als richtig gewertet', v_a.variante_gruppe, v_a.reihenfolge, v_g.nr); end if;
      if schule.fehlbild_finden(v_a, v_b) is distinct from v_g.nr then v_f := v_f || format('%s Platz %s Fehlbild %s: wird von fehlbild_finden nicht erkannt', v_a.variante_gruppe, v_a.reihenfolge, v_g.nr); end if;
    end loop;
    for v_a in select a.* from schule.aufgabe a where a.id = any(v_ids) order by a.id loop
      v_b := case v_a.antworttyp when 'zahl' then jsonb_build_object('wert', replace(v_a.loesung->>'wert', '.', ',')) when 'auswahl' then jsonb_build_object('index', v_a.loesung->'index') when 'luecken' then jsonb_build_object('werte', v_a.loesung->'werte') end;
      if not coalesce((schule.antwort_bewerten(v_a, v_b)->>'richtig')::boolean, false) then v_f := v_f || format('%s Platz %s: Lösung wird nicht als richtig bewertet', v_a.variante_gruppe, v_a.reihenfolge); end if;
    end loop;
  end if;"""


def paket_u(mode):
    probe = mode == 'probe'; T = '@TAG@-U'; rows = P['rows']; fbz = P['fb']
    D = {'a': rows, 'f': [list(z) for z in fbz]} if mode != 'ruecknahme' else {}
    d = decl('h3u', T, probe, "  v_d constant jsonb := " + J(D) + ";\n", bind=mode != 'ruecknahme')
    fp = FP({'aufgabe': 'x.id <> all($1)', 'aufgabe_fehlbild': 'x.aufgabe_id <> all($1)', 'aufgabe_regel': 'x.aufgabe_id <> all($1)'})
    rfsoll = "v_nrg = v_n_auf and v_nrx = v_n_auf and v_nfb = v_n_fb and v_ist_h = v_fbh"
    if mode == 'ruecknahme':
        body = f"""{zu('v_i')}
  if v_i = 0 then
    if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): schon zurückgenommen, nichts zu tun. Bericht: {{"zustand_vorher":"alt"}}'; end if;
    raise notice '{T} Rücknahme: schon zurückgenommen, nichts zu tun'; return;
  end if;
  if v_i = 2 then raise exception '% die neuen Etappen sind sichtbar (erst Rücknahme @TAG@-S)', v_t; end if;
{RF}
  if not ({rfsoll}) then raise exception '% Regel/Fehlbilder der neuen Aufgaben nicht wie im Paket (% Regeln, % Fehlbilder)', v_t, v_nrx, v_nfb; end if;
  perform 1 from schule.aufgabe a where a.id = any(v_ids) order by a.id for update;
  if exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = any(v_ids) and (f.regel is not null or f.fehlbild is not null)) then v_f := array_append(v_f, 'Fehlbild mit eigener Regel oder Kennung'); end if;
  if exists (select 1 from schule.etappe_text t where t.thema_id = @TH@ and t.lernziel = any(v_lz)) or exists (select 1 from schule.reise_stadt s where s.thema_id = @TH@ and s.lernziel = any(v_lz)) then v_f := array_append(v_f, 'Kann-Satz oder Stadt zu den neuen Etappen vorhanden (Teilstand)'); end if;
{fill(REFS, EIGENE=", 'aufgabe_regel', 'aufgabe_fehlbild'", STAND='')}
  if array_length(v_f, 1) > 0 then raise exception '% Rücknahme gesperrt: %', v_t, array_to_string(v_f, ' | '); end if;
  execute {fp} into v_fp_vor using v_ids;
  update schule.einheit set status = 'geprueft' where id = @E@;
  delete from schule.aufgabe_fehlbild where aufgabe_id = any(v_ids);
  get diagnostics v_nfb = row_count;
  delete from schule.aufgabe_regel where aufgabe_id = any(v_ids);
  get diagnostics v_nrg = row_count;
  delete from schule.aufgabe where id = any(v_ids) and einheit_id = @E@ and not freigegeben;
  get diagnostics v_nls = row_count;
  update schule.einheit set status = 'freigegeben' where id = @E@;
  if (v_nls, v_nrg, v_nfb) is distinct from (v_n_auf, v_n_auf, v_n_fb) then v_f := v_f || format('gelöscht %s Aufgaben, %s Regeln, %s Fehlbilder statt %s, %s, %s', v_nls, v_nrg, v_nfb, v_n_auf, v_n_auf, v_n_fb); end if;
{zu('v_j', '% (nach der Rücknahme)')}
  if v_j is distinct from 0 then v_f := v_f || format('Zustand nach der Rücknahme %s statt 0', v_j); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = @E@;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile @E@ verändert'); end if;
  execute {fp} into v_fp_nach using '{{}}'::bigint[];
{FPDIFF}
{AUDIT}
  if v_audit is distinct from jsonb_build_object('einheit', 1) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
{fill(ENDE, T=T)}
  v_bericht := jsonb_build_object('zustand_vorher', 'neu', 'aufgaben_geloescht', v_nls, 'regeln_geloescht', v_nrg, 'fehlbilder_geloescht', v_nfb, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{T} Rücknahme fertig: %', v_bericht::text;
end $h3u$;
"""
        return KOPF.format(paket='U', modus='Rücknahme', was=f'löscht die {len(rows)} unsichtbaren Aufgaben samt Regel ({len(rows)}) und Fehlbildern ({len(fbz)}); bricht ab bei jedem Versuch, Stand oder Verweis') + d + body
    body = f"""{zu('v_i')}
{RF}
  if v_i = 0 then v_z := 'alt';
  elsif {rfsoll} then v_z := 'neu';
  else raise exception '% Regel/Fehlbilder der neuen Aufgaben nicht wie im Paket (% Regeln, % Fehlbilder)', v_t, v_nrx, v_nfb; end if;
  execute {fp} into v_fp_vor using v_ids;
  if v_z = 'alt' then
    insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, punkte_max, reihenfolge, pool, freigegeben, typ, form, zaehlt)
      select @E@, @TH@, x->>'l', case x->>'p' when 'uebung' then 'uebung' when 'bonus' then 'uebung' when 'test' then 'blocktest' else 'nachtest' end, (x->>'s')::smallint, x->>'l', x->>'y', x->'f', x->'a', x->'o',
             x->>'h', x->>'w', 1, (x->>'r')::int, x->>'p', false, x->>'g', null, null from jsonb_array_elements(v_d->'a') with ordinality q(x, o) order by o;
    v_ids := array(select a.id from schule.aufgabe a where a.einheit_id = @E@ and (a.variante_gruppe = any(v_lz) or a.teilfaehigkeit = any(v_lz)) order by a.id);
    insert into schule.aufgabe_regel (aufgabe_id, regel) select a.id, v_rg->>a.variante_gruppe from schule.aufgabe a where a.id = any(v_ids);
    insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung)
      select a.id, (x->>2)::smallint, x->>3, (x->>4)::smallint, x->>5, x->>6 from jsonb_array_elements(v_d->'f') x join schule.aufgabe a on a.id = any(v_ids) and a.pool = 'uebung' and a.variante_gruppe = x->>0 and a.reihenfolge = (x->>1)::int;
  end if;
{zu('v_j', '% (nach dem Einspielen)')}
  if v_j is distinct from greatest(v_i, 1) then v_f := v_f || format('Zustand nach dem Einspielen %s statt %s', v_j, greatest(v_i, 1)); end if;
  if v_j = 1 and exists (select 1 from schule.aufgabe a where a.id = any(v_ids) and a.freigegeben) then v_f := array_append(v_f, 'sichtbare Aufgabe vor Paket S'); end if;
{RF}
  if not ({rfsoll}) then v_f := v_f || format('Regel/Fehlbilder: %s Regeln (%s passend), %s Fehlbilder statt %s, %s oder Inhalt weicht ab', v_nrx, v_nrg, v_nfb, v_n_auf, v_n_fb); end if;
{SELBST}
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = @E@;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile @E@ verändert'); end if;
  execute {fp} into v_fp_nach using v_ids;
{FPDIFF}
{AUDIT}
  if v_audit is distinct from (case when v_z = 'alt' then jsonb_strip_nulls(jsonb_build_object('aufgabe', v_n_auf, 'aufgabe_regel', v_n_auf, 'aufgabe_fehlbild', nullif(v_n_fb, 0))) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur aufgabe, aufgabe_regel, aufgabe_fehlbild)', v_audit); end if;
{fill(ENDE, T=T)}
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'zustand_nachher', v_j, 'aufgaben', cardinality(v_ids), 'regeln', v_nrg, 'fehlbilder', v_nfb, 'sichtbar', exists (select 1 from schule.aufgabe a where a.id = any(v_ids) and a.freigegeben), 'schreibzeilen_je_tabelle', v_audit,
    'je_etappe', (select jsonb_object_agg(l, n) from (select a.variante_gruppe l, count(*) n from schule.aufgabe a where a.id = any(v_ids) group by 1) q));
  if v_probe then raise exception 'PROBELAUF bestanden ({T}): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice '{T} eingespielt (unsichtbar bis Paket S): %', v_bericht::text;
end $h3u$;
"""
    return KOPF.format(paket='U', modus='Probe' if probe else 'Einspielen', was=f'{len(rows)} Aufgaben UNSICHTBAR (freigegeben = false), Regel-Zuordnung ({len(rows)}) und {len(fbz)} Fehlbilder; nichts davon liefert die App aus') + d + body


def paket_s(mode):
    probe = mode == 'probe'; T = '@TAG@-S'; rows = P['rows']
    X = {'kann': P['kann'], 'staedte': P['staedte_neu'], 'ns': P['ns'], 'q': NS_QUELLE, 'landbar': P['landbar']}
    X['inhalt'] = P['inhalt_alt'] if mode == 'ruecknahme' else P['inhalt_neu']
    X['st_map'] = P['st_map_alt'] if mode == 'ruecknahme' else P['st_map_neu']
    nk = len(P['lz'])
    d = decl('h3s', T, probe, "  v_x constant jsonb := " + J(X) + ";\n  v_sn constant text := $s$" + STM_SQL + "$s$; v_st_alt constant text := '" + P['st_alt'] + "'; v_st_neu constant text := '" + P['st_neu'] + "'; v_nsx constant text := " + (lit(P['ns_h']) if P['ns_h'] else 'null') + ";\n", bind=mode != 'ruecknahme')
    rfsoll = "v_nrg = v_n_auf and v_nrx = v_n_auf and v_nfb = v_n_fb and v_ist_h = v_fbh"
    funk = "  if exists (select 1 from unnest(array[" + ', '.join("'" + f + "'" for f in PFLICHT_FUNKTIONEN) + "]) f where to_regprocedure('schule.' || f) is null) then raise exception '% Pflichtfunktion der App fehlt', v_t; end if;"
    land = """  v_land := array(select l.id from schule.reise_land l where l.thema_id = @TH@ and l.art = 'flug' order by l.id);
  if v_land is distinct from array[@LAND@]::bigint[] then raise exception '% Reise-Land von Thema @TH@ nicht eindeutig (%)', v_t, v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = @LAND@ order by s.id for update;
  v_nst := array(select s.id from schule.reise_stadt s where s.thema_id = @TH@ and s.lernziel = any(v_lz) order by s.id);
  execute v_sn into v_sh using v_nst;"""
    st_ist = "(select coalesce(jsonb_agg((to_jsonb(s) - 'id') order by s.reihenfolge), '[]'::jsonb) from schule.reise_stadt s where s.id = any(v_nst))"
    kann_ist = "(select coalesce(jsonb_object_agg(t.lernziel, t.kann), '{}'::jsonb) from schule.etappe_text t where t.thema_id = @TH@ and t.lernziel = any(v_lz))"
    ns_ist = "(select md5(string_agg(a.variante_gruppe || '#' || a.reihenfolge || '|' || n.schluessel || '|' || n.grund || '|' || n.quelle, ';' order by a.variante_gruppe, a.reihenfolge)) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.aufgabe_id = any(v_ids))"
    neu_ok = f"{st_ist} is not distinct from v_x->'staedte' and {kann_ist} is not distinct from v_x->'kann' and {ns_ist} is not distinct from v_nsx and v_sh is not distinct from v_st_neu"
    leer = f"cardinality(v_nst) = 0 and not exists (select 1 from schule.etappe_text t where t.thema_id = @TH@ and t.lernziel = any(v_lz)) and not exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = any(v_ids)) and v_sh is not distinct from v_st_alt"
    fpx = {'aufgabe': 'x.id <> all($1)', 'etappe_text': 'not (x.thema_id = @TH@ and x.lernziel = any($3))', 'reise_stadt': 'x.id <> all($2)', 'aufgabe_nicht_schwer': 'x.aufgabe_id <> all($1)'}
    fpe = FP(fpx, einheit=True, stadt=True)
    fpr = FP(dict(fpx, lernziel_stand='not (x.einheit_id = @E@ and x.lernziel = any($3))'), einheit=True, stadt=True)
    umzug = """    update schule.reise_stadt s set reihenfolge = s.reihenfolge + 1000 from jsonb_each_text(v_x->'st_map') m where s.id = m.key::bigint and s.land_id = @LAND@ and s.art = 'etappe' and s.reihenfolge <> m.value::int;
    update schule.reise_stadt s set reihenfolge = m.value::int from jsonb_each_text(v_x->'st_map') m where s.id = m.key::bigint and s.land_id = @LAND@ and s.art = 'etappe' and s.reihenfolge >= 1000;"""
    if mode == 'ruecknahme':
        body = f"""{zu('v_i')}
{land}
  if v_i < 2 then
    if not ({leer}) or md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_alt then raise exception '% Etappen nicht sichtbar, aber Stadt, Kann-Satz, Kennzeichnung oder Inhalt nicht im Vorzustand (Teilstand)', v_t; end if;
    if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): schon zurückgenommen, nichts zu tun. Bericht: {{"zustand_vorher":"alt"}}'; end if;
    raise notice '{T} Rücknahme: schon zurückgenommen, nichts zu tun'; return;
  end if;
  if md5(coalesce(v_row.inhalt::text, '')) is distinct from v_m_neu then raise exception '% Inhalt von Einheit @E@ nicht im Paketzustand', v_t; end if;
  if md5((v_x->'inhalt')::text) is distinct from v_m_alt then raise exception '% mitgeführter Vorzustand des Inhalts beschädigt', v_t; end if;
  if not ({neu_ok}) then raise exception '% Stadt, Kann-Satz, Städte-Reihenfolge oder Kennzeichnung nicht wie im Paket (fremd verändert?)', v_t; end if;
{RF}
  if not ({rfsoll}) then raise exception '% Regel/Fehlbilder der neuen Aufgaben nicht wie im Paket (% Regeln, % Fehlbilder)', v_t, v_nrx, v_nfb; end if;
  perform 1 from schule.aufgabe a where a.id = any(v_ids) order by a.id for update;
  perform 1 from schule.lernziel_stand l where l.einheit_id = @E@ and l.lernziel = any(v_lz) order by l.lernender_id, l.lernziel for update;
{fill(REFS, EIGENE=", 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_nicht_schwer'", STAND=", 'lernziel_stand'")}
  if exists (select 1 from schule.testsitzung t where t.einheit_id = @E@ and t.status = 'laeuft') then v_f := array_append(v_f, 'laufende Testsitzung in Einheit @E@ (Rücknahme nur in einer Lernpause)'); end if;
  select count(*) filter (where status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null), count(*) filter (where not (status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null))
    into v_n, cnt from schule.lernziel_stand where einheit_id = @E@ and lernziel = any(v_lz);
  if cnt > 0 then v_f := v_f || format('lernziel_stand: %s Zeilen mit Fortschritt zu den neuen Etappen', cnt); end if;
  if array_length(v_f, 1) > 0 then raise exception '% Rücknahme gesperrt: %', v_t, array_to_string(v_f, ' | '); end if;
  execute {fpr} into v_fp_vor using v_ids, v_nst, v_lz;
  update schule.einheit set status = 'geprueft' where id = @E@;
  update schule.aufgabe set freigegeben = false where id = any(v_ids);
  update schule.einheit set inhalt = v_x->'inhalt' where id = @E@;
  update schule.einheit set status = 'freigegeben' where id = @E@;
  delete from schule.aufgabe_nicht_schwer where aufgabe_id = any(v_ids);
  delete from schule.reise_stadt where id = any(v_nst);
{umzug}
  delete from schule.etappe_text where thema_id = @TH@ and lernziel = any(v_lz);
  delete from schule.lernziel_stand where einheit_id = @E@ and lernziel = any(v_lz) and status = 'offen' and fehler_anzahl = 0 and sicherungen = 0 and letzte_sitzung_id is null;
  get diagnostics v_nls = row_count;
  if v_nls <> v_n or exists (select 1 from schule.lernziel_stand l where l.einheit_id = @E@ and l.lernziel = any(v_lz)) then v_f := v_f || format('lernziel_stand: %s Zeilen entfernt, erwartet %s, oder neue/berührte Zeilen', v_nls, v_n); end if;
{zu('v_j', '% (nach der Rücknahme)')}
  if v_j is distinct from 1 then v_f := v_f || format('Zustand nach der Rücknahme %s statt 1', v_j); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = @E@;
  if md5((v_nach->'inhalt')::text) is distinct from v_m_alt or (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := array_append(v_f, 'Einheit @E@ nicht im Vorzustand'); end if;
  v_nst := array(select s.id from schule.reise_stadt s where s.thema_id = @TH@ and s.lernziel = any(v_lz) order by s.id);
  execute v_sn into v_sh using v_nst;
  if not ({leer}) then v_f := array_append(v_f, 'Städte, Kann-Sätze oder Kennzeichnung nicht im Vorzustand'); end if;
  execute {fpr} into v_fp_nach using v_ids, '{{}}'::bigint[], v_lz;
{FPDIFF}
{AUDIT}
  if v_audit is distinct from jsonb_strip_nulls(jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'reise_stadt', nullif({P['n_shift']}, 0))) then v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
{fill(ENDE, T=T)}
  v_bericht := jsonb_build_object('zustand_vorher', 'neu', 'lernziel_stand_entfernt', v_nls, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{T} Rücknahme fertig: %', v_bericht::text;
end $h3s$;
"""
        return KOPF.format(paket='S', modus='Rücknahme', was='nimmt das Sichtbarschalten zurück: Aufgaben unsichtbar, Etappen aus dem Inhalt, Städte, Kann-Sätze, Kennzeichnung; Vorzustand md5-gleich; bricht ab bei jedem Versuch oder Stand mit Fortschritt') + d + body
    body = f"""{zu('v_i')}
{funk}
  if v_i < 1 then raise exception '% die {len(rows)} Aufgaben fehlen (erst Paket @TAG@-U, Zustand %)', v_t, v_i; end if;
  v_z := case when v_i = 1 then 'alt' else 'neu' end;
  if md5(coalesce(v_row.inhalt::text, '')) is distinct from (case v_z when 'alt' then v_m_alt else v_m_neu end) then raise exception '% Inhalt von Einheit @E@ passt nicht zum Zustand der Aufgaben', v_t; end if;
  if md5((v_x->'inhalt')::text) is distinct from v_m_neu then raise exception '% mitgeführter neuer Inhalt beschädigt', v_t; end if;
{RF}
  if not ({rfsoll}) then raise exception '% Regel/Fehlbilder der neuen Aufgaben (Paket U) fehlen oder weichen ab (% Regeln, % Fehlbilder)', v_t, v_nrx, v_nfb; end if;
{land}
  if v_z = 'alt' then
    if not ({leer}) or exists (select 1 from schule.reise_stadt s where s.geonames_id in (select (q->>'geonames_id')::bigint from jsonb_array_elements(v_x->'staedte') q)) then
      raise exception '% Stadt, Kann-Satz, GeoNames-Nr. oder Kennzeichnung schon da oder die Städte des Landes nicht wie geprüft', v_t; end if;
    perform 1 from schule.aufgabe a where a.id = any(v_ids) order by a.id for update;
{fill(REFS, EIGENE=", 'aufgabe_regel', 'aufgabe_fehlbild'", STAND='')}
    if array_length(v_f, 1) > 0 then raise exception '% es gibt schon Versuche, Sitzungen oder Stände zu den noch unsichtbaren Aufgaben (von Hand entscheiden): %', v_t, array_to_string(v_f, ' | '); end if;
  elsif not ({neu_ok}) then raise exception '% Teilstand: Etappen sichtbar, aber Stadt, Kann-Satz, Städte oder Kennzeichnung abweichend', v_t; end if;
  execute {fpe} into v_fp_vor using v_ids, v_nst, v_lz;
  if v_z = 'alt' then
    update schule.einheit set status = 'geprueft' where id = @E@;
    update schule.aufgabe set freigegeben = true where id = any(v_ids);
    update schule.einheit set inhalt = v_x->'inhalt' where id = @E@;
    update schule.einheit set status = 'freigegeben' where id = @E@;
    insert into schule.etappe_text (thema_id, lernziel, kann, geaendert_am) select @TH@, k.key, k.value, now() from jsonb_each_text(v_x->'kann') k;
{umzug}
    insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag)
      select s.art, s.land_id, s.thema_id, s.einheit_id, s.lernziel, s.name, s.breite, s.laenge, s.geonames_id, s.geonames_name, s.reihenfolge, s.kuer_vorschlag from jsonb_array_elements(v_x->'staedte') q, jsonb_populate_record(null::schule.reise_stadt, q) s;
    insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, grund, quelle, am)
      select a.id, x->>'k', x->>'g', v_x->>'q', now() from jsonb_array_elements(v_x->'ns') x join schule.aufgabe a on a.id = any(v_ids) and a.variante_gruppe = x->>'l' and a.reihenfolge = (x->>'r')::int and a.pool = 'uebung';
    v_nst := array(select s.id from schule.reise_stadt s where s.thema_id = @TH@ and s.lernziel = any(v_lz) order by s.id);
    execute v_sn into v_sh using v_nst;
  end if;
{zu('v_j', '% (nach dem Einspielen)')}
  if v_j is distinct from 2 then v_f := v_f || format('Zustand nach dem Einspielen %s statt 2', v_j); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = @E@;
  if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := array_append(v_f, 'Einheitszeile @E@ außer inhalt verändert'); end if;
  if md5((v_nach->'inhalt')::text) is distinct from v_m_neu then v_f := v_f || format('Inhalt nicht wie erwartet (md5 %s)', md5((v_nach->'inhalt')::text)); end if;
  if not ({neu_ok}) then v_f := array_append(v_f, 'Städte, Kann-Sätze oder Kennzeichnung nicht wie im Paket'); end if;
  if (select array_agg(s.reihenfolge order by s.reihenfolge) from schule.reise_stadt s where s.land_id = @LAND@ and s.art = 'etappe') is distinct from (select array_agg(g) from generate_series(1, jsonb_array_length(v_nach->'inhalt'->'etappen')) g)
     or (select jsonb_agg(s.lernziel order by s.reihenfolge) from schule.reise_stadt s where s.land_id = @LAND@ and s.art = 'etappe') is distinct from (select jsonb_agg(q.x->'lernziel' order by q.o) from jsonb_array_elements(v_nach->'inhalt'->'etappen') with ordinality q(x, o)) then
    v_f := array_append(v_f, 'Städte laufen nicht gleich wie die Etappen'); end if;
  for v_x2 in select q from jsonb_array_elements(v_x->'landbar') q loop
    if schule.karte_ziel(@E@, v_x2->>'l') is distinct from (v_x2->>'z')::int or schule.karte_typen_noetig(@E@, v_x2->>'l') is distinct from (v_x2->>'t')::int or not schule.karte_schwer_noetig(@E@, v_x2->>'l')
       or (select coalesce(jsonb_agg(a.reihenfolge order by a.reihenfolge), '[]'::jsonb) from schule.aufgabe a where a.id = any(v_ids) and a.variante_gruppe = v_x2->>'l' and a.pool = 'uebung' and a.stufe = 3 and a.freigegeben and a.typ in ({', '.join("'" + t + "'" for t in SCHWER)}) and schule.aufgabe_schwer_zaehlt(a))
          is distinct from (case when schule.wd_regel('stufe3_nicht_schwer_an', 0) = 1 then v_x2->'s1' else v_x2->'s0' end) then
      v_f := v_f || format('Etappe %s nicht landbar wie geprüft (Ziel/Typen/schwere Übungen)', v_x2->>'l'); end if;
  end loop;
  execute {fpe} into v_fp_nach using v_ids, v_nst, v_lz;
{FPDIFF}
{AUDIT}
  if v_audit is distinct from (case when v_z = 'alt' then jsonb_strip_nulls(jsonb_build_object('aufgabe', v_n_auf, 'einheit', 1, 'etappe_text', {nk}, 'reise_stadt', {nk + P['n_shift']}, 'aufgabe_nicht_schwer', nullif(jsonb_array_length(v_x->'ns'), 0))) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
{fill(ENDE, T=T)}
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'etappen', (select jsonb_agg(q.x->'lernziel' order by q.o) from jsonb_array_elements(v_nach->'inhalt'->'etappen') with ordinality q(x, o)), 'bewertung', v_nach->'inhalt'->'bewertung', 'schreibzeilen_je_tabelle', v_audit,
    'flugtest_fragen', (select count(*) from schule.aufgabe a where a.einheit_id = @E@ and a.pool = 'test' and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)));
  if v_probe then raise exception 'PROBELAUF bestanden ({T}): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice '{T} eingespielt: %', v_bericht::text;
end $h3s$;
"""
    return KOPF.format(paket='S', modus='Probe' if probe else 'Einspielen', was='schaltet in EINER Transaktion sichtbar: Aufgaben, Etappen-Karten im Inhalt, Pflicht/Kür, Kann-Sätze, Städte, Kennzeichnung nicht schwer; bricht ab, wenn es schon einen Versuch oder Stand auf den neuen Aufgaben gibt') + d + body


def bauen(key):
    use(key); out = {}
    for pk, fn in (('u', paket_u), ('s', paket_s)):
        for mode in ('probe', 'einspielen', 'ruecknahme'):
            out[f"{P['pre']}_{pk}_{mode}.sql"] = fin(fn(mode))
    a, b = out[f"{P['pre']}_u_probe.sql"], out[f"{P['pre']}_u_einspielen.sql"]
    assert [x for x, y in zip(a.split('\n'), b.split('\n')) if x != y] == ['  v_probe boolean := true;'] or len([1 for x, y in zip(a.split('\n'), b.split('\n')) if x != y]) == 2
    return out


def themen(key, pruefen):
    """Themen-Datei nachziehen (Stand NACH dem Einspielen): Karten, Abschnitt, Teilfähigkeit, Pflicht/Kür, neue Aufgaben am Ende der Aufgabenliste (vorhandene Stellen bleiben gleich). quellen bleibt unberührt."""
    use(key)
    p = W / f"inhalte/themen/{P['schl']}.json"
    d = json.loads(p.read_text(encoding='utf-8')); ink = d['inhalt']; neu_lz = P['lz']
    ink['etappen'] = [e for e in ink['etappen'] if e['lernziel'] not in neu_lz]
    d['aufgaben'] = [a for a in d['aufgaben'] if a['l'] not in neu_lz]
    for ab in ink['abschnitte']: ab['lernziele'] = [l for l in ab['lernziele'] if l not in neu_lz]
    ink['teilfaehigkeiten'] = [t for t in ink['teilfaehigkeiten'] if t['k'] not in neu_lz]
    for e in P['etappen']:
        for pf in e['listen']:
            try: l = liste_pfad(ink, pf)
            except KeyError: continue
            l[:] = [x for x in l if x != e['lz']]
    for e in P['etappen']:
        ee = dict(e); ee['listen'] = [pf for pf in e['listen'] if _gibt(ink, pf)]
        einfuegen(ink, ee, copy.deepcopy(P['karten'][e['lz']]))
        roh, _ = lade_entwurf(e)
        neu_a = [{**a, 'l': e['lz'], 't': e['lz']} for _, a in roh]
        d['aufgaben'].extend(neu_a)   # ans Ende: Stellen-Verweise auf vorhandene Aufgaben (Lehrer-Blatt des Regel-Universums, „Stelle n“) bleiben gültig
    s = json.dumps(d, ensure_ascii=False, indent=1) + '\n'
    if pruefen:
        print(p.name, 'OK' if p.read_text(encoding='utf-8') == s else 'ABWEICHUNG'); return 0 if p.read_text(encoding='utf-8') == s else 1
    p.write_text(s, encoding='utf-8'); print('%s: %d Etappen nachgezogen' % (p.name, len(neu_lz))); return 0


def _gibt(ink, pf):
    try: liste_pfad(ink, pf); return True
    except KeyError: return False


def sicherung(keys):
    """Sicherungs-Abfragen (nur SELECT): je Einheit EIN JSON mit dem Stand aller Zeilen, die Paket U und Paket S ändern oder neu anlegen. Vor Paket U und noch einmal vor Paket S ausführen."""
    cfg = []
    for k in keys:
        use(k); cfg.append(f"({P['eid']}::bigint, {P['th']}::bigint, {P['land']}::bigint, array[{', '.join(lit(x) for x in P['lz'])}]::text[])")
    return """-- H3-T3/4: Sicherung (Vorzustand ALLER Zeilen, die die Pakete U und S je Einheit ändern oder neu anlegen) - reine SELECT-Abfrage, nichts wird geschrieben.
-- Erzeugt von tools/h3_luecken_t3.py --sicherung. Ergebnis: je Einheit eine Zeile mit EINEM JSON (Spalte sicherung) und dessen md5. Zweimal ausführen: vor Paket U und vor Paket S.
-- Paket U legt neu an: schule.aufgabe (unsichtbar), schule.aufgabe_regel, schule.aufgabe_fehlbild (nur zu den neuen Aufgaben).
-- Paket S ändert: schule.einheit (inhalt; Status kurz geprueft), schule.aufgabe (freigegeben der neuen Aufgaben), schule.reise_stadt (Reihenfolge der Etappen-Städte des Landes);
--   legt neu an: schule.etappe_text, schule.reise_stadt (neue Städte), schule.aufgabe_nicht_schwer. Nebenwirkung, nicht rücknehmbar: die Zähler der IDs (aufgabe, reise_stadt) laufen weiter.
-- Nach dem Sichtbarschalten entstehen durch Lesen Zeilen in schule.lernziel_stand (je Kind und neuer Etappe); hier steht nur ihre ANZAHL, keine Kinderdaten.
-- Die Sicherung enthält Aufgaben- und Einheitsinhalt: privat ablegen, NICHT ins öffentliche Repository. Zeilen nicht umformatieren (md5 gilt für den jsonb-Text).
with cfg(einheit_id, thema_id, land_id, lz) as (values """ + ',\n  '.join(cfg) + """),
s as (select c.einheit_id, jsonb_build_object(
    'zeit', now(), 'einheit_id', c.einheit_id, 'etappen_neu', to_jsonb(c.lz),
    'einheit', (select to_jsonb(x) from schule.einheit x where x.id = c.einheit_id),
    'einheit_inhalt_md5', (select md5(x.inhalt::text) from schule.einheit x where x.id = c.einheit_id),
    'aufgaben_neu', (select coalesce(jsonb_agg(to_jsonb(a) order by a.id), '[]') from schule.aufgabe a where a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
    'aufgabe_regel_neu', (select coalesce(jsonb_agg(to_jsonb(r) order by r.aufgabe_id), '[]') from schule.aufgabe_regel r join schule.aufgabe a on a.id = r.aufgabe_id where a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
    'aufgabe_fehlbild_neu', (select coalesce(jsonb_agg(to_jsonb(f) order by f.aufgabe_id, f.nr), '[]') from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
    'aufgabe_nicht_schwer_neu', (select coalesce(jsonb_agg(to_jsonb(n) order by n.aufgabe_id), '[]') from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
    'etappe_text_thema', (select coalesce(jsonb_agg(to_jsonb(t) order by t.lernziel), '[]') from schule.etappe_text t where t.thema_id = c.thema_id),
    'reise_stadt_land', (select coalesce(jsonb_agg(to_jsonb(r) order by r.art, r.reihenfolge, r.id), '[]') from schule.reise_stadt r where r.land_id = c.land_id),
    'aufgaben_der_einheit', (select count(*) from schule.aufgabe a where a.einheit_id = c.einheit_id),
    'zaehler', jsonb_build_object(
      'versuche_auf_neuen_aufgaben', (select count(*) from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
      'karte_stand_neue_etappen', (select count(*) from schule.karte_stand k where k.einheit_id = c.einheit_id and k.lernziel = any(c.lz)),
      'lernziel_stand_neue_etappen', (select count(*) from schule.lernziel_stand l where l.einheit_id = c.einheit_id and l.lernziel = any(c.lz)),
      'lernziel_stand_einheit', (select count(*) from schule.lernziel_stand l where l.einheit_id = c.einheit_id),
      'laufende_testsitzungen_einheit', (select count(*) from schule.testsitzung t where t.einheit_id = c.einheit_id and t.status = 'laeuft'))) sicherung
  from cfg c)
select s.einheit_id, md5(s.sicherung::text) md5_sicherung, s.sicherung from s order by s.einheit_id;
"""


if __name__ == '__main__':
    if '--sicherung' in sys.argv:
        t = sicherung([a for a in sys.argv[1:] if a in CFG] or list(FERTIG)); q = AUS / 'h3_luecken_t3_sicherung_abfragen.sql'
        if '--pruefen' in sys.argv: print(q.name, 'OK' if q.exists() and q.read_text(encoding='utf-8') == t else 'ABWEICHUNG'); sys.exit(0 if q.exists() and q.read_text(encoding='utf-8') == t else 1)
        q.write_text(t, encoding='utf-8'); print(q.name, len(t.encode()), md5(t)); sys.exit(0)
    teile = [a for a in sys.argv[1:] if a in CFG] or list(FERTIG)
    if '--themen' in sys.argv:
        sys.exit(max(themen(k, '--pruefen' in sys.argv) for k in teile))
    pr = '--pruefen' in sys.argv; rc = 0
    for k in teile:
        for name, s in bauen(k).items():
            p = AUS / name
            if pr:
                ok = p.exists() and p.read_text(encoding='utf-8') == s; rc |= 0 if ok else 1
                print(name, len(s.encode()), hashlib.md5(s.encode()).hexdigest(), 'OK' if ok else 'ABWEICHUNG')
            else:
                p.write_text(s, encoding='utf-8'); print(name, len(s.encode()), hashlib.md5(s.encode()).hexdigest())
    sys.exit(rc)
