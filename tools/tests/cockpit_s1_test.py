"""Test für COCKPIT-S1 (Lehrer-Cockpit „Was wackelt“, Schritt 1): tools/tests/cockpit_s1_einspielen.py, Migration 20261220_cockpit_s1.sql, Pakete aus/cockpit_s1_*.sql.

Teil 1: Pakete auf dem Stand, eine do-Anweisung, kein DROP/DELETE/BEGIN/COMMIT, nur neue Objekte (kein „create or replace“ einer bestehenden Funktion).
Teil 2 (lokales PostgreSQL, kleiner NACHBAU mit erfundenen Daten – NICHT die echte Datenbank): versuch_wertung (I-3), fehler_endgueltig_am (LW-S 2),
  lern_datum (WD-S 3), heute_tag (I-2), loesung_sicht (BD-S2) als Repo-Texte; Rechte-Funktionen als Stummel (Schlüssel 'eltern', 'kind', 'fremd').
  Probelauf (direkt und in einer umschließenden Untertransaktion: gleiche Meldung), „NICHT vollständig“ ohne Testkind, Einspielen, Zweitlauf.
  Regeln: Fehlerschwelle (schule.regel), Flugtest doppelt, gleiche Aufgabe an zwei Tagen, einzelne Fehler, nur selbst berichtigt, Zahlendreher, Knobel, außerhalb
  des Fensters, Zahlen je Flug/Etappe/Stufe, Schnitt ohne Flug, Zeit-Ampel mit Median, unterbrochene Messung; Beobachten / neuer Fehler / Zurückholen;
  Rechte über die api-Aktionen; Abbruchfälle.
Aufruf: python3 -I tools/tests/cockpit_s1_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import cockpit_s1_einspielen as E  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
MIG = WURZEL / 'supabase/migrations'


def text(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def j(pg, sql):
    return json.loads(text(pg, sql).split('\n')[-1])


def fehlerzeile(out):
    z = [x for x in out.split('\n') if 'ERROR:' in x]
    return z[0] if z else ''


def funktion(datei, anfang):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(anfang)
    k = s.index('as $', i)
    tag = s[k + 3:s.index('$', k + 4) + 1]
    return s[i:s.index(tag + ';', s.index(tag, k + 3 + len(tag))) + len(tag) + 1]


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/cockpit_s1_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'cockpit_s1_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'cockpit_s1_einspielen.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'COCKPIT-S1 PROBELAUF %s' in probe and "'bestanden' else 'NICHT vollständig" in probe
    assert 'PROBELAUF' not in einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b', code)
        assert not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', code)
        assert code.strip().startswith('do $ck1$') and code.strip().endswith('end $ck1$;')
        assert "perform set_config('lock_timeout', '3s', true)" in code
        neu = set(re.findall(r'create or replace function (\S+?)\(', code))
        assert neu == {f.split('(')[0] for f, _, _, _ in E.FUNKTIONEN}, neu     # nur die neuen Funktionen
        assert 'create trigger' not in code and 'alter table schule.versuch' not in code and 'update schule.regel' not in code
    print('Teil 1 bestanden: Pakete auf dem Stand, eine do-Anweisung, kein DROP/DELETE, nur neue Objekte')
    return probe, einsp


NACHBAU = r"""
create role anon nologin; create role authenticated nologin; create role council_mcp nologin;
create schema schule; create schema api;
create table schule.lernender (id bigint primary key, ist_test boolean not null default false, aktiv boolean not null default true, zeitzone text);
create table schule.thema (id bigint primary key, schluessel text not null, unterthema text);
create table schule.einheit (id bigint primary key, thema_id bigint, status text not null default 'freigegeben', inhalt jsonb default '{}');
create table schule.aufgabe (id bigint primary key, einheit_id bigint, variante_gruppe text, pool text not null default 'uebung', typ text, stufe smallint,
  antworttyp text default 'zahl', frage jsonb, antworten jsonb, loesung jsonb, loesungsweg text, freigegeben boolean default true);
