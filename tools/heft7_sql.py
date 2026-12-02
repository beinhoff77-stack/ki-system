#!/usr/bin/env python3
"""HEFT7: Einspiel- und Probe-Paket für die Vorrats-Runde inhalte/mathe-profi/rollend-heft7/ (Auftrag HEFT-K7, Kennungen HK7-V001…V063).

63 neue ÜBUNGS-Aufgaben für 9 Konstruktions-Etappen der Klasse 7 in drei Einheiten (abbildungen.kongruenz Teil 1 = 54, geometrie.konstruktion Teil 1 = 57,
geometrie.kreis = 58): 27 „Heft“ (Zahl mit Toleranz, f.heft = true, form anwenden, zaehlt nein), 18 „Plan ordnen“ (verfahren_waehlen), 18 „Fehler finden“
(fehler_detektiv); Regel und Fehlbilder (RB-S). Plätze wie jede Vorrats-Runde: reihenfolge = max_r + 1000·51 + Platz (tools/rollend_sql.py,
NAMENSRUNDEN heft7 = 51 – frei: Runden 1–15, formeln = 50, Verstehens-Tests ab max_r + 80000).

Anders als die Standard-Pakete der Runden (rollend_paket_sql.py: Aufgaben/Fehlbilder und Regel-Nachtrag getrennt, Wiederholung bricht ab) ist HEFT7 EIN
selbstprüfendes Paket: Aufgaben + Regeln + Fehlbilder in einer Transaktion, zweiter Lauf „schon eingespielt, nichts geändert“; dazu die Nachweise (1)–(4)
des Auftrags im Bericht (siehe Kopf des Pakets).

Erzeugt  supabase/migrations/20261216_heft7_vorrat.sql (= tools/tests/aus/heft7_einspielen.sql) und tools/tests/aus/heft7_probe.sql
Aufruf:  python3 -I tools/heft7_sql.py [--pruefen]
"""
import hashlib
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import regelbezug_sql as R  # noqa: E402
import rollend_sql as RS  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
ORDNER = WURZEL / 'inhalte/mathe-profi/rollend-heft7'
MIGRATION = WURZEL / 'supabase/migrations/20261216_heft7_vorrat.sql'
RUNDE = RS.NAMENSRUNDEN['heft7']
ZIEHEN = 15          # Ziehungen je Kind, Etappe und Art (Wiederholung / Mischkarte) an den echten Auswahlfunktionen


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def daten():
    plan, je, fehler, *_ = RS.sammeln(False, (RUNDE,))
    assert not fehler, fehler
    quelle = {}
    for p in sorted(ORDNER.glob('*.json')):
        for e in json.loads(p.read_text(encoding='utf-8'))['aufgaben']:
            quelle[e['kennung']] = e
    zeilen, weg_alle = [], {}
    for t, v in je.items():
        ein = plan['einheiten'][t]
        for k, r in v:
            e = quelle[k]
            gut, weg = R.fehlbilder(e, r)
            for g, c in weg.items(): weg_alle[g] = weg_alle.get(g, 0) + c
            regel = e.get('regel') or None
            assert regel is None or R.KENNUNG.match(regel), (k, regel)
            heft = bool((r.get('f') or {}).get('heft'))
            assert heft == (r.get('zaehlt') == 'nein') == (r.get('form') == 'anwenden'), (k, heft, r.get('zaehlt'), r.get('form'))
            if heft: assert r['y'] == 'zahl' and (r['o'].get('toleranz') or 0) > 0, k
            zeilen.append({'k': k, 'e': ein['id'], 't': t, 'max_r': ein['max_r'], 'r': r['r'], 'lz': r['l'], 'heft': heft, 'regel': regel, 'fb': gut,
                           'a': {f: r[f] for f in r if f != 'r'} | {'r': r['r']}})
    assert len(zeilen) == 63 and sum(z['heft'] for z in zeilen) == 27, (len(zeilen), sum(z['heft'] for z in zeilen))
    return zeilen, weg_alle


