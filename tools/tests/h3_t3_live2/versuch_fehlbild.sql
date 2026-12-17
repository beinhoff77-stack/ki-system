CREATE OR REPLACE FUNCTION schule.versuch_fehlbild()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare a schule.aufgabe; f schule.aufgabe_fehlbild;
begin
  if new.richtig is distinct from false or new.fehlbild_nr is not null then return new; end if;
  begin
    select * into a from schule.aufgabe where id = new.aufgabe_id;
    select * into f from schule.aufgabe_fehlbild x where x.aufgabe_id = a.id and x.nr = schule.fehlbild_finden(a, new.antwort);
    if f.nr is not null then new.fehlbild_nr := f.nr; new.fehlbild := f.fehlbild; end if;
  exception when others then null;   -- nie den Versuch abweisen
  end;
  return new;
end $function$
