"""Test für tools/ee1_nacharbeit.py (EE1-Nacharbeit). Aufruf: python3 -I tools/tests/ee1_nacharbeit_test.py (endet mit OK)

Teil 1: Wortlaute und Themen-Dateien (alle 10 Felder im neuen Stand, übrige Themen-Datei-Inhalte unverändert gegenüber dem Snapshot); Bindungs-Abfrage nur lesend;
  Erzeuger bricht ohne tools/ee1_nacharbeit_bindung.json mit Meldung ab; Pakete < 19000 Bytes, Probe/Einspielen bzw. Rücknahme-Probe/Rücknahme nur im Schalter v_probe verschieden.
Teil 2 (lokaler Postgres, NACHBAU, nicht die echte Datenbank; Bindung ist eine Pseudo-Bindung aus dem Snapshot): Aufruf je Paket wie beim Projektleiter
  (begin; set local statement_timeout; do-Block mit execute; commit). Probe rollt zurück; Einspielen ändert genau die erwarteten Felder (Fingerabdruck aller Tabellen);
  zweites Einspielen ändert nichts; Rücknahme stellt den Vorzustand md5-gleich her; Abbrüche bei abweichendem Ausgangstext, Version, Einheit, gemischtem Zustand,
  vergebener Transaktions-ID und bei Nebenwirkung auf eine andere Tabelle.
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
import ee1_nacharbeit as N  # noqa: E402
import erklaerung_sql as E  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

IDS = {it['thema']: 100 + n for n, it in enumerate({i['thema']: i for i in N.ITEMS}.values())}


def py(*a):
    p = subprocess.run([sys.executable, '-I', *a], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout + p.stderr


def teil1(tmp):
    assert N.R33.count('⟦') == 1 and N.S33.count('⟦') == 1 and N.R20.count('⟦') == 2 and N.F33.count('⟦') == 1 and N.E33.count('⟦') == 1 and len(N.ITEMS) == 10
    assert '⟦46,75 cm²⟧' in N.S33 and 'Beide Grenzen des Quotienten sind ausgeschlossen.' in N.S33 and 'Die Grenzwerte selbst' not in N.S33 and 'höchstens' not in N.E33
    assert N.E33.count('Wie klein kann die Fläche sein und unter welcher Grenze bleibt sie?') == 1 and N.F33.startswith('Obere Schranke für die Geschwindigkeit = obere Wegschranke geteilt durch die positive untere Zeitschranke.')
    # Zahlen
    import math
    from fractions import Fraction as Fr
    assert Fr(15, 2) * Fr(9, 2) == Fr(135, 4) == Fr('33.75') and Fr(17, 2) * Fr(11, 2) == Fr('46.75') and Fr(15, 2) / Fr(11, 2) == Fr(15, 11) and Fr(17, 2) / Fr(9, 2) == Fr(17, 9)
    assert 7.5 * 4.5 == 33.75 and 8.5 * 5.5 == 46.75 and abs(7.5 / 5.5 - 15 / 11) < 1e-12 and abs(8.5 / 4.5 - 17 / 9) < 1e-12
    assert round(5.7 / math.sin(math.radians(35)), 1) == 9.9 and f'{5.7 / math.sin(math.radians(35)):.4f}' == '9.9376' and round(2 * 180 / math.pi, 1) == 114.6
    rc, out = py('tools/ee1_nacharbeit.py', '--themen', '--pruefen')
    assert rc == 0 and out.startswith('10 von 10'), out
    snap = N.alt_snapshot()
    for it in N.ITEMS:
        e = E.etappe(E.lesen(E.datei(it['thema'])), it['lz'])
        assert N.gleich(e[it['feld']], it['fn'](snap[it['fk']])), it['fk']
    # Karte 33: Schritte (Bild am neuen Schritt = Rechteck 8,5 x 5,5, Lücke, neuer Quotienten-Schritt), Fehlerhinweis, Einstieg
    st = E.etappe(E.lesen(E.datei('zahlen.schranken')), 'produkt')['schritte']
    assert len(st) == 3 and st[0]['text'] == N.S33 and st[0]['bild']['punkte']['_C'] == [8.5, 5.5] and st[1]['text'].startswith('Kleinste Fläche') and st[2] == {'text': N.S33Q}
    assert 'bild' not in st[2] and 'größte Wert' not in json.dumps(st, ensure_ascii=False)
    # Abfrage enthält alle 10 Felder
    sql0 = (WURZEL / 'tools/tests/aus/ee1_nacharbeit_bindung_abfragen.sql').read_text(encoding='utf-8')
    assert sum(1 for it in N.ITEMS if f"('{it['k']}', '{it['thema']}', '{it['lz']}', '{it['feld']}')" in sql0) == 10
    # Abfragen nur lesend
    sql = (WURZEL / 'tools/tests/aus/ee1_nacharbeit_bindung_abfragen.sql').read_text(encoding='utf-8')
    code = re.sub(r'--[^\n]*', '', sql)
    assert not re.search(r'\b(insert|update|delete|drop|alter|create|truncate|grant|set|do|call|perform)\b', code, re.I) and code.count(';') == 1, 'Abfrage nicht rein lesend'
    # ohne Bindung: Abbruch mit Meldung
    rc, out = py('tools/ee1_nacharbeit.py', '--pakete', '--bindung', str(tmp / 'gibtsnicht.json'))
    assert rc != 0 and 'ABBRUCH' in out and 'ee1_nacharbeit_bindung_abfragen.sql' in out, out
    if not N.BINDUNG.exists():
        rc, out = py('tools/ee1_nacharbeit.py', '--pakete')
        assert rc != 0 and 'ee1_nacharbeit_bindung.json fehlt' in out, out
    print('Teil 1: Wortlaute, Themen-Dateien 10 von 10, Abfrage nur lesend, Abbruch ohne Bindung')


def pakete_bauen(tmp):
    b = tmp / 'bindung.json'
    N.bindung_nachbau(b, IDS)
    bs = N.bindungen(b)
    pk = dict(N.pakete(bs))
    for n, t in pk.items():
        by = t.encode('utf-8')
        assert len(by) < 19000 and b'\r' not in by and not re.search(r'^\s*(begin|commit)\s*;', t, re.M | re.I) and 'exception when' not in t.lower(), n
    a = lambda n: pk[f'ee1_nacharbeit_{n}.sql']
    assert a('probe').replace('v_probe boolean := true', 'v_probe boolean := false') == a('einspielen')
    assert a('ruecknahme_probe').replace('v_probe boolean := true', 'v_probe boolean := false') == a('ruecknahme')
    # Bindungsfehler
    d = json.loads(b.read_text(encoding='utf-8'))
    d['felder'][0]['treffer'][0]['md5'] = '0' * 32
    (tmp / 'x.json').write_text(json.dumps(d), encoding='utf-8')
    rc, out = py('tools/ee1_nacharbeit.py', '--pakete', '--bindung', str(tmp / 'x.json'))
    assert rc != 0 and 'md5' in out
    d['felder'][0]['treffer'] = []
    (tmp / 'x.json').write_text(json.dumps(d), encoding='utf-8')
    rc, out = py('tools/ee1_nacharbeit.py', '--pakete', '--bindung', str(tmp / 'x.json'))
    assert rc != 0 and '0 Treffer' in out
    print('Pakete (Pseudo-Bindung): ' + ', '.join(f"{n[15:-4]} {len(t.encode('utf-8'))} B" for n, t in pk.items()))
    return {n[15:-4]: t for n, t in pk.items()}, bs


def run(pg, paket, vor='', erwartet=None):
    """Wie der Projektleiter: begin; set local ...; do-Block mit execute des Pakettextes; commit; (eigene Transaktion, kein -1)."""
    assert '$rbpaketinhalt$' not in paket
    f = Path(pg.dir) / 'y.sql'
    f.write_text(f"begin; set local statement_timeout = '120s'; {vor}\ndo $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;\ncommit;", encoding='utf-8')
    f.chmod(0o644)
    p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-f', str(f)], capture_output=True, text=True)
    if erwartet is None:
        assert p.returncode == 0, p.stderr[-2500:]
    else:
        assert p.returncode != 0 and erwartet in p.stderr, (erwartet, p.stderr[-1500:])
    return p.stdout + p.stderr


def q1(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def alles(pg):
    """Fingerabdruck aller Tabellen von schule (jede Zeile als Text, sortiert)."""
    tabs = q1(pg, "select relname from pg_class where relnamespace = 'schule'::regnamespace and relkind = 'r' order by 1;").split()
    return {t: q1(pg, f'select md5(coalesce(string_agg(x::text, \'|\' order by x::text), \'\')) from schule.{t} x;') for t in tabs}


def feld_lesen(pg, th, lz, feld):
    return q1(pg, f"select (et->'{feld}')::text from schule.einheit, jsonb_array_elements(inhalt->'etappen') et where id = {IDS[th]} and et->>'lernziel' = '{lz}';")


def einheiten(pg):
    return json.loads(q1(pg, "select coalesce(jsonb_agg(to_jsonb(e) order by id), '[]') from schule.einheit e;"))


def aufbauen(pg):
    pg.sql("""create schema if not exists schule;
