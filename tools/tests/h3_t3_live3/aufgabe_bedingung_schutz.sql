CREATE OR REPLACE FUNCTION schule.aufgabe_bedingung_schutz()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
begin
  if old.antworttyp = 'bedingung'
     and (new.antworttyp, new.frage->'felder', new.loesung->'bedingungen', new.loesung->'beispiel')
         is distinct from (old.antworttyp, old.frage->'felder', old.loesung->'bedingungen', old.loesung->'beispiel')
     and exists (select 1 from schule.versuch v where v.aufgabe_id = old.id) then
    raise exception 'Aufgabe % (Typ bedingung) hat schon Versuche: Felder, Bedingungen und Beispiel sind unveränderlich. Lege eine neue Aufgabe an.', old.id;
  end if;
  return new;
end $function$
