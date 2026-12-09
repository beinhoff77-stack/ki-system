-- KORREKTUR (Einspielen; Probelauf = v_probe true): die 35 am 9.12.2026 eingespielten SM1-A/SS1-A-Aufgaben Fassung 1 -> Fassung 2 des Mathe-Profis. tools/mp_korrektur_sql.py, Test tools/tests/mp_nachtrag_test.py.
-- Schreibt: 9 Aufgaben (frage/tipp) und 2 Fehlbild-Zeilen (nur beschreibung), UPDATE unter kurzer Entsperrung der Einheit, 18 Fehlbilder und 34 Regeln (INSERT). Nicht ohne den Satz des Nutzers.
-- Bindung: je Aufgabe (Einheit, Platz) 16-Zeichen-Fingerabdruck über Frage, Tipp, Lösungsweg, Lösung, Optionen, Stufe, Typ, Karte, Form = F1 (oder schon F2); Einheiten genau 'freigegeben'; gemischt/abweichend/Verweis (Versuch usw.) = Abbruch, nichts geändert.
-- Daten: v_t [Einheit, Platz, Fingerabdruck F1, F2 (leer = gleich)]; v_x [Einheit, Platz, Frage|null, Tipp|null] (Zieltext); v_f neue Fehlbilder [Einheit, Platz, [[nr, art, Lücke, Wert, Text, Kennung, Regel]]]; v_u vorhandene Fehlbilder, Text neu [Einheit, Platz, [[nr, art, Lücke, Wert, Text F1, Kennung, Regel, Text F2]]]; v_g Regel -> ["Einheit:Platz"].
do $mp$
declare
  v_t constant jsonb := $mpj$[[21,-51999,"657179142e5c771f",""],[21,-51998,"00ef6bec6bf6260e","671427098d685e93"],[21,-51997,"b404778c1523b255",""],[21,-51996,"38f5def11698cb66",""],[34,-51999,"7722b95587149693","891b5a8e794afa88"],[34,-51998,"3b6a87ca5f67d072","a519db08abf11682"],[34,-51997,"3615603b345f7283","f7282a252e1ee0c7"],[34,-51996,"e0a42611f6051387","39f62e803ef7e793"],[34,-51994,"ee7fcfdbd62b3649",""],[34,-51993,"3ee224fa0c1be57a",""],[34,-51992,"78a1e5aca9728985",""],[112,-51999,"e1e17202803c381c",""],[112,-51998,"03eb4dec732f8f85",""],[112,-51997,"79d11845b409a3e1",""],[59,-52999,"cc86b08dd603ecb9",""],[59,-52998,"d312b0a8a0d6d298","e66105c6319c6d02"],[59,-52997,"7a3801f2c4db72f4","c0699917511ac38a"],[59,-52996,"32e54cdf07a82629","c7ef43333f781a5d"],[59,-52995,"8f59c8c1a30e2a7e",""],[59,-52994,"869adafddb4d3315",""],[59,-52993,"63de15597ecdfa85",""],[59,-52992,"fbfa475d87b7a19c",""],[59,-52991,"63f956020df5af1c",""],[59,-52990,"b5096832397f1e2b",""],[59,-52989,"5a7ef757fc6ed1c8",""],[59,-52988,"49bb56f13c67e27f",""],[59,-52987,"77717eb608102cdd",""],[59,-52986,"252c71fd213c9f2c",""],[59,-52984,"2559490961cc8a9f",""],[59,-52983,"5706a0fe661ba3f6",""],[59,-52982,"9459cb5e9345ad60",""],[59,-52981,"e931b583c82ca7fb",""],[59,-52980,"14f9c02c456fe837","6a554d953f62bbb8"],[59,-52978,"cd69d90fe20ad537",""],[59,-52976,"5dca0f500f914c68",""]]$mpj$;
  v_x constant jsonb := $mpj$[[21,-51998,"Ein Prisma hat ein Dreieck als Grundfläche: G = g · h_d : 2, dabei ist g eine Seite des Dreiecks und h_d die Höhe auf dieser Seite. Für das Prisma gilt V = G · h mit der Höhe h des Prismas. Gegeben sind V = 180 cm³, g = 8 cm und h_d = 5 cm. Bestimme h in Zentimetern.",null],[34,-51999,"Erweitere den Bruchterm (3x − 6) : (x + 4) so, dass im Nenner x² + x − 12 steht. Der neue Zähler hat die Form ax² + bx + c. Gib b an.",null],[34,-51998,"Erweitere den Bruchterm (5 − 2x) : (x − 3) so, dass im Nenner x² − 9 steht. Der neue Zähler hat die Form ax² + bx + c. Gib b an.",null],[34,-51997,"Erweitere den Bruchterm (x + 2) : (3 − x) so, dass im Nenner x − 3 steht. Der neue Zähler hat die Form ax + b. Gib b an.",null],[34,-51996,"Erweitere den Bruchterm (x + 1) : (2x − 6) so, dass im Nenner 2x² − 18 steht. Der neue Zähler hat die Form ax² + bx + c. Gib b an.",null],[59,-52998,"Stelle dir den Gliederungsbaum zu T(x) = (4x + 1) : 7 vor. Bestimme die Termart des Dividenden.",null],[59,-52997,"Gib den Term an, der eine Differenz ist und dessen Subtrahend ein Produkt ist.",null],[59,-52996,null,"Punkt vor Strich sagt dir, welche Rechnung zuerst an der Reihe ist."],[59,-52980,null,"Setze den Term gleich 60 und löse nach n auf."]]$mpj$;
  v_f constant jsonb := $mpj$[[59,-52995,[[1,"zahl",null,"12","die 7 nicht abgezogen",null,null],[2,"zahl",null,"0","4a als 4 + a gelesen",null,null]]],[59,-52994,[[1,"zahl",null,"-5","die Klammer 3 − 8 als +5 genommen",null,null],[2,"zahl",null,"-15","von links nach rechts gerechnet statt Punkt vor Strich",null,null]]],[59,-52993,[[1,"zahl",null,"292","zuerst addiert statt Punkt vor Strich",null,null],[2,"zahl",null,"73","die Stundenzahl gar nicht eingesetzt",null,null]]],[59,-52992,[[1,"zahl",null,"36","mal statt geteilt gerechnet",null,null],[2,"zahl",null,"-4","das Vorzeichen beim Umstellen nicht gedreht",null,null]]],[59,-52986,[[1,"zahl",null,"8160","zuerst addiert statt Punkt vor Strich",null,null],[2,"zahl",null,"255","die Mitgliederzahl gar nicht eingesetzt",null,null]]],[59,-52984,[[1,"zahl",null,"3","die Preise je Kilometer addiert statt abgezogen",null,null],[2,"zahl",null,"12","den Grundpreis als Antwort abgeschrieben",null,null]]],[59,-52983,[[1,"zahl",null,"24","die 3 nicht addiert",null,null],[2,"zahl",null,"21","die 3 abgezogen statt addiert",null,null]]],[59,-52982,[[1,"zahl",null,"85","20 Schritte statt 19 gerechnet",null,null],[2,"zahl",null,"76","den Startwert 5 vergessen",null,null]]],[59,-52981,[[1,"zahl",null,"102","bei 6n = 102 stehen geblieben",null,null],[2,"zahl",null,"598","die Plättchenzahl als Figurennummer eingesetzt",null,null]]]]$mpj$;
  v_u constant jsonb := $mpj$[[34,-51999,[[1,"zahl",null,"-9","nur 3x mit (x − 3) malgenommen, die −6 vergessen",null,null,"nur 3x mit (x − 3) malgenommen, die −6 vergessen"],[2,"zahl",null,"15","beim Ausmultiplizieren ein Vorzeichen verloren",null,null,"bei beiden x-Gliedern das Vorzeichen verloren: 9x + 6x = 15x"]]],[112,-51999,[[1,"zahl",null,"6","beide Hochzahlen von b positiv genommen",null,null,"beide Hochzahlen von b positiv genommen"],[2,"zahl",null,"-2","bei der ersten Klammer 2 · (−2) = −4 vergessen und nur −2 behalten",null,null,"bei der zweiten Klammer (b⁻¹)² als b² gerechnet"]]]]$mpj$;
  v_g constant jsonb := $mpj${"rr.waage":["21:-51999","21:-51996"],"rr.gegenrechnung":["21:-51998","21:-51997","59:-52992","59:-52981"],"rr.kuerzen":["34:-51999","34:-51998","34:-51997","34:-51996","34:-51994","34:-51993","34:-51992"],"rr.potenz":["112:-51999","112:-51998","112:-51997"],"rr.reihenfolge":["59:-52999","59:-52998","59:-52996","59:-52994","59:-52976"],"id.algebra.term":["59:-52997","59:-52995","59:-52993","59:-52991","59:-52990","59:-52989","59:-52987","59:-52986","59:-52983"],"rr.ausmultiplizieren":["59:-52988","59:-52978"],"id.algebra.gleichung_loesen":["59:-52984"],"id.funktionen.wachstum":["59:-52982"]}$mpj$;
  v_probe constant boolean := false;
  r record; q record; ag schule.aufgabe; fehler text[] := '{}'; v_n int; v_zu text; v_rest text; v_ein jsonb; v_fb0 bigint; v_rg0 bigint; v_b jsonb; v_v jsonb; v_ref bigint; v_k int; v_upd int := 0; v_c int := 0; v_d int;
