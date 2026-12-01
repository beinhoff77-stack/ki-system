-- Bestands-Berichtigung 6: Kennnummern und Live-Vorrat lesen, Abfrage 1 von 8 (nur SELECT). Je Vorgänger eine Zeile; erwartet:
-- treffer_frei 1 (sonst live schon gesperrt oder doppelt), tipp_gleich/weg_gleich/keine_fehlbilder true, in_aufgabe_vtest false.
-- vorrat_frei/vorrat_gesamt = Live-Vorrat der Etappe (Einheit, Lernkarte, Vorrat). Suche: Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), Lösung.
with p(bb, e, pool, l, y, mt, lo, mh, mw) as (values
('BB6-01', 65::bigint, 'uebung', 'kegel_volumen', 'zahl', '86bb8e974a4773a93091d53cb5d413f1', '1151.9', '14d1c9d44baf8705bf0308edd9901dc9', '7e6bbefbf270d26456b2baa67c255120'),
('BB6-02', 65::bigint, 'uebung', 'kegel_volumen', 'zahl', '6b7ecbfd87bcfbdbdc23aa9e17c1474f', '508.9', 'ea46510344355dd26fe229b90cbf3471', '40b17d6eac899b1087f77379722127cf'),
('BB6-03', 65::bigint, 'uebung', 'kegel_volumen', 'zahl', 'd6e7cd4155a50dbc9a41e48398ad6008', '1393.8', '14d1c9d44baf8705bf0308edd9901dc9', 'd5b298990bd7f20d8a6b0bd66ceb93a9'),
('BB6-04', 65::bigint, 'uebung', 'kegel_volumen', 'zahl', 'aedc2952703ec148855775d9302d0be2', '974.9', '14d1c9d44baf8705bf0308edd9901dc9', '7df23f6dd38af60cbba248f3d7bfaec8'),
('BB6-05', 65::bigint, 'uebung', 'kegel_volumen', 'zahl', 'ea7bbcfd292d700a2eed730621a7afb5', '763.4', 'ea46510344355dd26fe229b90cbf3471', 'e7979d0388d6dbf0480a1edec76fc60b'),
('BB6-06', 65::bigint, 'uebung', 'kegel_volumen', 'zahl', 'ce25597092c253ae1932bac355bb0c04', '1206.4', '14d1c9d44baf8705bf0308edd9901dc9', '53c9e05ba84aa8ff4d29b539df2f7324'),
('BB6-07', 65::bigint, 'uebung', 'kegel_volumen', 'zahl', '6bdab1ad3bb8a397da2a8404356a6700', '2407.5', 'ea46510344355dd26fe229b90cbf3471', '2d74e0936bea89c92d6dd813b2eae09e'),
('BB6-08', 65::bigint, 'uebung', 'kegel_volumen', 'zahl', 'f8edc9ac9d9ad993d691dca3bda1343b', '1647.2', '14d1c9d44baf8705bf0308edd9901dc9', '11bda5762cb1213059aa85748a7ddcba'),
('BB6-09', 65::bigint, 'korrektur', 'kegel_volumen', 'zahl', '83bb7e71e7c99a9f8864e02838676f1f', '2407.5', 'd41d8cd98f00b204e9800998ecf8427e', '860ab9bee4ba68db8b1f6ae80d066659')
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
