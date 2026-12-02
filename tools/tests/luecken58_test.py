"""Test für LÜCKEN58 (fünf neue Etappen in den Themen 18, 26 Teil 1/Teil 2, 99): tools/luecken58_sql.py, Pakete tools/tests/aus/luecken58_*.sql,
Migration supabase/migrations/20261218_luecken58_neue_etappen.sql.

Teil 1 (immer): Dateien auf dem Stand, Migration = Einspiel-Paket, kein DROP/DELETE, kein BEGIN/COMMIT, alte Aufgaben/Karten der Themen-Dateien gegen
  origin/lernen-app unverändert (nur hinten angehängt bzw. eingefügt), keine Schlüssel, Meldung der Probe unter 600 Zeichen.
Teil 2 (nur mit lokalem Postgres; NACHBAU mit erfundenen Daten, NICHT die echte Datenbank; Nachbau wie tools/tests/kl7l_test.py): Themen 18 (ohne
  pflicht_je_schulart), 26 Teil 1 (mit), 276 = Teil 2 (OHNE pflicht_je_schulart), 99 (ohne). Fälle: Probe grün (Meldung < 600, Rollback ok, auch in einer
  umschließenden Untertransaktion), wieder offen -> Probe NICHT bestanden / Einspielen Abbruch, Negativfälle, Einspielen (Inhalt, Pflicht je Gruppe und je
  Kind, Städte, Fehlbilder), zweiter Lauf ändert nichts.
Aufruf: python3 -I tools/tests/luecken58_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
sys.path.insert(0, str(WURZEL / 'tools'))
import luecken58_sql as K  # noqa: E402
import kl7l_test as KT  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
NEU = {'zahlenfolge', 'graph', 'faktor', 'verhaeltnis', 'herleiten'}
GRUPPEN = ('gym_by', 'rs_I', 'rs_II_III', 'myp_standard', 'myp_extended')


def meldung(out):
    z = [x for x in out.splitlines() if 'ERROR:' in x]
    assert z, out[-600:]
    return z[0].split('ERROR:', 1)[1].strip()


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/luecken58_sql.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'luecken58_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'luecken58_einspielen.sql').read_text(encoding='utf-8')
    assert K.MIGRATION.read_text(encoding='utf-8') == einsp
    assert 'PROBELAUF bestanden' in probe and 'v_probe constant boolean := true' in probe and 'v_probe constant boolean := false' in einsp
    assert "exception when others then" in probe and 'left(v_msg, 590)' in probe
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', code)
        assert not re.search(r'(?i)(^|;)\s*(drop|delete|truncate\s+schule)\b', code, re.M), 'kein DROP/DELETE'
        assert "set_config('lock_timeout', '3s', true)" in code
        assert K.SCHREIBER_COMMIT in t
        assert not re.search(r'(?i)(eyJ[a-z0-9]{20}|sk-[a-z0-9]{20}|service_role)', t)
    for schl in K.SCHLUESSEL.values():
        alt = json.loads(subprocess.run(['git', 'show', f'913bc537:inhalte/themen/{schl}.json'], capture_output=True, cwd=str(WURZEL), check=True).stdout)
        neu = json.loads((WURZEL / 'inhalte/themen' / f'{schl}.json').read_text(encoding='utf-8'))
        assert neu['aufgaben'][:len(alt['aufgaben'])] == alt['aufgaben'], schl
        assert {a['l'] for a in neu['aufgaben'][len(alt['aufgaben']):]} <= NEU
        assert [e for e in neu['inhalt']['etappen'] if e['lernziel'] not in NEU] == alt['inhalt']['etappen'], schl
        assert [e for e in neu['inhalt']['teilfaehigkeiten'] if e['k'] not in NEU] == alt['inhalt']['teilfaehigkeiten'], schl
    et, n_auf, n_fb, weg = K.daten()
    assert n_auf == 150 and not weg, (n_auf, weg)
    print(f'Teil 1 bestanden: Pakete auf dem Stand ({K.SCHREIBER_COMMIT}), {n_auf} Aufgaben, {n_fb} Fehlbilder, alte Aufgaben/Karten unverändert')
    return probe, einsp, et


def inh(etappen, pflicht, vert, pjs=None, extra=()):
    b = {'lernziele_pflicht': pflicht, 'lernziele_vertiefung': vert, 'testaufgaben_je_lernziel': {x: 3 for x in etappen}}
    if pjs is not None: b['pflicht_je_schulart'] = pjs
    d = {'etappen': [{'lernziel': x, 'titel': x} for x in etappen], 'teilfaehigkeiten': [{'k': x, 'text': x} for x in etappen],
         'abschnitte': [{'titel': 'A', 'lernziele': etappen[:2]}, {'titel': 'B', 'lernziele': etappen[2:]}], 'bewertung': b}
    return json.dumps(d, ensure_ascii=False).replace("'", "''")


def daten():
    t18 = ['a1', 'a2', 'sach']
    t99 = ['parallelogramm', 'dreieck', 'trapez', 'rueckwaerts']
    p1 = ['einheit', 'dreisatz', 'geschickt', 'sach']
    t26 = p1 + ['aenderung']
    t276 = ['erkennen', 'vervielfachen', 'pruefen']
    pj26 = {g: p1 for g in ('gym_by', 'rs_I', 'rs_II_III')}
    pj26.update({'myp_standard': p1 + ['aenderung'], 'myp_extended': p1 + ['aenderung']})
    s = f"""
