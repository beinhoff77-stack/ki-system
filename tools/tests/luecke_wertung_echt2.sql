-- ECHTE Funktionstexte der Ausloeser-Kette (pg_get_functiondef, Stand 17.12.2026 aus der Datenbank, nur gelesen), Teil 2 der Fixture fuer tools/tests/luecke_wertung_test.py.
-- Der Test prueft jeden Text gegen seinen md5 aus der Datenbank (Tabelle MD5_2 im Test). Abweichung = Test bricht ab.
-- @@ schule.cockpit_versuch_erstwert()
CREATE OR REPLACE FUNCTION schule.cockpit_versuch_erstwert()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
-- COCKPIT-S2 (Gegenprüfungen 1372, 1374, 1378), Trigger AFTER INSERT auf schule.versuch, für JEDE neue Antwort (1378): hält den Erstwert der
-- tatsächlich eingetragenen Antwort fest (richtig, Tipp, Anlauf, leer) mit der EREIGNISZEIT clock_timestamp() – nicht new.am (= Beginn der Transaktion).
-- Feuert nur beim echten INSERT (ein UPSERT, der eine vorhandene Zeile ändert, feuert ihn nicht). Nimmt KEINE Sperre: Antwortwege bekommen durch S2 keine
-- neue Sperrfolge. Die Ereigniszeit entsteht, während die Antwort die Tabellensperre ROW EXCLUSIVE auf schule.versuch hält; „Besprochen“/„Zurücknehmen“
-- nehmen ihre Zeit unter SHARE auf schule.versuch – so sind beide eindeutig geordnet. Leer = Server-Zeile für eine unbeantwortete Testaufgabe
-- (client_id 'srv:leer…' oder Testantwort ohne antwort). Zeilen OHNE Erstwert sind vor dem Einspielen entstanden und zählen nie (1378).
begin
  insert into schule.cockpit_np_erstwert (versuch_id, lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, zeile_am, testsitzung_id, leer)
  values (new.id, new.lernender_id, new.aufgabe_id, new.richtig, new.hilfe, new.anlauf, clock_timestamp(), new.am, new.testsitzung_id,
          coalesce(new.client_id, '') like 'srv:leer%' or (new.testsitzung_id is not null and new.antwort is null))
  on conflict (versuch_id) do nothing;
  return null;
end $function$

-- @@ schule.expedition_angebot_ausloesen()
CREATE OR REPLACE FUNCTION schule.expedition_angebot_ausloesen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  if new.sitzt and (tg_op = 'INSERT' or old.sitzt is distinct from true) then
    perform schule.expedition_angebot_pruefen(new.lernender_id, (select e.thema_id from schule.einheit e where e.id = new.einheit_id));
  end if;
  return null;
end $function$

-- @@ schule.expedition_angebot_pruefen(bigint,bigint)
CREATE OR REPLACE FUNCTION schule.expedition_angebot_pruefen(p_l bigint, p_thema bigint DEFAULT NULL::bigint)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  -- STAFFEL: höchstens eine Freigabe je N Lerntage
  return schule.expedition_staffel_nachziehen(p_l);
end $function$

-- @@ schule.expedition_lerntag_ausloesen()
CREATE OR REPLACE FUNCTION schule.expedition_lerntag_ausloesen()
 RETURNS trigger
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
begin
  -- STAFFEL: zweiter Anstoß beim ersten Versuch eines Lerntags
  if new.fach = 'Mathematik' then perform schule.expedition_staffel_nachziehen(new.lernender_id); end if;
  return null;
end $function$

-- @@ schule.sterne_aufruf_zaehlen()
CREATE OR REPLACE FUNCTION schule.sterne_aufruf_zaehlen()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v text := current_setting('schule.aufruf_sterne', true);
begin
  if coalesce(v, '') <> '' then perform set_config('schule.aufruf_sterne', (v::bigint + new.menge)::text, true); end if;
  return new;
end $function$

-- @@ schule.versuch_buchen(schule.versuch)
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
end $function$

-- @@ schule.versuch_buchen_np0(schule.versuch)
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
end $function$

-- @@ schule.versuch_dauer_merken()
CREATE OR REPLACE FUNCTION schule.versuch_dauer_merken()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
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

-- @@ schule.versuch_fehlbild()
CREATE OR REPLACE FUNCTION schule.versuch_fehlbild()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare a schule.aufgabe; f schule.aufgabe_fehlbild;
begin
  if new.richtig is distinct from false or new.fehlbild_nr is not null then return new; end if;
  begin
    select * into a from schule.aufgabe where id = new.aufgabe_id;
    select * into f from schule.aufgabe_fehlbild x where x.aufgabe_id = a.id and x.nr = schule.fehlbild_finden(a, new.antwort);
    if f.nr is not null then new.fehlbild_nr := f.nr; new.fehlbild := f.fehlbild; end if;
  exception when others then null;   -- nie den Versuch abweisen
  end;
  return new;
end $function$

-- @@ schule.versuch_hilfe_merken()
CREATE OR REPLACE FUNCTION schule.versuch_hilfe_merken()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
begin
  perform set_config('schule.antwort_hilfe', coalesce(new.hilfe, 0)::text, true);
  return new;
end $function$

-- @@ schule.versuch_karte()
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
end $function$

-- @@ schule.versuch_misch_verfall()
CREATE OR REPLACE FUNCTION schule.versuch_misch_verfall()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
begin
  if not coalesce(new.misch, false)
     and exists (select 1 from schule.misch_ausgabe m where m.lernender_id = new.lernender_id and m.aufgabe_id = new.aufgabe_id
                   and m.eingeloest_am is null and m.verfallen_am is null) then
    -- FP-S 4: Sperrfolge wie im Mischpfad – erst die Etappe, dann die Ausgabe
    perform 1 from schule.karte_stand k join schule.aufgabe a on a.id = new.aufgabe_id
     where k.lernender_id = new.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe for update of k;
    update schule.misch_ausgabe set verfallen_am = now()
     where lernender_id = new.lernender_id and aufgabe_id = new.aufgabe_id and eingeloest_am is null and verfallen_am is null;
  end if;
  return new;
