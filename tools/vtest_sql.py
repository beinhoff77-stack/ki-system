#!/usr/bin/env python3
"""W1 – Einspiel-Pakete „Verstehen in Tests“ (inhalte/mathe-profi/vtest-1/plan.md; Server: inhalte/plan/neuer-stil/server-schritt.md).

Aufruf:  python3 -I tools/vtest_sql.py --runde 1a                -> Übersicht (prüft alles wie tools/vtest_pruefen.py, schreibt nichts)
         python3 -I tools/vtest_sql.py --runde 1a --sql           -> Einspiel-Paket (ein Aufruf, eine Transaktion) nach stdout (--probe: Probelauf)
         python3 -I tools/vtest_sql.py --welle 1                  -> Übersicht Welle 1 (fünf Einheiten aus den Runden 1a, 1b, 2 – WELLEN unten)
         python3 -I tools/vtest_sql.py --welle 1 --pakete         -> schreibt tools/tests/aus/vtest_w1_{probe,einspielen}.sql und vtest_w1_ueberschlag_{probe,einspielen}.sql
         python3 -I tools/vtest_sql.py --welle 2 --pakete         -> schreibt tools/tests/aus/vtest_w2_{probe,einspielen}.sql (sieben Einheiten, WELLEN unten)
         (--pakete --pruefen: schreibt nichts, Rückgabe 1, wenn die Dateien nicht dem Stand entsprechen; --runde R --pakete: vtest<R>_*.sql)
         Testumgebung: --auswahl/--ordner/--plan/--themen/--themenliste wie bei tools/vtest_pruefen.py
NICHT AUSFÜHREN ohne den ausdrücklichen Satz des Nutzers. Ändert nichts an App-Code, Lernständen, Bestandsaufgaben oder Quelldateien.

Was ein Paket tut – je VERSTEHENS-LERNZIEL (eine „Gruppe“, nur ganz oder gar nicht):
  die neue Verstehens-Test-Aufgabe und die neuen Korrektur- und Sicherungs-Aufgaben über schule.aufgaben_einfuegen einfügen (pool, typ, form, stufe, zaehlt = ja),
  Regel und Fehlbilder in schule.aufgabe_regel / aufgabe_fehlbild, je Aufgabe ein Kennzeichen in schule.aufgabe_vtest (VTEST-S): Kennung, bei der Test-Aufgabe
  ersetzt_test = die alte Rechen-Testaufgabe dieses Lernziels, schema = die eine Schema-Aufgabe des Lernziels (zählt nicht als Verstehen).
  KEINE Sperre, KEIN Statuswechsel, keine Änderung an Bestandsaufgaben oder Einheiten (Urteil 1231): Im bisherigen Modus (Schalter verstehen_test_an = 0,
  bei 2 für alle Nicht-Testkinder) blenden test_starten_intern/nachtest_* die gekennzeichneten Aufgaben aus – die alte Rechen-Testaufgabe bleibt die gewählte;
  nur im Verstehens-Modus ersetzt die neue Test-Aufgabe die alte. Darum Voraussetzung: VTEST-S eingespielt (sonst Abbruch).
  Platz (reihenfolge): test max_r + 80000 + 1000·Block + Nr.; korrektur, sicherung −100000 + 1000·Block + laufende Nr. (NEGATIV = im Verstehens-Modus vor dem Bestand).
Zustände je Gruppe: neu (keine der neuen Aufgaben da) | fertig (alle da und gleich dem Soll in allen Feldern, Regel, Fehlbildern, Kennzeichen) | sonst Abbruch.
"""
import hashlib
from collections import Counter
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import vtest_pruefen as P  # noqa: E402
import regelbezug_sql as R  # noqa: E402
import vtest_s_einspielen as VS  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
BLOCK_TEST = 80000
BLOCK_VORN = -100000
TRIGGER_SOLL = ('einheit:einheit_schutz', 'aufgabe:aufgabe_schutz', 'aufgabe:aufgabe_bedingung_schutz', 'aufgabe_regel:aufgabe_regel_schutz', 'aufgabe_fehlbild:aufgabe_fehlbild_schutz')
# Wellen: (Runde, nur diese Einheiten, Kopfzeile ohne Einheitenliste). Welle 1 (Auftrag VTEST-S2) nahm damals die ganze Runde 1a – heute stehen dort auch
# Einheiten der Welle 2, darum ausdrücklich ihre zwei Einheiten (die Kopfzeile bleibt wie damals, die Pakete byte-gleich).
WELLEN = {'1': [('1a', ['zahlen.potenzen_basis', 'zahlen.rechengesetze'], True), ('1b', ['gleichungen.bruch'], False), ('2', ['zahlen.natuerlich', 'terme.umformen'], False)],
          '2': [('1a', ['zahlen.ganz', 'geometrie.grundbegriffe', 'geometrie.ortslinien', 'zahlen.teilbarkeit'], False),
                ('1b', ['terme.bruchterme', 'gleichungen.formeln', 'terme.potenzgesetze_ganzzahlig'], False)],
          '3': [('1a', ['gleichungen.einfach', 'groessen.einheiten', 'messen.flaechen'], False),
                ('1b', ['gleichungen.ungleichungen', 'zahlen.intervalle', 'bruch.prozent_grundwert'], False)]}
# Einheiten, die (noch) nicht in inhalte/mathe-profi/vtest-1/auswahl.json stehen: Eintrag nur im Speicher, Verstehens-Lernziele = Lernziele mit Aufgaben in der
# Lieferung (die Prüfung ⌈n/2⌉ und „nie RR/VVV“ läuft trotzdem). VORLÄUFIG – der Eintrag gehört in auswahl.json; steht er dort, gilt er (dieser hier wird ignoriert).
AUSWAHL_NACHTRAG = {'gleichungen.ungleichungen': '1b', 'zahlen.intervalle': '1b', 'bruch.prozent_grundwert': '1b'}
# Abgrenzung je Welle: Einheiten, Zahl der Aufgaben, ausgeschlossene Kennungen (in den Vorrat gelegt, dürfen nie im Paket stehen)
# Eingespielte Wellen: ihre Pakete sind eingefroren und werden nur noch aus dem Inhaltsstand gebaut, aus dem sie eingespielt wurden (Commit in der Kopfzeile).
# `--welle N --pakete` schreibt dann nichts; `--pakete --pruefen` baut in einem Abzug dieses Stands (inhalte/ des Commits, tools/ und supabase/ von jetzt) und vergleicht.
# Spätere Änderungen an Aufgaben einer eingespielten Welle gehen nur über ein Austausch-Paket (--austausch).
EINGEFROREN = {'1': '2b6ffef5779669082ba82724ed2326e88e056ea1', '2': '16fee7c3f275'}
# Austausch-Pakete: Kennung -> schule.aufgabe.id live (vom Projektleiter aus schule.aufgabe_vtest gelesen, 01.12.2026); das Paket prüft die Zuordnung.
# kennungen: alle zu berichtigenden; ids: live gelesene alte ids (Kennnummern-Probe). Kennungen ohne id werden im Paket über aufgabe_vtest.kennung (eindeutig)
# gefunden und genauso gegen den eingespielten Inhalt geprüft (alle Felder, Regel, Fehlbilder, Kennzeichen) – Nachbesserung nach Werkstatt-Nachricht 1300.
AUSTAUSCH = {'w1': dict(welle='1', ids={'VT1A-031': 51153, 'VT1A-051': 51128, 'VT1B-027': 51168, 'VT1B-028': 51164, 'VT1B-030': 51166, 'VT1B-032': 51163,
                                       'VT1B-033': 51159, 'VT1B-037': 51173, 'VT1B-039': 51170, 'VT1B-040': 51171, 'VT2-038': 51218, 'VT2-098': 51203},
                        kennungen=['VT1A-031', 'VT1A-051', 'VT1B-027', 'VT1B-028', 'VT1B-030', 'VT1B-032', 'VT1B-033', 'VT1B-037', 'VT1B-039', 'VT1B-040',
                                   'VT2-038', 'VT2-098'])}
WELLE_SOLL = {'1': dict(einheiten=[1, 3, 20, 41, 44], aufgaben=125, ohne=[]),
              '2': dict(einheiten=[4, 21, 34, 39, 47, 48, 112], aufgaben=135, ohne=[f'VT1A-{i}' for i in range(131, 136)]),
              '3': dict(einheiten=[6, 27, 40, 50, 51, 55], aufgaben=105, ohne=[])}
# Regel-Kennungen, die (noch) nicht im Katalog inhalte/mathe-profi/regeln-uebersicht/kennungen.json stehen: je Welle die bewusst zugelassenen.
# Jede andere fehlende Kennung bricht den Bau der Welle ab und wird gemeldet (nie still zugeordnet). Welle 1: rr.ueberschlag geht über das eigene Paket.
REGEL_OHNE_KATALOG = {'1': set(), '2': set(), '3': set()}
# Einheiten ohne max_r in inhalte/plan/rollend-einheiten.json (nie mit Übungs-Runden beliefert): Test-Platz ab 0 + 80000 + 1000·Block. Belegt ist der Platz
# dann nur, wenn live eine Aufgabe der Einheit reihenfolge ≥ 80000 hat – das Paket prüft „Platz belegt“ und bricht sonst ab.
OHNE_MAX_R = {'gleichungen.formeln', 'funktionen.gebrochen'}      # funktionen.gebrochen (Einheit 15, Paket 8): Bestands-Berichtigungen liegen dort auf 90001 bis 90011, die Plätze des Pakets ab 92001
KATALOG_KENNUNGEN = WURZEL / 'inhalte/mathe-profi/regeln-uebersicht/kennungen.json'
# Schema-Aufgabe je Lernziel, wo die JSON-Dateien das Feld `schema` (noch) nicht tragen – aus den Berichten der Schreiber (letzter Stand).
# Trägt eine Datei das Feld, gilt es; ein Widerspruch zu dieser Liste ist ein Fehler.
# Je Einheit (Welle 2 trägt das Feld überall; die Liste gilt nur für die genannten Einheiten).
SCHEMA_BERICHT = {
    'gleichungen.bruch': {'VT1B-023', 'VT1B-031', 'VT1B-033', 'VT1B-041'},          # vtest-1b/korrektur-nach-gegenpruefung-3.md
    'terme.umformen': {'VT2-030', 'VT2-035', 'VT2-043'},                             # vtest-2/korrektur-nach-gegenpruefung-3.md
    'zahlen.natuerlich': {'VT2-087', 'VT2-092', 'VT2-095', 'VT2-102', 'VT2-106', 'VT2-111', 'VT2-116'},
}
# Regel rr.ueberschlag (neu, Vorschlag vtest-1a/korrektur-nach-gegenpruefung-3.md): Zuordnung in einem eigenen kleinen Paket nach den Aufgaben
UEBERSCHLAG = ('rr.ueberschlag', ['VT1A-046', 'VT1A-047', 'VT1A-048', 'VT1A-049', 'VT1A-050'])


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def vtest_s_md5():
    """Funktionstexte nach VTEST-S (Voraussetzung jedes Aufgaben-Pakets)."""
    return {sig: md5(neu()) for sig, _, _, _, neu in VS.GEAENDERT}


def schema_von(x, k):
    w = x.get('schema')
    liste = SCHEMA_BERICHT.get(x.get('thema'))
    if w is not None:
        if w not in ('ja', 'nein'): raise SystemExit(f'{x["kennung"]}: schema „{w}“ (erlaubt ja/nein)')
        if liste is not None and (w == 'ja') != (x['kennung'] in liste): raise SystemExit(f'{x["kennung"]}: schema {w} widerspricht der Berichtsliste in tools/vtest_sql.py')
        return w == 'ja'
    return liste is not None and x['kennung'] in liste


def daten(k, nur=None):
    """Gruppen (je Verstehens-Lernziel) mit allem, was das SQL braucht. Bricht ab, wenn die Prüfung (W2) Fehler meldet. nur: nur diese Einheiten."""
    fehler, _, je, ein = P.runde_pruefen(k)
    if fehler:
        raise SystemExit('ABBRUCH (Prüfung wie tools/vtest_pruefen.py):\n  ' + '\n  '.join(fehler[:60]) + (f'\n  … ({len(fehler)} Fehler)' if len(fehler) > 60 else ''))
    if not 1 <= k['block'] <= 12: raise SystemExit('block 1..12 (Platzschema)')
    if nur is not None and set(nur) - set(ein): raise SystemExit(f'Einheiten {sorted(set(nur) - set(ein))} nicht in Runde {k["runde"]}')
    gruppen = []
    for s in sorted(ein, key=lambda s: k['plan'][s]['id']):
        if nur is not None and s not in nur: continue
        pe = k['plan'][s]
        e = pe['id']
        gi, j = 0, 0
        for l in pe['lz']:
            if l not in ein[s]['verstehen']: continue
            gi += 1
            alt = k['alt_test'][(s, l)]
            xs = je[(s, l)]
            items = []
            for pool in P.POOLS:
                for x in (x for x in xs if x['pool'] == pool):
                    row = P.zeile(x)
                    if pool == 'test':
                        if 'max_r' not in pe and s not in OHNE_MAX_R: raise SystemExit(f'{s}: max_r fehlt in inhalte/plan/rollend-einheiten.json')
                        r = pe.get('max_r', 0) + BLOCK_TEST + 1000 * k['block'] + gi
                    else:
                        j += 1
                        if j >= 1000: raise SystemExit(f'{s}: mehr als 999 Korrektur-/Sicherungs-Aufgaben')
                        r = BLOCK_VORN + 1000 * k['block'] + j
                    row['r'] = r
                    fb, weg = R.fehlbilder(x, row)
                    assert not weg and len(fb) == len(x.get('fehlbilder') or []), (x['kennung'], weg)
                    sch = schema_von(x, k)
                    spaeter = UEBERSCHLAG[0] if x['kennung'] in UEBERSCHLAG[1] and not x.get('regel') else None
                    items.append(dict(k=x['kennung'], pool=pool, row=row, nr=r, nf=row['f'], na=row.get('a'), regel=x.get('regel'), fb=fb, schema=sch, spaeter=spaeter))
            n_sch = sum(1 for it in items if it['schema'])
            if n_sch > 1: raise SystemExit(f'{s}/{l}: {n_sch} Schema-Aufgaben (höchstens eine)')
            if any(it['schema'] and it['pool'] == 'test' for it in items): raise SystemExit(f'{s}/{l}: die Test-Aufgabe ist als Schema gekennzeichnet')
            gruppen.append(dict(gk=f'{k["kuerzel"]}:{e}:{l}', e=e, s=s, l=l, af=alt['f'], aa=alt.get('a'), ao=alt['o'], alt_t=alt.get('t'), items=items, block=k['block']))
    return gruppen


def q(s):
    return 'null' if s is None else "'" + str(s).replace("'", "''") + "'"


def j(x):
    s = json.dumps(x, ensure_ascii=False)
    assert '$vtj$' not in s
    return f'$vtj${s}$vtj$::jsonb'


def jn(x):
    return 'null::jsonb' if x is None else j(x)


