#!/usr/bin/env python3
"""H3-Luecken Tranche 3/4: knapper Soll-/Ist-Abgleich nach jedem Einspiel-Schritt.
Schreibt tools/tests/aus/h3_luecken_t3_abgleich_abfragen.sql (EINE reine SELECT-Abfrage, je Einheit eine Zeile, keine Kinderdaten ausser Anzahlen) und rechnet das SOLL je Einheit fuer die drei Staende
  vor  = vor allen Paketen,   u = nach Paket U der Einheit,   s = nach Paket S der Einheit
aus den Bindungswerten der Pakete (tools/h3_luecken_t3.py). Das SOLL steht im Manifest (inhalte/plan/h3-luecken-t3-manifest.md) und als JSON in inhalte/plan/h3-luecken-t3-abgleich-soll.json.
Aufruf: python3 -I tools/h3_nachweis/abgleich_t3.py [--pruefen]      Test gegen den Nachbau: tools/tests/h3_luecken_t3_abgleich_test.py"""
import json
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t3 as G  # noqa: E402

SQL = W / 'tools/tests/aus/h3_luecken_t3_abgleich_abfragen.sql'
SOLL = W / 'inhalte/plan/h3-luecken-t3-abgleich-soll.json'
# Flugtest-Fragen heute je Einheit (SELECT 17.12.2026 an der Datenbank, Regel wie test_starten_intern mit verstehen_test_an = 1): eine je Etappe
FLUG_VOR = {'25': 8, '60': 7, '85': 8, '307': 5, '17': 11, '33': 11}
SPALTEN = ['einheit_id', 'status', 'version', 'inhalt_md5', 'etappen', 'pflicht', 'kuer', 'neu_aufgaben', 'neu_sichtbar', 'neu_regel', 'neu_fehlbild', 'neu_nicht_schwer', 'neu_kann', 'staedte', 'neu_test_sichtbar',
           'flugtest_fragen', 'versuche_neu', 'staende_neu', 'laufende_tests', 'neu_abweichend']


def cfg():
    o = []
    for k in G.FERTIG:
        G.use(k); P = G.P
        o.append(f"({P['eid']}::bigint, {P['th']}::bigint, {P['land']}::bigint, array[{', '.join(repr(x) for x in P['lz'])}]::text[])")
    return ',\n  '.join(o)


def sql():
    return f"""-- H3-T3/4: Soll-/Ist-Abgleich nach jedem Einspiel-Schritt - reine SELECT-Abfrage, nichts wird geschrieben, keine Namen, keine Lerndaten (nur Anzahlen).
-- Erzeugt von tools/h3_nachweis/abgleich_t3.py. Je Einheit eine Zeile; das SOLL je Stand (vor / nach U / nach S) steht in inhalte/plan/h3-luecken-t3-manifest.md und h3-luecken-t3-abgleich-soll.json.
-- neu_* zaehlt nur die Aufgaben der neuen Etappen der Einheit, erfasst wie in Paket und Sicherung ueber variante_gruppe ODER teilfaehigkeit (Auflage 2243 A3);
-- neu_abweichend zaehlt davon die Zeilen, bei denen variante_gruppe und teilfaehigkeit verschieden sind (Soll immer 0). flugtest_fragen = Zahl der Fragen eines ersten Flugtests nach der Regel von test_starten_intern (Schalter verstehen_test_an an).
-- versuche_neu, staende_neu, laufende_tests muessen vor Paket S 0 sein (sonst bricht Paket S ab); nach Paket S entstehen staende_neu durch das Lesen der Kinder von selbst.
with cfg(einheit_id, thema_id, land_id, lz) as (values {cfg()}),
neu as (select c.einheit_id, a.id, a.pool, a.freigegeben, a.variante_gruppe is distinct from a.teilfaehigkeit as abw from cfg c join schule.aufgabe a on a.einheit_id = c.einheit_id and (a.variante_gruppe = any(c.lz) or a.teilfaehigkeit = any(c.lz))),
ft as (select a.einheit_id, a.id, k.ersetzt_test is not null ist_v, k.aufgabe_id is not null ist_neu, bool_or(k.ersetzt_test is not null) over (partition by a.einheit_id, a.variante_gruppe) ev,
              row_number() over (partition by a.einheit_id, a.variante_gruppe, k.ersetzt_test is not null order by a.reihenfolge, a.id) rn
         from schule.aufgabe a left join schule.aufgabe_vtest k on k.aufgabe_id = a.id where a.einheit_id in (select einheit_id from cfg) and a.pool = 'test' and a.freigegeben)
select c.einheit_id, e.status, e.version, md5(e.inhalt::text) as inhalt_md5,
  jsonb_array_length(e.inhalt->'etappen') as etappen,
  jsonb_array_length(coalesce(e.inhalt#>'{{bewertung,lernziele_pflicht}}', '[]')) as pflicht,
  jsonb_array_length(coalesce(e.inhalt#>'{{bewertung,lernziele_vertiefung}}', '[]')) as kuer,
  (select count(*) from neu n where n.einheit_id = c.einheit_id) as neu_aufgaben,
  (select count(*) from neu n where n.einheit_id = c.einheit_id and n.freigegeben) as neu_sichtbar,
  (select count(*) from neu n join schule.aufgabe_regel r on r.aufgabe_id = n.id where n.einheit_id = c.einheit_id) as neu_regel,
  (select count(*) from neu n join schule.aufgabe_fehlbild f on f.aufgabe_id = n.id where n.einheit_id = c.einheit_id) as neu_fehlbild,
  (select count(*) from neu n join schule.aufgabe_nicht_schwer s on s.aufgabe_id = n.id where n.einheit_id = c.einheit_id) as neu_nicht_schwer,
  (select count(*) from schule.etappe_text t where t.thema_id = c.thema_id and t.lernziel = any(c.lz)) as neu_kann,
  (select count(*) from schule.reise_stadt s where s.land_id = c.land_id and s.art = 'etappe') as staedte,
  (select count(*) from neu n where n.einheit_id = c.einheit_id and n.pool = 'test' and n.freigegeben) as neu_test_sichtbar,
  (select count(*) from ft where ft.einheit_id = c.einheit_id and case when ft.ev then ft.ist_v and ft.rn = 1 else not ft.ist_neu end) as flugtest_fragen,
  (select count(*) from neu n join schule.versuch v on v.aufgabe_id = n.id where n.einheit_id = c.einheit_id) as versuche_neu,
  (select count(*) from schule.lernziel_stand l where l.einheit_id = c.einheit_id and l.lernziel = any(c.lz)) + (select count(*) from schule.karte_stand k where k.einheit_id = c.einheit_id and k.lernziel = any(c.lz)) as staende_neu,
  (select count(*) from schule.testsitzung t where t.einheit_id = c.einheit_id and t.status = 'laeuft') as laufende_tests,
  (select count(*) from neu n where n.einheit_id = c.einheit_id and n.abw) as neu_abweichend
from cfg c join schule.einheit e on e.id = c.einheit_id order by c.einheit_id;
"""


