"""Test für NB-S2 (Nachbessern: wieder offene Lernkarte sitzt nach eigenen richtigen Lösungen in Folge):
tools/tests/nb_s2_einspielen.py, Migration 20261201_nb_s2_nachbessern_drei_in_folge.sql, Pakete tools/tests/aus/nb_s2_*.sql.

Teil 1 (immer): Pakete und Migration auf dem Stand, Migration = Einspiel-Datei, alte NB-S-Migration unverändert, karte_buchen aus dem Repo
  nachgerechnet = Live-md5, je Funktion genau eine Stelle anders, kein DROP/DELETE/BEGIN/COMMIT, keine Namen/Schlüssel.
Teil 2 (nur mit lokalem Postgres; NACHBAU, NICHT die echte Datenbank, erfundene Daten):
  Probelauf (wie der Projektleiter über execute und direkt) rollt alles zurück; Einspielen; zweiter Lauf ändert nichts; Probelauf nach dem Einspielen;
  Verhalten (a) nie gelandet, (b) 3 eigene in Folge, (c) 2 richtig/1 falsch/3 richtig, (d) Tipp und 2. Anlauf, (e) nach Wiederherstellen,
  (f) karte_ziel < 3, Punkt 3 (nachbessern.folge_noetig = Schließregel); Abbruchfälle (h) abweichender md5 je Funktion, alte NB-S-Fassung,
  Zwischenzustand – jeweils ohne Änderung.
Aufruf: python3 -I tools/tests/nb_s2_test.py   (endet mit OK)
"""
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import nb_s2_einspielen as E  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/nb_s2_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'nb_s2_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'nb_s2_einspielen.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp
    assert 'PROBELAUF bestanden' in probe and 'PROBELAUF' not in einsp and 'NB-S2 eingespielt' in einsp and 'schon eingespielt, nichts geändert' in einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', code), 'kein BEGIN/COMMIT'
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b', code), 'kein DROP/DELETE'
        assert ' exception when ' not in code.lower()
        assert code.strip().startswith('do $nbs2$') and code.strip().endswith('end $nbs2$;'), 'eine do-Anweisung = eine Transaktion'
        assert "perform set_config('lock_timeout', '3s', true)" in code
    # alte Datei unverändert gegenüber origin/lernen-app
    alt = subprocess.run(['git', 'show', 'origin/lernen-app:supabase/migrations/20261201_nb_s_nachbessern_drei_in_folge.sql'],
                         capture_output=True, cwd=str(WURZEL), check=True).stdout
    assert E.ALTE_MIGRATION.read_bytes() == alt
    assert '20261201_nb_s_nachbessern_drei_in_folge.sql' in einsp and '1292/1293' in einsp
    # Nachrechnung = Live-Stand; je Funktion genau eine Stelle anders
    kb_a, kb_n = E.karte_buchen_alt(), E.karte_buchen_neu()
    assert E.md5(kb_a) == 'e4c479c2c50b33c73548aa5a94e6ef4c'
    assert kb_n.replace(E.KB_NEU_STELLE, E.KB_ALT_STELLE) == kb_a and kb_n.count('NB-S2') == 2
    assert kb_n.count(E.VTEST_ANKER) == 1, 'VTEST-S-Stelle bleibt genau einmal'
    assert E.wiederherstellen_neu().replace(E.KW_NEU_STELLE, E.KW_ALT_STELLE) == E.wiederherstellen_alt()
    assert E.nachbessern_neu().replace(E.NB_NEU_STELLE, E.NB_ALT_STELLE) == E.nachbessern_alt()
    # Punkt 3: kein zweites least(3, …) in den geänderten Funktionen
    assert 'least(3' not in E.nachbessern_neu() and 'least(3' not in kb_n and E.HF_BODY.count('least(3') == 1
    st = E.stand()
    for a, n in (st['kb'], st['kw'], st['nb']):
        assert a in einsp and n in einsp and a in probe and n in probe
    alles = einsp + probe + (WURZEL / 'tools/tests/nb_s2_einspielen.py').read_text(encoding='utf-8')
    assert not re.search(r'(?i)(eyJ[a-z0-9]{20}|sk-[a-z0-9]{20}|service_role)', alles)
    print('Teil 1 bestanden: Pakete auf dem Stand, karte_buchen-Nachrechnung = Live-md5, je Funktion eine Stelle, alte Migration unverändert')
    return probe, einsp


