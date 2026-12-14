-- Nachbau-Ergaenzung fuer die Gegenpruefung der Expeditions-Staffelung (lokales PostgreSQL 16, NICHTS davon laeuft auf der echten Datenbank).
-- ECHTE Funktionstexte (pg_get_functiondef der echten Datenbank, 13.12.2026, nur SELECT; geprueft: keine Namen, keine Lern- oder Kinderdaten, keine Schluessel):
--   schule.misch_buchen, schule.karte_buchen, aufgabe_zaehlt, aufgabe_schwer_zaehlt, karte_faellig, karte_faellig_machen, karte_ziel, nachbessern_folge_noetig
-- STAND-INS (NICHT echt, nur damit der Aufruf laeuft): karte_landet (nur Kriterium "eigene Loesungen >= Ziel"), landung_speichern (leer).
-- Nicht nachgebaut: BEFORE-UPDATE-Trigger auf karte_stand (karte_np_takt, karte_wdh_ereignis, karte_wdh_zaehler), zusatz_landung_ausloesen, Trigger auf versuch.
set search_path = '';
alter table schule.karte_stand
  add column serie smallint not null default 0, add column richtig integer not null default 0, add column falsch integer not null default 0,
  add column wdh_stufe smallint not null default 0, add column faellig_am timestamptz, add column zuletzt timestamptz, add column wdh_fehler smallint not null default 0,
  add column wdh_ab timestamptz, add column wdh_lerntage smallint, add column schwer_ok boolean not null default false, add column eigene_loesungen integer not null default 0,
  add column typen text[] not null default '{}', add column folge integer not null default 0, add column fehler_folge integer not null default 0,
  add column stufe_senkung smallint not null default 0, add column misch_ok_am timestamptz, add column geoeffnet_am timestamptz, add column gezaehlt jsonb not null default '{}',
  add column gesetzt_am timestamptz, add column landung_art text, add column landung jsonb;
alter table schule.aufgabe add column stufe smallint, add column typ text, add column zaehlt text;
create table schule.misch_ausgabe (id bigserial primary key, lernender_id bigint not null, aufgabe_id bigint not null, ausgegeben_am timestamptz not null default now(),
  eingeloest_am timestamptz, einheit_id bigint, lernziel text, verfallen_am timestamptz);
create table schule.aufgabe_nicht_schwer (aufgabe_id bigint primary key);

CREATE OR REPLACE FUNCTION schule.aufgabe_zaehlt(a schule.aufgabe)
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select a.zaehlt is distinct from 'nein';
$function$;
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
$function$;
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
$function$;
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
end $function$;
CREATE OR REPLACE FUNCTION schule.karte_ziel(p_einheit bigint, p_lz text)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select least(6, greatest(2, count(*)))::int from schule.aufgabe a
   where schule.aufgabe_zaehlt(a) and a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben;
$function$;
CREATE OR REPLACE FUNCTION schule.nachbessern_folge_noetig(p_einheit bigint, p_lz text)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select least(3, schule.karte_ziel(p_einheit, p_lz));
$function$;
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
end $function$;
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
end $function$;

-- STAND-INS (nicht echt)
CREATE OR REPLACE FUNCTION schule.karte_landet(k schule.karte_stand) RETURNS boolean LANGUAGE sql STABLE SET search_path TO ''
AS $function$ select coalesce(k.eigene_loesungen, 0) >= schule.karte_ziel(k.einheit_id, k.lernziel) $function$;
CREATE OR REPLACE FUNCTION schule.landung_speichern(p_l bigint, p_e bigint, p_lz text) RETURNS void LANGUAGE sql SET search_path TO ''
AS $function$ select 1 $function$;
