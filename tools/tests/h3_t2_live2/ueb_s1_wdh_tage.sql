CREATE OR REPLACE FUNCTION schule.ueb_s1_wdh_tage(p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- UEB-S1: Wiederholungs-Leiste. tage = 15 KALENDERtage des Kindes (Ortstag, schule.heute_tag): Index 0-6 die 7 Tage davor, Index 7 heute, Index 8-14 die 7 Tage danach.
-- Vergangenheit/heute aus schule.wdh_runde / wdh_runde_etappe: in_runde = Etappen der Runde, gemacht = davon bearbeitet, faellig = wdh_runde.faellig (ALLE an dem Tag
--   fälligen inklusive liegen gebliebener), liegen_geblieben = faellig - gemacht (>= 0), uebertrag = liegen_geblieben des Vortags (erster Tag: 0, Vortag nicht im Fenster
--   -> er wird mitgelesen), neu_faellig = faellig - uebertrag (>= 0; Mischkarten/freiwillige Wiederholungen am Vortag machen das nur näherungsweise).
--   Tag OHNE Runde (runde false): nichts bekannt über neu fällige -> neu_faellig 0, Übertrag bleibt liegen. Heute ohne Runde: faellig live (karte_faellig), in_runde = Rundengröße.
-- Zukunft (voraussichtlich true): Annahme JEDER Tag ist Lerntag und JEDE Runde wird voll gemacht; heutige Runde gilt als gemacht. Je Etappe: karte_wdh_in (Lerntage bis fällig),
--   nach einer simulierten bestandenen Wiederholung der nächste Abstand 1/3/7/14/30 (mit Erlass wie karte_wdh_ereignis, WD-6). Runde = schule.wdh_runde_groesse, älteste zuerst.
-- Kopfwerte: rueckstand_heute = liegen_geblieben heute, rueckstand_vor_7 = liegen_geblieben vor 7 Tagen, abbau_lerntage = Zahl der Lerntage ab heute (heute zählt), nach denen
--   bei voller Runde nichts mehr liegt (0 = kein Rückstand, null = in 90 Tagen nicht), faellig_7 = Summe neu_faellig der 7 Tage danach, schaffbar_7 = 7 x runde_max,
--   verteilung = nächste anstehende Wiederholung je Etappe nach A-E (ohne abgelegte), schleifen_anzahl null (Stufe 2).
declare
  v_heute date := schule.heute_tag(p_l);
  v_klasse int := (select l.klasse from schule.lernender l where l.id = p_l);
  v_max int := case when coalesce(v_klasse, 99) <= 6 then schule.wd_regel('wdh_runde_max_bis_kl6', 10) else schule.wd_regel('wdh_runde_max', 12) end;
  v_sprmax int := schule.wd_regel('wdh_spruenge_max', 2);
  v_gap int[] := array[1, 3, 7, 14, 30];
  p_run boolean[] := array_fill(false, array[9]); p_fa int[] := array_fill(0, array[9]); p_in int[] := array_fill(0, array[9]); p_gem int[] := array_fill(0, array[9]);
  p_ne int[] := array_fill(0, array[9]); p_ue int[] := array_fill(0, array[9]); p_li int[] := array_fill(0, array[9]);
  f_ne int[] := array_fill(0, array[7]); f_ue int[] := array_fill(0, array[7]); f_in int[] := array_fill(0, array[7]); f_li int[] := array_fill(0, array[7]);
  w record; k record; j int; x int; d int; s int; e int; n int; v_n_due int := 0; v_gespeichert boolean;
  i_off int[] := '{}'; i_st int[] := '{}'; i_erst boolean[] := '{}'; i_erl int[] := '{}'; i_spr int[] := '{}'; i_akt boolean[] := '{}'; i_due boolean[] := '{}'; i_heute boolean[] := '{}';
  vt int[] := array[0, 0, 0, 0, 0]; v_c int := 0; n_i int := 0; pick int[]; v_fae int; v_neu int; v_abbau int; v_lt date[]; v_tage jsonb := '[]'::jsonb; v_f7 int := 0;
begin
  v_lt := array(select lt.datum from schule.lerntag lt where lt.lernender_id = p_l and lt.fach = 'Mathematik' and lt.datum between v_heute - 8 and v_heute);
  for w in select r.tag, r.faellig,
                  (select count(*)::int from schule.wdh_runde_etappe e where e.lernender_id = r.lernender_id and e.tag = r.tag) n,
                  (select count(*)::int from schule.wdh_runde_etappe e where e.lernender_id = r.lernender_id and e.tag = r.tag and e.bearbeitet_am is not null) g
             from schule.wdh_runde r where r.lernender_id = p_l and r.tag between v_heute - 8 and v_heute loop
    j := (w.tag - (v_heute - 8)) + 1; p_run[j] := true; p_fa[j] := w.faellig; p_in[j] := w.n; p_gem[j] := w.g;
  end loop;
  v_gespeichert := p_run[9];
  -- Etappen im Takt (sitzt, nicht abgelegt)
  for k in select ks.einheit_id, ks.lernziel, ks.wdh_stufe, ks.faellig_am, ks.wdh_erlass, coalesce(ks.wdh_sprung, 0) spr, schule.karte_faellig(ks) due, schule.karte_wdh_in(ks) win,
                  (ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4) abg,
                  (ks.wdh_erlass is null and ks.sitzt_am is not null) erst,
                  case when ks.gesetzt_am is null and ks.wdh_gesetzt_am is null and not coalesce(ks.landung->>'wieder_gelandet' = 'true', false)
                            and schule.ueb_zeit(ks.landung->>'am') is not distinct from ks.sitzt_am
                       then case ks.landung_art when 'direkt' then schule.wd_regel('wdh_erlass_direkt', 2) when 'sauber' then schule.wd_regel('wdh_erlass_sauber', 1) end end erl,
                  exists (select 1 from schule.wdh_runde_etappe e where e.lernender_id = p_l and e.tag = v_heute and e.einheit_id = ks.einheit_id and e.lernziel = ks.lernziel) in_heute,
                  (select (coalesce(l.zeitzone, 'Europe/Berlin')) from schule.lernender l where l.id = p_l) tz
             from schule.karte_stand ks where ks.lernender_id = p_l and ks.sitzt
            order by ks.faellig_am nulls first, ks.wdh_stufe, ks.einheit_id, ks.lernziel loop
    if k.abg then continue; end if;
    vt[least(greatest(k.wdh_stufe, 0), 4) + 1] := vt[least(greatest(k.wdh_stufe, 0), 4) + 1] + 1;
    n_i := n_i + 1;
    i_st := i_st || k.wdh_stufe::int; i_erst := i_erst || coalesce(k.erst, false); i_erl := i_erl || coalesce(k.erl, 0); i_spr := i_spr || k.spr::int;
    i_due := i_due || coalesce(k.due, false); i_heute := i_heute || coalesce(k.in_heute, false);
    if coalesce(k.due, false) then i_off := i_off || 0; i_akt := i_akt || true; v_n_due := v_n_due + 1;
    elsif k.win is not null then i_off := i_off || k.win; i_akt := i_akt || true;
    elsif k.faellig_am is not null then i_off := i_off || greatest(1, (k.faellig_am at time zone k.tz)::date - v_heute); i_akt := i_akt || true;
    else i_off := i_off || 0; i_akt := i_akt || false; end if;
  end loop;
  -- heute ohne gespeicherte Runde: live
  if not v_gespeichert then
    p_fa[9] := v_n_due; p_in[9] := least(schule.wdh_runde_groesse(p_l, v_n_due), v_n_due); p_gem[9] := 0; p_run[9] := true;
  end if;
  -- Vergangenheit und heute durchrechnen
  for j in 1..9 loop
    p_ue[j] := case when j = 1 then 0 else p_li[j - 1] end;
    if p_run[j] then
      p_ne[j] := greatest(p_fa[j] - p_ue[j], 0); p_li[j] := greatest(p_fa[j] - p_gem[j], 0);
    else
      p_ne[j] := 0; p_in[j] := 0; p_gem[j] := 0; p_li[j] := p_ue[j];
    end if;
  end loop;
  -- Vorschau: D = 0 (heute, Runde gilt als gemacht), dann bis 90 Tage; Abbau = erster Tag mit liegen_geblieben 0
  v_abbau := null;
  for d in 0..90 loop
    if d = 0 then
      pick := array(select q.idx::int from unnest(i_due) with ordinality q(b, idx)
                     where q.b and ((v_gespeichert and i_heute[q.idx]) or (not v_gespeichert and false)) order by q.idx);
      if not v_gespeichert then
        pick := (select coalesce(array_agg(t.idx order by t.idx), '{}') from (select q.idx::int from unnest(i_due) with ordinality q(b, idx) where q.b order by q.idx limit p_in[9]) t);
      end if;
      v_fae := v_n_due; v_neu := 0;
    else
      v_fae := (select count(*) from unnest(i_off) with ordinality q(o, idx) where i_akt[q.idx] and q.o <= d);
      v_neu := (select count(*) from unnest(i_off) with ordinality q(o, idx) where i_akt[q.idx] and q.o = d);
      n := least(schule.wdh_runde_groesse(p_l, v_fae), v_fae);
      pick := (select coalesce(array_agg(t.idx order by t.o, t.idx), '{}') from (select q.o, q.idx::int idx from unnest(i_off) with ordinality q(o, idx)
                where i_akt[q.idx] and q.o <= d order by q.o, q.idx limit n) t);
    end if;
    if d between 1 and 7 then
      f_ne[d] := v_neu; f_ue[d] := v_fae - v_neu; f_in[d] := coalesce(cardinality(pick), 0); f_li[d] := v_fae - coalesce(cardinality(pick), 0); v_f7 := v_f7 + v_neu;
    end if;
    if v_abbau is null and v_fae - coalesce(cardinality(pick), 0) <= 0 then v_abbau := d + 1; end if;
    if d >= 7 and v_abbau is not null then exit; end if;
    -- die gewählten bestehen: nächste Stufe und Abstand
    foreach x in array pick loop
      if i_st[x] >= 4 then i_akt[x] := false;
      else
        s := i_st[x] + 1;
        if i_erst[x] then
          e := least(greatest(coalesce(i_erl[x], 0), 0), greatest(v_sprmax - i_spr[x], 0), 4 - s);
          if e > 0 then s := s + e; i_spr[x] := i_spr[x] + e; end if;
          i_erst[x] := false;
        end if;
        i_st[x] := s; i_off[x] := d + v_gap[s + 1];
      end if;
    end loop;
  end loop;
  if p_li[9] = 0 then v_abbau := 0; end if;
  for j in 2..9 loop
    v_tage := v_tage || jsonb_build_array(jsonb_build_object('datum', v_heute - (9 - j), 'lerntag', (v_heute - (9 - j)) = any(v_lt),
      'neu_faellig', p_ne[j], 'uebertrag', p_ue[j], 'in_runde', p_in[j], 'gemacht', p_gem[j], 'liegen_geblieben', p_li[j], 'runde_max', v_max,
      'runde', case when j = 9 then v_gespeichert else p_run[j] end, 'voraussichtlich', false));
  end loop;
  for d in 1..7 loop
    v_tage := v_tage || jsonb_build_array(jsonb_build_object('datum', v_heute + d, 'lerntag', true, 'neu_faellig', f_ne[d], 'uebertrag', f_ue[d], 'in_runde', f_in[d],
      'gemacht', null, 'liegen_geblieben', f_li[d], 'runde_max', v_max, 'runde', false, 'voraussichtlich', true));
  end loop;
  return jsonb_build_object('tage', v_tage, 'rueckstand_heute', p_li[9], 'rueckstand_vor_7', p_li[2], 'abbau_lerntage', v_abbau, 'faellig_7', v_f7,
    'schaffbar_7', 7::bigint * v_max, 'verteilung', jsonb_build_object('A', vt[1], 'B', vt[2], 'C', vt[3], 'D', vt[4], 'E', vt[5]), 'schleifen_anzahl', null);
end;
$function$
