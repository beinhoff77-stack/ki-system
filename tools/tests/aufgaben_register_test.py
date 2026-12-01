#!/usr/bin/env python3
"""Tests für tools/aufgaben_register.py und tools/aufgaben_register_abgleich.sql.

Aufruf: python3 -I tools/tests/aufgaben_register_test.py
  1. jsonb-Textform an Sonderfällen (Schlüsselreihenfolge, Escapes, Zahlen).
  2. Register: Schlüssel eindeutig, Quellen vollständig, jeder Berichtigungs-Vorgänger gefunden, Vorlagen-Schlüssel wie die Lesprüfung.
  3. Mit lokalem Postgres (initdb wie tools/tests/regelbezug_sql_test.py; ohne Postgres übersprungen): ALLE Register-Aufgaben so eingespielt,
     wie die Pakete es tun (json.dumps -> jsonb, Spalten frage/antworten/loesung/tipp/loesungsweg), dann beide Abfragen der SQL-Datei:
     jeder Einzel-Hash und jede Hash-Summe je Gruppe muss dem Register gleichen; eine geänderte Aufgabe muss als Abweichung erscheinen.
"""
import csv
from collections import defaultdict
import io
import json
import os
import random
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import aufgaben_register as AR  # noqa: E402


def test_jsonb_text():
    J = AR.jsonb_text
    assert J({'text': 'a', 'o': 1, 'hinweis': None, 'ab': [1, 2.5]}) == '{"o": 1, "ab": [1, 2.5], "text": "a", "hinweis": null}'
    assert J({'ä': 1, 'b': 2, 'aa': 3}) == '{"b": 2, "aa": 3, "ä": 1}'     # ä = 2 Bytes
    assert J('x"\\\n\t\x01 € −') == '"x\\"\\\\\\n\\t\\u0001 € −"'
    assert J(-0.0) == '0.0' and J(1e-05) == '0.00001' and J(0.1) == '0.1' and J(2.0) == '2.0' and J(-3) == '-3' and J(True) == 'true'
    assert J([]) == '[]' and J({}) == '{}'
    print('jsonb-Textform: Sonderfälle ok')


def test_register():
    z = AR.lade(mit_aufgabe=True)
    q = {}
    for x in z: q[x['quelle']] = q.get(x['quelle'], 0) + 1
    assert set(q) == {'thema', 'rollend', 'fachwoerter', 'vtest', 'berichtigung', 'expedition', 'paket'}, q
    assert len({x['schluessel'] for x in z}) == len(z)
    bb = [x for x in z if x['quelle'] == 'berichtigung']
    assert bb and all(not str(x['ersetzt']).startswith('?') for x in bb), [x['schluessel'] for x in bb if str(x['ersetzt']).startswith('?')]
    nur_sperren = sum(len(json.loads(p_.read_text(encoding='utf-8')).get('nur_sperren') or []) for p_ in WURZEL.glob('inhalte/mathe-profi/bestand-berichtigung-*/vorschlag.json'))
    assert sum(1 for x in z if x['freigabe'] == 'nein_ersetzt') == len(bb) + nur_sperren
    assert not AR.GEMELDET, AR.GEMELDET
    # Vorlage = Gerüst der Lesprüfung (Text | Optionen | Schablone, Ziffern -> #)
    a = {'f': {'text': 'Rechne 12 + 3.', 'schablone': '□ + □'}, 'a': ['15', '9']}
    assert AR.geruest(a) == 'Rechne # + #.|# / #|□ + □'
    # gleiche Aufgabe mit anderen Zahlen -> gleiche Vorlage, anderer Hash
    b = {'f': {'text': 'Rechne 7 + 4.', 'schablone': '□ + □'}, 'a': ['11', '9']}
    assert AR.vorlage(a) == AR.vorlage(b) and AR.inhalt_hash(a) != AR.inhalt_hash(b)
    # Hash hängt an jedem Inhaltsfeld
    basis = {'f': {'text': 't', 'grafik': {'typ': 'tabelle'}}, 'a': ['x'], 'o': {'index': 0}, 'h': 'h', 'w': 'w'}
    hs = {AR.inhalt_hash(basis)}
    for k, v in (('f', {'text': 't', 'grafik': {'typ': 'saeulen'}}), ('a', ['y']), ('o', {'index': 1}), ('h', 'H'), ('w', 'W')):
        hs.add(AR.inhalt_hash({**basis, k: v}))
    assert len(hs) == 6
    # Prüfstand: Eintrag trägt den aktuellen Hash; ungültige Zeilen werden abgelehnt
    import tempfile
    e = AR.eintrag(z, z[0]['schluessel'], 'kinderansicht', 'ok', pruefer='Test', datum='2026-12-01')
    assert e['hash'] == z[0]['hash'] and e['bestaetigt'] is False
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / 'p.jsonl'
        f.write_text(json.dumps(e) + '\n', encoding='utf-8')
        assert AR.pruefstand_lesen(f) == [e]
        f.write_text(json.dumps({**e, 'pruefart': 'raten'}) + '\n', encoding='utf-8')
        try: AR.pruefstand_lesen(f); raise AssertionError('ungültige Prüfart angenommen')
        except SystemExit: pass
    # Lesungen: Import idempotent (zweiter Lauf auf den geschriebenen Prüfstand bringt nichts Neues)
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / 'p.jsonl'
        neu, _ = AR.lesungen_importieren(z, pfad=f)
        assert neu and all(e['pruefart'] == 'kinderansicht' and e['abdeckung'] in ('einzeln', 'vorlage') for e in neu)
        f.write_text(''.join(json.dumps(e, ensure_ascii=False) + '\n' for e in neu), encoding='utf-8')
        assert len(AR.pruefstand_lesen(f)) == len(neu)
        neu2, _ = AR.lesungen_importieren(z, pfad=f)
        assert neu2 == []
    print(f'Register: {len(z)} Aufgaben, Quellen {q}, {len(bb)} Berichtigungen mit Vorgänger')
    return z


