#!/usr/bin/env python3
"""LÜCKEN58: Einspiel- und Probe-Paket für die fünf neuen Etappen der Lehrplan-Lücken Klasse 5/6 (Schreiber-Auftrag schreiber-luecken58).

  18 zahlen.rechengesetze      zahlenfolge  (nach sach)       Kür für alle
  26 groessen.proportional     Teil 2 (Thema 276): graph (nach pruefen), faktor (nach graph)   Pflicht rs_I, rs_II_III; Kür gym_by, MYP
  26 groessen.proportional     Teil 1 (Thema 26):  verhaeltnis (nach geschickt)                 Pflicht rs_I, rs_II_III; Kür gym_by, MYP
  99 messen.flaechen_vielecke  herleiten   (nach trapez)    Pflicht gym_by; Kür Realschule und MYP

Verfahren wie KL7-L (tools/kl7l_sql.py), Unterschiede: Pflicht je Gruppe steht je Etappe fest (Gruppen-Liste), auch dort, wo pflicht_je_schulart
fehlt (dann wird der Eintrag der Gruppe aus der wirksamen Liste angelegt); keine Lehrplan-Zuordnung geändert (nur Bericht); keine Aufgaben-Regel;
die Probe fängt ihren eigenen Lauf in einem inneren Block ab, rollt zurück, prüft die Schreib-Zähler DANACH und meldet unter 600 Zeichen.

Erzeugt
  supabase/migrations/20261218_luecken58_neue_etappen.sql  (= tools/tests/aus/luecken58_einspielen.sql, byteidentisch)
  tools/tests/aus/luecken58_probe.sql
Aufruf:  python3 -I tools/luecken58_sql.py [--pruefen]
"""
import hashlib
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import regelbezug_sql as R  # noqa: E402,F401

AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20261218_luecken58_neue_etappen.sql'
SCHREIBER_COMMIT = 'schreiber-luecken58'
GRUPPEN = ('gym_by', 'rs_I', 'rs_II_III', 'myp_standard', 'myp_extended')

# (Stamm-Thema, Teil, Lernziel, Anker = Etappe davor, Pflicht-Gruppen, Stadt)
# Städte: GeoNames (geonames.org, Koordinaten auf 3 Stellen), noch nicht im Reise-Aufbau verwendet; Land = das Reise-Land des Teils (Probe meldet die Land-Nr.).
ETAPPEN = [
    (18, 1, 'zahlenfolge', 'sach', [],
     {'name': 'Biel/Bienne', 'b': 47.137, 'l': 7.246, 'g': 2661513, 'gn': 'Biel/Bienne'}),
    (26, 2, 'graph', 'pruefen', ['rs_I', 'rs_II_III'],
     {'name': 'Mandeville', 'b': 18.042, 'l': -77.507, 'g': 3489577, 'gn': 'Mandeville'}),
    (26, 2, 'faktor', 'graph', ['rs_I', 'rs_II_III'],
     {'name': 'Port Antonio', 'b': 18.179, 'l': -76.452, 'g': 3489005, 'gn': 'Port Antonio'}),
    (26, 1, 'verhaeltnis', 'geschickt', ['rs_I', 'rs_II_III'],
     {'name': 'Holguín', 'b': 20.887, 'l': -76.263, 'g': 3556969, 'gn': 'Holguín'}),
    (99, 1, 'herleiten', 'trapez', ['gym_by'],
     {'name': 'Ambato', 'b': -1.249, 'l': -78.617, 'g': 3660689, 'gn': 'Ambato'}),
]
SCHLUESSEL = {18: 'zahlen.rechengesetze', 26: 'groessen.proportional', 99: 'messen.flaechen_vielecke'}


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def daten():
    fb_datei = json.loads((WURZEL / 'inhalte/plan/luecken58-fehlbilder.json').read_text(encoding='utf-8'))['aufgaben']
    fb_je = {x['schluessel']: x for x in fb_datei}
    out, n_auf, n_fb, weg_alle = [], 0, 0, {}
    for nr, (stamm, teil, lz, anker, pflicht, stadt) in enumerate(ETAPPEN, 1):
        schl = SCHLUESSEL[stamm]
        d = json.loads((WURZEL / 'inhalte/themen' / f'{schl}.json').read_text(encoding='utf-8'))
        assert d['thema_id'] == stamm
        inh = d['inhalt']
        karte = next(x for x in inh['etappen'] if x['lernziel'] == lz)
        tf = next(x for x in inh['teilfaehigkeiten'] if x['k'] == lz)
        kat = [x['lernziel'] for x in inh['etappen']]
        assert kat.index(lz) == kat.index(anker) + 1, (lz, anker)
        assert lz in inh['bewertung']['lernziele_vertiefung'] and lz not in inh['bewertung']['lernziele_pflicht']
        kann = json.loads((WURZEL / 'inhalte/kann' / f'{schl}.json').read_text(encoding='utf-8'))['etappen'][lz]
        aufgaben = []
        for i, a in enumerate(d['aufgaben']):
            if a['l'] != lz: continue
            x = {k: v for k, v in a.items() if k not in ('c', 'zahl')}
            e = fb_je.get(f'T:{schl}#{i}')
            fb = []
            if e:
                assert e['lernkarte'] == lz
                gut, weg = R.fehlbilder(e, x)
                fb = gut
                for g, c in weg.items(): weg_alle[g] = weg_alle.get(g, 0) + c
            x['fb'] = fb
            aufgaben.append(x)
            n_fb += len(fb)
        assert len(aufgaben) == 30, (lz, len(aufgaben))
        n_auf += len(aufgaben)
        out.append({'nr': nr, 'stamm': stamm, 'teil': teil, 'lz': lz, 'anker': anker, 'pflicht': pflicht, 'stadt': stadt,
                    'karte': karte, 'tf': tf, 'kann': kann, 'aufgaben': aufgaben})
    return out, n_auf, n_fb, weg_alle


def paket(probe):
    et, n_auf, n_fb, weg = daten()
    js = json.dumps({'etappen': et}, ensure_ascii=False, separators=(',', ':'))
    assert '$lj$' not in js and '$l58$' not in js
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    kopf = KOPF.replace('@@TITEL@@', titel).replace('@@COMMIT@@', SCHREIBER_COMMIT).replace('@@N_AUF@@', str(n_auf)).replace('@@N_FB@@', str(n_fb))
    kopf = kopf.replace('@@JS@@', js).replace('@@PROBE@@', 'true' if probe else 'false')
    mitte = MITTE.replace('@@N_AUF@@', str(n_auf)).replace('@@N_FB@@', str(n_fb)).replace('@@GRUPPEN@@', 'array' + repr(list(GRUPPEN)))
    schluss = (SCHLUSS_PROBE if probe else SCHLUSS_EINSPIEL).replace('@@COMMIT@@', SCHREIBER_COMMIT)
    if probe:
        kopf = kopf + '  begin   -- innerer Block: alles Folgende wird am Ende zurückgerollt, danach zählt die Probe nach\n'
    return HILFEN.replace('@@GRUPPEN@@', 'array' + repr(list(GRUPPEN))) + kopf + mitte + schluss


