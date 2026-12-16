"""Test fuer tools/luecke_wertung.py (Paket: Wertung nur noch fuer regulaer erreichbare Aufgaben). Aufruf: python3 -I tools/tests/luecke_wertung_test.py (endet mit OK)

Teil 1 (ohne Datenbank): Pakete aktuell, < 19000 Bytes, Probe/Einspielen und Ruecknahme-Probe/Ruecknahme nur in der Zeile v_probe verschieden, kein begin/commit/exception im Paket,
  Ersatzstelle genau einmal, md5 des heutigen Funktionstexts, Fixture-Texte gegen ihre md5 aus der Datenbank, Abfragedatei nur lesend.
Teil 2 (lokaler Postgres; Tabellen und Bewertungs-/Karten-Hilfsfunktionen sind NACHBAU, alle in der Fixture genannten Funktionen sind die ECHTEN Texte aus der Datenbank,
  tools/tests/luecke_wertung_echt.sql): gleiche Faelle vorher / nachher (a bis g), jede Ablehnung ohne eine geschriebene Zeile, Probe, Einspielen, zweiter Lauf, Ruecknahme (md5-gleich),
  Abbrueche (abweichender Funktionstext, schon vergebene Transaktions-ID).
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import luecke_wertung as L  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

MD5 = {'schule.uebung_pruefen_intern(bigint,jsonb)': '50cd286313bee9902a2a8437bee97dce', 'schule.uebung_pruefen_wd(bigint,jsonb)': '33a4d4c59a3ba72ab77c3df4d18f67f5',
       'schule.expedition_sichtbar(bigint,schule.expedition)': '0b18870ac9f50d3fe2e512c5c2ed02db', 'schule.expedition_voraussetzungen_ok(bigint,schule.expedition)': 'fa925b82cd798e1121d98bde982a39a4',
       'schule.expedition_zustand(bigint,schule.expedition)': '896b52f1480397fb59a60eded66f6b43', 'schule.expedition_teil_erledigt(bigint,bigint)': '9d57f698a749c3e0a76ee83ffd408cdb',
       'schule.thema_familie(bigint)': '36c9b01d8df72761a8b5f422ed11b409', 'schule.einheit_von_aufgabe(bigint)': '04144ee8e07e58dd63d1b1f58846e440',
       'schule.einheit_pruefen_sichtbar(text,bigint,bigint)': '9a2ebd61a2be300630eb785fa51ea0e4', 'api.schule_uebung_pruefen(text,jsonb)': '02677f1b655182069a03821282024017',
       'schule.lerntag_aus_versuch()': 'cb9c23ae8732caa8d5ec943c25e425be', 'schule.sterne_aus_versuch()': 'd27cff0a448bbb37acfcc204e84b06dc',
       'schule.misch_gueltig(bigint,schule.aufgabe,jsonb)': 'fafe601dbd5308b447dd740aaa5fab1e'}
ALT_MD5, NEU_MD5 = '50cd286313bee9902a2a8437bee97dce', '53ac4b6257c3b8181b5fb0f3425c08bc'
AUS = WURZEL / 'tools/tests/aus'
ABFRAGEN = AUS / 'luecke_wertung_abfragen.sql'


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def teil1():
    teile = re.split(r'^-- @@ (.*)$\n', L.ECHT.read_text(encoding='utf-8'), flags=re.M)
    sig = {}
    for i in range(1, len(teile), 2):
        t = teile[i + 1]
        sig[teile[i]] = t[:t.rindex('$function$') + len('$function$')] + '\n'
    assert set(sig) == set(MD5), set(sig) ^ set(MD5)
    for k, v in sig.items(): assert md5(v) == MD5[k], k
    alt, neu, m_alt, m_neu = L.texte()
    assert (m_alt, m_neu) == (ALT_MD5, NEU_MD5), (m_alt, m_neu)
    assert alt.count(L.ALT) == 1 and neu.count(L.NEU) == 1 and neu.replace(L.NEU, L.ALT) == alt
    ps = dict(L.pakete())
    for n, t in ps.items():
        assert len(t.encode('utf-8')) < 19000, n
        assert (AUS / n).read_text(encoding='utf-8') == t, f'{n} veraltet (python3 -I tools/luecke_wertung.py)'
        code = re.sub(r'--[^\n]*', '', t)
        assert not re.search(r'\b(begin\s*;|commit|rollback)\b', code, re.I) and not re.search(r'exception\s+when|\bwhen\s+others', code, re.I), n
        assert code.count('do $lw$') == 1 and code.count('begin') == 1, n
        assert 'pg_current_xact_id_if_assigned' in t
    a, b = ps['luecke_wertung_probe.sql'], ps['luecke_wertung_einspielen.sql']
    assert a.replace('v_probe boolean := true;', 'v_probe boolean := false;') == b
    a, b = ps['luecke_wertung_ruecknahme_probe.sql'], ps['luecke_wertung_ruecknahme.sql']
    assert a.replace('v_probe boolean := true;', 'v_probe boolean := false;') == b
    sql = re.sub(r"'[^']*'", "''", re.sub(r'--[^\n]*', '', ABFRAGEN.read_text(encoding='utf-8')))
    assert not re.search(r'\b(insert|update|delete|drop|alter|create|truncate|grant|do|call|perform)\b', sql, re.I), 'Abfragedatei nicht rein lesend'
    print('Teil 1: 13 Fixture-Texte md5-gleich zur Datenbank, Ersatzstelle genau 1x, Pakete aktuell/<19000 Bytes/ein do-Block/ohne begin-commit-exception, Probe=Einspielen bis auf v_probe, Abfragen nur lesend')


DDL = r"""
create schema if not exists schule; create schema if not exists api; create schema if not exists t;
create table schule.lernender (id bigint primary key, anzeigename text, ist_test boolean not null default false, zeitzone text, klasse smallint);
create table schule.thema (id bigint primary key, schluessel text, teil_stamm bigint, fach text default 'Mathematik');
create table schule.block (id bigint primary key, stadt text);
create table schule.einheit (id bigint primary key, thema_id bigint, block_id bigint, version int default 1, status text, inhalt jsonb);
create table schule.expedition (id bigint primary key, schluessel text, titel text, status text, voraussetzungen jsonb not null default '[]');
create table schule.aufgabe (id bigint primary key, einheit_id bigint, thema_id bigint, variante_gruppe text, antworttyp text default 'zahl', frage jsonb, antworten jsonb, loesung jsonb, tipp text,
  loesungsweg text, pool text, freigegeben boolean not null default true, stufe smallint, expedition_id bigint, teil text, reihenfolge int, zaehlt text, typ text);
