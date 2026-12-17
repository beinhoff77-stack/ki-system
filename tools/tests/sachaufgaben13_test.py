"""Test für tools/sachaufgaben13.py (9 Paket-Entwürfe mit 22 neuen Sachaufgaben). Aufruf: python3 -I tools/tests/sachaufgaben13_test.py (endet mit OK)

Teil 1 (ohne Datenbank): Abfrage-Datei nur lesend und aktuell, Paket-Dateien aktuell und < 19000 Bytes, Probe und Einspielen (Rücknahme-Probe und Rücknahme) nur in der Zeile v_probe verschieden,
  kein BEGIN/EXCEPTION-Block, Daten (Typ passt zur Stufe, Fehlbild-Zeilen nach den Spalten-Checks, jede falsche Option mit Fehlbild), Nachweis-Datei aktuell, Themen-Dateien ergänzt,
  Abbruch ohne Bindungsdatei.
Teil 2 (lokaler Postgres, NACHBAU der Tabellen, Auslöser und der drei Bewertungsfunktionen; Bestand = Themen-Dateien vor dieser Arbeit; Bindung aus der echten Abfrage-Datei, im Nachbau ausgeführt;
  die Pakete laufen als Rolle OHNE Superuser-Recht): je Einheit Probe, Einspielen, zweiter Lauf, Rücknahme-Probe, Rücknahme (danach md5-gleich in allen Tabellen), zweite Rücknahme;
  neue Aufgaben stehen in ihrer Etappe und Stufe vorn, Bestand unverändert; Wirkung auf die Regel-Funktion karte_anwenden_noetig; Abbrüche (abweichender Ausgangszustand, Transaktions-ID,
  belegter Platz, fremde Aufgabe gleichen Textes, gemischter Zustand, veränderte neue Zeile, benutzte neue Aufgabe, geänderte Bewertungsfunktion, neuer Auslöser, Einheit nicht freigegeben).
Ohne lokalen Postgres: Teil 2 wird übersprungen und das am Ende gesagt (dann NICHT OK für die Abgabe).
"""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
sys.path.insert(0, str(WURZEL / 'inhalte/generatoren'))
import sachaufgaben13 as N  # noqa: E402
import _sachaufgaben13 as G  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import h3_luecken_t1_nachbau as H  # noqa: E402

BASIS = '786e0883'     # Stand der Themen-Dateien vor dieser Arbeit
STUFE = {'direkt': 1, 'erkennen': 1, 'mehrschritt': 2, 'einkleidung': 2, 'umkehr': 2, 'darstellung': 2, 'rueckwaerts': 3, 'verknuepfen': 3, 'begruenden': 3, 'fehler': 3, 'transfer': 3,
         'parameter': 3, 'pruefung': 3}
ANWENDEN = ('einkleidung', 'transfer', 'pruefung')


