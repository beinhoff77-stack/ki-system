"""Test für EINST-WDH: tools/tests/einst_wdh_einspielen.py, Migration 20270102_einst_wdh.sql, Probe und Rücknahme unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; Migration = Einspiel-Datei; zwei Katalogzeilen (typ zahl 0..1, Stufe 1, schreibbar); drei Funktionen ersetzt (md5 alt = live, neu = Erzeuger);
  eine do-Anweisung ohne DROP/DELETE/Trigger; Texte enthalten die Pflichtaussagen.
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten – NICHT die echte Datenbank): Nachbau von EINST-S1 (Migration 20261226 wörtlich) mit den ECHTEN Funktionstexten wd_regel und
  sterne_regel, zwei Regelzeilen als JSON-Zahl und je einem Leser. Geprüft: die Lücke heute (12.0 über die Seite angenommen, Leser wirft); Abbrüche; Probe (zurückgerollt);
  Einspielen, Zweitlauf; Zahlendarstellung (1.0, 0.0, 1e0, 1.00, -0, 100e-2, 1e30, 12.0, 1.2e1) – was wird gespeichert, was liest der echte Leser; Leser alt gegen neu über eine Wertematrix;
  Seiten-Schnittstelle; Rücknahme (abschalten statt löschen, Revision bleibt, alte Funktionstexte exakt) und erneutes Einspielen (Revision + 1); alte Formulare danach; Sperre.
Teil 3 (zweiter Nachbau: WD-6-Nachbau mit karte_buchen NB-S2 + STUFE3-REGEL + WDH-R2-Stelle, karte_wdh_ereignis, karte_wdh_zaehler, Trigger, Versuch -> Buchung):
  die Schalter werden über die SEITE umgelegt, geprüft wird der Fachablauf.
Aufruf: python3 -I tools/tests/einst_wdh_test.py   (endet mit OK)
"""
import os
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import einst_wdh_einspielen as E  # noqa: E402
import einst_s1_einspielen as S1E  # noqa: E402
import einst_s1_test as S1T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import wd6_test as W6T  # noqa: E402
import cockpit_s1_test as C1T  # noqa: E402
import stufe3_regel_einspielen as S3  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j, fehlerzeile, api, setzen, regeln, wert, code = S1T.text, S1T.j, S1T.fehlerzeile, S1T.api, S1T.setzen, S1T.regeln, S1T.wert, S1T.code
LIVE_KB = '0c3226bf108a394158edb286a86e6fe6'
LIVE_ZAEHLER = '726f12cd5e3bc036b3f75cf962f62317'
LIVE_KE = '80e2d20d3df01cae6795a2be342f19ad'
KB = 'schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'
R2_ANKER = "k.wdh_fehler := 1; k.wdh_stufe := greatest(k.wdh_stufe - 1, 0); k.faellig_am := p_zeit + interval '1 day';"
R2_NEU = ("k.wdh_fehler := 1; if schule.wd_regel('wdh_rueckfall', 0) = 1 then k.wdh_stufe := greatest(k.wdh_stufe - 1, 0); end if; "
          "k.faellig_am := p_zeit + interval '1 day'; -- WDH-R2")
