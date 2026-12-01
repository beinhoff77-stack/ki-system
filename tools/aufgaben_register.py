#!/usr/bin/env python3
"""Aufgaben-Register: eine Zeile je Aufgabe aus den Inhaltsdateien (Grundlage der Aufgabenprüfung, Werkstatt 1295/1297).

Aufruf:  python3 -I tools/aufgaben_register.py                      -> Übersicht (Zahlen je Quelle), schreibt nichts
         python3 -I tools/aufgaben_register.py --schreiben          -> erzeugt inhalte/aufgabenpruefung/erzeugt/register.jsonl und register.csv
                                                                       (nicht im Repo, .gitignore) und die Zusammenfassung je Thema
                                                                       inhalte/aufgabenpruefung/register-themen.json (im Repo)
         python3 -I tools/aufgaben_register.py --pruefen-zusammenfassung -> Rückgabe 1, wenn register-themen.json nicht dem Stand der Dateien entspricht
         python3 -I tools/aufgaben_register.py --abgleich DB.csv    -> vergleicht die Ausgabe von Abfrage 2 aus tools/aufgaben_register_abgleich.sql
                                                                       (CSV mit Kopfzeile: thema,id,pool,lernziel,reihenfolge,freigegeben,h) mit dem Register
         python3 -I tools/aufgaben_register.py --abgleich-themen DB.csv -> vergleicht die Ausgabe von Abfrage 1 (je Thema Zahl und Hash-Summe)
         python3 -I tools/aufgaben_register.py --export  < AUSWAHL.json  -> Aufgaben in der Form, die die App vom Server bekommt (ohne Lösung), für
                                                                       tools/kinderansicht.cjs; AUSWAHL: {"schluessel": [...]} oder {"thema", "lernziel",
                                                                       "quelle", "pool", "je_vorlage": true, "grenze": n}
         python3 -I tools/aufgaben_register.py --soll-blatt BLIND.jsonl -> zweiter Schritt der Blindlösung: je Zeile der Kinderansicht Soll, Tipp,
                                                                       Lösungsweg, Rechnung, Grafikwerte, Hash (JSONL nach stdout)
         python3 -I tools/aufgaben_register.py --hashdatei            -> inhalte/aufgabenpruefung/register-hashes.txt für den Abgleich im Server
                                                                       (tools/aufgaben_register_abgleich_server.sql); --pruefen-hashdatei: aktuell?
         python3 -I tools/aufgaben_register.py --server-ergebnis DATEI -> Ergebniszeile des Server-Abgleichs als Tabellen
         python3 -I tools/aufgaben_register.py --eintragen SCHLÜSSEL PRÜFART ERGEBNIS [--schwere kritisch|normal] [--bestaetigt]
                                               [--pruefer NAME] [--beleg TEXT] [--datum JJJJ-MM-TT]
         python3 -I tools/aufgaben_register.py --lesungen-importieren -> übernimmt inhalte/aufgabenpruefung/lesung/*.json als Prüfart
                                               kinderansicht (idempotent: Schlüssel + Quelle + Hash); Hash = Inhalt im Stand der Lesung
                                               (stand_commit); Geschwister mit abdeckung „vorlage“ (vorlage_von), gelesene mit „einzeln“;
                                               ok -> ok, grenzfall / mangel -> mangel (normal), mangel + kritisch -> fehler (kritisch,
                                               bestaetigt false); Etappe/Pool, die nicht zum Register passen, werden nicht übernommen und gemeldet
                                                                    -> hängt eine Zeile an den Prüfstand an (Hash = aktueller Register-Hash)

Prüfstand inhalte/aufgabenpruefung/pruefstand.jsonl (im Repo, nur anhängen, nie umschreiben): eine Zeile je Prüfung einer Aufgabe
  {"schluessel", "pruefart", "datum", "ergebnis", "hash", "pruefer", "schwere", "bestaetigt", "beleg"}
  pruefart: technik | kinderansicht (Verständlichkeit an der Kinderansicht) | blindloesung | gegenpruefung
  ergebnis: ok | mangel (Lesefall, nicht kritisch) | fehler | behoben (schließt einen Fehler dieser Aufgabe)
  schwere: kritisch | normal (nur bei mangel/fehler); bestaetigt: true, wenn der Nutzer oder die Gegenprüfung den Fehler bestätigt hat.
  Zusatzfelder (Import der Lesungen): abdeckung einzeln | vorlage (über die gelesene Vorlage abgedeckt), vorlage_von, quelle, stand_commit,
  lesung_ergebnis, kategorie.
  Eine Prüfung gilt nur für den Inhalt mit diesem Hash: ändert sich die Aufgabe, ist sie für diese Prüfart wieder ungeprüft.

Erfasste Quellen (Feld „quelle“):
  thema        inhalte/themen/*.json                         Bestand (tools/inhalt_sql.py), Schlüssel T:<thema>#<Index in aufgaben[], 0-basiert>
  rollend      inhalte/mathe-profi/rollend-*/*.json           Vorrats-Runden (tools/rollend_sql.py), Schlüssel R:<Kennung>
  fachwoerter  inhalte/mathe-profi/fachwoerter/*.json         Vorrat Fachwörter (wie rollend, von tools/vorrat_pruefen.py gelesen), Schlüssel R:<Kennung>
  vtest        inhalte/mathe-profi/vtest-*/*.json (nur die oberste Ebene je Runde; tools/vtest_sql.py), Schlüssel V:<Kennung>
  berichtigung inhalte/mathe-profi/bestand-berichtigung-{1,2,3}/vorschlag.json (tools/bestand_berichtigung*_sql.py), Schlüssel B:<BB-Kennung>;
               der Vorgänger bekommt freigabe „nein_ersetzt“ und ersetzt_durch = B:…
  expedition   inhalte/expeditionen/*.json (schule.expedition_importieren), Schlüssel X:<Expedition>:<Teil k>
Nicht erfasst (keine einspielbaren Aufgaben oder ausdrücklich beiseitegelegt): vtest-*/vorrat-folgerunde/ (in den Vorrat gelegt, in keinem Paket),
  vtest-1a/auswahl-welle2/ (Auswahl, keine Aufgaben), mathe-profi/schritt1/*.neu.json (Entwurf „nichts eingespielt“, Texte in keinem Paket),
  mathe-profi/aufgaben-auftrag{1,2,3}.json (Entwürfe mit Antwortformen, die die App nicht hat), berichtigung-einkleidung/ (Befund, Textersetzungen
  ohne eigene Aufgabenzeile), generatoren/, pruefmaterial/, papier-test-1/, diagnose-1/ (HTML-Blätter).

Versions-Hash „h“ (gleich dem Hash in tools/aufgaben_register_abgleich.sql):
  md5( J(f) ␟ J(a) ␟ J(o) ␟ h ␟ w )   mit ␟ = Zeichen U+001F, UTF-8
  f = Frage-Objekt (Text, Schablone, Hinweis, Grafik, Felder …) = Spalte frage; a = Optionen = Spalte antworten; o = Lösung (wert/index/werte, einheit,
  toleranz) = Spalte loesung; h = Tipp = Spalte tipp; w = Lösungsweg = Spalte loesungsweg. Fehlt ein Feld (oder ist es null): leere Zeichenkette.
  J(x) = die Textform, die Postgres für jsonb ausgibt (x::text): Objekt-Schlüssel nach Länge in Bytes, dann bytweise sortiert; Trenner „, “ und „: “;
  Zeichenketten in "…" mit Escapes nur für " \\ \\b \\f \\n \\r \\t und \\u00XX (< U+0020), alles andere wörtlich (keine \\u-Escapes für Umlaute);
  Zahlen wie numeric (ganze Zahlen wie geschrieben; Kommazahlen als Dezimaldarstellung ohne Exponent, z. B. 1e-05 -> 0.00001); true/false/null.
Vorlage (Gerüst): Text | Optionen (mit „ / “ verbunden) | Schablone, jede Ziffernfolge durch # ersetzt (wie die Lesprüfungen Bestand 2); „vorlage“ = die
  ersten 12 Hex-Zeichen von md5(Gerüst).
"""
import csv
import glob
import hashlib
import io
import json
import re
import sys
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
AUS = WURZEL / 'inhalte/aufgabenpruefung/erzeugt'
ZUSAMMENFASSUNG = WURZEL / 'inhalte/aufgabenpruefung/register-themen.json'
PRUEFSTAND = WURZEL / 'inhalte/aufgabenpruefung/pruefstand.jsonl'
PRUEFARTEN = ('technik', 'kinderansicht', 'blindloesung', 'gegenpruefung')
ERGEBNISSE = ('ok', 'mangel', 'fehler', 'behoben')
TRENNER = '\x1f'
FORM = {'Lückenweg': 'lueckenweg', 'Fehler-Detektiv (einfache Form)': 'fehler_detektiv', 'Verfahren wählen (einfache Form)': 'verfahren_waehlen',
        'Fehler-Detektiv': 'fehler_detektiv', 'Verfahren wählen': 'verfahren_waehlen', 'Zwei Wege vergleichen': 'zwei_wege', 'Umkehren': 'umkehren',
        'Brücke': 'bruecke', 'Anwenden': 'anwenden', 'Viele richtige Antworten (bedingung)': 'viele_antworten'}   # wie tools/rollend_sql.py
