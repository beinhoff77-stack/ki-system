-- COCKPIT-S3 – Lehrer-Cockpit „Was wackelt“ Fassung A: je Etappe Landung/Wiederholung/Antworten insgesamt, je Flug der Stand (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/cockpit_s3_einspielen.py – nicht von Hand ändern. Test: tools/tests/cockpit_s3_test.py. Schnittstelle: inhalte/plan/cockpit-s3-schnittstelle.md.
-- Voraussetzung: COCKPIT-S2 (live), KIND-S1 (live). Neu (md5 prosrc): schule.cockpit_s3_etappe(bigint, bigint, text) 6460202249c378ccce4bc7d9e2331a9f, schule.cockpit_s3_flug(bigint, bigint, bigint) 29adb33befd6d86cfeed02be3410486e.
-- Geändert: schule.cockpit_lesen(bigint) an GENAU ZWEI Stellen (Zusatzfelder je Etappe, „stand“ je Flug), harte Bindung: vorher prosrc-md5 12ab7e2d22446b70baba35b1265f46bd (COCKPIT-S2),
--   nachher 3d6dd3d3c2512b4c7b963f6cfad08eb4. Alle bisherigen Felder unverändert (Selbstprüfung je aktivem Kind: Ausgabe ohne neue Felder vorher = nachher).
-- Unverändert: Wertung, Fenster, Regeln, cockpit_bearbeitungen, thema_stufe, reise_karte, Edge. Keine Tabelle, keine Daten, kein Trigger, kein DROP/DELETE.
-- Weiche: alles alt -> anlegen/ändern; alles neu -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
do $ck3$
declare
  fehler text[] := '{}'; z text[] := '{}'; d text; d_alt text; d_neu text; n_alt int; n_neu int; v_kurz text; r record; v_x jsonb; v_y jsonb;
  v_vorher jsonb := '{}'::jsonb; v_ms_vor jsonb := '{}'::jsonb; v_t timestamptz; v_kinder text := ''; v_nicht text[] := '{}'; n int; n_k int := 0;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array['schule.cockpit_lesen(bigint)', 'schule.cockpit_bearbeitungen(bigint, date)', 'schule.lern_datum(bigint, timestamp with time zone)', 'schule.karte_faellig(schule.karte_stand)', 'schule.karte_wdh_in(schule.karte_stand)', 'schule.thema_stufe(bigint, bigint)', 'schule.thema_einheit(bigint)', 'schule.kind_s1_flug_gesetzt(bigint, bigint)'] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  for r in select * from (values ('karte_stand', 'sitzt_am'), ('karte_stand', 'landung_art'), ('karte_stand', 'landung'), ('karte_stand', 'gesetzt_am'), ('karte_stand', 'wdh_stufe'), ('karte_stand', 'faellig_am'), ('flug_erstabschluss', 'am'), ('versuch', 'anlauf')) v(t, c) loop
    if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.t and c.column_name = r.c) then
      fehler := fehler || format('Voraussetzung fehlt: schule.%s.%s', r.t, r.c); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'COCKPIT-S3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Zustand
  d_alt := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.cockpit_lesen(bigint)'));
  z := z || case when md5(d_alt) = '12ab7e2d22446b70baba35b1265f46bd' and ((length(d_alt) - length(replace(d_alt, '                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt)))) j
           from ec where ec.bereich2 is not null),', ''))) / 181) = 1 and ((length(d_alt) - length(replace(d_alt, 'from generate_series(1, 3) s),
                 ''etappen'', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id)))
               order by', ''))) / 213) = 1 then 'alt' when md5(d_alt) = '3d6dd3d3c2512b4c7b963f6cfad08eb4' then 'neu' else 'sonst' end;
  if z[1] = 'sonst' then fehler := fehler || format('schule.cockpit_lesen(bigint) hat nicht den geprüften Stand (md5 %s, erwartet 12ab7e2d22446b70baba35b1265f46bd oder 3d6dd3d3c2512b4c7b963f6cfad08eb4)', md5(d_alt)); end if;
  z := z || case when to_regprocedure('schule.cockpit_s3_etappe(bigint, bigint, text)') is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_s3_etappe(bigint, bigint, text)')) = '6460202249c378ccce4bc7d9e2331a9f' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.cockpit_s3_etappe(bigint, bigint, text) vorhanden, aber nicht im geprüften Stand'; end if;
  z := z || case when to_regprocedure('schule.cockpit_s3_flug(bigint, bigint, bigint)') is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_s3_flug(bigint, bigint, bigint)')) = '29adb33befd6d86cfeed02be3410486e' then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'schule.cockpit_s3_flug(bigint, bigint, bigint) vorhanden, aber nicht im geprüften Stand'; end if;
  n_alt := (select count(*) from unnest(z) x where x = 'alt'); n_neu := (select count(*) from unnest(z) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  if cardinality(fehler) > 0 then raise exception 'COCKPIT-S3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- vorher: Ausgabe und Laufzeit je aktivem Kind (zweiter Aufruf gemessen)
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_x := schule.cockpit_lesen(r.id);
    v_t := clock_timestamp(); v_x := schule.cockpit_lesen(r.id);
    v_ms_vor := v_ms_vor || jsonb_build_object(r.id::text, round(extract(epoch from clock_timestamp() - v_t) * 1000));
    v_vorher := v_vorher || jsonb_build_object(r.id::text, (case when jsonb_typeof(v_x->'fluege') = 'array' then jsonb_set(v_x, '{fluege}', coalesce((select jsonb_agg(case when f ? 'etappen' then jsonb_set(f - 'stand', '{etappen}', coalesce((select jsonb_agg(e - array['gelandet_am', 'landung_art', 'bordkarten', 'wdh_stufe', 'faellig_am', 'wdh_faellig', 'wdh_in_lerntagen', 'antworten_gesamt'] order by i) from jsonb_array_elements(f->'etappen') with ordinality q(e, i)), '[]'::jsonb)) else f - 'stand' end order by fi) from jsonb_array_elements(v_x->'fluege') with ordinality p(f, fi)), '[]'::jsonb)) else v_x end));   -- im Zweitlauf schon mit neuen Feldern: ohne sie vergleichen
  end loop;
  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    execute $c3x$create or replace function schule.cockpit_s3_etappe(p_l bigint, p_e bigint, p_lz text)
 returns jsonb language sql stable set search_path to '' set jit to 'off'
as $function$
  -- COCKPIT-S3: Zusatzfelder je Etappe (alle Schlüssel immer da, null = nicht zutreffend). Quellen, keine eigene Regel:
  --   gelandet_am  Ortstag (schule.lern_datum) von karte_stand.sitzt_am, solange die Etappe sitzt; sonst null (nie oder wieder offen).
  --   landung_art  direkt|sauber|sturm = gespeicherte Art der letzten EIGENEN Landung (Regel wie KIND-S1/ZD-S2: nicht gesetzt, landung_art da,
  --                landung.am = sitzt_am); gesetzt = „Kann er“ gesetzt (gesetzt_am); unbekannt = sitzt, aber keine eigene Landung gespeichert
  --                (vor AB-S gelandet oder „Sitzt wieder“ ohne neue Zählung).
  --   bordkarten   Zählung der letzten eigenen Landung (karte_stand.landung->bordkarten, schule.landung_zaehlen), nur bei eigener Landung einer
  --                sitzenden Etappe (wieder offen: null, wie gelandet_am).
  --   wdh_stufe, faellig_am (Ortstag des gespeicherten Kalenderdatums), wdh_in_lerntagen (schule.karte_wdh_in) – nur solange die Etappe sitzt.
  --   wdh_faellig  schule.karte_faellig(karte_stand) – dieselbe Entscheidung wie Mischkarten und Reisekarte.
  --   antworten_gesamt  tatsächlich bearbeitete Bordkarten des Kindes zu dieser Etappe überhaupt: Menge wie „bearbeitet“ (schule.cockpit_bearbeitungen),
  --                ohne Fenster und ohne leere Testzeilen (ausgelassene Testaufgabe; Leer-Erkennung der Nachprüfung, Gegenprüfung 1400).
  select jsonb_build_object(
    'gelandet_am', case when k.sitzt and k.sitzt_am is not null then schule.lern_datum(p_l, k.sitzt_am) end,
    'landung_art', case when not coalesce(k.sitzt, false) or k.sitzt_am is null then null
                        when x.eigene then k.landung_art when k.gesetzt_am is not null then 'gesetzt' else 'unbekannt' end,
    'bordkarten', case when k.sitzt and x.eigene and coalesce(k.landung->>'bordkarten', '') ~ '^[0-9]{1,9}$' then (k.landung->>'bordkarten')::int end,
    'wdh_stufe', case when k.sitzt then k.wdh_stufe end,
    'faellig_am', case when k.sitzt and k.faellig_am is not null then schule.lern_datum(p_l, k.faellig_am) end,
    'wdh_faellig', coalesce(schule.karte_faellig(k), false),
    'wdh_in_lerntagen', case when k.sitzt then schule.karte_wdh_in(k) end,
    'antworten_gesamt', (select count(*)::int from schule.aufgabe a join schule.versuch v on v.aufgabe_id = a.id
                          where a.einheit_id = p_e and a.variante_gruppe = p_lz and v.lernender_id = p_l and coalesce(v.anlauf, 1) <> 2
                            and a.pool in ('uebung', 'test', 'korrektur', 'sicherung') and coalesce(a.typ, '') <> 'knobel'
                            and not (coalesce(v.client_id, '') like 'srv:leer%' or (v.testsitzung_id is not null and v.antwort is null))))
    from (select 1) d
    left join schule.karte_stand k on k.lernender_id = p_l and k.einheit_id = p_e and k.lernziel = p_lz
    cross join lateral (select coalesce(k.gesetzt_am is null and k.landung_art is not null and (k.landung->>'am') is not null
                                        and (k.landung->>'am')::timestamptz = k.sitzt_am, false) eigene) x;
$function$
$c3x$;
    execute $c3x$revoke all on function schule.cockpit_s3_etappe(bigint, bigint, text) from public$c3x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $c3x$revoke all on function schule.cockpit_s3_etappe(bigint, bigint, text) from anon$c3x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $c3x$revoke all on function schule.cockpit_s3_etappe(bigint, bigint, text) from authenticated$c3x$; end if;
    execute $c3x$comment on function schule.cockpit_s3_etappe(bigint, bigint, text) is 'COCKPIT-S3: Zusatzfelder je Etappe im Cockpit (Landung, Wiederholung, Antworten insgesamt) – nur lesen'$c3x$;
    execute $c3x$create or replace function schule.cockpit_s3_flug(p_l bigint, p_e bigint, p_thema bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- COCKPIT-S3: Stand eines Flugs. Eine Wahrheit mit Reisekarte und Lehrplan-Matrix: schule.thema_stufe (Stufe, Etappen, gelandet, test_offen);
-- fertig = Stufe komplett oder wiederholung (wie schule.lehrplan_schuljahr/SJ-S). fertig_am = Stempel (schule.flug_erstabschluss, wie reise_karte),
-- sonst „Kann er“-Datum (schule.kind_s1_flug_gesetzt, KIND-S1), sonst null. null, wenn der Flug nicht die Einheit seines Themas ist.
-- Fortschritt = gelandet von etappen_gesamt (keine Etappennummer: freie Reihenfolge, Setzen, Wiederöffnen; Gegenprüfung 1400).
declare v_st jsonb; v_fertig boolean; v_test boolean; v_n int; v_g int; v_am timestamptz; v_q text; v_ges jsonb;
begin
  if p_thema is null or schule.thema_einheit(p_thema) is distinct from p_e then return null; end if;
  v_st := schule.thema_stufe(p_l, p_thema);
  v_n := coalesce((v_st->>'etappen')::int, 0); v_g := coalesce((v_st->>'gelandet')::int, 0);
  v_fertig := coalesce(v_st->>'stufe' in ('komplett', 'wiederholung'), false);
  v_test := not v_fertig and coalesce((v_st->>'test_offen')::boolean, false);
  if v_fertig then
    select fe.am into v_am from schule.flug_erstabschluss fe where fe.lernender_id = p_l and fe.einheit_id = p_e;
    if v_am is not null then v_q := 'flugtest';
    else
      v_ges := schule.kind_s1_flug_gesetzt(p_l, p_e);
      v_am := coalesce((v_ges->>'kann_schon_am')::timestamptz, (v_ges->>'wdh_gesetzt_am')::timestamptz);
      if v_am is not null then v_q := 'gesetzt'; end if;
    end if;
  end if;
  return jsonb_build_object('art', case when v_fertig then 'fertig' when v_test then 'flugtest_offen' else 'bei_etappe' end,
    'etappen_gesamt', v_n, 'gelandet', v_g, 'stufe', v_st->>'stufe',
    'fertig_am', case when v_am is not null then schule.lern_datum(p_l, v_am) end, 'fertig_quelle', v_q);
end $function$
$c3x$;
    execute $c3x$revoke all on function schule.cockpit_s3_flug(bigint, bigint, bigint) from public$c3x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $c3x$revoke all on function schule.cockpit_s3_flug(bigint, bigint, bigint) from anon$c3x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $c3x$revoke all on function schule.cockpit_s3_flug(bigint, bigint, bigint) from authenticated$c3x$; end if;
    execute $c3x$comment on function schule.cockpit_s3_flug(bigint, bigint, bigint) is 'COCKPIT-S3: Stand eines Flugs im Cockpit (bei Etappe / Flugtest offen / fertig) aus schule.thema_stufe – nur lesen'$c3x$;
    d := pg_get_functiondef(to_regprocedure('schule.cockpit_lesen(bigint)')); 
    d := replace(d, '                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt)))) j
           from ec where ec.bereich2 is not null),', '                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt))))
                || schule.cockpit_s3_etappe(p_l, ec.einheit_id, ec.lz) j   -- COCKPIT-S3: Zusatzfelder je Etappe (auch Beobachten/Besprechung)
           from ec where ec.bereich2 is not null),');
    d := replace(d, 'from generate_series(1, 3) s),
                 ''etappen'', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id)))
               order by', 'from generate_series(1, 3) s)))
                 || jsonb_build_object(''etappen'', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id),
                                       ''stand'', schule.cockpit_s3_flug(p_l, fx.einheit_id, fx.thema_id))   -- COCKPIT-S3: Stand des Flugs; Etappen mit null-Feldern
               order by');
    execute d;
    v_kurz := 'eingespielt';
  end if;
  -- Selbstprüfung: Stände, Felder, bisherige Ausgabe unverändert
  d_neu := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.cockpit_lesen(bigint)'));
  if md5(d_neu) <> '3d6dd3d3c2512b4c7b963f6cfad08eb4' or md5(replace(replace(d_neu, '                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt))))
                || schule.cockpit_s3_etappe(p_l, ec.einheit_id, ec.lz) j   -- COCKPIT-S3: Zusatzfelder je Etappe (auch Beobachten/Besprechung)
           from ec where ec.bereich2 is not null),', '                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt)))) j
           from ec where ec.bereich2 is not null),'), 'from generate_series(1, 3) s)))
                 || jsonb_build_object(''etappen'', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id),
                                       ''stand'', schule.cockpit_s3_flug(p_l, fx.einheit_id, fx.thema_id))   -- COCKPIT-S3: Stand des Flugs; Etappen mit null-Feldern
               order by', 'from generate_series(1, 3) s),
                 ''etappen'', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id)))
               order by')) <> '12ab7e2d22446b70baba35b1265f46bd'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_s3_etappe(bigint, bigint, text)')) is distinct from '6460202249c378ccce4bc7d9e2331a9f'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_s3_flug(bigint, bigint, bigint)')) is distinct from '29adb33befd6d86cfeed02be3410486e'
     or not coalesce((select p.proconfig @> array['jit=off'] from pg_proc p where p.oid = to_regprocedure('schule.cockpit_lesen(bigint)')), false) then
    raise exception 'COCKPIT-S3 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen (md5 %)', md5(d_neu); end if;
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_t := clock_timestamp(); v_x := schule.cockpit_lesen(r.id);
    v_t := clock_timestamp(); v_x := schule.cockpit_lesen(r.id); n := round(extract(epoch from clock_timestamp() - v_t) * 1000);
    v_y := v_vorher->(r.id::text);
    if (case when jsonb_typeof(v_x->'fluege') = 'array' then jsonb_set(v_x, '{fluege}', coalesce((select jsonb_agg(case when f ? 'etappen' then jsonb_set(f - 'stand', '{etappen}', coalesce((select jsonb_agg(e - array['gelandet_am', 'landung_art', 'bordkarten', 'wdh_stufe', 'faellig_am', 'wdh_faellig', 'wdh_in_lerntagen', 'antworten_gesamt'] order by i) from jsonb_array_elements(f->'etappen') with ordinality q(e, i)), '[]'::jsonb)) else f - 'stand' end order by fi) from jsonb_array_elements(v_x->'fluege') with ordinality p(f, fi)), '[]'::jsonb)) else v_x end) is distinct from v_y then
      raise exception 'COCKPIT-S3 ABBRUCH – nichts geändert: bisherige Felder für Kind-ID % verändert', r.id; end if;
    if exists (select 1 from jsonb_array_elements(coalesce(v_x->'fluege', '[]'::jsonb)) f, jsonb_array_elements(coalesce(f->'etappen', '[]'::jsonb)) e
                where not (e ?& array['gelandet_am', 'landung_art', 'bordkarten', 'wdh_stufe', 'faellig_am', 'wdh_faellig', 'wdh_in_lerntagen', 'antworten_gesamt']))
       or exists (select 1 from jsonb_array_elements(coalesce(v_x->'fluege', '[]'::jsonb)) f where not (f ? 'stand')) then
      raise exception 'COCKPIT-S3 ABBRUCH – nichts geändert: neue Felder fehlen für Kind-ID %', r.id; end if;
    -- Kurzbericht je Kind: Flüge, Etappen, gelandet (davon gesetzt / unbekannt), fällig, Antworten insgesamt, Flug-Stände, ms vorher->nachher
    select format('K%s: F%s E%s gel%s(ges%s,unb%s) fäl%s ant%s st%s/%s/%s ms%s>%s', r.id, (select count(*) from jsonb_array_elements(v_x->'fluege')),
                  count(e), count(e) filter (where e->>'gelandet_am' is not null), count(e) filter (where e->>'landung_art' = 'gesetzt'),
                  count(e) filter (where e->>'landung_art' = 'unbekannt'), count(e) filter (where (e->>'wdh_faellig')::boolean), coalesce(sum((e->>'antworten_gesamt')::int), 0),
                  (select count(*) from jsonb_array_elements(v_x->'fluege') f where f->'stand'->>'art' = 'bei_etappe'),
                  (select count(*) from jsonb_array_elements(v_x->'fluege') f where f->'stand'->>'art' = 'flugtest_offen'),
                  (select count(*) from jsonb_array_elements(v_x->'fluege') f where f->'stand'->>'art' = 'fertig'), v_ms_vor->>(r.id::text), n)
      into d from jsonb_array_elements(coalesce(v_x->'fluege', '[]'::jsonb)) f, jsonb_array_elements(coalesce(f->'etappen', '[]'::jsonb)) e;
    v_kinder := v_kinder || '; ' || d; n_k := n_k + 1;
    -- nur Probe: antworten_gesamt = Bearbeitungen ohne Fenster (schule.cockpit_bearbeitungen ab 1900) minus leere Testzeilen, je Etappe;
    -- >= im Fenster tatsächlich beantwortete; gelandet_am nur bei sitzender Etappe; Flug-Stand: gelandet <= etappen_gesamt; fertig_am nur bei fertig
    begin
      if exists (select 1 from jsonb_array_elements(coalesce(v_x->'fluege', '[]'::jsonb)) f, jsonb_array_elements(coalesce(f->'etappen', '[]'::jsonb)) e
                  where (e->>'antworten_gesamt')::int <> (select count(*) from schule.cockpit_bearbeitungen(r.id, date '1900-01-01') b
                                                           join schule.versuch v on v.id = b.versuch_id
                                                           where b.einheit_id = (f->>'einheit_id')::bigint and b.lernziel = e->>'lernziel' and not (coalesce(v.client_id, '') like 'srv:leer%' or (v.testsitzung_id is not null and v.antwort is null)))
                     or (e->>'antworten_gesamt')::int < (select count(*) from schule.cockpit_bearbeitungen(r.id, schule.cockpit_fenster(r.id)) b
                                                           join schule.versuch v on v.id = b.versuch_id
                                                           where b.einheit_id = (f->>'einheit_id')::bigint and b.lernziel = e->>'lernziel' and not (coalesce(v.client_id, '') like 'srv:leer%' or (v.testsitzung_id is not null and v.antwort is null)))
                     or (e->>'gelandet_am' is not null) is distinct from exists (select 1 from schule.karte_stand k where k.lernender_id = r.id
                          and k.einheit_id = (f->>'einheit_id')::bigint and k.lernziel = e->>'lernziel' and k.sitzt and k.sitzt_am is not null)
                     or ((e->>'wdh_faellig')::boolean and e->>'gelandet_am' is null)) then
        v_nicht := v_nicht || format('Etappenfelder K%s', r.id); end if;
      if exists (select 1 from jsonb_array_elements(coalesce(v_x->'fluege', '[]'::jsonb)) f where f->'stand' <> 'null'::jsonb and (
                   (f->'stand'->>'gelandet')::int > (f->'stand'->>'etappen_gesamt')::int
                   or (f->'stand'->>'fertig_am' is not null and f->'stand'->>'art' <> 'fertig'))) then
        v_nicht := v_nicht || format('Flugstand K%s', r.id); end if;
    exception when others then v_nicht := v_nicht || format('K%s: %s', r.id, left(sqlerrm, 60));
    end;
  end loop;
  if n_k = 0 then v_nicht := v_nicht || text 'kein aktives Kind'; end if;
  v_kurz := format('%s; cl %s>%s%s', v_kurz, left(md5(d_alt), 8), left(md5(d_neu), 8), v_kinder);
  raise exception '%', left(format('COCKPIT-S3 PROBELAUF %s – %s – ALLES zurückgerollt',
    case when cardinality(v_nicht) = 0 then 'bestanden' else 'NICHT vollständig (' || array_to_string(v_nicht, ', ') || ')' end, v_kurz), 595);
end $ck3$;
