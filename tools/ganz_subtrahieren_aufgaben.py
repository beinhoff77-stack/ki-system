#!/usr/bin/env python3
"""Ganze Zahlen subtrahieren, Nacharbeit: AUFGABEN als Einspiel-Pakete (getrennt von der Erklärkarte, tools/ganz_subtrahieren.py).

Zwei Pakete mit je vier Dateien (Probe, Einspielen, Rücknahme-Probe, Rücknahme) unter tools/tests/aus/:
  A  ganz_subtrahieren_aufgaben_*     16 neue ÜBUNGSAUFGABEN in Einheit 39 (je 8 Etappe `subtrahieren` und `umkehraufgabe`), mit Regelbezug (aufgabe_regel) und Fehlbildern
                                      (aufgabe_fehlbild); sichtbar (freigegeben = true) gleich beim Einspielen; die Erklärkarte muss vorher eingespielt sein (Bindung auf den Einheits-Stand).
  B  ganz_subtrahieren_testersatz_*   GENAU EINE Ersatz-Testaufgabe (−15 − (−23)) für die Etappe `subtrahieren`: neue Test-Aufgabe einfügen (mit Regel und Fehlbildern) und die bisherige
                                      Test-Aufgabe (Abstand −7 und 25) SPERREN (freigegeben = false, nichts gelöscht: Versuche, Testsitzung und aufgabe_vtest.ersetzt_test bleiben gültig).
                                      Die Zahl der freigegebenen Test-Aufgaben der Etappe bleibt 1.
Beide Pakete sind voneinander und von der Karte unabhängig (die Bindungen umfassen nur den eigenen Pool: A alles außer Pool test, B nur Pool test).
Beschreibung, Befund der Datenbank, Entscheidungen: inhalte/plan/ganz-subtrahieren-nacharbeit.md (Abschnitt 6).

Bindung: tools/ganz_subtrahieren_aufgaben_bindung.json bzw. tools/ganz_subtrahieren_testersatz_bindung.json = Ergebnis der rein lesenden Abfrage
tools/tests/aus/ganz_subtrahieren_aufgaben_abfragen.sql bzw. ganz_subtrahieren_testersatz_abfragen.sql (EIN SELECT, EINE Zeile, Spalte "bindung"), unverändert gespeichert.
Dieselbe Abfrage steckt als Text im Paket und wird im Paket vor und nach den Änderungen ausgeführt; jede Abweichung = Abbruch (alles zurück).

Aufruf:  python3 -I tools/ganz_subtrahieren_aufgaben.py                         -> Übersicht
         python3 -I tools/ganz_subtrahieren_aufgaben.py --abfragen [--pruefen]  -> schreibt die beiden Abfrage-Dateien
         python3 -I tools/ganz_subtrahieren_aufgaben.py --pakete [--pruefen] [--bindung-a PFAD] [--bindung-b PFAD]
                                                                                 -> schreibt/prüft die 8 Paket-Dateien (ohne Bindungsdatei: Abbruch)
         python3 -I tools/ganz_subtrahieren_aufgaben.py --fehlbilder [--pruefen] -> inhalte/plan/ganz-subtrahieren-fehlbilder.json (mit Plätzen)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import erklaerung_sql as E
import ganz_subtrahieren as GS

WURZEL = E.WURZEL
AUS = E.AUS
sys.path.insert(0, str(WURZEL / 'inhalte/generatoren'))
import _ganz_subtrahieren_neu as G  # noqa: E402

EID = 39
PLATZ0 = 90794                                    # erster Platz (reihenfolge) der Übungen: Höchstwert der Einheit war 90793
PLATZ_TEST = 489                                  # Platz der bisherigen Test-Aufgabe (bleibt für die Ersatz-Aufgabe)
BIND_A = WURZEL / 'tools/ganz_subtrahieren_aufgaben_bindung.json'
BIND_B = WURZEL / 'tools/ganz_subtrahieren_testersatz_bindung.json'
ABF_A = AUS / 'ganz_subtrahieren_aufgaben_abfragen.sql'
ABF_B = AUS / 'ganz_subtrahieren_testersatz_abfragen.sql'
IST_ABF = AUS / 'ganz_subtrahieren_ist_stand_abfragen.sql'
FEHLBILD_DATEI = GS.FEHLBILD_DATEI
REGEL = {'subtrahieren': 'rr.plusminus', 'umkehraufgabe': 'rr.gegenrechnung'}            # Regelbezug je Etappe (Katalog inhalte/mathe-profi/regeln-uebersicht/kennungen.json)
FB_KENNUNG = {('rr.plusminus', 'nicht_gedreht'): 'fb.plusminus.doppelminus_uebersehen',   # a − (−b) wie a − b gerechnet
              ('rr.plusminus', 'minus_vergessen'): 'fb.plusminus.zeichen_des_ergebnisses',  # Betrag stimmt, Vorzeichen des Ergebnisses falsch
              ('rr.plusminus', 'vorzeichen_falsch'): 'fb.plusminus.zeichen_des_ergebnisses',
              ('rr.gegenrechnung', 'nicht_umgekehrt'): 'fb.gegenrechnung.gleiche_rechnung'}  # statt der Gegenrechnung dieselbe Rechnung noch einmal
VERSCHIEDEN = {'nicht_gedreht': 'Lücke 1 (Gegenzahl) ist kein „a − (−b) wie a − b“'}

# ---------------------------------------------------------------- SQL-Bausteine (gleicher Text in der Abfrage-Datei und im Paket)
TRG_TABS = "'aufgabe', 'einheit', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'lernziel_stand'"
FUNKTIONEN = ('antwort_bewerten', 'fehlbild_finden', 'fehlbild_probeantwort')
SQL_EINHEIT = ("(select jsonb_build_object('id', e.id, 'status', e.status, 'version', e.version, 'thema', t.schluessel, 'thema_id', e.thema_id, 'md5', md5(to_jsonb(e)::text))"
               f" from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id = {EID})")
SQL_TRIGGER = (f"(select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname))"
               f" from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ({TRG_TABS}))")
SQL_FUNK = ("(select md5(string_agg(p.prosrc, '' order by p.proname)) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ("
            + ', '.join(f"'{f}'" for f in FUNKTIONEN) + "))")


def fp(tab, wo, key, alias):
    """{n, md5} über die Zeilen von schule.<tab> (mit Alias) unter der Bedingung wo (md5 je Zeile des jsonb-Texts, geordnet nach key)."""
    return (f"(select jsonb_build_object('n', count(*), 'md5', md5(coalesce(string_agg(to_jsonb({alias})::text, ',' order by {key}), ''))) from schule.{tab} {alias} where {wo})")


# A: Aufgaben der Einheit außer Pool test und außer den 16 neuen Plätzen
A_NICHT_NEU = f"not (a.pool = 'uebung' and a.reihenfolge between {PLATZ0} and {PLATZ0 + 15})"   # Bindung beider Übungs-Pakete: alle 16 Plätze ausgenommen
A_WO = f"a.einheit_id = {EID} and a.pool <> 'test' and {A_NICHT_NEU}"
A_ID = f"a.id in (select a.id from schule.aufgabe a where {A_WO})"


def abfrage_a():
    return ("select jsonb_build_object('format', 'ganz_subtrahieren_aufgaben_bindung_v1', 'einheit', " + SQL_EINHEIT + ",\n"
            "  'aufgabe', " + fp('aufgabe', A_WO, 'a.id', 'a') + ",\n"
            "  'trigger', " + SQL_TRIGGER + ",\n  'funktionen', " + SQL_FUNK + ") as bindung"), A_WO


ALT_TEXT = G.ALT_TEST_TEXT
NEU_TEXT = G.ERSATZ_TEST['f']['text']
B_OLD = (f"a.einheit_id = {EID} and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' and a.frage->>'text' = '{ALT_TEXT}'")
B_NEW_TXT = f"a.frage->>'text' = '{NEU_TEXT}'"
B_NICHT = f"not (a.variante_gruppe = 'subtrahieren' and (a.frage->>'text' = '{ALT_TEXT}' or {B_NEW_TXT}))"
B_WO = f"a.einheit_id = {EID} and a.pool = 'test' and {B_NICHT}"


def abfrage_b():
    return ("select jsonb_build_object('format', 'ganz_subtrahieren_testersatz_bindung_v1', 'einheit', " + SQL_EINHEIT + ",\n"
            "  'alt', (select jsonb_build_object('id', a.id, 'md5', md5((to_jsonb(a) || '{\"freigegeben\": true}'::jsonb)::text)) from schule.aufgabe a where " + B_OLD + "),\n"
            "  'test_je_etappe', (select jsonb_object_agg(g, n) from (select a.variante_gruppe g, count(*) filter (where a.freigegeben) n from schule.aufgabe a "
            f"where a.einheit_id = {EID} and a.pool = 'test' group by 1) q),\n"
            "  'vtest', (select jsonb_build_object('n', count(*), 'md5', md5(coalesce(string_agg(md5(to_jsonb(k)::text), ',' order by k.aufgabe_id), ''))) from schule.aufgabe_vtest k),\n"
            "  'test_rest', " + fp('aufgabe', B_WO, 'a.id', 'a') + ",\n"
            "  'trigger', " + SQL_TRIGGER + ",\n  'funktionen', " + SQL_FUNK + ") as bindung"), B_WO


KOPF_ABF = """-- Ganz-subtrahieren-Nacharbeit, {was}: Bindungsabfrage. NUR LESEND (ein SELECT, keine Schreib- und keine DDL-Befehle). Liefert genau EINE Zeile mit EINER Spalte "bindung" (JSON).
-- Der Projektleiter führt dieses eine Statement unverändert aus und speichert den JSON-Wert der Spalte (ohne Umhüllung, ohne Kürzung) unverändert als {datei}.
-- Danach: python3 -I tools/ganz_subtrahieren_aufgaben.py --pakete   (bricht ab, wenn die Datei fehlt oder nicht das Format {fmt} hat).
-- {wo}
-- Erzeugt von tools/ganz_subtrahieren_aufgaben.py --abfragen; dieselbe Abfrage steckt als Text in den Paketen (vor und nach den Änderungen ausgeführt).
"""


def abfragen_text(art):
    if art == 'a':
        sel, _ = abfrage_a()
        kopf = KOPF_ABF.format(was='Paket A (16 Übungsaufgaben)', datei='tools/ganz_subtrahieren_aufgaben_bindung.json', fmt='ganz_subtrahieren_aufgaben_bindung_v1',
                               wo=f'Umfang: Einheit {EID}, alle Aufgaben außer Pool test und außer den Plätzen {PLATZ0} bis {PLATZ0 + 15} (Pool uebung), Einheitszeile, Auslöser, drei Bewertungsfunktionen.')
    else:
        sel, _ = abfrage_b()
        kopf = KOPF_ABF.format(was='Paket B (eine Ersatz-Testaufgabe)', datei='tools/ganz_subtrahieren_testersatz_bindung.json', fmt='ganz_subtrahieren_testersatz_bindung_v1',
                               wo=f'Umfang: Einheit {EID}, Pool test (außer der bisherigen und der neuen Test-Aufgabe der Etappe subtrahieren), die bisherige Test-Aufgabe (Id, md5), freigegebene Test-Aufgaben je Etappe, aufgabe_vtest, Einheitszeile, Auslöser, Funktionen.')
    return kopf + sel + ';\n'


def ist_stand_text():
    """Rein lesende Abfragen, mit denen der Ist-Stand der Etappen (Aufgaben, Regeln, Fehlbilder, Test, Versuche) gelesen wurde; wortgleich wiederholbar."""
    return f"""-- Ganz-subtrahieren-Nacharbeit: Ist-Stand der Etappen subtrahieren und umkehraufgabe in Einheit {EID}. NUR LESEND (nur SELECT). Jede Abfrage einzeln ausführen.
