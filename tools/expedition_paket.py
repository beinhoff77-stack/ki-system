#!/usr/bin/env python3
"""Einspiel-Pakete für die drei Klasse-7-Expeditionen (7-spielplatz, 7-preisentwicklung, 7-pflasterplatz).

Aufruf:  python3 -I -B tools/expedition_paket.py --pakete [--real DATEI] [--pruefen]     (ohne --pruefen: Dateien nach tools/tests/aus/ schreiben)
         python3 -I -B tools/expedition_paket.py --real-sql [--pruefen]      (schreibt tools/expedition_real_lesen.sql: der EINE SELECT, der die echten Werte liefert)
Neu erzeugen nach einer Änderung der gebundenen Funktionen (z. B. Staffelung): 1. tools/expedition_real_lesen.sql auf der echten Datenbank ausführen (nur SELECT),
2. Spalte "real" unverändert als tools/expedition_real.json speichern, 3. python3 -I -B tools/expedition_paket.py --pakete. Die Werte stehen nur in dieser Datei, nicht im Code.
Je Expedition vier Dateien (probe, einspielen, ruecknahme_probe, ruecknahme), dazu für alle drei zusammen ein Stationen-Satz (expedition_k7_stationen_*) und ein Freigabe-Satz (expedition_k7_freigabe_*):
  - Einspielen legt die Expedition mit Status 'entwurf' an (schule.expedition_importieren): Nur Testkinder sehen sie.
  - Freigabe setzt Status 'entwurf' -> 'freigegeben' (nur die Statusspalte, sonst nichts).
Jede Datei: EIN do-Block, eine Transaktion, kein BEGIN/COMMIT, unter 20 KB. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
Die ECHTEN Werte der Datenbank (REAL) wurden am 13.12. nur mit SELECT gelesen; sie stehen als Bindung in den Paketen (Abbruch bei Abweichung).
Die Hashes der Soll-Zustände rechnet dieses Skript aus den JSON-Dateien (jsonb-Textform nachgebaut, jsonb_text); das Paket vergleicht sie zur Laufzeit
mit der eigenen Berechnung aus der eingebetteten Datei (Abbruch bei Abweichung).
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
AUS = WURZEL / 'tools' / 'tests' / 'aus'

# ---- ECHTE Werte der Datenbank: Eingabedatei (nur gelesen, SELECT) -----------------------------------------------------------------------------
# Die Werte stehen NICHT im Code, sondern in tools/expedition_real.json. Sie entstehen mit EINEM SELECT (tools/expedition_real_lesen.sql, vom Erzeuger mit --real-sql geschrieben):
# Ergebnis der Spalte "real" 1:1 als Datei speichern, dann  python3 -I -B tools/expedition_paket.py --pakete [--real DATEI]  (Standard: tools/expedition_real.json).
REAL_PFAD = WURZEL / 'tools' / 'expedition_real.json'
REAL_SCHLUESSEL = ['fremd_expedition', 'fremd_aufgabe', 'fremd_station', 'fremd_station_expedition', 'bezug', 'funktion']
REAL_THEMEN = ['terme.umformen', 'terme.umformen_teil2', 'messen.flaechen_vielecke', 'bruch.prozent_grundwert', 'bruch.prozent', 'finanzen.zinsen', 'geometrie.winkelsaetze']
FUNKTIONEN = {   # Funktion -> von welchen Paketen sie gebunden wird (md5(pg_get_functiondef) im Paket gegen die Datenbank geprüft)
    'schule.expedition_importieren(jsonb, text)': ['einspielen'],
    'schule.expedition_sichtbar(bigint, schule.expedition)': ['einspielen', 'ruecknahme', 'freigabe'],
    'schule.expedition_voraussetzungen_ok(bigint, schule.expedition)': ['einspielen', 'freigabe'],
    'schule.expedition_zustand(bigint, schule.expedition)': ['freigabe']}
BINDUNG = {art: [g for g, arten in FUNKTIONEN.items() if art in arten] for art in ('einspielen', 'ruecknahme', 'freigabe')}


def lade_real(pfad=None):
    """Liest die Eingabedatei mit den echten Werten und prüft sie (fehlende oder falsch geformte Werte = Abbruch, nie ein stiller Rückfall)."""
    pfad = Path(pfad) if pfad else REAL_PFAD
    try:
        r = json.loads(pfad.read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        sys.exit(f'FEHLER: Eingabedatei {pfad} fehlt oder ist kein JSON ({e}). Erzeugen: tools/expedition_real_lesen.sql auf der echten Datenbank (nur SELECT) ausführen, Spalte "real" speichern.')
    for k in REAL_SCHLUESSEL:
        if k not in r:
            sys.exit(f'FEHLER: {pfad}: Schlüssel {k} fehlt')
    for k in ('fremd_expedition', 'fremd_aufgabe', 'fremd_station', 'fremd_station_expedition'):
        v = r[k]
        if not (isinstance(v, list) and len(v) == 2 and isinstance(v[0], int) and isinstance(v[1], str) and re.fullmatch(r'[0-9a-f]{32}', v[1])):
            sys.exit(f'FEHLER: {pfad}: {k} muss [Anzahl, md5] sein, ist {v!r}')
    for t in REAL_THEMEN:
        v = r['bezug'].get(t)
        if not (isinstance(v, list) and len(v) == 2 and all(isinstance(x, int) for x in v)):
            sys.exit(f'FEHLER: {pfad}: bezug.{t} muss [thema_id, einheit_id] sein, ist {v!r} (Thema oder Einheit nicht gefunden?)')
    for g in FUNKTIONEN:
        v = r['funktion'].get(g)
        if not (isinstance(v, str) and re.fullmatch(r'[0-9a-f]{32}', v)):
            sys.exit(f'FEHLER: {pfad}: funktion.{g} muss ein md5 sein, ist {v!r} (Funktion nicht gefunden?)')
    return r


def setze_real(pfad=None):
    """Setzt die Modulwerte (Standard für pakete())."""
    global REAL, REAL_FREMD_EXPEDITION, REAL_FREMD_AUFGABE, REAL_FREMD_STATION, REAL_FREMD_SE, REAL_BEZUG, REAL_FUNKTION
    REAL = lade_real(pfad)
    REAL_FREMD_EXPEDITION, REAL_FREMD_AUFGABE = tuple(REAL['fremd_expedition']), tuple(REAL['fremd_aufgabe'])
    REAL_FREMD_STATION, REAL_FREMD_SE = tuple(REAL['fremd_station']), tuple(REAL['fremd_station_expedition'])
    REAL_BEZUG = {k: tuple(v) for k, v in REAL['bezug'].items()}
    REAL_FUNKTION = dict(REAL['funktion'])
    return REAL


DREI = ['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz']
LIMIT = 20000
setze_real()


def stationen():
    """Die drei Stationen aus inhalte/reise/aufbau-vorschlag.json (Reihenfolge wie DREI). Breite/Länge auf 5 Stellen gerundet wie die Spalten numeric(9,5) der Datenbank."""
    from decimal import Decimal, ROUND_HALF_UP
    d = json.loads((WURZEL / 'inhalte' / 'reise' / 'aufbau-vorschlag.json').read_text(encoding='utf-8'))
    je = {e['expedition']: e for e in d['expeditionen']}
    q = lambda x: str(Decimal(str(x)).quantize(Decimal('0.00001'), rounding=ROUND_HALF_UP))  # noqa: E731
    out = []
    for k in DREI:
        e = je[k]
        assert -90 <= e['breite'] <= -60 and -180 <= e['laenge'] <= 180 and e['station'] and e['betreiber'], k
        out.append({'key': k, 'name': e['station'], 'betreiber': e['betreiber'], 'b': q(e['breite']), 'l': q(e['laenge'])})
    assert len({x['name'] for x in out}) == 3
    return out


def lese_sql():
    """Der EINE SELECT, der alle echten Eingabewerte liefert (nur lesen). Das Ergebnis der Spalte real ist der Inhalt von tools/expedition_real.json."""
    st = stationen(); namen = ', '.join("'%s'" % x['name'] for x in st); drei = ', '.join("'%s'" % k for k in DREI)
    themen = ', '.join("'%s'" % t for t in REAL_THEMEN); funk = ', '.join("'%s'" % g for g in FUNKTIONEN)
    return f"""-- Erzeugt von tools/expedition_paket.py --real-sql. NUR LESEN (ein SELECT). Die Spalte "real" ist der Inhalt von tools/expedition_real.json.
