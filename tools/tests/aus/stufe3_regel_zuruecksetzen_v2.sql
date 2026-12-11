-- STUFE3-REGEL RÜCKNAHME v2 – Schalter stufe3_nicht_schwer_an 1 -> 0 und alter Katalogtext dieser EINEN Zeile (Stand 12.12.2026). EINSPIELEN (v_probe := false). Der Probelauf ist dieselbe Datei mit v_probe := true.
-- Erzeugt von tools/tests/stufe3_einschalten_v2.py. Gegenstück zu stufe3_regel_einschalten_v2.sql. NICHT zu verwechseln mit stufe3_regel_zuruecksetzen.sql (Variante b, setzt Karten zurück).
-- Bindung: Einstellungs-Funktionen und Auslöser regel_einst_revision wie live; Katalogzeile wie vom Einschalt-Paket (oder schon wie live vorher). Bestehendes schwer_ok bleibt unberührt.
-- Weiche: Wert 1 und Text neu -> 0 und alter Text; Wert 0 und Text alt -> nichts geändert; sonst Abbruch. Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
do $s3z$
declare
  v_probe boolean := false;
  v_w jsonb; v_z text; n int; v_kurz text; v_rev0 int; v_kat0 int; v_rest0 text; v_reg0 text; v_prot0 int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.aufgabe_nicht_schwer') is null or to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null or to_regclass('schule.regel_protokoll') is null or to_regprocedure('schule.einst_lesen()') is null then
    raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: STUFE3-REGEL oder die Einstellungsseite (EINST-S1) ist nicht eingespielt'; end if;
  if (select r.wert from schule.regel r where r.schluessel = 'stufe3_nicht_schwer_an') is null or (select r.wert from schule.regel r where r.schluessel = 'stufe3_nicht_schwer_an') not in ('0'::jsonb, '1'::jsonb) then
    raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Regel stufe3_nicht_schwer_an fehlt oder unerwarteter Wert'; end if;
  if exists (select 1 from (values ('schule.einst_lesen()', '5f28b5757c2c35c5814626710917db4a'), ('schule.einst_regel_geaendert()', '6a5f10cd9d5cdd43f068fea30ad622b9')) b(f, m) where (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) is distinct from b.m)
     or (select count(*) from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and not t.tgisinternal and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()')
         and pg_get_triggerdef(t.oid) = 'CREATE TRIGGER regel_einst_revision AFTER INSERT OR DELETE OR UPDATE ON schule.regel FOR EACH ROW EXECUTE FUNCTION schule.einst_regel_geaendert()') <> 1
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then
    raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Einstellungs-Funktionen oder Auslöser regel_einst_revision nicht im geprüften Stand'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an' for update;
  if (select count(*) from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an' and not c.schreibbar and c.einstellbar = 'nein-gesperrt') <> 1 then
    raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Katalogzeile stufe3_nicht_schwer_an fehlt oder ist nicht gesperrt'; end if;
  v_w := (select r.wert from schule.regel r where r.schluessel = 'stufe3_nicht_schwer_an');
  v_z := case (select md5((to_jsonb(c) - 'revision' - 'geaendert_am')::text) from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an') when 'e1189b113014a20ebc24270c9060e825' then 'alt' when '4cb3621e86dc5d58627d5582d269d8ff' then 'neu' else 'abweichend' end;
  if v_z = 'abweichend' then raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Katalogzeile stufe3_nicht_schwer_an weder wie live (12.12.2026) noch wie vom Paket'; end if;
  v_rev0 := (select c.revision from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an'); v_kat0 := (select count(*) from schule.regel_katalog); v_rest0 := (select md5(coalesce(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate "C"), '')) from schule.regel_katalog c where c.schluessel <> 'stufe3_nicht_schwer_an'); v_reg0 := (select md5(coalesce(string_agg(r.schluessel || '=' || r.wert::text || '=' || coalesce(r.hinweis, ''), '|' order by r.schluessel collate "C"), '')) from schule.regel r where r.schluessel <> 'stufe3_nicht_schwer_an'); v_prot0 := (select count(*) from schule.regel_protokoll p where p.schluessel = 'stufe3_nicht_schwer_an');
  if v_w = '0'::jsonb and v_z = 'alt' then v_kurz := 'schon ausgeschaltet, nichts geändert';
  elsif v_w = '0'::jsonb or v_z = 'alt' then raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Schalter und Katalogtext passen nicht zusammen (Schalter %, Text %)', v_w, v_z;
  else
    update schule.regel set wert = '0'::jsonb where schluessel = 'stufe3_nicht_schwer_an' and wert = '1'::jsonb;
    get diagnostics n = row_count;
    if n <> 1 then raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Regel nicht genau einmal geändert'; end if;
    update schule.regel_katalog c set info = c.info || jsonb_build_object('heutiger_wert', 0, 'begruendung', 'Inzwischen live mit Wert 0. Einschalten läuft über ein eigenes Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen.') where c.schluessel = 'stufe3_nicht_schwer_an' and c.info->>'begruendung' = 'Eingeschaltet (Wert 1) über das eigene Einschalt-Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen über die Seite. Zurück auf 0 nur über das eigene Rücknahme-Paket.';
    get diagnostics n = row_count;
    if n <> 1 then raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Katalogzeile nicht genau einmal geändert'; end if;
    if (select c.revision from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an') <> v_rev0 + 1 or (select count(*) from schule.regel_protokoll p where p.schluessel = 'stufe3_nicht_schwer_an') <> v_prot0 + 1 or (select count(*) from schule.regel_katalog) <> v_kat0 or (select md5(coalesce(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate "C"), '')) from schule.regel_katalog c where c.schluessel <> 'stufe3_nicht_schwer_an') <> v_rest0 or (select md5(coalesce(string_agg(r.schluessel || '=' || r.wert::text || '=' || coalesce(r.hinweis, ''), '|' order by r.schluessel collate "C"), '')) from schule.regel r where r.schluessel <> 'stufe3_nicht_schwer_an') <> v_reg0 or (select md5((to_jsonb(c) - 'revision' - 'geaendert_am')::text) from schule.regel_katalog c where c.schluessel = 'stufe3_nicht_schwer_an') <> 'e1189b113014a20ebc24270c9060e825'
       or not exists (select 1 from schule.regel_protokoll p where p.schluessel = 'stufe3_nicht_schwer_an' and p.alt = '{"w": 1}'::jsonb and p.neu = '{"w": 0}'::jsonb and p.revision_nachher = v_rev0 + 1 and p.im_katalog) then
      raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Selbstprüfung (Revision +1, Protokoll, Katalog-Rest, Regel-Rest, alte Zeile) nicht bestanden'; end if;
    v_kurz := 'zurückgenommen (Schalter 0, alter Text)';
  end if;
  if schule.wd_regel('stufe3_nicht_schwer_an', 0) <> 0 or (select count(*) from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id where a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')) and not schule.aufgabe_schwer_zaehlt(a)) <> 0 then raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Schalter nicht 0 oder gelistete Aufgaben zählen nicht wie vor dem Einschalten'; end if;
  if (select count(*) from jsonb_array_elements(schule.einst_lesen()->'regeln') e where e->>'schluessel' = 'stufe3_nicht_schwer_an' and e->'wert' = '0'::jsonb and e->'heutiger_wert' = '0'::jsonb and e->>'begruendung' = 'Inzwischen live mit Wert 0. Einschalten läuft über ein eigenes Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen.') <> 1 then
    raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt Wert und Text nicht wie erwartet'; end if;
  if v_probe then
    raise exception 'STUFE3-REGEL RÜCKNAHME PROBELAUF bestanden – % – ALLES zurückgerollt (nichts eingespielt)', v_kurz; end if;
  raise notice 'STUFE3-REGEL RÜCKNAHME %', v_kurz;
end $s3z$;
