#!/usr/bin/env python3
"""Tests der H3-Lücken-Pakete Tranche 1 am lokalen PostgreSQL-16-Nachbau (siehe h3_luecken_t1_nachbau.py).
Voraussetzung: laufender Server (PGHOST/PGPORT/PGUSER), Vorlage-Datenbank h3_tpl mit dem Nachbau. Aufruf: python3 -I tools/tests/h3_luecken_t1_test.py
Jeder Fall läuft in einer frischen Kopie (createdb -T h3_tpl). Fingerabdruck = md5 je Tabelle über alle Zeilen (Reihenfolge egal).
"""
import os, re, subprocess, sys, json
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
AUS = W / 'tools/tests/aus'
PG = ['-h', os.environ.get('PGHOST', '/tmp'), '-p', os.environ.get('PGPORT', '54329'), '-U', os.environ.get('PGUSER', 'postgres')]
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t1 as G  # noqa: E402
N = {'ok': 0, 'bad': 0}


def sh(args, **kw): return subprocess.run(args, capture_output=True, text=True, **kw)
def psql(db, sql=None, f=None, x=None):
    a = ['psql'] + PG + ['-d', db, '-X', '-v', 'ON_ERROR_STOP=1', '-At']
    r = sh(a + (['-f', str(f)] if f else ['-c', sql]))
    return (r.stdout + r.stderr).strip()
def datei(name, ersetze=None):
    s = (AUS / name).read_text(encoding='utf-8')
    if ersetze:
        for a, b in ersetze: s = s.replace(a, b)
        p = Path('/tmp') / ('h3x_' + name); p.write_text(s, encoding='utf-8'); return p
    return AUS / name
def neu(db):
    sh(['dropdb'] + PG + ['--if-exists', db]); r = sh(['createdb'] + PG + ['-T', 'h3_tpl', db]); assert r.returncode == 0, r.stderr; return db
def fp(db):
    return psql(db, """select md5(string_agg(t || '=' || h, ',' order by t)) from (select c.relname t, (xpath('/row/c/text()', query_to_xml(format('select md5(coalesce(string_agg(md5(x::text), '''|''' order by md5(x::text)), '''')) c from schule.%I x', c.relname), false, true, '')))[1]::text h
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r') q""")
def fp_je(db):
    return psql(db, """select string_agg(t || '=' || left(h, 6), ' ' order by t) from (select c.relname t, (xpath('/row/c/text()', query_to_xml(format('select md5(coalesce(string_agg(md5(x::text), '''|''' order by md5(x::text)), '''')) c from schule.%I x', c.relname), false, true, '')))[1]::text h
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r') q""")
def check(name, cond, info=''):
    N['ok' if cond else 'bad'] += 1
    print(('  OK    ' if cond else '  FEHLER ') + name + (('  [' + info.replace(chr(10), ' ')[-230:] + ']') if info and not cond else ''))
    return cond
def lauf(db, *namen):
    return [psql(db, f=datei(n)) for n in namen]
def probe_ok(t): return 'PROBELAUF bestanden' in t
def eingespielt(t): return 'eingespielt' in t and 'ABBRUCH' not in t
def abbruch(t): return 'ABBRUCH' in t


