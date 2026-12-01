-- Bestands-Berichtigung 7: Vorgänger lesen, Abfrage 4 von 5 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1), kennnummer,
-- kn_gleich (= vom Projektleiter genannte id, sonst null), einheit, freigegeben (true), tipp_gleich/weg_gleich (md5, true), fehlbilder (Zahl), vorrat,
-- in_aufgabe_vtest (false), platz. Suche über Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung.
-- BB7-11 (live 30971): md5 des ALTEN Fragetexts (die Altfassung steht nicht im Repo).
with p(bb, kn, e, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB7-V2', null::bigint, 52::bigint, 'uebung', 'quader', 'zahl', '9033c67a5c780572f27ea430c29ad601', null, '72', 'b0c8435b3ca091c5089443d66d9f6e17', 'a67c8d3aee48a1defbd328684c664ebc')
), t as (
  select p.bb, x.id, x.einheit_id, x.freigegeben, x.reihenfolge, md5(coalesce(x.tipp, '')) = p.mh as tipp_gleich, md5(coalesce(x.loesungsweg, '')) = p.mw as weg_gleich,
         (select count(*) from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as fbs,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as in_vtest
    from p join schule.aufgabe x on (p.e is null or x.einheit_id = p.e) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and (case when p.ma is null then x.antworten is null else md5(x.antworten::text) = p.ma end)
     and (p.lo is null or coalesce(x.loesung->>'index', x.loesung->>'wert', x.loesung->>'werte') = p.lo)
)
select p.bb, count(t.id) as treffer, min(t.id) as kennnummer, case when p.kn is null then null else min(t.id) = p.kn end as kn_gleich,
       min(t.einheit_id) as einheit, bool_and(t.freigegeben) as freigegeben, bool_and(t.tipp_gleich) as tipp_gleich, bool_and(t.weg_gleich) as weg_gleich,
       max(t.fbs) as fehlbilder, min(p.pool) as vorrat, bool_or(t.in_vtest) as in_aufgabe_vtest, min(t.reihenfolge) as platz
  from p left join t on t.bb = p.bb group by p.bb, p.kn order by p.bb collate "C";
