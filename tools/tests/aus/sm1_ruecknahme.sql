-- SM1 Vorrats-Aufgaben des Mathe-Profis (Rücknahme). Erzeugt von tools/mp_pakete_sql.py – nicht von Hand ändern. Test: tools/tests/mp_pakete_test.py.
-- 14 Aufgaben Stufe 3 (Art verknuepfen, Antwort Zahl) für 4 Lernkarten in 3 Themen (Auswahl SM1-A: 6 der 20 zurückgestellt); Quelle inhalte/mathe-profi/schwer-1/ (Kennungen SM1-V001…V020 ohne zurückgestellte: V005, V012, V013, V014, V015, V016; deren Plätze bleiben frei); Einheiten 21 (gleichungen.formeln, max_r 0), 34 (terme.bruchterme, max_r 666), 112 (terme.potenzgesetze_ganzzahlig, max_r 112).
--   0 Auswahl, 14 Zahl, 28 Fehlbilder, 0 Regelzuordnungen. Plätze −1000·52 + Platz (vor dem Bestand). form = None (leer = Bestand), zaehlt wie in der Datei.
-- RÜCKNAHME (nur der Aufgaben dieses Pakets): löscht die 14 Aufgaben samt Fehlbildern. Bricht ab (nichts geändert), wenn an einer Aufgabe ein Versuch, eine Wiederholung,
--   Rückmeldung, Mischausgabe, ein Test oder „nicht schwer“ hängt (dann gesperrt statt gelöscht: von Hand entscheiden), wenn eine Aufgabe nicht dem Paket entspricht, oder wenn
--   danach die Zahlen je Lernkarte nicht wieder die erwarteten sind. Einheit wird kurz auf 'geprueft' und zurückgesetzt (aufgabe_schutz); Einheitszeile danach unverändert.
-- Alle 14 nicht mehr da -> „SM1 schon zurückgenommen, nichts geändert“.
do $mp$
declare
  v_d constant jsonb := $mpj$[{"nr":1,"k":"SM1-V017","e":21,"t":"gleichungen.formeln","max_r":0,"r":-51999,"lz":"geometrie","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"21","text":"bei a + c stehen geblieben und a nicht abgezogen","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"-0.5","text":"das Malnehmen mit 2 vergessen","fehlbild":null,"regel":null}],"a":{"l":"geometrie","t":"geometrie","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Für ein Trapez gilt A = (a + c) : 2 · h. Gegeben sind A = 52,5 cm², a = 11 cm und h = 5 cm. Wie lang ist c in Zentimetern?"},"o":{"wert":10},"h":"Stelle die Formel zuerst nach (a + c) um, bevor du einsetzt.","w":"Aus A = (a + c) : 2 · h folgt a + c = 2A : h = 2 · 52,5 : 5 = 21. Also c = 21 − 11 = 10 cm.","form":null,"zaehlt":"ja","r":-51999}},{"nr":2,"k":"SM1-V018","e":21,"t":"gleichungen.formeln","max_r":0,"r":-51998,"lz":"geometrie","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"4.5","text":"bei der Grundflaeche das Halbieren vergessen","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"5","text":"die Dreieckshoehe mit der Prismenhoehe verwechselt","fehlbild":null,"regel":null}],"a":{"l":"geometrie","t":"geometrie","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Ein Prisma hat ein Dreieck als Grundfläche: G = g · h_d : 2. Für das Prisma gilt V = G · h. Gegeben sind V = 180 cm³, g = 8 cm und h_d = 5 cm. Wie hoch ist das Prisma in Zentimetern?"},"o":{"wert":9},"h":"Rechne zuerst die Grundfläche aus, dann die Höhe.","w":"G = 8 · 5 : 2 = 20 cm². Aus V = G · h folgt h = V : G = 180 : 20 = 9 cm.","form":null,"zaehlt":"ja","r":-51998}},{"nr":3,"k":"SM1-V019","e":21,"t":"gleichungen.formeln","max_r":0,"r":-51997,"lz":"geometrie","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"200.96","text":"mit dem Durchmesser 8 statt dem Radius 4 gerechnet","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"25.12","text":"den Umfang als Flaeche abgeschrieben","fehlbild":null,"regel":null}],"a":{"l":"geometrie","t":"geometrie","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Ein Kreis hat den Umfang u = 25,12 cm. Rechne mit π ≈ 3,14. Wie groß ist seine Fläche in Quadratzentimetern?"},"o":{"wert":50.24},"h":"Aus dem Umfang bekommst du zuerst den Radius, nicht den Durchmesser.","w":"Aus u = 2πr folgt r = 25,12 : (2 · 3,14) = 4 cm. Dann A = πr² = 3,14 · 16 = 50,24 cm².","form":null,"zaehlt":"ja","r":-51997}},{"nr":4,"k":"SM1-V020","e":21,"t":"gleichungen.formeln","max_r":0,"r":-51996,"lz":"geometrie","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"10.8","text":"den Teil 4c vergessen","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"2.7","text":"5c und 4c zu 20c zusammengefasst","fehlbild":null,"regel":null}],"a":{"l":"geometrie","t":"geometrie","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Für die Oberfläche eines Quaders gilt O = 2 · (ab + ac + bc). Gegeben sind O = 148 cm², a = 5 cm und b = 4 cm. Wie lang ist c in Zentimetern?"},"o":{"wert":6},"h":"Setze a und b ein und fasse zuerst alles zusammen, was c enthält.","w":"O : 2 = 74 = 5 · 4 + 5c + 4c = 20 + 9c. Also 9c = 54 und c = 6 cm.","form":null,"zaehlt":"ja","r":-51996}},{"nr":5,"k":"SM1-V001","e":34,"t":"terme.bruchterme","max_r":666,"r":-51999,"lz":"erweitern","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"-9","text":"nur 3x mit (x − 3) malgenommen, die −6 vergessen","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"15","text":"beim Ausmultiplizieren ein Vorzeichen verloren","fehlbild":null,"regel":null}],"a":{"l":"erweitern","t":"erweitern","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Erweitere den Bruchterm (3x − 6) : (x + 4) so, dass im Nenner x² + x − 12 steht. Welche Zahl steht dann im Zähler vor x?"},"o":{"wert":-15},"h":"Zerlege zuerst den neuen Nenner in zwei Klammern. Eine davon ist der alte Nenner.","w":"x² + x − 12 = (x + 4)(x − 3), also wird mit (x − 3) erweitert. (3x − 6)(x − 3) = 3x² − 9x − 6x + 18 = 3x² − 15x + 18. Vor x steht −15.","form":null,"zaehlt":"ja","r":-51999}},{"nr":6,"k":"SM1-V002","e":34,"t":"terme.bruchterme","max_r":666,"r":-51998,"lz":"erweitern","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"11","text":"beide x-Glieder addiert statt subtrahiert","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"1","text":"das Minus vor dem x-Glied uebersehen","fehlbild":null,"regel":null}],"a":{"l":"erweitern","t":"erweitern","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Erweitere den Bruchterm (5 − 2x) : (x − 3) so, dass im Nenner x² − 9 steht. Welche Zahl steht dann im Zähler vor x?"},"o":{"wert":-1},"h":"x² − 9 ist eine binomische Formel. Welcher Faktor fehlt zum alten Nenner?","w":"x² − 9 = (x − 3)(x + 3), also wird mit (x + 3) erweitert. (5 − 2x)(x + 3) = 5x + 15 − 2x² − 6x = −2x² − x + 15. Vor x steht −1.","form":null,"zaehlt":"ja","r":-51998}},{"nr":7,"k":"SM1-V003","e":34,"t":"terme.bruchterme","max_r":666,"r":-51997,"lz":"erweitern","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"2","text":"den Zaehler nicht mit erweitert","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"-6","text":"statt mit −1 mit −3 erweitert","fehlbild":null,"regel":null}],"a":{"l":"erweitern","t":"erweitern","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Erweitere den Bruchterm (x + 2) : (3 − x) so, dass im Nenner x − 3 steht. Welche Zahl steht dann im Zähler ohne x?"},"o":{"wert":-2},"h":"3 − x und x − 3 unterscheiden sich nur im Vorzeichen.","w":"x − 3 = −(3 − x), also wird mit −1 erweitert. Der Zähler wird −(x + 2) = −x − 2. Ohne x steht −2.","form":null,"zaehlt":"ja","r":-51997}},{"nr":8,"k":"SM1-V004","e":34,"t":"terme.bruchterme","max_r":666,"r":-51996,"lz":"erweitern","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"8","text":"mit 2(x + 3) erweitert, die 2 doppelt gezaehlt","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"1","text":"nur den alten Zaehler abgeschrieben","fehlbild":null,"regel":null}],"a":{"l":"erweitern","t":"erweitern","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Erweitere den Bruchterm (x + 1) : (2x − 6) so, dass im Nenner 2x² − 18 steht. Welche Zahl steht dann im Zähler vor x?"},"o":{"wert":4},"h":"Klammere im neuen Nenner zuerst die 2 aus.","w":"2x² − 18 = 2(x² − 9) = 2(x − 3)(x + 3) und 2x − 6 = 2(x − 3). Erweitert wird mit (x + 3). (x + 1)(x + 3) = x² + 4x + 3. Vor x steht 4.","form":null,"zaehlt":"ja","r":-51996}},{"nr":9,"k":"SM1-V006","e":34,"t":"terme.bruchterme","max_r":666,"r":-51994,"lz":"multiplizieren","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"0.5","text":"3 − x wie x − 3 behandelt, also das Minus verloren","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"-2","text":"am Ende 2 : 1 statt 1 : 2 gerechnet","fehlbild":null,"regel":null}],"a":{"l":"multiplizieren","t":"multiplizieren","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Vereinfache so weit wie möglich: (3 − x) : (x² − 9) · (x + 3) : 2. Welche Zahl kommt heraus? Schreibe sie als Dezimalzahl."},"o":{"wert":-0.5},"h":"3 − x und x − 3 unterscheiden sich nur im Vorzeichen.","w":"x² − 9 = (x − 3)(x + 3) und 3 − x = −(x − 3). Also −(x − 3)(x + 3) : ((x − 3)(x + 3) · 2) = −1 : 2 = −0,5. Das x fällt ganz weg.","form":null,"zaehlt":"ja","r":-51994}},{"nr":10,"k":"SM1-V007","e":34,"t":"terme.bruchterme","max_r":666,"r":-51993,"lz":"multiplizieren","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"0.25","text":"das Minus beim Einsetzen verloren","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"2.25","text":"(x + 5) statt (x − 5) uebrig gelassen","fehlbild":null,"regel":null}],"a":{"l":"multiplizieren","t":"multiplizieren","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Vereinfache (x² − 25) : (x² + 10x + 25) · (x + 5) : x so weit wie möglich und setze dann x = 4 ein. Welche Zahl kommt heraus? Schreibe sie als Dezimalzahl."},"o":{"wert":-0.25},"h":"Im Nenner steht eine binomische Formel. Kürze erst, setze dann ein.","w":"x² − 25 = (x − 5)(x + 5) und x² + 10x + 25 = (x + 5)². Gekürzt bleibt (x − 5) : x. Für x = 4: (4 − 5) : 4 = −1 : 4 = −0,25.","form":null,"zaehlt":"ja","r":-51993}},{"nr":11,"k":"SM1-V008","e":34,"t":"terme.bruchterme","max_r":666,"r":-51992,"lz":"multiplizieren","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"0.8","text":"9 − a² wie a² − 9 behandelt, also das Minus verloren","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"-4","text":"den Nenner 3 + a vergessen","fehlbild":null,"regel":null}],"a":{"l":"multiplizieren","t":"multiplizieren","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Vereinfache (2a − 6) : a² · a³ : (9 − a²) so weit wie möglich und setze dann a = 2 ein. Welche Zahl kommt heraus? Schreibe sie als Dezimalzahl."},"o":{"wert":-0.8},"h":"Klammere oben die 2 aus und achte darauf, dass 9 − a² nicht a² − 9 ist.","w":"2a − 6 = 2(a − 3) und 9 − a² = (3 − a)(3 + a) = −(a − 3)(3 + a). Gekürzt bleibt −2a : (3 + a). Für a = 2: −4 : 5 = −0,8.","form":null,"zaehlt":"ja","r":-51992}},{"nr":12,"k":"SM1-V009","e":112,"t":"terme.potenzgesetze_ganzzahlig","max_r":112,"r":-51999,"lz":"exponent_und_potenz","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"6","text":"beide Hochzahlen von b positiv genommen","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"-2","text":"bei der ersten Klammer 2 · (−2) = −4 vergessen und nur −2 behalten","fehlbild":null,"regel":null}],"a":{"l":"exponent_und_potenz","t":"exponent_und_potenz","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Vereinfache (2a⁻³b²)⁻² · (4a²b⁻¹)². Welche Hochzahl steht am Ende bei b?"},"o":{"wert":-6},"h":"Zieh beide äußeren Hochzahlen zuerst in die Klammern hinein.","w":"(2a⁻³b²)⁻² = 2⁻² a⁶ b⁻⁴ und (4a²b⁻¹)² = 16 a⁴ b⁻². Zusammen: ¼ · 16 · a¹⁰ · b⁻⁶ = 4a¹⁰b⁻⁶. Bei b steht −6.","form":null,"zaehlt":"ja","r":-51999}},{"nr":13,"k":"SM1-V010","e":112,"t":"terme.potenzgesetze_ganzzahlig","max_r":112,"r":-51998,"lz":"exponent_und_potenz","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"-17","text":"beim Teilen die Hochzahlen addiert statt abgezogen","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"7","text":"die Minuszeichen der Hochzahlen weggelassen","fehlbild":null,"regel":null}],"a":{"l":"exponent_und_potenz","t":"exponent_und_potenz","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Vereinfache (2x⁻³)⁴ : (8x⁻⁵). Welche Hochzahl steht am Ende bei x?"},"o":{"wert":-7},"h":"Die äußere Hochzahl wird mit der inneren malgenommen, beim Teilen wird abgezogen.","w":"(2x⁻³)⁴ = 16x⁻¹². Geteilt durch 8x⁻⁵: 16 : 8 = 2 und −12 − (−5) = −7. Ergebnis 2x⁻⁷.","form":null,"zaehlt":"ja","r":-51998}},{"nr":14,"k":"SM1-V011","e":112,"t":"terme.potenzgesetze_ganzzahlig","max_r":112,"r":-51997,"lz":"exponent_und_potenz","regel":null,"fb":[{"nr":1,"art":"zahl","luecke":null,"wert":"4","text":"bei der zweiten Klammer das Vorzeichen nicht gedreht","fehlbild":null,"regel":null},{"nr":2,"art":"zahl","luecke":null,"wert":"6","text":"die zweite Klammer bei n ganz vergessen","fehlbild":null,"regel":null}],"a":{"l":"exponent_und_potenz","t":"exponent_und_potenz","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Vereinfache (5m⁻¹n³)² · (2mn⁻²)⁻¹. Welche Hochzahl steht am Ende bei n?"},"o":{"wert":8},"h":"Eine Klammer hoch −1 heißt: jede Hochzahl darin wechselt das Vorzeichen.","w":"(5m⁻¹n³)² = 25m⁻²n⁶ und (2mn⁻²)⁻¹ = ½ m⁻¹ n². Zusammen: 12,5 · m⁻³ · n⁸. Bei n steht 8.","form":null,"zaehlt":"ja","r":-51997}}]$mpj$::jsonb;
  v_bind constant jsonb := $mpj${"einheiten":[{"e":21,"t":"gleichungen.formeln","max_r":0,"block_frei":true,"lo":-52000},{"e":34,"t":"terme.bruchterme","max_r":666,"block_frei":true,"lo":-52000},{"e":112,"t":"terme.potenzgesetze_ganzzahlig","max_r":112,"block_frei":true,"lo":-52000}],"karten":{"21:geometrie":[7,15,12],"34:erweitern":[7,9,12],"34:multiplizieren":[6,8,11],"112:exponent_und_potenz":[7,12,10]}}$mpj$::jsonb;
  v_probe constant boolean := false;
  x jsonb; f jsonb; r record; q record; fehler text[] := '{}'; v_stop text[] := '{}'; v_n int; v_id bigint; v_da int := 0; v_zustand text; v_b jsonb; v_v jsonb;
  v_fp text; v_reg_vor jsonb; v_reg_nach jsonb; v_kind_vor jsonb; v_kind_nach jsonb; v_n_rg int := 0; v_n_fb int := 0; v_vp jsonb := '[]'::jsonb; v_kurz jsonb;
  v_takt_vor jsonb; v_takt_nach jsonb; v_st text; v_ids bigint[]; v_ref bigint; v_einheit jsonb; v_pruef int := 0;
