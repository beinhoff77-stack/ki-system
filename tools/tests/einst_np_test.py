"""Test für EINST-NP (tools/tests/einst_np_einspielen.py; Migration 20270112_einst_np.sql, Probe und Rücknahme unter tools/tests/aus/).

Teil 1: Dateien auf dem Stand, Größe unter 20 000 Bytes, Probe = Einspielen bis auf v_probe, nur Katalog (kein Funktions-/Trigger-/Regel-Eingriff), Zeilen alt = live (Fingerabdruck), neue Zeilen nur
  in den erlaubten Feldern anders, Bereiche und Standardwerte stimmig.
Teil 2 (lokales PostgreSQL, EINST-Nachbau mit erfundenen Daten, Live-Stand 9.12.2026 – NICHT die echte Datenbank; NP-RUNDE ist hier nur durch Stellvertreter dargestellt: die zwei Funktionen,
  die das Paket prüft, und die Regeln. Die echte NP-RUNDE läuft im Nachbau von np_runde_e2e.py, Gruppe j): ohne NP-RUNDE Abbruch; fremde Zustände -> Abbruch ohne Änderung; Probe; Einspielen;
  Zweitlauf; Seiten-Schnittstelle (Bereiche, Typen, Abhängigkeit richtig <= anzahl, Revision); Rücknahme; Zweitlauf der Rücknahme; erneut einspielen.
Teil 3: Reihenfolgen mit EINST-ERLASS und EINST-WDH2 (Fassung 2, unveränderte Dateien) und dem NP-RUNDE-Stellvertreter, mit Wertänderungen dazwischen und vollständigen Rücknahmen.
Aufruf: python3 -I tools/tests/einst_np_test.py   (endet mit OK). Braucht die Dateien von EINST-ERLASS/-WDH2: Arbeitskopie unter EE_WURZEL (Standard /home/claude/np-ursache/ee, Zweig origin/helfer-einst-erlass).
"""
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

MEIN = Path(__file__).resolve().parent.parent.parent
EE = Path(os.environ.get('EE_WURZEL', '/home/claude/np-ursache/ee'))
if not (EE / 'tools/tests/einst_erl_nachbau.py').exists():
    raise SystemExit('EE_WURZEL: Arbeitskopie von origin/helfer-einst-erlass (mit einst_erl_nachbau.py) fehlt')
sys.path.insert(0, str(EE / 'tools/tests'))
import einst_erl_nachbau as N  # noqa: E402
import einst_s1_test as S1T  # noqa: E402
import einst_wdh2_einspielen as W2  # noqa: E402
import einst_erlass_einspielen as ER  # noqa: E402
_sp = importlib.util.spec_from_file_location('einst_np_einspielen', MEIN / 'tools/tests/einst_np_einspielen.py')
E = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(E)
sys.path.insert(0, str(MEIN / 'tools/tests'))
import einst_np_werte as A  # noqa: E402  (Teil A: Werte festhalten; hier nur sein Funktionstext für den Stellvertreter)

AUS = MEIN / 'tools/tests/aus'
EEAUS = EE / 'tools/tests/aus'
S = N.scalar
ZAHL = {'n': 0}
KA, KR, KL, KJ, MX = E.KA, E.KR, E.KL, 'cockpit_nachpruefung_je_lerntag', E.MX
VIER = (KA, KR, KL, MX)


