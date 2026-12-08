"""Nachbau für tools/tests/ueb_s2h_test.py (lokales PostgreSQL, NICHT die echte Datenbank): die ECHTEN Funktionstexte der Kette (tools/tests/ueb_s2h_live/, md5 gegen die Live-Liste geprüft),
Tabellen aus dem Live-Katalog (tabellen.sql), erfundene Daten (keine Namen, keine Lerndaten)."""
import json
from pathlib import Path

LIVE = Path(__file__).resolve().parent / 'ueb_s2h_live'
T_L = '2026-12-05 10:00:00+00'   # Landung
ISO = lambda s: s.replace(' ', 'T').replace('+00', '+00:00')


def schema_sql():
    s = "create schema schule; create schema api;\nset check_function_bodies = off;\n"
    s += (LIVE / 'tabellen.sql').read_text(encoding='utf-8') + '\n'
    man = json.loads((LIVE / 'manifest.json').read_text(encoding='utf-8'))
    for n in sorted(man):
        s += (LIVE / f'{n}.sql').read_text(encoding='utf-8') + '\n'
    return s


def sq(x):
    return "'" + x.replace("'", "''") + "'"


class Daten:
    """Sammelt INSERTs; jede Etappe: Karte, Antworten (vor/nach der Landung, Misch, Test), Sterne."""

    def __init__(self):
        self.z = []
        self.vid = 1000
        self.tsid = 100

    def sql(self, t):
        self.z.append(t)

    def kind(self, k, klasse=7):
        self.sql(f"insert into schule.lernender (id, anzeigename, klasse) values ({k}, 'K{k}', {klasse}); insert into schule.route (id, lernender_id, block_id, position) values ({k}, {k}, 1, 1);")

    def versuche(self, k, e, lz, n, am0, schritt_h, richtig=lambda i: i % 3 != 0, misch=False, test=None, anlauf=None):
        a = 100 * e + 10 * 'abcd'.index(lz) + (5 if test else 1)
        for i in range(n):
            self.vid += 1
            ts = f"{test}" if test else 'null'
            self.sql(f"insert into schule.versuch (id, lernender_id, aufgabe_id, client_id, richtig, am, misch, testsitzung_id, anlauf, hilfe) values "
                     f"({self.vid}, {k}, {a}, 'c{self.vid}', {str(richtig(i)).lower()}, timestamptz '{am0}' + interval '{i * schritt_h} hours', {str(misch).lower()}, {ts}, {anlauf or 'null'}, 0);")

    def karte(self, k, e, lz, **f):
        sp = {'lernender_id': k, 'einheit_id': e, 'lernziel': sq(lz)}
        for a, b in f.items():
            sp[a] = b
        self.sql(f"insert into schule.karte_stand ({', '.join(sp)}) values ({', '.join(str(v) for v in sp.values())});")

    def etappe(self, k, e, lz, vor=6, nach=4, misch=1, tests=2, **f):
        """sitzende Etappe: Landung T_L; Antworten vor (stündlich ab T_L - vor h), nach (ab T_L + 1 h), Mischantworten nach, Testantworten nach."""
        f.setdefault('sitzt', 'true'); f.setdefault('sitzt_am', sq(T_L))
        self.karte(k, e, lz, **f)
        if vor: self.versuche(k, e, lz, vor, f"2026-12-05 {10 - vor:02d}:00:00+00", 1)
        if nach: self.versuche(k, e, lz, nach, '2026-12-05 11:00:00+00', 1)
        if misch: self.versuche(k, e, lz, misch, '2026-12-05 15:00:00+00', 1, misch=True)
        if tests:
            self.tsid += 1
            self.sql(f"insert into schule.testsitzung (id, lernender_id, art, einheit_id) values ({self.tsid}, {k}, 'flug', {e});")
            self.versuche(k, e, lz, tests, '2026-12-05 16:00:00+00', 1, richtig=lambda i: i == 0, test=self.tsid)


