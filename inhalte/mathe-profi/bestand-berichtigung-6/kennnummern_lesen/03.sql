-- Bestands-Berichtigung 6: Kennnummern und Live-Vorrat lesen, Abfrage 3 von 8 (nur SELECT). Je Vorgänger eine Zeile; erwartet:
-- treffer_frei 1 (sonst live schon gesperrt oder doppelt), tipp_gleich/weg_gleich/keine_fehlbilder true, in_aufgabe_vtest false.
-- vorrat_frei/vorrat_gesamt = Live-Vorrat der Etappe (Einheit, Lernkarte, Vorrat). Suche: Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), Lösung.
with p(bb, e, pool, l, y, mt, lo, mh, mw) as (values
('BB6-19', 65::bigint, 'uebung', 'kegel_mantel', 'zahl', '62c241cdd8d14c5faa9e1342ea36fd8a', '549.8', '973294bf18eae3cd064b1188094f4e24', '1ff2a7657980db0d8a61058ae5a2974d'),
('BB6-20', 65::bigint, 'uebung', 'kegel_mantel', 'zahl', '32d1ec5171bfb52ac9ef3ca09fe866f7', '2261.9', '973294bf18eae3cd064b1188094f4e24', '0fabf56d77ab3540c4a971cc223a2c0e'),
('BB6-21', 65::bigint, 'uebung', 'kegel_mantel', 'zahl', '8979cad02973dfbab48d8f210990c49e', '1822.1', '973294bf18eae3cd064b1188094f4e24', 'b98dd9d3cc509b3cfcb5bfc1336a834b'),
('BB6-22', 65::bigint, 'uebung', 'kegel_mantel', 'zahl', '8eff48f4ca19dda5fe35399e799e32b5', '703.7', 'c6e5aa9ee2e24f3b6e31d168c3049d5a', 'ac01017536e9f2c2f0e462d301db4e2c'),
('BB6-23', 65::bigint, 'uebung', 'kegel_mantel', 'zahl', '7b8c3c90b8ddb9769232d1b4c8ececb5', '1885', 'c6e5aa9ee2e24f3b6e31d168c3049d5a', '97eac0a3e79ebae8a41b4e0834b9be1d'),
('BB6-24', 65::bigint, 'test', 'kegel_mantel', 'zahl', '0974fb12e91a4fbb6e6a7c9922ac2496', '816.8', 'd41d8cd98f00b204e9800998ecf8427e', '01104e31ecda75bcc0e2ce4dfeca38a5'),
('BB6-25', 65::bigint, 'korrektur', 'kegel_mantel', 'zahl', '5d5489fca0c87490e8f62ba38a7becea', '3298.7', 'd41d8cd98f00b204e9800998ecf8427e', '0f2f1dc3cf23a86a1352635c288bbd29'),
('BB6-26', 65::bigint, 'korrektur', 'kegel_mantel', 'zahl', 'bd3678a1bd10c05767a6acdb989c28db', '1960.4', 'd41d8cd98f00b204e9800998ecf8427e', '01cdfc6fc9958e5143bb669627286a93'),
('BB6-27', 65::bigint, 'korrektur', 'kegel_mantel', 'zahl', '0da75b0d1a3df514611fc32df462746b', '490.1', 'd41d8cd98f00b204e9800998ecf8427e', 'cb6fee71c2da00309b0ab21de4d057f7')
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
