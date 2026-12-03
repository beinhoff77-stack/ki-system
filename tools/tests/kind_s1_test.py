"""Test für KIND-S1: tools/tests/kind_s1_einspielen.py, Migration 20261224_kind_s1.sql, Pakete und Lese-Datei unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; Paket eine do-Anweisung ohne DROP/DELETE/Trigger; Lese-Datei nur SELECT; Anker kommen in der Repo-Fassung genau einmal vor
  (api.schule_lernstand aus 20261114_w150_lernstand.sql, schule.reise_karte aus 20261125_rd_s_reise.sql).
Teil 2 (lokales PostgreSQL, NACHBAU – NICHT die echte Datenbank): api.schule_lernstand in der Repo-Fassung, schule.reise_karte als kleiner Nachbau mit
  derselben Ankerzeile, lern_datum/heute_tag aus den Migrationen. Lese-Datei, Probe, Einspielen, Zweitlauf; bestehende Felder unverändert;
  Ortstag in Australia/Adelaide (23:50 / 00:10, Beginn und Ende der Sommerzeit), eigene vs. gesetzte Landung, bestandener Flugtest, test_offen,
  „Kann er“-Datum; Laufzeit mit vielen Versuchen (mit erzwungenem JIT und ohne).
Aufruf: python3 -I tools/tests/kind_s1_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import kind_s1_einspielen as E  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
MIG = WURZEL / 'supabase/migrations'


def auszug(datei, anfang, ende):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(anfang)
    return s[i:s.index(ende, i) + len(ende)]


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/kind_s1_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    for name in ('kind_s1_einspielen.sql', 'kind_s1_probe.sql'):
        t = (AUS / name).read_text(encoding='utf-8')
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert code.strip().startswith('do $ks1$') and not re.search(r'(?i)\b(drop|delete)\b|create trigger', code), name
    t = (AUS / 'kind_s1_lesen.sql').read_text(encoding='utf-8')
    code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
    assert code.strip().startswith('select') and not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|perform)\b', code)
    assert (MIG / '20261114_w150_lernstand.sql').read_text(encoding='utf-8').count(E.LS_ANKER) == 1
    assert (MIG / '20261125_rd_s_reise.sql').read_text(encoding='utf-8').count(E.RK_ANKER) == 1
    print('Teil 1 bestanden: Dateien auf dem Stand, Paket ohne DROP/DELETE/Trigger, Lese-Datei nur SELECT, Anker in den Repo-Fassungen genau einmal')


def variante(ls, rk):
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p = subprocess.run([sys.executable, '-I', 'tools/tests/kind_s1_einspielen.py', '--variante', ls, rk, d], capture_output=True, text=True, cwd=str(WURZEL))
        assert p.returncode == 0, p.stderr
        return {n: (Path(d) / n).read_text(encoding='utf-8') for n in ('kind_s1_einspielen.sql', 'kind_s1_probe.sql')}


def text(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def j(pg, sql):
    return json.loads(text(pg, sql))


NACHBAU = r"""
create role anon nologin; create role authenticated nologin; create role council_mcp nologin;
create schema schule; create schema api;
create table schule.lernender (id bigint primary key, anzeigename text, klasse int, aktiv boolean default true, ist_test boolean default false, zeitzone text);
create table schule.thema (id bigint primary key, unterthema text);
create table schule.block (id bigint primary key, stadt text);
create table schule.einheit (id bigint primary key, thema_id bigint, block_id bigint, status text default 'freigegeben', inhalt jsonb default '{}');
create table schule.aufgabe (id bigint primary key, einheit_id bigint, variante_gruppe text, frage jsonb, antworttyp text, antworten jsonb, loesung jsonb);
create table schule.versuch (id bigserial primary key, lernender_id bigint, aufgabe_id bigint, richtig boolean, hilfe smallint default 0, am timestamptz default now(), antwort jsonb);
create table schule.lerntag (lernender_id bigint, fach text, datum date, zeitzone text, primary key (lernender_id, fach, datum));
create table schule.karte_stand (lernender_id bigint, einheit_id bigint, lernziel text, serie int default 0, richtig int default 0, falsch int default 0,
  sitzt boolean default false, sitzt_am timestamptz, zuletzt timestamptz, faellig_am timestamptz, gesetzt_am timestamptz, wdh_gesetzt_am timestamptz,
  landung_art text, landung jsonb, primary key (lernender_id, einheit_id, lernziel));
