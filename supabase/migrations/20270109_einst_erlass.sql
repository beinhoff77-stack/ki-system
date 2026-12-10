-- EINST-ERLASS (9.12.2026): wdh_erlass_direkt und wdh_erlass_sauber auf der Einstellungsseite einstellbar (0 bis 2, Schritt 1; 0 = kein Erlass). Nur zwei Katalogzeilen, Revision + 1.
-- Erzeugt von tools/tests/einst_erlass_einspielen.py. Probelauf = diese Datei mit v_probe = true (rollt alles zurück). Nicht angefasst: Funktionen, schule.regel, andere Zeilen.
-- Bindung (sonst Abbruch „nichts geändert“): 9 Funktionen im geprüften Stand, beide Zeilen exakt wie live (14fb6315891b3019bb0cd3be0f64097a) oder schon wie vom Paket (731b991bb49042386c9d3cb69a06aef8), Werte 0 bis 2.
-- Selbstprüfung: genau diese 2 Zeilen geändert, alles andere gleich; einst_setzen im Savepoint (zurückgesetzt): 0, 1, 2 angenommen, -1, 3, 1.5, 1.0, Text, null abgelehnt.
do $ee$
declare
  v_probe boolean := false;   -- true = Probelauf: am Ende ALLES zurückrollen
  k text[] := array['wdh_erlass_direkt', 'wdh_erlass_sauber']; r record; q record; fehler text[] := '{}'; v_z text; v_y jsonb; v_a text; v_b text; v_c text; v_rev int[]; v_n int; v_m text := ''; v_e text := '';
  v_neu constant text := '731b991bb49042386c9d3cb69a06aef8'; v_alt constant text := '14fb6315891b3019bb0cd3be0f64097a'; v_q constant text := 'select (select md5(string_agg((to_jsonb(c) - ''revision'' - ''geaendert_am'')::text, ''|'' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel = any(array[''wdh_erlass_direkt'', ''wdh_erlass_sauber''])), (select md5(string_agg(to_jsonb(c)::text, ''|'' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel <> all(array[''wdh_erlass_direkt'', ''wdh_erlass_sauber''])), (select md5(string_agg(to_jsonb(x)::text, ''|'' order by x.schluessel collate "C")) from schule.regel x)'; v_z1 text; v_a1 text; v_b1 text;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null or to_regclass('schule.regel_schreibauftrag') is null then
    raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: EINST-S1 ist nicht eingespielt'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    ('schule.einst_berechtigt(text)', '0e88595d0336305a8429e4b7c84dbfd5'),
    ('schule.einst_regel_geaendert()', '6a5f10cd9d5cdd43f068fea30ad622b9'),
    ('schule.einst_lesen()', '5f28b5757c2c35c5814626710917db4a'),
    ('schule.einst_setzen(bigint, text, jsonb)', '63e29f2396333868e9c554d7776b6a6c'),
    ('api.schule_einstellungen_lesen(text, jsonb)', 'c9e3ebd4024e185a33644f2a46e32aa0'),
    ('api.schule_einstellungen_setzen(text, jsonb)', 'eeac2ad25bbfc1a84cf1955d135e498a'),
    ('schule.einst_wert_fehler(schule.regel_katalog, jsonb)', 'd51b40cb54023d2cc4f05e4fa0297885'),
    ('schule.wd_regel(text, integer)', 'b2e045da0269f7c06d0c89e96fea1dcf'),
    ('schule.karte_wdh_ereignis()', '80e2d20d3df01cae6795a2be342f19ad')) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()'))
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then fehler := fehler || text 'Trigger nicht wie erwartet'; end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));   -- gleiche Sperre wie die Seite, dann Zeilen in fester Reihenfolge
  perform 1 from schule.regel x where x.schluessel = any(k) order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel for update;
  if (select count(*) from schule.regel_katalog) <> 66 or (select count(*) from schule.regel_katalog c where c.schluessel = any(k)) <> 2 then
    raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: Katalog hat nicht 66 Zeilen oder die zwei Zeilen fehlen'; end if;
  execute v_q into v_z1, v_a, v_b;
  v_z := case v_z1 when v_alt then 'alt' when v_neu then 'neu' else 'abweichend' end;
  if v_z = 'abweichend' then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: die zwei Katalogzeilen sind nicht im erwarteten Ausgangszustand (live 9.12.2026)'; end if;
  for r in select s, x.wert from unnest(k) s left join schule.regel x on x.schluessel = s loop
    if r.wert is null or jsonb_typeof(r.wert) <> 'number' or (r.wert #>> '{}') not in ('0', '1', '2') then fehler := fehler || format('%s: Wert %s ist keine Zahl 0 bis 2', r.s, coalesce(r.wert::text, 'fehlt')); end if;
  end loop;
  if (select count(*) from schule.regel_katalog where schreibbar) <> (case v_z when 'alt' then 17 else 19 end) then fehler := fehler || text 'Zahl der schreibbaren Einträge nicht wie erwartet'; end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  v_rev := array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C");
  if v_z = 'alt' then
    update schule.regel_katalog c set untergruppe = v.ug, einstellbar = v.ei, stufe = v.st, min = v.mi, max = v.ma, schritt = v.sc, schreibbar = v.sb, info = v.info, revision = c.revision + 1 from (values
    ('wdh_erlass_direkt', 'Wiederholungsstufen', 'ja', 1::smallint, '0'::jsonb, '2'::jsonb, '1'::jsonb, true, '{"titel": "Erlass nach direkter Landung", "einheit": "Wiederholungen", "erklaerung": "Wie viele Wiederholungen übersprungen werden, wenn eine Etappe direkt (ohne Fehler) gelandet ist und die erste Wiederholung bestanden wurde. 0 = keine überspringen, 2 = heute: Nach der bestandenen Wiederholung A entfallen B und C, als Nächstes kommt D. Für übersprungene Wiederholungen gibt es heute trotzdem die Wiederholungs-Sterne (eigene Regel, hier nicht einstellbar).", "risiko_grund": "Mit einem höheren Wert wird Gelerntes seltener wiederholt.", "heutiger_wert": 2, "wirkung_hinweis": "Gilt ab der nächsten bestandenen ersten Wiederholung einer Etappe – auch für Etappen, die schon gelandet sind, deren erste Wiederholung aber noch aussteht. Schon gebuchte Erlasse bleiben. Nur bei eigener Landung (nicht gesetzt, nicht wieder gelandet); je Landung entfallen insgesamt höchstens 2 Wiederholungen (nicht einstellbar).", "bereich_geschaetzt": false}'::jsonb),
    ('wdh_erlass_sauber', 'Wiederholungsstufen', 'ja', 1::smallint, '0'::jsonb, '2'::jsonb, '1'::jsonb, true, '{"titel": "Erlass nach sauberer Landung", "einheit": "Wiederholungen", "erklaerung": "Wie viele Wiederholungen übersprungen werden, wenn eine Etappe sauber gelandet ist (nur wenige Fehler) und die erste Wiederholung bestanden wurde. 0 = keine überspringen, 1 = heute: Nach der bestandenen Wiederholung A entfällt B, als Nächstes kommt C. Sinnvoll ist ein Wert, der nicht höher ist als bei direkter Landung.", "risiko_grund": "Mit einem höheren Wert wird Gelerntes seltener wiederholt.", "heutiger_wert": 1, "wirkung_hinweis": "Gilt ab der nächsten bestandenen ersten Wiederholung einer Etappe – auch für Etappen, die schon gelandet sind, deren erste Wiederholung aber noch aussteht. Schon gebuchte Erlasse bleiben. Nur bei eigener Landung (nicht gesetzt, nicht wieder gelandet); je Landung entfallen insgesamt höchstens 2 Wiederholungen (nicht einstellbar).", "bereich_geschaetzt": false}'::jsonb)) v(k, ug, ei, st, mi, ma, sc, sb, info) where c.schluessel = v.k;
    v_m := 'Katalogzeilen geändert (Revision + 1)';
  else v_m := 'schon eingespielt, nichts geändert'; end if;
  -- Selbstprüfung (Erst- und Zweitlauf)
  execute v_q into v_z1, v_a1, v_b1;
  if v_z1 is distinct from v_neu then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: die zwei Zeilen sind nicht wie vom Paket'; end if;
  if v_a1 is distinct from v_a or v_b1 is distinct from v_b or (select count(*) from schule.regel_katalog) <> 66 or (select count(*) from schule.regel_katalog where schreibbar) <> 19 then
    raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: andere Katalogzeilen oder schule.regel haben sich verändert'; end if;
  if array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C") is distinct from
     (select array_agg(x + case v_z when 'alt' then 1 else 0 end) from unnest(v_rev) x) then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: Revision nicht wie erwartet'; end if;
  v_y := schule.einst_lesen();
  if (select count(*) from jsonb_array_elements(v_y->'regeln') e where e->>'schluessel' = any(k) and (e->>'schreibbar')::boolean and e->>'typ' = 'zahl' and e->>'untergruppe' = 'Wiederholungsstufen'
        and (e->>'min')::int = 0 and (e->>'max')::int = 2 and (e->>'schritt')::int = 1 and jsonb_typeof(e->'wert') = 'number' and e->>'titel' is not null and e->>'erklaerung' is not null) <> 2 then
    raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt die zwei Einträge nicht wie erwartet'; end if;
  -- einst_setzen im Savepoint (zurückgesetzt): 0, 1, 2 angenommen; -1, 3, 1.5, 1.0, Text, null abgelehnt, bei Ablehnung bleibt der Wert
  v_n := (select count(*) from schule.regel_protokoll) + (select count(*) from schule.regel_anfrage) + (select count(*) from schule.regel_schreibauftrag);
  begin
    for r in select s from unnest(k) s loop
      for q in select * from (values (1, '0', ''), (2, '1', ''), (3, '2', ''), (4, '-1', 'EINST_BEREICH'), (5, '3', 'EINST_BEREICH'), (6, '1.5', 'EINST_GANZZAHL'), (7, '1.0', 'EINST_GANZZAHL'),
                                      (8, '"1"', 'EINST_TYP'), (9, 'null', 'EINST_NULL_NICHT_ERLAUBT')) t(nr, w, c) loop
        v_c := (select x.wert::text from schule.regel x where x.schluessel = r.s);
        v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'ee-probe-' || r.s || '-' || q.nr, 'bestaetigt', true, 'aenderungen', jsonb_build_array(
                 jsonb_build_object('schluessel', r.s, 'wert', q.w::jsonb, 'revision', (select c.revision from schule.regel_katalog c where c.schluessel = r.s)))));
        if q.c = '' then
          if not coalesce((v_y->>'ok')::boolean, false) or (select x.wert::text from schule.regel x where x.schluessel = r.s) <> q.w then v_e := v_e || format('; %s %s nicht angenommen', r.s, q.w); end if;
        elsif coalesce((v_y->>'ok')::boolean, true) or v_y->'fehler'->0->>'code' is distinct from q.c or (select x.wert::text from schule.regel x where x.schluessel = r.s) <> v_c then
          v_e := v_e || format('; %s %s: %s statt %s', r.s, q.w, coalesce(v_y->'fehler'->0->>'code', 'angenommen'), q.c); end if;
      end loop;
    end loop;
    raise exception 'EE_ZURUECK';
  exception when others then
    if sqlerrm <> 'EE_ZURUECK' then raise; end if;
  end;
  if v_e <> '' then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: einst_setzen verhält sich nicht wie erwartet%', v_e; end if;
  execute v_q into v_z1, v_a1, v_b1;
  if v_z1 is distinct from v_neu or v_b1 is distinct from v_b or v_a1 is distinct from v_a or v_n <> (select count(*) from schule.regel_protokoll) + (select count(*) from schule.regel_anfrage) + (select count(*) from schule.regel_schreibauftrag) then
    raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: der Savepoint hat nicht alles zurückgesetzt'; end if;
  if v_probe then raise exception 'EINST-ERLASS PROBELAUF bestanden – ALLES zurückgerollt (%; einst_setzen 2 x 9 Aufrufe geprüft)', v_m; end if;
  raise notice 'EINST-ERLASS: %; Katalog 66, schreibbar 19; Werte heute wdh_erlass_direkt=%, wdh_erlass_sauber=%', v_m,
    (select x.wert::text from schule.regel x where x.schluessel = 'wdh_erlass_direkt'), (select x.wert::text from schule.regel x where x.schluessel = 'wdh_erlass_sauber');
end $ee$;
