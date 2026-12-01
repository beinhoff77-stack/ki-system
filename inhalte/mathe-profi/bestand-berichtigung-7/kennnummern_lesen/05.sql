-- Bestands-Berichtigung 7: Vorrat und Plätze lesen (nur SELECT). Teil 1: freigegebene Aufgaben und Lernkarten-Regeln je betroffener Etappe/Vorrat
-- (Würfelnetze 28/netz; Verschiebung 52/quader und 95/quader, 95/rueckwaerts; Kreis 29/zusammengesetzt). Teil 2: je betroffener Einheit Status,
-- höchster Platz unter 90 000 und belegte Plätze ab 90 000 (Anzahl, höchster) – für die Platzvergabe; Einheit von gleichungen.formeln.
select 'vorrat' as art, e.e::text as einheit, e.l as lernkarte, pl.pool,
       (select count(*) from schule.aufgabe x where x.einheit_id = e.e and x.variante_gruppe = e.l and x.pool = pl.pool and x.freigegeben)::text as frei,
       (select count(*) from schule.aufgabe x where x.einheit_id = e.e and x.variante_gruppe = e.l and x.pool = pl.pool and x.freigegeben and x.stufe = 3)::text as frei_s3,
       concat_ws(';', schule.karte_ziel(e.e, e.l)::text, schule.karte_typen_noetig(e.e, e.l)::text, schule.karte_schwer_noetig(e.e, e.l)::text,
                 schule.karte_anwenden_noetig(e.e, e.l)::text) as karte
  from (values (28::bigint, 'netz'), (52, 'quader'), (95, 'quader'), (95, 'rueckwaerts'), (29, 'zusammengesetzt')) e(e, l),
       (values ('uebung'), ('korrektur'), ('sicherung'), ('test'), ('bonus')) pl(pool)
union all
select 'einheit', x.id::text, th.schluessel, x.status,
       (select max(a.reihenfolge) from schule.aufgabe a where a.einheit_id = x.id and a.reihenfolge < 90000)::text,
       (select count(*) from schule.aufgabe a where a.einheit_id = x.id and a.reihenfolge >= 90000)::text,
       (select max(a.reihenfolge) from schule.aufgabe a where a.einheit_id = x.id)::text
  from schule.einheit x join schule.thema th on th.id = x.thema_id
 where x.id in (7, 19, 28, 29, 52, 86, 94, 95) or (th.schluessel = 'gleichungen.formeln' and x.status <> 'ersetzt')
 order by 1, 2, 3, 4;
