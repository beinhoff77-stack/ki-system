CREATE OR REPLACE FUNCTION schule.test_bereit(p_l bigint, p_e bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare e schule.einheit; v_lauf boolean; v_ohne boolean; v_block boolean; v_pf text[]; v_liste text[]; v_je_sa boolean; v_art text; v_offen jsonb; v_ohne_uebung jsonb; v_n int;
begin
  -- FT-A: Flugtest (art blocktest, noch kein abgeschlossener) erst, wenn ALLE Etappen der Einheit (inhalt.etappen dieses Teils, Pflicht und Kür) geschafft sind;
  --       Nachtragstest (Flugtest schon abgeschlossen) erst, wenn alle NEUEN Pflicht-Etappen (lernziel_stand 'offen') geschafft sind.
  --       geschafft = schule.etappe_fertig (sitzt; oder nie gelandet und im Test nachgewiesen/korrigiert/gesichert) – wie „fertig“ in etappen_stand.
  --       Eine nach Wiederholungsfehlern wieder geöffnete Etappe (sitzt = false, sitzt_am gesetzt) ist NICHT geschafft (erst Nachbessern).
  --       Etappen ohne freigegebene, zählende Übungsaufgabe können nicht landen: sie sperren nicht (Liste ohne_uebung).
  select * into e from schule.einheit x where x.id = p_e;
  if e.id is null then return null; end if;
  v_lauf := exists (select 1 from schule.testsitzung t where t.lernender_id = p_l and t.einheit_id = p_e and t.status = 'laeuft');
  v_ohne := coalesce(schule.flug_ohne_test(p_l, p_e), false);
  v_block := exists (select 1 from schule.testsitzung t where t.lernender_id = p_l and t.einheit_id = p_e and t.art = 'blocktest' and t.status = 'abgeschlossen');
  v_pf := coalesce(schule.pflicht_lernziele(p_l, p_e), '{}');
  -- Gegenprüfung 1353: Pflicht/Kür so, wie sie NACH lernziele_anlegen (läuft beim Start zuerst) gälte – ohne zu schreiben. Dieselbe Regel wie dort:
  --   Zeilen für alle Lernziele der Listen (Gruppe/Schulart, lernziele_pflicht, lernziele_vertiefung) fehlen -> neu mit pflicht = in v_pf, Status 'offen';
  --   bestehende Zeilen werden nur bei Einheiten mit Listen je Schulart/Gruppe abgeglichen; sonst bleibt die gespeicherte Pflicht.
  v_je_sa := jsonb_typeof(e.inhalt#>'{bewertung,pflicht_je_schulart}') = 'object' and e.inhalt#>'{bewertung,pflicht_je_schulart}' <> '{}'::jsonb;
  v_liste := array(select distinct x from (select unnest(v_pf) x
                                           union all select jsonb_array_elements_text(coalesce(e.inhalt#>'{bewertung,lernziele_pflicht}', '[]'::jsonb))
                                           union all select jsonb_array_elements_text(coalesce(e.inhalt#>'{bewertung,lernziele_vertiefung}', '[]'::jsonb))) y);
  with eff as (select coalesce(s.lernziel, li.lz) lz,
                      case when s.lernziel is null then li.lz = any(v_pf) when v_je_sa and li.lz is not null then li.lz = any(v_pf) else s.pflicht end pflicht,
                      coalesce(s.status, 'offen') status, s.status status_gespeichert
                 from (select * from schule.lernziel_stand x where x.lernender_id = p_l and x.einheit_id = p_e) s
                 full join (select unnest(v_liste) lz) li on li.lz = s.lernziel),
  et as (select o.x->>'lernziel' lz, coalesce(nullif(o.x->>'titel', ''), o.x->>'lernziel') titel, o.nr
                from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality o(x, nr) where coalesce(o.x->>'lernziel', '') <> ''),
  z as (select et.lz, et.titel, et.nr,
               exists (select 1 from schule.aufgabe a where a.einheit_id = p_e and a.variante_gruppe = et.lz and a.pool = 'uebung' and a.freigegeben
                         and schule.aufgabe_zaehlt(a)) uebbar,
               coalesce(s.pflicht, false) pflicht, coalesce(s.status, 'offen') status,
               coalesce(schule.etappe_fertig(k, s.status_gespeichert), false) fertig, not coalesce(k.sitzt, false) and k.sitzt_am is not null wieder_offen
          from et
          left join eff s on s.lz = et.lz
          left join schule.karte_stand k on k.lernender_id = p_l and k.einheit_id = p_e and k.lernziel = et.lz),
  w as (select z.* from z where case when v_block then z.pflicht and z.status = 'offen' else true end)
  select count(*),   -- Gegenprüfung 1351: alle Kandidaten zählen für die Testart (auch ohne Übung), wie der Start
         coalesce(jsonb_agg(jsonb_build_object('lernziel', w.lz, 'titel', w.titel, 'pflicht', w.pflicht, 'wieder_offen', w.wieder_offen) order by w.nr)
                    filter (where w.uebbar and not w.fertig), '[]'::jsonb),
         coalesce(jsonb_agg(w.lz order by w.nr) filter (where not w.uebbar), '[]'::jsonb)
    into v_n, v_offen, v_ohne_uebung from w;
  -- Testart GENAU wie test_starten_intern: kein abgeschlossener Flugtest -> Flugtest; sonst Nachtragstest, sobald es (nach dem Pflicht-Abgleich) eine
  -- offene Pflicht-Zeile gibt – auch für Lernziele außerhalb des Katalogs; sonst keiner (Start: „schon abgeschlossen“)
  v_art := case when not v_block then 'blocktest'
                when v_n > 0 or exists (select 1 from schule.lernziel_stand x where x.lernender_id = p_l and x.einheit_id = p_e and x.status = 'offen'
                                          and case when v_je_sa and x.lernziel = any(v_liste) then x.lernziel = any(v_pf) else x.pflicht end)
                             or exists (select 1 from unnest(v_liste) li(lz) where li.lz = any(v_pf)
                                          and not exists (select 1 from schule.lernziel_stand x where x.lernender_id = p_l and x.einheit_id = p_e and x.lernziel = li.lz))
                  then 'nachtrag' end;
  return jsonb_build_object('test_bereit', not v_lauf and not v_ohne and v_art is not null and jsonb_array_length(v_offen) = 0,
    'test_art', v_art, 'laeuft', v_lauf, 'ohne_test', v_ohne, 'blocktest_fertig', v_block, 'offene_etappen', v_offen, 'ohne_uebung', v_ohne_uebung);
end $function$
