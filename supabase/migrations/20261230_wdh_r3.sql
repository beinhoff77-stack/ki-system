-- WDH-R3 „Zurückgeben“ – einmalige Rückgabe verlorener Wiederholungs-Stufen (Einspielen).
-- Erzeugt von tools/tests/wdh_r3_einspielen.py – nicht von Hand ändern (außer der Liste v_wahl unten). Test: tools/tests/wdh_r3_test.py. Beschreibung: inhalte/plan/wdh-r3-beschreibung.md.
-- Ursache: flug_wieder_wdh (über plan_setzen_intern) setzt alle sitzenden Etappen eines Flugs auf wdh_stufe 0 – ohne Warnung. Der Stand davor steht im Protokoll
-- (schule.route_aenderung.ereignis -> karten[].vorher). Hier: je Etappe verloren = vorher.wdh_stufe; neu = min(4, heutige Stufe + verloren); nie ablegen, nie senken.
-- Nur Etappen, die heute sitzen, seit dem Eintrag nicht neu gelandet sind (sitzt_am wie vorher.sitzt_am), nicht abgelegt sind, nicht in der heutigen OFFENEN Runde stehen
-- und deren Rücksetzen nachweisbar ist (wdh_ab nicht vor dem Eintrag: flug_wieder_wdh setzt wdh_ab auf die Zeit des Eintrags). Übersprungene werden gemeldet.
-- Fälligkeit: nie früher als bisher (Regel wie WDH-R1): wdh_lerntage + Differenz der Standardabstände (1, 3, 7, 14, 30), faellig_am + Differenz Tage, wdh_ab bleibt; schon fällige
-- warten ab jetzt die Differenz (wdh_ab = jetzt). KEINE Sterne (für die damals bestandenen Wiederholungen hat das Kind sie bekommen); wdh_sprung und wdh_erlass bleiben unverändert.
-- Geändert nur wdh_stufe, wdh_lerntage, faellig_am, wdh_ab in schule.karte_stand. Sicherung: schule.wdh_zurueckgabe_sicherung (lauf wdh_r3). Einmalig: ein zweiter Lauf ändert nichts. Kein DROP, kein DELETE.
-- WAHL DER EINTRÄGE: 272 = Kind 1, eindeutig ungewolltes Zurücksetzen (Standard). 274 und 108 = Kind 2, fachlich unklar (siehe Beschreibung) und nur auf ausdrückliche Ansage zuwählen:
-- die Liste unten ändern, z. B. '{272,274}' oder '{272,274,108}'. Erlaubt sind nur die geprüften ids 108, 272, 274; die Probe meldet auch die nicht gewählten.
-- Die Einträge werden über ihre Merkmale gefunden (anlass plan, karten[].vorher.wdh_stufe > 0) UND gegen die erwarteten ids/Zahlen geprüft; jede Abweichung = Abbruch ohne Änderung.
-- Vorbedingungen: md5 von schule.karte_wdh_ereignis(), schule.karte_faellig(schule.karte_stand), schule.karte_wdh_in(schule.karte_stand), schule.wdh_runde_sperre(bigint); Trigger auf karte_stand: außer schule.karte_wdh_ereignis(), schule.karte_wdh_zaehler() keiner, der auf diese Spalten reagiert.
-- SPERREN (Gegenprüfungen 1452 und 1459), Reihenfolge Kind-Zeile < Rundensperre < Karten, ERST DANACH lesen (Protokoll, Eignung, Stufen):
--   1. Zeile des Kindes in schule.lernender, je aktivem Kind aufsteigend, FOR NO KEY UPDATE. plan_setzen_intern (LB-3, auch der Rückgängig-Weg im selben Schritt) nimmt dieselbe Zeile mit
--      FOR UPDATE zuerst und setzt danach Karten zurück; beide Arten stehen im Konflikt, Planspeichern und dieses Paket sind je Kind also serialisiert. NO KEY UPDATE statt UPDATE, damit
--      die Schlüssel-Freigabe der Fremdschlüssel (Antwort-Einträge wie Sterne/abgelegt) nicht blockiert: sonst könnte eine Antwort, die ihre Karte hält und auf die Kind-Zeile wartet,
--      mit uns (Kind-Zeile gehalten, Karte erwartet) in einen Deadlock laufen.
--   2. Rundensperre je Kind: pg_try_advisory_xact_lock auf denselben Schlüssel wie schule.wdh_runde_sperre, OHNE zu warten (belegt = sofortiger Abbruch „Runde belegt“).
--   3. ALLE Karten der Kinder FOR UPDATE NOWAIT (Kind, einheit_id, lernziel): ist irgendeine belegt, sofortiger Abbruch „Karte belegt – ein Kind antwortet gerade; nichts geändert“.
--   Warum kein Zyklus (Gegenprüfung 1464): dieses Paket WARTET nur auf die Kind-Zeile und hält dabei weder Rundensperre noch Karte. Auf Karten und Runde wartet es nie. Eine Kette
--   Antwort(hält Karte A, will Karte B) – Antwort/Mischantwort(hält B, will A) – wir kann also nicht entstehen: wer von uns eine Sperre hält, wartet auf nichts. Der echte Antwortweg
--   (versuch_karte > offene_entscheiden > versuch_buchen > karte_buchen sperrt die Karte eines älteren offenen Versuchs, nachdem die aktuelle Karte schon gesperrt ist) kann damit
--   mit uns keinen Deadlock bilden; eine laufende Antwort lässt unser Paket abbrechen (nicht umgekehrt), und die Antwort läuft ungestört weiter.
--   Reihenfolge der anderen Wege: plan_setzen_intern Kind-Zeile, dann Karten (keine Rundensperre); karte_buchen, misch_buchen (UPDATE der Karte) und versuch_test_wdh nur die eigene Karte;
--   wdh_runde_holen/wdh_staffel_strecken Rundensperre, dann Karten. Planänderungen und Rückgängig, die vor unserer Sperre fertig sind, sind sichtbar (Einträge werden
--   erst NACH den Sperren gelesen); spätere warten bis zum Ende dieser Transaktion und setzen dann nach eigenem Protokolleintrag zurück.
--   READ COMMITTED; lock_timeout 3 s (nur für die Kind-Zeile): Sperrkonflikt = Abbruch ohne Änderung. Vorab (vor den Sperren) und unter den Sperren Abbruch, wenn ein betroffenes Kind in den letzten 15 Minuten
-- geantwortet hat oder ein Test läuft. Eine do-Anweisung = eine Transaktion.
do $wr3$
declare
  v_wahl bigint[] := '{272}';   -- <<< HIER wählen: 272 allein = Standard; 274 / 108 nur auf Ansage ergänzen
  fehler text[] := '{}'; r record; v_kurz text := ''; v_vor jsonb; v_nach jsonb; n int := 0; v_t text; v_kinder bigint[]; v_alle bigint[]; v_k jsonb; v_info text;
  v_fa_vor jsonb := '{}'::jsonb; v_rg_vor jsonb := '{}'::jsonb; v_bk_vor jsonb := '{}'::jsonb; v_fv jsonb; v_rg int; v_gef bigint[]; v_r1 int; v_abg_vor bigint; v_st_vor text; i int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_wdh_ereignis()')) is distinct from '80e2d20d3df01cae6795a2be342f19ad' then
    fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet 80e2d20d3df01cae6795a2be342f19ad)', 'schule.karte_wdh_ereignis()', (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_wdh_ereignis()'))); end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_faellig(schule.karte_stand)')) is distinct from '3f038037554a0c27ab57cbac48c8ca21' then
    fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet 3f038037554a0c27ab57cbac48c8ca21)', 'schule.karte_faellig(schule.karte_stand)', (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_faellig(schule.karte_stand)'))); end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_wdh_in(schule.karte_stand)')) is distinct from '39d2e6f2603760e7d5056c44d68684f7' then
    fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet 39d2e6f2603760e7d5056c44d68684f7)', 'schule.karte_wdh_in(schule.karte_stand)', (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.karte_wdh_in(schule.karte_stand)'))); end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.wdh_runde_sperre(bigint)')) is distinct from 'a6640129fbcb9d27acdc97eb0cd7f65a' then
    fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet a6640129fbcb9d27acdc97eb0cd7f65a)', 'schule.wdh_runde_sperre(bigint)', (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.wdh_runde_sperre(bigint)'))); end if;
  if exists (select 1 from pg_trigger t join pg_proc p on p.oid = t.tgfoid where t.tgrelid = 'schule.karte_stand'::regclass and not t.tgisinternal
              and (t.tgtype & 16) <> 0 and p.oid <> all (array[coalesce(to_regprocedure('schule.karte_wdh_ereignis()')::oid, 0), coalesce(to_regprocedure('schule.karte_wdh_zaehler()')::oid, 0)]::oid[])
              and (t.tgattr::text = '' or exists (select 1 from unnest(t.tgattr::int2[]) a join pg_attribute pa on pa.attrelid = t.tgrelid and pa.attnum = a
                                                    where pa.attname in ('wdh_stufe', 'wdh_lerntage', 'faellig_am', 'wdh_ab')))) then
    fehler := fehler || text 'Trigger auf schule.karte_stand reagiert auf die geänderten Spalten'; end if;
  if to_regclass('schule.route_aenderung') is null or to_regclass('schule.wdh_runde_etappe') is null or to_regclass('schule.wdh_runde') is null or to_regclass('schule.abgelegt') is null
     or to_regclass('schule.sterne') is null then fehler := fehler || text 'Tabellen fehlen (route_aenderung, wdh_runde, wdh_runde_etappe, abgelegt, sterne)'; end if;
  if v_wahl is null or cardinality(v_wahl) = 0 or not (v_wahl <@ array[108, 272, 274]::bigint[]) then
    fehler := fehler || format('v_wahl ungültig (%s): erlaubt sind nur 108, 272, 274', v_wahl); end if;
  if cardinality(fehler) > 0 then raise exception 'WDH-R3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Sicherung (einmalig angelegt)
  if to_regclass('schule.wdh_zurueckgabe_sicherung') is null then
    execute $x$create table schule.wdh_zurueckgabe_sicherung (
      lauf text not null, lernender_id bigint not null, einheit_id bigint not null, lernziel text not null, protokoll_id bigint not null, verloren integer not null,
      vorher jsonb not null, nachher jsonb not null, am timestamptz not null default now(), zurueck_am timestamptz,
      primary key (lauf, lernender_id, einheit_id, lernziel))$x$;
    execute 'alter table schule.wdh_zurueckgabe_sicherung enable row level security';
    execute 'revoke all on table schule.wdh_zurueckgabe_sicherung from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.wdh_zurueckgabe_sicherung from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.wdh_zurueckgabe_sicherung from authenticated'; end if;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute 'revoke all on table schule.wdh_zurueckgabe_sicherung from council_mcp'; end if;
    execute $x$comment on table schule.wdh_zurueckgabe_sicherung is 'WDH-R3: Stand je Etappe vor/nach der Rückgabe verlorener Wiederholungs-Stufen (Rücknahme: tools/tests/aus/wdh_r3_ruecknahme.sql)'$x$;
  end if;
  -- Schreib-Rennen: ERST sperren, DANACH lesen (Muster WDH-R1). Bis hierher wurde keine Zeile von karte_stand oder route_aenderung gelesen.
  if current_setting('transaction_isolation') <> 'read committed' then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: Transaktion nicht READ COMMITTED'; end if;
  v_alle := array(select l.id from schule.lernender l where l.aktiv and not l.ist_test order by l.id);
  -- Vorabprüfung (Gegenprüfung 1464, nur zum frühen Abbruch; unter den Sperren unten wird sie wiederholt): kein gewähltes Kind übt gerade, kein Test läuft
  if exists (select 1 from schule.versuch v where v.lernender_id in (select q.lernender_id from (select a.id, a.lernender_id, a.am, a.ereignis from schule.route_aenderung a
        where a.anlass = 'plan' and jsonb_typeof(a.ereignis->'karten') = 'array'
          and exists (select 1 from jsonb_array_elements(a.ereignis->'karten') x
                       where jsonb_typeof(x->'vorher') = 'object' and coalesce((x->'vorher'->>'wdh_stufe')::int, 0) > 0)) q where q.id = any(v_wahl)) and v.am > now() - interval '15 minutes')
     or exists (select 1 from schule.testsitzung t where t.lernender_id in (select q.lernender_id from (select a.id, a.lernender_id, a.am, a.ereignis from schule.route_aenderung a
        where a.anlass = 'plan' and jsonb_typeof(a.ereignis->'karten') = 'array'
          and exists (select 1 from jsonb_array_elements(a.ereignis->'karten') x
                       where jsonb_typeof(x->'vorher') = 'object' and coalesce((x->'vorher'->>'wdh_stufe')::int, 0) > 0)) q where q.id = any(v_wahl)) and t.status = 'laeuft') then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: ein Kind übt gerade oder ein Test läuft – später erneut'; end if;
  -- Sperren; auf KEINE Kartensperre und keine Rundensperre wird gewartet (nur die Kind-Zeile, bis lock_timeout)
  begin
    perform 1 from schule.lernender l where l.id = any(v_alle) order by l.id for no key update;
  exception when lock_not_available then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: Sperrkonflikt (Kind gerade in Benutzung, z. B. Planspeichern) – später erneut';
  end;
  foreach n in array coalesce(v_alle, '{}') loop
    if not pg_try_advisory_xact_lock(hashtext('schule.wdh_runde'), n::int) then
      raise exception 'WDH-R3 ABBRUCH – nichts geändert: Runde belegt (Rundenbildung läuft gerade) – später erneut'; end if;
  end loop;
  begin
    perform 1 from schule.karte_stand k where k.lernender_id = any(v_alle) order by k.lernender_id, k.einheit_id, k.lernziel for update nowait;
  exception when lock_not_available then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: Karte belegt – ein Kind antwortet gerade; nichts geändert';
  end;
  -- erst jetzt (unter Sperre): Einträge nach Merkmalen finden und gegen die Erwartung prüfen
  v_gef := array(select q.id from (select a.id, a.lernender_id, a.am, a.ereignis from schule.route_aenderung a
        where a.anlass = 'plan' and jsonb_typeof(a.ereignis->'karten') = 'array'
          and exists (select 1 from jsonb_array_elements(a.ereignis->'karten') x
                       where jsonb_typeof(x->'vorher') = 'object' and coalesce((x->'vorher'->>'wdh_stufe')::int, 0) > 0)) q order by q.id);
  if v_gef is distinct from array[108, 272, 274]::bigint[] then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: gefundene Einträge mit verlorener Stufe %, erwartet [108, 272, 274]', v_gef; end if;
  for r in select x.*, q.lernender_id, q.am, q.ereignis,
                  jsonb_array_length(q.ereignis->'karten') kt,
                  (select count(*) from jsonb_array_elements(q.ereignis->'karten') y where jsonb_typeof(y->'vorher') = 'object') kv,
                  (select count(*) from jsonb_array_elements(q.ereignis->'karten') y where jsonb_typeof(y->'vorher') = 'object' and (y->'vorher'->>'wdh_stufe')::int > 0) mit_ist,
                  (select coalesce(sum((y->'vorher'->>'wdh_stufe')::int), 0) from jsonb_array_elements(q.ereignis->'karten') y where jsonb_typeof(y->'vorher') = 'object') summe_ist,
                  (select array_agg(distinct (y->>'einheit_id')::bigint order by (y->>'einheit_id')::bigint) from jsonb_array_elements(q.ereignis->'karten') y) einh
             from (values (108, 2, array[2]::bigint[], 8, 1, 2, '2026-11-20 12:53:49', '{"fertig_durch_abwahl": 1}'::jsonb),
         (272, 1, array[1]::bigint[], 13, 12, 30, '2026-11-28 05:46:54', '{"entfernt": 0, "fertig_durch_abwahl": 0, "karten_zurueck": 0, "wieder_offen": 0}'::jsonb),
         (274, 2, array[93]::bigint[], 7, 3, 5, '2026-11-28 08:34:38', '{"wieder_offen": 1}'::jsonb)) x(id, kind, einheiten, karten, mit, summe, am_erw, kopf)
             join (select a.id, a.lernender_id, a.am, a.ereignis from schule.route_aenderung a
        where a.anlass = 'plan' and jsonb_typeof(a.ereignis->'karten') = 'array'
          and exists (select 1 from jsonb_array_elements(a.ereignis->'karten') x
                       where jsonb_typeof(x->'vorher') = 'object' and coalesce((x->'vorher'->>'wdh_stufe')::int, 0) > 0)) q on q.id = x.id loop
    if r.kt <> r.karten then fehler := fehler || format('Eintrag %s: %s Elemente in karten[] (davon %s mit vorher-Objekt, Rest vorher = null), erwartet %s Elemente', r.id, r.kt, r.kv, r.karten); end if;
    if r.mit_ist <> r.mit then fehler := fehler || format('Eintrag %s: %s Karten mit Stufe > 0, erwartet %s', r.id, r.mit_ist, r.mit); end if;
    if r.summe_ist <> r.summe then fehler := fehler || format('Eintrag %s: Summe der Stufen %s, erwartet %s', r.id, r.summe_ist, r.summe); end if;
    if r.einh is distinct from r.einheiten then fehler := fehler || format('Eintrag %s: Einheiten %s, erwartet %s', r.id, r.einh, r.einheiten); end if;
    if to_char(r.am at time zone 'UTC', 'YYYY-MM-DD HH24:MI:SS') <> r.am_erw then fehler := fehler || format('Eintrag %s: Zeit weicht ab', r.id); end if;
    if not (r.ereignis @> r.kopf) then fehler := fehler || format('Eintrag %s: Kopf (entfernt/wieder_offen/fertig_durch_abwahl …) weicht ab', r.id); end if;
    if coalesce((r.ereignis->>'zurueckgenommen')::boolean, false) then fehler := fehler || format('Eintrag %s: wurde zurückgenommen (Rückgängig) – dann ist nichts verloren', r.id); end if;
    if r.lernender_id <> r.kind then fehler := fehler || format('Eintrag %s: gehört zu Kind-ID %s, erwartet Kind-ID %s', r.id, r.lernender_id, r.kind); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'WDH-R3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Karten der Einträge mit Lage heute und Grund (unter Sperre gelesen); gewählte Einträge dürfen sich nicht überschneiden
  v_k := (select coalesce(jsonb_agg(to_jsonb(c)), '[]'::jsonb) from (select e.id eid, e.lernender_id l, (x->>'einheit_id')::bigint einheit_id, x->>'lernziel' lernziel, (x->'vorher'->>'wdh_stufe')::int verloren,
          k.wdh_stufe alt_stufe,
          case when k.lernender_id is null then 'karte_fehlt'
               when exists (select 1 from schule.wdh_zurueckgabe_sicherung z where z.lauf = 'wdh_r3' and z.lernender_id = e.lernender_id and z.einheit_id = (x->>'einheit_id')::bigint and z.lernziel = x->>'lernziel') then 'schon'
               when not coalesce((x->'vorher'->>'sitzt')::boolean, false) then 'vorher_nicht_gelandet'
               when not k.sitzt then 'nicht_gelandet'
               when k.sitzt_am is distinct from (x->'vorher'->>'sitzt_am')::timestamptz then 'neu_gelandet'
               when exists (select 1 from schule.abgelegt g where g.lernender_id = e.lernender_id and g.bezug = 'etappe:' || (x->>'einheit_id') || ':' || (x->>'lernziel')) then 'abgelegt'
               when exists (select 1 from schule.route_aenderung a2 cross join lateral jsonb_array_elements(a2.ereignis->'karten') x2
                             where a2.anlass = 'plan' and a2.lernender_id = e.lernender_id and a2.id <> e.id and (a2.am, a2.id) > (e.am, e.id)
                               and (x2->>'einheit_id')::bigint = (x->>'einheit_id')::bigint and x2->>'lernziel' = x->>'lernziel'
                               and jsonb_typeof(x2->'vorher') = 'object' and coalesce((x2->'vorher'->>'wdh_stufe')::int, 0) > 0) then 'spaeter_zurueckgesetzt'
               when k.wdh_ab is null then 'ohne_wdh_ab'
               when k.wdh_ab < e.am then 'kein_reset_nachweis'
               when exists (select 1 from schule.wdh_runde_etappe re join schule.wdh_runde w on w.lernender_id = re.lernender_id and w.tag = re.tag
                             where re.lernender_id = e.lernender_id and re.einheit_id = (x->>'einheit_id')::bigint and re.lernziel = x->>'lernziel'
                               and re.tag = schule.heute_tag(e.lernender_id) and re.bearbeitet_am is null and w.fertig_am is null) then 'in_runde'
               when k.wdh_stufe >= 4 then 'obergrenze'
               else 'ok' end grund,
          least((x->'vorher'->>'wdh_stufe')::int, 4 - coalesce(k.wdh_stufe, 4)) n,
          -- WDH-R1-Anspruch (eigene Landung, Art direkt/sauber, nicht gesetzt, nicht wieder gelandet, Vermerk vor_wd6 oder keiner), der wegen Stufe 0 offen blieb
          coalesce(k.landung_art in ('direkt', 'sauber') and (k.wdh_erlass is null or k.wdh_erlass = '{"vor_wd6": true}'::jsonb)
                   and k.gesetzt_am is null and k.wdh_gesetzt_am is null and not coalesce((k.landung->>'wieder_gelandet')::boolean, false)
                   and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am, false) r1
     from (select a.id, a.lernender_id, a.am, a.ereignis from schule.route_aenderung a
        where a.anlass = 'plan' and jsonb_typeof(a.ereignis->'karten') = 'array'
          and exists (select 1 from jsonb_array_elements(a.ereignis->'karten') x
                       where jsonb_typeof(x->'vorher') = 'object' and coalesce((x->'vorher'->>'wdh_stufe')::int, 0) > 0)) e cross join lateral jsonb_array_elements(e.ereignis->'karten') x
     left join schule.karte_stand k on k.lernender_id = e.lernender_id and k.einheit_id = (x->>'einheit_id')::bigint and k.lernziel = x->>'lernziel'
    where jsonb_typeof(x->'vorher') = 'object' and (x->'vorher'->>'wdh_stufe')::int > 0) c);
  if exists (select 1 from jsonb_to_recordset(v_k) as c(eid bigint, l bigint, einheit_id bigint, lernziel text, verloren int, alt_stufe int, grund text, n int, r1 boolean) where c.eid = any(v_wahl) group by c.l, c.einheit_id, c.lernziel having count(*) > 1) then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: eine Etappe steht in mehreren gewählten Einträgen'; end if;
  v_kinder := array(select distinct c.l from jsonb_to_recordset(v_k) as c(eid bigint, l bigint, einheit_id bigint, lernziel text, verloren int, alt_stufe int, grund text, n int, r1 boolean) where c.eid = any(v_wahl) order by 1);
  -- Gegenprüfung 1459: zurückgegebene Etappen dürfen keinen offenen WDH-R1-Anspruch haben (sonst neu entscheiden)
  v_r1 := (select count(*) from jsonb_to_recordset(v_k) as c(eid bigint, l bigint, einheit_id bigint, lernziel text, verloren int, alt_stufe int, grund text, n int, r1 boolean) where c.eid = any(v_wahl) and c.grund = 'ok' and c.r1);
  if v_r1 > 0 then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: R1-Anspruch offen: % Etappe(n) hätten nach den WDH-R1-Regeln einen Erlass bekommen, bekamen ihn wegen Stufe 0 aber nicht – neu entscheiden', v_r1; end if;
  if exists (select 1 from schule.versuch v where v.lernender_id = any(v_kinder) and v.am > now() - interval '15 minutes')
     or exists (select 1 from schule.testsitzung t where t.lernender_id = any(v_kinder) and t.status = 'laeuft') then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: ein Kind übt gerade oder ein Test läuft – später erneut'; end if;
  -- Info je Eintrag (auch die nicht gewählten): ok Etappen/zurückzugebende Stufen von Karten/verlorenen Stufen [Gründe der übersprungenen]
  v_info := (select string_agg(format('E%s%s ok%s/%s von %s/%s%s', q.eid, case when q.eid = any(v_wahl) then '' else '(nicht gewählt)' end, q.ok, q.stufen, q.karten, q.verloren,
                                      case when q.gruende is not null then ' [' || q.gruende || ']' else '' end), '; ' order by q.eid)
               from (select c.eid, count(*) filter (where c.grund = 'ok') ok, coalesce(sum(c.n) filter (where c.grund = 'ok'), 0) stufen, count(*) karten, sum(c.verloren) verloren,
                            (select string_agg(g.grund || g.cnt, ' ' order by g.grund) from (select c2.grund, count(*) cnt from jsonb_to_recordset(v_k) as c2(eid bigint, l bigint, einheit_id bigint, lernziel text, verloren int, alt_stufe int, grund text, n int, r1 boolean) where c2.eid = c.eid and c2.grund <> 'ok' group by 1) g) gruende
                       from jsonb_to_recordset(v_k) as c(eid bigint, l bigint, einheit_id bigint, lernziel text, verloren int, alt_stufe int, grund text, n int, r1 boolean) group by c.eid) q);
  foreach n in array coalesce(v_kinder, '{}') loop
    v_fa_vor := v_fa_vor || jsonb_build_object(n::text, (select count(*) from schule.karte_stand k where k.lernender_id = n and schule.karte_faellig(k)));
    v_rg := null;
    if to_regprocedure('schule.wdh_runde_groesse(bigint, integer)') is not null then
      execute 'select schule.wdh_runde_groesse($1, $2)' into v_rg using n, (v_fa_vor->>(n::text))::int; end if;
    v_rg_vor := v_rg_vor || jsonb_build_object(n::text, v_rg);
    v_bk_vor := v_bk_vor || jsonb_build_object(n::text, (select count(*) filter (where w between 1 and 5) || '/' || count(*) filter (where w between 6 and 10) || '/' || count(*) filter (where w between 11 and 20)
                || '/' || count(*) filter (where w > 20) from (select schule.karte_wdh_in(k) w from schule.karte_stand k where k.lernender_id = n and k.sitzt) q));
  end loop;
  v_fv := (select coalesce(jsonb_object_agg(k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel, true), '{}') from schule.karte_stand k
            where k.lernender_id = any(v_kinder) and schule.karte_faellig(k));
  v_vor := (select jsonb_object_agg(k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel, to_jsonb(k) - array['wdh_stufe', 'wdh_lerntage', 'faellig_am', 'wdh_ab']) from schule.karte_stand k);
  v_abg_vor := (select count(*) from schule.abgelegt);
  v_st_vor := (select count(*) || '/' || coalesce(sum(menge), 0) from schule.sterne);
  -- zurückgeben (je Etappe)
  n := 0;
  for r in select c.* from jsonb_to_recordset(v_k) as c(eid bigint, l bigint, einheit_id bigint, lernziel text, verloren int, alt_stufe int, grund text, n int, r1 boolean) where c.eid = any(v_wahl) and c.grund = 'ok' order by c.l, c.einheit_id, c.lernziel loop
    declare k schule.karte_stand; v_neu smallint; v_diff smallint; v_war boolean;
    begin
      select * into k from schule.karte_stand x where x.lernender_id = r.l and x.einheit_id = r.einheit_id and x.lernziel = r.lernziel for update;
      v_neu := least(4, k.wdh_stufe + r.verloren);
      -- Fälligkeit nie früher als bisher (Regel WDH-R1): Differenz der Standardabstände; war die Etappe schon fällig, wartet sie ab jetzt genau die Differenz
      v_diff := (array[1, 3, 7, 14, 30])[v_neu + 1] - (array[1, 3, 7, 14, 30])[k.wdh_stufe + 1];
      v_war := coalesce(schule.karte_faellig(k), false);
      update schule.karte_stand set wdh_stufe = v_neu,
             wdh_ab = case when v_war then now() else k.wdh_ab end,
             wdh_lerntage = case when k.wdh_lerntage is null then null when v_war then v_diff else k.wdh_lerntage + v_diff end,
             faellig_am = case when v_war then now() + v_diff * interval '1 day'
                               else coalesce(k.faellig_am, k.wdh_ab + coalesce(k.wdh_lerntage, 0) * interval '1 day') + v_diff * interval '1 day' end
       where lernender_id = r.l and einheit_id = r.einheit_id and lernziel = r.lernziel;
      insert into schule.wdh_zurueckgabe_sicherung (lauf, lernender_id, einheit_id, lernziel, protokoll_id, verloren, vorher, nachher)
      select 'wdh_r3', x.lernender_id, x.einheit_id, x.lernziel, r.eid, r.verloren,
             jsonb_build_object('wdh_stufe', k.wdh_stufe, 'wdh_lerntage', k.wdh_lerntage, 'faellig_am', k.faellig_am, 'wdh_ab', k.wdh_ab),
             jsonb_build_object('wdh_stufe', x.wdh_stufe, 'wdh_lerntage', x.wdh_lerntage, 'faellig_am', x.faellig_am, 'wdh_ab', x.wdh_ab)
        from schule.karte_stand x where x.lernender_id = r.l and x.einheit_id = r.einheit_id and x.lernziel = r.lernziel;
      n := n + 1;
    end;
  end loop;
  -- Selbstprüfung: übrige Spalten aller Karten unverändert, Obergrenze, nie gesenkt, nichts abgelegt, keine Sterne, Testkind unberührt, nie früher fällig
  v_nach := (select jsonb_object_agg(k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel, to_jsonb(k) - array['wdh_stufe', 'wdh_lerntage', 'faellig_am', 'wdh_ab']) from schule.karte_stand k);
  if v_nach is distinct from v_vor then raise exception 'WDH-R3 ABBRUCH – nichts geändert: andere Spalten von karte_stand wurden mitgeändert'; end if;
  if exists (select 1 from schule.wdh_zurueckgabe_sicherung z where z.lauf = 'wdh_r3' and z.am = now()
              and ((z.nachher->>'wdh_stufe')::int > 4 or (z.nachher->>'wdh_stufe')::int <= (z.vorher->>'wdh_stufe')::int
                   or (z.nachher->>'wdh_stufe')::int <> least(4, (z.vorher->>'wdh_stufe')::int + z.verloren)))
     or exists (select 1 from schule.wdh_zurueckgabe_sicherung z join schule.lernender l on l.id = z.lernender_id where l.ist_test)
     or (select count(*) from schule.wdh_zurueckgabe_sicherung z where z.lauf = 'wdh_r3' and z.am = now()) <> n
     or (select count(*) from schule.abgelegt) <> v_abg_vor
     or (select count(*) || '/' || coalesce(sum(menge), 0) from schule.sterne) <> v_st_vor then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: Grenzen, Sicherung, Ablage oder Sterne nicht wie erwartet'; end if;
  if exists (select 1 from schule.karte_stand k where k.lernender_id = any(v_kinder) and schule.karte_faellig(k)
              and not (v_fv ? (k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel))) then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: eine Etappe wäre durch das Paket früher fällig geworden'; end if;
  if exists (select 1 from unnest(v_kinder) x where (select count(*) from schule.karte_stand k where k.lernender_id = x and schule.karte_faellig(k)) > (v_fa_vor->>(x::text))::int) then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: mehr fällige Etappen als vorher'; end if;
  v_kurz := format('%s Etappen, %s Stufen zurückgegeben%s; R1-Anspruch offen: %s; je Kind: %s; Einträge: %s', n,
    (select coalesce(sum((z.nachher->>'wdh_stufe')::int - (z.vorher->>'wdh_stufe')::int), 0) from schule.wdh_zurueckgabe_sicherung z where z.lauf = 'wdh_r3' and z.am = now()),
    case when n = 0 then ' (schon gelaufen oder nichts zu tun)' else '' end, v_r1,
    coalesce((select string_agg(q.t, '; ' order by q.l) from (
      select z.lernender_id l, format('K%s E%s/S%s %s fäl%s>%s rd%s>%s in(1-5/6-10/11-20/>20) %s>%s', z.lernender_id, count(*),
               sum((z.nachher->>'wdh_stufe')::int - (z.vorher->>'wdh_stufe')::int),
               (select string_agg(q2.v || '>' || q2.b || ':' || q2.c, ',' order by q2.v, q2.b) from (select (y.vorher->>'wdh_stufe') v, (y.nachher->>'wdh_stufe') b, count(*) c
                  from schule.wdh_zurueckgabe_sicherung y where y.lauf = 'wdh_r3' and y.am = now() and y.lernender_id = z.lernender_id group by 1, 2) q2),
               v_fa_vor->>(z.lernender_id::text),
               (select count(*) from schule.karte_stand k where k.lernender_id = z.lernender_id and schule.karte_faellig(k)),
               coalesce(v_rg_vor->>(z.lernender_id::text), '-'),
               coalesce(case when to_regprocedure('schule.wdh_runde_groesse(bigint, integer)') is not null then
                 (xpath('/row/g/text()', query_to_xml(format('select schule.wdh_runde_groesse(%s, %s) g', z.lernender_id,
                   (select count(*) from schule.karte_stand k where k.lernender_id = z.lernender_id and schule.karte_faellig(k))), false, true, '')))[1]::text end, '-'),
               v_bk_vor->>(z.lernender_id::text), (select count(*) filter (where w between 1 and 5) || '/' || count(*) filter (where w between 6 and 10) || '/' || count(*) filter (where w between 11 and 20)
                || '/' || count(*) filter (where w > 20) from (select schule.karte_wdh_in(k) w from schule.karte_stand k where k.lernender_id = z.lernender_id and k.sitzt) q)) t
        from schule.wdh_zurueckgabe_sicherung z where z.lauf = 'wdh_r3' and z.am = now() group by z.lernender_id) q), '–'), v_info);
  raise notice 'WDH-R3 %', v_kurz;
end $wr3$;
