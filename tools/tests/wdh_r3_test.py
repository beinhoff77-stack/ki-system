"""Test für WDH-R3 „Zurückgeben“: tools/tests/wdh_r3_einspielen.py, Migration 20261230_wdh_r3.sql, Paket/Probe/Rücknahme unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; eine do-Anweisung ohne DROP/DELETE/Trigger/Abschalten; kein Aufruf von wdh_ablegen; keine Sterne-Buchung; Standardwahl nur 272.
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten – NICHT die echte Datenbank): WD-6-Nachbau (wd6_test) mit echtem Trigger karte_wdh_ereignis; die Protokolleinträge
  entstehen mit den ECHTEN Funktionen flug_wieder_wdh und flug_wdh_zuruecknehmen aus den Migrationen (nicht von Hand gebaut). Fälle: Einträge nach Merkmalen gefunden und gegen
  die Erwartung geprüft (Abweichung, zusätzlicher Eintrag, zurückgenommener Eintrag, falsche Kind-Zuordnung = Abbruch); Wahl (nur 1001 / alle); Gründe der übersprungenen (neu gelandet,
  abgelegt, Obergrenze, kein Rücksetz-Nachweis, offene Runde, nicht mehr gelandet nach Rücknahme gesetzter Landung); Obergrenze 4; Fälligkeit nie früher (nicht fällig: Punkt + Differenz,
  fällig: ab jetzt die Differenz); keine Sterne, wdh_sprung/wdh_erlass unverändert; übt gerade, Sperrkonflikt (Karte, Rundensperre), Probe rollt zurück, Zweitlauf nichts,
  Rücknahme (nur unveränderte), echte Antworten danach (Stern normal, fünfte Wiederholung legt ab), Verträglichkeit mit WDH-R1 in beiden Reihenfolgen und mit WDH-R2.
Aufruf: python3 -I tools/tests/wdh_r3_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import wdh_r3_einspielen as E  # noqa: E402
import wdh_r1_einspielen as E1  # noqa: E402
import wdh_r1_test as R1T  # noqa: E402
import wd6_test as W6T  # noqa: E402
import cockpit_s1_test as C1T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j, fehlerzeile, funktion = C1T.text, C1T.j, C1T.fehlerzeile, C1T.funktion
karte, blocker = R1T.karte, R1T.blocker


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/wdh_r3_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    for name in ('wdh_r3_einspielen.sql', 'wdh_r3_probe.sql', 'wdh_r3_ruecknahme.sql'):
        code = ohne_kommentar((AUS / name).read_text(encoding='utf-8'))
        assert code.strip().startswith('do $wr3') and code.strip().endswith(';'), name
        assert not re.search(r'(?i)\bdrop\s+\w+|\bdelete\s+from\b|\btruncate\s|create trigger|disable trigger|wdh_ablegen|insert into schule\.sterne|update schule\.sterne', code), name
    assert E.MIGRATION.read_text(encoding='utf-8') == (AUS / 'wdh_r3_einspielen.sql').read_text(encoding='utf-8')
    code = ohne_kommentar((AUS / 'wdh_r3_einspielen.sql').read_text(encoding='utf-8'))
    assert "v_wahl bigint[] := '{272}'" in code and E.WAHL == [272], 'Standard: nur 272'
    assert 'wdh_sprung =' not in code and 'wdh_erlass =' not in code, 'wdh_sprung/wdh_erlass werden nicht geschrieben'
    print('Teil 1 bestanden: Dateien auf dem Stand, eine do-Anweisung, kein DROP/DELETE/Trigger/wdh_ablegen/Sterne, Standardwahl nur 272, Sprung/Erlass nicht geschrieben')


EXTRA3 = """
alter table schule.einheit add column if not exists version int default 1;
alter table schule.karte_stand add column if not exists gesetzt_von text;
update schule.einheit set thema_id = id * 10 where thema_id is null;   -- Flug (Thema) 100 / 110 / 120 = Einheit 10 / 11 / 12
create table schule.route_aenderung (id bigint primary key, lernender_id bigint not null, route_id bigint, akteur text, anlass text, alt_position int, neu_position int,
                                     ereignis jsonb, am timestamptz not null default now());
