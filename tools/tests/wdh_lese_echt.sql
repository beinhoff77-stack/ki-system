-- ECHTE Funktionstexte (pg_get_functiondef, Stand 17.12.2026 aus der Datenbank, nur gelesen) als Fixture fuer tools/tests/wdh_lese_test.py (Lese-Weg der Wiederholung und der Misch-Ausgabe).
-- Der Test prueft jeden Text gegen seinen md5 aus der Datenbank (Tabelle MD5 im Test). Nichts hier ist erfunden; Abweichung = Test bricht ab.
-- @@ schule.aufgabe_anzeige(schule.aufgabe,boolean)
CREATE OR REPLACE FUNCTION schule.aufgabe_anzeige(a schule.aufgabe, p_mit_tipp boolean)
 RETURNS jsonb
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  select jsonb_strip_nulls(jsonb_build_object('id', a.id, 'lernziel', a.variante_gruppe, 'stufe', a.stufe, 'antworttyp', a.antworttyp,
    'frage', a.frage, 'antworten', a.antworten, 'einheit', a.loesung->>'einheit',
    'tipp', case when p_mit_tipp then a.tipp end, 'typ', a.typ, 'form', a.form, 'zaehlt', a.zaehlt, 'bonus', case when a.pool = 'bonus' then true end));
$function$

-- @@ schule.cockpit_bearbeitungen(bigint,date)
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
$function$

-- @@ schule.cockpit_besprochen_stand(bigint)
CREATE OR REPLACE FUNCTION schule.cockpit_besprochen_stand(p_l bigint)
 RETURNS TABLE(einheit_id bigint, lernziel text, besprechung_id bigint, besprochen_am timestamp with time zone, stufe smallint, neue_aufgabe_id bigint, anzahl integer, np jsonb, neuer_fehler boolean, fehler_aufgaben bigint[])
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- je Etappe der LETZTE Vermerk „Besprochen“ (nicht entfernt) mit Nachprüfung und ob seither ein neuer endgültiger Fehler kam
  with x as (select distinct on (e.einheit_id, e.lernziel) e.einheit_id, e.lernziel, e.besprechung_id, e.besprochen_am, e.stufe, e.neue_aufgabe_id, e.fehler_aufgaben,
                    (select count(*)::int from schule.cockpit_besprechung_etappe y where y.lernender_id = p_l and y.einheit_id = e.einheit_id
                        and y.lernziel = e.lernziel and y.besprochen_am is not null and y.entfernt_am is null) anzahl
               from schule.cockpit_besprechung_etappe e
              where e.lernender_id = p_l and e.besprochen_am is not null and e.entfernt_am is null
              order by e.einheit_id, e.lernziel, e.besprochen_am desc, e.id desc)
  select x.einheit_id, x.lernziel, x.besprechung_id, x.besprochen_am, x.stufe, x.neue_aufgabe_id, x.anzahl,
         schule.cockpit_nachpruefung(p_l, x.einheit_id, x.lernziel, x.besprochen_am, x.stufe, array_remove(x.fehler_aufgaben || x.neue_aufgabe_id, null)),
         exists (select 1 from schule.cockpit_bearbeitungen(p_l, schule.lern_datum(p_l, x.besprochen_am)) b
                  where b.einheit_id = x.einheit_id and b.lernziel = x.lernziel and b.falsch and b.am > x.besprochen_am),
         x.fehler_aufgaben
    from x;
$function$

-- @@ schule.cockpit_nachpruefung(bigint,bigint,text,timestamp with time zone,smallint,bigint[])
CREATE OR REPLACE FUNCTION schule.cockpit_nachpruefung(p_l bigint, p_e bigint, p_lz text, p_seit timestamp with time zone, p_stufe smallint, p_ohne bigint[])
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- Nachprüfung einer besprochenen Etappe (rechnet aus den Antworten, schreibt nichts). Gezählt werden nach „Besprochen“, in der Reihenfolge, in der
-- Antworten endgültig werden, Erstantworten (1. Anlauf bzw. Testantwort, nie der 2. Anlauf) auf ANDERE Aufgaben derselben Etappe aus der Menge
-- schule.cockpit_np_aufgabe (p_ohne = Fehler-Aufgaben der Besprechung und Neue Aufgabe) – jede Stufe, gleich über welchen Weg. p_stufe nur mitgegeben.
-- Gegenprüfung 1372:
--   - Wertung = Erstwert beim Eintragen (schule.cockpit_np_erstwert), nicht der heutige Stand der Zeile;
--   - Testantworten erst, wenn die Testsitzung abgeschlossen ist; Zeitpunkt und Lerntag = Abschluss der Sitzung (laufende Tests zählen nicht);
--   - Antwort mit Tipp wird ausgelassen (zählt weder richtig noch falsch);
--   - Gegenprüfung 1374: Zeit = Ereigniszeit des Erstwerts (nach dem Eintragen genommen, nicht Transaktionsbeginn); leere Server-Zeilen unbeantworteter
--     Testaufgaben (srv:leer, ohne antwort) werden ausgelassen – weder gezählt noch falsch noch „heute“.
-- Je Lerntag höchstens eine, jede Aufgabe einmal. Ergebnis, sobald es feststeht: cockpit_nachpruefung_richtig richtige -> bestanden; so viele falsche,
-- dass das nicht mehr erreichbar ist -> nicht_bestanden; sonst offen (überfällig nach cockpit_nachpruefung_lerntage). zu_wenige_aufgaben: „bestanden“ mit
-- den übrigen Aufgaben nicht mehr erreichbar – bleibt offen, nie stillschweigend bestanden.
-- EINST-NP: Anzahl, nötige Richtige und Frist stehen je Etappenzeile (beim Besprechen festgehalten); ist die Zeile leer, gilt die Regel. Lerntage-Zählung wie die NP-RUNDE-Hülle.
declare v_soll int; v_frist int; v_rl int; v_ab date := schule.np_runde_ab();
  v_noetig int; v_falsch_max int; r record; v_tage date[] := '{}'; v_aufg bigint[] := '{}'; v_ant jsonb := '[]'::jsonb; v_ok int := 0; v_n int := 0;
  v_verf int; v_lt int; v_status text := 'offen'; v_ende timestamptz; v_heute date := schule.heute_tag(p_l); v_heute_n int := 0; v_tipp int := 0;
