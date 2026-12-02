"""Test für die Lese-Abfrage tools/tests/aus/fehlbild_analyse_lesen.sql (Fehlbild-Analyse, nur SELECT).

Teil 1: nur SELECT (kein insert/update/delete/create/alter/drop), keine Spalten mit Aufgabentexten oder Antwortinhalten in der Ausgabe.
Teil 2 (lokales PostgreSQL, kleiner NACHBAU mit erfundenen Daten – nicht die echte Datenbank): echte Funktionen fehlbild_finden und Trigger
  versuch_fehlbild (RB-S), versuch_wertung (I-3), fehler_endgueltig_am (LW-S 2); Fälle: Treffer gespeichert; Punkt als Dezimalzeichen; Trigger
  nicht gelaufen (Versuch vor dem Trigger); spätere Lücke; mehrdeutig; Aufgabe ohne Fehlbild; Test und Mischkarte; Testkind nicht in „gesamt“.
Aufruf: python3 -I tools/tests/fehlbild_analyse_test.py   (endet mit OK)
"""
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import regelbezug_sql_test as T  # noqa: E402

MIG = WURZEL / 'supabase/migrations'
SQL = (WURZEL / 'tools/tests/aus/fehlbild_analyse_lesen.sql').read_text(encoding='utf-8')
SQL_ET = (WURZEL / 'tools/tests/aus/fehlbild_etappen_lesen.sql').read_text(encoding='utf-8')


def funktion(datei, anfang):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(anfang)
    k = s.index('as $', i)
    tag = s[k + 3:s.index('$', k + 4) + 1]
    return s[i:s.index(tag + ';', s.index(tag, k + 3 + len(tag))) + len(tag) + 1]


def teil1():
  for q in (SQL, SQL_ET):
    code = '\n'.join(z for z in q.split('\n') if not z.lstrip().startswith('--'))
    assert code.strip().startswith('with') and not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|truncate|perform|grant)\b', code)
    assert not re.search(r"'(frage|antworten|loesungsweg|beschreibung)'", code), 'keine Texte in der Ausgabe'
    assert "'antwort'" not in code, 'kein Ausgabefeld antwort (Rohantworten prüft Teil 2 an der Ausgabe)'
  print('Teil 1 bestanden: nur SELECT, keine Texte, keine Rohantworten in der Ausgabe')


NACHBAU = r"""
create schema schule;
create table schule.lernender (id bigint primary key, ist_test boolean not null default false);
create table schule.thema (id bigint primary key);
create table schule.einheit (id bigint primary key, thema_id bigint);
create table schule.aufgabe (id bigint primary key, einheit_id bigint, variante_gruppe text, antworttyp text, pool text default 'uebung', typ text,
  loesung jsonb, antworten jsonb, frage jsonb, freigegeben boolean default true);
create table schule.versuch (id bigserial primary key, lernender_id bigint, aufgabe_id bigint, antwort jsonb, richtig boolean, am timestamptz default now(),
  anlauf smallint, testsitzung_id bigint, misch boolean, hilfe smallint default 0, wertung_fest text, wertung_offen boolean, fehlbild_nr smallint, fehlbild text);
create table schule.wdh_runde_etappe (lernender_id bigint, tag date, nr int, einheit_id bigint, lernziel text, bearbeitet_am timestamptz);
create table schule.aufgabe_fehlbild (aufgabe_id bigint, nr smallint, art text, luecke smallint, wert text, beschreibung text, fehlbild text, regel text,
  am timestamptz default now(), primary key (aufgabe_id, nr));
create function schule.thema_jahrgang(p bigint) returns jsonb language sql stable as $$ select jsonb_build_object('gym_by', 5 + p) $$;
"""

