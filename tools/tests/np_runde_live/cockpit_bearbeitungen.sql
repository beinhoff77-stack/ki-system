CREATE OR REPLACE FUNCTION schule.cockpit_bearbeitungen(p_l bigint, p_von date)
 RETURNS TABLE(versuch_id bigint, am timestamp with time zone, tag date, aufgabe_id bigint, einheit_id bigint, lernziel text, stufe smallint, test_art text, gewicht integer, falsch boolean, selbst_berichtigt boolean, zahlendreher boolean, antwort jsonb, erst_antwort jsonb, dauer_ms integer, dauer_unterbrochen boolean)
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  -- Bearbeitungen des Kindes ab p_von (Tag in der Zone des Kindes): je Bordkarte EINE Zeile (1. Anlauf bzw. Testantwort; der 2. Anlauf gehört dazu:
  -- er wird genau dem falschen 1. Anlauf derselben Aufgabe zugeordnet, auf den er direkt folgt – nie einer richtigen Antwort, nie doppelt, und nur,
  -- wenn die Lernwertung diesen 1. Anlauf als „ersetzt“ führt; ist er schon endgültig „falsch“ festgeschrieben, bleibt er ein Fehler).
  -- Nicht gezählt: Knobel (Vorrat bonus oder Typ knobel), Expedition. Lernphase zählt (auch vor der Landung).
  -- falsch = endgültig falsch (schule.fehler_endgueltig_am; der 2. Anlauf entscheidet), ohne Zahlendreher; selbst berichtigt = 1. Anlauf falsch, 2. richtig.
  -- gewicht: Flugtest (Testsitzung art blocktest, auch Nachtragstest) doppelt.
  with b as (
    select v.id, v.am, v.aufgabe_id, a.einheit_id, a.variante_gruppe lz, least(greatest(coalesce(a.stufe, 2), 1), 3)::smallint stufe /* Stufe 1–3, ohne Angabe 2 */, a.loesung, v.richtig, v.antwort, v.dauer_ms, v.dauer_unterbrochen,
           (select t.art from schule.testsitzung t where t.id = v.testsitzung_id) test_art, schule.fehler_endgueltig_am(v) end_am, n.richtig n_richtig, n.antwort n_antwort, n.id n_id
      from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
      left join lateral (select n.id, n.richtig, n.antwort from schule.versuch n
                          where v.testsitzung_id is null and v.anlauf = 1 and not v.richtig   -- nur ein falscher 1. Anlauf mit zweiter Chance hat einen 2. Anlauf (Gegenprüfung 1359)
                            and schule.versuch_wertung(v) = 'ersetzt'   -- Gegenprüfung 1361: nur ein regulär ersetzter 1. Anlauf; festgeschrieben „falsch“ bleibt falsch
                            and n.lernender_id = v.lernender_id and n.aufgabe_id = v.aufgabe_id and n.testsitzung_id is null and n.anlauf = 2
                            and (n.am, n.id) > (v.am, v.id) and n.am <= v.am + interval '30 minutes'
                            and not exists (select 1 from schule.versuch m where m.lernender_id = v.lernender_id and m.aufgabe_id = v.aufgabe_id and m.testsitzung_id is null
                                              and (m.am, m.id) > (v.am, v.id) and (m.am, m.id) < (n.am, n.id))   -- direkt der nächste Versuch dieser Aufgabe: jeder 2. Anlauf höchstens einmal
                          order by n.am, n.id limit 1) n on true
     where v.lernender_id = p_l and v.am >= p_von::timestamp - interval '2 days' and schule.lern_datum(p_l, v.am) >= p_von
       and coalesce(v.anlauf, 1) <> 2 and a.pool in ('uebung', 'test', 'korrektur', 'sicherung') and coalesce(a.typ, '') <> 'knobel')
  select b.id, b.am, schule.lern_datum(p_l, b.am), b.aufgabe_id, b.einheit_id, b.lz, b.stufe, b.test_art, case when b.test_art = 'blocktest' then 2 else 1 end,
         f.roh and not f.dreher, not b.richtig and b.n_id is not null and coalesce(b.n_richtig, false), f.roh and f.dreher,
         f.antw, case when b.n_id is not null then b.antwort end, b.dauer_ms, b.dauer_unterbrochen
    from b cross join lateral (select case when b.n_id is not null then not coalesce(b.n_richtig, false) else b.end_am is not null and b.end_am <= now() end roh,
                                      case when b.n_id is not null and not coalesce(b.n_richtig, false) then b.n_antwort else b.antwort end antw) f0
    cross join lateral (select f0.roh, f0.antw, f0.roh and schule.cockpit_zahlendreher(f0.antw, b.loesung) dreher) f;
$function$;
