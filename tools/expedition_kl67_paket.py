#!/usr/bin/env python3
"""Einspiel-Pakete (als ENTWURF) für die 13 neuen Expeditionen Klasse 6 und 7 (6-pizzaabend … 6-klassenumfrage, 7-seerosenteich … 7-treffpunkt).

Gleiche Bausteine wie tools/expedition_paket.py (Vorlagen IMPORT und RUECK werden von dort übernommen und hier nur an wenigen, geprüften Stellen angepasst):
  - die übrigen Expeditionen sind alle außer diesen 13 (auch die drei Klasse-7-Expeditionen, die inzwischen freigegeben sind): Reihenfolge der 13 untereinander egal
  - Start nur in einer frischen Transaktion (pg_current_xact_id_if_assigned() muss NULL sein), sonst Abbruch vor jeder Änderung
  - Abbruch, falls ein Kind ohne Teststatus die frisch eingespielte Entwurfs-Expedition sehen würde
Je Expedition vier Dateien: probe, einspielen, ruecknahme_probe, ruecknahme  (tools/tests/aus/expedition_kl67_<name>_*.sql, 52 Dateien).
Zweiter Schritt (nach dem Einspielen der 13 Entwürfe in der echten Datenbank): Stationen-Pakete und Freigabe-Pakete, je vier Dateien (probe, einspielen, ruecknahme_probe, ruecknahme):
  tools/tests/aus/expedition_kl67_stationen_*.sql   13 Stationen (reise_station) und 13 Zuordnungen (reise_station_expedition)
  tools/tests/aus/expedition_kl67_freigabe_*.sql    Status entwurf -> freigegeben (nur die Spalte status der 13 Köpfe); Rücknahme setzt zurück und bricht ab, sobald ein Kind ohne Test
                                                    ein Angebot oder eine Antwort hat
  Ablauf: Abfrage G der Abfrage-Datei ausführen, die eine Zelle unverändert als tools/expedition_kl67_bindung_stationen.json speichern, dann
          python3 -I -B tools/expedition_kl67_paket.py --stationen [--bindung-stationen DATEI] [--pruefen]     (ohne die Datei: FEHLER, nie ein stiller Rückfall)
  Reihenfolge: 52 Entwurfs-Pakete (vorhanden) -> Stationen -> App mit den 13 neuen Stationen ausliefern -> Freigabe. Rücknahme umgekehrt (Freigabe, Stationen, Entwürfe).

Die ECHTEN Werte der Datenbank stehen NICHT im Code. Ablauf:
  1. python3 -I -B tools/expedition_kl67_paket.py --abfragen      schreibt tools/tests/aus/expedition_kl67_bindung_abfragen.sql (nur SELECT)
  2. Projektleiter führt die Abfragen auf der echten Datenbank aus; das Ergebnis der Abfrage B (eine Zelle, Spalte "bindung") wird unverändert als
     tools/expedition_kl67_bindung.json gespeichert
  3. python3 -I -B tools/expedition_kl67_paket.py --pakete [--bindung DATEI]   schreibt die 52 Pakete (ohne Datei: FEHLER, nie ein stiller Rückfall)
  Mit --pruefen statt Schreiben: Dateien mit dem Erzeuger vergleichen.
"""
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import expedition_paket as P  # noqa: E402

AUS = WURZEL / 'tools' / 'tests' / 'aus'
BINDUNG_PFAD = WURZEL / 'tools' / 'expedition_kl67_bindung.json'
ABFRAGEN_PFAD = AUS / 'expedition_kl67_bindung_abfragen.sql'
LIMIT = 19000
ALLE = ['6-pizzaabend', '6-preisschilder', '6-rezept', '6-teppichboden', '6-regentonne', '6-groessenordnungen', '6-sparbuch', '6-klassenumfrage',
        '7-seerosenteich', '7-fliesenornament', '7-taxi_leihrad', '7-sportfest', '7-treffpunkt']
DREI_K7 = P.DREI
# Funktion -> von welchen Paketen sie gebunden wird (md5(pg_get_functiondef) im Paket gegen die Datenbank geprüft)
FUNKTIONEN = {'schule.expedition_importieren(jsonb, text)': ['einspielen'],
              'schule.expedition_sichtbar(bigint, schule.expedition)': ['einspielen', 'ruecknahme'],
              'schule.expedition_voraussetzungen_ok(bigint, schule.expedition)': ['einspielen']}
