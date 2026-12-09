CREATE OR REPLACE FUNCTION schule.aufgabe_verstehen(a schule.aufgabe)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when (coalesce((a.typ collate "C") in ('begruenden', 'fehler', 'darstellung', 'parameter', 'umkehr', 'rueckwaerts', 'transfer'), false)
                    or coalesce((a.form collate "C") in ('fehler_detektiv', 'verfahren_waehlen', 'zwei_wege', 'bruecke', 'umkehren', 'viele_antworten'), false))
                   and a.form is distinct from 'lueckenweg'
                   and (a.pool = 'uebung' or exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)) -- VTEST-S2: außerhalb der Übung nur gekennzeichnete Aufgaben
              then not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id and k.schema)
              else false end;
$function$;
