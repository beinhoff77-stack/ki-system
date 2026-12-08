"""Test für UEB-S2H (Härtung der Überblick-Leser): tools/tests/ueb_s2h_einspielen.py (+ ueb_s2h_funktionen.py), Migration 20270103_ueb_s2h.sql, Pakete unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; je eine do-Anweisung ohne DROP/DELETE/INSERT/Trigger/Index; Lese- und Vergleichsdatei nur SELECT; api und Edge unberührt; Diff nur an den vorgesehenen Stellen.
Teil 2 (lokales PostgreSQL, NACHBAU – NICHT die echte Datenbank): die ECHTEN Funktionstexte der ganzen Kette (45 Funktionen, tools/tests/ueb_s2h_live/, md5 gegen die Live-Liste), Tabellen aus dem Live-Katalog,
  erfundene Daten (sitzende, erlassene, per Flugtest bestandene, wieder geöffnete, abgelegte, gesetzte Etappen, Etappen ohne Zähler, Rückwirkung, R3). Prüft: alte Funktion wirft bei kaputten Werten (Reproduktion);
  Probe/Einspielen/Zweitlauf/Rücknahme/Abbrüche; ALT gegen NEU Byte für Byte gleich bei gültigen Daten (alle Kinder, alle geänderten Pfade); Negativfälle (Zähler, Zeiten, Etappenliste, Klasse, Regelwert ...)
  werfen nie, übrige Antwort unverändert, Kind-Ansicht unverändert; mit UEB-S3 in BEIDEN Reihenfolgen (Überblick komplett, nur `arten` fehlt).
Aufruf: python3 -I tools/tests/ueb_s2h_test.py   (endet mit OK; Teil 2 wird übersprungen, wenn kein Postgres da ist)
"""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
os.environ.setdefault('RB_PG_PORT', '55472')
import regelbezug_sql_test as T  # noqa: E402
import ueb_s2h_einspielen as E  # noqa: E402
import ueb_s2h_funktionen as F  # noqa: E402
import ueb_s2h_nachbau as N  # noqa: E402
import ueb_s3_einspielen as E3  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
Z = {'faelle': 0}
MANIFEST = json.loads((N.LIVE / 'manifest.json').read_text(encoding='utf-8'))


def erz(n, text):
    return F.KOPF[n] + 'AS $function$' + text + '$function$;'


def check(b, t):
    Z['faelle'] += 1
    assert b, t


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/ueb_s2h_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    geaendert = {n: sum(1 for a, b in zip(F.ALT[n].split('\n'), F.NEU[n].split('\n')) if a != b) + abs(len(F.ALT[n].split('\n')) - len(F.NEU[n].split('\n'))) for n in F.ERSETZT}
    assert max(geaendert.values()) <= 24, geaendert
    for pk in (E.H, E.K):
        s = pk.stem
        for name, tag in ((f'{s}_einspielen.sql', pk.tag), (f'{s}_probe.sql', pk.tag), (f'{s}_ruecknahme.sql', pk.tag + 'r')):
            t = (AUS / name).read_text(encoding='utf-8')
            code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
            assert code.strip().startswith(f'do ${tag}$') and not re.search(r'(?i)\b(drop|delete|truncate|insert)\b|\balter\s+(table|function|schema|index|system)|create (unique )?index|create trigger|create table', code), name
            assert len(re.findall(r'(?m)^do \$', t)) == 1, name
        assert pk.migration.read_text(encoding='utf-8') == (AUS / f'{s}_einspielen.sql').read_text(encoding='utf-8')
        for name in (f'{s}_lesen.sql', f'{s}_vergleich.sql'):
            code = '\n'.join(z for z in (AUS / name).read_text(encoding='utf-8').split('\n') if not z.lstrip().startswith('--'))
            assert code.strip().startswith('select') and not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|perform)\b', code), name
        paket = (AUS / f'{s}_einspielen.sql').read_text(encoding='utf-8')
        for verboten in ('create or replace function api.', 'function schule.ueb_s1_karte', 'function schule.ueb_s2_karte', 'function schule.ueb_s3_'):
            assert verboten not in paket, verboten
        # genau die vorgesehenen Funktionen (und nur diese) werden ersetzt
        assert sorted(re.findall(r"(?m)^\s+execute \$ux\$CREATE OR REPLACE FUNCTION schule\.(\w+)", paket)) == sorted(pk.ersetzt), (pk.name, re.findall(r"CREATE OR REPLACE FUNCTION schule\.(\w+)", paket))
        freigabe = 'vorbereitet, NICHT zur Einspielung freigegeben'
        for name in (f'{s}_einspielen.sql', f'{s}_probe.sql', f'{s}_ruecknahme.sql', f'{s}_lesen.sql', f'{s}_vergleich.sql'):
            assert ((freigabe in (AUS / name).read_text(encoding='utf-8')) == (not pk.h)), name
    assert 'UEB-S2H' not in (WURZEL / 'supabase/functions/lernen-api/index.ts').read_text(encoding='utf-8') and 'UEB-S2K' not in (WURZEL / 'supabase/functions/lernen-api/index.ts').read_text(encoding='utf-8')
    for t in list(F.NEU.values()) + [h['text'] for h in F.HILFEN.values()]:   # die Funktionen selbst: nur lesend
        c = '\n'.join(z.split('--')[0] for z in t.split('\n'))
        assert not re.search(r'(?i)\b(insert|update|delete|drop|truncate)\b|\balter\s+(table|function)', c)
    # Aufteilung: H und K enthalten genau die zehn, ohne Überschneidung; H nutzt keine K-Funktion, K keine H-Hilfsfunktion außer ueb_ganz
    assert sorted(F.ERSETZT_H + F.ERSETZT_K) == sorted(F.ERSETZT) and not set(F.ERSETZT_H) & set(F.ERSETZT_K) and len(F.ERSETZT) == 10
    for n in F.ERSETZT_K:
        assert 'ueb_zaehler_zahl' not in F.NEU[n] and 'ueb_zeit' not in F.NEU[n], n
    print('Teil 1 bestanden: Dateien auf dem Stand (S2H und S2K), je eine do-Anweisung ohne DROP/DELETE/INSERT/Trigger/Index, nur lesend, api/ueb_s1_karte/ueb_s2_karte/Edge unberührt, S2K als nicht freigegeben gekennzeichnet; geänderte Zeilen je Funktion', geaendert)


def teil2():
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    ordnung_a(bindir)
    ordnung_b(bindir)
    print(f'Teil 2 bestanden ({Z["faelle"]} Prüfungen)')


