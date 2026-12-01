-- Freigabe-Stand je Datenbank-Zeile (Werkstatt 1295/1297, Korrektur 1304). NUR SELECT. Vorher register-hashes.txt per net.http_get holen.
-- Zuordnung: Thema (Teil-Themen beim Stamm, Expedition x:) + Hash (12) + Lernkarte + Pool. Zurück kommen NUR Abweichungen vom Normalfall
-- „Register-Gruppe genau eine Aufgabe, genau eine Datenbank-Zeile, freigegeben“:
--   m = Zeile zu einer Register-Gruppe, aber gesperrt oder mehrfach   v = Inhalt im Register, aber andere Lernkarte/Pool
--   d = reine Datenbank-Zeile (Inhalt im Register unbekannt)            f = Register-Gruppe ohne passende Zeile (fehlt live)
-- Ergebnis eine Zeile: s = Stand, n = Zahl je Art (ganze Auswahl), o = offset, z = Zeilen mit „;“ getrennt, „#thema“ leitet ein Thema ein;
-- m/v/d: art,id,einheit,status(f/g/e/-),pool(u/t/k/s/b/x),lernkarte,reihenfolge,hash32,frei(1/0)  f: f,,,,pool,lernkarte,anzahl_register,hash12,
-- Letzte Zeile: id der net.http_get-Antwort, Arten (Vorgabe 'mvf'; 'd' getrennt), offset, Zeilen je Seite (120 hält die Seite unter ~9 kB).
select (
with reg as (
  select split_part(l, E'\t', 1) h, split_part(l, E'\t', 2) t, split_part(l, E'\t', 5) lz, split_part(l, E'\t', 6) p
  from net._http_response r, regexp_split_to_table(r.content, E'\n') l where r.id = q.id and l <> ''),
db as (
  select coalesce('x:' || x.schluessel, st.schluessel, th.schluessel, 'id:' || a.thema_id) t, a.id, a.einheit_id e, coalesce(left(e.status, 1), '-') es,
         a.pool, coalesce(a.variante_gruppe, '') l, a.reihenfolge r, a.freigegeben fr,
         md5(coalesce(a.frage::text, '') || chr(31) || coalesce(a.antworten::text, '') || chr(31) || coalesce(a.loesung::text, '') || chr(31)
           || coalesce(a.tipp, '') || chr(31) || coalesce(a.loesungsweg, '')) h
  from schule.aufgabe a left join schule.einheit e on e.id = a.einheit_id
  left join schule.thema th on th.id = coalesce(e.thema_id, a.thema_id) left join schule.thema st on st.id = th.teil_stamm
  left join schule.expedition x on x.id = a.expedition_id
  where a.expedition_id is not null or e.status is distinct from 'ersetzt'),
rg as (select t, h, lz, p, count(*) n from reg group by 1, 2, 3, 4),
rth as (select distinct t, h from reg),
dg as (select t, left(h, 12) h, l, pool, count(*) n from db group by 1, 2, 3, 4),
x as (
  select case when rg.t is not null then case when rg.n = 1 and dg.n = 1 and d.fr then null else 'm' end
              when rth.t is not null then 'v' else 'd' end k, d.t, d.id::text o,
         concat_ws(',', d.id, coalesce(d.e::text, ''), d.es, translate(left(d.pool, 1), 'e', 'x'), d.l, coalesce(d.r::text, ''), d.h, d.fr::int) z
  from db d left join rg on rg.t = d.t and rg.h = left(d.h, 12) and rg.lz = d.l and rg.p = d.pool
  left join rth on rth.t = d.t and rth.h = left(d.h, 12)
  join dg on dg.t = d.t and dg.h = left(d.h, 12) and dg.l = d.l and dg.pool = d.pool
  union all
  select 'f', rg.t, rg.h, concat_ws(',', '', '', '', translate(left(rg.p, 1), 'e', 'x'), rg.lz, rg.n, rg.h, '')
  from rg left join dg on dg.t = rg.t and dg.h = rg.h and dg.l = rg.lz and dg.pool = rg.p where dg.t is null),
y as (select *, row_number() over (order by t, k, o) rn from x where k is not null and strpos(q.arten, k) > 0)
select jsonb_build_object('s', now()::timestamp(0), 'o', q.o,
  'n', (select jsonb_object_agg(k, c) from (select k, count(*) c from x where k is not null group by k) c),
  'z', (select string_agg(case when t is distinct from vt then '#' || t || ';' else '' end || k || ',' || z, ';' order by rn)
        from (select *, lag(t) over (order by rn) vt from y where rn > q.o and rn <= q.o + q.n) s))
) as z
from (select 0::bigint as id, 'mvf'::text as arten, 0 as o, 120 as n) q; -- <- id, Arten, offset, Zeilen je Seite
