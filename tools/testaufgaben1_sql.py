#!/usr/bin/env python3
"""Einspiel-Paket BBT1 (Testaufgaben 1): vier neue Test-Aufgaben ersetzen 1:1 die alten (inhalte/mathe-profi/testaufgaben-1/vorschlag.json).

Aufruf:  python3 -I tools/testaufgaben1_sql.py                      -> Übersicht (BBT1-… -> Kennung, Einheit, Platz, alte Kennnummer)
         python3 -I tools/testaufgaben1_sql.py --sql [--probe]      -> Paket nach stdout
         python3 -I tools/testaufgaben1_sql.py --pakete [--pruefen] -> schreibt/prüft tools/tests/aus/bbt1/testaufgaben1_{probe,einspielen}.sql und
                                                                      inhalte/mathe-profi/testaufgaben-1/abbildung.json; prüft die Lese-Abfragen (md5 Stufe 1)

NICHT AUSFÜHREN ohne den ausdrücklichen Satz des Nutzers. Ändert nichts an App-Code, Kinder-Lernständen oder Quelldateien.
Verfahren wie BB4–BB6: das Paket von tools/bestand_berichtigung3_sql.py (Inhaltsprobe, Kennnummer-Probe, alle oder keins, Zählprüfungen, Fingerabdruck,
Schreibprüfung, Lernkarten-Regeln und Zahl freigegebener Aufgaben je Einheit/Lernkarte/Vorrat gleich) unter dem Namen BBT1; Platz-Regel von BB6. Dazu:
  * Kennung und Platz: die von BB4 (fünfte Fassung) und BB5 (vierte Fassung) für die ausgesetzten Paare reservierten (BB4-03 -> BBT1-01, BB5-06 -> BBT1-02,
    BB5-17 -> BBT1-03, BB5-24 -> BBT1-04; abbildung.json, Feld ausgesetzt). Keine neue Vergabe, kein Platz verschiebt sich.
  * Stufe (2 -> 3), Typ und bei BBT1-01/-02 der Antworttyp (auswahl -> zahl) ändern sich: Die alte Aufgabe wird mit IHREM Antworttyp erkannt (Inhaltsprobe
    und Kennnummer-Probe) und muss ihre alte Stufe haben; die neue wird mit ihren eigenen Werten geprüft (Einfüge-Prüfung, Antwortprobe Zahl).
  * BBT1-01: VT1B-170 (aufgabe_id 52098) hat ersetzt_test = alte Test-Aufgabe 16393 – der Verweis wird auf die neue Aufgabe umgehängt (Block aus BB4,
    vierte Fassung: genau diese 1 Zeile, Fingerabdruck über aufgabe_vtest ohne sie). Alle anderen: kein Vorgänger in schule.aufgabe_vtest.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import bestand_berichtigung1_sql as B1  # noqa: E402
import bestand_berichtigung3_sql as B3  # noqa: E402
import bestand_berichtigung4_sql as B4  # noqa: E402
import bestand_berichtigung6_sql as B6  # noqa: E402
import regelbezug_sql as R  # noqa: E402

HIER = WURZEL / 'inhalte/mathe-profi/testaufgaben-1'
AUS = WURZEL / 'tools/tests/aus/bbt1'   # Unterordner: die Platz-Suche von BB4–BB6 liest alle "r" in tools/tests/aus/*.sql – die reservierten
                                        # Plätze dieser Pakete würden dort sonst die Reservierung selbst verschieben
STAND = '2026-12-01'
# reservierte Kennung/Platz der ausgesetzten Paare -> BBT1
RESERVE = {'BBT1-01': ('bestand-berichtigung-4', 'BB4-03'), 'BBT1-02': ('bestand-berichtigung-5', 'BB5-06'),
           'BBT1-03': ('bestand-berichtigung-5', 'BB5-17'), 'BBT1-04': ('bestand-berichtigung-5', 'BB5-24')}
VT = {'bb': 'BBT1-01', 'kennung': 'VT1B-170', 'aufgabe_id': 52098}
KN_MD5 = {'01.sql': '12503e737ac938fbb0106c7504668d02', '02.sql': '78cd84fdb7c8f088e36175579b75ad69'}   # Stufe 1, live gelaufen


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def reserve():
    out = {}
    for bb, (ordner, alt) in RESERVE.items():
        ab = json.loads((WURZEL / 'inhalte/mathe-profi' / ordner / 'abbildung.json').read_text(encoding='utf-8'))
        r = [a for a in ab.get('ausgesetzt', []) if a['bb'] == alt]
        assert len(r) == 1, (bb, alt)
        out[bb] = r[0]
    return out


def daten(live_ids=None):
    """Paare im Format von B1.daten (für B3.paket); y/s = NEUE Werte, y_alt/s_alt = die der alten Aufgabe. live_ids (nur Test): {bb: id}."""
    vs = json.loads((HIER / 'vorschlag.json').read_text(encoding='utf-8'))['aufgaben']
    rs = reserve()
    belegt = {(a['einheit_id'], a['platz_neu']) for p in (B1.BB, B3.BB2, B3.BB, *(WURZEL / f'inhalte/mathe-profi/bestand-berichtigung-{n}' for n in (4, 5, 6)))
              for a in json.loads((p / 'abbildung.json').read_text(encoding='utf-8'))['aufgaben']}
    aus_, _ = R.eingespielt()
    paare = []
    for v in sorted(vs, key=lambda x: x['kennung']):
        er, neu = v['ersetzt'], v['aufgabe']
        alt = json.loads((WURZEL / er['datei']).read_text(encoding='utf-8'))['aufgaben'][er['index_in_datei']]
        assert alt['f'] == er['alte_frage_json'] and alt['o'] == er['alte_loesung'] and alt['p'] == 'test' == neu['p'], v['kennung']
        assert alt['l'] == neu['l'] and alt.get('t') == neu.get('t') and alt['y'] == er['antworttyp_alt'] and neu['y'] == 'zahl', v['kennung']
        r = rs[v['kennung']]
        e = er['einheit_id']
        assert r['einheit_id'] == e and (e, r['platz_neu']) not in belegt and (e, r['platz_neu']) not in aus_, (v['kennung'], 'Platz')
        row = {f: neu[f] for f in B1.FELDER if neu.get(f) is not None}
        row['r'] = r['platz_neu']
        row['form'], row['zaehlt'] = None, None
        fb, weg = R.fehlbilder(v, row)
        assert not weg and len(fb) == len(v['fehlbilder']), (v['kennung'], dict(weg))
        live = dict(er['live'])
        if live_ids is not None: live['id'] = live_ids[v['kennung']]
        assert live['einheit_id'] == e and live['stufe'] == alt['s'] and live['pool'] == 'test' and live['antworttyp'] == alt['y'] and live['teilfaehigkeit'] == alt.get('t')
        paare.append(dict(bb=v['kennung'], kennung=r['kennung_neu'], e=e, thema=v['thema'], pool='test', l=neu['l'], y=neu['y'], s=neu['s'],
                          y_alt=alt['y'], s_alt=alt['s'], af=alt['f'], aa=alt.get('a'), ao=alt['o'], ar=None, alt_kennung=None, alt_idx=er['index_in_datei'],
                          row=row, nr=r['platz_neu'], nf=neu['f'], na=neu.get('a'), regel=None, fb=fb, grund=v['grund'], datei=er['datei'], live=live,
                          gruppe='test', soll_alt={'tipp': alt.get('h'), 'loesungsweg': alt.get('w')}, fb_alt=[]))
    assert len({p['live']['id'] for p in paare}) == 4 and len({p['kennung'] for p in paare}) == 4
    return paare


def ersetze(t, alt, neu, anzahl=1):
    assert t.count(alt) == anzahl, (alt[:90], t.count(alt))
    return t.replace(alt, neu)


def fall(paare, feld):
    """SQL-Ausdruck: Wert der ALTEN Aufgabe je Paar (über z.bb)."""
    teile = ' '.join(f"when '{p['bb']}' then {B1.q(p[feld]) if isinstance(p[feld], str) else p[feld]}" for p in paare)
    return f"(case z.bb {teile} end)"


def paket(paare, probe=False):
    daten_text = json.dumps(paare, ensure_ascii=False, default=str).lower()
    assert not re.search(r'bb[1-6]\b|bb[1-6]_|\$bbt1\$', daten_text), 'Umbenennung träfe Aufgabendaten'
    t = B3.paket(paare, probe)
    t = ersetze(t, '$bbj$::jsonb, null, $bbj${"l": ', '$bbj$::jsonb, null::int, $bbj${"l": ', len(paare))
    # alte Aufgabe: eigener Antworttyp und eigene Stufe
    ya, sa = fall(paare, 'y_alt'), fall(paare, 's_alt')
    t = ersetze(t, "and x.variante_gruppe is not distinct from z.l and x.antworttyp is not distinct from z.y\n       and x.frage is not distinct from z.af",
                f"and x.variante_gruppe is not distinct from z.l and x.antworttyp is not distinct from {ya}\n       and x.frage is not distinct from z.af")
    t = ersetze(t, "case when ka.antworttyp is distinct from z.y then 'Antworttyp' end",
                f"case when ka.antworttyp is distinct from {ya} then 'Antworttyp' end,\n      case when ka.stufe is distinct from {sa} then 'Stufe' end")
    t = ersetze(t, "is distinct from (neu.thema_id, neu.art, neu.stufe, neu.variante_gruppe, neu.antworttyp, neu.pool,",
                f"is distinct from (neu.thema_id, neu.art, {sa}::smallint, neu.variante_gruppe, {ya}, neu.pool,")
    # Rahmen: erst als BB4 (für den Umhänge-Block aus BB4), dann BBT1
    t = t.replace('bestand-berichtigung-3/', 'testaufgaben-1/').replace('bestand_berichtigung3_sql.py', 'testaufgaben1_sql.py')
    t = t.replace('BB3', 'BB4').replace('bb3', 'bb4')
    alt_vt = dict(B4.VT)
    try:
        B4.VT.clear(); B4.VT.update(VT)
        t = B4.vtest_umhaengen(t)
    finally:
        B4.VT.clear(); B4.VT.update(alt_vt)
    t = t.replace('BB4', 'BBT1').replace('bb4', 'bbt1')
    t = ersetze(t, '-- Bestands-Berichtigung 3, Teil 1 (', '-- Testaufgaben 1 / BBT1 (')
    t = ersetze(t, 'statement_timeout 170 s (12 Einheiten,\n-- 60 Paare, Fingerabdruck über die ganzen Tabellen; der Live-Probelauf lief unter 120 s, 170 s lässt Reserve)',
                f'statement_timeout 170 s (wie Bestands-Berichtigung 3:\n-- Fingerabdruck über die ganzen Tabellen; dort lief der Live-Probelauf mit 60 Paaren unter 120 s; hier {len(paare)} Paare)')
    t = ersetze(t, 'Gleiches Verfahren wie Bestands-Berichtigung 1/2 (tools/testaufgaben1_sql.py)',
                'Gleiches Verfahren wie Bestands-Berichtigung 1 bis 6 (tools/testaufgaben1_sql.py; Paket von tools/bestand_berichtigung3_sql.py übernommen)')
    kopf = ('-- TEST-AUFGABEN: Jede neue Aufgabe kommt in den Vorrat test derselben Etappe (1:1, Zahl freigegebener Test-Aufgaben je Etappe gleich, auch neben\n'
            '-- der Verstehens-Test-Aufgabe VT1B-170 in Einheit 27/umdrehen). Stufe 2 -> 3, Typ und bei BBT1-01/-02 Antworttyp auswahl -> zahl ändern sich: die\n'
            '-- alte Aufgabe wird mit IHREM Antworttyp und IHRER Stufe erkannt (Inhalts- und Kennnummer-Probe), die neue mit ihren eigenen Werten geprüft.\n'
            '-- Kennung und Platz: die für BB4-03, BB5-06, BB5-17, BB5-24 reservierten (abbildung.json der beiden Pakete, Feld ausgesetzt).\n'
            '-- VORAUSSETZUNG:')
    t = ersetze(t, '-- VORAUSSETZUNG:', kopf)
    t = B6.platz_regel(t)
    assert not re.search(r'BB[1-6] (ABBRUCH|eingespielt)|bb[1-6][_.]|\$bb[1-6]', t) and t.count('$bbt1$') == 2 and 'Teil 1' not in t and 'VT1B-170' in t
    return t


def abbildung(paare):
    a = B1.abbildung(paare)
    a.update(stand=STAND, paket='testaufgaben-1',
             hinweis='BBT1-… -> Kennung und Platz (die für die ausgesetzten Paare BB4-03, BB5-06, BB5-17, BB5-24 reservierten); Vorgänger = die alte Test-Aufgabe '
                     '(live-id); Vorrat test alt = neu; Stufe/Antworttyp alt -> neu.')
    for x, p in zip(a['aufgaben'], paare):
        x.update(gruppe='test', vorgaenger_id_live=p['live']['id'], vorrat_alt='test', vorrat_neu='test', fehlbilder_alt=0, reserviert_von=RESERVE[p['bb']][1],
                 stufe_alt=p['s_alt'], stufe_neu=p['s'], antworttyp_alt=p['y_alt'], antworttyp_neu=p['y'])
    a['vtest_umgehaengt'] = {'kennung': VT['kennung'], 'aufgabe_id': VT['aufgabe_id'], 'ersetzt_test_vorher': next(p['live']['id'] for p in paare if p['bb'] == VT['bb']),
                             'ersetzt_test_nachher': f"neue Aufgabe von {VT['bb']}"}
    return a


def kn_pruefen():
    return {p.name: md5(p.read_text(encoding='utf-8')) for p in sorted((HIER / 'kennnummern_lesen').glob('*.sql'))} == KN_MD5


def pakete(paare):
    return [('testaufgaben1_probe.sql', paket(paare, True)), ('testaufgaben1_einspielen.sql', paket(paare, False))]


def main():
    paare = daten()
    if '--sql' in sys.argv:
        print(paket(paare, '--probe' in sys.argv), end=''); return
    if '--pakete' in sys.argv:
        out = pakete(paare)
        for n, t in out:
            assert not re.search(r'^\s*\\', t, re.M) and not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I), n
            assert not re.search(r'^\s*(drop|delete|truncate)\s', t, re.M | re.I) and not re.search(r'\b(delete\s+from|drop\s+(table|function|trigger))\s+schule', t, re.I), n
        dateien = [(AUS / n, t) for n, t in out] + [(HIER / 'abbildung.json', json.dumps(abbildung(paare), ensure_ascii=False, indent=1) + '\n')]
        if '--pruefen' in sys.argv:
            alt = [str(p.relative_to(WURZEL)) for p, t in dateien if not p.exists() or p.read_text(encoding='utf-8') != t]
            if not kn_pruefen(): alt.append('kennnummern_lesen/ (md5 ≠ Stufe 1)')
            if alt: print('nicht auf dem Stand:', ', '.join(alt), file=sys.stderr); sys.exit(1)
            print('OK'); return
        assert kn_pruefen(), 'kennnummern_lesen/ verändert'
        print('| Datei | Bytes | md5 |\n|---|---|---|')
        for p, t in dateien:
            p.parent.mkdir(exist_ok=True); p.write_text(t, encoding='utf-8')
            print(f'| `{p.relative_to(WURZEL)}` | {len(t.encode("utf-8"))} | `{md5(t)}` |')
        return
    for p in paare:
        print(f"{p['bb']} -> {p['kennung']:9} Einheit {p['e']} Platz {p['nr']} {p['l']:10} Stufe {p['s_alt']}->{p['s']} {p['y_alt']}->{p['y']} "
              f"alt live {p['live']['id']} Fehlbilder {len(p['fb'])}")


if __name__ == '__main__':
    main()