-- Danach: python3 -I -B tools/expedition_paket.py --pakete   (schreibt alle Pakete neu; --pruefen vergleicht mit den vorhandenen Dateien)
select jsonb_build_object(
 'fremd_expedition', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), ''))) from schule.expedition x where x.schluessel <> all(array[{drei}])),
 'fremd_aufgabe', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), ''))) from schule.aufgabe a where a.pool = 'expedition'
                    and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(array[{drei}]))),
 'fremd_station', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.id), ''))) from schule.reise_station t where t.name <> all(array[{namen}])),
 'fremd_station_expedition', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.expedition_id), ''))) from schule.reise_station_expedition t
                    where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = any(array[{drei}]))),
 'bezug', (select jsonb_object_agg(b.sch, jsonb_build_array(th.id, ei.id)) from unnest(array[{themen}]) b(sch)
             left join schule.thema th on th.schluessel = b.sch
             left join lateral (select e.id from schule.einheit e where e.thema_id = th.id and e.status <> 'ersetzt' order by (e.status in ('freigegeben', 'geprueft')) desc, e.version desc limit 1) ei on true),
 'funktion', (select jsonb_object_agg(g, md5(pg_get_functiondef(to_regprocedure(g)))) from unnest(array[{funk}]) g)
) as real;
"""


# ---- jsonb-Textform nachbauen (Postgres: Schlüssel nach Länge, dann Bytes; ", " und ": ") ------------------------------------------------------
def jsonb_text(x):
    if isinstance(x, dict):
        return '{' + ', '.join(json.dumps(k, ensure_ascii=False) + ': ' + jsonb_text(x[k]) for k in sorted(x, key=lambda k: (len(k.encode()), k.encode()))) + '}'
    if isinstance(x, list):
        return '[' + ', '.join(jsonb_text(v) for v in x) + ']'
    if isinstance(x, bool):
        return 'true' if x else 'false'
    if x is None:
        return 'null'
    if isinstance(x, (int, float)):
        return repr(x) if not isinstance(x, float) or x != int(x) else repr(x)
    return json.dumps(x, ensure_ascii=False)


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def lade(key):
    return json.loads((WURZEL / 'inhalte' / 'expeditionen' / f'{key}.json').read_text(encoding='utf-8'))


def kompakt(d):
    return json.dumps(d, ensure_ascii=False, separators=(',', ':'))


def soll(key):
    """Hashes des Soll-Zustands (wie das Paket sie aus der Datei und den echten Bezugs-Ids rechnet)."""
    d = lade(key)
    vor = [{'thema_schluessel': v['thema_schluessel'], 'thema_id': REAL_BEZUG[v['thema_schluessel']][0], 'lernziel': v['lernziel']} for v in d['voraussetzungen']]
    kopf = lambda s: md5('|'.join([d['titel'], d.get('einleitung') or '', jsonb_text(d.get('klasse') or {}), d['autor'], s, jsonb_text(vor)]))
    zeilen = []
    for o, t in enumerate(d['teile'], 1):
        th, ei = REAL_BEZUG[t['bezug']['thema_schluessel']]
        zeilen.append((t['k'], md5('|'.join([t['k'], t['y'], t['bezug']['lernziel'], jsonb_text(t['f']), jsonb_text(t['a']) if 'a' in t else '-', jsonb_text(t['o']),
                                              t.get('h') or '-', t.get('w') or '-', str(o), 'true', 'expedition', '1', str(th), str(ei)]))))
    return {'m_json': md5(jsonb_text(d)), 'sx_e': kopf('entwurf'), 'sx_f': kopf('freigegeben'), 'sa': md5(','.join(h for _, h in sorted(zeilen))),
            'bez': [{'sch': t, 'thema_id': i[0], 'einheit_id': i[1]} for t, i in sorted(REAL_BEZUG.items()) if any(v['thema_schluessel'] == t for v in d['voraussetzungen'])],
            'titel': d['titel'], 'n': len(d['teile']), 'json': kompakt(d)}


# ---- gemeinsame SQL-Bausteine -----------------------------------------------------------------------------------------------------------------
KOPF = """-- Expedition Klasse 7, Paket K7: @@WAS@@. Erzeugt von tools/expedition_paket.py. Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false).
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe.
-- Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, vollständige Zeilen der übrigen Expeditionen, Funktionsstand); Fingerabdruck ALLER Tabellen vor/nach, nur die Änderung dieser Operation ist ausgenommen.
"""

# Fingerabdruck: je Tabelle count|Summe der Zeilen-Hashes (reihenfolgeunabhängig; Löschungen und Änderungen zeigen sich). Ausgenommen sind NUR die Zeilen, die diese Operation
# ändern darf (v_w_exp, v_w_auf, v_w_ang je Paket gesetzt); alles andere, auch die Geschwister-Expeditionen und alle Angebote, wird vollständig verglichen.
FP = """  v_sql_fp := format($q$select jsonb_object_agg(c.relname, (xpath('/row/c/text()', query_to_xml(format('select count(*)||%%L||coalesce(sum(hashtextextended(t::text, 0)::numeric), 0) as c from schule.%%I t %%s',
      '|', c.relname, case c.relname when 'expedition' then %L when 'aufgabe' then %L when 'expedition_angebot' then %L when 'reise_station' then %L when 'reise_station_expedition' then %L else '' end), false, true, '')))[1]::text)
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r'$q$, v_w_exp, v_w_auf, v_w_ang, coalesce(v_w_rs, ''), coalesce(v_w_se, ''));
"""
FP_VOR = "  execute v_sql_fp into v_fp_vor;\n"
FP_NACH = """  execute v_sql_fp into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg(k, ', ') from (select k from jsonb_object_keys(v_fp_vor) k where v_fp_vor->k is distinct from v_fp_nach->k) q)); end if;
"""
BIND = """  for z in select b.sig, b.m, md5(pg_get_functiondef(to_regprocedure(b.sig))) ist from jsonb_to_recordset('@@BINDS@@'::jsonb) b(sig text, m text) loop
    if z.ist is distinct from z.m then v_f := v_f || format('Funktion %s: Paket erwartet md5 %s, Datenbank liefert %s', z.sig, z.m, z.ist); end if;
  end loop;