def werkzeug(pg):
    def holen(sql):
        f = Path(pg.dir) / 'q.sql'; f.write_text(sql, encoding='utf-8'); os.chmod(f, 0o644)
        p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-t', '-A', '-v', 'ON_ERROR_STOP=1', '-f', str(f)], capture_output=True, text=True)
        assert p.returncode == 0, p.stderr[-2000:]
        return p.stdout.strip()

    def wirft(sql):   # (wirft?, Meldung)
        f = Path(pg.dir) / 'q.sql'; f.write_text(sql, encoding='utf-8'); os.chmod(f, 0o644)
        p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-t', '-A', '-v', 'ON_ERROR_STOP=1', '-f', str(f)], capture_output=True, text=True)
        return p.returncode != 0, p.stderr[-400:]

    def paket(name, fehler=None):
        return pg.sql((AUS / name).read_text(encoding='utf-8'), erwartet_fehler=fehler)

    def js(sql):
        return json.loads(holen(sql))
    return holen, wirft, paket, js


def md5s(holen):
    q = "select string_agg(n.nspname || '.' || p.proname || '=' || md5(p.prosrc), ',' order by n.nspname, p.proname) from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname in ('schule', 'api') and p.proname = any(array[%s])"
    names = [k.split('.', 1)[1] for k in MANIFEST]
    return {a.split('.', 1)[1]: b for a, b in (x.split('=') for x in holen(q % ', '.join(f"'{n}'" for n in names)).split(','))}


def aufbau(pg, schlecht):
    pg.sql(N.schema_sql())
    d = N.daten()
    pg.sql('\n'.join(d.z))
    if schlecht:
        bad_kinder(pg)


def bad_kinder(pg):
    """Je Zählerfall eine Prüfkarte (Kind 100+i, Einheit 10 Lernziel a, sitzend mit sitzt_am)."""
    d = N.Daten(); d.vid = 50000; d.tsid = 500
    for i, (name, bad, ref, ea, eb) in enumerate(N.zaehler_faelle()):
        k = 100 + i
        d.kind(k)
        d.etappe(k, 10, 'a', landung_art="'sauber'", landung=N.sq(json.dumps({'am': N.ISO(N.T_L), 'wieder_gelandet': False})), wdh_stufe=1, wdh_ab=N.sq('2026-12-06 09:00+00'), wdh_lerntage=3, faellig_am=N.sq('2026-12-20 09:00+00'),
                 wdh_fragen=N.sq(bad))
    pg.sql('\n'.join(d.z))


def entf(j):
    """entfernt die Zählerfelder fragen/fragen_falsch/fragen_tipp überall (für den Vergleich 'bis auf die Fragenzahl')"""
    if isinstance(j, dict):
        return {k: entf(v) for k, v in j.items() if k not in ('fragen', 'fragen_falsch', 'fragen_tipp')}
    if isinstance(j, list):
        return [entf(x) for x in j]
    return j


ALLE_KINDER = (1, 2, 3, 4, 5)
SUB = ['ueb_s2_etappen', 'ueb_s2_schleifen', 'ueb_s1_r3', 'ueb_s1_wdh_tage', 'reise_karte', 'nachbessern', 'rk_d_basis']


def momentaufnahme(holen, kinder):
    r = {}
    for k in kinder:
        for f in SUB:
            r[f'{f}:{k}'] = holen(f"select schule.{f}({k})::text")
        r[f'karte_l:{k}'] = holen(f"select schule.ueb_s2_karte(true, {k})::text")
        r[f'karte_k:{k}'] = holen(f"select schule.ueb_s2_karte(false, {k})::text")
        r[f'api:{k}'] = holen(f"select schule.ueb_s1_karte(true, {k})::text")
    for e in (10, 20):
        r[f'alle:{e}'] = holen(f"select schule.etappen_alle({e})::text")
        for k in kinder:
            r[f'stufe:{k}:{e}'] = holen(f"select schule.stufe_etappen({k}, {e})::text")
    for key in ('wdh_runde_max', 'wdh_runde_min', 'wdh_spruenge_max', 'wdh_rueckfall', 'wdh_erlass_direkt', 'gibt_es_nicht'):
        r[f'regel:{key}'] = holen(f"select schule.wd_regel('{key}', 7)")
    return r


