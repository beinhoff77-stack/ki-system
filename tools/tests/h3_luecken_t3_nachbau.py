#!/usr/bin/env python3
"""Nachbau für die Tests der H3-Lücken-Pakete Tranche 3/4 (lokales PostgreSQL 16, Schema schule). Schema und Auslöser wie Tranche 1 (h3_luecken_t1_nachbau.py, Auslöser-md5 = Datenbank).
ECHT (am 17.12.2026 per SELECT gelesen, tools/h3_nachweis/t3_stand.json): Inhalt und Kopfspalten der Ziel-Einheiten, Städte, Kann-Sätze; die Funktionstexte antwort_bewerten, fehlbild_finden,
fehlbild_probeantwort (tools/tests/h3_t3_live, md5 von pg_get_functiondef = Datenbank), aufgabe_zaehlt, wd_regel, karte_ziel, karte_typen_noetig, karte_schwer_noetig (tools/tests/h3_t2_live2, md5 = Datenbank),
aufgabe_schwer_zaehlt (aus dem Schema der Tranche 1; md5 von pg_get_functiondef = Datenbank, im Test geprüft). GEKÜRZT: thema, block, reise_land (nur die Spalten des Nachbaus). SYNTHETISCH: übrige Aufgaben, Kinderdaten, Fremd-Einheit.
NICHT nachgebaut: bed_bewerten (nur Antworttyp bedingung, kommt in den neuen Aufgaben nicht vor).
Alle gebauten Einheiten liegen in EINER Vorlage-Datenbank. Aufruf: python3 -I tools/tests/h3_luecken_t3_nachbau.py [Einheit ...] > nachbau_t3.sql"""
import hashlib, json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t3 as G  # noqa: E402
import h3_luecken_t1_nachbau as N1  # noqa: E402
lit = N1.lit
ECHT = [('h3_t3_live', 'antwort_bewerten'), ('h3_t3_live', 'fehlbild_finden'), ('h3_t3_live', 'fehlbild_probeantwort'), ('h3_t2_live2', 'aufgabe_zaehlt'), ('h3_t2_live2', 'wd_regel'),
        ('h3_t2_live2', 'karte_ziel'), ('h3_t2_live2', 'karte_typen_noetig'), ('h3_t2_live2', 'karte_schwer_noetig')]


def echt_sql():
    o = []
    for verz, name in ECHT:
        t = (W / 'tools/tests' / verz / (name + '.sql')).read_text(encoding='utf-8')
        soll = G.DB['gemeinsam']['funktionen_md5_def'][name]
        assert [hashlib.md5(t.encode()).hexdigest(), len(t)] == soll, (name, 'Text nicht wie in der Datenbank')
        o.append(t.rstrip('\n') + ';')
    return '\n'.join(o)


