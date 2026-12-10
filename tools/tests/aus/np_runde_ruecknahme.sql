-- NP-RUNDE Rücknahme: stellt die fünf ursprünglichen Funktionen wieder her, entfernt Trigger, neue Funktionen und Regeln. Offene (unbeantwortete) Nachprüf-Zeilen der Runden werden mit
-- Korrektur von wdh_runde.ziel gelöscht. Die Spalte wdh_runde_etappe.np_aufgabe_id bleibt (harmlos, leer). Weiche: nur wenn alle fünf im NP-RUNDE-Stand sind, sonst Abbruch.
do $nprr$
declare r record; m text; z text[] := '{}'; v_ee boolean;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel_katalog') is not null then   -- EINST-NP (Katalogzeile der Regel) zuerst zurücknehmen; dynamisch, damit es ohne EINST-S1 nicht schon beim Parsen scheitert
    execute 'select exists (select 1 from schule.regel_katalog c where c.schluessel = ''cockpit_np_runde_max'')' into v_ee;
    if v_ee then raise exception 'NP-RUNDE RÜCKNAHME ABBRUCH – nichts geändert: EINST-NP ist eingespielt (Katalogzeile cockpit_np_runde_max); zuerst EINST-NP zurücknehmen'; end if;
  end if;
  for r in select * from (values ('schule.versuch_buchen(schule.versuch)', '2ca579689b6fb904b5c1c9df6e472bc6', 'schule.versuch_buchen_np0(schule.versuch)'), ('schule.wdh_runde_holen(bigint,date)', 'ecd5becda7eac6ab4293d06b4dfd10ca', 'schule.wdh_runde_holen_np0(bigint,date)'), ('schule.wdh_aufgabe_waehlen(bigint,bigint,text,boolean)', 'ef5b98323d495c1da9e28b0b30d561a5', 'schule.wdh_aufgabe_waehlen_np0(bigint,bigint,text,boolean)'),
      ('schule.cockpit_np_karten(bigint,bigint)', '7f9446ee80a150c4d882f7a826dbf8cf', 'schule.cockpit_np_karten_np0(bigint,bigint)'), ('schule.cockpit_nachpruefung(bigint,bigint,text,timestamptz,smallint,bigint[])', 'd4d8d985103b850c9d64efe22a39db78', 'schule.cockpit_nachpruefung_np0(bigint,bigint,text,timestamptz,smallint,bigint[])')) v(s, neu, np0) loop
    select md5(p.prosrc) into m from pg_proc p where p.oid = to_regprocedure(r.s);
    if m is distinct from r.neu or to_regprocedure(r.np0) is null then z := z || r.s; end if;
  end loop;
  if cardinality(z) > 0 then raise exception 'NP-RUNDE RÜCKNAHME ABBRUCH – nichts geändert, nicht im NP-RUNDE-Stand: %', array_to_string(z, '; '); end if;
  drop trigger if exists karte_np_takt on schule.karte_stand;
  update schule.wdh_runde w set ziel = greatest(w.ziel - x.n, 0) from (select lernender_id, tag, count(*) n from schule.wdh_runde_etappe where np_aufgabe_id is not null and bearbeitet_am is null group by 1, 2) x
   where w.lernender_id = x.lernender_id and w.tag = x.tag;
  delete from schule.wdh_runde_etappe where np_aufgabe_id is not null and bearbeitet_am is null;
  drop function schule.versuch_buchen(schule.versuch); drop function schule.wdh_runde_holen(bigint, date); drop function schule.wdh_aufgabe_waehlen(bigint, bigint, text, boolean); drop function schule.cockpit_np_karten(bigint, bigint);
  drop function schule.cockpit_nachpruefung(bigint, bigint, text, timestamptz, smallint, bigint[]);
  alter function schule.versuch_buchen_np0(schule.versuch) rename to versuch_buchen;
  alter function schule.wdh_runde_holen_np0(bigint, date) rename to wdh_runde_holen;
  alter function schule.wdh_aufgabe_waehlen_np0(bigint, bigint, text, boolean) rename to wdh_aufgabe_waehlen;
  alter function schule.cockpit_np_karten_np0(bigint, bigint) rename to cockpit_np_karten;
  alter function schule.cockpit_nachpruefung_np0(bigint, bigint, text, timestamptz, smallint, bigint[]) rename to cockpit_nachpruefung;
  drop function schule.np_runde_ergaenzen(bigint, date); drop function schule.np_runde_ab(); drop function schule.karte_np_takt();
  delete from schule.regel where schluessel in ('cockpit_np_runde', 'cockpit_np_runde_max', 'cockpit_np_runde_ab');
  update schule.regel set wert = '10' where schluessel = 'cockpit_nachpruefung_lerntage' and wert = '7'::jsonb;
  raise notice 'NP-RUNDE Rücknahme: fertig';
end $nprr$;
