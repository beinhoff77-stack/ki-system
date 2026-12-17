CREATE OR REPLACE FUNCTION schule.wdh_runde_holen_np0(p_l bigint, p_tag date)
 RETURNS void
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare v_faellig int; v_da int; v_ziel int; v_alt int;
begin
  perform schule.wdh_runde_sperre(p_l);   -- WD-5 2: nicht gleichzeitig mit Neuverteilung/Rückweg der Staffel
  if exists (select 1 from schule.wdh_runde where lernender_id = p_l and tag = p_tag) then return; end if;
  if to_regclass('pg_temp.wd3_kand') is null then
    create temp table wd3_kand (einheit_id bigint, lernziel text, fehler boolean, faellig_am timestamptz, wdh_stufe int, da boolean) on commit drop;
  end if;
  truncate wd3_kand;  -- nur die Hilfstabelle dieser Sitzung
  insert into wd3_kand select k.einheit_id, k.lernziel, schule.wdh_fehler(k), k.faellig_am, k.wdh_stufe, schule.wdh_aufgabe_da(p_l, k.einheit_id, k.lernziel)
    from schule.karte_stand k where k.lernender_id = p_l and schule.karte_faellig(k);
  select count(*), count(*) filter (where c.da) into v_faellig, v_da from wd3_kand c;
  v_ziel := least(schule.wdh_runde_groesse(p_l, v_faellig), v_da);
  v_alt := ceil(v_ziel / 3.0)::int;                         -- mindestens ein Drittel für die am längsten fälligen
  insert into schule.wdh_runde (lernender_id, tag, ziel, faellig) values (p_l, p_tag, v_ziel, v_faellig) on conflict do nothing;
  if not found then return; end if;                         -- gleichzeitig von einem anderen Gerät angelegt
  insert into schule.wdh_runde_etappe (lernender_id, tag, nr, einheit_id, lernziel)
  with da as (select * from wd3_kand c where c.da),
  alt as (select d.* from da d order by d.faellig_am nulls first, d.wdh_stufe, d.einheit_id, d.lernziel limit v_alt),
  rest as (select d.* from da d where not exists (select 1 from alt x where x.einheit_id = d.einheit_id and x.lernziel = d.lernziel)
            order by d.fehler desc, d.faellig_am nulls first, d.wdh_stufe, d.einheit_id, d.lernziel limit greatest(v_ziel - v_alt, 0)),
  wahl as (select * from alt union all select * from rest)
  select p_l, p_tag, row_number() over (order by w.fehler desc, w.faellig_am nulls first, w.wdh_stufe, w.einheit_id, w.lernziel), w.einheit_id, w.lernziel from wahl w;
  perform schule.wdh_runde_pruefen(p_l, p_tag);
end $function$