SPALTEN = ('schluessel', 'quelle', 'datei', 'index', 'kennung', 'thema', 'thema_id', 'lernziel', 'teilfaehigkeit', 'pool', 'reihenfolge', 'stufe', 'typ',
           'form', 'antwortform', 'vorlage', 'hash', 'freigabe', 'zaehlt', 'schema', 'ersetzt_test', 'ersetzt', 'ersetzt_durch', 'klasse',
           'grafik', 'tipp', 'hinweis', 'schablone')


# ---------- jsonb-Textform (Postgres) ----------
def _jstr(s):
    out = ['"']
    for ch in s:
        o = ord(ch)
        if ch == '"': out.append('\\"')
        elif ch == '\\': out.append('\\\\')
        elif ch == '\b': out.append('\\b')
        elif ch == '\f': out.append('\\f')
        elif ch == '\n': out.append('\\n')
        elif ch == '\r': out.append('\\r')
        elif ch == '\t': out.append('\\t')
        elif o < 0x20: out.append('\\u%04x' % o)
        else: out.append(ch)
    out.append('"')
    return ''.join(out)


def _jzahl(x):
    if isinstance(x, bool): return 'true' if x else 'false'
    if isinstance(x, int): return str(x)
    d = Decimal(repr(x))            # dieselbe Zeichenkette, die json.dumps an die Datenbank schickt
    t = format(d, 'f')
    return t.lstrip('-') if d.is_zero() else t     # numeric kennt keine negative Null: -0.0 -> 0.0


def jsonb_text(v):
    """Textform wie Postgres sie für jsonb ausgibt (v::text)."""
    if v is None: return 'null'
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, (int, float)): return _jzahl(v)
    if isinstance(v, str): return _jstr(v)
    if isinstance(v, list): return '[' + ', '.join(jsonb_text(x) for x in v) + ']'
    if isinstance(v, dict):
        ks = sorted(v, key=lambda k: (len(k.encode('utf-8')), k.encode('utf-8')))
        return '{' + ', '.join(_jstr(k) + ': ' + jsonb_text(v[k]) for k in ks) + '}'
    raise TypeError(type(v))