KOPF = r"""-- LÜCKEN58: fünf neue Etappen (Lehrplan-Lücken Kl. 5/6) in die Themen 18, 26 (Teil 1 und Teil 2) und 99 (@@TITEL@@).
-- Erzeugt von tools/luecken58_sql.py aus dem Schreiber-Stand @@COMMIT@@ (inhalte/themen, inhalte/kann, inhalte/plan/luecken58-fehlbilder.json) –
-- nicht von Hand ändern. Test: tools/tests/luecken58_test.py.
--   18: zahlenfolge (nach sach), Kür für alle · 26 Teil 2: graph (nach pruefen), faktor (nach graph) · 26 Teil 1: verhaeltnis (nach geschickt),
--   alle drei Pflicht in rs_I und rs_II_III, Kür in gym_by und MYP · 99: herleiten (nach trapez), Pflicht in gym_by, Kür sonst.
--   @@N_AUF@@ Aufgaben (je 18 Übung, 2 Knobel, 1 Test, 3 Korrektur, 6 Sicherung), @@N_FB@@ Fehlbilder, 5 Kann-Sätze, 5 Städte.
-- WEG wie KL7-L (Etappe in einen Teil einfügen): Teil über thema.teil_stamm/teil_nr, Einheit = schule.thema_einheit(Teil); der Anker muss dort
--   liegen. Je Etappe: Lernkarte hinter dem Anker, Teilfähigkeit, Abschnitt des Ankers, lernziele_vertiefung, Pflicht je Gruppe NUR für die
--   genannten Gruppen (wirksame Liste der Gruppe = pflicht_je_schulart[Gruppe], sonst [Schulart], sonst lernziele_pflicht; der Eintrag der Gruppe
--   wird mit der Etappe hinter dem Anker angelegt/ergänzt, auch wenn pflicht_je_schulart fehlte). Aufgaben: schule.aufgaben_einfuegen; Fehlbilder
--   (an der Datenbank nachgeprüft); Kann-Satz; Stadt im Reise-Land des Teils, folgende Städte rücken nach; Pflicht-Zeilen je Kind: pflicht_abgleichen.
--   KEINE Lehrplan-Zuordnung wird geändert (nur Bericht), KEINE Aufgaben-Regel (keine passende Kennung vorhanden).
-- SCHUTZ: kein DROP, kein DELETE; Bestehendes Zeile für Zeile gleich (Prüfsummen vorher/nachher, sonst Abbruch); Inhalt der Einheiten = alter
--   Inhalt (Pflicht je Gruppe als wirksame Listen verglichen) + genau die neuen Einträge. Abbruch bei offener Test-Sitzung in den Einheiten.
-- JE KIND (Bericht): Gruppe; je Teil Stufe, Etappen, gelandet, Pflicht (wirksam), Route; Schuljahr Klasse 5–8 (gym_by, rs_by) aus
--   schule.schuljahr_fluege_alle; Ziel (schule.ziel_rechnen). Gym-/Ziel-Zuwächse sind Bericht (Kür zählt mit), KEIN Abbruch. „Wieder offen“ = Teil
--   vorher komplett/wiederholung oder Ort fertig, nachher nicht = Befund (Probe: NICHT bestanden mit Angabe; Einspielen: Abbruch). Pflicht je Kind
--   muss zur Gruppe passen (Pflicht nur in den genannten Gruppen).
-- PROBE: derselbe Weg in einem inneren Block, der mit einer Ausnahme endet und zurückrollt; danach zählt die Probe die Schreib-Zähler (Zeilen je
--   Tabelle, Prüfsumme der Einheiten und Städte) und vergleicht sie mit dem Stand davor – das gilt auch in einer umschließenden Untertransaktion.
--   Die Abschlussmeldung (Ausnahme) ist kürzer als 600 Zeichen; der volle Bericht kommt als NOTICE.
-- Zustand: keine der fünf Etappen da -> einspielen; alle fünf vollständig da -> „schon eingespielt, nichts geändert“; sonst Abbruch.
-- Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 300 s.
do $l58$
declare
  v_d constant jsonb := $lj$@@JS@@$lj$::jsonb;
  v_probe constant boolean := @@PROBE@@;
  x jsonb; a jsonb; f jsonb; r record; fehler text[] := '{}'; v_th bigint; v_e bigint; v_n int; v_da int := 0; v_zustand text;
  v_inh jsonb; v_pos int; v_status text; v_max int; v_land bigint; v_b jsonb; v_v jsonb; v_liste jsonb; v_k text;
  v_vor jsonb; v_nach jsonb; v_kinder jsonb := '[]'::jsonb; v_wo jsonb := '[]'::jsonb; v_stop text[] := '{}'; v_ziel jsonb := '[]'::jsonb; v_kurz jsonb;
  v_n_fb int := 0; v_n_lz int := 0; v_ab_vor int; v_ab_nach int; v_befund text[] := '{}'; v_zu record; v_nneu int := 0; v_gruppe text;
  v_w_vor jsonb; v_w_nach jsonb; v_err text; v_msg text; v_rb text; v_zd jsonb := '[]'::jsonb;
  v_ft jsonb := '[]'::jsonb; v_ue jsonb := '[]'::jsonb; v_uem text := ''; v_nl jsonb; v_lz text; v_y jsonb; v_ft_n int[] := '{0,0,0,0}'; v_ftm text := '';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '300s', true);
  -- 0. Vorbedingungen
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null or to_regclass('schule.etappe_text') is null
     or to_regclass('schule.reise_stadt') is null or to_regclass('schule.reise_abweichung') is null
     or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null or to_regprocedure('schule.pflicht_abgleichen(bigint)') is null
     or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null
     or to_regprocedure('schule.thema_einheit(bigint)') is null or to_regprocedure('schule.kind_gruppe(bigint)') is null
     or to_regprocedure('schule.pflicht_lernziele(bigint, bigint)') is null
     or to_regprocedure('schule.test_bereit(bigint, bigint)') is null
     or not exists (select 1 from information_schema.columns where table_schema = 'schule' and table_name = 'thema' and column_name = 'teil_stamm') then
    raise exception 'LUECKEN58 ABBRUCH – nichts geändert: Voraussetzung fehlt (FT-A: schule.test_bereit fehlt – FT-A vorher einspielen; sonst TL-S, RB-S, RD-S, aufgaben_einfuegen, pflicht_abgleichen, pflicht_lernziele)'; end if;
  create temp table if not exists kl_ziel (nr int primary key, lz text, anker text, th bigint, e bigint, land bigint, x jsonb, ohne_stadt boolean not null default false, ohne_kann boolean not null default false) on commit drop;
  create temp table if not exists kl_neu (id bigint primary key, nr int, lz text, x jsonb) on commit drop;
  create temp table if not exists kl_vor (k text primary key, v text) on commit drop;
  truncate kl_ziel; truncate kl_neu; truncate kl_vor;   -- nur die Hilfstabellen dieser Sitzung
  v_w_vor := pg_temp.kl_zaehler();
"""

