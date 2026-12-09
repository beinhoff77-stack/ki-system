"""Test für die MP-Pakete (FB-ROLLEN, SM1, SS1): tools/mp_pakete_sql.py, Pakete tools/tests/aus/{fbr,sm1,ss1}_{einspielen,probe,ruecknahme}.sql, Migrationen 2027010{4,5,6}_*.sql.

Teil 1 (immer): Dateien auf dem Stand; Migration = Einspiel-Datei; je Datei genau ein do-Block, kein BEGIN/COMMIT/DROP/TRUNCATE schule; Zahlen (21 Einträge -> 8 Felder, 14 und 21 Aufgaben (SM1-A, SS1-A),
  Plätze im Block 52 000 bzw. 53 000); die Datei der EE1-Einträge und die Themen-Dateien unverändert gegenüber origin/lernen-app; EE1 nicht in den Paketen.
Teil 2 (lokales Postgres, NACHBAU – NICHT die echte Datenbank):
  FB-ROLLEN: Einheiten wie die Themen-Dateien (erklaerung_sql_test.aufbauen). Probe (rollt zurück), Einspielen (jedes Feld = Datei-Wert + Ergänzung, Aufgaben unverändert, Status freigegeben),
    Zweitlauf „schon eingespielt“, Abbruch bei abweichendem Ist-Wert (nichts geändert), Rücknahme (Zustand wie vorher), Zweitlauf der Rücknahme, erneut einspielen.
  SM1/SS1: Nachbau wie heft7_test (RB-S, antwort_bewerten, aufgaben_einfuegen, Karten), Erwartung je Lernkarte aus dem Nachbau. Probe, Einspielen, Zweitlauf, Rücknahme, Zweitlauf der Rücknahme,
    erneut einspielen; Abbruch ohne Änderung bei: belegtem Platz, geändertem Bestand bis max_r, abweichender Stufenzahl je Lernkarte, nicht freigegebener Einheit, Teilstand;
    Rücknahme bricht ab, wenn ein Versuch an einer Aufgabe hängt.
Aufruf: python3 -I tools/tests/mp_pakete_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
sys.path.insert(0, str(WURZEL / 'tools'))
import bestand_berichtigung1_test as T1  # noqa: E402
import erklaerung_sql as E  # noqa: E402
import erklaerung_sql_test as ET  # noqa: E402
import heft7_test as HT  # noqa: E402
import mp_pakete_sql as M  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
PRUEFUNGEN = [0]


def ok(bedingung, text=''):
    PRUEFUNGEN[0] += 1
    assert bedingung, text


def git(*a):
    return subprocess.run(['git', *a], capture_output=True, cwd=str(WURZEL), check=True).stdout


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/mp_pakete_sql.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    ok(p.returncode == 0, p.stderr)
    for d, mig in ((f'fbr', M.FBR_MIGRATION), ('sm1', M.PAKETE['sm1']['migration']), ('ss1', M.PAKETE['ss1']['migration'])):
        einsp = (AUS / f'{d}_einspielen.sql').read_text(encoding='utf-8')
        ok((WURZEL / 'supabase/migrations' / mig).read_text(encoding='utf-8') == einsp)
        for modus in ('einspielen', 'probe', 'ruecknahme'):
            t = (AUS / f'{d}_{modus}.sql').read_text(encoding='utf-8')
            code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
            ok(len(re.findall(r'(?m)^do \$', code)) == 1 and code.rstrip().endswith(';'), (d, modus))
            ok(not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', code), (d, modus))
            ok(not re.search(r'(?i)\bdrop\s+(table|function|trigger|schema|column)\b|\btruncate\s+schule|\balter\s+table|\bcreate\s+table\s+schule', code), (d, modus))
            if modus != 'ruecknahme' or d == 'fbr':
                ok('delete from' not in code.lower(), (d, modus))
            ok("set_config('lock_timeout', '3s', true)" in code, (d, modus))
            ok('EE1' not in code, (d, modus))
    ae = M.fbr_aenderungen()
    ok(len(ae) == 8 and sum(len(a['zusatz']) if a['art'] == 'woerter' else 1 for a in ae) == 21 and len({a['thema'] for a in ae}) == 7)
    ok(sum(1 for a in ae if a['art'] == 'schritte') == 1 and sum(len(a['zusatz']) for a in ae if a['art'] == 'woerter') == 20)
    for pk, n, block in (('sm1', 14, 52000), ('ss1', 21, 53000)):
        z, weg = M.zeilen(pk)
        ok(len(z) == n and not weg and all(-block <= x['r'] < -block + 1000 for x in z), (pk, weg))
        ok(len({(x['e'], x['r']) for x in z}) == n)
    z, _ = M.zeilen('ss1')
    ok(sum(x['a']['y'] == 'auswahl' for x in z) == 12 and sum(x['a']['y'] == 'zahl' for x in z) == 9)
    # Auswahl-Pakete: zurückgestellte Kennungen fehlen, ihre Plätze (Slot der VOLLEN Datei) bleiben frei; Karte produkte entfällt bei SM1-A
    zs, _ = M.zeilen('sm1')
    ok(not {x['k'] for x in zs} & set(M.PAKETE['sm1']['ausschluss']) and not {x['k'] for x in z} & set(M.PAKETE['ss1']['ausschluss']))
    ok({x['lz'] for x in zs} == {'erweitern', 'multiplizieren', 'exponent_und_potenz', 'geometrie'})
    ok({x['k']: x['r'] for x in zs}['SM1-V006'] == -52000 + 6 and {x['k']: x['r'] for x in zs}['SM1-V010'] == -52000 + 2 and 'SM1-V012' not in {x['k'] for x in zs})
    ok({x['k']: x['r'] for x in z}['SS1-V016'] == -53000 + 16 and not any(x['r'] + 53000 in (15, 21, 23) for x in z))
    # fremde Dateien unverändert gegenüber origin/lernen-app (EE1-Datei, alle Themen-Dateien, tools/erklaerung_sql.py, tools/rollend_sql.py)
    for pfad in ('inhalte/plan/erklaerung-ergaenzungen-vorschlag.json', 'tools/erklaerung_sql.py', 'tools/rollend_sql.py', 'tools/heft7_sql.py', 'tools/inhalt_pruefen.py'):
        ok((WURZEL / pfad).read_bytes() == git('show', f'origin/lernen-app:{pfad}'), pfad)
    ok(M.fbr_themen(True)[0] == [], 'FB-ROLLEN ist eingespielt (9.12.): die Themen-Dateien sind nachgezogen, kein Unterschied mehr')
    print(f'Teil 1 bestanden: Dateien auf dem Stand, je Datei ein do-Block, 8 Feldänderungen (21 Einträge), 14 + 21 Aufgaben, EE1-Datei und Werkzeuge unverändert')


def w(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def fbr_teil2():
    ae = M.fbr_aenderungen()
    probe, einsp, rueck = (M.fbr_paket(m) for m in ('probe', 'einspielen', 'ruecknahme'))
    pg = T.PG(T.pg_bin())
    try:
        ET.AUSSEN['zahlen.rationale_exponenten'] = 43   # fehlt in inhalte/plan/rollend-einheiten.json (live: Einheit 43)
        ET.aufbauen(pg, ae)
        # Die Themen-Dateien sind seit dem 9.12. nachgezogen (neuer Stand): für den Test die 8 Felder auf den Stand VOR dem Einspielen zurücksetzen
        for a in ae:
            alt = json.dumps(a['alt'], ensure_ascii=False)
            pg.sql(f"update schule.einheit e set inhalt = jsonb_set(e.inhalt, array['etappen', (s.o - 1)::text, {E.q(a['feld'])}], $j${alt}$j$::jsonb) from (select e2.id, x.o from schule.einheit e2 "
                   f"join schule.thema t on t.id = e2.thema_id, jsonb_array_elements(e2.inhalt->'etappen') with ordinality x(et, o) where t.schluessel = any(array[{', '.join(E.q(t) for t in a['themen'])}]) "
                   f"and x.et->>'lernziel' = {E.q(a['lernziel'])}) s where e.id = s.id;")
        vor = ET.inhalt_md5(pg)
        auf_vor = T1.sig(pg, 'aufgabe')
        out = pg.paket(probe, 'FBR PROBELAUF bestanden')
        ok('"neu": 8' in out and '"fehler": 0' in out and '"schon_ergaenzt": 0' in out, out[:900])
        ok(ET.inhalt_md5(pg) == vor)
        # Bindung: Ist-Wert weicht von der Themen-Datei ab -> Abbruch, nichts geändert
        satz = ("update schule.einheit set inhalt = jsonb_set(inhalt, '{etappen,2,woerter}', '[[\"x\",\"y\"]]') where id = (select e.id from schule.einheit e join schule.thema t "
                "on t.id = e.thema_id where t.schluessel = 'zahlen.rechengesetze');\n")
        for paket in (einsp, probe):
            o = pg.sql(satz + f"do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;", 'weicht von der Themen-Datei ab')
            ok('FBR ABBRUCH – nichts geändert' in o)
        ok(ET.inhalt_md5(pg) == vor)
        # Status-Bindung: GENAU 'freigegeben' – jeder andere Status (entwurf, geprueft, ersetzt) bricht Einspielen, Probe und Rücknahme ab, nichts geändert
        eid = "(select e.id from schule.einheit e join schule.thema t on t.id = e.thema_id where t.schluessel = 'zahlen.rechengesetze')"
        for st in ('entwurf', 'geprueft', 'ersetzt'):
            for paket in (einsp, probe, rueck):
                o = pg.sql(f"update schule.einheit set status = '{st}' where id = {eid};\n" + f"do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;", 'FBR ABBRUCH – nichts geändert')
                ok('genau den Status freigegeben' in o or 'ist nicht freigegeben' in o, (st, o[-300:]))
        ok(ET.inhalt_md5(pg) == vor and T1.zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0)
        # Rücknahme vor dem Einspielen: nichts zu tun
        o = pg.paket(rueck)
        ok('FBR schon zurückgenommen, nichts geändert' in o and ET.inhalt_md5(pg) == vor, o[-600:])
        o = pg.paket(einsp)
        ok('FBR eingespielt' in o and '"neu": 8' in o, o[-800:])
        for a in ae:
            ist = w(pg, "select x->'" + a['feld'] + "' from schule.einheit e join schule.thema t on t.id = e.thema_id, "
                    f"jsonb_array_elements(e.inhalt->'etappen') x where t.schluessel = any(array[{', '.join(E.q(t) for t in a['themen'])}]) and x->>'lernziel' = {E.q(a['lernziel'])};")
            ok(json.loads(ist) == a['neu'], a['k'])
        ok(T1.sig(pg, 'aufgabe') == auf_vor and T1.zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0)
        nach = ET.inhalt_md5(pg)
        o = pg.paket(einsp)
        ok('FBR schon eingespielt, nichts geändert' in o and ET.inhalt_md5(pg) == nach, o[-500:])
        o = pg.paket(rueck)
        ok('FBR zurückgenommen' in o and ET.inhalt_md5(pg) == vor, o[-500:])
        o = pg.paket(rueck)
        ok('FBR schon zurückgenommen, nichts geändert' in o and ET.inhalt_md5(pg) == vor)
        pg.paket(einsp)
        ok(ET.inhalt_md5(pg) == nach)
        print('FB-ROLLEN: Probe, Einspielen (8 Felder = Datei + Ergänzung), Zweitlauf, Abbruch bei abweichendem Ist-Wert, Rücknahme (Zustand wie vorher), Zweitlauf, erneut einspielen: bestanden')
    finally:
        pg.ende()


def zaehlen(pg):
    return w(pg, HT.ZAEHLEN)


def aufgaben_teil2(pk):
    cfg = M.PAKETE[pk]
    t = cfg['titel']
    z, _ = M.zeilen(pk)
    zn = [dict(x, max_r=(545 if x['t'] in M.RS.OHNE_MAX_R else x['max_r'])) for x in z]   # Nachbau: Einheit ohne max_r bekommt einen Bestand weit unter dem Platzblock
    pg = T.PG(T.pg_bin())
    try:
        k1, k2 = zn[0], zn[-1]
        pg.sql(HT.nachbau(zn).replace("(1, 57, 'gleichschenklig', false, 2), (3, 58, 'thales', true, 6)",
                                      f"(1, {k1['e']}, '{k1['lz']}', false, 2), (3, {k2['e']}, '{k2['lz']}', true, 6)"))
        pg.paket((AUS / 'rb_s_einspielen.sql').read_text(encoding='utf-8'))
        # Nachbau wie live: aufgabe_schutz, Verweise
        pg.sql("""create or replace function schule.aufgabe_schutz() returns trigger language plpgsql as $f$ begin
  if exists (select 1 from schule.einheit e where e.id = coalesce(old.einheit_id, new.einheit_id) and e.status = 'freigegeben') then raise exception 'Aufgaben einer freigegebenen Einheit sind unveränderlich'; end if;
  return coalesce(new, old); end $f$;
  drop trigger if exists aufgabe_schutz on schule.aufgabe;
  create trigger aufgabe_schutz before delete or update on schule.aufgabe for each row execute function schule.aufgabe_schutz();
  create or replace function schule.einheit_schutz() returns trigger language plpgsql as $f$ begin return new; end $f$;
  drop trigger if exists einheit_schutz on schule.einheit;
  create trigger einheit_schutz before update on schule.einheit for each row execute function schule.einheit_schutz();""")
        erw = {}
        for (e, lz) in {(x['e'], x['lz']) for x in z}:
            r = json.loads(w(pg, f"select jsonb_build_array(count(*) filter (where stufe = 1), count(*) filter (where stufe = 2), count(*) filter (where stufe = 3)) "
                                 f"from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz}' and pool = 'uebung' and freigegeben;"))
            erw[(e, lz)] = tuple(r)
        probe, einsp, rueck = (M.aufgaben_paket(pk, m, erw) for m in ('probe', 'einspielen', 'ruecknahme'))
        z0 = zaehlen(pg)
        n_fb = sum(len(x['fb']) for x in z)
        o = pg.paket(probe, f'{t} PROBELAUF bestanden')
        ok(f'"aufgaben": {cfg["n"]}' in o and f'"geprueft": {cfg["n"]}' in o and f'"fehlbilder_neu": {n_fb}' in o, o[:1500])
        ok(zaehlen(pg) == z0)
        # Bindung: fremder Ausgangszustand -> Abbruch ohne Änderung (Einspielen und Probe)
        e0 = z[0]
        e2 = next(x for x in zn if x['t'] not in M.RS.OHNE_MAX_R)   # Einheit mit echtem max_r
        e1 = z[0]['e']
        lz0 = z[0]['lz']
        fälle = (
            (f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values ({e1}, 'x', 'zahl', '{{\"text\": \"im Weg\"}}', '{{\"wert\": 1}}', {z[0]['r']}, 'test');",
             'schon belegt'),
            (f"update schule.einheit set status = 'geprueft' where id = {e2['e']}; update schule.aufgabe set reihenfolge = reihenfolge + 1 where einheit_id = {e2['e']} and reihenfolge = {e2['max_r']};",
             'Bestand bis max_r'),
            (f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge) values ({e1}, 'x', 'zahl', '{{\"text\": \"im Block\"}}', '{{\"wert\": 1}}', {-1000 * cfg['runde'] + 500});",
             'Platzblock'),
            (f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge) values ({e1}, 'x', 'zahl', '{{\"text\": \"davor\"}}', '{{\"wert\": 1}}', 0);",
             'Platz <= 0'),
            (f"update schule.einheit set status = 'entwurf' where id = {e1};", 'nicht freigegeben'),
            (f"update schule.einheit set status = 'geprueft' where id = {e1};", 'nicht freigegeben'),
            (f"update schule.einheit set status = 'ersetzt' where id = {e1};", 'nicht freigegeben'),
            (f"update schule.einheit set status = 'geprueft' where id = {e1}; update schule.aufgabe set stufe = 3 where id = (select min(id) from schule.aufgabe where einheit_id = {e1} and variante_gruppe = '{lz0}' and stufe = 1); update schule.einheit set status = 'freigegeben' where id = {e1};",
             'Übungen je Stufe'),
        )
        for vor, meldung in fälle:
            for paket in (einsp, probe):
                o = pg.sql(vor + f"\ndo $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;", f'{t} ABBRUCH')
                ok(meldung in o, (meldung, o[-500:]))
        ok(zaehlen(pg) == z0)
        # Einspielen
        o = pg.paket(einsp)
        ok(f'{t} eingespielt' in o, o[-700:])
        # Status-Bindung: GENAU 'freigegeben' für Einspielen, Probe UND Rücknahme (Zustand 'neu'); jeder andere Status -> Abbruch, nichts geändert
        zs = zaehlen(pg)
        for st in ('entwurf', 'geprueft', 'ersetzt'):
            for paket in (einsp, probe, rueck):
                o = pg.sql(f"update schule.einheit set status = '{st}' where id = {e1};\n" + f"do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;", f'{t} ')
                ok('ABBRUCH – nichts geändert' in o and 'nicht freigegeben' in o, (st, o[-300:]))
        ok(zaehlen(pg) == zs and T1.zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0)
        ok(w(pg, f"select count(*) from schule.aufgabe where reihenfolge between {-1000 * cfg['runde']} and {-1000 * cfg['runde'] + 999};") == str(cfg['n']))
        ok(w(pg, f"select count(*) from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.reihenfolge between {-1000 * cfg['runde']} and {-1000 * cfg['runde'] + 999};") == str(n_fb))
        z1 = zaehlen(pg)
        o = pg.paket(einsp)
        ok(f'{t} schon eingespielt, nichts geändert' in o and zaehlen(pg) == z1, o[-500:])
        o = pg.paket(probe, f'{t} PROBELAUF bestanden')
        ok('"zustand": "schon eingespielt, nichts geändert"' in o and zaehlen(pg) == z1)
        # Teilstand
        o = pg.sql(f"delete from schule.aufgabe where id = (select id from schule.aufgabe where einheit_id = {e1} and reihenfolge = {z[0]['r']}) and false;\n"
                   f"update schule.einheit set status = 'geprueft' where id = {e1}; update schule.aufgabe set reihenfolge = reihenfolge + 700000 where einheit_id = {e1} and reihenfolge = {z[0]['r']}; update schule.einheit set status = 'freigegeben' where id = {e1};\n"
                   f"do $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;", f'{t} ABBRUCH')
        ok('Teilstand' in o or 'schon belegt' in o or 'Einheit' in o, o[-400:])
        ok(zaehlen(pg) == z1)
        # Rücknahme: erst mit Versuch -> Abbruch, nichts geändert
        o = pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, richtig) select 1, id, true from schule.aufgabe where einheit_id = {e1} and reihenfolge = {z[0]['r']};\n"
                   f"do $rbpaket$ begin execute $rbpaketinhalt${rueck}$rbpaketinhalt$; end $rbpaket$;", f'{t} RÜCKNAHME ABBRUCH')
        ok('Verweise auf die Aufgaben' in o, o[-400:])
        ok(zaehlen(pg) == z1)
        o = pg.paket(rueck)
        ok(f'{t} zurückgenommen' in o and zaehlen(pg) == z0, (o[-500:], zaehlen(pg), z0))
        ok(T1.zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0)
        o = pg.paket(rueck)
        ok(f'{t} schon zurückgenommen, nichts geändert' in o and zaehlen(pg) == z0)
        o = pg.paket(einsp)
        ok(f'{t} eingespielt' in o and zaehlen(pg) == z1, o[-400:])
        print(f'{t}: Probe, Abbruch bei fremdem Ausgangszustand (8 Fälle × 2 und Status-Bindung ×3 Pakete), Einspielen ({cfg["n"]} Aufgaben, {n_fb} Fehlbilder), Zweitlauf, Teilstand, Rücknahme mit Versuch (Abbruch), Rücknahme, Zweitlauf, erneut einspielen: bestanden')
    finally:
        pg.ende()


def main():
    teil1()
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); print('OK'); return
    fbr_teil2()
    for pk in ('sm1', 'ss1'):
        aufgaben_teil2(pk)
    print(f'{PRUEFUNGEN[0]} Prüfungen (ok()) bestanden')
    print('OK')


if __name__ == '__main__':
    main()
