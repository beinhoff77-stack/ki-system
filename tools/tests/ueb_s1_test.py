"""Test für UEB-S1: tools/tests/ueb_s1_einspielen.py, Migration 20261231_ueb_s1.sql, Pakete unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; Paket/Probe/Rücknahme je eine do-Anweisung ohne DROP/DELETE/Trigger; Lese-Datei nur SELECT; Anker in der Repo-Fassung genau einmal;
  die Edge lernen-api kennt schule_reise_karte schon (keine neue Aktion, keine Änderung nötig).
Teil 2 (lokales PostgreSQL, NACHBAU – NICHT die echte Datenbank): karte_faellig, karte_wdh_in, heute_tag, lern_datum, wd_regel, wdh_runde_groesse, versuch_wertung,
  thema_einheit und api.schule_reise_karte in der Repo-Fassung; schule.reise_karte als kleiner Nachbau. Fälle: alles auf Anhieb, erlassen 1 und 2, wieder aufgegangen
  (mit und ohne Spur), gesetzt, noch keine Wiederholung, abgelegt, Tag ohne Runde, Stau über mehrere Tage, Kind ohne Runden, Rechte (Kind/Leiter);
  Lese-Datei, Probe (rollt zurück), Einspielen, Zweitlauf, Rücknahme; Laufzeit mit vielen Versuchen.
Aufruf: python3 -I tools/tests/ueb_s1_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import ueb_s1_einspielen as E  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
MIG = WURZEL / 'supabase/migrations'
ZAHLEN = {'faelle': 0}


def auszug(datei, anfang, ende):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(anfang)
    return s[i:s.index(ende, i) + len(ende)]


def check(bedingung, text):
    ZAHLEN['faelle'] += 1
    assert bedingung, text


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/ueb_s1_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    for name in ('ueb_s1_einspielen.sql', 'ueb_s1_probe.sql', 'ueb_s1_ruecknahme.sql'):
        t = (AUS / name).read_text(encoding='utf-8')
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert code.strip().startswith('do $ub1') and not re.search(r'(?i)\b(drop|delete)\b|create trigger', code), name
        assert len(re.findall(r'(?m)^do \$', t)) == 1, name
    code = '\n'.join(z for z in (AUS / 'ueb_s1_lesen.sql').read_text(encoding='utf-8').split('\n') if not z.lstrip().startswith('--'))
    assert code.strip().startswith('select') and not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|perform)\b', code)
    assert (MIG / '20261125_rd_s_reise.sql').read_text(encoding='utf-8').count(E.API_ANKER) == 1
    # keine schreibende Anweisung in den neuen Funktionen
    for f, kopf, t, k in E.NEU:
        c = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?i)\b(insert|update|delete|drop|truncate|alter)\b', c), f
    edge = (WURZEL / 'supabase/functions/lernen-api/index.ts').read_text(encoding='utf-8')
    assert "schule_reise_karte: ['lernender_id']" in edge and 'UEB-S1' not in edge
    print('Teil 1 bestanden: Dateien auf dem Stand, je eine do-Anweisung ohne DROP/DELETE/Trigger, neue Funktionen nur lesend, Lese-Datei nur SELECT, Anker einmal, Edge braucht nichts')


def text(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def j(pg, sql):
    return json.loads(text(pg, sql))


NACHBAU = r"""
create role anon nologin; create role authenticated nologin; create role council_mcp nologin;
create schema schule; create schema api;
create table schule.lernender (id bigint primary key, anzeigename text, klasse int, aktiv boolean default true, zeitzone text);
create table schule.regel (schluessel text primary key, wert jsonb, hinweis text);
create table schule.thema (id bigint primary key, unterthema text);
create table schule.einheit (id bigint primary key, thema_id bigint, status text default 'freigegeben', version int default 1, inhalt jsonb default '{}');
create table schule.aufgabe (id bigint primary key, einheit_id bigint, variante_gruppe text, pool text default 'uebung');
create table schule.versuch (id bigserial primary key, lernender_id bigint, aufgabe_id bigint, richtig boolean, hilfe smallint default 0, am timestamptz default now(),
  anlauf smallint, misch boolean not null default false, testsitzung_id bigint, wertung_fest text);
create table schule.lerntag (lernender_id bigint, fach text, datum date, zeitzone text, primary key (lernender_id, fach, datum));
create table schule.sterne (lernender_id bigint, menge int, grund text, bezug text, unique (lernender_id, grund, bezug));
create table schule.karte_stand (lernender_id bigint, einheit_id bigint, lernziel text, serie int default 0, richtig int default 0, falsch int default 0,
  sitzt boolean default false, sitzt_am timestamptz, wdh_stufe smallint not null default 0, faellig_am timestamptz, zuletzt timestamptz,
  wdh_ab timestamptz, wdh_lerntage smallint, wdh_fehler smallint not null default 0, gesetzt_am timestamptz, wdh_gesetzt_am timestamptz, geoeffnet_am timestamptz,
  landung_art text, landung jsonb, wdh_erlass jsonb, wdh_sprung smallint not null default 0, wdh_fragen jsonb not null default '{}', primary key (lernender_id, einheit_id, lernziel));
create table schule.wdh_runde (lernender_id bigint not null, tag date not null, ziel integer not null default 0, faellig integer not null default 0,
  angelegt_am timestamptz not null default now(), fertig_am timestamptz, primary key (lernender_id, tag));
create table schule.wdh_runde_etappe (lernender_id bigint not null, tag date not null, nr integer not null, einheit_id bigint not null, lernziel text not null,
  bearbeitet_am timestamptz, primary key (lernender_id, tag, einheit_id, lernziel), foreign key (lernender_id, tag) references schule.wdh_runde (lernender_id, tag));
-- Stand „WDH-R1 und WDH-R2 eingespielt“ (wie live): Sicherung der Rückwirkung, Zähler-Trigger ohne Spaltenliste, Regeln; R3: eigene Sicherung
create table schule.wdh_rueckwirkung_sicherung (lauf text not null, lernender_id bigint not null, einheit_id bigint not null, lernziel text not null, teil text not null, art text,
  vorher jsonb not null, nachher jsonb not null, sterne_bezug text, sterne_menge integer not null default 0, am timestamptz not null default now(), zurueck_am timestamptz, zurueck_sterne integer,
  primary key (lauf, lernender_id, einheit_id, lernziel));
