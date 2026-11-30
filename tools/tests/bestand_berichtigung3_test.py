"""Test für Bestands-Berichtigung 3, Teil 1 (tools/bestand_berichtigung3_sql.py, tools/tests/aus/bestand_berichtigung3_*.sql).

Teil 1 (immer): vorschlag.json auf dem Stand (bauen.py --pruefen: Nachrechnung, R1/R2/H, Wörter, alter Text 1×), 60 Pflichtpaare (A 48, B 7, C 5);
  Erzeuger bricht ohne Kennnummern ab (ohne --ohne-kennnummern); Kennungen eindeutig und frei (Runden, BB1, BB2, vtest), Plätze eindeutig und frei
  (eingespielte Runden, BB1, BB2, alle „r“ der übrigen Pakete in tools/tests/aus); Pakete, abbildung.json, kennnummern_lesen.sql auf dem Stand;
  kennnummern_lesen.sql nur lesend; BB1-/BB2-Pakete unberührt.
Teil 2 (nur mit lokalem Postgres): NACHBAU im Live-Stand (NICHT die echte Datenbank): bestand_berichtigung1_test.aufbauen (mit NF-S), Fehlbild-Nachträge
  rb_nachtrag_r07/r08/r10/r11/r12, Vorgänger von BB2 und BB3 auf die live gelesenen Kennnummern umgestellt, BB2 eingespielt, danach Bestand der fünf
  Welle-1-Einheiten, VTEST-S (Endstand) und das Paket vtest_w1 eingespielt; ein Versuch eines Kindes an zwei alten Aufgaben.
  kennnummern_lesen.sql am Nachbau -> genau die 60 Kennnummern aus kennnummern.json (je 1 Treffer, Tipp/Lösungsweg/Fehlbilder gleich).
  Vorbedingung: reiner NF-S-Stand (eine der drei Funktionen ohne VTEST-S) -> Abbruch; Vorgänger in aufgabe_vtest (aufgabe_id oder ersetzt_test) -> Abbruch.
  Paket ohne Kennnummern: Probelauf rollt zurück und meldet dieselben alte_ids; Einspielen verweigert ohne bb3.ohne_kennnummern = 'ja'.
  Paket mit Kennnummern: Probelauf; Negativfälle (Kennnummer fehlt / gehört zu einer anderen Aufgabe, nur Frage / Tipp / Lösungsweg / altes Fehlbild /
  Platz geändert, altes Fehlbild zusätzlich, alter Platz doppelt belegt, Gegenprobe Stufe/Teilfähigkeit, Einheit nicht freigegeben, Zwischenstand,
  verfälschtes Paket, fehlende Zusatzdaten, Trigger) -> Abbruch, nichts geblieben, je für Einspielen und Probe; dieselben Inhaltsfälle auch für das Paket
  ohne Kennnummern; offener Verweis -> zurückgestellt und nachgeholt; Einspielen (60 neu, 60 gesperrt, 5 Regeln, 148 Fehlbilder; Versuche/Karten/Sterne
  byteidentisch); zweiter Lauf = „schon berichtigt“ (auch Paket ohne Kennnummern nach Paket mit und umgekehrt).
Aufruf: python3 -I tools/tests/bestand_berichtigung3_test.py   (endet mit OK; Teil 2 wird übersprungen, wenn kein Postgres da ist)
"""
import json
import re
import subprocess
import sys
import time
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import bestand_berichtigung3_sql as B  # noqa: E402
import bestand_berichtigung1_sql as B1  # noqa: E402
import bestand_berichtigung1_test as T1  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import regelbezug_sql as R  # noqa: E402
import bestand_berichtigung2_sql as B2S  # noqa: E402
import bestand_berichtigung2_test as T2  # noqa: E402
import vtest_w1_test as VW  # noqa: E402
import vtest_s_einspielen as VSE  # noqa: E402
import nf_einspielen as NF  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
N, N_FB, N_REGEL, N_EINHEIT = 60, 148, 5, 12
sig, zahl, altid = T1.sig, T1.zahl, T1.altid