SCHEMA = """
create schema schule;
create table schule.thema (id bigint primary key, schluessel text not null, teil_stamm bigint);
create table schule.einheit (id bigint generated always as identity primary key, thema_id bigint, status text);
create table schule.expedition (id bigint generated always as identity primary key, schluessel text unique);
create table schule.aufgabe (id bigint generated always as identity primary key, einheit_id bigint, thema_id bigint, pool text, variante_gruppe text,
  reihenfolge int, freigegeben boolean not null default true, antworttyp text, frage jsonb, antworten jsonb, loesung jsonb, tipp text, loesungsweg text,
  expedition_id bigint, teil text);
"""


def test_postgres(z):
    import regelbezug_sql_test as RT
    b = RT.pg_bin()
    if not b:
        print('Postgres: nicht vorhanden – übersprungen'); return
    pg = RT.PG(b)
    try:
        # ein Thema geteilt (TL-S): Teil 2 hat eine eigene Einheit, zählt aber zum Ausgangsthema
        themen = sorted({x['thema'] for x in z if x['quelle'] != 'expedition'})
        tid = {t: i + 1 for i, t in enumerate(themen)}
        geteilt = 'funktionen.linear'
        stamm = lambda t: tid.get(re.sub(r'_teil\d+$', '', t)) if re.search(r'_teil\d+$', t) else (tid[t] if t == geteilt else None)   # TL-S: teil_stamm
        teile = [f"({tid[t]}, '{t}', {stamm(t) or 'null'})" for t in themen] + [f"(9999, '{geteilt}_teil2', {tid[geteilt]})"]
        sql = SCHEMA + 'insert into schule.thema values ' + ', '.join(teile) + ';\n'
        sql += 'insert into schule.einheit (thema_id, status) select id, \'freigegeben\' from schule.thema order by id;\n'
        sql += "insert into schule.einheit (thema_id, status) values (1, 'ersetzt');\n"   # alte Einheit: darf nicht zählen
        exps = sorted({x['schluessel'].split(':')[1] for x in z if x['quelle'] == 'expedition'})
        sql += 'insert into schule.expedition (schluessel) values ' + ', '.join(f"('{e}')" for e in exps) + ';\n'
        zeilen = []
        for i, x in enumerate(z):
            a = x['_a']
            r = {k: a[k] for k in ('f', 'a', 'o', 'h', 'w') if a.get(k) is not None}   # wie inhalt_sql/rollend_sql: json.dumps der Felder
            r.update(th=x['thema'], pool=x['pool'], l=x['lernziel'], frei=x['freigabe'] != 'nein_ersetzt', ex=x['schluessel'].split(':')[1] if x['quelle'] == 'expedition' else None,
                     teil2=(x['thema'] == geteilt and i % 2 == 0))
            zeilen.append(r)
        js = json.dumps(zeilen, ensure_ascii=False)
        assert '$auf$' not in js
        sql += f"""
insert into schule.aufgabe (einheit_id, thema_id, pool, variante_gruppe, freigegeben, frage, antworten, loesung, tipp, loesungsweg, expedition_id, teil)
select case when x->>'ex' is null then (select e.id from schule.einheit e join schule.thema t on t.id = e.thema_id
         where t.schluessel = case when (x->>'teil2')::boolean then (x->>'th') || '_teil2' else x->>'th' end and e.status <> 'ersetzt') end,
       null, x->>'pool', x->>'l', (x->>'frei')::boolean, x->'f', case when x ? 'a' then x->'a' end, x->'o', x->>'h', x->>'w',
       (select id from schule.expedition where schluessel = x->>'ex'), null
from jsonb_array_elements($auf${js}$auf$::jsonb) x;
-- eine Aufgabe in einer ersetzten Einheit: darf nirgends zählen
insert into schule.aufgabe (einheit_id, pool, frage) values ((select id from schule.einheit where status = 'ersetzt'), 'uebung', '{{"text": "alt"}}');
"""
        pg.sql(sql)
        abfr = (WURZEL / 'tools/aufgaben_register_abgleich.sql').read_text(encoding='utf-8')
        a1, a2 = [s.strip() + ';' for s in re.split(r';\s*\n', abfr) if 'select' in s][:2]
        a2 = a2.replace("where thema in ('funktionen.linear')   -- anpassen\n", '')
        assert "thema in ('funktionen.linear')" not in a2

        def csvsql(q):
            f = Path(pg.dir) / 'q.sql'
            f.write_text(q, encoding='utf-8'); os.chmod(f, 0o644)
            p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '--csv', '-f', str(f)], capture_output=True, text=True)
            assert p.returncode == 0, p.stderr[-2000:]
            return list(csv.DictReader(io.StringIO(p.stdout)))
        # Abfrage 2: jeder Einzel-Hash gleich
        db = csvsql(a2)
        beide, nur_reg, nur_db = AR.abgleich(z, db)
        assert beide == len(z) and not nur_reg and not nur_db, (beide, len(nur_reg), len(nur_db), nur_db[:3])
        # Abfrage 1: Hash-Summe je Gruppe gleich der Zusammenfassung
        t1 = {r['thema']: r for r in csvsql(a1)}
        zf = AR.zusammenfassung(z)['themen']
        assert set(t1) == set(zf), set(t1) ^ set(zf)
        for g, s in zf.items():
            assert int(t1[g]['anzahl']) == s['anzahl'] and t1[g]['hash_summe'] == s['hash_summe'], g
            frei = [x['hash'] for x in z if AR.gruppe(x) == g and x['freigabe'] != 'nein_ersetzt']
            assert t1[g]['hash_summe_frei'] == AR.summe(frei), g
        print(f'Postgres: {len(z)} Aufgaben eingespielt; Abfrage 2 – alle Einzel-Hashes gleich; Abfrage 1 – {len(zf)} Gruppen, Zahl und Hash-Summen gleich')
        # Kurzfassung (aufgaben_register_abgleich_kurz.sql): je Abfrage < 4 kB; Ergebnis als JSON-Zeilen wie der Projektleiter es ablegt
        kurz = (WURZEL / 'tools/aufgaben_register_abgleich_kurz.sql').read_text(encoding='utf-8')
        k1, k2 = [x.strip() + ';' for x in re.split(r';\s*\n', kurz) if 'select' in x][:2]
        assert len(k1.encode()) < 4000 and len(k2.encode()) < 4000

        def jsonzeilen(q):
            f = Path(pg.dir) / 'q.sql'
            f.write_text(q, encoding='utf-8'); os.chmod(f, 0o644)
            p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-t', '-A', '-f', str(f)], capture_output=True, text=True)
            assert p.returncode == 0, p.stderr[-2000:]
            return [x for x in p.stdout.splitlines() if x.strip()]
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            f1 = Path(d) / 'themen.jsonl'
            zl = jsonzeilen(k1)
            assert max(len(x) for x in zl) < 120, max(len(x) for x in zl)
            f1.write_text('\n'.join(zl) + '\n', encoding='utf-8')
            t1k = {r['thema']: r for r in AR.lies_csv(f1)}
            assert set(t1k) == set(zf)
            assert all(int(t1k[g]['anzahl']) == v['anzahl'] and v['hash_summe'].startswith(t1k[g]['hash_summe']) for g, v in zf.items())
            # Abfrage 2 seitenweise für ein Thema, alle Seiten in eine Datei
            f2 = Path(d) / 'thema.jsonl'; seiten = []
            for off in range(0, 5000, 400):
                q = k2.replace('offset 0;', f'offset {off};')
                zl = jsonzeilen(q)
                if not zl: break
                seiten += zl
            f2.write_text('\n'.join(seiten) + '\n', encoding='utf-8')
            beide, nur_reg, nur_db = AR.abgleich(z, AR.lies_csv(f2))
            n_lin = sum(1 for x in z if AR.gruppe(x) == 'funktionen.linear')
            assert beide == n_lin and not nur_reg and not nur_db, (beide, n_lin, len(nur_reg), len(nur_db))
        print(f'Kurzfassung: Abfrage 1 als JSON-Zeilen gleich; Abfrage 2 in {len(seiten) // 400 + 1} Seiten für funktionen.linear ({n_lin} Aufgaben) gleich')
        # Gegenprobe: eine Aufgabe in der Datenbank geändert (Toleranz) -> genau eine Abweichung in beiden Richtungen
        pg.sql("update schule.aufgabe set loesung = loesung || '{\"toleranz\": 0.5}' where id = (select min(id) from schule.aufgabe where loesung ? 'wert');")
        beide, nur_reg, nur_db = AR.abgleich(z, csvsql(a2))
        assert beide == len(z) - 1 and len(nur_reg) == 1 and len(nur_db) == 1
        t1 = {r['thema']: r for r in csvsql(a1)}
        anders = [g for g, s in zf.items() if t1[g]['hash_summe'] != s['hash_summe']]
        assert len(anders) == 1, anders
        print(f'Gegenprobe: geänderte Lösung erkannt ({nur_reg[0]["schluessel"]}, Gruppe {anders[0]})')
        # Server-Abgleich (aufgaben_register_abgleich_server.sql): Hash-Datei liegt in net._http_response wie nach net.http_get
        hd = AR.hash_zeilen(z)
        assert '$hd$' not in hd
        pg.sql("create schema net; create table net._http_response (id bigint primary key, status_code int, content text);"
               f"insert into net._http_response values (7, 200, $hd${hd}$hd$);")
        # dazu: eine Aufgabe nur in der Datenbank (frei), eine gesperrte nur in der Datenbank, eine Register-Aufgabe gelöscht
        pg.sql("insert into schule.aufgabe (einheit_id, pool, frage, freigegeben) select einheit_id, 'uebung', '{\"text\": \"nur DB\"}', true from schule.aufgabe "
               "where einheit_id is not null order by id limit 1;"
               "insert into schule.aufgabe (einheit_id, pool, frage, freigegeben) select einheit_id, 'uebung', '{\"text\": \"nur DB alt\"}', false from schule.aufgabe "
               "where einheit_id is not null order by id limit 1;"
               "delete from schule.aufgabe where id = (select max(id) from schule.aufgabe where expedition_id is null and pool = 'sicherung');")
        srv = (WURZEL / 'tools/aufgaben_register_abgleich_server.sql').read_text(encoding='utf-8')
        assert len(srv.encode()) < 4000
        roh = jsonzeilen(srv.replace('select 0::bigint as id', 'select 7::bigint as id'))[0]
        r = AR.server_ergebnis(json.loads(roh))
        g = r['g']
        assert g[0] == len(z), g                                    # register
        assert g[3] == len(z) - 2, g                                # gemeinsam: minus geänderte Lösung, minus gelöschte
        assert g[4] == 3 and g[5] == 2 and g[6] == 2, g            # nur_db: geänderte + 2 neue; davon frei: geänderte + „nur DB“; nur_register 2
        assert sorted(x[4] for x in r['a']) == [0, 1], r['a']      # k: „nur DB“ unbekannt, die geänderte mit bekannter Frage
        assert len(roh.encode()) < 6000, len(roh)
        assert len(r['j']) + len(r['q']) == len(zf)
        assert all(v[0] == zf[('expedition:' + t[2:]) if t.startswith('x:') else t]['anzahl'] for t, v in r['j'].items())
        assert r['a'][0][1] == 'uebung' and r['a'][0][2] == 'freigegeben'
        th = [t for t, v in r['j'].items() if v[5]]
        ids = (WURZEL / 'tools/aufgaben_register_abgleich_server_ids.sql').read_text(encoding='utf-8')
        gefunden = []
        for t in th:
            q = ids.replace("select 0::bigint as id, 'funktionen.linear'::text as t, 0 as o", f"select 7::bigint as id, '{t}'::text as t, 0 as o")
            gefunden += json.loads(jsonzeilen(q)[0])
        assert len(gefunden) == 2, gefunden
        print(f'Server-Abgleich: Summen {g}, Ergebnis {len(roh)} Bytes, ids-Abfrage findet beide freigegebenen Fremdaufgaben')
        # Freigabe je Datenbank-Zeile (aufgaben_register_freigabe.sql): gesperrt, Dublette frei+gesperrt, andere Lernkarte, fehlt, reine DB-Zeile
        pg.sql(f"update net._http_response set content = $hd${hd}$hd$ where id = 7;")
        ziel = {}
        def eine(bed):
            return int(jsonzeilen(f"select min(a.id) from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id where e.status <> 'ersetzt' and {bed};")[0])
        ziel['gesperrt'] = eine("a.pool = 'uebung' and a.freigegeben")
        ziel['dublette'] = eine(f"a.pool = 'test' and a.freigegeben and a.id <> {ziel['gesperrt']}")
        ziel['verschoben'] = eine(f"a.pool = 'korrektur' and a.freigegeben")
        pg.sql(f"update schule.aufgabe set freigegeben = false where id = {ziel['gesperrt']};"
               f"insert into schule.aufgabe (einheit_id, thema_id, pool, variante_gruppe, frage, antworten, loesung, tipp, loesungsweg, freigegeben) "
               f"select einheit_id, thema_id, pool, variante_gruppe, frage, antworten, loesung, tipp, loesungsweg, false from schule.aufgabe where id = {ziel['dublette']};"
               f"update schule.aufgabe set variante_gruppe = variante_gruppe || '_alt' where id = {ziel['verschoben']};")
        fq = (WURZEL / 'tools/aufgaben_register_freigabe.sql').read_text(encoding='utf-8')
        assert len(fq.encode()) < 4000
        with tempfile.TemporaryDirectory() as d:
            for arten in ('mvf', 'd'):
                off = 0
                while True:
                    q = fq.replace("select 0::bigint as id, 'mvf'::text as arten, 0 as o, 120 as n", f"select 7::bigint as id, '{arten}'::text as arten, {off} as o, 120 as n")
                    seite = jsonzeilen(q)[0]
                    if not json.loads(seite).get('z'): break
                    assert len(seite.encode()) < 9500, len(seite)
                    (Path(d) / f'{arten}-{off:05d}.json').write_text(seite + '\n', encoding='utf-8'); off += 120
            seiten, staende, n, dateien = AR.freigabe_seiten_lesen(d)
            fs = AR.freigabe_auswerten(z, seiten, staende, n, dateien)
        ids = {k: [s_ for s_, v in fs['aufgaben'].items() if k in v['ids']] for k in ()}
        st = {v['status'] for v in fs['aufgaben'].values()}
        nach_id = defaultdict(list)
        for k_, v in fs['aufgaben'].items():
            for i in v['ids']: nach_id[i].append((k_, v['status']))
        assert all(x[1] == 'gesperrt' for x in nach_id[ziel['gesperrt']]) and nach_id[ziel['gesperrt']], nach_id[ziel['gesperrt']]
        assert all(x[1] == 'aktiv' for x in nach_id[ziel['dublette']]) and nach_id[ziel['dublette']]
        assert all(x[1] == 'unbekannt' for x in nach_id[ziel['verschoben']]) and nach_id[ziel['verschoben']]
        assert fs['je_status'].get('fehlt', 0) >= 2                       # gelöschte + geänderte Lösung (Gegenprobe oben)
        assert sum(1 for x in fs['reine_db_zeilen'] if x['frei']) == 2    # „nur DB“ und die geänderte Lösung
        assert sum(fs['je_status'].values()) == len(z)
        print(f'Freigabe: {len(dateien)} Seiten; je Status {fs["je_status"]}; reine DB-Zeilen {len(fs["reine_db_zeilen"])}')
        iq = (WURZEL / 'tools/aufgaben_register_inhalt_ids.sql').read_text(encoding='utf-8').replace("'{30971, 47661}'", f"'{{{ziel['gesperrt']}, {ziel['dublette']}}}'")
        zl = jsonzeilen(iq)
        assert len(zl) == 2 and all('\"f\"' in x or '"f"' in x for x in zl)
    finally:
        pg.ende()


if __name__ == '__main__':
    test_jsonb_text()
    z = test_register()
    test_postgres(z)
    rc = subprocess.run([sys.executable, '-I', str(WURZEL / 'tools/aufgaben_register.py'), '--pruefen-zusammenfassung'], capture_output=True, text=True)
    assert rc.returncode == 0, rc.stdout
    print('Zusammenfassung je Thema aktuell')
    print('OK')
