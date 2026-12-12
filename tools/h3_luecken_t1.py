#!/usr/bin/env python3
"""H3-Lücken, Tranche 1: Etappe `aufteilen` (Im Verhältnis aufteilen) aus dem Entwurf groessen.verhaeltnisse in die freigegebene Einheit 9 (bruch.brueche).

Drei Paketarten (je Datei EINE do-Anweisung, unter 20 KB), Reihenfolge: AUFG-A und AUFG-B (beliebig), dann RF, dann ETAPPE.
  AUFG   34 freigegebene (A = 22 Übungen, B = 12 Bonus/Test/Korrektur/Sicherung) Aufgaben der Entwurfs-Etappe in Einheit 9 (variante_gruppe/teilfaehigkeit = aufteilen); ohne Etappe im Inhalt bleiben sie ungenutzt.
  RF     Regel (aufgabe_regel, alle 34 Aufgaben) und Fehlbilder (aufgabe_fehlbild, Übungen) der Aufgaben.
  ETAPPE Etappe in schule.einheit.inhalt (nach gleichwertig; PFLICHT), Kann-Satz (etappe_text), Stadt (reise_stadt, Platz = Etappen-Nr.).
Rücknahme: erst ETAPPE, dann RF, dann AUFG.
Erzeugt tools/tests/aus/h3_luecken_t1_{aufg,etappe}_{probe,einspielen,ruecknahme}.sql  (Probe/Einspielen byte-gleich bis auf v_probe).
Aufruf: python3 -I tools/h3_luecken_t1.py [--pruefen]     Themen-Dateien nachziehen: python3 -I tools/h3_luecken_t1.py --themen
"""
import hashlib, json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(W / 'tools/h3_nachweis'))
from jsonb_text import jb  # noqa: E402

AUS = W / 'tools/tests/aus'
E_ID, TH, LAND, ANKER, LZ = 9, 21, 6, 'gleichwertig', 'aufteilen'
M_ALT = '2a405ba7eec76c4086f27b3c3e8f5037'     # md5(inhalt::text) von Einheit 9, gelesen 12.12.2026
TRG_MD5 = '7f3b361b0c80914682b9d399d28a9531'   # Trigger auf aufgabe, einheit, etappe_text, reise_stadt, aufgabe_fehlbild, aufgabe_regel (5 Stück)
QUELLEN9 = {"aufgaben": "Programmgesteuert erzeugt, Lösungen berechnet und nachgerechnet (Claude (Opus), Paket Klasse 6). Keine Schulbuchaufgaben.",
            "begriffe": "Fachbegriffe nach LehrplanPLUS Bayern (Gymnasium, Jahrgangsstufe 6).", "erklaerungen": "Eigene Fassung (Claude), alle Aufgaben programmgeneriert."}
# Platz (reihenfolge) der Entwurfs-Aufgaben: md5(jsonb-Text der Frage)[:6] -> Platz; 5 in der Datenbank gesperrte (39-42, 54) fehlen absichtlich
PLATZ = dict(t.split(':') for t in "68d8fe:37 dd278f:38 b55058:43 5da431:44 dab630:45 5f963b:46 4a6c63:47 988296:48 506d5f:49 3c3a66:50 dd671d:51 c1600a:52 66d4f8:53 9baf10:103 c73c76:207 b89d08:208 3e2aaa:209 13a9b0:313 155076:314 7ffd1a:315 94c5d8:316 32d5d1:317 d0864b:318 bff167:344 64ed9d:345 b55c76:379 489d3d:380 ac645c:381 594058:382 84864f:383 bdb16b:384 adfeb0:385 601a81:386 4a1afb:387".split())
GESPERRT = {'d6cb26', '0cbd5a', '296660', 'a01657', '724eab'}
KANN = 'eine Gesamtmenge im Verhältnis aufteilen, zum Beispiel 110 im Verhältnis 7 : 4'   # abgeleitet aus Regel und Aufgabe 37 des Entwurfs; Wortlaut bitte lesen
STADT = {'name': 'Oldenburg', 'b': 53.14118, 'l': 8.21467, 'g': 2857458, 'gn': 'Oldenburg'}   # GeoNames-Nr. 2857458 laut zwei Web-Quellen (henze-digital, ikmk.smb.museum) und Koordinaten laut pmb.acdh.oeaw.ac.at; nicht direkt bei geonames.org abgerufen
TF = {"k": LZ, "text": "Im Verhältnis aufteilen", "lernziele": [LZ]}
TABS = ['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung',
        'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel',
        'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe']
md5 = lambda s: hashlib.md5(s.encode('utf-8')).hexdigest()
REGEL = 'rr.verhaeltnis'   # Hauptregel der Etappe (wie Lernkarte verhaeltnis in groessen.proportional); weitere Regel id.verhaeltnisse.wert_fuer_eins nur in der Lernkarten-Datei


def fb_daten():
    """Fehlbilder (Platz, nr, art, luecke, wert, text) aus tools/h3_nachweis/fb_t1.py; geprüft mit regelbezug_sql.fehlbilder"""
    sys.path.insert(0, str(W / 'tools'))
    import fb_t1
    return sorted(fb_t1.zeilen(), key=lambda x: (x[0], x[1]))


def fb_hash(z):
    return md5(';'.join('%d|%d|%s|%s|%s|%s|~|~' % (p, n, a, '~' if l is None else l, w, t) for p, n, a, l, w, t in z))


def daten():
    d = json.loads((W / 'inhalte/themen/groessen.verhaeltnisse.json').read_text(encoding='utf-8'))
    rows = []
    for a in d['aufgaben']:
        if a['l'] != LZ: continue
        k = md5(jb(a['f']))[:6]
        if k in GESPERRT: continue
        r = {'r': int(PLATZ[k]), 'p': a['p'], 's': a['s'], 'y': a['y'], 'f': a['f'], 'o': a['o'], 'w': a['w']}
        if a.get('g'): r['g'] = a['g']
        if a.get('h') is not None: r['h'] = a['h']
        if 'a' in a: r['a'] = a['a']
        rows.append(r)
    rows.sort(key=lambda r: r['r'])
    et = [e for e in d['inhalt']['etappen'] if e['lernziel'] == LZ][0]
    return rows, et


def agg(rows):
    col = lambda f: md5(','.join(sorted(md5(f(x)) for x in rows)))
    return {'f': col(lambda x: jb(x['f'])), 'a': col(lambda x: jb(x['a']) if 'a' in x else '~'), 'o': col(lambda x: jb(x['o'])),
            'h': col(lambda x: x.get('h', '~')), 'w': col(lambda x: x['w'])}


