#!/usr/bin/env python3
"""Paket BBT1 (Testaufgaben), Stufe 1: vier neue Test-Aufgaben, die die zu leichten alten ersetzen (Gegenprüfung 1307). Nur lesend; schreibt
vorschlag.json, kennnummern_lesen/*.sql und (mit --blind ORDNER) blind.json/soll.json.

Aufruf:  python3 -I inhalte/mathe-profi/testaufgaben-1/bauen.py [--pruefen] [--blind ORDNER [--nur BBT1-01,BBT1-02]]

Maßstab (Projektleiter): Die Test-Aufgabe gehört zu den anspruchsvollsten der Etappe – gemessen an ALLEN freigegebenen Übungs-/Sicherungsaufgaben –, bleibt
aber innerhalb dessen, was die Etappe und die früheren Etappen des Themas lehren (keine Technik einer späteren Etappe). Zahl-Antwort mit eigenem Ansatz,
nicht aus Optionen ratbar. Kreis-Aufgaben: π-Regel wie BB5/BB6 (Satz „Rechne mit der π-Taste oder mit 3,14.“; Toleranz deckt π-Taste, 3,14 und gerundete
Zwischenergebnisse; kein Fehlwert in der Toleranz).
Verfahren (Stufe 2, wie BB4–BB6): neue Aufgabe im Vorrat test derselben Etappe einfügen, alte Test-Aufgabe sperren (1:1, Testplätze gleich). Anders als bei
den BB-Paaren ändern sich Stufe (2 -> 3), Typ und bei zwei Aufgaben der Antworttyp (auswahl -> zahl); das Paket erkennt die alte Aufgabe darum mit ihrem
eigenen Antworttyp. BBT1-01 (Einheit 27/umdrehen): VT1B-170 (aufgabe_id 52098) hat ersetzt_test = alte Test-Aufgabe 16393 – der Verweis wird auf die neue
Aufgabe umgehängt (wie in BB4, vierte Fassung).
"""
import hashlib
import json
import math
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import inhalt_pruefen as IP  # noqa: E402

PI_SATZ = 'Rechne mit der π-Taste oder mit 3,14.'
STAND = '2026-12-01'


def thema(th):
    return json.loads((WURZEL / f'inhalte/themen/{th}.json').read_text(encoding='utf-8'))['aufgaben']


def R(x, n):
    return round(x + 0.0, n)


def ev(e, pi=math.pi):
    return eval(e, {'__builtins__': {}}, {'PI': pi, 'R': R, 'sqrt': math.sqrt, 'sum': sum, 'range': range, 'round': round})