# ---------- Nachbau ----------
def auszug(datei, anfang, ende='$function$;'):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(anfang)
    j = s.index(ende, s.index('as ', i) + 3)
    return s[i:j + len(ende)]


def ftsp(t):
    return E.rep(t, 'where a.einheit_id = p_einheit and', 'where schule.aufgabe_zaehlt(a) and a.einheit_id = p_einheit and')


def nachbau():
    ft = '20261203_ft_s_form_takt.sql'
    kz = ftsp(auszug('20261116_w150_sitzt_regel_6_mit_schwer.sql', 'create or replace function schule.karte_ziel('))
    kt = ftsp(auszug('20261118_w176_t1_punkteregel.sql', 'create or replace function schule.karte_typen_noetig('))
    ks = ftsp(auszug('20261116_w150_sitzt_regel_6_mit_schwer.sql', 'create or replace function schule.karte_schwer_noetig('))
    kl = E.rep(auszug('20261120_lb3_nachbesserung.sql', 'create or replace function schule.karte_landet('),
               'least(3, schule.karte_ziel(k.einheit_id, k.lernziel));',
               'least(3, schule.karte_ziel(k.einheit_id, k.lernziel))\n     and (schule.karte_anwenden_ok(k) or not schule.karte_anwenden_pflicht(k, k.einheit_id, k.lernziel)); -- FT-S Regel 6')
    hilfen = '\n'.join(auszug(ft, f'create or replace function schule.{n}(') for n in
                       ('aufgabe_zaehlt', 'aufgabe_anwenden', 'karte_anwenden_noetig', 'karte_anwenden_pflicht', 'karte_anwenden_ok'))
    kf = auszug('20261116_w150_r3_wiederholung_lerntage.sql', 'create or replace function schule.karte_faellig(')
    lage = auszug('20261120_lb3_nachbesserung.sql', 'create or replace function schule.karte_lage(')
    kw = auszug('20261120_lb3_nachbesserung.sql', 'create or replace function schule.karten_wiederherstellen(')
    nb = auszug('20261127_nb_s_nachbessern.sql', 'create or replace function schule.nachbessern(', '$$;')
    kb = ("create or replace function schule.karte_buchen(p_l bigint, p_aufgabe bigint, p_richtig boolean, p_hilfe smallint, p_zeit timestamp with time zone)\n"
          " returns void language plpgsql set search_path to ''\nas $function$" + E.karte_buchen_alt() + "$function$;")
    return f"""
do $r$ begin
  if not exists (select 1 from pg_roles where rolname = 'anon') then create role anon; end if;
  if not exists (select 1 from pg_roles where rolname = 'authenticated') then create role authenticated; end if;
end $r$;
create schema schule;
create table schule.lernender (id bigint primary key, ist_test boolean not null default false, zeitzone text default 'Europe/Berlin');
create table schule.regel (schluessel text primary key, wert jsonb);
insert into schule.regel values ('anwenden_pflicht', '0');
create table schule.thema (id bigint primary key, unterthema text);
create table schule.block (id bigint primary key, stadt text);
create table schule.einheit (id bigint primary key, thema_id bigint references schule.thema(id), block_id bigint, inhalt jsonb, status text default 'freigegeben', version int default 1);
create table schule.aufgabe (id bigint primary key, einheit_id bigint references schule.einheit(id), variante_gruppe text, pool text not null default 'uebung',
  stufe smallint default 2, typ text, zaehlt text, freigegeben boolean not null default true);
create table schule.route (lernender_id bigint, block_id bigint, art text, status text);
create table schule.versuch (id bigserial primary key, lernender_id bigint, aufgabe_id bigint, testsitzung_id bigint, am timestamptz default now());
create table schule.lerntag (lernender_id bigint, fach text, datum date, zeitzone text, primary key (lernender_id, fach, datum));
create table schule.karte_stand (lernender_id bigint not null references schule.lernender(id), einheit_id bigint not null references schule.einheit(id), lernziel text not null,
  serie smallint not null default 0, richtig int not null default 0, falsch int not null default 0, sitzt boolean not null default false, sitzt_am timestamptz,
  wdh_stufe smallint not null default 0, faellig_am timestamptz, zuletzt timestamptz, schwer_ok boolean not null default false, wdh_fehler smallint not null default 0,
  wdh_ab timestamptz, wdh_lerntage smallint, eigene_loesungen int not null default 0, typen text[] not null default '{{}}', folge int not null default 0,
  fehler_folge int not null default 0, stufe_senkung smallint not null default 0, gezaehlt jsonb not null default '{{}}', geoeffnet_am timestamptz,
  gesetzt_am timestamptz, gesetzt_von text, wdh_gesetzt_am timestamptz, landung_art text, landung jsonb, misch_ok_am timestamptz,
  primary key (lernender_id, einheit_id, lernziel));
create table schule.landung_log (lernender_id bigint, einheit_id bigint, lernziel text, am timestamptz default now());
create function schule.wd_regel(p text, p_std integer) returns integer language sql stable set search_path to '' as $$
  select coalesce((select (r.wert #>> '{{}}')::int from schule.regel r where r.schluessel = p), p_std) $$;
create function schule.landung_speichern(p_l bigint, p_e bigint, p_lz text) returns void language sql set search_path to '' as $$
  insert into schule.landung_log (lernender_id, einheit_id, lernziel) values (p_l, p_e, p_lz) $$;   -- Nachbau: nur mitschreiben
create function schule.thema_einheit(p_thema bigint) returns bigint language sql stable set search_path to '' as $$
  select max(e.id) from schule.einheit e where e.thema_id = p_thema $$;
create function schule.pflicht_lernziele(p_l bigint, p_e bigint) returns text[] language sql stable set search_path to '' as $$ select null::text[] $$;
create function schule.thema_kann_schon(p_l bigint, p_t bigint) returns boolean language sql stable set search_path to '' as $$ select false $$;
create function schule.thema_kann_wdh(p_l bigint, p_t bigint) returns boolean language sql stable set search_path to '' as $$ select false $$;
{hilfen}
{kz}
{kt}
{ks}
{kl}
{kf}
{lage}
{kw}
{nb}
{kb}
-- erfundene Daten: Kind 1, Kind 2, Testkind
insert into schule.lernender (id, ist_test) values (1, false), (2, false), (3, true);
insert into schule.thema values (1, 'Thema 1'), (2, 'Thema 2');
insert into schule.block values (1, 'Ort 1'), (2, 'Ort 2');
insert into schule.einheit (id, thema_id, block_id, inhalt) values
  (1, 1, 1, '{{"etappen": [{{"lernziel": "A", "titel": "a"}}, {{"lernziel": "B", "titel": "b"}}]}}'),
  (2, 2, 2, '{{"etappen": [{{"lernziel": "C", "titel": "c"}}]}}');
insert into schule.aufgabe (id, einheit_id, variante_gruppe, zaehlt) values
  (11, 1, 'A', null), (12, 1, 'A', null), (13, 1, 'A', null), (14, 1, 'A', null), (15, 1, 'A', 'nein'),
  (21, 1, 'B', null), (22, 1, 'B', null),
  (31, 2, 'C', null), (32, 2, 'C', null), (33, 2, 'C', null);
-- Karten der Kinder (dürfen sich durch Probe und Einspielen nicht ändern)
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, geoeffnet_am, folge) values
  (1, 1, 'A', false, now() - interval '9 days', now() - interval '2 days', 1), (2, 2, 'C', true, now() - interval '3 days', null, 0);
"""


