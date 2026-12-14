-- Nachbau-Ergaenzung (lokales PostgreSQL, NICHTS davon laeuft auf der echten Datenbank): die Triggerkette von versuch und karte_stand.
-- ECHTE Funktionstexte (pg_get_functiondef der echten Datenbank, 14.12.2026, nur SELECT; geprueft: keine Namen, keine Lern- oder Kinderdaten, keine Schluessel).
-- Der Test vergleicht md5(pg_get_functiondef) im Nachbau mit den Werten der echten Datenbank (Tabelle echte_md5 unten).
--   Trigger versuch:      versuch_karte (-> offene_entscheiden, versuch_wertung, versuch_buchen -> versuch_buchen_np0 -> karte_buchen | misch_buchen, expedition_buchen)
--   BEFORE UPDATE karte_stand: karte_np_takt, karte_wdh_ereignis, karte_wdh_zaehler
--   AFTER  karte_stand:   karte_zusatz_abschluss -> zusatz_landung_ausloesen (-> zusatz_eingeplant, zusatz_geschafft_buchen), karte_expedition_angebot (kommt aus dem Staffel-Paket)
-- STAND-INS (nicht echt): siehe unten (leere Hilfstabellen und Hilfsfunktionen der nicht erreichten Zweige).
set search_path = '';

-- STAND-INS (nicht echt): Tabellen und Funktionen, die nur in nicht erreichten Zweigen oder als leere Menge vorkommen
create table schule.wdh_runde_etappe (lernender_id bigint, tag date, einheit_id bigint, lernziel text, np_aufgabe_id bigint, bearbeitet_am timestamptz);
create table schule.wdh_runde (lernender_id bigint, tag date, fertig_am timestamptz);
create table schule.abgelegt (lernender_id bigint, bezug text);
create table schule.route (id bigserial primary key, lernender_id bigint, block_id bigint, art text, status text, ausgelassen bigint[], position int, revision int default 0, geaendert_am timestamptz);
create table schule.block_thema (block_id bigint, thema_id bigint, reihenfolge int);
alter table schule.thema add column if not exists zusatz text[];
create function schule.kind_gruppe(p_l bigint) returns text language sql stable set search_path to '' as $$ select (select l.schulart || '_' || l.klasse from schule.lernender l where l.id = p_l) $$;
create function schule.ist_plan(r schule.route) returns boolean language sql stable set search_path to '' as $$ select false $$;
create function schule.wdh_aufgabe_da(p_l bigint, p_e bigint, p_lz text) returns boolean language sql set search_path to '' as $$ select false $$;
create function schule.wdh_ablegen(p_l bigint, p_e bigint, p_lz text) returns jsonb language sql set search_path to '' as $$ select null::jsonb $$;
create function schule.thema_einheit(p_t bigint) returns bigint language sql stable set search_path to '' as $$ select null::bigint $$;
create function schule.sterne_regel(p text) returns int language sql stable set search_path to '' as $$ select 100 $$;
create function schule.zusatz_gelandet(p_l bigint, p_e bigint) returns boolean language sql set search_path to '' as $$ select false $$;
create function schule.ort_stand(p_l bigint, p_b bigint) returns jsonb language sql set search_path to '' as $$ select '{}'::jsonb $$;


CREATE OR REPLACE FUNCTION schule.heute_tag(p_l bigint)
 RETURNS date
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select (now() at time zone coalesce((select l.zeitzone from schule.lernender l where l.id = p_l), 'Europe/Berlin'))::date;
$function$;

CREATE OR REPLACE FUNCTION schule.offene_entscheiden(p_l bigint, p_ausser bigint DEFAULT NULL::bigint)
 RETURNS integer
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare o schule.versuch; w text; n_gebucht int := 0;
begin
  for o in with beansprucht as (
             update schule.versuch x set wertung_offen = false
              where x.id in (select y.id from schule.versuch y where y.lernender_id = p_l and y.wertung_offen and y.id is distinct from p_ausser
                               and schule.versuch_wertung(y) <> 'offen' for update skip locked)
                and x.wertung_offen
             returning x.*)
           select * from beansprucht order by am, id loop
    w := schule.versuch_wertung(o);
    update schule.versuch set wertung_fest = w where id = o.id;
    o.wertung_fest := w;
    if w = 'falsch' then perform schule.versuch_buchen(o); n_gebucht := n_gebucht + 1; end if;
  end loop;
  return n_gebucht;