# ---------------------------------------------------------------------------------------------------------------- die vier Aufgaben
AUFGABEN = [
    dict(bb='BBT1-01', thema='gleichungen.ungleichungen', idx=61, einheit=27, alt_live=16393, g='verknuepfen',
         f={'text': 'Für wie viele ganze Zahlen x gilt zugleich −2x + 7 > 1 und 5 − 4x < 21?'},
         o={'wert': 6}, c='2 - (-3) + 1',
         w='Erste Ungleichung: −2x + 7 > 1 ⇒ −2x > −6 ⇒ x < 3 (durch −2 geteilt, Zeichen umgedreht). Zweite: 5 − 4x < 21 ⇒ −4x < 16 ⇒ x > −4 '
           '(durch −4 geteilt, Zeichen umgedreht). Beides zugleich: −4 < x < 3. Beide Grenzen gehören nicht dazu, also −3, −2, −1, 0, 1, 2. '
           'Das sind 6 ganze Zahlen.',
         loesung_pruefen='sum(1 for x in range(-50, 50) if -2*x + 7 > 1 and 5 - 4*x < 21)',
         fb=[(7, 'eine Grenze mitgezählt – oder einfach die Differenz der Grenzen 3 − (−4) genommen', '3 - (-4)'),
             (8, 'beide Grenzen mitgezählt (< wie ≤ gelesen)', '3 - (-4) + 1'),
             (0, 'nicht umgedreht: x > 3 und x < −4 – dann passt keine Zahl', '0')],
         vergleich=[('T:gleichungen.ungleichungen#84', 'live 33794 (laut Gegenprüfung): Parameter a aus der Lösungsmenge – EIN Umdrehen, rückwärts gedacht'),
                    ('T:gleichungen.ungleichungen#60', 'live 33809 (laut Gegenprüfung): x auf beiden Seiten lösen und vier Werte prüfen – EIN Umdrehen, Werte gegeben'),
                    ('T:gleichungen.ungleichungen#86', 'nächste Schwester: ein Term mit zwei Grenzen, beide strikt')],
         warum='Zwei Ungleichungen mit je einem Umdrehen (Teilen durch −2 und durch −4), danach die Lösungsmengen schneiden und die ganzen Zahlen zwischen '
               'zwei ausgeschlossenen Grenzen zählen – die Anzahl (6) ist NICHT die Differenz der Grenzen (7), wer nur die Grenzen abzieht, liegt falsch; wer '
               'nicht umdreht, findet keine Zahl (0). #84 und #60 verlangen je ein Umdrehen, #86 zwei strikte Grenzen eines Terms. Nichts aus späteren '
               'Etappen: „zugleich“ und das Zählen ganzer Lösungen kommen in der Etappe schon vor (#86). Zahlantwort, nicht ratbar.'),
    dict(bb='BBT1-02', thema='messen.koerper_darstellung', idx=56, einheit=28, alt_live=16541, g='pruefung',
         f={'text': 'Ein Prisma wird aus einem Streifen aus drei Rechtecken und zwei gleichen Dreiecken gefaltet. Die Rechtecke sind 9 cm, 12 cm und '
                    '15 cm breit und alle gleich hoch. Zur Wahl stehen drei Dreiecke: Bei Dreieck A sind zwei Seiten 9 cm und 12 cm lang, der Umfang ist '
                    '30 cm (Fläche etwa 40,2 cm²). Bei Dreieck B sind zwei Seiten 6 cm und 15 cm lang, der Umfang ist 36 cm (Fläche etwa 44,1 cm²). '
                    'Bei Dreieck C sind zwei Seiten 9 cm und 15 cm lang, der Umfang ist 36 cm (Fläche 54 cm²). Mit dem passenden Dreieck hat das ganze '
                    'Netz die Fläche 468 cm². Wie hoch sind die Rechtecke (in cm)?'},
         o={'wert': 10, 'einheit': 'cm'}, c='(468 - 2 * 54) / (9 + 12 + 15)',
         w='Beim Falten kommt jedes Rechteck an eine Dreiecksseite: Das Dreieck braucht genau die Seiten 9 cm, 12 cm und 15 cm. Dritte Seiten: '
           'A 30 − 9 − 12 = 9 cm (9, 9, 12 – passt nicht), B 36 − 6 − 15 = 15 cm (6, 15, 15 – passt nicht, obwohl der Umfang 36 cm gleich der Streifenlänge '
           'ist), C 36 − 9 − 15 = 12 cm (9, 12, 15 – passt). Zwei Dreiecke C: 2 · 54 cm² = 108 cm². Für den Streifen bleiben 468 cm² − 108 cm² = 360 cm². '
           'Der Streifen ist 9 + 12 + 15 = 36 cm lang, also ist er 360 : 36 = 10 cm hoch.',
         loesung_pruefen='(468 - 2 * 54) / (9 + 12 + 15)',
         fb=[(10.77, 'Dreieck A genommen (zwei Seiten passen, die dritte nicht)', '(468 - 2 * 40.2) / 36'),
             (10.55, 'Dreieck B genommen (nur der Umfang passt)', '(468 - 2 * 44.1) / 36'),
             (11.5, 'nur ein Dreieck abgezogen', '(468 - 54) / 36'),
             (13, 'die Dreiecke nicht abgezogen', '468 / 36'),
             (8.7, 'die Netzfläche wie ein Volumen durch die Grundfläche geteilt', '468 / 54')],
         vergleich=[('T:messen.koerper_darstellung#50', 'live 16574 (laut Gegenprüfung): aus der Netzfläche rückwärts die Höhe (442 − 2 · 56) : 30 = 11'),
                    ('T:messen.koerper_darstellung#80', 'Karton für 30 Würfel mit 10 % Zuschlag, auf ganze Bögen'),
                    ('T:messen.koerper_darstellung#48', 'Dreiecksprisma: Netzfläche aus Katheten, Hypotenuse und Höhe')],
         warum='Erst eine eigene Netzentscheidung, dann die Rückwärtsrechnung von #50. Die Seiten des passenden Dreiecks stehen nicht da: von jedem Dreieck sind '
               'nur zwei Seiten und der Umfang gegeben, die dritte Seite ist zu berechnen. Bloßes Zahlenvergleichen führt in die Irre (A und C enthalten je zwei '
               'Streifenbreiten), der Umfangsvergleich allein auch (B und C haben 36 cm wie der Streifen); erst „jede Rechteckbreite = eine Dreiecksseite“ '
               'entscheidet. Danach wie #50 rückwärts: (468 − 2 · 54) : 36 = 10. #80 ist eine Rechnung mit Zuschlag, #48 die Vorwärtsrechnung am '
               'Dreiecksprisma. Flächen der Dreiecke sind angegeben (keine Höhe zu berechnen). Jeder Fehlweg (A, B, ein Dreieck, keins, Volumen) gibt eine '
               'andere Zahl.'),
    dict(bb='BBT1-03', thema='messen.kreisberechnung', idx=14, einheit=29, alt_live=16680, g='transfer',
         f={'text': 'Ein Fahrrad mit 70 cm Raddurchmesser zieht einen Kinderanhänger. Auf derselben Strecke macht ein Rad des Fahrrads 500 Umdrehungen, ein '
                    'Rad des Anhängers 700 Umdrehungen. Welchen Durchmesser hat ein Anhängerrad? Runde auf ganze Zentimeter.'},
         o={'wert': 50, 'einheit': 'cm'}, c='70 * 500 / 700', pi_satz=False,
         w='Strecke: 500 · π · 70 cm ≈ 109 956 cm (mit 3,14: 109 900 cm). Ein Anhängerrad legt pro Umdrehung 109 956 cm : 700 ≈ 157,1 cm zurück – das ist '
           'sein Umfang. d = u : π ≈ 157,1 : π ≈ 50 cm (mit 3,14 ebenso). Kürzer: Der Umfang ist proportional zum Durchmesser, also d = 70 cm · 500 : 700 = 50 cm.',
         loesung_pruefen='round(500 * PI * 70 / 700 / PI)',
         wege=['500 * PI * 70 / 700 / PI', 'R(500 * R(PI * 70, 1) / 700, 2) / PI', '70 * 500 / 700'],
         fb=[(98, 'das Verhältnis falsch herum: 70 · 700 : 500', '70 * 700 / 500'), (157, 'den Umfang statt des Durchmessers angegeben', '157'),
             (25, 'den Radius statt des Durchmessers angegeben', '25'), (219.9, 'nur den Umfang des Fahrradrads berechnet', '219.9')],
         vergleich=[('T:messen.kreisberechnung#13', 'Riesenrad: aus dem Bogenabstand zweier Gondeln den Durchmesser (rückwärts, ein Rad)'),
                    ('T:messen.kreisberechnung#30', 'Seil um einen Ball, 1 m länger: Abstand (Umfang → Radius, Differenz)')],
         warum='Zwei Räder auf derselben Strecke: erst die Strecke aus dem bekannten Rad, dann rückwärts Umfang und Durchmesser des zweiten (oder über die '
               'Proportionalität u ~ d, die die Etappe lehrt, R:K9B-V068). #13 rechnet rückwärts für ein Rad, #30 vorwärts mit einer Differenz. Ergebnis mit '
               'π-Taste und mit 3,14 genau 50 – Toleranz 0; π kürzt sich, darum kein π-Satz (Blindlösung).'),
    dict(bb='BBT1-04', thema='messen.kreisberechnung', idx=45, einheit=29, alt_live=16736, g='verknuepfen',
         f={'text': 'Ein Kreis hat den Umfang 31,4 cm. Ein Quadrat hat denselben Flächeninhalt wie dieser Kreis. Wie lang ist eine Seite des Quadrats? '
                    'Runde auf eine Nachkommastelle. ' + PI_SATZ},
         o={'wert': 8.9, 'einheit': 'cm'}, c='round(8.857776461700, 1)', runden=1,
         w='r = u : (2 · π) = 31,4 : (2 · π) ≈ 5 cm (mit 3,14 genau 5 cm). A = π · 5² ≈ 78,5 cm². Die Quadratseite s erfüllt s · s ≈ 78,5: '
           '8,8 · 8,8 = 77,44 und 8,9 · 8,9 = 79,21; 78,5 liegt näher an 79,21, also s ≈ 8,9 cm.',
         loesung_pruefen='round(sqrt(PI * (31.4 / (2 * PI)) ** 2), 1)',
         wege=['sqrt(PI * (31.4 / (2 * PI)) ** 2)', 'sqrt(PI * R(31.4 / (2 * PI), 2) ** 2)', 'sqrt(R(PI * R(31.4 / (2 * PI), 2) ** 2, 1))'],
         fb=[(7.9, 'gleichen Umfang statt gleicher Fläche genommen: 31,4 : 4', '31.4 / 4'),
             (19.6, 'die Fläche durch 4 geteilt statt die Seite gesucht', '78.5 / 4'),
             (17.7, 'den Durchmesser 10 cm als Radius genommen', '17.7'), (78.5, 'die Fläche statt der Seite angegeben (Wurzel vergessen)', '78.5'),
             (8.8, 'abgeschnitten statt gerundet (8,85… -> 8,8)', '8.8'), (9.0, 'auf ganze Zentimeter gerundet statt auf eine Nachkommastelle', '9.0')],
         vergleich=[('T:messen.kreisberechnung#58', 'Radius eines Kreises mit der Fläche eines Quadrats (Fläche → r durch Probieren)'),
                    ('T:messen.kreisberechnung#40', '20 m Zaun als Quadrat oder Kreis: Flächenunterschied (Umfang → r → A)')],
         warum='Vier Schritte: Umfang → Radius (Etappe umfang), Fläche (diese Etappe), gleiche Fläche als Quadrat, Seite durch Probieren wie in #58. #58 geht von '
               'der Fläche zum Radius, #40 vom Umfang zu zwei Flächen; die Test-Aufgabe verbindet beide Richtungen. Wurzel nur durch Probieren wie in der Etappe.'),
]