create table schule.expedition_angebot (lernender_id bigint, expedition_id bigint, angeboten_am timestamptz default now(), spaeter_am timestamptz, spaeter_bis date, primary key (lernender_id, expedition_id));
create table schule.testsitzung (id bigint primary key, lernender_id bigint, einheit_id bigint, aufgaben bigint[], status text);
create table schule.versuch (id bigint generated by default as identity primary key, lernender_id bigint, aufgabe_id bigint, testsitzung_id bigint, client_id text, antwort jsonb, richtig boolean,
  punkte numeric, punkte_max numeric, hilfe smallint, versuch_nr smallint, am timestamptz not null default now(), anlauf smallint, misch boolean);
create unique index on schule.versuch (lernender_id, client_id);
create table schule.sterne (id bigint generated by default as identity primary key, lernender_id bigint, menge int, grund text, bezug text, unique (lernender_id, grund, bezug));
create table schule.lerntag (lernender_id bigint, fach text, datum date, zeitzone text, unique (lernender_id, fach, datum));
create table schule.karte_stand (lernender_id bigint, einheit_id bigint, lernziel text, serie smallint default 0, richtig int default 0, sitzt boolean default false, sitzt_am timestamptz, wdh_stufe smallint default 0,
  schwer_ok boolean default false, eigene_loesungen int default 0, folge int default 0, typen text[], fehler_folge int default 0, stufe_senkung smallint default 0, gezaehlt jsonb not null default '{}', landung jsonb,
  primary key (lernender_id, einheit_id, lernziel));
