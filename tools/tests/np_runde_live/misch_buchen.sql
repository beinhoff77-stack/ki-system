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