SOLL_VGL = """(neu.einheit_id, neu.freigegeben, neu.pool, neu.variante_gruppe, neu.antworttyp, neu.loesung, neu.reihenfolge, neu.frage, neu.antworten, neu.stufe, neu.typ, neu.form, neu.zaehlt,
          neu.teilfaehigkeit, neu.tipp, neu.loesungsweg, neu.expedition_id, neu.teil, neu.art, neu.punkte_max, neu.thema_id)
         is distinct from (@.e, true, @.pool, @.l, @.nrow->>'y', @.nrow->'o', @.nr, @.nf, @.na, (@.nrow->>'s')::smallint, @.nrow->>'g', @.nrow->>'form', @.nrow->>'zaehlt',
          @.nrow->>'t', @.nrow->>'h', @.nrow->>'w', null::bigint, null::text, case @.pool when 'test' then 'blocktest' else 'nachtest' end, 1, (select ei.thema_id from schule.einheit ei where ei.id = @.e))"""


def SOLL(var):
    return SOLL_VGL.replace('@', var)


FB_VGL = """(select r.regel from schule.aufgabe_regel r where r.aufgabe_id = neu.id) is distinct from @.regel
           and ((select r.regel from schule.aufgabe_regel r where r.aufgabe_id = neu.id) is distinct from @.regel_spaeter or @.regel is not null)
         or (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = neu.id) <> jsonb_array_length(@.fb)
         or exists (select 1 from jsonb_array_elements(@.fb) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = neu.id and x.nr = (y->>'nr')::smallint
              and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel) is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel')))"""




