#!/usr/bin/env python3
"""Tests der H3-Lücken-Pakete Tranche 1 (15 Dateien: AUF_A, AUF_B, AUF_C, RF, ETAPPE je Probe/Einspielen/Rücknahme)
am lokalen PostgreSQL-16-Nachbau (h3_luecken_t1_nachbau.py). Voraussetzung: laufender Server (PGHOST/PGPORT/PGUSER), Vorlage-Datenbank h3_tpl.
Aufruf: python3 -I tools/tests/h3_luecken_t1_test.py
Jeder Fall läuft in einer frischen Kopie (createdb -T h3_tpl). Fingerabdruck = md5 je Tabelle über alle Zeilen (Reihenfolge egal).
Werkzeug-Härtung: fp/fp_je werfen eine Ausnahme, wenn psql nicht mit Rückgabewert 0 endet oder die Ausgabe nicht genau 32 Hexzeichen hat
(Abschnitt 1 zeigt mit einem absichtlich kaputten Aufruf, dass das auffällt). Tests über Abbrüche verlangen zusätzlich den Rückgabewert != 0 von psql.
"""
import os, re, subprocess, sys, time
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
AUS = W / 'tools/tests/aus'
PG = ['-h', os.environ.get('PGHOST', '/tmp'), '-p', os.environ.get('PGPORT', '54329'), '-U', os.environ.get('PGUSER', 'postgres')]
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t1 as G  # noqa: E402
N = {'ok': 0, 'bad': 0}
KETTE = ['auf_a', 'auf_b', 'auf_c', 'rf', 'etappe']
Z = lambda p: f'h3_luecken_t1_{p}_'


class Werkzeugfehler(Exception):
    pass


def sh(args, **kw): return subprocess.run(args, capture_output=True, text=True, **kw)


def psql_rc(db, sql=None, f=None):
    a = ['psql'] + PG + ['-d', db, '-X', '-v', 'ON_ERROR_STOP=1', '-At']
    r = sh(a + (['-f', str(f)] if f else ['-c', sql]))
    return r.returncode, (r.stdout + r.stderr).strip()


def psql(db, sql=None, f=None):
    return psql_rc(db, sql, f)[1]


def psql_ok(db, sql=None, f=None):
    """Nur für Abfragen, die gelingen müssen: Rückgabewert 0 sonst Ausnahme (Fehler sehen nie wie ein Ergebnis aus)"""
    rc, t = psql_rc(db, sql, f)
    if rc != 0: raise Werkzeugfehler(f'psql rc={rc}: {t[:200]}')
    return t


def datei(name, ersetze=None):
    s = (AUS / name).read_text(encoding='utf-8')
    if ersetze:
        for a, b in ersetze: s = s.replace(a, b)
        p = Path('/tmp') / ('h3x_' + name); p.write_text(s, encoding='utf-8'); return p
    return AUS / name


def neu(db):
    sh(['dropdb'] + PG + ['--if-exists', db]); r = sh(['createdb'] + PG + ['-T', 'h3_tpl', db])
    if r.returncode != 0: raise Werkzeugfehler(r.stderr)
    return db


FPQ = """select md5(string_agg(t || '=' || h, ',' order by t)) from (select c.relname t, (xpath('/row/c/text()', query_to_xml(format('select md5(coalesce(string_agg(md5(x::text), ''|'' order by md5(x::text)), '''')) c from schule.%I x', c.relname), false, true, '')))[1]::text h
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r') q"""
FPJ = FPQ.replace("select md5(string_agg(t || '=' || h, ',' order by t))", "select string_agg(t || '=' || left(h, 6), ' ' order by t)")


def fp(db):
    t = psql_ok(db, FPQ)
    if not re.fullmatch(r'[0-9a-f]{32}', t): raise Werkzeugfehler('fp: keine 32 Hexzeichen: ' + t[:80])
    return t


def fp_je(db):
    t = psql_ok(db, FPJ)
    if not re.fullmatch(r'([a-z_0-9]+=[0-9a-f]{6}\s?)+', t): raise Werkzeugfehler('fp_je: unerwartete Ausgabe: ' + t[:80])
    return t


def check(name, cond, info=''):
    N['ok' if cond else 'bad'] += 1
    print(('  OK    ' if cond else '  FEHLER ') + name + (('  [' + str(info).replace(chr(10), ' ')[-260:] + ']') if info and not cond else ''))
    return cond


def lauf(db, *namen):
    return [psql_rc(db, f=datei(n)) for n in namen]


def einsp(db, *pakete):
    out = []
    for p in pakete:
        rc, t = psql_rc(db, f=datei(Z(p) + 'einspielen.sql'))
        if rc != 0 or 'eingespielt' not in t: raise Werkzeugfehler(f'Einspielen {p} fehlgeschlagen: {t[:300]}')
        out.append(t)
    return out


def rueck(db, *pakete):
    out = []
    for p in pakete:
        rc, t = psql_rc(db, f=datei(Z(p) + 'ruecknahme.sql'))
        if rc != 0 or 'Rücknahme fertig' not in t: raise Werkzeugfehler(f'Rücknahme {p} fehlgeschlagen: {t[:300]}')
        out.append(t)
    return out


def probe_ok(rc, t): return rc != 0 and 'PROBELAUF bestanden' in t and 'ABBRUCH' not in t
def abbruch(rc, t): return rc != 0 and 'ABBRUCH' in t and 'PROBELAUF' not in t
def fertig(rc, t, wort='eingespielt'): return rc == 0 and wort in t and 'ABBRUCH' not in t


AUFG = "variante_gruppe = 'aufteilen'"