def inhalt_neu(alt, et):
    n = json.loads(json.dumps(alt)); ets = n['etappen']
    i = [e['lernziel'] for e in ets].index(ANKER)
    ets.insert(i + 1, et)
    for ab in n['abschnitte']:
        if ANKER in ab['lernziele']: ab['lernziele'].insert(ab['lernziele'].index(ANKER) + 1, LZ)
    n['teilfaehigkeiten'].append(TF)
    n['bewertung']['lernziele_pflicht'].append(LZ)   # Entscheidung 12.12.: Pflicht-Etappe (nicht Vertiefung)
    return n


def inhalt_alt():
    d = json.loads((W / 'inhalte/themen/bruch.brueche.json').read_text(encoding='utf-8'))['inhalt']
    d['quellen'] = QUELLEN9   # Stand der Datenbank (die Datei hat quellen.aufgaben noch nicht)
    # nach --themen steht die Etappe schon in der Datei: für den Vorzustand der Datenbank wieder herausnehmen (Umkehrung von inhalt_neu)
    d['etappen'] = [e for e in d['etappen'] if e['lernziel'] != LZ]
    for ab in d['abschnitte']: ab['lernziele'] = [l for l in ab['lernziele'] if l != LZ]
    d['teilfaehigkeiten'] = [t for t in d['teilfaehigkeiten'] if t['k'] != LZ]
    d['bewertung']['lernziele_pflicht'] = [l for l in d['bewertung']['lernziele_pflicht'] if l != LZ]
    return d


PRED = """a.thema_id = 21 and a.art = (case x->>'p' when 'uebung' then 'uebung' when 'bonus' then 'uebung' when 'test' then 'blocktest' else 'nachtest' end)
       and a.stufe = (x->>'s')::smallint and a.antworttyp = x->>'y' and a.frage = x->'f' and a.antworten is not distinct from (x->'a') and a.loesung = x->'o'
       and a.tipp is not distinct from (x->>'h') and a.loesungsweg is not distinct from (x->>'w') and a.punkte_max = 1 and a.reihenfolge = (x->>'r')::int
       and a.pool = x->>'p' and a.freigegeben and a.typ is not distinct from (x->>'g') and a.form is null and a.zaehlt is null and a.expedition_id is null and a.teil is null
       and a.variante_gruppe = 'aufteilen' and a.teilfaehigkeit = 'aufteilen'"""

# Fingerabdruck aller Tabellen (je Zeile md5, sortiert nach md5; reine Löschungen fallen auf); $1 = auszuschließende neue Aufgaben-IDs, $2 = auszuschließende Stadt-ID
FPSQL = """
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)',
              case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'')::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '|',
              case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'')::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '', t.n,
              case t.n when 'aufgabe' then ' where x.id <> all($1)' when 'reise_stadt' then ' where x.id <> all($2)' when 'etappe_text' then ' where (x.thema_id, x.lernziel) is distinct from (21, ''aufteilen'')' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';"""

KOPF = """-- H3-Lücken Tranche 1 ({paket}) – Probe oder Einspielen oder Rücknahme (Zeile v_probe / Dateiname): {was}
-- Erzeugt von tools/h3_luecken_t1.py (nicht von Hand ändern). Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Nur mit ausdrücklichem Satz des Projektleiters/Nutzers einspielen.
-- Probe (v_probe = true, rollt ALLES zurück) und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: nichts schreiben. Nicht schreiben, solange ein Kind lernt (Fingerabdrücke -> sonst Abbruch, einfach wiederholen).
-- Reihenfolge: AUFG (A, B) -> RF -> ETAPPE; Rücknahme: ETAPPE -> RF -> AUFG. Danach: python3 -I tools/h3_luecken_t1.py --themen (Themen-Dateien nachziehen).
"""
VORBED = """  if to_regclass('schule.aufgabe') is null or to_regclass('schule.einheit') is null or to_regclass('schule.etappe_text') is null or to_regclass('schule.reise_stadt') is null
     or to_regclass('schule.reise_land') is null then raise exception '{T} ABBRUCH – nichts geändert: Tabelle fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || pg_get_triggerdef(t.oid), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal
         and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel')) is distinct from '{TRG}' then
    raise exception '{T} ABBRUCH – nichts geändert: Trigger auf aufgabe/einheit/etappe_text/reise_stadt/Regelbezug nicht wie bei der Prüfung (Nebenwirkungen unbekannt)'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[9]::bigint[] then raise exception '{T} ABBRUCH – nichts geändert: Thema 21 hat nicht genau die Einheit 9 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 9 for no key update;   -- sperren; ID-Menge danach noch einmal
  if array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception '{T} ABBRUCH – nichts geändert: Ziel-Einheiten nach dem Sperren andere als vorher'; end if;
  v_vor := to_jsonb(v_row);"""

AUDIT = """  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;"""


