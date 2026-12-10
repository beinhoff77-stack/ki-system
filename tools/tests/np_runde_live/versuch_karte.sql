CREATE OR REPLACE FUNCTION schule.versuch_karte()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare w text; v_neu schule.versuch;
begin
  if new.testsitzung_id is not null then return new; end if;
  perform schule.offene_entscheiden(new.lernender_id, new.id); -- I-2/H2, seit I-3 mit Beanspruchen
  w := schule.versuch_wertung(new);
  if w = 'offen' then
    update schule.versuch set wertung_offen = true where id = new.id;
  else
    update schule.versuch set wertung_fest = w where id = new.id;
    v_neu := new; v_neu.wertung_fest := w;
    perform schule.versuch_buchen(v_neu);
  end if;
  return new;
end $function$;