create table schule.wdh_zurueckgabe_sicherung (lauf text not null, lernender_id bigint not null, einheit_id bigint not null, lernziel text not null, protokoll_id bigint not null default 1,
  verloren integer not null default 0, vorher jsonb not null, nachher jsonb not null, am timestamptz not null default now(), zurueck_am timestamptz, primary key (lauf, lernender_id, einheit_id, lernziel));
create function schule.karte_wdh_zaehler() returns trigger language plpgsql as $$ begin return new; end $$;
create trigger karte_wdh_zaehler before update on schule.karte_stand for each row execute function schule.karte_wdh_zaehler();
create table schule.flug_stufe (lernender_id bigint, thema_id bigint, stufe text);
create function schule.ist_leiter(p text) returns boolean language sql as $$ select p = 'leiter' $$;
create function schule.zugriff(p text, l bigint) returns bigint language sql as $$ select 1::bigint $$;
create function schule.reise_karte(p_l bigint) returns jsonb language plpgsql stable security definer set search_path to '' as $f$
begin
  return jsonb_build_object('gruppe', 'x', 'kontinente', jsonb_build_array(jsonb_build_object('id', 1, 'fluege',
    (select coalesce(jsonb_agg(jsonb_build_object('thema_id', s.thema_id, 'stufe', s.stufe, 'titel', 'T' || s.thema_id) order by s.thema_id), '[]'::jsonb)
       from schule.flug_stufe s where s.lernender_id = p_l))), 'naechster_start', null);
end $f$;
insert into schule.regel values ('wdh_rueckfall', '0', null), ('wdh_fragen_zaehlen', '1', null), ('wdh_erlass_direkt', '2', null), ('wdh_erlass_sauber', '1', null), ('wdh_spruenge_max', '2', null);
insert into schule.lernender (id, anzeigename, klasse, zeitzone) values (1, 'Kind 1', 5, 'UTC'), (2, 'Kind 2', 8, 'UTC'), (3, 'Kind 3', 5, 'UTC'), (4, 'Kind 4', 5, 'UTC'), (5, 'Kind 5', 5, 'UTC');
insert into schule.thema values (1, 'Flug eins'), (2, 'Flug zwei'), (3, 'Flug drei');
insert into schule.einheit (id, thema_id, inhalt) values
  (10, 1, '{"etappen": [{"lernziel": "e1"}, {"lernziel": "e2"}, {"lernziel": "e3"}, {"lernziel": "e4"}, {"lernziel": "e5"}, {"lernziel": "e6"}, {"lernziel": "e7"}, {"lernziel": "e8"}]}'),
  (20, 2, '{"etappen": [{"lernziel": "z1"}]}'), (30, 3, '{"etappen": []}'),
  (40, 4, '{"etappen": [{"lernziel": "r1"}, {"lernziel": "r2"}, {"lernziel": "r3"}, {"lernziel": "r4"}, {"lernziel": "r5"}, {"lernziel": "r6"}, {"lernziel": "r7"}, {"lernziel": "r8"}, {"lernziel": "r9"}, {"lernziel": "r10"}, {"lernziel": "r11"}]}');
insert into schule.aufgabe select 100 + i, 10, 'e' || ((i - 1) / 3 + 1), 'uebung' from generate_series(1, 24) i;   -- drei Aufgaben je Etappe
insert into schule.flug_stufe values (1, 1, 'wiederholung'), (1, 2, 'dran'), (2, 1, 'dran'), (3, 3, 'komplett'), (5, 4, 'wiederholung');
"""

# Zeitpunkte relativ zu jetzt (UTC, Kind 1)
SZENARIO = r"""
create temp table h on commit drop as select (now() at time zone 'UTC')::date heute;
-- Lerntage: gestern, vorgestern, vor 4 Tagen (Mathematik)
insert into schule.lerntag select 1, 'Mathematik', heute - n, 'UTC' from h, unnest(array[1, 2, 4, 6, 7]) n;
-- e1: direkt, 2 bestanden, noch nichts erlassen
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung) values
 (1, 10, 'e1', true, now() - interval '10 days', 2, now() + interval '5 days', now() - interval '2 days', 7, 'direkt', jsonb_build_object('am', now() - interval '10 days', 'wieder_gelandet', false));
-- e2: sauber, erlassen 1 -> stufe 2
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, wdh_erlass) values
 (1, 10, 'e2', true, now() - interval '12 days', 2, now() + interval '5 days', now() - interval '2 days', 7, 'sauber', jsonb_build_object('am', now() - interval '12 days'),
  jsonb_build_object('erlassen', 1, 'bestanden', true, 'art', 'sauber'));
-- e3: direkt, erlassen 2 -> stufe 3
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, wdh_erlass) values
 (1, 10, 'e3', true, now() - interval '12 days', 3, now() + interval '14 days', now() - interval '1 days', 14, 'direkt', jsonb_build_object('am', now() - interval '12 days'),
  jsonb_build_object('erlassen', 2, 'bestanden', true, 'art', 'direkt'));
-- e4: wieder aufgegangen, erneut gelandet; Spur: Wiederholungs-Sterne mit der Epoche der ersten Landung (vor 20 Tagen)
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, geoeffnet_am) values
 (1, 10, 'e4', true, now() - interval '3 days', 1, now() + interval '2 days', now() - interval '3 days', 3, 'sauber', jsonb_build_object('am', now() - interval '3 days', 'wieder_gelandet', true),
  now() - interval '5 days');
insert into schule.sterne select 1, 10, 'wdh', 'wdh:10:e4:' || extract(epoch from now() - interval '20 days')::bigint;
-- e5: wieder aufgegangen ohne Spur
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, geoeffnet_am) values
 (1, 10, 'e5', true, now() - interval '4 days', 0, now() - interval '3 days', now() - interval '4 days', 1, 'sauber', jsonb_build_object('am', now() - interval '4 days', 'wieder_gelandet', true),
  now() - interval '6 days');