begin
  select coalesce(e.np_anzahl, schule.wd_regel('cockpit_nachpruefung_anzahl', 3)), coalesce(e.np_richtig, schule.wd_regel('cockpit_nachpruefung_richtig', 2)),
         coalesce(e.np_lerntage, schule.wd_regel('cockpit_nachpruefung_lerntage', 10)) into v_soll, v_rl, v_frist
    from (select 1) o left join lateral (select b.np_anzahl, b.np_richtig, b.np_lerntage from schule.cockpit_besprechung_etappe b where b.lernender_id = p_l and b.einheit_id = p_e
      and b.lernziel = p_lz and b.besprochen_am = p_seit order by (b.entfernt_am is null) desc, b.id desc limit 1) e on true;
  v_noetig := least(greatest(v_rl, 1), v_soll);
  v_falsch_max := v_soll - v_noetig + 1;   -- so viele falsche: „bestanden“ nicht mehr erreichbar
  select count(*)::int into v_verf from schule.aufgabe x
   where x.einheit_id = p_e and x.variante_gruppe = p_lz and schule.cockpit_np_aufgabe(x, p_ohne);
  for r in select v.id, v.aufgabe_id, w.zeit, schule.lern_datum(p_l, w.zeit) tag, w.richtig, w.hilfe, v.testsitzung_id is not null test
             from schule.versuch v join schule.aufgabe x on x.id = v.aufgabe_id
             join schule.cockpit_np_erstwert ew on ew.versuch_id = v.id      -- 1378: nur Antworten mit Erstwert (Zeilen von vor dem Einspielen zählen nie)
             left join schule.testsitzung t on t.id = v.testsitzung_id
             cross join lateral (select case when v.testsitzung_id is null then ew.am else t.abgeschlossen_am end zeit,
                                        ew.richtig, coalesce(ew.hilfe, 0) hilfe, coalesce(ew.anlauf, 1) anlauf, ew.am, ew.leer) w
            where v.lernender_id = p_l and x.einheit_id = p_e and x.variante_gruppe = p_lz and w.am > p_seit and w.anlauf <> 2 and not w.leer
              and schule.cockpit_np_aufgabe(x, p_ohne)
              and (v.testsitzung_id is null or (t.status = 'abgeschlossen' and t.abgeschlossen_am is not null))
            order by w.zeit, v.id loop
    exit when v_status <> 'offen';
    if r.hilfe > 0 then v_tipp := v_tipp + 1; continue; end if;   -- mit Tipp: ausgelassen
    continue when r.tag = any(v_tage) or r.aufgabe_id = any(v_aufg);
    v_tage := v_tage || r.tag; v_aufg := v_aufg || r.aufgabe_id; v_n := v_n + 1;
    if r.richtig then v_ok := v_ok + 1; end if;
    if r.tag = v_heute then v_heute_n := v_heute_n + 1; end if;
    v_ant := v_ant || jsonb_build_object('versuch_id', r.id, 'aufgabe_id', r.aufgabe_id, 'tag', r.tag, 'richtig', r.richtig, 'test', r.test);
    if v_ok >= v_noetig then v_status := 'bestanden'; v_ende := r.zeit;
    elsif v_n - v_ok >= v_falsch_max then v_status := 'nicht_bestanden'; v_ende := r.zeit; end if;
  end loop;
  select count(*)::int into v_lt from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik'
     and (case when v_ab is null then d.datum >= schule.lern_datum(p_l, p_seit) else d.datum > greatest(schule.lern_datum(p_l, p_seit), v_ab) end) and d.datum <= v_heute;
  return jsonb_build_object('soll', v_soll, 'richtig_noetig', v_noetig, 'falsch_grenze', v_falsch_max, 'gezaehlt', v_n, 'richtig', v_ok, 'falsch', v_n - v_ok,
           'status', v_status, 'entschieden_am', v_ende, 'fehlerstufe', p_stufe, 'frist_lerntage', v_frist, 'lerntage_seit', v_lt,
           'ueberfaellig', v_status = 'offen' and v_lt > v_frist, 'heute', v_heute_n, 'antworten', v_ant, 'mit_tipp_ausgelassen', v_tipp,
           'aufgaben_verfuegbar', v_verf, 'zu_wenige_aufgaben', v_status = 'offen' and greatest(v_verf - v_n, 0) < v_noetig - v_ok);
end $function$

-- @@ schule.cockpit_np_aufgabe(schule.aufgabe,bigint[])
CREATE OR REPLACE FUNCTION schule.cockpit_np_aufgabe(a schule.aufgabe, p_ohne bigint[])
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  -- Gegenprüfung 1372: EINE Aufgabenmenge für Wertung und Auswahl der Nachprüfung: freigegeben, zählend (zaehlt nicht 'nein'), Übung/Test/Korrektur/
  -- Sicherung, keine Knobelaufgabe, nicht in p_ohne (Fehler-Aufgaben der Besprechung und Neue Aufgabe). Die Auswahl verlangt zusätzlich Übung, Stufe 2/3.
  select a.freigegeben and schule.aufgabe_zaehlt(a) and a.pool in ('uebung', 'test', 'korrektur', 'sicherung') and coalesce(a.typ, '') <> 'knobel'
         and not (a.id = any(coalesce(p_ohne, '{}')));
$function$

