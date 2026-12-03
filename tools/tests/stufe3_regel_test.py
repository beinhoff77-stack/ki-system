"""Test für STUFE3-REGEL: tools/tests/stufe3_regel_einspielen.py, Migration 20261223_stufe3_regel.sql, Pakete und Lese-Dateien unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; Liste = Quelle (384 Einträge) mit Lernziel aus dem Register, Erkennungs-Hash je Eintrag aus dem Repo nachgerechnet;
  Paket eine do-Anweisung ohne DROP/DELETE/Trigger; Lese-Dateien nur SELECT.
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten – NICHT die echte Datenbank): Nachbau aus tools/tests/regelbezug_nachbau.sql mit karte_buchen wie live
  im Repo (H-Muss + FT-S-Filter, tools/tests/regelbezug_sql_test.karte_sql). Paket-Variante mit einer Testliste:
  - Zuordnung: Hash + Lernziel eindeutig; derselbe Text in zwei Einheiten -> eindeutig über die Einheit des Themas; fehlender / doppelter Eintrag -> Abbruch;
  - Lese-Dateien: Zuordnung, Etappen (Schutzregel), Karten (gelandet / nicht gelandet);
  - Einspielen, Zweitlauf nichts, Probe bestanden; karte_buchen: gelistete Aufgabe setzt schwer_ok nicht, nicht gelistete schon; Schutzregel-Etappe: gelistete
    zählt weiter; Schalter 0 -> wie bisher; bestehende Karten (schon schwer_ok, schon gelandet) bleiben;
  - getrenntes Paket Variante (b): setzt nur nicht gelandete Karten mit schwer_ok allein aus zu leichten Aufgaben zurück, hält sie fest, Zweitlauf nichts.
Aufruf: python3 -I tools/tests/stufe3_regel_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import stufe3_regel_einspielen as E  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/stufe3_regel_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    quelle = json.loads(E.QUELLE.read_text(encoding='utf-8'))
    liste = E.liste_lesen()
    assert len(quelle) == 384 and len(liste) == 380 and len(E.AUSGENOMMEN) == 4
    assert [x['schluessel'] for x in liste] == [x['schluessel'] for x in quelle if x['schluessel'] not in E.AUSGENOMMEN]
    t = (AUS / 'stufe3_regel_einspielen.sql').read_text(encoding='utf-8')
    assert E.KB_LIVE_MD5 in t and all(k not in t for k in E.AUSGENOMMEN)
    assert E.liste_bauen() == liste, 'Liste nicht auf dem Stand von Quelle und Register'
    for name in ('stufe3_regel_einspielen.sql', 'stufe3_regel_probe.sql', 'stufe3_regel_zuruecksetzen.sql', 'stufe3_regel_zuruecksetzen_probe.sql'):
        t = (AUS / name).read_text(encoding='utf-8')
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert code.strip().startswith('do $') and code.strip().endswith(';') and not re.search(r'(?i)\b(drop|delete)\b|create trigger', code), name
    for name in ('stufe3_regel_zuordnung_lesen.sql', 'stufe3_regel_etappen_lesen.sql', 'stufe3_regel_karten_lesen.sql'):
        t = (AUS / name).read_text(encoding='utf-8')
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert code.strip().startswith('with') and not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|truncate|perform)\b', code), name
    assert E.MIGRATION.read_text(encoding='utf-8') == (AUS / 'stufe3_regel_einspielen.sql').read_text(encoding='utf-8')
    print('Teil 1 bestanden: Dateien auf dem Stand, 380 Einträge (4 ausgenommen) mit Lernziel und nachgerechnetem Hash, Pakete ohne DROP/DELETE/Trigger, Lese-Dateien nur SELECT')


def text(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def j(pg, sql):
    return json.loads(text(pg, sql))


NACHBAU = """
alter table schule.karte_stand add column gesetzt_am timestamptz;
create function schule.thema_einheit(p bigint) returns bigint language sql stable set search_path to '' as $$ select min(e.id) from schule.einheit e where e.thema_id = p $$;
insert into schule.lernender (id, ist_test, zeitzone) values (1, false, 'Europe/Berlin'), (3, true, 'Europe/Berlin') on conflict (id) do update set ist_test = excluded.ist_test;
update schule.lernender set ist_test = (id = 3);
insert into schule.thema (id, schluessel) values (901, 't.eins'), (902, 't.zwei');
insert into schule.thema (id, schluessel) values (903, 't.drei');
insert into schule.einheit (id, thema_id, status) values (901, 901, 'freigegeben'), (902, 902, 'freigegeben'), (903, 903, 'entwurf');
-- Etappe 901/A: a1, a4 zu leicht (Liste), a2 echte schwere; a3 Stufe 2. Etappe 901/B: b1 zu leicht, sonst keine schwere (Schutzregel).
-- Etappe 902/A: c1 hat denselben Text wie a1 (gleicher Hash, gleiches Lernziel) – nur über die Einheit des Themas eindeutig.
insert into schule.aufgabe (id, einheit_id, variante_gruppe, antworttyp, frage, antworten, loesung, stufe, typ, pool) values
  (9001, 901, 'A', 'auswahl', '{"text": "a1 leicht"}', '["x", "y"]', '{"index": 0}', 3, 'fehler', 'uebung'),
  (9002, 901, 'A', 'auswahl', '{"text": "a2 schwer"}', '["x", "y"]', '{"index": 0}', 3, 'fehler', 'uebung'),
  (9003, 901, 'A', 'zahl', '{"text": "a3 mittel"}', null, '{"wert": 1}', 2, 'direkt', 'uebung'),
  (9004, 901, 'A', 'zahl', '{"text": "a4 leicht"}', null, '{"wert": 2}', 3, 'fehler', 'uebung'),
  (9011, 901, 'B', 'auswahl', '{"text": "b1 leicht"}', '["x", "y"]', '{"index": 1}', 3, 'fehler', 'uebung'),
  (9012, 901, 'B', 'zahl', '{"text": "b2 mittel"}', null, '{"wert": 3}', 2, 'direkt', 'uebung'),
  (9021, 902, 'A', 'auswahl', '{"text": "a1 leicht"}', '["x", "y"]', '{"index": 0}', 3, 'fehler', 'uebung'),
  -- Einheit 903 noch nicht freigegeben: d1 zu leicht (Liste), d2 echte schwere
  (9031, 903, 'D', 'zahl', '{"text": "d1 leicht"}', null, '{"wert": 4}', 3, 'fehler', 'uebung'),
  (9032, 903, 'D', 'zahl', '{"text": "d2 schwer"}', null, '{"wert": 5}', 3, 'fehler', 'uebung');
