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
N_A, N_B = 90, 24
AUS_B = ['BB8-006', 'BB8-042', 'BB8-043', 'BB8-044', 'BB8-077', 'BB8-078', 'BB8-088', 'BB8-096']   # Einheit live nicht freigegeben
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
    assert Counter(v['teil'] for v in vj['aufgaben']) == {'a': N_A, 'b': N_B} and [x['kennung'] for x in vj['ausgesetzt']] == sorted(['BB8-048', 'BB8-049'] + AUS_B)
    st = Counter(v['aufgabe']['o']['index'] for v in vj['aufgaben'])
    assert max(st.values()) - min(st.values()) <= 3 and len(st) == 4, st
    try:
        B.daten('a', live_ids={}); abbruch = False
    except SystemExit as e:
        abbruch = 'Kennnummern fehlen' in str(e)
    assert abbruch, 'Erzeuger muss ohne Kennnummern abbrechen'
    pa, pb = B.daten('a'), B.daten('b')
    alle = pa + pb
    assert B.mit_kennnummern(alle) and len({p['live']['id'] for p in alle}) == len(alle)
    assert {p['bb']: len(p['fb_alt']) for p in alle if p['fb_alt']} == {'BB8-124': 3}, 'alte Fehlbilder nur bei BB8-124 (KL7-L)'
    assert [(f['nr'], f['art'], f['wert'], f['text']) for f in next(p for p in alle if p['bb'] == 'BB8-124')['fb_alt']] == \
        [(1, 'index', '0', 'Reihenfolge für wichtig gehalten'), (2, 'index', '1', 'unnötige Bedingung'), (3, 'index', '3', 'unnötige Bedingung')]
    ks = [p['kennung'] for p in alle] + [x['kennung_neu'] for x in B.RESERVIERT]
    fremd = B.fremde_kennungen()
    assert len(set(ks)) == len(ks) and not set(ks) & fremd
    assert not {k.split('-V')[0] for k in fremd} & set(B.NEUE_PRAEFIXE), 'neues Präfix ist schon vergeben'
    plaetze = [(p['e'], p['nr']) for p in alle] + [(x['einheit_id'], x['platz_neu']) for x in B.RESERVIERT]
    aus, _ = R.eingespielt()
    ep, nur_r = B.fremde_plaetze()
    assert len(set(plaetze)) == len(plaetze) and not set(plaetze) & set(aus) and not set(plaetze) & ep and not {r for _, r in plaetze} & nur_r, 'Platz belegt'
    for p in alle:
        alt = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
        assert (alt['p'], alt['s'], alt['g'], alt['y'], alt['l'], alt.get('t')) == (p['row']['p'], p['row']['s'], p['row']['g'], p['row']['y'], p['row']['l'], p['row'].get('t'))
        assert len(p['fb']) == 3, p['bb']
    for args in (('--kennnummern-sql', '--pruefen'), ('--teil', 'a', '--pakete', '--pruefen'), ('--teil', 'b', '--pakete', '--pruefen')):
        rc, out, err = py('tools/bestand_berichtigung8_sql.py', *args)
        assert rc == 0, (args, out + err)
    for skript in ('tools/bestand_berichtigung1_sql.py', 'tools/bestand_berichtigung2_sql.py', 'tools/bestand_berichtigung3_sql.py',
                   'tools/bestand_berichtigung4_sql.py', 'tools/bestand_berichtigung5_sql.py', 'tools/bestand_berichtigung6_sql.py'):
        rc, out, err = py(skript, '--pakete', '--pruefen')
        assert rc == 0, f'{skript}: Pakete verändert?\n' + err
    for teil, paare in (('a', pa), ('b', pb)):
        probe = (AUS / f'bestand_berichtigung8{teil}_probe.sql').read_text(encoding='utf-8')
        einsp = (AUS / f'bestand_berichtigung8{teil}_einspielen.sql').read_text(encoding='utf-8')
        assert probe == B.paket(paare, teil, True) and einsp == B.paket(paare, teil, False)
        assert f'bb8{teil}.ohne_kennnummern' not in einsp and "raise exception 'PROBELAUF bestanden" in probe and "if zw.live ? 'id' then" in einsp
        assert not any(f"'{k}'" in einsp or f'"{k}"' in einsp for k in ['BB8-048', 'BB8-049'] + AUS_B)
    print(f'Teil 1: {len(alle)} Paare (a {len(pa)}, b {len(pb)}), {len(vj["ausgesetzt"])} ausgesetzt (Kennung/Platz reserviert), Kennnummern eingetragen; Kennungen und Plätze frei; '
          f'Stellen {dict(sorted(st.items()))}; Prüfregel streng 0; alle.sql unverändert; vier Pakete auf dem Stand; BB1–BB6 unberührt')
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
    ids = {p['bb']: p['live']['id'] for p in alle}
    assert zahl(pg, f"select count(*) from schule.aufgabe where id in ({', '.join(map(str, ids.values()))})") == 0, 'Live-Kennnummer im Nachbau belegt'
    satz = 'alter table schule.aufgabe disable trigger aufgabe_schutz;\n'
    for p in alle:
        satz += (f"update schule.aufgabe set id = {ids[p['bb']]} where einheit_id = {p['e']} and pool = 'uebung' and variante_gruppe = '{p['l']}' "
                 f"and frage = $j${json.dumps(p['af'], ensure_ascii=False)}$j$::jsonb and loesung = $j${json.dumps(p['ao'])}$j$::jsonb;\n")
    for p in alle:                            # alte Fehlbilder wie live (KL7-L hat sie für BB8-124 geschrieben)
        for f in p['fb_alt']:
            satz += (f"insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel) values ({ids[p['bb']]}, {f['nr']}, "
                     f"{B1.q(f['art'])}, {'null' if f['luecke'] is None else f['luecke']}, {B1.q(f['wert'])}, {B1.q(f['text'])}, {B1.q(f['fehlbild'])}, {B1.q(f['regel'])});\n")
    pg.sql(satz + "alter table schule.aufgabe enable trigger aufgabe_schutz;\nselect setval(pg_get_serial_sequence('schule.aufgabe', 'id'), (select max(id) from schule.aufgabe));\n")
    return ids


