-- UEB-S3 – Überblick: Lesefeld `arten` „Aufgaben nach Art“ (Probelauf – rollt am Ende ALLES zurück). Setzt UEB-S1 und UEB-S2 voraus.
-- Erzeugt von tools/tests/ueb_s3_einspielen.py – nicht von Hand ändern. Test: tools/tests/ueb_s3_test.py. Format: inhalte/plan/ueberblick-arten-entwurf.md.
-- Neu (nur lesen, jit off): schule.ueb_s3_arten(bigint) (md5 86807d646fccd17b61a73d7ad348b2a2).
-- Ersetzt GENAU EINE Funktion: schule.ueb_s2_karte(boolean, bigint) – md5(prosrc) 01baa1452615f2fe81d0d07d087f1fee (UEB-S2, live) -> 025e647b8302488e39404a3fea958f35 (hängt `arten` an die Leiter-Antwort).
-- api.schule_reise_karte, schule.ueb_s1_karte, schule.reise_karte, alle übrigen ueb_s1_*/ueb_s2_*-Funktionen, schreibende Funktionen, Regeln, Tabellen und Edge bleiben unberührt. Kein Index.
-- MD5 IN DIESEM PAKET = md5(prosrc) (Quelltext zwischen den Dollarzeichen), NICHT md5(pg_get_functiondef) (mit Kopf; live für ueb_s2_karte 14411503b458862d535b2325cb9afdb3).
-- Weiche: ueb_s2_karte ALT -> einbauen; NEU (und ueb_s3_arten im Stand) -> nichts; sonst Abbruch ohne Änderung. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Kein DROP, kein DELETE, kein Trigger, keine Daten geändert.
do $ub3$
declare fehler text[] := '{}'; d text; r record; zk text; za text; v_kurz text := ''; v_k0 text; v_f0 text; v_api0 text; v_vor jsonb := '{}'::jsonb; v_n jsonb; v_a jsonb; v_kind jsonb; v_e jsonb; v_g jsonb;
  v_ue int; v_ae int; v_ar jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array['schule.ueb_s2_karte(boolean, bigint)', 'schule.ueb_s1_karte(boolean, bigint)', 'schule.reise_karte(bigint)', 'api.schule_reise_karte(text, jsonb)'] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if exists (select 1 from (values ('versuch', 'lernender_id'), ('versuch', 'aufgabe_id'), ('versuch', 'testsitzung_id'), ('versuch', 'richtig'), ('versuch', 'misch'), ('aufgabe', 'id'), ('aufgabe', 'pool'), ('aufgabe', 'stufe'), ('karte_stand', 'lernender_id'), ('karte_stand', 'wdh_fragen'), ('regel_protokoll', 'schluessel'), ('regel_protokoll', 'am'), ('regel_protokoll', 'neu')) c(t, s)
              where not exists (select 1 from information_schema.columns x where x.table_schema = 'schule' and x.table_name = c.t and x.column_name = c.s)) then
    fehler := fehler || text 'Voraussetzung fehlt: Spalten in versuch/aufgabe/karte_stand/regel_protokoll'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  zk := case when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')) = '01baa1452615f2fe81d0d07d087f1fee' then 'alt'
             when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')) = '025e647b8302488e39404a3fea958f35' then 'neu' else 'sonst' end;
  if zk = 'sonst' then fehler := fehler || text 'schule.ueb_s2_karte(boolean, bigint) weder im UEB-S2-Stand (live) noch im UEB-S3-Stand'; end if;
  za := case when to_regprocedure('schule.ueb_s3_arten(bigint)') is null then 'fehlt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s3_arten(bigint)')) = '86807d646fccd17b61a73d7ad348b2a2' then 'neu' else 'sonst' end;
  if za = 'sonst' then fehler := fehler || text 'schule.ueb_s3_arten(bigint) vorhanden, aber nicht im geprüften Stand'; end if;
  if zk = 'neu' and za <> 'neu' then fehler := fehler || text 'schule.ueb_s2_karte(boolean, bigint) umgestellt, aber ueb_s3_arten fehlt'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  v_api0 := md5(pg_get_functiondef(to_regprocedure('api.schule_reise_karte(text, jsonb)')));
  v_k0 := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')); v_f0 := md5(pg_get_functiondef(to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')));
  -- Antworten (Leiter-Ansicht) aller aktiven Kinder VOR der Änderung merken, wenn ueb_s2_karte noch im alten Stand ist
  if zk = 'alt' then
    for r in select l.id from schule.lernender l where l.aktiv order by l.id loop v_vor := v_vor || jsonb_build_object(r.id::text, schule.ueb_s2_karte(true, r.id)); end loop;
  end if;
  if zk = 'neu' then v_kurz := 'schon eingespielt, nichts geändert';
  else
    v_kurz := 'eingespielt';
    execute $ux$create or replace function schule.ueb_s3_arten(p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- UEB-S3: Aufgaben nach Art für ein Kind (Überblick, nur Eltern/Lehrer; reines Lesen). Antwort: Liste in fester Reihenfolge
--   etappe, bonus, wdh_a, wdh_b, wdh_c, wdh_d, wdh_e, misch, test, gesamt; je Zeile {art, aufgaben, falsch, stufe_mittel}, bei wdh_* zusätzlich seit (JJJJ-MM-TT).
-- Zählweise: jede Antwort (jede Zeile in schule.versuch des Kindes, auch Zweitversuche) zählt einzeln; Fehler = versuch.richtig ist falsch (richtig mit Tipp ist KEIN Fehler);
--   stufe_mittel = Durchschnitt aufgabe.stufe (1 bis 3), null wo nicht ermittelbar (keine Antworten oder keine Stufe).
--   gesamt  = alle Antworten des Kindes, direkt gezählt (Zeitraum: seit Beginn der Aufzeichnung).
--   test    = versuch.testsitzung_id gesetzt (Flugtest- und Korrekturaufgaben).
--   bonus   = ohne Test, aufgabe.pool = 'bonus'.
--   misch   = ohne Test, versuch.misch wahr (Hinweiszeile, im Zähler der Wiederholungen schon enthalten; NICHT zusätzlich in Summen).
--   wdh_a..e = AUSSCHLIESSLICH der Zähler karte_stand.wdh_fragen (WDH-R2; je Buchstabe richtig/falsch/tipp), über alle Karten des Kindes summiert; aufgaben = richtig + falsch + tipp,
--             falsch = falsch, stufe_mittel immer null (der Zähler kennt die Stufe nicht); seit = Datum, ab dem gezählt wird (erster Eintrag w = 1 zu wdh_fragen_zaehlen im Regelprotokoll,
--             sonst 2026-12-05).
--   etappe  = gesamt - bonus - test - Summe wdh_a..e (höchstens auf 0 begrenzt, nie negativ): alle übrigen Übungsantworten, also auch Wiederholungsantworten VOR dem Zähler, Antworten auf gelandete, noch nicht
--             fällige Etappen (zählt der Zähler nicht) und Mischfragen, die der Zähler nicht erfasst. falsch entsprechend; stufe_mittel aus den Übungsantworten (ohne Test und Bonus) einschließlich
--             der Wiederholungsantworten, weil der Zähler die Stufe nicht kennt.
declare v_seit date; v_r jsonb;
begin
  if to_regclass('schule.regel_protokoll') is not null then
    execute $q$select (min(p.am) at time zone 'UTC')::date from schule.regel_protokoll p where p.schluessel = 'wdh_fragen_zaehlen' and p.neu->>'w' = '1'$q$ into v_seit;
  end if;
  v_seit := coalesce(v_seit, date '2026-12-05');
  with v as (
    select a.pool, a.stufe, (x.testsitzung_id is not null) t, coalesce(x.misch, false) m, (x.richtig is false) f
      from schule.versuch x left join schule.aufgabe a on a.id = x.aufgabe_id
     where x.lernender_id = p_l),
  s as (
    select count(*)::int gn, (count(*) filter (where f))::int gf, avg(stufe) gs,
           (count(*) filter (where not t and pool = 'bonus'))::int bn, (count(*) filter (where not t and pool = 'bonus' and f))::int bf, avg(stufe) filter (where not t and pool = 'bonus') bs,
           (count(*) filter (where t))::int tn, (count(*) filter (where t and f))::int tf, avg(stufe) filter (where t) ts,
           (count(*) filter (where not t and m))::int mn, (count(*) filter (where not t and m and f))::int mf, avg(stufe) filter (where not t and m) ms,
           (count(*) filter (where not t and pool is distinct from 'bonus'))::int un, (count(*) filter (where not t and pool is distinct from 'bonus' and f))::int uf,
           avg(stufe) filter (where not t and pool is distinct from 'bonus') us
      from v),
  z as (
    select b.b, coalesce(sum(case when jsonb_typeof(ks.wdh_fragen->b.b->'richtig') = 'number' then greatest(0, trunc((ks.wdh_fragen->b.b->'richtig' #>> '{}')::numeric))::int else 0 end), 0)::int zr, coalesce(sum(case when jsonb_typeof(ks.wdh_fragen->b.b->'falsch') = 'number' then greatest(0, trunc((ks.wdh_fragen->b.b->'falsch' #>> '{}')::numeric))::int else 0 end), 0)::int zf, coalesce(sum(case when jsonb_typeof(ks.wdh_fragen->b.b->'tipp') = 'number' then greatest(0, trunc((ks.wdh_fragen->b.b->'tipp' #>> '{}')::numeric))::int else 0 end), 0)::int zt
      from (values ('A'), ('B'), ('C'), ('D'), ('E')) b(b)
      left join schule.karte_stand ks on ks.lernender_id = p_l and jsonb_typeof(ks.wdh_fragen) = 'object' and jsonb_typeof(ks.wdh_fragen->b.b) = 'object'
     group by b.b),
  ae as (select sum(zr + zf + zt)::int an, sum(zf)::int af from z),
  zeilen as (
    select 1 o, 'etappe' art, greatest(0, s.un - ae.an) n, least(greatest(0, s.uf - ae.af), greatest(0, s.un - ae.an)) fa, s.us st, null::date sd from s, ae
    union all select 2, 'bonus', s.bn, s.bf, s.bs, null from s
    union all select 2 + (ascii(z.b) - 64), 'wdh_' || lower(z.b), z.zr + z.zf + z.zt, z.zf, null::numeric, v_seit from z
    union all select 8, 'misch', s.mn, s.mf, s.ms, null from s
    union all select 9, 'test', s.tn, s.tf, s.ts, null from s
    union all select 10, 'gesamt', s.gn, s.gf, s.gs, null from s)
  select jsonb_agg(jsonb_build_object('art', art, 'aufgaben', n, 'falsch', fa, 'stufe_mittel', round(st, 4))
                   || case when sd is not null then jsonb_build_object('seit', to_char(sd, 'YYYY-MM-DD')) else '{}'::jsonb end order by o)
    into v_r from zeilen;
  return v_r;
end;
$function$
$ux$;
    execute $ux$revoke all on function schule.ueb_s3_arten(bigint) from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function schule.ueb_s3_arten(bigint) from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function schule.ueb_s3_arten(bigint) from authenticated$ux$; end if;
    execute $ux$comment on function schule.ueb_s3_arten(bigint) is 'UEB-S3: Aufgaben nach Art je Kind (Etappenfragen, Bonuskarten, Wiederholung A-E, davon Mischfragen, Tests, Gesamt) (nur lesen)'$ux$;
    execute $ux$create or replace function schule.ueb_s2_karte(p_leiter boolean, p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- UEB-S2 (wie UEB-S1, mit ueb_s2_etappen/ueb_s2_wdh_tage und wdh_matrix.fragen_ab): die Reisekarte des Kindes; nur wenn p_leiter (Eltern/Lehrer, schule.ist_leiter des Aufrufers): je Flug mit Stufe komplett/wiederholung wdh_matrix {etappen}
-- und oben wdh_tage und (UEB-S3) arten = schule.ueb_s3_arten(p_l) (Aufgaben nach Art). Sonst genau schule.reise_karte(p_l) (Kind-Ansicht und Zugänge ohne Leitung bekommen nichts Neues).
declare v jsonb := schule.reise_karte(p_l); m jsonb;
begin
  if not coalesce(p_leiter, false) then return v; end if;
  m := schule.ueb_s2_etappen(p_l);
  return jsonb_set(v, '{kontinente}', coalesce((select jsonb_agg(case when jsonb_typeof(k->'fluege') = 'array' then jsonb_set(k, '{fluege}', coalesce(
            (select jsonb_agg(case when f->>'stufe' in ('komplett', 'wiederholung')
                                   then f || jsonb_build_object('wdh_matrix', jsonb_build_object('etappen', coalesce(m->(schule.thema_einheit((f->>'thema_id')::bigint))::text, '[]'::jsonb), 'fragen_ab', '2026-12-05', 'weg_ab', '2026-12-05T06:31:42.996498Z'))
                                   else f end order by fo) from jsonb_array_elements(k->'fluege') with ordinality q(f, fo)), '[]'::jsonb)) else k end order by ko)
          from jsonb_array_elements(v->'kontinente') with ordinality p(k, ko)), '[]'::jsonb))
         || jsonb_build_object('wdh_tage', schule.ueb_s2_wdh_tage(p_l), 'arten', schule.ueb_s3_arten(p_l));
end;
$function$
$ux$;
    execute $ux$comment on function schule.ueb_s2_karte(boolean, bigint) is 'UEB-S3: wie UEB-S2, dazu arten (Aufgaben nach Art), nur für Eltern/Lehrer (nur lesen)'$ux$;
  end if;
  -- Selbstprüfung
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')) is distinct from '025e647b8302488e39404a3fea958f35' then raise exception 'UEB-S3 ABBRUCH – nichts geändert: ueb_s2_karte nicht umgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s3_arten(bigint)')) is distinct from '86807d646fccd17b61a73d7ad348b2a2' then raise exception 'UEB-S3 ABBRUCH – nichts geändert: ueb_s3_arten nicht im Stand'; end if;
  if md5(pg_get_functiondef(to_regprocedure('api.schule_reise_karte(text, jsonb)'))) <> v_api0 then raise exception 'UEB-S3 ABBRUCH – nichts geändert: api.schule_reise_karte hat sich geändert'; end if;
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_kind := schule.ueb_s2_karte(false, r.id);
    if v_kind is distinct from schule.reise_karte(r.id) or v_kind ? 'arten' then raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind-Ansicht für Kind % hat sich geändert', r.id; end if;
    v_n := schule.ueb_s2_karte(true, r.id);
    if v_vor ? r.id::text and (v_n - 'arten') is distinct from (v_vor->(r.id::text)) then raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: bisherige Felder der Leiter-Antwort verändert', r.id; end if;
    v_a := v_n->'arten';
    if jsonb_typeof(v_a) <> 'array' or jsonb_array_length(v_a) <> 10
       or (select string_agg(e->>'art', ',' order by o) from jsonb_array_elements(v_a) with ordinality q(e, o)) <> 'etappe,bonus,wdh_a,wdh_b,wdh_c,wdh_d,wdh_e,misch,test,gesamt' then
      raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: arten hat nicht die erwartete Form', r.id; end if;
    if exists (select 1 from jsonb_array_elements(v_a) e where jsonb_typeof(e->'aufgaben') <> 'number' or jsonb_typeof(e->'falsch') <> 'number' or (e->>'falsch')::int > (e->>'aufgaben')::int or (e->>'aufgaben')::int < 0
                  or (e->>'stufe_mittel') is not null and ((e->>'stufe_mittel')::numeric < 1 or (e->>'stufe_mittel')::numeric > 3)
                  or ((e->>'art') like 'wdh\_%') <> ((e->>'seit') is not null) or (e->>'art') like 'wdh\_%' and (e->>'stufe_mittel') is not null) then
      raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: Zeilen von arten unplausibel', r.id; end if;
    -- Summenprobe: Etappe + Bonus + Wiederholung A-E + Tests = Gesamt (Mischfragen nicht addiert) und Gesamt = Zahl der Versuche des Kindes (direkt gezählt)
    select coalesce(sum((e->>'aufgaben')::int) filter (where (e->>'art') in ('etappe', 'bonus', 'test') or (e->>'art') like 'wdh\_%'), 0), max((e->>'aufgaben')::int) filter (where (e->>'art') = 'gesamt')
      into v_ue, v_ae from jsonb_array_elements(v_a) e;
    -- Ausnahme: Zähler A-E größer als die Übungsantworten (dann ist Etappenfragen auf 0 begrenzt und die Summe liegt über Gesamt; wird in der Meldung genannt)
    if (v_ue <> v_ae and not (v_ue > v_ae and (select (e->>'aufgaben')::int from jsonb_array_elements(v_a) e where e->>'art' = 'etappe') = 0))
       or v_ae <> (select count(*) from schule.versuch x where x.lernender_id = r.id) then
      raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: Summe der Zeilen (%) ist nicht Gesamt (%) oder nicht die Zahl der Antworten', r.id, v_ue, v_ae; end if;
    v_kurz := v_kurz || format('; K%s ges %s%s', r.id, v_ae, case when v_ue > v_ae then ' (Etappenfragen auf 0 begrenzt)' else '' end);
  end loop;
  v_kurz := format('%s; ueb_s2_karte md5(prosrc) %s -> %s, md5(pg_get_functiondef) %s -> %s, api.schule_reise_karte unverändert (%s)', v_kurz, v_k0,
                   (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')), v_f0, md5(pg_get_functiondef(to_regprocedure('schule.ueb_s2_karte(boolean, bigint)'))), v_api0);
  raise exception '%', left(format('UEB-S3 PROBELAUF bestanden, ALLES zurückgerollt – %s', v_kurz), 590);
end $ub3$;
