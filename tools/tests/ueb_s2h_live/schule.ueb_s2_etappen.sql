CREATE OR REPLACE FUNCTION schule.ueb_s2_etappen(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- UEB-S2 (gegenüber UEB-S1 geändert/neu, alles andere wörtlich wie S1):
  --   aufgaben_danach/fehler_danach zählen jetzt auch Flugtest- und Korrekturaufgaben (pool test, korrektur; Zuordnung wie Übungsaufgaben: aufgabe.einheit_id + variante_gruppe = lernziel,
  --   Versuche mit oder ohne Testsitzung) seit der ersten Landung; Fehler = nicht richtig (bei Testsitzung gibt es keine Wertung „falsch“: schule.versuch_wertung liefert dort „test“); dazu getrennt aufgaben_danach_test/fehler_danach_test (nur dieser Teil). Knobel (bonus), Sicherung, Expeditionen nicht.
  --   wdh[]: fragen/fragen_falsch/fragen_tipp aus karte_stand.wdh_fragen für den Buchstaben (nur wenn dort gezählt wurde, sonst null; die Zahlen werden nie zurückgesetzt, gelten also über alle
  --   Landungen); weg = runde|misch|test|null (nur bestandene) NUR dort, wo die Position zeitlich belegt ist: Sprung-Zeiten (wdh_test_sprung) gegen wdh_erlass.am; Positionen vor dem Vermerk = Sprünge,
  --   die Position des Vermerks = dessen weg, spätere nur 'test', wenn alle weiteren bestandenen Positionen Sprünge waren; nie bei R1, R3-Rückgabe, Fehlstart, wieder aufgegangen, gesetzt, Rückfall.
  --   landung_alte_regel: selbst gelandet (nicht gesetzt) mit weniger eigenen Lösungen (karte_stand.gezaehlt bis zur Landung) als schule.karte_ziel heute verlangt; bei wieder gelandeten nur true, sonst null.
  -- UEB-S1: je Etappe, die sitzt (gelandet oder abgelegt): {"<einheit_id>": [ {lernziel, landung_am, landung_genau, landung_art, wieder_auf_am,
  --   aufgaben_bis, fehler_bis, aufgaben_danach, fehler_danach, wdh [5 x {name, status, fragen}], naechste_in} … ]} in der Reihenfolge der Etappen des Flugs.
  -- eigene Landung (Regel wie ZD-S2/KIND-S1): gesetzt_am UND wdh_gesetzt_am leer, landung_art da, landung.am = sitzt_am.
  -- gesetzt = gesetzt_am ODER wdh_gesetzt_am gefüllt (auch bei vorher eigener Landung): landung_art gesetzt, Datum = das frühere der beiden, keine Zahlen bis zur Landung.
  -- wieder: Etappe ging wieder auf und wurde erneut gelandet (geoeffnet_am < sitzt_am). Dann ist sitzt_am die LETZTE Landung; die erste wird aus Spuren geschätzt:
  --   früheste Wiederholungs-Sterne-Buchung (Bezug wdh:/wdh_erlass:/wdh_r1: <einheit>:<lernziel>:<Epoche>) oder früheste Mischkarte VOR dem Wiederöffnen
  --   (beides gibt es erst nach einer Landung, die Landung liegt also davor). Ohne Spur: gespeicherte Landung. landung_genau ist dann false.
  -- Zählung wie schule.landung_zaehlen: Bordkarten = Antwortzeilen ohne 2. Anlauf, Fehler = endgültige (versuch_wertung = falsch); bis = Übungsaufgaben ohne
  --   Mischkarten und Tests bis zur ersten Landung; danach = alles andere seit der Landung (Runden, Mischkarten, weiteres Üben) ohne Test-Antworten.
  -- Wiederholungen: wdh_stufe 0-4 = bestandene (oder erlassene); abgelegt (nichts mehr geplant, Stufe 4) = alle fünf. Erlassen, Zahl aus wdh_erlass.erlassen:
  --   normaler Erlass (WD-6: weg checkin/misch/test) = die Positionen direkt nach der ersten bestandenen (ab B);
  --   WDH-R1-Rückwirkung (weg rueckwirkung, Teil A und B) = die Positionen alte Stufe .. alte Stufe + erlassen - 1, alte Stufe aus schule.wdh_rueckwirkung_sicherung
  --   (nur die Zeile mit gleichem Zeitpunkt am wie der Vermerk, ohne zurueck_am). Fehlt sie: die LETZTEN erreichten Positionen, erlass_genau false.
  --   Zurückgegebene Stufen (WDH-R3, ändert wdh_erlass nicht) und alles andere Erreichte sind bestanden. Neue Landung/Wiederöffnen setzt wdh_erlass auf null (Trigger).
  --   Vorrang „bestanden“ (WDH-R3, nur wenn schule.wdh_zurueckgabe_sicherung existiert): hat R3 für die Etappe ret Stufen zurückgegeben (nachher - vorher, Zeile lauf wdh_r3 ohne
  --   zurueck_am, Landung seit R3 unverändert), sind die Positionen A.. bis ret bestanden – auch wenn der Erlass sie früher abdeckte. Erlass nur dort, wo nie bestanden wurde.
  --   Genau eine Position ist dran (die nächste), bei abgelegten keine.
  with k as (
    select ks.*, (ks.sitzt_am is not null and ks.geoeffnet_am is not null and ks.geoeffnet_am < ks.sitzt_am) wieder,
           (ks.gesetzt_am is null and ks.wdh_gesetzt_am is null and ks.landung_art is not null and (ks.landung->>'am') is not null
            and (ks.landung->>'am')::timestamptz = ks.sitzt_am) eigene,
           (ks.gesetzt_am is not null or ks.wdh_gesetzt_am is not null) gesetzt,
           case when jsonb_typeof(ks.wdh_erlass) = 'object' and (ks.wdh_erlass->>'erlassen') ~ '^[0-9]+$' then (ks.wdh_erlass->>'erlassen')::int else 0 end erl_n,
           coalesce(jsonb_typeof(ks.wdh_erlass) = 'object' and ks.wdh_erlass->>'weg' = 'rueckwirkung', false) rw,
           case when ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4 then 5 else ks.wdh_stufe end passed,
           (ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4) abgelegt,
           schule.karte_wdh_in(ks) wdh_in
      from schule.karte_stand ks where ks.lernender_id = p_l and ks.sitzt and ks.sitzt_am is not null),
  sp as (
    select k.einheit_id, k.lernziel, min(x.t) t
      from k join lateral (
             select to_timestamp(substring(s.bezug from ':([0-9]+)$')::bigint) t from schule.sterne s
              where s.lernender_id = p_l and s.grund = 'wdh' and s.bezug ~ ':[0-9]+$'
                and substring(s.bezug from '^(?:wdh|wdh_erlass|wdh_r1):(.*):[0-9]+$') = k.einheit_id::text || ':' || k.lernziel
             union all
             select v.am from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
              where v.lernender_id = p_l and v.misch and v.testsitzung_id is null and a.einheit_id = k.einheit_id and a.variante_gruppe = k.lernziel) x
             on x.t < k.geoeffnet_am
     where k.wieder group by k.einheit_id, k.lernziel),
  sc as (   -- WDH-R1-Rückwirkung: die alte Stufe vor dem Sprung, nur die Sicherungszeile DIESES Vermerks (gleiche Zeit am), nicht zurückgenommen
    select k.einheit_id, k.lernziel, (s.vorher->>'wdh_stufe')::int alt
      from k join schule.wdh_rueckwirkung_sicherung s on s.lauf = 'wdh_r1' and s.lernender_id = p_l and s.einheit_id = k.einheit_id and s.lernziel = k.lernziel
     where k.rw and s.zurueck_am is null and s.nachher->'wdh_erlass'->>'am' = k.wdh_erlass->>'am' and (s.vorher->>'wdh_stufe') ~ '^[0-9]+$'),
  f as (
    select k.*, sp.t spur, sc.alt erl_alt
      from k left join sp on sp.einheit_id = k.einheit_id and sp.lernziel = k.lernziel left join sc on sc.einheit_id = k.einheit_id and sc.lernziel = k.lernziel),
  g as (
    select f.*, case when f.gesetzt then least(f.gesetzt_am, f.wdh_gesetzt_am) when f.wieder then coalesce(f.spur, f.sitzt_am) else f.sitzt_am end l_zeit
      from f),
  z as (
    select g.einheit_id, g.lernziel,
           count(*) filter (where a.pool = 'uebung' and v.testsitzung_id is null and v.am <= g.l_zeit and not v.misch and coalesce(v.anlauf, 1) <> 2)::int ab,
           count(*) filter (where a.pool = 'uebung' and v.testsitzung_id is null and v.am <= g.l_zeit and not v.misch and not v.richtig and schule.versuch_wertung(v) = 'falsch')::int fb,
           count(*) filter (where a.pool = 'uebung' and v.testsitzung_id is null and v.am > g.l_zeit and coalesce(v.anlauf, 1) <> 2)::int ad,
           count(*) filter (where a.pool = 'uebung' and v.testsitzung_id is null and v.am > g.l_zeit and not v.richtig and schule.versuch_wertung(v) = 'falsch')::int fd,
           count(*) filter (where a.pool in ('test', 'korrektur') and v.am > g.l_zeit and coalesce(v.anlauf, 1) <> 2)::int adt,
           count(*) filter (where a.pool in ('test', 'korrektur') and v.am > g.l_zeit and coalesce(v.anlauf, 1) <> 2 and not v.richtig and (v.testsitzung_id is not null or schule.versuch_wertung(v) = 'falsch'))::int fdt
      from g join schule.aufgabe a on a.einheit_id = g.einheit_id and a.variante_gruppe = g.lernziel and a.pool in ('uebung', 'test', 'korrektur')
             join schule.versuch v on v.aufgabe_id = a.id and v.lernender_id = p_l
     group by g.einheit_id, g.lernziel),
  r3 as (select schule.ueb_s1_r3(p_l) m),
  tsp as (select schule.ueb_s2_spruenge(p_l) m),
  r0 as (
    select g.*, coalesce(z.ab, 0) ab,
           case when r3.m->(g.einheit_id::text || ':' || g.lernziel) is not null and g.sitzt_am < (r3.m->(g.einheit_id::text || ':' || g.lernziel)->>'am')::timestamptz
                then least(greatest((r3.m->(g.einheit_id::text || ':' || g.lernziel)->>'ret')::int, 0), g.passed) else 0 end ret, coalesce(z.fb, 0) fb, coalesce(z.ad, 0) ad, coalesce(z.fd, 0) fd, coalesce(z.adt, 0) adt, coalesce(z.fdt, 0) fdt,
           (select count(*) from jsonb_each_text(case when jsonb_typeof(g.gezaehlt) = 'object' then g.gezaehlt else '{}'::jsonb end) x
             where case when x.value ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' then x.value::timestamptz <= g.l_zeit else false end)::int n_at,
           schule.karte_ziel(g.einheit_id, g.lernziel) ziel,
           case when jsonb_typeof(tsp.m->'s') = 'object' then (select coalesce(array_agg(x::timestamptz order by x::timestamptz), '{}'::timestamptz[])
                  from jsonb_array_elements_text(coalesce(tsp.m->'s'->(g.einheit_id::text || ':' || g.lernziel), '[]'::jsonb)) x where x::timestamptz > g.sitzt_am) end jt,
           (jsonb_typeof(tsp.m->'s') = 'object' and jsonb_typeof(tsp.m->'a') = 'array' and not (tsp.m->'a' ? (g.einheit_id::text || ':' || g.lernziel))) beleg_ok,
           (jsonb_typeof(tsp.m->'rp') = 'array' and (tsp.m->>'rw0')::int = 0 and not coalesce((select (q->'neu'->>'w') = '1' from jsonb_array_elements(case when jsonb_typeof(tsp.m->'rp') = 'array' then tsp.m->'rp' else '[]'::jsonb end) q
                                                      where (q->>'am')::timestamptz <= g.sitzt_am order by (q->>'am')::timestamptz desc limit 1), false)
            and not exists (select 1 from jsonb_array_elements(case when jsonb_typeof(tsp.m->'rp') = 'array' then tsp.m->'rp' else '[]'::jsonb end) q
                             where (q->>'am')::timestamptz > g.sitzt_am and (q->'alt'->>'w' = '1' or q->'neu'->>'w' = '1'))) rf_ok,
           case when g.rw then coalesce(g.erl_alt, greatest(g.passed - g.erl_n, 0)) else 1 end erl_start,
           (select q.o from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality q(x, o)
             where e.id = g.einheit_id and q.x->>'lernziel' = g.lernziel limit 1) nr
      from g left join z on z.einheit_id = g.einheit_id and z.lernziel = g.lernziel cross join r3 cross join tsp),
  r1 as (   -- Weg der Wiederholung nur dort, wo die Position zeitlich belegt ist: nicht Rückwirkung (R1), keine R3-Rückgabe, nicht wieder aufgegangen, nicht gesetzt, nie abgelegt gewesen
            -- (Rückfall), Belege lesbar, Landung NACH WDH-R2 (WEG_AB, davor kann ein Stufenverlust nach der alten Rückfallregel Sprünge und Aufstiege vertauschen), Rückfallregel (wdh_rueckfall)
            -- seit der Landung nie an (rf_ok: heute 0 und laut Protokoll keine 1-Phase seit der Landung). Zeitpunkt der ersten fälligen Wiederholung = wdh_erlass.am.
    select r0.*, cardinality(r0.jt) nt,
           (not r0.rw and r0.ret = 0 and not r0.wieder and not r0.gesetzt and r0.beleg_ok and r0.rf_ok and r0.sitzt_am > timestamptz '2026-12-05T06:31:42.996498Z') wok,
           case when jsonb_typeof(r0.wdh_erlass) = 'object' and (r0.wdh_erlass->>'am') ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' then (r0.wdh_erlass->>'am')::timestamptz end e_am
      from r0),
  r2 as (
    select r1.*,
           (select count(*) from unnest(r1.jt) t where r1.e_am is not null and t < r1.e_am - interval '1 second')::int jk,
           (select count(*) from unnest(r1.jt) t where r1.e_am is not null and abs(extract(epoch from t - r1.e_am)) <= 1)::int j0,
           (select count(*) from unnest(r1.jt) t where r1.e_am is not null and t > r1.e_am + interval '1 second')::int ja
      from r1),
  r as (
    select r2.*,
           -- Fall 1: noch keine fällige Wiederholung (kein Vermerk): jede bestandene Position kam durch einen Sprung, wenn Sprünge = bestandene Positionen
           (r2.wok and r2.wdh_erlass is null and r2.passed > 0 and r2.nt = r2.passed) w_all,
           -- Fall 2: Vermerk der ersten fälligen Wiederholung, bestanden (kein Fehlstart): davor nur Sprünge (jk Positionen), dann die Buchung des Vermerks (checkin/misch/test),
           --   danach Sprünge nur, wenn ALLE weiteren bestandenen Positionen Sprünge waren (reihenfolgeunabhängig)
           case when r2.wok and jsonb_typeof(r2.wdh_erlass) = 'object' and (r2.wdh_erlass->>'bestanden') = 'true' and r2.e_am is not null
                     and case r2.wdh_erlass->>'weg' when 'checkin' then r2.j0 = 0 when 'misch' then r2.j0 = 0 when 'test' then r2.j0 = 1 else false end
                     and (r2.erl_n = 0 or r2.jk = 0) and r2.passed >= r2.jk + 1 + r2.erl_n then r2.jk end w_k,
           case r2.wdh_erlass->>'weg' when 'checkin' then 'runde' when 'misch' then 'misch' when 'test' then 'test' end w_pos
      from r2)
  select coalesce(jsonb_object_agg(q.e, q.j), '{}'::jsonb) from (
    select r.einheit_id::text e, jsonb_agg(jsonb_build_object(
             'lernziel', r.lernziel,
             'landung_am', schule.lern_datum(p_l, r.l_zeit),
             'landung_genau', not r.wieder or r.gesetzt,
             'landung_art', case when r.eigene then r.landung_art when r.gesetzt then 'gesetzt' end,
             'wieder_auf_am', case when r.wieder then schule.lern_datum(p_l, r.geoeffnet_am) end,
             'aufgaben_bis', case when r.gesetzt then null else r.ab end,
             'fehler_bis', case when r.gesetzt then null else r.fb end,
             'aufgaben_danach', r.ad + r.adt,
             'fehler_danach', r.fd + r.fdt,
             'aufgaben_danach_test', r.adt,
             'fehler_danach_test', r.fdt,
             'landung_alte_regel', case when r.gesetzt or coalesce(r.gezaehlt, '{}'::jsonb) = '{}'::jsonb then null when r.n_at < r.ziel then true when r.wieder then null else false end,
             'loesungen_bei_landung', case when r.gesetzt or r.wieder or coalesce(r.gezaehlt, '{}'::jsonb) = '{}'::jsonb then null else r.n_at end,
             'loesungen_ziel_heute', r.ziel,
             'wdh_test_spruenge', r.nt,
             'wdh', (select jsonb_agg(jsonb_build_object('name', chr(65 + i),
                       'fragen', case when jsonb_typeof(r.wdh_fragen) = 'object' and r.wdh_fragen ? chr(65 + i) and jsonb_typeof(r.wdh_fragen->chr(65 + i)) = 'object' then coalesce((r.wdh_fragen->chr(65 + i)->>'richtig')::int, 0) + coalesce((r.wdh_fragen->chr(65 + i)->>'falsch')::int, 0) + coalesce((r.wdh_fragen->chr(65 + i)->>'tipp')::int, 0) end,
                       'fragen_falsch', case when jsonb_typeof(r.wdh_fragen) = 'object' and r.wdh_fragen ? chr(65 + i) and jsonb_typeof(r.wdh_fragen->chr(65 + i)) = 'object' then coalesce((r.wdh_fragen->chr(65 + i)->>'falsch')::int, 0) end,
                       'fragen_tipp', case when jsonb_typeof(r.wdh_fragen) = 'object' and r.wdh_fragen ? chr(65 + i) and jsonb_typeof(r.wdh_fragen->chr(65 + i)) = 'object' then coalesce((r.wdh_fragen->chr(65 + i)->>'tipp')::int, 0) end,
                       'status', s.st,
                       'weg', case when s.st <> 'bestanden' then null when r.w_all then 'test'
                                   when r.w_k is not null then case when i < r.w_k then 'test' when i = r.w_k then r.w_pos
                                                                    when i >= r.w_k + 1 + r.erl_n and r.ja > 0 and r.ja = r.passed - r.w_k - 1 - r.erl_n then 'test' end end) order by i)
                       from generate_series(0, 4) i cross join lateral (select case when i < r.passed then case when i >= r.ret and i >= r.erl_start and i < r.erl_start + r.erl_n then 'erlassen' else 'bestanden' end
                                                                                    when i = r.passed then 'dran' else 'spaeter' end st) s),
             'erlass_genau', not (r.rw and r.erl_alt is null and r.erl_n > 0),
             'naechste_in', case when r.abgelegt then null else r.wdh_in end) order by r.nr nulls last, r.lernziel) j
      from r group by r.einheit_id) q;
$function$;
