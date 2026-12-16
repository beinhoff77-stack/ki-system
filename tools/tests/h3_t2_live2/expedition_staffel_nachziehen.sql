CREATE OR REPLACE FUNCTION schule.expedition_staffel_nachziehen(p_l bigint)
 RETURNS integer
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO ''
AS $function$
declare v_abst int; v_letzte timestamptz; v_n int := 0; v_ms numeric;
begin
  -- STAFFEL: höchstens EINE Wartende frei je N Lerntage (0: alle); billig wenn nicht fällig; nie wartend; Fehler/Zeitgrenze = Warnung, Antwort bleibt
  if p_l is null then return 0; end if;
  begin
    v_abst := schule.wd_regel('expedition_abstand_lerntage', 15);
    select max(a.angeboten_am) into v_letzte from schule.expedition_angebot a where a.lernender_id = p_l;
    if v_abst > 0 and v_letzte is not null and schule.lerntage_seit(p_l, v_letzte) < v_abst then return 0; end if;
    if not pg_try_advisory_xact_lock(hashtext('schule.expedition_staffel'), (p_l % 2000000000)::int) then return 0; end if;
    select max(a.angeboten_am) into v_letzte from schule.expedition_angebot a where a.lernender_id = p_l;   -- nach der Sperre neu lesen
    if v_abst > 0 and v_letzte is not null and schule.lerntage_seit(p_l, v_letzte) < v_abst then return 0; end if;
    insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am)
    select p_l, w.id, now()
      from schule.expedition_wartend(p_l) w order by w.bereit, w.id limit case when v_abst > 0 then 1 else 2147483647 end
    on conflict (lernender_id, expedition_id) do nothing;
    get diagnostics v_n = row_count;
  exception
    when query_canceled then   -- 57014: Zeitgrenze ODER Nutzerabbruch (gleicher Code): Zeitgrenze = so lange gelaufen wie erlaubt
      v_ms := extract(epoch from nullif(current_setting('statement_timeout'), '0')::interval) * 1000;
      if v_ms is null or extract(epoch from clock_timestamp() - statement_timestamp()) * 1000 < v_ms * 0.9 then raise; end if;
      raise warning 'expedition_staffel: Zeitgrenze erreicht, der nächste Anstoß holt es nach'; return 0;
    when others then raise warning 'expedition_staffel: % %', sqlstate, sqlerrm; return 0;   -- auch 55P03 (Sperr-Zeitgrenze)
  end;
  return v_n;
end $function$
