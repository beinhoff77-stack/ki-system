"""Test für WD-6 „Wiederholung gezielt“: tools/tests/wd6_einspielen.py, Migration 20261217_wd6_wiederholung_gezielt.sql, Pakete tools/tests/aus/wd6_*.sql.

Teil 1: Pakete auf dem Stand, Migration = Einspiel-Datei, eine do-Anweisung, kein DROP/DELETE/BEGIN/COMMIT, alte md5 = live (Projektleiter 02.12.).
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten – NICHT die echte Datenbank):
  Nachbau = tools/tests/fb_nachbau.py (Wiederholung, Mischkarten) + Live-Stand FB-S (wdh_aufgabe_waehlen, mischkarten, Fehlerkarten-Hilfen) + karte_buchen (NB-S2)
  + karte_wdh_ereignis (WD-S 4) als Trigger. Vereinfacht (Stummel, nur was hier gebraucht wird): misch_buchen (Einlösen, misch_ausgang, WD-3-Buchung, Fehler),
  versuch_karte (Übungsantwort -> karte_buchen/misch_buchen; Testversuche nicht), karte_ziel, karte_landet, landung_speichern, wdh_ablegen.
  Probelauf (rollt zurück, auch mit Testkind-Prüfung); Einspielen; Zweitlauf ändert nichts; alle übrigen Funktionen unverändert.
  Fälle: Mischkarte aus der ältesten fälligen Etappe (flugübergreifend, rang/faellig, App muss nicht umsortieren); Ausgabe vom Vortag verfällt; Stau an/aus
  (Takt an jeder Karte); kein Doppel Check-in/Mischkarte; Heft-Aufgaben (zaehlt = nein) und Sperre 3 Lerntage bleiben ausgenommen; Fehlerkarten zuerst;
  Testaufgaben: Flugtest richtig = Sprung um eine Stufe (fällig: Wiederholung mit Sternen, Runde abgehakt, Ablegen; nicht fällig: ohne Sterne; heute schon
  geübt: trotzdem; je Etappe und Testsitzung einmal), falsch, mit Tipp, 2. Anlauf, Korrektur/Nachtest (Standard aus, zuschaltbar), Heft, letzte Stufe nicht
  fällig, abgelegt, nicht gelandet, Liste leer; Check-in-Regeln unberührt;
  Erlass (direkt/sauber/sturm/ohne Art/gesetzt/Tipp, Weg Check-in/Mischkarte/Flugtest, Obergrenze wdh_spruenge_max mit Flugtest-Sprung davor/danach, Fehler danach,
  Erlass-Sterne an/aus, Zurücksetzen beim Wiederöffnen, Bestand vor_wd6 / offener Anspruch); Abbruchfälle des Pakets.
Aufruf: python3 -I tools/tests/wd6_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import wd6_einspielen as E  # noqa: E402
import fb_einspielen as FB  # noqa: E402
import fb_nachbau as NB  # noqa: E402
import nb_s2_einspielen as NB2  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'


def fehlerzeile(out):
    z = [x for x in out.split('\n') if 'ERROR:' in x]
    return z[0] if z else ''


def paket(pg, inhalt, erwartet=None):
    """Paket wie der Projektleiter (execute in einem do-Block); bei erwartetem Abbruch muss die ERROR-Zeile selbst den Text tragen."""
    if erwartet is None:
        return pg.paket(inhalt)
    out = pg.paket(inhalt, 'ERROR:')
    assert erwartet in fehlerzeile(out), (erwartet, fehlerzeile(out)[:3000])
    return fehlerzeile(out)


def text(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def j(pg, sql):
    return json.loads(text(pg, sql).split('\n')[-1])


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/wd6_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'wd6_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'wd6_einspielen.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'WD-6 PROBELAUF %s' in probe and "'NICHT vollständig" in probe and 'PROBELAUF' not in einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b', code), 'DROP/DELETE/TRUNCATE'
        assert not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', code)
        assert code.strip().startswith('do $wd6$') and code.strip().endswith('end $wd6$;')
        assert "perform set_config('lock_timeout', '3s', true)" in code
        assert 'wdh_runde_max' not in code and 'wdh_runde_min' not in code   # Check-in-Größe: Paket fasst die Regeln nicht an
    st = E.stand()
    for f in E.GEAENDERT:
        assert st[f][0] == E.ALT_LIVE[f] and st[f][0] in einsp and st[f][1] in einsp
    print('Teil 1 bestanden: Pakete auf dem Stand, alt = live, eine do-Anweisung, kein DROP/DELETE')
    return probe, einsp


# ---------- Nachbau ----------
def kopf_kb():
    s = (WURZEL / 'supabase/migrations/20261119_w176_h_muss.sql').read_text(encoding='utf-8')
    i = s.index('create or replace function schule.karte_buchen(')
    return s[i:s.index('as $function$', i)]


def ke_sql():
    s = (WURZEL / 'supabase/migrations/20261122_wd_s4_nacharbeit_921.sql').read_text(encoding='utf-8')
    i = s.index('create or replace function schule.karte_wdh_ereignis(')
    return s[i:s.index('$function$;', s.index('as $function$', i) + 15) + len('$function$;')]


def nachbau_sql():
    hilfen = '\n'.join(f"create or replace function {kopf}{art}as $function${t}$function$;" for s, kopf, art, t, c in FB.HILFEN)
    return NB.nachbau_sql() + r"""
alter table schule.karte_stand add column serie smallint not null default 0, add column schwer_ok boolean not null default false,
  add column eigene_loesungen int not null default 0, add column typen text[] not null default '{}', add column folge int not null default 0,
  add column fehler_folge int not null default 0, add column stufe_senkung smallint not null default 0, add column gezaehlt jsonb not null default '{}',
  add column geoeffnet_am timestamptz, add column gesetzt_am timestamptz, add column wdh_gesetzt_am timestamptz, add column landung_art text, add column landung jsonb,
  add column misch_ok_am timestamptz;