begin
  perform set_config('lock_timeout', '3s', true); perform set_config('statement_timeout', '300s', true);
  -- 0. Vorbedingungen
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null
     or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null or to_regprocedure('schule.aufgabe_zaehlt(schule.aufgabe)') is null
     or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null
     or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.karte_ziel(bigint, text)') is null
     or not exists (select 1 from information_schema.columns where table_schema = 'schule' and table_name = 'aufgabe' and column_name = 'zaehlt')
     or position('zaehlt' in pg_get_functiondef('schule.aufgaben_einfuegen(bigint, jsonb)'::regprocedure)) = 0 then
    raise exception 'SM1 ABBRUCH – nichts geändert: Voraussetzung fehlt (RB-S, FT-S: form/zaehlt in aufgaben_einfuegen)'; end if;
  create temp table if not exists mp_zeile (nr int primary key, k text, e bigint, t text, max_r int, r int, lz text, regel text, fb jsonb, a jsonb) on commit drop;
  create temp table if not exists mp_neu (id bigint primary key, nr int) on commit drop;
  truncate mp_zeile; truncate mp_neu;   -- nur die Hilfstabellen dieser Sitzung
  insert into mp_zeile select (z->>'nr')::int, z->>'k', (z->>'e')::bigint, z->>'t', (z->>'max_r')::int, (z->>'r')::int, z->>'lz', z->>'regel', z->'fb', z->'a'
    from jsonb_array_elements(v_d) z;
  execute $mph$create or replace function pg_temp.mp_fp() returns text language plpgsql as $f$
