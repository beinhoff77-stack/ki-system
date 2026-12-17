CREATE OR REPLACE FUNCTION schule.lehrplan_matrix(p_kinder bigint[], p_kindsicht boolean)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
AS $function$
declare v_themen jsonb; v_vb jsonb; v_geb jsonb; v_kinder jsonb; v_stand jsonb; v_sa text;
begin
  if p_kindsicht then select coalesce(l.schulart, 'gym_by') into v_sa from schule.lernender l where l.id = p_kinder[1]; end if;

  select coalesce(jsonb_agg(x.j order by x.gr, x.tr, x.id), '[]'::jsonb) into v_themen from (
    select t.id, coalesce(k.reihenfolge, 999) gr, coalesce(t.reihenfolge, 0) tr,
      jsonb_strip_nulls(jsonb_build_object(
        'thema_id', t.id, 'schluessel', t.schluessel, 'titel', t.unterthema, 'gebiet_id', k.id, 'block_id', b.id,
        'jahrgang', case when p_kindsicht then null else schule.thema_jahrgang(t.id) end,
        'lehrplan_reihenfolge', case when p_kindsicht then null else t.lehrplan_reihenfolge end,
        'lernbereich', case when p_kindsicht then null else t.lernbereich end,
        'pflicht', case when p_kindsicht then null else (select coalesce(jsonb_agg(distinct ql.schulart), '[]'::jsonb) from (select z0.eintrag_id, z0.thema_id from schule.zuordnung z0 where z0.thema_id = t.id offset 0) z /* LZ-S */ join schule.eintrag e on e.id = z.eintrag_id
                      join schule.quelle ql on ql.id = e.quelle_id where z.thema_id = t.id and ql.aktiv and ql.rolle = 'basis' and not coalesce(e.archiviert, false)) end,
        'eigenstaendig', case when not p_kindsicht and to_jsonb(t)->>'eigenstaendig' is not null then true end,  -- Begründung im Detail
        'zeile', case when p_kindsicht then schule.thema_klasse_fuer(schule.thema_jahrgang(t.id), v_sa) end,
        'reihenfolge_kind', case when p_kindsicht then (t.lehrplan_reihenfolge->>v_sa)::int end,
        'einheit_id', ein.id,
        'ohne_flug', case when ein.id is null then true end,                     -- keine freigegebene Einheit (z. B. aufgelöster Entwurf)
        'etappen_anzahl', case when ein.id is not null then jsonb_array_length(coalesce(ein.inhalt->'etappen', '[]'::jsonb)) end
      )) j
    from schule.thema t
    left join lateral (select bt2.block_id from schule.block_thema bt2 join schule.block b2 on b2.id = bt2.block_id where bt2.thema_id = t.id
                        order by b2.reihenfolge, bt2.reihenfolge limit 1) bt on true
    left join schule.block b on b.id = bt.block_id
    left join schule.kontinent k on k.id = b.kontinent_id
    left join schule.einheit ein on ein.id = schule.thema_einheit(t.id)
    where t.fach = 'Mathematik') x;

  -- Verbindungen als [thema_id, braucht_id, art] (art h = hart, e = empfohlen): „thema_id braucht braucht_id“. Begründung im Detail.
  select coalesce(jsonb_agg(jsonb_build_array(v.thema_id, v.braucht_id, case v.art when 'hart' then 'h' else 'e' end) order by v.thema_id, v.braucht_id), '[]'::jsonb)
    into v_vb from schule.voraussetzung v join schule.thema ta on ta.id = v.thema_id and ta.fach = 'Mathematik' join schule.thema tb on tb.id = v.braucht_id and tb.fach = 'Mathematik';

  select coalesce(jsonb_agg(jsonb_build_object('gebiet_id', k.id, 'titel', k.titel, 'reihenfolge', k.reihenfolge, 'zusatz', coalesce(k.zusatz, false)) order by k.reihenfolge), '[]'::jsonb)
    into v_geb from schule.kontinent k where coalesce(k.fach, 'Mathematik') = 'Mathematik';

  select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('id', l.id, 'name', l.anzeigename, 'klasse', l.klasse, 'schulart', case when p_kindsicht then null else l.schulart end)) order by l.id), '[]'::jsonb)
    into v_kinder from schule.lernender l where l.id = any(p_kinder);

  -- je Kind und Thema: thema_stufe ohne etappen/gesetzt/ohne_test/wdh_stufe_min, dazu etappe_jetzt (nur „dran“) und – Lehrer – fehler_offen
  select coalesce(jsonb_object_agg(l.id, (
           select coalesce(jsonb_object_agg(t.id, (
               select coalesce(jsonb_object_agg(f.key, f.value), '{}'::jsonb) from jsonb_each(
                 (s.st - array['etappen', 'gesetzt', 'ohne_test', 'wdh_stufe_min'])
                 || jsonb_build_object('etappe_jetzt', case when s.st->>'stufe' = 'dran' then schule.etappe_jetzt(l.id, schule.thema_einheit(t.id)) end) -- Nacharbeit 907
                 || case when p_kindsicht then '{}'::jsonb else jsonb_build_object('fehler_offen', exists (select 1 from schule.lernziel_stand ls
                      where ls.lernender_id = l.id and ls.einheit_id = schule.thema_einheit(t.id) and ls.pflicht and ls.status = 'fehler')) end) f
               where f.value not in ('null'::jsonb, 'false'::jsonb))), '{}'::jsonb)
             from schule.thema t cross join lateral (select schule.thema_stufe(l.id, t.id) st offset 0) s /* LZ-S: einmal */ where t.fach = 'Mathematik')), '{}'::jsonb)
    into v_stand from schule.lernender l where l.id = any(p_kinder);

  return jsonb_build_object('ok', true, 'kindsicht', p_kindsicht, 'themen', v_themen, 'verbindungen', v_vb,
    'gebiete', v_geb, 'kinder', v_kinder, 'lernstand', v_stand);
end $function$
