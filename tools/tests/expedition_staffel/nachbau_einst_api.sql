-- Nachbau der api-Hülle der Einstellungsseite (Lern-Anmeldung als Eltern ohne Kindbindung) mit den echten Funktionsquellen, nur gelesen aus der echten Datenbank.
-- NICHT nachgebaut: der Weg über Council-Zugänge (App-Sitzung: council.zugaenge, council.zugang) – dort läuft nur die Lern-Anmeldung.
alter table schule.lernender add column if not exists aktiv boolean not null default true;
create table schule.lern_login (id bigint primary key, name text not null, rolle text not null, lernender_id bigint, code_hash text not null default 'x', aktiv boolean not null default true, angelegt_am timestamptz not null default now(), angelegt_von text, zuletzt timestamptz);
create table schule.lern_sitzung (token_hash text not null, login_id bigint not null, erstellt_am timestamptz not null default now(), laeuft_ab timestamptz not null, zuletzt timestamptz not null default now());
CREATE OR REPLACE FUNCTION schule.ist_lern(p_schluessel text)
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
AS $function$ select coalesce(left(p_schluessel, 5) = 'lern:', false) $function$;
CREATE OR REPLACE FUNCTION schule.lern_ich(p_schluessel text)
 RETURNS TABLE(login_id bigint, rolle text, lernender_id bigint, name text)
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if p_schluessel is null or left(p_schluessel, 5) <> 'lern:' then return; end if;
  return query select l.id, l.rolle, l.lernender_id, l.name
    from schule.lern_sitzung s join schule.lern_login l on l.id = s.login_id
   where s.token_hash = substr(p_schluessel, 6) and s.laeuft_ab > now() and l.aktiv;
  if not found then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if;
end $function$;
CREATE OR REPLACE FUNCTION schule.ist_leiter(p_schluessel text)
 RETURNS boolean
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if schule.ist_lern(p_schluessel) then
    return exists (select 1 from schule.lern_ich(p_schluessel) i where i.rolle in ('eltern','lehrer'));
  end if;
  return exists (select 1 from council.zugaenge z where z.schluessel_hash = p_schluessel and z.aktiv and 'leiten' = any(z.rechte));
end $function$;
CREATE OR REPLACE FUNCTION schule.sieht(p_schluessel text, p_lernender bigint)
 RETURNS boolean
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_tn bigint;
begin
  if schule.ist_lern(p_schluessel) then
    return exists (select 1 from schule.lern_ich(p_schluessel) i where i.rolle in ('eltern','lehrer') or i.lernender_id = p_lernender);
  end if;
  v_tn := council.zugang(p_schluessel, 'teilnehmen');
  return schule.ist_leiter(p_schluessel) or exists (select 1 from schule.zugang g where g.lernender_id = p_lernender and g.nutzer_ref = 'tn:' || v_tn);
end $function$;
CREATE OR REPLACE FUNCTION schule.wer_tn(p_schluessel text)
 RETURNS bigint
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v bigint;
begin
  if schule.ist_lern(p_schluessel) then select -i.login_id into v from schule.lern_ich(p_schluessel) i; return v; end if;
  return council.zugang(p_schluessel, 'teilnehmen');
end $function$;
CREATE OR REPLACE FUNCTION schule.ww_von(p_schluessel text)
 RETURNS text
 LANGUAGE sql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
  select coalesce((select i.rolle || ':' || i.name from schule.lern_ich(p_schluessel) i where schule.ist_lern(p_schluessel)), 'eltern:App');
$function$;
CREATE OR REPLACE FUNCTION schule.einst_berechtigt(p_schluessel text)
 RETURNS boolean
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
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
end $function$;
create schema if not exists api;
CREATE OR REPLACE FUNCTION api.schule_einstellungen_setzen(p_schluessel text, p_daten jsonb DEFAULT NULL::jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
begin
  perform schule.wer_tn(p_schluessel);   -- angemeldet? (sonst Ausnahme „Nicht angemeldet“)
  if not schule.einst_berechtigt(p_schluessel) then
    raise exception 'EINST_NICHT_BERECHTIGT: Nur Eltern/Lehrer mit Zuständigkeit für alle Kinder' using errcode = 'P0001'; end if;
  return schule.einst_setzen(schule.wer_tn(p_schluessel), schule.ww_von(p_schluessel), coalesce(p_daten, '{}'::jsonb));
end $function$;
CREATE OR REPLACE FUNCTION api.schule_einstellungen_lesen(p_schluessel text, p_daten jsonb DEFAULT NULL::jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
begin
  perform schule.wer_tn(p_schluessel);   -- angemeldet? (sonst Ausnahme „Nicht angemeldet“)
  if not schule.einst_berechtigt(p_schluessel) then
    raise exception 'EINST_NICHT_BERECHTIGT: Nur Eltern/Lehrer mit Zuständigkeit für alle Kinder' using errcode = 'P0001'; end if;
  return schule.einst_lesen();
end $function$;