end $function$;

CREATE OR REPLACE FUNCTION schule.versuch_wertung(v schule.versuch)
 RETURNS text
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case
    when v.testsitzung_id is not null then 'test'
    when v.wertung_fest is not null then v.wertung_fest            -- I-3: einmal entschieden, bleibt es
    when v.anlauf = 2 and coalesce((select p.anlauf = 1 and p.wertung_fest = 'falsch' from schule.versuch p
                                      where p.lernender_id = v.lernender_id and p.aufgabe_id = v.aufgabe_id and p.testsitzung_id is null
                                        and (p.am, p.id) < (v.am, v.id) order by p.am desc, p.id desc limit 1), false) then 'neutral' -- I-3: 2. Anlauf nach endgültig gebuchtem 1. Anlauf
    when v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1 then 'eigen'
    when v.richtig then 'neutral'                                   -- Tipp oder 2. Anlauf richtig: zählt nicht, bricht nichts
    when coalesce(v.anlauf, 0) <> 1 then 'falsch'                   -- ohne zweite Chance oder 2. Anlauf: endgültig
    when exists (select 1 from schule.versuch n where n.lernender_id = v.lernender_id and n.aufgabe_id = v.aufgabe_id and n.testsitzung_id is null
                   and n.anlauf = 2 and (n.am, n.id) > (v.am, v.id) and n.am <= v.am + interval '30 minutes') then 'ersetzt' -- der 2. Anlauf entscheidet
    when v.am < now() - interval '30 minutes'
      or exists (select 1 from schule.versuch n where n.lernender_id = v.lernender_id and n.testsitzung_id is null and n.id <> v.id
                   and (n.am, n.id) > (v.am, v.id) and not (n.aufgabe_id = v.aufgabe_id and n.anlauf = 2)) then 'falsch' -- weitergegangen: endgültig
    else 'offen' end;
$function$;

CREATE OR REPLACE FUNCTION schule.versuch_buchen(v schule.versuch)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_alt text := coalesce(current_setting('schule.np_frage', true), ''); v_np text;
begin
  select r.einheit_id || '/' || r.lernziel into v_np from schule.wdh_runde_etappe r where r.lernender_id = v.lernender_id and r.np_aufgabe_id = v.aufgabe_id and r.bearbeitet_am is null
     and r.tag = schule.lern_datum(v.lernender_id, v.am) and not coalesce(v.misch, false) and v.testsitzung_id is null
     and not exists (select 1 from schule.karte_stand k where k.lernender_id = r.lernender_id and k.einheit_id = r.einheit_id and k.lernziel = r.lernziel and schule.karte_faellig(k));
  perform set_config('schule.np_frage', coalesce(v_np, ''), true);   -- NP-RUNDE: gilt nur für diese Buchung (auch eine später nachgebuchte erste Antwort)
  perform schule.versuch_buchen_np0(v);
  perform set_config('schule.np_frage', v_alt, true);
end $function$;

CREATE OR REPLACE FUNCTION schule.versuch_buchen_np0(v schule.versuch)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
begin
  if v.wertung_fest = 'neutral' and not v.richtig then return; end if; -- I-3: 2. Anlauf nach endgültigem Fehler bucht nichts (Aufrufer gibt die Wertung im Datensatz mit)
  if coalesce(v.misch, false) then perform schule.misch_buchen(v.lernender_id, v.aufgabe_id, v.richtig, v.hilfe, now());
    if current_setting('schule.misch_ausgang', true) = v.aufgabe_id || ':f' then update schule.versuch set misch = false where id = v.id; end if; -- FP-S 3
  else perform schule.karte_buchen(v.lernender_id, v.aufgabe_id, v.richtig, v.hilfe, now()); end if;
  perform schule.expedition_buchen(v.lernender_id, v.aufgabe_id, v.richtig, v.hilfe, v.anlauf, now()); -- prüft selbst den Pool
end $function$;

