-- WDH-R1 – einmalige Rückwirkung des Wiederholungs-Erlasses (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/wdh_r1_einspielen.py – nicht von Hand ändern. Test: tools/tests/wdh_r1_test.py. Beschreibung: inhalte/plan/wdh-r1-beschreibung.md.
-- A: vor WD-6 gelandete, schon wiederholte Etappen (Vermerk vor_wd6), eigene Landung direkt (2) / sauber (1), Stufe >= 1 („großzügig“), mit Erlass-Sternen.
-- B: gesetzte Etappen von Kind-ID 2: 2 vor, ohne Sterne. Grenzen: wdh_spruenge_max je Landung, Stufe höchstens 4 (nie ablegen). Testkind unverändert.
-- Geändert nur wdh_stufe, wdh_lerntage, faellig_am, wdh_erlass, wdh_sprung, wdh_ab in schule.karte_stand. Fälligkeit: nie früher als bisher – der bisherige Fälligkeitspunkt rückt um die Differenz der
-- Standardabstände nach hinten (wdh_lerntage + Differenz, faellig_am + Differenz Tage, wdh_ab bleibt); schon fällige warten ab jetzt die Differenz (wdh_ab = jetzt). Sicherung: schule.wdh_rueckwirkung_sicherung (lauf wdh_r1).
-- Vorbedingungen: md5 von schule.karte_wdh_ereignis(), schule.karte_faellig(schule.karte_stand), schule.karte_wdh_in(schule.karte_stand), schule.wdh_runde_sperre(bigint); Trigger auf karte_stand: außer karte_wdh_ereignis keiner, der auf diese Spalten reagiert.
-- Übersprungen (und gemeldet): ohne wdh_ab, Etappe in der heutigen OFFENEN Runde (wdh_runde.fertig_am leer, Eintrag nicht bearbeitet), Obergrenze schon erreicht.
-- Abbruch: ein betroffenes Kind hat in den letzten 15 Minuten geantwortet oder ein Test läuft; Sperrkonflikt (siehe unten). Sperre je Kind wie die Runde (schule.wdh_runde_sperre), danach alle Karten (FOR UPDATE).
-- SCHREIB-RENNEN (Gegenprüfung 1452): Die 15-Minuten-Prüfung und der Advisory Lock allein schützen nicht – karte_buchen/misch_buchen nehmen den Runden-Lock nicht. Darum zu Beginn ALLE Karten der
-- aktiven Kinder (ohne Testkind) in fester Reihenfolge mit FOR UPDATE sperren und ERST DANACH Kandidaten, Eignung, Stufe und Sprungzahl lesen; die Buchungsfunktionen bleiben unverändert.
-- Begründung: Jede Buchung sperrt ihre Karte vor dem Schreiben. Vor unserer Sperre fertige Buchungen sind sichtbar und gehen in die Rechnung ein, spätere warten bis zum Ende dieser Transaktion.
-- Zwischen Auswahl und Schreiben liegt daher kein fremder Schreibvorgang auf einer Karte. lock_timeout 3 s: bei Sperrkonflikt Abbruch ohne Änderung.
-- Einmalig: ein zweiter Lauf ändert nichts. Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
do $wr1$
declare
  fehler text[] := '{}'; r record; v_kurz text := ''; v_vor jsonb; v_nach jsonb; n int := 0; n_s int; v_fa_vor jsonb := '{}'::jsonb; v_t text; v_kinder bigint[];
  v_rg_vor jsonb := '{}'::jsonb; v_rg int; v_fv jsonb; v_bk_vor jsonb := '{}'::jsonb; v_alle bigint[];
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
              and (t.tgtype & 16) <> 0 and p.oid <> to_regprocedure('schule.karte_wdh_ereignis()')
              and (t.tgattr::text = '' or exists (select 1 from unnest(t.tgattr::int2[]) a join pg_attribute pa on pa.attrelid = t.tgrelid and pa.attnum = a
                                                    where pa.attname in ('wdh_stufe', 'wdh_lerntage', 'faellig_am', 'wdh_erlass', 'wdh_sprung', 'wdh_ab')))) then
    fehler := fehler || text 'Trigger auf schule.karte_stand reagiert auf die geänderten Spalten'; end if;
  if to_regclass('schule.wdh_runde_etappe') is null or to_regclass('schule.sterne') is null then fehler := fehler || text 'Tabellen fehlen (wdh_runde_etappe, sterne)'; end if;
  if cardinality(fehler) > 0 then raise exception 'WDH-R1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Sicherung (einmalig angelegt)
  if to_regclass('schule.wdh_rueckwirkung_sicherung') is null then
    execute $x$create table schule.wdh_rueckwirkung_sicherung (
      lauf text not null, lernender_id bigint not null, einheit_id bigint not null, lernziel text not null, teil text not null, art text,
      vorher jsonb not null, nachher jsonb not null, sterne_bezug text, sterne_menge integer not null default 0,
      am timestamptz not null default now(), zurueck_am timestamptz, zurueck_sterne integer,
      primary key (lauf, lernender_id, einheit_id, lernziel))$x$;
    execute 'alter table schule.wdh_rueckwirkung_sicherung enable row level security';
    execute 'revoke all on table schule.wdh_rueckwirkung_sicherung from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.wdh_rueckwirkung_sicherung from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.wdh_rueckwirkung_sicherung from authenticated'; end if;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute 'revoke all on table schule.wdh_rueckwirkung_sicherung from council_mcp'; end if;
    execute $x$comment on table schule.wdh_rueckwirkung_sicherung is 'WDH-R1: Stand je Etappe vor/nach der Rückwirkung des Erlasses (Rücknahme: tools/tests/aus/wdh_r1_ruecknahme.sql)'$x$;
  end if;
  -- Schreib-Rennen (Gegenprüfung 1452): ERST sperren, DANACH lesen. Bis hierher wurde keine Zeile von karte_stand gelesen. Jetzt: Rundensperre je aktivem Kind (aufsteigend),
  -- dann ALLE Karten dieser Kinder mit FOR UPDATE in fester Reihenfolge (Kind, einheit_id, lernziel – wie wdh_staffel_strecken). karte_buchen/misch_buchen sperren ihre Karte
  -- ebenfalls mit FOR UPDATE und schreiben erst danach: eine Buchung, die vor unserer Sperre fertig ist, ist (READ COMMITTED, neue Momentaufnahme je Anweisung) in allem Folgenden
  -- sichtbar; eine, die später kommt, wartet auf unsere Transaktion. Es kann also KEIN Versuch mehr zwischen Auswahl und Schreiben liegen. Zeitüberschreitung (3 s) = sauberer
  -- Abbruch, alles in einer Transaktion, nichts geändert. Neu angelegte Karten kann die Zeilensperre nicht erfassen; sie können aber nie Kandidat sein (Vermerk vor_wd6 wird
  -- nirgends neu geschrieben, Teil B nur bei bestehendem gesetzt_am).
  if current_setting('transaction_isolation') <> 'read committed' then
    raise exception 'WDH-R1 ABBRUCH – nichts geändert: Transaktion nicht READ COMMITTED'; end if;
  v_alle := array(select l.id from schule.lernender l where l.aktiv and not l.ist_test order by l.id);
  begin
    foreach n in array coalesce(v_alle, '{}') loop perform schule.wdh_runde_sperre(n); end loop;
    perform 1 from schule.karte_stand k where k.lernender_id = any(v_alle) order by k.lernender_id, k.einheit_id, k.lernziel for update;
  exception when lock_not_available then
    raise exception 'WDH-R1 ABBRUCH – nichts geändert: Sperrkonflikt (Karten oder Runde eines Kindes gerade in Benutzung) – später erneut';
  end;
  -- erst jetzt (unter Sperre): betroffene Kinder bestimmen, dann „übt gerade?“ / Test läuft
  v_kinder := array(select distinct c.lernender_id from (select k.lernender_id, k.einheit_id, k.lernziel, t.teil, t.art, k.wdh_stufe alt_stufe, k.wdh_sprung alt_sprung, k.wdh_ab,
         least(t.soll, greatest(schule.wd_regel('wdh_spruenge_max', 2) - coalesce(k.wdh_sprung, 0), 0), 4 - k.wdh_stufe) n
    from schule.karte_stand k join schule.lernender l on l.id = k.lernender_id
    cross join lateral (select case when k.gesetzt_am is not null and k.lernender_id = 2 and (k.wdh_erlass is null or k.wdh_erlass = '{"vor_wd6": true}'::jsonb) then 'B'
                                    when k.wdh_erlass = '{"vor_wd6": true}'::jsonb and k.landung_art in ('direkt', 'sauber') and k.wdh_stufe >= 1 and k.gesetzt_am is null and k.wdh_gesetzt_am is null and not coalesce((k.landung->>'wieder_gelandet')::boolean, false) and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am
                                          then 'A' end teil,
                               case when k.gesetzt_am is not null then 'gesetzt' else k.landung_art end art,
                               case when k.gesetzt_am is not null then 2 when k.landung_art = 'direkt' then schule.wd_regel('wdh_erlass_direkt', 2)
                                    else schule.wd_regel('wdh_erlass_sauber', 1) end soll) t
   where l.aktiv and not l.ist_test and k.sitzt and t.teil is not null) c order by 1);
  if exists (select 1 from schule.versuch v where v.lernender_id = any(v_kinder) and v.am > now() - interval '15 minutes')
     or exists (select 1 from schule.testsitzung t where t.lernender_id = any(v_kinder) and t.status = 'laeuft') then
    raise exception 'WDH-R1 ABBRUCH – nichts geändert: ein Kind übt gerade oder ein Test läuft – später erneut'; end if;
  foreach n in array coalesce(v_kinder, '{}') loop
    v_fa_vor := v_fa_vor || jsonb_build_object(n::text, (select count(*) from schule.karte_stand k where k.lernender_id = n and schule.karte_faellig(k)));
    v_rg := null;   -- Rundengröße nach der Regel (wie wdh_runde_holen: wdh_runde_groesse aus der Zahl der fälligen), nur wenn die Funktion da ist
    if to_regprocedure('schule.wdh_runde_groesse(bigint, integer)') is not null then
      execute 'select schule.wdh_runde_groesse($1, $2)' into v_rg using n, (v_fa_vor->>(n::text))::int; end if;
    v_rg_vor := v_rg_vor || jsonb_build_object(n::text, v_rg);
    v_bk_vor := v_bk_vor || jsonb_build_object(n::text, (select count(*) filter (where w between 1 and 5) || '/' || count(*) filter (where w between 6 and 10) || '/' || count(*) filter (where w between 11 and 20)
                || '/' || count(*) filter (where w > 20) from (select schule.karte_wdh_in(k) w from schule.karte_stand k where k.lernender_id = n and k.sitzt) q));
  end loop;
  -- fällige Etappen vorher (je Karte), für die Selbstprüfung „nie früher fällig“
  v_fv := (select coalesce(jsonb_object_agg(k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel, true), '{}') from schule.karte_stand k
            where k.lernender_id = any(v_kinder) and schule.karte_faellig(k));
  v_vor := (select jsonb_object_agg(k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel, to_jsonb(k) - array['wdh_stufe', 'wdh_lerntage', 'faellig_am', 'wdh_erlass', 'wdh_sprung', 'wdh_ab']) from schule.karte_stand k);
  -- nur Probe: Zahlen beider Varianten je Kind (vor dem Ändern)
  v_t := (select string_agg(format('K%s gr %s | st %s', x, (select format('A%s/%s B%s/%s', count(*) filter (where c.teil = 'A'), coalesce(sum(c.n) filter (where c.teil = 'A'), 0),
                         count(*) filter (where c.teil = 'B'), coalesce(sum(c.n) filter (where c.teil = 'B'), 0))
             from (select k.lernender_id, k.einheit_id, k.lernziel, t.teil, t.art, k.wdh_stufe alt_stufe, k.wdh_sprung alt_sprung, k.wdh_ab,
         least(t.soll, greatest(schule.wd_regel('wdh_spruenge_max', 2) - coalesce(k.wdh_sprung, 0), 0), 4 - k.wdh_stufe) n
    from schule.karte_stand k join schule.lernender l on l.id = k.lernender_id
    cross join lateral (select case when k.gesetzt_am is not null and k.lernender_id = 2 and (k.wdh_erlass is null or k.wdh_erlass = '{"vor_wd6": true}'::jsonb) then 'B'
                                    when k.wdh_erlass = '{"vor_wd6": true}'::jsonb and k.landung_art in ('direkt', 'sauber') and k.wdh_stufe >= 1 and k.gesetzt_am is null and k.wdh_gesetzt_am is null and not coalesce((k.landung->>'wieder_gelandet')::boolean, false) and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am
                                          then 'A' end teil,
                               case when k.gesetzt_am is not null then 'gesetzt' else k.landung_art end art,
                               case when k.gesetzt_am is not null then 2 when k.landung_art = 'direkt' then schule.wd_regel('wdh_erlass_direkt', 2)
                                    else schule.wd_regel('wdh_erlass_sauber', 1) end soll) t
   where l.aktiv and not l.ist_test and k.sitzt and t.teil is not null) c where c.lernender_id = x and c.n > 0), (select format('A%s/%s B%s/%s', count(*) filter (where c.teil = 'A'), coalesce(sum(c.n) filter (where c.teil = 'A'), 0),
                         count(*) filter (where c.teil = 'B'), coalesce(sum(c.n) filter (where c.teil = 'B'), 0))
             from (select k.lernender_id, k.einheit_id, k.lernziel, t.teil, t.art, k.wdh_stufe alt_stufe, k.wdh_sprung alt_sprung, k.wdh_ab,
         least(t.soll, greatest(schule.wd_regel('wdh_spruenge_max', 2) - coalesce(k.wdh_sprung, 0), 0), 4 - k.wdh_stufe) n
    from schule.karte_stand k join schule.lernender l on l.id = k.lernender_id
    cross join lateral (select case when k.gesetzt_am is not null and k.lernender_id = 2 and (k.wdh_erlass is null or k.wdh_erlass = '{"vor_wd6": true}'::jsonb) then 'B'
                                    when k.wdh_erlass = '{"vor_wd6": true}'::jsonb and k.landung_art in ('direkt', 'sauber') and k.wdh_stufe >= 1 and k.gesetzt_am is null and k.wdh_gesetzt_am is null and not coalesce((k.landung->>'wieder_gelandet')::boolean, false) and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am
                                         and exists (select 1 from (select v.richtig, coalesce(v.anlauf, 1) anlauf, coalesce(v.hilfe, 0) hilfe from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
                    where v.lernender_id = k.lernender_id and a.einheit_id = k.einheit_id and a.variante_gruppe = k.lernziel and v.testsitzung_id is null
                      and schule.lern_datum(k.lernender_id, v.am) > schule.lern_datum(k.lernender_id, k.sitzt_am)
                    order by v.am, v.id limit 1) e where e.richtig and e.anlauf = 1 and e.hilfe = 0) then 'A' end teil,
                               case when k.gesetzt_am is not null then 'gesetzt' else k.landung_art end art,
                               case when k.gesetzt_am is not null then 2 when k.landung_art = 'direkt' then schule.wd_regel('wdh_erlass_direkt', 2)
                                    else schule.wd_regel('wdh_erlass_sauber', 1) end soll) t
   where l.aktiv and not l.ist_test and k.sitzt and t.teil is not null) c where c.lernender_id = x and c.n > 0)), '; ' order by x)
            from unnest(v_kinder) x);
  -- ändern (je Etappe; übersprungen: ohne wdh_ab, in offener Runde von heute, n = 0)
  n := 0; n_s := 0;
  for r in select c.*, (c.wdh_ab is null) ohne_ab,
                  exists (select 1 from schule.wdh_runde_etappe re join schule.wdh_runde w on w.lernender_id = re.lernender_id and w.tag = re.tag
                          where re.lernender_id = c.lernender_id and re.einheit_id = c.einheit_id and re.lernziel = c.lernziel
                            and re.tag = schule.heute_tag(c.lernender_id) and re.bearbeitet_am is null and w.fertig_am is null) in_runde
             from (select k.lernender_id, k.einheit_id, k.lernziel, t.teil, t.art, k.wdh_stufe alt_stufe, k.wdh_sprung alt_sprung, k.wdh_ab,
         least(t.soll, greatest(schule.wd_regel('wdh_spruenge_max', 2) - coalesce(k.wdh_sprung, 0), 0), 4 - k.wdh_stufe) n
    from schule.karte_stand k join schule.lernender l on l.id = k.lernender_id
    cross join lateral (select case when k.gesetzt_am is not null and k.lernender_id = 2 and (k.wdh_erlass is null or k.wdh_erlass = '{"vor_wd6": true}'::jsonb) then 'B'
                                    when k.wdh_erlass = '{"vor_wd6": true}'::jsonb and k.landung_art in ('direkt', 'sauber') and k.wdh_stufe >= 1 and k.gesetzt_am is null and k.wdh_gesetzt_am is null and not coalesce((k.landung->>'wieder_gelandet')::boolean, false) and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am
                                          then 'A' end teil,
                               case when k.gesetzt_am is not null then 'gesetzt' else k.landung_art end art,
                               case when k.gesetzt_am is not null then 2 when k.landung_art = 'direkt' then schule.wd_regel('wdh_erlass_direkt', 2)
                                    else schule.wd_regel('wdh_erlass_sauber', 1) end soll) t
   where l.aktiv and not l.ist_test and k.sitzt and t.teil is not null) c order by c.lernender_id, c.einheit_id, c.lernziel loop
    if r.n <= 0 or r.ohne_ab or r.in_runde then
      v_kurz := v_kurz || case when r.ohne_ab then ' ohne_wdh_ab:' when r.in_runde then ' in_runde:' else ' obergrenze:' end || r.lernender_id || '/' || r.einheit_id || '/' || r.lernziel;
      continue;
    end if;
    declare k schule.karte_stand; v_st int := 0; v_bez text; v_neu smallint := r.alt_stufe + r.n;
      -- Fälligkeit (Projektleiter 5.12. nach der Probe): nie früher fällig als bisher. Basis bleibt der bisherige Fälligkeitspunkt; er rückt um die Differenz
      -- der Standardabstände nach hinten (gestaffelte/gestreckte Abstände bleiben erhalten). War die Etappe schon fällig, wartet sie ab jetzt genau die Differenz.
      v_diff smallint := (array[1, 3, 7, 14, 30])[r.alt_stufe + r.n + 1] - (array[1, 3, 7, 14, 30])[r.alt_stufe + 1]; v_war_faellig boolean;
    begin
      select * into k from schule.karte_stand x where x.lernender_id = r.lernender_id and x.einheit_id = r.einheit_id and x.lernziel = r.lernziel for update;
      if r.teil = 'A' and schule.wd_regel('wdh_erlass_sterne', 1) = 1 then
        v_bez := 'wdh_r1:' || r.einheit_id || ':' || r.lernziel || ':' || extract(epoch from k.sitzt_am)::bigint;
        insert into schule.sterne (lernender_id, menge, grund, bezug) values (r.lernender_id, schule.wd_regel('sterne_wdh_richtig', 10) * r.n, 'wdh', v_bez)
        on conflict do nothing returning menge into v_st;
      end if;
      v_war_faellig := coalesce(schule.karte_faellig(k), false);
      update schule.karte_stand set wdh_stufe = v_neu,
             -- schon fällig: ab jetzt die Differenz (wdh_ab = jetzt; Lerntage-Weg zählt ab morgen, Altweg über faellig_am); sonst bisherigen Punkt verschieben
             wdh_ab = case when v_war_faellig then now() else k.wdh_ab end,
             wdh_lerntage = case when k.wdh_lerntage is null then null when v_war_faellig then v_diff else k.wdh_lerntage + v_diff end,
             faellig_am = case when v_war_faellig then now() + v_diff * interval '1 day'
                               else coalesce(k.faellig_am, k.wdh_ab + coalesce(k.wdh_lerntage, 0) * interval '1 day') + v_diff * interval '1 day' end,
             wdh_sprung = coalesce(k.wdh_sprung, 0) + r.n,
             wdh_erlass = jsonb_build_object('erlassen', r.n, 'bestanden', true, 'art', r.art, 'weg', 'rueckwirkung', 'am', now(), 'sterne', coalesce(v_st, 0),
                                             'vorher', k.wdh_erlass)
       where lernender_id = r.lernender_id and einheit_id = r.einheit_id and lernziel = r.lernziel;
      insert into schule.wdh_rueckwirkung_sicherung (lauf, lernender_id, einheit_id, lernziel, teil, art, vorher, nachher, sterne_bezug, sterne_menge)
      select 'wdh_r1', x.lernender_id, x.einheit_id, x.lernziel, r.teil, r.art,
             jsonb_build_object('wdh_stufe', k.wdh_stufe, 'wdh_lerntage', k.wdh_lerntage, 'faellig_am', k.faellig_am, 'wdh_erlass', k.wdh_erlass, 'wdh_sprung', k.wdh_sprung, 'wdh_ab', k.wdh_ab),
             jsonb_build_object('wdh_stufe', x.wdh_stufe, 'wdh_lerntage', x.wdh_lerntage, 'faellig_am', x.faellig_am, 'wdh_erlass', x.wdh_erlass, 'wdh_sprung', x.wdh_sprung, 'wdh_ab', x.wdh_ab),
             case when coalesce(v_st, 0) > 0 then v_bez end, coalesce(v_st, 0)
        from schule.karte_stand x where x.lernender_id = r.lernender_id and x.einheit_id = r.einheit_id and x.lernziel = r.lernziel;
      n := n + 1; n_s := n_s + coalesce(v_st, 0);
    end;
  end loop;
  -- Selbstprüfung: übrige Spalten aller Karten unverändert (Trigger hat nichts gebucht), Grenzen, nichts abgelegt, Testkind unverändert
  v_nach := (select jsonb_object_agg(k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel, to_jsonb(k) - array['wdh_stufe', 'wdh_lerntage', 'faellig_am', 'wdh_erlass', 'wdh_sprung', 'wdh_ab']) from schule.karte_stand k);
  if v_nach is distinct from v_vor then raise exception 'WDH-R1 ABBRUCH – nichts geändert: andere Spalten von karte_stand wurden mitgeändert'; end if;
  if exists (select 1 from schule.karte_stand k where k.wdh_stufe > 4 or k.wdh_sprung > schule.wd_regel('wdh_spruenge_max', 2) and k.wdh_erlass->>'weg' = 'rueckwirkung')
     or exists (select 1 from schule.wdh_rueckwirkung_sicherung z join schule.lernender l on l.id = z.lernender_id where l.ist_test)
     or (select count(*) from schule.wdh_rueckwirkung_sicherung z where z.lauf = 'wdh_r1' and z.am = now()) <> n then
    raise exception 'WDH-R1 ABBRUCH – nichts geändert: Grenzen oder Sicherung nicht wie erwartet'; end if;
  -- nie früher fällig: keine Etappe ist nachher fällig, die vorher nicht fällig war; fällige Summe je Kind nachher <= vorher
  if exists (select 1 from schule.karte_stand k where k.lernender_id = any(v_kinder) and schule.karte_faellig(k)
              and not (v_fv ? (k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel))) then
    raise exception 'WDH-R1 ABBRUCH – nichts geändert: eine Etappe wäre durch das Paket früher fällig geworden'; end if;
  if exists (select 1 from unnest(v_kinder) x where (select count(*) from schule.karte_stand k where k.lernender_id = x and schule.karte_faellig(k)) > (v_fa_vor->>(x::text))::int) then
    raise exception 'WDH-R1 ABBRUCH – nichts geändert: mehr fällige Etappen als vorher'; end if;
  v_kurz := format('%s Etappen, %s Sterne%s; je Kind: %s', n, n_s, case when n = 0 then ' (schon gelaufen oder nichts zu tun)' else '' end,
    coalesce((select string_agg(q.t, '; ' order by q.l) from (
      select z.lernender_id l, format('K%s A%s/%s B%s/%s St%s %s fäl%s>%s rd%s>%s in(1-5/6-10/11-20/>20) %s>%s', z.lernender_id, count(*) filter (where z.teil = 'A'),
               coalesce(sum((z.nachher->>'wdh_stufe')::int - (z.vorher->>'wdh_stufe')::int) filter (where z.teil = 'A'), 0),
               count(*) filter (where z.teil = 'B'), coalesce(sum((z.nachher->>'wdh_stufe')::int - (z.vorher->>'wdh_stufe')::int) filter (where z.teil = 'B'), 0),
               sum(z.sterne_menge),
               (select string_agg(q2.v || '>' || q2.b || ':' || q2.c, ',' order by q2.v, q2.b) from (select (y.vorher->>'wdh_stufe') v, (y.nachher->>'wdh_stufe') b, count(*) c
                  from schule.wdh_rueckwirkung_sicherung y where y.lauf = 'wdh_r1' and y.am = now() and y.lernender_id = z.lernender_id group by 1, 2) q2),
               v_fa_vor->>(z.lernender_id::text),
               (select count(*) from schule.karte_stand k where k.lernender_id = z.lernender_id and schule.karte_faellig(k)),
               coalesce(v_rg_vor->>(z.lernender_id::text), '-'),
               coalesce(case when to_regprocedure('schule.wdh_runde_groesse(bigint, integer)') is not null then
                 (xpath('/row/g/text()', query_to_xml(format('select schule.wdh_runde_groesse(%s, %s) g', z.lernender_id,
                   (select count(*) from schule.karte_stand k where k.lernender_id = z.lernender_id and schule.karte_faellig(k))), false, true, '')))[1]::text end, '-'),
               v_bk_vor->>(z.lernender_id::text), (select count(*) filter (where w between 1 and 5) || '/' || count(*) filter (where w between 6 and 10) || '/' || count(*) filter (where w between 11 and 20)
                || '/' || count(*) filter (where w > 20) from (select schule.karte_wdh_in(k) w from schule.karte_stand k where k.lernender_id = z.lernender_id and k.sitzt) q)) t
        from schule.wdh_rueckwirkung_sicherung z where z.lauf = 'wdh_r1' and z.am = now() group by z.lernender_id) q), '–')) || v_kurz;
  raise exception '%', left(format('WDH-R1 PROBELAUF bestanden – %s – Varianten (Etappen/erlassen): %s – ALLES zurückgerollt', v_kurz, v_t), 1200);
end $wr1$;
