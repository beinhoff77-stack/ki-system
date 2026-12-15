"""Test für Stationen- und Freigabe-Pakete der 13 Expeditionen Klasse 6 und 7 (tools/expedition_kl67_paket.py --stationen).
Aufruf: python3 -I -B tools/tests/expedition_kl67_stationen_freigabe_test.py  (Ende: OK, Rückgabewert 0)

Lokale, leere PostgreSQL-Instanz (Nachbau, NICHT die echte Datenbank). Aufbau wie die echte Datenbank am 15.12. (Zustand C):
  Nachbau der Klasse-7-Pakete (expedition_paket_test.nachbau: Tabellen und Bestand wie live) + die AUSGELIEFERTEN Staffel-Pakete (Regel und Funktionen, tools/tests/aus/ex_staffel_*) + Themen, Einheiten und
  Übungskarten der 47 Voraussetzungs-Paare + die drei Klasse-7-Expeditionen freigegeben und ihre drei Stationen (24 Expeditionen, 24 Stationen, 24 Zuordnungen, 1 Angebot) + die 13 Entwürfe,
  eingespielt mit den ausgelieferten Entwurfs-Paketen (24 freigegeben, 13 Entwurf, 170 Teile = Stand der echten Datenbank).
Die Bindungswerte stammen aus den Abfragen B und G der Abfrage-Datei, im Nachbau ausgeführt (so wie der Projektleiter sie in der echten Datenbank ausführt).
Staffel-Regel (Abstand in Lerntagen): im Nachbau mit den echten Funktionstexten der Pakete abgebildet (expedition_zustand, expedition_wartend, expedition_staffel_nachziehen, expedition_stand,
  Trigger auf karte_stand und lerntag). NICHT nachgebaut: die BEFORE-Trigger der Lernkarte, die Anmeldung, die API-Hüllen, die Kartenfunktion reise_karte."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import expedition_k7a_gemeinsam_test as G  # noqa: E402
import expedition_kl67_paket as K  # noqa: E402
import expedition_kl67_paket_test as KT  # noqa: E402
import expedition_paket as P  # noqa: E402
import expedition_paket_test as B  # noqa: E402

Z = {'n': 0}
PAK = {}     # Entwurfs-Pakete (52)
SF = {}      # Stationen- und Freigabe-Pakete (8)
ST = 'expedition_kl67_stationen'
FG = 'expedition_kl67_freigabe'


def ok(t):
    Z['n'] += 1
    print('  ok  ' + t, flush=True)


def tabellen_diff(a, b):
    """Welche Tabellen unterscheiden sich zwischen zwei Ergebnissen von B.zustand?"""
    da = dict(x.split(':', 1) for x in a.splitlines()); db = dict(x.split(':', 1) for x in b.splitlines())
    return sorted(t for t in set(da) | set(db) if da.get(t) != db.get(t))


def main():
    b = B.T.pg_bin()
    if not b:
        print('FEHLER: kein Postgres gefunden'); return 1
    G._kopf_der_meldung()

    def erz(*a):
        return subprocess.run([sys.executable, '-I', '-B', str(WURZEL / 'tools' / 'expedition_kl67_paket.py'), *a], capture_output=True, text=True)
    # --- 0. Erzeuger ohne Bindungsdatei: harter Fehler mit klarer Meldung
    with tempfile.TemporaryDirectory() as d:
        r = erz('--stationen', '--bindung-stationen', str(Path(d) / 'gibt_es_nicht.json'))
        assert r.returncode != 0 and 'FEHLER' in r.stderr + r.stdout and 'Abfrage G' in r.stderr + r.stdout and 'bindung_stationen' in r.stderr + r.stdout, r.stdout + r.stderr
    if not K.BINDUNG_SF_PFAD.exists():
        r = erz('--stationen'); assert r.returncode != 0 and 'FEHLER' in r.stderr + r.stdout and 'Abfrage G' in r.stderr + r.stdout
    r = erz('--abfragen', '--pruefen'); assert r.returncode == 0, r.stdout + r.stderr
    ok('Abfrage-Datei stimmt mit dem Erzeuger überein; --stationen ohne Bindungsdatei endet mit FEHLER und nennt Abfrage G (kein stiller Rückfall)')
    # --- 1. Stationsdaten
    sts = K.stationen()
    assert len(sts) == 13 and [x['key'] for x in sts] == K.ALLE
    for x in sts:
        assert re.fullmatch(r'-\d{2}\.\d{5}', x['b']) and re.fullmatch(r'-?\d{1,3}\.\d{5}', x['l']), x
    ok('13 Stationen: Namen eindeutig und nicht in aufbau-vorschlag.json, Breite südlich 60 Grad, fünf Nachkommastellen, keine näher als 1 Grad in Breite UND Länge an einer anderen (24 vorhandene und 13 neue)')
    pg = B.PGX(b)
    try:
        B.nachbau(pg)
        G.staffel_schicht(pg)
        KT.erweitere_nachbau(pg)
        # Stationen 22 bis 24 und ihre Zuordnung (wie in der echten Datenbank seit dem Klasse-7-Stationen-Paket)
        for x in P.stationen():
            pg.sql(f"with s as (insert into schule.reise_station (name, betreiber, breite, laenge) values ('{x['name']}', '{x['betreiber']}', {x['b']}, {x['l']}) returning id) "
                   f"insert into schule.reise_station_expedition (expedition_id, station_id) select e.id, s.id from schule.expedition e, s where e.schluessel = '{x['key']}';")
        pg.sql("insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am) select 1, id, now() - interval '3 days' from schule.expedition where schluessel = '5-pyramide' on conflict do nothing;")
        bl = KT.blocke(); assert sorted(bl) == list('ABCDEFG')
        bind = json.loads(pg.q(bl['B']))
        K.PAK = None
        PAK.update(K.pakete(bind)); K.pruefe(PAK)
        nm = {k: K.name(k) for k in K.ALLE}
        z_c = B.zustand(pg)
        a = pg.q(bl['A']); assert a == '24|24|0|0|105|24|24|1', a
        ok('Nachbau (Zustand C): 24 Expeditionen (alle freigegeben), 105 Expedition-Teile, 24 Stationen, 24 Zuordnungen, 1 Angebot; Staffel-Funktionen der Pakete eingespielt (md5 expedition_zustand = echte Datenbank)')
        for k in K.ALLE:
            B.PAK.clear(); PAK  # (nur zur Klarheit: die Entwurfs-Pakete laufen über pg.paket)
            o = pg.paket(PAK[nm[k] + '_einspielen.sql'])
            assert 'KL67 eingespielt' in o and '"status": "entwurf"' in o, (k, o[-500:])
        a = pg.q(bl['A']); assert a == '37|24|0|13|170|24|24|1', a
        ok('Entwürfe mit den ausgelieferten Paketen eingespielt: 37 Expeditionen (24 freigegeben, 13 entwurf), 170 Teile, 24 Stationen, 24 Zuordnungen, 1 Angebot (= Stand der echten Datenbank vom 15.12.)')
        z_e = B.zustand(pg)
        # --- 2. Abfragen F und G
        f = pg.q(bl['F']).split('|')
        assert f[0].startswith('[24, ') and f[1].startswith('[24, ') and f[3] == '0' and f[4] == '0', f
        g = json.loads(pg.q(bl['G']))
        assert sorted(g) == ['bezug', 'fremd_aufgabe', 'fremd_expedition', 'fremd_station', 'fremd_station_expedition', 'funktion'], sorted(g)
        assert g['fremd_station'][0] == 24 and g['fremd_station_expedition'][0] == 24 and g['fremd_expedition'][0] == 24 and g['fremd_aufgabe'][0] == 105 and len(g['bezug']) == 26
        assert sorted(g['funktion']) == sorted(K.FUNKTIONEN_SF)
        assert g['fremd_expedition'] == bind['fremd_expedition'] and g['fremd_aufgabe'] == bind['fremd_aufgabe'] and g['bezug'] == bind['bezug'], 'G und B stimmen in den gemeinsamen Werten überein'
        for n, q in ((n, bl[n]) for n in 'FG'):
            assert q.lower().startswith('select') and q.count(';') == 1 and not re.search(r'\b(insert|update|delete|drop|alter|create|truncate|grant|lock|set)\b', q, re.I), n
        ok('Abfragen F und G: je ein einzelnes SELECT ohne Schreibwort; F: 24 Stationen, 24 Zuordnungen, Namen frei (0), keine vorhandene Station näher als 1 Grad (0); G: EIN JSON mit fremd_expedition, fremd_aufgabe, fremd_station, '
           'fremd_station_expedition, bezug (26 Themen), funktion (3 md5); die gemeinsamen Werte sind gleich denen aus B')
        # kaputtes G-Ergebnis wird vom Erzeuger abgelehnt
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / 'g.json').write_text(json.dumps(g, ensure_ascii=False), encoding='utf-8')
            assert K.lade_bindung_sf(Path(d) / 'g.json') == g
            for beschr, fn in (('fremd_station fehlt', lambda x: x.pop('fremd_station')), ('md5 kurz', lambda x: x['fremd_station_expedition'].__setitem__(1, 'abc')),
                               ('Zustandsfunktion fehlt', lambda x: x['funktion'].pop('schule.expedition_zustand(bigint, schule.expedition)')),
                               ('Thema fehlt', lambda x: x['bezug'].pop('geometrie.kreis')), ('Anzahl als Text', lambda x: x['fremd_station'].__setitem__(0, '24'))):
                x = json.loads(json.dumps(g)); fn(x); (Path(d) / 'x.json').write_text(json.dumps(x))
                r = erz('--stationen', '--bindung-stationen', str(Path(d) / 'x.json'))
                assert r.returncode != 0 and 'FEHLER' in r.stderr + r.stdout, beschr
        ok('Bindungsdatei der Abfrage G: gültige wird gelesen; fünf Fehlerfälle (Schlüssel, md5, Zustandsfunktion, Thema, Anzahl als Text) enden mit FEHLER')
        SF.update(K.pakete_sf(g)); K.pruefe_sf(SF)
        gr = {n: len(t.encode()) for n, t in SF.items()}
        ok('8 Pakete (Stationen und Freigabe je probe, einspielen, ruecknahme_probe, ruecknahme): je ein do-Block, UTF-8, LF, kein BEGIN/COMMIT, Start in frischer Transaktion, Probe = Einspielen bis auf v_probe; Größen: '
           + ', '.join(f'{n[len("expedition_kl67_"):-4]}={v}' for n, v in sorted(gr.items())) + '; Grenze 19000')

        def datei(n, fehler=None, ersetze=None, vorsatz=''):
            t = SF[n]
            for x, y in (ersetze or []):
                assert x in t, x
                t = t.replace(x, y)
            assert '$rbpaketinhalt$' not in t
            return pg.sql(f"{vorsatz}do $rbpaket$ begin execute $rbpaketinhalt${t}$rbpaketinhalt$; end $rbpaket$;", fehler)
        zu = lambda: B.zustand(pg)  # noqa: E731
        # --- 3. Stationen: Probe
        datei(ST + '_probe.sql', 'PROBELAUF bestanden'); assert zu() == z_e
        o = pg.sql(f"begin; set local statement_timeout = '120s'; do $rbpaket$ begin execute $rbpaketinhalt${SF[ST + '_probe.sql']}$rbpaketinhalt$; end $rbpaket$; commit;", 'PROBELAUF bestanden')
        assert zu() == z_e and '"zustand_vorher": "leer"' in o and '"fehler": 0' in o, o[:900]
        assert pg.q("select count(*) from schule.reise_station") == '24' and pg.q("select count(*) from schule.reise_station_expedition") == '24'
        datei(ST + '_ruecknahme_probe.sql', 'PROBELAUF bestanden'); assert zu() == z_e
        ok('Stationen-Probe (auch im Aufruf "begin; set local statement_timeout = \'120s\'; do-Block mit execute des Pakettextes; commit;"): "PROBELAUF bestanden … zurückgerollt", Zustand aller Tabellen unverändert (24 Stationen, 24 Zuordnungen)')
        # --- 4. Stationen: Einspielen legt genau 13 + 13 an, sonst nichts
        o = pg.sql(f"begin; set local statement_timeout = '120s'; do $rbpaket$ begin execute $rbpaketinhalt${SF[ST + '_einspielen.sql']}$rbpaketinhalt$; end $rbpaket$; commit;")
        assert 'KL67 Stationen eingespielt' in o and '"zustand_vorher": "leer"' in o and '"schreibzeilen_je_tabelle": {"reise_station": 13, "reise_station_expedition": 13}' in o and '"fehler": 0' in o, o[-900:]
        z_s = zu()
        assert tabellen_diff(z_e, z_s) == ['reise_station:', 'reise_station_expedition:'] or sorted(t.split(':')[0] for t in tabellen_diff(z_e, z_s)) == ['reise_station', 'reise_station_expedition'], tabellen_diff(z_e, z_s)
        assert pg.q("select count(*) from schule.reise_station") == '37' and pg.q("select count(*) from schule.reise_station_expedition") == '37'
        for x in sts:
            r = pg.q(f"select st.name || '|' || st.betreiber || '|' || st.breite || '|' || st.laenge from schule.reise_station_expedition se join schule.reise_station st on st.id = se.station_id "
                     f"join schule.expedition e on e.id = se.expedition_id where e.schluessel = '{x['key']}'")
            assert r == f"{x['name']}|{x['betreiber']}|{x['b']}|{x['l']}", (x, r)
        assert pg.q("select string_agg(status, ',' order by schluessel) from schule.expedition where schluessel = any(array[" + ','.join(f"'{k}'" for k in K.ALLE) + "])") == ','.join(['entwurf'] * 13)
        ok('Stationen-Einspielen: genau 13 Zeilen reise_station und 13 Zeilen reise_station_expedition (Bericht: schreibzeilen {reise_station 13, reise_station_expedition 13}); alle übrigen Tabellen md5-gleich; '
           'Name, Betreiber, Breite, Länge und Zuordnung jeder der 13 wie im Erzeuger; die 13 Expeditionen bleiben Entwurf; Bestand 37 Stationen, 37 Zuordnungen')
        # --- 5. zweites Einspielen
        o = datei(ST + '_einspielen.sql'); assert zu() == z_s and '"zustand_vorher": "fertig"' in o and '"schreibzeilen_je_tabelle": {}' in o, o[-500:]
        datei(ST + '_probe.sql', 'PROBELAUF bestanden'); assert zu() == z_s
        ok('Stationen, zweites Einspielen (und zweite Probe): "fertig", nichts geschrieben, Zustand aller Tabellen unverändert')
        # --- 6. Rücknahme
        datei(ST + '_ruecknahme_probe.sql', 'PROBELAUF bestanden'); assert zu() == z_s
        o = datei(ST + '_ruecknahme.sql')
        assert 'KL67 Stationen zurückgenommen' in o and '"stationszeilen_geloescht": 13' in o and '"zuordnungen_geloescht": 13' in o and '"fehler": 0' in o, o[-500:]
        assert zu() == z_e
        o = datei(ST + '_ruecknahme.sql'); assert '"zustand_vorher": "schon_zurueck"' in o and zu() == z_e
        ok('Stationen-Rücknahme: Probe ändert nichts; Rücknahme löscht genau 13 + 13 Zeilen und stellt den Zustand aller Tabellen md5-gleich zum Ausgangszustand her; zweite Rücknahme "schon_zurueck", nichts geschrieben')
        # Freigabe vor den Stationen: Abbruch
        fr0 = zu()
        datei(FG + '_probe.sql', 'zuerst das Stationen-Paket'); datei(FG + '_einspielen.sql', 'zuerst das Stationen-Paket')
        assert zu() == fr0 and pg.q("select count(*) from schule.expedition where status = 'freigegeben'") == '24'
        ok('Freigabe vor den Stationen (Probe und Einspielen): Abbruch "zuerst das Stationen-Paket", nichts geschrieben (Reihenfolge erzwungen)')
        datei(ST + '_einspielen.sql'); z_s = zu()   # neue Ids der Stationszeilen: Zustand neu merken
        # Zustand für die Freigabe: Kind 6 (echt, erfüllt alle 47 Paare, kein Angebot), Testkind 7
        # --- 7. Freigabe: Probe
        ang_vor = pg.q("select count(*) || '|' || coalesce(md5(string_agg(a::text, ',' order by lernender_id, expedition_id)), '-') from schule.expedition_angebot a")
        kopf_vor = pg.q("select md5(string_agg(md5((to_jsonb(x) - 'status')::text), ',' order by x.id)) from schule.expedition x")
        stand6_vor = json.loads(pg.q("select schule.expedition_stand(6)::text")); stand7_vor = json.loads(pg.q("select schule.expedition_stand(7)::text"))
        assert stand6_vor['angeboten'] == 0 and stand6_vor['wartend'] == [] and stand6_vor['stationen_gesamt'] == 24, stand6_vor
        datei(FG + '_probe.sql', 'PROBELAUF bestanden'); assert zu() == z_s
        o = pg.sql(f"begin; set local statement_timeout = '120s'; do $rbpaket$ begin execute $rbpaketinhalt${SF[FG + '_probe.sql']}$rbpaketinhalt$; end $rbpaket$; commit;", 'PROBELAUF bestanden')
        assert zu() == z_s and 'Neu freizugeben: 13' in o, o[:600]
        datei(FG + '_ruecknahme_probe.sql', 'PROBELAUF bestanden'); assert zu() == z_s
        ok('Freigabe-Probe (auch im Aufruf mit begin/set local/commit): "PROBELAUF bestanden … Neu freizugeben: 13", Zustand aller Tabellen unverändert; Probe der Freigabe-Rücknahme ändert ebenfalls nichts')
        # --- 8. Freigabe einspielen
        o = pg.sql(f"begin; set local statement_timeout = '120s'; do $rbpaket$ begin execute $rbpaketinhalt${SF[FG + '_einspielen.sql']}$rbpaketinhalt$; end $rbpaket$; commit;")
        assert 'KL67 freigegeben (13)' in o, o[-600:]
        z_f = zu()
        assert [t.split(':')[0] for t in tabellen_diff(z_s, z_f)] == ['expedition'], tabellen_diff(z_s, z_f)
        assert pg.q("select count(*) from schule.expedition where status = 'freigegeben'") == '37' and pg.q("select count(*) from schule.expedition where status = 'entwurf'") == '0'
        assert pg.q("select md5(string_agg(md5((to_jsonb(x) - 'status')::text), ',' order by x.id)) from schule.expedition x") == kopf_vor
        assert pg.q("select count(*) from schule.expedition where schluessel = any(array[" + ','.join(f"'{k}'" for k in K.ALLE) + "]) and version = 1") == '13'
        ok('Freigabe: ändert nur die Tabelle expedition, und dort nur die Spalte status der 13 Köpfe (md5 über alle Spalten außer status vor und nach der Freigabe gleich, alle 37 Expeditionen); alle übrigen Tabellen '
           'md5-gleich (aufgabe, expedition_angebot, reise_station, reise_station_expedition, karte_stand, versuch …); 37 freigegeben, 0 Entwurf')
        # --- 9. kein Sofortangebot durch die Freigabe allein (Staffel im Nachbau abgebildet)
        assert pg.q("select count(*) || '|' || coalesce(md5(string_agg(a::text, ',' order by lernender_id, expedition_id)), '-') from schule.expedition_angebot a") == ang_vor
        assert len(re.findall(r'"kinder_ohne_test_sofort_angeboten": 0', o)) == 13 and len(re.findall(r'"testkinder_angeboten": 0', o)) == 13, o[-1500:]
        s6 = json.loads(pg.q("select schule.expedition_stand(6)::text")); s7 = json.loads(pg.q("select schule.expedition_stand(7)::text")); s1 = json.loads(pg.q("select schule.expedition_stand(1)::text"))
        assert s6['angeboten'] == 0 and s6['vorn'] == 0 and s6['stationen_gesamt'] == 37, s6
        assert sorted(s6['wartend']) == sorted(K.ALLE) and sorted(s7['wartend']) == sorted(K.ALLE), (s6['wartend'], s7['wartend'])
        assert s1['stationen_gesamt'] == 37 and s1['wartend'] == [] and s1['angeboten'] == 0, s1   # Kind 1 erfüllt keine Voraussetzung der 13
        assert json.loads(pg.q("select schule.expeditionen_kind(6)::text")) == [] or all(x['zustand'] != 'angeboten' for x in json.loads(pg.q("select schule.expeditionen_kind(6)::text")) if x['schluessel'] in K.ALLE)
        ok('Kein Sofortangebot: Angebotstabelle vor und nach der Freigabe byte-gleich (1 Zeile); Bericht je Expedition "kinder_ohne_test_sofort_angeboten 0" (13 mal) und "testkinder_angeboten 0"; Kind 6 (erfüllt alle '
           'Voraussetzungen, kein Angebot): angeboten 0, vorn 0, die 13 stehen als wartend (Platz "bald"), stationen_gesamt 37; gleiches für das Testkind')
        # Der nächste Anstoß (Staffel): genau EIN Angebot, der Rest wartet; weiterer Anstoß am selben Tag nichts
        n0 = pg.q("select count(*) from schule.expedition_angebot where lernender_id = 6"); assert n0 == '0'
        pg.sql("select schule.expedition_angebot_pruefen(6);")
        n1 = pg.q("select count(*) from schule.expedition_angebot where lernender_id = 6"); pg.sql("select schule.expedition_angebot_pruefen(6); select schule.expedition_angebot_pruefen(6);")
        n2 = pg.q("select count(*) from schule.expedition_angebot where lernender_id = 6")
        s6 = json.loads(pg.q("select schule.expedition_stand(6)::text"))
        assert (n1, n2) == ('1', '1') and s6['angeboten'] == 1 and len(s6['wartend']) == 12 and s6['abstand_lerntage'] == 15, (n1, n2, s6)
        ok('Staffel (Abstand 15 Lerntage) im Nachbau: der erste Anstoß nach der Freigabe gibt Kind 6 genau EIN Angebot, weitere Anstöße am selben Tag keines (angeboten 1, wartend 12, abstand_lerntage 15)')
        # --- 10. Rücknahme der Freigabe
        pg.sql("delete from schule.expedition_angebot where lernender_id = 6;")   # (Aufräumen der Probe-Angebote von Kind 6 für die folgenden Vergleiche; das ist der Zustand z_f)
        assert zu() == z_f
        # Testkind-Angebot wird mitgelöscht
        pg.sql("insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am) select 7, id, now() from schule.expedition where schluessel = '6-sparbuch';")
        datei(FG + '_ruecknahme_probe.sql', 'PROBELAUF bestanden')
        o = datei(FG + '_ruecknahme.sql')
        assert 'KL67 Freigabe zurückgenommen' in o and '"zurueckgesetzt": 13' in o and '"angebote_testkinder_geloescht": 1' in o and '"fehler": 0' in o, o[-500:]
        assert zu() == z_s
        o = datei(FG + '_ruecknahme.sql'); assert '"zurueckgesetzt": 0' in o and zu() == z_s
        ok('Freigabe-Rücknahme: setzt genau die 13 Köpfe auf Entwurf zurück, das Angebot eines Testkindes (1) wird mitgelöscht und gemeldet; Zustand aller Tabellen md5-gleich zu vor der Freigabe; zweite Rücknahme: 0 zurückgesetzt, nichts geschrieben')
        datei(FG + '_einspielen.sql'); assert zu() == z_f
        # Angebot eines echten Kindes: Rücknahme bricht ab (Probe auch)
        pg.sql("insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am) select 6, id, now() from schule.expedition where schluessel = '7-treffpunkt';")
        zz = zu()
        datei(FG + '_ruecknahme.sql', 'Zeitanker'); datei(FG + '_ruecknahme_probe.sql', 'Zeitanker')
        assert zu() == zz and pg.q("select count(*) from schule.expedition where status = 'freigegeben'") == '37'
        pg.sql("delete from schule.expedition_angebot where lernender_id = 6;")
        ok('Freigabe-Rücknahme bricht ab (und ihre Probe), sobald ein echtes Kind ein Angebot hat: "Zeitanker", nichts geändert, alle 37 Expeditionen bleiben freigegeben')
        # Antwort eines echten Kindes (ohne Angebot): Rücknahme bricht ab
        pg.sql("insert into schule.versuch (lernender_id, aufgabe_id, client_id, richtig) select 6, a.id, 'c-ant', true from schule.aufgabe a join schule.expedition x on x.id = a.expedition_id where x.schluessel = '6-rezept' and a.teil = 'b';")
        zz = zu()
        datei(FG + '_ruecknahme.sql', 'versuch.aufgabe_id'); datei(FG + '_ruecknahme_probe.sql', 'versuch.aufgabe_id')
        assert zu() == zz
        o = datei(ST + '_ruecknahme.sql', 'zuerst die Freigabe zurücknehmen'); assert zu() == zz
        pg.sql("delete from schule.versuch where client_id = 'c-ant'; delete from schule.lerntag where lernender_id = 6; delete from schule.expedition_angebot where lernender_id = 6;"); assert zu() == z_f, tabellen_diff(zu(), z_f)
        ok('Freigabe-Rücknahme bricht ab, sobald ein Kind einen Teil beantwortet hat (versuch.aufgabe_id), nichts geändert; die Stationen-Rücknahme bricht ab, solange die Expeditionen freigegeben sind ("zuerst die Freigabe zurücknehmen")')
        # Rücknahme der ganzen Kette
        datei(FG + '_ruecknahme.sql'); datei(ST + '_ruecknahme.sql'); assert zu() == z_e
        ok('Rücknahme der ganzen Kette (Freigabe, Stationen): Zustand aller Tabellen md5-gleich zum Stand mit den 13 Entwürfen vor den Stationen')
        datei(ST + '_einspielen.sql'); datei(FG + '_einspielen.sql'); z_f = zu(); z_s = None
        # --- 11. Abbrüche
        nm_alle = "array[" + ','.join(f"'{k}'" for k in K.ALLE) + "]"
        marke = '  execute v_sql_fp into v_fp_nach;'

        def abbruch(beschr, d_, erw, vor_, nach_, ersetze=None):
            pg.sql(vor_); z = zu()
            datei(d_, erw, ersetze)
            assert zu() == z, beschr
            pg.sql(nach_)
            ok(f'Abbruch: {beschr} -> "{erw}", nichts geschrieben')
        pg.sql(f"update schule.expedition set status = 'entwurf' where schluessel = any({nm_alle});")   # Rückweg für die Abbruch-Tests: Stationen da, Freigabe offen
        z_a = zu()
        abbruch('Freigabe: Bezug-Einheit nur geprüft statt freigegeben', FG + '_einspielen.sql', 'keine freigegebene Einheit',
                "update schule.einheit set status = 'geprueft' where thema_id = (select id from schule.thema where schluessel = 'geometrie.kreis');",
                "update schule.einheit set status = 'freigegeben' where thema_id = (select id from schule.thema where schluessel = 'geometrie.kreis');")
        abbruch('Freigabe: Station einer Expedition weicht ab (Breite geändert)', FG + '_einspielen.sql', 'Station Logistikstützpunkt Sky Blu fehlt oder weicht ab',
                "update schule.reise_station set breite = breite + 0.00001 where name = 'Logistikstützpunkt Sky Blu';", "update schule.reise_station set breite = breite - 0.00001 where name = 'Logistikstützpunkt Sky Blu';")
        abbruch('Freigabe: Bestand der übrigen Expeditionen verändert', FG + '_einspielen.sql', 'übrige Expeditionen',
                "update schule.expedition set titel = 'x' where schluessel = '7-spielplatz';", f"update schule.expedition set titel = '{P.lade('7-spielplatz')['titel']}' where schluessel = '7-spielplatz';")
        abbruch('Freigabe: Teil einer der 13 verändert (Teile-Hash)', FG + '_einspielen.sql', 'Teile weichen ab',
                "update schule.aufgabe set loesungsweg = loesungsweg || 'x' where id = (select min(a.id) from schule.aufgabe a join schule.expedition x on x.id = a.expedition_id where x.schluessel = '7-treffpunkt');",
                "update schule.aufgabe set loesungsweg = left(loesungsweg, -1) where id = (select min(a.id) from schule.aufgabe a join schule.expedition x on x.id = a.expedition_id where x.schluessel = '7-treffpunkt');")
        abbruch('Stationen: übrige Station verändert (Betreiber)', ST + '_ruecknahme.sql', 'übrige Stationen', "update schule.reise_station set betreiber = 'x' where name = 'Palmer-Station';",
                "update schule.reise_station set betreiber = 'USA' where name = 'Palmer-Station';")
        abbruch('Stationen: übrige Zuordnung verändert', ST + '_ruecknahme_probe.sql', 'übrige Zuordnungen',
                "update schule.reise_station_expedition set station_id = (select id from schule.reise_station where name = 'Kunlun-Station') where expedition_id = (select id from schule.expedition where schluessel = '7-spielplatz');",
                "update schule.reise_station_expedition set station_id = (select id from schule.reise_station where name = 'Concordia-Station') where expedition_id = (select id from schule.expedition where schluessel = '7-spielplatz');")
        # Stationen einspielen: eine der 13 Stationen mit anderen Werten schon da
        pg.sql(f"select schule.expedition_angebot_pruefen(1);")   # (ohne Wirkung auf Kind 1: Staffel)
        z = zu(); datei(ST + '_ruecknahme.sql')   # Stationen entfernen (Köpfe stehen auf Entwurf)
        pg.sql("insert into schule.reise_station (name, betreiber, breite, laenge) values ('Tor-Station', 'Norwegen', -71.88948, 5.15956);")
        z2 = zu(); datei(ST + '_einspielen.sql', 'Ausgangszustand der Stationen'); assert zu() == z2
        pg.sql("delete from schule.reise_station where name = 'Tor-Station';")
        datei(ST + '_einspielen.sql'); z = zu()
        ok('Abbruch: eine der 13 Stationen mit anderen Werten schon da (halber Zustand) -> "Ausgangszustand der Stationen", nichts geschrieben')
        for beschr, sql, erw in (('Löschung in expedition_angebot', "delete from schule.expedition_angebot;", 'Fingerabdruck verändert: expedition_angebot'),
                                 ('Einfügen in sterne', "insert into schule.sterne (lernender_id, menge, grund, bezug) values (1, 1, 'x', 'y');", 'Fingerabdruck verändert: sterne'),
                                 ('Änderung einer übrigen Station', "update schule.reise_station set laenge = laenge + 1 where name = 'Palmer-Station';", 'Fingerabdruck verändert: reise_station')):
            for d_, mk in ((ST + '_einspielen.sql', marke), (ST + '_ruecknahme.sql', marke), (FG + '_einspielen.sql', marke), (FG + '_ruecknahme.sql', marke)):
                # Ausgangslage je Paket: Stationen-Einspielen ohne Stationen; sonst Stationen da, Köpfe entwurf (Freigabe-Rücknahme: freigegeben)
                if 'Logistikstützpunkt Sky Blu' in pg.sql("select name from schule.reise_station where name = 'Logistikstützpunkt Sky Blu';"):
                    if d_ == ST + '_einspielen.sql':
                        pg.sql(f"update schule.expedition set status = 'entwurf' where schluessel = any({nm_alle});"); datei(ST + '_ruecknahme.sql')
                elif d_ != ST + '_einspielen.sql':
                    datei(ST + '_einspielen.sql')
                pg.sql(f"update schule.expedition set status = '{'freigegeben' if d_ == FG + '_ruecknahme.sql' else 'entwurf'}' where schluessel = any({nm_alle});")
                zv = zu()
                datei(d_, erw, [(mk, '  ' + sql + '\n' + mk)])
                assert zu() == zv, (beschr, d_)
        pg.sql(f"update schule.expedition set status = 'entwurf' where schluessel = any({nm_alle});")
        z = zu()
        ok('Negativtests eingeschleust (Löschung in expedition_angebot, Einfügen in sterne, Änderung einer übrigen Station), je in Stationen-Einspielen, Stationen-Rücknahme, Freigabe, Freigabe-Rücknahme: der Fingerabdruck schlägt an, alles zurückgerollt')
        datei(FG + '_einspielen.sql', 'Schreibprüfung', [(marke, "  update schule.lernender set zeitzone = zeitzone where id = 1;\n" + marke)])
        datei(ST + '_ruecknahme.sql', 'Schreibprüfung', [(marke, "  update schule.lernender set zeitzone = zeitzone where id = 1;\n" + marke)])
        ok('Negativtest: Schreibzugriff ohne sichtbare Änderung (lernender) wird von der xmin-Schreibprüfung gemeldet (Freigabe und Stationen-Rücknahme)')
        datei(FG + '_einspielen.sql', 'Köpfe: außer status', [("update schule.expedition set status = 'freigegeben' where id = any(v_ids) and status = 'entwurf';",
                                                              "update schule.expedition set status = 'freigegeben', version = version + 1 where id = any(v_ids) and status = 'entwurf';")])
        assert zu() == z
        ok('Negativtest: würde die Freigabe außer status eine weitere Spalte ändern (version) -> "Köpfe: außer status hat sich eine Spalte geändert", zurückgerollt')
        # Funktionsbindung (Freigabe bindet sichtbar, voraussetzungen_ok und die Zustandsfunktion)
        for sig, teil in (('schule.expedition_sichtbar(bigint, schule.expedition)', 'expedition_sichtbar'), ('schule.expedition_voraussetzungen_ok(bigint, schule.expedition)', 'expedition_voraussetzungen_ok'),
                          ('schule.expedition_zustand(bigint, schule.expedition)', 'expedition_zustand')):
            pg.sql(f"alter function {sig} set work_mem = '5MB';")
            for n in (FG + '_probe.sql', FG + '_einspielen.sql', FG + '_ruecknahme.sql'):
                datei(n, f'Funktion schule.{teil}')
            pg.sql(f"alter function {sig} reset work_mem;")
            assert zu() == z
        ok('Negativtest: Sichtbarkeits-, Voraussetzungs- und Zustandsfunktion im Nachbau verändert -> Freigabe, Probe und Rücknahme brechen vor dem Schreiben mit "Paket erwartet md5 …" ab')
        # Start in einer Transaktion, die schon eine Transaktionsnummer hat
        for n in SF:
            datei(n, 'Transaktionsnummer', vorsatz='select pg_current_xact_id();\n')
        pg.sql(f"insert into schule.sterne (lernender_id, menge, grund, bezug) values (1, 1, 'x', 'y');\ndo $rbpaket$ begin execute $rbpaketinhalt${SF[FG + '_einspielen.sql']}$rbpaketinhalt$; end $rbpaket$;", 'Transaktionsnummer')
        assert zu() == z
        ok('Start nach einer Schreibanweisung bzw. pg_current_xact_id() in derselben Transaktion: alle 8 Pakete brechen mit "Transaktionsnummer" ab, nichts geschrieben')
        # veraltete Bindung
        alt = json.loads(json.dumps(g)); alt['fremd_station'] = [23, g['fremd_station'][1]]
        pa = K.pakete_sf(alt)
        for n in (ST + '_probe.sql', ST + '_einspielen.sql'):
            pg.sql(f"do $rbpaket$ begin execute $rbpaketinhalt${pa[n]}$rbpaketinhalt$; end $rbpaket$;", 'übrige Stationen: Paket erwartet 23|')
        alt = json.loads(json.dumps(g)); alt['fremd_expedition'] = [21, g['fremd_expedition'][1]]
        pa = K.pakete_sf(alt)
        for n in (FG + '_probe.sql', FG + '_einspielen.sql'):
            pg.sql(f"do $rbpaket$ begin execute $rbpaketinhalt${pa[n]}$rbpaketinhalt$; end $rbpaket$;", 'übrige Expeditionen: Paket erwartet 21|')
        assert zu() == z
        ok('Veraltete Bindung (Stationen 23 statt 24 bzw. 21 statt 24 Expeditionen): Probe und Einspielen brechen ab, nichts geschrieben')
        # Reihenfolge Rücknahme der Stationen vor Entwurfs-Rücknahme: die Entwurfs-Rücknahme bricht ab, solange die Stationen da sind
        r = pg.sql(f"do $rbpaket$ begin execute $rbpaketinhalt${PAK[nm['7-treffpunkt'] + '_ruecknahme.sql']}$rbpaketinhalt$; end $rbpaket$;", 'reise_station_expedition.expedition_id')
        assert zu() == z
        ok('Die Rücknahme eines Entwurfs bricht ab, solange seine Stationszuordnung da ist (reise_station_expedition.expedition_id): Reihenfolge Freigabe -> Stationen -> Entwurf erzwungen')
        # Probe und Einspielen unterscheiden sich nur in v_probe (Dateien)
        for n in SF:
            if n.endswith('_probe.sql'):
                m = n.replace('_ruecknahme_probe.sql', '_ruecknahme.sql') if n.endswith('_ruecknahme_probe.sql') else n.replace('_probe.sql', '_einspielen.sql')
                assert SF[n].replace('v_probe boolean := true;', 'v_probe boolean := false;') == SF[m]
        ok('Probe und Einspielen (und Rücknahme-Probe/Rücknahme) unterscheiden sich nur in der Zeile v_probe')
    finally:
        pg.ende()
    print(f'\nOK ({Z["n"]} Prüfpunkte, lokaler Nachbau PostgreSQL)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