CREATE OR REPLACE FUNCTION schule.versuch_karte()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare w text; v_neu schule.versuch;
begin
  if new.testsitzung_id is not null then return new; end if;
  perform schule.offene_entscheiden(new.lernender_id, new.id); -- I-2/H2, seit I-3 mit Beanspruchen
  w := schule.versuch_wertung(new);
  if w = 'offen' then
    update schule.versuch set wertung_offen = true where id = new.id;
  else
    update schule.versuch set wertung_fest = w where id = new.id;
    v_neu := new; v_neu.wertung_fest := w;
    perform schule.versuch_buchen(v_neu);
  end if;
  return new;
end $function$;

CREATE OR REPLACE FUNCTION schule.karte_np_takt()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_zu boolean := new.sitzt is distinct from old.sitzt;
begin
  if coalesce(current_setting('schule.np_frage', true), '') = old.einheit_id || '/' || old.lernziel and old.sitzt and (new.richtig > old.richtig or new.falsch > old.falsch) and not coalesce(schule.karte_faellig(old), false) then
    new.sitzt := old.sitzt; new.sitzt_am := old.sitzt_am; new.wdh_stufe := old.wdh_stufe; new.faellig_am := old.faellig_am; new.wdh_ab := old.wdh_ab; new.wdh_lerntage := old.wdh_lerntage;
    new.wdh_fehler := old.wdh_fehler; new.geoeffnet_am := old.geoeffnet_am; new.wdh_erlass := old.wdh_erlass; new.wdh_sprung := old.wdh_sprung;   -- NP-Frage auf nicht fälliger Etappe: Takt unverändert
    if v_zu then   -- Wiederöffnen (2. Fehler) hat beide genullt: auf den Stand nach der Buchung ohne Wiederöffnen
      new.folge := case when old.gesetzt_am is null then old.folge else 0 end; new.fehler_folge := case when old.gesetzt_am is null then old.fehler_folge else old.fehler_folge + (new.falsch - old.falsch) end;
    end if;
  end if;
  return new;
end $function$;

CREATE OR REPLACE FUNCTION schule.karte_wdh_zaehler()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_b text; v_art text; v_alt jsonb;
begin
  -- WDH-R2: nur zählen, nie etwas verhindern. Gezählt wird eine Antwort auf eine FÄLLIGE gelandete Etappe (wie karte_wdh_ereignis: „Wiederholung“),
  -- ausgenommen Mischkarten ohne gültige Ausgabe (schule.kein_wdh). Wiederholung A–E = wdh_stufe 0–4 zum Zeitpunkt der Antwort.
  if (new.richtig <= old.richtig and new.falsch <= old.falsch) or not old.sitzt then return new; end if;
  if schule.wd_regel('wdh_fragen_zaehlen', 1) <> 1 then return new; end if;
  if coalesce(current_setting('schule.kein_wdh', true), '') = '1' then return new; end if;
  if old.wdh_stufe is null or old.wdh_stufe not between 0 and 4 then return new; end if;
  begin
    if not coalesce(schule.karte_faellig(old), false) then return new; end if;
    v_b := chr(65 + old.wdh_stufe);
    v_art := case when new.falsch > old.falsch then 'falsch'
                  when coalesce(nullif(current_setting('schule.antwort_hilfe', true), ''), '0')::int > 0 then 'tipp' else 'richtig' end;
    v_alt := coalesce(new.wdh_fragen, '{}'::jsonb);
    new.wdh_fragen := jsonb_set(v_alt, array[v_b], coalesce(v_alt->v_b, '{}'::jsonb)
                                 || jsonb_build_object(v_art, coalesce((v_alt->v_b->>v_art)::int, 0) + 1), true);
  exception when others then
    null;   -- ein Fehler im Zähler darf keine Antwort verhindern
  end;
  return new;
end
$function$;

