#!/usr/bin/env python3
"""Einspiel-Pakete für die drei Klasse-7-Expeditionen (7-spielplatz, 7-preisentwicklung, 7-pflasterplatz).

Aufruf:  python3 -I -B tools/expedition_paket.py --pakete [--pruefen]     (ohne --pruefen: Dateien nach tools/tests/aus/ schreiben)
Je Expedition drei Dateien (probe, einspielen, ruecknahme) und für alle drei zusammen ein Freigabe-Satz (expedition_k7_freigabe_*):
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

# ---- ECHTE Werte der Datenbank (nur gelesen, SELECT; Stand 13.12.) ------------------------------------------------------------------------
REAL_FREMD_EXPEDITION = (21, '96d91d4fb3c904acaca10e159aeb714a')   # count und md5(string_agg(schluessel:version:status, ',' order by schluessel)) ohne die drei Schlüssel
REAL_FREMD_AUFGABE = (90, 'a8c2fd10170d6fff70181e4afe8c6664')       # count und md5(string_agg(id:expedition_id:teil:freigegeben, ',' order by id)) der Teile anderer Expeditionen
REAL_BEZUG = {   # thema_schluessel -> (thema_id, einheit_id): best passende Einheit (nicht ersetzt, freigegeben/geprüft zuerst, höchste Version)
    'terme.umformen': (29, 3), 'terme.umformen_teil2': (277, 305), 'messen.flaechen_vielecke': (99, 93), 'bruch.prozent_grundwert': (94, 55),
    'bruch.prozent': (24, 11), 'finanzen.zinsen': (71, 2), 'geometrie.winkelsaetze': (98, 92)}
DREI = ['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz']
LIMIT = 20000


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
-- Bindung: Ausgangszustand an md5 (Datei, Bezugs-Ids, Bestand der übrigen Expeditionen); Fingerabdruck aller Tabellen vor/nach; Schreibprüfung über xmin. Zweiter Lauf: schreibt nichts.
"""

# Fingerabdruck: je Tabelle count|Summe der Zeilen-Hashes (reihenfolgeunabhängig, Löschungen und Änderungen zeigen sich); expedition, aufgabe, expedition_angebot nur ohne die drei Expeditionen
FP = """  v_w_exp := format('where t.schluessel <> all(%L)', v_drei);
  v_w_auf := format('where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = any(%L))', v_drei);
  v_w_ang := format('where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = any(%L))', v_drei);
  v_sql_fp := format($q$select jsonb_object_agg(c.relname, (xpath('/row/c/text()', query_to_xml(format('select count(*)||%%L||coalesce(sum(hashtextextended(t::text, 0)::numeric), 0) as c from schule.%%I t %%s',
      '|', c.relname, case c.relname when 'expedition' then %L when 'aufgabe' then %L when 'expedition_angebot' then %L else '' end), false, true, '')))[1]::text)
      from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r'$q$, v_w_exp, v_w_auf, v_w_ang);
"""
FP_VOR = "  execute v_sql_fp into v_fp_vor;\n"
FP_NACH = """  execute v_sql_fp into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg(k, ', ') from (select k from jsonb_object_keys(v_fp_vor) k where v_fp_vor->k is distinct from v_fp_nach->k) q)); end if;
"""
FREMD = """  select count(*), md5(coalesce(string_agg(schluessel || ':' || version || ':' || status, ',' order by schluessel), '')) into cnt, v_h from schule.expedition where schluessel <> all(v_drei);
  if cnt::text || '|' || v_h is distinct from v_fremd_x then v_f := v_f || format('übrige Expeditionen: Paket erwartet %s, Datenbank liefert %s', v_fremd_x, cnt::text || '|' || v_h); end if;
  select count(*), md5(coalesce(string_agg(a.id || ':' || a.expedition_id || ':' || a.teil || ':' || a.freigegeben, ',' order by a.id), '')) into cnt, v_h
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
# Verweise von außen auf die Expedition oder ihre Teile (aus pg_constraint, daher auch künftige Tabellen): jeder Treffer bricht die Rücknahme ab
# (nur expedition_angebot wird mitgelöscht: abgeleitete Angebotszeile, kein Lernstand)
KINDER = """    select array_agg(a.id) into v_aids from schule.aufgabe a where a.expedition_id = v_id;
    for z in select quote_ident(n.nspname) || '.' || quote_ident(cl.relname) tab, quote_ident(at.attname) col, c.confrelid = 'schule.aufgabe'::regclass ist_aufgabe, cl.relname rel
               from pg_constraint c join pg_class cl on cl.oid = c.conrelid join pg_namespace n on n.oid = cl.relnamespace join pg_attribute at on at.attrelid = c.conrelid and at.attnum = c.conkey[1]
              where c.contype = 'f' and c.confrelid in ('schule.aufgabe'::regclass, 'schule.expedition'::regclass) and c.conrelid <> 'schule.aufgabe'::regclass and cl.relname <> 'expedition_angebot' loop
      execute format('select count(*) from %s t where t.%s = any($1)', z.tab, z.col) into cnt using case when z.ist_aufgabe then v_aids else array[v_id] end;
      if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise (Kind hat die Expedition begonnen oder Zeilen hängen dran)', z.rel, z.col, cnt); end if;
    end loop;
    select count(*) into cnt from schule.sterne where grund = 'expedition' and bezug = 'expedition:' || v_id;
    if cnt > 0 then v_f := v_f || format('sterne: %s Buchungen für diese Expedition', cnt); end if;
