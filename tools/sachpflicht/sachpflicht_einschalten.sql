-- SACHPFLICHT EINSCHALTEN – Regel anwenden_pflicht 0 -> 1 („Eine Etappe landet erst mit einer gezählten Sachaufgabe“) samt Text der EINEN Katalogzeile. EINSPIELEN (v_probe := false). Der Probelauf ist dieselbe Datei mit v_probe := true.
-- ENTWURF vom 17.12.2026, erzeugt von erzeugen.py. NUR NACH ausdrücklichem Satz des Nutzers. Vorher: App mit „Eine Sachaufgabe fehlt noch“ live, Info-Seite angepasst (siehe Bericht des Helfers vom 17.12.2026).
-- Gilt für: nie gelandete Etappen (sitzt_am leer, nicht sitzt) mit mindestens einer freigegebenen, zählenden Übung vom Typ einkleidung/transfer/pruefung. Gelandetes, Gesetztes und wieder Geöffnetes bleibt unberührt.
-- Bindungen: 7 Regel-Funktionen per md5; karte_buchen, etappen_stand, uebung_pruefen_intern nur an der Stelle; Einstellungs-Funktionen und Auslöser regel_einst_revision wie live; Katalogzeile wie live (alt) oder wie vom Paket (neu).
-- Weiche: Wert 0 und Text alt -> 1 und neuer Text; Wert 1 und Text neu -> nichts geändert; sonst Abbruch. Revision und Protokollzeile schreibt der Auslöser. Kein DROP, kein DELETE, keine Karte wird geändert.
-- Eine do-Anweisung = eine Transaktion; lock_timeout 3 s; keine Untertransaktion, kein EXECUTE. Rücknahme: sachpflicht_ruecknahme.sql.
do $sp$
declare
  v_probe boolean := false;
  fehler text[] := '{}'; v_fehlt text; d_kb text; d_es text; d_up text; v_w jsonb; v_z text; n int; v_kurz text;
  v_rev0 int; v_kat0 int; v_rest0 text; v_reg0 text; v_prot0 int; v_karten0 text;
  v_l bigint; v_e bigint; v_lz text; v_s bigint; v_o bigint; v_ziel int; v_vs boolean; v_k schule.karte_stand; n_et int; n_1 int; n_s3 int; n_off int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_fehlt := (select string_agg(b.n, ', ') from (values ('aufgabe', to_regclass('schule.aufgabe')::oid), ('einheit', to_regclass('schule.einheit')::oid), ('karte_stand', to_regclass('schule.karte_stand')::oid), ('lernender', to_regclass('schule.lernender')::oid), ('regel', to_regclass('schule.regel')::oid), ('regel_katalog', to_regclass('schule.regel_katalog')::oid), ('regel_protokoll', to_regclass('schule.regel_protokoll')::oid), ('karte_anwenden_pflicht', to_regprocedure('schule.karte_anwenden_pflicht(schule.karte_stand, bigint, text)')::oid), ('karte_anwenden_noetig', to_regprocedure('schule.karte_anwenden_noetig(bigint, text)')::oid), ('karte_anwenden_ok', to_regprocedure('schule.karte_anwenden_ok(schule.karte_stand)')::oid), ('aufgabe_anwenden', to_regprocedure('schule.aufgabe_anwenden(schule.aufgabe)')::oid), ('aufgabe_zaehlt', to_regprocedure('schule.aufgabe_zaehlt(schule.aufgabe)')::oid), ('karte_landet', to_regprocedure('schule.karte_landet(schule.karte_stand)')::oid), ('wd_regel', to_regprocedure('schule.wd_regel(text, integer)')::oid), ('einst_lesen', to_regprocedure('schule.einst_lesen()')::oid), ('einst_regel_geaendert', to_regprocedure('schule.einst_regel_geaendert()')::oid), ('karte_buchen', to_regprocedure('schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)')::oid), ('etappen_stand', to_regprocedure('schule.etappen_stand(bigint, bigint)')::oid), ('uebung_pruefen_intern', to_regprocedure('schule.uebung_pruefen_intern(bigint, jsonb)')::oid), ('karte_verstehen_pflicht', to_regprocedure('schule.karte_verstehen_pflicht(schule.karte_stand, bigint, bigint, text)')::oid), ('karte_ziel', to_regprocedure('schule.karte_ziel(bigint, text)')::oid)) b(n, o) where b.o is null);
  if v_fehlt is not null then raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: fehlt: %', v_fehlt; end if;
  v_w := (select r.wert from schule.regel r where r.schluessel = 'anwenden_pflicht');
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_anwenden_pflicht(schule.karte_stand, bigint, text)')) is distinct from '898b0fd05ad1623afb913321d3976b05' then fehler := fehler || text 'schule.karte_anwenden_pflicht nicht im geprüften Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_anwenden_noetig(bigint, text)')) is distinct from '6e1ae98b21faed338e7c5a1af12e5860' then fehler := fehler || text 'schule.karte_anwenden_noetig nicht im geprüften Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_anwenden_ok(schule.karte_stand)')) is distinct from 'edf9dc24505dc38c350325c07da8742a' then fehler := fehler || text 'schule.karte_anwenden_ok nicht im geprüften Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.aufgabe_anwenden(schule.aufgabe)')) is distinct from 'd0e351771c3b700756f412bec18368a0' then fehler := fehler || text 'schule.aufgabe_anwenden nicht im geprüften Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.aufgabe_zaehlt(schule.aufgabe)')) is distinct from 'd0acd1fcd29eb0ce9e66ed7a7764b3fe' then fehler := fehler || text 'schule.aufgabe_zaehlt nicht im geprüften Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_landet(schule.karte_stand)')) is distinct from 'ec70b75fe167055b90990ad413d16bbd' then fehler := fehler || text 'schule.karte_landet nicht im geprüften Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.wd_regel(text, integer)')) is distinct from 'b2e045da0269f7c06d0c89e96fea1dcf' then fehler := fehler || text 'schule.wd_regel nicht im geprüften Stand'; end if;
  d_kb := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'));
  d_es := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.etappen_stand(bigint, bigint)'));
  d_up := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.uebung_pruefen_intern(bigint, jsonb)'));
  if ((length(d_kb) - length(replace(d_kb, 'elsif not v_war_gelandet and schule.karte_landet(k) then', ''))) / 56) is distinct from 1 then fehler := fehler || text 'karte_buchen ruft die gemeinsame Landeregel nicht genau einmal an der geprüften Stelle'; end if;
  if coalesce(position('''anwenden_noetig'', schule.karte_anwenden_pflicht(k, ' in d_es), 0) = 0 or coalesce(position('''anwenden_ok'', ' in d_es), 0) = 0 then fehler := fehler || text 'etappen_stand liefert anwenden_noetig/anwenden_ok nicht mehr wie geprüft'; end if;
  if coalesce(position('''anwenden_noetig'', schule.karte_anwenden_pflicht(k, ' in d_up), 0) = 0 or coalesce(position('''anwenden_ok'', ' in d_up), 0) = 0 then fehler := fehler || text 'uebung_pruefen_intern liefert anwenden_noetig/anwenden_ok nicht mehr wie geprüft'; end if;
  if v_w is null or v_w not in ('0'::jsonb, '1'::jsonb) then fehler := fehler || format('Regel anwenden_pflicht fehlt oder unerwarteter Wert %s', v_w); end if;
  if (select md5(r.hinweis) from schule.regel r where r.schluessel = 'anwenden_pflicht') is distinct from 'a6572dc550cbd755c13bfebc148fd088' then fehler := fehler || text 'Hinweistext der Regel anwenden_pflicht nicht wie geprüft'; end if;
  if cardinality(fehler) > 0 then raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if exists (select 1 from (values ('schule.einst_lesen()', '5f28b5757c2c35c5814626710917db4a'), ('schule.einst_regel_geaendert()', '6a5f10cd9d5cdd43f068fea30ad622b9')) b(f, m) where (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) is distinct from b.m)
     or (select count(*) from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and not t.tgisinternal and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()')
         and pg_get_triggerdef(t.oid) = 'CREATE TRIGGER regel_einst_revision AFTER INSERT OR DELETE OR UPDATE ON schule.regel FOR EACH ROW EXECUTE FUNCTION schule.einst_regel_geaendert()') is distinct from 1
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then
    raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Einstellungs-Funktionen oder Auslöser regel_einst_revision nicht im geprüften Stand'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel_katalog c where c.schluessel = 'anwenden_pflicht' for update;
  if (select count(*) from schule.regel_katalog c where c.schluessel = 'anwenden_pflicht' and not c.schreibbar) is distinct from 1 then
    raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Katalogzeile anwenden_pflicht fehlt oder ist über die Seite schreibbar'; end if;
  v_z := case (select md5((to_jsonb(c) - 'revision' - 'geaendert_am')::text) from schule.regel_katalog c where c.schluessel = 'anwenden_pflicht') when '00eff0fbcf739354d85bf431a070f91d' then 'alt' when '3462335a1bc15e213c4f1644db19b229' then 'neu' else 'abweichend' end;
  if v_z is distinct from 'alt' and v_z is distinct from 'neu' then raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Katalogzeile anwenden_pflicht weder wie live (17.12.2026) noch wie vom Paket'; end if;
  v_rev0 := (select c.revision from schule.regel_katalog c where c.schluessel = 'anwenden_pflicht'); v_kat0 := (select count(*) from schule.regel_katalog); v_rest0 := (select md5(coalesce(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate "C"), '')) from schule.regel_katalog c where c.schluessel is distinct from 'anwenden_pflicht'); v_reg0 := (select md5(coalesce(string_agg(r.schluessel || '=' || r.wert::text || '=' || coalesce(r.hinweis, ''), '|' order by r.schluessel collate "C"), '')) from schule.regel r where r.schluessel is distinct from 'anwenden_pflicht'); v_prot0 := (select count(*) from schule.regel_protokoll p where p.schluessel = 'anwenden_pflicht');
  v_karten0 := (select md5(coalesce(string_agg(to_jsonb(s)::text, '|' order by s.lernender_id, s.einheit_id, s.lernziel), '')) from schule.karte_stand s);
  if v_w is not distinct from '1'::jsonb and v_z is not distinct from 'neu' then v_kurz := 'schon eingeschaltet, nichts geändert';
  elsif v_w is not distinct from '1'::jsonb or v_z is not distinct from 'neu' then raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Schalter und Katalogtext passen nicht zusammen (Schalter %, Text %)', v_w, v_z;
  else
    update schule.regel set wert = '1'::jsonb where schluessel = 'anwenden_pflicht' and wert = '0'::jsonb;
    get diagnostics n = row_count;
    if n is distinct from 1 then raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Regel nicht genau einmal geändert'; end if;
    update schule.regel_katalog c set info = c.info || jsonb_build_object('heutiger_wert', 1, 'anmerkung', 'Eingeschaltet (Wert 1) über das eigene Einschalt-Paket, nicht über die Seite. Zurück auf 0 nur über das eigene Rücknahme-Paket.') where c.schluessel = 'anwenden_pflicht' and not (c.info ? 'anmerkung') and c.info->'heutiger_wert' = '0'::jsonb;
    get diagnostics n = row_count;
    if n is distinct from 1 then raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Katalogzeile nicht genau einmal geändert'; end if;
    if (select c.revision from schule.regel_katalog c where c.schluessel = 'anwenden_pflicht') is distinct from v_rev0 + 1 or (select count(*) from schule.regel_protokoll p where p.schluessel = 'anwenden_pflicht') is distinct from v_prot0 + 1 or (select count(*) from schule.regel_katalog) is distinct from v_kat0 or (select md5(coalesce(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate "C"), '')) from schule.regel_katalog c where c.schluessel is distinct from 'anwenden_pflicht') is distinct from v_rest0 or (select md5(coalesce(string_agg(r.schluessel || '=' || r.wert::text || '=' || coalesce(r.hinweis, ''), '|' order by r.schluessel collate "C"), '')) from schule.regel r where r.schluessel is distinct from 'anwenden_pflicht') is distinct from v_reg0 or (select md5((to_jsonb(c) - 'revision' - 'geaendert_am')::text) from schule.regel_katalog c where c.schluessel = 'anwenden_pflicht') is distinct from '3462335a1bc15e213c4f1644db19b229'
       or (select md5(r.hinweis) from schule.regel r where r.schluessel = 'anwenden_pflicht') is distinct from 'a6572dc550cbd755c13bfebc148fd088'
       or not exists (select 1 from schule.regel_protokoll p where p.schluessel = 'anwenden_pflicht' and p.alt = '{"w": 0}'::jsonb and p.neu = '{"w": 1}'::jsonb and p.revision_nachher = v_rev0 + 1 and p.im_katalog) then
      raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Selbstprüfung (Revision +1, Protokoll, Katalog-Rest, Regel-Rest, neue Zeile) nicht bestanden'; end if;
    v_kurz := 'eingeschaltet';
  end if;
  -- Selbstprüfung: Regel wirkt, Seiten-Lesefunktion zeigt Wert und Text, keine Karte geändert
  if schule.wd_regel('anwenden_pflicht', 0) is distinct from 1 then raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Schalter nicht 1'; end if;
  if (select count(*) from jsonb_array_elements(schule.einst_lesen()->'regeln') e where e->>'schluessel' = 'anwenden_pflicht' and e->'wert' = '1'::jsonb and e->'heutiger_wert' = '1'::jsonb) is distinct from 1 then
    raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt den Wert nicht wie erwartet'; end if;
  select l.id into v_l from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1;
  select a.einheit_id, a.variante_gruppe, min(a.id) filter (where a.typ in ('einkleidung', 'transfer', 'pruefung')), min(a.id) filter (where not coalesce(a.typ in ('einkleidung', 'transfer', 'pruefung'), false))
    into v_e, v_lz, v_s, v_o
    from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
   where a.pool = 'uebung' and a.freigegeben and a.zaehlt is distinct from 'nein' and e.status = 'freigegeben'
   group by a.einheit_id, a.variante_gruppe
  having count(*) filter (where a.typ in ('einkleidung', 'transfer', 'pruefung')) > 0 and count(*) filter (where not coalesce(a.typ in ('einkleidung', 'transfer', 'pruefung'), false)) > 0
   order by a.einheit_id, a.variante_gruppe limit 1;
  if v_e is null or v_s is null or v_o is null then raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Wirkungsprüfung nicht möglich (keine freigegebene Etappe mit Sachaufgabe und anderer Aufgabe)'; end if;
  v_ziel := schule.karte_ziel(v_e, v_lz);
  v_k.lernender_id := coalesce(v_l, 0); v_k.einheit_id := v_e; v_k.lernziel := v_lz; v_k.sitzt := false; v_k.sitzt_am := null; v_k.eigene_loesungen := v_ziel;
  v_k.typen := array['probe_a', 'probe_b']; v_k.schwer_ok := true; v_k.folge := 3; v_k.gezaehlt := '{}'::jsonb;
  v_vs := schule.karte_verstehen_pflicht(v_k, v_k.lernender_id, v_e, v_lz);   -- nur falls die Verstehens-Regel für diese Karte gilt: Landung dann nicht geprüft
  if schule.karte_anwenden_pflicht(v_k, v_e, v_lz) is distinct from true or schule.karte_landet(v_k) is distinct from false then
    raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Wirkung: Karte ohne Sachaufgabe landet trotz Schalter 1 (Etappe %/%)', v_e, v_lz; end if;
  v_k.sitzt_am := now();   -- früher gelandet, wieder offen: Pflicht gilt nicht
  if schule.karte_anwenden_pflicht(v_k, v_e, v_lz) is distinct from false then raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Wirkung: Pflicht gilt für eine wieder geöffnete Karte'; end if;
  v_k.sitzt_am := null; v_k.gezaehlt := jsonb_build_object(v_s::text, now());   -- mit gezählter Sachaufgabe
  if schule.karte_anwenden_ok(v_k) is distinct from true or (not v_vs and schule.karte_landet(v_k) is distinct from true) then
    raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Wirkung: Karte mit gezählter Sachaufgabe landet nicht (Etappe %/%)', v_e, v_lz; end if;
  if (select md5(coalesce(string_agg(to_jsonb(s)::text, '|' order by s.lernender_id, s.einheit_id, s.lernziel), '')) from schule.karte_stand s) is distinct from v_karten0 then
    raise exception 'SACHPFLICHT EINSCHALTEN ABBRUCH – nichts geändert: Lernstände (karte_stand) haben sich geändert'; end if;
  select count(*), count(*) filter (where x.n_sach = 1), count(*) filter (where x.s_min = 3) into n_et, n_1, n_s3
    from (select count(*) filter (where a.typ in ('einkleidung', 'transfer', 'pruefung')) n_sach, min(a.stufe) filter (where a.typ in ('einkleidung', 'transfer', 'pruefung')) s_min
            from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id where a.pool = 'uebung' and a.freigegeben and a.zaehlt is distinct from 'nein' and e.status = 'freigegeben' group by a.einheit_id, a.variante_gruppe) x where x.n_sach > 0;
  n_off := (select count(*) from schule.karte_stand s join schule.lernender l on l.id = s.lernender_id where not l.ist_test and not coalesce(s.sitzt, false) and s.sitzt_am is null
             and coalesce(s.eigene_loesungen, 0) > 0 and schule.karte_anwenden_noetig(s.einheit_id, s.lernziel) and not schule.karte_anwenden_ok(s));
  v_kurz := format('%s; Schalter %s; %s Etappen mit Pflicht (davon %s mit nur einer Sachaufgabe, %s mit Sachaufgaben nur auf Stufe 3); %s begonnene, nie gelandete Karten echter Kinder brauchen jetzt noch eine Sachaufgabe',
                   v_kurz, schule.wd_regel('anwenden_pflicht', 0), n_et, n_1, n_s3, n_off);
  if v_probe then
    -- nur Probelauf: echte Buchung am Testkonto (wird mit zurückgerollt). Karte: alles beisammen, nur die Sachaufgabe nicht.
    if v_l is null then raise exception 'SACHPFLICHT EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert: kein aktives Testkonto für die Buchungsprobe'; end if;
    if v_vs then raise exception 'SACHPFLICHT EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert: Buchungsprobe nicht möglich (Verstehens-Regel gilt für das Testkonto)'; end if;
    insert into schule.karte_stand (lernender_id, einheit_id, lernziel) values (v_l, v_e, v_lz) on conflict (lernender_id, einheit_id, lernziel) do nothing;
    update schule.karte_stand s set sitzt = false, sitzt_am = null, gesetzt_am = null, geoeffnet_am = null, eigene_loesungen = v_ziel, typen = array['probe_a', 'probe_b'], schwer_ok = true,
           folge = 3, fehler_folge = 0, gezaehlt = '{}'::jsonb
     where s.lernender_id = v_l and s.einheit_id = v_e and s.lernziel = v_lz;
    perform schule.karte_buchen(v_l, v_o, true, 0::smallint, clock_timestamp());   -- andere Aufgabe, eigene richtige Lösung: darf NICHT landen
    if (select s.sitzt from schule.karte_stand s where s.lernender_id = v_l and s.einheit_id = v_e and s.lernziel = v_lz) is distinct from false then
      raise exception 'SACHPFLICHT EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert: Buchungsprobe: Karte landet ohne Sachaufgabe (Etappe %/%, Aufgabe %)', v_e, v_lz, v_o; end if;
    perform schule.karte_buchen(v_l, v_s, true, 1::smallint, clock_timestamp());   -- Sachaufgabe mit Tipp: zählt nicht, darf NICHT landen
    if (select s.sitzt from schule.karte_stand s where s.lernender_id = v_l and s.einheit_id = v_e and s.lernziel = v_lz) is distinct from false then
      raise exception 'SACHPFLICHT EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert: Buchungsprobe: Karte landet mit Sachaufgabe mit Tipp (Etappe %/%, Aufgabe %)', v_e, v_lz, v_s; end if;
    perform schule.karte_buchen(v_l, v_s, true, 0::smallint, clock_timestamp());   -- dieselbe Sachaufgabe später ohne Tipp: zählt, Karte landet
    if (select s.sitzt from schule.karte_stand s where s.lernender_id = v_l and s.einheit_id = v_e and s.lernziel = v_lz) is distinct from true then
      raise exception 'SACHPFLICHT EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert: Buchungsprobe: Karte landet nach der Sachaufgabe nicht (Etappe %/%, Aufgabe %)', v_e, v_lz, v_s; end if;
    raise exception 'SACHPFLICHT EINSCHALTEN PROBELAUF bestanden – % – Buchungsprobe am Testkonto bestanden – ALLES zurückgerollt (nichts eingespielt)', left(v_kurz, 400);
  end if;
  raise notice 'SACHPFLICHT EINSCHALTEN %', v_kurz;
end $sp$;