-- Q1 Zahlen je Etappe und Pool (alle / freigegeben / mit „− (−“ im Fragetext oder in den Optionen)
select variante_gruppe l, pool, count(*) alle, count(*) filter (where freigegeben) frei,
       count(*) filter (where (frage::text || coalesce(antworten::text, '')) ~ '[−-] ?\\(\\s*[−-]') mit_neg_alle,
       count(*) filter (where freigegeben and (frage::text || coalesce(antworten::text, '')) ~ '[−-] ?\\(\\s*[−-]') mit_neg_frei
  from schule.aufgabe where einheit_id = {EID} and variante_gruppe in ('subtrahieren', 'umkehraufgabe') group by 1, 2 order by 1, 2;
-- Q2 alle Aufgaben beider Etappen (Pool, Stufe, freigegeben, Typ, Text, Optionen, Lösung, Regel, Zahl der Fehlbilder)
select a.id, a.variante_gruppe l, a.pool p, a.stufe s, a.freigegeben fr, a.reihenfolge r, a.typ, a.antworttyp y, a.frage->>'text' f, a.frage->>'schablone' sch, a.antworten, a.loesung,
       (select regel from schule.aufgabe_regel x where x.aufgabe_id = a.id) rg, (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = a.id) nfb
  from schule.aufgabe a where a.einheit_id = {EID} and a.variante_gruppe in ('subtrahieren', 'umkehraufgabe') order by a.variante_gruppe, a.pool, a.reihenfolge, a.id;
-- Q3 Test-Aufgaben der Etappe subtrahieren samt Regel, Fehlbildern und Kennzeichen aus aufgabe_vtest
select a.id, a.pool, a.stufe, a.freigegeben, a.art, a.typ, a.reihenfolge, a.frage, a.antworten, a.loesung, a.loesungsweg,
       (select regel from schule.aufgabe_regel r where r.aufgabe_id = a.id) regel,
       (select jsonb_agg(jsonb_build_object('nr', f.nr, 'art', f.art, 'wert', f.wert, 'b', f.beschreibung) order by f.nr) from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id) fb,
       (select jsonb_build_object('kennung', k.kennung, 'ersetzt_test', k.ersetzt_test, 'schema', k.schema) from schule.aufgabe_vtest k where k.aufgabe_id = a.id) vtest
  from schule.aufgabe a where a.einheit_id = {EID} and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' order by a.id;
-- Q4 Blocktest-Zusammensetzung: freigegebene Test-Aufgaben je Etappe, davon mit Kennzeichen aus aufgabe_vtest
select a.variante_gruppe, count(*) filter (where a.freigegeben) frei, count(*) filter (where a.freigegeben and k.aufgabe_id is not null) mit_vtest, count(*) filter (where k.ersetzt_test is not null) ersetzend
  from schule.aufgabe a left join schule.aufgabe_vtest k on k.aufgabe_id = a.id where a.einheit_id = {EID} and a.pool = 'test' group by 1 order by 1;
-- Q5 Schalter und Funktionen des Blocktests (Quelltext: schule.test_starten_intern, verstehen_an, aufgabe_verstehen)
select schluessel, wert::text from schule.regel where schluessel in ('verstehen_test_an', 'verstehen_landung_an');
select p.proname, pg_get_functiondef(p.oid) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ('test_starten_intern', 'verstehen_an', 'aufgabe_verstehen');
-- Q6 Beantwortungen der Test-Aufgaben der Etappe subtrahieren (nur Summen, keine Kinder-Kennungen weitergeben): Versuche, Kinder, Testsitzungen (alle / laufend), andere Verweise
select a.id, (select count(*) from schule.versuch v where v.aufgabe_id = a.id) versuche, (select count(distinct v.lernender_id) from schule.versuch v where v.aufgabe_id = a.id) kinder,
       (select count(*) from schule.testsitzung t where a.id = any(t.aufgaben)) sitzungen, (select count(*) from schule.testsitzung t where a.id = any(t.aufgaben) and t.status = 'laeuft') laufend,
       (select count(*) from schule.misch_ausgabe m where m.aufgabe_id = a.id) misch, (select count(*) from schule.rueckmeldung r where r.aufgabe_id = a.id) rueck,
       (select count(*) from schule.wiederholung w where w.aufgabe_id = a.id) wdh, (select count(*) from schule.aufgabe_vtest k where k.ersetzt_test = a.id or k.aufgabe_id = a.id) vt
  from schule.aufgabe a where a.einheit_id = {EID} and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' order by a.id;
-- Q7 Höchster Platz (reihenfolge) je Pool in der Einheit; Einheitszeile ohne Inhalt
select pool, max(reihenfolge) mx, count(*) n, count(distinct reihenfolge) verschieden from schule.aufgabe where einheit_id = {EID} group by 1 order by 1;
select e.id, e.status, e.thema_id, t.schluessel, to_jsonb(e)->>'version' ver, jsonb_array_length(e.inhalt->'etappen') etappen from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id = {EID};
-- Q8 Auslöser und Einschränkungen an aufgabe, aufgabe_fehlbild, aufgabe_regel, aufgabe_vtest
select c.relname, t.tgname, pg_get_triggerdef(t.oid) from pg_trigger t join pg_class c on c.oid = t.tgrelid where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ({TRG_TABS}) order by 1, 2;
select conrelid::regclass, conname, pg_get_constraintdef(oid) from pg_constraint where conrelid in ('schule.aufgabe'::regclass, 'schule.aufgabe_fehlbild'::regclass, 'schule.aufgabe_regel'::regclass, 'schule.aufgabe_vtest'::regclass) order by 1, 2;
"""


# ---------------------------------------------------------------- Daten der Aufgaben
def zahltext(v):
    return GS.jtext(v)


def aufgaben_daten(binding_thema_id):
    """Die 16 Übungen (Plätze ab PLATZ0) und die Ersatz-Testaufgabe als Paket-Zeilen (kompakte Schlüssel) mit Regel, Fehlbildern und den beiden Signaturen m1 (Zeile) und m2 (Regel + Fehlbilder)."""
    zeilen = []
    for i, a in enumerate(G.NEU + [G.ERSATZ_TEST]):
        test = a['p'] == 'test'
        x = {'r': PLATZ_TEST if test else PLATZ0 + i, 't': a['t'], 'l': a['l'], 'p': a['p'], 's': a['s'], 'y': a['y'], 'f': a['f'], 'o': a['o'], 'w': a['w']}
        if 'a' in a: x['a'] = a['a']
        if a.get('h'): x['h'] = a['h']
        if a.get('g'): x['g'] = a['g']
        rg = REGEL[a['l']]
        x['rg'] = rg
        fbs = []
        for f in G.FEHLBILD[a['f']['text']]:
            if a['y'] == 'zahl': art, luecke, wert = 'zahl', None, zahltext(f['antwort'])
            elif a['y'] == 'auswahl': art, luecke, wert = 'index', None, str(f['index'])
            else: art, luecke, wert = 'luecke', f['luecke'], zahltext(f['antwort'])
            kenn = FB_KENNUNG.get((rg, f['fehlfall']))
            if f.get('luecke') == 1: kenn = None            # Lücke 1 ist die Gegenzahl/Zahl, nicht das Ergebnis: keine Katalog-Kennung
            fbs.append([art, luecke, wert, f['beschreibung'], kenn, rg if kenn else None])
        x['fb'] = fbs
        x['m1'] = sig_zeile(x, binding_thema_id)
        x['m2'] = sig_fb(x)
        zeilen.append(x)
    return zeilen


def sig_zeile(x, thema_id):
    """md5 des jsonb-Texts von [reihenfolge, pool, art, stufe, teilfaehigkeit, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, typ, form, zaehlt, punkte_max, freigegeben, einheit_id, thema_id]
    wie im Paket aus der Datenbankzeile gebildet."""
    art = {'uebung': 'uebung', 'bonus': 'uebung', 'test': 'blocktest'}.get(x['p'], 'nachtest')
    return GS.md5(GS.jtext([x['r'], x['p'], art, x['s'], x['t'], x['l'], x['y'], x['f'], x.get('a'), x['o'], x.get('h'), x['w'], x.get('g'), None, None, 1, True, EID, thema_id]))


def sig_fb(x):
    """md5 des jsonb-Texts von [Regel, [[nr, art, luecke, wert, beschreibung, fehlbild, regel], …]] wie im Paket aus aufgabe_regel/aufgabe_fehlbild gebildet."""
    return GS.md5(GS.jtext([x['rg'], [[n + 1, f[0], f[1], f[2], f[3], f[4], f[5]] for n, f in enumerate(x['fb'])]]))


SQL_SIG = ("md5(jsonb_build_array(a.reihenfolge, a.pool, a.art, a.stufe, a.teilfaehigkeit, a.variante_gruppe, a.antworttyp, a.frage, a.antworten, a.loesung, a.tipp, a.loesungsweg, a.typ, a.form, a.zaehlt,"
           " a.punkte_max, a.freigegeben, a.einheit_id, a.thema_id)::text)")
SQL_SIGF = ("md5(jsonb_build_array((select gr.regel from schule.aufgabe_regel gr where gr.aufgabe_id = a.id), (select coalesce(jsonb_agg(jsonb_build_array(f.nr, f.art, f.luecke, f.wert, f.beschreibung,"
            " f.fehlbild, f.regel) order by f.nr), '[]'::jsonb) from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id))::text)")


def js(x):
    return json.dumps(x, ensure_ascii=False, separators=(',', ':'))


# ---------------------------------------------------------------- Bindung
def bindung_laden(pfad, fmt, wer):
    p = Path(pfad)
    if not p.exists():
        raise SystemExit(f'ABBRUCH: {p} fehlt. Der Projektleiter führt die rein lesende Abfrage aus {(ABF_A if wer == "a" else ABF_B).relative_to(WURZEL)} gegen die Datenbank aus '
                         f'und speichert den JSON-Wert unverändert unter diesem Namen; dann --pakete erneut.')
    d = json.loads(p.read_text(encoding='utf-8'))
    if isinstance(d, list) and len(d) == 1: d = d[0]
    if isinstance(d, dict) and 'bindung' in d: d = d['bindung']
    if isinstance(d, str): d = json.loads(d)
    if not (isinstance(d, dict) and d.get('format') == fmt):
        raise SystemExit(f'ABBRUCH: Bindungsdatei {p.name} hat nicht das erwartete Format ({fmt}).')
    e = d['einheit']
    if not (e and int(e['id']) == EID and e['thema'] == 'zahlen.ganz' and e['status'] == 'freigegeben'):
        raise SystemExit(f'ABBRUCH: Bindung {p.name}: Einheit {e and e.get("id")} / Thema {e and e.get("thema")} / Status {e and e.get("status")} - erwartet Einheit {EID}, zahlen.ganz, freigegeben.')
    for k in ('trigger', 'funktionen'):
        if not d.get(k): raise SystemExit(f'ABBRUCH: Bindung {p.name}: Feld {k} fehlt oder leer.')
    return d


# ---------------------------------------------------------------- Pakete
# Aufteilung: Ein do-Block darf nicht über 19 000 Bytes (20-KB-Grenze der Pakete). Die 16 Übungen passen mit Daten und Prüfungen nicht in eine Datei; darum je Etappe ein Paket:
#   sub = 8 Übungen der Etappe subtrahieren (Plätze 90794-90801), umk = 8 Übungen der Etappe umkehraufgabe (90802-90809), test = die Ersatz-Testaufgabe.
# sub und umk haben DIESELBE Bindung (alle 16 Plätze ausgenommen) und sind in beliebiger Reihenfolge einspielbar.
PAKETE = {'sub': dict(pre='ganz_subtrahieren_aufgaben_subtrahieren', name='GS-AUF-SUB', titel='8 Übungsaufgaben der Etappe subtrahieren', lz='subtrahieren', bind='a'),
          'umk': dict(pre='ganz_subtrahieren_aufgaben_umkehr', name='GS-AUF-UMK', titel='8 Übungsaufgaben der Etappe umkehraufgabe', lz='umkehraufgabe', bind='a'),
          'test': dict(pre='ganz_subtrahieren_testersatz', name='GS-TEST', titel='eine Ersatz-Testaufgabe der Etappe subtrahieren', lz='subtrahieren', bind='b')}

KOPF = """-- Ganz-subtrahieren-Nacharbeit, {titel} ({modus}; die Probe unterscheidet sich nur in der Zeile v_probe). Einheit 39 (zahlen.ganz). Erzeugt von tools/ganz_subtrahieren_aufgaben.py; Beschreibung: inhalte/plan/ganz-subtrahieren-nacharbeit.md. NICHT ohne den Satz des Projektleiters einspielen.
-- Aufruf: begin; set local statement_timeout = '120s'; do-Block mit execute des Pakettextes; commit;  (frische Transaktion, ohne eigene Schreibvorgänge davor)
-- {kopf2}
-- Bindung laut {bind}; deren Abfrage ({abf}) steckt als Text im Paket und läuft vor UND nach den Änderungen; Abweichung = Abbruch ohne Änderung.
"""
EIN = 'Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand (Signatur) = nichts schreiben. Probe: Abbruch am Ende, alles zurück.'
RUE = 'Rücknahme und Rücknahme-Probe sind byte-gleich bis auf die Zeile v_probe. Schon zurückgenommen = nichts zu tun. Abbruch, wenn eine neue Aufgabe schon benutzt wurde.'

DECL = """  v_probe boolean := {probe};
  v_b constant jsonb := $gsb${bindung}$gsb$;
  v_d constant jsonb := $gsd${daten}$gsd$;
  v_m constant text := '{sig}';
  v_q constant text := $gsq${abfrage}$gsq$;
  v_f text[] := '{{}}'; v_xid xid; v_e schule.einheit; v_ist jsonb; v_ids bigint[]; v_zust text; v_sql text; v_fp text[]; v_fp2 text[]; v_audit jsonb := '{{}}'; v_soll jsonb; v_bericht jsonb;
  tab text; cnt bigint; r record; v_n int; v_x jsonb; v_id bigint; v_evor jsonb; v_st text; v_ref text; v_oid bigint; v_ofrei boolean;"""

ANFANG = """  if pg_current_xact_id_if_assigned() is not null then
    raise exception '{name} ABBRUCH, nichts geändert: Transaktions-ID schon vergeben (frühere Schreibvorgänge oder verkettete Pakete). Paket allein in frischer Transaktion ausführen.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  select * into v_e from schule.einheit e where e.id = 39 for no key update;
  v_evor := to_jsonb(v_e); v_st := v_e.status;
  execute v_q into v_ist;
  if v_ist is distinct from v_b or v_st <> 'freigegeben' then
    raise exception '{name} ABBRUCH, nichts geändert: Ausgangszustand weicht von der Bindung ab (Teile: %)', (select string_agg(k, ', ') from jsonb_object_keys(v_b) k where v_ist->k is distinct from v_b->k); end if;
"""
FPSQL = """  v_sql := (select 'select array[(select md5(coalesce(string_agg(to_jsonb(a)::text, '','' order by a.id), '''')) from schule.aufgabe a where @AFREMD@),'
    || '(select md5(coalesce(string_agg(to_jsonb(f)::text, '','' order by f.aufgabe_id, f.nr), '''')) from schule.aufgabe_fehlbild f where f.aufgabe_id in (select a.id from schule.aufgabe a where @AFREMD@)),'
    || '(select md5(coalesce(string_agg(to_jsonb(g)::text, '','' order by g.aufgabe_id), '''')) from schule.aufgabe_regel g where g.aufgabe_id in (select a.id from schule.aufgabe a where @AFREMD@)),'
    || string_agg(format('(select md5(coalesce(string_agg(x::text, '','' order by x::text), '''')) from schule.%I x)', n), ',') || ']'
    from unnest(array['aufgabe_vtest', 'aufgabe_nicht_schwer', 'etappe_text', 'lernziel_stand', 'karte_stand']) n);
  execute v_sql into v_fp;
