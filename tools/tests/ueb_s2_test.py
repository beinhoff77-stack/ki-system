"""Test für UEB-S2: tools/tests/ueb_s2_einspielen.py, Migration 20270101_ueb_s2.sql, Pakete unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; je eine do-Anweisung ohne DROP/DELETE/Trigger; Lese-Datei nur SELECT; neue Funktionen nur lesend; api.schule_reise_karte bleibt (Anker UEB-S1 wie gehabt); Edge unverändert.
Teil 2 (lokales PostgreSQL, NACHBAU – NICHT die echte Datenbank): Stand „UEB-S1 live“ (Nachbau aus ueb_s1_test.py, UEB-S1-Paket eingespielt), dazu die Spalten/Tabellen von
  WDH-R2, W176 H3 und WD-6. Fälle: Fragen je Wiederholung, Schleifen (3 Fragen, wieder aufgegangen, Grenze 20, abgelegt nicht), „danach“ mit Test-/Korrekturaufgaben (Knobel nicht),
  Weg der Wiederholung (checkin, misch, test, gemischt, Fehlstart), alte Landeregel (alt, heutige Regel, gesetzt, wieder aufgegangen/nachgebessert, ohne Beleg, Ziel 2),
  UEB-S1-Felder unverändert (Kind 1-5), Kind-Antwort Byte für Byte gleich, Probe (rollt zurück), Einspielen, Zweitlauf, Rücknahme (UEB-S1-Wortlaut, Antwort wie vorher),
  Zwischenzustand/fremder Stand, Probe ohne R3-Tabelle und ohne wdh_test_sprung, Laufzeit mit vielen Versuchen.
Aufruf: python3 -I tools/tests/ueb_s2_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import ueb_s1_test as T1  # noqa: E402
import ueb_s1_einspielen as E1  # noqa: E402
import ueb_s2_einspielen as E  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
Z = {'faelle': 0}
text, j = T1.text, T1.j


def check(b, t):
    Z['faelle'] += 1
    assert b, t


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/ueb_s2_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    for name in ('ueb_s2_einspielen.sql', 'ueb_s2_probe.sql', 'ueb_s2_ruecknahme.sql'):
        t = (AUS / name).read_text(encoding='utf-8')
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert code.strip().startswith('do $ub2') and not re.search(r'(?i)\b(drop|delete)\b|create trigger', code), name
        assert len(re.findall(r'(?m)^do \$', t)) == 1, name
    code = '\n'.join(z for z in (AUS / 'ueb_s2_lesen.sql').read_text(encoding='utf-8').split('\n') if not z.lstrip().startswith('--'))
    assert code.strip().startswith('select') and not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|perform)\b', code)
    for f, kopf, t, k in E.NEU + [E.KARTE_NEU]:
        c = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?i)\b(insert|update|delete|drop|truncate|alter)\b', c), f
    # UEB-S1 bleibt unberührt: dieselben Dateien wie im Commit von UEB-S1, die api wird nicht angefasst
    assert E.KARTE_ALT_MD5 == E1.md5(E1.KARTE[2]) and E.S1_STAND == E1.stand()
    paket = (AUS / 'ueb_s2_einspielen.sql').read_text(encoding='utf-8')
    assert 'create or replace function api.' not in paket and E1.API_NEU not in paket.replace('-- ', '')
    edge = (WURZEL / 'supabase/functions/lernen-api/index.ts').read_text(encoding='utf-8')
    assert "schule_reise_karte: ['lernender_id']" in edge and 'UEB-S2' not in edge
    print('Teil 1 bestanden: Dateien auf dem Stand, je eine do-Anweisung ohne DROP/DELETE/Trigger, neue Funktionen nur lesend, api und Edge unberührt')


S2_NACHBAU = r"""
alter table schule.karte_stand add column gezaehlt jsonb not null default '{}'::jsonb;
alter table schule.karte_stand add column eigene_loesungen int not null default 0;
alter table schule.aufgabe add column freigegeben boolean not null default true;
create function schule.karte_ziel(p_einheit bigint, p_lz text)
 returns integer language sql stable set search_path to ''
as $function$
  select least(6, greatest(2, count(*)))::int from schule.aufgabe a
   where a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben;
$function$;
create table schule.testsitzung (id bigserial primary key, lernender_id bigint, einheit_id bigint, art text);
create table schule.wdh_test_sprung (testsitzung_id bigint not null references schule.testsitzung(id), einheit_id bigint not null, lernziel text not null, versuch_id bigint,
  am timestamptz not null default now(), primary key (testsitzung_id, einheit_id, lernziel));
