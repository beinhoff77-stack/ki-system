CREATE OR REPLACE FUNCTION schule.schuljahr_stand(p_l bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with l as (select coalesce(l.schulart, 'gym_by') sa, l.klasse kl from schule.lernender l where l.id = p_l),
  x as materialized (select * from schule.schuljahr_fluege_alle(p_l, false)),
  s as (select v.sa, v.o, schule.schuljahr_gruppe(p_l, v.sa) gr from (values ('gym_by', 1), ('rs_by', 2), ('ib_myp', 3)) v(sa, o)),
  kl as (select 'neu' art, s.sa, c.klasse from s cross join lateral (
           select generate_series(case when s.sa = 'ib_myp' then 6 else 5 end, 10) klasse
           union select x.klasse from x where x.schulart = s.sa) c
         union all   -- Feld klassen: eigene Schulart, −1/Haupt/+1, bisherige Pflicht-Regel (pflicht_alt)
         select distinct 'alt', x.schulart, x.klasse from x where x.alt),
  je as (
    select kl.art, kl.sa, kl.klasse,
      jsonb_build_object('fluege', lp.n, 'ohne_inhalt', lp.ohne, 'ohne_basisquelle', lp.ohne_b, 'pflicht', lp.np, 'pflicht_ohne_inhalt', lp.np_ohne) lehrplan,
      jsonb_build_object(
        'klasse', kl.klasse, 'myp_jahr', case when kl.sa = 'ib_myp' then kl.klasse - 5 end, 'haupt', kl.klasse = l.kl,
        'fluege', jsonb_build_object('gesamt', p.n, 'fertig', p.f, 'offen', p.n - p.f),
        'etappen', jsonb_build_object('gesamt', p.e, 'gelandet', p.g, 'offen', p.e - p.g),
        'prozent', case when p.e > 0 then round(100.0 * p.g / p.e)::int end,
        'etappen_pflicht', jsonb_build_object('gesamt', p.ep, 'gelandet', p.gp, 'offen', p.ep - p.gp),
        'prozent_pflicht', case when p.ep > 0 then round(100.0 * p.gp / p.ep)::int end,
        'kuer', jsonb_build_object('gesamt', p.ek, 'gelandet', p.gk, 'offen', p.ek - p.gk),
        'ring', jsonb_build_object('kann', p.kann, 'wdh', p.wdh, 'an', p.g - p.kann - p.wdh),
        'zusatz', jsonb_build_object('fluege', jsonb_build_object('gesamt', z.n, 'fertig', z.f, 'offen', z.n - z.f, 'eingeplant', z.ein),
                                     'etappen', jsonb_build_object('gesamt', z.e, 'gelandet', z.g, 'offen', z.e - z.g))) j
      from l cross join kl
      cross join lateral (select count(*)::int n, count(*) filter (where x.fertig)::int f, coalesce(sum(x.etappen), 0)::int e, coalesce(sum(x.gelandet), 0)::int g,
                                 coalesce(sum(x.etappen) filter (where x.stufe = 'komplett'), 0)::int kann, coalesce(sum(x.etappen) filter (where x.stufe = 'wiederholung'), 0)::int wdh,
                                 coalesce(sum(x.etappen_pflicht), 0)::int ep, coalesce(sum(x.gelandet_pflicht), 0)::int gp,
                                 coalesce(sum(x.kuer), 0)::int ek, coalesce(sum(x.gelandet_kuer), 0)::int gk
                            from x where x.schulart = kl.sa and x.klasse = kl.klasse and x.mit_einheit and case when kl.art = 'alt' then x.pflicht_alt else x.pflicht end) p
      cross join lateral (select count(*)::int n, count(*) filter (where x.fertig)::int f, count(*) filter (where x.eingeplant)::int ein,
                                 coalesce(sum(x.etappen), 0)::int e, coalesce(sum(x.gelandet), 0)::int g
                            from x where x.schulart = kl.sa and x.klasse = kl.klasse and x.mit_einheit and not case when kl.art = 'alt' then x.pflicht_alt else x.pflicht end) z
      cross join lateral (select count(*)::int n, count(*) filter (where x.pflicht)::int np, count(*) filter (where not x.mit_einheit)::int ohne,
                                 count(*) filter (where not x.basis)::int ohne_b,
                                 count(*) filter (where x.pflicht and not x.mit_einheit)::int np_ohne
                            from x where x.schulart = kl.sa and x.klasse = kl.klasse) lp)
  select jsonb_build_object('schulart', l.sa, 'klasse', l.kl,
    'rechnung', 'Prozent = gelandete Etappen ÷ alle Etappen der Pflicht-Flüge der Klasse. Fertige Flüge (Wiederholung oder „kann er“) zählen mit allen Etappen. Zusatz-Flüge zählen nicht mit.',
    'klassen', coalesce((select jsonb_agg(je.j order by je.klasse) from je where je.art = 'alt'), '[]'::jsonb),
    -- SJ-S3 „Prozent überall“: je Schulart alle Klassen (5–10; IB MYP-Jahr 1–5 = Klasse 6–10), gleiche Felder und Rechnung wie klassen
    'schularten', (select jsonb_object_agg(s.sa, jsonb_build_object('eigen', s.sa = l.sa, 'gruppe', s.gr,
                     'klassen', coalesce((select jsonb_agg(je.j || jsonb_build_object('lehrplan', je.lehrplan) order by je.klasse) from je where je.art = 'neu' and je.sa = s.sa), '[]'::jsonb))) from s))
  from l;
$function$