declare v jsonb := '{}'; t text; s text;
begin
  v := v || jsonb_build_object('aufgabe', (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select id from mp_neu)));
  v := v || jsonb_build_object('aufgabe_fehlbild', (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x where x.aufgabe_id not in (select id from mp_neu)));
  v := v || jsonb_build_object('aufgabe_regel', (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x where x.aufgabe_id not in (select id from mp_neu)));
  foreach t in array array['karte_stand', 'lernziel_stand', 'sterne', 'route', 'testsitzung', 'versuch', 'misch_ausgabe', 'einheit', 'thema', 'etappe_text', 'zuordnung',
                           'reise_stadt', 'regel', 'aufgabe_vtest', 'ziel', 'ziel_cache', 'wdh_runde', 'wdh_runde_etappe', 'abgelegt'] loop
    if to_regclass('schule.' || t) is not null then
      execute format('select md5(coalesce(string_agg(x::text, %L order by x::text), %L)) from schule.%I x', '|', '', t) into s;
      v := v || jsonb_build_object(t, s);
    end if;
  end loop;
  return v::text;
end $f$;
create or replace function pg_temp.mp_fp_diff(p_vor text) returns text language sql as $f$
  select string_agg(k, ', ') from jsonb_each_text(pg_temp.mp_fp()::jsonb) n(k, v) where p_vor::jsonb->>k is distinct from n.v;