-- e6: gesetzt (Kann er), noch keine Wiederholung
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, gesetzt_am) values
 (1, 10, 'e6', true, now() - interval '8 days', 0, now() + interval '1 days', now() - interval '8 days', 1, now() - interval '8 days');
-- e7: gerade gelandet, Wiederholung A steht an (fällig)
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung) values
 (1, 10, 'e7', true, now() - interval '1 days', 0, now(), now() - interval '1 days', 1, 'direkt', jsonb_build_object('am', now() - interval '1 days'));
-- e8: abgelegt
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, landung_art, landung) values
 (1, 10, 'e8', true, now() - interval '60 days', 4, 'sauber', jsonb_build_object('am', now() - interval '60 days'));
-- Versuche (3 Aufgaben je Etappe: e1 = 101..103, e2 = 104..106 …): e1: 4 vor der Landung (1 Fehler, am nächsten Tag weitergegangen), 3 danach (1 Fehler)
insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, am, anlauf) values
 (1, 101, true, 0, now() - interval '11 days' + interval '1 min', 1), (1, 101, false, 0, now() - interval '11 days' + interval '2 min', 1), (1, 102, true, 0, now() - interval '10 days' - interval '2 min', 1),
 (1, 102, true, 0, now() - interval '10 days', 1),
 (1, 103, true, 0, now() - interval '5 days', 1), (1, 103, false, 0, now() - interval '4 days', 1), (1, 101, true, 0, now() - interval '3 days', 1);
insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, am, anlauf, misch) values (1, 102, true, 0, now() - interval '2 days', 1, true);
-- e4: vor der ersten Landung (Spur: vor 20 Tagen) 2 Aufgaben, danach Misch am 15. Tag davor und 1 Übung vor 4 Tagen
insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, am, anlauf, misch) values
 (1, 110, true, 0, now() - interval '21 days', 1, false), (1, 110, true, 0, now() - interval '20 days' - interval '1 min', 1, false),
 (1, 110, false, 0, now() - interval '15 days', 1, true), (1, 111, true, 0, now() - interval '4 days', 1, false);
-- Runden Kind 1: heute-7: faellig 20, 6 gemacht; -6: 22, 6; -5: keine; -4: 25, 6; -3/-2 keine; -1: 19, 4 von 6 bearbeitet; heute: 17, 2 von 6
insert into schule.wdh_runde (lernender_id, tag, ziel, faellig)
  select 1, heute + t, 6, f from h, (values (-7, 20), (-6, 22), (-4, 25), (-1, 19), (0, 17)) q(t, f);
insert into schule.wdh_runde_etappe (lernender_id, tag, nr, einheit_id, lernziel, bearbeitet_am)
  select 1, heute + t, n, 10, 'r' || n, case when n <= g then now() end from h, (values (-7, 6), (-6, 6), (-4, 6), (-1, 4), (0, 2)) q(t, g), generate_series(1, 6) n;
-- Kind 5: Position der erlassenen Wiederholungen nach WDH-R1 (Rückwirkung), Teil B, fehlende/zurückgenommene/veraltete Sicherung, R3, Neu-Landung, gesetzt nach direkter Landung
create temp table rw (lz text, stufe int, alt int, n int, art text, mit_sicherung boolean, zurueck boolean, sich_am text, gesetzt boolean, teil text);
insert into rw values ('r1', 3, 1, 2, 'direkt', true, false, null, false, 'A'), ('r2', 4, 2, 2, 'direkt', true, false, null, false, 'A'), ('r3', 4, 3, 1, 'sauber', true, false, null, false, 'A'),
  ('r4', 2, 0, 2, 'gesetzt', true, false, null, true, 'B'), ('r5', 3, 1, 2, 'direkt', false, false, null, false, 'A'), ('r6', 3, 1, 2, 'direkt', true, true, null, false, 'A'),
  ('r7', 3, 1, 2, 'direkt', true, false, '2026-11-01T10:00:00+00:00', false, 'A');
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, gesetzt_am, wdh_erlass, wdh_sprung)
  select 5, 40, lz, true, now() - interval '30 days', stufe, now() + interval '3 days', now() - interval '1 days', 7,
         case when gesetzt then null else art end, case when gesetzt then null else jsonb_build_object('am', now() - interval '30 days') end,
         case when gesetzt then now() - interval '30 days' end,
         jsonb_build_object('erlassen', n, 'bestanden', true, 'art', art, 'weg', 'rueckwirkung', 'sterne', 0, 'vorher', null, 'am', '2026-12-04T10:00:00+00:00'), n from rw;
insert into schule.wdh_rueckwirkung_sicherung (lauf, lernender_id, einheit_id, lernziel, teil, art, vorher, nachher, zurueck_am)
  select 'wdh_r1', 5, 40, lz, teil, art, jsonb_build_object('wdh_stufe', alt, 'wdh_sprung', 0), jsonb_build_object('wdh_stufe', stufe, 'wdh_erlass', jsonb_build_object('am', coalesce(sich_am, '2026-12-04T10:00:00+00:00'))),
         case when zurueck then now() end from rw where mit_sicherung;
-- r8: R1 alt 2 + 2 erlassen (Positionen C und D), danach Plan-Zurücksetzen (Stufe 0) und R3 gibt 3 Stufen zurück (nachher 3): Vermerk und Sicherung bleiben.
-- Vorrang „bestanden“: A, B, C (die 3 zurückgegebenen) sind bestanden, also auch C trotz R1-Erlass; D ist noch nicht erreicht (dran) -> bbbds
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, wdh_erlass, wdh_sprung) values
  (5, 40, 'r8', true, now() - interval '30 days', 3, now() + interval '3 days', now() - interval '1 days', 14, 'direkt', jsonb_build_object('am', now() - interval '30 days'),
   jsonb_build_object('erlassen', 2, 'bestanden', true, 'art', 'direkt', 'weg', 'rueckwirkung', 'vorher', null, 'am', '2026-12-04T10:00:00+00:00'), 2);
insert into schule.wdh_rueckwirkung_sicherung (lauf, lernender_id, einheit_id, lernziel, teil, art, vorher, nachher) values
  ('wdh_r1', 5, 40, 'r8', 'A', 'direkt', '{"wdh_stufe": 2}', '{"wdh_stufe": 4, "wdh_erlass": {"am": "2026-12-04T10:00:00+00:00"}}');
