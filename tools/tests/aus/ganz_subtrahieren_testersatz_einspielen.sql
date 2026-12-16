-- Ganz-subtrahieren-Nacharbeit, eine Ersatz-Testaufgabe der Etappe subtrahieren (Einspielen; die Probe unterscheidet sich nur in der Zeile v_probe). Einheit 39 (zahlen.ganz). Erzeugt von tools/ganz_subtrahieren_aufgaben.py; Beschreibung: inhalte/plan/ganz-subtrahieren-nacharbeit.md. NICHT ohne den Satz des Projektleiters einspielen.
-- Aufruf: begin; set local statement_timeout = '120s'; do-Block mit execute des Pakettextes; commit;  (frische Transaktion, ohne eigene Schreibvorgänge davor)
-- Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand (Signatur) = nichts schreiben. Probe: Abbruch am Ende, alles zurück.
-- Bindung laut ganz_subtrahieren_testersatz_bindung.json; deren Abfrage (ganz_subtrahieren_testersatz_abfragen.sql) steckt als Text im Paket und läuft vor UND nach den Änderungen; Abweichung = Abbruch ohne Änderung.
do $gsa$
declare
  v_probe boolean := false;
  v_b constant jsonb := $gsb${"alt":{"id":11408,"md5":"62e54972f93812d66730f9c6f4bf8978"},"vtest":{"n":900,"md5":"1e45e8057635dea56f8caad2e0e97c93"},"format":"ganz_subtrahieren_testersatz_bindung_v1","einheit":{"id":39,"md5":"747348146c84066c23fbda7a82d8d00a","thema":"zahlen.ganz","status":"freigegeben","version":1,"thema_id":16},"trigger":"1f900da7cccc361d207f1dce89c849a0","test_rest":{"n":18,"md5":"dfb5e9a91be04f7b910ba7b8303408c4"},"funktionen":"ceaaac0d2307f55db27eae43967b3a8e","test_je_etappe":{"sach":1,"betrag":2,"deuten":1,"ketten":2,"ordnen":1,"addieren":2,"verstehen":2,"subtrahieren":2,"zahlengerade":2,"umkehraufgabe":2,"schriftlich_plus_minus":2}}$gsb$;
  v_d constant jsonb := $gsd$[{"r":489,"t":"subtrahieren","l":"subtrahieren","p":"test","s":2,"y":"zahl","f":{"text":"Berechne (−15) − (−23)."},"o":{"wert":8},"w":"Gegenzahl addieren: (−15) − (−23) = (−15) + 23. Verschiedene Vorzeichen: Beträge subtrahieren, 23 − 15 = 8. Der größere Betrag (23) ist positiv, also 8.","rg":"rr.plusminus","fb":[["zahl",null,"-38","Prüfe das zweite Minus: Aus − (−23) wird + 23. Schreibe um in (−15) + 23 und rechne dann.","fb.plusminus.doppelminus_uebersehen","rr.plusminus"],["zahl",null,"38","Kann es sein, dass du die Beträge 15 und 23 addiert hast? Das gilt nur bei gleichen Vorzeichen. Schreibe erst um in (−15) + 23: Die Vorzeichen sind verschieden.",null,null],["zahl",null,"-8","Prüfe das Vorzeichen des Ergebnisses: Der größere Betrag 23 gehört zur positiven Zahl +23, nicht zu −15.","fb.plusminus.zeichen_des_ergebnisses","rr.plusminus"]],"m1":"28a5e197ebcc825ec530001c000e7bf2","m2":"2dee1f8e5eed28e5d4d5ac46deee3d40"}]$gsd$;
  v_m constant text := 'eafde1538df42bf8b95daf02d77532a1';
  v_q constant text := $gsq$select jsonb_build_object('format', 'ganz_subtrahieren_testersatz_bindung_v1', 'einheit', (select jsonb_build_object('id', e.id, 'status', e.status, 'version', e.version, 'thema', t.schluessel, 'thema_id', e.thema_id, 'md5', md5(to_jsonb(e)::text)) from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id = 39),
  'alt', (select jsonb_build_object('id', a.id, 'md5', md5((to_jsonb(a) || '{"freigegeben": true}'::jsonb)::text)) from schule.aufgabe a where a.einheit_id = 39 and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' and a.frage->>'text' = 'Wie groß ist der Abstand zwischen −7 und 25 auf der Zahlengeraden?'),
  'test_je_etappe', (select jsonb_object_agg(g, n) from (select a.variante_gruppe g, count(*) filter (where a.freigegeben) n from schule.aufgabe a where a.einheit_id = 39 and a.pool = 'test' group by 1) q),
  'vtest', (select jsonb_build_object('n', count(*), 'md5', md5(coalesce(string_agg(md5(to_jsonb(k)::text), ',' order by k.aufgabe_id), ''))) from schule.aufgabe_vtest k),
  'test_rest', (select jsonb_build_object('n', count(*), 'md5', md5(coalesce(string_agg(to_jsonb(a)::text, ',' order by a.id), ''))) from schule.aufgabe a where a.einheit_id = 39 and a.pool = 'test' and not (a.variante_gruppe = 'subtrahieren' and (a.frage->>'text' = 'Wie groß ist der Abstand zwischen −7 und 25 auf der Zahlengeraden?' or a.frage->>'text' = 'Berechne (−15) − (−23).'))),
  'trigger', (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'lernziel_stand')),
  'funktionen', (select md5(string_agg(p.prosrc, '' order by p.proname)) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ('antwort_bewerten', 'fehlbild_finden', 'fehlbild_probeantwort'))) as bindung$gsq$;
  v_f text[] := '{}'; v_xid xid; v_e schule.einheit; v_ist jsonb; v_ids bigint[]; v_zust text; v_sql text; v_fp text[]; v_fp2 text[]; v_audit jsonb := '{}'; v_soll jsonb; v_bericht jsonb;
  tab text; cnt bigint; r record; v_n int; v_x jsonb; v_id bigint; v_evor jsonb; v_st text; v_ref text; v_oid bigint; v_ofrei boolean;
