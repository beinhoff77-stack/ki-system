-- EX-STAFFEL-FUNKTIONEN Rücknahme. Probelauf = diese Datei mit v_probe = true (rollt alles zurück). Erzeugt von tools/expedition_staffel.py; Konzept: inhalte/plan/expeditionen-staffelung.md.
-- Stellt expedition_zustand, expedition_angebot_pruefen, expedition_stand im alten Text wieder her (md5 b800c7da / 1c943952 / b8886865), entfernt Trigger expedition_lerntag_angebot und die 4 neuen Funktionen.
-- Zustand C -> A; ist A, passiert nichts; sonst Abbruch. Angebotszeilen (auch die vom Einspielen) bleiben unverändert; wartende Expeditionen werden dadurch wieder sichtbar (wie vor der Staffelung). Fingerabdruck „sichtbar“ darf sich ändern, alles andere nicht.
do $ex$
declare
  v_probe boolean := false;   -- true = Probelauf: am Ende ALLES zurückrollen
  r record; fehler text[] := '{}'; v_z text; v_m text; v_d text; v_bf int := 0; v_n int; v_i int; v_tx text := (txid_current() % 4294967296)::text; a0 text[]; a1 text[]; v_rows0 text[]; v_cnt0 int; v_acl text;
  v_nm constant text[] := array['sichtbar', 'stand', 'angebot', 'funktionen', 'attribute', 'lernender', 'lerntag', 'expedition', 'karte_stand', 'aufgabe', 'versuch', 'thema', 'einheit', 'regel', 'regel_katalog', 'sterne'];
  v_q text := $vq$select array[
    coalesce((select md5(string_agg(l.id || ':' || x.id || ':' || coalesce(schule.expedition_zustand(l.id, x), '-'), ',' order by l.id, x.id)) from schule.lernender l cross join schule.expedition x), '-'),
    coalesce((select md5(string_agg((schule.expedition_stand(l.id) - 'abstand_lerntage' - 'wartend' - 'bald_lerntage' - 'angebote')::text, '|' order by l.id)) from schule.lernender l), '-'),
    coalesce((select md5(string_agg(md5(x::text), '|' order by x::text collate "C")) from schule.expedition_angebot x), '-'),
    coalesce((select md5(string_agg(p.oid::regprocedure::text || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') || p.prolang::text || p.prorettype::text || p.proargtypes::text || md5(p.prosrc), chr(10) order by p.oid::regprocedure::text collate "C"))
       from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace) and p.proname not in ('expedition_wartend', 'expedition_staffel_nachziehen', 'expedition_staffel', 'expedition_lerntag_ausloesen', 'expedition_zustand', 'expedition_angebot_pruefen', 'expedition_stand')), '-'),
    coalesce((select md5(string_agg(p.proname || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') || p.prolang::text || p.prorettype::text || p.proargtypes::text, chr(10) order by p.proname))
       from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ('expedition_zustand', 'expedition_angebot_pruefen', 'expedition_stand')), '-')$vq$;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  for r in select unnest(array['lernender', 'lerntag', 'expedition', 'karte_stand', 'aufgabe', 'versuch', 'thema', 'einheit', 'regel', 'regel_katalog', 'sterne']) t loop v_q := v_q || format($f$, coalesce((select md5(string_agg(md5(x::text), '|' order by x::text collate "C")) from schule.%I x), '-')$f$, r.t); end loop; v_q := v_q || ']';
  if to_regclass('schule.expedition_angebot') is null or to_regclass('schule.lerntag') is null or to_regclass('schule.karte_stand') is null or to_regclass('schule.regel') is null then
    raise exception 'EX-STAFFEL-FUNKTIONEN-RUECKNAHME ABBRUCH – nichts geändert: Tabellen fehlen'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    ('schule.expedition_voraussetzungen_ok(bigint, schule.expedition)', '5eabe88fb9007c93626d81e009c232b5'),
    ('schule.expedition_sichtbar(bigint, schule.expedition)', '9c8fb63c88e4a129003e56c6743c0f25'),
    ('schule.expedition_teil_erledigt(bigint, bigint)', '097bf0f8dba86e0d8c17adda7c294b5e'),
    ('schule.expedition_angebot_json(bigint, bigint)', '56a520827395d2c4f27388a06ee61577'),
    ('schule.expedition_angebot_ausloesen()', '389cac8c392197cc787b7d84ab3ead9e'),
    ('schule.lerntage_seit(bigint, timestamp with time zone)', 'c6f92b1d1abd717190eab1ec131f5bf8'),
    ('schule.wd_regel(text, integer)', 'b2e045da0269f7c06d0c89e96fea1dcf'),
    ('schule.thema_familie(bigint)', '4e851dc9817062c0905536e33eafd385'),
    ('schule.kind_heute(bigint)', 'e7e31d798eddef2d741d90d9adf37ddd')) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and t.tgname = 'karte_expedition_angebot' and t.tgenabled = 'O' and t.tgfoid = to_regprocedure('schule.expedition_angebot_ausloesen()')
                    and pg_get_triggerdef(t.oid) = 'CREATE TRIGGER karte_expedition_angebot AFTER INSERT OR UPDATE OF sitzt ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.expedition_angebot_ausloesen()')
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.expedition_angebot'::regclass and not t.tgisinternal) then fehler := fehler || text 'Trigger auf karte_stand/expedition_angebot nicht wie erwartet'; end if;
  if cardinality(fehler) > 0 then raise exception 'EX-STAFFEL-FUNKTIONEN-RUECKNAHME ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  lock table schule.expedition_angebot in share row exclusive mode;   -- keine Angebote und keine Landungen währenddessen
  v_z := case when (select count(*) from (values ('schule.expedition_zustand(bigint, schule.expedition)', 'b800c7da5e544086902cfd868d81c950'), ('schule.expedition_angebot_pruefen(bigint, bigint)', '1c943952b7914d98e4793458d36c1f71'), ('schule.expedition_stand(bigint)', 'b8886865b581823641bb173af4cd52bf')) b(f, m) join pg_proc p on p.oid = to_regprocedure(b.f) and md5(p.prosrc) = b.m) = 3
                and (select count(*) from unnest(array['schule.expedition_wartend(bigint)', 'schule.expedition_staffel_nachziehen(bigint)', 'schule.expedition_staffel(bigint)', 'schule.expedition_lerntag_ausloesen()']) f where to_regprocedure(f) is not null) = 0 and not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and not t.tgisinternal) then 'A'
              when (select count(*) from (values ('schule.expedition_zustand(bigint, schule.expedition)', '94747a3bcaf2a15a17f81bd81369e155'), ('schule.expedition_angebot_pruefen(bigint, bigint)', '8a6f418383f1c0a8ed05da70feed6d4e'), ('schule.expedition_stand(bigint)', '97224b7ca3e7b0f66832be5f20559f3b'), ('schule.expedition_wartend(bigint)', '5e02d9456a7fa073660f462a7b248811'), ('schule.expedition_staffel_nachziehen(bigint)', '16e276d2003b0ee12de12659c9274d32'), ('schule.expedition_staffel(bigint)', '39bd99c4afeb41da7cee06553cd5205b'), ('schule.expedition_lerntag_ausloesen()', 'd7e48f2f44c2dc1c7165c89fd7a6a5aa')) b(f, m) join pg_proc p on p.oid = to_regprocedure(b.f) and md5(p.prosrc) = b.m) = 7
                and (select count(*) from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and not t.tgisinternal and t.tgname = 'expedition_lerntag_angebot' and t.tgenabled = 'O'
                       and t.tgfoid = to_regprocedure('schule.expedition_lerntag_ausloesen()') and pg_get_triggerdef(t.oid) = 'CREATE TRIGGER expedition_lerntag_angebot AFTER INSERT ON schule.lerntag FOR EACH ROW EXECUTE FUNCTION schule.expedition_lerntag_ausloesen()') = 1
                and (select count(*) from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and not t.tgisinternal) = 1 then 'C' else 'X' end;
  if v_z = 'X' then raise exception 'EX-STAFFEL-FUNKTIONEN-RUECKNAHME ABBRUCH – nichts geändert: Zustand weder A (wie live / zurückgenommen) noch C (eingespielt): Funktionen oder Trigger auf schule.lerntag sind anders'; end if;
  v_rows0 := array(select x::text from schule.expedition_angebot x order by x::text collate "C"); v_cnt0 := cardinality(v_rows0);
  execute v_q into a0;
  if v_z = 'C' then
    drop trigger expedition_lerntag_angebot on schule.lerntag;
    for r in select * from (values ($kb$CREATE OR REPLACE FUNCTION schule.expedition_stand(p_l bigint)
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
$function$$kb$), ($kb$CREATE OR REPLACE FUNCTION schule.expedition_angebot_pruefen(p_l bigint, p_thema bigint DEFAULT NULL::bigint)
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
end $function$$kb$), ($kb$CREATE OR REPLACE FUNCTION schule.expedition_zustand(p_lernender bigint, x schule.expedition)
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
$function$$kb$)) t(d) loop execute r.d; end loop;
    foreach v_m in array array['schule.expedition_lerntag_ausloesen()', 'schule.expedition_staffel(bigint)', 'schule.expedition_staffel_nachziehen(bigint)', 'schule.expedition_wartend(bigint)'] loop execute format('drop function %s', v_m); end loop;
    v_m := 'zurückgenommen: Trigger und 4 Funktionen entfernt, 3 Funktionen im alten Text (Angebotszeilen bleiben)';
  else v_m := 'schon zurückgenommen, nichts geändert'; end if;
  execute v_q into a1;
  select string_agg(v_nm[i], ', ') into v_d from generate_subscripts(a0, 1) i where a0[i] is distinct from a1[i] and v_nm[i] <> 'angebot' and v_nm[i] <> 'sichtbar';
  if v_d is not null then raise exception 'EX-STAFFEL-FUNKTIONEN-RUECKNAHME ABBRUCH – nichts geändert: Selbstprüfung: Fingerabdruck geändert bei: %', v_d; end if;
  if exists (select 1 from unnest(v_rows0) u where not exists (select 1 from schule.expedition_angebot x where x::text = u)) or (select count(*) from schule.expedition_angebot) <> v_cnt0 + v_bf then
    raise exception 'EX-STAFFEL-FUNKTIONEN-RUECKNAHME ABBRUCH – nichts geändert: Selbstprüfung: vorhandene Angebotszeilen verändert oder gelöscht, oder Zeilenzahl nicht Vorher + %', v_bf; end if;
  for r in select c.relname from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r' and c.relname <> 'expedition_angebot' loop   -- Nebenwirkung: neue/geänderte Zeilen anderer Tabellen
    execute format('select count(*) from schule.%I where xmin::text = $1', r.relname) into v_n using v_tx;
    if v_n > 0 then raise exception 'EX-STAFFEL-FUNKTIONEN-RUECKNAHME ABBRUCH – nichts geändert: Zeilen in schule.% neu oder geändert (%)', r.relname, v_n; end if;
  end loop;
  if (select count(*) from (values ('schule.expedition_zustand(bigint, schule.expedition)', 'b800c7da5e544086902cfd868d81c950'), ('schule.expedition_angebot_pruefen(bigint, bigint)', '1c943952b7914d98e4793458d36c1f71'), ('schule.expedition_stand(bigint)', 'b8886865b581823641bb173af4cd52bf')) b(f, m) join pg_proc p on p.oid = to_regprocedure(b.f) and md5(p.prosrc) = b.m) <> 3
     or (select count(*) from unnest(array['schule.expedition_wartend(bigint)', 'schule.expedition_staffel_nachziehen(bigint)', 'schule.expedition_staffel(bigint)', 'schule.expedition_lerntag_ausloesen()']) f where to_regprocedure(f) is not null) > 0 or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and not t.tgisinternal) then
    raise exception 'EX-STAFFEL-FUNKTIONEN-RUECKNAHME ABBRUCH – nichts geändert: Selbstprüfung der Rücknahme nicht bestanden'; end if;
  if v_probe then raise exception 'EX-STAFFEL-FUNKTIONEN-RUECKNAHME PROBELAUF bestanden – alles zurückgerollt (nichts geändert): %', v_m; end if;
  raise notice 'EX-STAFFEL-FUNKTIONEN-RUECKNAHME: %', v_m;
end
$ex$;
