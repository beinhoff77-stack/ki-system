-- ZD-S3b – Grundtempo aus dem offenen Bestand beim Setzen des Ziels (Probelauf – rollt am Ende ALLES zurück).
-- >>> ZUERST: die zwei Konstanten c_startwert_ziel_1/_2 (erste Zeilen nach „declare“) = offener Bestand beim Setzen (ziel.am), gelesen mit
--     tools/tests/aus/zd_s3b_startstand_lesen.sql („offen_beim_setzen“). Mit Platzhalter bricht das Paket sofort ab. Das Paket rechnet selbst nach
--     und bricht ab, wenn es nicht dieselben Werte erhält.
-- Erzeugt von tools/tests/zd_s3b_einspielen.py – nicht von Hand ändern. Test: tools/tests/zd_s3b_test.py.
-- Ändert für Ziel 1/Kind 1 und Ziel 2/Kind 2: grund_offen (Abendwert 142/166) -> Startwert, grund_tempo = Startwert × 7 ÷ (89 × 5).
-- Bindung wie ZD-S3: genau die aktuellen Ziele 1/1 und 2/2, Start 2026-12-02, Zieldatum 2027-02-28, 5 Lerntage je Woche, Fingerabdruck der Bedingungen.
-- Weiche je Ziel: Abendwert (alt) -> ändern; = Startwert (neu) -> nichts; sonst Abbruch. Danach (nur beim Ändern) beide Ziele pflegen.
-- Keine Funktion, keine Spalte, kein Trigger. Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
do $zd3b$
declare
  c_startwert_ziel_1 constant text := 'BITTE_EINTRAGEN';   -- Ziel-ID 1 / Kind-ID 1
  c_startwert_ziel_2 constant text := 'BITTE_EINTRAGEN';   -- Ziel-ID 2 / Kind-ID 2
  fehler text[] := '{}'; r record; n_alt int := 0; v_kurz text := ''; v_vorher jsonb := '{}'::jsonb; v_a jsonb; n int := 0; v_soll int; v_start int[];