HILFEN = r"""-- HEFT7 Hilfen (pg_temp, nur in dieser Sitzung)
select set_config('lock_timeout', '3s', true), set_config('statement_timeout', '300s', true);
-- Prüfsummen bestehender Daten (die neuen Aufgaben und ihre Regeln/Fehlbilder ausgenommen)
create or replace function pg_temp.hk_fp() returns text language plpgsql as $f$
declare v jsonb := '{}'; t text; s text;
begin
  v := v || jsonb_build_object('aufgabe', (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select id from hk_neu)));
  v := v || jsonb_build_object('aufgabe_fehlbild', (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x where x.aufgabe_id not in (select id from hk_neu)));
  v := v || jsonb_build_object('aufgabe_regel', (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x where x.aufgabe_id not in (select id from hk_neu)));
  foreach t in array array['karte_stand', 'lernziel_stand', 'sterne', 'route', 'testsitzung', 'versuch', 'misch_ausgabe', 'einheit', 'thema', 'etappe_text', 'zuordnung',
                           'reise_stadt', 'regel', 'aufgabe_vtest', 'ziel', 'ziel_cache', 'wdh_runde', 'wdh_runde_etappe', 'abgelegt'] loop
    if to_regclass('schule.' || t) is not null then
      execute format('select md5(coalesce(string_agg(x::text, %L order by x::text), %L)) from schule.%I x', '|', '', t) into s;
      v := v || jsonb_build_object(t, s);
    end if;
  end loop;
  return v::text;
end $f$;
create or replace function pg_temp.hk_fp_diff(p_vor text) returns text language sql as $f$
  select string_agg(k, ', ') from jsonb_each_text(pg_temp.hk_fp()::jsonb) n(k, v) where p_vor::jsonb->>k is distinct from n.v;
$f$;
-- Karten-Regeln je Etappe (müssen gleich bleiben) und Verstehens-Regel (VTEST-S2) je Etappe
create or replace function pg_temp.hk_regeln() returns jsonb language plpgsql as $f$
declare z record; v jsonb := '{}'; w jsonb;
begin
  for z in select distinct e, lz from hk_zeile order by e, lz loop
    w := jsonb_build_object('ziel', schule.karte_ziel(z.e, z.lz));
    if to_regprocedure('schule.karte_typen_noetig(bigint, text)') is not null then w := w || jsonb_build_object('typen_noetig', schule.karte_typen_noetig(z.e, z.lz)); end if;
    if to_regprocedure('schule.karte_schwer_noetig(bigint, text)') is not null then w := w || jsonb_build_object('schwer_noetig', schule.karte_schwer_noetig(z.e, z.lz)); end if;
    if to_regprocedure('schule.karte_anwenden_noetig(bigint, text)') is not null then w := w || jsonb_build_object('anwenden_noetig', schule.karte_anwenden_noetig(z.e, z.lz)); end if;
    if to_regprocedure('schule.karte_verstehen_noetig(bigint, text)') is not null then w := w || jsonb_build_object('verstehen_noetig', schule.karte_verstehen_noetig(z.e, z.lz)); end if;
    v := v || jsonb_build_object(z.e || ':' || z.lz, w);
  end loop;
  return v;
end $f$;
-- je Kind (liest nur): Stufen aller Flüge, Schuljahr (alle Schularten/Klassen), Ziel, nachbessern, Verstehens-Pflicht je neue Etappe, Etappen-Stand der drei Einheiten
create or replace function pg_temp.hk_kinder() returns jsonb language plpgsql as $f$
declare l record; z record; v jsonb := '[]'; vp jsonb; es jsonb; st text; sj text; ss text; zl text; nb text;
begin
  for l in select x.id from schule.lernender x order by x.id loop
    vp := '{}'; es := '{}';
    if to_regprocedure('schule.karte_verstehen_pflicht(schule.karte_stand, bigint, bigint, text)') is not null then
      for z in select distinct e, lz from hk_zeile order by e, lz loop
        vp := vp || jsonb_build_object(z.e || ':' || z.lz, (select schule.karte_verstehen_pflicht(k, l.id, z.e, z.lz)
                                                              from (select 1) d left join schule.karte_stand k on k.lernender_id = l.id and k.einheit_id = z.e and k.lernziel = z.lz));
      end loop;
    end if;
    if to_regprocedure('schule.etappen_stand(bigint, bigint)') is not null then
      for z in select distinct e from hk_zeile order by e loop es := es || jsonb_build_object(z.e::text, md5(coalesce(schule.etappen_stand(l.id, z.e)::text, ''))); end loop;
    end if;
    st := null; sj := null; ss := null; zl := null; nb := null;   -- optionale Funktionen je eigenem Zweig (erst beim Ausführen geplant)
    if to_regprocedure('schule.thema_stufe(bigint, bigint)') is not null then
      select md5(coalesce(string_agg(t.id || ':' || coalesce(schule.thema_stufe(l.id, t.id)::text, ''), '|' order by t.id), '')) into st from schule.thema t; end if;
    if to_regprocedure('schule.schuljahr_fluege_alle(bigint, boolean)') is not null then
      select md5(coalesce(string_agg(f::text, '|' order by f::text), '')) into sj from schule.schuljahr_fluege_alle(l.id, false) f; end if;
    if to_regprocedure('schule.schuljahr_stand(bigint)') is not null then ss := md5(coalesce(schule.schuljahr_stand(l.id)::text, '')); end if;
    if to_regprocedure('schule.ziel_rechnen(bigint)') is not null then zl := md5(coalesce((schule.ziel_rechnen(l.id) - 'gerechnet_am')::text, '')); end if;
    if to_regprocedure('schule.nachbessern(bigint)') is not null then nb := md5(coalesce(schule.nachbessern(l.id)::text, '')); end if;
    v := v || jsonb_build_object('l', l.id, 'stufen', st, 'schuljahr', sj, 'schuljahr_stand', ss, 'ziel', zl, 'nachbessern', nb,
      'verstehen_pflicht', vp, 'etappen_stand', es);
  end loop;
  return v;
end $f$;
"""


