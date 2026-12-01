"""Test für Bestands-Berichtigung 6 (tools/bestand_berichtigung6_sql.py, inhalte/mathe-profi/bestand-berichtigung-6/).

Teil 1 (immer): bauen.py --pruefen, nachrechnen.py 0 Abweichungen, pruefen-aufgabentexte 0 auffällig; 47 Paare (toleranz 45, berichtigt 2), keine
  nur-Sperren; 19 entfallen (live schon gesperrt) und stehen in keiner Paket-Datei; Einheit je Lernkarte gleich der live gemeldeten; jede Toleranz ≤ 5;
  Kennungen und Plätze frei (Runden, BB1–BB5, vtest, alle „r“ der übrigen Pakete); Lese-Abfragen (Stufe 1) unverändert; Pakete auf dem Stand; BB1–BB5 unberührt.
Teil 2 (nur mit lokalem Postgres): NACHBAU (NICHT die echte Datenbank) wie im BB3-Test, BB3 eingespielt, Einheiten 62/66/91 für die Themen außerhalb des
  Plans, alle 66 Vorgänger der Stufe 1 über aufgaben_einfuegen, die 19 entfallenen danach gesperrt (wie live). Die Lese-Abfragen der Stufe 1 liefern für die
  47 treffer_frei = 1 und für die 19 treffer_frei = 0. Danach bekommen die 47 Vorgänger die LIVE-Kennnummern aus kennnummern.json, und es laufen die
  GESCHRIEBENEN Dateien: Probelauf; Negativfälle (Kennnummern vertauscht, Tipp eines Vorgängers geändert, Vorgänger in aufgabe_vtest, Test-Vorgänger
  gesperrt) -> Abbruch, nichts geblieben; Einspielen (47 neu im selben Vorrat, 47 gesperrt, 99 Fehlbilder; Test-Aufgaben je Etappe gleich viele, BB6-24 bleibt
  die einzige Test-Aufgabe ihrer Etappe); Antwortprobe: jeder richtige Weg (π-Taste, 3,14, gerundete Zwischenergebnisse) richtig, jeder Fehlweg und
  „mit 3 statt π“ falsch; Grenzfälle: Soll richtig, Soll ± eine Stufe falsch; zweiter Lauf = schon berichtigt.
Aufruf: python3 -I tools/tests/bestand_berichtigung6_test.py   (endet mit OK)
"""
import json
import math
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import bestand_berichtigung6_sql as B  # noqa: E402
import bestand_berichtigung3_sql as B3  # noqa: E402
import bestand_berichtigung1_sql as B1  # noqa: E402
import bestand_berichtigung1_test as T1  # noqa: E402
import bestand_berichtigung3_test as T3  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import regelbezug_sql as R  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
N, N_FB, N_ENT = 47, 101, 19    # Gegenprüfung 1314: BB6-64/-65 je ein Fehlbild „zu vorsichtig“ mehr (99 -> 101)
ARTEN = {'berichtigt': 2, 'toleranz': 45}
KJ = json.loads((B.BB / 'kennnummern.json').read_text(encoding='utf-8'))
EINHEITEN_AUSSEN = {th: e['id'] for th, e in KJ['einheiten'].items()}          # funktionen.trig 62, stochastik.mehrstufig 66, zahlen.schranken 91
sig, zahl = T1.sig, T1.zahl
PAKETE = [AUS / 'bestand_berichtigung6_probe.sql', AUS / 'bestand_berichtigung6_einspielen.sql', B.BB / 'abbildung.json']


