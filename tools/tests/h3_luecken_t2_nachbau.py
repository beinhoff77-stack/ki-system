#!/usr/bin/env python3
"""Nachbau für die Tests der H3-Lücken-Pakete Tranche 2 (lokales PostgreSQL 16, Schema schule). Schema, Auslöser, Funktionen: wie Tranche 1 (h3_luecken_t1_nachbau.py).
ECHT (am 14.12.2026 per SELECT aus der Datenbank gelesen, tools/h3_nachweis/t2_stand.json): Einheiten 67 und 19 (inhalt, Spalten), Themen 26 und 35, Blöcke 54 und 70, Reise-Länder 15 und 44,
deren Städte, Kann-Sätze und die drei Reserve-Städte von Kuba. SYNTHETISCH (nur Größenordnung/Struktur): übrige Aufgaben, Kinderdaten, Fremd-Einheit.
Beide Teile (er: Einheit 67, st: Einheit 19) liegen in EINER Vorlage-Datenbank. Aufruf: python3 -I tools/tests/h3_luecken_t2_nachbau.py > nachbau_t2.sql"""
import json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t2 as G  # noqa: E402
import h3_luecken_t1_nachbau as N1  # noqa: E402
lit = N1.lit


def daten_sql():
    o = []
    th = [DT for DT in (G.DB['er']['thema'], G.DB['st']['thema'])]
    o.append('insert into schule.thema values ' + ', '.join(f"({t['id']}, {lit(t['fach'])}, {lit(t['schluessel'])}, {lit(t['unterthema'])}, {lit(t['kurz'])}, {lit(json.dumps(t['klasse_fest']))}::jsonb, {lit(t['pruefstatus'])}, {t['reihenfolge']})" for t in th)
             + ", (5, 'Mathematik', 'gleichungen.bruch', 'Bruchgleichungen', null, '{}', 'ungeprueft', 90);")
    o.append('insert into schule.block values ' + ', '.join(f"({b['id']}, {lit(b['fach'])}, {lit(b['schluessel'])}, {lit(b['titel'])}, {b['ziel_klasse']})" for b in (G.DB['er']['block'], G.DB['st']['block'])) + ", (60, 'Mathematik', 'x', 'Bruchgleichungen', 8);")
    for key in ('er', 'st'):
        G.use(key); d = G.DB[key]; e = d['einheit']; l = d['land']
        o.append(f"insert into schule.einheit values ({e['id']}, {e['thema_id']}, {e['block_id']}, {e['version']}, {lit(e['status'])}, {e['schema_version']}, {lit(json.dumps(G.P['inhalt_alt'], ensure_ascii=False))}::jsonb, {lit(e['erstellt_von'])}, {lit(e['geprueft_von'])}, {lit(e['geprueft_am'])}, {lit(e['freigegeben_von'])}, {lit(e['freigegeben_am'])}, {lit(e['angelegt_am'])});")
        o.append(f"insert into schule.reise_land values ({l['id']}, {lit(l['art'])}, {lit(l['iso'])}, {lit(l['name'])}, {l['kontinent_id']}, {l['thema_id']}, {lit(l['flug_schluessel'])}, {l['reihenfolge']});")
        for k, (i, n, b, la, lz, g, gn, kv) in enumerate(d['staedte']):
            o.append(f"insert into schule.reise_stadt (id, art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag) overriding system value values ({i}, 'etappe', {l['id']}, {e['thema_id']}, {e['id']}, {lit(lz)}, {lit(n)}, {b}, {la}, {g}, {lit(gn)}, {k + 1}, {('array[' + ', '.join(lit(x) for x in kv) + ']::text[]') if kv else 'null'});")
        for i, n, b, la, g, gn, r in d.get('reserve') or []:
            o.append(f"insert into schule.reise_stadt (id, art, land_id, name, breite, laenge, geonames_id, geonames_name, reihenfolge) overriding system value values ({i}, 'reserve', {l['id']}, {lit(n)}, {b}, {la}, {g}, {lit(gn)}, {r});")
        for lz, kt in d['kann'].items():
            o.append(f"insert into schule.etappe_text values ({e['thema_id']}, {lit(lz)}, {lit(kt)}, now());")
    o.append("select setval(pg_get_serial_sequence('schule.reise_stadt', 'id'), 900);")
    for key in ('er', 'st'):
        G.use(key); e = G.DB[key]['einheit']
        for i, et in enumerate(G.P['inhalt_alt']['etappen']):
            lz = et['lernziel']
            for k in range(3):
                o.append(f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, loesungsweg, reihenfolge, pool, typ) values ({e['id']}, {e['thema_id']}, {lit(lz)}, 'uebung', {k + 1}, {lit(lz)}, 'zahl', '{{\"text\": \"synthetisch {i}.{k}\"}}', '{{\"wert\": {i + k}}}', 'syn', {800 + i * 10 + k}, 'uebung', 'direkt');")
    o.append("insert into schule.einheit values (20, 5, 60, 1, 'freigegeben', 1, '{\"etappen\": [{\"lernziel\": \"verhaeltnis\"}]}', 'syn', 'syn', now(), 'syn', now(), now());")
    for k in range(5):
        o.append(f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (20, 5, 'verhaeltnis', 'uebung', 1, 'verhaeltnis', 'zahl', '{{\"text\": \"fremd {k}\"}}', '{{\"wert\": {k}}}', {k}, 'uebung');")
    o.append("insert into schule.aufgabe_regel select id, 'rr.kuerzen', now() from schule.aufgabe where einheit_id = 20 limit 2;")
    o.append("insert into schule.aufgabe_fehlbild select id, 1, 'zahl', null, '1', 'b', 'fb.syn', 'rr.kuerzen', now() from schule.aufgabe where einheit_id = 20 limit 3;")
    o.append("insert into schule.lernender values (1, 'Kind 1', 5, 'gym_by', false), (2, 'Kind 2', 8, 'gym_by', false), (3, 'Test', 7, 'gym_by', true);")
    for eid in (67, 19):
        o.append(f"insert into schule.karte_stand select 3, {eid}, e->>'lernziel', 2, 5, 1, o < 3 from schule.einheit, jsonb_array_elements(inhalt->'etappen') with ordinality q(e, o) where id = {eid} and o < 5;")
        o.append(f"insert into schule.lernziel_stand select 3, {eid}, e->>'lernziel', true, 'offen' from schule.einheit, jsonb_array_elements(inhalt->'etappen') e where id = {eid};")
        o.append(f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 3, id, true, now() from schule.aufgabe where einheit_id = {eid} and variante_gruppe = (select inhalt->'etappen'->0->>'lernziel' from schule.einheit where id = {eid}) limit 2;")
    o.append("insert into schule.karte_stand values (2, 20, 'verhaeltnis', 3, 9, 0, true);")
    o.append("insert into schule.route (lernender_id, block_id, position, art, status) values (1, 54, 1, 'normal', 'offen'), (2, 70, 1, 'normal', 'offen'), (3, 54, 1, 'normal', 'offen');")
    return '\n'.join(o)


if __name__ == '__main__':
    print(N1.DDL); print(N1.AW); print(N1.FB_FUNKTIONEN); print(daten_sql())
