-- ECHTE Funktionstexte (pg_get_functiondef, Stand 17.12.2026 aus der Datenbank, nur gelesen) als Fixture fuer tools/tests/luecke_wertung_test.py.
-- Der Test prueft jeden Text gegen seinen md5 aus der Datenbank (Tabelle MD5 im Test). Nichts hier ist erfunden; Abweichung = Test bricht ab.
-- @@ schule.uebung_pruefen_intern(bigint,jsonb)
CREATE OR REPLACE FUNCTION schule.uebung_pruefen_intern(p_lernender bigint, p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare a schule.aufgabe; b jsonb; v_cid text := coalesce(nullif(p_daten->>'client_id',''), 'srv:' || gen_random_uuid()); v_alt schule.versuch;
  v_anlauf smallint := case p_daten->>'anlauf' when '1' then 1 when '2' then 2 end; v_ri boolean;
  v_hilfe smallint := least(greatest(coalesce((p_daten->>'hilfe')::smallint, 0), 0), 2); v_misch boolean;
begin
  select * into a from schule.aufgabe where id = (p_daten->>'aufgabe_id')::bigint;
  if a.id is null or a.pool not in ('uebung', 'bonus', 'expedition') then raise exception 'Keine Übungsaufgabe' using errcode = 'P0001'; end if;
  if a.pool = 'expedition' and exists (select 1 from schule.expedition x where x.id = a.expedition_id and schule.expedition_sichtbar(p_lernender, x))
     and not exists (select 1 from schule.expedition x where x.id = a.expedition_id
                      and (schule.expedition_voraussetzungen_ok(p_lernender, x)
                           or exists (select 1 from schule.versuch v join schule.aufgabe t on t.id = v.aufgabe_id where v.lernender_id = p_lernender and t.expedition_id = x.id))) then
    raise exception 'Diese Expedition ist noch nicht offen – es fehlen gelandete Etappen' using errcode = 'P0001'; -- H9
  end if;
  if a.pool = 'expedition' and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and schule.expedition_sichtbar(p_lernender, x)) then
    raise exception 'Diese Expedition ist noch nicht freigegeben' using errcode = 'P0001';
  end if;
  if not a.freigegeben and not exists (select 1 from schule.einheit e where e.id = a.einheit_id and e.status in ('geprueft', 'freigegeben'))
     and not exists (select 1 from schule.lernender l where l.id = p_lernender and l.ist_test) then -- gesperrt nach dem Laden: in geprüften/freigegebenen Flügen trotzdem werten (18.11.)
    raise exception 'Diese Aufgabe ist noch nicht freigegeben' using errcode = 'P0001';
  end if;
  if p_daten ? 'client_id' then
    select * into v_alt from schule.versuch where lernender_id = p_lernender and client_id = v_cid;
    if v_alt.id is not null then
      if v_alt.aufgabe_id is distinct from a.id then raise exception 'Diese Antwort gehört zu einer anderen Aufgabe' using errcode = 'P0001'; end if;
      b := case when a.antworttyp = 'bedingung' and not v_alt.richtig then schule.antwort_bewerten(a, v_alt.antwort) end; -- BD-S2: Rückmeldung aus dem gespeicherten Versuch
      if coalesce(v_alt.anlauf, 0) = 1 and not v_alt.richtig then
        return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', false, 'nochmal', true, 'wiederholt', true, 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, v_alt.antwort, false, false)));
      end if;
      return jsonb_build_object('ok', true, 'format_ok', true, 'richtig', v_alt.richtig, 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg, 'wiederholt', true) || jsonb_strip_nulls(jsonb_build_object('verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, v_alt.antwort, v_alt.richtig, true)));
    end if;
  end if;
  if a.pool = 'bonus' then v_anlauf := null; end if; -- Bonus: kein zweiter Anlauf
  b := schule.antwort_bewerten(a, p_daten->'antwort');
  if not (b->>'format_ok')::boolean then
    return jsonb_build_object('ok', true, 'format_ok', false, 'hinweis', b->>'hinweis');
  end if;
  v_ri := (b->>'richtig')::boolean;
  if v_anlauf = 2 then v_hilfe := greatest(v_hilfe, 1::smallint); end if;
  v_misch := schule.misch_gueltig(p_lernender, a, p_daten); -- I-2/H10: einmal vor dem Speichern (danach ist die Ausgabe eingelöst)
  insert into schule.versuch(lernender_id, aufgabe_id, client_id, antwort, richtig, punkte, punkte_max, hilfe, versuch_nr, anlauf, misch)
  values (p_lernender, a.id, v_cid, p_daten->'antwort', v_ri, case when v_ri then 1 else 0 end, 1, v_hilfe,
          (select count(*) + 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id), v_anlauf, v_misch);
  if v_anlauf = 1 and not v_ri then
    return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', false, 'nochmal', true, 'grund', b->>'grund', 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, p_daten->'antwort', false, false)));
  end if;
  if a.pool = 'bonus' then
    return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', v_ri, 'bonus', true, 'grund', b->>'grund', 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, p_daten->'antwort', (b->>'richtig')::boolean, true), 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
      'erster_versuch', not exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.client_id <> v_cid),
      'sterne', coalesce((select s.menge from schule.sterne s where s.lernender_id = p_lernender and s.grund = 'bonus' and s.bezug = 'aufgabe:' || a.id
                          and exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.client_id = v_cid and v.richtig and coalesce(v.versuch_nr, 1) = 1)), 0),
      'knobel_sterne', (select count(*) from schule.sterne s where s.lernender_id = p_lernender and s.grund = 'bonus')));
  end if;
  if a.pool = 'expedition' then
    return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', v_ri, 'grund', b->>'grund', 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, p_daten->'antwort', (b->>'richtig')::boolean, true), 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
      'expedition', jsonb_build_object('id', a.expedition_id, 'teil', a.teil, 'erledigt', true,
        'geschafft', not exists (select 1 from schule.aufgabe t where t.expedition_id = a.expedition_id and t.freigegeben and not schule.expedition_teil_erledigt(p_lernender, t.id)),
        'sterne', coalesce((select s.menge from schule.sterne s where s.lernender_id = p_lernender and s.grund = 'expedition' and s.bezug = 'expedition:' || a.expedition_id), 0))));
  end if;
  if v_misch then
    return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', v_ri, 'grund', b->>'grund', 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, p_daten->'antwort', (b->>'richtig')::boolean, true), 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
      'misch', jsonb_build_object('lernziel', a.variante_gruppe, 'einheit_id', a.einheit_id,
        'etappe', (select et->>'titel' from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') et where e.id = a.einheit_id and et->>'lernziel' = a.variante_gruppe limit 1),
        'stadt', (select b2.stadt from schule.einheit e join schule.block b2 on b2.id = e.block_id where e.id = a.einheit_id),
        'ok', v_ri and v_hilfe = 0 and coalesce(v_anlauf, 1) = 1)));
  end if;
  return jsonb_strip_nulls(jsonb_build_object('ok', true, 'format_ok', true, 'richtig', v_ri, 'grund', b->>'grund', 'verletzt', b->>'verletzt', 'hinweis', b->>'hinweis', 'regelbezug', schule.regelbezug_antwort(a, p_daten->'antwort', (b->>'richtig')::boolean, true), 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
    'landung', (select k.landung || jsonb_build_object('kann', (select x.kann from schule.einheit e join schule.etappe_text x on x.thema_id = e.thema_id and x.lernziel = k.lernziel where e.id = k.einheit_id))
                  from schule.karte_stand k where k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
                   and k.sitzt and k.sitzt_am = now() and k.wdh_stufe = 0 and k.landung is not null), -- AB-S
    'karte', (select jsonb_build_object('serie', k.serie, 'ziel', schule.karte_ziel(k.einheit_id, k.lernziel), 'sitzt', k.sitzt, 'schwer_ok', k.schwer_ok, 'anwenden_noetig', schule.karte_anwenden_pflicht(k, k.einheit_id, k.lernziel), 'anwenden_ok', schule.karte_anwenden_ok(k),
                'bearbeitungen', schule.karte_bearbeitungen(k.lernender_id, k.einheit_id, k.lernziel), 'schwer_noetig', schule.karte_schwer_noetig(k.einheit_id, k.lernziel),
                'neu_sitzt', k.sitzt and k.sitzt_am >= now() - interval '5 seconds' and k.wdh_stufe = 0, 'wdh_stufe', k.wdh_stufe,
                'eigene_loesungen', k.eigene_loesungen, 'folge', k.folge, 'folge_ziel', least(3, schule.karte_ziel(k.einheit_id, k.lernziel)),
                'typen_anzahl', coalesce(array_length(k.typen, 1), 0), 'typen_noetig', schule.karte_typen_noetig(k.einheit_id, k.lernziel),
                'fehler_folge', k.fehler_folge, 'stufe_senkung', k.stufe_senkung, 'sicher', schule.karte_sicher(k),
                'fertig', schule.etappe_fertig(k, (select s.status from schule.lernziel_stand s where s.lernender_id = k.lernender_id and s.einheit_id = k.einheit_id and s.lernziel = k.lernziel)),
                'neu_gezaehlt', v_ri and v_hilfe = 0 and coalesce(v_anlauf, 1) = 1 and k.gezaehlt ? a.id::text
                  and not exists (select 1 from schule.versuch v2 where v2.lernender_id = p_lernender and v2.aufgabe_id = a.id and v2.client_id <> v_cid and v2.testsitzung_id is null
                                   and v2.richtig and coalesce(v2.hilfe, 0) = 0 and coalesce(v2.anlauf, 1) = 1 and not coalesce(v2.misch, false)), 'flug_nachtest', schule.flug_nachtest(k.lernender_id, k.einheit_id), 'heute_selbst', schule.heute_selbst(p_lernender), 'heute_tag', schule.heute_tag(p_lernender), 'heute_bis', schule.heute_bis(p_lernender),
                'gezaehlt', coalesce((select jsonb_agg(x::bigint) from jsonb_object_keys(k.gezaehlt) x), '[]'::jsonb))
              from schule.karte_stand k where k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe), 'bearbeitungen', schule.karte_bearbeitungen(p_lernender, a.einheit_id, a.variante_gruppe)));
