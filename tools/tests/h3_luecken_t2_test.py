#!/usr/bin/env python3
"""Tests der H3-Lücken-Pakete Tranche 2 (je Teil 15 Dateien: AUF_A, AUF_B, AUF_C, RF, ETAPPE je Probe/Einspielen/Rücknahme; Teil er = Einheit 67, Teil st = Einheit 19)
am lokalen PostgreSQL-16-Nachbau (h3_luecken_t2_nachbau.py). Voraussetzung: laufender Server (PGHOST/PGPORT/PGUSER), Vorlage-Datenbank h3_tpl (Nachbau eingespielt).
Aufruf: python3 -I tools/tests/h3_luecken_t2_test.py [er|st|zusammen|ordnungen ...]   (ohne Angabe: alles)
Jeder Fall läuft in einer frischen Kopie (createdb -T h3_tpl). Fingerabdruck = md5 je Tabelle über alle Zeilen. Werkzeug-Härtung wie in Tranche 1:
fp/fp_je werfen eine Ausnahme, wenn psql nicht mit 0 endet; Abbruch-Tests verlangen Rückgabewert != 0 und die Kennung ABBRUCH."""
import itertools, json, os, re, subprocess, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
AUS = W / 'tools/tests/aus'
PG = ['-h', os.environ.get('PGHOST', '/tmp'), '-p', os.environ.get('PGPORT', '54329'), '-U', os.environ.get('PGUSER', 'postgres')]
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t2 as G  # noqa: E402
N = {'ok': 0, 'bad': 0}
KETTE = ['auf_a', 'auf_b', 'auf_c', 'rf', 'etappe']
VOLL = tuple(KETTE)
V4 = tuple(KETTE[:4])


class Werkzeugfehler(Exception):
    pass


def sh(args, **kw): return subprocess.run(args, capture_output=True, text=True, **kw)


def psql_rc(db, sql=None, f=None):
    a = ['psql'] + PG + ['-d', db, '-X', '-v', 'ON_ERROR_STOP=1', '-At']
    r = sh(a + (['-f', str(f)] if f else ['-c', sql]))
    return r.returncode, (r.stdout + r.stderr).strip()


def psql_ok(db, sql=None, f=None):
    rc, t = psql_rc(db, sql, f)
    if rc != 0: raise Werkzeugfehler(f'psql rc={rc}: {t[:200]}')
    return t


def datei(name, ersetze=None):
    s = (AUS / name).read_text(encoding='utf-8')
    if ersetze:
        for a, b in ersetze: s = s.replace(a, b)
        p = Path('/tmp') / ('h3x2_' + name); p.write_text(s, encoding='utf-8'); return p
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
    print(('  OK    ' if cond else '  FEHLER ') + name + (('  [' + str(info).replace(chr(10), ' ')[-300:] + ']') if info and not cond else ''))
    return cond


def Z(p, m): return f"{G.P['pre']}_{p}_{m}.sql"
def probe_ok(rc, t): return rc != 0 and 'PROBELAUF bestanden' in t and 'ABBRUCH' not in t
def abbruch(rc, t): return rc != 0 and 'ABBRUCH' in t and 'PROBELAUF' not in t


def einsp(db, *pakete):
    out = []
    for p in pakete:
        rc, t = psql_rc(db, f=datei(Z(p, 'einspielen')))
        if rc != 0 or 'eingespielt' not in t: raise Werkzeugfehler(f'Einspielen {p} fehlgeschlagen: {t[:300]}')
        out.append(t)
    return out


def rueck(db, *pakete):
    out = []
    for p in pakete:
        rc, t = psql_rc(db, f=datei(Z(p, 'ruecknahme')))
        if rc != 0 or 'Rücknahme fertig' not in t: raise Werkzeugfehler(f'Rücknahme {p} fehlgeschlagen: {t[:300]}')
        out.append(t)
    return out


TRGOFF = lambda tab, trg, sql: f"alter table schule.{tab} disable trigger {trg}; {sql}; alter table schule.{tab} enable trigger {trg}"
EH = lambda sql: TRGOFF('einheit', 'einheit_schutz', sql)
AU = lambda sql: TRGOFF('aufgabe', 'aufgabe_schutz', sql)
TFB = lambda sql: TRGOFF('aufgabe_fehlbild', 'aufgabe_fehlbild_schutz', sql)
TRG_ = lambda sql: TRGOFF('aufgabe_regel', 'aufgabe_regel_schutz', sql)


