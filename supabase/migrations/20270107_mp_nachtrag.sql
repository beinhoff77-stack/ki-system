-- NACHTRAG (Einspielen; Probelauf = v_probe true): spielt die 7 zurückgestellten Aufgaben SM1-V012–V016, SS1-V021, V023 (Fassung 2) auf ihre freien Plätze (SM1 −52000 + Platz, SS1 −53000 + Platz) ein: 10 Fehlbilder, 7 Regeln. tools/mp_nachtrag_sql.py, Test tools/tests/mp_nachtrag_test.py.
-- Bindung (sonst Abbruch, nichts geändert): Einheiten 3, 21, 34, 59, 112 genau 'freigegeben'; die 35 eingespielten Aufgaben stehen an ihren Plätzen (Fingerabdruck Fassung 1 ODER 2: KORREKTUR darf vorher/nachher laufen);
--   die 7 Plätze sind alle frei oder alle mit genau diesen Aufgaben besetzt (sonst Teilstand-Abbruch); keine fremde Übung mit Platz <= 0; Lernkarten-Stufenzahlen wie am 9.12.2026 gelesen (v_kv) bzw. danach (v_kn).
-- Selbstprüfung: Fingerabdruck, Regel, Fehlbilder jeder der 7; Lösung richtig/Optionen genau eine richtig; Fehlbilder bewertet; Stufenzahlen wie erwartet; ALLES Übrige unverändert (ein md5). 
-- Daten: v_t [Einheit, Platz, Fingerabdruck F1, F2] der 35; v_n neue [Einheit, Platz, Fingerabdruck, Regel, Aufgabe]; v_f Fehlbilder [Einheit, Platz, [[nr, art, Lücke, Wert, Text, Kennung, Regel]]].
do $mp$
declare
  v_t constant jsonb := $mpj$[[21,-51999,"657179142e5c771f",""],[21,-51998,"00ef6bec6bf6260e","671427098d685e93"],[21,-51997,"b404778c1523b255",""],[21,-51996,"38f5def11698cb66",""],[34,-51999,"7722b95587149693","891b5a8e794afa88"],[34,-51998,"3b6a87ca5f67d072","a519db08abf11682"],[34,-51997,"3615603b345f7283","f7282a252e1ee0c7"],[34,-51996,"e0a42611f6051387","39f62e803ef7e793"],[34,-51994,"ee7fcfdbd62b3649",""],[34,-51993,"3ee224fa0c1be57a",""],[34,-51992,"78a1e5aca9728985",""],[112,-51999,"e1e17202803c381c",""],[112,-51998,"03eb4dec732f8f85",""],[112,-51997,"79d11845b409a3e1",""],[59,-52999,"cc86b08dd603ecb9",""],[59,-52998,"d312b0a8a0d6d298","e66105c6319c6d02"],[59,-52997,"7a3801f2c4db72f4","c0699917511ac38a"],[59,-52996,"32e54cdf07a82629","c7ef43333f781a5d"],[59,-52995,"8f59c8c1a30e2a7e",""],[59,-52994,"869adafddb4d3315",""],[59,-52993,"63de15597ecdfa85",""],[59,-52992,"fbfa475d87b7a19c",""],[59,-52991,"63f956020df5af1c",""],[59,-52990,"b5096832397f1e2b",""],[59,-52989,"5a7ef757fc6ed1c8",""],[59,-52988,"49bb56f13c67e27f",""],[59,-52987,"77717eb608102cdd",""],[59,-52986,"252c71fd213c9f2c",""],[59,-52984,"2559490961cc8a9f",""],[59,-52983,"5706a0fe661ba3f6",""],[59,-52982,"9459cb5e9345ad60",""],[59,-52981,"e931b583c82ca7fb",""],[59,-52980,"14f9c02c456fe837","dfb4365a9d75c01c"],[59,-52978,"cd69d90fe20ad537",""],[59,-52976,"5dca0f500f914c68",""]]$mpj$;
  v_n constant jsonb := $mpj$[[112,-51996,"13f0dbf863f04798","rr.potenz",{"l":"exponent_und_potenz","t":"exponent_und_potenz","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Vereinfache (a⁻²)⁻³ · a⁻⁴ : a⁵ und setze dann a = 2 ein. Welche Zahl kommt heraus? Schreibe sie als Dezimalzahl."},"o":{"wert":0.125},"h":"Erst alle Hochzahlen zusammenzählen, dann einsetzen.","w":"(a⁻²)⁻³ = a⁶. Dann 6 + (−4) − 5 = −3, also a⁻³. Für a = 2: 2⁻³ = 1 : 8 = 0,125.","zaehlt":"ja","r":-51996}],[3,-51999,"1990a63e7b7d8b84","rr.vorzeichen",{"l":"produkte","t":"produkte","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Vereinfache (−3x²y) · (2xy³) · (−x³) · ½ und berechne den Wert des Ergebnisses für x = 1 und y = 2."},"o":{"wert":48},"h":"Erst alle Zahlen und alle Hochzahlen zusammenfassen, dann einsetzen.","w":"Zahlen: (−3) · 2 · (−1) · ½ = 3. x: 2 + 1 + 3 = 6. y: 1 + 3 = 4. Der Term ist 3x⁶y⁴. Für x = 1 und y = 2: 3 · 1 · 16 = 48.","zaehlt":"ja","r":-51999}],[3,-51998,"591348d0e1f63cea","rr.gegenrechnung",{"l":"produkte","t":"produkte","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Vereinfache (−2a³) · (−5ab²) · (−ab). In diesem Term ist b = 1. Bestimme a so, dass der Term den Wert −10240 hat."},"o":{"wert":4},"h":"Fasse zuerst zusammen, setze dann b ein und rechne rückwärts.","w":"Zahlen: (−2) · (−5) · (−1) = −10. a: 3 + 1 + 1 = 5. b: 2 + 1 = 3. Der Term ist −10a⁵b³. Mit b = 1 bleibt −10a⁵ = −10240, also a⁵ = 1024 und a = 4.","zaehlt":"ja","r":-51998}],[3,-51997,"8810dab1379832fb","rr.vorzeichen",{"l":"produkte","t":"produkte","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Vereinfache beide Terme: A = (4u²v) · (−3uv³) · (⅔v²) und B = (−2u³v³) · (9v³). Beide haben die Form z · u³v⁶. Bestimme, um wie viel sich die beiden Zahlen z unterscheiden. Gib den Unterschied als positive Zahl an."},"o":{"wert":10},"h":"Rechne für jeden Term die Zahl vor u³v⁶ getrennt aus.","w":"A: 4 · (−3) · ⅔ = −8, u: 2 + 1 = 3, v: 1 + 3 + 2 = 6, also −8u³v⁶. B: (−2) · 9 = −18, u: 3, v: 3 + 3 = 6, also −18u³v⁶. Unterschied: −8 − (−18) = 10.","zaehlt":"ja","r":-51997}],[3,-51996,"63bf2be75d5f1068","rr.plusminus",{"l":"produkte","t":"produkte","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Vereinfache (−p²q³) · (−4pq) · (−2p³q²) · ¼ und ziehe das Ergebnis von 3p⁶q⁶ ab. Welche Zahl steht danach vor p⁶q⁶?"},"o":{"wert":5},"h":"Das Ergebnis des Produkts ist negativ. Was macht ein Minus vor einer negativen Zahl?","w":"Zahlen: (−1) · (−4) · (−2) · ¼ = −2. p: 2 + 1 + 3 = 6. q: 3 + 1 + 2 = 6. Das Produkt ist −2p⁶q⁶. Davon abgezogen: 3p⁶q⁶ − (−2p⁶q⁶) = 5p⁶q⁶.","zaehlt":"ja","r":-51996}],[59,-52979,"22fe8f86bdf28512","id.algebra.term",{"l":"deuten","t":"deuten","p":"uebung","s":1,"g":"erkennen","y":"auswahl","f":{"text":"Für einen Handwerker gilt der Preisterm 50 + 35h. Beschreibe, wofür die 35 steht."},"a":["für den Preis der Anfahrt","für die Zahl der Stunden","für den Preis bei null Stunden","für den Preis je Stunde"],"o":{"index":3},"h":"Welche Zahl steht neben dem Buchstaben?","w":"Die 35 wird mit der Stundenzahl h malgenommen, ist also der Preis je Stunde. Die 50 fällt einmal an. Bei einer Stunde wären es 85 Euro.","zaehlt":"ja","r":-52979}],[59,-52977,"cb22eda3a5974379","id.flaeche_raum.aus_dem_rechteck",{"l":"deuten","t":"deuten","p":"uebung","s":3,"g":"begruenden","y":"auswahl","f":{"text":"Ein Term für eine Fläche lautet 12 · 9 − 2 · x · 6. Erkläre, wie dieser Term entstanden ist."},"a":["Von der Fläche 12 · 9 wird ein Streifen abgezogen, x breit und 12 hoch.","Von der Fläche 12 · 9 werden zwei Streifen abgezogen, je x breit und 6 hoch.","Zwei Rechtecke mit den Seiten x und 6 werden zur Fläche 12 · 9 addiert.","Die Fläche 12 · 9 wird zweimal um die Breite x verkleinert."],"o":{"index":1},"h":"Was bedeutet der Faktor 2 vor x · 6?","w":"12 · 9 ist das ganze Rechteck. Abgezogen wird 2 · (x · 6), also zwei Streifen, jeder x breit und 6 hoch.","zaehlt":"ja","r":-52977}]]$mpj$;
  v_f constant jsonb := $mpj$[[112,-51996,[[1,"zahl",null,"8","am Ende a³ statt a⁻³",null,null],[2,"zahl",null,"128","beim Teilen die 5 addiert statt abgezogen",null,null]]],[3,-51999,[[1,"zahl",null,"96","das Malnehmen mit ½ vergessen",null,null],[2,"zahl",null,"-48","nur eines der beiden Minuszeichen beachtet",null,null]]],[3,-51998,[[1,"zahl",null,"1024","bei a⁵ = 1024 stehen geblieben und die fünfte Wurzel vergessen",null,null],[2,"zahl",null,"-4","das Minus des Ergebnisses auf a übertragen",null,null]]],[3,-51997,[[1,"zahl",null,"26","bei B das Minus übersehen",null,null],[2,"zahl",null,"0","beide Terme für gleich gehalten",null,null]]],[3,-51996,[[1,"zahl",null,"1","das Minus vor der negativen Zahl nicht gedreht",null,null],[2,"zahl",null,"-5","in der falschen Richtung abgezogen",null,null]]]]$mpj$;
  v_kv constant jsonb := '{"3:produkte":[5,12,11],"112:exponent_und_potenz":[7,12,13],"59:deuten":[6,11,12]}';
  v_kn constant jsonb := '{"3:produkte":[5,12,15],"112:exponent_und_potenz":[7,12,14],"59:deuten":[7,11,13]}';
  v_probe constant boolean := false;
  r record; q record; ag schule.aufgabe; fehler text[] := '{}'; v_zu text; v_rest text; v_ein jsonb; v_b jsonb; v_v jsonb; v_ref bigint; v_k int; v_m int; v_o int[];
