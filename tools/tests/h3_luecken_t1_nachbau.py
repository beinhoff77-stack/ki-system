#!/usr/bin/env python3
"""Nachbau für die Tests der H3-Lücken-Pakete Tranche 1 (lokales PostgreSQL 16, Schema schule).
ECHT (am 12.12.2026 per SELECT aus der Datenbank gelesen): Einheit 9 (inhalt, Spalten), Thema 21 (Auszug), Block 47, Reise-Land 6, die 14 Städte, die 14 Kann-Sätze, Trigger und Funktionen
aufgabe_schutz / aufgabe_bedingung_schutz / einheit_schutz / regelbezug_schutz, Spalten und Constraints von aufgabe / einheit / reise_stadt / etappe_text, antwort_bewerten.
SYNTHETISCH (nur Größenordnung/Struktur): übrige Aufgaben, Kinderdaten, weitere Einheiten. Aufruf: python3 -I tools/tests/h3_luecken_t1_nachbau.py > nachbau.sql
"""
import json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t1 as G  # noqa: E402

STAEDTE = [(53, 'München', 48.13743, 11.57549, 'bruchteil_von', 2867714, 'Munich'), (54, 'Augsburg', 48.37154, 10.89851, 'anteil_bestimmen', 2954172, 'Augsburg'),
           (55, 'Stuttgart', 48.78232, 9.17702, 'ganzes_bestimmen', 2825297, 'Stuttgart'), (56, 'Heidelberg', 49.40768, 8.69079, 'erweitern', 2907911, 'Heidelberg'),
           (57, 'Frankfurt am Main', 50.11552, 8.68417, 'ggt', 2925533, 'Frankfurt am Main'), (58, 'Köln', 50.93333, 6.95, 'kuerzen', 2886242, 'Köln'),
           (59, 'Münster', 51.96236, 7.62571, 'verhaeltnis_kuerzen', 2867543, 'Münster'), (60, 'Bremen', 53.07582, 8.80717, 'gleichwertig', 2944388, 'Bremen'),
           (61, 'Hamburg', 53.55073, 9.99302, 'gemischte_zahlen', 2911298, 'Hamburg'), (62, 'Lübeck', 53.86893, 10.68729, 'kgv', 2875601, 'Lübeck'),
           (63, 'Berlin', 52.52437, 13.41053, 'vergleichen', 2950159, 'Berlin'), (64, 'Dresden', 51.05089, 13.73832, 'zahlenstrahl', 2935022, 'Dresden'),
           (65, 'Leipzig', 51.33962, 12.37129, 'zahlbereiche', 2879139, 'Leipzig'), (66, 'Nürnberg', 49.45421, 11.07752, 'verstehen', 2861650, 'Nuremberg')]
KANN = {'anteil_bestimmen': 'angeben, welcher Anteil gefärbt oder gemeint ist, und den Bruch kürzen', 'bruchteil_von': 'einen Bruchteil einer Größe ausrechnen, zum Beispiel 3/4 von 20 €',
        'erweitern': 'Zähler und Nenner mit derselben Zahl malnehmen und zwei Brüche gleichnamig machen', 'ganzes_bestimmen': 'aus einem bekannten Teil das Ganze berechnen',
        'gemischte_zahlen': 'gemischte Zahlen in unechte Brüche umwandeln und zurück', 'ggt': 'den größten gemeinsamen Teiler zweier Zahlen finden und in Aufgaben nutzen',
        'gleichwertig': 'fehlende Zahlen in Verhältnissen wie 5 : 8 = 45 : □ ergänzen und Mischungen vergleichen', 'kgv': 'das kleinste gemeinsame Vielfache zweier Zahlen finden und in Aufgaben nutzen',
        'kuerzen': 'Zähler und Nenner durch dieselbe Zahl teilen, bis sich nichts mehr kürzen lässt', 'vergleichen': 'Brüche mit verschiedenen Nennern über den Hauptnenner vergleichen',
        'verhaeltnis_kuerzen': 'Verhältnisse wie 27 : 63 so weit wie möglich kürzen', 'verstehen': 'Aussagen über Brüche prüfen und mit einem Gegenbeispiel widerlegen',
        'zahlbereiche': 'negative Brüche am Zahlenstrahl finden und Brüche der Größe nach ordnen', 'zahlenstrahl': 'Brüche zwischen 0 und 1 auf dem Zahlenstrahl markieren und ablesen'}