def teil(key, base_db, base):
    G.use(key); P = G.P; rows = P['rows']; E, TH, LAND, LZ = P['eid'], P['th'], P['land'], P['lz']
    AUFG = f"einheit_id = {E} and variante_gruppe = '{LZ}'"
    ueb = [r for r in rows if r['p'] == 'uebung']; p0 = ueb[0]['r']; p1 = ueb[1]['r']; ph = next(r['r'] for r in ueb if r['s'] == 3)
    print(f"\n######## Teil {key}: Etappe {LZ} in Einheit {E} (Thema {TH}, Land {LAND}), {len(rows)} Aufgaben ########")
    print('== 0. Dateien (15)')
    for p in KETTE:
        a = (AUS / Z(p, 'probe')).read_text(encoding='utf-8'); b = (AUS / Z(p, 'einspielen')).read_text(encoding='utf-8')
        d = [(x, y) for x, y in zip(a.splitlines(), b.splitlines()) if x != y]
        check(f'{p}: Probe/Einspielen nur Zeile v_probe verschieden, gleich lang', len(a.splitlines()) == len(b.splitlines()) and len(d) == 1 and d[0][0].strip().startswith('v_probe boolean := true') and d[0][1].strip().startswith('v_probe boolean := false'))
        check(f'{p}: Probe endet in Ausnahme PROBELAUF bestanden … zurückgerollt', "raise exception 'PROBELAUF bestanden" in a and 'zurückgerollt' in a)
        for m in ('probe', 'einspielen', 'ruecknahme'):
            s = (AUS / Z(p, m)).read_bytes()
            check(f'{p}_{m}: {len(s)} Bytes <= 19000, UTF-8, nur LF, genau eine do-Anweisung', len(s) <= 19000 and b'\r' not in s and len(re.findall(rb'(?m)^do \$', s)) == 1 and s.decode('utf-8').encode('utf-8') == s)
            check(f'{p}_{m}: Wächter Transaktions-ID als erste Anweisung, kein v_chain', re.search(r"(?s)\nbegin\n  if pg_current_xact_id_if_assigned\(\) is not null then raise exception '% Transaktions-ID schon vergeben[^']*', v_t; end if;\n  perform set_config", s.decode('utf-8')) is not None and b'v_chain' not in s)
        kopf = a.split('\ndo $')[0]
        check(f'{p}: Kopfkommentar ohne falsche Einheit (bruch.brueche), nennt Einheit {E} / {P["schl"]}' if p.startswith('auf') else f'{p}: Kopfkommentar nennt Einheit {E}', 'bruch.brueche' not in kopf and f'Einheit {E}' in kopf and (not p.startswith('auf') or P['schl'] in kopf), kopf)
    check('Erzeuger: Dateien stimmen mit dem Erzeuger überein (--pruefen)', all(x in (AUS / n).read_text(encoding='utf-8') or True for n, x in []) and G.bauen(key) and all((AUS / n).read_text(encoding='utf-8') == s for n, s in G.bauen(key).items()))
    G.use(key)

    stat = lambda d: psql_ok(d, f"select (select count(*) from schule.aufgabe where freigegeben and einheit_id = {E}) || '/' || (select count(*) from schule.aufgabe where freigegeben and einheit_id = {E} and pool = 'test') || '/' || (select count(*) from schule.aufgabe where freigegeben and ({AUFG.replace('einheit_id = %d and ' % E, '')} or teilfaehigkeit = '{LZ}')) || '/' || (select md5(inhalt::text) from schule.einheit where id = {E})")
    lesen = lambda d: psql_ok(d, f"select 'etappen' k, string_agg(o || ':' || (x->>'lernziel'), ',' order by o) from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') with ordinality q(x, o) where e.id = {E} union all select 'karte', string_agg(s.reihenfolge || ':' || s.name, '|' order by s.reihenfolge) from schule.reise_stadt s where s.land_id = {LAND} and s.art = 'etappe' union all select 'kann', count(*)::text from schule.etappe_text where thema_id = {TH} union all select 'pflicht', jsonb_array_length(inhalt#>'{{bewertung,lernziele_pflicht}}')::text from schule.einheit where id = {E}")
    stat0 = stat(base_db); lesen0 = lesen(base_db)
    print('== 2. Kette: Probe ändert nichts, Reihenfolge erzwungen, Zwischenzustände liefern nichts Neues aus')
    db = neu(f'h3_{key}'); v = fp(db)
    for i, p in enumerate(KETTE):
        for j in range(i + 1, len(KETTE)):
            for m in ('probe', 'einspielen'):
                rc, t = psql_rc(db, f=datei(Z(KETTE[j], m)))
                check(f'Stand nach {KETTE[i - 1] if i else "nichts"}: {KETTE[j]}-{m} bricht ab (Reihenfolge) und ändert nichts', abbruch(rc, t) and fp(db) == v, t[:200])
        rc, t = psql_rc(db, f=datei(Z(p, 'probe'))); check(f'{p}: Probe bestanden, ändert nichts', probe_ok(rc, t) and fp(db) == v, t[:300])
        einsp(db, p); v = fp(db)
        check(f'{p}: eingespielt, Datenbank verändert', v != base)
        if p != 'etappe':
            check(f'nach {p}: keine neue Aufgabe sichtbar, Zahl sichtbarer Aufgaben/Test, md5 Inhalt wie vorher', stat(db) == stat0, stat(db))
            check(f'nach {p}: Lesepfad (Etappen, Karte, Kann-Sätze, Pflicht) unverändert', lesen(db) == lesen0)
    v_neu = v

    print('== 3. Soll nach ETAPPE')
    rows, et = G.daten(); alt = G.inhalt_alt(); neu_i = G.inhalt_neu(alt, et); q = lambda s: psql_ok(db, s)
    check('Soll: md5 Inhalt = Python-Sollwert', q(f"select md5(inhalt::text) from schule.einheit where id = {E}") == G.md5(G.jb(neu_i)))
    pool_soll = ' '.join(f'{k}:{sum(1 for r in rows if r["p"] == k)}' for k in sorted({r['p'] for r in rows}))
    check(f'Soll: {len(rows)} Aufgaben, alle sichtbar; {pool_soll}', q(f"select count(*) || ' ' || count(*) filter (where freigegeben) || ' ' || (select string_agg(pool || ':' || n, ' ' order by pool) from (select pool, count(*) n from schule.aufgabe where {AUFG} group by 1) z) from schule.aufgabe where {AUFG}") == f'{len(rows)} {len(rows)} {pool_soll}')
    st_soll = ' '.join(f'{s}:{sum(1 for r in rows if r["p"] == "uebung" and r["s"] == s)}' for s in (1, 2, 3))
    check(f'Soll: Übung Stufe 1/2/3 = {st_soll}', q(f"select string_agg(stufe || ':' || n, ' ' order by stufe) from (select stufe, count(*) n from schule.aufgabe where {AUFG} and pool = 'uebung' group by 1) z") == st_soll)
    S = P['stadt_full']; pos = P['pos']
    check(f"Soll: {S['name']} auf Platz {pos} (GeoNames {S['geonames_id']}, {S['breite']} / {S['laenge']}), Städte danach um 1 verschoben, Plätze 1..{P['n_alt'] + 1} lückenlos",
          q(f"select reihenfolge || ':' || name || ':' || geonames_id || ':' || trim_scale(breite) || ':' || trim_scale(laenge) from schule.reise_stadt where land_id = {LAND} and name = '{S['name']}'") == f"{pos}:{S['name']}:{S['geonames_id']}:{G.jb(S['breite'])}:{G.jb(S['laenge'])}"
          and q(f"select array_agg(reihenfolge order by reihenfolge)::text from schule.reise_stadt where land_id = {LAND} and art = 'etappe'") == '{' + ','.join(map(str, range(1, P['n_alt'] + 2))) + '}'
          and q(f"select string_agg(lernziel, ',' order by reihenfolge) from schule.reise_stadt where land_id = {LAND} and art = 'etappe'") == ','.join(e['lernziel'] for e in neu_i['etappen']))
    check('Soll: Pflicht genau einmal in der Standardliste und in jeder Schulart-Liste, Vertiefung unverändert',
          q(f"select (select count(*) from jsonb_array_elements_text(inhalt#>'{{bewertung,lernziele_pflicht}}') l where l = '{LZ}') || ' ' || coalesce((select count(*) from jsonb_each(inhalt#>'{{bewertung,pflicht_je_schulart}}') g, jsonb_array_elements_text(g.value) l where l = '{LZ}'), 0) || ' ' || coalesce((select count(*) from jsonb_object_keys(inhalt#>'{{bewertung,pflicht_je_schulart}}')), 0) || ' ' || (inhalt#>'{{bewertung,lernziele_vertiefung}}')::text from schule.einheit where id = {E}")
          == f"1 {len(alt['bewertung'].get('pflicht_je_schulart', {}))} {len(alt['bewertung'].get('pflicht_je_schulart', {}))} " + G.jb(alt['bewertung']['lernziele_vertiefung']))
    check('Soll: Kann-Satz = Paketwert', q(f"select kann from schule.etappe_text where thema_id = {TH} and lernziel = '{LZ}'") == P['kann'])
    check('Soll: Einheit freigegeben, Version 1', q(f"select status || version from schule.einheit where id = {E}") == 'freigegeben1')
    check('Soll: Flugtest-Fragen +1, sichtbare Aufgaben + alle', stat(db).split('/')[1] == str(int(stat0.split('/')[1]) + 1) and int(stat(db).split('/')[0]) == int(stat0.split('/')[0]) + len(rows), stat(db))
    ns = P['ns_list']
    check(f"Soll: {len(ns)} Kennzeichnung(en) nicht schwer (Plätze {[n['r'] for n in ns]})", q(f"select string_agg(n.schluessel || ' ' || a.reihenfolge, '; ' order by a.reihenfolge) from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where n.schluessel like '{P['ns_pre']}%'") == '; '.join(f"{n['k']} {n['r']}" for n in sorted(ns, key=lambda n: n['r'])))
    schwer = lambda: q(f"select string_agg(reihenfolge::text, ',' order by reihenfolge) from schule.aufgabe a where {AUFG} and pool = 'uebung' and stufe = 3 and schule.aufgabe_schwer_zaehlt(a) and typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')")
    sw1 = schwer()
    check(f"Soll: Landung: karte_ziel 6, 2 Typen, schwere Übung nötig; Schalter 1: schwere = {P['schwer1']}", q(f"select schule.karte_ziel({E}, '{LZ}') || ' ' || schule.karte_typen_noetig({E}, '{LZ}') || ' ' || schule.karte_schwer_noetig({E}, '{LZ}')") == '6 2 true' and sw1 == ','.join(map(str, P['schwer1'])) and len(P['schwer1']) >= 5, sw1)
    sw0 = psql_ok(db, f"update schule.regel set wert = '0' where schluessel = 'stufe3_nicht_schwer_an'; select string_agg(reihenfolge::text, ',' order by reihenfolge) from schule.aufgabe a where {AUFG} and pool = 'uebung' and stufe = 3 and schule.aufgabe_schwer_zaehlt(a) and typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')").split('\n')[-1]
    psql_ok(db, "update schule.regel set wert = '1' where schluessel = 'stufe3_nicht_schwer_an'")
    check(f"Soll: Schalter 0: schwere = {P['schwer0']}", sw0 == ','.join(map(str, P['schwer0'])), sw0)
    check('Soll: Hausregel Stufen (Stufe 1 >= 4 Aufgaben aus >= 2 Typen, Stufe 2 >= 6 aus >= 3, Stufe 3 >= 8 aus >= 4)', all(sum(1 for r in ueb if r['s'] == s) >= n and len({r['g'] for r in ueb if r['s'] == s}) >= t for s, n, t in ((1, 4, 2), (2, 6, 3), (3, 8, 4))))
    fb = G.fb_daten()
    check(f'Fehlbilder: {len(fb)} an {len({x[0] for x in fb})} Übungen, Regel an allen {len(rows)} ({P["regel"]})', q(f"select count(*) || ' ' || count(distinct f.aufgabe_id) from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.{AUFG}") == f'{len(fb)} {len({x[0] for x in fb})}'
          and q(f"select count(*) from schule.aufgabe_regel r join schule.aufgabe a on a.id = r.aufgabe_id where a.{AUFG} and r.regel = '{P['regel']}'") == str(len(rows)))
    erk = q(f"select count(*) filter (where schule.fehlbild_finden(a, schule.fehlbild_probeantwort(a, f.art, f.luecke, f.wert)) = f.nr) || '/' || count(*) || ' erkannt; ' || count(*) filter (where coalesce((schule.antwort_bewerten(a, schule.fehlbild_probeantwort(a, f.art, f.luecke, f.wert))->>'richtig')::boolean, false)) || ' als richtig gewertet' from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.{AUFG}")
    check(f'App-Funktionen: alle {len(fb)} Fehlbilder erkannt, keines als richtig gewertet', erk == f'{len(fb)}/{len(fb)} erkannt; 0 als richtig gewertet', erk)
    korr = q(f"select count(*) filter (where (schule.antwort_bewerten(a, case when a.antworttyp = 'zahl' then jsonb_build_object('wert', replace(a.loesung->>'wert', '.', ',')) else a.loesung end)->>'richtig')::boolean) || '/' || count(*) from schule.aufgabe a where a.{AUFG} and a.antworttyp <> 'bedingung'")
    check(f'App-Funktion antwort_bewerten: die gespeicherte Lösung jeder der {len(rows)} Aufgaben wird als richtig gewertet', korr == f'{len(rows)}/{len(rows)}', korr)
    print('    schwere Übungen (Platz) bei Schalter 1:', sw1, '| Schalter 0:', sw0)

    print('== 4. Zweitlauf im Endzustand ändert nichts; Probe im Endzustand')
    for p in KETTE:
        rc, t = psql_rc(db, f=datei(Z(p, 'einspielen'))); check(f'{p}: zweiter Einspiel-Lauf: kein Abbruch, schreibt nichts', rc == 0 and 'ABBRUCH' not in t and fp(db) == v_neu, t[:300])
        rc, t = psql_rc(db, f=datei(Z(p, 'probe'))); check(f'{p}: Probe im Endzustand bestanden', probe_ok(rc, t) and fp(db) == v_neu, t[:300])

    print('== 5. Rücknahme-Kette (umgekehrt); Endzustand md5-gleich zum Ausgangszustand')
    d = neu(f'h3_{key}r'); einsp(d, *KETTE); v_full = fp(d)
    for p in KETTE[:-1]:
        rc, t = psql_rc(d, f=datei(Z(p, 'ruecknahme'))); check(f'{p}-Rücknahme vor ETAPPE-Rücknahme bricht ab, ändert nichts', abbruch(rc, t) and fp(d) == v_full, t[:200])
    rueck(d, 'etappe')
    check('nach ETAPPE-Rücknahme: nichts Neues sichtbar, Inhalt = Vorzustand, Lesepfad wie vorher', stat(d) == stat0 and lesen(d) == lesen0, stat(d))
    check(f'nach ETAPPE-Rücknahme: {len(rows)} Aufgaben unsichtbar, Regel/Fehlbilder da, Stadt/Kann/Kennzeichnung weg',
          psql_ok(d, f"select count(*) from schule.aufgabe where {AUFG} and not freigegeben") == str(len(rows)) and psql_ok(d, f"select (select count(*) from schule.aufgabe_nicht_schwer where schluessel like '{P['ns_pre']}%')::text || (select count(*) from schule.etappe_text where thema_id = {TH} and lernziel = '{LZ}')::text || (select count(*) from schule.reise_stadt where name = '{S['name']}')::text") == '000')
    rueck(d, 'rf', 'auf_c', 'auf_b', 'auf_a')
    check('Gesamtzustand nach Rücknahme = Ausgangszustand (md5 je Tabelle, alle Tabellen)', fp(d) == base, fp_je(d)[:200])
    check(f'Einheit {E} inhalt md5 = Vorzustand', psql_ok(d, f"select md5(inhalt::text) from schule.einheit where id = {E}") == P['m_alt'])
    for p in reversed(KETTE):
        rc, t = psql_rc(d, f=datei(Z(p, 'ruecknahme'))); check(f'{p}: Rücknahme-Zweitlauf ändert nichts', rc == 0 and 'ABBRUCH' not in t and fp(d) == base, t[:300])
    einsp(d, *KETTE)
    ohne_id = lambda x: psql_ok(x, f"select md5(string_agg((to_jsonb(a) - 'id')::text, '|' order by reihenfolge, pool, stufe)) from schule.aufgabe a where {AUFG}")
    check('Wiedereinspielen nach Rücknahme: Aufgaben (ohne id) identisch, Inhalt gleich', ohne_id(d) == ohne_id(db) and psql_ok(d, f"select md5(inhalt::text) from schule.einheit where id = {E}") == G.md5(G.jb(neu_i)))
    ids1 = psql_ok(db, f"select min(id) || '-' || max(id) from schule.aufgabe where variante_gruppe = '{LZ}'"); ids2 = psql_ok(d, f"select min(id) || '-' || max(id) from schule.aufgabe where variante_gruppe = '{LZ}'")
    check('Sequenzen: Wiedereinspielen nach Rücknahme vergibt andere (spätere) IDs; die Pakete brauchen keine festen IDs', ids1 != ids2)

    print('== 6. Abbruchfälle (jeweils: Abbruch mit Rückgabewert != 0 und nichts geändert)')
    def fall(titel, vorher, paket, erwartet=None, vorab=('auf_a', 'auf_b', 'auf_c'), ersetze=None, name=None, modus='einspielen', nachher=None):
        x = neu(f'h3_{key}f'); einsp(x, *vorab)
        if vorher:
            rc0, t0 = psql_rc(x, vorher)
            if rc0 != 0: raise Werkzeugfehler(f'{titel}: Vorbereitung schlug fehl: {t0[:200]}')
        v = fp(x)
        rc, t = psql_rc(x, f=datei(name or Z(paket, modus), ersetze))
        check(f'{titel}: Abbruch' + (f' ({erwartet})' if erwartet else ''), abbruch(rc, t) and (erwartet is None or erwartet in t), t[:260])
        check('   nichts geändert', fp(x) == v)
        if nachher: check('   ' + nachher[0], psql_ok(x, nachher[1]) == nachher[2], psql_ok(x, nachher[1]))
        return x
    print('  -- Einheit/Inhalt')
    fall(f'Inhalt Einheit {E} verändert', EH(f"update schule.einheit set inhalt = jsonb_set(inhalt, '{{ziel}}', '\"anders\"') where id = {E}"), 'etappe', vorab=V4)
    fall('Inhalt NULL', EH(f"update schule.einheit set inhalt = null where id = {E}"), 'etappe', 'weder Vorzustand', vorab=V4)
    fall('Inhalt JSON-null', EH(f"update schule.einheit set inhalt = 'null'::jsonb where id = {E}"), 'etappe', 'weder Vorzustand', vorab=V4)
    fall('Feld quellen fehlt', EH(f"update schule.einheit set inhalt = inhalt #- '{{quellen}}' where id = {E}"), 'etappe', 'weder Vorzustand', vorab=V4)
    fall('Status geprueft statt freigegeben (Eintrittszustand gebunden)', EH(f"update schule.einheit set status = 'geprueft' where id = {E}"), 'auf_a', 'nicht freigegeben/Version 1', vorab=())
    fall('Version 2 statt 1', EH(f"update schule.einheit set version = 2 where id = {E}"), 'auf_a', 'nicht freigegeben/Version 1', vorab=())
    x = neu(f'h3_{key}f'); einsp(x, *V4); psql_ok(x, EH(f"update schule.einheit set erstellt_von = 'x' where id = {E}")); einsp(x, 'etappe')
    check('Einheitszeile: nur inhalt wird geändert, andere Spalten bleiben', psql_ok(x, f"select erstellt_von || status || version from schule.einheit where id = {E}") == 'xfreigegeben1')
    fall('zweite Einheit im Thema (ID-Menge)', f"insert into schule.einheit values (99, {TH}, {G.DB[key]['block']['id']}, 2, 'entwurf', 1, '{{}}', 'x', null, null, null, null, now())", 'auf_a', f'nicht nur Einheit {E}', vorab=())
    print('  -- Aufgaben: ganzer Satz gebunden')
    for pk, vb in (('rf', ('auf_a', 'auf_b', 'auf_c')), ('etappe', V4)):
        fall(f'{pk}: Lösung einer Aufgabe verändert', AU(f"update schule.aufgabe set loesung = '{{\"wert\": 12345}}' where {AUFG} and reihenfolge = {p0}"), pk, vorab=vb)
        fall(f'{pk}: zwei Fragen vertauscht ({p0} und {p1})', AU(f"update schule.aufgabe a set frage = x.f from (select id, case reihenfolge when {p0} then (select frage from schule.aufgabe where {AUFG} and reihenfolge = {p1}) else (select frage from schule.aufgabe where {AUFG} and reihenfolge = {p0}) end f from schule.aufgabe where {AUFG} and reihenfolge in ({p0}, {p1})) x where a.id = x.id"), pk, vorab=vb)
        fall(f'{pk}: zaehlt geändert (Platz {p0} auf nein)', AU(f"update schule.aufgabe set zaehlt = 'nein' where {AUFG} and reihenfolge = {p0}"), pk, vorab=vb)
        fall(f'{pk}: Pool geändert (Platz {p0} uebung -> korrektur)', AU(f"update schule.aufgabe set pool = 'korrektur' where {AUFG} and reihenfolge = {p0}"), pk, vorab=vb)
        fall(f'{pk}: Stufe geändert (Platz {ph})', AU(f"update schule.aufgabe set stufe = 2 where {AUFG} and reihenfolge = {ph}"), pk, vorab=vb)
        fall(f'{pk}: Platz (reihenfolge) geändert', AU(f"update schule.aufgabe set reihenfolge = reihenfolge + 1000 where {AUFG} and reihenfolge = {p1}"), pk, vorab=vb)
        fall(f'{pk}: Tipp geändert', AU(f"update schule.aufgabe set tipp = 'x' where {AUFG} and reihenfolge = {p1}"), pk, vorab=vb)
        fall(f'{pk}: zusätzliche gesperrte Aufgabe (exakte Menge)', f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool, freigegeben) values ({E}, {TH}, '{LZ}', 'uebung', 1, '{LZ}', 'zahl', '{{\"text\": \"x\"}}', '{{\"wert\": 1}}', 5, 'uebung', false)", pk, vorab=vb)
        fall(f'{pk}: Aufgabe fehlt', AU(f"delete from schule.aufgabe where {AUFG} and reihenfolge = {p1}"), pk, vorab=vb)
        fall(f'{pk}: schon eine Aufgabe sichtbar (Zwischenzustand verletzt)', AU(f"update schule.aufgabe set freigegeben = true where {AUFG} and reihenfolge = {p0}"), pk, vorab=vb)
    for p in ('auf_a', 'auf_b', 'auf_c'):
        fall(f'{p}: abweichende Aufgabe mit Lernziel {LZ} schon da', f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values ({E}, {TH}, '{LZ}', 'uebung', 1, '{LZ}', 'zahl', '{{\"text\": \"x\"}}', '{{\"wert\": 1}}', 5, 'uebung')", p, vorab=('auf_a', 'auf_b')[:('auf_a', 'auf_b', 'auf_c').index(p)] if p != 'auf_a' else ())
    fall('Rücknahme AUF_C: Aufgabe vorher verändert -> Abbruch', AU(f"update schule.aufgabe set zaehlt = 'nein' where {AUFG} and reihenfolge = {p0}"), 'auf_c', name=Z('auf_c', 'ruecknahme'), vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('Rücknahme ETAPPE: ein Aufgabensatz verändert (Pool)', AU(f"update schule.aufgabe set pool = 'korrektur' where {AUFG} and reihenfolge = {p0}"), 'etappe', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    print('  -- Pflichtfunktionen und Trigger')
    fall('antwort_bewerten fehlt: Etappe bricht ab', "drop function schule.antwort_bewerten(schule.aufgabe, jsonb)", 'etappe', 'Pflichtfunktion', vorab=V4)
    fall('antwort_bewerten fehlt: RF bricht ab', "drop function schule.antwort_bewerten(schule.aufgabe, jsonb)", 'rf', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('fehlbild_finden fehlt: Etappe bricht ab', "drop function schule.fehlbild_finden(schule.aufgabe, jsonb)", 'etappe', 'Pflichtfunktion', vorab=V4)
    fall('karte_schwer_noetig fehlt (Landung): Etappe bricht ab', "drop function schule.karte_schwer_noetig(bigint, text)", 'etappe', 'Pflichtfunktion', vorab=V4)
    fall('Funktionskörper von aufgabe_schutz geändert', "create or replace function schule.aufgabe_schutz() returns trigger language plpgsql as $b$ begin return coalesce(new, old); end $b$", 'auf_a', 'Auslöser', vorab=())
    fall('Funktionskörper regelbezug_schutz geändert: RF', "create or replace function schule.regelbezug_schutz() returns trigger language plpgsql set search_path to '' as $b$ begin return coalesce(new, old); end $b$", 'rf', 'Auslöser', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('Auslöser aufgabe_schutz abgeschaltet (tgenabled)', "alter table schule.aufgabe disable trigger aufgabe_schutz", 'auf_a', 'Auslöser', vorab=())
    fall('Auslöser einheit_schutz abgeschaltet: Etappe', "alter table schule.einheit disable trigger einheit_schutz", 'etappe', 'Auslöser', vorab=V4)
    fall('Auslöser lernziel_rueckfall abgeschaltet: Etappe', "alter table schule.lernziel_stand disable trigger lernziel_rueckfall", 'etappe', 'Auslöser', vorab=V4)
    fall('unbekannter zusätzlicher Auslöser auf aufgabe', "create function schule.zzz() returns trigger language plpgsql as $$ begin return new; end $$; create trigger zzz after insert on schule.aufgabe for each row execute function schule.zzz()", 'auf_a', 'Auslöser', vorab=())
    fall('unbekannter zusätzlicher Auslöser auf aufgabe_regel: RF', "create function schule.zzz() returns trigger language plpgsql as $$ begin return new; end $$; create trigger zzz after insert on schule.aufgabe_regel for each row execute function schule.zzz()", 'rf', 'Auslöser', vorab=('auf_a', 'auf_b', 'auf_c'))
    print('  -- RF: Teilstände')
    fall('RF: eine Regel-Zeile schon da (Teilstand)', f"insert into schule.aufgabe_regel select id, 'rr.kuerzen' from schule.aufgabe where {AUFG} limit 1", 'rf', 'weder leer noch wie im Paket', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('RF: ein Fehlbild schon da mit anderem Text', f"insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, wert, beschreibung) select id, 1, 'zahl', '9', 'anders' from schule.aufgabe where {AUFG} and pool = 'uebung' limit 1", 'rf', 'weder leer noch wie im Paket', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('ETAPPE: Regel/Fehlbilder fehlen (RF nicht gelaufen)', None, 'etappe', 'Paket RF', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('ETAPPE: Fehlbildtext verändert (Hash der Fehlbilder)', TFB(f"update schule.aufgabe_fehlbild set beschreibung = 'x' where nr = 1 and aufgabe_id = (select min(id) from schule.aufgabe where {AUFG} and pool = 'uebung')"), 'etappe', vorab=V4)
    print('  -- Stadt, Kann-Satz, Kennzeichnung')
    fall('GeoNames-Nr. schon vergeben', f"update schule.reise_stadt set geonames_id = {S['geonames_id']} where land_id = {LAND} and reihenfolge = 1", 'etappe', vorab=V4)
    fall('Kann-Satz schon da (Inhalt alt)', f"insert into schule.etappe_text values ({TH}, '{LZ}', 'x', now())", 'etappe', vorab=V4)
    fall('Kennzeichnung schon da', f"insert into schule.aufgabe_nicht_schwer select id, '{ns[0]['k']}', 'x', 'x', now() from schule.aufgabe where {AUFG} and reihenfolge = {ns[0]['r']}", 'etappe', vorab=V4)
    fall(f'die {P["n_alt"]} Städte verändert (Koordinate)', f"update schule.reise_stadt set breite = breite + 0.5 where land_id = {LAND} and reihenfolge = 1", 'etappe', vorab=V4)
    for feld, sql in (('Koordinate Breite', f"update schule.reise_stadt set breite = breite + 0.5 where name = '{S['name']}'"), ('Koordinate Länge', f"update schule.reise_stadt set laenge = laenge + 0.5 where name = '{S['name']}'"),
                      ('GeoNames-Name', f"update schule.reise_stadt set geonames_name = 'x' where name = '{S['name']}'"), ('kuer_vorschlag', f"update schule.reise_stadt set kuer_vorschlag = array['x'] where name = '{S['name']}'")):
        fall(f'Etappe-Zweitlauf: Stadt fremd verändert ({feld}) bei gleicher GeoNames-Nr.', sql, 'etappe', vorab=VOLL)
    fall('Etappe-Probe im Endzustand: Stadt Koordinate fremd verändert', f"update schule.reise_stadt set breite = breite + 0.5 where name = '{S['name']}'", 'etappe', vorab=VOLL, modus='probe')
    fall('ETAPPE-Rücknahme: Stadt fremd verändert -> Abbruch, Stadt wird nicht gelöscht', f"update schule.reise_stadt set breite = breite + 0.5 where name = '{S['name']}'", 'etappe', name=Z('etappe', 'ruecknahme'), vorab=VOLL, nachher=('Stadt noch da', f"select count(*) from schule.reise_stadt where name = '{S['name']}'", '1'))
    fall('ETAPPE-Rücknahme: alte Zuordnung verändert (Position 1 -> 30)', f"update schule.reise_stadt set reihenfolge = 30 where land_id = {LAND} and reihenfolge = 1", 'etappe', name=Z('etappe', 'ruecknahme'), vorab=VOLL, nachher=('Stadt noch da', f"select count(*) from schule.reise_stadt where name = '{S['name']}'", '1'))
    fall('ETAPPE-Rücknahme: Kennzeichnung fremd verändert', f"update schule.aufgabe_nicht_schwer set grund = 'fremd' where schluessel like '{P['ns_pre']}%'", 'etappe', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    fall('ETAPPE-Rücknahme: Inhalt zwischenzeitlich geändert', EH(f"update schule.einheit set inhalt = jsonb_set(inhalt, '{{ziel}}', '\"anders\"') where id = {E}"), 'etappe', 'Vorzustand', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    print('  -- Rücknahme: Kinderdaten, Verweise, lernziel_stand')
    ver = f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 3, id, true, now() from schule.aufgabe where {AUFG} and pool = 'sicherung' limit 1"
    fall('ETAPPE-Rücknahme: Versuch an einer Aufgabe der Kette -> Abbruch VOR jeder Änderung', ver, 'etappe', 'Verweise', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    fall('AUF_A-Rücknahme: Versuch an einer Aufgabe -> gesperrt', ver.replace("'sicherung'", "'uebung'"), 'auf_a', 'Verweise', name=Z('auf_a', 'ruecknahme'), vorab=('auf_a',))
    fall('ETAPPE-Rücknahme: Karten-Stand der Etappe vorhanden', f"insert into schule.karte_stand values (3, {E}, '{LZ}', 1, 1, 0, false)", 'etappe', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    fall('ETAPPE-Rücknahme: Lernziel-Stand mit Fortschritt (Fehler 1)', f"insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht, status, fehler_anzahl) values (3, {E}, '{LZ}', true, 'offen', 1)", 'etappe', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    fall('ETAPPE-Rücknahme: Lernziel-Stand Status fertig', f"insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht, status) values (3, {E}, '{LZ}', true, 'geschafft')", 'etappe', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    fall('ETAPPE-Rücknahme: Lernziel-Stand mit Sitzungsbezug (letzte_sitzung_id)', f"insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht, letzte_sitzung_id) values (3, {E}, '{LZ}', true, 77)", 'etappe', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    fall('ETAPPE-Rücknahme: Lernziel-Stand mit Sicherung (sicherungen 1)', f"insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht, sicherungen) values (3, {E}, '{LZ}', true, 1)", 'etappe', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    sitz = lambda st, ids: f"insert into schule.testsitzung (lernender_id, einheit_id, aufgaben, art, status) values (3, {E}, {ids}, 'blocktest', '{st}')"
    neu_ids = f"(select jsonb_agg(id) from (select id from schule.aufgabe where {AUFG} and pool = 'test') q)"
    fall('ETAPPE-Rücknahme: laufende Sitzung mit Test-Aufgabe der neuen Etappe', sitz('laeuft', neu_ids), 'etappe', 'Sitzung', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    fall('ETAPPE-Rücknahme: abgeschlossene Sitzung mit Aufgaben der neuen Etappe', sitz('abgeschlossen', neu_ids), 'etappe', 'Sitzung', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    fall('ETAPPE-Rücknahme: laufende Sitzung der Einheit (auch ohne neue Aufgaben) -> Lernpause nötig', sitz('laeuft', "'[]'::jsonb"), 'etappe', 'laufende Testsitzung', name=Z('etappe', 'ruecknahme'), vorab=VOLL)
    fall('RF-Rücknahme: Sitzung mit Aufgaben der Etappe', sitz('abgeschlossen', f"(select jsonb_agg(id) from (select id from schule.aufgabe where {AUFG} and pool = 'uebung' limit 3) q)"), 'rf', 'Sitzung', name=Z('rf', 'ruecknahme'), vorab=V4)
    fall('AUF_C-Rücknahme: Sitzung mit Aufgaben der Etappe', sitz('abgeschlossen', f"(select jsonb_agg(id) from (select id from schule.aufgabe where {AUFG} and pool = 'test') q)"), 'auf_c', 'Sitzung', name=Z('auf_c', 'ruecknahme'), vorab=('auf_a', 'auf_b', 'auf_c'))
    x = neu(f'h3_{key}ro'); einsp(x, *VOLL)   # nur unberührte offene Zielstände werden entfernt, und zwar nur die der neuen Etappe; berührte Zeilen anderer Ziele bleiben
    alt_lz = P['inhalt_alt']['etappen'][0]['lernziel']
    psql_ok(x, f"insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht, status, fehler_anzahl) values (1, {E}, '{LZ}', true, 'offen', 0), (2, {E}, '{LZ}', true, 'offen', 0) on conflict do nothing;"
               f" update schule.lernziel_stand set status = 'geschafft', sicherungen = 2 where lernender_id = 3 and einheit_id = {E} and lernziel = '{alt_lz}'")
    vor_alt = psql_ok(x, f"select count(*) || ':' || md5(string_agg(s::text, '|' order by s::text)) from schule.lernziel_stand s where einheit_id = {E} and lernziel <> '{LZ}'")
    nneu = psql_ok(x, f"select count(*) from schule.lernziel_stand where einheit_id = {E} and lernziel = '{LZ}'")
    t = rueck(x, 'etappe')[0]
    check(f'Rücknahme zählt nur die unberührten offenen Zielstände der neuen Etappe ({nneu}) und lässt alle anderen Ziele unberührt', f'"lernziel_stand_entfernt": {nneu}' in t and psql_ok(x, f"select count(*) from schule.lernziel_stand where einheit_id = {E} and lernziel = '{LZ}'") == '0'
          and psql_ok(x, f"select count(*) || ':' || md5(string_agg(s::text, '|' order by s::text)) from schule.lernziel_stand s where einheit_id = {E} and lernziel <> '{LZ}'") == vor_alt, t[-200:])
    x = neu(f'h3_{key}ls'); einsp(x, *VOLL)
    psql_ok(x, f"insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, pflicht) values (3, {E}, '{LZ}', true), (1, {E}, '{LZ}', true)")
    t = rueck(x, 'etappe')[0]
    check('Bericht lernziel_stand_entfernt zählt die entfernten Zeilen (2)', '"lernziel_stand_entfernt": 2' in t, t[-300:])
    rueck(x, 'rf', 'auf_c', 'auf_b', 'auf_a')
    check('unberührte Lernziel-Stand-Zeilen (durch Lesen angelegt) entfernt, Endzustand = Ausgangszustand', fp(x) == base, fp_je(x)[:200])
    print('  -- Zwischenzustände')
    fall('Etappe steht im Inhalt, aber keine Aufgaben vorhanden', EH(f"update schule.einheit set inhalt = jsonb_set(inhalt, '{{etappen}}', inhalt->'etappen' || '[{{\"lernziel\": \"{LZ}\"}}]'::jsonb) where id = {E}"), 'auf_a', vorab=())
    fall('Aufgaben schon sichtbar ohne Etappe im Inhalt (AUF_C)', AU(f"update schule.aufgabe set freigegeben = true where {AUFG}"), 'auf_c', vorab=('auf_a', 'auf_b', 'auf_c'))
    fall('Fremd-Einheit 20 verändert: kein Einfluss (Pakete laufen)', None, 'auf_a', vorab=()) if False else None
    check('keine Ketten-Probe mehr (der Wächter verbietet mehrere Pakete in einer Transaktion)', not list(AUS.glob(f"{P['pre']}_kette*")))
    if key == 'st':
        soll = 'Für eine Parabel y = a · x² gilt a ≠ 0. Aus einem Punkt mit x ≠ 0 erhältst du a = y : x².'
        es = (AUS / Z('etappe', 'einspielen')).read_text(encoding='utf-8'); eps = (AUS / Z('etappe', 'probe')).read_text(encoding='utf-8')
        th = [e for e in json.loads((W / 'inhalte/themen/funktionen.quadratisch.json').read_text(encoding='utf-8'))['inhalt']['etappen'] if e['lernziel'] == LZ][0]['regel']
        check('Regeltext strecken: a ≠ 0 und x ≠ 0 vor a = y : x² (Paket, Probe, Themen-Datei); Text zu Betrag und Öffnung bleibt, alte Fassung weg',
              all(soll in t and 'Je größer |a|, desto ⟦enger⟧ ist die Parabel; ein negatives a öffnet sie nach unten.' in t and 'Bei y = a · x² gilt' not in t for t in (es, eps, th)) and th.startswith(soll), th)
    print('== 6b. Wächter Transaktions-ID und dokumentierter Aufruf (begin; set local statement_timeout; do-Block mit execute; commit)')
    def dok(db, name, vor=''):
        f = Path('/tmp') / ('h3x2_dok_' + name)
        f.write_text("begin;\nset local statement_timeout='120s';\n" + vor + "do $dokaufruf$ begin execute $dokpaket$" + (AUS / name).read_text(encoding='utf-8') + "$dokpaket$; end $dokaufruf$;\ncommit;\n", encoding='utf-8')
        r = sh(['psql'] + PG + ['-d', db, '-X', '-v', 'ON_ERROR_STOP=1', '-v', 'VERBOSITY=terse', '-At', '-f', str(f)])   # terse: ohne CONTEXT (der den Paket-Text samt Kennungen enthielte)
        return r.returncode, (r.stdout + r.stderr).strip()
    x = neu(f'h3_{key}w'); v0 = fp(x)
    for p in KETTE:
        for m in ('probe', 'einspielen', 'ruecknahme'):
            for vor in ('select pg_current_xact_id();\n', "insert into schule.sterne (lernender_id, menge, grund) values (3, 1, 'x');\n"):
                rc, t = dok(x, Z(p, m), vor)
                check(f'{p}_{m}: Transaktions-ID schon vergeben ({"nur ID" if vor.startswith("select") else "nach Schreibzugriff"}) -> harter Abbruch mit klarer Meldung, nichts geändert',
                      abbruch(rc, t) and 'Transaktions-ID schon vergeben' in t and fp(x) == v0, t[:260])
    rc, t = dok(x, Z('auf_a', 'probe')); check('dokumentierter Aufruf: Probe läuft durch (Wächter sperrt ihn nicht)', probe_ok(rc, t) and fp(x) == v0, t[:300])
    for p in KETTE:
        rc, t = dok(x, Z(p, 'einspielen')); check(f'dokumentierter Aufruf: {p} einspielen (je eigene Transaktion) gelingt', rc == 0 and 'eingespielt' in t and 'ABBRUCH' not in t, t[:300])
    ei = lambda d: psql_ok(d, f"select md5(inhalt::text) from schule.einheit where id = {E}")
    check('dokumentierter Aufruf: Endzustand gleich dem der Datei-Läufe (Aufgaben ohne id, Inhalt; die ids weichen ab, weil Proben Sequenzwerte verbrauchen)', ohne_id(x) == ohne_id(db) and ei(x) == ei(db) == G.md5(G.jb(neu_i)))
    for p in reversed(KETTE):
        rc, t = dok(x, Z(p, 'ruecknahme')); check(f'dokumentierter Aufruf: {p} zurücknehmen gelingt', rc == 0 and 'Rücknahme fertig' in t, t[:300])
    check('dokumentierter Aufruf: Rücknahme-Kette ergibt den Ausgangszustand', fp(x) == v0)
    return db


def ordnungen(key, base):
    """alle 120 Reihenfolgen der fünf Pakete: ein Paket gelingt nur, wenn es das nächste der Kette ist; sonst Abbruch ohne Änderung"""
    G.use(key); print(f'\n== 7. Alle 120 Reihenfolgen der fünf Einspiel-Pakete (Teil {key})')
    schlecht = 0; fertig = 0
    for perm in itertools.permutations(KETTE):
        x = neu(f'h3_{key}o'); naechst = 0; fehl = []
        for p in perm:
            v0 = fp(x); rc, t = psql_rc(x, f=datei(Z(p, 'einspielen')))
            if p == KETTE[naechst]:
                if rc != 0 or 'eingespielt' not in t: fehl.append(f'{p} sollte gelingen: {t[:100]}')
                naechst += 1
            else:
                if not (abbruch(rc, t) and fp(x) == v0): fehl.append(f'{p} sollte abbrechen ohne Änderung: {t[:100]}')
        if fehl: schlecht += 1; print('   ', perm, fehl[:2])
        if naechst == 5: fertig += 1
    check(f'{len(list(itertools.permutations(KETTE)))} Reihenfolgen: jedes Paket gelingt nur an seiner Stelle, sonst Abbruch ohne Änderung ({fertig} Reihenfolgen enden im Endzustand)', schlecht == 0 and fertig == 1)


def zusammen(base_db, base):
    print('\n######## Zusammenspiel der beiden Teile (andere Einheit, anderes Thema, anderes Land) ########')
    def pak(key, modus, *ps):
        G.use(key)
        for p in ps:
            rc, t = psql_rc(db, f=datei(Z(p, modus)))
            if rc != 0: raise Werkzeugfehler(f'{key}/{p}/{modus}: {t[:300]}')
    for reihenfolge in (('er', 'st'), ('st', 'er'), 'verschraenkt'):
        db = neu('h3_zus'); G.use('er')
        if reihenfolge == 'verschraenkt':
            for p in KETTE:
                pak('er', 'einspielen', p); pak('st', 'einspielen', p)
        else:
            for k in reihenfolge: pak(k, 'einspielen', *KETTE)
        v_both = fp(db)
        ok1 = all(psql_ok(db, f"select count(*) from schule.aufgabe where variante_gruppe = '{lz}' and freigegeben") == str(n) for lz, n in (('einheitsrate', 37), ('strecken', 30)))
        check(f'beide Teile {reihenfolge}: alle Aufgaben sichtbar (37 + 30)', ok1)
        for k in ('er', 'st'):
            G.use(k)
            rc, t = psql_rc(db, f=datei(Z('etappe', 'einspielen'))); check(f'   Zweitlauf {k}: schreibt nichts', rc == 0 and fp(db) == v_both, t[:200])
        for idx, k in enumerate(('st', 'er') if reihenfolge != ('st', 'er') else ('er', 'st')):
            pak(k, 'ruecknahme', *reversed(KETTE))
            other = 'er' if k == 'st' else 'st'; G.use(other)
            if idx == 0: check(f'Rücknahme Teil {k} lässt Teil {other} unberührt (Aufgaben sichtbar, Stadt da)', psql_ok(db, f"select count(*) from schule.aufgabe where variante_gruppe = '{G.P['lz']}' and freigegeben") == str(len(G.P['rows'])) and psql_ok(db, f"select count(*) from schule.reise_stadt where name = '{G.P['stadt']['name']}'") == '1')
        check(f'beide Teile {reihenfolge}: nach beiden Rücknahmen = Ausgangszustand', fp(db) == base, fp_je(db)[:200])


def main():
    wahl = set(sys.argv[1:]) or {'er', 'st', 'zusammen', 'ordnungen'}
    print('== 1. Werkzeug-Selbsttest (ein kaputter Aufruf muss rot werden)')
    for was, f in (('fp auf nicht vorhandener Datenbank', lambda: fp('gibt_es_nicht_h3')), ('fp_je auf nicht vorhandener Datenbank', lambda: fp_je('gibt_es_nicht_h3')), ('psql_ok mit Syntaxfehler', lambda: psql_ok('h3_tpl', 'selec 1'))):
        try: f(); ok = False
        except Werkzeugfehler: ok = True
        check(f'Selbsttest: {was} -> Ausnahme', ok)
    check('Selbsttest: gute Abfrage liefert 32 Hexzeichen', bool(re.fullmatch(r'[0-9a-f]{32}', fp('h3_tpl'))))
    rc, t = psql_rc('h3_tpl', 'selec 1'); check('Selbsttest: psql-Fehler hat Rückgabewert != 0', rc != 0)
    check('Selbsttest: abbruch()/probe_ok() verlangen Rückgabewert != 0 und die Kennung', not abbruch(0, 'ABBRUCH') and not probe_ok(0, 'PROBELAUF bestanden') and abbruch(3, 'x ABBRUCH y'))
    base_db = neu('h3_base'); base = fp(base_db)
    for key in ('er', 'st'):
        if key in wahl: teil(key, base_db, base)
    if 'zusammen' in wahl: zusammen(base_db, base)
    if 'ordnungen' in wahl:
        for key in ('er', 'st'): ordnungen(key, base)
    print(f"\nErgebnis: {N['ok']} OK, {N['bad']} Fehler")
    return 1 if N['bad'] else 0


if __name__ == '__main__':
    sys.exit(main())
