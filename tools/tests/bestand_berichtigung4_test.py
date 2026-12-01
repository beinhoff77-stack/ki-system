"""Test für Bestands-Berichtigung 4 (tools/bestand_berichtigung4_sql.py, inhalte/mathe-profi/bestand-berichtigung-4/).

Teil 1 (immer): vorschlag.json auf dem Stand (bauen.py --pruefen), nachrechnen.py 0 Abweichungen, pruefen-aufgabentexte 0 auffällig; 13 Pflichtpaare
  (Auftragspunkte 1: 8, 2–6: je 1); Vorrat alt = neu je Paar, BB4-03 ist die einzige Test-Aufgabe ihrer Etappe im Bestand und bleibt „test“;
  --sql/--pakete brechen ohne Kennnummern ab; Kennungen eindeutig und frei (Runden, BB1–BB3, vtest), Plätze eindeutig und frei (eingespielte Runden,
  BB1–BB3, alle „r“ der übrigen Pakete in tools/tests/aus); kennnummern_lesen.sql auf dem Stand und nur lesend; Paket-Dateien gibt es erst mit
  Kennnummern (dann auf dem Stand); BB1-/BB2-/BB3-Pakete unberührt.
Teil 2 (nur mit lokalem Postgres): NACHBAU (NICHT die echte Datenbank) wie im BB3-Test (NF-S, BB2, VTEST-S, vtest_w1), dazu BB3 eingespielt und die 13
  Vorgänger aus inhalte/themen über aufgaben_einfuegen. kennnummern_lesen.sql am Nachbau -> 13 × 1 Treffer, Tipp/Lösungsweg gleich, keine Fehlbilder,
  Vorrat wie erwartet, nicht in aufgabe_vtest. Paket ohne Kennnummern: Probelauf meldet dieselben alte_ids, Einspielen verweigert. Paket mit den gelesenen
  Kennnummern: Probelauf; Negativfälle (Kennnummer vertauscht, Tipp geändert, Vorgänger der Test-Aufgabe als ersetzt_test in aufgabe_vtest – auch in
  kennnummern_lesen.sql sichtbar) -> Abbruch, nichts geblieben; Einspielen (13 neu, 13 gesperrt, 39 Fehlbilder; je Paar neue Aufgabe im selben Vorrat;
  in Einheit 27 / umdrehen / test genau eine freigegebene Aufgabe vorher und nachher, nachher die berichtigte; BB4-10 ohne Toleranz; Versuche/Karten/Sterne
  byteidentisch); zweiter Lauf = schon berichtigt.
Aufruf: python3 -I tools/tests/bestand_berichtigung4_test.py   (endet mit OK; Teil 2 wird übersprungen, wenn kein Postgres da ist)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import bestand_berichtigung4_sql as B  # noqa: E402
import bestand_berichtigung3_sql as B3  # noqa: E402
import bestand_berichtigung1_sql as B1  # noqa: E402
import bestand_berichtigung1_test as T1  # noqa: E402
import bestand_berichtigung3_test as T3  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import regelbezug_sql as R  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
N, N_FB, N_REGEL, N_EINHEIT = 13, 39, 0, 3
GRUPPEN = {'1': 8, '2': 1, '3': 1, '4': 1, '5': 1, '6': 1}
POOL = {'BB4-01': 'uebung', 'BB4-02': 'uebung', 'BB4-03': 'test', 'BB4-04': 'korrektur', 'BB4-05': 'korrektur', 'BB4-06': 'sicherung',
        'BB4-07': 'sicherung', 'BB4-08': 'uebung', 'BB4-09': 'uebung', 'BB4-10': 'uebung', 'BB4-11': 'uebung', 'BB4-12': 'uebung', 'BB4-13': 'uebung'}
sig, zahl = T1.sig, T1.zahl
PAKETE = [AUS / 'bestand_berichtigung4_probe.sql', AUS / 'bestand_berichtigung4_einspielen.sql', B.BB / 'abbildung.json']


def py(*args):
    p = subprocess.run([sys.executable, '-I', *args], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout, p.stderr


def teil1():
    for skript, soll in (('inhalte/mathe-profi/bestand-berichtigung-4/bauen.py', 'OK'), ('inhalte/mathe-profi/bestand-berichtigung-4/nachrechnen.py', '0 Abweichungen')):
        rc, out, err = py(skript, *(['--pruefen'] if skript.endswith('bauen.py') else []))
        assert rc == 0 and soll in out, out + err
    rc, out, err = py('inhalte/mathe-profi/pruefen-aufgabentexte.py', 'bestand-berichtigung-4/vorschlag.json')
    assert rc == 0 and '0 auffällig' in out, out
    try:
        B.daten(live_ids={}); abbruch = False
    except SystemExit as e:
        abbruch = 'Kennnummern fehlen' in str(e)
    assert abbruch, 'Erzeuger muss ohne Kennnummern abbrechen'
    kj = json.loads((B.BB / 'kennnummern.json').read_text(encoding='utf-8'))['kennnummern']
    eingetragen = all(v is not None for v in kj.values())
    paare = B.daten(ohne_kennnummern=not eingetragen)
    assert len(paare) == N and [p['bb'] for p in paare] == [f'BB4-{i:02d}' for i in range(1, N + 1)]
    assert {g: sum(p['gruppe'] == g for p in paare) for g in GRUPPEN} == GRUPPEN
    assert sum(1 for p in paare if p['regel']) == N_REGEL and sum(len(p['fb']) for p in paare) == N_FB and len({p['e'] for p in paare}) == N_EINHEIT
    vs = {v['kennung']: v for v in json.loads((B.BB / 'vorschlag.json').read_text(encoding='utf-8'))['aufgaben']}
    for p in paare:
        alt = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
        assert alt['p'] == p['pool'] == p['row']['p'] == POOL[p['bb']] == vs[p['bb']]['pool_alt'] == vs[p['bb']]['pool_neu'], p['bb']
        assert p['row']['s'] == p['s'] == alt['s'] and p['row']['l'] == p['l'] == alt['l'] and p['row'].get('t') == alt.get('t'), p['bb']
        assert p['ao'] == alt['o'] and (p['row']['o'] == alt['o'] or p['bb'] == 'BB4-10'), p['bb']
        assert p['nf'] != p['af'] or p['na'] != p['aa'], p['bb']
    assert paare[9]['row']['o'] == {'wert': 32.7, 'einheit': 'kg'} and paare[9]['ao'].get('toleranz') == 0.1
    th = json.loads((WURZEL / 'inhalte/themen/gleichungen.ungleichungen.json').read_text(encoding='utf-8'))['aufgaben']
    assert [i for i, a in enumerate(th) if a['l'] == 'umdrehen' and a['p'] == 'test'] == [61] and paare[2]['alt_idx'] == 61, 'BB4-03 ist die einzige Test-Aufgabe der Etappe'
    ks = [p['kennung'] for p in paare]
    assert len(set(ks)) == N and not set(ks) & B.fremde_kennungen(), 'Kennungen nicht eindeutig oder schon vergeben'
    texte = '\n'.join(f.read_text(encoding='utf-8') for f in (WURZEL / 'inhalte').rglob('*.json') if 'bestand-berichtigung-4' not in str(f))
    assert not [k for k in ks if re.search(rf'"{k}"', texte)], 'Kennung steht schon in inhalte/'
    plaetze = [(p['e'], p['nr']) for p in paare]
    aus, _ = R.eingespielt()
    ep, nur_r = B.fremde_plaetze()
    assert len(set(plaetze)) == N and not set(plaetze) & set(aus) and not set(plaetze) & ep and not {r for _, r in plaetze} & nur_r, 'Platz schon belegt'
    kn = (B.BB / 'kennnummern_lesen.sql').read_text(encoding='utf-8')
    assert kn == B.kennnummern_sql(paare), 'kennnummern_lesen.sql nicht auf dem Stand: python3 -I tools/bestand_berichtigung4_sql.py --kennnummern-sql --schreiben'
    assert B.nur_lesend(kn) and kn.count("'BB4-") == N
    if eingetragen:
        rc, out, err = py('tools/bestand_berichtigung4_sql.py', '--pakete', '--pruefen')
        assert rc == 0, 'Pakete nicht auf dem Stand: python3 -I tools/bestand_berichtigung4_sql.py --pakete\n' + err
    else:
        assert not [str(p) for p in PAKETE if p.exists()], 'Paket-Dateien dürfen erst mit Kennnummern entstehen'
        rc, out, err = py('tools/bestand_berichtigung4_sql.py', '--pakete')
        assert rc != 0 and 'Kennnummern fehlen' in (out + err) and not [p for p in PAKETE if p.exists()]
    for skript in ('tools/bestand_berichtigung1_sql.py', 'tools/bestand_berichtigung2_sql.py', 'tools/bestand_berichtigung3_sql.py'):
        rc, out, err = py(skript, '--pakete', '--pruefen')
        assert rc == 0, f'{skript}: Pakete verändert?\n' + err
    for t in (B.paket(paare, False), B.paket(paare, True)):
        assert not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I) and not re.search(r'^\s*\\', t, re.M)
        assert t.startswith('-- Bestands-Berichtigung 4 (') and "set_config('statement_timeout', '170s', true)" in t and 'erst VTEST-S einspielen' in t
        assert 'bb3' not in t.lower() and 'bb1' not in t.lower() and 'steht in schule.aufgabe_vtest' in t and 'VORRAT: Jede neue Aufgabe' in t
        for m in ('fd87f0545441a31dd83d309d8dc73867', 'fe77413f22a7575844100f0ff0b38d29', 'a0c9666e3ce1bb5bc8426a38c3192155'):
            assert f"is distinct from '{m}'" in t
    print(f'Teil 1: {N} Pflichtpaare ({", ".join(f"{g}: {n}" for g, n in GRUPPEN.items())}), {N_FB} Fehlbilder; Vorrat alt = neu (BB4-03 test); Erzeuger bricht ohne '
          f'Kennnummern ab; Kennungen {ks[0]} … {ks[-1]} frei, Plätze frei; kennnummern_lesen.sql auf dem Stand und nur lesend; Kennnummern '
          f'{"eingetragen, Pakete auf dem Stand" if eingetragen else "noch nicht eingetragen, keine Paket-Dateien"}; BB1–BB3 unberührt')
    return paare


def ein(paket):
    return f"do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;"


def aufbauen(pg, paare):
    """Nachbau wie im BB3-Test, dazu BB3 eingespielt und die 13 Vorgänger (inhalte/themen) über aufgaben_einfuegen."""
    p3 = B3.daten()
    T3.aufbauen(pg, p3)
    out = pg.paket((AUS / 'bestand_berichtigung3_einspielen.sql').read_text(encoding='utf-8'))
    assert 'BB3 eingespielt' in out and '"neu_eingefuegt": 60' in out, out[-800:]
    for i, p in enumerate(paare):
        d = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
        row = {f: d[f] for f in B1.FELDER if d.get(f) is not None}
        row['r'] = 72000 + i
        pg.sql(f"select schule.aufgaben_einfuegen({p['e']}, $j${json.dumps([row], ensure_ascii=False)}$j$::jsonb);")
        assert zahl(pg, f'select count(*) from schule.aufgabe where id = {T1.altid(p)} and freigegeben') == 1, p['bb']
    # ein Kind hat die alte Test-Aufgabe schon in der Übung gesehen: Versuch bleibt unberührt
    pg.sql(f"select schule.uebung_pruefen_wd(2, jsonb_build_object('aufgabe_id', {T1.altid(paare[0])}, 'client_id', 'bb4-t1', 'antwort', "
           "jsonb_build_object('index', '1'), 'anlauf', 2));")


def kennnummern_lesen(pg, vtest_03=False):
    out = pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + (B.BB / 'kennnummern_lesen.sql').read_text(encoding='utf-8'))
    ids = {}
    for z in out.strip().splitlines():
        bb, treffer, kid, frei, tipp, weg, fbs, vorrat, vt, eintrag = z.split('|')
        assert (treffer, frei, tipp, weg, fbs) == ('1', 't', 't', 't', 't'), z
        assert vorrat == POOL[bb] and vt == ('t' if vtest_03 and bb == 'BB4-03' else 'f'), z
        assert eintrag == f'"{bb}": {kid},', z
        ids[bb] = int(kid)
    assert len(ids) == N and len(set(ids.values())) == N
    return ids


TABELLEN = ('versuch', 'karte_stand', 'sterne', 'lerntag', 'lernender', 'einheit', 'thema', 'regel', 'aufgabe_vtest')
ERLAUBT = "select set_config('bb4.ohne_kennnummern', 'ja', true);\n"


def teil2(paare):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    po = B.daten(ohne_kennnummern=True, live_ids={})
    probe_o, einsp_o = B.paket(po, True), B.paket(po, False)
    pg = T.PG(b)
    try:
        aufbauen(pg, paare)
        ids = kennnummern_lesen(pg)
        pk = B.daten(live_ids=ids)
        assert B.mit_kennnummern(pk) and [p['kennung'] for p in pk] == [p['kennung'] for p in paare]
        probe, einsp = B.paket(pk, True), B.paket(pk, False)
        assert 'OHNE KENNNUMMERN' not in einsp and 'bb4.ohne_kennnummern' not in einsp and "if zw.live ? 'id' then" in einsp
        print(f'Kennnummern am Nachbau gelesen (kennnummern_lesen.sql): {N} × 1 Treffer, Tipp/Lösungsweg gleich, keine Fehlbilder, Vorrat wie erwartet, nicht in aufgabe_vtest')
        vor = {t: sig(pg, t) for t in TABELLEN}
        auf_vor = pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip()
        n_auf, n_fb = zahl(pg, 'select count(*) from schule.aufgabe'), zahl(pg, 'select count(*) from schule.aufgabe_fehlbild')

        def nichts_geaendert(was):
            assert (zahl(pg, 'select count(*) from schule.aufgabe'), zahl(pg, 'select count(*) from schule.aufgabe_fehlbild')) == (n_auf, n_fb), was
            assert pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip() == auf_vor, f'{was}: Aufgaben verändert'
            assert {t: sig(pg, t) for t in TABELLEN} == vor, f'{was}: Tabellen verändert'

        soll = (f'"neu_eingefuegt": {N}', f'"alte_gesperrt": {N}', f'"regeln_neu": {N_REGEL}', f'"fehlbilder_neu": {N_FB}', f'"einheiten_geaendert": {N_EINHEIT}',
                '"zurueckgestellt": []', f'"sollantworten_richtig": {N}', f'"fehlantworten_gueltig_und_falsch": {N_FB}', '"lernkarten_regeln_gleich": true',
                '"fingerabdruck_unberuehrter_zeilen_gleich": true', '"fehler": 0')
        out = pg.paket(probe_o, erwartet_fehler='PROBELAUF bestanden')
        for s in soll + ('"kennnummern_geprueft": false',):
            assert s in out, (s, out[:2500])
        m = re.search(r'"alte_ids": (\{[^}]*\})', out)
        assert m and {k: int(v) for k, v in json.loads(m.group(1)).items()} == ids, 'alte_ids des Probelaufs ≠ kennnummern_lesen.sql'
        pg.paket(einsp_o, erwartet_fehler='Paket OHNE Kennnummern gebaut')
        nichts_geaendert('ohne Kennnummern')
        out = pg.paket(probe, erwartet_fehler='PROBELAUF bestanden')
        for s in soll + ('"kennnummern_geprueft": true',):
            assert s in out, (s, out[:2500])
        nichts_geaendert('Probelauf')
        print(f'Probelauf ohne Kennnummern (alte_ids = kennnummern_lesen.sql, Einspielen verweigert) und mit Kennnummern bestanden: {N} neu / {N} gesperrt / '
              f'{N_FB} Fehlbilder / {N_EINHEIT} Einheiten, Lernkarten-Regeln und freigegebene Zahl je Vorrat gleich')
        # Negativfälle
        falsch = dict(ids); falsch['BB4-01'], falsch['BB4-02'] = ids['BB4-02'], ids['BB4-01']
        out = pg.paket(B.paket(B.daten(live_ids=falsch), False), erwartet_fehler='hat nicht den erwarteten Stand')
        assert 'BB4-01' in out and 'BB4-02' in out
        pg.sql(f"alter table schule.aufgabe disable trigger aufgabe_schutz;\nupdate schule.aufgabe set loesungsweg = loesungsweg || ' ' where id = {ids['BB4-09']};\n" + ein(einsp),
               erwartet_fehler='abweichend: Lösungsweg')
        vt = (f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test, schema) values "
              f"((select min(id) from schule.aufgabe a where not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id) and a.id not in ({', '.join(map(str, ids.values()))})), "
              f"'VT9Z-9998', {ids['BB4-03']}, false);\n")
        for paket_ in (einsp, probe):
            out = pg.sql(vt + ein(paket_), erwartet_fehler='steht in schule.aufgabe_vtest')
            assert 'BB4-03' in out
        nichts_geaendert('Negativfälle')
        # dieselbe Lage in kennnummern_lesen.sql sichtbar (Spalte in_aufgabe_vtest), danach zurück
        pg.sql(vt)
        assert kennnummern_lesen(pg, vtest_03=True) == ids
        pg.sql("delete from schule.aufgabe_vtest where kennung = 'VT9Z-9998';")
        nichts_geaendert('aufgabe_vtest zurück')
        print('Negativfälle: Kennnummern vertauscht, Lösungsweg geändert, Vorgänger der Test-Aufgabe (BB4-03) als ersetzt_test in aufgabe_vtest -> Abbruch, '
              'nichts geblieben; in_aufgabe_vtest zeigt den Fall schon beim Lesen der Kennnummern')
        # Einspielen
        test_vor = pg.sql("\\pset tuples_only on\nselect count(*) from schule.aufgabe where einheit_id = 27 and variante_gruppe = 'umdrehen' and pool = 'test' and freigegeben;").strip()
        assert test_vor == '1', test_vor
        out = pg.paket(einsp)
        assert 'BB4 eingespielt' in out and all(s in out for s in soll), out[-1500:]
        assert {t: sig(pg, t) for t in TABELLEN} == vor, 'Versuche/Karten/Sterne/Einheiten/aufgabe_vtest verändert'
        for p in pk:
            nid = f"(select id from schule.aufgabe where einheit_id = {p['e']} and reihenfolge = {p['nr']})"
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {nid} and freigegeben and pool = '{POOL[p['bb']]}' and stufe = {p['s']} "
                            f"and variante_gruppe = '{p['l']}' and frage = $j${json.dumps(p['nf'], ensure_ascii=False)}$j$::jsonb") == 1, p['bb']
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {ids[p['bb']]} and not freigegeben and pool = '{POOL[p['bb']]}'") == 1, p['bb']
            assert zahl(pg, f"select count(*) from schule.aufgabe_fehlbild where aufgabe_id = {nid}") == len(p['fb']), p['bb']
        nt = pg.sql("\\pset tuples_only on\nselect antworten::text from schule.aufgabe where einheit_id = 27 and variante_gruppe = 'umdrehen' and pool = 'test' and freigegeben;").strip()
        assert json.loads(nt) == pk[2]['na'], ('Test-Aufgabe der Etappe ist nicht die berichtigte', nt)
        lo = pg.sql(f"\\pset tuples_only on\nselect loesung::text from schule.aufgabe where einheit_id = 27 and reihenfolge = {pk[9]['nr']};").strip()
        assert json.loads(lo) == {'wert': 32.7, 'einheit': 'kg'}, lo
        out = pg.paket(einsp)
        assert '"neu_eingefuegt": 0' in out and f'"schon_berichtigt": {N}' in out, out[-1500:]
        out = pg.sql(ERLAUBT + ein(einsp_o))
        assert f'"schon_berichtigt": {N}' in out, out[-1500:]
        print(f'Einspielen: {N} neu im selben Vorrat, {N} gesperrt, {N_FB} Fehlbilder; Einheit 27/umdrehen/test: vorher und nachher genau eine freigegebene, '
              'nachher die berichtigte; BB4-10 ohne Toleranz; Versuche/Karten/Sterne/aufgabe_vtest byteidentisch; zweiter Lauf (mit und ohne Kennnummern): schon berichtigt')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    paare = teil1()
    teil2(paare)
    print('OK')


if __name__ == '__main__':
    main()
