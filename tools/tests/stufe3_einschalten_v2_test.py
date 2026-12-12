"""Test für STUFE3-EINSCHALTEN v2 (tools/tests/stufe3_einschalten_v2.py, Dateien aus/stufe3_regel_einschalten_v2*.sql, aus/stufe3_regel_zuruecksetzen_v2*.sql).
Teil 1: Dateien auf dem Stand, Bauart (eine do-Anweisung, < 20 000 Bytes, Probe = Einspiel-Datei bis auf v_probe, kein DROP/DELETE, lock_timeout 3 s, jede Abbruchmeldung 'nichts geändert',
  keine starre Katalog-Gesamtzählung), alte Bindungen (Fassung 1) brechen am heutigen Stand.
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten – NICHT die echte Datenbank): Nachbau des Live-Stands (tools/tests/einst_erl_nachbau.py) mit den ECHTEN Live-Texten von karte_buchen (EINST-WDH2,
  md5 090da56f...) und einheit_lesen_intern (md5 dbd307dd..., tools/tests/stufe3_v2_live/), echten Helfern aus der Migration 20261223 (md5 gegen live), Auslöser und Funktionen von EINST-S1, Katalogzeile wie live (md5).
Aufruf: python3 -I tools/tests/stufe3_einschalten_v2_test.py   (endet mit OK)
"""
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import einst_erl_nachbau as N  # noqa: E402
import stufe3_einschalten_v2 as V  # noqa: E402
import stufe3_regel_einspielen as E  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
ZAHL = {}


def ok(gruppe, cond, msg=''):
    ZAHL[gruppe] = ZAHL.get(gruppe, 0) + 1
    assert cond, f'{gruppe}: {msg}'


def lies(n):
    return (AUS / n).read_text(encoding='utf-8')