insert into schule.lernender (id, ist_test, schulart, zweig, klasse) values (1, false, 'rs_by', 'rs_I', 6), (2, false, 'gym_by', null, 6), (3, true, 'rs_by', 'rs_II_III', 6)
  on conflict (id) do update set ist_test = excluded.ist_test, schulart = excluded.schulart, zweig = excluded.zweig, klasse = excluded.klasse;
insert into schule.thema (id, schluessel, unterthema, teil_nr, teil_von, teil_stamm) values
  (18, 'zahlen.rechengesetze', 'Rechengesetze', null, null, null), (26, 'groessen.proportional', 'Teil 1', 1, 2, 26), (276, 'groessen.proportional_teil2', 'Teil 2', 2, 2, 26),
  (99, 'messen.flaechen_vielecke', 'Flächen', null, null, null), (10, 'anderes', 'anderes', null, null, null);
insert into schule.block values (5, 'Ort 18'), (6, 'Ort 26'), (7, 'Ort 276'), (8, 'Ort 99'), (9, 'Ort 10');
insert into schule.einheit (id, thema_id, status, inhalt, block_id) values
  (44, 18, 'freigegeben', '{inh(t18, t18, [])}', 5), (67, 26, 'freigegeben', '{inh(t26, p1, ['aenderung'], pj26)}', 6),
  (304, 276, 'freigegeben', '{inh(t276, t276, [])}', 7), (93, 99, 'freigegeben', '{inh(t99, t99[:3], ['rueckwaerts'])}', 8),
  (10, 10, 'freigegeben', '{{"etappen": [{{"lernziel": "x"}}], "bewertung": {{"lernziele_pflicht": ["x"]}}}}', 9);
insert into schule.aufgabe (id, einheit_id, variante_gruppe, antworttyp, frage, antworten, loesung, reihenfolge, pool) values
  (11, 44, 'a1', 'zahl', '{{"text": "alt 1"}}', null, '{{"wert": 3}}', 5, 'uebung'), (12, 304, 'pruefen', 'auswahl', '{{"text": "alt 2"}}', '["a", "b"]', '{{"index": 1}}', 9, 'uebung'),
  (13, 10, 'x', 'zahl', '{{"text": "alt 3"}}', null, '{{"wert": 1}}', 1, 'test');
