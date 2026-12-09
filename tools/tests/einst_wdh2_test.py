"""Test für EINST-WDH2 (tools/tests/einst_wdh2_einspielen.py, Migration 20270110_einst_wdh2.sql, Probe und Rücknahme unter tools/tests/aus/).

Teil 1: Dateien auf dem Stand, Größe, Probe = Einspielen bis auf v_probe, kein DROP/DELETE, Texte, alte Funktion = live (md5), neue Funktion = alte mit genau zwei Ersetzungen.
Teil 2 (lokales PostgreSQL, Nachbau mit erfundenen Daten, Live-Stand 9.12.2026 – NICHT die echte Datenbank): Probe, Einspielen, Zweitlauf, Rücknahme (alte Funktion = live-md5, Satz bei
  wdh_rueckfall wie live), Zweitlauf der Rücknahme, erneut einspielen, fremde Zustände -> Abbruch ohne Änderung, Seiten-Schnittstelle (2, 3, 4 ja; 1, 5, 2.5, 3.0, Text nein).
Teil 3 (Fachablauf mit den ECHTEN Funktionstexten): (a) Standardwert 2: Verhalten VOR und NACH dem Paket gleich (zufällige Antwortfolgen über alle Zustände, Vergleich Schritt für Schritt);
  (b) Matrix wdh_rueckfall 0/1 x Schwelle 2/3/4 x 1 bis 5 Fehler in Folge (sofort hintereinander und jeweils fällig); (c) richtige Antwort setzt die Zählung zurück, Schwelle zwischen den Fehlern
  geändert, Erlass-Werte 0/1/2 zusammen mit Fehlern.
Aufruf: python3 -I tools/tests/einst_wdh2_test.py   (endet mit OK)
"""
import json
import random
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import einst_wdh2_einspielen as E  # noqa: E402
import einst_erl_nachbau as N  # noqa: E402
import einst_s1_test as S1T  # noqa: E402
import wd6_test as W6T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
S = N.scalar
ZAHL = {'n': 0}
KEY, RF = E.KEY, E.RF