end $function$

-- @@ schule.versuch_wertung(schule.versuch)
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
$function$

-- @@ schule.aufgabe_anwenden(schule.aufgabe)
CREATE OR REPLACE FUNCTION schule.aufgabe_anwenden(a schule.aufgabe)
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select coalesce(a.typ in ('einkleidung', 'transfer', 'pruefung'), false);
$function$

-- @@ schule.aufgabe_schwer_zaehlt(schule.aufgabe)
CREATE OR REPLACE FUNCTION schule.aufgabe_schwer_zaehlt(a schule.aufgabe)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- STUFE3-REGEL: zählt die (schon als Stufe 3 mit schwerem Typ erkannte) Aufgabe als „schwere Aufgabe“ für die Landung?
  -- Nein nur, wenn der Schalter an ist, die Aufgabe in schule.aufgabe_nicht_schwer steht UND ihre Etappe noch eine andere echte schwere Aufgabe hat
  -- (Übung, freigegeben, zählend, Stufe 3 mit schwerem Typ, nicht gelistet). Schutzregel: ohne verbleibende schwere Aufgabe zählt jede.
  select schule.wd_regel('stufe3_nicht_schwer_an', 0) <> 1
      or not exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = a.id)
      or not exists (select 1 from schule.aufgabe b
                      where b.einheit_id = a.einheit_id and b.variante_gruppe = a.variante_gruppe and b.pool = 'uebung' and b.freigegeben
                        and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                        and not exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = b.id));
$function$

-- @@ schule.aufgabe_zaehlt(schule.aufgabe)
CREATE OR REPLACE FUNCTION schule.aufgabe_zaehlt(a schule.aufgabe)
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select a.zaehlt is distinct from 'nein';
$function$

-- @@ schule.expedition_buchen(bigint,bigint,boolean,smallint,smallint,timestamp with time zone)
CREATE OR REPLACE FUNCTION schule.expedition_buchen(p_l bigint, p_aufgabe bigint, p_richtig boolean, p_hilfe smallint, p_anlauf smallint, p_zeit timestamp with time zone)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare a schule.aufgabe; v_e bigint;
begin
  select * into a from schule.aufgabe where id = p_aufgabe;
  if a.id is null or a.pool <> 'expedition' then return; end if;
  v_e := schule.expedition_etappe(p_l, a); -- H11
  if p_richtig then
    if coalesce(p_hilfe, 0) = 0 and coalesce(p_anlauf, 1) = 1 and schule.aufgabe_zaehlt(a) then
      update schule.karte_stand set angewandt_am = p_zeit where lernender_id = p_l and einheit_id = v_e and lernziel = a.variante_gruppe;
    end if;
  else
    perform schule.karte_faellig_machen(p_l, v_e, a.variante_gruppe, p_zeit) where schule.aufgabe_zaehlt(a); -- H8: nur fällig, nie wieder öffnen
  end if;
  if not exists (select 1 from schule.aufgabe t where t.expedition_id = a.expedition_id and t.freigegeben and not schule.expedition_teil_erledigt(p_l, t.id)) then
    insert into schule.sterne(lernender_id, menge, grund, bezug)
    values (p_l, case when schule.expedition_fehlerfrei(p_l, a.expedition_id) then schule.wd_regel('sterne_expedition_fehlerfrei', 200)   -- EX-S
                      else schule.wd_regel('sterne_expedition_geschafft', 150) end, 'expedition', 'expedition:' || a.expedition_id)
    on conflict do nothing;   -- genau einmal je Kind und Expedition (unique lernender_id, grund, bezug)
  end if;
end $function$

-- @@ schule.expedition_etappe(bigint,schule.aufgabe)
CREATE OR REPLACE FUNCTION schule.expedition_etappe(p_l bigint, a schule.aufgabe)
 RETURNS bigint
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select k.einheit_id from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.thema t on t.id = e.thema_id
                    where k.lernender_id = p_l and coalesce(t.teil_stamm, t.id) = schule.thema_familie(a.thema_id) and k.lernziel = a.variante_gruppe   -- RD-S 2: Familie
                    order by k.sitzt desc, k.sitzt_am desc nulls last, e.version desc limit 1), a.einheit_id);
$function$

-- @@ schule.expedition_fehlerfrei(bigint,bigint)
CREATE OR REPLACE FUNCTION schule.expedition_fehlerfrei(p_l bigint, p_x bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select count(*) > 0 and bool_and(coalesce(
           (select v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1
              from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id and v.testsitzung_id is null order by v.am, v.id limit 1), false))
    from schule.aufgabe a where a.expedition_id = p_x and a.freigegeben;
$function$

-- @@ schule.expedition_staffel_nachziehen(bigint)
CREATE OR REPLACE FUNCTION schule.expedition_staffel_nachziehen(p_l bigint)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_abst int; v_letzte timestamptz; v_n int := 0; v_ms numeric;
begin
  -- STAFFEL: höchstens EINE Wartende frei je N Lerntage (0: alle); billig wenn nicht fällig; nie wartend; Fehler/Zeitgrenze = Warnung, Antwort bleibt
  if p_l is null then return 0; end if;
  begin
    v_abst := schule.wd_regel('expedition_abstand_lerntage', 15);
    select max(a.angeboten_am) into v_letzte from schule.expedition_angebot a where a.lernender_id = p_l;
    if v_abst > 0 and v_letzte is not null and schule.lerntage_seit(p_l, v_letzte) < v_abst then return 0; end if;
    if not pg_try_advisory_xact_lock(hashtext('schule.expedition_staffel'), (p_l % 2000000000)::int) then return 0; end if;
    select max(a.angeboten_am) into v_letzte from schule.expedition_angebot a where a.lernender_id = p_l;   -- nach der Sperre neu lesen
    if v_abst > 0 and v_letzte is not null and schule.lerntage_seit(p_l, v_letzte) < v_abst then return 0; end if;
    insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am)
    select p_l, w.id, now()
      from schule.expedition_wartend(p_l) w order by w.bereit, w.id limit case when v_abst > 0 then 1 else 2147483647 end
    on conflict (lernender_id, expedition_id) do nothing;
    get diagnostics v_n = row_count;
  exception
    when query_canceled then   -- 57014: Zeitgrenze ODER Nutzerabbruch (gleicher Code): Zeitgrenze = so lange gelaufen wie erlaubt
      v_ms := extract(epoch from nullif(current_setting('statement_timeout'), '0')::interval) * 1000;
      if v_ms is null or extract(epoch from clock_timestamp() - statement_timestamp()) * 1000 < v_ms * 0.9 then raise; end if;
      raise warning 'expedition_staffel: Zeitgrenze erreicht, der nächste Anstoß holt es nach'; return 0;
    when others then raise warning 'expedition_staffel: % %', sqlstate, sqlerrm; return 0;   -- auch 55P03 (Sperr-Zeitgrenze)
  end;
  return v_n;
