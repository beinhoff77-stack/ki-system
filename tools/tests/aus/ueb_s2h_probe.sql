-- ZUSICHERUNG (genau so gemeint): Nach UEB-S2H + UEB-S3 kann ein unbrauchbarer Wert in karte_stand.wdh_fragen und in den übrigen von ueb_s2_etappen, ueb_s2_schleifen, ueb_s1_r3 und ueb_s1_wdh_tage
-- gelesenen Feldern (wdh_erlass, landung, gezaehlt, Sterne-Bezug, Sicherungstabellen) den Eltern-Überblick nicht mehr abbrechen.
-- NICHT abgedeckt, bekannte Restrisiken (heute gibt es keinen solchen Wert): einheit.inhalt.etappen keine Liste (reise_karte, auch Kind-Ansicht; nur durch Import/Hand) -> UEB-S2K;
-- thema.klasse_fest (rk_d_basis) -> UEB-S2K; Regelwerte von Hand als Bruch/Text (wd_regel-Restzweig) -> UEB-S2K; Zeitzonen-Text (lernender/lerntag.zeitzone) -> späteres CHECK-Paket.
-- Belege und Aufrufgraph (diese Funktionen laufen nur im Eltern-/Lehrer-Pfad): inhalte/plan/ueb-s2h-kette.md.
-- UEB-S2H – Härtung der Eltern-/Lehrer-Leser des Überblicks (Zähler, Zeiten, Erlass, Sicherungen): kein gespeicherter Wert löst mehr einen Fehler aus (Probelauf – rollt am Ende ALLES zurück). Setzt UEB-S1 und UEB-S2 voraus; unabhängig von UEB-S3 und von UEB-S2K.
-- Erzeugt von tools/tests/ueb_s2h_einspielen.py (erzeugt S2H und S2K) – nicht von Hand ändern. Test: tools/tests/ueb_s2h_test.py (Teil S2H und Teil S2K). Inventar und Diff: inhalte/plan/ueb-s2h-kette.md.
-- Neu (nur lesen, werfen nie): schule.ueb_ganz(text) (md5(prosrc) 7abd12fdab2196fa7b7f473c5a06a30d), schule.ueb_zaehler_zahl(jsonb) (md5(prosrc) 0507030c5a05376579be295010eb35b3), schule.ueb_zeit(text) (md5(prosrc) ffe625c0b5556204957890540a819add).
-- Ersetzt vier Funktionen (md5(prosrc) ALT live -> NEU): ueb_s2_etappen 2d86cd2074a3e9b50e7ff39d4af3f7f7 -> 146b8038beb1d0dfeca99a855bd4b34e; ueb_s2_schleifen 8b42f7d296698cfb21d0db9c1358f09d -> e06deceeba66e1d646411aa7f359c8da; ueb_s1_r3 84b996383696c81fe4ef6442aec00458 -> 886ba3639e8eff15ea1a78abceb9d68b; ueb_s1_wdh_tage 0286ace01690a5dc41f2454d189825ac -> 5a41d809b6031c84df3a88406ce579f7.
-- Unberührt: api.schule_reise_karte, ueb_s1_karte, ueb_s2_karte, alle schreibenden Funktionen, Regeln, Tabellen, Edge. Kein Index. MD5 hier = md5(prosrc), nicht md5(pg_get_functiondef).
-- Weiche je Funktion: ALT -> einbauen; NEU -> nichts; sonst Abbruch ohne Änderung. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Kein DROP, kein DELETE, kein Trigger, keine Daten geändert.
-- Selbstprüfung im Paket: für alle Kinder (aktiv oder mit Karten) werden vorher und nachher alle geänderten Lesepfade aufgerufen; war vorher kein Fehler, muss die Antwort IDENTISCH sein; nachher darf nichts werfen.
do $ub2h$
declare fehler text[] := '{}'; d text; r record; v_x jsonb; v_vor jsonb := '{}'::jsonb; v_nach jsonb; v_n int := 0; v_gl int := 0; v_vf int := 0; v_fm text[] := '{}'; v_ab text := ''; zs text; v_auff bigint[] := '{}'; v_sk int := 0; v_rk jsonb; v_rkf boolean;
  v_api0 text; v_s1_0 text; v_k20 text; v_neu boolean := false; v_alt boolean := false;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '240s', true);
  foreach d in array array['schule.ueb_s2_etappen(bigint)', 'schule.ueb_s2_schleifen(bigint)', 'schule.ueb_s1_r3(bigint)', 'schule.ueb_s1_wdh_tage(bigint)', 'schule.ueb_s2_karte(boolean, bigint)', 'schule.ueb_s1_karte(boolean, bigint)', 'api.schule_reise_karte(text, jsonb)', 'schule.versuch_wertung(schule.versuch)', 'schule.karte_ziel(bigint, text)', 'schule.ueb_s2_spruenge(bigint)', 'schule.ueb_s2_wdh_tage(bigint)', 'schule.thema_stufe(bigint, bigint)'] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if exists (select 1 from (values ('karte_stand', 'lernender_id'), ('karte_stand', 'einheit_id'), ('karte_stand', 'lernziel'), ('karte_stand', 'wdh_fragen'), ('karte_stand', 'wdh_erlass'), ('karte_stand', 'landung'), ('karte_stand', 'gezaehlt'), ('karte_stand', 'sitzt'), ('karte_stand', 'sitzt_am'), ('sterne', 'bezug'), ('wdh_rueckwirkung_sicherung', 'vorher'), ('wdh_zurueckgabe_sicherung', 'vorher'), ('wdh_zurueckgabe_sicherung', 'nachher')) c(t, s)
              where not exists (select 1 from information_schema.columns x where x.table_schema = 'schule' and x.table_name = c.t and x.column_name = c.s)) then
    fehler := fehler || text 'Voraussetzung fehlt: Spalten (karte_stand, einheit, thema, regel, sterne, Sicherungstabellen)'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S2H ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  zs := case when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_etappen(bigint)')) = '2d86cd2074a3e9b50e7ff39d4af3f7f7' then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_etappen(bigint)')) = '146b8038beb1d0dfeca99a855bd4b34e' then 'neu' else 'sonst' end;
  if zs = 'sonst' then fehler := fehler || text 'schule.ueb_s2_etappen(bigint) weder im UEB-S2-Stand (live) noch im UEB-S2H-Stand'; end if;
  if zs = 'alt' then v_alt := true; else v_neu := true; end if;
  zs := case when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_schleifen(bigint)')) = '8b42f7d296698cfb21d0db9c1358f09d' then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_schleifen(bigint)')) = 'e06deceeba66e1d646411aa7f359c8da' then 'neu' else 'sonst' end;
  if zs = 'sonst' then fehler := fehler || text 'schule.ueb_s2_schleifen(bigint) weder im UEB-S2-Stand (live) noch im UEB-S2H-Stand'; end if;
  if zs = 'alt' then v_alt := true; else v_neu := true; end if;
  zs := case when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_r3(bigint)')) = '84b996383696c81fe4ef6442aec00458' then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_r3(bigint)')) = '886ba3639e8eff15ea1a78abceb9d68b' then 'neu' else 'sonst' end;
  if zs = 'sonst' then fehler := fehler || text 'schule.ueb_s1_r3(bigint) weder im UEB-S2-Stand (live) noch im UEB-S2H-Stand'; end if;
  if zs = 'alt' then v_alt := true; else v_neu := true; end if;
  zs := case when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_wdh_tage(bigint)')) = '0286ace01690a5dc41f2454d189825ac' then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_wdh_tage(bigint)')) = '5a41d809b6031c84df3a88406ce579f7' then 'neu' else 'sonst' end;
  if zs = 'sonst' then fehler := fehler || text 'schule.ueb_s1_wdh_tage(bigint) weder im UEB-S2-Stand (live) noch im UEB-S2H-Stand'; end if;
  if zs = 'alt' then v_alt := true; else v_neu := true; end if;
  zs := case when to_regprocedure('schule.ueb_ganz(text)') is null then 'fehlt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_ganz(text)')) = '7abd12fdab2196fa7b7f473c5a06a30d' then 'neu' else 'sonst' end;
  if zs = 'sonst' then fehler := fehler || text 'schule.ueb_ganz(text) vorhanden, aber nicht im geprüften Stand'; end if;
  zs := case when to_regprocedure('schule.ueb_zaehler_zahl(jsonb)') is null then 'fehlt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_zaehler_zahl(jsonb)')) = '0507030c5a05376579be295010eb35b3' then 'neu' else 'sonst' end;
  if zs = 'sonst' then fehler := fehler || text 'schule.ueb_zaehler_zahl(jsonb) vorhanden, aber nicht im geprüften Stand'; end if;
  zs := case when to_regprocedure('schule.ueb_zeit(text)') is null then 'fehlt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_zeit(text)')) = 'ffe625c0b5556204957890540a819add' then 'neu' else 'sonst' end;
  if zs = 'sonst' then fehler := fehler || text 'schule.ueb_zeit(text) vorhanden, aber nicht im geprüften Stand'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S2H ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  v_api0 := md5(pg_get_functiondef(to_regprocedure('api.schule_reise_karte(text, jsonb)')));
  v_s1_0 := md5(pg_get_functiondef(to_regprocedure('schule.ueb_s1_karte(boolean, bigint)')));
  v_k20 := md5(pg_get_functiondef(to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')));
  -- Vorher: alle Lesepfade (ein Fehler wird nur vermerkt, nicht weitergegeben)
  if v_alt then
    for r in select u.k, u.q from (select 'etappen:' || l.id k, format('select schule.ueb_s2_etappen(%s)', l.id) q from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'schleifen:' || l.id, format('select schule.ueb_s2_schleifen(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'r3:' || l.id, format('select schule.ueb_s1_r3(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'wdh_tage:' || l.id, format('select schule.ueb_s1_wdh_tage(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)) u(k, q) loop
      begin execute r.q into v_x; v_vor := v_vor || jsonb_build_object(r.k, coalesce(v_x, 'null'::jsonb));
      exception when others then v_vor := v_vor || jsonb_build_object(r.k, jsonb_build_object('__fehler', sqlerrm)); v_vf := v_vf + 1; v_fm := v_fm || (r.k || ': ' || sqlerrm);
      end;
    end loop;
  end if;
  if not v_alt then v_ab := 'schon eingespielt, nichts geändert';
  else
    v_ab := 'eingespielt';
    execute $ux$create or replace function schule.ueb_ganz(p text)
 returns integer language sql immutable set search_path to ''
as $function$
  -- UEB-S2H: ganze Zahl aus einem gespeicherten Text, nur wenn es 1 bis 7 Ziffern sind (0 bis 9 999 999); sonst NULL. Kein Fehler, nie ein Überlauf.
  select case when p ~ '^[0-9]{1,7}$' then p::int end;
$function$
$ux$;
    execute $ux$revoke all on function schule.ueb_ganz(text) from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function schule.ueb_ganz(text) from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function schule.ueb_ganz(text) from authenticated$ux$; end if;
    execute $ux$comment on function schule.ueb_ganz(text) is 'UEB-S2H: ganze Zahl (1 bis 7 Ziffern) aus Text, sonst NULL (wirft nie)'$ux$;
    execute $ux$create or replace function schule.ueb_zaehler_zahl(j jsonb)
 returns integer language sql immutable set search_path to ''
as $function$
  -- UEB-S2H: Zählerwert aus karte_stand.wdh_fragen (je Buchstabe richtig/falsch/tipp). Feld fehlt (SQL-NULL) oder JSON null: 0 (wie bisher). JSON-Zahl, ganzzahlig (nur Ziffern, 1 bis 7), 0 bis 1000000: diese Zahl.
  -- Alles andere (zu groß, negativ, Bruch, Text, Boolean, Liste, Objekt): NULL = nicht verlässlich gezählt. Kein Fehler, kein Überlauf; Summen von drei Feldern bleiben weit unter int.
  select case when j is null then 0
              else case jsonb_typeof(j)
                     when 'null' then 0
                     when 'number' then case when (j #>> '{}') ~ '^[0-9]{1,7}$' then case when (j #>> '{}')::int <= 1000000 then (j #>> '{}')::int end end
                   end
         end;
$function$
$ux$;
    execute $ux$revoke all on function schule.ueb_zaehler_zahl(jsonb) from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function schule.ueb_zaehler_zahl(jsonb) from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function schule.ueb_zaehler_zahl(jsonb) from authenticated$ux$; end if;
    execute $ux$comment on function schule.ueb_zaehler_zahl(jsonb) is 'UEB-S2H: Zählerwert (JSON-Zahl 0 bis 1000000, fehlend/null = 0) oder NULL, wenn nicht verlässlich (wirft nie)'$ux$;
    execute $ux$create or replace function schule.ueb_zeit(p text)
 returns timestamp with time zone language plpgsql stable set search_path to ''
as $function$
-- UEB-S2H: Zeitpunkt aus einem gespeicherten Text (ISO-Form JJJJ-MM-TT...), sonst NULL; wirft nie (auch nicht bei 2026-13-45 oder zu großem Jahr).
begin
  if p is null or p !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' then return null; end if;
  return p::timestamptz;
exception when others then
  return null;
end;
$function$
$ux$;
    execute $ux$revoke all on function schule.ueb_zeit(text) from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function schule.ueb_zeit(text) from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function schule.ueb_zeit(text) from authenticated$ux$; end if;
    execute $ux$comment on function schule.ueb_zeit(text) is 'UEB-S2H: Zeitpunkt aus ISO-Text, sonst NULL (wirft nie)'$ux$;
    if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_etappen(bigint)')) = '2d86cd2074a3e9b50e7ff39d4af3f7f7' then
      execute $ux$CREATE OR REPLACE FUNCTION schule.ueb_s2_etappen(p_l bigint)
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
            and coalesce(schule.ueb_zeit(ks.landung->>'am') = ks.sitzt_am, false)) eigene,
           (ks.gesetzt_am is not null or ks.wdh_gesetzt_am is not null) gesetzt,
           case when jsonb_typeof(ks.wdh_erlass) = 'object' then coalesce(schule.ueb_ganz(ks.wdh_erlass->>'erlassen'), 0) else 0 end erl_n,
           coalesce(jsonb_typeof(ks.wdh_erlass) = 'object' and ks.wdh_erlass->>'weg' = 'rueckwirkung', false) rw,
           case when ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4 then 5 else ks.wdh_stufe end passed,
           (ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4) abgelegt,
           schule.karte_wdh_in(ks) wdh_in
      from schule.karte_stand ks where ks.lernender_id = p_l and ks.sitzt and ks.sitzt_am is not null),
  sp as (
    select k.einheit_id, k.lernziel, min(x.t) t
      from k join lateral (
             select to_timestamp(substring(s.bezug from ':([0-9]{1,10})$')::bigint) t from schule.sterne s
              where s.lernender_id = p_l and s.grund = 'wdh' and s.bezug ~ ':[0-9]{1,10}$'
                and substring(s.bezug from '^(?:wdh|wdh_erlass|wdh_r1):(.*):[0-9]+$') = k.einheit_id::text || ':' || k.lernziel
             union all
             select v.am from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
              where v.lernender_id = p_l and v.misch and v.testsitzung_id is null and a.einheit_id = k.einheit_id and a.variante_gruppe = k.lernziel) x
             on x.t < k.geoeffnet_am
     where k.wieder group by k.einheit_id, k.lernziel),
  sc as (   -- WDH-R1-Rückwirkung: die alte Stufe vor dem Sprung, nur die Sicherungszeile DIESES Vermerks (gleiche Zeit am), nicht zurückgenommen
    select k.einheit_id, k.lernziel, schule.ueb_ganz(s.vorher->>'wdh_stufe') alt
      from k join schule.wdh_rueckwirkung_sicherung s on s.lauf = 'wdh_r1' and s.lernender_id = p_l and s.einheit_id = k.einheit_id and s.lernziel = k.lernziel
     where k.rw and s.zurueck_am is null and s.nachher->'wdh_erlass'->>'am' = k.wdh_erlass->>'am' and schule.ueb_ganz(s.vorher->>'wdh_stufe') is not null),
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
             where coalesce(schule.ueb_zeit(x.value) <= g.l_zeit, false))::int n_at,
           schule.karte_ziel(g.einheit_id, g.lernziel) ziel,
           case when jsonb_typeof(tsp.m->'s') = 'object' then (select coalesce(array_agg(x::timestamptz order by x::timestamptz), '{}'::timestamptz[])
                  from jsonb_array_elements_text(coalesce(tsp.m->'s'->(g.einheit_id::text || ':' || g.lernziel), '[]'::jsonb)) x where x::timestamptz > g.sitzt_am) end jt,
           (jsonb_typeof(tsp.m->'s') = 'object' and jsonb_typeof(tsp.m->'a') = 'array' and not (tsp.m->'a' ? (g.einheit_id::text || ':' || g.lernziel))) beleg_ok,
           (jsonb_typeof(tsp.m->'rp') = 'array' and (tsp.m->>'rw0')::int = 0 and not coalesce((select (q->'neu'->>'w') = '1' from jsonb_array_elements(case when jsonb_typeof(tsp.m->'rp') = 'array' then tsp.m->'rp' else '[]'::jsonb end) q
                                                      where (q->>'am')::timestamptz <= g.sitzt_am order by (q->>'am')::timestamptz desc limit 1), false)
            and not exists (select 1 from jsonb_array_elements(case when jsonb_typeof(tsp.m->'rp') = 'array' then tsp.m->'rp' else '[]'::jsonb end) q
                             where (q->>'am')::timestamptz > g.sitzt_am and (q->'alt'->>'w' = '1' or q->'neu'->>'w' = '1'))) rf_ok,
           case when g.rw then coalesce(g.erl_alt, greatest(g.passed - g.erl_n, 0)) else 1 end erl_start,
           (select q.o from schule.einheit e, jsonb_array_elements(case when jsonb_typeof(e.inhalt->'etappen') = 'array' then e.inhalt->'etappen' else '[]'::jsonb end) with ordinality q(x, o)
             where e.id = g.einheit_id and q.x->>'lernziel' = g.lernziel limit 1) nr
      from g left join z on z.einheit_id = g.einheit_id and z.lernziel = g.lernziel cross join r3 cross join tsp),
  r1 as (   -- Weg der Wiederholung nur dort, wo die Position zeitlich belegt ist: nicht Rückwirkung (R1), keine R3-Rückgabe, nicht wieder aufgegangen, nicht gesetzt, nie abgelegt gewesen
            -- (Rückfall), Belege lesbar, Landung NACH WDH-R2 (WEG_AB, davor kann ein Stufenverlust nach der alten Rückfallregel Sprünge und Aufstiege vertauschen), Rückfallregel (wdh_rueckfall)
            -- seit der Landung nie an (rf_ok: heute 0 und laut Protokoll keine 1-Phase seit der Landung). Zeitpunkt der ersten fälligen Wiederholung = wdh_erlass.am.
    select r0.*, cardinality(r0.jt) nt,
           (not r0.rw and r0.ret = 0 and not r0.wieder and not r0.gesetzt and r0.beleg_ok and r0.rf_ok and r0.sitzt_am > timestamptz '2026-12-05T06:31:42.996498Z') wok,
           case when jsonb_typeof(r0.wdh_erlass) = 'object' then schule.ueb_zeit(r0.wdh_erlass->>'am') end e_am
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
                       'fragen', case when w.z[1] is not null and w.z[2] is not null and w.z[3] is not null then w.z[1] + w.z[2] + w.z[3] end,
                       'fragen_falsch', case when w.z[1] is not null and w.z[2] is not null and w.z[3] is not null then w.z[2] end,
                       'fragen_tipp', case when w.z[1] is not null and w.z[2] is not null and w.z[3] is not null then w.z[3] end,
                       'status', s.st,
                       'weg', case when s.st <> 'bestanden' then null when r.w_all then 'test'
                                   when r.w_k is not null then case when i < r.w_k then 'test' when i = r.w_k then r.w_pos
                                                                    when i >= r.w_k + 1 + r.erl_n and r.ja > 0 and r.ja = r.passed - r.w_k - 1 - r.erl_n then 'test' end end) order by i)
                       from generate_series(0, 4) i cross join lateral (select case when i < r.passed then case when i >= r.ret and i >= r.erl_start and i < r.erl_start + r.erl_n then 'erlassen' else 'bestanden' end
                                                                                    when i = r.passed then 'dran' else 'spaeter' end st) s
                       cross join lateral (select case when jsonb_typeof(r.wdh_fragen) = 'object' and r.wdh_fragen ? chr(65 + i) and jsonb_typeof(r.wdh_fragen->chr(65 + i)) = 'object' then array[schule.ueb_zaehler_zahl(r.wdh_fragen->chr(65 + i)->'richtig'), schule.ueb_zaehler_zahl(r.wdh_fragen->chr(65 + i)->'falsch'), schule.ueb_zaehler_zahl(r.wdh_fragen->chr(65 + i)->'tipp')] end z) w),
             'erlass_genau', not (r.rw and r.erl_alt is null and r.erl_n > 0),
             'naechste_in', case when r.abgelegt then null else r.wdh_in end) order by r.nr nulls last, r.lernziel) j
      from r group by r.einheit_id) q;