create table schule.sterne (id bigserial primary key, lernender_id bigint, menge int, grund text, bezug text, am timestamptz default now(), unique (lernender_id, grund, bezug));
create table schule.abgelegt (lernender_id bigint, bezug text, am timestamptz default now(), primary key (lernender_id, bezug));
create table schule.testsitzung (id bigserial primary key, lernender_id bigint not null, einheit_id bigint, art text not null,
  status text not null default 'laeuft' check (status = any (array['laeuft', 'abgeschlossen', 'abgebrochen'])), aufgaben bigint[] not null default '{}');
alter table schule.versuch add constraint versuch_test_fk foreign key (testsitzung_id) references schule.testsitzung(id);
-- NOT-NULL-Regeln wie live (Gegenprüfung 1351): client_id ohne Default, punkte/punkte_max/hilfe/versuch_nr mit Default
alter table schule.versuch add column punkte numeric not null default 0, add column punkte_max numeric not null default 1;
alter table schule.versuch alter column client_id set not null, alter column hilfe set default 0, alter column hilfe set not null,
  alter column versuch_nr set default 1, alter column versuch_nr type smallint, alter column versuch_nr set not null;
alter table schule.testsitzung add column block_id bigint, add column thema_id bigint, add column punkte_max int, add column gestartet_am timestamptz;
create or replace function schule.karte_ziel(p_einheit bigint, p_lz text) returns int language sql stable set search_path to '' as $$ select 3 $$;
create or replace function schule.karte_landet(k schule.karte_stand) returns boolean language sql stable set search_path to '' as $$ select false $$;
create or replace function schule.nachbessern_folge_noetig(p_e bigint, p_lz text) returns int language sql stable set search_path to '' as $$ select 3 $$;
create or replace function schule.landung_speichern(p_l bigint, p_e bigint, p_lz text) returns void language sql set search_path to '' as $$ select $$;
create or replace function schule.wdh_ablegen(p_l bigint, p_e bigint, p_lz text) returns jsonb language sql set search_path to '' as $$
  insert into schule.abgelegt values (p_l, 'etappe:' || p_e || ':' || p_lz) on conflict do nothing returning jsonb_build_object('etappe', bezug) $$;
-- Stummel misch_buchen: wie live (FP-S 3/4, WD-3) für die hier geprüften Fälle
create or replace function schule.misch_buchen(p_l bigint, p_aufgabe bigint, p_richtig boolean, p_hilfe smallint, p_zeit timestamp with time zone)
 returns void language plpgsql set search_path to '' as $f$
declare a schule.aufgabe; v_mid bigint;
begin
  select * into a from schule.aufgabe where id = p_aufgabe;
  perform 1 from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe for update;
  update schule.misch_ausgabe set eingeloest_am = p_zeit
   where id = (select m.id from schule.misch_ausgabe m where m.lernender_id = p_l and m.aufgabe_id = p_aufgabe and m.eingeloest_am is null order by m.ausgegeben_am limit 1)
  returning id into v_mid;
  if v_mid is null then perform set_config('schule.kein_wdh', '1', true); perform schule.karte_buchen(p_l, p_aufgabe, p_richtig, p_hilfe, p_zeit);
    perform set_config('schule.kein_wdh', '', true); return; end if;
  perform set_config('schule.misch_ausgang', p_aufgabe || ':t', true);
  if p_richtig then
    if coalesce(p_hilfe, 0) = 0 then
      update schule.karte_stand k set misch_ok_am = p_zeit, richtig = k.richtig + 1, zuletzt = p_zeit,
             wdh_fehler = case when schule.karte_faellig(k) then 0 else k.wdh_fehler end,
             wdh_stufe = case when schule.karte_faellig(k) then least(k.wdh_stufe + 1, 4) else k.wdh_stufe end,
             faellig_am = case when schule.karte_faellig(k) then p_zeit + (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1] * interval '1 day' else k.faellig_am end,
             wdh_ab = case when schule.karte_faellig(k) then p_zeit else k.wdh_ab end,
             wdh_lerntage = case when schule.karte_faellig(k) then (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1] else k.wdh_lerntage end
       where k.lernender_id = p_l and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe;
    end if;
  else
    update schule.karte_stand set falsch = falsch + 1 where lernender_id = p_l and einheit_id = a.einheit_id and lernziel = a.variante_gruppe;
  end if;
end $f$;
-- Stummel versuch_karte / versuch_hilfe_merken: Übungsantwort von jetzt bucht wie live; Testversuche nicht; ältere Versuche (Testdaten) buchen nichts
create or replace function schule.versuch_hilfe_merken() returns trigger language plpgsql set search_path to '' as $f$
begin perform set_config('schule.antwort_hilfe', coalesce(new.hilfe, 0)::text, true); return new; end $f$;
create trigger versuch_hilfe_merken before insert on schule.versuch for each row execute function schule.versuch_hilfe_merken();
create or replace function schule.versuch_karte() returns trigger language plpgsql set search_path to '' as $f$
begin
  if new.testsitzung_id is not null or new.am < now() - interval '1 minute' then return new; end if;
  if new.misch then perform schule.misch_buchen(new.lernender_id, new.aufgabe_id, new.richtig, new.hilfe, new.am);
  else perform schule.karte_buchen(new.lernender_id, new.aufgabe_id, new.richtig, new.hilfe, new.am); end if;
  return new;
end $f$;
create trigger versuch_karte after insert on schule.versuch for each row execute function schule.versuch_karte();
""" + hilfen + f"""
create or replace function schule.wdh_aufgabe_waehlen(p_l bigint, p_e bigint, p_lz text, p_misch boolean)
 returns bigint language sql volatile set search_path to ''
as $function${FB.waehlen_neu()}$function$;
create or replace function schule.mischkarten(p_lernender bigint, p_einheit bigint, p_anzahl integer default 8)
 returns jsonb language plpgsql set search_path to ''
as $function${FB.mischkarten_neu()}$function$;
{kopf_kb()}as $function${NB2.karte_buchen_neu()}$function$;
{ke_sql()}
create trigger karte_wdh_ereignis before update on schule.karte_stand for each row execute function schule.karte_wdh_ereignis();
insert into schule.regel values ('misch_jede', '4', 'W176'), ('misch_jede_bis_kl6', '6', 'W176'), ('misch_ab_gelandet', '3', 'W176'),
  ('wdh_runde_min', '6', 'WD-1'), ('wdh_runde_max', '12', 'WD-1'), ('wdh_runde_max_bis_kl6', '10', 'WD-1'), ('wdh_runde_teiler', '1', 'WD-5'),
  ('sterne_wdh_richtig', '10', 'WD'), ('fehlerkarten_an', '0', 'FB-S'), ('fehlerkarten_pause_lerntage', '2', 'FB-S'), ('fehlerkarten_max', '3', 'FB-S');