-- @@ schule.cockpit_np_karten(bigint,bigint)
CREATE OR REPLACE FUNCTION schule.cockpit_np_karten(p_l bigint, p_einheit bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  select case when schule.wd_regel('cockpit_np_runde', 0) = 1 then '[]'::jsonb else schule.cockpit_np_karten_np0(p_l, p_einheit) end;
$function$

-- @@ schule.cockpit_np_karten_np0(bigint,bigint)
CREATE OR REPLACE FUNCTION schule.cockpit_np_karten_np0(p_l bigint, p_einheit bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- Nachprüfungskarten für mischkarten (Vorrang vor allen übrigen Mischkarten): je offener Nachprüfung höchstens EINE Karte, nur gelandete Etappen.
  -- Tagesbudget (Gegenprüfung 1372) je Kind und Lerntag: höchstens cockpit_nachpruefung_je_lerntag Etappen, gezählt aus dem Ausgabe-Log
  -- schule.cockpit_np_ausgabe (jede heute ausgegebene Nachprüfungskarte, auch verfallen, eingelöst oder aus einem anderen Flug) und den heute gezählten
  -- Nachprüfungsantworten aller besprochenen Etappen (auch heute abgeschlossener). Je Etappe und Lerntag höchstens eine: nicht, wenn die Etappe heute im
  -- Budget steht, heute schon dran war oder eine gültige offene Mischkarte hat (dieser Flug, jünger als 24 Stunden – Nachtrag 03.12.).
  -- Aufgabe: Übung, Stufe 2/3 (als Mischkarte zulässig) aus der Menge schule.cockpit_np_aufgabe, nicht schon gezählt; Reihenfolge: Stufe >= Fehlerstufe,
  -- ungesehene, niedrigere Stufe. Format wie mischkarten_waehlen, dazu nachpruefung: true.
  with bs as (select s.* from schule.cockpit_besprochen_stand(p_l) s),
  o as (select bs.* from bs where bs.np->>'status' = 'offen'),
  hd as (select schule.heute_tag(p_l) d),
  heute_et as (select n.einheit_id, n.lernziel from schule.cockpit_np_ausgabe n, hd where n.lernender_id = p_l and n.tag = hd.d
               union
               select bs.einheit_id, bs.lernziel from bs, hd where exists (select 1 from jsonb_array_elements(bs.np->'antworten') g where (g->>'tag')::date = hd.d)),
  k as (
    select o.besprochen_am, o.einheit_id, o.lernziel, a.id aufgabe_id,
           schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', o.einheit_id,
             'quelle', case when o.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 'kontinent' else 'aelter' end,
             'faellig', coalesce(schule.karte_faellig(ks), false), 'stadt', b.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = o.lernziel limit 1),
             'nachpruefung', true) j
      from o join schule.karte_stand ks on ks.lernender_id = p_l and ks.einheit_id = o.einheit_id and ks.lernziel = o.lernziel and ks.sitzt
      join schule.einheit e on e.id = o.einheit_id join schule.block b on b.id = e.block_id
      cross join lateral (select a.* from schule.aufgabe a
                           where a.einheit_id = o.einheit_id and a.variante_gruppe = o.lernziel and a.pool = 'uebung' and a.stufe in (2, 3)
                             and schule.cockpit_np_aufgabe(a, array_remove(o.fehler_aufgaben || o.neue_aufgabe_id, null))
                             and not exists (select 1 from jsonb_array_elements(o.np->'antworten') g where (g->>'aufgabe_id')::bigint = a.id)   -- schon gezählt
                           order by a.stufe < o.stufe, exists (select 1 from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id), a.stufe, a.id limit 1) a
     where e.status in ('geprueft', 'freigegeben')
       and not exists (select 1 from heute_et h where h.einheit_id = o.einheit_id and h.lernziel = o.lernziel)
       and not schule.etappe_heute_beantwortet(p_l, o.einheit_id, o.lernziel)
       and not exists (select 1 from schule.misch_ausgabe m join schule.aufgabe a2 on a2.id = m.aufgabe_id
                        where m.lernender_id = p_l and m.eingeloest_am is null and m.verfallen_am is null and a2.einheit_id = o.einheit_id and a2.variante_gruppe = o.lernziel
                          and m.einheit_id is not distinct from p_einheit and m.ausgegeben_am >= now() - interval '24 hours'))
  select coalesce(jsonb_agg(q.j order by q.besprochen_am, q.einheit_id, q.lernziel), '[]'::jsonb)
    from (select k.* from k order by k.besprochen_am, k.einheit_id, k.lernziel
           limit greatest(schule.wd_regel('cockpit_nachpruefung_je_lerntag', 3) - (select count(*) from heute_et), 0)) q;
$function$

-- @@ schule.cockpit_zahlendreher(jsonb,jsonb)
CREATE OR REPLACE FUNCTION schule.cockpit_zahlendreher(p_antwort jsonb, p_loesung jsonb)
 RETURNS boolean
 LANGUAGE sql
 IMMUTABLE
 SET search_path TO ''
