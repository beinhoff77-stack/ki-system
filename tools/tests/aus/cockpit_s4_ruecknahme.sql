-- COCKPIT-S4 RÜCKNAHME – die fünf geänderten Funktionen zurück auf den Stand vor COCKPIT-S4 (md5 de68c83a, 22ad96ae, 9ce6a0fb, c9de98be, 3d6dd3d3).
-- Erzeugt von tools/tests/cockpit_s4_einspielen.py. Zuerst die App auf einen Stand ohne die neuen Eingaben bringen (0.99.8 nutzt sie nicht).
-- Bleibt (kein DROP): Spalte cockpit_besprechung.aufgeloest_am und Funktion schule.cockpit_besprechung_aufruf – danach ungenutzt. Folge: leer aufgelöste
-- Besprechungen (Zahl in der Meldung) zählen dann wieder als „frühere“ und als „zuletzt angelegte“.
-- Weiche: alle neu -> zurück; alle alt -> nichts; sonst Abbruch. Eine do-Anweisung, lock_timeout 3 s. Kein DROP, kein DELETE.
do $ck4r$
declare fehler text[] := '{}'; z text[] := '{}'; d text; n_alt int; n_neu int; v_kurz text;
begin
  perform set_config('lock_timeout', '3s', true);
  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)'));
  z := z || case when d = '2712fa113aba3824ae35c9d74540db14' then 'neu' when d = 'de68c83a9c09e423f66072b4e0ec16b5' then 'alt' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || format('%s weder im COCKPIT-S4-Stand noch im Stand davor (md5 %s)', 'schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)', coalesce(d, 'fehlt')); end if;
  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_besprechung_lesen(bigint, bigint)'));
  z := z || case when d = '892435b8a8f3ea35ebb0606445d179e3' then 'neu' when d = '22ad96ae26222728547c8bac835abd00' then 'alt' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || format('%s weder im COCKPIT-S4-Stand noch im Stand davor (md5 %s)', 'schule.cockpit_besprechung_lesen(bigint, bigint)', coalesce(d, 'fehlt')); end if;
  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)'));
  z := z || case when d = 'a320eeff939d8d9bf05b6cbd46ba18d4' then 'neu' when d = '9ce6a0fb61968dbf4f2a935ac6d9f98f' then 'alt' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || format('%s weder im COCKPIT-S4-Stand noch im Stand davor (md5 %s)', 'schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)', coalesce(d, 'fehlt')); end if;
  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('api.schule_cockpit_besprechung_etappe(text, jsonb)'));
  z := z || case when d = '96c1f811f474b7039bc1299095cd5415' then 'neu' when d = 'c9de98bea32c5ef36de6819a342b6663' then 'alt' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || format('%s weder im COCKPIT-S4-Stand noch im Stand davor (md5 %s)', 'api.schule_cockpit_besprechung_etappe(text, jsonb)', coalesce(d, 'fehlt')); end if;
  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_lesen(bigint)'));
  z := z || case when d = 'a81ffbecc47394f1bfbea1e2f6387a28' then 'neu' when d = '3d6dd3d3c2512b4c7b963f6cfad08eb4' then 'alt' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || format('%s weder im COCKPIT-S4-Stand noch im Stand davor (md5 %s)', 'schule.cockpit_lesen(bigint)', coalesce(d, 'fehlt')); end if;
  n_alt := (select count(*) from unnest(z) x where x = 'alt'); n_neu := (select count(*) from unnest(z) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  if cardinality(fehler) > 0 then raise exception 'COCKPIT-S4 RÜCKNAHME ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if n_neu = 0 then v_kurz := 'war schon zurückgenommen, nichts geändert';
  else
    execute $c4x$create or replace function schule.cockpit_besprechung_etappe_setzen(p_l bigint, p_e bigint, p_lz text, p_entfernen boolean, p_von text)
 returns jsonb language plpgsql set search_path to '' set jit to 'off'
as $function$
declare v_b schule.cockpit_besprechung; v_x schule.cockpit_besprechung_etappe; v_nach timestamptz; v_stufe smallint; v_fa bigint[]; v_neu record;
begin
  if p_e is null or coalesce(p_lz, '') = '' then raise exception 'einheit_id und lernziel nötig' using errcode = 'P0001'; end if;
  if not exists (select 1 from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = p_e and q->>'lernziel' = p_lz) then
    raise exception 'Etappe nicht gefunden' using errcode = 'P0001'; end if;
  select * into v_b from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  if p_entfernen then
    if v_b.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'keine offene Besprechung'); end if;
    select * into v_x from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null;
    if v_x.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'nicht in der Besprechung', 'besprechung_id', v_b.id); end if;
    if v_x.besprochen_am is not null then raise exception 'Etappe ist schon besprochen – erst zurücknehmen' using errcode = 'P0001'; end if;
    update schule.cockpit_besprechung_etappe set entfernt_am = clock_timestamp() where id = v_x.id;
    perform schule.cockpit_besprechung_ablegen(v_b.id);
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id);
  end if;
  if v_b.id is null then
    insert into schule.cockpit_besprechung (lernender_id, von) values (p_l, p_von) returning * into v_b;
  end if;
  if exists (select 1 from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null) then
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'schon in der Besprechung', 'besprechung_id', v_b.id);
  end if;
  -- Fehlerstufe und Fehler-Aufgaben seit dem letzten früheren „Besprochen“ dieser Etappe; Neue Aufgabe (nur gezeigt, gespeichert wird welche)
  select max(y.besprochen_am) into v_nach from schule.cockpit_besprechung_etappe y
   where y.lernender_id = p_l and y.einheit_id = p_e and y.lernziel = p_lz and y.besprochen_am is not null and y.entfernt_am is null;
  select coalesce(max(f.stufe), 2)::smallint, coalesce(array_agg(f.aufgabe_id), '{}') into v_stufe, v_fa
    from schule.cockpit_fehler_aufgaben(p_l, p_e, p_lz, v_nach, null) f;
  select * into v_neu from schule.cockpit_neue_aufgabe(p_l, p_e, p_lz, v_stufe, v_fa);
  insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_von, stufe, neue_aufgabe_id, neue_gesehen_am)
  values (v_b.id, p_l, p_e, p_lz, p_von, v_stufe, v_neu.aufgabe_id, v_neu.gesehen_am) returning * into v_x;
  return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'etappe_id', v_x.id);
