-- Nachbau (lokales PostgreSQL 16) für die Expeditions-Staffelung. Funktionstexte = ECHTE Texte (pg_get_functiondef der echten Datenbank, 13.12.2026, nur SELECT);
-- Tabellen: Spalten und Typen wie live, aber nur die für die Expeditionen nötigen (Stand: information_schema). KEINE Kinderdaten in dieser Datei.
drop schema if exists schule cascade; drop schema if exists api cascade;
create schema schule; create schema api;
set search_path = '';
create table schule.lernender (id bigint primary key, anzeigename text not null, klasse smallint, ist_test boolean not null default false, zeitzone text not null default 'Europe/Berlin', schulart text not null default 'gym_by');
create table schule.thema (id bigint primary key, teil_stamm bigint, fach text not null default 'Mathematik');
create table schule.einheit (id bigint primary key, thema_id bigint not null references schule.thema(id), version int not null default 1);
create table schule.karte_stand (lernender_id bigint not null references schule.lernender(id), einheit_id bigint not null references schule.einheit(id), lernziel text not null,
  sitzt boolean not null default false, sitzt_am timestamptz, primary key (lernender_id, einheit_id, lernziel));
create table schule.expedition (id bigint primary key, schluessel text not null, klasse jsonb not null default '{}', titel text not null default '', einleitung text not null default '', grafik jsonb,
  voraussetzungen jsonb not null, autor text, status text not null, version int not null default 2, angelegt_am timestamptz not null default now(), geaendert_am timestamptz not null default now());
create table schule.aufgabe (id bigint primary key, einheit_id bigint, thema_id bigint, variante_gruppe text, pool text not null default 'expedition', freigegeben boolean not null default true, expedition_id bigint, teil text, reihenfolge int not null default 0, loesungsweg text);
create table schule.versuch (id bigserial primary key, lernender_id bigint not null, aufgabe_id bigint not null, testsitzung_id bigint, richtig boolean not null default true, hilfe smallint not null default 0, anlauf smallint, am timestamptz not null default now());
create table schule.sterne (lernender_id bigint, grund text, bezug text, menge int);
create table schule.expedition_angebot (lernender_id bigint not null references schule.lernender(id), expedition_id bigint not null references schule.expedition(id), angeboten_am timestamptz not null, spaeter_am timestamptz, spaeter_bis date, primary key (lernender_id, expedition_id));
create table schule.lerntag (lernender_id bigint not null references schule.lernender(id) on delete cascade, fach text not null, datum date not null, zeitzone text not null, primary key (lernender_id, fach, datum));
create table schule.regel (schluessel text primary key, wert jsonb not null, hinweis text);
create table schule.regel_katalog (schluessel text primary key, gruppe text not null, untergruppe text, einstellbar text not null, stufe smallint, block text, typ text not null, json_typ text, min jsonb, max jsonb, schritt jsonb, standard jsonb, aus_wert jsonb, hat_aus boolean not null default false,
  risiko text not null, wirkung_ab text, bedingungen jsonb not null default '[]', info jsonb not null default '{}', schreibbar boolean not null default false, revision integer not null default 0, geaendert_am timestamptz);
create table schule.regel_protokoll (id bigserial primary key, am timestamptz not null default now(), wer_tn bigint, wer text not null, anfrage_id text, gruppe_nr bigint, schluessel text not null, art text not null, alt jsonb, neu jsonb, revision_vorher integer, revision_nachher integer, wirkt_ab text, bestaetigt boolean not null default false, im_katalog boolean not null, db_nutzer text not null);
create table schule.regel_schreibauftrag (id bigserial primary key, txid bigint not null, anfrage_id text not null, gruppe_nr bigint not null, schluessel text not null, alt jsonb, neu jsonb, wer_tn bigint, wer text not null, bestaetigt boolean not null default false, angelegt_am timestamptz not null default now(), verbraucht_am timestamptz);

CREATE OR REPLACE FUNCTION schule.kind_heute(p_l bigint)
 RETURNS date
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$ select (now() at time zone coalesce((select l.zeitzone from schule.lernender l where l.id = p_l), 'UTC'))::date $function$;
CREATE OR REPLACE FUNCTION schule.thema_familie(p_thema bigint)
 RETURNS bigint
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$ select coalesce((select coalesce(t.teil_stamm, t.id) from schule.thema t where t.id = p_thema), p_thema) $function$;
CREATE OR REPLACE FUNCTION schule.wd_regel(p text, p_std integer)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select case when jsonb_typeof(r.wert) = 'number' and (r.wert #>> '{}')::numeric = trunc((r.wert #>> '{}')::numeric)
                          then (r.wert #>> '{}')::numeric::int else (r.wert #>> '{}')::int end
                    from schule.regel r where r.schluessel = p), p_std);
