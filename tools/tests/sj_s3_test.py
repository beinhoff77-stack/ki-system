"""Test für SJ-S3 „Prozent überall“ (schuljahr_stand mit schularten): tools/tests/sj_s3_einspielen.py, Migration 20261201_sj_s3_prozent_alle.sql,
Pakete tools/tests/aus/sj_s3_*.sql.

Teil 1 (immer): Pakete und Migration auf dem Stand, Migration = Einspiel-Datei, SJ-S-Migration unverändert, alter Funktionskörper aus dem Repo
  nachgerechnet, kein DROP/DELETE/BEGIN/COMMIT, eine do-Anweisung, keine Namen/Schlüssel.
Teil 2 (nur mit lokalem Postgres; NACHBAU, NICHT die echte Datenbank, erfundene Daten: Kind 1, Kind 2, Testkind, …):
  thema_stufe und Hilfsfunktionen aus den Migrationen nachgebaut (lb3 + Nachbesserung + TL-S + TL-S 6 + LZ-S + ZP-S), schuljahr_fluege/_stand aus SJ-S.
  Probelauf (execute und direkt) rollt alles zurück; Einspielen; zweiter Lauf ändert nichts; Probelauf nach dem Einspielen;
  klassen vorher = nachher für alle Lernenden (byte-gleich), neues Feld eigene Schulart = klassen; Regeln (fremde Schulart, Zusatz, Gruppe,
  ohne Inhalt, ohne Pflicht-Etappen -> prozent null, fertig mit allen Etappen, MYP); Plausi-SELECT = Funktion; Laufzeit gemessen;
  Abbruchfälle (anderer md5, fremde Hilfsfunktion, Zwischenzustand) ohne Änderung.
Aufruf: python3 -I tools/tests/sj_s3_test.py   (endet mit OK)
"""
import json
import random
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import sj_s3_einspielen as E  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/sj_s3_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'sj_s3_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'sj_s3_einspielen.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp
    assert 'PROBELAUF bestanden' in probe and 'PROBELAUF' not in einsp and 'SJ-S3 eingespielt' in einsp and 'schon eingespielt, nichts geändert' in einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', code), 'kein BEGIN/COMMIT'
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b', code), 'kein DROP/DELETE'
        assert ' exception when ' not in code.lower()
        assert code.strip().startswith('do $sj3$') and code.strip().endswith('end $sj3$;'), 'eine do-Anweisung = eine Transaktion'
        assert "perform set_config('lock_timeout', '3s', true)" in code
    for f in ('sj_s3_md5_lesen.sql', 'sj_s3_plausi.sql'):
        code = '\n'.join(z for z in (AUS / f).read_text(encoding='utf-8').split('\n') if not z.lstrip().startswith('--'))
        assert re.match(r'\s*(select|with)\b', code) and not re.search(r'(?i)\b(insert|update|delete|drop|create|alter|perform|do)\b', code), f
    alt = subprocess.run(['git', 'show', 'origin/lernen-app:supabase/migrations/20261127_sj_s_schuljahr.sql'], capture_output=True, cwd=str(WURZEL), check=True).stdout
    assert E.SJ_MIGRATION.read_bytes() == alt
    st = E.stand()
    assert st['ss'][0] == 'f65ea53a8b5dfb2a96cb6fd30ed5fb31' and st['ss'][0] in einsp and st['ss'][1] in einsp and st['fa'] in probe
    # Rechentext: dieselben Bausteine wie SJ-S (je Klasse)
    for stelle in ("'etappen', jsonb_build_object('gesamt', p.e, 'gelandet', p.g, 'offen', p.e - p.g)", "'prozent', case when p.e > 0 then round(100.0 * p.g / p.e)::int end",
                   "'ring', jsonb_build_object('kann', p.kann, 'wdh', p.wdh, 'an', p.g - p.kann - p.wdh)"):
        assert stelle in E.stand_alt() and stelle in E.SS_BODY, stelle
    alles = einsp + probe + (WURZEL / 'tools/tests/sj_s3_einspielen.py').read_text(encoding='utf-8')
    assert not re.search(r'(?i)(eyJ[a-z0-9]{20}|sk-[a-z0-9]{20}|service_role)', alles)
    print('Teil 1 bestanden: Pakete auf dem Stand, alter md5 aus dem Repo, eine do-Anweisung, kein DROP/DELETE, SELECT-Dateien nur lesend')
    return probe, einsp


# ---------- Nachbau ----------
def auszug(datei, anfang):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(anfang)
    m = re.compile(r'as (\$[a-z_]*\$)').search(s, i)
    q = m.group(1)
    j = s.index(q, m.end())
    return s[i:j + len(q)] + ';'