"""
ENDE = """  execute v_sql into v_fp2;
  if v_fp is distinct from v_fp2 then v_f := array_append(v_f, 'Fingerabdruck verändert (Stelle ' || (select string_agg(i::text, ',') from generate_subscripts(v_fp, 1) i where v_fp[i] is distinct from v_fp2[i]) || ')'); end if;
  execute v_q into v_ist;
  if v_ist is distinct from v_b or (select to_jsonb(e) from schule.einheit e where e.id = 39) is distinct from v_evor then v_f := array_append(v_f, 'Bindung oder Einheitszeile nach den Änderungen verändert'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from v_soll then v_f := v_f || format('Schreibprüfung: %s, erwartet %s', v_audit, v_soll); end if;
  if array_length(v_f, 1) > 0 then raise exception '{name} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
"""
SCHLUSS = """  v_bericht := jsonb_build_object('zustand_vorher', v_zust, 'schreibzeilen_je_tabelle', v_audit, 'aufgaben_jetzt', cardinality(v_ids), 'freigegeben', (select count(*) from schule.aufgabe a where a.id = any(v_ids) and a.freigegeben));
  if v_probe then raise exception 'PROBELAUF bestanden ({name} {kurz}): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{name} {kurz} fertig: %', v_bericht::text;
end $gsa$;
"""
INSERT = """    for v_x in select x from jsonb_array_elements(v_d) x order by (x->>'r')::int loop
      insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, punkte_max, reihenfolge, pool, freigegeben, typ, form, zaehlt)
        values (39, (v_b->'einheit'->>'thema_id')::bigint, v_x->>'t', case v_x->>'p' when 'uebung' then 'uebung' else 'blocktest' end, (v_x->>'s')::smallint, v_x->>'l', v_x->>'y',
                v_x->'f', v_x->'a', v_x->'o', v_x->>'h', v_x->>'w', 1, (v_x->>'r')::int, v_x->>'p', true, v_x->>'g', null, null) returning id into v_id;
      insert into schule.aufgabe_regel (aufgabe_id, regel) values (v_id, v_x->>'rg');
      insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
        select v_id, o::smallint, f->>0, (f->>1)::smallint, f->>2, f->>3, f->>4, f->>5 from jsonb_array_elements(v_x->'fb') with ordinality t(f, o);
    end loop;
