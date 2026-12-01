-- Zweite Abfrage zu tools/aufgaben_register_abgleich_server.sql: ids der freigegebenen Aufgaben eines Themas, die das Register nicht kennt
-- (nur_db_frei), seitenweise je 300. In der LETZTEN Zeile: id der net.http_get-Antwort, Thema (Teil-Themen beim Stammthema, Expedition x:…), Seite
-- (offset 0, 300, 600 …). Ergebnis eine Zeile: Liste [id, einheit_id, pool, reihenfolge, k] (k = 1: Frage+Antworten im Register bekannt).
select (
with reg as (
  select split_part(l, E'\t', 1) h, split_part(l, E'\t', 2) t, split_part(l, E'\t', 4) fa
  from net._http_response r, regexp_split_to_table(r.content, E'\n') l where r.id = p.id and l <> ''),
db as (
  select coalesce('x:' || x.schluessel, st.schluessel, th.schluessel, 'id:' || a.thema_id) t, a.id, a.einheit_id e, a.pool, a.freigegeben fr,
         e.status es, a.reihenfolge r,
         left(md5(coalesce(a.frage::text, '') || chr(31) || coalesce(a.antworten::text, '') || chr(31) || coalesce(a.loesung::text, '') || chr(31)
           || coalesce(a.tipp, '') || chr(31) || coalesce(a.loesungsweg, '')), 12) h,
         left(md5(coalesce(a.frage::text, '') || chr(31) || coalesce(a.antworten::text, '')), 12) fa
  from schule.aufgabe a left join schule.einheit e on e.id = a.einheit_id
  left join schule.thema th on th.id = coalesce(e.thema_id, a.thema_id) left join schule.thema st on st.id = th.teil_stamm
  left join schule.expedition x on x.id = a.expedition_id
  where a.expedition_id is not null or e.status is distinct from 'ersetzt'),
rn as (select h, t, count(*) n from reg where t = p.t group by h, t),
rf as (select distinct t, fa from reg where t = p.t),
dm as (
  select d.*, row_number() over (partition by d.h order by d.fr desc, d.id) <= coalesce(rn.n, 0) m, rf.t is not null k
  from db d left join rn on rn.h = d.h left join rf on rf.fa = d.fa where d.t = p.t)
select jsonb_agg(jsonb_build_array(id, e, pool, r, k::int) order by id) from (
  select * from dm where fr and not m order by id limit 300 offset p.o) s
) as z
from (select 0::bigint as id, 'funktionen.linear'::text as t, 0 as o) p; -- <- id, Thema, offset
