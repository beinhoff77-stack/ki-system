"""Test für Bestands-Berichtigung 8 (tools/bestand_berichtigung8_sql.py, inhalte/mathe-profi/bestand-berichtigung-8/).

Teil 1 (immer): bauen.py --pruefen (darin die neue Prüfregel als FEHLER), gegenrechnung.py 0 Abweichungen, pruefen-aufgabentexte 0 auffällig,
  tools/inhalt_pruefen.py --verrat --streng auf vorschlag.json 0 Befunde; 123 Paare (Teil a 91, Teil b 32), 1 ausgesetzt; Stellen der richtigen Option
  gleich verteilt; Kennungen frei (neue Präfixe nirgends sonst), Plätze frei; Lese-Abfragen und Pakete auf dem Stand; Erzeuger bricht ohne Kennnummern ab
  (außer --ohne-kennnummern) und für Teil b ohne Einheiten; BB1–BB6 unberührt.
Teil 2 (nur mit lokalem Postgres): NACHBAU (NICHT die echte Datenbank) wie im BB6-Test (BB3 eingespielt), 20 Einheiten für Teil b, alle 123 Vorgänger über
  aufgaben_einfuegen. Lese-Abfragen: 123 × treffer_frei 1, Einheit richtig. Dann die GESCHRIEBENEN Dateien von Teil a: Probelauf (ohne Kennnummern) bestanden,
  alte_ids = gelesene Kennnummern, nichts geändert; Einspielen ohne Freigabe verweigert. Negativfälle (Tipp geändert, Vorgänger in aufgabe_vtest) -> Abbruch.
  Mit den gelesenen Kennnummern (wie nach Stufe 2): Einspielen Teil a und Teil b (Einheiten aus der Lese-Abfrage), Antwortprobe im Paket (Soll richtig, jede
  falsche Option gültig und falsch, Fehlbild erkannt), Vorrat je Etappe gleich, zweiter Lauf = schon berichtigt.
Aufruf: python3 -I tools/tests/bestand_berichtigung8_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import bestand_berichtigung8_sql as B  # noqa: E402
import bestand_berichtigung3_sql as B3  # noqa: E402
import bestand_berichtigung1_sql as B1  # noqa: E402
import bestand_berichtigung1_test as T1  # noqa: E402
import bestand_berichtigung3_test as T3  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import regelbezug_sql as R  # noqa: E402

AUS = B.AUS
N_A, N_B = 91, 32
sig, zahl = T1.sig, T1.zahl
EINHEITEN_B = {}           # im Nachbau: Einheit-ids für die Themen von Teil b (ab 801)


def py(*args):
    p = subprocess.run([sys.executable, '-I', *args], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout, p.stderr


def teil1():
    for skript, arg, soll in (('inhalte/mathe-profi/bestand-berichtigung-8/bauen.py', ['--pruefen'], 'OK'),
                              ('inhalte/mathe-profi/bestand-berichtigung-8/gegenrechnung.py', [], ', 0 Abweichungen'),
                              ('inhalte/mathe-profi/pruefen-aufgabentexte.py', ['bestand-berichtigung-8/vorschlag.json'], '0 auffällig'),
                              ('tools/inhalt_pruefen.py', ['--verrat', '--streng', 'inhalte/mathe-profi/bestand-berichtigung-8/vorschlag.json'], ', 0 mit Befund')):
        rc, out, err = py(skript, *arg)
        assert rc == 0 and soll in out, (skript, out[-1500:] + err)
    vj = json.loads((B.BB / 'vorschlag.json').read_text(encoding='utf-8'))
    assert Counter(v['teil'] for v in vj['aufgaben']) == {'a': N_A, 'b': N_B} and len(vj['ausgesetzt']) == 1
    st = Counter(v['aufgabe']['o']['index'] for v in vj['aufgaben'])
    assert max(st.values()) - min(st.values()) <= 1 and len(st) == 4, st
    try:
        B.daten('a'); abbruch = False
    except SystemExit as e:
        abbruch = 'Kennnummern fehlen' in str(e)
    assert abbruch, 'Erzeuger muss ohne Kennnummern abbrechen'
    try:
        B.daten('b', ohne_kennnummern=True); abbruch = False
    except SystemExit as e:
        abbruch = 'Einheit-id fehlt' in str(e)
    assert abbruch, 'Teil b muss ohne Einheiten abbrechen'
    pa = B.daten('a', ohne_kennnummern=True)
    for i, th in enumerate(B.einheiten_fehlen('b')): EINHEITEN_B[th] = 801 + i
    B.EINHEITEN_TEST.update(EINHEITEN_B)
    pb = B.daten('b', ohne_kennnummern=True)
    alle = pa + pb
    ks = [p['kennung'] for p in alle]
    fremd = B.fremde_kennungen()
    assert len(set(ks)) == len(alle) and not set(ks) & fremd
    assert not {k.split('-V')[0] for k in fremd} & set(B.NEUE_PRAEFIXE), 'neues Präfix ist schon vergeben'
    plaetze = [(p['e'], p['nr']) for p in alle]
    aus, _ = R.eingespielt()
    ep, nur_r = B.fremde_plaetze()
    assert len(set(plaetze)) == len(alle) and not set(plaetze) & set(aus) and not set(plaetze) & ep and not {r for _, r in plaetze} & nur_r, 'Platz belegt'
    for p in alle:
        alt = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
        assert (alt['p'], alt['s'], alt['g'], alt['y'], alt['l'], alt.get('t')) == (p['row']['p'], p['row']['s'], p['row']['g'], p['row']['y'], p['row']['l'], p['row'].get('t'))
        assert len(p['fb']) == 3, p['bb']
    for args in (('--kennnummern-sql', '--pruefen'), ('--teil', 'a', '--pakete', '--pruefen', '--ohne-kennnummern')):
        rc, out, err = py('tools/bestand_berichtigung8_sql.py', *args)
        assert rc == 0, (args, err)
    for skript in ('tools/bestand_berichtigung1_sql.py', 'tools/bestand_berichtigung2_sql.py', 'tools/bestand_berichtigung3_sql.py',
                   'tools/bestand_berichtigung4_sql.py', 'tools/bestand_berichtigung5_sql.py', 'tools/bestand_berichtigung6_sql.py'):
        rc, out, err = py(skript, '--pakete', '--pruefen')
        assert rc == 0, f'{skript}: Pakete verändert?\n' + err
    probe = (AUS / 'bestand_berichtigung8a_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'bestand_berichtigung8a_einspielen.sql').read_text(encoding='utf-8')
    assert probe == B.paket(pa, 'a', True) and einsp == B.paket(pa, 'a', False)
    assert probe.count('$bb8a$') == 2 and "set_config('bb8a.ohne_kennnummern'" not in probe and "current_setting('bb8a.ohne_kennnummern', true)" in einsp
    assert "raise exception 'PROBELAUF bestanden" in probe and 'steht in schule.aufgabe_vtest' in einsp
    print(f'Teil 1: {len(alle)} Paare (a {len(pa)}, b {len(pb)}), Fehlbilder {sum(len(p["fb"]) for p in alle)}, Regeln {sum(1 for p in alle if p["regel"])}; '
          f'Kennungen {ks[0]} … frei, neue Präfixe frei, Plätze frei; Stellen {dict(sorted(st.items()))}; Prüfregel streng 0; Lese-Abfragen und Pakete auf dem Stand; '
          'BB1–BB6 unberührt')
    return pa, pb


ERLAUBT = "select set_config('bb8a.ohne_kennnummern', 'ja', true);\n"
TABELLEN = ('versuch', 'karte_stand', 'sterne', 'lerntag', 'lernender', 'einheit', 'thema', 'regel', 'aufgabe_vtest')


def ein(paket):
    return f"do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;"


def aufbauen(pg, alle):
    p3 = B3.daten()
    T3.aufbauen(pg, p3)
    out = pg.paket((WURZEL / 'tools/tests/aus/bestand_berichtigung3_einspielen.sql').read_text(encoding='utf-8'))
    assert 'BB3 eingespielt' in out, out[-800:]
    for th, e in EINHEITEN_B.items():
        assert zahl(pg, f'select count(*) from schule.einheit where id = {e}') == 0, (th, e)
    fehlend = sorted({(p['e'], p['einheit_thema'] if 'einheit_thema' in p else p['thema']) for p in alle if zahl(pg, f"select count(*) from schule.einheit where id = {p['e']}") == 0})
    for e, th in fehlend:                     # Einheiten, die der Nachbau nicht hat (Teil b und einige Themen von Teil a)
        pg.sql(f"insert into schule.thema values ({e}, '{th}') on conflict do nothing; insert into schule.einheit values ({e}, {e}, 'freigegeben');")
    for i, p in enumerate(alle):
        d = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
        row = {f: d[f] for f in B1.FELDER if d.get(f) is not None}
        row['r'] = 73000 + i
        pg.sql(f"select schule.aufgaben_einfuegen({p['e']}, $j${json.dumps([row], ensure_ascii=False)}$j$::jsonb);")


def kennnummern_lesen(pg):
    ids, ein_ = {}, {}
    for f in sorted(B.KN_DIR.glob('*.sql')):
        out = pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + f.read_text(encoding='utf-8'))
        for z in out.strip().splitlines():
            bb, treffer, frei, kid, einheit, tipp, weg, kf, vt, eintrag = z.split('|')
            assert (treffer, frei, tipp, weg, kf, vt) == ('1', '1', 't', 't', 't', 'f') and eintrag == f'"{bb}": {kid},', z
            ids[bb] = int(kid); ein_[bb] = int(einheit)
    assert len(ids) == N_A + N_B
    return ids, ein_


def teil2(pa, pb):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    pg = T.PG(b)
    try:
        aufbauen(pg, pa + pb)
        ids, einh = kennnummern_lesen(pg)
        assert all(einh[p['bb']] == p['e'] for p in pa + pb), 'Einheit aus der Lese-Abfrage ≠ Paket'
        print(f'Lese-Abfragen am Nachbau: {len(ids)} × treffer_frei 1, Einheit je Paar richtig (Teil b: {len(EINHEITEN_B)} Themen), Tipp/Lösungsweg gleich, keine Fehlbilder')
        probe = (AUS / 'bestand_berichtigung8a_probe.sql').read_text(encoding='utf-8')
        einsp = (AUS / 'bestand_berichtigung8a_einspielen.sql').read_text(encoding='utf-8')
        vor = {t: sig(pg, t) for t in TABELLEN}
        auf_q = "\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;"
        auf_vor = pg.sql(auf_q).strip()

        def nichts_geaendert(was):
            assert pg.sql(auf_q).strip() == auf_vor, f'{was}: Aufgaben verändert'
            assert {t: sig(pg, t) for t in TABELLEN} == vor, f'{was}: Tabellen verändert'

        def soll(n, e_n, mit_kn, n_regel=None):
            nfb = 3 * n
            return (f'"neu_eingefuegt": {n}', f'"alte_gesperrt": {n}', f'"fehlbilder_neu": {nfb}', f'"regeln_neu": {n if n_regel is None else n_regel}', '"zurueckgestellt": []',
                    f'"sollantworten_richtig": {n}', f'"fehlantworten_gueltig_und_falsch": {nfb}', '"lernkarten_regeln_gleich": true',
                    '"fingerabdruck_unberuehrter_zeilen_gleich": true', '"fehler": 0', f'"einheiten_geaendert": {e_n}', f'"kennnummern_geprueft": {"true" if mit_kn else "false"}')
        e_a = len({p['e'] for p in pa})
        out = pg.paket(probe, erwartet_fehler='PROBELAUF bestanden')
        for s_ in soll(N_A, e_a, False): assert s_ in out, (s_, out[:2500])
        m = re.search(r'"alte_ids": (\{[^}]*\})', out)
        assert m and {k: int(v) for k, v in json.loads(m.group(1)).items()} == {p['bb']: ids[p['bb']] for p in pa}
        nichts_geaendert('Probelauf')
        pg.paket(einsp, erwartet_fehler='Paket OHNE Kennnummern')
        nichts_geaendert('Einspielen ohne Freigabe')
        print(f'Probelauf Teil a (geschriebene Datei, ohne Kennnummern) bestanden: {N_A} neu / {N_A} gesperrt / {3 * N_A} Fehlbilder / {e_a} Einheiten; '
              'alte_ids = gelesene Kennnummern; Einspielen ohne Freigabe verweigert')
        k1 = pa[0]['bb']
        aus_t = 'alter table schule.aufgabe disable trigger aufgabe_schutz;\n'
        for satz, erw in ((aus_t + f"update schule.aufgabe set tipp = coalesce(tipp, '') || ' ' where id = {ids[k1]};\n", 'abweichend: Tipp'),
                          (f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test, schema) values ((select min(id) from schule.aufgabe a where a.id not in "
                           f"({', '.join(map(str, ids.values()))})), 'VT9Z-9994', {ids[k1]}, false);\n", 'steht in schule.aufgabe_vtest')):
            out = pg.sql(satz + ein(probe), erwartet_fehler=erw)
            assert 'BB8A ABBRUCH' in out, (erw, out[-500:])
            out = pg.sql(satz + ERLAUBT + ein(einsp), erwartet_fehler=erw)
            assert 'BB8A ABBRUCH' in out, (erw, out[-500:])
        nichts_geaendert('Negativfälle')
        print('Negativfälle: Tipp eines Vorgängers geändert, Vorgänger in aufgabe_vtest -> Abbruch (Probelauf und Einspielen), nichts geblieben')
        # wie nach Stufe 2: Kennnummern eingetragen
        for teil, paare_o in (('a', pa), ('b', pb)):
            paare = B.daten(teil, live_ids={p['bb']: ids[p['bb']] for p in paare_o})
            assert B.mit_kennnummern(paare)
            e_n = len({p['e'] for p in paare})
            q_v = ("\\pset tuples_only on\nselect string_agg(einheit_id || '/' || variante_gruppe || '/' || pool || ':' || n, ',' order by einheit_id, variante_gruppe, pool) from "
                   "(select einheit_id, variante_gruppe, pool, count(*) n from schule.aufgabe where freigegeben group by 1, 2, 3) q;")
            v_vor = pg.sql(q_v).strip()
            out = pg.paket(B.paket(paare, teil, True), erwartet_fehler='PROBELAUF bestanden')
            for s_ in soll(len(paare), e_n, True, sum(1 for p in paare if p['regel'])): assert s_ in out, (teil, s_, out[:2000])
            out = pg.paket(B.paket(paare, teil, False))
            assert f'BB8{teil.upper()} eingespielt' in out and all(s_ in out for s_ in soll(len(paare), e_n, True, sum(1 for p in paare if p['regel']))), out[-1500:]
            assert pg.sql(q_v).strip() == v_vor, 'Vorrat je Etappe verändert'
            for p in paare:
                assert zahl(pg, f"select count(*) from schule.aufgabe where id = {ids[p['bb']]} and not freigegeben") == 1, p['bb']
                assert zahl(pg, f"select count(*) from schule.aufgabe where einheit_id = {p['e']} and reihenfolge = {p['nr']} and freigegeben and pool = 'uebung' "
                                f"and loesung = $j${json.dumps(p['row']['o'])}$j$::jsonb and stufe = 3") == 1, p['bb']
            nach = {t: sig(pg, t) for t in TABELLEN}
            out = pg.paket(B.paket(paare, teil, False))
            assert '"neu_eingefuegt": 0' in out and f'"schon_berichtigt": {len(paare)}' in out, out[-1500:]
            assert {t: sig(pg, t) for t in TABELLEN} == nach, 'zweiter Lauf hat etwas verändert'
            print(f'Teil {teil} mit Kennnummern: Probelauf und Einspielen ({len(paare)} neu, {len(paare)} gesperrt, {3 * len(paare)} Fehlbilder, {e_n} Einheiten; '
                  'Antwortprobe im Paket; Vorrat je Etappe gleich); zweiter Lauf: schon berichtigt')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    pa, pb = teil1()
    teil2(pa, pb)
    print('OK')


if __name__ == '__main__':
    main()