def stellen(o):
    t = o.get('toleranz') or 0
    return len(str(t).split('.')[1]) if '.' in str(t) else 0


def pruefen():
    fehler = []
    F = fehler.append
    alles = '\n'.join(p.read_text(encoding='utf-8') for p in (WURZEL / 'inhalte').rglob('*.json') if HIER not in p.parents)
    for x in AUFGABEN:
        k, alt = x['bb'], thema(x['thema'])[x['idx']]
        if alt['p'] != 'test': F(f'{k}: Vorgänger ist keine Test-Aufgabe')
        if len([a for a in thema(x['thema']) if a['l'] == alt['l'] and a['p'] == 'test']) != 1: F(f'{k}: Etappe hat nicht genau eine Test-Aufgabe im Thema')
        soll = x['o']['wert']
        ist = ev(x['loesung_pruefen'])
        if ist != soll: F(f'{k}: Lösung {soll} ≠ Nachrechnung {ist}')
        T = x['o'].get('toleranz', 0)
        d = stellen(x['o'])
        for w in x.get('wege', []):
            for p in (math.pi, 3.14):
                if 'runden' in x: werte = (round(ev(w, p), x['runden']),)        # ohne Toleranz: jeder Weg muss auf genau den Sollwert runden (Gegenprüfung 1313)
                else: werte = (ev(w, p), round(ev(w, p), d)) if d else (round(ev(w, p)),)   # ganze Zahlen: nur gerundet (der Text verlangt ganze Einheiten)
                for v in werte:
                    if abs(v - soll) > T + 1e-9: F(f'{k}: Weg {w} mit π = {p} gibt {v} – außerhalb der Toleranz {T}')
        if 'kreis' in x['thema'] and x.get('pi_satz', True) and PI_SATZ not in x['f']['text']: F(f'{k}: π-Satz fehlt')
        if not x.get('pi_satz', True) and PI_SATZ in x['f']['text']: F(f'{k}: π-Satz soll fehlen (π kürzt sich)')
        for wert, txt, c in x['fb']:
            if abs(wert - soll) <= T: F(f'{k}: Fehlbild {wert} ({txt}) liegt in der Toleranz')
            if abs(IP.rechne(c) - IP.rechne(str(wert))) > 0.051: F(f'{k}: Fehlbild-Rechnung {c} ≠ {wert}')
        if len({w for w, _, _ in x['fb']}) != len(x['fb']): F(f'{k}: Fehlbild doppelt')
        if json.dumps(x['f']['text'], ensure_ascii=False) in alles: F(f'{k}: Text steht schon im Bestand')
        a = neu_aufgabe(x)
        IP.pruefe_antwort(k, a, F, lambda m: None)
    return fehler