def rep(b, a, n):
    assert b.count(a) == 1, a[:80]
    return b.replace(a, n)


def thema_stufe():
    b = auszug('20261120_lb3_kann_wiederholen.sql', 'create or replace function schule.thema_stufe(')
    b = rep(b, "'rueckreise', v_rr, 'test_offen', v_test,", "'hinweis', case when v_ges = 'komplett' and v_wo > 0 then 'rueckfall' end, 'rueckreise', v_rr, 'test_offen', v_test,")
    b = rep(b, "or exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_l and s.einheit_id = v_e and s.status = 'fehler')",
            "or exists (select 1 from schule.lernziel_stand s where s.lernender_id = p_l and s.einheit_id = v_e and s.pflicht /* TL-S: nur Pflicht */ and s.status = 'fehler')")
    b = rep(b, "or (v_n > 0 and v_gel = v_n and not exists",
            "or (v_n > 0 and v_gel = v_n and coalesce(cardinality(schule.pflicht_lernziele(p_l, v_e)), 1) > 0 /* TL-S: ohne Pflicht kein Zwangstest */ and not exists")
    b = rep(b, "    select count(*) into v_n from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where e.id = v_e;",
            "    v_n := cardinality(schule.stufe_etappen(p_l, v_e)); -- TL-S 6: Etappen der Regel")
    b = rep(b, "       and k.lernziel in (select x->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where e.id = v_e);",
            "       and k.lernziel = any(schule.stufe_etappen(p_l, v_e)); -- TL-S 6")
    b = rep(b, "v_implan boolean; v_stufe text;", "v_implan boolean; v_stufe text; v_et text[]; -- LZ-S\n  v_zp boolean := false; -- ZP-S")
    b = rep(b, "v_n := cardinality(schule.stufe_etappen(p_l, v_e)); -- TL-S 6: Etappen der Regel",
            "v_zp := schule.zusatz_eingeplant(p_l, p_thema);   -- ZP-S\n    v_et := case when v_zp then schule.etappen_alle(v_e) else schule.stufe_etappen(p_l, v_e) end; v_n := cardinality(v_et);")
    b = rep(b, "and k.lernziel = any(schule.stufe_etappen(p_l, v_e)); -- TL-S 6", "and k.lernziel = any(v_et); -- TL-S 6 (LZ-S)")
    b = rep(b, "'test_offen', v_test, 'ohne_test', v_ges = 'wiederholen');",
            "'test_offen', v_test, 'ohne_test', v_ges = 'wiederholen')\n    || case when v_zp then jsonb_build_object('zusatz', true, 'zusatz_eingeplant', true,\n"
            "         'zusatz_geschafft', exists (select 1 from schule.zusatz_geschafft z where z.lernender_id = p_l and z.thema_id = p_thema)) else '{}'::jsonb end; -- ZP-S")
    return b