select setval(pg_get_serial_sequence('schule.aufgabe', 'id'), 100);
insert into schule.etappe_text values (18, 'a1', 'alt', '2026-11-20');
insert into schule.zuordnung (eintrag_id, thema_id, etappen) values (85, 99, '{{parallelogramm,dreieck,trapez}}'), (572, 26, null), (31, 18, '{{a1}}');
insert into schule.reise_land values (1, 'flug', 18, 'Schweiz'), (2, 'flug', 26, 'Kuba'), (3, 'flug', 276, 'Jamaika'), (4, 'flug', 99, 'Ecuador'), (5, 'flug', 10, 'Anders');
insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, reihenfolge) values
""" + ',\n'.join([f"  ('etappe', {l}, {th}, {e}, '{lz}', 'S{th}-{i}', 0, 0, {9000 + th * 10 + i}, {i})" for l, th, e, lis in
                 ((1, 18, 44, t18), (2, 26, 67, t26), (3, 276, 304, t276), (4, 99, 93, t99)) for i, lz in enumerate(lis, 1)]) \
        + ",\n  ('etappe', 5, 10, 10, 'x', 'S10', 0, 0, 9300, 1);\n"
    # Kind 2 (Gym): Thema 18 ganz geschafft (Kür darf nichts öffnen); Kind 1 (RS I): Thema 26 Teil 1 teilweise
    s += ''.join(f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values (2, 44, '{lz}', true, now() - interval '5 days');\n" for lz in t18)
    s += "insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values (2, 93, 'parallelogramm', true, now() - interval '2 days'), (1, 67, 'einheit', true, now() - interval '2 days');\n"
    s += "insert into schule.route (lernender_id, block_id, status) values (2, 5, 'fertig'), (2, 8, 'offen'), (1, 6, 'offen'), (3, 6, 'offen');\n"
    s += "insert into schule.testsitzung (lernender_id, einheit_id, status, abgeschlossen_am) values (1, 67, 'abgeschlossen', now() - interval '4 days');\n"
    s += "select schule.lernziele_anlegen(l, e) from (values (2, 44), (2, 93), (1, 67), (1, 304), (3, 67), (2, 304), (2, 67), (1, 93)) v(l, e);\n"
    return s


def teil2(probe, einsp, et):
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(bindir)
    w = KT.w
    try:
        pg.sql(KT.nachbau())
        pg.sql("""insert into schule.thema (id, schluessel) values (4, 'bestand'); insert into schule.einheit (id, thema_id, status) values (4, 4, 'freigegeben');
insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, reihenfolge) values
  (4, 'teiler', 'zahl', '{"text": "Bestand zahl"}', null, '{"wert": 12}', 't', 'w', 1),
  (4, 'teiler', 'auswahl', '{"text": "Bestand auswahl"}', '["a", "b", "c"]', '{"index": 1}', 't', 'w', 2),
  (4, 'teiler', 'luecken', '{"text": "Bestand luecken"}', null, '{"werte": [3, 4, 5]}', 't', 'w', 3);""")
        pg.paket((AUS / 'rb_s_einspielen.sql').read_text(encoding='utf-8'))
        pg.sql("alter table schule.testsitzung add column art text, add column aufgaben bigint[];"
               "alter table schule.aufgabe add column if not exists freigegeben boolean not null default true;")
        pg.sql(daten())
        # FT-A-ATTRAPPE (vereinfacht): offene Etappen = nicht sitzende Etappen der Einheit (nach bestandenem Flugtest nur die Pflicht-Etappen der Gruppe);
        # test_bereit = kein laufender Test und keine offene Etappe; Art blocktest / nachtrag (Flugtest schon abgeschlossen)
        pg.sql("""create function schule.test_bereit(p_l bigint, p_e bigint) returns jsonb language sql stable set search_path to '' as $f$
  with ft as (select exists (select 1 from schule.testsitzung t where t.lernender_id = p_l and t.einheit_id = p_e and t.art = 'blocktest' and t.status = 'abgeschlossen') ok),
  off as (select coalesce(jsonb_agg(jsonb_build_object('lernziel', q->>'lernziel')), '[]'::jsonb) l
            from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') q, ft
           where e.id = p_e and not exists (select 1 from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = p_e and k.lernziel = q->>'lernziel' and k.sitzt)
             and (not ft.ok or (q->>'lernziel') = any(coalesce(schule.pflicht_lernziele(p_l, p_e), '{}'))))
  select jsonb_build_object('test_bereit', not exists (select 1 from schule.testsitzung t where t.lernender_id = p_l and t.einheit_id = p_e and t.status = 'laeuft') and jsonb_array_length(off.l) = 0,
    'offene_etappen', off.l, 'test_art', case when ft.ok then 'nachtrag' else 'blocktest' end) from ft, off $f$;
