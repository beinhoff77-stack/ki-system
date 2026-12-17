CREATE OR REPLACE FUNCTION schule.ueb_s2_karte(p_leiter boolean, p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- UEB-S2 (wie UEB-S1, mit ueb_s2_etappen/ueb_s2_wdh_tage und wdh_matrix.fragen_ab): die Reisekarte des Kindes; nur wenn p_leiter (Eltern/Lehrer, schule.ist_leiter des Aufrufers): je Flug mit Stufe komplett/wiederholung wdh_matrix {etappen}
-- und oben wdh_tage und (UEB-S3) arten = schule.ueb_s3_arten(p_l) (Aufgaben nach Art; fehlt das Feld, wenn keine verlässliche Aufteilung möglich ist). Sonst genau schule.reise_karte(p_l) (Kind-Ansicht und Zugänge ohne Leitung bekommen nichts Neues).
declare v jsonb := schule.reise_karte(p_l); m jsonb;
begin
  if not coalesce(p_leiter, false) then return v; end if;
  m := schule.ueb_s2_etappen(p_l);
  return jsonb_set(v, '{kontinente}', coalesce((select jsonb_agg(case when jsonb_typeof(k->'fluege') = 'array' then jsonb_set(k, '{fluege}', coalesce(
            (select jsonb_agg(case when f->>'stufe' in ('komplett', 'wiederholung')
                                   then f || jsonb_build_object('wdh_matrix', jsonb_build_object('etappen', coalesce(m->(schule.thema_einheit((f->>'thema_id')::bigint))::text, '[]'::jsonb), 'fragen_ab', '2026-12-05', 'weg_ab', '2026-12-05T06:31:42.996498Z'))
                                   else f end order by fo) from jsonb_array_elements(k->'fluege') with ordinality q(f, fo)), '[]'::jsonb)) else k end order by ko)
          from jsonb_array_elements(v->'kontinente') with ordinality p(k, ko)), '[]'::jsonb))
         || jsonb_build_object('wdh_tage', schule.ueb_s2_wdh_tage(p_l))
         || coalesce((select jsonb_build_object('arten', q.a) from (select schule.ueb_s3_arten(p_l) a) q where q.a is not null), '{}'::jsonb);
end;
$function$