begin
  if c_startwert_ziel_1 !~ '^[0-9]{1,4}$' or c_startwert_ziel_2 !~ '^[0-9]{1,4}$' then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: Startwerte nicht eingetragen (c_startwert_ziel_1 = %, c_startwert_ziel_2 = %). Bitte aus tools/tests/aus/zd_s3b_startstand_lesen.sql („offen_beim_setzen“) eintragen.',
      c_startwert_ziel_1, c_startwert_ziel_2; end if;
  v_start := array[c_startwert_ziel_1::int, c_startwert_ziel_2::int];
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name = 'grund_offen') then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: ZD-S3 fehlt (schule.ziel.grund_offen)'; end if;
  -- Bindung und Weiche
  for r in select z.*, w.kind, w.bed, w.jetzt, count(*) over () anzahl
             from schule.ziel z left join (values (1, 1, '3c39dc9161dc5029369b8719b670236e', 142), (2, 2, 'a7974eec0bade6b60d996927148fd1e5', 166)) w(ziel, kind, bed, jetzt) on w.ziel = z.id
            where z.status <> 'abgeloest' order by z.id loop
    if r.kind is null or r.kind <> r.lernender_id or r.anzahl <> 2 or r.status <> 'aktiv' or r.start_tag <> date '2026-12-02' or r.zieldatum <> date '2027-02-28'
       or r.lerntage_woche <> 5 or md5(r.bedingungen::text) <> r.bed or r.grund_tag is distinct from date '2026-12-02' then
      fehler := fehler || format('Ziel %s (Kind-ID %s) ist nicht eines der belegten Ziele 1/1, 2/2 oder weicht ab', r.id, r.lernender_id); continue; end if;
    v_soll := v_start[r.id];
    if r.grund_offen = v_soll and r.grund_tempo = v_soll::numeric * 7 / (89 * 5) then null;                                   -- schon neu
    elsif r.grund_offen = r.jetzt and r.grund_tempo = r.jetzt::numeric * 7 / (89 * 5) then n_alt := n_alt + 1;              -- alt (Abendwert)
    else fehler := fehler || format('Ziel %s: Grundtempo-Basis %s (Tempo %s) weder alt (%s) noch neu (%s)', r.id, r.grund_offen, round(r.grund_tempo, 6), r.jetzt, v_soll); end if;
    v_vorher := v_vorher || jsonb_build_object(r.lernender_id::text, (select jsonb_build_object('prognose', a->>'prognose_datum', 'lage', a->>'lage') from (select schule.ziel_abruf(r.lernender_id) a) q));
    n := n + 1;
  end loop;
  if n <> 2 then fehler := fehler || format('erwartet die %s belegten Ziele, gefunden %s', 2, n); end if;
  -- eigene Nachrechnung des Bestands beim Setzen (dieselbe Rechnung wie die Lese-Abfrage)
  if cardinality(fehler) = 0 then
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
                          and (select max(v.am) from schule.versuch v where v.testsitzung_id = t.id) >= f0.start_ts) gutschrift_seit
           from f0 cross join lateral (select array(select q->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q
                                                     where e.id = f0.e) lz_alle) lz),
  fx as (select f1.*,
                -- am Setzen: seither gutgeschrieben -> damals nur die damals sitzenden Etappen; vorher gutgeschrieben -> alle Etappen (Landungen zählen nicht);
                -- sonst gelandet jetzt − seither gelandete
                case when f1.fertig and f1.gutschrift_seit then least(f1.etappen, f1.sitz_vor)
                     when f1.stufe = 'wiederholung' then f1.etappen
                     else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_start,
                -- nur zum Vergleich: alte Lesart (Gutschrift als schon vorher vorhanden angenommen)
                case when f1.stufe = 'wiederholung' then f1.etappen else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_b
           from f1),
  xj as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.gelandet g from fx),
  xa as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_start g from fx),
  xb as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_b g from fx),
  -- alle seit dem Setzen gelandeten Etappen des Kindes mit „zählt / warum“
  ls as (select zz.id ziel_id, ks.einheit_id, ks.lernziel, coalesce(ks.sitzt_am, ks.gesetzt_am) am, ks.gesetzt_am is not null and ks.sitzt_am is null gesetzt,
                (select bool_or(true) from fx where fx.ziel_id = zz.id and fx.e = ks.einheit_id) im_ziel,
                (select bool_or(fx.gutschrift_seit) from fx where fx.ziel_id = zz.id and fx.e = ks.einheit_id) gutschrift_seit,
                (select bool_or(fx.stufe = 'wiederholung' and not fx.gutschrift_seit) from fx where fx.ziel_id = zz.id and fx.e = ks.einheit_id) vorher_gut
           from zz join schule.karte_stand ks on ks.lernender_id = zz.lernender_id and ks.sitzt and coalesce(ks.sitzt_am, ks.gesetzt_am) >= zz.start_ts),
  rs as (select z.id ziel_id, z.lernender_id, z.am, z.start_tag, z.zieldatum, z.lerntage_woche, z.grund_offen, z.grund_tempo, md5(z.bedingungen::text) bed_md5,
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
                                                                     and th.thema_id not in (select u.thema_id from u)))) offen_start_alte_lesart,
               (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', ls.einheit_id, 'lernziel', ls.lernziel, 'am', ls.am,
                         'zaehlt', coalesce(ls.im_ziel, false) and not coalesce(ls.vorher_gut, false),
                         'warum', case when not coalesce(ls.im_ziel, false) then 'flug_nicht_pflicht_im_ziel'
                                       when ls.vorher_gut then 'flug_schon_vorher_gutgeschrieben'
                                       when ls.gutschrift_seit then 'flug_seither_per_flugtest_gutgeschrieben'
                                       else 'zaehlt' end) order by ls.am, ls.einheit_id, ls.lernziel), '[]'::jsonb) from ls where ls.ziel_id = z.id) seit_start_gelandet,
               (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', fx.e, 'etappen', fx.etappen, 'damals_sitzend', fx.sitz_vor)), '[]'::jsonb)
                  from (select distinct on (fx.e) fx.* from fx where fx.ziel_id = z.id and fx.gutschrift_seit order by fx.e) fx) gutschrift_seit_start
          from zz z) select * from rs order by 1 loop
      if r.offen_start is distinct from v_start[r.ziel_id] then
        fehler := fehler || format('Ziel %s: nachgerechneter Bestand beim Setzen %s statt eingetragen %s', r.ziel_id, r.offen_start, v_start[r.ziel_id]); end if;
    end loop;
  end if;
  if cardinality(fehler) > 0 then raise exception 'ZD-S3b ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if n_alt > 0 then
    update schule.ziel z set grund_offen = v_start[z.id], grund_tempo = v_start[z.id]::numeric * 7 / (89 * 5) where z.id in (1, 2) and z.status <> 'abgeloest';
    perform schule.ziel_pflegen(1);
    perform schule.ziel_pflegen(2);
    v_kurz := 'geändert';
  else
    v_kurz := 'schon berichtigt, nichts geändert';
  end if;
  -- Selbstprüfung
  for r in select z.id, z.lernender_id, z.grund_offen, z.grund_tempo from schule.ziel z where z.id in (1, 2) and z.status <> 'abgeloest' order by z.id loop
    v_a := schule.ziel_abruf(r.lernender_id);
    if r.grund_offen <> v_start[r.id] or (v_a->'grundtempo'->>'offen_am_start')::int <> r.grund_offen then
      raise exception 'ZD-S3b ABBRUCH – nichts geändert: Ziel % nicht angekommen oder nicht gepflegt', r.id; end if;
    v_kurz := v_kurz || format('; Kind-ID %s: Grundtempo %s (App %s) = %s ÷ 63,57, Prognose %s/%s → %s/%s', r.lernender_id,
      replace(round(r.grund_tempo, 6)::text, '.', ','), replace(round(r.grund_tempo, 1)::text, '.', ','), r.grund_offen,
      coalesce(v_vorher->r.lernender_id::text->>'prognose', '–'), v_vorher->r.lernender_id::text->>'lage', coalesce(v_a->>'prognose_datum', '–'), v_a->>'lage');
  end loop;
  raise exception 'ZD-S3b PROBELAUF bestanden – %  ALLES zurückgerollt (nichts eingespielt)', left(v_kurz, 520);
end $zd3b$;
