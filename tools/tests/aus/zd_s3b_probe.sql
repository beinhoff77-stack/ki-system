-- ZD-S3b – Grundtempo aus dem offenen Bestand beim Setzen des Ziels (Probelauf – rollt am Ende ALLES zurück).
-- Startwerte (Konstanten c_startwert_ziel_1/_2) = offener Bestand beim Setzen (ziel.am), BELEGT durch die Gegenprüfung 1365 (Werkstatt-Urteil):
--   Ziel 1 / Kind-ID 1: 147 (Einheit 41 damals 1 von 7 gelandet, Einheit 44 14 von 14) -> 147 ÷ 63,57 = 2,312360
--   Ziel 2 / Kind-ID 2: 171 (Einheit 93 damals 3 von 8 gelandet, erster erfolgreicher Flugtest nach dem Setzen) -> 171 ÷ 63,57 = 2,689888
--   gesetzt am 2026-12-01 13:54 UTC (02.12. 00:24 Ortszeit), vor jedem Lernen; 63,57 = 89 Tage ohne Pause × 5/7.
-- Die Nachrechnung aus dem heutigen Katalog ist NUR Plausibilität (kein Abbruchgrund): Seit dem Setzen kamen Etappen hinzu (LUECKEN58:
--   44/zahlenfolge, 67/verhaeltnis, 304/graph, 304/faktor, 93/herleiten); einen Anlagezeitpunkt je Etappe gibt es im Schema nicht. Gemeldet werden heute nachgerechnet (mit Differenz)
--   und „Katalog beim Setzen“ (heute ohne diese Etappen).
-- Harte Bindungen (nach der Sperre geprüft): genau zwei Ziele, Ziel-/Kind-IDs 1/1 und 2/2, Fingerabdruck der Bedingungen, ziel.am (Minute, UTC),
--   Start 2026-12-02, Zieldatum 2027-02-28, 5 Lerntage je Woche, grund_tag 2026-12-02, grund_lerntage 63,57, 89 Tage ohne Pause (keine aktive Pause),
--   Basis bisher 142/166 (alt -> ändern) oder schon Startwert (neu -> nichts); sonst Abbruch.
-- Sperren: zuerst schule.lernender 1, dann 2 (for update) – wie der reguläre Ziel-Schreibweg (api.schule_ziel_setzen, ziel_pflegen); erst danach lesen.
--   Läuft gleichzeitig ein Setzen, wartet das Paket höchstens 3 s (lock_timeout, dann Abbruch) und liest danach den neuen Stand.
-- Cache (schule.ziel_cache) NULL-sicher geprüft (Ziel-ID, offen_am_start, Tempo, Lerntage); fehlt er oder widerspricht er: gezielt pflegen, erneut prüfen.
-- Erzeugt von tools/tests/zd_s3b_einspielen.py – nicht von Hand ändern. Test: tools/tests/zd_s3b_test.py. Lese-Abfrage: tools/tests/aus/zd_s3b_startstand_lesen.sql.
-- Keine Funktion, keine Spalte, kein Trigger. Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
do $zd3b$
declare
  c_startwert_ziel_1 constant text := '147';   -- Ziel-ID 1 / Kind-ID 1 (Beleg 1365)
  c_startwert_ziel_2 constant text := '171';   -- Ziel-ID 2 / Kind-ID 2 (Beleg 1365)
  fehler text[] := '{}'; r record; n_alt int := 0; n_neu int := 0; n_upd int; v_kurz text := ''; v_plaus text := ''; v_vorher jsonb := '{}'::jsonb; v_a jsonb;
  n int := 0; v_soll int; v_start int[]; v_ok boolean; v_gepflegt text := '';