"""


def liste_aus(pg, ids, thema='t.eins'):
    out = []
    for i in ids:
        h, lz = text(pg, f"select md5(coalesce(frage::text, '') || chr(31) || coalesce(antworten::text, '')) || '|' || variante_gruppe from schule.aufgabe where id = {i};").split('|')
        out.append({'schluessel': f'T:test#{i}', 'thema': thema, 'lernziel': lz, 'frage_register_hash': h, 'grund': 'Test'})
    return out


def variante(liste, kb_md5=None):
    with tempfile.TemporaryDirectory() as d:
        lp = Path(d) / 'liste.json'
        lp.write_text(json.dumps(liste, ensure_ascii=False), encoding='utf-8')
        p = subprocess.run([sys.executable, '-I', 'tools/tests/stufe3_regel_einspielen.py', '--variante', str(lp), d + '/aus'] + ([kb_md5] if kb_md5 else []),
                           capture_output=True, text=True,
                           cwd=str(WURZEL))
        assert p.returncode == 0, p.stderr
        return {f.name: f.read_text(encoding='utf-8') for f in (Path(d) / 'aus').iterdir()}


def karte(pg, l, e, lz):
    return text(pg, f"select coalesce((select schwer_ok::text || '|' || sitzt::text from schule.karte_stand where lernender_id = {l} and einheit_id = {e} "
                    f"and lernziel = '{lz}'), 'keine')")


def teil2():
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(T.pg_bin())
    try:
        pg.sql((WURZEL / 'tools/tests/regelbezug_nachbau.sql').read_text(encoding='utf-8') + '\n' + T.karte_sql() + NACHBAU)
        assert T.karte_sql().count(E.ANKER) == 1, 'Nachbau-karte_buchen hat die Stelle genau einmal'
        # Vorbestand (vor dem Einspielen): Kind 1 hat in 901/A schon schwer_ok über a1 (nicht gelandet), Kind 3 in 901/A über a1 und ist gelandet
        pg.sql("select schule.karte_buchen(1, 9001, true, 0::smallint, now()); select schule.karte_buchen(3, 9001, true, 0::smallint, now());"
               "update schule.karte_stand set sitzt = true, sitzt_am = now() where lernender_id = 3;")
        assert karte(pg, 1, 901, 'A') == 'true|false' and karte(pg, 3, 901, 'A') == 'true|true'
        kb = text(pg, "select md5(prosrc) from pg_proc where oid = 'schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'::regprocedure;")
        # Zuordnung: Fehlerfälle
        fehl = liste_aus(pg, [9001, 9004, 9011]) + liste_aus(pg, [9031], thema='t.drei')
        pg.sql(variante(fehl)['stufe3_regel_einspielen.sql'], 'karte_buchen hat nicht den geprüften Stand')   # Live-md5 gebunden, Nachbau anders
        doppelt = fehl + [dict(fehl[0], schluessel='T:test#doppelt')]
        pg.sql(variante(doppelt, kb)['stufe3_regel_einspielen.sql'], 'verschieden')
        unbekannt = fehl + [dict(fehl[0], schluessel='T:test#fehlt', frage_register_hash='0' * 32)]
        pg.sql(variante(unbekannt, kb)['stufe3_regel_einspielen.sql'], 'T:test#fehlt (0/0)')
        mehrdeutig = liste_aus(pg, [9001], thema='t.gibt_es_nicht')                           # gleicher Text in 901 und 902, Thema unbekannt
        pg.sql(variante(mehrdeutig, kb)['stufe3_regel_einspielen.sql'], 'T:test#9001 (2/0)')
        print('Abbrüche bestanden: doppelte Zuordnung, fehlender Eintrag, nicht eindeutig (gleicher Text in zwei Einheiten ohne passendes Thema)')
        v = variante(fehl, kb)
        zu = j(pg, v['stufe3_regel_zuordnung_lesen.sql'])
        assert zu['eintraege'] == 4 and zu['eindeutig'] == 4 and zu['zugeordnet']['einheit_nicht_freigegeben'] == 1 and zu['eindeutig_erst_mit_einheit'] == 1 and zu['aufgabe_doppelt'] == 0, zu
        assert zu['karte_buchen']['stelle_alt'] == 1 and zu['karte_buchen']['stelle_neu'] == 0 and not zu['eingespielt']['tabelle'], zu
        et = j(pg, v['stufe3_regel_etappen_lesen.sql'])
        assert et['verbleibend_0_schutzregel'] == 1 and et['schutzregel'] == [{'einheit_id': 901, 'lernziel': 'B', 'schwer': 1, 'zu_leicht': 1}], et
        ka = j(pg, v['stufe3_regel_karten_lesen.sql'])
        assert ka['nur_zu_leichte_gelandet'] == 1 and ka['nur_zu_leichte_nicht_gelandet'] == 1 and ka['je_kind'] == {'1': {'gelandet': 0, 'nicht_gelandet': 1},
                                                                                                                  '3': {'gelandet': 1, 'nicht_gelandet': 0}}, ka
        print('Lese-Dateien bestanden: Zuordnung (1 erst über die Einheit eindeutig), Etappen (Schutzregel 901/B), Karten (gelandet / nicht gelandet je Kind)')
        # Probe, Einspielen, Zweitlauf
        out = pg.sql(v['stufe3_regel_probe.sql'], 'STUFE3-REGEL PROBELAUF')
        kern = out[out.index('STUFE3-REGEL PROBELAUF'):].split('\n')[0]
        assert 'PROBELAUF bestanden' in kern and len(kern) < 600 and '1 in nicht freigegebener Einheit (eingetragen' in kern, kern
        assert not j(pg, v['stufe3_regel_zuordnung_lesen.sql'])['eingespielt']['tabelle']
        out = pg.sql(v['stufe3_regel_einspielen.sql'])
        assert 'STUFE3-REGEL eingespielt' in out and 'davon zählen 3 nicht mehr als schwer, 1 weiter' in out, out[-600:]
        assert text(pg, "select count(*) from schule.aufgabe_nicht_schwer where aufgabe_id = 9031;") == '1'   # auch in nicht freigegebener Einheit eingetragen
        out = pg.sql(v['stufe3_regel_einspielen.sql'])
        assert 'schon eingespielt, nichts geändert' in out
        pg.sql(variante(fehl, 'f' * 32)['stufe3_regel_einspielen.sql'], 'neuer Stand passt nicht zum geprüften')   # Zweitlauf nur auf genau dem Stand
        assert 'PROBELAUF bestanden – schon eingespielt' in pg.sql(v['stufe3_regel_probe.sql'], 'STUFE3-REGEL PROBELAUF')
        zu = j(pg, v['stufe3_regel_zuordnung_lesen.sql'])
        assert zu['karte_buchen']['stelle_alt'] == 0 and zu['karte_buchen']['stelle_neu'] == 1 and zu['eingespielt']['regel'] == 1, zu
        print('Paket bestanden: Probe zurückgerollt, Einspielen, Zweitlauf nichts:', kern[:200])
        # Wirkung in karte_buchen (künftige Buchungen)
        pg.sql("insert into schule.lernender (id, ist_test, zeitzone) values (5, false, 'Europe/Berlin') on conflict do nothing;")
        pg.sql("select schule.karte_buchen(5, 9001, true, 0::smallint, now()); select schule.karte_buchen(5, 9004, true, 0::smallint, now());")
        assert karte(pg, 5, 901, 'A') == 'false|false', 'gelistete Aufgaben setzen schwer_ok nicht'
        pg.sql("select schule.karte_buchen(5, 9002, true, 0::smallint, now());")
        assert karte(pg, 5, 901, 'A').startswith('true'), 'echte schwere Aufgabe setzt schwer_ok'
        pg.sql("select schule.karte_buchen(5, 9011, true, 0::smallint, now());")
        assert karte(pg, 5, 901, 'B') == 'true|false', 'Schutzregel: einzige schwere Aufgabe der Etappe zählt weiter'
        pg.sql("insert into schule.lernender (id, ist_test, zeitzone) values (6, false, 'Europe/Berlin') on conflict do nothing; update schule.regel set wert = '0' where schluessel = 'stufe3_nicht_schwer_an';"
               "select schule.karte_buchen(6, 9001, true, 0::smallint, now());")
        assert karte(pg, 6, 901, 'A').startswith('true'), 'Schalter 0: wie bisher'
        pg.sql("update schule.regel set wert = '1' where schluessel = 'stufe3_nicht_schwer_an';")
        assert karte(pg, 1, 901, 'A') == 'true|false' and karte(pg, 3, 901, 'A') == 'true|true', 'bestehende Karten bleiben'
        print('Wirkung bestanden: gelistet -> kein schwer_ok, echte schwere -> schwer_ok, Schutzregel, Schalter aus, bestehende Karten unverändert')
        # Variante (b): getrennt
        pz = v['stufe3_regel_zuruecksetzen_probe.sql']
        out = pg.sql(pz, 'ZURÜCKSETZEN PROBELAUF bestanden')
        assert '2 nicht gelandete Karten zurückgesetzt (je Kind: 1:1, 6:1)' in out, out[-400:]   # Kind 6: schwer_ok über a1 bei Schalter 0
        assert karte(pg, 1, 901, 'A') == 'true|false'
        out = pg.sql(v['stufe3_regel_zuruecksetzen.sql'])
        assert '2 nicht gelandete Karten zurückgesetzt' in out
        assert karte(pg, 1, 901, 'A') == 'false|false' and karte(pg, 3, 901, 'A') == 'true|true' and karte(pg, 5, 901, 'A').startswith('true')
        assert text(pg, "select count(*) from schule.stufe3_regel_zurueck;") == '2' and karte(pg, 6, 901, 'A') == 'false|false'
        assert '0 nicht gelandete Karten zurückgesetzt' in pg.sql(v['stufe3_regel_zuruecksetzen.sql'])
        print('Variante (b) bestanden: nur nicht gelandete Karten mit schwer_ok allein aus zu leichten Aufgaben, festgehalten, Zweitlauf nichts')
        # ausgelieferte Dateien gegen den Nachbau: Zuordnung scheitert sauber (die echten Aufgaben fehlen im Nachbau)
        zu = j(pg, (AUS / 'stufe3_regel_zuordnung_lesen.sql').read_text(encoding='utf-8'))
        assert zu['eintraege'] == 380 and zu['eindeutig'] == 0, zu
    finally:
        pg.ende()


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
