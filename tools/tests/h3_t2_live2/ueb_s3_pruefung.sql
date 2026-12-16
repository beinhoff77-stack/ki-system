CREATE OR REPLACE FUNCTION schule.ueb_s3_pruefung(p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- UEB-S3: Aufgaben nach Art für ein Kind (Überblick, nur Eltern/Lehrer; reines Lesen). Liefert {"arten": Liste oder null, "grund": null oder Kurztext}; wirft NIE.
--   arten: Liste in fester Reihenfolge etappe, bonus, wdh_a, wdh_b, wdh_c, wdh_d, wdh_e, misch, test, gesamt; je Zeile {art, aufgaben, falsch, stufe_mittel}, bei wdh_* zusätzlich seit (JJJJ-MM-TT).
--   Entweder stimmt ALLES, oder arten ist null (kein Begrenzen, kein Kappen): dann fehlt in der App nur die Tabelle, der übrige Überblick bleibt. grund (ohne Kindbezug): zaehler_ungueltig,
--   zaehler_groesser_als_uebung, zaehler_falsch_groesser_als_uebung, etappe_unstimmig, misch_unstimmig, summe_ungleich_gesamt, fehler.
-- Zählweise: jede Antwort (jede Zeile in schule.versuch des Kindes, auch Zweitversuche) zählt einzeln; Fehler = versuch.richtig ist falsch (richtig mit Tipp ist KEIN Fehler);
--   stufe_mittel = Durchschnitt aufgabe.stufe über Antworten mit Stufe 1 bis 3 (andere Stufen und fehlende Stufe zählen nicht in den Mittelwert), vier Nachkommastellen, null ohne solche Antworten.
--   gesamt  = alle Antworten des Kindes, direkt gezählt (Zeitraum: seit Beginn der Aufzeichnung); test = versuch.testsitzung_id gesetzt; bonus = ohne Test, aufgabe.pool = 'bonus';
--   misch   = ohne Test, versuch.misch wahr (Hinweiszeile, im Zähler schon enthalten, nicht in Summen).
--   wdh_a..e = AUSSCHLIESSLICH der Zähler karte_stand.wdh_fragen (WDH-R2, je Buchstabe richtig/falsch/tipp), über alle Karten des Kindes summiert; aufgaben = richtig + falsch + tipp, falsch = falsch,
--             stufe_mittel null; seit = Datum des ersten Eintrags w = 1 zu wdh_fragen_zaehlen im Regelprotokoll (nur wenn zwischen 2020 und 2100, sonst/ohne Eintrag 2026-12-05).
--   etappe  = Übungsantworten (ohne Test und Bonus) - Summe wdh_a..e, falsch entsprechend; stufe_mittel aus den Übungsantworten einschließlich der Wiederholungsantworten (der Zähler kennt keine Stufe).
-- Gültigkeit (sonst arten null): Zähler nur als ganze JSON-Zahl 0..1000000 (Obergrenze: weit über jeder echten Karte, Summen bleiben in bigint), nur Buchstaben A-E und Felder richtig/falsch/tipp (Unbekanntes = ungültig);
--   A-E Aufgaben <= Übungsantworten und A-E falsch <= Übungs-falsch; etappe falsch <= etappe aufgaben; Mischzeile <= Übung (Aufgaben und falsch); Summe etappe + bonus + A-E + test = gesamt für Aufgaben UND falsch;
--   gesamt = Zahl der Antworten des Kindes. Alle Zahlen bigint, nichts läuft über. Ein unerwarteter Fehler gibt {"arten": null, "grund": "fehler"} (Abbruch/Zeitlimit werden nicht abgefangen).
declare v_seit date; v_r jsonb;
begin
  begin   -- seit: nie ein Fehler, bei kaputtem oder fehlendem Eintrag der feste Wert
    if to_regclass('schule.regel_protokoll') is not null then
      execute $q$select (min(p.am) at time zone 'UTC')::date from schule.regel_protokoll p where p.schluessel = 'wdh_fragen_zaehlen' and p.neu->>'w' = '1' and p.am is not null and isfinite(p.am)$q$ into v_seit;
    end if;
  exception when others then v_seit := null;
  end;
  if v_seit is null or v_seit < date '2020-01-01' or v_seit > date '2100-01-01' then v_seit := date '2026-12-05'; end if;
  if exists (select 1 from schule.karte_stand ks where ks.lernender_id = p_l and ks.wdh_fragen is not null and not (case when jsonb_typeof(ks.wdh_fragen) = 'object' then not exists (select 1 from jsonb_each(ks.wdh_fragen) e where e.key not in ('A', 'B', 'C', 'D', 'E') or case when jsonb_typeof(e.value) <> 'object' then true else exists (select 1 from jsonb_each(e.value) f where f.key not in ('richtig', 'falsch', 'tipp') or case when jsonb_typeof(f.value) <> 'number' then true when (f.value #>> '{}') ~ '^[0-9]{1,7}$' then (f.value #>> '{}')::int > 1000000 else true end) end) else false end)) then
    return jsonb_build_object('arten', null, 'grund', 'zaehler_ungueltig');
  end if;
  with v as (
    select a.pool, a.stufe, (x.testsitzung_id is not null) t, coalesce(x.misch, false) m, (x.richtig is false) f
      from schule.versuch x left join schule.aufgabe a on a.id = x.aufgabe_id
     where x.lernender_id = p_l),
  s as (
    select count(*) gn, count(*) filter (where f) gf, avg(stufe) filter (where stufe between 1 and 3) gs,
           count(*) filter (where not t and pool = 'bonus') bn, count(*) filter (where not t and pool = 'bonus' and f) bf, avg(stufe) filter (where not t and pool = 'bonus' and stufe between 1 and 3) bs,
           count(*) filter (where t) tn, count(*) filter (where t and f) tf, avg(stufe) filter (where t and stufe between 1 and 3) ts,
           count(*) filter (where not t and m) mn, count(*) filter (where not t and m and f) mf, avg(stufe) filter (where not t and m and stufe between 1 and 3) ms,
           count(*) filter (where not t and pool is distinct from 'bonus') un, count(*) filter (where not t and pool is distinct from 'bonus' and f) uf,
           avg(stufe) filter (where not t and pool is distinct from 'bonus' and stufe between 1 and 3) us
      from v),
  z as (
    select b.b, coalesce(sum(case when jsonb_typeof(ks.wdh_fragen->b.b->'richtig') = 'number' then trunc((ks.wdh_fragen->b.b->'richtig' #>> '{}')::numeric)::bigint else 0 end), 0)::bigint zr, coalesce(sum(case when jsonb_typeof(ks.wdh_fragen->b.b->'falsch') = 'number' then trunc((ks.wdh_fragen->b.b->'falsch' #>> '{}')::numeric)::bigint else 0 end), 0)::bigint zf, coalesce(sum(case when jsonb_typeof(ks.wdh_fragen->b.b->'tipp') = 'number' then trunc((ks.wdh_fragen->b.b->'tipp' #>> '{}')::numeric)::bigint else 0 end), 0)::bigint zt
      from (values ('A'), ('B'), ('C'), ('D'), ('E')) b(b)
      left join schule.karte_stand ks on ks.lernender_id = p_l and jsonb_typeof(ks.wdh_fragen) = 'object' and jsonb_typeof(ks.wdh_fragen->b.b) = 'object'
     group by b.b),
  ae as (select sum(zr + zf + zt)::bigint an, sum(zf)::bigint af from z),
  g as (
    select s.*, ae.an, ae.af,
           case when ae.an > s.un then 'zaehler_groesser_als_uebung' when ae.af > s.uf then 'zaehler_falsch_groesser_als_uebung'
                when s.uf - ae.af > s.un - ae.an then 'etappe_unstimmig'
                when s.mn > s.un or s.mf > s.uf or s.mf > s.mn then 'misch_unstimmig'
                when s.gn <> (s.un - ae.an) + s.bn + ae.an + s.tn or s.gf <> (s.uf - ae.af) + s.bf + ae.af + s.tf or s.gn <> (select count(*) from schule.versuch x where x.lernender_id = p_l) then 'summe_ungleich_gesamt' end grund
      from s, ae),
  zeilen as (
    select 1 o, 'etappe' art, g.un - g.an n, g.uf - g.af fa, g.us st, null::date sd from g
    union all select 2, 'bonus', g.bn, g.bf, g.bs, null from g
    union all select 2 + (ascii(z.b) - 64), 'wdh_' || lower(z.b), z.zr + z.zf + z.zt, z.zf, null::numeric, v_seit from z
    union all select 8, 'misch', g.mn, g.mf, g.ms, null from g
    union all select 9, 'test', g.tn, g.tf, g.ts, null from g
    union all select 10, 'gesamt', g.gn, g.gf, g.gs, null from g)
  select jsonb_build_object('arten', case when (select grund from g) is null then
                (select jsonb_agg(jsonb_build_object('art', art, 'aufgaben', n, 'falsch', fa, 'stufe_mittel', round(st, 4))
                   || case when sd is not null then jsonb_build_object('seit', to_char(sd, 'YYYY-MM-DD')) else '{}'::jsonb end order by o) from zeilen) end,
            'grund', (select grund from g))
    into v_r;
  return v_r;
exception when others then
  return jsonb_build_object('arten', null, 'grund', 'fehler');
end;
$function$
