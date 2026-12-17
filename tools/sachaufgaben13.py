#!/usr/bin/env python3
"""Sachaufgaben 13: 22 neue Sachaufgaben (Typ einkleidung/transfer) als Paket-ENTWÜRFE je Einheit – Vorarbeit für die Regel „Sachaufgaben-Pflicht“ (Schalter anwenden_pflicht).

Quelle der Aufgaben, Fehlbilder und Regeln: inhalte/generatoren/_sachaufgaben13.py. Nachweis (zwei Rechenwege je Aufgabe): tools/sachaufgaben13_nachweis.py.
NICHTS davon ist eingespielt. Einspielen nur auf ausdrücklichen Satz des Projektleiters; kein Generatorlauf, kein einheit_abgleichen nötig (die Pakete schreiben nur neue Zeilen).

Neun Pakete (je Einheit eines) mit je vier Dateien unter tools/tests/aus/:
  sachaufgaben13_e<Einheit>_probe.sql / _einspielen.sql / _ruecknahme_probe.sql / _ruecknahme.sql
Jede Datei ist EIN do-Block (< 19 000 Bytes). Probe und Einspielen (Rücknahme-Probe und Rücknahme) unterscheiden sich nur in der Zeile v_probe.
Die Pakete sind voneinander unabhängig (jede Einheit für sich) und in beliebiger Reihenfolge einspielbar.

Was ein Paket tut: neue Übungen (pool uebung, freigegeben, zaehlt leer = zählt) mit Regel (aufgabe_regel) und Fehlbildern (aufgabe_fehlbild) einfügen.
Platz (reihenfolge): VOR der ersten freigegebenen Übung derselben Etappe und Stufe, auf einem in der ganzen Einheit freien Platz; keine bestehende Aufgabe wird verschoben oder geändert
(Entscheidung des Nutzers vom 9.12.: neue Aufgaben früh; der Server liefert Übungen nach Stufe und reihenfolge). Einheit 68: unter Platz 61 bzw. 67 ist kein positiver Platz frei,
darum Platz 0 (Stufe 2) und −1 (Stufe 3); Plätze unter 1 gibt es im Pool uebung schon (44 Zeilen, Stand 17.12.).

Bindung: tools/sachaufgaben13_bindung.json = Ergebnis der rein lesenden Abfrage tools/tests/aus/sachaufgaben13_abfragen.sql (EIN SELECT, EINE Zeile, Spalte "bindung"), unverändert gespeichert.
Je Einheit: Einheitszeile, Fingerabdruck ALLER Aufgaben der Einheit außer den neuen Plätzen, Auslöser, drei Bewertungsfunktionen. Dieselbe Teil-Abfrage steckt als Text im Paket und läuft
vor UND nach den Änderungen; jede Abweichung = Abbruch (alles zurück). Ändert jemand vorher etwas an den Aufgaben einer Einheit, bricht deren Paket ab: Abfrage neu ausführen, --pakete neu.

Aufruf:  python3 -I tools/sachaufgaben13.py                          -> Übersicht
         python3 -I tools/sachaufgaben13.py --abfragen [--pruefen]   -> schreibt/prüft die Abfrage-Datei
         python3 -I tools/sachaufgaben13.py --pakete [--pruefen] [--bindung PFAD]  -> schreibt/prüft die 36 Paket-Dateien (ohne Bindungsdatei: Abbruch)
         python3 -I tools/sachaufgaben13.py --themen [--pruefen]     -> ergänzt/prüft die 9 Themen-Dateien inhalte/themen/*.json (ohne Generatorlauf; schon vorhandene Aufgaben bleiben)
"""
import hashlib
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
AUS = WURZEL / 'tools/tests/aus'
sys.path.insert(0, str(WURZEL / 'inhalte/generatoren'))
import _sachaufgaben13 as G  # noqa: E402

BIND = WURZEL / 'tools/sachaufgaben13_bindung.json'
ABF = AUS / 'sachaufgaben13_abfragen.sql'
FORMAT = 'sachaufgaben13_bindung_v1'
GRENZE = 19000
THEMA = {22: 'gleichungen.lgs2', 58: 'geometrie.kreis', 68: 'abbildungen.determinanten2', 49: 'geometrie.winkel', 50: 'groessen.einheiten', 51: 'messen.flaechen',
         54: 'abbildungen.kongruenz', 7: 'groessen.indirekt', 30: 'raum.schraegbilder'}
