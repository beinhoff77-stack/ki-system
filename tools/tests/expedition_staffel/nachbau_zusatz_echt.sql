-- Nachbau-Ergaenzung (lokales PostgreSQL, NICHTS davon laeuft auf der echten Datenbank): Voraussetzungen, damit zusatz_geschafft_buchen im Nachweis WIRKLICH bucht.
-- Texte aus den Migrationen des Repos (supabase/migrations/20261114_w150_jahrgang_plan_inhalte.sql, 20261126_zp_s_zusatz_plan.sql) und tools/tests/np_runde_live/thema_einheit.sql.
-- NICHT gegen die echte Datenbank per md5 geprueft (das geschah nur fuer die Funktionen in nachbau_kette_echt.sql und nachbau_reise_karte_echt.sql).
-- Ersetzt die Stand-ins ist_plan, thema_einheit, zusatz_gelandet; neu: etappen_alle, zusatz_geschafft, flug_erstabschluss. Weiter Stand-in: ort_stand (leer: Ort wird nicht auf fertig gesetzt), sterne_regel (100), kind_gruppe.
set search_path = '';
alter table schule.route add column if not exists geaendert_von text;
create or replace function schule.ist_plan(r schule.route) returns boolean
language sql immutable as $$ select r.art = 'normal' and r.status <> 'entfernt' and coalesce(r.geaendert_von, '') not in ('claude', 'system') $$;
create or replace function schule.thema_einheit(p_t bigint) returns bigint language sql stable set search_path to '' as $$
  select e.id from schule.einheit e where e.thema_id = p_t and e.status in ('geprueft', 'freigegeben') order by e.version desc limit 1; $$;
create or replace function schule.etappen_alle(p_e bigint)
 returns text[] language sql stable set search_path to ''
as $$ select array(select x->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where e.id = p_e) $$;
create or replace function schule.zusatz_gelandet(p_l bigint, p_e bigint)
 returns boolean language sql stable set search_path to ''
as $$
  select cardinality(schule.etappen_alle(p_e)) > 0
     and not exists (select 1 from unnest(schule.etappen_alle(p_e)) x
                      where not exists (select 1 from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = p_e and k.lernziel = x
                                                                            and k.sitzt and k.gesetzt_am is null));
$$;
create table if not exists schule.zusatz_geschafft (
  lernender_id bigint not null, thema_id bigint not null, einheit_id bigint not null, block_id bigint not null, sterne integer not null,
  am timestamptz not null default now(), primary key (lernender_id, thema_id));
create table if not exists schule.flug_erstabschluss (lernender_id bigint not null, einheit_id bigint not null, sitzung_id bigint, am timestamptz not null default now(),
  primary key (lernender_id, einheit_id));