def py(*args):
    p = subprocess.run([sys.executable, '-I', *args], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout, p.stderr


def teil1():
    for skript, arg, soll in (('inhalte/mathe-profi/bestand-berichtigung-6/bauen.py', ['--pruefen'], 'OK'),
                              ('inhalte/mathe-profi/bestand-berichtigung-6/nachrechnen.py', [], '0 Abweichungen'),
                              ('inhalte/mathe-profi/pruefen-aufgabentexte.py', ['bestand-berichtigung-6/vorschlag.json'], '0 auffällig')):
        rc, out, err = py(skript, *arg)
        assert rc == 0 and soll in out, (skript, out[-1500:] + err)
    try:
        B.daten(live_ids={}); abbruch = False
    except SystemExit as e:
        abbruch = 'Kennnummern fehlen' in str(e)
    assert abbruch, 'Erzeuger muss ohne Kennnummern abbrechen'
    paare = B.daten()
    vj = B.vorschlag_lesen()
    vs = {v['kennung']: v for v in vj['aufgaben']}
    assert len(paare) == N and not vj['nur_sperren'] and sum(len(p['fb']) for p in paare) == N_FB
    assert {a: sum(vs[p['bb']]['art'] == a for p in paare) for a in ARTEN} == ARTEN
    ent = [x['bb'] for x in vj['entfallen']]
    assert len(ent) == N_ENT and sorted(ent) == sorted(KJ['schon_gesperrt']) and not set(ent) & {p['bb'] for p in paare} and not set(ent) & set(KJ['kennnummern'])
    for p in paare:
        alt = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
        assert alt['p'] == p['pool'] == p['row']['p'] and p['row']['s'] == alt['s'] and p['row']['l'] == alt['l'], p['bb']
        assert KJ['einheiten_live'].get(p['bb'], p['e']) == p['e'] and f"{p['e']}/{p['l']}/{p['pool']}" in KJ['vorrat_live'], p['bb']
        assert p['row']['o'].get('toleranz', 0) <= 5, (p['bb'], 'Toleranz über 5')
        assert p['live']['id'] == KJ['kennnummern'][p['bb']]
    assert {p['bb']: p['e'] for p in paare if p['thema'] in EINHEITEN_AUSSEN} == {'BB6-56': 62, 'BB6-61': 66, 'BB6-64': 91, 'BB6-65': 91}
    assert [p['bb'] for p in paare if p['pool'] == 'test'] == ['BB6-24']
    ks = [p['kennung'] for p in paare]
    assert len(set(ks)) == N and not set(ks) & B.fremde_kennungen()
    plaetze = [(p['e'], p['nr']) for p in paare]
    aus, _ = R.eingespielt()
    ep, nur_r = B.fremde_plaetze()
    assert len(set(plaetze)) == N and not set(plaetze) & set(aus) and not set(plaetze) & ep and not {r for _, r in plaetze} & nur_r, 'Platz schon belegt'
    rc, out, err = py('tools/bestand_berichtigung6_sql.py', '--kennnummern-sql', '--pruefen')
    assert rc == 0, 'Lese-Abfragen der Stufe 1 verändert'
    rc, out, err = py('tools/bestand_berichtigung6_sql.py', '--pakete', '--pruefen')
    assert rc == 0, err
    for f in PAKETE:
        t = f.read_text(encoding='utf-8')
        assert not [k for k in ent if f"'{k}'" in t or f'"{k}"' in t], (f.name, 'entfallener Fall im Paket')
    for skript in ('tools/bestand_berichtigung1_sql.py', 'tools/bestand_berichtigung2_sql.py', 'tools/bestand_berichtigung3_sql.py',
                   'tools/bestand_berichtigung4_sql.py', 'tools/bestand_berichtigung5_sql.py'):
        rc, out, err = py(skript, '--pakete', '--pruefen')
        assert rc == 0, f'{skript}: Pakete verändert?\n' + err
    t = PAKETE[1].read_text(encoding='utf-8')
    assert t.startswith('-- Bestands-Berichtigung 6 (') and 'do $bb6s$' not in t and t.count('$bb6$') == 2 and 'steht in schule.aufgabe_vtest' in t
    print(f'Teil 1: {N} Paare ({", ".join(f"{a} {n}" for a, n in ARTEN.items())}), {N_ENT} entfallen, {N_FB} Fehlbilder; Kennungen {ks[0]} … {ks[-1]} frei, '
          'Plätze frei; Einheiten wie live; Toleranzen ≤ 5; Lese-Abfragen unverändert; Pakete auf dem Stand; BB1–BB5 unberührt')
    return paare


def ein(paket):
    return f"do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;"


def stufe1():
    """Die 66 Vorgänger der Stufe 1 (Paare + entfallen): (bb, datei, index, Einheit im Nachbau)."""
    vj = B.vorschlag_lesen()
    plan = B.plan_lesen()
    out = [(v['kennung'], v['ersetzt']['datei'], v['ersetzt']['index_in_datei'], v['ersetzt']['einheit_id']) for v in vj['aufgaben']]
    for x in vj['entfallen']:
        e = plan.get(x['thema'], {}).get('id')
        if x['thema'] == 'raum.schraegbilder': e = 310
        out.append((x['bb'], f'inhalte/themen/{x["thema"]}.json', x['index_in_datei'], e))
    return sorted(out)


def aufbauen(pg):
    p3 = B3.daten()
    T3.aufbauen(pg, p3)
    out = pg.paket((AUS / 'bestand_berichtigung3_einspielen.sql').read_text(encoding='utf-8'))
    assert 'BB3 eingespielt' in out, out[-800:]
    for th, e in EINHEITEN_AUSSEN.items():
        assert zahl(pg, f'select count(*) from schule.einheit where id = {e}') == 0, (th, e, 'Einheit im Nachbau schon belegt')
        pg.sql(f"insert into schule.thema values ({e}, '{th}') on conflict do nothing; insert into schule.einheit values ({e}, {e}, 'freigegeben');")
    for i, (bb, datei, idx, e) in enumerate(stufe1()):
        d = json.loads((WURZEL / datei).read_text(encoding='utf-8'))['aufgaben'][idx]
        row = {f: d[f] for f in B1.FELDER if d.get(f) is not None}
        row['r'] = 72000 + i
        pg.sql(f"select schule.aufgaben_einfuegen({e}, $j${json.dumps([row], ensure_ascii=False)}$j$::jsonb);")
    # die 19 entfallenen wie live sperren
    for bb, datei, idx, e in stufe1():
        if bb in KJ['schon_gesperrt']:
            d = json.loads((WURZEL / datei).read_text(encoding='utf-8'))['aufgaben'][idx]
            pg.sql("alter table schule.aufgabe disable trigger aufgabe_schutz;\n"
                   f"update schule.aufgabe set freigegeben = false where einheit_id = {e} and frage->>'text' = $t${d['f']['text']}$t$ and loesung = $j${json.dumps(d['o'])}$j$::jsonb;\n"
                   "alter table schule.aufgabe enable trigger aufgabe_schutz;")


def kennnummern_lesen(pg):
    ids, gesperrt = {}, set()
    for f in sorted(B.KN_DIR.glob('*.sql')):
        out = pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + f.read_text(encoding='utf-8'))
        for z in out.strip().splitlines():
            bb, treffer, frei, kid, alle, einheit, fg, tipp, weg, kf, vt, vorrat, vf, vg, eintrag = z.split('|')
            assert treffer == '1' and (tipp, weg, kf, vt) == ('t', 't', 't', 'f'), z
            if bb in KJ['schon_gesperrt']:
                assert frei == '0' and fg == 'f' and eintrag == f'"{bb}": null,', z; gesperrt.add(bb)
            else:
                assert frei == '1' and fg == 't' and eintrag == f'"{bb}": {kid},' and int(vf) >= 1, z
                ids[bb] = int(kid)
    assert len(ids) == N and len(gesperrt) == N_ENT
    return ids