def soll():
    o = {}
    for k in G.FERTIG:
        G.use(k); P = G.P; n = len(P['rows']); nfb = len(P['fb'])
        b0, b1 = P['inhalt_alt']['bewertung'], P['inhalt_neu']['bewertung']; e0, e1 = len(P['inhalt_alt']['etappen']), len(P['inhalt_neu']['etappen'])
        nt = sum(1 for r in P['rows'] if r['p'] == 'test'); st0 = len(G.DB[k]['staedte'])
        fest = {'einheit_id': P['eid'], 'status': 'freigegeben', 'version': 1, 'versuche_neu': 0, 'staende_neu': 0, 'laufende_tests': 0, 'neu_abweichend': 0}
        vor = {**fest, 'inhalt_md5': P['m_alt'], 'etappen': e0, 'pflicht': len(b0.get('lernziele_pflicht') or []), 'kuer': len(b0.get('lernziele_vertiefung') or []), 'neu_aufgaben': 0, 'neu_sichtbar': 0, 'neu_regel': 0,
               'neu_fehlbild': 0, 'neu_nicht_schwer': 0, 'neu_kann': 0, 'staedte': st0, 'neu_test_sichtbar': 0, 'flugtest_fragen': FLUG_VOR[k]}
        u = {**vor, 'neu_aufgaben': n, 'neu_regel': n, 'neu_fehlbild': nfb}
        s = {**u, 'inhalt_md5': P['m_neu'], 'etappen': e1, 'pflicht': len(b1.get('lernziele_pflicht') or []), 'kuer': len(b1.get('lernziele_vertiefung') or []), 'neu_sichtbar': n, 'neu_nicht_schwer': len(P['ns']),
             'neu_kann': len(P['lz']), 'staedte': st0 + len(P['lz']), 'neu_test_sichtbar': nt, 'flugtest_fragen': FLUG_VOR[k] + nt}
        o[k] = {'vor': vor, 'u': u, 's': s}
    return o


if __name__ == '__main__':
    t, j = sql(), json.dumps({'_hinweis': 'SOLL des Abgleichs je Einheit und Stand (vor / u = nach Paket U / s = nach Paket S); Spalten wie tools/tests/aus/h3_luecken_t3_abgleich_abfragen.sql. '
                                          'Nach Paket S waechst staende_neu von selbst (Lesen der Kinder); alle uebrigen Werte muessen genau stimmen.', 'spalten': SPALTEN, 'soll': soll()}, ensure_ascii=False, indent=1) + '\n'
    if '--pruefen' in sys.argv:
        ok = SQL.read_text(encoding='utf-8') == t and SOLL.read_text(encoding='utf-8') == j
        print('Abgleich-Dateien deckungsgleich' if ok else 'ABWEICHUNG'); sys.exit(0 if ok else 1)
    SQL.write_text(t, encoding='utf-8'); SOLL.write_text(j, encoding='utf-8'); print('geschrieben:', SQL.relative_to(W), SOLL.relative_to(W))