def main():
    print('== 0. Dateien (15)')
    for p in KETTE:
        a = (AUS / f'{Z(p)}probe.sql').read_text(encoding='utf-8'); b = (AUS / f'{Z(p)}einspielen.sql').read_text(encoding='utf-8')
        d = [(x, y) for x, y in zip(a.splitlines(), b.splitlines()) if x != y]
        check(f'{p}: Probe/Einspielen nur Zeile v_probe verschieden, gleich lang', len(a.splitlines()) == len(b.splitlines()) and len(d) == 1 and d[0][0].strip().startswith('v_probe boolean := true') and d[0][1].strip().startswith('v_probe boolean := false'), str(d)[:200])
        check(f'{p}: Probe endet in Ausnahme PROBELAUF bestanden … zurückgerollt', 'raise exception \'PROBELAUF bestanden' in a and 'zurückgerollt' in a)
        for m in ('probe', 'einspielen', 'ruecknahme'):
            s = (AUS / f'{Z(p)}{m}.sql').read_bytes()
            check(f'{p}_{m}: {len(s)} Bytes < 20000, genau eine do-Anweisung', len(s) < 20000 and len(re.findall(rb'(?m)^do \$', s)) == 1)

    print('== 1. Werkzeug-Selbsttest (ein kaputter Aufruf muss rot werden)')
    for was, f in (('fp auf nicht vorhandener Datenbank', lambda: fp('gibt_es_nicht_h3')), ('fp_je auf nicht vorhandener Datenbank', lambda: fp_je('gibt_es_nicht_h3')),
                   ('psql_ok mit Syntaxfehler', lambda: psql_ok('h3_tpl', 'selec 1'))):
        try: f(); ok = False
        except Werkzeugfehler: ok = True
        check(f'Selbsttest: {was} -> Ausnahme', ok)
    check('Selbsttest: gute Abfrage liefert 32 Hexzeichen', bool(re.fullmatch(r'[0-9a-f]{32}', fp('h3_tpl'))))
    rc, t = psql_rc('h3_tpl', 'selec 1'); check('Selbsttest: psql-Fehler hat Rückgabewert != 0 (kein stiller Erfolg)', rc != 0)
    check('Selbsttest: abbruch()/probe_ok() verlangen Rückgabewert != 0 und die Kennung', not abbruch(0, 'ABBRUCH') and not probe_ok(0, 'PROBELAUF bestanden') and abbruch(3, 'x ABBRUCH y'))

    base_db = neu('h3_base'); base = fp(base_db); lesen0 = psql_ok(base_db, f=W / 'tools/tests/h3_luecken_t1_lesen.sql')
    stat = lambda d: psql_ok(d, "select (select count(*) from schule.aufgabe where freigegeben and einheit_id = 9) || '/' || (select count(*) from schule.aufgabe where freigegeben and einheit_id = 9 and pool = 'test') || '/' || (select count(*) from schule.aufgabe where freigegeben and (variante_gruppe = 'aufteilen' or teilfaehigkeit = 'aufteilen')) || '/' || (select md5(inhalt::text) from schule.einheit where id = 9)")
    stat0 = stat(base_db)
    print('== 2. Kette: Probe ändert nichts, Reihenfolge erzwungen, Zwischenzustände liefern nichts Neues aus')
    db = neu('h3_t1'); v = fp(db)
    for i, p in enumerate(KETTE):
        for j in range(i + 1, len(KETTE)):
            for m in ('probe', 'einspielen'):
                rc, t = psql_rc(db, f=datei(f'{Z(KETTE[j])}{m}.sql'))
                check(f'Stand nach {KETTE[i - 1] if i else "nichts"}: {KETTE[j]}-{m} bricht ab (Reihenfolge) und ändert nichts', abbruch(rc, t) and fp(db) == v, t[:200])
        rc, t = psql_rc(db, f=datei(f'{Z(p)}probe.sql')); check(f'{p}: Probe bestanden, ändert nichts', probe_ok(rc, t) and fp(db) == v, t[:300])
        einsp(db, p); v = fp(db)
        check(f'{p}: eingespielt, Datenbank verändert', v != base)
        if p != 'etappe':
            check(f'nach {p}: keine neue Aufgabe sichtbar (freigegeben), Zahl sichtbarer Aufgaben/Test, md5 Inhalt wie vorher', stat(db) == stat0, stat(db))
            check(f'nach {p}: Lesepfad (Etappen, Karte, Bewertung, Flugtest) unverändert', psql_ok(db, f=W / 'tools/tests/h3_luecken_t1_lesen.sql') == lesen0)
            check(f'nach {p}: Stadt-, Kann-Satz-, Kennzeichnungs-Tabellen unverändert', psql_ok(db, "select (select count(*) from schule.reise_stadt) || ' ' || (select count(*) from schule.etappe_text where lernziel = 'aufteilen') || ' ' || (select count(*) from schule.aufgabe_nicht_schwer)") == psql_ok(base_db, "select (select count(*) from schule.reise_stadt) || ' ' || (select count(*) from schule.etappe_text where lernziel = 'aufteilen') || ' ' || (select count(*) from schule.aufgabe_nicht_schwer)"))
    v_neu = v

    print('== 3. Soll nach ETAPPE')
    rows, et = G.daten(); alt = G.inhalt_alt(); neu_i = G.inhalt_neu(alt, et)
    q = lambda s: psql_ok(db, s)
    check('Soll: md5 Inhalt = Python-Sollwert', q("select md5(inhalt::text) from schule.einheit where id = 9") == G.md5(G.jb(neu_i)))
    check('Soll: 34 Aufgaben, alle sichtbar; 22 uebung / 2 bonus / 1 test / 3 korrektur / 6 sicherung', q(f"select count(*) || ' ' || count(*) filter (where freigegeben) || ' ' || (select string_agg(pool || ':' || n, ' ' order by pool) from (select pool, count(*) n from schule.aufgabe where einheit_id = 9 and {AUFG} group by 1) z) from schule.aufgabe where einheit_id = 9 and {AUFG}") == '34 34 bonus:2 korrektur:3 sicherung:6 test:1 uebung:22')
    check('Soll: Übung Stufe 1/2/3 = 4/9/9', q(f"select string_agg(stufe || ':' || n, ' ' order by stufe) from (select stufe, count(*) n from schule.aufgabe where einheit_id = 9 and {AUFG} and pool = 'uebung' group by 1) z") == '1:4 2:9 3:9')
    check('Soll: Oldenburg Platz 9 (GeoNames 2857458, 53.14118 / 8.21467), Hamburg 10 … Nürnberg 15', q("select reihenfolge || ':' || name || ':' || geonames_id || ':' || breite || ':' || laenge from schule.reise_stadt where land_id = 6 and name = 'Oldenburg'") == '9:Oldenburg:2857458:53.14118:8.21467' and q("select count(*) || ' ' || min(reihenfolge) || ' ' || max(reihenfolge) from schule.reise_stadt where land_id = 6 and art = 'etappe'") == '15 1 15')
    check('Soll: Pflicht 13 (aufteilen genau einmal), Vertiefung unverändert (2)', q("select (select count(*) from jsonb_array_elements_text(inhalt#>'{bewertung,lernziele_pflicht}') l where l = 'aufteilen') || ' ' || jsonb_array_length(inhalt#>'{bewertung,lernziele_pflicht}') || ' ' || jsonb_array_length(inhalt#>'{bewertung,lernziele_vertiefung}') from schule.einheit where id = 9") == '1 13 2')
    check('Soll: Kann-Satz = Paketwert, Beispiel kein Paar der 34 Aufgaben', q("select kann from schule.etappe_text where thema_id = 21 and lernziel = 'aufteilen'") == G.KANN and '8 : 3' in G.KANN)
    check('Soll: Einheit 9 freigegeben, Version 1', q("select status || version from schule.einheit where id = 9") == 'freigegeben1')
    check('Soll: Flugtest-Fragen +1 (Pool test sichtbar 0 -> 1), sichtbare Aufgaben +34', stat(db).split('/')[1] == '1' and int(stat(db).split('/')[0]) == int(stat0.split('/')[0]) + 34)
    check('Soll: 3 Kennzeichnungen nicht schwer (Plätze 381, 382, 384, Schlüssel H3T1:…)', q(f"select string_agg(n.schluessel || ' ' || a.reihenfolge, '; ' order by a.reihenfolge) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.schluessel like 'H3T1:%'") == 'H3T1:bruch.brueche#381 381; H3T1:bruch.brueche#382 382; H3T1:bruch.brueche#384 384')
    check('Soll: Landung: karte_ziel 6, 2 Typen, schwere Übung nötig; mit Schalter 1 zählen 6 schwere (49, 52, 344, 345, 383, 385), mit Schalter 0 alle 9', q(f"select schule.karte_ziel(9, 'aufteilen') || ' ' || schule.karte_typen_noetig(9, 'aufteilen') || ' ' || schule.karte_schwer_noetig(9, 'aufteilen') || ' ' || (select count(*) from schule.aufgabe a where einheit_id = 9 and {AUFG} and pool = 'uebung' and stufe = 3 and schule.aufgabe_schwer_zaehlt(a))") == '6 2 true 6')
    sw = q(f"select string_agg(reihenfolge::text, ',' order by reihenfolge) from schule.aufgabe a where einheit_id = 9 and {AUFG} and pool = 'uebung' and stufe = 3 and schule.aufgabe_schwer_zaehlt(a) and typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')")
    check('Soll: mit Schalter 1 zählen mindestens 5 echte schwere Übungen (Hausregel), 381/382/384 nicht', len(sw.split(',')) >= 5 and not {'381', '382', '384'} & set(sw.split(',')), sw)
    print('    schwere Übungen (Platz) bei Schalter 1:', sw, '| Schalter 0:', psql_ok(db, f"update schule.regel set wert = '0' where schluessel = 'stufe3_nicht_schwer_an'; select string_agg(reihenfolge::text, ',' order by reihenfolge) from schule.aufgabe a where einheit_id = 9 and {AUFG} and pool = 'uebung' and stufe = 3 and schule.aufgabe_schwer_zaehlt(a) and typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'); update schule.regel set wert = '1' where schluessel = 'stufe3_nicht_schwer_an'").splitlines()[-2])
    check('Lesepfad nach ETAPPE: Etappe 10 aufteilen, Flugtest-Aufgabe, Pflicht', 'aufteilen' in psql_ok(db, f=W / 'tools/tests/h3_luecken_t1_lesen.sql'))
    check('Fehlbilder: 54 an 22 Übungen, Regel an allen 34', q(f"select count(*) || ' ' || count(distinct f.aufgabe_id) from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.einheit_id = 9 and a.{AUFG}") == f'{len(G.fb_daten())} 22' == '54 22' and q(f"select count(*) from schule.aufgabe_regel r join schule.aufgabe a on a.id = r.aufgabe_id where a.einheit_id = 9 and a.{AUFG} and r.regel = '{G.REGEL}'") == '34')
    erk = q("select count(*) filter (where schule.fehlbild_finden(a, schule.fehlbild_probeantwort(a, f.art, f.luecke, f.wert)) = f.nr) || '/' || count(*) || ' erkannt; ' || count(*) filter (where coalesce((schule.antwort_bewerten(a, schule.fehlbild_probeantwort(a, f.art, f.luecke, f.wert))->>'richtig')::boolean, false)) || ' als richtig gewertet' from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.einheit_id = 9 and a." + AUFG)
    check('App-Funktionen: alle 54 Fehlbilder erkannt, keines als richtig gewertet', erk == '54/54 erkannt; 0 als richtig gewertet', erk)

    print('== 4. Zweitlauf im Endzustand ändert nichts; Probe im Endzustand')
    for p in KETTE:
        rc, t = psql_rc(db, f=datei(f'{Z(p)}einspielen.sql')); check(f'{p}: zweiter Einspiel-Lauf: kein Abbruch, schreibt nichts', rc == 0 and 'ABBRUCH' not in t and fp(db) == v_neu, t[:300])
        rc, t = psql_rc(db, f=datei(f'{Z(p)}probe.sql')); check(f'{p}: Probe im Endzustand bestanden', probe_ok(rc, t) and fp(db) == v_neu, t[:300])

    print('== 5. Rücknahme-Kette (umgekehrt): erst unsichtbar, dann abbauen; Endzustand md5-gleich')
    d = neu('h3_r')
    einsp(d, *KETTE); v_full = fp(d)
    for p in KETTE[:-1]:
        rc, t = psql_rc(d, f=datei(f'{Z(p)}ruecknahme.sql')); check(f'{p}-Rücknahme vor ETAPPE-Rücknahme bricht ab, ändert nichts', abbruch(rc, t) and fp(d) == v_full, t[:200])
    rueck(d, 'etappe')
    check('nach ETAPPE-Rücknahme: nichts Neues sichtbar, Inhalt = Vorzustand, Lesepfad wie vorher', stat(d) == stat0 and psql_ok(d, f=W / 'tools/tests/h3_luecken_t1_lesen.sql') == lesen0, stat(d))
    check('nach ETAPPE-Rücknahme: 34 Aufgaben unsichtbar, Regel/Fehlbilder da, Stadt/Kann/Kennzeichnung weg', psql_ok(d, "select count(*) from schule.aufgabe where variante_gruppe = 'aufteilen' and not freigegeben and einheit_id = 9") == '34' and psql_ok(d, "select (select count(*) from schule.aufgabe_nicht_schwer where schluessel like 'H3T1:%')::text || (select count(*) from schule.etappe_text where lernziel = 'aufteilen')::text || (select count(*) from schule.reise_stadt where name = 'Oldenburg')::text") == '000')
    rueck(d, 'rf', 'auf_c', 'auf_b', 'auf_a')
    check('Gesamtzustand nach Rücknahme = Ausgangszustand (md5 je Tabelle, alle Tabellen)', fp(d) == base, fp_je(d)[:200])
    check('Einheit 9 inhalt md5 = Vorzustand', psql_ok(d, "select md5(inhalt::text) from schule.einheit where id = 9") == G.M_ALT)
    for p in reversed(KETTE):
        rc, t = psql_rc(d, f=datei(f'{Z(p)}ruecknahme.sql')); check(f'{p}: Rücknahme-Zweitlauf ändert nichts', rc == 0 and 'ABBRUCH' not in t and fp(d) == base, t[:300])
    einsp(d, *KETTE)
    ohne_id = lambda x: psql_ok(x, "select md5(string_agg((to_jsonb(a) - 'id')::text, '|' order by reihenfolge, pool, stufe)) from schule.aufgabe a where einheit_id = 9 and variante_gruppe = 'aufteilen'")
    check('Wiedereinspielen nach Rücknahme: Aufgaben (ohne id) identisch, Inhalt gleich', ohne_id(d) == ohne_id(db) and psql_ok(d, "select md5(inhalt::text) from schule.einheit where id = 9") == G.md5(G.jb(neu_i)))
    ids1 = psql_ok(db, "select min(id) || '-' || max(id) from schule.aufgabe where variante_gruppe = 'aufteilen'"); ids2 = psql_ok(d, "select min(id) || '-' || max(id) from schule.aufgabe where variante_gruppe = 'aufteilen'")
    check('Sequenzen: Wiedereinspielen nach Rücknahme vergibt andere (spätere) IDs, die Pakete brauchen keine festen IDs', ids1 != ids2)
    print('    IDs erster Lauf', ids1, '/ nach Rücknahme und Wiedereinspielen', ids2)

    print('== 6. Abbruchfälle (jeweils: Abbruch mit Rückgabewert != 0 und nichts geändert)')
    def fall(titel, vorher, paket, erwartet=None, vorab=('auf_a', 'auf_b', 'auf_c'), ersetze=None, name=None, modus='einspielen', nachher=None):
        x = neu('h3_f'); einsp(x, *vorab)
        if vorher:
            rc0, t0 = psql_rc(x, vorher)
            if rc0 != 0: raise Werkzeugfehler(f'{titel}: Vorbereitung schlug fehl: {t0[:200]}')
        v = fp(x)
        rc, t = psql_rc(x, f=datei(name or f'{Z(paket)}{modus}.sql', ersetze))
        check(f'{titel}: Abbruch' + (f' ({erwartet})' if erwartet else ''), abbruch(rc, t) and (erwartet is None or erwartet in t), t[:260])
        check('   nichts geändert', fp(x) == v)
        if nachher: check('   ' + nachher[0], psql_ok(x, nachher[1]) == nachher[2], psql_ok(x, nachher[1]))
        return x
    TRGOFF = lambda tab, trg, sql: f"alter table schule.{tab} disable trigger {trg}; {sql}; alter table schule.{tab} enable trigger {trg}"
    EH = lambda sql: TRGOFF('einheit', 'einheit_schutz', sql)
    AU = lambda sql: TRGOFF('aufgabe', 'aufgabe_schutz', sql)
    full = ('auf_a', 'auf_b', 'auf_c', 'rf', 'etappe')
    print('  -- Einheit/Inhalt')
    fall('Inhalt Einheit 9 verändert', EH("update schule.einheit set inhalt = jsonb_set(inhalt, '{ziel}', '\"anders\"') where id = 9"), 'etappe', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('Inhalt NULL', EH("update schule.einheit set inhalt = null where id = 9"), 'etappe', 'weder Vorzustand', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('Inhalt JSON-null', EH("update schule.einheit set inhalt = 'null'::jsonb where id = 9"), 'etappe', 'weder Vorzustand', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('Feld quellen.aufgaben fehlt (Datei-Stand statt Datenbank-Stand)', EH("update schule.einheit set inhalt = inhalt #- '{quellen,aufgaben}' where id = 9"), 'etappe', 'weder Vorzustand', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('Status geprueft statt freigegeben (Eintrittszustand gebunden)', EH("update schule.einheit set status = 'geprueft' where id = 9"), 'auf_a', 'nicht freigegeben/Version 1', vorab=())
    fall('Version 2 statt 1', EH("update schule.einheit set version = 2 where id = 9"), 'auf_a', 'nicht freigegeben/Version 1', vorab=())
    x = neu('h3_f'); einsp(x, 'auf_a', 'auf_b', 'auf_c', 'rf'); psql_ok(x, EH("update schule.einheit set erstellt_von = 'x' where id = 9")); einsp(x, 'etappe')
    check('Einheitszeile: nur inhalt wird geändert, andere Spalten (erstellt_von, status, version) bleiben', psql_ok(x, "select erstellt_von || status || version from schule.einheit where id = 9") == 'xfreigegeben1')
    fall('zweite Einheit im Thema (ID-Menge)', "insert into schule.einheit values (99, 21, 47, 2, 'entwurf', 1, '{}', 'x', null, null, null, null, now())", 'auf_a', 'nicht nur Einheit 9', vorab=())
    print('  -- Aufgaben: ganzer Satz gebunden (Platz, Stufe, Typ, zaehlt, Pool, Metadaten, Lösungen)')
    for pk, vb in (('rf', ('auf_a', 'auf_b', 'auf_c')), ('etappe', ('auf_a', 'auf_b', 'auf_c', 'rf'))):
        fall(f'{pk}: Lösung einer Aufgabe verändert', AU("update schule.aufgabe set loesung = '{\"wert\": 1}' where einheit_id = 9 and reihenfolge = 380"), pk, vorab=vb)
        fall(f'{pk}: zwei Fragen vertauscht (Platz 49 und 52)', AU("update schule.aufgabe a set frage = x.f from (select id, case reihenfolge when 49 then (select frage from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 52) else (select frage from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 49) end f from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge in (49, 52)) x where a.id = x.id"), pk, vorab=vb)
        fall(f'{pk}: zaehlt geändert (Platz 380 auf nein)', AU("update schule.aufgabe set zaehlt = 'nein' where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 380"), pk, vorab=vb)
        fall(f'{pk}: Pool geändert (Platz 49 uebung -> korrektur)', AU("update schule.aufgabe set pool = 'korrektur' where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 49"), pk, vorab=vb)
        fall(f'{pk}: Stufe geändert (Platz 381)', AU("update schule.aufgabe set stufe = 2 where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 381"), pk, vorab=vb)
        fall(f'{pk}: Platz (reihenfolge) geändert', AU("update schule.aufgabe set reihenfolge = reihenfolge + 1000 where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 383"), pk, vorab=vb)
        fall(f'{pk}: Tipp (Metadaten) geändert', AU("update schule.aufgabe set tipp = 'x' where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 383"), pk, vorab=vb)
        fall(f'{pk}: zusätzliche gesperrte Aufgabe (exakte Menge)', "insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool, freigegeben) values (9, 21, 'aufteilen', 'uebung', 1, 'aufteilen', 'zahl', '{\"text\": \"x\"}', '{\"wert\": 1}', 5, 'uebung', false)", pk, vorab=vb)
        fall(f'{pk}: Aufgabe fehlt', AU("delete from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 387"), pk, vorab=vb)
        fall(f'{pk}: schon eine Aufgabe sichtbar (Zwischenzustand verletzt)', AU("update schule.aufgabe set freigegeben = true where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 49"), pk, vorab=vb)
    for p in ('auf_a', 'auf_b', 'auf_c'):
        fall(f'{p}: abweichende Aufgabe mit Lernziel aufteilen schon da', "insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (9, 21, 'aufteilen', 'uebung', 1, 'aufteilen', 'zahl', '{\"text\": \"x\"}', '{\"wert\": 1}', 5, 'uebung')", p, vorab=())
    fall('Rücknahme AUF_C: Aufgabe vorher verändert -> Abbruch', AU("update schule.aufgabe set zaehlt = 'nein' where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 380"), 'auf_c', name=Z('auf_c') + 'ruecknahme.sql', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('Rücknahme ETAPPE: ein Aufgabensatz verändert (Pool)', AU("update schule.aufgabe set pool = 'korrektur' where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 49"), 'etappe', name=Z('etappe') + 'ruecknahme.sql', vorab=full)
    print('  -- Pflichtfunktionen und Trigger (Definition, Funktionskörper, Aktivierung)')
    fall('antwort_bewerten fehlt: Etappe bricht ab', "drop function schule.antwort_bewerten(schule.aufgabe, jsonb)", 'etappe', 'Pflichtfunktion', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('antwort_bewerten fehlt: RF bricht ab', "drop function schule.antwort_bewerten(schule.aufgabe, jsonb)", 'rf', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('fehlbild_finden fehlt: Etappe bricht ab', "drop function schule.fehlbild_finden(schule.aufgabe, jsonb)", 'etappe', 'Pflichtfunktion', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('aufgabe_schwer_zaehlt fehlt (Landung): Etappe bricht ab', "drop function schule.karte_schwer_noetig(bigint, text)", 'etappe', 'Pflichtfunktion', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('Funktionskörper von aufgabe_schutz geändert (gleiche Definition des Auslösers)', "create or replace function schule.aufgabe_schutz() returns trigger language plpgsql as $b$ begin return coalesce(new, old); end $b$", 'auf_a', 'Auslöser', vorab=())
    fall('Funktionskörper regelbezug_schutz geändert: RF', "create or replace function schule.regelbezug_schutz() returns trigger language plpgsql set search_path to '' as $b$ begin return coalesce(new, old); end $b$", 'rf', 'Auslöser', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('Auslöser aufgabe_schutz abgeschaltet (tgenabled)', "alter table schule.aufgabe disable trigger aufgabe_schutz", 'auf_a', 'Auslöser', vorab=())
    fall('Auslöser einheit_schutz abgeschaltet: Etappe', "alter table schule.einheit disable trigger einheit_schutz", 'etappe', 'Auslöser', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('Auslöser lernziel_rueckfall abgeschaltet: Etappe', "alter table schule.lernziel_stand disable trigger lernziel_rueckfall", 'etappe', 'Auslöser', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('unbekannter zusätzlicher Auslöser auf aufgabe', "create function schule.zzz() returns trigger language plpgsql as $$ begin return new; end $$; create trigger zzz after insert on schule.aufgabe for each row execute function schule.zzz()", 'auf_a', 'Auslöser', vorab=())
    fall('unbekannter zusätzlicher Auslöser auf aufgabe_regel: RF', "create function schule.zzz() returns trigger language plpgsql as $$ begin return new; end $$; create trigger zzz after insert on schule.aufgabe_regel for each row execute function schule.zzz()", 'rf', 'Auslöser', vorab=('auf_a', 'auf_b', 'auf_c'))
    print('  -- RF: Teilstände')
    fall('RF: eine Regel-Zeile schon da (Teilstand)', "insert into schule.aufgabe_regel select id, 'rr.kuerzen' from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' limit 1", 'rf', 'weder leer noch wie im Paket', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('RF: ein Fehlbild schon da mit anderem Text', "insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, wert, beschreibung) select id, 1, 'zahl', '9', 'anders' from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and pool = 'uebung' limit 1", 'rf', 'weder leer noch wie im Paket', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('ETAPPE: Regel/Fehlbilder fehlen (RF nicht gelaufen)', None, 'etappe', 'Paket RF', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('ETAPPE: Fehlbildtext verändert (Hash der Fehlbilder)', TRGOFF('aufgabe_fehlbild', 'aufgabe_fehlbild_schutz', "update schule.aufgabe_fehlbild set beschreibung = 'x' where nr = 1 and aufgabe_id = (select min(id) from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and pool = 'uebung')"), 'etappe', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    print('  -- Stadt, Kann-Satz, Kennzeichnung')
    fall('GeoNames-Nr. schon vergeben', "update schule.reise_stadt set geonames_id = 2857458 where id = 53", 'etappe', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('Kann-Satz schon da (Inhalt alt)', "insert into schule.etappe_text values (21, 'aufteilen', 'x', now())", 'etappe', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('Kennzeichnung H3T1 schon da', "insert into schule.aufgabe_nicht_schwer select id, 'H3T1:bruch.brueche#381', 'x', 'x', now() from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and reihenfolge = 381", 'etappe', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    fall('die 14 Städte verändert (Koordinate)', "update schule.reise_stadt set breite = breite + 0.5 where land_id = 6 and reihenfolge = 3", 'etappe', vorab=('auf_a', 'auf_b', 'auf_c', 'rf'))
    # Zweitlauf prüft ALLE Felder der Stadt (nicht nur GeoNames-Id)
    for feld, sql in (('Koordinate Breite', "update schule.reise_stadt set breite = 53.5 where name = 'Oldenburg'"), ('Koordinate Länge', "update schule.reise_stadt set laenge = 8.5 where name = 'Oldenburg'"),
                      ('Position 9 -> 8 (vertauscht mit Bremen)', "update schule.reise_stadt set reihenfolge = reihenfolge + 100 where name = 'Oldenburg'; update schule.reise_stadt set reihenfolge = 9 where reihenfolge = 8 and land_id = 6 and name <> 'Oldenburg'; update schule.reise_stadt set reihenfolge = 8 where name = 'Oldenburg'"),
                      ('GeoNames-Name', "update schule.reise_stadt set geonames_name = 'Oldenburg (Oldb)' where name = 'Oldenburg'"), ('kuer_vorschlag', "update schule.reise_stadt set kuer_vorschlag = array['x'] where name = 'Oldenburg'")):
        x = fall(f'Etappe-Zweitlauf: Stadt fremd verändert ({feld}) bei gleicher GeoNames-Nr.', sql, 'etappe', vorab=full)
    for modus in ('probe',):
        fall('Etappe-Probe im Endzustand: Stadt Koordinate fremd verändert', "update schule.reise_stadt set breite = 53.5 where name = 'Oldenburg'", 'etappe', vorab=full, modus=modus)
    fall('ETAPPE-Rücknahme: Stadt fremd verändert -> Abbruch, Stadt wird nicht gelöscht', "update schule.reise_stadt set breite = 53.5 where name = 'Oldenburg'", 'etappe', name=Z('etappe') + 'ruecknahme.sql', vorab=full, nachher=('Oldenburg noch da', "select count(*) from schule.reise_stadt where name = 'Oldenburg'", '1'))
    fall('ETAPPE-Rücknahme: alte Zuordnung 1..14 verändert (Position 3 -> 30)', "update schule.reise_stadt set reihenfolge = 30 where land_id = 6 and reihenfolge = 3", 'etappe', name=Z('etappe') + 'ruecknahme.sql', vorab=full, nachher=('Oldenburg noch da', "select count(*) from schule.reise_stadt where name = 'Oldenburg'", '1'))
    fall('ETAPPE-Rücknahme: Kennzeichnung H3T1 fremd verändert', "update schule.aufgabe_nicht_schwer set grund = 'fremd' where schluessel like 'H3T1:%'", 'etappe', name=Z('etappe') + 'ruecknahme.sql', vorab=full)
    fall('ETAPPE-Rücknahme: Inhalt zwischenzeitlich geändert', EH("update schule.einheit set inhalt = jsonb_set(inhalt, '{ziel}', '\"anders\"') where id = 9"), 'etappe', 'Vorzustand', name=Z('etappe') + 'ruecknahme.sql', vorab=full)
    print('  -- Rücknahme: Kinderdaten, Verweise, lernziel_stand')
    ver = "insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 3, id, true, now() from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and pool = 'sicherung' limit 1"
    x = fall('ETAPPE-Rücknahme (erste der Kette): Versuch an einer Aufgabe der Kette (z. B. Sicherung) -> Abbruch VOR jeder Änderung', ver, 'etappe', 'Verweise', name=Z('etappe') + 'ruecknahme.sql', vorab=full)
    fall('AUF_A-Rücknahme: Versuch an einer Aufgabe -> gesperrt', ver.replace("'sicherung'", "'uebung'"), 'auf_a', 'Verweise', name=Z('auf_a') + 'ruecknahme.sql', vorab=('auf_a',))
    fall('ETAPPE-Rücknahme: Karten-Stand der Etappe vorhanden', "insert into schule.karte_stand values (3, 9, 'aufteilen', 1, 1, 0, false)", 'etappe', name=Z('etappe') + 'ruecknahme.sql', vorab=full)
    fall('ETAPPE-Rücknahme: Lernziel-Stand mit Fortschritt (Fehler 1)', "insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht, status, fehler_anzahl) values (3, 9, 'aufteilen', true, 'offen', 1)", 'etappe', name=Z('etappe') + 'ruecknahme.sql', vorab=full, nachher=('Zeile bleibt', "select count(*) from schule.lernziel_stand where lernziel = 'aufteilen'", '1'))
    fall('ETAPPE-Rücknahme: Lernziel-Stand Status fertig', "insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht, status) values (3, 9, 'aufteilen', true, 'geschafft')", 'etappe', name=Z('etappe') + 'ruecknahme.sql', vorab=full)
    # unberührte Zeile (so legt sie lernziele_anlegen beim Lesen an): wird von der Rücknahme entfernt, Endzustand = Ausgangszustand
    x = neu('h3_ls'); einsp(x, *full)
    psql_ok(x, "insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht) values (3, 9, 'aufteilen', true)")
    rueck(x, 'etappe', 'rf', 'auf_c', 'auf_b', 'auf_a')
    check('ETAPPE-Rücknahme: unberührte Lernziel-Stand-Zeile (durch Lesen angelegt) wird entfernt, Endzustand = Ausgangszustand', fp(x) == base, fp_je(x)[:200])
    rc, t = psql_rc(x, f=datei(Z('etappe') + 'probe.sql')); check('   danach Neu-Einspielen wieder möglich (Probe der Etappe bricht nur wegen fehlender Aufgaben ab)', abbruch(rc, t))
    print('  -- Zwischenzustände: Etappe im Inhalt, aber Aufgaben unsichtbar (und umgekehrt)')
    fall('Etappe steht im Inhalt, aber keine Aufgaben sichtbar/ vorhanden', EH("update schule.einheit set inhalt = jsonb_set(inhalt, '{etappen}', inhalt->'etappen' || '[{\"lernziel\": \"aufteilen\"}]'::jsonb) where id = 9"), 'auf_a', vorab=())
    fall('Aufgaben schon sichtbar ohne Etappe im Inhalt (AUF_C)', AU("update schule.aufgabe set freigegeben = true where einheit_id = 9 and variante_gruppe = 'aufteilen'"), 'auf_c', vorab=('auf_a', 'auf_b', 'auf_c'))

    print('== 6d. Nachbesserung 14.12.: Skala der Koordinaten, konkurrierende Zugriffe, RF-Sollbestand in der Rücknahme, schwere Übungen exakt, Kette')
    pre4 = ('auf_a', 'auf_b', 'auf_c', 'rf')
    NORM = "jsonb_build_object('breite', trim_scale(s.breite), 'laenge', trim_scale(s.laenge))"
    x = neu('h3_sk'); psql_ok(x, "alter table schule.reise_stadt alter column breite type numeric, alter column laenge type numeric; update schule.reise_stadt set breite = breite::float8::numeric, laenge = laenge::float8::numeric")
    check('Skala: Variante mit unnormiertem numeric (Köln 6.95 statt 6.95000) im Testbestand', psql_ok(x, "select (to_jsonb(s)->'laenge')::text from schule.reise_stadt s where name = 'Köln'") == '6.95')
    check('Skala: echte Skala der Datenbank (numeric(9,5)) im Nachbau (Köln 6.95000)', psql_ok(base_db, "select (to_jsonb(s)->'laenge')::text from schule.reise_stadt s where name = 'Köln'") == '6.95000')
    einsp(x, *KETTE); check('Skala: Kette läuft auch mit der Darstellung 6.95 durch', psql_ok(x, "select count(*) from schule.aufgabe where variante_gruppe = 'aufteilen' and freigegeben") == '34')
    rueck(x, *reversed(KETTE)); check('Skala: Rücknahme in beiden Darstellungen bis zum Ausgangszustand', psql_ok(x, "select md5(inhalt::text) from schule.einheit where id = 9") == G.M_ALT and psql_ok(x, "select count(*) from schule.reise_stadt where name = 'Oldenburg'") == '0')
    fall('Skala: die ALTE Prüfung (to_jsonb(s)::text ohne Normierung) bricht an der echten Skala ab (Beleg für den Blocker)', None, 'etappe', '14 Städte', vorab=pre4, ersetze=[(NORM, "'{}'::jsonb")])
    fall('Koordinate um 0.00001 abweichend (Köln): Etappe bricht ab', "update schule.reise_stadt set laenge = laenge + 0.00001 where name = 'Köln'", 'etappe', '14 Städte', vorab=pre4)
    fall('Koordinate um 0.00001 abweichend: Etappe-Probe bricht ab', "update schule.reise_stadt set breite = breite - 0.00001 where name = 'Köln'", 'etappe', '14 Städte', vorab=pre4, modus='probe')
    fall('Koordinate abweichend: Rücknahme bricht ab (Stadt nicht wie geprüft)', "update schule.reise_stadt set laenge = laenge + 0.00001 where name = 'Köln'", 'etappe', name=Z('etappe') + 'ruecknahme.sql', vorab=full)
    print('  -- Punkt 3: RF-Sollbestand vor dem Unsichtbarmachen')
    TFB = lambda sql: TRGOFF('aufgabe_fehlbild', 'aufgabe_fehlbild_schutz', sql)
    TRG_ = lambda sql: TRGOFF('aufgabe_regel', 'aufgabe_regel_schutz', sql)
    fall('Rücknahme ETAPPE: Fehlbildtext verändert -> Abbruch vor jeder Änderung', TFB("update schule.aufgabe_fehlbild set beschreibung = beschreibung || ' x' where nr = 1 and aufgabe_id = (select min(id) from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and pool = 'uebung')"), 'etappe', 'Sollbestand', name=Z('etappe') + 'ruecknahme.sql', vorab=full, nachher=('Aufgaben noch sichtbar', "select count(*) from schule.aufgabe where variante_gruppe = 'aufteilen' and freigegeben", '34'))
    fall('Rücknahme ETAPPE: eine Regelzeile fehlt -> Abbruch vor jeder Änderung', TRG_("delete from schule.aufgabe_regel where aufgabe_id = (select min(id) from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen')"), 'etappe', 'Sollbestand', name=Z('etappe') + 'ruecknahme.sql', vorab=full, nachher=('Aufgaben noch sichtbar', "select count(*) from schule.aufgabe where variante_gruppe = 'aufteilen' and freigegeben", '34'))
    fall('Rücknahme ETAPPE: ein Fehlbild zu viel -> Abbruch vor jeder Änderung', "insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, wert, beschreibung) select id, 9, 'zahl', '1', 'extra' from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and pool = 'uebung' limit 1", 'etappe', 'Sollbestand', name=Z('etappe') + 'ruecknahme.sql', vorab=full)
    x = neu('h3_ls2'); einsp(x, *KETTE)
    psql_ok(x, "insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht) values (3, 9, 'aufteilen', true), (1, 9, 'aufteilen', true)")
    t = rueck(x, 'etappe')[0]
    check('Bericht lernziel_stand_entfernt zählt die entfernten Zeilen (2), nicht den Zähler der Audit-Schleife', '"lernziel_stand_entfernt": 2' in t, t[-300:])
    print('  -- Punkt 2: konkurrierende Zugriffe bei der Rücknahme (zweite Sitzung hält Sperre / schreibt)')
    def konkurrenz(titel, sperre, erwartet='lock timeout'):
        x = neu('h3_kk'); einsp(x, *KETTE); v = fp(x)
        pb = subprocess.Popen(['psql'] + PG + ['-d', x, '-X', '-At', '-v', 'ON_ERROR_STOP=1', '-c', f"begin; {sperre}; select pg_sleep(8); commit"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        time.sleep(1.5)
        rc, t = psql_rc(x, f=datei(Z('etappe') + 'ruecknahme.sql')); pb.communicate()
        check(f'{titel}: Rücknahme wartet höchstens 3 s und bricht dann ab (Sperrzeit), nichts geändert', rc != 0 and erwartet in t and psql_ok(x, "select count(*) from schule.aufgabe where variante_gruppe = 'aufteilen' and freigegeben") == '34', t[:250])
        return x
    konkurrenz('Antwort auf eine gesperrte Aufgabe (versuch-Insert hält Schlüsselsperre)', "insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 3, id, true, now() from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'aufteilen' and pool = 'sicherung' limit 1")
    x = neu('h3_kk0'); einsp(x, *KETTE); psql_ok(x, "insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht) values (3, 9, 'aufteilen', true)")
    pb = subprocess.Popen(['psql'] + PG + ['-d', x, '-X', '-At', '-v', 'ON_ERROR_STOP=1', '-c', "begin; update schule.lernziel_stand set fehler_anzahl = 1 where lernziel = 'aufteilen'; select pg_sleep(8); commit"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    time.sleep(1.5); rc, t = psql_rc(x, f=datei(Z('etappe') + 'ruecknahme.sql')); pb.communicate()
    check('Kind schreibt Fortschritt in lernziel_stand während der Rücknahme: Sperre -> Abbruch, nichts geändert; Fortschritt bleibt', rc != 0 and 'lock timeout' in t and psql_ok(x, "select fehler_anzahl from schule.lernziel_stand where lernziel = 'aufteilen'") == '1', t[:250])
    rc, t = psql_rc(x, f=datei(Z('etappe') + 'ruecknahme.sql')); check('   danach (Fortschritt committed): Rücknahme bricht wegen Fortschritt ab', abbruch(rc, t) and 'Fortschritt' in t, t[:250])
    print('  -- Punkt 8: schwere Übungen EXAKT')
    AUSFUNK = "create or replace function schule.aufgabe_schwer_zaehlt(a schule.aufgabe) returns boolean language sql stable set search_path to '' as $b$ select true $b$"
    fall('Schalter 1, aber alle neun zählen (Funktion verändert): Etappe bricht ab', AUSFUNK, 'etappe', vorab=pre4)
    fall('Schalter 1, aber 49 zählt nicht: Etappe bricht ab', "create or replace function schule.aufgabe_schwer_zaehlt(a schule.aufgabe) returns boolean language sql stable set search_path to '' as $b$ select a.reihenfolge <> 49 $b$", 'etappe', vorab=pre4)
    x = neu('h3_sw0'); psql_ok(x, "update schule.regel set wert = '0' where schluessel = 'stufe3_nicht_schwer_an'"); einsp(x, *KETTE)
    check('Schalter 0: Etappe läuft, alle neun zählen', psql_ok(x, "select count(*) from schule.aufgabe a where einheit_id = 9 and variante_gruppe = 'aufteilen' and pool = 'uebung' and stufe = 3 and typ in ('rueckwaerts','verknuepfen','begruenden','fehler','transfer','parameter','pruefung') and schule.aufgabe_schwer_zaehlt(a)") == '9')
    fall('Schalter 0, aber nur sechs zählen (Funktion verändert): Etappe bricht ab', "update schule.regel set wert = '0' where schluessel = 'stufe3_nicht_schwer_an'; create or replace function schule.aufgabe_schwer_zaehlt(a schule.aufgabe) returns boolean language sql stable set search_path to '' as $b$ select a.reihenfolge not in (381, 382) $b$", 'etappe', vorab=pre4)
    print('  -- Punkt 4: Bericht der Aufgaben-Pakete')
    x = neu('h3_b4'); einsp(x, 'auf_a'); t = einsp(x, 'auf_a')[0]
    check('auf_a Zweitlauf vor ETAPPE meldet sichtbar=false', '"sichtbar": false' in t, t[-250:])
    einsp(x, 'auf_b', 'auf_c', 'rf', 'etappe'); t = einsp(x, 'auf_a')[0]; t2 = einsp(x, 'auf_c')[0]
    check('auf_a/auf_c Zweitlauf im aktiven Zustand melden sichtbar=true und Zustand 4', '"sichtbar": true' in t and '"sichtbar": true' in t2 and '"zustand_nachher": 4' in t, t[-250:])
    print('  -- Punkt 5: Ketten-Probe (psql, eine Transaktion, ROLLBACK)')
    x = neu('h3_kp'); v = fp(x)
    r = sh(['psql'] + PG + ['-d', x, '-X', '-f', str(AUS / 'h3_luecken_t1_kette_probe.psql')])
    check('Ketten-Probe: alle fünf Stufen in einer Transaktion, danach Datenbank unverändert', r.returncode == 0 and 'KETTEN-PROBE bestanden' in r.stdout and 'Zustand 4' in r.stderr and fp(x) == v, (r.stdout + r.stderr)[-300:])
    x = neu('h3_kp2'); psql_ok(x, "create function schule.zzz() returns trigger language plpgsql as $$ begin return new; end $$; create trigger zzz after insert on schule.aufgabe for each row execute function schule.zzz()"); v = fp(x)
    r = sh(['psql'] + PG + ['-d', x, '-X', '-f', str(AUS / 'h3_luecken_t1_kette_probe.psql')])
    check('Ketten-Probe mit fremdem Auslöser bricht in Stufe 1 ab, Datenbank unverändert', r.returncode != 0 and 'KETTEN-PROBE bestanden' not in r.stdout and fp(x) == v, (r.stdout + r.stderr)[-300:])
    x = neu('h3_kp3'); einsp(x, 'auf_a'); v = fp(x)
    r = sh(['psql'] + PG + ['-d', x, '-X', '-f', str(AUS / 'h3_luecken_t1_kette_probe.psql')])
    check('Ketten-Probe nach schon eingespielter Stufe A: Kette läuft weiter (A no-op), Datenbank unverändert', r.returncode == 0 and 'KETTEN-PROBE bestanden' in r.stdout and fp(x) == v, (r.stdout + r.stderr)[-300:])
    print('  -- Punkt 6: Statuswechsel nur für Einheit 9')
    alle = ''.join((AUS / f'{Z(p)}{m}.sql').read_text(encoding='utf-8') for p in KETTE for m in ('probe', 'einspielen', 'ruecknahme'))
    ups = re.findall(r'update schule\.einheit[^;]*;', alle)
    check(f'Alle {len(ups)} update-Anweisungen auf schule.einheit in den 15 Paketen betreffen nur id = 9', len(ups) > 0 and all('where id = 9' in u for u in ups), str([u for u in ups if 'where id = 9' not in u])[:200])
    check('Kein Paket schaltet den Status ohne Einheit-9/Version-1-Eintrittsprüfung (Bindung in VORBED, 15 Dateien)', all(("Einheit 9 nicht freigegeben/Version 1" in (AUS / f'{Z(p)}{m}.sql').read_text(encoding='utf-8')) for p in KETTE for m in ('probe', 'einspielen', 'ruecknahme')))
    print('== 7. Nebenwirkungs-Trigger: Löschung in fremder Tabelle (Trigger-Konstante angepasst, damit der Fingerabdruck allein greift)')
    TRGQ = "select md5(string_agg(c.relname||'.'||t.tgname||'.'||t.tgenabled::text||'.'||pg_get_triggerdef(t.oid)||'.'||md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')"
    check('Nachbau: Trigger-md5 = Paketkonstante (echte Trigger der Datenbank, SELECT-belegt)', psql_ok('h3_tpl', TRGQ) == G.TRG_MD5, psql_ok('h3_tpl', TRGQ))
    for tabelle, trig_tab, paket, vorab in (('aufgabe_fehlbild', 'aufgabe', 'auf_a', ()), ('aufgabe_regel', 'aufgabe', 'auf_b', ('auf_a',)), ('versuch', 'aufgabe_regel', 'rf', ('auf_a', 'auf_b', 'auf_c')), ('karte_stand', 'aufgabe_fehlbild', 'rf', ('auf_a', 'auf_b', 'auf_c')),
                                            ('aufgabe_vtest', 'etappe_text', 'etappe', ('auf_a', 'auf_b', 'auf_c', 'rf')), ('etappe_text', 'aufgabe_nicht_schwer', 'etappe', ('auf_a', 'auf_b', 'auf_c', 'rf'))):
        x = neu('h3_n'); einsp(x, *vorab)
        ev = 'insert'
        sel = f"(select ctid from schule.{tabelle} limit 1)"
        psql_ok(x, f"create function schule.zzz() returns trigger language plpgsql as $$ begin delete from schule.{tabelle} where ctid = {sel}; return new; end $$; create trigger zzz after {ev} on schule.{trig_tab} for each row execute function schule.zzz()")
        n0 = psql_ok(x, f"select count(*) from schule.{tabelle}")
        md5n = psql_ok(x, TRGQ); v = fp(x)
        for modus in ('einspielen', 'probe'):
            rc, t = psql_rc(x, f=datei(f'{Z(paket)}{modus}.sql', [(G.TRG_MD5, md5n)]))
            # nur sinnvoll, wenn der Auslöser überhaupt feuert (Zeile da): sonst kein Befund zu erwarten
            check(f'Löschung in {tabelle} (Auslöser auf {trig_tab}) im {paket}-{modus}: Abbruch mit Befund, alles zurückgerollt', ((abbruch(rc, t) and ('Fingerabdruck' in t or 'Schreibprüfung' in t) or rc != 0 and 'RB-S' in t) and fp(x) == v) or (n0 == '0' and fertig(rc, t) or probe_ok(rc, t) and n0 == '0'), t[:260])

    print('== 8. Lesepfad der App (Nachbildung) nach der ganzen Kette')
    print(psql_ok(db, f=W / 'tools/tests/h3_luecken_t1_lesen.sql'))
    print(f"\nErgebnis: {N['ok']} OK, {N['bad']} FEHLER"); sys.exit(1 if N['bad'] else 0)


main()