end $function$
$c4x$;
    execute $c4x$create or replace function schule.cockpit_besprechung_lesen(p_l bigint, p_b bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
declare v_b schule.cockpit_besprechung;
begin
  if p_b is null then select * into v_b from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  else select * into v_b from schule.cockpit_besprechung b where b.id = p_b and b.lernender_id = p_l;
       if v_b.id is null then raise exception 'Besprechung nicht gefunden' using errcode = 'P0001'; end if; end if;
  return jsonb_build_object('ok', true, 'stand', 2, 'lernender_id', p_l,
    'besprechung', case when v_b.id is not null then jsonb_strip_nulls(jsonb_build_object('id', v_b.id, 'angelegt_am', v_b.angelegt_am, 'von', v_b.von,
      'abgelegt_am', v_b.abgelegt_am, 'offen', v_b.abgelegt_am is null,
      'zuletzt_angelegt', v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l),
      'etappen', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
          'einheit_id', x.einheit_id, 'lernziel', x.lernziel, 'hinzugefuegt_am', x.hinzugefuegt_am, 'stufe', x.stufe,
          'flug', (select coalesce(t.unterthema, t.schluessel) from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id = x.einheit_id),
          'titel', (select q->>'titel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = x.einheit_id and q->>'lernziel' = x.lernziel limit 1),
          'kann', (select y.kann from schule.einheit e join schule.etappe_text y on y.thema_id = e.thema_id and y.lernziel = x.lernziel where e.id = x.einheit_id),
          'erklaerung', jsonb_build_object('einheit_id', x.einheit_id, 'lernziel', x.lernziel),
          'besprochen_am', x.besprochen_am, 'besprochen_von', x.besprochen_von,
          'zuruecknehmbar', x.besprochen_am is not null and v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l)
                            and not schule.cockpit_np_seither(p_l, x.einheit_id, x.lernziel, x.besprochen_am),
          'nachpruefung', case when x.besprochen_am is not null then schule.cockpit_nachpruefung(p_l, x.einheit_id, x.lernziel, x.besprochen_am, x.stufe, array_remove(x.fehler_aufgaben || x.neue_aufgabe_id, null)) end,
          -- Fehler-Aufgaben: dieselbe Aufgabe OHNE Antwort des Kindes, mit Lösung und Lösungsweg (zum Aufklappen) und Regel-Kennung
          'fehler_aufgaben', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                  'stufe', f.stufe, 'falsch', f.falsch, 'selbst_berichtigt', f.selbst_berichtigt, 'zuletzt', f.zuletzt,
                                  'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
                                  'regel', (select r.regel from schule.aufgabe_regel r where r.aufgabe_id = a.id)))
                                  order by f.zuletzt desc, a.id), '[]'::jsonb)
                                from schule.cockpit_fehler_aufgaben(p_l, x.einheit_id, x.lernziel,
                                       (select max(y.besprochen_am) from schule.cockpit_besprechung_etappe y where y.lernender_id = p_l and y.einheit_id = x.einheit_id
                                           and y.lernziel = x.lernziel and y.besprochen_am is not null and y.entfernt_am is null and y.id <> x.id
                                           and y.besprochen_am < coalesce(x.besprochen_am, 'infinity')),
                                       x.besprochen_am) f join schule.aufgabe a on a.id = f.aufgabe_id),
          'neue_aufgabe', (select jsonb_strip_nulls(jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                  'stufe', a.stufe, 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg, 'schon_gesehen_am', x.neue_gesehen_am))
                             from schule.aufgabe a where a.id = x.neue_aufgabe_id)))
          order by x.hinzugefuegt_am, x.id), '[]'::jsonb)
          from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.entfernt_am is null))) end,
    'fruehere', (select coalesce(jsonb_agg(jsonb_build_object('id', b.id, 'angelegt_am', b.angelegt_am, 'abgelegt_am', b.abgelegt_am,
                   'etappen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = b.id and x.entfernt_am is null),
                   'besprochen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = b.id and x.entfernt_am is null and x.besprochen_am is not null))
                   order by b.id desc), '[]'::jsonb)
                   from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is not null));