insert into schule.wdh_zurueckgabe_sicherung (lauf, lernender_id, einheit_id, lernziel, verloren, vorher, nachher) values ('wdh_r3', 5, 40, 'r8', 3, '{"wdh_stufe": 0}', '{"wdh_stufe": 3}');
-- R3-Fälle: r12 ohne R1-Vermerk; r13/r14/r15 mit R1 Teil A ab alter Stufe 1/2/3; r16 Teil B; r17 R3-Zeile zurückgenommen
create temp table r3f (lz text, stufe int, alt int, n int, gesetzt boolean, vor int, zurueck boolean);
insert into r3f values ('r12', 3, null, 0, false, 0, false), ('r13', 3, 1, 2, false, 1, false), ('r14', 4, 2, 2, false, 3, false), ('r15', 4, 3, 1, false, 0, false),
  ('r16', 3, 0, 2, true, 2, false), ('r17', 3, 1, 2, false, 0, true);
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, gesetzt_am, wdh_erlass, wdh_sprung)
  select 5, 40, lz, true, now() - interval '30 days', stufe, now() + interval '3 days', now() - interval '1 days', 14, case when gesetzt then null else 'direkt' end,
         case when gesetzt then null else jsonb_build_object('am', now() - interval '30 days') end, case when gesetzt then now() - interval '30 days' end,
         case when n > 0 then jsonb_build_object('erlassen', n, 'bestanden', true, 'art', 'direkt', 'weg', 'rueckwirkung', 'vorher', null, 'am', '2026-12-04T10:00:00+00:00') end, n from r3f;
insert into schule.wdh_rueckwirkung_sicherung (lauf, lernender_id, einheit_id, lernziel, teil, art, vorher, nachher)
  select 'wdh_r1', 5, 40, lz, case when gesetzt then 'B' else 'A' end, 'direkt', jsonb_build_object('wdh_stufe', alt), jsonb_build_object('wdh_stufe', alt + n, 'wdh_erlass', jsonb_build_object('am', '2026-12-04T10:00:00+00:00')) from r3f where n > 0;
insert into schule.wdh_zurueckgabe_sicherung (lauf, lernender_id, einheit_id, lernziel, verloren, vorher, nachher, zurueck_am)
  select 'wdh_r3', 5, 40, lz, stufe - vor, jsonb_build_object('wdh_stufe', vor), jsonb_build_object('wdh_stufe', stufe), case when zurueck then now() end from r3f;
-- r18 (Regression „neue Landung nach R3“): R3 gab 2 Stufen zurück, danach wurde die Etappe neu gelandet (sitzt_am NACH dem am der R3-Zeile); der R1-Vermerk (Erlass B, C) gilt wieder allein -> beeds
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, wdh_erlass, wdh_sprung) values
  (5, 40, 'r18', true, now() - interval '2 days', 3, now() + interval '3 days', now() - interval '1 days', 14, 'direkt', jsonb_build_object('am', now() - interval '2 days'),
   jsonb_build_object('erlassen', 2, 'bestanden', true, 'art', 'direkt', 'weg', 'rueckwirkung', 'vorher', null, 'am', '2026-12-04T10:00:00+00:00'), 2);
insert into schule.wdh_rueckwirkung_sicherung (lauf, lernender_id, einheit_id, lernziel, teil, art, vorher, nachher) values
  ('wdh_r1', 5, 40, 'r18', 'A', 'direkt', '{"wdh_stufe": 1}', '{"wdh_stufe": 3, "wdh_erlass": {"am": "2026-12-04T10:00:00+00:00"}}');
insert into schule.wdh_zurueckgabe_sicherung (lauf, lernender_id, einheit_id, lernziel, verloren, vorher, nachher, am) values ('wdh_r3', 5, 40, 'r18', 2, '{"wdh_stufe": 1}', '{"wdh_stufe": 3}', now() - interval '5 days');
-- r9: nach Wiederöffnen und neuer Landung ist wdh_erlass null (Trigger) – die alte Sicherungszeile (nicht zurückgenommen) darf nichts bewirken
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, geoeffnet_am) values
  (5, 40, 'r9', true, now() - interval '2 days', 2, now() + interval '3 days', now() - interval '1 days', 7, 'sauber', jsonb_build_object('am', now() - interval '2 days', 'wieder_gelandet', true), now() - interval '9 days');
insert into schule.wdh_rueckwirkung_sicherung (lauf, lernender_id, einheit_id, lernziel, teil, art, vorher, nachher) values
  ('wdh_r1', 5, 40, 'r9', 'A', 'direkt', '{"wdh_stufe": 1}', '{"wdh_stufe": 3, "wdh_erlass": {"am": "2026-12-04T10:00:00+00:00"}}');
-- r10: vor langer Zeit direkt gelandet, danach „Kann er – aber wiederholen“ (wdh_gesetzt_am) gesetzt, Stufe 0
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, wdh_gesetzt_am) values
  (5, 40, 'r10', true, now() - interval '20 days', 0, now() + interval '2 days', now() - interval '3 days', 1, 'direkt', jsonb_build_object('am', now() - interval '20 days'), now() - interval '3 days');
-- r11: normaler WD-6-Erlass (checkin), Stufe 3: Positionen direkt nach der ersten
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, wdh_erlass, wdh_sprung) values
  (5, 40, 'r11', true, now() - interval '12 days', 3, now() + interval '14 days', now() - interval '1 days', 14, 'direkt', jsonb_build_object('am', now() - interval '12 days'),
   jsonb_build_object('erlassen', 2, 'bestanden', true, 'art', 'direkt', 'weg', 'checkin'), 2);
-- Kind 3: 60 fällige Etappen im Anfangszustand (ohne Landungsart, kein Erlass), Kind 4 (Laufzeit) wird im Test gebaut
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage)
  select 3, 30, 'z' || n, true, now() - interval '3 days', 0, now() - interval '1 days', now() - interval '2 days', 1 from generate_series(1, 60) n;