EINHEITEN = sorted(THEMA)

TRG_TABS = "'aufgabe', 'einheit', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'lernziel_stand'"
FUNKTIONEN = ('antwort_bewerten', 'fehlbild_finden', 'fehlbild_probeantwort')
SQL_TRIGGER = (f"(select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname))"
               f" from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ({TRG_TABS}))")
SQL_FUNK = ("(select md5(string_agg(p.prosrc, '' order by p.proname)) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ("
            + ', '.join(f"'{f}'" for f in FUNKTIONEN) + "))")


def js(x):
    return json.dumps(x, ensure_ascii=False, separators=(',', ':'))


def zeilen(eid):
    """Die neuen Aufgaben einer Einheit als Paket-Zeilen (kompakte Schlüssel), nach Platz geordnet."""
    out = []
    for a in G.aufgaben():
        if a['e'] != eid: continue
        x = {'r': a['r'], 't': a['t'], 'l': a['l'], 's': a['s'], 'y': a['y'], 'f': a['f'], 'o': a['o'], 'h': a['h'], 'w': a['w'], 'g': a['g'], 'rg': a['rg'], 'fb': a['fb']}
        if 'a' in a: x['a'] = a['a']
        out.append(x)
    return sorted(out, key=lambda x: x['r'])


def plaetze(eid):
    return sorted(x['r'] for x in zeilen(eid))


def wo_neu(eid):
    """Bedingung (Alias a) für die Plätze der neuen Aufgaben dieser Einheit."""
    return f"a.einheit_id = {eid} and a.pool = 'uebung' and a.reihenfolge in ({', '.join(str(r) for r in plaetze(eid))})"


def abfrage(eid):
    """Bindungs-Abfrage einer Einheit: ein Ausdruck vom Typ jsonb (ohne select davor)."""
    return ("jsonb_build_object('format', '" + FORMAT + "', 'einheit', (select jsonb_build_object('id', e.id, 'status', e.status, 'version', e.version, 'thema', t.schluessel, 'thema_id', e.thema_id,"
            f" 'md5', md5(to_jsonb(e)::text)) from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id = {eid}),"
            " 'aufgabe', (select jsonb_build_object('n', count(*), 'md5', md5(coalesce(string_agg(to_jsonb(a)::text, ',' order by a.id), ''))) from schule.aufgabe a"
            f" where a.einheit_id = {eid} and not ({wo_neu(eid)})), 'trigger', {SQL_TRIGGER}, 'funktionen', {SQL_FUNK})")


def abfragen_text():
    kopf = f"""-- Sachaufgaben 13: Bindungsabfrage für die neun Pakete. NUR LESEND (ein SELECT, keine Schreib- und keine DDL-Befehle). Liefert genau EINE Zeile mit EINER Spalte "bindung" (JSON, je Einheit ein Eintrag).
-- Der Projektleiter führt dieses eine Statement unverändert aus und speichert den JSON-Wert der Spalte (ohne Umhüllung, ohne Kürzung) unverändert als tools/{BIND.name}.
-- Danach: python3 -I tools/sachaufgaben13.py --pakete   (bricht ab, wenn die Datei fehlt oder nicht das Format {FORMAT} hat).
-- Umfang je Einheit: Einheitszeile, alle Aufgaben der Einheit außer den Plätzen der neuen Übungen, Auslöser, drei Bewertungsfunktionen.
-- Erzeugt von tools/sachaufgaben13.py --abfragen; die Teil-Abfrage jeder Einheit steckt als Text in ihrem Paket (vor und nach den Änderungen ausgeführt).
"""
    return kopf + 'select jsonb_build_object(\n' + ',\n'.join(f"  '{e}', {abfrage(e)}" for e in EINHEITEN) + ') as bindung;\n'