create table schule.testsitzung (id bigserial primary key, lernender_id bigint, einheit_id bigint, art text, status text, abgeschlossen_am timestamptz, flug_geschafft boolean);
create function schule.wer_tn(p text) returns bigint language sql as $$ select 1::bigint $$;
create function schule.ist_leiter(p text) returns boolean language sql as $$ select p = 'leiter' $$;
create function schule.karte_ziel(e bigint, lz text) returns int language sql as $$ select 3 $$;
create function schule.thema_stufe(p_l bigint, p_t bigint) returns jsonb language sql stable set search_path to '' as $$
  select jsonb_build_object('stufe', 'dran', 'test_offen', exists (select 1 from schule.testsitzung t join schule.einheit e on e.id = t.einheit_id
                                                                    where t.lernender_id = p_l and e.thema_id = p_t and t.status = 'laeuft')) $$;
-- Nachbau der Reisekarte: dieselbe Ankerzeile wie live (RD-S), v_e / v_stufe / p_l wie dort
create function schule.reise_karte(p_l bigint) returns jsonb language plpgsql stable security definer set search_path to '' as $f$
declare v_fl jsonb := '[]'; v_e bigint; v_stufe jsonb; v_stempel timestamptz; v_golden boolean := false; r record;
begin
  for r in select e.id, e.thema_id from schule.einheit e order by e.id loop
    v_e := r.id; v_stufe := schule.thema_stufe(p_l, r.thema_id); v_stempel := null;
    v_fl := v_fl || jsonb_build_object('thema_id', r.thema_id, 'stufe', v_stufe->>'stufe',
        'stempel', v_stempel is not null, 'stempel_am', v_stempel, 'golden', v_golden,
        'etappen', 2);
  end loop;
  return jsonb_build_object('kontinente', jsonb_build_array(jsonb_build_object('id', 1, 'fluege', v_fl)));
end $f$;
insert into schule.lernender (id, anzeigename, klasse, zeitzone) values (1, 'Kind 1', 7, 'Australia/Adelaide'), (2, 'Kind 2', 5, 'Europe/Berlin');
insert into schule.thema values (1, 'Flug eins'), (2, 'Flug zwei');
insert into schule.block values (1, 'Ort');
insert into schule.einheit (id, thema_id, block_id, inhalt) values
  (10, 1, 1, '{"etappen": [{"lernziel": "A", "titel": "A"}, {"lernziel": "B", "titel": "B"}]}'), (20, 2, 1, '{"etappen": [{"lernziel": "C", "titel": "C"}]}');
