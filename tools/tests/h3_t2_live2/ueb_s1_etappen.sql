CREATE OR REPLACE FUNCTION schule.ueb_s1_etappen(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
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
           count(*) filter (where v.am <= g.l_zeit and not v.misch and coalesce(v.anlauf, 1) <> 2)::int ab,
           count(*) filter (where v.am <= g.l_zeit and not v.misch and not v.richtig and schule.versuch_wertung(v) = 'falsch')::int fb,
           count(*) filter (where v.am > g.l_zeit and coalesce(v.anlauf, 1) <> 2)::int ad,
           count(*) filter (where v.am > g.l_zeit and not v.richtig and schule.versuch_wertung(v) = 'falsch')::int fd
      from g join schule.aufgabe a on a.einheit_id = g.einheit_id and a.variante_gruppe = g.lernziel and a.pool = 'uebung'
             join schule.versuch v on v.aufgabe_id = a.id and v.lernender_id = p_l and v.testsitzung_id is null
     group by g.einheit_id, g.lernziel),
  r3 as (select schule.ueb_s1_r3(p_l) m),
  r as (
    select g.*, coalesce(z.ab, 0) ab,
           case when r3.m->(g.einheit_id::text || ':' || g.lernziel) is not null and g.sitzt_am < (r3.m->(g.einheit_id::text || ':' || g.lernziel)->>'am')::timestamptz
                then least(greatest((r3.m->(g.einheit_id::text || ':' || g.lernziel)->>'ret')::int, 0), g.passed) else 0 end ret, coalesce(z.fb, 0) fb, coalesce(z.ad, 0) ad, coalesce(z.fd, 0) fd,
           case when g.rw then coalesce(g.erl_alt, greatest(g.passed - g.erl_n, 0)) else 1 end erl_start,
           (select q.o from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality q(x, o)
             where e.id = g.einheit_id and q.x->>'lernziel' = g.lernziel limit 1) nr
      from g left join z on z.einheit_id = g.einheit_id and z.lernziel = g.lernziel cross join r3)
  select coalesce(jsonb_object_agg(q.e, q.j), '{}'::jsonb) from (
    select r.einheit_id::text e, jsonb_agg(jsonb_build_object(
             'lernziel', r.lernziel,
             'landung_am', schule.lern_datum(p_l, r.l_zeit),
             'landung_genau', not r.wieder or r.gesetzt,
             'landung_art', case when r.eigene then r.landung_art when r.gesetzt then 'gesetzt' end,
             'wieder_auf_am', case when r.wieder then schule.lern_datum(p_l, r.geoeffnet_am) end,
             'aufgaben_bis', case when r.gesetzt then null else r.ab end,
             'fehler_bis', case when r.gesetzt then null else r.fb end,
             'aufgaben_danach', r.ad,
             'fehler_danach', r.fd,
             'wdh', (select jsonb_agg(jsonb_build_object('name', chr(65 + i), 'fragen', null,
                       'status', case when i < r.passed then case when i >= r.ret and i >= r.erl_start and i < r.erl_start + r.erl_n then 'erlassen' else 'bestanden' end
                                      when i = r.passed then 'dran' else 'spaeter' end) order by i)
                       from generate_series(0, 4) i),
             'erlass_genau', not (r.rw and r.erl_alt is null and r.erl_n > 0),
             'naechste_in', case when r.abgelegt then null else r.wdh_in end) order by r.nr nulls last, r.lernziel) j
      from r group by r.einheit_id) q;
$function$