FB_FUNKTIONEN = r"""
-- Abschrift (Nachbildung) von schule.fehlbild_finden und schule.fehlbild_probeantwort, Stand der echten Datenbank 12.12.2026 (Leerzeichen-Klasse: normales, geschütztes und schmales geschütztes Leerzeichen)
create function schule.fehlbild_finden(a schule.aufgabe, p_antwort jsonb) returns smallint language plpgsql stable set search_path to '' as $f$
declare s text; e text; v numeric; tol numeric; i int; n int := 0; v_nr smallint; v_soll jsonb;
begin
  if a.id is null or jsonb_typeof(p_antwort) is distinct from 'object' then return null; end if;
  if not exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id) then return null; end if;
  if a.antworttyp in ('auswahl', 'markierung') then
    if coalesce(p_antwort->>'index', '') !~ '^\d{1,4}$' or (p_antwort->>'index')::int = (a.loesung->>'index')::int then return null; end if;
    select min(f.nr), count(*) into v_nr, n from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id and f.art = 'index' and f.wert::int = (p_antwort->>'index')::int;
  elsif a.antworttyp = 'luecken' then
    v_soll := a.loesung->'werte';
    if jsonb_typeof(p_antwort->'werte') is distinct from 'array' or jsonb_typeof(v_soll) is distinct from 'array' or jsonb_array_length(p_antwort->'werte') <> jsonb_array_length(v_soll) then return null; end if;
    for i in 0 .. jsonb_array_length(v_soll) - 1 loop
      s := replace(replace(regexp_replace(coalesce(p_antwort->'werte'->>i, ''), '[\s\u00a0\u202f]', '', 'g'), '−', '-'), '–', '-');
      if left(s, 1) = '+' then s := substr(s, 2); end if;
      if s !~ '^-?\d{1,15}$' then return null; end if;
      if s::numeric <> (v_soll->>i)::numeric then
        select min(f.nr), count(*) into v_nr, n from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id and f.art = 'luecke' and f.luecke = i + 1 and f.wert::numeric = s::numeric;
        exit;
      end if;
    end loop;
  elsif a.antworttyp = 'text' then
    s := upper(regexp_replace(coalesce(p_antwort->>'wert', ''), '[\s\u00a0\u202f]', '', 'g'));
    if s = '' or s = upper(a.loesung->>'text') then return null; end if;
    select min(f.nr), count(*) into v_nr, n from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id and f.art = 'text' and upper(regexp_replace(f.wert, '[\s\u00a0\u202f]', '', 'g')) = s;
  elsif a.antworttyp = 'zahl' then
    s := regexp_replace(coalesce(p_antwort->>'wert', ''), '[\s\u00a0\u202f]', '', 'g');
    if s = '' or position('.' in s) > 0 then return null; end if;
    e := a.loesung->>'einheit';
    if e is not null then s := replace(s, e, ''); end if;
    s := replace(replace(s, '−', '-'), ',', '.');
    if s !~ '^-?\d{1,15}(\.\d{1,15})?$' then return null; end if;
    v := s::numeric;
    tol := greatest(1e-9, coalesce((a.loesung->>'toleranz')::numeric, 0));
    if abs(v - (a.loesung->>'wert')::numeric) <= tol then return null; end if;
    select min(f.nr), count(*) into v_nr, n from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id and f.art = 'zahl' and abs(f.wert::numeric - v) <= tol;
  end if;
  return case when n = 1 then v_nr end;
exception when others then return null;
end $f$;
create function schule.fehlbild_probeantwort(a schule.aufgabe, p_art text, p_luecke integer, p_wert text) returns jsonb language sql immutable set search_path to '' as $f$
  select case p_art
    when 'index' then jsonb_build_object('index', p_wert::int)
    when 'text' then jsonb_build_object('wert', p_wert)
    when 'zahl' then jsonb_build_object('wert', replace(p_wert, '.', ','))
    when 'luecke' then jsonb_build_object('werte', (select jsonb_agg(case when o = p_luecke then to_jsonb(p_wert::numeric) else x end order by o) from jsonb_array_elements(a.loesung->'werte') with ordinality t(x, o)))
  end;
$f$;
"""