insert into schule.testsitzung (lernender_id, einheit_id, status, abgeschlossen_am, art) values (2, 93, 'abgeschlossen', now() - interval '3 days', 'blocktest');""")
        z0 = w(pg, KT.ZAEHLEN)
        # 1. Probe grün: Meldung unter 600 Zeichen, Rollback ok, nichts geändert
        out = pg.paket(probe, 'L58 PROBELAUF bestanden')
        m = meldung(out)
        assert len(m) < 600 and 'Rollback ok' in m and '150 Aufgaben' in m and 'Zustand alt' in m, m
        assert 'L58 Bericht' in out and w(pg, KT.ZAEHLEN) == z0
        assert 'FT-A: Flugtest bestanden 1, Nachtrag entsteht 1, Test verliert 1, ungesehen fehlt 0' in m, m
        assert 'K2/T99 FT Pflicht+1' in m and '"nachtragstest_entsteht": true' in out and '"flugtest_bestanden": true' in out, (m, out[-1500:])
        # 2. Probe in einer umschließenden Untertransaktion: Zähler richtig, Meldung gleich
        o = pg.sql("do $w$ begin begin execute $rbpaketinhalt$" + probe + "$rbpaketinhalt$; exception when others then raise notice 'SUBMELDUNG %', sqlerrm; end; end $w$;")
        sm = [x for x in o.splitlines() if 'SUBMELDUNG' in x]
        assert sm and 'PROBELAUF bestanden' in sm[0] and 'Rollback ok' in sm[0] and len(sm[0]) < 700, sm
        assert w(pg, KT.ZAEHLEN) == z0
        print('Probe: bestanden, Meldung', len(m), 'Zeichen, Rollback ok (auch in Untertransaktion), nichts geändert')
        # 3a. ERWARTETER Übergang (Entscheidung des Nutzers, Gegenprüfung 1357: NUR Kind 2): Kind 2 hat Thema 99 ganz und den Flugtest bestanden; neue Pflicht herleiten -> komplett -> dran.
        #     Probe bestanden, Übergang je Kind berichtet, nach dem Einspielen nachtrag/nicht bereit/offen herleiten, nach simulierter (zurückgerollter) Landung nachtrag/bereit/leer.
        pg.sql("insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values (2, 93, 'dreieck', true, now()), (2, 93, 'trapez', true, now());"
               "update schule.route set status = 'fertig' where lernender_id = 2 and block_id = 8;")
        z1 = w(pg, KT.ZAEHLEN)
        zk = w(pg, "select count(*) || ':' || coalesce(md5(string_agg(x::text, '|' order by x::text)), '') from schule.karte_stand x;")
        o = pg.paket(probe, 'L58 PROBELAUF bestanden')
        m = meldung(o)
        assert 'Übergang 99 erwartet 1' in m and 'wieder offen 0' in m and len(m) < 600, m
        assert 'K2:nachtrag/nicht bereit/herleiten>K2:nachtrag/bereit/leer' in m, m
        assert '"stufe_vorher": "komplett"' in o and '"stufe_nachher": "dran"' in o and '"neue_pflicht": ["herleiten"]' in o, o[-1500:]
        nl = [z for z in o.splitlines() if 'L58 erwartete Übergänge' in z][0]
        assert '"nach_landung": {"offen": [], "test_art": "nachtrag", "test_bereit": true, "offene_etappen": []}' in nl, nl
        assert '"nach_einspielen": {"offen": ["herleiten"], "test_art": "nachtrag", "test_bereit": false, "offene_etappen": ["herleiten"]}' in nl, nl
        assert w(pg, KT.ZAEHLEN) == z1 and w(pg, "select count(*) || ':' || coalesce(md5(string_agg(x::text, '|' order by x::text)), '') from schule.karte_stand x;") == zk   # Landung zurückgerollt
        # 3a-2. Landung wirkt NICHT, wenn die simulierte Landung falsch ausgeht (Attrappe: test_bereit bleibt false) -> Probe NICHT bestanden
        pg.sql("alter function schule.test_bereit(bigint, bigint) rename to test_bereit_ok;"
               "create function schule.test_bereit(p_l bigint, p_e bigint) returns jsonb language sql stable set search_path to '' as $f$"
               " select jsonb_set(schule.test_bereit_ok(p_l, p_e), '{test_bereit}', 'false') $f$;")
        m = meldung(pg.paket(probe, 'L58 PROBELAUF NICHT bestanden'))
        assert 'Landung simuliert' in m and len(m) < 600, m
        pg.sql("drop function schule.test_bereit(bigint, bigint); alter function schule.test_bereit_ok(bigint, bigint) rename to test_bereit;")
        # 3b. UNERWARTETER Wechsel: zusätzlich Kind 1 hat Thema 26 Teil 1 ganz (neue Pflicht verhaeltnis für rs_I) -> Probe NICHT bestanden, Einspielen Abbruch
        pg.sql("insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values (1, 67, 'dreisatz', true, now()), (1, 67, 'geschickt', true, now()), (1, 67, 'sach', true, now());"
               "update schule.route set status = 'fertig' where lernender_id = 1 and block_id = 6;")
        z2 = w(pg, KT.ZAEHLEN)
        m = meldung(pg.paket(probe, 'L58 PROBELAUF NICHT bestanden'))
        assert 'wieder offen' in m and len(m) < 600, m
        meldung(pg.paket(einsp, 'LUECKEN58 ABBRUCH – nichts geändert: ein geflogener Flug würde wieder offen'))
        assert w(pg, KT.ZAEHLEN) == z2
        pg.sql("delete from schule.karte_stand where lernender_id = 1 and einheit_id = 67 and lernziel in ('dreisatz', 'geschickt', 'sach');"
               "update schule.route set status = 'offen' where lernender_id = 1 and block_id = 6;")
        # 3c. DERSELBE Übergang bei Kind 1 (Gym, Thema 99 ganz, Flugtest bestanden) bzw. jedem anderen Kind -> Abbruch (Gegenprüfung 1357); Kind 2 ohne Übergang.
        pg.sql("delete from schule.karte_stand where lernender_id = 2 and einheit_id = 93 and lernziel in ('dreieck', 'trapez');"
               "update schule.route set status = 'offen' where lernender_id = 2 and block_id = 8;")
        assert w(pg, KT.ZAEHLEN) == z0
        kind = (("1", "update schule.lernender set schulart = 'gym_by', zweig = null where id = 1;", 'Kind 1'),
                ("3", "update schule.lernender set schulart = 'gym_by', zweig = null, ist_test = false where id = 3;", 'Kind 3'))
        for kid, umbau, name in kind:
            pg.sql(umbau + f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values ({kid}, 93, 'parallelogramm', true, now()), ({kid}, 93, 'dreieck', true, now()), ({kid}, 93, 'trapez', true, now());"
                   f"insert into schule.testsitzung (lernender_id, einheit_id, status, abgeschlossen_am, art) values ({kid}, 93, 'abgeschlossen', now() - interval '3 days', 'blocktest');"
                   f"insert into schule.route (lernender_id, block_id, status) values ({kid}, 8, 'fertig') on conflict do nothing; update schule.route set status = 'fertig' where lernender_id = {kid} and block_id = 8;"
                   f"select schule.lernziele_anlegen({kid}, 93);")
            m = meldung(pg.paket(probe, 'L58 PROBELAUF NICHT bestanden'))
            assert 'wieder offen 1' in m and 'Übergang 99 erwartet 0' in m and len(m) < 600, (name, m)
            meldung(pg.paket(einsp, 'LUECKEN58 ABBRUCH – nichts geändert: ein geflogener Flug würde wieder offen'))
            pg.sql(f"delete from schule.karte_stand where lernender_id = {kid} and einheit_id = 93; delete from schule.testsitzung where lernender_id = {kid} and einheit_id = 93;"
                   f"delete from schule.lernziel_stand where lernender_id = {kid} and einheit_id = 93; delete from schule.route where lernender_id = {kid} and block_id = 8;")
        pg.sql("update schule.lernender set schulart = 'rs_by', zweig = 'rs_I' where id = 1; update schule.lernender set schulart = 'rs_by', zweig = 'rs_II_III', ist_test = true where id = 3;")
        pg.sql("select schule.lernziele_anlegen(1, 93);")   # Ausgangszustand von Kind 1 (RS I) wiederherstellen
        assert w(pg, KT.ZAEHLEN) == z0
        pg.sql("alter function schule.test_bereit(bigint, bigint) rename to test_bereit_x;"
               + f"\ndo $rbpaket$ begin execute $rbpaketinhalt${probe}$rbpaketinhalt$; end $rbpaket$;", 'FT-A: schule.test_bereit fehlt')
        pg.sql("alter function schule.test_bereit(bigint, bigint) rename to test_bereit_x;"
               + f"\ndo $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;", 'FT-A: schule.test_bereit fehlt')
        # 4. Negativfälle (Einspielen bricht ab, nichts geändert; Probe meldet NICHT bestanden mit unter 600 Zeichen)
        for vor, text in (
                ("insert into schule.testsitzung (lernender_id, einheit_id, status) values (3, 67, 'laeuft');", 'offene Test-Sitzung'),
                ("insert into schule.reise_stadt (art, land_id, name, breite, laenge, geonames_id, reihenfolge) values ('reserve', 1, 'x', 0, 0, 3489577, 99);", 'schon vergeben'),
                ("update schule.einheit set status = 'geprueft' where id = 304; update schule.einheit set inhalt = jsonb_set(inhalt, '{etappen}', (inhalt->'etappen') || '[{\"lernziel\": \"graph\"}]') where id = 304; update schule.einheit set status = 'freigegeben' where id = 304;", 'Teilstand'),
                ("update schule.einheit set inhalt = inhalt #- '{etappen,2}', status = 'geprueft' where id = 93;", 'Anker trapez')):
            o = meldung(pg.sql(vor + f'\ndo $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', 'LUECKEN58 ABBRUCH'))
            assert text in o, (text, o[:500])
            if text in ('offene Test-Sitzung', 'schon vergeben'):
                mp = meldung(pg.sql(vor + f'\ndo $rbpaket$ begin execute $rbpaketinhalt${probe}$rbpaketinhalt$; end $rbpaket$;', 'L58 PROBELAUF NICHT bestanden'))
                assert text in mp and len(mp) < 600, mp
        assert w(pg, KT.ZAEHLEN) == z0
        print('erwarteter Übergang Thema 99 -> Probe bestanden, je Kind berichtet; anderer Wechsel (wieder offen) -> Probe NICHT bestanden (unter 600 Zeichen) und Einspielen Abbruch; Negativfälle: Abbruch ohne Änderung')
        # 5. Einspielen – mit erwartetem Übergang: Kind 2 hat Thema 99 ganz, Flugtest bestanden (Gegenprüfung 1359: Regression Landung zwischen Erst- und Zweitlauf)
        pg.sql("insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values (2, 93, 'dreieck', true, now()), (2, 93, 'trapez', true, now());"
               "update schule.route set status = 'fertig' where lernender_id = 2 and block_id = 8;")
        alt_fb = w(pg, "select md5(string_agg(x::text, '|' order by aufgabe_id, nr)) from schule.aufgabe_fehlbild x;")
        out = pg.paket(einsp)
        assert 'LUECKEN58 eingespielt' in out, out[-800:]
        n_fb = sum(len(a['fb']) for e in et for a in e['aufgaben'])
        assert w(pg, "select count(*) from schule.aufgabe where id > 100;") == '150'
        assert w(pg, "select count(*) from schule.aufgabe_fehlbild where aufgabe_id > 100;") == str(n_fb)
        assert w(pg, "select count(*) from schule.aufgabe_regel;") == '0'
        assert w(pg, "select string_agg(variante_gruppe || ':' || n, ',' order by variante_gruppe) from (select variante_gruppe, count(*) n from schule.aufgabe where id > 100 group by 1) q;") \
            == 'faktor:30,graph:30,herleiten:30,verhaeltnis:30,zahlenfolge:30'
        assert w(pg, "select md5(string_agg(x::text, '|' order by aufgabe_id, nr)) from schule.aufgabe_fehlbild x where aufgabe_id <= 100;") == alt_fb

        def folge(e):
            return w(pg, f"select string_agg(x->>'lernziel', ',' order by o) from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') with ordinality q(x, o) where e.id = {e};")
        assert folge(44) == 'a1,a2,sach,zahlenfolge', folge(44)
        assert folge(67) == 'einheit,dreisatz,geschickt,verhaeltnis,sach,aenderung', folge(67)
        assert folge(304) == 'erkennen,vervielfachen,pruefen,graph,faktor', folge(304)
        assert folge(93) == 'parallelogramm,dreieck,trapez,herleiten,rueckwaerts', folge(93)

        def pj(e):
            return json.loads(w(pg, f"select coalesce(inhalt#>'{{bewertung,pflicht_je_schulart}}', 'null') from schule.einheit where id = {e};"))
        assert pj(44) is None
        p67 = pj(67)
        assert p67['rs_I'] == ['einheit', 'dreisatz', 'geschickt', 'verhaeltnis', 'sach'] == p67['rs_II_III'] and 'verhaeltnis' not in p67['gym_by'] \
            and 'verhaeltnis' not in p67['myp_standard'] and p67['myp_standard'][-1] == 'aenderung', p67
        p304 = pj(304)
        assert p304['rs_I'] == ['erkennen', 'vervielfachen', 'pruefen', 'graph', 'faktor'] == p304['rs_II_III'] and set(p304) == {'rs_I', 'rs_II_III'}, p304
        p93 = pj(93)
        assert p93 == {'gym_by': ['parallelogramm', 'dreieck', 'trapez', 'herleiten']}, p93
        # Pflicht je Kind (echte Funktion pflicht_lernziele): Gruppe -> Etappe
        for kind, e, soll in ((2, 44, 'a1,a2,sach'), (2, 304, 'erkennen,vervielfachen,pruefen'), (1, 304, 'erkennen,vervielfachen,pruefen,graph,faktor'),
                              (3, 304, 'erkennen,vervielfachen,pruefen,graph,faktor'), (2, 67, 'einheit,dreisatz,geschickt,sach'),
                              (1, 67, 'einheit,dreisatz,geschickt,verhaeltnis,sach'), (2, 93, 'parallelogramm,dreieck,trapez,herleiten'),
                              (1, 93, 'parallelogramm,dreieck,trapez')):
            ist = w(pg, f"select array_to_string(schule.pflicht_lernziele({kind}, {e}), ',');")
            assert sorted(ist.split(',')) == sorted(soll.split(',')), (kind, e, ist, soll)
        assert w(pg, "select string_agg(lernziel || ':' || reihenfolge, ',' order by reihenfolge) from schule.reise_stadt where land_id = 4;") == \
            'parallelogramm:1,dreieck:2,trapez:3,herleiten:4,rueckwaerts:5'
        assert w(pg, "select string_agg(lernziel || ':' || reihenfolge, ',' order by reihenfolge) from schule.reise_stadt where land_id = 3;") == \
            'erkennen:1,vervielfachen:2,pruefen:3,graph:4,faktor:5'
        assert w(pg, "select string_agg(name, ',' order by name) from schule.reise_stadt where lernziel in ('zahlenfolge', 'graph', 'faktor', 'verhaeltnis', 'herleiten');") \
            == 'Ambato,Biel/Bienne,Holguín,Mandeville,Port Antonio'
        assert w(pg, "select count(*) from schule.reise_abweichung where thema_id in (18, 26, 276, 99);") == '0'
        assert w(pg, "select string_agg(eintrag_id || ':' || coalesce(array_to_string(etappen, '+'), ''), ',' order by eintrag_id) from schule.zuordnung;") == '31:a1,85:parallelogramm+dreieck+trapez,572:'
        assert w(pg, "select count(*) from schule.einheit where status = 'freigegeben';") == '6'
        ls = w(pg, "select string_agg(lernender_id || ':' || lernziel || ':' || pflicht, ',' order by lernender_id, lernziel) from schule.lernziel_stand where lernziel in ('herleiten', 'graph', 'faktor', 'verhaeltnis', 'zahlenfolge');")
        assert ls == '1:faktor:true,1:graph:true,1:herleiten:false,1:verhaeltnis:true,2:faktor:false,2:graph:false,2:herleiten:true,2:verhaeltnis:false,2:zahlenfolge:false,3:verhaeltnis:true', ls
        print(f'Einspielen: 150 Aufgaben, {n_fb} Fehlbilder, keine Regeln, Etappen an der Stelle, Pflicht je Gruppe (auch ohne pflicht_je_schulart), Städte nachgerückt, Pflicht je Kind richtig, Zuordnung unverändert')
        # 5b. REGULÄRER LERNFORTSCHRITT nach dem Ersteinspielen: Kind 2 landet herleiten (Auskunft nachtrag / bereit / offen leer)
        assert json.loads(w(pg, "select schule.test_bereit(2, 93)::text;"))['test_bereit'] is False
        pg.sql("insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values (2, 93, 'herleiten', true, now());")
        tb = json.loads(w(pg, "select schule.test_bereit(2, 93)::text;"))
        assert tb['test_bereit'] is True and tb['test_art'] == 'nachtrag' and tb['offene_etappen'] == [], tb
        # 6. zweiter Lauf (Probe UND Einspieldatei im Zustand „neu“ nach der Landung: bestehen, erworbenen Stand bewahren)
        z2 = w(pg, KT.ZAEHLEN)
        zk2 = w(pg, "select count(*) || ':' || coalesce(md5(string_agg(x::text, '|' order by x::text)), '') from schule.karte_stand x;")
        m = meldung(pg.paket(probe, 'L58 PROBELAUF bestanden'))
        assert 'Zustand neu' in m and 'wieder offen 0' in m and len(m) < 600, m
        assert w(pg, "select count(*) || ':' || coalesce(md5(string_agg(x::text, '|' order by x::text)), '') from schule.karte_stand x;") == zk2
        out = pg.paket(einsp)
        assert 'LUECKEN58 schon eingespielt, nichts geändert' in out and w(pg, KT.ZAEHLEN) == z2
        assert w(pg, "select count(*) || ':' || coalesce(md5(string_agg(x::text, '|' order by x::text)), '') from schule.karte_stand x;") == zk2   # Landung bleibt erhalten
        m = meldung(pg.paket(probe, 'L58 PROBELAUF bestanden'))
        assert 'Zustand neu' in m, m
        print('Zweiter Lauf (beide Fassungen): „schon eingespielt, nichts geändert“, Zählungen gleich')
    finally:
        pg.ende()


def main():
    probe, einsp, et = teil1()
    teil2(probe, einsp, et)
    print('OK')


if __name__ == '__main__':
    main()