def nachbau_schema():
    f = [auszug('20261123_tl_s_teilung.sql', 'create or replace function schule.kind_zweig('),
         auszug('20261123_tl_s_teilung.sql', 'create or replace function schule.kind_gruppe('),
         auszug('20261123_tl_s_teilung.sql', 'create or replace function schule.pflicht_schluessel('),
         auszug('20261126_lz_s_ladezeit.sql', 'create or replace function schule.pflicht_lernziele('),
         auszug('20261126_lz_s_ladezeit.sql', 'create or replace function schule.stufe_etappen('),
         auszug('20261126_lz_s_ladezeit.sql', 'create or replace function schule.thema_jahrgang('),
         auszug('20261120_lb3_kann_wiederholen.sql', 'create or replace function schule.thema_einheit('),
         auszug('20261119_la_4_kann_schon_fluege.sql', 'create or replace function schule.thema_kann_schon('),
         auszug('20261120_lb3_kann_wiederholen.sql', 'create or replace function schule.thema_kann_wdh('),
         auszug('20261116_w150_r3_wiederholung_lerntage.sql', 'create or replace function schule.karte_faellig('),
         auszug('20261119_la_4_kann_schon_fluege.sql', 'create or replace function schule.karte_wdh_in('),
         auszug('20261120_lb3_kann_wiederholen.sql', 'create or replace function schule.karte_sicher('),
         auszug('20261126_zp_s_zusatz_plan.sql', 'create or replace function schule.etappen_alle('),
         auszug('20261114_w150_jahrgang_plan_inhalte.sql', 'create or replace function schule.ist_plan('),
         auszug('20261126_zp_s_zusatz_plan.sql', 'create or replace function schule.zusatz_eingeplant('),
         thema_stufe(),
         auszug('20261127_sj_s_schuljahr.sql', 'create or replace function schule.schuljahr_fluege('),
         auszug('20261127_sj_s_schuljahr.sql', 'create or replace function schule.schuljahr_stand(')]
    return """
do $r$ begin
  if not exists (select 1 from pg_roles where rolname = 'anon') then create role anon; end if;
  if not exists (select 1 from pg_roles where rolname = 'authenticated') then create role authenticated; end if;
end $r$;
create schema schule;
create table schule.lernender (id bigint primary key, schulart text not null default 'gym_by', klasse int, zweig text, ist_test boolean not null default false,
  zeitzone text default 'Europe/Berlin', aktiv boolean default true);
create table schule.thema (id bigint primary key, fach text, unterthema text, zusatz text[], klasse_fest jsonb);
create table schule.block (id bigint primary key, stadt text);
create table schule.block_thema (block_id bigint, thema_id bigint, primary key (block_id, thema_id));
create index on schule.block_thema (thema_id);
create table schule.einheit (id bigint primary key, thema_id bigint, block_id bigint, inhalt jsonb, status text default 'freigegeben', version int default 1);
create index on schule.einheit (thema_id);
create table schule.quelle (id bigint primary key, aktiv boolean, rolle text, schulart text, jahr_von int);
create table schule.eintrag (id bigint primary key, quelle_id bigint, archiviert boolean default false);
create table schule.zuordnung (eintrag_id bigint, thema_id bigint);
create index on schule.zuordnung (thema_id, eintrag_id);
create table schule.route (id bigserial primary key, lernender_id bigint, block_id bigint, art text default 'normal', status text default 'offen',
  ausgelassen bigint[] default '{}', kann_schon boolean default false, kann_schon_themen bigint[] default '{}', kann_wdh_themen bigint[] default '{}',
  geaendert_von text, revision int default 1);
create index on schule.route (lernender_id);
create table schule.karte_stand (lernender_id bigint not null, einheit_id bigint not null, lernziel text not null,
  serie smallint not null default 0, richtig int not null default 0, falsch int not null default 0, sitzt boolean not null default false, sitzt_am timestamptz,
  wdh_stufe smallint not null default 0, faellig_am timestamptz, zuletzt timestamptz, schwer_ok boolean not null default false, wdh_fehler smallint not null default 0,
  wdh_ab timestamptz, wdh_lerntage smallint, eigene_loesungen int not null default 0, typen text[] not null default '{}', folge int not null default 0,
  fehler_folge int not null default 0, gesetzt_am timestamptz, gesetzt_von text, wdh_gesetzt_am timestamptz, misch_ok_am timestamptz, geoeffnet_am timestamptz,
  primary key (lernender_id, einheit_id, lernziel));
create table schule.testsitzung (id bigserial primary key, lernender_id bigint, einheit_id bigint, status text, art text, ergebnis text, abgeschlossen_am timestamptz);
create table schule.lernziel_stand (lernender_id bigint, einheit_id bigint, lernziel text, status text, pflicht boolean default true);
create table schule.aufgabe (id bigint primary key, einheit_id bigint, variante_gruppe text);
create table schule.misch_ausgabe (lernender_id bigint, aufgabe_id bigint, ausgegeben_am timestamptz, eingeloest_am timestamptz);
create table schule.versuch (id bigserial primary key, lernender_id bigint, aufgabe_id bigint, testsitzung_id bigint, richtig boolean, misch boolean, am timestamptz);
create table schule.lerntag (lernender_id bigint, fach text, datum date, zeitzone text);
create table schule.zusatz_geschafft (lernender_id bigint, thema_id bigint);
""" + '\n'.join(f) + '\n'