begin
  if pg_current_xact_id_if_assigned() is not null then
    raise exception 'GS-TEST ABBRUCH, nichts geändert: Transaktions-ID schon vergeben (frühere Schreibvorgänge oder verkettete Pakete). Paket allein in frischer Transaktion ausführen.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  select * into v_e from schule.einheit e where e.id = 39 for no key update;
  v_evor := to_jsonb(v_e); v_st := v_e.status;
  execute v_q into v_ist;
  if v_ist is distinct from v_b or v_st <> 'freigegeben' then
    raise exception 'GS-TEST ABBRUCH, nichts geändert: Ausgangszustand weicht von der Bindung ab (Teile: %)', (select string_agg(k, ', ') from jsonb_object_keys(v_b) k where v_ist->k is distinct from v_b->k); end if;
  select count(*) into v_n from schule.aufgabe a where a.einheit_id = 39 and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' and a.frage->>'text' = 'Wie groß ist der Abstand zwischen −7 und 25 auf der Zahlengeraden?';
  if v_n <> 1 then raise exception 'GS-TEST ABBRUCH, nichts geändert: bisherige Test-Aufgabe nicht eindeutig (% Treffer)', v_n; end if;
  select a.id, a.freigegeben into v_oid, v_ofrei from schule.aufgabe a where a.einheit_id = 39 and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' and a.frage->>'text' = 'Wie groß ist der Abstand zwischen −7 und 25 auf der Zahlengeraden?';
  v_ids := array(select a.id from schule.aufgabe a where a.einheit_id = 39 and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' and a.frage->>'text' = 'Berechne (−15) − (−23).');
  v_zust := case when cardinality(v_ids) = 0 and v_ofrei then 'alt' when cardinality(v_ids) = 1 and not v_ofrei then 'neu' else 'gemischt' end;
  if v_zust = 'gemischt' then raise exception 'GS-TEST ABBRUCH, nichts geändert: gemischter Zustand (neue Aufgaben %, bisherige freigegeben %)', cardinality(v_ids), v_ofrei; end if;
  if exists (select 1 from schule.aufgabe a join jsonb_array_elements(v_d) x on a.frage = x->'f' where a.einheit_id = 39 and a.id <> all(v_ids)) then
    raise exception 'GS-TEST ABBRUCH, nichts geändert: fremde Aufgabe gleichen Textes in Einheit 39'; end if;
  v_sql := (select 'select array[(select md5(coalesce(string_agg(to_jsonb(a)::text, '','' order by a.id), '''')) from schule.aufgabe a where not (a.einheit_id = 39 and a.pool = ''test'' and a.variante_gruppe = ''subtrahieren'' and (a.frage->>''text'' = ''Wie groß ist der Abstand zwischen −7 und 25 auf der Zahlengeraden?'' or a.frage->>''text'' = ''Berechne (−15) − (−23).''))),'
    || '(select md5(coalesce(string_agg(to_jsonb(f)::text, '','' order by f.aufgabe_id, f.nr), '''')) from schule.aufgabe_fehlbild f where f.aufgabe_id in (select a.id from schule.aufgabe a where not (a.einheit_id = 39 and a.pool = ''test'' and a.variante_gruppe = ''subtrahieren'' and (a.frage->>''text'' = ''Wie groß ist der Abstand zwischen −7 und 25 auf der Zahlengeraden?'' or a.frage->>''text'' = ''Berechne (−15) − (−23).'')))),'
    || '(select md5(coalesce(string_agg(to_jsonb(g)::text, '','' order by g.aufgabe_id), '''')) from schule.aufgabe_regel g where g.aufgabe_id in (select a.id from schule.aufgabe a where not (a.einheit_id = 39 and a.pool = ''test'' and a.variante_gruppe = ''subtrahieren'' and (a.frage->>''text'' = ''Wie groß ist der Abstand zwischen −7 und 25 auf der Zahlengeraden?'' or a.frage->>''text'' = ''Berechne (−15) − (−23).'')))),'
    || string_agg(format('(select md5(coalesce(string_agg(x::text, '','' order by x::text), '''')) from schule.%I x)', n), ',') || ']'
    from unnest(array['aufgabe_vtest', 'aufgabe_nicht_schwer', 'etappe_text', 'lernziel_stand', 'karte_stand']) n);
  execute v_sql into v_fp;
  if v_zust = 'alt' then
    for v_x in select x from jsonb_array_elements(v_d) x order by (x->>'r')::int loop
      insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, punkte_max, reihenfolge, pool, freigegeben, typ, form, zaehlt)
        values (39, (v_b->'einheit'->>'thema_id')::bigint, v_x->>'t', case v_x->>'p' when 'uebung' then 'uebung' else 'blocktest' end, (v_x->>'s')::smallint, v_x->>'l', v_x->>'y',
                v_x->'f', v_x->'a', v_x->'o', v_x->>'h', v_x->>'w', 1, (v_x->>'r')::int, v_x->>'p', true, v_x->>'g', null, null) returning id into v_id;
      insert into schule.aufgabe_regel (aufgabe_id, regel) values (v_id, v_x->>'rg');
      insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
        select v_id, o::smallint, f->>0, (f->>1)::smallint, f->>2, f->>3, f->>4, f->>5 from jsonb_array_elements(v_x->'fb') with ordinality t(f, o);
    end loop;
    v_ids := array(select a.id from schule.aufgabe a where a.einheit_id = 39 and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' and a.frage->>'text' = 'Berechne (−15) − (−23).' order by a.reihenfolge);
    if v_st = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 39; end if;
    update schule.aufgabe set freigegeben = false where id = v_oid;
    if v_st = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 39; end if;
  end if;
  v_soll := case v_zust when 'alt' then jsonb_build_object('aufgabe', 2, 'aufgabe_regel', 1, 'aufgabe_fehlbild', jsonb_array_length(v_d->0->'fb'), 'einheit', 1) else '{}'::jsonb end;
  select count(*) into v_n from schule.aufgabe a where a.id = any(v_ids) and (select md5(string_agg(md5(jsonb_build_array(a.reihenfolge, a.pool, a.art, a.stufe, a.teilfaehigkeit, a.variante_gruppe, a.antworttyp, a.frage, a.antworten, a.loesung, a.tipp, a.loesungsweg, a.typ, a.form, a.zaehlt, a.punkte_max, a.freigegeben, a.einheit_id, a.thema_id)::text) || md5(jsonb_build_array((select gr.regel from schule.aufgabe_regel gr where gr.aufgabe_id = a.id), (select coalesce(jsonb_agg(jsonb_build_array(f.nr, f.art, f.luecke, f.wert, f.beschreibung, f.fehlbild, f.regel) order by f.nr), '[]'::jsonb) from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id))::text), ',' order by a.reihenfolge)) from schule.aufgabe a where a.id = any(v_ids)) = v_m;
  if v_n <> cardinality(v_ids) or cardinality(v_ids) <> jsonb_array_length(v_d) then v_f := array_append(v_f, 'Zeilen oder Signatur (Aufgaben, Regel, Fehlbilder) weichen vom Paket ab'); end if;
  select count(*) into v_n from schule.aufgabe a join schule.aufgabe_fehlbild f on f.aufgabe_id = a.id cross join lateral (select schule.fehlbild_probeantwort(a, f.art, f.luecke, f.wert) p) q
   where a.id = any(v_ids) and not (coalesce((schule.antwort_bewerten(a, q.p)->>'format_ok')::boolean, false) and not coalesce((schule.antwort_bewerten(a, q.p)->>'richtig')::boolean, true)
     and schule.fehlbild_finden(a, q.p) = f.nr);
  if v_n > 0 then v_f := v_f || format('%s Fehlbilder werden nicht als falsch und eindeutig erkannt', v_n); end if;
  select count(*) into v_n from schule.aufgabe a where a.id = any(v_ids) and not coalesce((schule.antwort_bewerten(a, case a.antworttyp when 'zahl' then jsonb_build_object('wert', a.loesung->>'wert')
    when 'auswahl' then jsonb_build_object('index', (a.loesung->>'index')::int) else jsonb_build_object('werte', a.loesung->'werte') end)->>'richtig')::boolean, false);
  if v_n > 0 then v_f := v_f || format('%s Lösungen werden nicht als richtig bewertet', v_n); end if;
  select count(*) into v_n from schule.aufgabe a where a.einheit_id = 39 and a.pool = 'test' and a.variante_gruppe = 'subtrahieren' and a.freigegeben and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id);
  if v_n <> 1 then v_f := v_f || format('freigegebene Test-Aufgaben der Etappe subtrahieren ohne aufgabe_vtest-Kennzeichen: %s statt 1', v_n); end if;
  if (select freigegeben from schule.aufgabe where id = v_oid) then v_f := array_append(v_f, 'bisherige Test-Aufgabe noch freigegeben'); end if;
  execute v_sql into v_fp2;
  if v_fp is distinct from v_fp2 then v_f := array_append(v_f, 'Fingerabdruck verändert (Stelle ' || (select string_agg(i::text, ',') from generate_subscripts(v_fp, 1) i where v_fp[i] is distinct from v_fp2[i]) || ')'); end if;
  execute v_q into v_ist;
  if v_ist is distinct from v_b or (select to_jsonb(e) from schule.einheit e where e.id = 39) is distinct from v_evor then v_f := array_append(v_f, 'Bindung oder Einheitszeile nach den Änderungen verändert'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from v_soll then v_f := v_f || format('Schreibprüfung: %s, erwartet %s', v_audit, v_soll); end if;
  if array_length(v_f, 1) > 0 then raise exception 'GS-TEST ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_zust, 'schreibzeilen_je_tabelle', v_audit, 'aufgaben_jetzt', cardinality(v_ids), 'freigegeben', (select count(*) from schule.aufgabe a where a.id = any(v_ids) and a.freigegeben));
  if v_probe then raise exception 'PROBELAUF bestanden (GS-TEST Einspielen): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'GS-TEST Einspielen fertig: %', v_bericht::text;
end $gsa$;