create table schule.testsitzung (id bigserial primary key, lernender_id bigint, einheit_id bigint, art text, status text default 'abgeschlossen');
create table schule.versuch (id bigserial primary key, lernender_id bigint not null, aufgabe_id bigint not null, testsitzung_id bigint, client_id text not null default gen_random_uuid()::text,
  antwort jsonb, richtig boolean not null, punkte numeric not null default 0, punkte_max numeric not null default 1, hilfe smallint not null default 0,
  versuch_nr smallint not null default 1, am timestamptz not null default now(), anlauf smallint, misch boolean not null default false, wertung_offen boolean,
  wertung_fest text, fehlbild_nr smallint, fehlbild text, dauer_ms integer, dauer_unterbrochen boolean);
create table schule.lerntag (lernender_id bigint, fach text, datum date, zeitzone text, primary key (lernender_id, fach, datum));
create table schule.karte_stand (lernender_id bigint, einheit_id bigint, lernziel text, sitzt boolean, primary key (lernender_id, einheit_id, lernziel));
create table schule.regel (schluessel text primary key, wert jsonb not null, hinweis text);
insert into schule.regel values ('misch_jede', '4', 'WD-S');
create table schule.etappe_text (thema_id bigint, lernziel text, kann text, primary key (thema_id, lernziel));
insert into schule.etappe_text values (1, 'A', 'Du kannst A');
-- Rechte-Stummel (live: Lern-Zugänge); Schlüssel: 'eltern' (Leitung), 'kind' (keine Leitung), 'fremd' (Leitung, kein Zugriff), sonst unbekannt
create function schule.wer_tn(p text) returns bigint language plpgsql set search_path to '' as $$
begin if p not in ('eltern', 'kind', 'fremd') then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if; return 1; end $$;
create function schule.ist_leiter(p text) returns boolean language sql set search_path to '' as $$ select p in ('eltern', 'fremd') $$;
create function schule.zugriff(p text, l bigint) returns bigint language plpgsql set search_path to '' as $$
begin if p = 'fremd' then raise exception 'Kein Zugriff auf diesen Lernenden' using errcode = 'P0001'; end if; return l; end $$;
create function schule.ww_von(p text) returns text language sql set search_path to '' as $$ select 'eltern:App' $$;
"""


def nachbau_sql():
    return (NACHBAU + funktion('20261120_i3_lernregeln_nachpruefung.sql', 'create or replace function schule.versuch_wertung(') + '\n'
            + funktion('20261123_lw_s_wackelt_status.sql', 'create or replace function schule.fehler_endgueltig_am(') + '\n'
            + funktion('20261120_i2_lernregeln.sql', 'create or replace function schule.heute_tag(') + '\n'
            + funktion('20261122_wd_s3_frische_aufgaben.sql', 'create or replace function schule.lern_datum(') + '\n'
            + funktion('20261202_bd_s2_bedingung_ausgabe.sql', 'create or replace function schule.loesung_sicht(') + '\n'
            + funktion('20261122_wd_s_wiederholungen.sql', 'create or replace function schule.wd_regel(') + '\n')


DATEN = """
insert into schule.lernender values (1, false, true, 'Europe/Berlin'), (3, true, true, 'Europe/Berlin');
insert into schule.thema values (1, 'brueche', 'Brüche'), (2, 'terme', 'Terme');
insert into schule.einheit values
  (10, 1, 'freigegeben', '{"etappen": [{"lernziel": "A", "titel": "Etappe A"}, {"lernziel": "B", "titel": "Etappe B"}, {"lernziel": "C", "titel": "Etappe C"},
                                       {"lernziel": "D", "titel": "Etappe D"}, {"lernziel": "E", "titel": "Etappe E"}]}'),
  (20, 2, 'freigegeben', '{"etappen": [{"lernziel": "P", "titel": "Etappe P"}, {"lernziel": "Q", "titel": "Etappe Q"}]}');
insert into schule.aufgabe (id, einheit_id, variante_gruppe, pool, typ, stufe, frage, loesung, loesungsweg) select x.id, x.e, x.lz, x.pool, x.typ, x.st,
  jsonb_build_object('text', 'Aufgabe ' || x.id), jsonb_build_object('wert', 12), 'Weg ' || x.id
  from (values (101, 10, 'A', 'uebung', null, 1), (102, 10, 'A', 'uebung', null, 2), (103, 10, 'A', 'uebung', null, 2), (104, 10, 'A', 'uebung', null, 3),
               (111, 10, 'B', 'uebung', null, 2), (112, 10, 'B', 'test', null, 2), (121, 10, 'C', 'uebung', null, 3), (131, 10, 'D', 'uebung', null, 1),
               (132, 10, 'D', 'uebung', null, 1), (141, 10, 'E', 'uebung', null, 2), (142, 10, 'E', 'uebung', null, 2), (201, 20, 'P', 'uebung', null, 2), (211, 20, 'Q', 'bonus', 'knobel', 3),
               (212, 20, 'Q', 'uebung', null, 2), (301, 10, 'E', 'expedition', null, 2)) x(id, e, lz, pool, typ, st);
