#!/usr/bin/env python3
"""H3-T3/4, Auflage 2243 B (U1): VOLLSTAENDIGE Rohdaten-Sicherung je Einheit als reine SELECT-Abfrage.
Je der sechs Einheiten werden ALLE Rohzeilen gesichert, die Paket U, Paket S oder ihre Ruecknahmen beruehren koennten:
  Inhalt:      einheit (Zeile), aufgabe (alle Aufgaben der Einheit, alt und neu), aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest, aufgabe_nicht_schwer (zu diesen Aufgaben),
               etappe_text (Thema), reise_stadt (Reise-Land), reise_land, block_thema (Block der Einheit)
  Kinderdaten: alle Tabellen der 34 Fingerabdruck-Tabellen der Pakete mit Bezug auf die Einheit oder ihre Aufgaben (einheit_id, aufgabe_id, np_aufgabe_id, neue_aufgabe_id,
               Sterne-Bezug aufgabe:/sitzung:/block:), dazu route des Blocks und zusatz_geschafft des Themas.
Je (Einheit, Tabelle) eine Zeile: anzahl, md5 (ueber die jsonb-Texte der Zeilen, sortiert, mit Zeilenumbruch verbunden) und zeilen (jsonb-Liste, gleiche Reihenfolge).
Erzeugt:
  tools/tests/aus/h3_luecken_t3_sicherung_roh_abfrage.sql   mit zeilen  -> Ergebnis PRIVAT ablegen (enthaelt Kinderdaten), NIE ins Repository
  tools/tests/aus/h3_luecken_t3_sicherung_roh_pruefen.sql   nur anzahl + md5 (keine Zeilen) -> fuer den Vergleich mit tools/h3_nachweis/sicherung_roh_vergleich.py
Aufruf: python3 -I tools/h3_nachweis/sicherung_roh_t3.py [--pruefen]"""
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t3 as G  # noqa: E402

AUS = W / 'tools/tests/aus'
ROH, PRUEF = AUS / 'h3_luecken_t3_sicherung_roh_abfrage.sql', AUS / 'h3_luecken_t3_sicherung_roh_pruefen.sql'

# (Tabelle, Bedingung; c = Einheit (cfg), x = Zeile, a = Aufgaben-Kennungen der Einheit)
TEILE = [
    ('einheit', 'x.id = c.einheit_id'),
    ('aufgabe', 'x.einheit_id = c.einheit_id'),
    ('aufgabe_regel', 'x.aufgabe_id = any(c.a)'),
    ('aufgabe_fehlbild', 'x.aufgabe_id = any(c.a)'),
    ('aufgabe_vtest', 'x.aufgabe_id = any(c.a) or x.ersetzt_test = any(c.a)'),
    ('aufgabe_nicht_schwer', 'x.aufgabe_id = any(c.a)'),
    ('etappe_text', 'x.thema_id = c.thema_id'),
    ('reise_stadt', 'x.land_id = c.land_id or x.einheit_id = c.einheit_id or x.thema_id = c.thema_id'),
    ('reise_land', 'x.id = c.land_id'),
    ('block_thema', 'x.block_id = c.block_id'),
    # Kinderdaten (nur in der Abfrage mit zeilen als Rohdaten; im Repository steht nur die Abfrage)
    ('karte_stand', 'x.einheit_id = c.einheit_id'),
    ('lernziel_stand', 'x.einheit_id = c.einheit_id'),
    ('versuch', 'x.aufgabe_id = any(c.a)'),
    ('testsitzung', "x.einheit_id = c.einheit_id or cardinality(c.a) > 0 and x.aufgaben::text ~ ('\\m(' || array_to_string(c.a, '|') || ')\\M')"),
    ('misch_ausgabe', 'x.einheit_id = c.einheit_id or x.aufgabe_id = any(c.a)'),
    ('abgelegt', 'x.einheit_id = c.einheit_id'),
    ('besprochen', 'x.einheit_id = c.einheit_id'),
    ('cockpit_besprechung_etappe', 'x.einheit_id = c.einheit_id or x.neue_aufgabe_id = any(c.a)'),
    ('cockpit_np_ausgabe', 'x.einheit_id = c.einheit_id or x.aufgabe_id = any(c.a)'),
    ('cockpit_np_erstwert', 'x.aufgabe_id = any(c.a)'),
    ('flug_erstabschluss', 'x.einheit_id = c.einheit_id'),
    ('rueckmeldung', 'x.einheit_id = c.einheit_id or x.aufgabe_id = any(c.a)'),
    ('wdh_runde_etappe', 'x.einheit_id = c.einheit_id or x.np_aufgabe_id = any(c.a)'),
    ('wdh_staffel_sicherung', 'x.einheit_id = c.einheit_id'),
    ('wiederholung', 'x.aufgabe_id = any(c.a)'),
    ('sterne', "x.bezug in (select 'aufgabe:' || u from unnest(c.a) u) or x.bezug in (select 'sitzung:' || t.id from schule.testsitzung t where t.einheit_id = c.einheit_id) or x.bezug = 'block:' || c.block_id"),
    ('route', 'x.block_id = c.block_id'),
    ('zusatz_geschafft', 'x.thema_id = c.thema_id or x.einheit_id = c.einheit_id'),
]