def main():
    ra = '_probe.sql'; ei = '_einspielen.sql'; rk = '_ruecknahme.sql'
    pakete = ['auf_a', 'auf_b', 'etappe']
    print('== 0. Dateien'); 
    for p in pakete:
        a = (AUS / f'h3_luecken_t1_{p}_probe.sql').read_text(encoding='utf-8'); b = (AUS / f'h3_luecken_t1_{p}_einspielen.sql').read_text(encoding='utf-8')
        d = [(x, y) for x, y in zip(a.splitlines(), b.splitlines()) if x != y]
        check(f'{p}: Probe/Einspielen nur v_probe verschieden, gleich lang', len(a.splitlines()) == len(b.splitlines()) and len(d) == 1 and 'v_probe boolean' in d[0][0], str(d)[:200])
        for m in ('probe', 'einspielen', 'ruecknahme'):
            s = (AUS / f'h3_luecken_t1_{p}_{m}.sql').read_bytes()
            check(f'{p}_{m}: {len(s)} Bytes < 20000, genau eine do-Anweisung', len(s) < 20000 and s.count(b'\ndo $') + (1 if s.startswith(b'do $') else 0) == 1 and b'begin;' not in s.lower().replace(b'begin\n', b''))
    print('== 1. Probe ändert nichts (alle drei, in Reihenfolge der Abhängigkeit: Etappe-Probe nach AUFG-Einspielen)')
    db = neu('h3_t1'); v0 = fp(db)
    for p in ('auf_a', 'auf_b'):
        t = psql(db, f=datei(f'h3_luecken_t1_{p}{ra}')); check(f'{p} Probe meldet bestanden', probe_ok(t), t[:300]); check(f'{p} Probe: Datenbank unverändert', fp(db) == v0)
    t = psql(db, f=datei('h3_luecken_t1_etappe_probe.sql')); check('Etappe-Probe vor AUFG bricht ab (Aufgaben fehlen)', abbruch(t) and 'fehlen oder weichen ab' in t, t[:200]); check('  und ändert nichts', fp(db) == v0)
    print('== 2. Einspielen (A, B, Etappe) ergibt Soll')
    ta = psql(db, f=datei('h3_luecken_t1_auf_a_einspielen.sql')); tb = psql(db, f=datei('h3_luecken_t1_auf_b_einspielen.sql'))
    check('AUFG-A eingespielt', eingespielt(ta), ta[:300]); check('AUFG-B eingespielt', eingespielt(tb), tb[:300])
    v_auf = fp(db)
    t = psql(db, f=datei('h3_luecken_t1_etappe_probe.sql')); check('Etappe-Probe nach AUFG bestanden', probe_ok(t), t[:400]); check('  Probe ändert nichts', fp(db) == v_auf)
    te = psql(db, f=datei('h3_luecken_t1_etappe_einspielen.sql')); check('Etappe eingespielt', eingespielt(te), te[:400]); print('   ', te[-330:].replace('\n', ' '))
    v_neu = fp(db)
    rows, et = G.daten(); alt = G.inhalt_alt(); neu_i = G.inhalt_neu(alt, et)
    check('Soll: md5 Inhalt = Python-Sollwert', psql(db, "select md5(inhalt::text) from schule.einheit where id = 9") == G.md5(G.jb(neu_i)))
    check('Soll: 34 Aufgaben aufteilen, 22 uebung / 2 bonus / 1 test / 3 korrektur / 6 sicherung', psql(db, "select string_agg(pool || ':' || n, ' ' order by pool) from (select pool, count(*) n from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' group by 1) q") == 'bonus:2 korrektur:3 sicherung:6 test:1 uebung:22')
    check('Soll: Übung Stufe 1/2/3 = 4/9/9', psql(db, "select string_agg(stufe || ':' || n, ' ' order by stufe) from (select stufe, count(*) n from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and pool = 'uebung' group by 1) q") == '1:4 2:9 3:9')
    check('Soll: Stadt Oldenburg Platz 9, Hamburg 10 ... Nürnberg 15', psql(db, "select string_agg(reihenfolge || lernziel, ' ' order by reihenfolge) from schule.reise_stadt where land_id = 6") .startswith('1bruchteil_von') and psql(db, "select lernziel from schule.reise_stadt where reihenfolge = 9 and land_id = 6") == 'aufteilen' and psql(db, "select lernziel from schule.reise_stadt where reihenfolge = 15") == 'verstehen')
    check('Soll: Kann-Satz da', psql(db, "select kann from schule.etappe_text where thema_id = 21 and lernziel = 'aufteilen'") == G.KANN)
    check('Soll: Einheit 9 weiter freigegeben, version 1', psql(db, "select status || version from schule.einheit where id = 9") == 'freigegeben1')
    check('Soll: Plätze wie Entwurf (37..387, keine Kollision mit −52000/−53000)', psql(db, "select min(reihenfolge) || ':' || max(reihenfolge) from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen'") == '37:387')
    # bestehende Karten-Stände und Kinderdaten unberührt
    kinder = lambda d: psql(d, "select md5(string_agg(t, '|' order by t)) from (select 'k' || x::text t from schule.karte_stand x union all select 'l' || x::text from schule.lernziel_stand x union all select 'v' || x::text from schule.versuch x union all select 'r' || x::text from schule.route x) q")
    check('Karten-/Lernziel-Stände, Versuche, Routen der Kinder unberührt', kinder(db) == kinder(neu('h3_t1b')))
    print('== 3. Zweitlauf ändert nichts')
    for p in pakete:
        t = psql(db, f=datei(f'h3_luecken_t1_{p}_einspielen.sql')); check(f'{p}: zweiter Einspiel-Lauf: schreibt nichts', 'ABBRUCH' not in t and fp(db) == v_neu, t[:300])
        t = psql(db, f=datei(f'h3_luecken_t1_{p}_probe.sql')); check(f'{p}: Probe im Endzustand bestanden', probe_ok(t) and '"zustand_vorher": "neu"' in t, t[:300])
    print('== 4. Rücknahme stellt den Vorzustand md5-gleich her')
    tr = [psql(db, f=datei(f'h3_luecken_t1_{p}_ruecknahme.sql')) for p in ('etappe', 'auf_b', 'auf_a')]
    for p, t in zip(('etappe', 'auf_b', 'auf_a'), tr): check(f'{p}: Rücknahme fertig', 'Rücknahme fertig' in t and 'ABBRUCH' not in t, t[:300])
    base = fp(neu('h3_t1c'))
    check('Gesamtzustand nach Rücknahme = Ausgangszustand (md5 je Tabelle, alle 24 Tabellen)', fp(db) == base, fp_je(db)[:200])
    check('Einheit 9 inhalt md5 = Vorzustand 2a405ba7…', psql(db, "select md5(inhalt::text) from schule.einheit where id = 9") == G.M_ALT)
    for p in ('etappe', 'auf_b', 'auf_a'):
        t = psql(db, f=datei(f'h3_luecken_t1_{p}_ruecknahme.sql')); check(f'{p}: Rücknahme-Zweitlauf ändert nichts', 'schon zurückgenommen' in t or 'Rücknahme fertig' in t and '"zustand_vorher": "alt"' in t, t[:300]); 
    check('  Gesamtzustand weiter = Ausgangszustand', fp(db) == base)
    t = psql(db, f=datei('h3_luecken_t1_etappe_probe.sql')); check('Wiedereinspielen nach Rücknahme: Etappe-Probe bricht ab (Aufgaben fehlen), ändert nichts', abbruch(t) and fp(db) == base)
    # Wiedereinspielen identisch (Plätze/Inhalt)
    lauf(db, 'h3_luecken_t1_auf_a_einspielen.sql', 'h3_luecken_t1_auf_b_einspielen.sql', 'h3_luecken_t1_etappe_einspielen.sql')
    nid = lambda d: psql(d, "select md5(string_agg(x::text, '|' order by reihenfolge, pool)) from (select (to_jsonb(a) - 'id')::text x, reihenfolge, pool from schule.aufgabe a where einheit_id = 9 and variante_gruppe = 'aufteilen') q") + psql(d, "select md5(inhalt::text) from schule.einheit where id = 9")
    print('== 5. Reihenfolge: B vor A gibt dasselbe (ohne id); Etappe vor Aufgaben bricht ab')
    d2 = neu('h3_t2'); lauf(d2, 'h3_luecken_t1_auf_b_einspielen.sql', 'h3_luecken_t1_auf_a_einspielen.sql'); t = psql(d2, f=datei('h3_luecken_t1_etappe_einspielen.sql'))
    check('B, A, Etappe eingespielt', eingespielt(t), t[:200])
    ohne_id = lambda d: psql(d, "select md5(string_agg((to_jsonb(a) - 'id')::text, '|' order by reihenfolge, pool, stufe)) from schule.aufgabe a where einheit_id = 9 and variante_gruppe = 'aufteilen'")
    check('Aufgaben (ohne id) gleich wie bei A, B', ohne_id(d2) == ohne_id(db))
    d3 = neu('h3_t3'); t = psql(d3, f=datei('h3_luecken_t1_etappe_einspielen.sql')); check('Etappe zuerst: Abbruch, nichts geändert', abbruch(t) and fp(d3) == fp(neu('h3_t3b')))
    print('== 6. Abbruch bei verändertem Ausgangszustand (jeweils nichts geändert)')
    def fall(titel, vorher, paket, erwartet=None, vorab=('auf_a', 'auf_b'), ersetze=None, dateiname=None):
        d = neu('h3_f'); 
        for p in vorab: lauf(d, f'h3_luecken_t1_{p}_einspielen.sql')
        if vorher: psql(d, vorher)
        v = fp(d)
        t = psql(d, f=datei(dateiname or f'h3_luecken_t1_{paket}_einspielen.sql', ersetze))
        check(f'{titel}: Abbruch' + (f' ({erwartet})' if erwartet else ''), abbruch(t) and (erwartet is None or erwartet in t), t[:260]); check('   nichts geändert', fp(d) == v)
    fall('Inhalt Einheit 9 verändert (Merke-Zeile)', "alter table schule.einheit disable trigger einheit_schutz; update schule.einheit set inhalt = jsonb_set(inhalt, '{ziel}', '\"anders\"') where id = 9; alter table schule.einheit enable trigger einheit_schutz", 'etappe', 'weder Vorzustand')
    fall('Inhalt NULL', "alter table schule.einheit disable trigger einheit_schutz; update schule.einheit set inhalt = null where id = 9; alter table schule.einheit enable trigger einheit_schutz", 'etappe', 'weder Vorzustand')
    fall('Inhalt JSON-null', "alter table schule.einheit disable trigger einheit_schutz; update schule.einheit set inhalt = 'null'::jsonb where id = 9; alter table schule.einheit enable trigger einheit_schutz", 'etappe', 'weder Vorzustand')
    fall('Feld quellen fehlt (Datei-Stand statt Datenbank-Stand)', "alter table schule.einheit disable trigger einheit_schutz; update schule.einheit set inhalt = inhalt #- '{quellen,aufgaben}' where id = 9; alter table schule.einheit enable trigger einheit_schutz", 'etappe', 'weder Vorzustand')
    fall('eine Aufgabe des Pakets verändert (Lösung)', "alter table schule.aufgabe disable trigger aufgabe_schutz; update schule.aufgabe set loesung = '{\"wert\": 1}' where einheit_id = 9 and reihenfolge = 380; alter table schule.aufgabe enable trigger aufgabe_schutz", 'etappe', 'fehlen oder weichen ab')
    fall('eine Aufgabe des Pakets fehlt', "alter table schule.aufgabe disable trigger aufgabe_schutz; delete from schule.aufgabe where einheit_id = 9 and reihenfolge = 387; alter table schule.aufgabe enable trigger aufgabe_schutz", 'etappe', 'fehlen oder weichen ab')
    fall('GeoNames-Nr. schon vergeben', "update schule.reise_stadt set geonames_id = 2858732 where id = 53", 'etappe', 'schon vergeben')
    fall('Kann-Satz schon da (Inhalt alt)', "insert into schule.etappe_text values (21, 'aufteilen', 'x', now())", 'etappe', 'schon vergeben')
    fall('zweite Einheit im Thema (ID-Menge)', "insert into schule.einheit values (99, 21, 47, 2, 'entwurf', 1, '{}', 'x', null, null, null, null, now())", 'etappe', 'nicht genau die Einheit 9')
    fall('AUFG-A: Aufgabe mit Lernziel aufteilen, anderer Inhalt, schon da', "insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (9, 21, 'aufteilen', 'uebung', 1, 'aufteilen', 'zahl', '{\"text\": \"x\"}', '{\"wert\": 1}', 5, 'uebung')", 'auf_a', 'erwartet 0 oder', vorab=())
    fall('AUFG-A: unbekannter zusätzlicher Trigger', "create function schule.zzz() returns trigger language plpgsql as $$ begin return new; end $$; create trigger zzz after insert on schule.aufgabe for each row execute function schule.zzz()", 'auf_a', 'Trigger', vorab=())
    fall('AUFG-A: Etappe steht schon im Inhalt, aber keine Aufgaben', "alter table schule.einheit disable trigger einheit_schutz; update schule.einheit set inhalt = jsonb_set(inhalt, '{etappen}', inhalt->'etappen' || '[{\"lernziel\": \"aufteilen\"}]') where id = 9; alter table schule.einheit enable trigger einheit_schutz", 'auf_a', 'falsche Reihenfolge', vorab=())
    fall('Rücknahme AUFG-A mit Versuch an einer Aufgabe: gesperrt', "insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 3, id, true, now() from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and pool = 'uebung' limit 1", 'auf_a', 'Rücknahme gesperrt', vorab=('auf_a', 'auf_b'), dateiname='h3_luecken_t1_auf_a_ruecknahme.sql')
    fall('Rücknahme AUFG-A solange die Etappe im Inhalt steht', None, 'auf_a', 'erst Rücknahme H3-T1-ETAPPE', vorab=('auf_a', 'auf_b', 'etappe'), dateiname='h3_luecken_t1_auf_a_ruecknahme.sql')
    fall('Rücknahme ETAPPE: Kind hat Karten-Stand der Etappe', "insert into schule.karte_stand values (3, 9, 'aufteilen', 1, 1, 0, false)", 'etappe', 'Kinderdaten', vorab=('auf_a', 'auf_b', 'etappe'), dateiname='h3_luecken_t1_etappe_ruecknahme.sql')
    fall('Rücknahme ETAPPE: Inhalt zwischenzeitlich geändert', "alter table schule.einheit disable trigger einheit_schutz; update schule.einheit set inhalt = jsonb_set(inhalt, '{ziel}', '\"anders\"') where id = 9; alter table schule.einheit enable trigger einheit_schutz", 'etappe', 'weder Vorzustand', vorab=('auf_a', 'auf_b', 'etappe'), dateiname='h3_luecken_t1_etappe_ruecknahme.sql')
    print('== 6b. Einheit im Status geprueft läuft ohne Statuswechsel')
    d = neu('h3_g'); psql(d, "alter table schule.einheit disable trigger einheit_schutz; update schule.einheit set status = 'geprueft' where id = 9; alter table schule.einheit enable trigger einheit_schutz"); lauf(d, 'h3_luecken_t1_auf_a_einspielen.sql', 'h3_luecken_t1_auf_b_einspielen.sql'); t = psql(d, f=datei('h3_luecken_t1_etappe_einspielen.sql'))
    check('Status geprueft: Etappe eingespielt, Status bleibt geprueft', eingespielt(t) and psql(d, "select status from schule.einheit where id = 9") == 'geprueft', t[:200])
    print('== 7. Negativtest: Nebenwirkungs-Trigger löscht in fremder Tabelle (Paket-Konstante für den Trigger-md5 angepasst, damit der Fingerabdruck allein greift)')
    for tabelle, trig_tab, paket, vorab in (('aufgabe_fehlbild', 'aufgabe', 'auf_a', ()), ('aufgabe_regel', 'aufgabe', 'auf_b', ()), ('aufgabe', 'einheit', 'etappe', ('auf_a', 'auf_b')), ('versuch', 'einheit', 'etappe', ('auf_a', 'auf_b'))):
        d = neu('h3_n'); psql(d, "alter table schule.einheit disable trigger einheit_schutz; update schule.einheit set status = 'entwurf' where id = 20; alter table schule.einheit enable trigger einheit_schutz")
        for p in vorab: lauf(d, f'h3_luecken_t1_{p}_einspielen.sql')
        ev = 'insert' if trig_tab == 'aufgabe' else 'update'
        psql(d, f"create function schule.zzz() returns trigger language plpgsql as $$ begin delete from schule.{tabelle} where ctid = (select ctid from schule.{tabelle} {'where einheit_id = 20' if tabelle == 'aufgabe' else ''} limit 1); return new; end $$; create trigger zzz after {ev} on schule.{trig_tab} for each row execute function schule.zzz()")
        md5n = psql(d, "select md5(string_agg(c.relname || '.' || pg_get_triggerdef(t.oid), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel')")
        v = fp(d)
        for modus in ('einspielen', 'probe'):
            t = psql(d, f=datei(f'h3_luecken_t1_{paket}_{modus}.sql', [(G.TRG_MD5, md5n)]))
            check(f'Löschung in {tabelle} (Trigger auf {trig_tab}) im {paket}-{modus}: Abbruch mit Fingerabdruck-Befund', abbruch(t) and ('Fingerabdruck' in t or 'Schreibprüfung' in t), t[:260]); check('   alles zurückgerollt', fp(d) == v)
    print('== 8. Lesepfad der App (Nachbildung): neue Etappe in inhalt, kann, Übungen, Stand, Karte')
    d = neu('h3_l'); lauf(d, 'h3_luecken_t1_auf_a_einspielen.sql', 'h3_luecken_t1_auf_b_einspielen.sql', 'h3_luecken_t1_etappe_einspielen.sql')
    print(psql(d, f=W / 'tools/tests/h3_luecken_t1_lesen.sql'))
    print(f"\nErgebnis: {N['ok']} OK, {N['bad']} FEHLER"); sys.exit(1 if N['bad'] else 0)

main()
