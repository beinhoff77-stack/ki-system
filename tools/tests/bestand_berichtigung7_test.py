"""Test für Bestands-Berichtigung 7 (tools/bestand_berichtigung7_sql.py, inhalte/mathe-profi/bestand-berichtigung-7/).

Teil 1 (immer): bauen.py --pruefen; Lese-Abfragen unverändert (md5 Stufe 1); 6 nur sperren, 2 verschieben, 23 Paare; Kennungen und Plätze frei; kein Name
  der Altfassung von 30971 im Paket (nur md5); Pakete auf dem Stand; Pakete BB1–BB6 und BBT1 unberührt.
Teil 2 (nur mit lokalem Postgres): NACHBAU (nicht die echte Datenbank) wie im BB3-Test (BB3 eingespielt), dazu alle Vorgänger mit den live gelesenen ids
  (30971 in der ALTFASSUNG aus der Git-Geschichte, nur im Speicher), die Übungen/Korrekturen der betroffenen Etappen (Vorrat wie live), Einheit 86.
  Probelauf; Negativfälle (Kennnummer vertauscht, Tipp anders, alte Fehlbilder einer Runden-Aufgabe anders, Fragetext von 30971 anders, Vorrat netz
  trägt nicht, offene Mischkarte) -> Abbruch, nichts geblieben; Einspielen (Zahlen wie erwartet; Vorrat 28/netz, 52/quader, 95/quader, 95/rueckwaerts,
  29/zusammengesetzt; Antwortproben; Versuche/Karten/Sterne byteidentisch); zweiter Lauf = nichts zu tun.
Aufruf: python3 -I tools/tests/bestand_berichtigung7_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import bestand_berichtigung7_sql as B  # noqa: E402
import bestand_berichtigung3_sql as B3  # noqa: E402
import bestand_berichtigung1_sql as B1  # noqa: E402
import bestand_berichtigung1_test as T1  # noqa: E402
import bestand_berichtigung3_test as T3  # noqa: E402
import bestand_berichtigung4_test as T4  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
sig, zahl = T1.sig, T1.zahl
KN = dict(B.kn()['kennnummern'])


def py(*args):
    p = subprocess.run([sys.executable, '-I', *args], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout, p.stderr


def alt_30971():
    d = json.loads(subprocess.run(['git', '-C', str(WURZEL), 'show', '2434d843^:inhalte/themen/sonder.graphentheorie.json'], capture_output=True, text=True, check=True).stdout)
    return d['aufgaben'][163]          # nur im Speicher (Nachbau), nie in eine Datei


def teil1():
    rc, out, err = py('inhalte/mathe-profi/bestand-berichtigung-7/bauen.py', '--pruefen')
    assert rc == 0 and 'OK' in out, out + err
    assert B.kn_pruefen(), 'Lese-Abfragen verändert'
    sp, vv, paare = B.daten()
    assert (len(sp), len(vv), len(paare)) == (6, 2, 23)
    ks, ep, nur_r = B.belegung()
    neu_k = [p['kennung'] for p in paare] + [x['kennung'] for x in vv]
    assert len(set(neu_k)) == 25 and not set(neu_k) & ks
    pl = [(p['e'], p['nr']) for p in paare] + [(x['en'], x['nr']) for x in vv]
    assert len(set(pl)) == 25 and not set(pl) & ep and not {r for _, r in pl} & nur_r
    assert all(r > B.kn()['platz_live_hoechster'][str(e)] for e, r in pl)
    t = B.paket(sp, vv, paare, False)
    alt = alt_30971()['f']['text']
    assert alt not in t and B.md5(alt) in t, 'Altfassung 30971: nur der md5 darf im Paket stehen'
    rc, out, err = py('tools/bestand_berichtigung7_sql.py', '--pakete', '--pruefen')
    assert rc == 0, 'Pakete nicht auf dem Stand\n' + err
    for n in range(1, 7):
        rc, out, err = py(f'tools/bestand_berichtigung{n}_sql.py', '--pakete', '--pruefen')
        assert rc == 0, f'BB{n}: Pakete verändert?\n' + err
    rc, out, err = py('tools/testaufgaben1_sql.py', '--pakete', '--pruefen')
    assert rc == 0, 'BBT1 verändert?\n' + err
    print(f'Teil 1: 6 nur sperren, 2 verschieben, 23 Paare; Kennungen {neu_k[0]} … frei, Plätze frei und über dem live höchsten; 30971 nur als md5; '
          'Pakete auf dem Stand; BB1–BB6, BBT1 unberührt')
    return sp, vv, paare


def themen_zeilen(th, l, pools, ohne, r0):
    rows = []
    for i, d in enumerate(json.loads((WURZEL / f'inhalte/themen/{th}.json').read_text(encoding='utf-8'))['aufgaben']):
        if d['l'] == l and d['p'] in pools and i not in ohne:
            row = {f: d[f] for f in B1.FELDER if d.get(f) is not None}; row['r'] = r0 + i
            rows.append(row)
    return rows


def aufbauen(pg, sp, vv, paare):
    T3.aufbauen(pg, B3.daten())
    out = pg.paket((AUS / 'bestand_berichtigung3_einspielen.sql').read_text(encoding='utf-8'))
    assert 'BB3 eingespielt' in out
    pg.sql("insert into schule.thema values (86, 'sonder.graphentheorie') on conflict do nothing; insert into schule.einheit values (86, 86, 'freigegeben') on conflict do nothing;")
    belegt = pg.sql(f"\\pset tuples_only on\nselect string_agg(id::text, ',') from schule.aufgabe where id in ({', '.join(map(str, KN.values()))});").strip()
    hoch = zahl(pg, 'select max(id) from schule.aufgabe') + 100000
    for i, k in enumerate(sorted(k for k, v in KN.items() if str(v) in belegt.split(','))):   # im Nachbau schon vergeben: Ersatz-id (Paket neu gebaut)
        KN[k] = hoch + i
    assert zahl(pg, f"select count(*) from schule.aufgabe where id in ({', '.join(map(str, KN.values()))})") == 0
    vs = json.loads((B.BB / 'vorschlag.json').read_text(encoding='utf-8'))
    satz = 'alter table schule.aufgabe disable trigger aufgabe_schutz;\n'
    for i, v in enumerate(vs['nur_sperren'] + vs['aufgaben']):
        er = v['ersetzt']
        d = alt_30971() if v['kennung'] == B.SONDER else json.loads((WURZEL / er['datei']).read_text(encoding='utf-8'))['aufgaben'][er['index_in_datei']]
        e = 28 if v['art'] == 'nur_sperren' else B.kn()['einheiten'][v['thema']]
        row = {f: d[f] for f in B1.FELDER if d.get(f) is not None}; row['r'] = 76000 + i
        pg.sql(f"select schule.aufgaben_einfuegen({e}, $j${json.dumps([row], ensure_ascii=False)}$j$::jsonb);")
        satz += f"update schule.aufgabe set id = {KN[v['kennung']]} where einheit_id = {e} and reihenfolge = {76000 + i};\n"
    for x in vv:
        satz += f"update schule.aufgabe set id = {KN[x['bb']]} where einheit_id = 52 and reihenfolge = {x['ar']} and frage = $j${json.dumps(x['af'], ensure_ascii=False)}$j$::jsonb;\n"
    pg.sql(satz + "alter table schule.aufgabe enable trigger aufgabe_schutz;\n"
           "select setval(pg_get_serial_sequence('schule.aufgabe', 'id'), (select max(id) from schule.aufgabe));\n")
    # alte Fehlbilder der beiden Runden-Aufgaben wie live (je 3; live geschrieben von rb_nachtrag_r06/_r14 – die Nachträge selbst verlangen den vollen Runden-Bestand)
    fbs = 'alter table schule.aufgabe_fehlbild disable trigger aufgabe_fehlbild_schutz;\n'
    for x in vv:
        for f in x['fb_alt']:
            fbs += (f"insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel) values ({KN[x['bb']]}, {f['nr']}, "
                    f"{B1.q(f['art'])}, {f['luecke'] if f.get('luecke') is not None else 'null'}, {B1.q(f['wert'])}, {B1.q(f['text'])}, {B1.q(f.get('fehlbild'))}, {B1.q(f.get('regel'))});\n")
    pg.sql(fbs + 'alter table schule.aufgabe_fehlbild enable trigger aufgabe_fehlbild_schutz;')
    for x in vv:
        assert zahl(pg, f"select count(*) from schule.aufgabe_fehlbild where aufgabe_id = {KN[x['bb']]}") == 3, x['bb']
    # Vorrat wie live: übrige Übungen/Korrekturen/Sicherungen der Etappen aus den Themen-Dateien
    netz = [v['ersetzt']['index_in_datei'] for v in vs['nur_sperren']]
    for th, e, l, ohne in (('messen.koerper_darstellung', 28, 'netz', netz), ('messen.koerper_berechnung', 52, 'quader', []), ('messen.volumen', 95, 'quader', []),
                           ('messen.volumen', 95, 'rueckwaerts', []), ('messen.kreisberechnung', 29, 'zusammengesetzt', [])):
        if th == 'messen.kreisberechnung':
            ohne = [v['ersetzt']['index_in_datei'] for v in vs['aufgaben'] if v['thema'] == th]
        pg.sql(f"select schule.aufgaben_einfuegen({e}, $j${json.dumps(themen_zeilen(th, l, ('uebung', 'korrektur', 'sicherung'), ohne, 77000 if l != 'rueckwaerts' else 78000), ensure_ascii=False)}$j$::jsonb);")
    pg.sql(f"select schule.uebung_pruefen_wd(2, jsonb_build_object('aufgabe_id', {KN['BB7-01']}, 'client_id', 'bb7-t1', 'antwort', jsonb_build_object('wert', '7'), 'anlauf', 2));")


def frei(pg, e, l, pool):
    return zahl(pg, f"select count(*) from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{l}' and pool = '{pool}' and freigegeben")


TABELLEN = ('versuch', 'karte_stand', 'sterne', 'lerntag', 'lernender', 'thema', 'regel', 'aufgabe_vtest')
ETAPPEN = ((28, 'netz', 'uebung'), (28, 'netz', 'korrektur'), (52, 'quader', 'uebung'), (95, 'quader', 'uebung'), (95, 'rueckwaerts', 'uebung'),
           (29, 'zusammengesetzt', 'test'), (29, 'zusammengesetzt', 'sicherung'), (29, 'zusammengesetzt', 'korrektur'), (29, 'zusammengesetzt', 'uebung'))


def teil2(sp, vv, paare):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    pg = T.PG(b)
    try:
        aufbauen(pg, sp, vv, paare)
        sp, vv, paare = B.daten(live_ids=KN)
        probe, einsp = B.paket(sp, vv, paare, True), B.paket(sp, vv, paare, False)
        if KN == B.kn()['kennnummern']:
            assert (probe, einsp) == tuple((B.AUS / f'bestand_berichtigung7_{n}.sql').read_text(encoding='utf-8') for n in ('probe', 'einspielen'))
        else:
            print(f'Nachbau: {sum(1 for k in KN if KN[k] != B.kn()["kennnummern"][k])} live-ids im Nachbau schon vergeben – Paket mit Ersatz-ids gebaut (sonst gleich)')
        vor = {t: sig(pg, t) for t in TABELLEN}
        auf_vor = pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip()
        n_fb = sum(len(p['fb']) for p in paare)

        def nichts(was):
            assert pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip() == auf_vor, was
            assert {t: sig(pg, t) for t in TABELLEN} == vor, was

        soll = ('"neu_eingefuegt": 23', '"alte_gesperrt": 23', f'"fehlbilder_neu": {n_fb}', '"einheiten_geaendert": 6', '"zurueckgestellt": []',
                '"sollantworten_richtig": 23', f'"fehlantworten_gueltig_und_falsch": {n_fb}', '"lernkarten_regeln_gleich": true', '"kennnummern_geprueft": true',
                '"gesperrt": 6', '"schon_gesperrt": 0', '"eingefuegt": 2', '"schon_verschoben": 0', '"regeln": 2', '"fehlbilder": 6',
                f'"aufgabe": {2 * 23 + 6 + 4}', f'"aufgabe_fehlbild": {n_fb + 6}', '"aufgabe_regel": 2', '"einheit": 8', '"fehler": 0')
        out = pg.paket(probe, erwartet_fehler='PROBELAUF bestanden')
        for s_ in soll: assert s_ in out, (s_, out[:3000])
        nichts('Probelauf')
        print(f'Probelauf bestanden: 6 gesperrt, 2 verschoben, 23 Paare ({n_fb} Fehlbilder), 8 Einheitszeilen; Vorrat und Lernkarten-Regeln wie erwartet')
        falsch = dict(KN); falsch['BB7-12'], falsch['BB7-13'] = KN['BB7-13'], KN['BB7-12']
        sp2, vv2, p2 = B.daten(live_ids=falsch)
        pg.paket(B.paket(sp2, vv2, p2, False), erwartet_fehler='hat nicht den erwarteten Stand')
        dis = 'alter table schule.aufgabe disable trigger aufgabe_schutz;\n'
        faelle = ((dis + f"update schule.aufgabe set tipp = coalesce(tipp, '') || ' ' where id = {KN['BB7-02']};\n", 'Tipp'),
                  ("alter table schule.aufgabe_fehlbild disable trigger aufgabe_fehlbild_schutz;\n"
                   f"update schule.aufgabe_fehlbild set beschreibung = beschreibung || ' ' where aufgabe_id = {KN['BB7-V1']} and nr = 1;\n", 'alte Fehlbilder'),
                  (dis + f"update schule.aufgabe set frage = jsonb_set(frage, '{{text}}', to_jsonb((frage->>'text') || ' ')) where id = {KN['BB7-11']};\n", 'BB7-11'),
                  (dis + "update schule.aufgabe set freigegeben = false where einheit_id = 28 and variante_gruppe = 'netz' and pool = 'korrektur' "
                   f"and id <> {KN['BB7-S6']} and id = (select min(id) from schule.aufgabe where einheit_id = 28 and variante_gruppe = 'netz' and pool = 'korrektur' and id <> {KN['BB7-S6']});\n"
                   + dis + "update schule.aufgabe set freigegeben = false where einheit_id = 28 and variante_gruppe = 'netz' and pool = 'korrektur' "
                   f"and id <> {KN['BB7-S6']} and freigegeben and id = (select min(id) from schule.aufgabe where einheit_id = 28 and variante_gruppe = 'netz' and pool = 'korrektur' and freigegeben and id <> {KN['BB7-S6']});\n",
                   'Vorrat trägt das Sperren nicht'),
                  (f"insert into schule.misch_ausgabe (lernender_id, aufgabe_id) values (2, {KN['BB7-V2']});\n", 'offener Verweis'))
        for satz, erw in faelle:
            for paket_ in (einsp, probe):
                out = pg.sql(satz + T4.ein(paket_), erwartet_fehler=erw)
                assert 'BB7 ABBRUCH' in out, (satz, out[-600:])
        nichts('Negativfälle')
        print('Negativfälle: Kennnummern vertauscht, Tipp anders, alte Fehlbilder (Runde) anders, Fragetext 30971 anders, Korrektur netz fiele unter 2, '
              'offene Mischkarte -> Abbruch (Einspielen und Probe), nichts geblieben')
        v0 = {x: frei(pg, *x) for x in ETAPPEN}
        out = pg.paket(einsp)
        assert 'BB7 eingespielt' in out and all(s_ in out for s_ in soll), out[-2500:]
        v1 = {x: frei(pg, *x) for x in ETAPPEN}
        diff = {x: v1[x] - v0[x] for x in ETAPPEN}
        assert diff == {(28, 'netz', 'uebung'): -5, (28, 'netz', 'korrektur'): -1, (52, 'quader', 'uebung'): -2, (95, 'quader', 'uebung'): 1, (95, 'rueckwaerts', 'uebung'): 1,
                        (29, 'zusammengesetzt', 'test'): 0, (29, 'zusammengesetzt', 'sicherung'): 0, (29, 'zusammengesetzt', 'korrektur'): 0, (29, 'zusammengesetzt', 'uebung'): 0}, diff
        assert {t: sig(pg, t) for t in TABELLEN} == vor, 'Versuche/Karten/Sterne verändert'
        for p in paare:
            nid = zahl(pg, f"select id from schule.aufgabe where einheit_id = {p['e']} and reihenfolge = {p['nr']}")
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {nid} and freigegeben and pool = '{p['pool']}'") == 1, p['bb']
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {p['live']['id']} and not freigegeben") == 1, p['bb']
        g = json.loads(pg.sql(f"\\pset tuples_only on\nselect frage->'grafik' from schule.aufgabe where einheit_id = 29 and reihenfolge = {next(p['nr'] for p in paare if p['bb'] == 'BB7-14')};").strip())
        assert 'kreise' not in g and sum(1 for k in g['punkte'] if k.startswith('_')) == 17
        x10 = f"(select x from schule.aufgabe x where einheit_id = 19 and reihenfolge = {next(p['nr'] for p in paare if p['bb'] == 'BB7-10')})"
        for w, r in ((['4', '-1'], 'true'), (['-4', '-1'], 'false'), (['4', '1'], 'false')):
            assert pg.sql(f"\\pset tuples_only on\nselect (schule.antwort_bewerten({x10}, jsonb_build_object('werte', '{json.dumps(w)}'::jsonb)))->>'richtig';").strip() == r, w
        nach = {t: sig(pg, t) for t in TABELLEN}
        auf_nach = pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip()
        out = pg.paket(einsp)
        assert '"neu_eingefuegt": 0' in out and '"schon_berichtigt": 23' in out and '"schon_gesperrt": 6' in out and '"schon_verschoben": 2' in out, out[-2500:]
        assert {t: sig(pg, t) for t in TABELLEN} == nach
        assert pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip() == auf_nach, 'zweiter Lauf hat etwas verändert'
        print('Einspielen: 23 Paare neu/gesperrt, 6 Würfelnetze gesperrt (Übung −5, Korrektur −1), verschoben 52/quader −2 -> 95/quader +1, 95/rueckwaerts +1; '
              '29/zusammengesetzt 1:1 (Test-Aufgabe ersetzt); Viertelbogen in der Grafik; Scheitelform 4|−1 richtig, −4|−1 und 4|1 falsch; Versuche/Karten/Sterne '
              'byteidentisch; zweiter Lauf: nichts zu tun')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    sp, vv, paare = teil1()
    teil2(sp, vv, paare)
    print('OK')


if __name__ == '__main__':
    main()
