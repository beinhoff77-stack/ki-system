-- ZD-S3b: offener Bestand je Ziel zum ZEITPUNKT DES SETZENS (ziel.am) nachrechnen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/zd_s3b_einspielen.py.
-- Regel für „offen“ wie schule.ziel_rechnen_aus (Pflicht-Flüge je Bedingung aus schule.schuljahr_fluege_alle, 100-%-Bedingungen alle offenen Etappen,
-- Teil-Bedingungen aufgerundete Lücke, Flug zählt einmal). „gelandet beim Setzen“ je Flug:
--   - Flug seither per Flugtest erstmals gutgeschrieben (testsitzung.flug_geschafft, letzte Antwort nach ziel.am): damals nur die damals sitzenden
--     Etappen (die Gutschrift hat ALLE übrigen Etappen des Flugs – auch Kür – auf einmal als gelandet gezählt; sie wird zurückgenommen);
--   - Flug schon vorher gutgeschrieben (Stufe „wiederholung“): alle Etappen, Landungen darin zählen nicht;
--   - sonst: gelandet jetzt − eigene Landungen (auch „kann schon“) seit ziel.am.
-- Ausgabe je Ziel: offen jetzt (Kontrolle: = Feld ziel.offene_etappen), seit dem Setzen gelandete Etappen mit zählt/warum, seither gutgeschriebene Flüge,
-- offen beim Setzen (heutiger Katalog), offen beim Setzen mit dem Katalog beim Setzen (heute ohne die benannten, nach ziel.am hinzugekommenen
-- Etappen: 44/zahlenfolge, 67/verhaeltnis, 304/graph, 304/faktor, 93/herleiten), Grundtempo ungerundet; zum Vergleich die alte Lesart (Gutschrift vorher angenommen).
-- Grenzen: karte_stand kennt je Etappe nur die letzte Landung (seither wieder geöffnete Etappen fehlen); einen Anlagezeitpunkt je Etappe gibt es nicht
-- (darum die benannte Liste); Stufenwechsel ganzer Flüge über „kann schon“ (Route) werden nicht zurückgerechnet. Die Startwerte 147/171 sind vom
-- Prüfer live belegt (1365); diese Abfrage ist Plausibilität, kein Beweis.
with zz as (select z.*, z.am start_ts from schule.ziel z where z.status <> 'abgeloest'),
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
          from zz z)
select jsonb_build_object('ziel_id', r.ziel_id, 'lernender_id', r.lernender_id, 'gesetzt_am', r.am,
         'gesetzt_am_minute_utc', to_char(r.am at time zone 'UTC', 'YYYY-MM-DD HH24:MI'), 'start_tag', r.start_tag, 'bedingungen_md5', r.bed_md5,
         'offen_jetzt', r.offen_jetzt, 'offen_jetzt_laut_ziel', (select (schule.ziel_abruf(r.lernender_id))->'offene_etappen'),
         'seit_setzen_gelandet', r.seit_start_gelandet, 'gutschrift_seit_setzen', r.gutschrift_seit_start,
         'offen_beim_setzen', r.offen_start, 'offen_beim_setzen_katalog_damals', r.offen_start_katalog_damals, 'nach_setzen_hinzugekommen', r.neu_nach_setzen,
         'neu_etappen', r.neu_etappen, 'fluege_mit_neuen', r.fluege_mit_neuen,
         'offen_alte_lesart', r.offen_start_alte_lesart,
         'grund_offen_gespeichert', r.grund_offen, 'grund_tempo_gespeichert', round(r.grund_tempo, 6), 'grund_lerntage_gespeichert', r.grund_lerntage,
         'pausen_aktiv', (select count(*) from schule.pause p where p.lernender_id = r.lernender_id and p.geloescht_am is null),
         'tage_ohne_pause_heute_gerechnet', schule.ziel_freie_tage(r.start_tag, r.zieldatum,
             (select coalesce(range_agg(daterange(p.von, p.bis, '[]')), '{}'::datemultirange) from schule.pause p where p.lernender_id = r.lernender_id and p.geloescht_am is null)),
         'cache', (select jsonb_build_object('ziel_id', c.ziel_id, 'offen_am_start', c.ergebnis->'grundtempo'->'offen_am_start',
                                             'tempo', c.ergebnis->'grundtempo'->'etappen_je_lerntag', 'lerntage', c.ergebnis->'grundtempo'->'lerntage', 'gerechnet_am', c.gerechnet_am)
                     from schule.ziel_cache c where c.lernender_id = r.lernender_id),
         'grundtempo', round(r.offen_start::numeric * 7 / (89 * 5), 6))::text startstand
  from rs r order by r.ziel_id;