def paket(probe):
    zeilen, weg = daten()
    js = json.dumps(zeilen, ensure_ascii=False, separators=(',', ':'))
    assert '$hj$' not in js and '$hk7$' not in js
    n_fb = sum(len(z['fb']) for z in zeilen)
    n_rg = sum(1 for z in zeilen if z['regel'])
    einh = sorted({(z['e'], z['t'], z['max_r']) for z in zeilen})
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- HEFT7 Vorrats-Runde rollend-heft7 ({titel}). Erzeugt von tools/heft7_sql.py – nicht von Hand ändern. Test: tools/tests/heft7_test.py.
-- 63 Übungsaufgaben (HK7-V001…V063) für 9 Konstruktions-Etappen in {', '.join(f'{e} ({t}, max_r {m})' for e, t, m in einh)}:
--   27 Heft (zahl mit loesung.toleranz, frage.heft = true, form anwenden, zaehlt nein), 18 Plan ordnen (verfahren_waehlen), 18 Fehler finden (fehler_detektiv).
--   {n_rg} Regelzuordnungen, {n_fb} Fehlbilder. Plätze max_r + 1000·{RUNDE} + Platz (Runde heft7 = {RUNDE}). Nur INSERT: schule.aufgaben_einfuegen,
--   schule.aufgabe_regel, schule.aufgabe_fehlbild. Kein DROP, kein DELETE, kein UPDATE bestehender Zeilen.
-- PRÜFUNGEN (Abbruch): Bestand bis max_r unverändert, Plätze frei, jede Aufgabe genau einmal eingefügt; jedes Fehlbild an der Datenbank nachgeprüft
--   (fehlbild_probeantwort, antwort_bewerten falsch, fehlbild_finden); Prüfsummen aller bestehenden Daten gleich; Karten-Regeln je Etappe (karte_ziel,
--   typen/schwer/anwenden nötig) gleich; je Kind Stufen aller Flüge, Schuljahr, Ziel, nachbessern gleich.
-- NACHWEISE im Bericht:
--   (1) Heft-Aufgaben zählen nicht: aufgabe_zaehlt = false; an den echten Funktionen gezogen – wdh_aufgabe_waehlen (Wiederholung und Mischkarte, {ZIEHEN}×
--       je Kind × Etappe × Art) und mischkarten_waehlen (je Kind × Einheit): nie eine Heft-Aufgabe; misch_gueltig für jede Heft-Aufgabe falsch;
--       nur in der Probe: karte_buchen mit richtiger Heft-Antwort ändert die Karte des Kindes nicht.
--   (2) Toleranz: antwort_bewerten (Zahl) liest loesung.wert, loesung.toleranz (|Antwort − wert| <= toleranz, Grenze eingeschlossen), loesung.einheit
--       (wird aus der Antwort entfernt), Komma als Dezimalzeichen (Punkt = Formfehler). Je Heft-Aufgabe geprüft: wert, knapp innerhalb (wert + toleranz),
--       mit Einheit, knapp außerhalb (wert + toleranz + 0,1) -> falsch, Punkt statt Komma -> Formfehler.
--   (3) Form-Takt: je Etappe Übungen gesamt / zählend / mit form je Stufe vorher-nachher (die App nimmt Formen nur auf jedem form_jede-ten Platz).
--   (4) Verstehens-Regel: karte_verstehen_noetig je Etappe vorher/nachher; Plan ordnen/Fehler finden sind Verstehens-Formen (zählen) – wird dadurch für
--       ein Kind eine Verstehens-Pflicht neu (karte_verstehen_pflicht), bricht das Einspielen ab (Probe: NICHT bestanden).
-- Zustand: keine der 63 da -> einspielen; alle 63 da (gleicher Platz, gleiche Frage, Regeln/Fehlbilder vollständig) -> „schon eingespielt, nichts
-- geändert“; sonst Abbruch. Eine Transaktion; lock_timeout 3 s, statement_timeout 300 s.
do $hk7$
declare
  v_d constant jsonb := $hj${js}$hj$::jsonb;
  v_probe constant boolean := {'true' if probe else 'false'};
  x jsonb; f jsonb; r record; q record; fehler text[] := '{{}}'; v_stop text[] := '{{}}'; v_n int; v_id bigint; v_da int := 0; v_zustand text; v_b jsonb; v_v jsonb;
  v_fp text; v_reg_vor jsonb; v_reg_nach jsonb; v_kind_vor jsonb; v_kind_nach jsonb; v_takt_vor jsonb; v_takt_nach jsonb; v_zieh jsonb := '{{}}'::jsonb;
  v_heft_gezogen int := 0; v_zuege int := 0; v_neu_gezogen int := 0; v_misch_n int := 0; v_tol jsonb := '[]'::jsonb; v_n_rg int := 0; v_n_fb int := 0; v_kb jsonb := '{{}}'::jsonb;
  v_vp jsonb := '[]'::jsonb; v_kurz jsonb; v_w numeric; v_t numeric; v_e text; v_ant text;