CREATE OR REPLACE FUNCTION schule.karte_wdh_ereignis()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_bestanden boolean; v_sterne int := 0; v_beginn text; v_abgelegt jsonb; v_erg jsonb; v_tag date;
  v_erst boolean := false; v_erl int; v_erl_sterne int; -- WD-6
  v_hilfe boolean := coalesce(nullif(current_setting('schule.antwort_hilfe', true), ''), '0')::int > 0;
  v_nur_selbst boolean := coalesce((select (r.wert #>> '{}')::boolean from schule.regel r where r.schluessel = 'wdh_nur_selbst'), true);
begin
  -- WD-6: neue Landung, Wiederöffnen oder Rücknahme -> Erlass-Vermerk und Sprung-Zähler beginnen neu
  if new.sitzt is distinct from old.sitzt or new.sitzt_am is distinct from old.sitzt_am then new.wdh_erlass := null; new.wdh_sprung := 0; end if;
  -- Rückfall nach dem Ablegen: kommt eine abgelegte Etappe wieder in den Takt (Fehler beim Üben, falsche Mischkarte, Nachtest), dann mit Stufe 2 am nächsten Lerntag
  if old.sitzt and new.sitzt and old.wdh_ab is null and old.faellig_am is null and old.wdh_lerntage is null and new.wdh_ab is not null
     and exists (select 1 from schule.abgelegt g where g.lernender_id = new.lernender_id and g.bezug = 'etappe:' || new.einheit_id || ':' || new.lernziel) then
    new.wdh_stufe := 2; new.wdh_lerntage := 1; new.faellig_am := new.wdh_ab + interval '1 day';
  end if;
  if new.richtig <= old.richtig and new.falsch <= old.falsch then return new; end if;   -- keine Antwort
  -- WD-2: Antwort auf eine Etappe der heutigen Runde → bearbeitet (richtig oder falsch)
  v_tag := schule.heute_tag(new.lernender_id);
  update schule.wdh_runde_etappe set bearbeitet_am = now()
   where lernender_id = new.lernender_id and tag = v_tag and einheit_id = new.einheit_id and lernziel = new.lernziel and bearbeitet_am is null;
  if found then perform schule.wdh_runde_pruefen(new.lernender_id, v_tag); end if;
  if not old.sitzt or not schule.karte_faellig(old) then return new; end if;               -- keine Wiederholung
  -- WD-S 3: Mischkarte ohne gültige Ausgabe – nicht als Wiederholung buchen (Takt bleibt wie vorher)
  if coalesce(current_setting('schule.kein_wdh', true), '') = '1' then
    new.wdh_stufe := old.wdh_stufe; new.faellig_am := old.faellig_am; new.wdh_ab := old.wdh_ab; new.wdh_lerntage := old.wdh_lerntage;
    new.wdh_fehler := old.wdh_fehler; new.sitzt := old.sitzt; new.geoeffnet_am := old.geoeffnet_am;
    return new;
  end if;
  -- WD-6: erste fällige Wiederholung seit der Landung (noch kein Vermerk) – egal ob Check-in, Mischkarte oder Flugtest; Ausgang wird vermerkt
  --       (falsch, mit Tipp oder 2. Versuch = nicht bestanden: kein Erlass). Ein Flugtest-Sprung einer NICHT fälligen Etappe zählt nicht als erste Wiederholung.
  v_erst := old.wdh_erlass is null and old.sitzt_am is not null;
  if v_erst then
    new.wdh_erlass := jsonb_build_object('erlassen', 0, 'bestanden', false, 'art', old.landung_art, 'am', now(),
      'weg', case when coalesce(current_setting('schule.wdh_weg', true), '') = 'test' then 'test'
                  when new.misch_ok_am is distinct from old.misch_ok_am or coalesce(current_setting('schule.misch_ausgang', true), '') like '%:t' then 'misch'
                  else 'checkin' end);
  end if;
  -- WD-S 3/4: richtig mit Tipp oder im zweiten Versuch – kein Fortschritt, kein Fehler, keine Sterne, am nächsten Lerntag wieder
  if new.richtig > old.richtig and v_hilfe and v_nur_selbst then
    new.wdh_stufe := old.wdh_stufe; new.wdh_fehler := old.wdh_fehler; new.sitzt := old.sitzt;
    new.wdh_ab := now(); new.wdh_lerntage := 1; new.faellig_am := now() + interval '1 day';
    perform set_config('schule.wdh_ergebnis', jsonb_build_object('bestanden', false, 'sterne', 0, 'stufe_neu', new.wdh_stufe, 'naechste_in', 1,
                                                                  'einheit_id', new.einheit_id, 'lernziel', new.lernziel, 'mit_hilfe', true)::text, true);
    perform set_config('schule.wdh_karte', new.einheit_id || '/' || new.lernziel, true);  -- WD-S 4: mit Hilfe 0 Sterne (auch keine Übungssterne)
    return new;
  end if;
  v_bestanden := new.richtig > old.richtig and new.sitzt and new.wdh_fehler = 0 and new.wdh_ab is distinct from old.wdh_ab
                 and new.wdh_stufe = least(old.wdh_stufe + 1, 4);
  if v_bestanden then
    v_beginn := coalesce(extract(epoch from coalesce(old.wdh_ab, old.faellig_am))::bigint::text, 'x');
    insert into schule.sterne (lernender_id, menge, grund, bezug)
    values (new.lernender_id, schule.wd_regel('sterne_wdh_richtig', 10), 'wdh', 'wdh:' || new.einheit_id || ':' || new.lernziel || ':' || v_beginn)
    on conflict do nothing returning menge into v_sterne;
    perform set_config('schule.wdh_karte', new.einheit_id || '/' || new.lernziel, true);  -- sterne_aus_versuch: für diesen Versuch keine 'uebung'-Sterne
    -- WD-6 Erlass: erste fällige Wiederholung bestanden nach direkter (wdh_erlass_direkt, 2) bzw. sauberer (wdh_erlass_sauber, 1) EIGENER Landung –
    --   nicht „wieder gelandet“, nicht gesetzt, ohne Landungsart nie. Obergrenze: übersprungene Wiederholungen je Landung (wdh_sprung) höchstens wdh_spruenge_max;
    --   die Stufe springt, Abstand nach dem Takt der neuen Stufe ab heute. Erlassene Wiederholungen: Sterne gutschreiben, wenn wdh_erlass_sterne = 1.
    if v_erst then
      new.wdh_erlass := new.wdh_erlass || jsonb_build_object('bestanden', true);
      v_erl := case when old.gesetzt_am is null and old.wdh_gesetzt_am is null and not coalesce((old.landung->>'wieder_gelandet')::boolean, false)
                         and (old.landung->>'am')::timestamptz is not distinct from old.sitzt_am
                    then case old.landung_art when 'direkt' then schule.wd_regel('wdh_erlass_direkt', 2) when 'sauber' then schule.wd_regel('wdh_erlass_sauber', 1) end end;
      v_erl := least(greatest(coalesce(v_erl, 0), 0), greatest(schule.wd_regel('wdh_spruenge_max', 2) - coalesce(old.wdh_sprung, 0), 0), 4 - new.wdh_stufe);
      if v_erl > 0 then
        new.wdh_stufe := new.wdh_stufe + v_erl; new.wdh_lerntage := (array[1, 3, 7, 14, 30])[new.wdh_stufe + 1];
        new.faellig_am := new.wdh_ab + new.wdh_lerntage * interval '1 day'; new.wdh_sprung := coalesce(old.wdh_sprung, 0) + v_erl;
        new.wdh_erlass := new.wdh_erlass || jsonb_build_object('erlassen', v_erl);
        if schule.wd_regel('wdh_erlass_sterne', 1) = 1 then
          insert into schule.sterne (lernender_id, menge, grund, bezug)
          values (new.lernender_id, schule.wd_regel('sterne_wdh_richtig', 10) * v_erl, 'wdh', 'wdh_erlass:' || new.einheit_id || ':' || new.lernziel || ':' || v_beginn)
          on conflict do nothing returning menge into v_erl_sterne;
          v_sterne := coalesce(v_sterne, 0) + coalesce(v_erl_sterne, 0);
          new.wdh_erlass := new.wdh_erlass || jsonb_build_object('sterne', coalesce(v_erl_sterne, 0));
        end if;
      else v_erl := null; end if;
    end if;
    if old.wdh_stufe >= 4 then                                                             -- fünfte Wiederholung (30 Lerntage) bestanden: abgelegt
      new.faellig_am := null; new.wdh_ab := null; new.wdh_lerntage := null;
      v_abgelegt := schule.wdh_ablegen(new.lernender_id, new.einheit_id, new.lernziel);
    end if;
  end if;
  v_erg := jsonb_strip_nulls(jsonb_build_object('bestanden', v_bestanden, 'sterne', coalesce(v_sterne, 0), 'stufe_neu', new.wdh_stufe,
             'naechste_in', case when new.sitzt then new.wdh_lerntage end, 'einheit_id', new.einheit_id, 'lernziel', new.lernziel, 'abgelegt', v_abgelegt, 'erlassen', v_erl));
  perform set_config('schule.wdh_ergebnis', v_erg::text, true);
  return new;
end $function$;

CREATE OR REPLACE FUNCTION schule.zusatz_eingeplant(p_l bigint, p_thema bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select schule.kind_gruppe(p_l) = any(t.zusatz) from schule.thema t where t.id = p_thema), false)
     and exists (select 1 from schule.route r join schule.block_thema bt on bt.block_id = r.block_id and bt.thema_id = p_thema
                  where r.lernender_id = p_l and r.art = 'normal' and r.status <> 'entfernt'
                    and (schule.ist_plan(r) or r.status = 'fertig')
                    and not (p_thema = any(coalesce(r.ausgelassen, '{}'))));
$function$;

CREATE OR REPLACE FUNCTION schule.zusatz_geschafft_buchen(p_l bigint, p_thema bigint)
 RETURNS boolean
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_e bigint := schule.thema_einheit(p_thema); v_b bigint; v_s int := schule.sterne_regel('sterne_ort_geschafft'); v_neu boolean := false;
begin
  if v_e is null or not schule.zusatz_eingeplant(p_l, p_thema) then return false; end if;
  select r.block_id into v_b from schule.route r join schule.block_thema bt on bt.block_id = r.block_id and bt.thema_id = p_thema
   where r.lernender_id = p_l and r.art = 'normal' and r.status <> 'entfernt' order by r.id limit 1;
  if not exists (select 1 from schule.zusatz_geschafft z where z.lernender_id = p_l and z.thema_id = p_thema) then
    if not schule.zusatz_gelandet(p_l, v_e) then return false; end if;
    insert into schule.zusatz_geschafft (lernender_id, thema_id, einheit_id, block_id, sterne) values (p_l, p_thema, v_e, v_b, v_s)
      on conflict (lernender_id, thema_id) do nothing;
    v_neu := found;
    if v_neu then
      insert into schule.flug_erstabschluss (lernender_id, einheit_id, sitzung_id, am) values (p_l, v_e, null, now())
        on conflict (lernender_id, einheit_id) do nothing;                                       -- Stempel, genau einmal
      insert into schule.sterne (lernender_id, menge, grund, bezug) values (p_l, v_s, 'ort', 'block:' || v_b)
        on conflict do nothing;                                                                   -- 100 Sterne, genau einmal
    end if;
  end if;
  -- Ort „fertig“, wenn alle seine Flüge erledigt sind (Sterne sind schon gebucht; route_sterne bucht nichts doppelt); geaendert_von bleibt
  update schule.route r set status = 'fertig', geaendert_am = now(), revision = r.revision + 1
   where r.lernender_id = p_l and r.block_id = v_b and r.art = 'normal' and r.status not in ('fertig', 'entfernt')
     and coalesce((schule.ort_stand(p_l, v_b)->>'abgeschlossen')::boolean, false);
  return v_neu;
end $function$;

CREATE OR REPLACE FUNCTION schule.zusatz_landung_ausloesen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_t bigint;
begin
  if new.sitzt and (tg_op = 'INSERT' or old.sitzt is distinct from true or old.gesetzt_am is distinct from new.gesetzt_am) then
    select e.thema_id into v_t from schule.einheit e where e.id = new.einheit_id;
    if schule.zusatz_eingeplant(new.lernender_id, v_t) then perform schule.zusatz_geschafft_buchen(new.lernender_id, v_t); end if;
  end if;
  return null;
end $function$;

-- Trigger wie live (pg_get_triggerdef der echten Datenbank)
CREATE TRIGGER karte_np_takt BEFORE UPDATE ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.karte_np_takt();
CREATE TRIGGER karte_wdh_ereignis BEFORE UPDATE ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.karte_wdh_ereignis();
CREATE TRIGGER karte_wdh_zaehler BEFORE UPDATE ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.karte_wdh_zaehler();
CREATE TRIGGER karte_zusatz_abschluss AFTER INSERT OR UPDATE OF sitzt, gesetzt_am ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.zusatz_landung_ausloesen();
CREATE TRIGGER versuch_karte AFTER INSERT ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.versuch_karte();

