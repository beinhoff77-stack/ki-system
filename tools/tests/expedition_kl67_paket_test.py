"""Test für tools/expedition_kl67_paket.py (Entwurfs-Pakete der 13 Expeditionen Klasse 6 und 7). Aufruf: python3 -I -B tools/tests/expedition_kl67_paket_test.py (endet mit OK, Rückgabewert 0)

Läuft auf einer lokalen, leeren PostgreSQL-Instanz (Nachbau, NICHT die echte Datenbank). Der Nachbau des Klasse-7-Tests (expedition_paket_test.nachbau) wird erweitert um alle Themen,
Einheiten und Übungskarten der 47 Voraussetzungs-Paare und um die drei Klasse-7-Expeditionen im Zustand freigegeben (wie die echte Datenbank seit dem 15.12.).
Die Bindungswerte kommen aus der Abfrage B der erzeugten Abfrage-Datei, im Nachbau ausgeführt (so wie der Projektleiter sie in der echten Datenbank ausführt).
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
import expedition_kl67_paket as K  # noqa: E402
import expedition_paket as P  # noqa: E402
import expedition_paket_test as B  # noqa: E402  (Nachbau der Klasse-7-Pakete)
import expedition_k7_fixture as F  # noqa: E402

AUS = WURZEL / 'tools' / 'tests' / 'aus'
Z = {'n': 0}
PAK = {}


def ok(t):
    Z['n'] += 1
    print('  ok  ' + t)


def blocke():
    """Abfrage-Datei in ihre sieben Abfragen A-G zerlegen: {Buchstabe: SQL ohne Kommentarzeilen}."""
    s = K.ABFRAGEN_PFAD.read_text(encoding='utf-8')
    out = {}
    for blk in re.split(r'\n\n(?=-- [A-G]\. )', s):
        m = re.match(r'-- ([A-G])\. ', blk)
        if m:
            out[m.group(1)] = '\n'.join(l for l in blk.splitlines() if not l.startswith('--')).strip()
    return out


def erweitere_nachbau(pg):
    th = K.themen()
    teile = []
    vorh = {r.split('|')[0]: int(r.split('|')[1]) for r in pg.q("select schluessel || '|' || id from schule.thema").split()}
    nid = 400
    for t in th:
        if t not in vorh:
            nid += 1; vorh[t] = nid
            teile.append(f"insert into schule.thema (id, fach, schluessel, block) values ({nid}, 'Mathematik', '{t}', 'x');")
    teile.append(f"update schule.thema set teil_stamm = {vorh['abbildungen.kongruenz']} where schluessel = 'abbildungen.kongruenz_teil2';")
    pg.sql('\n'.join(teile)); teile = []
    eid = 800
    for t in th:
        if pg.q(f"select count(*) from schule.einheit where thema_id = {vorh[t]}") == '0':
            eid += 1
            teile.append(f"insert into schule.einheit (id, thema_id, status, version) values ({eid}, {vorh[t]}, 'freigegeben', 1);")
    pg.sql('\n'.join(teile)); teile = []
    for (t, lz) in K.paare():
        teile.append(f"insert into schule.aufgabe (einheit_id, thema_id, art, variante_gruppe, antworttyp, frage, loesung, pool) select e.id, e.thema_id, 'uebung', '{lz}', 'zahl', "
                     f"'{{\"text\": \"k\"}}', '{{\"wert\": 1}}', 'uebung' from schule.einheit e where e.thema_id = {vorh[t]} and e.status = 'freigegeben' "
                     f"and not exists (select 1 from schule.aufgabe a where a.einheit_id = e.id and a.pool = 'uebung' and a.variante_gruppe = '{lz}') limit 1;")
    pg.sql('\n'.join(teile)); teile = []
    # drei Klasse-7-Expeditionen freigegeben (wie echt seit 15.12.)
    for k in P.DREI:
        pg.sql("select schule.expedition_importieren($kj$" + json.dumps(P.lade(k), ensure_ascii=False) + "$kj$::jsonb, 'freigegeben');")
    # Kinder: 6 normal, 7 Test; beide erfüllen alle 47 Voraussetzungs-Paare
    pg.sql("insert into schule.lernender (id, anzeigename, klasse, ist_test) values (6, 'Kind D', 7, false), (7, 'Testkind 3', 7, true);")
    for (t, lz) in K.paare():
        for kid in (6, 7):
            pg.sql(f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) select {kid}, e.id, '{lz}', true, now() from schule.thema t join schule.einheit e on e.thema_id = t.id "
                   f"where t.schluessel = '{t}' and e.status = 'freigegeben';")


def main():
    b = B.T.pg_bin()
    if not b:
        print('FEHLER: kein Postgres gefunden'); return 1
    # --- 0. Erzeuger ohne Bindungsdatei: harter Fehler
    def erz(*a):
        return subprocess.run([sys.executable, '-I', '-B', str(WURZEL / 'tools' / 'expedition_kl67_paket.py'), *a], capture_output=True, text=True)
    with tempfile.TemporaryDirectory() as d:
        r = erz('--pakete', '--bindung', str(Path(d) / 'gibt_es_nicht.json'))
        assert r.returncode != 0 and 'FEHLER' in r.stderr + r.stdout
    r = erz('--abfragen', '--pruefen'); assert r.returncode == 0, r.stdout + r.stderr
    ok('Abfrage-Datei stimmt mit dem Erzeuger überein; --pakete ohne Bindungsdatei endet mit FEHLER (kein stiller Rückfall)')
    # --- 1. Voraussetzungen gegen die Themen-Dateien im Repo
    pa = K.paare()
    assert len(pa) == 47 and len(K.themen()) == 26, (len(pa), len(K.themen()))
    th = {}
    for f in (WURZEL / 'inhalte' / 'themen').glob('*.json'):
        x = json.loads(f.read_text(encoding='utf-8')); th[x['thema_schluessel']] = x
    fehlt = []
    for (t, lz), ks in pa.items():
        x = th.get(t)
        if x is None:
            fehlt.append(f'{t}:{lz} (keine Themen-Datei)'); continue
        lzs = {l for a in x['inhalt'].get('abschnitte', []) for l in a.get('lernziele', [])} | {e['lernziel'] for e in x['inhalt'].get('etappen', [])}
        if lz not in lzs:
            fehlt.append(f'{t}:{lz}')
    assert fehlt == [('abbildungen.kongruenz_teil2:verschiebung (keine Themen-Datei)')], fehlt   # Teil-Thema: Lernziel steht in der Datei des Stammthemas
    assert 'verschiebung' in json.dumps(th['abbildungen.kongruenz']['inhalt'])
    ok('47 Voraussetzungs-Paare in 26 Themen: 46 stehen in den Themen-Dateien (Abschnitte und Etappen); abbildungen.kongruenz_teil2:verschiebung hat keine eigene Datei (Teil-Thema, Lernziel im Stammthema abbildungen.kongruenz)')
    for k in K.ALLE:
        d = K.lade(k)
        assert len(d['teile']) == 5 and len(d['voraussetzungen']) == 4
    pg = B.PGX(b)
    try:
        B.nachbau(pg)
        erweitere_nachbau(pg)
        assert pg.q("select count(*) from schule.expedition") == '24' and pg.q("select count(*) from schule.expedition where status = 'freigegeben'") == '24'
        assert pg.q("select count(*) from schule.aufgabe where pool = 'expedition'") == '105'
        ok('Nachbau: 24 Expeditionen, alle freigegeben (inkl. 7-spielplatz, 7-preisentwicklung, 7-pflasterplatz), 105 Expedition-Teile, alle 26 Themen mit freigegebener Einheit und Karten')
        # --- 2. Abfragen im Nachbau
        bl = blocke()
        assert sorted(bl) == list('ABCDEFG')
        for n, q in bl.items():
            assert q.lower().startswith(('select', 'with')) and q.count(';') == 1 and not re.search(r'\b(insert|update|delete|drop|alter|create|truncate|grant|lock|set)\b', q, re.I), n
            pg.q(q)
        ok('Abfragen A bis F: jede ein einzelnes SELECT ohne Schreibwort, laufen im Nachbau ohne Fehler')
        a = pg.q(bl['A']); assert a == '24|24|0|0|105|21|21|1', a   # Nachbau hat 21 Stationen (die drei K7-Stationen kommen erst mit dem Stationen-Paket)
        c = pg.q(bl['C']).splitlines(); assert len(c) == 47 and all(l.endswith('|t') for l in c), c[:3]
        assert pg.q(bl['D']) == ''
        ok('Abfrage C liefert 47 Zeilen, ok überall true; Abfrage D (Schlüssel schon vergeben) leer')
        # kaputtes Paar wird sichtbar
        pg.sql("alter table schule.aufgabe disable trigger aufgabe_schutz; update schule.aufgabe set variante_gruppe = 'x' where pool = 'uebung' and variante_gruppe = 'thales';")
        c2 = pg.q(bl['C']).splitlines(); assert sum(l.endswith('|f') for l in c2) == 1 and any(l.startswith('geometrie.kreis|thales|') and l.endswith('|f') for l in c2)
        pg.sql("update schule.aufgabe set variante_gruppe = 'thales' where pool = 'uebung' and variante_gruppe = 'x'; alter table schule.aufgabe enable trigger aufgabe_schutz;")
        ok('Abfrage C zeigt ein fehlendes Lernziel (geometrie.kreis:thales) mit ok = false')
        # --- 3. Bindung aus Abfrage B, Pakete erzeugen
        bind = json.loads(pg.q(bl['B']))
        assert sorted(bind) == ['bezug', 'fremd_aufgabe', 'fremd_expedition', 'funktion'] and bind['fremd_expedition'][0] == 24 and bind['fremd_aufgabe'][0] == 105 and len(bind['bezug']) == 26
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / 'b.json').write_text(json.dumps(bind, ensure_ascii=False), encoding='utf-8')
            assert K.lade_bindung(Path(d) / 'b.json') == bind
            for beschr, f in (('Schlüssel fehlt', lambda x: x.pop('funktion')), ('md5 kurz', lambda x: x['fremd_aufgabe'].__setitem__(1, 'abc')), ('Thema fehlt', lambda x: x['bezug'].pop('geometrie.kreis')),
                              ('Einheit null', lambda x: x['bezug'].__setitem__('geometrie.kreis', [1, None])), ('Funktion fehlt', lambda x: x['funktion'].pop('schule.expedition_sichtbar(bigint, schule.expedition)')),
                              ('Anzahl Text', lambda x: x['fremd_expedition'].__setitem__(0, '24'))):
                x = json.loads(json.dumps(bind)); f(x); (Path(d) / 'x.json').write_text(json.dumps(x))
                r = erz('--pakete', '--bindung', str(Path(d) / 'x.json'))
                assert r.returncode != 0 and 'FEHLER' in r.stderr + r.stdout, beschr
        ok('Bindungsdatei: Format der Abfrage B wird gelesen; sechs Fehlerfälle (Schlüssel, md5, Thema, Einheit null, Funktion, Anzahl als Text) enden mit FEHLER')
        PAK.update(K.pakete(bind)); K.pruefe(PAK)
        gr = {n: len(t.encode()) for n, t in PAK.items()}
        ok(f'{len(PAK)} Pakete (13 mal probe, einspielen, ruecknahme_probe, ruecknahme): je ein do-Block, UTF-8, LF, kein BEGIN/COMMIT, Start in frischer Transaktion, Probe = Einspielen bis auf v_probe; größte {max(gr.values())} Byte, Grenze 19000')
        print('     Größen:', ', '.join(f'{k}={max(v for n, v in gr.items() if n.startswith(K.name(k)))}' for k in K.ALLE))

        def datei(n, fehler=None, ersetze=None, vorsatz=''):
            t = PAK[n]
            for x, y in (ersetze or []):
                assert x in t, x
                t = t.replace(x, y)
            assert '$rbpaketinhalt$' not in t
            return pg.sql(f"{vorsatz}do $rbpaket$ begin execute $rbpaketinhalt${t}$rbpaketinhalt$; end $rbpaket$;", fehler)
        zu = lambda: B.zustand(pg)  # noqa: E731
        s0 = zu()
        nm = {k: K.name(k) for k in K.ALLE}
        # --- 4. Probe
        for k in K.ALLE:
            o = datei(nm[k] + '_probe.sql', 'PROBELAUF bestanden')
        assert zu() == s0
        o = pg.sql(f"do $rbpaket$ begin execute $rbpaketinhalt${PAK[nm['6-pizzaabend'] + '_probe.sql']}$rbpaketinhalt$; end $rbpaket$;", 'PROBELAUF bestanden')
        assert '"zustand_vorher": "neu"' in o and '"sichtbar_fuer_kinder_ohne_test": 0' in o and '"kinder_ohne_test_mit_erfuellten_voraussetzungen": 1' in o and '"fehler": 0' in o, o[:1200]
        ok('Probe aller 13: "PROBELAUF bestanden … zurückgerollt", Zustand aller Tabellen unverändert; Bericht: neu, sichtbar für Kinder ohne Test 0 (ein Kind D erfüllt die Voraussetzungen, sieht sie aber nicht)')
        # Aufruf wie vom Projektleiter: begin; set local statement_timeout; do-Block mit execute; commit
        o = pg.sql(f"begin; set local statement_timeout = '120s'; do $rbpaket$ begin execute $rbpaketinhalt${PAK[nm['6-pizzaabend'] + '_probe.sql']}$rbpaketinhalt$; end $rbpaket$; commit;", 'PROBELAUF bestanden')
        assert zu() == s0
        ok('Aufruf "begin; set local statement_timeout = \'120s\'; do-Block mit execute des Pakettextes; commit;" funktioniert (Probe: Meldung, nichts geschrieben)')
        # --- 5. Einspielen
        vor = {}
        for i, k in enumerate(K.ALLE):
            vor[k] = zu()
            if i == 0:
                o = pg.sql(f"begin; set local statement_timeout = '120s'; do $rbpaket$ begin execute $rbpaketinhalt${PAK[nm[k] + '_einspielen.sql']}$rbpaketinhalt$; end $rbpaket$; commit;")
            else:
                o = datei(nm[k] + '_einspielen.sql')
            assert 'KL67 eingespielt' in o and '"zustand_vorher": "neu"' in o and '"status": "entwurf"' in o and '"teile": 5' in o and '"schreibzeilen_je_tabelle": {"aufgabe": 5, "expedition": 1}' in o and '"sichtbar_fuer_kinder_ohne_test": 0' in o, (k, o[-900:])
        assert pg.q("select count(*) from schule.expedition") == '37' and pg.q("select count(*) from schule.aufgabe where pool = 'expedition'") == '170'
        assert pg.q("select count(*) from schule.expedition where status = 'entwurf'") == '13'
        ok('Einspielen aller 13: je Expedition Kopf mit status entwurf, genau 5 Teile, geschrieben genau expedition 1 + aufgabe 5; Bestand danach 37 Expeditionen (24 freigegeben, 13 entwurf), 170 Teile')
        for k in K.ALLE:
            d = K.lade(k)
            for t in d['teile']:
                z = json.loads(pg.q(f"select jsonb_build_object('y', antworttyp, 'f', frage, 'a', antworten, 'o', loesung, 'h', tipp, 'w', loesungsweg, 'lz', variante_gruppe, 'pool', pool, 'frei', freigegeben) "
                                    f"from schule.aufgabe a join schule.expedition x on x.id = a.expedition_id where x.schluessel = '{k}' and a.teil = '{t['k']}'"))
                assert z['y'] == t['y'] and z['f'] == t['f'] and z['o'] == t['o'] and z['lz'] == t['bezug']['lernziel'] and z['pool'] == 'expedition' and z['frei'] is True, (k, t['k'])
                assert z['w'] == t['w'] and z['h'] == t.get('h') and z['a'] == t.get('a'), (k, t['k'])
            kopf = json.loads(pg.q(f"select to_jsonb(x) - 'id' - 'angelegt_am' - 'geaendert_am' from schule.expedition x where schluessel = '{k}'"))
            assert kopf['klasse'] == d['klasse'] and kopf['titel'] == d['titel'] and kopf['einleitung'] == d['einleitung'] and kopf['status'] == 'entwurf' and kopf['version'] == 1 and kopf['autor'] == d['autor']
            assert [(v['thema_schluessel'], v['lernziel']) for v in kopf['voraussetzungen']] == [(v['thema_schluessel'], v['lernziel']) for v in d['voraussetzungen']]
        ok('Einspielen = Soll: jedes Feld jedes der 65 Teile und jeder der 13 Köpfe (Klasse 6 bzw. 7, Titel, Einleitung, Autor, Voraussetzungen) wie die JSON-Datei')
        def kind(l):
            return sorted((x['schluessel'], x['zustand']) for x in json.loads(pg.q(f"select schule.expeditionen_kind({l})::text")) if x['schluessel'] in K.ALLE)
        assert kind(6) == [] and kind(1) == [] and kind(2) == [] and kind(5) == []
        assert kind(7) == sorted((k, 'angeboten') for k in K.ALLE), kind(7)
        ok('Sichtbarkeit: vier normale Kinder (darunter Kind D mit allen 47 Voraussetzungen) sehen keine der 13; Testkind sieht alle 13 (angeboten)')
        s1 = zu()
        for k in K.ALLE:
            o = datei(nm[k] + '_einspielen.sql')
            assert '"zustand_vorher": "fertig"' in o and '"schreibzeilen_je_tabelle": {}' in o, o[-600:]
            datei(nm[k] + '_probe.sql', 'PROBELAUF bestanden')
        assert zu() == s1
        ok('Zweiter Lauf (Einspielen und Probe) aller 13: "fertig", nichts geschrieben, Zustand aller Tabellen unverändert')
        # --- 6. Rücknahme
        for k in reversed(K.ALLE):
            datei(nm[k] + '_ruecknahme_probe.sql', 'PROBELAUF bestanden')
        assert zu() == s1
        # Angebotszeile eines Testkindes wird mitgelöscht, eines echten Kindes blockiert
        k = '7-treffpunkt'
        pg.sql(f"insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am) select 6, id, now() from schule.expedition where schluessel = '{k}';")
        z6 = zu()
        datei(nm[k] + '_ruecknahme.sql', 'Zeitanker')
        assert zu() == z6
        pg.sql(f"delete from schule.expedition_angebot where lernender_id = 6 and expedition_id = (select id from schule.expedition where schluessel = '{k}');")
        pg.sql(f"insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am) select 7, id, now() from schule.expedition where schluessel = '{k}';")
        o = datei(nm[k] + '_ruecknahme.sql')
        assert 'KL67 zurückgenommen' in o and '"angebote_testkinder_geloescht": 1' in o and '"teile_geloescht": 5' in o, o[-500:]
        assert zu() == vor[k]
        datei(nm[k] + '_einspielen.sql')
        ok('Rücknahme blockiert bei Angebot eines echten Kindes ("Zeitanker", nichts gelöscht); Angebot eines Testkindes wird mitgelöscht und gemeldet (1)')
        for k in reversed(K.ALLE):
            if k == '7-treffpunkt':
                o = datei(nm[k] + '_ruecknahme.sql')
            else:
                o = datei(nm[k] + '_ruecknahme.sql')
            assert 'KL67 zurückgenommen' in o and '"teile_geloescht": 5' in o and '"fehler": 0' in o, o[-500:]
            assert zu() == vor[k], k
        assert zu() == s0
        o = datei(nm['6-rezept'] + '_ruecknahme.sql')
        assert '"zustand_vorher": "schon_zurueck"' in o and zu() == s0
        ok('Rücknahme aller 13 in umgekehrter Reihenfolge: nach jeder ist der Zustand aller Tabellen md5-gleich zu dem vor dem Einspielen dieser Expedition, am Ende gleich dem Ausgangszustand; zweite Rücknahme "schon_zurueck"')
        # Reihenfolge der 13 egal: umgekehrt einspielen, dann in anderer Reihenfolge zurück
        for k in reversed(K.ALLE):
            datei(nm[k] + '_einspielen.sql')
        for k in K.ALLE:
            datei(nm[k] + '_ruecknahme.sql')
        assert zu() == s0
        ok('Reihenfolge der 13 untereinander ohne Bedeutung (umgekehrt einspielen, in Listenreihenfolge zurücknehmen: Ausgangszustand)')
        # --- 7. Abbrüche
        E, R = nm['7-treffpunkt'] + '_einspielen.sql', nm['7-treffpunkt'] + '_ruecknahme.sql'
        marke = '  execute v_sql_fp into v_fp_nach;'

        def abbruch(beschr, datei_, erw, vor_, nach_, ersetze=None):
            pg.sql(vor_); z = zu()
            datei(datei_, erw, ersetze)
            assert zu() == z, beschr
            pg.sql(nach_)
            ok(f'Abbruch: {beschr} -> "{erw}", nichts geschrieben')
        o = pg.sql(f"select pg_current_xact_id();\ndo $rbpaket$ begin execute $rbpaketinhalt${PAK[E]}$rbpaketinhalt$; end $rbpaket$;", 'Transaktionsnummer')
        assert zu() == s0
        for n in (E, R, nm['7-treffpunkt'] + '_probe.sql', nm['7-treffpunkt'] + '_ruecknahme_probe.sql'):
            pg.sql(f"select pg_current_xact_id();\ndo $rbpaket$ begin execute $rbpaketinhalt${PAK[n]}$rbpaketinhalt$; end $rbpaket$;", 'Transaktionsnummer')
        pg.sql(f"insert into schule.sterne (lernender_id, menge, grund, bezug) values (1, 1, 'x', 'y');\ndo $rbpaket$ begin execute $rbpaketinhalt${PAK[E]}$rbpaketinhalt$; end $rbpaket$;", 'Transaktionsnummer')
        pg.sql("delete from schule.sterne where grund = 'x'")
        ok('Start nach einer Schreibanweisung in derselben Transaktion (Transaktionsnummer schon vergeben): alle vier Paketarten brechen ab, nichts geschrieben')
        abbruch('Bezug-Einheit nur geprüft statt freigegeben', E, 'Bezug', "update schule.einheit set status = 'geprueft' where thema_id = (select id from schule.thema where schluessel = 'geometrie.kreis');",
                "update schule.einheit set status = 'freigegeben' where thema_id = (select id from schule.thema where schluessel = 'geometrie.kreis');")
        abbruch('Bestand der übrigen Expeditionen verändert (zusätzliche Expedition)', E, 'übrige Expeditionen', "insert into schule.expedition (schluessel, titel, status) values ('9-fremd', 'x', 'freigegeben');",
                "delete from schule.expedition where schluessel = '9-fremd';")
        abbruch('eine der drei Klasse-7-Expeditionen verändert (Titel)', E, 'übrige Expeditionen', "update schule.expedition set titel = 'x' where schluessel = '7-spielplatz';",
                "update schule.expedition set titel = (select titel from schule.expedition where schluessel = '7-preisentwicklung') where false;")
        pg.sql(f"update schule.expedition set titel = '{P.lade('7-spielplatz')['titel']}' where schluessel = '7-spielplatz';")
        abbruch('Bestand der übrigen Teile verändert', E, 'übrige Expedition-Teile', "update schule.aufgabe set freigegeben = false where id = (select min(id) from schule.aufgabe where pool = 'expedition');",
                "update schule.aufgabe set freigegeben = true where id = (select min(id) from schule.aufgabe where pool = 'expedition');")
        pg.sql("insert into schule.expedition (schluessel, klasse, titel, einleitung, autor, status) values ('7-treffpunkt', '{}', 'Anderer Titel', '', 'x', 'entwurf');")
        z = zu(); datei(E, 'Ausgangszustand'); assert zu() == z
        pg.sql("delete from schule.expedition where schluessel = '7-treffpunkt'")
        ok('Abbruch: gleichnamige, aber andere Expedition schon da -> "Ausgangszustand", nichts geschrieben')
        for beschr, sql, erw in (('Löschung in expedition_angebot', "delete from schule.expedition_angebot;", 'Fingerabdruck verändert: expedition_angebot'),
                                 ('Änderung in regel', "update schule.regel set wert = '1' where schluessel = 'sterne_expedition_geschafft';", 'Fingerabdruck verändert: regel'),
                                 ('Einfügen in sterne', "insert into schule.sterne (lernender_id, menge, grund, bezug) values (1, 1, 'x', 'y');", 'Fingerabdruck verändert: sterne'),
                                 ('Änderung der Klasse-7-Expedition 7-pflasterplatz', "update schule.expedition set titel = 'x' where schluessel = '7-pflasterplatz';", 'Fingerabdruck verändert: expedition'),
                                 ('Löschung eines Teils der Klasse-7-Expedition 7-spielplatz', "delete from schule.aufgabe where expedition_id = (select id from schule.expedition where schluessel = '7-spielplatz') and teil = 'e';", 'Fingerabdruck verändert: aufgabe')):
            datei(E, erw, [(marke, '  ' + sql + '\n' + marke)])
            assert zu() == s0, beschr
            ok(f'Negativtest eingeschleust "{beschr}": Fingerabdruck schlägt an, alles zurückgerollt')
        datei(E, 'Schreibprüfung', [(marke, "  update schule.lernender set zeitzone = zeitzone where id = 1;\n" + marke)])
        ok('Negativtest: Schreibzugriff ohne sichtbare Änderung wird von der xmin-Schreibprüfung gemeldet')
        datei(E, 'Funktionsergebnis unerwartet', [("v_res := schule.expedition_importieren(v_json, 'entwurf');", "v_res := schule.expedition_importieren(v_json, 'entwurf') - 'status';")])
        assert zu() == s0
        datei(E, 'sehen die Entwurfs-Expedition', [("x.status = 'entwurf' and not l.ist_test and schule.expedition_sichtbar(l.id, x);", "x.status = 'entwurf' and not l.ist_test and true;")])
        assert zu() == s0
        ok('Negativtest: fehlt "status" im Ergebnis der Importfunktion -> Abbruch; würde ein Kind ohne Teststatus die Entwurfs-Expedition sehen -> Abbruch "sehen die Entwurfs-Expedition", zurückgerollt')
        for sig, aend, teil in (('schule.expedition_importieren(jsonb, text)', "set statement_timeout = '5s'", 'expedition_importieren'),
                                ('schule.expedition_sichtbar(bigint, schule.expedition)', "set work_mem = '5MB'", 'expedition_sichtbar'),
                                ('schule.expedition_voraussetzungen_ok(bigint, schule.expedition)', "set work_mem = '5MB'", 'expedition_voraussetzungen_ok')):
            for n in (E, R):
                if teil == 'expedition_importieren' and n == R:
                    continue
                if teil == 'expedition_voraussetzungen_ok' and n == R:
                    continue
                pg.sql(f"alter function {sig} {aend};")
                pg.sql(f"do $rbpaket$ begin execute $rbpaketinhalt${PAK[n]}$rbpaketinhalt$; end $rbpaket$;", f'Funktion schule.{teil}')
                pg.sql(f"alter function {sig} reset {aend.split()[1]};")
                assert zu() == s0
        ok('Negativtest: Importfunktion, Sichtbarkeits- und Voraussetzungsfunktion im Nachbau verändert -> Paket bricht vor dem Schreiben mit "Paket erwartet md5 …" ab (Rücknahme: die Sichtbarkeitsfunktion)')
        # Bindung veraltet: die alten Werte (21 Expeditionen) aus tools/expedition_real.json
        real = json.loads((WURZEL / 'tools' / 'expedition_real.json').read_text(encoding='utf-8'))
        alt = dict(bind, fremd_expedition=real['fremd_expedition'], fremd_aufgabe=real['fremd_aufgabe'])
        pa_alt = K.pakete(alt)
        z = zu()
        pg.sql(f"do $rbpaket$ begin execute $rbpaketinhalt${pa_alt[nm['6-sparbuch'] + '_probe.sql']}$rbpaketinhalt$; end $rbpaket$;", 'übrige Expeditionen: Paket erwartet 21|')
        pg.sql(f"do $rbpaket$ begin execute $rbpaketinhalt${pa_alt[nm['6-sparbuch'] + '_einspielen.sql']}$rbpaketinhalt$; end $rbpaket$;", 'übrige Expeditionen: Paket erwartet 21|')
        assert zu() == z
        ok('Veraltete Bindung (alte Werte 21 Expeditionen / 90 Teile): Probe und Einspielen brechen ab, nichts geschrieben')
        # Unterschied Probe/Einspielen nur in v_probe und Dateigrößen
        for k in K.ALLE:
            assert PAK[nm[k] + '_probe.sql'].replace('v_probe boolean := true;', 'v_probe boolean := false;') == PAK[nm[k] + '_einspielen.sql']
        ok('Probe und Einspielen (und Rücknahme-Probe/Rücknahme) unterscheiden sich nur in der Zeile v_probe')
        # Rücknahme-Paket schreibt nichts, wenn ein Kind Teile beantwortet hat
        datei(E)
        pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, client_id, richtig) select 7, a.id, 'c1', true from schule.aufgabe a join schule.expedition x on x.id = a.expedition_id where x.schluessel = '7-treffpunkt' and a.teil = 'a';")
        z = zu(); datei(R, 'versuch.aufgabe_id'); assert zu() == z
        ok('Rücknahme bricht ab, sobald ein Kind einen Teil beantwortet hat (versuch.aufgabe_id), nichts geschrieben')
    finally:
        pg.ende()
    print(f'\nOK ({Z["n"]} Prüfpunkte, lokaler Nachbau PostgreSQL)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