lit = lambda s: "'" + s.replace("'", "''") + "'"

AW = r"""
create function schule.antwort_bewerten(p_aufgabe schule.aufgabe, p_antwort jsonb) returns jsonb language plpgsql set search_path to '' as $f$
declare s text; e text; n int; v numeric; w numeric; tol numeric; i int; v_soll jsonb; v_ok boolean := true; v_grund text; v_ant numeric[] := '{}'; v_sol numeric[] := '{}';
begin
  if p_aufgabe.antworttyp = 'luecken' then
    v_soll := p_aufgabe.loesung->'werte';
    if jsonb_typeof(p_antwort->'werte') is distinct from 'array' or jsonb_array_length(p_antwort->'werte') <> jsonb_array_length(v_soll) then return jsonb_build_object('format_ok', false); end if;
    for i in 0 .. jsonb_array_length(v_soll) - 1 loop
      s := regexp_replace(coalesce(p_antwort->'werte'->>i, ''), '[\s  ]', '', 'g'); s := replace(replace(s, '−', '-'), '–', '-');
      if left(s, 1) = '+' then s := substr(s, 2); end if;
      if s = '' then return jsonb_build_object('format_ok', false); end if;
      if position('.' in s) > 0 or position(',' in s) > 0 then return jsonb_build_object('format_ok', false); end if;
      if s !~ '^-?\d+$' then return jsonb_build_object('format_ok', false); end if;
      if s::numeric <> (v_soll->>i)::numeric then v_ok := false; end if;
    end loop;
    if v_ok then return jsonb_build_object('format_ok', true, 'richtig', true); end if;
    return jsonb_build_object('format_ok', true, 'richtig', false);
  end if;
  if p_aufgabe.antworttyp in ('auswahl','markierung') then
    if coalesce(p_antwort->>'index','') !~ '^\d+$' then return jsonb_build_object('format_ok', false); end if;
    n := (p_antwort->>'index')::int;
    if p_aufgabe.antworttyp = 'auswahl' and n >= jsonb_array_length(p_aufgabe.antworten) then return jsonb_build_object('format_ok', false); end if;
    return jsonb_build_object('format_ok', true, 'richtig', n = (p_aufgabe.loesung->>'index')::int);
  end if;
  s := regexp_replace(coalesce(p_antwort->>'wert',''), '[\s  ]', '', 'g');
  if s = '' then return jsonb_build_object('format_ok', false); end if;
  if position('.' in s) > 0 then return jsonb_build_object('format_ok', false); end if;
  e := p_aufgabe.loesung->>'einheit';
  if e is not null then s := replace(s, e, ''); end if;
  s := replace(replace(s, '−', '-'), ',', '.');
  if s !~ '^-?\d+(\.\d+)?$' then return jsonb_build_object('format_ok', false); end if;
  v := s::numeric; w := (p_aufgabe.loesung->>'wert')::numeric; tol := greatest(1e-9, coalesce((p_aufgabe.loesung->>'toleranz')::numeric, 0));
  return jsonb_build_object('format_ok', true, 'richtig', abs(v - w) <= tol);
end $f$;
"""
DDL = r"""
create schema schule;
create function schule.bed_gueltig(p_frage jsonb, p_loesung jsonb) returns text language sql as $$ select null::text $$;
create table schule.thema (id bigint primary key, fach text, schluessel text, unterthema text, kurz text, klasse_fest jsonb, pruefstatus text, reihenfolge int);
create table schule.block (id bigint primary key, fach text, schluessel text, titel text, ziel_klasse int);
create table schule.einheit (id bigint primary key, thema_id bigint not null references schule.thema(id), block_id bigint references schule.block(id), version int not null, status text not null check (status in ('entwurf','geprueft','freigegeben','ersetzt')),
  schema_version smallint, inhalt jsonb, erstellt_von text, geprueft_von text, geprueft_am timestamptz, freigegeben_von text, freigegeben_am timestamptz, angelegt_am timestamptz, unique (thema_id, version));
create unique index einheit_eine_freigegebene on schule.einheit (thema_id) where status = 'freigegeben';
create table schule.expedition (id bigint primary key);
create table schule.aufgabe (id bigint generated by default as identity primary key, einheit_id bigint not null references schule.einheit(id) on delete cascade, thema_id bigint not null references schule.thema(id), teilfaehigkeit text,
  art text not null check (art in ('uebung','blocktest','nachtest')), stufe smallint check (stufe between 1 and 3), variante_gruppe text, antworttyp text not null check (antworttyp in ('auswahl','zahl','text','markierung','luecken','bedingung')),
  frage jsonb not null, antworten jsonb, loesung jsonb not null, tipp text, loesungsweg text, punkte_max numeric not null default 1, reihenfolge int not null default 0,
  pool text not null check (pool in ('uebung','test','korrektur','sicherung','bonus','expedition')), freigegeben boolean not null default true, typ text, expedition_id bigint references schule.expedition(id), teil text, form text, zaehlt text,
  check (pool <> 'bonus' or (typ = 'knobel' and stufe = 3)), check (zaehlt is null or zaehlt in ('ja','nein')),
  check (typ is null or typ in ('direkt','erkennen','mehrschritt','einkleidung','umkehr','darstellung','rueckwaerts','verknuepfen','begruenden','fehler','transfer','parameter','pruefung','knobel')),
  check (antworttyp <> 'bedingung' or (schule.bed_gueltig(frage, loesung) is null)));
create index aufgabe_einheit on schule.aufgabe (einheit_id, art, reihenfolge);
create table schule.aufgabe_fehlbild (aufgabe_id bigint not null references schule.aufgabe(id) on delete cascade, nr smallint not null check (nr >= 1), art text not null check (art in ('zahl','index','luecke','text')), luecke smallint, wert text not null, beschreibung text not null check (length(beschreibung) between 1 and 600), fehlbild text check (fehlbild is null or fehlbild ~ '^fb\.[a-z0-9_.]+$'), regel text check (regel is null or regel ~ '^(rr|id)\.[a-z0-9_.]+$'), am timestamptz not null default now(), primary key (aufgabe_id, nr),
  check ((art = 'luecke') = (luecke is not null) and (luecke is null or luecke >= 1)),
  check (case art when 'index' then wert ~ '^\d{1,4}$' when 'text' then length(wert) between 1 and 200 else wert ~ '^-?\d{1,15}(\.\d{1,15})?$' end));
create table schule.aufgabe_regel (aufgabe_id bigint primary key references schule.aufgabe(id) on delete cascade, regel text not null check (regel ~ '^(rr|id)\.[a-z0-9_.]+$'), am timestamptz not null default now());
create table schule.aufgabe_vtest (aufgabe_id bigint primary key references schule.aufgabe(id), kennung text, ersetzt_test bigint references schule.aufgabe(id), schema text, am timestamptz);
create table schule.aufgabe_nicht_schwer (aufgabe_id bigint primary key references schule.aufgabe(id), schluessel text, grund text, quelle text, am timestamptz);
create table schule.etappe_text (thema_id bigint not null references schule.thema(id), lernziel text not null, kann text, geaendert_am timestamptz, primary key (thema_id, lernziel));
create table schule.reise_land (id bigint primary key, art text, iso text, name text, kontinent_id bigint, thema_id bigint, flug_schluessel text, reihenfolge int, unique (id, thema_id));
create table schule.reise_stadt (id bigint generated by default as identity primary key, art text not null check (art in ('etappe','reserve')), land_id bigint not null references schule.reise_land(id), thema_id bigint, einheit_id bigint references schule.einheit(id),
  lernziel text, name text not null, breite numeric(9,5) not null check (breite between -90 and 90), laenge numeric(9,5) not null check (laenge between -180 and 180), geonames_id bigint not null unique, geonames_name text, reihenfolge int not null check (reihenfolge > 0),
  kuer_vorschlag text[], check ((art = 'etappe') = (thema_id is not null and lernziel is not null)), unique (thema_id, lernziel), unique (land_id, art, reihenfolge), foreign key (land_id, thema_id) references schule.reise_land(id, thema_id));
create table schule.lernender (id bigint primary key, anzeigename text, klasse int, schulart text, ist_test boolean);
create table schule.karte_stand (lernender_id bigint, einheit_id bigint, lernziel text, serie int, richtig int, falsch int, sitzt boolean, primary key (lernender_id, einheit_id, lernziel));
create table schule.lernziel_stand (lernender_id bigint, einheit_id bigint, lernziel text, pflicht boolean, status text default 'offen', fehler_anzahl smallint default 0, sicherungen smallint default 0, letzte_sitzung_id bigint, aktualisiert_am timestamptz default now(), primary key (lernender_id, einheit_id, lernziel));
create table schule.versuch (id bigint generated by default as identity primary key, lernender_id bigint, aufgabe_id bigint references schule.aufgabe(id), richtig boolean, am timestamptz);
create table schule.misch_ausgabe (id bigint generated by default as identity primary key, lernender_id bigint, aufgabe_id bigint references schule.aufgabe(id), einheit_id bigint, lernziel text);
create table schule.rueckmeldung (id bigint generated by default as identity primary key, aufgabe_id bigint references schule.aufgabe(id), einheit_id bigint, lernziel text, text text);
create table schule.wiederholung (id bigint generated by default as identity primary key, lernender_id bigint, aufgabe_id bigint references schule.aufgabe(id));
create table schule.testsitzung (id bigint generated by default as identity primary key, lernender_id bigint, einheit_id bigint, aufgaben jsonb, art text, status text);
create table schule.cockpit_np_erstwert (versuch_id bigint, lernender_id bigint, aufgabe_id bigint, richtig boolean);
create table schule.sterne (id bigint generated by default as identity primary key, lernender_id bigint, menge int, grund text);
create table schule.route (id bigint generated by default as identity primary key, lernender_id bigint, block_id bigint, position int, art text, status text);
create function schule.aufgabe_schutz() returns trigger language plpgsql as $b$
begin
  if coalesce(new.pool, old.pool) = 'expedition' and coalesce(old.pool, new.pool) = 'expedition' then return coalesce(new, old); end if;
  if exists (select 1 from schule.einheit e where e.id = coalesce(old.einheit_id, new.einheit_id) and e.status = 'freigegeben') then
    raise exception 'Aufgaben einer freigegebenen Einheit sind unveränderlich';
  end if;
  return coalesce(new, old);
end $b$;
create function schule.aufgabe_bedingung_schutz() returns trigger language plpgsql as $b$
begin
  if old.antworttyp = 'bedingung'
     and (new.antworttyp, new.frage->'felder', new.loesung->'bedingungen', new.loesung->'beispiel')
         is distinct from (old.antworttyp, old.frage->'felder', old.loesung->'bedingungen', old.loesung->'beispiel')
     and exists (select 1 from schule.versuch v where v.aufgabe_id = old.id) then
    raise exception 'Aufgabe % (Typ bedingung) hat schon Versuche: Felder, Bedingungen und Beispiel sind unveränderlich. Lege eine neue Aufgabe an.', old.id;
  end if;
  return new;
end $b$;
create function schule.einheit_schutz() returns trigger language plpgsql as $b$
begin
  if old.status = 'freigegeben' and (new.inhalt is distinct from old.inhalt or new.thema_id <> old.thema_id or new.version <> old.version) then
    raise exception 'Freigegebene Einheit ist unveränderlich – neue Version anlegen';
  end if;
  return new;
end $b$;
create function schule.regelbezug_schutz() returns trigger language plpgsql set search_path to '' as $b$
begin
  if exists (select 1 from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
              where a.id = old.aufgabe_id and e.status = 'freigegeben' and a.pool is distinct from 'expedition') then
    raise exception 'RB-S: Regel und Fehlbilder einer Aufgabe in einer freigegebenen Einheit sind unveränderlich (Berichtigung = neue Aufgabe)';
  end if;
  return coalesce(new, old);
end $b$;
create function schule.lernziel_rueckfall() returns trigger language plpgsql as $b$
begin
  if new.status = 'fehler' and old.status is distinct from 'fehler'
     and exists (select 1 from schule.abgelegt g where g.lernender_id = new.lernender_id and g.bezug = 'etappe:' || new.einheit_id || ':' || new.lernziel) then
    update schule.karte_stand set wdh_ab = now(), wdh_lerntage = 1, faellig_am = now() + interval '1 day'
     where lernender_id = new.lernender_id and einheit_id = new.einheit_id and lernziel = new.lernziel
       and sitzt and wdh_ab is null and faellig_am is null and wdh_lerntage is null;
  end if;
  return new;
end $b$;
-- Tabellen der echten Datenbank, die der Nachbau nur als leere Hüllen braucht (Spalten per SELECT aus information_schema der echten Datenbank, ohne Constraints)
create table schule.abgelegt (lernender_id bigint, bezug text, art text, einheit_id bigint, lernziel text, thema_id bigint, block_id bigint, sterne integer, am timestamptz);
create table schule.besprochen (lernender_id bigint, einheit_id bigint, lernziel text, von text, am timestamptz);
create table schule.block_thema (block_id bigint, thema_id bigint, reihenfolge integer);
create table schule.cockpit_besprechung_etappe (id bigint, besprechung_id bigint, lernender_id bigint, einheit_id bigint, lernziel text, hinzugefuegt_am timestamptz, hinzugefuegt_von text, entfernt_am timestamptz, stufe smallint, neue_aufgabe_id bigint, neue_gesehen_am timestamptz, fehler_aufgaben text[], besprochen_am timestamptz, besprochen_von text, zurueck_am timestamptz, np_anzahl smallint, np_richtig smallint, np_lerntage smallint);
create table schule.cockpit_np_ausgabe (id bigint, lernender_id bigint, einheit_id bigint, lernziel text, aufgabe_id bigint, misch_ausgabe_id bigint, tag date, am timestamptz);
create table schule.flug_erstabschluss (lernender_id bigint, einheit_id bigint, sitzung_id bigint, am timestamptz);
create table schule.voraussetzung (thema_id bigint, braucht_id bigint, begruendung text, art text);
create table schule.wdh_runde (lernender_id bigint, tag date, ziel integer, faellig integer, angelegt_am timestamptz, fertig_am timestamptz);
create table schule.wdh_runde_etappe (lernender_id bigint, tag date, nr integer, einheit_id bigint, lernziel text, bearbeitet_am timestamptz, np_aufgabe_id bigint);
create table schule.wdh_staffel_sicherung (lernender_id bigint, einheit_id bigint, lernziel text, faellig_am timestamptz, wdh_ab timestamptz, wdh_lerntage smallint, gesichert_am timestamptz, richtig integer, falsch integer, wdh_ab_neu timestamptz, zurueck_am timestamptz, lauf text, frueher jsonb);
create table schule.zuordnung (id bigint, eintrag_id bigint, thema_id bigint, bezug text, begruendung text, pruefstatus text, rolle text, etappen text[]);
create table schule.regel (schluessel text primary key, wert jsonb, hinweis text);
insert into schule.regel values ('stufe3_nicht_schwer_an', '1', null), ('nachtest_min_aufgaben', '5', null);
create function schule.aufgabe_zaehlt(a schule.aufgabe) returns boolean language sql immutable set search_path to '' as $b$
  select a.zaehlt is distinct from 'nein';
$b$;
create function schule.wd_regel(p text, p_std integer) returns integer language sql stable set search_path to '' as $b$
  select coalesce((select case when jsonb_typeof(r.wert) = 'number' and (r.wert #>> '{}')::numeric = trunc((r.wert #>> '{}')::numeric)
                          then (r.wert #>> '{}')::numeric::int else (r.wert #>> '{}')::int end
                    from schule.regel r where r.schluessel = p), p_std);
$b$;
create function schule.aufgabe_schwer_zaehlt(a schule.aufgabe) returns boolean language sql stable set search_path to '' as $b$
  -- STUFE3-REGEL: zählt die (schon als Stufe 3 mit schwerem Typ erkannte) Aufgabe als „schwere Aufgabe“ für die Landung?
  -- Nein nur, wenn der Schalter an ist, die Aufgabe in schule.aufgabe_nicht_schwer steht UND ihre Etappe noch eine andere echte schwere Aufgabe hat
  -- (Übung, freigegeben, zählend, Stufe 3 mit schwerem Typ, nicht gelistet). Schutzregel: ohne verbleibende schwere Aufgabe zählt jede.
  select schule.wd_regel('stufe3_nicht_schwer_an', 0) <> 1
      or not exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = a.id)
      or not exists (select 1 from schule.aufgabe b
                      where b.einheit_id = a.einheit_id and b.variante_gruppe = a.variante_gruppe and b.pool = 'uebung' and b.freigegeben
                        and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                        and not exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = b.id));
$b$;
create function schule.karte_ziel(p_einheit bigint, p_lz text) returns integer language sql stable set search_path to '' as $b$
  select least(6, greatest(2, count(*)))::int from schule.aufgabe a
   where schule.aufgabe_zaehlt(a) and a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben;
$b$;
create function schule.karte_typen_noetig(p_einheit bigint, p_lz text) returns integer language sql stable set search_path to '' as $b$
  select least(2, count(distinct a.typ))::int from schule.aufgabe a
   where schule.aufgabe_zaehlt(a) and a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben and a.typ is not null;
$b$;
create function schule.karte_schwer_noetig(p_einheit bigint, p_lz text) returns boolean language sql stable set search_path to '' as $b$
  select exists (select 1 from schule.aufgabe a
   where schule.aufgabe_zaehlt(a) and a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben and a.stufe = 3);
$b$;
create trigger aufgabe_bedingung_schutz before update on schule.aufgabe for each row execute function schule.aufgabe_bedingung_schutz();
create trigger aufgabe_schutz before delete or update on schule.aufgabe for each row execute function schule.aufgabe_schutz();
create trigger aufgabe_fehlbild_schutz before delete or update on schule.aufgabe_fehlbild for each row execute function schule.regelbezug_schutz();
create trigger aufgabe_regel_schutz before delete or update on schule.aufgabe_regel for each row execute function schule.regelbezug_schutz();
create trigger einheit_schutz before update on schule.einheit for each row execute function schule.einheit_schutz();
create trigger lernziel_rueckfall after update of status on schule.lernziel_stand for each row execute function schule.lernziel_rueckfall();
"""


