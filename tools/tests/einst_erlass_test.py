"""Test für EINST-ERLASS (tools/tests/einst_erlass_einspielen.py, Migration 20270109_einst_erlass.sql, Probe und Rücknahme unter tools/tests/aus/).

Teil 1: Dateien auf dem Stand, Migration = Einspiel-Datei, Größe, nur eine do-Anweisung, kein DROP/DELETE, Texte (Pflichtaussagen, ohne Namen/Lerndaten).
Teil 2 (lokales PostgreSQL, Nachbau mit erfundenen Daten, Live-Stand 9.12.2026 – NICHT die echte Datenbank): Ausgangszustand = live (md5), Probe (zurückgerollt), Einspielen, Zweitlauf,
  Rücknahme, Zweitlauf der Rücknahme, erneut Einspielen (Revision), fremder Ausgangszustand -> Abbruch ohne Änderung, Seiten-Schnittstelle (Bereich, Bestätigung bei Risiko hoch).
Teil 3 (Fachablauf mit den ECHTEN Funktionstexten karte_buchen / karte_wdh_ereignis): erste bestandene Wiederholung nach direkter/sauberer/Sturm-/gesetzter Landung bei 0, 1, 2:
  erreichte Stufe, Erlass-Vermerk und gutgeschriebene Sterne; Kappung durch wdh_spruenge_max und „4 − Stufe“; der Wert gilt zum Zeitpunkt der ersten bestandenen Wiederholung.
Aufruf: python3 -I tools/tests/einst_erlass_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import einst_erlass_einspielen as E  # noqa: E402
import einst_erl_nachbau as N  # noqa: E402
import einst_s1_test as S1T  # noqa: E402
import wd6_test as W6T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
S = N.scalar
ZAHL = {'n': 0}


def ok(bedingung, meldung=''):
    ZAHL['n'] += 1
    assert bedingung, meldung


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/einst_erlass_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    ok(p.returncode == 0, p.stderr)
    einsp = (AUS / 'einst_erlass_einspielen.sql').read_text(encoding='utf-8')
    probe = (AUS / 'einst_erlass_probe.sql').read_text(encoding='utf-8')
    rueck = (AUS / 'einst_erlass_ruecknahme.sql').read_text(encoding='utf-8')
    ok(E.MIGRATION.read_text(encoding='utf-8') == einsp)
    ok(len(einsp.encode()) < 16000, 'Einspiel-Datei hart unter 16 000 Bytes')
    ok(probe.replace('v_probe boolean := true;', 'v_probe boolean := false;') == einsp, 'Probe = Einspielen bis auf v_probe')
    for t, tag in ((einsp, 'do $ee$'), (probe, 'do $ee$'), (rueck, 'do $ez$')):
        c = ohne_kommentar(t)
        ok(c.strip().startswith(tag) and c.strip().endswith(';'))
        ok(not re.search(r'(?i)\bdrop\s+\w+|\btruncate\s|create trigger|disable trigger|\bdelete\s+from\b|create or replace function|\binsert\s+into\s+schule\.regel\b|\bupdate\s+schule\.regel\s+set', c), tag)
        ok(not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', c))
    for k in E.KEYS:
        z = E.NEU[k]
        ok(z['min'] == 0 and z['max'] == 2 and z['schritt'] == 1 and z['stufe'] == 1 and z['schreibbar'] and z['einstellbar'] == 'ja')
        txt = json.dumps(z['info'], ensure_ascii=False)
        ok('höheren Wert' in txt and 'Gelerntes seltener wiederholt' in txt and 'ab der nächsten bestandenen ersten Wiederholung' in txt and 'schon gelandet' in txt)
    ok('0 = keine überspringen' in E.NEU['wdh_erlass_direkt']['info']['erklaerung'] and '2 = heute' in E.NEU['wdh_erlass_direkt']['info']['erklaerung'])
    ok('1 = heute' in E.NEU['wdh_erlass_sauber']['info']['erklaerung'])
    alle = einsp + probe + rueck
    ok(not re.search(r'(?i)\b(rosa|leo|leopold|sebastian|norick)\b', alle), 'keine Namen')
    print('Teil 1 bestanden')
    return probe, einsp, rueck


def zeilen_md5(pg):
    return S(pg, 'select ' + N.rowmd5(*E.KEYS))


def rev(pg):
    return S(pg, "select string_agg(revision::text, ',' order by schluessel) from schule.regel_katalog where schluessel in ('wdh_erlass_direkt', 'wdh_erlass_sauber')")


def gesamt(pg):
    return S(pg, "select md5(string_agg(to_jsonb(c)::text, '|' order by c.schluessel)) from schule.regel_katalog c") + S(pg, "select md5(string_agg(to_jsonb(x)::text, '|' order by x.schluessel)) from schule.regel x")


def teil2(probe, einsp, rueck):
    pg = N.bauen(55481)
    try:
        ok(zeilen_md5(pg) == E.LIVE_MD5 == N.LIVE_ERLASS, 'Ausgangszustand im Nachbau = live')
        ok(S(pg, 'select count(*) from schule.regel_katalog') == '66' and S(pg, 'select count(*) from schule.regel_katalog where schreibbar') == '17')
        g0 = gesamt(pg)
        # Abbrüche im Ausgangszustand: nichts ändert sich
        for sql, f in (("update schule.regel_katalog set risiko = 'mittel' where schluessel = 'wdh_erlass_direkt';", 'nicht im erwarteten Ausgangszustand'),
                       ("update schule.regel_katalog set info = jsonb_set(info, '{titel}', '\"x\"') where schluessel = 'wdh_erlass_sauber';", 'nicht im erwarteten Ausgangszustand'),
                       ("update schule.regel set wert = '3'::jsonb where schluessel = 'wdh_erlass_direkt';", 'keine Zahl 0 bis 2'),
                       ("update schule.regel set wert = '1.0'::jsonb where schluessel = 'wdh_erlass_sauber';", 'keine Zahl 0 bis 2'),
                       ("update schule.regel set wert = 'true'::jsonb where schluessel = 'wdh_erlass_sauber';", 'keine Zahl 0 bis 2'),
                       ("delete from schule.regel where schluessel = 'wdh_erlass_sauber';", 'keine Zahl 0 bis 2'),
                       ("create or replace function schule.wd_regel(p text, p_std integer) returns integer language sql stable set search_path to '' as $$ select 1 $$;", 'wd_regel'),
                       ("drop trigger regel_einst_revision on schule.regel;", 'Trigger nicht wie erwartet'),
                       ("update schule.regel_katalog set schreibbar = true where schluessel = 'cockpit_lerntage_x';", None)):
            if f is None:
                continue
            for pk in (einsp, probe):
                o = pg.sql('begin;\n' + sql + '\n' + 'do $rbpaket$ begin execute $rbpaketinhalt$' + pk + '$rbpaketinhalt$; end $rbpaket$;\nrollback;', 'ERROR:')
                ok(f in o and 'nichts geändert' in o, (sql, o[-400:]))
        ok(gesamt(pg) == g0)
        # Probe
        o = pg.paket(probe, 'PROBELAUF bestanden')
        ok('ALLES zurückgerollt' in o and 'einst_setzen 2 x 9 Aufrufe' in o, o[-500:])
        ok(gesamt(pg) == g0 and zeilen_md5(pg) == E.LIVE_MD5 and rev(pg) == '0,0')
        # Einspielen
        o = pg.paket(einsp)
        ok('Katalogzeilen geändert (Revision + 1)' in o and 'schreibbar 19' in o, o[-500:])
        ok(zeilen_md5(pg) == E.NEU_MD5 and rev(pg) == '1,1', (zeilen_md5(pg), E.NEU_MD5))
        ok(S(pg, 'select count(*) from schule.regel_katalog where schreibbar') == '19' and S(pg, 'select count(*) from schule.regel_katalog') == '66')
        g1 = gesamt(pg)
        o = pg.paket(einsp)
        ok('schon eingespielt, nichts geändert' in o and gesamt(pg) == g1 and rev(pg) == '1,1')
        o = pg.paket(probe, 'PROBELAUF bestanden')
        ok(gesamt(pg) == g1)
        # Seiten-Schnittstelle
        r = S1T.regeln(pg)
        for k in E.KEYS:
            x = r[k]
            ok(x['schreibbar'] and x['typ'] == 'zahl' and (x['min'], x['max'], x['schritt']) == (0, 2, 1) and x['untergruppe'] == 'Wiederholungsstufen' and x['risiko'] == 'hoch' and x['titel'])
        res = S1T.setzen(pg, [('wdh_erlass_direkt', 1, r['wdh_erlass_direkt']['revision'])], 'erlass-t-1')
        ok(not res['ok'] and S1T.code(res) == ['EINST_BESTAETIGUNG_FEHLT'], res)
        res = S1T.setzen(pg, [('wdh_erlass_direkt', 1, r['wdh_erlass_direkt']['revision'])], 'erlass-t-2', bestaetigt=True)
        ok(res['ok'] and res['geaendert'] and S1T.wert(pg, 'wdh_erlass_direkt') == 1, res)
        for nr, (w, c) in enumerate(((3, 'EINST_BEREICH'), (-1, 'EINST_BEREICH'), (1.5, 'EINST_GANZZAHL'), ('"x"', 'EINST_TYP'))):
            rv = S1T.regeln(pg)['wdh_erlass_sauber']['revision']
            res = S1T.setzen(pg, [('wdh_erlass_sauber', json.loads(str(w)) if not isinstance(w, str) else 'x', rv)], f'erlass-x-{nr}', bestaetigt=True)
            ok(not res['ok'] and S1T.code(res) == [c], (w, res))
        ok(S1T.wert(pg, 'wdh_erlass_sauber') == 1 and S1T.wert(pg, 'wdh_spruenge_max') == 2 and S1T.wert(pg, 'wdh_erlass_sterne') == 1)
        for w in (0, 2):
            rv = S1T.regeln(pg)['wdh_erlass_sauber']['revision']
            ok(S1T.setzen(pg, [('wdh_erlass_sauber', w, rv)], f'erlass-y-{w}', bestaetigt=True)['ok'])
        for s in ('wdh_spruenge_max', 'wdh_erlass_sterne'):
            res = S1T.setzen(pg, [(s, 1, 0)], f'erlass-z-{s}', bestaetigt=True)
            ok(not res['ok'] and S1T.code(res) == ['EINST_GESPERRT'], res)
        pg.sql("update schule.regel set wert = '2'::jsonb where schluessel = 'wdh_erlass_direkt'; update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_erlass_sauber';")
        g2 = gesamt(pg)
        # Rücknahme
        o = pg.paket(rueck)
        ok('zwei Katalogzeilen wie vor dem Paket' in o, o[-400:])
        ok(zeilen_md5(pg) == E.LIVE_MD5 and S(pg, 'select count(*) from schule.regel_katalog where schreibbar') == '17')
        ok(int(rev(pg).split(',')[0]) > 1, 'Revision bleibt stehen / zählt weiter')
        rv_nach = rev(pg)
        o = pg.paket(rueck)
        ok('nichts zu tun' in o and rev(pg) == rv_nach)
        res = S1T.setzen(pg, [('wdh_erlass_direkt', 1, 1)], 'erlass-nach', bestaetigt=True)
        ok(not res['ok'] and S1T.code(res) == ['EINST_GESPERRT'], res)
        # erneut einspielen: Revision + 1
        o = pg.paket(einsp)
        ok(zeilen_md5(pg) == E.NEU_MD5 and rev(pg) == ','.join(str(int(x) + 1) for x in rv_nach.split(',')))
        # Rücknahme bei fremdem Zustand: Abbruch
        pg.sql("update schule.regel_katalog set risiko = 'mittel' where schluessel = 'wdh_erlass_direkt';")
        o = pg.paket(rueck, 'ERROR:')
        ok('RÜCKNAHME ABBRUCH – nichts geändert' in o and 'weder wie vom Paket noch wie vorher' in o)
        print('Teil 2 bestanden')
    finally:
        pg.ende()


def karte(l, e, lz, stufe, art, sprung=0, gesetzt=False, wieder=False, erlass='null'):
    """Gelandete Etappe, deren erste Wiederholung fällig ist; Landung eigen (landung.am = sitzt_am)."""
    lg = "jsonb_build_object('am', t, 'wieder_gelandet', true)" if wieder else "jsonb_build_object('am', t)"
    return (f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, wdh_ab, wdh_lerntage, faellig_am, wdh_erlass, wdh_fehler, landung_art, landung, wdh_sprung, "
            f"gesetzt_am) select {l}, {e}, '{lz}', true, t, {stufe}, now() - interval '3 days', 1, now() - interval '2 days', {erlass}, 0, '{art}', {lg}, {sprung}, "
            f"{'now()' if gesetzt else 'null'} from (select date_trunc('second', now() - interval '40 days') t) x "
            f"on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = excluded.sitzt_am, wdh_stufe = excluded.wdh_stufe, wdh_ab = excluded.wdh_ab, "
            f"wdh_lerntage = 1, faellig_am = excluded.faellig_am, wdh_erlass = null, wdh_fehler = 0, landung_art = excluded.landung_art, landung = excluded.landung, "
            f"wdh_sprung = 0, gesetzt_am = excluded.gesetzt_am;\n"
            f"update schule.karte_stand set wdh_sprung = {sprung}, wdh_erlass = {erlass} where lernender_id = {l} and einheit_id = {e} and lernziel = '{lz}';\n")


def lage(pg, l, e, lz):
    s = S(pg, f"select jsonb_build_object('stufe', wdh_stufe, 'sitzt', sitzt, 'sprung', wdh_sprung, 'erlass', wdh_erlass->'erlassen', 'best', wdh_erlass->'bestanden', 'tage', wdh_lerntage, "
              f"'sterne', coalesce((select sum(menge) from schule.sterne s where s.lernender_id = {l} and s.grund = 'wdh' and s.bezug like '%:{e}:{lz}:%'), 0)) "
              f"from schule.karte_stand where lernender_id = {l} and einheit_id = {e} and lernziel = '{lz}'")
    return json.loads(s)


def teil3():
    pg = N.bauen(55482)
    try:
        pg.paket((AUS / 'einst_erlass_einspielen.sql').read_text(encoding='utf-8'))
        stern = int(S(pg, "select wert::text from schule.regel where schluessel = 'sterne_wdh_richtig'"))
        ok(stern == 10)
        ok(S(pg, "select wert::text from schule.regel where schluessel = 'wdh_spruenge_max'") == '2' and S(pg, "select wert::text from schule.regel where schluessel = 'wdh_erlass_sterne'") == '1')
        zaehler = {'n': 100}

        def seite(k, w):
            r = S1T.regeln(pg)[k]
            res = S1T.setzen(pg, [(k, w, r['revision'])], f'f-{k}-{w}-{r["revision"]}', bestaetigt=True)
            ok(res['ok'], res)

        def erste_wdh(e, lz, art, **kw):
            zaehler['n'] += 1
            pg.sql('delete from schule.sterne;\n' + karte(1, e, lz, kw.pop('stufe', 0), art, **kw))
            a = {'A': 101, 'B': 111, 'C': 121, 'X': 201, 'Y': 211, 'P': 301, 'R': 321}[lz]
            pg.sql(W6T.versuch(1, a, richtig=True))
            return lage(pg, 1, e, lz)

        # Standard 2 / 1 (heute)
        x = erste_wdh(10, 'A', 'direkt'); ok((x['stufe'], x['erlass'], x['sterne'], x['best']) == (3, 2, 30, True), x)           # A bestanden, B und C entfallen, D als Nächstes
        x = erste_wdh(10, 'B', 'sauber'); ok((x['stufe'], x['erlass'], x['sterne']) == (2, 1, 20), x)
        x = erste_wdh(10, 'C', 'sturm'); ok((x['stufe'], x['erlass'], x['sterne']) == (1, 0, 10) and x['sprung'] == 0, x)
        x = erste_wdh(11, 'X', 'direkt', gesetzt=True); ok((x['stufe'], x['erlass'], x['sterne']) == (1, 0, 10), x)
        x = erste_wdh(11, 'Y', 'direkt', wieder=True); ok((x['stufe'], x['erlass'], x['sterne']) == (1, 0, 10), x)
        print('Fachablauf heute (2/1) bestanden: direkt -> Stufe 3, sauber -> 2, Sturm/gesetzt/wieder gelandet -> 1')
        # Werte 0, 1, 2 für beide Regeln: erreichte Stufe = 1 + Wert (je Landungsart), Sterne = 10 * (1 + Wert); wdh_erlass_sterne bleibt 1
        for w in (0, 1, 2):
            seite('wdh_erlass_direkt', w); seite('wdh_erlass_sauber', w)
            for art, e in (('direkt', 12), ('sauber', 12)):
                lz = 'P' if art == 'direkt' else 'R'
                x = erste_wdh(e, lz, art)
                ok((x['stufe'], x['erlass'] or 0, x['sterne'], x['best'], x['sitzt']) == (1 + w, w, 10 * (1 + w), True, True), (w, art, x))
                ok(x['sprung'] == w and x['tage'] == (1, 3, 7, 14, 30)[1 + w], x)
        print('Fachablauf Werte 0, 1, 2 bestanden (direkt und sauber): Stufe 1 + Wert, Sterne 10 x (1 + Wert), Sprungzähler = Wert, Abstand nach dem Takt der neuen Stufe')
        # Kappung: Obergrenze wdh_spruenge_max (2) minus schon übersprungene; 4 − Stufe
        seite('wdh_erlass_direkt', 2)
        x = erste_wdh(10, 'A', 'direkt', sprung=1); ok((x['stufe'], x['erlass'], x['sprung'], x['sterne']) == (2, 1, 2, 20), x)
        x = erste_wdh(10, 'A', 'direkt', sprung=2); ok((x['stufe'], x['erlass'], x['sterne']) == (1, 0, 10), x)
        x = erste_wdh(10, 'B', 'direkt', stufe=3, erlass="'{}'::jsonb"); ok(x['erlass'] is None, x)    # Vermerk schon da: kein Erlass
        x = erste_wdh(11, 'X', 'direkt', stufe=2); ok((x['stufe'], x['erlass']) == (4, 1), x)           # 4 - 3 = 1: nur noch eine Stufe frei
        print('Kappung bestanden: wdh_spruenge_max und 4 − Stufe; Vermerk schon vorhanden: kein zweiter Erlass')
        # Zeitpunkt: gelesen bei der ersten bestandenen Wiederholung, nicht bei der Landung
        seite('wdh_erlass_direkt', 2)
        pg.sql(karte(1, 12, 'Q', 0, 'direkt') + 'update schule.aufgabe set zaehlt = null where id in (311, 313);')
        seite('wdh_erlass_direkt', 0)            # nach der Landung auf 0 gestellt
        pg.sql(W6T.versuch(1, 311, richtig=True))
        x = lage(pg, 1, 12, 'Q'); ok((x['stufe'], x['erlass']) == (1, 0), ('Änderung nach der Landung gilt', x))
        seite('wdh_erlass_direkt', 2)
        pg.sql(karte(1, 10, 'A', 0, 'direkt', erlass="jsonb_build_object('erlassen', 0, 'bestanden', true)"))
        pg.sql(W6T.versuch(1, 101, richtig=True))
        x = lage(pg, 1, 10, 'A'); ok(x['stufe'] == 1, ('Wert nach der ersten Wiederholung gilt nicht mehr rückwirkend', x))
        # Fehler bei der ersten Wiederholung: Vermerk ohne Erlass, spätere bestandene Wiederholung erlässt nie
        pg.sql(karte(1, 10, 'B', 0, 'direkt')); pg.sql(W6T.versuch(1, 111, richtig=False))
        x = lage(pg, 1, 10, 'B'); ok((x['best'], x['erlass']) == (False, 0), x)
        pg.sql("update schule.karte_stand set faellig_am = now() - interval '2 days', wdh_ab = now() - interval '3 days' where lernender_id = 1 and einheit_id = 10 and lernziel = 'B'")
        pg.sql(W6T.versuch(1, 111, richtig=True))
        x = lage(pg, 1, 10, 'B'); ok(x['stufe'] == 1, x)
        print('Zeitpunkt bestanden: Der Wert gilt zum Zeitpunkt der ersten bestandenen Wiederholung (auch für schon gelandete Etappen), danach nicht mehr rückwirkend; erste Wiederholung falsch -> nie Erlass')
    finally:
        pg.ende()


if __name__ == '__main__':
    pr, ei, rk = teil1()
    teil2(pr, ei, rk)
    teil3()
    print(f'{ZAHL["n"]} Prüfungen')
    print('OK')
