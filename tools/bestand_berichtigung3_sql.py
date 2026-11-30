#!/usr/bin/env python3
"""Einspiel-Paket für Bestands-Berichtigung 3, Teil 1 (60 berichtigte Aufgaben, inhalte/mathe-profi/bestand-berichtigung-3/vorschlag.json).

Aufruf:  python3 -I tools/bestand_berichtigung3_sql.py [--ohne-kennnummern]                 -> Übersicht (BB3-… -> endgültige Kennung, Platz, Zählungen)
         python3 -I tools/bestand_berichtigung3_sql.py --sql [--probe] [--ohne-kennnummern]   -> Paket nach stdout
         python3 -I tools/bestand_berichtigung3_sql.py --pakete [--ohne-kennnummern]          -> schreibt tools/tests/aus/bestand_berichtigung3_{probe,einspielen}.sql,
                                                                                               abbildung.json und kennnummern_lesen.sql, druckt Größe/md5
         python3 -I tools/bestand_berichtigung3_sql.py --pakete --pruefen [--ohne-kennnummern] -> schreibt nichts; Rückgabe 1, wenn die Dateien nicht dem Stand entsprechen
         python3 -I tools/bestand_berichtigung3_sql.py --kennnummern-sql                       -> kennnummern_lesen.sql nach stdout (nur SELECT)

KENNNUMMERN: Solange in inhalte/mathe-profi/bestand-berichtigung-3/kennnummern.json eine Kennnummer fehlt, bricht der Erzeuger ab – außer mit
--ohne-kennnummern. Dann fehlt im Paket die Kennnummer-Probe (die Erkennung über den vollständigen Inhalt bleibt), und das Einspiel-Paket
verweigert die Arbeit, solange in derselben Transaktion nicht bb3.ohne_kennnummern = 'ja' gesetzt ist (nur für den Test am Nachbau). Der Probelauf
läuft auch ohne Kennnummern und meldet im Bericht unter alte_ids die über den Inhalt erkannten Vorgänger (zweite Quelle neben kennnummern_lesen.sql).
Sind alle 60 eingetragen: bauen.py, dann --pakete ohne Schalter; das Paket verlangt dann je Paar die Kennnummer (Zeile da, erwarteter Stand, erkannte
alte Aufgabe = diese Kennnummer).

NICHT AUSFÜHREN ohne den ausdrücklichen Satz des Nutzers. Das Paket ändert nichts an App-Code, Kinder-Lernständen oder Quelldateien.
Gleiches Verfahren wie Bestands-Berichtigung 1 und 2: tools/bestand_berichtigung1_sql.py wird NUR importiert (nicht geändert); hier kommt dazu:
  * Kennungen und Plätze setzen die Vergabe von BB1 und BB2 fort (auch frei gegenüber den Kennungen und Plätzen der vtest-Pakete).
  * Inhaltsprobe je Paar (immer): die über Einheit, Vorrat, Lernkarte, Antworttyp, Frage-JSON, Antworten, Lösung (bei Runden-Aufgaben Platz) erkannte alte
    Aufgabe muss auch Tipp, Lösungsweg und genau die alten Fehlbilder haben, ihr Platz darf von keiner anderen Aufgabe belegt sein; Gegenprobe Einheit,
    Stufe, Vorrat, Antworttyp, Teilfähigkeit (und Kennnummer, sobald eingetragen). Jede Abweichung = Abbruch, kein Paar wird übersprungen.
  * Kennnummer-Probe (sobald eingetragen) vor der Erkennung, wie BB2.
  * Zählprüfungen am Ende: neu = gesperrt, Regeln und Fehlbilder = Soll der neu eingefügten Paare, neu + fertig + zurückgestellt = alle.
Die Ergänzungen werden als Textersetzungen in das BB1-Paket eingesetzt; jede Ersetzung muss genau einmal treffen (sonst bricht der Bau ab).
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import bestand_berichtigung1_sql as B1  # noqa: E402
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import nf_einspielen as NF  # noqa: E402
import vtest_s_einspielen as VS  # noqa: E402
import regelbezug_sql as R  # noqa: E402

BB = WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-3'
BB2 = WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-2'
AUS = WURZEL / 'tools/tests/aus'
STAND = '2026-11-29'
# Themen-Aufgaben ohne Kennung: Präfix der Hauptrunde desselben Themas (wie BB1 K5A/K6 und BB2 K8)
PRAEFIX_THEMEN = {'gleichungen.bruch': 'K8', 'terme.bruchterme': 'K8', 'terme.umformen': 'K8', 'zahlen.rechengesetze': 'K5A',
                  'abbildungen.aehnlichkeit': 'K9B', 'geometrie.kreis': 'K7', 'gleichungen.ungleichungen': 'A4',
                  'messen.koerper_darstellung': 'K5A', 'stochastik.verknuepft': 'K9A'}
N_PAARE = 60


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def vtest_s_soll():
    """Soll-md5 (prosrc) der drei Freigabe-Funktionen im Stand NACH VTEST-S (supabase/migrations/20261212_vtest_s.sql) und die Prüfung,
    dass VTEST-S den NF-S-Text nur ergänzt (neuer Text = NF-S-Text + Einfügungen; jeder Freigabefilter „a.freigegeben“ von NF-S bleibt)."""
    paare = (('schule.test_starten_intern(bigint, jsonb)', NF.tsi_neu, VS.tsi_neu, VS.TSI_EIN),
             ('schule.nachtest_auswahl(bigint, bigint, text, integer)', NF.auswahl_neu, VS.na_neu, VS.NA_EIN),
             ('schule.nachtest_stand(bigint, bigint)', NF.stand_neu, VS.ns_neu, VS.NS_EIN))
    soll = {}
    for sig, nf, neu, ein in paare:
        alt_t, neu_t = nf(), neu()
        assert VS.einfuegen(alt_t, ein) == neu_t and neu_t.count('a.freigegeben') >= alt_t.count('a.freigegeben') >= 1, sig
        soll[sig] = (md5(alt_t), md5(neu_t))
    gs = {g[0]: md5(g[4]()) for g in VS.GEAENDERT}
    assert all(gs[sig] == n for sig, (_, n) in soll.items()), 'VTEST-S-Fassung weicht von vtest_s_einspielen.GEAENDERT ab'
    return soll


def fremde_kennungen():
    """Kennungen, die schon vergeben sind: Runden (Repo), BB1, BB2, vtest-Ordner (inhalte/mathe-profi/vtest-*/*.json)."""
    k = set(R.repo_eintraege())
    for p in (B1.BB / 'abbildung.json', BB2 / 'abbildung.json'):
        k |= {a['kennung_neu'] for a in json.loads(p.read_text(encoding='utf-8'))['aufgaben']}
    for p in sorted((WURZEL / 'inhalte/mathe-profi').glob('vtest-*/**/*.json')):
        try: d = json.loads(p.read_text(encoding='utf-8'))
        except ValueError: continue
        for e in (d.get('aufgaben') or []) if isinstance(d, dict) else []:
            if isinstance(e, dict) and e.get('kennung'): k.add(e['kennung'])
    return k


def fremde_plaetze():
    """(Einheit, Platz) der Pakete BB1/BB2 und Plätze („r“) aller übrigen Pakete in tools/tests/aus (vtest u. a.; Einheit unbekannt -> nur Platz)."""
    ep = set()
    for p in (B1.BB / 'abbildung.json', BB2 / 'abbildung.json'):
        ep |= {(a['einheit_id'], a['platz_neu']) for a in json.loads(p.read_text(encoding='utf-8'))['aufgaben']}
    nur_r = set()
    for p in sorted(AUS.glob('*.sql')):
        if p.name.startswith('bestand_berichtigung3_'): continue
        nur_r |= {int(x) for x in re.findall(r'"r": (\d+)', p.read_text(encoding='utf-8'))}
    return ep, nur_r


def daten(ohne_kennnummern=False, live_ids=None):
    """Paare wie B1.daten (dieselben Prüfungen der Zuordnung); Kennung/Platz im Anschluss an BB1/BB2; live, erwarteter Stand der alten Aufgabe.
    live_ids (nur Test): {bb: id} ersetzt die Kennnummern aus vorschlag.json."""
    alt_bb, alt_tp = B1.BB, dict(B1.THEMEN_PRAEFIX)
    try:
        B1.BB = BB
        B1.THEMEN_PRAEFIX.update(PRAEFIX_THEMEN)
        paare = B1.daten()
    finally:
        B1.BB = alt_bb
        B1.THEMEN_PRAEFIX.clear(); B1.THEMEN_PRAEFIX.update(alt_tp)
    assert len(paare) == N_PAARE, len(paare)
    vs = {v['kennung']: v for v in json.loads((BB / 'vorschlag.json').read_text(encoding='utf-8'))['aufgaben']}
    bb_ab = [a for p in (B1.BB, BB2) for a in json.loads((p / 'abbildung.json').read_text(encoding='utf-8'))['aufgaben']]
    plan = json.loads((WURZEL / 'inhalte/plan/rollend-einheiten.json').read_text(encoding='utf-8'))['einheiten']
    belegt = fremde_kennungen()
    nummer = {}
    for k in belegt:
        m = re.match(r'^([A-Z0-9]+)-V(\d+)$', k)
        if m: nummer[m.group(1)] = max(nummer.get(m.group(1), 0), int(m.group(2)))
    ep, nur_r = fremde_plaetze()
    aus_, _ = R.eingespielt()
    rep_ = R.repo_eintraege()
    platz = {}
    for a in bb_ab: platz[a['einheit_id']] = max(platz.get(a['einheit_id'], 0), a['platz_neu'])
    fehlt = []
    for p in paare:
        v = vs[p['bb']]
        praefix = p['kennung'].split('-V')[0]
        nummer[praefix] = nummer.get(praefix, 0) + 1
        p['kennung'] = f'{praefix}-V{nummer[praefix]:03d}'
        assert p['kennung'] not in belegt; belegt.add(p['kennung'])
        e = p['e']
        platz[e] = max(platz.get(e, 0), plan[p['thema']]['max_r'] + B1.BLOCK) + 1
        while platz[e] in nur_r or (e, platz[e]) in ep or (e, platz[e]) in aus_: platz[e] += 1
        p['nr'] = p['row']['r'] = platz[e]
        live = dict(v['ersetzt']['live'])
        if live_ids is not None: live['id'] = live_ids.get(p['bb'])
        if live.get('id') is None:
            fehlt.append(p['bb']); live.pop('id', None)
        p['live'] = live
        p['gruppe'] = v['gruppe']
        # erwarteter Stand der alten Aufgabe (so, wie sie eingespielt wurde): Tipp, Lösungsweg, alte Fehlbilder
        if p['alt_kennung']:
            arow = aus_[(e, p['ar'])]
            fb_alt, weg = R.fehlbilder(rep_[p['alt_kennung']], arow)        # dieselbe Regel wie beim Nachtrag rb_nachtrag_r*.sql
            assert not weg and arow['f'] == p['af'], p['bb']
        else:
            arow = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
            fb_alt = []                                                    # Themen-Aufgaben: keine Fehlbilder geschrieben
        p['soll_alt'] = {'tipp': arow.get('h'), 'loesungsweg': arow.get('w')}
        p['fb_alt'] = fb_alt
        assert live['einheit_id'] == e and live['stufe'] == p['s'] and live['pool'] == p['pool'] and live['antworttyp'] == p['y'], p['bb']
        assert p['row'].get('t') == live.get('teilfaehigkeit'), (p['bb'], 'Teilfähigkeit neu ≠ alt')
    if fehlt and not ohne_kennnummern:
        raise SystemExit(f'BB3: {len(fehlt)} von {len(paare)} Kennnummern fehlen ({", ".join(fehlt[:5])}{" …" if len(fehlt) > 5 else ""}). Erst mit '
                         'inhalte/mathe-profi/bestand-berichtigung-3/kennnummern_lesen.sql an der echten Datenbank lesen, in kennnummern.json eintragen und '
                         'bauen.py laufen lassen – oder ausdrücklich --ohne-kennnummern setzen (Paket ohne Kennnummer-Probe, Einspielen gesperrt).')
    if not fehlt: assert len({p['live']['id'] for p in paare}) == len(paare), 'Kennnummer doppelt'
    return paare


def mit_kennnummern(paare):
    return all('id' in p['live'] for p in paare)


def abbildung(paare):
    a = B1.abbildung(paare)
    a.update(stand=STAND, paket='bestand-berichtigung-3',
             hinweis=a['hinweis'].replace('BB1-', 'BB3-') + ' Kennung und Platz setzen die Vergabe von BB1 und BB2 fort. vorgaenger_id_live = vom Projektleiter an der '
                     'echten Datenbank gelesene Kennnummer (null, solange nicht eingetragen).')
    for x, p in zip(a['aufgaben'], paare):
        x['gruppe'] = p['gruppe']
        x['vorgaenger_id_live'] = p['live'].get('id')
        x['fehlbilder_alt'] = len(p['fb_alt'])
    return a


def ersetze(t, alt, neu, anzahl=1):
    assert t.count(alt) == anzahl, (alt[:80], t.count(alt))
    return t.replace(alt, neu)


def paket(paare, probe=False):
    mk = mit_kennnummern(paare)
    t = B1.paket(paare, probe)
    daten_text = json.dumps([{k: v for k, v in p.items()} for p in paare], ensure_ascii=False, default=str).lower()
    assert 'bb1' not in daten_text and '$bb3$' not in daten_text      # die Umbenennung trifft nur den Paket-Rahmen, nie Aufgabendaten
    t = t.replace('BB1', 'BB3').replace('bb1', 'bb3').replace('bestand-berichtigung-1/einspielen.md', 'bestand-berichtigung-3/README.md')
    t = ersetze(t, '-- Bestands-Berichtigung 1 (', '-- Bestands-Berichtigung 3, Teil 1 (')
    n_fb = sum(len(p['fb']) for p in paare)
    kopf = (f'-- Gleiches Verfahren wie Bestands-Berichtigung 1/2 (tools/bestand_berichtigung3_sql.py). Alle {len(paare)} Paare sind Pflicht, keins wird übersprungen.\n'
            '-- Inhaltsprobe je Paar: die über Einheit, Vorrat, Lernkarte, Antworttyp, Frage-JSON, Antworten, Lösung (Runden-Aufgaben: Platz) erkannte alte Aufgabe muss\n'
            '-- auch Tipp, Lösungsweg und genau die alten Fehlbilder haben, ihr Platz darf nicht doppelt belegt sein; Gegenprobe Einheit/Stufe/Vorrat/Antworttyp/Teilfähigkeit'
            + (' und Kennnummer.\n' if mk else '.\n'))
    if mk:
        kopf += ('-- Kennnummer-Probe je Paar vor der Erkennung: die Zeile mit der live gelesenen Kennnummer muss da sein und den erwarteten Stand haben.\n')
    else:
        kopf += ('-- OHNE KENNNUMMERN GEBAUT: keine Kennnummer-Probe. '
                 + ('Dieser Probelauf darf an der echten Datenbank laufen (rollt zurück) und meldet unter alte_ids die erkannten Vorgänger.\n' if probe else
                    'Dieses Einspiel-Paket bricht ab, solange bb3.ohne_kennnummern nicht \'ja\' ist (nur Test am Nachbau) – NICHT live verwenden.\n'))
    kopf += ('-- ALLE ODER KEINS (Urteil 1264): ein offener Verweis (Mischkarte, laufende Testsitzung, falscher 1. Anlauf ohne Folgeversuch) auf eine alte Aufgabe\n'
             '-- bricht den GANZEN Lauf ab (Meldung nennt Paar und Verweis); „zurueckgestellt“ im Bericht ist darum immer []. statement_timeout 170 s (12 Einheiten,\n'
             '-- 60 Paare, Fingerabdruck über die ganzen Tabellen; der Live-Probelauf lief unter 120 s, 170 s lässt Reserve), lock_timeout 3 s.\n')
    kopf += ('-- Zählprüfungen am Ende: neu = gesperrt, Regeln/Fehlbilder = Soll, neu + fertig + zurückgestellt = alle Paare.\n'
             '-- BETRIEB: in einer Lernpause, EIN Transaktionsaufruf (die ganze Datei), keine parallelen Inhaltsimporte. Erwarteter Bericht am Live-Stand:\n'
             f'-- neu_eingefuegt {len(paare)}, alte_gesperrt {len(paare)}, regeln_neu {sum(1 for p in paare if p["regel"])}, fehlbilder_neu {n_fb}, '
             f'einheiten_geaendert {len({p["e"] for p in paare})}, zurueckgestellt [] (zweiter Lauf: schon_berichtigt {len(paare)}).\n'
             '-- VORAUSSETZUNG:')
    t = ersetze(t, '-- VORAUSSETZUNG:', kopf)
    t = ersetze(t, "set_config('statement_timeout', '120s', true)", "set_config('statement_timeout', '170s', true)")
    t = ersetze(t, "  select count(*) into n_neu_ges from bb3_p where zustand = 'neu';\n",
                "  -- ALLE ODER KEINS (Urteil 1264): ein offener Verweis auf eine alte Aufgabe bricht den ganzen Lauf ab, kein Teillauf\n"
                "  if array_length(zurueck, 1) > 0 then raise exception 'BB3 ABBRUCH, alles zurückgerollt: offener Verweis – es werden alle % Paare oder keins berichtigt. "
                "Lernpause abwarten und nochmals ausführen. Betroffen: %', (select count(*) from bb3_p), array_to_string(zurueck, ' | '); end if;\n"
                "  select count(*) into n_neu_ges from bb3_p where zustand = 'neu';\n")
    t = ersetze(t, 'declare z record;', "declare n_soll_regel int; n_soll_fb int; zw record; ka schule.aufgabe; z record;")
    for sig, (alt_m, neu_m) in vtest_s_soll().items():
        t = ersetze(t, f"to_regprocedure('{sig}'))) <> '{alt_m}'", f"to_regprocedure('{sig}'))) is distinct from '{neu_m}'")
    t = ersetze(t, "    raise exception 'BB3 ABBRUCH: erst NF-S einspielen (nachtest_auswahl, nachtest_stand und test_starten_intern müssen exakt die neue Fassung mit Freigabefilter haben)'; end if;\n",
                "    raise exception 'BB3 ABBRUCH: erst VTEST-S einspielen (nachtest_auswahl, nachtest_stand und test_starten_intern müssen exakt die Fassung NACH NF-S und VTEST-S haben, "
                "mit Freigabefilter; der reine NF-S-Stand gilt nicht mehr)'; end if;\n"
                "  if to_regclass('schule.aufgabe_vtest') is null then raise exception 'BB3 ABBRUCH: Tabelle schule.aufgabe_vtest fehlt (erst VTEST-S einspielen)'; end if;\n")
    t = ersetze(t, "-- VORAUSSETZUNG: NF-S (nachtest_auswahl/nachtest_stand/test_starten_intern nur mit freigegebenen Aufgaben, tools/tests/aus/nf_s_einspielen.sql) ist eingespielt – sonst Abbruch.",
                "-- VORAUSSETZUNG: NF-S UND VTEST-S (supabase/migrations/20261212_vtest_s.sql) eingespielt: test_starten_intern, nachtest_auswahl, nachtest_stand exakt in der VTEST-S-Fassung\n"
                "-- (nur freigegebene Aufgaben, auch im Verstehens-Modus), Tabelle schule.aufgabe_vtest vorhanden – sonst Abbruch. Der reine NF-S-Stand wird nicht mehr angenommen.\n"
                "-- Keiner der Vorgänger darf in schule.aufgabe_vtest stehen (aufgabe_id oder ersetzt_test); aufgabe_vtest ist im Fingerabdruck (unverändert) und in der Schreibprüfung.")
    t = ersetze(t, "(select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x)];",
                "(select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),\n"
                "                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x)];")
    t = ersetze(t, "from schule.aufgabe_fehlbild x where x.aufgabe_id not in (select neu_id from bb3_p where zustand = 'neu'))];",
                "from schule.aufgabe_fehlbild x where x.aufgabe_id not in (select neu_id from bb3_p where zustand = 'neu')),\n"
                "                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x)];")
    t = ersetze(t, "Fingerabdruck der unberührten Zeilen (aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild) hat sich geändert",
                "Fingerabdruck der unberührten Zeilen (aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest) hat sich geändert")
    if not mk and not probe:
        t = ersetze(t, "begin\n  -- Voraussetzungen (RB-S, FT-S, NF-S, Karten-Funktionen, Tabellen)\n",
                    "begin\n  if coalesce(current_setting('bb3.ohne_kennnummern', true), '') <> 'ja' then\n"
                    "    raise exception 'BB3 ABBRUCH: Paket OHNE Kennnummern gebaut – erst kennnummern_lesen.sql an der echten Datenbank, Nummern in kennnummern.json, "
                    "dann bauen.py und tools/bestand_berichtigung3_sql.py --pakete'; end if;\n"
                    "  -- Voraussetzungen (RB-S, FT-S, NF-S, Karten-Funktionen, Tabellen)\n")
    zus = ',\n'.join(f"    ({B1.q(p['bb'])}, {B1.j(p['live'])}, {B1.q(p['alt_kennung'] or 'Themen-Aufgabe')}, {B1.j(p['soll_alt'])}, {B1.j(p['fb_alt'])})" for p in paare)
    t = ersetze(t, '  ) x(bb, k, e, pool, l, y, af, aa, ao, ar, nrow, nr, nf, na, regel, fb);\n',
                '  ) x(bb, k, e, pool, l, y, af, aa, ao, ar, nrow, nr, nf, na, regel, fb);\n'
                '  create temp table bb3_z on commit drop as select x.* from (values\n' + zus + '\n  ) x(bb, live, vorgaenger, soll_alt, fb_alt);\n'
                "  if (select count(*) from bb3_z) <> (select count(*) from bb3_p) or exists (select 1 from bb3_p p where not exists (select 1 from bb3_z w where w.bb = p.bb)) then\n"
                "    raise exception 'BB3 ABBRUCH: Zusatzdaten (Kennnummer/erwarteter Stand) passen nicht zu den Paaren'; end if;\n")
    # Kennnummer-Probe vor der Erkennung (nur wenn eingetragen)
    probe_k = ("    -- Kennnummer-Probe: Zeile mit der live gelesenen Kennnummer, erwarteter Stand, alter Platz eindeutig\n"
               "    if zw.live ? 'id' then\n"
               "    select * into ka from schule.aufgabe where id = (zw.live->>'id')::bigint;\n"
               "    if ka.id is null then fehler := fehler || format('%s: Kennnummer %s (%s) nicht vorhanden', z.bb, zw.live->>'id', zw.vorgaenger); continue; end if;\n"
               "    d := concat_ws(', ', case when ka.einheit_id is distinct from z.e then 'Einheit' end, case when ka.pool is distinct from z.pool then 'Vorrat' end,\n"
               "      case when ka.variante_gruppe is distinct from z.l then 'Lernkarte' end, case when ka.antworttyp is distinct from z.y then 'Antworttyp' end,\n"
               "      case when ka.frage is distinct from z.af then 'Frage' end, case when ka.antworten is distinct from z.aa then 'Antworten' end,\n"
               "      case when ka.loesung is distinct from z.ao then 'Lösung' end, case when ka.tipp is distinct from zw.soll_alt->>'tipp' then 'Tipp' end,\n"
               "      case when ka.loesungsweg is distinct from zw.soll_alt->>'loesungsweg' then 'Lösungsweg' end,\n"
               "      case when z.ar is not null and ka.reihenfolge is distinct from z.ar then 'Platz' end,\n"
               "      case when (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = ka.id) <> jsonb_array_length(zw.fb_alt)\n"
               "             or exists (select 1 from jsonb_array_elements(zw.fb_alt) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = ka.id\n"
               "               and x.nr = (y->>'nr')::smallint and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel)\n"
               "               is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel'))) then 'alte Fehlbilder' end);\n"
               "    if d <> '' then fehler := fehler || format('%s: Kennnummer %s (%s) hat nicht den erwarteten Stand, abweichend: %s', z.bb, ka.id, zw.vorgaenger, d); continue; end if;\n"
               "    end if;\n")
    t = ersetze(t, "  for z in select * from bb3_p order by bb collate \"C\" loop\n    select count(*), min(x.id) into n_alt, cnt from schule.aufgabe x\n",
                "  for z in select * from bb3_p order by bb collate \"C\" loop\n"
                "    select w.* into zw from bb3_z w where w.bb = z.bb;\n" + probe_k +
                "    select count(*), min(x.id) into n_alt, cnt from schule.aufgabe x\n")
    # Inhaltsprobe und Gegenprobe der über den Inhalt erkannten alten Aufgabe (immer)
    t = ersetze(t, "    select * into neu from schule.aufgabe where id = (select neu_id from bb3_p where bb = z.bb);\n",
                "    select * into neu from schule.aufgabe where id = (select neu_id from bb3_p where bb = z.bb);\n"
                "    if n_alt = 1 then\n"
                "      d := concat_ws(', ', case when alt.tipp is distinct from zw.soll_alt->>'tipp' then 'Tipp' end,\n"
                "        case when alt.loesungsweg is distinct from zw.soll_alt->>'loesungsweg' then 'Lösungsweg' end,\n"
                "        case when (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = alt.id) <> jsonb_array_length(zw.fb_alt)\n"
                "               or exists (select 1 from jsonb_array_elements(zw.fb_alt) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = alt.id\n"
                "                 and x.nr = (y->>'nr')::smallint and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel)\n"
                "                 is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel'))) then 'alte Fehlbilder' end,\n"
                "        case when exists (select 1 from schule.aufgabe x where x.einheit_id = alt.einheit_id and x.reihenfolge = alt.reihenfolge and x.id <> alt.id) then 'alter Platz doppelt belegt' end);\n"
                "      if d <> '' then fehler := fehler || format('%s: alte Aufgabe %s (%s) über den Inhalt erkannt, aber abweichend: %s', z.bb, alt.id, zw.vorgaenger, d); continue; end if;\n"
                "      if exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = alt.id or k.ersetzt_test = alt.id) then\n"
                "        fehler := fehler || format('%s: alte Aufgabe %s (%s) steht in schule.aufgabe_vtest (als neue Verstehens-Aufgabe oder als ersetzte Test-Aufgabe) – nicht sperren, erst klären', z.bb, alt.id, zw.vorgaenger); continue; end if;\n"
                "      if exists (select 1 from jsonb_each_text(zw.live) g where (to_jsonb(alt)->>g.key) is distinct from g.value) then\n"
                "        fehler := fehler || format('%s: alte Aufgabe %s über den Inhalt erkannt, weicht aber von der Gegenprobe ab (erwartet %s, gefunden %s)', z.bb, alt.id,\n"
                "          zw.live::text, (select jsonb_object_agg(g.key, to_jsonb(alt)->g.key)::text from jsonb_each(zw.live) g)); continue; end if;\n"
                "    end if;\n")
    # Zählprüfungen am Ende (vor dem Bericht)
    t = ersetze(t, "  v_bericht := jsonb_build_object('paare', (select count(*) from bb3_p),",
                "  select coalesce(sum(case when regel is not null then 1 else 0 end), 0), coalesce(sum(jsonb_array_length(fb)), 0) into n_soll_regel, n_soll_fb from bb3_p where zustand = 'neu';\n"
                "  if n_gesperrt <> n_neu_ges then fehler := fehler || format('Zählprüfung: %s neu eingefügt, aber %s alte gesperrt', n_neu_ges, n_gesperrt); end if;\n"
                "  if n_regel_neu <> n_soll_regel or n_fb_neu <> n_soll_fb then fehler := fehler || format('Zählprüfung: Regeln %s (Soll %s), Fehlbilder %s (Soll %s)', n_regel_neu, n_soll_regel, n_fb_neu, n_soll_fb); end if;\n"
                "  if n_neu_ges + n_fertig + coalesce(array_length(zurueck, 1), 0) <> (select count(*) from bb3_p)\n"
                "     or exists (select 1 from bb3_p where zustand is distinct from 'neu' and zustand is distinct from 'fertig' and zustand is distinct from 'zurueckgestellt') then\n"
                "    fehler := fehler || 'Zählprüfung: Zustände der Paare ergeben nicht die Gesamtzahl'::text; end if;\n"
                "  if array_length(fehler, 1) > 0 then raise exception 'BB3 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;\n"
                "  v_bericht := jsonb_build_object('paare', (select count(*) from bb3_p),")
    t = ersetze(t, "    'fehler', 0);\n", f"    'kennnummern_geprueft', {'true' if mk else 'false'}, 'alte_ids', (select jsonb_object_agg(bb, alt_id order by bb) from bb3_p), 'fehler', 0);\n")
    assert 'BB1' not in t and 'bb1' not in t and t.count('$bb3$') == 2
    return t


def kennnummern_sql(paare):
    """Nur lesend: je Paar die über den Inhalt erkannte alte Aufgabe (Kennnummer) und ob Tipp, Lösungsweg, alte Fehlbilder dem erwarteten Stand entsprechen."""
    werte = ',\n'.join(f"  ({B1.q(p['bb'])}, {p['e']}, {B1.q(p['pool'])}, {B1.q(p['l'])}, {B1.q(p['y'])}, {B1.j(p['af'])}, {B1.jn(p['aa'])}, {B1.j(p['ao'])}, "
                       f"{'null::int' if p['ar'] is None else p['ar']}, {B1.j(p['soll_alt'])}, {B1.j(p['fb_alt'])})" for p in paare)
    return f"""-- Bestands-Berichtigung 3, Teil 1: Kennnummern der {len(paare)} Vorgänger an der echten Datenbank LESEN (nur SELECT, schreibt nichts).
-- Erzeugt mit tools/bestand_berichtigung3_sql.py --pakete. Ergebnis je Paar eine Zeile:
--   treffer = Zahl der Aufgaben mit genau diesem Inhalt (Einheit, Vorrat, Lernkarte, Antworttyp, Frage-JSON, Antworten, Lösung; Runden-Aufgaben: Platz) – erwartet 1;
--   kennnummer = schule.aufgabe.id; freigegeben (erwartet true); tipp_gleich, weg_gleich, fehlbilder_gleich (erwartet true); eintrag = Zeile für kennnummern.json.
-- Nur Zeilen mit treffer = 1 und allen drei Gleich-Spalten true eintragen; sonst die Zeile an den Helfer geben (nicht von Hand berichtigen).
with p(bb, e, pool, l, y, af, aa, ao, ar, soll, fb_alt) as (values
{werte}
), t as (
  select p.bb, x.id, x.freigegeben, x.stufe,
         x.tipp is not distinct from p.soll->>'tipp' as tipp_gleich, x.loesungsweg is not distinct from p.soll->>'loesungsweg' as weg_gleich,
         (select count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) = jsonb_array_length(p.fb_alt)
           and not exists (select 1 from jsonb_array_elements(p.fb_alt) fbe where not exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id
             and f.nr = (fbe->>'nr')::smallint and (f.art, f.luecke, f.wert, f.beschreibung, f.fehlbild, f.regel)
             is not distinct from (fbe->>'art', (fbe->>'luecke')::smallint, fbe->>'wert', fbe->>'text', fbe->>'fehlbild', fbe->>'regel'))) as fehlbilder_gleich
    from p join schule.aufgabe x on x.einheit_id = p.e and x.pool is not distinct from p.pool and x.variante_gruppe is not distinct from p.l
     and x.antworttyp is not distinct from p.y and x.frage is not distinct from p.af and x.antworten is not distinct from p.aa and x.loesung is not distinct from p.ao
     and (p.ar is null or x.reihenfolge is not distinct from p.ar)
)
select p.bb, count(t.id) as treffer, min(t.id) as kennnummer, bool_and(t.freigegeben) as freigegeben, bool_and(t.tipp_gleich) as tipp_gleich,
       bool_and(t.weg_gleich) as weg_gleich, bool_and(t.fehlbilder_gleich) as fehlbilder_gleich,
       format('"%s": %s,', p.bb, coalesce(case when count(t.id) = 1 then min(t.id)::text end, 'null')) as eintrag
  from p left join t on t.bb = p.bb group by p.bb order by p.bb collate "C";
"""


def uebersicht(paare):
    print(f'{len(paare)} Paare (alle Pflicht; A {sum(p["gruppe"] == "A" for p in paare)}, B {sum(p["gruppe"] == "B" for p in paare)}, '
          f'C {sum(p["gruppe"] == "C" for p in paare)}); Regeln {sum(1 for p in paare if p["regel"])}, Fehlbilder {sum(len(p["fb"]) for p in paare)}, '
          f'Einheiten {len({p["e"] for p in paare})}; Kennnummern {"eingetragen" if mit_kennnummern(paare) else "FEHLEN"}')
    for p in paare:
        print(f'{p["bb"]:7} -> {p["kennung"]:9} Einheit {p["e"]:>3} Platz {p["nr"]:>6}  Vorrat {p["pool"]:9} {p["l"]:18} '
              f'Vorgänger {p["alt_kennung"] or "(Themen-Aufgabe)":16} Platz alt {p["ar"]}  live-id {p["live"].get("id")}  alte Fehlbilder {len(p["fb_alt"])}')


def pakete(paare):
    return [('bestand_berichtigung3_probe.sql', paket(paare, True)), ('bestand_berichtigung3_einspielen.sql', paket(paare, False))]


def main():
    paare = daten('--ohne-kennnummern' in sys.argv)
    if '--kennnummern-sql' in sys.argv:
        print(kennnummern_sql(paare), end=''); return
    if '--sql' in sys.argv:
        print(paket(paare, '--probe' in sys.argv), end=''); return
    if '--pakete' in sys.argv:
        out = pakete(paare)
        abb = json.dumps(abbildung(paare), ensure_ascii=False, indent=1) + '\n'
        kn = kennnummern_sql(paare)
        rumpf = re.sub(r'\$bbj\$.*?\$bbj\$', "''", kn.split('\nwith p(')[1], flags=re.S)
        assert not re.search(r'\b(insert|update|delete|drop|truncate|alter|create|grant|do|set_config)\b', rumpf, re.I) and rumpf.count(';') == 1, 'kennnummern_lesen.sql muss nur lesen'
        for n, t in out:
            assert len(t.encode('utf-8')) < 1_500_000 and not re.search(r'^\s*\\', t, re.M) and not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I), n
            assert not re.search(r'^\s*(drop|delete|truncate)\s', t, re.M | re.I) and not re.search(r'\b(delete\s+from|drop\s+(table|function|trigger))\s+schule', t, re.I), n
        dateien = [(AUS / n, t) for n, t in out] + [(BB / 'abbildung.json', abb), (BB / 'kennnummern_lesen.sql', kn)]
        if '--pruefen' in sys.argv:
            alt = [str(p.relative_to(WURZEL)) for p, t in dateien if not p.exists() or p.read_text(encoding='utf-8') != t]
            if alt: print('nicht auf dem Stand:', ', '.join(alt), file=sys.stderr); sys.exit(1)
            print('OK'); return
        print('| Datei | Bytes | md5 |\n|---|---|---|')
        for p, t in dateien:
            p.write_text(t, encoding='utf-8')
            print(f'| `{p.relative_to(WURZEL)}` | {len(t.encode("utf-8"))} | `{md5(t)}` |')
        return
    uebersicht(paare)


if __name__ == '__main__':
    main()