def ordnung_a(bindir):
    """Hauptlauf: kaputte Zähler sind schon da; erst die alte Kette (wirft), dann S2H, dann S3."""
    pg = T.PG(bindir)
    try:
        holen, wirft, paket, js = werkzeug(pg)
        aufbau(pg, True)
        # 0) Nachbau = Live-Wortlaut
        m = md5s(holen)
        check(all(m[k.split('.', 1)[1]] == v for k, v in MANIFEST.items()) and len(m) == 45, 'Nachbau: alle 45 Funktionen der Kette im Live-Wortlaut (md5 prosrc)')
        les = js((AUS / 'ueb_s2h_lesen.sql').read_text(encoding='utf-8').replace('ueb_s2h;', 'ueb_s2h;'))
        check(les['fehlende_funktionen'] == [] and les['hilfsfunktionen_vorhanden'] == [] and all(les['funktionen'][f'schule.{n}({F.SIGNATUR[n]})']['md5_prosrc'] == F.ALT_MD5[n] for n in F.ERSETZT_H), 'Lesen: Stand wie erwartet (ALT)')
        # 1) Reproduktion: die alte Kette wirft bei den kaputten Zählern, nicht bei sauberen
        for i, (name, bad, ref, ea, eb) in enumerate(N.zaehler_faelle()):
            k = 100 + i
            w, msg = wirft(f"select schule.ueb_s2_karte(true, {k})")
            muss = name.startswith(('A.richtig 2147483648', 'A.richtig 1e30', 'A.richtig 1.5', 'A.falsch Dezimal', 'A.richtig Text', 'A.richtig Boolean', 'A schlecht')) or 'Überlauf' in name or 'Höchstwerte' in name or 'zu groß 1000001' in name or 'F (zu groß)' in name
            if name.startswith(('A.richtig Text',)):
                muss = False   # "3" als Text lässt sich in int wandeln (alter Cast): kein Wurf – wird nur neu als unzuverlässig behandelt
            if name.startswith('A.falsch Dezimal') or name.startswith('A.richtig 1.5'):
                muss = True
            if muss and 'Höchstwerte' not in name and 'Überlauf' not in name:
                check(w, f'alt wirft: {name} ({msg[-120:]})')
        w, msg = wirft('select schule.ueb_s2_karte(true, 100)')
        check(w and 'out of range' in msg, 'alt: ueb_s2_karte(true) wirft "integer out of range" bei A.richtig 2147483648: ' + msg)
        check(not wirft('select schule.ueb_s2_karte(false, 100)')[0], 'alt: Kind-Ansicht wirft nicht (liest den Zähler nicht)')
        # S3 vor S2H: bricht mit dem Wurf der alten Kette ab (der Grund des Gegenprüfungs-Befunds)
        w, msg = wirft((AUS / 'ueb_s3_probe.sql').read_text(encoding='utf-8'))
        check(w and 'PROBELAUF' not in msg, 'S3-Probe ohne S2H bricht an der alten Kette ab: ' + msg[-150:])
        # gültige Kinder: Basis
        alt = momentaufnahme(holen, ALLE_KINDER)
        check(len(js("select schule.ueb_s2_etappen(1)")['10']) == 4 and len(js("select schule.ueb_s2_etappen(1)")['20']) == 1, 'Nachbau liefert vier Etappen (Einheit 10) und eine (Einheit 20) für Kind 1')
        e1 = {x['lernziel']: x for x in js("select schule.ueb_s2_etappen(1)")['10']}
        check(e1['a']['wdh'][0]['fragen'] == 4 and e1['a']['wdh'][1]['fragen'] == 3 and e1['a']['wdh'][2]['fragen'] is None, 'Kind 1 Etappe a: Fragen A 4 (3+1), B 3, C nicht gezählt')
        check([w['status'] for w in e1['b']['wdh']] == ['bestanden', 'erlassen', 'erlassen', 'dran', 'spaeter'], 'Rückwirkungs-Etappe b: B und C erlassen')
        check(e1['a']['wdh'][0]['weg'] == 'runde' and js('select schule.ueb_s2_etappen(1)')['20'][0]['wdh'][0]['weg'] == 'test', 'Wege: Runde (Kind 1 a) und per Flugtest (Einheit 20 a)')
        check(e1['d']['landung_genau'] is False and e1['c']['wdh'][1]['status'] == 'bestanden' and js('select schule.ueb_s1_r3(1)')['10:c']['ret'] == 2, 'wieder geöffnet (d), R3-Rückgabe (c)')
        kk = js('select schule.ueb_s2_karte(true, 5)')
        check(any('wdh_matrix' in f for c in kk['kontinente'] for f in c['fluege']), 'Kind 5: wdh_matrix in der Karte (Flug Wiederholung)')
        sch = js('select schule.ueb_s2_schleifen(1)')
        check(sch['anzahl'] >= 1 and any(x['grund'] in ('beides', 'wieder_auf') for x in sch['liste']), 'Schleifen: wieder geöffnete Etappe d')
        # 2) Probe
        out = paket('ueb_s2h_probe.sql', 'UEB-S2H PROBELAUF bestanden')
        check(md5s(holen) == m and holen("select count(*) from pg_proc where proname in ('ueb_ganz', 'ueb_zaehler_zahl', 'ueb_zeit')") == '0', 'Probe ändert nichts')
        mm = re.search(r'Aufrufe nachher (\d+) ohne Fehler; vorher identisch (\d+), vorher mit Fehler (\d+)', out)
        check(mm and int(mm.group(1)) > 80 and int(mm.group(2)) > 50 and int(mm.group(3)) >= 12, 'Probe meldet Aufrufe, identische und vorher fehlerhafte: ' + (mm.group(0) if mm else out[-600:]))
        probe_meldung = out[out.index('UEB-S2H PROBELAUF'):][:900]
        print('Probe-Meldung (Nachbau, kaputte Zähler vorhanden):', probe_meldung)
        # 3) Einspielen
        out = paket('ueb_s2h_einspielen.sql')
        m2 = md5s(holen)
        check(all(m2[n] == F.NEU_MD5[n] for n in F.ERSETZT_H) and all(m2[k.split('.', 1)[1]] == v for k, v in MANIFEST.items() if k.split('.', 1)[1] not in F.ERSETZT_H), 'Einspielen: vier Funktionen NEU, alle übrigen 41 (auch die sechs von S2K) unverändert')
        check('UEB-S2H eingespielt' in out, out[-300:])
        check(holen("select string_agg(p.proname || ':' || p.provolatile::text, ',' order by p.proname) from pg_proc p where p.proname in ('ueb_ganz', 'ueb_zaehler_zahl', 'ueb_zeit') and p.pronamespace = 'schule'::regnamespace") == 'ueb_ganz:i,ueb_zaehler_zahl:i,ueb_zeit:s'
              and holen("select count(*) from pg_proc p where p.proname in ('ueb_ganz', 'ueb_zaehler_zahl', 'ueb_zeit') and p.pronamespace = 'schule'::regnamespace and p.proconfig = array['search_path=\"\"'] and not p.prosecdef") == '3', 'Hilfsfunktionen: immutable/stable, search_path leer, kein definer')
        check(holen("select string_agg(has_function_privilege('public', f, 'execute')::text, ',') from unnest(array['schule.ueb_ganz(text)', 'schule.ueb_zaehler_zahl(jsonb)', 'schule.ueb_zeit(text)']) f") == 'false,false,false', 'Hilfsfunktionen für public gesperrt')
        check(holen("select count(*) from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname = 'schule' and p.proname like 'ueb\\_%' and p.proname not like 'ueb\\_s%'") == '3', 'genau drei neue Funktionen')
        # 4) Gleichheit ALT/NEU Byte für Byte bei gültigen Daten (Kinder 1-4 und jeder Pfad)
        neu = momentaufnahme(holen, ALLE_KINDER)
        unterschied = [k for k in alt if alt[k] != neu[k]]
        check(not unterschied, f'ALT und NEU Byte für Byte gleich bei gültigen Daten ({len(alt)} Aufrufe); abweichend: {unterschied}')
        # Kind-Ansicht = reise_karte, ueb_s2_karte/ueb_s1_karte/api unverändert (md5 der Funktionstexte)
        for k in ALLE_KINDER:
            check(neu[f'karte_k:{k}'] == neu[f'reise_karte:{k}'], f'Kind-Ansicht = reise_karte, Kind {k}')
        # 5) Negativfälle: jede Prüfkarte
        for i, (name, bad, ref, ea, eb) in enumerate(N.zaehler_faelle()):
            k = 100 + i
            pg.sql(f"update schule.karte_stand set wdh_fragen = '{ref}'::jsonb where lernender_id = {k}")
            r_et, r_sch, r_ka = js(f'select schule.ueb_s2_etappen({k})'), js(f'select schule.ueb_s2_schleifen({k})'), js(f'select schule.ueb_s2_karte(true, {k})')
            r_kind, r_tage = holen(f'select schule.ueb_s2_karte(false, {k})::text'), js(f'select schule.ueb_s1_wdh_tage({k})')
            pg.sql(f"update schule.karte_stand set wdh_fragen = '{bad}'::jsonb where lernender_id = {k}")
            w1, m1 = wirft(f'select schule.ueb_s2_etappen({k})'); w2, m2_ = wirft(f'select schule.ueb_s2_schleifen({k})'); w3, m3 = wirft(f'select schule.ueb_s2_karte(true, {k})')
            check(not (w1 or w2 or w3), f'{name}: nichts wirft ({m1}{m2_}{m3})')
            b_et, b_sch, b_ka = js(f'select schule.ueb_s2_etappen({k})'), js(f'select schule.ueb_s2_schleifen({k})'), js(f'select schule.ueb_s2_karte(true, {k})')
            check(entf(b_et) == entf(r_et) and entf(b_ka) == entf(r_ka), f'{name}: alle übrigen Felder und Etappen unverändert (bis auf die Fragenzahl)')
            check(holen(f'select schule.ueb_s2_karte(false, {k})::text') == r_kind, f'{name}: Kind-Ansicht unverändert')
            w0 = b_et['10'][0]['wdh']
            check(w0[0]['fragen'] == ea and w0[1]['fragen'] == eb, f'{name}: Fragenzahl A {w0[0]["fragen"]} (erwartet {ea}), B {w0[1]["fragen"]} (erwartet {eb})')
            check(all((w['fragen'] is None) == (w['fragen_falsch'] is None) == (w['fragen_tipp'] is None) for w in w0), f'{name}: Fragenzahl, falsch, tipp zusammen gezählt oder zusammen nicht gezählt')
            check(b_sch == r_sch or name.startswith(('A schlecht', 'unbekannter')) or ea is not None or eb is not None, f'{name}: Schleifen wie Referenz')
            check(b_sch['anzahl'] == r_sch['anzahl'], f'{name}: Schleifen-Anzahl wie Referenz')
        # 6) andere handgemachte Werte: nichts wirft in den vier Funktionen und im Überblick (Zeit, Erlass, gezaehlt, Sterne, Sicherungen, Regelgrenze); die K-Fälle werfen noch (Restrisiko, S2K)
        handgemacht(pg, holen, wirft, js, neu, 'H')
        # 7) Zweitlauf, Probe nach dem Einspielen, Rücknahme
        check('schon eingespielt, nichts geändert' in paket('ueb_s2h_einspielen.sql'), 'Zweitlauf')
        paket('ueb_s2h_probe.sql', 'UEB-S2H PROBELAUF bestanden')
        out = paket('ueb_s2h_ruecknahme.sql')
        m3_ = md5s(holen)
        check(m3_ == m and 'Rücknahme: 4 Funktionen' in out, 'Rücknahme stellt alle vier Funktionen im Live-Wortlaut wieder her')
        check(holen("select count(*) from pg_proc where proname in ('ueb_ganz', 'ueb_zaehler_zahl', 'ueb_zeit')") == '3', 'Hilfsfunktionen bleiben (kein DROP)')
        check('Rücknahme: 0 Funktionen' in paket('ueb_s2h_ruecknahme.sql'), 'Rücknahme zweimal: nichts mehr zu tun')
        alt2 = momentaufnahme(holen, ALLE_KINDER)
        check(alt2 == alt, 'nach Rücknahme alle Antworten wie vor dem Einspielen')
        paket('ueb_s2h_einspielen.sql')
        check(md5s(holen) == m2, 'erneut einspielen nach Rücknahme')
        # 8) Abbrüche ändern nichts
        pg.sql("create or replace function schule.ueb_s2_schleifen(p_l bigint) returns jsonb language sql stable set search_path to '' as $$ select '{}'::jsonb $$;")
        fremd = md5s(holen)
        paket('ueb_s2h_einspielen.sql', 'nichts geändert'); paket('ueb_s2h_ruecknahme.sql', 'nichts geändert'); paket('ueb_s2h_probe.sql', 'nichts geändert')
        check(md5s(holen) == fremd, 'Abbruch bei fremdem Stand ändert nichts')
        pg.sql(erz('ueb_s2_schleifen', F.NEU['ueb_s2_schleifen']))
        pg.sql("create or replace function schule.ueb_zeit(p text) returns timestamptz language sql immutable as $$ select null::timestamptz $$;")
        md_h = md5s(holen)
        paket('ueb_s2h_einspielen.sql', 'nicht im geprüften Stand'); check(md5s(holen) == md_h, 'Abbruch bei fremder Hilfsfunktion ändert nichts')
        pg.sql('create or replace function ' + F.HILFEN['schule.ueb_zeit(text)']['kopf'].split('function ', 1)[1] + 'as $function$' + F.HILFEN['schule.ueb_zeit(text)']['text'] + '$function$;')
        pg.sql("alter table schule.sterne rename column bezug to bezug_x")
        paket('ueb_s2h_einspielen.sql', 'Voraussetzung fehlt'); pg.sql("alter table schule.sterne rename column bezug_x to bezug")
        # Teilzustand (eine Funktion schon NEU): Einspielen vervollständigt
        paket('ueb_s2h_ruecknahme.sql')
        pg.sql(erz('ueb_s1_r3', F.NEU['ueb_s1_r3']))
        paket('ueb_s2h_einspielen.sql')
        check(all(md5s(holen)[n] == F.NEU_MD5[n] for n in F.ERSETZT_H), 'Teilzustand wird vervollständigt')
        # 9) Zeit
        zeit(pg, holen)
        # 10) UEB-S3 NACH S2H: Probe und Einspielen gehen durch, `arten` fehlt bei den kaputten Zählern, sonst alles gleich
        vor = {k: js(f'select schule.ueb_s2_karte(true, {k})') for k in list(ALLE_KINDER) + [100 + i for i in range(len(N.zaehler_faelle()))]}
        vorkind = {k: holen(f'select schule.ueb_s2_karte(false, {k})::text') for k in vor}
        paket('ueb_s3_probe.sql', 'UEB-S3 PROBELAUF bestanden')
        paket('ueb_s3_einspielen.sql')
        check(holen("select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')") == E3.stand()['karte2_neu'], 'S3 nach S2H: ueb_s2_karte im S3-Stand')
        s3_pruefen(js, holen, wirft, vor, vorkind)
        # S2H-Rücknahme und -Einspielen bei installiertem S3: unabhängig
        paket('ueb_s2h_ruecknahme.sql')
        check(holen("select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')") == E3.stand()['karte2_neu'], 'S2H-Rücknahme lässt ueb_s2_karte (S3) unberührt')
        paket('ueb_s2h_einspielen.sql')
        check('schon eingespielt, nichts geändert' in paket('ueb_s3_einspielen.sql'), 'S3 Zweitlauf')
        for f in F.ERSETZT_H:
            check(md5s(holen)[f] == F.NEU_MD5[f], 'S2H bleibt im Stand')
        # 11) UEB-S2K (vorbereitet): nach S2H und S3
        k_teil(pg, holen, wirft, paket, js)
    finally:
        pg.ende()


