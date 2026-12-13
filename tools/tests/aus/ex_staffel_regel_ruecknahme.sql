-- EX-STAFFEL-REGEL Rücknahme. Probelauf = diese Datei mit v_probe = true (rollt alles zurück). Erzeugt von tools/expedition_staffel.py; Konzept: inhalte/plan/expeditionen-staffelung.md.
-- Entfernt Regel + Katalogzeile expedition_abstand_lerntage und stellt einst_lesen (md5 5f28b5757c2c35c5814626710917db4a) wieder her. Zustand C (eingespielt) -> A; ist A, passiert nichts; sonst Abbruch.
-- Der gesetzte Wert geht verloren (Standard ohne Regel: 15 im Code). Protokollzeilen der Regel bleiben (nicht im Katalog sichtbar).
do $ex$
declare
  v_probe boolean := false;   -- true = Probelauf: am Ende ALLES zurückrollen
  k constant text := 'expedition_abstand_lerntage'; r record; fehler text[] := '{}'; v_z text; v_f text; v_m text; v_n0 int; v_s0 int; v_e text := ''; v_w text; v_y jsonb; v_t text; a0 text[]; a1 text[]; v_rev int;
  v_q constant text := $vq$select array[
    coalesce((select md5((to_jsonb(c) - 'revision' - 'geaendert_am')::text) from schule.regel_katalog c where c.schluessel = 'expedition_abstand_lerntage'), '-'),
    coalesce((select md5(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel <> 'expedition_abstand_lerntage'), '-'),
    coalesce((select md5(string_agg(to_jsonb(x)::text, '|' order by x.schluessel collate "C")) from schule.regel x where x.schluessel <> 'expedition_abstand_lerntage'), '-'),
    coalesce((select md5(string_agg(p.oid::regprocedure::text || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') || p.prolang::text || p.prorettype::text || p.proargtypes::text
       || case when p.proname = 'einst_lesen' and p.pronamespace = 'schule'::regnamespace then '' else md5(p.prosrc) end, chr(10) order by p.oid::regprocedure::text collate "C")) from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace)), '-'),
    coalesce((select md5(string_agg(md5(x::text), '|' order by x::text collate "C")) from schule.expedition_angebot x), '-'),
    coalesce((select md5(string_agg(md5(x::text), '|' order by x::text collate "C")) from schule.lerntag x), '-'),
    coalesce((select md5(string_agg(md5(x::text), '|' order by x.id)) from schule.regel_protokoll x where x.schluessel <> 'expedition_abstand_lerntage'), '-')]$vq$;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null or to_regclass('schule.expedition_angebot') is null or to_regclass('schule.lerntag') is null or to_regclass('schule.regel_protokoll') is null then
    raise exception 'EX-STAFFEL-REGEL-RUECKNAHME ABBRUCH – nichts geändert: Tabellen fehlen'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    ('schule.einst_wert_fehler(schule.regel_katalog, jsonb)', 'd51b40cb54023d2cc4f05e4fa0297885'), ('schule.einst_regel_geaendert()', '6a5f10cd9d5cdd43f068fea30ad622b9'), ('schule.wd_regel(text, integer)', 'b2e045da0269f7c06d0c89e96fea1dcf')) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()')
                    and pg_get_triggerdef(t.oid) = 'CREATE TRIGGER regel_einst_revision AFTER INSERT OR DELETE OR UPDATE ON schule.regel FOR EACH ROW EXECUTE FUNCTION schule.einst_regel_geaendert()')
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then fehler := fehler || text 'Trigger nicht wie erwartet'; end if;
  if cardinality(fehler) > 0 then raise exception 'EX-STAFFEL-REGEL-RUECKNAHME ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));   -- gleiche Sperre wie die Einstellungsseite
  perform 1 from schule.regel x where x.schluessel = k for update;
  perform 1 from schule.regel_katalog c where c.schluessel = k for update;
  v_f := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()'));
  v_z := case when v_f is not distinct from '5f28b5757c2c35c5814626710917db4a' and not exists (select 1 from schule.regel where schluessel = k) and not exists (select 1 from schule.regel_katalog where schluessel = k) then 'A'
              when v_f is not distinct from '4b2c32daef814d33755dd06bdc0045b8' and exists (select 1 from schule.regel where schluessel = k) and exists (select 1 from schule.regel_katalog where schluessel = k) then 'C' else 'X' end;
  if v_z = 'X' then raise exception 'EX-STAFFEL-REGEL-RUECKNAHME ABBRUCH – nichts geändert: Zustand weder A (wie live / zurückgenommen) noch C (eingespielt): einst_lesen %, Regel %, Katalogzeile %', coalesce(v_f, 'fehlt'),
    (select count(*) from schule.regel where schluessel = k), (select count(*) from schule.regel_katalog where schluessel = k); end if;
  v_w := (select x.wert #>> '{}' from schule.regel x where x.schluessel = k);
  if v_z = 'C' and (v_w is null or (select jsonb_typeof(x.wert) from schule.regel x where x.schluessel = k) <> 'number' or v_w !~ '^[0-9]+$' or v_w::int > 40) then
    raise exception 'EX-STAFFEL-REGEL-RUECKNAHME ABBRUCH – nichts geändert: %: Wert fehlt oder ist keine Zahl 0 bis 40', k; end if;
  v_n0 := (select count(*) from schule.regel_katalog); v_s0 := (select count(*) from schule.regel_katalog where schreibbar);   -- relative Zählung, keine festen Zahlen
  v_rev := (select c.revision from schule.regel_katalog c where c.schluessel = k);
  execute v_q into a0;
  if v_z = 'C' then
    delete from schule.regel_katalog where schluessel = k;
    delete from schule.regel where schluessel = k;
    execute format('create or replace function schule.einst_lesen() returns jsonb language plpgsql stable set search_path to '''' set jit to ''off'' as %L',
      replace(replace((select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()')), $q$"1": "Anzeigegrenzen des Cockpits, alle Sterne-Tarife und der Abstand der Expeditionen"$q$, $q$"1": "Anzeigegrenzen des Cockpits und alle Sterne-Tarife"$q$), $q$"advent": "Advent", "expedition": "Expeditionen"}'$q$, $q$"advent": "Advent"}'$q$));
    v_m := 'zurückgenommen (Regel, Katalogzeile, Seitentexte)';
  else v_m := 'schon zurückgenommen, nichts geändert'; end if;
  execute v_q into a1;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()')) is distinct from '5f28b5757c2c35c5814626710917db4a' or a1[1] is distinct from '-' or a1[2] is distinct from a0[2] or a1[3] is distinct from a0[3] or a1[4] is distinct from a0[4]
     or a1[5] is distinct from a0[5] or a1[6] is distinct from a0[6] or a1[7] is distinct from a0[7]
     or (select count(*) from schule.regel_katalog) <> v_n0 - (case v_z when 'C' then 1 else 0 end) or (select count(*) from schule.regel_katalog where schreibbar) <> v_s0 - (case v_z when 'C' then 1 else 0 end)
     or exists (select 1 from schule.regel where schluessel = k) then
    raise exception 'EX-STAFFEL-REGEL-RUECKNAHME ABBRUCH – nichts geändert: Selbstprüfung der Rücknahme nicht bestanden'; end if;
  if v_probe then raise exception 'EX-STAFFEL-REGEL-RUECKNAHME PROBELAUF bestanden – alles zurückgerollt (nichts geändert): %', v_m; end if;
  raise notice 'EX-STAFFEL-REGEL-RUECKNAHME: %', v_m;
end
$ex$;