def daten():
    d = Daten()
    s = d.sql
    s("insert into schule.kontinent (id, schluessel, titel, reihenfolge) values (1, 'k1', 'Gebiet A', 1); insert into schule.reise_kontinent values (1, 'reise1', 1);")
    s("insert into schule.thema (id, fach, schluessel, block, unterthema, klasse_fest, reihenfolge) values (1, 'Mathematik', 't1', 'b', 'Thema Eins', '{\"gym_by\": 7, \"rs_by\": 8}', 1), (2, 'Mathematik', 't2', 'b', 'Thema Zwei', null, 2);")
    s("insert into schule.block (id, schluessel, titel, reihenfolge, kontinent_id, stadt, land) values (1, 'bl1', 'Ort 1', 1, 1, 'Stadt', 'Land'); insert into schule.block_thema values (1, 1, 1), (1, 2, 2);")
    s("insert into schule.einheit (id, thema_id, block_id, status, inhalt) values "
      "(10, 1, 1, 'freigegeben', '{\"etappen\": [{\"lernziel\": \"a\", \"titel\": \"Etappe A\"}, {\"lernziel\": \"b\", \"titel\": \"Etappe B\"}, {\"lernziel\": \"c\", \"titel\": \"Etappe C\"}, {\"lernziel\": \"d\", \"titel\": \"Etappe D\"}]}'), "
      "(20, 2, 1, 'freigegeben', '{\"etappen\": [{\"lernziel\": \"a\", \"titel\": \"A2\"}, {\"lernziel\": \"b\", \"titel\": \"B2\"}]}');")
    s("insert into schule.reise_land (id, art, kontinent_id, thema_id, flug_schluessel, name, iso, mitte_breite, mitte_laenge, hauptstadt_name, hauptstadt_breite, hauptstadt_laenge, reihenfolge) values "
      "(1, 'flug', 1, 1, 'f1', 'Land Eins', 'AA', 1, 1, 'H1', 1, 1, 1), (2, 'flug', 1, 2, 'f2', 'Land Zwei', 'BB', 2, 2, 'H2', 2, 2, 2);")
    n = 0
    for e, t, lzs in ((10, 1, 'abcd'), (20, 2, 'ab')):
        for lz in lzs:
            n += 1
            s(f"insert into schule.reise_stadt (id, art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, reihenfolge) values ({n}, 'etappe', {t}, {t}, {e}, '{lz}', 'Stadt {e}{lz}', {n}, {n}, {n}, {n});")
            for i in range(1, 5):   # Übungsaufgaben je Etappe (mind. 4 für karte_ziel), dazu Test (…5)
                s(f"insert into schule.aufgabe (id, einheit_id, thema_id, art, antworttyp, frage, loesung, pool) values ({100 * e + 10 * 'abcd'.index(lz) + i}, {e}, {t}, 'x', 't', '{{}}', '{{}}', 'uebung') on conflict do nothing;" if False else
                  f"insert into schule.aufgabe (id, einheit_id, thema_id, art, antworttyp, frage, loesung, pool, variante_gruppe, stufe) values ({100 * e + 10 * 'abcd'.index(lz) + i}, {e}, {t}, 'x', 't', '{{}}', '{{}}', 'uebung', '{lz}', {1 + i % 3});")
            s(f"insert into schule.aufgabe (id, einheit_id, thema_id, art, antworttyp, frage, loesung, pool, variante_gruppe, stufe) values ({100 * e + 10 * 'abcd'.index(lz) + 5}, {e}, {t}, 'x', 't', '{{}}', '{{}}', 'test', '{lz}', 2);")
    for k, v in (('wdh_runde_max', 12), ('wdh_runde_max_bis_kl6', 10), ('wdh_runde_min', 6), ('wdh_runde_teiler', 1), ('wdh_spruenge_max', 2), ('wdh_erlass_direkt', 2), ('wdh_erlass_sauber', 1), ('wdh_rueckfall', 0)):
        s(f"insert into schule.regel (schluessel, wert) values ('{k}', '{v}');")
    s("insert into schule.regel_protokoll (id, am, wer, schluessel, art, im_katalog, db_nutzer, alt, neu) values (1, '2026-12-04 08:00+00', 'x', 'wdh_rueckfall', 'aendern', true, 'u', '{\"w\": 0}', '{\"w\": 1}'), (2, '2026-12-04 09:00+00', 'x', 'wdh_rueckfall', 'aendern', true, 'u', '{\"w\": 1}', '{\"w\": 0}');")
    # Kind 1: vier Etappen von Einheit 10 und zwei von Einheit 20
    d.kind(1)
    d.etappe(1, 10, 'a', landung_art="'direkt'", landung=sq(json.dumps({'am': ISO(T_L), 'wieder_gelandet': False})), wdh_stufe=2, wdh_ab=sq('2026-12-06 09:00+00'), wdh_lerntage=3, faellig_am=sq('2026-12-20 09:00+00'),
             gezaehlt=sq(json.dumps({'x1': ISO('2026-12-05 07:00:00+00'), 'x2': ISO('2026-12-05 08:00:00+00'), 'x3': ISO('2026-12-05 11:00:00+00')})),
             wdh_erlass=sq(json.dumps({'am': '2026-12-06T08:00:00+00:00', 'weg': 'checkin', 'bestanden': True, 'erlassen': 1})),
             wdh_fragen=sq(json.dumps({'A': {'richtig': 3, 'falsch': 1}, 'B': {'richtig': 2, 'tipp': 1}})))
    d.etappe(1, 10, 'b', landung_art="'sauber'", landung=sq(json.dumps({'am': ISO(T_L), 'wieder_gelandet': False})), wdh_stufe=3, wdh_ab=sq('2026-12-07 09:00+00'), wdh_lerntage=7, faellig_am=sq('2026-12-25 09:00+00'),
             wdh_erlass=sq(json.dumps({'am': '2026-12-07T08:00:00+00:00', 'weg': 'rueckwirkung', 'bestanden': True, 'erlassen': 2})), wdh_fragen=sq(json.dumps({'A': {'richtig': 5}})))
    s("insert into schule.wdh_rueckwirkung_sicherung (lauf, lernender_id, einheit_id, lernziel, teil, vorher, nachher, am) values ('wdh_r1', 1, 10, 'b', 'A', '{\"wdh_stufe\": 1}', '{\"wdh_erlass\": {\"am\": \"2026-12-07T08:00:00+00:00\"}}', '2026-12-07 08:00+00');")
    d.etappe(1, 10, 'c', landung_art="'direkt'", landung=sq(json.dumps({'am': ISO(T_L), 'wieder_gelandet': False})), wdh_stufe=2, wdh_ab=sq('2026-12-06 09:00+00'), wdh_lerntage=3, faellig_am=sq('2026-12-21 09:00+00'))
    s("insert into schule.wdh_zurueckgabe_sicherung (lauf, lernender_id, einheit_id, lernziel, protokoll_id, verloren, vorher, nachher, am) values ('wdh_r3', 1, 10, 'c', 1, 2, '{\"wdh_stufe\": 0}', '{\"wdh_stufe\": 2}', '2026-12-08 00:30+00');")
    d.etappe(1, 10, 'd', sitzt_am=sq('2026-12-07 10:00:00+00'), geoeffnet_am=sq('2026-12-06 10:00:00+00'), landung_art="'sauber'", landung=sq(json.dumps({'am': '2026-12-07T10:00:00+00:00', 'wieder_gelandet': True})), wdh_stufe=0,
             wdh_ab=sq('2026-12-08 09:00+00'), wdh_lerntage=1, faellig_am=sq('2026-12-08 09:00+00'), wdh_fragen=sq(json.dumps({'A': {'richtig': 4, 'falsch': 2}})))
    s("insert into schule.sterne (id, lernender_id, menge, grund, bezug, am) values (1, 1, 10, 'wdh', 'wdh:10:d:1796457600', '2026-12-04 10:00+00'), (2, 1, 5, 'wdh', 'wdh_erlass:10:d:1796457601', '2026-12-04 11:00+00'), (3, 1, 5, 'sonst', 'x:abc', '2026-12-04 11:00+00');")
    d.etappe(1, 20, 'a', landung_art="'sauber'", landung=sq(json.dumps({'am': ISO(T_L), 'wieder_gelandet': False})), wdh_stufe=1, wdh_ab=sq('2026-12-06 09:00+00'), wdh_lerntage=3, faellig_am=sq('2026-12-22 09:00+00'))
    s("insert into schule.testsitzung (id, lernender_id, art, einheit_id) values (7, 1, 'nachtest', 20); insert into schule.wdh_test_sprung (testsitzung_id, einheit_id, lernziel, am) values (7, 20, 'a', '2026-12-06 12:00+00');")
    d.karte(1, 20, 'b', sitzt='false', sitzt_am='null', richtig=2, falsch=1)
    s("insert into schule.lerntag (lernender_id, fach, datum, zeitzone) select 1, 'Mathematik', g, 'Europe/Berlin' from (values (date '2026-12-05'), (date '2026-12-06'), (date '2026-12-07'), (date '2026-12-08')) x(g);")
    s("insert into schule.wdh_runde (lernender_id, tag, faellig) values (1, current_date - 1, 3), (1, current_date, 2); insert into schule.wdh_runde_etappe (lernender_id, tag, nr, einheit_id, lernziel, bearbeitet_am) values (1, current_date - 1, 1, 10, 'a', now()), (1, current_date - 1, 2, 10, 'b', null);")
    # Kind 2: abgelegte Etappen; Kind 3: gesetzte Etappe
    d.kind(2)
    for lz in 'ab':
        d.etappe(2, 10, lz, landung_art="'sauber'", landung=sq(json.dumps({'am': ISO(T_L), 'wieder_gelandet': False})), wdh_stufe=4, wdh_fragen=sq(json.dumps({'A': {'richtig': 2}, 'E': {'richtig': 3, 'falsch': 1, 'tipp': 1}})))
    d.kind(3, 6)
    d.etappe(3, 10, 'a', landung_art="'sauber'", landung=sq(json.dumps({'am': ISO(T_L), 'wieder_gelandet': False})), gesetzt_am=sq('2026-12-05 09:00+00'), wdh_gesetzt_am=sq('2026-12-05 09:30+00'), wdh_stufe=1,
             wdh_ab=sq('2026-12-06 09:00+00'), wdh_lerntage=2, faellig_am=sq('2026-12-19 09:00+00'))
    d.kind(5)   # Kind mit allen Etappen einer Einheit gelandet (Flug „Wiederholung“: wdh_matrix in der Karte)
    for lz in 'ab':
        d.etappe(5, 20, lz, tests=0, landung_art="'direkt'", landung=sq(json.dumps({'am': ISO(T_L), 'wieder_gelandet': False})), wdh_stufe=1, wdh_ab=sq('2026-12-06 09:00+00'), wdh_lerntage=3, faellig_am=sq('2026-12-25 09:00+00'),
                 wdh_fragen=sq(json.dumps({'A': {'richtig': 2, 'falsch': 1}})))
    s("insert into schule.testsitzung (id, lernender_id, art, einheit_id, status) values (700, 5, 'blocktest', 20, 'abgeschlossen');")
    d.kind(4)   # Kind ohne Karten
    return d