end $function$
$c4x$;
    execute $c4x$create or replace function schule.cockpit_besprochen_setzen(p_l bigint, p_b bigint, p_e bigint, p_lz text, p_zurueck boolean, p_von text)
 returns jsonb language plpgsql set search_path to '' set jit to 'off'
as $function$
declare v_b schule.cockpit_besprechung; v_x schule.cockpit_besprechung_etappe; v_nach timestamptz; v_stufe smallint; v_abgelegt boolean; v_fa bigint[];
  v_zeit timestamptz;
begin
  -- Gegenprüfungen 1372/1374: Tabellensperre SHARE auf schule.versuch (wartet auf alle laufenden Antwort-Transaktionen, hält neue bis zum Ende dieser
  -- Aktion an; höchstens 3 s, sonst Abbruch „bitte erneut versuchen“), danach die Zeit. Jede Antwort hat damit eine Ereigniszeit eindeutig vor oder nach
  -- „Besprochen“/„Zurücknehmen“. Die Antwortwege bekommen keine neue Sperre und keine neue Sperrfolge.
  perform set_config('lock_timeout', '3s', true);
  lock table schule.versuch in share mode;
  v_zeit := clock_timestamp();
  select * into v_b from schule.cockpit_besprechung b where b.id = p_b and b.lernender_id = p_l;
  if v_b.id is null then raise exception 'Besprechung nicht gefunden' using errcode = 'P0001'; end if;
  select * into v_x from schule.cockpit_besprechung_etappe x where x.besprechung_id = p_b and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null;
  if v_x.id is null then raise exception 'Etappe ist nicht in dieser Besprechung' using errcode = 'P0001'; end if;
  if p_zurueck then
    -- Zurücknehmen: nur in der zuletzt angelegten Besprechung des Kindes und nur, solange das Kind in der Etappe seither nichts beantwortet hat
    if v_x.besprochen_am is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'nicht besprochen'); end if;
    if v_b.id <> (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l) then
      raise exception 'Zurücknehmen nur in der zuletzt angelegten Besprechung' using errcode = 'P0001'; end if;
    if schule.cockpit_np_seither(p_l, p_e, p_lz, v_x.besprochen_am) then
      raise exception 'Nachprüfung läuft schon – das Kind hat in der Etappe seither geantwortet' using errcode = 'P0001'; end if;
    update schule.cockpit_besprechung_etappe set besprochen_am = null, besprochen_von = null, zurueck_am = v_zeit, fehler_aufgaben = '{}' where id = v_x.id;
    update schule.cockpit_besprechung set abgelegt_am = null where id = v_b.id and abgelegt_am is not null;
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'offen', true);
  end if;
  if v_x.besprochen_am is not null then
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'schon besprochen', 'besprochen_am', v_x.besprochen_am); end if;
  -- Fehlerstufe neu (bis jetzt aufgelaufene Fehler); alle bisherigen Fehler der Etappe gelten ab jetzt als erledigt
  select max(y.besprochen_am) into v_nach from schule.cockpit_besprechung_etappe y
   where y.lernender_id = p_l and y.einheit_id = p_e and y.lernziel = p_lz and y.besprochen_am is not null and y.entfernt_am is null;
  select coalesce(max(f.stufe), v_x.stufe)::smallint, coalesce(array_agg(f.aufgabe_id order by f.aufgabe_id), '{}') into v_stufe, v_fa
    from schule.cockpit_fehler_aufgaben(p_l, p_e, p_lz, v_nach, null) f;
  -- die Fehler-Aufgaben dieser Besprechung werden festgehalten: sie zählen nicht als Nachprüfung und kommen nicht als Nachprüfungskarte
  update schule.cockpit_besprechung_etappe set besprochen_am = v_zeit, besprochen_von = p_von, stufe = greatest(v_stufe, v_x.stufe), fehler_aufgaben = v_fa
   where id = v_x.id;
  v_abgelegt := coalesce(schule.cockpit_besprechung_ablegen(v_b.id), false);
  return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'besprochen_am', v_zeit, 'abgelegt', v_abgelegt);