def inhalt_hash(a):
    """Versions-Hash einer Aufgabe im Bordkarten-Format (Felder f, a, o, h, w)."""
    teile = [jsonb_text(a['f']) if a.get('f') is not None else '', jsonb_text(a['a']) if a.get('a') is not None else '',
             jsonb_text(a['o']) if a.get('o') is not None else '', a.get('h') or '', a.get('w') or '']
    return hashlib.md5(TRENNER.join(teile).encode('utf-8')).hexdigest()


def _flach(x):
    if isinstance(x, str): return x
    if isinstance(x, list): return ' / '.join(_flach(i) for i in x)
    if isinstance(x, dict): return '{' + ', '.join(f'{k}:{_flach(v)}' for k, v in x.items()) + '}'
    return '' if x is None else str(x)


def geruest(a):
    f = a.get('f') or {}
    return re.sub(r'\d+', '#', str(f.get('text', '')) + '|' + _flach(a.get('a', '')) + '|' + _flach(f.get('schablone', '')))


def frage_hash(a):
    """Hash der Erkennung, mit der schule.einheit_abgleichen/aufgaben_einfuegen eine Aufgabe wiederfinden: md5(frage::text ␟ antworten::text)."""
    return hashlib.md5((jsonb_text(a['f']) if a.get('f') is not None else '').encode('utf-8') + TRENNER.encode() +
                       (jsonb_text(a['a']) if a.get('a') is not None else '').encode('utf-8')).hexdigest()


def vorlage(a):
    return hashlib.md5(geruest(a).encode('utf-8')).hexdigest()[:12]


def summe(hashes):
    """Hash-Summe einer Menge von Aufgaben: md5 der sortierten Einzel-Hashes, mit „,“ verbunden (SQL: string_agg(h, ',' order by h))."""
    return hashlib.md5(','.join(sorted(hashes)).encode('utf-8')).hexdigest()