def text(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


FN = [E.KB, E.KW, E.NB, E.HF]


def katalog(pg):
    return text(pg, ' union all '.join(f"select coalesce((select md5(prosrc) || '|' || coalesce(proacl::text, '') from pg_proc where oid = to_regprocedure('{f}')), 'fehlt')"
                                       for f in FN) + ";")


def kinder(pg):
    return text(pg, "select md5(string_agg(k::text, '|' order by k::text)) from schule.karte_stand k where lernender_id in (1, 2);")


def karte(pg, l, e, lz):
    z = text(pg, f"select sitzt, folge, coalesce(sitzt_am::text, ''), coalesce(geoeffnet_am::text, '') from schule.karte_stand "
                 f"where lernender_id = {l} and einheit_id = {e} and lernziel = '{lz}';").split('|')
    return z[0] == 't', int(z[1]), z[2], z[3]


def buchen(pg, l, a, richtig=True, hilfe=0, n=1):
    pg.sql(''.join(f"select schule.karte_buchen({l}, {a}, {str(richtig).lower()}, {hilfe}::smallint, clock_timestamp());\n" for _ in range(n)))


def setze(pg, l, e, lz, sql):
    pg.sql(f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel) values ({l}, {e}, '{lz}') on conflict do nothing;\n"
           f"update schule.karte_stand set {sql} where lernender_id = {l} and einheit_id = {e} and lernziel = '{lz}';")