def k_teil(pg, holen, wirft, paket, js):
    """UEB-S2K (vorbereitet, nicht freigegeben): wird hier trotzdem vollständig getestet, damit die Arbeit nicht verloren geht. Stand: S2H und S3 eingespielt."""
    m0 = md5s(holen)
    vor = momentaufnahme(holen, ALLE_KINDER)
    les = js((AUS / 'ueb_s2k_lesen.sql').read_text(encoding='utf-8'))
    check(les['fehlende_funktionen'] == [] and les['hilfsfunktionen_vorhanden'] == ['schule.ueb_ganz(text)'] and all(les['funktionen'][f'schule.{n}({F.SIGNATUR[n]})']['md5_prosrc'] == F.ALT_MD5[n] for n in F.ERSETZT_K), 'S2K Lesen: Stand wie erwartet (ALT)')
    out = paket('ueb_s2k_probe.sql', 'UEB-S2K PROBELAUF bestanden')
    check(md5s(holen) == m0, 'S2K Probe ändert nichts')
    mm = re.search(r'Aufrufe nachher (\d+) ohne Fehler; vorher identisch (\d+), vorher mit Fehler (\d+)', out)
    check(mm and int(mm.group(1)) > 50 and int(mm.group(3)) == 0, 'S2K Probe meldet Aufrufe: ' + (mm.group(0) if mm else out[-500:]))
    print('S2K-Probe-Meldung (Nachbau):', out[out.index('UEB-S2K PROBELAUF'):][:420])
    out = paket('ueb_s2k_einspielen.sql')
    m1 = md5s(holen)
    check(all(m1[n] == F.NEU_MD5[n] for n in F.ERSETZT_K) and all(m1[k.split('.', 1)[1]] == m0[k.split('.', 1)[1]] for k in MANIFEST if k.split('.', 1)[1] not in F.ERSETZT_K), 'S2K Einspielen: sechs Funktionen NEU, alle übrigen unverändert (auch S2H und S3)')
    nach = momentaufnahme(holen, ALLE_KINDER)
    unterschied = [k for k in vor if vor[k] != nach[k]]
    check(not unterschied, f'S2K: ALT und NEU Byte für Byte gleich bei gültigen Daten ({len(vor)} Aufrufe); abweichend: {unterschied}')
    for k in ALLE_KINDER:
        check(nach[f'karte_k:{k}'] == nach[f'reise_karte:{k}'], f'S2K: Kind-Ansicht = reise_karte, Kind {k}')
    # alle Handfälle, alle Funktionen: nichts wirft mehr
    handgemacht(pg, holen, wirft, js, nach, 'K')
    # Wirkung: Regelwerte ungültig -> Standard; "7" als Text zählt; 7.0 zählt
    pg.sql("update schule.regel set wert = '\"abc\"' where schluessel = 'wdh_runde_max'")
    check(holen("select schule.wd_regel('wdh_runde_max', 7)") == '7', 'wd_regel: Text -> Standard')
    pg.sql("update schule.regel set wert = '\"9\"' where schluessel = 'wdh_runde_max'")
    check(holen("select schule.wd_regel('wdh_runde_max', 7)") == '9', 'wd_regel: Zahl als Text zählt wie bisher')
    pg.sql("update schule.regel set wert = '9.0' where schluessel = 'wdh_runde_max'")
    check(holen("select schule.wd_regel('wdh_runde_max', 7)") == '9', 'wd_regel: 9.0 zählt wie bisher')
    pg.sql("update schule.regel set wert = '12' where schluessel = 'wdh_runde_max'")
    pg.sql("update schule.einheit set inhalt = '{\"etappen\": 5}' where id = 20")
    a = holen('select schule.reise_karte(1)::text')
    pg.sql("update schule.einheit set inhalt = '{\"etappen\": []}' where id = 20")
    check(a == holen('select schule.reise_karte(1)::text'), 'S2K: Etappenliste keine Liste = leere Liste (Kind-Ansicht)')
    pg.sql("update schule.einheit set inhalt = '{\"etappen\": [{\"lernziel\": \"a\", \"titel\": \"A2\"}, {\"lernziel\": \"b\", \"titel\": \"B2\"}]}' where id = 20")
    check(momentaufnahme(holen, ALLE_KINDER) == nach, 'S2K: nach dem Zurücksetzen alles wie vorher')
    # die Prüfkarten mit kaputten Zählern: Überblick wirft nicht (S2H + S3 + S2K)
    for i in range(len(N.zaehler_faelle())):
        check(not wirft(f'select schule.ueb_s2_karte(true, {100 + i})')[0], f'S2K+S2H+S3: Prüfkarte {100 + i} wirft nicht')
    # Zweitlauf, Probe danach, Rücknahme, Abbrüche, Teilzustand
    check('schon eingespielt, nichts geändert' in paket('ueb_s2k_einspielen.sql'), 'S2K Zweitlauf')
    paket('ueb_s2k_probe.sql', 'UEB-S2K PROBELAUF bestanden')
    out = paket('ueb_s2k_ruecknahme.sql')
    check(md5s(holen) == m0 and 'Rücknahme: 6 Funktionen' in out, 'S2K Rücknahme stellt alle sechs Funktionen im Live-Wortlaut wieder her')
    check(holen("select count(*) from pg_proc where proname = 'ueb_ganz'") == '1', 'S2K: Hilfsfunktion bleibt (kein DROP)')
    check('Rücknahme: 0 Funktionen' in paket('ueb_s2k_ruecknahme.sql'), 'S2K Rücknahme zweimal')
    check(momentaufnahme(holen, ALLE_KINDER) == vor, 'S2K nach Rücknahme alle Antworten wie vorher')
    pg.sql("create or replace function schule.wd_regel(p text, p_std integer) returns integer language sql stable set search_path to '' as $$ select p_std $$;")
    fremd = md5s(holen)
    paket('ueb_s2k_einspielen.sql', 'nichts geändert'); paket('ueb_s2k_ruecknahme.sql', 'nichts geändert'); paket('ueb_s2k_probe.sql', 'nichts geändert')
    check(md5s(holen) == fremd, 'S2K Abbruch bei fremdem Stand ändert nichts')
    pg.sql(erz('wd_regel', F.ALT['wd_regel']))
    pg.sql("alter table schule.thema rename column klasse_fest to kf_x")
    paket('ueb_s2k_einspielen.sql', 'Voraussetzung fehlt'); pg.sql("alter table schule.thema rename column kf_x to klasse_fest")
    check(md5s(holen) == m0, 'S2K Abbrüche haben nichts geändert')
    pg.sql(erz('reise_karte', F.NEU['reise_karte']))
    paket('ueb_s2k_einspielen.sql')
    check(all(md5s(holen)[n] == F.NEU_MD5[n] for n in F.ERSETZT_K), 'S2K Teilzustand wird vervollständigt')
    # K-Rücknahme berührt H und S3 nicht; H-Rücknahme berührt K nicht (ueb_ganz bleibt, beide unabhängig)
    paket('ueb_s2h_ruecknahme.sql')
    check(all(md5s(holen)[n] == F.NEU_MD5[n] for n in F.ERSETZT_K) and all(md5s(holen)[n] == F.ALT_MD5[n] for n in F.ERSETZT_H), 'S2H-Rücknahme lässt S2K unberührt')
    paket('ueb_s2h_einspielen.sql')
    paket('ueb_s2k_ruecknahme.sql')
    check(all(md5s(holen)[n] == F.NEU_MD5[n] for n in F.ERSETZT_H) and all(md5s(holen)[n] == F.ALT_MD5[n] for n in F.ERSETZT_K), 'S2K-Rücknahme lässt S2H unberührt')
    check(holen("select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')") == E3.stand()['karte2_neu'], 'S2K berührt ueb_s2_karte (S3) nie')


