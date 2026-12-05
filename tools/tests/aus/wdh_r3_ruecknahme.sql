-- WDH-R3 RÜCKNAHME – setzt Etappen aus schule.wdh_zurueckgabe_sicherung (lauf wdh_r3) zurück, aber NUR solche, die seither unverändert sind
-- (die vier Spalten = „nachher“ der Sicherung); die übrigen werden gemeldet und bleiben. Sterne wurden nicht gebucht, also auch keine Gegenbuchung.
-- Erzeugt von tools/tests/wdh_r3_einspielen.py. Zweitlauf: nichts mehr zu tun. Ein erneutes Einspielen nach der Rücknahme ist nicht vorgesehen (Sicherungszeilen bleiben).
-- Kein DROP, kein DELETE. Eine do-Anweisung. Prüft laufende Tests und Übungen (vorab und unter den Sperren) und sperrt nur die noch offenen Sicherungskarten:
-- Kind-Zeile (wartet bis lock_timeout 3 s), Rundensperre per try-lock, Karten FOR UPDATE NOWAIT – auf Karten und Runde wird nie gewartet, belegt = sofortiger Abbruch ohne Änderung.
do $wr3z$
declare z record; n int := 0; n_b int := 0; v_bleibt text := ''; v_k bigint[];
begin
  perform set_config('lock_timeout', '3s', true);
  if to_regclass('schule.wdh_zurueckgabe_sicherung') is null then raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: WDH-R3 ist nicht eingespielt'; end if;
  -- Sperrreihenfolge wie das Einspielen: Kind-Zeile (FOR NO KEY UPDATE, wie dort begründet), Rundensperre, Karten
  -- Vorabprüfung (nur früher Abbruch; unter den Sperren wiederholt)
  if exists (select 1 from schule.versuch v where v.lernender_id in (select lernender_id from schule.wdh_zurueckgabe_sicherung where lauf = 'wdh_r3' and zurueck_am is null) and v.am > now() - interval '15 minutes')
     or exists (select 1 from schule.testsitzung t where t.lernender_id in (select lernender_id from schule.wdh_zurueckgabe_sicherung where lauf = 'wdh_r3' and zurueck_am is null) and t.status = 'laeuft') then
    raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: ein Kind übt gerade oder ein Test läuft – später erneut'; end if;
  begin
    perform 1 from schule.lernender l where l.id in (select lernender_id from schule.wdh_zurueckgabe_sicherung where lauf = 'wdh_r3' and zurueck_am is null) order by l.id for no key update;
  exception when lock_not_available then
    raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: Sperrkonflikt (Kind gerade in Benutzung) – später erneut';
  end;
  for z in select distinct lernender_id from schule.wdh_zurueckgabe_sicherung where lauf = 'wdh_r3' and zurueck_am is null order by 1 loop
    if not pg_try_advisory_xact_lock(hashtext('schule.wdh_runde'), z.lernender_id::int) then
      raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: Runde belegt (Rundenbildung läuft gerade) – später erneut'; end if;
  end loop;
  begin
    perform 1 from schule.karte_stand k join schule.wdh_zurueckgabe_sicherung s on s.lernender_id = k.lernender_id and s.einheit_id = k.einheit_id and s.lernziel = k.lernziel
     where s.lauf = 'wdh_r3' and s.zurueck_am is null order by k.lernender_id, k.einheit_id, k.lernziel for update of k nowait;
  exception when lock_not_available then
    raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: Karte belegt – ein Kind antwortet gerade; nichts geändert';
  end;
  v_k := array(select distinct lernender_id from schule.wdh_zurueckgabe_sicherung where lauf = 'wdh_r3' and zurueck_am is null);
  if exists (select 1 from schule.versuch v where v.lernender_id = any(v_k) and v.am > now() - interval '15 minutes')
     or exists (select 1 from schule.testsitzung t where t.lernender_id = any(v_k) and t.status = 'laeuft') then
    raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: ein Kind übt gerade oder ein Test läuft – später erneut'; end if;
  for z in select s.* from schule.wdh_zurueckgabe_sicherung s where s.lauf = 'wdh_r3' and s.zurueck_am is null order by s.lernender_id, s.einheit_id, s.lernziel loop
    if (select jsonb_build_object('wdh_stufe', k.wdh_stufe, 'wdh_lerntage', k.wdh_lerntage, 'faellig_am', k.faellig_am, 'wdh_ab', k.wdh_ab)
          from schule.karte_stand k where k.lernender_id = z.lernender_id and k.einheit_id = z.einheit_id and k.lernziel = z.lernziel) is distinct from z.nachher then
      n_b := n_b + 1; v_bleibt := v_bleibt || ' ' || z.lernender_id || '/' || z.einheit_id || '/' || z.lernziel; continue;
    end if;
    update schule.karte_stand set wdh_stufe = (z.vorher->>'wdh_stufe')::smallint, wdh_lerntage = (z.vorher->>'wdh_lerntage')::smallint,
           faellig_am = (z.vorher->>'faellig_am')::timestamptz, wdh_ab = (z.vorher->>'wdh_ab')::timestamptz
     where lernender_id = z.lernender_id and einheit_id = z.einheit_id and lernziel = z.lernziel;
    update schule.wdh_zurueckgabe_sicherung set zurueck_am = now() where lauf = z.lauf and lernender_id = z.lernender_id and einheit_id = z.einheit_id and lernziel = z.lernziel;
    n := n + 1;
  end loop;
  raise notice 'WDH-R3 RÜCKNAHME % Etappen zurückgesetzt, % seither verändert und belassen:%', n, n_b, left(v_bleibt, 300);
end $wr3z$;
