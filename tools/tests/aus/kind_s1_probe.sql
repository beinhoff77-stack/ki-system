-- KIND-S1 – lesende Zusatzfelder für die Kind-Seite des Lehrers (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/kind_s1_einspielen.py – nicht von Hand ändern. Test: tools/tests/kind_s1_test.py. Schnittstelle: inhalte/plan/kind-s1-schnittstelle.md.
-- Neu (nur lesen, jit off): schule.kind_s1_tage(bigint, date) (md5 4da392afcddd2303a530fbc947d4429e), schule.kind_s1_landungen(bigint) (md5 b4dacac231e06e94cd408b5b9b6261b0), schule.kind_s1_flug_gesetzt(bigint, bigint) (md5 3d3e9bb071ad2f3b81bf6b3953224738)
-- Geändert an je GENAU EINER Stelle (Anker genau einmal, sonst Abbruch), jit off für die beiden Funktionen:
--   api.schule_lernstand(text, jsonb): vor 'woche' die Felder tage und landungen
--   schule.reise_karte(bigint): nach 'golden' je Flug test_offen, kann_schon_am, wdh_gesetzt_am
-- Bestehende Felder bleiben unverändert. Weiche: alles alt -> einbauen; alles neu -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion;
-- lock_timeout 3 s. Kein DROP, kein DELETE, kein Trigger, keine Daten.
do $ks1$
declare fehler text[] := '{}'; z text[] := '{}'; d text; r record; v_kurz text := ''; n_alt int; n_neu int; v_md5 jsonb := '{}'::jsonb; v_x jsonb; v_t jsonb;
  v_vor jsonb; v_nach jsonb; n_k int := 0;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array['api.schule_lernstand(text, jsonb)', 'schule.reise_karte(bigint)', 'schule.lern_datum(bigint, timestamp with time zone)', 'schule.heute_tag(bigint)', 'schule.thema_stufe(bigint, bigint)'] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if exists (select 1 from (values ('karte_stand', 'gesetzt_am'), ('karte_stand', 'wdh_gesetzt_am'), ('karte_stand', 'landung_art'), ('karte_stand', 'landung'),
                                   ('testsitzung', 'abgeschlossen_am'), ('testsitzung', 'flug_geschafft'), ('lerntag', 'datum')) c(t, s)
              where not exists (select 1 from information_schema.columns x where x.table_schema = 'schule' and x.table_name = c.t and x.column_name = c.s)) then
    fehler := fehler || text 'Voraussetzung fehlt: Spalten in karte_stand/testsitzung/lerntag'; end if;
  if cardinality(fehler) > 0 then raise exception 'KIND-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  z := z || case when to_regprocedure('schule.kind_s1_tage(bigint, date)') is null then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.kind_s1_tage(bigint, date)')) = '4da392afcddd2303a530fbc947d4429e' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.kind_s1_tage(bigint, date) vorhanden, aber nicht im geprüften Stand'; end if;
  z := z || case when to_regprocedure('schule.kind_s1_landungen(bigint)') is null then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.kind_s1_landungen(bigint)')) = 'b4dacac231e06e94cd408b5b9b6261b0' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.kind_s1_landungen(bigint) vorhanden, aber nicht im geprüften Stand'; end if;
  z := z || case when to_regprocedure('schule.kind_s1_flug_gesetzt(bigint, bigint)') is null then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.kind_s1_flug_gesetzt(bigint, bigint)')) = '3d3e9bb071ad2f3b81bf6b3953224738' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.kind_s1_flug_gesetzt(bigint, bigint) vorhanden, aber nicht im geprüften Stand'; end if;
  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('api.schule_lernstand(text, jsonb)'));
  v_md5 := v_md5 || jsonb_build_object('api.schule_lernstand(text, jsonb)', md5(d));
  z := z || case when ((length(d) - length(replace(d, '''tage'', schule.kind_s1_tage(v_l, null), ''landungen'', schule.kind_s1_landungen(v_l), /* KIND-S1 */
    ''woche'', (select jsonb_build_object(''aufgaben'', count(*), ''richtig'', count(*) filter (where v.richtig), ''mit_tipp'', count(*) filter (where v.hilfe > 0))', ''))) / 254) = 1 and position('KIND-S1' in replace(d, '''tage'', schule.kind_s1_tage(v_l, null), ''landungen'', schule.kind_s1_landungen(v_l), /* KIND-S1 */
    ''woche'', (select jsonb_build_object(''aufgaben'', count(*), ''richtig'', count(*) filter (where v.richtig), ''mit_tipp'', count(*) filter (where v.hilfe > 0))', '')) = 0 then 'neu'
                 when ((length(d) - length(replace(d, '''woche'', (select jsonb_build_object(''aufgaben'', count(*), ''richtig'', count(*) filter (where v.richtig), ''mit_tipp'', count(*) filter (where v.hilfe > 0))', ''))) / 152) = 1 and position('KIND-S1' in d) = 0 then 'alt' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || format('%s: Stelle nicht genau einmal (md5 %s)', 'api.schule_lernstand(text, jsonb)', md5(d)); end if;
  -- harte Bindung: vorher genau e1576bedfd35ac4b9b9a18dae1f4fa06; Zweitlauf: Zurückersetzen der einen Stelle ergibt genau diesen Stand
  if z[cardinality(z)] = 'alt' and md5(d) <> 'e1576bedfd35ac4b9b9a18dae1f4fa06' then
    fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet e1576bedfd35ac4b9b9a18dae1f4fa06)', 'api.schule_lernstand(text, jsonb)', md5(d)); end if;
  if z[cardinality(z)] = 'neu' and md5(replace(d, '''tage'', schule.kind_s1_tage(v_l, null), ''landungen'', schule.kind_s1_landungen(v_l), /* KIND-S1 */
    ''woche'', (select jsonb_build_object(''aufgaben'', count(*), ''richtig'', count(*) filter (where v.richtig), ''mit_tipp'', count(*) filter (where v.hilfe > 0))', '''woche'', (select jsonb_build_object(''aufgaben'', count(*), ''richtig'', count(*) filter (where v.richtig), ''mit_tipp'', count(*) filter (where v.hilfe > 0))')) <> 'e1576bedfd35ac4b9b9a18dae1f4fa06' then
    fehler := fehler || format('%s: neuer Stand passt nicht zum geprüften (md5 %s)', 'api.schule_lernstand(text, jsonb)', md5(d)); end if;
  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.reise_karte(bigint)'));
  v_md5 := v_md5 || jsonb_build_object('schule.reise_karte(bigint)', md5(d));
  z := z || case when ((length(d) - length(replace(d, '''stempel'', v_stempel is not null, ''stempel_am'', v_stempel, ''golden'', v_golden, ''test_offen'', coalesce((v_stufe->>''test_offen'')::boolean, false), /* KIND-S1 */
        ''kann_schon_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''kann_schon_am'', ''wdh_gesetzt_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''wdh_gesetzt_am'',', ''))) / 314) = 1 and position('KIND-S1' in replace(d, '''stempel'', v_stempel is not null, ''stempel_am'', v_stempel, ''golden'', v_golden, ''test_offen'', coalesce((v_stufe->>''test_offen'')::boolean, false), /* KIND-S1 */
        ''kann_schon_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''kann_schon_am'', ''wdh_gesetzt_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''wdh_gesetzt_am'',', '')) = 0 then 'neu'
                 when ((length(d) - length(replace(d, '''stempel'', v_stempel is not null, ''stempel_am'', v_stempel, ''golden'', v_golden,', ''))) / 78) = 1 and position('KIND-S1' in d) = 0 then 'alt' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || format('%s: Stelle nicht genau einmal (md5 %s)', 'schule.reise_karte(bigint)', md5(d)); end if;
  -- harte Bindung: vorher genau 83b4bcd8ca47f71095f7c83e60dacbcd; Zweitlauf: Zurückersetzen der einen Stelle ergibt genau diesen Stand
  if z[cardinality(z)] = 'alt' and md5(d) <> '83b4bcd8ca47f71095f7c83e60dacbcd' then
    fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet 83b4bcd8ca47f71095f7c83e60dacbcd)', 'schule.reise_karte(bigint)', md5(d)); end if;
  if z[cardinality(z)] = 'neu' and md5(replace(d, '''stempel'', v_stempel is not null, ''stempel_am'', v_stempel, ''golden'', v_golden, ''test_offen'', coalesce((v_stufe->>''test_offen'')::boolean, false), /* KIND-S1 */
        ''kann_schon_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''kann_schon_am'', ''wdh_gesetzt_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''wdh_gesetzt_am'',', '''stempel'', v_stempel is not null, ''stempel_am'', v_stempel, ''golden'', v_golden,')) <> '83b4bcd8ca47f71095f7c83e60dacbcd' then
    fehler := fehler || format('%s: neuer Stand passt nicht zum geprüften (md5 %s)', 'schule.reise_karte(bigint)', md5(d)); end if;
  n_alt := (select count(*) from unnest(z) x where x = 'alt'); n_neu := (select count(*) from unnest(z) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  if cardinality(fehler) > 0 then raise exception 'KIND-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Reisekarte vorher (für den Vergleich: bestehende Felder unverändert)
  v_vor := (select coalesce(jsonb_object_agg(l.id, schule.reise_karte(l.id)), '{}'::jsonb) from schule.lernender l where l.aktiv);
  if n_alt = 0 then v_kurz := 'schon eingespielt, nichts geändert';
  else
    execute $ks1x$create or replace function schule.kind_s1_tage(p_l bigint, p_bis date)
 returns jsonb language sql stable set search_path to '' set jit to 'off'
as $function$
  -- KIND-S1: die 14 Ortstage des Kindes bis p_bis (null = heute im Ort des Kindes, schule.heute_tag) einschließlich.
  -- bordkarten/richtig/mit_tipp: dieselbe Zählung wie das Feld woche (alle Antwortzeilen von schule.versuch), nur je Ortstag (schule.lern_datum).
  -- lerntag: es gibt eine Zeile in schule.lerntag mit diesem Datum (wie das Feld lerntage).
  -- etappen_gelandet: eigene Landungen (Regel wie ZD-S2: sitzt, nicht gesetzt, landung_art, landung.am = sitzt_am) mit sitzt_am an diesem Ortstag –
  --   karte_stand kennt je Etappe nur die LETZTE Landung; frühere Landungen derselben Etappe fehlen.
  -- fluege_bestanden: Flugtests (blocktest/korrektur), abgeschlossen an diesem Ortstag, flug_geschafft.
  with b as (select coalesce(p_bis, schule.heute_tag(p_l)) bis),
  d as (select (b.bis - g)::date datum from b, generate_series(0, 13) g),
  v as (select schule.lern_datum(p_l, x.am) tag, count(*)::int n, (count(*) filter (where x.richtig))::int r, (count(*) filter (where x.hilfe > 0))::int t
          from schule.versuch x, b
         where x.lernender_id = p_l and x.am >= (b.bis - 15)::timestamp at time zone 'UTC' and x.am < (b.bis + 2)::timestamp at time zone 'UTC'
         group by 1),
  k as (select schule.lern_datum(p_l, ks.sitzt_am) tag, count(*)::int n from schule.karte_stand ks, b
         where ks.lernender_id = p_l and ks.sitzt and ks.gesetzt_am is null and ks.landung_art is not null
           and (ks.landung->>'am') is not null and (ks.landung->>'am')::timestamptz = ks.sitzt_am
           and ks.sitzt_am >= (b.bis - 15)::timestamp at time zone 'UTC' group by 1),
  f as (select schule.lern_datum(p_l, t.abgeschlossen_am) tag, count(*)::int n from schule.testsitzung t, b
         where t.lernender_id = p_l and t.status = 'abgeschlossen' and t.art in ('blocktest', 'korrektur') and t.flug_geschafft
           and t.abgeschlossen_am >= (b.bis - 15)::timestamp at time zone 'UTC' group by 1)
  select coalesce(jsonb_agg(jsonb_build_object('datum', d.datum,
           'lerntag', exists (select 1 from schule.lerntag lt where lt.lernender_id = p_l and lt.datum = d.datum),
           'bordkarten', coalesce(v.n, 0), 'richtig', coalesce(v.r, 0), 'mit_tipp', coalesce(v.t, 0),
           'etappen_gelandet', coalesce(k.n, 0), 'fluege_bestanden', coalesce(f.n, 0)) order by d.datum), '[]'::jsonb)
    from d left join v on v.tag = d.datum left join k on k.tag = d.datum left join f on f.tag = d.datum;
$function$
$ks1x$;
    execute $ks1x$revoke all on function schule.kind_s1_tage(bigint, date) from public$ks1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ks1x$revoke all on function schule.kind_s1_tage(bigint, date) from anon$ks1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ks1x$revoke all on function schule.kind_s1_tage(bigint, date) from authenticated$ks1x$; end if;
    execute $ks1x$comment on function schule.kind_s1_tage(bigint, date) is 'KIND-S1: die letzten 14 Ortstage eines Kindes (Bordkarten, richtig, Lerntag, eigene Landungen, bestandene Flugtests) – nur lesen'$ks1x$;
    execute $ks1x$create or replace function schule.kind_s1_landungen(p_l bigint)
 returns jsonb language sql stable set search_path to '' set jit to 'off'
as $function$
  -- KIND-S1: je Etappe die GESPEICHERTEN Landungen: {"<einheit_id>": {"<lernziel>": [ … ]}}. Gespeichert ist nur die letzte Landung je Etappe
  -- (karte_stand.sitzt_am, landung_art, landung, gesetzt_am, wdh_gesetzt_am); frühere Landungen derselben Etappe gibt es in keiner Tabelle
  -- (wird nicht rekonstruiert). eigene = selbst gelandet (Regel wie ZD-S2), gesetzt = „Kann er“ gesetzt.
  select coalesce(jsonb_object_agg(q.e, q.j), '{}'::jsonb) from (
    select ks.einheit_id::text e, jsonb_object_agg(ks.lernziel, jsonb_build_array(jsonb_strip_nulls(jsonb_build_object(
             'am', ks.sitzt_am, 'tag', schule.lern_datum(p_l, ks.sitzt_am), 'art', ks.landung_art,
             'eigene', ks.gesetzt_am is null and ks.landung_art is not null and (ks.landung->>'am') is not null and (ks.landung->>'am')::timestamptz = ks.sitzt_am,
             'gesetzt_am', ks.gesetzt_am, 'wdh_gesetzt_am', ks.wdh_gesetzt_am, 'landung', ks.landung)))) j
      from schule.karte_stand ks where ks.lernender_id = p_l and ks.sitzt and ks.sitzt_am is not null
     group by ks.einheit_id) q;
$function$
$ks1x$;
    execute $ks1x$revoke all on function schule.kind_s1_landungen(bigint) from public$ks1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ks1x$revoke all on function schule.kind_s1_landungen(bigint) from anon$ks1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ks1x$revoke all on function schule.kind_s1_landungen(bigint) from authenticated$ks1x$; end if;
    execute $ks1x$comment on function schule.kind_s1_landungen(bigint) is 'KIND-S1: gespeicherte Landungen je Etappe eines Kindes (nur die letzte je Etappe ist gespeichert) – nur lesen'$ks1x$;
    execute $ks1x$create or replace function schule.kind_s1_flug_gesetzt(p_l bigint, p_e bigint)
 returns jsonb language sql stable set search_path to '' set jit to 'off'
as $function$
  -- KIND-S1: wann „Kann er“ (gesetzt) bzw. „Kann er – aber wiederholen“ für einen Flug gesetzt wurde, soweit gespeichert: frühestes gesetzt_am bzw.
  -- wdh_gesetzt_am der Etappen des Flugs. Etappen, die schon vorher saßen, bekommen beim „Kann er“ kein gesetzt_am – ist keine Etappe gesetzt, null.
  select jsonb_build_object('kann_schon_am', min(ks.gesetzt_am), 'wdh_gesetzt_am', min(ks.wdh_gesetzt_am))
    from schule.karte_stand ks where ks.lernender_id = p_l and ks.einheit_id = p_e;
$function$
$ks1x$;
    execute $ks1x$revoke all on function schule.kind_s1_flug_gesetzt(bigint, bigint) from public$ks1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ks1x$revoke all on function schule.kind_s1_flug_gesetzt(bigint, bigint) from anon$ks1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ks1x$revoke all on function schule.kind_s1_flug_gesetzt(bigint, bigint) from authenticated$ks1x$; end if;
    execute $ks1x$comment on function schule.kind_s1_flug_gesetzt(bigint, bigint) is 'KIND-S1: Datum „Kann er“ / „Kann er – aber wiederholen“ eines Flugs (soweit gespeichert) – nur lesen'$ks1x$;
    execute replace(pg_get_functiondef(to_regprocedure('api.schule_lernstand(text, jsonb)')), '''woche'', (select jsonb_build_object(''aufgaben'', count(*), ''richtig'', count(*) filter (where v.richtig), ''mit_tipp'', count(*) filter (where v.hilfe > 0))', '''tage'', schule.kind_s1_tage(v_l, null), ''landungen'', schule.kind_s1_landungen(v_l), /* KIND-S1 */
    ''woche'', (select jsonb_build_object(''aufgaben'', count(*), ''richtig'', count(*) filter (where v.richtig), ''mit_tipp'', count(*) filter (where v.hilfe > 0))');
    execute $ks1x$alter function api.schule_lernstand(text, jsonb) set jit to 'off'$ks1x$;
    execute replace(pg_get_functiondef(to_regprocedure('schule.reise_karte(bigint)')), '''stempel'', v_stempel is not null, ''stempel_am'', v_stempel, ''golden'', v_golden,', '''stempel'', v_stempel is not null, ''stempel_am'', v_stempel, ''golden'', v_golden, ''test_offen'', coalesce((v_stufe->>''test_offen'')::boolean, false), /* KIND-S1 */
        ''kann_schon_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''kann_schon_am'', ''wdh_gesetzt_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''wdh_gesetzt_am'',');
    execute $ks1x$alter function schule.reise_karte(bigint) set jit to 'off'$ks1x$;
    v_kurz := 'eingespielt';
  end if;
  -- Selbstprüfung: Stellen da, Funktionen im Stand, Reisekarte je aktivem Kind: alle bisherigen Felder unverändert, neue Felder da; Lernstand-Teile je Kind
  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('api.schule_lernstand(text, jsonb)'));
  if ((length(d) - length(replace(d, '''tage'', schule.kind_s1_tage(v_l, null), ''landungen'', schule.kind_s1_landungen(v_l), /* KIND-S1 */
    ''woche'', (select jsonb_build_object(''aufgaben'', count(*), ''richtig'', count(*) filter (where v.richtig), ''mit_tipp'', count(*) filter (where v.hilfe > 0))', ''))) / 254) <> 1 then raise exception 'KIND-S1 ABBRUCH – nichts geändert: % nicht umgestellt', 'api.schule_lernstand(text, jsonb)'; end if;
  v_md5 := jsonb_set(v_md5, array['api.schule_lernstand(text, jsonb)'], to_jsonb((v_md5->>'api.schule_lernstand(text, jsonb)') || ' -> ' || md5(d)));
  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.reise_karte(bigint)'));
  if ((length(d) - length(replace(d, '''stempel'', v_stempel is not null, ''stempel_am'', v_stempel, ''golden'', v_golden, ''test_offen'', coalesce((v_stufe->>''test_offen'')::boolean, false), /* KIND-S1 */
        ''kann_schon_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''kann_schon_am'', ''wdh_gesetzt_am'', schule.kind_s1_flug_gesetzt(p_l, v_e)->''wdh_gesetzt_am'',', ''))) / 314) <> 1 then raise exception 'KIND-S1 ABBRUCH – nichts geändert: % nicht umgestellt', 'schule.reise_karte(bigint)'; end if;
  v_md5 := jsonb_set(v_md5, array['schule.reise_karte(bigint)'], to_jsonb((v_md5->>'schule.reise_karte(bigint)') || ' -> ' || md5(d)));
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.kind_s1_tage(bigint, date)')) is distinct from '4da392afcddd2303a530fbc947d4429e' then
    raise exception 'KIND-S1 ABBRUCH – nichts geändert: schule.kind_s1_tage(bigint, date) nicht im Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.kind_s1_landungen(bigint)')) is distinct from 'b4dacac231e06e94cd408b5b9b6261b0' then
    raise exception 'KIND-S1 ABBRUCH – nichts geändert: schule.kind_s1_landungen(bigint) nicht im Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.kind_s1_flug_gesetzt(bigint, bigint)')) is distinct from '3d3e9bb071ad2f3b81bf6b3953224738' then
    raise exception 'KIND-S1 ABBRUCH – nichts geändert: schule.kind_s1_flug_gesetzt(bigint, bigint) nicht im Stand'; end if;
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_nach := schule.reise_karte(r.id);
    -- ohne die neuen Felder je Flug muss die Reisekarte gleich sein wie vorher
    if (select jsonb_set(v_nach, '{kontinente}', coalesce((select jsonb_agg(jsonb_set(k, '{fluege}', coalesce((select jsonb_agg(f - array['test_offen', 'kann_schon_am', 'wdh_gesetzt_am'] order by o)
                                         from jsonb_array_elements(k->'fluege') with ordinality q(f, o)), '[]'::jsonb)) order by ko)
                                         from jsonb_array_elements(v_nach->'kontinente') with ordinality p(k, ko)), '[]'::jsonb))) is distinct from v_vor->(r.id::text)
       and n_alt > 0 then
      raise exception 'KIND-S1 ABBRUCH – nichts geändert: Reisekarte für Kind % hat bisherige Felder geändert', r.id; end if;
    if exists (select 1 from jsonb_array_elements(v_nach->'kontinente') k, jsonb_array_elements(k->'fluege') f where not f ? 'test_offen') then
      raise exception 'KIND-S1 ABBRUCH – nichts geändert: Reisekarte für Kind % ohne test_offen', r.id; end if;
    v_t := schule.kind_s1_tage(r.id, null);
    if jsonb_array_length(v_t) <> 14 or (v_t->13->>'datum')::date <> schule.heute_tag(r.id) then
      raise exception 'KIND-S1 ABBRUCH – nichts geändert: tage für Kind % unstimmig', r.id; end if;
    n_k := n_k + 1;
    v_kurz := v_kurz || format('; K%s: LT %s, BK %s (h %s), gel %s, FT %s, Land %s, to %s, ks %s', r.id,
      (select count(*) from jsonb_array_elements(v_t) x where (x->>'lerntag')::boolean), (select sum((x->>'bordkarten')::int) from jsonb_array_elements(v_t) x),
      v_t->13->>'bordkarten', (select sum((x->>'etappen_gelandet')::int) from jsonb_array_elements(v_t) x),
      (select sum((x->>'fluege_bestanden')::int) from jsonb_array_elements(v_t) x),
      (select count(*) from jsonb_each(schule.kind_s1_landungen(r.id)) e, jsonb_each(e.value) l),
      (select count(*) from jsonb_array_elements(v_nach->'kontinente') k, jsonb_array_elements(k->'fluege') f where (f->>'test_offen')::boolean),
      (select count(*) from jsonb_array_elements(v_nach->'kontinente') k, jsonb_array_elements(k->'fluege') f where f->>'kann_schon_am' is not null));
  end loop;
  raise exception '%', left(format('KIND-S1 PROBELAUF bestanden – md5 %s – %s (LT Lerntage, BK Bordkarten, h heute, gel eigene Landungen, FT Flugtests – je 14 Ortstage; Land gespeicherte Landungen, to test_offen, ks Kann-er-Datum) – ALLES zurückgerollt', v_md5, v_kurz), 590);
end $ks1$;
