-- H3-T2 strecken (RF), Einheit 19: entfernt Regel (30) und Fehlbilder (43) der Aufgaben der Etappe strecken (nur im Zustand "unsichtbar", ohne Etappe im Inhalt)
-- Erzeugt von tools/h3_luecken_t2.py. Nur auf Ansage des Projektleiters. Probe = Einspielen bis auf v_probe. Reihenfolge A, B, C, RF, ETAPPE; Rücknahme umgekehrt.
do $h3r$
declare
  v_t constant text := 'H3-T2ST-RF ABBRUCH, unverändert:';
  v_probe boolean := false;
  v_d constant jsonb := $h3j$[[37,1,"zahl",null,"-0.5","Kann es sein, dass du x nicht quadriert hast? In y = a · x² wird x erst zum Quadrat genommen."],[37,2,"zahl",null,"0.25","Kann es sein, dass du a mit x zusammen quadriert hast? Quadriert wird nur x."],[37,3,"zahl",null,"-1","Prüfe das Vorzeichen: (−2)² ist das Quadrat von −2 und damit nicht negativ."],[38,1,"zahl",null,"1.25","Kann es sein, dass du a und x² addiert hast? Die beiden Zahlen werden malgenommen."],[38,2,"zahl",null,"0.5","Kann es sein, dass du x mit 2 malgenommen hast statt zu quadrieren?"],[38,3,"zahl",null,"0.0625","Kann es sein, dass du a quadriert hast statt x? Quadriert wird x."],[43,1,"index",null,"0","Kann es sein, dass du das Minus vor 0,25 übersehen hast? Es sagt, ob die Parabel nach oben oder unten geöffnet ist."],[43,2,"index",null,"3","Prüfe, ob a (ohne Vorzeichen) kleiner oder größer als 1 ist: Kleiner heißt weiter als die Normalparabel."],[44,1,"zahl",null,"4","Kann es sein, dass du a = y : x gerechnet hast? Bei y = a · x² wird durch x² geteilt, nicht durch x."],[44,2,"zahl",null,"2","Kann es sein, dass du x mit 2 malgenommen hast statt zu quadrieren?"],[44,3,"zahl",null,"-256","Kann es sein, dass du y mit x² malgenommen hast? Um a zu bekommen, wird durch x² geteilt."],[46,1,"zahl",null,"-6","Kann es sein, dass du a = y : x gerechnet hast? Bei y = a · x² wird durch x² geteilt, nicht durch x."],[46,2,"zahl",null,"3","Prüfe das Vorzeichen: Der Punkt liegt unterhalb der x-Achse, die Parabel ist nach unten geöffnet."],[46,3,"zahl",null,"-48","Kann es sein, dass du y mit x² malgenommen hast? Um a zu bekommen, wird durch x² geteilt."],[49,1,"luecke",1,"4","Kann es sein, dass du x : y statt y : x² gerechnet hast? Der Zähler ist der y-Wert."],[49,2,"luecke",2,"2","Kann es sein, dass du y durch x geteilt hast? Geteilt wird durch x²."],[50,1,"index",null,"1","Kann es sein, dass du die Zahl mit dem Vorzeichen verglichen hast? Es zählt der Betrag von a: Probiere x = 1 aus."],[51,1,"luecke",1,"2","Kann es sein, dass du x : y statt y : x² gerechnet hast? Der Zähler ist der y-Wert."],[51,2,"luecke",2,"1","Kann es sein, dass du y durch x geteilt hast? Geteilt wird durch x²."],[52,1,"index",null,"2","Kann es sein, dass du die kleinere Zahl für die engere Parabel gehalten hast? Probiere x = 1 aus: Bei welcher Parabel ist y größer?"],[348,1,"zahl",null,"0.05","Prüfe das Vorzeichen: Der Bogen öffnet sich nach unten, der Scheitel liegt oben."],[348,2,"zahl",null,"-0.0125","Kann es sein, dass du die ganze Breite als x genommen hast? Vom Scheitel bis zum Rand ist es nur die halbe Breite."],[348,3,"zahl",null,"-0.5","Kann es sein, dass du durch x statt durch x² geteilt hast?"],[349,1,"zahl",null,"24","Kann es sein, dass du a = y : x gerechnet hast? Bei y = a · x² wird durch x² geteilt."],[349,2,"zahl",null,"-12","Prüfe das Vorzeichen: (−4)² ist das Quadrat von −4 und damit nicht negativ."],[349,3,"zahl",null,"-3","Kann es sein, dass du x nicht quadriert hast? In y = a · x² wird x erst zum Quadrat genommen."],[373,1,"index",null,"1","Prüfe: Berechne y für x = 2 bei der Normalparabel und bei y = 0,5x². Welcher Wert ist größer?"],[373,2,"index",null,"3","Prüfe: Ob die Parabel nach oben oder unten geöffnet ist, sagt das Vorzeichen von a, nicht ob a kleiner als 1 ist."],[374,1,"index",null,"0","Kann es sein, dass du nur an „weiter“ gedacht hast? Nach unten geöffnet heißt: a ist negativ."],[374,2,"index",null,"1","Kann es sein, dass du „weiter“ mit „enger“ verwechselt hast? Weiter heißt: der Betrag von a ist kleiner als 1."],[375,1,"zahl",null,"0.0025","Kann es sein, dass du die ganze Breite als x genommen hast? Vom tiefsten Punkt bis zum Rand ist es nur die halbe Breite."],[375,2,"zahl",null,"0.3","Kann es sein, dass du durch x statt durch x² geteilt hast?"],[376,1,"zahl",null,"2","Kann es sein, dass du nur einen der beiden Schnittpunkte betrachtet hast? Die Parabel ist symmetrisch, gefragt ist der Abstand beider."],[376,2,"zahl",null,"8","Kann es sein, dass du die Wurzel nicht gezogen hast? Gesucht ist die Zahl, die mit sich selbst malgenommen den Wert von x² ergibt."],[377,1,"zahl",null,"-4.5","Kann es sein, dass du a = y : x gerechnet hast? Bei y = a · x² wird durch x² geteilt."],[377,2,"zahl",null,"1.5","Kann es sein, dass du x nicht quadriert hast? In y = a · x² wird x erst zum Quadrat genommen."],[377,3,"zahl",null,"9.5","Kann es sein, dass du a und x² addiert hast? Die beiden Zahlen werden malgenommen."],[378,1,"luecke",1,"-2","Kann es sein, dass du −8 durch 4 geteilt hast? Geteilt wird durch x², also durch 4 · 4."],[378,2,"luecke",1,"1","Prüfe das Vorzeichen von a: Der Punkt liegt unterhalb der x-Achse."],[378,3,"luecke",2,"4","Kann es sein, dass du den Nenner mit x statt mit x² gebildet hast?"],[378,4,"luecke",3,"1","Prüfe, ob a positiv oder negativ ist: Das Vorzeichen von a entscheidet über die Öffnungsrichtung."],[378,5,"luecke",4,"2","Prüfe das Vorzeichen: a ist negativ, also ist auch der y-Wert negativ."],[378,6,"luecke",4,"1","Kann es sein, dass du x nicht quadriert hast? In y = a · x² wird x erst zum Quadrat genommen."]]$h3j$::jsonb;
  v_n_fb constant int := 43; v_fbh constant text := '1e9b6bb0d2a06409afc4e1e651055481'; v_regel constant text := 'id.funktionen.gleichung_form';
  v_hz constant jsonb := '[[0,""],[10,"b45d5d965e02940bd5463b0c5d7b9fc1"],[18,"a269bacc9bc763d9344597f5d1c09344"],[30,"24e255d636cfaa8a4cb93803357f25b8"],[30,"d0928f372d29234b3609c417a7f127af"]]'::jsonb;
  v_tabs constant text[] := array['aufgabe','aufgabe_fehlbild','aufgabe_regel','aufgabe_vtest','aufgabe_nicht_schwer','einheit','thema','etappe_text','reise_stadt','reise_land','zuordnung','voraussetzung','block','block_thema','karte_stand','lernziel_stand','versuch','misch_ausgabe','sterne','route','testsitzung','rueckmeldung','wiederholung','lernender','regel','abgelegt','besprochen','flug_erstabschluss','wdh_runde','wdh_runde_etappe','wdh_staffel_sicherung','cockpit_besprechung_etappe','cockpit_np_erstwert','cockpit_np_ausgabe'];
  v_f text[] := '{}'; v_xid xid; v_e bigint[]; v_row schule.einheit; v_vor jsonb; v_nach jsonb; v_sql text; v_fp_vor text[]; v_fp_nach text[]; v_n int; v_i int; v_h text; v_ids bigint[];
  v_audit jsonb := '{}'; r record; tab text; cnt bigint; v_z text; v_bericht jsonb; v_ist_h text; v_nrg int; v_nfb int;
