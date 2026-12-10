-- NP-RUNDE (9.12.2026): Die Nachprüfung nach „Besprochen“ kommt als feste Frage in die tägliche Wiederholungs-Runde (Check-in) – statt als Mischkarte mit Tagesbudget.
-- Je offener Nachprüfung höchstens EINE Frage je Lerntag, verteilt über 7 Lerntage (Frage k frühestens am Lerntag 1+v+2(k-1), v = 0..2 je Etappe versetzt (Rang der Besprechung mod 3)); nicht beantwortet = kommt am
-- nächsten Lerntag wieder (kein Kontingent, nichts verfällt). Höchstens cockpit_np_runde_max Fragen je Runde. Eine Nachprüf-Frage ändert den Wiederholungs-Takt NICHT (Stufe, Fälligkeit, wdh_fehler,
-- Wieder-Aufgehen, Erlass, wdh_fragen); ist die Etappe an dem Tag ohnehin fällig, zählt die reguläre Frage für beides. Frist 7 Lerntage (Regel), gezählt ab dem Lerntag NACH der Besprechung, für
-- Altfälle ab dem Einspiel-Datum (Regel cockpit_np_runde_ab). Abschalten: Regel cockpit_np_runde = 0. Entwurf und Begründung: inhalte/plan/np-in-runde.md.
-- Ersetzt fünf Funktionen durch Hüllen (alte Funktion bleibt als *_np0 unverändert erhalten; md5(prosrc) ALT -> Hülle): wdh_runde_holen d094f6b69cc961bf885c41e6f7f73f52, wdh_aufgabe_waehlen 79812f106f135beece303734f68fe351,
-- cockpit_np_karten e8a21e173f87fe237e8e59d78d64bfbc, cockpit_nachpruefung 9bc59733d448a4bb0cc3428e1b1d7e43, versuch_buchen 0b40466274776ba2d99b2711a18b825f. Neu: Spalte wdh_runde_etappe.np_aufgabe_id, np_runde_ab/np_runde_ergaenzen, Trigger karte_np_takt, 3 Regeln. karte_buchen bleibt unberührt; Einspielen nur bei karte_buchen im Live-Stand 0c3226bf… oder im Stand EINST-WDH2 090da56f… (beide geprüft, Reihenfolge beliebig).
-- Weiche je Funktion: ALT -> einbauen; Hülle -> nichts; sonst Abbruch ohne Änderung. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Kein DROP, kein DELETE. Ohne besprochene Etappen bleibt die Runde byte-gleich.
do $npr$
declare v_probe boolean := false; fehler text[] := '{}'; r record; m text; z text[] := '{}'; v_vor jsonb; v_nach jsonb; v_ab date; v_msg text;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  for r in select * from (values ('schule.wd_regel(text,integer)'), ('schule.heute_tag(bigint)'), ('schule.lern_datum(bigint,timestamptz)'), ('schule.wdh_sperre_ab(bigint)'), ('schule.wdh_runde_sperre(bigint)'),
      ('schule.wdh_runde_pruefen(bigint,date)'), ('schule.wdh_aufgabe_da(bigint,bigint,text)'), ('schule.etappe_heute_beantwortet(bigint,bigint,text)'), ('schule.cockpit_besprochen_stand(bigint)'),
      ('schule.cockpit_np_aufgabe(schule.aufgabe,bigint[])'), ('schule.karte_faellig(schule.karte_stand)'), ('schule.wiederholung_intern(bigint,jsonb,boolean,date)')) v(s) loop
    if to_regprocedure(r.s) is null then fehler := fehler || ('Voraussetzung fehlt: ' || r.s); end if;
  end loop;
  if to_regclass('schule.wdh_runde_etappe') is null or to_regclass('schule.cockpit_besprechung_etappe') is null or to_regclass('schule.regel') is null then fehler := fehler || 'Tabelle fehlt'; end if;
  for r in select * from (values ('schule.versuch_buchen(schule.versuch)', '0b40466274776ba2d99b2711a18b825f', '2ca579689b6fb904b5c1c9df6e472bc6'), ('schule.wdh_runde_holen(bigint,date)', 'd094f6b69cc961bf885c41e6f7f73f52', 'ecd5becda7eac6ab4293d06b4dfd10ca'), ('schule.wdh_aufgabe_waehlen(bigint,bigint,text,boolean)', '79812f106f135beece303734f68fe351', 'ef5b98323d495c1da9e28b0b30d561a5'),
      ('schule.cockpit_np_karten(bigint,bigint)', 'e8a21e173f87fe237e8e59d78d64bfbc', '7f9446ee80a150c4d882f7a826dbf8cf'), ('schule.cockpit_nachpruefung(bigint,bigint,text,timestamptz,smallint,bigint[])', '9bc59733d448a4bb0cc3428e1b1d7e43', 'd4d8d985103b850c9d64efe22a39db78')) v(s, alt, neu) loop
    select md5(p.prosrc) into m from pg_proc p where p.oid = to_regprocedure(r.s);
    z := z || case when m = r.alt then 'alt' when m = r.neu then 'neu' else 'sonst' end;
    if m is distinct from r.alt and m is distinct from r.neu then fehler := fehler || (r.s || ' weder im geprüften Live-Stand noch im NP-RUNDE-Stand'); end if;
  end loop;
  select md5(p.prosrc) into m from pg_proc p where p.oid = to_regprocedure('schule.karte_buchen(bigint,bigint,boolean,smallint,timestamptz)');
  if m is distinct from '0c3226bf108a394158edb286a86e6fe6' and m is distinct from '090da56fe3d62ca19dfee8716dd552ef' then fehler := fehler || 'karte_buchen weder im Live-Stand noch im Stand EINST-WDH2 (geprüfte Verträglichkeit nur mit diesen beiden)'::text; end if;
  if 'alt' = any(z) and 'neu' = any(z) then fehler := fehler || 'gemischter Stand (teils Hülle, teils alt)'; end if;
  if cardinality(fehler) > 0 then raise exception 'NP-RUNDE ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  select coalesce(jsonb_agg(jsonb_build_array(l.id, s.einheit_id, s.lernziel, s.np->'status', s.np->'gezaehlt', s.np->'richtig', s.np->'falsch', s.np->'antworten') order by l.id, s.einheit_id, s.lernziel), '[]')
    into v_vor from schule.lernender l cross join lateral schule.cockpit_besprochen_stand(l.id) s where l.aktiv or exists (select 1 from schule.karte_stand k where k.lernender_id = l.id);
  if z[1] = 'neu' then v_msg := 'schon eingespielt, nichts geändert';
  else
    alter table schule.wdh_runde_etappe add column if not exists np_aufgabe_id bigint;
    alter function schule.versuch_buchen(schule.versuch) rename to versuch_buchen_np0;
    alter function schule.wdh_runde_holen(bigint, date) rename to wdh_runde_holen_np0;
    alter function schule.wdh_aufgabe_waehlen(bigint, bigint, text, boolean) rename to wdh_aufgabe_waehlen_np0;
    alter function schule.cockpit_np_karten(bigint, bigint) rename to cockpit_np_karten_np0;
    alter function schule.cockpit_nachpruefung(bigint, bigint, text, timestamptz, smallint, bigint[]) rename to cockpit_nachpruefung_np0;
    create or replace function schule.np_runde_ab() returns date language sql stable set search_path = '' as $f$ select (select (r.wert #>> '{}')::date from schule.regel r where r.schluessel = 'cockpit_np_runde_ab') $f$;
    create or replace function schule.wdh_runde_holen(p_l bigint, p_tag date) returns void language plpgsql set search_path = '' as $w1$
declare v_neu boolean;
begin
  perform schule.wdh_runde_sperre(p_l);
  v_neu := not exists (select 1 from schule.wdh_runde where lernender_id = p_l and tag = p_tag);
  perform schule.wdh_runde_holen_np0(p_l, p_tag);
  if v_neu then perform schule.np_runde_ergaenzen(p_l, p_tag); end if;   -- NP-RUNDE: nur bei neuer Runde, nur mit besprochenen Etappen
end $w1$;
    create or replace function schule.wdh_aufgabe_waehlen(p_l bigint, p_e bigint, p_lz text, p_misch boolean) returns bigint language plpgsql set search_path = '' as $w2$
declare v bigint;
begin
  select r.np_aufgabe_id into v from schule.wdh_runde_etappe r where not p_misch and r.np_aufgabe_id is not null and r.bearbeitet_am is null
     and r.lernender_id = p_l and r.tag = schule.heute_tag(p_l) and r.einheit_id = p_e and r.lernziel = p_lz;
  return coalesce(v, schule.wdh_aufgabe_waehlen_np0(p_l, p_e, p_lz, p_misch));
end $w2$;
    create or replace function schule.cockpit_np_karten(p_l bigint, p_einheit bigint) returns jsonb language sql stable set search_path = '' set jit = off as $w3$
  select case when schule.wd_regel('cockpit_np_runde', 0) = 1 then '[]'::jsonb else schule.cockpit_np_karten_np0(p_l, p_einheit) end;
$w3$;
    create or replace function schule.cockpit_nachpruefung(p_l bigint, p_e bigint, p_lz text, p_seit timestamptz, p_stufe smallint, p_ohne bigint[]) returns jsonb language plpgsql stable set search_path = '' set jit = off as $w4$
declare v jsonb := schule.cockpit_nachpruefung_np0(p_l, p_e, p_lz, p_seit, p_stufe, p_ohne); v_lt int; v_f int := schule.wd_regel('cockpit_nachpruefung_lerntage', 10); v_ab date := schule.np_runde_ab();
begin
  if v_ab is null then return v; end if;   -- NP-RUNDE: Lerntage NACH dem Besprechungstag (Altfälle: nach dem Einspiel-Datum)
  select count(*)::int into v_lt from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik'
     and d.datum > greatest(schule.lern_datum(p_l, p_seit), v_ab) and d.datum <= schule.heute_tag(p_l);
  return v || jsonb_build_object('lerntage_seit', v_lt, 'frist_lerntage', v_f, 'ueberfaellig', v->>'status' = 'offen' and v_lt > v_f);
end $w4$;
    create or replace function schule.np_runde_ergaenzen(p_l bigint, p_tag date) returns integer language plpgsql set search_path = '' as $f$
declare v_max int := greatest(schule.wd_regel('cockpit_np_runde_max', 4), 0); v_nr int; v_n int := 0; v_ab date := schule.np_runde_ab(); r record;
begin
  if schule.wd_regel('cockpit_np_runde', 0) <> 1 or v_max = 0
     or not exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = p_l and x.besprochen_am is not null and x.entfernt_am is null) then return 0; end if;
  select coalesce(max(nr), 0) into v_nr from schule.wdh_runde_etappe where lernender_id = p_l and tag = p_tag;
  for r in select s.einheit_id, s.lernziel, a.id aid from (select b.*, row_number() over (order by b.besprochen_am, b.einheit_id, b.lernziel) rn from schule.cockpit_besprochen_stand(p_l) b) s
      join schule.karte_stand k on k.lernender_id = p_l and k.einheit_id = s.einheit_id and k.lernziel = s.lernziel and k.sitzt
      cross join lateral (select x.id from schule.aufgabe x where x.einheit_id = s.einheit_id and x.variante_gruppe = s.lernziel and x.pool = 'uebung' and x.stufe in (2, 3)
                             and schule.cockpit_np_aufgabe(x, array_remove(s.fehler_aufgaben || s.neue_aufgabe_id, null))
                             and not exists (select 1 from jsonb_array_elements(s.np->'antworten') g where (g->>'aufgabe_id')::bigint = x.id)
                             and not exists (select 1 from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = x.id and schule.lern_datum(p_l, v.am) >= schule.wdh_sperre_ab(p_l))
                           order by x.stufe < s.stufe, x.stufe, x.id limit 1) a
     where s.np->>'status' = 'offen' and (s.np->>'heute')::int = 0 and schule.wdh_aufgabe_da(p_l, s.einheit_id, s.lernziel)
       and not exists (select 1 from schule.wdh_runde_etappe y where y.lernender_id = p_l and y.tag = p_tag and y.einheit_id = s.einheit_id and y.lernziel = s.lernziel)
       and not schule.etappe_heute_beantwortet(p_l, s.einheit_id, s.lernziel)
       and 1 + (select count(*) from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik' and d.datum < p_tag
                   and d.datum > greatest(schule.lern_datum(p_l, s.besprochen_am), coalesce(v_ab, '-infinity'::date)))
           >= 1 + (s.rn - 1) % 3 + 2 * least((s.np->>'gezaehlt')::int, 2)
     order by (s.np->>'gezaehlt')::int > 0, s.besprochen_am, s.einheit_id, s.lernziel limit v_max loop
    v_n := v_n + 1;
    insert into schule.wdh_runde_etappe (lernender_id, tag, nr, einheit_id, lernziel, np_aufgabe_id) values (p_l, p_tag, v_nr + v_n, r.einheit_id, r.lernziel, r.aid);
  end loop;
  if v_n > 0 then update schule.wdh_runde set ziel = ziel + v_n, fertig_am = null where lernender_id = p_l and tag = p_tag; end if;
  return v_n;
end $f$;
    create or replace function schule.versuch_buchen(v schule.versuch) returns void language plpgsql set search_path = '' as $w5$
declare v_alt text := coalesce(current_setting('schule.np_frage', true), ''); v_np text;
begin
  select r.einheit_id || '/' || r.lernziel into v_np from schule.wdh_runde_etappe r where r.lernender_id = v.lernender_id and r.np_aufgabe_id = v.aufgabe_id and r.bearbeitet_am is null
     and r.tag = schule.lern_datum(v.lernender_id, v.am) and not coalesce(v.misch, false) and v.testsitzung_id is null
     and not exists (select 1 from schule.karte_stand k where k.lernender_id = r.lernender_id and k.einheit_id = r.einheit_id and k.lernziel = r.lernziel and schule.karte_faellig(k));
  perform set_config('schule.np_frage', coalesce(v_np, ''), true);   -- NP-RUNDE: gilt nur für diese Buchung (auch eine später nachgebuchte erste Antwort)
  perform schule.versuch_buchen_np0(v);
  perform set_config('schule.np_frage', v_alt, true);
end $w5$;
    create or replace function schule.karte_np_takt() returns trigger language plpgsql set search_path = '' as $f$
declare v_zu boolean := new.sitzt is distinct from old.sitzt;
begin
  if coalesce(current_setting('schule.np_frage', true), '') = old.einheit_id || '/' || old.lernziel and old.sitzt and (new.richtig > old.richtig or new.falsch > old.falsch) and not coalesce(schule.karte_faellig(old), false) then
    new.sitzt := old.sitzt; new.sitzt_am := old.sitzt_am; new.wdh_stufe := old.wdh_stufe; new.faellig_am := old.faellig_am; new.wdh_ab := old.wdh_ab; new.wdh_lerntage := old.wdh_lerntage;
    new.wdh_fehler := old.wdh_fehler; new.geoeffnet_am := old.geoeffnet_am; new.wdh_erlass := old.wdh_erlass; new.wdh_sprung := old.wdh_sprung;   -- NP-Frage auf nicht fälliger Etappe: Takt unverändert
    if v_zu then   -- Wiederöffnen (2. Fehler) hat beide genullt: auf den Stand nach der Buchung ohne Wiederöffnen
      new.folge := case when old.gesetzt_am is null then old.folge else 0 end; new.fehler_folge := case when old.gesetzt_am is null then old.fehler_folge else old.fehler_folge + (new.falsch - old.falsch) end;
    end if;
  end if;
  return new;
end $f$;
    drop trigger if exists karte_np_takt on schule.karte_stand;
    create trigger karte_np_takt before update on schule.karte_stand for each row execute function schule.karte_np_takt();
    revoke all on function schule.wdh_runde_holen(bigint, date), schule.wdh_aufgabe_waehlen(bigint, bigint, text, boolean), schule.cockpit_np_karten(bigint, bigint), schule.cockpit_nachpruefung(bigint, bigint, text, timestamptz, smallint, bigint[]),
       schule.np_runde_ab(), schule.np_runde_ergaenzen(bigint, date), schule.karte_np_takt() from public, anon, authenticated, service_role;   -- wie die Live-Rechte (nur Eigentümer)
    insert into schule.regel (schluessel, wert, hinweis) values
      ('cockpit_np_runde', '1', 'NP-RUNDE: 1 = Nachprüf-Fragen kommen in die tägliche Wiederholungs-Runde (Mischkarten-Nachprüfung aus); 0 = alter Weg'),
      ('cockpit_np_runde_max', '4', 'NP-RUNDE: höchstens so viele Nachprüf-Fragen je Kind und Runde'),
      ('cockpit_np_runde_ab', to_jsonb((select coalesce(max(schule.heute_tag(l.id)), current_date)::text from schule.lernender l where l.aktiv)), 'NP-RUNDE: Einspiel-Datum; Lerntag 1 der Altfälle ist der erste Lerntag danach')
      on conflict (schluessel) do nothing;
    update schule.regel set wert = '7' where schluessel = 'cockpit_nachpruefung_lerntage' and wert = '10'::jsonb;
    v_msg := 'eingespielt';
  end if;
  select coalesce(jsonb_agg(jsonb_build_array(l.id, s.einheit_id, s.lernziel, s.np->'status', s.np->'gezaehlt', s.np->'richtig', s.np->'falsch', s.np->'antworten') order by l.id, s.einheit_id, s.lernziel), '[]')
    into v_nach from schule.lernender l cross join lateral schule.cockpit_besprochen_stand(l.id) s where l.aktiv or exists (select 1 from schule.karte_stand k where k.lernender_id = l.id);
  if v_vor is distinct from v_nach then raise exception 'NP-RUNDE ABBRUCH – Selbstprüfung: Nachprüfungs-Stand (Status, Zähler, Antworten) hat sich geändert – alles zurückgerollt'; end if;
  if exists (select 1 from schule.lernender l where l.aktiv and schule.cockpit_np_karten(l.id, 0) <> '[]'::jsonb) and schule.wd_regel('cockpit_np_runde', 0) = 1 then raise exception 'NP-RUNDE ABBRUCH – Selbstprüfung: Mischkarten-Nachprüfung nicht abgeschaltet'; end if;
  if v_probe then raise exception 'PROBE OK (% ) – alles zurückgerollt; % besprochene Etappen, Stand unverändert', v_msg, jsonb_array_length(v_vor); end if;
  raise notice 'NP-RUNDE: %', v_msg;
end $npr$;
