CREATE OR REPLACE FUNCTION schule.schuljahr_fluege(p_l bigint)
 RETURNS TABLE(klasse integer, thema_id bigint, pflicht boolean, eingeplant boolean, stufe text, etappen integer, gelandet integer, fertig boolean, etappen_pflicht integer, gelandet_pflicht integer, kuer integer, gelandet_kuer integer)
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with k as (select l.id, coalesce(l.schulart, 'gym_by') sa, l.klasse kl, schule.kind_gruppe(l.id) gr from schule.lernender l where l.id = p_l),
  t as (
    select t.id, k.sa, k.gr, (j.jg + case when k.sa = 'ib_myp' then 5 else 0 end) klasse, ein.id e,
           array(select x->>'lernziel' from jsonb_array_elements(coalesce(ein.inhalt->'etappen', '[]'::jsonb)) x) lz_alle,
           (k.sa = 'ib_myp' or exists (select 1 from (select z0.eintrag_id from schule.zuordnung z0 where z0.thema_id = t.id offset 0) z
                                         join schule.eintrag e on e.id = z.eintrag_id join schule.quelle ql on ql.id = e.quelle_id
                                        where ql.aktiv and ql.rolle = 'basis' and not coalesce(e.archiviert, false) and ql.schulart = k.sa)) pfl_sa,
           coalesce(k.gr = any(t.zusatz), false) zus
      from k cross join schule.thema t
      cross join lateral (select (schule.thema_jahrgang(t.id)->>k.sa)::int jg) j
      join schule.einheit ein on ein.id = schule.thema_einheit(t.id)
     where t.fach = 'Mathematik' and j.jg is not null
       and (j.jg + case when k.sa = 'ib_myp' then 5 else 0 end) between greatest(k.kl - 1, 5) and least(k.kl + 1, 10))
  select t.klasse, t.id, t.pfl_sa and not t.zus, coalesce((s.st->>'zusatz_eingeplant')::boolean, false), s.st->>'stufe', n.n,
         case when f.fertig then n.n else least(n.n, coalesce((s.st->>'gelandet')::int, 0)) end,
         f.fertig,
         cardinality(p.pf), case when f.fertig then cardinality(p.pf) else g.pf end,
         cardinality(t.lz_alle) - cardinality(p.pf), case when f.fertig then cardinality(t.lz_alle) - cardinality(p.pf) else g.kuer end
    from t cross join lateral (select schule.thema_stufe(p_l, t.id) st offset 0) s
    cross join lateral (select coalesce(nullif(cardinality(t.lz_alle), 0), nullif((s.st->>'etappen')::int, 0), 1) n) n
    cross join lateral (select coalesce(s.st->>'stufe' in ('komplett', 'wiederholung'), false) fertig) f
    cross join lateral (select schule.stufe_etappen(p_l, t.e) pf) p
    cross join lateral (select count(*) filter (where ks.lernziel = any(p.pf))::int pf, count(*) filter (where not (ks.lernziel = any(p.pf)))::int kuer
                          from schule.karte_stand ks where ks.lernender_id = p_l and ks.einheit_id = t.e and ks.sitzt and ks.lernziel = any(t.lz_alle)) g;
$function$