def aufg(mode, rows, teil):
    probe = mode == 'probe'
    T = 'H3-T1-AUFG' + teil
    SEL = "a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen') and a.pool " + ('=' if teil == 'A' else '<>') + " 'uebung'"
    SEL2 = "a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool " + ('=' if teil == 'A' else '<>') + " 'uebung'"
    a = agg(rows); dj = json.dumps(rows, ensure_ascii=False, separators=(',', ':'))
    decl = f"""do $h3a$
declare
  v_probe boolean := {'true' if probe else 'false'};
  v_d constant jsonb := $h3j$${dj}$h3j$::jsonb;
  v_agg constant jsonb := '{json.dumps(a)}'::jsonb;
  v_tabs constant text[] := array[{', '.join("'" + t + "'" for t in TABS)}];
  v_f text[] := '{{}}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_neu bigint[] := '{{}}';
  v_audit jsonb := '{{}}'; r record; x jsonb; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist jsonb; v_b jsonb; v_aw boolean;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
""".replace('${dj}', '$' + 'h3j$' + dj) if False else None
    # (einfacher als Format-Verschachtelung: Kopf zusammensetzen)
    decl = ("do $h3a$\ndeclare\n  v_probe boolean := " + ('true' if probe else 'false') + ";\n  v_d constant jsonb := $h3j$" + dj + "$h3j$::jsonb;\n  v_agg constant jsonb := '" + json.dumps(a) + "'::jsonb;\n"
            "  v_tabs constant text[] := array[" + ', '.join("'" + t + "'" for t in TABS) + "];\n"
            "  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_neu bigint[] := '{}';\n"
            "  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist jsonb;\n"
            "begin\n  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);\n  v_xid := pg_current_xact_id()::xid;\n")
    vorb = VORBED.format(T=T, TRG=TRG_MD5)
    if mode == 'ruecknahme':
        body = f"""
  -- 1. Zustand: alle {len(rows)} Aufgaben des Pakets unverändert da (neu), keine (schon zurückgenommen), sonst Abbruch
  select count(*) into v_n from schule.aufgabe a where {SEL};
  if v_n = 0 then raise notice '{T} Rücknahme: schon zurückgenommen, nichts geändert'; v_z := 'alt';
  elsif v_n <> jsonb_array_length(v_d) then raise exception '{T} ABBRUCH – nichts geändert: % Aufgaben statt 0 oder {len(rows)}', v_n;
  else
    select count(*) into v_n from jsonb_array_elements(v_d) x join schule.aufgabe a on a.einheit_id = 9 and {PRED};
    if v_n <> jsonb_array_length(v_d) then raise exception '{T} ABBRUCH – nichts geändert: nur % von {len(rows)} Aufgaben unverändert (Rücknahme nur im Eingespielt-Zustand)', v_n; end if;
    v_z := 'neu';
  end if;
  if exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'aufteilen') then
    raise exception '{T} ABBRUCH – nichts geändert: Etappe aufteilen steht noch im Inhalt (erst Rücknahme H3-T1-ETAPPE)'; end if;
  v_neu := array(select a.id from schule.aufgabe a where {SEL2} order by a.id);
  -- Hängt Kinder-/Test-/Rückmelde-Zeug an den Aufgaben? Dann gesperrt statt gelöscht.
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name <> 'aufgabe' loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_neu;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\\m(' || array_to_string(v_neu, '|') || ')\\M') and cardinality(v_neu) > 0) then
    v_f := v_f || 'testsitzung: Aufgaben-IDs in einer Sitzung'; end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
{FPSQL}
  execute v_sql into v_fp_vor using v_neu, '{{}}'::bigint[];
  if v_z = 'neu' then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 9; end if;   -- aufgabe_schutz: freigegebene Einheit nur kurz
    delete from schule.aufgabe where id = any(v_neu) and einheit_id = 9;
    get diagnostics v_n = row_count;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 9; end if;
    if v_n <> jsonb_array_length(v_d) then v_f := v_f || format('%s statt {len(rows)} Aufgaben gelöscht', v_n); end if;
  end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_nach is distinct from v_vor then v_f := v_f || 'Einheitszeile 9 verändert'; end if;
  execute v_sql into v_fp_nach using '{{}}'::bigint[], '{{}}'::bigint[];
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur die Aufgaben des Pakets entfernen)'; end if;
  if exists (select 1 from schule.aufgabe a where {SEL}) then v_f := v_f || 'Aufgaben noch da'; end if;
{AUDIT}
  if v_audit is distinct from (case when v_z = 'neu' then jsonb_build_object('einheit', 1) else '{{}}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'geloescht', case when v_z = 'neu' then jsonb_array_length(v_d) else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{T} Rücknahme fertig: %', v_bericht::text;
end $h3a$;
"""
        kopf = KOPF.format(paket='AUFG', art='Rücknahme' if not probe else 'Probe der Rücknahme', was=f'löscht die {len(rows)} Aufgaben der Etappe aufteilen aus Einheit 9 (nur wenn unverändert und ohne Kinder-/Test-Verweise)')
        return kopf + decl + vorb + body
    body = f"""
  if exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'aufteilen') and (select count(*) from schule.aufgabe a where {SEL}) = 0 then
    raise exception '{T} ABBRUCH – nichts geändert: Etappe aufteilen steht schon im Inhalt, aber keine Aufgaben (falsche Reihenfolge/Teilstand)'; end if;
  -- 1. Zustand: 0 Aufgaben (alt) oder genau die {len(rows)} des Pakets (neu), sonst Abbruch
  select count(*) into v_n from schule.aufgabe a where {SEL};
  if v_n = 0 then v_z := 'alt';
  elsif v_n = jsonb_array_length(v_d) then
    select count(*) into v_n from jsonb_array_elements(v_d) x join schule.aufgabe a on a.einheit_id = 9 and {PRED};
    if v_n <> jsonb_array_length(v_d) then raise exception '{T} ABBRUCH – nichts geändert: Aufgaben der Etappe aufteilen vorhanden, aber nicht gleich dem Paket (nur % von {len(rows)})', v_n; end if;
    v_z := 'neu'; v_neu := array(select a.id from schule.aufgabe a where {SEL2} order by a.id);
  else raise exception '{T} ABBRUCH – nichts geändert: % Aufgaben der Etappe aufteilen (erwartet 0 oder {len(rows)})', v_n; end if;
  -- 2. Fingerabdruck vorher
{FPSQL}
  execute v_sql into v_fp_vor using v_neu, '{{}}'::bigint[];
  -- 3. Einspielen
  if v_z = 'alt' then
    with ins as (insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, punkte_max, reihenfolge, pool, freigegeben, typ, form, zaehlt)
      select 9, 21, 'aufteilen', case x->>'p' when 'uebung' then 'uebung' when 'bonus' then 'uebung' when 'test' then 'blocktest' else 'nachtest' end, (x->>'s')::smallint, 'aufteilen', x->>'y', x->'f', x->'a', x->'o',
             x->>'h', x->>'w', 1, (x->>'r')::int, x->>'p', true, x->>'g', null, null from jsonb_array_elements(v_d) x order by (x->>'r')::int returning id)
    select array_agg(id) into v_neu from ins;
  end if;
  -- 4. Selbstprüfung
  select count(*) into v_n from jsonb_array_elements(v_d) x join schule.aufgabe a on a.einheit_id = 9 and {PRED};
  if v_n <> jsonb_array_length(v_d) or (select count(*) from schule.aufgabe a where {SEL}) <> jsonb_array_length(v_d) then
    v_f := v_f || format('nur %s von {len(rows)} Aufgaben wie im Paket', v_n); end if;
  select jsonb_build_object('f', md5(string_agg(md5(a.frage::text), ',' order by md5(a.frage::text))), 'a', md5(string_agg(md5(coalesce(a.antworten::text, '~')), ',' order by md5(coalesce(a.antworten::text, '~')))),
         'o', md5(string_agg(md5(a.loesung::text), ',' order by md5(a.loesung::text))), 'h', md5(string_agg(md5(coalesce(a.tipp, '~')), ',' order by md5(coalesce(a.tipp, '~')))),
         'w', md5(string_agg(md5(coalesce(a.loesungsweg, '~')), ',' order by md5(coalesce(a.loesungsweg, '~'))))) into v_ist
    from schule.aufgabe a where {SEL2};
  if v_ist is distinct from v_agg then v_f := v_f || format('Inhalts-Fingerabdrücke der Aufgaben weichen ab: %s', v_ist); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_nach is distinct from v_vor then v_f := v_f || 'Einheitszeile 9 verändert'; end if;
  execute v_sql into v_fp_nach using v_neu, '{{}}'::bigint[];
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s von {len(TABS)})', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
{AUDIT}
  if v_audit is distinct from (case when v_z = 'alt' then jsonb_build_object('aufgabe', jsonb_array_length(v_d)) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur aufgabe)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'aufgaben', jsonb_array_length(v_d), 'schreibzeilen_je_tabelle', v_audit,
    'je_pool', (select jsonb_object_agg(pool, n) from (select a.pool, count(*) n from schule.aufgabe a where {SEL2} group by 1) q), 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden ({T}): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice '{T} eingespielt: %', v_bericht::text;
end $h3a$;
"""
    kopf = KOPF.format(paket='AUFG', art='Probe' if probe else 'Einspielen', was=f'{len(rows)} freigegebene Aufgaben der Entwurfs-Etappe aufteilen in Einheit 9 (bruch.brueche); Plätze wie im Entwurf')
    return kopf + decl + vorb + body


