#!/usr/bin/env python3
"""KL7-L: Einspiel- und Probe-Paket für die drei neuen Etappen der RS-Lücken Klasse 7 (Schreiber-Auftrag schreiber-kl7-luecken).

  46 abbildungen.kongruenz  Teil 2 („Verschieben und Vektoren“):  verketten (nach vektor_koordinaten), mittelpunkt (nach verketten)
  44 geometrie.konstruktion Teil 1 („Dreiecke konstruieren, Kongruenz“): seite_winkel (nach konstruierbar)

Weg C („Etappe in einen Teil einfügen“, eigener Schritt): Die Themen 44 und 46 sind seit TL-S geteilt; das alte LK-Einspiel bricht danach ab und
einheit_abgleichen kennt Teil-Einheiten nicht. Das Paket sucht den Teil über thema.teil_stamm/teil_nr, prüft, dass die Bezugs-Etappe dort liegt,
und fügt jede Etappe genau an ihrer Stelle in DIESE Teil-Einheit ein (Lernkarte, Teilfähigkeit, Abschnitt, Vertiefung, Pflicht je Gruppe),
Aufgaben über schule.aufgaben_einfuegen, Regel und Fehlbilder (schule.aufgabe_regel/aufgabe_fehlbild wie RB-S), Kann-Satz, Lehrplan-Zuordnung,
Stadt im Land des Teils (schule.reise_stadt, folgende Städte rücken nach) und Pflicht-Zeilen je Kind (schule.pflicht_abgleichen).

Erzeugt
  supabase/migrations/20261215_kl7l_neue_etappen.sql  (= tools/tests/aus/kl7l_einspielen.sql, byteidentisch)
  tools/tests/aus/kl7l_probe.sql                     Probelauf: macht alles, vergleicht, endet IMMER mit „KL7-L PROBELAUF bestanden – {…}“ (oder ABBRUCH)
Aufruf:  python3 -I tools/kl7l_sql.py               -> schreibt die Dateien, druckt md5
         python3 -I tools/kl7l_sql.py --pruefen     -> schreibt nichts; Rückgabe 1, wenn eine Datei nicht dem Stand entspricht
Erlaubnis (Entscheidung des Nutzers nach dem Live-Probelauf): Gym Klasse 7 je Lernendem höchstens +1 Etappe (gelandet höchstens +1), Pflichtzahl gleich;
„wieder offen“ bleibt verboten.
"""
import hashlib
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import regelbezug_sql as R  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20261215_kl7l_neue_etappen.sql'
SCHREIBER_COMMIT = '8d345dd4 + Nacharbeit 1339'
GRUPPEN = ('gym_by', 'rs_I', 'rs_II_III', 'myp_standard', 'myp_extended')

# (Stamm-Thema, Teil, Lernziel, Anker = Etappe davor, Bezug = Pflicht wie diese Etappe, Lehrplan-Einträge wie der Bezug (nur RS), Stadt)
# Städte: GeoNames (geonames.org, „Largest Cities“ des Landes; Koordinaten dort auf 3 Stellen), noch nicht im Reise-Aufbau verwendet.
ETAPPEN = [
    (46, 2, 'verketten', 'vektor_koordinaten', 'vektor_koordinaten', [871, 909],
     {'name': 'Constantine', 'b': 36.365, 'l': 6.615, 'g': 2501152, 'gn': 'Constantine'}),
    (46, 2, 'mittelpunkt', 'verketten', 'vektor_koordinaten', [871, 909],
     {'name': 'Annaba', 'b': 36.9, 'l': 7.767, 'g': 2506999, 'gn': 'Annaba'}),
    (44, 1, 'seite_winkel', 'konstruierbar', 'konstruierbar', [876, 953],
     {'name': 'Muhanga (Gitarama)', 'b': -2.074, 'l': 29.757, 'g': 202217, 'gn': 'Gitarama'}),
]
SCHLUESSEL = {46: 'abbildungen.kongruenz', 44: 'geometrie.konstruktion'}
# Gegenprüfung 1339: Regel-Link nur, wenn er fachlich trägt. seite_winkel (Seiten-Winkel-Beziehung) passt nicht zu id.geometrie.deckungsgleich -> keine Aufgaben-Regel.
OHNE_REGEL = {'seite_winkel'}


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def daten():
    fb_datei = json.loads((WURZEL / 'inhalte/plan/luecken-kl7-rs-fehlbilder.json').read_text(encoding='utf-8'))['aufgaben']
    fb_je = {x['schluessel']: x for x in fb_datei}
    regeln = json.loads((WURZEL / 'inhalte/plan/regelbezug-lernkarten.json').read_text(encoding='utf-8'))
    out, n_auf, n_fb, weg_alle = [], 0, 0, {}
    for nr, (stamm, teil, lz, anker, bezug, zu, stadt) in enumerate(ETAPPEN, 1):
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
        regel = None if lz in OHNE_REGEL else regeln['themen'][schl]['lernkarten'][lz]['regel']
        assert regel is None or R.KENNUNG.match(regel), (lz, regel)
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
        out.append({'nr': nr, 'stamm': stamm, 'teil': teil, 'lz': lz, 'anker': anker, 'bezug': bezug, 'zuordnung': zu, 'stadt': stadt,
                    'karte': karte, 'tf': tf, 'kann': kann, 'regel': regel, 'aufgaben': aufgaben})
    return out, n_auf, n_fb, weg_alle


