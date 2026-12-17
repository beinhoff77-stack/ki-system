CREATE OR REPLACE FUNCTION schule.nachtest_einstufung(p_richtig integer, p_gesamt integer)
 RETURNS text
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case
    when p_richtig::numeric / greatest(p_gesamt, 1) >= coalesce((select (wert #>> '{}')::numeric from schule.regel where schluessel = 'schwelle_gesichert'), 0.8) then 'bestanden'
    when p_richtig::numeric / greatest(p_gesamt, 1) >= coalesce((select (wert #>> '{}')::numeric from schule.regel where schluessel = 'schwelle_rueckreise'), 0.6) then 'wiederholen'
    else 'rueckreise' end;
$function$