$function$;
CREATE OR REPLACE FUNCTION schule.lern_datum(p_l bigint, p_zeit timestamp with time zone)
 RETURNS date
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select (p_zeit at time zone coalesce((select l.zeitzone from schule.lernender l where l.id = p_l), 'Europe/Berlin'))::date;
$function$;
CREATE OR REPLACE FUNCTION schule.lerntage_seit(p_lernender bigint, p_seit timestamp with time zone)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select count(*)::int from schule.lerntag l
  where l.lernender_id = p_lernender and l.fach = 'Mathematik'
    and (l.datum::timestamp at time zone l.zeitzone) > p_seit;
$function$;
CREATE OR REPLACE FUNCTION schule.lerntag_aus_versuch()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_tz text; v_fach text;
begin
  select l.zeitzone into v_tz from schule.lernender l where l.id = new.lernender_id;
  select t.fach into v_fach from schule.aufgabe a join schule.thema t on t.id = coalesce(a.thema_id, (select e.thema_id from schule.einheit e where e.id = a.einheit_id)) where a.id = new.aufgabe_id;
  v_tz := coalesce(v_tz, 'UTC');
  insert into schule.lerntag(lernender_id, fach, datum, zeitzone)
  values (new.lernender_id, coalesce(v_fach, 'Mathematik'), (new.am at time zone v_tz)::date, v_tz)
  on conflict do nothing;
  return new;
end $function$;
CREATE OR REPLACE FUNCTION schule.expedition_sichtbar(p_lernender bigint, x schule.expedition)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select x.status in ('geprueft', 'freigegeben') or (x.status = 'entwurf' and coalesce((select ist_test from schule.lernender where id = p_lernender), false));
$function$;
CREATE OR REPLACE FUNCTION schule.expedition_teil_erledigt(p_lernender bigint, p_aufgabe bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = p_aufgabe and v.testsitzung_id is null
                  and (v.richtig or coalesce(v.anlauf, 0) <> 1));
$function$;
CREATE OR REPLACE FUNCTION schule.expedition_fehlerfrei(p_l bigint, p_x bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select count(*) > 0 and bool_and(coalesce(
           (select v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1
              from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id and v.testsitzung_id is null order by v.am, v.id limit 1), false))
    from schule.aufgabe a where a.expedition_id = p_x and a.freigegeben;
$function$;
CREATE OR REPLACE FUNCTION schule.expedition_voraussetzungen_ok(p_lernender bigint, x schule.expedition)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select jsonb_array_length(x.voraussetzungen) > 0 and not exists (
    select 1 from jsonb_array_elements(x.voraussetzungen) v
     where not exists (select 1 from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.thema t on t.id = e.thema_id
                        where k.lernender_id = p_lernender and k.sitzt and k.lernziel = v->>'lernziel'
                          and coalesce(t.teil_stamm, t.id) = schule.thema_familie((v->>'thema_id')::bigint)));   -- RD-S 2: Familie statt Thema
$function$;
CREATE OR REPLACE FUNCTION schule.expedition_zustand(p_lernender bigint, x schule.expedition)
 RETURNS text
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with t as (select a.id, schule.expedition_teil_erledigt(p_lernender, a.id) erl,
                    exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id) ber
               from schule.aufgabe a where a.expedition_id = x.id and a.freigegeben)
  select case when (select count(*) from t) > 0 and (select bool_and(erl) from t) then 'geschafft'
              when (select bool_or(ber) from t) then 'begonnen'
              when schule.expedition_voraussetzungen_ok(p_lernender, x) then 'angeboten'
              else null end;