def daten(seed=7, n_themen=170):
    """Erfundene Daten: Themen 5–10 in drei Schularten, Quellen, Einheiten mit Pflichtlisten, Karten und Plan je Kind."""
    rnd = random.Random(seed)
    z = []
    q = {}
    qid = 0
    for sa in ('gym_by', 'rs_by', 'ib_myp'):
        for j in (range(1, 6) if sa == 'ib_myp' else range(5, 11)):
            qid += 1; q[(sa, j)] = qid
            z.append(f"insert into schule.quelle values ({qid}, true, 'basis', '{sa}', {j});")
    qid += 1; z.append(f"insert into schule.quelle values ({qid}, true, 'ergaenzung', 'rs_by', 9);"); q_erg = qid
    qid += 1; z.append(f"insert into schule.quelle values ({qid}, false, 'basis', 'rs_by', 6);"); q_inaktiv = qid
    eid = 0
    themen = []
    for t in range(1, n_themen + 1):
        g = 5 + t % 6
        r = None if t % 11 == 0 else min(10, g + (1 if t % 3 == 0 else 0))
        m = g - 5 if g >= 6 and t % 7 != 0 else None
        kf = {}
        if m is not None: kf['ib_myp'] = m
        if t % 13 == 0: kf['rs_by'] = 8; r_basis = False            # nur klasse_fest in RS: keine Basis -> Zusatz
        else: r_basis = r is not None
        if t % 17 == 0: kf['gym_by'] = 10                              # klasse_fest übersteuert Gym
        zus = "array['rs_II_III']" if t % 9 == 0 else "array['myp_standard']" if t % 10 == 0 else "array['gym_by']" if t % 23 == 0 else 'null'
        z.append(f"insert into schule.thema values ({t}, 'Mathematik', 'Thema {t}', {zus}, {sq(json.dumps(kf)) if kf else 'null'});")
        z.append(f"insert into schule.block values ({t}, 'Ort {t}'); insert into schule.block_thema values ({t}, {t});")
        eid += 1; z.append(f"insert into schule.eintrag values ({eid}, {q[('gym_by', g)]}, {str(t % 29 == 0).lower()}); insert into schule.zuordnung values ({eid}, {t});")
        if m is not None and t % 4 != 0:                               # MYP-Basisquelle nur für einen Teil (Rest: nur klasse_fest -> Zusatz)
            eid += 1; z.append(f"insert into schule.eintrag values ({eid}, {q[('ib_myp', m)]}); insert into schule.zuordnung values ({eid}, {t});")
        if r_basis:
            eid += 1; z.append(f"insert into schule.eintrag values ({eid}, {q[('rs_by', r)]}); insert into schule.zuordnung values ({eid}, {t});")
        if t % 19 == 0:
            eid += 1; z.append(f"insert into schule.eintrag values ({eid}, {q_erg}); insert into schule.zuordnung values ({eid}, {t});")
            eid += 1; z.append(f"insert into schule.eintrag values ({eid}, {q_inaktiv}); insert into schule.zuordnung values ({eid}, {t});")
        if t % 8 == 0:
            continue                                                    # Thema ohne Inhalt („kommt bald“)
        n = 3 + t % 7
        lz = [f'T{t}L{i}' for i in range(n)]
        bew = {}
        if t % 4 == 0: bew['lernziele_pflicht'] = lz[:-1]
        if t % 5 == 0: bew['pflicht_je_schulart'] = {'rs_I': lz[:2], 'rs_II_III': lz[:1], 'myp_standard': lz[1:]}
        if t % 31 == 0: bew['pflicht_je_schulart'] = {'gym_by': []}     # ausdrücklich leer: keine Pflicht-Etappe für Gym
        inhalt = {'etappen': [{'lernziel': x, 'titel': x} for x in lz] if t % 37 else [], 'bewertung': bew}
        z.append(f"insert into schule.einheit values ({t}, {t}, {t}, {sq(json.dumps(inhalt))}, 'freigegeben', 2);")
        if t % 6 == 1:
            z.append(f"insert into schule.einheit values ({1000 + t}, {t}, {t}, '{{\"etappen\": []}}', 'entwurf', 3);")
        themen.append((t, g, lz))
    kinder = [(1, 'gym_by', 8, None, False), (2, 'gym_by', 5, None, False), (3, 'rs_by', 7, 'rs_II_III', True), (4, 'ib_myp', 9, None, False),
              (5, 'gym_by', None, None, False), (6, 'rs_by', 10, None, False)]
    for l, sa, kl, zw, test in kinder:
        z.append(f"insert into schule.lernender (id, schulart, klasse, zweig, ist_test) values ({l}, '{sa}', {kl if kl else 'null'}, {sq(zw) if zw else 'null'}, {str(test).lower()});")
        bis = kl or 7
        for t, g, lz in themen:
            if g <= bis or rnd.random() < 0.08:
                if rnd.random() < 0.55:
                    for x in lz:
                        w = rnd.random()
                        if w < 0.6:
                            z.append(f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, misch_ok_am) values "
                                     f"({l}, {t}, '{x}', true, now() - interval '{rnd.randint(2, 60)} days', {rnd.choice([0, 1, 4, 5])}, "
                                     f"{'now()' if rnd.random() < 0.3 else 'null'});")
                        elif w < 0.75:
                            z.append(f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, richtig, falsch) values "
                                     f"({l}, {t}, '{x}', false, {'now()' if rnd.random() < 0.3 else 'null'}, 2, 1);")
                if rnd.random() < 0.5:
                    st = rnd.choice(['offen', 'offen', 'fertig', 'entfernt'])
                    ks = f"array[{t}]::bigint[]" if rnd.random() < 0.1 else "'{}'"
                    kw = f"array[{t}]::bigint[]" if rnd.random() < 0.08 else "'{}'"
                    au = f"array[{t}]::bigint[]" if rnd.random() < 0.05 else "'{}'"
                    z.append(f"insert into schule.route (lernender_id, block_id, art, status, kann_schon_themen, kann_wdh_themen, ausgelassen) values "
                             f"({l}, {t}, 'normal', '{st}', {ks}, {kw}, {au});")
                if rnd.random() < 0.03:
                    z.append(f"insert into schule.route (lernender_id, block_id, art, status) values ({l}, {t}, 'rueckreise', 'offen');")
            elif rnd.random() < 0.15:
                z.append(f"insert into schule.route (lernender_id, block_id, art, status) values ({l}, {t}, 'normal', 'offen');")   # geplant, nicht begonnen
        z.append(f"insert into schule.testsitzung (lernender_id, einheit_id, status, art) values ({l}, {themen[3][0]}, 'laeuft', 'blocktest');")
    z.append("analyze;")
    return '\n'.join(z)