"""
PRUEF = """  select count(*) into v_n from schule.aufgabe a where a.id = any(v_ids) and (select md5(string_agg(@SIG@ || @SIGF@, ',' order by a.reihenfolge)) from schule.aufgabe a where a.id = any(v_ids)) = v_m;
  if v_n <> cardinality(v_ids) or cardinality(v_ids) <> jsonb_array_length(v_d) then v_f := array_append(v_f, 'Zeilen oder Signatur (Aufgaben, Regel, Fehlbilder) weichen vom Paket ab'); end if;
  select count(*) into v_n from schule.aufgabe a join schule.aufgabe_fehlbild f on f.aufgabe_id = a.id cross join lateral (select schule.fehlbild_probeantwort(a, f.art, f.luecke, f.wert) p) q
   where a.id = any(v_ids) and not (coalesce((schule.antwort_bewerten(a, q.p)->>'format_ok')::boolean, false) and not coalesce((schule.antwort_bewerten(a, q.p)->>'richtig')::boolean, true)
     and schule.fehlbild_finden(a, q.p) = f.nr);
  if v_n > 0 then v_f := v_f || format('%s Fehlbilder werden nicht als falsch und eindeutig erkannt', v_n); end if;
  select count(*) into v_n from schule.aufgabe a where a.id = any(v_ids) and not coalesce((schule.antwort_bewerten(a, case a.antworttyp when 'zahl' then jsonb_build_object('wert', a.loesung->>'wert')
    when 'auswahl' then jsonb_build_object('index', (a.loesung->>'index')::int) else jsonb_build_object('werte', a.loesung->'werte') end)->>'richtig')::boolean, false);
  if v_n > 0 then v_f := v_f || format('%s Lösungen werden nicht als richtig bewertet', v_n); end if;
