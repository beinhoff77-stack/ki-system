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
