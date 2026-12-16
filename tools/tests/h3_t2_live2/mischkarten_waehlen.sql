CREATE OR REPLACE FUNCTION schule.mischkarten_waehlen(p_lernender bigint, p_einheit bigint, p_anzahl integer DEFAULT 8)
 RETURNS jsonb
 LANGUAGE sql
 SET search_path TO ''
AS $function$
  with ich as (select coalesce(ist_test, false) test from schule.lernender where id = p_lernender),
  hier as (select b.kontinent_id from schule.einheit e join schule.block b on b.id = e.block_id where e.id = p_einheit),
  kand as (
    select k.einheit_id, k.lernziel, e.inhalt, b.stadt, schule.karte_faellig(k) faellig, k.faellig_am, k.wdh_stufe, -- WD-3; WD-6: Alter der Fälligkeit
           case when k.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select kontinent_id from hier) then 'kontinent' else 'aelter' end quelle,
           schule.wdh_aufgabe_waehlen(p_lernender, k.einheit_id, k.lernziel, true) aufgabe_id -- WD-S 3: frisch, nie aus den letzten 3 Lerntagen
      from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.block b on b.id = e.block_id
     where k.lernender_id = p_lernender and k.sitzt
       and not schule.etappe_heute_beantwortet(p_lernender, k.einheit_id, k.lernziel) -- WD-S 3: keine Etappe von heute
       and (e.status in ('geprueft', 'freigegeben') or (e.status = 'entwurf' and (select test from ich))))
  select coalesce(jsonb_agg(x.j order by x.vorrang, x.f_am nulls first, x.f_stufe, x.f_e, x.f_lz, x.rang, x.zufall), '[]'::jsonb) from (
    select schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', kand.einheit_id, 'quelle', kand.quelle, 'faellig', kand.faellig, 'stadt', kand.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(kand.inhalt->'etappen') et where et->>'lernziel' = kand.lernziel limit 1)) j,
           case when kand.faellig then 0 else 1 end vorrang, case kand.quelle when 'flug' then 1 when 'kontinent' then 2 else 3 end rang, random() zufall,
           -- WD-6: fällige flugübergreifend, die am längsten fälligen zuerst (faellig_am, Stufe, Etappe – wie wdh_runde_holen); sonst wie bisher
           case when kand.faellig then kand.faellig_am end f_am, case when kand.faellig then kand.wdh_stufe end f_stufe,
           case when kand.faellig then kand.einheit_id end f_e, case when kand.faellig then kand.lernziel end f_lz
      from kand join schule.aufgabe a on a.id = kand.aufgabe_id
     order by vorrang, f_am nulls first, f_stufe, f_e, f_lz, rang, zufall limit p_anzahl) x;
$function$
