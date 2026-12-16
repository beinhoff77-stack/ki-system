CREATE OR REPLACE FUNCTION schule.cockpit_s3_etappe(p_l bigint, p_e bigint, p_lz text)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- COCKPIT-S3: Zusatzfelder je Etappe (alle Schlüssel immer da, null = nicht zutreffend). Quellen, keine eigene Regel:
  --   gelandet_am  Ortstag (schule.lern_datum) von karte_stand.sitzt_am, solange die Etappe sitzt; sonst null (nie oder wieder offen).
  --   landung_art  direkt|sauber|sturm = gespeicherte Art der letzten EIGENEN Landung (Regel wie KIND-S1/ZD-S2: nicht gesetzt, landung_art da,
  --                landung.am = sitzt_am); gesetzt = „Kann er“ gesetzt (gesetzt_am); unbekannt = sitzt, aber keine eigene Landung gespeichert
  --                (vor AB-S gelandet oder „Sitzt wieder“ ohne neue Zählung).
  --   bordkarten   Zählung der letzten eigenen Landung (karte_stand.landung->bordkarten, schule.landung_zaehlen), nur bei eigener Landung einer
  --                sitzenden Etappe (wieder offen: null, wie gelandet_am).
  --   wdh_stufe, faellig_am (Ortstag des gespeicherten Kalenderdatums), wdh_in_lerntagen (schule.karte_wdh_in) – nur solange die Etappe sitzt.
  --   wdh_faellig  schule.karte_faellig(karte_stand) – dieselbe Entscheidung wie Mischkarten und Reisekarte.
  --   antworten_gesamt  tatsächlich bearbeitete Bordkarten des Kindes zu dieser Etappe überhaupt: Menge wie „bearbeitet“ (schule.cockpit_bearbeitungen),
  --                ohne Fenster und ohne leere Testzeilen (ausgelassene Testaufgabe; Leer-Erkennung der Nachprüfung, Gegenprüfung 1400).
  select jsonb_build_object(
    'gelandet_am', case when k.sitzt and k.sitzt_am is not null then schule.lern_datum(p_l, k.sitzt_am) end,
    'landung_art', case when not coalesce(k.sitzt, false) or k.sitzt_am is null then null
                        when x.eigene then k.landung_art when k.gesetzt_am is not null then 'gesetzt' else 'unbekannt' end,
    'bordkarten', case when k.sitzt and x.eigene and coalesce(k.landung->>'bordkarten', '') ~ '^[0-9]{1,9}$' then (k.landung->>'bordkarten')::int end,
    'wdh_stufe', case when k.sitzt then k.wdh_stufe end,
    'faellig_am', case when k.sitzt and k.faellig_am is not null then schule.lern_datum(p_l, k.faellig_am) end,
    'wdh_faellig', coalesce(schule.karte_faellig(k), false),
    'wdh_in_lerntagen', case when k.sitzt then schule.karte_wdh_in(k) end,
    'antworten_gesamt', (select count(*)::int from schule.aufgabe a join schule.versuch v on v.aufgabe_id = a.id
                          where a.einheit_id = p_e and a.variante_gruppe = p_lz and v.lernender_id = p_l and coalesce(v.anlauf, 1) <> 2
                            and a.pool in ('uebung', 'test', 'korrektur', 'sicherung') and coalesce(a.typ, '') <> 'knobel'
                            and not (coalesce(v.client_id, '') like 'srv:leer%' or (v.testsitzung_id is not null and v.antwort is null))))
    from (select 1) d
    left join schule.karte_stand k on k.lernender_id = p_l and k.einheit_id = p_e and k.lernziel = p_lz
    cross join lateral (select coalesce(k.gesetzt_am is null and k.landung_art is not null and (k.landung->>'am') is not null
                                        and (k.landung->>'am')::timestamptz = k.sitzt_am, false) eigene) x;
$function$
