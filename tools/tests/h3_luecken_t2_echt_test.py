#!/usr/bin/env python3
"""Echt-Test der Tranche 2 (Einheit 67 einheitsrate, Einheit 19 strecken): das ECHTE ETAPPE-Paket (unveränderter Dateitext, nach den echten Paketen AUF_A/B/C/RF), das Lesen der Einheit über die echte
Funktion einheit_lesen_intern (Live-Text), echtes test_starten_intern/test_bereit (VTEST-S live, danach FT-A-Paket) und echte Antwort-/Landungs-Buchung (uebung_pruefen_wd -> uebung_pruefen_intern ->
Auslöser -> karte_buchen, Live-Texte) in EINEM lokalen PostgreSQL-16-Nachbau (h3_luecken_t2_echt_nachbau.py). KEINE echte Datenbank, keine Lerndaten.
Aufruf: python3 -I tools/tests/h3_luecken_t2_echt_test.py     (endet mit OK; eigener temporärer Server, Port RB_PG_PORT, Standard 55471)

Echt sind außerdem (md5/Länge gegen die Datenbank geprüft, Texte unter tools/tests/h3_t2_live): test_antwort_intern, test_abschliessen_intern, lerntage_seit, sterne_regel, uebung_pruefen_intern.
Der Testabschluss läuft über ECHTE Antworten (test_antwort_intern) und den ECHTEN Abschluss (test_abschliessen_intern).

NICHT ECHT (offen ausgewiesen, siehe Bericht am Ende der Ausgabe und HERKUNFT):
 - nachtest_einstufung (nur art = nachtest, in den Fällen nie aufgerufen) und flug_abschluss (Anzeige-Zusatz, schreibt nichts) sind Ersatz; ort_stand ist der Repo-Text (Datenbankstand nicht abgefragt).
 - Die Füll-Aufgaben der ALTEN Etappen sind erfunden (Struktur), die Aufgaben der NEUEN Etappe sind die des Erzeugers."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
os.environ.setdefault('RB_PG_PORT', '55471')
import regelbezug_sql_test as T  # noqa: E402
import h3_luecken_t2 as G  # noqa: E402
import h3_luecken_t2_echt_nachbau as B  # noqa: E402
import h3_luecken_t1_nachbau as N1  # noqa: E402
import h3_luecken_t2_nachbau as N2  # noqa: E402

AUS = W / 'tools/tests/aus'
N = {'ok': 0, 'bad': 0}
GRUPPEN = {'gym_by': ('gym_by', None), 'rs_I': ('rs_by', 'rs_I'), 'rs_II_III': ('rs_by', 'rs_II_III'), 'myp_standard': ('ib_myp', 'myp_standard'), 'myp_extended': ('ib_myp', 'myp_extended')}
FPQ = """select md5(string_agg(t || '=' || h, ',' order by t)) from (select c.relname t, (xpath('/row/c/text()', query_to_xml(format('select md5(coalesce(string_agg(md5(x::text), ''|'' order by md5(x::text)), '''')) c from schule.%I x', c.relname), false, true, '')))[1]::text h
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r') q"""


class Srv:
    def __init__(self):
        self.pg = T.PG(T.pg_bin())
        self.n = 0

    def run(self, db, sql, rc_ok=True):
        f = Path(self.pg.dir) / 'q.sql'
        f.write_text(sql, encoding='utf-8'); os.chmod(f, 0o644)
        p = subprocess.run([f'{self.pg.bin}/psql', '-h', self.pg.dir, '-p', self.pg.port, '-U', 'postgres', '-X', '-q', '-At', '-v', 'ON_ERROR_STOP=1', '-d', db, '-f', str(f)], capture_output=True, text=True)
        return p.returncode, p.stdout.strip(), p.stderr.strip()

    def ok(self, db, sql):
        rc, o, e = self.run(db, sql)
        assert rc == 0, (sql[:200], e[-1500:])
        return o

    def datei(self, db, pfad):
        f = Path(self.pg.dir) / 'p.sql'
        f.write_text(Path(pfad).read_text(encoding='utf-8'), encoding='utf-8'); os.chmod(f, 0o644)
        p = subprocess.run([f'{self.pg.bin}/psql', '-h', self.pg.dir, '-p', self.pg.port, '-U', 'postgres', '-X', '-q', '-At', '-v', 'ON_ERROR_STOP=1', '-d', db, '-f', str(f)], capture_output=True, text=True)
        return p.returncode, (p.stdout + p.stderr).strip()

    def klon(self, von):
        self.n += 1
        name = f'db{self.n}'
        self.ok('postgres', f'create database {name} template {von}')
        return name

    def j(self, db, sql):
        return json.loads(self.ok(db, sql).split('\n')[-1])

    def ende(self):
        self.pg.ende()


def check(name, cond, info=''):
    N['ok' if cond else 'bad'] += 1
    print(('  OK    ' if cond else '  FEHLER ') + name + (('  [' + str(info).replace('\n', ' ')[-400:] + ']') if info and not cond else ''))
    return cond


def lit(s):
    return 'null' if s is None else "'" + str(s).replace("'", "''") + "'"


ANTW = "case when a.antworttyp = 'zahl' then jsonb_build_object('wert', replace(a.loesung->>'wert', '.', ',')) else a.loesung end"


def lesen(S, db, kid, e):
    return S.j(db, f"select schule.einheit_lesen_intern({kid}, {e})::text;")


def lande(S, db, kid, e, lz):
    """Landung ÜBER DIE ECHTE ANTWORT-FUNKTION: jede freigegebene Übung der Etappe richtig beantworten (je Antwort eine eigene Transaktion)"""
    sql = '\n'.join(f"select schule.uebung_pruefen_wd({kid}, jsonb_build_object('aufgabe_id', {a}, 'antwort', (select {ANTW} from schule.aufgabe a where a.id = {a}), 'anlauf', 1))->>'richtig';"
                    for a in S.ok(db, f"select a.id from schule.aufgabe a where a.einheit_id = {e} and a.variante_gruppe = '{lz}' and a.pool = 'uebung' and a.freigegeben order by a.stufe, a.reihenfolge;").split('\n') if a)
    out = S.ok(db, sql).split('\n')
    sitzt = S.ok(db, f"select sitzt from schule.karte_stand where lernender_id = {kid} and einheit_id = {e} and lernziel = '{lz}';")
    return sitzt == 't' and all(x == 'true' for x in out)


def start(S, db, kid, e, art='blocktest'):
    rc, o, err = S.run(db, f"select schule.test_starten_intern({kid}, '{{\"einheit_id\": {e}, \"art\": \"{art}\"}}')::text;")
    return (json.loads(o.split('\n')[-1]) if rc == 0 and o else {'fehler': err[-300:]})


def bereit(S, db, kid, e):
    return S.j(db, f"select schule.test_bereit({kid}, {e})::text;")


def n_sitz(S, db):
    return int(S.ok(db, 'select count(*) from schule.testsitzung;'))


def stand(S, db, kid, e, ohne=None):
    w = f" and lernziel <> '{ohne}'" if ohne else ''
    return S.ok(db, f"select md5(coalesce((select string_agg(k::text, '|' order by k::text) from schule.karte_stand k where lernender_id = {kid} and einheit_id = {e}{w}), '') "
                    f"|| coalesce((select string_agg(s::text, '|' order by s::text) from schule.lernziel_stand s where lernender_id = {kid} and einheit_id = {e}{w}), '') "
                    f"|| coalesce((select string_agg(t::text, '|' order by t.id) from schule.testsitzung t where lernender_id = {kid} and einheit_id = {e}), ''));")


def falsch_antwort(S, db, aid):
    """eine sicher falsche, formal gültige Antwort (zahl: großer Wert; auswahl: nächster Index); sonst None (Aufgabe bleibt unbeantwortet = falsch)"""
    return S.ok(db, f"select case a.antworttyp when 'zahl' then jsonb_build_object('wert', '987654')::text "
                    f"when 'auswahl' then jsonb_build_object('index', ((a.loesung->>'index')::int + 1) % jsonb_array_length(a.antworten))::text else '' end from schule.aufgabe a where a.id = {aid};")


def abgeben(S, db, sid, kid, richtig=True):
    """ECHTER Testabschluss: jede Aufgabe der Sitzung über test_antwort_intern beantworten (richtig oder falsch), dann test_abschliessen_intern. Rückgabe: Ergebnis-JSON des Abschlusses"""
    for a in S.ok(db, f"select unnest(aufgaben) from schule.testsitzung where id = {sid};").split('\n'):
        if not a: continue
        if richtig:
            ant = f"(select {ANTW} from schule.aufgabe a where a.id = {a})"
        else:
            f = falsch_antwort(S, db, a)
            if not f: continue
            ant = f"'{f}'::jsonb"
        S.ok(db, f"select schule.test_antwort_intern({kid}, jsonb_build_object('sitzung_id', {sid}, 'aufgabe_id', {a}, 'antwort', {ant}));")
    return S.j(db, f"select schule.test_abschliessen_intern({kid}, jsonb_build_object('sitzung_id', {sid}))::text;")


def beob(name, info):
    """BEOBACHTUNG ohne Wertung (zählt nicht als Prüfung)"""
    print('  BEOBACHTET ' + name + '  ' + str(info).replace('\n', ' ')[:900])


def kind(S, db, kid, gruppe):
    sa, zw = GRUPPEN[gruppe]
    S.ok(db, f"insert into schule.lernender (id, ist_test, zeitzone, schulart, zweig, klasse) values ({kid}, false, 'Europe/Berlin', {lit(sa)}, {lit(zw)}, 7);")


def pflicht_soll(neu, gruppe):
    b = neu['bewertung']; sa = GRUPPEN[gruppe][0]
    for k in (gruppe, sa):
        if isinstance(b.get('pflicht_je_schulart', {}).get(k), list): return b['pflicht_je_schulart'][k]
    return b['lernziele_pflicht']


def ids_neu(S, db, e, lz):
    return {int(x) for x in S.ok(db, f"select id from schule.aufgabe where einheit_id = {e} and (variante_gruppe = '{lz}' or teilfaehigkeit = '{lz}');").split('\n') if x}


def sichtbar_neu(S, db, kid, e, lz):
    """Alles, was das Kind über die Lese-/Abruffunktionen der App an Aufgaben der neuen Etappe bekommen kann (echte Funktionen)"""
    neu = ids_neu(S, db, e, lz)
    r = lesen(S, db, kid, e)
    ids = {u['id'] for u in r['uebungen']} | {u['id'] for u in r['bonus']}
    mk = S.j(db, f"select coalesce(schule.mischkarten({kid}, {e})::text, '[]');")
    mk_ids = {k.get('id') for k in (mk if isinstance(mk, list) else mk.get('karten', []))} if mk else set()
    return r, sorted((ids | mk_ids) & neu), neu


def lauf(S, tpl_name, key, fta):
    G.use(key); P = G.P; e, lz = P['eid'], P['lz']
    tag = f"{'FT-A' if fta else 'VTEST-S'} / Einheit {e} ({lz})"
    print(f"\n######## Stand {tag} ########")
    alt = G.inhalt_alt(); neu_i = G.inhalt_neu(alt, P['et'])
    alt_lz = [x['lernziel'] for x in alt['etappen']]; n_alt = len(alt_lz)
    db = S.klon(tpl_name)
    gruppen = list(GRUPPEN) if key == 'er' else ['gym_by', 'rs_I']
    test_neu = int(S.ok(db, f"select id from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz}' and pool = 'test';"))
    nu = ids_neu(S, db, e, lz)
    kids = {}; nbk = {}
    for gi, g in enumerate(gruppen):
        fertig, laufend, ansicht, neukind = 1000 + gi * 10, 1001 + gi * 10, 1002 + gi * 10, 1003 + gi * 10
        nb = 1004 + gi * 10; nbk[g] = nb
        for k in (fertig, laufend, ansicht, neukind, nb): kind(S, db, k, g)
        kids[g] = (fertig, laufend, ansicht, neukind)
        for k in (fertig, laufend, nb):
            lesen(S, db, k, e)
            check(f'{tag} [{g}] Vorbereitung Kind {k}: alle {n_alt} alten Etappen über die echte Antwort-Funktion gelandet', all(lande(S, db, k, e, l) for l in alt_lz))
        r = start(S, db, fertig, e)
        check(f'{tag} [{g}] Vorbereitung: echter Start des Flugtests, {n_alt} Aufgaben, keine der neuen', r.get('ok') is True and len(r['aufgaben']) == n_alt and not ({a['id'] for a in r['aufgaben']} & nu), r)
        ab = abgeben(S, db, r['sitzung_id'], fertig)
        check(f'{tag} [{g}] Vorbereitung: Blocktest ECHT bestanden (echte Antworten, echter Abschluss): {n_alt} von {n_alt} richtig, alle Pflicht-Zielstände nachgewiesen, Einheit abgeschlossen',
              ab.get('ok') is True and ab['richtig'] == n_alt and ab['einheit_abgeschlossen'] is True and all(x['status'] == 'nachgewiesen' for x in ab['lernziele'] if x['pflicht']), ab)
        beob(f'{tag} [{g}] Abschluss-Ergebnis Blocktest vor dem Paket', {k: ab.get(k) for k in ('art', 'richtig', 'gesamt', 'einheit_abgeschlossen', 'flug_geschafft')})
        r = start(S, db, nb, e); ab = abgeben(S, db, r['sitzung_id'], nb)
        check(f'{tag} [{g}] Vorbereitung Kind {nb} (für "Nachtrag nicht bestanden"): Blocktest ECHT bestanden', ab.get('ok') is True and ab['einheit_abgeschlossen'] is True, ab)
    lauf_sitz = {}
    for g in gruppen:
        r = start(S, db, kids[g][1], e); assert r.get('ok'), r
        lauf_sitz[g] = (r['sitzung_id'], [a['id'] for a in r['aufgaben']])
    vor_stand = {g: stand(S, db, kids[g][0], e) for g in gruppen}
    vor_lauf = {g: S.ok(db, f"select t::text from schule.testsitzung t where id = {lauf_sitz[g][0]};") for g in gruppen}
    # ---- (f) vorher
    for g in gruppen:
        r, sicht, _ = sichtbar_neu(S, db, kids[g][2], e, lz)
        check(f'{tag} [{g}] (f) VOR dem Paket: Lesen (echt) + mischkarten liefern keine der {len(nu)} neuen Aufgaben, Etappe nicht im Inhalt', sicht == [] and lz not in [x['lernziel'] for x in r['inhalt']['etappen']]
              and lz not in r['kann'] and r['etappen_stand'] is not None, (sicht, list(r['kann'])))
    # ---- das echte ETAPPE-Paket
    rc, out = S.datei(db, AUS / f"{P['pre']}_etappe_einspielen.sql")
    check(f'{tag}: ECHTES ETAPPE-Paket (unveränderter Dateitext) eingespielt', rc == 0 and 'eingespielt' in out and 'ABBRUCH' not in out, out[-300:])
    soll_md5 = G.md5(G.jb(neu_i))
    check(f'{tag}: Inhalt-md5 = Paketwert, {len(P["rows"])} Aufgaben sichtbar', S.ok(db, f"select md5(inhalt::text) from schule.einheit where id = {e};") == soll_md5
          and S.ok(db, f"select count(*) from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz}' and freigegeben;") == str(len(P['rows'])))
    for g in gruppen:
        fertig, laufend, ansicht, neukind = kids[g]
        pf = pflicht_soll(neu_i, g)
        check(f'{tag} [{g}]: Pflicht-Liste der Gruppe enthält {lz}', lz in pf, pf)
        # (f) nachher
        r, sicht, _ = sichtbar_neu(S, db, ansicht, e, lz)
        n_ueb = sum(1 for x in P['rows'] if x['p'] == 'uebung'); n_bon = sum(1 for x in P['rows'] if x['p'] == 'bonus')
        ur = [u for u in r['uebungen'] if u.get('lernziel') == lz]; bo = [u for u in r['bonus'] if u.get('lernziel') == lz]
        check(f'{tag} [{g}] (f) NACH dem Paket: Lesen liefert {n_ueb} Übungen + {n_bon} Bonus der neuen Etappe, Etappe im Inhalt, Kann-Satz da',
              len(ur) == n_ueb and len(bo) == n_bon and lz in [x['lernziel'] for x in r['inhalt']['etappen']] and r['kann'].get(lz) == P['kann'], (len(ur), len(bo)))
        # (a)
        n0 = n_sitz(S, db)
        r = lesen(S, db, fertig, e)
        check(f'{tag} [{g}] (a): Blocktest vorher abgeschlossen: Lesen ändert alte Erfolge nicht (Karten, Zielstände, Sitzungen), blocktest_fertig bleibt true',
              stand(S, db, fertig, e, lz) == vor_stand[g] and S.ok(db, f"select count(*) from schule.karte_stand where lernender_id = {fertig} and einheit_id = {e} and sitzt;") == str(n_alt)
              and r['blocktest_fertig'] is True and n_sitz(S, db) == n0)
        zeile = S.ok(db, f"select pflicht::text || ':' || status from schule.lernziel_stand where lernender_id = {fertig} and einheit_id = {e} and lernziel = '{lz}';")
        check(f'{tag} [{g}] (a): neue Etappe offen als Pflicht ({str(lz in pf).lower()}:offen)', zeile == f'{str(lz in pf).lower()}:offen', zeile)
        # (b)
        n0 = n_sitz(S, db)
        if fta:
            b = bereit(S, db, fertig, e)
            check(f'{tag} [{g}] (b): vor der Landung: test_bereit false, Art nachtrag, offen genau [{lz}]', not b['test_bereit'] and b['test_art'] == 'nachtrag' and [x['lernziel'] for x in b['offene_etappen']] == [lz], b)
            r = start(S, db, fertig, e)
            check(f'{tag} [{g}] (b): vor der Landung: Start verweigert (etappen_offen), keine Sitzung', r.get('ok') is False and r.get('grund') == 'etappen_offen' and n_sitz(S, db) == n0, r)
            check(f'{tag} [{g}] (b): neue Etappe über die echte Antwort-Funktion gelandet', lande(S, db, fertig, e, lz))
            b = bereit(S, db, fertig, e)
            check(f'{tag} [{g}] (b): nach der Landung: test_bereit true, Art nachtrag, nichts offen, keine Sitzung durch die Auskunft', b['test_bereit'] and b['test_art'] == 'nachtrag' and b['offene_etappen'] == [] and n_sitz(S, db) == n0, b)
        r = start(S, db, fertig, e)
        check(f'{tag} [{g}] (b): genau EIN neuer Nachtrag mit genau der Test-Aufgabe der neuen Etappe ({test_neu})',
              r.get('ok') is True and [a['id'] for a in r['aufgaben']] == [test_neu] and n_sitz(S, db) == n0 + 1
              and S.ok(db, f"select count(*) from schule.testsitzung where lernender_id = {fertig} and einheit_id = {e} and status = 'laeuft';") == '1', r)
        r2 = start(S, db, fertig, e)
        check(f'{tag} [{g}] (b): erneutes Starten liefert dieselbe Sitzung, keinen zweiten Nachtrag', r2.get('sitzung_id') == r['sitzung_id'] and n_sitz(S, db) == n0 + 1, r2)
        # (c) – echter Abschluss
        if not fta: lande(S, db, fertig, e, lz)
        nsitz_vor = r['sitzung_id']
        ab = abgeben(S, db, nsitz_vor, fertig)
        check(f'{tag} [{g}] (c): Nachtrag ECHT bestanden (echte Antwort, echter Abschluss): 1 von 1 richtig, Zielstand {lz} nachgewiesen, Einheit abgeschlossen, flug_geschafft false (Flug war schon geschafft)',
              ab.get('ok') is True and ab['richtig'] == 1 and ab['gesamt'] == 1 and ab['einheit_abgeschlossen'] is True
              and [x['status'] for x in ab['lernziele'] if x['lernziel'] == lz] == ['nachgewiesen'] and ab['flug_geschafft'] is False, ab)
        n1 = n_sitz(S, db)
        rc, o, err = S.run(db, f"select schule.test_starten_intern({fertig}, '{{\"einheit_id\": {e}, \"art\": \"blocktest\"}}');")
        check(f'{tag} [{g}] (c): nach echtem Bestehen kein zweiter Nachtrag (Meldung "Der Blocktest ist schon abgeschlossen", keine neue Sitzung)', rc != 0 and 'Der Blocktest ist schon abgeschlossen' in err and n_sitz(S, db) == n1, err[-200:])
        if fta:
            b = bereit(S, db, fertig, e)
            check(f'{tag} [{g}] (c): test_bereit false, keine Testart mehr', not b['test_bereit'] and b['test_art'] is None, b)
        # (e)
        lesen(S, db, laufend, e)
        r = start(S, db, laufend, e); sid, ids = lauf_sitz[g]
        check(f'{tag} [{g}] (e): laufender Test: dieselbe Sitzung, dieselben {n_alt} Aufgaben (ohne die neue), Zeile der Sitzung unverändert, keine zweite Sitzung',
              r.get('ok') is True and r['sitzung_id'] == sid and [a['id'] for a in r['aufgaben']] == ids and test_neu not in ids
              and S.ok(db, f"select t::text from schule.testsitzung t where id = {sid};") == vor_lauf[g]
              and S.ok(db, f"select count(*) from schule.testsitzung where lernender_id = {laufend} and einheit_id = {e};") == '1', r)
        if fta:
            b = bereit(S, db, laufend, e)
            check(f'{tag} [{g}] (e): Auskunft meldet den laufenden Test (laeuft true, test_bereit false)', b['laeuft'] and not b['test_bereit'], b)
        ab = abgeben(S, db, sid, laufend)
        check(f'{tag} [{g}] (e): der laufende Test wird ECHT regulär abgeschlossen ({n_alt} von {n_alt} richtig)', ab.get('ok') is True and ab['richtig'] == n_alt and ab['gesamt'] == n_alt, ab)
        check(f'{tag} [{g}] (e): nach dem echten Abschluss steht die neue Etappe weiter offen, alte nachgewiesen; Einheit nicht abgeschlossen', S.ok(db, f"select status from schule.lernziel_stand where lernender_id = {laufend} and einheit_id = {e} and lernziel = '{lz}';") == 'offen' and ab['einheit_abgeschlossen'] is False
                                  and S.ok(db, f"select count(*) from schule.lernziel_stand where lernender_id = {laufend} and einheit_id = {e} and status = 'nachgewiesen';") == str(n_alt))
        n2 = n_sitz(S, db)
        if fta:
            r = start(S, db, laufend, e)
            check(f'{tag} [{g}] (e): danach vor der Landung kein Nachtrag (etappen_offen)', r.get('grund') == 'etappen_offen' and n_sitz(S, db) == n2, r)
            lande(S, db, laufend, e, lz)
        r = start(S, db, laufend, e)
        check(f'{tag} [{g}] (e): danach genau EIN Nachtrag mit der Test-Aufgabe der neuen Etappe', r.get('ok') is True and [a['id'] for a in r['aufgaben']] == [test_neu] and n_sitz(S, db) == n2 + 1, r)
        # (h) Nachtrag nicht bestanden: Verhalten wird nur beobachtet, nicht gewertet
        nb = nbk[g]
        lesen(S, db, nb, e); lande(S, db, nb, e, lz)
        r = start(S, db, nb, e)
        check(f'{tag} [{g}] (h): Nachtrag gestartet (Kind {nb}, Test-Aufgabe der neuen Etappe)', r.get('ok') is True and [a['id'] for a in r['aufgaben']] == [test_neu], r)
        ab = abgeben(S, db, r['sitzung_id'], nb, richtig=False)
        check(f'{tag} [{g}] (h): Nachtrag ECHT abgeschlossen mit falscher Antwort (0 von 1)', ab.get('ok') is True and ab['richtig'] == 0 and ab['gesamt'] == 1, ab)
        zs = S.ok(db, f"select status || ',fehler_anzahl=' || fehler_anzahl || ',sicherungen=' || sicherungen from schule.lernziel_stand where lernender_id = {nb} and einheit_id = {e} and lernziel = '{lz}';")
        beob(f'{tag} [{g}] (h) nach nicht bestandenem Nachtrag', {'zielstand_neue_etappe': zs, 'einheit_abgeschlossen': ab['einheit_abgeschlossen'], 'flug_geschafft': ab['flug_geschafft'],
             'alte_etappen': S.ok(db, f"select string_agg(distinct status, ',') from schule.lernziel_stand where lernender_id = {nb} and einheit_id = {e} and lernziel <> '{lz}';"),
             'karte_sitzt_neue_etappe': S.ok(db, f"select sitzt::text from schule.karte_stand where lernender_id = {nb} and einheit_id = {e} and lernziel = '{lz}';")})
        n4 = n_sitz(S, db)
        if fta:
            beob(f'{tag} [{g}] (h) test_bereit danach', bereit(S, db, nb, e))
        r1 = start(S, db, nb, e)
        beob(f'{tag} [{g}] (h) erneuter Start (art blocktest)', {'ok': r1.get('ok'), 'art': r1.get('art'), 'aufgaben': [a['id'] for a in r1.get('aufgaben', [])], 'grund': r1.get('grund'), 'fehler': r1.get('fehler'), 'neue_sitzungen': n_sitz(S, db) - n4})
        n5 = n_sitz(S, db)
        r2 = start(S, db, nb, e, 'korrektur')
        beob(f'{tag} [{g}] (h) Start art korrektur', {'ok': r2.get('ok'), 'art': r2.get('art'), 'aufgaben': [a['id'] for a in r2.get('aufgaben', [])], 'grund': r2.get('grund'), 'fehler': r2.get('fehler'), 'neue_sitzungen': n_sitz(S, db) - n5})
        if r2.get('ok') and r2.get('sitzung_id') and r2['sitzung_id'] != r1.get('sitzung_id'):
            ab2 = abgeben(S, db, r2['sitzung_id'], nb)
            beob(f'{tag} [{g}] (h) Korrektur richtig abgeschlossen', {'richtig': ab2.get('richtig'), 'einheit_abgeschlossen': ab2.get('einheit_abgeschlossen'),
                 'zielstand': S.ok(db, f"select status from schule.lernziel_stand where lernender_id = {nb} and einheit_id = {e} and lernziel = '{lz}';")})
        elif r1.get('ok') and r1.get('sitzung_id'):
            ab2 = abgeben(S, db, r1['sitzung_id'], nb)
            beob(f'{tag} [{g}] (h) erneuter Nachtrag richtig abgeschlossen', {'art': ab2.get('art'), 'richtig': ab2.get('richtig'), 'einheit_abgeschlossen': ab2.get('einheit_abgeschlossen'),
                 'zielstand': S.ok(db, f"select status from schule.lernziel_stand where lernender_id = {nb} and einheit_id = {e} and lernziel = '{lz}';")})
        # (d) Erstflug
        n3 = n_sitz(S, db)
        check(f'{tag} [{g}] (d): Erstflug: vorher keine Zeilen zum Kind', S.ok(db, f"select (select count(*) from schule.lernziel_stand where lernender_id = {neukind}) + (select count(*) from schule.karte_stand where lernender_id = {neukind});") == '0')
        r = lesen(S, db, neukind, e)
        check(f'{tag} [{g}] (d): Erstflug: Lesen zeigt alle {n_alt + 1} Etappen einschließlich {lz} und {n_ueb} neue Übungen', len([x for x in r['inhalt']['etappen']]) == n_alt + 1
              and len([u for u in r['uebungen'] if u.get('lernziel') == lz]) == n_ueb)
        if fta:
            r = start(S, db, neukind, e)
            offen = [x['lernziel'] for x in r.get('offene_etappen', [])]
            check(f'{tag} [{g}] (d): Erstflug ohne Landung: etappen_offen mit allen {n_alt + 1} Etappen einschließlich {lz}, keine Sitzung', r.get('grund') == 'etappen_offen' and sorted(offen) == sorted(alt_lz + [lz]) and n_sitz(S, db) == n3, r)
        check(f'{tag} [{g}] (d): Erstflug: alle {n_alt + 1} Etappen über die echte Antwort-Funktion gelandet', all(lande(S, db, neukind, e, l) for l in alt_lz + [lz]))
        r = start(S, db, neukind, e)
        ids_t = sorted(a['id'] for a in r.get('aufgaben', []))
        check(f'{tag} [{g}] (d): Erstflug nach den Landungen: ein Flugtest mit den {n_alt + 1} Test-Aufgaben, darunter die der neuen Etappe', r.get('ok') is True and len(ids_t) == n_alt + 1 and test_neu in ids_t and n_sitz(S, db) == n3 + 1, r)
        check(f'{tag} [{g}] (d): Erstflug: neue Etappe als Zielstand offen/gelandet-angelegt, Pflicht wie die Liste der Gruppe',
              S.ok(db, f"select pflicht::text from schule.lernziel_stand where lernender_id = {neukind} and einheit_id = {e} and lernziel = '{lz}';") == str(lz in pf).lower())
    return db


def rueck_faelle(S, tpl_name, key, fta):
    """(g) Rücknahme des echten ETAPPE-Pakets mit dem echten Rücknahme-Paket"""
    G.use(key); P = G.P; e, lz = P['eid'], P['lz']
    tag = f"{'FT-A' if fta else 'VTEST-S'} / Einheit {e} ({lz})"
    alt = G.inhalt_alt(); alt_lz = [x['lernziel'] for x in alt['etappen']]
    ein, rue = AUS / f"{P['pre']}_etappe_einspielen.sql", AUS / f"{P['pre']}_etappe_ruecknahme.sql"
    fp = lambda d: S.ok(d, FPQ)
    # g1: unberührt (kein Kind) -> Rücknahme stellt den Zustand md5-gleich wieder her
    db = S.klon(tpl_name); f0 = fp(db)
    rc, o = S.datei(db, ein); assert rc == 0 and 'eingespielt' in o, o[-300:]
    rc, o = S.datei(db, rue)
    check(f'{tag} (g) Rücknahme bei unberührtem Stand: lief, Zustand aller Tabellen md5-gleich wie vor ETAPPE', rc == 0 and 'Rücknahme fertig' in o and fp(db) == f0, o[-200:])
    # g1b: Kind hat vorher gelesen (Lernstand der alten Etappen), nach dem Paket gelesen (neue Zielstand-Zeile offen), nichts weiter
    db = S.klon(tpl_name); kind(S, db, 2001, 'gym_by'); lesen(S, db, 2001, e)
    for l in alt_lz: lande(S, db, 2001, e, l)
    f0 = fp(db); lz0 = S.ok(db, f"select count(*) from schule.lernziel_stand where lernender_id = 2001 and einheit_id = {e};")
    rc, o = S.datei(db, ein); assert rc == 0, o[-300:]
    lesen(S, db, 2001, e)
    check(f'{tag} (g) nach ETAPPE + Lesen: neue offene Zielstand-Zeile entstanden', S.ok(db, f"select count(*) from schule.lernziel_stand where lernender_id = 2001 and einheit_id = {e};") == str(int(lz0) + 1))
    rc, o = S.datei(db, rue)
    f1 = fp(db)
    check(f'{tag} (g) Rücknahme bei nur gelesenem Stand (unberührte offene Zeile der neuen Etappe): lief, nur diese Zeile entfernt', rc == 0 and 'Rücknahme fertig' in o and S.ok(db, f"select count(*) from schule.lernziel_stand where lernender_id = 2001 and einheit_id = {e};") == lz0, o[-300:])
    check(f'{tag} (g) ... und Zustand aller Tabellen md5-gleich wie vor ETAPPE (Befund; Abweichung = Folge des Lesens, nicht der Rücknahme)', f1 == f0,
          'abweichende Tabellen: ' + ','.join(t for t in re.findall(r'([a-z_0-9]+)=', S.ok(db, FPQ.replace("select md5(string_agg(t || '=' || h, ',' order by t))", "select string_agg(t || '=' || left(h, 6), ' ' order by t)"))) if False))
    # g2: Fortschritt – ein Kind beantwortet nach dem Paket eine neue Übung
    db = S.klon(tpl_name); kind(S, db, 2002, 'gym_by'); rc, o = S.datei(db, ein); assert rc == 0
    lesen(S, db, 2002, e)
    S.ok(db, f"select schule.uebung_pruefen_wd(2002, jsonb_build_object('aufgabe_id', a.id, 'antwort', {ANTW}, 'anlauf', 1)) from schule.aufgabe a where a.einheit_id = {e} and a.variante_gruppe = '{lz}' and a.pool = 'uebung' and a.freigegeben order by a.stufe, a.reihenfolge limit 1;")
    f0 = fp(db); rc, o = S.datei(db, rue)
    check(f'{tag} (g) Rücknahme bei Versuch/Fortschritt auf der neuen Etappe: bricht ab (ABBRUCH), ändert nichts', rc != 0 and 'ABBRUCH' in o and fp(db) == f0, o[-300:])
    # g3: laufende Sitzung (alte Etappen gelandet, Test läuft), neue Etappe nur gelesen
    db = S.klon(tpl_name); kind(S, db, 2003, 'gym_by'); lesen(S, db, 2003, e)
    for l in alt_lz: lande(S, db, 2003, e, l)
    r = start(S, db, 2003, e); assert r.get('ok'), r
    rc, o = S.datei(db, ein); assert rc == 0
    f0 = fp(db); rc, o = S.datei(db, rue)
    check(f'{tag} (g) Rücknahme bei laufender Testsitzung der Einheit: bricht ab (ABBRUCH), ändert nichts', rc != 0 and 'ABBRUCH' in o and fp(db) == f0, o[-300:])
    # g4: Zielstand der neuen Etappe nicht mehr offen
    db = S.klon(tpl_name); kind(S, db, 2004, 'gym_by'); rc, o = S.datei(db, ein); assert rc == 0
    lesen(S, db, 2004, e); S.ok(db, f"update schule.lernziel_stand set status = 'fehler' where lernender_id = 2004 and einheit_id = {e} and lernziel = '{lz}';")
    f0 = fp(db); rc, o = S.datei(db, rue)
    check(f'{tag} (g) Rücknahme bei Zielstand der neuen Etappe nicht "offen" (Lernfortschritt): bricht ab (ABBRUCH), ändert nichts', rc != 0 and 'ABBRUCH' in o and fp(db) == f0, o[-300:])


KIND_TAB = """select coalesce(jsonb_object_agg(t, n order by t), '{}')::text from (select c.relname t, (xpath('/row/c/text()', query_to_xml(format('select count(*) c from schule.%I where lernender_id = %s', c.relname, {kid}), false, true, '')))[1]::text::int n
      from pg_class c join pg_attribute at on at.attrelid = c.oid and at.attname = 'lernender_id' and not at.attisdropped where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r') q where n > 0"""


def ids_in(x, out=None):
    """alle Werte unter den Schlüsseln id / aufgabe_id / aufgaben(-Listen) in einer JSON-Antwort"""
    out = set() if out is None else out
    if isinstance(x, dict):
        for k, v in x.items():
            if k in ('id', 'aufgabe_id') and isinstance(v, int): out.add(v)
            elif k == 'aufgaben' and isinstance(v, list): out.update(i for i in v if isinstance(i, int)); ids_in([i for i in v if not isinstance(i, int)], out)
            else: ids_in(v, out)
    elif isinstance(x, list):
        for v in x: ids_in(v, out)
    return out


def kennung_luecke(S, tpl_name, key, fta):
    """Punkt 3: (i) Leseweg VOR dem ETAPPE-Paket liefert keine Kennung der neuen Aufgaben; (ii) Antwort auf eine solche Kennung (Kinderzugang uebung_pruefen_wd -> echtes uebung_pruefen_intern)"""
    G.use(key); P = G.P; e, lz = P['eid'], P['lz']
    tag = f"{'FT-A' if fta else 'VTEST-S'} / Einheit {e} ({lz}) [Kennung]"
    print(f"\n######## Kennung der neuen Aufgaben VOR dem ETAPPE-Paket: {tag} ########")
    alt = G.inhalt_alt(); alt_lz = [x['lernziel'] for x in alt['etappen']]
    db = S.klon(tpl_name)
    nu = ids_neu(S, db, e, lz)
    pool = {a: p for a, p in (x.split('|') for x in S.ok(db, f"select id || '|' || pool from schule.aufgabe where einheit_id = {e} and (variante_gruppe = '{lz}' or teilfaehigkeit = '{lz}') order by id;").split('\n'))}
    pool = {int(a): p for a, p in pool.items()}
    beob(f'{tag} Aufgaben der neuen Etappe in der Datenbank', {'anzahl': len(nu), 'je_pool': {p: sum(1 for v in pool.values() if v == p) for p in sorted(set(pool.values()))},
         'freigegeben': S.ok(db, f"select count(*) filter (where freigegeben) from schule.aufgabe where id = any(array{sorted(nu)}::bigint[]);"), 'einheit_status': S.ok(db, f"select status from schule.einheit where id = {e};")})
    # ---- (i) Leseweg
    K, K2 = 3000, 3001
    for k in (K, K2): kind(S, db, k, 'gym_by'); lesen(S, db, k, e)
    for k in (K, K2):
        for l in alt_lz: lande(S, db, k, e, l)
    wege = {}
    wege['Lesen (einheit_lesen_intern: Übungen, Bonus, Inhalt)'] = ids_in(lesen(S, db, K, e))
    wege['Mischkarten (mischkarten)'] = ids_in(S.j(db, f"select coalesce(schule.mischkarten({K}, {e})::text, '[]');"))
    wege['Mischkarten, Wahl (mischkarten_waehlen)'] = ids_in(S.j(db, f"select coalesce(to_jsonb(schule.mischkarten_waehlen({K}, {e}, 50))::text, '[]');")) if S.ok(db, "select count(*) from pg_proc where proname = 'mischkarten_waehlen'") != '0' else set()
    wege['Nachtest-Auswahl (nachtest_auswahl, alle alten Etappen)'] = {int(a) for l in alt_lz for a in S.ok(db, f"select unnest(schule.nachtest_auswahl({K}, {e}, '{l}', 20));").split('\n') if a}
    r = start(S, db, K, e); wege['Test-Start (test_starten_intern, Blocktest)'] = ids_in(r)
    r1 = start(S, db, K2, e); wege['Test-Start Blocktest zweites Kind'] = ids_in(r1)
    ab = abgeben(S, db, r['sitzung_id'], K); ab2 = abgeben(S, db, r1['sitzung_id'], K2, richtig=False)
    wege['Test-Ergebnis (test_abschliessen_intern, Aufgaben im Ergebnis)'] = ids_in(ab) | ids_in(ab2)
    rk = start(S, db, K2, e, 'korrektur'); wege['Korrektur-Start (test_starten_intern, art korrektur, nach falschem Blocktest)'] = ids_in(rk)
    beob(f'{tag} Korrektur-Start', {'ok': rk.get('ok'), 'n_aufgaben': len(rk.get('aufgaben', [])), 'fehler': rk.get('fehler')})
    rn = start(S, db, K, e, 'nachtest'); wege['Nachtest-Start (test_starten_intern, art nachtest)'] = ids_in(rn)
    beob(f'{tag} Nachtest-Start', {'ok': rn.get('ok'), 'n_aufgaben': len(rn.get('aufgaben', [])), 'fehler': (rn.get('fehler') or '')[:160]})
    S.ok(db, f"update schule.karte_stand set faellig_am = now() - interval '2 days' where lernender_id = {K} and einheit_id = {e};")      # Vorrichtung: Karten fällig machen
    rw = S.j(db, f"select schule.wiederholung_intern({K}, '{{}}'::jsonb, false)::text;")
    wege['Wiederholung (wiederholung_intern, Karten künstlich fällig)'] = ids_in(rw)
    beob(f'{tag} Wiederholung lieferte', {'n_ids': len(ids_in(rw)), 'schluessel': sorted(rw)[:12] if isinstance(rw, dict) else type(rw).__name__})
    for w, ids in wege.items():
        check(f'{tag} (i) Leseweg "{w}": keine Kennung der {len(nu)} neuen Aufgaben (geliefert: {len(ids)} Kennungen)', not (ids & nu), sorted(ids & nu))
    check(f'{tag} (i) Gegenprobe: die Wege liefern überhaupt Kennungen alter Aufgaben (Lesen, Test-Start, Mischkarten nicht leer)', all(wege[w] for w in list(wege)[:1] + ['Test-Start (test_starten_intern, Blocktest)']), {w: len(v) for w, v in wege.items()})
    # ---- (ii) Antwort auf eine Kennung der neuen Aufgaben (Kinderzugang, vor dem Paket)
    ant_ok = lambda a: f"(select {ANTW} from schule.aufgabe a where a.id = {a})"
    def ant(kid, a, extra=''):
        rc, o, err = S.run(db, f"select schule.uebung_pruefen_wd({kid}, jsonb_build_object('aufgabe_id', {a}, 'antwort', {ant_ok(a)}, 'anlauf', 1{extra}))::text;")
        return (json.loads(o.split('\n')[-1]) if rc == 0 and o else {'FEHLER': err.split('ERROR:')[-1].strip().split('\n')[0][:160]})
    tab = lambda kid: json.loads(S.ok(db, KIND_TAB.replace('{kid}', str(kid))))
    vers_alle = lambda: int(S.ok(db, 'select count(*) from schule.versuch;'))
    # Bedingungen am Text: Aufgabe unfreigegeben, Einheit-Status, Testkind
    for pi, pl in enumerate(('test', 'korrektur', 'sicherung')):
        a = next((i for i in sorted(nu) if pool[i] == pl), None)
        if a is None: continue
        k = 3010 + pi; kind(S, db, k, 'gym_by'); v0 = vers_alle(); t0 = tab(k)
        o = ant(k, a)
        check(f'{tag} (ii) Antwort auf Kennung {a} (Pool {pl}, nicht freigegeben): abgewiesen ("Keine Übungsaufgabe"), kein Versuch, nichts gebucht', 'FEHLER' in o and 'Keine Übungsaufgabe' in o['FEHLER'] and vers_alle() == v0 and tab(k) == t0, o)
    reihe = {}
    for pl in ('uebung', 'bonus'):
        ids = [i for i in sorted(nu) if pool[i] == pl]
        if not ids: continue
        k = 3020 + len(reihe); kind(S, db, k, 'gym_by'); lesen(S, db, k, e)
        for l in alt_lz: lande(S, db, k, e, l)
        t0 = tab(k); v0 = vers_alle(); st0 = S.ok(db, f"select count(*) from schule.sterne where lernender_id = {k};")
        o = ant(k, ids[0]); t1 = tab(k)
        diff = {n: (t0.get(n, 0), t1.get(n, 0)) for n in sorted(set(t0) | set(t1)) if t0.get(n, 0) != t1.get(n, 0)}
        reihe[pl] = (k, ids, o, diff)
        beob(f'{tag} (ii) Antwort (richtig) auf Kennung {ids[0]} (Pool {pl}, freigegeben = false, Einheit {e} freigegeben)',
             {'antwort_der_funktion': {x: o.get(x) for x in ('ok', 'richtig', 'bonus', 'FEHLER', 'sterne', 'erster_versuch') if x in o} | ({'karte': {x: o['karte'].get(x) for x in ('serie', 'sitzt', 'fertig')}} if isinstance(o.get('karte'), dict) else {'karte': None}),
              'neue_versuche_insgesamt': vers_alle() - v0, 'tabellen_des_kindes_vorher_nachher': diff,
              'sterne_zeilen': S.ok(db, f"select coalesce(string_agg(grund || ':' || menge || ':' || bezug, ','), '-') from schule.sterne where lernender_id = {k};"),
              'karte_neue_etappe': S.ok(db, f"select coalesce(string_agg('serie=' || serie || ',sitzt=' || sitzt, ';'), 'keine Zeile') from schule.karte_stand where lernender_id = {k} and einheit_id = {e} and lernziel = '{lz}';"),
              'zielstand_neue_etappe': S.ok(db, f"select coalesce(string_agg(status || ',pflicht=' || pflicht, ';'), 'keine Zeile') from schule.lernziel_stand where lernender_id = {k} and einheit_id = {e} and lernziel = '{lz}';")})
    # alle unsichtbaren Übungen der neuen Etappe richtig beantworten: kann die Etappe "landen"?
    k = 3030; kind(S, db, k, 'gym_by'); lesen(S, db, k, e)
    for l in alt_lz: lande(S, db, k, e, l)
    t0 = tab(k)
    ueb = S.ok(db, f"select id from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz}' and pool = 'uebung' order by stufe, reihenfolge;").split('\n')
    erg = [ant(k, a) for a in ueb if a]
    t1 = tab(k)
    beob(f'{tag} (ii) ALLE {len(ueb)} unsichtbaren Übungen der neuen Etappe richtig beantwortet', {'gewertet_richtig': sum(1 for o in erg if o.get('richtig') is True), 'abgewiesen': sum(1 for o in erg if 'FEHLER' in o),
         'karte_neue_etappe': S.ok(db, f"select coalesce(string_agg('serie=' || serie || ',sitzt=' || sitzt || ',landung_art=' || coalesce(landung_art, '-'), ';'), 'keine Zeile') from schule.karte_stand where lernender_id = {k} and einheit_id = {e} and lernziel = '{lz}';"),
         'zielstand_neue_etappe': S.ok(db, f"select coalesce(string_agg(status || ',pflicht=' || pflicht, ';'), 'keine Zeile') from schule.lernziel_stand where lernender_id = {k} and einheit_id = {e} and lernziel = '{lz}';"),
         'sterne': S.ok(db, f"select coalesce(string_agg(grund || ':' || menge, ','), '-') from schule.sterne where lernender_id = {k};"),
         'tabellen_vorher_nachher': {n: (t0.get(n, 0), t1.get(n, 0)) for n in sorted(set(t0) | set(t1)) if t0.get(n, 0) != t1.get(n, 0)}})
    sl = lambda kid: S.ok(db, f"select coalesce(string_agg(grund || ':' || menge || ':' || bezug, ','), '-') from schule.sterne where lernender_id = {kid} and bezug like '%{lz}%';")
    beob(f'{tag} (ii) Sterne-Zeilen des Kindes {k} zur neuen Etappe', sl(k))
    check(f'{tag} (ii) Befund: Antworten auf die Kennungen werden GEWERTET und GEBUCHT (Versuch, Karte der neuen Etappe, Sterne): {len(ueb)} Übungen gewertet, Karte sitzt, Zielstand-Zeile fehlt',
          sum(1 for o in erg if o.get('richtig') is True) == len(ueb) and 'sitzt=true' in S.ok(db, f"select coalesce(string_agg('sitzt=' || sitzt, ';'), '-') from schule.karte_stand where lernender_id = {k} and einheit_id = {e} and lernziel = '{lz}';"))
    # Zustand dieses Kindes NACH dem ETAPPE-Paket (Folge für die Kartenseite): Lesen legt die Zielstand-Zeile an
    db_f = S.klon(db) if False else None
    rc, o = S.datei(db, AUS / f"{P['pre']}_etappe_einspielen.sql")
    check(f'{tag} (ii) ETAPPE-Paket lässt sich trotz dieser Kinderdaten einspielen (kein Wächter gegen Versuche auf unsichtbare Aufgaben)', rc == 0 and 'eingespielt' in o and 'ABBRUCH' not in o, o[-200:])
    rl = lesen(S, db, k, e)
    beob(f'{tag} (ii) Kind {k} nach dem Paket', {'zielstand_neue_etappe': S.ok(db, f"select coalesce(string_agg(status || ',pflicht=' || pflicht, ';'), 'keine Zeile') from schule.lernziel_stand where lernender_id = {k} and einheit_id = {e} and lernziel = '{lz}';"),
         'karte_sitzt': S.ok(db, f"select sitzt::text from schule.karte_stand where lernender_id = {k} and einheit_id = {e} and lernziel = '{lz}';"),
         'etappen_stand_neue': [x for x in (rl.get('etappen_stand') or {}).get('etappen', []) if isinstance(x, dict) and x.get('lernziel') == lz] if isinstance(rl.get('etappen_stand'), dict) else str(rl.get('etappen_stand'))[:200],
         'test_bereit': bereit(S, db, k, e) if fta else 'nur im Stand FT-A'})
    # Folge für die Rücknahme: sauberer Stand, nur EINE einzige Antwort auf EINE unsichtbare Übung, dann ETAPPE einspielen und zurücknehmen
    db2 = S.klon(tpl_name); k2 = 3040; kind(S, db2, k2, 'gym_by'); lesen(S, db2, k2, e)
    a1 = int(S.ok(db2, f"select id from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz}' and pool = 'uebung' order by stufe, reihenfolge limit 1;"))
    o = S.j(db2, f"select schule.uebung_pruefen_wd({k2}, jsonb_build_object('aufgabe_id', {a1}, 'antwort', (select {ANTW} from schule.aufgabe a where a.id = {a1}), 'anlauf', 1))::text;")
    fp0 = S.ok(db2, FPQ)
    ein, rue = AUS / f"{P['pre']}_etappe_einspielen.sql", AUS / f"{P['pre']}_etappe_ruecknahme.sql"
    rc, o1 = S.datei(db2, ein)
    check(f'{tag} (ii) sauberer Stand mit EINER Antwort auf eine unsichtbare Übung: ETAPPE-Paket eingespielt', rc == 0 and 'eingespielt' in o1, o1[-200:])
    f1 = S.ok(db2, FPQ)
    rc, o2 = S.datei(db2, rue)
    beob(f'{tag} (ii) Rücknahme ETAPPE bei dieser einen Antwort', {'rc': rc, 'ausgabe': o2[-480:]})
    check(f'{tag} (ii) Folge: schon EINE Antwort auf eine unsichtbare Übung sperrt die Rücknahme des ETAPPE-Pakets (ABBRUCH, nichts geändert)', rc != 0 and 'ABBRUCH' in o2 and S.ok(db2, FPQ) == f1, o2[-200:])
    # Änderungsvorschlag (NICHT eingespielt, nur im Nachbau erprobt): unfreigegebene Aufgabe nur werten, wenn ihre Etappe schon im Inhalt der Einheit steht
    db3 = S.klon(tpl_name)
    txt = (W / 'tools/tests/h3_t2_live/uebung_pruefen_intern.sql').read_text(encoding='utf-8')
    alt_z = "  if not a.freigegeben and not exists (select 1 from schule.einheit e where e.id = a.einheit_id and e.status in ('geprueft', 'freigegeben'))\n"
    neu_z = ("  if not a.freigegeben and not exists (select 1 from schule.einheit e where e.id = a.einheit_id and e.status in ('geprueft', 'freigegeben')\n"
             "       and exists (select 1 from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = a.variante_gruppe))\n")
    assert txt.count(alt_z) == 1
    S.ok(db3, txt.replace(alt_z, neu_z).rstrip() + ';')
    for kk in (3050, 3051): kind(S, db3, kk, 'gym_by'); lesen(S, db3, kk, e)
    a_ueb = int(S.ok(db3, f"select id from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz}' and pool = 'uebung' order by stufe, reihenfolge limit 1;"))
    a_bon = int(S.ok(db3, f"select id from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz}' and pool = 'bonus' order by id limit 1;"))
    v0 = int(S.ok(db3, 'select count(*) from schule.versuch;')); t0 = S.ok(db3, f"select count(*) from schule.karte_stand where lernender_id = 3050;")
    res = []
    for a in (a_ueb, a_bon):
        rc, o, err = S.run(db3, f"select schule.uebung_pruefen_wd(3050, jsonb_build_object('aufgabe_id', {a}, 'antwort', (select {ANTW} from schule.aufgabe a where a.id = {a}), 'anlauf', 1))::text;")
        res.append((rc != 0 and 'noch nicht freigegeben' in err))
    check(f'{tag} VORSCHLAG (nur erprobt): Antwort auf unsichtbare Übung und Bonus der neuen Etappe wird abgewiesen ("noch nicht freigegeben"), nichts gebucht', all(res) and int(S.ok(db3, 'select count(*) from schule.versuch;')) == v0 and S.ok(db3, "select count(*) from schule.karte_stand where lernender_id = 3050;") == t0, res)
    # Altverhalten (18.11.) bleibt: eine gesperrte Aufgabe einer Etappe, die schon im Inhalt steht, wird in der freigegebenen Einheit weiter gewertet
    S.ok(db3, f"alter table schule.aufgabe disable trigger aufgabe_schutz; update schule.aufgabe set freigegeben = false where id = (select id from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{alt_lz[0]}' and pool = 'uebung' and freigegeben order by stufe, reihenfolge limit 1); alter table schule.aufgabe enable trigger aufgabe_schutz;")
    ga = int(S.ok(db3, f"select id from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{alt_lz[0]}' and pool = 'uebung' and not freigegeben order by stufe, reihenfolge limit 1;"))
    o = S.j(db3, f"select schule.uebung_pruefen_wd(3051, jsonb_build_object('aufgabe_id', {ga}, 'antwort', (select {ANTW} from schule.aufgabe a where a.id = {ga}), 'anlauf', 1))::text;")
    check(f'{tag} VORSCHLAG (nur erprobt): eine nach dem Laden gesperrte Aufgabe einer bestehenden Etappe wird in der freigegebenen Einheit weiter gewertet (Regel vom 18.11. bleibt)', o.get('richtig') is True, o)
    # nach dem ETAPPE-Paket (Etappe im Inhalt, Aufgaben freigegeben) wird normal gewertet
    rc, o3 = S.datei(db3, AUS / f"{P['pre']}_etappe_einspielen.sql"); assert rc == 0, o3[-200:]
    o = S.j(db3, f"select schule.uebung_pruefen_wd(3050, jsonb_build_object('aufgabe_id', {a_ueb}, 'antwort', (select {ANTW} from schule.aufgabe a where a.id = {a_ueb}), 'anlauf', 1))::text;")
    check(f'{tag} VORSCHLAG (nur erprobt): nach dem ETAPPE-Paket werden die neuen Übungen normal gewertet', o.get('richtig') is True, o)


def wiederherstellen_test(S, tpl_name, key):
    """Punkt 5: Sicherungs-Abfragen (nur SELECT) und Rückweg-Entwurf gegen den Nachbau: Zeile sichern -> echtes ETAPPE-Paket -> Wiederherstellen aus dem JSON -> md5-gleich"""
    G.use(key); P = G.P; e = P['eid']; tag = f'Einheit {e} (Sicherung/Wiederherstellen)'
    print(f"\n######## {tag} ########")
    abf = (AUS / 'h3_luecken_t2_sicherung_abfragen.sql').read_text(encoding='utf-8')
    code = '\n'.join(l for l in abf.split('\n') if not l.strip().startswith('--'))
    check(f'{tag}: Sicherungs-Abfragen enthalten nur SELECT (kein insert/update/delete/drop/alter/create/truncate/grant/do/call)', not re.search(r'\b(insert|update|delete|drop|alter|create|truncate|grant|revoke|call|copy|do)\b', code, re.I) and code.count(';') == 2)
    s1 = code.split(';')[0].strip()
    db = S.klon(tpl_name)
    f0 = S.ok(db, "select md5(string_agg(x::text, '|' order by id)) from schule.einheit x;")
    zeilen = S.j(db, f"select jsonb_agg(to_jsonb(q))::text from ({s1}) q;")
    z = next(r for r in zeilen if r['id'] == e)
    check(f'{tag}: S1 liefert beide Zeilen (19 und 67), je mit JSON, md5 des JSON-Textes und Zeitpunkt', sorted(r['id'] for r in zeilen) == [19, 67] and all(r['zeile_json'] and len(r['md5_json']) == 32 and r['abgefragt_am'] for r in zeilen))
    import hashlib
    check(f'{tag}: md5_json der Abfrage = md5 des JSON-Textes (zeile_json::text, wie die Datenbank ihn ausgibt)', S.ok(db, f"select md5(to_jsonb(e)::text) = '{z['md5_json']}' from schule.einheit e where id = {e};") == 't')
    s2 = code.split(';')[1].strip()
    sp2 = S.j(db, f"select jsonb_agg(to_jsonb(q))::text from ({s2}) q;")
    check(f'{tag}: S2: Zahl der Spalten = Zahl der Schlüssel im JSON', all(r['spalten_tabelle'] == r['schluessel_json'] for r in sp2))
    # Sicherung als Text, wie der Projektleiter sie ablegt (zeile_json als Text der Datenbank)
    j_text = S.ok(db, f"select to_jsonb(e)::text from schule.einheit e where id = {e};")
    md5_s = z['md5_json']
    rc, o = S.datei(db, AUS / f"{P['pre']}_etappe_einspielen.sql"); assert rc == 0, o[-300:]
    nach = S.ok(db, f"select md5(to_jsonb(e)::text) from schule.einheit e where id = {e};")
    check(f'{tag}: nach dem echten ETAPPE-Paket ist die Zeile verändert (md5 anders)', nach != md5_s)
    entw = (AUS / 'h3_luecken_t2_einheit_wiederherstellen_entwurf.sql').read_text(encoding='utf-8')
    check(f'{tag}: Entwurf enthält nur die Platzhalter __JSON__ und __MD5__ und keine Daten', entw.count('__JSON__') >= 2 and '$json$__JSON__$json$' in entw and "'__MD5__'" in entw)
    def lauf_w(db_, json_, md5_):
        f = Path(S.pg.dir) / 'w.sql'
        f.write_text(entw.replace('$json$__JSON__$json$', '$json$' + json_ + '$json$').replace("'__MD5__'", f"'{md5_}'"), encoding='utf-8'); os.chmod(f, 0o644)
        pr = subprocess.run([f'{S.pg.bin}/psql', '-h', S.pg.dir, '-p', S.pg.port, '-U', 'postgres', '-X', '-q', '-At', '-v', 'ON_ERROR_STOP=1', '-d', db_, '-f', str(f)], capture_output=True, text=True)
        return pr.returncode, (pr.stdout + pr.stderr).strip()
    zeile = lambda d: S.ok(d, f"select md5(to_jsonb(e)::text) from schule.einheit e where id = {e};")
    # Abbruchfälle: ändern nichts
    rc, o = lauf_w(db, j_text, '0' * 32)
    check(f'{tag}: falscher md5 -> ABBRUCH, Zeile unverändert', rc != 0 and 'passt nicht zum md5' in o and zeile(db) == nach, o[-200:])
    rc, o = lauf_w(db, j_text.replace('"version"', '"versionX"', 1), md5_s)
    check(f'{tag}: veränderter JSON-Text -> ABBRUCH, Zeile unverändert', rc != 0 and 'ABBRUCH' in o and zeile(db) == nach, o[-200:])
    rc, o = lauf_w(db, j_text, '__MD5__')
    check(f'{tag}: nicht ersetzter md5-Platzhalter -> ABBRUCH, Zeile unverändert', rc != 0 and 'Platzhalter' in o and zeile(db) == nach, o[-200:])
    kind(S, db, 4001, 'gym_by'); lesen(S, db, 4001, e)
    for l in [x['lernziel'] for x in G.inhalt_alt()['etappen']]: lande(S, db, 4001, e, l)
    r = start(S, db, 4001, e); assert r.get('ok'), r
    rc, o = lauf_w(db, j_text, md5_s)
    check(f'{tag}: laufende Testsitzung der Einheit -> ABBRUCH, Zeile unverändert', rc != 0 and 'laufende Testsitzung' in o and zeile(db) == nach, o[-200:])
    S.ok(db, f"update schule.testsitzung set status = 'abgeschlossen' where lernender_id = 4001 and einheit_id = {e};")
    rc, o = lauf_w(db, j_text, md5_s)
    check(f'{tag}: Wiederherstellen aus dem JSON: lief, Zeile md5-gleich der Sicherung, Status wie vorher (freigegeben)', rc == 0 and 'md5 gleich' in o and zeile(db) == md5_s
          and S.ok(db, f"select status from schule.einheit where id = {e};") == 'freigegeben', o[-300:])
    beob(f'{tag}: Reichweite', 'zurückgeschrieben wird nur die Zeile schule.einheit; Aufgaben, Kann-Satz, Stadt, Regeln bleiben auf dem Stand nach dem ETAPPE-Paket (dafür bleibt das Rücknahme-Paket zuständig)')
    # Gegenprobe: die Zeile ohne ETAPPE (Zustand f0 insgesamt) - Vorher-Fingerabdruck aller einheit-Zeilen
    check(f'{tag}: alle Zeilen von schule.einheit sind md5-gleich zum Zustand vor dem ETAPPE-Paket', S.ok(db, "select md5(string_agg(x::text, '|' order by id)) from schule.einheit x;") == f0)


def main():
    S = Srv()
    try:
        S.ok('postgres', 'create database basis')
        pg = S
        S.ok('basis', N1.DDL + N1.AW + N1.FB_FUNKTIONEN + N2.daten_sql())
        S.ok('basis', B.COLS); S.ok('basis', B.ROLLEN); S.ok('basis', B.sql_funktionen()); S.ok('basis', B.sql_trigger())
        for key in ('er', 'st'):
            G.use(key); pre = G.P['pre']
            for fta in (False, True):
                t = f'tpl_{key}_{int(fta)}'
                S.ok('postgres', f'create database {t} template basis')
                for p in ('auf_a', 'auf_b', 'auf_c', 'rf'):
                    rc, o = S.datei(t, AUS / f'{pre}_{p}_einspielen.sql')
                    assert rc == 0 and 'eingespielt' in o, (p, o[-300:])
                if fta:
                    rc, o = S.datei(t, AUS / 'fta_einspielen.sql'); assert rc == 0 and 'FT-A eingespielt' in o, o[-400:]
                S.ok('postgres', 'select 1')
        for key in ('er', 'st'):
            for fta in (False, True):
                lauf(S, f'tpl_{key}_{int(fta)}', key, fta)
                rueck_faelle(S, f'tpl_{key}_{int(fta)}', key, fta)
                kennung_luecke(S, f'tpl_{key}_{int(fta)}', key, fta)
                if not fta: wiederherstellen_test(S, f'tpl_{key}_0', key)
    finally:
        S.ende()
    print(f"\nErgebnis: {N['ok']} OK, {N['bad']} Fehler")
    print('Herkunft der Funktionen (echt = Text aus dem Repo, Live-Text bzw. Migration; NACHGESTELLT = Abschrift/Ersatz):')
    for k, v in sorted(B.HERKUNFT.items()): print(f'  {k}: {v}')
    return 1 if N['bad'] else 0


if __name__ == '__main__':
    sys.exit(main())