def bindung_laden(pfad=BIND):
    p = Path(pfad)
    if not p.exists():
        raise SystemExit(f'ABBRUCH: {p} fehlt. Der Projektleiter führt die rein lesende Abfrage aus {ABF.relative_to(WURZEL)} gegen die Datenbank aus '
                         f'und speichert den JSON-Wert unverändert unter diesem Namen; dann --pakete erneut.')
    d = json.loads(p.read_text(encoding='utf-8'))
    if isinstance(d, list) and len(d) == 1: d = d[0]
    if isinstance(d, dict) and 'bindung' in d: d = d['bindung']
    if isinstance(d, str): d = json.loads(d)
    if not (isinstance(d, dict) and set(d) == {str(e) for e in EINHEITEN}):
        raise SystemExit(f'ABBRUCH: Bindungsdatei {p.name}: erwartet genau die Einheiten {EINHEITEN}.')
    for e in EINHEITEN:
        b = d[str(e)]
        if not (isinstance(b, dict) and b.get('format') == FORMAT):
            raise SystemExit(f'ABBRUCH: Bindungsdatei {p.name}, Einheit {e}: nicht das erwartete Format ({FORMAT}).')
        h = b.get('einheit')
        if not (h and int(h['id']) == e and h['thema'] == THEMA[e] and h['status'] == 'freigegeben'):
            raise SystemExit(f'ABBRUCH: Bindung {p.name}: Einheit {h and h.get("id")} / Thema {h and h.get("thema")} / Status {h and h.get("status")} - erwartet Einheit {e}, {THEMA[e]}, freigegeben.')
        for k in ('trigger', 'funktionen'):
            if not b.get(k): raise SystemExit(f'ABBRUCH: Bindung {p.name}, Einheit {e}: Feld {k} fehlt oder leer.')
        if not (b.get('aufgabe') and b['aufgabe'].get('n')): raise SystemExit(f'ABBRUCH: Bindung {p.name}, Einheit {e}: keine Aufgaben.')
    return d


# ---------------------------------------------------------------- Paket-Text
KOPF = """-- Sachaufgaben 13, Einheit @E@ (@TH@): @N@ neue Sachaufgaben (@ET@) mit Regel und Fehlbildern – @MODUS@. ENTWURF, NICHT ohne den Satz des Projektleiters einspielen. Erzeugt von tools/sachaufgaben13.py.
-- Aufruf: begin; set local statement_timeout = '120s'; do-Block mit execute des Pakettextes; commit;  (frische Transaktion, ohne eigene Schreibvorgänge davor)
-- @KOPF2@
-- Bindung laut sachaufgaben13_bindung.json (Abfrage sachaufgaben13_abfragen.sql); der Teil dieser Einheit steckt als Text im Paket und läuft vor UND nach den Änderungen; Abweichung = Abbruch ohne Änderung.
"""
EIN = 'Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand = nichts schreiben. Probe: Abbruch am Ende, alles zurück.'
RUE = 'Rücknahme und Rücknahme-Probe sind byte-gleich bis auf die Zeile v_probe. Schon zurückgenommen = nichts zu tun. Abbruch, wenn eine neue Aufgabe verändert oder schon benutzt wurde.'

DECL = """  v_probe boolean := @PROBE@;
  v_b constant jsonb := $sab$@BINDUNG@$sab$;
  v_d constant jsonb := $sad$@DATEN@$sad$;
  v_q constant text := $saq$select @ABFRAGE@$saq$;
  v_f text[] := '{}'; v_xid xid; v_e schule.einheit; v_ist jsonb; v_ids bigint[]; v_zust text; v_sql text; v_fp text[]; v_fp2 text[]; v_audit jsonb := '{}'; v_soll jsonb; v_bericht jsonb;
  tab text; cnt bigint; r record; v_n int; v_x jsonb; v_id bigint; v_evor jsonb; v_st text; v_ref text;"""