MITTE = r"""
  -- 1. Ziele auflösen
  for x in select * from jsonb_array_elements(v_d->'etappen') loop
    select count(*), min(t.id) into v_n, v_th from schule.thema t
     where (t.id = (x->>'stamm')::bigint or t.teil_stamm = (x->>'stamm')::bigint) and coalesce(t.teil_nr, 1) = (x->>'teil')::int;
    if v_n <> 1 then fehler := fehler || format('%s: Thema %s Teil %s nicht eindeutig (%s)', x->>'lz', x->>'stamm', x->>'teil', v_n); continue; end if;
    v_e := schule.thema_einheit(v_th);
    if v_e is null then fehler := fehler || format('%s: Teil %s hat keine Einheit', x->>'lz', v_th); continue; end if;
    select e.inhalt into v_inh from schule.einheit e where e.id = v_e;
    v_k := x->>'anker';
    if not exists (select 1 from jsonb_array_elements(coalesce(v_inh->'etappen', '[]'::jsonb)) q where q->>'lernziel' = x->>'anker')
       and not exists (select 1 from kl_ziel z where z.th = v_th and z.lz = v_k) then   -- Anker darf eine früher eingefügte neue Etappe sein (faktor nach graph)
      fehler := fehler || format('%s: Anker %s liegt nicht in Einheit %s (Teil %s)', x->>'lz', x->>'anker', v_e, v_th); continue; end if;
    if jsonb_typeof(v_inh#>'{bewertung,lernziele_pflicht}') is distinct from 'array' then
      fehler := fehler || format('%s: Einheit %s hat keine lernziele_pflicht', x->>'lz', v_e); continue; end if;
    select count(*), min(l.id) into v_n, v_land from schule.reise_land l where l.thema_id = v_th and l.art = 'flug';
    if v_n <> 1 then fehler := fehler || format('%s: Teil %s hat %s Reise-Länder', x->>'lz', v_th, v_n); continue; end if;
    insert into kl_ziel values ((x->>'nr')::int, x->>'lz', x->>'anker', v_th, v_e, v_land, x);
    if exists (select 1 from jsonb_array_elements(coalesce(v_inh->'etappen', '[]'::jsonb)) q where q->>'lernziel' = x->>'lz') then v_da := v_da + 1; end if;
  end loop;
  v_zustand := case v_da when 0 then 'alt' when 5 then 'neu' else 'teil' end;
  if v_zustand = 'teil' then fehler := fehler || format('Teilstand (%s von 5 Etappen schon in den Einheiten)', v_da); end if;
  if exists (select 1 from schule.testsitzung s where s.einheit_id in (select e from kl_ziel) and s.status is distinct from 'abgeschlossen' and s.abgeschlossen_am is null) then
    v_befund := v_befund || format('offene Test-Sitzung in Einheit %s – vor dem Einspielen abschließen lassen',
      (select string_agg(distinct s.einheit_id::text, ', ') from schule.testsitzung s where s.einheit_id in (select e from kl_ziel) and s.status is distinct from 'abgeschlossen' and s.abgeschlossen_am is null)); end if;
  for r in select * from kl_ziel order by nr loop
    if v_zustand = 'alt' then
      if exists (select 1 from schule.reise_stadt s where s.geonames_id = (r.x#>>'{stadt,g}')::bigint or (s.thema_id = r.th and s.lernziel = r.lz)) then
        v_befund := v_befund || format('%s: Stadt %s (GeoNames %s) oder Stadt der Etappe schon vergeben', r.lz, r.x#>>'{stadt,name}', r.x#>>'{stadt,g}');
        update kl_ziel set ohne_stadt = true where nr = r.nr; end if;
      if exists (select 1 from schule.etappe_text t where t.thema_id = r.th and t.lernziel = r.lz) then
        v_befund := v_befund || format('%s: Kann-Satz schon da', r.lz); update kl_ziel set ohne_kann = true where nr = r.nr; end if;
    end if;
  end loop;
  if cardinality(fehler) > 0 then
    raise exception 'LUECKEN58 ABBRUCH – nichts geändert: % | weitere Befunde: %', array_to_string(fehler, ' | '), array_to_string(v_befund, ' | '); end if;
  if cardinality(v_befund) > 0 and not v_probe then
    raise exception 'LUECKEN58 ABBRUCH – nichts geändert: %', array_to_string(v_befund, ' | '); end if;

  -- 2. Stand vorher (Prüfsummen und je Kind)
  if v_zustand = 'neu' then
    fehler := pg_temp.kl_zuordnen();
    if cardinality(fehler) > 0 then raise exception 'LUECKEN58 ABBRUCH – nichts geändert (Teilstand): %', array_to_string(fehler[1:20], ' | '); end if;
  end if;
  insert into kl_vor select 'fp', pg_temp.kl_fp();
  v_vor := pg_temp.kl_kinder();
  insert into kl_vor select 'inhalt:' || e.id, pg_temp.kl_ohne(e.inhalt, array(select z.lz from kl_ziel z where z.e = e.id))::text from schule.einheit e where e.id in (select e from kl_ziel)
    on conflict (k) do nothing;
  insert into kl_vor select 'einheit:' || e.id, (to_jsonb(e) - 'inhalt')::text from schule.einheit e where e.id in (select e from kl_ziel)
    on conflict (k) do nothing;
  select count(*) into v_ab_vor from schule.reise_abweichung w where w.thema_id not in (select z.th from kl_ziel z where z.ohne_stadt);

  -- 3. Einspielen
  if v_zustand = 'alt' then
    for r in select * from kl_ziel order by nr loop
      select e.inhalt, e.status into v_inh, v_status from schule.einheit e where e.id = r.e for update;
      v_pos := (select o from jsonb_array_elements(v_inh->'etappen') with ordinality q(v, o) where v->>'lernziel' = r.anker);
      if v_pos is null then raise exception 'LUECKEN58 ABBRUCH – nichts geändert: Anker % fehlt in Einheit %', r.anker, r.e; end if;
      v_inh := jsonb_set(v_inh, '{etappen}', pg_temp.kl_nach(v_inh->'etappen', v_pos, r.x->'karte'));
      v_pos := (select o from jsonb_array_elements(coalesce(v_inh->'teilfaehigkeiten', '[]'::jsonb)) with ordinality q(v, o) where v->>'k' = r.anker);
      if not exists (select 1 from jsonb_array_elements(coalesce(v_inh->'teilfaehigkeiten', '[]'::jsonb)) q where q->>'k' = r.lz) then
        v_inh := jsonb_set(v_inh, '{teilfaehigkeiten}', pg_temp.kl_nach(coalesce(v_inh->'teilfaehigkeiten', '[]'::jsonb), coalesce(v_pos, jsonb_array_length(coalesce(v_inh->'teilfaehigkeiten', '[]'::jsonb))), r.x->'tf'));
      end if;
      if jsonb_typeof(v_inh->'abschnitte') = 'array' then
        v_inh := jsonb_set(v_inh, '{abschnitte}', (select jsonb_agg(case when ab->'lernziele' ? r.anker and not ab->'lernziele' ? r.lz
                     then jsonb_set(ab, '{lernziele}', pg_temp.kl_nach(ab->'lernziele', (select o from jsonb_array_elements_text(ab->'lernziele') with ordinality q(v, o) where v = r.anker)::int, to_jsonb(r.lz)))
                     else ab end order by o) from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
      end if;
      v_inh := jsonb_set(v_inh, '{bewertung,lernziele_vertiefung}', coalesce(v_inh#>'{bewertung,lernziele_vertiefung}', '[]'::jsonb) || to_jsonb(r.lz));
      -- Pflicht NUR in den genannten Gruppen: wirksame Liste der Gruppe + Etappe hinter dem Anker (Anker fehlt: ans Ende)
      for v_k in select jsonb_array_elements_text(r.x->'pflicht') loop
        v_liste := pg_temp.kl_eff(v_inh, v_k);
        if not v_liste ? r.lz then
          v_liste := pg_temp.kl_nach(v_liste, (select o from jsonb_array_elements_text(v_liste) with ordinality q(v, o) where v = r.anker)::int, to_jsonb(r.lz));
          if jsonb_typeof(v_inh#>'{bewertung,pflicht_je_schulart}') is distinct from 'object' then
            v_inh := jsonb_set(v_inh, '{bewertung,pflicht_je_schulart}', '{}'::jsonb); end if;
          v_inh := jsonb_set(v_inh, array['bewertung', 'pflicht_je_schulart', v_k], v_liste);
        end if;
      end loop;
      if jsonb_typeof(v_inh#>'{bewertung,testaufgaben_je_lernziel}') = 'object' and (v_inh#>array['bewertung', 'testaufgaben_je_lernziel']) ? r.anker then
        v_inh := jsonb_set(v_inh, array['bewertung', 'testaufgaben_je_lernziel', r.lz], v_inh#>array['bewertung', 'testaufgaben_je_lernziel', r.anker]);
      end if;
      if v_status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = r.e; end if;   -- Schutz nur für diesen Schritt (wie TL-S)
      update schule.einheit set inhalt = v_inh where id = r.e;
      update schule.einheit set status = v_status where id = r.e;
    end loop;
    for r in select * from kl_ziel order by nr loop
      -- Aufgaben
      select coalesce(max(reihenfolge), 0) into v_max from schule.aufgabe where einheit_id = r.e;
      select jsonb_agg(q.a || jsonb_build_object('r', v_max + q.o) order by q.o) into v_v from jsonb_array_elements(r.x->'aufgaben') with ordinality q(a, o);
      v_n := schule.aufgaben_einfuegen(r.e, v_v);
      if v_n <> jsonb_array_length(r.x->'aufgaben') then
        raise exception 'LUECKEN58 ABBRUCH – nichts geändert: % von % Aufgaben eingefügt (%)', v_n, jsonb_array_length(r.x->'aufgaben'), r.lz; end if;
      -- Kann-Satz
      if not r.ohne_kann then insert into schule.etappe_text (thema_id, lernziel, kann, geaendert_am) values (r.th, r.lz, r.x->>'kann', now()); end if;
      -- Stadt: Platz = Platz der Etappe in der Einheit; folgende Städte des Landes rücken nach (zweistufig wegen der eindeutigen Reihenfolge)
      continue when r.ohne_stadt;   -- nur in der Probe möglich (Befund)
      v_pos := (select o from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') with ordinality q(v, o) where e.id = r.e and v->>'lernziel' = r.lz);
      update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = r.land and art = 'etappe' and reihenfolge >= v_pos;
      update schule.reise_stadt set reihenfolge = reihenfolge - 999 where land_id = r.land and art = 'etappe' and reihenfolge >= 1000;
      insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag)
      values ('etappe', r.land, r.th, r.e, r.lz, r.x#>>'{stadt,name}', (r.x#>>'{stadt,b}')::numeric, (r.x#>>'{stadt,l}')::numeric, (r.x#>>'{stadt,g}')::bigint,
              r.x#>>'{stadt,gn}', v_pos,
              nullif(array(select g from unnest(@@GRUPPEN@@::text[]) g, schule.einheit e
                            where e.id = r.e and jsonb_typeof(e.inhalt#>array['bewertung', 'pflicht_je_schulart', g]) = 'array'
                              and not e.inhalt#>array['bewertung', 'pflicht_je_schulart', g] ? r.lz order by g), '{}'));
    end loop;
  end if;
  -- 4. Aufgaben zuordnen (bei „neu“ schon vor dem Vorher-Stand), Fehlbilder (bei „neu“ nur prüfen)
  if v_zustand = 'alt' then fehler := pg_temp.kl_zuordnen(); end if;
  if cardinality(fehler) > 0 then raise exception 'LUECKEN58 ABBRUCH – nichts geändert: %', array_to_string(fehler[1:20], ' | '); end if;
  select count(*) into v_nneu from kl_neu;
  if v_nneu <> @@N_AUF@@ then raise exception 'LUECKEN58 ABBRUCH – nichts geändert: % statt @@N_AUF@@ neue Aufgaben', v_nneu; end if;
  if v_zustand = 'neu' and exists (select 1 from schule.aufgabe t where t.einheit_id in (select e from kl_ziel) and t.variante_gruppe in (select lz from kl_ziel)
                                    and t.id not in (select id from kl_neu)) then
    raise exception 'LUECKEN58 ABBRUCH – nichts geändert: weitere Aufgaben an den neuen Etappen'; end if;
  for r in select n.*, t as t from kl_neu n join schule.aufgabe t on t.id = n.id loop
    if exists (select 1 from schule.aufgabe_regel g where g.aufgabe_id = r.id) then fehler := fehler || format('Aufgabe %s: unerwartete Regel', r.id); end if;
    for f in select * from jsonb_array_elements(r.x->'fb') loop
      if v_zustand = 'alt' then
        insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
        values (r.id, (f->>'nr')::smallint, f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel');
        v_n_fb := v_n_fb + 1;
      end if;
      if not exists (select 1 from schule.aufgabe_fehlbild y where y.aufgabe_id = r.id and y.nr = (f->>'nr')::smallint
                      and (y.art, y.luecke, y.wert, y.beschreibung, y.fehlbild, y.regel)
                          is not distinct from (f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel')) then
        fehler := fehler || format('Aufgabe %s: Fehlbild %s fehlt oder anders', r.id, f->>'nr'); continue; end if;
      v_v := schule.fehlbild_probeantwort(r.t, f->>'art', (f->>'luecke')::int, f->>'wert');
      v_b := schule.antwort_bewerten(r.t, v_v);
      if not coalesce((v_b->>'format_ok')::boolean, false) or coalesce((v_b->>'richtig')::boolean, true) then
        fehler := fehler || format('Aufgabe %s: Fehlbild %s – Antwort %s nicht gültig und falsch (%s)', r.id, f->>'nr', v_v, v_b); continue; end if;
      if schule.fehlbild_finden(r.t, v_v) is distinct from (f->>'nr')::smallint then
        fehler := fehler || format('Aufgabe %s: Fehlbild %s an %s nicht wiedererkannt', r.id, f->>'nr', v_v); end if;
    end loop;
    if (select count(*) from schule.aufgabe_fehlbild y where y.aufgabe_id = r.id) <> jsonb_array_length(r.x->'fb') then
      fehler := fehler || format('Aufgabe %s: andere Zahl Fehlbilder', r.id); end if;
    -- die Lösung selbst wird als richtig bewertet
    v_v := case (r.t).antworttyp when 'zahl' then jsonb_build_object('wert', (r.t).loesung->'wert') when 'auswahl' then jsonb_build_object('index', (r.t).loesung->'index')
                               when 'luecken' then jsonb_build_object('werte', (r.t).loesung->'werte') end;
    if v_v is not null and not coalesce((schule.antwort_bewerten(r.t, v_v)->>'richtig')::boolean, false) then
      fehler := fehler || format('Aufgabe %s: Lösung wird nicht als richtig bewertet', r.id); end if;
  end loop;
  if (select count(*) from schule.aufgabe_fehlbild y where y.aufgabe_id in (select id from kl_neu)) <> @@N_FB@@ then
    fehler := fehler || format('%s statt @@N_FB@@ Fehlbilder', (select count(*) from schule.aufgabe_fehlbild y where y.aufgabe_id in (select id from kl_neu))); end if;
  -- Einheiten im Sollzustand?
  for r in select * from kl_ziel loop
    select e.inhalt into v_inh from schule.einheit e where e.id = r.e;
    v_v := v_inh->'etappen';
    if (select o from jsonb_array_elements(v_v) with ordinality q(v, o) where v->>'lernziel' = r.lz)
       is distinct from (select o + 1 from jsonb_array_elements(v_v) with ordinality q(v, o) where v->>'lernziel' = r.anker) then
      fehler := fehler || format('%s: steht nicht direkt hinter %s', r.lz, r.anker); end if;
    if (select v from jsonb_array_elements(v_v) q(v) where v->>'lernziel' = r.lz) is distinct from r.x->'karte' then fehler := fehler || format('%s: Lernkarte anders', r.lz); end if;
    if not coalesce(v_inh#>'{bewertung,lernziele_vertiefung}' ? r.lz, false) then fehler := fehler || format('%s: nicht in lernziele_vertiefung', r.lz); end if;
    foreach v_k in array @@GRUPPEN@@ loop
      if (pg_temp.kl_eff(v_inh, v_k) ? r.lz) is distinct from (r.x->'pflicht' ? v_k) then
        fehler := fehler || format('%s: Pflicht in %s %s', r.lz, v_k, case when pg_temp.kl_eff(v_inh, v_k) ? r.lz then 'gesetzt, soll nicht' else 'fehlt' end); end if;
    end loop;
    if not r.ohne_kann and (select t.kann from schule.etappe_text t where t.thema_id = r.th and t.lernziel = r.lz) is distinct from r.x->>'kann' then fehler := fehler || format('%s: Kann-Satz fehlt/anders', r.lz); end if;
    if not r.ohne_stadt and not exists (select 1 from schule.reise_stadt s where s.thema_id = r.th and s.lernziel = r.lz and s.geonames_id = (r.x#>>'{stadt,g}')::bigint and s.land_id = r.land) then
      fehler := fehler || format('%s: Stadt fehlt', r.lz); end if;
    if not exists (select 1 from kl_ziel z where z.th = r.th and z.ohne_stadt)    -- Stadt übersprungen (nur Probe, Befund): Reise des Teils nicht prüfbar
       and exists (select 1 from schule.reise_abweichung w where w.thema_id = r.th) then
      fehler := fehler || format('Teil %s: reise_abweichung %s', r.th, (select string_agg(w.art || ':' || coalesce(w.lernziel, ''), ', ') from schule.reise_abweichung w where w.thema_id = r.th)); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'LUECKEN58 ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;
  -- Pflicht-Zeilen je Kind (nur neue Zeilen; bestehende bleiben, siehe Prüfsumme)
  select count(*) into v_n_lz from schule.lernziel_stand;
  for r in select distinct e from kl_ziel loop perform schule.pflicht_abgleichen(r.e); end loop;
  v_n_lz := (select count(*) from schule.lernziel_stand) - v_n_lz;
  if v_zustand = 'neu' and v_n_lz <> 0 then raise exception 'LUECKEN58 ABBRUCH – nichts geändert: zweiter Lauf legt % Lernziel-Zeilen an', v_n_lz; end if;

  -- 5. Stand nachher
  if pg_temp.kl_fp() is distinct from (select v from kl_vor where k = 'fp') then
    raise exception 'LUECKEN58 ABBRUCH – nichts geändert: bestehende Daten verändert: %', pg_temp.kl_fp_diff((select v from kl_vor where k = 'fp')::jsonb); end if;
  for r in select * from kl_ziel loop
    if (select (to_jsonb(e) - 'inhalt')::text from schule.einheit e where e.id = r.e) is distinct from (select v from kl_vor where k = 'einheit:' || r.e) then
      raise exception 'LUECKEN58 ABBRUCH – nichts geändert: Einheit % außerhalb des Inhalts verändert (Status/Freigabe)', r.e; end if;
    if pg_temp.kl_ohne((select e.inhalt from schule.einheit e where e.id = r.e), array(select lz from kl_ziel where e = r.e))
       is distinct from (select v::jsonb from kl_vor where k = 'inhalt:' || r.e) then
      raise exception 'LUECKEN58 ABBRUCH – nichts geändert: Inhalt der Einheit % ist nicht „alter Inhalt + neue Etappen“', r.e; end if;
  end loop;
  select count(*) into v_ab_nach from schule.reise_abweichung w where w.thema_id not in (select z.th from kl_ziel z where z.ohne_stadt);
  if v_ab_nach <> v_ab_vor then raise exception 'LUECKEN58 ABBRUCH – nichts geändert: reise_abweichung vorher %, nachher %', v_ab_vor, v_ab_nach; end if;
  v_nach := pg_temp.kl_kinder();
  for x in select jsonb_array_elements(v_nach) loop
    v_v := (select y from jsonb_array_elements(v_vor) y where y->'l' = x->'l');
    v_gruppe := x->>'gruppe';
    if v_v->'andere_stufen' is distinct from x->'andere_stufen' then fehler := fehler || format('Kind %s: Stufe eines anderen Flugs geändert', x->>'l'); end if;
    if v_v->'nachbessern' is distinct from x->'nachbessern' then fehler := fehler || format('Kind %s: nachbessern geändert', x->>'l'); end if;
    if v_v->'schuljahr_andere' is distinct from x->'schuljahr_andere' then fehler := fehler || format('Kind %s: Schuljahr anderer Flüge geändert', x->>'l'); end if;
    for f in select jsonb_array_elements(x->'teile') loop
      v_b := (select y from jsonb_array_elements(v_v->'teile') y where y->'th' = f->'th');
      if (v_b->>'stufe' in ('komplett', 'wiederholung') and coalesce(f->>'stufe', '') not in ('komplett', 'wiederholung'))
         or (v_b->>'route' = 'fertig' and (v_b->>'pflicht_offen')::int = 0 and (f->>'pflicht_offen')::int > 0) then
        -- ERWARTETER Übergang (Entscheidung des Nutzers, Thema 99; Gegenprüfung 1357): NUR Kind 2 (lernender_id 2), Thema 99 / Einheit 93, Flugtest schon bestanden,
        -- Stufe komplett/wiederholung -> dran, danach tatsächlich offene Pflicht genau [herleiten]. Derselbe Übergang bei Kind 1 oder jedem anderen Kind
        -- und jeder andere Wechsel bleibt „wieder offen“ (Abbruch).
        if (x->>'l')::bigint = 2 and f->>'th' = '99' and (select e from kl_ziel where lz = 'herleiten') = 93
           and f->>'th' = (select th::text from kl_ziel where lz = 'herleiten') and (f->'neue_pflicht') ? 'herleiten' and (f->>'flugtest')::boolean
           and v_b->>'stufe' in ('komplett', 'wiederholung') and f->>'stufe' = 'dran' and f->'offen' = '["herleiten"]'::jsonb
           and (v_b->>'pflicht_offen')::int = 0 then
          v_ue := v_ue || jsonb_build_object('kind', x->'l', 'gruppe', x->'gruppe', 'teil', f->'th', 'einheit', 93,
                    'stufe_vorher', v_b->'stufe', 'stufe_nachher', f->'stufe', 'etappen_vorher', v_b->'etappen', 'etappen_nachher', f->'etappen',
                    'gelandet_vorher', v_b->'gelandet', 'gelandet_nachher', f->'gelandet', 'ziel_vorher', v_v->'ziel', 'ziel_nachher', x->'ziel',
                    'neue_pflicht', f->'neue_pflicht',
                    'nach_einspielen', jsonb_build_object('test_art', f->'test_art', 'test_bereit', f->'test_bereit', 'offen', f->'offen', 'offene_etappen', f->'tb_offen'));
          v_uem := v_uem || format(' K%s:%s/%s/%s', x->>'l', coalesce(f->>'test_art', '-'), case when (f->>'test_bereit')::boolean then 'bereit' else 'nicht bereit' end, coalesce(translate(f->>'offen', '[]"', ''), '-'));
        else
          v_wo := v_wo || jsonb_build_object('kind', x->'l', 'gruppe', x->'gruppe', 'teil', f->'th', 'vorher', v_b, 'nachher', f);
        end if;
      end if;
      -- Pflicht je Kind passt zur Gruppe
      for r in select * from kl_ziel where th = (f->>'th')::bigint loop
        if ((f->'pflicht') ? r.lz) is distinct from (coalesce(r.x->'pflicht' ? v_gruppe, false)) then
          fehler := fehler || format('Kind %s (%s): Pflicht von %s %s', x->>'l', v_gruppe, r.lz, case when (f->'pflicht') ? r.lz then 'gesetzt, soll nicht' else 'fehlt' end); end if;
      end loop;
    end loop;
    -- FT-A (Prüfliste Punkte 2, 4, 9): je Kind und Teil Flugtest, Nachtragstest, test_bereit vorher/nachher, ungesehene Test-/Korrektur-Aufgabe
    for f in select jsonb_array_elements(x->'teile') loop
      v_b := (select y from jsonb_array_elements(v_v->'teile') y where y->'th' = f->'th');
      if (f->>'flugtest')::boolean then v_ft_n[1] := v_ft_n[1] + 1; end if;
      if (f->>'flugtest')::boolean and jsonb_array_length(f->'neue_pflicht') > 0 then v_ft_n[2] := v_ft_n[2] + 1; end if;
      if (v_b->>'test_bereit')::boolean and not (f->>'test_bereit')::boolean then v_ft_n[3] := v_ft_n[3] + 1; end if;
      if (f->>'flugtest')::boolean and jsonb_array_length(f->'neue_pflicht') > 0 and jsonb_array_length(f->'ungesehen_fehlt') > 0 then v_ft_n[4] := v_ft_n[4] + 1; end if;
      if (f->>'flugtest')::boolean or jsonb_array_length(f->'neue_pflicht') > 0 or ((v_b->>'test_bereit')::boolean and not (f->>'test_bereit')::boolean) or (f->>'test_laeuft')::boolean then
        v_ft := v_ft || jsonb_build_object('kind', x->'l', 'gruppe', x->'gruppe', 'teil', f->'th', 'flugtest_bestanden', (f->>'flugtest')::boolean, 'test_laeuft', (f->>'test_laeuft')::boolean,
          'neue_pflicht', f->'neue_pflicht', 'nachtragstest_entsteht', (f->>'flugtest')::boolean and jsonb_array_length(f->'neue_pflicht') > 0,
          'test_bereit_vorher', v_b->'test_bereit', 'test_bereit_nachher', f->'test_bereit', 'test_art_nachher', f->'test_art', 'offen_nachher', f->'offen', 'offene_etappen_nachher', f->'tb_offen', 'ungesehen_fehlt', f->'ungesehen_fehlt');
        v_ftm := v_ftm || format(' K%s/T%s%s%s%s', x->>'l', f->>'th', case when (f->>'flugtest')::boolean then ' FT' else '' end,
                  case when jsonb_array_length(f->'neue_pflicht') > 0 then ' Pflicht+' || jsonb_array_length(f->'neue_pflicht') else '' end,
                  case when (v_b->>'test_bereit')::boolean and not (f->>'test_bereit')::boolean then ' Test verliert' else '' end);
      end if;
    end loop;
    -- Gegenprüfung 1357/1359: je betroffenem Kind (Flugtest bestanden + neue Pflicht) NACH dem Einspielen, VOR der Landung (nur Ersteinspielen, Zustand alt): Nachtragstest, nicht bereit, offen enthält die neue Pflicht
    for f in select jsonb_array_elements(x->'teile') loop
      -- Gegenprüfung 1359: nur beim Ersteinspielen (alt -> neu). Im Zustand „neu“ (Nachprobe, Wiederanlauf) hat das Kind inzwischen Etappen gelandet:
      -- neue_pflicht bleibt aus den Lernzielen des Pakets gefüllt, der erworbene Stand wird nur berichtet, nicht beanstandet.
      if v_zustand = 'alt' and (f->>'flugtest')::boolean and jsonb_array_length(f->'neue_pflicht') > 0 then
        if f->>'test_art' is distinct from 'nachtrag' or (f->>'test_bereit')::boolean is distinct from false
           or not ((f->'offen') @> (f->'neue_pflicht')) or not ((f->'tb_offen') @> (f->'neue_pflicht')) then
          fehler := fehler || format('Kind %s Teil %s nach dem Einspielen: test_art %s, test_bereit %s, offen %s, offene Etappen %s (soll nachtrag, false, enthält %s)',
                                     x->>'l', f->>'th', coalesce(f->>'test_art', '-'), f->>'test_bereit', f->>'offen', f->>'tb_offen', f->>'neue_pflicht');
        end if;
      end if;
    end loop;
    v_kinder := v_kinder || jsonb_build_object('kind', x->'l', 'gruppe', x->'gruppe', 'teile_vorher', v_v->'teile', 'teile_nachher', x->'teile',
                  'schuljahr_vorher', v_v->'sj', 'schuljahr_nachher', x->'sj', 'ziel_vorher', v_v->'ziel', 'ziel_nachher', x->'ziel');
  end loop;
  if cardinality(fehler) > 0 then raise exception 'LUECKEN58 ABBRUCH – nichts geändert: %', array_to_string(fehler, ' | '); end if;
  v_kurz := jsonb_build_object('zustand', case v_zustand when 'alt' then 'eingespielt' else 'schon eingespielt, nichts geändert' end,
    'schreiber_commit', '@@COMMIT@@', 'einheiten', (select jsonb_object_agg(lz, jsonb_build_object('thema', th, 'einheit', e, 'land', land)) from kl_ziel),
    'ft_a', v_ft, 'erwartete_uebergaenge', v_ue, 'aufgaben', v_nneu, 'fehlbilder_neu', v_n_fb, 'lernziel_zeilen_neu', v_n_lz, 'wieder_offen', jsonb_array_length(v_wo), 'vorpruefung', to_jsonb(v_befund),
    'zuordnungen_der_teile', (select jsonb_object_agg(q.th, q.z) from (select z0.thema_id th, jsonb_agg(jsonb_build_object('eintrag', z0.eintrag_id, 'pruefstatus', z0.pruefstatus, 'etappen', z0.etappen) order by z0.eintrag_id) z
                               from schule.zuordnung z0 where z0.thema_id in (select th from kl_ziel) group by z0.thema_id) q));
  if jsonb_array_length(v_wo) > 0 then v_stop := v_stop || format('ein geflogener Flug würde wieder offen: %s', left(v_wo::text, 400)); end if;
  if cardinality(v_befund) > 0 then v_stop := v_stop || format('Vorprüfung: %s', array_to_string(v_befund, ' | ')); end if;
"""