begin
  if pg_current_xact_id_if_assigned() is not null then raise exception '% Transaktions-ID schon vergeben, Paket nur in frischer Transaktion ausführen', v_t; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  if exists (select 1 from unnest(v_tabs) t where to_regclass('schule.' || t) is null) then
    raise exception '% eine der 34 geprüften Tabellen fehlt', v_t; end if;
  if (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
       where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'etappe_text', 'reise_stadt', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_nicht_schwer', 'lernziel_stand')) is distinct from '1f900da7cccc361d207f1dce89c849a0' then
    raise exception '% Auslöser nicht wie geprüft', v_t; end if;
  v_e := array(select e.id from schule.einheit e where e.thema_id = 35 and e.status <> 'ersetzt' order by e.id);
  if v_e is distinct from array[19]::bigint[] then raise exception '% Thema 35 hat nicht nur Einheit 19 (%)', v_t, v_e; end if;
  select * into v_row from schule.einheit e where e.id = 19 for no key update;
  if array(select e.id from schule.einheit e where e.thema_id = 35 and e.status <> 'ersetzt' order by e.id) is distinct from v_e then
    raise exception '% Einheiten nach dem Sperren andere', v_t; end if;
  if v_row.status is distinct from 'freigegeben' or v_row.version is distinct from 1 then
    raise exception '% Einheit 19 nicht freigegeben/Version 1 (Status %, Version %)', v_t, v_row.status, v_row.version; end if;
  v_vor := to_jsonb(v_row);
  select count(*), coalesce(md5(string_agg(md5((to_jsonb(a) - 'id')::text), ',' order by md5((to_jsonb(a) - 'id')::text))), ''), coalesce(array_agg(a.id order by a.id), '{}') into v_n, v_h, v_ids
    from schule.aufgabe a where a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken');
  v_i := (select q.i - 1 from jsonb_array_elements(v_hz) with ordinality q(x, i) where (q.x->>0)::int = v_n and q.x->>1 = v_h);
  if v_i is null then raise exception '% Aufgaben der Etappe strecken in keinem erwarteten Zustand (% Zeilen, md5 %)', v_t, v_n, v_h; end if;
  if (v_i = 4) is distinct from exists (select 1 from jsonb_array_elements(v_row.inhalt->'etappen') q where q->>'lernziel' = 'strecken') then
    raise exception '% Etappe im Inhalt passt nicht zur Sichtbarkeit der Aufgaben (Zustand %)', v_t, v_i; end if;
  if v_i = 0 then if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ST-RF Rücknahme): schon zurückgenommen, nichts zu tun'; end if; raise notice 'H3-T2ST-RF Rücknahme: schon zurückgenommen, nichts zu tun'; return; end if;
  if v_i < 3 then raise exception '% erst die Pakete AUF_A, AUF_B und AUF_C (Zustand %)', v_t, v_i; end if;
  if v_i < 3 then raise exception '% erst die Pakete AUF_A, AUF_B und AUF_C (Zustand %)', v_t, v_i; end if;
  select count(*) into v_nrg from schule.aufgabe_regel q0 where q0.aufgabe_id = any(v_ids) and q0.regel = 'id.funktionen.gleichung_form';
  select count(*), md5(string_agg(a.reihenfolge || (to_jsonb(f) - 'am' - 'aufgabe_id')::text, ';' order by a.reihenfolge, f.nr)) into v_nfb, v_ist_h from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.id = any(v_ids);
  if v_nrg = 0 and v_nfb = 0 and not exists (select 1 from schule.aufgabe_regel q0 where q0.aufgabe_id = any(v_ids)) then v_z := 'alt';
  elsif v_nrg = 30 and v_nfb = v_n_fb and v_ist_h = v_fbh then v_z := 'neu';
  else raise exception '% Regel/Fehlbilder der Aufgaben weder leer noch wie im Paket (% Regeln, % Fehlbilder)', v_t, v_nrg, v_nfb; end if;
  v_sql := 'select array[' || (select string_agg(format('(select md5(coalesce(string_agg(md5(%1$s), ''|'' order by md5(%1$s)), '''')) from schule.%4$I x%5$s)', 'x::text', '', '', t.n, case t.n when 'aufgabe_fehlbild' then ' where x.aufgabe_id <> all($1)' when 'aufgabe_regel' then ' where x.aufgabe_id <> all($1)' else '' end), ', ' order by t.o)
            from unnest(v_tabs) with ordinality t(n, o) where to_regclass('schule.' || t.n) is not null) || ']';
  execute v_sql into v_fp_vor using v_ids;
  if v_i = 4 then raise exception '% Etappe strecken ist sichtbar (erst Rücknahme H3-T2ST-ETAPPE)', v_t; end if;
  if exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = any(v_ids) and f.regel is not null) then v_f := array_append(v_f, 'Fehlbild mit eigener Regel'); end if;
  for r in select c.table_name, c.column_name from information_schema.columns c join pg_class cl on cl.relname = c.table_name and cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r'
            where c.table_schema = 'schule' and c.column_name in ('aufgabe_id', 'np_aufgabe_id', 'neue_aufgabe_id', 'ersetzt_test') and c.table_name not in ('aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild') loop
    execute format('select count(*) from schule.%I where %I = any($1)', r.table_name, r.column_name) into cnt using v_ids;
    if cnt > 0 then v_f := v_f || format('%s.%s: %s Verweise auf die Aufgaben (Rücknahme gesperrt, von Hand entscheiden)', r.table_name, r.column_name, cnt); end if;
  end loop;
  if cardinality(v_ids) > 0 and exists (select 1 from schule.testsitzung t where t.aufgaben::text ~ ('\m(' || array_to_string(v_ids, '|') || ')\M')) then v_f := array_append(v_f, 'testsitzung: Aufgaben-IDs in einer Sitzung'); end if;
  if array_length(v_f, 1) > 0 then raise exception '% %', v_t, array_to_string(v_f, ' | '); end if;
  if v_z = 'neu' then
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = 19; end if;
    delete from schule.aufgabe_fehlbild where aufgabe_id = any(v_ids);
    delete from schule.aufgabe_regel where aufgabe_id = any(v_ids);
    if v_row.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = 19; end if;
  end if;
  select to_jsonb(e) into v_nach from schule.einheit e where e.id = 19;
  if v_nach is distinct from v_vor then v_f := array_append(v_f, 'Einheitszeile 19 verändert'); end if;
  if (select count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = any(v_ids)) > 0 or (select count(*) from schule.aufgabe_regel q0 where q0.aufgabe_id = any(v_ids)) > 0 then v_f := array_append(v_f, 'Regel/Fehlbilder noch da'); end if;
  execute v_sql into v_fp_nach using v_ids;
  if v_fp_vor is distinct from v_fp_nach then v_f := array_append(v_f, 'Fingerabdruck einer Tabelle verändert (Rücknahme darf nur Regel und Fehlbilder des Pakets entfernen)'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_z = 'neu' then jsonb_build_object('einheit', 1) else '{}'::jsonb end) then v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'H3-T2ST-RF ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_z, 'regeln_geloescht', case when v_z = 'neu' then v_nrg else 0 end, 'fehlbilder_geloescht', case when v_z = 'neu' then v_nfb else 0 end, 'schreibzeilen_je_tabelle', v_audit);
  if v_probe then raise exception 'PROBELAUF bestanden (H3-T2ST-RF Rücknahme): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'H3-T2ST-RF Rücknahme fertig: %', v_bericht::text;
end $h3r$;
