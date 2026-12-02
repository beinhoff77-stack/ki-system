-- Bestands-Berichtigung 8: Kennnummern (und Einheit) lesen, Abfrage 6 von 16 (nur SELECT). Je Vorgänger eine Zeile: treffer (erwartet 1),
-- treffer_frei (erwartet 1; 0 = live schon gesperrt -> entfällt), kennnummer, einheit (für Teil b in kennnummern.json Feld einheiten eintragen),
-- tipp_gleich/weg_gleich (md5, true), keine_fehlbilder (true), in_aufgabe_vtest (false), eintrag für kennnummern.json.
-- Suche über Einheit (null = alle Einheiten des Themas th, schule.thema.schluessel), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), md5(Antworten), Lösung;
-- exakte Gleichheit prüft der Probelauf. (Zwei Themen haben wortgleiche Vorgänger: darum bei Einheit null der Themenschlüssel.)
with p(bb, e, th, pool, l, y, mt, ma, lo, mh, mw) as (values
('BB8-040', 17::bigint, 'funktionen.linear', 'uebung', 'bueschel', 'auswahl', 'c0fc8e4c6e9dae66ad0ccd1287adf1dd', 'e94d8889ab92ed2c3a0bf0406f77bae1', '0', '9953a6ec4cd81d71a1ea9b823bb95f6e', '08cb10bae62adbad1b20388f174d4137'),
('BB8-041', 19::bigint, 'funktionen.quadratisch', 'uebung', 'bestimmen', 'auswahl', 'aef8a425424a02d426168c5f82c8d6d4', '348d11475aff2906dd66888622579694', '2', 'd1831fc606f4230794624d309b5b104d', '3481f107a23eca15147ff23ee995ba40'),
('BB8-042', null::bigint, 'funktionen.scharen', 'uebung', 'bueschel', 'auswahl', 'c536788f3b1cd11fa61f639b40a22a23', 'a49eff3d69dace828039c369721aacba', '1', '9953a6ec4cd81d71a1ea9b823bb95f6e', '68d8db60ac22e9d3e4106148b65de104'),
('BB8-043', null::bigint, 'funktionen.scharen', 'uebung', 'bueschel', 'auswahl', 'c0fc8e4c6e9dae66ad0ccd1287adf1dd', 'e94d8889ab92ed2c3a0bf0406f77bae1', '0', '9953a6ec4cd81d71a1ea9b823bb95f6e', '08cb10bae62adbad1b20388f174d4137'),
('BB8-044', null::bigint, 'funktionen.transformation', 'uebung', 'punkte', 'auswahl', 'f37a28895eb132aabec9d72a27215b94', '25e2def4d74167d387d5e5f3a3d4cb59', '0', 'ea2553d3ee1dd8408a02e37d3e8b6157', '4f8a31a3a492d14513541aad9e334c56'),
('BB8-045', 47::bigint, 'geometrie.grundbegriffe', 'uebung', 'koordinaten', 'auswahl', 'd10e39f8d3a545e5d716cbee00e24f3b', '6f6fd269844abfa8b6b2b00388375064', '0', 'ad35849f5e0ca33eb97e543fd01c9f32', '076605a7f976b19bd7aa6ccd1a979a2e'),
('BB8-046', 47::bigint, 'geometrie.grundbegriffe', 'uebung', 'vierecke', 'auswahl', 'f6ae275a49198251396fd2c6e3cf745e', '973104747e2e891d39680c0e1cd57268', '1', '53f090ac04c2ebcb32380f5f44b46cc9', '25d35c9e7b5a955a3d36b853e8e008bd'),
('BB8-047', 47::bigint, 'geometrie.grundbegriffe', 'uebung', 'verstehen', 'auswahl', '206e1c421c30080c63593282883b0814', '5881841eed38ae42caaeb2309ddc4b97', '2', '478fda1a3e00ab55444c92d222870ee0', '46fcbf93c9d3c3e9a5e41d903fec8f52')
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