end $function$

-- @@ schule.uebung_pruefen_wd(bigint,jsonb)
CREATE OR REPLACE FUNCTION schule.uebung_pruefen_wd(p_l bigint, p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_r jsonb; v_w jsonb; v_lb jsonb; v_a schule.aufgabe; v_will boolean := coalesce((p_daten->>'misch')::boolean, false); v_gueltig boolean := false;
  v_gebucht bigint;
begin
  perform set_config('schule.misch_ausgang', '', true);
  if v_will then
    select * into v_a from schule.aufgabe where id = nullif(p_daten->>'aufgabe_id', '')::bigint;
    if v_a.id is not null then
      -- FP-S 3: Gültigkeit und Einlösen unter einer Sperre. Erst die Etappe (dieselbe Sperre wie jede Antwort auf diese Etappe in karte_buchen),
      -- dann die offene Ausgabe (höchstens eine je Kind und Aufgabe). Erst danach prüfen – mit dem Stand nach der Sperre.
      perform 1 from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = v_a.einheit_id and k.lernziel = v_a.variante_gruppe for update;
      perform 1 from schule.misch_ausgabe m where m.lernender_id = p_l and m.aufgabe_id = v_a.id and m.eingeloest_am is null for update;
      perform set_config('schule.misch_entscheid', '', true);
      v_gueltig := schule.misch_gueltig(p_l, v_a, p_daten);
    end if;
  end if;
  -- FP-S 2: einmal entschieden – misch_gueltig in uebung_pruefen_intern übernimmt dieses Ergebnis
  perform set_config('schule.misch_entscheid', case when v_will and v_a.id is not null then v_a.id || ':' || case when v_gueltig then 't' else 'f' end else '' end, true);
  perform set_config('schule.aufruf_sterne', '0', true);   -- FP-S 2: Sterne dieses Aufrufs (Trigger sterne_aufruf_zaehlen)
  perform set_config('schule.wdh_ergebnis', '', true);
  perform set_config('schule.landung_ergebnis', '', true);
  perform set_config('schule.kein_wdh', case when v_will and not v_gueltig then '1' else '' end, true);
  v_r := schule.uebung_pruefen_intern(p_l, p_daten);
  perform set_config('schule.kein_wdh', '', true);
  perform set_config('schule.misch_entscheid', '', true);
  -- FP-S 3: tatsächlicher Ausgang – gültig nur, wenn misch_buchen die Ausgabe wirklich eingelöst und als Mischkarte gebucht hat
  if v_gueltig and coalesce(current_setting('schule.misch_ausgang', true), '') <> v_a.id || ':t' then v_gueltig := false; end if;
  perform set_config('schule.misch_ausgang', '', true);
  v_gebucht := coalesce(nullif(current_setting('schule.aufruf_sterne', true), ''), '0')::bigint;   -- nur die in diesem Aufruf eingefügten Buchungen
  perform set_config('schule.aufruf_sterne', '', true);
  v_w := nullif(current_setting('schule.wdh_ergebnis', true), '')::jsonb;
  v_lb := nullif(current_setting('schule.landung_ergebnis', true), '')::jsonb;
  perform set_config('schule.wdh_ergebnis', '', true);
  perform set_config('schule.landung_ergebnis', '', true);
  if v_w is not null then
    v_r := v_r || jsonb_build_object('wiederholung', jsonb_strip_nulls(jsonb_build_object('bestanden', v_w->'bestanden', 'sterne', v_w->'sterne',
                                       'stufe_neu', v_w->'stufe_neu', 'naechste_in', v_w->'naechste_in', 'mit_hilfe', v_w->'mit_hilfe')))
               || case when v_w ? 'abgelegt' then jsonb_build_object('abgelegt', v_w->'abgelegt') else '{}'::jsonb end;
  end if;
  if v_lb is not null then
    v_r := v_r || jsonb_build_object('landung', coalesce(v_r->'landung', '{}'::jsonb) || v_lb);   -- FP: Bonus zur Landungs-Einblendung
  end if;
  if v_will and coalesce((v_r->>'format_ok')::boolean, false) and not coalesce((v_r->>'nochmal')::boolean, false) and not coalesce((v_r->>'wiederholt')::boolean, false) then
    v_r := v_r || jsonb_build_object('misch', coalesce(v_r->'misch', '{}'::jsonb) || jsonb_build_object('gueltig', v_gueltig, 'sterne', v_gebucht));
  end if;
  if coalesce((v_r->>'format_ok')::boolean, false) and not coalesce((v_r->>'wiederholt')::boolean, false) then
    v_r := v_r || jsonb_build_object('sterne', v_gebucht);                                          -- FP/FP-S 2: in diesem Aufruf tatsächlich gebucht
  end if;
  return v_r;
end $function$

-- @@ schule.expedition_sichtbar(bigint,schule.expedition)
CREATE OR REPLACE FUNCTION schule.expedition_sichtbar(p_lernender bigint, x schule.expedition)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select x.status in ('geprueft', 'freigegeben') or (x.status = 'entwurf' and coalesce((select ist_test from schule.lernender where id = p_lernender), false));
$function$

-- @@ schule.expedition_voraussetzungen_ok(bigint,schule.expedition)
CREATE OR REPLACE FUNCTION schule.expedition_voraussetzungen_ok(p_lernender bigint, x schule.expedition)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select jsonb_array_length(x.voraussetzungen) > 0 and not exists (
    select 1 from jsonb_array_elements(x.voraussetzungen) v
     where not exists (select 1 from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.thema t on t.id = e.thema_id
                        where k.lernender_id = p_lernender and k.sitzt and k.lernziel = v->>'lernziel'
                          and coalesce(t.teil_stamm, t.id) = schule.thema_familie((v->>'thema_id')::bigint)));   -- RD-S 2: Familie statt Thema
$function$

-- @@ schule.expedition_zustand(bigint,schule.expedition)
CREATE OR REPLACE FUNCTION schule.expedition_zustand(p_lernender bigint, x schule.expedition)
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
                   and exists (select 1 from schule.expedition_angebot a where a.lernender_id = p_lernender and a.expedition_id = x.id) then 'angeboten'   -- STAFFEL: sichtbar erst mit Angebotszeile
              else null end;
$function$

-- @@ schule.expedition_teil_erledigt(bigint,bigint)
CREATE OR REPLACE FUNCTION schule.expedition_teil_erledigt(p_lernender bigint, p_aufgabe bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = p_aufgabe and v.testsitzung_id is null
                  and (v.richtig or coalesce(v.anlauf, 0) <> 1));
$function$

-- @@ schule.thema_familie(bigint)
CREATE OR REPLACE FUNCTION schule.thema_familie(p_thema bigint)
 RETURNS bigint
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$ select coalesce((select coalesce(t.teil_stamm, t.id) from schule.thema t where t.id = p_thema), p_thema) $function$

-- @@ schule.einheit_von_aufgabe(bigint)
CREATE OR REPLACE FUNCTION schule.einheit_von_aufgabe(p_aufgabe bigint)
 RETURNS bigint
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$ select einheit_id from schule.aufgabe where id = p_aufgabe $function$

-- @@ schule.einheit_pruefen_sichtbar(text,bigint,bigint)
CREATE OR REPLACE FUNCTION schule.einheit_pruefen_sichtbar(p_schluessel text, p_lernender bigint, p_einheit bigint)
 RETURNS void
 LANGUAGE plpgsql
 STABLE SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_status text; v_test boolean;
begin
  select status into v_status from schule.einheit where id = p_einheit;
  if v_status is null then raise exception 'Einheit nicht gefunden' using errcode = 'P0001'; end if;
  if v_status in ('geprueft','freigegeben') then return; end if;
  select ist_test into v_test from schule.lernender where id = p_lernender;
  if coalesce(v_test, false) and schule.ist_leiter(p_schluessel) then return; end if;
  raise exception 'Diese Einheit ist noch nicht freigegeben' using errcode = 'P0001';
end $function$

-- @@ api.schule_uebung_pruefen(text,jsonb)
CREATE OR REPLACE FUNCTION api.schule_uebung_pruefen(p_schluessel text, p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_l bigint := (p_daten->>'lernender_id')::bigint;
begin perform schule.zugriff(p_schluessel, v_l);
  perform schule.einheit_pruefen_sichtbar(p_schluessel, v_l, schule.einheit_von_aufgabe((p_daten->>'aufgabe_id')::bigint));
  return schule.uebung_pruefen_wd(v_l, p_daten); end $function$

-- @@ schule.lerntag_aus_versuch()
CREATE OR REPLACE FUNCTION schule.lerntag_aus_versuch()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_tz text; v_fach text;
begin
  select l.zeitzone into v_tz from schule.lernender l where l.id = new.lernender_id;
  select t.fach into v_fach from schule.aufgabe a join schule.thema t on t.id = coalesce(a.thema_id, (select e.thema_id from schule.einheit e where e.id = a.einheit_id)) where a.id = new.aufgabe_id;
  v_tz := coalesce(v_tz, 'UTC');
  insert into schule.lerntag(lernender_id, fach, datum, zeitzone)
  values (new.lernender_id, coalesce(v_fach, 'Mathematik'), (new.am at time zone v_tz)::date, v_tz)
  on conflict do nothing;
  return new;
end $function$

-- @@ schule.sterne_aus_versuch()
CREATE OR REPLACE FUNCTION schule.sterne_aus_versuch()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_pool text;
declare v_wdh text := coalesce(current_setting('schule.wdh_karte', true), ''); -- WD-5: von karte_wdh_ereignis für diesen Versuch gesetzt
begin
  if v_wdh <> '' then perform set_config('schule.wdh_karte', '', true); end if;
  if new.richtig and new.testsitzung_id is null then
    select pool into v_pool from schule.aufgabe where id = new.aufgabe_id;
    if v_pool = 'bonus' then
      if coalesce(new.versuch_nr, 1) = 1 then
        insert into schule.sterne(lernender_id, menge, grund, bezug)
        values (new.lernender_id, schule.sterne_regel('sterne_bonus_richtig'), 'bonus', 'aufgabe:' || new.aufgabe_id)
        on conflict do nothing;
      end if;
    elsif (v_wdh <> '' and v_wdh = (select a.einheit_id || '/' || a.variante_gruppe from schule.aufgabe a where a.id = new.aufgabe_id))
       or (coalesce(new.misch, false) and coalesce(current_setting('schule.misch_ausgang', true), '') <> new.aufgabe_id || ':f' -- FP-S 3: Rückfall
           and (coalesce(new.hilfe, 0) > 0 or coalesce(new.anlauf, 1) = 2)) then -- WD-S 4: Mischkarte mit Hilfe 0 Sterne
      null; -- WD-5: bestandene Wiederholung – Sterne bucht die Wiederholung (grund 'wdh'), nicht doppelt
    else
      insert into schule.sterne(lernender_id, menge, grund, bezug)
      values (new.lernender_id, case when coalesce(new.hilfe, 0) = 0 and coalesce(new.anlauf, 1) = 1 then schule.sterne_regel('sterne_uebung_richtig')
                                     else schule.wd_regel('sterne_uebung_mit_hilfe', 5) end, 'uebung', 'aufgabe:' || new.aufgabe_id) -- FP: 10 selbst, sonst 5
      on conflict do nothing;
    end if;
  end if;
  return new;
end $function$

-- @@ schule.misch_gueltig(bigint,schule.aufgabe,jsonb)
CREATE OR REPLACE FUNCTION schule.misch_gueltig(p_lernender bigint, a schule.aufgabe, p jsonb)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when coalesce(current_setting('schule.misch_entscheid', true), '') like a.id || ':%'   -- FP-S 2: einmal entschieden
              then coalesce((p->>'misch')::boolean, false) and split_part(current_setting('schule.misch_entscheid', true), ':', 2) = 't'
              else coalesce(coalesce((p->>'misch')::boolean, false) and a.pool = 'uebung' and a.stufe in (2, 3) and a.freigegeben
     and exists (select 1 from schule.karte_stand k where k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe and k.sitzt)
     and exists (select 1 from schule.misch_ausgabe m where m.lernender_id = p_lernender and m.aufgabe_id = a.id and m.eingeloest_am is null and m.verfallen_am is null -- I-4
                   and m.ausgegeben_am >= now() - interval '24 hours'
                   and not exists (select 1 from schule.versuch v join schule.aufgabe b on b.id = v.aufgabe_id -- WD-S 4: seit der Ausgabe eine andere Aufgabe der Etappe
                                    where v.lernender_id = p_lernender and b.einheit_id = a.einheit_id and b.variante_gruppe = a.variante_gruppe
                                      and v.aufgabe_id <> a.id and v.am > m.ausgegeben_am)
                   and case when m.einheit_id is not null
                            then not (m.einheit_id = a.einheit_id and m.lernziel is not distinct from a.variante_gruppe) -- I-3: gespeicherte Lage
                            else nullif(p->>'aktuell_einheit', '') is not null and nullif(p->>'aktuell_lernziel', '') is not null
                                 and not ((p->>'aktuell_einheit')::bigint = a.einheit_id and p->>'aktuell_lernziel' = a.variante_gruppe) end), false) end; -- Ausgabe aus 0.81.1
$function$