"""
# übrige Expeditionen und ihre Teile (alle außer den dreien): VOLLSTÄNDIGE Zeilen
FREMD = """  select count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), '')) into cnt, v_h from schule.expedition x where x.schluessel <> all(v_drei);
  if cnt::text || '|' || v_h is distinct from v_fremd_x then v_f := v_f || format('übrige Expeditionen: Paket erwartet %s, Datenbank liefert %s', v_fremd_x, cnt::text || '|' || v_h); end if;
  select count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), '')) into cnt, v_h
    from schule.aufgabe a where a.pool = 'expedition' and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(v_drei));
  if cnt::text || '|' || v_h is distinct from v_fremd_a then v_f := v_f || format('übrige Expedition-Teile: Paket erwartet %s, Datenbank liefert %s', v_fremd_a, cnt::text || '|' || v_h); end if;
"""
SQL_X = "  v_sql_x := $q$select md5(concat_ws('|', titel, einleitung, klasse::text, autor, status, voraussetzungen::text)) || ':' || version from schule.expedition where id = $1$q$;\n"
SQL_A = ("  v_sql_a := $q$select md5(string_agg(md5(concat_ws('|', teil, antworttyp, variante_gruppe, frage::text, coalesce(antworten::text, '-'), loesung::text, coalesce(tipp, '-'),"
         " coalesce(loesungsweg, '-'), reihenfolge::text, freigegeben::text, pool, punkte_max::text, thema_id::text, einheit_id::text)), ',' order by teil)) from schule.aufgabe where expedition_id = $1$q$;\n")
AUDIT = """  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
"""
# Verweise von außen auf die Expedition oder ihre Teile (aus pg_constraint, daher auch künftige Tabellen): jeder Treffer bricht die Rücknahme ab.
# Angebote (expedition_angebot) sind der Zeitanker der Staffelung (Abstand zählt ab dem letzten Angebot): Zeilen ECHTER Kinder brechen ab (nichts wird verschoben),
# Zeilen von Testkindern werden mitgelöscht und im Bericht gezählt. Die Stationszuordnung (reise_station_expedition) blockiert die Rücknahme der EXPEDITION (Entwurf),
# nicht die Rücknahme der Freigabe (dort bleibt sie bestehen); deshalb die Ausnahmeliste @@KAUS@@ je Paket.
KINDER = """    select array_agg(a.id) into v_aids from schule.aufgabe a where a.expedition_id = v_id;
    for r in select quote_ident(n.nspname) || '.' || quote_ident(cl.relname) tab, quote_ident(at.attname) col, c.confrelid = 'schule.aufgabe'::regclass ist_aufgabe, cl.relname rel
               from pg_constraint c join pg_class cl on cl.oid = c.conrelid join pg_namespace n on n.oid = cl.relnamespace join pg_attribute at on at.attrelid = c.conrelid and at.attnum = c.conkey[1]
              where c.contype = 'f' and c.confrelid in ('schule.aufgabe'::regclass, 'schule.expedition'::regclass) and c.conrelid <> 'schule.aufgabe'::regclass and cl.relname <> all(@@KAUS@@) loop
      execute format('select count(*) from %s t where t.%s = any($1)', r.tab, r.col) into cnt using case when r.ist_aufgabe then v_aids else array[v_id] end;
      if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise (Kind hat die Expedition begonnen oder Zeilen hängen dran)', r.rel, r.col, cnt); end if;
    end loop;
    select count(*) into cnt from schule.sterne where grund = 'expedition' and bezug = 'expedition:' || v_id;
    if cnt > 0 then v_f := v_f || format('sterne: %s Buchungen für diese Expedition', cnt); end if;
    select count(*) filter (where not l.ist_test), count(*) filter (where l.ist_test) into cnt, v_n from schule.expedition_angebot a join schule.lernender l on l.id = a.lernender_id where a.expedition_id = v_id;
    if cnt > 0 then v_f := v_f || format('expedition_angebot: %s Angebotszeilen echter Kinder (Zeitanker einer Staffelung), die Rücknahme würde sie verschieben: nichts gelöscht', cnt); end if;
    v_at := v_at + coalesce(v_n, 0);
"""
ANG_TEST = "where not exists (select 1 from schule.expedition x join schule.lernender l on l.id = t.lernender_id where x.id = t.expedition_id and x.schluessel = any(%L) and l.ist_test)"


# ---- Paket: Einspielen ------------------------------------------------------------------------------------------------------------------------
IMPORT = KOPF + """do $kx$
declare
  v_probe boolean := @@PROBE@@;
  v_key constant text := '@@KEY@@';
  v_drei constant text[] := array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'];
  v_m_json constant text := '@@MJSON@@';
  v_e_sx constant text := '@@SXE@@'; v_e_sa constant text := '@@SA@@';
  v_fremd_x constant text := '@@FX@@'; v_fremd_a constant text := '@@FA@@';
  v_bez constant jsonb := '@@BEZ@@'::jsonb;
  v_json constant jsonb := $kj$@@JSON@@$kj$::jsonb;
  v_f text[] := '{}'; v_xid xid; v_id bigint; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_sx text; v_sa text; v_zu text; v_res jsonb; v_vor jsonb;
  v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot in share row exclusive mode;
  -- erlaubt ist nur: diese Expedition und ihre Teile (neu anlegen). Alles andere, auch die zwei Geschwister und alle Angebote, muss gleich bleiben.
  v_w_exp := format('where t.schluessel <> %L', v_key);
  v_w_auf := format('where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = %L)', v_key);
  v_w_ang := '';
