-- EX-STAFFEL-REGEL Rücknahme. Probelauf = diese Datei mit v_probe = true (rollt alles zurück). Erzeugt von tools/expedition_staffel.py; Konzept: inhalte/plan/expeditionen-staffelung.md.
-- Entfernt Regel + Katalogzeile expedition_abstand_lerntage. Nur wenn die Katalogzeile genau dem Soll entspricht (sonst Abbruch, nichts gelöscht), und nur nach der Rücknahme der Funktionen (sonst Abbruch).
-- Zustand C (eingespielt) -> A; ist A, passiert nichts. Wert und Revision beim Rückbau stehen in der Meldung. einst_lesen wird nicht angefasst. Protokollzeilen der Regel bleiben.
do $ex$
declare
  v_probe boolean := false;   -- true = Probelauf: am Ende ALLES zurückrollen
  k constant text := 'expedition_abstand_lerntage'; r record; fehler text[] := '{}'; v_z text; v_m text; v_n0 int; v_s0 int; v_e text := ''; v_w text; v_y jsonb; v_t text; a0 text[]; a1 text[]; v_rev int; v_ist jsonb; t0 jsonb; t1 jsonb; v_d text; v_t0 timestamptz; v_lim numeric; v_fp numeric;
  v_soll constant jsonb := '{"schluessel": "expedition_abstand_lerntage", "gruppe": "ueben", "untergruppe": "Expeditionen", "einstellbar": "ja", "stufe": 1, "block": null, "typ": "zahl", "json_typ": null, "min": 0, "max": 40, "schritt": 1, "standard": 15, "aus_wert": null, "hat_aus": false, "risiko": "niedrig", "wirkung_ab": "nächster Lerntag", "bedingungen": [], "info": {"titel": "Neue Expedition frühestens alle … Lerntage", "einheit": "Lerntage", "erklaerung": "Wie viele Lerntage (Tage, an denen das Kind Mathematik geübt hat) mindestens zwischen zwei neuen Expeditionen liegen. Erfüllt ein Kind die Voraussetzungen mehrerer Expeditionen, wird nur eine sichtbar angeboten; die anderen warten als „bald“ und kommen der Reihe nach: zuerst die, die am längsten bereit ist, bei Gleichstand die mit der kleineren Nummer. Gezählt wird ab dem Angebot der letzten Expedition, egal ob sie schon gespielt wurde. 0 = keine Staffelung: alles erscheint, sobald es bereit ist.", "risiko_grund": "ändert nur, wann eine fertig vorbereitete Expedition erscheint; Lernstand, Sterne und Wiederholung bleiben unberührt, schon sichtbare Expeditionen bleiben", "heutiger_wert": 15, "repo_standard": 15, "anmerkung": "Bereich 0 bis 40, Standard 15. 0 schaltet die Staffelung aus. Gezählt wird in Lerntagen des Kindes, nicht in Kalendertagen.", "wirkung_hinweis": "Die Anzeige „bald“ und die Tage bis zur nächsten Expedition gelten sofort. Eine wartende Expedition erscheint bei der nächsten Landung oder beim ersten Üben eines Lerntags. Schon sichtbare Expeditionen werden nie zurückgenommen, auch nicht bei einem größeren Wert.", "bereich_geschaetzt": false}, "schreibbar": true}'::jsonb;   -- Sollinhalt der Katalogzeile (ohne Revision und Zeit)
  v_q constant text := $vq$select array[
    coalesce((select md5(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel <> 'expedition_abstand_lerntage'), '-'),
    coalesce((select md5(string_agg(to_jsonb(x)::text, '|' order by x.schluessel collate "C")) from schule.regel x where x.schluessel <> 'expedition_abstand_lerntage'), '-'),
    coalesce((select md5(string_agg(md5(p::text), '|' order by p.oid)) from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace)), '-'),   -- ganze Zeile in pg_proc (Text, Attribute, Rechte)
    coalesce((select md5(string_agg(md5(x::text), '|' order by x.id)) from schule.regel_protokoll x where x.schluessel <> 'expedition_abstand_lerntage'), '-')]$vq$;
  v_tq constant text := $tq$select coalesce(jsonb_object_agg(t.n, t.h), '{}'::jsonb) from (select c.relname::text n, (xpath('/row/h/text()', query_to_xml(format('select coalesce(md5(string_agg(md5(x::text), ''|'' order by x::text collate "C")), ''-'') h from schule.%I x', c.relname), false, true, '')))[1]::text h
    from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind in ('r', 'p') and c.relname not in ('regel', 'regel_katalog', 'regel_protokoll')) t$tq$;