def code(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    ok('t1', V.dateien() and all(p.read_text(encoding='utf-8') == t for p, t in V.dateien().items()), 'Dateien nicht auf dem Stand des Erzeugers')
    ein, einp, zur, zurp = (lies(n) for n in ('stufe3_regel_einschalten_v2.sql', 'stufe3_regel_einschalten_v2_probe.sql', 'stufe3_regel_zuruecksetzen_v2.sql', 'stufe3_regel_zuruecksetzen_v2_probe.sql'))
    for name, t, probe in (('ein', ein, False), ('einp', einp, True), ('zur', zur, False), ('zurp', zurp, True)):
        b = len(t.encode('utf-8'))
        ok('t1', b < 20000, f'{name} {b} Bytes')
        c = code(t)
        ok('t1', len(re.findall(r'(?m)^do \$', c)) == 1 and c.strip().startswith('do $') and c.strip().endswith(';'), name)
        ok('t1', not re.search(r'(?i)\b(drop|delete|truncate)\b|create trigger', c.replace(V.TRIGGERDEF, '')), name)
        ok('t1', "set_config('lock_timeout', '3s', true)" in c, name)
        ok('t1', 'NICHT vollständig' not in t and 'v_nicht' not in t, f'{name}: Probe darf nie "nicht vollständig" melden')
        ok('t1', not re.search(r"[^<!=]<>|[^<>!:]=\s*(null|any\b)|(?<![a-z_.>:'])(v_w|v_z) (=|<>) ", c), f'{name}: nicht NULL-sichere Vergleiche mit v_w/v_z')
        ok('t1', f"v_probe boolean := {'true' if probe else 'false'};" in c, name)
        ok('t1', 'pg_advisory_xact_lock(hashtext(\'schule.regel_einstellungen\'))' in c and 'pg_get_triggerdef' in c, name)
        for m in re.findall(r"raise exception '([^']*ABBRUCH[^']*)'", c):
            ok('t1', 'nichts geändert' in m, f'{name}: {m}')
        ok('t1', not re.search(r'regel_katalog\)\s*<>\s*\d+|count\(\*\) from schule\.regel_katalog\)\s*=\s*\d+', c), f'{name}: starre Katalogzählung')
    # Probe = Einspiel-Datei bis auf den Schalter (Kopfzeile 1 nennt den Modus)
    for a, b in ((ein, einp), (zur, zurp)):
        x, y = a.split('\n'), b.split('\n')
        d = [(i, p, q) for i, (p, q) in enumerate(zip(x, y)) if p != q]
        ok('t1', len(x) == len(y) and [i for i, _, _ in d if not x[i].startswith('--')] == [i for i, _, _ in d if 'v_probe boolean' in x[i]] and len([1 for i, p, q in d if 'v_probe boolean' in p]) == 1, d[:3])
    ok('t1', 'PROBELAUF bestanden – ' in einp and 'PROBELAUF bestanden – ' in zurp and 'ALLES zurückgerollt' in einp and 'ALLES zurückgerollt' in zurp)
    # alte Bindung: karte_buchen 28265ece... passt zum heutigen Stand nicht mehr
    ok('t1', E.KB_LIVE_MD5 == '28265ece5fe8745fd0d985a1a4312488' and E.KB_LIVE_MD5 in lies('stufe3_regel_einschalten.sql') and V.KB_MD5 != E.KB_LIVE_MD5)
    print('Teil 1 bestanden:', ZAHL['t1'], 'Prüfungen')


def S(pg, q):
    return N.scalar(pg, q)


def katalogzeile_live(pg):
    pg.sql("""update schule.regel_katalog set gruppe = 'ueben', untergruppe = null, einstellbar = 'nein-gesperrt', stufe = null, block = null, typ = 'schalter', json_typ = 'zahl',
      min = '0', max = '1', schritt = '1', standard = '0', aus_wert = null, hat_aus = false, risiko = 'mittel', wirkung_ab = 'nur neue Fälle', bedingungen = '[]', schreibbar = false,
      info = %s::jsonb where schluessel = 'stufe3_nicht_schwer_an';""" % E.sq(json.dumps({
        'titel': 'Zu leichte Stufe-3-Aufgaben zählen nicht als „schwer“', 'status': 'live', 'einheit': '', 'anmerkung': 'Standard 0. Zeigt die Seite nur als gesperrte Zeile.',
        'erklaerung': 'An: 380 Aufgaben, die die Durchsicht als zu leicht gewertet hat, zählen nicht mehr als „die schwere Aufgabe“ für die Landung (Schutzregel: hat eine Etappe keine andere schwere Aufgabe, zählt jede). Aus: wie bisher.',
        'begruendung': V.B_ALT, 'risiko_grund': 'Landungen werden später möglich als bisher bei Aufgaben der Liste', 'heutiger_wert': 0,
        'wirkung_hinweis': 'Wirkt nur über das eigene Einschalt-Paket.', 'bereich_geschaetzt': False}, ensure_ascii=False)))


STUBS = """
alter table schule.einheit add column if not exists version int default 1;
alter table schule.aufgabe add column if not exists reihenfolge int default 0;
create table if not exists schule.thema (id bigint primary key, schluessel text, kurz text);
create table if not exists schule.lernziel_stand (lernender_id bigint, einheit_id bigint, lernziel text, pflicht boolean, status text, sicherungen int);
create table if not exists schule.etappe_text (thema_id bigint, lernziel text, kann text);
create table if not exists schule.route (lernender_id bigint, block_id bigint, art text, status text);
alter table schule.sterne add column if not exists grund text; alter table schule.sterne add column if not exists bezug text;
create or replace function schule.lernziele_anlegen(bigint, bigint) returns void language sql as $$ select $$;
create or replace function schule.offene_entscheiden(bigint) returns void language sql as $$ select $$;
create or replace function schule.etappen_stand(bigint, bigint) returns jsonb language sql as $$ select '{}'::jsonb $$;
create or replace function schule.heute_selbst(bigint) returns jsonb language sql as $$ select '{}'::jsonb $$;
create or replace function schule.heute_bis(bigint) returns jsonb language sql as $$ select '{}'::jsonb $$;
create or replace function schule.flug_ohne_test(bigint, bigint) returns boolean language sql as $$ select false $$;
create or replace function schule.nachtest_stand(bigint, bigint) returns jsonb language sql as $$ select '{}'::jsonb $$;
"""
DATEN = """
insert into schule.lernender (id, ist_test, aktiv, zeitzone, klasse) values (1, false, true, 'Europe/Berlin', 7), (3, true, true, 'Europe/Berlin', 7) on conflict (id) do update set ist_test = excluded.ist_test, aktiv = true;
insert into schule.thema (id, schluessel, kurz) values (901, 't.eins', 'k');
insert into schule.einheit (id, thema_id, status, inhalt) values (901, 901, 'freigegeben', '{}'::jsonb);
-- Etappe A: a1, a4 gelistet (zu leicht), a2 echte schwere, a3 Stufe 2. Etappe B: b1 gelistet, sonst keine schwere (Schutzregel). Etappe C: c1 nicht gelistet, c2 gelistet (zählt nicht mehr)
insert into schule.aufgabe (id, einheit_id, variante_gruppe, pool, freigegeben, stufe, zaehlt, typ, antworttyp, frage) values
  (9001, 901, 'A', 'uebung', true, 3, true, 'fehler', 'auswahl', '{"text": "a1"}'), (9002, 901, 'A', 'uebung', true, 3, true, 'fehler', 'auswahl', '{"text": "a2"}'),
  (9003, 901, 'A', 'uebung', true, 2, true, 'direkt', 'zahl', '{"text": "a3"}'), (9004, 901, 'A', 'uebung', true, 3, true, 'fehler', 'zahl', '{"text": "a4"}'),
  (9011, 901, 'B', 'uebung', true, 3, true, 'fehler', 'auswahl', '{"text": "b1"}'), (9012, 901, 'B', 'uebung', true, 2, true, 'direkt', 'zahl', '{"text": "b2"}'),
  (9021, 901, 'C', 'uebung', true, 3, true, 'fehler', 'auswahl', '{"text": "c1"}'), (9022, 901, 'C', 'uebung', true, 3, true, 'fehler', 'auswahl', '{"text": "c2"}');
"""


def bauen():
    pg = N.bauen(55482)
    try:
        mig = (WURZEL / 'supabase/migrations/20261223_stufe3_regel.sql').read_text(encoding='utf-8')
        pg.sql(STUBS + DATEN)
        pg.sql("create function public.zz_n() returns text language plpgsql as $$ begin return (select count(*)::text from schule.aufgabe_nicht_schwer); exception when others then return 'fehlt'; end $$;")
        # echte Helfer und Tabelle aus der Migration (Texte wörtlich), Schalter 0
        bloecke = re.findall(r'execute \$s3x\$(.*?)\$s3x\$;', mig, re.S)
        for b in bloecke:
            if b.lstrip().startswith(('create table', 'create or replace function')):
                pg.sql(b + ';')
        pg.sql("insert into schule.regel (schluessel, wert, hinweis) values ('stufe3_nicht_schwer_an', '0'::jsonb, 'Nachbau') on conflict (schluessel) do update set wert = '0'::jsonb;")
        ok('t2', S(pg, "select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.aufgabe_schwer_zaehlt(schule.aufgabe)')") == 'c8c707366e80947727af5009f51aea27', 'Helfer 1')
        ok('t2', S(pg, "select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.stufe3_uebungen_markieren(jsonb)')") == '078031833c786be696294455eaf76959', 'Helfer 2')
        # echte Live-Texte von karte_buchen (WDH2) und einheit_lesen_intern
        pg.sql('set check_function_bodies = off;\n' + (WURZEL / 'tools/tests/np_runde_live/karte_buchen_wdh2.sql').read_text(encoding='utf-8')
               + ';\n' + (WURZEL / 'tools/tests/stufe3_v2_live/einheit_lesen_intern.sql').read_text(encoding='utf-8') + ';')
        ok('t2', S(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{E.KB}')") == V.KB_MD5, 'karte_buchen md5')
        ok('t2', S(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{E.EL}')") == V.EL_MD5, 'einheit_lesen_intern md5')
        # Liste der zu leichten Aufgaben (Testliste)
        pg.sql("insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, quelle) select id, 'T:test#' || id, 'Test' from schule.aufgabe where id in (9001, 9004, 9011, 9022);")
        katalogzeile_live(pg)
        ok('t2', S(pg, f"select {V.ROW}") == V.ZEILE_ALT, 'Katalogzeile wie live (md5 e1189b11...)')
        ok('t2', S(pg, "select md5(prosrc) from pg_proc where oid = 'schule.einst_lesen()'::regprocedure") == V.EINST_LESEN_MD5, 'einst_lesen md5')
        ok('t2', S(pg, "select md5(prosrc) from pg_proc where oid = 'schule.einst_regel_geaendert()'::regprocedure") == V.EINST_TRG_MD5, 'einst_regel_geaendert md5')
        return pg
    except BaseException:
        pg.ende()
        raise


SNAP = ("select md5((select md5(string_agg(r::text, '|' order by r.schluessel)) from schule.regel r) || (select md5(string_agg(to_jsonb(k)::text, '|' order by k.schluessel)) from schule.regel_katalog k) "
        "|| (select count(*)::text from schule.regel_protokoll) || public.zz_n() || (select md5(string_agg(to_jsonb(s)::text, '|' order by s.lernender_id, s.einheit_id, s.lernziel)) from schule.karte_stand s)"
        "|| coalesce((select md5(prosrc) from pg_proc where oid = to_regprocedure('%s')), '-') || coalesce((select md5(prosrc) from pg_proc where oid = to_regprocedure('%s')), '-'))" % (E.KB, E.EL))


def szenario(pg, name, vorher, paket, erwartet):
    """Eine Transaktion: Vorbereitung, Paket in Untertransaktion, Meldung muss `erwartet` enthalten UND der Stand nach dem Abbruch ist wie vor dem Paket; am Ende wird ALLES zurückgerollt."""
    sql = f"""do $t$ declare m text := 'KEIN FEHLER'; s0 text; s1 text; begin
  {vorher}
  s0 := ({SNAP});
  begin execute $pkg${paket}$pkg$; exception when others then m := sqlerrm; end;
  s1 := ({SNAP});
  if s0 is distinct from s1 then raise exception 'SZENARIO_FALSCH|Stand geändert|%', m; end if;
  raise exception 'SZENARIO_OK|%', m;
end $t$;"""
    out = pg.sql(sql, erwartet_fehler='SZENARIO_')
    ok('t2', 'SZENARIO_OK|' in out and erwartet in out, f'{name}: erwartet "{erwartet}", war: {out[-500:]}')
    ZAHL['szenarien'] = ZAHL.get('szenarien', 0) + 1


def karte(pg, e, lz):
    return S(pg, f"select coalesce((select schwer_ok::text from schule.karte_stand where lernender_id = 3 and einheit_id = {e} and lernziel = '{lz}'), 'keine')")


def buche(pg, aid):
    pg.sql(f"select schule.karte_buchen(3, {aid}, true, 0::smallint, clock_timestamp());")


def felder(pg):
    r = json.loads(S(pg, "select schule.einheit_lesen_intern(3, 901)::text"))
    return {u['id']: u['schwer_zaehlt'] for u in r['uebungen']}


def teil2():
    pg = bauen()
    try:
        ein, einp, zur, zurp = V.sql_einschalten(False, 4), V.sql_einschalten(True, 4), lies('stufe3_regel_zuruecksetzen_v2.sql'), lies('stufe3_regel_zuruecksetzen_v2_probe.sql')   # Testliste: 4 statt 380 Zeilen
        z0 = S(pg, f"select {V.ROW}")
        # 0. alte Datei (Fassung 1) bricht am heutigen Stand ab
        szenario(pg, 'alte Datei', '', lies('stufe3_regel_einschalten.sql'), 'karte_buchen nicht im STUFE3-REGEL-Stand')
        # 1. Stand vor dem Einschalten: Schalter 0, alle Felder true; Fach (bestehendes schwer_ok)
        ok('t2', all(v for i, v in felder(pg).items() if i not in (9003, 9012)), 'Schalter 0: schwer_zaehlt überall true')
        pg.sql("insert into schule.karte_stand (lernender_id, einheit_id, lernziel) values (3, 901, 'A'), (3, 901, 'B'), (3, 901, 'C');")
        buche(pg, 9001)
        ok('t2', karte(pg, 901, 'A') == 'true', 'Schalter 0: gelistete setzt schwer_ok wie bisher')
        # 2. Probe ändert nichts
        s0 = S(pg, SNAP)
        pg.sql(einp, erwartet_fehler='PROBELAUF bestanden – ')
        ok('t2', S(pg, SNAP) == s0, 'Probe ändert nichts')
        # 3. fremde Stände -> Abbruch ohne Änderung
        el_neu = f"(select pg_get_functiondef(to_regprocedure('{E.EL}')))"
        kb_neu = f"(select pg_get_functiondef(to_regprocedure('{E.KB}')))"
        fn = lambda f, a, b: f"execute replace({f}, {E.sq(a)}, {E.sq(b)});"
        tab = ''
        szenario(pg, 'karte_buchen alter Stand (vor WDH2)', fn(kb_neu, "k.wdh_fehler + 1 >= schule.wd_regel('wdh_fehler_bis_offen', 2)", 'k.wdh_fehler + 1 >= 2'), ein, 'karte_buchen nicht im Stand EINST-WDH2')
        szenario(pg, 'karte_buchen ohne STUFE3-Zeile', fn(kb_neu, E.NEU, E.ANKER), ein, 'karte_buchen nicht im Stand EINST-WDH2')
        szenario(pg, 'einheit_lesen_intern ohne Aufruf', fn(el_neu, E.EL_NEU, E.EL_ANKER), ein, 'einheit_lesen_intern nicht im geprüften Stand')
        szenario(pg, 'einheit_lesen_intern geändert', fn(el_neu, "'kurz', (select t.kurz", "'kurz2', (select t.kurz"), ein, 'einheit_lesen_intern nicht im geprüften Stand')
        szenario(pg, 'einheit_lesen_intern zwei Aufrufe', fn(el_neu, "'misch_ab',", "'x', schule.stufe3_uebungen_markieren(v_ueb), 'misch_ab',"), ein, 'einheit_lesen_intern nicht im geprüften Stand')
        szenario(pg, 'Helfer 1 verändert', "execute replace(pg_get_functiondef('schule.aufgabe_schwer_zaehlt(schule.aufgabe)'::regprocedure), '-- STUFE3-REGEL:', '-- X');", ein, 'aufgabe_schwer_zaehlt(schule.aufgabe) nicht im geprüften Stand')
        szenario(pg, 'Helfer 2 verändert', "execute replace(pg_get_functiondef('schule.stufe3_uebungen_markieren(jsonb)'::regprocedure), '-- STUFE3-REGEL-C:', '-- X');", ein, 'stufe3_uebungen_markieren(jsonb) nicht im geprüften Stand')
        szenario(pg, 'Tabelle mit 379 Zeilen', 'delete from schule.aufgabe_nicht_schwer where aufgabe_id = 9004;', ein, 'Tabelle nicht mit 4 Einträgen')
        szenario(pg, 'Regelwert 2', "update schule.regel set wert = '2'::jsonb where schluessel = 'stufe3_nicht_schwer_an';", ein, 'unerwarteter Wert')
        szenario(pg, 'Regel fehlt', "delete from schule.regel where schluessel = 'stufe3_nicht_schwer_an';", ein, 'fehlt oder unerwarteter Wert')
        szenario(pg, 'Auslöser abgeschaltet', 'alter table schule.regel disable trigger regel_einst_revision;', ein, 'Auslöser regel_einst_revision nicht im geprüften Stand')
        szenario(pg, 'Auslöser auf Katalog', 'create trigger x after update on schule.regel_katalog for each row execute function schule.einst_regel_geaendert();', ein, 'Auslöser regel_einst_revision nicht im geprüften Stand')
        szenario(pg, 'Katalogtext fremd', "update schule.regel_katalog set info = info || '{\"titel\": \"x\"}' where schluessel = 'stufe3_nicht_schwer_an';", ein, 'weder wie live')
        szenario(pg, 'Schalter 1, Text alt', "update schule.regel set wert = '1'::jsonb where schluessel = 'stufe3_nicht_schwer_an';", ein, 'Schalter und Katalogtext passen nicht zusammen')
        szenario(pg, 'Katalogzeile entsperrt', "update schule.regel_katalog set schreibbar = true where schluessel = 'stufe3_nicht_schwer_an';", ein, 'fehlt oder ist nicht gesperrt')
        szenario(pg, 'Rücknahme bei Schalter 0 + Text alt: nichts zu tun', '', zur, 'KEIN FEHLER')

        # 3b. NULL-Sicherheit: fehlende Objekte -> eindeutiger Abbruch vor jeder Änderung, für Einspielen, Probe, Rücknahme und deren Probe
        alle = (('Einspielen', ein), ('Probe', einp), ('Rücknahme', zur), ('Rücknahme-Probe', zurp))
        negativ = [
            ('karte_buchen fehlt', f"execute 'drop function ' || '{E.KB}' || ' cascade';", 'fehlt: karte_buchen'),
            ('einheit_lesen_intern fehlt', f"execute 'drop function ' || '{E.EL}' || ' cascade';", 'fehlt: einheit_lesen_intern'),
            ('Helfer aufgabe_schwer_zaehlt fehlt', "drop function schule.aufgabe_schwer_zaehlt(schule.aufgabe) cascade;", 'fehlt: aufgabe_schwer_zaehlt'),
            ('Helfer stufe3_uebungen_markieren fehlt', "drop function schule.stufe3_uebungen_markieren(jsonb) cascade;", 'fehlt: stufe3_uebungen_markieren'),
            ('Tabelle aufgabe_nicht_schwer fehlt', "drop table schule.aufgabe_nicht_schwer cascade;", 'fehlt: aufgabe_nicht_schwer'),
            ('Regelzeile fehlt', "delete from schule.regel where schluessel = 'stufe3_nicht_schwer_an';", 'fehlt oder unerwarteter Wert'),
            ('Katalogzeile fehlt', "delete from schule.regel_katalog where schluessel = 'stufe3_nicht_schwer_an';", 'fehlt oder ist nicht gesperrt'),
            ('Auslöser fehlt', 'drop trigger regel_einst_revision on schule.regel;', 'Auslöser regel_einst_revision nicht im geprüften Stand'),
        ]
        for dname, d in alle:
            for nname, vor, erw in negativ:
                szenario(pg, f'{dname}: {nname}', vor, d, erw)
        szenario(pg, 'Probe: kein Testkind -> Abbruch statt "nicht vollständig"', 'update schule.lernender set ist_test = false;', einp, 'Wirkungsprobe nicht möglich')
        szenario(pg, 'Probe: Etappe ohne passende Aufgabe -> Abbruch', "update schule.aufgabe set freigegeben = false where id in (9002, 9021);", einp, 'Wirkungsprobe nicht möglich')
        szenario(pg, 'Tabelle leer', 'delete from schule.aufgabe_nicht_schwer;', ein, 'Tabelle nicht mit 4 Einträgen')
        ZAHL['negativ_dateien'] = len(alle)
        ZAHL['aus3'] = 1
        # 4. Einschalten
        rev0 = int(S(pg, "select revision from schule.regel_katalog where schluessel = 'stufe3_nicht_schwer_an'"))
        n0, p0 = S(pg, "select count(*) from schule.regel_katalog"), int(S(pg, "select count(*) from schule.regel_protokoll"))
        out = pg.sql(ein)
        ok('t2', 'STUFE3-REGEL EINSCHALTEN eingeschaltet; Schalter 1; 4 gelistet' in out, out[-400:])
        print('Meldung Einschalten:', [l for l in out.split('\n') if 'EINSCHALTEN' in l][0][:300])
        ok('t2', S(pg, "select wert from schule.regel where schluessel = 'stufe3_nicht_schwer_an'") == '1')
        ok('t2', int(S(pg, "select revision from schule.regel_katalog where schluessel = 'stufe3_nicht_schwer_an'")) == rev0 + 1, 'Revision +1')
        ok('t2', int(S(pg, "select count(*) from schule.regel_protokoll")) == p0 + 1 and S(pg, "select count(*) from schule.regel_katalog") == n0, 'Protokoll +1, Katalog gleich viele Zeilen')
        ok('t2', S(pg, f"select {V.ROW}") == V.ZEILE_NEU and S(pg, f"select {V.ROW}") != z0)
        ok('t2', S(pg, "select info->>'heutiger_wert' || '|' || (info->>'begruendung' = %s)::text from schule.regel_katalog where schluessel = 'stufe3_nicht_schwer_an'" % E.sq(V.B_NEU)) == '1|true')
        # Fach: bestehendes schwer_ok bleibt; Felder; gelistete setzt nicht, echte setzt; Schutzregel
        ok('t2', karte(pg, 901, 'A') == 'true', 'bestehendes schwer_ok bleibt beim Einschalten')
        f = felder(pg)
        ok('t2', f[9001] is False and f[9004] is False and f[9002] is True and f[9003] is False, f'Felder Etappe A: {f}')
        ok('t2', f[9011] is True, 'Etappe B (keine echte schwere): Schutzregel, gelistete zählt weiter')
        ok('t2', f[9022] is False and f[9021] is True, 'Etappe C: gelistete nicht, echte ja')
        pg.sql("update schule.karte_stand set schwer_ok = false, sitzt = false, gezaehlt = '{}'::jsonb where lernender_id = 3;")
        buche(pg, 9001); ok('t2', karte(pg, 901, 'A') == 'false', 'gelistete setzt schwer_ok nicht mehr')
        buche(pg, 9004); ok('t2', karte(pg, 901, 'A') == 'false', 'zweite gelistete setzt nicht')
        buche(pg, 9002); ok('t2', karte(pg, 901, 'A') == 'true', 'echte setzt schwer_ok')
        buche(pg, 9011); ok('t2', karte(pg, 901, 'B') == 'true', 'Schutzregel: Etappe ohne echte schwere Aufgabe, gelistete zählt weiter')
        buche(pg, 9022); ok('t2', karte(pg, 901, 'C') == 'false', 'Etappe C: gelistete setzt nicht')
        buche(pg, 9021); ok('t2', karte(pg, 901, 'C') == 'true', 'Etappe C: echte setzt')
        # 5. Zweitlauf
        s1 = S(pg, SNAP)
        out = pg.sql(ein)
        ok('t2', 'schon eingeschaltet, nichts geändert' in out and S(pg, SNAP) == s1, 'Zweitlauf nichts')
        # Probe im eingeschalteten Zustand ändert nichts
        pg.sql(einp, erwartet_fehler='PROBELAUF bestanden – ')
        ok('t2', S(pg, SNAP) == s1)
        # 6. Rücknahme: Probe, Abbruch bei fremdem Text, echte Rücknahme, Zweitlauf, erneut Einschalten
        pg.sql(zurp, erwartet_fehler='RÜCKNAHME PROBELAUF bestanden – ')
        ok('t2', S(pg, SNAP) == s1, 'Probe der Rücknahme ändert nichts')
        szenario(pg, 'Rücknahme, Katalogtext fremd', "update schule.regel_katalog set info = info || '{\"titel\": \"x\"}' where schluessel = 'stufe3_nicht_schwer_an';", zur, 'weder wie live')
        szenario(pg, 'Rücknahme, Auslöser abgeschaltet', 'alter table schule.regel disable trigger regel_einst_revision;', zur, 'Auslöser regel_einst_revision nicht im geprüften Stand')
        szenario(pg, 'Einschalten bei Schalter 1 und Text neu: nichts zu tun', '', ein, 'KEIN FEHLER')
        rev1 = int(S(pg, "select revision from schule.regel_katalog where schluessel = 'stufe3_nicht_schwer_an'"))
        out = pg.sql(zur)
        ok('t2', 'zurückgenommen (Schalter 0, alter Text)' in out, out[-300:])
        ok('t2', S(pg, "select wert from schule.regel where schluessel = 'stufe3_nicht_schwer_an'") == '0' and S(pg, f"select {V.ROW}") == z0 and int(S(pg, "select revision from schule.regel_katalog where schluessel = 'stufe3_nicht_schwer_an'")) == rev1 + 1)
        ok('t2', all(v for i, v in felder(pg).items() if i not in (9003, 9012)), 'nach Rücknahme zählen alle wie vorher')
        ok('t2', karte(pg, 901, 'A') == 'true', 'Karten unberührt')
        s2 = S(pg, SNAP)
        out = pg.sql(zur)
        ok('t2', 'schon ausgeschaltet, nichts geändert' in out and S(pg, SNAP) == s2, 'Zweitlauf der Rücknahme nichts')
        out = pg.sql(ein)
        ok('t2', 'eingeschaltet; Schalter 1' in out and S(pg, f"select {V.ROW}") == V.ZEILE_NEU, 'erneutes Einschalten')
        ok('t2', int(S(pg, "select revision from schule.regel_katalog where schluessel = 'stufe3_nicht_schwer_an'")) == rev1 + 2)
        # 7. Seiten-Lesefunktion
        ok('t2', S(pg, "select count(*) from jsonb_array_elements(schule.einst_lesen()->'regeln') e where e->>'schluessel' = 'stufe3_nicht_schwer_an' and e->>'heutiger_wert' = '1' and e->>'wert' = '1'") == '1')
        # 8. künstliche Etappe ohne echte schwere Aufgabe (nur gelistete): jede zählt weiter
        pg.sql("insert into schule.aufgabe (id, einheit_id, variante_gruppe, pool, freigegeben, stufe, zaehlt, typ, antworttyp, frage) values (9031, 901, 'D', 'uebung', true, 3, true, 'fehler', 'auswahl', '{\"text\": \"d1\"}'), (9032, 901, 'D', 'uebung', true, 3, true, 'fehler', 'auswahl', '{\"text\": \"d2\"}');"
               "insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, quelle) values (9031, 'T:test#9031', 'Test'), (9032, 'T:test#9032', 'Test');")
        f = felder(pg)
        ok('t2', f[9031] is True and f[9032] is True, 'künstliche Etappe: beide gelistet, keine echte -> beide zählen')
        print('Teil 2 bestanden:', ZAHL)
    finally:
        pg.ende()


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
