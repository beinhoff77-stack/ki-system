-- Sachaufgaben 13, Einheit 22 (gleichungen.lgs2): 2 neue Sachaufgaben (loesung_parameter) mit Regel und Fehlbildern – Einspielen. ENTWURF, NICHT ohne den Satz des Projektleiters einspielen. Erzeugt von tools/sachaufgaben13.py.
-- Aufruf: begin; set local statement_timeout = '120s'; do-Block mit execute des Pakettextes; commit;  (frische Transaktion, ohne eigene Schreibvorgänge davor)
-- Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand = nichts schreiben. Probe: Abbruch am Ende, alles zurück.
-- Bindung laut sachaufgaben13_bindung.json (Abfrage sachaufgaben13_abfragen.sql); der Teil dieser Einheit steckt als Text im Paket und läuft vor UND nach den Änderungen; Abweichung = Abbruch ohne Änderung.
do $sa13$
declare
  v_probe boolean := false;
  v_b constant jsonb := $sab${"format":"sachaufgaben13_bindung_v1","aufgabe":{"n":498,"md5":"a3b91c34aee3a99bf4538300f0fd2268"},"einheit":{"id":22,"md5":"91ba201a1850cad810ccde7714f8f846","thema":"gleichungen.lgs2","status":"freigegeben","version":1,"thema_id":6},"trigger":"1f900da7cccc361d207f1dce89c849a0","funktionen":"ceaaac0d2307f55db27eae43967b3a8e"}$sab$;
  v_d constant jsonb := $sad$[{"r":341,"t":"loesung_parameter","l":"loesung_parameter","s":3,"y":"auswahl","f":{"text":"Zwei große Wasserbecken werden gleichzeitig gefüllt. In Becken A sind schon 20 Liter, pro Minute kommen 8 Liter dazu. Becken B ist leer, pro Minute kommen k Liter dazu. Für welche k ist nach einiger Zeit in beiden Becken genau gleich viel Wasser?"},"o":{"index":2},"h":"Stelle die Gleichung für die Zeit x auf. Wann ist der Term vor x null, wann wird x negativ?","w":"8x + 20 = k · x ⇒ (k − 8) · x = 20 ⇒ x = 20 : (k − 8). Für k = 8 steht da 0 · x = 20: keine Lösung. Für k < 8 wäre x negativ. Nur für k > 8 gibt es einen Zeitpunkt x > 0.","g":"transfer","rg":"id.algebra.gleichung_loesen","fb":[["index",null,"0","nicht geprüft, wann k − 8 null oder negativ wird",null,null],["index",null,"1","genau verkehrt: Für k = 8 steht da 0 · x = 20, das hat keine Lösung",null,null],["index",null,"3","für k < 8 ist k − 8 negativ, also auch x = 20 : (k − 8): kein Zeitpunkt in der Zukunft",null,null]],"a":["für jedes k über 0","nur für k = 8","nur für k > 8","nur für k < 8"]},{"r":342,"t":"loesung_parameter","l":"loesung_parameter","s":2,"y":"zahl","f":{"text":"Ein Elektriker verlangt 30 € für die Anfahrt und 40 € pro Stunde. Eine Elektrikerin verlangt nichts für die Anfahrt, aber k € pro Stunde. Für k = 50: Nach wie vielen Stunden kosten beide gleich viel?"},"o":{"wert":3,"einheit":"Stunden"},"h":"Stelle für beide die Kosten nach x Stunden auf und setze sie gleich.","w":"40x + 30 = 50x ⇒ (50 − 40) · x = 30 ⇒ x = 30 : 10 = 3 Stunden. Probe: 40 · 3 + 30 = 150 und 50 · 3 = 150.","g":"einkleidung","rg":"id.algebra.gleichung_loesen","fb":[["zahl",null,"0.6","nur durch k geteilt (30 : 50), statt erst k − 40 zu bilden",null,null],["zahl",null,"0.75","durch den Stundenpreis des Elektrikers geteilt: 30 : 40",null,null],["zahl",null,"10","nur den Unterschied der Stundenpreise 50 − 40 angegeben",null,null]]}]$sad$;
  v_q constant text := $saq$select jsonb_build_object('format', 'sachaufgaben13_bindung_v1', 'einheit', (select jsonb_build_object('id', e.id, 'status', e.status, 'version', e.version, 'thema', t.schluessel, 'thema_id', e.thema_id, 'md5', md5(to_jsonb(e)::text)) from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id = 22), 'aufgabe', (select jsonb_build_object('n', count(*), 'md5', md5(coalesce(string_agg(to_jsonb(a)::text, ',' order by a.id), ''))) from schule.aufgabe a where a.einheit_id = 22 and not (a.einheit_id = 22 and a.pool = 'uebung' and a.reihenfolge in (341, 342))), 'trigger', (select md5(string_agg(c.relname || '.' || t.tgname || '.' || t.tgenabled::text || '.' || pg_get_triggerdef(t.oid) || '.' || md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in ('aufgabe', 'einheit', 'aufgabe_fehlbild', 'aufgabe_regel', 'aufgabe_vtest', 'aufgabe_nicht_schwer', 'lernziel_stand')), 'funktionen', (select md5(string_agg(p.prosrc, '' order by p.proname)) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ('antwort_bewerten', 'fehlbild_finden', 'fehlbild_probeantwort')))$saq$;
  v_f text[] := '{}'; v_xid xid; v_e schule.einheit; v_ist jsonb; v_ids bigint[]; v_zust text; v_sql text; v_fp text[]; v_fp2 text[]; v_audit jsonb := '{}'; v_soll jsonb; v_bericht jsonb;
  tab text; cnt bigint; r record; v_n int; v_x jsonb; v_id bigint; v_evor jsonb; v_st text; v_ref text;
begin
  if pg_current_xact_id_if_assigned() is not null then
    raise exception 'SA13-E22 ABBRUCH, nichts geändert: Transaktions-ID schon vergeben (frühere Schreibvorgänge oder verkettete Pakete). Paket allein in frischer Transaktion ausführen.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  select * into v_e from schule.einheit e where e.id = 22 for no key update;
  v_evor := to_jsonb(v_e); v_st := v_e.status;
  execute v_q into v_ist;
  if v_ist is distinct from v_b or v_st is distinct from 'freigegeben' then
    raise exception 'SA13-E22 ABBRUCH, nichts geändert: Ausgangszustand weicht von der Bindung ab (Teile: %)', coalesce((select string_agg(k, ', ') from jsonb_object_keys(v_b) k where v_ist->k is distinct from v_b->k), 'Status der Einheit'); end if;
  v_ids := array(select a.id from schule.aufgabe a where a.einheit_id = 22 and a.pool = 'uebung' and a.reihenfolge in (341, 342) order by a.reihenfolge);
  v_zust := case cardinality(v_ids) when 0 then 'alt' when jsonb_array_length(v_d) then 'neu' else 'gemischt' end;
  if v_zust = 'gemischt' then raise exception 'SA13-E22 ABBRUCH, nichts geändert: % von % Plätzen belegt (gemischter Zustand)', cardinality(v_ids), jsonb_array_length(v_d); end if;
  if exists (select 1 from schule.aufgabe a join jsonb_array_elements(v_d) x on a.frage->>'text' = x->'f'->>'text' where a.einheit_id = 22 and a.id <> all(v_ids)) then
    raise exception 'SA13-E22 ABBRUCH, nichts geändert: fremde Aufgabe gleichen Textes in Einheit 22'; end if;
  if v_zust = 'alt' then
    select string_agg(x->>'r', ', ') into v_ref from jsonb_array_elements(v_d) x where exists (select 1 from schule.aufgabe a where a.einheit_id = 22 and a.reihenfolge = (x->>'r')::int);
    if v_ref is not null then raise exception 'SA13-E22 ABBRUCH, nichts geändert: Platz schon belegt (%)', v_ref; end if;
    select string_agg(x->>'r', ', ') into v_ref from jsonb_array_elements(v_d) x where (x->>'r')::int >= coalesce((select min(a.reihenfolge) from schule.aufgabe a
      where a.einheit_id = 22 and a.pool = 'uebung' and a.freigegeben and a.variante_gruppe = x->>'l' and a.stufe = (x->>'s')::smallint), 2147483647);
    if v_ref is not null then raise exception 'SA13-E22 ABBRUCH, nichts geändert: Platz liegt nicht vor den bestehenden Übungen der Etappe und Stufe (%)', v_ref; end if;
  end if;
  v_sql := (select 'select array[(select md5(coalesce(string_agg(to_jsonb(a)::text, '','' order by a.id), '''')) from schule.aufgabe a where not (a.einheit_id = 22 and a.pool = ''uebung'' and a.reihenfolge in (341, 342))),'
    || '(select md5(coalesce(string_agg(to_jsonb(f)::text, '','' order by f.aufgabe_id, f.nr), '''')) from schule.aufgabe_fehlbild f where f.aufgabe_id in (select a.id from schule.aufgabe a where not (a.einheit_id = 22 and a.pool = ''uebung'' and a.reihenfolge in (341, 342)))),'
    || '(select md5(coalesce(string_agg(to_jsonb(g)::text, '','' order by g.aufgabe_id), '''')) from schule.aufgabe_regel g where g.aufgabe_id in (select a.id from schule.aufgabe a where not (a.einheit_id = 22 and a.pool = ''uebung'' and a.reihenfolge in (341, 342)))),'
    || string_agg(format('(select md5(coalesce(string_agg(x::text, '','' order by x::text), '''')) from schule.%I x)', n), ',') || ']'
    from unnest(array['aufgabe_vtest', 'aufgabe_nicht_schwer', 'etappe_text', 'lernziel_stand', 'karte_stand']) n);
  execute v_sql into v_fp;
  if v_zust = 'alt' then
    for v_x in select x from jsonb_array_elements(v_d) x order by (x->>'r')::int loop
      insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, punkte_max, reihenfolge, pool, freigegeben, typ, form, zaehlt)
        values (22, (v_b->'einheit'->>'thema_id')::bigint, v_x->>'t', 'uebung', (v_x->>'s')::smallint, v_x->>'l', v_x->>'y', v_x->'f', v_x->'a', v_x->'o', v_x->>'h', v_x->>'w', 1, (v_x->>'r')::int, 'uebung', true, v_x->>'g', null, null)
        returning id into v_id;
      insert into schule.aufgabe_regel (aufgabe_id, regel) values (v_id, v_x->>'rg');
      insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
        select v_id, o::smallint, f->>0, (f->>1)::smallint, f->>2, f->>3, f->>4, f->>5 from jsonb_array_elements(v_x->'fb') with ordinality t(f, o);
    end loop;
    v_ids := array(select a.id from schule.aufgabe a where a.einheit_id = 22 and a.pool = 'uebung' and a.reihenfolge in (341, 342) order by a.reihenfolge);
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
  if v_ist is distinct from v_b or (select to_jsonb(e) from schule.einheit e where e.id = 22) is distinct from v_evor then v_f := array_append(v_f, 'Bindung oder Einheitszeile nach den Änderungen verändert'); end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from v_soll then v_f := v_f || format('Schreibprüfung: %s, erwartet %s', v_audit, v_soll); end if;
  if coalesce(array_length(v_f, 1), 0) > 0 then raise exception 'SA13-E22 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('zustand_vorher', v_zust, 'schreibzeilen_je_tabelle', v_audit, 'aufgaben_jetzt', cardinality(v_ids), 'freigegeben', (select count(*) from schule.aufgabe a where a.id = any(v_ids) and a.freigegeben),
    'plaetze', (select coalesce(jsonb_agg(a.reihenfolge order by a.reihenfolge), '[]'::jsonb) from schule.aufgabe a where a.id = any(v_ids)));
  if v_probe then raise exception 'PROBELAUF bestanden (SA13-E22 Einspielen): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'SA13-E22 Einspielen fertig: %', v_bericht::text;
end $sa13$;