BINDUNG = {art: [g for g, arten in FUNKTIONEN.items() if art in arten] for art in ('einspielen', 'ruecknahme')}
BINDUNG_SF_PFAD = WURZEL / 'tools' / 'expedition_kl67_bindung_stationen.json'
AUFBAU_PFAD = WURZEL / 'inhalte' / 'reise' / 'aufbau-vorschlag.json'
FUNKTIONEN_SF = ['schule.expedition_sichtbar(bigint, schule.expedition)', 'schule.expedition_voraussetzungen_ok(bigint, schule.expedition)', 'schule.expedition_zustand(bigint, schule.expedition)']
# Die 13 Stationen (Reihenfolge = Stationsnummer 25 bis 37 in der App). Quellen und Prüfung: inhalte/plan/expeditionen-kl67-inhalte.md, Abschnitt "Stationen geprüft".
# Matienzo: nur auf Minuten belegt (64°58′ S, 60°04′ W), Dezimalgrad daraus gerechnet und gerundet. Fossil Bluff und Sky Blu sind Logistikstützpunkte des BAS, keine Forschungsstationen (Name sagt es).
# Breite und Länge in Dezimalgrad (Süd und West negativ); beim Erzeugen auf fünf Stellen gerundet (kaufmännisch), wie die Spalten numeric(9,5).
STATIONEN = [
    dict(key='6-pizzaabend', name='Orcadas-Station', betreiber='Argentinien', breite=-60.737963, laenge=-44.737891),
    dict(key='6-preisschilder', name='Mirny-Station', betreiber='Russland', breite=-66.553122, laenge=93.009724),
    dict(key='6-rezept', name='Matienzo-Station', betreiber='Argentinien', breite=-64.96667, laenge=-60.06667),
    dict(key='6-teppichboden', name='Taishan-Station', betreiber='China', breite=-73.863889, laenge=76.974167),
    dict(key='6-regentonne', name='Aboa-Station', betreiber='Finnland', breite=-73.042283, laenge=-13.407350),
    dict(key='6-groessenordnungen', name='SANAE IV', betreiber='Südafrika', breite=-71.673611, laenge=-2.828611),
    dict(key='6-sparbuch', name='Molodjoschnaja-Station', betreiber='Russland', breite=-67.665900, laenge=45.841143),
    dict(key='6-klassenumfrage', name='Tor-Station', betreiber='Norwegen', breite=-71.889477, laenge=5.159545),
    dict(key='7-seerosenteich', name='Svea-Station', betreiber='Schweden', breite=-74.583333, laenge=-11.216667),
    dict(key='7-fliesenornament', name='Logistikstützpunkt Fossil Bluff', betreiber='Vereinigtes Königreich', breite=-71.333333, laenge=-68.283333),
    dict(key='7-taxi_leihrad', name='Gabriel-de-Castilla-Station', betreiber='Spanien', breite=-62.976951, laenge=-60.675305),
    dict(key='7-sportfest', name='Logistikstützpunkt Sky Blu', betreiber='Vereinigtes Königreich', breite=-74.856344, laenge=-71.586822),
    dict(key='7-treffpunkt', name='Belgrano-II-Station', betreiber='Argentinien', breite=-77.873696, laenge=-34.627588),
]
STATIONEN_VORSCHLAG = [x['name'] for x in STATIONEN]   # Abfrage F: sind die Namen in der Datenbank schon vergeben?


def name(key):
    return 'expedition_kl67_' + key.split('-', 1)[1]


def lade(key):
    d = P.lade(key)
    assert d['schluessel'] == key and d['klasse'] == {'gym_by': int(key[0])}, key
    return d


def paare():
    """Alle (Thema, Lernziel)-Voraussetzungen: {(thema, lernziel): [Expeditionen]}, sortiert."""
    out = {}
    for k in ALLE:
        for v in lade(k)['voraussetzungen']:
            out.setdefault((v['thema_schluessel'], v['lernziel']), []).append(k)
    return dict(sorted(out.items()))


def themen():
    return sorted({t for t, _ in paare()})


