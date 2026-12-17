-- Sachaufgaben 13, Einheit 58 (geometrie.kreis): 4 neue Sachaufgaben (beweis, umkreis_inkreis) mit Regel und Fehlbildern – Einspielen. ENTWURF, NICHT ohne den Satz des Projektleiters einspielen. Erzeugt von tools/sachaufgaben13.py.
-- Aufruf: begin; set local statement_timeout = '120s'; do-Block mit execute des Pakettextes; commit;  (frische Transaktion, ohne eigene Schreibvorgänge davor)
-- Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand = nichts schreiben. Probe: Abbruch am Ende, alles zurück.
-- Bindung laut sachaufgaben13_bindung.json (Abfrage sachaufgaben13_abfragen.sql); der Teil dieser Einheit steckt als Text im Paket und läuft vor UND nach den Änderungen; Abweichung = Abbruch ohne Änderung.
do $sa13$
declare
  v_probe boolean := false;
  v_b constant jsonb := $sab${"format":"sachaufgaben13_bindung_v1","aufgabe":{"n":267,"md5":"778ee8a8b538a3ab0d237fc0406684dc"},"einheit":{"id":58,"md5":"e81f724a5e769d564d0d940e8ec3c5dd","thema":"geometrie.kreis","status":"freigegeben","version":1,"thema_id":45},"trigger":"1f900da7cccc361d207f1dce89c849a0","funktionen":"ceaaac0d2307f55db27eae43967b3a8e"}$sab$;
  v_d constant jsonb := $sad$[{"r":332,"t":"umkreis_inkreis","l":"umkreis_inkreis","s":2,"y":"auswahl","f":{"text":"In ein dreieckiges Blumenbeet soll ein möglichst großes rundes Wasserbecken gebaut werden. Es soll alle drei Ränder des Beetes berühren. Wo liegt der Mittelpunkt des Beckens?"},"o":{"index":2},"h":"Der Mittelpunkt muss von allen drei Seiten gleich weit entfernt sein.","w":"Das Becken ist der Inkreis des Dreiecks. Sein Mittelpunkt ist von allen drei Seiten gleich weit entfernt: Er ist der Schnittpunkt der Winkelhalbierenden.","g":"einkleidung","rg":"id.geometrie.abstand","fb":[["index",null,"0","Umkreis und Inkreis verwechselt: Die Mittelsenkrechten liefern den Punkt, der von den Ecken gleich weit entfernt ist",null,null],["index",null,"1","die Mitte einer Seite liegt auf dem Rand: Abstand 0 zu dieser Seite",null,null],["index",null,"3","eine Ecke liegt auf zwei Rändern zugleich; dort passt kein Kreis hinein",null,null]],"a":["im Schnittpunkt der Mittelsenkrechten","in der Mitte der längsten Seite","im Schnittpunkt der Winkelhalbierenden","in der Ecke mit dem größten Winkel"]},{"r":333,"t":"umkreis_inkreis","l":"umkreis_inkreis","s":2,"y":"luecken","f":{"text":"Drei Dörfer liegen auf einer Karte bei A(0 | 0), B(8 | 0) und C(0 | 6). Ein Funkmast soll von allen drei Dörfern gleich weit entfernt stehen. Bestimme seinen Standort M.","schablone":"M(□ | □)","hinweis":"Trage die x- und die y-Koordinate ein."},"o":{"werte":[4,3]},"h":"Welche Punkte sind von A und B gleich weit entfernt? Welche von A und C?","w":"Mittelsenkrechte von [AB]: alle Punkte mit x = 4. Mittelsenkrechte von [AC]: alle Punkte mit y = 3. Schnittpunkt: M(4 | 3). Probe: Von M sind es zu A, B und C jeweils 5 Längeneinheiten.","g":"einkleidung","rg":"id.geometrie.abstand","fb":[["luecke",1,"2","den Inkreismittelpunkt (2 | 2) bestimmt; er ist von den Seiten gleich weit entfernt, nicht von den Ecken",null,null],["luecke",1,"0","x = 0 gewählt: Punkte auf der y-Achse (wie die Mitte von [AC]) sind von A und B nicht gleich weit entfernt",null,null],["luecke",2,"0","y = 0 gewählt: Die Mitte von [AB] ist nur von A und B gleich weit entfernt, nicht von C",null,null]]},{"r":334,"t":"beweis","l":"beweis","s":2,"y":"auswahl","f":{"text":"Ein runder Platz hat den Mittelpunkt M. Am Rand stehen drei Laternen A, B und C; A und B stehen sich genau gegenüber. Tim misst bei C den Winkel zwischen den Richtungen zu A und zu B: 89°. Er sagt: „Dann gilt der Satz des Thales hier nicht.“ Was stimmt?"},"o":{"index":2},"h":"Was zählt mehr: eine einzelne Messung oder ein Beweis?","w":"A und B stehen sich gegenüber, also ist [AB] ein Durchmesser, und C liegt auf dem Kreis. Der Satz des Thales ist bewiesen (gleich lange Radien, gleichschenklige Dreiecke): Der Winkel bei C ist genau 90°. Messen ist nie ganz genau; 89° ist ein Messfehler, kein Gegenbeispiel.","g":"einkleidung","rg":"id.geometrie.deckungsgleich","fb":[["index",null,"0","Messfehler mit Gegenbeispiel verwechselt: Ein bewiesener Satz gilt immer",null,null],["index",null,"1","aus der Messungenauigkeit eine Regel gemacht: Der Satz sagt genau 90°",null,null],["index",null,"3","Messen liefert nur eine Vermutung; auch viele Messungen sind kein Beweis",null,null]],"a":["Tim hat recht: Eine Messung von 89° widerlegt den Satz.","Der Satz gilt nur ungefähr: Alles von 89° bis 91° ist erlaubt.","Der Satz ist bewiesen: Der Winkel ist genau 90°, Tim misst ungenau.","Erst wenn man sehr oft 90° misst, ist der Satz bewiesen."]},{"r":335,"t":"beweis","l":"beweis","s":2,"y":"zahl","f":{"text":"Am Rand eines kreisrunden Teichs mit Mittelpunkt M liegen drei Bojen A, B und C. A und B liegen sich genau gegenüber. Von C sind Seile zu A, zu B und zu M gespannt. Der Winkel ∠BAC ist 35° groß. Wie groß ist der Winkel ∠MCB zwischen den Seilen nach M und nach B?"},"o":{"wert":55,"einheit":"°"},"h":"MA und MC sind Radien. Was weißt du über das Dreieck AMC – und über den ganzen Winkel bei C?","w":"MA = MC (Radien), also ist das Dreieck AMC gleichschenklig: ∠ACM = ∠BAC = 35°. Der ganze Winkel bei C ist nach dem Satz des Thales 90°. Also ∠MCB = 90° − 35° = 55°.","g":"einkleidung","rg":"id.geometrie.deckungsgleich","fb":[["zahl",null,"35","den Winkel ∠ACM angegeben (Basiswinkel im Dreieck AMC); gefragt ist ∠MCB",null,null],["zahl",null,"90","den ganzen Winkel bei C (Satz des Thales) angegeben",null,null],["zahl",null,"70","den Mittelpunktswinkel ∠BMC = 2 · 35° angegeben",null,null],["zahl",null,"145","180° − 35° gerechnet",null,null]]}]$sad$;
  v_q constant text := $saq$select jsonb_build_object('format', 'sachaufgaben13_bindung_v1', 'einheit', (select jsonb_build_object('id', e.id, 'status', e.status, 'version', e.version, 'thema', t.schluessel, 'thema_id', e.thema_id, 'md5', md5(to_jsonb(e)::text)) from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id = 58), 'aufgabe', (select jsonb_build_object('n', count(*), 'md5', md5(coalesce(string_agg(to_jsonb(a)::text, ',' order by a.id), ''))) from schule.aufgabe a where a.einheit_id = 58 and not (a.einheit_id = 58 and a.pool = 'uebung' and a.reihenfolge in (332, 333, 334, 335))), 'trigger', (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'lernziel_stand')), 'funktionen', (select md5(string_agg(p.prosrc, '' order by p.proname)) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ('antwort_bewerten', 'fehlbild_finden', 'fehlbild_probeantwort')))$saq$;
  v_f text[] := '{}'; v_xid xid; v_e schule.einheit; v_ist jsonb; v_ids bigint[]; v_zust text; v_sql text; v_fp text[]; v_fp2 text[]; v_audit jsonb := '{}'; v_soll jsonb; v_bericht jsonb;
  tab text; cnt bigint; r record; v_n int; v_x jsonb; v_id bigint; v_evor jsonb; v_st text; v_ref text;