$function$;
CREATE OR REPLACE FUNCTION schule.expedition_angebot_json(p_l bigint, p_x bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select jsonb_build_object('angeboten_am', a.angeboten_am, 'spaeter_am', a.spaeter_am, 'spaeter_bis', a.spaeter_bis,
                            'ausgeblendet', coalesce(a.spaeter_bis >= schule.kind_heute(p_l), false))
    from (select 1) d left join schule.expedition_angebot a on a.lernender_id = p_l and a.expedition_id = p_x;
$function$;
CREATE OR REPLACE FUNCTION schule.expedition_angebot_pruefen(p_l bigint, p_thema bigint DEFAULT NULL::bigint)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_n int;
begin
  insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am)
  select p_l, x.id,
         coalesce((select max(k.sitzt_am) from jsonb_array_elements(x.voraussetzungen) v
                     join schule.thema t on coalesce(t.teil_stamm, t.id) = schule.thema_familie((v->>'thema_id')::bigint)   -- RD-S 2: Familie wie expedition_voraussetzungen_ok
                     join schule.einheit e on e.thema_id = t.id
                     join schule.karte_stand k on k.einheit_id = e.id and k.lernender_id = p_l and k.lernziel = v->>'lernziel' and k.sitzt), now())
    from schule.expedition x
   where schule.expedition_sichtbar(p_l, x) and schule.expedition_voraussetzungen_ok(p_l, x)
     and (p_thema is null or exists (select 1 from jsonb_array_elements(x.voraussetzungen) v
                                      where schule.thema_familie((v->>'thema_id')::bigint) = schule.thema_familie(p_thema)))   -- RD-S 2: Familie
     and coalesce(schule.expedition_zustand(p_l, x), '') <> 'geschafft'
  on conflict (lernender_id, expedition_id) do nothing;
  get diagnostics v_n = row_count;
  return v_n;
end $function$;
CREATE OR REPLACE FUNCTION schule.expedition_angebot_ausloesen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if new.sitzt and (tg_op = 'INSERT' or old.sitzt is distinct from true) then
    perform schule.expedition_angebot_pruefen(new.lernender_id, (select e.thema_id from schule.einheit e where e.id = new.einheit_id));
  end if;
  return null;
end $function$;
CREATE OR REPLACE FUNCTION schule.expedition_stand(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with x as (select x.id, schule.expedition_zustand(p_l, x) zustand, schule.expedition_angebot_json(p_l, x.id) an
               from schule.expedition x
              where schule.expedition_sichtbar(p_l, x) and exists (select 1 from schule.aufgabe a where a.expedition_id = x.id and a.freigegeben))
  select jsonb_build_object(
    'stationen_gesamt', (select count(*) from x),
    'stationen_geschafft', (select count(*) from x where zustand = 'geschafft'),
    'angeboten', (select count(*) from x where zustand in ('angeboten', 'begonnen')),
    'vorn', (select count(*) from x where zustand in ('angeboten', 'begonnen') and not (an->>'ausgeblendet')::boolean),
    'oben_id', (select id from x where zustand in ('angeboten', 'begonnen') and not (an->>'ausgeblendet')::boolean
                 order by case zustand when 'begonnen' then 1 else 2 end, an->>'angeboten_am' nulls last, id limit 1),
    'heute', schule.kind_heute(p_l),
    'angebote', (select coalesce(jsonb_agg(jsonb_build_object('expedition_id', id, 'zustand', zustand) || an order by id), '[]') from x where an->>'angeboten_am' is not null));
$function$;
-- Hilfsfunktionen, die expeditionen_kind braucht: im Nachbau nur Platzhalter (echte Texte nicht nötig; geprüft wird Zustand/Reihenfolge, nicht die Aufgabenanzeige)
create function schule.aufgabe_anzeige(a schule.aufgabe, b boolean) returns jsonb language sql stable set search_path to '' as $f$ select jsonb_build_object('id', a.id) $f$;
create function schule.loesung_sicht(a schule.aufgabe) returns jsonb language sql stable set search_path to '' as $f$ select '{}'::jsonb $f$;
CREATE OR REPLACE FUNCTION schule.expeditionen_kind(p_lernender bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'schluessel', x.schluessel, 'titel', x.titel, 'klasse', x.klasse, 'einleitung', x.einleitung, 'grafik', x.grafik,
      'zustand', z.zustand, 'status', x.status,
      'teile', (select coalesce(jsonb_agg(schule.aufgabe_anzeige(a, true) || jsonb_build_object('k', a.teil, 'erledigt', te.erl,
                   'richtig_erst', exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1))
                   || case when te.erl then jsonb_build_object('loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg) else '{}'::jsonb end order by a.reihenfolge, a.id), '[]'::jsonb)
                from schule.aufgabe a cross join lateral (select schule.expedition_teil_erledigt(p_lernender, a.id) erl) te
               where a.expedition_id = x.id and a.freigegeben),
      'teile_gesamt', (select count(*) from schule.aufgabe a where a.expedition_id = x.id and a.freigegeben),
      'teile_selbst', (select count(*) from schule.aufgabe a where a.expedition_id = x.id and a.freigegeben
                        and exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.testsitzung_id is null and v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1)),
      'teile_erledigt', (select count(*) from schule.aufgabe a where a.expedition_id = x.id and a.freigegeben and schule.expedition_teil_erledigt(p_lernender, a.id)))
      || an.j   -- EX-S: angeboten_am, spaeter_am, spaeter_bis, ausgeblendet
      || jsonb_build_object('sterne', (select s.menge from schule.sterne s where s.lernender_id = p_lernender and s.grund = 'expedition' and s.bezug = 'expedition:' || x.id),
                            'fehlerfrei', z.zustand = 'geschafft' and schule.expedition_fehlerfrei(p_lernender, x.id),
                            'sterne_geschafft', schule.wd_regel('sterne_expedition_geschafft', 150), 'sterne_fehlerfrei', schule.wd_regel('sterne_expedition_fehlerfrei', 200))
      order by case when z.zustand = 'begonnen' then 1 when z.zustand = 'angeboten' and not (an.j->>'ausgeblendet')::boolean then 2 when z.zustand = 'angeboten' then 3 else 4 end,
               an.j->>'angeboten_am' nulls last, x.id), '[]'::jsonb)
    from schule.expedition x cross join lateral (select schule.expedition_zustand(p_lernender, x) zustand) z
         cross join lateral (select schule.expedition_angebot_json(p_lernender, x.id) j) an
   where schule.expedition_sichtbar(p_lernender, x) and z.zustand is not null;