def lade_bindung(pfad=None):
    """Liest die Bindungsdatei (Ergebnis der Abfrage B) und prüft sie streng: fehlende oder falsch geformte Werte = Abbruch."""
    pfad = Path(pfad) if pfad else BINDUNG_PFAD
    try:
        r = json.loads(pfad.read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        sys.exit(f'FEHLER: Bindungsdatei {pfad} fehlt oder ist kein JSON ({e}). Erzeugen: Abfrage B aus {ABFRAGEN_PFAD.relative_to(WURZEL)} auf der echten Datenbank ausführen '
                 f'(nur SELECT), den Zelleninhalt der Spalte "bindung" unverändert speichern.')
    pruefe_bindung(r, pfad)
    return r


def pruefe_bindung(r, pfad='Bindung'):
    for k in ('fremd_expedition', 'fremd_aufgabe', 'bezug', 'funktion'):
        if k not in r:
            sys.exit(f'FEHLER: {pfad}: Schlüssel {k} fehlt')
    for k in ('fremd_expedition', 'fremd_aufgabe'):
        v = r[k]
        if not (isinstance(v, list) and len(v) == 2 and type(v[0]) is int and v[0] >= 0 and isinstance(v[1], str) and re.fullmatch(r'[0-9a-f]{32}', v[1])):
            sys.exit(f'FEHLER: {pfad}: {k} muss [Anzahl, md5] sein, ist {v!r}')
    for t in themen():
        v = r['bezug'].get(t)
        if not (isinstance(v, list) and len(v) == 2 and all(type(x) is int and x > 0 for x in v)):
            sys.exit(f'FEHLER: {pfad}: bezug.{t} muss [thema_id, einheit_id] sein, ist {v!r} (Thema oder Einheit nicht gefunden?)')
    for g in FUNKTIONEN:
        v = r['funktion'].get(g)
        if not (isinstance(v, str) and re.fullmatch(r'[0-9a-f]{32}', v)):
            sys.exit(f'FEHLER: {pfad}: funktion.{g} muss ein md5 sein, ist {v!r} (Funktion nicht gefunden?)')


# ---- Abfragen für den Projektleiter (nur SELECT) ---------------------------------------------------------------------------------------------
def sql_liste(xs):
    return 'array[' + ', '.join("'%s'" % x for x in xs) + ']'


def abfragen_sql():
    alle = sql_liste(ALLE)
    th = sql_liste(themen())
    fun = sql_liste(FUNKTIONEN)
    werte = ',\n    '.join("('%s', '%s', '%s')" % (t, lz, ', '.join(ks)) for (t, lz), ks in paare().items())
    ewig = sql_liste(STATIONEN_VORSCHLAG)
    fun_sf = sql_liste(FUNKTIONEN_SF)
    koord = ', '.join('(%s::numeric, %s::numeric)' % (x['b'], x['l']) for x in stationen())
    lat = ("left join lateral (select e.id, e.status from schule.einheit e where e.thema_id = th.id and e.status <> 'ersetzt' "
           "order by (e.status in ('freigegeben', 'geprueft')) desc, e.version desc limit 1) ei on true")
    return f"""-- Abfragen zur Bindung der 13 Entwurfs-Pakete (Klasse 6 und 7). Erzeugt von tools/expedition_kl67_paket.py --abfragen. NUR LESEN: jede Abfrage ist ein einzelnes SELECT.
-- Reihenfolge und Ablauf:
--   1. Abfragen A, C, D, E einzeln ausführen und die Ergebnisse dem Helfer / Prüfer geben (sie ändern nichts am Paket, zeigen aber, ob der Zustand wie erwartet ist).
--   2. Abfrage B ausführen. Sie liefert GENAU EINE Zeile mit EINER Spalte "bindung" (JSON). Den Inhalt dieser einen Zelle unverändert (nichts ergänzen, nichts umbrechen,
--      nichts kürzen) als Datei tools/expedition_kl67_bindung.json speichern (UTF-8) oder dem Helfer als Text geben.
--   3. Mit der Datei: python3 -I -B tools/expedition_kl67_paket.py --pakete   (schreibt die 52 Pakete nach tools/tests/aus/expedition_kl67_*.sql).
--   4. Die Werte in B ändern sich, sobald irgendeine Expedition oder ein Expedition-Teil verändert wird (auch von anderen Paketen). Dann B erneut ausführen und neu erzeugen;
--      ein veraltetes Paket bricht von selbst mit "übrige Expeditionen: Paket erwartet ..." ab, ohne etwas zu schreiben.
--   5. STATIONEN UND FREIGABE (erst NACH dem Einspielen der 13 Entwürfe): Abfrage F ausführen (Ergebnis dem Helfer / Prüfer geben), dann Abfrage G. G liefert GENAU EINE Zeile mit EINER Spalte
--      "bindung_stationen" (JSON). Den Inhalt dieser einen Zelle unverändert als Datei tools/expedition_kl67_bindung_stationen.json speichern (UTF-8) oder dem Helfer als Text geben.
--      Mit der Datei: python3 -I -B tools/expedition_kl67_paket.py --stationen   (schreibt die 8 Pakete expedition_kl67_stationen_* und expedition_kl67_freigabe_*).
-- Stand des Messwerts vom Projektleiter am 15.12.: 24 Expeditionen, alle 24 freigegeben (darunter 7-spielplatz, 7-preisentwicklung, 7-pflasterplatz), 24 Stationen;
-- danach 13 Entwürfe eingespielt: 37 Expeditionen (24 freigegeben, 13 entwurf, je 5 Teile), 170 Expedition-Teile, 24 Stationen, 24 Zuordnungen, 1 Angebot.

-- A. Zustand je Status und Zahl der Expedition-Teile, Stationen, Zuordnungen und Angebote. Erwartet (nach Messung 15.12.): 24 Expeditionen, 24 freigegeben, 0 entwurf; Stationen 24; Zuordnungen 24;
--    Teile mit pool 'expedition': 105 (= 21 mal Bestand 90 + 3 mal 5); sind die Zahlen anders, bitte melden, bevor B ausgewertet wird.
--    Nach dem Einspielen der 13 Entwürfe (Stand 15.12.): 37 Expeditionen, 24 freigegeben, 0 geprueft, 13 entwurf, 170 Expedition-Teile, 24 Stationen, 24 Zuordnungen, 1 Angebot.
select (select count(*) from schule.expedition) as expeditionen,
       (select count(*) from schule.expedition where status = 'freigegeben') as freigegeben,
       (select count(*) from schule.expedition where status = 'geprueft') as geprueft,
       (select count(*) from schule.expedition where status = 'entwurf') as entwurf,
       (select count(*) from schule.aufgabe where pool = 'expedition') as expedition_teile,
       (select count(*) from schule.reise_station) as stationen,
       (select count(*) from schule.reise_station_expedition) as zuordnungen,
       (select count(*) from schule.expedition_angebot) as angebote;

-- B. DIE BINDUNG (Ergebnis als tools/expedition_kl67_bindung.json speichern). Eine Zeile, eine Spalte "bindung":
--    fremd_expedition = [Anzahl, md5] der Zeilen ALLER Expeditionen außer den 13 neuen; fremd_aufgabe = [Anzahl, md5] der Expedition-Teile aller Expeditionen außer den 13 neuen;
--    bezug = je Thema [thema_id, einheit_id] der besten nicht ersetzten Einheit; funktion = md5(pg_get_functiondef) der drei gebundenen Funktionen.
--    Ist bei einem Thema oder einer Funktion null gemeldet, fehlt sie in der Datenbank: dann nichts speichern, melden.
select jsonb_build_object(
 'fremd_expedition', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), ''))) from schule.expedition x where x.schluessel <> all({alle})),
 'fremd_aufgabe', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), ''))) from schule.aufgabe a where a.pool = 'expedition'
                    and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any({alle}))),
 'bezug', (select jsonb_object_agg(b.sch, jsonb_build_array(th.id, ei.id)) from unnest({th}) b(sch)
             left join schule.thema th on th.schluessel = b.sch
             {lat}),
 'funktion', (select jsonb_object_agg(g, md5(pg_get_functiondef(to_regprocedure(g)))) from unnest({fun}) g)
) as bindung;

-- C. Voraussetzungs-Paare (Thema, Lernziel): {len(paare())} Zeilen, eine je Paar. Spalte ok muss überall true sein.
--    ok = Thema vorhanden, beste Einheit hat Status freigegeben, und es gibt mindestens eine Übungskarte (pool 'uebung') mit variante_gruppe = Lernziel in einer nicht ersetzten Einheit des Themas
--    (genau die Prüfung der Importfunktion). karten_freigegeben_in_einheit zeigt zusätzlich die freigegebenen Karten in der gebundenen Einheit.
select p.thema, p.lernziel, p.expeditionen, th.id as thema_id, th.teil_stamm, ei.id as einheit_id, ei.status as einheit_status,
       (select count(*) from schule.aufgabe a where a.einheit_id = ei.id and a.pool = 'uebung' and a.freigegeben and a.variante_gruppe = p.lernziel) as karten_freigegeben_in_einheit,
       (select count(*) from schule.aufgabe a join schule.einheit e2 on e2.id = a.einheit_id
         where e2.thema_id = th.id and e2.status <> 'ersetzt' and a.pool = 'uebung' and a.variante_gruppe = p.lernziel) as karten_importfunktion,
       (th.id is not null and ei.status = 'freigegeben' and exists (select 1 from schule.aufgabe a join schule.einheit e2 on e2.id = a.einheit_id
         where e2.thema_id = th.id and e2.status <> 'ersetzt' and a.pool = 'uebung' and a.variante_gruppe = p.lernziel)) as ok
  from (values
    {werte}
  ) p(thema, lernziel, expeditionen)
  left join schule.thema th on th.schluessel = p.thema
  {lat}
 order by p.thema, p.lernziel;

-- D. Sind die 13 Schlüssel schon vergeben? Erwartet VOR dem Einspielen: 0 Zeilen (sonst melden; das Paket bricht in dem Fall ab, wenn die Zeile nicht genau der Datei entspricht). Erwartet NACH dem Einspielen: 13 Zeilen, status entwurf, teile 5.
select id, schluessel, status, version, (select count(*) from schule.aufgabe a where a.expedition_id = x.id) as teile
  from schule.expedition x where x.schluessel = any({alle}) order by schluessel;

-- E. Trigger (nicht systeminterne) auf den vom Paket geschriebenen und gelesenen Tabellen; reine Information, damit Nebenwirkungen beim Einspielen vorab bekannt sind
--    (das Paket prüft ohnehin, dass außer expedition und aufgabe nichts geschrieben wird, und bricht sonst ab).
select c.relname as tabelle, t.tgname as trigger, t.tgenabled as aktiv, pg_get_triggerdef(t.oid) as definition
  from pg_trigger t join pg_class c on c.oid = t.tgrelid
 where not t.tgisinternal and c.relnamespace = 'schule'::regnamespace and c.relname in ('expedition', 'aufgabe', 'expedition_angebot', 'reise_station', 'reise_station_expedition')
 order by 1, 2;

-- F. Vorprüfung für das Stationen- und Freigabe-Paket: Zeilenzahl und md5 aller Stationen und Zuordnungen, md5 der Zustandsfunktion, ob einer der 13 Stationsnamen schon vergeben ist
--    (erwartet: 0) und ob eine vorhandene Station näher als 1 Grad in Breite UND Länge an einer der 13 neuen liegt (erwartet: 0; sonst melden, die Karte wäre dort unleserlich).
select (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.id), ''))) from schule.reise_station t) as stationen,
       (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.expedition_id), ''))) from schule.reise_station_expedition t) as zuordnungen,
       md5(pg_get_functiondef(to_regprocedure('schule.expedition_zustand(bigint, schule.expedition)'))) as zustand_md5,
       (select count(*) from schule.reise_station where name = any({ewig})) as namen_schon_vergeben,
       (select count(*) from schule.reise_station s, (values {koord}) v(b, l) where abs(s.breite - v.b) < 1 and abs(s.laenge - v.l) < 1) as nahe_bestehende;

-- G. DIE BINDUNG FÜR STATIONEN UND FREIGABE (Ergebnis als tools/expedition_kl67_bindung_stationen.json speichern). Nur ausführen, wenn die 13 Entwürfe eingespielt sind. Eine Zeile, eine Spalte "bindung_stationen":
--    wie B (fremd_expedition, fremd_aufgabe, bezug), dazu fremd_station = [Anzahl, md5] der Stationszeilen außer den 13 Namen, fremd_station_expedition = [Anzahl, md5] der Zuordnungen außer denen der 13
--    Expeditionen, und funktion = md5(pg_get_functiondef) von expedition_sichtbar, expedition_voraussetzungen_ok und expedition_zustand (die Freigabe bindet auch die Zustandsfunktion mit der Staffelung).
--    Ist bei einem Thema oder einer Funktion null gemeldet, fehlt sie in der Datenbank: dann nichts speichern, melden. Nur lesend.
select jsonb_build_object(
 'fremd_expedition', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), ''))) from schule.expedition x where x.schluessel <> all({alle})),
 'fremd_aufgabe', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), ''))) from schule.aufgabe a where a.pool = 'expedition'
                    and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any({alle}))),
 'fremd_station', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.id), ''))) from schule.reise_station t where t.name <> all({ewig})),
 'fremd_station_expedition', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.expedition_id), ''))) from schule.reise_station_expedition t
                    where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = any({alle}))),
 'bezug', (select jsonb_object_agg(b.sch, jsonb_build_array(th.id, ei.id)) from unnest({th}) b(sch)
             left join schule.thema th on th.schluessel = b.sch
             {lat}),
 'funktion', (select jsonb_object_agg(g, md5(pg_get_functiondef(to_regprocedure(g)))) from unnest({fun_sf}) g)
) as bindung_stationen;
"""


# ---- Vorlagen ableiten ---------------------------------------------------------------------------------------------------------------------------
KOPF = """-- Expedition Klasse @@KL@@ (als ENTWURF), Paket KL67: @@WAS@@. Erzeugt von tools/expedition_kl67_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT im Paket. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Start nur in einer frischen Transaktion (Abbruch, wenn schon eine Transaktionsnummer vergeben ist). Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand);
-- Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
"""
XID_ALT = "  v_xid := pg_current_xact_id()::xid;\n"
XID_NEU = ("  if pg_current_xact_id_if_assigned() is not null then raise exception 'KL67 ABBRUCH, nichts geändert: Die Transaktion hat schon eine Transaktionsnummer (nicht frisch gestartet oder vorher geschrieben)'; end if;\n"
           + XID_ALT)
BERICHT_ALT = "  v_bericht := jsonb_build_object('expedition', v_key, 'zustand_vorher', v_zu, 'id', v_id,"
SICHTBAR = ("  select count(*) into cnt from schule.lernender l, schule.expedition x where x.id = v_id and x.status = 'entwurf' and not l.ist_test and schule.expedition_sichtbar(l.id, x);\n"
            "  if cnt > 0 then raise exception 'KL67 ABBRUCH, alles zurückgerollt: % Kinder ohne Teststatus sehen die Entwurfs-Expedition', cnt; end if;\n")
DREI_ALT = "v_drei constant text[] := array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'];"
KLASSE_ALT = """v_json->'klasse' is distinct from '{"gym_by": 7}'::jsonb"""


def vorlage(t, mit_klasse):
    assert t.startswith(P.KOPF)
    t = KOPF + t[len(P.KOPF):]
    assert t.count(DREI_ALT) == 1
    t = t.replace(DREI_ALT, 'v_alle constant text[] := array[' + ', '.join("'%s'" % k for k in ALLE) + '];').replace('v_drei', 'v_alle')
    assert t.count(XID_ALT) == 1
    t = t.replace(XID_ALT, XID_NEU)
    if mit_klasse:
        assert t.count(KLASSE_ALT) == 1 and t.count(BERICHT_ALT) == 1
        t = t.replace(KLASSE_ALT, "v_json->'klasse' is distinct from '@@KLASSE@@'::jsonb").replace(BERICHT_ALT, SICHTBAR + BERICHT_ALT)
    t = t.replace('Paket K7', 'Paket KL67').replace('K7 ', 'KL67 ')
    assert 'K7' not in t and 'v_drei' not in t
    return t


IMPORT = vorlage(P.IMPORT, True)
RUECK = vorlage(P.RUECK, False)


def soll(key, bindung):
    P.REAL_BEZUG = {k: tuple(v) for k, v in bindung['bezug'].items()}
    return P.soll(key)


def pakete(bindung):
    """Alle 52 Dateien {Dateiname: Text} aus den JSON-Dateien und der Bindung (Ergebnis der Abfrage B)."""
    pruefe_bindung(bindung)
    fx = '%d|%s' % tuple(bindung['fremd_expedition'])
    fa = '%d|%s' % tuple(bindung['fremd_aufgabe'])
    binds = lambda art: P.kompakt([{'sig': g, 'm': bindung['funktion'][g]} for g in BINDUNG[art]])  # noqa: E731
    out = {}
    for k in ALLE:
        s = soll(k, bindung)
        d = lade(k)
        for art, tpl in (('einspielen', IMPORT), ('ruecknahme', RUECK)):
            for probe in (True, False):
                t = tpl.replace('@@WAS@@', f'{s["titel"]} ({k}), ' + ('einspielen als Entwurf' if art == 'einspielen' else 'Rücknahme des Entwurfs'))
                t = P.ersetze(t, PROBE='true' if probe else 'false', KEY=k, KL=k[0], KLASSE=json.dumps(d['klasse']), MJSON=s['m_json'], SXE=s['sx_e'], SA=s['sa'], FX=fx, FA=fa, N=s['n'],
                              BEZ=P.kompakt(s['bez']) if '@@BEZ@@' in t else '', JSON=s['json'] if '@@JSON@@' in t else '',
                              BINDS=binds(art), ANGTEST=P.ANG_TEST, KAUS="array['expedition_angebot']")
                out[P.dname(name(k), art, probe) + '.sql'] = t
    return out


def pruefe(out):
    """Formale Regeln: 52 Dateien, je eine do-Anweisung, unter 19000 Byte, UTF-8, nur LF, kein BEGIN/COMMIT, Probe = Einspielen bis auf v_probe, Start in frischer Transaktion."""
    assert len(out) == 4 * len(ALLE), len(out)
    for n, t in out.items():
        b = t.encode('utf-8')
        assert len(b) < LIMIT, (n, len(b))
        assert '\r' not in t and t.endswith('\n') and not t.endswith('\n\n') and b.decode('utf-8') == t, n
        assert t.count('\ndo $kx$') == 1 and t.rstrip().endswith('end $kx$;'), n
        assert not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I), n
        assert not re.search(r'\b(drop\s+(table|function|trigger|schema)|truncate)\b', t, re.I), n
        assert 'PROBELAUF bestanden' in t and 'zurückgerollt' in t and 'K7' not in t, n
        assert t.count('pg_current_xact_id_if_assigned() is not null') == 1 and t.index('pg_current_xact_id_if_assigned()') < t.index('pg_current_xact_id()::xid'), n
        assert t.count('lock table') == 1 and t.index('pg_current_xact_id_if_assigned()') < t.index('lock table'), n
    for n, t in out.items():
        if n.endswith('_probe.sql'):
            m = n.replace('_ruecknahme_probe.sql', '_ruecknahme.sql') if n.endswith('_ruecknahme_probe.sql') else n.replace('_probe.sql', '_einspielen.sql')
            assert m in out and t.count('v_probe boolean := true;') == 1, (n, m)
            assert t.replace('v_probe boolean := true;', 'v_probe boolean := false;') == out[m], (n, m)
        else:
            assert t.count('v_probe boolean := false;') == 1 and 'v_probe boolean := true' not in t, n