def neu_aufgabe(x):
    alt = thema(x['thema'])[x['idx']]
    return {'l': alt['l'], 't': alt['t'], 'p': 'test', 's': 3, 'g': x['g'], 'y': 'zahl', 'f': x['f'], 'o': x['o'], 'w': x['w'], 'c': x['c']}


def vorschlag():
    out = []
    for x in AUFGABEN:
        alt = thema(x['thema'])[x['idx']]
        a = neu_aufgabe(x)
        live = {'id': x['alt_live'], 'einheit_id': x['einheit'], 'stufe': alt['s'], 'pool': 'test', 'antworttyp': alt['y'], 'teilfaehigkeit': alt['t']}
        out.append({'kennung': x['bb'], 'gruppe': 'test', 'art': 'test', 'quelle': 'Gegenprüfung 1307 (Test-Aufgabe nicht anspruchsvoll genug)',
                    'thema': x['thema'], 'lernkarte': alt['l'], 'stufe': 3, 'antwortform': 'zahl', 'pool_alt': 'test', 'pool_neu': 'test',
                    'grund': 'Die alte Test-Aufgabe gehört nicht zu den anspruchsvollsten der Etappe (Gegenprüfung 1307).', 'aenderung': x['warum'],
                    'ersetzt': {'kennung': None, 'datei': f'inhalte/themen/{x["thema"]}.json', 'index_in_datei': x['idx'], 'thema': x['thema'],
                                'einheit_id': x['einheit'], 'lernkarte': alt['l'], 'pool': 'test', 'stufe': alt['s'], 'antworttyp_alt': alt['y'],
                                'alter_fragetext': alt['f']['text'], 'alte_frage_json': alt['f'], 'alte_antworten': alt.get('a'), 'alte_loesung': alt['o'],
                                'live': live},
                    'fehlbilder': [{'antwort': w, 'fehlbild': None, 'regel_des_fehlbilds': None, 'beschreibung': t, 'c': c} for w, t, c in x['fb']],
                    'nachrechnung': [[x['loesung_pruefen'], x['o']['wert']]], 'vergleich': [{'schluessel': s, 'was': t} for s, t in x['vergleich']],
                    'vtest': {'kennung': 'VT1B-170', 'aufgabe_id': 52098} if x['bb'] == 'BBT1-01' else None, 'aufgabe': a})
    return {'stand': STAND, 'paket': 'testaufgaben-1', 'hinweis': 'Stufe 1 – VORSCHLAG, nichts eingespielt. Vier neue Test-Aufgaben ersetzen 1:1 die alten '
            '(Vorrat test, Stufe 3, Antwort Zahl). Kennnummern der alten aus BB4/BB5 (live gelesen), Gegenprobe mit kennnummern_lesen/.', 'aufgaben': out}


