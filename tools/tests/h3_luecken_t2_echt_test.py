#!/usr/bin/env python3
"""Echt-Test der Tranche 2 (Einheit 67 einheitsrate, Einheit 19 strecken): das ECHTE ETAPPE-Paket (unveränderter Dateitext, nach den echten Paketen AUF_A/B/C/RF), das Lesen der Einheit über die echte
Funktion einheit_lesen_intern (Live-Text), echtes test_starten_intern/test_bereit (VTEST-S live, danach FT-A-Paket) und echte Antwort-/Landungs-Buchung (uebung_pruefen_wd -> uebung_pruefen_intern ->
Auslöser -> karte_buchen, Live-Texte) in EINEM lokalen PostgreSQL-16-Nachbau (h3_luecken_t2_echt_nachbau.py). KEINE echte Datenbank, keine Lerndaten.
Aufruf: python3 -I tools/tests/h3_luecken_t2_echt_test.py     (endet mit OK; eigener temporärer Server, Port RB_PG_PORT, Standard 55471)

NICHT ECHT (offen ausgewiesen, siehe auch Bericht am Ende der Ausgabe):
 - Testabschluss: test_antwort_intern/test_abschliessen_intern haben im Repo keinen Ausgangstext (nur Teil-Änderungen per pg_get_functiondef-Ersetzung) -> "Test bestanden" wird durch Setzen von
   testsitzung (abgeschlossen) und lernziel_stand ('nachgewiesen') nachgestellt. Fälle, die davon abhängen, sind entsprechend gekennzeichnet.
 - lerntage_seit und sterne_regel sind Nachstellungen (Herkunft: h3_luecken_t2_echt_nachbau.HERKUNFT); sie betreffen nur die Felder nachtest und Sternezahl.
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


def bestanden(S, db, sid, kid, e, ohne=None):
    """NACHGESTELLT (kein Ausgangstext von test_abschliessen_intern im Repo): Sitzung abgeschlossen, Zielstände 'nachgewiesen'"""
    w = f" and lernziel <> '{ohne}'" if ohne else ''
    S.ok(db, f"update schule.testsitzung set status = 'abgeschlossen', abgeschlossen_am = now() where id = {sid}; "
             f"update schule.lernziel_stand set status = 'nachgewiesen' where lernender_id = {kid} and einheit_id = {e}{w};")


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
    kids = {}
    for gi, g in enumerate(gruppen):
        fertig, laufend, ansicht, neukind = 1000 + gi * 10, 1001 + gi * 10, 1002 + gi * 10, 1003 + gi * 10
        for k in (fertig, laufend, ansicht, neukind): kind(S, db, k, g)
        kids[g] = (fertig, laufend, ansicht, neukind)
        for k in (fertig, laufend):
            lesen(S, db, k, e)
            check(f'{tag} [{g}] Vorbereitung Kind {k}: alle {n_alt} alten Etappen über die echte Antwort-Funktion gelandet', all(lande(S, db, k, e, l) for l in alt_lz))
        r = start(S, db, fertig, e)
        check(f'{tag} [{g}] Vorbereitung: echter Start des Flugtests, {n_alt} Aufgaben, keine der neuen', r.get('ok') is True and len(r['aufgaben']) == n_alt and not ({a['id'] for a in r['aufgaben']} & nu), r)
        bestanden(S, db, r['sitzung_id'], fertig, e)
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
        # (c) – Abschluss nachgestellt
        if not fta: lande(S, db, fertig, e, lz)
        bestanden(S, db, r['sitzung_id'], fertig, e)
        n1 = n_sitz(S, db)
        rc, o, err = S.run(db, f"select schule.test_starten_intern({fertig}, '{{\"einheit_id\": {e}, \"art\": \"blocktest\"}}');")
        check(f'{tag} [{g}] (c) [Abschluss NACHGESTELLT]: nach Bestehen kein zweiter Nachtrag (Meldung "Der Blocktest ist schon abgeschlossen", keine neue Sitzung)', rc != 0 and 'Der Blocktest ist schon abgeschlossen' in err and n_sitz(S, db) == n1, err[-200:])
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
        bestanden(S, db, sid, laufend, e, ohne=lz)
        check(f'{tag} [{g}] (e) [Abschluss NACHGESTELLT]: nach dem Abschluss steht die neue Etappe weiter offen', S.ok(db, f"select status from schule.lernziel_stand where lernender_id = {laufend} and einheit_id = {e} and lernziel = '{lz}';") == 'offen')
        n2 = n_sitz(S, db)
        if fta:
            r = start(S, db, laufend, e)
            check(f'{tag} [{g}] (e): danach vor der Landung kein Nachtrag (etappen_offen)', r.get('grund') == 'etappen_offen' and n_sitz(S, db) == n2, r)
            lande(S, db, laufend, e, lz)
        r = start(S, db, laufend, e)
        check(f'{tag} [{g}] (e): danach genau EIN Nachtrag mit der Test-Aufgabe der neuen Etappe', r.get('ok') is True and [a['id'] for a in r['aufgaben']] == [test_neu] and n_sitz(S, db) == n2 + 1, r)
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
    finally:
        S.ende()
    print(f"\nErgebnis: {N['ok']} OK, {N['bad']} Fehler")
    print('Herkunft der Funktionen (echt = Text aus dem Repo, Live-Text bzw. Migration; NACHGESTELLT = Abschrift/Ersatz):')
    for k, v in sorted(B.HERKUNFT.items()): print(f'  {k}: {v}')
    return 1 if N['bad'] else 0


if __name__ == '__main__':
    sys.exit(main())