def cfg():
    o = []
    for k in G.FERTIG:
        G.use(k); d = G.DB[k]
        o.append(f"({G.P['eid']}::bigint, {G.P['th']}::bigint, {G.P['land']}::bigint, {d['block']['id']}::bigint)")
    return ',\n    '.join(o)


def sql(mit_zeilen):
    teile = '\n  union all '.join(f"select c.einheit_id, '{t}'::text tabelle, to_jsonb(x) j from c join schule.{t} x on ({b})" for t, b in TEILE)
    kopf = ("-- H3-T3/4: VOLLSTAENDIGE Rohdaten-Sicherung der sechs Einheiten (Auflage 2243 B/U1) - reine SELECT-Abfrage, nichts wird geschrieben.\n"
            "-- Erzeugt von tools/h3_nachweis/sicherung_roh_t3.py. Je (Einheit, Tabelle) eine Zeile: anzahl, md5 = md5 der mit Zeilenumbruch verbundenen jsonb-Texte (sortiert)"
            + (", zeilen = alle Rohzeilen (jsonb, gleiche Reihenfolge).\n"
               "-- ENTHAELT KINDERDATEN (Karten, Zielstaende, Versuche, Testsitzungen, Sterne, Route): Ergebnis PRIVAT ablegen, NIE ins Repository. Vor Paket U und erneut vor Paket S ausfuehren.\n"
               "-- Ruecklesen: python3 -I tools/h3_nachweis/sicherung_roh_vergleich.py <gespeicherte Datei> [<Ergebnis von h3_luecken_t3_sicherung_roh_pruefen.sql>]\n"
               if mit_zeilen else ".\n-- Nur Anzahl und md5 je Tabelle (keine Zeilen): Gegenstueck zu h3_luecken_t3_sicherung_roh_abfrage.sql fuer den Vergleich mit einer gespeicherten Sicherung.\n")
            + "-- Tabellen: " + ', '.join(t for t, _ in TEILE) + "\n")
    return (kopf + "with cfg(einheit_id, thema_id, land_id, block_id) as (values\n    " + cfg() + "),\n"
            "c as (select g.*, array(select a.id from schule.aufgabe a where a.einheit_id = g.einheit_id order by a.id) a from cfg g),\n"
            "t as (" + teile + "),\n"
            "n(tabelle, nr) as (values " + ', '.join(f"('{t}', {i})" for i, (t, _) in enumerate(TEILE, 1)) + ")\n"
            "select c.einheit_id, n.tabelle, count(t.j) anzahl, md5(coalesce(string_agg(t.j::text, E'\\n' order by t.j::text collate \"C\"), '')) md5"
            + (", coalesce(jsonb_agg(t.j order by t.j::text collate \"C\") filter (where t.j is not null), '[]'::jsonb) zeilen" if mit_zeilen else '') + "\n"
            "  from c cross join n left join t on t.einheit_id = c.einheit_id and t.tabelle = n.tabelle\n"
            " group by c.einheit_id, n.tabelle, n.nr order by c.einheit_id, n.nr;\n")


if __name__ == '__main__':
    rc = 0
    for f, t in ((ROH, sql(True)), (PRUEF, sql(False))):
        if '--pruefen' in sys.argv:
            ok = f.exists() and f.read_text(encoding='utf-8') == t; rc |= not ok; print(f.name, 'OK' if ok else 'ABWEICHUNG')
        else:
            f.write_text(t, encoding='utf-8'); print(f.name, len(t.encode()))
    sys.exit(rc)