# ---- Stationen und Freigabe (zweiter Schritt) --------------------------------------------------------------------------------------------------
def stationen():
    """Die 13 Stationen mit Breite/Länge als Text auf fünf Stellen (kaufmännisch gerundet wie numeric(9,5)). Prüft: Reihenfolge = ALLE, Antarktis (südlich 60 Grad S), Namen eindeutig und
    nicht in aufbau-vorschlag.json, und keine Station näher als 1 Grad in Breite UND Länge an einer anderen (weder an den 24 vorhandenen noch untereinander)."""
    from decimal import Decimal, ROUND_HALF_UP
    q = lambda x: str(Decimal(str(x)).quantize(Decimal('0.00001'), rounding=ROUND_HALF_UP))  # noqa: E731
    assert [x['key'] for x in STATIONEN] == ALLE
    out = [{'key': x['key'], 'name': x['name'], 'betreiber': x['betreiber'], 'b': q(x['breite']), 'l': q(x['laenge'])} for x in STATIONEN]
    assert len({x['name'] for x in out}) == 13
    for x in out:
        assert -90 <= float(x['b']) < -60 and -180 <= float(x['l']) <= 180 and x['name'] and x['betreiber'], x
    auf = json.loads(AUFBAU_PFAD.read_text(encoding='utf-8'))['expeditionen']
    assert not {x['name'] for x in out} & {e['station'] for e in auf}, 'Stationsname schon vergeben'
    punkte = [(e['station'], e['breite'], e['laenge']) for e in auf] + [(x['name'], float(x['b']), float(x['l'])) for x in out]
    alt = {e['station'] for e in auf}
    for i, (n1, b1, l1) in enumerate(punkte):
        for n2, b2, l2 in punkte[i + 1:]:
            if n1 in alt and n2 in alt:
                continue   # zwei schon vorhandene Stationen (z. B. McMurdo / Scott Base): nicht Sache dieser Pakete
            assert not (abs(b1 - b2) < 1 and abs(min(abs(l1 - l2), 360 - abs(l1 - l2))) < 1), f'Stationen zu nah: {n1} / {n2}'
    return out


