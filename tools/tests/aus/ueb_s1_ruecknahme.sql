-- UEB-S1 RÜCKNAHME – api.schule_reise_karte zurück auf den Stand vorher (Anker "schule.reise_karte(v_l);" statt "schule.ueb_s1_karte(schule.ist_leiter(p_schluessel), v_l); /* UEB-S1 */").
-- Erzeugt von tools/tests/ueb_s1_einspielen.py. Die App braucht dafür nichts (sie liest die neuen Felder nur, wenn sie da sind).
-- md5 = md5(prosrc), nicht md5(pg_get_functiondef); die Rücknahme meldet beide.
-- Bleiben (kein DROP): schule.ueb_s1_etappen, schule.ueb_s1_wdh_tage, schule.ueb_s1_karte – danach ungenutzt.
-- Weiche: neu -> zurück; alt -> nichts; sonst Abbruch. Eine do-Anweisung, lock_timeout 3 s. Kein DROP, kein DELETE.
do $ub1r$
declare d text; v_md5 text; z text;
begin
  perform set_config('lock_timeout', '3s', true);
  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('api.schule_reise_karte(text, jsonb)'));
  if d is null then raise exception 'UEB-S1 RÜCKNAHME ABBRUCH – nichts geändert: % fehlt', 'api.schule_reise_karte(text, jsonb)'; end if;
  v_md5 := md5(d);
  z := case when ((length(d) - length(replace(d, 'schule.ueb_s1_karte(schule.ist_leiter(p_schluessel), v_l); /* UEB-S1 */', ''))) / 71) = 1 and position('UEB-S1' in replace(d, 'schule.ueb_s1_karte(schule.ist_leiter(p_schluessel), v_l); /* UEB-S1 */', '')) = 0 then 'neu'
            when ((length(d) - length(replace(d, 'schule.reise_karte(v_l);', ''))) / 24) = 1 and position('UEB-S1' in d) = 0 then 'alt' else 'sonst' end;
  if z = 'sonst' then raise exception 'UEB-S1 RÜCKNAHME ABBRUCH – nichts geändert: % weder im UEB-S1-Stand noch im Stand davor (md5(prosrc) %)', 'api.schule_reise_karte(text, jsonb)', v_md5; end if;
  if z = 'alt' then raise notice 'UEB-S1 Rücknahme: war schon zurückgenommen, nichts geändert (md5(prosrc) %)', v_md5; return; end if;
  execute replace(pg_get_functiondef(to_regprocedure('api.schule_reise_karte(text, jsonb)')), 'schule.ueb_s1_karte(schule.ist_leiter(p_schluessel), v_l); /* UEB-S1 */', 'schule.reise_karte(v_l);');
  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('api.schule_reise_karte(text, jsonb)'));
  if ((length(d) - length(replace(d, 'schule.reise_karte(v_l);', ''))) / 24) <> 1 or position('UEB-S1' in d) > 0 then raise exception 'UEB-S1 RÜCKNAHME ABBRUCH – nichts geändert: Rücknahme nicht gelungen'; end if;
  raise notice 'UEB-S1 zurückgenommen (md5(prosrc) % -> %; md5(pg_get_functiondef) jetzt %)', v_md5, md5(d), md5(pg_get_functiondef(to_regprocedure('api.schule_reise_karte(text, jsonb)')));
end $ub1r$;