def s3_pruefen(js, holen, wirft, vor, vorkind):
    n_ohne = 0
    for k, v in vor.items():
        nach = js(f'select schule.ueb_s2_karte(true, {k})')
        check(not wirft(f'select schule.ueb_s2_karte(true, {k})')[0], f'S3: Kind {k} wirft nicht')
        check({a: b for a, b in nach.items() if a != 'arten'} == v, f'S3: Kind {k}: Überblick komplett, nur arten kommt dazu')
        check(holen(f'select schule.ueb_s2_karte(false, {k})::text') == vorkind[k] and 'arten' not in vorkind[k], f'S3: Kind-Ansicht {k} unverändert')
        if k >= 100:
            i = k - 100
            name = N.zaehler_faelle()[i][0]
            gueltig = 'gültig' in name
            if 'arten' not in nach:
                n_ohne += 1
            if not gueltig and name not in ('A.richtig null (gültig, zählt 0)',):
                check('arten' not in nach, f'S3: {name}: arten fehlt (keine verlässliche Aufteilung)')
    check(n_ohne >= 10, f'S3: bei kaputten Zählern fehlt arten ({n_ohne} Kinder)')


def handgemacht(pg, holen, wirft, js, neu, modus):
    """Weitere kaputte gespeicherte Werte (je einzeln gesetzt, dann zurück): nichts darf werfen."""
    H_FUNK = ('ueb_s2_karte(true, %d)', 'ueb_s2_etappen(%d)', 'ueb_s2_schleifen(%d)', 'ueb_s1_wdh_tage(%d)', 'ueb_s1_r3(%d)')
    ALLE_FUNK = H_FUNK + ('ueb_s2_karte(false, %d)', 'reise_karte(%d)', 'nachbessern(%d)', 'rk_d_basis(%d)')

    def alle_ok(text, funk):
        for k in (1, 2, 3, 5):
            for f in funk:
                f = f % k
                w, msg = wirft(f'select schule.{f}')
                check(not w, f'{text}: schule.{f} wirft ({msg})')
    H_PRAEFIX = ('landung', 'wdh_erlass', 'gezaehlt', 'Sterne', 'Rückwirkungs', 'R3-', 'Regelwerte an der Grenze', 'Regelwert 2147483647')
    # Restrisiken, die UEB-S2H bewusst NICHT schließt (Auslöser nur von Hand; heute kein solcher Wert): mindestens eine dieser Funktionen wirft dann noch
    RESTRISIKO = {'Etappenliste keine Liste (Zahl)': ['reise_karte(1)'], 'Etappenliste Objekt/Text, Inhalt Liste': ['reise_karte(1)'], 'klasse_fest Text/riesig': ['rk_d_basis(1)', 'rk_d_basis(2)', 'rk_d_basis(3)'],
                  'Regelwerte Text/Bruch/riesig/Boolean/Liste': ["wd_regel('wdh_runde_min', 7)"]}
    faelle = [
        ("landung.am Unsinn", "update schule.karte_stand set landung = '{\"am\": \"kaputt\", \"wieder_gelandet\": false}' where lernender_id = 1 and lernziel = 'a' and einheit_id = 10", "update schule.karte_stand set landung = '{\"am\": \"2026-12-05T10:00:00+00:00\", \"wieder_gelandet\": false}' where lernender_id = 1 and lernziel = 'a' and einheit_id = 10"),
        ("landung.am 2026-13-45", "update schule.karte_stand set landung = '{\"am\": \"2026-13-45T00:00:00Z\", \"wieder_gelandet\": \"vielleicht\"}' where lernender_id = 1 and lernziel = 'b' and einheit_id = 10", "update schule.karte_stand set landung = '{\"am\": \"2026-12-05T10:00:00+00:00\", \"wieder_gelandet\": false}' where lernender_id = 1 and lernziel = 'b' and einheit_id = 10"),
        ("landung Zahl/Text/Liste", "update schule.karte_stand set landung = '5' where lernender_id = 1 and lernziel = 'c' and einheit_id = 10; update schule.karte_stand set landung = '[1]' where lernender_id = 2 and lernziel = 'a'; update schule.karte_stand set landung = '\"x\"' where lernender_id = 2 and lernziel = 'b'", "select 1"),
        ("wdh_erlass erlassen riesig, am kaputt", "update schule.karte_stand set wdh_erlass = '{\"am\": \"2026-99-99\", \"weg\": \"checkin\", \"bestanden\": true, \"erlassen\": 99999999999}' where lernender_id = 1 and lernziel = 'a' and einheit_id = 10", "select 1"),
        ("wdh_erlass erlassen 2147483647 (Überlauf in Summen)", "update schule.karte_stand set wdh_erlass = '{\"am\": \"2026-12-06T08:00:00+00:00\", \"weg\": \"rueckwirkung\", \"bestanden\": true, \"erlassen\": 2147483647}' where lernender_id = 1 and lernziel = 'b' and einheit_id = 10", "select 1"),
        ("wdh_erlass Liste/Text", "update schule.karte_stand set wdh_erlass = '[1]' where lernender_id = 1 and lernziel = 'c' and einheit_id = 10; update schule.karte_stand set wdh_erlass = '\"x\"' where lernender_id = 2 and lernziel = 'a'", "select 1"),
        ("gezaehlt Unsinn", "update schule.karte_stand set gezaehlt = '{\"x1\": \"2026-13-45\", \"x2\": \"2026-02-30T00:00:00Z\", \"x3\": 5, \"x4\": {\"a\": 1}}' where lernender_id = 1 and lernziel = 'a' and einheit_id = 10; update schule.karte_stand set gezaehlt = '[1, 2]' where lernender_id = 2 and lernziel = 'a'", "select 1"),
        ("Sterne-Bezug mit riesiger Epoche", "update schule.sterne set bezug = 'wdh:10:d:99999999999999999999' where id = 1; update schule.sterne set bezug = 'wdh_r1:10:d:9999999999' where id = 2", "select 1"),
        ("Rückwirkungs-Sicherung stufe riesig/Text", "update schule.wdh_rueckwirkung_sicherung set vorher = '{\"wdh_stufe\": \"99999999999\"}'", "update schule.wdh_rueckwirkung_sicherung set vorher = '{\"wdh_stufe\": 1}'"),
        ("R3-Sicherung nachher/vorher Unsinn", "update schule.wdh_zurueckgabe_sicherung set nachher = '{\"wdh_stufe\": \"abc\"}', vorher = '{\"wdh_stufe\": 1e30}'", "update schule.wdh_zurueckgabe_sicherung set vorher = '{\"wdh_stufe\": 0}', nachher = '{\"wdh_stufe\": 2}'"),
        ("Regelwerte an der Grenze 999999999 und -999999999 (Überlauf 7 * runde_max)", "update schule.regel set wert = '999999999' where schluessel in ('wdh_runde_max', 'wdh_runde_max_bis_kl6', 'wdh_runde_min', 'wdh_runde_teiler', 'wdh_erlass_direkt'); update schule.regel set wert = '-999999999' where schluessel in ('wdh_spruenge_max', 'wdh_erlass_sauber')", "select 1"),
        ("Regelwert 2147483647 und -2147483648 (jenseits der Grenze, Standard)", "update schule.regel set wert = '2147483647' where schluessel = 'wdh_runde_max'; update schule.regel set wert = '-2147483648' where schluessel = 'wdh_spruenge_max'", "select 1"),
        ("Etappenliste keine Liste (Zahl)", "update schule.einheit set inhalt = '{\"etappen\": 5}' where id = 20", "update schule.einheit set inhalt = '{\"etappen\": [{\"lernziel\": \"a\", \"titel\": \"A2\"}, {\"lernziel\": \"b\", \"titel\": \"B2\"}]}' where id = 20"),
        ("Etappenliste Objekt/Text, Inhalt Liste", "update schule.einheit set inhalt = '{\"etappen\": {\"a\": 1}}' where id = 10; update schule.einheit set inhalt = '[1]' where id = 20", "update schule.einheit set inhalt = '{\"etappen\": [{\"lernziel\": \"a\", \"titel\": \"Etappe A\"}, {\"lernziel\": \"b\", \"titel\": \"Etappe B\"}, {\"lernziel\": \"c\", \"titel\": \"Etappe C\"}, {\"lernziel\": \"d\", \"titel\": \"Etappe D\"}]}' where id = 10; update schule.einheit set inhalt = '{\"etappen\": [{\"lernziel\": \"a\", \"titel\": \"A2\"}, {\"lernziel\": \"b\", \"titel\": \"B2\"}]}' where id = 20"),
        ("Etappenliste mit Nicht-Objekten", "update schule.einheit set inhalt = '{\"etappen\": [1, \"x\", null, [2], {\"lernziel\": \"a\", \"titel\": \"A2\"}]}' where id = 20", "update schule.einheit set inhalt = '{\"etappen\": [{\"lernziel\": \"a\", \"titel\": \"A2\"}, {\"lernziel\": \"b\", \"titel\": \"B2\"}]}' where id = 20"),
        ("Bewertung Text / Pflichtliste mit Nicht-Text", "update schule.einheit set inhalt = jsonb_set(inhalt, '{bewertung}', '\"x\"') where id = 10; update schule.einheit set inhalt = jsonb_set(inhalt, '{bewertung}', '{\"pflicht_je_schulart\": {\"gym_by\": 5}, \"lernziele_pflicht\": [1, {\"a\": 1}, null]}') where id = 20", "select 1"),
        ("Bewertung Pflichtliste je Schulart mit Zahlen", "update schule.einheit set inhalt = jsonb_set(inhalt, '{bewertung}', '{\"pflicht_je_schulart\": {\"gym_by\": [1, 2], \"allgemein\": \"x\"}}') where id = 10", "select 1"),
        ("klasse_fest Text/riesig", "update schule.thema set klasse_fest = '{\"gym_by\": \"7a\", \"rs_by\": 99999999999}' where id = 1; update schule.thema set klasse_fest = '[1]' where id = 2", "update schule.thema set klasse_fest = '{\"gym_by\": 7, \"rs_by\": 8}' where id = 1; update schule.thema set klasse_fest = null where id = 2"),
        ("klasse_fest 2147483647 (Überlauf bei + Aufschlag)", "update schule.thema set klasse_fest = '{\"gym_by\": 2147483647}' where id = 1", "update schule.thema set klasse_fest = '{\"gym_by\": 7, \"rs_by\": 8}' where id = 1"),
        ("Regelwerte Text/Bruch/riesig/Boolean/Liste", "update schule.regel set wert = '\"abc\"' where schluessel = 'wdh_runde_max'; update schule.regel set wert = '1.5' where schluessel = 'wdh_runde_min'; update schule.regel set wert = '1e12' where schluessel = 'wdh_spruenge_max'; update schule.regel set wert = 'true' where schluessel = 'wdh_erlass_direkt'; update schule.regel set wert = '[1]' where schluessel = 'wdh_erlass_sauber'; update schule.regel set wert = 'null' where schluessel = 'wdh_runde_teiler'",
         "update schule.regel set wert = '12' where schluessel = 'wdh_runde_max'; update schule.regel set wert = '6' where schluessel = 'wdh_runde_min'; update schule.regel set wert = '2' where schluessel = 'wdh_spruenge_max'; update schule.regel set wert = '2' where schluessel = 'wdh_erlass_direkt'; update schule.regel set wert = '1' where schluessel = 'wdh_erlass_sauber'; update schule.regel set wert = '1' where schluessel = 'wdh_runde_teiler'"),
    ]
    tabellen = ('karte_stand', 'sterne', 'wdh_rueckwirkung_sicherung', 'wdh_zurueckgabe_sicherung', 'einheit', 'thema', 'regel')
    pg.sql('; '.join(f'drop table if exists public.bak_{t}' for t in tabellen))
    pg.sql('; '.join(f'create table public.bak_{t} as select * from schule.{t}' for t in tabellen))
    wieder = '; '.join(f'truncate schule.{t}; insert into schule.{t} select * from public.bak_{t}' for t in tabellen)
    gepr = {'rest': 0, 'ok': 0}
    for text, setzen, _zurueck in faelle:
        pg.sql(setzen)
        if modus == 'H':
            if text.startswith(H_PRAEFIX):
                alle_ok(text, H_FUNK); gepr['ok'] += 1
            elif text in RESTRISIKO:
                check(any(wirft(f'select schule.{f}')[0] for f in RESTRISIKO[text]), f'Restrisiko (nur S2K) bleibt dokumentiert offen: {text}'); gepr['rest'] += 1
        else:
            alle_ok(text, ALLE_FUNK); gepr['ok'] += 1
        pg.sql(wieder)
    if modus == 'H':
        check(gepr['ok'] >= 12 and gepr['rest'] == 4, f'S2H-Fälle geprüft: {gepr}')
        check(momentaufnahme(holen, ALLE_KINDER) == neu, 'nach den Handfällen und dem Zurücksetzen: Antworten wie vorher')
        pg.sql('; '.join(f'drop table public.bak_{t}' for t in tabellen))
        return
    # Wirkung: Regelwerte ungültig -> Standard; "7" als Text zählt; 7.0 zählt
    pg.sql("update schule.regel set wert = '\"abc\"' where schluessel = 'wdh_runde_max'")
    check(holen("select schule.wd_regel('wdh_runde_max', 7)") == '7', 'wd_regel: Text -> Standard')
    pg.sql("update schule.regel set wert = '\"9\"' where schluessel = 'wdh_runde_max'")
    check(holen("select schule.wd_regel('wdh_runde_max', 7)") == '9', 'wd_regel: Zahl als Text zählt wie bisher')
    pg.sql("update schule.regel set wert = '9.0' where schluessel = 'wdh_runde_max'")
    check(holen("select schule.wd_regel('wdh_runde_max', 7)") == '9', 'wd_regel: 9.0 zählt wie bisher')
    pg.sql("update schule.regel set wert = '12' where schluessel = 'wdh_runde_max'")
    # Etappenliste keine Liste: reise_karte wie mit leerer Liste
    pg.sql("update schule.einheit set inhalt = '{\"etappen\": 5}' where id = 20")
    a = holen('select schule.reise_karte(1)::text')
    pg.sql("update schule.einheit set inhalt = '{\"etappen\": []}' where id = 20")
    check(a == holen('select schule.reise_karte(1)::text'), 'Etappenliste keine Liste = leere Liste (Kind-Ansicht)')
    pg.sql("update schule.einheit set inhalt = '{\"etappen\": [{\"lernziel\": \"a\", \"titel\": \"A2\"}, {\"lernziel\": \"b\", \"titel\": \"B2\"}]}' where id = 20")
    # nach allem Zurücksetzen: Kinder 1-4 wie vorher
    pg.sql(wieder)
    check(momentaufnahme(holen, ALLE_KINDER) == neu, 'nach den Handfällen und dem Zurücksetzen: Antworten wie vorher')
    pg.sql('; '.join(f'drop table public.bak_{t}' for t in tabellen))