ZAEHLER_SRC = """
declare v_b text; v_art text; v_alt jsonb;
begin
  if (new.richtig <= old.richtig and new.falsch <= old.falsch) or not old.sitzt then return new; end if;
  if schule.wd_regel('wdh_fragen_zaehlen', 1) <> 1 then return new; end if;
  if coalesce(current_setting('schule.kein_wdh', true), '') = '1' then return new; end if;
  if old.wdh_stufe is null or old.wdh_stufe not between 0 and 4 then return new; end if;
  begin
    if not coalesce(schule.karte_faellig(old), false) then return new; end if;
    v_b := chr(65 + old.wdh_stufe);
    v_art := case when new.falsch > old.falsch then 'falsch'
                  when coalesce(nullif(current_setting('schule.antwort_hilfe', true), ''), '0')::int > 0 then 'tipp' else 'richtig' end;
    v_alt := coalesce(new.wdh_fragen, '{}'::jsonb);
    new.wdh_fragen := jsonb_set(v_alt, array[v_b], coalesce(v_alt->v_b, '{}'::jsonb)
                                 || jsonb_build_object(v_art, coalesce((v_alt->v_b->>v_art)::int, 0) + 1), true);
  exception when others then
    null;
  end;
  return new;
end
"""


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/einst_wdh_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    einsp = (AUS / 'einst_wdh_einspielen.sql').read_text(encoding='utf-8')
    probe = (AUS / 'einst_wdh_probe.sql').read_text(encoding='utf-8')
    rueck = (AUS / 'einst_wdh_ruecknahme.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'PROBELAUF' not in ohne_kommentar(einsp)
    z, za = E.zeilen(), E.zeilen(True)
    assert [x['schluessel'] for x in z] == ['wdh_rueckfall', 'wdh_fragen_zaehlen']
    for x in z:
        assert x['typ'] == 'zahl' and (x['min'], x['max'], x['schritt']) == (0, 1, 1) and x['schreibbar'] and x['einstellbar'] == 'ja' and x['stufe'] == 1
        assert x['gruppe'] == 'wiederholung' and x['untergruppe'] == 'Wiederholungsstufen' and x['info']['titel'] and x['info']['erklaerung']
    assert all(not x['schreibbar'] and x['einstellbar'] == 'nein-technisch' for x in za)
    assert z[0]['standard'] == 0 and z[1]['standard'] == 1
    e1 = z[1]['info']['erklaerung']
    assert 'mitten in einer Wiederholung' in e1 and 'nicht nachgezählt' in e1 and 'unvollständig' in e1
    assert all(E.NEU_MD5[f] != E.ALT_MD5[f] for f in E.FKT3) and len(set(E.NEU_MD5.values())) == 3
    for t, tag, n_fn in ((einsp, 'do $ew$', 3), (probe, 'do $ew$', 3), (rueck, 'do $ewz$', 3)):
        c = ohne_kommentar(t)
        assert c.strip().startswith(tag) and c.strip().endswith(';')
        assert not re.search(r'(?i)\bdrop\s+\w+|\btruncate\s|create trigger|disable trigger|\bdelete\s+from\b', c), tag
        assert not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', c)
        assert len(re.findall(r'(?i)create or replace function', c)) == n_fn, tag
    for t in (einsp, rueck):
        assert not re.search(r'(?i)\bupdate\s+schule\.regel\s+set|insert into schule\.regel\s', ohne_kommentar(t))
    assert 'ALLES zurückgerollt' in probe
    print('Teil 1 bestanden')
    return probe, einsp, rueck


def attribute(pg):
    return text(pg, "select md5(string_agg(p.oid::regprocedure::text || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') "
                    "|| p.prolang::text || p.prorettype::text, '|' order by p.oid::regprocedure::text)) from pg_proc p where p.oid in "
                    f"({', '.join(chr(39) + f + chr(39) + '::regprocedure' for f in E.FKT3)});")


def md5s(pg):
    return {f: text(pg, f"select md5(prosrc) from pg_proc where oid = '{f}'::regprocedure;") for f in E.FKT3}


def nachbau(pg):
    pg.sql(S1T.nachbau_sql())
    pg.sql("create function schule.wd_regel(p text, p_std integer) returns integer language sql stable set search_path to '' as $wd$" + E.WDR_ALT + "$wd$;\n"
           "revoke all on function schule.wd_regel(text, integer) from public;\n"
           "create function schule.sterne_regel(p text) returns integer language sql stable set search_path to '' as $st$" + E.STR_ALT + "$st$;\n"
           "insert into schule.regel (schluessel, wert, hinweis) values ('wdh_rueckfall', '0'::jsonb, 'Nachbau'), ('wdh_fragen_zaehlen', '1'::jsonb, 'Nachbau');\n"
           "create function schule.leser_rueckfall(a int) returns int language sql stable as $l$ select schule.wd_regel('wdh_rueckfall', 0) $l$;\n"
           "create function schule.leser_zaehlen(a int) returns int language sql stable as $l$ select schule.wd_regel('wdh_fragen_zaehlen', 1) $l$;")
    pg.paket((WURZEL / 'supabase/migrations/20261226_einst_s1.sql').read_text(encoding='utf-8'))
    assert text(pg, "select count(*) from schule.regel_katalog;") == '64'
    assert md5s(pg) == E.ALT_MD5, md5s(pg)


def teil2(probe, einsp, rueck):
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    os.environ.setdefault('RB_PG_PORT', '55477')
    pg = T.PG(T.pg_bin())
    try:
        nachbau(pg)
        attr0 = attribute(pg)

        def n_katalog():
            return text(pg, "select count(*) from schule.regel_katalog;")

        rev = regeln(pg)['sterne_uebung_richtig']['revision']
        a = setzen(pg, [('sterne_uebung_richtig', 15.0, rev)], 'luecke-0001')
        assert a['ok'] and a['geaendert'], a
        assert text(pg, "select wert::text from schule.regel where schluessel = 'sterne_uebung_richtig';") == '15.0'
        pg.sql("select schule.sterne_regel('sterne_uebung_richtig');", 'invalid input syntax for type integer')
        pg.sql("update schule.regel set wert = '10'::jsonb where schluessel = 'sterne_uebung_richtig';")
        print('Lücke heute bestätigt (Nachbau, alte Funktionen)')

        faelle = (
            ("create or replace function schule.wd_regel(p text, p_std integer) returns integer language sql stable set search_path to '' as $$ select 0 $$;", 'ABBRUCH'),
            ("update schule.regel set wert = 'true'::jsonb where schluessel = 'wdh_rueckfall';", 'ABBRUCH'),
            ("update schule.regel set wert = '1.0'::jsonb where schluessel = 'wdh_rueckfall';", 'ABBRUCH'),
            ("update schule.regel set wert = '2'::jsonb where schluessel = 'wdh_fragen_zaehlen';", 'ABBRUCH'),
            ("delete from schule.regel where schluessel = 'wdh_rueckfall';", 'ABBRUCH'),
            ("drop function schule.leser_zaehlen(int);", 'ABBRUCH'),
            ("update schule.regel_katalog set schreibbar = true where schluessel = 'misch_jede';", 'ABBRUCH'),
            ("alter table schule.regel disable trigger regel_einst_revision;", 'ABBRUCH'),
        )
        for sql, f in faelle:
            assert f in fehlerzeile(pg.sql(sql + '\n' + einsp, 'ERROR:')), sql
            assert f in fehlerzeile(pg.sql(sql + '\n' + probe, 'ERROR:')), sql
            assert n_katalog() == '64' and md5s(pg) == E.ALT_MD5
        print('Abbrüche bestanden:', len(faelle), 'Fälle')
        teil = "insert into schule.regel_katalog (schluessel, gruppe, einstellbar, typ, risiko) values ('wdh_rueckfall', 'wiederholung', 'nein-technisch', 'zahl', 'niedrig');"
        o = fehlerzeile(pg.sql(teil + '\n' + einsp, 'ERROR:'))
        assert 'ABBRUCH' in o, o
        assert n_katalog() == '64' and md5s(pg) == E.ALT_MD5

        halter = threading.Thread(target=lambda: text(pg, "select pg_advisory_xact_lock(hashtext('schule.regel_einstellungen')), pg_sleep(6);"))
        halter.start(); time.sleep(1.5)
        o = fehlerzeile(pg.sql(einsp, 'ERROR:'))
        halter.join()
        assert 'ABBRUCH' in o or 'lock' in o.lower(), o
        assert n_katalog() == '64' and md5s(pg) == E.ALT_MD5
        print('Sperre bestanden:', o[:150])

        o = fehlerzeile(pg.sql(probe, 'ERROR:'))
        assert 'EINST-WDH PROBELAUF bestanden' in o and len(o) < 700, o
        print('Probe:', o[:600])
        assert n_katalog() == '64' and md5s(pg) == E.ALT_MD5 and attribute(pg) == attr0 and wert(pg, 'wdh_rueckfall') == 0

        out = pg.paket(einsp)
        print('Einspielen:', out.strip()[-400:])
        assert md5s(pg) == E.NEU_MD5 and attribute(pg) == attr0
        out2 = pg.paket(einsp)
        print('Zweitlauf:', out2.strip()[-300:])
        assert 'schon eingespielt' in out2
        assert n_katalog() == '66' and text(pg, "select count(*) from schule.regel_katalog where schreibbar;") == '17'
        assert text(pg, "select string_agg(schluessel || '=' || revision, ',' order by schluessel) from schule.regel_katalog where schluessel like 'wdh_%' and schluessel in ('wdh_rueckfall','wdh_fragen_zaehlen');") == 'wdh_fragen_zaehlen=0,wdh_rueckfall=0'

        def roh(key, lit, anfrage):
            r = regeln(pg)[key]
            s = pg.sql("select schule.einst_setzen(0, 'test', jsonb_build_object('anfrage_id', '" + anfrage + "', 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', '" + key + "', 'wert', '" + lit + "'::jsonb, 'revision', " + str(r['revision']) + "))))::text;")
            gesp = text(pg, f"select wert::text from schule.regel where schluessel = '{key}';")
            lesen = text(pg, f"select case when '{key}' like 'sterne%' then schule.sterne_regel('{key}') else schule.wd_regel('{key}', 99) end;")
            res = 'EINST_GANZZAHL' if 'EINST_GANZZAHL' in s else 'EINST_BEREICH' if 'EINST_BEREICH' in s else 'EINST_SCHRITT' if 'EINST_SCHRITT' in s else 'angenommen' if '"ok": true' in s else s
            return res, gesp, lesen
        erg = {}
        for k, lit, soll in (('wdh_rueckfall', '1.0', ('EINST_GANZZAHL', '0', '0')), ('wdh_rueckfall', '0.0', ('EINST_GANZZAHL', '0', '0')),
                             ('wdh_rueckfall', '1.00', ('EINST_GANZZAHL', '0', '0')), ('wdh_rueckfall', '-0.0', ('EINST_GANZZAHL', '0', '0')),
                             ('wdh_rueckfall', '100e-2', ('EINST_GANZZAHL', '0', '0')), ('wdh_rueckfall', '1e0', ('angenommen', '1', '1')),
                             ('wdh_rueckfall', '-0', ('angenommen', '0', '0')), ('wdh_rueckfall', '0e0', ('angenommen', '0', '0')),
                             ('sterne_uebung_richtig', '15.0', ('EINST_GANZZAHL', '10', '10')), ('sterne_uebung_richtig', '1.5e1', ('angenommen', '15', '15')),
                             ('sterne_uebung_richtig', '1e30', ('EINST_BEREICH', '15', '15')), ('cockpit_lerntage', '12.0', ('EINST_GANZZAHL', '20', '20')),
                             ('cockpit_lerntage', '12.00', ('EINST_GANZZAHL', '20', '20'))):
            erg[(k, lit)] = roh(k, lit, f'zahl-{len(erg):04d}-x')
            assert erg[(k, lit)] == soll, ((k, lit), erg[(k, lit)], soll)
        pg.sql("update schule.regel set wert = '10'::jsonb where schluessel = 'sterne_uebung_richtig'; update schule.regel set wert = '0'::jsonb where schluessel = 'wdh_rueckfall';")
        print('Zahlendarstellung (Schlüssel, Eingabe) -> (Antwort, gespeichert, Leser liest):')
        for k, v in erg.items():
            print('  ', k, v)

        # Leser alt gegen neu
        pg.sql("create function schule.wd_regel_alt(p text, p_std integer) returns integer language sql stable set search_path to '' as $a$" + E.WDR_ALT + "$a$;\n"
               "create function schule.sterne_regel_alt(p text) returns integer language sql stable set search_path to '' as $a$" + E.STR_ALT + "$a$;\n"
               "create table pruef (w text, o_wd text, n_wd text, o_st text, n_st text);\n"
               "do $m$ declare w text; a text; b text; c text; d text; begin\n"
               "  for w in select unnest(array['0', '1', '12', '-5', '12.0', '1.00', '-0.0', '0.0', '1.5', '\"3\"', 'true', 'null', '[]', '{}', '2147483647', '2147483648', '1e30', '\"abc\"', '\"12.0\"', '99999999999']) loop\n"
               "    update schule.regel set wert = w::jsonb where schluessel = 'cockpit_lerntage';\n"
               "    begin a := schule.wd_regel_alt('cockpit_lerntage', 77)::text; exception when others then a := 'FEHLER'; end;\n"
               "    begin b := schule.wd_regel('cockpit_lerntage', 77)::text; exception when others then b := 'FEHLER'; end;\n"
               "    begin c := schule.sterne_regel_alt('cockpit_lerntage')::text; exception when others then c := 'FEHLER'; end;\n"
               "    begin d := schule.sterne_regel('cockpit_lerntage')::text; exception when others then d := 'FEHLER'; end;\n"
               "    insert into pruef values (w, a, b, c, d);\n"
               "  end loop; end $m$;\n"
               "update schule.regel set wert = '20'::jsonb where schluessel = 'cockpit_lerntage';")
        m = {r[0]: r[1:] for r in (z.split('|') for z in text(pg, "select w || '|' || o_wd || '|' || n_wd || '|' || o_st || '|' || n_st from pruef order by w;").split('\n'))}
        geaendert = {w: v for w, v in m.items() if v[0] != v[1] or v[2] != v[3]}
        print('Leser alt/neu, geänderte Werte:', geaendert)
        assert set(geaendert) == {'12.0', '1.00', '-0.0', '0.0'} and all(v[0] == 'FEHLER' and v[1] != 'FEHLER' for v in geaendert.values())
        assert all(v[0] == v[2] and v[1] == v[3] for w, v in m.items() if w != 'null') and m['null'] == ['77', '77', '0', '0']
        assert m['1.5'][1] == 'FEHLER' and m['true'][1] == 'FEHLER' and m['"abc"'][1] == 'FEHLER' and m['2147483648'][1] == 'FEHLER' and m['"3"'][1] == '3' and m['null'][1] == '77'
        assert text(pg, "select count(*) from schule.regel r where jsonb_typeof(r.wert) = 'number' and (r.wert #>> '{}') ~ '^-?[0-9]{1,9}$' and schule.wd_regel_alt(r.schluessel, 5) is distinct from schule.wd_regel(r.schluessel, 5);") == '0'
        pg.sql("drop table pruef; drop function schule.wd_regel_alt(text, integer); drop function schule.sterne_regel_alt(text);")

        # Seiten-Schnittstelle
        le = api(pg, 'schule_einstellungen_lesen', 'lern:t1', {})
        assert le['freigegeben_stufen'] == [1] and len(le['regeln']) == 50, len(le['regeln'])
        r = {x['schluessel']: x for x in le['regeln']}
        for s, w in (('wdh_rueckfall', 0), ('wdh_fragen_zaehlen', 1)):
            x = r[s]
            assert x['wert'] == w and x['schreibbar'] and x['typ'] == 'zahl' and (x['min'], x['max'], x['schritt'], x['stufe']) == (0, 1, 1, 1)
        rv0 = r['wdh_rueckfall']['revision']
        a = setzen(pg, [('wdh_rueckfall', 1, rv0)], 'wdh-0001')
        assert a['ok'] and a['geaendert'], a
        assert text(pg, "select jsonb_typeof(wert) || '/' || wert::text || '/' || schule.leser_rueckfall(1) from schule.regel where schluessel = 'wdh_rueckfall';") == 'number/1/1'
        for w, c in ((True, 'EINST_TYP'), ('1', 'EINST_TYP'), (2, 'EINST_BEREICH'), (-1, 'EINST_BEREICH'), (0.5, 'EINST_GANZZAHL')):
            assert code(setzen(pg, [('wdh_rueckfall', w, rv0 + 1)], 'wdh-f-' + c + str(w))) == [c], (w, c, code(setzen(pg, [('wdh_rueckfall', w, rv0 + 1)], 'wdh-g-' + c + str(w))))
        assert code(setzen(pg, [('wdh_rueckfall', 0, rv0)], 'wdh-alt-0001')) == ['EINST_STAND_VERALTET']
        c = setzen(pg, [('wdh_rueckfall', 0, rv0 + 1), ('wdh_fragen_zaehlen', 5, regeln(pg)['wdh_fragen_zaehlen']['revision'])], 'wdh-0003')
        assert not c['ok'] and wert(pg, 'wdh_rueckfall') == 1
        d = setzen(pg, [('wdh_rueckfall', 0, rv0 + 1), ('wdh_fragen_zaehlen', 0, regeln(pg)['wdh_fragen_zaehlen']['revision'])], 'wdh-0004')
        assert d['ok'] and wert(pg, 'wdh_rueckfall') == 0 and wert(pg, 'wdh_fragen_zaehlen') == 0
        setzen(pg, [('wdh_fragen_zaehlen', 1, regeln(pg)['wdh_fragen_zaehlen']['revision'])], 'wdh-0005')
        form_a = regeln(pg)['wdh_rueckfall']['revision']
        form_alt = rv0
        print('Seiten-Schnittstelle bestanden; Revision wdh_rueckfall vor Rücknahme:', form_a)

        # Rücknahme
        try:
            o = pg.paket(rueck)
        except AssertionError as ex:
            raise AssertionError('DIREKT: ' + fehlerzeile(pg.sql(rueck, 'ERROR:'))[:800])
        print('Rücknahme:', o.strip()[-400:])
        assert md5s(pg) == E.ALT_MD5 and attribute(pg) == attr0
        assert n_katalog() == '66' and text(pg, "select count(*) from schule.regel_katalog where schreibbar;") == '15'
        assert text(pg, "select string_agg(einstellbar || '/' || schreibbar || '/' || revision, ',' order by schluessel) from schule.regel_katalog where schluessel in ('wdh_rueckfall', 'wdh_fragen_zaehlen');").startswith('nein-technisch/false/')
        assert code(setzen(pg, [('wdh_rueckfall', 1, form_a)], 'nach-rn-0001')) == ['EINST_GESPERRT']
        assert 'nichts zu tun' in pg.paket(rueck)
        pg.sql("update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_rueckfall'; update schule.regel set wert = '0'::jsonb where schluessel = 'wdh_rueckfall';")
        rev_rn = int(text(pg, "select revision from schule.regel_katalog where schluessel = 'wdh_rueckfall';"))
        assert rev_rn == form_a + 2, (rev_rn, form_a)

        # Neuinstallation
        out = pg.paket(einsp)
        print('Neuinstallation:', out.strip()[-300:])
        assert md5s(pg) == E.NEU_MD5 and attribute(pg) == attr0
        rev_neu = int(text(pg, "select revision from schule.regel_katalog where schluessel = 'wdh_rueckfall';"))
        assert rev_neu == rev_rn + 1, (rev_neu, rev_rn)
        for alt in range(0, rev_neu):
            x = setzen(pg, [('wdh_rueckfall', 1, alt)], f'formular-{alt:04d}-alt')
            assert code(x) == ['EINST_STAND_VERALTET'] and wert(pg, 'wdh_rueckfall') == 0, (alt, x)
        ok = setzen(pg, [('wdh_rueckfall', 1, rev_neu)], 'formular-neu-0001')
        assert ok['ok'] and wert(pg, 'wdh_rueckfall') == 1
        setzen(pg, [('wdh_rueckfall', 0, rev_neu + 1)], 'formular-neu-0002')
        print('Revision über Rücknahme/Neuinstallation bestanden: vorher', form_a, '-> Direktänderungen', rev_rn, '-> Neuinstallation', rev_neu, '; alte Formulare 0..', rev_neu - 1, 'abgelehnt')

        for sql, f in (("update schule.regel_katalog set risiko = 'hoch' where schluessel = 'wdh_rueckfall';", 'ABBRUCH'),
                       ("create or replace function schule.sterne_regel(p text) returns integer language sql stable set search_path to '' as $$ select 1 $$;", 'ABBRUCH'),
                       ("alter function schule.wd_regel(text, integer) security definer;", 'ABBRUCH')):
            o = pg.sql(sql + '\n' + rueck, 'ERROR:')
            assert f in fehlerzeile(o), (sql, fehlerzeile(o))
            assert md5s(pg) == E.NEU_MD5 and text(pg, "select count(*) from schule.regel_katalog where schreibbar;") == '17'
        pg.paket(rueck); out = pg.paket(einsp)
        assert md5s(pg) == E.NEU_MD5
        print('Rücknahme-Abbrüche und Rücknahme -> Neuinstallation nochmals bestanden')
    finally:
        pg.ende()


def r2_paket():
    p = subprocess.run(['git', '-C', str(WURZEL), 'show', 'origin/helfer-wdh-r2:supabase/migrations/20261229_wdh_r2.sql'], capture_output=True, text=True)
    return p.stdout if p.returncode == 0 and p.stdout.strip() else None


def karte(l, e, lz, stufe, faellig=True):
    ab = "now() - interval '3 days'" if faellig else "now()"
    lt = 1 if faellig else (1, 3, 7, 14, 30)[stufe]
    fa = "now() - interval '2 days'" if faellig else f"now() + interval '{lt} days'"
    return (f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, wdh_ab, wdh_lerntage, faellig_am, wdh_erlass, wdh_fehler, landung_art) "
            f"values ({l}, {e}, '{lz}', true, now() - interval '40 days', {stufe}, {ab}, {lt}, {fa}, '{{\"vor_wd6\": true}}'::jsonb, 0, 'direkt') "
            f"on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = excluded.sitzt_am, wdh_stufe = excluded.wdh_stufe, wdh_ab = excluded.wdh_ab, "
            f"wdh_lerntage = excluded.wdh_lerntage, faellig_am = excluded.faellig_am, wdh_erlass = excluded.wdh_erlass, wdh_fehler = excluded.wdh_fehler, landung_art = excluded.landung_art;\n")


