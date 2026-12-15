-- EE1-Nacharbeit (Einspielen; mit v_probe = true Probelauf, der ALLES zurückrollt): 7 Erklärkarten-Texte (Nr. 26, 29, 32, 33 neu; 12, 20, 30 präzisiert), 10 Felder in schule.einheit.inhalt (etappen[].woerter/regel/schritte/fehler/einstieg).
-- Erzeugt von tools/ee1_nacharbeit.py; Beschreibung: inhalte/plan/ee1-nacharbeit.md. NICHT ohne den ausdrücklichen Satz des Projektleiters einspielen.
-- Aufruf: begin; set local statement_timeout = '120s'; do-Block mit execute des Pakettextes; commit;  (frische Transaktion, ohne eigene Schreibvorgänge davor)
-- Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand (md5) = nichts schreiben. Danach: python3 -I tools/ee1_nacharbeit.py --themen --pruefen.
-- Bindung: md5 des jsonb-Textes je Feld, Einheit-ID und Version laut tools/ee1_nacharbeit_bindung.json; alles andere = Abbruch ohne Änderung.
do $ee1n$
declare
  v_probe boolean := false;
  z record; r record; tab text; cnt bigint; v_f text[] := '{}'; v_xid xid; v_cur jsonb; v_ver text; v_neu jsonb; v_vor jsonb; v_nach jsonb; v_soll jsonb;
  v_sql text; v_ids bigint[]; v_fp_vor text[]; v_fp_nach text[]; v_audit jsonb := '{}'; v_n int := 0; v_fertig int := 0; v_bericht jsonb;
