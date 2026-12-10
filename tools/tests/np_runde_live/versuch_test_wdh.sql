CREATE OR REPLACE FUNCTION schule.versuch_test_wdh()
 RETURNS trigger
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare a schule.aufgabe; v_art text; v_zeit timestamptz := now(); v_n int;
begin
  -- WD-6: richtige Testaufgabe (1. Versuch, ohne Tipp) aus einer Testart der Liste wdh_test_arten bringt eine GELANDETE Etappe IMMER eine Wiederholungsstufe
  --       nach vorn (Entscheidung des Nutzers), neuer Abstand ab heute. Fällig: das ist eine bestandene Wiederholung (Sterne, nach der fünften abgelegt –
  --       bucht der Trigger karte_wdh_ereignis). Nicht fällig: nur der Sprung, ohne Sterne; auf der letzten Stufe und nicht fällig: nichts (kein vorzeitiges Ablegen).
  --       Höchstens ein Sprung je Etappe und Testsitzung. Der Sprung einer NICHT fälligen Etappe zählt als übersprungene Wiederholung (wdh_sprung) und
  --       entfällt, wenn wdh_spruenge_max je Landung erreicht ist (Erlass + Sprünge zusammen). Falsch, mit Tipp oder 2. Versuch: nichts.
  --       Nachweis/lernziel_stand bucht der Test wie bisher.
  if not coalesce(new.richtig, false) or coalesce(new.hilfe, 0) <> 0 or coalesce(new.anlauf, 1) <> 1 then return new; end if;
  select t.art into v_art from schule.testsitzung t where t.id = new.testsitzung_id;
  if v_art is null or not coalesce((select r.wert from schule.regel r where r.schluessel = 'wdh_test_arten') ? v_art, false) then return new; end if;
  select * into a from schule.aufgabe x where x.id = new.aufgabe_id;
  if a.id is null or a.pool not in ('test', 'korrektur', 'sicherung') or not schule.aufgabe_zaehlt(a) then return new; end if;   -- Heft (zaehlt = nein) nie
  -- je Etappe und Testsitzung höchstens EINE Buchung – dauerhaft (Gegenprüfung 1351): Vermerk in schule.wdh_test_sprung, unabhängig davon, ob die Antwort
  -- später geändert wird. Es zählt die ERSTE Antwort einer Testkarte: der Trigger läuft nur beim Anlegen der Zeile (after insert), nicht wenn
  -- test_antwort_intern eine vorhandene Zeile mit einer geänderten Antwort überschreibt.
  -- Gegenprüfung 1353: Der Vermerk entsteht NUR, wenn wirklich gebucht wird – zusammen mit der Buchung: erst die Karte der Etappe sperren (gleichzeitige
  -- Antworten derselben Etappe warten), dann den Vermerk prüfen, buchen und nur bei einer gebuchten Zeile den Vermerk anlegen.
  perform 1 from schule.karte_stand k where k.lernender_id = new.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe for update;
  if exists (select 1 from schule.wdh_test_sprung j where j.testsitzung_id = new.testsitzung_id and j.einheit_id = a.einheit_id and j.lernziel = a.variante_gruppe) then
    return new; end if;
  -- Buchung wie misch_buchen (WD-3) bei „richtig, selbst“, ohne Mischkarten-Beleg; zusätzlich für nicht fällige Etappen (dann ohne Sterne: der Trigger
  -- karte_wdh_ereignis wertet nur fällige als Wiederholung)
  perform set_config('schule.wdh_weg', 'test', true);   -- für den Erlass-Vermerk (Weg der ersten Wiederholung)
  update schule.karte_stand k set richtig = k.richtig + 1, zuletzt = v_zeit, wdh_fehler = 0, wdh_stufe = least(k.wdh_stufe + 1, 4),
         faellig_am = v_zeit + (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1] * interval '1 day',
         wdh_ab = v_zeit, wdh_lerntage = (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1],
         wdh_sprung = k.wdh_sprung + case when schule.karte_faellig(k) then 0 else 1 end
   where k.lernender_id = new.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe and k.sitzt
     and (k.wdh_ab is not null or k.faellig_am is not null)                                        -- abgelegt (ohne Takt): nichts
     and (schule.karte_faellig(k) or (k.wdh_stufe < 4 and k.wdh_sprung < schule.wd_regel('wdh_spruenge_max', 2)));   -- nicht fällig: nur unter der Obergrenze
  get diagnostics v_n = row_count;
  perform set_config('schule.wdh_weg', '', true);
  if v_n > 0 then   -- gebucht: jetzt den Vermerk (in derselben Transaktion wie die Buchung)
    insert into schule.wdh_test_sprung (testsitzung_id, einheit_id, lernziel, versuch_id) values (new.testsitzung_id, a.einheit_id, a.variante_gruppe, new.id);
  end if;
  perform set_config('schule.wdh_karte', '', true);      -- der Merker ist nur für Übungs-Versuche (sterne_aus_versuch)
  perform set_config('schule.wdh_ergebnis', '', true);   -- die Antwort des Tests bleibt wie bisher (keine Wiederholungs-Einblendung)
  return new;
end $function$;
