#!/usr/bin/env python3
"""Einspiel- und Probe-Paket für Bestands-Berichtigung 8 (Begründen-Aufgaben ohne Verrat; inhalte/mathe-profi/bestand-berichtigung-8/vorschlag.json:
123 Paare, keine nur-Sperren; 1 Paar ausgesetzt, siehe vorschlag.json Feld ausgesetzt).

Zwei Hälften (vorschlag.json Feld teil), jede ein eigenes, vollständiges Paket mit eigener Transaktion:
  BB8A  92 Paare in Einheiten, deren id im Repo steht (rollend-einheiten.json, kennnummern.json von BB1–BB7).
  BB8B  32 Paare in 20 Themen ohne bekannte Einheit-id: Die Einheit liefert die Lese-Abfrage (Spalte einheit) -> kennnummern.json, Feld einheiten.

Aufruf:  python3 -I tools/bestand_berichtigung8_sql.py [--teil a|b] [--ohne-kennnummern]           -> Übersicht (BB8-… -> endgültige Kennung, Einheit, Platz)
         python3 -I tools/bestand_berichtigung8_sql.py --kennnummern-sql [--schreiben|--pruefen]     -> Lese-Abfragen kennnummern_lesen/NN.sql (beide Hälften,
                                                                                                      nur SELECT, je ≤ 4 kB; Einheit null = in allen Einheiten)
         python3 -I tools/bestand_berichtigung8_sql.py --teil a --pakete [--pruefen] [--ohne-kennnummern]
                                                                                                   -> tools/tests/aus/bb8/bestand_berichtigung8a_{probe,einspielen}.sql
                                                                                                      und abbildung.json (Teil a; Teil b, sobald Einheiten da sind)
KENNNUMMERN: Wie BB3: Solange Kennnummern fehlen, baut nur --ohne-kennnummern ein Paket. Dann fehlt die Kennnummer-Probe (die Erkennung über den
vollständigen Inhalt bleibt); der PROBELAUF darf an der echten Datenbank laufen (rollt zurück, endet mit „PROBELAUF bestanden“ und meldet unter alte_ids
die erkannten Vorgänger), das EINSPIEL-Paket verweigert die Arbeit, solange in derselben Transaktion nicht bb8a.ohne_kennnummern = 'ja' gesetzt ist
(nur Test am Nachbau). Mit allen Kennnummern in kennnummern.json: --pakete ohne Schalter.
NICHT AUSFÜHREN ohne den ausdrücklichen Satz des Nutzers. Ändert nichts an App-Code, Kinder-Lernständen oder Quelldateien.
Verfahren wie BB6 (Paket von tools/bestand_berichtigung3_sql.py, Platz-Regel BB6, ohne Block „nur sperren“); kein Vorgänger in schule.aufgabe_vtest.
Kennungen und Plätze setzen BB1–BB7 und BBT1 fort (frei auch gegen alle „r“ der übrigen Pakete in tools/tests/aus/**). Einheit je Lernkarte (bauen.py).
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
import bestand_berichtigung6_sql as B6  # noqa: E402
import regelbezug_sql as R  # noqa: E402

BB = WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-8'
AUS = WURZEL / 'tools/tests/aus/bb8'
STAND = '2026-12-02'
TEILE = {'a': 90, 'b': 24}                  # BB8-048/-049 ausgesetzt (Doppeltreffer live), Kennung und Platz reserviert
# Schema der Runden desselben Themas (häufigstes Präfix ohne R…/S…; nur R-Runden: die jüngste) bzw. der Teil-Einheit; Themen ohne Runden: eigenes Präfix
PRAEFIX_THEMEN = {
    'abbildungen.aehnlichkeit': 'K9B', 'abbildungen.kongruenz_teil2': 'GE2', 'abbildungen.determinanten2': 'K7', 'abbildungen.kongruenz': 'GE2', 'bruch.brueche': 'K6', 'bruch.dezimal': 'K6',
    'bruch.prozent': 'K6', 'bruch.rechnen': 'K6', 'daten.boxplot': 'K7', 'daten.darstellen': 'D1', 'daten.kennwerte': 'K7', 'finanzen.zinsen': 'K7',
    'funktionen.gebrochen': 'FGB', 'funktionen.linear': 'F2', 'funktionen.quadratisch': 'K9A', 'geometrie.grundbegriffe': 'GE1',
    'geometrie.konstruktion': 'GE4', 'geometrie.konstruktion_teil2': 'R14', 'geometrie.kreis': 'K7', 'geometrie.ortslinien': 'GE1', 'geometrie.winkel': 'GE3',
    'geometrie.winkelsaetze': 'GE4', 'gleichungen.bruch': 'K8', 'gleichungen.lgs2': 'A6', 'gleichungen.linear': 'K8', 'gleichungen.quadratisch': 'K9A',
    'gleichungen.ungleichungen': 'A4', 'gleichungen.wurzel': 'K9A', 'groessen.indirekt': 'K8', 'groessen.proportional': 'G2',
    'groessen.proportional_teil2': 'G2T2', 'messen.flaechen': 'R5', 'messen.flaechen_vielecke': 'K6', 'raum.pyramide_kegel_kugel': 'K9B',
    'raum.schraegbilder_teil2': 'K7', 'stochastik.kombinatorik': 'K5A', 'stochastik.mehrstufig': 'SMS', 'stochastik.simulation': 'K9A',
    'terme.aufstellen': 'K6', 'terme.bruchterme': 'K8', 'terme.potenzgesetze': 'K7', 'terme.potenzgesetze_ganzzahlig': 'K8',
    'terme.potenzgesetze_natuerlich': 'K8', 'terme.quadratische_extreme': 'K8', 'trigo.rechtwinklig': 'K9B', 'zahlen.ganz': 'K5A',
    'zahlen.potenzen_basis': 'K5A', 'zahlen.potenzen_zehner': 'K7', 'zahlen.rechengesetze': 'K5A', 'zahlen.teilbarkeit': 'Z2', 'zahlen.wurzeln_basis': 'K9A',
    # Teil b: Themen ohne Runden, neue Präfixe (wie FGB, SMS, ZSC)
    'abbildungen.vektoren': 'AVE', 'daten.normalverteilung': 'DNV', 'daten.standardabweichung': 'DSA', 'daten.zweidimensional': 'DZW',
    'funktionen.exponential_log': 'FEL', 'funktionen.ganzrational': 'FGR', 'funktionen.scharen': 'FSC', 'funktionen.transformation': 'FTF',
    'gleichungen.exponential': 'GEX', 'gleichungen.lgs3': 'GL3', 'gleichungen.polynom': 'GPO', 'gleichungen.potenz': 'GPT',
    'gleichungen.reinquadratisch': 'GRQ', 'gleichungen.trig': 'GTR', 'groessen.verhaeltnisse': 'GVH', 'sonder.logik': 'SLO', 'sonder.optimierung': 'SOP',
    'stochastik.bedingt': 'SBE', 'trigo.allgemein': 'TAL', 'zahlen.rationale_exponenten': 'ZRE'}
NEUE_PRAEFIXE = ('AVE', 'DNV', 'DSA', 'DZW', 'FEL', 'FGR', 'FSC', 'FTF', 'GEX', 'GL3', 'GPO', 'GPT', 'GRQ', 'GTR', 'GVH', 'SLO', 'SOP', 'SBE', 'TAL', 'ZRE')
FRUEHER = [WURZEL / f'inhalte/mathe-profi/bestand-berichtigung-{n}' for n in range(1, 8)] + [WURZEL / 'inhalte/mathe-profi/testaufgaben-1']
RESERVIERT = []          # von daten() gefüllt: Kennung/Einheit/Platz der ausgesetzten Paare
EINHEITEN_TEST = {}      # nur Test am Nachbau: {einheit_thema: id} für Teil b, solange kennnummern.json keine Einheiten hat


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def lesen(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def _abb(p):
    ab = lesen(p / 'abbildung.json')
    return ab['aufgaben'] + ab.get('ausgesetzt', []) + ab.get('verschieben', [])


def fremde_kennungen():
    """Kennungen, die schon vergeben sind: Runden (Repo), vtest, BB1–BB7, BBT1 (samt ausgesetzt/verschoben)."""
    k = B3.fremde_kennungen()
    for p in FRUEHER: k |= {a['kennung_neu'] for a in _abb(p)}
    return k


def fremde_plaetze():
    """(Einheit, Platz) von BB1–BB7/BBT1 und alle Plätze („r“) der übrigen Pakete in tools/tests/aus/** (ohne bb8/)."""
    ep = set()
    for p in FRUEHER: ep |= {(a['einheit_id'], a['platz_neu']) for a in _abb(p)}
    nur_r = set()
    for p in FRUEHER: nur_r |= {a['platz_neu'] for a in lesen(p / 'abbildung.json').get('ausgesetzt', [])}
    for p in sorted((WURZEL / 'tools/tests/aus').rglob('*.sql')):
        if AUS in p.parents: continue
        nur_r |= {int(x) for x in re.findall(r'"r": (\d+)', p.read_text(encoding='utf-8'))}
    return ep, nur_r


def plan_lesen():
    """rollend-einheiten.json + Einheiten aus kennnummern.json von BB1–BB8 (wie bauen.py) + EINHEITEN_TEST (nur Test)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('bb8_bauen', BB / 'bauen.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    plan = m.plan_lesen()
    for th, e in EINHEITEN_TEST.items():
        if plan.get(th, {}).get('id') is None: plan[th] = {**plan.get(th, {}), 'id': e, 'max_r': plan.get(th, {}).get('max_r', 0)}
    for th, e in plan.items():
        e.setdefault('max_r', 0)
    return plan


def vorschlag_lesen(teil=None):
    vs = lesen(BB / 'vorschlag.json')
    plan = plan_lesen()
    for v in vs['aufgaben']:
        er = v['ersetzt']
        if er['einheit_id'] is None:
            er['einheit_id'] = er['live']['einheit_id'] = plan.get(v['einheit_thema'], {}).get('id')
        kn = (lesen(BB / 'kennnummern.json').get('kennnummern') or {}).get(v['kennung'])
        if kn is not None: er['live']['id'] = kn
    if teil: vs['aufgaben'] = [v for v in vs['aufgaben'] if v['teil'] == teil]
    return vs


def einheiten_fehlen(teil):
    return sorted({v['einheit_thema'] for v in vorschlag_lesen(teil)['aufgaben'] if v['ersetzt']['einheit_id'] is None})


def daten(teil, ohne_kennnummern=False, live_ids=None):
    """Paare einer Hälfte wie B6.daten. Kennungen und Plätze werden über BEIDE Hälften vergeben (erst a, dann b), damit sie nie kollidieren und
    sich nicht verschieben, wenn die Einheiten von Teil b dazukommen (Teil b hat nur eigene Präfixe; Plätze: Einheiten von b kommen in a nicht vor)."""
    fehlt_e = einheiten_fehlen(teil)
    if fehlt_e: raise SystemExit(f'BB8{teil.upper()}: Einheit-id fehlt für {", ".join(fehlt_e)} – erst kennnummern_lesen/ lesen und kennnummern.json, Feld einheiten, füllen.')
    vs = vorschlag_lesen(teil)
    plan = plan_lesen()
    alt_bb, alt_tp, alt_lesen = B1.BB, dict(B1.THEMEN_PRAEFIX), B1.lesen

    def lesen_mit_plan(pfad):
        if str(pfad).endswith('rollend-einheiten.json'): return {'einheiten': plan}
        if Path(pfad) == BB / 'vorschlag.json':
            for v in vs['aufgaben']: v['thema'] = v['einheit_thema']
            return vs
        return alt_lesen(pfad)
    try:
        B1.BB = BB
        B1.THEMEN_PRAEFIX.update(PRAEFIX_THEMEN)
        B1.lesen = lesen_mit_plan
        paare = B1.daten()
    finally:
        B1.BB, B1.lesen = alt_bb, alt_lesen
        B1.THEMEN_PRAEFIX.clear(); B1.THEMEN_PRAEFIX.update(alt_tp)
    assert len(paare) == TEILE[teil], (teil, len(paare))
    vk = {v['kennung']: v for v in vs['aufgaben']}
    belegt = fremde_kennungen()
    nummer = {}
    for k in belegt:
        m = re.match(r'^([A-Z0-9]+)-V(\d+)$', k)
        if m: nummer[m.group(1)] = max(nummer.get(m.group(1), 0), int(m.group(2)))
    ep, nur_r = fremde_plaetze()
    aus_, _ = R.eingespielt()
    platz = {}
    for p in FRUEHER:
        for a in _abb(p): platz[a['einheit_id']] = max(platz.get(a['einheit_id'], 0), a['platz_neu'])
    # Teil a zuerst vergeben (auch wenn Teil b gebaut wird), damit beide Hälften dieselben Nummern behalten
    vj = lesen(BB / 'vorschlag.json')
    alle_v = sorted(vj['aufgaben'] + vj.get('ausgesetzt', []), key=lambda v: v['kennung'])      # ausgesetzte reservieren Kennung und Platz
    reihenfolge = [v for v in alle_v if v['teil'] == 'a'] + [v for v in alle_v if v['teil'] == 'b']
    vergeben = {}
    for v in reihenfolge:
        et = v['einheit_thema']
        praefix = PRAEFIX_THEMEN[et]
        nummer[praefix] = nummer.get(praefix, 0) + 1
        kennung = f'{praefix}-V{nummer[praefix]:03d}'
        assert kennung not in belegt, kennung; belegt.add(kennung)
        e = (plan.get(et) or {}).get('id')
        nr = None
        if e is not None:
            platz[e] = max(platz.get(e, 0), plan[et]['max_r'] + B1.BLOCK) + 1
            while platz[e] in nur_r or (e, platz[e]) in ep or (e, platz[e]) in aus_: platz[e] += 1
            nr = platz[e]
        vergeben[v['kennung']] = (kennung, nr)
    RESERVIERT[:] = [{'bb': v['kennung'], 'kennung_neu': vergeben[v['kennung']][0], 'platz_neu': vergeben[v['kennung']][1],
                      'einheit_id': (plan.get(v['einheit_thema']) or {}).get('id'), 'thema': v['thema'], 'vorgaenger': v['schluessel'], 'grund': v['grund']}
                     for v in vj.get('ausgesetzt', [])]
    fehlt = []
    for p in paare:
        v = vk[p['bb']]
        assert p['alt_kennung'] is None, (p['bb'], 'nur Themen-Aufgaben')
        p['kennung'], nr = vergeben[p['bb']]
        assert nr is not None, p['bb']
        p['nr'] = p['row']['r'] = nr
        live = dict(v['ersetzt']['live'])
        if live_ids is not None: live['id'] = live_ids.get(p['bb'])
        if live.get('id') is None: fehlt.append(p['bb']); live.pop('id', None)
        p['live'] = live
        p['gruppe'] = f'BB8{teil.upper()}'
        arow = lesen(WURZEL / p['datei'])['aufgaben'][p['alt_idx']]
        p['soll_alt'] = {'tipp': arow.get('h'), 'loesungsweg': arow.get('w')}
        p['fb_alt'] = fb_alt_kl7l(p['datei'], p['alt_idx'], arow)        # Themen-Aufgaben: keine Fehlbilder, außer KL7-L hat sie geschrieben
        assert live['einheit_id'] == p['e'] and live['stufe'] == p['s'] and live['pool'] == p['pool'] and live['antworttyp'] == p['y'], p['bb']
        assert p['row']['p'] == p['pool'] == arow['p'] == v['pool_alt'] == v['pool_neu'] == 'uebung', (p['bb'], 'Vorrat alt ≠ neu')
        assert p['row'].get('t') == live.get('teilfaehigkeit'), (p['bb'], 'Teilfähigkeit neu ≠ alt')
        assert p['ao'] == arow['o'] and p['row']['g'] == arow['g'] == 'begruenden' and p['row']['s'] == arow['s'] == 3, p['bb']
    if fehlt and not ohne_kennnummern:
        raise SystemExit(f'BB8{teil.upper()}: {len(fehlt)} von {len(paare)} Kennnummern fehlen ({", ".join(fehlt[:5])}{" …" if len(fehlt) > 5 else ""}). Erst '
                         'kennnummern_lesen/ an der echten Datenbank lesen und in kennnummern.json eintragen – oder ausdrücklich --ohne-kennnummern setzen '
                         '(Probelauf live möglich, Einspielen gesperrt).')
    if not fehlt: assert len({p['live']['id'] for p in paare}) == len(paare), 'Kennnummer doppelt'
    return paare


def fb_alt_kl7l(datei, idx, arow):
    """Alte Fehlbilder einer Themen-Aufgabe, wie KL7-L sie geschrieben hat (tools/kl7l_sql.py: inhalte/plan/luecken-kl7-rs-fehlbilder.json über
    regelbezug_sql.fehlbilder). Betrifft BB8-124 (52855; live gelesen 02.12.: genau diese drei). Sonst []. Das Paket vergleicht feldweise (nicht als Text)."""
    schl = f'T:{Path(datei).stem}#{idx}'
    e = next((x for x in lesen(WURZEL / 'inhalte/plan/luecken-kl7-rs-fehlbilder.json')['aufgaben'] if x['schluessel'] == schl), None)
    if e is None: return []
    gut, weg = R.fehlbilder(e, {k: v for k, v in arow.items() if k not in ('c', 'zahl')})
    assert not weg and gut, (schl, dict(weg))
    return gut


def mit_kennnummern(paare):
    return all('id' in p['live'] for p in paare)


def ersetze(t, alt, neu, anzahl=1):
    assert t.count(alt) == anzahl, (alt[:80], t.count(alt))
    return t.replace(alt, neu)


def paket(paare, teil, probe=False):
    """Das BB3-Paket unter dem Namen BB8A/BB8B mit der Platz-Regel von BB6 (B6.platz_regel); Vorrat alt = neu (uebung)."""
    gross, klein = f'BB8{teil.upper()}', f'bb8{teil}'
    daten_text = json.dumps(paare, ensure_ascii=False, default=str).lower()
    assert 'bb3' not in daten_text and f'${klein}$' not in daten_text
    t = B3.paket(paare, probe)
    t = ersetze(t, '$bbj$::jsonb, null, $bbj${"l": ', '$bbj$::jsonb, null::int, $bbj${"l": ', len(paare))
    t = t.replace('bestand-berichtigung-3/', 'bestand-berichtigung-8/').replace('bestand_berichtigung3_sql.py', 'bestand_berichtigung8_sql.py')
    t = t.replace('BB3', gross).replace('bb3', klein)
    t = ersetze(t, '-- Bestands-Berichtigung 3, Teil 1 (', f'-- Bestands-Berichtigung 8, Hälfte {teil.upper()} (Begründen-Aufgaben ohne Verrat; ')
    t = ersetze(t, 'statement_timeout 170 s (12 Einheiten,\n-- 60 Paare, Fingerabdruck über die ganzen Tabellen; der Live-Probelauf lief unter 120 s, 170 s lässt Reserve)',
                f'statement_timeout 170 s (wie Bestands-Berichtigung 3:\n-- Fingerabdruck über die ganzen Tabellen; dort lief der Live-Probelauf mit 60 Paaren unter 120 s; hier {len(paare)} Paare)')
    t = ersetze(t, 'Gleiches Verfahren wie Bestands-Berichtigung 1/2 (tools/bestand_berichtigung8_sql.py)',
                'Gleiches Verfahren wie Bestands-Berichtigung 6 (tools/bestand_berichtigung8_sql.py; Paket von tools/bestand_berichtigung3_sql.py, Platz-Regel BB6)')
    t = ersetze(t, '-- VORAUSSETZUNG:',
                '-- VORRAT: Jede neue Aufgabe kommt in denselben Vorrat wie die alte (alle uebung, Stufe 3, Denk-Art begruenden); die Zahl freigegebener Aufgaben\n'
                '-- je Einheit/Lernkarte/Vorrat bleibt gleich.\n-- VORAUSSETZUNG:')
    t = B6.platz_regel(t).replace('(BB6)', '(wie BB6)')
    if probe: t = probe_untertransaktion(t, klein)
    assert 'BB3' not in t and 'bb3' not in t and 'BB1' not in t and 'bb1' not in t and t.count(f'${klein}$') == 2 and 'Teil 1' not in t
    return t


XMIN_ALT = "execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using xid_;"
XMIN_NEU = ("execute format('select count(*) from schule.%I x where age(x.xmin) <= 0 and pg_xact_status((pg_current_xact_id()::text::bigint - age(x.xmin))::text::xid8) "
            "= ''in progress''', tab) into cnt;")


def probe_untertransaktion(t, klein='bb8b'):
    """Beide Proben (B seit 02.12., A nach dem Live-Lauf von B; die Einspiel-Pakete bleiben unverändert): (1) Schreibprüfung auch in einer Untertransaktion richtig (der Probelauf darf in einem umschließenden
    EXCEPTION-Block laufen, dann tragen die Zeilen die xid der Untertransaktion, nicht die oberste): gezählt werden Zeilen, deren xmin nicht älter ist als die
    oberste xid dieser Transaktion (age ≤ 0; Untertransaktionen bekommen immer eine größere xid als ihre Eltern) und deren Transaktion noch läuft
    (pg_xact_status = in progress). Zeilen anderer laufender Transaktionen sind nicht sichtbar, abgeschlossene fremde fallen über den Status heraus.
    (2) Abschlussmeldung kurz (unter 600 Zeichen): ohne alte_ids, Trigger-Liste und Grenzen-Text."""
    t = ersetze(t, XMIN_ALT, XMIN_NEU)
    a = t.index("  v_bericht := jsonb_build_object('paare'"); b = t.index("  raise exception 'PROBELAUF bestanden", a)
    kurz = ("  v_bericht := jsonb_build_object('paare', (select count(*) from KLEIN_p), 'neu_eingefuegt', n_neu_ges, 'alte_gesperrt', n_gesperrt, 'schon_berichtigt', n_fertig,\n"
            "    'zurueckgestellt', to_jsonb(zurueck), 'regeln_neu', n_regel_neu, 'fehlbilder_neu', n_fb_neu, 'einheiten_geaendert', (select count(*) from KLEIN_e),\n"
            "    'sollantworten_richtig', n_soll_ok, 'fehlantworten_gueltig_und_falsch', n_fb_ok, 'schreibzeilen_je_tabelle', audit, 'lernkarten_regeln_gleich', true,\n"
            "    'fingerabdruck_unberuehrter_zeilen_gleich', true, 'kennnummern_geprueft', true, 'fehler', 0);\n")
    t = t[:a] + kurz.replace('KLEIN', klein) + t[b:]
    t = ersetze(t, "-- (3) in KEINER Tabelle des Schemas schule steht eine von dieser Transaktion geschriebene Zeile (xmin)",
                "-- (3) in KEINER Tabelle des Schemas schule steht eine von dieser Transaktion (auch einer Untertransaktion: age(xmin) <= 0 und pg_xact_status in progress) geschriebene Zeile")
    return t


def abbildung(paare_je_teil):
    out = {'stand': STAND, 'paket': 'bestand-berichtigung-8',
           'hinweis': 'BB8-… (Arbeitskennung in vorschlag.json) -> endgültige Kennung im Schema der Runde desselben Themas (Themen ohne Runden: eigenes Präfix); '
                      'Platz = Spalte reihenfolge der neuen Aufgabe; Vorgänger = die zu sperrende Themen-Aufgabe. Kennung und Platz setzen BB1–BB7 und BBT1 fort. '
                      'teil a/b = Paket bestand_berichtigung8a/8b. vorgaenger_id_live = vom Projektleiter gelesene Kennnummer (null, solange nicht eingetragen). '
                      'Teil b steht hier erst, wenn seine Einheiten eingetragen sind.',
           'aufgaben': [], 'ausgesetzt': list(RESERVIERT), 'teil_b_offen': None}
    for teil, paare in paare_je_teil.items():
        a = B1.abbildung(paare)['aufgaben']
        for x, p in zip(a, paare):
            x.update(teil=teil, gruppe=p['gruppe'], vorgaenger_id_live=p['live'].get('id'), vorrat_alt='uebung', vorrat_neu='uebung', fehlbilder_alt=len(p['fb_alt']))
        out['aufgaben'] += a
    if 'b' not in paare_je_teil: out['teil_b_offen'] = f'{TEILE["b"]} Paare; Einheit fehlt für {", ".join(einheiten_fehlen("b"))}'
    else: out.pop('teil_b_offen')
    return out


# ---------- Lese-Abfragen (wie BB5/BB6: Suchschlüssel, Einheit null = alle Einheiten) ----------
KN_DIR = BB / 'kennnummern_lesen'
KN_MAX = 4000
KN_MD5 = 'c8ac49120ae1572de0dae41efe96e9f5'      # alle.sql, live gelaufen 02.12. (Koordinator) – nicht neu erzeugen


def _md5(t):
    return None if t is None else hashlib.md5(t.encode('utf-8')).hexdigest()


def _zeile(v):
    er = v['ersetzt']
    alt = lesen(WURZEL / er['datei'])['aufgaben'][er['index_in_datei']]
    return (f"('{v['kennung']}', {er['einheit_id'] if er['einheit_id'] is not None else 'null'}::bigint, {B1.q(v['thema'])}, {B1.q(alt['p'])}, {B1.q(alt['l'])}, {B1.q(alt['y'])}, "
            f"'{_md5(alt['f']['text'])}', {B1.q(_md5(json.dumps(alt['a'], ensure_ascii=False)))}, {B1.q(str(alt['o']['index']))}, "
            f"'{_md5(alt.get('h') or '')}', '{_md5(alt.get('w') or '')}')")


def _abfrage(nr, gesamt, zeilen):
    return f"""-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage {nr} von {gesamt} (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
{',\n'.join(zeilen)}
), t as (
  select p.bb, x.id, x.einheit_id, x.freigegeben, md5(coalesce(x.tipp, '')) = p.mh as tipp_gleich, md5(coalesce(x.loesungsweg, '')) = p.mw as weg_gleich,
         not exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as keine_fb,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as in_vtest
    from p join schule.aufgabe x on (x.einheit_id = p.e or p.e is null and x.einheit_id in (select ee.id from schule.einheit ee join schule.thema h on h.id = ee.thema_id
           where h.schluessel = p.th)) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and md5(x.antworten::text) = p.ma and x.loesung->>'index' = p.lo
)
select p.bb, count(t.id) as treffer, count(t.id) filter (where t.freigegeben) as treffer_frei, min(t.id) filter (where t.freigegeben) as kennnummer,
       min(t.einheit_id) as einheit, bool_and(t.tipp_gleich) as tipp_gleich, bool_and(t.weg_gleich) as weg_gleich, bool_and(t.keine_fb) as keine_fehlbilder,
       bool_or(t.in_vtest) as in_aufgabe_vtest,
       format('"%s": %s,', p.bb, coalesce(case when count(t.id) filter (where t.freigegeben) = 1 then (min(t.id) filter (where t.freigegeben))::text end, 'null')) as eintrag
  from p left join t on t.bb = p.bb group by p.bb order by p.bb collate "C";
"""


def kennnummern_abfragen():
    """EINE Lese-Abfrage für alle Vorgänger (nur SELECT), Ergebnis eine Zeile JSON: {"BB8-001": [id, einheit_id, gesperrt], …}; bei 0 oder mehr als
    einem Treffer statt des Tripels eine Liste aller Treffer ([] = nicht gefunden). gesperrt = not freigegeben."""
    zeilen = [_zeile(v) for v in lesen(BB / 'vorschlag.json')['aufgaben']]
    t = f"""-- Bestands-Berichtigung 8: Kennnummern und Einheiten aller {len(zeilen)} Vorgänger lesen (nur SELECT, eine Ergebniszeile JSON).
-- Je Schlüssel BB8-nnn: [id, einheit_id, gesperrt] bei genau einem Treffer, sonst eine Liste aller Treffer ([] = nicht gefunden).
-- Suche: Einheit (null = Einheiten des Themas th über schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung.
-- Tipp und Lösungsweg werden mit md5 verglichen: weicht einer ab, steht der Schlüssel zusätzlich unter "_abweichend".
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
{',\n'.join(zeilen)}
), t as (
  select p.bb, x.id, x.einheit_id, not x.freigegeben as gesperrt,
         md5(coalesce(x.tipp, '')) = p.mh and md5(coalesce(x.loesungsweg, '')) = p.mw as gleich
    from p join schule.aufgabe x on (x.einheit_id = p.e or p.e is null and x.einheit_id in (select ee.id from schule.einheit ee join schule.thema h on h.id = ee.thema_id
           where h.schluessel = p.th)) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and md5(x.antworten::text) = p.ma and x.loesung->>'index' = p.lo
), j as (
  select p.bb, case when count(t.id) = 1 then jsonb_build_array(min(t.id), min(t.einheit_id), bool_and(t.gesperrt))
                    else coalesce(jsonb_agg(jsonb_build_array(t.id, t.einheit_id, t.gesperrt) order by t.id) filter (where t.id is not null), '[]'::jsonb) end as v,
         bool_and(coalesce(t.gleich, true)) as gleich
    from p left join t on t.bb = p.bb group by p.bb
)
select (jsonb_object_agg(bb, v order by bb) || jsonb_build_object('_abweichend', coalesce(jsonb_agg(bb order by bb) filter (where not gleich), '[]'::jsonb)))::text as ergebnis from j;
"""
    assert B6.nur_lesend(t)
    return [('alle.sql', t)]


def schreiben(dateien, pruefen, weg_ordner=None):
    if pruefen:
        alt = [str(p.relative_to(WURZEL)) for p, t in dateien if not p.exists() or p.read_text(encoding='utf-8') != t]
        if weg_ordner and weg_ordner.exists():
            alt += [str(p.relative_to(WURZEL)) for p in weg_ordner.glob('*.sql') if p not in {q for q, _ in dateien}]
        if alt: print('nicht auf dem Stand:', ', '.join(alt), file=sys.stderr); sys.exit(1)
        print('OK'); return
    if weg_ordner:
        weg_ordner.mkdir(parents=True, exist_ok=True)
        for p in weg_ordner.glob('*.sql'):
            if p not in {q for q, _ in dateien}: p.unlink()
    print('| Datei | Bytes | md5 |\n|---|---|---|')
    for p, t in dateien:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding='utf-8')
        print(f'| `{p.relative_to(WURZEL)}` | {len(t.encode("utf-8"))} | `{md5(t)}` |')


def pakete(teil, paare):
    return [(f'bestand_berichtigung8{teil}_probe.sql', paket(paare, teil, True)), (f'bestand_berichtigung8{teil}_einspielen.sql', paket(paare, teil, False))]


def pruefe_paket_text(n, t):
    assert len(t.encode('utf-8')) < 1_500_000 and not re.search(r'^\s*\\', t, re.M) and not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I), n
    assert not re.search(r'^\s*(drop|delete|truncate)\s', t, re.M | re.I) and not re.search(r'\b(delete\s+from|drop\s+(table|function|trigger))\s+schule', t, re.I), n


def uebersicht(teil, paare):
    print(f'BB8{teil.upper()}: {len(paare)} Paare, Fehlbilder {sum(len(p["fb"]) for p in paare)}, Regeln {sum(1 for p in paare if p["regel"])}, '
          f'Einheiten {len({p["e"] for p in paare})}; Kennnummern {"eingetragen" if mit_kennnummern(paare) else "FEHLEN"}')
    for p in paare:
        print(f'{p["bb"]:8} -> {p["kennung"]:9} Einheit {p["e"]!s:>4} Platz {p["nr"]:>6}  {p["l"]:20} {p["datei"].split("/")[-1][:-5]} [{p["alt_idx"]}]  live-id {p["live"].get("id")}')


def main():
    teil = sys.argv[sys.argv.index('--teil') + 1] if '--teil' in sys.argv else 'a'
    assert teil in TEILE
    if '--kennnummern-sql' in sys.argv and '--pruefen' in sys.argv:
        ok = md5((KN_DIR / 'alle.sql').read_text(encoding='utf-8')) == KN_MD5 and [p.name for p in KN_DIR.glob('*.sql')] == ['alle.sql']
        print('OK' if ok else 'kennnummern_lesen/alle.sql verändert (md5 ≠ live gelaufene Fassung)'); sys.exit(0 if ok else 1)
    if '--kennnummern-sql' in sys.argv:
        raise SystemExit('alle.sql ist live gelaufen (02.12.) und wird nicht neu erzeugt; --kennnummern-sql --pruefen prüft die md5.')
        d = [(KN_DIR / n, t) for n, t in kennnummern_abfragen()]
        if '--schreiben' in sys.argv or '--pruefen' in sys.argv: schreiben(d, '--pruefen' in sys.argv, KN_DIR)
        else: print('\n'.join(t for _, t in d), end='')
        return
    ohne = '--ohne-kennnummern' in sys.argv
    if '--pakete' in sys.argv or '--sql' in sys.argv:
        paare = daten(teil, ohne_kennnummern=ohne)
        if '--sql' in sys.argv:
            print(paket(paare, teil, '--probe' in sys.argv), end=''); return
        out = pakete(teil, paare)
        for n, t in out: pruefe_paket_text(n, t)
        je_teil = {teil: paare}
        anderer = 'b' if teil == 'a' else 'a'
        if not einheiten_fehlen(anderer): je_teil[anderer] = daten(anderer, ohne_kennnummern=True)
        je_teil = dict(sorted(je_teil.items()))
        abb = json.dumps(abbildung(je_teil), ensure_ascii=False, indent=1) + '\n'
        schreiben([(AUS / n, t) for n, t in out] + [(BB / 'abbildung.json', abb)], '--pruefen' in sys.argv)
        return
    uebersicht(teil, daten(teil, ohne_kennnummern=ohne))


if __name__ == '__main__':
    main()
