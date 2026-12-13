-- EX-STAFFEL-REGEL: Regel expedition_abstand_lerntage (Standard 15, 0 = aus) samt Katalogzeile und Texten der Einstellungsseite. Probelauf = diese Datei mit v_probe = true (rollt alles zurück). Erzeugt von tools/expedition_staffel.py; Konzept: inhalte/plan/expeditionen-staffelung.md.
-- Ändert: neue Zeile schule.regel (15) + schule.regel_katalog (schreibbar, Stufe 1, Gruppe expedition), einst_lesen (nur zwei Textstellen: Gruppenname, Stufen-Text; md5 5f28b5757c2c35c5814626710917db4a -> 4b2c32daef814d33755dd06bdc0045b8).
-- Zustände: A = wie live | C = eingespielt; sonst Abbruch „nichts geändert“. Katalogzählung RELATIV (n/m -> n+1/m+1). Rest-md5 vorher = nachher: andere Katalogzeilen, andere Regeln, alle anderen Funktionen samt Attributen, expedition_angebot, lerntag, Protokoll.
-- Nicht erkannt: Löschungen in anderen Tabellen als den genannten (kein Fingerabdruck); fremde Katalogzeilen, die vor dem Einspielen dazukamen (Zählung relativ). Trigger regel_einst_revision schreibt eine Protokollzeile (erwartet).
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
    raise exception 'EX-STAFFEL-REGEL ABBRUCH – nichts geändert: Tabellen fehlen'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    ('schule.einst_wert_fehler(schule.regel_katalog, jsonb)', 'd51b40cb54023d2cc4f05e4fa0297885'), ('schule.einst_regel_geaendert()', '6a5f10cd9d5cdd43f068fea30ad622b9'), ('schule.wd_regel(text, integer)', 'b2e045da0269f7c06d0c89e96fea1dcf')) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()')
                    and pg_get_triggerdef(t.oid) = 'CREATE TRIGGER regel_einst_revision AFTER INSERT OR DELETE OR UPDATE ON schule.regel FOR EACH ROW EXECUTE FUNCTION schule.einst_regel_geaendert()')
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then fehler := fehler || text 'Trigger nicht wie erwartet'; end if;
  if cardinality(fehler) > 0 then raise exception 'EX-STAFFEL-REGEL ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));   -- gleiche Sperre wie die Einstellungsseite
  perform 1 from schule.regel x where x.schluessel = k for update;
  perform 1 from schule.regel_katalog c where c.schluessel = k for update;
  v_f := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()'));
  v_z := case when v_f is not distinct from '5f28b5757c2c35c5814626710917db4a' and not exists (select 1 from schule.regel where schluessel = k) and not exists (select 1 from schule.regel_katalog where schluessel = k) then 'A'
              when v_f is not distinct from '4b2c32daef814d33755dd06bdc0045b8' and exists (select 1 from schule.regel where schluessel = k) and exists (select 1 from schule.regel_katalog where schluessel = k) then 'C' else 'X' end;
  if v_z = 'X' then raise exception 'EX-STAFFEL-REGEL ABBRUCH – nichts geändert: Zustand weder A (wie live / zurückgenommen) noch C (eingespielt): einst_lesen %, Regel %, Katalogzeile %', coalesce(v_f, 'fehlt'),
    (select count(*) from schule.regel where schluessel = k), (select count(*) from schule.regel_katalog where schluessel = k); end if;
  v_w := (select x.wert #>> '{}' from schule.regel x where x.schluessel = k);
  if v_z = 'C' and (v_w is null or (select jsonb_typeof(x.wert) from schule.regel x where x.schluessel = k) <> 'number' or v_w !~ '^[0-9]+$' or v_w::int > 40) then
    raise exception 'EX-STAFFEL-REGEL ABBRUCH – nichts geändert: %: Wert fehlt oder ist keine Zahl 0 bis 40', k; end if;
  v_n0 := (select count(*) from schule.regel_katalog); v_s0 := (select count(*) from schule.regel_katalog where schreibbar);   -- relative Zählung, keine festen Zahlen
  v_rev := (select c.revision from schule.regel_katalog c where c.schluessel = k);
  execute v_q into a0;
  if v_z = 'A' then
    insert into schule.regel (schluessel, wert, hinweis) values (k, '15'::jsonb, 'EX-STAFFEL: höchstens eine neue Expedition je so viele Lerntage des Kindes (0 = keine Staffelung)');
    insert into schule.regel_katalog (schluessel, gruppe, untergruppe, einstellbar, stufe, block, typ, json_typ, min, max, schritt, standard, aus_wert, hat_aus, risiko, wirkung_ab, bedingungen, info, schreibbar)
    values (k, 'expedition', 'Staffelung', 'ja', 1::smallint, null, 'zahl', null, '0'::jsonb, '40'::jsonb, '1'::jsonb, '15'::jsonb, null, false, 'niedrig', 'nächster Lerntag', '[]'::jsonb, '{"titel": "Neue Expedition frühestens alle … Lerntage", "einheit": "Lerntage", "erklaerung": "Wie viele Lerntage (Tage, an denen das Kind Mathematik geübt hat) mindestens zwischen zwei neuen Expeditionen liegen. Erfüllt ein Kind die Voraussetzungen mehrerer Expeditionen, wird nur eine sichtbar angeboten; die anderen warten als „bald“ und kommen der Reihe nach: zuerst die, die am längsten bereit ist, bei Gleichstand die mit der kleineren Nummer. Gezählt wird ab dem Angebot der letzten Expedition, egal ob sie schon gespielt wurde. 0 = keine Staffelung: alles erscheint sofort, wenn es bereit ist (so war es bis zu dieser Regel).", "risiko_grund": "ändert nur, wann eine fertig vorbereitete Expedition erscheint; Lernstand, Sterne und Wiederholung bleiben unberührt, schon sichtbare Expeditionen bleiben", "heutiger_wert": 15, "repo_standard": 15, "anmerkung": "Bereich 0 bis 40. Sinnvoll sind etwa 5 bis 40; 0 schaltet die Staffelung aus. Ziel 6 bis 8 Expeditionen je Schuljahr: bei etwa 5 Lerntagen je Woche passen 15 bis 25. Zählung in Lerntagen des Kindes, nicht in Kalendertagen.", "wirkung_hinweis": "Die Anzeige „bald“ und die Tage bis zur nächsten Expedition gelten sofort. Eine wartende Expedition erscheint bei der nächsten Landung oder beim ersten Üben eines Lerntags. Schon sichtbare Expeditionen werden nie zurückgenommen, auch nicht bei einem größeren Wert.", "bereich_geschaetzt": false}'::jsonb, true);
    execute format('create or replace function schule.einst_lesen() returns jsonb language plpgsql stable set search_path to '''' set jit to ''off'' as %L',
      replace(replace((select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()')), $q$"advent": "Advent"}'$q$, $q$"advent": "Advent", "expedition": "Expeditionen"}'$q$), $q$"1": "Anzeigegrenzen des Cockpits und alle Sterne-Tarife"$q$, $q$"1": "Anzeigegrenzen des Cockpits, alle Sterne-Tarife und der Abstand der Expeditionen"$q$));
    v_m := 'Regel, Katalogzeile und Seitentexte angelegt';
  else v_m := 'schon eingespielt, nichts geändert'; end if;
  -- Selbstprüfung (Erst- und Zweitlauf)
  execute v_q into a1;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()')) is distinct from '4b2c32daef814d33755dd06bdc0045b8' or a1[2] is distinct from a0[2] or a1[3] is distinct from a0[3] or a1[4] is distinct from a0[4]
     or a1[5] is distinct from a0[5] or a1[6] is distinct from a0[6] or a1[7] is distinct from a0[7]
     or (select count(*) from schule.regel_katalog) <> v_n0 + (case v_z when 'A' then 1 else 0 end) or (select count(*) from schule.regel_katalog where schreibbar) <> v_s0 + (case v_z when 'A' then 1 else 0 end)
     or (select c.revision from schule.regel_katalog c where c.schluessel = k) is distinct from (case v_z when 'A' then 0 else v_rev end)
     or schule.wd_regel(k, 99) is distinct from (select (x.wert #>> '{}')::int from schule.regel x where x.schluessel = k) then
    raise exception 'EX-STAFFEL-REGEL ABBRUCH – nichts geändert: Selbstprüfung (Rest-md5 von Katalog, Regeln, Funktionen samt Attributen, Angeboten, Lerntagen, Protokoll; Zählung; Revision; Wert) nicht bestanden'; end if;
  for r in select * from (values ('0', null), ('15', null), ('40', null), ('41', 'EINST_BEREICH'), ('-1', 'EINST_BEREICH'), ('2.5', 'EINST_GANZZAHL'), ('"3"', 'EINST_TYP'), ('null', 'EINST_NULL_NICHT_ERLAUBT')) t(w, c) loop
    v_t := schule.einst_wert_fehler((select c from schule.regel_katalog c where c.schluessel = k), r.w::jsonb);
    if v_t is distinct from r.c then v_e := v_e || format('; %s: %s statt %s', r.w, coalesce(v_t, 'gültig'), coalesce(r.c, 'gültig')); end if;
  end loop;
  v_y := schule.einst_lesen();
  if v_e <> '' or (select count(*) from jsonb_array_elements(v_y->'regeln') e where e->>'schluessel' = k and (e->>'schreibbar')::boolean and e->>'typ' = 'zahl' and e->>'gruppe' = 'expedition'
        and jsonb_typeof(e->'wert') = 'number' and e->>'titel' is not null and e->>'erklaerung' is not null and e->>'risiko_grund' is not null and e->>'wirkung_hinweis' is not null) <> 1
     or v_y->'gruppen'->>'expedition' is distinct from 'Expeditionen' then
    raise exception 'EX-STAFFEL-REGEL ABBRUCH – nichts geändert: Seiten-Lesefunktion oder Wertprüfung nicht wie erwartet%', v_e; end if;
  if v_probe then raise exception 'EX-STAFFEL-REGEL PROBELAUF bestanden – alles zurückgerollt (nichts geändert): %', v_m; end if;
  raise notice 'EX-STAFFEL-REGEL: %', v_m;
end
$ex$;
