-- H3-T2: Sicherung 2 (Vorzustand ALLER Zeilen, die das ETAPPE-Paket je Einheit ändert oder neu anlegt) - reine SELECT-Abfrage (nichts wird geschrieben).
-- Ergebnis: genau 2 Zeilen (Einheit 19 = Teil st "strecken", Einheit 67 = Teil er "einheitsrate"), je Zeile EIN JSON (Spalte sicherung) mit Zeitpunkt, je Tabelle Zeilen, Anzahl und md5.
-- Was ETAPPE je Einheit ändert (aus dem Pakettext, h3_luecken_t2{er,st}_etappe_einspielen.sql; die Auslöser auf diesen Tabellen schreiben nirgends):
--   schule.einheit            1 Zeile (status geprueft -> freigegeben, inhalt, schema/Version unverändert)         -> ganze Zeile gesichert
--   schule.aufgabe            alle Aufgaben der Etappe (variante_gruppe oder teilfaehigkeit = Lernziel): freigegeben = true -> ganze Zeilen gesichert
--   schule.etappe_text        1 Zeile NEU (thema, Lernziel); gesichert wird der Bestand des Themas, die neue Zeile steht unter "fehlt_vorher"
--   schule.reise_stadt        Städte art = etappe des Landes mit reihenfolge >= Platz werden um 1 verschoben, 1 Zeile NEU (Bayamo bzw. Kirkuk) -> alle Zeilen des Landes gesichert, die neue Zeile unter "fehlt_vorher"
--   schule.aufgabe_nicht_schwer  Zeilen NEU (er 2, st 1; Schlüssel H3T2..) -> Bestand zu den Aufgaben gesichert (soll 0 sein), neue Zeilen unter "fehlt_vorher"
--   Nebenwirkung, nicht rücknehmbar: die Folge schule.reise_stadt_id_seq wird beim Einfügen weitergezählt (letzter Wert hier festgehalten).
-- NICHT durch ETAPPE geändert, aber nach dem Sichtbar-Schalten durch Lesen entstehend: schule.lernziel_stand (Zeile je Kind und neuer Etappe, offen). Die Rücknahme entfernt nur unberührte offene Zeilen der neuen Etappe;
--   "kinderzeilen_vorher" hält die Zahl der Zeilen zur Einheit fest (Vergleich nach einer Rücknahme).
-- Die Sicherung enthält Aufgabeninhalt: NICHT ins öffentliche Repository, privat ablegen. Zeilen NICHT umformatieren; md5 je Tabelle gilt für den Text von zeilen (jsonb, Schlüssel sortiert).
with cfg(einheit_id, thema_id, land_id, lz) as (values (67::bigint, 26::bigint, 15::bigint, 'einheitsrate'::text), (19, 35, 44, 'strecken')),
e as (select c.*, to_jsonb(x) zeile from cfg c join schule.einheit x on x.id = c.einheit_id),
au as (select c.einheit_id, coalesce(jsonb_agg(to_jsonb(a) order by a.id), '[]') zeilen, count(*) n
         from cfg c left join schule.aufgabe a on a.einheit_id = c.einheit_id and (a.variante_gruppe = c.lz or a.teilfaehigkeit = c.lz) group by c.einheit_id),
et as (select c.einheit_id, coalesce(jsonb_agg(to_jsonb(t) order by t.lernziel) filter (where t.thema_id is not null), '[]') zeilen, count(t.thema_id) n,
              count(t.thema_id) filter (where t.lernziel = c.lz) schon_da
         from cfg c left join schule.etappe_text t on t.thema_id = c.thema_id group by c.einheit_id, c.lz),
rs as (select c.einheit_id, coalesce(jsonb_agg(to_jsonb(s) order by s.id) filter (where s.id is not null), '[]') zeilen, count(s.id) n,
              count(s.id) filter (where s.art = 'etappe' and s.lernziel = c.lz) schon_da
         from cfg c left join schule.reise_stadt s on s.land_id = c.land_id group by c.einheit_id, c.lz),
ns as (select c.einheit_id, coalesce(jsonb_agg(to_jsonb(n) order by n.aufgabe_id, n.schluessel) filter (where n.aufgabe_id is not null), '[]') zeilen, count(n.aufgabe_id) n
         from cfg c left join schule.aufgabe a on a.einheit_id = c.einheit_id and (a.variante_gruppe = c.lz or a.teilfaehigkeit = c.lz)
              left join schule.aufgabe_nicht_schwer n on n.aufgabe_id = a.id group by c.einheit_id),
