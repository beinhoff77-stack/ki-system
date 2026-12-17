CREATE OR REPLACE FUNCTION schule.thema_stand(p_l bigint, p_thema bigint)
 RETURNS text
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with e as (select id from schule.einheit where thema_id = p_thema and status in ('geprueft','freigegeben') order by version desc limit 1)
  select case when exists (select 1 from schule.route r where r.lernender_id = p_l and r.art = 'normal' and r.status <> 'entfernt' and p_thema = any(r.kann_schon_themen)) then 'erledigt' -- LA-4
    when schule.thema_kann_wdh(p_l, p_thema) then -- LB-3: gesetzt gelandet; eine wieder offene Etappe macht ihn wieder „läuft“
      case when exists (select 1 from schule.karte_stand k join e on e.id = k.einheit_id where k.lernender_id = p_l and not k.sitzt and k.sitzt_am is not null) then 'laeuft' else 'erledigt' end
    when not exists (select 1 from e) then 'keine_einheit'
    when exists (select 1 from schule.lernziel_stand s join e on e.id = s.einheit_id where s.lernender_id = p_l)
      and not exists (select 1 from schule.lernziel_stand s join e on e.id = s.einheit_id where s.lernender_id = p_l and s.pflicht and s.status not in ('nachgewiesen','korrigiert','gesichert'))
      then 'erledigt'
    when exists (select 1 from schule.karte_stand k join e on e.id = k.einheit_id where k.lernender_id = p_l)
      or exists (select 1 from schule.lernziel_stand s join e on e.id = s.einheit_id where s.lernender_id = p_l and s.status <> 'offen') then 'laeuft'
    else 'offen' end;
$function$
