CREATE OR REPLACE FUNCTION schule.rk_d_basis(p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare v_sa text; v_kl int; v_gr text; v_plus int; v_t bigint[]; v_visum jsonb; v_lage_f jsonb; v_abg jsonb;
begin
  select coalesce(l.schulart, 'gym_by'), l.klasse, schule.kind_gruppe(l.id) into v_sa, v_kl, v_gr from schule.lernender l where l.id = p_l;
  v_plus := case when v_sa = 'ib_myp' then 5 else 0 end;
  select coalesce(array_agg(distinct rl.thema_id), '{}') into v_t from schule.reise_land rl where rl.art = 'flug' and rl.thema_id is not null;
  -- Visum je Thema: fehlende Voraussetzungs-Orte (wie schule.reiseoptionen)
  select coalesce(jsonb_object_agg(x.thema_id::text, x.fehlt), '{}'::jsonb) into v_visum from (
    select t.thema_id, jsonb_agg(distinct jsonb_build_object('block_id', bb.id, 'ort', bb.titel, 'kontinent', kk.titel)) fehlt
      from unnest(v_t) t(thema_id) join schule.block_thema bt on bt.thema_id = t.thema_id
      join schule.v_ort_visum v on v.ort_id = bt.block_id and v.gruppe = v_gr
      join schule.block bb on bb.id = v.braucht_ort_id left join schule.kontinent kk on kk.id = bb.kontinent_id
     where not exists (select 1 from schule.route r where r.lernender_id = p_l and r.block_id = v.braucht_ort_id and (r.status = 'fertig' or r.kann_schon))
       and not exists (select 1 from schule.visum_uebergang u where u.lernender_id = p_l and u.block_id = v.braucht_ort_id)
     group by t.thema_id) x;
  -- Klasse je Flug: Klasse des Themas in der Schulart des Kindes (dieselbe Quelle wie schule.thema_jahrgang, hier für alle Flüge auf einmal;
  -- feste Klasse thema.klasse_fest geht vor; IB: MYP-Jahr + 5)
  select coalesce(jsonb_object_agg(t.id::text, coalesce((t.klasse_fest->>v_sa)::int, j.jahr) + v_plus) filter (where coalesce((t.klasse_fest->>v_sa)::int, j.jahr) is not null), '{}'::jsonb)
    into v_lage_f
    from schule.thema t
    left join (select z.thema_id, min(q.jahr_von)::int jahr from schule.zuordnung z join schule.eintrag e on e.id = z.eintrag_id join schule.quelle q on q.id = e.quelle_id
                where z.thema_id = any(v_t) and q.aktiv and q.rolle = 'basis' and not e.archiviert and q.schulart = v_sa group by z.thema_id) j on j.thema_id = t.id
   where t.id = any(v_t);

  -- abgelegt (Etappen und Flüge)
  select coalesce(jsonb_object_agg(a.bezug, a.am), '{}'::jsonb) into v_abg from schule.abgelegt a where a.lernender_id = p_l and a.art in ('etappe', 'flug');
  return jsonb_build_object('klasse', v_kl, 'visum', v_visum, 'lage_flug', v_lage_f, 'abgelegt', v_abg);
end $function$;