end $function$
$c4x$;
    execute $c4x$create or replace function api.schule_cockpit_besprechung_etappe(p_schluessel text, p_daten jsonb default null)
 returns jsonb language plpgsql security definer set search_path to '' set jit to 'off'
as $function$
declare v_l bigint := case when coalesce(p_daten->>'lernender_id', '') ~ '^[0-9]{1,18}$' then (p_daten->>'lernender_id')::bigint end;
  v_a schule.cockpit_anfrage; v_md5 text; v_ant jsonb;
begin
  perform schule.wer_tn(p_schluessel);
  if not schule.ist_leiter(p_schluessel) then raise exception 'Nur Eltern/Lehrer' using errcode = 'P0001'; end if;
  perform schule.zugriff(p_schluessel, v_l);
  if not exists (select 1 from schule.lernender where id = v_l and aktiv) then raise exception 'Kind nicht gefunden' using errcode = 'P0001'; end if;

  if coalesce(p_daten->>'einheit_id', '') !~ '^[0-9]{1,18}$' then raise exception 'einheit_id: Zahl' using errcode = 'P0001'; end if;
  if p_daten ? 'entfernen' and jsonb_typeof(p_daten->'entfernen') <> 'boolean' then raise exception 'entfernen: true oder false' using errcode = 'P0001'; end if;
  -- Gegenprüfung 1357: dieselbe Anfrage (anfrage_id) noch einmal -> dieselbe Antwort, nichts geändert; andere Anfrage mit gleicher ID -> Fehler
  if coalesce(p_daten->>'anfrage_id', '') !~ '^[A-Za-z0-9_.:-]{8,100}$' then raise exception 'anfrage_id: 8–100 Zeichen (Buchstaben, Ziffern, _ . : -)' using errcode = 'P0001'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.cockpit_besprechung'), v_l::int);
  v_md5 := md5('etappe' || ':' || (p_daten - 'anfrage_id')::text);
  select * into v_a from schule.cockpit_anfrage x where x.lernender_id = v_l and x.anfrage_id = p_daten->>'anfrage_id';
  if v_a.anfrage_id is not null then
    if v_a.daten_md5 <> v_md5 then raise exception 'anfrage_id schon für eine andere Anfrage verwendet' using errcode = 'P0001'; end if;
    return v_a.antwort || jsonb_build_object('geaendert', false, 'wiederholt', true);
  end if;
  v_ant := schule.cockpit_besprechung_etappe_setzen(v_l, (p_daten->>'einheit_id')::bigint, p_daten->>'lernziel', coalesce((p_daten->>'entfernen')::boolean, false), schule.ww_von(p_schluessel));

  insert into schule.cockpit_anfrage (lernender_id, anfrage_id, aktion, daten_md5, antwort) values (v_l, p_daten->>'anfrage_id', 'etappe', v_md5, v_ant);
  return v_ant;
