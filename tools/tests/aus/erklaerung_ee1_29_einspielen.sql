-- Erklärungs-Ergänzungen EE1-29 (Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false)): 29 Etappen in schule.einheit.inhalt (Wörterbuch bzw. Regel); ohne Nr. 26, 29, 32, 33. Erzeugt von tools/erklaerung_ee1_29.py.
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Bindung am Inhalt: md5 des Feldes (m_alt/m_neu).
-- Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe (false/true). Zweiter Lauf: schon eingespielt (md5 m_neu) = nichts schreiben.
-- Reihenfolge: Probe -> Einspielen -> danach python3 -I tools/erklaerung_ee1_29.py --themen (Themen-Dateien nachziehen).
do $ee1$
declare
  v_probe boolean := false;
  z record; r record; tab text; cnt bigint; v_f text[] := '{}'; v_xid xid; v_cur jsonb; v_neu jsonb; v_pa jsonb; v_vor jsonb; v_nach jsonb; v_soll jsonb;
  v_sql text; v_ids bigint[]; v_fp_vor text[]; v_fp_nach text[]; v_audit jsonb := '{}'; v_n int := 0; v_fertig int := 0; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  create temp table ee1_p on commit drop as select x.*, null::bigint e_id, null::int idx, null::bigint n, null::text zustand, null::jsonb neu from (values
    ('01', 'messen.koerper_berechnung', 'oberflaeche', 'woerter', false, $ej$["a, b, c", "Länge, Breite und Höhe des Quaders. Damit ist O = 2 · a · b + 2 · a · c + 2 · b · c."]$ej$::jsonb, '49fc98ffaa3e0ace780e4f363bb2cd3b', '7afb8679526dd12c66e7837242934ab4', null::jsonb),
    ('02', 'groessen.einheiten', 'masse', 'woerter', false, $ej$["mg", "Milligramm: 1 g = 1 000 mg. So wiegt man sehr Leichtes, etwa eine Tablette."]$ej$::jsonb, '533e2e2a28be05422053b8b56ce4ae41', '35353ddbdaebcf545054b5f07b9eb712', null::jsonb),
    ('03', 'stochastik.kombinatorik', 'baumdiagramm', 'woerter', false, $ej$["mit Zurücklegen", "die gezogene Kugel kommt zurück. Ohne Zurücklegen bleibt sie draußen: Beim nächsten Zug ist eine Kugel weniger da."]$ej$::jsonb, '1ef382a071ee787b0e251ca57727af3d', 'fbd2e7d886cc1cd4ab9336fb2f693e19', null::jsonb),
    ('04', 'stochastik.kombinatorik', 'grenzen', 'woerter', false, $ej$["Diagonale", "eine Strecke von einer Ecke zu einer anderen, die nicht direkt daneben liegt"]$ej$::jsonb, '94812b459ce6715b8a5a866cee14b086', '55cd2b9f41afab0cc6fb082f6c3af866', null::jsonb),
    ('05', 'messen.koerper_berechnung', 'zusammengesetzt', 'regel', false, $ej$"Wird etwas herausgesägt oder durchgebohrt, fallen außen Flächen weg und innen kommen neue dazu: Zähle beide."$ej$::jsonb, '24f6ff4406b671b81623568c520c525b', 'c4ffad976b73bda1c6a41b7f51da9a65', null::jsonb),
    ('06', 'stochastik.kombinatorik', 'systematisch', 'woerter', false, $ej$["Quersumme", "alle Ziffern einer Zahl zusammengezählt: 352 hat die Quersumme 3 + 5 + 2 = 10"]$ej$::jsonb, '7f270844d69a59b46de46de837793c45', '70521169b615d10f8fdfafafe136a3bc', null::jsonb),
    ('07', 'gleichungen.einfach', 'probe', 'woerter', false, $ej$["a", "ein Buchstabe wie x: Er steht für eine Zahl, die du erst herausfindest"]$ej$::jsonb, '0c94b26cf24d05959bc55d616a2054c1', '4af86db8cc2f1d06c639b2a9f927b1bd', null::jsonb),
    ('08', 'groessen.einheiten', 'massstab', 'woerter', false, $ej$["Grundriss", "die Zeichnung eines Zimmers oder Hauses von oben, wie ein Bauplan"]$ej$::jsonb, '67817455dd6bcc5d61f6b95ac15d2b0a', '48ff2dab77fdcba84ecf6bcf2281d0da', null::jsonb),
    ('09', 'messen.flaechen', 'einheiten', 'woerter', false, $ej$["Ar, Hektar", "die Namen zu a und ha: 1 a = 100 m², 1 ha = 100 a"]$ej$::jsonb, '8a499cd99b624a665729919fa46b6df6', 'fc925512448b88bf5c777950cae0fd04', null::jsonb),
    ('10', 'stochastik.kombinatorik', 'bedingungen', 'woerter', false, $ej$["Quersumme", "alle Ziffern einer Zahl zusammengezählt: 352 hat die Quersumme 3 + 5 + 2 = 10"]$ej$::jsonb, '3d8b6dec17d350451ebc4c27b1b5f2cb', 'a712f427c890ebec2fc77ea268ce0130', null::jsonb),
    ('11', 'messen.kreisberechnung', 'zusammengesetzt', 'woerter', false, $ej$["Sehne", "eine Strecke zwischen zwei Punkten auf dem Kreisrand"]$ej$::jsonb, 'fe1dc93f4ba7ec79fe9e8747f10944a7', 'bd44fe9482c563dd316d5e33a5ce786d', null::jsonb),
    ('12', 'messen.prisma_zylinder', 'prisma_volumen', 'woerter', false, $ej$[["Querschnitt", "die Fläche, die man sieht, wenn man das Prisma quer durchschneidet; beim geraden Prisma so groß wie die Grundfläche G"], ["Katheten", "die beiden Seiten am rechten Winkel eines Dreiecks"]]$ej$::jsonb, '56a80e6e60c8945137cc940c2656913b', 'f1414b5c41f81a350144edb905f55297', null::jsonb),
    ('13', 'messen.koerper_darstellung', 'netz', 'woerter', false, $ej$["Katheten", "die beiden Seiten am rechten Winkel; die Seite gegenüber heißt Hypotenuse"]$ej$::jsonb, '0b971f2f71c1b81ee7a225296f2fade7', '0ebcc8c05669e2d5711e74212f86768c', null::jsonb),
    ('14', 'funktionen.gebrochen', 'parameter', 'woerter', false, $ej$[["1. bis 4. Feld", "die vier Felder (Quadranten) des Koordinatensystems, gegen den Uhrzeigersinn gezählt: 1. rechts oben, 2. links oben, 3. links unten, 4. rechts unten"], ["punktsymmetrisch", "nach einer halben Drehung um einen Punkt sieht der Graph gleich aus. Dieser Punkt heißt Symmetriezentrum; hier ist es der Schnittpunkt der Asymptoten."]]$ej$::jsonb, 'e728aa2a85e43937c8ae8a6c0b7df49c', 'ed159e4d6fd877e39402a76b27b4220f', null::jsonb),
    ('15', 'gleichungen.formeln', 'ein_schritt', 'woerter', false, $ej$["Probe", "die gefundene Zahl einsetzen und nachrechnen, ob die Formel dann stimmt"]$ej$::jsonb, '3730df55757c6cb3e62d68acb67ef780', 'cc9eb2ab5a4b6d6f448c829fc446c523', null::jsonb),
    ('16', 'messen.kreisberechnung', 'sektor', 'woerter', false, $ej$[["Kreissektor", "ein anderes Wort für Kreisausschnitt"], ["Kreisdiagramm", "ein Kreis, der in Ausschnitte geteilt ist; jeder Ausschnitt zeigt einen Anteil"]]$ej$::jsonb, '63134b05c41d22986b0414250ba5813e', '8f497cde6782ccfb3273eaea40aad818', null::jsonb),
    ('17', 'gleichungen.formeln', 'geometrie', 'woerter', false, $ej$["Trapez", "ein Viereck mit zwei parallelen Seiten a und c. Fläche: A = (a + c) · h : 2"]$ej$::jsonb, 'ab6eae53d2138c6c1137284d79735c23', 'de531aae403581ddfb07043c9b918119', null::jsonb),
    ('18', 'funktionen.gebrochen', 'achsenpunkte', 'woerter', false, $ej$[["FE", "Flächeneinheiten: So viele Kästchen-Quadrate (1 mal 1) groß ist die Fläche."], ["hl", "Hektoliter: 1 hl = 100 l"]]$ej$::jsonb, '1c7c2908556bbf37c41266b74cdb75fb', '0456b3ace16bf2f0df906a2123119827', null::jsonb),
    ('19', 'stochastik.grundbegriffe', 'begriffe', 'woerter', false, $ej$["ohne Zurücklegen", "was gezogen ist, bleibt draußen. Beim zweiten Zug ist eins weniger da: aus 7 Kugeln erst 7, dann 6 Möglichkeiten."]$ej$::jsonb, '118d5d9c0f710315d4e5fa0a9138dbb1', 'fac827bebb1262b74242c72be336e533', null::jsonb),
    ('20', 'funktionen.gebrochen', 'asymptoten', 'regel', false, $ej$"Steht im Nenner x − 3, liegt die senkrechte Asymptote bei x = 3."$ej$::jsonb, 'eb8abfb8be627b852f6f0bf4ca213432', '3b0e858fb82155cb4f905d065c8e001e', null::jsonb),
    ('21', 'messen.kreisberechnung', 'flaeche', 'woerter', false, $ej$["36π", "heißt 36 · π. So schreibt man das genaue Ergebnis, ohne π auszurechnen."]$ej$::jsonb, '55bc26dec46f72c02818136f665a937b', '38ac06ed706cd382f9a1f67ecabc952b', null::jsonb),
    ('22', 'funktionen.gebrochen', 'beurteilen', 'woerter', false, $ej$["1. bis 4. Feld", "die vier Felder (Quadranten) des Koordinatensystems, gegen den Uhrzeigersinn gezählt: 1. rechts oben, 2. links oben, 3. links unten, 4. rechts unten"]$ej$::jsonb, 'b786e319df2da1a1d454cc155200a713', '422c287125ba7e82c523feece1289d56', null::jsonb),
    ('23', 'gleichungen.lgs2', 'grafisch', 'woerter', false, $ej$["FE", "Flächeneinheiten: So viele Kästchen-Quadrate (1 mal 1) groß ist die Fläche."]$ej$::jsonb, '83d914ad50a6f479b31f57a3ea9b59e8', '3821dd3f8f713cb75933cd1b116920a9', null::jsonb),
    ('24', 'groessen.indirekt', 'graph', 'woerter', false, $ej$["FE", "Flächeneinheiten: So viele Kästchen-Quadrate (1 mal 1) groß ist die Fläche."]$ej$::jsonb, '5a8d9b7b60e8d8c5cf6fe25048acffdf', '61896a3b1d8941ca0d7b529fc8e2474e', null::jsonb),
    ('25', 'groessen.indirekt', 'produkt', 'woerter', false, $ej$["=120/A2", "eine Formel in der Tabellenkalkulation: Die Zelle rechnet 120 geteilt durch die Zahl, die in Zelle A2 steht"]$ej$::jsonb, 'ddc7d09dacd50ac58ff3d0710265271c', '97ab59b197c27d5ef53020f1222aaa3f', null::jsonb),
    ('27', 'messen.prisma_zylinder', 'cavalieri', 'woerter', false, $ej$["h_D", "die Höhe im Dreieck (D wie Dreieck), nicht die Körperhöhe h"]$ej$::jsonb, '560eea4d1b33ed6314fc2d68610f14a3', '0004374196b71c4e3415840b2bc424c0', null::jsonb),
    ('28', 'gleichungen.ungleichungen', 'umdrehen', 'woerter', true, $ej$["Zeichen umdrehen", "aus < wird >, aus > wird <, aus ≤ wird ≥, aus ≥ wird ≤"]$ej$::jsonb, 'd9390cd7aa21cceac5ec9d33ab500a88', '5afba65f2de676cceb288b7378b1ac1d', $ej$["Zeichen umdrehen", "aus < wird >, aus ≤ wird ≥"]$ej$::jsonb),
    ('30', 'raum.pyramide_kegel_kugel', 'kugel', 'woerter', false, $ej$["π", "die Kreiszahl. Rechne mit der π-Taste oder mit 3,14."]$ej$::jsonb, '4187fe9947d7a6a34d8e3f9637b84e4f', '30584fd7456bea14bd27193725b45b30', null::jsonb),
    ('31', 'raum.pyramide_kegel_kugel', 'kegel_mantel', 'regel', false, $ej$"Oberfläche: O = π · r² + π · r · s, also Boden plus Mantel."$ej$::jsonb, 'd1ca839bf0dfa61f62b73f65eabc8b18', '73db959331a6819242438b4c50c76435', null::jsonb)
  ) x(k, th, lz, feld, ers, zus, m_alt, m_neu, alt_paar);
  v_sql := $q$select array[
    (select md5(coalesce(string_agg(md5((to_jsonb(e) - 'inhalt')::text), '|' order by e.id), '')) from schule.einheit e),
    (select md5(coalesce(string_agg(md5(e.inhalt::text), '|' order by e.id), '')) from schule.einheit e where e.id not in (select e_id from ee1_p)),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.id), '')) from schule.aufgabe x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
    (select md5(coalesce(string_agg(md5((e.inhalt - 'etappen')::text), '|' order by e.id), '')) from schule.einheit e where e.id in (select e_id from ee1_p)),
    (select md5(coalesce(string_agg(md5(case when p.k is null then x.et::text else (x.et - p.feld)::text end), '|' order by e.id, x.o), ''))
       from schule.einheit e cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o)
       left join ee1_p p on p.e_id = e.id and p.idx = x.o - 1 where e.id in (select e_id from ee1_p))]$q$;
  for i in 1..2 loop
    update ee1_p p set (n, e_id, idx) = (select count(*), min(e.id), min(x.o - 1) from schule.thema t join schule.einheit e on e.thema_id = t.id and e.status <> 'ersetzt'
       cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o)
       where t.schluessel in (p.th, p.th || '_teil2', p.th || '_teil3') and x.et->>'lernziel' = p.lz);
    if i = 1 then perform 1 from schule.einheit where id in (select e_id from ee1_p where e_id is not null) order by id for no key update;
      v_ids := array(select distinct e_id from ee1_p order by 1);
    elsif v_ids is distinct from array(select distinct e_id from ee1_p order by 1) then
      raise exception 'EE1-29 ABBRUCH, nichts geändert: Ziel-Einheiten nach dem Sperren andere als vorher (vorher %, jetzt %)', v_ids, array(select distinct e_id from ee1_p order by 1); end if;
  end loop;
  select array_agg(format('%s: %s Treffer für Etappe %s in %s, erwartet genau 1', k, n, lz, th) order by k) into v_f from ee1_p where n is distinct from 1;
  if v_f is not null then raise exception 'EE1-29 ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_f := '{}';
  for z in select * from ee1_p order by k loop
    select e.inhalt->'etappen'->z.idx->z.feld into v_cur from schule.einheit e where e.id = z.e_id;
    if md5(v_cur::text) is not distinct from z.m_neu then update ee1_p set zustand = 'fertig' where k = z.k; v_fertig := v_fertig + 1;
    elsif md5(v_cur::text) is not distinct from z.m_alt then
      v_pa := case when z.feld = 'regel' then null when jsonb_typeof(z.zus->0) = 'string' then jsonb_build_array(z.zus) else z.zus end;
      v_neu := case when z.ers then (select jsonb_agg(case when w->>0 = z.zus->>0 then z.zus else w end order by o) from jsonb_array_elements(v_cur) with ordinality x(w, o))
                    when z.feld = 'regel' then to_jsonb((v_cur#>>'{}') || ' ' || (z.zus#>>'{}')) else v_cur || v_pa end;
      if md5(v_neu::text) is distinct from z.m_neu then v_f := v_f || format('%s: Soll-Feld ergibt nicht den erwarteten md5 (Wortlaut oder Aufbau weicht ab)', z.k);
      elsif not z.ers and z.feld = 'woerter' and exists (select 1 from jsonb_array_elements(v_cur) w, jsonb_array_elements(v_pa) n where w->>0 = n->>0) then
        v_f := v_f || format('%s: Wort schon im Wörterbuch (Kollision), nichts ersetzt', z.k);
      else update ee1_p set zustand = 'neu', neu = v_neu where k = z.k; end if;
    else v_f := v_f || format('%s: Einheit %s, Etappe %s, Feld %s weicht vom erwarteten Ausgangszustand ab (md5 %s, erwartet %s oder %s): %s', z.k, z.e_id, z.lz, z.feld,
         coalesce(md5(v_cur::text), 'NULL'), z.m_alt, z.m_neu, left(coalesce(v_cur::text, 'NULL'), 200)); end if;
  end loop;
  if array_length(v_f, 1) > 0 then raise exception 'EE1-29 ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;

  execute v_sql into v_fp_vor;
  for r in select distinct e_id from ee1_p where zustand = 'neu' order by e_id loop
    select to_jsonb(e) into v_vor from schule.einheit e where e.id = r.e_id;
    v_soll := v_vor->'inhalt';
    for z in select * from ee1_p where e_id = r.e_id and zustand = 'neu' order by k loop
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
  for z in select * from ee1_p order by k loop
    select e.inhalt->'etappen'->z.idx->z.feld into v_cur from schule.einheit e where e.id = z.e_id;
    v_pa := case when z.feld = 'regel' then null when jsonb_typeof(z.zus->0) = 'string' then jsonb_build_array(z.zus) else z.zus end;
    if md5(v_cur::text) is distinct from z.m_neu then v_f := v_f || format('%s: Endzustand md5 stimmt nicht', z.k);
    elsif (case when z.feld = 'regel' then (length(v_cur#>>'{}') - length(replace(v_cur#>>'{}', z.zus#>>'{}', ''))) / length(z.zus#>>'{}')
           else (select count(*) from jsonb_array_elements(v_cur) w, jsonb_array_elements(v_pa) n where w->>0 = n->>0) end)
         is distinct from (case when z.feld = 'regel' then 1 else jsonb_array_length(v_pa) end) then v_f := v_f || format('%s: Ergänzung nicht genau einmal enthalten', z.k); end if;
  end loop;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_n = 0 then '{}'::jsonb else jsonb_build_object('einheit', (select count(distinct e_id) from ee1_p where zustand = 'neu')) end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'EE1-29 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('ergaenzungen', (select count(*) from ee1_p), 'neu', v_n, 'schon_ergaenzt', v_fertig,
    'einheiten_geaendert', (select count(distinct e_id) from ee1_p where zustand = 'neu'), 'schreibzeilen_je_tabelle', v_audit, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (EE1-29): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;
  raise notice 'EE1-29 eingespielt: %', v_bericht::text;
end $ee1$;