create table schule.thema (id bigint primary key, schluessel text not null unique);
create table schule.einheit (id bigint primary key, thema_id bigint references schule.thema(id), status text not null default 'freigegeben', version int not null default 3, inhalt jsonb);
create table schule.aufgabe (id bigserial primary key, einheit_id bigint, frage jsonb);
create table schule.aufgabe_fehlbild (aufgabe_id bigint, nr int, text text);
create table schule.aufgabe_regel (aufgabe_id bigint, regel text);
create table schule.etappe_text (thema_id bigint, lernziel text, kann text);
create function schule.einheit_schutz() returns trigger language plpgsql as $$ begin
  if old.status = 'freigegeben' and new.status = 'freigegeben' and new.inhalt is distinct from old.inhalt then raise exception 'freigegebene Einheit: inhalt unveränderlich'; end if;
  return new; end $$;
create trigger einheit_schutz before update on schule.einheit for each row execute function schule.einheit_schutz();""")
    snap = N.alt_snapshot()
    for th, eid in IDS.items():
        d = E.lesen(E.datei(th))
        inh = json.loads(json.dumps(d['inhalt']))
        for it in N.ITEMS:
            if it['thema'] == th: E.etappe(dict(inhalt=inh), it['lz'])[it['feld']] = snap[it['fk']]
        pg.sql(f"insert into schule.thema values ({eid}, '{th}'); insert into schule.einheit (id, thema_id, status, inhalt) values ({eid}, {eid}, 'freigegeben', $j${json.dumps(inh, ensure_ascii=False)}$j$::jsonb);")
    pg.sql("""insert into schule.thema values (500, 'fremd'); insert into schule.einheit (id, thema_id, status, inhalt) values (500, 500, 'geprueft', '{"etappen": [{"lernziel": "x", "regel": "r"}]}');