$function$;
CREATE OR REPLACE FUNCTION schule.einst_lesen()
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- EINST-S1: Einstellungsseite lesen. Katalog (einstellbar ja und gesperrt sichtbar; später, innere und technische Regeln nur als Zahl), geltende Werte,
-- Revision (dauerhaft, vom Trigger auf schule.regel geführt) und „geändert am“ je Regel, Stufen-Freigabe, Verlauf (neueste zuerst, höchstens 50).
begin
  return jsonb_build_object('ok', true, 'stand', 'einst-s1',
    'freigegeben_stufen', coalesce((select jsonb_agg(distinct k.stufe order by k.stufe) from schule.regel_katalog k where k.schreibbar), '[]'::jsonb),
    'gruppen', '{"besprechen": "Besprechen", "ueben": "Üben und Landung", "wiederholung": "Wiederholung", "tests": "Tests", "sterne": "Sterne", "advent": "Advent"}'::jsonb, 'stufen', '{"1": "Anzeigegrenzen des Cockpits und alle Sterne-Tarife", "2": "Üben und Landung, Wiederholung, Tests (drei Werte)", "3": "Nachprüfung (erst nach Speichern von Kriterien und Frist je Besprechung) und Advent mit Saisonregeln"}'::jsonb,
    'regeln', coalesce((select jsonb_agg(jsonb_build_object('schluessel', k.schluessel, 'gruppe', k.gruppe, 'untergruppe', k.untergruppe, 'einstellbar', k.einstellbar,
                 'stufe', k.stufe, 'block', k.block, 'typ', k.typ, 'json_typ', k.json_typ, 'min', k.min, 'max', k.max, 'schritt', k.schritt, 'standard', k.standard,
                 'aus_wert', case when k.hat_aus then k.aus_wert end, 'hat_aus', k.hat_aus, 'risiko', k.risiko, 'wirkung_ab', k.wirkung_ab,
                 'abhaengigkeit', k.bedingungen, 'schreibbar', k.schreibbar,
                 'wert', r.wert, 'wert_vorhanden', r.schluessel is not null, 'revision', k.revision, 'geaendert_am', k.geaendert_am) || k.info
               order by k.gruppe, k.stufe nulls last, k.schluessel)
             from schule.regel_katalog k left join schule.regel r on r.schluessel = k.schluessel
            where k.einstellbar in ('ja', 'nein-gesperrt')), '[]'::jsonb),
    'weitere', (select jsonb_object_agg(x.einstellbar, x.n) from (select k.einstellbar, count(*) n from schule.regel_katalog k
                  where k.einstellbar not in ('ja', 'nein-gesperrt') group by 1) x),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('am', p.am, 'wer', p.wer, 'anfrage_id', p.anfrage_id, 'gruppe_nr', p.gruppe_nr, 'schluessel', p.schluessel,
                 'art', p.art, 'alt', p.alt->'w', 'alt_vorhanden', p.alt is not null, 'neu', p.neu->'w', 'neu_vorhanden', p.neu is not null,
                 'revision_vorher', p.revision_vorher, 'revision', p.revision_nachher, 'wirkt_ab', p.wirkt_ab, 'bestaetigt', p.bestaetigt) order by p.am desc, p.id desc)
             from (select * from schule.regel_protokoll p where p.im_katalog order by p.am desc, p.id desc limit 50) p), '[]'::jsonb));
