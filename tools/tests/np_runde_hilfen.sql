-- Testhilfen (Schema t): Stand-Abzug mit relativen Zeiten (now() ist je Szenario fest) und Tageswechsel.
create schema t;
create function t.mask(j jsonb) returns jsonb language sql stable as $$
  select coalesce(jsonb_object_agg(e.key, case when jsonb_typeof(e.value) = 'string' and e.value #>> '{}' ~ '^\d{4}-\d\d-\d\d[ T]\d\d:' then to_jsonb(round(extract(epoch from ((e.value #>> '{}')::timestamptz - now()))))
       when jsonb_typeof(e.value) in ('object', 'array') then regexp_replace(e.value::text, '"\d{4}-\d\d-\d\d[T ][^"]*"', '"TS"')::jsonb else e.value end), '{}') from jsonb_each(j) e $$;
create function t.dump(l bigint) returns jsonb language sql stable as $$ select jsonb_build_object(
  'karte', (select coalesce(jsonb_object_agg(k.einheit_id || '/' || k.lernziel, t.mask(to_jsonb(k))), '{}') from schule.karte_stand k where k.lernender_id = l),
  'sterne', (select coalesce(jsonb_agg(jsonb_build_array(s.grund, s.menge, regexp_replace(s.bezug, ':[0-9]{9,}$', ':TS')) order by s.grund, s.bezug), '[]') from schule.sterne s where s.lernender_id = l),
  'runde', (select coalesce(jsonb_agg((to_jsonb(w) - 'angelegt_am' - 'fertig_am') || jsonb_build_object('fertig', w.fertig_am is not null) order by w.tag), '[]') from schule.wdh_runde w where w.lernender_id = l),
  'etappe', (select coalesce(jsonb_agg((to_jsonb(r) - 'np_aufgabe_id' - 'bearbeitet_am') || jsonb_build_object('bearbeitet', r.bearbeitet_am is not null) order by r.tag, r.nr), '[]') from schule.wdh_runde_etappe r where r.lernender_id = l),
  'versuch', (select coalesce(jsonb_agg(jsonb_build_array(v.aufgabe_id, v.richtig, v.hilfe, v.anlauf, v.misch, v.wertung_fest, v.wertung_offen) order by v.id), '[]') from schule.versuch v where v.lernender_id = l)) $$;
create function t.shift(n int) returns void language plpgsql as $$ declare iv interval := make_interval(days => n); c text; begin
  select conname into c from pg_constraint where conrelid = 'schule.wdh_runde_etappe'::regclass and contype = 'f';
  if c is not null then execute format('alter table schule.wdh_runde_etappe drop constraint %I', c); end if;
  update schule.versuch set am = am - iv; update schule.cockpit_np_erstwert set am = am - iv, zeile_am = zeile_am - iv; update schule.lerntag set datum = datum - n - 5000; update schule.lerntag set datum = datum + 5000;
  update schule.karte_stand set sitzt_am = sitzt_am - iv, faellig_am = faellig_am - iv, zuletzt = zuletzt - iv, wdh_ab = wdh_ab - iv, geoeffnet_am = geoeffnet_am - iv;
  update schule.cockpit_besprechung_etappe set besprochen_am = besprochen_am - iv, hinzugefuegt_am = hinzugefuegt_am - iv;
  update schule.misch_ausgabe set ausgegeben_am = ausgegeben_am - iv;
  update schule.wdh_runde set tag = tag - n - 5000, angelegt_am = angelegt_am - iv, fertig_am = fertig_am - iv; update schule.wdh_runde set tag = tag + 5000;
  update schule.wdh_runde_etappe set tag = tag - n - 5000, bearbeitet_am = bearbeitet_am - iv; update schule.wdh_runde_etappe set tag = tag + 5000;
  alter table schule.wdh_runde_etappe add foreign key (lernender_id, tag) references schule.wdh_runde (lernender_id, tag);
  update schule.regel set wert = to_jsonb(((wert #>> '{}')::date - n)::text) where schluessel = 'cockpit_np_runde_ab';
end $$;
create function t.seed(due boolean default false) returns void language plpgsql as $$ begin
  insert into schule.lernender (id, klasse, zeitzone) values (1, 5, 'UTC'), (2, 8, 'UTC'), (3, 8, 'UTC');
  insert into schule.block values (1, 'Stadt', 1); insert into schule.thema values (1, 'Mathematik');
  insert into schule.einheit values (1, 'freigegeben', (select jsonb_build_object('etappen', jsonb_agg(jsonb_build_object('lernziel', 'e' || i, 'titel', 'Etappe ' || i))) from generate_series(1, 12) i), 1, 1);
  insert into schule.aufgabe select 1000 * i + j, 1, 'e' || i, 'uebung', 2 + (j % 2), 'x', true, null, null, null, null, null, null, null, null from generate_series(1, 12) i, generate_series(1, 14) j;
  insert into schule.regel values ('wdh_sperre_lerntage', '3', 'x'), ('cockpit_nachpruefung_anzahl', '3', 'x'), ('cockpit_nachpruefung_richtig', '2', 'x'), ('cockpit_nachpruefung_lerntage', '7', 'x'), ('cockpit_nachpruefung_je_lerntag', '3', 'x'), ('wdh_test_arten', '["blocktest"]', 'x');
  insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, wdh_ab, wdh_lerntage, faellig_am, zuletzt, landung_art, folge, richtig)
    select 1, 1, 'e' || i, true, now() - interval '30 days', 2, now() - interval '1 day', 30, now() + interval '29 days', now() - interval '1 day', 'sauber', 3, 5 from generate_series(1, 8) i;
  insert into schule.lerntag select 1, 'Mathematik', current_date - i, 'UTC' from generate_series(1, 4) i;
  insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am, stufe, neue_aufgabe_id, fehler_aufgaben, besprochen_am)
    select 1, 1, 1, 'e' || i, now() - interval '4 days', 3, 1000 * i + 3, array[1000 * i + 1, 1000 * i + 2], now() - interval '4 days' + i * interval '1 minute' from generate_series(1, 4) i;
  if due then update schule.karte_stand set wdh_lerntage = 1, wdh_ab = now() - interval '3 days', faellig_am = now() - interval '2 days' where lernender_id = 1 and lernziel in ('e4', 'e6'); end if;
  insert into schule.regel values ('cockpit_np_runde_ab', to_jsonb((current_date - 5)::text), 'x') on conflict (schluessel) do update set wert = excluded.wert;
end $$;