def py(*args):
    p = subprocess.run([sys.executable, '-I', *args], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout, p.stderr


def teil1():
    rc, out, err = py('inhalte/mathe-profi/bestand-berichtigung-3/bauen.py', '--pruefen')
    assert rc == 0 and 'OK' in out, out + err
    rc, out, err = py('inhalte/mathe-profi/pruefen-aufgabentexte.py', 'bestand-berichtigung-3/vorschlag.json')
    assert rc == 0 and '0 auffällig' in out, out
    try:
        B.daten(live_ids={}); abbruch = False
    except SystemExit as e:
        abbruch = 'Kennnummern fehlen' in str(e)
    assert abbruch, 'Erzeuger muss ohne Kennnummern abbrechen'
    paare = B.daten()
    assert len(paare) == N and [p['bb'] for p in paare] == [f'BB3-{i:02d}' for i in range(1, N + 1)]
    assert [p['gruppe'] for p in paare].count('A') == 48 and [p['gruppe'] for p in paare].count('B') == 7 and [p['gruppe'] for p in paare].count('C') == 5
    kj = json.loads((B.BB / 'kennnummern.json').read_text(encoding='utf-8'))['kennnummern']
    assert B.mit_kennnummern(paare) and {p['bb']: p['live']['id'] for p in paare} == kj and len(set(kj.values())) == N
    assert set(B.vtest_s_soll()) == {'schule.test_starten_intern(bigint, jsonb)', 'schule.nachtest_auswahl(bigint, bigint, text, integer)', 'schule.nachtest_stand(bigint, bigint)'}
    assert {k: v[1] for k, v in B.vtest_s_soll().items()} == {'schule.test_starten_intern(bigint, jsonb)': 'fd87f0545441a31dd83d309d8dc73867',
            'schule.nachtest_auswahl(bigint, bigint, text, integer)': 'fe77413f22a7575844100f0ff0b38d29', 'schule.nachtest_stand(bigint, bigint)': 'a0c9666e3ce1bb5bc8426a38c3192155'}
    assert sum(1 for p in paare if p['regel']) == N_REGEL and sum(len(p['fb']) for p in paare) == N_FB and len({p['e'] for p in paare}) == N_EINHEIT
    assert all(p['soll_alt']['loesungsweg'] for p in paare) and [len(p['fb_alt']) for p in paare if p['alt_kennung']] == [3, 2, 2, 2, 3]
    ks = [p['kennung'] for p in paare]
    fremd = B.fremde_kennungen()
    assert len(set(ks)) == N and not set(ks) & fremd, 'Kennungen nicht eindeutig oder schon vergeben'
    texte = '\n'.join(f.read_text(encoding='utf-8') for f in (WURZEL / 'inhalte').rglob('*.json') if 'bestand-berichtigung-3' not in str(f))
    assert not [k for k in ks if re.search(rf'"{k}"', texte)], 'Kennung steht schon in inhalte/'
    plaetze = [(p['e'], p['nr']) for p in paare]
    aus, _ = R.eingespielt()
    ep, nur_r = B.fremde_plaetze()
    assert len(set(plaetze)) == N and not set(plaetze) & set(aus) and not set(plaetze) & ep and not {r for _, r in plaetze} & nur_r, 'Platz schon belegt'
    # ausdrücklich gegen die eingespielten Pakete BB2 und vtest_w1: keine Kennung und keine Platznummer kommt dort vor
    for n in ('bestand_berichtigung2_einspielen.sql', 'vtest_w1_einspielen.sql', 'vtest_w1_ueberschlag_einspielen.sql'):
        t = (AUS / n).read_text(encoding='utf-8')
        assert not [k for k in ks if k in t] and not {r for _, r in plaetze} & {int(x) for x in re.findall(r'"r": (\d+)', t)}, n
        assert not {r for _, r in plaetze} & {int(x) for x in re.findall(r'\(\d+, (\d{5})\)', t)}, n
    for p in paare:
        assert re.match(r'^[A-Z0-9]+-V\d{3}$', p['kennung']) and p['ao'] == p['row']['o'] and p['row']['s'] == p['s'] and p['row']['l'] == p['l'] and p['row']['p'] == p['pool']
        assert (p['nf'] != p['af'] or p['na'] != p['aa']), p['bb']
    rc, out, err = py('tools/bestand_berichtigung3_sql.py', '--pakete', '--pruefen')
    assert rc == 0, 'Pakete nicht auf dem Stand: python3 -I tools/bestand_berichtigung3_sql.py --pakete\n' + err
    for skript in ('tools/bestand_berichtigung1_sql.py', 'tools/bestand_berichtigung2_sql.py'):
        rc, out, err = py(skript, '--pakete', '--pruefen')
        assert rc == 0, f'{skript}: Pakete verändert?\n' + err
    einsp = (AUS / 'bestand_berichtigung3_einspielen.sql').read_text(encoding='utf-8')
    probe = (AUS / 'bestand_berichtigung3_probe.sql').read_text(encoding='utf-8')
    for t in (einsp, probe):
        assert not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I) and not re.search(r'^\s*\\', t, re.M)
        assert t.startswith('-- Bestands-Berichtigung 3, Teil 1') and "set_config('lock_timeout', '3s', true), set_config('statement_timeout', '170s', true)" in t and t.index('set_config') < t.index('do $bb3$')
        assert 'bb1' not in t.lower() and not re.search(r'\b(delete\s+from|drop\s+(table|function|trigger))\b', t, re.I) and 'OHNE KENNNUMMERN' not in t
        assert 'bb3.ohne_kennnummern' not in t and "if zw.live ? 'id' then" in t and 'erst VTEST-S einspielen' in t and 'erst NF-S einspielen' not in t
        for m in ('fd87f0545441a31dd83d309d8dc73867', 'fe77413f22a7575844100f0ff0b38d29', 'a0c9666e3ce1bb5bc8426a38c3192155'):
            assert f"is distinct from '{m}'" in t
        for m in B.vtest_s_soll().values():
            assert m[0] not in t, 'NF-S-Prüfsumme darf nicht mehr angenommen werden'
        assert t.count('from schule.aufgabe_vtest x)];') == 2 and 'steht in schule.aufgabe_vtest' in t
    assert "raise exception 'PROBELAUF bestanden, ALLES zurückgerollt" in probe and 'PROBELAUF' not in einsp.split('do $bb3$')[1]
    kn = (B.BB / 'kennnummern_lesen.sql').read_text(encoding='utf-8')
    rumpf = re.sub(r'\$bbj\$.*?\$bbj\$', "''", kn.split('\nwith p(')[1], flags=re.S)       # Aufgabendaten (JSON) ausgeblendet
    assert not re.search(r'\b(insert|update|delete|drop|truncate|alter|create|grant|do|set_config)\b', rumpf, re.I) and rumpf.count(';') == 1
    abb = json.loads((B.BB / 'abbildung.json').read_text(encoding='utf-8'))
    assert [a['kennung_neu'] for a in abb['aufgaben']] == ks and [a['vorgaenger_id_live'] for a in abb['aufgaben']] == [kj[p['bb']] for p in paare]
    print(f'Teil 1: {N} Pflichtpaare (A 48, B 7, C 5), {N_FB} Fehlbilder, {N_REGEL} Regeln; Erzeuger bricht ohne Kennnummern ab; Kennungen {ks[0]} … {ks[-1]} frei, '
          'Plätze frei (auch gegen BB2 und vtest_w1), 60 Kennnummern eingetragen, Vorbedingung VTEST-S (md5 wie live), Pakete/abbildung/kennnummern_lesen auf dem Stand, BB1/BB2 unberührt')
    return paare