NB_FELDER = {'sitzt': 'false', 'sitzt_am': "now() - interval '10 days'", 'geoeffnet_am': "now() - interval '1 day'", 'folge': '0', 'fehler_folge': '0',
             'eigene_loesungen': '0', 'gezaehlt': "'{}'::jsonb", 'typen': "'{}'", 'schwer_ok': 'false', 'gesetzt_am': 'null'}


def nbz(**anders):
    """Karte in „Nachbessern“ (früher gelandet, wieder offen), einzelne Felder anders."""
    return ', '.join(f'{k} = {v}' for k, v in {**NB_FELDER, **anders}.items())


NACHBESSERN = nbz()


def verhalten(pg):
    # (b) Nachbessern-Karte (Ziel 4, nötig 3): 2 eigene -> offen, 3. eigene -> sitzt; volle Landeregel erfüllt sie nicht (immer dieselbe Aufgabe)
    setze(pg, 3, 1, 'A', NACHBESSERN)
    buchen(pg, 3, 11, n=2)
    assert karte(pg, 3, 1, 'A')[:2] == (False, 2)
    nb = text(pg, "select x->>'folge' || '/' || (x->>'folge_noetig') || '/' || (x->>'noch') from jsonb_array_elements(schule.nachbessern(3)) x "
                  "where x->>'lernziel' = 'A';")
    assert nb == '2/3/1', nb
    buchen(pg, 3, 11)
    s = karte(pg, 3, 1, 'A')
    assert s[0] and s[1] == 3, s
    assert text(pg, "select schule.karte_landet(k) from schule.karte_stand k where lernender_id = 3 and einheit_id = 1 and lernziel = 'A';") == 'f'
    assert text(pg, "select count(*) from jsonb_array_elements(schule.nachbessern(3)) x where x->>'lernziel' = 'A';") == '0'
    assert text(pg, "select count(*) from schule.landung_log where lernender_id = 3 and lernziel = 'A';") == '1', 'landung_speichern wie bei einer Landung'
    # (c) 2 richtig, 1 falsch, 2 richtig -> offen; 3. richtig -> sitzt
    setze(pg, 3, 1, 'A', NACHBESSERN)
    buchen(pg, 3, 11, n=2); buchen(pg, 3, 12, richtig=False); buchen(pg, 3, 13, n=2)
    assert karte(pg, 3, 1, 'A')[:2] == (False, 2)
    buchen(pg, 3, 13)
    assert karte(pg, 3, 1, 'A')[0]
    # (d) Tipp und 2. Anlauf (hilfe >= 1) zählen nicht und schließen nicht – auch nicht, wenn die Folge schon reicht
    setze(pg, 3, 1, 'A', NACHBESSERN)
    buchen(pg, 3, 11, n=2); buchen(pg, 3, 12, hilfe=1, n=3); buchen(pg, 3, 12, hilfe=2)
    assert karte(pg, 3, 1, 'A')[:2] == (False, 2)
    setze(pg, 3, 1, 'A', nbz(folge='5'))                 # Folge reicht schon (Altlast) -> nur eine EIGENE Lösung schließt
    buchen(pg, 3, 12, hilfe=1)
    assert karte(pg, 3, 1, 'A')[:2] == (False, 5)
    buchen(pg, 3, 12)
    assert karte(pg, 3, 1, 'A')[0]
    # Lückenweg (zaehlt = nein) ändert nichts
    setze(pg, 3, 1, 'A', nbz(folge='2'))
    buchen(pg, 3, 15, n=3)
    assert karte(pg, 3, 1, 'A')[:2] == (False, 2)
    # (a) nie gelandet: lange Folge, aber volle Landeregel nicht erfüllt -> bleibt offen; volle Regel erfüllt -> landet wie bisher
    setze(pg, 3, 1, 'A', nbz(sitzt_am='null', geoeffnet_am='null'))
    buchen(pg, 3, 11, n=6)
    assert karte(pg, 3, 1, 'A')[:2] == (False, 6)
    buchen(pg, 3, 12); buchen(pg, 3, 13)
    assert not karte(pg, 3, 1, 'A')[0]                                 # 3 von 4 Belegen
    buchen(pg, 3, 14)
    s = karte(pg, 3, 1, 'A')
    assert s[0] and s[2], s                                            # 4 Belege, Folge >= 3: Landeregel
    # (e) Wiederherstellen nach „Kann er“ setzen: zurück in Nachbessern mit alter Folge 7 -> Folge 0, keine Sofort-Schließung
    setze(pg, 3, 1, 'A', NACHBESSERN)
    pg.sql("update schule.karte_stand set sitzt = true, sitzt_am = now(), gesetzt_am = now(), gesetzt_von = 'test', folge = 7, eigene_loesungen = 1 "
           "where lernender_id = 3 and einheit_id = 1 and lernziel = 'A';")
    vor = text(pg, "select sitzt_am from schule.karte_stand where lernender_id = 3 and einheit_id = 1 and lernziel = 'A';")
    n = text(pg, "select schule.karten_wiederherstellen(3, jsonb_build_array(jsonb_build_object('einheit_id', 1, 'lernziel', 'A', 'vorher', "
                 "jsonb_build_object('sitzt', false, 'sitzt_am', now() - interval '10 days', 'wdh_stufe', 0, 'wdh_fehler', 0))), now() - interval '1 minute');")
    assert n == '1'
    s = karte(pg, 3, 1, 'A')
    assert s[:2] == (False, 0) and s[2] and s[2] != vor and s[3], s
    buchen(pg, 3, 11)
    assert karte(pg, 3, 1, 'A')[:2] == (False, 1)
    buchen(pg, 3, 11, n=2)
    assert karte(pg, 3, 1, 'A')[0]
    # (e2) Wiederherstellen in „Nachbessern“ ohne geoeffnet_am (Altbestand) setzt geoeffnet_am
    setze(pg, 3, 1, 'A', nbz(geoeffnet_am='null', sitzt='true', gesetzt_am='now()', folge='4'))
    text(pg, "select schule.karten_wiederherstellen(3, jsonb_build_array(jsonb_build_object('einheit_id', 1, 'lernziel', 'A', 'vorher', "
             "jsonb_build_object('sitzt', false, 'sitzt_am', now() - interval '10 days'))), now() - interval '1 minute');")
    s = karte(pg, 3, 1, 'A')
    assert s[:2] == (False, 0) and s[3], s
    # (e3) Wiederherstellen in „nie gelandet“ (vorher leer) und in „gelandet“: Folge unverändert wie bisher
    setze(pg, 3, 1, 'A', nbz(sitzt='true', gesetzt_am='now()', folge='4'))
    text(pg, "select schule.karten_wiederherstellen(3, jsonb_build_array(jsonb_build_object('einheit_id', 1, 'lernziel', 'A', 'vorher', null)), now() - interval '1 minute');")
    assert karte(pg, 3, 1, 'A')[:3] == (False, 4, '')
    setze(pg, 3, 1, 'A', nbz(sitzt='true', gesetzt_am='now()', folge='4'))
    text(pg, "select schule.karten_wiederherstellen(3, jsonb_build_array(jsonb_build_object('einheit_id', 1, 'lernziel', 'A', 'vorher', "
             "jsonb_build_object('sitzt', true, 'sitzt_am', now() - interval '10 days'))), now() - interval '1 minute');")
    assert karte(pg, 3, 1, 'A')[:2] == (True, 4)
    # (f) karte_ziel < 3 (2 Übungen): nötig 2 – Anzeige und Schließen gleich
    assert text(pg, "select schule.karte_ziel(1, 'B') || '/' || schule.nachbessern_folge_noetig(1, 'B');") == '2/2'
    setze(pg, 3, 1, 'B', NACHBESSERN)
    buchen(pg, 3, 21)
    assert text(pg, "select (x->>'folge_noetig') from jsonb_array_elements(schule.nachbessern(3)) x where x->>'lernziel' = 'B';") == '2'
    assert karte(pg, 3, 1, 'B')[:2] == (False, 1)
    buchen(pg, 3, 21)
    assert karte(pg, 3, 1, 'B')[0]
    # Wiederöffnen in karte_buchen (2 Fehler in der fälligen Wiederholung) setzt die Folge auf 0 -> danach wieder volle Folge nötig
    pg.sql("update schule.karte_stand set wdh_fehler = 1, folge = 9, gesetzt_am = now() where lernender_id = 3 and einheit_id = 1 and lernziel = 'B';")
    buchen(pg, 3, 22, richtig=False)
    s = karte(pg, 3, 1, 'B')
    assert s[:2] == (False, 0) and s[3], s
    buchen(pg, 3, 22)
    assert karte(pg, 3, 1, 'B')[:2] == (False, 1)
    buchen(pg, 3, 22)
    assert karte(pg, 3, 1, 'B')[0]
    print('Verhalten bestanden: (a) nie gelandet unverändert, (b) 3 eigene -> sitzt, (c) Fehler setzt zurück, (d) Tipp/2. Anlauf zählen und schließen nicht,'
          ' (e) Wiederherstellen ohne alte Folge, (f) Ziel 2, Wiederöffnen setzt Folge 0, nachbessern.folge_noetig = Schließregel')