def zeit(pg, holen):
    """Laufzeit: große Karte (2000 Etappen) alt gegen neu (Texte der Fixtures bzw. NEU im selben Server)."""
    d = N.Daten(); d.vid = 90000
    d.kind(300)
    for i in range(1, 2001):
        d.karte(300, 10, 'a', sitzt='true', sitzt_am=N.sq(N.T_L), landung_art="'sauber'", landung=N.sq(json.dumps({'am': N.ISO(N.T_L), 'wieder_gelandet': False})), wdh_stufe=1, wdh_fragen=N.sq('{"A": {"richtig": 3}}'),
                gezaehlt=N.sq(json.dumps({'x': N.ISO(N.T_L)})), wdh_erlass=N.sq(json.dumps({'am': '2026-12-06T08:00:00+00:00', 'weg': 'checkin', 'bestanden': True, 'erlassen': 1})))
    pg.sql('\n'.join(d.z))
    t0 = time.time(); holen('select length(schule.ueb_s2_etappen(300)::text)'); neu_s = time.time() - t0
    pg.sql(erz('ueb_s2_etappen', F.ALT['ueb_s2_etappen']))
    t0 = time.time(); holen('select length(schule.ueb_s2_etappen(300)::text)'); alt_s = time.time() - t0
    pg.sql(erz('ueb_s2_etappen', F.NEU['ueb_s2_etappen']))
    pg.sql('delete from schule.karte_stand where lernender_id = 300')
    print(f'Laufzeit (2000 sitzende Karten, lokal, einschließlich psql-Start): ALT {alt_s * 1000:.0f} ms, NEU {neu_s * 1000:.0f} ms')
    Z['zeit'] = (alt_s, neu_s)
    check(neu_s < alt_s * 3 + 0.5, 'Laufzeit NEU nicht auffällig größer als ALT')