AS $function$
  -- Zahlendreher: dieselben Ziffern (mindestens zwei) in anderer Reihenfolge als die Lösung
  select coalesce(length(x.a) >= 2 and x.a <> x.l
           and (select string_agg(c, '' order by c) from regexp_split_to_table(x.a, '') c) = (select string_agg(c, '' order by c) from regexp_split_to_table(x.l, '') c), false)
    from (select regexp_replace(coalesce(p_antwort->>'wert', case when jsonb_typeof(p_antwort) in ('string', 'number') then p_antwort #>> '{}' end, ''), '[^0-9]', '', 'g') a,
                 regexp_replace(coalesce(p_loesung->>'wert', case when jsonb_typeof(p_loesung) in ('string', 'number') then p_loesung #>> '{}' end, ''), '[^0-9]', '', 'g') l) x;
$function$

-- @@ schule.etappe_heute_beantwortet(bigint,bigint,text)
CREATE OR REPLACE FUNCTION schule.etappe_heute_beantwortet(p_l bigint, p_e bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
                  where v.lernender_id = p_l and a.einheit_id = p_e and a.variante_gruppe = p_lz and schule.lern_datum(p_l, v.am) = schule.heute_tag(p_l));
$function$

-- @@ schule.fehler_endgueltig_am(schule.versuch)
CREATE OR REPLACE FUNCTION schule.fehler_endgueltig_am(v schule.versuch)
 RETURNS timestamp with time zone
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
begin
  if v.richtig then return null; end if;
  if v.testsitzung_id is not null then return v.am; end if;                       -- falsche Testantwort
  if schule.versuch_wertung(v) <> 'falsch' then return null; end if;              -- neutral, ersetzt, offen
  if coalesce(v.anlauf, 0) <> 1 then return v.am; end if;                         -- 2. Anlauf oder ohne zweite Chance: sofort endgültig
  return least(v.am + interval '30 minutes',                                       -- 1. Anlauf: nach 30 Minuten oder beim Weitergehen
               (select min(n.am) from schule.versuch n where n.lernender_id = v.lernender_id and n.testsitzung_id is null and n.id <> v.id
                   and (n.am, n.id) > (v.am, v.id) and not (n.aufgabe_id = v.aufgabe_id and n.anlauf = 2)));
end $function$

-- @@ schule.fehlerkarte_ab(bigint)
CREATE OR REPLACE FUNCTION schule.fehlerkarte_ab(p_l bigint)
 RETURNS date
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select min(q.datum) from (select t.datum from schule.lerntag t where t.lernender_id = p_l and t.fach = 'Mathematik' and t.datum < schule.heute_tag(p_l)
                                              order by t.datum desc limit greatest(schule.fehlerkarte_regel('fehlerkarten_pause_lerntage', 2), 0)) q), schule.heute_tag(p_l));
$function$

-- @@ schule.fehlerkarte_an(bigint)
CREATE OR REPLACE FUNCTION schule.fehlerkarte_an(p_l bigint)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case schule.fehlerkarte_regel('fehlerkarten_an', 0)
           when 1 then true
           when 2 then coalesce((select l.ist_test from schule.lernender l where l.id = p_l), false)
           else false end;
$function$

-- @@ schule.fehlerkarte_faellig(bigint,bigint,timestamp with time zone)
CREATE OR REPLACE FUNCTION schule.fehlerkarte_faellig(p_l bigint, p_a bigint, p_zuletzt timestamp with time zone)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(case when p_zuletzt is null or not schule.fehlerkarte_an(p_l) then false               -- Schalter aus: sofort false (kein weiterer Zugriff)
                       when schule.lern_datum(p_l, p_zuletzt) >= schule.fehlerkarte_ab(p_l) then false    -- Wartezeit noch nicht vorbei
                       when exists (select 1 from schule.aufgabe a where a.id = p_a and a.form = 'lueckenweg') then false
                       else schule.fehlerkarte_serie(p_l, p_a) between 1 and schule.fehlerkarte_regel('fehlerkarten_max', 3) end, false);
$function$

-- @@ schule.fehlerkarte_regel(text,integer)
CREATE OR REPLACE FUNCTION schule.fehlerkarte_regel(p text, p_std integer)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select case when length(r.wert #>> '{}') between 1 and 3 and ((r.wert #>> '{}') collate "C") !~ '[^0-9]' then (r.wert #>> '{}')::int end
                     from schule.regel r where r.schluessel = p), p_std);
$function$

-- @@ schule.fehlerkarte_serie(bigint,bigint)
CREATE OR REPLACE FUNCTION schule.fehlerkarte_serie(p_l bigint, p_a bigint)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with x as (select v.id, v.am, coalesce(v.richtig, false) and coalesce(v.hilfe, 0) = 0 selbst from schule.versuch v
              where v.lernender_id = p_l and v.aufgabe_id = p_a and v.testsitzung_id is null and coalesce(v.anlauf, 1) <> 2),
  s as (select x.am, x.id from x where x.selbst order by x.am desc, x.id desc limit 1)
  select count(*)::int from x where not x.selbst and (not exists (select 1 from s) or (x.am, x.id) > (select s.am, s.id from s));
$function$

-- @@ schule.misch_takt(bigint)
CREATE OR REPLACE FUNCTION schule.misch_takt(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with f as (select count(*)::int n from schule.karte_stand k where k.lernender_id = p_l and schule.karte_faellig(k)),
  r as (select w.ziel from schule.wdh_runde w where w.lernender_id = p_l and w.tag = schule.heute_tag(p_l)),
  o as (select count(*)::int n from schule.wdh_runde_etappe x
          join schule.karte_stand k on k.lernender_id = x.lernender_id and k.einheit_id = x.einheit_id and k.lernziel = x.lernziel
         where x.lernender_id = p_l and x.tag = schule.heute_tag(p_l) and x.bearbeitet_am is null and schule.karte_faellig(k)),
  u as (select f.n faellig, case when exists (select 1 from r) then (select o.n from o) else schule.wdh_runde_groesse(p_l, f.n) end im_checkin,
               coalesce((select l.klasse from schule.lernender l where l.id = p_l), 99) <= 6 klein from f),
  s as (select u.*, u.faellig - u.im_checkin > schule.wd_regel('misch_stau_ab', 0) stau from u)
  select jsonb_build_object('stau', s.stau, 'faellig', s.faellig, 'im_checkin', s.im_checkin, 'ueberhang', greatest(s.faellig - s.im_checkin, 0),
           'jede', case when s.stau then schule.wd_regel('misch_jede_stau', 3) when s.klein then schule.wd_regel('misch_jede_bis_kl6', 6)
                        else schule.wd_regel('misch_jede', 4) end,
           'ab', case when s.stau then schule.wd_regel('misch_ab_stau', 0) else schule.wd_regel('misch_ab_gelandet', 3) end)
    from s;
$function$

-- @@ schule.np_runde_ab()
CREATE OR REPLACE FUNCTION schule.np_runde_ab()
 RETURNS date
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$ select (select (r.wert #>> '{}')::date from schule.regel r where r.schluessel = 'cockpit_np_runde_ab') $function$

-- @@ schule.mischkarten(bigint,bigint,integer)
CREATE OR REPLACE FUNCTION schule.mischkarten(p_lernender bigint, p_einheit bigint, p_anzahl integer DEFAULT 8)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
declare v_lz text; v_ids bigint[] := '{}'; v_neu jsonb; v_x jsonb; v_etappen text[] := '{}'; v_test boolean; v_takt jsonb;
  v_np jsonb := '[]'::jsonb; v_np_et text[] := '{}'; v_mid bigint;   -- COCKPIT-S2: Nachprüfungskarten (nur wenn es besprochene Etappen gibt)
begin
  select coalesce(l.ist_test, false) into v_test from schule.lernender l where l.id = p_lernender;
  -- 1. verfallen markieren: anderer Flug, älter als 24 Stunden, oder nicht mehr gültig
  update schule.misch_ausgabe m set verfallen_am = now()
   where m.lernender_id = p_lernender and m.eingeloest_am is null and m.verfallen_am is null
     and (m.einheit_id is distinct from p_einheit or m.ausgegeben_am < now() - interval '24 hours'
          or schule.lern_datum(p_lernender, m.ausgegeben_am) < schule.heute_tag(p_lernender) -- WD-6: Ausgabe von einem früheren Lerntag (heute ist anderes fällig)
          or exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = m.aufgabe_id and (not schule.fehlerkarte_an(p_lernender) or v.am >= m.ausgegeben_am)) -- WD-S 3: schon beantwortet; FB-S: bei eingeschalteten Fehler-Bordkarten nur seit der Ausgabe
          or exists (select 1 from schule.aufgabe a where a.id = m.aufgabe_id and schule.etappe_heute_beantwortet(p_lernender, a.einheit_id, a.variante_gruppe)) -- WD-S 3: Etappe heute schon dran
          or not exists (select 1 from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
                          join schule.karte_stand k on k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe and k.sitzt
                          where a.id = m.aufgabe_id and a.pool = 'uebung' and a.stufe in (2, 3) and a.freigegeben
                            and (e.status in ('geprueft', 'freigegeben') or (e.status = 'entwurf' and v_test))));
  -- 2. dieselben Karten wieder ausgeben (je Etappe höchstens eine, älteste Ausgabe zuerst)
  select coalesce(array_agg(q.aufgabe_id order by q.ausgegeben_am, q.id), '{}'), coalesce(array_agg(q.etappe order by q.ausgegeben_am, q.id), '{}')
    into v_ids, v_etappen
    from (select distinct on (a.einheit_id, a.variante_gruppe) m.id, m.aufgabe_id, m.ausgegeben_am, a.einheit_id || '/' || a.variante_gruppe etappe
            from schule.misch_ausgabe m join schule.aufgabe a on a.id = m.aufgabe_id
           where m.lernender_id = p_lernender and m.einheit_id = p_einheit and m.eingeloest_am is null and m.verfallen_am is null
           order by a.einheit_id, a.variante_gruppe, m.ausgegeben_am, m.id) q;
  if cardinality(v_ids) > p_anzahl then v_ids := v_ids[1:p_anzahl]; end if;
  -- 3. auffüllen, wenn weniger als gewünscht offen sind – nur aus Etappen, die noch keine offene Karte haben
  if cardinality(v_ids) < p_anzahl then
    -- COCKPIT-S2: Nachprüfungskarten mit Vorrang vor allen übrigen Mischkarten; ohne besprochene Etappe bleibt alles wie bisher
    if exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = p_lernender and x.besprochen_am is not null and x.entfernt_am is null) then
      -- Gegenprüfung 1374: Budget prüfen und Log schreiben nur mit der Reservierungs-Sperre je Kind; läuft gleichzeitig ein anderer Abruf desselben
      -- Kindes, gibt dieser Abruf keine Nachprüfungskarte aus (kein Warten, keine neue Sperrfolge)
      if pg_try_advisory_xact_lock(hashtext('schule.cockpit_np_ausgabe'), p_lernender::int) then
        v_np := schule.cockpit_np_karten(p_lernender, p_einheit);
      end if;
    end if;
    v_neu := v_np || schule.mischkarten_waehlen(p_lernender, p_einheit, 50);
    select et.x->>'lernziel' into v_lz from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality et(x, nr)
     where e.id = p_einheit and not exists (select 1 from schule.karte_stand k where k.lernender_id = p_lernender and k.einheit_id = e.id and k.lernziel = et.x->>'lernziel' and k.sitzt)
     order by et.nr limit 1;
    for v_x in select y.j from jsonb_array_elements(v_neu) with ordinality y(j, nr) order by y.nr loop
      exit when cardinality(v_ids) >= p_anzahl;
      continue when (v_x->>'id')::bigint = any(v_ids)
        or ((v_x->>'einheit_id') || '/' || (select a.variante_gruppe from schule.aufgabe a where a.id = (v_x->>'id')::bigint)) = any(v_etappen);
      v_ids := v_ids || (v_x->>'id')::bigint;
      v_etappen := v_etappen || ((v_x->>'einheit_id') || '/' || (select a.variante_gruppe from schule.aufgabe a where a.id = (v_x->>'id')::bigint));
      insert into schule.misch_ausgabe(lernender_id, aufgabe_id, einheit_id, lernziel) values (p_lernender, (v_x->>'id')::bigint, p_einheit, v_lz)
      on conflict (lernender_id, aufgabe_id) where eingeloest_am is null
      do update set ausgegeben_am = now(), verfallen_am = null, einheit_id = excluded.einheit_id, lernziel = excluded.lernziel
      returning id into v_mid;
      -- COCKPIT-S2 (Gegenprüfung 1372): ausgegebene Nachprüfungskarte ins Log – Grundlage für Kennzeichnung und Tagesbudget je Kind und Etappe
      if (v_x->>'nachpruefung')::boolean is true then
        insert into schule.cockpit_np_ausgabe (lernender_id, einheit_id, lernziel, aufgabe_id, misch_ausgabe_id, tag)
        values (p_lernender, (v_x->>'einheit_id')::bigint, (select a.variante_gruppe from schule.aufgabe a where a.id = (v_x->>'id')::bigint), (v_x->>'id')::bigint,
                v_mid, schule.heute_tag(p_lernender));
      end if;
    end loop;
  end if;
  -- 4. Antwort (Anzeige der Bordkarte + einheit_id, quelle, stadt, etappe) in VERBINDLICHER Reihenfolge (WD-6): fällige zuerst, die am längsten fälligen
  --    zuerst (faellig_am, Stufe, Etappe – wie mischkarten_waehlen), danach dieser Flug, dieser Kontinent, älter. Je Karte: rang (1..n), faellig und der Takt
  --    dieses Abrufs (misch_jede, misch_ab, stau aus schule.misch_takt). Die App nimmt die Karten in der Reihenfolge von rang.
  v_takt := schule.misch_takt(p_lernender);
  if exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = p_lernender and x.besprochen_am is not null and x.entfernt_am is null) then
    v_np_et := array(select s.einheit_id || '/' || s.lernziel from schule.cockpit_besprochen_stand(p_lernender) s where s.np->>'status' = 'offen');
  end if;
  return (select coalesce(jsonb_agg(z.j || jsonb_build_object('rang', z.pos, 'faellig', z.f_ja, 'misch_jede', v_takt->'jede', 'misch_ab', v_takt->'ab',
                                                              'stau', v_takt->'stau')
                                     || case when z.np then jsonb_build_object('nachpruefung', true) else '{}'::jsonb end order by z.pos), '[]'::jsonb) from (
    select y.*, row_number() over (order by y.vorrang, y.f_am nulls first, y.f_stufe, y.f_e, y.f_lz, y.rang, y.nr) pos from (
    select schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', a.einheit_id,
             'quelle', case when a.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 'kontinent' else 'aelter' end,
             'stadt', b.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = a.variante_gruppe limit 1)) j,
           case when a.einheit_id = p_einheit then 1 when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 2 else 3 end rang,
           u.nr, case when np.ja then -1 when f.ja then 0 else 1 end vorrang, f.ja f_ja, np.ja np, -- WD-3; COCKPIT-S2: Nachprüfung vor fällig
           case when f.ja then k.faellig_am end f_am, case when f.ja then k.wdh_stufe end f_stufe, case when f.ja then a.einheit_id end f_e, case when f.ja then a.variante_gruppe end f_lz
      from unnest(v_ids) with ordinality u(id, nr) join schule.aufgabe a on a.id = u.id join schule.einheit e on e.id = a.einheit_id join schule.block b on b.id = e.block_id
      left join schule.karte_stand k on k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
      cross join lateral (select k.lernender_id is not null and coalesce(schule.karte_faellig(k), false) ja) f
      -- Gegenprüfung 1372: Nachprüfung NUR für die tatsächlich als Nachprüfungskarte ausgegebene Aufgabe (Log, diese Ausgabe) einer noch offenen Nachprüfung
      cross join lateral (select (a.einheit_id || '/' || a.variante_gruppe) = any(v_np_et)
                                 and exists (select 1 from schule.cockpit_np_ausgabe n join schule.misch_ausgabe m on m.id = n.misch_ausgabe_id
                                              where n.lernender_id = p_lernender and n.aufgabe_id = a.id and m.eingeloest_am is null and m.verfallen_am is null
                                                and n.am >= m.ausgegeben_am) ja) np) y) z);