def paket(k, gruppen, probe=False, kz=None, titel=None, soll=None, quelle=None, etappe=False, kopf_zusatz=''):
    """kz: Kürzel in den Meldungen (Vorgabe: Kürzel der Runde); soll: feste Zählprüfung {aufgaben, fehlbilder, regeln, schema}; quelle: Inhalts-Commit (Kopfzeile).
    etappe (Paket 6): je Etappe (Einheit + Teilfähigkeit) höchstens ein Lernziel mit Verstehens-Aufgaben – hat die Etappe in der Datenbank schon Verstehens-Aufgaben
    (aufgabe_vtest, freigegeben, kein Schema), wird die Gruppe ÜBERSPRUNGEN (kein Abbruch) und am Ende gemeldet; Zählungen und Bericht sind dann je Zustand."""
    gw, nw = [], []
    if etappe:
        ets = {}
        for g in gruppen:
            tt = {it['row'].get('t') for it in g['items']}
            if len(tt) != 1 or None in tt: raise SystemExit(f"{g['gk']}: die Aufgaben tragen nicht genau eine Teilfähigkeit ({tt})")
            g['t'] = tt.pop()
            if g['t'] != g['alt_t']: raise SystemExit(f"{g['gk']}: Teilfähigkeit {g['t']} weicht von der der alten Test-Aufgabe ({g['alt_t']}) ab")
            if (g['e'], g['t']) in ets: raise SystemExit(f"{g['gk']}: Etappe {g['t']} der Einheit {g['e']} hat schon das Lernziel {ets[(g['e'], g['t'])]} im Paket (je Etappe höchstens eines)")
            ets[(g['e'], g['t'])] = g['l']
    for g in gruppen:
        gw.append(f"    ({q(g['gk'])}, {g['e']}, {q(g['l'])}, {j(g['af'])}, {jn(g['aa'])}, {j(g['ao'])}, {len(g['items'])}" + (f", {q(g['t'])}, {q(g['s'])})" if etappe else ')'))
        for it in g['items']:
            nw.append(f"    ({q(it['k'])}, {q(g['gk'])}, {g['e']}, {q(g['l'])}, {q(it['pool'])}, {j(it['row'])}, {it['nr']}, {j(it['nf'])}, {jn(it['na'])}, {q(it['regel'])}, {j(it['fb'])}, "
                      f"{'true' if it['schema'] else 'false'}, {q(it['spaeter'])})")
    n_g = len(gruppen)
    n_i = sum(len(g['items']) for g in gruppen)
    n_fb = sum(len(it['fb']) for g in gruppen for it in g['items'])
    n_rg = sum(1 for g in gruppen for it in g['items'] if it['regel'])
    n_sch = sum(1 for g in gruppen for it in g['items'] if it['schema'])
    if soll is not None:
        assert (n_i, n_fb, n_rg, n_sch) == (soll['aufgaben'], soll['fehlbilder'], soll['regeln'], soll['schema']), ((n_i, n_fb, n_rg, n_sch), soll)
    ein = sorted({g['e'] for g in gruppen})
    kz = kz or k['kuerzel']
    modus = 'PROBELAUF (rollt am Ende ALLES zurück)' if probe else 'Einspielen'
    ende = ("  raise exception '%', v_kurz || ' | PROBELAUF bestanden, ALLES zurückgerollt (nichts eingespielt) | Einzelheiten: ' || v_bericht::text;\n" if probe
            else "  raise notice '%', v_kurz || ' | eingespielt | Einzelheiten: ' || v_bericht::text;\n")
    trg_soll = ', '.join(f"'{t}'" for t in TRIGGER_SOLL)
    vs = vtest_s_md5()
    if etappe: vs[TS_SIG] = TS_FTA_MD5      # Paket 6: test_starten_intern steht live seit FT-A (Funktion ersetzt VTEST-S-Text); die vier anderen Funktionen bleiben im Stand VTEST-S
    vs_pruef = '\n     or '.join(f"md5((select prosrc from pg_proc where oid = to_regprocedure({q(f)}))) is distinct from '{m}'" for f, m in sorted(vs.items()))
    herkunft = titel or (k['ordner'].relative_to(WURZEL).as_posix() if k['ordner'].is_relative_to(WURZEL) else k['ordner'].name)
    neu_ids = "(select n.neu_id from vt_n n join vt_g g on g.gk = n.gk where g.zustand = 'neu')"
    if etappe:
        msg_vs = 'erst VTEST-S und FT-A einspielen (Tabelle schule.aufgabe_vtest und nachtest_auswahl, nachtest_stand, etappen_stand, karte_landet exakt im Stand VTEST-S, test_starten_intern exakt im Stand FT-A)'
        kopf_etappe = """-- VORAUSSETZUNG FT-A: Die Funktion test_starten_intern(bigint, jsonb) hat live NICHT mehr den Text von VTEST-S (md5 fd87f054…), sondern den von FT-A (Paket
-- tools/tests/aus/fta_einspielen.sql, Migration 20261218_fta_flugtest_alle_etappen.sql: Flugtest erst, wenn alle Etappen geschafft sind; prosrc-md5 4c310a915ec15a6149dfecb1813ab3f3).
-- FT-A fügt nur das Tor „test_bereit“ vor der bestehenden Auswahl ein (Zeilenvergleich fd87… -> 4c31…: nur Einfügungen); die Auswahl der Verstehens-Aufgaben über
-- aufgabe_vtest.ersetzt_test, von der dieses Paket abhängt, ist unverändert. Die anderen vier Funktionen werden weiter im Stand VTEST-S verlangt.
-- ETAPPEN-REGEL: je Etappe (Einheit + Teilfähigkeit) höchstens ein Lernziel mit Verstehens-Aufgaben. Hat die Etappe schon freigegebene gekennzeichnete Verstehens-Aufgaben
-- (schule.aufgabe_vtest, kein Schema) und ist von diesem Paket dort noch nichts da, wird das Lernziel ÜBERSPRUNGEN: kein Abbruch, nichts geschrieben, am Ende gemeldet
-- (Kurzbericht „übersprungen: …“, Einzelheiten „uebersprungene_paare“). Zahlen (Aufgaben, Fehlbilder, Regeln) gelten dann nur für die nicht übersprungenen Lernziele; die Kopfzahlen oben
-- sind der volle Umfang. Ergebnis je Thema: Einzelheiten „je_thema“ (Lernziele, neu, fertig, übersprungen, geschriebene Aufgaben). Bestehende freigegebene Aufgaben ändert das Paket nie.
-- RÜCKNAHME: die neuen Aufgaben sperren (freigegeben = false, über die Kennungen in schule.aufgabe_vtest); nichts wird gelöscht.
""" + kopf_zusatz
        g_kopf = ('x(gk, e, l, af, aa, ao, n_soll, t, s)', ', null::text grund')
        decl_etappe = ' grund_ text; d_auf bigint; d_fb bigint; d_rg bigint; d_sch bigint; n_grp_skip int := 0; v_je_thema jsonb; v_skip jsonb; v_skip_text text;'
        etappe_pruefung = """
    -- Etappe (Einheit + Teilfähigkeit) schon mit Verstehens-Aufgaben versorgt (aufgabe_vtest, freigegeben, kein Schema)? Nur wenn von diesem Paket noch nichts da ist:
    -- dann wird das Lernziel ÜBERSPRUNGEN (kein Abbruch, nichts geschrieben, am Ende gemeldet). Erst danach die alte Test-Aufgabe suchen (die ein übersprungenes Lernziel nicht braucht).
    if not exists (select 1 from vt_n n where n.gk = z.gk and exists (select 1 from schule.aufgabe x where x.einheit_id = n.e and x.frage is not distinct from n.nf and x.antworten is not distinct from n.na)) then
      select string_agg(kv.kennung || ' (Aufgabe ' || x.id || ', Lernziel ' || coalesce(x.variante_gruppe, '-') || ')', ', ' order by kv.kennung collate "C") into grund_
        from schule.aufgabe x join schule.aufgabe_vtest kv on kv.aufgabe_id = x.id
       where x.einheit_id = z.e and x.teilfaehigkeit is not distinct from z.t and x.freigegeben and not kv.schema;
      if grund_ is not null then update vt_g set zustand = 'uebersprungen', grund = grund_ where gk = z.gk; continue; end if;
    end if;"""
        alt_t = ' and x.teilfaehigkeit is not distinct from z.t'
        zaehl_i, zaehl_fb, zaehl_rg, zaehl_sch = 'd_auf', 'd_fb', 'd_rg', 'd_sch'
        zaehl_msg = "format('Zählprüfung: Aufgaben %s (Soll %s), Antwortproben %s/%s (Soll %s/%s); Regeln, Fehlbilder oder Kennzeichen weichen ab', (select count(*) from vt_n where neu_id is not null), d_auf, n_soll_ok, n_fb_ok, d_auf, d_fb)"
        zaehl_vor = f"""  if (select count(*) from vt_n) <> {n_i} or (select coalesce(sum(jsonb_array_length(fb)), 0) from vt_n) <> {n_fb} or (select count(*) from vt_n where regel is not null) <> {n_rg}
     or (select count(*) from vt_n where schema) <> {n_sch} then
    raise exception '{kz} ABBRUCH: der Paketinhalt (Tabelle vt_n) weicht von der festen Zählung des Erzeugers ab ({n_i} Aufgaben, {n_fb} Fehlbilder, {n_rg} Regeln, {n_sch} Schema)'; end if;
  select count(*), coalesce(sum(jsonb_array_length(n.fb)), 0), count(*) filter (where n.regel is not null), count(*) filter (where n.schema) into d_auf, d_fb, d_rg, d_sch
    from vt_n n join vt_g g on g.gk = n.gk where g.zustand in ('neu', 'fertig');
"""
        n_skip_zeile = "  select count(*) into n_grp_skip from vt_g where zustand = 'uebersprungen';\n"
        kurz_fmt = 'Lernziele %s (neu %s, schon fertig %s, übersprungen %s)'
        kurz_arg = '(select count(*) from vt_g), n_grp_neu, n_grp_fertig, n_grp_skip'
        kurz_ende = " | übersprungen: %s"
        kurz_ende_arg = ', v_skip_text'
        bericht_zusatz = """ 'uebersprungen', n_grp_skip, 'je_thema', v_je_thema, 'uebersprungene_paare', v_skip,"""
        je_thema = """  -- Bericht je Thema (Einheit) und die übersprungenen Paare; hart: je Einheit genau die Aufgaben der neuen Gruppen von diesem Lauf geschrieben
  select coalesce(jsonb_object_agg(q.s, jsonb_build_object('einheit', q.e, 'lernziele', q.lz, 'neu', q.neu, 'fertig', q.fertig, 'uebersprungen', q.skip, 'aufgaben_neu', q.geschrieben)), '{}'::jsonb)
    into v_je_thema from (select g.s, g.e, count(*) lz, count(*) filter (where g.zustand = 'neu') neu, count(*) filter (where g.zustand = 'fertig') fertig,
      count(*) filter (where g.zustand = 'uebersprungen') skip,
      (select count(*) from schule.aufgabe a where a.einheit_id = g.e and a.xmin = xid_) geschrieben from vt_g g group by g.s, g.e) q;
  if exists (select 1 from (select g.e, (select count(*) from schule.aufgabe a where a.einheit_id = g.e and a.xmin = xid_) geschrieben,
                (select count(*) from vt_n n join vt_g g2 on g2.gk = n.gk where g2.e = g.e and g2.zustand = 'neu') soll from vt_g g group by g.e) q where q.geschrieben <> q.soll) then
    fehler := fehler || 'je Einheit: Zahl der von diesem Lauf geschriebenen Aufgaben weicht von den neuen Gruppen ab'::text; end if;
  select coalesce(jsonb_agg(jsonb_build_object('thema', g.s, 'einheit', g.e, 'lernziel', g.l, 'etappe', g.t, 'belegt_durch', g.grund) order by g.s collate "C", g.l collate "C"), '[]'::jsonb),
         coalesce(string_agg(g.s || '/' || g.l || ' (Etappe ' || g.t || ', belegt durch ' || g.grund || ')', '; ' order by g.s collate "C", g.l collate "C"), 'keine')
    into v_skip, v_skip_text from vt_g g where g.zustand = 'uebersprungen';
"""
    else:
        g_kopf = ('x(gk, e, l, af, aa, ao, n_soll)', '')
        msg_vs = 'erst VTEST-S einspielen (Tabelle schule.aufgabe_vtest und test_starten_intern, nachtest_auswahl, nachtest_stand, etappen_stand, karte_landet exakt im neuen Stand)'
        kopf_etappe = decl_etappe = etappe_pruefung = alt_t = zaehl_vor = n_skip_zeile = je_thema = bericht_zusatz = kurz_ende = kurz_ende_arg = ''
        zaehl_i, zaehl_fb, zaehl_rg, zaehl_sch = n_i, n_fb, n_rg, n_sch
        zaehl_msg = f"format('Zählprüfung: Aufgaben %s (Soll {n_i}), Antwortproben %s/%s (Soll {n_i}/{n_fb}); Regeln, Fehlbilder oder Kennzeichen weichen ab',\n      (select count(*) from vt_n where neu_id is not null), n_soll_ok, n_fb_ok)"
        kurz_fmt = 'Lernziele %s (neu %s, schon fertig %s)'
        kurz_arg = '(select count(*) from vt_g), n_grp_neu, n_grp_fertig'
    return f"""-- {kz} „Verstehen in Tests“ ({modus}): {n_g} Verstehens-Lernziele, {n_i} neue Aufgaben, {n_rg} Regeln, {n_fb} Fehlbilder, {n_sch} Schema-Kennzeichen, Einheiten {', '.join(map(str, ein))}.
-- Erzeugt mit tools/vtest_sql.py aus {herkunft}{f' (Inhalts-Commit {quelle})' if quelle else ''}. NICHT ohne den Satz des Nutzers ausführen.
-- VORAUSSETZUNG: VTEST-S (supabase/migrations/20261212_vtest_s.sql) eingespielt – Tabelle schule.aufgabe_vtest und die fünf Funktionstexte exakt im neuen Stand; sonst Abbruch.
-- KEINE Sperre, kein Statuswechsel, keine Änderung an Bestandsaufgaben oder Einheiten: nur INSERT in aufgabe, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest.
-- Im bisherigen Modus (Schalter verstehen_test_an 0, bei 2 alle Nicht-Testkinder) bleiben die neuen Aufgaben unsichtbar; nur im Verstehens-Modus ersetzt die neue
-- Test-Aufgabe die alte (aufgabe_vtest.ersetzt_test). Keine Lernpause nötig (laufende Testsitzungen haben ihre Aufgaben fest in testsitzung.aufgaben).
{kopf_etappe}-- Ein Aufruf, eine Transaktion, kein BEGIN/COMMIT. Jede Abweichung = Abbruch, ALLES zurück. Wiederholbar: ein zweiter Lauf erkennt „fertig“ (voller Sollvergleich) und schreibt nichts.
-- Prüfungen: feste Zählung (Aufgaben, Fehlbilder, Regeln, Schema-Kennzeichen gesamt), Antwortprobe aller Soll- und Fehlantworten, je Gruppe genau ein Kennzeichen mit
-- ersetzt_test = die alte Test-Aufgabe, Zahl freigegebener Aufgaben je Einheit/Lernziel/Vorrat genau um das Soll, neue Korrektur/Sicherung vorn in der Zugreihenfolge,
-- Lernkarten-Regeln gleich, Trigger-Satz gleich (feste Soll-Liste), Fingerabdruck aller übrigen Zeilen von aufgabe/einheit/aufgabe_regel/aufgabe_fehlbild/aufgabe_vtest gleich,
-- Schreib-Prüfung (xmin) über alle Tabellen des Schemas schule AUSSER versuch (dort weder Sperre noch Zugriff).
select set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
do $vt$
declare z record; z2 record; neu schule.aufgabe; fehler text[] := '{{}}';
  n_alt int; n_neu int; cnt bigint; id1 bigint; f jsonb; v jsonb; b jsonb;
  n_grp_neu int := 0; n_grp_fertig int := 0; n_ins int := 0; n_regel_neu int := 0; n_fb_neu int := 0; n_vt_neu int := 0; n_soll_ok int := 0; n_fb_ok int := 0;
  tr record; kk record; trg text; trg_vor text; trg_nach text; wert text; fn text; fp_vor text[]; fp_nach text[]; erw jsonb; audit jsonb := '{{}}'; tab text;
  v_bericht jsonb; v_kurz text; xid_ xid := pg_current_xact_id()::xid;{decl_etappe}
begin
  -- 0. Voraussetzungen (RB-S, FT-S, VTEST-S, Karten-Funktionen, keine Prüfbedingung auf reihenfolge)
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null
     or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null
     or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null then
    raise exception '{kz} ABBRUCH: erst RB-S und FT-S einspielen'; end if;
  if (select count(*) from pg_attribute where attrelid = 'schule.aufgabe'::regclass and attname in ('form', 'zaehlt', 'freigegeben', 'typ', 'expedition_id', 'teil') and not attisdropped) <> 6
     or position('x->>''form''' in pg_get_functiondef('schule.aufgaben_einfuegen(bigint, jsonb)'::regprocedure)) = 0 then
    raise exception '{kz} ABBRUCH: erst FT-S einspielen (Spalten form/zaehlt, aufgaben_einfuegen)'; end if;
  foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
    if to_regprocedure('schule.' || fn || '(bigint, text)') is null then raise exception '{kz} ABBRUCH: schule.%(bigint, text) fehlt', fn; end if;
  end loop;
  if to_regclass('schule.aufgabe_vtest') is null then raise exception '{kz} ABBRUCH: erst VTEST-S einspielen (Tabelle schule.aufgabe_vtest fehlt)'; end if;
  if {VS.TABELLE_SIG_SQL} is distinct from {q(VS.TABELLE_SIG)}
     or {vs_pruef} then
    raise exception '{kz} ABBRUCH: {msg_vs}'; end if;
  if exists (select 1 from pg_constraint c where c.conrelid = 'schule.aufgabe'::regclass and c.contype = 'c' and pg_get_constraintdef(c.oid) ~ 'reihenfolge') then
    raise exception '{kz} ABBRUCH: eine Prüfbedingung auf schule.aufgabe.reihenfolge (z. B. > 0) – die negativen Plätze der Korrektur-/Sicherungs-Aufgaben sind dann nicht möglich (plan.md)'; end if;
  create temp table vt_g on commit drop as
    select x.*, null::bigint alt_id, null::text zustand{g_kopf[1]} from (values
{(',' + chr(10)).join(gw)}
  ) {g_kopf[0]};
  create temp table vt_n on commit drop as
    select x.*, null::bigint neu_id from (values
{(',' + chr(10)).join(nw)}
  ) x(k, gk, e, l, pool, nrow, nr, nf, na, regel, fb, schema, regel_spaeter);
  -- 1. Erkennen und Zustand je Gruppe
  for z in select * from vt_g order by gk collate "C" loop
    if (select ei.status from schule.einheit ei where ei.id = z.e) is distinct from 'freigegeben' then
      fehler := fehler || format('%s: Einheit %s ist nicht freigegeben (oder fehlt)', z.gk, z.e); continue; end if;{etappe_pruefung}
    select count(*), min(x.id) into n_alt, id1 from schule.aufgabe x
     where x.einheit_id = z.e and x.pool = 'test' and x.variante_gruppe is not distinct from z.l{alt_t}
       and x.frage is not distinct from z.af and x.antworten is not distinct from z.aa and x.loesung is not distinct from z.ao
       and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id);
    if n_alt <> 1 then fehler := fehler || format('%s: alte Test-Aufgabe %s-mal gefunden (erwartet genau 1; Lernkarte, Frage, Antworten, Lösung wie inhalte/themen)', z.gk, n_alt); continue; end if;
    update vt_g set alt_id = id1 where gk = z.gk;
    select count(*) into n_neu from vt_n n where n.gk = z.gk and exists (select 1 from schule.aufgabe x where x.einheit_id = n.e and x.frage is not distinct from n.nf and x.antworten is not distinct from n.na);
    if n_neu = 0 then
      if exists (select 1 from schule.aufgabe x join vt_n n on n.gk = z.gk and x.einheit_id = n.e and x.reihenfolge = n.nr) then
        fehler := fehler || format('%s: ein Platz (reihenfolge) des Pakets ist in Einheit %s schon belegt', z.gk, z.e); continue; end if;
      if exists (select 1 from schule.aufgabe_vtest k join vt_n n on n.gk = z.gk and n.k = k.kennung) then
        fehler := fehler || format('%s: eine Kennung des Pakets ist in schule.aufgabe_vtest schon vergeben', z.gk); continue; end if;
      update vt_g set zustand = 'neu' where gk = z.gk;
    elsif n_neu = z.n_soll then
      for z2 in select * from vt_n where gk = z.gk order by nr loop
        select count(*) into cnt from schule.aufgabe x where x.einheit_id = z2.e and x.frage is not distinct from z2.nf and x.antworten is not distinct from z2.na;
        select * into neu from schule.aufgabe x where x.einheit_id = z2.e and x.frage is not distinct from z2.nf and x.antworten is not distinct from z2.na order by x.id limit 1;
        if cnt <> 1 or {SOLL('z2')} then
          fehler := fehler || format('%s: neue Aufgabe %s steht schon da, weicht aber vom Soll ab (alle Felder nullsicher verglichen)', z2.k, neu.id); continue; end if;
        if {FB_VGL.replace('@', 'z2')} then
          fehler := fehler || format('%s: neue Aufgabe %s hat andere Regel/Fehlbilder als das Soll', z2.k, neu.id); continue; end if;
        if (select row(k.kennung, k.ersetzt_test, k.schema)::text from schule.aufgabe_vtest k where k.aufgabe_id = neu.id)
           is distinct from row(z2.k, case when z2.pool = 'test' then id1 end, z2.schema)::text then
          fehler := fehler || format('%s: Kennzeichen der neuen Aufgabe %s fehlt oder weicht ab', z2.k, neu.id); continue; end if;
        update vt_n set neu_id = neu.id where k = z2.k;
      end loop;
      update vt_g set zustand = 'fertig' where gk = z.gk;
    else
      fehler := fehler || format('%s: %s von %s neuen Aufgaben stehen schon da – Zwischenstand, nicht von diesem Paket', z.gk, n_neu, z.n_soll);
    end if;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception '{kz} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  select count(*) into n_grp_neu from vt_g where zustand = 'neu';
  select count(*) into n_grp_fertig from vt_g where zustand = 'fertig';
{n_skip_zeile}  -- 2. Vorher-Stand
  create temp table vt_e on commit drop as select distinct e id from vt_g where zustand = 'neu';
  create temp table vt_c on commit drop as select x.einheit_id e, x.variante_gruppe l, x.pool, count(*) filter (where x.freigegeben) vor, null::bigint nach
    from schule.aufgabe x where x.einheit_id in (select id from vt_e) group by 1, 2, 3;
  create temp table vt_k on commit drop as select distinct e, l, null::text karte_vor, null::text karte_nach from vt_g where zustand = 'neu';
  for kk in select * from vt_k loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    update vt_k set karte_vor = wert where e = kk.e and l = kk.l;
  end loop;
  select coalesce(string_agg(cl.relname || ':' || g.tgname || ':' || md5(pg_get_triggerdef(g.oid)) || ':' || md5(p.prosrc), ',' order by cl.relname collate "C", g.tgname collate "C"), '') into trg_vor
    from pg_trigger g join pg_class cl on cl.oid = g.tgrelid join pg_proc p on p.oid = g.tgfoid
   where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_vtest');
  for tr in select cl.relname, tg.tgname, p.proname, p.prosrc from pg_trigger tg join pg_class cl on cl.oid = tg.tgrelid join pg_proc p on p.oid = tg.tgfoid
            where not tg.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_vtest') loop
    if tr.prosrc ~* '(insert\\s+into|delete\\s+from|update\\s+[a-z_.]+\\s+set|pg_notify|net\\.http|http_|dblink|truncate)' then
      fehler := fehler || format('Trigger %s.%s (Funktion %s) schreibt oder meldet vielleicht – von Hand prüfen', tr.relname, tr.tgname, tr.proname); end if;
  end loop;
  if exists (select 1 from (select (cl.relname || ':' || g.tgname) collate "C" as n from pg_trigger g join pg_class cl on cl.oid = g.tgrelid
                             where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_vtest')) ist
              full join (select unnest(array[{trg_soll}]) collate "C" as n) soll on ist.n = soll.n where ist.n is null or soll.n is null) then
    fehler := fehler || format('Trigger auf einheit/aufgabe/aufgabe_regel/aufgabe_fehlbild/aufgabe_vtest weichen von der festen Soll-Liste ab (erwartet {", ".join(TRIGGER_SOLL)}); gefunden: %s',
      coalesce((select string_agg(cl.relname || ':' || g.tgname, ', ' order by cl.relname collate "C", g.tgname collate "C") from pg_trigger g join pg_class cl on cl.oid = g.tgrelid
       where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_vtest')), '(keine)')); end if;
  if array_length(fehler, 1) > 0 then raise exception '{kz} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  fp_vor := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x)];
  -- 3. Neue Aufgaben einfügen (je Aufgabe einzeln: genau 1), Werte prüfen, Regel, Fehlbilder, Kennzeichen schreiben
  for z2 in select n.*, g.alt_id from vt_n n join vt_g g on g.gk = n.gk where g.zustand = 'neu' order by n.gk collate "C", n.nr loop
    cnt := schule.aufgaben_einfuegen(z2.e, jsonb_build_array(z2.nrow));
    if cnt <> 1 then fehler := fehler || format('%s: %s statt 1 Aufgabe eingefügt (gleiche Frage/Antworten schon in der Einheit?)', z2.k, cnt); continue; end if;
    select * into neu from schule.aufgabe x where x.einheit_id = z2.e and x.frage is not distinct from z2.nf and x.antworten is not distinct from z2.na;
    update vt_n set neu_id = neu.id where k = z2.k;
    n_ins := n_ins + 1;
    if neu.id is null or {SOLL('z2')} then
      fehler := fehler || format('%s: eingefügte Aufgabe %s hat nicht die Werte des Pakets', z2.k, neu.id); continue; end if;
    if z2.regel is not null then
      insert into schule.aufgabe_regel (aufgabe_id, regel) values (neu.id, z2.regel) on conflict do nothing;
      get diagnostics cnt = row_count; n_regel_neu := n_regel_neu + cnt;
    end if;
    for f in select * from jsonb_array_elements(z2.fb) loop
      insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
      values (neu.id, (f->>'nr')::smallint, f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel') on conflict do nothing;
      get diagnostics cnt = row_count; n_fb_neu := n_fb_neu + cnt;
    end loop;
    insert into schule.aufgabe_vtest (aufgabe_id, kennung, ersetzt_test, schema) values (neu.id, z2.k, case when z2.pool = 'test' then z2.alt_id end, z2.schema);
    n_vt_neu := n_vt_neu + 1;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception '{kz} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 3b. Antwortprobe (neu UND fertig): Soll-Antwort richtig, jede Fehlantwort gültig, falsch und als genau dieses Fehlbild erkannt
  for z2 in select n.* from vt_n n join vt_g g on g.gk = n.gk where g.zustand in ('neu', 'fertig') order by n.gk collate "C", n.nr loop
    select * into neu from schule.aufgabe where id = z2.neu_id;
    v := case z2.nrow->>'y' when 'zahl' then jsonb_build_object('wert', replace(z2.nrow->'o'->>'wert', '.', ',')) when 'luecken' then jsonb_build_object('werte', z2.nrow->'o'->'werte')
                  when 'auswahl' then jsonb_build_object('index', z2.nrow->'o'->'index') end;
    b := schule.antwort_bewerten(neu, v);
    if coalesce((b->>'format_ok')::boolean, false) and coalesce((b->>'richtig')::boolean, false) then n_soll_ok := n_soll_ok + 1;
    else fehler := fehler || format('%s: die Soll-Antwort %s wird nicht als richtig bewertet (%s)', z2.k, v, b); end if;
    for f in select * from jsonb_array_elements(z2.fb) loop
      v := schule.fehlbild_probeantwort(neu, f->>'art', (f->>'luecke')::int, f->>'wert');
      b := schule.antwort_bewerten(neu, v);
      if not coalesce((b->>'format_ok')::boolean, false) or coalesce((b->>'richtig')::boolean, true) then
        fehler := fehler || format('%s: Fehlbild %s – Antwort %s wird nicht als gültig und falsch bewertet (%s)', z2.k, f->>'nr', v, b); continue; end if;
      if schule.fehlbild_finden(neu, v) is distinct from (f->>'nr')::smallint then fehler := fehler || format('%s: Fehlbild %s wird an der Antwort %s nicht wiedererkannt', z2.k, f->>'nr', v); continue; end if;
      n_fb_ok := n_fb_ok + 1;
    end loop;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception '{kz} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 4. Nachprüfungen
  -- 4a. feste Zählung über das ganze Paket (neu + fertig)
{zaehl_vor}  if (select count(*) from vt_n where neu_id is not null) <> {zaehl_i} or n_soll_ok <> {zaehl_i} or n_fb_ok <> {zaehl_fb}
     or (select count(*) from vt_n n join schule.aufgabe_regel r on r.aufgabe_id = n.neu_id where n.regel is not null) <> {zaehl_rg}
     or (select count(*) from vt_n n join schule.aufgabe_fehlbild x on x.aufgabe_id = n.neu_id) <> {zaehl_fb}
     or (select count(*) from vt_n n join schule.aufgabe_vtest k on k.aufgabe_id = n.neu_id) <> {zaehl_i}
     or (select count(*) from vt_n n join schule.aufgabe_vtest k on k.aufgabe_id = n.neu_id where k.schema) <> {zaehl_sch} then
    fehler := fehler || {zaehl_msg}; end if;
  -- 4b. je Gruppe: genau ein Kennzeichen mit ersetzt_test = die alte Test-Aufgabe; neue Korrektur/Sicherung vorn in der Zugreihenfolge des Verstehens-Modus
  for z in select * from vt_g where zustand in ('neu', 'fertig') loop
    if (select count(*) from schule.aufgabe a join schule.aufgabe_vtest k on k.aufgabe_id = a.id where a.einheit_id = z.e and a.pool = 'test' and a.variante_gruppe = z.l
          and a.freigegeben and k.ersetzt_test = z.alt_id) <> 1 then
      fehler := fehler || format('%s: nicht genau eine freigegebene ersetzende Test-Aufgabe für die alte %s', z.gk, z.alt_id); end if;
    for tab in select unnest(array['korrektur', 'sicherung']) loop
      if (select coalesce(array_agg(x.id order by x.reihenfolge, x.id), '{{}}') from (select a.id, a.reihenfolge from schule.aufgabe a where a.einheit_id = z.e and a.pool = tab
            and a.variante_gruppe is not distinct from z.l and a.freigegeben order by a.reihenfolge, a.id limit (select count(*) from vt_n where gk = z.gk and pool = tab)) x)
         is distinct from (select coalesce(array_agg(n.neu_id order by n.nr), '{{}}') from vt_n n where n.gk = z.gk and n.pool = tab) then
        fehler := fehler || format('%s: die neuen %s-Aufgaben stehen nicht vorn in der Zugreihenfolge (reihenfolge, id)', z.gk, tab); end if;
    end loop;
  end loop;
  -- 4c. Zahl freigegebener Aufgaben je Einheit/Lernziel/Vorrat: genau um das Soll verändert (auch test +1: die alte bleibt)
  insert into vt_c (e, l, pool, vor) select distinct n.e, n.l, n.pool, 0 from vt_n n join vt_g g on g.gk = n.gk where g.zustand = 'neu'
    and not exists (select 1 from vt_c c where c.e = n.e and c.l is not distinct from n.l and c.pool = n.pool);
  update vt_c c set nach = (select count(*) from schule.aufgabe x where x.einheit_id = c.e and x.variante_gruppe is not distinct from c.l and x.pool = c.pool and x.freigegeben);
  if exists (select 1 from vt_c c where c.nach - c.vor is distinct from (select count(*) from vt_n n join vt_g g on g.gk = n.gk where g.zustand = 'neu' and n.e = c.e
               and n.l is not distinct from c.l and n.pool = c.pool)) then
    fehler := fehler || ('Zahl freigegebener Aufgaben weicht vom Soll ab: ' || (select string_agg(format('%s/%s/%s %s -> %s', e, l, pool, vor, nach), '; ') from vt_c c
      where c.nach - c.vor is distinct from (select count(*) from vt_n n join vt_g g on g.gk = n.gk where g.zustand = 'neu' and n.e = c.e and n.l is not distinct from c.l and n.pool = c.pool))); end if;
  -- 4d. Lernkarten-Regeln, Trigger, Fingerabdruck, Schreib-Prüfung
  for kk in select * from vt_k loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    update vt_k set karte_nach = wert where e = kk.e and l = kk.l;
  end loop;
  if exists (select 1 from vt_k where karte_vor is distinct from karte_nach) then
    fehler := fehler || ('Lernkarten-Regeln ändern sich: ' || (select string_agg(format('%s/%s: %s -> %s', e, l, karte_vor, karte_nach), ' | ') from vt_k where karte_vor is distinct from karte_nach)); end if;
  select coalesce(string_agg(cl.relname || ':' || g.tgname || ':' || md5(pg_get_triggerdef(g.oid)) || ':' || md5(p.prosrc), ',' order by cl.relname collate "C", g.tgname collate "C"), '') into trg_nach
    from pg_trigger g join pg_class cl on cl.oid = g.tgrelid join pg_proc p on p.oid = g.tgfoid
   where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild', 'aufgabe_vtest');
  if trg_vor is distinct from trg_nach then fehler := fehler || 'der Trigger-Satz hat sich während des Pakets verändert'::text; end if;
  fp_nach := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in {neu_ids}),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x where x.aufgabe_id not in {neu_ids}),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x where x.aufgabe_id not in {neu_ids}),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x where x.aufgabe_id not in {neu_ids})];
  if fp_vor is distinct from fp_nach then fehler := fehler || 'Fingerabdruck der übrigen Zeilen (aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest) hat sich geändert (Bestand berührt?)'::text; end if;
  erw := jsonb_build_object('aufgabe', n_ins, 'aufgabe_regel', n_regel_neu, 'aufgabe_fehlbild', n_fb_neu, 'aufgabe_vtest', n_vt_neu);
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' and cl.relname <> 'versuch' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using xid_;
    if cnt > 0 or erw ? tab then audit := audit || jsonb_build_object(tab, cnt); end if;
    if cnt <> coalesce((erw->>tab)::int, 0) then fehler := fehler || format('Tabelle schule.%s: %s von diesem Paket geschriebene Zeilen, erwartet %s (Nebenwirkung?)', tab, cnt, coalesce((erw->>tab)::int, 0)); end if;
  end loop;
{je_thema}  if array_length(fehler, 1) > 0 then raise exception '{kz} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  v_kurz := format('{kz} BERICHT: {kurz_fmt} | Aufgaben neu %s (test %s, korrektur %s, sicherung %s), Kennzeichen %s (Schema %s) | Regeln %s, Fehlbilder %s | Einheiten %s | Bestand unverändert, nichts gesperrt{kurz_ende}',
    {kurz_arg}, n_ins,
    (select count(*) from vt_n n join vt_g g on g.gk = n.gk where g.zustand = 'neu' and n.pool = 'test'),
    (select count(*) from vt_n n join vt_g g on g.gk = n.gk where g.zustand = 'neu' and n.pool = 'korrektur'),
    (select count(*) from vt_n n join vt_g g on g.gk = n.gk where g.zustand = 'neu' and n.pool = 'sicherung'),
    n_vt_neu, (select count(*) from vt_n n join vt_g g on g.gk = n.gk where g.zustand = 'neu' and n.schema),
    n_regel_neu, n_fb_neu, (select count(*) from vt_e){kurz_ende_arg});
  v_bericht := jsonb_build_object('lernziele', (select count(*) from vt_g), 'neu', n_grp_neu, 'fertig', n_grp_fertig,{bericht_zusatz}
    'aufgaben_neu', n_ins, 'kennzeichen_neu', n_vt_neu, 'regeln_neu', n_regel_neu, 'fehlbilder_neu', n_fb_neu,
    'soll_gesamt', jsonb_build_object('aufgaben', {n_i}, 'fehlbilder', {n_fb}, 'regeln', {n_rg}, 'schema', {n_sch}),
    'alte_testaufgaben_freigegeben', (select count(*) from vt_g g join schule.aufgabe a on a.id = g.alt_id where a.freigegeben),
    'sollantworten_richtig', n_soll_ok, 'fehlantworten_gueltig_und_falsch', n_fb_ok, 'je_lernziel_ein_ersetzendes_kennzeichen', true, 'neue_vorn_in_der_zugreihenfolge', true,
    'lernkarten_regeln_gleich', true, 'fingerabdruck_uebriger_zeilen_gleich', true, 'vtest_s_vorhanden', true, 'trigger', trg_nach, 'schreibzeilen_je_tabelle', audit, 'fehler', 0);
{ende}end $vt$;
"""