def md5(t):
    return hashlib.md5(t.encode('utf-8')).hexdigest()


def q(s):
    return 'null' if s is None else "'" + str(s).replace("'", "''") + "'"


def lese_abfragen(vs):
    """01: die vier alten Test-Aufgaben (Kennnummer, Stand, Verweise, Test-Aufgaben je Etappe); 02: die härtesten freigegebenen Übungen/Sicherungen je Etappe live."""
    z = []
    for v in vs['aufgaben']:
        er = v['ersetzt']
        z.append(f"('{v['kennung']}', {er['live']['id']}, {er['einheit_id']}, {q(er['lernkarte'])}, {q(er['antworttyp_alt'])}, '{md5(er['alter_fragetext'])}')")
    zeilen = ',\n'.join(z)
    a1 = f"""-- BBT1 (Testaufgaben), Lese-Abfrage 1 von 2: die vier alten Test-Aufgaben. NUR SELECT.
-- Je Zeile: kennnummer, gefunden (Inhalt = Repo: md5 Fragetext, Einheit, Lernkarte, Vorrat test, Antworttyp), freigegeben, tipp_leer, fehlbilder (Zahl),
-- vtest (Verweise in aufgabe_vtest: erwartet nur bei BBT1-01 die Zeile VT1B-170, aufgabe_id 52098, ersetzt_test = 16393), test_frei_etappe (freigegebene
-- Test-Aufgaben der Etappe; erwartet 1).
with p(bb, id, e, l, y, mt) as (values
{zeilen}
)
select p.bb, p.id as kennnummer, (a.id is not null and a.einheit_id = p.e and a.variante_gruppe = p.l and a.pool = 'test' and a.antworttyp = p.y
         and md5(a.frage->>'text') = p.mt) as gefunden, a.freigegeben, a.tipp is null as tipp_leer,
       (select count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = p.id) as fehlbilder,
       (select coalesce(string_agg(k.kennung || ':' || k.aufgabe_id || '->' || coalesce(k.ersetzt_test::text, '-'), ', '), '') from schule.aufgabe_vtest k
         where k.aufgabe_id = p.id or k.ersetzt_test = p.id) as vtest,
       (select count(*) from schule.aufgabe x where x.einheit_id = p.e and x.variante_gruppe = p.l and x.pool = 'test' and x.freigegeben) as test_frei_etappe
  from p left join schule.aufgabe a on a.id = p.id order by p.bb;
"""
    a2 = """-- BBT1 (Testaufgaben), Lese-Abfrage 2 von 2: zum Vergleich die freigegebenen Übungs- und Sicherungsaufgaben der Stufe 3 (und alle mit Typ) der vier
-- Etappen, die NICHT im Repo stehen (Hash nicht in der Liste der Repo-Fassungen ist hier nicht prüfbar – darum: alle mit Stufe 3), dazu die drei von der
-- Gegenprüfung genannten ids 33794, 33809, 16574. NUR SELECT. Je Zeile: id, Einheit, Lernkarte, Vorrat, Stufe, Typ, Antworttyp, Fragetext (gekürzt auf 200).
select a.id, a.einheit_id, a.variante_gruppe, a.pool, a.stufe, a.typ, a.antworttyp, left(a.frage->>'text', 200) as text
  from schule.aufgabe a
 where a.freigegeben and ((a.einheit_id, a.variante_gruppe) in ((27, 'umdrehen'), (28, 'netz'), (29, 'umfang'), (29, 'flaeche'))
       and a.pool in ('uebung', 'sicherung') and a.stufe = 3 or a.id in (33794, 33809, 16574))
 order by a.einheit_id, a.variante_gruppe, a.pool, a.id;
"""
    return [('01.sql', a1), ('02.sql', a2)]