def daten_sql():
    alt = G.inhalt_alt(); o = []
    o.append("insert into schule.thema values (21, 'Mathematik', 'bruch.brueche', 'Brüche und Anteile', 'Du lernst, mit Anteilen wie drei Viertel zu rechnen.', '{\"rs_by\": 6, \"ib_myp\": 1}', 'ungeprueft', 1), (5, 'Mathematik', 'gleichungen.bruch', 'Bruchgleichungen', null, '{}', 'ungeprueft', 2), (27, 'Mathematik', 'groessen.verhaeltnisse', 'Verhältnisse', null, '{}', 'ungeprueft', 3);")
    o.append("insert into schule.block values (47, 'Mathematik', 'z3', 'Brüche', 6), (60, 'Mathematik', 'x', 'Bruchgleichungen', 8), (51, 'Mathematik', 'y', 'Verhältnisse', 7);")
    o.append(f"insert into schule.einheit values (9, 21, 47, 1, 'freigegeben', 1, {lit(json.dumps(alt, ensure_ascii=False))}::jsonb, 'Claude (Opus), Paket Klasse 6', 'Prüfer-Chats Erklärungen/Aufgaben, eingearbeitet', '2026-11-14T14:26:21.422541+00', 'Sebastian (über Claude, 14.11.)', '2026-11-14T14:26:21.422541+00', 'x'::text::timestamptz) on conflict do nothing;".replace("'x'::text::timestamptz", "'2026-11-14T12:25:21.524796+00'"))
    o.append("insert into schule.einheit values (20, 5, 60, 1, 'freigegeben', 1, '{\"etappen\": [{\"lernziel\": \"verhaeltnis\"}]}', 'syn', 'syn', now(), 'syn', now(), now());")
    o.append("insert into schule.reise_land values (6, 'flug', 'DE', 'Deutschland', 1, 21, '21', 6);")
    for i, n, b, l, lz, g, gn in STAEDTE:
        o.append(f"insert into schule.reise_stadt (id, art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, geonames_name, reihenfolge) overriding system value values ({i}, 'etappe', 6, 21, 9, {lit(lz)}, {lit(n)}, {b}, {l}, {g}, {lit(gn)}, {i - 52});")
    o.append("select setval(pg_get_serial_sequence('schule.reise_stadt', 'id'), 66);")
    for lz, k in KANN.items():
        o.append(f"insert into schule.etappe_text values (21, {lit(lz)}, {lit(k)}, now());")
    # synthetisch: 3 Aufgaben je Etappe der Einheit 9 (alle freigegeben), Fremd-Einheit 20, Kinder, Karten, ein Versuch an einer Nachbar-Aufgabe
    for i, e in enumerate(alt['etappen']):
        for k in range(3):
            o.append(f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, loesungsweg, reihenfolge, pool, typ) values (9, 21, {lit(e['lernziel'])}, 'uebung', {k + 1}, {lit(e['lernziel'])}, 'zahl', '{{\"text\": \"synthetisch {i}.{k}\"}}', '{{\"wert\": {i + k}}}', 'syn', {800 + i * 10 + k}, 'uebung', 'direkt');")
    for k in range(5):
        o.append(f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (20, 5, 'verhaeltnis', 'uebung', 1, 'verhaeltnis', 'zahl', '{{\"text\": \"fremd {k}\"}}', '{{\"wert\": {k}}}', {k}, 'uebung');")
    o.append("insert into schule.aufgabe_regel select id, 'rr.kuerzen', now() from schule.aufgabe where einheit_id = 20 limit 2;")
    o.append("insert into schule.aufgabe_fehlbild select id, 1, 'zahl', null, '1', 'b', 'fb.syn', 'rr.kuerzen', now() from schule.aufgabe where einheit_id = 20 limit 3;")
    o.append("insert into schule.lernender values (1, 'Kind 1', 5, 'gym_by', false), (2, 'Kind 2', 8, 'gym_by', false), (3, 'Test', 7, 'gym_by', true);")
    o.append("insert into schule.karte_stand select 3, 9, e->>'lernziel', 2, 5, 1, o < 4 from schule.einheit, jsonb_array_elements(inhalt->'etappen') with ordinality q(e, o) where id = 9 and o < 8;")
    o.append("insert into schule.karte_stand values (2, 20, 'verhaeltnis', 3, 9, 0, true);")
    o.append("insert into schule.lernziel_stand select 3, 9, e->>'lernziel', not (e->>'lernziel' in ('verhaeltnis_kuerzen', 'gleichwertig')), 'offen' from schule.einheit, jsonb_array_elements(inhalt->'etappen') e where id = 9;")
    o.append("insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 3, id, true, now() from schule.aufgabe where einheit_id = 9 and variante_gruppe = 'gleichwertig' limit 2;")
    o.append("insert into schule.route (lernender_id, block_id, position, art, status) values (1, 47, 1, 'normal', 'offen'), (2, 47, 1, 'normal', 'offen'), (3, 47, 1, 'normal', 'offen');")
    return '\n'.join(o)


if __name__ == '__main__':
    print(DDL); print(AW); print(FB_FUNKTIONEN); print(daten_sql())