SCHLUSS_PROBE = r"""
  -- Gegenprüfung 1357: Landung von herleiten bei jedem erwarteten Übergangs-Kind SIMULIEREN (karte_stand sitzt; wird mit dem inneren Block zurückgerollt),
  -- danach verbindlich: test_art nachtrag, test_bereit true, nichts mehr offen.
  for v_y in select jsonb_array_elements(v_ue) loop
    for v_lz in select jsonb_array_elements_text(v_y->'neue_pflicht') loop
      insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am)
        values ((v_y->>'kind')::bigint, (v_y->>'einheit')::bigint, v_lz, true, now())
        on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = now();
    end loop;
  end loop;
  if jsonb_array_length(v_ue) > 0 then
    v_nl := pg_temp.kl_kinder();
    for v_y in select jsonb_array_elements(v_ue) loop
      f := (select t from jsonb_array_elements((select k->'teile' from jsonb_array_elements(v_nl) k where k->'l' = v_y->'kind')) t where t->'th' = v_y->'teil');
      v_ue := (select jsonb_agg(case when u->'kind' = v_y->'kind' and u->'teil' = v_y->'teil'
                                     then u || jsonb_build_object('nach_landung', jsonb_build_object('test_art', f->'test_art', 'test_bereit', f->'test_bereit', 'offen', f->'offen', 'offene_etappen', f->'tb_offen'))
                                     else u end) from jsonb_array_elements(v_ue) u);
      if f->>'test_art' is distinct from 'nachtrag' or (f->>'test_bereit')::boolean is distinct from true or f->'offen' <> '[]'::jsonb or f->'tb_offen' <> '[]'::jsonb then
        raise exception 'L58 Landung simuliert, Kind % Teil %: test_art %, test_bereit %, offen %, offene Etappen % (soll nachtrag, true, leer)',
          v_y->>'kind', v_y->>'teil', coalesce(f->>'test_art', '-'), f->>'test_bereit', f->>'offen', f->>'tb_offen'; end if;
      v_uem := v_uem || format('>K%s:%s/%s/%s', v_y->>'kind', coalesce(f->>'test_art', '-'), case when (f->>'test_bereit')::boolean then 'bereit' else 'nicht bereit' end,
                                case when jsonb_array_length(f->'offen') = 0 then 'leer' else f->>'offen' end);
    end loop;
  end if;
  raise exception 'L58_ENDE';   -- Ende des inneren Blocks: alles zurückrollen
  exception when others then
    v_err := sqlerrm;
  end;
  -- Nach dem Rollback: Schreib-Zähler wie vorher? (zählt auch in einer umschließenden Untertransaktion richtig, weil nur Daten verglichen werden)
  v_w_nach := pg_temp.kl_zaehler();
  v_rb := case when v_w_nach = v_w_vor then 'ok' else 'FEHLT: ' || (select string_agg(k, ',') from jsonb_each_text(v_w_nach) n(k, v) where v_w_vor->>k is distinct from n.v) end;
  raise notice 'L58 erwartete Übergänge Thema 99 (herleiten): %', v_ue::text;
  raise notice 'L58 FT-A je Kind: %', v_ft::text;
  raise notice 'L58 Bericht – Kurz: % – Stopp: % – wieder offen: % – je Kind: % – Zähler vorher %, nachher %', v_kurz::text, array_to_string(v_stop, ' | '), v_wo::text, v_kinder::text, v_w_vor::text, v_w_nach::text;
  v_msg := case
    when v_err is distinct from 'L58_ENDE' then format('L58 PROBELAUF NICHT bestanden: %s', coalesce(v_err, '?'))
    when cardinality(v_stop) > 0 then format('L58 PROBELAUF NICHT bestanden (Einspielen würde abbrechen): %s', array_to_string(v_stop, ' | '))
    when v_rb <> 'ok' then 'L58 PROBELAUF NICHT bestanden: Rollback unvollständig'
    else 'L58 PROBELAUF bestanden' end;
  v_msg := left(v_msg, 200) || format(' – Zustand %s, %s Aufgaben, %s Fehlbilder neu, wieder offen %s, Rollback %s (nichts eingespielt) – FT-A: Flugtest bestanden %s, Nachtrag entsteht %s, Test verliert %s, ungesehen fehlt %s;%s – Übergang 99 erwartet %s:%s',
                                      coalesce(v_zustand, '?'), v_nneu, v_n_fb, jsonb_array_length(v_wo), left(v_rb, 40), v_ft_n[1], v_ft_n[2], v_ft_n[3], v_ft_n[4], left(v_ftm, 90), jsonb_array_length(v_ue), left(v_uem, 110));
  raise exception '%', left(v_msg, 590);
end $l58$;
"""