end $function$

-- @@ schule.mischkarten_waehlen(bigint,bigint,integer)
CREATE OR REPLACE FUNCTION schule.mischkarten_waehlen(p_lernender bigint, p_einheit bigint, p_anzahl integer DEFAULT 8)
 RETURNS jsonb
 LANGUAGE sql
 SET search_path TO ''
AS $function$
  with ich as (select coalesce(ist_test, false) test from schule.lernender where id = p_lernender),
  hier as (select b.kontinent_id from schule.einheit e join schule.block b on b.id = e.block_id where e.id = p_einheit),
  kand as (
    select k.einheit_id, k.lernziel, e.inhalt, b.stadt, schule.karte_faellig(k) faellig, k.faellig_am, k.wdh_stufe, -- WD-3; WD-6: Alter der Fälligkeit
           case when k.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select kontinent_id from hier) then 'kontinent' else 'aelter' end quelle,
           schule.wdh_aufgabe_waehlen(p_lernender, k.einheit_id, k.lernziel, true) aufgabe_id -- WD-S 3: frisch, nie aus den letzten 3 Lerntagen
      from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.block b on b.id = e.block_id
     where k.lernender_id = p_lernender and k.sitzt
       and not schule.etappe_heute_beantwortet(p_lernender, k.einheit_id, k.lernziel) -- WD-S 3: keine Etappe von heute
       and (e.status in ('geprueft', 'freigegeben') or (e.status = 'entwurf' and (select test from ich))))
  select coalesce(jsonb_agg(x.j order by x.vorrang, x.f_am nulls first, x.f_stufe, x.f_e, x.f_lz, x.rang, x.zufall), '[]'::jsonb) from (
    select schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', kand.einheit_id, 'quelle', kand.quelle, 'faellig', kand.faellig, 'stadt', kand.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(kand.inhalt->'etappen') et where et->>'lernziel' = kand.lernziel limit 1)) j,
           case when kand.faellig then 0 else 1 end vorrang, case kand.quelle when 'flug' then 1 when 'kontinent' then 2 else 3 end rang, random() zufall,
           -- WD-6: fällige flugübergreifend, die am längsten fälligen zuerst (faellig_am, Stufe, Etappe – wie wdh_runde_holen); sonst wie bisher
           case when kand.faellig then kand.faellig_am end f_am, case when kand.faellig then kand.wdh_stufe end f_stufe,
           case when kand.faellig then kand.einheit_id end f_e, case when kand.faellig then kand.lernziel end f_lz
      from kand join schule.aufgabe a on a.id = kand.aufgabe_id
     order by vorrang, f_am nulls first, f_stufe, f_e, f_lz, rang, zufall limit p_anzahl) x;
