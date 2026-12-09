-- EINST-NP Teil B (9.12.2026, Fassung 2): die Werte der Nachprüfung auf der Einstellungsseite: cockpit_nachpruefung_anzahl (1 bis 3), _richtig (1 bis 3, nie größer als anzahl: harte Bedingung im Katalog), _lerntage (Frist, 7 bis 30)
-- und neu cockpit_np_runde_max (3 bis 6, Fragen je Runde). Reine Katalogänderung: 3 Zeilen geändert (Revision + 1, jetzt schreibbar, Stufe 1, engere Bereiche, neue Texte), 1 Zeile neu. cockpit_nachpruefung_je_lerntag bleibt gesperrt.
-- Verlangt Teil A (einst_np_werte: Werte je Besprechung festhalten; Funktion cockpit_nachpruefung im Stand von Teil A, Trigger np_werte_festhalten) und damit NP-RUNDE. Eine Änderung gilt für Besprechungen ab jetzt; laufende Nachprüfungen behalten ihre Werte.
-- Bindung (sonst Abbruch „nichts geändert“): 8 Funktionen im geprüften Stand, Teil A (Funktion, Trigger), die 3 Zeilen exakt wie live (@@FP_ALT@@) oder wie vom Paket, die np_runde_max-Zeile fehlt oder wie vom Paket, aktuelle Werte im neuen Bereich.
-- Selbstprüfung: alle anderen Katalogzeilen (samt Revision) und schule.regel unverändert, Revision + 1, relative Zählung (keine starren Gesamtzahlen); einst_setzen im Savepoint (zurückgesetzt). Probelauf = v_probe true.
do $en$
declare
  v_probe boolean := false;   -- true = Probelauf: am Ende ALLES zurückrollen
  k constant text[] := array['cockpit_nachpruefung_anzahl', 'cockpit_nachpruefung_lerntage', 'cockpit_nachpruefung_richtig']; mx constant text := 'cockpit_np_runde_max'; r record; q record; fehler text[] := '{}';
  v_z text; v_y jsonb; v_e text := ''; v_n int; v_c text; v_rev int[]; v_f3 text; v_fm text; v_o text; v_x text; v_o1 text; v_x1 text; v_nk int; v_ns int; v_nk1 int; v_ns1 int;
  v_alt constant text := '@@FP_ALT@@'; v_neu constant text := '@@FP_NEU@@'; v_mn constant text := '@@FP_MAX@@';
  v_q constant text := 'select (select md5(string_agg((to_jsonb(c) - ''revision'' - ''geaendert_am'')::text, ''|'' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel = any(array[''cockpit_nachpruefung_anzahl'', ''cockpit_nachpruefung_lerntage'', ''cockpit_nachpruefung_richtig''])), coalesce((select md5((to_jsonb(c) - ''revision'' - ''geaendert_am'')::text) from schule.regel_katalog c where c.schluessel = ''cockpit_np_runde_max''), ''-''), (select md5(string_agg(to_jsonb(c)::text, ''|'' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel <> all(array[''cockpit_nachpruefung_anzahl'', ''cockpit_nachpruefung_lerntage'', ''cockpit_nachpruefung_richtig'', ''cockpit_np_runde_max''])), (select md5(string_agg(to_jsonb(x)::text, ''|'' order by x.schluessel collate "C")) from schule.regel x), (select count(*) from schule.regel_katalog), (select count(*) from schule.regel_katalog where schreibbar)';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null or to_regclass('schule.regel_schreibauftrag') is null then
    raise exception 'EINST-NP ABBRUCH – nichts geändert: EINST-S1 ist nicht eingespielt'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    ('schule.einst_berechtigt(text)', '0e88595d0336305a8429e4b7c84dbfd5'), ('schule.einst_regel_geaendert()', '6a5f10cd9d5cdd43f068fea30ad622b9'), ('schule.einst_lesen()', '5f28b5757c2c35c5814626710917db4a'),
    ('schule.einst_setzen(bigint, text, jsonb)', '63e29f2396333868e9c554d7776b6a6c'), ('api.schule_einstellungen_lesen(text, jsonb)', 'c9e3ebd4024e185a33644f2a46e32aa0'), ('api.schule_einstellungen_setzen(text, jsonb)', 'eeac2ad25bbfc1a84cf1955d135e498a'),
    ('schule.einst_wert_fehler(schule.regel_katalog, jsonb)', 'd51b40cb54023d2cc4f05e4fa0297885'), ('schule.wd_regel(text, integer)', 'b2e045da0269f7c06d0c89e96fea1dcf')) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()'))
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then fehler := fehler || text 'Trigger nicht wie erwartet'; end if;
  if to_regprocedure('schule.np_runde_ergaenzen(bigint, date)') is null or to_regprocedure('schule.cockpit_nachpruefung_np0(bigint, bigint, text, timestamp with time zone, smallint, bigint[])') is null
     or (select x.wert from schule.regel x where x.schluessel = 'cockpit_np_runde') is distinct from '1'::jsonb then fehler := fehler || text 'NP-RUNDE (20270111) ist nicht eingespielt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])')) is distinct from '@@FN_A@@'
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.np_werte_festhalten()')) is distinct from '@@TRG_A@@' then fehler := fehler || text 'EINST-NP Teil A (Werte festhalten: Funktion cockpit_nachpruefung, Triggerfunktion) ist nicht im Stand von Teil A'; end if;
  if not @@TRIGGER_A@@ then fehler := fehler || text 'EINST-NP Teil A: Trigger np_werte_festhalten hängt nicht richtig an schule.cockpit_besprechung_etappe (aktiv, BEFORE, INSERT und UPDATE, je Zeile, Triggerfunktion np_werte_festhalten)'; end if;
  if (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'cockpit_besprechung_etappe' and c.column_name in ('np_anzahl', 'np_richtig', 'np_lerntage') and c.data_type = 'smallint' and c.is_nullable = 'YES') <> 3 then
    fehler := fehler || text 'EINST-NP Teil A: die Spalten np_anzahl, np_richtig, np_lerntage (smallint, leer erlaubt) fehlen'; end if;
  for r in select s.k, s.lo, s.hi, x.wert from (values ('cockpit_nachpruefung_anzahl', 1, 3), ('cockpit_nachpruefung_richtig', 1, 3), ('cockpit_nachpruefung_lerntage', 7, 30), (mx, 3, 6)) s(k, lo, hi) left join schule.regel x on x.schluessel = s.k loop
    if r.wert is null or jsonb_typeof(r.wert) <> 'number' or (r.wert #>> '{}') !~ '^[0-9]+$' or (r.wert #>> '{}')::int not between r.lo and r.hi then fehler := fehler || format('%s: Wert %s liegt nicht in %s bis %s', r.k, coalesce(r.wert::text, 'fehlt'), r.lo, r.hi); end if;
  end loop;
  if cardinality(fehler) = 0 and (select (x.wert #>> '{}')::int from schule.regel x where x.schluessel = 'cockpit_nachpruefung_richtig') > (select (x.wert #>> '{}')::int from schule.regel x where x.schluessel = 'cockpit_nachpruefung_anzahl') then fehler := fehler || text 'richtig ist größer als anzahl'; end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-NP ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));   -- gleiche Sperre wie die Seite, dann Zeilen in fester Reihenfolge
  perform 1 from schule.regel x where x.schluessel = any(k || mx) order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel = any(k || mx) order by c.schluessel for update;
  execute v_q into v_f3, v_fm, v_o, v_x, v_nk, v_ns;
  v_z := case when v_f3 = v_alt and v_fm = '-' then 'alt' when v_f3 = v_neu and v_fm = v_mn then 'neu' else 'abweichend' end;
  if v_z = 'abweichend' then raise exception 'EINST-NP ABBRUCH – nichts geändert: die Katalogzeilen sind nicht im erwarteten Ausgangszustand (Zeilen %, np_runde_max %)', left(v_f3, 8), left(v_fm, 8); end if;
  v_rev := array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C");
  if v_z = 'alt' then
    update schule.regel_katalog c set untergruppe = null, einstellbar = 'ja', stufe = 1, min = v.mi, max = v.ma, standard = v.sd, schreibbar = true, info = v.info, revision = c.revision + 1 from (values
@@UPD@@) v(k, mi, ma, sd, info) where c.schluessel = v.k;
    insert into schule.regel_katalog (schluessel, gruppe, untergruppe, einstellbar, stufe, block, typ, json_typ, min, max, schritt, standard, aus_wert, hat_aus, risiko, wirkung_ab, bedingungen, info, schreibbar)
    values @@INS@@;
    v_z := 'Katalog geändert (3 Zeilen Revision + 1, 1 Zeile neu)';
  else v_z := 'schon eingespielt, nichts geändert'; end if;
  -- Selbstprüfung (Erst- und Zweitlauf): nur diese Zeilen geändert, sonst alles gleich
  execute v_q into v_f3, v_fm, v_o1, v_x1, v_nk1, v_ns1;
  if v_f3 is distinct from v_neu or v_fm is distinct from v_mn then raise exception 'EINST-NP ABBRUCH – nichts geändert: Zeilen nicht wie vom Paket (%, %)', v_f3, v_fm; end if;
  if v_o1 is distinct from v_o or v_x1 is distinct from v_x or v_nk1 <> v_nk + (case when v_z like 'Katalog%' then 1 else 0 end) or v_ns1 <> v_ns + (case when v_z like 'Katalog%' then 4 else 0 end) then
    raise exception 'EINST-NP ABBRUCH – nichts geändert: andere Katalogzeilen oder schule.regel haben sich verändert oder die Zahlen stimmen nicht'; end if;
  if array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C") is distinct from (select array_agg(x + (case when v_z like 'Katalog%' then 1 else 0 end)) from unnest(v_rev) x) then
    raise exception 'EINST-NP ABBRUCH – nichts geändert: Revision nicht wie erwartet'; end if;
  if not @@TRIGGER_A@@ then raise exception 'EINST-NP ABBRUCH – nichts geändert: Selbstprüfung: Trigger np_werte_festhalten von Teil A hängt nicht mehr richtig an schule.cockpit_besprechung_etappe'; end if;
  v_y := schule.einst_lesen();
  if (select count(*) from jsonb_array_elements(v_y->'regeln') e where e->>'schluessel' = any(k || mx) and (e->>'schreibbar')::boolean and e->>'typ' = 'zahl' and jsonb_typeof(e->'wert') = 'number' and e->>'titel' is not null and e->>'erklaerung' is not null
        and (e->>'min')::int = (select (c.min #>> '{}')::int from schule.regel_katalog c where c.schluessel = e->>'schluessel')) <> 4 then
    raise exception 'EINST-NP ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt die vier Einträge nicht wie erwartet'; end if;
  -- einst_setzen im Savepoint (zurückgesetzt); Kurzschlüssel a = anzahl, r = richtig, l = lerntage, m = np_runde_max; erst ein Paar als bekannter Ausgangswert
  v_n := (select count(*) from schule.regel_protokoll) + (select count(*) from schule.regel_anfrage) + (select count(*) from schule.regel_schreibauftrag);
  begin
    for q in select * from (values (0, '{"a":3,"r":2,"l":10,"m":4}', ''), (1, '{"a":4}', 'EINST_BEREICH'), (2, '{"a":0}', 'EINST_BEREICH'), (3, '{"a":1.5}', 'EINST_GANZZAHL'), (4, '{"a":1.0}', 'EINST_GANZZAHL'), (5, '{"a":"1"}', 'EINST_TYP'),
        (6, '{"a":null}', 'EINST_NULL_NICHT_ERLAUBT'), (7, '{"a":1}', 'EINST_ABHAENGIGKEIT'), (8, '{"r":3}', ''), (9, '{"r":4}', 'EINST_BEREICH'), (10, '{"r":0}', 'EINST_BEREICH'), (11, '{"r":2.5}', 'EINST_GANZZAHL'), (12, '{"r":null}', 'EINST_NULL_NICHT_ERLAUBT'),
        (13, '{"a":2}', 'EINST_ABHAENGIGKEIT'), (14, '{"a":2,"r":2}', ''), (15, '{"r":3}', 'EINST_ABHAENGIGKEIT'), (16, '{"a":1,"r":1}', ''), (17, '{"l":7}', ''), (18, '{"l":30}', ''), (19, '{"l":6}', 'EINST_BEREICH'), (20, '{"l":31}', 'EINST_BEREICH'),
        (21, '{"l":7.5}', 'EINST_GANZZAHL'), (22, '{"l":null}', 'EINST_NULL_NICHT_ERLAUBT'), (23, '{"l":"7"}', 'EINST_TYP'), (24, '{"m":3}', ''), (25, '{"m":6}', ''), (26, '{"m":2}', 'EINST_BEREICH'), (27, '{"m":7}', 'EINST_BEREICH'),
        (28, '{"m":4.5}', 'EINST_GANZZAHL'), (29, '{"m":null}', 'EINST_NULL_NICHT_ERLAUBT'), (30, '{"m":"4"}', 'EINST_TYP')) t(nr, ae, c) loop
      v_c := (select string_agg(x.schluessel || '=' || x.wert::text, ',' order by x.schluessel) from schule.regel x where x.schluessel = any(k || mx));
      v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'en-probe-' || q.nr, 'bestaetigt', true, 'aenderungen', (select jsonb_agg(jsonb_build_object('schluessel', (select s from unnest(k || mx) s where s like case e.key when 'a' then '%anzahl' when 'r' then '%richtig' when 'l' then '%lerntage' else '%max' end),
          'wert', e.value, 'revision', (select c2.revision from schule.regel_katalog c2 where c2.schluessel = (select s from unnest(k || mx) s where s like case e.key when 'a' then '%anzahl' when 'r' then '%richtig' when 'l' then '%lerntage' else '%max' end)))) from jsonb_each(q.ae::jsonb) e)));
      if q.c = '' then
        if not coalesce((v_y->>'ok')::boolean, false) or exists (select 1 from jsonb_each(q.ae::jsonb) e join schule.regel x on x.schluessel = (select s from unnest(k || mx) s where s like case e.key when 'a' then '%anzahl' when 'r' then '%richtig' when 'l' then '%lerntage' else '%max' end) where x.wert <> e.value) then v_e := v_e || format('; %s %s nicht angenommen', q.nr, q.ae); end if;
      elsif coalesce((v_y->>'ok')::boolean, true) or v_y->'fehler'->0->>'code' is distinct from q.c or v_c is distinct from (select string_agg(x.schluessel || '=' || x.wert::text, ',' order by x.schluessel) from schule.regel x where x.schluessel = any(k || mx)) then
        v_e := v_e || format('; %s %s: %s statt %s', q.nr, q.ae, coalesce(v_y->'fehler'->0->>'code', 'angenommen'), q.c); end if;
    end loop;
    raise exception 'EN_ZURUECK';
  exception when others then
    if sqlerrm <> 'EN_ZURUECK' then raise; end if;
  end;
  if v_e <> '' then raise exception 'EINST-NP ABBRUCH – nichts geändert: einst_setzen verhält sich nicht wie erwartet%', v_e; end if;
  execute v_q into v_f3, v_fm, v_o1, v_x1, v_nk1, v_ns1;
  if v_f3 is distinct from v_neu or v_fm is distinct from v_mn or v_o1 is distinct from v_o or v_x1 is distinct from v_x or v_n <> (select count(*) from schule.regel_protokoll) + (select count(*) from schule.regel_anfrage) + (select count(*) from schule.regel_schreibauftrag) then
    raise exception 'EINST-NP ABBRUCH – nichts geändert: der Savepoint hat nicht alles zurückgesetzt'; end if;
  if v_probe then raise exception 'EINST-NP PROBELAUF bestanden – ALLES zurückgerollt (%; einst_setzen 31 Aufrufe geprüft)', v_z; end if;
  raise notice 'EINST-NP: %; Katalog %, schreibbar %', v_z, v_nk1, v_ns1;
end $en$;
