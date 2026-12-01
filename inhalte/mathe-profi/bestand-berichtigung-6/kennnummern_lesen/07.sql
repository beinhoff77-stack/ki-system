-- Bestands-Berichtigung 6: Kennnummern und Live-Vorrat lesen, Abfrage 7 von 8 (nur SELECT). Je Vorgänger eine Zeile; erwartet:
-- treffer_frei 1 (sonst live schon gesperrt oder doppelt), tipp_gleich/weg_gleich/keine_fehlbilder true, in_aufgabe_vtest false.
-- vorrat_frei/vorrat_gesamt = Live-Vorrat der Etappe (Einheit, Lernkarte, Vorrat). Suche: Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), Lösung.
with p(bb, e, pool, l, y, mt, lo, mh, mw) as (values
('BB6-55', 65::bigint, 'uebung', 'sachkontext', 'zahl', '51ab745858014748cf252892d2d33c3f', '599.5', 'e97b3d3c0fff7dab1c8469367bcfe1cf', 'eeae255f6881a771b3d930aad32adc14'),
('BB6-56', null::bigint, 'uebung', 'bogenmass', 'zahl', '18877e3d9433a6266231f7bdf1335eb6', '280.7', '7036a41a01b4037faac0c4b6e40be13c', '8faf39e3fb5646b50438ebbee53b292e'),
('BB6-57', 94::bigint, 'uebung', 'zylinder_volumen', 'zahl', '952d3a34f0c2db8660de3d3527d181cd', '31.8', 'cd5e27465b67fca9000c011ce93cb1c7', '509531f936ea83c089d06d67202ce2c1'),
('BB6-58', 94::bigint, 'uebung', 'sach', 'zahl', '814edbe6c6f8290697f5e3b9493f3a4b', '11.7', '5b9b5f550ed17238119609790bbce296', '8d145b089b6a7d7345f3201b066e9959'),
('BB6-59', 65::bigint, 'uebung', 'kegel_mantel', 'zahl', '428eecbd5c0030d090764062149132c6', '613', '5ce818e6df317e7f91ae9d57d14e6202', 'bbec2f3d77a8bca78860928c4a1cbcc5'),
('BB6-60', 310::bigint, 'uebung', 'rotation', 'zahl', '4a27a05b7a37366d01cf0999921aef0d', '942', '7ed7e0b4b490e211413468c97eb15241', 'f923b830e80732d401154db799a20123'),
('BB6-61', null::bigint, 'uebung', 'gegenereignis', 'zahl', '5433ae271e0027d1a1aee0ab783983da', '0.558', 'e3dc5b366e82a3c3a8ab793a03a33f5b', 'f514cf907e150b331e5a9fd6d571ea2c'),
('BB6-62', 37::bigint, 'bonus', 'anwendung', 'zahl', '13982af55f78a67ff400080147c61805', '35', '7fdc60fb27a1601929be2e1fe80f479f', 'e4acf79ac0eb3ba304ca9939d52fced1'),
('BB6-63', 38::bigint, 'uebung', 'seite', 'zahl', 'edec72b1b32d2a3c21c3e8fc8bf938b1', '4.2', 'f5e266821eefbdd45fff4249a09b2103', '597ae7e15f9da73b99763612e1a2a3ce')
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