end $function$

-- @@ schule.expedition_wartend(bigint)
CREATE OR REPLACE FUNCTION schule.expedition_wartend(p_l bigint)
 RETURNS TABLE(id bigint, schluessel text, bereit timestamp with time zone)
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- STAFFEL: wartend = bereit, nicht begonnen/geschafft, ohne Angebotszeile; bereit = späteste Landung
  select x.id, x.schluessel, coalesce((select max(k.sitzt_am) from jsonb_array_elements(x.voraussetzungen) v
                     join schule.thema t on coalesce(t.teil_stamm, t.id) = schule.thema_familie((v->>'thema_id')::bigint)
                     join schule.einheit e on e.thema_id = t.id
                     join schule.karte_stand k on k.einheit_id = e.id and k.lernender_id = p_l and k.lernziel = v->>'lernziel' and k.sitzt), 'infinity'::timestamptz) bereit
    from schule.expedition x
   where schule.expedition_sichtbar(p_l, x) and schule.expedition_voraussetzungen_ok(p_l, x)
     and not exists (select 1 from schule.expedition_angebot a where a.lernender_id = p_l and a.expedition_id = x.id)
     and coalesce(schule.expedition_zustand(p_l, x), 'angeboten') = 'angeboten';
$function$

-- @@ schule.karte_buchen(bigint,bigint,boolean,smallint,timestamp with time zone)
CREATE OR REPLACE FUNCTION schule.karte_buchen(p_l bigint, p_aufgabe bigint, p_richtig boolean, p_hilfe smallint, p_zeit timestamp with time zone)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare a schule.aufgabe; k schule.karte_stand; v_ziel int; v_eigen boolean; v_neu boolean; v_landet boolean := false; v_war_gelandet boolean;
  v_abst interval[] := array[interval '1 day', interval '3 days', interval '7 days', interval '14 days', interval '30 days'];
  v_tage smallint[] := array[1, 3, 7, 14, 30];
begin
  select * into a from schule.aufgabe where id = p_aufgabe;
  if a.id is null or a.pool <> 'uebung' or not schule.aufgabe_zaehlt(a) then return; end if; -- Knobel (bonus), Expedition, Test, Sicherung zählen nicht
  insert into schule.karte_stand(lernender_id, einheit_id, lernziel) values (p_l, a.einheit_id, a.variante_gruppe) on conflict do nothing;
  select * into k from schule.karte_stand where lernender_id = p_l and einheit_id = a.einheit_id and lernziel = a.variante_gruppe for update;
  v_ziel := schule.karte_ziel(a.einheit_id, a.variante_gruppe);
  v_eigen := p_richtig and coalesce(p_hilfe, 0) = 0;
  if p_richtig then k.richtig := k.richtig + 1; else k.falsch := k.falsch + 1; end if;
  v_war_gelandet := k.sitzt;
  if not k.sitzt or k.gesetzt_am is not null then -- LB-3 Nachbesserung: in gesetzten Etappen zählen eigene Lösungen, Typen, schwere und Folge weiter (für die Rücknahme)
    if v_eigen then
      v_neu := not (k.gezaehlt ? a.id::text); -- H3: jede Aufgabe zählt je Etappe einmal als Nachweis
      k.folge := k.folge + 1; k.fehler_folge := 0; k.stufe_senkung := greatest(k.stufe_senkung - 1, 0);
      if v_neu then
        k.eigene_loesungen := k.eigene_loesungen + 1; k.gezaehlt := k.gezaehlt || jsonb_build_object(a.id::text, p_zeit);
        if a.typ is not null and not (a.typ = any(k.typen)) then k.typen := k.typen || a.typ; end if;
        if a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')) and schule.aufgabe_schwer_zaehlt(a) then k.schwer_ok := true; end if; -- STUFE3-REGEL
      end if;
    elsif not p_richtig then
      k.folge := 0; k.fehler_folge := k.fehler_folge + 1;
      if k.fehler_folge % 2 = 0 then k.stufe_senkung := least(k.stufe_senkung + 1, 2); end if;
    end if; -- Tipp oder 2. Versuch richtig: zählt nicht, folge bleibt
    k.serie := least(k.eigene_loesungen, v_ziel);
    if not v_war_gelandet and v_eigen and k.sitzt_am is not null
       and k.folge >= schule.nachbessern_folge_noetig(k.einheit_id, k.lernziel) then -- NB-S2: früher gelandet, wieder offen (Nachbessern): sitzt wieder
      v_landet := true; -- nach eigenen richtigen Lösungen in Folge seit dem Wiederöffnen (dieselbe Zahl wie schule.nachbessern.folge_noetig)
    elsif not v_war_gelandet and schule.karte_landet(k) then -- gemeinsame Landeregel
      v_landet := true;
    end if;
    if v_landet then -- NB-S2: Landung nach der gemeinsamen Landeregel oder nach dem Nachbessern
      k.sitzt := true; k.sitzt_am := p_zeit; k.wdh_stufe := 0; k.faellig_am := p_zeit + v_abst[1]; k.wdh_fehler := 0;
      k.wdh_ab := p_zeit; k.wdh_lerntage := v_tage[1];
      v_landet := true; -- AB-S
    end if;
  end if;
  if v_war_gelandet then -- Wiederholung (gelandete und gesetzte Etappen)
    if not p_richtig then
      if k.wdh_fehler + 1 >= schule.wd_regel('wdh_fehler_bis_offen', 2) then -- WDH2: so viele Fehler in Folge (Standard 2) in der Wiederholung: wieder offen (H1: überall), Belege bleiben, es fehlen 3 in Folge
        k.sitzt := false; k.geoeffnet_am := p_zeit; k.folge := 0; k.fehler_folge := 0; k.wdh_stufe := 0; k.faellig_am := null; k.wdh_fehler := 0; k.wdh_ab := null; k.wdh_lerntage := null;
      else
        k.wdh_fehler := k.wdh_fehler + 1; if schule.wd_regel('wdh_rueckfall', 0) = 1 then k.wdh_stufe := greatest(k.wdh_stufe - 1, 0); end if; k.faellig_am := p_zeit + interval '1 day'; -- WDH-R2
        k.wdh_ab := p_zeit; k.wdh_lerntage := 1;
      end if;
    else
      k.wdh_fehler := 0;
      if schule.karte_faellig(k) then
        k.wdh_stufe := least(k.wdh_stufe + 1, 4); k.faellig_am := p_zeit + v_abst[k.wdh_stufe + 1];
        k.wdh_ab := p_zeit; k.wdh_lerntage := v_tage[k.wdh_stufe + 1];
      end if;
    end if;
  end if;
  update schule.karte_stand set serie = k.serie, richtig = k.richtig, falsch = k.falsch, sitzt = k.sitzt, sitzt_am = k.sitzt_am, schwer_ok = k.schwer_ok,
    wdh_stufe = k.wdh_stufe, faellig_am = k.faellig_am, wdh_fehler = k.wdh_fehler, wdh_ab = k.wdh_ab, wdh_lerntage = k.wdh_lerntage, zuletzt = p_zeit,
    eigene_loesungen = k.eigene_loesungen, typen = k.typen, folge = k.folge, fehler_folge = k.fehler_folge, stufe_senkung = k.stufe_senkung,
    gezaehlt = k.gezaehlt, geoeffnet_am = k.geoeffnet_am
   where lernender_id = p_l and einheit_id = a.einheit_id and lernziel = a.variante_gruppe;
  if v_landet then perform schule.landung_speichern(p_l, a.einheit_id, a.variante_gruppe); end if; -- AB-S