def lade_bindung_sf(pfad=None):
    """Liest die Bindungsdatei der Abfrage G und prüft sie streng (kein stiller Rückfall)."""
    pfad = Path(pfad) if pfad else BINDUNG_SF_PFAD
    try:
        r = json.loads(pfad.read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        sys.exit(f'FEHLER: Bindungsdatei {pfad} fehlt oder ist kein JSON ({e}). Erzeugen: Abfrage G aus {ABFRAGEN_PFAD.relative_to(WURZEL)} auf der echten Datenbank ausführen '
                 f'(nur SELECT, erst wenn die 13 Entwürfe eingespielt sind), den Zelleninhalt der Spalte "bindung_stationen" unverändert speichern.')
    pruefe_bindung_sf(r, pfad)
    return r


def pruefe_bindung_sf(r, pfad='Bindung'):
    for k in ('fremd_expedition', 'fremd_aufgabe', 'fremd_station', 'fremd_station_expedition', 'bezug', 'funktion'):
        if k not in r:
            sys.exit(f'FEHLER: {pfad}: Schlüssel {k} fehlt')
    for k in ('fremd_expedition', 'fremd_aufgabe', 'fremd_station', 'fremd_station_expedition'):
        v = r[k]
        if not (isinstance(v, list) and len(v) == 2 and type(v[0]) is int and v[0] >= 0 and isinstance(v[1], str) and re.fullmatch(r'[0-9a-f]{32}', v[1])):
            sys.exit(f'FEHLER: {pfad}: {k} muss [Anzahl, md5] sein, ist {v!r}')
    for t in themen():
        v = r['bezug'].get(t)
        if not (isinstance(v, list) and len(v) == 2 and all(type(x) is int and x > 0 for x in v)):
            sys.exit(f'FEHLER: {pfad}: bezug.{t} muss [thema_id, einheit_id] sein, ist {v!r} (Thema oder Einheit nicht gefunden?)')
    for g in FUNKTIONEN_SF:
        v = r['funktion'].get(g)
        if not (isinstance(v, str) and re.fullmatch(r'[0-9a-f]{32}', v)):
            sys.exit(f'FEHLER: {pfad}: funktion.{g} muss ein md5 sein, ist {v!r} (Funktion nicht gefunden?)')


KOPF_SF = """-- Expeditionen Klasse 6 und 7 (13 neue), Paket KL67: @@WAS@@. Erzeugt von tools/expedition_kl67_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT im Paket. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Start nur in einer frischen Transaktion (Abbruch, wenn schon eine Transaktionsnummer vergeben ist). Bindung: Ausgangszustand an md5 (die 13 Entwürfe, Bezugs-Ids, vollständige Zeilen der übrigen
-- Expeditionen, Stationen und Zuordnungen, Funktionsstand); Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
"""


def vorlage_sf(t, freigabe):
    """Aus den Vorlagen der Klasse-7-Pakete (tools/expedition_paket.py) die Fassung für alle 13: Zahl 3 -> 13, drei Schlüssel -> 13, frische Transaktion, Meldungen KL67."""
    assert t.startswith(P.KOPF)
    t = KOPF_SF + t[len(P.KOPF):]
    assert t.count(XID_ALT) == 1
    t = t.replace(XID_ALT, XID_NEU)
    if freigabe:
        assert t.count(DREI_ALT) == 1
        t = t.replace(DREI_ALT, 'v_alle constant text[] := array[' + ', '.join("'%s'" % k for k in ALLE) + '];').replace('v_drei', 'v_alle')
    else:
        assert 'v_drei' not in t
        n3 = len(re.findall(r'\b3\b', t))
        assert n3 >= 10, n3
        t = re.sub(r'\b3\b', '13', t)
    for alt, neu in (('die drei Stationszeilen (diese Namen) und ihre drei Zuordnungen (diese Expeditionen)', 'die 13 Stationszeilen (diese Namen) und ihre 13 Zuordnungen (diese Expeditionen)'),
                     ('die drei Expeditionen sind eingespielt', 'die 13 Expeditionen sind eingespielt'), ('Ist-Zustand der drei:', 'Ist-Zustand der 13:'),
                     ('die drei Entwürfe sind genau', 'die 13 Entwürfe sind genau'), ('Expeditionen: %s von 13 vorhanden', 'Expeditionen: %s von 13 vorhanden')):
        t = t.replace(alt, neu)
    t = t.replace('Paket K7', 'Paket KL67').replace('K7 ', 'KL67 ').replace('(K7)', '(KL67)')
    assert 'K7' not in t and 'v_drei' not in t and 'drei' not in t.replace('dreizehn', ''), re.findall(r'.{30}(?:K7|drei).{30}', t)[:3]
    return t


STAT_EIN = vorlage_sf(P.STAT_EIN, False)
STAT_RUECK = vorlage_sf(P.STAT_RUECK, False)
# Die Vorlage der Stationen-Rücknahme erwartet "Schreibprüfung: nichts", zählt die xmin-Schreibzeilen aber nicht; hier wird die Zählung ergänzt (nur in dieser Ableitung).
_SP = "  if v_audit is distinct from '{}'::jsonb then v_f := v_f || format('Schreibprüfung: %s (erwartet nichts)', v_audit); end if;\n"
assert STAT_RUECK.count(_SP) == 1
STAT_RUECK = STAT_RUECK.replace(_SP, P.AUDIT + _SP)
FREIGABE = vorlage_sf(P.FREIGABE, True)
FREI_RUECK = vorlage_sf(P.FREI_RUECK, True)


def pakete_sf(bindung):
    """Die 8 Dateien {Dateiname: Text} für Stationen und Freigabe aus den JSON-Dateien und der Bindung (Ergebnis der Abfrage G)."""
    pruefe_bindung_sf(bindung)
    fx = '%d|%s' % tuple(bindung['fremd_expedition'])
    fa = '%d|%s' % tuple(bindung['fremd_aufgabe'])
    fs = '%d|%s' % tuple(bindung['fremd_station'])
    fse = '%d|%s' % tuple(bindung['fremd_station_expedition'])
    binds = P.kompakt([{'sig': g, 'm': bindung['funktion'][g]} for g in FUNKTIONEN_SF])
    S = {k: soll(k, bindung) for k in ALLE}
    ST = stationen()
    stj = P.kompakt([dict(x, sx_e=S[x['key']]['sx_e'], sx_f=S[x['key']]['sx_f'], sa=S[x['key']]['sa']) for x in ST])
    tab = P.kompakt([{'key': k, 'sx_e': S[k]['sx_e'], 'sx_f': S[k]['sx_f'], 'sa': S[k]['sa'], 'themen': sorted({v['thema_schluessel'] for v in lade(k)['voraussetzungen']}),
                      'st': next(x for x in ST if x['key'] == k)} for k in ALLE])
    schlank = P.kompakt([{'key': k, 'sx_e': S[k]['sx_e'], 'sx_f': S[k]['sx_f'], 'sa': S[k]['sa']} for k in ALLE])   # die Rücknahme der Freigabe braucht Stationen und Themen nicht
    out = {}
    for art, tpl, was in (('einspielen', STAT_EIN, 'Stationen einspielen (reise_station, reise_station_expedition)'), ('ruecknahme', STAT_RUECK, 'Stationen zurücknehmen')):
        for probe in (True, False):
            t = P.ersetze(tpl.replace('@@WAS@@', was), PROBE='true' if probe else 'false', ST=stj, FS=fs, FSE=fse)
            out[P.dname('expedition_kl67_stationen', art, probe) + '.sql'] = t
    for art, tpl, was, tb in (('einspielen', FREIGABE, 'Freigabe (Status entwurf -> freigegeben)', tab), ('ruecknahme', FREI_RUECK, 'Rücknahme der Freigabe (Status freigegeben -> entwurf)', schlank)):
        for probe in (True, False):
            t = P.ersetze(tpl.replace('@@WAS@@', was), PROBE='true' if probe else 'false', TAB=tb, FX=fx, FA=fa, BINDS=binds, ANGTEST=P.ANG_TEST,
                          KAUS="array['expedition_angebot', 'reise_station_expedition']")
            out[P.dname('expedition_kl67_freigabe', art, probe) + '.sql'] = t
    return out


def pruefe_sf(out):
    """Formale Regeln wie pruefe(): 8 Dateien, je eine do-Anweisung, unter 19000 Byte, UTF-8, nur LF, kein BEGIN/COMMIT, Probe = Einspielen bis auf v_probe, Start in frischer Transaktion."""
    assert len(out) == 8, len(out)
    for n, t in out.items():
        b = t.encode('utf-8')
        assert len(b) < LIMIT, (n, len(b))
        assert '\r' not in t and t.endswith('\n') and not t.endswith('\n\n') and b.decode('utf-8') == t, n
        assert t.count('\ndo $kx$') == 1 and t.rstrip().endswith('end $kx$;'), n
        assert not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I), n
        assert not re.search(r'\b(drop\s+(table|function|trigger|schema)|truncate)\b', t, re.I), n
        assert 'PROBELAUF bestanden' in t and 'zurückgerollt' in t and 'K7' not in t and '@@' not in t, n
        assert t.count('pg_current_xact_id_if_assigned() is not null') == 1 and t.index('pg_current_xact_id_if_assigned()') < t.index('pg_current_xact_id()::xid'), n
        assert t.count('lock table') == 1 and t.index('pg_current_xact_id_if_assigned()') < t.index('lock table'), n
    for n, t in out.items():
        if n.endswith('_probe.sql'):
            m = n.replace('_ruecknahme_probe.sql', '_ruecknahme.sql') if n.endswith('_ruecknahme_probe.sql') else n.replace('_probe.sql', '_einspielen.sql')
            assert m in out and t.count('v_probe boolean := true;') == 1, (n, m)
            assert t.replace('v_probe boolean := true;', 'v_probe boolean := false;') == out[m], (n, m)
        else:
            assert t.count('v_probe boolean := false;') == 1 and 'v_probe boolean := true' not in t, n