$f$;
-- Karten-Regeln je Etappe (müssen gleich bleiben) und Verstehens-Regel (VTEST-S2) je Etappe
create or replace function pg_temp.mp_regeln() returns jsonb language plpgsql as $f$
declare z record; v jsonb := '{}'; w jsonb;
begin
  for z in select distinct e, lz from mp_zeile order by e, lz loop
    w := jsonb_build_object('ziel', schule.karte_ziel(z.e, z.lz));
    if to_regprocedure('schule.karte_typen_noetig(bigint, text)') is not null then w := w || jsonb_build_object('typen_noetig', schule.karte_typen_noetig(z.e, z.lz)); end if;
    if to_regprocedure('schule.karte_schwer_noetig(bigint, text)') is not null then w := w || jsonb_build_object('schwer_noetig', schule.karte_schwer_noetig(z.e, z.lz)); end if;
    if to_regprocedure('schule.karte_anwenden_noetig(bigint, text)') is not null then w := w || jsonb_build_object('anwenden_noetig', schule.karte_anwenden_noetig(z.e, z.lz)); end if;
    if to_regprocedure('schule.karte_verstehen_noetig(bigint, text)') is not null then w := w || jsonb_build_object('verstehen_noetig', schule.karte_verstehen_noetig(z.e, z.lz)); end if;
    v := v || jsonb_build_object(z.e || ':' || z.lz, w);
  end loop;
  return v;
