-- EINST-S1 – Server der Einstellungsseite des Lehrers, Stufe 1 (Gegenprüfung 1403) (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/einst_s1_einspielen.py aus inhalte/plan/einstellungen-katalog.json – nicht von Hand ändern. Test: tools/tests/einst_s1_test.py.
-- Schnittstelle: inhalte/plan/einst-s1-schnittstelle.md.
-- Neu: Tabellen schule.regel_katalog, schule.regel_protokoll, schule.regel_anfrage (RLS an, keine Rechte für Clients); Funktionen (md5 prosrc):
--   schule.einst_berechtigt(text)  0e88595d0336305a8429e4b7c84dbfd5
--   schule.einst_wert_fehler(schule.regel_katalog, jsonb)  4cedba60620ab4cd457ff20983148d95
--   schule.einst_revision(schule.regel_katalog, jsonb)  597aca1634ccf117d67db278f3af5d7a
--   schule.einst_lesen()  86a9d53e08309566910e47ff728c3084
--   schule.einst_setzen(bigint, text, jsonb)  5a7a780922964dde695b7598cee0c1cc
--   api.schule_einstellungen_lesen(text, jsonb)  c9e3ebd4024e185a33644f2a46e32aa0
--   api.schule_einstellungen_setzen(text, jsonb)  eeac2ad25bbfc1a84cf1955d135e498a
-- Katalog: 64 Schlüssel (Prüfsumme 324877cfac7b887dfba1050729462064), schreibbar NUR Stufe 1 = 15 Schlüssel: cockpit_fehler, cockpit_lerntage, sterne_uebung_richtig, sterne_uebung_mit_hilfe, sterne_wdh_richtig, sterne_test_richtig, sterne_bonus_richtig, sterne_landung_ohne_fehler, sterne_landung_wenig_fehler, sterne_landung_sonst, sterne_etappe_abgelegt, sterne_flug_abgelegt, sterne_ort_geschafft, sterne_expedition_geschafft, sterne_expedition_fehlerfrei.
-- Unverändert: schule.regel (Spalten, Werte), schule.wd_regel und alle Leser, Rechte-Funktionen (gebunden: schule.ist_lern(text), schule.lern_ich(text), schule.wer_tn(text), schule.ist_leiter(text), schule.sieht(text, bigint), schule.ww_von(text)).
-- Weiche: alles alt -> anlegen; alles neu (auch Katalog-Prüfsumme) -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
-- Kein DROP, kein DELETE, kein Trigger.
do $e1s$
declare
  fehler text[] := '{}'; z text[] := '{}'; d text; n_alt int; n_neu int; v_kurz text; r record; v_x jsonb; v_y jsonb; v_nicht text[] := '{}';
  v_vor jsonb; v_kv jsonb; n int := 0; v_rev int; v_w jsonb; v_neu jsonb; v_id text; v_ok int := 0;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  -- Voraussetzungen
  if to_regclass('schule.regel') is null or to_regclass('schule.lernender') is null then
    raise exception 'EINST-S1 ABBRUCH – nichts geändert: schule.regel oder schule.lernender fehlt'; end if;
  if (select string_agg(c.column_name || ':' || c.data_type, ',' order by c.column_name) from information_schema.columns c
       where c.table_schema = 'schule' and c.table_name = 'regel' and c.column_name in ('schluessel', 'wert')) is distinct from 'schluessel:text,wert:jsonb' then
    fehler := fehler || text 'schule.regel hat nicht die Spalten schluessel text, wert jsonb'; end if;
  if exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'regel'
              and c.column_name not in ('schluessel', 'wert', 'hinweis') and c.is_nullable = 'NO' and c.column_default is null) then
    fehler := fehler || text 'schule.regel hat weitere Pflichtspalten ohne Standard'; end if;
  if not exists (select 1 from pg_constraint x where x.conrelid = 'schule.regel'::regclass and x.contype in ('p', 'u')
                  and x.conkey = array[(select a.attnum from pg_attribute a where a.attrelid = 'schule.regel'::regclass and a.attname = 'schluessel')]) then
    fehler := fehler || text 'schule.regel: schluessel ist nicht eindeutig'; end if;
  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ist_lern(text)'));
  if d is distinct from '6ae7797d89a581d2707b6e7c5311de86' then fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet 6ae7797d89a581d2707b6e7c5311de86)', 'schule.ist_lern(text)', coalesce(d, 'fehlt')); end if;
  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.lern_ich(text)'));
  if d is distinct from '87caa4fa1f41b887f077fd2a61ff011b' then fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet 87caa4fa1f41b887f077fd2a61ff011b)', 'schule.lern_ich(text)', coalesce(d, 'fehlt')); end if;
  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.wer_tn(text)'));
  if d is distinct from 'b2aeaeba4d4b9fd46a3d11482605aff7' then fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet b2aeaeba4d4b9fd46a3d11482605aff7)', 'schule.wer_tn(text)', coalesce(d, 'fehlt')); end if;
  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ist_leiter(text)'));
  if d is distinct from 'c04de507967a31863dc93d44238a7a79' then fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet c04de507967a31863dc93d44238a7a79)', 'schule.ist_leiter(text)', coalesce(d, 'fehlt')); end if;
  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.sieht(text, bigint)'));
  if d is distinct from '1482384a60fdc66c83589429ae34a84c' then fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet 1482384a60fdc66c83589429ae34a84c)', 'schule.sieht(text, bigint)', coalesce(d, 'fehlt')); end if;
  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ww_von(text)'));
  if d is distinct from '5e4819cf62673ba640dd42499206f238' then fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet 5e4819cf62673ba640dd42499206f238)', 'schule.ww_von(text)', coalesce(d, 'fehlt')); end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Zustand
  z := z || case when to_regclass('schule.regel_katalog') is null then 'alt'
                 when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                        where c.table_schema = 'schule' and c.table_name = 'regel_katalog') = 'schluessel:text:NO,gruppe:text:NO,untergruppe:text:YES,einstellbar:text:NO,stufe:smallint:YES,block:text:YES,typ:text:NO,json_typ:text:YES,min:jsonb:YES,max:jsonb:YES,schritt:jsonb:YES,standard:jsonb:YES,aus_wert:jsonb:YES,hat_aus:boolean:NO,risiko:text:NO,wirkung_ab:text:YES,bedingungen:jsonb:NO,info:jsonb:NO,schreibbar:boolean:NO,stand_md5:text:NO,revision:integer:NO,revision_wert:jsonb:YES,geaendert_am:timestamp with time zone:YES' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.regel_katalog vorhanden, aber anders gebaut'; end if;
  z := z || case when to_regclass('schule.regel_protokoll') is null then 'alt'
                 when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                        where c.table_schema = 'schule' and c.table_name = 'regel_protokoll') = 'id:bigint:NO,am:timestamp with time zone:NO,wer_tn:bigint:YES,wer:text:NO,anfrage_id:text:NO,gruppe_nr:bigint:NO,schluessel:text:NO,art:text:NO,alt:jsonb:YES,neu:jsonb:YES,revision_vorher:integer:NO,revision_nachher:integer:NO,wirkt_ab:text:YES,bestaetigt:boolean:NO' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.regel_protokoll vorhanden, aber anders gebaut'; end if;
  z := z || case when to_regclass('schule.regel_anfrage') is null then 'alt'
                 when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                        where c.table_schema = 'schule' and c.table_name = 'regel_anfrage') = 'nr:bigint:NO,anfrage_id:text:NO,daten_md5:text:NO,antwort:jsonb:NO,am:timestamp with time zone:NO' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.regel_anfrage vorhanden, aber anders gebaut'; end if;
  z := z || case when to_regprocedure('schule.einst_berechtigt(text)') is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_berechtigt(text)')) = '0e88595d0336305a8429e4b7c84dbfd5' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.einst_berechtigt(text) vorhanden, aber nicht im geprüften Stand'; end if;
  z := z || case when to_regprocedure('schule.einst_wert_fehler(schule.regel_katalog, jsonb)') is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_wert_fehler(schule.regel_katalog, jsonb)')) = '4cedba60620ab4cd457ff20983148d95' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.einst_wert_fehler(schule.regel_katalog, jsonb) vorhanden, aber nicht im geprüften Stand'; end if;
  z := z || case when to_regprocedure('schule.einst_revision(schule.regel_katalog, jsonb)') is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_revision(schule.regel_katalog, jsonb)')) = '597aca1634ccf117d67db278f3af5d7a' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.einst_revision(schule.regel_katalog, jsonb) vorhanden, aber nicht im geprüften Stand'; end if;
  z := z || case when to_regprocedure('schule.einst_lesen()') is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()')) = '86a9d53e08309566910e47ff728c3084' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.einst_lesen() vorhanden, aber nicht im geprüften Stand'; end if;
  z := z || case when to_regprocedure('schule.einst_setzen(bigint, text, jsonb)') is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_setzen(bigint, text, jsonb)')) = '5a7a780922964dde695b7598cee0c1cc' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.einst_setzen(bigint, text, jsonb) vorhanden, aber nicht im geprüften Stand'; end if;
  z := z || case when to_regprocedure('api.schule_einstellungen_lesen(text, jsonb)') is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('api.schule_einstellungen_lesen(text, jsonb)')) = 'c9e3ebd4024e185a33644f2a46e32aa0' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'api.schule_einstellungen_lesen(text, jsonb) vorhanden, aber nicht im geprüften Stand'; end if;
  z := z || case when to_regprocedure('api.schule_einstellungen_setzen(text, jsonb)') is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('api.schule_einstellungen_setzen(text, jsonb)')) = 'eeac2ad25bbfc1a84cf1955d135e498a' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'api.schule_einstellungen_setzen(text, jsonb) vorhanden, aber nicht im geprüften Stand'; end if;
  if z[1] = 'neu' then   -- Tabelle nur ansprechen, wenn es sie gibt (sonst scheitert schon das Planen der Abfrage)
    execute 'select md5(string_agg(k.schluessel || '':'' || k.stand_md5, '''' order by k.schluessel)) from schule.regel_katalog k' into d;
    if d is distinct from '324877cfac7b887dfba1050729462064' then z[1] := 'sonst'; fehler := fehler || text 'schule.regel_katalog hat einen anderen Katalog-Stand'; end if;
  end if;
  n_alt := (select count(*) from unnest(z) x where x = 'alt'); n_neu := (select count(*) from unnest(z) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  v_vor := (select jsonb_object_agg(rg.schluessel, rg.wert) from schule.regel rg);
  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    execute $e1x$create table schule.regel_katalog (
  schluessel text primary key,       -- = schule.regel.schluessel (ohne Fremdschlüssel: schule.regel bleibt unverändert)
  gruppe text not null, untergruppe text,
  einstellbar text not null check (einstellbar in ('ja', 'spaeter', 'nein-gesperrt', 'nein-innere-Regel', 'nein-technisch')),
  stufe smallint, block text, typ text not null, json_typ text,
  min jsonb, max jsonb, schritt jsonb, standard jsonb, aus_wert jsonb, hat_aus boolean not null default false,
  risiko text not null check (risiko in ('niedrig', 'mittel', 'hoch')), wirkung_ab text,
  bedingungen jsonb not null default '[]',   -- Abhängigkeiten in prüfbarer Form (hart = Server prüft am Zielzustand, weich = nur Hinweis)
  info jsonb not null default '{}',          -- Titel, Erklärung, Einheit, Hinweise: dieselben Texte wie im Katalog-JSON
  schreibbar boolean not null default false, -- Schreibfreigabe (Stufe 1: genau 15 Schlüssel); spätere Stufen schaltet ein eigenes Paket frei
  stand_md5 text not null,                   -- Prüfsumme des Katalogeintrags (Erzeuger), für die Weiche
  revision integer not null default 0,       -- Revision je Regel: steigt bei jeder Änderung über die Seite und bei erkannter Änderung von außen
  revision_wert jsonb,                       -- Stand von schule.regel zu dieser Revision ({"w": wert}; null = keine Zeile)
  geaendert_am timestamptz)$e1x$;
    execute 'alter table schule.regel_katalog enable row level security';
    execute 'revoke all on table schule.regel_katalog from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.regel_katalog from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.regel_katalog from authenticated'; end if;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute 'revoke all on table schule.regel_katalog from council_mcp'; end if;
    execute $e1x$comment on table schule.regel_katalog is 'EINST-S1: Katalog der Serverregeln für die Einstellungsseite (aus inhalte/plan/einstellungen-katalog.json) mit Revision je Regel'$e1x$;
    execute $e1x$create table schule.regel_protokoll (
  id bigint generated always as identity primary key,
  am timestamptz not null default now(),     -- Serverzeit (Beginn der Transaktion: alle Zeilen einer Anfrage gleich)
  wer_tn bigint,                             -- Kennung (schule.wer_tn: Lern-Login negativ, Council-Teilnehmer positiv); kein Zugangsschlüssel
  wer text not null,                         -- Rolle und Anzeigename (schule.ww_von)
  anfrage_id text not null, gruppe_nr bigint not null,   -- gruppe_nr = Nummer der Anfrage (schule.regel_anfrage.nr): alle Zeilen eines Aufrufs
  schluessel text not null, art text not null check (art in ('seite', 'aussen')),   -- aussen = Änderung außerhalb der Seite erkannt (z. B. ein Paket)
  alt jsonb, neu jsonb,                      -- {"w": wert}; null = keine Zeile in schule.regel
  revision_vorher integer not null, revision_nachher integer not null,
  wirkt_ab text, bestaetigt boolean not null default false,
  unique (schluessel, anfrage_id, art))$e1x$;
    execute $e1x$create index regel_protokoll_am on schule.regel_protokoll (am desc, id desc)$e1x$;
    execute 'alter table schule.regel_protokoll enable row level security';
    execute 'revoke all on table schule.regel_protokoll from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.regel_protokoll from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.regel_protokoll from authenticated'; end if;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute 'revoke all on table schule.regel_protokoll from council_mcp'; end if;
    execute $e1x$comment on table schule.regel_protokoll is 'EINST-S1: Protokoll jeder Änderung einer Serverregel über die Einstellungsseite (nichts wird gelöscht)'$e1x$;
    execute $e1x$create table schule.regel_anfrage (
  nr bigint generated always as identity primary key,
  anfrage_id text not null unique,
  daten_md5 text not null,                   -- normalisierte Nutzlast + Kennung: gleiche ID mit anderem Inhalt wird abgelehnt
  antwort jsonb not null,
  am timestamptz not null default now())$e1x$;
    execute 'alter table schule.regel_anfrage enable row level security';
    execute 'revoke all on table schule.regel_anfrage from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.regel_anfrage from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.regel_anfrage from authenticated'; end if;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute 'revoke all on table schule.regel_anfrage from council_mcp'; end if;
    execute $e1x$comment on table schule.regel_anfrage is 'EINST-S1: erfolgreiche Anfragen der Einstellungsseite (Wiederholung mit gleicher anfrage_id liefert die ursprüngliche Antwort)'$e1x$;
    execute $e1x$create or replace function schule.einst_berechtigt(p_schluessel text)
 returns boolean language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- EINST-S1: Darf dieser Zugang die Einstellungsseite lesen und ändern? Die Werte gelten für ALLE Kinder, daher (engste saubere Regel):
--   Lern-Sitzung: Rolle eltern oder lehrer UND an kein einzelnes Kind gebunden (lern_login.lernender_id leer);
--   App-Sitzung (Council-Zugang): ausdrücklich das Recht „leiten“ (schule.ist_leiter) – „kein Lernzugang“ allein genügt nicht;
--   und in beiden Fällen sichtbar für JEDES aktive Kind (schule.sieht).
declare v_ok boolean;
begin
  if p_schluessel is null or p_schluessel = '' then return false; end if;
  if schule.ist_lern(p_schluessel) then
    v_ok := exists (select 1 from schule.lern_ich(p_schluessel) i where i.rolle in ('eltern', 'lehrer') and i.lernender_id is null);
  else
    v_ok := schule.ist_leiter(p_schluessel);
  end if;
  return coalesce(v_ok, false) and not exists (select 1 from schule.lernender l where l.aktiv and not schule.sieht(p_schluessel, l.id));
end $function$
$e1x$;
    execute $e1x$revoke all on function schule.einst_berechtigt(text) from public$e1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $e1x$revoke all on function schule.einst_berechtigt(text) from anon$e1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $e1x$revoke all on function schule.einst_berechtigt(text) from authenticated$e1x$; end if;
    execute $e1x$comment on function schule.einst_berechtigt(text) is 'EINST-S1: Berechtigung für die Einstellungsseite (Leiter, zuständig für alle aktiven Kinder) – nur lesen'$e1x$;
    execute $e1x$create or replace function schule.einst_wert_fehler(k schule.regel_katalog, w jsonb)
 returns text language plpgsql immutable set search_path to '' set jit to 'off'
as $function$
-- EINST-S1: Typ und Bereich eines Werts nach dem Katalog. Ergebnis: null = gültig, sonst Fehlercode. Genau: Zahl = JSON-Zahl, ganzzahlig, im Schritt ab min;
-- Schalter mit json_typ boolean = JSON-Boolean; JSON-null nur, wo der Katalog null als „aus“ führt; Datum = 'JJJJ-MM-TT' im Fenster.
declare n numeric; d date;
begin
  if w is null then return 'EINST_WERT_FEHLT'; end if;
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
end $function$
$e1x$;
    execute $e1x$revoke all on function schule.einst_wert_fehler(schule.regel_katalog, jsonb) from public$e1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $e1x$revoke all on function schule.einst_wert_fehler(schule.regel_katalog, jsonb) from anon$e1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $e1x$revoke all on function schule.einst_wert_fehler(schule.regel_katalog, jsonb) from authenticated$e1x$; end if;
    execute $e1x$comment on function schule.einst_wert_fehler(schule.regel_katalog, jsonb) is 'EINST-S1: Typ- und Bereichsprüfung eines Werts nach dem Katalog (null = gültig, sonst Fehlercode)'$e1x$;
    execute $e1x$create or replace function schule.einst_revision(k schule.regel_katalog, p_stand jsonb)
 returns integer language sql immutable set search_path to '' set jit to 'off'
as $function$
  -- EINST-S1: gültige Revision einer Regel. p_stand = {"w": wert} der Zeile in schule.regel (null = keine Zeile). Weicht der Stand von dem zur letzten Revision
  -- ab, wurde die Regel außerhalb der Seite geändert (z. B. von einem Paket): dann zählt das als eine weitere Revision (setzen schreibt sie fest).
  -- Grenze: eine Änderung von außen, die vor dem nächsten Lesen/Setzen wieder auf den alten Wert zurückgeht, bleibt unsichtbar (dann hat sich nichts geändert).
  select k.revision + case when p_stand is distinct from k.revision_wert then 1 else 0 end;
$function$
$e1x$;
    execute $e1x$revoke all on function schule.einst_revision(schule.regel_katalog, jsonb) from public$e1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $e1x$revoke all on function schule.einst_revision(schule.regel_katalog, jsonb) from anon$e1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $e1x$revoke all on function schule.einst_revision(schule.regel_katalog, jsonb) from authenticated$e1x$; end if;
    execute $e1x$comment on function schule.einst_revision(schule.regel_katalog, jsonb) is 'EINST-S1: gültige Revision einer Regel (Änderung von außen zählt als Revision) – nur lesen'$e1x$;
    execute $e1x$create or replace function schule.einst_lesen()
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- EINST-S1: Einstellungsseite lesen. Katalog (einstellbar ja und gesperrt sichtbar; später, innere und technische Regeln nur als Zahl), geltende Werte,
-- Revision und „geändert am“ je Regel, Stufen-Freigabe, Verlauf (neueste zuerst, höchstens 50).
begin
  return jsonb_build_object('ok', true, 'stand', 'einst-s1',
    'freigegeben_stufen', coalesce((select jsonb_agg(distinct k.stufe order by k.stufe) from schule.regel_katalog k where k.schreibbar), '[]'::jsonb),
    'gruppen', '{"besprechen": "Besprechen", "ueben": "Üben und Landung", "wiederholung": "Wiederholung", "tests": "Tests", "sterne": "Sterne", "advent": "Advent"}'::jsonb, 'stufen', '{"1": "Anzeigegrenzen des Cockpits und alle Sterne-Tarife", "2": "Üben und Landung, Wiederholung, Tests (drei Werte)", "3": "Nachprüfung (erst nach Speichern von Kriterien und Frist je Besprechung) und Advent mit Saisonregeln"}'::jsonb,
    'regeln', coalesce((select jsonb_agg(jsonb_build_object('schluessel', k.schluessel, 'gruppe', k.gruppe, 'untergruppe', k.untergruppe, 'einstellbar', k.einstellbar,
                 'stufe', k.stufe, 'block', k.block, 'typ', k.typ, 'json_typ', k.json_typ, 'min', k.min, 'max', k.max, 'schritt', k.schritt, 'standard', k.standard,
                 'aus_wert', case when k.hat_aus then k.aus_wert end, 'hat_aus', k.hat_aus, 'risiko', k.risiko, 'wirkung_ab', k.wirkung_ab,
                 'abhaengigkeit', k.bedingungen, 'schreibbar', k.schreibbar,
                 'wert', r.wert, 'wert_vorhanden', r.schluessel is not null,
                 'revision', schule.einst_revision(k, case when r.schluessel is not null then jsonb_build_object('w', r.wert) end),
                 'geaendert_am', k.geaendert_am) || k.info
               order by k.gruppe, k.stufe nulls last, k.schluessel)
             from schule.regel_katalog k left join schule.regel r on r.schluessel = k.schluessel
            where k.einstellbar in ('ja', 'nein-gesperrt')), '[]'::jsonb),
    'weitere', (select jsonb_object_agg(x.einstellbar, x.n) from (select k.einstellbar, count(*) n from schule.regel_katalog k
                  where k.einstellbar not in ('ja', 'nein-gesperrt') group by 1) x),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('am', p.am, 'wer', p.wer, 'anfrage_id', p.anfrage_id, 'gruppe_nr', p.gruppe_nr, 'schluessel', p.schluessel,
                 'art', p.art, 'alt', p.alt->'w', 'alt_vorhanden', p.alt is not null, 'neu', p.neu->'w', 'revision_vorher', p.revision_vorher,
                 'revision', p.revision_nachher, 'wirkt_ab', p.wirkt_ab, 'bestaetigt', p.bestaetigt) order by p.am desc, p.id desc)
             from (select * from schule.regel_protokoll p order by p.am desc, p.id desc limit 50) p), '[]'::jsonb));
end $function$
$e1x$;
    execute $e1x$revoke all on function schule.einst_lesen() from public$e1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $e1x$revoke all on function schule.einst_lesen() from anon$e1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $e1x$revoke all on function schule.einst_lesen() from authenticated$e1x$; end if;
    execute $e1x$comment on function schule.einst_lesen() is 'EINST-S1: Einstellungsseite lesen (Katalog, Werte, Revisionen, Verlauf) – nur lesen'$e1x$;
    execute $e1x$create or replace function schule.einst_setzen(p_wer_tn bigint, p_wer text, p_daten jsonb)
 returns jsonb language plpgsql volatile set search_path to '' set jit to 'off'
as $function$
-- EINST-S1: Werte setzen – eine Liste {schluessel, wert, revision} in EINEM Aufruf, alles oder nichts. Berechtigung prüft die api-Funktion.
-- Ablauf: Eingabe -> gemeinsame Sperre (Transaktionssperre + Zeilen von schule.regel in fester Reihenfolge) -> gleiche anfrage_id? -> je Schlüssel Katalog,
-- Freigabe, Typ/Bereich, Revision, Bestätigung -> harte Abhängigkeiten am ganzen Zielzustand -> ändern + Revision + Protokoll -> Antwort ablegen.
declare v_ae jsonb := p_daten->'aenderungen'; v_anfrage text := p_daten->>'anfrage_id'; v_best boolean; v_md5 text; v_a schule.regel_anfrage; v_nr bigint;
  v_fehler jsonb := '[]'::jsonb; v_hinw jsonb := '[]'::jsonb; v_erg jsonb := '[]'::jsonb; x record; b record; k schule.regel_katalog; v_ziel jsonb := '{}'::jsonb;
  v_stand jsonb; v_rev int; v_code text; v_l jsonb; v_r jsonb; v_ok boolean; v_neu_rev int; v_ant jsonb; v_keys text[]; n int := 0;
begin
  -- Eingabe (Fehler hier: Ausnahme, die Seite schickt so etwas nie)
  if v_anfrage is null or v_anfrage !~ '^[A-Za-z0-9_.:-]{8,100}$' then
    raise exception 'EINST_EINGABE: anfrage_id 8–100 Zeichen (Buchstaben, Ziffern, _ . : -)' using errcode = 'P0001'; end if;
  if jsonb_typeof(v_ae) is distinct from 'array' or jsonb_array_length(v_ae) = 0 or jsonb_array_length(v_ae) > 64 then
    raise exception 'EINST_EINGABE: aenderungen = Liste mit 1–64 Einträgen' using errcode = 'P0001'; end if;
  if p_daten ? 'bestaetigt' and jsonb_typeof(p_daten->'bestaetigt') <> 'boolean' then raise exception 'EINST_EINGABE: bestaetigt: true oder false' using errcode = 'P0001'; end if;
  v_best := coalesce((p_daten->>'bestaetigt')::boolean, false);
  if exists (select 1 from jsonb_array_elements(v_ae) e where jsonb_typeof(e) <> 'object' or jsonb_typeof(e->'schluessel') is distinct from 'string'
               or not (e ? 'wert') or jsonb_typeof(e->'revision') is distinct from 'number' or (e->>'revision') !~ '^[0-9]{1,9}$'
               or exists (select 1 from jsonb_object_keys(e) o where o not in ('schluessel', 'wert', 'revision'))) then
    raise exception 'EINST_EINGABE: jeder Eintrag {schluessel (Text), wert (auch null), revision (ganze Zahl)}' using errcode = 'P0001'; end if;
  if (select count(distinct e->>'schluessel') from jsonb_array_elements(v_ae) e) <> jsonb_array_length(v_ae) then
    raise exception 'EINST_EINGABE: ein Schlüssel kommt mehrfach vor' using errcode = 'P0001'; end if;
  v_keys := array(select e->>'schluessel' from jsonb_array_elements(v_ae) e order by 1);
  -- normalisierte Nutzlast (sortiert, nur die drei Felder, bestaetigt) + Kennung
  v_md5 := md5(coalesce(p_wer_tn::text, '-') || '|' || jsonb_build_object('bestaetigt', v_best,
             'aenderungen', (select jsonb_agg(jsonb_build_object('schluessel', e->>'schluessel', 'wert', e->'wert', 'revision', (e->>'revision')::int)
                                              order by e->>'schluessel') from jsonb_array_elements(v_ae) e))::text);
  -- gemeinsame Sperre: alle Einstellungs-Aufrufe nacheinander; dazu die betroffenen Zeilen von schule.regel (auch gegen Pakete) in fester Reihenfolge
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel r where r.schluessel = any(v_keys) order by r.schluessel for update;
  select * into v_a from schule.regel_anfrage q where q.anfrage_id = v_anfrage;
  if v_a.nr is not null then
    if v_a.daten_md5 <> v_md5 then
      return jsonb_build_object('ok', false, 'geaendert', false, 'anfrage_id', v_anfrage,
        'fehler', jsonb_build_array(jsonb_build_object('code', 'EINST_ANFRAGE_ANDERS', 'text', 'Diese Anfrage-Nummer wurde schon für andere Werte verwendet.')));
    end if;
    return v_a.antwort || jsonb_build_object('geaendert', false, 'wiederholt', true);
  end if;
  -- je Schlüssel
  for x in select e->>'schluessel' s, e->'wert' w, (e->>'revision')::int rev from jsonb_array_elements(v_ae) e order by e->>'schluessel' loop
    select * into k from schule.regel_katalog c where c.schluessel = x.s;
    select case when r.schluessel is not null then jsonb_build_object('w', r.wert) end into v_stand from schule.regel r where r.schluessel = x.s;
    v_code := case when k.schluessel is null then 'EINST_UNBEKANNT'
                   when k.einstellbar <> 'ja' then 'EINST_GESPERRT'
                   when not k.schreibbar then 'EINST_STUFE_NICHT_FREIGEGEBEN'
                   else schule.einst_wert_fehler(k, x.w) end;
    if v_code is null then
      v_rev := schule.einst_revision(k, v_stand);
      if x.rev <> v_rev then v_code := 'EINST_STAND_VERALTET';
      elsif k.risiko = 'hoch' and not v_best then v_code := 'EINST_BESTAETIGUNG_FEHLT'; end if;
    end if;
    if v_code is not null then
      v_fehler := v_fehler || jsonb_build_object('code', v_code, 'schluessel', x.s,
        'aktuell', case when k.schluessel is not null then jsonb_build_object('wert', v_stand->'w', 'wert_vorhanden', v_stand is not null,
                                                                                'revision', schule.einst_revision(k, v_stand)) end);
    end if;
    v_ziel := v_ziel || jsonb_build_object(x.s, x.w);
  end loop;
  -- harte Abhängigkeiten am ganzen Zielzustand (neue Werte + unveränderte Partner; fehlende Zeile = Standard des Katalogs); weiche nur als Hinweis
  if jsonb_array_length(v_fehler) = 0 then
    for b in select distinct on (c->>'bedingung') c from schule.regel_katalog kk, jsonb_array_elements(kk.bedingungen) c
              where c->>'links' = any(v_keys) or c->>'rechts' = any(v_keys) or (c->>'unterstuetzt' = 'false' and kk.schluessel = any(v_keys)) loop
      if b.c->>'unterstuetzt' = 'false' then
        if b.c->>'art' = 'hart' then v_fehler := v_fehler || jsonb_build_object('code', 'EINST_BEDINGUNG_UNBEKANNT', 'bedingung', b.c->>'bedingung'); end if;
        continue;
      end if;
      v_l := coalesce(v_ziel->(b.c->>'links'), (select r.wert from schule.regel r where r.schluessel = b.c->>'links'),
                      (select c2.standard from schule.regel_katalog c2 where c2.schluessel = b.c->>'links'));
      v_r := coalesce(v_ziel->(b.c->>'rechts'), (select r.wert from schule.regel r where r.schluessel = b.c->>'rechts'),
                      (select c2.standard from schule.regel_katalog c2 where c2.schluessel = b.c->>'rechts'));
      v_ok := case when v_l is null or v_r is null or jsonb_typeof(v_l) = 'null' or jsonb_typeof(v_r) = 'null' then true
                   when jsonb_typeof(v_l) = 'number' and jsonb_typeof(v_r) = 'number' then
                     case b.c->>'op' when '<=' then (v_l #>> '{}')::numeric <= (v_r #>> '{}')::numeric else (v_l #>> '{}')::numeric >= (v_r #>> '{}')::numeric end
                   when jsonb_typeof(v_l) = 'string' and jsonb_typeof(v_r) = 'string' then
                     case b.c->>'op' when '<=' then (v_l #>> '{}')::date + (b.c->>'links_tage')::int <= (v_r #>> '{}')::date + (b.c->>'rechts_tage')::int
                                     else (v_l #>> '{}')::date + (b.c->>'links_tage')::int >= (v_r #>> '{}')::date + (b.c->>'rechts_tage')::int end
                   else false end;
      if not v_ok then
        if b.c->>'art' = 'hart' then
          v_fehler := v_fehler || jsonb_build_object('code', 'EINST_ABHAENGIGKEIT', 'bedingung', b.c->>'bedingung', 'text', b.c->>'text',
                                                     'schluessel', jsonb_build_array(b.c->>'links', b.c->>'rechts'));
        else
          v_hinw := v_hinw || jsonb_build_object('bedingung', b.c->>'bedingung', 'text', b.c->>'text');
        end if;
      end if;
    end loop;
  end if;
  if jsonb_array_length(v_fehler) > 0 then
    return jsonb_build_object('ok', false, 'geaendert', false, 'anfrage_id', v_anfrage, 'fehler', v_fehler);
  end if;
  -- ändern: Wert, Revision, Protokoll – alles in dieser Transaktion
  insert into schule.regel_anfrage (anfrage_id, daten_md5, antwort) values (v_anfrage, v_md5, '{}'::jsonb) returning nr into v_nr;
  for x in select e->>'schluessel' s, e->'wert' w from jsonb_array_elements(v_ae) e order by e->>'schluessel' loop
    select * into k from schule.regel_katalog c where c.schluessel = x.s for update;
    select case when r.schluessel is not null then jsonb_build_object('w', r.wert) end into v_stand from schule.regel r where r.schluessel = x.s;
    v_rev := k.revision;
    if v_stand is distinct from k.revision_wert then   -- Änderung von außen festschreiben (eigene Revision, im Protokoll als „aussen“)
      insert into schule.regel_protokoll (wer_tn, wer, anfrage_id, gruppe_nr, schluessel, art, alt, neu, revision_vorher, revision_nachher, wirkt_ab, bestaetigt)
      values (p_wer_tn, p_wer, v_anfrage, v_nr, x.s, 'aussen', k.revision_wert, v_stand, v_rev, v_rev + 1, k.wirkung_ab, false);
      v_rev := v_rev + 1;
    end if;
    if v_stand is not distinct from jsonb_build_object('w', x.w) then   -- gleicher Wert: keine Änderung, keine neue Revision
      update schule.regel_katalog set revision = v_rev, revision_wert = v_stand, geaendert_am = case when v_rev <> k.revision then now() else geaendert_am end
       where schluessel = x.s;
      v_erg := v_erg || jsonb_build_object('schluessel', x.s, 'alt', v_stand->'w', 'neu', x.w, 'revision_vorher', v_rev, 'revision', v_rev, 'unveraendert', true,
                                           'wirkung_ab', k.wirkung_ab);
      continue;
    end if;
    if v_stand is null then
      insert into schule.regel (schluessel, wert, hinweis) values (x.s, x.w, 'EINST-S1: ' || coalesce(k.info->>'titel', x.s));
    else
      update schule.regel set wert = x.w where schluessel = x.s;
    end if;
    v_neu_rev := v_rev + 1; n := n + 1;
    update schule.regel_katalog set revision = v_neu_rev, revision_wert = jsonb_build_object('w', x.w), geaendert_am = now() where schluessel = x.s;
    insert into schule.regel_protokoll (wer_tn, wer, anfrage_id, gruppe_nr, schluessel, art, alt, neu, revision_vorher, revision_nachher, wirkt_ab, bestaetigt)
    values (p_wer_tn, p_wer, v_anfrage, v_nr, x.s, 'seite', v_stand, jsonb_build_object('w', x.w), v_rev, v_neu_rev, k.wirkung_ab, k.risiko = 'hoch' and v_best);
    v_erg := v_erg || jsonb_build_object('schluessel', x.s, 'alt', v_stand->'w', 'alt_vorhanden', v_stand is not null, 'neu', x.w, 'revision_vorher', v_rev,
                                         'revision', v_neu_rev, 'wirkung_ab', k.wirkung_ab);
  end loop;
  v_ant := jsonb_build_object('ok', true, 'geaendert', n > 0, 'anfrage_id', v_anfrage, 'gruppe_nr', v_nr, 'am', now(), 'aenderungen', v_erg, 'hinweise', v_hinw);
  update schule.regel_anfrage set antwort = v_ant where nr = v_nr;
  return v_ant;
end $function$
$e1x$;
    execute $e1x$revoke all on function schule.einst_setzen(bigint, text, jsonb) from public$e1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $e1x$revoke all on function schule.einst_setzen(bigint, text, jsonb) from anon$e1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $e1x$revoke all on function schule.einst_setzen(bigint, text, jsonb) from authenticated$e1x$; end if;
    execute $e1x$comment on function schule.einst_setzen(bigint, text, jsonb) is 'EINST-S1: Werte der Einstellungsseite setzen (Liste, alles oder nichts, Revision, Protokoll, anfrage_id) – nur über api.schule_einstellungen_setzen'$e1x$;
    execute $e1x$create or replace function api.schule_einstellungen_lesen(p_schluessel text, p_daten jsonb default null)
 returns jsonb language plpgsql security definer set search_path to '' set jit to 'off'
as $function$
begin
  perform schule.wer_tn(p_schluessel);   -- angemeldet? (sonst Ausnahme „Nicht angemeldet“)
  if not schule.einst_berechtigt(p_schluessel) then
    raise exception 'EINST_NICHT_BERECHTIGT: Nur Eltern/Lehrer mit Zuständigkeit für alle Kinder' using errcode = 'P0001'; end if;
  return schule.einst_lesen();
end $function$
$e1x$;
    execute $e1x$revoke all on function api.schule_einstellungen_lesen(text, jsonb) from public$e1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $e1x$revoke all on function api.schule_einstellungen_lesen(text, jsonb) from anon$e1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $e1x$revoke all on function api.schule_einstellungen_lesen(text, jsonb) from authenticated$e1x$; end if;
    execute $e1x$comment on function api.schule_einstellungen_lesen(text, jsonb) is 'EINST-S1: Einstellungsseite lesen (nur berechtigte Eltern/Lehrer)'$e1x$;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute $e1x$grant execute on function api.schule_einstellungen_lesen(text, jsonb) to council_mcp$e1x$; end if;
    execute $e1x$create or replace function api.schule_einstellungen_setzen(p_schluessel text, p_daten jsonb default null)
 returns jsonb language plpgsql security definer set search_path to '' set jit to 'off'
as $function$
begin
  perform schule.wer_tn(p_schluessel);   -- angemeldet? (sonst Ausnahme „Nicht angemeldet“)
  if not schule.einst_berechtigt(p_schluessel) then
    raise exception 'EINST_NICHT_BERECHTIGT: Nur Eltern/Lehrer mit Zuständigkeit für alle Kinder' using errcode = 'P0001'; end if;
  return schule.einst_setzen(schule.wer_tn(p_schluessel), schule.ww_von(p_schluessel), coalesce(p_daten, '{}'::jsonb));
end $function$
$e1x$;
    execute $e1x$revoke all on function api.schule_einstellungen_setzen(text, jsonb) from public$e1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $e1x$revoke all on function api.schule_einstellungen_setzen(text, jsonb) from anon$e1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $e1x$revoke all on function api.schule_einstellungen_setzen(text, jsonb) from authenticated$e1x$; end if;
    execute $e1x$comment on function api.schule_einstellungen_setzen(text, jsonb) is 'EINST-S1: Werte der Einstellungsseite setzen {aenderungen:[{schluessel, wert, revision}], anfrage_id, bestaetigt?} (nur berechtigte Eltern/Lehrer)'$e1x$;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute $e1x$grant execute on function api.schule_einstellungen_setzen(text, jsonb) to council_mcp$e1x$; end if;
    insert into schule.regel_katalog (schluessel, gruppe, untergruppe, einstellbar, stufe, block, typ, json_typ, min, max, schritt, standard, aus_wert, hat_aus, risiko, wirkung_ab, bedingungen, info, schreibbar, stand_md5) values
    ('cockpit_fehler', 'besprechen', null, 'ja', 1, null, 'zahl', null, '1'::jsonb, '10'::jsonb, '1'::jsonb, '2'::jsonb, null, false, 'niedrig', 'sofort', '[]'::jsonb, '{"titel": "Zu besprechen ab … Fehlern", "erklaerung": "Ab so vielen gewichteten Fehlern (Flugtest und Nachtragstest doppelt, selbst berichtigte nicht) in den letzten Lerntagen steht eine Etappe im Cockpit unter „Zu besprechen“. Höher: nur deutliche Fälle stehen oben; niedriger: schon wenige Fehler fallen auf.", "einheit": "Fehler", "wirkung_hinweis": "Das Cockpit rechnet bei jedem Öffnen neu.", "risiko_grund": "ändert nur, was der Lehrer oben sieht", "bereich_geschaetzt": false, "heutiger_wert": 2}'::jsonb, true, '4266436163edb678492adeeb2f09b204'),
    ('cockpit_lerntage', 'besprechen', null, 'ja', 1, null, 'zahl', null, '3'::jsonb, '60'::jsonb, '1'::jsonb, '20'::jsonb, null, false, 'niedrig', 'sofort', '[]'::jsonb, '{"titel": "Zeitraum des Cockpits: letzte … Lerntage", "erklaerung": "So viele Lerntage zurück werden Fehler im Cockpit gezählt. Länger: auch ältere Fehler bleiben sichtbar (auch bei längst Gelandetem); kürzer: nur Frisches zählt.", "einheit": "Lerntage", "wirkung_hinweis": "Das Cockpit rechnet bei jedem Öffnen neu.", "risiko_grund": "ändert nur die Anzeige im Cockpit", "anmerkung": "Standard 20 (Entscheidung 3.12.2026). Achtung: Der Rückfallwert im SQL-Code (schule.wd_regel(''cockpit_lerntage'', 10)) ist noch 10 und gilt nur, wenn die Regel fehlt; die Seite zeigt immer den Wert aus schule.regel.", "bereich_geschaetzt": false, "heutiger_wert": 20, "repo_standard": 10}'::jsonb, true, '13c40774615b7b78258e2b6f8c3bc5e9'),
    ('cockpit_nachpruefung_anzahl', 'besprechen', null, 'ja', 3, 'nachpruefung', 'zahl', null, '1'::jsonb, '5'::jsonb, '1'::jsonb, '3'::jsonb, null, false, 'mittel', 'sofort', '[{"links": "cockpit_nachpruefung_richtig", "links_tage": 0, "op": "<=", "rechts": "cockpit_nachpruefung_anzahl", "rechts_tage": 0, "art": "hart", "bedingung": "cockpit_nachpruefung_richtig <= cockpit_nachpruefung_anzahl", "text": "Die geforderte Zahl richtiger Antworten darf nicht größer sein als die Zahl der Aufgaben."}]'::jsonb, '{"titel": "Nachprüfung: so viele Aufgaben insgesamt", "erklaerung": "Nach „Besprochen“ prüft die App mit so vielen Aufgaben nach (höchstens eine je Lerntag), ob die Etappe sitzt. Mehr: gründlicher, aber länger offen; weniger: schnelleres Urteil.", "einheit": "Aufgaben", "wirkung_hinweis": "Das Ergebnis einer Nachprüfung wird beim Abruf gerechnet; laufende Nachprüfungen können dadurch kippen.", "risiko_grund": "kann laufende Nachprüfungen von „offen“ zu „bestanden“ oder „nicht bestanden“ drehen", "stufe_grund": "Erst nachdem Kriterien und Frist beim Anlegen einer Besprechung gespeichert werden; heute werden alte Besprechungen bei einer Änderung neu gewertet.", "bereich_geschaetzt": false, "heutiger_wert": 3}'::jsonb, false, '6013528808f69f3819835401410f9144'),
    ('cockpit_nachpruefung_richtig', 'besprechen', null, 'ja', 3, 'nachpruefung', 'zahl', null, '1'::jsonb, '5'::jsonb, '1'::jsonb, '2'::jsonb, null, false, 'mittel', 'sofort', '[{"links": "cockpit_nachpruefung_richtig", "links_tage": 0, "op": "<=", "rechts": "cockpit_nachpruefung_anzahl", "rechts_tage": 0, "art": "hart", "bedingung": "cockpit_nachpruefung_richtig <= cockpit_nachpruefung_anzahl", "text": "Nicht mehr richtige verlangen, als es Aufgaben gibt (der Server kappt sonst auf die Aufgabenzahl)."}]'::jsonb, '{"titel": "Nachprüfung bestanden bei … richtigen Antworten", "erklaerung": "So viele richtige Antworten braucht die Nachprüfung zum Bestehen. Höher: strenger; niedriger: schneller bestanden. Ist es nicht mehr erreichbar, kommt die Etappe wieder nach oben.", "einheit": "richtige", "wirkung_hinweis": "Das Ergebnis wird beim Abruf gerechnet; laufende Nachprüfungen können kippen.", "risiko_grund": "entscheidet, wann eine besprochene Etappe als erledigt gilt oder wiederkommt", "stufe_grund": "Erst nachdem Kriterien und Frist beim Anlegen einer Besprechung gespeichert werden; heute werden alte Besprechungen bei einer Änderung neu gewertet.", "bereich_geschaetzt": false, "heutiger_wert": 2}'::jsonb, false, 'a1ffe9272930d03e92348f72ce618c95'),
    ('cockpit_nachpruefung_lerntage', 'besprechen', null, 'ja', 3, null, 'zahl', null, '3'::jsonb, '60'::jsonb, '1'::jsonb, '10'::jsonb, null, false, 'niedrig', 'sofort', '[]'::jsonb, '{"titel": "Frist der Nachprüfung in Lerntagen", "erklaerung": "Nach so vielen Lerntagen ab dem Besprechungstag gilt die Nachprüfung als „überfällig“, aber erst bei MEHR als dieser Frist (sie bleibt trotzdem offen). Länger: mehr Zeit; kürzer: früher ein Hinweis an den Lehrer.", "einheit": "Lerntage", "wirkung_hinweis": "", "risiko_grund": "ändert nur die Kennzeichnung „überfällig“", "stufe_grund": "Erst nachdem Kriterien und Frist beim Anlegen einer Besprechung gespeichert werden; heute werden alte Besprechungen bei einer Änderung neu gewertet.", "bereich_geschaetzt": false, "heutiger_wert": 10}'::jsonb, false, 'c1396d89fb514a1d867fac24d24dcfc7'),
    ('cockpit_nachpruefung_je_lerntag', 'besprechen', null, 'ja', 3, null, 'zahl', null, '1'::jsonb, '5'::jsonb, '1'::jsonb, '3'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Nachprüfungskarten je Lerntag: höchstens …", "erklaerung": "So viele Etappen werden an einem Lerntag höchstens nachgeprüft. Mehr: Nachprüfungen sind schneller durch, verdrängen aber neue Aufgaben; weniger: ruhiger für das Kind.", "einheit": "Etappen", "wirkung_hinweis": "Wirkt schon bei der nächsten Ausgabe, gerechnet gegen das heutige Budget.", "risiko_grund": "mehr Nachprüfungskarten verdrängen am selben Tag neue Aufgaben", "stufe_grund": "Erst nachdem Kriterien und Frist beim Anlegen einer Besprechung gespeichert werden; heute werden alte Besprechungen bei einer Änderung neu gewertet.", "bereich_geschaetzt": false, "heutiger_wert": 3}'::jsonb, false, 'bc320a6964721f71aec847e0f05c0508'),
    ('anwenden_pflicht', 'ueben', null, 'ja', 2, null, 'schalter', 'zahl', '0'::jsonb, '1'::jsonb, '1'::jsonb, '0'::jsonb, null, false, 'hoch', 'sofort', '[]'::jsonb, '{"titel": "Sachaufgabe zum Landen verlangen", "erklaerung": "An: Eine Lernkarte gilt erst als gelandet, wenn das Kind mindestens eine Sachaufgabe gelöst hat (nur dort, wo es solche Übungen gibt). Aus: wie bisher.", "einheit": "", "wirkung_hinweis": "Gilt auch für begonnene, nie gelandete Etappen; Geschafftes wird nicht zurückgenommen.", "risiko_grund": "Kinder können Karten ohne passende Sachaufgabe nicht mehr landen; Vorrat an Sachaufgaben muss reichen", "bereich_geschaetzt": false, "heutiger_wert": 0}'::jsonb, false, '42913eda1ac665e740cfa1398ef5f517'),
    ('form_jede', 'ueben', null, 'ja', 2, null, 'zahl_oder_aus', null, '2'::jsonb, '10'::jsonb, '1'::jsonb, '3'::jsonb, '0'::jsonb, true, 'niedrig', 'sofort', '[]'::jsonb, '{"titel": "Aufgabe in neuer Form: jede … Aufgabe", "erklaerung": "Innerhalb einer Lernkarte kommt jede so-vielte Aufgabe in einer neuen Form (wenn eine ungelöste da ist). Kleiner: mehr Abwechslung; größer: seltener. 0 (Takt aus) schaltet das ab; 1 ist nicht erlaubt.", "einheit": ". Aufgabe", "wirkung_hinweis": "Gilt ab der nächsten Bordkarte.", "risiko_grund": "ändert nur die Reihenfolge der Aufgabenformen", "anmerkung": "Erlaubt 0 (aus) oder 2–10 (lernen.js:625: 0 = kein Takt).", "aus_label": "Takt aus", "an_label": "Takt an", "an_standard": 3, "bereich_geschaetzt": false, "heutiger_wert": 3}'::jsonb, false, '6370828780d6ebf8e426d713663a8cb3'),
    ('landung_sauber_fehler_max', 'ueben', null, 'ja', 2, null, 'zahl', null, '0'::jsonb, '4'::jsonb, '1'::jsonb, '2'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Saubere Landung: höchstens … Fehler", "erklaerung": "Mit so vielen endgültigen Fehlern gilt eine Landung noch als „sauber“ (nicht „Sturmflug“). Höher: mehr Landungen zählen als sauber; niedriger: strenger. Hängt am Erlass von Wiederholungen.", "einheit": "Fehler", "wirkung_hinweis": "Gilt bei der nächsten Landungswertung, auch für laufende Übungen.", "risiko_grund": "steuert Abzeichen und – über „sauber gelandet“ – den Erlass von Wiederholungen", "bereich_geschaetzt": false, "heutiger_wert": 2}'::jsonb, false, '2d091ac309ead9a441212a5f9b94bc38'),
    ('landung_sauber_mehr_max', 'ueben', null, 'ja', 2, null, 'zahl', null, '0'::jsonb, '10'::jsonb, '1'::jsonb, '4'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Saubere Landung: höchstens … Bordkarten mehr als nötig", "erklaerung": "So viele Bordkarten über dem Ziel darf das Kind brauchen und trotzdem „sauber“ landen. Höher: großzügiger; niedriger: strenger.", "einheit": "Bordkarten", "wirkung_hinweis": "Gilt bei der nächsten Landungswertung, auch für laufende Übungen.", "risiko_grund": "wie „Höchstens … Fehler“: beeinflusst Abzeichen und Erlass", "bereich_geschaetzt": false, "heutiger_wert": 4}'::jsonb, false, 'aa90fdfc5794c639979e3d96049cfde0'),
    ('landung_sauber_stufe_gesenkt_max', 'ueben', null, 'ja', 2, null, 'zahl', null, '0'::jsonb, '2'::jsonb, '1'::jsonb, '0'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Saubere Landung: Stufe höchstens … mal gesenkt", "erklaerung": "So oft darf die Schwierigkeitsstufe während der Übung sinken (nach je zwei Fehlern in Folge), ohne dass die Landung ihre Auszeichnung „sauber“ verliert. 0: gar nicht.", "einheit": "mal", "wirkung_hinweis": "Gilt bei der nächsten Landungswertung, auch für laufende Übungen.", "risiko_grund": "wie die anderen Regeln der sauberen Landung", "anmerkung": "Der Code senkt höchstens zweimal (v_st < 2); darum Obergrenze 2.", "bereich_geschaetzt": false, "heutiger_wert": 0}'::jsonb, false, 'fa8aaea227f526a1d32f28b867742149'),
    ('landung_sauber_lerntage_max', 'ueben', null, 'ja', 2, null, 'zahl_oder_aus', null, '1'::jsonb, '30'::jsonb, '1'::jsonb, 'null'::jsonb, 'null'::jsonb, true, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Saubere Landung: höchstens … Lerntage", "erklaerung": "Optionale Zeitgrenze: Es zählen verschiedene Übungstage; mehr als so viele Tage bis zur Landung zählen nicht mehr als „sauber“. Heute keine Grenze (JSON-null).", "einheit": "Lerntage", "wirkung_hinweis": "Gilt bei der nächsten Landungswertung, auch für laufende Übungen.", "risiko_grund": "eine Grenze macht langsame, aber saubere Landungen zu „Sturmflug“", "anmerkung": "null ist ein gültiger, gewollter Wert („keine Grenze“) und etwas anderes als eine fehlende Eingabe. Maske: Schalter „Grenze“ plus Zahl; eine leere Zahl wird abgelehnt, nicht als null gespeichert.", "aus_label": "keine Grenze", "an_label": "Grenze an", "an_standard": 10, "null_bedeutung": "JSON-null = keine Grenze; fehlende oder leere Eingabe ist ungültig und wird nicht zu null", "bereich_geschaetzt": false, "heutiger_wert": null}'::jsonb, false, '7c6b5f94140f064e77e85477ddc23dad'),
    ('landung_wenig_fehler_max', 'ueben', null, 'ja', 2, null, 'zahl', null, '1'::jsonb, '5'::jsonb, '1'::jsonb, '2'::jsonb, null, false, 'niedrig', 'sofort', '[]'::jsonb, '{"titel": "Landungs-Bonus „wenige Fehler“: bis … Fehler", "erklaerung": "Bis zu so vielen Fehlern gibt die Landung den mittleren Sternebonus („wenig Fehler“); darüber den kleinen. Höher: mehr Kinder erhalten den mittleren Bonus.", "einheit": "Fehler", "wirkung_hinweis": "Gilt bei der nächsten Landungswertung, auch für laufende Übungen.", "risiko_grund": "verschiebt nur, welcher Sternebonus gilt", "bereich_geschaetzt": false, "heutiger_wert": 2}'::jsonb, false, '6e7679ff9594ec87cac0255520ffef72'),
    ('verstehen_landung_an', 'ueben', null, 'spaeter', null, null, 'schalter3', 'zahl', '0'::jsonb, '2'::jsonb, '1'::jsonb, '0'::jsonb, null, false, 'hoch', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Landung erst mit Verstehens-Aufgabe", "erklaerung": "An: Eine bisher nie gelandete Etappe landet erst, wenn das Kind eine Verstehens-Aufgabe richtig gelöst hat. „Nur Testkind“ zum Ausprobieren. Aus: wie bisher.", "einheit": "", "wirkung_hinweis": "Betrifft nur Etappen, die noch nicht gelandet sind.", "risiko_grund": "die App zeigt dieses Verhalten noch nicht an (im Repo „vtest-s2“ offen); ohne App-Teil kann ein Kind scheinbar „hängen“", "anmerkung": "In lernen.js kommt „verstehen“ nicht vor: die App-Seite fehlt noch.", "begruendung": "Die App kann das noch nicht; erst anbieten, wenn der App-Teil fertig ist (Entscheidung des Nutzers 3.12.2026).", "bereich_geschaetzt": false, "heutiger_wert": 0}'::jsonb, false, '9c4cef92052d5c02441a7561091dfdad'),
    ('stufe3_nicht_schwer_an', 'ueben', null, 'nein-gesperrt', null, null, 'schalter', 'zahl', '0'::jsonb, '1'::jsonb, '1'::jsonb, '0'::jsonb, null, false, 'mittel', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Zu leichte Stufe-3-Aufgaben zählen nicht als „schwer“", "erklaerung": "An: 380 Aufgaben, die die Durchsicht als zu leicht gewertet hat, zählen nicht mehr als „die schwere Aufgabe“ für die Landung (Schutzregel: hat eine Etappe keine andere schwere Aufgabe, zählt jede). Aus: wie bisher.", "einheit": "", "wirkung_hinweis": "Wirkt nur über das eigene Einschalt-Paket.", "risiko_grund": "Landungen werden später möglich als bisher bei Aufgaben der Liste", "anmerkung": "Standard 0. Zeigt die Seite nur als gesperrte Zeile.", "begruendung": "Inzwischen live mit Wert 0. Einschalten läuft über ein eigenes Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen.", "status": "live", "bereich_geschaetzt": false, "heutiger_wert": 0}'::jsonb, false, 'b1c87dfc90c7d5d461cc037618106fb6'),
    ('leitplanke', 'ueben', null, 'nein-technisch', null, null, 'objekt', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '{"modus": "pflicht", "…": "Rest im Auftrag abgeschnitten"}'::jsonb, null, false, 'hoch', 'unklar', '[]'::jsonb, '{"titel": "(unbekannt) Leitplanke", "erklaerung": "Wert mit dem Aufbau {\"modus\":\"pflicht\",…}. Weder in den Migrationen noch im App-Code oder in den Plänen gefunden; die Bedeutung ist nicht belegt.", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "Bedeutung unbekannt", "begruendung": "Kein Beleg im Repo; ein Objekt mit mehreren Feldern gehört nicht auf eine Elternseite. Erst klären, was die Leitplanke steuert.", "bereich_geschaetzt": false, "heutiger_wert": {"modus": "pflicht", "…": "Rest im Auftrag abgeschnitten"}}'::jsonb, false, 'ff7ade1680221327eb925554ea6b70f8'),
    ('wdh_runde_max', 'wiederholung', 'Tägliche Runde', 'ja', 2, 'runde', 'zahl', null, '4'::jsonb, '20'::jsonb, '1'::jsonb, '12'::jsonb, null, false, 'mittel', 'nächster Lerntag', '[{"links": "wdh_runde_max_bis_kl6", "links_tage": 0, "op": "<=", "rechts": "wdh_runde_max", "rechts_tage": 0, "art": "hart", "bedingung": "wdh_runde_max_bis_kl6 <= wdh_runde_max", "text": "Die Obergrenze bis Klasse 6 darf nicht größer sein."}]'::jsonb, '{"titel": "Tägliche Runde: höchstens … Aufgaben", "erklaerung": "Obergrenze der Wiederholungsaufgaben, die das Kind an einem Tag bekommt (ab Klasse 7). Höher: Wiederholungsstau baut sich schneller ab, die Lernzeit wird länger.", "einheit": "Aufgaben", "wirkung_hinweis": "Wirkt beim Erzeugen der nächsten Runde; die heute begonnene Runde behält ihre Größe.", "risiko_grund": "verlängert oder verkürzt die tägliche Lernzeit spürbar", "bereich_geschaetzt": false, "heutiger_wert": 12}'::jsonb, false, '75e92374bf3df33751cfdafb7c644c25'),
    ('wdh_runde_max_bis_kl6', 'wiederholung', 'Tägliche Runde', 'ja', 2, 'runde', 'zahl', null, '3'::jsonb, '15'::jsonb, '1'::jsonb, '10'::jsonb, null, false, 'mittel', 'nächster Lerntag', '[{"links": "wdh_runde_max_bis_kl6", "links_tage": 0, "op": "<=", "rechts": "wdh_runde_max", "rechts_tage": 0, "art": "hart", "bedingung": "wdh_runde_max_bis_kl6 <= wdh_runde_max", "text": "Darf nicht über „Tägliche Runde: höchstens“ liegen."}, {"links": "wdh_runde_min", "links_tage": 0, "op": "<=", "rechts": "wdh_runde_max_bis_kl6", "rechts_tage": 0, "art": "hart", "bedingung": "wdh_runde_min <= wdh_runde_max_bis_kl6", "text": "„Alles Fällige bis …“ darf nicht darüber liegen."}]'::jsonb, '{"titel": "Tägliche Runde bis Klasse 6: höchstens … Aufgaben", "erklaerung": "Wie oben, aber für Kinder bis Klasse 6. Niedriger: kürzere Runden für die Jüngeren.", "einheit": "Aufgaben", "wirkung_hinweis": "Wirkt beim Erzeugen der nächsten Runde; die heute begonnene Runde behält ihre Größe.", "risiko_grund": "verlängert oder verkürzt die tägliche Lernzeit", "bereich_geschaetzt": false, "heutiger_wert": 10}'::jsonb, false, '0e8a5dd2737d05fca355c5bc97f5277a'),
    ('wdh_runde_min', 'wiederholung', 'Tägliche Runde', 'ja', 2, 'runde', 'zahl', null, '0'::jsonb, '10'::jsonb, '1'::jsonb, '6'::jsonb, null, false, 'niedrig', 'nächster Lerntag', '[{"links": "wdh_runde_min", "links_tage": 0, "op": "<=", "rechts": "wdh_runde_max_bis_kl6", "rechts_tage": 0, "art": "hart", "bedingung": "wdh_runde_min <= wdh_runde_max_bis_kl6", "text": "Darf nicht über der Obergrenze bis Klasse 6 liegen."}]'::jsonb, '{"titel": "Alles Fällige, wenn nur … Aufgaben fällig sind", "erklaerung": "Sind höchstens so viele Wiederholungen fällig, kommen alle dran. Bei „Teiler 1“ (heute) hat der Wert keine Wirkung, weil ohnehin alle Fälligen bis zur Obergrenze kommen.", "einheit": "Aufgaben", "wirkung_hinweis": "Wirkt beim Erzeugen der nächsten Runde; die heute begonnene Runde behält ihre Größe.", "risiko_grund": "heute ohne Wirkung (Teiler = 1)", "bereich_geschaetzt": false, "heutiger_wert": 6}'::jsonb, false, 'f370abf22359a2898c818ee42ccf70f5'),
    ('wdh_runde_teiler', 'wiederholung', 'Tägliche Runde', 'ja', 2, null, 'zahl', null, '1'::jsonb, '5'::jsonb, '1'::jsonb, '1'::jsonb, null, false, 'mittel', 'nächster Lerntag', '[]'::jsonb, '{"titel": "Tagesrunde = Fälliges geteilt durch …", "erklaerung": "1: alle fälligen Wiederholungen bis zur Obergrenze. 2 bis 5: nur die Hälfte bis ein Fünftel pro Tag (mindestens „Alles Fällige bis …“). Höher: kürzere Runden, der Stau bleibt länger.", "einheit": "", "wirkung_hinweis": "Wirkt beim Erzeugen der nächsten Runde.", "risiko_grund": "5 war der frühere Wert; 1 baut Stau am schnellsten ab, verlängert aber die Runden", "anmerkung": "Frühere Werte laut Migration: 5 (WD-1), 2 („mildere Stufe“); heute 1 (Entscheidung A). Bereich 1–5 aus diesen dokumentierten Werten.", "bereich_geschaetzt": false, "heutiger_wert": 1, "repo_standard": 5}'::jsonb, false, '5c47f2c2140fdeda5400445783b79481'),
    ('wdh_gesetzt_je_lerntag', 'wiederholung', 'Tägliche Runde', 'ja', 2, null, 'zahl', null, '1'::jsonb, '6'::jsonb, '1'::jsonb, '3'::jsonb, null, false, 'mittel', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Neu „gesetzte“ Etappen je Lerntag: höchstens …", "erklaerung": "Etappen, die ohne eigene Übung als „kann das Kind schon“ gesetzt wurden, kommen höchstens so viele je Lerntag erstmals in die Wiederholung. Höher: schneller durch, aber mehr Wiederholungen am Tag.", "einheit": "Etappen", "wirkung_hinweis": "Gilt ab der nächsten Staffelung; bestehende Termine bleiben.", "risiko_grund": "verteilt Wiederholungslast neu", "bereich_geschaetzt": false, "heutiger_wert": 3}'::jsonb, false, '4d469f79ceee985131d4f370e121bd7c'),
    ('wdh_nur_selbst', 'wiederholung', 'Wiederholungsstufen', 'ja', 2, null, 'schalter', 'boolean', '0'::jsonb, '1'::jsonb, '1'::jsonb, 'true'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Wiederholung zählt nur, wenn selbst richtig", "erklaerung": "An: Eine Wiederholung ist nur bestanden, wenn sie im ersten Versuch ohne Tipp richtig war. Aus: auch mit Hilfe oder im zweiten Versuch.", "einheit": "", "wirkung_hinweis": "Gilt für neue Antworten.", "risiko_grund": "lockert oder verschärft, wann Wiederholungsstufen und Sterne vergeben werden", "anmerkung": "JSON-Boolean (true/false), nicht 0/1.", "bereich_geschaetzt": false, "heutiger_wert": true}'::jsonb, false, 'ae7f16306df8cbdc4bc995226ecad8ea'),
    ('wdh_test_arten', 'wiederholung', 'Wiederholungsstufen', 'ja', 2, null, 'liste_auswahl', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '["blocktest"]'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Richtige Testaufgaben zählen als Wiederholung für …", "erklaerung": "Eine richtige Testaufgabe (erster Versuch, ohne Tipp) bringt eine gelandete Etappe eine Wiederholungsstufe voran. Hier wählen, welche Tests das tun: Flugtest und Nachtragstest, Korrektur, Nachtest. Nichts gewählt: aus.", "einheit": "", "wirkung_hinweis": "Gilt für neue Testantworten.", "risiko_grund": "mehr Testarten = mehr übersprungene Wiederholungen", "anmerkung": "Beliebige Teilmenge von blocktest, korrektur, nachtest (auch leer = aus).", "optionen": [{"wert": "blocktest", "text": "Flugtest und Nachtragstest"}, {"wert": "korrektur", "text": "Korrektur"}, {"wert": "nachtest", "text": "Nachtest"}], "bereich_geschaetzt": false, "heutiger_wert": ["blocktest"]}'::jsonb, false, '543909c74f4c21b2c69fd715f13a051f'),
    ('misch_jede', 'wiederholung', 'Mischkarten', 'ja', 2, null, 'zahl', null, '2'::jsonb, '10'::jsonb, '1'::jsonb, '4'::jsonb, null, false, 'niedrig', 'sofort', '[]'::jsonb, '{"titel": "Mischkarte: beim Üben jede … Bordkarte", "erklaerung": "Beim Üben ist jede so-vielte Bordkarte eine Mischkarte aus einer schon gelandeten Etappe (Klasse 7 und höher). Kleiner: mehr Mischkarten; größer: seltener.", "einheit": ". Bordkarte", "wirkung_hinweis": "", "risiko_grund": "verändert nur den Mix der Übungskarten", "bereich_geschaetzt": false, "heutiger_wert": 4}'::jsonb, false, '896a854dfa13a09213cb038b1b0c6953'),
    ('misch_jede_bis_kl6', 'wiederholung', 'Mischkarten', 'ja', 2, null, 'zahl', null, '2'::jsonb, '10'::jsonb, '1'::jsonb, '6'::jsonb, null, false, 'niedrig', 'sofort', '[{"links": "misch_jede_bis_kl6", "links_tage": 0, "op": ">=", "rechts": "misch_jede", "rechts_tage": 0, "art": "weich", "bedingung": "misch_jede_bis_kl6 >= misch_jede", "text": "Für Jüngere sollte der Abstand nicht kleiner sein als für Ältere."}]'::jsonb, '{"titel": "Mischkarte bis Klasse 6: jede … Bordkarte", "erklaerung": "Wie oben, aber für Kinder bis Klasse 6 (dort seltener, damit das Neue Vorrang hat).", "einheit": ". Bordkarte", "wirkung_hinweis": "", "risiko_grund": "verändert nur den Mix der Übungskarten", "bereich_geschaetzt": false, "heutiger_wert": 6}'::jsonb, false, '99328197dc48a0702460842f6b91f579'),
    ('misch_ab_gelandet', 'wiederholung', 'Mischkarten', 'ja', 2, null, 'zahl', null, '1'::jsonb, '10'::jsonb, '1'::jsonb, '3'::jsonb, null, false, 'niedrig', 'sofort', '[]'::jsonb, '{"titel": "Mischkarten erst ab … gelandeten Etappen im Flug", "erklaerung": "Mischkarten erscheinen erst, wenn im aktuellen Flug so viele Etappen gelandet sind. 0: gleich von Anfang an. Höher: Mischkarten beginnen später.", "einheit": "Etappen", "wirkung_hinweis": "", "risiko_grund": "verändert nur, wann Mischkarten anfangen", "anmerkung": "0 erst erlaubt, wenn der ältere App-Pfad 0 verträgt.", "bereich_geschaetzt": false, "heutiger_wert": 3}'::jsonb, false, '705260890daa35e0a2ef57da987f242e'),
    ('fehlerkarten_an', 'wiederholung', 'Fehlerkarten', 'ja', 2, null, 'schalter3', 'zahl', '0'::jsonb, '2'::jsonb, '1'::jsonb, '1'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Fehler-Bordkarten bevorzugt wiederholen", "erklaerung": "An: Aufgaben, die das Kind falsch hatte, kommen in der Wiederholung und als Mischkarte bevorzugt wieder – bis es sie selbst richtig löst. „Nur Testkind“ zum Ausprobieren. Aus: wie bisher.", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "verändert die Auswahl der Wiederholungs- und Mischkarten für alle Kinder", "anmerkung": "Beim Einspielen war der Schalter 0 (aus); heute 1 (an).", "bereich_geschaetzt": false, "heutiger_wert": 1, "repo_standard": 0}'::jsonb, false, '8daaf2ae4f19b52e93450d50f8ab4ef8'),
    ('fehlerkarten_max', 'wiederholung', 'Fehlerkarten', 'ja', 2, null, 'zahl', null, '0'::jsonb, '6'::jsonb, '1'::jsonb, '3'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Fehlerkarte: höchstens … Mal hintereinander bevorzugt", "erklaerung": "Begrenzt die Serie nicht selbst gelöster Erstversuche, in der eine Aufgabe bevorzugt zurückkommt (nicht die Zahl der Anzeigen). 0: nie bevorzugt. Höher: hartnäckigeres Nachfassen, aber auch Frust.", "einheit": "Mal", "wirkung_hinweis": "", "risiko_grund": "zu hohe Werte lassen dieselbe schwere Aufgabe immer wiederkehren", "anmerkung": "Der Server erlaubt 0–20; die Seite 0–6.", "bereich_geschaetzt": false, "heutiger_wert": 3}'::jsonb, false, 'ecaf50d65ab58c75eb2a5b78e059b621'),
    ('wdh_sperre_lerntage', 'wiederholung', 'Innere Regeln', 'nein-innere-Regel', null, null, 'zahl', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '3'::jsonb, null, false, 'hoch', 'sofort', '[]'::jsonb, '{"titel": "Sperre für frisch beantwortete Aufgaben", "erklaerung": "Eine Aufgabe, die in den letzten Lerntagen beantwortet wurde, kommt nicht wieder (heute 3 Lerntage).", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "würde Wiederholung entwerten", "begruendung": "Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Sperrfrist: schützt davor, Antworten aus dem Kopf von gestern zu wiederholen.", "bereich_geschaetzt": false, "heutiger_wert": 3}'::jsonb, false, 'd0670f22689f94810ce20834cbfa2d4d'),
    ('misch_jede_stau', 'wiederholung', 'Innere Regeln', 'nein-innere-Regel', null, null, 'zahl', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '3'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Stau-Takt: Mischkarte jede n-te Bordkarte", "erklaerung": "Bei Wiederholungsstau kommt häufiger eine Mischkarte (heute jede 3.).", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "Stau-Abbau", "begruendung": "Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Stau-Takt.", "bereich_geschaetzt": false, "heutiger_wert": 3}'::jsonb, false, '42558d9f54bd3607cc02b6f3ccb97078'),
    ('misch_stau_ab', 'wiederholung', 'Innere Regeln', 'nein-innere-Regel', null, null, 'zahl', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '0'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Stau-Takt: ab wie viel Überhang Stau gilt", "erklaerung": "Ab welchem Überhang an fälligen Wiederholungen der Stau-Takt greift (heute 0).", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "Stau-Abbau", "begruendung": "Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Stau-Takt.", "bereich_geschaetzt": false, "heutiger_wert": 0}'::jsonb, false, 'a4eba2f5ded05623c705eda6c89d5d9d'),
    ('misch_ab_stau', 'wiederholung', 'Innere Regeln', 'nein-innere-Regel', null, null, 'zahl', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '0'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Stau-Takt: Mischkarten schon ab … gelandeten Etappen", "erklaerung": "Bei Stau beginnen Mischkarten früher (heute 0).", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "Stau-Abbau", "begruendung": "Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Stau-Takt.", "bereich_geschaetzt": false, "heutiger_wert": 0}'::jsonb, false, 'd4352bd68f0d682ed2aef5fc67a148ae'),
    ('wdh_erlass_direkt', 'wiederholung', 'Innere Regeln', 'nein-innere-Regel', null, null, 'zahl', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '2'::jsonb, null, false, 'hoch', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Erlass nach direkter Landung", "erklaerung": "Wie viele Wiederholungen nach direkter Landung und bestandener erster Wiederholung entfallen (heute 2).", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "Gelerntes würde zu früh nicht mehr wiederholt", "begruendung": "Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Erlass.", "bereich_geschaetzt": false, "heutiger_wert": 2}'::jsonb, false, '99ba284705db3fa29f0ba2fc7a1fc210'),
    ('wdh_erlass_sauber', 'wiederholung', 'Innere Regeln', 'nein-innere-Regel', null, null, 'zahl', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '1'::jsonb, null, false, 'hoch', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Erlass nach sauberer Landung", "erklaerung": "Wie viele Wiederholungen nach sauberer Landung entfallen (heute 1).", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "Gelerntes würde zu früh nicht mehr wiederholt", "begruendung": "Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Erlass.", "bereich_geschaetzt": false, "heutiger_wert": 1}'::jsonb, false, 'e0ae10e787d63edea2b6287d3d266d61'),
    ('wdh_erlass_sterne', 'wiederholung', 'Innere Regeln', 'nein-innere-Regel', null, null, 'schalter', 'zahl', 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '1'::jsonb, null, false, 'mittel', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Erlass: Sterne für erlassene Wiederholungen", "erklaerung": "Ob für erlassene Wiederholungen die Wiederholungs-Sterne gutgeschrieben werden (heute an).", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "Sternegerechtigkeit", "begruendung": "Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Teil des Erlasses; im Plan als „Vorschlag und Standard“ entschieden.", "bereich_geschaetzt": false, "heutiger_wert": 1}'::jsonb, false, '16f42a8d383b53e2e6b1b5a6c45b8e1f'),
    ('wdh_spruenge_max', 'wiederholung', 'Innere Regeln', 'nein-innere-Regel', null, null, 'zahl', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '2'::jsonb, null, false, 'hoch', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Erlass: Obergrenze übersprungener Wiederholungen", "erklaerung": "Wie viele Wiederholungen je Landung insgesamt übersprungen werden dürfen (heute 2).", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "Gelerntes würde zu früh nicht mehr wiederholt", "begruendung": "Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Erlass.", "bereich_geschaetzt": false, "heutiger_wert": 2}'::jsonb, false, 'd454e04b0131587bef8ed605dd792ec1'),
    ('fehlerkarten_pause_lerntage', 'wiederholung', 'Innere Regeln', 'nein-innere-Regel', null, null, 'zahl', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '2'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Fehlerkarten: Pause nach dem Fehler", "erklaerung": "Lerntage Pause, bevor eine Fehlerkarte wiederkehrt (heute 2). Die Sperre für frisch beantwortete Aufgaben gilt zusätzlich.", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "Abruf aus dem Gedächtnis", "begruendung": "Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Sperrfrist; läuft gemeinsam mit der Sperre „3 Lerntage“.", "bereich_geschaetzt": false, "heutiger_wert": 2}'::jsonb, false, '605d97fd79dff3f02fecce7fb96609a6'),
    ('nachtest_abstaende_lerntage', 'tests', null, 'spaeter', null, null, 'zahlenliste', null, '1'::jsonb, '365'::jsonb, '1'::jsonb, '[9999]'::jsonb, '9999'::jsonb, true, 'hoch', 'sofort', '[{"unterstuetzt": false, "art": "hart", "bedingung": "liste aufsteigend", "text": "Jeder Abstand mindestens so groß wie der vorige."}]'::jsonb, '{"titel": "Nachtest: Abstand in Lerntagen", "erklaerung": "Nach wie vielen Lerntagen ein Nachtest fällig wird: erster, zweiter, dritter Nachtest (danach gilt der letzte Abstand). Heute steht dort ein Wert (9999), der Nachtests praktisch abschaltet; üblich waren 10, 25 und 60.", "einheit": "Lerntage", "wirkung_hinweis": "Fälligkeit wird bei jedem Abruf neu gerechnet; schon abgeschlossene Flüge können sofort Nachtests fällig haben.", "risiko_grund": "von „praktisch aus“ auf 10/25/60 gestellt macht sehr viele Nachtests auf einmal fällig; der Aufgabenvorrat muss reichen", "anmerkung": "Bedeutung von 9999 = „aus“ ist aus dem Code abgeleitet (Fälligkeit ab 9999 Lerntagen), nicht ausdrücklich dokumentiert.", "begruendung": "Erste Fassung ohne diese Regel: heute steht der Wert auf „praktisch aus“ (9999); Einschalten macht auf einen Schlag viele Nachtests fällig (Entscheidung des Nutzers 3.12.2026).", "laenge_min": 1, "laenge_max": 3, "bereich_geschaetzt": true, "heutiger_wert": [9999], "repo_standard": [10, 25, 60]}'::jsonb, false, 'bb994cf14ecf50fdb033c587c7aa4b7c'),
    ('nachtest_wiederholung_lerntage', 'tests', null, 'ja', 2, null, 'zahl', null, '1'::jsonb, '14'::jsonb, '1'::jsonb, '3'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Nachtest wiederholen nach … Lerntagen", "erklaerung": "War ein Nachtest nicht bestanden, kommt die nächste Runde nach so vielen Lerntagen (ab der Korrektur). Kürzer: schnelleres Nachhaken; länger: mehr Zeit zum Üben. Wirkt praktisch nicht, solange Nachtests aus sind.", "einheit": "Lerntage", "wirkung_hinweis": "", "risiko_grund": "verschiebt Fälligkeiten bereits nicht bestandener Nachtests", "bereich_geschaetzt": false, "heutiger_wert": 3}'::jsonb, false, 'cf390ca32600e1b6968beb07944891f5'),
    ('nachtest_min_aufgaben', 'tests', null, 'ja', 2, null, 'zahl', null, '3'::jsonb, '10'::jsonb, '1'::jsonb, '5'::jsonb, null, false, 'mittel', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Nachtest: mindestens … Aufgaben je Flug", "erklaerung": "Zielwert für die Zahl der Nachtest-Aufgaben eines Flugs; sie wird auf die Pflicht-Etappen verteilt (aufgerundet, mindestens 1 je Etappe). Mehr: gründlicher, braucht mehr Aufgabenvorrat. Wirkt praktisch nicht, solange Nachtests aus sind.", "einheit": "Aufgaben", "wirkung_hinweis": "Die Anzahl wird beim Start einer Testsitzung festgelegt.", "risiko_grund": "mehr Aufgaben verbrauchen den Vorrat schneller („Vorrat erschöpft“)", "bereich_geschaetzt": false, "heutiger_wert": 5}'::jsonb, false, '8916f3ba657c1c37d8fdd2591451e163'),
    ('schwelle_gesichert', 'tests', null, 'spaeter', null, null, 'anteil', null, '0.5'::jsonb, '1.0'::jsonb, '0.05'::jsonb, '0.8'::jsonb, null, false, 'hoch', 'unklar', '[{"unterstuetzt": false, "art": "hart", "bedingung": "schwelle_rueckreise <= schwelle_gesichert - 0.05", "text": "Die Rückreise-Grenze muss mindestens 5 Prozentpunkte unter der Bestehensgrenze liegen."}]'::jsonb, '{"titel": "Test bestanden ab … % richtig", "erklaerung": "Ab diesem Anteil richtiger Antworten gilt eine Etappe nach dem Test als gesichert. Höher: strenger. (Bedeutung aus der früheren Entwurfsseite übernommen; im Repo nicht belegt.)", "einheit": "%", "wirkung_hinweis": "Die Auswertung steht nicht im Repo (Live-Datenbank).", "risiko_grund": "Schlüssel im Repo nicht gefunden, Auswirkung nicht belegt; entscheidet, ob Etappen gesichert gelten", "anmerkung": "Bereich 50–100 % in 5er-Schritten ist vom Nutzer für den Entwurf 2 festgelegt; Bedeutung und Wirkstelle sind unbelegt.", "begruendung": "Im Repo nicht gefunden; erst klären, wo die Schwelle wirkt (Entscheidung des Nutzers 3.12.2026).", "bereich_geschaetzt": false, "heutiger_wert": 0.8}'::jsonb, false, 'd43296837b115eebe5408a1c03c09d6c'),
    ('schwelle_rueckreise', 'tests', null, 'spaeter', null, null, 'anteil', null, '0.1'::jsonb, '0.95'::jsonb, '0.05'::jsonb, '0.6'::jsonb, null, false, 'hoch', 'unklar', '[{"unterstuetzt": false, "art": "hart", "bedingung": "schwelle_rueckreise <= schwelle_gesichert - 0.05", "text": "Mindestens 5 Prozentpunkte unter der Bestehensgrenze."}]'::jsonb, '{"titel": "Rückreise, wenn Test unter … % richtig", "erklaerung": "Liegt das Testergebnis unter diesem Anteil, muss das Kind zurück in die Übung („Rückreise“). Höher: öfter zurück. (Bedeutung aus der früheren Entwurfsseite übernommen; im Repo nicht belegt.)", "einheit": "%", "wirkung_hinweis": "Die Auswertung steht nicht im Repo (Live-Datenbank).", "risiko_grund": "Schlüssel im Repo nicht gefunden; schickt Kinder zurück in die Übung", "anmerkung": "Bereich 10–95 % ist vom Nutzer für den Entwurf 2 festgelegt; Bedeutung und Wirkstelle sind unbelegt.", "begruendung": "Im Repo nicht gefunden; erst klären, wo die Schwelle wirkt (Entscheidung des Nutzers 3.12.2026).", "bereich_geschaetzt": false, "heutiger_wert": 0.6}'::jsonb, false, '028ad74094960b2924dc0ff4bf59b357'),
    ('verstehen_test_an', 'tests', null, 'ja', 2, null, 'schalter3', 'zahl', '0'::jsonb, '2'::jsonb, '1'::jsonb, '1'::jsonb, null, false, 'mittel', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Tests mit Verstehens-Aufgaben", "erklaerung": "An: In Verstehens-Etappen zieht der Test die Verstehens-Aufgabe, und die Korrektur kommt in gleicher Art. „Nur Testkind“ zum Ausprobieren. Aus: wie bisher.", "einheit": "", "wirkung_hinweis": "Gilt für Testsitzungen, die ab jetzt gestartet werden.", "risiko_grund": "ändert, welche Aufgaben im Flugtest kommen", "anmerkung": "Beim Einspielen war der Schalter 0; heute 1.", "bereich_geschaetzt": false, "heutiger_wert": 1, "repo_standard": 0}'::jsonb, false, '3b04053995919b3a5b00033ddce8339c'),
    ('regel_version', 'tests', null, 'nein-technisch', null, null, 'zahl', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '1'::jsonb, null, false, 'mittel', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Regel-Version der Testsitzung", "erklaerung": "Versionsnummer, die jede neue Testsitzung zur Nachvollziehbarkeit mitschreibt.", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "Protokoll", "begruendung": "Technische Kennzahl (Protokoll), keine Lernregel; eine Änderung würde Testprotokolle verwirren.", "bereich_geschaetzt": false, "heutiger_wert": 1}'::jsonb, false, '23b6963a37c883fa5f6c5fb24fbe2b4b'),
    ('nachtest_folgerunden', 'tests', null, 'nein-technisch', null, null, 'text', null, 'null'::jsonb, 'null'::jsonb, 'null'::jsonb, '"letzter_abstand"'::jsonb, null, false, 'niedrig', 'unklar', '[]'::jsonb, '{"titel": "Nachtest: Abstand der Folgerunden", "erklaerung": "Textwert „letzter_abstand“; im Code gilt für weitere Runden schon fest der letzte Abstand der Liste.", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "kein bekannter Effekt", "begruendung": "Schlüssel wird im Repo nirgends gelesen; das Verhalten ist fest im Code. Keine bekannten weiteren Werte.", "bereich_geschaetzt": false, "heutiger_wert": "letzter_abstand"}'::jsonb, false, 'afa98c70519a70f19e0dd6803f5d4e70'),
    ('sterne_uebung_richtig', 'sterne', 'Üben und Wiederholen', 'ja', 1, null, 'zahl', null, '0'::jsonb, '50'::jsonb, '5'::jsonb, '10'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Übung richtig (erster Versuch, ohne Tipp)", "erklaerung": "Sterne für eine selbst richtig gelöste Übungsaufgabe. Höher: das Kind sammelt schneller.", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 10}'::jsonb, true, '6305e19871a0983f7732919c507c7ff1'),
    ('sterne_uebung_mit_hilfe', 'sterne', 'Üben und Wiederholen', 'ja', 1, null, 'zahl', null, '0'::jsonb, '50'::jsonb, '5'::jsonb, '5'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[{"links": "sterne_uebung_mit_hilfe", "links_tage": 0, "op": "<=", "rechts": "sterne_uebung_richtig", "rechts_tage": 0, "art": "weich", "bedingung": "sterne_uebung_mit_hilfe <= sterne_uebung_richtig", "text": "Mit Hilfe sollte nicht mehr bringen als selbst gelöst."}]'::jsonb, '{"titel": "Übung richtig mit Tipp oder im 2. Versuch", "erklaerung": "Sterne, wenn die Übung erst im zweiten Versuch oder mit Tipp richtig war.", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 5}'::jsonb, true, 'e0759199b9e391ccc48c5ccbe2dd6240'),
    ('sterne_wdh_richtig', 'sterne', 'Üben und Wiederholen', 'ja', 1, null, 'zahl', null, '0'::jsonb, '50'::jsonb, '5'::jsonb, '10'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Wiederholung bestanden", "erklaerung": "Sterne je bestandener Wiederholung.", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 10}'::jsonb, true, '736769e4ca0f79119dc3dc40c6bff2fb'),
    ('sterne_test_richtig', 'sterne', 'Tests und Knobeln', 'ja', 1, null, 'zahl', null, '0'::jsonb, '50'::jsonb, '5'::jsonb, '20'::jsonb, null, false, 'niedrig', 'sofort', '[]'::jsonb, '{"titel": "Testaufgabe richtig", "erklaerung": "Sterne je richtiger Testaufgabe.", "einheit": "Sterne", "wirkung_hinweis": "Gilt beim Testabschluss, auch für vorher gestartete Tests. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 20}'::jsonb, true, '10462fb387cd888751ef75772fdc4a9b'),
    ('sterne_bonus_richtig', 'sterne', 'Tests und Knobeln', 'ja', 1, null, 'zahl', null, '0'::jsonb, '100'::jsonb, '5'::jsonb, '30'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Knobel-Aufgabe richtig", "erklaerung": "Sterne für eine Knobel-Bordkarte, die im ersten Versuch richtig war (je Aufgabe einmal).", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 30}'::jsonb, true, '9025f869d26182361d975ebb5f4abab8'),
    ('sterne_landung_ohne_fehler', 'sterne', 'Landung einer Etappe', 'ja', 1, null, 'zahl', null, '0'::jsonb, '200'::jsonb, '5'::jsonb, '80'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[{"links": "sterne_landung_ohne_fehler", "links_tage": 0, "op": ">=", "rechts": "sterne_landung_wenig_fehler", "rechts_tage": 0, "art": "weich", "bedingung": "sterne_landung_ohne_fehler >= sterne_landung_wenig_fehler", "text": "Ohne Fehler sollte nicht weniger bringen als mit wenigen."}]'::jsonb, '{"titel": "Landung ohne Fehler", "erklaerung": "Landungs-Bonus ohne Fehler.", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 80}'::jsonb, true, 'cbd0f34e2eaa56bf5a639d468acc7717'),
    ('sterne_landung_wenig_fehler', 'sterne', 'Landung einer Etappe', 'ja', 1, null, 'zahl', null, '0'::jsonb, '150'::jsonb, '5'::jsonb, '40'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[{"links": "sterne_landung_wenig_fehler", "links_tage": 0, "op": ">=", "rechts": "sterne_landung_sonst", "rechts_tage": 0, "art": "weich", "bedingung": "sterne_landung_wenig_fehler >= sterne_landung_sonst", "text": "Wenige Fehler sollten nicht weniger bringen als viele."}]'::jsonb, '{"titel": "Landung mit wenigen Fehlern", "erklaerung": "Landungs-Bonus mit 1 bis „wenig Fehler“-Grenze Fehlern.", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 40}'::jsonb, true, 'afac609c5fbfc344a67dd26f4a69a08c'),
    ('sterne_landung_sonst', 'sterne', 'Landung einer Etappe', 'ja', 1, null, 'zahl', null, '0'::jsonb, '100'::jsonb, '5'::jsonb, '10'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Landung sonst", "erklaerung": "Landungs-Bonus bei mehr Fehlern.", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 10}'::jsonb, true, '37658690d73dccd576699e77473d1844'),
    ('sterne_etappe_abgelegt', 'sterne', 'Ablegen und Abschließen', 'ja', 1, null, 'zahl', null, '0'::jsonb, '100'::jsonb, '5'::jsonb, '30'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Etappe abgelegt", "erklaerung": "Sterne, wenn eine Etappe nach den Wiederholungen abgelegt wird.", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 30}'::jsonb, true, '0387c9067ca49f562f69081e97e0bdc2'),
    ('sterne_flug_abgelegt', 'sterne', 'Ablegen und Abschließen', 'ja', 1, null, 'zahl', null, '0'::jsonb, '250'::jsonb, '5'::jsonb, '100'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Flug abgelegt", "erklaerung": "Sterne, wenn alle Etappen eines Flugs abgelegt sind.", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 100}'::jsonb, true, 'fd79ca373a9c2b14dc8c9facde356f5a'),
    ('sterne_ort_geschafft', 'sterne', 'Ablegen und Abschließen', 'ja', 1, null, 'zahl', null, '0'::jsonb, '250'::jsonb, '5'::jsonb, '100'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Ort geschafft", "erklaerung": "Sterne, wenn der letzte Flug eines Orts geschafft ist (einmal je Ort).", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 100}'::jsonb, true, '3ebbf6208d1d83080bfc686d2d8d6ab8'),
    ('sterne_expedition_geschafft', 'sterne', 'Expedition', 'ja', 1, null, 'zahl', null, '0'::jsonb, '300'::jsonb, '5'::jsonb, '150'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[]'::jsonb, '{"titel": "Expedition geschafft", "erklaerung": "Sterne, wenn alle Teile einer Expedition erledigt sind.", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 150}'::jsonb, true, '323c0265e513241e21070597df114a6e'),
    ('sterne_expedition_fehlerfrei', 'sterne', 'Expedition', 'ja', 1, null, 'zahl', null, '0'::jsonb, '300'::jsonb, '5'::jsonb, '200'::jsonb, null, false, 'niedrig', 'nur neue Fälle', '[{"links": "sterne_expedition_fehlerfrei", "links_tage": 0, "op": ">=", "rechts": "sterne_expedition_geschafft", "rechts_tage": 0, "art": "weich", "bedingung": "sterne_expedition_fehlerfrei >= sterne_expedition_geschafft", "text": "Fehlerfrei sollte nicht weniger bringen."}]'::jsonb, '{"titel": "Expedition fehlerfrei", "erklaerung": "Sterne, wenn jeder Teil im ersten Versuch ohne Tipp richtig war (statt „geschafft“).", "einheit": "Sterne", "wirkung_hinweis": "Bereits gebuchte Sterne bleiben. Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.", "risiko_grund": "ändert nur künftig vergebene Sterne", "bereich_geschaetzt": false, "heutiger_wert": 200}'::jsonb, true, '5d1edcd247c0ef62e7ab39f6cba9d32e'),
    ('advent_aktiv', 'advent', null, 'ja', 3, null, 'schalter3', 'zahl', '0'::jsonb, '2'::jsonb, '1'::jsonb, '1'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Adventskalender", "erklaerung": "Aus: der Kalender ist nicht aktiv und bucht nichts. An: alle Kinder sehen ihn. „Nur Testkind“ zum Ausprobieren.", "einheit": "", "wirkung_hinweis": "Der Kalender liest die Einstellung bei jedem Aufruf.", "risiko_grund": "Abschalten verbirgt den Kalender; geöffnete Türchen und Gutscheine gehen dabei nicht verloren, sind aber nicht sichtbar", "anmerkung": "Beim Einspielen war der Kalender aus (0).", "stufe_grund": "Erst mit den Saisonregeln für den Advent (Start fest, Enddaten nur verlängern).", "bereich_geschaetzt": false, "heutiger_wert": 1, "repo_standard": 0}'::jsonb, false, 'e872ebae0ba4e408953dc99c8a31b330'),
    ('advent_start', 'advent', null, 'nein-gesperrt', null, null, 'datum', null, 'null'::jsonb, 'null'::jsonb, '1'::jsonb, '"2026-12-01"'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Erstes Türchen ab", "erklaerung": "Ab diesem Tag (Ortszeit des Kindes) ist Türchen 1 fällig, Türchen n ab Start + n − 1. Später: alles verschiebt sich.", "einheit": "Tag", "wirkung_hinweis": "Verschiebt die Fälligkeit aller Türchen; was mit schon geöffneten Türchen passiert, ist nicht geprüft.", "risiko_grund": "verschiebt die Fälligkeit aller Türchen", "begruendung": "In der laufenden Saison fest (1.12.2026, gesperrt); Verschieben würde die Fälligkeit aller Türchen ändern (laut Gegenprüfung 1403).", "bereich_geschaetzt": false, "heutiger_wert": "2026-12-01"}'::jsonb, false, '100063a5c26e88fa61dd93cd5fadac59'),
    ('advent_nachholen_bis', 'advent', null, 'ja', 3, 'advent_ende', 'datum', null, '"2027-01-06"'::jsonb, '"2027-01-30"'::jsonb, '1'::jsonb, '"2027-01-06"'::jsonb, null, false, 'hoch', 'sofort', '[{"links": "advent_start", "links_tage": 23, "op": "<=", "rechts": "advent_nachholen_bis", "rechts_tage": 0, "art": "hart", "bedingung": "advent_start + 23 Tage <= advent_nachholen_bis", "text": "Mindestens 23 Tage nach dem Start."}, {"links": "advent_nachholen_bis", "links_tage": 0, "op": "<=", "rechts": "advent_start", "rechts_tage": 60, "art": "hart", "bedingung": "advent_nachholen_bis <= advent_start + 60 Tage", "text": "Höchstens 60 Tage nach dem Start."}, {"links": "advent_nachholen_bis", "links_tage": 0, "op": "<=", "rechts": "advent_sichtbar_bis", "rechts_tage": 0, "art": "hart", "bedingung": "advent_nachholen_bis <= advent_sichtbar_bis", "text": "Nicht nach „Kalender sichtbar bis“."}]'::jsonb, '{"titel": "Türchen nachholen bis (einschließlich)", "erklaerung": "Bis zu diesem Tag gehen Türchen auf oder können nachgeholt werden; danach verfallen geschlossene. Früher: das Kind hat weniger Zeit zum Nachholen.", "einheit": "Tag", "wirkung_hinweis": "Nach Beginn der Saison nur verlängern, nicht verkürzen.", "risiko_grund": "Ein früheres Datum lässt geschlossene Türchen verfallen – das ist nicht umkehrbar", "stufe_grund": "Erst mit den Saisonregeln für den Advent (Start fest, Enddaten nur verlängern).", "nur_verlaengern": true, "bereich_geschaetzt": false, "heutiger_wert": "2027-01-06"}'::jsonb, false, '1e7ba37fac40a0aef7e63e3ac0dbf164'),
    ('advent_sichtbar_bis', 'advent', null, 'ja', 3, 'advent_ende', 'datum', null, '"2027-01-06"'::jsonb, '"2027-03-31"'::jsonb, '1'::jsonb, '"2027-01-06"'::jsonb, null, false, 'niedrig', 'sofort', '[{"links": "advent_nachholen_bis", "links_tage": 0, "op": "<=", "rechts": "advent_sichtbar_bis", "rechts_tage": 0, "art": "hart", "bedingung": "advent_nachholen_bis <= advent_sichtbar_bis", "text": "Nicht vor dem Nachhol-Ende."}]'::jsonb, '{"titel": "Kalender sichtbar bis (einschließlich)", "erklaerung": "Bis zu diesem Tag ist der Kalender zu sehen; danach nur noch „Meine Gutscheine“, solange einer offen ist.", "einheit": "Tag", "wirkung_hinweis": "Nach Beginn der Saison nur verlängern, nicht verkürzen.", "risiko_grund": "ändert nur, wie lange der Kalender zu sehen ist", "stufe_grund": "Erst mit den Saisonregeln für den Advent (Start fest, Enddaten nur verlängern).", "nur_verlaengern": true, "bereich_geschaetzt": false, "heutiger_wert": "2027-01-06"}'::jsonb, false, 'bb04ff28cf67bac5f63640a423648461'),
    ('advent_max_pro_tag', 'advent', null, 'ja', 3, null, 'zahl', null, '1'::jsonb, '5'::jsonb, '1'::jsonb, '2'::jsonb, null, false, 'niedrig', 'sofort', '[]'::jsonb, '{"titel": "Türchen je Kind und Tag: höchstens …", "erklaerung": "So viele Türchen kann ein Kind an einem Tag öffnen (je Türchen eine eigene Etappe). Höher: Nachholen geht schneller, mehr Lernlast an einem Tag.", "einheit": "Türchen", "wirkung_hinweis": "Senken wirkt frühestens am nächsten Ortstag des Kindes.", "risiko_grund": "begrenzt nur die Tageslast", "anmerkung": "Der Server erlaubt 1–24; 1–5 ist vom Nutzer für Entwurf 2 festgelegt.", "stufe_grund": "Erst mit den Saisonregeln für den Advent (Start fest, Enddaten nur verlängern).", "bereich_geschaetzt": false, "heutiger_wert": 2}'::jsonb, false, 'fffe0bd0c04751565b6e19e9073ed658'),
    ('advent_tausch', 'advent', null, 'ja', 3, null, 'schalter', 'zahl', '0'::jsonb, '1'::jsonb, '1'::jsonb, '1'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Tauschkarte", "erklaerung": "An: Ein Kind kann Gutscheine mit dem Geschwister tauschen, ohne dessen Zustimmung. Aus: kein Tausch.", "einheit": "", "wirkung_hinweis": "", "risiko_grund": "Tausch ohne Zustimmung des Geschwisters; schon getauschte Gutscheine bleiben getauscht", "anmerkung": "Beim Einspielen war der Tausch aus (0).", "stufe_grund": "Erst mit den Saisonregeln für den Advent (Start fest, Enddaten nur verlängern).", "bereich_geschaetzt": false, "heutiger_wert": 1, "repo_standard": 0}'::jsonb, false, '3e2665fd4eb18b401446bb349e087e80');
    -- Revision 0 = heutiger Stand von schule.regel
    update schule.regel_katalog k set revision_wert = (select jsonb_build_object('w', rg.wert) from schule.regel rg where rg.schluessel = k.schluessel);
    v_kurz := 'eingespielt';
  end if;
  -- Selbstprüfung
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_berechtigt(text)')) is distinct from '0e88595d0336305a8429e4b7c84dbfd5'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_wert_fehler(schule.regel_katalog, jsonb)')) is distinct from '4cedba60620ab4cd457ff20983148d95'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_revision(schule.regel_katalog, jsonb)')) is distinct from '597aca1634ccf117d67db278f3af5d7a'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()')) is distinct from '86a9d53e08309566910e47ff728c3084'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_setzen(bigint, text, jsonb)')) is distinct from '5a7a780922964dde695b7598cee0c1cc'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('api.schule_einstellungen_lesen(text, jsonb)')) is distinct from 'c9e3ebd4024e185a33644f2a46e32aa0'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('api.schule_einstellungen_setzen(text, jsonb)')) is distinct from 'eeac2ad25bbfc1a84cf1955d135e498a'
     or (select count(*) from schule.regel_katalog) <> 64
     or (select array_agg(k.schluessel order by k.schluessel) from schule.regel_katalog k where k.schreibbar) is distinct from
        (select array_agg(x order by x) from unnest(array['cockpit_fehler', 'cockpit_lerntage', 'sterne_uebung_richtig', 'sterne_uebung_mit_hilfe', 'sterne_wdh_richtig', 'sterne_test_richtig', 'sterne_bonus_richtig', 'sterne_landung_ohne_fehler', 'sterne_landung_wenig_fehler', 'sterne_landung_sonst', 'sterne_etappe_abgelegt', 'sterne_flug_abgelegt', 'sterne_ort_geschafft', 'sterne_expedition_geschafft', 'sterne_expedition_fehlerfrei']) x)
     or (select md5(string_agg(k.schluessel || ':' || k.stand_md5, '' order by k.schluessel)) from schule.regel_katalog k) is distinct from '324877cfac7b887dfba1050729462064'
     or (select jsonb_object_agg(rg.schluessel, rg.wert) from schule.regel rg) is distinct from v_vor then
    raise exception 'EINST-S1 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  -- jeder schreibbare Schlüssel steht in schule.regel und hat einen Wert, den der Katalog erlaubt
  for r in select k.schluessel, schule.einst_wert_fehler(k, x.wert) f, x.schluessel is null fehlt from schule.regel_katalog k left join schule.regel x on x.schluessel = k.schluessel
            where k.schreibbar loop
    if r.fehlt or r.f is not null then fehler := fehler || format('%s: %s', r.schluessel, case when r.fehlt then 'fehlt in schule.regel' else r.f end); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'EINST-S1 ABBRUCH – nichts geändert: heutige Werte passen nicht zum Katalog: %', array_to_string(fehler, '; '); end if;
  v_kurz := format('%s; Katalog %s (schreibbar %s); nicht in schule.regel: %s; berechtigt-Logins: %s', v_kurz, (select count(*) from schule.regel_katalog),
                   (select count(*) from schule.regel_katalog k where k.schreibbar),
                   (select count(*) from schule.regel_katalog k where not exists (select 1 from schule.regel x where x.schluessel = k.schluessel)),
                   (select count(*) from schule.lern_login g where g.aktiv and g.rolle in ('eltern', 'lehrer') and g.lernender_id is null));

  -- nur Probe: an den echten Werten (Untertransaktion je Schritt nicht nötig: das Ende rollt alles zurück)
  v_kv := (select jsonb_object_agg(k.schluessel, k.revision) from schule.regel_katalog k);
  for r in select k.*, x.wert from schule.regel_katalog k join schule.regel x on x.schluessel = k.schluessel where k.schreibbar order by k.schluessel loop
    v_rev := schule.einst_revision((select k2 from schule.regel_katalog k2 where k2.schluessel = r.schluessel), jsonb_build_object('w', r.wert));
    -- B = ein Schritt höher, am oberen Rand ein Schritt tiefer
    v_neu := to_jsonb(case when (r.wert #>> '{}')::numeric + (r.schritt #>> '{}')::numeric <= (r.max #>> '{}')::numeric
                           then (r.wert #>> '{}')::numeric + (r.schritt #>> '{}')::numeric else (r.wert #>> '{}')::numeric - (r.schritt #>> '{}')::numeric end);
    v_id := 'probe-a-' || r.schluessel;
    v_x := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', v_id, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.schluessel, 'wert', v_neu, 'revision', v_rev))));
    if not (v_x->>'ok')::boolean or (select x.wert from schule.regel x where x.schluessel = r.schluessel) <> v_neu then v_nicht := v_nicht || ('setzen ' || r.schluessel); continue; end if;
    -- Wiederholung: gleiche Antwort, nichts geändert; andere Nutzlast mit gleicher Nummer: abgelehnt
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', v_id, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.schluessel, 'wert', v_neu, 'revision', v_rev))));
    if not coalesce((v_y->>'wiederholt')::boolean, false) or (v_y - 'geaendert' - 'wiederholt') <> (v_x - 'geaendert') then v_nicht := v_nicht || ('wiederholt ' || r.schluessel); end if;
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', v_id, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.schluessel, 'wert', r.wert, 'revision', v_rev + 1))));
    if v_y->'fehler'->0->>'code' is distinct from 'EINST_ANFRAGE_ANDERS' then v_nicht := v_nicht || ('andere Nutzlast ' || r.schluessel); end if;
    -- alte Revision: abgelehnt (Stand veraltet); zurück auf A mit neuer Revision
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-c-' || r.schluessel, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.schluessel, 'wert', r.wert, 'revision', v_rev))));
    if v_y->'fehler'->0->>'code' is distinct from 'EINST_STAND_VERALTET' then v_nicht := v_nicht || ('veraltet ' || r.schluessel); end if;
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-b-' || r.schluessel, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.schluessel, 'wert', r.wert, 'revision', v_rev + 1))));
    if not (v_y->>'ok')::boolean or (select x.wert from schule.regel x where x.schluessel = r.schluessel) <> r.wert or (v_y->'aenderungen'->0->>'revision')::int <> v_rev + 2 then
      v_nicht := v_nicht || ('zurück ' || r.schluessel); else v_ok := v_ok + 1; end if;
  end loop;
  -- Ablehnungen: falscher Typ, Schritt, Bereich, unbekannt, gesperrt, nicht freigegebene Stufe, null
  for r in select * from (values ('cockpit_fehler', '"2"'::jsonb, 'EINST_TYP'), ('cockpit_fehler', '2.5'::jsonb, 'EINST_GANZZAHL'), ('sterne_wdh_richtig', '7'::jsonb, 'EINST_SCHRITT'),
                              ('cockpit_lerntage', '61'::jsonb, 'EINST_BEREICH'), ('gibt_es_nicht', '1'::jsonb, 'EINST_UNBEKANNT'), ('stufe3_nicht_schwer_an', '1'::jsonb, 'EINST_GESPERRT'),
                              ('misch_jede', '4'::jsonb, 'EINST_STUFE_NICHT_FREIGEGEBEN'), ('cockpit_fehler', 'null'::jsonb, 'EINST_NULL_NICHT_ERLAUBT')) q(s, w, c) loop
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-f-' || r.s || '-' || r.c, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.s, 'wert', r.w, 'revision', 0))));
    if v_y->'fehler'->0->>'code' is distinct from r.c then v_nicht := v_nicht || format('Ablehnung %s %s: %s', r.s, r.c, coalesce(v_y->'fehler'->0->>'code', 'angenommen')); end if;
  end loop;
  -- Berechtigung: ohne gültigen Zugang keine Antwort
  begin
    perform api.schule_einstellungen_lesen('probe-kein-zugang', '{}'::jsonb);
    v_nicht := v_nicht || text 'ohne Zugang gelesen';
  exception when others then null;
  end;
  -- lesen
  v_x := schule.einst_lesen();
  if jsonb_array_length(v_x->'regeln') <> (select count(*) from schule.regel_katalog k where k.einstellbar in ('ja', 'nein-gesperrt')) or v_x->'freigegeben_stufen' <> '[1]'::jsonb
     or jsonb_array_length(v_x->'verlauf') = 0 then v_nicht := v_nicht || text 'lesen'; end if;
  -- am Ende: Werte unverändert, Revisionen je Schlüssel +2
  if (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x) is distinct from v_vor then v_nicht := v_nicht || text 'Werte nicht wie vorher'; end if;
  if exists (select 1 from schule.regel_katalog k where k.schreibbar and k.revision <> (v_kv->>k.schluessel)::int + 2) then v_nicht := v_nicht || text 'Revisionen'; end if;
  v_kurz := v_kurz || format('; A>B>A %s/%s, Protokoll %s Zeilen', v_ok, (select count(*) from schule.regel_katalog k where k.schreibbar), (select count(*) from schule.regel_protokoll));
  raise exception '%', left(format('EINST-S1 PROBELAUF %s – %s – ALLES zurückgerollt',
    case when cardinality(v_nicht) = 0 then 'bestanden' else 'NICHT vollständig (' || array_to_string(v_nicht, ', ') || ')' end, v_kurz), 595);
end $e1s$;