ANFANG = """  if pg_current_xact_id_if_assigned() is not null then
    raise exception '@NAME@ ABBRUCH, nichts geändert: Transaktions-ID schon vergeben (frühere Schreibvorgänge oder verkettete Pakete). Paket allein in frischer Transaktion ausführen.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  select * into v_e from schule.einheit e where e.id = @E@ for no key update;
  v_evor := to_jsonb(v_e); v_st := v_e.status;
  execute v_q into v_ist;
  if v_ist is distinct from v_b or v_st is distinct from 'freigegeben' then
    raise exception '@NAME@ ABBRUCH, nichts geändert: Ausgangszustand weicht von der Bindung ab (Teile: %)', coalesce((select string_agg(k, ', ') from jsonb_object_keys(v_b) k where v_ist->k is distinct from v_b->k), 'Status der Einheit'); end if;
  v_ids := array(select a.id from schule.aufgabe a where @WO@ order by a.reihenfolge);
  v_zust := case cardinality(v_ids) when 0 then 'alt' when jsonb_array_length(v_d) then 'neu' else 'gemischt' end;
  if v_zust = 'gemischt' then raise exception '@NAME@ ABBRUCH, nichts geändert: % von % Plätzen belegt (gemischter Zustand)', cardinality(v_ids), jsonb_array_length(v_d); end if;
"""
# Nur beim Einspielen aus dem alten Zustand: kein fremder gleicher Text, Plätze in der ganzen Einheit frei, jeder Platz vor der ersten freigegebenen Übung derselben Etappe und Stufe
VORHER = """  if exists (select 1 from schule.aufgabe a join jsonb_array_elements(v_d) x on a.frage->>'text' = x->'f'->>'text' where a.einheit_id = @E@ and a.id <> all(v_ids)) then
    raise exception '@NAME@ ABBRUCH, nichts geändert: fremde Aufgabe gleichen Textes in Einheit @E@'; end if;
  if v_zust = 'alt' then
    select string_agg(x->>'r', ', ') into v_ref from jsonb_array_elements(v_d) x where exists (select 1 from schule.aufgabe a where a.einheit_id = @E@ and a.reihenfolge = (x->>'r')::int);
    if v_ref is not null then raise exception '@NAME@ ABBRUCH, nichts geändert: Platz schon belegt (%)', v_ref; end if;
    select string_agg(x->>'r', ', ') into v_ref from jsonb_array_elements(v_d) x where (x->>'r')::int >= coalesce((select min(a.reihenfolge) from schule.aufgabe a
      where a.einheit_id = @E@ and a.pool = 'uebung' and a.freigegeben and a.variante_gruppe = x->>'l' and a.stufe = (x->>'s')::smallint), 2147483647);
    if v_ref is not null then raise exception '@NAME@ ABBRUCH, nichts geändert: Platz liegt nicht vor den bestehenden Übungen der Etappe und Stufe (%)', v_ref; end if;
  end if;
"""
FPSQL = """  v_sql := (select 'select array[(select md5(coalesce(string_agg(to_jsonb(a)::text, '','' order by a.id), '''')) from schule.aufgabe a where @AFREMD@),'
    || '(select md5(coalesce(string_agg(to_jsonb(f)::text, '','' order by f.aufgabe_id, f.nr), '''')) from schule.aufgabe_fehlbild f where f.aufgabe_id in (select a.id from schule.aufgabe a where @AFREMD@)),'
    || '(select md5(coalesce(string_agg(to_jsonb(g)::text, '','' order by g.aufgabe_id), '''')) from schule.aufgabe_regel g where g.aufgabe_id in (select a.id from schule.aufgabe a where @AFREMD@)),'
    || string_agg(format('(select md5(coalesce(string_agg(x::text, '','' order by x::text), '''')) from schule.%I x)', n), ',') || ']'
    from unnest(array['aufgabe_vtest', 'aufgabe_nicht_schwer', 'etappe_text', 'lernziel_stand', 'karte_stand']) n);
  execute v_sql into v_fp;
"""
INSERT = """    for v_x in select x from jsonb_array_elements(v_d) x order by (x->>'r')::int loop
      insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, punkte_max, reihenfolge, pool, freigegeben, typ, form, zaehlt)
        values (@E@, (v_b->'einheit'->>'thema_id')::bigint, v_x->>'t', 'uebung', (v_x->>'s')::smallint, v_x->>'l', v_x->>'y', v_x->'f', v_x->'a', v_x->'o', v_x->>'h', v_x->>'w', 1, (v_x->>'r')::int, 'uebung', true, v_x->>'g', null, null)
        returning id into v_id;
      insert into schule.aufgabe_regel (aufgabe_id, regel) values (v_id, v_x->>'rg');
      insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
        select v_id, o::smallint, f->>0, (f->>1)::smallint, f->>2, f->>3, f->>4, f->>5 from jsonb_array_elements(v_x->'fb') with ordinality t(f, o);
    end loop;
"""
# Zeilen = Paket (jede Spalte, NULL-sicher), Regel, Fehlbilder; jedes Fehlbild wird als falsch und eindeutig erkannt; jede Lösung wird als richtig bewertet
PRUEF = """  select count(*) into v_n from jsonb_array_elements(v_d) x where exists (select 1 from schule.aufgabe a where a.id = any(v_ids) and a.reihenfolge = (x->>'r')::int
    and a.thema_id = (v_b->'einheit'->>'thema_id')::bigint and a.art = 'uebung' and a.freigegeben and a.punkte_max = 1 and a.form is null and a.zaehlt is null and a.expedition_id is null and a.teil is null
    and a.teilfaehigkeit is not distinct from x->>'t' and a.variante_gruppe is not distinct from x->>'l' and a.stufe is not distinct from (x->>'s')::smallint and a.antworttyp is not distinct from x->>'y'
    and a.frage is not distinct from x->'f' and a.antworten is not distinct from x->'a' and a.loesung is not distinct from x->'o' and a.tipp is not distinct from x->>'h'
    and a.loesungsweg is not distinct from x->>'w' and a.typ is not distinct from x->>'g'
    and (select g.regel from schule.aufgabe_regel g where g.aufgabe_id = a.id) is not distinct from x->>'rg'
    and (select coalesce(jsonb_agg(jsonb_build_array(f.art, f.luecke, f.wert, f.beschreibung, f.fehlbild, f.regel) order by f.nr), '[]'::jsonb) from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id) = x->'fb'
    and (select coalesce(max(f.nr), 0) = count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id));
  if v_n <> jsonb_array_length(v_d) or cardinality(v_ids) <> jsonb_array_length(v_d) then v_f := array_append(v_f, 'Zeilen (Aufgaben, Regel, Fehlbilder) weichen vom Paket ab'); end if;
  select count(*) into v_n from schule.aufgabe a join schule.aufgabe_fehlbild f on f.aufgabe_id = a.id cross join lateral (select schule.fehlbild_probeantwort(a, f.art, f.luecke, f.wert) p) q
   where a.id = any(v_ids) and not (coalesce((schule.antwort_bewerten(a, q.p)->>'format_ok')::boolean, false) and not coalesce((schule.antwort_bewerten(a, q.p)->>'richtig')::boolean, true)
     and schule.fehlbild_finden(a, q.p) is not distinct from f.nr);
  if v_n > 0 then v_f := v_f || format('%s Fehlbilder werden nicht als falsch und eindeutig erkannt', v_n); end if;
  select count(*) into v_n from schule.aufgabe a where a.id = any(v_ids) and not coalesce((schule.antwort_bewerten(a, case a.antworttyp when 'zahl' then jsonb_build_object('wert', replace(a.loesung->>'wert', '.', ','))
    when 'auswahl' then jsonb_build_object('index', (a.loesung->>'index')::int) else jsonb_build_object('werte', a.loesung->'werte') end)->>'richtig')::boolean, false);
  if v_n > 0 then v_f := v_f || format('%s Lösungen werden nicht als richtig bewertet', v_n); end if;
"""
VERWEISE = """    for r in select c.conrelid::regclass::text rel, a.attname::text col from pg_constraint c join pg_attribute a on a.attrelid = c.conrelid and a.attnum = any(c.conkey)
              where c.contype = 'f' and c.confrelid = 'schule.aufgabe'::regclass and c.conrelid not in ('schule.aufgabe_fehlbild'::regclass, 'schule.aufgabe_regel'::regclass) order by 1, 2 loop
      execute format('select count(*) from %s where %I = any($1)', r.rel, r.col) into cnt using v_ids;
      if cnt > 0 then v_ref := coalesce(v_ref || ', ', '') || r.rel || '.' || r.col || ': ' || cnt; end if;
    end loop;
    if exists (select 1 from schule.testsitzung t where t.aufgaben && v_ids) then v_ref := coalesce(v_ref || ', ', '') || 'testsitzung.aufgaben'; end if;
    if v_ref is not null then raise exception '@NAME@ ABBRUCH, nichts geändert: die neuen Aufgaben sind schon benutzt (%). Dann sperren (freigegeben = false) statt löschen: Entscheidung des Projektleiters.', v_ref; end if;
"""
ENDE = """  execute v_sql into v_fp2;
  if v_fp is distinct from v_fp2 then v_f := array_append(v_f, 'Fingerabdruck verändert (Stelle ' || coalesce((select string_agg(i::text, ',') from generate_subscripts(v_fp, 1) i where v_fp[i] is distinct from v_fp2[i]), '?') || ')'); end if;
  execute v_q into v_ist;
  if v_ist is distinct from v_b or (select to_jsonb(e) from schule.einheit e where e.id = @E@) is distinct from v_evor then v_f := array_append(v_f, 'Bindung oder Einheitszeile nach den Änderungen verändert'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from v_soll then v_f := v_f || format('Schreibprüfung: %s, erwartet %s', v_audit, v_soll); end if;
  if coalesce(array_length(v_f, 1), 0) > 0 then raise exception '@NAME@ ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_zust, 'schreibzeilen_je_tabelle', v_audit, 'aufgaben_jetzt', cardinality(v_ids), 'freigegeben', (select count(*) from schule.aufgabe a where a.id = any(v_ids) and a.freigegeben),
    'plaetze', (select coalesce(jsonb_agg(a.reihenfolge order by a.reihenfolge), '[]'::jsonb) from schule.aufgabe a where a.id = any(v_ids)));
  if v_probe then raise exception 'PROBELAUF bestanden (@NAME@ @KURZ@): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '@NAME@ @KURZ@ fertig: %', v_bericht::text;
end $sa13$;
"""
NEU_IDS = "    v_ids := array(select a.id from schule.aufgabe a where @WO@ order by a.reihenfolge);\n"
AUF = "    if v_st = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = @E@; end if;\n"
ZU = "    if v_st = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = @E@; end if;\n"