begin
  perform set_config('lock_timeout', '3s', true); perform set_config('statement_timeout', '120s', true);
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null
     or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null
     or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null or position('zaehlt' in pg_get_functiondef('schule.aufgaben_einfuegen(bigint, jsonb)'::regprocedure)) = 0 then
    raise exception 'NACHTRAG ABBRUCH – nichts geändert: Voraussetzung fehlt (RB-S, FT-S: form/zaehlt in aufgaben_einfuegen)'; end if;
  create or replace function pg_temp.mp_fpa(a schule.aufgabe) returns text language sql immutable as $f$
  select left(md5(concat_ws(chr(31), a.frage->>'text', a.tipp, a.loesungsweg, a.loesung->>'wert', a.loesung->>'index',
    (select string_agg(t.x, chr(30) order by t.o) from jsonb_array_elements_text(a.antworten) with ordinality t(x, o)), a.stufe::text, a.antworttyp, a.variante_gruppe, a.form, a.zaehlt, a.pool,
    a.freigegeben::text, a.einheit_id::text, a.reihenfolge::text, (a.frage - 'text')::text, (a.loesung - 'wert' - 'index')::text)), 16) $f$;
  create temp table mp_p on commit drop as select (x->>0)::bigint e, (x->>1)::int r, x->>2 f1, coalesce(nullif(x->>3, ''), x->>2) f2 from jsonb_array_elements(v_t) x;
  create temp table mp_n on commit drop as select (x->>0)::bigint e, (x->>1)::int r, x->>2 fp, x->>3 regel, x->4 aj, x#>>'{4,l}' lz from jsonb_array_elements(v_n) x;
  create temp table mp_f on commit drop as select (x->>0)::bigint e, (x->>1)::int r, (y->>0)::smallint nr, y->>1 art, (y->>2)::smallint luecke, y->>3 wert, y->>4 txt, y->>5 fehlbild, y->>6 regel
    from jsonb_array_elements(v_f) x, jsonb_array_elements(x->2) y;
  create function pg_temp.mp_karten() returns jsonb language sql as $f$ select jsonb_object_agg(k.k, (select jsonb_build_array(count(*) filter (where a.stufe = 1), count(*) filter (where a.stufe = 2), count(*) filter (where a.stufe = 3))
      from schule.aufgabe a where a.einheit_id = split_part(k.k, ':', 1)::bigint and a.variante_gruppe = split_part(k.k, ':', 2) and a.pool = 'uebung' and a.freigegeben)) from jsonb_object_keys('{"3:produkte":[5,12,11],"112:exponent_und_potenz":[7,12,13],"59:deuten":[6,11,12]}'::jsonb) k(k) $f$;
  create function pg_temp.mp_ok() returns int[] language sql as $f$ select array[(select count(*) from mp_n y join schule.aufgabe a on a.einheit_id = y.e and a.reihenfolge = y.r)::int,
    (select count(*) from mp_n y join schule.aufgabe a on a.einheit_id = y.e and a.reihenfolge = y.r where pg_temp.mp_fpa(a) = y.fp
       and coalesce((select g.regel from schule.aufgabe_regel g where g.aufgabe_id = a.id), '') = coalesce(y.regel, '')
       and coalesce((select string_agg(concat_ws(chr(31), z.nr, z.art, z.luecke, z.wert, z.beschreibung, z.fehlbild, z.regel), chr(30) order by z.nr) from schule.aufgabe_fehlbild z where z.aufgabe_id = a.id), '')
         = coalesce((select string_agg(concat_ws(chr(31), m.nr, m.art, m.luecke, m.wert, m.txt, m.fehlbild, m.regel), chr(30) order by m.nr) from mp_f m where m.e = y.e and m.r = y.r), ''))::int] $f$;
  create function pg_temp.mp_rest() returns text language sql as $f$ select md5(concat_ws('#',
    (select md5(coalesce(string_agg(to_jsonb(a)::text, '|' order by a.id), '')) from schule.aufgabe a where not exists (select 1 from mp_n y where y.e = a.einheit_id and y.r = a.reihenfolge)),
    (select md5(coalesce(string_agg(to_jsonb(z)::text, '|' order by z.aufgabe_id, z.nr), '')) from schule.aufgabe_fehlbild z join schule.aufgabe a on a.id = z.aufgabe_id where not exists (select 1 from mp_n y where y.e = a.einheit_id and y.r = a.reihenfolge)),
    (select md5(coalesce(string_agg(to_jsonb(g)::text, '|' order by g.aufgabe_id), '')) from schule.aufgabe_regel g join schule.aufgabe a on a.id = g.aufgabe_id where not exists (select 1 from mp_n y where y.e = a.einheit_id and y.r = a.reihenfolge)),
    (select md5(coalesce(string_agg(to_jsonb(en)::text, '|' order by en.id), '')) from schule.einheit en))) $f$;
  -- Einheiten genau 'freigegeben' (Sperre bis zum Ende), Etappen genau einmal, keine fremde Übung mit Platz <= 0
  for r in select * from (values (3, 'terme.umformen'), (59, 'terme.aufstellen'), (112, 'terme.potenzgesetze_ganzzahlig'), (21, 'gleichungen.formeln'), (34, 'terme.bruchterme')) y(e, t) loop
    perform 1 from schule.einheit en join schule.thema th on th.id = en.thema_id where en.id = r.e and th.schluessel = r.t and en.status = 'freigegeben' for share of en;
    if not found then fehler := fehler || format('Einheit %s gehört nicht zu %s oder ist nicht freigegeben (Status: %s)', r.e, r.t, coalesce((select en.status from schule.einheit en where en.id = r.e), 'fehlt')); end if;
  end loop;
  for r in select distinct e, lz from mp_n loop
    if (select count(*) from schule.einheit en, jsonb_array_elements(en.inhalt->'etappen') y where en.id = r.e and y->>'lernziel' = r.lz) <> 1 then fehler := fehler || format('Einheit %s: Etappe %s nicht genau einmal', r.e, r.lz); end if;
    if exists (select 1 from schule.aufgabe a where a.einheit_id = r.e and a.pool = 'uebung' and a.reihenfolge <= 0 and a.reihenfolge not between -53999 and -50999) then fehler := fehler || format('Einheit %s: fremde Übung mit Platz <= 0', r.e); end if;
  end loop;
  select count(*), count(*) filter (where pg_temp.mp_fpa(a) in (p.f1, p.f2)) into v_m, v_k from mp_p p join schule.aufgabe a on a.einheit_id = p.e and a.reihenfolge = p.r;
  if v_m <> 35 or v_k <> 35 then fehler := fehler || format('von 35 eingespielten Aufgaben stehen %s an ihrem Platz, davon %s unverändert (Fassung 1 oder 2)', v_m, v_k); end if;
  if cardinality(fehler) > 0 then raise exception 'NACHTRAG ABBRUCH – nichts geändert: %', array_to_string(fehler, ' | '); end if;
  -- Zustand der 7: alle frei oder alle genau da
  v_o := pg_temp.mp_ok();
  v_zu := case when v_o[1] = 0 then 'frei' when v_o[1] = 7 and v_o[2] = 7 then 'da' end;
  if v_zu is null then raise exception 'NACHTRAG ABBRUCH – nichts geändert: Teilstand oder fremde Aufgabe an den 7 Plätzen (% belegt, % davon genau wie im Paket)', v_o[1], v_o[2]; end if;
  if pg_temp.mp_karten() is distinct from (case v_zu when 'frei' then v_kv else v_kn end) then
    raise exception 'NACHTRAG ABBRUCH – nichts geändert: Übungen je Lernkarte und Stufe nicht wie erwartet: %', pg_temp.mp_karten(); end if;
  v_rest := pg_temp.mp_rest();
  if v_zu = 'frei' then
    for r in select y.e, jsonb_agg(y.aj order by y.r) auf, count(*) n from mp_n y group by y.e order by y.e loop
      v_k := schule.aufgaben_einfuegen(r.e, r.auf);
      if v_k <> r.n then raise exception 'NACHTRAG ABBRUCH – nichts geändert: Einheit %: % von % Aufgaben eingefügt', r.e, v_k, r.n; end if;
    end loop;
    insert into schule.aufgabe_regel (aufgabe_id, regel) select a.id, y.regel from mp_n y join schule.aufgabe a on a.einheit_id = y.e and a.reihenfolge = y.r where y.regel is not null;
    insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel) select a.id, m.nr, m.art, m.luecke, m.wert, m.txt, m.fehlbild, m.regel from mp_f m join schule.aufgabe a on a.einheit_id = m.e and a.reihenfolge = m.r;
  end if;
  -- Selbstprüfung
  v_o := pg_temp.mp_ok();
  if v_o[1] <> 7 or v_o[2] <> 7 then fehler := fehler || format('Zielzustand nicht erreicht (%s belegt, %s genau wie im Paket)', v_o[1], v_o[2]); end if;
  if pg_temp.mp_karten() is distinct from v_kn then fehler := fehler || format('Übungen je Lernkarte und Stufe nach der Änderung: %s', pg_temp.mp_karten()); end if;
  if (select count(*) from schule.aufgabe_fehlbild z join schule.aufgabe a on a.id = z.aufgabe_id join mp_n y on y.e = a.einheit_id and y.r = a.reihenfolge) <> 10 then fehler := fehler || 'Zahl der Fehlbilder'; end if;
  if pg_temp.mp_rest() is distinct from v_rest then fehler := fehler || 'andere Aufgaben, Fehlbilder, Regeln oder Einheiten verändert'; end if;
  for r in select a.id, y.e, y.r, a as aufg from mp_n y join schule.aufgabe a on a.einheit_id = y.e and a.reihenfolge = y.r loop
    if (r.aufg).antworttyp = 'zahl' then
      if not coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace(((r.aufg).loesung->>'wert'), '.', ',')))->>'richtig')::boolean, false) then fehler := fehler || format('Einheit %s Platz %s: Lösung nicht richtig bewertet', r.e, r.r); end if;
      if coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace((((r.aufg).loesung->>'wert')::numeric + 1)::text, '.', ',')))->>'richtig')::boolean, true) then fehler := fehler || format('Einheit %s Platz %s: Lösung + 1 richtig bewertet', r.e, r.r); end if;
    else
      for v_k in 0 .. jsonb_array_length((r.aufg).antworten) - 1 loop
        if coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('index', v_k))->>'richtig')::boolean, false) is distinct from (v_k = ((r.aufg).loesung->>'index')::int) then fehler := fehler || format('Einheit %s Platz %s: Option %s falsch bewertet', r.e, r.r, v_k); end if;
      end loop;
    end if;
  end loop;
  for r in select a.id, f.e, f.r, f.nr, f.art, f.luecke, f.wert from mp_f f join schule.aufgabe a on a.einheit_id = f.e and a.reihenfolge = f.r order by a.id, f.nr loop
    select * into ag from schule.aufgabe where id = r.id;
    v_v := schule.fehlbild_probeantwort(ag, r.art, r.luecke::int, r.wert); v_b := schule.antwort_bewerten(ag, v_v);
    if not coalesce((v_b->>'format_ok')::boolean, false) or coalesce((v_b->>'richtig')::boolean, true) then fehler := fehler || format('Einheit %s Platz %s Fehlbild %s: %s nicht gültig und falsch', r.e, r.r, r.nr, v_v);
    elsif schule.fehlbild_finden(ag, v_v) is distinct from r.nr then fehler := fehler || format('Einheit %s Platz %s Fehlbild %s nicht wiedererkannt', r.e, r.r, r.nr); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'NACHTRAG ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:20], ' | '); end if;
  if v_probe then raise exception 'NACHTRAG PROBELAUF bestanden – Zustand %, ALLES zurückgerollt (nichts geändert)', v_zu; end if;
  raise notice 'NACHTRAG %', case when v_zu = 'frei' then 'eingespielt: 7 Aufgaben, 10 Fehlbilder, 7 Regeln' else 'schon eingespielt, nichts geändert' end;
end $mp$;
