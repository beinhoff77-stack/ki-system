-- Luecke Wertung: rein lesende Abfragen (SELECT), mit denen Befund und Zahlen vom 17.12.2026 erhoben wurden. Keine Funktion der App wird aufgerufen (nur pg_get_functiondef/md5).
-- Q1 Funktionstexte und md5 (Bindung des Pakets)
select p.oid::regprocedure::text sig, length(pg_get_functiondef(p.oid)) laenge, md5(pg_get_functiondef(p.oid)) md5 from pg_proc p join pg_namespace n on n.oid = p.pronamespace
 where n.nspname in ('schule', 'api') and p.prokind = 'f' and (p.proname in ('uebung_pruefen_intern', 'uebung_pruefen_wd', 'test_antwort_intern') or p.proname like 'expedition%') order by 1;
-- Q2 Aufgaben je Pool, Einheitsstatus und Freigabe
select a.pool, e.status, a.freigegeben, count(*) n, count(distinct a.einheit_id) einheiten from schule.aufgabe a left join schule.einheit e on e.id = a.einheit_id group by 1, 2, 3 order by 1, 2, 3;
-- Q3 versteckte Aufgaben je Einheit und Pool in geprueften/freigegebenen Einheiten; lz_nur_v = Lernziele, in denen KEINE Aufgabe freigegeben ist
select a.einheit_id eid, e.thema_id th, e.status st, a.pool, count(*) filter (where not a.freigegeben) versteckt, count(*) filter (where a.freigegeben) offen,
       count(distinct a.variante_gruppe) filter (where not a.freigegeben and not exists (select 1 from schule.aufgabe b where b.einheit_id = a.einheit_id and b.pool = a.pool and b.variante_gruppe = a.variante_gruppe and b.freigegeben)) lz_nur_v,
       jsonb_array_length(e.inhalt->'etappen') n_etappen
  from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id where e.status in ('geprueft', 'freigegeben') and a.pool in ('uebung', 'bonus')
 group by a.einheit_id, e.thema_id, e.status, a.pool, e.inhalt having count(*) filter (where not a.freigegeben) > 0 order by 1, 4;
-- Q4 die 15 Einheiten: Lernziele mit Aufgaben, aber ohne Etappe in einheit.inhalt (= unsichtbar eingespielte Etappen) und die Zahlen dazu
select e.id, t.schluessel, e.status, (select string_agg(et->>'lernziel', ',' order by o) from jsonb_array_elements(e.inhalt->'etappen') with ordinality x(et, o)) etappen_lz,
       (select string_agg(distinct a.variante_gruppe, ',') from schule.aufgabe a where a.einheit_id = e.id and a.pool in ('uebung', 'bonus')
         and not exists (select 1 from jsonb_array_elements(e.inhalt->'etappen') et where et->>'lernziel' = a.variante_gruppe)) lz_ohne_etappe,
       (select count(*) from schule.aufgabe a where a.einheit_id = e.id and a.pool = 'uebung' and not a.freigegeben and not exists (select 1 from jsonb_array_elements(e.inhalt->'etappen') et where et->>'lernziel' = a.variante_gruppe)) uebung_versteckt,
       (select count(*) from schule.aufgabe a where a.einheit_id = e.id and a.pool = 'bonus' and not a.freigegeben and not exists (select 1 from jsonb_array_elements(e.inhalt->'etappen') et where et->>'lernziel' = a.variante_gruppe)) bonus_versteckt,
       (select count(*) from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where a.einheit_id = e.id and not exists (select 1 from jsonb_array_elements(e.inhalt->'etappen') et where et->>'lernziel' = a.variante_gruppe)) versuche_dort
  from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id in (3, 4, 6, 11, 14, 15, 19, 29, 30, 35, 52, 54, 57, 60, 67) order by 1;
-- Q5 Versuche auf versteckte Aufgaben (nur Summen; Testkonto ja/nein)
select a.pool, l.ist_test, v.testsitzung_id is not null als_test, count(*) n_versuche, count(distinct v.aufgabe_id) n_aufgaben, min(v.am)::date von, max(v.am)::date bis
  from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id join schule.einheit e on e.id = a.einheit_id join schule.lernender l on l.id = v.lernender_id
 where not a.freigegeben and e.status in ('geprueft', 'freigegeben') group by 1, 2, 3 order by 1, 2, 3;
-- Q6 Expeditionen je Status: Aufgaben, Angebote, Versuche (gesamt und Testkonto)
select x.status, (x.id >= 102) ab102, count(*) n_exp, sum((select count(*) from schule.aufgabe a where a.expedition_id = x.id)) n_aufg, sum((select count(*) from schule.aufgabe a where a.expedition_id = x.id and a.freigegeben)) n_frei,
       sum((select count(*) from schule.expedition_angebot g where g.expedition_id = x.id)) n_angebot, sum((select count(*) from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where a.expedition_id = x.id)) n_versuche,
       sum((select count(*) from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id join schule.lernender l on l.id = v.lernender_id where a.expedition_id = x.id and l.ist_test)) n_vers_testkonto
  from schule.expedition x group by 1, 2 order by 1, 2;
-- Q7 je Kind (Nummer) und Expedition: Voraussetzung erfuellt (ohne Funktionsaufruf nachgerechnet), Angebotszeile, Versuche
with b as (select l.id lid, l.ist_test, x.id xid, x.status, (jsonb_array_length(x.voraussetzungen) > 0 and not exists (select 1 from jsonb_array_elements(x.voraussetzungen) v
       where not exists (select 1 from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.thema t on t.id = e.thema_id where k.lernender_id = l.id and k.sitzt and k.lernziel = v->>'lernziel'
         and coalesce(t.teil_stamm, t.id) = coalesce((select coalesce(t2.teil_stamm, t2.id) from schule.thema t2 where t2.id = (v->>'thema_id')::bigint), (v->>'thema_id')::bigint)))) vok,
       exists (select 1 from schule.expedition_angebot g where g.lernender_id = l.id and g.expedition_id = x.id) ang,
       exists (select 1 from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.lernender_id = l.id and a.expedition_id = x.id) vers
  from schule.lernender l cross join schule.expedition x)
select lid, ist_test, status, vok, ang, vers, count(*) n_exp from b group by 1, 2, 3, 4, 5, 6 order by 1, 3, 4 desc, 5 desc, 6 desc;
-- Q8 Wege, ueber die ein Kind eine Aufgaben-Kennung bekommt: offene Aufgaben aus Wiederholungs-Runde und Mischkarten, die inzwischen versteckt sind
select 'wdh_runde_etappe offen auf versteckt' q, count(*) n from schule.wdh_runde_etappe r join schule.aufgabe a on a.id = r.np_aufgabe_id where not a.freigegeben and r.bearbeitet_am is null
union all select 'misch_ausgabe offen auf versteckt', count(*) from schule.misch_ausgabe m join schule.aufgabe a on a.id = m.aufgabe_id where not a.freigegeben and m.eingeloest_am is null and m.verfallen_am is null
union all select 'misch_ausgabe alle auf versteckt', count(*) from schule.misch_ausgabe m join schule.aufgabe a on a.id = m.aufgabe_id where not a.freigegeben
union all select 'testsitzung laeuft', count(*) from schule.testsitzung where status = 'laeuft';