"""


# Daten: Kind 1 (Kl. 8), Testkind 3. Flüge 10 (aktuell, Ort 1), 11 (Ort 1), 12 (Ort 2, anderer Kontinent). Etappen je zwei Übungsaufgaben (Stufe 2) und eine Testaufgabe.
GRUND = """
insert into schule.lernender (id, ist_test, zeitzone, klasse) values (1, false, 'Europe/Berlin', 8), (3, true, 'Europe/Berlin', 7);
insert into schule.block values (1, 'Ort 1', 1), (2, 'Ort 2', 2);
insert into schule.einheit (id, status, inhalt, block_id) values
  (10, 'freigegeben', '{"etappen": [{"lernziel": "A", "titel": "a"}, {"lernziel": "B", "titel": "b"}, {"lernziel": "C", "titel": "c"}]}', 1),
  (11, 'freigegeben', '{"etappen": [{"lernziel": "X", "titel": "x"}, {"lernziel": "Y", "titel": "y"}]}', 1),
  (12, 'freigegeben', '{"etappen": [{"lernziel": "P", "titel": "p"}, {"lernziel": "Q", "titel": "q"}, {"lernziel": "R", "titel": "r"}]}', 2);
insert into schule.aufgabe (id, einheit_id, variante_gruppe, stufe, zaehlt, pool) values
  (101, 10, 'A', 2, null, 'uebung'), (102, 10, 'A', 2, null, 'uebung'), (103, 10, 'A', 2, null, 'test'),
  (111, 10, 'B', 2, null, 'uebung'), (112, 10, 'B', 2, null, 'uebung'), (113, 10, 'B', 2, null, 'test'),
  (121, 10, 'C', 2, null, 'uebung'), (122, 10, 'C', 2, null, 'uebung'), (123, 10, 'C', 2, null, 'test'),
  (201, 11, 'X', 2, null, 'uebung'), (202, 11, 'X', 2, null, 'uebung'), (203, 11, 'X', 2, null, 'test'), (204, 11, 'X', 2, null, 'korrektur'),
  (211, 11, 'Y', 2, null, 'uebung'), (213, 11, 'Y', 2, null, 'test'), (214, 11, 'Y', 2, null, 'sicherung'),
  (301, 12, 'P', 2, null, 'uebung'), (302, 12, 'P', 2, null, 'uebung'), (303, 12, 'P', 2, null, 'test'),
  (311, 12, 'Q', 2, 'nein', 'uebung'), (313, 12, 'Q', 2, 'nein', 'test'),
  (321, 12, 'R', 2, null, 'uebung'), (322, 12, 'R', 2, null, 'uebung'), (323, 12, 'R', 2, null, 'test');