TABELLEN = ('versuch', 'karte_stand', 'sterne', 'lerntag', 'lernender', 'einheit', 'thema', 'regel', 'aufgabe_vtest')


def bewerte(pg, nid, wert):
    w = f'{wert}'.replace('.', ',')
    return pg.sql(f"\\pset tuples_only on\nselect (schule.antwort_bewerten((select x from schule.aufgabe x where id = {nid}), "
                  f"jsonb_build_object('wert', '{w}')))->>'richtig';").strip()


def teil2(paare):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    M = B3  # noqa: F841
    pg = T.PG(b)
    try:
        aufbauen(pg)
        nb = kennnummern_lesen(pg)
        print(f'Lese-Abfragen der Stufe 1 am Nachbau: {N} × treffer_frei 1, {N_ENT} × treffer_frei 0 (schon gesperrt), Tipp/Lösungsweg gleich, keine Fehlbilder')
        ids = KJ['kennnummern']
        assert zahl(pg, f"select count(*) from schule.aufgabe where id in ({', '.join(map(str, ids.values()))})") == 0, 'Live-Kennnummer im Nachbau schon belegt'
        pg.sql('alter table schule.aufgabe disable trigger aufgabe_schutz;\n' + ''.join(f'update schule.aufgabe set id = {ids[k]} where id = {nb[k]};\n' for k in ids)
               + "alter table schule.aufgabe enable trigger aufgabe_schutz;\nselect setval(pg_get_serial_sequence('schule.aufgabe', 'id'), (select max(id) from schule.aufgabe));\n")
        # Live-Altzustand (Probelauf 02.12.): auf dem Platz des Vorgängers von BB6-58 (Einheit 94) liegt eine zweite freigegebene Aufgabe mit anderem Vorrat,
        # anderer Lernkarte und anderem Inhalt (live: id 30575, test, zylinder_oberflaeche) – das Paket muss trotzdem laufen
        platz58 = zahl(pg, f"select reihenfolge from schule.aufgabe where id = {ids['BB6-58']}")
        pg.sql("insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, tipp, loesungsweg, reihenfolge, pool, freigegeben, stufe) values "
               f"(94, 'zylinder_oberflaeche', 'zahl', '{{\"text\": \"Ein Becher ohne Deckel (Nachbau)\"}}', '{{\"wert\": 1}}', null, 'w', {platz58}, 'test', true, 2);")
        assert zahl(pg, f"select count(*) from schule.aufgabe where einheit_id = 94 and reihenfolge = {platz58} and freigegeben") == 2
        probe, einsp = PAKETE[0].read_text(encoding='utf-8'), PAKETE[1].read_text(encoding='utf-8')
        assert probe == B.paket(paare, True) and einsp == B.paket(paare, False)
        vor = {t: sig(pg, t) for t in TABELLEN}
        auf_vor = pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip()

        def nichts_geaendert(was):
            assert pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip() == auf_vor, f'{was}: Aufgaben verändert'
            assert {t: sig(pg, t) for t in TABELLEN} == vor, f'{was}: Tabellen verändert'

        e_n = len({p['e'] for p in paare})
        soll = (f'"neu_eingefuegt": {N}', f'"alte_gesperrt": {N}', f'"fehlbilder_neu": {N_FB}', '"zurueckgestellt": []', f'"sollantworten_richtig": {N}',
                f'"fehlantworten_gueltig_und_falsch": {N_FB}', '"lernkarten_regeln_gleich": true', '"fingerabdruck_unberuehrter_zeilen_gleich": true',
                '"fehler": 0', f'"aufgabe": {2 * N}', f'"einheit": {e_n}', '"kennnummern_geprueft": true', f'"einheiten_geaendert": {e_n}')
        out = pg.paket(probe, erwartet_fehler='PROBELAUF bestanden')
        for s_ in soll:
            assert s_ in out, (s_, out[:2500])
        m = re.search(r'"alte_ids": (\{[^}]*\})', out)
        assert m and {k: int(v) for k, v in json.loads(m.group(1)).items()} == ids
        nichts_geaendert('Probelauf')
        print(f'Probelauf der geschriebenen Datei (Live-Kennnummern) bestanden: {N} neu / {N} gesperrt / {N_FB} Fehlbilder / {e_n} Einheiten')
        falsch = dict(ids); falsch['BB6-02'], falsch['BB6-06'] = ids['BB6-06'], ids['BB6-02']
        pg.paket(B.paket(B.daten(live_ids=falsch), False), erwartet_fehler='hat nicht den erwarteten Stand')
        aus = 'alter table schule.aufgabe disable trigger aufgabe_schutz;\n'
        for satz, erw in ((aus + f"update schule.aufgabe set tipp = coalesce(tipp, '') || ' ' where id = {ids['BB6-24']};\n", 'abweichend: Tipp'),
                          (aus + f"update schule.aufgabe set freigegeben = false where id = {ids['BB6-24']};\n", 'BB6-24'),
                          ("insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, reihenfolge, pool, freigegeben, stufe) "
                           f"select einheit_id, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, reihenfolge, pool, true, stufe from schule.aufgabe where id = {ids['BB6-58']};\n",
                           'BB6-58: 2 alte'),
                          (f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test, schema) values ((select min(id) from schule.aufgabe a where a.id not in "
                           f"({', '.join(map(str, ids.values()))})), 'VT9Z-9995', {ids['BB6-24']}, false);\n", 'steht in schule.aufgabe_vtest')):
            for paket_ in (einsp, probe):
                out = pg.sql(satz + ein(paket_), erwartet_fehler=erw)
                assert 'BB6 ABBRUCH' in out, (erw, out[-500:])
        nichts_geaendert('Negativfälle')
        print('Negativfälle: Kennnummern vertauscht, Tipp des Test-Vorgängers geändert, Test-Vorgänger gesperrt, Vorgänger von BB6-58 mit gleichem Inhalt doppelt auf seinem Platz, '
              'Vorgänger in aufgabe_vtest -> Abbruch; zweite Aufgabe anderen Vorrats/anderer Lernkarte auf demselben Platz (Live-Altzustand Einheit 94) -> läuft')
        q_test = ("\\pset tuples_only on\nselect string_agg(einheit_id || '/' || variante_gruppe || ':' || n, ',' order by einheit_id, variante_gruppe) from "
                  "(select einheit_id, variante_gruppe, count(*) n from schule.aufgabe where pool = 'test' and freigegeben group by 1, 2) q;")
        test_vor = pg.sql(q_test).strip()
        out = pg.paket(einsp)
        assert 'BB6 eingespielt' in out and all(s_ in out for s_ in soll), out[-1500:]
        assert pg.sql(q_test).strip() == test_vor
        assert {t: sig(pg, t) for t in TABELLEN} == vor, 'Versuche/Karten/Sterne/Einheiten/aufgabe_vtest verändert'
        vs = {v['kennung']: v for v in B.vorschlag_lesen()['aufgaben']}
        nid = {}
        for p in paare:
            nid[p['bb']] = zahl(pg, f"select id from schule.aufgabe where einheit_id = {p['e']} and reihenfolge = {p['nr']} and freigegeben and pool = '{p['pool']}'")
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {ids[p['bb']]} and not freigegeben") == 1, p['bb']
        assert zahl(pg, f"select count(*) from schule.aufgabe where einheit_id = 65 and variante_gruppe = 'kegel_mantel' and pool = 'test' and freigegeben") == 1
        # Antwortprobe
        M = B.BB / 'inhalt.py'
        import importlib.util
        spec = importlib.util.spec_from_file_location('bb6_inhalt_t', M); I = importlib.util.module_from_spec(spec); spec.loader.exec_module(I)
        n_r = n_f = 0
        for p in paare:
            v, o = vs[p['bb']], vs[p['bb']]['aufgabe']['o']
            if 'pi' in v:
                pi, d = v['pi'], v['pi']['stellen']
                for w in [pi['ausdruck']] + pi['wege']:
                    for pz in (math.pi, 3.14):
                        x = round(I.ev(w, pz), d)
                        assert bewerte(pg, nid[p['bb']], f'{x:.{d}f}') == 'true', (p['bb'], w, pz, x); n_r += 1
                for w in pi['fehl'] + [pi['ausdruck'].replace('PI', '3')]:
                    x = round(I.ev(w, math.pi), d)
                    assert bewerte(pg, nid[p['bb']], f'{x:.{d}f}') == 'false', (p['bb'], w, x); n_f += 1
            else:
                d = v['grenze']['stellen']
                assert bewerte(pg, nid[p['bb']], f'{o["wert"]:.{d}f}') == 'true', p['bb']; n_r += 1
                for x in (o['wert'] - 10 ** -d, o['wert'] + 10 ** -d):
                    assert bewerte(pg, nid[p['bb']], f'{x:.{d}f}') == 'false', (p['bb'], x); n_f += 1
        assert bewerte(pg, nid['BB6-57'], '31,9') == 'true' and bewerte(pg, nid['BB6-57'], '31,8') == 'false'
        assert bewerte(pg, nid['BB6-59'], '613') == 'true' and bewerte(pg, nid['BB6-59'], '612') == 'false'
        assert bewerte(pg, nid['BB6-64'], '8,05') == 'true' and bewerte(pg, nid['BB6-64'], '8,06') == 'false'
        assert bewerte(pg, nid['BB6-64'], '8,04') == 'false'                    # Gegenprüfung 1314: größte garantierte Untergrenze, nicht irgendeine
        assert [bewerte(pg, nid['BB6-65'], w) for w in ('12,37', '12,38', '12,39')] == ['false', 'true', 'false']
        nach = {t: sig(pg, t) for t in TABELLEN}
        out = pg.paket(einsp)
        assert '"neu_eingefuegt": 0' in out and f'"schon_berichtigt": {N}' in out, out[-1500:]
        assert {t: sig(pg, t) for t in TABELLEN} == nach, 'zweiter Lauf hat etwas verändert'
        print(f'Einspielen: {N} neu im selben Vorrat, {N} gesperrt, {N_FB} Fehlbilder; Test-Aufgaben je Etappe gleich viele (BB6-24 bleibt einzige Test-Aufgabe); '
              f'Antwortprobe {n_r} richtige Wege richtig, {n_f} Fehlwege falsch; zweiter Lauf: schon berichtigt')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    paare = teil1()
    teil2(paare)
    print('OK')


if __name__ == '__main__':
    main()