""" + FP + SQL_X + SQL_A + BIND + """  -- 1. Datei: Bindung, Bezüge, Soll-Hashes
  if md5(v_json::text) is distinct from v_m_json then v_f := v_f || format('Datei: Paket erwartet md5 %s, eingebettete Datei liefert %s', v_m_json, md5(v_json::text)); end if;
  if v_json->>'schluessel' is distinct from v_key or v_json->'klasse' is distinct from '{"gym_by": 7}'::jsonb then v_f := v_f || 'Datei: Schlüssel oder Klasse stimmen nicht'; end if;
  for z in select b.sch, b.thema_id e_th, b.einheit_id e_ei, th.id i_th, ei.id i_ei, ei.status i_st,
                  (select count(*) from schule.aufgabe a where a.einheit_id = ei.id and a.pool = 'uebung' and a.freigegeben) n_karten
             from jsonb_to_recordset(v_bez) b(sch text, thema_id bigint, einheit_id bigint) left join schule.thema th on th.schluessel = b.sch
             left join lateral (select e.id, e.status from schule.einheit e where e.thema_id = th.id and e.status <> 'ersetzt' order by (e.status in ('freigegeben', 'geprueft')) desc, e.version desc limit 1) ei on true loop
    if z.i_th is distinct from z.e_th or z.i_ei is distinct from z.e_ei or z.i_st is distinct from 'freigegeben' or coalesce(z.n_karten, 0) = 0 then
      v_f := v_f || format('Bezug %s: Paket erwartet Thema %s, Einheit %s (freigegeben), Datenbank liefert Thema %s, Einheit %s (%s), %s Übungskarten', z.sch, z.e_th, z.e_ei, z.i_th, z.i_ei, z.i_st, z.n_karten); end if;
  end loop;
  select jsonb_agg(jsonb_build_object('thema_schluessel', b.sch, 'thema_id', b.thema_id, 'lernziel', x->>'lernziel') order by o) into v_vor
    from jsonb_array_elements(v_json->'voraussetzungen') with ordinality q(x, o) join jsonb_to_recordset(v_bez) b(sch text, thema_id bigint, einheit_id bigint) on b.sch = x->>'thema_schluessel';
  if jsonb_array_length(coalesce(v_vor, '[]')) is distinct from jsonb_array_length(v_json->'voraussetzungen') then v_f := v_f || 'Datei: Voraussetzung ohne Bezugs-Id'; end if;
  v_sx := md5(concat_ws('|', v_json->>'titel', coalesce(v_json->>'einleitung', ''), coalesce(v_json->'klasse', '{}')::text, v_json->>'autor', 'entwurf', v_vor::text));
  select md5(string_agg(md5(concat_ws('|', tt->>'k', tt->>'y', tt->'bezug'->>'lernziel', (tt->'f')::text, coalesce((tt->'a')::text, '-'), (tt->'o')::text, coalesce(tt->>'h', '-'), coalesce(tt->>'w', '-'),
           o::text, 'true', 'expedition', '1', b.thema_id::text, b.einheit_id::text)), ',' order by tt->>'k')) into v_sa
    from jsonb_array_elements(v_json->'teile') with ordinality q(tt, o) join jsonb_to_recordset(v_bez) b(sch text, thema_id bigint, einheit_id bigint) on b.sch = tt->'bezug'->>'thema_schluessel';
  if v_sx is distinct from v_e_sx or v_sa is distinct from v_e_sa then v_f := v_f || format('Soll-Hash: Paket erwartet %s/%s, Rechnung aus der Datei liefert %s/%s', v_e_sx, v_e_sa, v_sx, v_sa); end if;
  -- 2. übrige Expeditionen und Teile (vollständige Zeilen) genau wie erwartet
""" + FREMD + """  -- 3. Ist-Zustand dieser Expedition: nicht vorhanden (neu) oder genau der Soll-Zustand (schon eingespielt, auch nach Freigabe); alles andere: Abbruch
  select id into v_id from schule.expedition where schluessel = v_key;
  if v_id is null then v_zu := 'neu';
  else
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is not distinct from v_sa and v_x in (v_sx || ':1', md5(concat_ws('|', v_json->>'titel', coalesce(v_json->>'einleitung', ''), coalesce(v_json->'klasse', '{}')::text, v_json->>'autor', 'freigegeben', v_vor::text)) || ':1') then v_zu := 'fertig';
    else v_f := v_f || format('Ausgangszustand: %s (id %s) weicht von der Datei ab (Kopf %s, Teile %s; erwartet Kopf %s:1, Teile %s)', v_key, v_id, v_x, v_a, v_sx, v_sa); end if;
  end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
""" + FP_VOR + """  -- 4. Einspielen über die vorhandene Prüf- und Einspielfunktion (Status 'entwurf')
  if v_zu = 'neu' then
    v_res := schule.expedition_importieren(v_json, 'entwurf');
    v_id := (v_res->>'expedition_id')::bigint;
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_res->>'teile_neu' is distinct from jsonb_array_length(v_json->'teile')::text or v_res->>'teile_geaendert' is distinct from '0' or v_res->>'teile_gesperrt' is distinct from '0' or v_res->>'status' is distinct from 'entwurf' then
      v_f := v_f || format('Funktionsergebnis unerwartet: %s', v_res); end if;
    if v_x is distinct from v_sx || ':1' then v_f := v_f || format('Endzustand Kopf: %s, erwartet %s:1', v_x, v_sx); end if;
    if v_a is distinct from v_sa then v_f := v_f || format('Endzustand Teile: %s, erwartet %s', v_a, v_sa); end if;
  end if;