def teil2(pa, pb):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    pg = T.PG(b)
    try:
        ids = aufbauen(pg, pa + pb)
        vor = {t: sig(pg, t) for t in TABELLEN}
        auf_q = "\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;"
        auf_vor = pg.sql(auf_q).strip()

        def nichts_geaendert(was):
            assert pg.sql(auf_q).strip() == auf_vor, f'{was}: Aufgaben verändert'
            assert {t: sig(pg, t) for t in TABELLEN} == vor, f'{was}: Tabellen verändert'

        def soll(paare):
            n, nfb, e_n = len(paare), 3 * len(paare), len({p['e'] for p in paare})
            return (f'"neu_eingefuegt": {n}', f'"alte_gesperrt": {n}', f'"fehlbilder_neu": {nfb}', f'"regeln_neu": {sum(1 for p in paare if p["regel"])}',
                    '"zurueckgestellt": []', f'"sollantworten_richtig": {n}', f'"fehlantworten_gueltig_und_falsch": {nfb}', '"lernkarten_regeln_gleich": true',
                    '"fingerabdruck_unberuehrter_zeilen_gleich": true', '"fehler": 0', f'"einheiten_geaendert": {e_n}', '"kennnummern_geprueft": true')
        for teil, paare in (('a', pa), ('b', pb)):
            probe = (AUS / f'bestand_berichtigung8{teil}_probe.sql').read_text(encoding='utf-8')
            einsp = (AUS / f'bestand_berichtigung8{teil}_einspielen.sql').read_text(encoding='utf-8')
            gross = f'BB8{teil.upper()}'
            out = pg.paket(probe, erwartet_fehler='PROBELAUF bestanden')
            for s_ in soll(paare): assert s_ in out, (teil, s_, out[:2000])
            if teil == 'a':
                m = re.search(r'"alte_ids": (\{[^}]*\})', out)
                assert m and {k: int(v) for k, v in json.loads(m.group(1)).items()} == {p['bb']: ids[p['bb']] for p in paare}
            else:
                # B-Probe: kurze Meldung (< 600 Zeichen) und richtig auch in einer Untertransaktion (umschließender EXCEPTION-Block wie beim Projektleiter)
                meldung = re.search(r'ERROR:\s+(PROBELAUF bestanden[^\n]*)', out).group(1)
                assert len(meldung) < 600 and '"alte_ids"' not in meldung and '"trigger"' not in meldung, (len(meldung), meldung[:300])
                aufg = f'"aufgabe": {2 * len(paare)}'
                assert aufg in meldung, meldung
                wrap = ("do $w$ begin execute $rbpaketinhalt$" + probe + "$rbpaketinhalt$; exception when others then "
                        "if sqlerrm like 'PROBELAUF bestanden%' then raise notice 'UNTER: %', sqlerrm; else raise; end if; end $w$;")
                out2 = pg.sql(wrap)
                m2 = re.search(r'NOTICE:\s+UNTER: (PROBELAUF bestanden[^\n]*)', out2)
                assert m2 and len(m2.group(1)) < 600 and all(s_ in m2.group(1) for s_ in soll(paare)) and aufg in m2.group(1), out2[-1500:]
                nichts_geaendert('Probelauf b in Untertransaktion')
            nichts_geaendert(f'Probelauf {teil}')
            k1, k2 = paare[0]['bb'], paare[1]['bb']
            falsch = {p['bb']: ids[p['bb']] for p in paare}; falsch[k1], falsch[k2] = falsch[k2], falsch[k1]
            pg.paket(B.paket(B.daten(teil, live_ids=falsch), teil, False), erwartet_fehler='hat nicht den erwarteten Stand')
            aus_t = 'alter table schule.aufgabe disable trigger aufgabe_schutz;\n'
            for satz, erw in ((aus_t + f"update schule.aufgabe set tipp = coalesce(tipp, '') || ' ' where id = {ids[k1]};\n", 'Tipp'),
                              (f"insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test, schema) values ((select min(id) from schule.aufgabe a where a.id not in "
                               f"({', '.join(map(str, ids.values()))})), 'VT9Z-9994', {ids[k1]}, false);\n", 'aufgabe_vtest')):
                for paket_ in (probe, einsp):
                    out = pg.sql(satz + ein(paket_), erwartet_fehler=erw)
                    assert f'{gross} ABBRUCH' in out, (erw, out[-500:])
            nichts_geaendert(f'Negativfälle {teil}')
            q_v = ("\\pset tuples_only on\nselect string_agg(einheit_id || '/' || variante_gruppe || '/' || pool || ':' || n, ',' order by einheit_id, variante_gruppe, pool) from "
                   "(select einheit_id, variante_gruppe, pool, count(*) n from schule.aufgabe where freigegeben group by 1, 2, 3) q;")
            v_vor = pg.sql(q_v).strip()
            out = pg.paket(einsp)
            assert f'{gross} eingespielt' in out and all(s_ in out for s_ in soll(paare)), out[-1500:]
            assert pg.sql(q_v).strip() == v_vor, 'Vorrat je Etappe verändert'
            for p in paare:
                assert zahl(pg, f"select count(*) from schule.aufgabe where id = {ids[p['bb']]} and not freigegeben") == 1, p['bb']
                assert zahl(pg, f"select count(*) from schule.aufgabe where einheit_id = {p['e']} and reihenfolge = {p['nr']} and freigegeben and pool = 'uebung' "
                                f"and loesung = $j${json.dumps(p['row']['o'])}$j$::jsonb and stufe = 3") == 1, p['bb']
            nach = {t: sig(pg, t) for t in TABELLEN}
            out = pg.paket(einsp)
            assert '"neu_eingefuegt": 0' in out and f'"schon_berichtigt": {len(paare)}' in out, out[-1500:]
            assert {t: sig(pg, t) for t in TABELLEN} == nach, 'zweiter Lauf hat etwas verändert'
            vor = nach; auf_vor = pg.sql(auf_q).strip()
            print(f'{gross} (geschriebene Dateien, Live-Kennnummern): Probelauf bestanden, alte_ids = Kennnummern; Negativfälle (Kennnummern vertauscht, Tipp geändert, '
                  f'Vorgänger in aufgabe_vtest) -> Abbruch; Einspielen {len(paare)} neu / {len(paare)} gesperrt / {3 * len(paare)} Fehlbilder, Antwortprobe im Paket, '
                  'Vorrat je Etappe gleich; zweiter Lauf: schon berichtigt')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    pa, pb = teil1()
    teil2(pa, pb)
    print('OK')


if __name__ == '__main__':
    main()
