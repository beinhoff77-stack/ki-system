CREATE OR REPLACE FUNCTION schule.ueb_s1_r3(p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- UEB-S1: die von WDH-R3 zurückgegebenen Stufen je Etappe {"<einheit_id>:<lernziel>": {ret, am}}, nur Zeilen lauf wdh_r3 ohne zurueck_am. Die Tabelle
-- schule.wdh_zurueckgabe_sicherung gibt es erst mit R3: fehlt sie, liefert die Funktion {} (Verhalten wie ohne R3). Dynamisch gelesen, damit das Paket nicht von R3 abhängt.
declare v jsonb;
begin
  if to_regclass('schule.wdh_zurueckgabe_sicherung') is null then return '{}'::jsonb; end if;
  execute $q$select coalesce(jsonb_object_agg(z.einheit_id::text || ':' || z.lernziel, jsonb_build_object('ret', greatest(schule.ueb_ganz(z.nachher->>'wdh_stufe') - schule.ueb_ganz(z.vorher->>'wdh_stufe'), 0), 'am', z.am)), '{}'::jsonb)
               from schule.wdh_zurueckgabe_sicherung z where z.lauf = 'wdh_r3' and z.lernender_id = $1 and z.zurueck_am is null$q$ into v using p_l;
  return v;
end;
$function$