insert into schule.aufgabe (einheit_id, frage) select 500, '{"text": "a"}' from generate_series(1, 50); insert into schule.aufgabe_fehlbild values (1, 1, 'f'); insert into schule.aufgabe_regel values (1, 'r');
insert into schule.etappe_text values (101, 'x', 'kann');""")


def erwartet_neu(vor, bs, rueck=False):
    """Soll-Zustand der Einheiten: vor mit den 8 Feldern (neu bzw. alt) ersetzt."""
    out = json.loads(json.dumps(vor))
    for b in bs:
        for e in out:
            if e['id'] == b['e_id']:
                et = [x for x in e['inhalt']['etappen'] if x['lernziel'] == b['lz']][0]
                et[b['feld']] = json.loads(N.jtext(b['alt'] if rueck else b['neu']))
    return out


def teil2(pk, bs):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    pg = T.PG(b)
    try:
        aufbauen(pg)
        v0, f0 = einheiten(pg), alles(pg)
        n = len(bs)
        out = run(pg, pk['probe'], erwartet='PROBELAUF bestanden')
        assert f'"geaendert": {n}' in out and '"fehler": 0' in out and '"einheiten_geaendert": 7' in out and '"einheit": 7' in out, out[:900]
        assert einheiten(pg) == v0 and alles(pg) == f0
        print(f'Probe: bestanden ({n} Felder, 7 Einheiten), danach alle {len(f0)} Tabellen unverändert')
        # Einspielen
        out = run(pg, pk['einspielen'])
        assert 'Einspielen fertig' in out and f'"geaendert": {n}' in out and '"schreibzeilen_je_tabelle": {"einheit": 7}' in out, out[-900:]
        v1, f1 = einheiten(pg), alles(pg)
        assert v1 == erwartet_neu(v0, bs), 'Einheiten weichen vom Soll ab'
        assert {t: h for t, h in f1.items() if t != 'einheit'} == {t: h for t, h in f0.items() if t != 'einheit'}
        assert all(e['status'] == o['status'] and e['version'] == o['version'] for e, o in zip(v1, v0))
        changed = [(e['id'], x['lernziel'], k) for e, o in zip(v1, v0) for x, y in zip(e['inhalt']['etappen'], o['inhalt']['etappen']) for k in x if x[k] != y.get(k)]
        assert len(changed) == n, changed
        for b_ in bs:  # jedes Feld einzeln: neuer Wert
            assert json.loads(feld_lesen(pg, b_['thema'], b_['lz'], b_['feld'])) == json.loads(N.jtext(b_['neu'])), b_['fk']
        print(f'Einspielen: genau {n} Felder geändert (je Feld gegen Soll geprüft), alle anderen Tabellen und Einheitsspalten gleich, Status/Version gleich')
        # Zweites Einspielen und zweite Probe: nichts
        out = run(pg, pk['einspielen'])
        assert '"geaendert": 0' in out and f'"schon_im_zielzustand": {n}' in out and '"schreibzeilen_je_tabelle": {}' in out
        out = run(pg, pk['probe'], erwartet='PROBELAUF bestanden')
        assert einheiten(pg) == v1 and alles(pg) == f1
        print('Zweites Einspielen: 0 geändert, alle schon im Zielzustand, keine Schreibzeile; zweite Probe nichts')
        # Rücknahme-Probe, Rücknahme
        run(pg, pk['ruecknahme_probe'], erwartet='PROBELAUF bestanden')
        assert einheiten(pg) == v1 and alles(pg) == f1
        run(pg, pk['ruecknahme'])
        assert einheiten(pg) == v0 and alles(pg) == f0
        out = run(pg, pk['ruecknahme'])
        assert '"geaendert": 0' in out and alles(pg) == f0
        for b_ in bs:  # Rollback-Kontrolle JEDES betroffenen Felds einzeln: alter Wert
            assert json.loads(feld_lesen(pg, b_['thema'], b_['lz'], b_['feld'])) == json.loads(N.jtext(b_['alt'])), b_['fk']
        print(f'Rücknahme ({n} Felder einzeln gegen alt geprüft): Vorzustand md5-gleich in allen {len(f0)} Tabellen; zweite Rücknahme ändert nichts; Rücknahme-Probe rollt zurück')
        # Rücknahme im Vorzustand zählt als schon zurückgenommen, Einspielen wieder identisch
        run(pg, pk['einspielen'])
        assert einheiten(pg) == v1 and alles(pg) == f1
        run(pg, pk['ruecknahme'])
        # ---- Abbrüche
        fall = 0
        def abbruch(vorbereiten, zurueck, paket, text, vor=''):
            nonlocal fall
            fall += 1
            pg.sql(vorbereiten)
            s0, g0 = einheiten(pg), alles(pg)
            run(pg, paket, vor=vor, erwartet=text)
            assert einheiten(pg) == s0 and alles(pg) == g0, f'Abbruchfall {fall}: etwas geändert'
            pg.sql(zurueck)
        e_ = lambda th: IDS[th]
        def setze(th, lz, feld, wert):
            return (f"update schule.einheit set status = 'geprueft' where id = {e_(th)}; update schule.einheit set inhalt = jsonb_set(inhalt, "
                    f"(select array['etappen', (o - 1)::text, '{feld}'] from jsonb_array_elements(inhalt->'etappen') with ordinality x(et, o) where et->>'lernziel' = '{lz}'), $w${wert}$w$::jsonb) "
                    f"where id = {e_(th)}; update schule.einheit set status = 'freigegeben' where id = {e_(th)};")
        def hole(th, lz, feld):
            return q1(pg, f"select (et->'{feld}')::text from schule.einheit, jsonb_array_elements(inhalt->'etappen') et where id = {e_(th)} and et->>'lernziel' = '{lz}';")
        for it in N.ITEMS:
            o = hole(it['thema'], it['lz'], it['feld'])
            anders = json.dumps(json.loads(o) + ' x') if o.startswith('"') else json.dumps(json.loads(o)[:-1] if len(json.loads(o)) > 1 else [])
            abbruch(setze(it['thema'], it['lz'], it['feld'], anders), setze(it['thema'], it['lz'], it['feld'], o), pk['einspielen'], 'weicht vom erwarteten Zustand ab')
        # Wort geändert (Nr. 30), Feld JSON-null, Feld fehlt
        o = hole('raum.pyramide_kegel_kugel', 'kugel', 'woerter')
        abbruch(setze('raum.pyramide_kegel_kugel', 'kugel', 'woerter', o.replace('Kreiszahl', 'Kreiszahl!')), setze('raum.pyramide_kegel_kugel', 'kugel', 'woerter', o), pk['einspielen'], 'weicht vom erwarteten Zustand ab')
        abbruch(setze('funktionen.gebrochen', 'asymptoten', 'regel', 'null'), setze('funktionen.gebrochen', 'asymptoten', 'regel', hole('funktionen.gebrochen', 'asymptoten', 'regel')), pk['einspielen'], 'weicht vom erwarteten Zustand ab')
        # Version abweichend
        abbruch("update schule.einheit set version = 4 where id = 101;", "update schule.einheit set version = 3 where id = 101;", pk['einspielen'], 'Version der Einheit')
        # andere Einheit mit gleicher Etappe (zwei Treffer)
        abbruch(f"insert into schule.thema values (600, 'groessen.indirekt_teil2'); insert into schule.einheit select 600, 600, 'geprueft', 1, inhalt from schule.einheit where id = {e_('groessen.indirekt')};",
                "delete from schule.einheit where id = 600; delete from schule.thema where id = 600;", pk['einspielen'], 'erwartet genau 1')
        # Etappe fehlt (0 Treffer)
        abbruch(f"update schule.thema set schluessel = 'weg' where id = {e_('funktionen.trig')};", f"update schule.thema set schluessel = 'funktionen.trig' where id = {e_('funktionen.trig')};", pk['einspielen'], '0 Treffer')
        # Transaktions-ID schon vergeben (Schreibvorgang vor dem Paket)
        for nm in ('probe', 'einspielen', 'ruecknahme_probe', 'ruecknahme'):
            abbruch('select 1;', 'select 1;', pk[nm], 'schon eine Transaktions-ID', vor="insert into schule.etappe_text values (1, 'y', 'z');")
        assert q1(pg, "select count(*) from schule.etappe_text;") == '1'
        # Rücknahme im falschen Zustand (Vorzustand ist gesetzt; 7 von 8 Feldern ändern) und gemischter Zustand
        run(pg, pk['einspielen'])
        o = hole('trigo.rechtwinklig', 'seite', 'schritte')
        abbruch(setze('trigo.rechtwinklig', 'seite', 'schritte', '[]'), setze('trigo.rechtwinklig', 'seite', 'schritte', o), pk['ruecknahme'], 'weicht vom erwarteten Zustand ab')
        run(pg, pk['ruecknahme'])
        # gemischt: ein Feld schon neu (nur über Zielwert, hier Nr. 20)
        neu20 = json.dumps(N.R20)
        a20 = hole('funktionen.gebrochen', 'asymptoten', 'regel')
        abbruch(setze('funktionen.gebrochen', 'asymptoten', 'regel', neu20), setze('funktionen.gebrochen', 'asymptoten', 'regel', a20), pk['einspielen'], 'gemischter Zustand')
        # Nebenwirkung: AFTER-Trigger löscht eine Aufgabenzeile
        pg.sql("create function schule.boese() returns trigger language plpgsql as $$ begin delete from schule.aufgabe where id = (select min(id) from schule.aufgabe); return null; end $$; "
               "create trigger boese after update on schule.einheit for each statement execute function schule.boese();")
        abbruch('select 1;', 'select 1;', pk['einspielen'], 'Fingerabdruck verändert: aufgabe')
        pg.sql("drop trigger boese on schule.einheit; drop function schule.boese();")
        pg.sql("create function schule.boese2() returns trigger language plpgsql as $$ begin insert into schule.etappe_text values (9, 'n', 'n'); return null; end $$; "
               "create trigger boese2 after update on schule.einheit for each statement execute function schule.boese2();")
        abbruch('select 1;', 'select 1;', pk['einspielen'], 'Schreibprüfung')
        pg.sql("drop trigger boese2 on schule.einheit; drop function schule.boese2();")
        # nach allen Abbrüchen: Einspielen und Rücknahme laufen unverändert
        run(pg, pk['einspielen'])
        assert einheiten(pg) == v1 and alles(pg) == f1
        run(pg, pk['ruecknahme'])
        assert einheiten(pg) == v0 and alles(pg) == f0
        print(f'Abbrüche: {fall} Fälle (abweichender Text je Feld {len(N.ITEMS)}x, null, Version, zwei Treffer, 0 Treffer, Transaktions-ID in allen 4 Paketen, Rücknahme falscher Zustand, gemischt, Nebenwirkung 2x): jeweils nichts geändert')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        teil1(tmp)
        pk, bs = pakete_bauen(tmp)
        teil2(pk, bs)
    print('OK')


if __name__ == '__main__':
    main()