"""
FUNKTIONEN = (funktion('20261120_lb3_kann_wiederholen.sql', 'create or replace function schule.thema_einheit(') + '\n'
              + funktion('20261120_lb3_nachbesserung.sql', 'create or replace function schule.karte_lage(') + '\n'
              + funktion('20261120_lb3_kann_wiederholen.sql', 'create or replace function schule.flug_wieder_wdh(') + '\n'
              + funktion('20261120_lb3_nachbesserung.sql', 'create or replace function schule.flug_wdh_zuruecknehmen(') + '\n')

# Lage VOR dem Zurücksetzen. Kind 1 (Eintrag 1001, Flüge 10/11/12 über flug_wieder_wdh), Kind 2: gesetzte Etappen Flug 10 (Eintrag 1002 über flug_wdh_zuruecknehmen) und Flug 12 (1003 über flug_wieder_wdh)
LAGE_VOR = (
    karte(1, 10, 'A', 3, 'direkt') + karte(1, 10, 'B', 2, 'direkt') + karte(1, 10, 'C', 0, 'direkt')
    + karte(1, 11, 'X', 1, 'sauber') + karte(1, 11, 'Y', 4, 'direkt')
    + karte(1, 12, 'P', 3, 'direkt') + karte(1, 12, 'Q', 2, 'sauber') + karte(1, 12, 'R', 1, 'direkt')
    + karte(2, 10, 'A', 2, None, erlass=None, gesetzt=True) + karte(2, 10, 'B', 1, None, erlass=None, gesetzt=True) + karte(2, 10, 'C', 0, None, erlass=None, gesetzt=True)
    + karte(2, 12, 'P', 3, 'direkt') + karte(2, 12, 'Q', 2, 'sauber') + karte(2, 12, 'R', 1, 'direkt')
    + karte(3, 10, 'A', 2, 'direkt')
)
RESET = """
do $r$
declare v jsonb;
begin
  v := schule.flug_wieder_wdh(1, 100) || schule.flug_wieder_wdh(1, 110) || schule.flug_wieder_wdh(1, 120);
  insert into schule.route_aenderung (id, lernender_id, akteur, anlass, ereignis) values (1001, 1, 'lehrer:test', 'plan',
    jsonb_build_object('reihenfolge', '[]'::jsonb, 'entfernt', 0, 'revision', 5, 'fertig_durch_abwahl', 0, 'wieder_offen', 0, 'karten', v, 'rueckgaengig_von', null, 'karten_zurueck', 0));
  v := schule.flug_wdh_zuruecknehmen(2, 100);   -- Rücknahme „Kann er – aber wiederholen“: gesetzte, unbelegte Etappen werden wieder offen
  insert into schule.route_aenderung (id, lernender_id, akteur, anlass, ereignis) values (1002, 2, 'lehrer:test', 'plan',
    jsonb_build_object('reihenfolge', '[]'::jsonb, 'entfernt', 0, 'revision', 6, 'fertig_durch_abwahl', 0, 'wieder_offen', 1, 'karten', v, 'rueckgaengig_von', null, 'karten_zurueck', 0));
  v := schule.flug_wieder_wdh(2, 120);
  insert into schule.route_aenderung (id, lernender_id, akteur, anlass, ereignis) values (1003, 2, 'lehrer:test', 'plan',
    jsonb_build_object('reihenfolge', '[]'::jsonb, 'entfernt', 0, 'revision', 7, 'fertig_durch_abwahl', 1, 'wieder_offen', 0, 'karten', v, 'rueckgaengig_von', null, 'karten_zurueck', 0));
end $r$;
-- zwei Elemente ohne Vorstand (vorher = null, z. B. neu angelegte Etappen beim Setzen): keine Kandidaten, aber Teil von karten[]
update schule.route_aenderung set ereignis = jsonb_set(ereignis, '{karten}', (ereignis->'karten') || '[{"vorher": null, "lernziel": "N1", "einheit_id": 10}, {"vorher": null, "lernziel": "N2", "einheit_id": 11}]'::jsonb) where id = 1001;
-- Zeit zurückdrehen: Eintrag und Rücksetzen vor 9 Tagen (wdh_ab der zurückgesetzten Karten = Zeit des Eintrags, fällig am nächsten Lerntag)
update schule.route_aenderung set am = now() - interval '9 days';
update schule.karte_stand set wdh_ab = now() - interval '9 days', faellig_am = now() - interval '8 days'
 where sitzt and wdh_stufe = 0 and wdh_lerntage = 1 and lernender_id in (1, 2);
-- seither (Kind 1): 10/A eine Wiederholung bestanden (Stufe 1, nicht fällig); 10/B nichts getan (fällig); 11/X neu gelandet; 11/Y Stufe 4 erreicht; 12/P abgelegt;
-- 12/Q in der heutigen offenen Runde; 12/R wdh_ab VOR dem Eintrag (kein Nachweis, dass hier zurückgesetzt wurde)
update schule.karte_stand set wdh_stufe = 1, wdh_ab = now() - interval '1 day', wdh_lerntage = 3, faellig_am = now() + interval '2 days'
 where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';
