CREATE OR REPLACE FUNCTION schule.ueb_s2_spruenge(p_l bigint)
 RETURNS jsonb
 LANGUAGE plpgsql
 STABLE
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- UEB-S2: Belege für die Herkunft einer bestandenen Wiederholung: {"s": {"<einheit_id>:<lernziel>": [Zeitpunkte]} oder null, "a": ["<einheit_id>:<lernziel>", …] oder null}.
--   s = Flugtest-Sprünge aus schule.wdh_test_sprung (WD-6: je Testsitzung und Etappe höchstens eine Buchung durch eine richtige Testaufgabe; die Zeile entsteht nur, wenn wirklich
--       gebucht wurde; am = Zeitpunkt der Buchung); null, wenn die Tabelle (oder testsitzung) fehlt.
--   rw0 = heutiger Wert der Regel wdh_rueckfall (0 = kein Rückfall, WDH-R2; 1 = alte Rückfallregel); rp = Änderungsprotokoll dieser Regel aus schule.regel_protokoll (EINST-S1: am, alt, neu) oder null, wenn es das nicht gibt.
--   a = Etappen, die schon einmal abgelegt waren (schule.abgelegt, bezug etappe:<einheit>:<lernziel>; bleibt auch, wenn die Etappe später per Rückfall wieder in den Takt kam); null, wenn die Tabelle fehlt.
declare v jsonb; w jsonb; rp jsonb;
begin
  if to_regclass('schule.regel_protokoll') is not null then
    execute $q$select coalesce(jsonb_agg(jsonb_build_object('am', p.am, 'alt', p.alt, 'neu', p.neu) order by p.am), '[]'::jsonb) from schule.regel_protokoll p where p.schluessel = 'wdh_rueckfall'$q$ into rp;
  end if;
  if to_regclass('schule.wdh_test_sprung') is not null and to_regclass('schule.testsitzung') is not null then
    execute $q$select coalesce(jsonb_object_agg(q.k, q.t), '{}'::jsonb) from (
                 select s.einheit_id::text || ':' || s.lernziel k, jsonb_agg(s.am order by s.am) t
                   from schule.wdh_test_sprung s join schule.testsitzung ts on ts.id = s.testsitzung_id where ts.lernender_id = $1 group by 1) q$q$ into v using p_l;
  end if;
  if to_regclass('schule.abgelegt') is not null then
    execute $q$select coalesce(jsonb_agg(substring(g.bezug from 8)), '[]'::jsonb) from schule.abgelegt g where g.lernender_id = $1 and g.bezug like 'etappe:%'$q$ into w using p_l;
  end if;
  return jsonb_build_object('s', v, 'a', w, 'rw0', schule.wd_regel('wdh_rueckfall', 0), 'rp', rp);
end;
$function$;