def ueberschlag_paket(gruppen, probe=False, quelle=None):
    """Kleines Paket: Regel rr.ueberschlag den Aufgaben VT1A-046…050 zuordnen (nach dem Aufgaben-Paket; die Aufgaben über die Kennzeichen gefunden)."""
    regel, kennungen = UEBERSCHLAG
    its = {it['k']: (g, it) for g in gruppen for it in g['items'] if it['k'] in kennungen}
    assert sorted(its) == sorted(kennungen) and all(it['regel'] is None and it['spaeter'] == regel for _, it in its.values())
    werte = ', '.join(f"({q(k)}, {g['e']}, {q(g['l'])})" for k, (g, _) in sorted(its.items()))
    n = len(kennungen)
    kz = 'VTW1-RR'
    modus = 'PROBELAUF (rollt am Ende ALLES zurück)' if probe else 'Einspielen'
    ende = ("  raise exception '% | PROBELAUF bestanden, ALLES zurückgerollt (nichts eingespielt)', v_kurz;\n" if probe else "  raise notice '% | eingespielt', v_kurz;\n")
    return f"""-- {kz} Regel {regel} für {n} Aufgaben ({modus}). Erzeugt mit tools/vtest_sql.py{f' (Inhalts-Commit {quelle})' if quelle else ''}. NICHT ohne den Satz des Nutzers ausführen.
-- Ordnet den Aufgaben {', '.join(kennungen)} (Lernziel ueberschlag, Einheit 44) die Regel {regel} zu (schule.aufgabe_regel, nur INSERT).
-- Text der Regel (Katalog): inhalte/plan/neuer-stil/katalog-rr-ueberschlag.json – in der Datenbank gibt es keinen Regel-Katalog (aufgabe_regel prüft nur die Schreibweise).
-- VORAUSSETZUNG: Aufgaben-Paket vtest_w1_einspielen.sql eingespielt (die Aufgaben werden über schule.aufgabe_vtest.kennung gefunden). Zustände: alle ohne Regel -> zuordnen;
-- alle mit genau dieser Regel -> nichts; sonst Abbruch. Ein Aufruf, eine Transaktion, kein BEGIN/COMMIT. Keine Lernpause nötig.
select set_config('lock_timeout', '3s', true), set_config('statement_timeout', '60s', true);
do $vtr$
declare n_da int; n_ohne int; n_gleich int; cnt int; v_kurz text; xid_ xid := pg_current_xact_id()::xid;
begin
  if to_regclass('schule.aufgabe_vtest') is null or to_regclass('schule.aufgabe_regel') is null then raise exception '{kz} ABBRUCH: erst VTEST-S und RB-S einspielen'; end if;
  create temp table vt_r on commit drop as select x.*, (select k.aufgabe_id from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id
      where k.kennung = x.k and a.einheit_id = x.e and a.variante_gruppe = x.l) id from (values {werte}) x(k, e, l);
  select count(id), count(*) filter (where id is not null and not exists (select 1 from schule.aufgabe_regel r where r.aufgabe_id = vt_r.id)),
         count(*) filter (where exists (select 1 from schule.aufgabe_regel r where r.aufgabe_id = vt_r.id and r.regel = {q(regel)})) into n_da, n_ohne, n_gleich from vt_r;
  if n_da <> {n} then raise exception '{kz} ABBRUCH: % von {n} Aufgaben gefunden – erst das Aufgaben-Paket der Welle 1 einspielen', n_da; end if;
  if n_ohne = {n} then
    insert into schule.aufgabe_regel (aufgabe_id, regel) select id, {q(regel)} from vt_r order by id;
    get diagnostics cnt = row_count;
    if cnt <> {n} then raise exception '{kz} ABBRUCH: % statt {n} Zuordnungen geschrieben', cnt; end if;
    v_kurz := format('{kz} BERICHT: {regel} %s Aufgaben zugeordnet', cnt);
  elsif n_gleich = {n} then v_kurz := '{kz} BERICHT: schon zugeordnet, nichts geändert';
  else raise exception '{kz} ABBRUCH: Zwischenstand (ohne Regel %, mit {regel} %, andere Regel %)', n_ohne, n_gleich, {n} - n_ohne - n_gleich; end if;
  if (select count(*) from schule.aufgabe_regel where xmin = xid_) <> (case when n_ohne = {n} then {n} else 0 end) then raise exception '{kz} ABBRUCH: unerwartete Schreibvorgänge'; end if;
{ende}end $vtr$;
"""


def quelle_commit(kontexte):
    """Jüngster Commit, der eine der Quelldateien der Welle berührt (die JSON-Dateien der Einheiten; bei Runde 1a mit zahlen.rechengesetze auch der Katalog-Vorschlag)."""
    dateien = [str(p.relative_to(WURZEL)) for k, nur in kontexte for p in sorted(k['ordner'].glob('*.json')) if nur is None or p.stem in nur]
    if any(k['runde'] == '1a' and 'zahlen.rechengesetze' in (nur or []) for k, nur in kontexte): dateien.append(str(KATALOG_QUELLE.relative_to(WURZEL)))
    if os.environ.get('VTEST_INHALT_COMMIT'): return os.environ['VTEST_INHALT_COMMIT'][:12]   # Abzug eines eingefrorenen Stands (ohne git)
    r = subprocess.run(['git', 'log', '-1', '--format=%H', '--', *dateien], cwd=WURZEL, capture_output=True, text=True)
    h = r.stdout.strip()[:12] or None
    lokal = subprocess.run(['git', 'status', '--porcelain', '--', *dateien], cwd=WURZEL, capture_output=True, text=True).stdout.split('\n')
    lokal = [z for z in lokal if z.strip()]
    if lokal: h = f'{h} + {len(lokal)} Datei(en) nicht im Commit (VORLÄUFIG)'
    return h


def welle_daten(nr, argv):
    gruppen, kontexte = [], []
    for runde, nur, _ in WELLEN[nr]:
        k = auswahl_nachtragen(P.kontext(**{**P.optionen(argv), 'runde': runde}), {**P.optionen(argv), 'runde': runde})
        kontexte.append((k, nur))
        gruppen += daten(k, nur)
    soll = WELLE_SOLL[nr]
    if sorted({g['e'] for g in gruppen}) != soll['einheiten']: raise SystemExit(f'Welle {nr}: Einheiten {sorted({g["e"] for g in gruppen})}, Soll {soll["einheiten"]}')
    n = sum(len(g['items']) for g in gruppen)
    if n != soll['aufgaben']: raise SystemExit(f'Welle {nr}: {n} Aufgaben, Soll {soll["aufgaben"]}')
    kn = [it['k'] for g in gruppen for it in g['items']]
    if len(set(kn)) != len(kn): raise SystemExit(f'Welle {nr}: doppelte Kennungen')
    if set(kn) & set(soll['ohne']): raise SystemExit(f'Welle {nr}: ausgeschlossene Kennungen im Paket: {sorted(set(kn) & set(soll["ohne"]))}')
    fehlt = regel_ohne_katalog(gruppen) - REGEL_OHNE_KATALOG[nr]
    if fehlt: raise SystemExit(f'Welle {nr}: Regel-Kennungen nicht im Katalog (melden, nicht anlegen): {sorted(fehlt)}')
    return gruppen, kontexte