def aufbauen(pg, paare):
    """Nachbau im Live-Stand: NF-S, BB2 eingespielt, danach VTEST-S (Endstand) und vtest_w1 eingespielt; Vorgänger auf die live gelesenen Kennnummern."""
    p2 = B2S.daten()
    T1.aufbauen(pg, p2 + paare)                                    # mit NF-S; Themen-Vorgänger von BB2 und BB3 über aufgaben_einfuegen
    for n in ('rb_nachtrag_r07.sql', 'rb_nachtrag_r08.sql', 'rb_nachtrag_r10.sql', 'rb_nachtrag_r11.sql', 'rb_nachtrag_r12.sql'):   # alte Fehlbilder wie live
        pg.paket((AUS / n).read_text(encoding='utf-8'))
    live = {**{p['bb']: T2.LIVE_IDS[p['bb']] for p in p2}, **{p['bb']: p['live']['id'] for p in paare}}
    ids = ', '.join(str(i) for i in live.values())
    assert zahl(pg, f'select count(*) from schule.aufgabe where id in ({ids})') == 0, 'Kennnummer im Nachbau schon belegt'
    satz = ('alter table schule.aufgabe disable trigger aufgabe_schutz;\nalter table schule.aufgabe_fehlbild drop constraint if exists aufgabe_fehlbild_aufgabe_id_fkey;\n'
            'alter table schule.aufgabe_fehlbild disable trigger aufgabe_fehlbild_schutz;\n'
            'alter table schule.aufgabe_regel drop constraint if exists aufgabe_regel_aufgabe_id_fkey;\nalter table schule.aufgabe_regel disable trigger aufgabe_regel_schutz;\n')
    themen = 0
    for p in p2 + paare:
        assert zahl(pg, f'select count(*) from schule.aufgabe where id = {altid(p)}') == 1, p['bb']
        assert zahl(pg, f'select count(*) from schule.aufgabe_fehlbild where aufgabe_id = {altid(p)}') == len(p['fb_alt']), p['bb']
        if p['alt_kennung'] and p['row'].get('t'):        # Runden-Aufgaben kamen live über aufgaben_einfuegen (Teilfähigkeit = t); der Nachbau lädt sie ohne
            satz += f"update schule.aufgabe set teilfaehigkeit = {B1.q(p['row']['t'])} where id = {altid(p)};\n"
        if not p['alt_kennung']:                          # Themen-Vorgänger: eigener Platz, frei vom Bestand der Welle-1-Einheiten (r = 1 … n)
            themen += 1
            satz += f"update schule.aufgabe set reihenfolge = {70000 + themen} where id = {altid(p)};\n"
        satz += (f"update schule.aufgabe_fehlbild set aufgabe_id = {live[p['bb']]} where aufgabe_id = {altid(p)};\n"
                 f"update schule.aufgabe_regel set aufgabe_id = {live[p['bb']]} where aufgabe_id = {altid(p)};\n"
                 f"update schule.aufgabe set id = {live[p['bb']]} where id = {altid(p)};\n")
    satz += ("alter table schule.aufgabe_fehlbild enable trigger aufgabe_fehlbild_schutz;\nalter table schule.aufgabe enable trigger aufgabe_schutz;\n"
             "alter table schule.aufgabe_fehlbild add constraint aufgabe_fehlbild_aufgabe_id_fkey foreign key (aufgabe_id) references schule.aufgabe(id);\n"
             "alter table schule.aufgabe_regel enable trigger aufgabe_regel_schutz;\n"
             "alter table schule.aufgabe_regel add constraint aufgabe_regel_aufgabe_id_fkey foreign key (aufgabe_id) references schule.aufgabe(id);\n"
             "select setval(pg_get_serial_sequence('schule.aufgabe', 'id'), (select max(id) from schule.aufgabe));\n")
    pg.sql(satz)
    out = pg.paket((AUS / 'bestand_berichtigung2_einspielen.sql').read_text(encoding='utf-8'))
    assert 'BB2 eingespielt' in out and '"neu_eingefuegt": 5' in out, out[-800:]
    VW.bestand(pg)                                                 # Bestand der fünf Welle-1-Einheiten (Vorgänger von vtest_w1)
    pg.sql(VSE.kern_sql())                                         # VTEST-S (Endstand: Tabelle, Hilfen, fünf Funktionen)
    for n in ('vtest_w1_einspielen.sql', 'vtest_w1_ueberschlag_einspielen.sql'):
        out = pg.paket((AUS / n).read_text(encoding='utf-8'))
        assert 'eingespielt' in out or 'zugeordnet' in out, (n, out[-600:])
    assert zahl(pg, 'select count(*) from schule.aufgabe_vtest') == 125
    for sig, m in B.vtest_s_soll().items():
        assert pg.sql(f"\\pset tuples_only on\nselect md5(prosrc) from pg_proc where oid = to_regprocedure('{sig}');").strip() == m[1], sig
    for p in paare:
        assert zahl(pg, f"select count(*) from schule.aufgabe where id = {p['live']['id']} and freigegeben") == 1, p['bb']
    # ein Kind hat zwei alte Aufgaben schon beantwortet (Themen- und Runden-Aufgabe)
    for p, cid in ((paare[3], 'bb3-t1'), (paare[56], 'bb3-t2')):
        pg.sql(f"select schule.uebung_pruefen_wd(2, jsonb_build_object('aufgabe_id', {p['live']['id']}, 'client_id', '{cid}', 'antwort', "
               f"jsonb_build_object('{'wert' if p['y'] == 'zahl' else 'index'}', {"'1'" if p['y'] == 'zahl' else '2'}), 'anlauf', 2));")
    assert zahl(pg, 'select count(*) from schule.versuch') == 2


