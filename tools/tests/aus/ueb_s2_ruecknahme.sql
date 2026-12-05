-- UEB-S2 RÜCKNAHME – schule.ueb_s1_karte(boolean, bigint) zurück im UEB-S1-Wortlaut (md5(prosrc) 8a4381ca3058f619b96360edd98cac04 -> fc6697048a259ce84258827dc47b4426).
-- Erzeugt von tools/tests/ueb_s2_einspielen.py. Die App braucht dafür nichts (sie liest die neuen Felder nur, wenn sie da sind). api.schule_reise_karte wird nicht angefasst.
-- Bleiben (kein DROP): schule.ueb_s2_spruenge, ueb_s2_etappen, ueb_s2_schleifen, ueb_s2_wdh_tage, ueb_s2_karte – danach ungenutzt.
-- Weiche: S2 -> zurück; S1 -> nichts; sonst Abbruch. Eine do-Anweisung, lock_timeout 3 s. Kein DROP, kein DELETE.
do $ub2r$
declare v_md5 text; z text;
begin
  perform set_config('lock_timeout', '3s', true);
  v_md5 := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_karte(boolean, bigint)'));
  if v_md5 is null then raise exception 'UEB-S2 RÜCKNAHME ABBRUCH – nichts geändert: schule.ueb_s1_karte(boolean, bigint) fehlt'; end if;
  z := case v_md5 when '8a4381ca3058f619b96360edd98cac04' then 'neu' when 'fc6697048a259ce84258827dc47b4426' then 'alt' else 'sonst' end;
  if z = 'sonst' then raise exception 'UEB-S2 RÜCKNAHME ABBRUCH – nichts geändert: schule.ueb_s1_karte(boolean, bigint) weder im UEB-S2- noch im UEB-S1-Stand (md5(prosrc) %)', v_md5; end if;
  if z = 'alt' then raise notice 'UEB-S2 Rücknahme: war schon zurückgenommen, nichts geändert (md5(prosrc) %)', v_md5; return; end if;
  execute $ux$create or replace function schule.ueb_s1_karte(p_leiter boolean, p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- UEB-S1: die Reisekarte des Kindes; nur wenn p_leiter (Eltern/Lehrer, schule.ist_leiter des Aufrufers): je Flug mit Stufe komplett/wiederholung wdh_matrix {etappen}
-- und oben wdh_tage. Sonst genau schule.reise_karte(p_l) (Kind-Ansicht und Zugänge ohne Leitung bekommen nichts Neues).
declare v jsonb := schule.reise_karte(p_l); m jsonb;
begin
  if not coalesce(p_leiter, false) then return v; end if;
  m := schule.ueb_s1_etappen(p_l);
  return jsonb_set(v, '{kontinente}', coalesce((select jsonb_agg(case when jsonb_typeof(k->'fluege') = 'array' then jsonb_set(k, '{fluege}', coalesce(
            (select jsonb_agg(case when f->>'stufe' in ('komplett', 'wiederholung')
                                   then f || jsonb_build_object('wdh_matrix', jsonb_build_object('etappen', coalesce(m->(schule.thema_einheit((f->>'thema_id')::bigint))::text, '[]'::jsonb)))
                                   else f end order by fo) from jsonb_array_elements(k->'fluege') with ordinality q(f, fo)), '[]'::jsonb)) else k end order by ko)
          from jsonb_array_elements(v->'kontinente') with ordinality p(k, ko)), '[]'::jsonb))
         || jsonb_build_object('wdh_tage', schule.ueb_s1_wdh_tage(p_l));
end;
$function$
$ux$;
  execute $ux$comment on function schule.ueb_s1_karte(boolean, bigint) is 'UEB-S1: Reisekarte mit wdh_matrix und wdh_tage, nur für Eltern/Lehrer (nur lesen)'$ux$;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s1_karte(boolean, bigint)')) <> 'fc6697048a259ce84258827dc47b4426' then raise exception 'UEB-S2 RÜCKNAHME ABBRUCH – nichts geändert: Rücknahme nicht gelungen'; end if;
  raise notice 'UEB-S2 zurückgenommen (md5(prosrc) % -> %; md5(pg_get_functiondef) jetzt %)', v_md5, 'fc6697048a259ce84258827dc47b4426', md5(pg_get_functiondef(to_regprocedure('schule.ueb_s1_karte(boolean, bigint)')));
end $ub2r$;
