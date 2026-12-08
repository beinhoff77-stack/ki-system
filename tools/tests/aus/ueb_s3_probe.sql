-- UEB-S3 – Überblick: Lesefeld `arten` „Aufgaben nach Art“ (Probelauf – rollt am Ende ALLES zurück). Setzt UEB-S1 und UEB-S2 voraus.
-- Erzeugt von tools/tests/ueb_s3_einspielen.py – nicht von Hand ändern. Test: tools/tests/ueb_s3_test.py. Format: inhalte/plan/ueberblick-arten-entwurf.md.
-- ZUSICHERUNG (genau so gemeint): Nach UEB-S2H + UEB-S3 kann ein unbrauchbarer Wert in karte_stand.wdh_fragen und in den übrigen von ueb_s2_etappen, ueb_s2_schleifen, ueb_s1_r3 und ueb_s1_wdh_tage gelesenen
-- Feldern (wdh_erlass, landung, gezaehlt, Sterne-Bezug, Sicherungstabellen) den Eltern-Überblick nicht mehr abbrechen. UEB-S3 selbst liest nur über seine Prüfung (wirft nie, sonst fehlt `arten`).
-- NICHT abgedeckt, bekannte Restrisiken (heute gibt es keinen solchen Wert): einheit.inhalt.etappen keine Liste (reise_karte, auch Kind-Ansicht) -> UEB-S2K; thema.klasse_fest (rk_d_basis) -> UEB-S2K;
-- Regelwerte von Hand als Bruch/Text (wd_regel-Restzweig) -> UEB-S2K; Zeitzonen-Text (lernender/lerntag.zeitzone) -> späteres CHECK-Paket. Belege: inhalte/plan/ueb-s2h-kette.md.
-- Neu (nur lesen, jit off): schule.ueb_s3_pruefung(bigint) (md5(prosrc) e049ed6d048fe329f856dd9237de3c0e), schule.ueb_s3_arten(bigint) (md5(prosrc) a76d024b633a1dc677b5d80f671d5a1f). Beide werfen nie; ohne verlässliche Aufteilung liefert ueb_s3_arten NULL.
-- Ersetzt GENAU EINE Funktion: schule.ueb_s2_karte(boolean, bigint) – md5(prosrc) 01baa1452615f2fe81d0d07d087f1fee (UEB-S2, live) -> feac3ed5d8b6fd1d6835af8bc7930c15 (hängt `arten` an die Leiter-Antwort, nur wenn ueb_s3_arten nicht NULL ist; sonst fehlt das Feld).
-- api.schule_reise_karte, schule.ueb_s1_karte, schule.reise_karte, alle übrigen ueb_s1_*/ueb_s2_*-Funktionen, schreibende Funktionen, Regeln, Tabellen und Edge bleiben unberührt. Kein Index.
-- MD5 IN DIESEM PAKET = md5(prosrc) (Quelltext zwischen den Dollarzeichen), NICHT md5(pg_get_functiondef) (mit Kopf; live für ueb_s2_karte 14411503b458862d535b2325cb9afdb3).
-- Weiche: ueb_s2_karte ALT -> einbauen; NEU (und beide ueb_s3-Funktionen im Stand) -> nichts; sonst Abbruch ohne Änderung. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Kein DROP, kein DELETE, kein Trigger, keine Daten geändert.
do $ub3$
declare fehler text[] := '{}'; d text; r record; zk text; v_kurz text := ''; v_k0 text; v_f0 text; v_api0 text; v_vor jsonb := '{}'::jsonb; v_n jsonb; v_a jsonb; v_p jsonb; v_kind jsonb; v_sn numeric; v_sf numeric; v_gn numeric; v_gf numeric; v_c bigint;
  zs text[] := '{}'; v_ok int := 0; v_ohne int := 0;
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
             when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')) = 'feac3ed5d8b6fd1d6835af8bc7930c15' then 'neu' else 'sonst' end;
  if zk = 'sonst' then fehler := fehler || text 'schule.ueb_s2_karte(boolean, bigint) weder im UEB-S2-Stand (live) noch im UEB-S3-Stand'; end if;
  zs := zs || case when to_regprocedure('schule.ueb_s3_pruefung(bigint)') is null then 'fehlt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s3_pruefung(bigint)')) = 'e049ed6d048fe329f856dd9237de3c0e' then 'neu' else 'sonst' end;
  if zs[cardinality(zs)] = 'sonst' then fehler := fehler || text 'schule.ueb_s3_pruefung(bigint) vorhanden, aber nicht im geprüften Stand'; end if;
  if zk = 'neu' and zs[cardinality(zs)] <> 'neu' then fehler := fehler || text 'schule.ueb_s2_karte(boolean, bigint) umgestellt, aber schule.ueb_s3_pruefung(bigint) nicht im Stand'; end if;
  zs := zs || case when to_regprocedure('schule.ueb_s3_arten(bigint)') is null then 'fehlt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s3_arten(bigint)')) = 'a76d024b633a1dc677b5d80f671d5a1f' then 'neu' else 'sonst' end;
  if zs[cardinality(zs)] = 'sonst' then fehler := fehler || text 'schule.ueb_s3_arten(bigint) vorhanden, aber nicht im geprüften Stand'; end if;
  if zk = 'neu' and zs[cardinality(zs)] <> 'neu' then fehler := fehler || text 'schule.ueb_s2_karte(boolean, bigint) umgestellt, aber schule.ueb_s3_arten(bigint) nicht im Stand'; end if;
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
    execute $ux$create or replace function schule.ueb_s3_pruefung(p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- UEB-S3: Aufgaben nach Art für ein Kind (Überblick, nur Eltern/Lehrer; reines Lesen). Liefert {"arten": Liste oder null, "grund": null oder Kurztext}; wirft NIE.
--   arten: Liste in fester Reihenfolge etappe, bonus, wdh_a, wdh_b, wdh_c, wdh_d, wdh_e, misch, test, gesamt; je Zeile {art, aufgaben, falsch, stufe_mittel}, bei wdh_* zusätzlich seit (JJJJ-MM-TT).
--   Entweder stimmt ALLES, oder arten ist null (kein Begrenzen, kein Kappen): dann fehlt in der App nur die Tabelle, der übrige Überblick bleibt. grund (ohne Kindbezug): zaehler_ungueltig,
--   zaehler_groesser_als_uebung, zaehler_falsch_groesser_als_uebung, etappe_unstimmig, misch_unstimmig, summe_ungleich_gesamt, fehler.
-- Zählweise: jede Antwort (jede Zeile in schule.versuch des Kindes, auch Zweitversuche) zählt einzeln; Fehler = versuch.richtig ist falsch (richtig mit Tipp ist KEIN Fehler);
--   stufe_mittel = Durchschnitt aufgabe.stufe über Antworten mit Stufe 1 bis 3 (andere Stufen und fehlende Stufe zählen nicht in den Mittelwert), vier Nachkommastellen, null ohne solche Antworten.
--   gesamt  = alle Antworten des Kindes, direkt gezählt (Zeitraum: seit Beginn der Aufzeichnung); test = versuch.testsitzung_id gesetzt; bonus = ohne Test, aufgabe.pool = 'bonus';
--   misch   = ohne Test, versuch.misch wahr (Hinweiszeile, im Zähler schon enthalten, nicht in Summen).
--   wdh_a..e = AUSSCHLIESSLICH der Zähler karte_stand.wdh_fragen (WDH-R2, je Buchstabe richtig/falsch/tipp), über alle Karten des Kindes summiert; aufgaben = richtig + falsch + tipp, falsch = falsch,
--             stufe_mittel null; seit = Datum des ersten Eintrags w = 1 zu wdh_fragen_zaehlen im Regelprotokoll (nur wenn zwischen 2020 und 2100, sonst/ohne Eintrag 2026-12-05).
--   etappe  = Übungsantworten (ohne Test und Bonus) - Summe wdh_a..e, falsch entsprechend; stufe_mittel aus den Übungsantworten einschließlich der Wiederholungsantworten (der Zähler kennt keine Stufe).
-- Gültigkeit (sonst arten null): Zähler nur als ganze JSON-Zahl 0..1000000 (Obergrenze: weit über jeder echten Karte, Summen bleiben in bigint), nur Buchstaben A-E und Felder richtig/falsch/tipp (Unbekanntes = ungültig);
--   A-E Aufgaben <= Übungsantworten und A-E falsch <= Übungs-falsch; etappe falsch <= etappe aufgaben; Mischzeile <= Übung (Aufgaben und falsch); Summe etappe + bonus + A-E + test = gesamt für Aufgaben UND falsch;
--   gesamt = Zahl der Antworten des Kindes. Alle Zahlen bigint, nichts läuft über. Ein unerwarteter Fehler gibt {"arten": null, "grund": "fehler"} (Abbruch/Zeitlimit werden nicht abgefangen).
declare v_seit date; v_r jsonb;
begin
  begin   -- seit: nie ein Fehler, bei kaputtem oder fehlendem Eintrag der feste Wert
    if to_regclass('schule.regel_protokoll') is not null then
      execute $q$select (min(p.am) at time zone 'UTC')::date from schule.regel_protokoll p where p.schluessel = 'wdh_fragen_zaehlen' and p.neu->>'w' = '1' and p.am is not null and isfinite(p.am)$q$ into v_seit;
    end if;
  exception when others then v_seit := null;
  end;
  if v_seit is null or v_seit < date '2020-01-01' or v_seit > date '2100-01-01' then v_seit := date '2026-12-05'; end if;
  if exists (select 1 from schule.karte_stand ks where ks.lernender_id = p_l and ks.wdh_fragen is not null and not (case when jsonb_typeof(ks.wdh_fragen) = 'object' then not exists (select 1 from jsonb_each(ks.wdh_fragen) e where e.key not in ('A', 'B', 'C', 'D', 'E') or case when jsonb_typeof(e.value) <> 'object' then true else exists (select 1 from jsonb_each(e.value) f where f.key not in ('richtig', 'falsch', 'tipp') or case when jsonb_typeof(f.value) <> 'number' then true when (f.value #>> '{}') ~ '^[0-9]{1,7}$' then (f.value #>> '{}')::int > 1000000 else true end) end) else false end)) then
    return jsonb_build_object('arten', null, 'grund', 'zaehler_ungueltig');
  end if;
  with v as (
    select a.pool, a.stufe, (x.testsitzung_id is not null) t, coalesce(x.misch, false) m, (x.richtig is false) f
      from schule.versuch x left join schule.aufgabe a on a.id = x.aufgabe_id
     where x.lernender_id = p_l),
  s as (
    select count(*) gn, count(*) filter (where f) gf, avg(stufe) filter (where stufe between 1 and 3) gs,
           count(*) filter (where not t and pool = 'bonus') bn, count(*) filter (where not t and pool = 'bonus' and f) bf, avg(stufe) filter (where not t and pool = 'bonus' and stufe between 1 and 3) bs,
           count(*) filter (where t) tn, count(*) filter (where t and f) tf, avg(stufe) filter (where t and stufe between 1 and 3) ts,
           count(*) filter (where not t and m) mn, count(*) filter (where not t and m and f) mf, avg(stufe) filter (where not t and m and stufe between 1 and 3) ms,
           count(*) filter (where not t and pool is distinct from 'bonus') un, count(*) filter (where not t and pool is distinct from 'bonus' and f) uf,
           avg(stufe) filter (where not t and pool is distinct from 'bonus' and stufe between 1 and 3) us
      from v),
  z as (
    select b.b, coalesce(sum(case when jsonb_typeof(ks.wdh_fragen->b.b->'richtig') = 'number' then trunc((ks.wdh_fragen->b.b->'richtig' #>> '{}')::numeric)::bigint else 0 end), 0)::bigint zr, coalesce(sum(case when jsonb_typeof(ks.wdh_fragen->b.b->'falsch') = 'number' then trunc((ks.wdh_fragen->b.b->'falsch' #>> '{}')::numeric)::bigint else 0 end), 0)::bigint zf, coalesce(sum(case when jsonb_typeof(ks.wdh_fragen->b.b->'tipp') = 'number' then trunc((ks.wdh_fragen->b.b->'tipp' #>> '{}')::numeric)::bigint else 0 end), 0)::bigint zt
      from (values ('A'), ('B'), ('C'), ('D'), ('E')) b(b)
      left join schule.karte_stand ks on ks.lernender_id = p_l and jsonb_typeof(ks.wdh_fragen) = 'object' and jsonb_typeof(ks.wdh_fragen->b.b) = 'object'
     group by b.b),
  ae as (select sum(zr + zf + zt)::bigint an, sum(zf)::bigint af from z),
  g as (
    select s.*, ae.an, ae.af,
           case when ae.an > s.un then 'zaehler_groesser_als_uebung' when ae.af > s.uf then 'zaehler_falsch_groesser_als_uebung'
                when s.uf - ae.af > s.un - ae.an then 'etappe_unstimmig'
                when s.mn > s.un or s.mf > s.uf or s.mf > s.mn then 'misch_unstimmig'
                when s.gn <> (s.un - ae.an) + s.bn + ae.an + s.tn or s.gf <> (s.uf - ae.af) + s.bf + ae.af + s.tf or s.gn <> (select count(*) from schule.versuch x where x.lernender_id = p_l) then 'summe_ungleich_gesamt' end grund
      from s, ae),
  zeilen as (
    select 1 o, 'etappe' art, g.un - g.an n, g.uf - g.af fa, g.us st, null::date sd from g
    union all select 2, 'bonus', g.bn, g.bf, g.bs, null from g
    union all select 2 + (ascii(z.b) - 64), 'wdh_' || lower(z.b), z.zr + z.zf + z.zt, z.zf, null::numeric, v_seit from z
    union all select 8, 'misch', g.mn, g.mf, g.ms, null from g
    union all select 9, 'test', g.tn, g.tf, g.ts, null from g
    union all select 10, 'gesamt', g.gn, g.gf, g.gs, null from g)
  select jsonb_build_object('arten', case when (select grund from g) is null then
                (select jsonb_agg(jsonb_build_object('art', art, 'aufgaben', n, 'falsch', fa, 'stufe_mittel', round(st, 4))
                   || case when sd is not null then jsonb_build_object('seit', to_char(sd, 'YYYY-MM-DD')) else '{}'::jsonb end order by o) from zeilen) end,
            'grund', (select grund from g))
    into v_r;
  return v_r;
exception when others then
  return jsonb_build_object('arten', null, 'grund', 'fehler');
end;
$function$
$ux$;
    execute $ux$revoke all on function schule.ueb_s3_pruefung(bigint) from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function schule.ueb_s3_pruefung(bigint) from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function schule.ueb_s3_pruefung(bigint) from authenticated$ux$; end if;
    execute $ux$comment on function schule.ueb_s3_pruefung(bigint) is 'UEB-S3: Aufgaben nach Art mit Prüfung und Grund {arten, grund} (nur lesen, wirft nie)'$ux$;
    execute $ux$create or replace function schule.ueb_s3_arten(p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- UEB-S3: nur die Liste für `arten` (siehe schule.ueb_s3_pruefung); null, wenn keine verlässliche Aufteilung möglich ist. Wirft nie.
declare v jsonb;
begin
  v := schule.ueb_s3_pruefung(p_l)->'arten';   -- die Prüfung läuft nur EINMAL
  return case when jsonb_typeof(v) = 'array' then v end;
exception when others then
  return null;
end;
$function$
$ux$;
    execute $ux$revoke all on function schule.ueb_s3_arten(bigint) from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function schule.ueb_s3_arten(bigint) from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function schule.ueb_s3_arten(bigint) from authenticated$ux$; end if;
    execute $ux$comment on function schule.ueb_s3_arten(bigint) is 'UEB-S3: Liste Aufgaben nach Art je Kind (zehn Zeilen) oder NULL, wenn keine verlässliche Aufteilung möglich ist (nur lesen, wirft nie)'$ux$;
    execute $ux$create or replace function schule.ueb_s2_karte(p_leiter boolean, p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- UEB-S2 (wie UEB-S1, mit ueb_s2_etappen/ueb_s2_wdh_tage und wdh_matrix.fragen_ab): die Reisekarte des Kindes; nur wenn p_leiter (Eltern/Lehrer, schule.ist_leiter des Aufrufers): je Flug mit Stufe komplett/wiederholung wdh_matrix {etappen}
-- und oben wdh_tage und (UEB-S3) arten = schule.ueb_s3_arten(p_l) (Aufgaben nach Art; fehlt das Feld, wenn keine verlässliche Aufteilung möglich ist). Sonst genau schule.reise_karte(p_l) (Kind-Ansicht und Zugänge ohne Leitung bekommen nichts Neues).
declare v jsonb := schule.reise_karte(p_l); m jsonb;
begin
  if not coalesce(p_leiter, false) then return v; end if;
  m := schule.ueb_s2_etappen(p_l);
  return jsonb_set(v, '{kontinente}', coalesce((select jsonb_agg(case when jsonb_typeof(k->'fluege') = 'array' then jsonb_set(k, '{fluege}', coalesce(
            (select jsonb_agg(case when f->>'stufe' in ('komplett', 'wiederholung')
                                   then f || jsonb_build_object('wdh_matrix', jsonb_build_object('etappen', coalesce(m->(schule.thema_einheit((f->>'thema_id')::bigint))::text, '[]'::jsonb), 'fragen_ab', '2026-12-05', 'weg_ab', '2026-12-05T06:31:42.996498Z'))
                                   else f end order by fo) from jsonb_array_elements(k->'fluege') with ordinality q(f, fo)), '[]'::jsonb)) else k end order by ko)
          from jsonb_array_elements(v->'kontinente') with ordinality p(k, ko)), '[]'::jsonb))
         || jsonb_build_object('wdh_tage', schule.ueb_s2_wdh_tage(p_l))
         || coalesce((select jsonb_build_object('arten', q.a) from (select schule.ueb_s3_arten(p_l) a) q where q.a is not null), '{}'::jsonb);
end;
$function$
$ux$;
    execute $ux$comment on function schule.ueb_s2_karte(boolean, bigint) is 'UEB-S3: wie UEB-S2, dazu arten (Aufgaben nach Art), nur für Eltern/Lehrer (nur lesen)'$ux$;
  end if;
  -- Selbstprüfung
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')) is distinct from 'feac3ed5d8b6fd1d6835af8bc7930c15' then raise exception 'UEB-S3 ABBRUCH – nichts geändert: ueb_s2_karte nicht umgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s3_pruefung(bigint)')) is distinct from 'e049ed6d048fe329f856dd9237de3c0e' or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s3_arten(bigint)')) is distinct from 'a76d024b633a1dc677b5d80f671d5a1f' then
    raise exception 'UEB-S3 ABBRUCH – nichts geändert: ueb_s3-Funktionen nicht im Stand'; end if;
  if md5(pg_get_functiondef(to_regprocedure('api.schule_reise_karte(text, jsonb)'))) <> v_api0 then raise exception 'UEB-S3 ABBRUCH – nichts geändert: api.schule_reise_karte hat sich geändert'; end if;
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_kind := schule.ueb_s2_karte(false, r.id);
    if v_kind is distinct from schule.reise_karte(r.id) or v_kind ? 'arten' then raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind-Ansicht für Kind % hat sich geändert', r.id; end if;
    v_n := schule.ueb_s2_karte(true, r.id);
    if v_vor ? r.id::text and (v_n - 'arten') is distinct from (v_vor->(r.id::text)) then raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: bisherige Felder der Leiter-Antwort verändert', r.id; end if;
    v_p := schule.ueb_s3_pruefung(r.id); v_a := v_n->'arten';
    -- arten fehlt GENAU dann, wenn die Prüfung keine Aufteilung liefert; sonst ist es genau diese Liste
    if (v_n ? 'arten') <> (jsonb_typeof(v_p->'arten') = 'array') or (v_n ? 'arten' and v_a is distinct from (v_p->'arten')) or v_a is distinct from schule.ueb_s3_arten(r.id) then
      raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: arten passt nicht zur Prüfung', r.id; end if;
    if v_a is null then
      if jsonb_typeof(v_p->'arten') <> 'null' or (v_p->>'grund') is null then raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: keine Aufteilung ohne Grund', r.id; end if;
      if v_p->>'grund' = 'fehler' then raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: unerwarteter technischer Fehler in der Prüfung (grund fehler) – kein Befund über die Daten, sondern ein Fehler; bitte melden', r.id; end if;
      v_ohne := v_ohne + 1; v_kurz := v_kurz || format('; K%s keine Aufteilung (%s)', r.id, v_p->>'grund');
      continue;
    end if;
    -- vollständig konsistent (Aufgaben UND Fehler): zehn Zeilen in fester Reihenfolge, falsch <= aufgaben, Stufe 1 bis 3, seit nur bei A-E, Summe der Zeilen (ohne Mischfragen) = Gesamt = Zahl der Antworten
    if jsonb_typeof(v_a) <> 'array' or jsonb_array_length(v_a) <> 10
       or (select string_agg(e->>'art', ',' order by o) from jsonb_array_elements(v_a) with ordinality q(e, o)) <> 'etappe,bonus,wdh_a,wdh_b,wdh_c,wdh_d,wdh_e,misch,test,gesamt' then
      raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: arten hat nicht die erwartete Form', r.id; end if;
    if exists (select 1 from jsonb_array_elements(v_a) e where jsonb_typeof(e->'aufgaben') <> 'number' or jsonb_typeof(e->'falsch') <> 'number' or (e->>'falsch')::numeric > (e->>'aufgaben')::numeric or (e->>'aufgaben')::numeric < 0 or (e->>'falsch')::numeric < 0
                  or (e->>'stufe_mittel') is not null and ((e->>'stufe_mittel')::numeric < 1 or (e->>'stufe_mittel')::numeric > 3)
                  or ((e->>'art') like 'wdh\_%') <> ((e->>'seit') is not null) or (e->>'art') like 'wdh\_%' and (e->>'stufe_mittel') is not null) then
      raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: Zeilen von arten unplausibel', r.id; end if;
    select coalesce(sum((e->>'aufgaben')::numeric) filter (where e->>'art' not in ('misch', 'gesamt')), 0), coalesce(sum((e->>'falsch')::numeric) filter (where e->>'art' not in ('misch', 'gesamt')), 0),
           max((e->>'aufgaben')::numeric) filter (where e->>'art' = 'gesamt'), max((e->>'falsch')::numeric) filter (where e->>'art' = 'gesamt')
      into v_sn, v_sf, v_gn, v_gf from jsonb_array_elements(v_a) e;
    select count(*) into v_c from schule.versuch x where x.lernender_id = r.id;
    if v_sn <> v_gn or v_sf <> v_gf or v_gn <> v_c then
      raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: Summe der Zeilen (Aufgaben %, falsch %) ist nicht Gesamt (%, %) oder nicht die Zahl der Antworten (%)', r.id, v_sn, v_sf, v_gn, v_gf, v_c; end if;
    v_ok := v_ok + 1; v_kurz := v_kurz || format('; K%s arten ok, ges %s/%s falsch', r.id, v_gn, v_gf);
  end loop;
  v_kurz := format('%s; Kinder mit Aufteilung %s, ohne %s; ueb_s2_karte md5(prosrc) %s -> %s, md5(pg_get_functiondef) %s -> %s, api.schule_reise_karte unverändert (%s); je Kind:%s', split_part(v_kurz, ';', 1), v_ok, v_ohne, v_k0,
                   (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')), v_f0, md5(pg_get_functiondef(to_regprocedure('schule.ueb_s2_karte(boolean, bigint)'))), v_api0, substr(v_kurz, length(split_part(v_kurz, ';', 1)) + 1));
  raise exception '%', left(format('UEB-S3 PROBELAUF bestanden, ALLES zurückgerollt – %s', v_kurz), 2500);
end $ub3$;