begin
  if c_startwert_ziel_1 !~ '^[0-9]{1,4}$' or c_startwert_ziel_2 !~ '^[0-9]{1,4}$' then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: Startwerte nicht eingetragen (c_startwert_ziel_1 = %, c_startwert_ziel_2 = %).',
      c_startwert_ziel_1, c_startwert_ziel_2; end if;
  v_start := array[c_startwert_ziel_1::int, c_startwert_ziel_2::int];
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if current_setting('transaction_isolation') <> 'read committed' then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: nur unter read committed (jede Prüfung liest nach der Sperre den neuesten Stand)'; end if;
  if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name = 'grund_offen') then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: ZD-S3 fehlt (schule.ziel.grund_offen)'; end if;
  -- 1. Sperren wie der reguläre Ziel-Schreibweg, feste Reihenfolge – VOR jeder Prüfung
  perform 1 from schule.lernender where id = 1 for update;
  if not found then raise exception 'ZD-S3b ABBRUCH – nichts geändert: Kind-ID 1 fehlt'; end if;
  perform 1 from schule.lernender where id = 2 for update;
  if not found then raise exception 'ZD-S3b ABBRUCH – nichts geändert: Kind-ID 2 fehlt'; end if;
  -- 2. Bindung und Weiche (nach der Sperre)
  if (select count(*) from schule.ziel z where z.status <> 'abgeloest') <> 2 then
    fehler := fehler || format('erwartet genau die %s belegten Ziele, gefunden %s', 2, (select count(*) from schule.ziel z where z.status <> 'abgeloest')); end if;
  for r in select z.*, w.kind, w.bed, w.jetzt, w.am_min
             from schule.ziel z left join (values (1, 1, '3c39dc9161dc5029369b8719b670236e', 142, '2026-12-01 13:54'), (2, 2, 'a7974eec0bade6b60d996927148fd1e5', 166, '2026-12-01 13:54')) w(ziel, kind, bed, jetzt, am_min) on w.ziel = z.id
            where z.status <> 'abgeloest' order by z.id loop
    if r.kind is null or r.kind <> r.lernender_id or r.status <> 'aktiv' or r.start_tag <> date '2026-12-02' or r.zieldatum <> date '2027-02-28'
       or r.lerntage_woche <> 5 or md5(r.bedingungen::text) <> r.bed or r.grund_tag is distinct from date '2026-12-02'
       or r.grund_lerntage is distinct from round(89 * (5::numeric / 7), 2) or to_char(r.am at time zone 'UTC', 'YYYY-MM-DD HH24:MI') <> r.am_min then
      fehler := fehler || format('Ziel %s (Kind-ID %s) ist nicht eines der belegten Ziele 1/1, 2/2 oder weicht ab (gesetzt %s UTC, Zieldatum %s)', r.id, r.lernender_id,
                                 to_char(r.am at time zone 'UTC', 'YYYY-MM-DD HH24:MI'), r.zieldatum); continue; end if;
    if exists (select 1 from schule.pause p where p.lernender_id = r.lernender_id and p.geloescht_am is null)
       or schule.ziel_freie_tage(r.start_tag, r.zieldatum, '{}'::datemultirange) <> 89 then
      fehler := fehler || format('Ziel %s: aktive Pause oder nicht 89 Tage ohne Pause', r.id); continue; end if;
    v_soll := v_start[r.id];
    if r.grund_offen = v_soll and r.grund_tempo = v_soll::numeric * 7 / (89 * 5) then n_neu := n_neu + 1;                       -- schon neu
    elsif r.grund_offen = r.jetzt and r.grund_tempo = r.jetzt::numeric * 7 / (89 * 5) then n_alt := n_alt + 1;                  -- alt (Abendwert)
    else fehler := fehler || format('Ziel %s: Grundtempo-Basis %s (Tempo %s) weder alt (%s) noch neu (%s)', r.id, r.grund_offen, round(r.grund_tempo, 6), r.jetzt, v_soll); end if;
    v_vorher := v_vorher || jsonb_build_object(r.lernender_id::text, (select jsonb_build_object('prognose', a->>'prognose_datum', 'lage', a->>'lage') from (select schule.ziel_abruf(r.lernender_id) a) q));
    n := n + 1;
  end loop;
  if n <> 2 and cardinality(fehler) = 0 then fehler := fehler || format('erwartet die %s belegten Ziele, gefunden %s', 2, n); end if;
  if cardinality(fehler) > 0 then raise exception 'ZD-S3b ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- 3. Plausibilität (KEIN Abbruchgrund): Nachrechnung heute und mit dem Katalog beim Setzen
  for r in with zz as (select z.*, z.am start_ts from schule.ziel z where z.status <> 'abgeloest'),
  f0 as (select distinct on (zz.id, f.schulart, f.klasse, f.thema_id) zz.id ziel_id, zz.lernender_id l, zz.start_ts, f.schulart, f.klasse, f.thema_id,
                f.etappen, f.gelandet, f.fertig, f.stufe, schule.thema_einheit(f.thema_id) e
           from zz cross join lateral schule.schuljahr_fluege_alle(zz.lernender_id, false) f where f.mit_einheit and f.pflicht),
  f1 as (select f0.*, lz.lz_alle,
                -- eigene Landungen (auch „kann schon“-Setzungen) seit dem Setzen des Ziels, nur Etappen, die heute sitzen
                (select coalesce(array_agg(ks.lernziel order by ks.lernziel), '{}') from schule.karte_stand ks
                  where ks.lernender_id = f0.l and ks.einheit_id = f0.e and ks.sitzt and ks.lernziel = any(lz.lz_alle)
                    and coalesce(ks.sitzt_am, ks.gesetzt_am) >= f0.start_ts) seit,
                (select count(*)::int from schule.karte_stand ks where ks.lernender_id = f0.l and ks.einheit_id = f0.e and ks.sitzt and ks.lernziel = any(lz.lz_alle)
                    and coalesce(ks.sitzt_am, ks.gesetzt_am) < f0.start_ts) sitz_vor,
                -- Flug seit dem Setzen durch einen Flugtest erstmals gutgeschrieben (testsitzung.flug_geschafft, Zeitpunkt = letzte Antwort der Sitzung)
                exists (select 1 from schule.testsitzung t where t.lernender_id = f0.l and t.einheit_id = f0.e and t.flug_geschafft
                          and (select max(v.am) from schule.versuch v where v.testsitzung_id = t.id) >= f0.start_ts) gutschrift_seit,
                -- Etappen dieses Flugs, die erst nach ziel.am in den Katalog kamen (ausdrücklich benannte Liste)
                (select count(*)::int from unnest(lz.lz_alle) q where (f0.e || '/' || q) = any(array['44/zahlenfolge', '67/verhaeltnis', '304/graph', '304/faktor', '93/herleiten']::text[])) neu_n,
                -- für den Katalog beim Setzen: Stand der ALTEN Etappen (ohne die neuen) – sitzend, sicher – und die übrigen Stufen-Bedingungen von
                -- schule.thema_stufe (kein laufender Test, kein Lernziel-Fehler, keine Rückreise, Blocktest abgeschlossen)
                (select count(*)::int from schule.karte_stand ks where ks.lernender_id = f0.l and ks.einheit_id = f0.e and ks.sitzt and ks.lernziel = any(lz.lz_alle)
                    and not ((f0.e || '/' || ks.lernziel) = any(array['44/zahlenfolge', '67/verhaeltnis', '304/graph', '304/faktor', '93/herleiten']::text[]))) alt_sitz,
                (select count(*)::int from schule.karte_stand ks where ks.lernender_id = f0.l and ks.einheit_id = f0.e and schule.karte_sicher(ks) and ks.lernziel = any(lz.lz_alle)
                    and not ((f0.e || '/' || ks.lernziel) = any(array['44/zahlenfolge', '67/verhaeltnis', '304/graph', '304/faktor', '93/herleiten']::text[]))) alt_sicher,
                not exists (select 1 from schule.testsitzung t where t.lernender_id = f0.l and t.einheit_id = f0.e and t.status = 'laeuft')
                  and not exists (select 1 from schule.lernziel_stand lzs where lzs.lernender_id = f0.l and lzs.einheit_id = f0.e and lzs.status = 'fehler')
                  and not exists (select 1 from schule.route ro join schule.block_thema bt on bt.block_id = ro.block_id and bt.thema_id = f0.thema_id
                                   where ro.lernender_id = f0.l and ro.art = 'rueckreise' and ro.status not in ('fertig', 'entfernt')) stufe_frei,
                exists (select 1 from schule.testsitzung t where t.lernender_id = f0.l and t.einheit_id = f0.e and t.art = 'blocktest' and t.status = 'abgeschlossen') blocktest
           from f0 cross join lateral (select array(select q->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q
                                                     where e.id = f0.e) lz_alle) lz),
  fx as (select f1.*,
                -- am Setzen: seither gutgeschrieben -> damals nur die damals sitzenden Etappen; vorher gutgeschrieben -> alle Etappen (Landungen zählen nicht);
                -- sonst gelandet jetzt − seither gelandete
                case when f1.fertig and f1.gutschrift_seit then least(f1.etappen, f1.sitz_vor)
                     when f1.stufe = 'wiederholung' then f1.etappen
                     else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_start,
                -- nur zum Vergleich: alte Lesart (Gutschrift als schon vorher vorhanden angenommen)
                case when f1.stufe = 'wiederholung' then f1.etappen else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_b,
                -- Flug war vor den neuen Etappen fertig (alle alten Etappen sitzen; komplett = alle sicher, sonst wiederholung mit abgeschlossenem Blocktest)
                -- und ist es heute nur wegen der neuen, noch nicht gelandeten Etappe nicht mehr (Stufe „dran“): damals galt die Fertig-Regel
                f1.neu_n > 0 and not f1.fertig and f1.etappen - f1.neu_n > 0 and f1.alt_sitz = f1.etappen - f1.neu_n and f1.stufe_frei
                  and (f1.alt_sicher = f1.etappen - f1.neu_n or f1.blocktest) damals_fertig
           from f1),
  fk as (select fx.*, fx.etappen - fx.neu_n e_damals,
                case when not fx.damals_fertig then least(fx.g_start, fx.etappen - fx.neu_n)
                     when fx.gutschrift_seit then least(fx.etappen - fx.neu_n, fx.sitz_vor)                                   -- seither gutgeschrieben
                     when fx.alt_sicher = fx.etappen - fx.neu_n                                                               -- komplett: gelandet − seither
                       then greatest(fx.etappen - fx.neu_n - cardinality(array(select x from unnest(fx.seit) x where not ((fx.e || '/' || x) = any(array['44/zahlenfolge', '67/verhaeltnis', '304/graph', '304/faktor', '93/herleiten']::text[])))), 0)
                     else fx.etappen - fx.neu_n end g_damals                                                                   -- wiederholung: alle
           from fx),
  xj as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.gelandet g from fx),
  xa as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_start g from fx),
  xb as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_b g from fx),
  -- Katalog beim Setzen: ohne die nach ziel.am hinzugekommenen Etappen (sie waren damals weder offen noch gelandet)
  xk as (select fk.ziel_id, fk.schulart, fk.klasse, fk.thema_id, fk.e_damals etappen, fk.g_damals g from fk),
  -- alle seit dem Setzen gelandeten Etappen des Kindes mit „zählt / warum“
  ls as (select zz.id ziel_id, ks.einheit_id, ks.lernziel, coalesce(ks.sitzt_am, ks.gesetzt_am) am, ks.gesetzt_am is not null and ks.sitzt_am is null gesetzt,
                (select bool_or(true) from fx where fx.ziel_id = zz.id and fx.e = ks.einheit_id) im_ziel,
                (select bool_or(fx.gutschrift_seit) from fx where fx.ziel_id = zz.id and fx.e = ks.einheit_id) gutschrift_seit,
                (select bool_or((fk.stufe = 'wiederholung' or (fk.damals_fertig and fk.alt_sicher < fk.e_damals)) and not fk.gutschrift_seit
                                    and not ((fk.e || '/' || ks.lernziel) = any(array['44/zahlenfolge', '67/verhaeltnis', '304/graph', '304/faktor', '93/herleiten']::text[])))
                   from fk where fk.ziel_id = zz.id and fk.e = ks.einheit_id) vorher_gut
           from zz join schule.karte_stand ks on ks.lernender_id = zz.lernender_id and ks.sitzt and coalesce(ks.sitzt_am, ks.gesetzt_am) >= zz.start_ts),
  rs as (select z.id ziel_id, z.lernender_id, z.am, z.start_tag, z.zieldatum, z.lerntage_woche, z.grund_offen, z.grund_tempo, z.grund_lerntage, md5(z.bedingungen::text) bed_md5,
               (with b as (select t.o::int nr, t.e->>'schulart' sa, (t.e->>'klasse')::int kl, (t.e->>'prozent')::int soll
                  from jsonb_array_elements(z.bedingungen) with ordinality t(e, o)),
      x as (select * from xj where xj.ziel_id = z.id),
      bt as (select b.nr, x.thema_id from b join x on x.schulart = b.sa and x.klasse = b.kl),
      th as (select distinct on (x.thema_id) x.thema_id, greatest(0, x.etappen - x.g) offen from x order by x.thema_id),
      bs as (select b.nr, b.sa, b.kl, b.soll, coalesce(sum(x.etappen), 0)::int e, coalesce(sum(x.g), 0)::int g
               from b left join x on x.schulart = b.sa and x.klasse = b.kl group by b.nr, b.sa, b.kl, b.soll),
      bd as (select bs.*, greatest(0, (bs.soll * bs.e + 99) / 100 - bs.g) fehlt from bs),
      u as (select distinct bt.thema_id from bt join bd on bd.nr = bt.nr where bd.soll = 100 and bd.fehlt > 0),
      tl as (select bd.nr, greatest(0, bd.fehlt - coalesce((select sum(th.offen) from th where th.thema_id in (select bt.thema_id from bt where bt.nr = bd.nr)
                                                                                     and th.thema_id in (select u.thema_id from u)), 0))::int r
               from bd where bd.soll < 100 and bd.fehlt > 0)
     select (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select u.thema_id from u))
            + least((select coalesce(sum(tl.r), 0)::int from tl),
                    (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select bt.thema_id from bt join tl on tl.nr = bt.nr)
                                                                     and th.thema_id not in (select u.thema_id from u)))) offen_jetzt, (with b as (select t.o::int nr, t.e->>'schulart' sa, (t.e->>'klasse')::int kl, (t.e->>'prozent')::int soll
                  from jsonb_array_elements(z.bedingungen) with ordinality t(e, o)),
      x as (select * from xa where xa.ziel_id = z.id),
      bt as (select b.nr, x.thema_id from b join x on x.schulart = b.sa and x.klasse = b.kl),
      th as (select distinct on (x.thema_id) x.thema_id, greatest(0, x.etappen - x.g) offen from x order by x.thema_id),
      bs as (select b.nr, b.sa, b.kl, b.soll, coalesce(sum(x.etappen), 0)::int e, coalesce(sum(x.g), 0)::int g
               from b left join x on x.schulart = b.sa and x.klasse = b.kl group by b.nr, b.sa, b.kl, b.soll),
      bd as (select bs.*, greatest(0, (bs.soll * bs.e + 99) / 100 - bs.g) fehlt from bs),
      u as (select distinct bt.thema_id from bt join bd on bd.nr = bt.nr where bd.soll = 100 and bd.fehlt > 0),
      tl as (select bd.nr, greatest(0, bd.fehlt - coalesce((select sum(th.offen) from th where th.thema_id in (select bt.thema_id from bt where bt.nr = bd.nr)
                                                                                     and th.thema_id in (select u.thema_id from u)), 0))::int r
               from bd where bd.soll < 100 and bd.fehlt > 0)
     select (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select u.thema_id from u))
            + least((select coalesce(sum(tl.r), 0)::int from tl),
                    (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select bt.thema_id from bt join tl on tl.nr = bt.nr)
                                                                     and th.thema_id not in (select u.thema_id from u)))) offen_start, (with b as (select t.o::int nr, t.e->>'schulart' sa, (t.e->>'klasse')::int kl, (t.e->>'prozent')::int soll
                  from jsonb_array_elements(z.bedingungen) with ordinality t(e, o)),
      x as (select * from xb where xb.ziel_id = z.id),
      bt as (select b.nr, x.thema_id from b join x on x.schulart = b.sa and x.klasse = b.kl),
      th as (select distinct on (x.thema_id) x.thema_id, greatest(0, x.etappen - x.g) offen from x order by x.thema_id),
      bs as (select b.nr, b.sa, b.kl, b.soll, coalesce(sum(x.etappen), 0)::int e, coalesce(sum(x.g), 0)::int g
               from b left join x on x.schulart = b.sa and x.klasse = b.kl group by b.nr, b.sa, b.kl, b.soll),
      bd as (select bs.*, greatest(0, (bs.soll * bs.e + 99) / 100 - bs.g) fehlt from bs),
      u as (select distinct bt.thema_id from bt join bd on bd.nr = bt.nr where bd.soll = 100 and bd.fehlt > 0),
      tl as (select bd.nr, greatest(0, bd.fehlt - coalesce((select sum(th.offen) from th where th.thema_id in (select bt.thema_id from bt where bt.nr = bd.nr)
                                                                                     and th.thema_id in (select u.thema_id from u)), 0))::int r
               from bd where bd.soll < 100 and bd.fehlt > 0)
     select (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select u.thema_id from u))
            + least((select coalesce(sum(tl.r), 0)::int from tl),
                    (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select bt.thema_id from bt join tl on tl.nr = bt.nr)
                                                                     and th.thema_id not in (select u.thema_id from u)))) offen_start_alte_lesart, (with b as (select t.o::int nr, t.e->>'schulart' sa, (t.e->>'klasse')::int kl, (t.e->>'prozent')::int soll
                  from jsonb_array_elements(z.bedingungen) with ordinality t(e, o)),
      x as (select * from xk where xk.ziel_id = z.id),
      bt as (select b.nr, x.thema_id from b join x on x.schulart = b.sa and x.klasse = b.kl),
      th as (select distinct on (x.thema_id) x.thema_id, greatest(0, x.etappen - x.g) offen from x order by x.thema_id),
      bs as (select b.nr, b.sa, b.kl, b.soll, coalesce(sum(x.etappen), 0)::int e, coalesce(sum(x.g), 0)::int g
               from b left join x on x.schulart = b.sa and x.klasse = b.kl group by b.nr, b.sa, b.kl, b.soll),
      bd as (select bs.*, greatest(0, (bs.soll * bs.e + 99) / 100 - bs.g) fehlt from bs),
      u as (select distinct bt.thema_id from bt join bd on bd.nr = bt.nr where bd.soll = 100 and bd.fehlt > 0),
      tl as (select bd.nr, greatest(0, bd.fehlt - coalesce((select sum(th.offen) from th where th.thema_id in (select bt.thema_id from bt where bt.nr = bd.nr)
                                                                                     and th.thema_id in (select u.thema_id from u)), 0))::int r
               from bd where bd.soll < 100 and bd.fehlt > 0)
     select (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select u.thema_id from u))
            + least((select coalesce(sum(tl.r), 0)::int from tl),
                    (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select bt.thema_id from bt join tl on tl.nr = bt.nr)
                                                                     and th.thema_id not in (select u.thema_id from u)))) offen_start_katalog_damals,
               (select coalesce(jsonb_agg(distinct q.e || '/' || q.lz), '[]'::jsonb) from fx cross join lateral (select fx.e, u lz from unnest(fx.lz_alle) u) q
                 where fx.ziel_id = z.id and (q.e || '/' || q.lz) = any(array['44/zahlenfolge', '67/verhaeltnis', '304/graph', '304/faktor', '93/herleiten']::text[])
                   and exists (select 1 from jsonb_array_elements(z.bedingungen) bd where bd->>'schulart' = fx.schulart and (bd->>'klasse')::int = fx.klasse)) neu_nach_setzen,
               -- je benannte neue Etappe: gehört zum Ziel (Flug in einer Bedingung), in „heute“ als offen gezählt (Flug-Ebene), in „damals“ abgezogen
               (select coalesce(jsonb_agg(jsonb_build_object('etappe', n.x,
                         'gehoert_zum_ziel', exists (select 1 from fk where fk.ziel_id = z.id and (fk.e || '/' || split_part(n.x, '/', 2)) = n.x and split_part(n.x, '/', 2) = any(fk.lz_alle)
                                                       and exists (select 1 from jsonb_array_elements(z.bedingungen) bd where bd->>'schulart' = fk.schulart and (bd->>'klasse')::int = fk.klasse)),
                         'fluege', (select coalesce(jsonb_agg(distinct jsonb_build_object('schulart', fk.schulart, 'klasse', fk.klasse, 'thema_id', fk.thema_id, 'stufe', fk.stufe,
                                       'fertig', fk.fertig, 'gutschrift_seit', fk.gutschrift_seit, 'etappen', fk.etappen, 'g_heute', fk.g_start, 'etappen_damals', fk.e_damals,
                                       'g_damals', fk.g_damals, 'damals_fertig', fk.damals_fertig,
                                       'in_bedingung', exists (select 1 from jsonb_array_elements(z.bedingungen) bd where bd->>'schulart' = fk.schulart and (bd->>'klasse')::int = fk.klasse),
                                       'sitzt', exists (select 1 from schule.karte_stand ks where ks.lernender_id = z.lernender_id and ks.einheit_id = fk.e and ks.lernziel = split_part(n.x, '/', 2) and ks.sitzt),
                                       'in_heute_offen', fk.g_start < fk.etappen and not exists (select 1 from schule.karte_stand ks where ks.lernender_id = z.lernender_id and ks.einheit_id = fk.e
                                                                                                  and ks.lernziel = split_part(n.x, '/', 2) and ks.sitzt and coalesce(ks.sitzt_am, ks.gesetzt_am) < fk.start_ts),
                                       'in_damals_abgezogen', fk.neu_n > 0)), '[]'::jsonb)
                                     from fk where fk.ziel_id = z.id and (fk.e || '/' || split_part(n.x, '/', 2)) = n.x and split_part(n.x, '/', 2) = any(fk.lz_alle)))
                         order by n.x), '[]'::jsonb) from unnest(array['44/zahlenfolge', '67/verhaeltnis', '304/graph', '304/faktor', '93/herleiten']::text[]) n(x)) neu_etappen,
               -- Flüge, deren „gelandet beim Setzen“ heute und mit dem Katalog beim Setzen verschieden gerechnet wird (außer durch die neuen Etappen selbst)
               (select coalesce(jsonb_agg(distinct jsonb_build_object('einheit_id', fk.e, 'thema_id', fk.thema_id, 'stufe', fk.stufe, 'etappen', fk.etappen, 'g_heute', fk.g_start,
                         'etappen_damals', fk.e_damals, 'g_damals', fk.g_damals, 'damals_fertig', fk.damals_fertig, 'seit', to_jsonb(fk.seit))), '[]'::jsonb)
                  from fk where fk.ziel_id = z.id and fk.neu_n > 0) fluege_mit_neuen,
               (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', ls.einheit_id, 'lernziel', ls.lernziel, 'am', ls.am,
                         'zaehlt', coalesce(ls.im_ziel, false) and not coalesce(ls.vorher_gut, false),
                         'warum', case when not coalesce(ls.im_ziel, false) then 'flug_nicht_pflicht_im_ziel'
                                       when ls.vorher_gut then 'flug_schon_vorher_gutgeschrieben'
                                       when ls.gutschrift_seit then 'flug_seither_per_flugtest_gutgeschrieben'
                                       else 'zaehlt' end) order by ls.am, ls.einheit_id, ls.lernziel), '[]'::jsonb) from ls where ls.ziel_id = z.id) seit_start_gelandet,
               (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', fx.e, 'etappen', fx.etappen, 'damals_sitzend', fx.sitz_vor)), '[]'::jsonb)
                  from (select distinct on (fx.e) fx.* from fx where fx.ziel_id = z.id and fx.gutschrift_seit order by fx.e) fx) gutschrift_seit_start
          from zz z) select * from rs order by 1 loop
    v_plaus := v_plaus || format('; Z%s heute %s (%s), damals %s, neu %s', r.ziel_id, r.offen_start,
                                 case when r.offen_start >= v_start[r.ziel_id] then '+' else '' end || (r.offen_start - v_start[r.ziel_id]), r.offen_start_katalog_damals,
                                 (select coalesce(string_agg(x, ' '), '–') from jsonb_array_elements_text(r.neu_nach_setzen) x));
  end loop;
  -- 4. Ändern (nur alt), mit denselben Bindungen in der Bedingung; genau die erwartete Zahl Zeilen
  if n_alt > 0 then
    update schule.ziel z set grund_offen = v_start[z.id], grund_tempo = v_start[z.id]::numeric * 7 / (89 * 5)
     where z.status = 'aktiv' and z.zieldatum = date '2027-02-28' and z.lerntage_woche = 5 and z.start_tag = date '2026-12-02'
       and ((z.id = 1 and z.lernender_id = 1 and z.grund_offen = 142) or (z.id = 2 and z.lernender_id = 2 and z.grund_offen = 166));
    get diagnostics n_upd = row_count;
    if n_upd <> n_alt then raise exception 'ZD-S3b ABBRUCH – nichts geändert: % statt % Ziele geändert', n_upd, n_alt; end if;
    v_kurz := 'geändert (' || n_alt || ' Ziele)';
  else
    v_kurz := 'schon berichtigt, nichts geändert';
  end if;
  -- 5. Cache NULL-sicher prüfen; beim Ändern, fehlend oder widersprüchlich: gezielt pflegen und erneut prüfen
  for r in select z.id, z.lernender_id, z.grund_offen, z.grund_tempo, z.grund_lerntage from schule.ziel z where z.status <> 'abgeloest' order by z.id loop
    for i in 1..2 loop
      select c.ziel_id is not distinct from r.id
             and (c.ergebnis->'grundtempo'->>'offen_am_start')::int is not distinct from v_start[r.id]
             and (c.ergebnis->'grundtempo'->>'etappen_je_lerntag')::numeric is not distinct from round(v_start[r.id]::numeric * 7 / (89 * 5), 6)
             and (c.ergebnis->'grundtempo'->>'lerntage')::numeric is not distinct from r.grund_lerntage
             and (c.ergebnis->'grundtempo'->>'gespeichert')::boolean is not distinct from true
        into v_ok from schule.ziel z left join schule.ziel_cache c on c.lernender_id = z.lernender_id where z.id = r.id;
      exit when v_ok and not (i = 1 and n_alt > 0);
      if i = 2 then raise exception 'ZD-S3b ABBRUCH – nichts geändert: Cache von Ziel % nach dem Pflegen nicht stimmig', r.id; end if;
      perform schule.ziel_pflegen(r.lernender_id);
      if n_alt = 0 then v_gepflegt := v_gepflegt || ' ' || r.lernender_id; end if;
    end loop;
  end loop;
  if v_gepflegt <> '' then v_kurz := v_kurz || '; Cache gepflegt (Kind-ID' || v_gepflegt || ')'; end if;
  -- 6. Endkontrolle: genau zwei Ziele, Werte angekommen, Abruf aus dem Cache
  if (select count(*) from schule.ziel z where z.status <> 'abgeloest') <> 2
     or (select count(*) from schule.ziel z where z.status <> 'abgeloest' and z.id in (1, 2) and z.grund_offen = v_start[z.id]
            and z.grund_tempo = v_start[z.id]::numeric * 7 / (89 * 5)) <> 2 then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: Endkontrolle – nicht genau zwei berichtigte Ziele'; end if;
  for r in select z.id, z.lernender_id, z.grund_offen, z.grund_tempo from schule.ziel z where z.status <> 'abgeloest' order by z.id loop
    v_a := schule.ziel_abruf(r.lernender_id);
    if (v_a->>'ziel_id')::bigint is distinct from r.id or (v_a->'grundtempo'->>'offen_am_start')::int is distinct from r.grund_offen or v_a->>'lage' is not distinct from 'wird_berechnet' then
      raise exception 'ZD-S3b ABBRUCH – nichts geändert: Ziel % nicht angekommen oder nicht gepflegt', r.id; end if;
    v_kurz := v_kurz || format('; Kind-ID %s: %s = %s ÷ 63,57, Prognose %s/%s→%s/%s', r.lernender_id,
      replace(round(r.grund_tempo, 6)::text, '.', ','), r.grund_offen,
      coalesce(v_vorher->r.lernender_id::text->>'prognose', '–'), v_vorher->r.lernender_id::text->>'lage', coalesce(v_a->>'prognose_datum', '–'), v_a->>'lage');
  end loop;
  v_kurz := v_kurz || '. Nachrechnung (nur Plausibilität)' || v_plaus;
  raise exception 'ZD-S3b PROBELAUF bestanden – %  ALLES zurückgerollt (nichts eingespielt)', left(v_kurz, 525);
end $zd3b$;
