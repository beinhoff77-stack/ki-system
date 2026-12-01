"""Test für das Paket BBT1 (tools/testaufgaben1_sql.py, inhalte/mathe-profi/testaufgaben-1/).

Teil 1 (immer): bauen.py --pruefen (Nachrechnung, π-Wege, Fehlbilder außerhalb der Toleranz, Text neu); Lese-Abfragen unverändert (md5 Stufe 1);
  vier Paare mit den reservierten Kennungen/Plätzen (BB4-03, BB5-06, -17, -24), Vorrat test, Stufe 2 -> 3, Antworttyp alt wie live gelesen; Pakete auf dem
  Stand; Pakete BB1–BB6 unberührt.
Teil 2 (nur mit lokalem Postgres): NACHBAU (nicht die echte Datenbank) wie im BB4-Test (BB3 eingespielt), dazu die vier alten Test-Aufgaben mit den live
  gelesenen ids, die Übungen/Sicherungen der vier Etappen und VT1B-170 (id 52098, ersetzt_test = 16393). Lese-Abfrage 01 am Nachbau = Live-Ergebnis;
  Probelauf; Negativfälle (Kennnummern vertauscht, Lösungsweg anders, Stufe der alten anders, VT1B-170 falsch, Vorgänger von BBT1-03 in aufgabe_vtest)
  -> Abbruch, nichts geblieben; Flugtest umdrehen vorher/nachher; Einspielen (4 neu, 4 gesperrt, Fehlbilder, VT1B-170 umgehängt, je Etappe genau eine
  freigegebene reguläre Test-Aufgabe vorher und nachher; Antwortproben; Versuche/Karten/Sterne byteidentisch); zweiter Lauf = schon berichtigt.
Aufruf: python3 -I tools/tests/testaufgaben1_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import testaufgaben1_sql as B  # noqa: E402
import bestand_berichtigung3_sql as B3  # noqa: E402
import bestand_berichtigung1_sql as B1  # noqa: E402
import bestand_berichtigung1_test as T1  # noqa: E402
import bestand_berichtigung3_test as T3  # noqa: E402
import bestand_berichtigung4_test as T4  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
LIVE = {'BBT1-01': 16393, 'BBT1-02': 16541, 'BBT1-03': 16680, 'BBT1-04': 16736}
RES = {'BBT1-01': ('A4-V040', 27, 90649), 'BBT1-02': ('K5A-V180', 28, 90592), 'BBT1-03': ('K9B-V115', 29, 90630), 'BBT1-04': ('K9B-V121', 29, 90637)}
ETAPPEN = (('gleichungen.ungleichungen', 27, 'umdrehen'), ('messen.koerper_darstellung', 28, 'netz'), ('messen.kreisberechnung', 29, 'umfang'),
           ('messen.kreisberechnung', 29, 'flaeche'))
sig, zahl = T1.sig, T1.zahl


def py(*args):
    p = subprocess.run([sys.executable, '-I', *args], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout, p.stderr


def teil1():
    rc, out, err = py('inhalte/mathe-profi/testaufgaben-1/bauen.py', '--pruefen')
    assert rc == 0 and 'OK' in out, out + err
    assert B.kn_pruefen(), 'Lese-Abfragen verändert'
    paare = B.daten()
    assert [p['bb'] for p in paare] == list(LIVE) and {p['bb']: p['live']['id'] for p in paare} == LIVE
    for p in paare:
        assert (p['kennung'], p['e'], p['nr']) == RES[p['bb']] and p['pool'] == p['row']['p'] == 'test' and p['s_alt'] == 2 and p['s'] == p['row']['s'] == 3
        assert p['y'] == 'zahl' and p['y_alt'] == ('auswahl' if p['bb'] in ('BBT1-01', 'BBT1-02') else 'zahl') and p['fb'] and p['regel'] is None
    rc, out, err = py('tools/testaufgaben1_sql.py', '--pakete', '--pruefen')
    assert rc == 0, 'Pakete nicht auf dem Stand: python3 -I tools/testaufgaben1_sql.py --pakete\n' + err
    for n in range(1, 7):
        rc, out, err = py(f'tools/bestand_berichtigung{n}_sql.py', '--pakete', '--pruefen')
        assert rc == 0, f'BB{n}: Pakete verändert?\n' + err
    for t in (B.paket(paare, False), B.paket(paare, True)):
        assert t.startswith('-- Testaufgaben 1 / BBT1 (') and "set_config('statement_timeout', '170s', true)" in t and 'erst VTEST-S einspielen' in t
        assert t.count('VT1B-170') > 3 and 'vtest_umgehaengt' in t and not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I)
    print(f'Teil 1: 4 Paare (Kennung/Platz reserviert: {", ".join(f"{k} {v[0]}/{v[2]}" for k, v in RES.items())}), Fehlbilder '
          f'{sum(len(p["fb"]) for p in paare)}; Lese-Abfragen unverändert; Pakete auf dem Stand; BB1–BB6 unberührt')
    return paare


def aufbauen(pg, paare):
    T3.aufbauen(pg, B3.daten())
    out = pg.paket((AUS / 'bestand_berichtigung3_einspielen.sql').read_text(encoding='utf-8'))
    assert 'BB3 eingespielt' in out, out[-800:]
    belegt = ', '.join(str(i) for i in list(LIVE.values()) + [B.VT['aufgabe_id']])
    assert zahl(pg, f'select count(*) from schule.aufgabe where id in ({belegt})') == 0
    for i, p in enumerate(paare):
        d = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
        row = {f: d[f] for f in B1.FELDER if d.get(f) is not None}; row['r'] = 73000 + i
        pg.sql(f"select schule.aufgaben_einfuegen({p['e']}, $j${json.dumps([row], ensure_ascii=False)}$j$::jsonb);")
    # Übungen/Sicherungen der vier Etappen (Lernkarten-Regeln wie live)
    for th, e, l in ETAPPEN:
        rows = []
        for i, d in enumerate(json.loads((WURZEL / f'inhalte/themen/{th}.json').read_text(encoding='utf-8'))['aufgaben']):
            if d['l'] == l and d['p'] in ('uebung', 'sicherung'):
                row = {f: d[f] for f in B1.FELDER if d.get(f) is not None}; row['r'] = 75000 + i + (500 if l == 'flaeche' else 0)
                rows.append(row)
        pg.sql(f"select schule.aufgaben_einfuegen({e}, $j${json.dumps(rows, ensure_ascii=False)}$j$::jsonb);")
    satz = 'alter table schule.aufgabe disable trigger aufgabe_schutz;\n'
    for i, p in enumerate(paare):
        satz += f"update schule.aufgabe set id = {LIVE[p['bb']]} where einheit_id = {p['e']} and reihenfolge = {73000 + i};\n"
    vt_row = {'l': 'umdrehen', 't': 'umdrehen', 'p': 'test', 's': 3, 'g': 'begruenden', 'y': 'zahl', 'f': {'text': 'Nachbau VT1B-170: Verstehens-Test umdrehen'},
              'o': {'wert': 1}, 'w': 'Nachbau.', 'r': 80646}
    pg.sql(f"select schule.aufgaben_einfuegen(27, $j${json.dumps([vt_row], ensure_ascii=False)}$j$::jsonb);")
    satz += (f"update schule.aufgabe set id = {B.VT['aufgabe_id']} where einheit_id = 27 and reihenfolge = 80646;\n"
             "alter table schule.aufgabe enable trigger aufgabe_schutz;\n"
             "select setval(pg_get_serial_sequence('schule.aufgabe', 'id'), (select max(id) from schule.aufgabe));\n"
             f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test, schema) values ({B.VT['aufgabe_id']}, '{B.VT['kennung']}', {LIVE['BBT1-01']}, false);\n")
    pg.sql(satz)
    pg.sql(f"select schule.uebung_pruefen_wd(2, jsonb_build_object('aufgabe_id', (select min(id) from schule.aufgabe where einheit_id = 29 and variante_gruppe = 'umfang' and pool = 'uebung' and freigegeben), 'client_id', 'bbt1-t1', 'antwort', "
           "jsonb_build_object('wert', '1'), 'anlauf', 2));")


def lese01(pg):
    out = pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + (B.HIER / 'kennnummern_lesen/01.sql').read_text(encoding='utf-8'))
    z = [x.split('|') for x in out.strip().splitlines()]
    return {r[0]: r[1:] for r in z}


REGULAER = ("\\pset tuples_only on\nselect coalesce(string_agg(a.id::text, ',' order by a.id), '') from schule.aufgabe a where einheit_id = {e} and variante_gruppe = '{l}' "
            "and pool = 'test' and freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id);")
TABELLEN = ('versuch', 'karte_stand', 'sterne', 'lerntag', 'lernender', 'einheit', 'thema', 'regel')
VT_ZEILE = "\\pset tuples_only on\nselect to_jsonb(k)::text from schule.aufgabe_vtest k where kennung = 'VT1B-170';"


def teil2(paare):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    pg = T.PG(b)
    try:
        aufbauen(pg, paare)
        l1 = lese01(pg)
        for bb, kid in LIVE.items():
            r = l1[bb]
            assert r[0] == str(kid) and r[1:4] == ['t', 't', 't'] and r[4] == '0', (bb, r)
            assert r[5] == ('VT1B-170:52098->16393' if bb == 'BBT1-01' else ''), (bb, r)
            assert r[6] == ('2' if bb == 'BBT1-01' else '1'), (bb, r)
        print('Lese-Abfrage 01 am Nachbau = Live-Ergebnis (gefunden, freigegeben, Tipp leer, 0 Fehlbilder, VT1B-170 nur bei 01, Test frei 2/1/1/1)')
        probe, einsp = (B.AUS / 'testaufgaben1_probe.sql').read_text(encoding='utf-8'), (B.AUS / 'testaufgaben1_einspielen.sql').read_text(encoding='utf-8')
        assert (probe, einsp) == (B.paket(paare, True), B.paket(paare, False))
        assert T4.flugtest_umdrehen(pg, 0) == [LIVE['BBT1-01']] and T4.flugtest_umdrehen(pg, 1) == [B.VT['aufgabe_id']], 'Flugtest vorher'
        vor = {t: sig(pg, t) for t in TABELLEN + ('aufgabe_vtest',)}
        auf_vor = pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip()
        n_fb = sum(len(p['fb']) for p in paare)

        def nichts(was):
            assert pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip() == auf_vor, was
            assert {t: sig(pg, t) for t in TABELLEN + ('aufgabe_vtest',)} == vor, was

        soll = ('"neu_eingefuegt": 4', '"alte_gesperrt": 4', '"regeln_neu": 0', f'"fehlbilder_neu": {n_fb}', '"einheiten_geaendert": 3', '"zurueckgestellt": []',
                '"sollantworten_richtig": 4', f'"fehlantworten_gueltig_und_falsch": {n_fb}', '"lernkarten_regeln_gleich": true', '"vtest_umgehaengt": 1',
                '"kennnummern_geprueft": true', '"aufgabe_vtest": 1', '"fehler": 0')
        out = pg.paket(probe, erwartet_fehler='PROBELAUF bestanden')
        for s_ in soll: assert s_ in out, (s_, out[:2500])
        nichts('Probelauf')
        print(f'Probelauf bestanden: 4 neu / 4 gesperrt / {n_fb} Fehlbilder / 3 Einheiten / VT1B-170 umgehängt; Lernkarten-Regeln und Zahl je Vorrat gleich')
        falsch = dict(LIVE); falsch['BBT1-03'], falsch['BBT1-04'] = LIVE['BBT1-04'], LIVE['BBT1-03']
        pg.paket(B.paket(B.daten(live_ids=falsch), False), erwartet_fehler='hat nicht den erwarteten Stand')
        fremd = f"(select min(id) from schule.aufgabe a where not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id) and a.id not in ({', '.join(map(str, LIVE.values()))}, 52098))"
        faelle = ((f"alter table schule.aufgabe disable trigger aufgabe_schutz;\nupdate schule.aufgabe set loesungsweg = loesungsweg || ' ' where id = {LIVE['BBT1-02']};\n", 'Lösungsweg'),
                  (f"alter table schule.aufgabe disable trigger aufgabe_schutz;\nupdate schule.aufgabe set stufe = 3 where id = {LIVE['BBT1-04']};\n", 'Stufe'),
                  (f"update schule.aufgabe_vtest set ersetzt_test = {fremd} where kennung = 'VT1B-170';\n", 'BBT1-01'),
                  (f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test, schema) values ({fremd}, 'VT9Z-9996', {LIVE['BBT1-03']}, false);\n", 'BBT1-03'),
                  (f"insert into schule.misch_ausgabe (lernender_id, aufgabe_id) values (2, {LIVE['BBT1-02']});\n", 'offener Verweis'))
        for satz, erw in faelle:
            for paket_ in (einsp, probe):
                out = pg.sql(satz + T4.ein(paket_), erwartet_fehler=erw)
                assert 'BBT1 ABBRUCH' in out, (satz, out[-600:])
        nichts('Negativfälle')
        print('Negativfälle: Kennnummern vertauscht, Lösungsweg anders, Stufe der alten anders, VT1B-170 zeigt woanders hin, Vorgänger in aufgabe_vtest, '
              'offene Mischkarte -> Abbruch (Einspielen und Probe), nichts geblieben')
        for th, e, l in ETAPPEN:
            assert pg.sql(REGULAER.format(e=e, l=l)).strip() == str(LIVE[next(p['bb'] for p in paare if p['l'] == l)]), l
        vor_t = {t: sig(pg, t) for t in TABELLEN}
        out = pg.paket(einsp)
        assert 'BBT1 eingespielt' in out and all(s_ in out for s_ in soll), out[-1500:]
        assert {t: sig(pg, t) for t in TABELLEN} == vor_t, 'Versuche/Karten/Sterne/Einheiten verändert'
        for p in paare:
            nid = zahl(pg, f"select id from schule.aufgabe where einheit_id = {p['e']} and reihenfolge = {p['nr']}")
            assert pg.sql(REGULAER.format(e=p['e'], l=p['l'])).strip() == str(nid), p['bb']
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {nid} and freigegeben and pool = 'test' and stufe = 3 and antworttyp = 'zahl'") == 1
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {p['live']['id']} and not freigegeben") == 1
            assert zahl(pg, f"select count(*) from schule.aufgabe_fehlbild where aufgabe_id = {nid}") == len(p['fb'])
            if p['bb'] == 'BBT1-01': n01 = nid
            x = f"(select x from schule.aufgabe x where id = {nid})"
            w = str(p['row']['o']['wert']).replace('.', ',')
            assert pg.sql(f"\\pset tuples_only on\nselect (schule.antwort_bewerten({x}, jsonb_build_object('wert', '{w}')))->>'richtig';").strip() == 'true', p['bb']
            for f in p['fb']:
                assert pg.sql(f"\\pset tuples_only on\nselect (schule.antwort_bewerten({x}, jsonb_build_object('wert', '{f['wert'].replace('.', ',')}')))->>'richtig';").strip() == 'false'
        # BBT1-04 ohne Toleranz (Gegenprüfung 1313): nur 8,9 richtig; 8,8 und 9,0 falsch und als Fehlbild erkannt
        p4 = next(p for p in paare if p['bb'] == 'BBT1-04')
        assert 'toleranz' not in p4['row']['o'] and {'8.8', '9.0', '9'} & {f['wert'] for f in p4['fb']}
        x4 = f"(select x from schule.aufgabe x where einheit_id = 29 and reihenfolge = {p4['nr']})"
        for eingabe, soll_r in (('8,9', 'true'), ('8,8', 'false'), ('9,0', 'false'), ('9', 'false'), ('8,85', 'false')):
            r_ = pg.sql(f"\\pset tuples_only on\nselect (schule.antwort_bewerten({x4}, jsonb_build_object('wert', '{eingabe}')))->>'richtig';").strip()
            assert r_ == soll_r, ('BBT1-04', eingabe, r_)
        vt = json.loads(pg.sql(VT_ZEILE).strip())
        assert vt['ersetzt_test'] == n01 and vt['aufgabe_id'] == 52098, vt
        assert T4.flugtest_umdrehen(pg, 0) == [n01] and T4.flugtest_umdrehen(pg, 1) == [B.VT['aufgabe_id']], 'Flugtest nachher'
        nach = {t: sig(pg, t) for t in TABELLEN + ('aufgabe_vtest',)}
        out = pg.paket(einsp)
        assert '"neu_eingefuegt": 0' in out and '"schon_berichtigt": 4' in out, out[-1500:]
        assert {t: sig(pg, t) for t in TABELLEN + ('aufgabe_vtest',)} == nach, 'zweiter Lauf hat etwas verändert'
        print(f'Einspielen: 4 neu (Vorrat test, Stufe 3, Zahl), 4 gesperrt, {n_fb} Fehlbilder; je Etappe genau eine reguläre Test-Aufgabe vorher (alt) und nachher (neu); '
              'Soll-Antworten richtig, Fehlbilder falsch; VT1B-170.ersetzt_test 16393 -> neue Aufgabe; Flugtest umdrehen: bisheriger Modus die neue, Verstehens-Modus '
              'VT1B-170; Versuche/Karten/Sterne byteidentisch; zweiter Lauf: schon berichtigt, nichts verändert')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    paare = teil1()
    teil2(paare)
    print('OK')


if __name__ == '__main__':
    main()