def ok(bedingung, meldung=''):
    ZAHL['n'] += 1
    assert bedingung, meldung


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/einst_np_einspielen.py'], capture_output=True, text=True, cwd=str(MEIN))
    ok(p.returncode == 0, p.stderr)
    einsp, probe, rueck = ((AUS / 'einst_np_einspielen.sql').read_text(encoding='utf-8'), (AUS / 'einst_np_probe.sql').read_text(encoding='utf-8'), (AUS / 'einst_np_ruecknahme.sql').read_text(encoding='utf-8'))
    ok(E.MIGRATION.read_text(encoding='utf-8') == einsp)
    ok(len(einsp.encode()) < 20000 and len(probe.encode()) < 20000 and len(rueck.encode()) < 20000, 'Dateien unter 20 000 Bytes')
    ok(probe.replace('v_probe boolean := true;', 'v_probe boolean := false;') == einsp and 'v_probe boolean := false;' in einsp)
    for t, tag in ((einsp, 'do $en$'), (probe, 'do $en$'), (rueck, 'do $enr$')):
        c = ohne_kommentar(t)
        ok(c.strip().startswith(tag) and c.strip().endswith(';'))
        ok(not re.search(r'(?i)\bdrop\s+\w+|\btruncate\s|(?-i:create trigger)|disable trigger|create or replace function|\bupdate\s+schule\.regel\s+set|\binsert\s+into\s+schule\.regel\s*\(', c), tag)
        dl = re.findall(r'(?i)\bdelete\s+from\s+(\S+)', c)
        ok(dl == ([] if tag == 'do $en$' else ['schule.regel_katalog']), (tag, dl))
        ok(not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', c) and '@@' not in t)
    ok(E.FP_ALT == E.FP_ALT_LIVE)
    ok(len({E.FP_ALT, E.FP_NEU}) == 2)
    erlaubt = {'min', 'max', 'standard', 'stufe', 'schreibbar', 'info'}
    for k in (KA, KR, KL):
        a, n = E.ALT[k], E.N[k]
        ok({f for f in a if a[f] != n[f]} <= erlaubt and {'stufe', 'schreibbar', 'info'} <= {f for f in a if a[f] != n[f]}, (k, {f for f in a if a[f] != n[f]}))
        ok(n['stufe'] == 1 and n['schreibbar'] and n['einstellbar'] == 'ja' and 'stufe_grund' not in n['info'] and n['min'] <= n['standard'] <= n['max'] and n['min'] >= a['min'] and n['max'] <= a['max'])
        ok(n['info']['heutiger_wert'] == n['standard'] and n['info']['repo_standard'] == n['standard'], k)
        ok(n['info']['wirkung_hinweis'] != '' and ('laufende' in n['info']['wirkung_hinweis'] or 'Nachprüfungen' in n['info']['wirkung_hinweis']), k)
    ok([(E.N[k]['min'], E.N[k]['max'], E.N[k]['standard']) for k in (KA, KR, KL)] == [(1, 3, 3), (1, 3, 2), (7, 30, 7)])
    ok(E.N[KA]['bedingungen'] == E.ALT[KA]['bedingungen'] and E.N[KR]['bedingungen'] == E.ALT[KR]['bedingungen'] and E.N[KA]['block'] == 'nachpruefung')
    for k in (KA, KR, KL):
        ok('laufende Nachprüfungen behalten ihre' in E.N[k]['info']['wirkung_hinweis'] and 'ab jetzt' in E.N[k]['info']['wirkung_hinweis'], k)
    ok('Bewertungsmaßstab' in E.NEU_MX['info']['wirkung_hinweis'] and 'laufende Nachprüfungen' in E.NEU_MX['info']['wirkung_hinweis'])
    ok((E.NEU_MX['min'], E.NEU_MX['max'], E.NEU_MX['standard'], E.NEU_MX['stufe'], E.NEU_MX['schreibbar'], E.NEU_MX['wirkung_ab']) == (3, 6, 4, 1, True, 'nächster Lerntag'))
    print('Teil 1 bestanden')
    return probe, einsp, rueck


# ---------------- Nachbau ----------------
NPRUNDE_IN = """
create function schule.np_runde_ergaenzen(p_l bigint, p_tag date) returns integer language sql set search_path = '' as $$ select 0 $$;
create function schule.cockpit_nachpruefung_np0(p_l bigint, p_e bigint, p_lz text, p_seit timestamptz, p_stufe smallint, p_ohne bigint[]) returns jsonb language sql set search_path = '' as $$ select '{}'::jsonb $$;
insert into schule.regel (schluessel, wert, hinweis) values ('cockpit_np_runde', '1', 'Stellvertreter'), ('cockpit_np_runde_max', '4', 'Stellvertreter'), ('cockpit_np_runde_ab', '"2026-12-09"', 'Stellvertreter')
  on conflict (schluessel) do nothing;
update schule.regel set wert = '7' where schluessel = 'cockpit_nachpruefung_lerntage' and wert = '10'::jsonb;
"""
# Teil A (Werte festhalten) als Stellvertreter: die echte Funktion von Teil A (Text aus dem Generator), die Triggerfunktion nur als Hülle; geprüft wird von Teil B nur Funktions-md5 und Vorhandensein
A_IN = ("create table schule.cockpit_besprechung_etappe (id bigserial primary key, lernender_id bigint, einheit_id bigint, lernziel text, besprochen_am timestamptz, entfernt_am timestamptz,\n"
        "  np_anzahl smallint, np_richtig smallint, np_lerntage smallint);\n"
        "create or replace function " + A.KOPF + "\nas $function$" + A.NEU + "$function$;\n"
        "create function schule.np_werte_festhalten() returns trigger language plpgsql set search_path = ''\nas $function$" + A.TRG + "$function$;\n"
        "create trigger np_werte_festhalten before insert or update on schule.cockpit_besprechung_etappe for each row execute function schule.np_werte_festhalten();\n")
STAND_IN = NPRUNDE_IN + A_IN
OHNE_STAND_IN = """
drop table schule.cockpit_besprechung_etappe; drop function schule.np_werte_festhalten(); drop function schule.cockpit_nachpruefung(bigint, bigint, text, timestamptz, smallint, bigint[]);
drop function schule.np_runde_ergaenzen(bigint, date); drop function schule.cockpit_nachpruefung_np0(bigint, bigint, text, timestamptz, smallint, bigint[]);
delete from schule.regel where schluessel in ('cockpit_np_runde', 'cockpit_np_runde_max', 'cockpit_np_runde_ab');
update schule.regel set wert = '10' where schluessel = 'cockpit_nachpruefung_lerntage' and wert = '7'::jsonb;
"""


def rows(pg):
    return S(pg, "select count(*) from schule.regel_katalog") + '/' + S(pg, "select count(*) from schule.regel_katalog where schluessel is not null and schreibbar")


def fp3(pg):
    return S(pg, 'select ' + N.rowmd5(KA, KL, KR))


def fpm(pg):
    return S(pg, "select coalesce((select md5((to_jsonb(c) - 'revision' - 'geaendert_am')::text) from schule.regel_katalog c where c.schluessel = '" + MX + "'), '-')")


def gesamt(pg, mit_revision=True):
    r = "to_jsonb(c)::text" if mit_revision else "(to_jsonb(c) - 'revision' - 'geaendert_am')::text"
    return (S(pg, f"select md5(string_agg({r}, '|' order by c.schluessel collate \"C\")) from schule.regel_katalog c")
            + S(pg, "select md5(string_agg(to_jsonb(x)::text, '|' order by x.schluessel collate \"C\")) from schule.regel x")
            + S(pg, "select md5(string_agg(p.oid::regprocedure::text || md5(p.prosrc), chr(10) order by p.oid::regprocedure::text collate \"C\")) from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace)"))


def rev(pg, k):
    return int(S(pg, f"select revision from schule.regel_katalog where schluessel = '{k}'"))


def seite(pg, k, w, nr):
    r = S1T.regeln(pg)[k]
    return S1T.setzen(pg, [(k, w, r['revision'])], f'np-{nr}-{k}-{w}-{r["revision"]}', bestaetigt=True)


def run(pg, sql, fehler=None):
    return pg.paket(sql, fehler) if fehler is not False else pg.sql(sql)


def teil2(probe, einsp, rueck):
    pg = N.bauen(55490)
    try:
        ok(rows(pg) == '66/17' and fp3(pg) == E.FP_ALT and fpm(pg) == '-', 'Nachbau-Zeilen = live (Fingerabdruck der drei Zeilen)')
        g0 = gesamt(pg)
        # ohne NP-RUNDE
        for pk in (einsp, probe):
            o = pg.paket(pk, 'ERROR:'); ok('NP-RUNDE (20270111) ist nicht eingespielt' in o and 'nichts geändert' in o, o[-300:])
        ok(gesamt(pg) == g0)
        pg.sql(NPRUNDE_IN)
        gz = gesamt(pg)
        for pk in (einsp, probe):
            o = pg.paket(pk, 'ERROR:'); ok('EINST-NP Teil A' in o and 'nichts geändert' in o, o[-300:])
        ok(gesamt(pg) == gz)
        pg.sql(A_IN)
        g1 = gesamt(pg)
        # Rücknahme im Zustand „wie live“: nichts zu tun
        o = pg.paket(rueck); ok('nichts zu tun' in o and gesamt(pg) == g1)
        # fremde Zustände
        faelle = [("update schule.regel_katalog set risiko = 'hoch' where schluessel = '%s';" % KA, 'nicht im erwarteten Ausgangszustand'),
                  ("update schule.regel_katalog set info = jsonb_set(info, '{titel}', '\"x\"') where schluessel = '%s';" % KL, 'nicht im erwarteten Ausgangszustand'),
                  ("update schule.regel_katalog set bedingungen = '[]'::jsonb where schluessel = '%s';" % KR, 'nicht im erwarteten Ausgangszustand'),
                  ("update schule.regel_katalog set schreibbar = true, stufe = 1 where schluessel = '%s';" % KJ, None),
                  ("insert into schule.regel_katalog select (c).* from (select c from schule.regel_katalog c where schluessel = '%s') x;" % KJ, None),
                  ("update schule.regel set wert = '5' where schluessel = '%s';" % KL, 'liegt nicht in 7 bis 30'),
                  ("update schule.regel set wert = '31' where schluessel = '%s';" % KL, 'liegt nicht in 7 bis 30'),
                  ("update schule.regel set wert = '4' where schluessel = '%s';" % KA, 'liegt nicht in 1 bis 3'),
                  ("update schule.regel set wert = '0' where schluessel = '%s';" % KR, 'liegt nicht in 1 bis 3'),
                  ("update schule.regel set wert = '3.0' where schluessel = '%s';" % KA, 'liegt nicht in 1 bis 3'),
                  ("update schule.regel set wert = '\"3\"' where schluessel = '%s';" % KA, 'liegt nicht in 1 bis 3'),
                  ("update schule.regel set wert = '2' where schluessel = '%s';" % MX, 'liegt nicht in 3 bis 6'),
                  ("update schule.regel set wert = '7' where schluessel = '%s';" % MX, 'liegt nicht in 3 bis 6'),
                  ("delete from schule.regel where schluessel = '%s';" % MX, 'liegt nicht in 3 bis 6'),
                  ("update schule.regel set wert = '0' where schluessel = '%s';" % 'cockpit_np_runde', 'NP-RUNDE (20270111) ist nicht eingespielt'),
                  ("update schule.regel set wert = '1' where schluessel = '%s';" % KA, 'richtig ist größer als anzahl'),
                  ("update schule.regel_katalog set revision = revision + 5 where schluessel = '%s';" % KJ, None),
                  ("do $x$ declare d text := pg_get_functiondef(to_regprocedure('schule.einst_berechtigt(text)')); begin execute replace(d, 'AS $function$', 'AS $function$ /* x */ '); end $x$;", 'md5'),
                  ("drop trigger regel_einst_revision on schule.regel;", 'Trigger nicht wie erwartet')]
        for sql, f in faelle:
            if f is None:
                continue
            for pk in (einsp, probe):
                o = pg.sql(sql + '\n' + 'do $rbpaket$ begin execute $rbpaketinhalt$' + pk + '$rbpaketinhalt$; end $rbpaket$;', 'ERROR:')
                ok(f in o and 'nichts geändert' in o, (sql, o[-300:]))
        ok(gesamt(pg) == g1)
        # Probe
        o = pg.paket(probe, 'PROBELAUF bestanden'); ok('ALLES zurückgerollt' in o and 'einst_setzen 31 Aufrufe' in o and gesamt(pg) == g1 and rows(pg) == '66/17', o[-300:])
        revs = {k: rev(pg, k) for k in (KA, KR, KL)}
        # Einspielen
        o = pg.paket(einsp); ok('Katalog geändert' in o and 'Katalog 67, schreibbar 21' in o, o[-400:])
        ok(rows(pg) == '67/21' and fp3(pg) == E.FP_NEU and fpm(pg) == E.FP_MAX)
        ok(all(rev(pg, k) == revs[k] + 1 for k in (KA, KR, KL)) and rev(pg, MX) == 0)
        ok(S(pg, "select count(*) from schule.regel_katalog where schreibbar") == '21' and S(pg, f"select count(*) from schule.regel_katalog where schluessel = '{KJ}' and not schreibbar and stufe = 3") == '1')
        ok([S1T.wert(pg, k) for k in VIER] == [3, 2, 7 if S1T.wert(pg, KL) == 7 else 10, 4], 'Werte unverändert')
        g2 = gesamt(pg)
        o = pg.paket(einsp); ok('schon eingespielt, nichts geändert' in o and gesamt(pg) == g2)
        pg.paket(probe, 'PROBELAUF bestanden'); ok(gesamt(pg) == g2)
        # Seiten-Schnittstelle
        r = S1T.regeln(pg)
        for k, (mn, mx, sd) in {KA: (1, 3, 3), KR: (1, 3, 2), KL: (7, 30, 7), MX: (3, 6, 4)}.items():
            ok(r[k]['schreibbar'] and (r[k]['min'], r[k]['max'], r[k]['schritt']) == (mn, mx, 1) and r[k]['titel'] and r[k]['erklaerung'] and r[k].get('wirkung_hinweis') is not None, (k, r[k]))
        ok(not r[KJ]['schreibbar'], 'je_lerntag bleibt gesperrt')
        res = seite(pg, KJ, 2, 'gesperrt'); ok(not res['ok'], res); ok(S1T.wert(pg, KJ) == 3)
        ok(S1T.wert(pg, KA) == 3 and S1T.wert(pg, KR) == 2)
        faelle = [(KA, 4, 'EINST_BEREICH'), (KA, 0, 'EINST_BEREICH'), (KA, 2.5, 'EINST_GANZZAHL'), (KA, 3.0, 'EINST_GANZZAHL'), (KA, 'x', 'EINST_TYP'), (KA, None, 'EINST_NULL_NICHT_ERLAUBT'),
                  (KA, 1, 'EINST_ABHAENGIGKEIT'), (KR, 3, None), (KR, 4, 'EINST_BEREICH'), (KR, 0, 'EINST_BEREICH'), (KA, 2, 'EINST_ABHAENGIGKEIT'),
                  (KL, 6, 'EINST_BEREICH'), (KL, 31, 'EINST_BEREICH'), (KL, 7.5, 'EINST_GANZZAHL'), (KL, 7, None), (KL, 30, None), (KL, 12, None), (MX, 2, 'EINST_BEREICH'), (MX, 7, 'EINST_BEREICH'),
                  (MX, 3, None), (MX, 6, None), (MX, 4, None)]
        for nr, (k, w, c) in enumerate(faelle):
            vor = S1T.wert(pg, k)
            res = seite(pg, k, w, f'f{nr}')
            if c is None:
                ok(res['ok'] and S1T.wert(pg, k) == w, (k, w, res))
            else:
                ok(not res['ok'] and c in S1T.code(res) and S1T.wert(pg, k) == vor, (k, w, res))
        # beide Werte in einem Aufruf (Block), alte Revision abgelehnt
        a, b = S1T.regeln(pg)[KA], S1T.regeln(pg)[KR]
        res = S1T.setzen(pg, [(KA, 2, a['revision']), (KR, 2, b['revision'])], 'np-block-ok-1', bestaetigt=True); ok(res['ok'], res)
        res = S1T.setzen(pg, [(KA, 3, a['revision'])], 'np-alt-rev-1', bestaetigt=True); ok(not res['ok'], res); ok(S1T.wert(pg, KA) == 2)
        res = S1T.setzen(pg, [(KA, 1, S1T.regeln(pg)[KA]['revision']), (KR, 1, S1T.regeln(pg)[KR]['revision'])], 'np-block-ok-2', bestaetigt=True); ok(res['ok'], res)
        ok([S1T.wert(pg, k) for k in (KA, KR, KL, MX)] == [1, 1, 12, 4])
        for k, w in ((KA, 3), (KR, 2), (KL, 7), (MX, 4)):   # Standardwerte zurück (richtig erst nach anzahl)
            ok(seite(pg, k, w, 'z' + k)['ok'])
        # Rücknahme
        revs2 = {k: rev(pg, k) for k in (KA, KR, KL)}
        g3 = gesamt(pg, False)
        o = pg.paket(rueck); ok('Katalogzeilen wie live' in o and 'Katalog 66, schreibbar 17' in o, o[-300:])
        ok(rows(pg) == '66/17' and fp3(pg) == E.FP_ALT and fpm(pg) == '-' and all(rev(pg, k) == revs2[k] for k in (KA, KR, KL)))
        ok([S1T.wert(pg, k) for k in VIER] == [3, 2, 7, 4], 'schule.regel bleibt')
        g4 = gesamt(pg)
        o = pg.paket(rueck); ok('nichts zu tun' in o and gesamt(pg) == g4)
        res = seite(pg, KA, 2, 'nach-rueck'); ok(not res['ok'], 'nach Rücknahme wieder gesperrt')
        # erneut einspielen (Revision zählt weiter, Zeile max beginnt bei 0)
        pg.paket(einsp); ok(rows(pg) == '67/21' and fp3(pg) == E.FP_NEU and all(rev(pg, k) == revs2[k] + 1 for k in (KA, KR, KL)) and rev(pg, MX) == 0)
        # Rücknahme bei fremdem Zustand: Abbruch
        pg.sql(f"update schule.regel_katalog set risiko = 'hoch' where schluessel = '{MX}';")
        g5 = gesamt(pg); o = pg.paket(rueck, 'ERROR:'); ok('RÜCKNAHME ABBRUCH – nichts geändert' in o and gesamt(pg) == g5)
        pg.sql(f"update schule.regel_katalog set risiko = 'mittel' where schluessel = '{MX}';")
        pg.sql(f"update schule.regel_katalog set min = '2'::jsonb where schluessel = '{KA}';")
        o = pg.paket(rueck, 'ERROR:'); ok('RÜCKNAHME ABBRUCH – nichts geändert' in o)
        pg.sql(f"update schule.regel_katalog set min = '1'::jsonb where schluessel = '{KA}';")
        # Reihenfolge verkehrt: NP-RUNDE (Stellvertreter) entfernt, EINST-NP bleibt: Einspielen meldet es, Rücknahme geht trotzdem
        pg.sql(OHNE_STAND_IN)
        o = pg.paket(einsp, 'ERROR:'); ok('NP-RUNDE (20270111) ist nicht eingespielt' in o and 'nichts geändert' in o)
        o = pg.paket(rueck); ok('Katalogzeilen wie live' in o and rows(pg) == '66/17')
        print('Teil 2 bestanden')
    finally:
        pg.ende()


def teil3(probe, einsp, rueck):
    """EINST-NP (Teil B) mit EINST-ERLASS und EINST-WDH2 Fassung 3 (relative Zählung; Dateien unverändert): alle erlaubten Reihenfolgen, Zweitläufe, Rücknahmen in beiden Richtungen, Wertänderungen dazwischen.
    Erlaubt: ERLASS immer zuerst und zuletzt (seine Zählung ist starr 66/17 bzw. 66/19 und lehnt ab, solange etwas anderes drin ist); WDH2 und EINST-NP B in beliebiger Reihenfolge."""
    P = {n: tuple((EEAUS / f'einst_{n}_{t}.sql').read_text(encoding='utf-8') for t in ('einspielen', 'ruecknahme', 'probe')) for n in ('erlass', 'wdh2')}
    NPB = (einsp, rueck, probe)
    pg = N.bauen(55491)
    try:
        pg.sql(STAND_IN)

        def delta(pk, erwartet_fehler=None):
            n0, m0 = map(int, rows(pg).split('/'))
            o = pg.paket(pk, erwartet_fehler) if erwartet_fehler else pg.paket(pk)
            n1, m1 = map(int, rows(pg).split('/'))
            return (n1 - n0, m1 - m0), o
        D = {'erlass': (0, 2), 'wdh2': (1, 1), 'np': (1, 4)}
        PAK = {'erlass': P['erlass'], 'wdh2': P['wdh2'], 'np': NPB}
        basis = rows(pg); g_start = gesamt(pg, False)
        for reihe, rueck_reihe in ((('erlass', 'wdh2', 'np'), 'rueck'), (('erlass', 'np', 'wdh2'), 'rueck'), (('np', 'wdh2'), 'rueck'), (('wdh2', 'np'), 'rueck'), (('erlass', 'wdh2', 'np'), 'vor'), (('wdh2', 'np'), 'vor')):
            inst = []
            for k in reihe:
                d, o = delta(PAK[k][0]); ok(d == D[k], (reihe, k, d, o[-200:])); inst.append(k)
                for kk in [x for x in inst if x != 'erlass' or len(inst) == 1]:   # Zweitläufe aller schon eingespielten (ERLASS nur direkt nach sich selbst: starre Zählung)
                    d, o = delta(PAK[kk][0]); ok(d == (0, 0) and ('schon eingespielt' in o or 'nichts' in o.lower()), (reihe, kk, d, o[-200:]))
            for k, w, n in ((MX, 5, 1), (KL, 14, 2), (KR, 1, 3), (KA, 2, 4)):
                if 'np' in reihe: ok(seite(pg, k, w, f'o{len(reihe)}{reihe[0]}{n}{rueck_reihe}')['ok'])
            if 'erlass' in reihe and len(reihe) > 1:   # ERLASS lehnt ab, solange etwas anderes drin ist (bekannte Grenze, nichts geändert)
                g = gesamt(pg); o = pg.paket(PAK['erlass'][1], 'ERROR:'); ok('nichts geändert' in o and gesamt(pg) == g, o[-200:])
            for k in (reversed(reihe) if rueck_reihe == 'rueck' else reihe if 'erlass' not in reihe else [x for x in reihe if x != 'erlass'] + ['erlass']):
                d, o = delta(PAK[k][1]); ok(d == (-D[k][0], -D[k][1]), (reihe, k, d, o[-200:]))
                d, o = delta(PAK[k][1]); ok(d == (0, 0), (reihe, k, 'zweite Rücknahme', d))
            ok(rows(pg) == basis, (reihe, rows(pg), basis))
        # Probe jedes Pakets mit allen anderen eingespielt ändert nichts
        for k in ('erlass', 'wdh2', 'np'): delta(PAK[k][0])
        g = gesamt(pg)
        for k in ('wdh2', 'np'):
            o = pg.paket(PAK[k][2], 'PROBELAUF bestanden'); ok(gesamt(pg) == g)
        for k in ('np', 'wdh2', 'erlass'): delta(PAK[k][1])
        ok(rows(pg) == basis)
        # B ohne Teil A / Teil A weg: B-Rücknahme geht trotzdem (Zeilen), B-Einspielen meldet es
        delta(NPB[0]); pg.sql("drop trigger np_werte_festhalten on schule.cockpit_besprechung_etappe; drop function schule.np_werte_festhalten();")
        o = pg.paket(NPB[0], 'ERROR:'); ok('EINST-NP Teil A' in o and 'nichts geändert' in o)
        d, o = delta(NPB[1]); ok(d == (-1, -4))
        pg.sql(OHNE_STAND_IN.replace('drop table schule.cockpit_besprechung_etappe; drop function schule.np_werte_festhalten(); ', 'drop table schule.cockpit_besprechung_etappe; '))
        ok(rows(pg) == basis)
        print('Teil 3 bestanden: ERLASS/WDH2 (Fassung 3)/EINST-NP B in allen erlaubten Reihenfolgen, Zweitläufe, Rücknahmen vorwärts und rückwärts, Teil A fehlt')
    finally:
        pg.ende()


if __name__ == '__main__':
    pr, ei, rk = teil1()
    teil2(pr, ei, rk)
    teil3(pr, ei, rk)
    print(f'OK – {ZAHL["n"]} Prüfungen')
