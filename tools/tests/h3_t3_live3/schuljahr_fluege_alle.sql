CREATE OR REPLACE FUNCTION schule.schuljahr_fluege_alle(p_l bigint, p_voll boolean DEFAULT false)
 RETURNS TABLE(schulart text, gruppe text, klasse integer, thema_id bigint, mit_einheit boolean, basis boolean, pflicht boolean, pflicht_alt boolean, alt boolean, eingeplant boolean, stufe text, etappen integer, gelandet integer, fertig boolean, etappen_pflicht integer, gelandet_pflicht integer, kuer integer, gelandet_kuer integer)
 LANGUAGE sql
 STABLE
 SET search_path TO ''
AS $function$
  with k as (select l.id, coalesce(l.schulart, 'gym_by') sa, l.klasse kl, schule.kind_gruppe(l.id) gr from schule.lernender l where l.id = p_l),
  s as (select x.sa, schule.schuljahr_gruppe(p_l, x.sa) gr, x.sa = k.sa eigen, case when x.sa = 'ib_myp' then 5 else 0 end plus
          from k cross join (values ('gym_by'), ('rs_by'), ('ib_myp')) x(sa)),
  t as (
    select t.id, t.zusatz, j.jg, ein.id e, ein.inhalt->'bewertung' bw,
           array(select x->>'lernziel' from jsonb_array_elements(coalesce(ein.inhalt->'etappen', '[]'::jsonb)) x) lz_alle,
           array(select distinct ql.schulart from (select z0.eintrag_id from schule.zuordnung z0 where z0.thema_id = t.id offset 0) z
                   join schule.eintrag e on e.id = z.eintrag_id join schule.quelle ql on ql.id = e.quelle_id
                  where ql.aktiv and ql.rolle = 'basis' and not coalesce(e.archiviert, false)) basis
      from schule.thema t
      cross join lateral (select schule.thema_jahrgang(t.id) jg offset 0) j
      left join schule.einheit ein on ein.id = schule.thema_einheit(t.id)   -- auch Themen ohne Inhalt (zählen in der Lehrplan-Menge, nicht im Prozent)
     where t.fach = 'Mathematik'),
  ts as (
    select s.sa, s.gr, t.id, t.e, t.bw, t.lz_alle, c.klasse,
           coalesce(s.sa = any(t.basis), false) basis,
           coalesce(s.sa = any(t.basis), false) and not coalesce(s.gr = any(t.zusatz), false) pflicht,                      -- SJ-S3: Basisquelle auch für IB
           (s.sa = 'ib_myp' or coalesce(s.sa = any(t.basis), false)) and not coalesce(s.gr = any(t.zusatz), false) pflicht_alt,  -- bisherige Regel (Feld klassen)
           s.eigen and t.e is not null and c.klasse between greatest(k.kl - 1, 5) and least(k.kl + 1, 10) alt
      from k cross join s cross join t
      cross join lateral (select (t.jg->>s.sa)::int + s.plus klasse) c
     where t.jg->>s.sa is not null and c.klasse between 5 and 10),
  th as (select t.id, t.e, t.lz_alle, t.zusatz, x.alt from t join (select ts.id, bool_or(ts.alt) alt from ts where ts.e is not null group by ts.id) x on x.id = t.id),
  f as (
    select th.id, th.lz_alle, st.st, n.n, fe.fertig, g.sitz
      from k cross join th
      cross join lateral (select p_voll or th.alt
                                 or exists (select 1 from schule.karte_stand ks where ks.lernender_id = p_l and ks.einheit_id = th.e)
                                 or exists (select 1 from schule.route r join schule.block_thema bt on bt.block_id = r.block_id and bt.thema_id = th.id
                                             where r.lernender_id = p_l and (r.kann_schon or th.id = any(r.kann_schon_themen) or th.id = any(r.kann_wdh_themen)
                                                                             or coalesce(k.gr = any(th.zusatz), false))) rechnen offset 0) r
      cross join lateral (select case when r.rechnen then schule.thema_stufe(p_l, th.id) end st offset 0) st
      cross join lateral (select coalesce(nullif(cardinality(th.lz_alle), 0), nullif((st.st->>'etappen')::int, 0), 1) n) n
      cross join lateral (select coalesce(st.st->>'stufe' in ('komplett', 'wiederholung'), false) fertig) fe
      cross join lateral (select array(select ks.lernziel from schule.karte_stand ks
                                        where ks.lernender_id = p_l and ks.einheit_id = th.e and ks.sitzt and ks.lernziel = any(th.lz_alle)) sitz offset 0) g)
  select ts.sa, ts.gr, ts.klasse, ts.id, ts.e is not null, ts.basis, ts.pflicht, ts.pflicht_alt, ts.alt, coalesce((f.st->>'zusatz_eingeplant')::boolean, false), f.st->>'stufe',
         coalesce(f.n, 0),
         case when f.fertig then f.n else least(coalesce(f.n, 0), coalesce((f.st->>'gelandet')::int, 0)) end,
         coalesce(f.fertig, false),
         cardinality(p.pf), case when f.fertig then cardinality(p.pf) else g.pf end,
         cardinality(ts.lz_alle) - cardinality(p.pf), case when f.fertig then cardinality(ts.lz_alle) - cardinality(p.pf) else g.kuer end
    from ts left join f on f.id = ts.id
    cross join lateral (
      select case when ts.alt then schule.stufe_etappen(p_l, ts.e)
                  when li.liste is null then ts.lz_alle
                  else array(select x from unnest(ts.lz_alle) x where x = any(array(select jsonb_array_elements_text(li.liste)))) end pf
        from (select case when jsonb_typeof(ts.bw #> array['pflicht_je_schulart', ts.gr]) = 'array' then ts.bw #> array['pflicht_je_schulart', ts.gr]
                          when jsonb_typeof(ts.bw #> array['pflicht_je_schulart', ts.sa]) = 'array' then ts.bw #> array['pflicht_je_schulart', ts.sa]
                          when jsonb_typeof(ts.bw -> 'lernziele_pflicht') = 'array' then ts.bw -> 'lernziele_pflicht' end liste) li
       offset 0) p
    cross join lateral (select count(*) filter (where x = any(p.pf))::int pf, count(*) filter (where not (x = any(p.pf)))::int kuer from unnest(coalesce(f.sitz, '{}')) x) g;
$function$
