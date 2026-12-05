-- UEB-S2 – Überblick Stufe 2: Fragen/Weg je Wiederholung, Test- und Korrekturaufgaben „danach“, alte Landeregel, Schleifen (Probelauf – rollt am Ende ALLES zurück). Setzt UEB-S1 voraus.
-- Erzeugt von tools/tests/ueb_s2_einspielen.py – nicht von Hand ändern. Test: tools/tests/ueb_s2_test.py. Schnittstelle: inhalte/plan/ueb-s2-schnittstelle.md.
-- Neu (nur lesen, jit off): schule.ueb_s2_spruenge(bigint) (md5 95e214dc5f6b7f656a239e33c3623cbd), schule.ueb_s2_etappen(bigint) (md5 2d86cd2074a3e9b50e7ff39d4af3f7f7), schule.ueb_s2_schleifen(bigint) (md5 8b42f7d296698cfb21d0db9c1358f09d), schule.ueb_s2_wdh_tage(bigint) (md5 207a4797654a3676e66ba887ff914243), schule.ueb_s2_karte(boolean, bigint) (md5 01baa1452615f2fe81d0d07d087f1fee)
-- Ersetzt GENAU EINE Funktion: schule.ueb_s1_karte(boolean, bigint) – md5 fc6697048a259ce84258827dc47b4426 (UEB-S1) -> 8a4381ca3058f619b96360edd98cac04 (leitet an ueb_s2_karte weiter).
-- api.schule_reise_karte und alle UEB-S1-Funktionen außer ueb_s1_karte bleiben Byte für Byte unberührt; schule.reise_karte, schreibende Funktionen, Regeln und die Edge ebenso.
-- Bindung: ueb_s1_etappen 58d9a5d3dbfa679c5bc918cf8d42b404, ueb_s1_wdh_tage 0286ace01690a5dc41f2454d189825ac, ueb_s1_r3 84b996383696c81fe4ef6442aec00458 (md5(prosrc), UEB-S1-Stand);
--   ueb_s1_karte im UEB-S1- oder UEB-S2-Stand; jeder andere Stand: Abbruch ohne Änderung.
-- MD5 IN DIESEM PAKET = md5(prosrc) (Quelltext zwischen den Dollarzeichen), NICHT md5(pg_get_functiondef) (mit Kopf; anderer Wert). Probe/Einspielen melden beide Werte vorher -> nachher.
-- Weiche: alles alt -> einbauen; alles neu -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Kein DROP, kein DELETE, kein Trigger, keine Daten geändert.
do $ub2$
declare fehler text[] := '{}'; zs text[] := '{}'; zk text; d text; r record; v_kurz text := ''; n_alt int; n_neu int; v_msg text; v_api0 text; v_kf0 text; v_kp0 text;
  v_vor jsonb := '{}'::jsonb; v_s1 jsonb; v_s2 jsonb; v_kind jsonb; v_t jsonb; v_bad int; v_et int; v_zd int; v_alt int; v_tst int; v_vorhanden boolean;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array['api.schule_reise_karte(text, jsonb)', 'schule.reise_karte(bigint)', 'schule.karte_ziel(bigint, text)', 'schule.versuch_wertung(schule.versuch)', 'schule.thema_einheit(bigint)', 'schule.ist_leiter(text)', 'schule.karte_wdh_in(schule.karte_stand)', 'schule.ueb_s1_etappen(bigint)', 'schule.ueb_s1_wdh_tage(bigint)', 'schule.ueb_s1_r3(bigint)', 'schule.ueb_s1_karte(boolean, bigint)'] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if exists (select 1 from (values ('karte_stand', 'gezaehlt'), ('karte_stand', 'wdh_fragen'), ('karte_stand', 'geoeffnet_am'), ('karte_stand', 'landung'), ('karte_stand', 'wdh_erlass'), ('karte_stand', 'eigene_loesungen'), ('aufgabe', 'pool'), ('aufgabe', 'variante_gruppe'), ('aufgabe', 'einheit_id'), ('versuch', 'anlauf'), ('versuch', 'richtig'), ('versuch', 'am'), ('versuch', 'testsitzung_id'), ('regel_protokoll', 'am'), ('regel_protokoll', 'schluessel'), ('regel_protokoll', 'alt'), ('regel_protokoll', 'neu')) c(t, s)
              where not exists (select 1 from information_schema.columns x where x.table_schema = 'schule' and x.table_name = c.t and x.column_name = c.s)) then
    fehler := fehler || text 'Voraussetzung fehlt: Spalten in karte_stand/aufgabe/versuch/regel_protokoll (WDH-R2, W176 H3, EINST-S1: schule.regel_protokoll)'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_etappen(bigint)')) is distinct from '58d9a5d3dbfa679c5bc918cf8d42b404' then
    fehler := fehler || text 'schule.ueb_s1_etappen(bigint) nicht im UEB-S1-Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_wdh_tage(bigint)')) is distinct from '0286ace01690a5dc41f2454d189825ac' then
    fehler := fehler || text 'schule.ueb_s1_wdh_tage(bigint) nicht im UEB-S1-Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_r3(bigint)')) is distinct from '84b996383696c81fe4ef6442aec00458' then
    fehler := fehler || text 'schule.ueb_s1_r3(bigint) nicht im UEB-S1-Stand'; end if;
  zk := case when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_karte(boolean, bigint)')) = 'fc6697048a259ce84258827dc47b4426' then 'alt'
             when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_karte(boolean, bigint)')) = '8a4381ca3058f619b96360edd98cac04' then 'neu' else 'sonst' end;
  if zk = 'sonst' then fehler := fehler || text 'schule.ueb_s1_karte(boolean, bigint) weder im UEB-S1- noch im UEB-S2-Stand'; end if;
  zs := zs || case when to_regprocedure('schule.ueb_s2_spruenge(bigint)') is null then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_spruenge(bigint)')) = '95e214dc5f6b7f656a239e33c3623cbd' then 'neu' else 'sonst' end;
  if zs[cardinality(zs)] = 'sonst' then fehler := fehler || text 'schule.ueb_s2_spruenge(bigint) vorhanden, aber nicht im geprüften Stand'; end if;
  zs := zs || case when to_regprocedure('schule.ueb_s2_etappen(bigint)') is null then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_etappen(bigint)')) = '2d86cd2074a3e9b50e7ff39d4af3f7f7' then 'neu' else 'sonst' end;
  if zs[cardinality(zs)] = 'sonst' then fehler := fehler || text 'schule.ueb_s2_etappen(bigint) vorhanden, aber nicht im geprüften Stand'; end if;
  zs := zs || case when to_regprocedure('schule.ueb_s2_schleifen(bigint)') is null then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_schleifen(bigint)')) = '8b42f7d296698cfb21d0db9c1358f09d' then 'neu' else 'sonst' end;
  if zs[cardinality(zs)] = 'sonst' then fehler := fehler || text 'schule.ueb_s2_schleifen(bigint) vorhanden, aber nicht im geprüften Stand'; end if;
  zs := zs || case when to_regprocedure('schule.ueb_s2_wdh_tage(bigint)') is null then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_wdh_tage(bigint)')) = '207a4797654a3676e66ba887ff914243' then 'neu' else 'sonst' end;
  if zs[cardinality(zs)] = 'sonst' then fehler := fehler || text 'schule.ueb_s2_wdh_tage(bigint) vorhanden, aber nicht im geprüften Stand'; end if;
  zs := zs || case when to_regprocedure('schule.ueb_s2_karte(boolean, bigint)') is null then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')) = '01baa1452615f2fe81d0d07d087f1fee' then 'neu' else 'sonst' end;
  if zs[cardinality(zs)] = 'sonst' then fehler := fehler || text 'schule.ueb_s2_karte(boolean, bigint) vorhanden, aber nicht im geprüften Stand'; end if;
  n_alt := (select count(*) from unnest(zs) x where x = 'alt'); n_neu := (select count(*) from unnest(zs) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(zs, ',')); end if;
  if cardinality(fehler) = 0 and zk = 'neu' and n_alt > 0 then fehler := fehler || text 'ueb_s1_karte umgestellt, aber ueb_s2-Funktionen fehlen'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  v_api0 := md5(pg_get_functiondef(to_regprocedure('api.schule_reise_karte(text, jsonb)')));
  v_kp0 := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_karte(boolean, bigint)')); v_kf0 := md5(pg_get_functiondef(to_regprocedure('schule.ueb_s1_karte(boolean, bigint)')));
  -- UEB-S1-Antworten (Leiter-Ansicht) aller aktiven Kinder VOR der Änderung merken, wenn ueb_s1_karte noch im S1-Stand ist
  if zk = 'alt' then
    for r in select l.id from schule.lernender l where l.aktiv order by l.id loop v_vor := v_vor || jsonb_build_object(r.id::text, schule.ueb_s1_karte(true, r.id)); end loop;
  end if;
  if n_alt = 0 and zk = 'neu' then v_kurz := 'schon eingespielt, nichts geändert';
  else
    v_kurz := 'eingespielt';
    if n_alt > 0 then
    execute $ux$create or replace function schule.ueb_s2_spruenge(p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- UEB-S2: Belege für die Herkunft einer bestandenen Wiederholung: {"s": {"<einheit_id>:<lernziel>": [Zeitpunkte]} oder null, "a": ["<einheit_id>:<lernziel>", …] oder null}.
--   s = Flugtest-Sprünge aus schule.wdh_test_sprung (WD-6: je Testsitzung und Etappe höchstens eine Buchung durch eine richtige Testaufgabe; die Zeile entsteht nur, wenn wirklich
--       gebucht wurde; am = Zeitpunkt der Buchung); null, wenn die Tabelle (oder testsitzung) fehlt.
--   rw0 = heutiger Wert der Regel wdh_rueckfall (0 = kein Rückfall, WDH-R2; 1 = alte Rückfallregel); rp = Änderungsprotokoll dieser Regel aus schule.regel_protokoll (EINST-S1: am, alt, neu) oder null, wenn es das nicht gibt.
--   a = Etappen, die schon einmal abgelegt waren (schule.abgelegt, bezug etappe:<einheit>:<lernziel>; bleibt auch, wenn die Etappe später per Rückfall wieder in den Takt kam); null, wenn die Tabelle fehlt.
declare v jsonb; w jsonb; rp jsonb;
begin
  if to_regclass('schule.regel_protokoll') is not null then
    execute $q$select coalesce(jsonb_agg(jsonb_build_object('am', p.am, 'alt', p.alt, 'neu', p.neu) order by p.am), '[]'::jsonb) from schule.regel_protokoll p where p.schluessel = 'wdh_rueckfall'$q$ into rp;
  end if;
  if to_regclass('schule.wdh_test_sprung') is not null and to_regclass('schule.testsitzung') is not null then
    execute $q$select coalesce(jsonb_object_agg(q.k, q.t), '{}'::jsonb) from (
                 select s.einheit_id::text || ':' || s.lernziel k, jsonb_agg(s.am order by s.am) t
                   from schule.wdh_test_sprung s join schule.testsitzung ts on ts.id = s.testsitzung_id where ts.lernender_id = $1 group by 1) q$q$ into v using p_l;
  end if;
  if to_regclass('schule.abgelegt') is not null then
    execute $q$select coalesce(jsonb_agg(substring(g.bezug from 8)), '[]'::jsonb) from schule.abgelegt g where g.lernender_id = $1 and g.bezug like 'etappe:%'$q$ into w using p_l;
  end if;
  return jsonb_build_object('s', v, 'a', w, 'rw0', schule.wd_regel('wdh_rueckfall', 0), 'rp', rp);
end;
$function$
$ux$;
    execute $ux$revoke all on function schule.ueb_s2_spruenge(bigint) from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function schule.ueb_s2_spruenge(bigint) from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function schule.ueb_s2_spruenge(bigint) from authenticated$ux$; end if;
    execute $ux$comment on function schule.ueb_s2_spruenge(bigint) is 'UEB-S2: Belege für die Herkunft bestandener Wiederholungen (Flugtest-Sprünge, schon abgelegt gewesen) (nur lesen)'$ux$;
    execute $ux$create or replace function schule.ueb_s2_etappen(p_l bigint)
 returns jsonb language sql stable set search_path to '' set jit to 'off'
as $function$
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
$function$
$ux$;
    execute $ux$revoke all on function schule.ueb_s2_etappen(bigint) from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function schule.ueb_s2_etappen(bigint) from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function schule.ueb_s2_etappen(bigint) from authenticated$ux$; end if;
    execute $ux$comment on function schule.ueb_s2_etappen(bigint) is 'UEB-S2: je Etappe wie UEB-S1, dazu Fragen und Weg je Wiederholung, Test-/Korrekturaufgaben danach, alte Landeregel (nur lesen)'$ux$;
    execute $ux$create or replace function schule.ueb_s2_schleifen(p_l bigint)
 returns jsonb language sql stable set search_path to '' set jit to 'off'
as $function$
  -- UEB-S2: Etappen in einer Schleife: für mindestens eine Wiederholung 3 oder mehr Fragen laut Zähler (richtig + falsch + tipp aus karte_stand.wdh_fragen) ODER wieder aufgegangen
  --   (geoeffnet_am gesetzt oder landung.wieder_gelandet), und NICHT abgelegt (abgelegt = gelandet, Stufe 4, kein wdh_ab/wdh_lerntage/faellig_am; eine gerade offene Etappe ist nicht abgelegt).
  --   {anzahl, liste [{einheit_id, lernziel, grund fragen|wieder_auf|beides, fragen_max}] höchstens 20, beides zuerst}. Der Zähler gilt seit WDH-R2 und wird nie zurückgesetzt.
  with s as (
    select ks.einheit_id, ks.lernziel,
           coalesce((select max(coalesce((x.value->>'richtig')::int, 0) + coalesce((x.value->>'falsch')::int, 0) + coalesce((x.value->>'tipp')::int, 0))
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
    execute $ux$revoke all on function schule.ueb_s2_schleifen(bigint) from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function schule.ueb_s2_schleifen(bigint) from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function schule.ueb_s2_schleifen(bigint) from authenticated$ux$; end if;
    execute $ux$comment on function schule.ueb_s2_schleifen(bigint) is 'UEB-S2: Etappen in einer Schleife (3 oder mehr Fragen je Wiederholung oder wieder aufgegangen, nicht abgelegt) (nur lesen)'$ux$;
    execute $ux$create or replace function schule.ueb_s2_wdh_tage(p_l bigint)
 returns jsonb language sql stable set search_path to '' set jit to 'off'
as $function$
  -- UEB-S2: wdh_tage von UEB-S1 (unverändert) mit echtem schleifen_anzahl und schleifen[] (höchstens 20) aus schule.ueb_s2_schleifen.
  with s as materialized (select schule.ueb_s2_schleifen(p_l) v)
  select schule.ueb_s1_wdh_tage(p_l) || jsonb_build_object('schleifen_anzahl', s.v->'anzahl', 'schleifen', s.v->'liste') from s;
$function$
$ux$;
    execute $ux$revoke all on function schule.ueb_s2_wdh_tage(bigint) from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function schule.ueb_s2_wdh_tage(bigint) from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function schule.ueb_s2_wdh_tage(bigint) from authenticated$ux$; end if;
    execute $ux$comment on function schule.ueb_s2_wdh_tage(bigint) is 'UEB-S2: Wiederholungs-Leiste wie UEB-S1 mit Schleifen (nur lesen)'$ux$;
    execute $ux$create or replace function schule.ueb_s2_karte(p_leiter boolean, p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- UEB-S2 (wie UEB-S1, mit ueb_s2_etappen/ueb_s2_wdh_tage und wdh_matrix.fragen_ab): die Reisekarte des Kindes; nur wenn p_leiter (Eltern/Lehrer, schule.ist_leiter des Aufrufers): je Flug mit Stufe komplett/wiederholung wdh_matrix {etappen}
-- und oben wdh_tage. Sonst genau schule.reise_karte(p_l) (Kind-Ansicht und Zugänge ohne Leitung bekommen nichts Neues).
declare v jsonb := schule.reise_karte(p_l); m jsonb;
begin
  if not coalesce(p_leiter, false) then return v; end if;
  m := schule.ueb_s2_etappen(p_l);
  return jsonb_set(v, '{kontinente}', coalesce((select jsonb_agg(case when jsonb_typeof(k->'fluege') = 'array' then jsonb_set(k, '{fluege}', coalesce(
            (select jsonb_agg(case when f->>'stufe' in ('komplett', 'wiederholung')
                                   then f || jsonb_build_object('wdh_matrix', jsonb_build_object('etappen', coalesce(m->(schule.thema_einheit((f->>'thema_id')::bigint))::text, '[]'::jsonb), 'fragen_ab', '2026-12-05', 'weg_ab', '2026-12-05T06:31:42.996498Z'))
                                   else f end order by fo) from jsonb_array_elements(k->'fluege') with ordinality q(f, fo)), '[]'::jsonb)) else k end order by ko)
          from jsonb_array_elements(v->'kontinente') with ordinality p(k, ko)), '[]'::jsonb))
         || jsonb_build_object('wdh_tage', schule.ueb_s2_wdh_tage(p_l));
end;
$function$
$ux$;
    execute $ux$revoke all on function schule.ueb_s2_karte(boolean, bigint) from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function schule.ueb_s2_karte(boolean, bigint) from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function schule.ueb_s2_karte(boolean, bigint) from authenticated$ux$; end if;
    execute $ux$comment on function schule.ueb_s2_karte(boolean, bigint) is 'UEB-S2: Reisekarte mit wdh_matrix (mit Fragen, Weg, alter Regel) und wdh_tage (mit Schleifen), nur für Eltern/Lehrer (nur lesen)'$ux$;
    end if;
    if zk = 'alt' then
      execute $ux$create or replace function schule.ueb_s1_karte(p_leiter boolean, p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- UEB-S2: die Reisekarte kommt jetzt aus schule.ueb_s2_karte (UEB-S1-Wortlaut: siehe Rücknahme). Rechte wie bisher: nur wenn p_leiter.
begin
  return schule.ueb_s2_karte(p_leiter, p_l);
end;
$function$
$ux$;
      execute $ux$comment on function schule.ueb_s1_karte(boolean, bigint) is 'UEB-S2: leitet an schule.ueb_s2_karte weiter (UEB-S1: Reisekarte mit wdh_matrix und wdh_tage, nur für Eltern/Lehrer)'$ux$;
    end if;
  end if;
  -- Selbstprüfung
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_karte(boolean, bigint)')) is distinct from '8a4381ca3058f619b96360edd98cac04' then raise exception 'UEB-S2 ABBRUCH – nichts geändert: ueb_s1_karte nicht umgestellt'; end if;
  if md5(pg_get_functiondef(to_regprocedure('api.schule_reise_karte(text, jsonb)'))) <> v_api0 then raise exception 'UEB-S2 ABBRUCH – nichts geändert: api.schule_reise_karte hat sich geändert'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_spruenge(bigint)')) is distinct from '95e214dc5f6b7f656a239e33c3623cbd' then raise exception 'UEB-S2 ABBRUCH – nichts geändert: schule.ueb_s2_spruenge(bigint) nicht im Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_etappen(bigint)')) is distinct from '2d86cd2074a3e9b50e7ff39d4af3f7f7' then raise exception 'UEB-S2 ABBRUCH – nichts geändert: schule.ueb_s2_etappen(bigint) nicht im Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_schleifen(bigint)')) is distinct from '8b42f7d296698cfb21d0db9c1358f09d' then raise exception 'UEB-S2 ABBRUCH – nichts geändert: schule.ueb_s2_schleifen(bigint) nicht im Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_wdh_tage(bigint)')) is distinct from '207a4797654a3676e66ba887ff914243' then raise exception 'UEB-S2 ABBRUCH – nichts geändert: schule.ueb_s2_wdh_tage(bigint) nicht im Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')) is distinct from '01baa1452615f2fe81d0d07d087f1fee' then raise exception 'UEB-S2 ABBRUCH – nichts geändert: schule.ueb_s2_karte(boolean, bigint) nicht im Stand'; end if;
  v_msg := format('ueb_s1_karte md5(prosrc) %s -> %s, md5(pg_get_functiondef) %s -> %s, api.schule_reise_karte unverändert (%s)', v_kp0,
                  (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_karte(boolean, bigint)')), v_kf0, md5(pg_get_functiondef(to_regprocedure('schule.ueb_s1_karte(boolean, bigint)'))), v_api0);
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_kind := schule.ueb_s1_karte(false, r.id);
    if v_kind is distinct from schule.reise_karte(r.id) then raise exception 'UEB-S2 ABBRUCH – nichts geändert: Kind-Ansicht für Kind % hat sich geändert', r.id; end if;
    v_s2 := schule.ueb_s1_karte(true, r.id);
    v_vorhanden := v_vor ? r.id::text;
    if v_vorhanden then
      v_s1 := v_vor->(r.id::text);
      -- alles Bisherige gleich: die GANZE Antwort (normalisiert: ohne die bewusst geänderten/neuen Felder), nicht nur ausgewählte Teile
      if jsonb_set(jsonb_set(v_s1, '{wdh_tage}', coalesce((v_s1->'wdh_tage') - array['schleifen_anzahl', 'schleifen'], 'null'::jsonb)), '{kontinente}', (select coalesce(jsonb_agg(case when jsonb_typeof(k->'fluege') = 'array' then jsonb_set(k, '{fluege}', (select coalesce(jsonb_agg(case when f ? 'wdh_matrix' then jsonb_set(f, '{wdh_matrix}', jsonb_build_object('etappen', (select coalesce(jsonb_agg(((e - array['aufgaben_danach', 'fehler_danach', 'aufgaben_danach_test', 'fehler_danach_test', 'landung_alte_regel', 'loesungen_bei_landung', 'loesungen_ziel_heute', 'wdh_test_spruenge', 'wdh']) || jsonb_build_object('wdh', (select jsonb_agg(w - array['fragen', 'fragen_falsch', 'fragen_tipp', 'weg'] order by o) from jsonb_array_elements(e->'wdh') with ordinality qw(w, o)))) order by eo), '[]'::jsonb) from jsonb_array_elements(coalesce(f->'wdh_matrix'->'etappen', '[]'::jsonb)) with ordinality qe(e, eo)))) else f end order by fo), '[]'::jsonb) from jsonb_array_elements(k->'fluege') with ordinality q(f, fo))) else k end order by ko), '[]'::jsonb) from jsonb_array_elements(v_s1->'kontinente') with ordinality p(k, ko))) is distinct from jsonb_set(jsonb_set(v_s2, '{wdh_tage}', coalesce((v_s2->'wdh_tage') - array['schleifen_anzahl', 'schleifen'], 'null'::jsonb)), '{kontinente}', (select coalesce(jsonb_agg(case when jsonb_typeof(k->'fluege') = 'array' then jsonb_set(k, '{fluege}', (select coalesce(jsonb_agg(case when f ? 'wdh_matrix' then jsonb_set(f, '{wdh_matrix}', jsonb_build_object('etappen', (select coalesce(jsonb_agg(((e - array['aufgaben_danach', 'fehler_danach', 'aufgaben_danach_test', 'fehler_danach_test', 'landung_alte_regel', 'loesungen_bei_landung', 'loesungen_ziel_heute', 'wdh_test_spruenge', 'wdh']) || jsonb_build_object('wdh', (select jsonb_agg(w - array['fragen', 'fragen_falsch', 'fragen_tipp', 'weg'] order by o) from jsonb_array_elements(e->'wdh') with ordinality qw(w, o)))) order by eo), '[]'::jsonb) from jsonb_array_elements(coalesce(f->'wdh_matrix'->'etappen', '[]'::jsonb)) with ordinality qe(e, eo)))) else f end order by fo), '[]'::jsonb) from jsonb_array_elements(k->'fluege') with ordinality q(f, fo))) else k end order by ko), '[]'::jsonb) from jsonb_array_elements(v_s2->'kontinente') with ordinality p(k, ko))) then raise exception 'UEB-S2 ABBRUCH – nichts geändert: Kind %: bisherige Felder der Reisekarte verändert', r.id; end if;
      if exists (select 1 from (select f->>'thema_id' t, e->>'lernziel' lz, e from jsonb_array_elements(v_s1->'kontinente') k, jsonb_array_elements(k->'fluege') f, jsonb_array_elements(coalesce(f->'wdh_matrix'->'etappen', '[]'::jsonb)) e) a join (select f->>'thema_id' t, e->>'lernziel' lz, e from jsonb_array_elements(v_s2->'kontinente') k, jsonb_array_elements(k->'fluege') f, jsonb_array_elements(coalesce(f->'wdh_matrix'->'etappen', '[]'::jsonb)) e) n using (t, lz)
                  where (n.e->>'aufgaben_danach')::int <> (a.e->>'aufgaben_danach')::int + (n.e->>'aufgaben_danach_test')::int
                     or (n.e->>'fehler_danach')::int <> (a.e->>'fehler_danach')::int + (n.e->>'fehler_danach_test')::int) then
        raise exception 'UEB-S2 ABBRUCH – nichts geändert: Kind %: aufgaben_danach nicht = bisher + Test/Korrektur', r.id; end if;
    end if;
    select count(*) filter (where (e->>'fehler_danach_test')::int > (e->>'aufgaben_danach_test')::int or (e->>'fehler_danach')::int > (e->>'aufgaben_danach')::int
                              or (e->>'aufgaben_danach_test')::int > (e->>'aufgaben_danach')::int or (e->>'fehler_danach_test')::int > (e->>'fehler_danach')::int
                              or (e->>'loesungen_ziel_heute') is null or (e->>'landung_alte_regel') is not null and jsonb_typeof(e->'landung_alte_regel') <> 'boolean'
                              or (e->>'landung_alte_regel') = 'true' and (e->>'loesungen_bei_landung') is not null and (e->>'loesungen_bei_landung')::int >= (e->>'loesungen_ziel_heute')::int
                              or (e->>'landung_alte_regel') = 'false' and (e->>'loesungen_bei_landung')::int < (e->>'loesungen_ziel_heute')::int
                              or (e->>'landung_art' = 'gesetzt' and (e->>'landung_alte_regel') is not null)
                              or exists (select 1 from jsonb_array_elements(e->'wdh') w where jsonb_typeof(w->'weg') not in ('null', 'string') or (w->>'weg') not in ('runde', 'misch', 'test') and (w->>'weg') is not null
                                          or (w->>'weg') is not null and w->>'status' <> 'bestanden'
                                          or ((w->>'fragen') is null) <> ((w->>'fragen_falsch') is null) or ((w->>'fragen') is null) <> ((w->>'fragen_tipp') is null)
                                          or (w->>'fragen') is not null and (w->>'fragen')::int < (w->>'fragen_falsch')::int + (w->>'fragen_tipp')::int)),
           count(*), count(*) filter (where exists (select 1 from jsonb_array_elements(e->'wdh') w where (w->>'fragen') is not null)),
           count(*) filter (where e->>'landung_alte_regel' = 'true'), coalesce(sum((e->>'aufgaben_danach_test')::int), 0)
      into v_bad, v_et, v_zd, v_alt, v_tst
      from jsonb_array_elements(v_s2->'kontinente') k, jsonb_array_elements(k->'fluege') f, jsonb_array_elements(coalesce(f->'wdh_matrix'->'etappen', '[]'::jsonb)) e;
    if v_bad > 0 then raise exception 'UEB-S2 ABBRUCH – nichts geändert: % unplausible Etappen für Kind %', v_bad, r.id; end if;
    if exists (select 1 from jsonb_array_elements(v_s2->'kontinente') k, jsonb_array_elements(k->'fluege') f
                where (f ? 'wdh_matrix') and (f->'wdh_matrix'->>'fragen_ab') is distinct from '2026-12-05') then
      raise exception 'UEB-S2 ABBRUCH – nichts geändert: Kind %: fragen_ab fehlt', r.id; end if;
    v_t := v_s2->'wdh_tage';
    if jsonb_typeof(v_t->'schleifen_anzahl') <> 'number' or (v_t->>'schleifen_anzahl')::int < 0 or jsonb_array_length(v_t->'schleifen') <> least((v_t->>'schleifen_anzahl')::int, 20) then
      raise exception 'UEB-S2 ABBRUCH – nichts geändert: Kind %: schleifen_anzahl/schleifen unstimmig', r.id; end if;
    v_kurz := v_kurz || format('; K%s Et%s Zd%s Sch%s Alt%s T%s', r.id, v_et, v_zd, v_t->>'schleifen_anzahl', v_alt, v_tst);
  end loop;
  raise exception '%', left(format('UEB-S2 PROBELAUF bestanden, ALLES zurückgerollt – %s – %s', v_msg, v_kurz), 590);
end $ub2$;
