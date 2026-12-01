-- Bestands-Berichtigung 6: Kennnummern und Live-Vorrat lesen, Abfrage 5 von 8 (nur SELECT). Je Vorgänger eine Zeile; erwartet:
-- treffer_frei 1 (sonst live schon gesperrt oder doppelt), tipp_gleich/weg_gleich/keine_fehlbilder true, in_aufgabe_vtest false.
-- vorrat_frei/vorrat_gesamt = Live-Vorrat der Etappe (Einheit, Lernkarte, Vorrat). Suche: Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), Lösung.
with p(bb, e, pool, l, y, mt, lo, mh, mw) as (values
('BB6-37', 65::bigint, 'uebung', 'kugel', 'zahl', 'ac8a0087f31bd36c7476889319cfe259', '4188.8', 'd8253b7d3d82c51c377b3311c3471d3a', 'ab508607921f7f02dcf7988d396d8ec2'),
('BB6-38', 65::bigint, 'uebung', 'kugel', 'zahl', 'cc966ca1405451cdae53eb9ff0f86980', '1017.9', 'df2bab0a6bb4c0fef3a0ce690001624a', '3e653dbbc9f61792d2c6ac39953a9189'),
('BB6-39', 65::bigint, 'uebung', 'kugel', 'zahl', '7b33e634f75155386baf8a6eaa756bf2', '3053.6', 'd8253b7d3d82c51c377b3311c3471d3a', '1a84e5cb5b2fbb1a85465a32431b3268'),
('BB6-40', 65::bigint, 'uebung', 'kugel', 'zahl', 'bf282d95dfcc9c1310dbab1f8b091b53', '2123.7', 'ea2d4307c24639ff669d08a1d424948d', '416f3e2fc18c24c3187bbb0d2afede37'),
('BB6-41', 65::bigint, 'uebung', 'kugel', 'zahl', 'd7f301d61df74454e33dc1baab9a8bf5', '1520.5', 'ea2d4307c24639ff669d08a1d424948d', '3af9b63e074455f5dfdbe9bbb8a88614'),
('BB6-42', 65::bigint, 'uebung', 'kugel', 'zahl', 'dd3da80dc21cf73ad14ff65f294dbe9e', '4188.8', 'ea2d4307c24639ff669d08a1d424948d', '21d8a9135c7bb5e12de110f286266cda'),
('BB6-43', 65::bigint, 'korrektur', 'kugel', 'zahl', '08c3e3bf36f0cc4e1e22de351047a9fc', '1809.6', 'd41d8cd98f00b204e9800998ecf8427e', 'b596a01266c7aa5369ddbe4408b68e2d'),
('BB6-44', 65::bigint, 'korrektur', 'kugel', 'zahl', '049620ff6d3ec701fd967d1f4f8dbb97', '4300.8', 'd41d8cd98f00b204e9800998ecf8427e', '14a86bd5428a1d091394376b15924033'),
('BB6-45', 65::bigint, 'korrektur', 'kugel', 'zahl', '895fb11d1e0550c93b66a78a69fbd43e', '2144.7', 'd41d8cd98f00b204e9800998ecf8427e', '661ad8af1150388ae66db30e9e15f9f2')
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
