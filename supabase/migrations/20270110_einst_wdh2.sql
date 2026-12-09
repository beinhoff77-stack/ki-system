-- EINST-WDH2 (9.12.2026): „Fehler in Folge, bis eine Etappe wieder offen wird“ einstellbar (2 bis 4; heute 2). Probelauf = diese Datei mit v_probe = true (rollt alles zurück).
-- Erzeugt von tools/tests/einst_wdh2_einspielen.py. Die Schwelle war fest in schule.karte_buchen (wdh_fehler >= 1). Ändert: karte_buchen (0c3226bf108a394158edb286a86e6fe6 -> 090da56fe3d62ca19dfee8716dd552ef, zwei Stellen; bei Wert 2
-- gleiches Verhalten), neue Regel wdh_fehler_bis_offen (schule.regel 2 + Katalogzeile), Erklärung von wdh_rueckfall (ein Satz, Revision + 1).
-- Zustände: A = wie live bzw. nach Rücknahme | C = eingespielt; Erlass-Zeilen 14fb6315891b3019bb0cd3be0f64097a (ERLASS nicht eingespielt) oder 731b991bb49042386c9d3cb69a06aef8 (eingespielt), sonst Abbruch „nichts geändert“.
-- Reihenfolge: ERLASS zuerst. Katalogzählung RELATIV (n/m -> n+1/m+1; Rücknahme n-1/m-1); exakt gebunden: karte_buchen, 8 Funktionen, Trigger, wdh_rueckfall, Erlass-Zeilen (2 Zustände); Rest-md5 (andere Zeilen, schule.regel, andere Funktionen) vorher = nachher. Nicht erkannt: fremde zusätzliche Katalogzeilen vor dem Einspielen. Die starren ERLASS-Dateien lehnen bei eingespieltem WDH2 ab – erst WDH2 zurück.
-- Selbstprüfung: Rest unverändert, Attribute von karte_buchen gleich; einst_setzen im Savepoint: 2, 3, 4 angenommen, 1, 5, 2.5, 3.0, Text, null abgelehnt (zurückgesetzt).
do $ew$
declare
  v_probe boolean := false;   -- true = Probelauf: am Ende ALLES zurückrollen
  k constant text := 'wdh_fehler_bis_offen'; r record; q record; fehler text[] := '{}'; v_f text; v_z text; v_y jsonb; v_m text; v_e text := ''; v_n int; v_w text; v_i int; v_j int; v_o text;
  v_k text; v_r text; v_c text; v_x text; v_p text; v_el text; w_k text; w_r text; w_c text; w_x text; w_p text; w_el text; v_ne int; v_n0 int; v_s0 int; v_q constant text := 'select coalesce((select md5((to_jsonb(c) - ''revision'' - ''geaendert_am'')::text) from schule.regel_katalog c where c.schluessel = ''wdh_fehler_bis_offen''), ''-''), (select md5((to_jsonb(c) - ''revision'' - ''geaendert_am'')::text) from schule.regel_katalog c where c.schluessel = ''wdh_rueckfall''), (select md5(string_agg(to_jsonb(c)::text, ''|'' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel not in (''wdh_fehler_bis_offen'', ''wdh_rueckfall'')), (select md5(string_agg(to_jsonb(x)::text, ''|'' order by x.schluessel collate "C")) from schule.regel x where x.schluessel <> ''wdh_fehler_bis_offen''), (select md5(string_agg(p.oid::regprocedure::text || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '''') || coalesce(p.proacl::text, '''') || p.prolang::text || p.prorettype::text || p.proargtypes::text || case when p.oid = to_regprocedure(''schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'') then '''' else md5(p.prosrc) end, chr(10) order by p.oid::regprocedure::text collate "C")) from pg_proc p where p.pronamespace in (''schule''::regnamespace, ''api''::regnamespace)), (select md5(string_agg((to_jsonb(c) - ''revision'' - ''geaendert_am'')::text, ''|'' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel in (''wdh_erlass_direkt'', ''wdh_erlass_sauber''))';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null or to_regclass('schule.regel_schreibauftrag') is null then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: EINST-S1 ist nicht eingespielt'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    ('schule.einst_berechtigt(text)', '0e88595d0336305a8429e4b7c84dbfd5'),
    ('schule.einst_regel_geaendert()', '6a5f10cd9d5cdd43f068fea30ad622b9'),
    ('schule.einst_lesen()', '5f28b5757c2c35c5814626710917db4a'),
    ('schule.einst_setzen(bigint, text, jsonb)', '63e29f2396333868e9c554d7776b6a6c'),
    ('api.schule_einstellungen_lesen(text, jsonb)', 'c9e3ebd4024e185a33644f2a46e32aa0'),
    ('api.schule_einstellungen_setzen(text, jsonb)', 'eeac2ad25bbfc1a84cf1955d135e498a'),
    ('schule.einst_wert_fehler(schule.regel_katalog, jsonb)', 'd51b40cb54023d2cc4f05e4fa0297885'),
    ('schule.wd_regel(text, integer)', 'b2e045da0269f7c06d0c89e96fea1dcf')) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  v_f := (select case md5(p.prosrc) when '0c3226bf108a394158edb286a86e6fe6' then 'alt' when '090da56fe3d62ca19dfee8716dd552ef' then 'neu' else 'fremd' end from pg_proc p where p.oid = to_regprocedure('schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'));
  if v_f is distinct from 'alt' and v_f is distinct from 'neu' then fehler := fehler || text 'schule.karte_buchen weder im geprüften alten noch im neuen Stand'; end if;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()'))
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then fehler := fehler || text 'Trigger nicht wie erwartet'; end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));   -- gleiche Sperre wie die Seite, dann Zeilen in fester Reihenfolge
  perform 1 from schule.regel x where x.schluessel in (k, 'wdh_rueckfall') order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel in (k, 'wdh_rueckfall') order by c.schluessel for update;
  execute v_q into v_k, v_r, v_c, v_x, v_p, v_el;
  v_z := (case when v_k = '-' and v_r = '59d379bdb8ade83d7370f5201d230608' and v_f = 'alt' then 'A' when v_k = '191fe76a9773fb2a7ca38c72cf1dd764' and v_r = 'c57ffd95011b929de7bc41c0b81c6af9' and v_f = 'neu' then 'C' else 'X' end); v_ne := case v_el when '14fb6315891b3019bb0cd3be0f64097a' then 0 when '731b991bb49042386c9d3cb69a06aef8' then 2 end;
  if v_ne is null then raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: die zwei Erlass-Zeilen sind weder wie live noch wie von EINST-ERLASS'; end if;
  if v_z = 'X' then raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: Zustand weder A (wie live / nach Rücknahme) noch C (eingespielt): Funktion %, neue Katalogzeile %, wdh_rueckfall %', v_f, left(v_k, 6), left(v_r, 6); end if;
  v_w := (select x.wert #>> '{}' from schule.regel x where x.schluessel = k);
  if (v_z = 'C' and v_w is null) or (v_w is not null and v_w not in ('2', '3', '4')) or (v_w is not null and (select jsonb_typeof(x.wert) from schule.regel x where x.schluessel = k) <> 'number') then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: %: Wert fehlt oder ist keine Zahl 2 bis 4', k; end if;
  v_n0 := (select count(*) from schule.regel_katalog); v_s0 := (select count(*) from schule.regel_katalog where schreibbar);   -- relative Zählung
  v_i := (select c.revision from schule.regel_katalog c where c.schluessel = k); v_j := (select c.revision from schule.regel_katalog c where c.schluessel = 'wdh_rueckfall');
  -- ändern
  if v_z = 'A' then
    if v_w is null then insert into schule.regel (schluessel, wert, hinweis) values (k, '2'::jsonb, 'EINST-WDH2: Fehler in Folge, bis eine Etappe wieder offen wird'); end if;
    insert into schule.regel_katalog (schluessel, gruppe, untergruppe, einstellbar, stufe, block, typ, json_typ, min, max, schritt, standard, aus_wert, hat_aus, risiko, wirkung_ab, bedingungen, info, schreibbar)
    values ('wdh_fehler_bis_offen', 'wiederholung', 'Wiederholungsstufen', 'ja', 1::smallint, null, 'zahl', null, '2'::jsonb, '4'::jsonb, '1'::jsonb, '2'::jsonb, null, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Fehler in Folge, bis eine Etappe wieder offen wird", "einheit": "Fehler", "erklaerung": "Wie viele falsche Antworten in Folge in der Wiederholung nötig sind, bis eine gelandete Etappe wieder offen wird; das Kind muss sie dann neu landen (eigene Lösungen bleiben, es braucht wieder 3 richtige in Folge). 2 = heute: Beim ersten Fehler kommt die Etappe am nächsten Lerntag wieder, beim zweiten wird sie offen. Bei 3 oder 4 darf sie öfter danebenliegen. Eine richtige Antwort setzt die Zählung auf null; richtig mit Tipp zählt bei einer fälligen Wiederholung nicht (Zähler bleibt, die Etappe kommt am nächsten Lerntag wieder). Fehler beim Üben und im Check-in zählen; Fehler im Flugtest und bei Mischkarten zählen hier nicht. Ist „Falsche Wiederholung: eine Wiederholung zurück“ an, fällt die Etappe bei jedem Fehler vor dem Offenwerden eine Wiederholung zurück.", "risiko_grund": "Mit einem höheren Wert bleiben unsichere Etappen länger „gelandet“, ohne neu geübt zu werden.", "heutiger_wert": 2, "repo_standard": 2, "anmerkung": "Bereich 2 bis 4. Die 1 gibt es nicht (jeder erste Fehler würde die Etappe öffnen, „eine Wiederholung zurück“ hätte keine Wirkung); „nie“ gibt es nicht.", "wirkung_hinweis": "Gilt ab der nächsten Antwort. Etappen mit schon einem oder mehreren Fehlern in Folge zählen mit ihrem Stand weiter (bei niedrigerem Wert kann der nächste Fehler sie sofort öffnen). Schon wieder offene Etappen bleiben offen.", "bereich_geschaetzt": false}'::jsonb, true);
  end if;
  if v_z <> 'C' then
    update schule.regel_katalog c set info = jsonb_set(c.info, '{erklaerung}', to_jsonb('Wert 0 = Aus (heute): Wird eine Wiederholung falsch beantwortet, bleibt die Etappe auf derselben Wiederholung (A–E) und kommt am nächsten Lerntag noch einmal. Wert 1 = An: Die Etappe fällt eine Wiederholung zurück (z. B. von C auf B) – so war es bis zum 5.12.2026. In beiden Fällen geht die Etappe wieder auf, sobald so viele Fehler in Folge gemacht wurden, wie unter „Fehler in Folge, bis eine Etappe wieder offen wird“ eingestellt ist (heute 2).'::text)), revision = c.revision + 1 where c.schluessel = 'wdh_rueckfall';
    execute $kb$create or replace function schule.karte_buchen(p_l bigint, p_aufgabe bigint, p_richtig boolean, p_hilfe smallint, p_zeit timestamp with time zone)
 returns void language plpgsql set search_path to ''
as $function$
declare a schule.aufgabe; k schule.karte_stand; v_ziel int; v_eigen boolean; v_neu boolean; v_landet boolean := false; v_war_gelandet boolean;
  v_abst interval[] := array[interval '1 day', interval '3 days', interval '7 days', interval '14 days', interval '30 days'];
  v_tage smallint[] := array[1, 3, 7, 14, 30];
begin
  select * into a from schule.aufgabe where id = p_aufgabe;
  if a.id is null or a.pool <> 'uebung' or not schule.aufgabe_zaehlt(a) then return; end if; -- Knobel (bonus), Expedition, Test, Sicherung zählen nicht
  insert into schule.karte_stand(lernender_id, einheit_id, lernziel) values (p_l, a.einheit_id, a.variante_gruppe) on conflict do nothing;
  select * into k from schule.karte_stand where lernender_id = p_l and einheit_id = a.einheit_id and lernziel = a.variante_gruppe for update;
  v_ziel := schule.karte_ziel(a.einheit_id, a.variante_gruppe);
  v_eigen := p_richtig and coalesce(p_hilfe, 0) = 0;
  if p_richtig then k.richtig := k.richtig + 1; else k.falsch := k.falsch + 1; end if;
  v_war_gelandet := k.sitzt;
  if not k.sitzt or k.gesetzt_am is not null then -- LB-3 Nachbesserung: in gesetzten Etappen zählen eigene Lösungen, Typen, schwere und Folge weiter (für die Rücknahme)
    if v_eigen then
      v_neu := not (k.gezaehlt ? a.id::text); -- H3: jede Aufgabe zählt je Etappe einmal als Nachweis
      k.folge := k.folge + 1; k.fehler_folge := 0; k.stufe_senkung := greatest(k.stufe_senkung - 1, 0);
      if v_neu then
        k.eigene_loesungen := k.eigene_loesungen + 1; k.gezaehlt := k.gezaehlt || jsonb_build_object(a.id::text, p_zeit);
        if a.typ is not null and not (a.typ = any(k.typen)) then k.typen := k.typen || a.typ; end if;
        if a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')) and schule.aufgabe_schwer_zaehlt(a) then k.schwer_ok := true; end if; -- STUFE3-REGEL
      end if;
    elsif not p_richtig then
      k.folge := 0; k.fehler_folge := k.fehler_folge + 1;
      if k.fehler_folge % 2 = 0 then k.stufe_senkung := least(k.stufe_senkung + 1, 2); end if;
    end if; -- Tipp oder 2. Versuch richtig: zählt nicht, folge bleibt
    k.serie := least(k.eigene_loesungen, v_ziel);
    if not v_war_gelandet and v_eigen and k.sitzt_am is not null
       and k.folge >= schule.nachbessern_folge_noetig(k.einheit_id, k.lernziel) then -- NB-S2: früher gelandet, wieder offen (Nachbessern): sitzt wieder
      v_landet := true; -- nach eigenen richtigen Lösungen in Folge seit dem Wiederöffnen (dieselbe Zahl wie schule.nachbessern.folge_noetig)
    elsif not v_war_gelandet and schule.karte_landet(k) then -- gemeinsame Landeregel
      v_landet := true;
    end if;
    if v_landet then -- NB-S2: Landung nach der gemeinsamen Landeregel oder nach dem Nachbessern
      k.sitzt := true; k.sitzt_am := p_zeit; k.wdh_stufe := 0; k.faellig_am := p_zeit + v_abst[1]; k.wdh_fehler := 0;
      k.wdh_ab := p_zeit; k.wdh_lerntage := v_tage[1];
      v_landet := true; -- AB-S
    end if;
  end if;
  if v_war_gelandet then -- Wiederholung (gelandete und gesetzte Etappen)
    if not p_richtig then
      if k.wdh_fehler + 1 >= schule.wd_regel('wdh_fehler_bis_offen', 2) then -- WDH2: so viele Fehler in Folge (Standard 2) in der Wiederholung: wieder offen (H1: überall), Belege bleiben, es fehlen 3 in Folge
        k.sitzt := false; k.geoeffnet_am := p_zeit; k.folge := 0; k.fehler_folge := 0; k.wdh_stufe := 0; k.faellig_am := null; k.wdh_fehler := 0; k.wdh_ab := null; k.wdh_lerntage := null;
      else
        k.wdh_fehler := k.wdh_fehler + 1; if schule.wd_regel('wdh_rueckfall', 0) = 1 then k.wdh_stufe := greatest(k.wdh_stufe - 1, 0); end if; k.faellig_am := p_zeit + interval '1 day'; -- WDH-R2
        k.wdh_ab := p_zeit; k.wdh_lerntage := 1;
      end if;
    else
      k.wdh_fehler := 0;
      if schule.karte_faellig(k) then
        k.wdh_stufe := least(k.wdh_stufe + 1, 4); k.faellig_am := p_zeit + v_abst[k.wdh_stufe + 1];
        k.wdh_ab := p_zeit; k.wdh_lerntage := v_tage[k.wdh_stufe + 1];
      end if;
    end if;
  end if;
  update schule.karte_stand set serie = k.serie, richtig = k.richtig, falsch = k.falsch, sitzt = k.sitzt, sitzt_am = k.sitzt_am, schwer_ok = k.schwer_ok,
    wdh_stufe = k.wdh_stufe, faellig_am = k.faellig_am, wdh_fehler = k.wdh_fehler, wdh_ab = k.wdh_ab, wdh_lerntage = k.wdh_lerntage, zuletzt = p_zeit,
    eigene_loesungen = k.eigene_loesungen, typen = k.typen, folge = k.folge, fehler_folge = k.fehler_folge, stufe_senkung = k.stufe_senkung,
    gezaehlt = k.gezaehlt, geoeffnet_am = k.geoeffnet_am
   where lernender_id = p_l and einheit_id = a.einheit_id and lernziel = a.variante_gruppe;
  if v_landet then perform schule.landung_speichern(p_l, a.einheit_id, a.variante_gruppe); end if; -- AB-S
end $function$$kb$;
    v_m := 'Funktion ersetzt, Regel angelegt, Erklärung von wdh_rueckfall angepasst';
  else v_m := 'schon eingespielt, nichts geändert'; end if;
  -- Selbstprüfung (Erst- und Zweitlauf)
  execute v_q into w_k, w_r, w_c, w_x, w_p, w_el;
  if w_k is distinct from '191fe76a9773fb2a7ca38c72cf1dd764' or w_r is distinct from 'c57ffd95011b929de7bc41c0b81c6af9' or w_c is distinct from v_c or w_x is distinct from v_x or w_p is distinct from v_p or w_el is distinct from v_el
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)')) is distinct from '090da56fe3d62ca19dfee8716dd552ef' then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: Selbstprüfung (Zeilen, andere Zeilen, schule.regel, andere Funktionen, Attribute, Text von karte_buchen) nicht bestanden'; end if;
  if (select c.revision from schule.regel_katalog c where c.schluessel = k) is distinct from (case v_z when 'A' then 0 else v_i end)
     or (select c.revision from schule.regel_katalog c where c.schluessel = 'wdh_rueckfall') is distinct from v_j + (case v_z when 'C' then 0 else 1 end) or (select count(*) from schule.regel_katalog) <> v_n0 + (case v_z when 'A' then 1 else 0 end)
     or (select count(*) from schule.regel_katalog where schreibbar) <> v_s0 + (case v_z when 'A' then 1 else 0 end) or schule.wd_regel(k, 9) <> (select (x.wert #>> '{}')::int from schule.regel x where x.schluessel = k) then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: Revision, Zeilenzahl oder Wert nicht wie erwartet'; end if;
  v_y := schule.einst_lesen();
  if (select count(*) from jsonb_array_elements(v_y->'regeln') e where e->>'schluessel' in (k, 'wdh_rueckfall') and (e->>'schreibbar')::boolean and e->>'typ' = 'zahl' and e->>'untergruppe' = 'Wiederholungsstufen'
        and jsonb_typeof(e->'wert') = 'number' and e->>'titel' is not null and e->>'erklaerung' is not null) <> 2 then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt die Einträge nicht wie erwartet'; end if;
  -- einst_setzen im Savepoint (zurückgesetzt)
  v_n := (select count(*) from schule.regel_protokoll) + (select count(*) from schule.regel_anfrage) + (select count(*) from schule.regel_schreibauftrag);
  begin
    for q in select * from (values (1, '2', ''), (2, '3', ''), (3, '4', ''), (4, '1', 'EINST_BEREICH'), (5, '5', 'EINST_BEREICH'), (6, '2.5', 'EINST_GANZZAHL'), (7, '3.0', 'EINST_GANZZAHL'),
                                    (8, '"3"', 'EINST_TYP'), (9, 'null', 'EINST_NULL_NICHT_ERLAUBT')) t(nr, w, c) loop
      v_o := (select x.wert::text from schule.regel x where x.schluessel = k);
      v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'wdh2-probe-' || q.nr, 'aenderungen', jsonb_build_array(
               jsonb_build_object('schluessel', k, 'wert', q.w::jsonb, 'revision', (select c.revision from schule.regel_katalog c where c.schluessel = k)))));
      if q.c = '' then
        if not coalesce((v_y->>'ok')::boolean, false) or (select x.wert::text from schule.regel x where x.schluessel = k) <> q.w then v_e := v_e || format('; %s nicht angenommen', q.w); end if;
      elsif coalesce((v_y->>'ok')::boolean, true) or v_y->'fehler'->0->>'code' is distinct from q.c or (select x.wert::text from schule.regel x where x.schluessel = k) <> v_o then
        v_e := v_e || format('; %s: %s statt %s', q.w, coalesce(v_y->'fehler'->0->>'code', 'angenommen'), q.c); end if;
    end loop;
    raise exception 'EE_ZURUECK';
  exception when others then
    if sqlerrm <> 'EE_ZURUECK' then raise; end if;
  end;
  execute v_q into w_k, w_r, w_c, w_x, w_p, w_el;
  if v_e <> '' or w_el is distinct from v_el or w_k is distinct from '191fe76a9773fb2a7ca38c72cf1dd764' or w_c is distinct from v_c or w_x is distinct from v_x
     or v_n <> (select count(*) from schule.regel_protokoll) + (select count(*) from schule.regel_anfrage) + (select count(*) from schule.regel_schreibauftrag) then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: einst_setzen verhält sich nicht wie erwartet oder der Savepoint hat nicht alles zurückgesetzt%', v_e; end if;
  if v_probe then raise exception 'EINST-WDH2 PROBELAUF bestanden – ALLES zurückgerollt (%; einst_setzen 9 Aufrufe geprüft)', v_m; end if;
  raise notice 'EINST-WDH2: %; Katalog %, schreibbar %; Wert heute %', v_m, (select count(*) from schule.regel_katalog), (select count(*) from schule.regel_katalog where schreibbar), (select x.wert::text from schule.regel x where x.schluessel = k);
end $ew$;
