-- Erzeugt von tools/expedition_paket.py --real-sql. NUR LESEN (ein SELECT). Die Spalte "real" ist der Inhalt von tools/expedition_real.json.
-- Danach: python3 -I -B tools/expedition_paket.py --pakete   (schreibt alle Pakete neu; --pruefen vergleicht mit den vorhandenen Dateien)
select jsonb_build_object(
 'fremd_expedition', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(x::text), ',' order by x.id), ''))) from schule.expedition x where x.schluessel <> all(array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz'])),
 'fremd_aufgabe', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(a::text), ',' order by a.id), ''))) from schule.aufgabe a where a.pool = 'expedition'
                    and not exists (select 1 from schule.expedition x where x.id = a.expedition_id and x.schluessel = any(array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz']))),
 'fremd_station', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.id), ''))) from schule.reise_station t where t.name <> all(array['Concordia-Station', 'Kunlun-Station', 'Dome-Fuji-Station'])),
 'fremd_station_expedition', (select jsonb_build_array(count(*), md5(coalesce(string_agg(md5(t::text), ',' order by t.expedition_id), ''))) from schule.reise_station_expedition t
                    where not exists (select 1 from schule.expedition x where x.id = t.expedition_id and x.schluessel = any(array['7-spielplatz', '7-preisentwicklung', '7-pflasterplatz']))),
 'bezug', (select jsonb_object_agg(b.sch, jsonb_build_array(th.id, ei.id)) from unnest(array['terme.umformen', 'terme.umformen_teil2', 'messen.flaechen_vielecke', 'bruch.prozent_grundwert', 'bruch.prozent', 'finanzen.zinsen', 'geometrie.winkelsaetze']) b(sch)
             left join schule.thema th on th.schluessel = b.sch
             left join lateral (select e.id from schule.einheit e where e.thema_id = th.id and e.status <> 'ersetzt' order by (e.status in ('freigegeben', 'geprueft')) desc, e.version desc limit 1) ei on true),
 'funktion', (select jsonb_object_agg(g, md5(pg_get_functiondef(to_regprocedure(g)))) from unnest(array['schule.expedition_importieren(jsonb, text)', 'schule.expedition_sichtbar(bigint, schule.expedition)', 'schule.expedition_voraussetzungen_ok(bigint, schule.expedition)', 'schule.expedition_zustand(bigint, schule.expedition)']) g)
) as real;
