-- EINST-WDH2 RÜCKNAHME – schule.karte_buchen wieder im alten Text (md5 0c3226bf108a394158edb286a86e6fe6; feste Schwelle: der zweite Fehler in Folge öffnet), Satz in der Erklärung von wdh_rueckfall wieder wie vorher,
-- Katalogzeile wdh_fehler_bis_offen GELÖSCHT (nicht abgeschaltet: eine übrig bleibende Zeile würde die starre Zählung von EINST-ERLASS-Einspielen/-Rücknahme dauerhaft blockieren). Ihr Wert in schule.regel
-- wird gelöscht, wenn er 2 ist, sonst bleibt er stehen (wird nicht mehr gelesen; bei erneutem Einspielen gilt er wieder). Folgen: (1) schon vorhandene Fehlerzähler 2 oder 3 bleiben in karte_stand;
-- nach der Rücknahme öffnet der nächste Fehler solche Etappen nach der alten Regel (jeder weitere Fehler bei Zähler >= 1). (2) Die Revision der gelöschten Zeile beginnt beim Neueinspielen wieder bei 0.
-- Zustand A: nichts zu tun. EINST-ERLASS muss nicht-eingespielt oder eingespielt sein (Zustand bleibt unberührt). Eine do-Anweisung; lock_timeout 3 s.
do $ez$
declare k constant text := 'wdh_fehler_bis_offen'; v_f text; v_z text; v_k text; v_r text; v_c text; v_x text; v_p text; v_el text; w_k text; w_r text; w_c text; w_x text; w_p text; w_el text; v_j int; v_ne int; v_n0 int; v_s0 int;
  v_q constant text := 'select coalesce((select md5((to_jsonb(c) - ''revision'' - ''geaendert_am'')::text) from schule.regel_katalog c where c.schluessel = ''wdh_fehler_bis_offen''), ''-''), (select md5((to_jsonb(c) - ''revision'' - ''geaendert_am'')::text) from schule.regel_katalog c where c.schluessel = ''wdh_rueckfall''), (select md5(string_agg(to_jsonb(c)::text, ''|'' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel not in (''wdh_fehler_bis_offen'', ''wdh_rueckfall'')), (select md5(string_agg(to_jsonb(x)::text, ''|'' order by x.schluessel collate "C")) from schule.regel x where x.schluessel <> ''wdh_fehler_bis_offen''), (select md5(string_agg(p.oid::regprocedure::text || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '''') || coalesce(p.proacl::text, '''') || p.prolang::text || p.prorettype::text || p.proargtypes::text || case when p.oid = to_regprocedure(''schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'') then '''' else md5(p.prosrc) end, chr(10) order by p.oid::regprocedure::text collate "C")) from pg_proc p where p.pronamespace in (''schule''::regnamespace, ''api''::regnamespace)), (select md5(string_agg((to_jsonb(c) - ''revision'' - ''geaendert_am'')::text, ''|'' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel in (''wdh_erlass_direkt'', ''wdh_erlass_sauber''))';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel_katalog') is null then raise exception 'EINST-WDH2 RÜCKNAHME ABBRUCH – nichts geändert: EINST-S1 fehlt'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel x where x.schluessel in (k, 'wdh_rueckfall') order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel in (k, 'wdh_rueckfall') order by c.schluessel for update;
  v_f := (select case md5(p.prosrc) when '0c3226bf108a394158edb286a86e6fe6' then 'alt' when '090da56fe3d62ca19dfee8716dd552ef' then 'neu' else 'fremd' end from pg_proc p where p.oid = to_regprocedure('schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'));
  execute v_q into v_k, v_r, v_c, v_x, v_p, v_el;
  v_z := (case when v_k = '-' and v_r = '59d379bdb8ade83d7370f5201d230608' and v_f = 'alt' then 'A' when v_k = '191fe76a9773fb2a7ca38c72cf1dd764' and v_r = 'c57ffd95011b929de7bc41c0b81c6af9' and v_f = 'neu' then 'C' else 'X' end); v_ne := case v_el when '14fb6315891b3019bb0cd3be0f64097a' then 0 when '731b991bb49042386c9d3cb69a06aef8' then 2 end;
  if v_ne is null or v_z = 'X' then raise exception 'EINST-WDH2 RÜCKNAHME ABBRUCH – nichts geändert: Zustand weder eingespielt noch wie live (Funktion %, Erlass-Zeilen %)', v_f, coalesce(v_ne::text, 'fremd'); end if;
  if v_z = 'A' then raise notice 'EINST-WDH2 RÜCKNAHME: nichts zu tun (Zustand A)'; return; end if;
  v_j := (select c.revision from schule.regel_katalog c where c.schluessel = 'wdh_rueckfall'); v_n0 := (select count(*) from schule.regel_katalog); v_s0 := (select count(*) from schule.regel_katalog where schreibbar);
  delete from schule.regel_katalog c where c.schluessel = k;
  delete from schule.regel x where x.schluessel = k and x.wert = '2'::jsonb;
  update schule.regel_katalog c set info = jsonb_set(c.info, '{erklaerung}', to_jsonb('Wert 0 = Aus (heute): Wird eine Wiederholung falsch beantwortet, bleibt die Etappe auf derselben Wiederholung (A–E) und kommt am nächsten Lerntag noch einmal. Wert 1 = An: Die Etappe fällt eine Wiederholung zurück (z. B. von C auf B) – so war es bis zum 5.12.2026. In beiden Fällen geht die Etappe beim zweiten Fehler in Folge wieder auf.'::text)) where c.schluessel = 'wdh_rueckfall';
  execute $kb$create or replace function schule.karte_buchen(p_l bigint, p_aufgabe bigint, p_richtig boolean, p_hilfe smallint, p_zeit timestamp with time zone)
 returns void language plpgsql set search_path to ''
as $function$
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
      if k.wdh_fehler >= 1 then -- zwei Fehler in der fälligen Wiederholung: wieder offen (H1: überall), Belege bleiben, es fehlen 3 in Folge
        k.sitzt := false; k.geoeffnet_am := p_zeit; k.folge := 0; k.fehler_folge := 0; k.wdh_stufe := 0; k.faellig_am := null; k.wdh_fehler := 0; k.wdh_ab := null; k.wdh_lerntage := null;
      else
        k.wdh_fehler := 1; if schule.wd_regel('wdh_rueckfall', 0) = 1 then k.wdh_stufe := greatest(k.wdh_stufe - 1, 0); end if; k.faellig_am := p_zeit + interval '1 day'; -- WDH-R2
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
end $function$$kb$;
  execute v_q into w_k, w_r, w_c, w_x, w_p, w_el;
  if w_k is distinct from '-' or w_r is distinct from '59d379bdb8ade83d7370f5201d230608' or w_c is distinct from v_c or w_x is distinct from v_x or w_p is distinct from v_p or w_el is distinct from v_el
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)')) is distinct from '0c3226bf108a394158edb286a86e6fe6'
     or (select c.revision from schule.regel_katalog c where c.schluessel = 'wdh_rueckfall') is distinct from v_j
     or (select count(*) from schule.regel_katalog) <> v_n0 - 1 or (select count(*) from schule.regel_katalog where schreibbar) <> v_s0 - 1 then
    raise exception 'EINST-WDH2 RÜCKNAHME ABBRUCH – nichts geändert: Selbstprüfung (Zeile weg, wdh_rueckfall wie live, Funktion alt, Revision, andere Zeilen, schule.regel, n-1/m-1) nicht bestanden'; end if;
  raise notice 'EINST-WDH2 RÜCKNAHME: karte_buchen und Erklärung wie vorher; Katalogzeile % gelöscht; Katalog %, schreibbar %', k, v_n0 - 1, v_s0 - 1;
end $ez$;
