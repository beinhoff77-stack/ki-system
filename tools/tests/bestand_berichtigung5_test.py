"""VIERTE FASSUNG (Gegenprüfung 1307): BB5-06, -17, -24 (Test-Aufgaben) ausgesetzt – 29 Paare + 4 nur sperren; die alten Test-Aufgaben bleiben
freigegeben (im Nachbau mit ihren Live-Kennnummern). Die Beschreibung unten nennt noch die dritte Fassung.

Test für Bestands-Berichtigung 5 (tools/bestand_berichtigung5_sql.py, inhalte/mathe-profi/bestand-berichtigung-5/).

Teil 1 (immer): bauen.py --pruefen, nachrechnen.py 0 Abweichungen, pruefen-aufgabentexte 0 auffällig; 32 Paare (berichtigt 12, toleranz 16, tipp 4) und
  4 nur sperren mit Vorratsnachweis; 6 entfallen (live schon gesperrt) und stehen in keiner Datei des Pakets; Vorrat alt = neu je Paar; Einheit je Lernkarte
  (geteilte Themen: 309, 304) gleich der live gemeldeten; Erzeuger bricht ohne Kennnummern ab; Kennungen und Plätze frei (Runden, BB1–BB4, vtest, alle „r“
  der übrigen Pakete); Lese-Abfragen kennnummern_lesen/ auf dem Stand, nur lesend, je ≤ 4 kB; Paket-Dateien auf dem Stand; BB1–BB4 unberührt.
Teil 2 (nur mit lokalem Postgres): NACHBAU (NICHT die echte Datenbank) wie im BB3-Test, BB3 eingespielt, Einheit 15 für funktionen.gebrochen, die 36
  Vorgänger aus inhalte/themen über aufgaben_einfuegen, dazu der Vorrat der Etappen mit nur-Sperren wie im Repo. Die Lese-Abfragen liefern je Vorgänger genau
  1 Treffer (Tipp/Lösungsweg gleich, keine Fehlbilder, Vorrat, nicht in aufgabe_vtest, Einheit). Paket ohne Kennnummern: Probelauf meldet dieselben Vorgänger,
  Einspielen verweigert. Danach bekommen die Vorgänger im Nachbau die LIVE-Kennnummern aus kennnummern.json, und es laufen die GESCHRIEBENEN Dateien
  tools/tests/aus/bestand_berichtigung5_{probe,einspielen}.sql: Probelauf; Negativfälle (Kennnummern vertauscht, Tipp eines Test-Vorgängers geändert, Tipp
  des nur-Sperren-Vorgängers geändert, Vorrat trägt das Sperren nicht – Übung, Sicherung, Korrektur unter 2 –, Vorgänger in aufgabe_vtest) -> Abbruch,
  nichts geblieben; Einspielen (32 neu im selben Vorrat, 32 gesperrt, 4 nur gesperrt, 73 Fehlbilder; Test-Aufgaben je Etappe gleich viele; Antwortprobe:
  π und 3,14 richtig, Fehlwerte falsch; BB5-15 78/80/85/88 richtig; BB5-02 Lösung 6); zweiter Lauf = schon berichtigt.
Aufruf: python3 -I tools/tests/bestand_berichtigung5_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import bestand_berichtigung5_sql as B  # noqa: E402
import bestand_berichtigung3_sql as B3  # noqa: E402
import bestand_berichtigung1_sql as B1  # noqa: E402
import bestand_berichtigung1_test as T1  # noqa: E402
import bestand_berichtigung3_test as T3  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import regelbezug_sql as R  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
N, N_FB, N_SP = 29, 66, 4
ARTEN = {'berichtigt': 11, 'toleranz': 14, 'tipp': 4}
ENTFALLEN = ['BB5-22', 'BB5-26', 'BB5-27', 'BB5-31', 'BB5-32', 'BB5-34']
SPERR = ['BB5-07', 'BB5-08', 'BB5-09', 'BB5-42']
GEBROCHEN = json.loads((B.BB / 'kennnummern.json').read_text(encoding='utf-8'))['einheiten']['funktionen.gebrochen']['id'] or 900
sig, zahl = T1.sig, T1.zahl
PAKETE = [AUS / 'bestand_berichtigung5_probe.sql', AUS / 'bestand_berichtigung5_einspielen.sql', B.BB / 'abbildung.json']


def py(*args):
    p = subprocess.run([sys.executable, '-I', *args], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout, p.stderr


def teil1():
    for skript, arg, soll in (('inhalte/mathe-profi/bestand-berichtigung-5/bauen.py', ['--pruefen'], 'OK'),
                              ('inhalte/mathe-profi/bestand-berichtigung-5/nachrechnen.py', [], '0 Abweichungen'),
                              ('inhalte/mathe-profi/pruefen-aufgabentexte.py', ['bestand-berichtigung-5/vorschlag.json'], '0 auffällig')):
        rc, out, err = py(skript, *arg)
        assert rc == 0 and soll in out, (skript, out[-1500:] + err)
    try:
        B.daten(live_ids={}); abbruch = False
    except SystemExit as e:
        abbruch = 'Kennnummern fehlen' in str(e)
    assert abbruch, 'Erzeuger muss ohne Kennnummern abbrechen'
    kj = json.loads((B.BB / 'kennnummern.json').read_text(encoding='utf-8'))['kennnummern']
    eingetragen = all(v is not None for v in kj.values()) and not B.einheiten_fehlen()
    B.EINHEITEN_TEST['funktionen.gebrochen'] = GEBROCHEN if B.einheiten_fehlen() else None
    paare = B.daten(ohne_kennnummern=not eingetragen)
    sp = B.sperren_daten(ohne_kennnummern=True)
    vs = {v['kennung']: v for v in B.vorschlag_lesen()['aufgaben']}
    assert len(paare) == N and len(sp) == N_SP and sum(len(p['fb']) for p in paare) == N_FB
    assert {a: sum(vs[p['bb']]['art'] == a for p in paare) for a in ARTEN} == ARTEN
    for p in paare:
        alt = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
        assert alt['p'] == p['pool'] == p['row']['p'] and p['row']['s'] == alt['s'] and p['row']['l'] == alt['l'], p['bb']
        assert p['nf'] != p['af'] or p['na'] != p['aa'], p['bb']
    assert [x['bb'] for x in sp] == SPERR
    vj = B.vorschlag_lesen()
    assert [x['bb'] for x in vj['entfallen']] == ENTFALLEN and not set(ENTFALLEN) & ({p['bb'] for p in paare} | {x['bb'] for x in sp})
    kj_all = json.loads((B.BB / 'kennnummern.json').read_text(encoding='utf-8'))
    assert sorted(kj_all['schon_gesperrt']) == ENTFALLEN and not set(ENTFALLEN) & set(kj_all['kennnummern'])
    for p in paare + sp:
        assert kj_all['einheiten_live'].get(p['bb'], p['e']) == p['e'], (p['bb'], 'Einheit')
        plan_e = B.plan_lesen()[vs[p['bb']]['einheit_thema'] if p['bb'] in vs else next(v for v in vj['nur_sperren'] if v['kennung'] == p['bb'])['einheit_thema']]
        assert plan_e['id'] == p['e'] and (plan_e.get('lz') is None or p['l'] in plan_e['lz']), (p['bb'], 'Lernkarte nicht in der Einheit')
    assert {p['bb']: p['e'] for p in paare if p['e'] in (304, 309)} == {'BB5-12': 309, 'BB5-13': 309, 'BB5-14': 309, 'BB5-38': 304}
    assert [x['vorrat']['mindest'] for x in sp if x['pool'] == 'korrektur'] == [2]
    for x in sp:
        assert x['vorrat']['karte_vorher'] == x['vorrat']['karte_nachher'] and x['vorrat']['anzahl_nachher'] >= x['vorrat']['mindest'], x['bb']
    ks = [p['kennung'] for p in paare]
    assert len(set(ks)) == N and not set(ks) & B.fremde_kennungen()
    plaetze = [(p['e'], p['nr']) for p in paare]
    aus, _ = R.eingespielt()
    ep, nur_r = B.fremde_plaetze()
    assert len(set(plaetze)) == N and not set(plaetze) & set(aus) and not set(plaetze) & ep and not {r for _, r in plaetze} & nur_r, 'Platz schon belegt'
    B.EINHEITEN_TEST.clear()
    rc, out, err = py('tools/bestand_berichtigung5_sql.py', '--kennnummern-sql', '--pruefen')
    assert rc == 0, 'Lese-Abfragen nicht auf dem Stand: --kennnummern-sql --schreiben\n' + err
    kn = sorted(B.KN_DIR.glob('*.sql'))
    assert kn and all(len(f.read_bytes()) <= B.KN_MAX and B.nur_lesend(f.read_text(encoding='utf-8')) for f in kn)
    assert sum(f.read_text(encoding='utf-8').count("('BB5-") for f in kn) == N + N_SP
    for f in kn + PAKETE:
        if f.exists():
            assert not [k_ for k_ in ENTFALLEN if f"'{k_}'" in f.read_text(encoding='utf-8') or f'"{k_}"' in f.read_text(encoding='utf-8')], (f.name, 'entfallener Fall im Paket')
    if eingetragen:
        rc, out, err = py('tools/bestand_berichtigung5_sql.py', '--pakete', '--pruefen')
        assert rc == 0, err
    else:
        assert not [p for p in PAKETE if p.exists()], 'Paket-Dateien dürfen erst mit Kennnummern entstehen'
        rc, out, err = py('tools/bestand_berichtigung5_sql.py', '--pakete')
        assert rc != 0 and not [p for p in PAKETE if p.exists()]
    for skript in ('tools/bestand_berichtigung1_sql.py', 'tools/bestand_berichtigung2_sql.py', 'tools/bestand_berichtigung3_sql.py', 'tools/bestand_berichtigung4_sql.py'):
        rc, out, err = py(skript, '--pakete', '--pruefen')
        assert rc == 0, f'{skript}: Pakete verändert?\n' + err
    B.EINHEITEN_TEST['funktionen.gebrochen'] = GEBROCHEN
    po = B.daten(ohne_kennnummern=True, live_ids={})
    for t in (B.paket(po, False), B.paket(po, True)):
        assert t.startswith('-- Bestands-Berichtigung 5 (') and 'do $bb5s$' in t and t.index('do $bb5s$') < t.index('do $bb5$')
        assert 'bb4' not in t.lower() and 'bb3' not in t.lower() and 'VT1B' not in t and 'steht in schule.aufgabe_vtest' in t
    B.EINHEITEN_TEST.clear()
    print(f'Teil 1: {N} Paare ({", ".join(f"{a} {n}" for a, n in ARTEN.items())}) und {N_SP} nur sperren, {N_FB} Fehlbilder; Kennungen {ks[0]} … {ks[-1]} frei, '
          f'Plätze frei; {len(kn)} Lese-Abfragen (je ≤ {B.KN_MAX} B) auf dem Stand; '
          f'{"Pakete auf dem Stand" if eingetragen else "keine Paket-Dateien (Kennnummern fehlen)"}; BB1–BB4 unberührt')
    return paare


def ein(paket):
    return f"do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;"


def aufbauen(pg, alle):
    p3 = B3.daten()
    T3.aufbauen(pg, p3)
    out = pg.paket((AUS / 'bestand_berichtigung3_einspielen.sql').read_text(encoding='utf-8'))
    assert 'BB3 eingespielt' in out, out[-800:]
    pg.sql(f"insert into schule.thema values ({GEBROCHEN}, 'funktionen.gebrochen') on conflict do nothing; "
           f"insert into schule.einheit values ({GEBROCHEN}, {GEBROCHEN}, 'freigegeben');")
    for i, p in enumerate(alle):
        d = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
        row = {f: d[f] for f in B1.FELDER if d.get(f) is not None}
        row['r'] = 72000 + i
        pg.sql(f"select schule.aufgaben_einfuegen({p['e']}, $j${json.dumps([row], ensure_ascii=False)}$j$::jsonb);")
    # Vorrat der Etappen mit nur-Sperren wie im Repo (ohne die Vorgänger, die schon stehen): dreisatz/Übung (Einheit 67), netz/Korrektur und Sicherung (28)
    schon = {(p['datei'], p['alt_idx']) for p in alle}
    for th, e, l, pools in (('groessen.proportional', 67, 'dreisatz', ('uebung',)), ('messen.koerper_darstellung', 28, 'netz', ('korrektur', 'sicherung'))):
        datei = f'inhalte/themen/{th}.json'
        rows = []
        for i, d in enumerate(json.loads((WURZEL / datei).read_text(encoding='utf-8'))['aufgaben']):
            if d['l'] == l and d['p'] in pools and (datei, i) not in schon:
                row = {f: d[f] for f in B1.FELDER if d.get(f) is not None}; row['r'] = 74000 + i; rows.append(row)
        pg.sql(f"select schule.aufgaben_einfuegen({e}, $j${json.dumps(rows, ensure_ascii=False)}$j$::jsonb);")


def kennnummern_lesen(pg, erwartet):
    ids = {}
    for f in sorted(B.KN_DIR.glob('*.sql')):
        out = pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + f.read_text(encoding='utf-8'))
        for z in out.strip().splitlines():
            bb, treffer, kid, einheit, frei, tipp, weg, keine_fb, vorrat, vt, eintrag = z.split('|')
            assert (treffer, frei, tipp, weg, keine_fb, vt) == ('1', 't', 't', 't', 't', 'f'), z
            assert vorrat == erwartet[bb]['pool'] and int(einheit) == erwartet[bb]['e'] and eintrag == f'"{bb}": {kid},', z
            ids[bb] = int(kid)
    assert len(ids) == N + N_SP
    return ids


TABELLEN = ('versuch', 'karte_stand', 'sterne', 'lerntag', 'lernender', 'einheit', 'thema', 'regel', 'aufgabe_vtest')
ERLAUBT = "select set_config('bb5.ohne_kennnummern', 'ja', true);\n"


def bewerte(pg, nid, wert):
    return pg.sql(f"\\pset tuples_only on\nselect (schule.antwort_bewerten((select x from schule.aufgabe x where id = {nid}), "
                  f"jsonb_build_object('wert', '{wert}')))->>'richtig';").strip()


def teil2(paare):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    B.EINHEITEN_TEST['funktionen.gebrochen'] = GEBROCHEN
    po = B.daten(ohne_kennnummern=True, live_ids={})
    spo = B.sperren_daten(ohne_kennnummern=True, live_ids={})
    probe_o, einsp_o = B.paket(po, True, spo), B.paket(po, False, spo)
    alle = po + spo
    pg = T.PG(b)
    try:
        aufbauen(pg, alle)
        # die ausgesetzten Test-Vorgänger (BB5-06, -17, -24) bleiben live freigegeben: im Nachbau ebenfalls
        vj = {v['kennung']: v for v in B.vorschlag_lesen()['aufgaben']}
        aus_ids = {}
        for i, k_ in enumerate(B.AUSGESETZT):
            er = vj[k_]['ersetzt']
            d = json.loads((WURZEL / er['datei']).read_text(encoding='utf-8'))['aufgaben'][er['index_in_datei']]
            row = {f: d[f] for f in B1.FELDER if d.get(f) is not None}; row['r'] = 73000 + i
            pg.sql(f"select schule.aufgaben_einfuegen({er['einheit_id']}, $j${json.dumps([row], ensure_ascii=False)}$j$::jsonb);")
            aus_ids[k_] = zahl(pg, f"select id from schule.aufgabe where einheit_id = {er['einheit_id']} and reihenfolge = {73000 + i}")
        nb_ids = kennnummern_lesen(pg, {p['bb']: p for p in alle})
        print(f'Lese-Abfragen am Nachbau: {N + N_SP} × 1 Treffer, Tipp/Lösungsweg gleich, keine Fehlbilder, Vorrat und Einheit wie erwartet, nicht in aufgabe_vtest')
        out = pg.paket(probe_o, erwartet_fehler='PROBELAUF bestanden')
        m = re.search(r'"alte_ids": (\{[^}]*\})', out)
        assert m and {k: int(v) for k, v in json.loads(m.group(1)).items()} == {p['bb']: nb_ids[p['bb']] for p in po}
        pg.paket(einsp_o, erwartet_fehler='Paket OHNE Kennnummern gebaut')
        print('Paket ohne Kennnummern: Probelauf meldet dieselben Vorgänger wie die Lese-Abfragen, Einspielen verweigert')
        # Vorgänger auf die LIVE-Kennnummern (kennnummern.json) umstellen; dann laufen die geschriebenen Paket-Dateien unverändert
        ids = json.loads((B.BB / 'kennnummern.json').read_text(encoding='utf-8'))['kennnummern']
        assert sorted(ids) == sorted(list(nb_ids) + list(B.AUSGESETZT))
        nb_ids = {**nb_ids, **aus_ids}
        assert zahl(pg, f"select count(*) from schule.aufgabe where id in ({', '.join(map(str, ids.values()))})") == 0, 'Live-Kennnummer im Nachbau schon belegt'
        pg.sql('alter table schule.aufgabe disable trigger aufgabe_schutz;\n' + ''.join(f'update schule.aufgabe set id = {ids[k_]} where id = {nb_ids[k_]};\n' for k_ in ids)
               + "alter table schule.aufgabe enable trigger aufgabe_schutz;\nselect setval(pg_get_serial_sequence('schule.aufgabe', 'id'), (select max(id) from schule.aufgabe));\n")
        pk, spk = B.daten(), B.sperren_daten()
        probe, einsp = (AUS / 'bestand_berichtigung5_probe.sql').read_text(encoding='utf-8'), (AUS / 'bestand_berichtigung5_einspielen.sql').read_text(encoding='utf-8')
        assert probe == B.paket(pk, True, spk) and einsp == B.paket(pk, False, spk)
        vor = {t: sig(pg, t) for t in TABELLEN}
        auf_vor = pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip()

        def nichts_geaendert(was):
            assert pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip() == auf_vor, f'{was}: Aufgaben verändert'
            assert {t: sig(pg, t) for t in TABELLEN} == vor, f'{was}: Tabellen verändert'

        e_n = len({p['e'] for p in pk} | {x['e'] for x in spk})
        soll = (f'"neu_eingefuegt": {N}', f'"alte_gesperrt": {N}', f'"fehlbilder_neu": {N_FB}', '"zurueckgestellt": []', f'"sollantworten_richtig": {N}',
                f'"fehlantworten_gueltig_und_falsch": {N_FB}', '"lernkarten_regeln_gleich": true', '"fingerabdruck_unberuehrter_zeilen_gleich": true',
                '"fehler": 0', f'"gesperrt": {N_SP}', '"schon_gesperrt": 0', f'"aufgabe": {2 * N + N_SP}', f'"einheit": {e_n}')
        out = pg.paket(probe, erwartet_fehler='PROBELAUF bestanden')
        for s_ in soll + ('"kennnummern_geprueft": true',):
            assert s_ in out, (s_, out[:2500])
        nichts_geaendert('Probelauf')
        print(f'Probelauf der geschriebenen Datei (Live-Kennnummern) bestanden: {N} neu / {N} gesperrt / 4 nur gesperrt / {N_FB} Fehlbilder / {e_n} Einheiten')
        falsch = dict(ids); falsch['BB5-16'], falsch['BB5-18'] = ids['BB5-18'], ids['BB5-16']
        pg.paket(B.paket(B.daten(live_ids=falsch), False, spk), erwartet_fehler='hat nicht den erwarteten Stand')
        aus = 'alter table schule.aufgabe disable trigger aufgabe_schutz;\n'
        for satz, erw in ((aus + f"update schule.aufgabe set tipp = coalesce(tipp, '') || ' ' where id = {ids['BB5-18']};\n", 'abweichend: Tipp'),
                          (aus + f"update schule.aufgabe set tipp = coalesce(tipp, '') || ' ' where id = {ids['BB5-42']};\n", 'BB5-42: alte Aufgabe'),
                          (aus + f"update schule.aufgabe set freigegeben = false where einheit_id = 67 and variante_gruppe = 'dreisatz' and pool = 'uebung' and stufe = 3 "
                                 f"and id <> {ids['BB5-42']};\n", 'Vorrat trägt das Sperren nicht'),
                          (aus + "update schule.aufgabe set freigegeben = false where id = (select min(id) from schule.aufgabe where einheit_id = 28 and "
                                 f"variante_gruppe = 'netz' and pool = 'sicherung' and freigegeben and id not in ({ids['BB5-08']}, {ids['BB5-09']}));\n",
                           'Vorrat trägt das Sperren nicht'),
                          (aus + "update schule.aufgabe set freigegeben = false where id in (select id from schule.aufgabe where einheit_id = 28 and "
                                 f"variante_gruppe = 'netz' and pool = 'korrektur' and freigegeben and id <> {ids['BB5-07']} order by id limit 2);\n",
                           'Vorrat trägt das Sperren nicht'),
                          (f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test, schema) values ((select min(id) from schule.aufgabe a where a.id not in "
                           f"({', '.join(map(str, ids.values()))})), 'VT9Z-9996', {ids['BB5-18']}, false);\n", 'steht in schule.aufgabe_vtest')):
            for paket_ in (einsp, probe):
                out = pg.sql(satz + ein(paket_), erwartet_fehler=erw)
                assert 'BB5 ABBRUCH' in out, (erw, out[-500:])
        nichts_geaendert('Negativfälle')
        print('Negativfälle: Kennnummern vertauscht, Tipp eines Test-Vorgängers, Tipp des nur-Sperren-Vorgängers, Vorrat trägt nicht (Übung, Sicherung, Korrektur unter 2), Vorgänger in aufgabe_vtest -> Abbruch')
        test_vor = pg.sql("\\pset tuples_only on\nselect string_agg(einheit_id || '/' || variante_gruppe || ':' || n, ',' order by einheit_id, variante_gruppe) from "
                          "(select einheit_id, variante_gruppe, count(*) n from schule.aufgabe where pool = 'test' and freigegeben group by 1, 2) q;").strip()
        out = pg.paket(einsp)
        assert 'BB5 eingespielt' in out and all(s_ in out for s_ in soll), out[-1500:]
        assert pg.sql("\\pset tuples_only on\nselect string_agg(einheit_id || '/' || variante_gruppe || ':' || n, ',' order by einheit_id, variante_gruppe) from "
                      "(select einheit_id, variante_gruppe, count(*) n from schule.aufgabe where pool = 'test' and freigegeben group by 1, 2) q;").strip() == test_vor
        assert {t: sig(pg, t) for t in TABELLEN} == vor, 'Versuche/Karten/Sterne/Einheiten/aufgabe_vtest verändert'
        vs = {v['kennung']: v for v in B.vorschlag_lesen()['aufgaben']}
        nid = {}
        for p in pk:
            nid[p['bb']] = zahl(pg, f"select id from schule.aufgabe where einheit_id = {p['e']} and reihenfolge = {p['nr']} and freigegeben and pool = '{p['pool']}'")
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {ids[p['bb']]} and not freigegeben") == 1, p['bb']
        for k_ in SPERR:
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {ids[k_]} and not freigegeben") == 1, k_
        assert zahl(pg, "select count(*) from schule.aufgabe where einheit_id = 28 and variante_gruppe = 'netz' and pool = 'sicherung' and freigegeben") >= 5
        # Antwortprobe: π-Fälle (exakt π und 3,14 richtig, Fehlbilder falsch), BB5-15, BB5-02
        import math
        n_pi = 0
        for p in pk:
            v = vs[p['bb']]
            if 'pi' not in v: continue
            d = v['pi']['stellen']
            f = lambda e, pi: eval(e, {'__builtins__': {}}, {'PI': pi})
            for x in (round(f(v['pi']['ausdruck'], math.pi), d), round(f(v['pi']['ausdruck'], 3.14), d)):
                assert bewerte(pg, nid[p['bb']], str(x).replace('.', ',')) == 'true', (p['bb'], x)
            for e in v['pi']['fehl']:
                assert bewerte(pg, nid[p['bb']], str(round(f(e, 3.14), d)).replace('.', ',')) == 'false', (p['bb'], e)
            n_pi += 1
        for x, r in (('78', 'true'), ('80', 'true'), ('85', 'true'), ('88', 'true'), ('42', 'false'), ('89', 'false')):
            assert bewerte(pg, nid['BB5-15'], x) == r, ('BB5-15', x)
        assert bewerte(pg, nid['BB5-02'], '6') == 'true' and bewerte(pg, nid['BB5-02'], '1') == 'false'
        assert bewerte(pg, nid['BB5-04'], '7,5') == 'false' and bewerte(pg, nid['BB5-04'], '8') == 'true'
        assert bewerte(pg, nid['BB5-01'], '160') == 'true' and bewerte(pg, nid['BB5-01'], '161') == 'false'
        # Antworten mit „,0“ und ohne: beide richtig (Soll 443 bzw. 2463 als ganze Zahl gespeichert, Eingabe mit oder ohne Nachkommanull)
        for k_, xs in (('BB5-21', ('2463', '2463,0', '2461,8')), ('BB5-30', ('3017', '3015', '3015,0'))):
            for x in xs:
                assert bewerte(pg, nid[k_], x) == 'true', (k_, x)
        nach = {t: sig(pg, t) for t in TABELLEN}
        out = pg.paket(einsp)
        assert '"neu_eingefuegt": 0' in out and f'"schon_berichtigt": {N}' in out and f'"schon_gesperrt": {N_SP}' in out, out[-1500:]
        out = pg.sql(ERLAUBT + ein(einsp_o))
        assert f'"schon_berichtigt": {N}' in out
        assert {t: sig(pg, t) for t in TABELLEN} == nach, 'zweiter Lauf hat etwas verändert'
        print(f'Einspielen: {N} neu im selben Vorrat, {N} gesperrt, 4 nur gesperrt, {N_FB} Fehlbilder; Test-Aufgaben je Etappe gleich viele; Antwortprobe '
              f'{n_pi} π-Fälle (π und 3,14 richtig, Fehlwege falsch, „2463“ und „2463,0“ beide richtig), BB5-15 (78–88), BB5-01 (160), BB5-02, BB5-04; zweiter Lauf: schon berichtigt')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        B.EINHEITEN_TEST.clear()
        pg.ende()


def main():
    paare = teil1()
    teil2(paare)
    print('OK')


if __name__ == '__main__':
    main()
