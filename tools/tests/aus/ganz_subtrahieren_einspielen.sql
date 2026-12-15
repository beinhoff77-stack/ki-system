-- Ganz-subtrahieren-Nacharbeit (Einspielen; mit v_probe = true Probelauf, der ALLES zurückrollt): Erklärkarte Etappe subtrahieren (Einheit 39, Nr. 7), 5 Felder in schule.einheit.inhalt (etappen[].einstieg/regel/schritte/fehler/woerter).
-- Erzeugt von tools/ganz_subtrahieren.py; Beschreibung: inhalte/plan/ganz-subtrahieren-nacharbeit.md. NICHT ohne den ausdrücklichen Satz des Projektleiters einspielen.
-- Aufruf: begin; set local statement_timeout = '120s'; do-Block mit execute des Pakettextes; commit;  (frische Transaktion, ohne eigene Schreibvorgänge davor)
-- Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand (md5) = nichts schreiben. Danach: python3 -I tools/ganz_subtrahieren.py --themen --pruefen.
-- Bindung: md5 des jsonb-Textes je Feld, Einheit-ID und Version laut tools/ganz_subtrahieren_bindung.json; alles andere = Abbruch ohne Änderung.
do $gsn$
declare
  v_probe boolean := false;
  z record; r record; tab text; cnt bigint; v_f text[] := '{}'; v_xid xid; v_cur jsonb; v_ver text; v_neu jsonb; v_vor jsonb; v_nach jsonb; v_soll jsonb;
  v_sql text; v_ids bigint[]; v_fp_vor text[]; v_fp_nach text[]; v_audit jsonb := '{}'; v_n int := 0; v_fertig int := 0; v_bericht jsonb;