""" + FP_NACH + AUDIT + """  if v_audit is distinct from (case v_zu when 'neu' then jsonb_build_object('expedition', 1, 'aufgabe', jsonb_array_length(v_json->'teile')) else '{}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur expedition und aufgabe, bei schon eingespielt nichts)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('expedition', v_key, 'zustand_vorher', v_zu, 'id', v_id, 'status', (select status from schule.expedition where id = v_id),
    'teile', (select count(*) from schule.aufgabe where expedition_id = v_id), 'schreibzeilen_je_tabelle', v_audit,
    'sichtbar_fuer_kinder_ohne_test', (select count(*) from schule.lernender l, schule.expedition x where x.id = v_id and not l.ist_test and schule.expedition_sichtbar(l.id, x)),
    'kinder_ohne_test_mit_erfuellten_voraussetzungen', (select count(*) from schule.lernender l, schule.expedition x where x.id = v_id and not l.ist_test and schule.expedition_voraussetzungen_ok(l.id, x)),
    'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (K7 %): alles zurückgerollt, nichts eingespielt. Bericht: %', v_key, v_bericht::text; end if;
  raise notice 'K7 eingespielt: %', v_bericht::text;
end $kx$;
"""

# ---- Paket: Rücknahme -------------------------------------------------------------------------------------------------------------------------
RUECK = KOPF + """do $kx$
declare
  v_probe boolean := @@PROBE@@;
  v_key constant text := '@@KEY@@';
  v_drei constant text[] := array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'];
  v_sx constant text := '@@SXE@@'; v_sa constant text := '@@SA@@'; v_teile constant int := @@N@@;
  v_fremd_x constant text := '@@FX@@'; v_fremd_a constant text := '@@FA@@';
  v_f text[] := '{}'; v_xid xid; v_id bigint; v_aids bigint[]; z record; r record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_zu text; v_n bigint; v_at bigint := 0;
  v_ev bigint; v_av bigint; v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot in share row exclusive mode;
  -- erlaubt ist nur: diese Expedition, ihre Teile und die Angebote von Testkindern dazu (gelöscht). Alles andere muss gleich bleiben.
  v_w_exp := format('where t.schluessel <> %L', v_key);
  v_w_auf := format('where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = %L)', v_key);
  v_w_ang := format('@@ANGTEST@@', array[v_key]);
""" + FP + SQL_X + SQL_A + BIND + FREMD + """  select id into v_id from schule.expedition where schluessel = v_key;
  if v_id is null then v_zu := 'schon_zurueck';
  else
    v_zu := 'da';
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is distinct from v_sa or v_x is distinct from v_sx || ':1' then
      v_f := v_f || format('Zustand: %s (id %s) ist nicht der eingespielte Entwurf (Kopf %s, Teile %s; erwartet %s:1, %s). Freigabe zuerst zurücknehmen oder Inhalt wurde geändert', v_key, v_id, v_x, v_a, v_sx, v_sa); end if;
""" + KINDER + """  end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 RÜCKNAHME ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
""" + FP_VOR + """  select count(*) into v_ev from schule.expedition; select count(*) into v_av from schule.aufgabe;
  if v_zu = 'da' then
    delete from schule.expedition_angebot where expedition_id = v_id;
    get diagnostics v_n = row_count;
    if v_n is distinct from v_at then v_f := v_f || format('%s Angebotszeilen gelöscht, erwartet %s', v_n, v_at); end if;
    delete from schule.aufgabe where expedition_id = v_id;
    get diagnostics v_n = row_count;
    if v_n is distinct from v_teile then v_f := v_f || format('%s Teile gelöscht, erwartet %s', v_n, v_teile); end if;
    delete from schule.expedition where id = v_id;
  end if;
  if exists (select 1 from schule.expedition where schluessel = v_key) or exists (select 1 from schule.aufgabe where expedition_id = v_id) then v_f := v_f || 'Expedition oder Teile noch da'; end if;
  if (select count(*) from schule.expedition) is distinct from v_ev - (case v_zu when 'da' then 1 else 0 end) or (select count(*) from schule.aufgabe) is distinct from v_av - (case v_zu when 'da' then v_teile else 0 end) then
    v_f := v_f || 'Löschmenge: gelöscht wurde nicht genau eine Expedition und ihre Teile'; end if;
""" + FP_NACH + """  if array_length(v_f, 1) > 0 then raise exception 'K7 RÜCKNAHME ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('expedition', v_key, 'zustand_vorher', v_zu, 'teile_geloescht', case v_zu when 'da' then v_teile else 0 end, 'angebote_testkinder_geloescht', v_at, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (K7 Rücknahme %): alles zurückgerollt, nichts zurückgenommen. Bericht: %', v_key, v_bericht::text; end if;
  raise notice 'K7 zurückgenommen: %', v_bericht::text;
end $kx$;
"""

# ---- Paket: Freigabe (alle drei) und Rücknahme der Freigabe ---------------------------------------------------------------------------------
FREIGABE = KOPF + """do $kx$
declare
  v_probe boolean := @@PROBE@@;
  v_drei constant text[] := array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'];
  v_t constant jsonb := '@@TAB@@'::jsonb;
  v_fremd_x constant text := '@@FX@@'; v_fremd_a constant text := '@@FA@@';
  v_f text[] := '{}'; v_xid xid; v_id bigint; v_ids bigint[] := '{}'; v_aend text[] := '{}'; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_n bigint := 0;
  v_k0 text; v_k1 text; v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_audit jsonb := '{}'; v_bericht jsonb := '[]'; v_neu int := 0;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot in share row exclusive mode;
""" + SQL_X + SQL_A + BIND + """  -- Bindung: die drei Entwürfe sind genau die eingespielten (Kopf- und Teile-Hash), die Bezugs-Einheiten freigegeben, die übrigen Expeditionen wie erwartet
  for z in select x->>'key' k, x->>'sx_e' sx_e, x->>'sx_f' sx_f, x->>'sa' sa, x->'themen' themen, x->'st' st from jsonb_array_elements(v_t) x order by 1 loop
    select id into v_id from schule.expedition where schluessel = z.k;
    if v_id is null then v_f := v_f || format('%s: Expedition fehlt (zuerst das Einspiel-Paket)', z.k); continue; end if;
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is distinct from z.sa then v_f := v_f || format('%s: Teile weichen ab (Teile %s, erwartet %s)', z.k, v_a, z.sa); end if;
    if v_x = z.sx_e || ':1' then v_ids := v_ids || v_id; v_aend := v_aend || z.k; v_neu := v_neu + 1;
    elsif v_x is distinct from z.sx_f || ':1' then v_f := v_f || format('%s: Kopf weicht ab (%s, erwartet %s:1 oder %s:1)', z.k, v_x, z.sx_e, z.sx_f); end if;
    select count(*) into cnt from schule.reise_station_expedition se join schule.reise_station st on st.id = se.station_id
     where se.expedition_id = v_id and st.name = z.st->>'name' and st.betreiber is not distinct from z.st->>'betreiber' and st.breite is not distinct from (z.st->>'b')::numeric and st.laenge is not distinct from (z.st->>'l')::numeric;
    if cnt is distinct from 1 then v_f := v_f || format('%s: Station %s fehlt oder weicht ab (zuerst das Stationen-Paket)', z.k, z.st->>'name'); end if;
    for tab in select jsonb_array_elements_text(z.themen) loop
      if not exists (select 1 from schule.einheit e join schule.thema th on th.id = e.thema_id where th.schluessel = tab and e.status = 'freigegeben') then
        v_f := v_f || format('%s: Bezug-Thema %s hat keine freigegebene Einheit', z.k, tab); end if;
    end loop;
  end loop;
""" + FREMD + """  if array_length(v_f, 1) > 0 then raise exception 'K7 FREIGABE ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  -- erlaubt ist nur: die Spalte status der Köpfe, die jetzt von entwurf auf freigegeben gehen. Teile, Angebote, alle anderen Zeilen und die übrigen Spalten bleiben gleich.
  v_w_exp := format('where t.schluessel <> all(%L)', v_aend);
  v_w_auf := '';
  v_w_ang := '';
""" + FP + """  select md5(coalesce(string_agg(md5((to_jsonb(x) - 'status')::text), ',' order by x.id), '')) into v_k0 from schule.expedition x where x.id = any(v_ids);
""" + FP_VOR + """  if v_neu > 0 then
    update schule.expedition set status = 'freigegeben' where id = any(v_ids) and status = 'entwurf';
    get diagnostics v_n = row_count;
    if v_n is distinct from v_neu then v_f := v_f || format('%s Zeilen freigegeben, erwartet %s', v_n, v_neu); end if;
  end if;
  select md5(coalesce(string_agg(md5((to_jsonb(x) - 'status')::text), ',' order by x.id), '')) into v_k1 from schule.expedition x where x.id = any(v_ids);
  if v_k0 is distinct from v_k1 then v_f := v_f || 'Köpfe: außer status hat sich eine Spalte geändert'; end if;
  for z in select x->>'key' k, x->>'sx_f' sx_f from jsonb_array_elements(v_t) x loop
    select id into v_id from schule.expedition where schluessel = z.k;
    execute v_sql_x into v_x using v_id;
    if v_x is distinct from z.sx_f || ':1' then v_f := v_f || format('%s: Endzustand Kopf %s, erwartet %s:1', z.k, v_x, z.sx_f); end if;
    v_bericht := v_bericht || jsonb_build_array(jsonb_build_object('expedition', z.k, 'status', (select status from schule.expedition where id = v_id),
      'kinder_ohne_test_sofort_angeboten', (select count(*) from schule.lernender l, schule.expedition x where x.id = v_id and not l.ist_test and l.aktiv and schule.expedition_zustand(l.id, x) = 'angeboten'),
      'testkinder_angeboten', (select count(*) from schule.lernender l, schule.expedition x where x.id = v_id and l.ist_test and schule.expedition_zustand(l.id, x) = 'angeboten')));
  end loop;
""" + FP_NACH + AUDIT + """  if v_audit is distinct from (case when v_neu > 0 then jsonb_build_object('expedition', v_neu) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur expedition: %s Zeilen)', v_audit, v_neu); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 FREIGABE ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  if v_probe then raise exception 'PROBELAUF bestanden (K7 Freigabe): alles zurückgerollt, nichts freigegeben. Neu freizugeben: %. Bericht: %', v_neu, v_bericht::text; end if;
  raise notice 'K7 freigegeben (%): %', v_neu, v_bericht::text;
end $kx$;
"""

FREI_RUECK = KOPF + """do $kx$
declare
  v_probe boolean := @@PROBE@@;
  v_drei constant text[] := array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'];
  v_t constant jsonb := '@@TAB@@'::jsonb;
  v_fremd_x constant text := '@@FX@@'; v_fremd_a constant text := '@@FA@@';
  v_f text[] := '{}'; v_xid xid; v_id bigint; v_aids bigint[]; v_ids bigint[] := '{}'; v_aend text[] := '{}'; z record; r record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_n bigint := 0; v_neu int := 0;
  v_at bigint := 0; v_k0 text; v_k1 text; v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot in share row exclusive mode;
""" + SQL_X + SQL_A + BIND + """  for z in select x->>'key' k, x->>'sx_e' sx_e, x->>'sx_f' sx_f, x->>'sa' sa from jsonb_array_elements(v_t) x order by 1 loop
    select id into v_id from schule.expedition where schluessel = z.k;
    if v_id is null then v_f := v_f || format('%s: Expedition fehlt', z.k); continue; end if;
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is distinct from z.sa then v_f := v_f || format('%s: Teile weichen ab', z.k); end if;
    if v_x = z.sx_f || ':1' then v_ids := v_ids || v_id; v_aend := v_aend || z.k; v_neu := v_neu + 1;
""" + KINDER + """    elsif v_x is distinct from z.sx_e || ':1' then v_f := v_f || format('%s: Kopf weicht ab (%s)', z.k, v_x); end if;
  end loop;
""" + FREMD + """  if array_length(v_f, 1) > 0 then raise exception 'K7 FREIGABE-RÜCKNAHME ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  -- erlaubt ist nur: die Spalte status (freigegeben -> entwurf) und die Angebote von Testkindern zu diesen Expeditionen (gelöscht)
  v_w_exp := format('where t.schluessel <> all(%L)', v_aend);
  v_w_auf := '';
  v_w_ang := format('@@ANGTEST@@', v_aend);
""" + FP + """  select md5(coalesce(string_agg(md5((to_jsonb(x) - 'status')::text), ',' order by x.id), '')) into v_k0 from schule.expedition x where x.id = any(v_ids);
""" + FP_VOR + """  if v_neu > 0 then
    delete from schule.expedition_angebot where expedition_id = any(v_ids);
    get diagnostics v_n = row_count;
    if v_n is distinct from v_at then v_f := v_f || format('%s Angebotszeilen gelöscht, erwartet %s', v_n, v_at); end if;
    update schule.expedition set status = 'entwurf' where id = any(v_ids) and status = 'freigegeben';
    get diagnostics v_n = row_count;
    if v_n is distinct from v_neu then v_f := v_f || format('%s Zeilen zurückgesetzt, erwartet %s', v_n, v_neu); end if;
  end if;
  select md5(coalesce(string_agg(md5((to_jsonb(x) - 'status')::text), ',' order by x.id), '')) into v_k1 from schule.expedition x where x.id = any(v_ids);
  if v_k0 is distinct from v_k1 then v_f := v_f || 'Köpfe: außer status hat sich eine Spalte geändert'; end if;
  for z in select x->>'key' k, x->>'sx_e' sx_e from jsonb_array_elements(v_t) x loop
    execute v_sql_x into v_x using (select id from schule.expedition where schluessel = z.k);
    if v_x is distinct from z.sx_e || ':1' then v_f := v_f || format('%s: Endzustand Kopf %s, erwartet %s:1', z.k, v_x, z.sx_e); end if;
  end loop;
""" + FP_NACH + AUDIT + """  if v_audit is distinct from (case when v_neu > 0 then jsonb_build_object('expedition', v_neu) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur expedition: %s Zeilen)', v_audit, v_neu); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 FREIGABE-RÜCKNAHME ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zurueckgesetzt', v_neu, 'angebote_testkinder_geloescht', v_at, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (K7 Freigabe-Rücknahme): alles zurückgerollt, nichts zurückgesetzt. Bericht: %', v_bericht::text; end if;
  raise notice 'K7 Freigabe zurückgenommen: %', v_bericht::text;
end $kx$;
"""

# ---- Paket: Stationen (Antarktis-Karte: reise_station + reise_station_expedition) -------------------------------------------------------------
# Reihenfolge (im Code erzwungen): 1. Expeditionen einspielen (Entwurf) -> 2. Stationen einspielen (verlangt die drei Expeditionen im eingespielten Stand)
#   -> 3. Freigabe (verlangt die drei Stationszeilen samt Zuordnung). Rücknahme umgekehrt: Freigabe zurück -> Stationen zurück (verlangt Status entwurf) -> Expeditionen zurück
#   (die Zuordnung hängt per Fremdschlüssel an der Expedition: deren Rücknahme bricht ab, solange die Stationen da sind).
STAT_KOPF = """do $kx$
declare
  v_probe boolean := @@PROBE@@;
  v_st constant jsonb := '@@ST@@'::jsonb;
  v_fremd_s constant text := '@@FS@@'; v_fremd_se constant text := '@@FSE@@';
  v_f text[] := '{}'; v_xid xid; v_ids bigint[]; v_namen text[]; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_zu text; v_nst bigint; v_nse bigint; v_ok bigint; v_sid bigint; v_n bigint;
  v_cs bigint; v_cse bigint; v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_w_rs text; v_w_se text; v_audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot, schule.reise_station, schule.reise_station_expedition in share row exclusive mode;
  select array_agg(x->>'name' order by x->>'key') into v_namen from jsonb_array_elements(v_st) x;
  select array_agg(e.id order by e.id) into v_ids from schule.expedition e where e.schluessel in (select x->>'key' from jsonb_array_elements(v_st) x);
  -- erlaubt ist nur: die drei Stationszeilen (diese Namen) und ihre drei Zuordnungen (diese Expeditionen). Alles andere in ALLEN Tabellen muss gleich bleiben.
  v_w_exp := ''; v_w_auf := ''; v_w_ang := '';
  v_w_rs := format('where t.name <> all(%L)', v_namen);
  v_w_se := format('where t.expedition_id <> all(%L)', coalesce(v_ids, '{}'));
""" + FP + SQL_X + SQL_A + """  -- Bindung: die drei Expeditionen sind eingespielt (Kopf Entwurf oder freigegeben, Teile wie erwartet)
  if coalesce(array_length(v_ids, 1), 0) <> 3 then v_f := v_f || format('Expeditionen: %s von 3 vorhanden (zuerst die Einspiel-Pakete der Expeditionen)', coalesce(array_length(v_ids, 1), 0)); end if;
  for z in select x->>'key' k, x->>'sx_e' sx_e, x->>'sx_f' sx_f, x->>'sa' sa from jsonb_array_elements(v_st) x order by 1 loop
    select id into v_sid from schule.expedition where schluessel = z.k;
    if v_sid is null then continue; end if;
    execute v_sql_x into v_x using v_sid; execute v_sql_a into v_a using v_sid;
    if v_a is distinct from z.sa or (v_x is distinct from z.sx_e || ':1' and v_x is distinct from z.sx_f || ':1') then
      v_f := v_f || format('%s: Kopf oder Teile weichen vom eingespielten Stand ab (Kopf %s, Teile %s)', z.k, v_x, v_a); end if;
@@KOPFPRUEF@@  end loop;
  -- übrige Stationszeilen und Zuordnungen (vollständige Zeilen) genau wie erwartet; keine Trigger, keine weiteren Fremdschlüssel auf die Stationstabellen
  select count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.id), '')) into cnt, v_h from schule.reise_station t where t.name <> all(v_namen);
  if cnt::text || '|' || v_h is distinct from v_fremd_s then v_f := v_f || format('übrige Stationen: Paket erwartet %s, Datenbank liefert %s', v_fremd_s, cnt::text || '|' || v_h); end if;
  select count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.expedition_id), '')) into cnt, v_h from schule.reise_station_expedition t where t.expedition_id <> all(coalesce(v_ids, '{}'));
  if cnt::text || '|' || v_h is distinct from v_fremd_se then v_f := v_f || format('übrige Zuordnungen: Paket erwartet %s, Datenbank liefert %s', v_fremd_se, cnt::text || '|' || v_h); end if;
  select count(*) into cnt from pg_trigger where tgrelid in ('schule.reise_station'::regclass, 'schule.reise_station_expedition'::regclass) and not tgisinternal;
  if cnt > 0 then v_f := v_f || format('%s Trigger auf den Stationstabellen (unbekannt)', cnt); end if;
  select count(*) into cnt from pg_constraint c where c.contype = 'f' and ((c.confrelid = 'schule.reise_station'::regclass and c.conrelid <> 'schule.reise_station_expedition'::regclass) or c.confrelid = 'schule.reise_station_expedition'::regclass);
  if cnt > 0 then v_f := v_f || format('%s weitere Fremdschlüssel auf die Stationstabellen (unbekannt)', cnt); end if;
  -- Ist-Zustand der drei: leer oder genau der Soll-Zustand; alles andere (halb, andere Werte, fremde Zuordnung, Name belegt): Abbruch
  select count(*) into v_nst from schule.reise_station where name = any(v_namen);
  select count(*) into v_nse from schule.reise_station_expedition where expedition_id = any(coalesce(v_ids, '{}'));
  select count(*) into v_ok from jsonb_array_elements(v_st) x join schule.expedition e on e.schluessel = x->>'key'
    join schule.reise_station_expedition se on se.expedition_id = e.id join schule.reise_station st on st.id = se.station_id
   where st.name = x->>'name' and st.betreiber is not distinct from x->>'betreiber' and st.breite is not distinct from (x->>'b')::numeric and st.laenge is not distinct from (x->>'l')::numeric;
  v_zu := case when v_nst = 0 and v_nse = 0 then 'leer' when v_nst = 3 and v_nse = 3 and v_ok = 3 then 'fertig' end;
  if v_zu is null then v_f := v_f || format('Ausgangszustand der Stationen: %s Stationszeilen, %s Zuordnungen, %s davon wie erwartet (weder leer noch fertig)', v_nst, v_nse, v_ok); end if;
  select count(*) into v_cs from schule.reise_station; select count(*) into v_cse from schule.reise_station_expedition;