begin
  -- 0. Vorbedingungen
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null
     or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null or to_regprocedure('schule.aufgabe_zaehlt(schule.aufgabe)') is null
     or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null
     or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.karte_ziel(bigint, text)') is null
     or not exists (select 1 from information_schema.columns where table_schema = 'schule' and table_name = 'aufgabe' and column_name = 'zaehlt')
     or position('zaehlt' in pg_get_functiondef('schule.aufgaben_einfuegen(bigint, jsonb)'::regprocedure)) = 0 then
    raise exception 'HEFT7 ABBRUCH – nichts geändert: Voraussetzung fehlt (RB-S, FT-S: form/zaehlt in aufgaben_einfuegen)'; end if;
  create temp table if not exists hk_zeile (nr int primary key, k text, e bigint, t text, max_r int, r int, lz text, heft boolean, regel text, fb jsonb, a jsonb) on commit drop;
  create temp table if not exists hk_neu (id bigint primary key, nr int) on commit drop;
  truncate hk_zeile; truncate hk_neu;   -- nur die Hilfstabellen dieser Sitzung
  insert into hk_zeile select o::int, z->>'k', (z->>'e')::bigint, z->>'t', (z->>'max_r')::int, (z->>'r')::int, z->>'lz', (z->>'heft')::boolean, z->>'regel', z->'fb', z->'a'
    from jsonb_array_elements(v_d) with ordinality q(z, o);
  -- 1. Einheiten, Etappen, Bestand bis max_r
  for r in select distinct e, t, max_r from hk_zeile order by e loop
    if not exists (select 1 from schule.einheit en join schule.thema th on th.id = en.thema_id where en.id = r.e and th.schluessel = r.t and en.status in ('freigegeben', 'geprueft')) then
      fehler := fehler || format('Einheit %s gehört nicht zu %s oder ist nicht freigegeben', r.e, r.t); continue; end if;
    if (select coalesce(max(reihenfolge), 0) from schule.aufgabe where einheit_id = r.e and pool = 'uebung' and reihenfolge <= r.max_r) <> r.max_r then
      fehler := fehler || format('Einheit %s: Bestand bis max_r %s nicht wie erwartet', r.e, r.max_r); end if;
    for q in select distinct lz from hk_zeile where e = r.e loop
      if not exists (select 1 from schule.einheit en, jsonb_array_elements(en.inhalt->'etappen') y where en.id = r.e and y->>'lernziel' = q.lz) then
        fehler := fehler || format('Einheit %s: Etappe %s fehlt', r.e, q.lz); end if;
    end loop;
  end loop;
  -- 2. Zustand
  for r in select * from hk_zeile loop
    select count(*), min(t.id) into v_n, v_id from schule.aufgabe t where t.einheit_id = r.e and t.reihenfolge = r.r;
    if v_n = 0 then continue; end if;
    if v_n = 1 and exists (select 1 from schule.aufgabe t where t.id = v_id and t.pool = 'uebung' and t.frage = r.a->'f' and t.variante_gruppe = r.lz) then
      v_da := v_da + 1; insert into hk_neu values (v_id, r.nr);
    else fehler := fehler || format('%s: Platz %s in Einheit %s schon belegt', r.k, r.r, r.e); end if;
  end loop;
  v_zustand := case when v_da = 0 then 'alt' when v_da = 63 then 'neu' else 'teil' end;
  if v_zustand = 'teil' then fehler := fehler || format('Teilstand: %s von 63 schon da', v_da); end if;
  if cardinality(fehler) > 0 then raise exception 'HEFT7 ABBRUCH – nichts geändert: %', array_to_string(fehler[1:30], ' | '); end if;

  -- 3. Stand vorher
  v_fp := pg_temp.hk_fp(); v_reg_vor := pg_temp.hk_regeln(); v_kind_vor := pg_temp.hk_kinder();
  select jsonb_object_agg(qq.k, qq.w) into v_takt_vor from (
    select z.e || ':' || z.lz k, jsonb_build_object('uebung', count(a.id), 'zaehlend', count(a.id) filter (where schule.aufgabe_zaehlt(a)),
             'form_je_stufe', (select jsonb_object_agg(s, n) from (select b.stufe s, count(*) n from schule.aufgabe b where b.einheit_id = z.e and b.variante_gruppe = z.lz
                                 and b.pool = 'uebung' and b.freigegeben and b.form is not null group by b.stufe) y)) w
      from (select distinct e, lz from hk_zeile) z left join schule.aufgabe a on a.einheit_id = z.e and a.variante_gruppe = z.lz and a.pool = 'uebung' and a.freigegeben
     group by z.e, z.lz) qq;

  -- 4. Einspielen
  if v_zustand = 'alt' then
    for r in select e, jsonb_agg(a order by nr) auf, count(*) n from hk_zeile group by e order by e loop
      v_n := schule.aufgaben_einfuegen(r.e, r.auf);
      if v_n <> r.n then raise exception 'HEFT7 ABBRUCH – nichts geändert: Einheit %: % von % Aufgaben eingefügt', r.e, v_n, r.n; end if;
    end loop;
    for r in select * from hk_zeile loop
      select count(*), min(t.id) into v_n, v_id from schule.aufgabe t
       where t.einheit_id = r.e and t.reihenfolge = r.r and t.pool = 'uebung' and t.frage = r.a->'f' and t.variante_gruppe = r.lz;
      if v_n <> 1 then raise exception 'HEFT7 ABBRUCH – nichts geändert: % nicht genau einmal gefunden', r.k; end if;
      insert into hk_neu values (v_id, r.nr);
      if r.regel is not null then insert into schule.aufgabe_regel (aufgabe_id, regel) values (v_id, r.regel); v_n_rg := v_n_rg + 1; end if;
      for f in select * from jsonb_array_elements(r.fb) loop
        insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
        values (v_id, (f->>'nr')::smallint, f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel');
        v_n_fb := v_n_fb + 1;
      end loop;
    end loop;
  end if;
  -- 5. Prüfen: Felder, Regel, Fehlbilder, Toleranz
  for r in select z.*, n.id, ag as aufg from hk_zeile z join hk_neu n on n.nr = z.nr join schule.aufgabe ag on ag.id = n.id loop
    if (r.aufg).form is distinct from r.a->>'form' or (r.aufg).zaehlt is distinct from r.a->>'zaehlt' or (r.aufg).loesung is distinct from r.a->'o' or (r.aufg).antworttyp is distinct from r.a->>'y'
       or (r.aufg).stufe is distinct from (r.a->>'s')::smallint or not (r.aufg).freigegeben then
      fehler := fehler || format('%s: Felder der Aufgabe %s nicht wie im Paket', r.k, r.id); end if;
    if schule.aufgabe_zaehlt(r.aufg) = r.heft then fehler := fehler || format('%s: aufgabe_zaehlt %s', r.k, schule.aufgabe_zaehlt(r.aufg)); end if;
    if r.heft and not coalesce(((r.aufg).frage->>'heft')::boolean, false) then fehler := fehler || format('%s: frage.heft fehlt', r.k); end if;
    if (select g.regel from schule.aufgabe_regel g where g.aufgabe_id = r.id) is distinct from r.regel then fehler := fehler || format('%s: Regel fehlt/anders', r.k); end if;
    if (select count(*) from schule.aufgabe_fehlbild y where y.aufgabe_id = r.id) <> jsonb_array_length(r.fb) then fehler := fehler || format('%s: Zahl der Fehlbilder', r.k); end if;
    for f in select * from jsonb_array_elements(r.fb) loop
      if not exists (select 1 from schule.aufgabe_fehlbild y where y.aufgabe_id = r.id and y.nr = (f->>'nr')::smallint
                      and (y.art, y.luecke, y.wert, y.beschreibung, y.fehlbild, y.regel) is not distinct from (f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel')) then
        fehler := fehler || format('%s: Fehlbild %s fehlt/anders', r.k, f->>'nr'); continue; end if;
      v_v := schule.fehlbild_probeantwort(r.aufg, f->>'art', (f->>'luecke')::int, f->>'wert');
      v_b := schule.antwort_bewerten(r.aufg, v_v);
      if not coalesce((v_b->>'format_ok')::boolean, false) or coalesce((v_b->>'richtig')::boolean, true) then
        fehler := fehler || format('%s: Fehlbild %s – %s nicht gültig und falsch (%s)', r.k, f->>'nr', v_v, v_b); continue; end if;
      if schule.fehlbild_finden(r.aufg, v_v) is distinct from (f->>'nr')::smallint then fehler := fehler || format('%s: Fehlbild %s nicht wiedererkannt', r.k, f->>'nr'); end if;
    end loop;
    -- richtige Lösung
    v_v := case (r.aufg).antworttyp when 'zahl' then jsonb_build_object('wert', replace(((r.aufg).loesung->>'wert'), '.', ',')) when 'auswahl' then jsonb_build_object('index', (r.aufg).loesung->'index') end;
    if v_v is not null and not coalesce((schule.antwort_bewerten(r.aufg, v_v)->>'richtig')::boolean, false) then fehler := fehler || format('%s: Lösung nicht richtig bewertet', r.k); end if;
    -- (2) Toleranz der Heft-Aufgaben
    if r.heft then
      v_w := ((r.aufg).loesung->>'wert')::numeric; v_t := ((r.aufg).loesung->>'toleranz')::numeric; v_e := (r.aufg).loesung->>'einheit';
      v_b := jsonb_build_object(
        'innen', schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace((v_w + v_t)::text, '.', ',')))->'richtig',
        'innen_unten', schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace((v_w - v_t)::text, '.', ',')))->'richtig',
        'mit_einheit', schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace((v_w + v_t / 2)::text, '.', ',') || ' ' || coalesce(v_e, '')))->'richtig',
        'aussen', schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace((v_w + v_t + 0.1)::text, '.', ',')))->'richtig',
        'aussen_unten', schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace((v_w - v_t - 0.1)::text, '.', ',')))->'richtig',
        'punkt', schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', (v_w + 0.1)::text))->'format_ok');
      if v_b is distinct from jsonb_build_object('innen', true, 'innen_unten', true, 'mit_einheit', true, 'aussen', false, 'aussen_unten', false, 'punkt', false)
         and not (v_b - 'punkt') = jsonb_build_object('innen', true, 'innen_unten', true, 'mit_einheit', true, 'aussen', false, 'aussen_unten', false) then
        fehler := fehler || format('%s: Toleranz %s (wert %s, toleranz %s, einheit %s)', r.k, v_b, v_w, v_t, v_e); end if;
      v_tol := v_tol || jsonb_build_object('k', r.k, 'wert', v_w, 'toleranz', v_t, 'einheit', v_e, 'fehlbilder', jsonb_array_length(r.fb), 'punkt_ok', v_b->'punkt');
    end if;
  end loop;
  if (select count(*) from hk_neu) <> 63 then fehler := fehler || format('%s statt 63 Aufgaben', (select count(*) from hk_neu)); end if;
  if cardinality(fehler) > 0 then raise exception 'HEFT7 ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;

  -- 6. Stand nachher: Bestand, Karten-Regeln, je Kind
  if pg_temp.hk_fp() is distinct from v_fp then raise exception 'HEFT7 ABBRUCH – nichts geändert: bestehende Daten verändert: %', pg_temp.hk_fp_diff(v_fp); end if;
  v_reg_nach := pg_temp.hk_regeln(); v_kind_nach := pg_temp.hk_kinder();
  for q in select k, v_reg_vor->k vor, v_reg_nach->k nach from jsonb_object_keys(v_reg_nach) k loop
    if (q.vor - 'verstehen_noetig') is distinct from (q.nach - 'verstehen_noetig') then fehler := fehler || format('Etappe %s: Karten-Regel geändert %s -> %s', q.k, q.vor, q.nach); end if;
  end loop;
  for x in select jsonb_array_elements(v_kind_nach) loop
    v_v := (select y from jsonb_array_elements(v_kind_vor) y where y->'l' = x->'l');
    for q in select k from unnest(array['stufen', 'schuljahr', 'schuljahr_stand', 'ziel', 'nachbessern']) k loop
      if v_v->q.k is distinct from x->q.k then fehler := fehler || format('Kind %s: %s geändert', x->>'l', q.k); end if;
    end loop;
    for q in select k from jsonb_object_keys(x->'verstehen_pflicht') k loop
      if (v_v#>array['verstehen_pflicht', q.k]) is distinct from (x#>array['verstehen_pflicht', q.k]) then
        v_vp := v_vp || jsonb_build_object('kind', x->'l', 'etappe', q.k, 'vorher', v_v#>array['verstehen_pflicht', q.k], 'nachher', x#>array['verstehen_pflicht', q.k]); end if;
    end loop;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'HEFT7 ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;
  select jsonb_object_agg(qq.k, qq.w) into v_takt_nach from (
    select z.e || ':' || z.lz k, jsonb_build_object('uebung', count(a.id), 'zaehlend', count(a.id) filter (where schule.aufgabe_zaehlt(a)),
             'form_je_stufe', (select jsonb_object_agg(s, n) from (select b.stufe s, count(*) n from schule.aufgabe b where b.einheit_id = z.e and b.variante_gruppe = z.lz
                                 and b.pool = 'uebung' and b.freigegeben and b.form is not null group by b.stufe) y),
             'heft_je_stufe', (select jsonb_object_agg(s, n) from (select b.stufe s, count(*) n from schule.aufgabe b where b.id in (select id from hk_neu)
                                 and b.einheit_id = z.e and b.variante_gruppe = z.lz and coalesce((b.frage->>'heft')::boolean, false) group by b.stufe) y)) w
      from (select distinct e, lz from hk_zeile) z left join schule.aufgabe a on a.einheit_id = z.e and a.variante_gruppe = z.lz and a.pool = 'uebung' and a.freigegeben
     group by z.e, z.lz) qq;

  -- 7. (1) Heft-Aufgaben an den echten Auswahlfunktionen
  if to_regprocedure('schule.wdh_aufgabe_waehlen(bigint, bigint, text, boolean)') is not null then
    for q in select l.id l, z.e, z.lz, m.misch from schule.lernender l cross join (select distinct e, lz from hk_zeile) z cross join (values (false), (true)) m(misch) loop
      for v_n in 1 .. {ZIEHEN} loop
        v_id := schule.wdh_aufgabe_waehlen(q.l, q.e, q.lz, q.misch);
        v_zuege := v_zuege + 1;
        if v_id in (select n.id from hk_neu n join hk_zeile z on z.nr = n.nr where z.heft) then v_heft_gezogen := v_heft_gezogen + 1; end if;
        if v_id in (select id from hk_neu) then v_neu_gezogen := v_neu_gezogen + 1; end if;
      end loop;
    end loop;
  end if;
  if to_regprocedure('schule.mischkarten_waehlen(bigint, bigint, integer)') is not null then
    for q in select l.id l, z.e from schule.lernender l cross join (select distinct e from hk_zeile) z loop
      for v_n in 1 .. 3 loop
        v_v := schule.mischkarten_waehlen(q.l, q.e, 50);
        v_misch_n := v_misch_n + coalesce(jsonb_array_length(v_v), 0);
        if exists (select 1 from jsonb_array_elements(coalesce(v_v, '[]'::jsonb)) y join hk_neu n on n.id = (y->>'id')::bigint join hk_zeile z on z.nr = n.nr where z.heft) then
          v_heft_gezogen := v_heft_gezogen + 1; end if;
      end loop;
    end loop;
  end if;
  if to_regprocedure('schule.misch_gueltig(bigint, schule.aufgabe, jsonb)') is not null then
    for q in select l.id l, ag as t from schule.lernender l cross join (hk_neu n join hk_zeile z on z.nr = n.nr and z.heft join schule.aufgabe ag on ag.id = n.id) loop
      if schule.misch_gueltig(q.l, q.t, '{{"misch": true}}'::jsonb) then fehler := fehler || format('misch_gueltig wahr für Heft-Aufgabe %s (Kind %s)', (q.t).id, q.l); end if;
    end loop;
  end if;
  if v_heft_gezogen > 0 then fehler := fehler || format('Heft-Aufgabe %s-mal gezogen (Wiederholung/Mischkarte)', v_heft_gezogen); end if;
  v_zieh := jsonb_build_object('wiederholung_misch_zuege', v_zuege, 'davon_neue_aufgaben', v_neu_gezogen, 'mischkarten_gesehen', v_misch_n, 'heft_gezogen', v_heft_gezogen);
  if pg_temp.hk_fp() is distinct from v_fp then fehler := fehler || format('Auswahlfunktionen haben geschrieben: %s', pg_temp.hk_fp_diff(v_fp)); end if;
  if cardinality(fehler) > 0 then raise exception 'HEFT7 ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;
  -- Verstehens-Pflicht neu für ein Kind -> Entscheidung (Einspielen bricht ab)
  if jsonb_array_length(v_vp) > 0 then v_stop := v_stop || format('Verstehens-Pflicht ändert sich für Kinder: %s', v_vp); end if;
  v_kurz := jsonb_build_object('zustand', case v_zustand when 'alt' then 'eingespielt' else 'schon eingespielt, nichts geändert' end, 'runde', 'heft7 = {RUNDE}',
    'aufgaben', (select count(*) from hk_neu), 'heft', (select count(*) from hk_zeile where heft), 'regeln_neu', v_n_rg, 'fehlbilder_neu', v_n_fb,
    'ziehung', v_zieh, 'karten_regeln_vorher', v_reg_vor, 'verstehen_noetig_geaendert',
      (select coalesce(jsonb_agg(k), '[]'::jsonb) from jsonb_object_keys(v_reg_nach) k where v_reg_vor#>array[k, 'verstehen_noetig'] is distinct from v_reg_nach#>array[k, 'verstehen_noetig']),
    'verstehen_pflicht_neu', v_vp, 'etappen_stand_geaendert',
      (select coalesce(jsonb_agg(xx->'l'), '[]'::jsonb) from jsonb_array_elements(v_kind_nach) xx where xx->'etappen_stand' is distinct from (select y->'etappen_stand' from jsonb_array_elements(v_kind_vor) y where y->'l' = xx->'l')),
    'takt_vorher', v_takt_vor, 'takt_nachher', v_takt_nach, 'toleranz', v_tol);
  if v_probe then
    -- nur in der Probe (wird zurückgerollt): richtige Antwort auf jede Heft-Aufgabe für jedes Kind über karte_buchen -> Karte unverändert
    for q in select l.id l, n.id a, z.e, z.lz from schule.lernender l cross join (hk_neu n join hk_zeile z on z.nr = n.nr and z.heft) loop
      v_v := (select to_jsonb(k) from schule.karte_stand k where k.lernender_id = q.l and k.einheit_id = q.e and k.lernziel = q.lz);
      perform schule.karte_buchen(q.l, q.a, true, 0::smallint, clock_timestamp());
      if (select to_jsonb(k) from schule.karte_stand k where k.lernender_id = q.l and k.einheit_id = q.e and k.lernziel = q.lz) is distinct from v_v then
        v_stop := v_stop || format('karte_buchen zählt Heft-Aufgabe %s (Kind %s)', q.a, q.l); end if;
    end loop;
    raise exception 'HEFT7 PROBELAUF % – % – ALLES zurückgerollt (nichts eingespielt)',
      case when cardinality(v_stop) = 0 then 'bestanden' else 'NICHT bestanden (Einspielen würde abbrechen: ' || array_to_string(v_stop, ' | ') || ')' end, v_kurz::text;
  end if;
  if cardinality(v_stop) > 0 then raise exception 'HEFT7 ABBRUCH – nichts geändert: %', array_to_string(v_stop, ' | '); end if;
  if v_zustand = 'neu' then raise notice 'HEFT7 schon eingespielt, nichts geändert – %', v_kurz::text;
  else raise notice 'HEFT7 eingespielt – %', v_kurz::text; end if;
end $hk7$;
"""
    return HILFEN + s


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'heft7_einspielen.sql': e, AUS / 'heft7_probe.sql': paket(True)}


def main(argv):
    pruefen = '--pruefen' in argv
    falsch = 0
    for pfad, inhalt in dateien().items():
        if pruefen:
            if not pfad.exists() or pfad.read_text(encoding='utf-8') != inhalt:
                print(f'nicht auf dem Stand: {pfad.relative_to(WURZEL)}', file=sys.stderr); falsch += 1
        else:
            pfad.write_text(inhalt, encoding='utf-8')
            print(f'{pfad.relative_to(WURZEL)}  {len(inhalt.encode())} Bytes  md5 {md5(inhalt)}')
    if not pruefen:
        z, weg = daten()
        print(f'{len(z)} Aufgaben, {sum(len(x["fb"]) for x in z)} Fehlbilder, {sum(1 for x in z if x["regel"])} Regeln; nicht übernommen: {weg}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