begin
  if pg_current_xact_id_if_assigned() is not null then
    raise exception 'GS-NA ABBRUCH, nichts geändert: Die Transaktion hat schon eine Transaktions-ID (frühere Schreibvorgänge oder verkettete Pakete). Paket allein in frischer Transaktion ausführen.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  create temp table gs_n on commit drop as select x.*, null::bigint e_id, null::int idx, null::bigint tz, null::text zustand, null::jsonb neu from (values
    ('GS/einstieg', 'GS', 'zahlen.ganz', 'subtrahieren', 'einstieg', null::int, null::int, $ej$"Du hast 5 € und gibst 2 € aus: 5 − 2 = 3. Abziehen heißt ⟦subtrahieren⟧. Aber was ergibt 5 − (−2)?"$ej$::jsonb, 'd37c22c7e5587758d5599bbe5ad2cb81', 'e5634585b8e3f122c3fe221fc3783e70', 39::bigint, '1'::text),
    ('GS/regel', 'GS', 'zahlen.ganz', 'subtrahieren', 'regel', null::int, null::int, $ej$"Minus eine Zahl heißt: plus die ⟦Gegenzahl⟧. Aus − (−3) wird + 3. Erst umschreiben, dann rechnen: 5 − (−3) = 5 + 3."$ej$::jsonb, 'b088188f4318a34f2bc0f8b003ae0809', '6396022888d9d02f683f9929a61e3767', 39::bigint, '1'::text),
    ('GS/schritte', 'GS', 'zahlen.ganz', 'subtrahieren', 'schritte', 0::int, 4::int, $ej$[{"bild": {"boegen": [{"bis": -5, "von": 3, "name": "−8"}], "punkte": [{"name": "Start", "wert": 3}, {"name": "Ziel", "wert": -5}]}, "text": "3 − 8: Von 3 gehst du 8 Schritte nach links, zu ⟦−5⟧."}, {"bild": {"typ": "tabelle", "kopf": ["Rechnung", "5 − 2", "5 − 1", "5 − 0", "5 − (−1)", "5 − (−2)"], "zeilen": [["Ergebnis", "3", "4", "5", "6", "7"]]}, "text": "Beobachte: Wird die abgezogene Zahl um 1 kleiner, wird das Ergebnis um 1 größer."}, {"bild": {"typ": "zahlenstrahl", "ende": 10, "start": -10, "boegen": [{"bis": 7, "von": 5, "name": "+2"}], "punkte": [{"name": "Start", "wert": 5}, {"name": "Ziel", "wert": 7}], "abschnitte": 20, "beschriftet": "anfang_ende"}, "text": "Also gilt 5 − (−2) = 5 + 2 = ⟦7⟧: Minus minus wird plus."}, {"bild": {"typ": "zahlenstrahl", "ende": 10, "start": -10, "boegen": [{"bis": 8, "von": 5, "name": "+3"}], "punkte": [{"name": "Start", "wert": 5}, {"name": "Ziel", "wert": 8}], "abschnitte": 20, "beschriftet": "anfang_ende"}, "text": "Nach 3 € Abo-Gebühr bleiben 5 €. Gebühr erlassen: 5 − (−3) = ⟦8 €⟧."}, {"bild": {"typ": "zahlenstrahl", "ende": 10, "start": -10, "boegen": [{"bis": 2, "von": -4, "name": "+6"}], "punkte": [{"name": "Start", "wert": -4}, {"name": "Ziel", "wert": 2}], "abschnitte": 20, "beschriftet": "anfang_ende"}, "text": "−4 − (−6): Erst umschreiben zu −4 + 6, dann rechnen. Ergebnis: ⟦2⟧."}]$ej$::jsonb, '9a4984881feb6c1a9fe3c2ccc90811cf', '39df4f0b2fbefffb81e9f510f2ebe60a', 39::bigint, '1'::text),
    ('GS/fehler', 'GS', 'zahlen.ganz', 'subtrahieren', 'fehler', null::int, null::int, $ej$"5 − (−3) = 2 ist falsch: Die Gebühr fällt weg. Du hast 3 € mehr. Aus −18 − (−21) wird −18 + 21 = 3."$ej$::jsonb, '957a9f4052c9166e0b9034de8d5ab659', 'd77b86d3e37fa878638e6fe80abcc3a4', 39::bigint, '1'::text),
    ('GS/woerter', 'GS', 'zahlen.ganz', 'subtrahieren', 'woerter', 2::int, 1::int, $ej$[["erlassen", "Du musst einen Betrag nicht mehr bezahlen."]]$ej$::jsonb, '152aae37ff88936f56fc017a2870a45c', 'a0109c558645654222b7d8e02a5db893', 39::bigint, '1'::text)
  ) x(fk, k, th, lz, feld, s, n, ins, m_von, m_nach, e_soll, ver);
  v_sql := $q$select array[
    (select md5(coalesce(string_agg(md5((to_jsonb(e) - 'inhalt')::text), '|' order by e.id), '')) from schule.einheit e),
    (select md5(coalesce(string_agg(md5(e.inhalt::text), '|' order by e.id), '')) from schule.einheit e where e.id not in (select e_id from gs_n)),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.id), '')) from schule.aufgabe x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
    (select md5(coalesce(string_agg(md5((e.inhalt - 'etappen')::text), '|' order by e.id), '')) from schule.einheit e where e.id in (select e_id from gs_n)),
    (select md5(coalesce(string_agg(md5((x.et - coalesce((select array_agg(p.feld) from gs_n p where p.e_id = e.id and p.idx = x.o - 1), '{}'::text[]))::text), '|' order by e.id, x.o), ''))
       from schule.einheit e cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o) where e.id in (select e_id from gs_n))]$q$;
  for i in 1..2 loop
    update gs_n p set (tz, e_id, idx) = (select count(*), min(e.id), min(x.o - 1) from schule.thema t join schule.einheit e on e.thema_id = t.id and e.status <> 'ersetzt'
       cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o)
       where t.schluessel in (p.th, p.th || '_teil2', p.th || '_teil3') and x.et->>'lernziel' = p.lz);
    if i = 1 then perform 1 from schule.einheit where id in (select e_id from gs_n where e_id is not null) order by id for no key update;
      v_ids := array(select distinct e_id from gs_n order by 1);
    elsif v_ids is distinct from array(select distinct e_id from gs_n order by 1) then
      raise exception 'GS-NA ABBRUCH, nichts geändert: Ziel-Einheiten nach dem Sperren andere als vorher (vorher %, jetzt %)', v_ids, array(select distinct e_id from gs_n order by 1); end if;
  end loop;
  select array_agg(format('Nr. %s: %s Treffer für Etappe %s in %s, erwartet genau 1', k, tz, lz, th) order by fk) into v_f from gs_n where tz is distinct from 1;
  if v_f is not null then raise exception 'GS-NA ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_f := '{}';
  for z in select * from gs_n order by fk loop
    select e.inhalt->'etappen'->z.idx->z.feld, to_jsonb(e)->>'version' into v_cur, v_ver from schule.einheit e where e.id = z.e_id;
    if z.e_id is distinct from z.e_soll then v_f := v_f || format('%s: Einheit %s, gebunden war %s', z.fk, z.e_id, z.e_soll);
    elsif md5(v_cur::text) is not distinct from z.m_nach then update gs_n set zustand = 'fertig' where fk = z.fk; v_fertig := v_fertig + 1;
    elsif md5(v_cur::text) is not distinct from z.m_von then
      if v_ver is distinct from z.ver then v_f := v_f || format('%s: Version der Einheit %s ist %s, gebunden war %s', z.fk, z.e_id, coalesce(v_ver, 'NULL'), coalesce(z.ver, 'NULL'));
      else
        v_neu := case when z.s is null then z.ins else (select coalesce(jsonb_agg(w order by g, o), '[]'::jsonb) from (
            select w, o, 1 g from jsonb_array_elements(v_cur) with ordinality a(w, o) where o <= z.s
            union all select w, o, 2 from jsonb_array_elements(z.ins) with ordinality b(w, o)
            union all select w, o, 3 from jsonb_array_elements(v_cur) with ordinality c(w, o) where o > z.s + z.n) t) end;
        if md5(v_neu::text) is distinct from z.m_nach then v_f := v_f || format('%s: Soll-Feld ergibt nicht den erwarteten md5', z.fk);
        else update gs_n set zustand = 'arbeit', neu = v_neu where fk = z.fk; end if;
      end if;
    else v_f := v_f || format('%s: Einheit %s, Etappe %s, Feld %s weicht vom erwarteten Zustand ab (md5 %s, erwartet %s oder %s): %s', z.fk, z.e_id, z.lz, z.feld,
         coalesce(md5(v_cur::text), 'NULL'), z.m_von, z.m_nach, left(coalesce(v_cur::text, 'NULL'), 200)); end if;
  end loop;
  if v_fertig > 0 and v_fertig < (select count(*) from gs_n) then v_f := v_f || format('gemischter Zustand: %s Felder schon im Zielzustand, %s nicht', v_fertig, (select count(*) from gs_n) - v_fertig); end if;
  if array_length(v_f, 1) > 0 then raise exception 'GS-NA ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  execute v_sql into v_fp_vor;
  for r in select distinct e_id from gs_n where zustand = 'arbeit' order by e_id loop
    select to_jsonb(e) into v_vor from schule.einheit e where e.id = r.e_id;
    v_soll := v_vor->'inhalt';
    for z in select * from gs_n where e_id = r.e_id and zustand = 'arbeit' order by fk loop
      v_soll := jsonb_set(v_soll, array['etappen', z.idx::text, z.feld], z.neu, false);
      v_n := v_n + 1;
    end loop;
    if (v_vor->>'status') = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = r.e_id; end if;
    update schule.einheit set inhalt = v_soll where id = r.e_id;
    if (v_vor->>'status') = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = r.e_id; end if;
    select to_jsonb(e) into v_nach from schule.einheit e where e.id = r.e_id;
    if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := v_f || format('Einheit %s: Zeile außer inhalt verändert', r.e_id); end if;
    if (v_nach->'inhalt') is distinct from v_soll then v_f := v_f || format('Einheit %s: inhalt nicht wie erwartet', r.e_id); end if;
  end loop;
  execute v_sql into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg((array['Einheitszeilen', 'übrige Einheiten', 'aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'Einheit ohne Etappen', 'Etappen-Rest'])[i], ', ') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
  for z in select * from gs_n order by fk loop
    select e.inhalt->'etappen'->z.idx->z.feld into v_cur from schule.einheit e where e.id = z.e_id;
    if md5(v_cur::text) is distinct from z.m_nach then v_f := v_f || format('%s: Endzustand md5 stimmt nicht', z.fk); end if;
  end loop;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_n = 0 then '{}'::jsonb else jsonb_build_object('einheit', (select count(distinct e_id) from gs_n where zustand = 'arbeit')) end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'GS-NA ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('felder', (select count(*) from gs_n), 'geaendert', v_n, 'schon_im_zielzustand', v_fertig,
    'einheiten_geaendert', (select count(distinct e_id) from gs_n where zustand = 'arbeit'), 'schreibzeilen_je_tabelle', v_audit, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (GS-NA Einspielen): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'GS-NA Einspielen fertig: %', v_bericht::text;
end $gsn$;