end $f$;
-- je Kind (liest nur): Stufen aller Flüge, Schuljahr (alle Schularten/Klassen), Ziel, nachbessern, Verstehens-Pflicht je neue Etappe, Etappen-Stand der drei Einheiten
create or replace function pg_temp.mp_kinder() returns jsonb language plpgsql as $f$
declare l record; z record; v jsonb := '[]'; vp jsonb; es jsonb; st text; sj text; ss text; zl text; nb text;
begin
  for l in select x.id from schule.lernender x order by x.id loop
    vp := '{}'; es := '{}';
    if to_regprocedure('schule.karte_verstehen_pflicht(schule.karte_stand, bigint, bigint, text)') is not null then
      for z in select distinct e, lz from mp_zeile order by e, lz loop
        vp := vp || jsonb_build_object(z.e || ':' || z.lz, (select schule.karte_verstehen_pflicht(k, l.id, z.e, z.lz)
                                                              from (select 1) d left join schule.karte_stand k on k.lernender_id = l.id and k.einheit_id = z.e and k.lernziel = z.lz));
      end loop;
    end if;
    if to_regprocedure('schule.etappen_stand(bigint, bigint)') is not null then
      for z in select distinct e from mp_zeile order by e loop es := es || jsonb_build_object(z.e::text, md5(coalesce(schule.etappen_stand(l.id, z.e)::text, ''))); end loop;
    end if;
    st := null; sj := null; ss := null; zl := null; nb := null;   -- optionale Funktionen je eigenem Zweig (erst beim Ausführen geplant)
    if to_regprocedure('schule.thema_stufe(bigint, bigint)') is not null then
      select md5(coalesce(string_agg(t.id || ':' || coalesce(schule.thema_stufe(l.id, t.id)::text, ''), '|' order by t.id), '')) into st from schule.thema t; end if;
    if to_regprocedure('schule.schuljahr_fluege_alle(bigint, boolean)') is not null then
      select md5(coalesce(string_agg(f::text, '|' order by f::text), '')) into sj from schule.schuljahr_fluege_alle(l.id, false) f; end if;
    if to_regprocedure('schule.schuljahr_stand(bigint)') is not null then ss := md5(coalesce(schule.schuljahr_stand(l.id)::text, '')); end if;
    if to_regprocedure('schule.ziel_rechnen(bigint)') is not null then zl := md5(coalesce((schule.ziel_rechnen(l.id) - 'gerechnet_am')::text, '')); end if;
    if to_regprocedure('schule.nachbessern(bigint)') is not null then nb := md5(coalesce(schule.nachbessern(l.id)::text, '')); end if;
    v := v || jsonb_build_object('l', l.id, 'stufen', st, 'schuljahr', sj, 'schuljahr_stand', ss, 'ziel', zl, 'nachbessern', nb,
      'verstehen_pflicht', vp, 'etappen_stand', es);
  end loop;
  return v;