insert into schule.lernender (id, anzeigename, klasse, zeitzone) values (6, 'Kind 6', 5, 'UTC'), (7, 'Kind 7', 5, 'UTC');
insert into schule.thema values (5, 'Flug fuenf');
"""

S2_SZENARIO = r"""
create temp table h2 on commit drop as select 1;
insert into schule.einheit (id, thema_id, inhalt) values (50, 5, '{"etappen": [{"lernziel": "d1"}, {"lernziel": "a1"}, {"lernziel": "a2"}, {"lernziel": "a3"}, {"lernziel": "a4"}, {"lernziel": "a5"}, {"lernziel": "a6"}, {"lernziel": "a7"},
  {"lernziel": "a8"}, {"lernziel": "w1"}, {"lernziel": "w2"}, {"lernziel": "w3"}, {"lernziel": "w4"}, {"lernziel": "w5"}, {"lernziel": "f1"}, {"lernziel": "f2"}, {"lernziel": "f3"}]}'),
  (60, 6, '{"etappen": []}');
insert into schule.thema values (6, 'Flug sechs');
-- 6 Übungsaufgaben je Etappe (Ziel 6), a6 nur 2 (Ziel 2); je 2 Test-, 1 Korrektur-, 2 Knobelaufgaben (bonus) für d1
insert into schule.aufgabe select 5000 + i * 10 + n, 50, lz, 'uebung'
  from (values (1, 'd1'), (2, 'a1'), (3, 'a2'), (4, 'a3'), (5, 'a4'), (6, 'a5'), (8, 'a7'), (9, 'a8'), (10, 'w1'), (11, 'w2'), (12, 'w3'), (13, 'w4'), (14, 'w5'), (15, 'f1'), (16, 'f2'), (17, 'f3')) q(i, lz),
       generate_series(1, 6) n;
insert into schule.aufgabe select 5700 + n, 50, 'a6', 'uebung' from generate_series(1, 2) n;
insert into schule.aufgabe select 5800 + n, 50, 'd1', 'test' from generate_series(1, 3) n;
insert into schule.aufgabe values (5810, 50, 'd1', 'korrektur'), (5811, 50, 'd1', 'bonus'), (5812, 50, 'd1', 'bonus');
insert into schule.flug_stufe values (6, 5, 'wiederholung');
-- d1: selbst gelandet vor 20 Tagen; danach 3 Übungen (1 falsch), 2 Testaufgaben (1 falsch, mit Testsitzung), 1 Korrektur, 1 Knobel (zählt nicht); 1 Testaufgabe VOR der Landung (zählt nicht)
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, gezaehlt) values
  (6, 50, 'd1', true, now() - interval '20 days', 0, now() + interval '1 days', now() - interval '1 days', 1, 'direkt', jsonb_build_object('am', now() - interval '20 days'), '{}');
insert into schule.testsitzung (id, lernender_id, einheit_id, art) values (901, 6, 50, 'flug'), (902, 6, 50, 'flug');
insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, am, anlauf, testsitzung_id) values
  (6, 5801, true, 0, now() - interval '25 days', 1, 901);
insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, am, anlauf) values
  (6, 5011, true, 0, now() - interval '19 days', 1), (6, 5012, false, 0, now() - interval '18 days', 1), (6, 5013, true, 0, now() - interval '17 days', 1),
  (6, 5810, true, 0, now() - interval '10 days', 1), (6, 5811, true, 0, now() - interval '9 days', 1);
insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, am, anlauf, testsitzung_id) values
  (6, 5801, true, 0, now() - interval '8 days', 1, 902), (6, 5802, false, 0, now() - interval '8 days', 1, 902);