begin
  perform set_config('lock_timeout', '3s', true); v_t0 := clock_timestamp(); v_lim := extract(epoch from nullif(current_setting('statement_timeout'), '0')::interval) * 1000;   -- Zeitgrenze der SITZUNG (vor dem DO setzen)
  if to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null or to_regclass('schule.regel_protokoll') is null then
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
  v_ist := (select to_jsonb(c) - 'revision' - 'geaendert_am' from schule.regel_katalog c where c.schluessel = k);
  v_z := case when v_ist is null and not exists (select 1 from schule.regel where schluessel = k) then 'A'
              when v_ist is not distinct from v_soll and exists (select 1 from schule.regel where schluessel = k) then 'C' else 'X' end;
  if v_z = 'X' then raise exception 'EX-STAFFEL-REGEL-RUECKNAHME ABBRUCH – nichts geändert: Zustand weder A (nicht vorhanden) noch C (eingespielt, Katalogzeile genau wie Soll): Katalogzeile %, Regelzeilen %',
    case when v_ist is null then 'fehlt' when v_ist = v_soll then 'wie Soll' else 'WEICHT VOM SOLL AB (fremde Änderung, nicht überschrieben)' end, (select count(*) from schule.regel where schluessel = k); end if;
  v_w := (select x.wert #>> '{}' from schule.regel x where x.schluessel = k);
  if v_z = 'C' and (v_w is null or (select jsonb_typeof(x.wert) from schule.regel x where x.schluessel = k) <> 'number' or v_w !~ '^[0-9]+$' or v_w::int > 40) then
    raise exception 'EX-STAFFEL-REGEL-RUECKNAHME ABBRUCH – nichts geändert: %: Wert fehlt oder ist keine Zahl 0 bis 40', k; end if;
  v_n0 := (select count(*) from schule.regel_katalog); v_s0 := (select count(*) from schule.regel_katalog where schreibbar);   -- relative Zählung, keine festen Zahlen
  v_rev := (select c.revision from schule.regel_katalog c where c.schluessel = k);
  execute v_q into a0; execute v_tq into t0;
  v_fp := extract(epoch from clock_timestamp() - v_t0) * 1000;   -- Dauer bis hierher (Vorprüfung + erster Fingerabdruck); der Rest ist etwa gleich lang
  if v_lim is not null and v_fp * 3 > v_lim * 0.7 then raise exception 'EX-STAFFEL-REGEL-RUECKNAHME ABBRUCH – nichts geändert: Zeitgrenze zu knapp (bis hier % ms, Grenze der Sitzung % ms) – vor dem DO setzen: set statement_timeout = ''120s''', round(v_fp), round(v_lim); end if;
  if v_z = 'C' then
    if to_regprocedure('schule.expedition_staffel_nachziehen(bigint)') is not null or to_regprocedure('schule.expedition_staffel(bigint)') is not null
       or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and t.tgname = 'expedition_lerntag_angebot') then
      raise exception 'EX-STAFFEL-REGEL-RUECKNAHME ABBRUCH – nichts geändert: Die Staffel-Funktionen sind noch eingespielt – zuerst ex_staffel_funktionen_ruecknahme, dann diese Rücknahme'; end if;
    v_m := format('zurückgenommen (Regel, Katalogzeile); der Wert war %s, die Revision %s', v_w, v_rev);
    delete from schule.regel_katalog where schluessel = k;
    delete from schule.regel where schluessel = k;
  else v_m := 'schon zurückgenommen, nichts geändert'; end if;
  execute v_q into a1; execute v_tq into t1;
  select string_agg(k2, ', ') into v_d from (select coalesce(a.key, b.key) k2 from jsonb_each_text(t0) a full join jsonb_each_text(t1) b on a.key = b.key where a.value is distinct from b.value) z;
  if a1[1] is distinct from a0[1] or a1[2] is distinct from a0[2] or a1[3] is distinct from a0[3] or a1[4] is distinct from a0[4] or v_d is not null then
    raise exception 'EX-STAFFEL-REGEL-RUECKNAHME ABBRUCH – nichts geändert: Selbstprüfung: Rest-md5 geändert (Katalog %, Regeln %, Funktionen samt Attributen %, Protokoll %), Tabellen: %', a1[1] is distinct from a0[1], a1[2] is distinct from a0[2], a1[3] is distinct from a0[3], a1[4] is distinct from a0[4], coalesce(v_d, '-'); end if;
  if (select count(*) from schule.regel_katalog) <> v_n0 - (case v_z when 'C' then 1 else 0 end) or (select count(*) from schule.regel_katalog where schreibbar) <> v_s0 - (case v_z when 'C' then 1 else 0 end)
     or exists (select 1 from schule.regel where schluessel = k) or exists (select 1 from schule.regel_katalog where schluessel = k) then
    raise exception 'EX-STAFFEL-REGEL-RUECKNAHME ABBRUCH – nichts geändert: Selbstprüfung der Rücknahme nicht bestanden'; end if;
  v_m := v_m || format(' [Dauer %s ms, davon bis zum ersten Fingerabdruck %s ms, Zeitgrenze %s]', round(extract(epoch from clock_timestamp() - v_t0) * 1000), round(v_fp), coalesce(round(v_lim)::text, 'keine'));
  if v_probe then raise exception 'EX-STAFFEL-REGEL-RUECKNAHME PROBELAUF bestanden – alles zurückgerollt (nichts geändert): %', v_m; end if;
  raise notice 'EX-STAFFEL-REGEL-RUECKNAHME: %', v_m;
end
$ex$;