def zaehler_faelle():
    """(Name, wdh_fragen-JSON der Prüfkarte als Text, Referenz-JSON ohne den schlechten Wert als Text, erwartete Fragenzahl A, erwartete Fragenzahl B). Jede Prüfkarte ist eine SITZENDE Etappe mit sitzt_am
    (Einheit 10, Lernziel a). Referenz = dieselbe Karte mit dem Wert entfernt: die Leiter-Antwort muss bis auf die Fragenzahl der betroffenen Wiederholung gleich sein."""
    ok = '{"B": {"richtig": 2, "falsch": 1}}'
    hoechst = '{"richtig": 1000000, "falsch": 1000000, "tipp": 1000000}'
    return [
        ('A.richtig 2147483648', '{"A": {"richtig": 2147483648}}', '{}', None, None),
        ('A.richtig 1e30', '{"A": {"richtig": 1e30}}', '{}', None, None),
        ('A.richtig -1', '{"A": {"richtig": -1}}', '{}', None, None),
        ('A.richtig 1.5', '{"A": {"richtig": 1.5}}', '{}', None, None),
        ('A.richtig Text', '{"A": {"richtig": "3"}}', '{}', None, None),
        ('A.richtig Boolean', '{"A": {"richtig": true}}', '{}', None, None),
        ('A.falsch Dezimalform 3.0', '{"A": {"falsch": 3.0}}', '{}', None, None),
        ('A.tipp 1000001 (über der Grenze)', '{"A": {"tipp": 1000001}}', '{}', None, None),
        ('A.richtig null (gültig, zählt 0)', '{"A": {"richtig": null, "falsch": 1}}', '{"A": {"falsch": 1}}', 1, None),
        ('A als Liste', '{"A": [1, 2]}', '{}', None, None),
        ('A als Zahl', '{"A": 5}', '{}', None, None),
        ('wdh_fragen als Liste', '[1, 2]', '{}', None, None),
        ('wdh_fragen als Zahl', '5', '{}', None, None),
        ('wdh_fragen JSON null', 'null', '{}', None, None),
        ('unbekannter Buchstabe F (zu groß)', '{"F": {"richtig": 2147483648}, "B": {"richtig": 2}}', '{"B": {"richtig": 2}}', None, 2),
        ('A schlecht, B gut', '{"A": {"richtig": 2147483648}, "B": {"richtig": 2, "falsch": 1}}', ok, None, 3),
        ('drei Höchstwerte in A (Summe 3 000 000, gültig)', '{"A": ' + hoechst + '}', '{"A": ' + hoechst + '}', 3000000, None),
        ('drei Höchstwerte in A bis E (gültig)', '{' + ', '.join(f'"{b}": {hoechst}' for b in 'ABCDE') + '}', '{' + ', '.join(f'"{b}": {hoechst}' for b in 'ABCDE') + '}', 3000000, 3000000),
    ]