SCHLUSS_EINSPIEL = r"""
  if cardinality(v_stop) > 0 then raise exception 'LUECKEN58 ABBRUCH – nichts geändert: %', array_to_string(v_stop, ' | '); end if;
  -- Zieldatum (ZD-S1/S2): gespeichertes Ziel-Feld für Lernende mit Ziel neu pflegen; nur beim Ersteinspielen
  if v_zustand = 'alt' and to_regprocedure('schule.ziel_pflegen(bigint, timestamp with time zone)') is not null and to_regclass('schule.ziel') is not null then
    for r in select distinct z.lernender_id from schule.ziel z where z.status <> 'abgeloest' order by 1 loop
      v_ziel := v_ziel || jsonb_build_object('kind', r.lernender_id, 'ziel', schule.ziel_pflegen(r.lernender_id) - 'verlauf');
    end loop;
  end if;
  if v_zustand = 'neu' then raise notice 'LUECKEN58 schon eingespielt, nichts geändert – %', v_kurz::text;
  else raise notice 'LUECKEN58 eingespielt – % – Ziel gepflegt: % – wieder offen: % – je Kind: %', v_kurz::text, v_ziel::text, v_wo::text, v_kinder::text; end if;
end $l58$;
"""


# Hilfsfunktionen (nur pg_temp, nur in dieser Sitzung) – vor dem do-Block, im selben Aufruf (eine Transaktion)
HILFEN = r"""-- LÜCKEN58 Hilfen (pg_temp, nur in dieser Sitzung; schreiben nichts)
select set_config('lock_timeout', '3s', true);
create or replace function pg_temp.kl_nach(p_arr jsonb, p_pos int, p_neu jsonb) returns jsonb language sql immutable as $f$
  select coalesce(jsonb_agg(v order by o), '[]'::jsonb) from (
    select v, o * 2 o from jsonb_array_elements(coalesce(p_arr, '[]'::jsonb)) with ordinality q(v, o)
    union all select p_neu, coalesce(p_pos, jsonb_array_length(coalesce(p_arr, '[]'::jsonb))) * 2 + 1) s;
$f$;
-- Wirksame Pflicht-Liste einer Gruppe: pflicht_je_schulart[Gruppe], sonst [Schulart], sonst lernziele_pflicht (wie schule.pflicht_lernziele)
create or replace function pg_temp.kl_eff(p jsonb, g text) returns jsonb language sql immutable as $f$
  select coalesce(
    case when jsonb_typeof(p#>array['bewertung', 'pflicht_je_schulart', g]) = 'array' then p#>array['bewertung', 'pflicht_je_schulart', g] end,
    case when jsonb_typeof(p#>array['bewertung', 'pflicht_je_schulart', case when g like 'rs%' then 'rs_by' else g end]) = 'array'
         then p#>array['bewertung', 'pflicht_je_schulart', case when g like 'rs%' then 'rs_by' else g end] end,
    case when jsonb_typeof(p#>'{bewertung,lernziele_pflicht}') = 'array' then p#>'{bewertung,lernziele_pflicht}' end,
    '[]'::jsonb);
$f$;
-- Inhalt ohne die neuen Lernziele (für den Vergleich „alter Inhalt + genau die neuen Einträge“); Pflicht je Gruppe als wirksame Listen
create or replace function pg_temp.kl_ohne(p jsonb, p_lz text[]) returns jsonb language sql immutable as $f$
  select p
    || jsonb_build_object('etappen', coalesce((select jsonb_agg(v order by o) from jsonb_array_elements(p->'etappen') with ordinality q(v, o) where not (v->>'lernziel') = any(p_lz)), '[]'::jsonb))
    || case when jsonb_typeof(p->'teilfaehigkeiten') = 'array' then jsonb_build_object('teilfaehigkeiten',
         coalesce((select jsonb_agg(v order by o) from jsonb_array_elements(p->'teilfaehigkeiten') with ordinality q(v, o) where not (v->>'k') = any(p_lz)), '[]'::jsonb)) else '{}'::jsonb end
    || case when jsonb_typeof(p->'abschnitte') = 'array' then jsonb_build_object('abschnitte', (select jsonb_agg(
         case when jsonb_typeof(ab->'lernziele') = 'array' then jsonb_set(ab, '{lernziele}', coalesce((select jsonb_agg(v order by o) from jsonb_array_elements_text(ab->'lernziele') with ordinality q(v, o)
              where not v = any(p_lz)), '[]'::jsonb)) else ab end order by o2) from jsonb_array_elements(p->'abschnitte') with ordinality w(ab, o2))) else '{}'::jsonb end
    || jsonb_build_object('bewertung', (p->'bewertung') - 'pflicht_je_schulart'
         || case when jsonb_typeof(p#>'{bewertung,lernziele_vertiefung}') = 'array' then jsonb_build_object('lernziele_vertiefung',
              coalesce((select jsonb_agg(v order by o) from jsonb_array_elements_text(p#>'{bewertung,lernziele_vertiefung}') with ordinality q(v, o) where not v = any(p_lz)), '[]'::jsonb)) else '{}'::jsonb end
         || jsonb_build_object('pflicht_wirksam', (select jsonb_object_agg(g, coalesce((select jsonb_agg(v order by o) from jsonb_array_elements_text(pg_temp.kl_eff(p, g)) with ordinality q(v, o)
              where not v = any(p_lz)), '[]'::jsonb)) from unnest(@@GRUPPEN@@::text[]) g))
         || jsonb_build_object('pflicht_je_schulart_rest', case when jsonb_typeof(p#>'{bewertung,pflicht_je_schulart}') = 'object'
              then (p#>'{bewertung,pflicht_je_schulart}') - @@GRUPPEN@@::text[] else '{}'::jsonb end)
         || case when jsonb_typeof(p#>'{bewertung,testaufgaben_je_lernziel}') = 'object' then jsonb_build_object('testaufgaben_je_lernziel',
              coalesce((select jsonb_object_agg(k, v) from jsonb_each(p#>'{bewertung,testaufgaben_je_lernziel}') x(k, v) where not k = any(p_lz)), '{}'::jsonb)) else '{}'::jsonb end);
$f$;
create or replace function pg_temp.kl_zuordnen() returns text[] language plpgsql as $f$
declare r record; a jsonb; v_n int; v_id bigint; fehler text[] := '{}';
begin
  for r in select * from kl_ziel order by nr loop
    for a in select * from jsonb_array_elements(r.x->'aufgaben') loop
      select count(*), min(t.id) into v_n, v_id from schule.aufgabe t
       where t.einheit_id = r.e and t.variante_gruppe = r.lz and t.frage = a->'f' and t.antworten is not distinct from (case when a ? 'a' then a->'a' end)
         and t.pool = a->>'p' and t.loesung = a->'o';
      if v_n <> 1 then fehler := fehler || format('%s: Aufgabe „%s“ %s-mal gefunden', r.lz, left(a#>>'{f,text}', 50), v_n); continue; end if;
      insert into kl_neu values (v_id, r.nr, r.lz, a);
    end loop;
  end loop;
  return fehler;
end $f$;
-- Prüfsummen der bestehenden Daten (neue Aufgaben/Etappen/Städte ausgenommen; Städte ohne die Reihenfolge-Nummer)
create or replace function pg_temp.kl_fp() returns text language plpgsql as $f$
declare v jsonb := '{}'; t text; s text;
begin
  v := v || jsonb_build_object('aufgabe', (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select id from kl_neu)));
  v := v || jsonb_build_object('aufgabe_fehlbild', (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x where x.aufgabe_id not in (select id from kl_neu)));
  v := v || jsonb_build_object('aufgabe_regel', (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x where x.aufgabe_id not in (select id from kl_neu)));
  v := v || jsonb_build_object('lernziel_stand', (select md5(coalesce(string_agg(x::text, '|' order by x::text), '')) from schule.lernziel_stand x
                                                   where (x.einheit_id, x.lernziel) not in (select e, lz from kl_ziel)));
  v := v || jsonb_build_object('etappe_text', (select md5(coalesce(string_agg(x::text, '|' order by x.thema_id, x.lernziel), '')) from schule.etappe_text x
                                                where (x.thema_id, x.lernziel) not in (select th, lz from kl_ziel)));
  v := v || jsonb_build_object('reise_stadt', (select md5(coalesce(string_agg((to_jsonb(x) - 'reihenfolge')::text, '|' order by x.id), '')) from schule.reise_stadt x
                                                where (coalesce(x.thema_id, 0), coalesce(x.lernziel, '')) not in (select th, lz from kl_ziel)));
  v := v || jsonb_build_object('zuordnung', (select md5(coalesce(string_agg(x::text, '|' order by x::text), '')) from schule.zuordnung x));
  v := v || jsonb_build_object('einheit_andere', (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select e from kl_ziel)));
  foreach t in array array['karte_stand', 'sterne', 'route', 'testsitzung', 'versuch', 'thema', 'block', 'reise_land', 'misch_ausgabe', 'route_aenderung', 'besprochen', 'abgelegt'] loop
    if to_regclass('schule.' || t) is not null then
      execute format('select md5(coalesce(string_agg(x::text, %L order by x::text), %L)) from schule.%I x', '|', '', t) into s;
      v := v || jsonb_build_object(t, s);
    end if;
  end loop;
  return v::text;
end $f$;
create or replace function pg_temp.kl_fp_diff(p_vor jsonb) returns text language sql as $f$
  select string_agg(k, ', ') from jsonb_each_text(pg_temp.kl_fp()::jsonb) n(k, v) where p_vor->>k is distinct from n.v;
$f$;
-- Schreib-Zähler (Probe): Zeilen je Tabelle und Prüfsummen von Einheiten, Städten, Etappen-Texten – vor und nach dem Rollback gleich
create or replace function pg_temp.kl_zaehler() returns jsonb language sql as $f$
  select jsonb_build_object('aufgabe', (select count(*) from schule.aufgabe), 'fehlbild', (select count(*) from schule.aufgabe_fehlbild),
    'regel', (select count(*) from schule.aufgabe_regel), 'etappe_text', (select count(*) from schule.etappe_text),
    'stadt', (select count(*) from schule.reise_stadt), 'karte_stand', (select count(*) from schule.karte_stand), 'lernziel_stand', (select count(*) from schule.lernziel_stand),
    'einheit_md5', (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x),
    'stadt_md5', (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.reise_stadt x),
    'zuordnung_md5', (select md5(coalesce(string_agg(x::text, '|' order by x::text), '')) from schule.zuordnung x));
$f$;
-- Bericht je Kind (liest nur): Gruppe, je Teil Stufe/Etappen/gelandet/Pflicht/Route, Schuljahr Klasse 5-8, Ziel, nachbessern, Stufen aller anderen Flüge
create or replace function pg_temp.kl_kinder() returns jsonb language plpgsql as $f$
declare l record; z record; v jsonb := '[]'; t jsonb; st jsonb; tb jsonb; sj jsonb; sja text; zl jsonb; nb text; ast text; v_pf text[];
  hat_ts boolean := to_regprocedure('schule.thema_stufe(bigint, bigint)') is not null;
  hat_sj boolean := to_regprocedure('schule.schuljahr_fluege_alle(bigint, boolean)') is not null;
  hat_zl boolean := to_regprocedure('schule.ziel_rechnen(bigint)') is not null;
  hat_nb boolean := to_regprocedure('schule.nachbessern(bigint)') is not null;
begin
  for l in select x.id from schule.lernender x order by x.id loop
    t := '[]';
    for z in select distinct th, e from kl_ziel order by th loop
      st := case when hat_ts then schule.thema_stufe(l.id, z.th) end;
      v_pf := schule.pflicht_lernziele(l.id, z.e);
      tb := schule.test_bereit(l.id, z.e);
      t := t || jsonb_build_object('th', z.th, 'stufe', st->>'stufe', 'etappen', st->'etappen', 'gelandet', st->'gelandet',
              'route', (select r.status from schule.route r join schule.einheit e on e.id = z.e where r.lernender_id = l.id and r.block_id = e.block_id and r.art = 'normal' order by r.id limit 1),
              'pflicht', to_jsonb(v_pf),
              'flugtest', exists (select 1 from schule.testsitzung ts where ts.lernender_id = l.id and ts.einheit_id = z.e and ts.art = 'blocktest' and ts.status = 'abgeschlossen'),
              'test_laeuft', exists (select 1 from schule.testsitzung ts where ts.lernender_id = l.id and ts.einheit_id = z.e and ts.status = 'laeuft'),
              'test_bereit', (tb->>'test_bereit')::boolean, 'test_art', tb->>'test_art',
              'tb_offen', coalesce((select jsonb_agg(o->>'lernziel') from jsonb_array_elements(coalesce(tb->'offene_etappen', '[]'::jsonb)) o), '[]'::jsonb),
              'offen', coalesce((select jsonb_agg(u.p order by u.n) from unnest(coalesce(v_pf, '{}')) with ordinality u(p, n) where not exists (select 1 from schule.karte_stand k where k.lernender_id = l.id and k.einheit_id = z.e and k.lernziel = u.p and (k.sitzt or k.gesetzt_am is not null))
                                                                         and not exists (select 1 from schule.lernziel_stand s where s.lernender_id = l.id and s.einheit_id = z.e and s.lernziel = u.p and s.status in ('nachgewiesen', 'korrigiert', 'gesichert'))), '[]'::jsonb),
              'neue_pflicht', coalesce((select jsonb_agg(k.lz order by k.nr) from kl_ziel k where k.e = z.e and k.lz = any(coalesce(v_pf, '{}'))), '[]'::jsonb),
              'ungesehen_fehlt', coalesce((select jsonb_agg(k.lz order by k.nr) from kl_ziel k where k.e = z.e and k.lz = any(coalesce(v_pf, '{}'))
                  and not exists (select 1 from schule.aufgabe a where a.einheit_id = z.e and a.variante_gruppe = k.lz and a.pool in ('test', 'korrektur') and a.freigegeben
                       and not exists (select 1 from schule.versuch v where v.lernender_id = l.id and v.aufgabe_id = a.id)
                       and not exists (select 1 from schule.testsitzung x where x.lernender_id = l.id and a.id = any(x.aufgaben)))), '[]'::jsonb),
              'pflicht_offen', (select count(*) from unnest(coalesce(v_pf, '{}')) p where not exists (select 1 from schule.karte_stand k where k.lernender_id = l.id and k.einheit_id = z.e and k.lernziel = p and (k.sitzt or k.gesetzt_am is not null))
                                                                         and not exists (select 1 from schule.lernziel_stand s where s.lernender_id = l.id and s.einheit_id = z.e and s.lernziel = p and s.status in ('nachgewiesen', 'korrigiert', 'gesichert'))),
              'korrektur_offen', (select count(*) from schule.lernziel_stand s where s.lernender_id = l.id and s.einheit_id = z.e and s.status = 'fehler'));
    end loop;
    sj := null; sja := null;
    if hat_sj then
      select jsonb_object_agg(q.k, q.w) into sj from (
        select f.schulart || '/' || f.klasse k, jsonb_build_object('etappen', sum(f.etappen), 'gelandet', sum(f.gelandet), 'pflicht', sum(f.etappen_pflicht), 'pflicht_gelandet', sum(f.gelandet_pflicht)) w
          from schule.schuljahr_fluege_alle(l.id, false) f where f.klasse between 5 and 8 and f.pflicht and f.mit_einheit and f.schulart in ('gym_by', 'rs_by') group by f.schulart, f.klasse) q;
      select md5(coalesce(string_agg(f::text, '|' order by f::text), '')) into sja from schule.schuljahr_fluege_alle(l.id, false) f where f.thema_id not in (select th from kl_ziel);
    end if;
    zl := case when hat_zl then schule.ziel_rechnen(l.id) end;
    nb := case when hat_nb then md5(coalesce(schule.nachbessern(l.id)::text, '')) end;
    ast := case when hat_ts then (select md5(coalesce(string_agg(th.id || ':' || coalesce(schule.thema_stufe(l.id, th.id)::text, ''), '|' order by th.id), ''))
                                    from schule.thema th where th.id not in (select th from kl_ziel)) end;
    v := v || jsonb_build_object('l', l.id, 'gruppe', schule.kind_gruppe(l.id), 'teile', t, 'sj', sj, 'schuljahr_andere', sja, 'ziel', zl, 'nachbessern', nb, 'andere_stufen', ast);
  end loop;
  return v;
end $f$;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'luecken58_einspielen.sql': e, AUS / 'luecken58_probe.sql': paket(True)}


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
        _, n_auf, n_fb, weg = daten()
        print(f'{n_auf} Aufgaben, {n_fb} Fehlbilder übernommen, nicht übernommen: {weg}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
