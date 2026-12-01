-- Bestands-Berichtigung 6: Kennnummern und Live-Vorrat lesen, Abfrage 2 von 8 (nur SELECT). Je Vorgänger eine Zeile; erwartet:
-- treffer_frei 1 (sonst live schon gesperrt oder doppelt), tipp_gleich/weg_gleich/keine_fehlbilder true, in_aufgabe_vtest false.
-- vorrat_frei/vorrat_gesamt = Live-Vorrat der Etappe (Einheit, Lernkarte, Vorrat). Suche: Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), Lösung.
with p(bb, e, pool, l, y, mt, lo, mh, mw) as (values
('BB6-10', 65::bigint, 'korrektur', 'kegel_volumen', 'zahl', 'db822587425d0b317276ae0371f19c4d', '2111.2', 'd41d8cd98f00b204e9800998ecf8427e', 'a2a5f233f47bb9681b35a5f60a92c6d1'),
('BB6-11', 65::bigint, 'sicherung', 'kegel_volumen', 'zahl', 'b0adaabb40a6f9622edb7e4ed5791a2f', '2261.9', 'd41d8cd98f00b204e9800998ecf8427e', '32bda27ed60d83a2d3af635cf8ea7b41'),
('BB6-12', 65::bigint, 'sicherung', 'kegel_volumen', 'zahl', '8238ba151d8bfa28912e5db84318ee8f', '1272.3', 'd41d8cd98f00b204e9800998ecf8427e', '2db7208fb15f5ad863258677f0876acf'),
('BB6-13', 65::bigint, 'sicherung', 'kegel_volumen', 'zahl', 'afafca2a6bddf7ebbb2e60b4c653ca60', '301.6', 'd41d8cd98f00b204e9800998ecf8427e', '65e5e0d4eb34f89e41490459fcff8790'),
('BB6-14', 65::bigint, 'sicherung', 'kegel_volumen', 'zahl', 'd08f6d5cf828cbe104ebc778adb9b0f6', '256.6', 'd41d8cd98f00b204e9800998ecf8427e', '2594f0d6c517835791cfac29c8df5f95'),
('BB6-15', 65::bigint, 'uebung', 'kegel_mantel', 'zahl', '789a555177360f33beb4faadcb5464a9', '3769.9', 'c6e5aa9ee2e24f3b6e31d168c3049d5a', 'c10e27dccf3dd59556823b6f25cb05c5'),
('BB6-16', 65::bigint, 'uebung', 'kegel_mantel', 'zahl', '47702b2a572b3edae1a2d6b1fdf4a42c', '801.1', '973294bf18eae3cd064b1188094f4e24', 'bd1a1f42729132f8b4b172bd1b883bcb'),
('BB6-17', 65::bigint, 'uebung', 'kegel_mantel', 'zahl', '874806d8e49bc4bf39ad5d93ff12c03e', '628.3', 'c6e5aa9ee2e24f3b6e31d168c3049d5a', '2f3e7bdf2aac91891afc2e3775e7d8f0'),
('BB6-18', 65::bigint, 'uebung', 'kegel_mantel', 'zahl', 'c5021611b93535fba5aa2e138cb0166b', '754', '973294bf18eae3cd064b1188094f4e24', '638a01dd50fd3c3a957abb1826e723fa')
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