insert into schule.aufgabe values (101, 10, 'A', '{"text": "a"}', 'zahl', null, '{"wert": 1}'), (201, 20, 'C', '{"text": "c"}', 'zahl', null, '{"wert": 1}');
"""


def ort(zeit, zone='Australia/Adelaide'):
    return f"('{zeit}'::timestamp at time zone '{zone}')"


def teil2():
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(T.pg_bin())
    try:
        pg.sql(NACHBAU + auszug('20261122_wd_s3_frische_aufgaben.sql', 'create or replace function schule.lern_datum', '$function$;') + '\n'
               + auszug('20261120_i2_lernregeln.sql', 'create or replace function schule.heute_tag', '$function$;') + '\n'
               + auszug('20261114_w150_lernstand.sql', 'create or replace function api.schule_lernstand', 'end $$;') + '\n')
        # Daten: Tagesgrenze Adelaide (23:50 / 00:10), Beginn (4.10.2026) und Ende (5.4.2026) der Sommerzeit
        werte = [(1, 101, True, ort('2026-12-02 23:50')), (1, 101, False, ort('2026-12-03 00:10')), (1, 101, True, ort('2026-12-03 00:20')),
                 (1, 101, True, ort('2026-10-03 23:30')), (1, 101, True, ort('2026-10-04 00:30')), (1, 101, True, ort('2026-10-04 23:30')),
                 (1, 101, True, ort('2026-04-05 02:30')), (1, 101, True, ort('2026-04-04 23:59')),
                 (2, 201, True, ort('2026-12-02 23:50'))]
        pg.sql('insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) values ' + ', '.join(f'({a}, {b}, {str(c).lower()}, {d})' for a, b, c, d in werte) + ';')
        pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, am) values (1, 101, true, 1, {ort('2026-12-03 00:30')});"
               "insert into schule.lerntag values (1, 'Mathematik', '2026-12-02', 'Australia/Adelaide'), (1, 'Mathematik', '2026-12-03', 'Australia/Adelaide');")
        pg.sql(f"""insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, landung_art, landung, gesetzt_am) values
                    (1, 10, 'A', true, {ort('2026-12-03 00:05')}, 'direkt', jsonb_build_object('am', {ort('2026-12-03 00:05')}), null),
                    (1, 10, 'B', true, {ort('2026-12-02 10:00')}, null, null, {ort('2026-12-02 10:00')});
                  insert into schule.testsitzung (lernender_id, einheit_id, art, status, abgeschlossen_am, flug_geschafft) values
                    (1, 10, 'blocktest', 'abgeschlossen', {ort('2026-12-02 23:55')}, true), (1, 20, 'blocktest', 'laeuft', null, null);""")
        vorher = j(pg, "select api.schule_lernstand('leiter', '{\"lernender_id\": 1}');")
        rk_vorher = j(pg, "select schule.reise_karte(1);")
        le = j(pg, (AUS / 'kind_s1_lesen.sql').read_text(encoding='utf-8'))
        assert le[E.LS]['anker'] == 1 and le[E.LS]['neu'] == 0 and le[E.RK]['anker'] == 1 and le[E.RK]['neu'] == 0, le
        print('Lese-Datei bestanden:', {k: le[k] for k in (E.LS, E.RK)})
        # ausgelieferte Dateien sind an den Live-md5 gebunden: gegen den Nachbau Abbruch, nichts geändert
        for n in ('kind_s1_einspielen.sql', 'kind_s1_probe.sql'):
            pg.sql((AUS / n).read_text(encoding='utf-8'), 'hat nicht den geprüften Stand')
        v = variante(le[E.LS]['md5'], le[E.RK]['md5'])          # Variante mit dem md5 des Nachbaus
        out = pg.sql(v['kind_s1_probe.sql'], 'KIND-S1 PROBELAUF')
        kern = out[out.index('KIND-S1 PROBELAUF'):].split('\n')[0]
        assert 'PROBELAUF bestanden' in kern and len(kern) < 600 and f"{le[E.LS]['md5']} -> " in kern, kern
        assert 'tage' not in j(pg, "select api.schule_lernstand('leiter', '{\"lernender_id\": 1}');"), 'Probe zurückgerollt'
        print('Probe:', kern)
        out = pg.sql(v['kind_s1_einspielen.sql'])
        assert 'KIND-S1 eingespielt' in out, out[-500:]
        assert 'schon eingespielt, nichts geändert' in pg.sql(v['kind_s1_einspielen.sql'])
        o2 = pg.sql(v['kind_s1_probe.sql'], 'KIND-S1 PROBELAUF')
        assert 'PROBELAUF bestanden' in o2 and '– schon eingespielt, nichts geändert;' in o2, o2[-500:]
        pg.sql(variante('f' * 32, le[E.RK]['md5'])['kind_s1_einspielen.sql'], 'neuer Stand passt nicht zum geprüften')   # Zweitlauf nur auf genau diesem Stand
        le = j(pg, (AUS / 'kind_s1_lesen.sql').read_text(encoding='utf-8'))
        assert le[E.LS]['neu'] == 1 and le[E.RK]['neu'] == 1 and 'jit=off' in le[E.LS]['jit'] and 'jit=off' in le[E.RK]['jit'], le
        # bestehende Felder unverändert
        nachher = j(pg, "select api.schule_lernstand('leiter', '{\"lernender_id\": 1}');")
        assert {k: v for k, v in nachher.items() if k not in ('tage', 'landungen')} == vorher, 'bestehende Felder des Lernstands unverändert'
        rk = j(pg, "select schule.reise_karte(1);")
        fl = {f['thema_id']: f for f in rk['kontinente'][0]['fluege']}
        assert [{k: v for k, v in f.items() if k not in ('test_offen', 'kann_schon_am', 'wdh_gesetzt_am')} for f in rk['kontinente'][0]['fluege']] \
            == rk_vorher['kontinente'][0]['fluege']
        assert fl[2]['test_offen'] is True and fl[1]['test_offen'] is False, fl
        assert fl[1]['kann_schon_am'] is not None and fl[2]['kann_schon_am'] is None, fl
        print('Einspielen bestanden: Zweitlauf nichts; bestehende Felder von Lernstand und Reisekarte unverändert; test_offen, kann_schon_am')
        # Ortstag Adelaide
        t = {x['datum']: x for x in j(pg, "select schule.kind_s1_tage(1, '2026-12-03');")}
        assert len(t) == 14 and t['2026-12-02']['bordkarten'] == 1 and t['2026-12-03']['bordkarten'] == 3 and t['2026-12-03']['richtig'] == 2 and t['2026-12-03']['mit_tipp'] == 1, t
        assert t['2026-12-02']['lerntag'] and t['2026-12-03']['lerntag'] and not t['2026-12-01']['lerntag']
        assert t['2026-12-03']['etappen_gelandet'] == 1 and t['2026-12-02']['etappen_gelandet'] == 0, 'gesetzte Etappe (B) zählt nicht als Landung'
        assert t['2026-12-02']['fluege_bestanden'] == 1 and t['2026-12-03']['fluege_bestanden'] == 0
        t2 = {x['datum']: x for x in j(pg, "select schule.kind_s1_tage(2, '2026-12-03');")}
        assert t2['2026-12-02']['bordkarten'] == 1 and t2['2026-12-03']['bordkarten'] == 0, 'Berlin: 23:50 Adelaide = 14:20 Berlin am 2.12.'
        assert sum(x['bordkarten'] for x in t2.values()) == 1
        td = {x['datum']: x['bordkarten'] for x in j(pg, "select schule.kind_s1_tage(1, '2026-10-05');")}
        assert td['2026-10-03'] == 1 and td['2026-10-04'] == 2, td
        te = {x['datum']: x['bordkarten'] for x in j(pg, "select schule.kind_s1_tage(1, '2026-04-06');")}
        assert te['2026-04-04'] == 1 and te['2026-04-05'] == 1, te
        heute = text(pg, "select schule.heute_tag(1);")
        assert nachher['tage'][-1]['datum'] == heute and len(nachher['tage']) == 14
        la = nachher['landungen']['10']
        assert la['A'][0]['eigene'] is True and la['A'][0]['tag'] == '2026-12-03' and la['B'][0]['eigene'] is False and 'gesetzt_am' in la['B'][0], la
        print('Ortstag bestanden: Adelaide 23:50/00:10, Sommerzeit Beginn/Ende, Berlin anders; Landungen eigene/gesetzt; Flugtest; Lerntag')
        # Laufzeit mit vielen Versuchen (20 000 Antworten über 400 Tage)
        pg.sql("insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 1, 101, g % 3 <> 0, now() - (g % 400) * interval '1 day' - (g % 1440) * interval '1 minute' "
               "from generate_series(1, 20000) g; analyze schule.versuch;")
        z = {}
        for name, setz in (('jit_erzwungen', 'set jit = on; set jit_above_cost = 0; set jit_inline_above_cost = 0; set jit_optimize_above_cost = 0;'), ('ohne', 'set jit = off;')):
            out = pg.sql(setz + """
do $m$ declare t0 timestamptz; a numeric; b numeric; c numeric; begin
  t0 := clock_timestamp(); perform schule.kind_s1_tage(1, null); a := extract(epoch from clock_timestamp() - t0) * 1000;
  t0 := clock_timestamp(); perform api.schule_lernstand('leiter', '{"lernender_id": 1}'); b := extract(epoch from clock_timestamp() - t0) * 1000;
  t0 := clock_timestamp(); perform schule.reise_karte(1); c := extract(epoch from clock_timestamp() - t0) * 1000;
  raise notice 'ZEIT % % %', round(a), round(b), round(c);
end $m$;""")
            z[name] = re.search(r'ZEIT (\d+) (\d+) (\d+)', out).groups()
        print('Laufzeit ms (tage, lernstand, reise_karte), 20 000 Versuche, ohne Index:', z)
        assert all(int(x) < 2000 for x in z['jit_erzwungen'] + z['ohne']), z
    finally:
        pg.ende()


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
