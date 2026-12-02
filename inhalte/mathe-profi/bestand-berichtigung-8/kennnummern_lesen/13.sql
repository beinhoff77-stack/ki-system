-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 13 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-094', null::bigint, 'sonder.optimierung', 'uebung', 'optimum', 'auswahl', 'eb1b7903e35d1f1dc2c3a5502daf7c02', 'b373a237cd372d2167c25052254a38ca', '1', '51557a2df1159efd09bae7812b04f7d2', 'bf8a915f92347cff19a01b25785387ec'),
('BB8-095', null::bigint, 'sonder.optimierung', 'uebung', 'optimum', 'auswahl', '48bc551e9e4a1078401dde51f497c9a5', '03bd0650081e8cec66bcc1a360fc0ce2', '2', '51557a2df1159efd09bae7812b04f7d2', '41cb8827c3612d189d6d3cbaa3272cce'),
('BB8-096', null::bigint, 'stochastik.bedingt', 'uebung', 'verstehen', 'auswahl', '13b4e171c1369b4cf8ccc6fb4a4896a2', 'c59e2da3926e432a28392d78859bcb9a', '0', 'd034b49378c27ce144a7dacd18f78fc6', '7caef18dcd5e6e88f90103f2ca661e27'),
('BB8-097', 53::bigint, 'stochastik.kombinatorik', 'uebung', 'verstehen', 'auswahl', '24430dc2a73ec7e731709c59092507ad', '3dfbe4d5d86a4bd413e38c295a041d06', '1', '0cc233cb7d6df27c2a335b810c69e33b', '2469489707cf7800c624d8a80a40ab56'),
('BB8-098', 66::bigint, 'stochastik.mehrstufig', 'uebung', 'verstehen', 'auswahl', 'b57a5cd4d4feb82f1d778722046fde8d', 'c00dd6d54a962354fee2ca30093b8796', '2', '1b44fa9ddce9653b69c15d7fb43686b3', '8458fcf855dc0aeecf5388994c919e41'),
('BB8-099', 32::bigint, 'stochastik.simulation', 'uebung', 'regel', 'auswahl', '1ff52a61c04327b31e32f20c6615f0e9', 'ddf5662f7d37d3ee031fd082a9b8dc42', '3', '8cc75afe4f438d5f62894105f5a64520', 'ff32bd1e2f1a7facca99ccd73225bf1e'),
('BB8-100', 59::bigint, 'terme.aufstellen', 'uebung', 'muster', 'auswahl', '7781b4ce6741f6e99e2d906b136e77bb', '9cc7fe6df8f0cce6209d20c78c176caf', '2', '6fe6c93f826db4da3eb15990f279d33c', '33275107ab46e6f5c6ffdb3b2998526a'),
('BB8-101', 34::bigint, 'terme.bruchterme', 'uebung', 'erweitern', 'auswahl', 'f5d64bbad6ab4e042a7588a597eb01a7', '26cf50386dae95024f22b356c3010c50', '0', 'ebc0be4b3445a0d63c4eb57c05cc04f8', '7d014570aeeb8854dc413d52e99f97b7')
), t as (
  select p.bb, x.id, x.einheit_id, x.freigegeben, md5(coalesce(x.tipp, '')) = p.mh as tipp_gleich, md5(coalesce(x.loesungsweg, '')) = p.mw as weg_gleich,
         not exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as keine_fb,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as in_vtest
    from p join schule.aufgabe x on (x.einheit_id = p.e or p.e is null and x.einheit_id in (select ee.id from schule.einheit ee join schule.thema h on h.id = ee.thema_id
           where h.schluessel = p.th)) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and md5(x.antworten::text) = p.ma and x.loesung->>'index' = p.lo
)
select p.bb, count(t.id) as treffer, count(t.id) filter (where t.freigegeben) as treffer_frei, min(t.id) filter (where t.freigegeben) as kennnummer,
       min(t.einheit_id) as einheit, bool_and(t.tipp_gleich) as tipp_gleich, bool_and(t.weg_gleich) as weg_gleich, bool_and(t.keine_fb) as keine_fehlbilder,
       bool_or(t.in_vtest) as in_aufgabe_vtest,
       format('"%s": %s,', p.bb, coalesce(case when count(t.id) filter (where t.freigegeben) = 1 then (min(t.id) filter (where t.freigegeben))::text end, 'null')) as eintrag
  from p left join t on t.bb = p.bb group by p.bb order by p.bb collate "C";