def teil2(probe, einsp):
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(bindir)
    try:
        pg.sql(nachbau())
        st = E.stand()
        k0, c0 = katalog(pg), kinder(pg)
        assert k0.split('\n')[0].startswith(st['kb'][0]) and k0.split('\n')[3] == 'fehlt'
        # Probelauf zweimal (execute wie der Projektleiter, direkt): bestanden, nichts geändert
        pg.paket(probe, 'NB-S2 PROBELAUF bestanden – Änderung angewandt')
        out = pg.sql(probe, 'NB-S2 PROBELAUF bestanden')
        assert 'Selbsttests a, b, c, d, e' in out and 'folge_noetig 3' in out, out[-500:]
        assert katalog(pg) == k0 and kinder(pg) == c0
        assert text(pg, 'select count(*) from schule.karte_stand where lernender_id = 3;') == '0', 'Testkarte nur in der Transaktion'
        print('Probelauf bestanden (execute und direkt): alles zurückgerollt, keine Karte angelegt')
        # Einspielen
        out = pg.paket(einsp)
        assert 'NB-S2 eingespielt' in out, out
        k1 = katalog(pg).split('\n')
        assert [z.split('|')[0] for z in k1] == [st['kb'][1], st['kw'][1], st['nb'][1], st['hf']], k1
        assert k1[3].split('|')[1] in ('{postgres=X/postgres}',), k1[3]       # ohne Rechte für public, anon, authenticated
        assert kinder(pg) == c0
        # zweiter Lauf: nichts geändert (gleiche Texte, gleiche Rechte, gleiche Katalogzeilen)
        xmin = text(pg, 'select string_agg(xmin::text, \',\' order by oid) from pg_proc where oid in (' + ','.join(f"to_regprocedure('{f}')" for f in FN) + ');')
        out = pg.sql(einsp)
        assert 'NB-S2 schon eingespielt, nichts geändert' in out, out
        assert katalog(pg).split('\n') == k1 and kinder(pg) == c0
        assert text(pg, 'select string_agg(xmin::text, \',\' order by oid) from pg_proc where oid in (' + ','.join(f"to_regprocedure('{f}')" for f in FN) + ');') == xmin
        pg.paket(probe, 'NB-S2 PROBELAUF bestanden – Änderung war schon eingespielt')
        assert katalog(pg).split('\n') == k1
        print('Einspielen bestanden; zweiter Lauf: „schon eingespielt, nichts geändert“ (Katalogzeilen unverändert); Probelauf nach dem Einspielen bestanden')
        verhalten(pg)
    finally:
        pg.ende()
    abbruch(bindir, einsp, probe)