def etappe(mode, rows, et):
    probe = mode == 'probe'; T = 'H3-T1-ETAPPE'
    alt = inhalt_alt(); neu = inhalt_neu(alt, et)
    assert md5(jb(alt)) == M_ALT
    m_neu = md5(jb(neu)); a = agg(rows)
    X = {'et': et, 'tf': TF, 'kann': KANN, 'stadt': STADT}
    xj = json.dumps(X, ensure_ascii=False, separators=(',', ':'))
    decl = ("do $h3e$\ndeclare\n  v_probe boolean := " + ('true' if probe else 'false') + ";\n  v_x constant jsonb := $h3j$" + xj + "$h3j$::jsonb;\n"
            f"  v_agg constant jsonb := '{json.dumps(a)}'::jsonb; v_m_alt constant text := '{M_ALT}'; v_m_neu constant text := '{m_neu}'; v_n_auf constant int := {len(rows)};\n"
            "  v_tabs constant text[] := array[" + ', '.join("'" + t + "'" for t in TABS) + "];\n"
            "  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_audit jsonb := '{}'; r record;\n"
            "  tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist jsonb; v_b jsonb; v_a schule.aufgabe; v_inh jsonb; v_ist_h text; v_pos int; v_land bigint[]; v_st_ids bigint[]; v_st_id bigint; v_nst bigint; v_nsh int;\n"
            "begin\n  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);\n  v_xid := pg_current_xact_id()::xid;\n")
    vorb = VORBED.format(T=T, TRG=TRG_MD5)
    auf_check = f"""  -- Aufgaben da? (genau die {len(rows)} des Pakets AUFG)
  select count(*), jsonb_build_object('f', md5(string_agg(md5(a.frage::text), ',' order by md5(a.frage::text))), 'a', md5(string_agg(md5(coalesce(a.antworten::text, '~')), ',' order by md5(coalesce(a.antworten::text, '~')))),
         'o', md5(string_agg(md5(a.loesung::text), ',' order by md5(a.loesung::text))), 'h', md5(string_agg(md5(coalesce(a.tipp, '~')), ',' order by md5(coalesce(a.tipp, '~')))),
         'w', md5(string_agg(md5(coalesce(a.loesungsweg, '~')), ',' order by md5(coalesce(a.loesungsweg, '~'))))) into v_n, v_ist
    from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.freigegeben;
  if v_n <> v_n_auf or v_ist is distinct from v_agg then raise exception '{T} ABBRUCH – nichts geändert: die {len(rows)} Aufgaben des Pakets AUFG fehlen oder weichen ab (% da)', v_n; end if;
"""
    land_check = f"""  v_land := array(select l.id from schule.reise_land l where l.thema_id = 21 and l.art = 'flug' order by l.id);
  if v_land is distinct from array[6]::bigint[] then raise exception '{T} ABBRUCH – nichts geändert: Reise-Land von Thema 21 nicht eindeutig (%)', v_land; end if;
  perform 1 from schule.reise_stadt s where s.land_id = 6 order by s.id for update;   -- Städte des Landes sperren
  v_st_ids := array(select s.id from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' order by s.id);
"""
    fbz = fb_daten()
    rf_check = f"""  -- Regel und Fehlbilder da? (Paket RF: Regel bei allen {len(rows)} Aufgaben, {len(fbz)} Fehlbilder)
  select count(*) into v_n from schule.aufgabe_regel rg join schule.aufgabe a on a.id = rg.aufgabe_id where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and rg.regel = '{REGEL}';
  if v_n <> v_n_auf or (select count(*) from schule.aufgabe_regel rg join schule.aufgabe a on a.id = rg.aufgabe_id where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen') <> v_n_auf then
    raise exception '{T} ABBRUCH – nichts geändert: Regel der Aufgaben (Paket RF) fehlt oder weicht ab (% von {len(rows)})', v_n; end if;
  select count(*), md5(string_agg(a.reihenfolge || '|' || f.nr || '|' || f.art || '|' || coalesce(f.luecke::text, '~') || '|' || f.wert || '|' || f.beschreibung || '|' || coalesce(f.fehlbild, '~') || '|' || coalesce(f.regel, '~'), ';' order by a.reihenfolge, f.nr))
    into v_n, v_ist_h from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen';
  if v_n <> {len(fbz)} or v_ist_h is distinct from '{fb_hash(fbz)}' then raise exception '{T} ABBRUCH – nichts geändert: Fehlbilder der Aufgaben (Paket RF) fehlen oder weichen ab (% da)', v_n; end if;
"""
    common_check = auf_check + rf_check + land_check
    if mode == 'ruecknahme':
        body = f"""
{land_check}
  v_z := case when md5(coalesce(v_row.inhalt::text, '')) = v_m_neu then 'neu' when md5(coalesce(v_row.inhalt::text, '')) = v_m_alt then 'alt' else 'fremd' end;
  if v_z = 'fremd' then raise exception '{T} ABBRUCH – nichts geändert: Inhalt von Einheit 9 weder Vorzustand noch Zustand nach dem Paket (md5 %)', md5(coalesce(v_row.inhalt::text, '')); end if;
  if v_z = 'alt' and (exists (select 1 from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen') or exists (select 1 from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen')) then
    raise exception '{T} ABBRUCH – nichts geändert: Inhalt im Vorzustand, aber Stadt oder Kann-Satz noch da (Teilstand)'; end if;
  if v_z = 'neu' then
    for r in select c.table_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
              where c.table_schema = 'schule' and c.column_name = 'lernziel' and c.table_name not in ('etappe_text', 'reise_stadt') loop
      if exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.table_name and c.column_name = 'einheit_id') then
        execute format('select count(*) from schule.%I where einheit_id = 9 and lernziel = ''aufteilen''', r.table_name) into cnt;
        if cnt > 0 then v_f := v_f || format('%s: %s Zeilen zur Etappe aufteilen (Kinderdaten) – Rücknahme gesperrt', r.table_name, cnt); end if; end if;
    end loop;
    if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(v_f, ' | '); end if;
  end if;
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen');
{FPSQL}
  execute v_sql into v_fp_vor using '{{}}'::bigint[], array[coalesce(v_nst, 0)];
  if v_z = 'neu' then
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{{etappen}}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) where q.x->>'lernziel' <> 'aufteilen'));
    v_inh := jsonb_set(v_inh, '{{abschnitte}}', (select jsonb_agg(jsonb_set(ab, '{{lernziele}}', (select coalesce(jsonb_agg(l), '[]') from jsonb_array_elements(ab->'lernziele') l where l#>>'{{}}' <> 'aufteilen')) order by o) from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{{teilfaehigkeiten}}', (select jsonb_agg(q.x order by q.o) from jsonb_array_elements(v_inh->'teilfaehigkeiten') with ordinality q(x, o) where q.x->>'k' <> 'aufteilen'));
    v_inh := jsonb_set(v_inh, '{{bewertung,lernziele_pflicht}}', (select coalesce(jsonb_agg(l order by o), '[]') from jsonb_array_elements(v_inh#>'{{bewertung,lernziele_pflicht}}') with ordinality q(l, o) where l#>>'{{}}' <> 'aufteilen'));
    if md5(v_inh::text) is distinct from v_m_alt then raise exception '{T} ABBRUCH – nichts geändert: zurückgebauter Inhalt ergibt nicht den Vorzustand (md5 %)', md5(v_inh::text); end if;
    if (select count(*) from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen' and s.einheit_id = 9 and s.land_id = 6 and s.art = 'etappe' and s.name = v_x#>>'{{stadt,name}}' and s.geonames_id = (v_x#>>'{{stadt,g}}')::bigint) <> 1
       or (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann' then
      raise exception '{T} ABBRUCH – nichts geändert: Stadt oder Kann-Satz der Etappe nicht wie im Paket'; end if;
    v_pos := (select s.reihenfolge from schule.reise_stadt s where s.id = v_nst);
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 9; end if;
    update schule.einheit set inhalt = v_inh where id = 9;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 9; end if;
    delete from schule.reise_stadt where id = v_nst;
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 6 and art = 'etappe' and reihenfolge > v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 1001 where land_id = 6 and art = 'etappe' and reihenfolge >= 1000;
    delete from schule.etappe_text where thema_id = 21 and lernziel = 'aufteilen';
  end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := v_f || 'Einheitszeile 9 außer inhalt verändert'; end if;
  if md5((v_nach->'inhalt')::text) is distinct from v_m_alt then v_f := v_f || 'Inhalt nicht im Vorzustand'; end if;
  if (select array_agg(s.reihenfolge order by s.reihenfolge) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe') is distinct from (select array_agg(g) from generate_series(1, 14) g) then v_f := v_f || 'Reihenfolge der Städte nicht 1..14'; end if;
  execute v_sql into v_fp_nach using '{{}}'::bigint[], array[0::bigint];
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
{AUDIT}
  if v_audit is distinct from (case when v_z = 'neu' then jsonb_build_object('einheit', 1, 'reise_stadt', (select count(*) from schule.reise_stadt s where s.land_id = 6 and s.reihenfolge >= v_pos)) else '{{}}'::jsonb end) then
    v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{T} Rücknahme fertig: %', v_bericht::text;
end $h3e$;
"""
        kopf = KOPF.format(paket='ETAPPE', art='Rücknahme' if not probe else 'Probe der Rücknahme', was='nimmt Etappe aufteilen aus Einheit 9 heraus, löscht Stadt und Kann-Satz, rückt die Städte nach (Vorzustand md5-gleich)')
        return kopf + decl + vorb + body
    body = f"""
{common_check}
  v_z := case when md5(coalesce(v_row.inhalt::text, '')) = v_m_neu then 'neu' when md5(coalesce(v_row.inhalt::text, '')) = v_m_alt then 'alt' else 'fremd' end;
  if v_z = 'fremd' then raise exception '{T} ABBRUCH – nichts geändert: Inhalt von Einheit 9 weder Vorzustand noch Zustand nach dem Paket (md5 %, NULL = leer)', md5(coalesce(v_row.inhalt::text, '')); end if;
  if v_z = 'alt' and (exists (select 1 from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen') or exists (select 1 from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen')
                      or exists (select 1 from schule.reise_stadt s where s.geonames_id = (v_x#>>'{{stadt,g}}')::bigint)) then
    raise exception '{T} ABBRUCH – nichts geändert: Inhalt im Vorzustand, aber Stadt, Kann-Satz oder GeoNames-Nr. schon vergeben'; end if;
  if v_z = 'neu' and ((select count(*) from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen' and s.geonames_id = (v_x#>>'{{stadt,g}}')::bigint) <> 1
                      or (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann') then
    raise exception '{T} ABBRUCH – nichts geändert: Inhalt schon neu, Stadt oder Kann-Satz aber nicht wie im Paket (Teilstand)'; end if;
  v_nst := (select s.id from schule.reise_stadt s where s.thema_id = 21 and s.lernziel = 'aufteilen');
{FPSQL}
  execute v_sql into v_fp_vor using '{{}}'::bigint[], array[coalesce(v_nst, 0)];
  v_pos := (select o from jsonb_array_elements(v_row.inhalt->'etappen') with ordinality q(x, o) where x->>'lernziel' = 'gleichwertig') + 1;
  v_nsh := (select count(*) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe' and s.reihenfolge >= v_pos);
  if v_z = 'alt' then
    v_inh := v_row.inhalt;
    v_inh := jsonb_set(v_inh, '{{etappen}}', (select jsonb_agg(q.x order by q.k) from (select x, o * 2 k from jsonb_array_elements(v_inh->'etappen') with ordinality q(x, o) union all select v_x->'et', (v_pos - 1) * 2 + 1) q));
    v_inh := jsonb_set(v_inh, '{{abschnitte}}', (select jsonb_agg(case when ab->'lernziele' ? 'gleichwertig' and not ab->'lernziele' ? 'aufteilen'
        then jsonb_set(ab, '{{lernziele}}', (select jsonb_agg(l order by k) from (select l, o * 2 k from jsonb_array_elements(ab->'lernziele') with ordinality q2(l, o) union all select to_jsonb('aufteilen'::text), (select o * 2 + 1 from jsonb_array_elements_text(ab->'lernziele') with ordinality q3(l, o) where l = 'gleichwertig')) z)) else ab end order by o)
        from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
    v_inh := jsonb_set(v_inh, '{{teilfaehigkeiten}}', (v_inh->'teilfaehigkeiten') || jsonb_build_array(v_x->'tf'));
    v_inh := jsonb_set(v_inh, '{{bewertung,lernziele_pflicht}}', (v_inh#>'{{bewertung,lernziele_pflicht}}') || to_jsonb('aufteilen'::text));
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 9; end if;   -- einheit_schutz: nur für diesen Schritt
    update schule.einheit set inhalt = v_inh where id = 9;
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 9; end if;
    insert into schule.etappe_text (thema_id, lernziel, kann, geaendert_am) values (21, 'aufteilen', v_x->>'kann', now());
    update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = 6 and art = 'etappe' and reihenfolge >= v_pos;
    update schule.reise_stadt set reihenfolge = reihenfolge - 999 where land_id = 6 and art = 'etappe' and reihenfolge >= 1000;
    insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag)
      values ('etappe', 6, 21, 9, 'aufteilen', v_x#>>'{{stadt,name}}', (v_x#>>'{{stadt,b}}')::numeric, (v_x#>>'{{stadt,l}}')::numeric, (v_x#>>'{{stadt,g}}')::bigint, v_x#>>'{{stadt,gn}}', v_pos, null)
      returning id into v_st_id;
  else v_st_id := v_nst; end if;
  -- 4. Selbstprüfung
  -- Hausregel (aufgaben-vorgaben.md): Stufe 1 >= 4 aus 2 Typen, Stufe 2 >= 6 aus 3, Stufe 3 >= 8 aus 4 (Pool uebung); Test 1, Korrektur 3, Sicherung 6
  for r in select s, count(*) n, count(distinct coalesce(a.typ, '-')) t from generate_series(1, 3) s left join schule.aufgabe a on a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool = 'uebung' and a.stufe = s group by s loop
    if r.n < (array[4, 6, 8])[r.s] or r.t < (array[2, 3, 4])[r.s] then v_f := v_f || format('Hausregel Stufe %s verfehlt (% Aufgaben, % Typen)', r.s, r.n, r.t); end if;
  end loop;
  if (select count(*) from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool = 'test') <> 1
     or (select count(*) from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool = 'korrektur') <> 3
     or (select count(*) from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool = 'sicherung') <> 6 then v_f := v_f || 'Hausregel Test/Korrektur/Sicherung verfehlt'; end if;
  -- Lösung wird von der App-Bewertung als richtig gewertet (nur wenn die Funktion da ist)
  if to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is not null then
    for v_a in select a.* from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' order by a.id loop
      v_b := case v_a.antworttyp when 'zahl' then jsonb_build_object('wert', replace(v_a.loesung->>'wert', '.', ','))
                               when 'auswahl' then jsonb_build_object('index', v_a.loesung->'index')
                               when 'luecken' then jsonb_build_object('werte', v_a.loesung->'werte') end;
      if not coalesce((schule.antwort_bewerten(v_a, v_b)->>'richtig')::boolean, false) then v_f := v_f || format('Aufgabe %s: Lösung wird nicht als richtig bewertet', v_a.id); end if;
    end loop;
  end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := v_f || 'Einheitszeile 9 außer inhalt verändert'; end if;
  if md5((v_nach->'inhalt')::text) is distinct from v_m_neu then v_f := v_f || format('Inhalt nicht wie erwartet (md5 %s)', md5((v_nach->'inhalt')::text)); end if;
  if (select array_agg(s.lernziel order by s.reihenfolge) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe')
     is distinct from (select array_agg(x->>'lernziel' order by o) from jsonb_array_elements(v_nach->'inhalt'->'etappen') with ordinality q(x, o)) then v_f := v_f || 'Städte-Reihenfolge ungleich Etappen-Reihenfolge'; end if;
  if (select array_agg(s.reihenfolge order by s.reihenfolge) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe') is distinct from (select array_agg(g) from generate_series(1, 15) g) then v_f := v_f || 'Reihenfolge der Städte nicht 1..15'; end if;
  if exists (select 1 from jsonb_array_elements(v_nach->'inhalt'->'bewertung'->'lernziele_vertiefung') l where l#>>'{{}}' = 'aufteilen') or (select count(*) from jsonb_array_elements(v_nach->'inhalt'->'bewertung'->'lernziele_pflicht') l where l#>>'{{}}' = 'aufteilen') <> 1 then
    v_f := v_f || 'aufteilen muss genau einmal Pflicht und nicht Vertiefung sein'; end if;
  if (select t.kann from schule.etappe_text t where t.thema_id = 21 and t.lernziel = 'aufteilen') is distinct from v_x->>'kann' then v_f := v_f || 'Kann-Satz fehlt'; end if;
  execute v_sql into v_fp_nach using '{{}}'::bigint[], array[v_st_id];
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
{AUDIT}
  if v_audit is distinct from (case when v_z = 'alt' then jsonb_build_object('einheit', 1, 'etappe_text', 1, 'reise_stadt', 1 + v_nsh) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'etappen_nachher', jsonb_array_length(v_nach->'inhalt'->'etappen'), 'stadt_platz', v_pos, 'staedte_nachgerueckt', v_nsh, 'schreibzeilen_je_tabelle', v_audit, 'fehler', 0,
    'pflicht_etappen_jetzt', jsonb_array_length(v_nach->'inhalt'->'bewertung'->'lernziele_pflicht'),
    'kinder_mit_lernziel_stand_in_einheit_9', (select count(distinct s.lernender_id) from schule.lernziel_stand s where s.einheit_id = 9),
    'abgeschlossene_flugtests_einheit_9', (select count(*) from schule.testsitzung t where t.einheit_id = 9 and t.art = 'blocktest' and t.status = 'abgeschlossen'));
  if v_probe then raise exception 'PROBELAUF bestanden ({T}): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice '{T} eingespielt: %', v_bericht::text;
end $h3e$;
"""
    kopf = KOPF.format(paket='ETAPPE', art='Probe' if probe else 'Einspielen', was='Etappe aufteilen (nach gleichwertig, Pflicht) in Einheit 9, Kann-Satz, Stadt; Bindung am Inhalt (md5)')
    return kopf + decl + vorb + body