def sq(s):
    return "'" + s.replace("'", "''") + "'"


def text(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


FN = [E.SS, E.GR, E.FA, E.SF]
LERNENDE = (1, 2, 3, 4, 5, 6)


def katalog(pg):
    return text(pg, ' union all '.join(f"select coalesce((select md5(prosrc) || '|' || coalesce(proacl::text, '') from pg_proc where oid = to_regprocedure('{f}')), 'fehlt')"
                                       for f in FN) + ";")


def staende(pg):
    return {l: json.loads(text(pg, f'select schule.schuljahr_stand({l});')) for l in LERNENDE}


def messen(pg, ausdruck, runden=5):
    """Mittel in ms je Abruf über alle Lernenden (nach einem Aufwärm-Durchgang)."""
    werte = []
    for l in LERNENDE:
        r = text(pg, f"""create temp table if not exists mz (ms float8);
truncate mz;
do $m$ declare t timestamptz; v jsonb; begin
  v := {ausdruck.format(l=l)};
  for i in 1 .. {runden} loop t := clock_timestamp(); v := {ausdruck.format(l=l)}; insert into mz values (extract(epoch from clock_timestamp() - t) * 1000); end loop;
end $m$;
select round(avg(ms)::numeric, 2) from mz;""")
        werte.append(float(r.split('\n')[-1]))
    return werte


def aufrufe(pg, l):
    """thema_stufe-Aufrufe je Abruf: bisher je Thema der Klassen −1/+1 der eigenen Schulart; neu je Thema mit stufe (nur dann gerufen)."""
    r = text(pg, f"""select (select count(distinct thema_id) from schule.schuljahr_fluege_alle({l}) where alt),
       (select count(distinct thema_id) from schule.schuljahr_fluege_alle({l}) where stufe is not null),
       (select count(distinct thema_id) from schule.schuljahr_fluege_alle({l}) where mit_einheit),
       (select count(*) from schule.schuljahr_fluege_alle({l}));""")
    return tuple(int(x) for x in r.split('|'))


def stufe_ms(pg):
    """Mittlere Kosten eines thema_stufe-Aufrufs im Nachbau (alle Kinder × Themen mit Inhalt)."""
    r = text(pg, """create temp table if not exists mz2 (ms float8, n int);
truncate mz2;
do $m$ declare t timestamptz; n int; begin
  t := clock_timestamp();
  select count(schule.thema_stufe(l.id, e.thema_id)) into n from schule.lernender l, schule.einheit e where e.status = 'freigegeben';
  insert into mz2 values (extract(epoch from clock_timestamp() - t) * 1000, n);
end $m$;
select round((ms / n)::numeric, 2) from mz2;""")
    return float(r.split('\n')[-1])


def regeln(pg, neu):
    """Regeln am erfundenen Bestand, unabhängig nachgerechnet (Python, aus den Tabellen)."""
    # unabhängige Gegenrechnung des Nenners je Schulart/Klasse (Pflicht-Flüge mit Inhalt, Etappen gesamt)
    zeilen = text(pg, """
select t.id, coalesce(t.zusatz::text, ''), schule.thema_jahrgang(t.id)::text, coalesce(e.id::text, ''),
       coalesce(jsonb_array_length(e.inhalt->'etappen'), 0),
       coalesce((select string_agg(distinct q.schulart, ',') from schule.zuordnung z join schule.eintrag x on x.id = z.eintrag_id join schule.quelle q on q.id = x.quelle_id
                  where z.thema_id = t.id and q.aktiv and q.rolle = 'basis' and not x.archiviert), '')
  from schule.thema t left join schule.einheit e on e.id = schule.thema_einheit(t.id) order by t.id;""").split('\n')
    themen = []
    for z in zeilen:
        tid, zus, jg, e, n, basis = z.split('|')
        themen.append((int(tid), zus.strip('{}').split(',') if zus else [], json.loads(jg), bool(e), int(n), basis.split(',') if basis else []))
    gruppe = {(1, 'gym_by'): 'gym_by', (1, 'rs_by'): 'rs_I', (1, 'ib_myp'): 'myp_standard', (3, 'rs_by'): 'rs_II_III', (3, 'gym_by'): 'gym_by', (3, 'ib_myp'): 'myp_standard'}
    gruppe.update({(4, 'ib_myp'): 'myp_standard', (4, 'gym_by'): 'gym_by', (4, 'rs_by'): 'rs_I'})
    for l in (1, 3, 4):
        for sa in ('gym_by', 'rs_by', 'ib_myp'):
            sj = neu[l]['schularten'][sa]
            assert sj['gruppe'] == gruppe[(l, sa)] and sj['eigen'] == (sa == neu[l]['schulart'])
            ks = {k['klasse']: k for k in sj['klassen']}
            assert set(range(6 if sa == 'ib_myp' else 5, 11)) <= set(ks), (l, sa, sorted(ks))
            for kl, k in ks.items():
                plus = 5 if sa == 'ib_myp' else 0
                alle = [t for t in themen if sa in t[2] and t[2][sa] is not None and t[2][sa] + plus == kl]
                pfl = [t for t in alle if sa in t[5] and gruppe[(l, sa)] not in t[1]]     # Basisquelle auch für IB (Urteil 1314)
                mit = [t for t in pfl if t[3]]
                assert k['lehrplan']['fluege'] == len(alle) and k['lehrplan']['pflicht'] == len(pfl), (l, sa, kl, k['lehrplan'], len(alle), len(pfl))
                assert k['lehrplan']['ohne_inhalt'] == sum(1 for t in alle if not t[3])
                assert k['lehrplan']['ohne_basisquelle'] == sum(1 for t in alle if sa not in t[5])
                assert k['fluege']['gesamt'] == len(mit), (l, sa, kl, k['fluege'], len(mit))
                assert k['etappen']['gesamt'] == sum(t[4] or 1 for t in mit), (l, sa, kl)
                assert k['zusatz']['fluege']['gesamt'] == sum(1 for t in alle if t[3]) - len(mit)
                assert (k['prozent'] is None) == (k['etappen']['gesamt'] == 0)
                if sa == 'ib_myp': assert k['myp_jahr'] == kl - 5
                else: assert k['myp_jahr'] is None
                assert k['haupt'] == (kl == neu[l]['klasse'])
    # fertig zählt mit allen Etappen: ein Flug, für den Kind 1 „kann schon“ gesetzt ist, zählt in jeder Schulart voll
    pg.sql("insert into schule.route (lernender_id, block_id, art, status, kann_schon_themen) values (1, 22, 'normal', 'offen', array[22]::bigint[]);")
    jg = json.loads(text(pg, 'select schule.thema_jahrgang(22);'))
    n22 = int(text(pg, "select jsonb_array_length(inhalt->'etappen') from schule.einheit where id = 22;"))
    x = text(pg, "select string_agg(schulart || ':' || etappen || ':' || gelandet || ':' || fertig, ',' order by schulart) from schule.schuljahr_fluege_alle(1) where thema_id = 22;")
    assert all(f.endswith(f':{n22}:{n22}:true') for f in x.split(',')) and len(x.split(',')) == len([s for s in jg if s in ('gym_by', 'rs_by', 'ib_myp')]), (x, jg)
    pg.sql("delete from schule.route where lernender_id = 1 and block_id = 22 and kann_schon_themen = array[22]::bigint[];")  # nur im Nachbau
    # Kind ohne Klasse: klassen über 5–10 (wie bisher), haupt null
    assert all(k['haupt'] is None for k in neu[5]['klassen']) and neu[5]['klasse'] is None
    print('Regeln bestanden: Gruppe je Schulart (eigene: Gruppe des Kindes; fremde: gym_by/rs_I/myp_standard), Lehrplan-Menge = App-Menge,'
          ' Pflicht = Basis-Quelle der Schulart ohne Zusatz der Gruppe, Inhalt nötig, prozent null ohne Etappen, fertig = alle Etappen in jeder Schulart, MYP')


def k_lp(neu, l, sa, kl):
    return next(k for k in neu[l]['schularten'][sa]['klassen'] if k['klasse'] == int(kl))['lehrplan']


def plausi(pg, neu):
    sql = (AUS / 'sj_s3_plausi.sql').read_text(encoding='utf-8')
    for l in (1, 3, 4):
        r = text(pg, sql.replace('select 0::bigint as kind', f'select {l}::bigint as kind')).split('\n')
        for z in r:
            sa, gr, kl, myp, app, ohne, ohne_b, pf, fe, zus, eg, el, pz, heute = z.split('|')
            assert int(ohne_b) == k_lp(neu, l, sa, kl)['ohne_basisquelle']
            k = next(k for k in neu[l]['schularten'][sa]['klassen'] if k['klasse'] == int(kl))
            assert int(app) == k['lehrplan']['fluege'] and int(pf) == k['fluege']['gesamt'] and int(fe) == k['fluege']['fertig']
            assert int(eg) == k['etappen']['gesamt'] and int(el) == k['etappen']['gelandet'] and (pz or None) == (str(k['prozent']) if k['prozent'] is not None else None)
            if heute and sa != 'ib_myp': assert int(heute) == k['prozent']
    print('Plausi-SELECT bestanden: gleiche Zahlen wie das neue Feld (Kind 1, Testkind, IB-Kind)')


def teil2(probe, einsp):
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(bindir)
    try:
        pg.sql(nachbau_schema())
        pg.sql(daten())
        st = E.stand()
        k0 = katalog(pg).split('\n')
        assert [z.split('|')[0] for z in k0] == [st['ss'][0], 'fehlt', 'fehlt', st['sf']], k0
        vorher = staende(pg)
        assert all(v['klassen'] for l, v in vorher.items()), 'Nachbau: jedes Kind hat klassen'
        ms_alt = messen(pg, 'schule.schuljahr_stand({l})')
        # Probelauf zweimal
        out = pg.paket(probe, 'SJ-S3 PROBELAUF bestanden – Änderung angewandt – 6 Lernende geprüft')
        out = pg.sql(probe, 'SJ-S3 PROBELAUF bestanden')
        assert 'Laufzeit schuljahr_stand je Abruf' in out
        assert katalog(pg).split('\n') == k0 and staende(pg) == vorher
        print('Probelauf bestanden (execute und direkt): alles zurückgerollt –', re.search(r'Laufzeit[^–]*', out).group(0).strip())
        # Einspielen
        out = pg.paket(einsp)
        assert 'SJ-S3 eingespielt' in out, out
        k1 = katalog(pg).split('\n')
        assert [z.split('|')[0] for z in k1] == [st['ss'][1], st['gr'], st['fa'], st['sf']], k1
        assert k1[0].split('|')[1] == k0[0].split('|')[1], 'Rechte von schuljahr_stand unverändert'
        assert k1[1].split('|')[1] == '{postgres=X/postgres}' and k1[2].split('|')[1] == '{postgres=X/postgres}', k1
        neu = staende(pg)
        for l in LERNENDE:
            assert json.dumps(neu[l]['klassen'], sort_keys=True) == json.dumps(vorher[l]['klassen'], sort_keys=True)
            rest = {k: v for k, v in neu[l].items() if k != 'schularten'}
            assert rest == vorher[l]
            eig = {k['klasse']: {a: b for a, b in k.items() if a != 'lehrplan'} for k in neu[l]['schularten'][neu[l]['schulart']]['klassen']}
            if neu[l]['schulart'] == 'ib_myp':      # IB: neues Feld verlangt die MYP-Basisquelle, klassen behält die alte Regel -> darf abweichen
                assert any(eig[k['klasse']] != k for k in vorher[l]['klassen']), 'Nachbau soll für IB einen Unterschied zeigen'
                for k in vorher[l]['klassen']:      # Summe Pflicht + Zusatz (alle Flüge mit Inhalt) bleibt gleich
                    e = eig[k['klasse']]
                    assert e['fluege']['gesamt'] + e['zusatz']['fluege']['gesamt'] == k['fluege']['gesamt'] + k['zusatz']['fluege']['gesamt']
                    assert e['fluege']['gesamt'] <= k['fluege']['gesamt']
                continue
            for k in vorher[l]['klassen']:
                assert eig[k['klasse']] == k, (l, k['klasse'])
        print('Einspielen bestanden: klassen und alle übrigen Felder unverändert, eigene Schulart im neuen Feld = klassen (IB-Kind: neues Feld mit MYP-Basisquelle, Abweichung nachvollziehbar)')
        ms_neu = messen(pg, 'schule.schuljahr_stand({l})')
        ms_voll = messen(pg, "(select jsonb_agg(x) from schule.schuljahr_fluege_alle({l}, true) x)")
        ms_schnell = messen(pg, "(select jsonb_agg(x) from schule.schuljahr_fluege_alle({l}, false) x)")
        n = [aufrufe(pg, l) for l in LERNENDE]
        n_alt, n_neu, n_voll = [x[0] for x in n], [x[1] for x in n], [x[2] for x in n]
        ts_ms = stufe_ms(pg)
        print(f'Laufzeit Nachbau (170 Themen, Mittel je Abruf in ms, Kinder 1–6): vorher {ms_alt}; nachher {ms_neu}; '
              f'Zeilen voll {ms_voll} / mit Abkürzung {ms_schnell}')
        print(f'thema_stufe-Aufrufe je Abruf: vorher {n_alt}; nachher {n_neu}; ohne Abkürzung {n_voll}; ein Aufruf im Nachbau ≈ {ts_ms} ms')
        regeln(pg, neu)
        plausi(pg, neu)
        # zweiter Lauf: nichts geändert
        xmin = text(pg, "select string_agg(xmin::text, ',' order by oid) from pg_proc where oid in (" + ','.join(f"to_regprocedure('{f}')" for f in FN[:3]) + ');')
        out = pg.sql(einsp)
        assert 'SJ-S3 schon eingespielt, nichts geändert' in out, out
        assert katalog(pg).split('\n') == k1
        assert text(pg, "select string_agg(xmin::text, ',' order by oid) from pg_proc where oid in (" + ','.join(f"to_regprocedure('{f}')" for f in FN[:3]) + ');') == xmin
        pg.paket(probe, 'SJ-S3 PROBELAUF bestanden – Änderung war schon eingespielt')
        assert katalog(pg).split('\n') == k1
        print('Zweiter Lauf: „schon eingespielt, nichts geändert“ (Katalogzeilen unverändert); Probelauf nach dem Einspielen bestanden')
        global ERGEBNIS
        ERGEBNIS = {'ms_alt': ms_alt, 'ms_neu': ms_neu, 'ms_voll': ms_voll, 'ms_schnell': ms_schnell, 'n_alt': n_alt, 'n_neu': n_neu, 'n_voll': n_voll, 'ts_ms': ts_ms}
    finally:
        pg.ende()
    abbruch(bindir, einsp, probe)


def abbruch(bindir, einsp, probe):
    faelle = [
        ('schuljahr_stand anderer Stand', "do $x$ declare d text := pg_get_functiondef('schule.schuljahr_stand(bigint)'::regprocedure); "
         "begin execute replace(d, 'Zusatz-Flüge zählen nicht mit.', 'Zusatz-Flüge zählen nicht mit!'); end $x$;", 'schuljahr_stand hat nicht den geprüften Stand'),
        ('fremde Hilfsfunktion', "create function schule.schuljahr_gruppe(p_l bigint, p_sa text) returns text language sql as $f$ select 'x' $f$;",
         'schuljahr_gruppe ist vorhanden, aber nicht im neuen Stand'),
        ('Hilfsfunktion mit anderen Parametern', "create function schule.schuljahr_fluege_alle(p_l bigint) returns int language sql as $f$ select 1 $f$;",
         'gibt es mit anderen Parametern'),
        ('Zwischenzustand', "create function schule.schuljahr_gruppe(p_l bigint, p_sa text)\n returns text language sql stable set search_path to ''\nas $function$"
         + E.GR_BODY + "$function$;", 'Zwischenzustand'),
    ]
    for name, vorbereiten, meldung in faelle:
        pg = T.PG(bindir)
        try:
            pg.sql(nachbau_schema())
            pg.sql(daten(n_themen=40))
            pg.sql(vorbereiten)
            k0 = katalog(pg)
            pg.paket(einsp, 'SJ-S3 ABBRUCH – nichts geändert')
            pg.sql(einsp, meldung)
            pg.sql(probe, meldung)
            assert katalog(pg) == k0, name
        finally:
            pg.ende()
    print(f'Abbruchfälle bestanden ({len(faelle)}): anderer md5, fremde Hilfsfunktion, andere Parameter, Zwischenzustand – jeweils nichts geändert')


ERGEBNIS = {}


def main():
    probe, einsp = teil1()
    teil2(probe, einsp)
    print('OK')


if __name__ == '__main__':
    main()