update schule.karte_stand set sitzt_am = now() - interval '3 days' where lernender_id = 1 and einheit_id = 11 and lernziel = 'X';
update schule.karte_stand set wdh_stufe = 4, wdh_ab = now() - interval '1 day', wdh_lerntage = 30, faellig_am = now() + interval '29 days' where lernender_id = 1 and einheit_id = 11 and lernziel = 'Y';
update schule.karte_stand set wdh_stufe = 4, wdh_ab = null, wdh_lerntage = null, faellig_am = null where lernender_id = 1 and einheit_id = 12 and lernziel = 'P';
insert into schule.abgelegt values (1, 'etappe:12:P');
update schule.karte_stand set wdh_ab = now() - interval '10 days' where lernender_id = 1 and einheit_id = 12 and lernziel = 'R';
insert into schule.wdh_runde (lernender_id, tag, ziel, faellig) values (1, schule.heute_tag(1), 1, 1);
insert into schule.wdh_runde_etappe (lernender_id, tag, nr, einheit_id, lernziel) values (1, schule.heute_tag(1), 1, 12, 'Q');
-- Kind 2: Etappe 10/B nach der Rücknahme selbst wieder gelandet (neues sitzt_am); 12/P eine Wiederholung bestanden (nicht fällig), 12/Q nichts, 12/R nichts
update schule.karte_stand set sitzt = true, sitzt_am = now() - interval '2 days', wdh_stufe = 0 where lernender_id = 2 and einheit_id = 10 and lernziel = 'B';
update schule.karte_stand set wdh_stufe = 1, wdh_ab = now() - interval '2 days', wdh_lerntage = 3, faellig_am = now() + interval '1 day' where lernender_id = 2 and einheit_id = 12 and lernziel = 'P';
"""

# Erwartung zum Nachbau (Zahlen der Einträge 1001–1003, wie sie die echten Funktionen geschrieben haben)
ERW = [
    {'id': 1001, 'kind2': False, 'einheiten': [10, 11, 12], 'karten': 10, 'mit': 7, 'summe': 16, 'kopf': {'entfernt': 0}},
    {'id': 1002, 'kind2': True, 'einheiten': [10], 'karten': 3, 'mit': 2, 'summe': 3, 'kopf': {'wieder_offen': 1}},
    {'id': 1003, 'kind2': True, 'einheiten': [12], 'karten': 3, 'mit': 3, 'summe': 6, 'kopf': {'fertig_durch_abwahl': 1}},
]

KONSTANT = ("select md5(string_agg(x::text, '|' order by x::text)) from (select lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_fehler, wdh_erlass, wdh_sprung, "
            "richtig, falsch, gesetzt_am, wdh_gesetzt_am from schule.karte_stand) x;")


def am_eintrag(pg):
    return text(pg, "select to_char(am at time zone 'UTC', 'YYYY-MM-DD HH24:MI:SS') from schule.route_aenderung where id = 1001;")


def erwartung(pg):
    am = am_eintrag(pg)
    return [dict(e, am=am) for e in ERW]


def variante(pg, live, wahl, erw=None):
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'v.json').write_text(json.dumps({'live': live, 'erwartet': erw or erwartung(pg), 'wahl': wahl}), encoding='utf-8')
        p = subprocess.run([sys.executable, '-I', 'tools/tests/wdh_r3_einspielen.py', '--variante', str(Path(d) / 'v.json'), d + '/aus'], capture_output=True, text=True, cwd=str(WURZEL))
        assert p.returncode == 0, p.stderr
        return {f.name: f.read_text(encoding='utf-8') for f in (Path(d) / 'aus').iterdir()}


def aufbauen():
    """Frischer Nachbau mit Daten; liefert (pg, live-md5)."""
    pg = T.PG(T.pg_bin())
    pg.sql(W6T.nachbau_sql() + W6T.GRUND)
    pg.paket((AUS / 'wd6_einspielen.sql').read_text(encoding='utf-8'))
    pg.sql(R1T.EXTRA + funktion('20261119_la_4_kann_schon_fluege.sql', 'create or replace function schule.karte_wdh_in(') + '\n')
    pg.sql(EXTRA3 + FUNKTIONEN)
    pg.sql(LAGE_VOR)
    pg.sql(RESET)
    live = {f: text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure({E.sq(f)});") for f in E.LIVE}
    assert live == {f: text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure({E.sq(f)});") for f in E1.LIVE}
    return pg, live


def zustand(pg):
    return {(r['l'], r['e'], r['lz']): r for r in j(pg, "select jsonb_agg(jsonb_build_object('l', lernender_id, 'e', einheit_id, 'lz', lernziel, 'stufe', wdh_stufe, 'sitzt', sitzt, "
                                                         "'sprung', wdh_sprung, 'lt', wdh_lerntage, 'erlass', wdh_erlass, 'faellig', schule.karte_faellig(k), 'ab', extract(epoch from wdh_ab), "
                                                         "'fa', extract(epoch from faellig_am)))::text from schule.karte_stand k;")}


FORTSETZUNG = """
do $f$
declare k schule.karte_stand; n int;
begin
  -- 10/A (nach R3: Stufe 4) fällig machen und richtig beantworten: fünfte Wiederholung -> abgelegt, normaler Wiederholungs-Stern (nur einer)
  update schule.karte_stand set wdh_ab = now() - interval '30 days', wdh_lerntage = 1, faellig_am = now() - interval '29 days' where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';
  select * into k from schule.karte_stand where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';
  if k.wdh_stufe <> 4 or not schule.karte_faellig(k) then raise exception 'FORTSETZUNG ABBRUCH 1 Ausgangslage %', to_jsonb(k); end if;
  n := (select count(*) from schule.sterne where lernender_id = 1 and bezug like 'wdh:10:A:%');
  insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, client_id) values (1, 101, true, 0, 1, now(), 'r3a');
  if (select count(*) from schule.abgelegt where lernender_id = 1 and bezug = 'etappe:10:A') <> 1
     or (select count(*) from schule.sterne where lernender_id = 1 and bezug like 'wdh:10:A:%') <> n + 1 then raise exception 'FORTSETZUNG ABBRUCH 1 Ergebnis'; end if;
  -- 10/B (nach R3: Stufe 2, wartet) fällig machen, richtig: Stufe 3, normaler Stern, kein Erlass-Stern
  update schule.karte_stand set wdh_ab = now() - interval '30 days', wdh_lerntage = 1, faellig_am = now() - interval '29 days' where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';
  insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, client_id) values (1, 111, true, 0, 1, now(), 'r3b');
  select * into k from schule.karte_stand where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';
  if k.wdh_stufe <> 3 or (select count(*) from schule.sterne where lernender_id = 1 and bezug like 'wdh_erlass:10:B:%') <> 0
     or (select count(*) from schule.sterne where lernender_id = 1 and bezug like 'wdh:10:B:%') <> 1 then raise exception 'FORTSETZUNG ABBRUCH 2 %', to_jsonb(k); end if;
  raise exception 'FORTSETZUNG OK – 10/A fünfte Wiederholung legt ab (ein Stern); 10/B Stufe 2 -> 3 (ein Stern, kein Erlass-Stern)';
