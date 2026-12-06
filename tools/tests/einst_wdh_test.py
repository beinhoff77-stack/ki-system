"""Test für EINST-WDH: tools/tests/einst_wdh_einspielen.py, Migration 20270102_einst_wdh.sql, Probe und Rücknahme unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; Migration = Einspiel-Datei; genau zwei Katalogzeilen, beide schreibbar, typ zahl 0..1, Stufe 1; eine do-Anweisung ohne DROP/DELETE/Trigger
  (Rücknahme: genau ein DELETE auf schule.regel_katalog); Probe enthält die Rückroll-Meldung; Texte enthalten die Pflichtaussagen.
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten – NICHT die echte Datenbank): Nachbau von EINST-S1 (Migration 20261226 wörtlich) plus die zwei Regelzeilen als JSON-Zahl
  und ein Leser, der schule.wd_regel('wdh_rueckfall', 0) / ('wdh_fragen_zaehlen', 1) aufruft (wd_regel wörtlich, md5 wie live).
  Abbruch bei: anderer Stand einer gebundenen Funktion, Wert als JSON-Boolean, Wert 2, fehlender Regelzeile, fehlendem Leser, Teilzustand, fremdem schreibbar, Trigger auf
  schule.regel_katalog, falschem Katalog-Stand (Zweitlauf); Probe bestanden und zurückgerollt; Einspielen, Zweitlauf; die Seiten-Schnittstelle (lesen, setzen A>B>A, Zahl bleibt
  Zahl, Leser sieht den Wert, true/2/null abgelehnt, beide Schlüssel zusammen, alles oder nichts, Revision, Protokoll); freigegeben_stufen bleibt [1]; Rücknahme (Werte bleiben,
  Zweitlauf nichts, Abbruch bei geänderter Zeile); erneutes Einspielen.
Aufruf: python3 -I tools/tests/einst_wdh_test.py   (endet mit OK)
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import einst_wdh_einspielen as E  # noqa: E402
import einst_s1_test as S1T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j, fehlerzeile, api, setzen, regeln, wert, code = S1T.text, S1T.j, S1T.fehlerzeile, S1T.api, S1T.setzen, S1T.regeln, S1T.wert, S1T.code
WD_REGEL = "\n  select coalesce((select (r.wert #>> '{}')::int from schule.regel r where r.schluessel = p), p_std);\n"


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/einst_wdh_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    einsp = (AUS / 'einst_wdh_einspielen.sql').read_text(encoding='utf-8')
    probe = (AUS / 'einst_wdh_probe.sql').read_text(encoding='utf-8')
    rueck = (AUS / 'einst_wdh_ruecknahme.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'PROBELAUF' not in ohne_kommentar(einsp)
    z = E.zeilen()
    assert [x['schluessel'] for x in z] == ['wdh_rueckfall', 'wdh_fragen_zaehlen']
    for x in z:
        assert x['typ'] == 'zahl' and x['json_typ'] is None and (x['min'], x['max'], x['schritt']) == (0, 1, 1) and x['schreibbar'] and x['einstellbar'] == 'ja' and x['stufe'] == 1
        assert x['gruppe'] == 'wiederholung' and x['untergruppe'] == 'Wiederholungsstufen' and x['info']['titel'] and x['info']['erklaerung']
    assert z[0]['standard'] == 0 and z[1]['standard'] == 1
    assert 'bleibt die Etappe auf derselben Wiederholung' in z[0]['info']['erklaerung']
    assert 'zweiten Fehler in Folge' in z[0]['info']['erklaerung'] and 'z. B. von C auf B' in z[0]['info']['erklaerung']
    assert 'schon gezählte Werte bleiben stehen' in z[1]['info']['erklaerung'] and 'Ändert nichts am Lernen' in z[1]['info']['erklaerung']
    for t, tag in ((einsp, 'do $ew$'), (probe, 'do $ew$'), (rueck, 'do $ewz$')):
        c = ohne_kommentar(t)
        assert c.strip().startswith(tag) and c.strip().endswith(';')
        assert not re.search(r'(?i)\bdrop\s+\w+|\btruncate\s|create trigger|disable trigger|\bupdate\s+schule\.regel\b(?!_)|insert into schule\.regel\s', c), tag
        assert not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', c)
    assert not re.search(r'(?i)\bdelete\s+from\b', ohne_kommentar(einsp)) and not re.search(r'(?i)\bdelete\s+from\b', ohne_kommentar(probe))
    assert re.findall(r'(?i)delete\s+from\s+[\w.]+', ohne_kommentar(rueck)) == ['delete from schule.regel_katalog']
    assert re.findall(r'(?i)insert into [\w.]+', ohne_kommentar(einsp)) == ['insert into schule.regel_katalog']
    assert 'ALLES zurückgerollt' in probe
    print('Teil 1 bestanden: Dateien auf dem Stand, zwei Katalogzeilen (typ zahl 0..1, Stufe 1, schreibbar), eine do-Anweisung, einziger INSERT/DELETE auf schule.regel_katalog, '
          'kein Trigger/DROP')
    return probe, einsp, rueck


def nachbau(pg):
    pg.sql(S1T.nachbau_sql())
    assert "'" not in E.BIND['schule.wd_regel(text, integer)'] and E.md5(WD_REGEL) == E.BIND['schule.wd_regel(text, integer)'], 'wd_regel wörtlich wie live'
    pg.sql("create function schule.wd_regel(p text, p_std integer) returns integer language sql stable as $wd$" + WD_REGEL + "$wd$;\n"
           "insert into schule.regel (schluessel, wert, hinweis) values ('wdh_rueckfall', '0'::jsonb, 'Nachbau'), ('wdh_fragen_zaehlen', '1'::jsonb, 'Nachbau');\n"
           "create function schule.leser_rueckfall(a int) returns int language sql stable as $l$ select schule.wd_regel('wdh_rueckfall', 0) $l$;\n"
           "create function schule.leser_zaehlen(a int) returns int language sql stable as $l$ select schule.wd_regel('wdh_fragen_zaehlen', 1) $l$;")
    pg.paket(E.WURZEL.joinpath('supabase/migrations/20261226_einst_s1.sql').read_text(encoding='utf-8'))
    assert text(pg, "select count(*) from schule.regel_katalog;") == '64'
    md = text(pg, "select string_agg(md5(prosrc), ',' order by proname) from pg_proc where oid = any(array['schule.einst_berechtigt(text)'::regprocedure, "
                  "'schule.einst_wert_fehler(schule.regel_katalog, jsonb)'::regprocedure, 'schule.einst_regel_geaendert()'::regprocedure, 'schule.einst_lesen()'::regprocedure, "
                  "'schule.einst_setzen(bigint, text, jsonb)'::regprocedure, 'api.schule_einstellungen_lesen(text, jsonb)'::regprocedure, "
                  "'api.schule_einstellungen_setzen(text, jsonb)'::regprocedure]);")
    assert set(md.split(',')) == {v for k, v in E.BIND.items() if 'wd_regel' not in k}, md


def teil2(probe, einsp, rueck):
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    os.environ.setdefault('RB_PG_PORT', '55477')
    pg = T.PG(T.pg_bin())
    try:
        nachbau(pg)

        def n_katalog():
            return text(pg, "select count(*) from schule.regel_katalog;")

        # --- Abbrüche (je eine Transaktion, alles zurück) ---
        faelle = (
            ("create or replace function schule.wd_regel(p text, p_std integer) returns integer language sql stable as $$ select 0 $$;", 'schule.wd_regel(text, integer) nicht im geprüften Stand'),
            ("update schule.regel set wert = 'true'::jsonb where schluessel = 'wdh_rueckfall';", 'wdh_rueckfall: Wert true ist keine JSON-Zahl 0 oder 1'),
            ("update schule.regel set wert = '2'::jsonb where schluessel = 'wdh_fragen_zaehlen';", 'wdh_fragen_zaehlen: Wert 2 ist keine JSON-Zahl 0 oder 1'),
            ("delete from schule.regel where schluessel = 'wdh_rueckfall';", 'wdh_rueckfall fehlt in schule.regel'),
            ("drop function schule.leser_zaehlen(int);", 'keine Funktion in schule liest wdh_fragen_zaehlen über wd_regel'),
            ("update schule.regel_katalog set schreibbar = true where schluessel = 'misch_jede';", 'schreibbar ist nicht genau die erwartete Menge'),
            ("create function schule.fremd_t() returns trigger language plpgsql as $$ begin return null; end $$; "
             "create trigger fremd after update on schule.regel_katalog for each row execute function schule.fremd_t();", 'schule.regel_katalog hat Trigger'),
            ("alter table schule.regel disable trigger regel_einst_revision;", 'Trigger regel_einst_revision fehlt, ist abgeschaltet'),
            ("create or replace function schule.einst_lesen() returns jsonb language sql as $$ select '{}'::jsonb $$;", 'schule.einst_lesen() nicht im geprüften Stand'),
        )
        for sql, f in faelle:
            assert f in fehlerzeile(pg.sql(sql + '\n' + einsp, 'ERROR:')), (sql, f)
            assert 'ABBRUCH – nichts geändert' in fehlerzeile(pg.sql(sql + '\n' + probe, 'ERROR:')), sql
            assert n_katalog() == '64'
        # Teilzustand: eine der zwei Zeilen schon da
        teil = ("insert into schule.regel_katalog (schluessel, gruppe, einstellbar, typ, risiko) values ('wdh_rueckfall', 'wiederholung', 'nein-technisch', 'zahl', 'niedrig');")
        assert 'nur eine der zwei Katalogzeilen ist da' in fehlerzeile(pg.sql(teil + '\n' + einsp, 'ERROR:'))
        assert n_katalog() == '64'
        print('Abbrüche bestanden (Einspielen und Probe, nichts geändert):', len(faelle) + 1, 'Fälle – Funktion anders, Wert Boolean/2, Regelzeile fehlt, Leser fehlt, schreibbar fremd, '
              'Trigger, Teilzustand')

        # --- Probe an dem Stand vor dem Einspielen ---
        o = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'EINST-WDH PROBELAUF bestanden – eingespielt; Katalog 66 (schreibbar 17); heutige Werte wdh_rueckfall=0, wdh_fragen_zaehlen=1; A>B>A 2/2' in o and len(o) < 700, o
        assert n_katalog() == '64' and wert(pg, 'wdh_rueckfall') == 0 and wert(pg, 'wdh_fragen_zaehlen') == 1
        assert text(pg, "select count(*) from schule.regel_protokoll where schluessel like 'wdh_%';") == '0'
        print('Probe bestanden und zurückgerollt:', o[o.index('EINST-WDH'):][:260])

        # --- Einspielen, Zweitlauf ---
        assert 'EINST-WDH eingespielt; Katalog 66 (schreibbar 17)' in pg.paket(einsp)
        assert 'EINST-WDH schon eingespielt, nichts geändert; Katalog 66' in pg.paket(einsp)
        assert 'PROBELAUF bestanden – schon eingespielt' in fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert n_katalog() == '66' and text(pg, "select count(*) from schule.regel_katalog where schreibbar;") == '17'
        assert wert(pg, 'wdh_rueckfall') == 0 and wert(pg, 'wdh_fragen_zaehlen') == 1
        assert text(pg, "select count(*) from schule.regel_katalog where revision <> 0;") == '0'
        for sql, f in (("update schule.regel_katalog set max = '2' where schluessel = 'wdh_rueckfall';", 'weichen vom Soll ab'),
                       ("update schule.regel_katalog set typ = 'schalter' where schluessel = 'wdh_fragen_zaehlen';", 'weichen vom Soll ab'),
                       ("update schule.regel_katalog set schreibbar = false where schluessel = 'wdh_fragen_zaehlen';", 'schreibbar ist nicht genau die erwartete Menge'),
                       ("update schule.regel set wert = 'false'::jsonb where schluessel = 'wdh_fragen_zaehlen';", 'ist keine JSON-Zahl 0 oder 1')):
            assert f in fehlerzeile(pg.sql(sql + '\n' + einsp, 'ERROR:')), sql
        print('Einspielen und Zweitlauf bestanden: Katalog 66, schreibbar 17, Werte und Revisionen unverändert, Zweitlauf prüft die tatsächlichen Zeilen')

        # --- Seiten-Schnittstelle ---
        le = api(pg, 'schule_einstellungen_lesen', 'lern:t1', {})
        assert le['freigegeben_stufen'] == [1] and len(le['regeln']) == 50
        r = {x['schluessel']: x for x in le['regeln']}
        for s, w in (('wdh_rueckfall', 0), ('wdh_fragen_zaehlen', 1)):
            x = r[s]
            assert x['wert'] == w and isinstance(x['wert'], int) and not isinstance(x['wert'], bool) and x['schreibbar'] and x['typ'] == 'zahl' and x['revision'] == 0
            assert (x['min'], x['max'], x['schritt'], x['standard'], x['stufe']) == (0, 1, 1, w, 1) and x['gruppe'] == 'wiederholung' and x['untergruppe'] == 'Wiederholungsstufen'
            assert x['wirkung_ab'] == 'sofort' and x['erklaerung'] and x['titel'] and 'aus_wert' in x and x['hat_aus'] is False
        assert r['wdh_rueckfall']['risiko'] == 'mittel' and r['wdh_fragen_zaehlen']['risiko'] == 'niedrig'
        assert not r['wdh_nur_selbst']['schreibbar'] and r['misch_jede']['stufe'] == 2 and not r['misch_jede']['schreibbar']   # Stufe 2 bleibt gesperrt
        assert text(pg, "select schule.leser_rueckfall(1) || '/' || schule.leser_zaehlen(1);") == '0/1'
        a = setzen(pg, [('wdh_rueckfall', 1, 0)], 'wdh-0001')
        assert a['ok'] and a['geaendert'] and a['aenderungen'][0] == {'schluessel': 'wdh_rueckfall', 'alt': 0, 'alt_vorhanden': True, 'neu': 1, 'revision_vorher': 0,
                                                                         'revision': 1, 'wirkung_ab': 'sofort'}, a
        assert text(pg, "select jsonb_typeof(wert) || '/' || wert::text || '/' || schule.leser_rueckfall(1) from schule.regel where schluessel = 'wdh_rueckfall';") == 'number/1/1'
        b = setzen(pg, [('wdh_fragen_zaehlen', 0, 0)], 'wdh-0002')
        assert b['ok'] and text(pg, "select jsonb_typeof(wert) || '/' || wert::text || '/' || schule.leser_zaehlen(1) from schule.regel where schluessel = 'wdh_fragen_zaehlen';") == 'number/0/0'
        for w, c in ((True, 'EINST_TYP'), ('1', 'EINST_TYP'), (2, 'EINST_BEREICH'), (-1, 'EINST_BEREICH'), (0.5, 'EINST_GANZZAHL'), (None, 'EINST_NULL_NICHT_ERLAUBT')):
            assert code(setzen(pg, [('wdh_rueckfall', w, 1)], 'wdh-f-' + c + str(w))) == [c], (w, c)
        assert code(setzen(pg, [('wdh_rueckfall', 0, 0)], 'wdh-alt-0001')) == ['EINST_STAND_VERALTET']
        assert wert(pg, 'wdh_rueckfall') == 1 and wert(pg, 'wdh_fragen_zaehlen') == 0
        # beide zusammen; alles oder nichts
        c = setzen(pg, [('wdh_rueckfall', 0, 1), ('wdh_fragen_zaehlen', 5, 1)], 'wdh-0003')
        assert not c['ok'] and wert(pg, 'wdh_rueckfall') == 1
        d = setzen(pg, [('wdh_rueckfall', 0, 1), ('wdh_fragen_zaehlen', 1, 1)], 'wdh-0004')
        assert d['ok'] and wert(pg, 'wdh_rueckfall') == 0 and wert(pg, 'wdh_fragen_zaehlen') == 1
        assert text(pg, "select schule.leser_rueckfall(1) || '/' || schule.leser_zaehlen(1);") == '0/1'
        rr = regeln(pg)
        assert rr['wdh_rueckfall']['revision'] == 2 and rr['wdh_fragen_zaehlen']['revision'] == 2
        v = api(pg, 'schule_einstellungen_lesen', 'lern:t1', {})['verlauf']
        assert [(x['schluessel'], x['alt'], x['neu'], x['art']) for x in v if x['schluessel'].startswith('wdh_')][:2] in ([('wdh_fragen_zaehlen', 0, 1, 'seite'), ('wdh_rueckfall', 1, 0, 'seite')], [('wdh_rueckfall', 1, 0, 'seite'), ('wdh_fragen_zaehlen', 0, 1, 'seite')])
        assert not any(x['art'] == 'aussen' for x in v)
        # ein Wert von außen (Paket/Hand) bleibt auch für die neuen Schlüssel nachvollziehbar
        pg.sql("update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_rueckfall';")
        assert regeln(pg)['wdh_rueckfall']['revision'] == 3 and regeln(pg)['wdh_rueckfall']['wert'] == 1
        pg.sql("update schule.regel set wert = '0'::jsonb where schluessel = 'wdh_rueckfall';")
        print('Seiten-Schnittstelle bestanden: beide Einträge schreibbar (Zahl 0..1), freigegeben_stufen [1], Stufe 2 weiter gesperrt; A>B>A, Zahl bleibt Zahl, Leser sieht den Wert, '
              'true/Text/2/-1/0.5/null/alte Revision abgelehnt, beide zusammen, alles oder nichts, Verlauf und Revision, Außenänderung')

        # --- Rücknahme ---
        pg.sql("update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_rueckfall';")
        o = pg.paket(rueck)
        assert 'EINST-WDH RÜCKNAHME: zwei Katalogzeilen entfernt (wdh_fragen_zaehlen Revision 2, wdh_rueckfall Revision 5)' in o and 'wdh_rueckfall=1, wdh_fragen_zaehlen=1' in o, o
        assert n_katalog() == '64' and text(pg, "select count(*) from schule.regel_katalog where schreibbar;") == '15'
        assert wert(pg, 'wdh_rueckfall') == 1 and text(pg, "select schule.leser_rueckfall(1);") == '1'
        assert 'nichts zu tun' in pg.paket(rueck)
        le = api(pg, 'schule_einstellungen_lesen', 'lern:t1', {})
        assert len(le['regeln']) == 48 and le['freigegeben_stufen'] == [1] and 'wdh_rueckfall' not in {x['schluessel'] for x in le['regeln']}
        assert 'EINST_UNBEKANNT' in code(setzen(pg, [('wdh_rueckfall', 0, 0)], 'wdh-nach-ruecknahme'))
        pg.sql("update schule.regel set wert = '0'::jsonb where schluessel = 'wdh_rueckfall';")
        # erneut einspielen: Revision beginnt wieder bei 0 (Protokoll der Seite bleibt erhalten, im Verlauf nur mit Katalog-Revision)
        assert 'EINST-WDH eingespielt; Katalog 66 (schreibbar 17)' in pg.paket(einsp)
        assert n_katalog() == '66'
        # Rücknahme bricht ab, wenn eine Zeile nicht mehr dem Paket entspricht
        out = pg.sql("update schule.regel_katalog set risiko = 'hoch' where schluessel = 'wdh_rueckfall';\n" + rueck, 'ERROR:')
        assert 'weichen vom Paket ab' in fehlerzeile(out) and n_katalog() == '66'
        out = pg.sql("delete from schule.regel_katalog where schluessel = 'wdh_fragen_zaehlen';\n" + rueck, 'ERROR:')
        assert 'nur eine der zwei Katalogzeilen ist da' in fehlerzeile(out) and n_katalog() == '66'
        print('Rücknahme bestanden: zwei Zeilen weg, Werte bleiben (Leser liest weiter), Seite kennt die Schlüssel nicht mehr, Zweitlauf nichts, erneutes Einspielen, Abbruch bei '
              'geänderter Zeile und Teilzustand')
    finally:
        pg.ende()


if __name__ == '__main__':
    pr, ei, rk = teil1()
    teil2(pr, ei, rk)
    print('OK')