end $function$

-- @@ schule.karte_faellig(schule.karte_stand)
CREATE OR REPLACE FUNCTION schule.karte_faellig(k schule.karte_stand)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(k.sitzt, false) and case
    when k.wdh_lerntage is null or k.wdh_ab is null then coalesce(k.faellig_am <= now(), false)
    else (select (select count(*) from schule.lerntag t where t.lernender_id = k.lernender_id and t.fach = 'Mathematik'
                    and (t.datum::timestamp at time zone t.zeitzone) > k.wdh_ab and t.datum < (now() at time zone z.tz)::date)
                 + case when (now() at time zone z.tz)::date > (k.wdh_ab at time zone z.tz)::date then 1 else 0 end >= k.wdh_lerntage
            from (select coalesce((select l.zeitzone from schule.lernender l where l.id = k.lernender_id), 'UTC') as tz) z)
  end
$function$

-- @@ schule.karte_faellig_machen(bigint,bigint,text,timestamp with time zone)
CREATE OR REPLACE FUNCTION schule.karte_faellig_machen(p_l bigint, p_einheit bigint, p_lz text, p_zeit timestamp with time zone)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare k schule.karte_stand;
begin
  select * into k from schule.karte_stand where lernender_id = p_l and einheit_id = p_einheit and lernziel = p_lz for update;
  if k.lernender_id is null or not k.sitzt then return; end if;
  if schule.karte_faellig(k) then return; end if; -- schon fällig: früheren Termin behalten
  update schule.karte_stand set wdh_ab = p_zeit, wdh_lerntage = 1, faellig_am = p_zeit + interval '1 day', zuletzt = p_zeit
   where lernender_id = p_l and einheit_id = p_einheit and lernziel = p_lz;
end $function$

-- @@ schule.karte_landet(schule.karte_stand)
CREATE OR REPLACE FUNCTION schule.karte_landet(k schule.karte_stand)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(k.eigene_loesungen, 0) >= schule.karte_ziel(k.einheit_id, k.lernziel)
     and coalesce(array_length(k.typen, 1), 0) >= schule.karte_typen_noetig(k.einheit_id, k.lernziel)
     and (coalesce(k.schwer_ok, false) or not schule.karte_schwer_noetig(k.einheit_id, k.lernziel))
     and coalesce(k.folge, 0) >= least(3, schule.karte_ziel(k.einheit_id, k.lernziel))
     and (schule.karte_anwenden_ok(k) or not schule.karte_anwenden_pflicht(k, k.einheit_id, k.lernziel))
     and case when schule.karte_verstehen_pflicht(k, k.lernender_id, k.einheit_id, k.lernziel) then schule.karte_verstehen_ok(k) else true end /* VTEST-S: ok erst nach der Pflicht */; -- FT-S Regel 6
$function$

-- @@ schule.karte_np_takt()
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
end $function$