lz as (select c.einheit_id, count(s.lernender_id) n, count(s.lernender_id) filter (where s.lernziel = c.lz) davon_neu
         from cfg c left join schule.lernziel_stand s on s.einheit_id = c.einheit_id group by c.einheit_id, c.lz)
select e.einheit_id,
  jsonb_build_object(
    'abgefragt_am', now(), 'einheit_id', e.einheit_id, 'etappe', e.lz,
    'tabellen', jsonb_build_object(
       'einheit',               jsonb_build_object('zeilen', jsonb_build_array(e.zeile), 'n', 1, 'md5', md5(jsonb_build_array(e.zeile)::text)),
       'aufgabe',               jsonb_build_object('zeilen', au.zeilen, 'n', au.n, 'md5', md5(au.zeilen::text)),
       'etappe_text',           jsonb_build_object('zeilen', et.zeilen, 'n', et.n, 'md5', md5(et.zeilen::text)),
       'reise_stadt',           jsonb_build_object('zeilen', rs.zeilen, 'n', rs.n, 'md5', md5(rs.zeilen::text)),
       'aufgabe_nicht_schwer',  jsonb_build_object('zeilen', ns.zeilen, 'n', ns.n, 'md5', md5(ns.zeilen::text))),
    'fehlt_vorher', jsonb_build_object(   -- Zeilen, die ETAPPE neu anlegt; bei einer Rücknahme wieder zu LÖSCHEN (die Rücknahme-Pakete tun das; hier zur Kontrolle: Soll je Wert 0 vorher)
       'etappe_text',           jsonb_build_object('thema_id', e.thema_id, 'lernziel', e.lz, 'schon_vorhanden', et.schon_da),
       'reise_stadt',           jsonb_build_object('land_id', e.land_id, 'art', 'etappe', 'lernziel', e.lz, 'schon_vorhanden', rs.schon_da, 'reihenfolgen_des_landes_art_etappe',
                                  (select coalesce(jsonb_agg(jsonb_build_object('id', s.id, 'reihenfolge', s.reihenfolge) order by s.reihenfolge, s.id), '[]') from schule.reise_stadt s where s.land_id = e.land_id and s.art = 'etappe')),
       'aufgabe_nicht_schwer',  jsonb_build_object('schon_vorhanden', ns.n),
       'lernziel_stand',        jsonb_build_object('hinweis', 'entsteht erst beim Lesen durch ein Kind; Rücknahme entfernt nur unberührte offene Zeilen', 'kinderzeilen_vorher', lz.n, 'davon_neue_etappe', lz.davon_neu)),
    'folge', jsonb_build_object('reise_stadt_id_seq_last_value', (select last_value from schule.reise_stadt_id_seq), 'hinweis', 'wird durch den Insert weitergezählt, nicht rücknehmbar, ohne Wirkung')
  ) as sicherung
  from e join au using (einheit_id) join et using (einheit_id) join rs using (einheit_id) join ns using (einheit_id) join lz using (einheit_id)
 order by e.einheit_id;
-- SOLL (vor ETAPPE): 2 Zeilen; Einheit 67: aufgabe n 37, einheit status freigegeben; Einheit 19: aufgabe n 30; je Einheit etappe_text schon_vorhanden 0, reise_stadt schon_vorhanden 0, aufgabe_nicht_schwer n 0, alle freigegeben der Aufgaben false.
-- Einmal lesend ausgeführt am 16.12.2026 23:19 UTC (Inhalt nicht abgelegt): Einheit 19: Sicherungs-JSON 39253 Bytes (Schlüssel sortiert, UTF-8), md5 083d4886ec4c0dd1c2a824a04aabf00c; je Tabelle n/md5: aufgabe 30/23b8061b..., einheit 1/e01ecc7e..., etappe_text 9/49be2293..., reise_stadt 9/56a62c86..., aufgabe_nicht_schwer 0/d7517139...
--   Einheit 67: 38888 Bytes, md5 3e886e56568846aeb1a0cabebf7e976b; aufgabe 37/c8fa796d..., einheit 1/6690d4b4..., etappe_text 6/a8b78703..., reise_stadt 9/4edeed67..., aufgabe_nicht_schwer 0/d7517139...
--   Alle Aufgaben der Etappen freigegeben = false, etappe_text und reise_stadt der neuen Etappen noch nicht vorhanden, folge reise_stadt_id_seq = 12472.