DATEN = r"""
insert into schule.lernender values (1, false), (2, false), (3, true);
insert into schule.thema values (1), (2);
insert into schule.einheit values (10, 1), (20, 2);
insert into schule.aufgabe (id, einheit_id, variante_gruppe, antworttyp, pool, loesung) values
  (101, 10, 'A', 'zahl', 'uebung', '{"wert": 12, "toleranz": 0.01}'),          -- Fehlbild 12,5
  (102, 10, 'A', 'auswahl', 'uebung', '{"index": 0}'),                          -- Fehlbild Index 2
  (103, 10, 'B', 'luecken', 'uebung', '{"werte": [3, 4]}'),                     -- Fehlbild Lücke 2 = 7
  (104, 10, 'B', 'zahl', 'uebung', '{"wert": 20, "toleranz": 1}'),              -- zwei Fehlbilder 10 und 11 (mehrdeutig bei 10,5)
  (105, 20, 'C', 'zahl', 'uebung', '{"wert": 5}'),                              -- ohne Fehlbild
  (106, 20, 'C', 'zahl', 'test', '{"wert": 5}');                                -- Test-Aufgabe ohne Fehlbild
insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung) values
  (101, 1, 'zahl', null, '12.5', 'x'), (102, 1, 'index', null, '2', 'x'), (103, 1, 'luecke', 2, '7', 'x'), (104, 1, 'zahl', null, '10', 'x'), (104, 2, 'zahl', null, '11', 'x');
-- vor dem Trigger gespeichert (RB-S noch nicht da): Auswahl mit passendem Fehlbild
insert into schule.versuch (lernender_id, aufgabe_id, antwort, richtig, am) values (1, 102, '{"index": 2}', false, now() - interval '20 days');
"""


def versuche():
    return '\n'.join([
        "create trigger versuch_fehlbild before insert on schule.versuch for each row execute function schule.versuch_fehlbild();",
        "insert into schule.versuch (lernender_id, aufgabe_id, antwort, richtig, am) values",
        "  (1, 101, '{\"wert\": \"12,5\"}', false, now() - interval '3 days'),",        # Treffer gespeichert
        "  (1, 101, '{\"wert\": \"12.5\"}', false, now() - interval '3 days'),",        # Punkt: App-Formatfehler, einfach trifft
        "  (1, 103, '{\"werte\": [\"5\", \"7\"]}', false, now() - interval '2 days'),", # spätere Lücke
        "  (2, 104, '{\"wert\": \"10,5\"}', false, now() - interval '2 days'),",        # mehrdeutig
        "  (2, 105, '{\"wert\": \"6\"}', false, now() - interval '1 days'),",           # ohne Fehlbild
        "  (3, 101, '{\"wert\": \"12,5\"}', false, now() - interval '1 days');",        # Testkind: nicht in gesamt
        "insert into schule.versuch (lernender_id, aufgabe_id, antwort, richtig, am, testsitzung_id) values (2, 106, '{\"wert\": \"4\"}', false, now(), 1);",
        "insert into schule.versuch (lernender_id, aufgabe_id, antwort, richtig, am, misch) values (2, 101, '{\"wert\": \"12,5\"}', false, now(), true);",
        "insert into schule.versuch (lernender_id, aufgabe_id, antwort, richtig, am) values (1, 101, '{\"wert\": \"12\"}', true, now());"])