def auswahl_nachtragen(k, opt):
    """Fehlende Auswahl-Einträge (AUSWAHL_NACHTRAG) ergänzen, wenn die Lieferung der Einheit im Ordner der Runde liegt: Kontext mit einer ergänzten Kopie der
    Auswahl-Datei neu lesen (damit auch Bestand und alte Test-Aufgabe der Einheit gelesen werden). Die Datei im Repo bleibt unverändert."""
    da = {e['schluessel'] for e in k['aw']['einheiten']}
    neu = []
    for s, runde in AUSWAHL_NACHTRAG.items():
        if s in da or runde != k['runde']: continue
        lz_mit = {x.get('lernkarte') for _, x in k['eintraege'] if x.get('thema') == s}
        if not lz_mit: continue
        pe = k['plan'][s]
        neu.append(dict(runde=runde, schluessel=s, id=pe['id'], verstehen=[l for l in pe['lz'] if l in lz_mit],
                        begruendung='VORLÄUFIG: Eintrag fehlt in vtest-1/auswahl.json, aus der Lieferung abgeleitet (tools/vtest_sql.py AUSWAHL_NACHTRAG)'))
    if not neu: return k
    aw = json.loads(json.dumps(k['aw']))
    aw['einheiten'] += neu
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / 'auswahl.json'
        f.write_text(json.dumps(aw, ensure_ascii=False), encoding='utf-8')
        k2 = P.kontext(**{**opt, 'auswahl_datei': f})
    k2['nachgetragen'] = [e['schluessel'] for e in neu]
    return k2


def regel_ohne_katalog(gruppen):
    kat = {x['kennung'] for x in json.loads(KATALOG_KENNUNGEN.read_text(encoding='utf-8'))['kennungen']}
    return {r for g in gruppen for it in g['items'] for r in [it['regel']] + [f.get('regel') for f in it['fb']] if r and r not in kat}


def welle_pakete(nr, gruppen, kontexte):
    soll = dict(aufgaben=sum(len(g['items']) for g in gruppen), fehlbilder=sum(len(it['fb']) for g in gruppen for it in g['items']),
                regeln=sum(1 for g in gruppen for it in g['items'] if it['regel']), schema=sum(1 for g in gruppen for it in g['items'] if it['schema']))
    quelle = quelle_commit(kontexte)
    titel = ', '.join(f"{k['ordner'].relative_to(WURZEL).as_posix()}{'' if ohne_liste else ' (' + ', '.join(nur) + ')'}" for (k, nur), (_, _, ohne_liste) in zip(kontexte, WELLEN[nr]))
    k0 = kontexte[0][0]
    out = [(f'vtest_w{nr}_probe.sql', paket(k0, gruppen, True, f'VTW{nr}', titel, soll, quelle)), (f'vtest_w{nr}_einspielen.sql', paket(k0, gruppen, False, f'VTW{nr}', titel, soll, quelle))]
    if nr == '1':
        out += [(f'vtest_w{nr}_ueberschlag_probe.sql', ueberschlag_paket(gruppen, True, quelle)), (f'vtest_w{nr}_ueberschlag_einspielen.sql', ueberschlag_paket(gruppen, False, quelle))]
    return out


KATALOG = WURZEL / 'inhalte/plan/neuer-stil/katalog-rr-ueberschlag.json'
KATALOG_QUELLE = WURZEL / 'inhalte/mathe-profi/vtest-1a/korrektur-nach-gegenpruefung-3.md'


def katalog(quelle=None):
    """Katalogeintrag rr.ueberschlag – Titel und Kurztext wörtlich aus dem Vorschlag des Schreibers (letzter Stand)."""
    t = KATALOG_QUELLE.read_text(encoding='utf-8')
    blk = t[t.index('## Vorschlag für den Katalog'):]
    assert re.search(r'- Kennung: `rr\.ueberschlag`', blk)
    titel = re.search(r'- Titel: (.*)', blk).group(1).strip()
    kurz = re.search(r'- Kurztext: (.*)', blk).group(1).strip()
    d = {'stand': '2026-11-29', 'hinweis': f'Katalogeintrag für rr.ueberschlag – Titel und Kurztext wörtlich aus {KATALOG_QUELLE.relative_to(WURZEL).as_posix()}'
         + (f' (Inhalts-Commit {quelle})' if quelle else '') + '. Erzeugt mit tools/vtest_sql.py --welle 1 --pakete. Die Datenbank hat keinen Regel-Katalog '
         '(schule.aufgabe_regel prüft nur die Schreibweise); eingetragen wird er in inhalte/mathe-profi/regeln-uebersicht/kennungen.json (Mathe-Profi) und daraus für die App '
         'gebaut (tools/regeln_bauen.cjs). Felder ohne Vorlage (merksatz, genau, klassen, fehlbilder) sind offen – nicht erfunden.',
         'eintrag': {'kennung': UEBERSCHLAG[0], 'art': 'rechenregel', 'name': titel, 'kurztext': kurz, 'merksatz': None, 'genau': None, 'klassen': None,
                     'themen': ['zahlen.rechengesetze'], 'fehlbilder': []},
         'zuordnung': {'paket': 'tools/tests/aus/vtest_w1_ueberschlag_einspielen.sql', 'aufgaben': UEBERSCHLAG[1]}}
    return json.dumps(d, ensure_ascii=False, indent=1) + '\n'


# ---------- Paket 6 (nach Urteil 1374): Verstehens-Aufgaben aus vtest-3, vtest-4, vtest-5 – je Etappe höchstens ein Lernziel, schon versorgte Etappen werden übersprungen ----------
# Quelldateien unverändert aus den Zweigen schreiber-vtest-3 (f8e99447), schreiber-vtest-4-k8 (10a0b168), schreiber-vtest-5-k5 (814ae9de); md5 wird beim Bau geprüft.
# NICHT im Paket (inhaltlich nicht freigegeben): funktionen.grundbegriffe, gleichungen.formeln (vtest-3), stochastik.grundbegriffe (vtest-4), groessen.proportional_teil2 (vtest-5, Datei ohne _b).
# Aufgaben mit "vorrat": true werden nicht eingespielt (tools/vtest_pruefen.py liest sie nicht mehr als Paket-Aufgaben; ein Lernziel nur aus Vorrat entfällt).
TS_SIG = 'schule.test_starten_intern(bigint, jsonb)'
TS_FTA_MD5 = '4c310a915ec15a6149dfecb1813ab3f3'   # FT-A (tools/tests/aus/fta_einspielen.sql) – live gelesen; der Test vergleicht mit tools/tests/fta_einspielen.py
PAKETE = {'6': dict(
    kz='VTP6', dateiname='vtest6',
    runden={'3': ['messen.volumen', 'daten.darstellen', 'daten.kennwerte', 'geometrie.winkel', 'zahlen.ganz', 'zahlen.potenzen_basis'],
            '4': ['funktionen.linear', 'terme.umformen_teil2'],
            '5': ['stochastik.kombinatorik', 'groessen.proportional', 'groessen.proportional_teil2_b', 'messen.koerper_darstellung', 'messen.koerper_berechnung']},
    quellen={'3': 'f8e99447', '4': '10a0b168', '5': '814ae9de'},
    md5={'vtest-3/messen.volumen': '38835757fcc2611c265a38c4d9b04cfb', 'vtest-3/daten.darstellen': '8df98065c5ece2cad16e09d2dbfa1d09',
         'vtest-3/daten.kennwerte': 'a63c7baa201fb88127ce5c53874c3e0b', 'vtest-3/geometrie.winkel': 'dbaa5d0844c46805c4a5a9343aa71f09',
         'vtest-3/zahlen.ganz': '64e5d57e819edbb23117404323a3d620', 'vtest-3/zahlen.potenzen_basis': '003c180900e77bf5e150d348840a24d2',
         'vtest-4/funktionen.linear': 'cf29f28964c619c6bb91136856c09ec6', 'vtest-4/terme.umformen_teil2': '39a0ca8f3097df9eadfaefb96a9cabba',
         'vtest-5/stochastik.kombinatorik': '264917a185e3bb3d8e6272dc4ba39271', 'vtest-5/groessen.proportional': '9662307c0febfb691702619e648937e7',
         'vtest-5/groessen.proportional_teil2_b': 'b20af8baecc5b300288751158cfff723', 'vtest-5/messen.koerper_darstellung': '1ba455ef21a0bd451d52cfaf2478ec44',
         'vtest-5/messen.koerper_berechnung': '4a5fb7a7f97b541ae8dc41deff65e27f'},
    soll=dict(lernziele=53, aufgaben=265),
    regel_ohne_katalog=set()),
# Paket 7 (Urteil 1379): die vier Themen, die Paket 6 ausgelassen hat (Dateien an festen Commits, unverändert). Voraussetzung: Paket 6 ist eingespielt.
# block: eigene Platz-Blöcke 7, 8, 9 (Paket 6 und die Wellen nutzen 1 bis 6) – so kann kein Platz (reihenfolge) mit einer früheren Lieferung kollidieren, auch nicht in der
# Einheit 304 (groessen.proportional_teil2: Paket 6 hat dort faktor, graph in Block 6, Paket 7 vervielfachen, pruefen in Block 9).
# Vorrat: groessen.proportional_teil2 VT5-036 bis 040 (Lernziel erkennen) sind Vorrat, VT5-036 trägt trotzdem pool test und ersetzt_test – nicht im Paket; Etappe „begriff“ hat dann VT5-046 (pruefen) als Test.
'7': dict(
    kz='VTP7', dateiname='vtest7', paket6_datei='vtest6_einspielen.sql',
    runden={'3': ['funktionen.grundbegriffe', 'gleichungen.formeln'], '4': ['stochastik.grundbegriffe'], '5': ['groessen.proportional_teil2']},
    quellen={'3': '7f8788f1', '4': '0e830812', '5': 'b9c2bdf3'},
    block={'3': 7, '4': 8, '5': 9},
    md5={'vtest-3/funktionen.grundbegriffe': 'cc08c66336be26d5bebffc49c0b62a8e', 'vtest-3/gleichungen.formeln': '4e794840a871c1f7187a3cb388830866',
         'vtest-4/stochastik.grundbegriffe': '320648fa84cabe6a2a6d4da3a0e3a769', 'vtest-5/groessen.proportional_teil2': '451cc23452c716ab7f32de58a4da719b'},
    soll=dict(lernziele=12, aufgaben=60),
    kopf="""-- PAKET 7 (Urteil 1379): vier Themen, die Paket 6 ausgelassen hat – funktionen.grundbegriffe (Einheit 16), gleichungen.formeln (21, nur zwei_schritte und einsetzen), stochastik.grundbegriffe (31),
-- groessen.proportional_teil2 (304, nur vervielfachen und pruefen). Paket 6 darf als eingespielt vorausgesetzt werden, wird aber nicht verlangt: dieses Paket liegt auf eigenen Plätzen
-- (reihenfolge: Test max_r + 80000 + 1000·Block + Nr., Korrektur/Sicherung −100000 + 1000·Block + laufende Nr. mit Block 7, 8, 9; Paket 6 und die Wellen 1 bis 3 nutzen Block 1 bis 6) und
-- auf eigenen Kennungen (VT3-064 bis 136 ohne die Vorrat-Lücken, VT4-066 bis 080, VT5-041 bis 050). Ist ein Platz der Einheit oder eine Kennung trotzdem belegt, bricht das Paket hart ab (Befund „Platz belegt“ / „Kennung schon vergeben“, alles zurück).
-- NICHT im Paket: Aufgaben mit „vorrat“: true (funktionen.grundbegriffe: 10 Zusatzaufgaben VT3-065, 070, 074, 077, 080, 084, 088, 091, 095, 098, je eine Korrektur- und eine Sicherungs-Aufgabe der fünf Lernziele; groessen.proportional_teil2: VT5-036 bis 040, das ganze Lernziel erkennen).
-- VT5-036 trägt pool test und ersetzt_test, ist aber Vorrat und wird nicht eingespielt: für die Etappe „begriff“ der Einheit 304 ist VT5-046 (Lernziel pruefen) die Test-Aufgabe.
""",
    regel_ohne_katalog=set()),
# Paket 8 (Urteile 1392/1394): fünf Themen aus vtest-8 (Brüche, Dezimalzahlen) und vtest-9 (LGS, Kreisberechnung, gebrochen-rationale Funktionen). Voraussetzung: Pakete 6 und 7 eingespielt (nicht verlangt).
# block: auswahl.json trägt für die Runden 8 und 9 je „Block 10“ (Stand der Schreiber-Zweige, unverändert übernommen). Block 10 (Test-Platz max_r + 90000 + Nr.) liegt in den Einheiten 9, 10, 15, 22 und 29
# auf den Plätzen der Bestands-Berichtigungen (BB3, BB5, BB8a, BBT1, BB7: 90001 bis 90863) – z. B. Einheit 9: 861 + 90000 + 1 = 90862 = BB8-007. Darum eigene Blöcke 11 (Runde 8) und 12 (Runde 9).
# alt_live: In Einheit 29 weichen drei aktive Alt-Tests (umfang, flaeche, zusammengesetzt) von inhalte/themen ab: sie stammen aus den Berichtigungs-Paketen BBT1 (BBT1-03, BBT1-04) und BB7 (BB7-14);
# ihr Inhalt wird aus den Paket-Dateien gelesen und ersetzt für den Fingerabdruck der „alten Test-Aufgabe“ die historische Fassung.
'8': dict(
    kz='VTP8', dateiname='vtest8', paket6_datei='vtest6_einspielen.sql',
    runden={'8': ['bruch.brueche', 'bruch.dezimal'], '9': ['gleichungen.lgs2', 'messen.kreisberechnung', 'funktionen.gebrochen']},
    quellen={'8': 'e6ecb4e3', '9': 'f4cc87fb'},
    block={'8': 11, '9': 12},
    plan_id={'funktionen.gebrochen': 15},      # Einheit 15 (Auftrag 1394; BB5-01 und BB8-033 liegen dort, Lernziel achsenpunkte); in auswahl.json/rollend-einheiten.json steht keine id
    alt_live={('messen.kreisberechnung', 'umfang'): ('bbt1/testaufgaben1_einspielen.sql', 'BBT1-03'),
              ('messen.kreisberechnung', 'flaeche'): ('bbt1/testaufgaben1_einspielen.sql', 'BBT1-04'),
              ('messen.kreisberechnung', 'zusammengesetzt'): ('bb7/bestand_berichtigung7_einspielen.sql', 'BB7-14')},
    md5={'vtest-9/gleichungen.lgs2': 'cf371900d53aee6d2d3b5227f4c8cdd4', 'vtest-9/messen.kreisberechnung': '389f332cf236eafe7d5ced42101e868e',
         'vtest-9/funktionen.gebrochen': '91b5aee80daec21b7be3e2aaf339f2fe', 'vtest-8/bruch.brueche': '3a64054127a6fe9c09805712ddf336a2',
         'vtest-8/bruch.dezimal': 'd052d09a41f3f0b46d02b4b870db5b5a'},
    soll=dict(lernziele=42, aufgaben=210),
    kopf="""-- PAKET 8 (Urteile 1392/1394): fünf Themen – bruch.brueche (Einheit 9, 14 Lernziele), bruch.dezimal (10, 8), gleichungen.lgs2 (22, 9), messen.kreisberechnung (29, 6), funktionen.gebrochen (15, 5).
-- Pakete 6 und 7 dürfen als eingespielt vorausgesetzt werden, werden aber nicht verlangt (andere Einheiten, andere Kennungen VT8-001 bis 110, VT9-001 bis 100).
-- PLÄTZE (reihenfolge): eigene Blöcke 11 (Brüche, Dezimalzahlen) und 12 (LGS, Kreis, gebrochen-rationale Funktionen): Test max_r + 80000 + 1000·Block + Nr. (Einheit 15 ohne max_r: ab 0), Korrektur/Sicherung
-- −100000 + 1000·Block + laufende Nr. Block 10 (Vorgabe der Schreiber-Zweige) läge auf den Plätzen der Bestands-Berichtigungen (90001 bis 90863). Ist ein Platz oder eine Kennung trotzdem belegt, bricht das Paket hart ab.
-- ALTE TEST-AUFGABEN IN EINHEIT 29: Die live aktiven Test-Aufgaben der Lernziele umfang, flaeche und zusammengesetzt (Plätze 90630, 90637, 90660) weichen von inhalte/themen ab; sie stammen aus den Paketen
-- BBT1 (BBT1-03, BBT1-04) und BB7 (BB7-14). Das Paket erkennt als „alte Test-Aufgabe“ genau diese Fassungen (Frage, Antworten, Lösung, Teilfähigkeit); steht live etwas anderes da, bricht es ab
-- („alte Test-Aufgabe … gefunden, erwartet genau 1“). In diesen drei Lernzielen ersetzt der neue Verstehens-Test eine bereits anspruchsvolle Aufgabe (Stufe 3 bzw. 2, Typ transfer, verknuepfen bzw. ohne).
-- NICHT GEBUNDEN: karte_buchen, einheit_lesen_intern (STUFE3-REGEL), api.schule_lernstand, schule.reise_karte (KIND-S1) – das Paket liest und ändert sie nicht.
""",
    regel_ohne_katalog=set())}