def ok(bedingung, meldung=''):
    ZAHL['n'] += 1
    assert bedingung, meldung


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/einst_wdh2_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    ok(p.returncode == 0, p.stderr)
    einsp = (AUS / 'einst_wdh2_einspielen.sql').read_text(encoding='utf-8')
    probe = (AUS / 'einst_wdh2_probe.sql').read_text(encoding='utf-8')
    rueck = (AUS / 'einst_wdh2_ruecknahme.sql').read_text(encoding='utf-8')
    ok(E.MIGRATION.read_text(encoding='utf-8') == einsp)
    ok(len(einsp.encode()) < 20000, 'Einspiel-Datei unter 20 000 Bytes')
    ok(probe.replace('v_probe boolean := true;', 'v_probe boolean := false;') == einsp)
    for t, tag in ((einsp, 'do $ew$'), (probe, 'do $ew$'), (rueck, 'do $ez$')):
        c = ohne_kommentar(t)
        ok(c.strip().startswith(tag) and c.strip().endswith(';'))
        ok(not re.search(r'(?i)\bdrop\s+\w+|\btruncate\s|create trigger|disable trigger|\bupdate\s+schule\.regel\s+set', c), tag)
        dl = re.findall(r'(?i)\bdelete\s+from\s+(\S+)', c)
        ok(dl == ([] if tag == 'do $ew$' else ['schule.regel_katalog', 'schule.regel']), (tag, dl))
        ok(not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', c))
        ok(len(re.findall(r'(?i)create or replace function', c)) == 1, tag)
    ok(E.md5(E.KB_ALT) == E.KB_ALT_MD5 and E.KB_NEU_MD5 != E.KB_ALT_MD5)
    ok(E.KB_NEU.count("wd_regel('wdh_fehler_bis_offen', 2)") == 1 and E.KB_NEU.count('k.wdh_fehler := k.wdh_fehler + 1;') == 1 and 'k.wdh_fehler >= 1' not in E.KB_NEU)
    alt_z, neu_z = E.KB_ALT.split('\n'), E.KB_NEU.split('\n')
    ok(len(alt_z) == len(neu_z) and sum(1 for a, b in zip(alt_z, neu_z) if a != b) == 2, 'genau zwei Zeilen geändert')
    ok((E.ROW['min'], E.ROW['max'], E.ROW['schritt'], E.ROW['standard']) == (2, 4, 1, 2) and E.ROW['schreibbar'] and E.ROW['einstellbar'] == 'ja' and E.ROW['stufe'] == 1)
    ok('beim zweiten' not in E.RF_ERKL_NEU and 'heute 2' in E.RF_ERKL_NEU)
    print('Teil 1 bestanden')
    return probe, einsp, rueck


def gesamt(pg):
    return S(pg, "select md5(string_agg(to_jsonb(c)::text, '|' order by c.schluessel)) from schule.regel_katalog c") + S(pg, "select md5(string_agg(to_jsonb(x)::text, '|' order by x.schluessel)) from schule.regel x") \
        + S(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{N.KB}')")


def rows(pg):
    return S(pg, "select count(*) from schule.regel_katalog") + '/' + S(pg, "select count(*) from schule.regel_katalog where schreibbar")


def rfmd5(pg):
    return S(pg, 'select ' + N.rowmd5(RF))


def kbmd5(pg):
    return S(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{N.KB}')")


def teil2(probe, einsp, rueck):
    pg = N.bauen(55485)
    try:
        ok(kbmd5(pg) == E.KB_ALT_MD5 and rfmd5(pg) == E.RF_LIVE_MD5 and rows(pg) == '66/17')
        g0 = gesamt(pg)
        faelle = (("create or replace function schule.wd_regel(p text, p_std integer) returns integer language sql stable set search_path to '' as $$ select 1 $$;", 'wd_regel'),
                  ("do $x$ declare d text := pg_get_functiondef(to_regprocedure('" + N.KB + "')); begin execute replace(d, 'least(k.wdh_stufe + 1, 4)', 'least(k.wdh_stufe + 2, 4)'); end $x$;", 'Zustand weder A'),
                  ("update schule.regel_katalog set info = jsonb_set(info, '{titel}', '\"x\"') where schluessel = 'wdh_rueckfall';", 'Zustand weder A'),
                  ("update schule.regel_katalog set risiko = 'niedrig' where schluessel = 'wdh_rueckfall';", 'Zustand weder A'),
                  ("insert into schule.regel_katalog select * from schule.regel_katalog where schluessel = 'wdh_rueckfall' and false;", None),
                  ("update schule.regel set wert = '7'::jsonb where schluessel = 'wdh_rueckfall' and false;", None),
                  ("drop trigger regel_einst_revision on schule.regel;", 'Trigger nicht wie erwartet'))
        for sql, f in faelle:
            if f is None:
                continue
            for pk in (einsp, probe):
                o = pg.sql(sql + '\n' + 'do $rbpaket$ begin execute $rbpaketinhalt$' + pk + '$rbpaketinhalt$; end $rbpaket$;', 'ERROR:')
                ok(f in o and 'nichts geändert' in o, (sql, o[-300:]))
        # vorhandener Wert außerhalb 2..4 / nicht kanonisch im Ausgangszustand
        for w in ("'7'", "'3.0'", "'\"3\"'", "'1'"):
            o = pg.sql(f"insert into schule.regel (schluessel, wert, hinweis) values ('{KEY}', {w}::jsonb, 'x');\n" + 'do $rbpaket$ begin execute $rbpaketinhalt$' + einsp + '$rbpaketinhalt$; end $rbpaket$;', 'ERROR:')
            ok('keine Zahl 2 bis 4' in o and 'nichts geändert' in o, o[-300:])
        ok(gesamt(pg) == g0)
        o = pg.paket(probe, 'PROBELAUF bestanden')
        ok('ALLES zurückgerollt' in o and gesamt(pg) == g0 and rows(pg) == '66/17')
        o = pg.paket(einsp)
        ok('Funktion ersetzt' in o and 'Katalog 67, schreibbar 18' in o, o[-400:])
        ok(kbmd5(pg) == E.KB_NEU_MD5 and rows(pg) == '67/18' and rfmd5(pg) == E.M_RF_NEU and S(pg, 'select ' + N.rowmd5(KEY)) == E.M_ROW)
        ok(S(pg, f"select wert::text from schule.regel where schluessel = '{KEY}'") == '2' and S(pg, f"select revision from schule.regel_katalog where schluessel = '{KEY}'") == '0'
           and S(pg, f"select revision from schule.regel_katalog where schluessel = '{RF}'") == '1')
        ok(S(pg, f"select count(*) from pg_proc where oid = to_regprocedure('{N.KB}') and proconfig = array['search_path=\"\"'] and not prosecdef and provolatile = 'v' and proacl is null") == '1')
        g1 = gesamt(pg)
        o = pg.paket(einsp)
        ok('schon eingespielt, nichts geändert' in o and gesamt(pg) == g1)
        pg.paket(probe, 'PROBELAUF bestanden'); ok(gesamt(pg) == g1)
        # Seiten-Schnittstelle
        r = S1T.regeln(pg)
        x = r[KEY]
        ok(x['schreibbar'] and (x['min'], x['max'], x['schritt']) == (2, 4, 1) and x['untergruppe'] == 'Wiederholungsstufen' and x['titel'] == 'Fehler in Folge, bis eine Etappe wieder offen wird')
        ok('heute 2' in r[RF]['erklaerung'] and 'beim zweiten' not in r[RF]['erklaerung'])
        for nr, (w, c) in enumerate(((1, 'EINST_BEREICH'), (5, 'EINST_BEREICH'), (2.5, 'EINST_GANZZAHL'), (3.0, 'EINST_GANZZAHL'), ('x', 'EINST_TYP'))):
            res = S1T.setzen(pg, [(KEY, w, S1T.regeln(pg)[KEY]['revision'])], f'wdh2-x-{nr}-abc')
            ok(not res['ok'] and S1T.code(res) == [c], (w, res))
        for nr, w in enumerate((3, 4, 2)):
            res = S1T.setzen(pg, [(KEY, w, S1T.regeln(pg)[KEY]['revision'])], f'wdh2-y-{nr}-abc')
            ok(res['ok'] and res['geaendert'] and S1T.wert(pg, KEY) == w, res)
        # Rücknahme (Wert steht auf 2: Regelzeile wird mit gelöscht)
        rf_rev = S(pg, f"select revision from schule.regel_katalog where schluessel = '{RF}'")
        o = pg.paket(rueck)
        ok('karte_buchen und Erklärung wie vorher' in o and 'Katalog 66, schreibbar 17' in o, o[-300:])
        ok(kbmd5(pg) == E.KB_ALT_MD5 == N.LIVE[N.KB] and rfmd5(pg) == E.RF_LIVE_MD5 and rows(pg) == '66/17')
        ok(S(pg, f"select count(*) from schule.regel_katalog where schluessel = '{KEY}'") == '0' and S(pg, f"select count(*) from schule.regel where schluessel = '{KEY}'") == '0')
        ok(S(pg, f"select revision from schule.regel_katalog where schluessel = '{RF}'") == rf_rev, 'Revision von wdh_rueckfall bleibt')
        g2 = gesamt(pg)
        o = pg.paket(rueck); ok('nichts zu tun' in o and gesamt(pg) == g2)
        res = S1T.setzen(pg, [(KEY, 3, 0)], 'wdh2-gesperrt-1')
        ok(not res['ok'] and S1T.code(res) == ['EINST_UNBEKANNT'], res)
        o = pg.paket(einsp)
        ok(kbmd5(pg) == E.KB_NEU_MD5 and rows(pg) == '67/18' and S(pg, 'select ' + N.rowmd5(KEY)) == E.M_ROW)
        ok(S(pg, f"select revision from schule.regel_katalog where schluessel = '{KEY}'") == '0' and S(pg, f"select revision from schule.regel_katalog where schluessel = '{RF}'") == str(int(rf_rev) + 1))
        # Rücknahme/Einspiel bei fremdem Zustand
        pg.sql("update schule.regel_katalog set risiko = 'hoch' where schluessel = '" + KEY + "';")
        o = pg.paket(rueck, 'ERROR:'); ok('RÜCKNAHME ABBRUCH – nichts geändert' in o)
        o = pg.paket(einsp, 'ERROR:'); ok('Zustand weder A' in o)
        pg.sql("update schule.regel_katalog set risiko = 'mittel' where schluessel = '" + KEY + "';")
        print('Teil 2 bestanden')
    finally:
        pg.ende()


# ---------------- Teil 3 -----------------
AUFG = {'A': (10, 101, 102), 'B': (10, 111, 112), 'C': (10, 121, 122), 'X': (11, 201, 202), 'Y': (11, 211, 211), 'P': (12, 301, 302), 'R': (12, 321, 322)}


def karte(e, lz, stufe, due, fehler=0, art='direkt'):
    f = "now() - interval '2 days'" if due else "now() + interval '5 days'"
    return (f"delete from schule.karte_stand where lernender_id = 1 and einheit_id = {e} and lernziel = '{lz}';\n"
            f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, wdh_ab, wdh_lerntage, faellig_am, wdh_fehler, landung_art, landung) "
            f"select 1, {e}, '{lz}', true, t, {stufe}, now() - interval '3 days', 1, {f}, {fehler}, '{art}', jsonb_build_object('am', t) from (select date_trunc('second', now() - interval '40 days') t) x;\n"
            f"update schule.karte_stand set wdh_erlass = '{{\"vor\": true}}'::jsonb where lernender_id = 1 and einheit_id = {e} and lernziel = '{lz}';\n")


def faellig(e, lz):
    return (f"update schule.karte_stand set wdh_lerntage = 1, wdh_ab = now() - interval '9 days', faellig_am = now() - interval '2 days' "
            f"where lernender_id = 1 and einheit_id = {e} and lernziel = '{lz}';\n")


def antwort(lz, art, n=0):
    e, a1, a2 = AUFG[lz]
    a = (a1, a2)[n % 2]
    if art == 'f':
        return W6T.versuch(1, a, richtig=False) + '\n'
    if art == 'r':
        return W6T.versuch(1, a, richtig=True) + '\n'
    return W6T.versuch(1, a, richtig=True, hilfe=1) + '\n'   # Tipp


def lage(pg, e, lz):
    return json.loads(S(pg, f"select jsonb_build_object('stufe', wdh_stufe, 'fehler', wdh_fehler, 'sitzt', sitzt, 'faellig', faellig_am is not null, 'tage', wdh_lerntage, 'ab', wdh_ab is not null, "
                            f"'diff', extract(epoch from faellig_am - wdh_ab), 'folge', folge, 'ff', fehler_folge, 'r', richtig, 'f', falsch, 'ser', serie, 'eig', eigene_loesungen, 'sen', stufe_senkung, "
                            f"'spr', wdh_sprung, 'erl', wdh_erlass - 'am', 'sterne', coalesce((select sum(menge) from schule.sterne s where s.lernender_id = 1), 0)) "
                            f"from schule.karte_stand where lernender_id = 1 and einheit_id = {e} and lernziel = '{lz}'"))


def folgen(seed, anzahl):
    """Zufällige Antwortfolgen als SQL; je Schritt wird die Lage in schule.prot festgehalten (Lauf-Name wird eingesetzt)."""
    rnd = random.Random(seed)
    teile = []
    for q in range(anzahl):
        lz = rnd.choice(list(AUFG))
        e = AUFG[lz][0]
        art = rnd.choice(['direkt', 'sauber', 'sturm'])
        s = karte(e, lz, rnd.randint(0, 4), rnd.random() < 0.6, rnd.choice([0, 0, 1]), art) + 'delete from schule.sterne;\n'
        for st in range(rnd.randint(1, 6)):
            if rnd.random() < 0.5:
                s += faellig(e, lz)
            s += antwort(lz, rnd.choice('ffrrt'), st)
            s += (f"insert into schule.prot select '@LAUF@', {q}, {st}, jsonb_build_object('stufe', wdh_stufe, 'fehler', wdh_fehler, 'sitzt', sitzt, 'faellig', faellig_am is not null, 'tage', wdh_lerntage, "
                  f"'ab', wdh_ab is not null, 'diff', extract(epoch from faellig_am - wdh_ab), 'folge', folge, 'ff', fehler_folge, 'r', richtig, 'f', falsch, 'ser', serie, 'eig', eigene_loesungen, "
                  f"'sen', stufe_senkung, 'spr', wdh_sprung, 'erl', wdh_erlass - 'am', 'sterne', coalesce((select sum(menge) from schule.sterne s where s.lernender_id = 1), 0)) "
                  f"from schule.karte_stand where lernender_id = 1 and einheit_id = {e} and lernziel = '{lz}';\n")
        teile.append(s)
    return ''.join(teile)


def teil3(einsp, rueck):
    pg = N.bauen(55486)
    try:
        # (a) Standardwert: Verhalten vor und nach dem Paket gleich
        pg.sql("create table schule.prot (lauf text, q int, st int, lage jsonb);")
        skript = folgen(20261209, 220)
        pg.sql(skript.replace('@LAUF@', 'alt'))
        pg.paket(einsp)
        ok(S(pg, f"select wert::text from schule.regel where schluessel = '{KEY}'") == '2')
        pg.sql(skript.replace('@LAUF@', 'neu'))
        n_alt, n_neu = S(pg, "select count(*) from schule.prot where lauf = 'alt'"), S(pg, "select count(*) from schule.prot where lauf = 'neu'")
        ok(n_alt == n_neu and int(n_alt) > 600, (n_alt, n_neu))
        diff = S(pg, "select count(*) from schule.prot a join schule.prot b on a.q = b.q and a.st = b.st and a.lauf = 'alt' and b.lauf = 'neu' where a.lage is distinct from b.lage")
        ok(diff == '0', f'{diff} abweichende Schritte')
        offen = S(pg, "select count(*) from schule.prot where lauf = 'alt' and not (lage->>'sitzt')::boolean and lage->>'ab' = 'false' and (lage->>'f')::int > 0")
        mit1 = S(pg, "select count(*) from schule.prot where lauf = 'alt' and (lage->>'fehler')::int = 1")
        ok(int(mit1) > 40 and int(offen) > 20, (mit1, offen))
        stufen = S(pg, "select string_agg(distinct (lage->>'stufe'), ',') from schule.prot where lauf = 'alt'")
        print(f'Gleichheit bei Standardwert 2: {n_alt} Schritte alt = neu (Stände mit einem Fehler: {mit1}, wieder offen: {offen}; Stufen {stufen})')
        # (b) Matrix
        def seite(k, w):
            r = S1T.regeln(pg)[k]
            res = S1T.setzen(pg, [(k, w, r['revision'])], f'm-{k}-{w}-{r["revision"]}', bestaetigt=True)
            ok(res['ok'], res)
        zeilen = []
        for rf in (0, 1):
            seite(RF, rf)
            for n in (2, 3, 4):
                seite(KEY, n)
                for modus in ('sofort', 'faellig'):
                    for lz, start in (('A', 3), ('B', 0)):
                        e = AUFG[lz][0]
                        pg.sql('delete from schule.sterne;\n' + karte(e, lz, start, True))
                        stufe, f, offen = start, 0, False
                        for i in range(1, 6):
                            pg.sql((faellig(e, lz) if modus == 'faellig' and not offen else '') + antwort(lz, 'f', i))
                            if not offen:
                                if f + 1 >= n:
                                    offen, stufe, f = True, 0, 0
                                else:
                                    f += 1
                                    stufe = max(stufe - 1, 0) if rf == 1 else stufe
                            x = lage(pg, e, lz)
                            if offen:
                                ok(x['sitzt'] is False and x['stufe'] == 0 and x['fehler'] == 0 and x['faellig'] is False and x['ab'] is False, (rf, n, modus, i, x))
                            else:
                                ok(x['sitzt'] is True and x['stufe'] == stufe and x['fehler'] == f and x['tage'] == 1, (rf, n, modus, i, x))
                            ok(x['sterne'] == 0)
                        zeilen.append((rf, n, modus, lz, start, 'geöffnet beim Fehler Nr. ' + str(n)))
        ok(len(zeilen) == 24)
        print('Matrix bestanden: wdh_rueckfall 0/1 x Schwelle 2/3/4 x 1 bis 5 Fehler in Folge x sofort/fällig x Start Stufe D und A: offen beim Fehler Nr. = Schwelle; davor Stufe -1 je Fehler nur bei Rückfall 1 (nie unter 0), '
              'Zähler = Zahl der Fehler; nach dem Öffnen Stufe 0, kein Termin, weitere Fehler ändern nichts; keine Sterne')
        # (c) richtige Antwort setzt zurück; Schwelle zwischen den Fehlern; Erlass
        seite(RF, 0); seite(KEY, 3)
        e = 10
        pg.sql(karte(e, 'C', 2, True) + antwort('C', 'f') + antwort('C', 'f'))
        x = lage(pg, e, 'C'); ok((x['fehler'], x['sitzt'], x['stufe']) == (2, True, 2), x)
        pg.sql(faellig(e, 'C') + antwort('C', 'r'))
        x = lage(pg, e, 'C'); ok((x['fehler'], x['sitzt'], x['stufe']) == (0, True, 3), x)
        pg.sql(antwort('C', 'f'))
        x = lage(pg, e, 'C'); ok((x['fehler'], x['sitzt']) == (1, True), x)
        pg.sql(karte(e, 'C', 2, True) + antwort('C', 'f') + antwort('C', 't'))             # Tipp zählt als richtig und setzt zurück (Verhalten wie bisher)
        x = lage(pg, e, 'C'); ok(x['fehler'] == 0 and x['sitzt'], x)
        seite(KEY, 4)
        pg.sql(karte(e, 'C', 2, True) + antwort('C', 'f') + antwort('C', 'f'))
        seite(KEY, 2)                                                                       # gesenkt zwischen den Fehlern: der nächste Fehler öffnet sofort
        pg.sql(antwort('C', 'f'))
        x = lage(pg, e, 'C'); ok((x['sitzt'], x['stufe'], x['fehler']) == (False, 0, 0), x)
        seite(KEY, 2)
        pg.sql(karte(e, 'C', 2, True) + antwort('C', 'f'))
        seite(KEY, 4)                                                                       # erhöht nach dem ersten Fehler: der zweite öffnet nicht
        pg.sql(antwort('C', 'f'))
        x = lage(pg, e, 'C'); ok((x['sitzt'], x['fehler']) == (True, 2), x)
        pg.sql(antwort('C', 'f') + antwort('C', 'f'))
        x = lage(pg, e, 'C'); ok((x['sitzt'], x['fehler']) == (False, 0), x)
        # P2-N1: richtig mit Tipp bei FÄLLIGER Wiederholung zählt nicht: Zähler und Stufe bleiben (wdh_nur_selbst); nicht fällig: Zähler wird zurückgesetzt (siehe oben)
        pg.sql(karte(e, 'C', 2, True) + antwort('C', 'f') + faellig(e, 'C') + antwort('C', 't'))
        x = lage(pg, e, 'C'); ok((x['fehler'], x['sitzt'], x['stufe']) == (1, True, 2), ('Tipp bei fälliger Wiederholung', x))
        pg.sql(faellig(e, 'C') + antwort('C', 'f'))
        x = lage(pg, e, 'C'); ok((x['fehler'], x['sitzt']) == (2, True), x)
        # Erlass-Vermerk: erste Wiederholung falsch -> später nie Erlass, auch mit höherer Schwelle
        seite(KEY, 3)
        pg.sql('delete from schule.sterne;\n' + f"delete from schule.karte_stand where lernender_id = 1 and einheit_id = 12 and lernziel = 'P';\n"
               "insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, wdh_ab, wdh_lerntage, faellig_am, wdh_fehler, landung_art, landung) "
               "select 1, 12, 'P', true, t, 0, now() - interval '3 days', 1, now() - interval '2 days', 0, 'direkt', jsonb_build_object('am', t) from (select date_trunc('second', now() - interval '40 days') t) x;\n"
               + antwort('P', 'f') + faellig(12, 'P') + antwort('P', 'r'))
        x = lage(pg, 12, 'P'); ok((x['stufe'], x['fehler'], x['sitzt'], x['erl']['erlassen'], x['erl']['bestanden']) == (1, 0, True, 0, False) and x['sterne'] == 10, x)
        print('Zusammenspiel bestanden: richtige Antwort setzt die Zählung zurück, Schwelle zwischen den Fehlern geändert wirkt ab dem nächsten Fehler, erste Wiederholung falsch -> kein Erlass')
        # Erlass-Werte 0/1/2 (Katalog-Paket EINST-ERLASS ist hier nicht eingespielt: Werte direkt gesetzt) mit Fehlern vor der Landung der Wiederholung
        for w in (0, 1, 2):
            pg.sql(f"update schule.regel set wert = '{w}'::jsonb where schluessel = 'wdh_erlass_direkt';\n" + 'delete from schule.sterne;\n'
                   + "delete from schule.karte_stand where lernender_id = 1 and einheit_id = 12 and lernziel = 'R';\n"
                   "insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, wdh_ab, wdh_lerntage, faellig_am, wdh_fehler, landung_art, landung) "
                   "select 1, 12, 'R', true, t, 0, now() - interval '3 days', 1, now() - interval '2 days', 0, 'direkt', jsonb_build_object('am', t) from (select date_trunc('second', now() - interval '40 days') t) x;\n"
                   + antwort('R', 'r'))
            x = lage(pg, 12, 'R')
            ok((x['stufe'], x['sitzt'], x['sterne']) == (1 + w, True, 10 * (1 + w)), (w, x))
        print('Erlass 0/1/2 bleibt von der Schwelle unberührt: Stufe 1 + Wert, Sterne 10 x (1 + Wert)')
        # Rücknahme: wieder die feste Schwelle 2, auch wenn der Wert in schule.regel auf 4 steht
        seite(KEY, 4)
        pg.paket(rueck)
        pg.sql(karte(e, 'C', 2, True) + antwort('C', 'f') + antwort('C', 'f'))
        x = lage(pg, e, 'C'); ok((x['sitzt'], x['stufe']) == (False, 0), ('nach der Rücknahme gilt wieder: zweiter Fehler öffnet', x))
    finally:
        pg.ende()


def teil4(probe, einsp, rueck):
    """EINST-ERLASS (freigegebene Dateien, unverändert) zusammen mit EINST-WDH2: erlaubte Zustände und Reihenfolgen, mit geänderten Regelwerten dazwischen."""
    E1 = (AUS / 'einst_erlass_einspielen.sql').read_text(encoding='utf-8')
    R1 = (AUS / 'einst_erlass_ruecknahme.sql').read_text(encoding='utf-8')
    P1 = (AUS / 'einst_erlass_probe.sql').read_text(encoding='utf-8')
    ok(E.EE.LIVE_MD5 in einsp and E.EE.NEU_MD5 in einsp)
    pg = N.bauen(55487)
    try:
        def seite(k, w):
            r = S1T.regeln(pg)[k]
            res = S1T.setzen(pg, [(k, w, r['revision'])], f'k4-{k}-{w}-{r["revision"]}', bestaetigt=True)
            ok(res['ok'], res)

        def erl(pk, f=None):
            return pg.paket(pk, f)
        ez = lambda: S(pg, 'select ' + N.rowmd5('wdh_erlass_direkt', 'wdh_erlass_sauber'))
        ok(ez() == E.EE.LIVE_MD5 and rows(pg) == '66/17')
        # ERLASS nicht eingespielt: WDH2 geht (Zustand "ERLASS alt")
        pg.paket(probe, 'PROBELAUF bestanden'); ok(rows(pg) == '66/17')
        # ERLASS zuerst
        erl(P1, 'PROBELAUF bestanden'); erl(E1); ok(ez() == E.EE.NEU_MD5 and rows(pg) == '66/19')
        pg.paket(probe, 'PROBELAUF bestanden'); ok(rows(pg) == '66/19')
        o = pg.paket(einsp); ok('schreibbar 20' in o, o[-300:]); ok(rows(pg) == '67/20' and ez() == E.EE.NEU_MD5)
        g = gesamt(pg); o = pg.paket(einsp); ok('schon eingespielt' in o and gesamt(pg) == g)
        pg.paket(probe, 'PROBELAUF bestanden'); ok(gesamt(pg) == g)
        # Regelwerte dazwischen ändern
        seite('wdh_erlass_direkt', 0); seite('wdh_erlass_sauber', 2); seite(RF, 1); seite(KEY, 4)
        # bekannte Grenze: ERLASS-Einspielen und -Rücknahme bei eingespieltem WDH2 abgelehnt, nichts geändert
        g = gesamt(pg)
        o = erl(E1, 'ERROR:'); ok('nichts geändert' in o and gesamt(pg) == g)
        o = erl(R1, 'ERROR:'); ok('RÜCKNAHME ABBRUCH' in o and gesamt(pg) == g and ez() == E.EE.NEU_MD5)
        # WDH2 zurück (Wert 4 bleibt in schule.regel), dann ERLASS zurück
        o = pg.paket(rueck); ok('Katalog 66, schreibbar 19' in o, o[-300:])
        ok(rows(pg) == '66/19' and kbmd5(pg) == E.KB_ALT_MD5 and S1T.wert(pg, KEY) == 4 and S1T.wert(pg, RF) == 1 and S1T.wert(pg, 'wdh_erlass_sauber') == 2)
        o = pg.paket(rueck); ok('nichts zu tun' in o)
        erl(R1); ok(ez() == E.EE.LIVE_MD5 and rows(pg) == '66/17')
        o = erl(R1); ok('nichts zu tun' in o or 'NOTICE' in o)
        # WDH2 bei „ERLASS zurückgenommen“ (Wert 4 vorhanden und kanonisch: bleibt)
        o = pg.paket(einsp); ok('schreibbar 18' in o, o[-300:]); ok(rows(pg) == '67/18' and S1T.wert(pg, KEY) == 4 and S(pg, 'select schule.wd_regel(' + "'" + KEY + "', 9)") == '4')
        o = pg.paket(einsp); ok('schon eingespielt' in o)
        o = erl(E1, 'ERROR:'); ok('nichts geändert' in o)
        pg.paket(rueck); ok(rows(pg) == '66/17')
        erl(E1); ok(rows(pg) == '66/19'); pg.paket(einsp); ok(rows(pg) == '67/20')
        pg.paket(rueck); erl(R1); ok(rows(pg) == '66/17' and kbmd5(pg) == E.KB_ALT_MD5 and rfmd5(pg) == E.RF_LIVE_MD5 and ez() == E.EE.LIVE_MD5)
        # fremder Zustand der Erlass-Zeilen: WDH2 lehnt ab
        pg.sql("update schule.regel_katalog set risiko = 'mittel' where schluessel = 'wdh_erlass_direkt';")
        o = pg.paket(einsp, 'ERROR:'); ok('Erlass-Zeilen' in o and 'nichts geändert' in o)
        print('Teil 4 bestanden: ERLASS -> WDH2 -> Zweitläufe -> WDH2 zurück -> ERLASS zurück -> alles erneut, mit geänderten Regelwerten dazwischen; ERLASS-Einspielen/-Rücknahme bei eingespieltem WDH2 abgelehnt (bekannte Grenze)')
    finally:
        pg.ende()


STAND_IN = """
create function schule.np_runde_ergaenzen(p_l bigint, p_tag date) returns integer language sql set search_path = '' as $$ select 0 $$;
create function schule.cockpit_nachpruefung_np0(p_l bigint, p_e bigint, p_lz text, p_seit timestamptz, p_stufe smallint, p_ohne bigint[]) returns jsonb language sql set search_path = '' as $$ select '{}'::jsonb $$;
insert into schule.regel (schluessel, wert, hinweis) values ('cockpit_np_runde', '1', 'Stellvertreter'), ('cockpit_np_runde_max', '4', 'Stellvertreter'), ('cockpit_np_runde_ab', '"2026-12-09"', 'Stellvertreter')
  on conflict (schluessel) do nothing;
update schule.regel set wert = '7' where schluessel = 'cockpit_nachpruefung_lerntage' and wert = '10'::jsonb;
"""


def teil_a_stellvertreter():
    """EINST-NP Teil A (Werte festhalten): Tabelle, Triggerfunktion, Trigger und cockpit_nachpruefung mit den ECHTEN Texten aus der Einspiel-Datei von Teil A (origin/helfer-einst-np) – ohne NP-RUNDE-Kette dahinter.
    EINST-NP Teil B prüft Funktions-md5, Triggerfunktion-md5 und die Trigger-Eigenschaften."""
    ae = N.git_show('origin/helfer-einst-np', 'tools/tests/aus/einst_np_werte_einspielen.sql')
    assert ae, 'Teil-A-Datei lesbar'
    bl = re.findall(r"execute \$fn\$(.*?)\$fn\$;", ae, re.S)
    tr = re.search(r"create trigger np_werte_festhalten[^;]*;", ae)
    assert len(bl) == 2 and tr, 'Teil A: zwei Funktionen und der Trigger gefunden'
    return ("create table schule.cockpit_besprechung_etappe (id bigserial primary key, lernender_id bigint, einheit_id bigint, lernziel text, besprochen_am timestamptz, entfernt_am timestamptz,\n"
            "  np_anzahl smallint, np_richtig smallint, np_lerntage smallint);\n" + bl[0] + ";\n" + tr.group(0) + "\n" + bl[1] + ";\n")


def teil5(probe, einsp, rueck):
    """EINST-WDH2 Fassung 3 (relative Zählung) mit EINST-ERLASS und EINST-NP (Dateien aus origin/helfer-einst-np; NP-RUNDE durch Stellvertreter): alle Reihenfolgen, Rücknahmen, Zweitläufe."""
    NP = {n: N.git_show('origin/helfer-einst-np', f'tools/tests/aus/einst_np_{n}.sql') for n in ('einspielen', 'probe', 'ruecknahme')}
    ok(all(NP.values()), 'EINST-NP-Dateien lesbar')
    E1, R1, P1 = ((AUS / f'einst_erlass_{n}.sql').read_text(encoding='utf-8') for n in ('einspielen', 'ruecknahme', 'probe'))
    NE, NR, NPR = NP['einspielen'], NP['ruecknahme'], NP['probe']
    pg = N.bauen(55488)
    try:
        pg.sql(STAND_IN + teil_a_stellvertreter())
        z0 = gesamt(pg)
        # Reihenfolge 1: ERLASS (live zuerst) -> NP -> WDH2
        pg.paket(E1); ok(rows(pg) == '66/19')
        pg.paket(NPR, 'PROBELAUF bestanden'); o = pg.paket(NE); r_np = rows(pg)
        n1, m1 = map(int, r_np.split('/'))
        pg.paket(probe, 'PROBELAUF bestanden'); ok(rows(pg) == r_np)
        o = pg.paket(einsp); ok(rows(pg) == f'{n1 + 1}/{m1 + 1}' and kbmd5(pg) == E.KB_NEU_MD5 == '090da56fe3d62ca19dfee8716dd552ef', (o[-300:], rows(pg)))
        g = gesamt(pg); o = pg.paket(einsp); ok('schon eingespielt' in o and gesamt(pg) == g)
        o = pg.paket(NE); ok('schon eingespielt' in o and gesamt(pg) == g)
        for k, w, n in (('wdh_fehler_bis_offen', 3, 1), ('cockpit_np_runde_max', 6, 2), ('wdh_erlass_sauber', 2, 3)):
            r = S1T.regeln(pg)[k]; res = S1T.setzen(pg, [(k, w, r['revision'])], f'w5-{n}-{k}-abc', bestaetigt=True); ok(res['ok'], res)
        # Rücknahme WDH2 bei eingespieltem NP und ERLASS: nur seine Zeile
        o = pg.paket(rueck); ok(rows(pg) == r_np and kbmd5(pg) == E.KB_ALT_MD5 and S1T.wert(pg, KEY) == 3, o[-300:])
        o = pg.paket(rueck); ok('nichts zu tun' in o)
        pg.paket(einsp); ok(rows(pg) == f'{n1 + 1}/{m1 + 1}' and S(pg, 'select schule.wd_regel(' + "'" + KEY + "', 9)") == '3')
        # NP zurück bei eingespieltem WDH2, dann WDH2 zurück, dann ERLASS zurück
        pg.paket(NR); ok(rows(pg) == '67/20', rows(pg))
        pg.paket(rueck); ok(rows(pg) == '66/19'); pg.paket(R1); ok(rows(pg) == '66/17')
        # Reihenfolge 2: ERLASS -> WDH2 -> NP, Zweitläufe, alles zurück in umgekehrter Reihenfolge
        pg.paket(E1); pg.paket(einsp); ok(rows(pg) == '67/20'); pg.paket(NE); ok(rows(pg) == f'{n1 + 1}/{m1 + 1}')
        g = gesamt(pg); pg.paket(einsp); pg.paket(NE); ok(gesamt(pg) == g)
        pg.paket(NR); pg.paket(rueck); pg.paket(R1); ok(rows(pg) == '66/17')
        # Reihenfolge 3: ohne ERLASS: NP -> WDH2 und WDH2 -> NP
        pg.paket(NE); ok(rows(pg) == '67/21'); pg.paket(einsp); ok(rows(pg) == '68/22'); pg.paket(rueck); pg.paket(NR); ok(rows(pg) == '66/17')
        pg.paket(einsp); ok(rows(pg) == '67/18'); pg.paket(NE); ok(rows(pg) == '68/22'); pg.paket(NR); pg.paket(rueck); ok(rows(pg) == '66/17')
        # fremde Zusatzzeile VOR dem Einspielen wird (bewusst) nicht erkannt; aber jede Änderung an anderen Zeilen DURCH das Paket wäre sichtbar: Rest-md5 gleich
        pg.sql("insert into schule.regel_katalog select * from schule.regel_katalog where schluessel = 'cockpit_fehler' and false;")
        # Erlass-Zeilen fremd -> Abbruch
        pg.sql("update schule.regel_katalog set risiko = 'mittel' where schluessel = 'wdh_erlass_sauber';")
        o = pg.paket(einsp, 'ERROR:'); ok('nichts geändert' in o)
        print('Teil 5 bestanden: ERLASS -> NP -> WDH2, ERLASS -> WDH2 -> NP, NP/WDH2 ohne ERLASS in beiden Reihenfolgen, Zweitläufe, Werte dazwischen, Rücknahmen in verschiedenen Reihenfolgen, relative Zählung')
    finally:
        pg.ende()


if __name__ == '__main__':
    pr, ei, rk = teil1()
    teil2(pr, ei, rk)
    teil3(ei, rk)
    teil4(pr, ei, rk)
    teil5(pr, ei, rk)
    print(f'{ZAHL["n"]} Prüfungen')
    print('OK')
