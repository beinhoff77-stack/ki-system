CREATE OR REPLACE FUNCTION schule.aufgabe_schwer_zaehlt(a schule.aufgabe)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- STUFE3-REGEL: zählt die (schon als Stufe 3 mit schwerem Typ erkannte) Aufgabe als „schwere Aufgabe“ für die Landung?
  -- Nein nur, wenn der Schalter an ist, die Aufgabe in schule.aufgabe_nicht_schwer steht UND ihre Etappe noch eine andere echte schwere Aufgabe hat
  -- (Übung, freigegeben, zählend, Stufe 3 mit schwerem Typ, nicht gelistet). Schutzregel: ohne verbleibende schwere Aufgabe zählt jede.
  select schule.wd_regel('stufe3_nicht_schwer_an', 0) <> 1
      or not exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = a.id)
      or not exists (select 1 from schule.aufgabe b
                      where b.einheit_id = a.einheit_id and b.variante_gruppe = a.variante_gruppe and b.pool = 'uebung' and b.freigegeben
                        and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                        and not exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = b.id));
$function$;