$function$

-- @@ schule.wdh_aufgabe_waehlen(bigint,bigint,text,boolean)
CREATE OR REPLACE FUNCTION schule.wdh_aufgabe_waehlen(p_l bigint, p_e bigint, p_lz text, p_misch boolean)
 RETURNS bigint
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v bigint;
begin
  select r.np_aufgabe_id into v from schule.wdh_runde_etappe r where not p_misch and r.np_aufgabe_id is not null and r.bearbeitet_am is null
     and r.lernender_id = p_l and r.tag = schule.heute_tag(p_l) and r.einheit_id = p_e and r.lernziel = p_lz;
  return coalesce(v, schule.wdh_aufgabe_waehlen_np0(p_l, p_e, p_lz, p_misch));
end $function$

-- @@ schule.wdh_aufgabe_waehlen_np0(bigint,bigint,text,boolean)
CREATE OR REPLACE FUNCTION schule.wdh_aufgabe_waehlen_np0(p_l bigint, p_e bigint, p_lz text, p_misch boolean)
 RETURNS bigint
 LANGUAGE sql
 SET search_path TO ''
AS $function$
  with c as (
    select a.id, coalesce(a.stufe, 2) stufe, (select max(v.am) from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id) zuletzt
      from schule.aufgabe a
     where schule.aufgabe_zaehlt(a) and a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben and (not p_misch or a.stufe in (2, 3)))
  select c.id from c
   where c.zuletzt is null or schule.lern_datum(p_l, c.zuletzt) < schule.wdh_sperre_ab(p_l)
   order by schule.fehlerkarte_faellig(p_l, c.id, c.zuletzt) desc, c.zuletzt nulls first, (c.stufe = 1), random() limit 1;
$function$

