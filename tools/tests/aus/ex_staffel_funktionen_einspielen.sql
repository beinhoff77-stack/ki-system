-- EX-STAFFEL-FUNKTIONEN: höchstens eine neue Expedition je N Lerntage (N = Regel expedition_abstand_lerntage, Standard 15; 0 = aus). Probelauf = diese Datei mit v_probe = true (rollt alles zurück). Erzeugt von tools/expedition_staffel.py; Konzept: inhalte/plan/expeditionen-staffelung.md.
-- Neu: expedition_wartend, expedition_staffel_nachziehen, expedition_staffel, expedition_lerntag_ausloesen, Trigger expedition_lerntag_angebot (AFTER INSERT schule.lerntag). Geändert (Inhalt gebunden): expedition_zustand b800c7da -> 94747a3b, expedition_angebot_pruefen 1c943952 -> 8a6f4183, expedition_stand b8886865 -> 97224b7c.
-- Keine neue Spalte: angeboten = Zeile in expedition_angebot, wartend = Voraussetzungen erfüllt ohne Zeile. Bestand: sichtbare zeilenlose Expeditionen bekommen vorher ihre Zeile (Sichtbarkeit je Kind und Expedition vorher = nachher, geprüft). Zustände A (live) / C (eingespielt), sonst Abbruch.
-- Vorher/nachher: Fingerabdrücke (Sichtbarkeit, Stand, Funktionen, 11 Tabellen), alte Angebotszeilen unverändert, xmin. Nicht erkannt: Löschungen in Tabellen ohne Fingerabdruck.
do $ex$
declare
  v_probe boolean := false;   -- true = Probelauf: am Ende ALLES zurückrollen
  r record; fehler text[] := '{}'; v_z text; v_m text; v_d text; v_bf int := 0; v_n int; v_i int; v_tx text := (txid_current() % 4294967296)::text; a0 text[]; a1 text[]; v_rows0 text[]; v_cnt0 int; v_acl text;
  v_nm constant text[] := array['sichtbar', 'stand', 'angebot', 'funktionen', 'attribute', 'lernender', 'lerntag', 'expedition', 'karte_stand', 'aufgabe', 'versuch', 'thema', 'einheit', 'regel', 'regel_katalog', 'sterne'];
  v_q text := $vq$select array[
    coalesce((select md5(string_agg(l.id || ':' || x.id || ':' || coalesce(schule.expedition_zustand(l.id, x), '-'), ',' order by l.id, x.id)) from schule.lernender l cross join schule.expedition x), '-'),
    coalesce((select md5(string_agg((schule.expedition_stand(l.id) - 'abstand_lerntage' - 'wartend' - 'bald_lerntage')::text, '|' order by l.id)) from schule.lernender l), '-'),
    coalesce((select md5(string_agg(md5(x::text), '|' order by x::text collate "C")) from schule.expedition_angebot x), '-'),
    coalesce((select md5(string_agg(p.oid::regprocedure::text || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') || p.prolang::text || p.prorettype::text || p.proargtypes::text || md5(p.prosrc), chr(10) order by p.oid::regprocedure::text collate "C"))
       from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace) and p.proname not in ('expedition_wartend', 'expedition_staffel_nachziehen', 'expedition_staffel', 'expedition_lerntag_ausloesen', 'expedition_zustand', 'expedition_angebot_pruefen', 'expedition_stand')), '-'),
    coalesce((select md5(string_agg(p.proname || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') || p.prolang::text || p.prorettype::text || p.proargtypes::text, chr(10) order by p.proname))
       from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ('expedition_zustand', 'expedition_angebot_pruefen', 'expedition_stand')), '-')$vq$;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  for r in select unnest(array['lernender', 'lerntag', 'expedition', 'karte_stand', 'aufgabe', 'versuch', 'thema', 'einheit', 'regel', 'regel_katalog', 'sterne']) t loop v_q := v_q || format($f$, coalesce((select md5(string_agg(md5(x::text), '|' order by x::text collate "C")) from schule.%I x), '-')$f$, r.t); end loop; v_q := v_q || ']';
  if to_regclass('schule.expedition_angebot') is null or to_regclass('schule.lerntag') is null or to_regclass('schule.karte_stand') is null or to_regclass('schule.regel') is null then
    raise exception 'EX-STAFFEL-FUNKTIONEN ABBRUCH – nichts geändert: Tabellen fehlen'; end if;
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
  if cardinality(fehler) > 0 then raise exception 'EX-STAFFEL-FUNKTIONEN ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  lock table schule.expedition_angebot in share row exclusive mode;   -- keine Angebote und keine Landungen währenddessen
  v_z := case when (select count(*) from (values ('schule.expedition_zustand(bigint, schule.expedition)', 'b800c7da5e544086902cfd868d81c950'), ('schule.expedition_angebot_pruefen(bigint, bigint)', '1c943952b7914d98e4793458d36c1f71'), ('schule.expedition_stand(bigint)', 'b8886865b581823641bb173af4cd52bf')) b(f, m) join pg_proc p on p.oid = to_regprocedure(b.f) and md5(p.prosrc) = b.m) = 3
                and (select count(*) from unnest(array['schule.expedition_wartend(bigint)', 'schule.expedition_staffel_nachziehen(bigint)', 'schule.expedition_staffel(bigint)', 'schule.expedition_lerntag_ausloesen()']) f where to_regprocedure(f) is not null) = 0 and not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and not t.tgisinternal) then 'A'
              when (select count(*) from (values ('schule.expedition_zustand(bigint, schule.expedition)', '94747a3bcaf2a15a17f81bd81369e155'), ('schule.expedition_angebot_pruefen(bigint, bigint)', '8a6f418383f1c0a8ed05da70feed6d4e'), ('schule.expedition_stand(bigint)', '97224b7ca3e7b0f66832be5f20559f3b'), ('schule.expedition_wartend(bigint)', '5e02d9456a7fa073660f462a7b248811'), ('schule.expedition_staffel_nachziehen(bigint)', '2f33522062b6f43aef3ba0178f7a0d13'), ('schule.expedition_staffel(bigint)', '39bd99c4afeb41da7cee06553cd5205b'), ('schule.expedition_lerntag_ausloesen()', 'd7e48f2f44c2dc1c7165c89fd7a6a5aa')) b(f, m) join pg_proc p on p.oid = to_regprocedure(b.f) and md5(p.prosrc) = b.m) = 7
                and (select count(*) from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and not t.tgisinternal and t.tgname = 'expedition_lerntag_angebot' and t.tgenabled = 'O'
                       and t.tgfoid = to_regprocedure('schule.expedition_lerntag_ausloesen()') and pg_get_triggerdef(t.oid) = 'CREATE TRIGGER expedition_lerntag_angebot AFTER INSERT ON schule.lerntag FOR EACH ROW EXECUTE FUNCTION schule.expedition_lerntag_ausloesen()') = 1
                and (select count(*) from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and not t.tgisinternal) = 1 then 'C' else 'X' end;
  if v_z = 'X' then raise exception 'EX-STAFFEL-FUNKTIONEN ABBRUCH – nichts geändert: Zustand weder A (wie live / zurückgenommen) noch C (eingespielt): Funktionen oder Trigger auf schule.lerntag sind anders'; end if;
  v_rows0 := array(select x::text from schule.expedition_angebot x order by x::text collate "C"); v_cnt0 := cardinality(v_rows0);
  execute v_q into a0;
  if v_z = 'A' then
    for r in select * from (values ($kb$CREATE OR REPLACE FUNCTION schule.expedition_wartend(p_l bigint)
 RETURNS TABLE(id bigint, schluessel text, bereit timestamp with time zone)
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- STAFFEL: bereit = Voraussetzungen erfüllt, noch keine Angebotszeile; bereit-Zeit = späteste Landung ('infinity' wenn unbekannt)
  select x.id, x.schluessel, coalesce((select max(k.sitzt_am) from jsonb_array_elements(x.voraussetzungen) v
                     join schule.thema t on coalesce(t.teil_stamm, t.id) = schule.thema_familie((v->>'thema_id')::bigint)
                     join schule.einheit e on e.thema_id = t.id
                     join schule.karte_stand k on k.einheit_id = e.id and k.lernender_id = p_l and k.lernziel = v->>'lernziel' and k.sitzt), 'infinity'::timestamptz) bereit
    from schule.expedition x
   where schule.expedition_sichtbar(p_l, x) and schule.expedition_voraussetzungen_ok(p_l, x)
     and not exists (select 1 from schule.expedition_angebot a where a.lernender_id = p_l and a.expedition_id = x.id)
     and coalesce(schule.expedition_zustand(p_l, x), 'angeboten') = 'angeboten';
$function$$kb$), ($kb$CREATE OR REPLACE FUNCTION schule.expedition_staffel_nachziehen(p_l bigint)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_abst int := schule.wd_regel('expedition_abstand_lerntage', 15); v_letzte timestamptz; v_n int;
begin
  -- STAFFEL: höchstens EINE wartende Expedition frei, wenn seit dem letzten Angebot N Lerntage vergangen sind (N = 0: alle)
  if p_l is null then return 0; end if;
  perform pg_advisory_xact_lock(hashtext('schule.expedition_staffel'), (p_l % 2000000000)::int);   -- eine Vergabe je Kind zur Zeit
  if v_abst > 0 then
    select max(a.angeboten_am) into v_letzte from schule.expedition_angebot a where a.lernender_id = p_l;
    if v_letzte is not null and schule.lerntage_seit(p_l, v_letzte) < v_abst then return 0; end if;
  end if;
  insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am)
  select p_l, w.id, case when v_abst > 0 then now() else coalesce(nullif(w.bereit, 'infinity'), now()) end
    from schule.expedition_wartend(p_l) w order by w.bereit, w.id limit case when v_abst > 0 then 1 else 2147483647 end
  on conflict (lernender_id, expedition_id) do nothing;
  get diagnostics v_n = row_count;
  return v_n;
end $function$$kb$), ($kb$CREATE OR REPLACE FUNCTION schule.expedition_staffel(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- STAFFEL: Anzeige „bald“: wartend = Schlüssel in Vergabe-Reihenfolge, bald_lerntage = Lerntage bis zur nächsten Vergabe (mindestens 1)
  with n as (select schule.wd_regel('expedition_abstand_lerntage', 15) abst, (select max(a.angeboten_am) from schule.expedition_angebot a where a.lernender_id = p_l) letzte),
       w as (select * from schule.expedition_wartend(p_l))
  select jsonb_build_object('abstand_lerntage', n.abst,
           'wartend', case when n.abst > 0 then coalesce((select jsonb_agg(w.schluessel order by w.bereit, w.id) from w), '[]'::jsonb) else '[]'::jsonb end,
           'bald_lerntage', case when n.abst > 0 and exists (select 1 from w)
                                 then case when n.letzte is null then 1 else greatest(n.abst - schule.lerntage_seit(p_l, n.letzte), 1) end end)
    from n;
$function$$kb$), ($kb$CREATE OR REPLACE FUNCTION schule.expedition_lerntag_ausloesen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  -- STAFFEL: zweiter Anstoß beim ersten Versuch eines Lerntags; ein Fehler hier darf die Antwort nie verlieren (nur Warnung)
  if new.fach = 'Mathematik' then
    begin perform schule.expedition_staffel_nachziehen(new.lernender_id);
    exception when others then raise warning 'expedition_staffel: %', sqlerrm; end;
  end if;
  return null;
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
              when schule.expedition_voraussetzungen_ok(p_lernender, x)
                   and (schule.wd_regel('expedition_abstand_lerntage', 15) <= 0   -- STAFFEL: sichtbar erst mit Angebotszeile (0 = keine Staffelung wie früher)
                        or exists (select 1 from schule.expedition_angebot a where a.lernender_id = p_lernender and a.expedition_id = x.id)) then 'angeboten'
              else null end;
$function$$kb$), ($kb$CREATE OR REPLACE FUNCTION schule.expedition_angebot_pruefen(p_l bigint, p_thema bigint DEFAULT NULL::bigint)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_n int;
begin
  if schule.wd_regel('expedition_abstand_lerntage', 15) > 0 then   -- STAFFEL: höchstens eine neue Expedition je N Lerntage; bei 0 der alte Weg unten
    return schule.expedition_staffel_nachziehen(p_l);
  end if;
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
end $function$$kb$), ($kb$CREATE OR REPLACE FUNCTION schule.expedition_stand(p_l bigint)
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
    'angebote', (select coalesce(jsonb_agg(jsonb_build_object('expedition_id', id, 'zustand', zustand) || an order by id), '[]') from x where an->>'angeboten_am' is not null)) || schule.expedition_staffel(p_l);   -- STAFFEL: abstand_lerntage, wartend, bald_lerntage
$function$$kb$)) t(d) loop execute r.d; end loop;
    foreach v_m in array array['schule.expedition_wartend(bigint)', 'schule.expedition_staffel_nachziehen(bigint)', 'schule.expedition_staffel(bigint)', 'schule.expedition_lerntag_ausloesen()'] loop execute format('revoke all on function %s from public', v_m); end loop;
    insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am)   -- Bestand: schon sichtbare, aber zeilenlose Expeditionen bekommen ihre Zeile (bleiben sichtbar)
    select l.id, w.id, coalesce(nullif(w.bereit, 'infinity'), now()) from schule.lernender l cross join lateral schule.expedition_wartend(l.id) w;
    get diagnostics v_bf = row_count;
    execute $kb$CREATE TRIGGER expedition_lerntag_angebot AFTER INSERT ON schule.lerntag FOR EACH ROW EXECUTE FUNCTION schule.expedition_lerntag_ausloesen()$kb$;
    v_m := 'eingespielt: 4 Funktionen neu, 3 geändert, Trigger auf schule.lerntag, ' || v_bf || ' Bestandsangebote';
  else v_m := 'schon eingespielt, nichts geändert'; end if;
  execute v_q into a1;
  select string_agg(v_nm[i], ', ') into v_d from generate_subscripts(a0, 1) i where a0[i] is distinct from a1[i] and v_nm[i] <> 'angebot' ;
  if v_d is not null then raise exception 'EX-STAFFEL-FUNKTIONEN ABBRUCH – nichts geändert: Selbstprüfung: Fingerabdruck geändert bei: %', v_d; end if;
  if exists (select 1 from unnest(v_rows0) u where not exists (select 1 from schule.expedition_angebot x where x::text = u)) or (select count(*) from schule.expedition_angebot) <> v_cnt0 + v_bf then
    raise exception 'EX-STAFFEL-FUNKTIONEN ABBRUCH – nichts geändert: Selbstprüfung: vorhandene Angebotszeilen verändert oder gelöscht, oder Zeilenzahl nicht Vorher + %', v_bf; end if;
  for r in select c.relname from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r' and c.relname <> 'expedition_angebot' loop   -- Nebenwirkung: neue/geänderte Zeilen anderer Tabellen
    execute format('select count(*) from schule.%I where xmin::text = $1', r.relname) into v_n using v_tx;
    if v_n > 0 then raise exception 'EX-STAFFEL-FUNKTIONEN ABBRUCH – nichts geändert: Zeilen in schule.% neu oder geändert (%)', r.relname, v_n; end if;
  end loop;
  for r in select p.proname, p.proacl::text a, p.proowner::regrole::text o from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ('expedition_wartend', 'expedition_staffel_nachziehen', 'expedition_staffel', 'expedition_lerntag_ausloesen') loop
    if r.a is distinct from '{' || r.o || '=X/' || r.o || '}' then raise exception 'EX-STAFFEL-FUNKTIONEN ABBRUCH – nichts geändert: Rechte von % nicht auf den Eigentümer beschränkt (%)', r.proname, r.a; end if;
  end loop;
  if exists (select 1 from schule.lernender l where jsonb_typeof(schule.expedition_staffel(l.id)->'wartend') is distinct from 'array' or not (schule.expedition_stand(l.id) ?& array['abstand_lerntage', 'wartend', 'bald_lerntage'])) then
    raise exception 'EX-STAFFEL-FUNKTIONEN ABBRUCH – nichts geändert: Stand liefert die neuen Felder nicht'; end if;
  if v_probe then raise exception 'EX-STAFFEL-FUNKTIONEN PROBELAUF bestanden – alles zurückgerollt (nichts geändert): %', v_m; end if;
  raise notice 'EX-STAFFEL-FUNKTIONEN: %', v_m;
end
$ex$;
