-- EINST-NP Teil A (9.12.2026): Anzahl, nötige Richtige und Frist der Nachprüfung werden beim Besprechen je Etappenzeile festgehalten und gelten für diese Nachprüfung bis zum Ende. Probelauf = v_probe true.
-- Erzeugt von tools/tests/einst_np_werte.py. Ändert: 3 Spalten an schule.cockpit_besprechung_etappe, Trigger np_werte_festhalten (+ Funktion), schule.cockpit_nachpruefung (NP-RUNDE-Hülle md5 d4d8d985103b850c9d64efe22a39db78 -> 4b1b40cd22577e8dfcb9408f01aa5937;
-- Text von cockpit_nachpruefung_np0 9bc59733d448a4bb0cc3428e1b1d7e43 mit 3 Änderungen). Verlangt NP-RUNDE. Altfälle bekommen die heute geltenden Werte. Selbstprüfung: Nachprüfungs-Stand aller Etappen vorher = nachher.
do $enw$
declare v_probe boolean := false; fehler text[] := '{}'; r record; v_z text; v_vor jsonb; v_nach jsonb; v_n int; v_m int; v_msg text; v_t boolean; v_c int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.cockpit_besprechung_etappe') is null or to_regprocedure('schule.np_runde_ab()') is null or to_regprocedure('schule.cockpit_nachpruefung_np0(bigint, bigint, text, timestamp with time zone, smallint, bigint[])') is null then
    raise exception 'EINST-NP A ABBRUCH – nichts geändert: NP-RUNDE (20270111) ist nicht eingespielt'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values ('schule.cockpit_nachpruefung_np0(bigint, bigint, text, timestamp with time zone, smallint, bigint[])', '9bc59733d448a4bb0cc3428e1b1d7e43'), ('schule.wd_regel(text, integer)', 'b2e045da0269f7c06d0c89e96fea1dcf')) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  v_z := (select case md5(p.prosrc) when 'd4d8d985103b850c9d64efe22a39db78' then 'alt' when '4b1b40cd22577e8dfcb9408f01aa5937' then 'neu' else 'fremd' end from pg_proc p where p.oid = to_regprocedure('schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])'));
  v_t := exists (select 1 from pg_trigger t where t.tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and t.tgname = 'np_werte_festhalten' and t.tgenabled = 'O' and not t.tgisinternal and t.tgfoid = to_regprocedure('schule.np_werte_festhalten()') and t.tgtype = 23);
  if v_z is distinct from 'alt' and v_z is distinct from 'neu' then fehler := fehler || text 'cockpit_nachpruefung weder im NP-RUNDE-Stand noch im Stand dieses Pakets'; end if;
  if v_z = 'alt' and (v_t or to_regprocedure('schule.np_werte_festhalten()') is not null) then fehler := fehler || text 'Trigger/Funktion np_werte_festhalten vorhanden, obwohl cockpit_nachpruefung im NP-RUNDE-Stand ist'; end if;
  if v_z = 'neu' and (not v_t or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.np_werte_festhalten()')) is distinct from 'ecd9825f1f62f4e3965e17a0c101914a') then fehler := fehler || text 'Trigger np_werte_festhalten nicht wie vom Paket'; end if;
  if (select count(*) from pg_trigger t where t.tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and not t.tgisinternal) <> (case when v_z = 'neu' then 1 else 0 end) then fehler := fehler || text 'andere Trigger an cockpit_besprechung_etappe'; end if;
  for r in select c.column_name, c.data_type, c.is_nullable from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'cockpit_besprechung_etappe' and c.column_name in ('np_anzahl', 'np_richtig', 'np_lerntage') loop
    if r.data_type <> 'smallint' or r.is_nullable <> 'YES' then fehler := fehler || format('Spalte %s ist nicht smallint/leer erlaubt', r.column_name); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'EINST-NP A ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  lock table schule.cockpit_besprechung_etappe in share row exclusive mode;
  v_vor := (select coalesce(jsonb_agg(jsonb_build_array(l.id, s.einheit_id, s.lernziel, s.np) order by l.id, s.einheit_id, s.lernziel), '[]') from schule.lernender l cross join lateral schule.cockpit_besprochen_stand(l.id) s);
  v_n := (select count(*) from schule.cockpit_besprechung_etappe);
  if v_z = 'alt' then
    alter table schule.cockpit_besprechung_etappe add column if not exists np_anzahl smallint, add column if not exists np_richtig smallint, add column if not exists np_lerntage smallint;
    execute $fn$create or replace function schule.np_werte_festhalten() returns trigger language plpgsql set search_path = ''
as $function$
begin
  if new.besprochen_am is not null and (tg_op = 'INSERT' or old.besprochen_am is distinct from new.besprochen_am or new.np_anzahl is null or new.np_richtig is null or new.np_lerntage is null) then
    new.np_anzahl := schule.wd_regel('cockpit_nachpruefung_anzahl', 3); new.np_richtig := schule.wd_regel('cockpit_nachpruefung_richtig', 2); new.np_lerntage := schule.wd_regel('cockpit_nachpruefung_lerntage', 10);
  end if;   -- EINST-NP: Werte der Nachprüfung beim Besprechen festhalten
  return new;
end
$function$$fn$;
    revoke all on function schule.np_werte_festhalten() from public, anon, authenticated, service_role;
    create trigger np_werte_festhalten before insert or update on schule.cockpit_besprechung_etappe for each row execute function schule.np_werte_festhalten();
    execute $fn$create or replace function schule.cockpit_nachpruefung(p_l bigint, p_e bigint, p_lz text, p_seit timestamptz, p_stufe smallint, p_ohne bigint[]) returns jsonb language plpgsql stable set search_path = '' set jit = off
as $function$
-- Nachprüfung einer besprochenen Etappe (rechnet aus den Antworten, schreibt nichts). Gezählt werden nach „Besprochen“, in der Reihenfolge, in der
-- Antworten endgültig werden, Erstantworten (1. Anlauf bzw. Testantwort, nie der 2. Anlauf) auf ANDERE Aufgaben derselben Etappe aus der Menge
-- schule.cockpit_np_aufgabe (p_ohne = Fehler-Aufgaben der Besprechung und Neue Aufgabe) – jede Stufe, gleich über welchen Weg. p_stufe nur mitgegeben.
-- Gegenprüfung 1372:
--   - Wertung = Erstwert beim Eintragen (schule.cockpit_np_erstwert), nicht der heutige Stand der Zeile;
--   - Testantworten erst, wenn die Testsitzung abgeschlossen ist; Zeitpunkt und Lerntag = Abschluss der Sitzung (laufende Tests zählen nicht);
--   - Antwort mit Tipp wird ausgelassen (zählt weder richtig noch falsch);
--   - Gegenprüfung 1374: Zeit = Ereigniszeit des Erstwerts (nach dem Eintragen genommen, nicht Transaktionsbeginn); leere Server-Zeilen unbeantworteter
--     Testaufgaben (srv:leer, ohne antwort) werden ausgelassen – weder gezählt noch falsch noch „heute“.
-- Je Lerntag höchstens eine, jede Aufgabe einmal. Ergebnis, sobald es feststeht: cockpit_nachpruefung_richtig richtige -> bestanden; so viele falsche,
-- dass das nicht mehr erreichbar ist -> nicht_bestanden; sonst offen (überfällig nach cockpit_nachpruefung_lerntage). zu_wenige_aufgaben: „bestanden“ mit
-- den übrigen Aufgaben nicht mehr erreichbar – bleibt offen, nie stillschweigend bestanden.
-- EINST-NP: Anzahl, nötige Richtige und Frist stehen je Etappenzeile (beim Besprechen festgehalten); ist die Zeile leer, gilt die Regel. Lerntage-Zählung wie die NP-RUNDE-Hülle.
declare v_soll int; v_frist int; v_rl int; v_ab date := schule.np_runde_ab();
  v_noetig int; v_falsch_max int; r record; v_tage date[] := '{}'; v_aufg bigint[] := '{}'; v_ant jsonb := '[]'::jsonb; v_ok int := 0; v_n int := 0;
  v_verf int; v_lt int; v_status text := 'offen'; v_ende timestamptz; v_heute date := schule.heute_tag(p_l); v_heute_n int := 0; v_tipp int := 0;
begin
  select coalesce(e.np_anzahl, schule.wd_regel('cockpit_nachpruefung_anzahl', 3)), coalesce(e.np_richtig, schule.wd_regel('cockpit_nachpruefung_richtig', 2)),
         coalesce(e.np_lerntage, schule.wd_regel('cockpit_nachpruefung_lerntage', 10)) into v_soll, v_rl, v_frist
    from (select 1) o left join lateral (select b.np_anzahl, b.np_richtig, b.np_lerntage from schule.cockpit_besprechung_etappe b where b.lernender_id = p_l and b.einheit_id = p_e
      and b.lernziel = p_lz and b.besprochen_am = p_seit order by (b.entfernt_am is null) desc, b.id desc limit 1) e on true;
  v_noetig := least(greatest(v_rl, 1), v_soll);
  v_falsch_max := v_soll - v_noetig + 1;   -- so viele falsche: „bestanden“ nicht mehr erreichbar
  select count(*)::int into v_verf from schule.aufgabe x
   where x.einheit_id = p_e and x.variante_gruppe = p_lz and schule.cockpit_np_aufgabe(x, p_ohne);
  for r in select v.id, v.aufgabe_id, w.zeit, schule.lern_datum(p_l, w.zeit) tag, w.richtig, w.hilfe, v.testsitzung_id is not null test
             from schule.versuch v join schule.aufgabe x on x.id = v.aufgabe_id
             join schule.cockpit_np_erstwert ew on ew.versuch_id = v.id      -- 1378: nur Antworten mit Erstwert (Zeilen von vor dem Einspielen zählen nie)
             left join schule.testsitzung t on t.id = v.testsitzung_id
             cross join lateral (select case when v.testsitzung_id is null then ew.am else t.abgeschlossen_am end zeit,
                                        ew.richtig, coalesce(ew.hilfe, 0) hilfe, coalesce(ew.anlauf, 1) anlauf, ew.am, ew.leer) w
            where v.lernender_id = p_l and x.einheit_id = p_e and x.variante_gruppe = p_lz and w.am > p_seit and w.anlauf <> 2 and not w.leer
              and schule.cockpit_np_aufgabe(x, p_ohne)
              and (v.testsitzung_id is null or (t.status = 'abgeschlossen' and t.abgeschlossen_am is not null))
            order by w.zeit, v.id loop
    exit when v_status <> 'offen';
    if r.hilfe > 0 then v_tipp := v_tipp + 1; continue; end if;   -- mit Tipp: ausgelassen
    continue when r.tag = any(v_tage) or r.aufgabe_id = any(v_aufg);
    v_tage := v_tage || r.tag; v_aufg := v_aufg || r.aufgabe_id; v_n := v_n + 1;
    if r.richtig then v_ok := v_ok + 1; end if;
    if r.tag = v_heute then v_heute_n := v_heute_n + 1; end if;
    v_ant := v_ant || jsonb_build_object('versuch_id', r.id, 'aufgabe_id', r.aufgabe_id, 'tag', r.tag, 'richtig', r.richtig, 'test', r.test);
    if v_ok >= v_noetig then v_status := 'bestanden'; v_ende := r.zeit;
    elsif v_n - v_ok >= v_falsch_max then v_status := 'nicht_bestanden'; v_ende := r.zeit; end if;
  end loop;
  select count(*)::int into v_lt from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik'
     and (case when v_ab is null then d.datum >= schule.lern_datum(p_l, p_seit) else d.datum > greatest(schule.lern_datum(p_l, p_seit), v_ab) end) and d.datum <= v_heute;
  return jsonb_build_object('soll', v_soll, 'richtig_noetig', v_noetig, 'falsch_grenze', v_falsch_max, 'gezaehlt', v_n, 'richtig', v_ok, 'falsch', v_n - v_ok,
           'status', v_status, 'entschieden_am', v_ende, 'fehlerstufe', p_stufe, 'frist_lerntage', v_frist, 'lerntage_seit', v_lt,
           'ueberfaellig', v_status = 'offen' and v_lt > v_frist, 'heute', v_heute_n, 'antworten', v_ant, 'mit_tipp_ausgelassen', v_tipp,
           'aufgaben_verfuegbar', v_verf, 'zu_wenige_aufgaben', v_status = 'offen' and greatest(v_verf - v_n, 0) < v_noetig - v_ok);
end $function$$fn$;
    v_msg := 'Spalten, Trigger und Funktion angelegt';
  else v_msg := 'schon eingespielt'; end if;
  -- Altfälle (und leere Reste nach einer Rücknahme): heute geltende Werte fest eintragen
  update schule.cockpit_besprechung_etappe b set np_anzahl = coalesce(b.np_anzahl, schule.wd_regel('cockpit_nachpruefung_anzahl', 3)), np_richtig = coalesce(b.np_richtig, schule.wd_regel('cockpit_nachpruefung_richtig', 2)),
         np_lerntage = coalesce(b.np_lerntage, schule.wd_regel('cockpit_nachpruefung_lerntage', 10))
   where b.besprochen_am is not null and (b.np_anzahl is null or b.np_richtig is null or b.np_lerntage is null);
  get diagnostics v_c = row_count;
  v_msg := v_msg || format('; %s Zeilen mit Werten gefüllt', v_c);
  -- Selbstprüfung
  v_nach := (select coalesce(jsonb_agg(jsonb_build_array(l.id, s.einheit_id, s.lernziel, s.np) order by l.id, s.einheit_id, s.lernziel), '[]') from schule.lernender l cross join lateral schule.cockpit_besprochen_stand(l.id) s);
  if v_vor is distinct from v_nach then raise exception 'EINST-NP A ABBRUCH – nichts geändert: Selbstprüfung: Nachprüfungs-Stand (Ergebnis, Zähler, Frist, Antworten) hat sich geändert'; end if;
  if exists (select 1 from schule.cockpit_besprechung_etappe b where b.besprochen_am is not null and (b.np_anzahl is null or b.np_richtig is null or b.np_lerntage is null))
     or (select count(*) from schule.cockpit_besprechung_etappe) <> v_n or not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and t.tgname = 'np_werte_festhalten' and t.tgenabled = 'O' and not t.tgisinternal and t.tgfoid = to_regprocedure('schule.np_werte_festhalten()') and t.tgtype = 23)
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])')) is distinct from '4b1b40cd22577e8dfcb9408f01aa5937' then
    raise exception 'EINST-NP A ABBRUCH – nichts geändert: Selbstprüfung: Werte, Trigger oder Funktion nicht wie erwartet'; end if;
  if v_probe then raise exception 'EINST-NP A PROBELAUF bestanden – ALLES zurückgerollt (%)', v_msg; end if;
  raise notice 'EINST-NP A: %', v_msg;
end $enw$;