"""


def ersetze(t, **kw):
    for k, v in kw.items():
        t = t.replace('@@' + k + '@@', str(v))
    assert '@@' not in t, re.findall('@@[A-Z_]+@@', t)
    return t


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
  v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe in share row exclusive mode;
""" + FP + SQL_X + SQL_A + """  -- 1. Datei: Bindung, Bezüge, Soll-Hashes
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
  -- 2. übrige Expeditionen und Teile genau wie erwartet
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
    if v_res->>'teile_neu' is distinct from jsonb_array_length(v_json->'teile')::text or v_res->>'teile_geaendert' <> '0' or v_res->>'teile_gesperrt' <> '0' or v_res->>'status' <> 'entwurf' then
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
  v_f text[] := '{}'; v_xid xid; v_id bigint; v_aids bigint[]; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_zu text; v_n bigint; v_angebote bigint := 0;
  v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot in share row exclusive mode;
""" + FP + SQL_X + SQL_A + FREMD + """  select id into v_id from schule.expedition where schluessel = v_key;
  if v_id is null then v_zu := 'schon_zurueck';
  else
    v_zu := 'da';
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is distinct from v_sa or v_x is distinct from v_sx || ':1' then
      v_f := v_f || format('Zustand: %s (id %s) ist nicht der eingespielte Entwurf (Kopf %s, Teile %s; erwartet %s:1, %s). Freigabe zuerst zurücknehmen oder Inhalt wurde geändert', v_key, v_id, v_x, v_a, v_sx, v_sa); end if;
""" + KINDER + """  end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 RÜCKNAHME ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
""" + FP_VOR + """  if v_zu = 'da' then
    delete from schule.expedition_angebot where expedition_id = v_id;
    get diagnostics v_angebote = row_count;
    delete from schule.aufgabe where expedition_id = v_id;
    get diagnostics v_n = row_count;
    if v_n <> v_teile then v_f := v_f || format('%s Teile gelöscht, erwartet %s', v_n, v_teile); end if;
    delete from schule.expedition where id = v_id;
  end if;
  if exists (select 1 from schule.expedition where schluessel = v_key) or exists (select 1 from schule.aufgabe where expedition_id = v_id) then v_f := v_f || 'Expedition oder Teile noch da'; end if;
""" + FP_NACH + """  if array_length(v_f, 1) > 0 then raise exception 'K7 RÜCKNAHME ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('expedition', v_key, 'zustand_vorher', v_zu, 'teile_geloescht', coalesce(v_n, 0), 'angebote_geloescht', v_angebote, 'fehler', 0);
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
  v_f text[] := '{}'; v_xid xid; v_id bigint; v_ids bigint[] := '{}'; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_zu text; v_n bigint := 0;
  v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_audit jsonb := '{}'; v_bericht jsonb := '[]'; v_neu int := 0;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe in share row exclusive mode;
""" + FP + SQL_X + SQL_A.replace('where expedition_id = $1$q$', 'where expedition_id = $1$q$') + """  -- Bindung: die drei Entwürfe sind genau die eingespielten (Kopf- und Teile-Hash), die Bezugs-Einheiten freigegeben, die übrigen Expeditionen wie erwartet
  for z in select x->>'key' k, x->>'sx_e' sx_e, x->>'sx_f' sx_f, x->>'sa' sa, x->'themen' themen from jsonb_array_elements(v_t) x order by 1 loop
    select id into v_id from schule.expedition where schluessel = z.k;
    if v_id is null then v_f := v_f || format('%s: Expedition fehlt (zuerst das Einspiel-Paket)', z.k); continue; end if;
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is distinct from z.sa then v_f := v_f || format('%s: Teile weichen ab (Teile %s, erwartet %s)', z.k, v_a, z.sa); end if;
    if v_x = z.sx_e || ':1' then v_ids := v_ids || v_id; v_neu := v_neu + 1;
    elsif v_x is distinct from z.sx_f || ':1' then v_f := v_f || format('%s: Kopf weicht ab (%s, erwartet %s:1 oder %s:1)', z.k, v_x, z.sx_e, z.sx_f); end if;
    for tab in select jsonb_array_elements_text(z.themen) loop
      if not exists (select 1 from schule.einheit e join schule.thema th on th.id = e.thema_id where th.schluessel = tab and e.status = 'freigegeben') then
        v_f := v_f || format('%s: Bezug-Thema %s hat keine freigegebene Einheit', z.k, tab); end if;
    end loop;
  end loop;
""" + FREMD + """  if array_length(v_f, 1) > 0 then raise exception 'K7 FREIGABE ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
""" + FP_VOR + """  if v_neu > 0 then
    update schule.expedition set status = 'freigegeben' where id = any(v_ids) and status = 'entwurf';
    get diagnostics v_n = row_count;
    if v_n <> v_neu then v_f := v_f || format('%s Zeilen freigegeben, erwartet %s', v_n, v_neu); end if;
  end if;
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
  v_f text[] := '{}'; v_xid xid; v_id bigint; v_aids bigint[]; v_ids bigint[] := '{}'; z record; tab text; cnt bigint; v_h text; v_x text; v_a text; v_n bigint := 0; v_neu int := 0; v_angebote bigint := 0;
  v_fp_vor jsonb; v_fp_nach jsonb; v_sql_fp text; v_sql_x text; v_sql_a text; v_w_exp text; v_w_auf text; v_w_ang text; v_audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  lock table schule.expedition, schule.aufgabe, schule.expedition_angebot in share row exclusive mode;
""" + FP + SQL_X + SQL_A + """  for z in select x->>'key' k, x->>'sx_e' sx_e, x->>'sx_f' sx_f, x->>'sa' sa from jsonb_array_elements(v_t) x order by 1 loop
    select id into v_id from schule.expedition where schluessel = z.k;
    if v_id is null then v_f := v_f || format('%s: Expedition fehlt', z.k); continue; end if;
    execute v_sql_x into v_x using v_id; execute v_sql_a into v_a using v_id;
    if v_a is distinct from z.sa then v_f := v_f || format('%s: Teile weichen ab', z.k); end if;
    if v_x = z.sx_f || ':1' then v_ids := v_ids || v_id; v_neu := v_neu + 1;
""" + KINDER.replace('\n    ', '\n      ').replace('    select array_agg', '      select array_agg', 1) + """    elsif v_x is distinct from z.sx_e || ':1' then v_f := v_f || format('%s: Kopf weicht ab (%s)', z.k, v_x); end if;
  end loop;
""" + FREMD + """  if array_length(v_f, 1) > 0 then raise exception 'K7 FREIGABE-RÜCKNAHME ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
""" + FP_VOR + """  if v_neu > 0 then
    delete from schule.expedition_angebot where expedition_id = any(v_ids);
    get diagnostics v_angebote = row_count;
    update schule.expedition set status = 'entwurf' where id = any(v_ids) and status = 'freigegeben';
    get diagnostics v_n = row_count;
    if v_n <> v_neu then v_f := v_f || format('%s Zeilen zurückgesetzt, erwartet %s', v_n, v_neu); end if;
  end if;
  for z in select x->>'key' k, x->>'sx_e' sx_e from jsonb_array_elements(v_t) x loop
    execute v_sql_x into v_x using (select id from schule.expedition where schluessel = z.k);
    if v_x is distinct from z.sx_e || ':1' then v_f := v_f || format('%s: Endzustand Kopf %s, erwartet %s:1', z.k, v_x, z.sx_e); end if;
  end loop;
""" + FP_NACH + AUDIT + """  if v_audit is distinct from (case when v_neu > 0 then jsonb_build_object('expedition', v_neu) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur expedition: %s Zeilen)', v_audit, v_neu); end if;
  if array_length(v_f, 1) > 0 then raise exception 'K7 FREIGABE-RÜCKNAHME ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zurueckgesetzt', v_neu, 'angebote_geloescht', v_angebote, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (K7 Freigabe-Rücknahme): alles zurückgerollt, nichts zurückgesetzt. Bericht: %', v_bericht::text; end if;
  raise notice 'K7 Freigabe zurückgenommen: %', v_bericht::text;
end $kx$;
"""


