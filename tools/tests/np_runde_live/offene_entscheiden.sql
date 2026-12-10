CREATE OR REPLACE FUNCTION schule.offene_entscheiden(p_l bigint, p_ausser bigint DEFAULT NULL::bigint)
 RETURNS integer
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare o schule.versuch; w text; n_gebucht int := 0;
begin
  for o in with beansprucht as (
             update schule.versuch x set wertung_offen = false
              where x.id in (select y.id from schule.versuch y where y.lernender_id = p_l and y.wertung_offen and y.id is distinct from p_ausser
                               and schule.versuch_wertung(y) <> 'offen' for update skip locked)
                and x.wertung_offen
             returning x.*)
           select * from beansprucht order by am, id loop
    w := schule.versuch_wertung(o);
    update schule.versuch set wertung_fest = w where id = o.id;
    o.wertung_fest := w;
    if w = 'falsch' then perform schule.versuch_buchen(o); n_gebucht := n_gebucht + 1; end if;
  end loop;
  return n_gebucht;
end $function$;
