-- WDH-R1 RÜCKNAHME – setzt Etappen aus schule.wdh_rueckwirkung_sicherung (lauf wdh_r1) zurück, aber NUR solche, die seither unverändert sind
-- (Stand = „nachher“ der Sicherung); die übrigen werden gemeldet und bleiben. Sterne: Gegenbuchung (grund korrektur_hand, negative Menge, bezug wdh_r1_zurueck:…).
-- Erzeugt von tools/tests/wdh_r1_einspielen.py. Zweitlauf: nichts mehr zu tun. Kein DROP, kein DELETE. Eine do-Anweisung; lock_timeout 3 s.
do $wr1z$
declare z record; n int := 0; n_b int := 0; v_m int; v_bleibt text := ''; v_s int := 0;
begin
  perform set_config('lock_timeout', '3s', true);
  if to_regclass('schule.wdh_rueckwirkung_sicherung') is null then raise exception 'WDH-R1 RÜCKNAHME ABBRUCH – nichts geändert: WDH-R1 ist nicht eingespielt'; end if;
  -- erst sperren, dann lesen (wie das Einspielen): Rundensperre je Kind, dann die betroffenen Karten FOR UPDATE in fester Reihenfolge; Sperrkonflikt = Abbruch ohne Änderung
  begin
    for z in select distinct lernender_id from schule.wdh_rueckwirkung_sicherung where lauf = 'wdh_r1' and zurueck_am is null order by 1 loop
      perform schule.wdh_runde_sperre(z.lernender_id);
    end loop;
    perform 1 from schule.karte_stand k join schule.wdh_rueckwirkung_sicherung s on s.lernender_id = k.lernender_id and s.einheit_id = k.einheit_id and s.lernziel = k.lernziel
     where s.lauf = 'wdh_r1' and s.zurueck_am is null order by k.lernender_id, k.einheit_id, k.lernziel for update of k;
  exception when lock_not_available then
    raise exception 'WDH-R1 RÜCKNAHME ABBRUCH – nichts geändert: Sperrkonflikt (Karten oder Runde gerade in Benutzung) – später erneut';
  end;
  if exists (select 1 from schule.versuch v where v.lernender_id in (select lernender_id from schule.wdh_rueckwirkung_sicherung where lauf = 'wdh_r1' and zurueck_am is null)
              and v.am > now() - interval '15 minutes') then
    raise exception 'WDH-R1 RÜCKNAHME ABBRUCH – nichts geändert: ein Kind übt gerade – später erneut'; end if;
  for z in select s.* from schule.wdh_rueckwirkung_sicherung s where s.lauf = 'wdh_r1' and s.zurueck_am is null order by s.lernender_id, s.einheit_id, s.lernziel loop
    if (select jsonb_build_object('wdh_stufe', k.wdh_stufe, 'wdh_lerntage', k.wdh_lerntage, 'faellig_am', k.faellig_am, 'wdh_erlass', k.wdh_erlass, 'wdh_sprung', k.wdh_sprung, 'wdh_ab', k.wdh_ab)
          from schule.karte_stand k where k.lernender_id = z.lernender_id and k.einheit_id = z.einheit_id and k.lernziel = z.lernziel) is distinct from z.nachher then
      n_b := n_b + 1; v_bleibt := v_bleibt || ' ' || z.lernender_id || '/' || z.einheit_id || '/' || z.lernziel; continue;
    end if;
    update schule.karte_stand set wdh_stufe = (z.vorher->>'wdh_stufe')::smallint, wdh_lerntage = (z.vorher->>'wdh_lerntage')::smallint, faellig_am = (z.vorher->>'faellig_am')::timestamptz, wdh_erlass = z.vorher->'wdh_erlass', wdh_sprung = (z.vorher->>'wdh_sprung')::smallint, wdh_ab = (z.vorher->>'wdh_ab')::timestamptz
     where lernender_id = z.lernender_id and einheit_id = z.einheit_id and lernziel = z.lernziel;
    v_m := null;
      if z.sterne_menge > 0 then
        insert into schule.sterne (lernender_id, menge, grund, bezug) values (z.lernender_id, -z.sterne_menge, 'korrektur_hand', 'wdh_r1_zurueck:' || z.einheit_id || ':' || z.lernziel)
        on conflict do nothing returning menge into v_m;
      end if;
    update schule.wdh_rueckwirkung_sicherung set zurueck_am = now(), zurueck_sterne = coalesce(v_m, 0)
     where lauf = z.lauf and lernender_id = z.lernender_id and einheit_id = z.einheit_id and lernziel = z.lernziel;
    n := n + 1; v_s := v_s + coalesce(v_m, 0);
  end loop;
  raise notice 'WDH-R1 RÜCKNAHME % Etappen zurückgesetzt, Sterne %, % seither verändert und belassen:%', n, v_s, n_b, left(v_bleibt, 300);
end $wr1z$;