end $f$;
"""


def teil2():
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg, live = aufbauen()
    try:
        v = variante(pg, live, [1001])
        vor = zustand(pg)
        assert vor[(1, 10, 'A')]['stufe'] == 1 and vor[(1, 10, 'B')]['stufe'] == 0 and vor[(2, 10, 'A')]['sitzt'] is False, 'Nachbau-Lage: echte Funktionen haben zurückgesetzt / Landung aufgehoben'
        sterne0 = text(pg, "select count(*) || '/' || coalesce(sum(menge), 0) from schule.sterne;")
        abg0 = text(pg, "select count(*) from schule.abgelegt;")
        fix0 = text(pg, KONSTANT)
        # md5 live passt nicht zum Nachbau -> Abbruch
        assert 'nicht im geprüften Stand' in fehlerzeile(pg.paket((AUS / 'wdh_r3_einspielen.sql').read_text(encoding='utf-8'), 'ERROR:'))
        # Erwartung weicht ab -> Abbruch ohne Änderung, Tabelle nicht angelegt
        schlecht = [dict(e) for e in erwartung(pg)]; schlecht[0]['summe'] = 99
        o = fehlerzeile(pg.paket(variante(pg, live, [1001], schlecht)['wdh_r3_einspielen.sql'], 'ERROR:'))
        assert 'Eintrag 1001: Summe der Stufen 16, erwartet 99' in o, o
        schlecht = [dict(e) for e in erwartung(pg)]; schlecht[1]['karten'] = 9
        assert 'Eintrag 1002: 3 Elemente in karten[] (davon 3 mit vorher-Objekt, Rest vorher = null), erwartet 9 Elemente' in fehlerzeile(pg.paket(variante(pg, live, [1001], schlecht)['wdh_r3_einspielen.sql'], 'ERROR:'))
        schlecht = [dict(e) for e in erwartung(pg)]; schlecht[2]['kopf'] = {'wieder_offen': 5}
        assert 'Kopf' in fehlerzeile(pg.paket(variante(pg, live, [1001], schlecht)['wdh_r3_einspielen.sql'], 'ERROR:'))
        schlecht = [dict(e) for e in erwartung(pg)]; schlecht[0]['am'] = '2020-01-01 00:00:00'
        assert 'Zeit weicht ab' in fehlerzeile(pg.paket(variante(pg, live, [1001], schlecht)['wdh_r3_einspielen.sql'], 'ERROR:'))
        schlecht = [dict(e) for e in erwartung(pg)]; schlecht[0]['kind2'] = True
        assert 'gehört zu Kind-ID' in fehlerzeile(pg.paket(variante(pg, live, [1001], schlecht)['wdh_r3_einspielen.sql'], 'ERROR:'))
        assert text(pg, "select to_regclass('schule.wdh_zurueckgabe_sicherung') is null;") == 't' and zustand(pg) == vor
        # ungültige Wahl
        assert 'v_wahl ungültig' in fehlerzeile(pg.paket(variante(pg, live, [999])['wdh_r3_einspielen.sql'], 'ERROR:'))
        # zusätzlicher, unerwarteter Eintrag mit verlorener Stufe -> Abbruch
        pg.sql("insert into schule.route_aenderung (id, lernender_id, anlass, ereignis) values (1099, 1, 'plan', "
               "'{\"karten\": [{\"einheit_id\": 10, \"lernziel\": \"A\", \"vorher\": {\"wdh_stufe\": 2, \"sitzt\": true}}]}');")
        assert 'gefundene Einträge mit verlorener Stufe' in fehlerzeile(pg.paket(v['wdh_r3_einspielen.sql'], 'ERROR:'))
        pg.sql("update schule.route_aenderung set ereignis = ereignis || '{\"zurueckgenommen\": true}' where id = 1099;")
        pg.sql("update schule.route_aenderung set anlass = 'rueckgaengig' where id = 1099;")   # anderer Anlass: kein Merkmal
        pg.sql("update schule.route_aenderung set ereignis = ereignis || '{\"zurueckgenommen\": true}' where id = 1001;")
        assert 'zurückgenommen (Rückgängig)' in fehlerzeile(pg.paket(v['wdh_r3_einspielen.sql'], 'ERROR:'))
        pg.sql("update schule.route_aenderung set ereignis = ereignis - 'zurueckgenommen' where id = 1001;")
        # übt gerade -> Abbruch
        pg.sql("insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, client_id) values (1, 201, true, 0, 1, now() - interval '2 minutes', 'jetzt');")
        assert 'übt gerade' in fehlerzeile(pg.paket(v['wdh_r3_einspielen.sql'], 'ERROR:'))
        pg.sql("update schule.versuch set am = now() - interval '1 day' where client_id = 'jetzt';")
        assert zustand(pg) == vor
        # Sperrkonflikt: Karte gehalten / Rundensperre gehalten -> Abbruch nach lock_timeout, nichts geändert, Tabelle nicht angelegt
        import time
        b = blocker(pg, "update schule.karte_stand set wdh_stufe = wdh_stufe where lernender_id = 2 and einheit_id = 12 and lernziel = 'R';", 6)
        t0 = time.time(); o = fehlerzeile(pg.paket(v['wdh_r3_einspielen.sql'], 'ERROR:')); dt = time.time() - t0; b.wait()
        assert 'Sperrkonflikt' in o and 2.5 < dt < 5.5, (o, dt)
        assert zustand(pg) == vor and text(pg, "select to_regclass('schule.wdh_zurueckgabe_sicherung') is null;") == 't'
        b = blocker(pg, "select schule.wdh_runde_sperre(2);", 6)
        assert 'Sperrkonflikt' in fehlerzeile(pg.paket(v['wdh_r3_einspielen.sql'], 'ERROR:')); b.wait()
        # Buchung VOR der Sperre (Karte gehalten, committet während das Paket wartet): 10/A wird von 1 auf 3 gesetzt -> verloren 3, heute 3 -> n = 1 (Obergrenze 4)
        b = blocker(pg, "update schule.karte_stand set wdh_stufe = 3 where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';", 2)
        o = fehlerzeile(pg.paket(variante(pg, live, [1001])['wdh_r3_probe.sql'], 'ERROR:')); b.wait()
        assert 'WDH-R3 PROBELAUF bestanden' in o and 'K1 E2/S3' in o, o   # A: 3+3 -> 4 (+1), B: 0+2 -> 2 (+2)
        pg.sql("update schule.karte_stand set wdh_stufe = 1 where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';")
        assert zustand(pg) == vor
        print('Abbruchfälle bestanden: md5, abweichende Erwartung (Zahl/Kopf/Zeit/Kind), ungültige Wahl, zusätzlicher und zurückgenommener Eintrag, übt gerade, Sperrkonflikt (%.1f s), Buchung vor der Sperre' % dt)
        pg.sql("delete from schule.route_aenderung where id = 1099;")
        # Probe (rollt zurück)
        o = fehlerzeile(pg.paket(v['wdh_r3_probe.sql'], 'ERROR:'))
        assert 'WDH-R3 PROBELAUF bestanden – gewählt {1001} – 2 Etappen, 5 Stufen zurückgegeben; je Kind: K1 E2/S5 0>2:1,1>4:1 fäl' in o, o
        for teil in ('E1001 ok2/5 von 7/16 [abgelegt1 in_runde1 kein_reset_nachweis1 neu_gelandet1 obergrenze1]', 'E1002(nicht gewählt) ok0/0 von 2/3 [neu_gelandet1 nicht_gelandet1]',
                     'E1003(nicht gewählt) ok3/6 von 3/6', 'in(1-5/6-10/11-20/>20)'):
            assert teil in o, (teil, o)
        assert all(int(a) >= int(b) for a, b in re.findall(r'fäl(\d+)>(\d+)', o)), 'nie mehr fällig'
        assert zustand(pg) == vor and text(pg, "select count(*) || '/' || coalesce(sum(menge), 0) from schule.sterne;") == sterne0
        assert text(pg, "select to_regclass('schule.wdh_zurueckgabe_sicherung') is null;") == 't'
        print('Probe bestanden und zurückgerollt:', o[o.index('WDH-R3'):][:700])
        # Einspielen (Standard: nur 1001)
        out = pg.paket(v['wdh_r3_einspielen.sql'])
        assert 'WDH-R3 2 Etappen, 5 Stufen zurückgegeben' in out, out[-600:]
        z = zustand(pg)
        A = (1, 3, 7, 14, 30)
        a, b_ = z[(1, 10, 'A')], z[(1, 10, 'B')]
        va, vb = vor[(1, 10, 'A')], vor[(1, 10, 'B')]
        assert a['stufe'] == 4 and va['stufe'] == 1 and not va['faellig'] and not a['faellig'], (va, a)
        assert a['ab'] == va['ab'] and a['lt'] == va['lt'] + (A[4] - A[1]) and abs(a['fa'] - va['fa'] - (A[4] - A[1]) * 86400) < 1, 'nicht fällig: Punkt + Differenz, wdh_ab bleibt'
        assert b_['stufe'] == 2 and vb['faellig'] and not b_['faellig'] and b_['ab'] > vb['ab'] and b_['lt'] == A[2] - A[0], 'fällig: ab jetzt die Differenz (7 - 1)'
        for k in vor:
            if k not in ((1, 10, 'A'), (1, 10, 'B')):
                assert z[k] == vor[k], ('unverändert', k)
            assert z[k]['erlass'] == vor[k]['erlass'] and z[k]['sprung'] == vor[k]['sprung'] and z[k]['sitzt'] == vor[k]['sitzt'], k
        assert not [k for k in z if z[k]['faellig'] and not vor[k]['faellig']], 'nie früher fällig'
        assert all(z[k]['stufe'] <= 4 for k in z)
        assert text(pg, "select count(*) || '/' || coalesce(sum(menge), 0) from schule.sterne;") == sterne0, 'keine Sterne'
        assert text(pg, "select count(*) from schule.abgelegt;") == abg0, 'nichts abgelegt'
        assert text(pg, KONSTANT) == fix0, 'sitzt/sitzt_am/Erlass/Sprung/Zähler/gesetzt unverändert'
        assert text(pg, "select count(*) from schule.wdh_zurueckgabe_sicherung where lauf = 'wdh_r3';") == '2'
        # Zweitlauf
        assert 'WDH-R3 0 Etappen, 0 Stufen zurückgegeben (schon gelaufen oder nichts zu tun)' in pg.paket(v['wdh_r3_einspielen.sql'])
        print('Einspielen bestanden: Obergrenze 4, nicht fällig = Punkt + Differenz (27), fällig = ab jetzt Differenz (6), übrige Karten, Sterne, Erlass/Sprung, Ablage unverändert, nie früher fällig; Zweitlauf nichts')
        # Weiterverwendung: echte Antworten nach R3
        o = pg.sql(FORTSETZUNG, 'FORTSETZUNG OK')
        print('Fortsetzung bestanden:', fehlerzeile(o)[-140:])
        # Rücknahme: eine Etappe seither verändert -> bleibt
        pg.sql("update schule.karte_stand set wdh_stufe = 3 where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';")
        b = blocker(pg, "update schule.karte_stand set wdh_stufe = wdh_stufe where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';", 5)
        assert 'Sperrkonflikt' in fehlerzeile(pg.paket(v['wdh_r3_ruecknahme.sql'], 'ERROR:')); b.wait()
        out = pg.paket(v['wdh_r3_ruecknahme.sql'])
        assert 'WDH-R3 RÜCKNAHME 1 Etappen zurückgesetzt, 1 seither verändert und belassen: 1/10/A' in out, out[-300:]
        z2 = zustand(pg)
        assert z2[(1, 10, 'B')] == vor[(1, 10, 'B')], 'B wieder wie vorher'
        assert z2[(1, 10, 'A')]['stufe'] == 3, 'veränderte Etappe bleibt'
        assert 'WDH-R3 RÜCKNAHME 0 Etappen zurückgesetzt' in pg.paket(v['wdh_r3_ruecknahme.sql'])
        print('Rücknahme bestanden: nur unveränderte Etappe zurück, veränderte gemeldet; Zweitlauf nichts')
        # Wahl aller drei Einträge (frische Sicherung): 1002 gibt nichts zurück (Landung aufgehoben bzw. neu gelandet), 1003 gibt drei Etappen zurück
        pg.sql("delete from schule.wdh_zurueckgabe_sicherung;")
        pg.sql("update schule.karte_stand set wdh_stufe = 1, wdh_ab = now() - interval '1 day', wdh_lerntage = 3, faellig_am = now() + interval '2 days' where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';")
        vor2 = zustand(pg)
        va2 = variante(pg, live, [1001, 1002, 1003])
        o = fehlerzeile(pg.paket(va2['wdh_r3_probe.sql'], 'ERROR:'))
        assert 'gewählt {1001,1002,1003} – 5 Etappen' in o and 'K2 E3/' in o, o
        out = pg.paket(va2['wdh_r3_einspielen.sql'])
        z3 = zustand(pg)
        assert z3[(2, 12, 'P')]['stufe'] == 4 and z3[(2, 12, 'Q')]['stufe'] == 2 and z3[(2, 12, 'R')]['stufe'] == 1, out[-400:]
        assert z3[(2, 10, 'A')] == vor2[(2, 10, 'A')] and z3[(2, 10, 'B')] == vor2[(2, 10, 'B')], 'Rücknahme gesetzter Landung: nichts zurückgegeben'
        assert all(z3[k]['stufe'] <= 4 for k in z3) and not [k for k in z3 if z3[k]['faellig'] and not vor2[k]['faellig']]
        print('Wahl aller drei Einträge bestanden: 1003 gibt 3 Etappen zurück (Obergrenze 4), 1002 nichts (Landung aufgehoben / neu gelandet)')
    finally:
        pg.ende()


R2_REF = 'origin/helfer-wdh-r2'


def r2_sql():
    p = subprocess.run(['git', 'show', R2_REF + ':tools/tests/aus/wdh_r2_einspielen.sql'], capture_output=True, text=True, cwd=str(WURZEL))
    return p.stdout if p.returncode == 0 else None


SICH1 = "select coalesce(md5(string_agg(t::text, '|' order by t::text)), '-') from schule.wdh_rueckwirkung_sicherung t;"
FRAGEN = "select md5(string_agg(wdh_fragen::text, '|' order by lernender_id, einheit_id, lernziel)) from schule.karte_stand;"


def szenario(name, folge, r2):
    """Stand nach den Schritten von `folge` (r1, r2), dann R3 (und ggf. weitere Schritte). Gibt (Stufen, Meldung) zurück."""
    pg, live = aufbauen()
    try:
        v3 = variante(pg, live, [1001])['wdh_r3_einspielen.sql']
        v1 = R1T.variante(live)['wdh_r1_einspielen.sql']
        vor = zustand(pg)
        for schritt in folge:
            if schritt == 'r1':
                out = pg.paket(v1)
            elif schritt == 'r2':
                out = pg.paket(r2)
            else:
                out = pg.paket(v3)
            assert 'ABBRUCH' not in out, (name, schritt, out[-300:])
        has_r2 = 'r2' in folge
        vor_r3 = zustand(pg)
        sich1 = text(pg, SICH1) if 'r1' in folge else None
        fr0 = text(pg, FRAGEN) if has_r2 else None
        sterne0 = text(pg, "select count(*) || '/' || coalesce(sum(menge), 0) from schule.sterne;")
        out = pg.paket(v3)
        assert 'ABBRUCH' not in out and 'WDH-R3 ' in out, (name, out[-400:])
        z = zustand(pg)
        assert all(z[k]['stufe'] <= 4 for k in z) and all(z[k]['sprung'] <= 2 for k in z), name
        assert not [k for k in z if z[k]['faellig'] and not vor_r3[k]['faellig']], (name, 'früher fällig')
        assert all(z[k]['erlass'] == vor_r3[k]['erlass'] and z[k]['sprung'] == vor_r3[k]['sprung'] for k in z), (name, 'Erlass/Sprung')
        assert text(pg, "select count(*) || '/' || coalesce(sum(menge), 0) from schule.sterne;") == sterne0, (name, 'R3 bucht keine Sterne')
        if sich1 is not None:
            assert text(pg, SICH1) == sich1, (name, 'Sicherung von R1 unverändert')
        if has_r2:
            assert text(pg, FRAGEN) == fr0, (name, 'wdh_fragen unverändert: der Zähler-Trigger zählt bei R3 nichts')
            assert text(pg, "select count(*) from schule.karte_stand where wdh_fragen <> '{}'::jsonb;") == '0'
        assert text(pg, "select count(*) - count(distinct (lernender_id, einheit_id, lernziel)) from schule.wdh_zurueckgabe_sicherung;") == '0'
        assert text(pg, "select count(*) from (select 1 from schule.sterne group by lernender_id, grund, bezug having count(*) > 1) q;") == '0'
        if has_r2:
            pg.sql(FORTSETZUNG, 'FORTSETZUNG OK')   # echte Antworten danach: Zähler-Trigger läuft mit
        return {k: z[k]['stufe'] for k in z}, out
    finally:
        pg.ende()


def zustaende():
    """R3 in den Zuständen: ohne R1/R2, nur R1, R1+R2 (so wird eingespielt), nur R2; dazu die Reihenfolgen R1/R3."""
    r2 = r2_sql()
    ergebnis = {}
    for name, folge in (('ohne R1/R2', ('r3',)), ('nur R1', ('r1', 'r3')), ('R3>R1', ('r3', 'r1')), ('R1>R3>R1', ('r1', 'r3', 'r1'))):
        ergebnis[name] = szenario(name, folge, r2)[0]
    a, b, c = ergebnis['nur R1'], ergebnis['R3>R1'], ergebnis['R1>R3>R1']
    assert a[(1, 10, 'A')] == b[(1, 10, 'A')] == 4, 'A: in jeder Reihenfolge Obergrenze 4'
    assert a[(1, 10, 'B')] == 2 and b[(1, 10, 'B')] == 4, (a[(1, 10, 'B')], b[(1, 10, 'B')])   # zurückgesetzte Etappe: R1 sieht sie nur, wenn R3 zuerst lief
    assert c == b, 'R1 > R3 > R1 (zweiter R1-Lauf) = R3 > R1'
    print('Zustände ohne R1/R2, nur R1 und beide Reihenfolgen R1/R3 bestanden: Stufe <= 4, Sprung <= 2, Erlass/Sprung unverändert, keine Sterne von R3, nie früher fällig, keine Doppelsicherung; '
          'R1>R3 und R3>R1 unterscheiden sich nur bei zurückgesetzten Etappen (10/B: %s bzw. %s), R1>R3>R1 = R3>R1' % (a[(1, 10, 'B')], b[(1, 10, 'B')]))
    if r2 is None:
        print('R2-Zustände übersprungen: Zweig %s nicht vorhanden' % R2_REF); return
    pg, live = aufbauen()   # Gegenprobe zum Befund der Gegenprüfung: R1 NACH R2
    try:
        out = pg.paket(r2)
        assert 'ABBRUCH' not in out, out[-300:]
        try:
            r1nach = fehlerzeile(pg.paket(R1T.variante(live)['wdh_r1_einspielen.sql'], 'ERROR:'))
        except AssertionError:
            r1nach = 'kein Abbruch'
    finally:
        pg.ende()
    for name, folge in (('R1+R2 (Reihenfolge R1, R2)', ('r1', 'r2', 'r3')), ('nur R2', ('r2', 'r3'))):
        ergebnis[name] = szenario(name, folge, r2)[0]
    assert ergebnis['R1+R2 (Reihenfolge R1, R2)'] == ergebnis['nur R1'], 'R2 ändert die Stufen nicht'
    print('R2-Zustände bestanden (R1+R2, nur R2): R3 lässt karte_wdh_zaehler zu, wdh_fragen bleibt überall {} (kein Zählen), Sicherung von R1 (lauf wdh_r1) unverändert, Fortsetzung mit Zähler ok. '
          'Gegenprobe R1 NACH R2 im Nachbau: %s' % (r1nach[r1nach.index('WDH-R1'):][:150] if 'WDH-R1' in r1nach else (r1nach[-150:] or 'kein Abbruch')))


def fremder_trigger():
    pg, live = aufbauen()
    try:
        v = variante(pg, live, [1001])
        pg.sql("create function schule.fremd() returns trigger language plpgsql as $f$ begin return new; end $f$; create trigger fremd before update on schule.karte_stand for each row execute function schule.fremd();")
        assert 'Trigger auf schule.karte_stand reagiert' in fehlerzeile(pg.paket(v['wdh_r3_einspielen.sql'], 'ERROR:'))
        print('Fremder UPDATE-Trigger auf karte_stand: Abbruch bestanden')
    finally:
        pg.ende()


def halter(pg, sql, sekunden):
    """Eigene Verbindung: begin; <Paket>; sleep; commit – hält die Sperren des Pakets `sekunden` Sekunden."""
    import time
    f = Path(pg.dir) / 'halter.sql'
    f.write_text(f"begin;\ndo $rbpaket$ begin execute $rbpaketinhalt${sql}$rbpaketinhalt$; end $rbpaket$;\nselect pg_sleep({sekunden}) /* HALTER_MARKE */;\ncommit;\n", encoding='utf-8')
    import os
    os.chmod(f, 0o644)
    p = subprocess.Popen([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-f', str(f)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    for _ in range(200):
        if text(pg, "select count(*) from pg_stat_activity where state = 'active' and query like '%HALTER_MARKE%' and query not like '%pg_stat_activity%';") == '1':
            return p
        time.sleep(0.05)
    raise AssertionError('Halter läuft nicht: ' + p.stderr.read()[:500])


ANTWORT = ("insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, client_id) values (1, 111, true, 0, 1, now(), 'konkurrenz');")


def konkurrenz():
    """Echter Antwortweg (versuch -> versuch_karte -> karte_buchen -> Trigger) in zweiter Verbindung, vor und nach der Sperre des Pakets."""
    import time
    # a) Antwort läuft VOR dem Paket (hält die Karte, committet während das Paket wartet): Paket rechnet mit dem neuen Stand
    pg, live = aufbauen()
    try:
        v = variante(pg, live, [1001])
        assert zustand(pg)[(1, 10, 'B')]['stufe'] == 0 and zustand(pg)[(1, 10, 'B')]['faellig']
        b = blocker(pg, ANTWORT, 2)
        o = fehlerzeile(pg.paket(v['wdh_r3_probe.sql'], 'ERROR:')); b.wait()
        assert 'übt gerade' in o, o   # frische Antwort (< 15 Minuten): Abbruch ohne Änderung
        pg.sql("update schule.versuch set am = now() - interval '1 hour' where client_id = 'konkurrenz';")
        o = fehlerzeile(pg.paket(v['wdh_r3_probe.sql'], 'ERROR:'))
        assert zustand(pg)[(1, 10, 'B')]['stufe'] == 1, 'die Antwort hat die Wiederholung bestanden (Stufe 1)'
        assert 'WDH-R3 PROBELAUF bestanden' in o and '0>2' not in o and '1>3:1' in o and '1>4:1' in o, o   # B: heute 1 + verloren 2 = 3 (nicht 0 + 2)
        print('Konkurrenz a bestanden (Antwort über karte_buchen VOR der Sperre): Paket wartet, bricht bei frischer Antwort ab (übt gerade); nach 15 Minuten rechnet es mit dem neuen Stand (1>3 statt 0>2)')
    finally:
        pg.ende()
    # b) Antwort kommt WÄHREND das Paket die Sperren hält: sie wartet bis zum Ende des Pakets und sieht dann den Stand danach
    pg, live = aufbauen()
    try:
        v = variante(pg, live, [1001])
        h = halter(pg, v['wdh_r3_einspielen.sql'], 3)
        t0 = time.time()
        pg.sql(ANTWORT)
        dt = time.time() - t0
        h.wait()
        z = zustand(pg)[(1, 10, 'B')]
        assert dt > 1.0, ('Antwort hat nicht gewartet', dt)
        assert z['stufe'] == 2 and not z['faellig'], ('Antwort kam nach R3: Etappe wartet (nicht fällig), keine Wiederholung gebucht', z)
        print('Konkurrenz b bestanden (Antwort über karte_buchen WÄHREND des Pakets): wartet %.1f s, danach Stufe 2 unverändert (Etappe nicht fällig, nichts doppelt)' % dt)
    finally:
        pg.ende()


if __name__ == '__main__':
    teil1()
    teil2()
    zustaende()
    konkurrenz()
    fremder_trigger()
    print('OK')
