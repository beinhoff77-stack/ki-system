-- EINST-WDH – zwei Server-Schalter in den Katalog der Einstellungsseite (Probelauf – rollt am Ende ALLES zurück).
-- Erzeugt von tools/tests/einst_wdh_einspielen.py – nicht von Hand ändern. Test: tools/tests/einst_wdh_test.py.
-- Neu: genau zwei Zeilen in schule.regel_katalog: wdh_rueckfall (Falsche Wiederholung: eine Wiederholung zurück; 0 = bleibt, 1 = fällt eine zurück) und
--   wdh_fragen_zaehlen (Fragen je Wiederholung mitzählen; 1 = an, 0 = aus). Gruppe wiederholung, Unterüberschrift „Wiederholungsstufen“, einstellbar ja, schreibbar,
--   stufe 1 (freigegeben_stufen bleibt [1]), typ zahl 0..1 Schritt 1 (die App bedient nur typ zahl), wirkt sofort (ab der nächsten Antwort), Risiko mittel bzw. niedrig.
-- Unverändert: schule.regel (Werte, Hinweise, JSON-Typ Zahl), alle Funktionen und Leser, der Trigger regel_einst_revision, Rechte, alle anderen Katalogzeilen.
-- Vorbedingungen (sonst Abbruch „nichts geändert“): md5 der acht Funktionen {einst_berechtigt, einst_wert_fehler, einst_regel_geaendert, einst_lesen, einst_setzen,
--   api.schule_einstellungen_lesen/_setzen, wd_regel}; Trigger regel_einst_revision an; Katalog genau 64 Zeilen (alt) bzw. 66 (neu), schreibbar genau die 15 Stufe-1-Werte (alt)
--   bzw. + die zwei neuen (neu); keine Trigger auf schule.regel_katalog; beide Schlüssel in schule.regel mit JSON-ZAHL 0 oder 1; mindestens eine Funktion in schema schule
--   liest jeden der beiden Schlüssel über wd_regel. Weiche: beide Katalogzeilen fehlen -> anlegen; beide da -> nichts anlegen, nur prüfen; genau eine -> Abbruch.
-- Selbstprüfung (Erst- und Zweitlauf): Katalog 66 und schreibbar 17; die zwei Zeilen = Soll (Prüfsumme der tatsächlichen Spalten); alle anderen Katalogzeilen unverändert (Prüfsumme),
--   Revisionen unverändert; schule.regel unverändert; einst_wert_fehler nimmt 0 und 1 an und lehnt true, 2, 0.5, null und Text ab; einst_lesen liefert beide Schlüssel schreibbar
--   mit Wert als Zahl, freigegeben_stufen [1]. Probelauf: zusätzlich A>B>A je Schlüssel über schule.einst_setzen (Revision, Protokoll, Leser schule.wd_regel sieht den neuen Wert), Ablehnungen, dann raise exception mit Kurzmeldung – nichts bleibt.
-- Eine do-Anweisung = eine Transaktion; lock_timeout 3 s; gleiche Sperre wie die Seite (schule.regel_einstellungen). Kein DROP, kein DELETE.
do $ew$
declare
  fehler text[] := '{}'; n_neu int; n int; v_kurz text; r record; q record; v_y jsonb; v_x jsonb; v_vor jsonb; v_kv jsonb; v_meta0 text; v_nicht text[] := '{}'; v_ok int := 0; v_alt int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  -- Voraussetzungen
  if to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null or to_regclass('schule.regel_protokoll') is null or to_regclass('schule.regel_schreibauftrag') is null then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: EINST-S1 (Katalog, Protokoll, Schreibauftrag) ist nicht eingespielt'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    ('schule.einst_berechtigt(text)', '0e88595d0336305a8429e4b7c84dbfd5'),
    ('schule.einst_wert_fehler(schule.regel_katalog, jsonb)', '4cedba60620ab4cd457ff20983148d95'),
    ('schule.einst_regel_geaendert()', '6a5f10cd9d5cdd43f068fea30ad622b9'),
    ('schule.einst_lesen()', '5f28b5757c2c35c5814626710917db4a'),
    ('schule.einst_setzen(bigint, text, jsonb)', '63e29f2396333868e9c554d7776b6a6c'),
    ('api.schule_einstellungen_lesen(text, jsonb)', 'c9e3ebd4024e185a33644f2a46e32aa0'),
    ('api.schule_einstellungen_setzen(text, jsonb)', 'eeac2ad25bbfc1a84cf1955d135e498a'),
    ('schule.wd_regel(text, integer)', '5ce743b025555520c3628db48545f309')) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet %s)', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and not t.tgisinternal
                  and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()') and t.tgenabled = 'O' and t.tgtype = 29 and t.tgqual is null and t.tgattr::text = '') then
    fehler := fehler || text 'Trigger regel_einst_revision fehlt, ist abgeschaltet oder anders gebaut'; end if;
  if exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then
    fehler := fehler || text 'schule.regel_katalog hat Trigger (nicht erwartet)'; end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-WDH ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- gleiche Sperre wie die Seite, dann die betroffenen Zeilen in fester Reihenfolge (schule.regel, dann Katalog)
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel x where x.schluessel = any(array['wdh_rueckfall', 'wdh_fragen_zaehlen']) order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel = any(array['wdh_rueckfall', 'wdh_fragen_zaehlen']) order by c.schluessel for update;
  n_neu := (select count(*) from schule.regel_katalog k where k.schluessel = any(array['wdh_rueckfall', 'wdh_fragen_zaehlen']));
  if n_neu = 1 then raise exception 'EINST-WDH ABBRUCH – nichts geändert: nur eine der zwei Katalogzeilen ist da (Teilzustand) – bitte prüfen'; end if;
  if (select count(*) from schule.regel_katalog) <> 64 + n_neu then
    fehler := fehler || format('Katalog hat %s Zeilen, erwartet %s', (select count(*) from schule.regel_katalog), 64 + n_neu); end if;
  if (select array_agg(k.schluessel order by k.schluessel) from schule.regel_katalog k where k.schreibbar)
       is distinct from (select array_agg(x order by x) from unnest(array['cockpit_fehler', 'cockpit_lerntage', 'sterne_bonus_richtig', 'sterne_etappe_abgelegt', 'sterne_expedition_fehlerfrei', 'sterne_expedition_geschafft', 'sterne_flug_abgelegt', 'sterne_landung_ohne_fehler', 'sterne_landung_sonst', 'sterne_landung_wenig_fehler', 'sterne_ort_geschafft', 'sterne_test_richtig', 'sterne_uebung_mit_hilfe', 'sterne_uebung_richtig', 'sterne_wdh_richtig'] || case when n_neu = 2 then array['wdh_rueckfall', 'wdh_fragen_zaehlen'] else '{}'::text[] end) x) then
    fehler := fehler || text 'schreibbar ist nicht genau die erwartete Menge (15 Stufe-1-Werte, nach dem Einspielen + die zwei neuen)'; end if;
  -- beide Schlüssel in schule.regel: JSON-ZAHL 0 oder 1 (nicht true/false: schule.wd_regel castet mit ::int)
  for r in select s, x.wert, x.schluessel is null fehlt from unnest(array['wdh_rueckfall', 'wdh_fragen_zaehlen']) s left join schule.regel x on x.schluessel = s loop
    if r.fehlt then fehler := fehler || format('%s fehlt in schule.regel', r.s);
    elsif jsonb_typeof(r.wert) <> 'number' or r.wert not in ('0'::jsonb, '1'::jsonb) then fehler := fehler || format('%s: Wert %s ist keine JSON-Zahl 0 oder 1', r.s, r.wert::text); end if;
  end loop;
  -- lesende Stellen: mindestens eine Funktion in schema schule liest den Schlüssel über wd_regel
  for r in select s from unnest(array['wdh_rueckfall', 'wdh_fragen_zaehlen']) s loop
    if not exists (select 1 from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.prosrc like '%wd\_regel(''' || r.s || '''%' escape '\') then
      fehler := fehler || format('keine Funktion in schule liest %s über wd_regel', r.s); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'EINST-WDH ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Stand vorher (für „alles andere unverändert“)
  v_vor := (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x);
  v_kv := (select jsonb_object_agg(k.schluessel, k.revision) from schule.regel_katalog k where k.schluessel <> all(array['wdh_rueckfall', 'wdh_fragen_zaehlen']));
  v_meta0 := (select md5(string_agg(coalesce(k.schluessel::text::text, '∅') || '|' || coalesce(k.gruppe::text::text, '∅') || '|' || coalesce(k.untergruppe::text::text, '∅') || '|' || coalesce(k.einstellbar::text::text, '∅') || '|' || coalesce(k.stufe::smallint::text, '∅') || '|' || coalesce(k.block::text::text, '∅') || '|' || coalesce(k.typ::text::text, '∅') || '|' || coalesce(k.json_typ::text::text, '∅') || '|' || coalesce(k.min::jsonb::text, '∅') || '|' || coalesce(k.max::jsonb::text, '∅') || '|' || coalesce(k.schritt::jsonb::text, '∅') || '|' || coalesce(k.standard::jsonb::text, '∅') || '|' || coalesce(k.aus_wert::jsonb::text, '∅') || '|' || coalesce(k.hat_aus::boolean::text, '∅') || '|' || coalesce(k.risiko::text::text, '∅') || '|' || coalesce(k.wirkung_ab::text::text, '∅') || '|' || coalesce(k.bedingungen::jsonb::text, '∅') || '|' || coalesce(k.info::jsonb::text, '∅') || '|' || coalesce(k.schreibbar::boolean::text, '∅'), chr(10) order by k.schluessel)) from schule.regel_katalog k where k.schluessel <> all(array['wdh_rueckfall', 'wdh_fragen_zaehlen']));
  if n_neu = 0 then
    insert into schule.regel_katalog (schluessel, gruppe, untergruppe, einstellbar, stufe, block, typ, json_typ, min, max, schritt, standard, aus_wert, hat_aus, risiko, wirkung_ab, bedingungen, info, schreibbar)
    values
    ('wdh_rueckfall', 'wiederholung', 'Wiederholungsstufen', 'ja', 1::smallint, null::text, 'zahl', null::text, '0'::jsonb, '1'::jsonb, '1'::jsonb, '0'::jsonb, null::jsonb, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Falsche Wiederholung: eine Wiederholung zurück", "einheit": "", "erklaerung": "Wert 0 = Aus (heute): Wird eine Wiederholung falsch beantwortet, bleibt die Etappe auf derselben Wiederholung (A–E) und kommt am nächsten Lerntag noch einmal. Wert 1 = An: Die Etappe fällt eine Wiederholung zurück (z. B. von C auf B) – so war es bis zum 5.12.2026. In beiden Fällen geht die Etappe beim zweiten Fehler in Folge wieder auf.", "risiko_grund": "ändert für alle Kinder, wie streng eine falsche Wiederholung gewertet wird (nur neue Antworten, nichts geht verloren)", "heutiger_wert": 0, "repo_standard": 0, "anmerkung": "JSON-Zahl 0 oder 1 (nicht true/false): schule.wd_regel liest den Wert mit ::int.", "wirkung_hinweis": "Gilt ab der nächsten Antwort, nicht rückwirkend: bereits gebuchte Wiederholungen bleiben, wie sie sind.", "bereich_geschaetzt": false}'::jsonb, true),
    ('wdh_fragen_zaehlen', 'wiederholung', 'Wiederholungsstufen', 'ja', 1::smallint, null::text, 'zahl', null::text, '0'::jsonb, '1'::jsonb, '1'::jsonb, '1'::jsonb, null::jsonb, false, 'niedrig', 'sofort', '[]'::jsonb, '{"titel": "Fragen je Wiederholung mitzählen", "einheit": "", "erklaerung": "Wert 1 = An (heute): Der Überblick zeigt in den Kästchen A–E, wie viele Fragen das Kind je Wiederholung gebraucht hat (richtig, falsch, mit Tipp). Wert 0 = Aus: Es wird nicht mehr gezählt; schon gezählte Werte bleiben stehen, die Kästchen zeigen für neue Wiederholungen nur einen Haken. Ändert nichts am Lernen.", "risiko_grund": "nur ein Zähler für die Auswertung im Überblick – ändert nichts am Lernen", "heutiger_wert": 1, "repo_standard": 1, "anmerkung": "JSON-Zahl 0 oder 1 (nicht true/false): schule.wd_regel liest den Wert mit ::int.", "wirkung_hinweis": "Gilt ab der nächsten Antwort; schon gezählte Werte bleiben erhalten.", "bereich_geschaetzt": false}'::jsonb, true);
    v_kurz := 'eingespielt';
  else
    v_kurz := 'schon eingespielt, nichts geändert';
  end if;
  -- Selbstprüfung (Erst- und Zweitlauf)
  if (select count(*) from schule.regel_katalog) <> 66 then raise exception 'EINST-WDH ABBRUCH – nichts geändert: Katalog hat nicht 66 Zeilen'; end if;
  if (select md5(string_agg(coalesce(k.schluessel::text::text, '∅') || '|' || coalesce(k.gruppe::text::text, '∅') || '|' || coalesce(k.untergruppe::text::text, '∅') || '|' || coalesce(k.einstellbar::text::text, '∅') || '|' || coalesce(k.stufe::smallint::text, '∅') || '|' || coalesce(k.block::text::text, '∅') || '|' || coalesce(k.typ::text::text, '∅') || '|' || coalesce(k.json_typ::text::text, '∅') || '|' || coalesce(k.min::jsonb::text, '∅') || '|' || coalesce(k.max::jsonb::text, '∅') || '|' || coalesce(k.schritt::jsonb::text, '∅') || '|' || coalesce(k.standard::jsonb::text, '∅') || '|' || coalesce(k.aus_wert::jsonb::text, '∅') || '|' || coalesce(k.hat_aus::boolean::text, '∅') || '|' || coalesce(k.risiko::text::text, '∅') || '|' || coalesce(k.wirkung_ab::text::text, '∅') || '|' || coalesce(k.bedingungen::jsonb::text, '∅') || '|' || coalesce(k.info::jsonb::text, '∅') || '|' || coalesce(k.schreibbar::boolean::text, '∅'), chr(10) order by k.schluessel)) from schule.regel_katalog k where k.schluessel = any(array['wdh_rueckfall', 'wdh_fragen_zaehlen'])) is distinct from (select md5(string_agg(coalesce(v.schluessel::text::text, '∅') || '|' || coalesce(v.gruppe::text::text, '∅') || '|' || coalesce(v.untergruppe::text::text, '∅') || '|' || coalesce(v.einstellbar::text::text, '∅') || '|' || coalesce(v.stufe::smallint::text, '∅') || '|' || coalesce(v.block::text::text, '∅') || '|' || coalesce(v.typ::text::text, '∅') || '|' || coalesce(v.json_typ::text::text, '∅') || '|' || coalesce(v.min::jsonb::text, '∅') || '|' || coalesce(v.max::jsonb::text, '∅') || '|' || coalesce(v.schritt::jsonb::text, '∅') || '|' || coalesce(v.standard::jsonb::text, '∅') || '|' || coalesce(v.aus_wert::jsonb::text, '∅') || '|' || coalesce(v.hat_aus::boolean::text, '∅') || '|' || coalesce(v.risiko::text::text, '∅') || '|' || coalesce(v.wirkung_ab::text::text, '∅') || '|' || coalesce(v.bedingungen::jsonb::text, '∅') || '|' || coalesce(v.info::jsonb::text, '∅') || '|' || coalesce(v.schreibbar::boolean::text, '∅'), chr(10) order by v.schluessel)) from (values
    ('wdh_rueckfall', 'wiederholung', 'Wiederholungsstufen', 'ja', 1::smallint, null::text, 'zahl', null::text, '0'::jsonb, '1'::jsonb, '1'::jsonb, '0'::jsonb, null::jsonb, false, 'mittel', 'sofort', '[]'::jsonb, '{"titel": "Falsche Wiederholung: eine Wiederholung zurück", "einheit": "", "erklaerung": "Wert 0 = Aus (heute): Wird eine Wiederholung falsch beantwortet, bleibt die Etappe auf derselben Wiederholung (A–E) und kommt am nächsten Lerntag noch einmal. Wert 1 = An: Die Etappe fällt eine Wiederholung zurück (z. B. von C auf B) – so war es bis zum 5.12.2026. In beiden Fällen geht die Etappe beim zweiten Fehler in Folge wieder auf.", "risiko_grund": "ändert für alle Kinder, wie streng eine falsche Wiederholung gewertet wird (nur neue Antworten, nichts geht verloren)", "heutiger_wert": 0, "repo_standard": 0, "anmerkung": "JSON-Zahl 0 oder 1 (nicht true/false): schule.wd_regel liest den Wert mit ::int.", "wirkung_hinweis": "Gilt ab der nächsten Antwort, nicht rückwirkend: bereits gebuchte Wiederholungen bleiben, wie sie sind.", "bereich_geschaetzt": false}'::jsonb, true),
    ('wdh_fragen_zaehlen', 'wiederholung', 'Wiederholungsstufen', 'ja', 1::smallint, null::text, 'zahl', null::text, '0'::jsonb, '1'::jsonb, '1'::jsonb, '1'::jsonb, null::jsonb, false, 'niedrig', 'sofort', '[]'::jsonb, '{"titel": "Fragen je Wiederholung mitzählen", "einheit": "", "erklaerung": "Wert 1 = An (heute): Der Überblick zeigt in den Kästchen A–E, wie viele Fragen das Kind je Wiederholung gebraucht hat (richtig, falsch, mit Tipp). Wert 0 = Aus: Es wird nicht mehr gezählt; schon gezählte Werte bleiben stehen, die Kästchen zeigen für neue Wiederholungen nur einen Haken. Ändert nichts am Lernen.", "risiko_grund": "nur ein Zähler für die Auswertung im Überblick – ändert nichts am Lernen", "heutiger_wert": 1, "repo_standard": 1, "anmerkung": "JSON-Zahl 0 oder 1 (nicht true/false): schule.wd_regel liest den Wert mit ::int.", "wirkung_hinweis": "Gilt ab der nächsten Antwort; schon gezählte Werte bleiben erhalten.", "bereich_geschaetzt": false}'::jsonb, true)) v(schluessel, gruppe, untergruppe, einstellbar, stufe, block, typ, json_typ, min, max, schritt, standard, aus_wert, hat_aus, risiko, wirkung_ab, bedingungen, info, schreibbar)) then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: die zwei Katalogzeilen weichen vom Soll ab (Metadaten)'; end if;
  if (select md5(string_agg(coalesce(k.schluessel::text::text, '∅') || '|' || coalesce(k.gruppe::text::text, '∅') || '|' || coalesce(k.untergruppe::text::text, '∅') || '|' || coalesce(k.einstellbar::text::text, '∅') || '|' || coalesce(k.stufe::smallint::text, '∅') || '|' || coalesce(k.block::text::text, '∅') || '|' || coalesce(k.typ::text::text, '∅') || '|' || coalesce(k.json_typ::text::text, '∅') || '|' || coalesce(k.min::jsonb::text, '∅') || '|' || coalesce(k.max::jsonb::text, '∅') || '|' || coalesce(k.schritt::jsonb::text, '∅') || '|' || coalesce(k.standard::jsonb::text, '∅') || '|' || coalesce(k.aus_wert::jsonb::text, '∅') || '|' || coalesce(k.hat_aus::boolean::text, '∅') || '|' || coalesce(k.risiko::text::text, '∅') || '|' || coalesce(k.wirkung_ab::text::text, '∅') || '|' || coalesce(k.bedingungen::jsonb::text, '∅') || '|' || coalesce(k.info::jsonb::text, '∅') || '|' || coalesce(k.schreibbar::boolean::text, '∅'), chr(10) order by k.schluessel)) from schule.regel_katalog k where k.schluessel <> all(array['wdh_rueckfall', 'wdh_fragen_zaehlen'])) is distinct from v_meta0
     or (select jsonb_object_agg(k.schluessel, k.revision) from schule.regel_katalog k where k.schluessel <> all(array['wdh_rueckfall', 'wdh_fragen_zaehlen'])) is distinct from v_kv then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: andere Katalogzeilen haben sich verändert'; end if;
  if (select array_agg(k.schluessel order by k.schluessel) from schule.regel_katalog k where k.schreibbar)
       is distinct from (select array_agg(x order by x) from unnest(array['cockpit_fehler', 'cockpit_lerntage', 'sterne_bonus_richtig', 'sterne_etappe_abgelegt', 'sterne_expedition_fehlerfrei', 'sterne_expedition_geschafft', 'sterne_flug_abgelegt', 'sterne_landung_ohne_fehler', 'sterne_landung_sonst', 'sterne_landung_wenig_fehler', 'sterne_ort_geschafft', 'sterne_test_richtig', 'sterne_uebung_mit_hilfe', 'sterne_uebung_richtig', 'sterne_wdh_richtig'] || array['wdh_rueckfall', 'wdh_fragen_zaehlen']) x) then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: schreibbar ist nicht genau 15 + 2'; end if;
  if (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x) is distinct from v_vor then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: schule.regel hat sich verändert'; end if;
  -- Typ und Bereich nach dem Katalog: 0 und 1 gültig, alles andere abgelehnt (heutiger Wert muss gültig sein)
  for r in select k.schluessel, k from schule.regel_katalog k where k.schluessel = any(array['wdh_rueckfall', 'wdh_fragen_zaehlen']) loop
    if schule.einst_wert_fehler(r.k, '0'::jsonb) is not null or schule.einst_wert_fehler(r.k, '1'::jsonb) is not null
       or schule.einst_wert_fehler(r.k, (select x.wert from schule.regel x where x.schluessel = r.schluessel)) is not null
       or schule.einst_wert_fehler(r.k, 'true'::jsonb) is distinct from 'EINST_TYP' or schule.einst_wert_fehler(r.k, '"1"'::jsonb) is distinct from 'EINST_TYP'
       or schule.einst_wert_fehler(r.k, '2'::jsonb) is distinct from 'EINST_BEREICH' or schule.einst_wert_fehler(r.k, '-1'::jsonb) is distinct from 'EINST_BEREICH'
       or schule.einst_wert_fehler(r.k, '0.5'::jsonb) is distinct from 'EINST_GANZZAHL' or schule.einst_wert_fehler(r.k, 'null'::jsonb) is distinct from 'EINST_NULL_NICHT_ERLAUBT' then
      raise exception 'EINST-WDH ABBRUCH – nichts geändert: Typ-/Bereichsprüfung für % passt nicht', r.schluessel; end if;
  end loop;
  -- die Seite sieht beide Einträge schreibbar, mit Zahl als Wert; Stufenfreigabe unverändert
  v_x := schule.einst_lesen();
  if v_x->'freigegeben_stufen' <> '[1]'::jsonb
     or (select count(*) from jsonb_array_elements(v_x->'regeln') e where e->>'schluessel' = any(array['wdh_rueckfall', 'wdh_fragen_zaehlen']) and (e->>'schreibbar')::boolean and e->>'typ' = 'zahl'
                and jsonb_typeof(e->'wert') = 'number' and (e->>'wert_vorhanden')::boolean and e->>'gruppe' = 'wiederholung' and e->>'untergruppe' = 'Wiederholungsstufen'
                and e->>'titel' is not null and e->>'erklaerung' is not null and (e->>'min')::int = 0 and (e->>'max')::int = 1 and (e->>'schritt')::int = 1) <> 2
     or jsonb_array_length(v_x->'regeln') <> (select count(*) from schule.regel_katalog k where k.einstellbar in ('ja', 'nein-gesperrt')) then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: die Seiten-Lesefunktion liefert die zwei Einträge nicht wie erwartet'; end if;
  if (select count(*) from pg_class c where c.oid = to_regclass('schule.regel_katalog') and (not c.relrowsecurity
        or exists (select 1 from aclexplode(c.relacl) a where a.grantee = 0 or a.grantee in (select o.oid from pg_roles o where o.rolname in ('anon', 'authenticated', 'council_mcp'))))) > 0 then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: Rechte oder RLS von schule.regel_katalog nicht wie erwartet'; end if;
  v_kurz := format('%s; Katalog %s (schreibbar %s); heutige Werte wdh_rueckfall=%s, wdh_fragen_zaehlen=%s', v_kurz, (select count(*) from schule.regel_katalog),
                   (select count(*) from schule.regel_katalog k where k.schreibbar), (select x.wert::text from schule.regel x where x.schluessel = 'wdh_rueckfall'),
                   (select x.wert::text from schule.regel x where x.schluessel = 'wdh_fragen_zaehlen'));
  -- Probe: je Schlüssel A > B > A über die Funktion der Seite (alles in dieser Transaktion, wird zurückgerollt)
  v_nicht := '{}';
  for r in select k.schluessel s, k.revision rev, x.wert w from schule.regel_katalog k join schule.regel x on x.schluessel = k.schluessel where k.schluessel = any(array['wdh_rueckfall', 'wdh_fragen_zaehlen']) order by 1 loop
    -- Ablehnungen (ändern nichts)
    for q in select * from (values (1, 'true', 'EINST_TYP'), (2, '"1"', 'EINST_TYP'), (3, '2', 'EINST_BEREICH'), (4, '-1', 'EINST_BEREICH'), (5, '0.5', 'EINST_GANZZAHL'),
                                   (6, 'null', 'EINST_NULL_NICHT_ERLAUBT')) t(nr, w, c) loop
      v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-ew-' || r.s || '-' || q.nr, 'aenderungen',
               jsonb_build_array(jsonb_build_object('schluessel', r.s, 'wert', q.w::jsonb, 'revision', r.rev))));
      if v_y->'fehler'->0->>'code' is distinct from q.c then v_nicht := v_nicht || format('Ablehnung %s %s: %s', r.s, q.w, coalesce(v_y->'fehler'->0->>'code', 'angenommen')); end if;
    end loop;
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-ew-alt-' || r.s, 'aenderungen',
             jsonb_build_array(jsonb_build_object('schluessel', r.s, 'wert', 1 - (r.w #>> '{}')::int, 'revision', r.rev + 7))));
    if v_y->'fehler'->0->>'code' is distinct from 'EINST_STAND_VERALTET' then v_nicht := v_nicht || format('Revision %s', r.s); end if;
    -- A > B
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-ew-ab-' || r.s, 'aenderungen',
             jsonb_build_array(jsonb_build_object('schluessel', r.s, 'wert', 1 - (r.w #>> '{}')::int, 'revision', r.rev))));
    if not coalesce((v_y->>'ok')::boolean, false) or not coalesce((v_y->>'geaendert')::boolean, false) or (v_y->'aenderungen'->0->>'revision')::int <> r.rev + 1
       or schule.wd_regel(r.s, 9) <> 1 - (r.w #>> '{}')::int
       or (select jsonb_typeof(x.wert) from schule.regel x where x.schluessel = r.s) <> 'number' then v_nicht := v_nicht || format('A>B %s', r.s); end if;
    -- B > A
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-ew-ba-' || r.s, 'aenderungen',
             jsonb_build_array(jsonb_build_object('schluessel', r.s, 'wert', (r.w #>> '{}')::int, 'revision', r.rev + 1))));
    if not coalesce((v_y->>'ok')::boolean, false) or (v_y->'aenderungen'->0->>'revision')::int <> r.rev + 2 or schule.wd_regel(r.s, 9) <> (r.w #>> '{}')::int
       or (select jsonb_typeof(x.wert) from schule.regel x where x.schluessel = r.s) <> 'number' then v_nicht := v_nicht || format('B>A %s', r.s); end if;
    if (select count(*) from schule.regel_protokoll p where p.schluessel = r.s and p.art = 'seite' and p.im_katalog and p.revision_nachher > r.rev) <> 2 then v_nicht := v_nicht || format('Protokoll %s', r.s); end if;
    v_ok := v_ok + 1;
  end loop;
  -- beide Schlüssel in einer Anfrage (alles oder nichts)
  v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-ew-beide', 'aenderungen', jsonb_build_array(
           jsonb_build_object('schluessel', 'wdh_rueckfall', 'wert', 1 - (select (x.wert #>> '{}')::int from schule.regel x where x.schluessel = 'wdh_rueckfall'),
                              'revision', (select k.revision from schule.regel_katalog k where k.schluessel = 'wdh_rueckfall')),
           jsonb_build_object('schluessel', 'wdh_fragen_zaehlen', 'wert', 5, 'revision', (select k.revision from schule.regel_katalog k where k.schluessel = 'wdh_fragen_zaehlen')))));
  if coalesce((v_y->>'ok')::boolean, true) or v_y->'fehler'->0->>'code' is distinct from 'EINST_BEREICH'
     or (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x where x.schluessel = any(array['wdh_rueckfall', 'wdh_fragen_zaehlen'])) is distinct from (select jsonb_object_agg(e.key, e.value) from jsonb_each(v_vor) e where e.key = any(array['wdh_rueckfall', 'wdh_fragen_zaehlen'])) then
    v_nicht := v_nicht || text 'alles oder nichts'; end if;
  if (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x) is distinct from v_vor then v_nicht := v_nicht || text 'Werte nicht wie vorher'; end if;
  if exists (select 1 from schule.regel_schreibauftrag a where a.verbraucht_am is null) then v_nicht := v_nicht || text 'Schreibauftrag offen'; end if;
  v_kurz := v_kurz || format('; A>B>A %s/2, Protokoll %s Zeilen dieser Schlüssel', v_ok, (select count(*) from schule.regel_protokoll p where p.schluessel = any(array['wdh_rueckfall', 'wdh_fragen_zaehlen'])));
  raise exception '%', left(format('EINST-WDH PROBELAUF %s – %s – ALLES zurückgerollt',
    case when cardinality(v_nicht) = 0 then 'bestanden' else 'NICHT vollständig (' || array_to_string(v_nicht, ', ') || ')' end, v_kurz), 595);
end $ew$;