begin
  perform set_config('lock_timeout', '3s', true); perform set_config('statement_timeout', '120s', true);
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null
     or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null then
    raise exception 'KORREKTUR ABBRUCH – nichts geändert: Voraussetzung fehlt (RB-S)'; end if;
  create or replace function pg_temp.mp_fpa(a schule.aufgabe) returns text language sql immutable as $f$
  select left(md5(concat_ws(chr(31), a.frage->>'text', a.tipp, a.loesungsweg, a.loesung->>'wert', a.loesung->>'index',
    (select string_agg(t.x, chr(30) order by t.o) from jsonb_array_elements_text(a.antworten) with ordinality t(x, o)), a.stufe::text, a.antworttyp, a.variante_gruppe, a.form, a.zaehlt, a.pool,
    a.freigegeben::text, a.einheit_id::text, a.reihenfolge::text, (a.frage - 'text')::text, (a.loesung - 'wert' - 'index')::text)), 16) $f$;
  create temp table mp_p on commit drop as select (x->>0)::bigint e, (x->>1)::int r, x->>2 f1, coalesce(nullif(x->>3, ''), x->>2) f2 from jsonb_array_elements(v_t) x;
  create temp table mp_x on commit drop as select (x->>0)::bigint e, (x->>1)::int r, x->>2 frage, x->>3 tipp from jsonb_array_elements(v_x) x;
  create temp table mp_f on commit drop as select (x->>0)::bigint e, (x->>1)::int r, (y->>0)::smallint nr, y->>1 art, (y->>2)::smallint luecke, y->>3 wert, y->>4 txt, y->>5 fehlbild, y->>6 regel
    from jsonb_array_elements(v_f) x, jsonb_array_elements(x->2) y;
  create temp table mp_u on commit drop as select (x->>0)::bigint e, (x->>1)::int r, (y->>0)::smallint nr, y->>1 art, (y->>2)::smallint luecke, y->>3 wert, y->>4 t1, y->>7 t2, y->>5 fehlbild, y->>6 regel
    from jsonb_array_elements(v_u) x, jsonb_array_elements(x->2) y;
  create temp table mp_g on commit drop as select (split_part(p, ':', 1))::bigint e, (split_part(p, ':', 2))::int r, g.key regel from jsonb_each(v_g) g, jsonb_array_elements_text(g.value) p;
  create temp table mp_t (e bigint, r int, id bigint, chg boolean, txt1 boolean, txt2 boolean, rg1 boolean, rg2 boolean, fb1 boolean, fb2 boolean) on commit drop;
  create function pg_temp.mp_fbs(i bigint) returns text language sql as $f$ select string_agg(concat_ws(chr(31), y.nr, y.art, y.luecke, y.wert, y.beschreibung, y.fehlbild, y.regel), chr(30) order by y.nr) from schule.aufgabe_fehlbild y where y.aufgabe_id = i $f$;
  create function pg_temp.mp_fuellen() returns void language plpgsql as $f$ begin
    truncate mp_t;
    insert into mp_t select p.e, p.r, a.id, exists (select 1 from mp_x x where x.e = p.e and x.r = p.r) or exists (select 1 from mp_u x where x.e = p.e and x.r = p.r), pg_temp.mp_fpa(a) = p.f1, pg_temp.mp_fpa(a) = p.f2,
      not exists (select 1 from schule.aufgabe_regel g where g.aufgabe_id = a.id),
      coalesce((select g.regel from schule.aufgabe_regel g where g.aufgabe_id = a.id), '') = coalesce((select m.regel from mp_g m where m.e = p.e and m.r = p.r), ''),
      case when exists (select 1 from mp_f m where m.e = p.e and m.r = p.r) then not exists (select 1 from schule.aufgabe_fehlbild y where y.aufgabe_id = a.id)
        when exists (select 1 from mp_u m where m.e = p.e and m.r = p.r) then pg_temp.mp_fbs(a.id) = (select string_agg(concat_ws(chr(31), m.nr, m.art, m.luecke, m.wert, m.t1, m.fehlbild, m.regel), chr(30) order by m.nr) from mp_u m where m.e = p.e and m.r = p.r) else true end,
      case when exists (select 1 from mp_f m where m.e = p.e and m.r = p.r) then pg_temp.mp_fbs(a.id) = (select string_agg(concat_ws(chr(31), m.nr, m.art, m.luecke, m.wert, m.txt, m.fehlbild, m.regel), chr(30) order by m.nr) from mp_f m where m.e = p.e and m.r = p.r)
        when exists (select 1 from mp_u m where m.e = p.e and m.r = p.r) then pg_temp.mp_fbs(a.id) = (select string_agg(concat_ws(chr(31), m.nr, m.art, m.luecke, m.wert, m.t2, m.fehlbild, m.regel), chr(30) order by m.nr) from mp_u m where m.e = p.e and m.r = p.r) else true end
      from mp_p p join schule.aufgabe a on a.einheit_id = p.e and a.reihenfolge = p.r;
  end $f$;
  create function pg_temp.mp_rest() returns text language sql as $f$ select md5(concat_ws('#',
    (select md5(coalesce(string_agg(to_jsonb(a)::text, '|' order by a.id), '')) from schule.aufgabe a where a.id not in (select id from mp_t where chg)),
    (select md5(coalesce(string_agg((to_jsonb(a) - 'frage' - 'tipp')::text, '|' order by a.id), '')) from schule.aufgabe a where a.id in (select id from mp_t where chg)),
    (select md5(coalesce(string_agg(to_jsonb(y)::text, '|' order by y.aufgabe_id, y.nr), '')) from schule.aufgabe_fehlbild y where y.aufgabe_id not in (select t.id from mp_t t join (select e, r from mp_f union select e, r from mp_u) m on m.e = t.e and m.r = t.r)),
    (select md5(coalesce(string_agg((to_jsonb(y) - 'beschreibung')::text, '|' order by y.aufgabe_id, y.nr), '')) from schule.aufgabe_fehlbild y where y.aufgabe_id in (select t.id from mp_t t join mp_u m on m.e = t.e and m.r = t.r)),
    (select md5(coalesce(string_agg(to_jsonb(g)::text, '|' order by g.aufgabe_id), '')) from schule.aufgabe_regel g where g.aufgabe_id not in (select t.id from mp_t t join mp_g m on m.e = t.e and m.r = t.r)),
    (select md5(coalesce(string_agg(to_jsonb(en)::text, '|' order by en.id), '')) from schule.einheit en))) $f$;
  -- Einheiten genau 'freigegeben' (Sperre bis zum Ende)
  for r in select * from (values (21, 'gleichungen.formeln'), (34, 'terme.bruchterme'), (59, 'terme.aufstellen'), (112, 'terme.potenzgesetze_ganzzahlig')) y(e, t) loop
    perform 1 from schule.einheit en join schule.thema th on th.id = en.thema_id where en.id = r.e and th.schluessel = r.t and en.status = 'freigegeben' for share of en;
    if not found then fehler := fehler || format('Einheit %s gehört nicht zu %s oder ist nicht freigegeben (Status: %s)', r.e, r.t, coalesce((select en.status from schule.einheit en where en.id = r.e), 'fehlt')); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'KORREKTUR ABBRUCH – nichts geändert: %', array_to_string(fehler, ' | '); end if;
  -- Zustand: alle 35 genau F1 (tun) oder alle genau F2 (fertig), sonst Abbruch
  perform pg_temp.mp_fuellen();
  select count(*), count(*) filter (where txt1 and rg1 and fb1), count(*) filter (where txt2 and rg2 and fb2) into v_n, v_k, v_upd from mp_t;
  if v_n <> 35 or (select count(distinct id) from mp_t) <> 35 then raise exception 'KORREKTUR ABBRUCH – nichts geändert: % von 35 Aufgaben an ihren Plätzen gefunden', v_n; end if;
  v_zu := case when v_k = 35 then 'tun' when v_upd = 35 then 'fertig' end;
  if v_zu is null then raise exception 'KORREKTUR ABBRUCH – nichts geändert: weder alle Fassung 1 noch alle Fassung 2 (Teilstand oder abweichend); weder-noch: %',
    (select string_agg(format('%s:%s [Text %s/%s Regel %s/%s Fehlbilder %s/%s]', e, r, txt1, txt2, rg1, rg2, fb1, fb2), ' ') from mp_t where not (txt1 and rg1 and fb1) and not (txt2 and rg2 and fb2)); end if;
  if v_zu = 'tun' then   -- Verweise an Aufgaben mit geändertem Text -> Abbruch
    for q in select tab, col from (values ('versuch', 'aufgabe_id'), ('wiederholung', 'aufgabe_id'), ('rueckmeldung', 'aufgabe_id'), ('misch_ausgabe', 'aufgabe_id'), ('aufgabe_vtest', 'aufgabe_id'), ('aufgabe_vtest', 'ersetzt_test'), ('aufgabe_nicht_schwer', 'aufgabe_id')) y(tab, col) loop
      if to_regclass('schule.' || q.tab) is not null then
        execute format('select count(*) from schule.%I where %I in (select id from mp_t where chg)', q.tab, q.col) into v_ref;
        if v_ref > 0 then fehler := fehler || format('%s.%s: %s Verweise', q.tab, q.col, v_ref); end if; end if;
    end loop;
    if cardinality(fehler) > 0 then raise exception 'KORREKTUR ABBRUCH – nichts geändert: % (schon in Gebrauch: Ersatz-Aufgabe, von Hand)', array_to_string(fehler, ' | '); end if;
  end if;
  v_rest := pg_temp.mp_rest(); select count(*) into v_fb0 from schule.aufgabe_fehlbild; select count(*) into v_rg0 from schule.aufgabe_regel;
  if v_zu = 'tun' then
    for r in select e from unnest(array[21, 34, 59, 112]::bigint[]) e order by e loop
      select to_jsonb(en) into v_ein from schule.einheit en where en.id = r.e;
      update schule.einheit set status = 'geprueft' where id = r.e;   -- aufgabe_schutz, regelbezug_schutz
      update schule.aufgabe a set frage = case when x.frage is null then a.frage else jsonb_build_object('text', x.frage) end, tipp = coalesce(x.tipp, a.tipp)
        from mp_x x join mp_t t on t.e = x.e and t.r = x.r where a.id = t.id and t.e = r.e;

      update schule.aufgabe_fehlbild y set beschreibung = m.t2 from mp_u m join mp_t t on t.e = m.e and t.r = m.r where y.aufgabe_id = t.id and y.nr = m.nr and t.e = r.e and m.t1 <> m.t2;
      get diagnostics v_d = row_count; v_c := v_c + v_d;
      update schule.einheit set status = 'freigegeben' where id = r.e;
      if (select to_jsonb(en) from schule.einheit en where en.id = r.e) is distinct from v_ein then fehler := fehler || format('Einheit %s: Zeile nach der Entsperrung verändert', r.e); end if;
    end loop;
    insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel) select t.id, m.nr, m.art, m.luecke, m.wert, m.txt, m.fehlbild, m.regel from mp_f m join mp_t t on t.e = m.e and t.r = m.r;
    insert into schule.aufgabe_regel (aufgabe_id, regel) select t.id, m.regel from mp_g m join mp_t t on t.e = m.e and t.r = m.r;
  end if;
  -- Selbstprüfung: alle 35 im Zielzustand, genau diese Zeilenzahlen, alles Übrige unverändert, Fehlbilder bewertet
  perform pg_temp.mp_fuellen();
  if (select count(*) filter (where txt2 and rg2 and fb2) from mp_t) <> 35 then fehler := fehler || 'nicht alle 35 Aufgaben im Zielzustand'; end if;
  if (select count(*) from schule.aufgabe_fehlbild) - v_fb0 <> (case when v_zu = 'tun' then 18 else 0 end) or (select count(*) from schule.aufgabe_regel) - v_rg0 <> (case when v_zu = 'tun' then (select count(*) from mp_g) else 0 end) then
    fehler := fehler || 'Zeilenzahl Fehlbilder/Regeln nicht wie erwartet'; end if;
  if v_c <> (case when v_zu = 'tun' then 2 else 0 end) then fehler := fehler || format('%s statt 2 Fehlbild-Zeilen geändert', v_c); end if;
  if pg_temp.mp_rest() is distinct from v_rest then fehler := fehler || 'andere Aufgaben, Fehlbilder, Regeln oder Einheiten verändert'; end if;
  for r in select t.id, t.e, t.r, m.nr, m.art, m.luecke, m.wert from mp_f m join mp_t t on t.e = m.e and t.r = m.r order by t.id, m.nr loop
    select * into ag from schule.aufgabe where id = r.id;
    v_v := schule.fehlbild_probeantwort(ag, r.art, r.luecke::int, r.wert); v_b := schule.antwort_bewerten(ag, v_v);
    if not coalesce((v_b->>'format_ok')::boolean, false) or coalesce((v_b->>'richtig')::boolean, true) then fehler := fehler || format('Einheit %s Platz %s Fehlbild %s: %s nicht gültig und falsch', r.e, r.r, r.nr, v_v);
    elsif schule.fehlbild_finden(ag, v_v) is distinct from r.nr then fehler := fehler || format('Einheit %s Platz %s Fehlbild %s nicht wiedererkannt', r.e, r.r, r.nr); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'KORREKTUR ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:20], ' | '); end if;
  if v_probe then raise exception 'KORREKTUR PROBELAUF bestanden – Zustand %, ALLES zurückgerollt (nichts geändert)', v_zu; end if;
  raise notice 'KORREKTUR %', case v_zu when 'tun' then 'korrigiert: 9 Texte, 2 Fehlbild-Texte, 18 Fehlbilder, 34 Regeln' else 'schon korrigiert, nichts geändert' end;
end $mp$;