def dname(base, art, probe):
    """probe/einspielen für das Einspielen, ruecknahme_probe/ruecknahme für die Rücknahme."""
    return f'{base}_' + (('ruecknahme_probe' if art == 'ruecknahme' else 'probe') if probe else art)


def pakete():
    out = {}
    fx = '%d|%s' % REAL_FREMD_EXPEDITION
    fa = '%d|%s' % REAL_FREMD_AUFGABE
    S = {k: soll(k) for k in DREI}
    for k in DREI:
        s = S[k]
        name = 'expedition_k7_' + k.split('-', 1)[1]
        for art, tpl in (('einspielen', IMPORT), ('ruecknahme', RUECK)):
            for probe in (True, False):
                t = tpl.replace('@@WAS@@', f'{s["titel"]} ({k}), ' + ('einspielen als Entwurf' if art == 'einspielen' else 'Rücknahme des Entwurfs'))
                t = ersetze(t, PROBE='true' if probe else 'false', KEY=k, MJSON=s['m_json'], SXE=s['sx_e'], SA=s['sa'], FX=fx, FA=fa, N=s['n'],
                            BEZ=kompakt(s['bez']) if '@@BEZ@@' in t else '', JSON=s['json'] if '@@JSON@@' in t else '')
                out[dname(name, art, probe) + '.sql'] = t
    tab = kompakt([{'key': k, 'sx_e': S[k]['sx_e'], 'sx_f': S[k]['sx_f'], 'sa': S[k]['sa'], 'themen': sorted({v['thema_schluessel'] for v in lade(k)['voraussetzungen']})} for k in DREI])
    for art, tpl, was in (('einspielen', FREIGABE, 'Freigabe (Status entwurf -> freigegeben)'), ('ruecknahme', FREI_RUECK, 'Rücknahme der Freigabe (Status freigegeben -> entwurf)')):
        for probe in (True, False):
            t = ersetze(tpl.replace('@@WAS@@', was), PROBE='true' if probe else 'false', TAB=tab, FX=fx, FA=fa)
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
    if '--pakete' not in a:
        print(__doc__); return 2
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
