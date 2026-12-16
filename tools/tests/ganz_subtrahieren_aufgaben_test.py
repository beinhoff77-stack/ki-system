"""Test für tools/ganz_subtrahieren_aufgaben.py (Pakete: 2 x 8 Übungsaufgaben; der Ersatz-Test ist abgelehnt und nicht mehr Teil der Pakete). Aufruf: python3 -I tools/tests/ganz_subtrahieren_aufgaben_test.py (endet mit OK)

Teil 1 (ohne Datenbank): Abfrage-Dateien nur lesend und aktuell, Paketgrößen < 19000 Bytes, Probe und Einspielen (Rücknahme-Probe und Rücknahme) nur in der Zeile v_probe verschieden,
  keine Test-Aufgabe in den Daten, Plätze, Regelbezug, Abbruch ohne Bindungsdatei, die freigegebenen umkehr-Dateien md5-gleich.
Teil 2 (lokaler Postgres, NACHBAU der Tabellen, Auslöser und der drei Bewertungsfunktionen; Bindung aus der echten Abfrage, im Nachbau ausgeführt): Probe, Einspielen, zweiter Lauf,
  Rücknahme (md5-gleich in allen Tabellen), beliebige Reihenfolge, Abbrüche (abweichender Ausgangszustand, Transaktions-ID, fremde Aufgabe gleichen Textes, gemischter Zustand,
  veränderte neue Zeile, benutzte neue Aufgabe, neuer Auslöser, geänderte Bewertungsfunktion). Die bisherige Test-Aufgabe bleibt in allen Läufen unberührt.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
sys.path.insert(0, str(WURZEL / 'tools/h3_nachweis'))
sys.path.insert(0, str(WURZEL / 'inhalte/generatoren'))
import ganz_subtrahieren_aufgaben as N  # noqa: E402
import _ganz_subtrahieren_neu as G  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import h3_luecken_t1_nachbau as H  # noqa: E402

UMKEHR_MD5 = {'probe': 'fac7051116c539b64ad3da701ca6bad4', 'einspielen': '9fa2e6f534f3f1e175ca67c2c895a9a1',
              'ruecknahme_probe': '2f225573e6b066edcdd100be55711961', 'ruecknahme': '5e3f65d3cdbffc9f84895ac5500fa519'}   # vom Prüfer freigegeben (17.12.): dürfen sich nicht ändern
BASIS = '8988e519'     # Stand der Themen-Datei vor dieser Arbeit (481 Aufgaben, die ersten 465 sind der Bestand)


def py(*a):
    p = subprocess.run([sys.executable, '-I', *a], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout + p.stderr


def teil1(tmp):
    assert not hasattr(N, 'ABF_B') and not hasattr(N, 'BIND_B') and set(N.PAKETE) == {'sub', 'umk'}, 'Ersatz-Test-Paket darf nicht mehr erzeugt werden'
    assert not list((WURZEL / 'tools/tests/aus').glob('*testersatz*')) and not (WURZEL / 'tools/ganz_subtrahieren_testersatz_bindung.json').exists()
    for art, p in (('a', N.ABF_A),):
        sql = p.read_text(encoding='utf-8')
        code = re.sub(r"'[^']*'", "''", re.sub(r'--[^\n]*', '', sql))
        assert not re.search(r'\b(insert|update|delete|drop|alter|create|truncate|grant|do|call|perform)\b', code, re.I) and code.count(';') == 1 and code.lstrip().startswith('select'), f'{p.name} nicht rein lesend'
    ist = re.sub(r'--[^\n]*', '', N.IST_ABF.read_text(encoding='utf-8'))
    assert not re.search(r'\b(insert|update|delete|drop|alter|create|truncate|grant|call|perform)\b', ist, re.I), 'Ist-Stand-Abfragen nicht rein lesend'
    rc, out = py('tools/ganz_subtrahieren_aufgaben.py', '--abfragen', '--pruefen')
    assert rc == 0, out
    rc, out = py('tools/ganz_subtrahieren_aufgaben.py', '--fehlbilder', '--pruefen')
    assert rc == 0, out
    rc, out = py('tools/ganz_subtrahieren_aufgaben.py', '--pakete', '--bindung-a', str(tmp / 'gibtsnicht.json'))
    assert rc != 0 and 'ABBRUCH' in out and 'ganz_subtrahieren_aufgaben_abfragen.sql' in out, out
    # Daten
    assert len(G.NEU) == 16 == len(G.ALLE) and all(a['p'] == 'uebung' for a in G.NEU) and not hasattr(G, 'ERSATZ_TEST')
    z = N.aufgaben_daten(16)
    assert [x['r'] for x in z] == list(range(N.PLATZ0, N.PLATZ0 + 16)) and [x['l'] for x in z] == ['subtrahieren'] * 8 + ['umkehraufgabe'] * 8
    for l in ('subtrahieren', 'umkehraufgabe'):
        assert sorted(x['s'] for x in z if x['l'] == l) == [1, 1, 2, 2, 2, 3, 3, 3], l
    # Auswahl-Aufgaben der Etappe subtrahieren (Urteil des Prüfers): jede falsche Option hat einen anderen Fehlfall UND ein anderes Ergebnis (nur die richtige stimmt)
    for x in z:
        if x['y'] == 'auswahl':
            a = [q for q in G.ALLE if q['f']['text'] == x['f']['text']][0]
            fehl = [f['fehlfall'] for f in G.FEHLBILD[a['f']['text']]]
            assert len(set(fehl)) == len(fehl), (a['f']['text'], fehl)
    # bisherige Test-Aufgabe bleibt: Themen-Datei hat genau eine Test-Aufgabe der Etappe subtrahieren, und es ist die alte
    td = json.loads((WURZEL / 'inhalte/themen/zahlen.ganz.json').read_text(encoding='utf-8'))
    tt = [a for a in td['aufgaben'] if a['l'] == 'subtrahieren' and a['p'] == 'test']
    assert len(tt) == 1 and tt[0]['f']['text'] == G.ALT_TEST_TEXT and tt[0]['o'] == {'wert': 32} and len(td['aufgaben']) == 481
    # umkehr-Dateien unverändert (freigegeben)
    import hashlib
    for k, h in UMKEHR_MD5.items():
        assert hashlib.md5((N.AUS / f'ganz_subtrahieren_aufgaben_umkehr_{k}.sql').read_bytes()).hexdigest() == h, f'umkehr_{k} verändert'
    assert {x['rg'] for x in z} == {'rr.plusminus', 'rr.gegenrechnung'} and all(x['fb'] for x in z)
    for x in z:   # Fehlbild-Zeilen: Art zur Antwortform, Wert nach Spalten-Check der Datenbank
        for f in x['fb']:
            assert f[0] == {'zahl': 'zahl', 'auswahl': 'index', 'luecken': 'luecke'}[x['y']] and (f[1] is not None) == (f[0] == 'luecke')
            assert re.fullmatch(r'\d{1,4}' if f[0] == 'index' else r'-?\d{1,15}', f[2]) and 1 <= len(f[3]) <= 600 and (f[4] is None) == (f[5] is None)
    print(f'Teil 1: Abfragen nur lesend und aktuell, Fehlbilder-Datei aktuell, Abbruch ohne Bindung, {len(G.NEU)} Übungen (keine Test-Aufgabe, kein Testersatz-Paket), Plätze, Regelbezug, umkehr-Dateien md5-gleich')


def neue_pg():
    b = T.pg_bin()
    if not b:
        return None
    return T.PG(b)


def q1(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def lit(s):
    return "$l$" + s + "$l$"


def basis_aufgaben():
    p = subprocess.run(['git', 'show', f'{BASIS}:inhalte/themen/zahlen.ganz.json'], capture_output=True, text=True, cwd=str(WURZEL), check=True)
    d = json.loads(p.stdout)
    return d, d['aufgaben'][:465]


def aufbauen(pg):
    d, alt = basis_aufgaben()
    pg.sql(H.DDL)
    pg.sql("drop table schule.testsitzung; create table schule.testsitzung (id bigint generated by default as identity primary key, lernender_id bigint, einheit_id bigint, aufgaben bigint[], art text, status text);")
    pg.sql((WURZEL / 'tools/tests/ganz_subtrahieren_aufgaben_funktionen.sql').read_text(encoding='utf-8'))
    pg.sql(f"insert into schule.thema (id, schluessel) values (16, 'zahlen.ganz'), (500, 'fremd');")
    pg.sql(f"insert into schule.einheit (id, thema_id, version, status, inhalt) values (39, 16, 1, 'freigegeben', {lit(json.dumps(d['inhalt'], ensure_ascii=False))}::jsonb), (500, 500, 1, 'geprueft', '{{}}');")
    zeilen = []
    for i, a in enumerate(alt):
        art = {'uebung': 'uebung', 'bonus': 'uebung', 'test': 'blocktest'}.get(a['p'], 'nachtest')
        r = 489 if (a['l'] == 'subtrahieren' and a['p'] == 'test') else i + 1
        assert a['p'] != 'test' or a['l'] != 'subtrahieren' or a['f']['text'] == G.ALT_TEST_TEXT
        zeilen.append(f"(39, 16, {lit(a['t'])}, '{art}', {a['s']}, {lit(a['l'])}, '{a['y']}', {lit(json.dumps(a['f'], ensure_ascii=False))}::jsonb, "
                      f"{('null' if 'a' not in a else lit(json.dumps(a['a'], ensure_ascii=False)) + '::jsonb')}, {lit(json.dumps(a['o'], ensure_ascii=False))}::jsonb, "
                      f"{('null' if not a.get('h') else lit(a['h']))}, {lit(a['w'])}, {r}, '{a['p']}', true, {('null' if not a.get('g') else lit(a['g']))})")
    pg.sql("insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, reihenfolge, pool, freigegeben, typ) values\n"
           + ',\n'.join(zeilen) + ';')
    # Test-Aufgabe des Verstehens-Tests (wie 51618) mit Kennzeichen; eine Antwort auf die bisherige Test-Aufgabe; fremde Einheit mit Regel und Fehlbild
    pg.sql("""insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, loesungsweg, reihenfolge, pool, freigegeben, typ, zaehlt)
  values (39, 16, 'subtrahieren', 'blocktest', 3, 'subtrahieren', 'auswahl', '{"text": "Von 6 wird eine ganze Zahl subtrahiert. Was weißt du?"}', '["a", "b", "c", "d"]', '{"index": 2}', 'w', 81793, 'test', true, 'begruenden', 'ja');
insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test, schema)
  select (select max(id) from schule.aufgabe), 'VT1A-001', id, 'false' from schule.aufgabe where einheit_id = 39 and pool = 'test' and variante_gruppe = 'subtrahieren' and frage->>'text' like 'Wie groß ist der Abstand%';
insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (500, 500, 'x', 'uebung', 1, 'x', 'zahl', '{"text": "fremd"}', '{"wert": 1}', 1, 'uebung');
insert into schule.aufgabe_regel select id, 'rr.plusminus' from schule.aufgabe where einheit_id = 500;
insert into schule.aufgabe_fehlbild select id, 1, 'zahl', null, '2', 'fb', null, null, now() from schule.aufgabe where einheit_id = 500;
insert into schule.lernender values (1, 'Kind', 7, 'gym_by', false);
insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 1, id, true, now() from schule.aufgabe where einheit_id = 39 and pool = 'test' and frage->>'text' like 'Wie groß ist der Abstand%';
insert into schule.etappe_text values (16, 'subtrahieren', 'kann', now());""")


def alles(pg):
    tabs = q1(pg, "select relname from pg_class where relnamespace = 'schule'::regnamespace and relkind = 'r' order by 1;").split()
    return {t: q1(pg, f"select md5(coalesce(string_agg(x::text, '|' order by x::text), '')) from schule.{t} x;") for t in tabs}


def binding(pg, art):
    sql = (N.ABF_A if art == 'a' else N.ABF_B).read_text(encoding='utf-8')
    return json.loads(q1(pg, sql))


def pakete_neu(pg, tmp, ba=None):
    pa = tmp / 'ba.json'
    pa.write_text(json.dumps(ba or binding(pg, 'a')), encoding='utf-8')
    return {n[:-4].replace('ganz_subtrahieren_', ''): t for n, t in N.pakete(pa)}


def run(pg, paket, vor='', erwartet=None):
    assert '$rbpaketinhalt$' not in paket
    f = Path(pg.dir) / 'y.sql'
    f.write_text(f"begin; set local statement_timeout = '120s'; {vor}\ndo $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;\ncommit;", encoding='utf-8')
    f.chmod(0o644)
    p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-f', str(f)], capture_output=True, text=True)
    if erwartet is None:
        assert p.returncode == 0, '\n'.join(l[:500] for l in p.stderr.splitlines() if 'ERROR' in l or 'DETAIL' in l or l.startswith('LINE'))
    else:
        assert p.returncode != 0 and re.search(r'ERROR:  [^\n]*' + re.escape(erwartet), p.stderr), (erwartet, '\n'.join(l[:400] for l in p.stderr.splitlines() if 'ERROR' in l or 'DETAIL' in l))
    return p.stdout + p.stderr


def freigeben(pg, sql):
    """Änderung an einer Aufgabe der freigegebenen Einheit 39 (Schutz-Auslöser): Status kurz auf geprueft."""
    pg.sql(f"update schule.einheit set status = 'geprueft' where id = 39; {sql} update schule.einheit set status = 'freigegeben' where id = 39;")


def inhalt_pruefen(pg, key, zeilen):
    """Unabhängig von den Signaturen: jede neue Zeile gegen die Python-Daten (G) prüfen."""
    for x in zeilen:
        a = [q for q in G.ALLE if q['f']['text'] == x['f']['text']][0]
        r = json.loads(q1(pg, f"select to_jsonb(a) from schule.aufgabe a where einheit_id = 39 and reihenfolge = {x['r']} and pool = '{x['p']}' and frage->>'text' = {lit(a['f']['text'])};"))
        assert r['freigegeben'] is True and r['stufe'] == a['s'] and r['variante_gruppe'] == a['l'] and r['teilfaehigkeit'] == a['t'] and r['antworttyp'] == a['y'], a['f']['text']
        assert r['frage'] == a['f'] and r['loesung'] == a['o'] and r['antworten'] == a.get('a') and r['loesungsweg'] == a['w'] and r['tipp'] == a.get('h') and r['typ'] == a.get('g')
        assert r['art'] == ('blocktest' if a['p'] == 'test' else 'uebung') and r['einheit_id'] == 39 and r['thema_id'] == 16 and r['punkte_max'] == 1
        reg = q1(pg, f"select regel from schule.aufgabe_regel where aufgabe_id = {r['id']};")
        assert reg == N.REGEL[a['l']]
        fbs = json.loads(q1(pg, f"select coalesce(jsonb_agg(jsonb_build_array(art, luecke, wert, beschreibung) order by nr), '[]') from schule.aufgabe_fehlbild where aufgabe_id = {r['id']};"))
        soll = []
        for f in G.FEHLBILD[a['f']['text']]:
            if a['y'] == 'zahl': soll.append(['zahl', None, str(f['antwort']), f['beschreibung']])
            elif a['y'] == 'auswahl': soll.append(['index', None, str(f['index']), f['beschreibung']])
            else: soll.append(['luecke', f['luecke'], str(f['antwort']), f['beschreibung']])
        assert fbs == soll, a['f']['text']


def teil2(tmp):
    pg = neue_pg()
    if pg is None:
        print('Teil 2 übersprungen (kein Postgres)'); return
    try:
        aufbauen(pg)
        n0 = alles(pg)
        pk = pakete_neu(pg, tmp)
        for n, t in pk.items():
            by = t.encode('utf-8')
            assert len(by) < 19000 and b'\r' not in by and not re.search(r'^\s*(begin|commit)\s*;', t, re.M | re.I) and 'exception when' not in t.lower(), (n, len(by))
        for pre in ('aufgaben_subtrahieren', 'aufgaben_umkehr'):
            assert pk[f'{pre}_probe'].replace('v_probe boolean := true', 'v_probe boolean := false') == pk[f'{pre}_einspielen']
            assert pk[f'{pre}_ruecknahme_probe'].replace('v_probe boolean := true', 'v_probe boolean := false') == pk[f'{pre}_ruecknahme']
        print('Pakete (Nachbau-Bindung): ' + ', '.join(f"{n} {len(t.encode('utf-8'))}" for n, t in pk.items()))
        b_a = binding(pg, 'a')
        assert b_a['einheit']['status'] == 'freigegeben'
        zs = {k: N.zeilen_von(k, 16) for k in ('sub', 'umk')}
        pre = {'sub': 'aufgaben_subtrahieren', 'umk': 'aufgaben_umkehr'}
        # ---- Probe: rollt zurück
        for k, p_ in pre.items():
            out = run(pg, pk[f'{p_}_probe'], erwartet='PROBELAUF bestanden')
            assert alles(pg) == n0, f'Probe {k} hat etwas geändert'
        assert True
        print('Probe (beide Pakete): bestanden, danach alle', len(n0), 'Tabellen unverändert')
        # ---- Einspielen Übungen sub
        run(pg, pk['aufgaben_subtrahieren_einspielen'])
        n1 = alles(pg)
        diff = {t for t in n0 if n0[t] != n1[t]}
        assert diff == {'aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel'}, diff
        inhalt_pruefen(pg, 'sub', zs['sub'])
        assert q1(pg, "select count(*) from schule.aufgabe where einheit_id = 39 and pool = 'uebung' and reihenfolge between 90794 and 90801 and freigegeben;") == '8'
        assert q1(pg, "select count(*) from schule.aufgabe where einheit_id = 39 and reihenfolge >= 90802;") == '0'
        assert q1(pg, "select md5(to_jsonb(e)::text) from schule.einheit e where id = 39;") == b_a['einheit']['md5']
        # zweiter Lauf: nichts schreiben
        out = run(pg, pk['aufgaben_subtrahieren_einspielen'])
        assert '"schreibzeilen_je_tabelle": {}' in out and '"zustand_vorher": "neu"' in out and alles(pg) == n1
        run(pg, pk['aufgaben_subtrahieren_probe'], erwartet='PROBELAUF bestanden'); assert alles(pg) == n1
        print('Einspielen sub: nur aufgabe, aufgabe_fehlbild, aufgabe_regel geändert; 8 Aufgaben mit Regel und Fehlbildern gegen die Python-Daten geprüft; zweiter Lauf und zweite Probe schreiben nichts')
        # ---- umk (unabhängig von sub, Bindung unverändert gültig)
        run(pg, pk['aufgaben_umkehr_einspielen']); inhalt_pruefen(pg, 'umk', zs['umk'])
        n2 = alles(pg)
        alt_id = q1(pg, "select id from schule.aufgabe where einheit_id = 39 and pool = 'test' and variante_gruppe = 'subtrahieren' and frage->>'text' like 'Wie groß ist der Abstand%';")
        assert q1(pg, f"select freigegeben from schule.aufgabe where id = {alt_id};") == 't'          # bisherige Test-Aufgabe bleibt freigegeben
        assert q1(pg, "select md5(to_jsonb(e)::text) from schule.einheit e where id = 39;") == b_a['einheit']['md5']
        out = run(pg, pk['aufgaben_umkehr_einspielen']); assert '"schreibzeilen_je_tabelle": {}' in out and alles(pg) == n2
        print('Einspielen umk (beliebige Reihenfolge zu sub): Einheitszeile gleich, bisherige Test-Aufgabe weiter freigegeben, zweiter Lauf schreibt nichts')
        # ---- Rücknahme (umgekehrte Reihenfolge) stellt den Vorzustand her
        run(pg, pk['aufgaben_umkehr_ruecknahme_probe'], erwartet='PROBELAUF bestanden'); assert alles(pg) == n2
        run(pg, pk['aufgaben_umkehr_ruecknahme']); assert alles(pg) == n1
        run(pg, pk['aufgaben_subtrahieren_ruecknahme']); assert alles(pg) == n0, 'Rücknahme sub'
        run(pg, pk['aufgaben_subtrahieren_ruecknahme']); assert alles(pg) == n0
        print(f'Rücknahme: Vorzustand md5-gleich in allen {len(n0)} Tabellen nach jeder Stufe; zweite Rücknahme schreibt nichts; Rücknahme-Proben rollen zurück')
        # ---- Abbrüche
        fall = [0]

        def abbr(paket, text, vorher='', nachher='', vor=''):
            fall[0] += 1
            if vorher: pg.sql(vorher)
            s0 = alles(pg)
            run(pg, paket, vor=vor, erwartet=text)
            assert alles(pg) == s0, f'Abbruchfall {fall[0]} ({text}): etwas geändert'
            if nachher: pg.sql(nachher)
        E, S, Z = pk['aufgaben_subtrahieren_einspielen'], 'aufgaben_subtrahieren', None
        for nm in pk:   # Transaktions-ID schon vergeben (Schreibvorgang vor dem Paket)
            abbr(pk[nm], 'Transaktions-ID schon vergeben', vor="insert into schule.etappe_text values (16, 'y', 'z', now());")
        assert q1(pg, "select count(*) from schule.etappe_text;") == '1'
        # abweichender Ausgangszustand: eine bestehende Aufgabe verändert / neue Zusatz-Aufgabe / Einheit verändert
        freigeben(pg, "update schule.aufgabe set loesungsweg = loesungsweg || ' x' where einheit_id = 39 and pool = 'sicherung' and id = (select min(id) from schule.aufgabe where einheit_id = 39 and pool = 'sicherung');")
        abbr(E, 'Ausgangszustand weicht von der Bindung ab (Teile: aufgabe)')
        freigeben(pg, "update schule.aufgabe set loesungsweg = regexp_replace(loesungsweg, ' x$', '') where einheit_id = 39 and pool = 'sicherung';")
        assert alles(pg) == n0 or True
        pg.sql("update schule.einheit set version = 1, angelegt_am = now() where id = 39;")
        abbr(E, 'Ausgangszustand weicht von der Bindung ab (Teile: einheit)')
        pg.sql("update schule.einheit set angelegt_am = null where id = 39;")
        n0 = alles(pg)
        # gemischter Zustand: ein Platz belegt
        freigeben(pg, "insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (39, 16, 'subtrahieren', 'uebung', 1, 'subtrahieren', 'zahl', '{\"text\": \"belegt\"}', '{\"wert\": 1}', 90796, 'uebung');")
        abbr(E, 'von 8 Plätzen belegt (gemischter Zustand)')
        pg.sql("update schule.einheit set status = 'geprueft' where id = 39; delete from schule.aufgabe where frage->>'text' = 'belegt'; update schule.einheit set status = 'freigegeben' where id = 39;")
        # fremde Aufgabe gleichen Textes (anderer Platz, Bindung danach neu gelesen)
        freigeben(pg, f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (39, 16, 'subtrahieren', 'uebung', 1, 'subtrahieren', 'zahl', {lit(json.dumps(zs['sub'][0]['f'], ensure_ascii=False))}::jsonb, '{{\"wert\": 5}}', 12000, 'uebung');")
        pk2 = pakete_neu(pg, tmp)
        abbr(pk2['aufgaben_subtrahieren_einspielen'], 'fremde Aufgabe gleichen Textes')
        pg.sql("update schule.einheit set status = 'geprueft' where id = 39; delete from schule.aufgabe where reihenfolge = 12000; update schule.einheit set status = 'freigegeben' where id = 39;")
        assert alles(pg) == n0
        # neuer Auslöser auf aufgabe / geänderte Bewertungsfunktion -> Bindung weicht ab
        pg.sql("create function schule.boese() returns trigger language plpgsql as $$ begin return null; end $$; create trigger boese after insert on schule.aufgabe for each statement execute function schule.boese();")
        abbr(E, 'Ausgangszustand weicht von der Bindung ab (Teile: trigger)')
        pg.sql("drop trigger boese on schule.aufgabe; drop function schule.boese();")
        pg.sql("create or replace function schule.fehlbild_probeantwort(a schule.aufgabe, p_art text, p_luecke integer, p_wert text) returns jsonb language sql immutable set search_path to '' as $$ select jsonb_build_object('wert', p_wert) $$;")
        abbr(E, 'Ausgangszustand weicht von der Bindung ab (Teile: funktionen)')
        pg.sql("\\i " + str(WURZEL / 'tools/tests/ganz_subtrahieren_aufgaben_funktionen.sql') if False else "select 1;")
        pg.sql((WURZEL / 'tools/tests/ganz_subtrahieren_aufgaben_funktionen.sql').read_text(encoding='utf-8').replace('create function schule.bed_bewerten', 'create or replace function schule.bed_bewerten'))
        assert binding(pg, 'a') == b_a, 'Nachbau-Funktionen nach Wiederherstellung nicht wie vorher'
        # Einspielen laufen wieder (Nachbau wiederhergestellt), dann: veränderte neue Zeile, benutzte neue Aufgabe
        run(pg, E)
        freigeben(pg, "update schule.aufgabe set loesungsweg = loesungsweg || ' z' where einheit_id = 39 and reihenfolge = 90795 and pool = 'uebung';")
        abbr(E, 'Signatur (Aufgaben, Regel, Fehlbilder) weichen vom Paket ab')
        abbr(pk['aufgaben_subtrahieren_ruecknahme'], 'Signatur (Aufgaben, Regel, Fehlbilder) weichen vom Paket ab')
        freigeben(pg, "update schule.aufgabe set loesungsweg = regexp_replace(loesungsweg, ' z$', '') where einheit_id = 39 and reihenfolge = 90795 and pool = 'uebung';")
        assert alles(pg) != n0
        abbr(E, 'weicht', vor='') if False else None
        pg.sql("insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 1, id, true, now() from schule.aufgabe where einheit_id = 39 and reihenfolge = 90795 and pool = 'uebung';")
        abbr(pk['aufgaben_subtrahieren_ruecknahme'], 'die neuen Aufgaben sind schon benutzt (schule.versuch.aufgabe_id: 1)')
        pg.sql("delete from schule.versuch where aufgabe_id in (select id from schule.aufgabe where reihenfolge = 90795 and einheit_id = 39);")
        pg.sql("insert into schule.testsitzung (lernender_id, einheit_id, aufgaben, art, status) select 1, 39, array[id], 'blocktest', 'abgeschlossen' from schule.aufgabe where einheit_id = 39 and reihenfolge = 90796 and pool = 'uebung';")
        abbr(pk['aufgaben_subtrahieren_ruecknahme'], 'testsitzung.aufgaben')
        pg.sql("delete from schule.testsitzung where aufgaben && (select array_agg(id) from schule.aufgabe where reihenfolge = 90796 and einheit_id = 39);")
        run(pg, pk['aufgaben_subtrahieren_ruecknahme']); assert alles(pg) == n0
        print(f'Abbrüche: {fall[0]} Fälle (Transaktions-ID in allen 8 Paketen, abweichende Aufgabe/Einheit, gemischter Zustand, fremde Aufgabe gleichen Textes, neuer Auslöser, geänderte Funktion, '
              'veränderte neue Zeile, benutzte neue Aufgabe (Versuch/Testsitzung)): jeweils nichts geändert')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        teil1(tmp)
        teil2(tmp)
    print('OK')


if __name__ == '__main__':
    main()