"""
STAT_PRUEF_ZURUECK = ""   # (Einspielen: keine zusätzliche Prüfung der Köpfe)
STAT_PRUEF_ENTWURF = """    if v_x is distinct from z.sx_e || ':1' then v_f := v_f || format('%s: Kopf ist nicht mehr der Entwurf (%s): zuerst die Freigabe zurücknehmen', z.k, v_x); end if;
"""
STAT_OKNACH = """  select count(*) into v_ok from jsonb_array_elements(v_st) x join schule.expedition e on e.schluessel = x->>'key'
    join schule.reise_station_expedition se on se.expedition_id = e.id join schule.reise_station st on st.id = se.station_id
   where st.name = x->>'name' and st.betreiber is not distinct from x->>'betreiber' and st.breite is not distinct from (x->>'b')::numeric and st.laenge is not distinct from (x->>'l')::numeric;
"""
STAT_EIN = KOPF + STAT_KOPF.replace('@@KOPFPRUEF@@', '') + """  if array_length(v_f, 1) > 0 then raise exception 'K7 STATIONEN ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
""" + FP_VOR + """  if v_zu = 'leer' then
    for z in select x->>'key' k, x->>'name' n, x->>'betreiber' bt, (x->>'b')::numeric b, (x->>'l')::numeric l from jsonb_array_elements(v_st) x order by 1 loop
      insert into schule.reise_station (name, betreiber, breite, laenge) values (z.n, z.bt, z.b, z.l) returning id into v_sid;
      insert into schule.reise_station_expedition (expedition_id, station_id) select e.id, v_sid from schule.expedition e where e.schluessel = z.k;
    end loop;
  end if;