def paket(eid, art, probe, bindung):
    z = zeilen(eid)
    wo = wo_neu(eid)
    if art == 'ein':
        tun = (VORHER + FPSQL + "  if v_zust = 'alt' then\n" + INSERT + NEU_IDS + "  end if;\n"
               "  v_soll := case v_zust when 'alt' then jsonb_build_object('aufgabe', jsonb_array_length(v_d), 'aufgabe_regel', jsonb_array_length(v_d),\n"
               "    'aufgabe_fehlbild', (select sum(jsonb_array_length(x->'fb')) from jsonb_array_elements(v_d) x)) else '{}'::jsonb end;\n" + PRUEF)
    else:
        loeschen = (AUF + "    delete from schule.aufgabe_fehlbild where aufgabe_id = any(v_ids);\n    delete from schule.aufgabe_regel where aufgabe_id = any(v_ids);\n"
                    "    delete from schule.aufgabe where id = any(v_ids);\n")
        abbruch = ("    if coalesce(array_length(v_f, 1), 0) > 0 then raise exception '@NAME@ ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;\n")
        tun = (FPSQL + "  if v_zust = 'neu' then\n" + PRUEF.replace('\n  ', '\n    ').replace('  select count', '    select count', 1) + abbruch + VERWEISE + loeschen + ZU + "    v_ids := '{}';\n  end if;\n"
               "  v_soll := case v_zust when 'neu' then jsonb_build_object('einheit', 1) else '{}'::jsonb end;\n")
    t = (KOPF + 'do $sa13$\ndeclare\n' + DECL + '\nbegin\n' + ANFANG + tun + ENDE)
    ers = {'@PROBE@': 'true' if probe else 'false', '@BINDUNG@': js(bindung[str(eid)]), '@DATEN@': js(z), '@ABFRAGE@': abfrage(eid),
           '@AFREMD@': f"not ({wo})".replace("'", "''"), '@WO@': wo, '@E@': str(eid), '@TH@': THEMA[eid], '@N@': str(len(z)),
           '@ET@': ', '.join(sorted({x['l'] for x in z})), '@MODUS@': 'Einspielen' if art == 'ein' else 'Rücknahme', '@KOPF2@': EIN if art == 'ein' else RUE,
           '@NAME@': f'SA13-E{eid}', '@KURZ@': 'Einspielen' if art == 'ein' else 'Rücknahme'}
    for k in ('@PROBE@', '@BINDUNG@', '@ABFRAGE@', '@AFREMD@', '@WO@', '@E@', '@TH@', '@N@', '@ET@', '@MODUS@', '@KOPF2@', '@NAME@', '@KURZ@', '@DATEN@'):   # Daten zuletzt: ihr Text wird nicht mehr ersetzt
        t = t.replace(k, ers[k])
    for m in ('$sa13$', '$sab$', '$sad$', '$saq$'): assert m not in js(z) and m not in js(bindung[str(eid)])
    return t


