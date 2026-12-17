CREATE OR REPLACE FUNCTION schule.expedition_staffel(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- STAFFEL: Anzeige „bald“ (Wartende in Vergabe-Reihenfolge, Lerntage bis zur nächsten Vergabe, mindestens 1)
  with n as (select schule.wd_regel('expedition_abstand_lerntage', 15) abst, (select max(a.angeboten_am) from schule.expedition_angebot a where a.lernender_id = p_l) letzte),
       w as (select * from schule.expedition_wartend(p_l))
  select jsonb_build_object('abstand_lerntage', n.abst,
           'wartend', coalesce((select jsonb_agg(w.schluessel order by w.bereit, w.id) from w), '[]'::jsonb),
           'bald_lerntage', case when exists (select 1 from w)
                                 then case when n.abst <= 0 or n.letzte is null then 1 else greatest(n.abst - schule.lerntage_seit(p_l, n.letzte), 1) end end)
    from n;
$function$
