-- H3-Lücken Tranche 1 (AUFG) – Probe oder Einspielen oder Rücknahme (Zeile v_probe / Dateiname): 12 freigegebene Aufgaben der Entwurfs-Etappe aufteilen in Einheit 9 (bruch.brueche); Plätze wie im Entwurf
-- Erzeugt von tools/h3_luecken_t1.py (nicht von Hand ändern). Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Nur mit ausdrücklichem Satz des Projektleiters/Nutzers einspielen.
-- Probe (v_probe = true, rollt ALLES zurück) und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: nichts schreiben. Nicht schreiben, solange ein Kind lernt (Fingerabdrücke -> sonst Abbruch, einfach wiederholen).
-- Reihenfolge: AUFG (A, B) -> RF -> ETAPPE; Rücknahme: ETAPPE -> RF -> AUFG. Danach: python3 -I tools/h3_luecken_t1.py --themen (Themen-Dateien nachziehen).
do $h3a$
declare
  v_probe boolean := false;
  v_d constant jsonb := $h3j$[{"r":103,"p":"test","s":2,"y":"zahl","f":{"text":"Ein 108 m langes Seil wird im Verhältnis 7 : 5 zerschnitten. Wie lang ist das kürzere Stück?"},"o":{"wert":45,"einheit":"m"},"w":"12 Teile; ein Teil = 108 m : 12 = 9 m. Kürzeres Stück: 5 · 9 m = 45 m."},{"r":207,"p":"korrektur","s":2,"y":"luecken","f":{"text":"Zwei Geschwister teilen sich 180 € Gewinn im Verhältnis 3 : 1. Wie viel bekommt jedes?","schablone":"□ € und □ €","hinweis":"Beträge in €"},"o":{"werte":[135,45]},"w":"4 Teile, ein Teil = 180 € : 4 = 45 €. 3 · 45 € = 135 €, 1 · 45 € = 45 €."},{"r":208,"p":"korrektur","s":2,"y":"zahl","f":{"text":"Für einen Teig werden Mehl und Zucker im Verhältnis 6 : 5 gemischt, zusammen 495 g. Wie viel Gramm Zucker sind es?"},"o":{"wert":225,"einheit":"g"},"w":"11 Teile; ein Teil = 495 g : 11 = 45 g. Zucker: 5 · 45 g = 225 g."},{"r":209,"p":"korrektur","s":2,"y":"luecken","f":{"text":"Zwei Geschwister teilen sich 390 € Gewinn im Verhältnis 7 : 6. Wie viel bekommt jedes?","schablone":"□ € und □ €","hinweis":"Beträge in €"},"o":{"werte":[210,180]},"w":"13 Teile, ein Teil = 390 € : 13 = 30 €. 7 · 30 € = 210 €, 6 · 30 € = 180 €."},{"r":313,"p":"sicherung","s":2,"y":"luecken","f":{"text":"Zwei Geschwister teilen sich 690 € Gewinn im Verhältnis 1 : 5. Wie viel bekommt jedes?","schablone":"□ € und □ €","hinweis":"Beträge in €"},"o":{"werte":[115,575]},"w":"6 Teile, ein Teil = 690 € : 6 = 115 €. 1 · 115 € = 115 €, 5 · 115 € = 575 €."},{"r":314,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Für einen Teig werden Mehl und Zucker im Verhältnis 7 : 2 gemischt, zusammen 1 710 g. Wie viel Gramm Zucker sind es?"},"o":{"wert":380,"einheit":"g"},"w":"9 Teile; ein Teil = 1 710 g : 9 = 190 g. Zucker: 2 · 190 g = 380 g."},{"r":315,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Für einen Teig werden Mehl und Zucker im Verhältnis 7 : 6 gemischt, zusammen 2 470 g. Wie viel Gramm Zucker sind es?"},"o":{"wert":1140,"einheit":"g"},"w":"13 Teile; ein Teil = 2 470 g : 13 = 190 g. Zucker: 6 · 190 g = 1 140 g."},{"r":316,"p":"sicherung","s":2,"y":"luecken","f":{"text":"Zwei Geschwister teilen sich 2 035 € Gewinn im Verhältnis 4 : 7. Wie viel bekommt jedes?","schablone":"□ € und □ €","hinweis":"Beträge in €"},"o":{"werte":[740,1295]},"w":"11 Teile, ein Teil = 2 035 € : 11 = 185 €. 4 · 185 € = 740 €, 7 · 185 € = 1295 €."},{"r":317,"p":"sicherung","s":2,"y":"luecken","f":{"text":"Zwei Geschwister teilen sich 805 € Gewinn im Verhältnis 2 : 5. Wie viel bekommt jedes?","schablone":"□ € und □ €","hinweis":"Beträge in €"},"o":{"werte":[230,575]},"w":"7 Teile, ein Teil = 805 € : 7 = 115 €. 2 · 115 € = 230 €, 5 · 115 € = 575 €."},{"r":318,"p":"sicherung","s":2,"y":"zahl","f":{"text":"Ein 112,5 m langes Seil wird im Verhältnis 4 : 5 zerschnitten. Wie lang ist das kürzere Stück?"},"o":{"wert":50,"einheit":"m"},"w":"9 Teile; ein Teil = 112,5 m : 9 = 12,5 m. Kürzeres Stück: 4 · 12,5 m = 50 m."},{"r":386,"p":"bonus","s":3,"y":"zahl","f":{"text":"Drei Geschwister teilen Bonbons im Verhältnis 2 : 3 : 4. Das jüngste bekommt 12 Bonbons weniger als das älteste. Wie viele Bonbons sind es insgesamt?"},"o":{"wert":54},"w":"Der Unterschied sind 4 − 2 = 2 Teile = 12 Bonbons, also ein Teil 6. Insgesamt 9 Teile: 54 Bonbons (12, 18, 24).","g":"knobel","h":"Wie viele Teile sind der Unterschied?"},{"r":387,"p":"bonus","s":3,"y":"zahl","f":{"text":"Ein Betrag wird im Verhältnis 3 : 5 geteilt. Bei einer Teilung im Verhältnis 1 : 1 bekäme der Erste 30 € mehr. Wie groß ist der Betrag?"},"o":{"wert":240,"einheit":"€"},"w":"3 : 5 sind 8 Teile. Bei 1 : 1 bekommt jeder 4 Teile. Der Erste bekäme also 1 Teil mehr: 1 Teil = 30 €. Betrag 8 · 30 = 240 €.","g":"knobel","h":"Wie viele Teile bekommt der Erste jeweils?"}]$h3j$::jsonb;
  v_agg constant jsonb := '{"f": "89cbe7bfb839fe67349807c34c00e9c1", "a": "cd45b639257f0932af2d5c898a772121", "o": "9c616fd2d049168965dc9acb228ded27", "h": "11f6b242e3bb3292bfed85b1980f6f46", "w": "c20ff83c3cd4b6bd52f3461f6cd36933"}'::jsonb;
  v_tabs constant text[] := array['aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'einheit', 'thema', 'etappe_text', 'reise_stadt', 'reise_land', 'zuordnung', 'voraussetzung', 'block', 'block_thema', 'karte_stand', 'lernziel_stand', 'versuch', 'misch_ausgabe', 'sterne', 'route', 'testsitzung', 'rueckmeldung', 'wiederholung', 'lernender', 'regel', 'abgelegt', 'besprochen', 'flug_erstabschluss', 'wdh_runde', 'wdh_runde_etappe', 'wdh_staffel_sicherung', 'cockpit_besprechung_etappe', 'cockpit_np_erstwert', 'cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_neu bigint[] := '{}';
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  if to_regclass('schule.aufgabe') is null or to_regclass('schule.einheit') is null or to_regclass('schule.etappe_text') is null or to_regclass('schule.reise_stadt') is null
     or to_regclass('schule.reise_land') is null then raise exception 'H3-T1-AUFGB ABBRUCH – nichts geändert: Tabelle fehlt'; end if;
  if (select md5(string_agg(c.relname || '.' || pg_get_triggerdef(t.oid), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal
         and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel')) is distinct from '7f3b361b0c80914682b9d399d28a9531' then
    raise exception 'H3-T1-AUFGB ABBRUCH – nichts geändert: Trigger auf aufgabe/einheit/etappe_text/reise_stadt/Regelbezug nicht wie bei der Prüfung (Nebenwirkungen unbekannt)'; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[9]::bigint[] then raise exception 'H3-T1-AUFGB ABBRUCH – nichts geändert: Thema 21 hat nicht genau die Einheit 9 (%)', v_e; end if;
  select * into v_row from schule.einheit e where e.id = 9 for no key update;   -- sperren; ID-Menge danach noch einmal
  if array(select e.id from schule.einheit e where e.thema_id = 21 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception 'H3-T1-AUFGB ABBRUCH – nichts geändert: Ziel-Einheiten nach dem Sperren andere als vorher'; end if;
  v_vor := to_jsonb(v_row);
  if exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'aufteilen') and (select count(*) from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen') and a.pool <> 'uebung') = 0 then
    raise exception 'H3-T1-AUFGB ABBRUCH – nichts geändert: Etappe aufteilen steht schon im Inhalt, aber keine Aufgaben (falsche Reihenfolge/Teilstand)'; end if;
  -- 1. Zustand: 0 Aufgaben (alt) oder genau die 12 des Pakets (neu), sonst Abbruch
  select count(*) into v_n from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen') and a.pool <> 'uebung';
  if v_n = 0 then v_z := 'alt';
  elsif v_n = jsonb_array_length(v_d) then
    select count(*) into v_n from jsonb_array_elements(v_d) x join schule.aufgabe a on a.einheit_id = 9 and a.thema_id = 21 and a.art = (case x->>'p' when 'uebung' then 'uebung' when 'bonus' then 'uebung' when 'test' then 'blocktest' else 'nachtest' end)
       and a.stufe = (x->>'s')::smallint and a.antworttyp = x->>'y' and a.frage = x->'f' and a.antworten is not distinct from (x->'a') and a.loesung = x->'o'
       and a.tipp is not distinct from (x->>'h') and a.loesungsweg is not distinct from (x->>'w') and a.punkte_max = 1 and a.reihenfolge = (x->>'r')::int
       and a.pool = x->>'p' and a.freigegeben and a.typ is not distinct from (x->>'g') and a.form is null and a.zaehlt is null and a.expedition_id is null and a.teil is null
       and a.variante_gruppe = 'aufteilen' and a.teilfaehigkeit = 'aufteilen';
    if v_n <> jsonb_array_length(v_d) then raise exception 'H3-T1-AUFGB ABBRUCH – nichts geändert: Aufgaben der Etappe aufteilen vorhanden, aber nicht gleich dem Paket (nur % von 12)', v_n; end if;
    v_z := 'neu'; v_neu := array(select a.id from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool <> 'uebung' order by a.id);
  else raise exception 'H3-T1-AUFGB ABBRUCH – nichts geändert: % Aufgaben der Etappe aufteilen (erwartet 0 oder 12)', v_n; end if;
  -- 2. Fingerabdruck vorher

  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%s), %L order by md5(%s)), %L)) from schule.%I x%s)',
              case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'')::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '|',
              case t.n when 'reise_stadt' then '(to_jsonb(x) - ''reihenfolge'')::text' when 'einheit' then '(case when x.id = 9 then to_jsonb(x) - ''inhalt'' else to_jsonb(x) end)::text' else 'x::text' end, '', t.n,
              case t.n when 'aufgabe' then ' where x.id <> all($1)' when 'reise_stadt' then ' where x.id <> all($2)' when 'etappe_text' then ' where (x.thema_id, x.lernziel) is distinct from (21, ''aufteilen'')' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_neu, '{}'::bigint[];
  -- 3. Einspielen
  if v_z = 'alt' then
    with ins as (insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, punkte_max, reihenfolge, pool, freigegeben, typ, form, zaehlt)
      select 9, 21, 'aufteilen', case x->>'p' when 'uebung' then 'uebung' when 'bonus' then 'uebung' when 'test' then 'blocktest' else 'nachtest' end, (x->>'s')::smallint, 'aufteilen', x->>'y', x->'f', x->'a', x->'o',
             x->>'h', x->>'w', 1, (x->>'r')::int, x->>'p', true, x->>'g', null, null from jsonb_array_elements(v_d) x order by (x->>'r')::int returning id)
    select array_agg(id) into v_neu from ins;
  end if;
  -- 4. Selbstprüfung
  select count(*) into v_n from jsonb_array_elements(v_d) x join schule.aufgabe a on a.einheit_id = 9 and a.thema_id = 21 and a.art = (case x->>'p' when 'uebung' then 'uebung' when 'bonus' then 'uebung' when 'test' then 'blocktest' else 'nachtest' end)
       and a.stufe = (x->>'s')::smallint and a.antworttyp = x->>'y' and a.frage = x->'f' and a.antworten is not distinct from (x->'a') and a.loesung = x->'o'
       and a.tipp is not distinct from (x->>'h') and a.loesungsweg is not distinct from (x->>'w') and a.punkte_max = 1 and a.reihenfolge = (x->>'r')::int
       and a.pool = x->>'p' and a.freigegeben and a.typ is not distinct from (x->>'g') and a.form is null and a.zaehlt is null and a.expedition_id is null and a.teil is null
       and a.variante_gruppe = 'aufteilen' and a.teilfaehigkeit = 'aufteilen';
  if v_n <> jsonb_array_length(v_d) or (select count(*) from schule.aufgabe a where a.einheit_id = 9 and (a.variante_gruppe = 'aufteilen' or a.teilfaehigkeit = 'aufteilen') and a.pool <> 'uebung') <> jsonb_array_length(v_d) then
    v_f := v_f || format('nur %s von 12 Aufgaben wie im Paket', v_n); end if;
  select jsonb_build_object('f', md5(string_agg(md5(a.frage::text), ',' order by md5(a.frage::text))), 'a', md5(string_agg(md5(coalesce(a.antworten::text, '~')), ',' order by md5(coalesce(a.antworten::text, '~')))),
         'o', md5(string_agg(md5(a.loesung::text), ',' order by md5(a.loesung::text))), 'h', md5(string_agg(md5(coalesce(a.tipp, '~')), ',' order by md5(coalesce(a.tipp, '~')))),
         'w', md5(string_agg(md5(coalesce(a.loesungsweg, '~')), ',' order by md5(coalesce(a.loesungsweg, '~'))))) into v_ist
    from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool <> 'uebung';
  if v_ist is distinct from v_agg then v_f := v_f || format('Inhalts-Fingerabdrücke der Aufgaben weichen ab: %s', v_ist); end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 9;
  if v_nach is distinct from v_vor then v_f := v_f || 'Einheitszeile 9 verändert'; end if;
  execute v_sql into v_fp_nach using v_neu, '{}'::bigint[];
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert (Tabellen-Nr. %s von 34)', (select string_agg(i::text, ',') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_z = 'alt' then jsonb_build_object('aufgabe', jsonb_array_length(v_d)) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur aufgabe)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T1-AUFGB ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'aufgaben', jsonb_array_length(v_d), 'schreibzeilen_je_tabelle', v_audit,
    'je_pool', (select jsonb_object_agg(pool, n) from (select a.pool, count(*) n from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.pool <> 'uebung' group by 1) q), 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T1-AUFGB): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T1-AUFGB eingespielt: %', v_bericht::text;
end $h3a$;