def py(*a):
    p = subprocess.run([sys.executable, '-I', *a], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout + p.stderr


def nur_lesend(sql):
    code = re.sub(r"'[^']*'", "''", re.sub(r'--[^\n]*', '', sql))
    return not re.search(r'\b(insert|update|delete|drop|alter|create|truncate|grant|do|call|perform|copy|set)\b', code, re.I) and code.count(';') == 1 and code.lstrip().startswith('select')


def teil1(tmp):
    A = G.aufgaben()
    assert len(A) == 22 and sum(len(a['fb']) for a in A) == 74
    assert nur_lesend(N.ABF.read_text(encoding='utf-8')), 'Abfrage-Datei nicht rein lesend'
    for was in ('--abfragen', '--pakete', '--themen'):
        rc, out = py('tools/sachaufgaben13.py', was, '--pruefen')
        assert rc == 0, out
    rc, out = py('tools/sachaufgaben13_nachweis.py', '--pruefen')
    assert rc == 0, out
    rc, out = py('tools/sachaufgaben13.py', '--pakete', '--bindung', str(tmp / 'gibtsnicht.json'))
    assert rc != 0 and 'ABBRUCH' in out and 'sachaufgaben13_abfragen.sql' in out, out
    # Pakete: Größe, Probe = Einspielen bis auf v_probe, ein do-Block, kein BEGIN/EXCEPTION-Block, keine Befehle, die Superuser-Recht brauchen
    P = dict(N.pakete())
    assert len(P) == 36
    for e in N.EINHEITEN:
        for a, b in (('probe', 'einspielen'), ('ruecknahme_probe', 'ruecknahme')):
            ta, tb = P[f'sachaufgaben13_e{e}_{a}.sql'].split('\n'), P[f'sachaufgaben13_e{e}_{b}.sql'].split('\n')
            ab = [(x, y) for x, y in zip(ta, tb) if x != y]
            assert len(ta) == len(tb) and ab == [('  v_probe boolean := true;', '  v_probe boolean := false;')], (e, a)
    for name, t in P.items():
        assert len(t.encode('utf-8')) < N.GRENZE, name
        assert (WURZEL / 'tools/tests/aus' / name).read_text(encoding='utf-8') == t
        code = re.sub(r'\$sa[bdq]\$.*?\$sa[bdq]\$', '', re.sub(r'--[^\n]*', '', t), flags=re.S)
        assert code.count('do $sa13$') == 1 and code.rstrip().endswith('end $sa13$;') and code.count('$sa13$') == 2, name
        assert not re.search(r'(?<!raise )\bexception\b', code, re.I), f'{name}: EXCEPTION-Block'
        assert len(re.findall(r'^begin$', code, re.M)) == 1 and not re.search(r'\bbegin\b(?!\n)', code.split('\nbegin\n', 1)[1]), f'{name}: zweites BEGIN'
        assert not re.search(r'session_replication_role|disable trigger|alter |create |drop |truncate|security definer|set role|copy ', code, re.I), name
        assert '@' not in re.sub(r'\$sad\$.*?\$sad\$', '', t, flags=re.S), f'{name}: Platzhalter nicht ersetzt'
    # Daten
    plaetze = {}
    for a in A:
        assert a['p'] == 'uebung' and a['g'] in ANWENDEN and STUFE[a['g']] == a['s'] and a['th'] == N.THEMA[a['e']]
        assert G.typografie_ok(a['f']['text'] + ' ' + a['w'] + ' ' + a['h'] + ' ' + ' '.join(a.get('a', []))), a['f']['text']
        assert a['h'] and a['w'] and (a['y'] != 'zahl' or 'c' in a) and len(a['fb']) >= 2
        plaetze.setdefault(a['e'], []).append(a['r'])
        for f in a['fb']:
            assert f[0] == {'zahl': 'zahl', 'auswahl': 'index', 'luecken': 'luecke'}[a['y']] and (f[1] is not None) == (f[0] == 'luecke')
            assert re.fullmatch(r'\d{1,4}' if f[0] == 'index' else r'-?\d{1,15}(\.\d{1,15})?', f[2]) and 1 <= len(f[3]) <= 600 and (f[4] is None) == (f[5] is None)
            assert f[4] is None or (re.fullmatch(r'fb\.[a-z0-9_.]+', f[4]) and f[5] == a['rg'])
        assert re.fullmatch(r'(rr|id)\.[a-z0-9_.]+', a['rg'])
    for e, ps in plaetze.items(): assert len(set(ps)) == len(ps) and sorted(ps) == N.plaetze(e)
    # Regeln und Fehlbild-Kennungen stehen im Katalog
    kat = json.loads((WURZEL / 'inhalte/mathe-profi/regeln-uebersicht/kennungen.json').read_text(encoding='utf-8'))['kennungen']
    regeln = {k['kennung']: {f['kennung'] for f in k.get('fehlbilder', [])} for k in kat}
    for a in A:
        assert a['rg'] in regeln, a['rg']
        for f in a['fb']: assert f[4] is None or f[4] in regeln[a['rg']], (a['rg'], f[4])
    # je Etappe: Zahl und Stufen wie im Auftrag
    je = {}
    for a in A: je.setdefault((a['e'], a['l']), []).append((a['s'], a['g']))
    assert len(je) == 11 and all(len(v) == 2 for v in je.values())
    assert sorted(je[(22, 'loesung_parameter')]) == sorted(je[(68, 'umlaufsinn')]) == [(2, 'einkleidung'), (3, 'transfer')]
    assert all(v == [(2, 'einkleidung')] * 2 for k, v in je.items() if k not in ((22, 'loesung_parameter'), (68, 'umlaufsinn')))
    # Themen-Dateien: Bestand unverändert, die neuen Aufgaben am Ende
    for e in N.EINHEITEN:
        alt = json.loads(subprocess.run(['git', 'show', f'{BASIS}:inhalte/themen/{N.THEMA[e]}.json'], capture_output=True, text=True, cwd=str(WURZEL), check=True).stdout)
        neu = json.loads((WURZEL / 'inhalte/themen' / f'{N.THEMA[e]}.json').read_text(encoding='utf-8'))
        soll = [G.themen_eintrag(a) for a in A if a['e'] == e]
        assert neu['aufgaben'][:len(alt['aufgaben'])] == alt['aufgaben'] and neu['aufgaben'][len(alt['aufgaben']):] == soll, N.THEMA[e]
        assert {k: v for k, v in neu.items() if k != 'aufgaben'} == {k: v for k, v in alt.items() if k != 'aufgaben'}
    print(f'Teil 1: Abfrage nur lesend und aktuell, 36 Paket-Dateien aktuell (größte {max(len(t.encode("utf-8")) for t in P.values())} Bytes), Probe/Einspielen nur in v_probe verschieden, '
          f'kein EXCEPTION-Block, {len(A)} Aufgaben, 74 Fehlbilder, Regeln im Katalog, Nachweis aktuell, 9 Themen-Dateien ergänzt, Abbruch ohne Bindung')


def q1(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def lit(s):
    return '$l$' + s + '$l$'


def bestand(e):
    return json.loads(subprocess.run(['git', 'show', f'{BASIS}:inhalte/themen/{N.THEMA[e]}.json'], capture_output=True, text=True, cwd=str(WURZEL), check=True).stdout)


def aufbauen(pg):
    pg.sql(H.DDL)
    pg.sql("drop table schule.testsitzung; create table schule.testsitzung (id bigint generated by default as identity primary key, lernender_id bigint, einheit_id bigint, aufgaben bigint[], art text, status text);")
    pg.sql((WURZEL / 'tools/tests/sachaufgaben13_funktionen.sql').read_text(encoding='utf-8'))
    # Regel-Funktionen der Sachaufgaben-Pflicht (Wortlaut: supabase/migrations/20261203_ft_s_form_takt.sql)
    pg.sql("""create function schule.aufgabe_anwenden(a schule.aufgabe) returns boolean language sql immutable set search_path to '' as $f$
  select coalesce(a.typ in ('einkleidung', 'transfer', 'pruefung'), false); $f$;
create function schule.karte_anwenden_noetig(p_einheit bigint, p_lz text) returns boolean language sql stable set search_path to '' as $f$
  select exists (select 1 from schule.aufgabe a where a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben and schule.aufgabe_zaehlt(a) and schule.aufgabe_anwenden(a)); $f$;""")
    pg.sql("insert into schule.thema (id, schluessel) values (500, 'fremd'); insert into schule.einheit (id, thema_id, version, status, inhalt) values (500, 500, 1, 'geprueft', '{}');")
    for e in N.EINHEITEN:
        d = bestand(e)
        pg.sql(f"insert into schule.thema (id, schluessel) values ({d['thema_id']}, '{N.THEMA[e]}');"
               f"insert into schule.einheit (id, thema_id, version, status, inhalt) values ({e}, {d['thema_id']}, 1, 'freigegeben', {lit(json.dumps(d['inhalt'], ensure_ascii=False))}::jsonb);")
        zeilen = []
        for i, a in enumerate(d['aufgaben']):
            art = {'uebung': 'uebung', 'bonus': 'uebung', 'test': 'blocktest'}.get(a['p'], 'nachtest')
            zeilen.append(f"({e}, {d['thema_id']}, {lit(a['t'])}, '{art}', {a['s']}, {lit(a['l'])}, '{a['y']}', {lit(json.dumps(a['f'], ensure_ascii=False))}::jsonb, "
                          f"{('null' if 'a' not in a else lit(json.dumps(a['a'], ensure_ascii=False)) + '::jsonb')}, {lit(json.dumps(a['o'], ensure_ascii=False))}::jsonb, "
                          f"{('null' if not a.get('h') else lit(a['h']))}, {lit(a['w'])}, {1000 + i}, '{a['p']}', true, {('null' if not a.get('g') else lit(a['g']))})")
        pg.sql("insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, reihenfolge, pool, freigegeben, typ) values\n"
               + ',\n'.join(zeilen) + ';')
    # etwas Umfeld: fremde Einheit mit Regel und Fehlbild, ein Kind mit Versuch und Kartenstand auf einer alten Aufgabe
    pg.sql("""insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (500, 500, 'x', 'uebung', 1, 'x', 'zahl', '{"text": "fremd"}', '{"wert": 1}', 1, 'uebung');
insert into schule.aufgabe_regel select id, 'rr.plusminus' from schule.aufgabe where einheit_id = 500;
insert into schule.aufgabe_fehlbild select id, 1, 'zahl', null, '2', 'fb', null, null, now() from schule.aufgabe where einheit_id = 500;
insert into schule.lernender values (1, 'Testkind', 7, 'gym_by', true);
insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 1, min(id), true, now() from schule.aufgabe where einheit_id = 58;
insert into schule.karte_stand values (1, 58, 'beweis', 2, 2, 0, false);
insert into schule.etappe_text values (45, 'beweis', 'kann', now());""")
    # Rolle ohne Superuser-Recht für die Pakete
    pg.sql("""create role sa13 nosuperuser nocreatedb nocreaterole; grant usage on schema schule to sa13; grant all on all tables in schema schule to sa13;
grant all on all sequences in schema schule to sa13; grant execute on all functions in schema schule to sa13;""")


def alles(pg):
    tabs = q1(pg, "select relname from pg_class where relnamespace = 'schule'::regnamespace and relkind = 'r' order by 1;").split()
    return {t: q1(pg, f"select md5(coalesce(string_agg(x::text, '|' order by x::text), '')) from schule.{t} x;") for t in tabs}


def bindung(pg, tmp):
    d = json.loads(q1(pg, N.ABF.read_text(encoding='utf-8')))
    p = tmp / 'bindung.json'
    p.write_text(json.dumps(d), encoding='utf-8')
    return p


def pakete_neu(pg, tmp):
    return {n[len('sachaufgaben13_'):-4]: t for n, t in N.pakete(bindung(pg, tmp))}


def run(pg, paket, vor='', erwartet=None, rolle=True):
    assert '$rbpaketinhalt$' not in paket
    f = Path(pg.dir) / 'y.sql'
    kopf = 'set role sa13; select 1 / (not rolsuper)::int from pg_roles where rolname = current_user;' if rolle else ''
    f.write_text(f"{kopf}\nbegin; set local statement_timeout = '120s'; {vor}\ndo $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;\ncommit;", encoding='utf-8')
    f.chmod(0o644)
    p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-f', str(f)], capture_output=True, text=True)
    if erwartet is None:
        assert p.returncode == 0, '\n'.join(l[:700] for l in p.stderr.splitlines() if 'ERROR' in l or 'DETAIL' in l or l.startswith('LINE') or 'CONTEXT' in l)
    else:
        assert p.returncode != 0 and re.search(r'ERROR:  [^\n]*' + re.escape(erwartet), p.stderr), (erwartet, '\n'.join(l[:500] for l in p.stderr.splitlines() if 'ERROR' in l or 'DETAIL' in l))
    return p.stdout + p.stderr


def offen(pg, e, sql):
    """Änderung an Aufgaben einer freigegebenen Einheit (Schutz-Auslöser): Status kurz auf geprueft."""
    pg.sql(f"update schule.einheit set status = 'geprueft' where id = {e}; {sql} update schule.einheit set status = 'freigegeben' where id = {e};")


def inhalt_pruefen(pg, e):
    """Unabhängig von der Prüfung im Paket: jede neue Zeile gegen die Python-Daten; Platz vorn in Etappe und Stufe; Fehlbilder und Lösung mit den Bewertungsfunktionen."""
    tid = bestand(e)['thema_id']
    for a in [a for a in G.aufgaben() if a['e'] == e]:
        r = json.loads(q1(pg, f"select to_jsonb(a) from schule.aufgabe a where einheit_id = {e} and reihenfolge = {a['r']} and pool = 'uebung';"))
        assert r['freigegeben'] is True and r['stufe'] == a['s'] and r['variante_gruppe'] == a['l'] and r['teilfaehigkeit'] == a['t'] and r['antworttyp'] == a['y'], a['f']['text']
        assert r['frage'] == a['f'] and r['loesung'] == a['o'] and r['antworten'] == a.get('a') and r['loesungsweg'] == a['w'] and r['tipp'] == a['h'] and r['typ'] == a['g']
        assert r['art'] == 'uebung' and r['thema_id'] == tid and r['punkte_max'] == 1 and r['zaehlt'] is None and r['form'] is None and r['expedition_id'] is None
        assert q1(pg, f"select regel from schule.aufgabe_regel where aufgabe_id = {r['id']};") == a['rg']
        fbs = json.loads(q1(pg, f"select coalesce(jsonb_agg(jsonb_build_array(art, luecke, wert, beschreibung, fehlbild, regel) order by nr), '[]') from schule.aufgabe_fehlbild where aufgabe_id = {r['id']};"))
        assert fbs == a['fb'], (fbs, a['fb'])
        # Reihenfolge, wie der Server die Übungen liefert (einheit_lesen_intern: order by stufe nulls last, reihenfolge): die neuen stehen in Etappe und Stufe vor allen bisherigen
        erste = q1(pg, f"select string_agg(a.id::text, ',' order by a.reihenfolge, a.id) from (select * from schule.aufgabe where einheit_id = {e} and pool = 'uebung' and freigegeben "
                       f"and variante_gruppe = '{a['l']}' and stufe = {a['s']} order by reihenfolge, id limit 2) a;").split(',')
        neu_ids = q1(pg, f"select string_agg(id::text, ',') from schule.aufgabe a where {N.wo_neu(e)};").split(',')
        n_neu = len([b for b in G.aufgaben() if b['e'] == e and b['l'] == a['l'] and b['s'] == a['s']])
        assert set(erste[:n_neu]) <= set(neu_ids) and str(r['id']) in erste[:n_neu], (a['l'], a['s'], erste, neu_ids)
        # Lösung richtig, wie das Kind sie tippt (Dezimalkomma)
        ant = ({'wert': str(a['o']['wert']).replace('.', ',')} if a['y'] == 'zahl' else {'index': a['o']['index']} if a['y'] == 'auswahl' else {'werte': a['o']['werte']})
        res = json.loads(q1(pg, f"select schule.antwort_bewerten(a, {lit(json.dumps(ant))}::jsonb) from schule.aufgabe a where a.id = {r['id']};"))
        assert res == {'format_ok': True, 'richtig': True}, (a['f']['text'], res)
        for nr, f in enumerate(a['fb'], 1):
            if f[0] == 'zahl': ant = {'wert': f[2].replace('.', ',')}
            elif f[0] == 'index': ant = {'index': int(f[2])}
            else: ant = {'werte': [int(f[2]) if i + 1 == f[1] else v for i, v in enumerate(a['o']['werte'])]}
            res = json.loads(q1(pg, f"select jsonb_build_object('b', schule.antwort_bewerten(a, {lit(json.dumps(ant))}::jsonb), 'nr', schule.fehlbild_finden(a, {lit(json.dumps(ant))}::jsonb)) from schule.aufgabe a where a.id = {r['id']};"))
            assert res['b']['format_ok'] is True and res['b']['richtig'] is False and res['nr'] == nr, (a['f']['text'], f, res)


def sach(pg):
    """je Einheit und Etappe: Zahl der freigegebenen, zählenden Sachaufgaben nach Stufe (wie die Regel sie zählt)"""
    return json.loads(q1(pg, "select jsonb_object_agg(k, v) from (select a.einheit_id || '/' || a.variante_gruppe k, jsonb_build_array(count(*) filter (where a.stufe = 1), count(*) filter (where a.stufe = 2), "
                             "count(*) filter (where a.stufe = 3)) v from schule.aufgabe a where a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a) and schule.aufgabe_anwenden(a) "
                             f"and a.einheit_id in ({', '.join(map(str, N.EINHEITEN))}) group by 1) q;"))


def teil2(tmp):
    pg = T.PG(T.pg_bin())
    try:
        aufbauen(pg)
        P = pakete_neu(pg, tmp)
        vor = alles(pg)
        s0 = sach(pg)
        nfb = {e: sum(len(x['fb']) for x in N.zeilen(e)) for e in N.EINHEITEN}
        for e in N.EINHEITEN:
            n = len(N.zeilen(e))
            a0 = alles(pg)
            out = run(pg, P[f'e{e}_probe'], erwartet='PROBELAUF bestanden')
            assert alles(pg) == a0 and f'"aufgabe": {n}' in out and f'"aufgabe_fehlbild": {nfb[e]}' in out and '"zustand_vorher": "alt"' in out, out[-600:]
            run(pg, P[f'e{e}_ruecknahme'])                                  # Rücknahme im alten Zustand: nichts zu tun
            assert alles(pg) == a0
            out = run(pg, P[f'e{e}_einspielen'])
            a1 = alles(pg)
            assert f'"aufgabe": {n}' in out and f'"freigegeben": {n}' in out and {t for t in a0 if a0[t] != a1[t]} == {'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild'}, out[-600:]
            assert q1(pg, f"select count(*) from schule.aufgabe a where {N.wo_neu(e)};") == str(n)
            inhalt_pruefen(pg, e)
            out = run(pg, P[f'e{e}_einspielen'])                            # zweiter Lauf: nichts schreiben
            assert alles(pg) == a1 and '"zustand_vorher": "neu"' in out and '"schreibzeilen_je_tabelle": {}' in out, out[-600:]
            out = run(pg, P[f'e{e}_probe'], erwartet='PROBELAUF bestanden')
            assert alles(pg) == a1
            out = run(pg, P[f'e{e}_ruecknahme_probe'], erwartet='PROBELAUF bestanden')
            assert alles(pg) == a1 and '"einheit": 1' in out
            run(pg, P[f'e{e}_ruecknahme'])
            assert alles(pg) == a0, f'Einheit {e}: Rücknahme nicht md5-gleich'
            run(pg, P[f'e{e}_ruecknahme'])
            assert alles(pg) == a0
        assert alles(pg) == vor
        # alle neun in umgekehrter Reihenfolge einspielen (unabhängig voneinander), Wirkung auf die Regel, dann alle zurück
        for e in reversed(N.EINHEITEN): run(pg, P[f'e{e}_einspielen'])
        s1 = sach(pg)
        soll = {'22/loesung_parameter': (1, 1), '68/umlaufsinn': (1, 1), '58/beweis': (2, 0), '49/uhr': (2, 0), '50/zeit': (2, 0), '51/kommaschreibweise': (2, 0), '54/winkelhalbierende': (2, 0),
                '7/dreisatz': (2, 0), '30/lage': (2, 0), '30/pyramide': (2, 0), '58/umkreis_inkreis': (2, 0)}
        for k in set(s0) | set(s1):
            d2, d3 = soll.get(k, (0, 0))
            alt = s0.get(k, [0, 0, 0])
            assert s1.get(k, [0, 0, 0]) == [alt[0], alt[1] + d2, alt[2] + d3], (k, s0.get(k), s1.get(k))
        for k in soll:
            e, lz = k.split('/')
            assert q1(pg, f"select schule.karte_anwenden_noetig({e}, '{lz}');") == 't' and s1[k][1] >= 2, k
        assert q1(pg, "select count(*) from schule.aufgabe where einheit_id <> 500;") == str(int(q1(pg, "select count(*) from schule.aufgabe where einheit_id = 500;")) - 1 + 22 + sum(len(bestand(e)['aufgaben']) for e in N.EINHEITEN))
        for e in N.EINHEITEN: run(pg, P[f'e{e}_ruecknahme'])
        assert alles(pg) == vor
        print('Teil 2a: neun Pakete je Probe, Einspielen, zweiter Lauf, Rücknahme-Probe, Rücknahme, zweite Rücknahme (als Rolle ohne Superuser-Recht); nach der Rücknahme md5-gleich in allen Tabellen; '
              'neue Aufgaben vorn in Etappe und Stufe; 74 Fehlbilder falsch und eindeutig erkannt, 22 Lösungen richtig; je Etappe danach mindestens 2 Sachaufgaben auf Stufe 2')
        # ---------------- Abbrüche (Einheit 58 mit vier Aufgaben; Einheit 68 mit Plätzen 0 und −1)
        e = 58
        ein, rueck = P['e58_einspielen'], P['e58_ruecknahme']
        a0 = alles(pg)
        run(pg, ein, vor="insert into schule.regel values ('x_test', '1', null);", erwartet='Transaktions-ID schon vergeben')
        assert alles(pg) == a0
        # fremde Änderung an einer alten Aufgabe der Einheit
        offen(pg, e, "update schule.aufgabe set tipp = 'anders' where id = (select min(id) from schule.aufgabe where einheit_id = 58 and pool = 'uebung');")
        run(pg, ein, erwartet='Ausgangszustand weicht von der Bindung ab (Teile: aufgabe)')
        offen(pg, e, "update schule.aufgabe set tipp = null where id = (select min(id) from schule.aufgabe where einheit_id = 58 and pool = 'uebung') and tipp = 'anders';")
        a_neu = alles(pg)
        if a_neu != a0:   # der alte Tipp war nicht leer: Bestand neu aufnehmen statt raten
            P = pakete_neu(pg, tmp); ein, rueck = P['e58_einspielen'], P['e58_ruecknahme']; a0 = a_neu
        # Platz in einem anderen Pool belegt (fällt schon an der Bindung auf) und im Pool uebung (gemischter Zustand)
        pg.sql("insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (58, 45, 'beweis', 'nachtest', 2, 'beweis', 'zahl', '{\"text\": \"belegt\"}', '{\"wert\": 1}', 334, 'sicherung');")
        run(pg, ein, erwartet='Ausgangszustand weicht von der Bindung ab (Teile: aufgabe)')
        P2 = pakete_neu(pg, tmp)                                              # selbst mit neuer Bindung: der Platz ist belegt
        run(pg, P2['e58_einspielen'], erwartet='Platz schon belegt (334)')
        offen(pg, e, "delete from schule.aufgabe where einheit_id = 58 and frage->>'text' = 'belegt';")
        pg.sql("insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (58, 45, 'beweis', 'uebung', 2, 'beweis', 'zahl', '{\"text\": \"belegt\"}', '{\"wert\": 1}', 334, 'uebung');")
        run(pg, ein, erwartet='1 von 4 Plätzen belegt (gemischter Zustand)')
        run(pg, rueck, erwartet='1 von 4 Plätzen belegt (gemischter Zustand)')
        offen(pg, e, "delete from schule.aufgabe where einheit_id = 58 and frage->>'text' = 'belegt';")
        # Platz nicht mehr vorn: eine bestehende freigegebene Übung derselben Etappe und Stufe liegt davor
        offen(pg, e, "update schule.aufgabe set reihenfolge = 300 where id = (select min(id) from schule.aufgabe where einheit_id = 58 and pool = 'uebung' and variante_gruppe = 'beweis' and stufe = 2);")
        P2 = pakete_neu(pg, tmp)
        run(pg, P2['e58_einspielen'], erwartet='Platz liegt nicht vor den bestehenden Übungen der Etappe und Stufe (334, 335)')
        offen(pg, e, "update schule.aufgabe set reihenfolge = 1000 + (select count(*) from schule.aufgabe b where b.einheit_id = 58 and b.id < schule.aufgabe.id) where einheit_id = 58 and reihenfolge = 300;")
        assert alles(pg) == a0
        # fremde Aufgabe gleichen Textes
        t0 = G.aufgaben()[2]['f']['text']
        pg.sql(f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (58, 45, 'beweis', 'uebung', 2, 'beweis', 'zahl', jsonb_build_object('text', {lit(t0)}), '{{\"wert\": 1}}', 9999, 'uebung');")
        P2 = pakete_neu(pg, tmp)
        run(pg, P2['e58_einspielen'], erwartet='fremde Aufgabe gleichen Textes in Einheit 58')
        offen(pg, e, "delete from schule.aufgabe where einheit_id = 58 and reihenfolge = 9999;")
        assert alles(pg) == a0
        # Einheit nicht freigegeben
        pg.sql("update schule.einheit set status = 'geprueft' where id = 58;")
        run(pg, ein, erwartet='Ausgangszustand weicht von der Bindung ab')
        pg.sql("update schule.einheit set status = 'freigegeben' where id = 58;")
        # geänderte Bewertungsfunktion, neuer Auslöser
        src = q1(pg, "select pg_get_functiondef(p.oid) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname = 'fehlbild_probeantwort';")
        pg.sql(src.replace("when 'index' then", "when 'index'  then"))
        run(pg, ein, erwartet='Ausgangszustand weicht von der Bindung ab (Teile: funktionen)')
        pg.sql(src)
        pg.sql("create function schule.sa13_t() returns trigger language plpgsql as $f$ begin return new; end $f$; create trigger sa13_t before insert on schule.aufgabe for each row execute function schule.sa13_t();")
        run(pg, ein, erwartet='Ausgangszustand weicht von der Bindung ab (Teile: trigger)')
        pg.sql("drop trigger sa13_t on schule.aufgabe; drop function schule.sa13_t();")
        assert alles(pg) == a0
        # eingespielt, dann: neue Zeile verändert -> weder zweiter Lauf noch Rücknahme; neue Aufgabe benutzt -> keine Rücknahme
        run(pg, ein)
        a1 = alles(pg)
        offen(pg, e, "update schule.aufgabe set loesungsweg = loesungsweg || ' ' where einheit_id = 58 and pool = 'uebung' and reihenfolge = 335;")
        run(pg, ein, erwartet='Zeilen (Aufgaben, Regel, Fehlbilder) weichen vom Paket ab')
        run(pg, rueck, erwartet='Zeilen (Aufgaben, Regel, Fehlbilder) weichen vom Paket ab')
        offen(pg, e, "update schule.aufgabe set loesungsweg = rtrim(loesungsweg) where einheit_id = 58 and pool = 'uebung' and reihenfolge = 335;")
        offen(pg, e, "update schule.aufgabe_fehlbild set wert = '36' where nr = 1 and aufgabe_id = (select id from schule.aufgabe where einheit_id = 58 and pool = 'uebung' and reihenfolge = 335);")
        run(pg, rueck, erwartet='Zeilen (Aufgaben, Regel, Fehlbilder) weichen vom Paket ab')
        offen(pg, e, "update schule.aufgabe_fehlbild set wert = '35' where nr = 1 and aufgabe_id = (select id from schule.aufgabe where einheit_id = 58 and pool = 'uebung' and reihenfolge = 335);")
        assert alles(pg) == a1
        pg.sql("insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 1, id, true, now() from schule.aufgabe where einheit_id = 58 and pool = 'uebung' and reihenfolge = 332;")
        run(pg, rueck, erwartet='die neuen Aufgaben sind schon benutzt (schule.versuch.aufgabe_id: 1)')
        pg.sql("delete from schule.versuch where aufgabe_id = (select id from schule.aufgabe where einheit_id = 58 and pool = 'uebung' and reihenfolge = 332);")
        pg.sql("insert into schule.testsitzung (lernender_id, einheit_id, aufgaben, art, status) select 1, 58, array[id], 'blocktest', 'laeuft' from schule.aufgabe where einheit_id = 58 and pool = 'uebung' and reihenfolge = 333;")
        run(pg, rueck, erwartet='die neuen Aufgaben sind schon benutzt (testsitzung.aufgaben)')
        pg.sql("delete from schule.testsitzung;")
        run(pg, rueck)
        assert alles(pg) == a0
        # Einheit 68: Plätze 0 und −1
        run(pg, P['e68_einspielen'])
        assert q1(pg, "select string_agg(reihenfolge || ':' || stufe || ':' || typ, ' ' order by reihenfolge) from schule.aufgabe where einheit_id = 68 and reihenfolge < 1;") == '-1:3:transfer 0:2:einkleidung'
        run(pg, P['e68_ruecknahme'])
        assert alles(pg) == a0
        # dasselbe Paket als Superuser (Rolle postgres) verhält sich gleich
        run(pg, P['e7_einspielen'], rolle=False); run(pg, P['e7_ruecknahme'], rolle=False)
        assert alles(pg) == a0
        print('Teil 2b: Abbrüche geprüft (Transaktions-ID, fremde Änderung, belegter Platz, gemischter Zustand, Platz nicht vorn, gleicher Text, Einheit nicht freigegeben, Funktion, Auslöser, '
              'veränderte neue Zeile, verändertes Fehlbild, benutzte neue Aufgabe in versuch und testsitzung); Plätze 0 und −1 in Einheit 68')
    finally:
        pg.ende()


def main():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        teil1(tmp)
        if not T.pg_bin():
            print('Teil 2 ÜBERSPRUNGEN: kein lokaler Postgres gefunden – Pakete NICHT getestet'); return 1
        teil2(tmp)
    print('OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