create table schule.lernziel_stand (lernender_id bigint, einheit_id bigint, lernziel text, status text);
create table schule.etappe_text (thema_id bigint, lernziel text, kann text);
create table schule.misch_ausgabe (id bigint generated by default as identity primary key, lernender_id bigint, aufgabe_id bigint, ausgegeben_am timestamptz default now(), eingeloest_am timestamptz,
  einheit_id bigint, lernziel text, verfallen_am timestamptz);
create table schule.wdh_runde_etappe (lernender_id bigint, tag date, nr int, einheit_id bigint, lernziel text, bearbeitet_am timestamptz, np_aufgabe_id bigint);
create table schule.erstwert (versuch_id bigint, lernender_id bigint);   -- Nachbau von cockpit_np_erstwert
-- Hilfsfunktionen (NACHBAU, vereinfacht): Bewertung, Karte, Zugriff
create function schule.antwort_bewerten(a schule.aufgabe, p_antwort jsonb) returns jsonb language sql as $$ select jsonb_build_object('format_ok', p_antwort is not null, 'richtig', p_antwort->>'wert' = a.loesung->>'wert') $$;
create function schule.regelbezug_antwort(a schule.aufgabe, p_antwort jsonb, p_richtig boolean, p_endg boolean) returns jsonb language sql as $$ select null::jsonb $$;
create function schule.loesung_sicht(a schule.aufgabe) returns jsonb language sql as $$ select a.loesung $$;
create function schule.karte_ziel(p_e bigint, p_lz text) returns int language sql as $$ select 3 $$;
create function schule.karte_anwenden_pflicht(k schule.karte_stand, p_e bigint, p_lz text) returns boolean language sql as $$ select false $$;
create function schule.karte_anwenden_ok(k schule.karte_stand) returns boolean language sql as $$ select true $$;
create function schule.karte_bearbeitungen(p_l bigint, p_e bigint, p_lz text) returns int language sql as $$ select count(*)::int from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.lernender_id = p_l and a.einheit_id = p_e and a.variante_gruppe = p_lz $$;
create function schule.karte_schwer_noetig(p_e bigint, p_lz text) returns boolean language sql as $$ select false $$;
create function schule.karte_typen_noetig(p_e bigint, p_lz text) returns int language sql as $$ select 0 $$;
create function schule.karte_sicher(k schule.karte_stand) returns boolean language sql as $$ select false $$;
create function schule.etappe_fertig(k schule.karte_stand, p_status text) returns boolean language sql as $$ select false $$;
create function schule.flug_nachtest(p_l bigint, p_e bigint) returns jsonb language sql as $$ select null::jsonb $$;
create function schule.heute_selbst(p_l bigint) returns int language sql as $$ select 0 $$;
create function schule.heute_tag(p_l bigint) returns date language sql as $$ select current_date $$;
create function schule.heute_bis(p_l bigint) returns date language sql as $$ select current_date $$;
create function schule.sterne_regel(p text) returns int language sql as $$ select 10 $$;
create function schule.wd_regel(p text, p_def int) returns int language sql as $$ select p_def $$;
create function schule.zugriff(p_schluessel text, p_l bigint) returns void language sql as $$ select 1 $$;
create function schule.ist_leiter(p_schluessel text) returns boolean language sql as $$ select true $$;
-- Nachbau der Wirkung eines Versuchs auf Kartenstand und Erstwert (echt: versuch_karte -> versuch_buchen -> karte_buchen/expedition_buchen/misch_buchen, cockpit_versuch_erstwert)
create function schule.versuch_karte_nb() returns trigger language plpgsql as $$ begin
  if new.testsitzung_id is null then
    insert into schule.karte_stand(lernender_id, einheit_id, lernziel, richtig) select new.lernender_id, a.einheit_id, a.variante_gruppe, case when new.richtig then 1 else 0 end from schule.aufgabe a where a.id = new.aufgabe_id
    on conflict (lernender_id, einheit_id, lernziel) do update set richtig = schule.karte_stand.richtig + excluded.richtig;
    insert into schule.erstwert values (new.id, new.lernender_id);
  end if; return new; end $$;