begin
  if pg_current_xact_id_if_assigned() is not null then
    raise exception 'SA13-E58 ABBRUCH, nichts geändert: Transaktions-ID schon vergeben (frühere Schreibvorgänge oder verkettete Pakete). Paket allein in frischer Transaktion ausführen.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  select * into v_e from schule.einheit e where e.id = 58 for no key update;
  v_evor := to_jsonb(v_e); v_st := v_e.status;
  execute v_q into v_ist;
  if v_ist is distinct from v_b or v_st is distinct from 'freigegeben' then
    raise exception 'SA13-E58 ABBRUCH, nichts geändert: Ausgangszustand weicht von der Bindung ab (Teile: %)', coalesce((select string_agg(k, ', ') from jsonb_object_keys(v_b) k where v_ist->k is distinct from v_b->k), 'Status der Einheit'); end if;
  v_ids := array(select a.id from schule.aufgabe a where a.einheit_id = 58 and a.pool = 'uebung' and a.reihenfolge in (332, 333, 334, 335) order by a.reihenfolge);
  v_zust := case cardinality(v_ids) when 0 then 'alt' when jsonb_array_length(v_d) then 'neu' else 'gemischt' end;
  if v_zust = 'gemischt' then raise exception 'SA13-E58 ABBRUCH, nichts geändert: % von % Plätzen belegt (gemischter Zustand)', cardinality(v_ids), jsonb_array_length(v_d); end if;
  if exists (select 1 from schule.aufgabe a join jsonb_array_elements(v_d) x on a.frage->>'text' = x->'f'->>'text' where a.einheit_id = 58 and a.id <> all(v_ids)) then
    raise exception 'SA13-E58 ABBRUCH, nichts geändert: fremde Aufgabe gleichen Textes in Einheit 58'; end if;
  if v_zust = 'alt' then
    select string_agg(x->>'r', ', ') into v_ref from jsonb_array_elements(v_d) x where exists (select 1 from schule.aufgabe a where a.einheit_id = 58 and a.reihenfolge = (x->>'r')::int);
    if v_ref is not null then raise exception 'SA13-E58 ABBRUCH, nichts geändert: Platz schon belegt (%)', v_ref; end if;
    select string_agg(x->>'r', ', ') into v_ref from jsonb_array_elements(v_d) x where (x->>'r')::int >= coalesce((select min(a.reihenfolge) from schule.aufgabe a
      where a.einheit_id = 58 and a.pool = 'uebung' and a.freigegeben and a.variante_gruppe = x->>'l' and a.stufe = (x->>'s')::smallint), 2147483647);
    if v_ref is not null then raise exception 'SA13-E58 ABBRUCH, nichts geändert: Platz liegt nicht vor den bestehenden Übungen der Etappe und Stufe (%)', v_ref; end if;
  end if;
  v_sql := (select 'select array[(select md5(coalesce(string_agg(to_jsonb(a)::text, '','' order by a.id), '''')) from schule.aufgabe a where not (a.einheit_id = 58 and a.pool = ''uebung'' and a.reihenfolge in (332, 333, 334, 335))),'
    || '(select md5(coalesce(string_agg(to_jsonb(f)::text, '','' order by f.aufgabe_id, f.nr), '''')) from schule.aufgabe_fehlbild f where f.aufgabe_id in (select a.id from schule.aufgabe a where not (a.einheit_id = 58 and a.pool = ''uebung'' and a.reihenfolge in (332, 333, 334, 335)))),'
    || '(select md5(coalesce(string_agg(to_jsonb(g)::text, '','' order by g.aufgabe_id), '''')) from schule.aufgabe_regel g where g.aufgabe_id in (select a.id from schule.aufgabe a where not (a.einheit_id = 58 and a.pool = ''uebung'' and a.reihenfolge in (332, 333, 334, 335)))),'
    || string_agg(format('(select md5(coalesce(string_agg(x::text, '','' order by x::text), '''')) from schule.%I x)', n), ',') || ']'
    from unnest(array['aufgabe_vtest', 'aufgabe_nicht_schwer', 'etappe_text', 'lernziel_stand', 'karte_stand']) n);
  execute v_sql into v_fp;
  if v_zust = 'alt' then
    for v_x in select x from jsonb_array_elements(v_d) x order by (x->>'r')::int loop
      insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, punkte_max, reihenfolge, pool, freigegeben, typ, form, zaehlt)
        values (58, (v_b->'einheit'->>'thema_id')::bigint, v_x->>'t', 'uebung', (v_x->>'s')::smallint, v_x->>'l', v_x->>'y', v_x->'f', v_x->'a', v_x->'o', v_x->>'h', v_x->>'w', 1, (v_x->>'r')::int, 'uebung', true, v_x->>'g', null, null)
        returning id into v_id;
      insert into schule.aufgabe_regel (aufgabe_id, regel) values (v_id, v_x->>'rg');
      insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
        select v_id, o::smallint, f->>0, (f->>1)::smallint, f->>2, f->>3, f->>4, f->>5 from jsonb_array_elements(v_x->'fb') with ordinality t(f, o);
    end loop;
    v_ids := array(select a.id from schule.aufgabe a where a.einheit_id = 58 and a.pool = 'uebung' and a.reihenfolge in (332, 333, 334, 335) order by a.reihenfolge);
  end if;
  v_soll := case v_zust when 'alt' then jsonb_build_object('aufgabe', jsonb_array_length(v_d), 'aufgabe_regel', jsonb_array_length(v_d),
    'aufgabe_fehlbild', (select sum(jsonb_array_length(x->'fb')) from jsonb_array_elements(v_d) x)) else '{}'::jsonb end;
  select count(*) into v_n from jsonb_array_elements(v_d) x where exists (select 1 from schule.aufgabe a where a.id = any(v_ids) and a.reihenfolge = (x->>'r')::int
    and a.thema_id = (v_b->'einheit'->>'thema_id')::bigint and a.art = 'uebung' and a.freigegeben and a.punkte_max = 1 and a.form is null and a.zaehlt is null and a.expedition_id is null and a.teil is null
    and a.teilfaehigkeit is not distinct from x->>'t' and a.variante_gruppe is not distinct from x->>'l' and a.stufe is not distinct from (x->>'s')::smallint and a.antworttyp is not distinct from x->>'y'
    and a.frage is not distinct from x->'f' and a.antworten is not distinct from x->'a' and a.loesung is not distinct from x->'o' and a.tipp is not distinct from x->>'h'
    and a.loesungsweg is not distinct from x->>'w' and a.typ is not distinct from x->>'g'
    and (select g.regel from schule.aufgabe_regel g where g.aufgabe_id = a.id) is not distinct from x->>'rg'
    and (select coalesce(jsonb_agg(jsonb_build_array(f.art, f.luecke, f.wert, f.beschreibung, f.fehlbild, f.regel) order by f.nr), '[]'::jsonb) from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id) = x->'fb'
    and (select coalesce(max(f.nr), 0) = count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = a.id));
  if v_n <> jsonb_array_length(v_d) or cardinality(v_ids) <> jsonb_array_length(v_d) then v_f := array_append(v_f, 'Zeilen (Aufgaben, Regel, Fehlbilder) weichen vom Paket ab'); end if;
  select count(*) into v_n from schule.aufgabe a join schule.aufgabe_fehlbild f on f.aufgabe_id = a.id cross join lateral (select schule.fehlbild_probeantwort(a, f.art, f.luecke, f.wert) p) q
   where a.id = any(v_ids) and not (coalesce((schule.antwort_bewerten(a, q.p)->>'format_ok')::boolean, false) and not coalesce((schule.antwort_bewerten(a, q.p)->>'richtig')::boolean, true)
     and schule.fehlbild_finden(a, q.p) is not distinct from f.nr);
  if v_n > 0 then v_f := v_f || format('%s Fehlbilder werden nicht als falsch und eindeutig erkannt', v_n); end if;
  select count(*) into v_n from schule.aufgabe a where a.id = any(v_ids) and not coalesce((schule.antwort_bewerten(a, case a.antworttyp when 'zahl' then jsonb_build_object('wert', replace(a.loesung->>'wert', '.', ','))
    when 'auswahl' then jsonb_build_object('index', (a.loesung->>'index')::int) else jsonb_build_object('werte', a.loesung->'werte') end)->>'richtig')::boolean, false);
  if v_n > 0 then v_f := v_f || format('%s Lösungen werden nicht als richtig bewertet', v_n); end if;
  execute v_sql into v_fp2;
  if v_fp is distinct from v_fp2 then v_f := array_append(v_f, 'Fingerabdruck verändert (Stelle ' || coalesce((select string_agg(i::text, ',') from generate_subscripts(v_fp, 1) i where v_fp[i] is distinct from v_fp2[i]), '?') || ')'); end if;
  execute v_q into v_ist;
  if v_ist is distinct from v_b or (select to_jsonb(e) from schule.einheit e where e.id = 58) is distinct from v_evor then v_f := array_append(v_f, 'Bindung oder Einheitszeile nach den Änderungen verändert'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from v_soll then v_f := v_f || format('Schreibprüfung: %s, erwartet %s', v_audit, v_soll); end if;
  if coalesce(array_length(v_f, 1), 0) > 0 then raise exception 'SA13-E58 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_zust, 'schreibzeilen_je_tabelle', v_audit, 'aufgaben_jetzt', cardinality(v_ids), 'freigegeben', (select count(*) from schule.aufgabe a where a.id = any(v_ids) and a.freigegeben),
    'plaetze', (select coalesce(jsonb_agg(a.reihenfolge order by a.reihenfolge), '[]'::jsonb) from schule.aufgabe a where a.id = any(v_ids)));
  if v_probe then raise exception 'PROBELAUF bestanden (SA13-E58 Einspielen): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'SA13-E58 Einspielen fertig: %', v_bericht::text;
end $sa13$;
