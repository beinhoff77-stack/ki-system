create or replace function schule.karte_buchen(p_l bigint, p_aufgabe bigint, p_richtig boolean, p_hilfe smallint, p_zeit timestamp with time zone)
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