insert into schule.lerntag select l, 'Mathematik', (now() at time zone 'Europe/Berlin')::date - d, 'Europe/Berlin' from generate_series(0, 14) d, (values (1), (3)) k(l);
insert into schule.testsitzung (id, lernender_id, einheit_id, art) values (1, 1, 10, 'blocktest');
"""


def v(l, a, richtig, tage=0, anlauf=None, ts=None, antwort='5', dauer=None, unterbrochen=None, minuten=0):
    return (f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, anlauf, testsitzung_id, antwort, am, dauer_ms, dauer_unterbrochen) values "
            f"({l}, {a}, {str(richtig).lower()}, {'null' if anlauf is None else anlauf}, {'null' if ts is None else ts}, jsonb_build_object('wert', '{antwort}'), "
            f"now() - interval '{tage} days' - interval '{minuten} minutes', {'null' if dauer is None else dauer}, {'null' if unterbrochen is None else str(unterbrochen).lower()});")


VERSUCHE = '\n'.join([
    # A: drei Fehler (zwei Tage), dazu richtig; Dauer 25 s bei üblich 10 s (rot), 12 s (grün), unterbrochen (nicht gewertet)
    v(1, 102, False, 1, dauer=25000), v(1, 103, False, 2, dauer=12000), v(1, 104, False, 3, dauer=5000, unterbrochen=True), v(1, 101, True, 1),
    # B: ein Flugtest-Fehler (doppelt) + ein Übungsfehler = 3
    v(1, 112, False, 2, ts=1), v(1, 111, False, 1),
    # C: dieselbe Aufgabe an zwei Tagen falsch
    v(1, 121, False, 4), v(1, 121, False, 2),
    # D: ein Fehler, ein Zahlendreher (21 statt 12: zählt nicht)
    v(1, 131, False, 1, dauer=15000), v(1, 132, False, 1, antwort='21'),
    # E: richtig; Gegenbeispiel 1359: dieselbe Aufgabe zuerst richtig, 10 Minuten später neuer 1. Anlauf falsch, dessen 2. Anlauf falsch -> EIN Fehler
    v(1, 141, True, 1), v(1, 142, True, 1, anlauf=1, minuten=20), v(1, 142, False, 1, anlauf=1, minuten=10), v(1, 142, False, 1, anlauf=2, minuten=9),
    # P: selbst berichtigt (1. Anlauf falsch, 2. richtig)
    v(1, 201, False, 1, anlauf=1, minuten=10), v(1, 201, True, 1, anlauf=2, minuten=9),
    # Q: Knobel falsch (zählt nicht), alter Fehler außerhalb des Fensters
    v(1, 211, False, 1), v(1, 212, False, 30),
    # Expedition falsch (zählt nicht)
    v(1, 301, False, 1),
    # üblich = Median DES KINDES: A Stufe 2 vier eigene Messungen à 10 s (vor dem Fenster) + 25 s + 12 s -> 10 s (Etappe);
    # Stufe 1 im Flug: fünf eigene à 8 s (A) + 15 s (D) -> D hat zu wenige -> Rückfall Flug 8 s; Testkind: andere Zeiten (dürfen nicht zählen)
] + [v(1, 102, True, 30, dauer=10000) for _ in range(4)] + [v(1, 101, True, 30, dauer=8000) for _ in range(5)]
  + [v(3, 102, True, 1, dauer=90000) for _ in range(5)] + [v(3, 103, True, 1, dauer=90000, unterbrochen=True)])

B1 = '{"lernender_id": 1, "einheit_id": 10, "lernziel": "A"'


def beob(pg, rest, fehler=None):
    sql = "select api.schule_cockpit_beobachten('eltern', '" + B1 + rest + "}');"
    return pg.sql(sql, fehler) if fehler else j(pg, sql)


# Gegenprüfung 1361: echter Wertungstrigger (I-3: versuch_karte, offene_entscheiden; Buchung als Stummel) und ein regulärer Verlauf in Echtzeit:
# Kind 4: A falsch (1. Anlauf), dann B beantwortet -> A wird „falsch“ festgeschrieben; dann A im 2. Anlauf richtig (neutral) -> A bleibt EIN Fehler.
# Gegenfall regulär: C falsch (1. Anlauf), direkt C im 2. Anlauf richtig -> C „ersetzt“ -> selbst berichtigt.
def wertung_sql():
    return ("create function schule.versuch_buchen(v schule.versuch) returns void language plpgsql set search_path to '' as $$ begin null; end $$;\n"
            + funktion('20261120_i3_lernregeln_nachpruefung.sql', 'create or replace function schule.offene_entscheiden(') + '\n'
            + funktion('20261120_i3_lernregeln_nachpruefung.sql', 'create or replace function schule.versuch_karte(') + '\n'
            + "create trigger versuch_karte after insert on schule.versuch for each row execute function schule.versuch_karte();\n")


REGRESSION_1361 = """
insert into schule.lernender values (4, false, true, 'Europe/Berlin');
insert into schule.thema values (3, 'prozent', 'Prozent');
insert into schule.einheit values (30, 3, 'freigegeben', '{"etappen": [{"lernziel": "X", "titel": "Etappe X"}, {"lernziel": "Y", "titel": "Etappe Y"}]}');
insert into schule.aufgabe (id, einheit_id, variante_gruppe, pool, stufe, loesung) values
  (401, 30, 'X', 'uebung', 2, '{"wert": 12}'), (402, 30, 'X', 'uebung', 2, '{"wert": 12}'), (403, 30, 'Y', 'uebung', 2, '{"wert": 12}');
