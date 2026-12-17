CREATE OR REPLACE FUNCTION schule.kind_s1_tage(p_l bigint, p_bis date)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
  -- KIND-S1: die 14 Ortstage des Kindes bis p_bis (null = heute im Ort des Kindes, schule.heute_tag) einschließlich.
  -- bordkarten/richtig/mit_tipp: dieselbe Zählung wie das Feld woche (alle Antwortzeilen von schule.versuch), nur je Ortstag (schule.lern_datum).
  -- lerntag: es gibt eine Zeile in schule.lerntag mit diesem Datum (wie das Feld lerntage).
  -- etappen_gelandet: eigene Landungen (Regel wie ZD-S2: sitzt, nicht gesetzt, landung_art, landung.am = sitzt_am) mit sitzt_am an diesem Ortstag –
  --   karte_stand kennt je Etappe nur die LETZTE Landung; frühere Landungen derselben Etappe fehlen.
  -- fluege_bestanden: Flugtests (blocktest/korrektur), abgeschlossen an diesem Ortstag, flug_geschafft.
  with b as (select coalesce(p_bis, schule.heute_tag(p_l)) bis),
  d as (select (b.bis - g)::date datum from b, generate_series(0, 13) g),
  v as (select schule.lern_datum(p_l, x.am) tag, count(*)::int n, (count(*) filter (where x.richtig))::int r, (count(*) filter (where x.hilfe > 0))::int t
          from schule.versuch x, b
         where x.lernender_id = p_l and x.am >= (b.bis - 15)::timestamp at time zone 'UTC' and x.am < (b.bis + 2)::timestamp at time zone 'UTC'
         group by 1),
  k as (select schule.lern_datum(p_l, ks.sitzt_am) tag, count(*)::int n from schule.karte_stand ks, b
         where ks.lernender_id = p_l and ks.sitzt and ks.gesetzt_am is null and ks.landung_art is not null
           and (ks.landung->>'am') is not null and (ks.landung->>'am')::timestamptz = ks.sitzt_am
           and ks.sitzt_am >= (b.bis - 15)::timestamp at time zone 'UTC' group by 1),
  f as (select schule.lern_datum(p_l, t.abgeschlossen_am) tag, count(*)::int n from schule.testsitzung t, b
         where t.lernender_id = p_l and t.status = 'abgeschlossen' and t.art in ('blocktest', 'korrektur') and t.flug_geschafft
           and t.abgeschlossen_am >= (b.bis - 15)::timestamp at time zone 'UTC' group by 1)
  select coalesce(jsonb_agg(jsonb_build_object('datum', d.datum,
           'lerntag', exists (select 1 from schule.lerntag lt where lt.lernender_id = p_l and lt.datum = d.datum),
           'bordkarten', coalesce(v.n, 0), 'richtig', coalesce(v.r, 0), 'mit_tipp', coalesce(v.t, 0),
           'etappen_gelandet', coalesce(k.n, 0), 'fluege_bestanden', coalesce(f.n, 0)) order by d.datum), '[]'::jsonb)
    from d left join v on v.tag = d.datum left join k on k.tag = d.datum left join f on f.tag = d.datum;
$function$
