-- Bestands-Berichtigung 6: Kennnummern und Live-Vorrat lesen, Abfrage 8 von 8 (nur SELECT). Je Vorgänger eine Zeile; erwartet:
-- treffer_frei 1 (sonst live schon gesperrt oder doppelt), tipp_gleich/weg_gleich/keine_fehlbilder true, in_aufgabe_vtest false.
-- vorrat_frei/vorrat_gesamt = Live-Vorrat der Etappe (Einheit, Lernkarte, Vorrat). Suche: Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), Lösung.
with p(bb, e, pool, l, y, mt, lo, mh, mw) as (values
('BB6-64', null::bigint, 'uebung', 'produkt', 'zahl', '7e131686e4a48913c42dcdc5faff5288', '8.05', '56f70cf792ad72b6faa14c5c032f6a96', '5df9b9f9869ff31440af6af20870f794'),
('BB6-65', null::bigint, 'uebung', 'produkt', 'zahl', '60ecf8c5c39a5d7de19b6d454c32ee7e', '12.38', '56f70cf792ad72b6faa14c5c032f6a96', 'bc383721d32b21fda4ac7d6c685e308c'),
('BB6-66', null::bigint, 'uebung', 'produkt', 'zahl', '8cd4b2795b4ded21f69167a1b91414c2', '5.42', '56f70cf792ad72b6faa14c5c032f6a96', 'e5cc358f377eaac129969671f19cb433')
), t as (
  select p.bb, x.id, x.einheit_id, x.variante_gruppe, x.pool, x.freigegeben, md5(coalesce(x.tipp, '')) = p.mh as tg, md5(coalesce(x.loesungsweg, '')) = p.mw as wg,
         not exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as kf,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as vt
    from p join schule.aufgabe x on (p.e is null or x.einheit_id = p.e) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and x.loesung->>'wert' = p.lo
), k as (
  select bb, coalesce(min(id) filter (where freigegeben), min(id)) as id from t group by bb
)
select p.bb, count(t.id) as treffer, count(t.id) filter (where t.freigegeben) as treffer_frei, k.id as kennnummer,
       string_agg(t.id::text, ',' order by t.id) as alle_ids, min(t.einheit_id) as einheit, bool_or(t.freigegeben) as freigegeben,
       bool_and(t.tg) filter (where t.id = k.id) as tipp_gleich, bool_and(t.wg) filter (where t.id = k.id) as weg_gleich,
       bool_and(t.kf) filter (where t.id = k.id) as keine_fehlbilder, bool_or(t.vt) as in_aufgabe_vtest, min(p.pool) as vorrat,
       (select count(*) from schule.aufgabe a, schule.aufgabe b where b.id = k.id and a.einheit_id = b.einheit_id and a.variante_gruppe = b.variante_gruppe
          and a.pool = b.pool and a.freigegeben) as vorrat_frei,
       (select count(*) from schule.aufgabe a, schule.aufgabe b where b.id = k.id and a.einheit_id = b.einheit_id and a.variante_gruppe = b.variante_gruppe
          and a.pool = b.pool) as vorrat_gesamt,
       format('"%s": %s,', p.bb, coalesce(case when count(t.id) filter (where t.freigegeben) = 1 then k.id::text end, 'null')) as eintrag
  from p left join t on t.bb = p.bb left join k on k.bb = p.bb group by p.bb, k.id order by p.bb collate "C";