-- @@ schule.misch_buchen(bigint,bigint,boolean,smallint,timestamp with time zone)
CREATE OR REPLACE FUNCTION schule.misch_buchen(p_l bigint, p_aufgabe bigint, p_richtig boolean, p_hilfe smallint, p_zeit timestamp with time zone)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare a schule.aufgabe; v_mid bigint; v_kw text;
begin
  select * into a from schule.aufgabe where id = p_aufgabe;
  if a.id is null or a.pool <> 'uebung' or not schule.aufgabe_zaehlt(a) then return; end if;
  -- FP-S 4: Sperrfolge erst Etappe, dann Ausgabe (auch wenn offene_entscheiden einen früheren Mischkarten-Versuch bucht)
  perform 1 from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe for update;
  -- I-3/H10: einlösen; nur wenn das eine offene Ausgabe trifft, gibt es eine Mischkarten-Buchung – sonst normale Buchung als Übung
  update schule.misch_ausgabe set eingeloest_am = p_zeit
   where id = (select m.id from schule.misch_ausgabe m where m.lernender_id = p_l and m.aufgabe_id = p_aufgabe and m.eingeloest_am is null and m.verfallen_am is null
                order by m.ausgegeben_am limit 1 for update skip locked) and eingeloest_am is null
  returning id into v_mid;
  if v_mid is null or not exists (select 1 from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe and k.sitzt) then
    -- FP-S 3: Rückfall – tatsächlich keine Mischkarte: melden, normal buchen, aber nicht als Wiederholung werten
    perform set_config('schule.misch_ausgang', p_aufgabe || ':f', true);
    v_kw := current_setting('schule.kein_wdh', true);
    perform set_config('schule.kein_wdh', '1', true);
    perform schule.karte_buchen(p_l, p_aufgabe, p_richtig, p_hilfe, p_zeit);
    perform set_config('schule.kein_wdh', coalesce(v_kw, ''), true);
    return;
  end if;
  perform set_config('schule.misch_ausgang', p_aufgabe || ':t', true); -- FP-S 3: eingelöst und als Mischkarte gebucht
  if p_richtig then
    if coalesce(p_hilfe, 0) = 0 then
      update schule.karte_stand k set misch_ok_am = p_zeit, richtig = k.richtig + 1, zuletzt = p_zeit,
             -- WD-3: aus einer fälligen Etappe zählt sie als bestandene Wiederholung (rückt im Takt weiter)
             wdh_fehler = case when schule.karte_faellig(k) then 0 else k.wdh_fehler end,
             wdh_stufe = case when schule.karte_faellig(k) then least(k.wdh_stufe + 1, 4) else k.wdh_stufe end,
             faellig_am = case when schule.karte_faellig(k) then p_zeit + (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1] * interval '1 day' else k.faellig_am end,
             wdh_ab = case when schule.karte_faellig(k) then p_zeit else k.wdh_ab end,
             wdh_lerntage = case when schule.karte_faellig(k) then (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1] else k.wdh_lerntage end
       where k.lernender_id = p_l and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe;
    else -- WD-S 3: Tipp oder 2. Versuch: kein Beleg, kein Fortschritt; zählt als Antwort (aus fälliger Etappe: am nächsten Lerntag wieder)
      update schule.karte_stand set richtig = richtig + 1, zuletzt = p_zeit
       where lernender_id = p_l and einheit_id = a.einheit_id and lernziel = a.variante_gruppe;
    end if;
  else
    update schule.karte_stand set falsch = falsch + 1 where lernender_id = p_l and einheit_id = a.einheit_id and lernziel = a.variante_gruppe;
    perform schule.karte_faellig_machen(p_l, a.einheit_id, a.variante_gruppe, p_zeit); -- H8: nur fällig, nie wieder öffnen
  end if;
end $function$

-- @@ schule.offene_entscheiden(bigint,bigint)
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
end $function$

-- @@ schule.karte_anwenden_ok(schule.karte_stand)
CREATE OR REPLACE FUNCTION schule.karte_anwenden_ok(k schule.karte_stand)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from jsonb_object_keys(coalesce(k.gezaehlt, '{}'::jsonb)) x join schule.aufgabe a on a.id = x::bigint
                  where schule.aufgabe_anwenden(a) and schule.aufgabe_zaehlt(a));
$function$

-- @@ schule.karte_anwenden_pflicht(schule.karte_stand,bigint,text)
CREATE OR REPLACE FUNCTION schule.karte_anwenden_pflicht(k schule.karte_stand, p_einheit bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select schule.wd_regel('anwenden_pflicht', 0) = 1
     and k.sitzt_am is null and not coalesce(k.sitzt, false) and schule.karte_anwenden_noetig(p_einheit, p_lz);
$function$

-- @@ schule.karte_schwer_noetig(bigint,text)
CREATE OR REPLACE FUNCTION schule.karte_schwer_noetig(p_einheit bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.aufgabe a
   where schule.aufgabe_zaehlt(a) and a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben and a.stufe = 3);
$function$

-- @@ schule.karte_typen_noetig(bigint,text)
CREATE OR REPLACE FUNCTION schule.karte_typen_noetig(p_einheit bigint, p_lz text)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select least(2, count(distinct a.typ))::int from schule.aufgabe a
   where schule.aufgabe_zaehlt(a) and a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben and a.typ is not null;
$function$

-- @@ schule.karte_verstehen_noetig(bigint,text)
CREATE OR REPLACE FUNCTION schule.karte_verstehen_noetig(p_einheit bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.aufgabe a
   where a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben and schule.aufgabe_zaehlt(a) and schule.aufgabe_verstehen(a));
$function$

-- @@ schule.karte_verstehen_ok(schule.karte_stand)
CREATE OR REPLACE FUNCTION schule.karte_verstehen_ok(k schule.karte_stand)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from jsonb_object_keys(coalesce(k.gezaehlt, '{}'::jsonb)) x join schule.aufgabe a on a.id = x::bigint
                  where schule.aufgabe_verstehen(a) and schule.aufgabe_zaehlt(a));
$function$