"""

TRIGGER = """
create trigger versuch_lerntag after insert on schule.versuch for each row execute function schule.lerntag_aus_versuch();
create trigger versuch_sterne after insert on schule.versuch for each row execute function schule.sterne_aus_versuch();
create trigger versuch_karte after insert on schule.versuch for each row execute function schule.versuch_karte_nb();
"""

DATEN = """
insert into schule.lernender values (1, 'K1', false, 'Europe/Berlin', 5), (2, 'K2', false, 'Europe/Berlin', 8), (3, 'Test', true, 'Europe/Berlin', 7);
insert into schule.thema values (1, 'zahlen', null, 'Mathematik');
insert into schule.block values (1, 'Stadt');
insert into schule.einheit values (10, 1, 1, 1, 'freigegeben', '{"etappen": [{"lernziel": "lz1", "titel": "E1"}]}'), (11, 1, 1, 1, 'entwurf', '{"etappen": [{"lernziel": "lz1", "titel": "E1"}]}');
insert into schule.expedition values
  (1, 'x1', 'angeboten', 'freigegeben', '[{"lernziel": "lz1", "thema_id": 1}]'), (2, 'x2', 'frei, nicht angeboten', 'freigegeben', '[{"lernziel": "lz1", "thema_id": 1}]'),
  (3, 'x3', 'Entwurf', 'entwurf', '[{"lernziel": "lz1", "thema_id": 1}]'), (4, 'x4', 'Voraussetzung fehlt', 'freigegeben', '[{"lernziel": "zzz", "thema_id": 1}]'),
  (5, 'x5', 'begonnen (K2)', 'freigegeben', '[{"lernziel": "lz1", "thema_id": 1}]');
-- Aufgaben: id, einheit, lz, pool, freigegeben, expedition
insert into schule.aufgabe (id, einheit_id, thema_id, variante_gruppe, loesung, pool, freigegeben, stufe, expedition_id, teil, reihenfolge, zaehlt)
select id, e, 1, lz, '{"wert": 5}', pool, fr, 2, x, 'a', id, null from (values
  (101, 10, 'lz1', 'uebung', true, null::bigint), (102, 10, 'lz1', 'uebung', false, null), (103, 10, 'lz_neu', 'uebung', false, null), (104, 10, 'lz1', 'bonus', true, null), (105, 10, 'lz1', 'bonus', false, null),
  (106, 11, 'lz1', 'uebung', false, null), (107, 10, 'lz1', 'uebung', false, null), (108, 10, 'lz1', 'uebung', false, null), (109, 10, 'lz1', 'uebung', false, null), (110, 10, 'lz1', 'uebung', false, null),
  (111, 10, 'lz1', 'uebung', false, null), (112, 10, 'lz1', 'uebung', false, null), (113, 10, 'lz1', 'uebung', false, null), (114, 11, 'lz1', 'uebung', true, null),
  (201, 10, 'lz1', 'expedition', true, 1), (202, 10, 'lz1', 'expedition', false, 1), (203, 10, 'lz1', 'expedition', true, 2), (204, 10, 'lz1', 'expedition', true, 3),
  (205, 10, 'lz1', 'expedition', true, 5), (206, 10, 'lz1', 'expedition', true, 5), (207, 10, 'lz1', 'expedition', true, 4)) v(id, e, lz, pool, fr, x);
