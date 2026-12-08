CREATE OR REPLACE FUNCTION schule.karte_sicher(k schule.karte_stand)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(k.sitzt, false) and coalesce(k.wdh_stufe, 0) >= 4
     and case when k.gesetzt_am is not null or schule.flug_ohne_test(k.lernender_id, k.einheit_id) then
       -- „Kann er – aber wiederholen“ (für alle Etappen des Flugs): kein Nachtest; Mischkarte nur, falls seit dem Setzen eine eingelöst oder beantwortet wurde
       (select (k.misch_ok_am is not null and k.misch_ok_am >= s.seit)
            or (not exists (select 1 from schule.misch_ausgabe m join schule.aufgabe a on a.id = m.aufgabe_id
                             where m.lernender_id = k.lernender_id and a.einheit_id = k.einheit_id and a.variante_gruppe = k.lernziel and m.eingeloest_am >= s.seit)
                and not exists (select 1 from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
                             where v.lernender_id = k.lernender_id and coalesce(v.misch, false) and a.einheit_id = k.einheit_id and a.variante_gruppe = k.lernziel and v.am >= s.seit))
          from (select coalesce(k.wdh_gesetzt_am, k.gesetzt_am, k.sitzt_am) as seit) s)
     else
       k.misch_ok_am is not null and k.misch_ok_am >= k.sitzt_am
       and exists (select 1 from schule.testsitzung t join schule.versuch v on v.testsitzung_id = t.id join schule.aufgabe a on a.id = v.aufgabe_id
                    where t.lernender_id = k.lernender_id and t.einheit_id = k.einheit_id and t.art = 'nachtest' and t.ergebnis = 'bestanden'
                      and t.abgeschlossen_am >= k.sitzt_am and a.variante_gruppe = k.lernziel and v.richtig)
     end;
$function$;