-- @@ schule.karte_verstehen_pflicht(schule.karte_stand,bigint,bigint,text)
CREATE OR REPLACE FUNCTION schule.karte_verstehen_pflicht(k schule.karte_stand, p_l bigint, p_einheit bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when not schule.verstehen_an(p_l, 'verstehen_landung_an') then false
              when k.sitzt_am is not null or coalesce(k.sitzt, false) then false
              else schule.karte_verstehen_noetig(p_einheit, p_lz) end;
$function$

-- @@ schule.karte_wdh_ereignis()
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
end $function$

-- @@ schule.karte_wdh_zaehler()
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
$function$

-- @@ schule.karte_ziel(bigint,text)
CREATE OR REPLACE FUNCTION schule.karte_ziel(p_einheit bigint, p_lz text)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select least(6, greatest(2, count(*)))::int from schule.aufgabe a
   where schule.aufgabe_zaehlt(a) and a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben;
$function$

-- @@ schule.landung_bonus(bigint,bigint,text,jsonb)
CREATE OR REPLACE FUNCTION schule.landung_bonus(p_l bigint, p_e bigint, p_lz text, p_landung jsonb DEFAULT NULL::jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare k schule.karte_stand; v_fehler int; v_stufe text; v_bonus int; v_menge int;
begin
  select * into k from schule.karte_stand where lernender_id = p_l and einheit_id = p_e and lernziel = p_lz;
  if k.lernender_id is null or not k.sitzt or k.gesetzt_am is not null then return null; end if;    -- nur echte Landungen
  v_fehler := coalesce((coalesce(p_landung, k.landung, schule.landung_zaehlen(p_l, p_e, p_lz))->>'fehler_endgueltig')::int, 0);
  v_stufe := case when v_fehler = 0 then 'ohne' when v_fehler <= schule.wd_regel('landung_wenig_fehler_max', 2) then 'wenig' else 'sonst' end;
  v_bonus := case v_stufe when 'ohne' then schule.wd_regel('sterne_landung_ohne_fehler', 80) when 'wenig' then schule.wd_regel('sterne_landung_wenig_fehler', 40)
                          else schule.wd_regel('sterne_landung_sonst', 10) end;
  insert into schule.sterne (lernender_id, menge, grund, bezug) values (p_l, v_bonus, 'landung', 'landung:' || p_e || ':' || p_lz)
  on conflict do nothing returning menge into v_menge;
  if v_menge is null then return null; end if;
  return jsonb_build_object('bonus', v_menge, 'fehler', v_fehler, 'stufe', v_stufe);
end $function$

-- @@ schule.landung_speichern(bigint,bigint,text)
CREATE OR REPLACE FUNCTION schule.landung_speichern(p_l bigint, p_e bigint, p_lz text)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v jsonb := schule.landung_zaehlen(p_l, p_e, p_lz);
begin
  if v is null then return; end if;
  update schule.karte_stand set landung_art = v->>'landung_art', landung = v
   where lernender_id = p_l and einheit_id = p_e and lernziel = p_lz;
  perform set_config('schule.landung_ergebnis', coalesce(schule.landung_bonus(p_l, p_e, p_lz, v)::text, ''), true); -- FP: Landungs-Bonus
end $function$

-- @@ schule.landung_zaehlen(bigint,bigint,text)
CREATE OR REPLACE FUNCTION schule.landung_zaehlen(p_l bigint, p_e bigint, p_lz text)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare k schule.karte_stand; w record; v_ab timestamptz; v_tz text; v_wieder boolean; v_ziel int; v_art text; v_tage int;
  n_karten int := 0; n_fehler int := 0; n_tipp int := 0; n_zweit int := 0; n_senk int := 0; v_ff int := 0; v_st int := 0;
  r_fehler int; r_mehr int; r_senk int; r_tage int;
begin
  select * into k from schule.karte_stand where lernender_id = p_l and einheit_id = p_e and lernziel = p_lz;
  if k.lernender_id is null or not k.sitzt or k.sitzt_am is null then return null; end if;
  -- gezählt wird seit dem Beginn bzw. seit dem letzten „wieder offen“ bis zur Landung; nur Übungen dieser Etappe, ohne Mischkarten, Knobel, Expeditionen, Tests
  v_wieder := k.geoeffnet_am is not null and k.geoeffnet_am < k.sitzt_am;
  v_ab := case when v_wieder then k.geoeffnet_am end;
  select coalesce(l.zeitzone, 'UTC') into v_tz from schule.lernender l where l.id = p_l;
  v_tage := 0;
  for w in select v.anlauf, v.hilfe, (v.am at time zone coalesce(v_tz, 'UTC'))::date tag, schule.versuch_wertung(v) z
             from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
            where v.lernender_id = p_l and a.einheit_id = p_e and a.variante_gruppe = p_lz and schule.aufgabe_zaehlt(a) and a.pool = 'uebung'
              and v.testsitzung_id is null and not coalesce(v.misch, false)
              and (v_ab is null or v.am > v_ab) and v.am <= k.sitzt_am
            order by v.am, v.id loop
    if coalesce(w.anlauf, 1) = 2 then n_zweit := n_zweit + 1;            -- 2. Anlauf derselben Bordkarte
    else
      n_karten := n_karten + 1;
      if coalesce(w.hilfe, 0) > 0 then n_tipp := n_tipp + 1; end if;
    end if;
    -- Stufe senken wie karte_buchen: jeder zweite endgültige Fehler in Folge senkt (höchstens bis 2), eine eigene Lösung hebt eine Stufe
    if w.z = 'falsch' then
      n_fehler := n_fehler + 1; v_ff := v_ff + 1;
      if v_ff % 2 = 0 and v_st < 2 then v_st := v_st + 1; n_senk := n_senk + 1; end if;
    elsif w.z = 'eigen' then
      v_ff := 0; v_st := greatest(v_st - 1, 0);
    end if;
  end loop;
  select count(distinct (v.am at time zone coalesce(v_tz, 'UTC'))::date) into v_tage
    from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
   where v.lernender_id = p_l and a.einheit_id = p_e and a.variante_gruppe = p_lz and schule.aufgabe_zaehlt(a) and a.pool = 'uebung'
     and v.testsitzung_id is null and not coalesce(v.misch, false) and (v_ab is null or v.am > v_ab) and v.am <= k.sitzt_am;
  v_ziel := schule.karte_ziel(p_e, p_lz);
  select (wert #>> '{}')::int into r_fehler from schule.regel where schluessel = 'landung_sauber_fehler_max';
  select (wert #>> '{}')::int into r_mehr from schule.regel where schluessel = 'landung_sauber_mehr_max';
  select (wert #>> '{}')::int into r_senk from schule.regel where schluessel = 'landung_sauber_stufe_gesenkt_max';
  select (wert #>> '{}')::int into r_tage from schule.regel where schluessel = 'landung_sauber_lerntage_max';
  v_art := case
    when v_wieder then 'sauber'                                                     -- „wieder gelandet“: Szene der sauberen Landung
    when n_karten <= v_ziel and n_fehler = 0 and n_tipp = 0 and n_zweit = 0 then 'direkt'
    when n_fehler <= coalesce(r_fehler, 2) and n_senk <= coalesce(r_senk, 0) and n_karten <= v_ziel + coalesce(r_mehr, 4)
         and (r_tage is null or v_tage <= r_tage) then 'sauber'
    else 'sturm' end;
  return jsonb_build_object('landung_art', v_art, 'bordkarten', n_karten, 'ziel', v_ziel, 'fehler_endgueltig', n_fehler, 'mit_tipp', n_tipp,
    'zweite_versuche', n_zweit, 'stufe_gesenkt', n_senk, 'lerntage', v_tage, 'wieder_gelandet', v_wieder,
    'eigene_loesungen', k.eigene_loesungen, 'folge_ziel', least(3, v_ziel), 'am', k.sitzt_am);
end $function$

-- @@ schule.lern_datum(bigint,timestamp with time zone)
CREATE OR REPLACE FUNCTION schule.lern_datum(p_l bigint, p_zeit timestamp with time zone)
 RETURNS date
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select (p_zeit at time zone coalesce((select l.zeitzone from schule.lernender l where l.id = p_l), 'Europe/Berlin'))::date;
$function$

-- @@ schule.lerntage_seit(bigint,timestamp with time zone)
CREATE OR REPLACE FUNCTION schule.lerntage_seit(p_lernender bigint, p_seit timestamp with time zone)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select count(*)::int from schule.lerntag l
  where l.lernender_id = p_lernender and l.fach = 'Mathematik'
    and (l.datum::timestamp at time zone l.zeitzone) > p_seit;
$function$

-- @@ schule.lernziel_rueckfall()
CREATE OR REPLACE FUNCTION schule.lernziel_rueckfall()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
begin
  if new.status = 'fehler' and old.status is distinct from 'fehler'
     and exists (select 1 from schule.abgelegt g where g.lernender_id = new.lernender_id and g.bezug = 'etappe:' || new.einheit_id || ':' || new.lernziel) then
    update schule.karte_stand set wdh_ab = now(), wdh_lerntage = 1, faellig_am = now() + interval '1 day'
     where lernender_id = new.lernender_id and einheit_id = new.einheit_id and lernziel = new.lernziel
       and sitzt and wdh_ab is null and faellig_am is null and wdh_lerntage is null;
  end if;
  return new;
end $function$

-- @@ schule.nachbessern_folge_noetig(bigint,text)
CREATE OR REPLACE FUNCTION schule.nachbessern_folge_noetig(p_einheit bigint, p_lz text)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select least(3, schule.karte_ziel(p_einheit, p_lz));
$function$

-- @@ schule.verstehen_an(bigint,text)
CREATE OR REPLACE FUNCTION schule.verstehen_an(p_l bigint, p_schalter text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case schule.verstehen_regel(p_schalter, 0)
           when 1 then true
           when 2 then coalesce((select l.ist_test from schule.lernender l where l.id = p_l), false)
           else false end;
$function$

-- @@ schule.verstehen_regel(text,integer)
CREATE OR REPLACE FUNCTION schule.verstehen_regel(p text, p_std integer)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select case when length(r.wert #>> '{}') between 1 and 3 and ((r.wert #>> '{}') collate "C") !~ '[^0-9]' then (r.wert #>> '{}')::int end
                     from schule.regel r where r.schluessel = p), p_std);
$function$

-- @@ schule.versuch_test_wdh()
CREATE OR REPLACE FUNCTION schule.versuch_test_wdh()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare a schule.aufgabe; v_art text; v_zeit timestamptz := now(); v_n int;
begin
  -- WD-6: richtige Testaufgabe (1. Versuch, ohne Tipp) aus einer Testart der Liste wdh_test_arten bringt eine GELANDETE Etappe IMMER eine Wiederholungsstufe
  --       nach vorn (Entscheidung des Nutzers), neuer Abstand ab heute. Fällig: das ist eine bestandene Wiederholung (Sterne, nach der fünften abgelegt –
  --       bucht der Trigger karte_wdh_ereignis). Nicht fällig: nur der Sprung, ohne Sterne; auf der letzten Stufe und nicht fällig: nichts (kein vorzeitiges Ablegen).
  --       Höchstens ein Sprung je Etappe und Testsitzung. Der Sprung einer NICHT fälligen Etappe zählt als übersprungene Wiederholung (wdh_sprung) und
  --       entfällt, wenn wdh_spruenge_max je Landung erreicht ist (Erlass + Sprünge zusammen). Falsch, mit Tipp oder 2. Versuch: nichts.
  --       Nachweis/lernziel_stand bucht der Test wie bisher.
  if not coalesce(new.richtig, false) or coalesce(new.hilfe, 0) <> 0 or coalesce(new.anlauf, 1) <> 1 then return new; end if;
  select t.art into v_art from schule.testsitzung t where t.id = new.testsitzung_id;
  if v_art is null or not coalesce((select r.wert from schule.regel r where r.schluessel = 'wdh_test_arten') ? v_art, false) then return new; end if;
  select * into a from schule.aufgabe x where x.id = new.aufgabe_id;
  if a.id is null or a.pool not in ('test', 'korrektur', 'sicherung') or not schule.aufgabe_zaehlt(a) then return new; end if;   -- Heft (zaehlt = nein) nie
  -- je Etappe und Testsitzung höchstens EINE Buchung – dauerhaft (Gegenprüfung 1351): Vermerk in schule.wdh_test_sprung, unabhängig davon, ob die Antwort
  -- später geändert wird. Es zählt die ERSTE Antwort einer Testkarte: der Trigger läuft nur beim Anlegen der Zeile (after insert), nicht wenn
  -- test_antwort_intern eine vorhandene Zeile mit einer geänderten Antwort überschreibt.
  -- Gegenprüfung 1353: Der Vermerk entsteht NUR, wenn wirklich gebucht wird – zusammen mit der Buchung: erst die Karte der Etappe sperren (gleichzeitige
  -- Antworten derselben Etappe warten), dann den Vermerk prüfen, buchen und nur bei einer gebuchten Zeile den Vermerk anlegen.
  perform 1 from schule.karte_stand k where k.lernender_id = new.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe for update;
  if exists (select 1 from schule.wdh_test_sprung j where j.testsitzung_id = new.testsitzung_id and j.einheit_id = a.einheit_id and j.lernziel = a.variante_gruppe) then
    return new; end if;
  -- Buchung wie misch_buchen (WD-3) bei „richtig, selbst“, ohne Mischkarten-Beleg; zusätzlich für nicht fällige Etappen (dann ohne Sterne: der Trigger
  -- karte_wdh_ereignis wertet nur fällige als Wiederholung)
  perform set_config('schule.wdh_weg', 'test', true);   -- für den Erlass-Vermerk (Weg der ersten Wiederholung)
  update schule.karte_stand k set richtig = k.richtig + 1, zuletzt = v_zeit, wdh_fehler = 0, wdh_stufe = least(k.wdh_stufe + 1, 4),
         faellig_am = v_zeit + (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1] * interval '1 day',
         wdh_ab = v_zeit, wdh_lerntage = (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1],
         wdh_sprung = k.wdh_sprung + case when schule.karte_faellig(k) then 0 else 1 end
   where k.lernender_id = new.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe and k.sitzt
     and (k.wdh_ab is not null or k.faellig_am is not null)                                        -- abgelegt (ohne Takt): nichts
     and (schule.karte_faellig(k) or (k.wdh_stufe < 4 and k.wdh_sprung < schule.wd_regel('wdh_spruenge_max', 2)));   -- nicht fällig: nur unter der Obergrenze
  get diagnostics v_n = row_count;
  perform set_config('schule.wdh_weg', '', true);
  if v_n > 0 then   -- gebucht: jetzt den Vermerk (in derselben Transaktion wie die Buchung)
    insert into schule.wdh_test_sprung (testsitzung_id, einheit_id, lernziel, versuch_id) values (new.testsitzung_id, a.einheit_id, a.variante_gruppe, new.id);
  end if;
  perform set_config('schule.wdh_karte', '', true);      -- der Merker ist nur für Übungs-Versuche (sterne_aus_versuch)
  perform set_config('schule.wdh_ergebnis', '', true);   -- die Antwort des Tests bleibt wie bisher (keine Wiederholungs-Einblendung)
  return new;
end $function$

-- @@ schule.wd_regel(text,integer)
CREATE OR REPLACE FUNCTION schule.wd_regel(p text, p_std integer)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select case when jsonb_typeof(r.wert) = 'number' and (r.wert #>> '{}')::numeric = trunc((r.wert #>> '{}')::numeric)
                          then (r.wert #>> '{}')::numeric::int else (r.wert #>> '{}')::int end
                    from schule.regel r where r.schluessel = p), p_std);
$function$

-- @@ schule.karte_anwenden_noetig(bigint,text)
CREATE OR REPLACE FUNCTION schule.karte_anwenden_noetig(p_einheit bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.aufgabe a
   where a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben and schule.aufgabe_zaehlt(a) and schule.aufgabe_anwenden(a));
$function$

-- @@ schule.wdh_runde_pruefen(bigint,date)
CREATE OR REPLACE FUNCTION schule.wdh_runde_pruefen(p_l bigint, p_tag date)
 RETURNS integer
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_offen int;
begin
  -- WD-S 4: Abschluss je Kind und Tag serialisieren – erst die Runden-Zeile sperren, dann zählen (gleichzeitige letzte Antworten sehen einander)
  perform 1 from schule.wdh_runde w where w.lernender_id = p_l and w.tag = p_tag for update;
  select count(*) into v_offen from schule.wdh_runde_etappe r
   where r.lernender_id = p_l and r.tag = p_tag and r.bearbeitet_am is null and schule.wdh_aufgabe_da(p_l, r.einheit_id, r.lernziel);
  if v_offen = 0 then
    update schule.wdh_runde set fertig_am = now() where lernender_id = p_l and tag = p_tag and fertig_am is null;
  end if;
  return v_offen;
end $function$

-- @@ schule.sterne_regel(text)
CREATE OR REPLACE FUNCTION schule.sterne_regel(p text)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select case when jsonb_typeof(wert) = 'number' and (wert #>> '{}')::numeric = trunc((wert #>> '{}')::numeric)
                          then (wert #>> '{}')::numeric::int else (wert #>> '{}')::int end
                    from schule.regel where schluessel = p), 0) $function$

-- @@ schule.karte_bearbeitungen(bigint,bigint,text)
CREATE OR REPLACE FUNCTION schule.karte_bearbeitungen(p_l bigint, p_e bigint, p_lz text)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select count(*)::int from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
   where v.lernender_id = p_l and a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung'
     and v.testsitzung_id is null and not coalesce(v.misch, false) and coalesce(v.anlauf, 1) <> 2;
$function$