FPSQL_RF = """
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(x::text), %L order by md5(x::text)), %L)) from schule.%I x%s)', '|', '', t.n,
              case when t.n in ('aufgabe_fehlbild', 'aufgabe_regel') then ' where x.aufgabe_id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';"""


def rf(mode, rows):
    """Paket RF: Regel (aufgabe_regel) für alle Aufgaben der Etappe und Fehlbilder (aufgabe_fehlbild) der Übungen. Reine Einfügungen / Rücknahme = reine Löschungen."""
    probe = mode == 'probe'; T = 'H3-T1-RF'
    fbz = fb_daten(); a = agg(rows)
    dj = json.dumps([[p_, n, art, l, w, t] for p_, n, art, l, w, t in fbz], ensure_ascii=False, separators=(',', ':'))
    assert '$h3j$' not in dj
    decl = ("do $h3r$\ndeclare\n  v_probe boolean := " + ('true' if probe else 'false') + ";\n  v_d constant jsonb := $h3j$" + dj + "$h3j$::jsonb;\n"
            f"  v_agg constant jsonb := '{json.dumps(a)}'::jsonb; v_n_auf constant int := {len(rows)}; v_n_fb constant int := {len(fbz)}; v_fbh constant text := '{fb_hash(fbz)}'; v_regel constant text := '{REGEL}';\n"
            "  v_tabs constant text[] := array[" + ', '.join("'" + t + "'" for t in TABS) + "];\n"
            "  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_ids bigint[]; v_audit jsonb := '{}';\n"
            "  tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist jsonb; v_ist_h text; v_a schule.aufgabe; v_g schule.aufgabe_fehlbild; v_b jsonb; v_nrg int; v_nfb int;\n"
            "begin\n  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);\n  v_xid := pg_current_xact_id()::xid;\n")
    vorb = VORBED.format(T=T, TRG=TRG_MD5)
    HASH = """select count(*), md5(string_agg(a.reihenfolge || '|' || f.nr || '|' || f.art || '|' || coalesce(f.luecke::text, '~') || '|' || f.wert || '|' || f.beschreibung || '|' || coalesce(f.fehlbild, '~') || '|' || coalesce(f.regel, '~'), ';' order by a.reihenfolge, f.nr))
    into v_nfb, v_ist_h from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any(v_ids);"""
    grund = f"""
  -- 1. Aufgaben da? (genau die {len(rows)} des Pakets AUFG)
  select count(*), jsonb_build_object('f', md5(string_agg(md5(a.frage::text), ',' order by md5(a.frage::text))), 'a', md5(string_agg(md5(coalesce(a.antworten::text, '~')), ',' order by md5(coalesce(a.antworten::text, '~')))),
         'o', md5(string_agg(md5(a.loesung::text), ',' order by md5(a.loesung::text))), 'h', md5(string_agg(md5(coalesce(a.tipp, '~')), ',' order by md5(coalesce(a.tipp, '~')))),
         'w', md5(string_agg(md5(coalesce(a.loesungsweg, '~')), ',' order by md5(coalesce(a.loesungsweg, '~'))))), array_agg(a.id order by a.id) into v_n, v_ist, v_ids
    from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.freigegeben;
  v_ids := coalesce(v_ids, '{{}}');
  if {'v_n <> 0 and ' if mode == 'ruecknahme' else ''}(v_n <> v_n_auf or v_ist is distinct from v_agg) then raise exception '{T} ABBRUCH – nichts geändert: die {len(rows)} Aufgaben des Pakets AUFG fehlen oder weichen ab (% da)', v_n; end if;
  -- 2. Zustand: weder Regel noch Fehlbilder (alt) oder genau die des Pakets (neu), sonst Abbruch
  select count(*) into v_nrg from schule.aufgabe_regel r where r.aufgabe_id = any(v_ids);
  {HASH}
  if v_nrg = 0 and v_nfb = 0 then v_z := 'alt';
  elsif v_nrg = v_n_auf and v_nfb = v_n_fb and v_ist_h = v_fbh and (select count(*) from schule.aufgabe_regel r where r.aufgabe_id = any(v_ids) and r.regel = v_regel) = v_n_auf then v_z := 'neu';
  else raise exception '{T} ABBRUCH – nichts geändert: Regel/Fehlbilder der Aufgaben weder leer noch wie im Paket (% Regeln, % Fehlbilder)', v_nrg, v_nfb; end if;
"""
    if mode == 'ruecknahme':
        body = grund + f"""  if exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'aufteilen') then
    raise exception '{T} ABBRUCH – nichts geändert: Etappe aufteilen steht noch im Inhalt (erst Rücknahme H3-T1-ETAPPE)'; end if;
  if exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = any(v_ids) and f.regel is not null) then v_f := v_f || 'Fehlbild mit eigener Regel'; end if;
{FPSQL_RF}
  execute v_sql into v_fp_vor using v_ids;
  if v_z = 'neu' then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 9; end if;   -- regelbezug_schutz: freigegebene Einheit nur kurz
    delete from schule.aufgabe_fehlbild where aufgabe_id = any(v_ids);
    delete from schule.aufgabe_regel where aufgabe_id = any(v_ids);
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 9; end if;
  end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_nach is distinct from v_vor then v_f := v_f || 'Einheitszeile 9 verändert'; end if;
  if (select count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = any(v_ids)) > 0 or (select count(*) from schule.aufgabe_regel r where r.aufgabe_id = any(v_ids)) > 0 then v_f := v_f || 'Regel/Fehlbilder noch da'; end if;
  execute v_sql into v_fp_nach using v_ids;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur Regel und Fehlbilder des Pakets entfernen)'; end if;
{AUDIT}
  if v_audit is distinct from (case when v_z = 'neu' then jsonb_build_object('einheit', 1) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'regeln_geloescht', case when v_z = 'neu' then v_n_auf else 0 end, 'fehlbilder_geloescht', case when v_z = 'neu' then v_n_fb else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden ({T} Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{T} Rücknahme fertig: %', v_bericht::text;
end $h3r$;
"""
        kopf = KOPF.format(paket='RF', art='', was=f'entfernt Regel ({len(rows)}) und Fehlbilder ({len(fbz)}) der Aufgaben der Etappe aufteilen (nur im Eingespielt-Zustand und ohne Etappe im Inhalt)')
        return kopf + decl + vorb + body
    body = grund + f"""{FPSQL_RF}
  execute v_sql into v_fp_vor using v_ids;
  -- 3. Einspielen: reine Einfügungen (aufgabe_regel_schutz/aufgabe_fehlbild_schutz sperren nur Ändern und Löschen)
  if v_z = 'alt' then
    insert into schule.aufgabe_regel (aufgabe_id, regel) select i, v_regel from unnest(v_ids) i;
    insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung)
      select a.id, (x->>1)::smallint, x->>2, (x->>3)::smallint, x->>4, x->>5 from jsonb_array_elements(v_d) x join schule.aufgabe a on a.id = any(v_ids) and a.pool = 'uebung' and a.reihenfolge = (x->>0)::int;
  end if;
  -- 4. Selbstprüfung
  select count(*) into v_nrg from schule.aufgabe_regel r where r.aufgabe_id = any(v_ids) and r.regel = v_regel;
  {HASH}
  if v_nrg <> v_n_auf or (select count(*) from schule.aufgabe_regel r where r.aufgabe_id = any(v_ids)) <> v_n_auf then v_f := v_f || format('Regel: % statt {len(rows)}', v_nrg); end if;
  if v_nfb <> v_n_fb or v_ist_h is distinct from v_fbh then v_f := v_f || format('Fehlbilder: % statt {len(fbz)} oder Inhalt weicht ab', v_nfb); end if;
  if to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null then
    v_f := v_f || 'Funktion fehlbild_finden, fehlbild_probeantwort oder antwort_bewerten fehlt (Fehlbilder nicht prüfbar)';
  else
    -- jede gespeicherte Fehlantwort: ist als Antwort falsch UND wird von fehlbild_finden genau diesem Fehlbild zugeordnet
    for v_g in select f.* from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any(v_ids) order by a.reihenfolge, f.nr loop
      select * into v_a from schule.aufgabe a where a.id = v_g.aufgabe_id;
      v_b := schule.fehlbild_probeantwort(v_a, v_g.art, v_g.luecke, v_g.wert);
      if coalesce((schule.antwort_bewerten(v_a, v_b)->>'richtig')::boolean, true) then v_f := v_f || format('Aufgabe %s Fehlbild %s: die Fehlantwort wird als richtig gewertet', v_a.id, v_g.nr); end if;
      if schule.fehlbild_finden(v_a, v_b) is distinct from v_g.nr then v_f := v_f || format('Aufgabe %s Fehlbild %s: wird von fehlbild_finden nicht erkannt', v_a.id, v_g.nr); end if;
    end loop;
  end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_nach is distinct from v_vor then v_f := v_f || 'Einheitszeile 9 verändert'; end if;
  execute v_sql into v_fp_nach using v_ids;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s von {len(TABS)})', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
{AUDIT}
  if v_audit is distinct from (case when v_z = 'alt' then jsonb_build_object('aufgabe_regel', v_n_auf, 'aufgabe_fehlbild', v_n_fb) else '{{}}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur aufgabe_regel und aufgabe_fehlbild)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{T} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'regeln', v_nrg, 'fehlbilder', v_nfb, 'aufgaben_mit_fehlbild', (select count(distinct f.aufgabe_id) from schule.aufgabe_fehlbild f where f.aufgabe_id = any(v_ids)), 'schreibzeilen_je_tabelle', v_audit, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden ({T}): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice '{T} eingespielt: %', v_bericht::text;
end $h3r$;
"""
    kopf = KOPF.format(paket='RF', art='', was=f'Regel ({REGEL}) für alle {len(rows)} Aufgaben und {len(fbz)} Fehlbilder der Übungen der Etappe aufteilen in Einheit 9')
    return kopf + decl + vorb + body


