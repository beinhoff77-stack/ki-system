-- EE1 / Würfelnetze (Entscheidung Nutzer: sperren, eigene Etappe später): Kennnummer, Freigabe und Live-Vorrat je Pool der Etappe netz. Nur SELECT.
-- Je Aufgabe: treffer (Fassungen mit diesem Inhalt), treffer_frei (erwartet 1; 0 = schon gesperrt), kennnummer, einheit, vorrat, vorrat_frei (freigegeben in
-- Einheit/Lernkarte/Vorrat), in_aufgabe_vtest. Unten je Vorrat: freigegeben vorher und nach dem Sperren (Mindestzahl Übung 6, Sicherung 5, Korrektur 2, Test 1).
with p(nr, pool, l, y, mt, ma, lo) as (values
('#47', 'uebung', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', 'ea7c9c1dab20d9d5abb99a7affab142e', '0'),
('#49', 'uebung', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', 'd2e02bd5685aaf74d66bdaf5b8e36732', '1'),
('#51', 'uebung', 'netz', 'auswahl', '48bb18ca9854d27c64009adc95455ee7', '8c6278fea37e34e7693ee29b6bca1b1a', '0'),
('#52', 'uebung', 'netz', 'zahl', '022411190f0ea0d748bde2df97fa3f3d', null, '5'),
('#55', 'uebung', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', 'f55cdf98c72d06846a0d0dbcce0bf7e8', '2'),
('#58', 'korrektur', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', '5d39e5434fc45ff090c7b5e7fa66464c', '1'),
('#70', 'uebung', 'netz', 'auswahl', 'c39887df84811da43db71a59805ed1c9', 'ea7c9c1dab20d9d5abb99a7affab142e', '3'),
('#74', 'uebung', 'netz', 'zahl', '48e6e264da1d1e9dd4be5a99dbd0ba47', null, '4')
), t as (
  select p.nr, x.id, x.einheit_id, x.pool, x.freigegeben, exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) vt
    from p join schule.aufgabe x on x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y and md5(x.frage->>'text') = p.mt
     and (case when p.ma is null then x.antworten is null else md5(x.antworten::text) = p.ma end) and coalesce(x.loesung->>'index', x.loesung->>'wert') = p.lo
), je as (
  select p.nr, min(p.pool) pool, count(t.id) treffer, count(t.id) filter (where t.freigegeben) treffer_frei,
         coalesce(min(t.id) filter (where t.freigegeben), min(t.id)) kennnummer, min(t.einheit_id) einheit, bool_or(t.vt) in_aufgabe_vtest
    from p left join t on t.nr = p.nr group by p.nr
)
select je.*, (select count(*) from schule.aufgabe a where a.einheit_id = je.einheit and a.variante_gruppe = 'netz' and a.pool = je.pool and a.freigegeben) vorrat_frei,
       (select count(*) filter (where x.treffer_frei = 1) from je x where x.pool = je.pool) zu_sperren_im_vorrat
  from je order by je.nr;
