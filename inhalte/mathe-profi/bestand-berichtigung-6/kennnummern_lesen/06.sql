-- Bestands-Berichtigung 6: Kennnummern und Live-Vorrat lesen, Abfrage 6 von 8 (nur SELECT). Je Vorgänger eine Zeile; erwartet:
-- treffer_frei 1 (sonst live schon gesperrt oder doppelt), tipp_gleich/weg_gleich/keine_fehlbilder true, in_aufgabe_vtest false.
-- vorrat_frei/vorrat_gesamt = Live-Vorrat der Etappe (Einheit, Lernkarte, Vorrat). Suche: Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), Lösung.
with p(bb, e, pool, l, y, mt, lo, mh, mw) as (values
('BB6-46', 65::bigint, 'sicherung', 'kugel', 'zahl', 'b83b2f1ac0479d3d0b93aac3883633f4', '113097.3', 'd41d8cd98f00b204e9800998ecf8427e', '1482097d4aa9a1cae47ae55f898a3496'),
('BB6-47', 65::bigint, 'sicherung', 'kugel', 'zahl', '83d03a44a33c36ea98be5955c3d27341', '380.1', 'd41d8cd98f00b204e9800998ecf8427e', 'c78b14cccd82bf26b85d01d8a142a1e6'),
('BB6-48', 65::bigint, 'sicherung', 'kugel', 'zahl', '2725e8e1ac4aeb3f65308489a789ef51', '5575.3', 'd41d8cd98f00b204e9800998ecf8427e', '8b006e4347cc4e2ef07baa8e88c7f04c'),
('BB6-49', 65::bigint, 'sicherung', 'kugel', 'zahl', '089b50b2416225fbae79527806b6de40', '5026.5', 'd41d8cd98f00b204e9800998ecf8427e', '893f2a2b15d7190de33b741f7fc8f8ac'),
('BB6-50', 65::bigint, 'uebung', 'sachkontext', 'zahl', '439bdedc194a0e2c706d381383676172', '50.27', 'afd88f8c5fc05d82d7850dcf86f5dcad', 'c136e24b81622b9b81701953d1ed2641'),
('BB6-51', 65::bigint, 'uebung', 'sachkontext', 'zahl', 'a8f088d0a0746b42199edc056e505676', '78.54', 'afd88f8c5fc05d82d7850dcf86f5dcad', 'b05561da8ef2525c2dd15d9a7a29b058'),
('BB6-52', 65::bigint, 'uebung', 'sachkontext', 'zahl', 'e7ed98f1053d8e853642c4dd5c14f85c', '53.01', 'afd88f8c5fc05d82d7850dcf86f5dcad', 'cefad7c405d2773f5d93fe33f0ea4455'),
('BB6-53', 65::bigint, 'uebung', 'sachkontext', 'zahl', 'a0fe698d2aaeae1cb68f948f2ac84681', '91.63', 'afd88f8c5fc05d82d7850dcf86f5dcad', 'f0fef679baa863d4f1e9d7451c190e76'),
('BB6-54', 65::bigint, 'uebung', 'sachkontext', 'zahl', '2d4ee1969ddf4f68c02a750c043b0c29', '4779.4', 'e7cf9a0a7863480147bf2b7b8f938426', '66995da7d1192dd3cba982313b86af4c')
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