def blind(vs, ordner):
    ordner = Path(ordner); ordner.mkdir(parents=True, exist_ok=True)
    auf, soll, erk = [], {}, {}
    nur = sys.argv[sys.argv.index('--nur') + 1].split(',') if '--nur' in sys.argv else None
    for v in vs['aufgaben']:
        if nur and v['kennung'] not in nur: continue
        a, th = v['aufgabe'], v['thema']
        d = json.loads((WURZEL / f'inhalte/themen/{th}.json').read_text(encoding='utf-8'))
        et = next(e for e in d['inhalt']['etappen'] if e.get('lernziel') == v['lernkarte'])
        alle = [x for x in d['aufgaben'] if x['l'] == v['lernkarte'] and x['p'] in ('uebung', 'sicherung')]
        auf.append({'kennung': v['kennung'], 'rolle': 'Test', 'thema': th, 'klasse': d.get('klasse'), 'etappe': v['lernkarte'], 'etappe_titel': et.get('titel'),
                    'antwortform': 'zahl', 'fragetext': a['f']['text'], 'feld': {'art': 'zahl', 'einheit': a['o'].get('einheit')},
                    'uebungen_der_etappe': [{'stufe': x['s'], 'text': x['f']['text']} for x in sorted(alle, key=lambda x: -x['s'])]})
        soll[v['kennung']] = {'wert': a['o']['wert'], 'einheit': a['o'].get('einheit'), 'toleranz': a['o'].get('toleranz')}
        erk.setdefault(th, {'ziel': d['inhalt'].get('ziel'), 'merke': d['inhalt'].get('merke'), 'etappen': [
            {k: e.get(k) for k in ('lernziel', 'titel', 'einstieg', 'regel', 'fehler', 'woerter')} | {'schritte': [s.get('text') if isinstance(s, dict) else s for s in e.get('schritte') or []]}
            for e in d['inhalt']['etappen']]})
    hinweis = ('Blindlösung BBT1 – Auftrag „Einordnung in die Etappe“: vier neue Test-Aufgaben (ohne Lösung und Lösungsweg). Je Aufgabe: (1) lösen (bei '
               'Kreis-Aufgaben mit π-Taste UND mit 3,14), (2) ist sie mit der Karte der Etappe und den früheren Etappen des Themas lösbar – oder braucht sie '
               'etwas, das erst später kommt?, (3) Einordnung gegen „uebungen_der_etappe“ (aus dem Repo): gehört sie zu den anspruchsvollsten? Welche zwei '
               'Übungen sind am schwersten, ist die Test-Aufgabe mindestens so schwer?, (4) ratbar ja/nein, zweite Lesart, unbekannte Wörter.')
    (ordner / 'blind.json').write_text(json.dumps({'hinweis': hinweis, 'aufgaben': auf, 'erklaerungen': erk}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    (ordner / 'soll.json').write_text(json.dumps({'hinweis': 'NICHT an den Leser geben.', 'soll': soll}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(auf)} Aufgaben -> {ordner}/blind.json, soll.json')


def main():
    fehler = pruefen()
    if fehler:
        print('\n'.join(fehler)); sys.exit(1)
    vs = vorschlag()
    dateien = [(HIER / 'vorschlag.json', json.dumps(vs, ensure_ascii=False, indent=1) + '\n')] + [(HIER / 'kennnummern_lesen' / n, t) for n, t in lese_abfragen(vs)]
    if '--pruefen' in sys.argv:
        alt = [p.name for p, t in dateien if not p.exists() or p.read_text(encoding='utf-8') != t]
        if alt: print('nicht auf dem Stand:', ', '.join(alt)); sys.exit(1)
    else:
        for p, t in dateien:
            p.parent.mkdir(exist_ok=True); p.write_text(t, encoding='utf-8')
    if '--blind' in sys.argv: blind(vs, sys.argv[sys.argv.index('--blind') + 1])
    for p, t in dateien[1:]: print(f'{p.relative_to(WURZEL)}  {len(t.encode("utf-8"))} B  md5 {md5(t)}')
    print(f'{len(vs["aufgaben"])} Test-Aufgaben geprüft (Lösung nachgerechnet, π-Wege in der Toleranz, Fehlbilder außerhalb, Text neu im Bestand): OK')


if __name__ == '__main__':
    main()