""" + STAT_OKNACH + """  if v_ok is distinct from 3 or (select count(*) from schule.reise_station) is distinct from v_cs + (case v_zu when 'leer' then 3 else 0 end)
     or (select count(*) from schule.reise_station_expedition) is distinct from v_cse + (case v_zu when 'leer' then 3 else 0 end) then
    v_f := v_f || format('Endzustand Stationen: %s von 3 wie erwartet, Zeilenzahl nicht wie erwartet', v_ok); end if;
""" + FP_NACH + AUDIT + """  if v_audit is distinct from (case v_zu when 'leer' then jsonb_build_object('reise_station', 3, 'reise_station_expedition', 3) else '{}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur reise_station 3 und reise_station_expedition 3, bei schon eingespielt nichts)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 STATIONEN ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_zu, 'stationen', (select jsonb_agg(jsonb_build_object('station', st.name, 'betreiber', st.betreiber, 'breite', st.breite, 'laenge', st.laenge, 'expedition', e.schluessel) order by e.schluessel)
      from schule.reise_station_expedition se join schule.reise_station st on st.id = se.station_id join schule.expedition e on e.id = se.expedition_id where se.expedition_id = any(v_ids)),
    'schreibzeilen_je_tabelle', v_audit, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (K7 Stationen): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice 'K7 Stationen eingespielt: %', v_bericht::text;
end $kx$;
"""
STAT_RUECK = KOPF + STAT_KOPF.replace('@@KOPFPRUEF@@', STAT_PRUEF_ENTWURF) + """  if v_zu = 'leer' then v_zu := 'schon_zurueck'; end if;
  if v_zu = 'fertig' then v_zu := 'da'; end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 STATIONEN-RÜCKNAHME ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
""" + FP_VOR + """  if v_zu = 'da' then
    delete from schule.reise_station_expedition where expedition_id = any(v_ids);
    get diagnostics v_n = row_count;
    if v_n is distinct from 3 then v_f := v_f || format('%s Zuordnungen gelöscht, erwartet 3', v_n); end if;
    delete from schule.reise_station where name = any(v_namen);
    get diagnostics v_n = row_count;
    if v_n is distinct from 3 then v_f := v_f || format('%s Stationszeilen gelöscht, erwartet 3', v_n); end if;
  end if;
  select count(*) into v_nst from schule.reise_station where name = any(v_namen);
  select count(*) into v_nse from schule.reise_station_expedition where expedition_id = any(coalesce(v_ids, '{}'));
  if v_nst > 0 or v_nse > 0 or (select count(*) from schule.reise_station) is distinct from v_cs - (case v_zu when 'da' then 3 else 0 end)
     or (select count(*) from schule.reise_station_expedition) is distinct from v_cse - (case v_zu when 'da' then 3 else 0 end) then
    v_f := v_f || 'Endzustand Stationen: Zeilen noch da oder Löschmenge nicht genau 3 + 3'; end if;