def paket_quellen(nr):
    """(Pfad relativ zu inhalte/mathe-profi, md5) aller Quelldateien des Pakets; weicht eine vom festen Stand ab, bricht der Bau ab (die Dateien müssen unverändert sein)."""
    pk = PAKETE[nr]
    out = []
    for runde, dateien in pk['runden'].items():
        for st in dateien:
            ordner = Path(P.lesen(WURZEL / 'inhalte/mathe-profi/vtest-1/auswahl.json')['runden'][runde]['ordner']).name
            f = WURZEL / 'inhalte/mathe-profi' / ordner / f'{st}.json'
            h = hashlib.md5(f.read_bytes()).hexdigest()
            soll = pk['md5'].get(f'{ordner}/{st}')
            if h != soll: raise SystemExit(f'Paket {nr}: {ordner}/{st}.json hat md5 {h}, erwartet {soll} (die Quelldatei muss unverändert sein)')
            out.append((f'{ordner}/{st}.json', h))
    return out


def paket_kontext(nr, runde, argv):
    """Kontext EINER Runde, beschränkt auf die Themendateien des Pakets: Auswahl im Speicher (nur diese Einheiten der Runde, „verstehen“ nur Lernziele mit Nicht-Vorrat-Aufgaben).
    Die Datei inhalte/mathe-profi/vtest-1/auswahl.json bleibt unverändert."""
    opt = P.optionen(argv)
    src_datei = Path(opt['auswahl_datei'] or WURZEL / 'inhalte/mathe-profi/vtest-1/auswahl.json')
    src = P.lesen(src_datei)
    ordner = Path(opt['ordner'] or WURZEL / src['runden'][runde]['ordner'])
    dateien = PAKETE[nr]['runden'][runde]
    ok = {}
    for st in dateien:
        for x in P.lesen(ordner / f'{st}.json')['aufgaben']:
            if x.get('vorrat') is True: continue
            ok.setdefault(x['thema'], []).append(x['lernkarte'])
    ein = [dict(e, verstehen=[l for l in e['verstehen'] if l in ok[e['schluessel']]]) for e in src['einheiten'] if str(e.get('runde')) == runde and e['schluessel'] in ok]
    if {e['schluessel'] for e in ein} != set(ok): raise SystemExit(f'Runde {runde}: Einheiten ohne Eintrag in auswahl.json: {sorted(set(ok) - {e["schluessel"] for e in ein})}')
    for e in ein:      # Einheit ohne id in auswahl.json (funktionen.gebrochen, Runde 9: plan_zusatz.id null): die id des Pakets (nur im Speicher; die Datei bleibt unverändert)
        pid = PAKETE[nr].get('plan_id', {}).get(e['schluessel'])
        if pid is not None and e.get('id') is None:
            e['id'] = pid
            if e.get('plan_zusatz') and e['plan_zusatz'].get('id') is None: e['plan_zusatz'] = {**e['plan_zusatz'], 'id': pid}
    aw = {**src, 'einheiten': ein}
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / 'auswahl.json'
        f.write_text(json.dumps(aw, ensure_ascii=False), encoding='utf-8')
        k = P.kontext(**{**opt, 'runde': runde, 'auswahl_datei': f, 'ordner': ordner, 'nur_dateien': set(dateien)})
    if runde in PAKETE[nr].get('block', {}): k['block'] = PAKETE[nr]['block'][runde]      # eigener Platz-Block des Pakets (Paket 7)
    return k


def alt_live(datei, kennung):
    """Alte Test-Aufgabe, wie sie LIVE aktiv ist: Inhalt der neuen (berichtigten) Aufgabe aus einem früheren Berichtigungs-Paket (tools/tests/aus/<datei>, Zeile <kennung>).
    Rückgabe: frage, antworten, loesung, teilfaehigkeit, Platz, Stufe – so, wie schule.aufgaben_einfuegen sie aus der Zeile des Pakets (Feld f, a, o, t, r, s) schreibt."""
    t = (AUS / datei).read_text(encoding='utf-8')
    zeilen = []
    for x in t.split('\n'):
        if not x.startswith(f"    ('{kennung}', "): continue
        for b in re.findall(r'\$bbj\$(.*?)\$bbj\$', x, re.S):
            try: d = json.loads(b)
            except ValueError: continue
            if isinstance(d, dict) and {'l', 'p', 'f', 'o', 'r'} <= set(d): zeilen.append(d)
    if len(zeilen) != 1 or zeilen[0]['p'] != 'test': raise SystemExit(f'{datei}: {kennung}: {len(zeilen)} Test-Zeilen gefunden (erwartet genau 1)')
    zeile = zeilen[0]
    return dict(f=zeile['f'], a=zeile.get('a'), o=zeile['o'], t=zeile['t'], r=zeile['r'], s=zeile.get('s'), g=zeile.get('g'), l=zeile['l'], y=zeile.get('y'), row=zeile)


def alt_live_setzen(pk, gruppen):
    """Paket 8: die live aktiven Alt-Tests (aus Berichtigungs-Paketen) ersetzen die historische Fassung aus inhalte/themen als „alte Test-Aufgabe“ der Gruppe."""
    for (s, l), (datei, kennung) in pk.get('alt_live', {}).items():
        g = [x for x in gruppen if x['s'] == s and x['l'] == l]
        if len(g) != 1: raise SystemExit(f'alt_live {s}/{l}: {len(g)} Gruppen gefunden')
        g = g[0]
        a = alt_live(datei, kennung)
        if a['l'] != l: raise SystemExit(f'alt_live {s}/{l}: {kennung} gehört zum Lernziel {a["l"]}')
        if (g['af'], g['aa'], g['ao']) == (a['f'], a['a'], a['o']): raise SystemExit(f'alt_live {s}/{l}: unterscheidet sich nicht von der historischen Test-Aufgabe (Eintrag überflüssig)')
        g['hist'] = dict(af=g['af'], aa=g['aa'], ao=g['ao'], alt_t=g['alt_t'])
        g.update(af=a['f'], aa=a['a'], ao=a['o'], alt_t=a['t'], alt_platz=a['r'], alt_quelle=f'{datei} {kennung}')


def paket_daten(nr, argv):
    pk = PAKETE[nr]
    paket_quellen(nr)
    gruppen, kontexte = [], []
    for runde in pk['runden']:
        k = paket_kontext(nr, runde, argv)
        kontexte.append(k)
        gruppen += daten(k)
    for g in gruppen:
        c = Counter(it['pool'] for it in g['items'])
        if (c['test'], c['korrektur'], c['sicherung']) != (1, 2, 2): raise SystemExit(f'{g["gk"]}: {dict(c)} (verlangt je Lernziel 1 Test, 2 Korrektur, 2 Sicherung)')
    alt_live_setzen(pk, gruppen)
    kn = [it['k'] for g in gruppen for it in g['items']]
    if len(set(kn)) != len(kn): raise SystemExit(f'Paket {nr}: doppelte Kennungen')
    soll = pk['soll']
    if len(gruppen) != soll['lernziele'] or len(kn) != soll['aufgaben']: raise SystemExit(f'Paket {nr}: {len(gruppen)} Lernziele / {len(kn)} Aufgaben, Soll {soll["lernziele"]} / {soll["aufgaben"]}')
    fehlt = regel_ohne_katalog(gruppen) - pk['regel_ohne_katalog']
    if fehlt: raise SystemExit(f'Paket {nr}: Regel-Kennungen nicht im Katalog (melden, nicht anlegen): {sorted(fehlt)}')
    return gruppen, kontexte


def paket_pakete(nr, gruppen, kontexte):
    pk = PAKETE[nr]
    soll = dict(aufgaben=sum(len(g['items']) for g in gruppen), fehlbilder=sum(len(it['fb']) for g in gruppen for it in g['items']),
                regeln=sum(1 for g in gruppen for it in g['items'] if it['regel']), schema=sum(1 for g in gruppen for it in g['items'] if it['schema']))
    quelle = ', '.join(f'vtest-{r} {c}' for r, c in sorted(pk['quellen'].items())) + f'; Dateien unverändert, md5 in inhalte/plan/vtest-paket-{nr}.md'
    titel = ', '.join(f"{k['ordner'].relative_to(WURZEL).as_posix()} ({', '.join(pk['runden'][k['runde']])})" for k in kontexte)
    zusatz = pk.get('kopf', '')
    out = [(f"{pk['dateiname']}_probe.sql", paket(kontexte[0], gruppen, True, pk['kz'], titel, soll, quelle, etappe=True, kopf_zusatz=zusatz)),
           (f"{pk['dateiname']}_einspielen.sql", paket(kontexte[0], gruppen, False, pk['kz'], titel, soll, quelle, etappe=True, kopf_zusatz=zusatz))]
    return out


def paket_uebersicht(nr, gruppen, kontexte):
    print(f'Paket {nr}: {len(gruppen)} Lernziele, {sum(len(g["items"]) for g in gruppen)} Aufgaben in {len({g["e"] for g in gruppen})} Einheiten')
    for k in kontexte:
        if k['vorrat']: print(f'  Runde {k["runde"]}: {len(k["vorrat"])} Vorrat-Aufgaben nicht im Paket ({", ".join(sorted({f"{s}/{l}" for s, l, _ in k["vorrat"]}))})')
    uebersicht(gruppen)


def pakete(k, gruppen):
    n = f'vtest{k["runde"]}'
    return [(f'{n}_probe.sql', paket(k, gruppen, True)), (f'{n}_einspielen.sql', paket(k, gruppen, False))]


def uebersicht(gruppen):
    print(f'{len(gruppen)} Verstehens-Lernziele, {sum(len(g["items"]) for g in gruppen)} Aufgaben, {sum(len(i["fb"]) for g in gruppen for i in g["items"])} Fehlbilder, '
          f'{sum(1 for g in gruppen for i in g["items"] if i["schema"])} Schema-Kennzeichen')
    for g in gruppen:
        print(f'  {g["gk"]:34} ' + '  '.join(f'{i["k"]}:{i["pool"][:4]}@{i["nr"]}{"*S" if i["schema"] else ""}' for i in g['items']))


def schreiben(out, argv, extra=()):
    """out: Pakete unter tools/tests/aus; extra: (Pfad, Text) weitere erzeugte Dateien (Katalog)."""
    for pfad, t in extra:
        if '--pruefen' in argv:
            if not pfad.exists() or pfad.read_text(encoding='utf-8') != t: print('nicht auf dem Stand:', pfad.name, file=sys.stderr); sys.exit(1)
        else:
            pfad.write_text(t, encoding='utf-8'); print(f'`{pfad.relative_to(WURZEL)}` geschrieben ({len(t.encode("utf-8"))} Bytes, md5 `{md5(t)}`)')
    for nm, t in out:
        assert len(t.encode('utf-8')) < 3_000_000 and not re.search(r'^\s*\\', t, re.M) and not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I), nm
    if '--pruefen' in argv:
        alt = [nm for nm, t in out if not (AUS / nm).exists() or (AUS / nm).read_text(encoding='utf-8') != t]
        if alt: print('nicht auf dem Stand:', ', '.join(alt), file=sys.stderr); sys.exit(1)
        print('OK'); return
    print('| Datei | Bytes | md5 |\n|---|---|---|')
    for nm, t in out:
        (AUS / nm).write_text(t, encoding='utf-8')
        print(f'| `tools/tests/aus/{nm}` | {len(t.encode("utf-8"))} | `{md5(t)}` |')