end $f$;
$mph$;
  -- 1. Einheiten, Etappen, Bestand bis max_r (nur wenn noch nichts da ist: sonst stimmt der Bestand an den Karten nicht mehr)
  for r in select * from jsonb_to_recordset(v_bind->'einheiten') as y(e bigint, t text, max_r int, block_frei boolean, lo int) order by e loop
    perform 1 from schule.einheit en join schule.thema th on th.id = en.thema_id where en.id = r.e and th.schluessel = r.t and en.status = 'freigegeben' for share of en;   -- GENAU 'freigegeben' (Sperre bis zum Ende)
    if not found then
      fehler := fehler || format('Einheit %s gehört nicht zu %s oder ist nicht freigegeben (Status: %s)', r.e, r.t, coalesce((select en.status from schule.einheit en where en.id = r.e), 'nicht vorhanden')); continue; end if;
    if (select coalesce(max(reihenfolge), 0) from schule.aufgabe where einheit_id = r.e and pool = 'uebung' and reihenfolge <= r.max_r and reihenfolge not between r.lo and r.lo + 999) <> r.max_r then
      fehler := fehler || format('Einheit %s: Bestand bis max_r %s nicht wie erwartet', r.e, r.max_r); end if;
    for q in select distinct lz from mp_zeile where e = r.e loop
      if (select count(*) from schule.einheit en, jsonb_array_elements(en.inhalt->'etappen') y where en.id = r.e and y->>'lernziel' = q.lz) <> 1 then
        fehler := fehler || format('Einheit %s: Etappe %s nicht genau einmal', r.e, q.lz); end if;
    end loop;
  end loop;
  -- 2. Zustand
  for r in select * from mp_zeile loop
    select count(*), min(t.id) into v_n, v_id from schule.aufgabe t where t.einheit_id = r.e and t.reihenfolge = r.r;
    if v_n = 0 then continue; end if;
    if v_n = 1 and exists (select 1 from schule.aufgabe t where t.id = v_id and t.pool = 'uebung' and t.frage = r.a->'f' and t.variante_gruppe = r.lz
                              and t.antworttyp = r.a->>'y' and t.loesung = r.a->'o' and t.stufe = (r.a->>'s')::smallint) then
      v_da := v_da + 1; insert into mp_neu values (v_id, r.nr);
    else fehler := fehler || format('%s: Platz %s in Einheit %s schon belegt (fremde Aufgabe)', r.k, r.r, r.e); end if;
  end loop;
  v_zustand := case when v_da = 0 then 'alt' when v_da = 14 then 'neu' else 'teil' end;
  if v_zustand = 'teil' then fehler := fehler || format('Teilstand: %s von 14 schon da', v_da); end if;
  if cardinality(fehler) > 0 then raise exception 'SM1 ABBRUCH – nichts geändert: %', array_to_string(fehler[1:30], ' | '); end if;
  if v_zustand = 'alt' then raise notice 'SM1 schon zurückgenommen, nichts geändert'; return; end if;
  select array_agg(id order by id) into v_ids from mp_neu;
  -- Referenzen: hängt irgendetwas an den Aufgaben, wird nicht gelöscht
  for q in select tab, col from (values ('versuch', 'aufgabe_id'), ('wiederholung', 'aufgabe_id'), ('rueckmeldung', 'aufgabe_id'), ('misch_ausgabe', 'aufgabe_id'),
                                   ('aufgabe_vtest', 'aufgabe_id'), ('aufgabe_vtest', 'ersetzt_test'), ('aufgabe_nicht_schwer', 'aufgabe_id')) y(tab, col) loop
    if to_regclass('schule.' || q.tab) is not null then
      execute format('select count(*) from schule.%I where %I = any($1)', q.tab, q.col) into v_ref using v_ids;
      if v_ref > 0 then fehler := fehler || format('%s.%s: %s Verweise auf die Aufgaben', q.tab, q.col, v_ref); end if;
    end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'SM1 RÜCKNAHME ABBRUCH – nichts geändert: % (die Aufgaben sind schon in Gebrauch: von Hand sperren statt löschen)', array_to_string(fehler, ' | '); end if;
  v_fp := pg_temp.mp_fp();
  -- Löschen unter kurzer Entsperrung der Einheit (aufgabe_schutz, regelbezug_schutz), Einheitszeile danach unverändert
  for r in select distinct e from mp_zeile order by e loop
    select to_jsonb(en) into v_einheit from schule.einheit en where en.id = r.e;
    if v_einheit->>'status' is distinct from 'freigegeben' then raise exception 'SM1 RÜCKNAHME ABBRUCH – nichts geändert: Einheit % ist nicht freigegeben (Status: %)', r.e, v_einheit->>'status'; end if;
    update schule.einheit set status = 'geprueft' where id = r.e;
    delete from schule.aufgabe where id in (select n.id from mp_neu n join mp_zeile z on z.nr = n.nr where z.e = r.e);
    update schule.einheit set status = 'freigegeben' where id = r.e;
    if (select to_jsonb(en) from schule.einheit en where en.id = r.e) is distinct from v_einheit then fehler := fehler || format('Einheit %s: Zeile nach der Rücknahme verändert', r.e); end if;
  end loop;
  truncate mp_neu;
  if pg_temp.mp_fp() is distinct from v_fp then fehler := fehler || format('bestehende Daten verändert: %s', pg_temp.mp_fp_diff(v_fp)); end if;
  for r in select * from mp_zeile loop
    if exists (select 1 from schule.aufgabe t where t.einheit_id = r.e and t.reihenfolge = r.r) then fehler := fehler || format('%s: noch da', r.k); end if;
  end loop;
  if exists (select 1 from schule.aufgabe_fehlbild y where y.aufgabe_id = any(v_ids)) or exists (select 1 from schule.aufgabe_regel y where y.aufgabe_id = any(v_ids)) then
    fehler := fehler || 'Fehlbilder/Regeln der Aufgaben noch da'; end if;
  for q in select key k, value v from jsonb_each(v_bind->'karten') loop
    select jsonb_build_array(count(*) filter (where a.stufe = 1), count(*) filter (where a.stufe = 2), count(*) filter (where a.stufe = 3)) into v_v
      from schule.aufgabe a where a.einheit_id = split_part(q.k, ':', 1)::bigint and a.variante_gruppe = split_part(q.k, ':', 2) and a.pool = 'uebung' and a.freigegeben;
    if v_v is distinct from q.v then fehler := fehler || format('Lernkarte %s: Übungen je Stufe %s statt erwartet %s', q.k, v_v, q.v); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'SM1 RÜCKNAHME ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;
  raise notice 'SM1 zurückgenommen: % Aufgaben samt Fehlbildern gelöscht', cardinality(v_ids);
end $mp$;