""" + FP_NACH + """  if v_audit is distinct from '{}'::jsonb then v_f := v_f || format('Schreibprüfung: %s (erwartet nichts)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 STATIONEN-RÜCKNAHME ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_zu, 'stationszeilen_geloescht', case v_zu when 'da' then 3 else 0 end, 'zuordnungen_geloescht', case v_zu when 'da' then 3 else 0 end, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (K7 Stationen-Rücknahme): alles zurückgerollt, nichts zurückgenommen. Bericht: %', v_bericht::text; end if;
  raise notice 'K7 Stationen zurückgenommen: %', v_bericht::text;
end $kx$;
"""



def ersetze(t, **kw):
    for k, v in kw.items():
        t = t.replace('@@' + k + '@@', str(v))
    assert '@@' not in t, re.findall('@@[A-Z_]+@@', t)
    return t


def dname(base, art, probe):
    """probe/einspielen für das Einspielen, ruecknahme_probe/ruecknahme für die Rücknahme."""
    return f'{base}_' + (('ruecknahme_probe' if art == 'ruecknahme' else 'probe') if probe else art)


def pakete(fremd_x=None, fremd_a=None, funktion=None, fremd_station=None, fremd_se=None):
    """Ohne Argumente: die auszuliefernden Dateien mit den ECHTEN Bindungswerten. Der Test baut sie mit den Werten seines Nachbaus (fremd_x, fremd_a, funktion)."""
    out = {}
    fx = fremd_x or '%d|%s' % REAL_FREMD_EXPEDITION
    fa = fremd_a or '%d|%s' % REAL_FREMD_AUFGABE
    fk = dict(REAL_FUNKTION, **(funktion or {}))
    binds = lambda art: kompakt([{'sig': g, 'm': fk[g]} for g in BINDUNG[art]])  # noqa: E731
    S = {k: soll(k) for k in DREI}
    for k in DREI:
        s = S[k]
        name = 'expedition_k7_' + k.split('-', 1)[1]
        for art, tpl in (('einspielen', IMPORT), ('ruecknahme', RUECK)):
            for probe in (True, False):
                t = tpl.replace('@@WAS@@', f'{s["titel"]} ({k}), ' + ('einspielen als Entwurf' if art == 'einspielen' else 'Rücknahme des Entwurfs'))
                t = ersetze(t, PROBE='true' if probe else 'false', KEY=k, MJSON=s['m_json'], SXE=s['sx_e'], SA=s['sa'], FX=fx, FA=fa, N=s['n'],
                            BEZ=kompakt(s['bez']) if '@@BEZ@@' in t else '', JSON=s['json'] if '@@JSON@@' in t else '',
                            BINDS=binds(art), ANGTEST=ANG_TEST, KAUS="array['expedition_angebot']")
                out[dname(name, art, probe) + '.sql'] = t
    ST = stationen()
    stj = kompakt([dict(x, sx_e=S[x['key']]['sx_e'], sx_f=S[x['key']]['sx_f'], sa=S[x['key']]['sa']) for x in ST])
    fs = fremd_station or '%d|%s' % REAL_FREMD_STATION; fse = fremd_se or '%d|%s' % REAL_FREMD_SE
    for art, tpl, was in (('einspielen', STAT_EIN, 'Stationen einspielen (reise_station, reise_station_expedition)'), ('ruecknahme', STAT_RUECK, 'Stationen zurücknehmen')):
        for probe in (True, False):
            t = ersetze(tpl.replace('@@WAS@@', was), PROBE='true' if probe else 'false', ST=stj, FS=fs, FSE=fse)
            out[dname('expedition_k7_stationen', art, probe) + '.sql'] = t
    tab = kompakt([{'key': k, 'sx_e': S[k]['sx_e'], 'sx_f': S[k]['sx_f'], 'sa': S[k]['sa'], 'themen': sorted({v['thema_schluessel'] for v in lade(k)['voraussetzungen']}), 'st': next(x for x in ST if x['key'] == k)} for k in DREI])
    for art, tpl, was in (('einspielen', FREIGABE, 'Freigabe (Status entwurf -> freigegeben)'), ('ruecknahme', FREI_RUECK, 'Rücknahme der Freigabe (Status freigegeben -> entwurf)')):
        for probe in (True, False):
            t = ersetze(tpl.replace('@@WAS@@', was), PROBE='true' if probe else 'false', TAB=tab, FX=fx, FA=fa, BINDS=binds('freigabe'), ANGTEST=ANG_TEST,
                       KAUS="array['expedition_angebot', 'reise_station_expedition']")
            out[dname('expedition_k7_freigabe', art, probe) + '.sql'] = t
    return out


def pruefe(out):
    """Formale Regeln: eine do-Anweisung, unter 20 KB, kein BEGIN/COMMIT, Probe = Einspielen bis auf v_probe, Schlussworte der Probe."""
    for n, t in out.items():
        assert len(t.encode('utf-8')) < LIMIT, (n, len(t.encode('utf-8')))
        assert t.count('\ndo $kx$') == 1 and t.rstrip().endswith('end $kx$;'), n
        assert not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I), n
        assert not re.search(r'\b(drop\s+(table|function|trigger|schema)|truncate)\b', t, re.I), n
        assert 'PROBELAUF bestanden' in t and 'zurückgerollt' in t, n
    for n, t in out.items():
        if n.endswith('_probe.sql'):  # auch _ruecknahme_probe.sql
            m = n.replace('_ruecknahme_probe.sql', '_ruecknahme.sql') if n.endswith('_ruecknahme_probe.sql') else n.replace('_probe.sql', '_einspielen.sql')
            assert m in out, (n, m)
            assert t.replace('v_probe boolean := true;', 'v_probe boolean := false;') == out[m], (n, m)
        else:
            assert t.count('v_probe boolean := false;') == 1 and 'v_probe boolean := true' not in t, n


def main():
    a = sys.argv[1:]
    if '--real-sql' in a:   # schreibt (oder prüft mit --pruefen) den einen Lese-SELECT
        sql = lese_sql(); pf = WURZEL / 'tools' / 'expedition_real_lesen.sql'
        if '--pruefen' in a:
            assert pf.exists() and pf.read_text(encoding='utf-8') == sql, 'expedition_real_lesen.sql weicht vom Erzeuger ab'
            print('Lese-SELECT auf dem Stand'); return 0
        pf.write_text(sql, encoding='utf-8'); print(pf); return 0
    if '--pakete' not in a:
        print(__doc__); return 2
    if '--real' in a:
        setze_real(a[a.index('--real') + 1])
    out = pakete()
    pruefe(out)
    if '--pruefen' in a:
        for n, t in out.items():
            p = AUS / n
            assert p.exists() and p.read_text(encoding='utf-8') == t, f'{n}: Datei weicht vom Erzeuger ab'
        print(f'{len(out)} Pakete auf dem Stand')
        return 0
    AUS.mkdir(parents=True, exist_ok=True)
    for n, t in out.items():
        (AUS / n).write_text(t, encoding='utf-8')
        print(f'{n}  {len(t.encode("utf-8"))} Byte  md5 {md5(t)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