def bauen():
    rows, et = daten()
    out = {}
    ra = [r for r in rows if r['p'] == 'uebung']; rb = [r for r in rows if r['p'] != 'uebung']
    for pk, fn in (('auf_a', lambda m: aufg(m, ra, 'A')), ('auf_b', lambda m: aufg(m, rb, 'B')), ('rf', lambda m: rf(m, rows)), ('etappe', lambda m: etappe(m, rows, et))):
        for mode in ('probe', 'einspielen', 'ruecknahme'):
            out[f'h3_luecken_t1_{pk}_{mode}.sql'] = fn(mode)
    return out


def themen(pruefen):
    """Themen-Datei bruch.brueche.json nachziehen (nach dem Einspielen): Etappe, Abschnitt, Teilfähigkeit, Vertiefung, 34 Aufgaben nach der letzten Aufgabe von gleichwertig.
    quellen bleibt unberührt (die Datei hat quellen.aufgaben noch nicht – eigene, bekannte Abweichung zur Datenbank)."""
    p = W / 'inhalte/themen/bruch.brueche.json'
    d = json.loads(p.read_text(encoding='utf-8'))
    v = json.loads((W / 'inhalte/themen/groessen.verhaeltnisse.json').read_text(encoding='utf-8'))
    rows, et = daten()
    keep = {md5(jb(r['f'])) for r in rows}
    neu_a = [a for a in v['aufgaben'] if a['l'] == LZ and md5(jb(a['f'])) in keep]
    assert len(neu_a) == len(rows)
    if any(a['l'] == LZ for a in d['aufgaben']):
        print('bruch.brueche.json: schon nachgezogen'); return 0
    ink = d['inhalt']
    quellen = ink.pop('quellen', None)
    n = inhalt_neu(dict(ink, quellen={}), et)
    n.pop('quellen', None)
    if quellen is not None: n['quellen'] = quellen
    d['inhalt'] = {k: n[k] for k in d['inhalt']} | {k: n[k] for k in n if k not in d['inhalt']}
    last = max(i for i, a in enumerate(d['aufgaben']) if a['l'] == ANKER)
    d['aufgaben'][last + 1:last + 1] = neu_a
    s = json.dumps(d, ensure_ascii=False, indent=1) + '\n'
    if pruefen:
        print('bruch.brueche.json', 'OK' if p.read_text(encoding='utf-8') == s else 'ABWEICHUNG'); return 0
    p.write_text(s, encoding='utf-8'); print('bruch.brueche.json: Etappe + %d Aufgaben nachgezogen' % len(neu_a)); return 0


if __name__ == '__main__':
    if '--themen' in sys.argv: sys.exit(themen('--pruefen' in sys.argv))
    pr = '--pruefen' in sys.argv
    for name, s in bauen().items():
        p = AUS / name
        if pr:
            print(name, len(s.encode()), hashlib.md5(s.encode()).hexdigest(), 'OK' if p.exists() and p.read_text(encoding='utf-8') == s else 'ABWEICHUNG')
        else:
            p.write_text(s, encoding='utf-8'); print(name, len(s.encode()), hashlib.md5(s.encode()).hexdigest())