def ordnung_b(bindir):
    """Andere Reihenfolge: erst S3 (Kette gesund), dann S2H, danach kaputte Zähler: alles läuft, nur arten fehlt."""
    os.environ['RB_PG_PORT'] = '55473'
    pg = T.PG(bindir)
    try:
        holen, wirft, paket, js = werkzeug(pg)
        aufbau(pg, False)
        paket('ueb_s3_einspielen.sql')
        # S3 -> S2K -> S2H (jede Reihenfolge): erst S2K allein (ohne S2H)
        vor0 = momentaufnahme(holen, ALLE_KINDER)
        paket('ueb_s2k_probe.sql', 'UEB-S2K PROBELAUF bestanden'); paket('ueb_s2k_einspielen.sql')
        vor1 = momentaufnahme(holen, ALLE_KINDER)
        check(vor0 == vor1, 'Reihenfolge S3 -> S2K: alle Antworten Byte für Byte gleich')
        paket('ueb_s2h_probe.sql', 'UEB-S2H PROBELAUF bestanden')
        paket('ueb_s2h_einspielen.sql')
        nach1 = momentaufnahme(holen, ALLE_KINDER)
        check(vor1 == nach1, 'Reihenfolge S3 -> S2H: alle Antworten (auch mit arten) Byte für Byte gleich')
        check(all('arten' in json.loads(nach1[f'karte_l:{k}']) for k in (1, 2, 3, 4, 5)), 'arten da (gesunde Daten)')
        bad_kinder(pg)
        vor = {k: js(f'select schule.ueb_s2_karte(true, {k})') for k in list(ALLE_KINDER) + [100 + i for i in range(len(N.zaehler_faelle()))]}
        check(all('arten' not in vor[100 + i] for i, (nm, *_r) in enumerate(N.zaehler_faelle()) if re.match(r'A\.richtig (2147483648|1e30|-1|1\.5|Text|Boolean)|A als|wdh_fragen', nm)), 'Reihenfolge S3 -> S2H: kaputte Zähler -> arten fehlt, kein Wurf')
        for k in vor:
            check(not wirft(f'select schule.ueb_s2_karte(true, {k})')[0] and 'kontinente' in vor[k] and 'wdh_tage' in vor[k], f'Überblick komplett, Kind {k}')
        # Rücknahme S2H (alles zurück) bei S3: die alte Kette wirft wieder (Beleg, dass S2H die Wirkung ist); danach wieder einspielen
        paket('ueb_s2h_ruecknahme.sql')
        check(wirft('select schule.ueb_s2_karte(true, 100)')[0], 'ohne S2H wirft die Kette wieder (S2H ist die Ursache der Heilung; S2K allein heilt den Zähler nicht)')
        paket('ueb_s2h_einspielen.sql')
        check(not wirft('select schule.ueb_s2_karte(true, 100)')[0], 'mit S2H wirft sie nicht')
    finally:
        pg.ende()


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