end $function$;
CREATE OR REPLACE FUNCTION schule.einst_wert_fehler(k schule.regel_katalog, w jsonb)
 RETURNS text
 LANGUAGE plpgsql
 IMMUTABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- EINST-S1: Typ und Bereich eines Werts nach dem Katalog. Ergebnis: null = gültig, sonst Fehlercode. Genau: Zahl = JSON-Zahl, ganzzahlig, im Schritt ab min;
-- Schalter mit json_typ boolean = JSON-Boolean; JSON-null nur, wo der Katalog null als „aus“ führt; Datum = 'JJJJ-MM-TT' im Fenster.
declare n numeric; d date;
begin
  if w is null then return 'EINST_WERT_FEHLT'; end if;
  -- EINST-WDH: Ganzzahl-Typen nur in kanonischer Darstellung (12 statt 12.0, 1.00 …): schule.wd_regel/sterne_regel wandeln den Text der JSON-Zahl in int um;
  -- gilt vor dem „aus“-Vergleich (jsonb: 0.0 = 0).
  if jsonb_typeof(w) = 'number' and (k.typ in ('zahl', 'zahl_oder_aus', 'schalter3') or (k.typ = 'schalter' and coalesce(k.json_typ, 'zahl') = 'zahl'))
     and ((w #>> '{}') collate "C") !~ '^-?[0-9]+$' then return 'EINST_GANZZAHL'; end if;
  if k.hat_aus and w = k.aus_wert then return null; end if;                          -- „aus“ (null oder 0) ausdrücklich erlaubt
  if jsonb_typeof(w) = 'null' then return 'EINST_NULL_NICHT_ERLAUBT'; end if;
  if k.typ in ('zahl', 'zahl_oder_aus', 'schalter3') or (k.typ = 'schalter' and coalesce(k.json_typ, 'zahl') = 'zahl') then
    if jsonb_typeof(w) <> 'number' then return 'EINST_TYP'; end if;
    n := (w #>> '{}')::numeric;
    if n <> trunc(n) then return 'EINST_GANZZAHL'; end if;
    if (k.min is not null and jsonb_typeof(k.min) = 'number' and n < (k.min #>> '{}')::numeric)
       or (k.max is not null and jsonb_typeof(k.max) = 'number' and n > (k.max #>> '{}')::numeric) then return 'EINST_BEREICH'; end if;
    if k.schritt is not null and jsonb_typeof(k.schritt) = 'number' and (k.schritt #>> '{}')::numeric > 0
       and mod(n - coalesce((k.min #>> '{}')::numeric, 0), (k.schritt #>> '{}')::numeric) <> 0 then return 'EINST_SCHRITT'; end if;
    return null;
  elsif k.typ = 'schalter' and k.json_typ = 'boolean' then
    return case when jsonb_typeof(w) = 'boolean' then null else 'EINST_TYP' end;
  elsif k.typ = 'datum' then
    if jsonb_typeof(w) <> 'string' or (w #>> '{}') !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' then return 'EINST_TYP'; end if;
    begin d := (w #>> '{}')::date; exception when others then return 'EINST_TYP'; end;
    if d::text <> (w #>> '{}') then return 'EINST_TYP'; end if;
    if (k.min is not null and d < (k.min #>> '{}')::date) or (k.max is not null and d > (k.max #>> '{}')::date) then return 'EINST_BEREICH'; end if;
    return null;
  end if;
  return 'EINST_TYP_NICHT_UNTERSTUETZT';
end $function$;
CREATE OR REPLACE FUNCTION schule.einst_regel_geaendert()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
-- EINST-S1 (Gegenprüfung 1409): EINZIGER Weg zu Revision und Historie. AFTER INSERT/UPDATE/DELETE je Zeile auf schule.regel – jede tatsächliche
-- Wertänderung, gleich von wem (Seite, Paket, Hand), erhöht die Revision im Katalog um 1 und schreibt eine Protokollzeile. Die Revision sinkt nie.
-- Wer (Gegenprüfung 1413): „seite“ NUR, wenn in schule.regel_schreibauftrag – die NUR schule.einst_setzen beschreibt (keine Rechte für andere) – eine
-- unverbrauchte Zeile genau dieser Transaktion (txid_current), dieses Schlüssels und genau dieser Änderung (alt -> neu) liegt; Akteur, Anfrage und Bestätigung
-- kommen ausschließlich aus dieser Zeile, die dabei verbraucht wird. Sonst „aussen“ mit dem Datenbank-Nutzer (session_user). Keine Sitzungseinstellung,
-- nichts wird geparst: eine gewöhnliche Regeländerung kann hier nicht an fremden Angaben scheitern. Schlüssel außerhalb des Katalogs: nur Protokoll (ohne
-- Revision), nie ein Fehler – ein Paket, das eine neue Regel anlegt, scheitert nicht an der Einstellungsseite. Schreibt nur Katalog und Protokoll,
-- nie schule.regel: keine Rekursion. Leser von schule.regel bremst er nicht (feuert nur beim Schreiben).
declare v_s text := coalesce(new.schluessel, old.schluessel); v_alt jsonb; v_neu jsonb; v_rev int; v_a schule.regel_schreibauftrag; v_seite boolean;
begin
  if tg_op = 'UPDATE' and old.schluessel is distinct from new.schluessel then
    raise exception 'EINST-S1: schule.regel.schluessel nicht umbenennen (Revision und Historie hängen daran) – neue Zeile anlegen' using errcode = 'P0001'; end if;
  v_alt := case when tg_op in ('UPDATE', 'DELETE') then jsonb_build_object('w', old.wert) end;
  v_neu := case when tg_op in ('INSERT', 'UPDATE') then jsonb_build_object('w', new.wert) end;
  if v_alt is not distinct from v_neu then return null; end if;   -- gleicher Wert: keine Änderung
  update schule.regel_katalog k set revision = k.revision + 1, geaendert_am = now() where k.schluessel = v_s returning k.revision into v_rev;
  select * into v_a from schule.regel_schreibauftrag a
   where a.txid = txid_current() and a.schluessel = v_s and a.verbraucht_am is null and a.alt is not distinct from v_alt and a.neu is not distinct from v_neu
   order by a.id limit 1 for update;
  v_seite := v_a.id is not null;
  if v_seite then update schule.regel_schreibauftrag set verbraucht_am = clock_timestamp() where id = v_a.id; end if;
  insert into schule.regel_protokoll (wer_tn, wer, anfrage_id, gruppe_nr, schluessel, art, alt, neu, revision_vorher, revision_nachher, wirkt_ab, bestaetigt,
                                      im_katalog, db_nutzer)
  values (case when v_seite then v_a.wer_tn end, case when v_seite then v_a.wer else 'aussen:' || session_user end,
          case when v_seite then v_a.anfrage_id end, case when v_seite then v_a.gruppe_nr end, v_s, case when v_seite then 'seite' else 'aussen' end,
          v_alt, v_neu, v_rev - 1, v_rev, (select k.wirkung_ab from schule.regel_katalog k where k.schluessel = v_s),
          v_seite and v_a.bestaetigt and (select k.risiko from schule.regel_katalog k where k.schluessel = v_s) = 'hoch',
          v_rev is not null, session_user);
  return null;
end $function$;
create trigger regel_einst_revision after insert or delete or update on schule.regel for each row execute function schule.einst_regel_geaendert();
create trigger karte_expedition_angebot after insert or update of sitzt on schule.karte_stand for each row execute function schule.expedition_angebot_ausloesen();
create trigger versuch_lerntag after insert on schule.versuch for each row execute function schule.lerntag_aus_versuch();
revoke all on function schule.expedition_angebot_ausloesen(), schule.expedition_angebot_pruefen(bigint, bigint), schule.expedition_stand(bigint) from public;
CREATE OR REPLACE FUNCTION schule.expedition_spaeter(p_l bigint, p_x bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_h date := schule.kind_heute(p_l);
begin
  update schule.expedition_angebot set spaeter_am = now(), spaeter_bis = v_h where lernender_id = p_l and expedition_id = p_x;
  if not found then raise exception 'Expedition ist nicht angeboten' using errcode = 'P0001'; end if;
  return jsonb_build_object('expedition_id', p_x, 'spaeter_bis', v_h);
end $function$;