end $function$
$c4x$;
    execute $c4x$create or replace function schule.cockpit_lesen(p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
declare v_von date := schule.cockpit_fenster(p_l); v_erg jsonb;
  v_schwelle int := schule.wd_regel('cockpit_fehler', 2); v_lt int := schule.wd_regel('cockpit_lerntage', 10);
begin
  with b as (select * from schule.cockpit_bearbeitungen(p_l, v_von)),
  -- COCKPIT-S2: letzter „Besprochen“-Vermerk je Etappe (mit Nachprüfung) und Etappen der offenen Besprechung; Fehler bis „Besprochen“ sind erledigt
  bs as (select * from schule.cockpit_besprochen_stand(p_l)),
  ib as (select x.besprechung_id, x.einheit_id, x.lernziel from schule.cockpit_besprechung_etappe x join schule.cockpit_besprechung y on y.id = x.besprechung_id
          where y.lernender_id = p_l and y.abgelegt_am is null and x.entfernt_am is null and x.besprochen_am is null),
  -- nach bestandener Nachprüfung gilt für spätere Fehler (nach der entscheidenden Antwort) wieder die normale Eingangsregel
  be as (select b.* from b left join bs on bs.einheit_id = b.einheit_id and bs.lernziel = b.lernziel
          where bs.besprochen_am is null or b.am > case when bs.np->>'status' = 'bestanden' then (bs.np->>'entschieden_am')::timestamptz else bs.besprochen_am end),
  bo as (select x.* from schule.cockpit_beobachten x where x.lernender_id = p_l and x.zurueck_am is null),
  -- je Etappe (im Fenster bearbeitet oder beobachtet)
  ep as (select b.einheit_id, b.lernziel lz from be b union select bo.einheit_id, bo.lernziel from bo
         union select bs.einheit_id, bs.lernziel from bs where bs.np->>'status' <> 'bestanden' union select ib.einheit_id, ib.lernziel from ib),
  ea as (select ep.einheit_id, ep.lz,
                (select count(*) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) bearbeitet,
                (select count(*) filter (where b.falsch) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) falsch,
                (select coalesce(sum(b.gewicht) filter (where b.falsch), 0) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) gewicht,
                (select count(*) filter (where b.selbst_berichtigt) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) selbst,
                (select max(b.am) filter (where b.falsch) from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) letzter_fehler,
                exists (select 1 from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz and b.falsch group by b.aufgabe_id having count(distinct b.tag) >= 2) gleiche_aufgabe,
                (select jsonb_build_object('id', bo.id, 'am', bo.am, 'von', bo.von) from bo where bo.einheit_id = ep.einheit_id and bo.lernziel = ep.lz) beob,
                (select to_jsonb(bs) from bs where bs.einheit_id = ep.einheit_id and bs.lernziel = ep.lz) bsp,
                (select ib.besprechung_id from ib where ib.einheit_id = ep.einheit_id and ib.lernziel = ep.lz) ib_id
           from ep),
  eb as (select ea.*,
                array_remove(array[case when ea.gewicht >= v_schwelle then 'fehler' end,   -- Regel cockpit_fehler (Standard 2)
                                   case when ea.gleiche_aufgabe then 'gleiche_aufgabe' end], null) gruende,
                coalesce(ea.beob is not null and ea.letzter_fehler > (ea.beob->>'am')::timestamptz, false) neu_nach_beob
           from ea),
  -- COCKPIT-S2: Besprochen (neuer als ein Beobachten-Vermerk) geht vor, solange die Nachprüfung nicht bestanden ist: nicht bestanden (2 von 3 falsch)
  -- -> wieder da (oben); laufend -> unten mit Nachprüfung, auch bei einem einzelnen neuen Fehler; bestanden -> normale Eingangsregel für spätere Fehler,
  -- ohne solche nicht mehr gezeigt (Verlauf bleibt gespeichert). Etappe in der offenen Besprechung: Zustand in_besprechung.
  ed as (select eb.*, eb.bsp is not null and (eb.beob is null or (eb.beob->>'am')::timestamptz < (eb.bsp->>'besprochen_am')::timestamptz)
                      and eb.bsp->'np'->>'status' <> 'bestanden' mit_bsp
           from eb),
  ec0 as (select eb.*,
                case when eb.mit_bsp then case when eb.bsp->'np'->>'status' = 'nicht_bestanden' then 'oben' else 'unten' end
                     when eb.beob is not null then case when eb.neu_nach_beob then 'oben' else 'unten' end
                     when cardinality(eb.gruende) > 0 then 'oben'
                     when eb.falsch > 0 or eb.selbst > 0 then 'unten' end bereich,
                case when eb.mit_bsp then case when eb.bsp->'np'->>'status' = 'nicht_bestanden' then 'wieder_da'
                                               when (eb.bsp->'np'->>'ueberfaellig')::boolean then 'nachpruefung_ueberfaellig'
                                               when (eb.bsp->'np'->>'gezaehlt')::int > 0 then 'nachpruefung' else 'besprochen' end
                     when eb.beob is not null and not eb.neu_nach_beob then 'beobachtet'
                     when eb.beob is not null then 'neu_nach_beobachten'
                     when cardinality(eb.gruende) > 0 then 'zu_besprechen'
                     when eb.falsch > 0 then 'einzelne_fehler'
                     when eb.selbst > 0 then 'nur_selbst_berichtigt' end zustand
           from ed eb),
  ec as (select ec0.*, case when ec0.ib_id is not null then coalesce(ec0.bereich, 'unten') else ec0.bereich end bereich2,
                case when ec0.ib_id is not null then 'in_besprechung' else ec0.zustand end zustand2 from ec0),
  ej as (select ec.einheit_id, ec.lz, ec.bereich2 bereich, ec.gewicht, ec.falsch,
                jsonb_strip_nulls(jsonb_build_object('lernziel', ec.lz,
                  'titel', (select q->>'titel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = ec.einheit_id and q->>'lernziel' = ec.lz limit 1),
                  'kann', (select x.kann from schule.einheit e join schule.etappe_text x on x.thema_id = e.thema_id and x.lernziel = ec.lz where e.id = ec.einheit_id),
                  'bereich', ec.bereich2, 'zustand', ec.zustand2, 'gruende', to_jsonb(ec.gruende),
                  'besprechung', case when ec.ib_id is not null then jsonb_build_object('id', ec.ib_id, 'zustand_vorher', ec.zustand) end,
                  'verlauf', case when ec.bsp is not null then jsonb_build_object('besprochen_anzahl', ec.bsp->'anzahl', 'besprochen_am', ec.bsp->'besprochen_am',
                                    'besprechung_id', ec.bsp->'besprechung_id', 'nachpruefung', ec.bsp->'np') end,
                  'beobachtet', ec.beob, 'falsch', ec.falsch, 'gewicht', ec.gewicht, 'bearbeitet', ec.bearbeitet, 'selbst_berichtigt', ec.selbst,
                  'stufen', (select jsonb_object_agg(s::text, jsonb_build_object(
                                 'falsch', (select count(*) from be b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.falsch and b.stufe = s),
                                 'bearbeitet', (select count(*) from be b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.stufe = s))) from generate_series(1, 3) s),
                  'fehler', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('versuch_id', b.versuch_id, 'am', b.am, 'tag', b.tag, 'stufe', b.stufe,
                                    'test', b.test_art, 'gewicht', b.gewicht, 'selbst_berichtigt', case when b.selbst_berichtigt then true end,
                                    'aufgabe', jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                                                  'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg),
                                    'antwort', b.antwort, 'erst_antwort', case when not b.selbst_berichtigt then b.erst_antwort end,
                                    'dauer_ms', case when not coalesce(b.dauer_unterbrochen, false) then b.dauer_ms end,
                                    'dauer_unterbrochen', case when b.dauer_unterbrochen then true end,
                                    'ueblich_ms', u.ms, 'ueblich_basis', u.basis,
                                    'ampel', case when b.dauer_ms is null or coalesce(b.dauer_unterbrochen, false) or u.ms is null or u.ms = 0 then null
                                                  when b.dauer_ms <= u.ms * 1.3 then 'gruen' when b.dauer_ms <= u.ms * 2.0 then 'gelb' else 'rot' end))
                                    order by b.am desc, b.versuch_id desc), '[]'::jsonb)
                               from be b join schule.aufgabe a on a.id = b.aufgabe_id
                               cross join lateral (select (x->>'ms')::int ms, x->>'basis' basis from schule.cockpit_ueblich(p_l, b.einheit_id, b.lernziel, b.stufe) x) u
                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt))))
                || schule.cockpit_s3_etappe(p_l, ec.einheit_id, ec.lz) j   -- COCKPIT-S3: Zusatzfelder je Etappe (auch Beobachten/Besprechung)
           from ec where ec.bereich2 is not null),
  -- je Flug (Einheit): Zahlen über den GANZEN Flug im Fenster, Etappen-Zahlen über den Katalog
  fl as (select b.einheit_id, count(*) bearbeitet, count(*) filter (where b.falsch) falsch from b group by b.einheit_id),
  ges as (select count(*) bearbeitet, count(*) filter (where b.falsch) falsch from b),
  fx as (select e.id einheit_id, e.thema_id, (select coalesce(t.unterthema, t.schluessel) from schule.thema t where t.id = e.thema_id) titel,
                jsonb_array_length(coalesce(e.inhalt->'etappen', '[]'::jsonb)) etappen_gesamt
           from schule.einheit e where e.id in (select ej.einheit_id from ej))
  select jsonb_build_object('ok', true, 'stand', 2, 'lernender_id', p_l,
    'besprechung', jsonb_build_object('offen', (select jsonb_build_object('id', y.id, 'angelegt_am', y.angelegt_am,
                       'etappen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = y.id and x.entfernt_am is null),
                       'besprochen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = y.id and x.entfernt_am is null and x.besprochen_am is not null))
                     from schule.cockpit_besprechung y where y.lernender_id = p_l and y.abgelegt_am is null),
                   'fruehere', (select count(*) from schule.cockpit_besprechung y where y.lernender_id = p_l and y.abgelegt_am is not null)), 'heute', schule.heute_tag(p_l), 'fenster', jsonb_build_object('lerntage', v_lt, 'von', v_von),
    'regeln', jsonb_build_object('fehler', v_schwelle, 'lerntage', v_lt, 'flugtest_gewicht', 2,
                                 'ampel', jsonb_build_object('gelb_ab', 1.3, 'rot_ab', 2.0), 'ueblich_ab_messungen', 5,
                                 'ueblich_basis', jsonb_build_array('etappe', 'flug')),
    'zahlen', jsonb_build_object('oben', (select count(*) from ej where ej.bereich = 'oben'), 'unten', (select count(*) from ej where ej.bereich = 'unten')),
    'gesamt', (select jsonb_build_object('falsch', ges.falsch, 'bearbeitet', ges.bearbeitet) from ges),
    'fluege', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('einheit_id', fx.einheit_id, 'thema_id', fx.thema_id, 'titel', fx.titel,
                 'etappen_gesamt', fx.etappen_gesamt,
                 'etappen_oben', (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'oben'),
                 'etappen_unten', (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'unten'),
                 'etappen_ohne_fehler', greatest(fx.etappen_gesamt - (select count(*) from ej where ej.einheit_id = fx.einheit_id), 0),
                 'falsch', coalesce(fl.falsch, 0), 'bearbeitet', coalesce(fl.bearbeitet, 0),
                 'schnitt_ohne_flug', jsonb_build_object('falsch', ges.falsch - coalesce(fl.falsch, 0), 'bearbeitet', ges.bearbeitet - coalesce(fl.bearbeitet, 0)),
                 'stufen', (select jsonb_object_agg(s::text, jsonb_build_object(
                                'falsch', (select count(*) from b where b.einheit_id = fx.einheit_id and b.falsch and b.stufe = s),
                                'bearbeitet', (select count(*) from b where b.einheit_id = fx.einheit_id and b.stufe = s))) from generate_series(1, 3) s)))
                 || jsonb_build_object('etappen', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id),
                                       'stand', schule.cockpit_s3_flug(p_l, fx.einheit_id, fx.thema_id))   -- COCKPIT-S3: Stand des Flugs; Etappen mit null-Feldern
               order by (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'oben') desc, coalesce(fl.falsch, 0) desc, fx.einheit_id)
             from fx left join fl on fl.einheit_id = fx.einheit_id cross join ges), '[]'::jsonb))
    into v_erg;
  return v_erg;
end $function$
$c4x$;
    v_kurz := 'zurückgenommen';
  end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)')) is distinct from 'de68c83a9c09e423f66072b4e0ec16b5'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_besprechung_lesen(bigint, bigint)')) is distinct from '22ad96ae26222728547c8bac835abd00'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)')) is distinct from '9ce6a0fb61968dbf4f2a935ac6d9f98f'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('api.schule_cockpit_besprechung_etappe(text, jsonb)')) is distinct from 'c9de98bea32c5ef36de6819a342b6663'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_lesen(bigint)')) is distinct from '3d6dd3d3c2512b4c7b963f6cfad08eb4' then
    raise exception 'COCKPIT-S4 RÜCKNAHME ABBRUCH – nichts geändert: nicht vollständig'; end if;
  v_kurz := format('%s; leer aufgelöste Besprechungen: %s', v_kurz,
                   (select count(*) from schule.cockpit_besprechung b where (to_jsonb(b)->>'aufgeloest_am') is not null));
  raise notice 'COCKPIT-S4 RÜCKNAHME %', v_kurz;
end $ck4r$;