insert into schule.lerntag values (4, 'Mathematik', (now() at time zone 'Europe/Berlin')::date, 'Europe/Berlin');
""" + '\n'.join([
    v(4, 401, False, anlauf=1, minuten=12),          # A: 1. Anlauf falsch (offen)
    v(4, 402, True, minuten=11),                     # B beantwortet -> A wird „falsch“ festgeschrieben
    v(4, 401, True, anlauf=2, minuten=10),           # A: 2. Anlauf richtig -> „neutral“
    v(4, 403, False, anlauf=1, minuten=8),           # C: 1. Anlauf falsch
    v(4, 403, True, anlauf=2, minuten=7)])           # C: direkt 2. Anlauf richtig -> C „ersetzt“


def etappen(c):
    return {(f['einheit_id'], e['lernziel']): e for f in c['fluege'] for e in f['etappen']}


def teil2(probe, einsp):
    pg = T.PG(T.pg_bin())
    fa = []
    try:
        pg.sql(nachbau_sql() + DATEN + VERSUCHE)
        pg.sql(wertung_sql() + REGRESSION_1361)
        assert text(pg, "select string_agg(aufgabe_id || ':' || coalesce(anlauf::text, '-') || ':' || coalesce(wertung_fest, 'offen'), ',' order by am) "
                        "from schule.versuch where lernender_id = 4;") == '401:1:falsch,402:-:eigen,401:2:neutral,403:1:ersetzt,403:2:neutral', 'echter Wertungsverlauf'
        z = lambda: text(pg, "select md5(string_agg(x::text, '|' order by x::text)) from (select v::text x from schule.versuch v union all select k::text from schule.karte_stand k "
                             "union all select p.oid::regprocedure::text || md5(p.prosrc) from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace)) q;")
        z0 = z()
        aw = [json.loads(x) for x in text(pg, (AUS / 'cockpit_auswertung_lesen.sql').read_text(encoding='utf-8')).split('\n') if x.startswith('{')]
        auswertung_vorher = aw
        out = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'COCKPIT-S1 PROBELAUF bestanden – angewandt; Regeln 2/10 (Fehler/Lerntage); 3 Kinder gelesen (Kind:oben/unten) 1:3/3 3:0/0 4:0/2; Beobachten/Zurückholen ok' in out, out
        meldung = out[out.index('COCKPIT-S1 PROBELAUF'):]
        assert len(meldung) < 600 and z() == z0
        out2 = fehlerzeile(pg.sql(f"do $u$ begin begin execute $p${probe}$p$; exception when others then raise exception '%', sqlerrm; end; end $u$;", 'ERROR:'))
        assert out2[out2.index('COCKPIT-S1 PROBELAUF'):] == meldung and z() == z0
        pg.sql("update schule.lernender set ist_test = false where id = 3;")
        o3 = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'COCKPIT-S1 PROBELAUF NICHT vollständig (nicht geprüft: Beobachten (kein Testkind/keine Etappe))' in o3, o3
        pg.sql("update schule.lernender set ist_test = true where id = 3;")
        fa.append('Probelauf: bestanden mit Zahlen je Kind, < 600 Zeichen, gleich in Untertransaktion, ohne Testkind „NICHT vollständig“, alles zurückgerollt')

        out = pg.paket(einsp)
        assert 'COCKPIT-S1 eingespielt – Regeln neu angelegt: 2; 3 Kinder gelesen (Kind:oben/unten) 1:3/3 3:0/0 4:0/2' in out, out[-600:]
        assert text(pg, "select string_agg(schluessel || '=' || wert, ',' order by schluessel) from schule.regel where schluessel like 'cockpit%';") == 'cockpit_fehler=2,cockpit_lerntage=10'
        z1 = z()
        assert 'schon eingespielt, nichts geändert' in pg.paket(einsp) and z() == z1
        assert 'war schon eingespielt' in fehlerzeile(pg.paket(probe, 'ERROR:'))
        fa.append('Einspielen; Zweitlauf und Probe danach ändern nichts')

        c = j(pg, "select schule.cockpit_lesen(1);")
        e = etappen(c)
        assert c['zahlen'] == {'oben': 3, 'unten': 3} and c['fenster']['lerntage'] == 10, c['zahlen']
        a, b_, cc, d, p = e[(10, 'A')], e[(10, 'B')], e[(10, 'C')], e[(10, 'D')], e[(20, 'P')]
        assert a['bereich'] == 'oben' and a['gruende'] == ['fehler'] and a['falsch'] == 3 and a['bearbeitet'] == 4 and a['kann'] == 'Du kannst A', a
        assert c['regeln']['fehler'] == 2 and c['regeln']['lerntage'] == 10 and 'quote' not in json.dumps(c['regeln'])
        assert a['stufen'] == {'1': {'falsch': 0, 'bearbeitet': 1}, '2': {'falsch': 2, 'bearbeitet': 2}, '3': {'falsch': 1, 'bearbeitet': 1}}, a['stufen']
        zeit = {f['aufgabe']['id']: (f.get('dauer_ms'), f.get('ueblich_ms'), f.get('ampel'), f.get('dauer_unterbrochen'), f.get('ueblich_basis')) for f in a['fehler']}
        assert zeit[102] == (25000, 10000, 'rot', None, 'etappe') and zeit[103] == (12000, 10000, 'gruen', None, 'etappe'), zeit
        assert zeit[104] == (None, None, None, True, None), zeit   # unterbrochen; Stufe 3 hat beim Kind zu wenige Messungen -> keine Ampel
        assert a['fehler'][0]['aufgabe']['loesung'] == {'wert': 12} and a['fehler'][0]['aufgabe']['loesungsweg'].startswith('Weg ')
        assert b_['bereich'] == 'oben' and b_['gewicht'] == 3 and b_['falsch'] == 2 and 'fehler' in b_['gruende'], b_
        assert any(f.get('test') == 'blocktest' and f['gewicht'] == 2 for f in b_['fehler'])
        assert cc['bereich'] == 'oben' and cc['gruende'] == ['fehler', 'gleiche_aufgabe'], cc
        assert d['bereich'] == 'unten' and d['zustand'] == 'einzelne_fehler' and d['falsch'] == 1 and d['bearbeitet'] == 2 and len(d['fehler']) == 1, d   # Zahlendreher nicht
        assert (d['fehler'][0]['ueblich_ms'], d['fehler'][0]['ueblich_basis'], d['fehler'][0]['ampel']) == (8000, 'flug', 'gelb'), d['fehler'][0]   # Rückfall Stufe im Flug
        assert p['bereich'] == 'unten' and p['zustand'] == 'nur_selbst_berichtigt' and p['falsch'] == 0 and p['selbst_berichtigt'] == 1, p
        assert p['fehler'][0]['selbst_berichtigt'] and p['fehler'][0]['antwort'] == {'wert': '5'}
        assert (20, 'Q') not in e                                                           # Knobel, außerhalb des Fensters
        ee = e[(10, 'E')]                                                                     # Gegenbeispiel 1359: ein Fehler, nicht zwei
        assert ee['falsch'] == 1 and ee['bearbeitet'] == 3 and ee['zustand'] == 'einzelne_fehler' and len(ee['fehler']) == 1, ee
        assert ee['fehler'][0]['erst_antwort'] == {'wert': '5'} and 'selbst_berichtigt' not in ee['fehler'][0]
        f10 = next(f for f in c['fluege'] if f['einheit_id'] == 10)
        f20 = next(f for f in c['fluege'] if f['einheit_id'] == 20)
        assert (f10['etappen_gesamt'], f10['etappen_oben'], f10['etappen_unten'], f10['etappen_ohne_fehler']) == (5, 3, 2, 0), f10
        assert (f10['falsch'], f10['bearbeitet']) == (9, 13) and c['gesamt'] == {'falsch': 9, 'bearbeitet': 14}, (f10['falsch'], f10['bearbeitet'], c['gesamt'])
        # Gegenprüfung 1361: festgeschriebenes „falsch“ bleibt ein Fehler (nicht selbst berichtigt); regulär ersetzt = selbst berichtigt
        e4 = etappen(j(pg, "select schule.cockpit_lesen(4);"))
        x4, y4 = e4[(30, 'X')], e4[(30, 'Y')]
        assert x4['falsch'] == 1 and x4['selbst_berichtigt'] == 0 and x4['zustand'] == 'einzelne_fehler' and 'selbst_berichtigt' not in x4['fehler'][0], x4
        assert y4['falsch'] == 0 and y4['selbst_berichtigt'] == 1 and y4['zustand'] == 'nur_selbst_berichtigt' and y4['fehler'][0]['selbst_berichtigt'], y4
        assert f10['schnitt_ohne_flug'] == {'falsch': 0, 'bearbeitet': 1} and f20['titel'] == 'Terme' and c['fluege'][0]['einheit_id'] == 10
        fa.append('Regeln: Fehlerschwelle (Regel), Flugtest doppelt, gleiche Aufgabe, einzelne Fehler, nur selbst berichtigt, Zahlendreher/Knobel/außerhalb nicht; Zahlen je Flug/Etappe/Stufe; Ampel/Median')
        # Auswertung (vor dem Einspielen gelesen, ohne Paket): Hauptzahl = Cockpit oben; knapp darunter, Varianten, Wegfall
        a1 = {x['teil']: x for x in auswertung_vorher if x['lernender_id'] == 1}
        assert a1['oben']['anzahl'] == 3 and {(x['einheit_id'], x['lernziel']) for x in a1['oben']['etappen']} == {k for k, x in e.items() if x['bereich'] == 'oben'}, a1['oben']
        ao = {x['lernziel']: x for x in a1['oben']['etappen']}
        assert ao['A']['grund'] == ['fehler'] and ao['A']['fehler_gewichtet'] == 3 and ao['A']['antworten'] == 4 and ao['A']['stufen'] == {'1': [0, 1], '2': [2, 2], '3': [1, 1]}, ao['A']
        assert ao['B']['fehler_gewichtet'] == 3 and ao['B']['fehler'] == 2 and ao['A']['kann'] == 'Du kannst A' and ao['A']['flug'] == 'Brüche' and ao['A']['etappe'] == 'Etappe A'
        assert a1['knapp']['anzahl'] == 2 and {x['lernziel'] for x in a1['knapp']['etappen']} == {'D', 'E'}, a1['knapp']   # E: Gegenbeispiel 1359 = 1 Fehler
        assert {k: a1['varianten'][k] for k in ('haupt', 'schwelle_3', 'fenster_20', 'selbst_mit', 'fenster_20_selbst_mit')} == \
            {'haupt': 3, 'schwelle_3': 3, 'fenster_20': 3, 'selbst_mit': 3, 'fenster_20_selbst_mit': 3}, a1['varianten']
        assert {k: a1['wegfall'][k] for k in ('zahlendreher', 'knobel', 'selbst_berichtigt', 'expedition')} == \
            {'zahlendreher': 1, 'knobel': 1, 'selbst_berichtigt': 1, 'expedition': 1}, a1['wegfall']
        assert not re.search(r'Aufgabe 1|"wert"|Weg ', json.dumps(auswertung_vorher)), 'keine Aufgabentexte/Antworten'
        a4 = {x['teil']: x for x in auswertung_vorher if x['lernender_id'] == 4}            # Gegenprüfung 1361 auch in der Lese-Auswertung
        assert a4['oben']['anzahl'] == 0 and [x['lernziel'] for x in a4['knapp']['etappen']] == ['X'] and a4['wegfall']['selbst_berichtigt'] == 1, a4
        fa.append('Auswertung ohne Paket: oben = Cockpit, Gründe/Zahlen/Stufen, knapp darunter, Varianten, Wegfall (Zahlendreher, Knobel, selbst berichtigt, Expedition)')
        # Regeln einstellbar: Schwelle 1 -> D oben; Schwelle 3 -> C nur noch über gleiche Aufgabe; Fenster 3 Lerntage
        pg.sql("update schule.regel set wert = '1' where schluessel = 'cockpit_fehler';")
        assert etappen(j(pg, "select schule.cockpit_lesen(1);"))[(10, 'D')]['bereich'] == 'oben'
        pg.sql("update schule.regel set wert = '3' where schluessel = 'cockpit_fehler';")
        c3 = etappen(j(pg, "select schule.cockpit_lesen(1);"))
        assert c3[(10, 'C')]['gruende'] == ['gleiche_aufgabe'] and c3[(10, 'A')]['gruende'] == ['fehler'] and c3[(10, 'D')]['bereich'] == 'unten'
        pg.sql("update schule.regel set wert = '3' where schluessel = 'cockpit_lerntage';")
        c3 = j(pg, "select schule.cockpit_lesen(1);")
        assert c3['fenster']['lerntage'] == 3 and c3['regeln']['lerntage'] == 3 and c3['gesamt']['bearbeitet'] < 14, c3['gesamt']
        pg.sql("update schule.regel set wert = '2' where schluessel = 'cockpit_fehler'; update schule.regel set wert = '10' where schluessel = 'cockpit_lerntage';")
        assert j(pg, "select schule.cockpit_lesen(1);")['zahlen'] == {'oben': 3, 'unten': 3}
        fa.append('Regeln cockpit_fehler (1/3) und cockpit_lerntage (3) wirken ohne Codeänderung')

        # Beobachten -> unten; neuer Fehler -> oben (neu_nach_beobachten); Zurückholen
        beob(pg, '', 'anfrage_id')
        r = beob(pg, ', "anfrage_id": "seite-0001"')
        assert r['geaendert'] and r['beobachten_id']
        r2 = beob(pg, ', "anfrage_id": "seite-0001"')                                   # dieselbe Anfrage noch einmal: nichts geändert
        assert not r2['geaendert'] and r2['wiederholt'] and r2['beobachten_id'] == r['beobachten_id'] and r2['am'] == r['am']
        pg.sql("select api.schule_cockpit_beobachten('eltern', '{\"lernender_id\": 1, \"einheit_id\": 10, \"lernziel\": \"B\", \"anfrage_id\": \"seite-0001\"}');",
               'anfrage_id schon für eine andere Anfrage')
        a = etappen(j(pg, "select api.schule_cockpit_lesen('eltern', '{\"lernender_id\": 1}');"))[(10, 'A')]
        assert a['bereich'] == 'unten' and a['zustand'] == 'beobachtet' and a['beobachtet']['von'] == 'eltern:App', a
        pg.sql(v(1, 101, False, 0))
        a = etappen(j(pg, "select schule.cockpit_lesen(1);"))[(10, 'A')]
        assert a['bereich'] == 'oben' and a['zustand'] == 'neu_nach_beobachten', a
        alt = r['beobachten_id']
        r3 = beob(pg, ', "anfrage_id": "seite-0002"')                                    # anderes Fenster beobachtet erneut: ersetzt
        assert r3['geaendert'] and r3['ersetzt_id'] == alt
        beob(pg, ', "anfrage_id": "seite-0003", "zurueck": true', 'beobachten_id nötig')
        r = beob(pg, f', "anfrage_id": "seite-0003", "zurueck": true, "beobachten_id": {alt}')   # alte Seite holt zurück: neuerer Vermerk bleibt
        assert not r['geaendert'] and r['grund'] == 'neuerer Vermerk' and r['beobachten_id'] == r3['beobachten_id'], r
        assert etappen(j(pg, "select schule.cockpit_lesen(1);"))[(10, 'A')]['beobachtet']['id'] == r3['beobachten_id']
        r = beob(pg, f', "anfrage_id": "seite-0004", "zurueck": true, "beobachten_id": {r3["beobachten_id"]}')
        assert r['geaendert']
        r = beob(pg, f', "anfrage_id": "seite-0004", "zurueck": true, "beobachten_id": {r3["beobachten_id"]}')   # Wiederholung
        assert not r['geaendert'] and r['wiederholt']
        assert not beob(pg, f', "anfrage_id": "seite-0005", "zurueck": true, "beobachten_id": {r3["beobachten_id"]}')['geaendert']
        r = beob(pg, ', "anfrage_id": "seite-0002"')                                     # späte Wiederholung des Beobachtens: nichts neu
        assert not r['geaendert'] and r['wiederholt'] and r['aktiv'] is False
        assert etappen(j(pg, "select schule.cockpit_lesen(1);"))[(10, 'A')]['zustand'] == 'zu_besprechen'
        assert text(pg, "select count(*) from schule.cockpit_beobachten;") == '2'                   # Verlauf bleibt
        fa.append('Beobachten -> unten; neuer Fehler -> oben; Anfrage-ID: Wiederholung wirkungslos, andere Anfrage mit gleicher ID abgewiesen; '
                  'Zurückholen nur mit beobachten_id, alter Vermerk beendet keinen neueren; Verlauf bleibt')

        for schl, daten, meld in (('kind', '{"lernender_id": 1}', 'Nur Eltern/Lehrer'), ('fremd', '{"lernender_id": 1}', 'Kein Zugriff'),
                                  ('x', '{"lernender_id": 1}', 'Nicht angemeldet'), ('eltern', '{"lernender_id": 9}', 'Kind nicht gefunden')):
            pg.sql(f"select api.schule_cockpit_lesen('{schl}', '{daten}');", meld)
        pg.sql("select api.schule_cockpit_beobachten('kind', '{\"lernender_id\": 1, \"einheit_id\": 10, \"lernziel\": \"A\", \"anfrage_id\": \"seite-0009\"}');", 'Nur Eltern/Lehrer')
        pg.sql("select api.schule_cockpit_beobachten('eltern', '{\"lernender_id\": 1, \"einheit_id\": 10, \"lernziel\": \"X\", \"anfrage_id\": \"seite-0009\"}');", 'Etappe nicht gefunden')
        pg.sql("select api.schule_cockpit_beobachten('eltern', '{\"lernender_id\": 1, \"einheit_id\": 10, \"lernziel\": \"A\", \"zurueck\": \"ja\"}');", 'zurueck: true oder false')
        beob(pg, ', "anfrage_id": "kurz"', 'anfrage_id: 8')
        beob(pg, ', "anfrage_id": "seite-0010", "zurueck": true, "beobachten_id": "x"', 'beobachten_id: Zahl')
        fa.append('Rechte: Kind, fremder Zugang, unbekannte Sitzung, unbekanntes Kind abgewiesen; Eingaben geprüft')

        def negativ(vor, erwartet, was):
            out = pg.sql(f"do $n$ begin {vor} execute $p${einsp}$p$; raise exception 'NEGATIV DURCHGELAUFEN'; end $n$;", 'ERROR:')
            assert erwartet in fehlerzeile(out), (was, fehlerzeile(out)[:1500])
            fa.append(f'Abbruch: {was}')
        negativ("create or replace function schule.cockpit_fenster(p_l bigint) returns date language sql stable set search_path to '' as $f$ select current_date $f$;",
                'nicht im neuen Stand', 'Funktion fremd')
        negativ("alter table schule.cockpit_beobachten rename column von to von_x;", 'anders gebaut', 'Tabelle anders')
        negativ("alter table schule.versuch rename column dauer_ms to dauer_x;", 'DAUER-S', 'DAUER-S fehlt')
        negativ("update schule.regel set wert = '0' where schluessel = 'cockpit_fehler';", 'ungültigen Wert', 'Regel ungültig')
    finally:
        pg.ende()
    return fa


def main():
    probe, einsp = teil1()
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    for z in teil2(probe, einsp):
        print('  ok –', z)
    print('OK')


if __name__ == '__main__':
    main()