insert into schule.karte_stand(lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values (1, 10, 'lz1', true, now() - interval '3 days'), (3, 10, 'lz1', true, now() - interval '3 days');
insert into schule.expedition_angebot(lernender_id, expedition_id) values (1, 1);
insert into schule.testsitzung values (1, 1, 10, array[110]::bigint[], 'abgeschlossen');
-- frueher beantwortet (ohne Ausloeser, damit die Zeilen der Ausgangslage nicht zaehlen): 107 (1. Anlauf falsch), 112 (richtig, client_id c112), 110 nur in einer Testsitzung, K2 auf Expedition 5
insert into schule.versuch (lernender_id, aufgabe_id, testsitzung_id, client_id, antwort, richtig, hilfe, versuch_nr, anlauf, am) values
  (1, 107, null, 'c107', '{"wert": 1}', false, 0, 1, 1, now() - interval '1 day'), (1, 112, null, 'c112', '{"wert": 5}', true, 0, 1, 1, now() - interval '1 day'),
  (1, 110, 1, 'c110', '{"wert": 5}', true, 0, 1, null, now() - interval '1 day'), (2, 205, null, 'c205', '{"wert": 5}', true, 0, 1, 1, now() - interval '1 day');
insert into schule.misch_ausgabe(lernender_id, aufgabe_id) values (1, 108);
insert into schule.misch_ausgabe(lernender_id, aufgabe_id, verfallen_am) values (1, 111, now());
insert into schule.wdh_runde_etappe values (1, current_date, 1, 10, 'lz1', null, 109);
"""

HILFE = r"""
create function t.zaehl() returns jsonb language plpgsql as $$ declare r record; j jsonb := '{}'; x text; begin
  for r in select relname from pg_class where relnamespace = 'schule'::regnamespace and relkind = 'r' order by 1 loop
    execute format('select count(*) || ''/'' || coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) from schule.%I x', r.relname) into x; j := j || jsonb_build_object(r.relname, x); end loop; return j; end $$;
-- Ein Aufruf ueber den echten Einstieg api.schule_uebung_pruefen; Ergebnis und geaenderte Tabellen; danach alles zurueck (nur Testhilfe, darf Ausnahmen fangen)
create function t.lauf(p_l bigint, p_daten jsonb) returns jsonb language plpgsql as $$
declare v_vor jsonb := t.zaehl(); v_nach jsonb; v_r jsonb; v_err text; begin
  begin
    v_r := api.schule_uebung_pruefen('k', p_daten || jsonb_build_object('lernender_id', p_l));
    v_nach := t.zaehl();
    raise exception 'ZURUECK' using errcode = 'P0099';
  exception when sqlstate 'P0099' then null;
            when others then v_err := sqlerrm; v_nach := t.zaehl(); end;
  return jsonb_build_object('ok', v_err is null, 'fehler', v_err, 'richtig', v_r->'richtig', 'wiederholt', v_r->'wiederholt', 'nochmal', v_r->'nochmal',
    'schreibt', coalesce((select jsonb_agg(k order by k) from jsonb_object_keys(v_vor) k where v_vor->k is distinct from v_nach->k), '[]'::jsonb), 'nach_rollback_gleich', t.zaehl() = v_vor);
end $$;
"""

# Fall: (Bezeichnung, Kind, Daten, erwartet_vorher, erwartet_nachher); Erwartung: 'ok' | 'abgelehnt:<Text>'; ok mit Schreibwirkung wird zusaetzlich geprueft
F = 'noch nicht freigegeben'
FAELLE = [
    ('a  normale freigegebene Uebung', 1, {'aufgabe_id': 101, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'ok'),
    ('b1 versteckte Uebung, Reserve in sichtbarer Etappe', 1, {'aufgabe_id': 102, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'abgelehnt:Diese Aufgabe ist ' + F),
    ('b2 versteckte Uebung, ganze Etappe unsichtbar (lz_neu)', 1, {'aufgabe_id': 103, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'abgelehnt:Diese Aufgabe ist ' + F),
    ('b3 versteckt, Einheit ist Entwurf (Kind)', 1, {'aufgabe_id': 106, 'antwort': {'wert': 5}, 'anlauf': 1}, 'abgelehnt:Diese Einheit ist ' + F, 'abgelehnt:Diese Einheit ist ' + F),
    ('c1 Bonus freigegeben', 1, {'aufgabe_id': 104, 'antwort': {'wert': 5}}, 'ok', 'ok'),
    ('c2 Bonus versteckt', 1, {'aufgabe_id': 105, 'antwort': {'wert': 5}}, 'ok', 'abgelehnt:Diese Aufgabe ist ' + F),
    ('d1 Expedition angeboten', 1, {'aufgabe_id': 201, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'ok'),
    ('d2 Expedition angeboten, aber Aufgabe versteckt', 1, {'aufgabe_id': 202, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'abgelehnt:Diese Aufgabe ist ' + F),
    ('e1 Expedition freigegeben, Voraussetzung ok, NICHT angeboten', 1, {'aufgabe_id': 203, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'abgelehnt:Diese Expedition ist noch nicht angeboten'),
    ('e2 Expedition Entwurf (Kind)', 1, {'aufgabe_id': 204, 'antwort': {'wert': 5}, 'anlauf': 1}, 'abgelehnt:Diese Expedition ist noch nicht freigegeben', 'abgelehnt:Diese Expedition ist noch nicht freigegeben'),
    ('e3 Expedition freigegeben, Voraussetzung fehlt', 1, {'aufgabe_id': 207, 'antwort': {'wert': 5}, 'anlauf': 1}, 'abgelehnt:Diese Expedition ist noch nicht offen', 'abgelehnt:Diese Expedition ist noch nicht offen'),
    ('f1 Wiederholung/2. Anlauf einer frueher beantworteten, jetzt versteckten Aufgabe', 1, {'aufgabe_id': 107, 'antwort': {'wert': 5}, 'anlauf': 2}, 'ok', 'ok'),
    ('f2 Antwort doppelt gesendet (gleiche client_id), Aufgabe inzwischen versteckt', 1, {'aufgabe_id': 112, 'antwort': {'wert': 5}, 'client_id': 'c112', 'anlauf': 1}, 'ok', 'ok'),
    ('f3 offene Mischkarte, danach gesperrt', 1, {'aufgabe_id': 108, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'ok'),
    ('f4 offene Wiederholungs-Runde-Aufgabe, danach gesperrt', 1, {'aufgabe_id': 109, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'ok'),
    ('f5 versteckt, nur in einer Testsitzung beantwortet', 1, {'aufgabe_id': 110, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'abgelehnt:Diese Aufgabe ist ' + F),
    ('f6 versteckt, Mischkarte verfallen', 1, {'aufgabe_id': 111, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'abgelehnt:Diese Aufgabe ist ' + F),
    ('f7 Expedition begonnen (frueher beantwortet), nicht angeboten', 2, {'aufgabe_id': 206, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'ok'),
    ('f8 versteckt, geladen und danach gesperrt, noch NIE beantwortet (bekanntes Restrisiko)', 1, {'aufgabe_id': 113, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'abgelehnt:Diese Aufgabe ist ' + F),
    ('g1 Testkonto: versteckte Uebung', 3, {'aufgabe_id': 102, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'ok'),
    ('g2 Testkonto: versteckt in Entwurf-Einheit', 3, {'aufgabe_id': 106, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'ok'),
    ('g3 Testkonto: Expedition Entwurf', 3, {'aufgabe_id': 204, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'ok'),
    ('g4 Testkonto: Expedition freigegeben, nicht angeboten', 3, {'aufgabe_id': 203, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'ok'),
    ('g5 Testkonto: Expedition, Voraussetzung fehlt', 3, {'aufgabe_id': 207, 'antwort': {'wert': 5}, 'anlauf': 1}, 'abgelehnt:Diese Expedition ist noch nicht offen', 'abgelehnt:Diese Expedition ist noch nicht offen'),
    ('g6 Testkonto: normale Uebung', 3, {'aufgabe_id': 101, 'antwort': {'wert': 5}, 'anlauf': 1}, 'ok', 'ok'),
]


def q1(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def lit(s):
    return '$l$' + s + '$l$'


def matrix(pg):
    sql = '\n'.join(f"select t.lauf({k}, {lit(json.dumps(d))}::jsonb)::text;" for _, k, d, _, _ in FAELLE)
    zeilen = [json.loads(z) for z in q1(pg, sql).splitlines() if z.strip()]
    assert len(zeilen) == len(FAELLE), zeilen
    return zeilen


def pruefen_matrix(zeilen, nachher, titel):
    n_abg = n_ok = 0
    for (name, k, d, vor, nach), r in zip(FAELLE, zeilen):
        soll = nach if nachher else vor
        assert r['nach_rollback_gleich'], name
        if soll == 'ok':
            assert r['ok'], (titel, name, r)
            if r['wiederholt']: assert r['schreibt'] == [], (titel, name, 'erneut gesendete Antwort schreibt nichts', r)    # gespeicherte Antwort wird nur wiedergegeben
            else: assert 'versuch' in r['schreibt'], (titel, name, 'Annahme muss einen Versuch schreiben', r)
            n_ok += 1
        else:
            assert not r['ok'] and r['fehler'].startswith(soll.split(':', 1)[1]), (titel, name, r)
            assert r['schreibt'] == [], (titel, name, 'Ablehnung darf nichts schreiben', r)    # jede Ablehnung: keine Zeile in irgendeiner Tabelle
            n_abg += 1
    return n_ok, n_abg


def schreibwirkung(zeilen):
    """Was eine angenommene Antwort schreibt (Nachbau + echte Ausloeser): fuer den Bericht."""
    return sorted({tuple(r['schreibt']) for r in zeilen if r['ok']})


def teil2():
    b = T.pg_bin()
    if not b:
        print('Teil 2 uebersprungen: kein lokaler Postgres'); return
    pg = T.PG(b)
    try:
        sig = {}
        teile = re.split(r'^-- @@ (.*)$\n', L.ECHT.read_text(encoding='utf-8'), flags=re.M)
        for i in range(1, len(teile), 2): sig[teile[i]] = teile[i + 1]
        pg.sql(DDL)
        pg.sql('set check_function_bodies = off;\n' + '\n'.join(t[:t.rindex('$function$') + 10] + ';' for t in sig.values()))
        pg.sql(TRIGGER + DATEN + HILFE)
        fun = lambda: q1(pg, "select md5(pg_get_functiondef('schule.uebung_pruefen_intern(bigint,jsonb)'::regprocedure));")
        assert fun() == ALT_MD5, 'Fixture in der lokalen Datenbank nicht md5-gleich zur echten Funktion'
        eig = lambda: q1(pg, "select proowner::regrole::text || proconfig::text || coalesce(proacl::text, '-') || prosecdef from pg_proc where oid = 'schule.uebung_pruefen_intern(bigint,jsonb)'::regprocedure;")
        eig0 = eig()
        ps = dict(L.pakete())
        vor = matrix(pg)
        print('vorher :', pruefen_matrix(vor, False, 'vorher'), '(angenommen, abgelehnt)')
        # Probe: nichts geaendert
        pg.paket(ps['luecke_wertung_probe.sql'], 'PROBELAUF bestanden (LW Einspielen)')
        assert fun() == ALT_MD5
        # Abbrueche
        pg.sql("create or replace function schule.einheit_von_aufgabe(p_aufgabe bigint) returns bigint language sql stable set search_path to '' as $$ select einheit_id from schule.aufgabe where id = p_aufgabe $$;")   # unveraendert: Probe weiter ok
        pg.paket(ps['luecke_wertung_probe.sql'], 'PROBELAUF bestanden')
        pg.sql("select set_config('x.y', '1', false);"
               "insert into schule.lernender values (99, 'x', false, 'UTC', 5);"
               f"do $rbpaket$ begin execute $rbpaketinhalt${ps['luecke_wertung_einspielen.sql']}$rbpaketinhalt$; end $rbpaket$;", 'schon eine Transaktions-ID')
        assert q1(pg, 'select count(*) from schule.lernender where id = 99;') == '0' and fun() == ALT_MD5
        d = q1(pg, "select pg_get_functiondef('schule.uebung_pruefen_intern(bigint,jsonb)'::regprocedure);")
        pg.sql(d.replace("raise exception 'Keine Übungsaufgabe'", "raise exception 'Keine Uebungsaufgabe'"))   # Funktionstext weicht ab
        pg.paket(ps['luecke_wertung_einspielen.sql'], 'Funktionstext weicht ab')
        pg.sql(L.echt() )   # echten Text zurueck
        assert fun() == ALT_MD5
        # Ruecknahme im alten Zustand: nichts zu tun
        pg.paket(ps['luecke_wertung_ruecknahme_probe.sql'], 'PROBELAUF bestanden (LW Ruecknahme)')
        # Einspielen
        pg.paket(ps['luecke_wertung_einspielen.sql'])
        assert fun() == NEU_MD5, fun()
        nach = matrix(pg)
        print('nachher:', pruefen_matrix(nach, True, 'nachher'), '(angenommen, abgelehnt)')
        # zweiter Lauf: schon im Zielzustand; Probe der Ruecknahme aendert nichts
        pg.paket(ps['luecke_wertung_einspielen.sql']); assert fun() == NEU_MD5
        pg.paket(ps['luecke_wertung_ruecknahme_probe.sql'], 'PROBELAUF bestanden (LW Ruecknahme)'); assert fun() == NEU_MD5
        # Rechte/Einstellungen der Funktion unveraendert, Rest unveraendert (das Paket prueft das selbst; hier zusaetzlich die Eigenschaften)
        assert eig() == eig0, 'Eigenschaften der Funktion veraendert'
        # Ruecknahme
        pg.paket(ps['luecke_wertung_ruecknahme.sql'])
        assert fun() == ALT_MD5
        assert q1(pg, "select pg_get_functiondef('schule.uebung_pruefen_intern(bigint,jsonb)'::regprocedure) = $x$" + L.echt() + "$x$;") == 't'
        zur = matrix(pg)
        assert [(r['ok'], r['fehler'], r['schreibt']) for r in zur] == [(r['ok'], r['fehler'], r['schreibt']) for r in vor], 'nach Ruecknahme nicht wie vorher'
        pg.paket(ps['luecke_wertung_ruecknahme.sql']); assert fun() == ALT_MD5     # zweiter Lauf: nichts zu tun
        pg.paket(ps['luecke_wertung_einspielen.sql']); assert fun() == NEU_MD5     # und wieder vor
        print('Angenommene Antwort schreibt (Nachbau+echte Ausloeser):', schreibwirkung(nach))
        for (name, k, d_, v_, n_), rv, rn in zip(FAELLE, vor, nach):
            print(f"  {name:<92} vorher {'angenommen' if rv['ok'] else 'abgelehnt ':<10}  nachher {'angenommen' if rn['ok'] else 'abgelehnt'}")
    finally:
        pg.ende()


def main():
    teil1()
    teil2()
    print('OK')


if __name__ == '__main__':
    main()
