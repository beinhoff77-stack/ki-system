-- Abgleich Register <-> Datenbank im Server (Werkstatt 1295/1297). NUR SELECT. Datei inhalte/aufgabenpruefung/register-hashes.txt vorher per
-- net.http_get holen; die id der Antwort (net._http_response) in die LETZTE Zeile. Zeile der Datei: h12 TAB thema TAB quelle TAB frage-hash12.
-- Ergebnis eine Zeile (kompakt, Leerzeichen trennt Einträge): j = Themen mit Abweichung „thema:register,db,db_frei,gemeinsam,nur_db,nur_db_frei,
-- nur_register“; q = Themen ohne Abweichung; g = Summen in derselben Reihenfolge; a = nur_db_frei nach „einheit_id,pool,einheit_status,platzband,k,n“
-- (Platzband aus reihenfolge: neg = vtest Korrektur/Sicherung, <1k = Themen-Import, 1k-80k = Vorrats-Runden, 80k = vtest-Test, 90k+ =
-- Berichtigungen; k = 1: Frage+Antworten stehen im Register, nur Lösung/Tipp/Weg anders), die 40 größten Gruppen.
-- Lesbar machen: Ergebniszeile in eine Datei, dann python3 -I tools/aufgaben_register.py --server-ergebnis DATEI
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
rn as (select h, t, count(*) n from reg group by h, t),
rf as (select distinct t, fa from reg),
dm as (
  select d.*, row_number() over (partition by d.t, d.h order by d.fr desc, d.id) <= coalesce(rn.n, 0) m, rf.t is not null k
  from db d left join rn on rn.t = d.t and rn.h = d.h left join rf on rf.t = d.t and rf.fa = d.fa),
dn as (select t, h, count(*) n from db group by t, h),
th as (
  select t, sum(rg)::int rg, sum(d)::int d, sum(df)::int df, sum(ge)::int ge, sum(nd)::int nd, sum(ndf)::int ndf, sum(nr)::int nr from (
    select t, 0 rg, 1 d, fr::int df, m::int ge, (not m)::int nd, (fr and not m)::int ndf, 0 nr from dm
    union all select rn.t, rn.n, 0, 0, 0, 0, 0, greatest(rn.n - coalesce(dn.n, 0), 0) from rn left join dn using (t, h)) u group by t),
ag as (
  select e, pool, es, case when r < 0 then 'neg' when r < 1000 then '<1k' when r < 80000 then '1k-80k' when r < 90000 then '80k' else '90k+' end b,
         k::int k, count(*) n
  from dm where fr and not m group by 1, 2, 3, 4, 5 order by n desc limit 40)
select jsonb_build_object(
  'j', (select string_agg(t || ':' || concat_ws(',', rg, d, df, ge, nd, ndf, nr), ' ' order by t) from th where nd > 0 or nr > 0 or rg <> d),
  'q', (select string_agg(t, ' ' order by t) from th where nd = 0 and nr = 0 and rg = d),
  'g', (select concat_ws(',', sum(rg), sum(d), sum(df), sum(ge), sum(nd), sum(ndf), sum(nr)) from th),
  'a', (select string_agg(concat_ws(',', e, pool, es, b, k, n), ' ' order by n desc) from ag))
) as z
from (select 0::bigint as id) p; -- <- id der Antwort aus net.http_get