begin
  if pg_current_xact_id_if_assigned() is not null then
    raise exception 'EE1-NA ABBRUCH, nichts geändert: Die Transaktion hat schon eine Transaktions-ID (frühere Schreibvorgänge oder verkettete Pakete). Paket allein in frischer Transaktion ausführen.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  create temp table ee1_n on commit drop as select x.*, null::bigint e_id, null::int idx, null::bigint tz, null::text zustand, null::jsonb neu from (values
    ('26/woerter', '26', 'groessen.indirekt', 'unterscheiden', 'woerter', 2::int, 0::int, $ej$[["=A2*B2", "Schreibe in C2 die Formel =A2*B2. Sie multipliziert die Zahlen in A2 und B2. A2 bedeutet Spalte A, Zeile 2. Kopierst du die Formel eine Zeile nach unten, steht in C3 automatisch =A3*B3."]]$ej$::jsonb, 'ff1f013aa0c75f240fc5fadda5a9b2c9', '8249e27b698fa5b1ad5a708aad429c47', 7::bigint, '1'::text),
    ('29/regel', '29', 'funktionen.trig', 'bogenmass', 'regel', null::int, null::int, $ej$"360° entsprechen 2π, also 180° = π. Umrechnen: ⟦Bogenmaß = Grad · π : 180°⟧. Beim Radius r ist der Bogen r-mal so lang. Zurück ins Gradmaß: π steht für 180°. Aus π/3 wird 180° : 3 = 60°. Bei einer Dezimalzahl rechnest du Grad = Bogenmaß · 180° : π, zum Beispiel 2 · 180° : π ≈ 114,6°."$ej$::jsonb, '2c7c929546b94df8dadc7b5e1dedf197', '3b053b68e72bf78418fd42e59c54979a', 62::bigint, '1'::text),
    ('32/schritte', '32', 'trigo.rechtwinklig', 'seite', 'schritte', 4::int, 0::int, $ej$[{"text": "Neue Aufgabe: Die Gegenkathete ist genau 5,7 m lang, der Winkel α beträgt 35°. Wie lang ist die Hypotenuse c? Aus sin 35° = 5,7 m : c folgt c = 5,7 m : sin 35° ≈ 9,9 m. Das ist länger als die Gegenkathete."}]$ej$::jsonb, '06d0acedc1255bbe584d974f90dbf6d4', 'f82cf38d12b8354d1b800204bfe30a72', 38::bigint, '1'::text),
    ('33/regel', '33', 'zahlen.schranken', 'produkt', 'regel', null::int, null::int, $ej$"Bei positiven Größen gilt: Obere Schranke für das Produkt = ⟦obere · obere⟧. Für den Quotienten Länge : Breite teilst du für die untere Schranke die kleinste mögliche Länge durch die obere Schranke der Breite. Für die obere Schranke rechnest du umgekehrt mit der oberen Schranke der Länge und der unteren der Breite."$ej$::jsonb, '09b9cec25fae016c61eb72a9fe943f5b', 'fa3089dc9bf399405f2d8a6a0dd63395', 91::bigint, '1'::text),
    ('33/schritte', '33', 'zahlen.schranken', 'produkt', 'schritte', 0::int, 4::int, $ej$[{"bild": {"typ": "figur", "linien": [["_A", "_B", "8,5 cm"], ["_B", "_C", "5,5 cm"], ["_C", "_D"], ["_D", "_A"]], "punkte": {"_A": [0, 0], "_B": [8.5, 0], "_C": [8.5, 5.5], "_D": [0, 5.5]}, "flaeche": ["_A", "_B", "_C", "_D"]}, "text": "Die Fläche ist mindestens 33,75 cm² (wird erreicht) und kleiner als ⟦46,75 cm²⟧ (wird nicht erreicht); das Rechteck im Bild, 8,5 cm · 5,5 cm, zeigt diese Grenze. Länge : Breite ist größer als 7,5 : 5,5 = 15/11 und kleiner als 8,5 : 4,5 = 17/9. Beide Grenzen des Quotienten sind ausgeschlossen."}, {"bild": {"typ": "figur", "linien": [["_A", "_B", "7,5 cm"], ["_B", "_C", "4,5 cm"], ["_C", "_D"], ["_D", "_A"]], "punkte": {"_A": [0, 0], "_B": [7.5, 0], "_C": [7.5, 4.5], "_D": [0, 4.5]}, "flaeche": ["_A", "_B", "_C", "_D"]}, "text": "Kleinste Fläche: 7,5 cm · 4,5 cm = 33,75 cm²."}, {"text": "Bei positiven Größen ist die obere Schranke für a : b die obere Schranke von a geteilt durch die untere Schranke von b, sofern diese positiv ist."}]$ej$::jsonb, 'b2064beb6b121cc161d872777bbbe430', '82352929e526c9d756285114208d0ffd', 91::bigint, '1'::text),
    ('12/woerter', '12', 'messen.prisma_zylinder', 'prisma_volumen', 'woerter', 3::int, 1::int, $ej$[["Querschnitt", "die Fläche, die entsteht, wenn du das Prisma parallel zur Grundfläche durchschneidest. Beim geraden Prisma ist sie überall so groß wie die Grundfläche G."]]$ej$::jsonb, 'f1414b5c41f81a350144edb905f55297', 'a8af8c7940d1e5dc1084b7574cbc87a1', 94::bigint, '1'::text),
    ('20/regel', '20', 'funktionen.gebrochen', 'asymptoten', 'regel', null::int, null::int, $ej$"Für f(x) = a/(x + b) + c mit a ≠ 0 sind die Asymptoten ⟦x = −b⟧ und ⟦y = c⟧. Steht unten x − 3, ist die senkrechte Asymptote x = 3."$ej$::jsonb, '3b0e858fb82155cb4f905d065c8e001e', 'f37e033b8981be53dede4f754a9da7be', 15::bigint, '1'::text),
    ('30/woerter', '30', 'raum.pyramide_kegel_kugel', 'kugel', 'woerter', 3::int, 1::int, $ej$[["π", "die Kreiszahl, etwa 3,14159… Am genauesten rechnest du mit der π-Taste. 3,14 ist nur ein Näherungswert, das Ergebnis weicht ein wenig ab."]]$ej$::jsonb, '30584fd7456bea14bd27193725b45b30', '77c4c37c3cc41d0fb14c7e9e49cfd72b', 65::bigint, '1'::text),
    ('33/fehler', '33', 'zahlen.schranken', 'produkt', 'fehler', null::int, null::int, $ej$"Obere Schranke für die Geschwindigkeit = obere Wegschranke geteilt durch die positive untere Zeitschranke. Obere Strecke : obere Zeit ist falsch, denn durch ⟦weniger⟧ teilen ergibt mehr."$ej$::jsonb, 'c12b265830e63ce2544884793a348c9e', 'b6be8f62719832404be93358f248a3f9', 91::bigint, '1'::text),
    ('33/einstieg', '33', 'zahlen.schranken', 'produkt', 'einstieg', null::int, null::int, $ej$"Eine Fliese ist 8 cm lang und 5 cm breit, beides auf ganze cm gerundet. Wie klein kann die Fläche sein und unter welcher Grenze bleibt sie? Man rechnet mit den ⟦Schranken⟧."$ej$::jsonb, 'da42b9b907ac53676bd725731e5bae2f', 'be77761b2cbb8362a6d75fc043a459e6', 91::bigint, '1'::text)
  ) x(fk, k, th, lz, feld, s, n, ins, m_von, m_nach, e_soll, ver);
  v_sql := $q$select array[
    (select md5(coalesce(string_agg(md5((to_jsonb(e) - 'inhalt')::text), '|' order by e.id), '')) from schule.einheit e),
    (select md5(coalesce(string_agg(md5(e.inhalt::text), '|' order by e.id), '')) from schule.einheit e where e.id not in (select e_id from ee1_n)),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.id), '')) from schule.aufgabe x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
    (select md5(coalesce(string_agg(md5((e.inhalt - 'etappen')::text), '|' order by e.id), '')) from schule.einheit e where e.id in (select e_id from ee1_n)),
    (select md5(coalesce(string_agg(md5((x.et - coalesce((select array_agg(p.feld) from ee1_n p where p.e_id = e.id and p.idx = x.o - 1), '{}'::text[]))::text), '|' order by e.id, x.o), ''))
       from schule.einheit e cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o) where e.id in (select e_id from ee1_n))]$q$;
  for i in 1..2 loop
    update ee1_n p set (tz, e_id, idx) = (select count(*), min(e.id), min(x.o - 1) from schule.thema t join schule.einheit e on e.thema_id = t.id and e.status <> 'ersetzt'
       cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o)
       where t.schluessel in (p.th, p.th || '_teil2', p.th || '_teil3') and x.et->>'lernziel' = p.lz);
    if i = 1 then perform 1 from schule.einheit where id in (select e_id from ee1_n where e_id is not null) order by id for no key update;
      v_ids := array(select distinct e_id from ee1_n order by 1);
    elsif v_ids is distinct from array(select distinct e_id from ee1_n order by 1) then
      raise exception 'EE1-NA ABBRUCH, nichts geändert: Ziel-Einheiten nach dem Sperren andere als vorher (vorher %, jetzt %)', v_ids, array(select distinct e_id from ee1_n order by 1); end if;
  end loop;
  select array_agg(format('Nr. %s: %s Treffer für Etappe %s in %s, erwartet genau 1', k, tz, lz, th) order by fk) into v_f from ee1_n where tz is distinct from 1;
  if v_f is not null then raise exception 'EE1-NA ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_f := '{}';
  for z in select * from ee1_n order by fk loop
    select e.inhalt->'etappen'->z.idx->z.feld, to_jsonb(e)->>'version' into v_cur, v_ver from schule.einheit e where e.id = z.e_id;
    if z.e_id is distinct from z.e_soll then v_f := v_f || format('%s: Einheit %s, gebunden war %s', z.fk, z.e_id, z.e_soll);
    elsif md5(v_cur::text) is not distinct from z.m_nach then update ee1_n set zustand = 'fertig' where fk = z.fk; v_fertig := v_fertig + 1;
    elsif md5(v_cur::text) is not distinct from z.m_von then
      if v_ver is distinct from z.ver then v_f := v_f || format('%s: Version der Einheit %s ist %s, gebunden war %s', z.fk, z.e_id, coalesce(v_ver, 'NULL'), coalesce(z.ver, 'NULL'));
      else
        v_neu := case when z.s is null then z.ins else (select coalesce(jsonb_agg(w order by g, o), '[]'::jsonb) from (
            select w, o, 1 g from jsonb_array_elements(v_cur) with ordinality a(w, o) where o <= z.s
            union all select w, o, 2 from jsonb_array_elements(z.ins) with ordinality b(w, o)
            union all select w, o, 3 from jsonb_array_elements(v_cur) with ordinality c(w, o) where o > z.s + z.n) t) end;
        if md5(v_neu::text) is distinct from z.m_nach then v_f := v_f || format('%s: Soll-Feld ergibt nicht den erwarteten md5', z.fk);
        else update ee1_n set zustand = 'arbeit', neu = v_neu where fk = z.fk; end if;
      end if;
    else v_f := v_f || format('%s: Einheit %s, Etappe %s, Feld %s weicht vom erwarteten Zustand ab (md5 %s, erwartet %s oder %s): %s', z.fk, z.e_id, z.lz, z.feld,
         coalesce(md5(v_cur::text), 'NULL'), z.m_von, z.m_nach, left(coalesce(v_cur::text, 'NULL'), 200)); end if;
  end loop;
  if v_fertig > 0 and v_fertig < (select count(*) from ee1_n) then v_f := v_f || format('gemischter Zustand: %s Felder schon im Zielzustand, %s nicht', v_fertig, (select count(*) from ee1_n) - v_fertig); end if;
  if array_length(v_f, 1) > 0 then raise exception 'EE1-NA ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  execute v_sql into v_fp_vor;
  for r in select distinct e_id from ee1_n where zustand = 'arbeit' order by e_id loop
    select to_jsonb(e) into v_vor from schule.einheit e where e.id = r.e_id;
    v_soll := v_vor->'inhalt';
    for z in select * from ee1_n where e_id = r.e_id and zustand = 'arbeit' order by fk loop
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
  for z in select * from ee1_n order by fk loop
    select e.inhalt->'etappen'->z.idx->z.feld into v_cur from schule.einheit e where e.id = z.e_id;
    if md5(v_cur::text) is distinct from z.m_nach then v_f := v_f || format('%s: Endzustand md5 stimmt nicht', z.fk); end if;
  end loop;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_n = 0 then '{}'::jsonb else jsonb_build_object('einheit', (select count(distinct e_id) from ee1_n where zustand = 'arbeit')) end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'EE1-NA ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('felder', (select count(*) from ee1_n), 'geaendert', v_n, 'schon_im_zielzustand', v_fertig,
    'einheiten_geaendert', (select count(distinct e_id) from ee1_n where zustand = 'arbeit'), 'schreibzeilen_je_tabelle', v_audit, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (EE1-NA Einspielen): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice 'EE1-NA Einspielen fertig: %', v_bericht::text;
end $ee1n$;