def abbruch(bindir, einsp, probe):
    """(h) und weitere Abbruchfälle, je frischer Nachbau: Abbruch mit Meldung, kein Katalog geändert."""
    faelle = [
        ('karte_buchen anderer Stand', "do $x$ declare d text := pg_get_functiondef('schule.karte_buchen(bigint,bigint,boolean,smallint,timestamp with time zone)'::regprocedure); "
         "begin execute replace(d, '-- AB-S\nend', '-- AB-S (geändert)\nend'); end $x$;", 'karte_buchen hat nicht den geprüften Stand'),
        ('karten_wiederherstellen anderer Stand', "do $x$ declare d text := pg_get_functiondef('schule.karten_wiederherstellen(bigint,jsonb,timestamp with time zone)'::regprocedure); "
         "begin execute replace(d, 'return n_zurueck;', 'return n_zurueck; -- x'); end $x$;", 'karten_wiederherstellen hat nicht den geprüften Stand'),
        ('nachbessern anderer Stand', "do $x$ declare d text := pg_get_functiondef('schule.nachbessern(bigint)'::regprocedure); "
         "begin execute replace(d, 'Älteste', 'aelteste') || ''; execute replace(d, 'order by coalesce(k.geoeffnet_am, k.zuletzt), e.thema_id', 'order by coalesce(k.geoeffnet_am, k.zuletzt), e.thema_id desc'); end $x$;",
         'nachbessern hat nicht den geprüften Stand'),
        ('alte NB-S-Fassung eingespielt', E.ALTE_MIGRATION.read_text(encoding='utf-8'), 'die ersetzte Fassung 20261201_nb_s_nachbessern_drei_in_folge.sql ist eingespielt'),
        ('Zwischenzustand (Hilfsfunktion schon da)', "create function schule.nachbessern_folge_noetig(p_einheit bigint, p_lz text) returns integer language sql stable "
         "set search_path to '' as $function$" + E.HF_BODY + "$function$;", 'Zwischenzustand'),
        ('Hilfsfunktion anders', "create function schule.nachbessern_folge_noetig(p_einheit bigint, p_lz text) returns integer language sql stable "
         "set search_path to '' as $function$ select 3 $function$;", 'nachbessern_folge_noetig ist vorhanden, aber nicht im neuen Stand'),
    ]
    for name, vorbereiten, meldung in faelle:
        pg = T.PG(bindir)
        try:
            pg.sql(nachbau())
            pg.sql(vorbereiten)
            k0, c0 = katalog(pg), kinder(pg)
            pg.paket(einsp, 'NB-S2 ABBRUCH – nichts geändert')
            pg.sql(einsp, meldung)
            pg.sql(probe, meldung)
            assert katalog(pg) == k0 and kinder(pg) == c0, name
        finally:
            pg.ende()
    print(f'Abbruchfälle bestanden ({len(faelle)}): abweichender md5 je Funktion, alte NB-S-Fassung, Zwischenzustand, fremde Hilfsfunktion – jeweils nichts geändert')


def main():
    probe, einsp = teil1()
    teil2(probe, einsp)
    print('OK')


if __name__ == '__main__':
    main()
