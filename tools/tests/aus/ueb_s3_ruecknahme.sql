-- UEB-S3 RÜCKNAHME – schule.ueb_s2_karte(boolean, bigint) zurück im bisherigen UEB-S2-Wortlaut (md5(prosrc) feac3ed5d8b6fd1d6835af8bc7930c15 -> 01baa1452615f2fe81d0d07d087f1fee).
-- Erzeugt von tools/tests/ueb_s3_einspielen.py. Die App braucht dafür nichts (ohne Feld `arten` zeigt sie den Block nicht). api.schule_reise_karte wird nicht angefasst.
-- Bleiben (kein DROP): schule.ueb_s3_pruefung, schule.ueb_s3_arten – danach ungenutzt.
-- Weiche: UEB-S3 -> zurück; UEB-S2 (alt) -> nichts; sonst Abbruch. Eine do-Anweisung, lock_timeout 3 s. Kein DROP, kein DELETE.
do $ub3r$
declare v_md5 text; z text;
begin
  perform set_config('lock_timeout', '3s', true);
  v_md5 := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)'));
  if v_md5 is null then raise exception 'UEB-S3 RÜCKNAHME ABBRUCH – nichts geändert: schule.ueb_s2_karte(boolean, bigint) fehlt'; end if;
  z := case v_md5 when 'feac3ed5d8b6fd1d6835af8bc7930c15' then 'neu' when '01baa1452615f2fe81d0d07d087f1fee' then 'alt' else 'sonst' end;
  if z = 'sonst' then raise exception 'UEB-S3 RÜCKNAHME ABBRUCH – nichts geändert: schule.ueb_s2_karte(boolean, bigint) weder im UEB-S3- noch im UEB-S2-Stand (md5(prosrc) %)', v_md5; end if;
  if z = 'alt' then raise notice 'UEB-S3 Rücknahme: war schon zurückgenommen, nichts geändert (md5(prosrc) %)', v_md5; return; end if;
  execute $ux$create or replace function schule.ueb_s2_karte(p_leiter boolean, p_l bigint)
 returns jsonb language plpgsql stable set search_path to '' set jit to 'off'
as $function$
-- UEB-S2 (wie UEB-S1, mit ueb_s2_etappen/ueb_s2_wdh_tage und wdh_matrix.fragen_ab): die Reisekarte des Kindes; nur wenn p_leiter (Eltern/Lehrer, schule.ist_leiter des Aufrufers): je Flug mit Stufe komplett/wiederholung wdh_matrix {etappen}
-- und oben wdh_tage. Sonst genau schule.reise_karte(p_l) (Kind-Ansicht und Zugänge ohne Leitung bekommen nichts Neues).
declare v jsonb := schule.reise_karte(p_l); m jsonb;
begin
  if not coalesce(p_leiter, false) then return v; end if;
  m := schule.ueb_s2_etappen(p_l);
  return jsonb_set(v, '{kontinente}', coalesce((select jsonb_agg(case when jsonb_typeof(k->'fluege') = 'array' then jsonb_set(k, '{fluege}', coalesce(
            (select jsonb_agg(case when f->>'stufe' in ('komplett', 'wiederholung')
                                   then f || jsonb_build_object('wdh_matrix', jsonb_build_object('etappen', coalesce(m->(schule.thema_einheit((f->>'thema_id')::bigint))::text, '[]'::jsonb), 'fragen_ab', '2026-12-05', 'weg_ab', '2026-12-05T06:31:42.996498Z'))
                                   else f end order by fo) from jsonb_array_elements(k->'fluege') with ordinality q(f, fo)), '[]'::jsonb)) else k end order by ko)
          from jsonb_array_elements(v->'kontinente') with ordinality p(k, ko)), '[]'::jsonb))
         || jsonb_build_object('wdh_tage', schule.ueb_s2_wdh_tage(p_l));
end;
$function$
$ux$;
  execute $ux$comment on function schule.ueb_s2_karte(boolean, bigint) is 'UEB-S2: Reisekarte mit wdh_matrix (mit Fragen, Weg, alter Regel) und wdh_tage (mit Schleifen), nur für Eltern/Lehrer (nur lesen)'$ux$;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')) <> '01baa1452615f2fe81d0d07d087f1fee' then raise exception 'UEB-S3 RÜCKNAHME ABBRUCH – nichts geändert: Rücknahme nicht gelungen'; end if;
  raise notice 'UEB-S3 zurückgenommen (md5(prosrc) % -> %; md5(pg_get_functiondef) jetzt %)', v_md5, '01baa1452615f2fe81d0d07d087f1fee', md5(pg_get_functiondef(to_regprocedure('schule.ueb_s2_karte(boolean, bigint)')));
end $ub3r$;