def pakete(pfad=BIND):
    b = bindung_laden(pfad)
    out = []
    for e in EINHEITEN:
        for suffix, art, probe in (('probe', 'ein', True), ('einspielen', 'ein', False), ('ruecknahme_probe', 'rueck', True), ('ruecknahme', 'rueck', False)):
            t = paket(e, art, probe, b)
            assert len(t.encode('utf-8')) < GRENZE, (e, suffix, len(t.encode('utf-8')))
            out.append((f'sachaufgaben13_e{e}_{suffix}.sql', t))
    return out


# ---------------------------------------------------------------- Themen-Dateien
def themen():
    """[(Pfad, neuer Text, Zahl der ergänzten Aufgaben)] – hängt die neuen Aufgaben ans Ende von aufgaben; vorhandene (gleicher Fragetext in derselben Etappe) bleiben. Format wie bisher (indent 1)."""
    out = []
    A = G.aufgaben()
    for e in EINHEITEN:
        p = WURZEL / 'inhalte/themen' / f'{THEMA[e]}.json'
        roh = p.read_text(encoding='utf-8')
        d = json.loads(roh)
        ende = '\n' if roh.endswith('\n') else ''
        assert json.dumps(d, ensure_ascii=False, indent=1) + ende == roh, f'{p.name}: unerwartetes Dateiformat'
        da = {(a['l'], a['f']['text']) for a in d['aufgaben']}
        lz = {x['lernziel'] for x in d['inhalt']['etappen']}
        n = 0
        for a in A:
            if a['e'] != e: continue
            assert a['th'] == d['thema_schluessel'] and a['l'] in lz, (a['th'], a['l'])
            if (a['l'], a['f']['text']) in da: continue
            assert not any(a['f']['text'] == b['f']['text'] for b in d['aufgaben']), 'gleicher Text in anderer Etappe'
            d['aufgaben'].append(G.themen_eintrag(a)); n += 1
        out.append((p, json.dumps(d, ensure_ascii=False, indent=1) + ende, n))
    return out