def paket(probe):
    et, n_auf, n_fb, weg = daten()
    js = json.dumps({'etappen': et}, ensure_ascii=False, separators=(',', ':'))
    assert '$kj$' not in js and '$kl7$' not in js
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- KL7-L: drei neue Etappen (RS-Lücken Kl. 7) in die geteilten Themen 44 und 46 ({titel}).
-- Erzeugt von tools/kl7l_sql.py aus dem Schreiber-Stand {SCHREIBER_COMMIT} (inhalte/themen, inhalte/kann, inhalte/plan/luecken-kl7-rs-fehlbilder.json,
-- inhalte/plan/regelbezug-lernkarten.json) – nicht von Hand ändern. Test: tools/tests/kl7l_test.py (Nachbau).
--   46 Teil 2: verketten (nach vektor_koordinaten), mittelpunkt (nach verketten) · 44 Teil 1: seite_winkel (nach konstruierbar)
--   {n_auf} Aufgaben (je 18 Übung, 2 Knobel, 1 Test, 3 Korrektur, 6 Sicherung), {n_fb} Fehlbilder, 3 Kann-Sätze, 3 Städte.
-- WEG (C, eigener Schritt „Etappe in einen Teil einfügen“): Teil über thema.teil_stamm/teil_nr, Einheit = schule.thema_einheit(Teil); die
--   Bezugs-Etappe muss dort liegen. Je Etappe: Lernkarte an inhalt.etappen direkt hinter dem Anker, Teilfähigkeit hinter dem Anker, Abschnitt des
--   Ankers, bewertung.lernziele_vertiefung, bewertung.pflicht_je_schulart: in JEDER Gruppe außer gym_by, deren Liste die Bezugs-Etappe enthält,
--   hinter dem Anker (verketten/mittelpunkt wie vektor_koordinaten, seite_winkel wie konstruierbar); gym_by nie (Kür). Einheit dafür kurz
--   'geprueft' und wieder wie vorher (wie TL-S und das LK-Einspiel). Aufgaben: schule.aufgaben_einfuegen (Plätze hinter der größten Reihenfolge).
--   Regel (Karten-Regel) und Fehlbilder (RB-S, jedes an der Datenbank nachgeprüft). Kann-Satz an den Teil. Lehrplan-Zuordnung: Etappe in
--   zuordnung.etappen der genannten RS-Einträge (871/909 bzw. 876/953) NUR, wenn am Teil eine Liste mit dem Anker steht; Liste leer (null =
--   unbekannt) oder keine Zeile -> nichts (keine Zuordnung wird erfunden), nur im Bericht „Lehrplan“. zuordnung.etappen wirkt nur auf die Anzeige
--   der Lehrplan-Matrix (thema_lage_klasse); Pflicht je Kind = bewertung.pflicht_je_schulart, Pflicht-Flug im Schuljahr = irgendeine Zuordnung
--   des Teils zu einer aktiven Basis-Quelle der Schulart (Etappenliste egal). Stadt im Land des Teils, folgende Städte rücken nach;
--   danach keine Meldung in reise_abweichung für die Teile. Pflicht-Zeilen je Kind: schule.pflicht_abgleichen (nur neue Zeilen).
-- SCHUTZ: kein DROP, kein DELETE; bestehende Aufgaben, Fehlbilder, Regeln, Karten, Lernziel-Zeilen, Sterne, Plan, Tests, Versuche, Themen, Orte,
--   Länder, übrige Einheiten und Städte (bis auf die Reihenfolge-Nummer) Zeile für Zeile gleich (Prüfsummen vorher/nachher, sonst Abbruch);
--   Inhalt der zwei Einheiten = alter Inhalt + genau die neuen Einträge. Abbruch bei offener Test-Sitzung in den zwei Einheiten.
-- JE KIND vorher/nachher (Bericht): Gruppe; je Teil Stufe, Etappen, gelandet, Route-Status; Schuljahr Klasse 7 (gym_by, rs_by: Etappen gesamt/
--   gelandet, Pflicht gesamt/gelandet) aus schule.schuljahr_fluege_alle; Ziel (schule.ziel_rechnen, ZD-S1, falls eingespielt); nachbessern (NB-S)
--   und thema_stufe aller ANDEREN Flüge müssen gleich bleiben. „wieder offen“ = Teil vorher komplett/wiederholung oder Ort fertig, nachher nicht.
-- ENTSCHEIDUNG DES NUTZERS (nach dem Live-Probelauf d4743bfe, Gegenprüfung 1339): Gym Klasse 7 ändert sich je Lernendem GENAU so: Ersteinspielen
--   Etappen gesamt +1 (seite_winkel als Kür in 44 Teil 1), gelandet, Pflicht gesamt und Pflicht gelandet unverändert; Zweitlauf alles unverändert. Jede andere Gym-Änderung = Abbruch. „Wieder offen“ = Abbruch. Die Probe prüft genau denselben Weg: sie meldet „PROBELAUF bestanden“
--   nur, wenn das Einspielen durchliefe, sonst „PROBELAUF NICHT bestanden“ mit vollem Bericht.
-- REGEL: Karten-Regel als Aufgaben-Regel nur für verketten (deckungsgleich) und mittelpunkt (abstand); seite_winkel ohne (passt fachlich nicht, 1339).
-- ZIEL: nach dem Ersteinspielen schule.ziel_pflegen je Lernendem mit Ziel (falls ZD-S1 eingespielt), damit das gespeicherte Zieldatum die neuen Etappen kennt.
-- DANACH: VTEST-S2-Probe erneut laufen lassen (Vergleich der Auswahl mit den neuen Etappen).
-- Zustand: keine der drei Etappen da -> einspielen; alle drei vollständig da -> „schon eingespielt, nichts geändert“; sonst Abbruch.
-- Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 300 s.
do $kl7$
declare
  v_d constant jsonb := $kj${js}$kj$::jsonb;
  v_probe constant boolean := {'true' if probe else 'false'};
  x jsonb; a jsonb; f jsonb; r record; fehler text[] := '{{}}'; v_th bigint; v_e bigint; v_n int; v_da int := 0; v_zustand text;
  v_inh jsonb; v_pos int; v_status text; v_max int; v_id bigint; v_land bigint; v_c int; v_b jsonb; v_v jsonb; v_liste jsonb; v_k text;
  v_vor jsonb; v_nach jsonb; v_kinder jsonb := '[]'::jsonb; v_wo jsonb := '[]'::jsonb; v_gym jsonb := '[]'::jsonb; v_gym_zu jsonb := '[]'::jsonb; v_stop text[] := '{{}}'; v_ziel jsonb := '[]'::jsonb; v_kurz jsonb; v_n_fb int := 0; v_n_rg int := 0;
  v_n_lz int; v_ab_vor int; v_ab_nach int; v_befund text[] := '{{}}'; v_lehrplan jsonb := '[]'::jsonb; v_zu record;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '300s', true);
  -- 0. Vorbedingungen
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null or to_regclass('schule.etappe_text') is null
     or to_regclass('schule.reise_stadt') is null or to_regclass('schule.reise_abweichung') is null
     or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null or to_regprocedure('schule.pflicht_abgleichen(bigint)') is null
     or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null
     or to_regprocedure('schule.thema_einheit(bigint)') is null or to_regprocedure('schule.kind_gruppe(bigint)') is null
     or not exists (select 1 from information_schema.columns where table_schema = 'schule' and table_name = 'thema' and column_name = 'teil_stamm')
     or not exists (select 1 from information_schema.columns where table_schema = 'schule' and table_name = 'zuordnung' and column_name = 'etappen') then
    raise exception 'KL7-L ABBRUCH – nichts geändert: Voraussetzung fehlt (TL-S, LK-S, RB-S, RD-S, aufgaben_einfuegen, pflicht_abgleichen)'; end if;
  create temp table if not exists kl_ziel (nr int primary key, lz text, anker text, bezug text, th bigint, e bigint, land bigint, x jsonb, ohne_stadt boolean not null default false, ohne_kann boolean not null default false) on commit drop;
  create temp table if not exists kl_neu (id bigint primary key, nr int, lz text, x jsonb) on commit drop;
  create temp table if not exists kl_vor (k text primary key, v text) on commit drop;
  truncate kl_ziel; truncate kl_neu; truncate kl_vor;   -- nur die Hilfstabellen dieser Sitzung
  -- 1. Ziele auflösen
  for x in select * from jsonb_array_elements(v_d->'etappen') loop
    select count(*), min(t.id) into v_n, v_th from schule.thema t
     where (t.id = (x->>'stamm')::bigint or t.teil_stamm = (x->>'stamm')::bigint) and coalesce(t.teil_nr, 1) = (x->>'teil')::int;
    if v_n <> 1 then fehler := fehler || format('%s: Thema %s Teil %s nicht eindeutig (%s)', x->>'lz', x->>'stamm', x->>'teil', v_n); continue; end if;
    v_e := schule.thema_einheit(v_th);
    if v_e is null then fehler := fehler || format('%s: Teil %s hat keine Einheit', x->>'lz', v_th); continue; end if;
    select e.inhalt into v_inh from schule.einheit e where e.id = v_e;
    if not exists (select 1 from jsonb_array_elements(coalesce(v_inh->'etappen', '[]'::jsonb)) q where q->>'lernziel' = x->>'bezug') then
      fehler := fehler || format('%s: Bezugs-Etappe %s liegt nicht in Einheit %s (Teil %s)', x->>'lz', x->>'bezug', v_e, v_th); continue; end if;
    if jsonb_typeof(v_inh#>'{{bewertung,pflicht_je_schulart}}') is distinct from 'object' then
      fehler := fehler || format('%s: Einheit %s hat keine Pflicht je Gruppe (pflicht_je_schulart)', x->>'lz', v_e); continue; end if;
    select count(*), min(l.id) into v_n, v_land from schule.reise_land l where l.thema_id = v_th and l.art = 'flug';
    if v_n <> 1 then fehler := fehler || format('%s: Teil %s hat %s Reise-Länder', x->>'lz', v_th, v_n); continue; end if;
    insert into kl_ziel values ((x->>'nr')::int, x->>'lz', x->>'anker', x->>'bezug', v_th, v_e, v_land, x);
    if exists (select 1 from jsonb_array_elements(coalesce(v_inh->'etappen', '[]'::jsonb)) q where q->>'lernziel' = x->>'lz') then v_da := v_da + 1; end if;
  end loop;
  v_zustand := case v_da when 0 then 'alt' when 3 then 'neu' else 'teil' end;
  -- Vorprüfungen sammeln (die Probe meldet ALLE Befunde in einem Lauf; das Einspielen bricht bei einem Befund ab)
  if v_zustand = 'teil' then fehler := fehler || format('Teilstand (%s von 3 Etappen schon in den Einheiten)', v_da); end if;
  if exists (select 1 from schule.testsitzung s where s.einheit_id in (select e from kl_ziel) and s.status is distinct from 'abgeschlossen' and s.abgeschlossen_am is null) then
    v_befund := v_befund || format('offene Test-Sitzung in Einheit %s – vor dem Einspielen abschließen lassen',
      (select string_agg(distinct s.einheit_id::text, ', ') from schule.testsitzung s where s.einheit_id in (select e from kl_ziel) and s.status is distinct from 'abgeschlossen' and s.abgeschlossen_am is null)); end if;
  for r in select * from kl_ziel order by nr loop
    if v_zustand = 'alt' then
      if exists (select 1 from schule.reise_stadt s where s.geonames_id = (r.x#>>'{{stadt,g}}')::bigint or (s.thema_id = r.th and s.lernziel = r.lz)) then
        v_befund := v_befund || format('%s: Stadt %s (GeoNames %s) oder Stadt der Etappe schon vergeben', r.lz, r.x#>>'{{stadt,name}}', r.x#>>'{{stadt,g}}');
        update kl_ziel set ohne_stadt = true where nr = r.nr; end if;
      if exists (select 1 from schule.etappe_text t where t.thema_id = r.th and t.lernziel = r.lz) then
        v_befund := v_befund || format('%s: Kann-Satz schon da', r.lz); update kl_ziel set ohne_kann = true where nr = r.nr; end if;
    end if;
    -- Lehrplan-Zuordnung: nur Auskunft und Ergänzen einer vorhandenen Liste; nie eine neue Zuordnung, nie Abbruch
    for v_k in select jsonb_array_elements_text(r.x->'zuordnung') loop
      if not exists (select 1 from schule.zuordnung z where z.eintrag_id = v_k::bigint and z.thema_id = r.th) then
        v_lehrplan := v_lehrplan || jsonb_build_object('etappe', r.lz, 'eintrag', v_k::bigint, 'teil', r.th, 'was', 'keine Zuordnung zu diesem Teil – nichts geändert',
                        'andere_themen', (select coalesce(jsonb_agg(jsonb_build_object('thema', z.thema_id, 'etappen', z.etappen, 'pruefstatus', z.pruefstatus) order by z.thema_id), '[]'::jsonb)
                                            from schule.zuordnung z where z.eintrag_id = v_k::bigint));
      end if;
      for v_zu in select z.* from schule.zuordnung z where z.eintrag_id = v_k::bigint and z.thema_id = r.th order by z.id loop
        v_lehrplan := v_lehrplan || jsonb_build_object('etappe', r.lz, 'eintrag', v_k::bigint, 'teil', r.th, 'zeile', v_zu.id,
                        'was', case when v_zu.etappen is null then 'Etappenliste leer (unbekannt) – nichts zu tun'
                                    when r.lz = any(v_zu.etappen) then 'Etappe schon in der Liste'
                                    when r.bezug = any(v_zu.etappen) or r.anker = any(v_zu.etappen) then 'Etappe wird hinter ' || r.anker || ' ergänzt'
                                    else 'Liste ohne ' || r.bezug || ' – nichts geändert' end,
                        'etappen', v_zu.etappen);
      end loop;
    end loop;
  end loop;
  if cardinality(fehler) > 0 then
    raise exception 'KL7-L ABBRUCH – nichts geändert: % | weitere Befunde: % | Lehrplan: %', array_to_string(fehler, ' | '), array_to_string(v_befund, ' | '), v_lehrplan::text; end if;
  if cardinality(v_befund) > 0 and not v_probe then
    raise exception 'KL7-L ABBRUCH – nichts geändert: % | Lehrplan: %', array_to_string(v_befund, ' | '), v_lehrplan::text; end if;

  -- 2. Stand vorher (Prüfsummen und je Kind)
  if v_zustand = 'neu' then
    fehler := pg_temp.kl_zuordnen();
    if cardinality(fehler) > 0 then raise exception 'KL7-L ABBRUCH – nichts geändert (Teilstand): %', array_to_string(fehler[1:20], ' | '); end if;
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
      if v_pos is null then raise exception 'KL7-L ABBRUCH – nichts geändert: Anker % fehlt in Einheit %', r.anker, r.e; end if;
      v_inh := jsonb_set(v_inh, '{{etappen}}', pg_temp.kl_nach(v_inh->'etappen', v_pos, r.x->'karte'));
      v_pos := (select o from jsonb_array_elements(coalesce(v_inh->'teilfaehigkeiten', '[]'::jsonb)) with ordinality q(v, o) where v->>'k' = r.anker);
      if not exists (select 1 from jsonb_array_elements(coalesce(v_inh->'teilfaehigkeiten', '[]'::jsonb)) q where q->>'k' = r.lz) then
        v_inh := jsonb_set(v_inh, '{{teilfaehigkeiten}}', pg_temp.kl_nach(coalesce(v_inh->'teilfaehigkeiten', '[]'::jsonb), coalesce(v_pos, jsonb_array_length(coalesce(v_inh->'teilfaehigkeiten', '[]'::jsonb))), r.x->'tf'));
      end if;
      if jsonb_typeof(v_inh->'abschnitte') = 'array' then
        v_inh := jsonb_set(v_inh, '{{abschnitte}}', (select jsonb_agg(case when ab->'lernziele' ? r.anker and not ab->'lernziele' ? r.lz
                     then jsonb_set(ab, '{{lernziele}}', pg_temp.kl_nach(ab->'lernziele', (select o from jsonb_array_elements_text(ab->'lernziele') with ordinality q(v, o) where v = r.anker)::int, to_jsonb(r.lz)))
                     else ab end order by o) from jsonb_array_elements(v_inh->'abschnitte') with ordinality q(ab, o)));
      end if;
      v_inh := jsonb_set(v_inh, '{{bewertung,lernziele_vertiefung}}', coalesce(v_inh#>'{{bewertung,lernziele_vertiefung}}', '[]'::jsonb) || to_jsonb(r.lz));
      for v_k, v_liste in select * from jsonb_each(v_inh#>'{{bewertung,pflicht_je_schulart}}') loop
        if v_k <> 'gym_by' and jsonb_typeof(v_liste) = 'array' and v_liste ? r.bezug and not v_liste ? r.lz then
          v_inh := jsonb_set(v_inh, array['bewertung', 'pflicht_je_schulart', v_k],
                             pg_temp.kl_nach(v_liste, (select o from jsonb_array_elements_text(v_liste) with ordinality q(v, o) where v = r.anker)::int, to_jsonb(r.lz)));
        end if;
      end loop;
      if jsonb_typeof(v_inh#>'{{bewertung,testaufgaben_je_lernziel}}') = 'object' and (v_inh#>array['bewertung', 'testaufgaben_je_lernziel']) ? r.bezug then
        v_inh := jsonb_set(v_inh, array['bewertung', 'testaufgaben_je_lernziel', r.lz], v_inh#>array['bewertung', 'testaufgaben_je_lernziel', r.bezug]);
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
        raise exception 'KL7-L ABBRUCH – nichts geändert: % von % Aufgaben eingefügt (%)', v_n, jsonb_array_length(r.x->'aufgaben'), r.lz; end if;
      -- Kann-Satz
      if not r.ohne_kann then insert into schule.etappe_text (thema_id, lernziel, kann, geaendert_am) values (r.th, r.lz, r.x->>'kann', now()); end if;
      -- Lehrplan-Zuordnung (nur die genannten RS-Einträge, nur vorhandene Listen mit dem Anker; Liste leer = unbekannt: nichts)
      for v_k in select jsonb_array_elements_text(r.x->'zuordnung') loop
        update schule.zuordnung z set etappen = z.etappen[1:array_position(z.etappen, r.anker)] || r.lz || z.etappen[array_position(z.etappen, r.anker) + 1:]
         where z.eintrag_id = v_k::bigint and z.thema_id = r.th and r.anker = any(z.etappen) and not r.lz = any(z.etappen);
      end loop;
      -- Stadt: Platz = Platz der Etappe in der Einheit; folgende Städte des Landes rücken nach (zweistufig wegen der eindeutigen Reihenfolge)
      continue when r.ohne_stadt;   -- nur in der Probe möglich (Befund)
      v_pos := (select o from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') with ordinality q(v, o) where e.id = r.e and v->>'lernziel' = r.lz);
      update schule.reise_stadt set reihenfolge = reihenfolge + 1000 where land_id = r.land and art = 'etappe' and reihenfolge >= v_pos;
      update schule.reise_stadt set reihenfolge = reihenfolge - 999 where land_id = r.land and art = 'etappe' and reihenfolge >= 1000;
      insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge, kuer_vorschlag)
      values ('etappe', r.land, r.th, r.e, r.lz, r.x#>>'{{stadt,name}}', (r.x#>>'{{stadt,b}}')::numeric, (r.x#>>'{{stadt,l}}')::numeric, (r.x#>>'{{stadt,g}}')::bigint,
              r.x#>>'{{stadt,gn}}', v_pos,
              nullif(array(select g from unnest(array{list(GRUPPEN)}::text[]) g, schule.einheit e
                            where e.id = r.e and jsonb_typeof(e.inhalt#>array['bewertung', 'pflicht_je_schulart', g]) = 'array'
                              and not e.inhalt#>array['bewertung', 'pflicht_je_schulart', g] ? r.lz order by g), '{{}}'));
    end loop;
  end if;
  -- 4. Aufgaben zuordnen (bei „neu“ schon vor dem Vorher-Stand), Regel und Fehlbilder (bei „neu“ nur prüfen)
  if v_zustand = 'alt' then fehler := pg_temp.kl_zuordnen(); end if;
  if cardinality(fehler) > 0 then raise exception 'KL7-L ABBRUCH – nichts geändert: %', array_to_string(fehler[1:20], ' | '); end if;
  if (select count(*) from kl_neu) <> {n_auf} then raise exception 'KL7-L ABBRUCH – nichts geändert: % statt {n_auf} neue Aufgaben', (select count(*) from kl_neu); end if;
  if v_zustand = 'neu' and exists (select 1 from schule.aufgabe t where t.einheit_id in (select e from kl_ziel) and t.variante_gruppe in (select lz from kl_ziel)
                                    and t.id not in (select id from kl_neu)) then
    raise exception 'KL7-L ABBRUCH – nichts geändert: weitere Aufgaben an den neuen Etappen'; end if;
  for r in select n.*, z.x zx, t as t from kl_neu n join kl_ziel z on z.nr = n.nr join schule.aufgabe t on t.id = n.id loop
    if v_zustand = 'alt' and r.zx->>'regel' is not null then
      insert into schule.aufgabe_regel (aufgabe_id, regel) values (r.id, r.zx->>'regel');
      v_n_rg := v_n_rg + 1;
    end if;
    if (select g.regel from schule.aufgabe_regel g where g.aufgabe_id = r.id) is distinct from r.zx->>'regel' then
      fehler := fehler || format('Aufgabe %s: Regel fehlt oder anders', r.id); end if;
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
  if (select count(*) from schule.aufgabe_fehlbild y where y.aufgabe_id in (select id from kl_neu)) <> {n_fb} then
    fehler := fehler || format('%s statt {n_fb} Fehlbilder', (select count(*) from schule.aufgabe_fehlbild y where y.aufgabe_id in (select id from kl_neu))); end if;
  -- übrige Teile im Zustand „neu“ vollständig?
  for r in select * from kl_ziel loop
    select e.inhalt into v_inh from schule.einheit e where e.id = r.e;
    v_v := v_inh->'etappen';
    if (select o from jsonb_array_elements(v_v) with ordinality q(v, o) where v->>'lernziel' = r.lz)
       is distinct from (select o + 1 from jsonb_array_elements(v_v) with ordinality q(v, o) where v->>'lernziel' = r.anker) then
      fehler := fehler || format('%s: steht nicht direkt hinter %s', r.lz, r.anker); end if;
    if (select v from jsonb_array_elements(v_v) q(v) where v->>'lernziel' = r.lz) is distinct from r.x->'karte' then fehler := fehler || format('%s: Lernkarte anders', r.lz); end if;
    if not coalesce(v_inh#>'{{bewertung,lernziele_vertiefung}}' ? r.lz, false) then fehler := fehler || format('%s: nicht in lernziele_vertiefung', r.lz); end if;
    for v_k, v_liste in select * from jsonb_each(v_inh#>'{{bewertung,pflicht_je_schulart}}') loop
      if (v_liste ? r.lz) is distinct from (v_k <> 'gym_by' and v_liste ? r.bezug) then
        fehler := fehler || format('%s: Pflicht in %s %s', r.lz, v_k, case when v_liste ? r.lz then 'gesetzt, soll nicht' else 'fehlt' end); end if;
    end loop;
    if not r.ohne_kann and (select t.kann from schule.etappe_text t where t.thema_id = r.th and t.lernziel = r.lz) is distinct from r.x->>'kann' then fehler := fehler || format('%s: Kann-Satz fehlt/anders', r.lz); end if;
    if not r.ohne_stadt and not exists (select 1 from schule.reise_stadt s where s.thema_id = r.th and s.lernziel = r.lz and s.geonames_id = (r.x#>>'{{stadt,g}}')::bigint and s.land_id = r.land) then
      fehler := fehler || format('%s: Stadt fehlt', r.lz); end if;
    for v_k in select jsonb_array_elements_text(r.x->'zuordnung') loop
      if exists (select 1 from schule.zuordnung z where z.eintrag_id = v_k::bigint and z.thema_id = r.th and z.etappen is not null and r.bezug = any(z.etappen) and not r.lz = any(z.etappen)) then
        fehler := fehler || format('%s: Lehrplan-Eintrag %s: Liste mit %s, aber ohne die Etappe', r.lz, v_k, r.bezug); end if;
    end loop;
    if not exists (select 1 from kl_ziel z where z.th = r.th and z.ohne_stadt)    -- Stadt übersprungen (nur Probe, Befund): Reise des Teils nicht prüfbar
       and exists (select 1 from schule.reise_abweichung w where w.thema_id = r.th) then
      fehler := fehler || format('Teil %s: reise_abweichung %s', r.th, (select string_agg(w.art || ':' || coalesce(w.lernziel, ''), ', ') from schule.reise_abweichung w where w.thema_id = r.th)); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'KL7-L ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;
  -- Pflicht-Zeilen je Kind (nur neue Zeilen; bestehende bleiben, siehe Prüfsumme)
  select count(*) into v_n_lz from schule.lernziel_stand;
  for r in select distinct e from kl_ziel loop perform schule.pflicht_abgleichen(r.e); end loop;
  v_n_lz := (select count(*) from schule.lernziel_stand) - v_n_lz;
  if v_zustand = 'neu' and v_n_lz <> 0 then raise exception 'KL7-L ABBRUCH – nichts geändert: zweiter Lauf legt % Lernziel-Zeilen an', v_n_lz; end if;

  -- 5. Stand nachher
  if pg_temp.kl_fp() is distinct from (select v from kl_vor where k = 'fp') then
    raise exception 'KL7-L ABBRUCH – nichts geändert: bestehende Daten verändert: %', pg_temp.kl_fp_diff((select v from kl_vor where k = 'fp')::jsonb); end if;
  for r in select * from kl_ziel loop
    if (select (to_jsonb(e) - 'inhalt')::text from schule.einheit e where e.id = r.e) is distinct from (select v from kl_vor where k = 'einheit:' || r.e) then
      raise exception 'KL7-L ABBRUCH – nichts geändert: Einheit % außerhalb des Inhalts verändert (Status/Freigabe)', r.e; end if;
    if pg_temp.kl_ohne((select e.inhalt from schule.einheit e where e.id = r.e), array(select lz from kl_ziel where e = r.e))
       is distinct from (select v::jsonb from kl_vor where k = 'inhalt:' || r.e) then
      raise exception 'KL7-L ABBRUCH – nichts geändert: Inhalt der Einheit % ist nicht „alter Inhalt + neue Etappen“', r.e; end if;
  end loop;
  select count(*) into v_ab_nach from schule.reise_abweichung w where w.thema_id not in (select z.th from kl_ziel z where z.ohne_stadt);
  if v_ab_nach <> v_ab_vor then raise exception 'KL7-L ABBRUCH – nichts geändert: reise_abweichung vorher %, nachher %', v_ab_vor, v_ab_nach; end if;
  v_nach := pg_temp.kl_kinder();
  for x in select jsonb_array_elements(v_nach) loop
    v_v := (select y from jsonb_array_elements(v_vor) y where y->'l' = x->'l');
    if v_v->'andere_stufen' is distinct from x->'andere_stufen' then fehler := fehler || format('Kind %s: Stufe eines anderen Flugs geändert', x->>'l'); end if;
    if v_v->'nachbessern' is distinct from x->'nachbessern' then fehler := fehler || format('Kind %s: nachbessern geändert', x->>'l'); end if;
    if v_v->'schuljahr_andere' is distinct from x->'schuljahr_andere' then fehler := fehler || format('Kind %s: Schuljahr anderer Flüge geändert', x->>'l'); end if;
    for f in select jsonb_array_elements(x->'teile') loop
      v_b := (select y from jsonb_array_elements(v_v->'teile') y where y->'th' = f->'th');
      if (v_b->>'stufe' in ('komplett', 'wiederholung') and coalesce(f->>'stufe', '') not in ('komplett', 'wiederholung'))
         or (v_b->>'route' = 'fertig' and (v_b->>'pflicht_offen')::int = 0 and (f->>'pflicht_offen')::int > 0) then
        v_wo := v_wo || jsonb_build_object('kind', x->'l', 'gruppe', x->'gruppe', 'teil', f->'th', 'vorher', v_b, 'nachher', f); end if;
    end loop;
    if v_v->'sj7'->'gym_by' is distinct from x->'sj7'->'gym_by' then
      v_gym := v_gym || jsonb_build_object('kind', x->'l', 'vorher', v_v->'sj7'->'gym_by', 'nachher', x->'sj7'->'gym_by'); end if;
    -- Entscheidung des Nutzers / Gegenprüfung 1339: GENAU diese Deltas je Lernendem – Ersteinspielen: Etappen +1, gelandet 0, Pflicht 0, Pflicht gelandet 0;
    -- Zweitlauf: alles 0. Gilt für ALLE Lernenden (Gym-Zahlen werden für jedes Kind gerechnet); fehlt die Zählung, ist das ebenfalls ein Befund.
    if to_regprocedure('schule.schuljahr_fluege_alle(bigint, boolean)') is not null
       and ((x#>>'{{sj7,gym_by,etappen}}')::int - (v_v#>>'{{sj7,gym_by,etappen}}')::int, (x#>>'{{sj7,gym_by,gelandet}}')::int - (v_v#>>'{{sj7,gym_by,gelandet}}')::int,
            (x#>>'{{sj7,gym_by,pflicht}}')::int - (v_v#>>'{{sj7,gym_by,pflicht}}')::int, (x#>>'{{sj7,gym_by,pflicht_gelandet}}')::int - (v_v#>>'{{sj7,gym_by,pflicht_gelandet}}')::int)
           is distinct from (case when v_zustand = 'alt' then 1 else 0 end, 0, 0, 0) then
      v_gym_zu := v_gym_zu || jsonb_build_object('kind', x->'l', 'soll', case when v_zustand = 'alt' then '+1 Etappe, gelandet/Pflicht/Pflicht gelandet gleich' else 'alles gleich' end,
                                                 'vorher', v_v->'sj7'->'gym_by', 'nachher', x->'sj7'->'gym_by');
    end if;
    v_kinder := v_kinder || jsonb_build_object('kind', x->'l', 'gruppe', x->'gruppe', 'teile_vorher', v_v->'teile', 'teile_nachher', x->'teile',
                  'kl7_vorher', v_v->'sj7', 'kl7_nachher', x->'sj7', 'ziel_vorher', v_v->'ziel', 'ziel_nachher', x->'ziel');
  end loop;
  if cardinality(fehler) > 0 then raise exception 'KL7-L ABBRUCH – nichts geändert: %', array_to_string(fehler, ' | '); end if;
  v_kurz := jsonb_build_object('zustand', case v_zustand when 'alt' then 'eingespielt' else 'schon eingespielt, nichts geändert' end,
    'schreiber_commit', '{SCHREIBER_COMMIT}', 'einheiten', (select jsonb_object_agg(lz, jsonb_build_object('thema', th, 'einheit', e)) from kl_ziel),
    'aufgaben', (select count(*) from kl_neu), 'regeln_neu', v_n_rg, 'fehlbilder_neu', v_n_fb, 'lernziel_zeilen_neu', v_n_lz,
    'wieder_offen', jsonb_array_length(v_wo), 'gym_klasse7_geaendert', jsonb_array_length(v_gym), 'gym_ausserhalb_erlaubnis', jsonb_array_length(v_gym_zu), 'vorpruefung', to_jsonb(v_befund),
    'zuordnungen_der_teile', (select jsonb_object_agg(q.th, q.z) from (select z0.thema_id th, jsonb_agg(jsonb_build_object('eintrag', z0.eintrag_id, 'bezug', z0.bezug, 'pruefstatus', z0.pruefstatus, 'etappen', z0.etappen) order by z0.eintrag_id) z
                               from schule.zuordnung z0 where z0.thema_id in (select th from kl_ziel) group by z0.thema_id) q));
  if jsonb_array_length(v_wo) > 0 then v_stop := v_stop || format('ein geschaffter Flug würde wieder offen: %s', v_wo); end if;
  if jsonb_array_length(v_gym_zu) > 0 then v_stop := v_stop || format('Gym Klasse 7 nicht genau wie erlaubt (Ersteinspielen +1 Etappe, sonst gleich): %s', v_gym_zu); end if;
  if cardinality(v_befund) > 0 then v_stop := v_stop || format('Vorprüfung: %s', array_to_string(v_befund, ' | ')); end if;
  if v_probe then
    raise exception 'KL7-L PROBELAUF % – % – Lehrplan: % – wieder offen: % – Gym Klasse 7: % – je Kind: % – ALLES zurückgerollt (nichts eingespielt)',
      case when cardinality(v_stop) = 0 then 'bestanden' else 'NICHT bestanden (Einspielen würde abbrechen: ' || array_to_string(v_stop, ' | ') || ')' end,
      v_kurz::text, v_lehrplan::text, v_wo::text, v_gym::text, v_kinder::text;
  end if;
  if cardinality(v_stop) > 0 then raise exception 'KL7-L ABBRUCH – nichts geändert: %', array_to_string(v_stop, ' | '); end if;
  -- Zieldatum (ZD-S1/S2): gespeichertes Ziel-Feld für Lernende mit Ziel neu pflegen (wie ZD-S2 beim Einspielen); nur beim Ersteinspielen
  if v_zustand = 'alt' and to_regprocedure('schule.ziel_pflegen(bigint, timestamp with time zone)') is not null and to_regclass('schule.ziel') is not null then
    for r in select distinct z.lernender_id from schule.ziel z where z.status <> 'abgeloest' order by 1 loop
      v_ziel := v_ziel || jsonb_build_object('kind', r.lernender_id, 'ziel', schule.ziel_pflegen(r.lernender_id) - 'verlauf');
    end loop;
  end if;
  if v_zustand = 'neu' then raise notice 'KL7-L schon eingespielt, nichts geändert – %', v_kurz::text;
  else raise notice 'KL7-L eingespielt – % – Ziel gepflegt: % – wieder offen: % – Gym Klasse 7: % – je Kind: %', v_kurz::text, v_ziel::text, v_wo::text, v_gym::text, v_kinder::text; end if;
end $kl7$;
"""
    return HILFEN + s


# Hilfsfunktionen (nur pg_temp, nur in dieser Sitzung) – vor dem do-Block, im selben Aufruf (eine Transaktion)
HILFEN = r"""-- KL7-L Hilfen (pg_temp, nur in dieser Sitzung; schreiben nichts)
select set_config('lock_timeout', '3s', true);
create or replace function pg_temp.kl_nach(p_arr jsonb, p_pos int, p_neu jsonb) returns jsonb language sql immutable as $f$
  select coalesce(jsonb_agg(v order by o), '[]'::jsonb) from (
    select v, o * 2 o from jsonb_array_elements(coalesce(p_arr, '[]'::jsonb)) with ordinality q(v, o)
    union all select p_neu, coalesce(p_pos, jsonb_array_length(coalesce(p_arr, '[]'::jsonb))) * 2 + 1) s;
$f$;
-- Inhalt ohne die neuen Lernziele (für den Vergleich „alter Inhalt + genau die neuen Einträge“)
create or replace function pg_temp.kl_ohne(p jsonb, p_lz text[]) returns jsonb language sql immutable as $f$
  select p
    || jsonb_build_object('etappen', coalesce((select jsonb_agg(v order by o) from jsonb_array_elements(p->'etappen') with ordinality q(v, o) where not (v->>'lernziel') = any(p_lz)), '[]'::jsonb))
    || case when jsonb_typeof(p->'teilfaehigkeiten') = 'array' then jsonb_build_object('teilfaehigkeiten',
         coalesce((select jsonb_agg(v order by o) from jsonb_array_elements(p->'teilfaehigkeiten') with ordinality q(v, o) where not (v->>'k') = any(p_lz)), '[]'::jsonb)) else '{}'::jsonb end
    || case when jsonb_typeof(p->'abschnitte') = 'array' then jsonb_build_object('abschnitte', (select jsonb_agg(
         case when jsonb_typeof(ab->'lernziele') = 'array' then jsonb_set(ab, '{lernziele}', coalesce((select jsonb_agg(v order by o) from jsonb_array_elements_text(ab->'lernziele') with ordinality q(v, o)
              where not v = any(p_lz)), '[]'::jsonb)) else ab end order by o2) from jsonb_array_elements(p->'abschnitte') with ordinality w(ab, o2))) else '{}'::jsonb end
    || jsonb_build_object('bewertung', (p->'bewertung')
         || case when jsonb_typeof(p#>'{bewertung,lernziele_vertiefung}') = 'array' then jsonb_build_object('lernziele_vertiefung',
              coalesce((select jsonb_agg(v order by o) from jsonb_array_elements_text(p#>'{bewertung,lernziele_vertiefung}') with ordinality q(v, o) where not v = any(p_lz)), '[]'::jsonb)) else '{}'::jsonb end
         || case when jsonb_typeof(p#>'{bewertung,pflicht_je_schulart}') = 'object' then jsonb_build_object('pflicht_je_schulart',
              (select jsonb_object_agg(k, case when jsonb_typeof(l) = 'array' then coalesce((select jsonb_agg(v order by o) from jsonb_array_elements_text(l) with ordinality q(v, o) where not v = any(p_lz)), '[]'::jsonb) else l end)
                 from jsonb_each(p#>'{bewertung,pflicht_je_schulart}') x(k, l))) else '{}'::jsonb end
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
  v := v || jsonb_build_object('zuordnung', (select md5(coalesce(string_agg((to_jsonb(x) - 'etappen')::text || '#' || coalesce(array_to_string(array(select y from unnest(x.etappen) y
                                              where not (y = any(array(select lz from kl_ziel where th = x.thema_id)))), ','), '-'), '|' order by x::text), '')) from schule.zuordnung x));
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
-- Bericht je Kind (liest nur): Gruppe, je neuer Teil Stufe/Etappen/gelandet/Route, Schuljahr Klasse 7, Ziel, nachbessern, Stufen aller anderen Flüge
create or replace function pg_temp.kl_kinder() returns jsonb language plpgsql as $f$
declare l record; z record; v jsonb := '[]'; t jsonb; st jsonb; sj jsonb; sja text; zl jsonb; nb text; ast text; v_pf text[];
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
      t := t || jsonb_build_object('th', z.th, 'stufe', st->>'stufe', 'etappen', st->'etappen', 'gelandet', st->'gelandet',
              'route', (select r.status from schule.route r join schule.einheit e on e.id = z.e where r.lernender_id = l.id and r.block_id = e.block_id and r.art = 'normal' order by r.id limit 1),
              'pflicht', to_jsonb(v_pf),
              'pflicht_offen', (select count(*) from unnest(coalesce(v_pf, '{}')) p where not exists (select 1 from schule.karte_stand k where k.lernender_id = l.id and k.einheit_id = z.e and k.lernziel = p and (k.sitzt or k.gesetzt_am is not null))
                                                                         and not exists (select 1 from schule.lernziel_stand s where s.lernender_id = l.id and s.einheit_id = z.e and s.lernziel = p and s.status in ('nachgewiesen', 'korrigiert', 'gesichert'))),
              'korrektur_offen', (select count(*) from schule.lernziel_stand s where s.lernender_id = l.id and s.einheit_id = z.e and s.status = 'fehler'));
    end loop;
    sj := null; sja := null;
    if hat_sj then
      select jsonb_object_agg(q.sa, q.w) into sj from (
        select f.schulart sa, jsonb_build_object('etappen', sum(f.etappen), 'gelandet', sum(f.gelandet), 'pflicht', sum(f.etappen_pflicht), 'pflicht_gelandet', sum(f.gelandet_pflicht),
                                                 'prozent', case when sum(f.etappen) > 0 then round(100.0 * sum(f.gelandet) / sum(f.etappen)) end,
                                                 'prozent_pflicht', case when sum(f.etappen_pflicht) > 0 then round(100.0 * sum(f.gelandet_pflicht) / sum(f.etappen_pflicht)) end) w
          from schule.schuljahr_fluege_alle(l.id, false) f where f.klasse = 7 and f.pflicht and f.mit_einheit and f.schulart in ('gym_by', 'rs_by') group by f.schulart) q;
      select md5(coalesce(string_agg(f::text, '|' order by f::text), '')) into sja from schule.schuljahr_fluege_alle(l.id, false) f where f.thema_id not in (select th from kl_ziel);
    end if;
    zl := case when hat_zl then schule.ziel_rechnen(l.id) end;
    nb := case when hat_nb then md5(coalesce(schule.nachbessern(l.id)::text, '')) end;
    ast := case when hat_ts then (select md5(coalesce(string_agg(th.id || ':' || coalesce(schule.thema_stufe(l.id, th.id)::text, ''), '|' order by th.id), ''))
                                    from schule.thema th where th.id not in (select th from kl_ziel)) end;
    v := v || jsonb_build_object('l', l.id, 'gruppe', schule.kind_gruppe(l.id), 'teile', t, 'sj7', sj, 'schuljahr_andere', sja, 'ziel', zl, 'nachbessern', nb, 'andere_stufen', ast);
  end loop;
  return v;
end $f$;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'kl7l_einspielen.sql': e, AUS / 'kl7l_probe.sql': paket(True)}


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