$function$
$ux$;
    end if;
    if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_schleifen(bigint)')) = '8b42f7d296698cfb21d0db9c1358f09d' then
      execute $ux$CREATE OR REPLACE FUNCTION schule.ueb_s2_schleifen(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- UEB-S2: Etappen in einer Schleife: für mindestens eine Wiederholung 3 oder mehr Fragen laut Zähler (richtig + falsch + tipp aus karte_stand.wdh_fragen) ODER wieder aufgegangen
  --   (geoeffnet_am gesetzt oder landung.wieder_gelandet), und NICHT abgelegt (abgelegt = gelandet, Stufe 4, kein wdh_ab/wdh_lerntage/faellig_am; eine gerade offene Etappe ist nicht abgelegt).
  --   {anzahl, liste [{einheit_id, lernziel, grund fragen|wieder_auf|beides, fragen_max}] höchstens 20, beides zuerst}. Der Zähler gilt seit WDH-R2 und wird nie zurückgesetzt.
  with s as (
    select ks.einheit_id, ks.lernziel,
           coalesce((select max(coalesce(schule.ueb_zaehler_zahl(x.value->'richtig') + schule.ueb_zaehler_zahl(x.value->'falsch') + schule.ueb_zaehler_zahl(x.value->'tipp'), 0))
                       from jsonb_each(case when jsonb_typeof(ks.wdh_fragen) = 'object' then ks.wdh_fragen else '{}'::jsonb end) x where jsonb_typeof(x.value) = 'object'), 0) fmax,
           (ks.geoeffnet_am is not null or coalesce(ks.landung->>'wieder_gelandet', 'false') = 'true') wieder
      from schule.karte_stand ks
     where ks.lernender_id = p_l and not (ks.sitzt and ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4)),
  t as (select s.*, case when s.fmax >= 3 and s.wieder then 'beides' when s.fmax >= 3 then 'fragen' else 'wieder_auf' end grund from s where s.fmax >= 3 or s.wieder)
  select jsonb_build_object('anzahl', (select count(*) from t),
           'liste', coalesce((select jsonb_agg(jsonb_build_object('einheit_id', q.einheit_id, 'lernziel', q.lernziel, 'grund', q.grund, 'fragen_max', q.fmax) order by q.o, q.einheit_id, q.lernziel)
                                from (select t.*, case t.grund when 'beides' then 0 else 1 end o from t order by case t.grund when 'beides' then 0 else 1 end, t.einheit_id, t.lernziel limit 20) q), '[]'::jsonb));
$function$
$ux$;
    end if;
    if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_r3(bigint)')) = '84b996383696c81fe4ef6442aec00458' then
      execute $ux$CREATE OR REPLACE FUNCTION schule.ueb_s1_r3(p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- UEB-S1: die von WDH-R3 zurückgegebenen Stufen je Etappe {"<einheit_id>:<lernziel>": {ret, am}}, nur Zeilen lauf wdh_r3 ohne zurueck_am. Die Tabelle
-- schule.wdh_zurueckgabe_sicherung gibt es erst mit R3: fehlt sie, liefert die Funktion {} (Verhalten wie ohne R3). Dynamisch gelesen, damit das Paket nicht von R3 abhängt.
declare v jsonb;
begin
  if to_regclass('schule.wdh_zurueckgabe_sicherung') is null then return '{}'::jsonb; end if;
  execute $q$select coalesce(jsonb_object_agg(z.einheit_id::text || ':' || z.lernziel, jsonb_build_object('ret', greatest(schule.ueb_ganz(z.nachher->>'wdh_stufe') - schule.ueb_ganz(z.vorher->>'wdh_stufe'), 0), 'am', z.am)), '{}'::jsonb)
               from schule.wdh_zurueckgabe_sicherung z where z.lauf = 'wdh_r3' and z.lernender_id = $1 and z.zurueck_am is null$q$ into v using p_l;
  return v;
end;
$function$
$ux$;
    end if;
    if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_wdh_tage(bigint)')) = '0286ace01690a5dc41f2454d189825ac' then
      execute $ux$CREATE OR REPLACE FUNCTION schule.ueb_s1_wdh_tage(p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- UEB-S1: Wiederholungs-Leiste. tage = 15 KALENDERtage des Kindes (Ortstag, schule.heute_tag): Index 0-6 die 7 Tage davor, Index 7 heute, Index 8-14 die 7 Tage danach.
-- Vergangenheit/heute aus schule.wdh_runde / wdh_runde_etappe: in_runde = Etappen der Runde, gemacht = davon bearbeitet, faellig = wdh_runde.faellig (ALLE an dem Tag
--   fälligen inklusive liegen gebliebener), liegen_geblieben = faellig - gemacht (>= 0), uebertrag = liegen_geblieben des Vortags (erster Tag: 0, Vortag nicht im Fenster
--   -> er wird mitgelesen), neu_faellig = faellig - uebertrag (>= 0; Mischkarten/freiwillige Wiederholungen am Vortag machen das nur näherungsweise).
--   Tag OHNE Runde (runde false): nichts bekannt über neu fällige -> neu_faellig 0, Übertrag bleibt liegen. Heute ohne Runde: faellig live (karte_faellig), in_runde = Rundengröße.
-- Zukunft (voraussichtlich true): Annahme JEDER Tag ist Lerntag und JEDE Runde wird voll gemacht; heutige Runde gilt als gemacht. Je Etappe: karte_wdh_in (Lerntage bis fällig),
--   nach einer simulierten bestandenen Wiederholung der nächste Abstand 1/3/7/14/30 (mit Erlass wie karte_wdh_ereignis, WD-6). Runde = schule.wdh_runde_groesse, älteste zuerst.
-- Kopfwerte: rueckstand_heute = liegen_geblieben heute, rueckstand_vor_7 = liegen_geblieben vor 7 Tagen, abbau_lerntage = Zahl der Lerntage ab heute (heute zählt), nach denen
--   bei voller Runde nichts mehr liegt (0 = kein Rückstand, null = in 90 Tagen nicht), faellig_7 = Summe neu_faellig der 7 Tage danach, schaffbar_7 = 7 x runde_max,
--   verteilung = nächste anstehende Wiederholung je Etappe nach A-E (ohne abgelegte), schleifen_anzahl null (Stufe 2).
declare
  v_heute date := schule.heute_tag(p_l);
  v_klasse int := (select l.klasse from schule.lernender l where l.id = p_l);
  v_max int := case when coalesce(v_klasse, 99) <= 6 then schule.wd_regel('wdh_runde_max_bis_kl6', 10) else schule.wd_regel('wdh_runde_max', 12) end;
  v_sprmax int := schule.wd_regel('wdh_spruenge_max', 2);
  v_gap int[] := array[1, 3, 7, 14, 30];
  p_run boolean[] := array_fill(false, array[9]); p_fa int[] := array_fill(0, array[9]); p_in int[] := array_fill(0, array[9]); p_gem int[] := array_fill(0, array[9]);
  p_ne int[] := array_fill(0, array[9]); p_ue int[] := array_fill(0, array[9]); p_li int[] := array_fill(0, array[9]);
  f_ne int[] := array_fill(0, array[7]); f_ue int[] := array_fill(0, array[7]); f_in int[] := array_fill(0, array[7]); f_li int[] := array_fill(0, array[7]);
  w record; k record; j int; x int; d int; s int; e int; n int; v_n_due int := 0; v_gespeichert boolean;
  i_off int[] := '{}'; i_st int[] := '{}'; i_erst boolean[] := '{}'; i_erl int[] := '{}'; i_spr int[] := '{}'; i_akt boolean[] := '{}'; i_due boolean[] := '{}'; i_heute boolean[] := '{}';
  vt int[] := array[0, 0, 0, 0, 0]; v_c int := 0; n_i int := 0; pick int[]; v_fae int; v_neu int; v_abbau int; v_lt date[]; v_tage jsonb := '[]'::jsonb; v_f7 int := 0;
begin
  v_lt := array(select lt.datum from schule.lerntag lt where lt.lernender_id = p_l and lt.fach = 'Mathematik' and lt.datum between v_heute - 8 and v_heute);
  for w in select r.tag, r.faellig,
                  (select count(*)::int from schule.wdh_runde_etappe e where e.lernender_id = r.lernender_id and e.tag = r.tag) n,
                  (select count(*)::int from schule.wdh_runde_etappe e where e.lernender_id = r.lernender_id and e.tag = r.tag and e.bearbeitet_am is not null) g
             from schule.wdh_runde r where r.lernender_id = p_l and r.tag between v_heute - 8 and v_heute loop
    j := (w.tag - (v_heute - 8)) + 1; p_run[j] := true; p_fa[j] := w.faellig; p_in[j] := w.n; p_gem[j] := w.g;
  end loop;
  v_gespeichert := p_run[9];
  -- Etappen im Takt (sitzt, nicht abgelegt)
  for k in select ks.einheit_id, ks.lernziel, ks.wdh_stufe, ks.faellig_am, ks.wdh_erlass, coalesce(ks.wdh_sprung, 0) spr, schule.karte_faellig(ks) due, schule.karte_wdh_in(ks) win,
                  (ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4) abg,
                  (ks.wdh_erlass is null and ks.sitzt_am is not null) erst,
                  case when ks.gesetzt_am is null and ks.wdh_gesetzt_am is null and not coalesce(ks.landung->>'wieder_gelandet' = 'true', false)
                            and schule.ueb_zeit(ks.landung->>'am') is not distinct from ks.sitzt_am
                       then case ks.landung_art when 'direkt' then schule.wd_regel('wdh_erlass_direkt', 2) when 'sauber' then schule.wd_regel('wdh_erlass_sauber', 1) end end erl,
                  exists (select 1 from schule.wdh_runde_etappe e where e.lernender_id = p_l and e.tag = v_heute and e.einheit_id = ks.einheit_id and e.lernziel = ks.lernziel) in_heute,
                  (select (coalesce(l.zeitzone, 'Europe/Berlin')) from schule.lernender l where l.id = p_l) tz
             from schule.karte_stand ks where ks.lernender_id = p_l and ks.sitzt
            order by ks.faellig_am nulls first, ks.wdh_stufe, ks.einheit_id, ks.lernziel loop
    if k.abg then continue; end if;
    vt[least(greatest(k.wdh_stufe, 0), 4) + 1] := vt[least(greatest(k.wdh_stufe, 0), 4) + 1] + 1;
    n_i := n_i + 1;
    i_st := i_st || k.wdh_stufe::int; i_erst := i_erst || coalesce(k.erst, false); i_erl := i_erl || coalesce(k.erl, 0); i_spr := i_spr || k.spr::int;
    i_due := i_due || coalesce(k.due, false); i_heute := i_heute || coalesce(k.in_heute, false);
    if coalesce(k.due, false) then i_off := i_off || 0; i_akt := i_akt || true; v_n_due := v_n_due + 1;
    elsif k.win is not null then i_off := i_off || k.win; i_akt := i_akt || true;
    elsif k.faellig_am is not null then i_off := i_off || greatest(1, (k.faellig_am at time zone k.tz)::date - v_heute); i_akt := i_akt || true;
    else i_off := i_off || 0; i_akt := i_akt || false; end if;
  end loop;
  -- heute ohne gespeicherte Runde: live
  if not v_gespeichert then
    p_fa[9] := v_n_due; p_in[9] := least(schule.wdh_runde_groesse(p_l, v_n_due), v_n_due); p_gem[9] := 0; p_run[9] := true;
  end if;
  -- Vergangenheit und heute durchrechnen
  for j in 1..9 loop
    p_ue[j] := case when j = 1 then 0 else p_li[j - 1] end;
    if p_run[j] then
      p_ne[j] := greatest(p_fa[j] - p_ue[j], 0); p_li[j] := greatest(p_fa[j] - p_gem[j], 0);
    else
      p_ne[j] := 0; p_in[j] := 0; p_gem[j] := 0; p_li[j] := p_ue[j];
    end if;
  end loop;
  -- Vorschau: D = 0 (heute, Runde gilt als gemacht), dann bis 90 Tage; Abbau = erster Tag mit liegen_geblieben 0
  v_abbau := null;
  for d in 0..90 loop
    if d = 0 then
      pick := array(select q.idx::int from unnest(i_due) with ordinality q(b, idx)
                     where q.b and ((v_gespeichert and i_heute[q.idx]) or (not v_gespeichert and false)) order by q.idx);
      if not v_gespeichert then
        pick := (select coalesce(array_agg(t.idx order by t.idx), '{}') from (select q.idx::int from unnest(i_due) with ordinality q(b, idx) where q.b order by q.idx limit p_in[9]) t);
      end if;
      v_fae := v_n_due; v_neu := 0;
    else
      v_fae := (select count(*) from unnest(i_off) with ordinality q(o, idx) where i_akt[q.idx] and q.o <= d);
      v_neu := (select count(*) from unnest(i_off) with ordinality q(o, idx) where i_akt[q.idx] and q.o = d);
      n := least(schule.wdh_runde_groesse(p_l, v_fae), v_fae);
      pick := (select coalesce(array_agg(t.idx order by t.o, t.idx), '{}') from (select q.o, q.idx::int idx from unnest(i_off) with ordinality q(o, idx)
                where i_akt[q.idx] and q.o <= d order by q.o, q.idx limit n) t);
    end if;
    if d between 1 and 7 then
      f_ne[d] := v_neu; f_ue[d] := v_fae - v_neu; f_in[d] := coalesce(cardinality(pick), 0); f_li[d] := v_fae - coalesce(cardinality(pick), 0); v_f7 := v_f7 + v_neu;
    end if;
    if v_abbau is null and v_fae - coalesce(cardinality(pick), 0) <= 0 then v_abbau := d + 1; end if;
    if d >= 7 and v_abbau is not null then exit; end if;
    -- die gewählten bestehen: nächste Stufe und Abstand
    foreach x in array pick loop
      if i_st[x] >= 4 then i_akt[x] := false;
      else
        s := i_st[x] + 1;
        if i_erst[x] then
          e := least(greatest(coalesce(i_erl[x], 0), 0), greatest(v_sprmax - i_spr[x], 0), 4 - s);
          if e > 0 then s := s + e; i_spr[x] := i_spr[x] + e; end if;
          i_erst[x] := false;
        end if;
        i_st[x] := s; i_off[x] := d + v_gap[s + 1];
      end if;
    end loop;
  end loop;
  if p_li[9] = 0 then v_abbau := 0; end if;
  for j in 2..9 loop
    v_tage := v_tage || jsonb_build_array(jsonb_build_object('datum', v_heute - (9 - j), 'lerntag', (v_heute - (9 - j)) = any(v_lt),
      'neu_faellig', p_ne[j], 'uebertrag', p_ue[j], 'in_runde', p_in[j], 'gemacht', p_gem[j], 'liegen_geblieben', p_li[j], 'runde_max', v_max,
      'runde', case when j = 9 then v_gespeichert else p_run[j] end, 'voraussichtlich', false));
  end loop;
  for d in 1..7 loop
    v_tage := v_tage || jsonb_build_array(jsonb_build_object('datum', v_heute + d, 'lerntag', true, 'neu_faellig', f_ne[d], 'uebertrag', f_ue[d], 'in_runde', f_in[d],
      'gemacht', null, 'liegen_geblieben', f_li[d], 'runde_max', v_max, 'runde', false, 'voraussichtlich', true));
  end loop;
  return jsonb_build_object('tage', v_tage, 'rueckstand_heute', p_li[9], 'rueckstand_vor_7', p_li[2], 'abbau_lerntage', v_abbau, 'faellig_7', v_f7,
    'schaffbar_7', 7::bigint * v_max, 'verteilung', jsonb_build_object('A', vt[1], 'B', vt[2], 'C', vt[3], 'D', vt[4], 'E', vt[5]), 'schleifen_anzahl', null);
end;
$function$
$ux$;
    end if;
  end if;
  -- Selbstprüfung
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_etappen(bigint)')) is distinct from '146b8038beb1d0dfeca99a855bd4b34e' then raise exception 'UEB-S2H ABBRUCH – nichts geändert: schule.ueb_s2_etappen(bigint) nicht umgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_schleifen(bigint)')) is distinct from 'e06deceeba66e1d646411aa7f359c8da' then raise exception 'UEB-S2H ABBRUCH – nichts geändert: schule.ueb_s2_schleifen(bigint) nicht umgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_r3(bigint)')) is distinct from '886ba3639e8eff15ea1a78abceb9d68b' then raise exception 'UEB-S2H ABBRUCH – nichts geändert: schule.ueb_s1_r3(bigint) nicht umgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_wdh_tage(bigint)')) is distinct from '5a41d809b6031c84df3a88406ce579f7' then raise exception 'UEB-S2H ABBRUCH – nichts geändert: schule.ueb_s1_wdh_tage(bigint) nicht umgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_ganz(text)')) is distinct from '7abd12fdab2196fa7b7f473c5a06a30d' then raise exception 'UEB-S2H ABBRUCH – nichts geändert: schule.ueb_ganz(text) nicht im Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_zaehler_zahl(jsonb)')) is distinct from '0507030c5a05376579be295010eb35b3' then raise exception 'UEB-S2H ABBRUCH – nichts geändert: schule.ueb_zaehler_zahl(jsonb) nicht im Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_zeit(text)')) is distinct from 'ffe625c0b5556204957890540a819add' then raise exception 'UEB-S2H ABBRUCH – nichts geändert: schule.ueb_zeit(text) nicht im Stand'; end if;
  if md5(pg_get_functiondef(to_regprocedure('api.schule_reise_karte(text, jsonb)'))) <> v_api0 or md5(pg_get_functiondef(to_regprocedure('schule.ueb_s1_karte(boolean, bigint)'))) <> v_s1_0
     or md5(pg_get_functiondef(to_regprocedure('schule.ueb_s2_karte(boolean, bigint)'))) <> v_k20 then
    raise exception 'UEB-S2H ABBRUCH – nichts geändert: api/ueb_s1_karte/ueb_s2_karte haben sich geändert'; end if;
  -- Kinder mit unzuverlässigem Zähler (ein Feld richtig/falsch/tipp einer Wiederholung ist keine Zahl 0 bis 1 000 000)
  -- Kinder mit unzuverlässigem Zähler (ein Feld richtig/falsch/tipp einer Wiederholung ist keine Zahl 0 bis 1 000 000)
  v_auff := coalesce((select array_agg(distinct ks.lernender_id) from schule.karte_stand ks cross join lateral jsonb_each(case when jsonb_typeof(ks.wdh_fragen) = 'object' then ks.wdh_fragen else '{}'::jsonb end) x
                       where jsonb_typeof(x.value) = 'object' and (schule.ueb_zaehler_zahl(x.value->'richtig') is null or schule.ueb_zaehler_zahl(x.value->'falsch') is null or schule.ueb_zaehler_zahl(x.value->'tipp') is null)), '{}');
  -- Nachher: nichts wirft; war vorher kein Fehler, ist die Antwort identisch
  for r in select u.k, u.q from (select 'etappen:' || l.id k, format('select schule.ueb_s2_etappen(%s)', l.id) q from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'schleifen:' || l.id, format('select schule.ueb_s2_schleifen(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'r3:' || l.id, format('select schule.ueb_s1_r3(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'wdh_tage:' || l.id, format('select schule.ueb_s1_wdh_tage(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)) u(k, q) loop
    begin execute r.q into v_x;
    exception when others then raise exception 'UEB-S2H ABBRUCH – nichts geändert: % wirft nach der Härtung: %', r.k, sqlerrm;
    end;
    v_n := v_n + 1;
    if v_alt then
      if v_vor->r.k ? '__fehler' then null;
      elsif (v_vor->r.k) is distinct from coalesce(v_x, 'null'::jsonb) then
        -- erlaubt NUR: Fragenzahl/Schleifen eines Kindes mit unzuverlässigem Zähler (die alte Funktion hat dort einen kaputten Wert still mitgerechnet, z. B. -1); alles andere muss identisch sein
        if split_part(r.k, ':', 1) in ('etappen', 'schleifen') and split_part(r.k, ':', 2)::bigint = any(v_auff) then v_sk := v_sk + 1;
        else raise exception 'UEB-S2H ABBRUCH – nichts geändert: % hat sich verändert (war fehlerfrei)', r.k; end if;
      else v_gl := v_gl + 1; end if;
    end if;
  end loop;
  for r in select l.id from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id) order by l.id loop
    v_rkf := false;
    begin v_rk := schule.reise_karte(r.id); exception when others then v_rkf := true; end;
    if not v_rkf then
      begin
        v_x := schule.ueb_s2_karte(true, r.id);
        if schule.ueb_s2_karte(false, r.id) is distinct from v_rk then raise exception 'Kind-Ansicht von Kind % weicht von reise_karte ab', r.id; end if;
      exception when others then raise exception 'UEB-S2H ABBRUCH – nichts geändert: ueb_s2_karte für Kind % wirft oder weicht ab: %', r.id, sqlerrm;
      end;
    end if;
  end loop;
  v_ab := format('%s; Aufrufe nachher %s ohne Fehler; vorher identisch %s, vorher mit Fehler %s (jetzt ohne)%s; Kinder mit unzuverlässigem Zähler %s (dort nur Fragenzahl/Schleifen anders: %s Antworten)%s; md5(prosrc) alt -> neu: ueb_s2_etappen 2d86cd20 -> 146b8038; ueb_s2_schleifen 8b42f7d2 -> e06decee; ueb_s1_r3 84b99638 -> 886ba363; ueb_s1_wdh_tage 0286ace0 -> 5a41d809',
                 v_ab, v_n, v_gl, v_vf, case when v_vf > 0 then ' [' || left(array_to_string(v_fm, ' | '), 500) || ']' else '' end, cardinality(v_auff), v_sk, '');
  raise exception '%', left(format('UEB-S2H PROBELAUF bestanden, ALLES zurückgerollt – %s', v_ab), 2500);
end $ub2h$;