def schreiben(liste, pruefen, ordner=AUS):
    rc = 0
    for name, text in liste:
        p = ordner / name
        if pruefen:
            if not p.exists() or p.read_text(encoding='utf-8') != text: print(f'NICHT AKTUELL: {p.relative_to(WURZEL)}'); rc = 1
        else:
            p.write_text(text, encoding='utf-8')
            print(f'{p.relative_to(WURZEL)}  {len(text.encode("utf-8"))} Bytes  md5 {hashlib.md5(text.encode("utf-8")).hexdigest()}')
    return rc


def main():
    arg = sys.argv[1:]
    pruefen = '--pruefen' in arg
    if '--abfragen' in arg:
        rc = schreiben([(ABF.name, abfragen_text())], pruefen)
    elif '--pakete' in arg:
        pfad = arg[arg.index('--bindung') + 1] if '--bindung' in arg else BIND
        rc = schreiben(pakete(pfad), pruefen)
    elif '--themen' in arg:
        rc = 0
        for p, text, n in themen():
            if pruefen:
                if n or p.read_text(encoding='utf-8') != text: print(f'NICHT AKTUELL: {p.relative_to(WURZEL)} ({n} Aufgaben fehlen)'); rc = 1
            else:
                p.write_text(text, encoding='utf-8'); print(f'{p.relative_to(WURZEL)}: {n} Aufgaben ergänzt')
    else:
        for e in EINHEITEN:
            z = zeilen(e)
            print(f'Einheit {e} ({THEMA[e]}): {len(z)} Aufgaben, {sum(len(x["fb"]) for x in z)} Fehlbilder, Plätze {plaetze(e)}')
            for x in z: print(f'   Platz {x["r"]:>4}  {x["l"]:<18} S{x["s"]} {x["g"]:<11} {x["y"]:<7} {x["f"]["text"][:90]}')
        return 0
    if pruefen and rc == 0: print('OK')
    return rc


if __name__ == '__main__':
    sys.exit(main())