-- Alte Landeregel (gezaehlt = {aufgabe_id: Zeit}); Zeitpunkte relativ zur Landung
-- a1: selbst gelandet, 2 eigene Lösungen bis zur Landung, 1 danach  -> alte Regel (Ziel 6)
-- a2: selbst gelandet, 6 eigene Lösungen -> heutige Regel
-- a3: gesetzt -> null
-- a4: wieder aufgegangen, Spur (erste Landung geschätzt) vor 30 Tagen, 2 Lösungen bis dahin, 4 weitere beim Nachbessern -> true, ohne Zahl
-- a5: wieder aufgegangen, 6 Lösungen bis zur geschätzten Landung -> null (nicht zu sagen)
-- a6: Ziel 2 (zwei Übungsaufgaben), 2 Lösungen -> heutige Regel
-- a7: selbst gelandet ohne Beleg (gezaehlt leer) -> null
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, gesetzt_am, geoeffnet_am, gezaehlt, wdh_fragen) values
  (6, 50, 'a1', true, now() - interval '20 days', 1, now() + interval '2 days', now() - interval '1 days', 3, 'sauber', jsonb_build_object('am', now() - interval '20 days'), null, null,
   jsonb_build_object('5021', now() - interval '22 days', '5022', now() - interval '21 days', '5023', now() - interval '10 days'), '{"A": {"richtig": 1}}'),
  (6, 50, 'a2', true, now() - interval '20 days', 2, now() + interval '2 days', now() - interval '1 days', 7, 'direkt', jsonb_build_object('am', now() - interval '20 days'), null, null,
   (select jsonb_object_agg((5031 + n)::text, now() - interval '25 days' + n * interval '1 hour') from generate_series(0, 5) n),
   '{"A": {"richtig": 1}, "B": {"falsch": 2, "richtig": 1, "tipp": 1}}'),
  (6, 50, 'a3', true, now() - interval '20 days', 0, now() + interval '2 days', now() - interval '1 days', 1, null, null, now() - interval '20 days', null,
   jsonb_build_object('5041', now() - interval '22 days'), '{}'),
  (6, 50, 'a4', true, now() - interval '4 days', 1, now() + interval '2 days', now() - interval '1 days', 3, 'sauber', jsonb_build_object('am', now() - interval '4 days', 'wieder_gelandet', true), null, now() - interval '6 days',
   (select jsonb_object_agg((5051 + n)::text, case when n < 2 then now() - interval '31 days' else now() - interval '10 days' end) from generate_series(0, 5) n), '{}'),
  (6, 50, 'a5', true, now() - interval '4 days', 0, now() + interval '2 days', now() - interval '1 days', 1, 'sauber', jsonb_build_object('am', now() - interval '4 days', 'wieder_gelandet', true), null, now() - interval '6 days',
   (select jsonb_object_agg((5061 + n)::text, now() - interval '31 days') from generate_series(0, 5) n), '{"A": {"falsch": 3}}'),
  (6, 50, 'a6', true, now() - interval '20 days', 3, now() + interval '2 days', now() - interval '1 days', 14, 'direkt', jsonb_build_object('am', now() - interval '20 days'), null, null,
   jsonb_build_object('5701', now() - interval '22 days', '5702', now() - interval '21 days'), '{}'),
  (6, 50, 'a7', true, now() - interval '20 days', 0, now() + interval '2 days', now() - interval '1 days', 1, 'direkt', jsonb_build_object('am', now() - interval '20 days'), null, null, '{}', '{}'),
  -- a8: abgelegt, viele Fragen (zählt nicht als Schleife)
  (6, 50, 'a8', true, now() - interval '60 days', 4, null, null, null, 'sauber', jsonb_build_object('am', now() - interval '60 days'), null, null, '{}', '{"A": {"falsch": 5}}');
insert into schule.sterne select 6, 10, 'wdh', 'wdh:50:' || lz || ':' || extract(epoch from now() - interval '30 days')::bigint from (values ('a4'), ('a5')) q(lz);   -- Spur der ersten Landung
-- Zwei Etappen ohne gezählte Antworten, aber offen/wieder offen: a8 oben abgelegt; w5 offen (wieder aufgegangen, nicht gelandet)
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, geoeffnet_am) values (6, 50, 'w5', false, now() - interval '30 days', 0, now() - interval '2 days');
-- Weg der Wiederholung: w1 checkin (Stufe 3), w2 misch (Stufe 1), w3 test (Stufe 3, 3 Sprünge), w4 checkin + 1 Sprung bei 3 bestandenen (gemischt), f1 erster Versuch falsch (bestanden false) + 2 Sprünge bei 2 bestandenen
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, wdh_erlass, gezaehlt) values
  (6, 50, 'w1', true, now() - interval '30 days', 3, now() + interval '2 days', now() - interval '1 days', 14, 'sauber', jsonb_build_object('am', now() - interval '30 days'),
   jsonb_build_object('erlassen', 0, 'bestanden', true, 'art', 'sauber', 'weg', 'checkin'), '{}'),
  (6, 50, 'w2', true, now() - interval '30 days', 1, now() + interval '2 days', now() - interval '1 days', 3, 'sauber', jsonb_build_object('am', now() - interval '30 days'),
   jsonb_build_object('erlassen', 0, 'bestanden', true, 'art', 'sauber', 'weg', 'misch'), '{}'),
  (6, 50, 'w3', true, now() - interval '30 days', 3, now() + interval '2 days', now() - interval '1 days', 14, 'sauber', jsonb_build_object('am', now() - interval '30 days'),
   jsonb_build_object('erlassen', 0, 'bestanden', true, 'art', 'sauber', 'weg', 'test'), '{}'),
  (6, 50, 'w4', true, now() - interval '30 days', 3, now() + interval '2 days', now() - interval '1 days', 14, 'sauber', jsonb_build_object('am', now() - interval '30 days'),
   jsonb_build_object('erlassen', 0, 'bestanden', true, 'art', 'sauber', 'weg', 'checkin'), '{}'),
  (6, 50, 'f1', true, now() - interval '30 days', 2, now() + interval '2 days', now() - interval '1 days', 7, 'sauber', jsonb_build_object('am', now() - interval '30 days'),
   jsonb_build_object('erlassen', 0, 'bestanden', false, 'art', 'sauber', 'weg', 'checkin'), '{}'),
  (6, 50, 'f2', true, now() - interval '30 days', 2, now() + interval '2 days', now() - interval '1 days', 7, 'sauber', jsonb_build_object('am', now() - interval '30 days'),
   jsonb_build_object('erlassen', 0, 'bestanden', true, 'art', 'sauber', 'weg', 'checkin'), '{}'),
  (6, 50, 'f3', true, now() - interval '30 days', 2, now() + interval '2 days', now() - interval '1 days', 7, 'sauber', jsonb_build_object('am', now() - interval '30 days'),
   jsonb_build_object('erlassen', 0, 'bestanden', true, 'art', 'sauber', 'weg', 'test'), '{}');