def faellig_machen(l, e, lz):
    return (f"update schule.karte_stand set wdh_lerntage = 1, wdh_ab = now() - interval '9 days', faellig_am = now() - interval '2 days' "
            f"where lernender_id = {l} and einheit_id = {e} and lernziel = '{lz}';\n")


def kz(pg, l, e, lz):
    return j(pg, f"select jsonb_build_object('stufe', wdh_stufe, 'fehler', wdh_fehler, 'sitzt', sitzt, 'fragen', wdh_fragen) from schule.karte_stand where lernender_id = {l} and einheit_id = {e} and lernziel = '{lz}';")


def teil3(einsp):
    if not T.pg_bin():
        print('Teil 3 übersprungen: kein lokales PostgreSQL'); return
    r2 = r2_paket()
    if r2 is None:
        print('Teil 3 ÜBERSPRUNGEN: Zweig origin/helfer-wdh-r2 (Migration 20261229_wdh_r2.sql) nicht lesbar – KEIN Test der Fachabläufe'); return
    os.environ['RB_PG_PORT'] = '55478'
    pg = T.PG(T.pg_bin())
    try:
        pg.sql(W6T.nachbau_sql() + W6T.GRUND)
        pg.paket((AUS / 'wd6_einspielen.sql').read_text(encoding='utf-8'))
        pg.sql("create or replace function schule.aufgabe_schwer_zaehlt(a schule.aufgabe) returns boolean language sql stable set search_path to '' as $$ select true $$;\n"
               f"do $x$ declare d text := pg_get_functiondef(to_regprocedure('{KB}')); begin execute replace(d, {S1E.sq(S3.ANKER)}, {S1E.sq(S3.NEU)}); end $x$;")
        pg.paket(r2)
        stand = {'karte_buchen': text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{KB}');"),
                 'karte_wdh_zaehler': text(pg, "select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.karte_wdh_zaehler()');"),
                 'karte_wdh_ereignis': text(pg, "select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.karte_wdh_ereignis()');")}
        live = {'karte_buchen': LIVE_KB, 'karte_wdh_zaehler': LIVE_ZAEHLER, 'karte_wdh_ereignis': LIVE_KE}
        print('Fach-Nachbau (WD-6 + STUFE3-REGEL-Stand + echtes WDH-R2-Paket), md5 gegen live:', {k: ('GLEICH' if v == live[k] else f'{v} != live {live[k]}') for k, v in stand.items()})
        # S1-Schicht: Rechte, Logins, Stummel, echte Leser, S1-Migration, Paket
        s = (WURZEL / S1T.W150).read_text(encoding='utf-8')
        ddl = s[s.index('create table if not exists schule.lern_login'):s.index('create table if not exists schule.lern_fehlversuch')]
        fn = '\n'.join(S1T.funktion(Path(v[0]).name if '/' in v[0] else v[0], v[1]) for v in S1E.VORAUS.values())
        werte = ',\n'.join(f"  ({S1E.sq(r['schluessel'])}, {S1E.jq(r['heutiger_wert'])}, 'Nachbau')" for r in S1E.katalog()['regeln'] if r['schluessel'] != 'leitplanke')
        pg.sql("create schema if not exists council; create schema if not exists api;\n"
               "do $r$ begin if not exists (select 1 from pg_roles where rolname = 'council_mcp') then create role council_mcp nologin; end if; end $r$;\n"
               "alter table schule.lernender add column if not exists aktiv boolean not null default true;\n"
               "create table if not exists schule.zugang (lernender_id bigint, nutzer_ref text);\n"
               "create table council.zugaenge (id bigint primary key, schluessel_hash text, aktiv boolean, rechte text[]);\n"
               "insert into council.zugaenge values (10, 'app-leiten', true, '{teilnehmen,leiten}'), (11, 'app-nur-teilnehmen', true, '{teilnehmen}');\n"
               "create function council.zugang(p text, p_recht text) returns bigint language plpgsql stable set search_path to '' as $$\n"
               "declare v bigint;\nbegin select z.id into v from council.zugaenge z where z.schluessel_hash = p and z.aktiv and p_recht = any(z.rechte);\n"
               "  if v is null then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if; return v; end $$;\n" + ddl + "\n"
               "insert into schule.lern_login (name, rolle, lernender_id, code_hash) values ('Elternteil', 'eltern', null, 'c1'), ('Lehrkraft fuer ein Kind', 'lehrer', 1, 'c2'), ('Kind 1', 'kind', 1, 'c3'), ('Lehrkraft', 'lehrer', null, 'c4');\n"
               "insert into schule.lern_sitzung (token_hash, login_id, laeuft_ab) select 't' || id, id, now() + interval '1 day' from schule.lern_login;\n"
               + fn + "\ninsert into schule.regel (schluessel, wert, hinweis) values\n" + werte + "\non conflict (schluessel) do update set wert = excluded.wert;\n"
               "create or replace function schule.wd_regel(p text, p_std integer) returns integer language sql stable set search_path to '' as $wd$" + E.WDR_ALT + "$wd$;\n"
               "create or replace function schule.sterne_regel(p text) returns integer language sql stable set search_path to '' as $st$" + E.STR_ALT + "$st$;")
        pg.paket((WURZEL / 'supabase/migrations/20261226_einst_s1.sql').read_text(encoding='utf-8'))
        assert text(pg, "select string_agg(schluessel || '=' || wert::text, ',' order by schluessel) from schule.regel where schluessel in ('wdh_rueckfall', 'wdh_fragen_zaehlen');") == 'wdh_fragen_zaehlen=1,wdh_rueckfall=0'
        out = pg.paket(einsp)
        assert 'EINST-WDH Funktionen ersetzt (3); Katalogzeilen angelegt' in out, out[-500:]
        assert md5s(pg) == E.NEU_MD5
        assert text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{KB}');") == stand['karte_buchen'], 'karte_buchen vom Paket unberührt'

        def seite(key, w):
            r = regeln(pg)[key]
            res = setzen(pg, [(key, w, r['revision'])], f'fach-{key}-{w}-{r["revision"]}')
            assert res['ok'], res

        def antwort(a, richtig, **kw):
            pg.sql(W6T.versuch(1, a, richtig=richtig, **kw))

        assert wert(pg, 'wdh_rueckfall') == 0
        pg.sql(karte(1, 10, 'A', 2)); antwort(101, False)
        x = kz(pg, 1, 10, 'A')
        assert (x['stufe'], x['fehler'], x['sitzt']) == (2, 1, True) and x['fragen'] == {'C': {'falsch': 1}}, x
        seite('wdh_rueckfall', 1)                                   # zwischen den zwei Fehlern umgeschaltet
        pg.sql(faellig_machen(1, 10, 'A')); antwort(102, False)
        x = kz(pg, 1, 10, 'A')
        assert (x['stufe'], x['fehler'], x['sitzt']) == (0, 0, False), x
        pg.sql(karte(1, 10, 'B', 2)); antwort(111, False)           # Schalter 1: eine Wiederholung zurück
        x = kz(pg, 1, 10, 'B')
        assert (x['stufe'], x['fehler'], x['sitzt']) == (1, 1, True), x
        pg.sql(faellig_machen(1, 10, 'B')); antwort(112, True)       # richtig am nächsten Lerntag
        x = kz(pg, 1, 10, 'B')
        assert (x['stufe'], x['fehler']) == (2, 0) and x['fragen'] == {'B': {'richtig': 1}, 'C': {'falsch': 1}}, x
        pg.sql(karte(1, 11, 'X', 0)); antwort(201, False)            # Stufe 0: nicht unter 0
        x = kz(pg, 1, 11, 'X')
        assert (x['stufe'], x['fehler'], x['sitzt']) == (0, 1, True), x
        seite('wdh_rueckfall', 0)
        pg.sql(karte(1, 12, 'P', 2)); antwort(301, False)           # Schalter 0: Stufe bleibt
        x = kz(pg, 1, 12, 'P')
        assert (x['stufe'], x['fehler']) == (2, 1), x
        pg.sql(faellig_machen(1, 12, 'P')); antwort(302, True)
        x = kz(pg, 1, 12, 'P')
        assert (x['stufe'], x['fehler']) == (3, 0), x
        seite('wdh_rueckfall', 1)
        pg.sql(karte(1, 12, 'R', 3)); antwort(321, False)
        x = kz(pg, 1, 12, 'R'); assert (x['stufe'], x['fehler']) == (2, 1), x
        seite('wdh_rueckfall', 0)                                    # zurück auf 0, zweiter Fehler in Folge öffnet trotzdem
        pg.sql(faellig_machen(1, 12, 'R')); antwort(322, False)
        x = kz(pg, 1, 12, 'R'); assert (x['stufe'], x['sitzt'], x['fehler']) == (0, False, 0), x
        print('Fachablauf Rückfall bestanden (echtes karte_buchen / karte_wdh_ereignis, Schalter über die Seite): Schalter 0 Stufe bleibt, 1 Stufe -1, nie unter 0, zweiter Fehler in Folge öffnet '
              'trotz Umschalten dazwischen, richtige Antwort danach Stufe +1')

        assert wert(pg, 'wdh_fragen_zaehlen') == 1
        pg.sql(karte(1, 10, 'C', 2)); antwort(121, False)
        assert kz(pg, 1, 10, 'C')['fragen'] == {'C': {'falsch': 1}}
        seite('wdh_fragen_zaehlen', 0)
        pg.sql(faellig_machen(1, 10, 'C')); antwort(122, True)
        x = kz(pg, 1, 10, 'C')
        assert x['stufe'] == 3 and x['fragen'] == {'C': {'falsch': 1}}, x
        seite('wdh_fragen_zaehlen', 1)
        pg.sql(faellig_machen(1, 10, 'C')); antwort(121, True)
        x = kz(pg, 1, 10, 'C')
        assert x['stufe'] == 4 and x['fragen'] == {'C': {'falsch': 1}, 'D': {'richtig': 1}}, x
        print('Fachablauf Zählen bestanden: aus mitten in Wiederholung C behält die Teilzahl, die richtige Antwort dazwischen wird nicht nachgezählt, nach dem Einschalten zählt die nächste Wiederholung (D)')
    finally:
        pg.ende()


if __name__ == '__main__':
    pr, ei, rk = teil1()
    teil2(pr, ei, rk)
    teil3(ei)
    print('OK')