def teil2():
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(bindir)
    try:
        pg.sql(NACHBAU
               + funktion('20261204_rb_s_regelbezug.sql', 'create or replace function schule.fehlbild_finden(') + '\n'
               + funktion('20261204_rb_s_regelbezug.sql', 'create or replace function schule.versuch_fehlbild(') + '\n'
               + funktion('20261120_i3_lernregeln_nachpruefung.sql', 'create or replace function schule.versuch_wertung(') + '\n'
               + funktion('20261123_lw_s_wackelt_status.sql', 'create or replace function schule.fehler_endgueltig_am(') + '\n'
               + DATEN + versuche())
        fp = lambda: pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by x::text)) from (select v::text x from schule.versuch v) q;")  # noqa: E731
        f0 = fp()
        out = pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + SQL)
        assert fp() == f0, 'nur lesen'
        zeilen = [json.loads(z) for z in out.split('\n') if z.startswith('{')]
        teil = {(z['teil'], z.get('gruppe')): z for z in zeilen}
        st = teil[('stand', None)]
        assert st['aufgabe_fehlbild_zeilen'] == 5 and st['aufgaben_mit_fehlbild'] == 4 and st['trigger_versuch_fehlbild'] is True, st
        g = teil[('summe', 'gesamt')]
        # gesamt (ohne Testkind): 1:101 ok, 1:101 Punkt, 1:103 Lücke, 1:102 vor Trigger, 2:104, 2:105, 2:106 Test, 2:101 Misch = 8 Fehler
        assert (g['fehler'], g['mit_fb'], g['ohne_fb'], g['gespeichert'], g['einfach'], g['haette']) == (8, 6, 2, 2, 6, 4), g
        assert g['haette_gruende'] == {'trigger_nicht_gelaufen': 1, 'punkt_als_dezimal': 1, 'nicht_erste_falsche_luecke': 1, 'mehrdeutig': 1}, g['haette_gruende']
        assert sorted(g['haette_aufgaben']) == [101, 102, 103, 104] and g['finden_jetzt'] == 3, g
        k1, k2 = teil[('summe', '1')], teil[('summe', '2')]
        assert (k1['fehler'], k1['gespeichert'], k2['fehler'], k2['gespeichert']) == (4, 1, 4, 1), (k1, k2)
        weg = teil[('je_weg', 'gesamt')]['werte']
        assert weg['test'] == [1, 0, 0, 0, 0] and weg['misch'] == [1, 1, 1, 1, 1] and weg['uebung'][0] == 6, weg
        form = teil[('je_antwortform', 'gesamt')]['werte']
        assert form['auswahl'] == [1, 1, 0, 1, 1] and form['luecken'] == [1, 1, 0, 0, 1], form
        assert any(k.startswith('uebung:zahl:wert') for k in teil[('je_form', 'gesamt')]['werte'])
        ab = teil[('abdeckung_alle_aufgaben', None)]
        assert ab['je_pool_typ']['uebung:zahl'] == [3, 2] and ab['je_pool_typ']['test:zahl'] == [1, 0], ab
        af = teil[('abdeckung_fehleraufgaben', 'gesamt')]
        assert (af['aufgaben'], af['davon_mit_fb']) == (6, 4), af
        assert not re.search(r'12,5|12\.5|"werte"', out.replace('"wert', '')), 'keine Antworten in der Ausgabe'
        # Etappen-Abfrage: Kind 1 hat Fehler ohne Fehlbild nur an 105? nein – Kind 2 an 105 (C) und 106 (Test, C); Kind 1 an keiner Aufgabe ohne Fehlbild
        pg.sql("""alter table schule.einheit add column inhalt jsonb;
                  update schule.einheit set inhalt = '{"etappen": [{"lernziel": "A"}, {"lernziel": "B"}]}' where id = 10;
                  update schule.einheit set inhalt = '{"etappen": [{"lernziel": "C"}, {"lernziel": "D"}]}' where id = 20;
                  create table schule.karte_stand (lernender_id bigint, einheit_id bigint, lernziel text, sitzt boolean);
                  insert into schule.karte_stand values (1, 10, 'A', true), (2, 20, 'C', false);
                  insert into schule.aufgabe (id, einheit_id, variante_gruppe, antworttyp, pool, loesung) values (107, 20, 'C', 'auswahl', 'uebung', '{"index": 1}');""")
        f0 = fp()
        et = [json.loads(z) for z in pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + SQL_ET).split('\n') if z.startswith('{')]
        assert fp() == f0, 'nur lesen'
        e = {(z['teil'], z['lernender_id']): z['etappen'] for z in et}
        assert e[('fehler_etappen', 1)] == [], e[('fehler_etappen', 1)]
        c = e[('fehler_etappen', 2)]
        assert len(c) == 1 and (c[0]['einheit_id'], c[0]['lernziel'], c[0]['fehler'], c[0]['fehler_ohne_fb'], c[0]['aufgaben'], c[0]['ohne_fb']) == (20, 'C', 2, 2, 3, 3), c
        assert c[0]['ohne_fb_je_typ'] == {'zahl': 2, 'auswahl': 1} and c[0]['sitzt'] is False
        n1 = [(x['einheit_id'], x['lernziel']) for x in e[('naechste_etappen', 1)]]
        assert n1 == [(10, 'B')], n1   # Kind 1: nur in Flug 10 gearbeitet, A gelandet
        n2 = [(x['einheit_id'], x['lernziel'], x.get('fehler')) for x in e[('naechste_etappen', 2)]]
        assert n2 == [(10, 'A', 1), (10, 'B', 1), (20, 'C', 2), (20, 'D', None)], n2
        assert not re.search(r'12,5|Aufgabe ', json.dumps(et))
        print('Etappen-Abfrage bestanden: Fehler-Etappen ohne Fehlbild-Abdeckung je Kind, nächste Etappen im Fahrplan, nur lesen')
        print(f'Teil 2 bestanden: {len(zeilen)} JSON-Zeilen; Gründe trigger_nicht_gelaufen, punkt_als_dezimal, nicht_erste_falsche_luecke, mehrdeutig erkannt; '
              'Wege test/misch/uebung, Antwortformen, Abdeckung, Testkind nicht in gesamt; nur lesen')
    finally:
        pg.ende()


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
