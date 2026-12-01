-- SJ-S3 Plausibilitätsprobe (reine SELECT-Abfrage, ändert nichts, vor dem Einspielen lauffähig). Erzeugt von tools/tests/sj_s3_einspielen.py.
-- Kind-ID unten in par eintragen. Je Schulart und Klasse:
--   app_fluege      = heutige Flug-Zahl der App („3/10 Flüge“: alle Mathe-Themen mit thema_jahrgang[Schulart] = Klasse bzw. MYP-Jahr; lernStandModell.zahl)
--   ohne_inhalt     = davon ohne Einheit im Status geprueft/freigegeben (keine Etappen; zählen nicht im Prozent)
--   ohne_basisquelle= davon ohne aktive Basis-Lehrplanquelle dieser Schulart (nur klasse_fest; zählen als Zusatz, auch bei IB)
--   pflicht_fluege  = Nenner-Flüge der neuen Zahl (Pflicht laut Lehrplan dieser Schulart, mit Inhalt), fertig = davon fertig
--   zusatz_fluege   = übrige Flüge mit Inhalt (Zusatz dieser Gruppe oder nur klasse_fest ohne Basis-Lehrplan)
--   etappen_gesamt, etappen_gelandet, prozent_neu = neue Zahl; prozent_heute = heutiger Wert aus schuljahr_stand (nur eigene Schulart, −1/+1)
with par as (select 0::bigint as kind),   -- <<< Kind-ID hier eintragen
fa (schulart, gruppe, klasse, thema_id, mit_einheit, basis, pflicht, pflicht_alt, alt, eingeplant, stufe, etappen, gelandet, fertig, etappen_pflicht, gelandet_pflicht, kuer, gelandet_kuer) as (
    with k as (select l.id, coalesce(l.schulart, 'gym_by') sa, l.klasse kl, schule.kind_gruppe(l.id) gr from schule.lernender l where l.id = (select kind from par)),
      s as (select x.sa, case when x.sa = k.sa then schule.kind_gruppe(k.id) when x.sa = 'gym_by' then 'gym_by' else schule.kind_zweig(x.sa, null) end gr, x.sa = k.sa eigen, case when x.sa = 'ib_myp' then 5 else 0 end plus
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
          cross join lateral (select false or th.alt
                                     or exists (select 1 from schule.karte_stand ks where ks.lernender_id = (select kind from par) and ks.einheit_id = th.e)
                                     or exists (select 1 from schule.route r join schule.block_thema bt on bt.block_id = r.block_id and bt.thema_id = th.id
                                                 where r.lernender_id = (select kind from par) and (r.kann_schon or th.id = any(r.kann_schon_themen) or th.id = any(r.kann_wdh_themen)
                                                                                 or coalesce(k.gr = any(th.zusatz), false))) rechnen offset 0) r
          cross join lateral (select case when r.rechnen then schule.thema_stufe((select kind from par), th.id) end st offset 0) st
          cross join lateral (select coalesce(nullif(cardinality(th.lz_alle), 0), nullif((st.st->>'etappen')::int, 0), 1) n) n
          cross join lateral (select coalesce(st.st->>'stufe' in ('komplett', 'wiederholung'), false) fertig) fe
          cross join lateral (select array(select ks.lernziel from schule.karte_stand ks
                                            where ks.lernender_id = (select kind from par) and ks.einheit_id = th.e and ks.sitzt and ks.lernziel = any(th.lz_alle)) sitz offset 0) g)
      select ts.sa, ts.gr, ts.klasse, ts.id, ts.e is not null, ts.basis, ts.pflicht, ts.pflicht_alt, ts.alt, coalesce((f.st->>'zusatz_eingeplant')::boolean, false), f.st->>'stufe',
             coalesce(f.n, 0),
             case when f.fertig then f.n else least(coalesce(f.n, 0), coalesce((f.st->>'gelandet')::int, 0)) end,
             coalesce(f.fertig, false),
             cardinality(p.pf), case when f.fertig then cardinality(p.pf) else g.pf end,
             cardinality(ts.lz_alle) - cardinality(p.pf), case when f.fertig then cardinality(ts.lz_alle) - cardinality(p.pf) else g.kuer end
        from ts left join f on f.id = ts.id
        cross join lateral (
          select case when ts.alt then schule.stufe_etappen((select kind from par), ts.e)
                      when li.liste is null then ts.lz_alle
                      else array(select x from unnest(ts.lz_alle) x where x = any(array(select jsonb_array_elements_text(li.liste)))) end pf
            from (select case when jsonb_typeof(ts.bw #> array['pflicht_je_schulart', ts.gr]) = 'array' then ts.bw #> array['pflicht_je_schulart', ts.gr]
                              when jsonb_typeof(ts.bw #> array['pflicht_je_schulart', ts.sa]) = 'array' then ts.bw #> array['pflicht_je_schulart', ts.sa]
                              when jsonb_typeof(ts.bw -> 'lernziele_pflicht') = 'array' then ts.bw -> 'lernziele_pflicht' end liste) li
           offset 0) p
        cross join lateral (select count(*) filter (where x = any(p.pf))::int pf, count(*) filter (where not (x = any(p.pf)))::int kuer from unnest(coalesce(f.sitz, '{}')) x) g
),
heute as (select j from par, jsonb_array_elements(schule.schuljahr_stand(par.kind)->'klassen') j)
select fa.schulart, fa.gruppe, fa.klasse, case when fa.schulart = 'ib_myp' then fa.klasse - 5 end as myp_jahr,
       count(*) as app_fluege, count(*) filter (where not fa.mit_einheit) as ohne_inhalt, count(*) filter (where not fa.basis) as ohne_basisquelle,
       count(*) filter (where fa.pflicht and fa.mit_einheit) as pflicht_fluege,
       count(*) filter (where fa.pflicht and fa.mit_einheit and fa.fertig) as fertig,
       count(*) filter (where not fa.pflicht and fa.mit_einheit) as zusatz_fluege,
       coalesce(sum(fa.etappen) filter (where fa.pflicht and fa.mit_einheit), 0) as etappen_gesamt,
       coalesce(sum(fa.gelandet) filter (where fa.pflicht and fa.mit_einheit), 0) as etappen_gelandet,
       case when coalesce(sum(fa.etappen) filter (where fa.pflicht and fa.mit_einheit), 0) > 0
            then round(100.0 * sum(fa.gelandet) filter (where fa.pflicht and fa.mit_einheit) / sum(fa.etappen) filter (where fa.pflicht and fa.mit_einheit))::int end as prozent_neu,
       (select (h.j->>'prozent')::int from heute h, schule.lernender l, par
         where l.id = par.kind and coalesce(l.schulart, 'gym_by') = fa.schulart and (h.j->>'klasse')::int = fa.klasse) as prozent_heute
  from fa
 group by fa.schulart, fa.gruppe, fa.klasse
 order by case fa.schulart when 'gym_by' then 1 when 'rs_by' then 2 else 3 end, fa.klasse;