def daten_sql(keys):
    o = []
    o.append("insert into schule.thema values (5, 'Mathematik', 'gleichungen.bruch', 'Bruchgleichungen', null, '{}', 'ungeprueft', 90);")
    o.append("insert into schule.block values (60, 'Mathematik', 'x', 'Bruchgleichungen', 8);")
    for key in keys:
        G.use(key); d = G.DB[key]; e = d['einheit']; l = d['land']; t = d['thema']; b = d['block']
        o.append(f"insert into schule.thema values ({t['id']}, {lit(t['fach'])}, {lit(t['schluessel'])}, {lit(t['unterthema'])}, {lit(t['kurz'])}, {lit(json.dumps(t['klasse_fest']))}::jsonb, {lit(t['pruefstatus'])}, {t['reihenfolge']});")
        o.append(f"insert into schule.block values ({b['id']}, {lit(b['fach'])}, {lit(b['schluessel'])}, {lit(b['titel'])}, {b['ziel_klasse'] if b['ziel_klasse'] is not None else 'null'});")
        o.append(f"insert into schule.einheit values ({e['id']}, {e['thema_id']}, {e['block_id']}, {e['version']}, {lit(e['status'])}, {e['schema_version']}, {lit(json.dumps(G.P['inhalt_alt'], ensure_ascii=False))}::jsonb, {lit(e['erstellt_von'])}, {lit(e['geprueft_von'])}, {lit(e['geprueft_am'])}, {lit(e['freigegeben_von'])}, {lit(e['freigegeben_am'])}, {lit(e['angelegt_am'])});")
        o.append(f"insert into schule.reise_land values ({l['id']}, {lit(l['art'])}, {lit(l['iso'])}, {lit(l['name'])}, {l['kontinent_id']}, {l['thema_id']}, {lit(l['flug_schluessel'])}, {l['reihenfolge']});")
        for k, (i, n, br, la, lz, g, gn, kv) in enumerate(d['staedte']):
            o.append(f"insert into schule.reise_stadt (id, art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag) overriding system value values ({i}, 'etappe', {l['id']}, {e['thema_id']}, {e['id']}, {lit(lz)}, {lit(n)}, {br}, {la}, {g}, {lit(gn)}, {k + 1}, {('array[' + ', '.join(lit(x) for x in kv) + ']::text[]') if kv else 'null'});")
        for lz, kt in d['kann'].items():
            o.append(f"insert into schule.etappe_text values ({e['thema_id']}, {lit(lz)}, {lit(kt)}, now());")
        for i, et in enumerate(G.P['inhalt_alt']['etappen']):
            lz = et['lernziel']
            for k in range(3):
                o.append(f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, loesungsweg, reihenfolge, pool, typ) values ({e['id']}, {e['thema_id']}, {lit(lz)}, 'uebung', {k + 1}, {lit(lz)}, 'zahl', '{{\"text\": \"synthetisch {i}.{k}\"}}', '{{\"wert\": {i + k}}}', 'syn', {800 + i * 10 + k}, 'uebung', 'direkt');")
            o.append(f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, loesungsweg, reihenfolge, pool) values ({e['id']}, {e['thema_id']}, {lit(lz)}, 'blocktest', 2, {lit(lz)}, 'zahl', '{{\"text\": \"synthetisch Test {i}\"}}', '{{\"wert\": {i}}}', 'syn', {100 + i}, 'test');")
        o.append(f"insert into schule.karte_stand select 3, {e['id']}, x->>'lernziel', 2, 5, 1, o < 3 from schule.einheit, jsonb_array_elements(inhalt->'etappen') with ordinality q(x, o) where id = {e['id']} and o < 5;")
        o.append(f"insert into schule.lernziel_stand select 3, {e['id']}, x->>'lernziel', true, 'offen' from schule.einheit, jsonb_array_elements(inhalt->'etappen') x where id = {e['id']};")
        o.append(f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 3, id, true, now() from schule.aufgabe where einheit_id = {e['id']} and variante_gruppe = (select inhalt->'etappen'->0->>'lernziel' from schule.einheit where id = {e['id']}) limit 2;")
        o.append(f"insert into schule.route (lernender_id, block_id, position, art, status) values (3, {e['block_id']}, 1, 'normal', 'offen');")
    o.append("select setval(pg_get_serial_sequence('schule.reise_stadt', 'id'), 20000);")
    o.append("insert into schule.einheit values (20, 5, 60, 1, 'freigegeben', 1, '{\"etappen\": [{\"lernziel\": \"klammer\"}]}', 'syn', 'syn', now(), 'syn', now(), now());")
    for k in range(5):
        o.append(f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (20, 5, 'klammer', 'uebung', 1, 'klammer', 'zahl', '{{\"text\": \"fremd {k}\"}}', '{{\"wert\": {k}}}', {k}, 'uebung');")
    o.append("insert into schule.aufgabe_regel select id, 'rr.kuerzen', now() from schule.aufgabe where einheit_id = 20 limit 2;")
    o.append("insert into schule.aufgabe_fehlbild select id, 1, 'zahl', null, '1', 'b', 'fb.syn', 'rr.kuerzen', now() from schule.aufgabe where einheit_id = 20 limit 3;")
    o.append("insert into schule.lernender values (1, 'Kind 1', 5, 'gym_by', false), (2, 'Kind 2', 8, 'gym_by', false), (3, 'Test', 7, 'gym_by', true);")
    o.append("insert into schule.karte_stand values (2, 20, 'klammer', 3, 9, 0, true);")
    # Rolle ohne Superuser-Rechte, nicht Eigentümerin: so laufen die Pakete im Test „als Nicht-Superuser“
    o.append("do $$ begin if not exists (select 1 from pg_roles where rolname = 'h3_app') then create role h3_app login nosuperuser nocreatedb nocreaterole; end if; end $$;")
    o.append("grant usage on schema schule to h3_app; grant select, insert, update, delete on all tables in schema schule to h3_app; grant usage on all sequences in schema schule to h3_app; grant execute on all functions in schema schule to h3_app;")
    return '\n'.join(o)


if __name__ == '__main__':
    keys = [a for a in sys.argv[1:] if a in G.CFG] or list(G.FERTIG)
    print(N1.DDL); print('drop function schule.aufgabe_zaehlt(schule.aufgabe) cascade; drop function schule.wd_regel(text, integer) cascade;'); print(echt_sql())
    print(daten_sql(keys))