insert into schule.testsitzung (id, lernender_id, einheit_id, art) select 910 + n, 6, 50, 'flug' from generate_series(1, 12) n;
insert into schule.wdh_test_sprung (testsitzung_id, einheit_id, lernziel, am) values
  (911, 50, 'w3', now() - interval '25 days'), (912, 50, 'w3', now() - interval '20 days'), (913, 50, 'w3', now() - interval '15 days'),
  (914, 50, 'w4', now() - interval '20 days'), (915, 50, 'f1', now() - interval '25 days'), (916, 50, 'f1', now() - interval '20 days'),
  (917, 50, 'f3', now() - interval '25 days'),
  (918, 50, 'w2', now() - interval '40 days');     -- VOR der Landung: zählt nicht
-- Kind 7: 25 wieder aufgegangene, nicht abgelegte Etappen (Grenze 20)
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, geoeffnet_am)
  select 7, 60, 's' || n, true, now() - interval '3 days', 0, now() + interval '1 days', now() - interval '1 days', 1, 'sauber', jsonb_build_object('am', now() - interval '3 days', 'wieder_gelandet', true), now() - interval '5 days'
    from generate_series(1, 25) n;
"""

NEU_FELDER_E = ['aufgaben_danach', 'fehler_danach', 'aufgaben_danach_test', 'fehler_danach_test', 'landung_alte_regel', 'loesungen_bei_landung', 'loesungen_ziel_heute', 'wdh_test_spruenge']


def ohne_neu(antwort):
    """UEB-S1-Vergleichsform einer UEB-S2-Antwort: neue/geänderte Felder entfernt."""
    a = json.loads(json.dumps(antwort))
    if 'wdh_tage' in a:
        a['wdh_tage'].pop('schleifen', None); a['wdh_tage'].pop('schleifen_anzahl', None)
    for k in a['kontinente']:
        for f in k['fluege']:
            if 'wdh_matrix' in f:
                f['wdh_matrix'].pop('fragen_ab', None)
                for e in f['wdh_matrix']['etappen']:
                    for x in NEU_FELDER_E:
                        e.pop(x, None)
                    for w in e['wdh']:
                        for x in ('fragen', 'fragen_falsch', 'fragen_tipp', 'weg'):
                            w.pop(x, None)
    return a


def s1_vergleich(antwort_s1):
    a = json.loads(json.dumps(antwort_s1))
    if 'wdh_tage' in a:
        a['wdh_tage'].pop('schleifen_anzahl', None)
    for k in a['kontinente']:
        for f in k['fluege']:
            for e in f.get('wdh_matrix', {}).get('etappen', []):
                for x in ('aufgaben_danach', 'fehler_danach'):
                    e.pop(x, None)
                for w in e['wdh']:
                    w.pop('fragen', None)
    return a


def ohne_neu2(a):
    a = ohne_neu(a)
    for k in a['kontinente']:
        for f in k['fluege']:
            for e in f.get('wdh_matrix', {}).get('etappen', []):
                e.pop('aufgaben_danach', None); e.pop('fehler_danach', None)
    return a


def teil2():
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(T.pg_bin())
    auszug = T1.auszug
    bauen = (T1.NACHBAU + auszug('20261122_wd_s3_frische_aufgaben.sql', 'create or replace function schule.lern_datum', '$function$;') + '\n'
             + auszug('20261120_i2_lernregeln.sql', 'create or replace function schule.heute_tag', '$function$;') + '\n'
             + auszug('20261116_w150_r3_wiederholung_lerntage.sql', 'create or replace function schule.karte_faellig(', '$function$;') + '\n'
             + auszug('20261119_la_4_kann_schon_fluege.sql', 'create or replace function schule.karte_wdh_in(', '$function$;') + '\n'
             + auszug('20261122_wd_s_wiederholungen.sql', 'create or replace function schule.wd_regel(', '$function$;') + '\n'
             + auszug('20261122_wd_s_wiederholungen.sql', 'create or replace function schule.wdh_runde_groesse(', '$function$;') + '\n'
             + auszug('20261120_i3_lernregeln_nachpruefung.sql', 'create or replace function schule.versuch_wertung(', '$function$;') + '\n'
             + auszug('20261120_lb3_kann_wiederholen.sql', 'create or replace function schule.thema_einheit(', '$function$;') + '\n'
             + auszug('20261125_rd_s_reise.sql', 'create or replace function api.schule_reise_karte', 'end $$;') + '\n')
    pg.sql(bauen)
    pg.sql(S2_NACHBAU)
    pg.sql(T1.SZENARIO)
    pg.sql(S2_SZENARIO)
    api_md5 = lambda: text(pg, "select md5(pg_get_functiondef('api.schule_reise_karte(text, jsonb)'::regprocedure));")  # noqa: E731
    # ---------- Stand „UEB-S1 live“ ----------
    out = pg.sql((AUS / 'ueb_s1_einspielen.sql').read_text(encoding='utf-8'))
    check('UEB-S1 eingespielt' in out, out[-400:])
    api0 = api_md5()
    s1 = {k: j(pg, f"select schule.ueb_s1_karte(true, {k});") for k in range(1, 8)}
    s1_kind = {k: j(pg, f"select schule.ueb_s1_karte(false, {k});") for k in range(1, 8)}
    karte_s1_md5 = text(pg, "select md5(prosrc) from pg_proc where oid = 'schule.ueb_s1_karte(boolean, bigint)'::regprocedure;")
    check(karte_s1_md5 == E.KARTE_ALT_MD5, 'ueb_s1_karte im S1-Stand')
    le = j(pg, (AUS / 'ueb_s2_lesen.sql').read_text(encoding='utf-8'))
    check(le['ueb_s2_vorhanden'] == [] and le['fehlende_funktionen'] == [] and le['funktionen']['schule.ueb_s1_karte(boolean, bigint)']['md5_prosrc'] == E.KARTE_ALT_MD5
          and le['funktionen']['schule.ueb_s1_etappen(bigint)']['md5_prosrc'] == E.S1_STAND['schule.ueb_s1_etappen(bigint)'], le)
    # ---------- Probe: rollt zurück ----------
    out = pg.sql((AUS / 'ueb_s2_probe.sql').read_text(encoding='utf-8'), 'UEB-S2 PROBELAUF')
    kern = out[out.index('UEB-S2 PROBELAUF'):].split('\n')[0]
    check('PROBELAUF bestanden' in kern and len(kern) < 600 and E.KARTE_ALT_MD5 in kern and 'api.schule_reise_karte unverändert' in kern, kern)
    check(text(pg, "select md5(prosrc) from pg_proc where oid = 'schule.ueb_s1_karte(boolean, bigint)'::regprocedure;") == E.KARTE_ALT_MD5
          and text(pg, "select to_regprocedure('schule.ueb_s2_karte(boolean, bigint)') is null;") == 't' and api_md5() == api0, 'Probe zurückgerollt')
    print('Probe:', kern)
    # ---------- Einspielen, Zweitlauf ----------
    out = pg.sql((AUS / 'ueb_s2_einspielen.sql').read_text(encoding='utf-8'))
    check('UEB-S2 eingespielt' in out and api_md5() == api0, out[-500:])
    check('schon eingespielt, nichts geändert' in pg.sql((AUS / 'ueb_s2_einspielen.sql').read_text(encoding='utf-8')), 'Zweitlauf')
    check(text(pg, "select md5(prosrc) from pg_proc where oid = 'schule.ueb_s1_karte(boolean, bigint)'::regprocedure;") == E.neu_karte_md5(), 'ueb_s1_karte im S2-Stand')
    check(all(text(pg, f"select md5(prosrc) = {E.sq(E.stand()[f])} from pg_proc where oid = to_regprocedure({E.sq(f)});") == 't' for f in E.stand()), 'neue Funktionen im Stand')
    # ---------- Rechte, Kind-Antwort, bisherige Felder ----------
    for k in range(1, 8):
        kind = j(pg, f"select api.schule_reise_karte('kind', '{{\"lernender_id\": {k}}}');")
        bisher = j(pg, f"select jsonb_build_object('ok', true, 'lernender_id', {k}) || schule.reise_karte({k});")
        check(kind == bisher and 'wdh_tage' not in kind, f'Kind {k}: Byte für Byte wie bisher')
        check(j(pg, f"select schule.ueb_s1_karte(false, {k});") == s1_kind[k], f'Kind {k}: wie UEB-S1')
        lt = j(pg, f"select api.schule_reise_karte('leiter', '{{\"lernender_id\": {k}}}');")
        a_neu = lt
        # alles außer den bewusst geänderten Feldern ist wie in UEB-S1
        x1, x2 = ohne_neu2({x: y for x, y in a_neu.items() if x not in ('ok', 'lernender_id')}), ohne_neu2(s1[k])
        check(x1 == x2, f'Kind {k}: UEB-S1-Felder gleich: ' + str([(a, b) for a, b in zip(json.dumps(x1, sort_keys=True).split(','), json.dumps(x2, sort_keys=True).split(',')) if a != b][:3]))
    # ---------- Fälle Kind 6 ----------
    lt6 = j(pg, "select api.schule_reise_karte('leiter', '{\"lernender_id\": 6}');")
    fl6 = [f for k in lt6['kontinente'] for f in k['fluege'] if f['thema_id'] == 5][0]
    check(fl6['wdh_matrix']['fragen_ab'] == E.FRAGEN_AB, fl6['wdh_matrix'].get('fragen_ab'))
    et = {e['lernziel']: e for e in fl6['wdh_matrix']['etappen']}
    s = lambda z: ''.join(x['status'][0] for x in et[z]['wdh'])  # noqa: E731
    # danach: Test und Korrektur
    e = et['d1']
    check((e['aufgaben_danach'], e['fehler_danach'], e['aufgaben_danach_test'], e['fehler_danach_test']) == (6, 2, 3, 1), e)
    check(e['aufgaben_bis'] == 0 and e['landung_alte_regel'] is None, e)       # keine gezählten Lösungen: ohne Beleg
    # Fragen
    e = et['a2']
    check([(w['fragen'], w['fragen_falsch'], w['fragen_tipp']) for w in e['wdh']] == [(1, 0, 0), (4, 2, 1), (None, None, None), (None, None, None), (None, None, None)], e['wdh'])
    check(s('a2') == 'bbdss', s('a2'))
    check(et['a1']['wdh'][0]['fragen'] == 1 and et['a1']['wdh'][1]['fragen'] is None, et['a1']['wdh'])
    # Schleifen
    sch = lt6['wdh_tage']
    liste = {(x['lernziel']): x for x in sch['schleifen']}
    check(sch['schleifen_anzahl'] == 4 and set(liste) == {'a2', 'a4', 'a5', 'w5'}, sch['schleifen'])
    check(liste['a5']['grund'] == 'beides' and liste['a5']['fragen_max'] == 3 and liste['a2']['grund'] == 'fragen' and liste['a4']['grund'] == 'wieder_auf' and liste['w5']['grund'] == 'wieder_auf', liste)
    check(sch['schleifen'][0]['lernziel'] == 'a5' and all(x['einheit_id'] == 50 for x in sch['schleifen']), 'beides zuerst, einheit_id')
    check('a8' not in liste, 'abgelegt zählt nicht')
    lt7 = j(pg, "select schule.ueb_s1_karte(true, 7);")
    check(lt7['wdh_tage']['schleifen_anzahl'] == 25 and len(lt7['wdh_tage']['schleifen']) == 20, 'Grenze 20')
    check(j(pg, "select schule.ueb_s1_karte(true, 1);")['wdh_tage']['schleifen_anzahl'] == 2, 'Kind 1: e4 und e5 sind wieder aufgegangen')
    # alte Landeregel
    check((et['a1']['landung_alte_regel'], et['a1']['loesungen_bei_landung'], et['a1']['loesungen_ziel_heute']) == (True, 2, 6), et['a1'])       # alte Regel
    check((et['a2']['landung_alte_regel'], et['a2']['loesungen_bei_landung'], et['a2']['loesungen_ziel_heute']) == (False, 6, 6), et['a2'])      # heutige Regel
    check((et['a3']['landung_alte_regel'], et['a3']['loesungen_bei_landung']) == (None, None) and et['a3']['landung_art'] == 'gesetzt', et['a3'])   # gesetzt
    check((et['a4']['landung_alte_regel'], et['a4']['loesungen_bei_landung'], et['a4']['landung_genau']) == (True, None, False), et['a4'])        # wieder aufgegangen, nachgebessert: erste Landung zählt
    check((et['a5']['landung_alte_regel'], et['a5']['loesungen_bei_landung']) == (None, None), et['a5'])                                         # nicht zu sagen
    check((et['a6']['landung_alte_regel'], et['a6']['loesungen_bei_landung'], et['a6']['loesungen_ziel_heute']) == (False, 2, 2), et['a6'])      # Ziel 2
    check((et['a7']['landung_alte_regel'], et['a7']['loesungen_bei_landung']) == (None, None), et['a7'])                                         # ohne Beleg
    # Weg
    wg = lambda z: [w['weg'] for w in et[z]['wdh']]  # noqa: E731
    check(wg('w1') == ['runde', None, None, None, None] and s('w1') == 'bbbds' and et['w1']['wdh_test_spruenge'] == 0, (wg('w1'), s('w1')))
    check(wg('w2') == ['misch', None, None, None, None], wg('w2'))
    check(wg('w3') == ['test', 'test', 'test', None, None] and et['w3']['wdh_test_spruenge'] == 3, wg('w3'))
    check(wg('w4') == ['runde', None, None, None, None] and et['w4']['wdh_test_spruenge'] == 1, wg('w4'))        # gemischt: nur A belegt
    check(wg('f1') == ['test', 'test', None, None, None] and et['f1']['wdh_test_spruenge'] == 2, wg('f1'))    # erster Versuch falsch, beide bestandenen über Test
    check(wg('f2') == ['runde', None, None, None, None] and et['f2']['wdh_test_spruenge'] == 0, wg('f2'))
    check(wg('f3') == ['test', None, None, None, None] and et['f3']['wdh_test_spruenge'] == 1, wg('f3'))
    check(wg('w2')[0] == 'misch' and et['w2']['wdh_test_spruenge'] == 0, 'Sprung VOR der Landung zählt nicht')
    # Kind 5: R1/R3-Fälle haben nie einen Weg außer r11 (normaler Erlass, checkin)
    e5 = {e['lernziel']: e for f in j(pg, "select schule.ueb_s1_karte(true, 5);")['kontinente'][0]['fluege'] for e in f['wdh_matrix']['etappen']}
    check(all(w['weg'] is None for z, e in e5.items() if z != 'r11' for w in e['wdh']), 'R1/R3: kein Weg')
    check([w['weg'] for w in e5['r11']['wdh']] == ['runde', None, None, None, None], e5['r11']['wdh'])
    # ---------- Zwischenzustand/fremder Stand ----------
    pg.sql("do $x$ begin execute replace(pg_get_functiondef('schule.ueb_s1_etappen(bigint)'::regprocedure), 'UEB-S1: je Etappe', 'UEB-S1: je Etappe (x)'); end $x$;")
    pg.sql((AUS / 'ueb_s2_einspielen.sql').read_text(encoding='utf-8'), 'nicht im UEB-S1-Stand')
    pg.sql("do $x$ begin execute replace(pg_get_functiondef('schule.ueb_s1_etappen(bigint)'::regprocedure), 'UEB-S1: je Etappe (x)', 'UEB-S1: je Etappe'); end $x$;")
    check('schon eingespielt' in pg.sql((AUS / 'ueb_s2_einspielen.sql').read_text(encoding='utf-8')), 'wiederhergestellt')
    # ---------- Rücknahme (im Stand R1+R2+R3) ----------
    out = pg.sql((AUS / 'ueb_s2_ruecknahme.sql').read_text(encoding='utf-8'))
    check('zurückgenommen' in out, out[-400:])
    check(text(pg, "select md5(prosrc) from pg_proc where oid = 'schule.ueb_s1_karte(boolean, bigint)'::regprocedure;") == E.KARTE_ALT_MD5 and api_md5() == api0, 'Wortlaut UEB-S1, api gleich')
    check('war schon zurückgenommen' in pg.sql((AUS / 'ueb_s2_ruecknahme.sql').read_text(encoding='utf-8')), 'zweite Rücknahme')
    for k in range(1, 8):
        check(j(pg, f"select schule.ueb_s1_karte(true, {k});") == s1[k] or k in (6,), f'Kind {k}: nach Rücknahme wie UEB-S1')
    # Stand R1+R2 (ohne R3-Tabelle) und ohne wdh_test_sprung: Probe, Einspielen, Rücknahme
    pg.sql('drop table schule.wdh_zurueckgabe_sicherung;')   # nur im Nachbau
    out = pg.sql((AUS / 'ueb_s2_probe.sql').read_text(encoding='utf-8'), 'UEB-S2 PROBELAUF')
    check('PROBELAUF bestanden' in out, 'Probe im Stand R1+R2')
    pg.sql((AUS / 'ueb_s2_einspielen.sql').read_text(encoding='utf-8'))
    pg.sql('drop table schule.wdh_test_sprung;')             # nur im Nachbau
    e6 = {e['lernziel']: e for f in j(pg, "select schule.ueb_s1_karte(true, 6);")['kontinente'] for e in []} or {}
    fl = [f for k in j(pg, "select schule.ueb_s1_karte(true, 6);")['kontinente'] for f in k['fluege'] if f['thema_id'] == 5][0]
    et2 = {e['lernziel']: e for e in fl['wdh_matrix']['etappen']}
    check(et2['w3']['wdh_test_spruenge'] is None and [w['weg'] for w in et2['w3']['wdh']] == ['test', None, None, None, None] and [w['weg'] for w in et2['w4']['wdh']][0] == 'runde', 'ohne wdh_test_sprung')
    out = pg.sql((AUS / 'ueb_s2_probe.sql').read_text(encoding='utf-8'), 'UEB-S2 PROBELAUF')
    check('PROBELAUF bestanden' in out, 'Probe ohne R3 und ohne wdh_test_sprung')
    pg.sql((AUS / 'ueb_s2_ruecknahme.sql').read_text(encoding='utf-8'))
    # Anker/Weiche: ueb_s2-Funktionen bleiben nach der Rücknahme, erneut einspielen stellt nur ueb_s1_karte um
    out = pg.sql((AUS / 'ueb_s2_einspielen.sql').read_text(encoding='utf-8'))
    check('UEB-S2 eingespielt' in out, out[-300:])
    # Zwischenzustand: eine ueb_s2-Funktion fehlt
    pg.sql((AUS / 'ueb_s2_ruecknahme.sql').read_text(encoding='utf-8'))
    pg.sql('drop function schule.ueb_s2_karte(boolean, bigint);')   # nur im Nachbau
    pg.sql((AUS / 'ueb_s2_einspielen.sql').read_text(encoding='utf-8'), 'Zwischenzustand')
    pg.sql('drop function schule.ueb_s2_etappen(bigint); drop function schule.ueb_s2_spruenge(bigint); drop function schule.ueb_s2_schleifen(bigint); drop function schule.ueb_s2_wdh_tage(bigint);')
    print(f'Teil 2 bestanden: {Z["faelle"]} Prüfungen')
    teil3(pg)


def teil3(pg):
    pg.sql((AUS / 'ueb_s2_einspielen.sql').read_text(encoding='utf-8'))
    pg.sql(r"""
      insert into schule.aufgabe select 8000 + i, 20, 'p' || ((i - 1) / 2 + 1), case when i % 7 = 0 then 'test' else 'uebung' end from generate_series(1, 800) i;
      insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage, landung_art, landung, wdh_erlass, geoeffnet_am, gezaehlt, wdh_fragen)
        select 4, 20, 'p' || n, true, now() - (n % 50 || ' days')::interval, n % 5, now() + ((n % 9) || ' days')::interval, now() - ((n % 6) || ' days')::interval, (array[1,3,7,14,30])[n % 5 + 1],
               case n % 3 when 0 then 'direkt' when 1 then 'sauber' else 'sturm' end, jsonb_build_object('am', now() - (n % 50 || ' days')::interval),
               case when n % 5 > 0 then jsonb_build_object('erlassen', n % 3, 'bestanden', true, 'weg', 'checkin') end, case when n % 11 = 0 then now() - interval '70 days' end,
               jsonb_build_object((8000 + 2 * n)::text, now() - interval '60 days'), case when n % 4 = 0 then '{"A": {"richtig": 2, "falsch": 1}}'::jsonb else '{}'::jsonb end
          from generate_series(1, 400) n;
      insert into schule.versuch (lernender_id, aufgabe_id, richtig, am, anlauf, misch)
        select 4, 8000 + 1 + (i * 7) % 800, i % 4 <> 0, now() - ((i % 60) || ' days')::interval - (i || ' seconds')::interval, 1, i % 10 = 0 from generate_series(1, 30000) i;
      insert into schule.sterne select 4, 10, 'wdh', 'wdh:20:p' || n || ':' || extract(epoch from now() - interval '40 days')::bigint from generate_series(1, 400, 3) n;
      insert into schule.lerntag select 4, 'Mathematik', (now() at time zone 'UTC')::date - n, 'UTC' from generate_series(0, 40) n;
      insert into schule.wdh_runde select 4, (now() at time zone 'UTC')::date - n, 10, 30 + n from generate_series(1, 20) n;
      insert into schule.flug_stufe values (4, 2, 'wiederholung');
      create index versuch_kind_aufgabe_idx on schule.versuch (lernender_id, aufgabe_id);
      analyze;
    """)
    zeiten = {}
    for name, ausdruck in (('etappen_s1', 'schule.ueb_s1_etappen(4)'), ('etappen_s2', 'schule.ueb_s2_etappen(4)'), ('wdh_tage_s2', 'schule.ueb_s2_wdh_tage(4)'),
                           ('karte_leiter', 'schule.ueb_s1_karte(true, 4)'), ('karte_kind', 'schule.ueb_s1_karte(false, 4)')):
        o = pg.sql(f"""do $x$ declare t0 timestamptz; v jsonb; begin t0 := clock_timestamp(); v := {ausdruck}; raise notice 'ZEIT % ms', round(extract(epoch from clock_timestamp() - t0) * 1000); end $x$;""")
        zeiten[name] = int(re.search(r'ZEIT (\d+) ms', o).group(1))
    karte = j(pg, "select schule.ueb_s1_karte(true, 4);")
    e4 = karte['kontinente'][0]['fluege'][0]['wdh_matrix']['etappen']
    check(len(e4) == 400 and all(len(x['wdh']) == 5 for x in e4), 'Kind 4: 400 Etappen')
    check(sum(1 for x in e4 if any(w['fragen'] is not None for w in x['wdh'])) == 100, 'Kind 4: 100 Etappen mit Zählerdaten')
    print('Laufzeit ms im Nachbau (400 Etappen, 30 000 Versuche, 800 Aufgaben, 20 Runden, MIT Index versuch_kind_aufgabe_idx):', zeiten)
    print('Kind 4: Schleifen', karte['wdh_tage']['schleifen_anzahl'], 'alte Regel true:', sum(1 for x in e4 if x['landung_alte_regel'] is True), 'null:', sum(1 for x in e4 if x['landung_alte_regel'] is None))
    check(zeiten['etappen_s2'] < 5000 and zeiten['karte_leiter'] < 6000, zeiten)


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
