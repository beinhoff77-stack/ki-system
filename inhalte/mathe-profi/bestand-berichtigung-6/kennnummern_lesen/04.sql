-- Bestands-Berichtigung 6: Kennnummern und Live-Vorrat lesen, Abfrage 4 von 8 (nur SELECT). Je Vorgänger eine Zeile; erwartet:
-- treffer_frei 1 (sonst live schon gesperrt oder doppelt), tipp_gleich/weg_gleich/keine_fehlbilder true, in_aufgabe_vtest false.
-- vorrat_frei/vorrat_gesamt = Live-Vorrat der Etappe (Einheit, Lernkarte, Vorrat). Suche: Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), Lösung.
with p(bb, e, pool, l, y, mt, lo, mh, mw) as (values
('BB6-28', 65::bigint, 'sicherung', 'kegel_mantel', 'zahl', '071ee282ce0a924e4bf94347a75fd8fe', '2714.3', 'd41d8cd98f00b204e9800998ecf8427e', '8d9f63eb685f49d99f6c0d260c0116df'),
('BB6-29', 65::bigint, 'sicherung', 'kegel_mantel', 'zahl', 'd42ce61eab60122358487d5849dd0202', '1570.8', 'd41d8cd98f00b204e9800998ecf8427e', '775ff2ab05ce9b12b11da3334f094a8e'),
('BB6-30', 65::bigint, 'sicherung', 'kegel_mantel', 'zahl', '7501bd63c885431a57f878925595d3f2', '1913.2', 'd41d8cd98f00b204e9800998ecf8427e', 'a5cdac6b376e964719f9e36f95861eb0'),
('BB6-31', 65::bigint, 'sicherung', 'kegel_mantel', 'zahl', '277f2b52db43466aa73408942d441407', '1696.5', 'd41d8cd98f00b204e9800998ecf8427e', '814d497de3655074d9fda6294e010135'),
('BB6-32', 65::bigint, 'uebung', 'kugel', 'zahl', 'c79f5193f8698b716d276552f86f78a9', '26521.8', 'ea2d4307c24639ff669d08a1d424948d', 'c031a18b3fe7d02ca454392a7403de20'),
('BB6-33', 65::bigint, 'uebung', 'kugel', 'zahl', 'd718b52f81d16d071371619e5f813608', '254.5', 'ea2d4307c24639ff669d08a1d424948d', '88c746fe232d6a4635525da9afe5b55d'),
('BB6-34', 65::bigint, 'uebung', 'kugel', 'zahl', 'ceabb0815085839a361455b801f4d08f', '33510.3', 'ea2d4307c24639ff669d08a1d424948d', '16a61468a9fc0e95d97a8db7981013b7'),
('BB6-35', 65::bigint, 'uebung', 'kugel', 'zahl', '95481f04dfd042f066486e6d47b2f372', '523.6', 'd8253b7d3d82c51c377b3311c3471d3a', '1d672bab346f40beb8155c6286a0d91f'),
('BB6-36', 65::bigint, 'uebung', 'kugel', 'zahl', '68908da8a4dd55bba28d88e4063b63d5', '5575.3', 'd8253b7d3d82c51c377b3311c3471d3a', '8024a41f25c69b6543299bd918cc5c55')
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
