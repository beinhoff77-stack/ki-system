-- DAUER-S „Bearbeitungszeit je Antwort“ (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/dauer_einspielen.py – nicht von Hand ändern. Test: tools/tests/dauer_test.py. Schnittstelle: inhalte/plan/dauer-schnittstelle.md.
-- WAS: schule.versuch + dauer_ms integer (null), dauer_unterbrochen boolean (null) – kein Default, alte Zeilen bleiben null;
--      neu schule.versuch_dauer_merken() (md5 4c3582978bb87915fbb5cff2433e069f) und Trigger versuch_dauer (before insert or update of antwort on schule.versuch):
--      neue Zeile -> Werte übernehmen; geänderte Testantwort (Konfliktzweig in test_antwort_intern) -> beide Felder gemeinsam erneuern;
--      unveränderter Wiederholungsaufruf -> nichts. Andere Zeilen und andere Spalten-Updates: nichts.
--      Keine bestehende Funktion wird geändert. Werte kommen erst, wenn die Edge-Funktion sie setzt (lernen-api, siehe Schnittstelle) und die App sie schickt.
-- Kein DROP, kein DELETE, keine Daten geändert. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s (die Spalten brauchen kurz eine Sperre auf
-- schule.versuch – ohne Default ist das nur eine Katalog-Änderung, kein Umschreiben der Tabelle), statement_timeout 120 s.
do $ds$
declare
  m_vd constant text := '4c3582978bb87915fbb5cff2433e069f';
  fehler text[] := '{}'; z_fn text; z_sp text; z_tr text; d text; n_neu int; n_alt int; v_kurz text := ''; v_ein text; n_zeilen bigint;
  v_l bigint; v_a bigint; v_fall text; v_d int; v_u boolean; v_id bigint; n_ok int := 0; v_falsch text[] := '{}'; v_nicht text[] := '{}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.versuch') is null then raise exception 'DAUER-S ABBRUCH – nichts geändert: schule.versuch fehlt'; end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure('schule.versuch_dauer_merken()');
  z_fn := case when d is null then 'alt' when d = m_vd then 'neu' else 'sonst' end;
  if z_fn = 'sonst' then fehler := fehler || format('schule.versuch_dauer_merken() ist vorhanden, aber nicht im neuen Stand (md5 %s)', d); end if;
  z_sp := case (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'versuch'
                  and ((c.column_name = 'dauer_ms' and c.data_type = 'integer') or (c.column_name = 'dauer_unterbrochen' and c.data_type = 'boolean'))
                  and c.is_nullable = 'YES' and c.column_default is null)
            when 0 then 'alt' when 2 then 'neu' else 'sonst' end;
  if z_sp = 'alt' and exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'versuch' and c.column_name in ('dauer_ms', 'dauer_unterbrochen')) then z_sp := 'sonst'; end if;
  if z_sp = 'sonst' then fehler := fehler || text 'Spalten dauer_ms/dauer_unterbrochen nur teilweise oder anders vorhanden'; end if;
  z_tr := (select case when t.oid is null then 'alt' when t.tgfoid = to_regprocedure('schule.versuch_dauer_merken()') and t.tgenabled <> 'D' and pg_get_triggerdef(t.oid) like '%BEFORE INSERT OR UPDATE OF antwort ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.versuch_dauer_merken()' then 'neu' else 'sonst' end
             from (select 1) x left join pg_trigger t on t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_dauer' and not t.tgisinternal);
  if z_tr = 'sonst' then fehler := fehler || text 'Trigger versuch_dauer vorhanden, aber nicht auf der neuen Funktion, abgeschaltet oder anders definiert'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(array[z_fn, z_sp, z_tr]) x where x = 'neu');
    n_alt := (select count(*) from unnest(array[z_fn, z_sp, z_tr]) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: Funktion %s, Spalten %s, Trigger %s', z_fn, z_sp, z_tr); end if;
  end if;
  if cardinality(fehler) > 0 then raise exception 'DAUER-S ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  if n_alt = 0 then
    v_ein := 'schon eingespielt, nichts geändert';
  else
    execute 'alter table schule.versuch add column dauer_ms integer, add column dauer_unterbrochen boolean';
    execute $dsx$comment on column schule.versuch.dauer_ms is 'DAUER-S: Bearbeitungszeit dieser Antwort (dieses Anlaufs) in ms – von der Anzeige bis zum Abschicken, ohne Hintergrund-/Bildschirm-aus-Zeit; 0 … 3 600 000, sonst null; null = nicht gemessen (alte App/alte Zeilen)'$dsx$;
    execute $dsx$comment on column schule.versuch.dauer_unterbrochen is 'DAUER-S: true = während der Bearbeitung war die App im Hintergrund oder der Bildschirm aus (die Zeit fehlt in dauer_ms); null = unbekannt'$dsx$;
    execute $dsx$create or replace function schule.versuch_dauer_merken()
 returns trigger language plpgsql set search_path to ''
as $function$
declare v_d text := coalesce(current_setting('schule.antwort_dauer', true), ''); v_u text := coalesce(current_setting('schule.antwort_unterbrochen', true), '');
  v_offen text := coalesce(current_setting('schule.antwort_dauer_offen', true), '');
begin
  -- DAUER-S: Bearbeitungszeit der Antwort (von der App über die Edge-Funktion als transaktionslokale Einstellung; '-' = nicht gemessen).
  --          Nur eine ganze Zahl 0 … 3600000 ms wird übernommen, sonst null. Wertung, Sterne, Karten: unberührt.
  if tg_op = 'INSERT' then
    if v_d = '' and v_u = '' then return new; end if;   -- nicht über eine Antwort-Aktion der Edge-Funktion
    new.dauer_ms := case when length(v_d) between 1 and 7 and (v_d collate "C") !~ '[^0-9]' and v_d::int <= 3600000 then v_d::int end;
    new.dauer_unterbrochen := case when v_u in ('true', 'false') then v_u::boolean end;
    -- Gegenprüfung 1351: Gibt es die Testantwort schon, überschreibt test_antwort_intern die vorhandene Zeile (Konfliktzweig) – die vorgeschlagene Zeile
    -- wird dann nicht angelegt. Darum die Werte für GENAU diese Zeile (Kind, Aufgabe, Testsitzung) merken; der Update-Zweig unten übernimmt sie.
    perform set_config('schule.antwort_dauer', '', true), set_config('schule.antwort_unterbrochen', '', true),
            set_config('schule.antwort_dauer_offen', concat_ws('|', new.lernender_id, new.aufgabe_id, coalesce(new.testsitzung_id::text, '')) || '#'
                       || coalesce(new.dauer_ms::text, '') || '#' || coalesce(new.dauer_unterbrochen::text, ''), true);
    return new;
  end if;
  -- UPDATE OF antwort: nur die Zeile dieser Antwort, nur bei einer echten Antwortänderung; dann beide Felder gemeinsam
  if v_offen = '' or split_part(v_offen, '#', 1) <> concat_ws('|', old.lernender_id, old.aufgabe_id, coalesce(old.testsitzung_id::text, '')) then return new; end if;
  if new.antwort is not distinct from old.antwort then return new; end if;   -- unveränderter Wiederholungsaufruf: Dauer bleibt
  new.dauer_ms := nullif(split_part(v_offen, '#', 2), '')::int;
  new.dauer_unterbrochen := nullif(split_part(v_offen, '#', 3), '')::boolean;
  perform set_config('schule.antwort_dauer_offen', '', true);
  return new;
end $function$
$dsx$;
    execute $dsx$revoke all on function schule.versuch_dauer_merken() from public$dsx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $dsx$revoke all on function schule.versuch_dauer_merken() from anon$dsx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $dsx$revoke all on function schule.versuch_dauer_merken() from authenticated$dsx$; end if;
    execute $dsx$comment on function schule.versuch_dauer_merken() is 'DAUER-S: übernimmt die Bearbeitungszeit (Einstellung schule.antwort_dauer, schule.antwort_unterbrochen) in die neue Antwort-Zeile; überschreibt test_antwort_intern eine vorhandene Testantwort mit einer geänderten Antwort, werden beide Felder gemeinsam erneuert'$dsx$;
    execute $dsx$create trigger versuch_dauer before insert or update of antwort on schule.versuch for each row execute function schule.versuch_dauer_merken()$dsx$;
    v_ein := 'eingespielt';
  end if;
  -- Selbstprüfung: Funktion, Spalten, Trigger im neuen Stand; keine Zeile hat einen Wert (kein Rückfüllen)
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.versuch_dauer_merken()')) is distinct from m_vd
     or (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'versuch' and c.column_name in ('dauer_ms', 'dauer_unterbrochen') and c.column_default is null) <> 2
     or not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_dauer' and t.tgfoid = to_regprocedure('schule.versuch_dauer_merken()') and t.tgenabled <> 'D'
                      and pg_get_triggerdef(t.oid) like '%BEFORE INSERT OR UPDATE OF antwort ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.versuch_dauer_merken()') then
    raise exception 'DAUER-S ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  if n_alt > 0 and exists (select 1 from schule.versuch v where v.dauer_ms is not null or v.dauer_unterbrochen is not null) then
    raise exception 'DAUER-S ABBRUCH – nichts geändert: alte Zeilen haben einen Wert'; end if;
  select count(*) into n_zeilen from schule.versuch v where v.dauer_ms is not null;

  -- ---------- nur Probelauf: Fälle am Testkind (jeder in eigener Untertransaktion; danach ohnehin alles zurückgerollt) ----------
  select l.id into v_l from schule.lernender l where l.ist_test order by l.id limit 1;
  select a.id into v_a from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
   where v_l is not null and a.pool = 'uebung' and a.freigegeben and e.status in ('geprueft', 'freigegeben') order by a.id limit 1;
  if v_a is null then
    v_kurz := v_kurz || ' Fälle nicht geprüft (kein Testkind/keine Aufgabe);';
  else
    foreach v_fall in array array['12345|true|12345|true', '0||0|', '3600000|false|3600000|false', '3600001||-|', '-5||-|', '12.5||-|', 'abc|ja|-|-',
                                  '||-|-', 'zweite|-|-|-'] loop
      begin
        perform set_config('schule.antwort_dauer', case when split_part(v_fall, '|', 1) = 'zweite' then '777' else split_part(v_fall, '|', 1) end, true);
        perform set_config('schule.antwort_unterbrochen', split_part(v_fall, '|', 2), true);
        if split_part(v_fall, '|', 1) = 'zweite' then   -- erste Zeile nimmt den Wert, eine zweite Zeile derselben Transaktion nicht
          insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, client_id, antwort) values (v_l, v_a, false, 0, 1, 'dauer-probe-1', '"0"'::jsonb);
        end if;
        insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, client_id, antwort) values (v_l, v_a, false, 0, 1, 'dauer-probe', '"0"'::jsonb)
        returning dauer_ms, dauer_unterbrochen into v_d, v_u;
        if coalesce(v_d::text, '-') = split_part(v_fall, '|', 3) and coalesce(v_u::text, '-') = coalesce(nullif(split_part(v_fall, '|', 4), ''), '-')
           and coalesce(current_setting('schule.antwort_dauer', true), '') = '' then raise exception 'DS_OK'; end if;
        raise exception 'DS_FALSCH|%|% %', v_fall, v_d, v_u;
      exception when others then
        if sqlerrm = 'DS_OK' then n_ok := n_ok + 1;
        elsif sqlerrm like 'DS_FALSCH|%' then v_falsch := v_falsch || sqlerrm;
        else v_nicht := v_nicht || (v_fall || ': ' || left(sqlerrm, 60)); end if;
      end;
    end loop;
    -- Antwortänderung (wie der Konfliktzweig von test_antwort_intern: vorhandene Zeile wird mit neuer Antwort überschrieben) und unveränderter Wiederholungsaufruf
    foreach v_fall in array array['geaendert|4200|false|4200|false', 'gleich|4200|false|1000|true'] loop
      begin
        perform set_config('schule.antwort_dauer', '1000', true), set_config('schule.antwort_unterbrochen', 'true', true);
        insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, client_id, antwort) values (v_l, v_a, false, 0, 1, 'dauer-probe', '"1"'::jsonb)
        returning id into v_id;
        -- zweiter Aufruf: die Edge-Funktion setzt die neuen Werte, der Insert-Zweig merkt sie für diese Zeile, der Konfliktzweig überschreibt die Antwort
        perform set_config('schule.antwort_dauer_offen', concat_ws('|', v_l, v_a, '') || '#' || split_part(v_fall, '|', 2) || '#' || split_part(v_fall, '|', 3), true);
        update schule.versuch set antwort = case when split_part(v_fall, '|', 1) = 'geaendert' then '"2"'::jsonb else antwort end, am = clock_timestamp()
         where id = v_id returning dauer_ms, dauer_unterbrochen into v_d, v_u;
        if v_d::text = split_part(v_fall, '|', 4) and v_u::text = split_part(v_fall, '|', 5) then raise exception 'DS_OK'; end if;
        raise exception 'DS_FALSCH|%|% %', v_fall, v_d, v_u;
      exception when others then
        if sqlerrm = 'DS_OK' then n_ok := n_ok + 1;
        elsif sqlerrm like 'DS_FALSCH|%' then v_falsch := v_falsch || sqlerrm;
        else v_nicht := v_nicht || (split_part(v_fall, '|', 1) || ': ' || left(sqlerrm, 60)); end if;
      end;
    end loop;
    if cardinality(v_falsch) > 0 then raise exception 'DAUER-S PROBELAUF ABBRUCH: %', left(array_to_string(v_falsch, ' / '), 800); end if;
  end if;
  raise exception '%', left(format('DAUER-S PROBELAUF %s – %s; %s von 11 Fällen ok%s; Zeilen mit Dauer: %s – ALLES zurückgerollt (nichts eingespielt)',
    case when n_ok = 11 then 'bestanden' else 'NICHT vollständig' || case when cardinality(v_nicht) > 0 then ' (nicht geprüft: ' || array_to_string(v_nicht, ', ') || ')' else '' end end,
    case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_ok, v_kurz, n_zeilen), 590);
end $ds$;
