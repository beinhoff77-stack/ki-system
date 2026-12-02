-- ZD-S3b: offener Bestand je Ziel am BEGINN des Starttags nachrechnen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/zd_s3b_einspielen.py.
-- Regel für „offen“ wie schule.ziel_rechnen_aus (Pflicht-Flüge je Bedingung aus schule.schuljahr_fluege_alle, 100-%-Bedingungen alle offenen Etappen,
-- Teil-Bedingungen aufgerundete Lücke, Flug zählt einmal). „gelandet am Beginn“ je Flug:
--   - nicht gutgeschrieben: gelandet jetzt − eigene Landungen (auch „kann schon“) seit Beginn des Starttags (Zone des Kindes);
--   - Stufe „wiederholung“ (Flugtest bestanden, Flug gutgeschrieben): alle Etappen; Landungen darin zählen nicht –
--     ABER: gab es am/seit dem Starttag eine Flugtest-Antwort in diesem Flug, kann die Gutschrift erst am Starttag gekommen sein:
--     Lesart A = vor dem Start nur die damals sitzenden Etappen, Lesart B = schon vorher gutgeschrieben. eindeutig = beide Lesarten gleich.
-- Grenzen: karte_stand kennt je Etappe nur die letzte Landung (am Starttag wieder geöffnete Etappen fehlen); seit dem Starttag geänderte Inhalte
-- (neue/entfallene Etappen, LUECKEN58) und geänderte Pausen werden nicht zurückgerechnet – die Ausgabe nennt dafür die Zahl der Etappen je Flug heute.
with zz as (select z.*, coalesce(l.zeitzone, 'UTC') tz, (z.start_tag::timestamp at time zone coalesce(l.zeitzone, 'UTC')) start_ts
           from schule.ziel z join schule.lernender l on l.id = z.lernender_id where z.status <> 'abgeloest'),
  f0 as (select zz.id ziel_id, zz.lernender_id l, zz.start_ts, f.schulart, f.klasse, f.thema_id, f.etappen, f.gelandet, f.fertig, f.stufe,
                schule.thema_einheit(f.thema_id) e
           from zz cross join lateral schule.schuljahr_fluege_alle(zz.lernender_id, false) f where f.mit_einheit and f.pflicht),
  f1 as (select f0.*, lz.lz_alle,
                -- eigene Landungen (auch „kann schon“-Setzungen) seit Beginn des Starttags, nur Etappen, die heute sitzen
                (select coalesce(array_agg(ks.lernziel order by ks.lernziel), '{}') from schule.karte_stand ks
                  where ks.lernender_id = f0.l and ks.einheit_id = f0.e and ks.sitzt and ks.lernziel = any(lz.lz_alle)
                    and coalesce(ks.sitzt_am, ks.gesetzt_am) >= f0.start_ts) seit,
                (select count(*)::int from schule.karte_stand ks where ks.lernender_id = f0.l and ks.einheit_id = f0.e and ks.sitzt and ks.lernziel = any(lz.lz_alle)
                    and coalesce(ks.sitzt_am, ks.gesetzt_am) < f0.start_ts) sitz_vor,
                -- Flugtest (blocktest) mit Antwort seit Beginn des Starttags: kann den Flug pauschal gutgeschrieben haben
                exists (select 1 from schule.testsitzung t where t.lernender_id = f0.l and t.einheit_id = f0.e and t.art = 'blocktest'
                          and exists (select 1 from schule.versuch v where v.testsitzung_id = t.id and v.am >= f0.start_ts)) test_seit
           from f0 cross join lateral (select array(select q->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q
                                                     where e.id = f0.e) lz_alle) lz),
  fx as (select f1.*, f1.gelandet g_jetzt,
                case when f1.stufe = 'wiederholung' and f1.test_seit then least(f1.etappen, f1.sitz_vor)       -- A: Gutschrift erst am Starttag
                     when f1.stufe = 'wiederholung' then f1.etappen                                              -- gutgeschrieben vor dem Start: Landungen zählen nicht
                     else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_a,
                case when f1.stufe = 'wiederholung' then f1.etappen                                              -- B: Gutschrift schon vor dem Start
                     else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_b
           from f1),
  xj as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_jetzt g from fx),
  xa as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_a g from fx),
  xb as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_b g from fx),
  rs as (select z.id ziel_id, z.lernender_id, z.start_tag, z.zieldatum, z.lerntage_woche, z.grund_offen, z.grund_tempo, md5(z.bedingungen::text) bed_md5,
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
                                                                     and th.thema_id not in (select u.thema_id from u)))) offen_start_a, (with b as (select t.o::int nr, t.e->>'schulart' sa, (t.e->>'klasse')::int kl, (t.e->>'prozent')::int soll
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
                                                                     and th.thema_id not in (select u.thema_id from u)))) offen_start_b,
               (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', fx.e, 'lernziele', to_jsonb(fx.seit), 'stufe', fx.stufe) order by fx.e), '[]'::jsonb)
                  from (select distinct on (fx.e) fx.* from fx where fx.ziel_id = z.id and cardinality(fx.seit) > 0 order by fx.e) fx) seit_start_gelandet,
               (select coalesce(jsonb_agg(distinct fx.e), '[]'::jsonb) from fx where fx.ziel_id = z.id and fx.test_seit) flugtest_seit_start
          from zz z)
select jsonb_build_object('ziel_id', r.ziel_id, 'lernender_id', r.lernender_id, 'start_tag', r.start_tag, 'bedingungen_md5', r.bed_md5,
         'offen_jetzt', r.offen_jetzt, 'offen_jetzt_laut_ziel', (select (schule.ziel_abruf(r.lernender_id))->'offene_etappen'),
         'seit_start_gelandet', r.seit_start_gelandet, 'flugtest_seit_start', r.flugtest_seit_start,
         'offen_start_a', r.offen_start_a, 'offen_start_b', r.offen_start_b, 'eindeutig', r.offen_start_a = r.offen_start_b,
         'grund_offen_gespeichert', r.grund_offen, 'grund_tempo_gespeichert', round(r.grund_tempo, 6),
         'tage_ohne_pause_heute_gerechnet', schule.ziel_freie_tage(r.start_tag, r.zieldatum,
             (select coalesce(range_agg(daterange(p.von, p.bis, '[]')), '{}'::datemultirange) from schule.pause p where p.lernender_id = r.lernender_id and p.geloescht_am is null)),
         'grundtempo_a', round(r.offen_start_a::numeric * 7 / (89 * 5), 6),
         'grundtempo_b', round(r.offen_start_b::numeric * 7 / (89 * 5), 6))::text startstand
  from rs r order by r.ziel_id;