-- @@ schule.wdh_runde_groesse(bigint,integer)
CREATE OR REPLACE FUNCTION schule.wdh_runde_groesse(p_l bigint, p_faellig integer)
 RETURNS integer
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select case when p_faellig <= schule.wd_regel('wdh_runde_min', 6) then p_faellig
    else least(case when coalesce((select l.klasse from schule.lernender l where l.id = p_l), 99) <= 6
                    then schule.wd_regel('wdh_runde_max_bis_kl6', 10) else schule.wd_regel('wdh_runde_max', 12) end,
               greatest(schule.wd_regel('wdh_runde_min', 6), ceil(p_faellig::numeric / greatest(schule.wd_regel('wdh_runde_teiler', 5), 1))::int)) end;
$function$

-- @@ schule.wdh_sperre_ab(bigint)
CREATE OR REPLACE FUNCTION schule.wdh_sperre_ab(p_l bigint)
 RETURNS date
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce((select min(q.datum) from (select t.datum from schule.lerntag t where t.lernender_id = p_l and t.fach = 'Mathematik' and t.datum < schule.heute_tag(p_l)
                                              order by t.datum desc limit greatest(schule.wd_regel('wdh_sperre_lerntage', 3) - 1, 0)) q), schule.heute_tag(p_l));
$function$

-- @@ schule.np_runde_ergaenzen(bigint,date)
CREATE OR REPLACE FUNCTION schule.np_runde_ergaenzen(p_l bigint, p_tag date)
 RETURNS integer
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_max int := greatest(schule.wd_regel('cockpit_np_runde_max', 4), 0); v_nr int; v_n int := 0; v_ab date := schule.np_runde_ab(); r record;
begin
  if schule.wd_regel('cockpit_np_runde', 0) <> 1 or v_max = 0
     or not exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = p_l and x.besprochen_am is not null and x.entfernt_am is null) then return 0; end if;
  select coalesce(max(nr), 0) into v_nr from schule.wdh_runde_etappe where lernender_id = p_l and tag = p_tag;
  for r in select s.einheit_id, s.lernziel, a.id aid from (select b.*, row_number() over (order by b.besprochen_am, b.einheit_id, b.lernziel) rn from schule.cockpit_besprochen_stand(p_l) b) s
      join schule.karte_stand k on k.lernender_id = p_l and k.einheit_id = s.einheit_id and k.lernziel = s.lernziel and k.sitzt
      cross join lateral (select x.id from schule.aufgabe x where x.einheit_id = s.einheit_id and x.variante_gruppe = s.lernziel and x.pool = 'uebung' and x.stufe in (2, 3)
                             and schule.cockpit_np_aufgabe(x, array_remove(s.fehler_aufgaben || s.neue_aufgabe_id, null))
                             and not exists (select 1 from jsonb_array_elements(s.np->'antworten') g where (g->>'aufgabe_id')::bigint = x.id)
                             and not exists (select 1 from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = x.id and schule.lern_datum(p_l, v.am) >= schule.wdh_sperre_ab(p_l))
                           order by x.stufe < s.stufe, x.stufe, x.id limit 1) a
     where s.np->>'status' = 'offen' and (s.np->>'heute')::int = 0 and schule.wdh_aufgabe_da(p_l, s.einheit_id, s.lernziel)
       and not exists (select 1 from schule.wdh_runde_etappe y where y.lernender_id = p_l and y.tag = p_tag and y.einheit_id = s.einheit_id and y.lernziel = s.lernziel)
       and not schule.etappe_heute_beantwortet(p_l, s.einheit_id, s.lernziel)
       and 1 + (select count(*) from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik' and d.datum < p_tag
                   and d.datum > greatest(schule.lern_datum(p_l, s.besprochen_am), coalesce(v_ab, '-infinity'::date)))
           >= 1 + (s.rn - 1) % 3 + 2 * least((s.np->>'gezaehlt')::int, 2)
     order by (s.np->>'gezaehlt')::int > 0, s.besprochen_am, s.einheit_id, s.lernziel limit v_max loop
    v_n := v_n + 1;
    insert into schule.wdh_runde_etappe (lernender_id, tag, nr, einheit_id, lernziel, np_aufgabe_id) values (p_l, p_tag, v_nr + v_n, r.einheit_id, r.lernziel, r.aid);
  end loop;
  if v_n > 0 then update schule.wdh_runde set ziel = ziel + v_n, fertig_am = null where lernender_id = p_l and tag = p_tag; end if;
  return v_n;
end $function$

-- @@ schule.wdh_aufgabe_da(bigint,text)
CREATE OR REPLACE FUNCTION schule.wdh_aufgabe_da(p_e bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
                  where schule.aufgabe_zaehlt(a) and a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben and e.status in ('geprueft', 'freigegeben'));
$function$

-- @@ schule.wdh_aufgabe_da(bigint,bigint,text)
CREATE OR REPLACE FUNCTION schule.wdh_aufgabe_da(p_l bigint, p_e bigint, p_lz text)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select exists (select 1 from schule.einheit e where e.id = p_e and e.status in ('geprueft', 'freigegeben'))
     and exists (select 1 from schule.aufgabe a
                  where schule.aufgabe_zaehlt(a) and a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben
                    and not exists (select 1 from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id
                                      and schule.lern_datum(p_l, v.am) >= schule.wdh_sperre_ab(p_l)));
$function$

-- @@ schule.wdh_fehler(schule.karte_stand)
CREATE OR REPLACE FUNCTION schule.wdh_fehler(k schule.karte_stand)
 RETURNS boolean
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  select coalesce(k.wdh_fehler, 0) > 0
      or exists (select 1 from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
                  where v.lernender_id = k.lernender_id and coalesce(v.misch, false) and not v.richtig and v.testsitzung_id is null
                    and coalesce(v.wertung_fest, schule.versuch_wertung(v)) = 'falsch'
                    and a.einheit_id = k.einheit_id and a.variante_gruppe = k.lernziel and v.am >= coalesce(k.wdh_ab, k.sitzt_am, '-infinity'::timestamptz));
$function$

-- @@ schule.wdh_runde_holen(bigint,date)
CREATE OR REPLACE FUNCTION schule.wdh_runde_holen(p_l bigint, p_tag date)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_neu boolean;
begin
  perform schule.wdh_runde_sperre(p_l);
  v_neu := not exists (select 1 from schule.wdh_runde where lernender_id = p_l and tag = p_tag);
  perform schule.wdh_runde_holen_np0(p_l, p_tag);
  if v_neu then perform schule.np_runde_ergaenzen(p_l, p_tag); end if;   -- NP-RUNDE: nur bei neuer Runde, nur mit besprochenen Etappen