def main():
    a = sys.argv[1:]
    pruefen = '--pruefen' in a
    if '--abfragen' in a:
        sql = abfragen_sql()
        if pruefen:
            assert ABFRAGEN_PFAD.exists() and ABFRAGEN_PFAD.read_text(encoding='utf-8') == sql, 'Abfrage-Datei weicht vom Erzeuger ab'
            print('Abfrage-Datei auf dem Stand'); return 0
        ABFRAGEN_PFAD.write_text(sql, encoding='utf-8', newline='\n'); print(ABFRAGEN_PFAD); return 0
    if '--stationen' in a:
        out = pakete_sf(lade_bindung_sf(a[a.index('--bindung-stationen') + 1] if '--bindung-stationen' in a else None))
        pruefe_sf(out)
        if pruefen:
            for n, t in out.items():
                p = AUS / n
                assert p.exists() and p.read_text(encoding='utf-8') == t, f'{n}: Datei weicht vom Erzeuger ab'
            print(f'{len(out)} Pakete (Stationen, Freigabe) auf dem Stand'); return 0
        for n, t in out.items():
            (AUS / n).write_text(t, encoding='utf-8', newline='\n')
            print(f'{n}  {len(t.encode("utf-8"))} Byte  md5 {P.md5(t)}')
        return 0
    if '--pakete' not in a:
        print(__doc__); return 2
    out = pakete(lade_bindung(a[a.index('--bindung') + 1] if '--bindung' in a else None))
    pruefe(out)
    if pruefen:
        for n, t in out.items():
            p = AUS / n
            assert p.exists() and p.read_text(encoding='utf-8') == t, f'{n}: Datei weicht vom Erzeuger ab'
        print(f'{len(out)} Pakete auf dem Stand'); return 0
    for n, t in out.items():
        (AUS / n).write_text(t, encoding='utf-8', newline='\n')
        print(f'{n}  {len(t.encode("utf-8"))} Byte  md5 {P.md5(t)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
