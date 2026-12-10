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
end $function$;