end $function$

-- @@ schule.wdh_runde_holen_np0(bigint,date)
CREATE OR REPLACE FUNCTION schule.wdh_runde_holen_np0(p_l bigint, p_tag date)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_faellig int; v_da int; v_ziel int; v_alt int;
begin
  perform schule.wdh_runde_sperre(p_l);   -- WD-5 2: nicht gleichzeitig mit Neuverteilung/Rückweg der Staffel
  if exists (select 1 from schule.wdh_runde where lernender_id = p_l and tag = p_tag) then return; end if;
  if to_regclass('pg_temp.wd3_kand') is null then
    create temp table wd3_kand (einheit_id bigint, lernziel text, fehler boolean, faellig_am timestamptz, wdh_stufe int, da boolean) on commit drop;
  end if;
  truncate wd3_kand;  -- nur die Hilfstabelle dieser Sitzung
  insert into wd3_kand select k.einheit_id, k.lernziel, schule.wdh_fehler(k), k.faellig_am, k.wdh_stufe, schule.wdh_aufgabe_da(p_l, k.einheit_id, k.lernziel)
    from schule.karte_stand k where k.lernender_id = p_l and schule.karte_faellig(k);
  select count(*), count(*) filter (where c.da) into v_faellig, v_da from wd3_kand c;
  v_ziel := least(schule.wdh_runde_groesse(p_l, v_faellig), v_da);
  v_alt := ceil(v_ziel / 3.0)::int;                         -- mindestens ein Drittel für die am längsten fälligen
  insert into schule.wdh_runde (lernender_id, tag, ziel, faellig) values (p_l, p_tag, v_ziel, v_faellig) on conflict do nothing;
  if not found then return; end if;                         -- gleichzeitig von einem anderen Gerät angelegt
  insert into schule.wdh_runde_etappe (lernender_id, tag, nr, einheit_id, lernziel)
  with da as (select * from wd3_kand c where c.da),
  alt as (select d.* from da d order by d.faellig_am nulls first, d.wdh_stufe, d.einheit_id, d.lernziel limit v_alt),
  rest as (select d.* from da d where not exists (select 1 from alt x where x.einheit_id = d.einheit_id and x.lernziel = d.lernziel)
            order by d.fehler desc, d.faellig_am nulls first, d.wdh_stufe, d.einheit_id, d.lernziel limit greatest(v_ziel - v_alt, 0)),
  wahl as (select * from alt union all select * from rest)
  select p_l, p_tag, row_number() over (order by w.fehler desc, w.faellig_am nulls first, w.wdh_stufe, w.einheit_id, w.lernziel), w.einheit_id, w.lernziel from wahl w;
  perform schule.wdh_runde_pruefen(p_l, p_tag);
end $function$

-- @@ schule.wdh_runde_sperre(bigint)
CREATE OR REPLACE FUNCTION schule.wdh_runde_sperre(p_l bigint)
 RETURNS void
 LANGUAGE sql
 SET search_path TO ''
AS $function$ select pg_advisory_xact_lock(hashtext('schule.wdh_runde'), p_l::int); $function$

-- @@ schule.wiederholung_intern(bigint,jsonb,boolean,date)
CREATE OR REPLACE FUNCTION schule.wiederholung_intern(p_l bigint, p_daten jsonb, p_leiter boolean, p_tag date DEFAULT NULL::date)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_l bigint := p_l; v_n int := least(coalesce(nullif(p_daten->>'anzahl', '')::int, 60), 60); v_tag date := coalesce(p_tag, schule.heute_tag(p_l));
  v_test boolean; v_erg jsonb; v_faellig int; v_r schule.wdh_runde; v_offen int;
begin
  select ist_test into v_test from schule.lernender where id = v_l;
  perform schule.wdh_runde_holen(v_l, v_tag);
  v_offen := schule.wdh_runde_pruefen(v_l, v_tag);
  select * into v_r from schule.wdh_runde where lernender_id = v_l and tag = v_tag;
  select count(*) into v_faellig from schule.karte_stand k where k.lernender_id = v_l and schule.karte_faellig(k);
  select coalesce(jsonb_agg(x.j || jsonb_build_object('pflicht', x.pflicht) order by x.rang, x.nr), '[]'::jsonb) into v_erg from (
    select q.* from (
      select case when r.nr is not null then 0 else 1 end rang,
             coalesce(r.nr, 1000 + row_number() over (order by schule.wdh_fehler(k) desc, k.faellig_am nulls first, k.wdh_stufe, k.einheit_id, k.lernziel)) nr,
             r.nr is not null pflicht,
             schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', k.einheit_id, 'stadt', b.stadt, 'lernziel', k.lernziel, 'wdh_stufe', k.wdh_stufe,
               'etappe', (select et->>'titel' from jsonb_array_elements(e.inhalt->'etappen') et where et->>'lernziel' = k.lernziel limit 1)) j
        from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.block b on b.id = e.block_id
        left join schule.wdh_runde_etappe r on r.lernender_id = k.lernender_id and r.tag = v_tag and r.einheit_id = k.einheit_id and r.lernziel = k.lernziel
        cross join lateral (select schule.wdh_aufgabe_waehlen(v_l, k.einheit_id, k.lernziel, false) id) w   -- WD-S 3: frische Aufgabe, sonst keine
        join schule.aufgabe a on a.id = w.id
       where k.lernender_id = v_l
         and ((r.nr is not null and r.bearbeitet_am is null) or (r.nr is null and schule.karte_faellig(k)))
         and (e.status in ('geprueft','freigegeben') or (e.status = 'entwurf' and coalesce(v_test, false) and p_leiter))) q
     order by q.rang, q.nr limit v_n) x;
  return jsonb_build_object('ok', true, 'aufgaben', v_erg, 'faellig', v_faellig, 'runde', coalesce(v_r.ziel, 0),
    'runde_offen', v_offen, 'runde_bearbeitet', greatest(coalesce(v_r.ziel, 0) - v_offen, 0), 'runde_gemacht', v_r.fertig_am is not null,
    'gestaffelt', (select count(*) from schule.karte_stand k where k.lernender_id = v_l and k.sitzt and k.wdh_gesetzt_am is not null and k.wdh_stufe = 0
                     and k.wdh_fehler = 0 and k.wdh_lerntage > 1 and not schule.karte_faellig(k)));
end $function$
