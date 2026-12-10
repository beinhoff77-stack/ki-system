CREATE OR REPLACE FUNCTION schule.lerntag_aus_versuch()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_tz text; v_fach text;
begin
  select l.zeitzone into v_tz from schule.lernender l where l.id = new.lernender_id;
  select t.fach into v_fach from schule.aufgabe a join schule.thema t on t.id = coalesce(a.thema_id, (select e.thema_id from schule.einheit e where e.id = a.einheit_id)) where a.id = new.aufgabe_id;
  v_tz := coalesce(v_tz, 'UTC');
  insert into schule.lerntag(lernender_id, fach, datum, zeitzone)
  values (new.lernender_id, coalesce(v_fach, 'Mathematik'), (new.am at time zone v_tz)::date, v_tz)
  on conflict do nothing;
  return new;
end $function$;