def abzug(commit, *args):
    """Führt dieses Werkzeug in einem Abzug aus: inhalte/ aus `commit`, tools/ und supabase/ von jetzt, Pakete von jetzt. Rückgabe: stdout. Kein git nötig."""
    with tempfile.TemporaryDirectory() as d:
        arch = subprocess.run(['git', 'archive', commit, 'inhalte'], cwd=WURZEL, capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', d], input=arch, check=True)
        for x in ('tools', 'supabase'):
            shutil.copytree(WURZEL / x, Path(d) / x, ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copyfile(KATALOG, Path(d) / KATALOG.relative_to(WURZEL))   # erzeugte Datei (Ausgabe der Welle 1), nicht Inhalt: Stand von jetzt vergleichen
        env = {**os.environ, 'VTEST_INHALT_COMMIT': subprocess.run(['git', 'rev-parse', commit], cwd=WURZEL, capture_output=True, text=True, check=True).stdout.strip(),
               'VTEST_ROH': '1'}
        p = subprocess.run([sys.executable, '-I', str(Path(d) / 'tools/vtest_sql.py'), *args], capture_output=True, text=True, env=env)
        if p.returncode != 0: raise SystemExit(f'Abzug {commit[:12]} {args}: {p.stderr[-800:]}')
        return p.stdout


def items_json(gruppen):
    """Vergleichbare Form aller Aufgaben einer Welle (Kennung -> Inhalt, Platz, Regel, Fehlbilder, Schema)."""
    return {it['k']: dict(gk=g['gk'], e=g['e'], l=g['l'], pool=it['pool'], row=it['row'], nr=it['nr'], regel=it['regel'], fb=it['fb'], schema=it['schema'])
            for g in gruppen for it in g['items']}


PLATZ_VERSATZ = 100   # Platz der berichtigten Aufgabe (jede Rolle) = alter Platz + 100 (im selben 1000er-Block der Runde; keine Reservierung – das Paket prüft nur, dass er frei ist)


def zeilen_sql(items, ids, verschiebe=0):
    """VALUES-Zeilen (k, id, e, l, pool, nrow, nr, nf, na, regel, fb, schema, regel_spaeter) – Spalten wie vt_n des Einspiel-Pakets, damit SOLL/FB_VGL gelten."""
    out = []
    for k in sorted(items):
        x = items[k]
        row = dict(x['row'])
        nr = x['nr'] + verschiebe
        if verschiebe: row['r'] = nr
        out.append(f"    ({q(k)}, {ids[k] if ids and k in ids else 'null::bigint'}, {x['e']}, {q(x['l'])}, {q(x['pool'])}, {j(row)}, {nr}, {j(row['f'])}, {jn(row.get('a'))}, {q(x['regel'])}, {j(x['fb'])}, "
                   f"{'true' if x['schema'] else 'false'}, null::text)")
    return (',' + chr(10)).join(out)


def austausch_paket(name, probe=False, ids=None):
    """Berichtigung eingespielter Verstehens-Aufgaben (Rollen test, korrektur, sicherung) nach dem Muster der Bestands-Berichtigung (inhalte/mathe-profi/bestand-berichtigung-3/README.md):
    je Kennung die berichtigte Aufgabe NEU einfügen, Fehlbilder und Regel schreiben, die alte sperren (freigegeben = false), nichts löschen, Versuche unberührt;
    das Kennzeichen schule.aufgabe_vtest (Kennung eindeutig) wird auf die neue Aufgabe umgehängt. ids: nur für den lokalen Test (Nachbau hat andere ids)."""
    cfg = {**AUSTAUSCH[name], 'ids': ids or AUSTAUSCH[name]['ids']}
    nr = cfg['welle']
    gruppen, kontexte = welle_daten(nr, [])
    jetzt = items_json(gruppen)
    vorher = json.loads(abzug(EINGEFROREN[nr], '--welle', nr, '--items-json'))
    anders = sorted(k for k in jetzt if jetzt[k] != vorher.get(k))
    if sorted(set(jetzt) ^ set(vorher)): raise SystemExit(f'Austausch {name}: Kennungen hinzugekommen/weggefallen: {sorted(set(jetzt) ^ set(vorher))}')
    if anders != sorted(cfg['kennungen']): raise SystemExit(f'Austausch {name}: geändert sind {anders}, im Paket vorgesehen {sorted(cfg["kennungen"])}')
    if set(cfg['ids']) - set(anders): raise SystemExit(f'Austausch {name}: ids für nicht geänderte Kennungen {sorted(set(cfg["ids"]) - set(anders))}')
    for k in anders:
        a, b = jetzt[k], vorher[k]
        for f in ('gk', 'e', 'l', 'pool', 'nr'):
            if a[f] != b[f]: raise SystemExit(f'{k}: {f} hat sich geändert ({b[f]} -> {a[f]})')
        if a['schema'] != b['schema'] or (a['pool'] == 'test' and a['schema']): raise SystemExit(f'{k}: Schema-Kennzeichen ändert sich oder Test-Aufgabe als Schema')
        for f in ('s', 'l', 't', 'p'):   # Typ (g), Form und Antworttyp (y) dürfen sich mit der Neufassung ändern (Bericht der Schreiber); Stufe, Lernkarte, Teilfähigkeit, Pool nicht
            if a['row'].get(f) != b['row'].get(f): raise SystemExit(f'{k}: {f} hat sich geändert ({b["row"].get(f)} -> {a["row"].get(f)}) – gleiche Stufe/Lernkarte/Teilfähigkeit verlangt')
    quelle = quelle_commit(kontexte)
    n = len(anders)
    n_fb = sum(len(jetzt[k]['fb']) for k in anders)
    n_rg = sum(1 for k in anders if jetzt[k]['regel'])
    alt_sql = zeilen_sql({k: vorher[k] for k in anders}, cfg['ids'])
    neu_sql = zeilen_sql({k: jetzt[k] for k in anders}, None, PLATZ_VERSATZ)
    kz = f'VTA{nr}'
    vs = vtest_s_md5()
    vs_pruef = '\n     or '.join(f"md5((select prosrc from pg_proc where oid = to_regprocedure({q(f)}))) is distinct from '{m}'" for f, m in sorted(vs.items()))
    ende = ("  raise exception '%', v_kurz || ' | PROBELAUF bestanden, ALLES zurückgerollt (nichts eingespielt) | Einzelheiten: ' || v_bericht::text;\n" if probe
            else "  raise notice '%', v_kurz || ' | eingespielt | Einzelheiten: ' || v_bericht::text;\n")
    soll_alt = SOLL('za')
    rollen = ', '.join(f'{p} {sum(1 for k in anders if jetzt[k]["pool"] == p)}' for p in ('test', 'korrektur', 'sicherung'))
    wechsel = '; '.join(f'{k}: ' + ', '.join(f'{nm} {vorher[k]["row"].get(f) or "–"} -> {jetzt[k]["row"].get(f) or "–"}' for f, nm in (('g', 'Typ'), ('form', 'Form'), ('y', 'Antwortform'))
                                         if vorher[k]['row'].get(f) != jetzt[k]['row'].get(f)) for k in anders
                        if any(vorher[k]['row'].get(f) != jetzt[k]['row'].get(f) for f in ('g', 'form', 'y')))
    ohne_id = [k for k in anders if k not in cfg['ids']]
    ohne_text = (f'; {len(ohne_id)} ({", ".join(ohne_id)}) werden über den eingespielten Inhalt gefunden (Einheit, Pool, Etappe, Platz, Frage, Antworten: '
                 'genau eine Aufgabe) und müssen im Zustand „alt“ die Aufgabe ihrer (eindeutigen) Kennung sein' if ohne_id else '')
    return f"""-- {kz} Berichtigung von {n} eingespielten Verstehens-Aufgaben der Welle {nr} ({'PROBELAUF (rollt am Ende ALLES zurück)' if probe else 'Einspielen'}): {', '.join(anders)}.
-- Erzeugt mit tools/vtest_sql.py --austausch {name} (Inhalts-Commit {quelle}; eingespielter Stand {EINGEFROREN[nr][:12]}). NICHT ohne den Satz des Nutzers ausführen.
-- Grund: inhalte/mathe-profi/vtest-1/bericht-welle1-nachbesserung.md. Verfahren wie Bestands-Berichtigung (inhalte/mathe-profi/bestand-berichtigung-3/README.md):
-- freigegebene Aufgaben sind unveränderlich – je Kennung die berichtigte Aufgabe NEU einfügen (gleiche Einheit, Etappe, Pool, Stufe, Teilfähigkeit, Schema-Kennzeichen;
-- Rollen: {rollen}). Typ, Form und Antwortform kommen aus der Neufassung und ändern sich bei: {wechsel or 'keiner'}.
-- Platz = alter Platz + {PLATZ_VERSATZ}. Das ist KEINE Reservierung und kein Schutz gegen andere Schreiber: Hat jemand vorher auf diesen Platz geschrieben, bricht das
-- Paket ab (geprüft vor und nach den Sperren, nach dem Einfügen genau eine Aufgabe auf dem Platz) – es verhindert nur, dass es selbst doppelt belegt.
-- Fehlbilder und Regel schreiben, die alte Aufgabe sperren (freigegeben = false;
-- dafür je Einheit kurz Status 'geprueft' und zurück, Einheitszeile danach gleich). Keine Zeile wird gelöscht; Versuche, Sitzungen, Lernstände bleiben.
-- Kennzeichen schule.aufgabe_vtest: Die Kennung ist eindeutig (aufgabe_vtest_kennung_key), eine zweite Zeile mit derselben Kennung geht nicht. Die Zeile der Kennung
-- wird darum auf die neue Aufgabe UMGEHÄNGT (nur aufgabe_id; kennung, ersetzt_test, schema, am bleiben). Die gesperrte alte Aufgabe hat danach kein Kennzeichen;
-- sie wird in keinem Modus gezogen (alle Auswahlen verlangen a.freigegeben). Test-Rollen: je Etappe bleibt genau eine ersetzende Test-Aufgabe (die neue);
-- Korrektur/Sicherung (ersetzt_test leer): Zahl freigegebener gekennzeichneter und Verstehens-Aufgaben je Etappe und Pool bleibt gleich.
-- VORAUSSETZUNG: RB-S, FT-S, VTEST-S, Welle {nr} eingespielt. Kennnummern-Probe: {len(cfg['ids'])} Kennungen mit live gelesener alter id{ohne_text}.
-- Für alle: eingespielter Inhalt (alle Felder, Regel, Fehlbilder, Kennzeichen). Alle oder keins: ein offener Verweis auf eine alte
-- Aufgabe (laufende Sitzung jeder Art – Flugtest, Korrektur, Nachtest –, offene Mischkarte, falscher 1. Anlauf in der Übung ohne Folgeversuch) bricht ab.
-- Zustände: alle alt -> berichtigen; alle schon berichtigt -> nichts; gemischt -> Abbruch.
-- Selbstprüfung: {n} neu = {n} gesperrt = {n} umgehängt, Soll-Vergleich, Antwortprobe (Soll-Antwort richtig, jedes Fehlbild erkannt), Rollenprüfung (oben),
-- Fingerabdruck aller übrigen Zeilen, Schreib-Prüfung (xmin) über das Schema ohne versuch.
-- LERNPAUSE: ja (Minuten), wie bei der Bestands-Berichtigung. Ein Aufruf, eine Transaktion, kein BEGIN/COMMIT.
select set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
do $vta$
declare z record; za record; neu schule.aufgabe; fehler text[] := '{{}}'; gef text[]; f jsonb; v jsonb; b jsonb; cnt bigint; tr record; v_vor jsonb; v_nach jsonb;
  n_alt int := 0; n_fertig int := 0; n_ins int := 0; n_gesperrt int := 0; n_um int := 0; n_fb_neu int := 0; n_rg_neu int := 0; n_soll_ok int := 0; n_fb_ok int := 0; id_neu bigint;
  vt_vor jsonb; fp_vor text[]; fp_nach text[]; erw jsonb; audit jsonb := '{{}}'; tab text; xid_ xid := pg_current_xact_id()::xid; v_kurz text; v_bericht jsonb;
begin
  if to_regclass('schule.aufgabe_vtest') is null or to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null
     or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null
     or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null
     or {vs_pruef} then
    raise exception '{kz} ABBRUCH: erst RB-S, FT-S und VTEST-S einspielen (Tabellen und Funktionstexte exakt im Stand von VTEST-S)'; end if;
  create temp table vt_a on commit drop as select x.* from (values
{alt_sql}
  ) x(k, id, e, l, pool, nrow, nr, nf, na, regel, fb, schema, regel_spaeter);
  create temp table vt_x on commit drop as select x.*, null::bigint alt_id, null::text zustand from (values
{neu_sql}
  ) x(k, id, e, l, pool, nrow, nr, nf, na, regel, fb, schema, regel_spaeter);
  -- 1. Kennnummern-Probe (bzw. Erkennung über den Inhalt) und Zustand je Kennung
  for za in select * from vt_a order by k collate "C" loop
    select * into z from vt_x where k = za.k;
    if za.id is null then
      select count(*), min(x.id) into cnt, id_neu from schule.aufgabe x where x.einheit_id = za.e and x.pool = za.pool and x.variante_gruppe = za.l
         and x.reihenfolge = za.nr and x.frage is not distinct from za.nf and x.antworten is not distinct from za.na;
      if cnt <> 1 then fehler := fehler || format('%s: alte Aufgabe über den Inhalt %s-mal gefunden (erwartet genau 1)', za.k, cnt); continue; end if;
      update vt_a set id = id_neu where k = za.k; za.id := id_neu;
    end if;
    select * into neu from schule.aufgabe where id = za.id;
    if neu.id is null then fehler := fehler || format('%s: alte Aufgabe %s fehlt', za.k, za.id); continue; end if;
    if (neu.einheit_id, neu.variante_gruppe, neu.pool) is distinct from (za.e, za.l, za.pool) then
      fehler := fehler || format('%s: Aufgabe %s hat Einheit/Etappe/Pool %s/%s/%s, erwartet %s/%s/%s', za.k, za.id, neu.einheit_id, neu.variante_gruppe, neu.pool, za.e, za.l, za.pool); continue; end if;
    if (select ei.status from schule.einheit ei where ei.id = za.e) is distinct from 'freigegeben' then fehler := fehler || format('%s: Einheit %s nicht freigegeben', za.k, za.e); continue; end if;
    -- Inhalt der alten Aufgabe = eingespielter Stand (alle Felder außer freigegeben; Regel, Fehlbilder)
    neu.freigegeben := true;
    if {soll_alt.replace('neu.', 'neu.')} or {FB_VGL.replace('@', 'za')} then
      fehler := fehler || format('%s: Aufgabe %s hat nicht den eingespielten Inhalt (Kennnummer oder Stand falsch)', za.k, za.id); continue; end if;
    select count(*), min(x.id) into cnt, id_neu from schule.aufgabe x where x.einheit_id = z.e and x.frage is not distinct from z.nf and x.antworten is not distinct from z.na;
    if (select k.aufgabe_id from schule.aufgabe_vtest k where k.kennung = za.k) is not distinct from za.id
       and (select x.freigegeben from schule.aufgabe x where x.id = za.id) and cnt = 0 then
      if (case when za.pool = 'test' then (select k.ersetzt_test is null or k.schema from schule.aufgabe_vtest k where k.kennung = za.k)
               else (select k.ersetzt_test is not null or k.schema is distinct from za.schema from schule.aufgabe_vtest k where k.kennung = za.k) end) then
        fehler := fehler || format('%s: Kennzeichen passt nicht zur Rolle %s (Test: ersetzt_test gesetzt, kein Schema; sonst ersetzt_test leer, Schema wie eingespielt)', za.k, za.pool); continue; end if;
      if exists (select 1 from schule.aufgabe x where x.einheit_id = z.e and x.reihenfolge = z.nr) then
        fehler := fehler || format('%s: Platz %s in Einheit %s ist schon belegt', za.k, z.nr, z.e); continue; end if;
      update vt_x set zustand = 'alt' where k = za.k; n_alt := n_alt + 1;
    elsif cnt = 1 and (select k.aufgabe_id from schule.aufgabe_vtest k where k.kennung = za.k) is not distinct from id_neu
          and not (select x.freigegeben from schule.aufgabe x where x.id = za.id) then
      update vt_x set zustand = 'fertig', id = id_neu where k = za.k; n_fertig := n_fertig + 1;
    else
      fehler := fehler || format('%s: Zwischenstand (Kennzeichen auf %s, alte freigegeben %s, neue %s-mal da) – nicht von diesem Paket', za.k,
        (select k.aufgabe_id from schule.aufgabe_vtest k where k.kennung = za.k), (select x.freigegeben from schule.aufgabe x where x.id = za.id), cnt);
    end if;
  end loop;
  update vt_x x set alt_id = va.id from vt_a va where va.k = x.k;
  if n_alt > 0 and n_fertig > 0 then fehler := fehler || format('Mischstand: %s alt, %s schon berichtigt', n_alt, n_fertig); end if;
  if array_length(fehler, 1) > 0 then raise exception '{kz} ABBRUCH, nichts geändert (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  -- 2. Berichtigen (nur im Zustand alt)
  if n_alt > 0 then
    perform 1 from schule.einheit where id in (select e from vt_x) order by id for no key update;
    perform pg_advisory_xact_lock(hashtext('schule_test'), x.id::int) from (select l.id from schule.lernender l order by l.id) x;   -- Test-Start-Sperre aller Kinder
    for z in select * from vt_x order by k collate "C" loop
      gef := '{{}}';
      if exists (select 1 from schule.misch_ausgabe m where m.aufgabe_id = z.alt_id and m.eingeloest_am is null and m.verfallen_am is null and m.ausgegeben_am > now() - interval '24 hours') then gef := gef || 'offene Mischkarte'::text; end if;
      if exists (select 1 from schule.testsitzung s where z.alt_id = any(s.aufgaben) and s.status is distinct from 'abgeschlossen' and s.abgeschlossen_am is null) then gef := gef || 'laufende Testsitzung'::text; end if;
      if exists (select 1 from schule.versuch v where v.aufgabe_id = z.alt_id and v.anlauf = 1 and not v.richtig and v.testsitzung_id is null and v.am > now() - interval '2 hours'
           and not exists (select 1 from schule.versuch w where w.lernender_id = v.lernender_id and w.aufgabe_id = v.aufgabe_id and w.am > v.am)) then gef := gef || 'falscher 1. Anlauf ohne Folgeversuch'::text; end if;
      if array_length(gef, 1) > 0 then fehler := fehler || format('%s (alte Aufgabe %s): %s', z.k, z.alt_id, array_to_string(gef, ', ')); end if;
    end loop;
    if array_length(fehler, 1) > 0 then raise exception '{kz} ABBRUCH, nichts geändert – offener Verweis (Lernpause einhalten, dann neu): %', array_to_string(fehler, ' | '); end if;
    -- Platz erneut prüfen, jetzt unter den Sperren (Einheiten FOR NO KEY UPDATE, Test-Start-Sperre); „+{PLATZ_VERSATZ}“ ist keine Reservierung gegen Fremdschreiber
    if exists (select 1 from vt_x z2 join schule.aufgabe x on x.einheit_id = z2.e and x.reihenfolge = z2.nr) then
      raise exception '{kz} ABBRUCH, nichts geändert: ein Platz des Pakets ist inzwischen belegt (%)', (select string_agg(z2.k || '@' || z2.nr, ', ') from vt_x z2
        join schule.aufgabe x on x.einheit_id = z2.e and x.reihenfolge = z2.nr); end if;
    create temp table vt_rolle on commit drop as select g.e, g.l, g.pool,
        (select count(*) from schule.aufgabe a2 join schule.aufgabe_vtest k on k.aufgabe_id = a2.id where a2.einheit_id = g.e and a2.variante_gruppe = g.l and a2.pool = g.pool and a2.freigegeben) kz_vor,
        (select count(*) from schule.aufgabe a2 where a2.einheit_id = g.e and a2.variante_gruppe = g.l and a2.pool = g.pool and a2.freigegeben and schule.aufgabe_verstehen(a2)) v_vor
      from (select distinct e, l, pool from vt_x where pool <> 'test') g;
    select jsonb_object_agg(k.kennung, jsonb_build_array(k.ersetzt_test, k.schema, k.am)) into vt_vor from schule.aufgabe_vtest k where k.kennung in (select k from vt_x);
    fp_vor := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from vt_x)),
                    (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                    (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                    (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x where x.kennung not in (select k from vt_x)),
                    (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x)];
    -- 2a. neue Aufgaben, Fehlbilder, Regel (Abbildung wie das Einspiel-Paket: schule.aufgaben_einfuegen)
    for z in select * from vt_x order by k collate "C" loop
      cnt := schule.aufgaben_einfuegen(z.e, jsonb_build_array(z.nrow));
      if cnt <> 1 then fehler := fehler || format('%s: %s statt 1 Aufgabe eingefügt', z.k, cnt); continue; end if;
      select * into neu from schule.aufgabe x where x.einheit_id = z.e and x.frage is not distinct from z.nf and x.antworten is not distinct from z.na;
      update vt_x set id = neu.id where k = z.k; z.id := neu.id; n_ins := n_ins + 1;
      if {SOLL('z')} then fehler := fehler || format('%s: eingefügte Aufgabe %s hat nicht die Werte des Pakets', z.k, neu.id); continue; end if;
      if z.regel is not null then insert into schule.aufgabe_regel (aufgabe_id, regel) values (neu.id, z.regel); n_rg_neu := n_rg_neu + 1; end if;
      for f in select * from jsonb_array_elements(z.fb) loop
        insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
        values (neu.id, (f->>'nr')::smallint, f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel');
        n_fb_neu := n_fb_neu + 1;
      end loop;
      -- Kennzeichen umhängen (Kennung eindeutig; siehe Kopf)
      update schule.aufgabe_vtest set aufgabe_id = neu.id where kennung = z.k and aufgabe_id = z.alt_id;
      get diagnostics cnt = row_count; n_um := n_um + cnt;
    end loop;
    if array_length(fehler, 1) > 0 then raise exception '{kz} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
    -- 2b. alte sperren (je Einheit kurz 'geprueft')
    for tr in select distinct e from vt_x order by e loop
      select to_jsonb(x) into v_vor from schule.einheit x where x.id = tr.e;
      update schule.einheit set status = 'geprueft' where id = tr.e;
      update schule.aufgabe set freigegeben = false where id in (select alt_id from vt_x where e = tr.e) and freigegeben;
      get diagnostics cnt = row_count; n_gesperrt := n_gesperrt + cnt;
      update schule.einheit set status = 'freigegeben' where id = tr.e;
      select to_jsonb(x) into v_nach from schule.einheit x where x.id = tr.e;
      if v_nach is distinct from v_vor then fehler := fehler || format('Einheit %s hat sich durch den Statuswechsel verändert', tr.e); end if;
    end loop;
    fp_nach := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from vt_x) and x.id not in (select id from vt_x)),
                     (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x where x.aufgabe_id not in (select id from vt_x)),
                     (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x where x.aufgabe_id not in (select id from vt_x)),
                     (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x where x.kennung not in (select k from vt_x)),
                     (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x)];
    if fp_nach is distinct from fp_vor then fehler := fehler || 'Fingerabdruck der übrigen Zeilen (aufgabe, aufgabe_fehlbild, aufgabe_regel, aufgabe_vtest, einheit) hat sich geändert'::text; end if;
    if (select jsonb_object_agg(k.kennung, jsonb_build_array(k.ersetzt_test, k.schema, k.am)) from schule.aufgabe_vtest k where k.kennung in (select k from vt_x)) is distinct from vt_vor then
      fehler := fehler || 'Kennzeichen: ersetzt_test/schema/am verändert (nur aufgabe_id darf umgehängt werden)'::text; end if;
    if exists (select 1 from vt_x x join schule.aufgabe ax on ax.id = x.alt_id where ax.freigegeben) then fehler := fehler || 'eine alte Aufgabe ist nicht gesperrt'::text; end if;
    if exists (select 1 from vt_x z2 where (select count(*) from schule.aufgabe x where x.einheit_id = z2.e and x.reihenfolge = z2.nr) <> 1) then
      fehler := fehler || 'ein Platz des Pakets ist nach dem Einfügen doppelt belegt'::text; end if;
    if exists (select 1 from vt_rolle g where (g.kz_vor, g.v_vor) is distinct from (
         (select count(*) from schule.aufgabe a2 join schule.aufgabe_vtest k on k.aufgabe_id = a2.id where a2.einheit_id = g.e and a2.variante_gruppe = g.l and a2.pool = g.pool and a2.freigegeben),
         (select count(*) from schule.aufgabe a2 where a2.einheit_id = g.e and a2.variante_gruppe = g.l and a2.pool = g.pool and a2.freigegeben and schule.aufgabe_verstehen(a2)))) then
      fehler := fehler || 'Korrektur/Sicherung: Zahl freigegebener gekennzeichneter oder Verstehens-Aufgaben je Etappe und Pool hat sich geändert'::text; end if;
    if (n_ins, n_gesperrt, n_um) is distinct from ({n}, {n}, {n}) then fehler := fehler || format('neu %s, gesperrt %s, umgehängt %s – Soll je {n}', n_ins, n_gesperrt, n_um); end if;
    erw := jsonb_build_object('aufgabe', n_ins + n_gesperrt, 'aufgabe_fehlbild', n_fb_neu, 'aufgabe_regel', n_rg_neu, 'aufgabe_vtest', n_um, 'einheit', (select count(distinct e) from vt_x));
    for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' and cl.relname <> 'versuch' order by 1 loop
      execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using xid_;
      if cnt > 0 or erw ? tab then audit := audit || jsonb_build_object(tab, cnt); end if;
      if cnt <> coalesce((erw->>tab)::int, 0) then fehler := fehler || format('Tabelle schule.%s: %s geschriebene Zeilen, erwartet %s', tab, cnt, coalesce((erw->>tab)::int, 0)); end if;
    end loop;
  end if;
  -- 3. Nachprüfung (immer): neue Aufgabe = Soll, Kennzeichen, je Etappe genau eine freigegebene ersetzende Test-Aufgabe, Antwortprobe
  for z in select * from vt_x order by k collate "C" loop
    select * into neu from schule.aufgabe where id = z.id;
    if neu.id is null or {SOLL('z')} then fehler := fehler || format('%s: neue Aufgabe %s weicht vom Soll ab', z.k, z.id); continue; end if;
    if {FB_VGL.replace('@', 'z')} then fehler := fehler || format('%s: Regel/Fehlbilder weichen ab', z.k); continue; end if;
    if (select row(k.aufgabe_id, k.schema)::text from schule.aufgabe_vtest k where k.kennung = z.k) is distinct from row(z.id, z.schema)::text then
      fehler := fehler || format('%s: Kennzeichen zeigt nicht auf die neue Aufgabe', z.k); end if;
    if z.pool = 'test' and (select count(*) from schule.aufgabe x join schule.aufgabe_vtest k on k.aufgabe_id = x.id where x.einheit_id = z.e and x.variante_gruppe = z.l and x.pool = 'test'
          and x.freigegeben and k.ersetzt_test is not null) <> 1 then fehler := fehler || format('%s: Etappe hat nicht genau eine freigegebene ersetzende Test-Aufgabe', z.k); end if;
    if z.pool <> 'test' and (select k.ersetzt_test from schule.aufgabe_vtest k where k.aufgabe_id = z.id) is not null then fehler := fehler || format('%s: Kennzeichen mit ersetzt_test bei Rolle %s', z.k, z.pool); end if;
    v := case z.nrow->>'y' when 'zahl' then jsonb_build_object('wert', replace(z.nrow->'o'->>'wert', '.', ',')) when 'luecken' then jsonb_build_object('werte', z.nrow->'o'->'werte')
                  when 'auswahl' then jsonb_build_object('index', z.nrow->'o'->'index') end;
    b := schule.antwort_bewerten(neu, v);
    if coalesce((b->>'format_ok')::boolean, false) and coalesce((b->>'richtig')::boolean, false) then n_soll_ok := n_soll_ok + 1;
    else fehler := fehler || format('%s: die Soll-Antwort %s wird nicht als richtig bewertet (%s)', z.k, v, b); end if;
    for f in select * from jsonb_array_elements(z.fb) loop
      v := schule.fehlbild_probeantwort(neu, f->>'art', (f->>'luecke')::int, f->>'wert');
      b := schule.antwort_bewerten(neu, v);
      if not coalesce((b->>'format_ok')::boolean, false) or coalesce((b->>'richtig')::boolean, true) or schule.fehlbild_finden(neu, v) is distinct from (f->>'nr')::smallint then
        fehler := fehler || format('%s: Fehlbild %s – Antwort %s nicht gültig/falsch/erkannt', z.k, f->>'nr', v); continue; end if;
      n_fb_ok := n_fb_ok + 1;
    end loop;
  end loop;
  if n_soll_ok <> {n} or n_fb_ok <> {n_fb} then fehler := fehler || format('Antwortprobe %s/%s, Soll {n}/{n_fb}', n_soll_ok, n_fb_ok); end if;
  if array_length(fehler, 1) > 0 then raise exception '{kz} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  v_kurz := format('{kz} BERICHT: %s | neu eingefügt %s, alte gesperrt %s, Kennzeichen umgehängt %s, Fehlbilder neu %s, Regeln neu %s',
    case when n_alt > 0 then 'alt -> berichtigt' else 'schon berichtigt, nichts geändert' end, n_ins, n_gesperrt, n_um, n_fb_neu, n_rg_neu);
  v_bericht := jsonb_build_object('neu_ids', (select jsonb_object_agg(k, id) from vt_x), 'alte_ids', (select jsonb_object_agg(k, alt_id) from vt_x),
    'rollen', (select jsonb_object_agg(pool, n) from (select pool, count(*) n from vt_x group by pool) q), 'sollantworten_richtig', n_soll_ok, 'fehlantworten_erkannt', n_fb_ok, 'versuche_an_alten_aufgaben', (select count(*) from schule.versuch x where x.aufgabe_id in (select alt_id from vt_x)),
    'schreibzeilen_je_tabelle', audit, 'soll', jsonb_build_object('aufgaben', {n}, 'fehlbilder', {n_fb}, 'regeln', {n_rg}), 'fehler', 0);
{ende}end $vta$;
"""


def main():
    argv = sys.argv[1:]
    if '--austausch' in argv:
        name = argv[argv.index('--austausch') + 1]
        if name not in AUSTAUSCH: raise SystemExit(f'Austausch {name} unbekannt (bekannt: {", ".join(AUSTAUSCH)})')
        out = [(f'vtest_{name}_austausch_probe.sql', austausch_paket(name, True)), (f'vtest_{name}_austausch.sql', austausch_paket(name, False))]
        schreiben(out, argv); return
    if '--paket' in argv:
        nr = argv[argv.index('--paket') + 1]
        if nr not in PAKETE: raise SystemExit(f'Paket {nr} unbekannt (bekannt: {", ".join(PAKETE)})')
        gruppen, kontexte = paket_daten(nr, [a for i, a in enumerate(argv) if a != '--paket' and (i == 0 or argv[i - 1] != '--paket')])
        if '--pakete' in argv: schreiben(paket_pakete(nr, gruppen, kontexte), argv); return
        paket_uebersicht(nr, gruppen, kontexte); return
    if '--welle' in argv:
        i = argv.index('--welle')
        nr = argv[i + 1]
        if nr not in WELLEN: raise SystemExit(f'Welle {nr} unbekannt')
        rest = argv[:i] + argv[i + 2:]
        if nr in EINGEFROREN and '--pakete' in argv and not os.environ.get('VTEST_ROH'):
            if '--pruefen' not in argv: raise SystemExit(f'Welle {nr} ist eingespielt, ihre Pakete sind eingefroren (Stand {EINGEFROREN[nr][:12]}); Änderungen nur über --austausch')
            print(abzug(EINGEFROREN[nr], '--welle', nr, '--pakete', '--pruefen'), end=''); return
        gruppen, kontexte = welle_daten(nr, rest)
        if '--items-json' in argv: print(json.dumps(items_json(gruppen), ensure_ascii=False, sort_keys=True)); return
        if '--pakete' in argv: schreiben(welle_pakete(nr, gruppen, kontexte), argv, [(KATALOG, katalog(quelle_commit(kontexte)))] if nr == '1' else []); return
        print(f'Welle {nr} (Inhalts-Commit {quelle_commit(kontexte)}):'); uebersicht(gruppen); return
    k = P.kontext(**P.optionen(argv))
    gruppen = daten(k)
    if not gruppen: raise SystemExit('ABBRUCH: keine Gruppe')
    if '--sql' in argv:
        print(paket(k, gruppen, '--probe' in argv), end=''); return
    if '--pakete' in argv: schreiben(pakete(k, gruppen), argv); return
    uebersicht(gruppen)


if __name__ == '__main__':
    main()