insert into schule.lerntag select 1, 'Mathematik', (now() at time zone 'Europe/Berlin')::date - d, 'Europe/Berlin' from generate_series(1, 40) d;
insert into schule.lerntag select 3, 'Mathematik', (now() at time zone 'Europe/Berlin')::date - d, 'Europe/Berlin' from generate_series(1, 40) d;
"""


def karte(l, e, lz, tage_faellig=None, stufe=1, nicht_faellig=False):
    """Gelandete Karte; tage_faellig = seit so vielen Tagen fällig (faellig_am-Pfad), nicht_faellig = erst in 5 Tagen."""
    fa = "now() + interval '5 days'" if nicht_faellig else f"now() - interval '{tage_faellig} days'"
    return (f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage) "
            f"values ({l}, {e}, '{lz}', true, now() - interval '60 days', {stufe}, {fa}, null, null) on conflict (lernender_id, einheit_id, lernziel) do update set "
            f"sitzt = true, wdh_stufe = {stufe}, faellig_am = {fa}, wdh_ab = null, wdh_lerntage = null, wdh_fehler = 0;")


def versuch(l, a, richtig=True, hilfe=0, anlauf=1, misch=False, ts=None, tage=0, minuten=0):
    am = f"now() - interval '{tage} days {minuten} minutes'"
    return (f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, misch, testsitzung_id, am, client_id) values "
            f"({l}, {a}, {str(richtig).lower()}, {hilfe}, {anlauf}, {str(misch).lower()}, {'null' if ts is None else ts}, {am}, gen_random_uuid()::text);")


def test_antwort(pg, l, ts, a, richtig):
    """Wie test_antwort_intern (Gegenprüfung 1351): erste Antwort legt die Zeile an, eine geänderte Antwort überschreibt sie im Konfliktzweig."""
    pg.sql(f"do $t$ begin update schule.versuch set antwort = to_jsonb(clock_timestamp()::text), richtig = {str(richtig).lower()}, am = clock_timestamp() "
           f"where testsitzung_id = {ts} and aufgabe_id = {a}; if not found then insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, "
           f"testsitzung_id, antwort, client_id) values ({l}, {a}, {str(richtig).lower()}, 0, 1, {ts}, to_jsonb(clock_timestamp()::text), gen_random_uuid()::text); end if; end $t$;")


def test_versuch(pg, l, e, art, a, **kw):
    ts = text(pg, f"insert into schule.testsitzung (lernender_id, einheit_id, art) values ({l}, {e}, '{art}') returning id;").split('\n')[0]
    pg.sql(versuch(l, a, ts=ts, **kw))
    return ts


def k(pg, l, e, lz):
    return j(pg, f"select jsonb_build_object('stufe', wdh_stufe, 'lt', wdh_lerntage, 'faellig', schule.karte_faellig(k), 'richtig', richtig, 'falsch', falsch, "
                 f"'fehler', wdh_fehler) from schule.karte_stand k where lernender_id = {l} and einheit_id = {e} and lernziel = '{lz}';")


def sterne(pg, l):
    return int(text(pg, f"select count(*) from schule.sterne where lernender_id = {l} and grund = 'wdh';"))


def katalog(pg, ohne=()):
    """md5 aller Funktionen (Text + Eigenschaften) außer den genannten – „alles übrige unverändert“."""
    aus = ', '.join(f"'{f}'" for f in ohne) or "'-'"
    return text(pg, "select md5(string_agg(p.oid::regprocedure::text || md5(p.prosrc) || p.provolatile::text || coalesce(p.proconfig::text, ''), '|' "
                    "order by p.oid::regprocedure::text collate \"C\")) from pg_proc p join pg_namespace n on n.oid = p.pronamespace "
                    f"where n.nspname = 'schule' and not exists (select 1 from unnest(array[{aus}]) f where to_regprocedure(f) = p.oid);")


def zustand(pg):
    return text(pg, "select md5(coalesce((select string_agg(k::text, '|' order by k::text collate \"C\") from schule.karte_stand k), '') "
                    "|| coalesce((select string_agg(r::text, '|' order by r.schluessel collate \"C\") from schule.regel r), '') "
                    "|| coalesce((select string_agg(m::text, '|' order by m.id) from schule.misch_ausgabe m), '') "
                    "|| (select count(*) from schule.sterne)::text || (select count(*) from schule.versuch)::text || (select count(*) from schule.testsitzung)::text);")


def md5_live(pg):
    return text(pg, ' union all '.join(f"select coalesce((select md5(prosrc) from pg_proc where oid = to_regprocedure('{f}')), 'fehlt')" for f in E.GEAENDERT + E.NEU_FN)
                + " union all select count(*)::text from pg_trigger where tgname = 'versuch_test_wdh';").split('\n')


def ids(liste):
    return [(x['einheit_id'], x.get('faellig')) for x in liste]


def teil2(probe, einsp):
    pg = T.PG(T.pg_bin())
    fa = []
    try:
        pg.sql(nachbau_sql() + GRUND)
        st = E.stand()
        assert md5_live(pg)[:3] == [st[f][0] for f in E.GEAENDERT], 'Nachbau hat nicht den Live-Stand'
        # Kind 1: X (Flug 11) seit 5 Tagen fällig, P (Flug 12, anderer Kontinent) seit 2 Tagen, A (aktueller Flug) seit 1 Tag; B, C gelandet, nicht fällig
        pg.sql(karte(1, 11, 'X', 5) + karte(1, 12, 'P', 2) + karte(1, 10, 'A', 1) + karte(1, 10, 'B', nicht_faellig=True) + karte(1, 10, 'C', nicht_faellig=True))
        pg.sql("insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage) "
               "values (1, 11, 'Y', true, now() - interval '1 hour', 0, now() + interval '1 day', now() - interval '1 hour', 1);")   # erste Wiederholung steht aus
        k0 = katalog(pg, E.GEAENDERT + E.NEU_FN)
        alt_liste = j(pg, "select schule.mischkarten_waehlen(1, 10, 50);")
        assert [x['faellig'] for x in alt_liste][:3] == [True] * 3 and alt_liste[0]['einheit_id'] == 10, alt_liste   # alt: fällige, aber Quelle „flug“ zuerst
        # --- Probelauf: rollt alles zurück
        z0 = zustand(pg)
        out = paket(pg, probe, 'WD-6 PROBELAUF bestanden')
        assert 'angewandt' in out and 'Erlass/Flugtest am Testkind: 14 Fälle wie erwartet' in out, out[-1500:]
        meldung = out[out.index('WD-6 PROBELAUF'):]
        assert len(meldung) < 600, len(meldung)
        out2 = fehlerzeile(pg.sql(f"do $u$ begin begin execute $p${probe}$p$; exception when others then raise exception '%', sqlerrm; end; end $u$;", 'ERROR:'))
        assert out2[out2.index('WD-6 PROBELAUF'):] == meldung
        assert zustand(pg) == z0 and md5_live(pg)[:3] == [st[f][0] for f in E.GEAENDERT] and md5_live(pg)[-1] == '0'
        fa.append('Probelauf rollt alles zurück (mit Testkind-Prüfung)')
        # --- Einspielen, Zweitlauf
        out = paket(pg, einsp)
        assert 'WD-6 eingespielt' in out, out[-600:]
        assert md5_live(pg) == [st[f][1] for f in E.GEAENDERT + E.NEU_FN] + ['1']
        assert katalog(pg, E.GEAENDERT + E.NEU_FN) == k0, 'andere Funktionen verändert'
        assert text(pg, "select string_agg(schluessel || '=' || wert::text, ',' order by schluessel) from schule.regel where schluessel like 'wdh_runde%';") \
            == 'wdh_runde_max=12,wdh_runde_max_bis_kl6=10,wdh_runde_min=6,wdh_runde_teiler=1'
        assert text(pg, "select string_agg(lernziel || ':' || coalesce(wdh_erlass::text, '-') || ':' || wdh_sprung, ',' order by lernziel) from schule.karte_stand where lernender_id = 1;") \
            == 'A:{"vor_wd6": true}:0,B:{"vor_wd6": true}:0,C:{"vor_wd6": true}:0,P:{"vor_wd6": true}:0,X:{"vor_wd6": true}:0,Y:-:0'
        z1 = zustand(pg)
        out = paket(pg, einsp)
        assert 'schon eingespielt, nichts geändert' in out and zustand(pg) == z1
        out = paket(pg, probe, 'WD-6 PROBELAUF bestanden')
        assert 'war schon eingespielt' in out and zustand(pg) == z1
        pg.sql("update schule.lernender set ist_test = false where id = 3;")      # kein Testkind: Kernfälle ungeprüft -> NICHT vollständig
        out = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'WD-6 PROBELAUF NICHT vollständig (Kernfälle ungeprüft: alle Testkind-Fälle)' in out, out
        pg.sql("update schule.lernender set ist_test = true where id = 3;")
        z1 = zustand(pg)
        fa.append('Einspielen; Zweitlauf und Probe danach ändern nichts; übrige Funktionen unverändert, Check-in-Regeln unberührt (12/10/6)')

        # --- 1. Mischkarte aus der ältesten fälligen Etappe, flugübergreifend
        neu = j(pg, "select schule.mischkarten_waehlen(1, 10, 50);")
        assert ids(neu)[:3] == [(11, True), (12, True), (10, True)] and all(not x['faellig'] for x in neu[3:]), ids(neu)
        mk = j(pg, "select schule.mischkarten(1, 10);")
        assert [x['rang'] for x in mk] == list(range(1, len(mk) + 1)) and ids(mk)[:3] == [(11, True), (12, True), (10, True)], mk
        assert all(x['misch_jede'] == 4 and x['misch_ab'] == 3 and x['stau'] is False for x in mk)
        fa.append('Mischkarten: älteste fällige zuerst über alle Flüge, rang 1..n und faellig verbindlich')
        # Ausgabe vom Vortag verfällt (auch innerhalb von 24 Stunden)
        pg.sql("update schule.misch_ausgabe set ausgegeben_am = ((schule.heute_tag(1) - 1)::timestamp + time '23:30') at time zone 'Europe/Berlin' where lernender_id = 1;")
        n_alt = int(text(pg, "select count(*) from schule.misch_ausgabe where lernender_id = 1 and verfallen_am is null and eingeloest_am is null;"))
        pg.sql("select schule.mischkarten(1, 10);")
        assert n_alt > 0 and text(pg, "select count(*) from schule.misch_ausgabe where lernender_id = 1 and verfallen_am is null and eingeloest_am is null "
                                       "and schule.lern_datum(1, ausgegeben_am) < schule.heute_tag(1);") == '0'   # nichts Gestriges mehr offen (neu ausgegeben)
        fa.append('Ausgabe von einem früheren Lerntag verfällt')

        # --- 2. Stau: Runde von heute anlegen (3 fällige -> Runde 3) => kein Stau; eine Runden-Etappe bearbeitet, aber noch fällig => Stau
        pg.sql("select schule.wdh_runde_holen(1, schule.heute_tag(1));")
        t = j(pg, "select schule.misch_takt(1);")
        assert t == {'stau': False, 'faellig': 3, 'im_checkin': 3, 'ueberhang': 0, 'jede': 4, 'ab': 3}, t
        pg.sql("update schule.wdh_runde_etappe set bearbeitet_am = now() where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';")
        t = j(pg, "select schule.misch_takt(1);")
        assert t['stau'] is True and t['jede'] == 3 and t['ab'] == 0 and t['ueberhang'] == 1, t
        assert all(x['misch_jede'] == 3 and x['misch_ab'] == 0 and x['stau'] for x in j(pg, "select schule.mischkarten(1, 10);"))
        pg.sql("update schule.regel set wert = '1' where schluessel = 'misch_stau_ab';")
        assert j(pg, "select schule.misch_takt(1);")['stau'] is False
        pg.sql("update schule.regel set wert = '0' where schluessel = 'misch_stau_ab'; update schule.lernender set klasse = 5 where id = 1;")
        assert j(pg, "select schule.misch_takt(1);")['jede'] == 3      # bei Stau für alle Klassen 3
        pg.sql("update schule.wdh_runde_etappe set bearbeitet_am = null where lernender_id = 1;")
        assert j(pg, "select schule.misch_takt(1);")['jede'] == 6      # ohne Stau bis Kl. 6: misch_jede_bis_kl6
        pg.sql("update schule.lernender set klasse = 8 where id = 1;")
        # ohne Runde: Stau, wenn fällige > Rundengröße (bis 6 alle, sonst höchstens 12) -> 14 fällige
        for i in range(14):
            pg.sql(f"insert into schule.einheit (id, status, inhalt, block_id) values ({500 + i}, 'freigegeben', '{{\"etappen\": [{{\"lernziel\": \"Z\", \"titel\": \"z\"}}]}}', 2);"
                   f"insert into schule.aufgabe (id, einheit_id, variante_gruppe, stufe, pool) values ({5000 + i}, {500 + i}, 'Z', 2, 'uebung');" + karte(3, 500 + i, 'Z', 1 + i))
        t = j(pg, "select schule.misch_takt(3);")
        assert t['faellig'] == 14 and t['im_checkin'] == 12 and t['stau'] is True and t['ueberhang'] == 2, t   # Kl. 7: Runde höchstens 12
        fa.append('Stau an/aus (Runde offen/bearbeitet, misch_stau_ab, Klasse, ohne Runde über Rundengröße); Takt an jeder Karte')

        # --- kein Doppel: Mischkarte richtig auf X -> nicht mehr fällig, Runde abgehakt; Check-in-Antwort auf P -> keine Mischkarte aus P mehr heute
        mk = j(pg, "select schule.mischkarten(1, 10);")
        x = next(m for m in mk if m['einheit_id'] == 11)
        pg.sql(versuch(1, x['id'], misch=True))
        assert k(pg, 1, 11, 'X')['stufe'] == 2 and not k(pg, 1, 11, 'X')['faellig']
        assert text(pg, "select bearbeitet_am is not null from schule.wdh_runde_etappe where lernender_id = 1 and einheit_id = 11 and lernziel = 'X';") == 't'
        pg.sql(versuch(1, 301))                                           # Check-in-Antwort auf P (richtig)
        assert not any(m['id'] in (301, 302) for m in j(pg, "select schule.mischkarten_waehlen(1, 10, 50);"))
        assert not any(m['einheit_id'] in (11, 12) and m.get('faellig') for m in j(pg, "select schule.mischkarten(1, 10);"))
        fa.append('kein Doppel: Mischkarte erledigt die Runden-Etappe, Check-in-Antwort sperrt die Mischkarte derselben Etappe')

        # --- Heft (zaehlt = nein) und Sperre 3 Lerntage bleiben ausgenommen; Fehlerkarte zuerst (FB-S unverändert)
        pg.sql(karte(1, 12, 'Q', 9) + karte(1, 12, 'R', 8) + versuch(1, 321, tage=1) + versuch(1, 322, tage=2))
        neu = j(pg, "select schule.mischkarten_waehlen(1, 10, 50);")
        assert not any(m['id'] in (311, 313, 321, 322) for m in neu), ids(neu)    # Q nur Heft, R alle Aufgaben in der Sperre
        pg.sql(karte(1, 10, 'C', 3) + versuch(1, 121, richtig=False, tage=8) + versuch(1, 122, tage=30) + "update schule.regel set wert = '1' where schluessel = 'fehlerkarten_an';")
        assert any(m['id'] == 121 for m in j(pg, "select schule.mischkarten_waehlen(1, 10, 50);"))
        pg.sql("update schule.regel set wert = '0' where schluessel = 'fehlerkarten_an';")
        fa.append('Heft-Aufgaben und Sperre 3 Lerntage ausgenommen; Fehler-Bordkarte bleibt erste Wahl')

        # --- 4. Testaufgaben (Flugtest: gelandete Etappe springt IMMER eine Stufe; fällig = bestandene Wiederholung)
        pg.sql(karte(1, 10, 'A', 1) + karte(1, 10, 'B', 2) + karte(1, 10, 'C', 2) + karte(1, 11, 'Y', 3))
        s0 = sterne(pg, 1)
        ts = test_versuch(pg, 1, 10, 'blocktest', 103)                     # Flugtest richtig, A fällig: Wiederholung bestanden
        a = k(pg, 1, 10, 'A')
        assert a['stufe'] == 2 and a['lt'] == 7 and not a['faellig'] and sterne(pg, 1) == s0 + 1, a
        assert text(pg, "select bearbeitet_am is not null from schule.wdh_runde_etappe where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';") == 't'
        pg.sql(versuch(1, 103, ts=ts))                                     # dieselbe Testsitzung, dieselbe Etappe: kein zweiter Sprung
        assert k(pg, 1, 10, 'A') == a and sterne(pg, 1) == s0 + 1
        test_versuch(pg, 1, 10, 'blocktest', 103)                          # neue Testsitzung, A nicht fällig: Sprung 2 -> 3 (14), ohne Sterne
        a = k(pg, 1, 10, 'A')
        assert a['stufe'] == 3 and a['lt'] == 14 and sterne(pg, 1) == s0 + 1, a
        b0 = k(pg, 1, 10, 'B')
        test_versuch(pg, 1, 10, 'blocktest', 113, richtig=False)            # falsch: Takt unverändert
        test_versuch(pg, 1, 10, 'blocktest', 113, hilfe=1)                  # mit Tipp
        test_versuch(pg, 1, 10, 'blocktest', 113, anlauf=2)                 # 2. Anlauf
        assert k(pg, 1, 10, 'B') == b0 and b0['faellig']
        test_versuch(pg, 1, 10, 'korrektur', 113)                          # Korrektur: nicht in der Liste
        test_versuch(pg, 1, 11, 'nachtest', 214)                           # Nachtest: Standard nicht in der Liste
        assert k(pg, 1, 10, 'B') == b0 and k(pg, 1, 11, 'Y')['stufe'] == 1
        pg.sql("update schule.regel set wert = '[\"blocktest\", \"nachtest\", \"korrektur\"]' where schluessel = 'wdh_test_arten';")
        test_versuch(pg, 1, 10, 'korrektur', 113)                          # Korrektur zugeschaltet: zählt
        test_versuch(pg, 1, 11, 'nachtest', 214)                           # Nachtest zugeschaltet (Vorrat sicherung): zählt
        assert k(pg, 1, 10, 'B')['stufe'] == 2 and k(pg, 1, 11, 'Y')['stufe'] == 2
        pg.sql("update schule.regel set wert = '[\"blocktest\"]' where schluessel = 'wdh_test_arten';")
        c0, s1 = k(pg, 1, 10, 'C'), sterne(pg, 1)
        pg.sql(versuch(1, 122, minuten=3))                                  # heute schon geübt
        test_versuch(pg, 1, 10, 'blocktest', 123)                          # springt trotzdem („immer“), fällig: mit Sternen
        assert k(pg, 1, 10, 'C')['stufe'] == c0['stufe'] + 1 and sterne(pg, 1) == s1 + 1
        pg.sql(karte(1, 12, 'Q', 4))
        q0 = k(pg, 1, 12, 'Q')
        test_versuch(pg, 1, 12, 'blocktest', 313)                          # Heft (zaehlt = nein): nichts
        assert k(pg, 1, 12, 'Q') == q0
        pg.sql(karte(1, 12, 'R', nicht_faellig=True, stufe=4))
        r0 = k(pg, 1, 12, 'R')
        test_versuch(pg, 1, 12, 'blocktest', 323)                          # letzte Stufe, nicht fällig: nichts, kein vorzeitiges Ablegen
        assert k(pg, 1, 12, 'R') == r0 and text(pg, "select count(*) from schule.abgelegt where bezug = 'etappe:12:R';") == '0'
        pg.sql(karte(1, 12, 'R', 40, stufe=4))
        test_versuch(pg, 1, 12, 'blocktest', 323)                          # letzte Stufe, fällig: fünfte Wiederholung, abgelegt
        assert text(pg, "select count(*) from schule.abgelegt where lernender_id = 1 and bezug = 'etappe:12:R';") == '1'
        r1 = k(pg, 1, 12, 'R')
        test_versuch(pg, 1, 12, 'blocktest', 323)                          # abgelegt (ohne Takt): nichts
        assert k(pg, 1, 12, 'R') == r1
        pg.sql("update schule.karte_stand set sitzt = false where lernender_id = 1 and einheit_id = 11 and lernziel = 'X';")
        x0 = k(pg, 1, 11, 'X')
        test_versuch(pg, 1, 11, 'blocktest', 203)                          # nicht gelandet: nichts
        assert k(pg, 1, 11, 'X') == x0
        pg.sql(karte(1, 11, 'X', 1) + "update schule.regel set wert = '[]' where schluessel = 'wdh_test_arten';")
        x0 = k(pg, 1, 11, 'X')
        test_versuch(pg, 1, 11, 'blocktest', 203)                          # Liste leer: aus
        assert k(pg, 1, 11, 'X') == x0
        fa.append('Testaufgaben: Flugtest richtig = Sprung (fällig mit Sternen/Runde/Ablegen, nicht fällig ohne Sterne, heute geübt trotzdem, je Sitzung einmal); '
                  'falsch/Tipp/2. Anlauf/Korrektur/Nachtest (Standard)/Heft/letzte Stufe nicht fällig/abgelegt/nicht gelandet/Liste leer: nichts; zuschaltbar')

        # --- 4b. Antwortänderung im Test (Gegenprüfung 1351): je Sitzung und Etappe höchstens eine Buchung, dauerhaft; es zählt die Erstantwort
        pg.sql("insert into schule.aufgabe (id, einheit_id, variante_gruppe, stufe, pool) values (205, 11, 'X', 2, 'test') on conflict do nothing;"
               "update schule.regel set wert = '[\"blocktest\"]' where schluessel = 'wdh_test_arten';")
        pg.sql(karte(1, 11, 'X', 2))
        x0 = k(pg, 1, 11, 'X')
        ts = text(pg, "insert into schule.testsitzung (lernender_id, einheit_id, art) values (1, 11, 'blocktest') returning id;").split('\n')[0]
        test_antwort(pg, 1, ts, 203, True)                                 # erste Karte richtig: Sprung
        assert k(pg, 1, 11, 'X')['stufe'] == x0['stufe'] + 1
        test_antwort(pg, 1, ts, 203, False)                                # Antwort auf falsch geändert (Konfliktzweig): nichts
        test_antwort(pg, 1, ts, 205, True)                                 # zweite Karte derselben Etappe richtig: kein zweiter Sprung
        test_antwort(pg, 1, ts, 203, True)                                 # wieder auf richtig: nichts
        assert k(pg, 1, 11, 'X')['stufe'] == x0['stufe'] + 1 and text(pg, f"select count(*) from schule.wdh_test_sprung where testsitzung_id = {ts};") == '1'
        pg.sql(karte(1, 11, 'X', 2))
        ts = text(pg, "insert into schule.testsitzung (lernender_id, einheit_id, art) values (1, 11, 'blocktest') returning id;").split('\n')[0]
        test_antwort(pg, 1, ts, 203, False)                                # erste Antwort falsch
        test_antwort(pg, 1, ts, 203, True)                                 # auf richtig geändert: zählt nicht (Erstantwort)
        assert k(pg, 1, 11, 'X')['stufe'] == x0['stufe']
        test_antwort(pg, 1, ts, 205, True)                                 # andere Karte, Erstantwort richtig: Sprung (einmal)
        test_antwort(pg, 1, ts, 205, False); test_antwort(pg, 1, ts, 205, True)
        assert k(pg, 1, 11, 'X')['stufe'] == x0['stufe'] + 1
        # Gegenprüfung 1353: erste Karte richtig, aber die Etappe sitzt gerade nicht -> kein Vermerk; wieder gelandet und fällig -> andere Karte bucht
        pg.sql(karte(1, 11, 'X', 2) + "update schule.karte_stand set sitzt = false where lernender_id = 1 and einheit_id = 11 and lernziel = 'X';")
        ts = text(pg, "insert into schule.testsitzung (lernender_id, einheit_id, art) values (1, 11, 'blocktest') returning id;").split('\n')[0]
        test_antwort(pg, 1, ts, 203, True)
        assert text(pg, f"select count(*) from schule.wdh_test_sprung where testsitzung_id = {ts};") == '0'
        pg.sql(karte(1, 11, 'X', 2))
        test_antwort(pg, 1, ts, 205, True)
        assert k(pg, 1, 11, 'X')['stufe'] == 2 and text(pg, f"select count(*) from schule.wdh_test_sprung where testsitzung_id = {ts};") == '1'
        test_antwort(pg, 1, ts, 203, False); test_antwort(pg, 1, ts, 203, True)
        assert k(pg, 1, 11, 'X')['stufe'] == 2
        fa.append('Antwortänderung im Test: richtig→falsch→zweite Karte richtig = ein Sprung; falsch→richtig zählt nicht (Erstantwort); Vermerk je Sitzung und Etappe')

        # --- 5. Erlass (+ Zusammenspiel mit dem Flugtest-Sprung, Obergrenze wdh_spruenge_max)
        pg.sql("update schule.regel set wert = '[\"blocktest\"]' where schluessel = 'wdh_test_arten';")
        nr = [0]

        def lande(lz, art, faellig=True, uebung=None):
            nr[0] += 1
            pg.sql(f"update schule.karte_stand set sitzt = true, sitzt_am = now() - interval '3 days' - interval '{nr[0]} minutes', gesetzt_am = null, wdh_gesetzt_am = null, "
                   f"wdh_stufe = 0, wdh_fehler = 0, wdh_ab = now() - interval '3 days' - interval '{nr[0]} minutes', wdh_lerntage = null, "
                   f"faellig_am = now() + interval '{'-1' if faellig else '5'} days', landung_art = {'null' if art is None else repr(art)}, "
                   f"landung = jsonb_build_object('am', now() - interval '3 days' - interval '{nr[0]} minutes', 'wieder_gelandet', false) "
                   f"where lernender_id = 1 and einheit_id = 10 and lernziel = '{lz}';")

        def ke(lz):
            return j(pg, f"select jsonb_build_object('stufe', wdh_stufe, 'lt', wdh_lerntage, 'sprung', wdh_sprung, 'erlass', wdh_erlass) "
                         f"from schule.karte_stand where lernender_id = 1 and einheit_id = 10 and lernziel = '{lz}';")
        lande('B', 'direkt')
        s0 = sterne(pg, 1)
        pg.sql(versuch(1, 111))                                            # erste Wiederholung im Check-in bestanden: 2 erlassen
        b = ke('B')
        assert (b['stufe'], b['lt'], b['sprung'], b['erlass']['erlassen'], b['erlass']['weg'], b['erlass']['bestanden']) == (3, 14, 2, 2, 'checkin', True), b
        assert sterne(pg, 1) == s0 + 2 and text(pg, "select sum(menge) from schule.sterne where bezug like 'wdh_erlass:10:B:%';") == '20'
        test_versuch(pg, 1, 10, 'blocktest', 113)                          # Flugtest nach dem Erlass, nicht fällig: Obergrenze erreicht -> nichts
        assert ke('B') == b
        pg.sql("update schule.karte_stand set wdh_lerntage = null, faellig_am = now() - interval '1 minute' where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';")
        pg.sql(versuch(1, 112, richtig=False))                             # Fehler nach dem Erlass: normaler Takt (Stufe - 1), Vermerk bleibt
        b2 = ke('B')
        assert (b2['stufe'], b2['lt'], b2['erlass']) == (2, 1, b['erlass']), b2
        pg.sql("update schule.karte_stand set sitzt = false where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';")   # Wiederöffnen: Zähler zurück
        assert (ke('B')['sprung'], ke('B')['erlass']) == (0, None)
        lande('B', 'direkt', faellig=False)                                # Flugtest VOR der ersten Wiederholung: Sprung 0 -> 1 (zählt als übersprungen)
        test_versuch(pg, 1, 10, 'blocktest', 113)
        assert (ke('B')['stufe'], ke('B')['sprung'], ke('B')['erlass']) == (1, 1, None)
        pg.sql("update schule.karte_stand set wdh_lerntage = null, faellig_am = now() - interval '1 minute' where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';")
        pg.sql(versuch(1, 111))                                            # die erste tatsächliche Wiederholung löst den Erlass aus, Obergrenze 2: nur 1
        b = ke('B')
        assert (b['stufe'], b['lt'], b['sprung'], b['erlass']['erlassen']) == (3, 14, 2, 1), b
        pg.sql("update schule.regel set wert = '3' where schluessel = 'wdh_spruenge_max';")
        lande('B', 'direkt', faellig=False)
        test_versuch(pg, 1, 10, 'blocktest', 113)
        pg.sql("update schule.karte_stand set wdh_lerntage = null, faellig_am = now() - interval '1 minute' where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';")
        pg.sql(versuch(1, 111))
        assert (ke('B')['stufe'], ke('B')['lt'], ke('B')['sprung']) == (4, 30, 3)    # Obergrenze 3: beide erlassen, letzte Stufe
        pg.sql("update schule.regel set wert = '2' where schluessel = 'wdh_spruenge_max'; update schule.regel set wert = '0' where schluessel = 'wdh_erlass_sterne';")
        lande('C', 'sauber')
        s0 = sterne(pg, 1)
        pg.sql(versuch(1, 121))
        c = ke('C')
        assert (c['stufe'], c['lt'], c['sprung'], c['erlass']['erlassen']) == (2, 7, 1, 1) and sterne(pg, 1) == s0 + 1, c   # ohne Erlass-Sterne
        pg.sql("update schule.regel set wert = '1' where schluessel = 'wdh_erlass_sterne';")
        for art, erw in (('sturm', 1), (None, 1)):                         # sturm / ohne Landungsart: kein Erlass
            lande('C', art)
            pg.sql(versuch(1, 122))
            c = ke('C')
            assert (c['stufe'], c['erlass']['erlassen']) == (erw, 0), (art, c)
        lande('C', 'direkt')
        pg.sql("update schule.karte_stand set gesetzt_am = now() where lernender_id = 1 and einheit_id = 10 and lernziel = 'C';")   # gesetzt: kein Erlass
        pg.sql(versuch(1, 121))
        assert ke('C')['stufe'] == 1 and ke('C')['erlass']['erlassen'] == 0
        lande('C', 'direkt')
        pg.sql(versuch(1, 121, hilfe=1))                                   # erste Wiederholung mit Tipp: nicht bestanden, danach kein Erlass mehr
        pg.sql("update schule.karte_stand set wdh_lerntage = null, faellig_am = now() - interval '1 minute' where lernender_id = 1 and einheit_id = 10 and lernziel = 'C';")
        pg.sql(versuch(1, 122))
        c = ke('C')
        assert (c['stufe'], c['erlass']['erlassen'], c['erlass']['bestanden']) == (1, 0, False), c
        y = j(pg, "select jsonb_build_object('e', wdh_erlass, 's', wdh_stufe) from schule.karte_stand where lernender_id = 1 and einheit_id = 11 and lernziel = 'Y';")
        assert y['e'] is not None or y['s'] >= 1    # Y hatte offenen Anspruch (ohne Landungsart: bei der ersten Wiederholung kein Erlass)
        fa.append('Erlass: direkt 2 / sauber 1 (Check-in, Mischkarte, Flugtest – Weg im Vermerk), sturm/ohne Art/gesetzt/Tipp: keiner; Flugtest vor der ersten '
                  'Wiederholung zählt gegen die Obergrenze (dann nur 1 erlassen), Flugtest nach dem Erlass: nichts, Fehler nach dem Erlass: Stufe - 1; '
                  'wdh_spruenge_max 3; Erlass-Sterne an/aus; Wiederöffnen setzt zurück; Bestand vor_wd6, offener Anspruch bleibt offen')

        # --- Abbruchfälle
        def negativ(vor, erwartet, was):
            out = pg.sql(f"do $n$ begin {vor} execute $p${einsp}$p$; raise exception 'NEGATIV DURCHGELAUFEN'; end $n$;", 'ERROR:')
            assert erwartet in fehlerzeile(out), (was, fehlerzeile(out)[:2000])
            fa.append(f'Abbruch: {was}')
        negativ("update schule.regel set wert = '\"x\"' where schluessel = 'misch_jede_stau';", 'ungültigen Wert', 'Regel ungültig')
        negativ("update schule.regel set wert = '[\"blocktest\", \"sicherung\"]' where schluessel = 'wdh_test_arten';", 'ungültigen Wert', 'Testart unbekannt')
        negativ("alter trigger versuch_test_wdh on schule.versuch rename to versuch_test_wdh_x;", 'Zwischenzustand', 'Mischstand Funktionen/Trigger')
        negativ("alter table schule.karte_stand rename column wdh_sprung to wdh_sprung_x;", 'nur teilweise', 'Spalten teilweise')
        negativ("alter table schule.wdh_test_sprung drop constraint wdh_test_sprung_pkey; alter table schule.wdh_test_sprung add primary key (testsitzung_id, lernziel, einheit_id);",
                'anders gebaut', 'Tabelle mit anderem Primärschlüssel (Gegenprüfung 1353)')
        negativ("create or replace function schule.misch_takt(p_l bigint) returns jsonb language sql stable set search_path to '' as $f$ select '{}'::jsonb $f$;",
                'nicht im neuen Stand', 'misch_takt fremd')
        negativ(f"execute $x$create or replace function schule.mischkarten_waehlen(p_lernender bigint, p_einheit bigint, p_anzahl integer default 8) returns jsonb language sql volatile set search_path to '' as $f$ select '[]'::jsonb $f$$x$;",
                'nicht den geprüften Stand', 'mischkarten_waehlen fremd')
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