# ---------- Laden ----------
def _json(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def _rel(p):
    return str(Path(p).resolve().relative_to(WURZEL))


def themen_kopf():
    """thema_schluessel -> (thema_id, klasse) aus inhalte/themen."""
    out = {}
    for p in sorted(glob.glob(str(WURZEL / 'inhalte/themen/*.json'))):
        d = _json(p)
        out[d['thema_schluessel']] = (d.get('thema_id'), d.get('klasse') or {})
    return out


def _zeile(quelle, datei, index, kennung, thema, a, kopf, **extra):
    f = a.get('f') or {}
    tid, kl = kopf.get(re.sub(r'_teil\d+$', '', thema or ''), (None, {}))
    z = dict(schluessel=None, quelle=quelle, datei=datei, index=index, kennung=kennung, thema=thema, thema_id=tid, lernziel=a.get('l'),
             teilfaehigkeit=a.get('t'), pool=a.get('p'), reihenfolge=None, stufe=a.get('s'), typ=a.get('g'), form=None, antwortform=a.get('y'),
             vorlage=vorlage(a), hash=inhalt_hash(a), freigabe='ja', zaehlt=None, schema=None, ersetzt_test=None, ersetzt=None, ersetzt_durch=None,
             klasse=kl, grafik=(f.get('grafik') or {}).get('typ') if isinstance(f.get('grafik'), dict) else None,
             tipp=bool(a.get('h')), hinweis=bool(f.get('hinweis')), schablone=f.get('schablone'))
    z.update(extra)
    return z


def lade(mit_aufgabe=False):
    """Liefert die Registerzeilen (Liste von dict). mit_aufgabe=True: zusätzlich Feld „_a“ = die Aufgabe im Bordkarten-Format."""
    kopf = themen_kopf()
    zeilen = []

    def neu(z, a):
        z['_f'] = a.get('f')
        if mit_aufgabe: z['_a'] = a
        zeilen.append(z)

    # Themen
    for p in sorted(glob.glob(str(WURZEL / 'inhalte/themen/*.json'))):
        d = _json(p); th = d['thema_schluessel']
        n = {'uebung': 0, 'test': 100, 'korrektur': 200, 'sicherung': 300}          # wie tools/inhalt_sql.py
        for i, a in enumerate(d['aufgaben']):
            r = None
            if a.get('p') in n: n[a['p']] += 1; r = n[a['p']]
            neu(_zeile('thema', _rel(p), i, None, th, a, kopf, schluessel=f'T:{th}#{i}', reihenfolge=r), a)
    # Vorrats-Runden und Fachwörter
    for quelle, muster in (('rollend', 'inhalte/mathe-profi/rollend-*/*.json'), ('fachwoerter', 'inhalte/mathe-profi/fachwoerter/*.json')):
        for p in sorted(glob.glob(str(WURZEL / muster))):
            d = _json(p)
            for i, e in enumerate(d.get('aufgaben') or []):
                a = e['aufgabe']
                form = e.get('form') or FORM.get(e.get('typ'))
                neu(_zeile(quelle, _rel(p), i, e['kennung'], e.get('thema') or d.get('thema'), a, kopf, schluessel=f'R:{e["kennung"]}', form=form,
                           zaehlt=e.get('zaehlt')), a)
    # Verstehen in Tests (nur oberste Ebene der Runden-Ordner)
    for p in sorted(glob.glob(str(WURZEL / 'inhalte/mathe-profi/vtest-*/*.json'))):
        d = _json(p)
        for i, e in enumerate(d.get('aufgaben') or []):
            a = e['aufgabe']
            pool = e.get('pool') or a.get('p')
            neu(_zeile('vtest', _rel(p), i, e['kennung'], e.get('thema'), a, kopf, schluessel=f'V:{e["kennung"]}', pool=pool, form=e.get('form'),
                       zaehlt=e.get('zaehlt'), schema=e.get('schema'), ersetzt_test=bool(e.get('ersetzt_test')) or None,
                       freigabe='verstehensmodus'), a)
    # Bestands-Berichtigungen
    nach_datei = defaultdict(dict)
    for z in zeilen:
        nach_datei[z['datei']][z['index']] = z
    nach_kennung = {z['kennung']: z for z in zeilen if z['kennung']}
    for k in (1, 2, 3):
        p = WURZEL / f'inhalte/mathe-profi/bestand-berichtigung-{k}/vorschlag.json'
        if not p.exists(): continue
        d = _json(p)
        abb = {}
        pa = p.parent / 'abbildung.json'
        if pa.exists(): abb = {x['bb']: x for x in _json(pa).get('aufgaben', [])}
        for i, e in enumerate(d.get('aufgaben') or []):
            a = e['aufgabe']; alt = e.get('ersetzt') or {}
            vor = None
            if alt.get('kennung'): vor = nach_kennung.get(alt['kennung'])
            elif alt.get('datei'):
                kand = nach_datei.get(alt['datei'], {})
                vor = kand.get(alt.get('index_in_datei'))
                soll_f = alt.get('alte_frage_json')
                if soll_f is not None and (vor is None or vor['_f'] != soll_f):   # Stelle verschoben: über die alte Frage suchen
                    treffer = [x for x in kand.values() if x['_f'] == soll_f and x['lernziel'] == e.get('lernkarte')]
                    vor = treffer[0] if len(treffer) == 1 else None
            schl = f'B:{e["kennung"]}'
            z = _zeile('berichtigung', _rel(p), i, (abb.get(e['kennung']) or {}).get('kennung_neu') or e['kennung'], e.get('thema'), a, kopf,
                       schluessel=schl, zaehlt=e.get('zaehlt'), form=e.get('form'), ersetzt=vor['schluessel'] if vor else f'?{alt.get("kennung") or alt.get("datei")}#{alt.get("index_in_datei")}',
                       reihenfolge=(abb.get(e['kennung']) or {}).get('platz_neu'))
            if vor:
                vor['freigabe'] = 'nein_ersetzt'; vor['ersetzt_durch'] = schl
            neu(z, a)
    # Expeditionen
    for p in sorted(glob.glob(str(WURZEL / 'inhalte/expeditionen/*.json'))):
        d = _json(p)
        for i, t in enumerate(d.get('teile') or []):
            b = t.get('bezug') or {}
            a = {**t, 'l': b.get('lernziel'), 'p': 'expedition'}
            z = _zeile('expedition', _rel(p), i, t.get('k'), b.get('thema_schluessel'), a, kopf, schluessel=f'X:{d["schluessel"]}:{t.get("k")}',
                       klasse=d.get('klasse') or {}, pool='expedition')
            neu(z, a)
    doppelt = [k for k, n in Counter(z['schluessel'] for z in zeilen).items() if n > 1]
    if doppelt: raise SystemExit(f'Schlüssel doppelt: {doppelt[:10]}')
    return zeilen


# ---------- Ausgaben ----------
def gruppe(z):
    """Gruppe für die Zusammenfassung und den Abgleich: Thema (Bestand, Vorrat, Berichtigung) oder expedition:<Schlüssel>.
    Teil-Themen (…_teil2, TL-S) zählen beim Stammthema – wie die Abgleich-Abfragen (thema.teil_stamm)."""
    if z['quelle'] == 'expedition': return 'expedition:' + z['schluessel'].split(':')[1]
    return re.sub(r'_teil\d+$', '', z['thema'] or '?')


def zusammenfassung(zeilen):
    je = defaultdict(list)
    for z in zeilen: je[gruppe(z)].append(z)
    out = {}
    for g in sorted(je):
        zs = je[g]
        out[g] = {
            'anzahl': len(zs),
            'je_quelle': dict(sorted(Counter(z['quelle'] for z in zs).items())),
            'je_pool': dict(sorted(Counter(z['pool'] for z in zs).items())),
            'je_freigabe': dict(sorted(Counter(z['freigabe'] for z in zs).items())),
            'hash_summe': summe(z['hash'] for z in zs),
            'hash_summe_je_quelle': {q: summe(z['hash'] for z in zs if z['quelle'] == q) for q in sorted({z['quelle'] for z in zs})},
        }
    return {'hinweis': 'Erzeugt von tools/aufgaben_register.py --schreiben. Hash-Summe = md5 der sortierten Einzel-Hashes, mit Komma verbunden '
                       '(Normalform siehe Kopf von tools/aufgaben_register.py und tools/aufgaben_register_abgleich.sql).',
            'gesamt': len(zeilen), 'je_quelle': dict(sorted(Counter(z['quelle'] for z in zeilen).items())), 'themen': out}


def csv_text(zeilen):
    s = io.StringIO()
    w = csv.writer(s, lineterminator='\n')
    w.writerow(SPALTEN)
    for z in zeilen:
        w.writerow(['' if z[k] is None else (';'.join(f'{a}={b}' for a, b in z[k].items()) if isinstance(z[k], dict) else z[k]) for k in SPALTEN])
    return s.getvalue()


def schreiben(zeilen):
    AUS.mkdir(parents=True, exist_ok=True)
    (AUS / 'register.jsonl').write_text(''.join(json.dumps({k: z[k] for k in SPALTEN}, ensure_ascii=False) + '\n' for z in zeilen), encoding='utf-8')
    (AUS / 'register.csv').write_text(csv_text(zeilen), encoding='utf-8')
    ZUSAMMENFASSUNG.write_text(json.dumps(zusammenfassung(zeilen), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


KURZ = {'t': 'thema', 'n': 'anzahl', 'f': 'anzahl_frei', 's': 'hash_summe', 'i': 'id', 'p': 'pool', 'l': 'lernziel', 'r': 'reihenfolge', 'h': 'h'}


def lies_csv(pfad):
    """Ergebnis einer Abgleich-Abfrage: CSV mit Kopfzeile (aufgaben_register_abgleich.sql) oder JSON-Zeilen (aufgaben_register_abgleich_kurz.sql;
    je Zeile {"t": …} oder {"z": {"t": …}}). Kurze Schlüssel werden auf die langen abgebildet, „x:“ auf „expedition:“."""
    text = Path(pfad).read_text(encoding='utf-8-sig')
    if not text.lstrip().startswith('{'): return list(csv.DictReader(io.StringIO(text)))
    out = []
    for t in text.splitlines():
        t = t.strip().rstrip(',')
        if not t: continue
        r = json.loads(t)
        if isinstance(r.get('z'), (dict, str)): r = r['z'] if isinstance(r['z'], dict) else json.loads(r['z'])
        r = {KURZ.get(k, k): v for k, v in r.items()}
        if str(r.get('thema', '')).startswith('x:'): r['thema'] = 'expedition:' + r['thema'][2:]
        out.append(r)
    return out


def abgleich(zeilen, db):
    """db: Zeilen aus Abfrage 2 (thema, id, pool, lernziel, reihenfolge, freigegeben, h). Ordnet über (Gruppe, Hash) zu."""
    n = min((len(r['h']) for r in db), default=32)          # gekürzte Hashes (Abfrage 2 kurz: 12 Zeichen) über den Anfang vergleichen
    themen = {r['thema'] for r in db}                         # nur die Themen, die im Ergebnis vorkommen (seitenweiser Abgleich)
    reg = defaultdict(list)
    for z in zeilen:
        if gruppe(z) in themen: reg[(gruppe(z), z['hash'][:n])].append(z)
    dbg = defaultdict(list)
    for r in db: dbg[(r['thema'], r['h'][:n])].append(r)
    nur_reg, nur_db, beide = [], [], 0
    for k in set(reg) | set(dbg):
        a, b = reg.get(k, []), dbg.get(k, [])
        m = min(len(a), len(b)); beide += m
        nur_reg += a[m:]; nur_db += b[m:]
    return beide, nur_reg, nur_db


def pruefstand_lesen(pfad=None):
    pfad = Path(pfad or PRUEFSTAND)
    if not pfad.exists(): return []
    out = []
    for n, t in enumerate(pfad.read_text(encoding='utf-8').splitlines(), 1):
        if not t.strip(): continue
        e = json.loads(t)
        if e.get('pruefart') not in PRUEFARTEN or e.get('ergebnis') not in ERGEBNISSE or not e.get('schluessel') or not e.get('hash'):
            raise SystemExit(f'{pfad}: Zeile {n} ungültig: {t[:120]}')
        out.append(e)
    return out


LESUNG = WURZEL / 'inhalte/aufgabenpruefung/lesung'
LESUNG_ERGEBNIS = {   # Lesung -> Prüfstand (ergebnis, schwere); „kritisch“ der Lesung ist das Urteil des Lesers, nicht bestätigt
    ('ok', False): ('ok', None), ('grenzfall', False): ('mangel', 'normal'), ('mangel', False): ('mangel', 'normal'), ('mangel', True): ('fehler', 'kritisch'),
    ('grenzfall', True): ('fehler', 'kritisch')}


def _datei_bei(commit, datei, cache={}):
    k = (commit, datei)
    if k not in cache:
        import subprocess
        p = subprocess.run(['git', '-C', str(WURZEL), 'show', f'{commit}:{datei}'], capture_output=True, text=True)
        cache[k] = json.loads(p.stdout) if p.returncode == 0 else None
    return cache[k]


def hash_bei(z, commit):
    """Versions-Hash der Aufgabe z im Stand commit (None, wenn sie dort nicht sicher zu finden ist)."""
    d = _datei_bei(commit, z['datei'])
    if d is None: return None
    if z['quelle'] == 'thema':
        au = d.get('aufgaben') or []
        return inhalt_hash(au[z['index']]) if z['index'] < len(au) else None
    if z['quelle'] == 'expedition':
        t = [x for x in d.get('teile') or [] if x.get('k') == z['kennung']]
        return inhalt_hash(t[0]) if len(t) == 1 else None
    kenn = z['schluessel'].split(':', 1)[1]
    t = [x for x in d.get('aufgaben') or [] if x.get('kennung') == kenn]
    return inhalt_hash(t[0]['aufgabe']) if len(t) == 1 else None


def _normtext(x):
    return re.sub(r'\s+', ' ', json.dumps(x, ensure_ascii=False).replace('\\"', '"')).replace('−', '-').lower()


def zitat_pruefen(z, beleg, je_datei):
    """Zitate „…“ (ab 8 Zeichen, ohne […]) im Beleg müssen in Text, Optionen, Schablone, Hinweis, Tipp oder Lösungsweg der Aufgabe stehen.
    Fehlt eins, nennt die Meldung Nachbaraufgaben (±3 in derselben Datei), in denen es steht."""
    if '_a' not in z: return None
    a = z['_a']; hier = _normtext([a.get('f'), a.get('a'), a.get('h'), a.get('w')])
    fehlt = []
    for q in re.findall(r'„([^“]{8,})“', beleg):
        if '[' in q or '…' in q: continue
        qn = re.sub(r'\s+', ' ', q).replace('−', '-').lower().strip(' .')
        if qn not in hier:
            nb = [x['schluessel'] for i in range(z['index'] - 3, z['index'] + 4) if i != z['index'] and (x := je_datei[z['datei']].get(i))
                  and qn in _normtext([x['_a'].get('f'), x['_a'].get('a'), x['_a'].get('h'), x['_a'].get('w')])]
            fehlt.append(f'„{q[:50]}“' + (f' steht in {", ".join(nb)}' if nb else ' nicht gefunden'))
    return '; '.join(fehlt) or None


def lesungen_importieren(zeilen, ordner=None, pfad=None):
    """Übernimmt inhalte/aufgabenpruefung/lesung/*.json als Prüfart kinderansicht (idempotent). -> (neue Einträge, Bericht)"""
    nach = {z['schluessel']: z for z in zeilen}
    vorhanden = {(e['schluessel'], e.get('quelle'), e['hash']) for e in pruefstand_lesen(pfad)}
    zeilen_je_datei = defaultdict(dict)
    for z in zeilen:
        if '_a' in z: zeilen_je_datei[z['datei']][z['index']] = z
    neu, bericht = [], defaultdict(list)
    for p in sorted(Path(ordner or LESUNG).glob('*.json')):
        d = json.loads(p.read_text(encoding='utf-8'))
        quelle = 'lesung/' + p.name
        einzeln = {e['schluessel'] for e in d['eintraege']}
        for e in d['eintraege']:
            erg = LESUNG_ERGEBNIS.get((e.get('ergebnis'), bool(e.get('kritisch'))))
            if erg is None: bericht['unbekanntes Ergebnis'].append(f'{p.name}: {e.get("schluessel")} {e.get("ergebnis")}'); continue
            for schl, abd in [(e['schluessel'], 'einzeln')] + [(g, 'vorlage') for g in e.get('geschwister') or []]:
                z = nach.get(schl)
                if z is None: bericht['Schlüssel nicht im Register'].append(f'{p.name}: {schl}' + (f' (Geschwister von {e["schluessel"]})' if abd == 'vorlage' else '')); continue
                if abd == 'vorlage' and schl in einzeln: bericht['Geschwister auch einzeln gelesen (Einzeleintrag gilt)'].append(f'{p.name}: {schl}'); continue
                if z['lernziel'] != e.get('etappe') or (abd == 'einzeln' and z['pool'] != e.get('pool')):   # Geschwister dürfen in anderen Pools stehen
                    bericht['Etappe/Pool passt nicht zum Register (nicht übernommen)'].append(
                        f'{p.name}: {schl} Lesung {e.get("etappe")}/{e.get("pool")}, Register {z["lernziel"]}/{z["pool"]}' + (f' (Geschwister von {e["schluessel"]})' if abd == 'vorlage' else ''))
                    continue
                if abd == 'vorlage' and z['vorlage'] != nach[e['schluessel']]['vorlage']:
                    bericht['Geschwister mit anderer Vorlage (übernommen, bitte ansehen)'].append(f'{p.name}: {schl} ≠ Vorlage von {e["schluessel"]}')
                if abd == 'einzeln' and e.get('beleg'):
                    pruef = zitat_pruefen(z, e['beleg'], zeilen_je_datei)
                    if pruef: bericht['Zitat im Beleg nicht wörtlich in dieser Aufgabe (meist Umschreibung oder App-/Kartentext; „steht in …“ = möglicherweise verwechselt)'].append(f'{p.name}: {schl}: {pruef}')
                h = hash_bei(z, d['stand_commit'])
                if h is None: bericht['Stand der Lesung nicht auffindbar (aktueller Hash verwendet)'].append(f'{p.name}: {schl}'); h = z['hash']
                elif h != z['hash']: bericht['seit der Lesung geändert (gilt nicht für den aktuellen Inhalt)'].append(f'{p.name}: {schl}')
                if (schl, quelle, h) in vorhanden: continue
                vorhanden.add((schl, quelle, h))
                x = {'schluessel': schl, 'pruefart': 'kinderansicht', 'datum': d.get('gelesen_am'), 'ergebnis': erg[0], 'hash': h, 'pruefer': 'Lesung',
                     'schwere': erg[1], 'bestaetigt': False, 'beleg': e.get('beleg'), 'abdeckung': abd, 'quelle': quelle, 'stand_commit': d['stand_commit'],
                     'lesung_ergebnis': e.get('ergebnis'), 'kategorie': e.get('kategorie') or []}
                if abd == 'vorlage': x['vorlage_von'] = e['schluessel']
                neu.append(x)
    return neu, bericht


def eintrag(zeilen, schl, art, erg, schwere=None, bestaetigt=False, pruefer=None, beleg=None, datum=None):
    import datetime
    z = {x['schluessel']: x for x in zeilen}.get(schl)
    if z is None: raise SystemExit(f'Schlüssel {schl} steht nicht im Register')
    if art not in PRUEFARTEN or erg not in ERGEBNISSE: raise SystemExit(f'Prüfart {PRUEFARTEN}, Ergebnis {ERGEBNISSE}')
    if schwere not in (None, 'kritisch', 'normal'): raise SystemExit('schwere: kritisch oder normal')
    return {'schluessel': schl, 'pruefart': art, 'datum': datum or datetime.date.today().isoformat(), 'ergebnis': erg, 'hash': z['hash'],
            'pruefer': pruefer, 'schwere': schwere, 'bestaetigt': bool(bestaetigt), 'beleg': beleg}


def anzeige_zeile(z):
    """Die Aufgabe so, wie die App sie vom Server bekommt (schule.aufgabe_anzeige): ohne Lösung und Lösungsweg; Tipp nur in Übung/Bonus/Expedition."""
    a = z['_a']
    r = {'id': z['index'] + 1, 'lernziel': a.get('l'), 'stufe': a.get('s'), 'antworttyp': a.get('y'), 'frage': a.get('f'), 'antworten': a.get('a'),
         'einheit': (a.get('o') or {}).get('einheit'), 'tipp': a.get('h') if z['pool'] in ('uebung', 'bonus', 'expedition') else None,
         'typ': a.get('g'), 'bonus': True if z['pool'] == 'bonus' else None}
    return {k: v for k, v in r.items() if v is not None}


def auswahl(zeilen, spec):
    """spec: {schluessel: [...]} oder {thema, lernziel, quelle, pool, je_vorlage, grenze}."""
    if spec.get('schluessel'):
        nach = {z['schluessel']: z for z in zeilen}
        fehlt = [k for k in spec['schluessel'] if k not in nach]
        if fehlt: raise SystemExit(f'nicht im Register: {fehlt[:10]}')
        return [nach[k] for k in spec['schluessel']]
    out, vorl = [], set()
    for z in zeilen:
        if any(spec.get(k) and z[k] != spec[k] for k in ('thema', 'lernziel', 'quelle', 'pool')): continue
        if spec.get('je_vorlage'):
            if z['vorlage'] in vorl: continue
            vorl.add(z['vorlage'])
        out.append(z)
    return out[:spec['grenze']] if spec.get('grenze') else out


def soll_text(z):
    a = z['_a']; o, f, y = a.get('o') or {}, a.get('f') or {}, a.get('y')
    if y == 'auswahl':
        i = o.get('index'); opts = a.get('a') or []
        return f'[{i}] {opts[i]}' if isinstance(i, int) and 0 <= i < len(opts) else f'[{i}]'
    if y == 'luecken':
        st = str(f.get('schablone', '')).split('□'); w = o.get('werte') or []
        return ''.join(t + (str(w[i]) if i < len(w) else '') if i < len(st) - 1 else t for i, t in enumerate(st))
    if y == 'markierung': return f'Strich {o.get("index")}'
    if y == 'text': return o.get('text')
    if y == 'bedingung': return f'Bedingung (Beispiel {o.get("beispiel")})'
    return f'{o.get("wert")}{" " + o["einheit"] if o.get("einheit") else ""}{" (Toleranz " + str(o["toleranz"]) + ")" if o.get("toleranz") else ""}'


def soll_blatt(zeilen, blind_pfad):
    """Zweiter Schritt der Blindlösung: zu jeder Zeile der Blind-Datei Soll, Tipp, Lösungsweg, Grafikwerte und Hash."""
    nach = {z['schluessel']: z for z in zeilen}
    out = []
    for t in Path(blind_pfad).read_text(encoding='utf-8').splitlines():
        if not t.strip(): continue
        b = json.loads(t); z = nach.get(b['schluessel'])
        if z is None: out.append({'schluessel': b['schluessel'], 'fehlt': 'nicht mehr im Register'}); continue
        a = z['_a']
        out.append({'nr': b.get('nr'), 'schluessel': z['schluessel'], 'hash': z['hash'], 'hash_bei_ansicht': b.get('hash'), 'soll': soll_text(z),
                    'loesung': a.get('o'), 'tipp': a.get('h'), 'loesungsweg': a.get('w'), 'rechnung': a.get('c'), 'grafik': (a.get('f') or {}).get('grafik'),
                    'schablone': (a.get('f') or {}).get('schablone'), 'hinweis_datei': (a.get('f') or {}).get('hinweis')})
    return out


HASHDATEI = WURZEL / 'inhalte/aufgabenpruefung/register-hashes.txt'
QUELLE_KURZ = {'thema': 't', 'rollend': 'r', 'fachwoerter': 'f', 'vtest': 'v', 'berichtigung': 'b', 'expedition': 'x'}


def hash_zeilen(zeilen):
    """register-hashes.txt: je Aufgabe <h 12>\\t<Gruppe>\\t<Quelle kurz>\\t<Frage-Hash 12>; Gruppe wie die Abgleich-Abfragen (Teil-Themen beim
    Stammthema, Expedition x:<Schlüssel>). Keine Inhalte, nur Hashes; sortiert (Gruppe, Hash)."""
    out = []
    for z in zeilen:
        g = gruppe(z)
        if g.startswith('expedition:'): g = 'x:' + g.split(':', 1)[1]
        if not re.fullmatch(r'[a-z0-9_.:-]+', g): raise SystemExit(f'Gruppenname nicht erlaubt: {g!r}')
        out.append(f'{z["hash"][:12]}\t{g}\t{QUELLE_KURZ[z["quelle"]]}\t{frage_hash(z["_a"])[:12]}')
    return '\n'.join(sorted(out, key=lambda t: (t.split('\t')[1], t))) + '\n'


def server_ergebnis(r):
    """Ergebniszeile von tools/aufgaben_register_abgleich_server.sql ({"j","q","g","a"} als Zeichenketten) -> Listen."""
    zahl = lambda x: int(x) if re.fullmatch(r'-?\d+', x) else (None if x == '' else x)
    j = {}
    for e in (r.get('j') or '').split():
        t, v = e.rsplit(':', 1); j[t] = [int(x) for x in v.split(',')]
    a = [[zahl(x) for x in e.split(',')] for e in (r.get('a') or '').split()]
    return {'j': j, 'q': (r.get('q') or '').split(), 'g': [int(x) for x in (r.get('g') or '').split(',') if x], 'a': a}


def main(argv):
    if '--server-ergebnis' in argv:
        t = Path(argv[argv.index('--server-ergebnis') + 1]).read_text(encoding='utf-8').strip()
        r = json.loads(t); r = r.get('z', r) if isinstance(r, dict) else r
        e = server_ergebnis(json.loads(r) if isinstance(r, str) else r)
        k = ('register', 'db', 'db_frei', 'gemeinsam', 'nur_db', 'nur_db_frei', 'nur_register')
        print('Summen: ' + ', '.join(f'{a} {b}' for a, b in zip(k, e['g'])))
        print(f'{len(e["q"])} Themen ohne Abweichung; {len(e["j"])} mit Abweichung (nach nur_db_frei):')
        print('| Thema | ' + ' | '.join(k) + ' |\n|---|' + '---|' * len(k))
        for t, v in sorted(e['j'].items(), key=lambda kv: -kv[1][5]): print(f'| {t} | ' + ' | '.join(map(str, v)) + ' |')
        print('\nnur_db_frei nach Einheit/Pool/Status/Platzband/k:\n| einheit_id | pool | status | platzband | Frage bekannt | n |\n|---|---|---|---|---|---|')
        for x in e['a']: print('| ' + ' | '.join('' if v is None else str(v) for v in x) + ' |')
        return 0
    zeilen = lade(mit_aufgabe=True)
    if '--hashdatei' in argv:
        HASHDATEI.write_text(hash_zeilen(zeilen), encoding='utf-8')
        print(f'{len(zeilen)} Zeilen -> {_rel(HASHDATEI)}, md5 {hashlib.md5(HASHDATEI.read_bytes()).hexdigest()}')
        return 0
    if '--pruefen-hashdatei' in argv:
        ok = HASHDATEI.exists() and HASHDATEI.read_text(encoding='utf-8') == hash_zeilen(zeilen)
        print('aktuell' if ok else 'VERALTET: python3 -I tools/aufgaben_register.py --hashdatei'); return 0 if ok else 1
    if '--export' in argv:          # für tools/kinderansicht.cjs: Auswahl als JSON auf stdin, Ausgabe JSON (ohne Lösung)
        spec = json.loads(sys.stdin.read() or '{}')
        print(json.dumps([{'schluessel': z['schluessel'], 'hash': z['hash'], 'thema': z['thema'], 'lernziel': z['lernziel'], 'pool': z['pool'],
                           'klasse': z['klasse'], 'aufgabe': anzeige_zeile(z)} for z in auswahl(zeilen, spec)], ensure_ascii=False))
        return 0
    if '--soll-blatt' in argv:
        for e in soll_blatt(zeilen, argv[argv.index('--soll-blatt') + 1]): print(json.dumps(e, ensure_ascii=False))
        return 0
    if '--lesungen-importieren' in argv:
        neu, bericht = lesungen_importieren(zeilen)
        with open(PRUEFSTAND, 'a', encoding='utf-8') as f:
            for e in neu: f.write(json.dumps(e, ensure_ascii=False) + '\n')
        alle = pruefstand_lesen()
        print(f'{len(neu)} neue Prüfstand-Einträge; Prüfstand jetzt {len(alle)} Zeilen')
        print('  je Ergebnis/Abdeckung:', dict(Counter((e['ergebnis'], e.get('abdeckung')) for e in alle)))
        for k, v in bericht.items():
            print(f'== {k}: {len(v)}')
            for x in v[:60]: print('  ' + x)
        return 0
    if '--eintragen' in argv:
        i = argv.index('--eintragen'); schl, art, erg = argv[i + 1:i + 4]
        opt = lambda k: argv[argv.index(k) + 1] if k in argv else None
        e = eintrag(zeilen, schl, art, erg, opt('--schwere'), '--bestaetigt' in argv, opt('--pruefer'), opt('--beleg'), opt('--datum'))
        with open(PRUEFSTAND, 'a', encoding='utf-8') as f: f.write(json.dumps(e, ensure_ascii=False) + '\n')
        print('eingetragen:', json.dumps(e, ensure_ascii=False)); return 0
    if '--schreiben' in argv:
        schreiben(zeilen)
        print(f'{len(zeilen)} Zeilen -> {_rel(AUS / "register.jsonl")}, {_rel(AUS / "register.csv")}; Zusammenfassung -> {_rel(ZUSAMMENFASSUNG)}')
    elif '--pruefen-zusammenfassung' in argv:
        soll = json.dumps(zusammenfassung(zeilen), ensure_ascii=False, indent=1) + '\n'
        ist = ZUSAMMENFASSUNG.read_text(encoding='utf-8') if ZUSAMMENFASSUNG.exists() else ''
        print('aktuell' if soll == ist else 'VERALTET: python3 -I tools/aufgaben_register.py --schreiben')
        return 0 if soll == ist else 1
    elif '--abgleich' in argv:
        beide, nur_reg, nur_db = abgleich(zeilen, lies_csv(argv[argv.index('--abgleich') + 1]))
        print(f'gleich (Gruppe + Hash): {beide}; nur im Register: {len(nur_reg)}; nur in der Datenbank: {len(nur_db)}')
        for q, n in sorted(Counter(z['quelle'] for z in nur_reg).items()): print(f'  nur im Register, Quelle {q}: {n}')
        for z in nur_reg[:200]: print(f'  R {z["schluessel"]} {z["pool"]} {z["lernziel"]} {z["hash"]}')
        for r in nur_db[:200]: print(f'  D {r["thema"]} id={r["id"]} {r["pool"]} {r["lernziel"]} r={r["reihenfolge"]} frei={r["freigegeben"]} {r["h"]}')
    elif '--abgleich-themen' in argv:
        db = {r['thema']: r for r in lies_csv(argv[argv.index('--abgleich-themen') + 1])}
        zf = zusammenfassung(zeilen)['themen']
        for g in sorted(set(db) | set(zf)):
            r, z = db.get(g), zf.get(g)
            if not r or not z: print(f'{g}: nur {"Register" if z else "Datenbank"}'); continue
            ok = z['hash_summe'].startswith(str(r.get('hash_summe')))      # Abfrage 1 kurz liefert die ersten 16 Zeichen
            print(f'{g}: Register {z["anzahl"]} / Datenbank {r.get("anzahl")} – Hash-Summe {"gleich" if ok else "VERSCHIEDEN"}')
    else:
        print(f'{len(zeilen)} Aufgaben')
        for q, n in sorted(Counter(z['quelle'] for z in zeilen).items()): print(f'  {q}: {n}')
        print('  Freigabe laut Datei:', dict(Counter(z['freigabe'] for z in zeilen)))
        offen = [z for z in zeilen if z['quelle'] == 'berichtigung' and str(z['ersetzt']).startswith('?')]
        if offen: print(f'  Berichtigungen ohne gefundenen Vorgänger: {len(offen)} ({", ".join(z["schluessel"] for z in offen[:10])})')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