"""


def teil2():
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(T.pg_bin())
    try:
        bauen = (NACHBAU + auszug('20261122_wd_s3_frische_aufgaben.sql', 'create or replace function schule.lern_datum', '$function$;') + '\n'
                 + auszug('20261120_i2_lernregeln.sql', 'create or replace function schule.heute_tag', '$function$;') + '\n'
                 + auszug('20261116_w150_r3_wiederholung_lerntage.sql', 'create or replace function schule.karte_faellig(', '$function$;') + '\n'
                 + auszug('20261119_la_4_kann_schon_fluege.sql', 'create or replace function schule.karte_wdh_in(', '$function$;') + '\n'
                 + auszug('20261122_wd_s_wiederholungen.sql', 'create or replace function schule.wd_regel(', '$function$;') + '\n'
                 + auszug('20261122_wd_s_wiederholungen.sql', 'create or replace function schule.wdh_runde_groesse(', '$function$;') + '\n'
                 + auszug('20261120_i3_lernregeln_nachpruefung.sql', 'create or replace function schule.versuch_wertung(', '$function$;') + '\n'
                 + auszug('20261120_lb3_kann_wiederholen.sql', 'create or replace function schule.thema_einheit(', '$function$;') + '\n'
                 + auszug('20261125_rd_s_reise.sql', 'create or replace function api.schule_reise_karte', 'end $$;') + '\n')
        pg.sql(bauen)
        pg.sql(SZENARIO)
        heute = j(pg, "select to_jsonb(schule.heute_tag(1));")
        api_alt = text(pg, "select md5(prosrc) from pg_proc where oid = 'api.schule_reise_karte(text, jsonb)'::regprocedure;")
        le = j(pg, (AUS / 'ueb_s1_lesen.sql').read_text(encoding='utf-8'))
        check(le['api']['anker'] == 1 and le['api']['neu'] == 0 and le['api']['md5_prosrc'] == api_alt and le['fehlende_funktionen'] == [], le)
        # gebundene Datei mit falschem Ausgangs-md5 bricht ab, nichts geändert
        import tempfile
        with tempfile.TemporaryDirectory() as dd:
            gebunden = E.paket(False, 'f' * 32)
            pg.sql(gebunden, 'hat nicht den geprüften Stand')
        # ---------- Probe: rollt zurück ----------
        out = pg.sql((AUS / 'ueb_s1_probe.sql').read_text(encoding='utf-8'), 'UEB-S1 PROBELAUF')
        kern = out[out.index('UEB-S1 PROBELAUF'):].split('\n')[0]
        check('PROBELAUF bestanden' in kern and len(kern) < 600 and 'md5(prosrc) ' + api_alt in kern and 'md5(pg_get_functiondef) b1c51c3443524bd533f1bb689258545b' in kern, kern)
        check(text(pg, "select md5(prosrc) from pg_proc where oid = 'api.schule_reise_karte(text, jsonb)'::regprocedure;") == api_alt
              and text(pg, "select to_regprocedure('schule.ueb_s1_karte(boolean, bigint)') is null;") == 't', 'Probe zurückgerollt')
        print('Probe:', kern)
        # ---------- Einspielen, Zweitlauf ----------
        out = pg.sql((AUS / 'ueb_s1_einspielen.sql').read_text(encoding='utf-8'))
        check('UEB-S1 eingespielt' in out, out[-600:])
        api_neu = text(pg, "select md5(prosrc) from pg_proc where oid = 'api.schule_reise_karte(text, jsonb)'::regprocedure;")
        check(api_neu != api_alt, 'api geändert')
        check('schon eingespielt, nichts geändert' in pg.sql((AUS / 'ueb_s1_einspielen.sql').read_text(encoding='utf-8')), 'Zweitlauf')
        # ---------- Rechte ----------
        kind = j(pg, "select api.schule_reise_karte('kind', '{\"lernender_id\": 1}');")
        lt = j(pg, "select api.schule_reise_karte('leiter', '{\"lernender_id\": 1}');")
        bisher = j(pg, "select jsonb_build_object('ok', true, 'lernender_id', 1) || schule.reise_karte(1);")
        check(kind == bisher, 'Kind: Antwort Byte für Byte wie bisher')
        check('wdh_tage' not in kind and all('wdh_matrix' not in f for k in kind['kontinente'] for f in k['fluege']), 'Kind ohne neue Felder')
        check('wdh_tage' in lt, 'Leiter mit wdh_tage')
        lt5 = j(pg, "select api.schule_reise_karte('leiter', '{\"lernender_id\": 5}');")
        fl = {f['thema_id']: f for k in lt['kontinente'] for f in k['fluege']}
        check('wdh_matrix' in fl[1] and 'wdh_matrix' not in fl[2], 'wdh_matrix nur am fertigen Flug')
        et = {e['lernziel']: e for e in fl[1]['wdh_matrix']['etappen']}
        check([e['lernziel'] for e in fl[1]['wdh_matrix']['etappen']] == [f'e{i}' for i in range(1, 9)], 'Reihenfolge wie im Flug')

        def st(e):
            return ''.join(x['status'][0] for x in et[e]['wdh'])
        d = lambda n: str(__import__('datetime').date.fromisoformat(heute) - __import__('datetime').timedelta(days=n))  # noqa: E731
        # e1 direkt, 2 bestanden
        e = et['e1']
        check(e['erlass_genau'] is True, e)
        check(st('e1') == 'bbdss' and e['landung_art'] == 'direkt' and e['landung_genau'] is True and e['landung_am'] == d(10) and e['wieder_auf_am'] is None, e)
        check((e['aufgaben_bis'], e['fehler_bis']) == (3, 1) or (e['aufgaben_bis'], e['fehler_bis']) == (4, 1), e)   # bis zur Landung (inkl. 11 Tage zuvor)
        check(all(x['fragen'] is None for x in e['wdh']) and [x['name'] for x in e['wdh']] == list('ABCDE'), 'fragen null, A-E')
        check(e['naechste_in'] == 5, e)          # 7 Lerntage ab wdh_ab; gestern und heute zählen -> 5
        check(st('e2') == 'bedss' and et['e2']['landung_art'] == 'sauber', et['e2'])       # erlassen 1
        check(st('e3') == 'beeds' and et['e3']['landung_art'] == 'direkt', et['e3'])                      # erlassen 2
        e = et['e4']
        check(e['landung_am'] == d(20) and e['landung_genau'] is False and e['wieder_auf_am'] == d(5) and st('e4') == 'bdsss', e)
        check((e['aufgaben_bis'], e['fehler_bis']) == (2, 0) and e['aufgaben_danach'] == 2 and e['fehler_danach'] == 1, e)
        e = et['e5']
        check(e['landung_am'] == d(4) and e['landung_genau'] is False and e['wieder_auf_am'] == d(6) and st('e5') == 'dssss', e)
        e = et['e6']
        check(e['landung_art'] == 'gesetzt' and e['aufgaben_bis'] is None and e['fehler_bis'] is None and e['landung_am'] == d(8) and st('e6') == 'dssss', e)
        e = et['e7']
        check(st('e7') == 'dssss' and e['naechste_in'] == 0, e)
        e = et['e8']
        check(st('e8') == 'bbbbb' and e['naechste_in'] is None and 'd' not in st('e8'), e)
        for x in et.values():
            check(sum(1 for w in x['wdh'] if w['status'] == 'dran') <= 1 and len(x['wdh']) == 5, x)
        # e1 Zählung: Übung bis zur Landung: 4 Versuche bis sitzt_am (11 Tage + 10 Tage); danach 3 Übungen und 1 Mischkarte
        check(et['e1']['aufgaben_danach'] == 4 and et['e1']['fehler_danach'] == 1, et['e1'])
        # ---------- wdh_tage Kind 1: Stau über mehrere Tage, Tage ohne Runde ----------
        wt = lt['wdh_tage']; T_ = wt['tage']
        check(len(T_) == 15 and T_[7]['datum'] == heute and T_[0]['datum'] == d(7) and T_[14]['datum'] == str(__import__('datetime').date.fromisoformat(heute) + __import__('datetime').timedelta(days=7)), 'Fenster')
        bild = [(t['neu_faellig'], t['uebertrag'], t['in_runde'], t['gemacht'], t['liegen_geblieben'], t['runde']) for t in T_[:8]]
        erwartet = [(20, 0, 6, 6, 14, True), (8, 14, 6, 6, 16, True), (0, 16, 0, 0, 16, False), (9, 16, 6, 6, 19, True), (0, 19, 0, 0, 19, False),
                    (0, 19, 0, 0, 19, False), (0, 19, 6, 4, 15, True), (2, 15, 6, 2, 15, True)]
        check(bild == erwartet, bild)
        # Lerntage-Zeilen liegen bei heute-1, -2, -4, -6, -7; Index 0 = heute-7
        check([t['lerntag'] for t in T_[:8]] == [True, True, False, True, False, True, True, False], [t['lerntag'] for t in T_[:8]])
        check(wt['rueckstand_heute'] == 15 and wt['rueckstand_vor_7'] == 14, wt)
        check(all(t['runde_max'] == 10 for t in T_) and wt['schaffbar_7'] == 70 and wt['schleifen_anzahl'] is None, 'Rundengröße Klasse 5 = 10')
        check(all(t['gemacht'] is None and t['voraussichtlich'] for t in T_[8:]) and not any(t['voraussichtlich'] for t in T_[:8]), 'Zukunft ohne gemacht')
        check(wt['faellig_7'] == sum(t['neu_faellig'] for t in T_[8:]), 'faellig_7')
        check(sum(wt['verteilung'].values()) == 7, wt['verteilung'])    # 7 Etappen im Takt (e8 abgelegt zählt nicht)
        check(wt['verteilung'] == {'A': 3, 'B': 1, 'C': 2, 'D': 1, 'E': 0}, wt['verteilung'])   # Stufen e1 2, e2 2, e3 3, e4 1, e5/e6/e7 0
        # ---------- Position der erlassenen Wiederholungen (R1-Rückwirkung, Teil B, Sicherung fehlt/zurück/veraltet, R3, Neu-Landung) ----------
        k5 = {e['lernziel']: e for e in [f for k in lt5['kontinente'] for f in k['fluege']][0]['wdh_matrix']['etappen']}
        s5 = lambda z: ''.join(x['status'][0] for x in k5[z]['wdh'])  # noqa: E731
        check(s5('r1') == 'beeds' and k5['r1']['erlass_genau'] is True, k5['r1'])                   # alt 1, 2 erlassen: B und C erlassen, D dran
        check(s5('r2') == 'bbeed' and k5['r2']['erlass_genau'] is True, k5['r2'])                   # alt 2, 2 erlassen: C und D
        check(s5('r3') == 'bbbed' and k5['r3']['erlass_genau'] is True, k5['r3'])                   # alt 3, 1 erlassen: D
        check(s5('r4') == 'eedss' and k5['r4']['landung_art'] == 'gesetzt' and k5['r4']['erlass_genau'] is True, k5['r4'])   # Teil B: A und B erlassen
        check(s5('r5') == 'beeds' and k5['r5']['erlass_genau'] is False, k5['r5'])                  # Sicherung fehlt: letzte erreichte, nicht genau
        check(s5('r6') == 'beeds' and k5['r6']['erlass_genau'] is False, k5['r6'])                  # Sicherung zurückgenommen: wie fehlend
        check(s5('r7') == 'beeds' and k5['r7']['erlass_genau'] is False, k5['r7'])                  # Sicherung gehört zu einem anderen Vermerk: wie fehlend
        # R3 hat Vorrang „bestanden“: Positionen A.. bis zur zurückgegebenen Zahl sind bestanden, Erlass nur dort, wo nie bestanden wurde
        check(s5('r8') == 'bbbds' and k5['r8']['erlass_genau'] is True, k5['r8'])   # alt 2, Erlass an C und D; R3 gab 3 zurück (A-C): C bestanden, D noch nicht erreicht
        check(s5('r12') == 'bbbds', k5['r12'])                                      # R3 ohne R1-Vermerk: nur bestanden
        check(s5('r13') == 'bbeds', k5['r13'])                                      # alt 1: Erlass B,C; R3 gab 2 zurück (A,B): B bestanden, C bleibt erlassen
        check(s5('r14') == 'bbeed', k5['r14'])                                      # alt 2: Erlass C,D; R3 gab 1 zurück (A): beide bleiben erlassen
        check(s5('r15') == 'bbbbd', k5['r15'])                                      # alt 3: Erlass D; R3 gab 4 zurück (A-D): D bestanden
        check(s5('r16') == 'bebds' and k5['r16']['landung_art'] == 'gesetzt', k5['r16'])   # Teil B: Erlass A,B; R3 gab 1 zurück (A): A bestanden, B erlassen
        check(s5('r17') == 'beeds', k5['r17'])
        check(s5('r18') == 'beeds' and k5['r18']['erlass_genau'] is True, k5['r18'])                                # neue Landung nach R3: R3 wirkt nicht mehr                                      # R3-Zeile zurückgenommen: ignoriert, Erlass wie R1
        check(s5('r9') == 'bbdss' and k5['r9']['erlass_genau'] is True, k5['r9'])                   # Neu-Landung: Vermerk weg, alte Sicherungszeile ohne Wirkung
        check(s5('r11') == 'beeds' and k5['r11']['erlass_genau'] is True, k5['r11'])                # normaler Erlass: direkt nach der ersten
        e = k5['r10']        # direkt gelandet, danach gesetzter Wiederholungsstart: gesetzt, Datum des Setzens, keine Zahlen bis zur Landung
        check(e['landung_art'] == 'gesetzt' and e['landung_am'] == d(3) and e['aufgaben_bis'] is None and e['fehler_bis'] is None and e['landung_genau'] is True, e)
        # Rücknahme im Stand R1+R2+R3 (Tabelle noch da), danach wieder einspielen
        pg.sql(E.ruecknahme())
        check(text(pg, "select md5(prosrc) from pg_proc where oid = 'api.schule_reise_karte(text, jsonb)'::regprocedure;") == api_alt, 'Rücknahme im Stand R1+R2+R3')
        pg.sql(E.paket(False))
        # R3-Tabelle fehlt (Stand R1+R2): Verhalten wie bisher; Probe läuft auch in diesem Stand
        pg.sql('drop table schule.wdh_zurueckgabe_sicherung;')   # nur im Nachbau
        k5b = {e['lernziel']: e for e in [f for k in j(pg, "select api.schule_reise_karte('leiter', '{\"lernender_id\": 5}');")['kontinente'] for f in k['fluege']][0]['wdh_matrix']['etappen']}
        s5b = lambda z: ''.join(x['status'][0] for x in k5b[z]['wdh'])  # noqa: E731
        check(s5b('r8') == 'bbeds' and s5b('r14') == 'bbeed' and s5b('r12') == 'bbbds' and s5b('r15') == 'bbbed', {z: s5b(z) for z in ('r8', 'r12', 'r14', 'r15')})
        out = pg.sql((AUS / 'ueb_s1_probe.sql').read_text(encoding='utf-8'), 'UEB-S1 PROBELAUF')
        check('PROBELAUF bestanden' in out and 'schon eingespielt' in out, 'Probe im Stand R1+R2')
        # ---------- Kind ohne Runden und ohne Etappen (Kind 2) ----------
        k2 = j(pg, "select schule.ueb_s1_wdh_tage(2);")
        check(len(k2['tage']) == 15 and k2['rueckstand_heute'] == 0 and k2['abbau_lerntage'] == 0 and k2['faellig_7'] == 0 and sum(k2['verteilung'].values()) == 0, k2)
        check(all(t['neu_faellig'] == 0 and t['runde'] is False for t in k2['tage']) and k2['tage'][7]['runde_max'] == 12, 'Klasse 8: Runde 12')
        k2k = j(pg, "select schule.ueb_s1_karte(true, 2);")
        check('wdh_matrix' not in k2k['kontinente'][0]['fluege'][0] and 'wdh_tage' in k2k, 'Flug dran: keine Matrix')   # Kind 2, thema 1 'dran'
        # ---------- Kind 3: 60 fällige Etappen, keine Runden: Stau, Vorschau ----------
        k3 = j(pg, "select schule.ueb_s1_wdh_tage(3);")
        t3 = k3['tage']
        check((t3[7]['neu_faellig'], t3[7]['in_runde'], t3[7]['gemacht'], t3[7]['liegen_geblieben'], t3[7]['runde']) == (60, 10, 0, 60, False), t3[7])
        check((t3[8]['neu_faellig'], t3[8]['uebertrag'], t3[8]['in_runde'], t3[8]['liegen_geblieben']) == (0, 50, 10, 40), t3[8])   # 10 gelten heute als gemacht
        check(t3[10]['neu_faellig'] == 10, t3[10])      # die 10 von heute: nächste Wiederholung 3 Lerntage später
        check(k3['rueckstand_heute'] == 60 and k3['rueckstand_vor_7'] == 0 and k3['abbau_lerntage'] is not None and k3['abbau_lerntage'] > 7, k3['abbau_lerntage'])
        check(k3['verteilung']['A'] == 60, k3['verteilung'])
        # ---------- Rücknahme ----------
        out = pg.sql((AUS / 'ueb_s1_ruecknahme.sql').read_text(encoding='utf-8'))
        check('zurückgenommen' in out, out[-400:])
        check(text(pg, "select md5(prosrc) from pg_proc where oid = 'api.schule_reise_karte(text, jsonb)'::regprocedure;") == api_alt, 'prosrc nach Rücknahme wie vorher')
        check('war schon zurückgenommen' in pg.sql((AUS / 'ueb_s1_ruecknahme.sql').read_text(encoding='utf-8')), 'zweite Rücknahme')
        check(j(pg, "select api.schule_reise_karte('leiter', '{\"lernender_id\": 1}');") == bisher, 'nach Rücknahme alles wie bisher')
        # erneut einspielen mit gebundenem Ausgangs-md5 (--live-md5)
        gebunden = E.paket(False, api_alt)
        check('UEB-S1 eingespielt' in pg.sql(gebunden), 'gebunden einspielen')
        check(text(pg, "select md5(prosrc) from pg_proc where oid = 'api.schule_reise_karte(text, jsonb)'::regprocedure;") == api_neu, 'dieselbe Fassung wie zuvor')
        pg.sql(E.ruecknahme())
        # Anker fehlt -> Abbruch ohne Änderung
        pg.sql("do $x$ begin execute replace(pg_get_functiondef('api.schule_reise_karte(text, jsonb)'::regprocedure), 'schule.reise_karte(v_l);', 'schule.reise_karte(v_l) /*x*/;'); end $x$;")
        pg.sql((AUS / 'ueb_s1_einspielen.sql').read_text(encoding='utf-8'), 'Stelle nicht genau einmal')
        pg.sql("do $x$ begin execute replace(pg_get_functiondef('api.schule_reise_karte(text, jsonb)'::regprocedure), 'schule.reise_karte(v_l) /*x*/;', 'schule.reise_karte(v_l);'); end $x$;")
        check(text(pg, "select md5(prosrc) from pg_proc where oid = 'api.schule_reise_karte(text, jsonb)'::regprocedure;") == api_alt, 'Ausgangsfassung wiederhergestellt')
        # Zwischenzustand: eine Funktion fehlt, andere da -> Abbruch
        pg.sql(E.paket(False)); pg.sql(E.ruecknahme())
        pg.sql("drop function schule.ueb_s1_karte(boolean, bigint);")
        pg.sql(E.paket(False), 'Zwischenzustand')
        pg.sql('drop function schule.ueb_s1_etappen(bigint); drop function schule.ueb_s1_wdh_tage(bigint); drop function schule.ueb_s1_r3(bigint);')   # nur im Nachbau: alles wieder alt
        print(f'Teil 2 bestanden: {ZAHLEN["faelle"]} Prüfungen (Fälle, Rechte, Probe, Einspielen, Zweitlauf, Rücknahme, gebundener Ausgangs-md5)')
        print('prosrc-md5 api.schule_reise_karte im Nachbau (RD-S-Fassung):', api_alt, '->', api_neu)
        teil3(pg)
    finally:
        pass


def teil3(pg):
    # Laufzeit im Nachbau: 400 Etappen, 30 000 Versuche (ohne Index), 20 Tage Runden; alles eingespielt
    pg.sql(E.paket(False))
    pg.sql(r"""
      insert into schule.aufgabe select 1000 + i, 20, 'p' || ((i - 1) / 2 + 1), 'uebung' from generate_series(1, 800) i;
      insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, wdh_erlass, geoeffnet_am)
        select 4, 20, 'p' || n, true, now() - (n % 50 || ' days')::interval, n % 5, now() + ((n % 9) || ' days')::interval, now() - ((n % 6) || ' days')::interval, (array[1,3,7,14,30])[n % 5 + 1],
               case n % 3 when 0 then 'direkt' when 1 then 'sauber' else 'sturm' end, jsonb_build_object('am', now() - (n % 50 || ' days')::interval),
               case when n % 5 > 0 then jsonb_build_object('erlassen', n % 3, 'bestanden', true) end, case when n % 11 = 0 then now() - interval '70 days' end
          from generate_series(1, 400) n;
      insert into schule.versuch (lernender_id, aufgabe_id, richtig, am, anlauf, misch)
        select 4, 1000 + 1 + (i * 7) % 800, i % 4 <> 0, now() - ((i % 60) || ' days')::interval - (i || ' seconds')::interval, 1, i % 10 = 0 from generate_series(1, 30000) i;
      insert into schule.sterne select 4, 10, 'wdh', 'wdh:20:p' || n || ':' || extract(epoch from now() - interval '40 days')::bigint from generate_series(1, 400, 3) n;
      insert into schule.lerntag select 4, 'Mathematik', (now() at time zone 'UTC')::date - n, 'UTC' from generate_series(0, 40) n;
      insert into schule.wdh_runde select 4, (now() at time zone 'UTC')::date - n, 10, 30 + n from generate_series(1, 20) n;
      insert into schule.flug_stufe values (4, 2, 'wiederholung');
      analyze;
    """)
    def messen():
        zeiten = {}
        for name, ausdruck in (('etappen', 'schule.ueb_s1_etappen(4)'), ('wdh_tage', 'schule.ueb_s1_wdh_tage(4)'), ('karte_leiter', 'schule.ueb_s1_karte(true, 4)'),
                               ('karte_kind', 'schule.ueb_s1_karte(false, 4)')):
            o = pg.sql(f"""do $x$ declare t0 timestamptz; v jsonb; begin t0 := clock_timestamp(); v := {ausdruck}; raise notice 'ZEIT % ms', round(extract(epoch from clock_timestamp() - t0) * 1000);
                           end $x$;""")
            zeiten[name] = int(re.search(r'ZEIT (\d+) ms', o).group(1))
        return zeiten
    # live gibt es den Index versuch_kind_aufgabe_idx (TEMPO-S1, 20261207_tempo_s1.sql) – ohne ihn ist versuch_wertung je Fehlerzeile ein Scan
    pg.sql('create index versuch_kind_aufgabe_idx on schule.versuch (lernender_id, aufgabe_id); analyze schule.versuch;')
    zeiten = messen()
    out = j(pg, "select schule.ueb_s1_wdh_tage(4);")
    check(len(out['tage']) == 15, 'Kind 4 tage')
    karte = j(pg, "select schule.ueb_s1_karte(true, 4);")
    e4 = karte['kontinente'][0]['fluege'][0]['wdh_matrix']['etappen']
    check(len(e4) == 400 and all(len(x['wdh']) == 5 and sum(1 for w in x['wdh'] if w['status'] == 'dran') <= 1 for x in e4), 'Kind 4: 400 Etappen, Form')
    print('Laufzeit ms im Nachbau (400 Etappen, 30 000 Versuche, 20 Runden, MIT Index versuch_kind_aufgabe_idx; ohne den Index ca. 36 s fuer etappen):', zeiten)
    print('Kind 4: ungenau (erste Landung geschätzt):', sum(1 for x in e4 if not x['landung_genau']), 'von', len(e4), '; Abbau', out['abbau_lerntage'], '; faellig_7', out['faellig_7'])
    check(zeiten['wdh_tage'] < 3000 and zeiten['etappen'] < 5000, zeiten)


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