def kennnummern_lesen(pg):
    out = pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + (B.BB / 'kennnummern_lesen.sql').read_text(encoding='utf-8'))
    ids = {}
    for z in out.strip().splitlines():
        bb, treffer, kid, frei, tipp, weg, fbs, eintrag = z.split('|')
        assert (treffer, frei, tipp, weg, fbs) == ('1', 't', 't', 't', 't'), z
        assert eintrag == f'"{bb}": {kid},', z
        ids[bb] = int(kid)
    assert len(ids) == N and len(set(ids.values())) == N
    return ids


def ein(paket):
    return f"do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;"


TABELLEN = ('versuch', 'karte_stand', 'sterne', 'lerntag', 'lernender', 'einheit', 'thema', 'regel', 'aufgabe_vtest')
ERLAUBT = "select set_config('bb3.ohne_kennnummern', 'ja', true);\n"


def teil2(paare):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    probe_f = (AUS / 'bestand_berichtigung3_probe.sql').read_text(encoding='utf-8')
    einsp_f = (AUS / 'bestand_berichtigung3_einspielen.sql').read_text(encoding='utf-8')
    po = B.daten(ohne_kennnummern=True, live_ids={})                 # Paket ohne Kennnummern (nur noch im Speicher)
    probe_o, einsp_o = B.paket(po, True), B.paket(po, False)
    pg = T.PG(b)
    try:
        aufbauen(pg, paare)
        ids = kennnummern_lesen(pg)
        assert ids == {p['bb']: p['live']['id'] for p in paare}, 'kennnummern_lesen.sql liefert am Nachbau nicht die eingetragenen Kennnummern'
        pk = B.daten(live_ids=ids)
        assert B.mit_kennnummern(pk) and [p['kennung'] for p in pk] == [p['kennung'] for p in paare]
        probe, einsp = B.paket(pk, True), B.paket(pk, False)
        assert (probe, einsp) == (probe_f, einsp_f), 'Paket-Dateien ≠ Neubau mit den eingetragenen Kennnummern'
        assert 'OHNE KENNNUMMERN' not in einsp and 'bb3.ohne_kennnummern' not in einsp and "if zw.live ? 'id' then" in einsp
        print(f'Kennnummern am Nachbau gelesen (kennnummern_lesen.sql): {N} × 1 Treffer, Tipp/Lösungsweg/Fehlbilder gleich; Pakete mit Kennnummern gebaut')
        vor = {t: sig(pg, t) for t in TABELLEN}
        auf_vor = pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip()
        n_auf, n_reg, n_fb = (zahl(pg, f'select count(*) from schule.{t}') for t in ('aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild'))

        def nichts_geaendert(was):
            assert (zahl(pg, 'select count(*) from schule.aufgabe'), zahl(pg, 'select count(*) from schule.aufgabe_regel'),
                    zahl(pg, 'select count(*) from schule.aufgabe_fehlbild')) == (n_auf, n_reg, n_fb), was
            assert pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip() == auf_vor, f'{was}: Aufgaben verändert'
            assert {t: sig(pg, t) for t in TABELLEN} == vor, f'{was}: Tabellen verändert'

        soll = (f'"neu_eingefuegt": {N}', f'"alte_gesperrt": {N}', f'"regeln_neu": {N_REGEL}', f'"fehlbilder_neu": {N_FB}', f'"einheiten_geaendert": {N_EINHEIT}',
                '"zurueckgestellt": []', f'"sollantworten_richtig": {N}', f'"fehlantworten_gueltig_und_falsch": {N_FB}', '"lernkarten_regeln_gleich": true',
                '"fingerabdruck_unberuehrter_zeilen_gleich": true', '"fehler": 0')
        # --- Paket OHNE Kennnummern (die Dateien): Probelauf meldet die erkannten Vorgänger, Einspielen verweigert
        out = pg.paket(probe_o, erwartet_fehler='PROBELAUF bestanden')
        for s in soll + ('"kennnummern_geprueft": false',):
            assert s in out, (s, out[-2500:])
        m = re.search(r'"alte_ids": (\{[^}]*\})', out)
        assert m and {k: int(v) for k, v in json.loads(m.group(1)).items()} == ids, 'alte_ids des Probelaufs ≠ kennnummern_lesen.sql'
        nichts_geaendert('Probelauf ohne Kennnummern')
        pg.paket(einsp_o, erwartet_fehler='Paket OHNE Kennnummern gebaut')
        nichts_geaendert('Einspielen ohne Kennnummern verweigert')
        print(f'Paket ohne Kennnummern: Probelauf bestanden ({N} neu / {N} gesperrt / {N_REGEL} Regeln / {N_FB} Fehlbilder / {N_EINHEIT} Einheiten), alte_ids = '
              'kennnummern_lesen.sql; Einspielen ohne bb3.ohne_kennnummern verweigert')

        # --- Paket MIT Kennnummern: Probelauf
        out = pg.paket(probe, erwartet_fehler='PROBELAUF bestanden')
        for s in soll + ('"kennnummern_geprueft": true',):
            assert s in out, (s, out[-2500:])
        nichts_geaendert('Probelauf')
        pg.sql(probe, erwartet_fehler='PROBELAUF bestanden')
        nichts_geaendert('Probelauf direkt')
        print('Paket mit Kennnummern: Probelauf bestanden, zurückgerollt')

        # --- Negativfälle (jeweils EINE Transaktion mit der Änderung; Abbruch rollt sie mit zurück)
        aus = 'alter table schule.aufgabe disable trigger aufgabe_schutz;\n'
        fbs = 'alter table schule.aufgabe_fehlbild disable trigger aufgabe_fehlbild_schutz;\n'
        p01, p14, p46, p56, p59, p60 = (pk[i] for i in (0, 13, 45, 55, 58, 59))
        i01, i14, i46, i56, i59, i60 = (ids[p['bb']] for p in (p01, p14, p46, p56, p59, p60))
        # Kennnummer gehört zu einer anderen Aufgabe / fehlt
        falsch = dict(ids); falsch['BB3-01'] = ids['BB3-02']
        try:
            B.daten(live_ids=falsch); erkannt = False
        except AssertionError as e:
            erkannt = 'Kennnummer doppelt' in str(e)
        assert erkannt, 'doppelte Kennnummer nicht erkannt'
        falsch = dict(ids); falsch['BB3-01'], falsch['BB3-02'] = ids['BB3-02'], ids['BB3-01']
        pf = B.daten(live_ids=falsch)
        for paket_ in (B.paket(pf, False), B.paket(pf, True)):
            out = pg.paket(paket_, erwartet_fehler='hat nicht den erwarteten Stand')
            assert 'BB3-01' in out and 'BB3-02' in out and 'Frage' in out
        falsch = dict(ids); falsch['BB3-60'] = 999001
        out = pg.paket(B.paket(B.daten(live_ids=falsch), False), erwartet_fehler='Kennnummer 999001 (K9B-V079) nicht vorhanden')
        nichts_geaendert('Kennnummer falsch')
        faelle = (
            ('Themen-Aufgabe: nur Fragetext', aus + f"update schule.aufgabe set frage = jsonb_set(frage, '{{text}}', '\"Anders.\"') where id = {i01};\n",
             'abweichend: Frage', 'weder alte noch neue Aufgabe'),
            ('Themen-Aufgabe: nur Tipp', aus + f"update schule.aufgabe set tipp = coalesce(tipp, '') || ' ' where id = {i14};\n", 'abweichend: Tipp', 'abweichend: Tipp'),
            ('Themen-Aufgabe: nur Lösungsweg', aus + f"update schule.aufgabe set loesungsweg = loesungsweg || ' ' where id = {i46};\n", 'abweichend: Lösungsweg', 'abweichend: Lösungsweg'),
            ('Themen-Aufgabe: ein altes Fehlbild zu viel', f"insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung) values ({i01}, 1, 'zahl', null, '99', 'x');\n",
             'abweichend: alte Fehlbilder', 'abweichend: alte Fehlbilder'),
            ('Runden-Aufgabe: nur ein altes Fehlbild', fbs + f"update schule.aufgabe_fehlbild set beschreibung = beschreibung || ' ' where aufgabe_id = {i56} and nr = (select min(nr) from schule.aufgabe_fehlbild where aufgabe_id = {i56});\n",
             'abweichend: alte Fehlbilder', 'abweichend: alte Fehlbilder'),
            ('Runden-Aufgabe: nur Platz', aus + f"update schule.aufgabe set reihenfolge = reihenfolge + 1 where id = {i59};\n", 'abweichend: Platz', 'weder alte noch neue Aufgabe'),
            ('Runden-Aufgabe: alter Platz doppelt belegt', f"select schule.aufgaben_einfuegen({p60['e']}, $j$[{{\"l\": \"sektor\", \"p\": \"uebung\", \"s\": 1, \"y\": \"zahl\", \"f\": {{\"text\": \"Fremd\"}}, \"o\": {{\"wert\": 1}}, \"r\": {p60['ar']}}}]$j$::jsonb);\n",
             'alter Platz doppelt belegt', 'alter Platz doppelt belegt'),
            ('Themen-Aufgabe: alter Platz doppelt belegt', f"select schule.aufgaben_einfuegen({p14['e']}, $j$[{{\"l\": \"scheinloesung\", \"p\": \"uebung\", \"s\": 1, \"y\": \"zahl\", \"f\": {{\"text\": \"Fremd\"}}, \"o\": {{\"wert\": 1}}, \"r\": "
             + str(zahl(pg, f'select reihenfolge from schule.aufgabe where id = {i14}')) + "}]$j$::jsonb);\n", 'alter Platz doppelt belegt', 'alter Platz doppelt belegt'),
            ('Gegenprobe Stufe', aus + f"update schule.aufgabe set stufe = 3 where id = {i01};\n", 'weicht aber von der Gegenprobe ab', 'weicht aber von der Gegenprobe ab'),
            ('Gegenprobe Teilfähigkeit', aus + f"update schule.aufgabe set teilfaehigkeit = 'anders' where id = {i46};\n", 'weicht aber von der Gegenprobe ab', 'weicht aber von der Gegenprobe ab'),
        )
        for was, satz, erw_mit, erw_ohne in faelle:
            for paket_, erw, vorsatz in ((einsp, erw_mit, ''), (probe, erw_mit, ''), (einsp_o, erw_ohne, ERLAUBT), (probe_o, erw_ohne, '')):
                out = pg.sql(vorsatz + satz + ein(paket_), erwartet_fehler=erw)
                assert 'BB3 ABBRUCH' in out, was
            nichts_geaendert(was)
        pg.sql("update schule.einheit set status = 'geprueft' where id = 44;\n" + ein(einsp), erwartet_fehler='Einheit 44 ist nicht freigegeben')
        pg.sql(f"select schule.aufgaben_einfuegen({p59['e']}, $j${json.dumps([p59['row']], ensure_ascii=False)}$j$::jsonb);\n" + ein(einsp), erwartet_fehler='beide gültig')
        schlecht = einsp.replace('"wert": "-5"', '"wert": "5"', 1)          # BB3-01: Fehlbild gleich der Lösung
        assert schlecht != einsp
        pg.paket(schlecht, erwartet_fehler='BB3 ABBRUCH')
        i = einsp.index("    ('BB3-60', $bbj$")
        schlecht = einsp[:i].rstrip(',\n') + '\n' + einsp[einsp.index('\n', i) + 1:]
        assert schlecht.count("('BB3-60', $bbj$") == 0
        pg.paket(schlecht, erwartet_fehler='Zusatzdaten (Kennnummer/erwarteter Stand) passen nicht')
        pg.sql("create function schule.t_a() returns trigger language plpgsql as $$ begin insert into schule.sterne (lernender_id, menge, grund, bezug) values (1, 1, 'x', 'y'); return new; end $$;\n"
               "create trigger t_a after update of status on schule.einheit for each row execute function schule.t_a();\n" + ein(einsp), erwartet_fehler='schreibt oder meldet')
        nichts_geaendert('Einheit/Zwischenstand/verfälschtes Paket/Trigger')
        # Vorbedingung: reiner NF-S-Stand (je eine der drei Funktionen zurück auf NF-S) und fehlende aufgabe_vtest -> Abbruch
        for sig_, kopf, rueck, _, _n in VSE.GEAENDERT:
            alt_t = {'schule.test_starten_intern(bigint, jsonb)': NF.tsi_neu, 'schule.nachtest_auswahl(bigint, bigint, text, integer)': NF.auswahl_neu,
                     'schule.nachtest_stand(bigint, bigint)': NF.stand_neu}.get(sig_)
            if alt_t is None: continue
            for paket_ in (einsp, probe):
                pg.sql('set check_function_bodies = off;\n' + VSE.create(kopf, rueck, alt_t()) + ';\n' + ein(paket_), erwartet_fehler='erst VTEST-S einspielen')
        pg.sql('alter table schule.aufgabe_vtest rename to aufgabe_vtest_weg;\n' + ein(einsp), erwartet_fehler='erst VTEST-S einspielen')
        # Vorgänger in aufgabe_vtest (als ersetzte Test-Aufgabe bzw. als gekennzeichnete Aufgabe) -> Abbruch mit klarer Meldung
        fremd = zahl(pg, 'select min(id) from schule.aufgabe a where not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id) and a.id not in (' + ', '.join(map(str, ids.values())) + ')')
        for satz in (f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test, schema) values ({fremd}, 'VT9Z-9999', {i01}, false);\n",
                     f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test, schema) values ({i56}, 'VT9Z-9999', null, false);\n"):
            for paket_ in (einsp, probe, einsp_o):
                out = pg.sql((ERLAUBT if paket_ is einsp_o else '') + satz + ein(paket_), erwartet_fehler='steht in schule.aufgabe_vtest')
                assert 'BB3 ABBRUCH' in out
        nichts_geaendert('Vorbedingung VTEST-S / aufgabe_vtest')
        print('Vorbedingung: reiner NF-S-Stand (je Funktion) und fehlende aufgabe_vtest -> Abbruch; Vorgänger in aufgabe_vtest (ersetzt_test, aufgabe_id) -> Abbruch')
        print('Negativfälle: Kennnummer vertauscht / fehlt, nur Frage / Tipp / Lösungsweg / altes Fehlbild (zusätzlich, geändert) / Platz, alter Platz doppelt belegt '
              '(Themen- und Runden-Aufgabe), Gegenprobe Stufe/Teilfähigkeit (je Paket mit und ohne Kennnummern, Einspielen und Probe), Einheit nicht freigegeben, '
              'Zwischenstand, verfälschtes Paket, fehlende Zusatzdaten, Trigger -> Abbruch, nichts geblieben')

        # --- Offener Verweis (Mischkarte) -> ALLE ODER KEINS (Urteil 1264): Abbruch mit Paar und Verweis, nichts geschrieben; nach dem Einlösen alle 60
        pg.sql(f"insert into schule.misch_ausgabe (lernender_id, aufgabe_id) values (2, {i14});")
        for paket_ in (einsp, probe):
            out = pg.paket(paket_, erwartet_fehler='offener Verweis')
            assert 'BB3 ABBRUCH' in out and 'BB3-14' in out and 'offene Mischkarte' in out and f'alle {N} Paare oder keins' in out, out[:800]
        nichts_geaendert('offener Verweis')
        pg.sql("update schule.misch_ausgabe set eingeloest_am = now();")
        out = pg.paket(einsp)
        assert 'BB3 eingespielt' in out and f'"neu_eingefuegt": {N}' in out and '"zurueckgestellt": []' in out, out[-1500:]
        out = pg.paket(einsp)
        assert '"neu_eingefuegt": 0' in out and f'"schon_berichtigt": {N}' in out, out[-1500:]
        print(f'Offener Verweis: ganzer Lauf abgebrochen (Einspielen und Probe, Meldung nennt BB3-14 und die Mischkarte), nichts geschrieben; nach Einlösen {N} berichtigt, zweiter Lauf ohne Änderung')

        # --- Frischer Nachbau: Einspielen in einem Zug, Versuche/Karten/Sterne byteidentisch, zweiter Lauf (mit und ohne Kennnummern)
        pg.ende()
        pg = T.PG(b)
        aufbauen(pg, paare)
        assert kennnummern_lesen(pg) == ids, 'Nachbau vergibt andere Kennnummern'
        vor = {t: sig(pg, t) for t in TABELLEN + ('aufgabe_vtest',)}
        n_frei = zahl(pg, 'select count(*) from schule.aufgabe where freigegeben')
        n_gesperrt_vor = zahl(pg, 'select count(*) from schule.aufgabe where not freigegeben')
        assert n_gesperrt_vor == 5, 'BB2 nicht im Nachbau'
        n_reg, n_fb = zahl(pg, 'select count(*) from schule.aufgabe_regel'), zahl(pg, 'select count(*) from schule.aufgabe_fehlbild')
        t0 = time.time()
        out = pg.paket(einsp)
        dauer = time.time() - t0
        assert dauer < 170, f'Einspielen dauerte {dauer:.0f} s (statement_timeout 170 s)'
        assert 'BB3 eingespielt' in out and f'"neu_eingefuegt": {N}' in out and f'"alte_gesperrt": {N}' in out and '"schon_berichtigt": 0' in out and '"zurueckgestellt": []' in out, out[-1500:]
        assert zahl(pg, 'select count(*) from schule.aufgabe where freigegeben') == n_frei
        assert zahl(pg, 'select count(*) from schule.aufgabe where not freigegeben') == n_gesperrt_vor + N
        assert zahl(pg, 'select count(*) from schule.aufgabe_regel') == n_reg + N_REGEL and zahl(pg, 'select count(*) from schule.aufgabe_fehlbild') == n_fb + N_FB
        assert {t: sig(pg, t) for t in TABELLEN + ('aufgabe_vtest',)} == vor, 'Versuche/Karten/Sterne/Einheiten nach dem Einspielen verändert'
        assert '"aufgabe_vtest"' not in out.split('schreibzeilen_je_tabelle')[1][:400]
        assert zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0
        for p in pk:
            nid = f"(select id from schule.aufgabe where einheit_id = {p['e']} and reihenfolge = {p['nr']})"
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {nid} and freigegeben and stufe = {p['s']} and variante_gruppe = '{p['l']}' and pool = '{p['pool']}'"
                        f" and tipp is not null and loesungsweg is not null") == 1, p['bb']
            assert zahl(pg, f"select count(*) from schule.aufgabe_fehlbild where aufgabe_id = {nid}") == len(p['fb']), p['bb']
            assert zahl(pg, f"select count(*) from schule.aufgabe_regel where aufgabe_id = {nid}") == (1 if p['regel'] else 0), p['bb']
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {ids[p['bb']]} and not freigegeben") == 1, p['bb']
        assert zahl(pg, 'select count(*) from schule.versuch') == 2
        nach = {t: sig(pg, t) for t in ('aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild', 'einheit')}
        for paket_, vorsatz, erw in ((einsp, '', None), (einsp_o, ERLAUBT, None), (probe, '', 'PROBELAUF bestanden'), (probe_o, '', 'PROBELAUF bestanden')):
            out = pg.sql(vorsatz + ein(paket_), erwartet_fehler=erw)
            assert '"neu_eingefuegt": 0' in out and '"alte_gesperrt": 0' in out and f'"schon_berichtigt": {N}' in out, out[-1500:]
        assert {t: sig(pg, t) for t in nach} == nach, 'zweiter Lauf hat etwas verändert'
        print(f'Dauer Einspielen am Nachbau: {dauer:.1f} s (statement_timeout 170 s)')
        print(f'Einspielen: {N} neu, {N} gesperrt, {N_REGEL} Regeln, {N_FB} Fehlbilder; Versuche/Karten/Sterne byteidentisch; zweiter Lauf (mit und ohne Kennnummern, '
              f'Einspielen und Probe): {N} schon berichtigt, nichts verändert')

        # --- Frischer Nachbau: Paket ohne Kennnummern mit ausdrücklicher Erlaubnis einspielen, danach Paket mit Kennnummern = schon berichtigt
        pg.ende()
        pg = T.PG(b)
        aufbauen(pg, paare)
        out = pg.sql(ERLAUBT + ein(einsp_o))
        assert 'BB3 eingespielt' in out and f'"neu_eingefuegt": {N}' in out and '"kennnummern_geprueft": false' in out, out[-1500:]
        out = pg.paket(einsp)
        assert f'"schon_berichtigt": {N}' in out and '"kennnummern_geprueft": true' in out, out[-1500:]
        print('Paket ohne Kennnummern (mit Erlaubnis, nur Nachbau) eingespielt; danach Paket mit Kennnummern: schon berichtigt')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    paare = teil1()
    teil2(paare)
    print('OK')


if __name__ == '__main__':
    main()