"""
VERWEISE = """    for r in select c.conrelid::regclass::text rel, a.attname::text col from pg_constraint c join pg_attribute a on a.attrelid = c.conrelid and a.attnum = any(c.conkey)
              where c.contype = 'f' and c.confrelid = 'schule.aufgabe'::regclass and c.conrelid not in ('schule.aufgabe_fehlbild'::regclass, 'schule.aufgabe_regel'::regclass) order by 1, 2 loop
      execute format('select count(*) from %s where %I = any($1)', r.rel, r.col) into cnt using v_ids;
      if cnt > 0 then v_ref := coalesce(v_ref || ', ', '') || r.rel || '.' || r.col || ': ' || cnt; end if;
    end loop;
    if exists (select 1 from schule.testsitzung t where t.aufgaben && v_ids) then v_ref := coalesce(v_ref || ', ', '') || 'testsitzung.aufgaben'; end if;
    if v_ref is not null then raise exception '{name} ABBRUCH, nichts geändert: die neuen Aufgaben sind schon benutzt (%). Dann sperren (freigegeben = false) statt löschen: Entscheidung des Projektleiters.', v_ref; end if;
"""
AUF = "    if v_st = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 39; end if;\n"
ZU = "    if v_st = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 39; end if;\n"
FEST = ("  select count(*) into v_n from schule.aufgabe a where a.einheit_id = 39 and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' and a.freigegeben"
        " and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id);\n"
        "  if v_n <> 1 then v_f := v_f || format('freigegebene Test-Aufgaben der Etappe subtrahieren ohne aufgabe_vtest-Kennzeichen: %s statt 1', v_n); end if;\n")


def teile(key, zeilen):
    """(Platzbedingung der neuen Zeilen, Bedingung 'nicht unsere' für die Fingerabdrücke)"""
    if key == 'test':
        wo = f"a.einheit_id = {EID} and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' and {B_NEW_TXT}"
        return wo, f"not (a.einheit_id = {EID} and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' and (a.frage->>'text' = '{ALT_TEXT}' or {B_NEW_TXT}))"
    rs = [x['r'] for x in zeilen]
    wo = f"a.einheit_id = {EID} and a.pool = 'uebung' and a.reihenfolge between {min(rs)} and {max(rs)}"
    return wo, f"not ({wo})"


def koerper(key, art, wo):
    t = key == 'test'
    if t:
        vor = (f"  select count(*) into v_n from schule.aufgabe a where {B_OLD};\n"
               "  if v_n <> 1 then raise exception '{name} ABBRUCH, nichts geändert: bisherige Test-Aufgabe nicht eindeutig (% Treffer)', v_n; end if;\n"
               f"  select a.id, a.freigegeben into v_oid, v_ofrei from schule.aufgabe a where {B_OLD};\n"
               f"  v_ids := array(select a.id from schule.aufgabe a where {wo});\n"
               "  v_zust := case when cardinality(v_ids) = 0 and v_ofrei then 'alt' when cardinality(v_ids) = 1 and not v_ofrei then 'neu' else 'gemischt' end;\n"
               "  if v_zust = 'gemischt' then raise exception '{name} ABBRUCH, nichts geändert: gemischter Zustand (neue Aufgaben %, bisherige freigegeben %)', cardinality(v_ids), v_ofrei; end if;\n")
    else:
        vor = (f"  v_ids := array(select a.id from schule.aufgabe a where {wo} order by a.reihenfolge);\n"
               "  v_zust := case cardinality(v_ids) when 0 then 'alt' when jsonb_array_length(v_d) then 'neu' else 'gemischt' end;\n"
               "  if v_zust = 'gemischt' then raise exception '{name} ABBRUCH, nichts geändert: % von % Plätzen belegt (gemischter Zustand)', cardinality(v_ids), jsonb_array_length(v_d); end if;\n")
    if art == 'ein':
        vor += ("  if exists (select 1 from schule.aufgabe a join jsonb_array_elements(v_d) x on a.frage = x->'f' where a.einheit_id = 39 and a.id <> all(v_ids)) then\n"
                "    raise exception '{name} ABBRUCH, nichts geändert: fremde Aufgabe gleichen Textes in Einheit 39'; end if;\n")
        neu = f"    v_ids := array(select a.id from schule.aufgabe a where {wo} order by a.reihenfolge);\n"
        if t:
            tun = ("  if v_zust = 'alt' then\n" + INSERT + neu + AUF + "    update schule.aufgabe set freigegeben = false where id = v_oid;\n" + ZU + "  end if;\n"
                   "  v_soll := case v_zust when 'alt' then jsonb_build_object('aufgabe', 2, 'aufgabe_regel', 1, 'aufgabe_fehlbild', jsonb_array_length(v_d->0->'fb'), 'einheit', 1) else '{}'::jsonb end;\n"
                   + PRUEF + FEST + "  if (select freigegeben from schule.aufgabe where id = v_oid) then v_f := array_append(v_f, 'bisherige Test-Aufgabe noch freigegeben'); end if;\n")
        else:
            tun = ("  if v_zust = 'alt' then\n" + INSERT + neu + "  end if;\n"
                   "  v_soll := case v_zust when 'alt' then jsonb_build_object('aufgabe', jsonb_array_length(v_d), 'aufgabe_regel', jsonb_array_length(v_d),\n"
                   "    'aufgabe_fehlbild', (select sum(jsonb_array_length(x->'fb')) from jsonb_array_elements(v_d) x)) else '{}'::jsonb end;\n" + PRUEF)
    else:
        loeschen = AUF + "    delete from schule.aufgabe_fehlbild where aufgabe_id = any(v_ids);\n    delete from schule.aufgabe_regel where aufgabe_id = any(v_ids);\n    delete from schule.aufgabe where id = any(v_ids);\n"
        if t:
            tun = ("  if v_zust = 'neu' then\n" + PRUEF + VERWEISE + loeschen + "    update schule.aufgabe set freigegeben = true where id = v_oid;\n" + ZU + "    v_ids := '{}';\n  end if;\n"
                   "  v_soll := case v_zust when 'neu' then jsonb_build_object('aufgabe', 1, 'einheit', 1) else '{}'::jsonb end;\n" + FEST
                   + "  if not (select freigegeben from schule.aufgabe where id = v_oid) then v_f := array_append(v_f, 'bisherige Test-Aufgabe nicht wieder freigegeben'); end if;\n")
        else:
            tun = ("  if v_zust = 'neu' then\n" + PRUEF + VERWEISE + loeschen + ZU + "    v_ids := '{}';\n  end if;\n"
                   "  v_soll := case v_zust when 'neu' then jsonb_build_object('einheit', 1) else '{}'::jsonb end;\n")
    return vor, tun


def paket(key, art, probe, bindung, zeilen, abfrage, m):
    c = PAKETE[key]
    wo, afremd = teile(key, zeilen)
    d = zeilen if art == 'ein' else [x['r'] for x in zeilen]
    modus = 'Einspielen' if art == 'ein' else 'Rücknahme'
    b = BIND_A if c['bind'] == 'a' else BIND_B
    ab = ABF_A if c['bind'] == 'a' else ABF_B
    kopf = KOPF.format(titel=c['titel'], modus=modus, kopf2=EIN if art == 'ein' else RUE, bind=b.name, abf=ab.name)
    decl = DECL.format(probe='true' if probe else 'false', bindung=js(bindung), daten=js(d), sig=m, abfrage=abfrage)
    vor, tun = koerper(key, art, wo)
    kurz = 'Einspielen' if art == 'ein' else 'Rücknahme'
    t = kopf + 'do $gsa$\ndeclare\n' + decl + '\nbegin\n' + ANFANG + vor + FPSQL + tun + ENDE + SCHLUSS
    t = t.replace('@AFREMD@', afremd.replace("'", "''")).replace('@SIG@', SQL_SIG).replace('@SIGF@', SQL_SIGF)
    return t.replace('{name}', c['name']).replace('{kurz}', kurz)


def gesamt_sig(zeilen):
    return GS.md5(','.join(x['m1'] + x['m2'] for x in sorted(zeilen, key=lambda x: x['r'])))


def zeilen_von(key, thema_id):
    z = aufgaben_daten(thema_id)
    if key == 'test': return [x for x in z if x['p'] == 'test']
    return [x for x in z if x['p'] != 'test' and x['l'] == PAKETE[key]['lz']]


def pakete(pfad_a=BIND_A, pfad_b=BIND_B):
    out = []
    bind = {'a': bindung_laden(pfad_a, 'ganz_subtrahieren_aufgaben_bindung_v1', 'a'), 'b': bindung_laden(pfad_b, 'ganz_subtrahieren_testersatz_bindung_v1', 'b')}
    for key, c in PAKETE.items():
        b = bind[c['bind']]
        z = zeilen_von(key, int(b['einheit']['thema_id']))
        sel, _ = abfrage_a() if c['bind'] == 'a' else abfrage_b()
        for suffix, art, probe in (('probe', 'ein', True), ('einspielen', 'ein', False), ('ruecknahme_probe', 'rueck', True), ('ruecknahme', 'rueck', False)):
            out.append((f"{c['pre']}_{suffix}.sql", paket(key, art, probe, b, z, sel, gesamt_sig(z))))
    return out


def fehlbilder(pruefen):
    ziele = []
    for x in aufgaben_daten(16):
        ziele.append({'frage': x['f']['text'], 'thema': G.THEMA, 'lernkarte': x['l'], 'pool': x['p'], 'stufe': x['s'], 'typ': x.get('g'), 'antwortform': x['y'], 'platz': x['r'],
                      'regel': x['rg'], 'in_themen_datei': True, 'fehlbilder': G.FEHLBILD[x['f']['text']]})
    text = json.dumps({'stand': '2026-12-17', 'auftrag': 'helfer-ganz-subtrahieren',
                       'hinweis': 'Fehlbilder der 17 neuen Aufgaben (1 Ersatz-Testaufgabe, 16 Übungen). antwort = falsche Antwort (zahl, luecken: Zahl; auswahl: Text der Option mit index, 0-basiert), luecke 1-basiert, '
                                  'c = Rechnung (exakt nachgerechnet beim Erzeugen), beschreibung = Rückmeldung an das Kind (Prüfauftrag, keine Diagnose). platz = reihenfolge in der Datenbank (Übungen ab 90794, Test 489). '
                                  'regel = Regelbezug (aufgabe_regel). Die Ersatz-Testaufgabe ersetzt die bisherige Test-Aufgabe der Etappe subtrahieren.',
                       'aufgaben': ziele}, ensure_ascii=False, indent=1) + '\n'
    if pruefen: return FEHLBILD_DATEI.exists() and FEHLBILD_DATEI.read_text(encoding='utf-8') == text
    FEHLBILD_DATEI.write_text(text, encoding='utf-8')
    return True


def main():
    a = sys.argv[1:]
    pr = '--pruefen' in a
    if '--abfragen' in a:
        ok = True
        for p, t in ((ABF_A, abfragen_text('a')), (ABF_B, abfragen_text('b')), (IST_ABF, ist_stand_text())):
            if pr: ok &= p.exists() and p.read_text(encoding='utf-8') == t
            else: p.write_text(t, encoding='utf-8')
        if pr: print('Abfragen aktuell' if ok else 'Abfragen veraltet'); sys.exit(0 if ok else 1)
        return
    if '--fehlbilder' in a:
        ok = fehlbilder(pr)
        if pr: print('Fehlbilder-Datei aktuell' if ok else 'Fehlbilder-Datei veraltet'); sys.exit(0 if ok else 1)
        return
    if '--pakete' in a:
        pa = Path(a[a.index('--bindung-a') + 1]) if '--bindung-a' in a else BIND_A
        pb = Path(a[a.index('--bindung-b') + 1]) if '--bindung-b' in a else BIND_B
        ps = pakete(pa, pb)
        for n, t in ps:
            assert len(t.encode('utf-8')) < 19000, (n, len(t.encode('utf-8')))
        E.schreiben([(AUS / n, t) for n, t in ps], pr)
        return
    print(f'{len(G.NEU)} Übungen (Plätze {PLATZ0}..{PLATZ0 + len(G.NEU) - 1}) und 1 Ersatz-Testaufgabe (Platz {PLATZ_TEST}); Regel: {REGEL}')


if __name__ == '__main__':
    main()
