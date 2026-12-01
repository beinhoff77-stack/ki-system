-- Bestands-Berichtigung 4 (PROBELAUF (rollt am Ende ALLES zurück)): 11 Paare (alte Aufgabe -> berichtigte neue), 0 Regeln, 33 Fehlbilder, 3 Einheiten.
-- Gleiches Verfahren wie Bestands-Berichtigung 1 bis 3 (tools/bestand_berichtigung4_sql.py; Paket von tools/bestand_berichtigung3_sql.py übernommen). Alle 11 Paare sind Pflicht, keins wird übersprungen.
-- Inhaltsprobe je Paar: die über Einheit, Vorrat, Lernkarte, Antworttyp, Frage-JSON, Antworten, Lösung (Runden-Aufgaben: Platz) erkannte alte Aufgabe muss
-- auch Tipp, Lösungsweg und genau die alten Fehlbilder haben, ihr Platz darf nicht doppelt belegt sein; Gegenprobe Einheit/Stufe/Vorrat/Antworttyp/Teilfähigkeit und Kennnummer.
-- Kennnummer-Probe je Paar vor der Erkennung: die Zeile mit der live gelesenen Kennnummer muss da sein und den erwarteten Stand haben.
-- ALLE ODER KEINS (Urteil 1264): ein offener Verweis (Mischkarte, laufende Testsitzung, falscher 1. Anlauf ohne Folgeversuch) auf eine alte Aufgabe
-- bricht den GANZEN Lauf ab (Meldung nennt Paar und Verweis); „zurueckgestellt“ im Bericht ist darum immer []. statement_timeout 170 s (wie Bestands-Berichtigung 3:
-- Fingerabdruck über die ganzen Tabellen; dort lief der Live-Probelauf mit 60 Paaren unter 120 s; hier 11 Paare), lock_timeout 3 s.
-- Zählprüfungen am Ende: neu = gesperrt, Regeln/Fehlbilder = Soll, neu + fertig + zurückgestellt = alle Paare.
-- BETRIEB: in einer Lernpause, EIN Transaktionsaufruf (die ganze Datei), keine parallelen Inhaltsimporte. Erwarteter Bericht am Live-Stand:
-- neu_eingefuegt 11, alte_gesperrt 11, regeln_neu 0, fehlbilder_neu 33, einheiten_geaendert 3, zurueckgestellt [] (zweiter Lauf: schon_berichtigt 11).
-- NUR SPERREN (ohne Ersatz, eigener Block vor dem Paar-Block): BB4-11, BB4-12; Bericht unter „nur_sperren“.
-- VORRAT: Jede neue Aufgabe kommt in denselben Vorrat wie die alte (Pool alt = Pool neu, auch „test“); das Paket prüft, dass die Zahl freigegebener
-- Aufgaben je Einheit/Lernkarte/Vorrat gleich bleibt – die einzige reguläre Test-Aufgabe einer Etappe wird so durch ihre berichtigte Fassung ersetzt.
-- VORAUSSETZUNG: NF-S UND VTEST-S (supabase/migrations/20261212_vtest_s.sql) eingespielt: test_starten_intern, nachtest_auswahl, nachtest_stand exakt in der VTEST-S-Fassung
-- (nur freigegebene Aufgaben, auch im Verstehens-Modus), Tabelle schule.aufgabe_vtest vorhanden – sonst Abbruch. Der reine NF-S-Stand wird nicht mehr angenommen.
-- Kein Vorgänger darf in schule.aufgabe_vtest stehen (aufgabe_id oder ersetzt_test) – mit GENAU EINER Ausnahme (Entscheidung des Nutzers): BB4-03. Die Zeile
-- VT1B-170 (aufgabe_id 52098) muss vorher ersetzt_test = alter Vorgänger von BB4-03 haben; das Paket setzt ersetzt_test auf die neue berichtigte Aufgabe
-- (genau 1 Zeile, sonst nichts in aufgabe_vtest; die neue Aufgabe selbst kommt nicht in aufgabe_vtest). Fingerabdruck über aufgabe_vtest ohne diese Zeile,
-- die Zeile selbst Spalte für Spalte (nur ersetzt_test anders); Schreibprüfung erwartet in aufgabe_vtest genau diese 1 Zeile (zweiter Lauf: 0).
-- LERNPAUSE: von VOR der Verweisprüfung bis zum Ende dieses Aufrufs (Mischkarten-Fenster, siehe inhalte/mathe-profi/bestand-berichtigung-4/README.md).
-- Ein Aufruf, eine Transaktion, kein BEGIN/COMMIT. Jede Abweichung = Abbruch, ALLES zurück. Wiederholbar: ein zweiter Lauf erkennt „schon berichtigt“ (voller Sollvergleich) und schreibt nichts.
-- Je Paar: Zustand neu (alte freigegeben, neue fehlt) | fertig (alte gesperrt, neue da und gleich dem Soll in ALLEN Feldern, Regel und Fehlbildern) | zurueckgestellt (offener Verweis:
-- das Paar bleibt UNBERÜHRT – weder neue Aufgabe noch Sperre, damit die Lernkarte nie eine Aufgabe mehr zählt) | sonst Abbruch (nicht erkannt, Zwischenstand, Einheit nicht freigegeben).
-- Reihenfolge: Einheitszeilen sperren (FOR NO KEY UPDATE) -> Verweisprüfung 1 -> einfügen -> Antwortprobe (alle Soll-Antworten richtig, alle Fehlantworten gültig und falsch, Fehlbild erkannt)
-- -> je Einheit: Verweisprüfung 2 unmittelbar vor dem Sperren (neuer Verweis = Abbruch) -> Einheit 'geprueft', freigegeben = false, Einheit 'freigegeben' -> Nachprüfungen.
-- Offener Verweis auf die alte Aufgabe: ausgegebene, nicht eingelöste Mischkarte (<24 h), laufende Testsitzung mit der Aufgabe, falscher 1. Anlauf ohne Folgeversuch (<2 h).
-- Nebenwirkungsprüfung: (1) Trigger auf einheit/aufgabe/aufgabe_regel/aufgabe_fehlbild: Textsuche in der Funktion (kein Schreiben/Melden); (2) Trigger-Satz samt Funktionstext vorher = nachher;
-- (3) in KEINER Tabelle des Schemas schule steht eine von dieser Transaktion geschriebene Zeile (xmin) außer aufgabe (neu + gesperrt), aufgabe_regel, aufgabe_fehlbild, einheit
--     und der einen Zeile VT1B-170 in aufgabe_vtest;
-- (4) Fingerabdruck (md5 über die Zeilen) der UNBERÜHRTEN Zeilen von aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild vorher = nachher; (5) karte_ziel / karte_typen_noetig /
-- karte_schwer_noetig / karte_anwenden_noetig (alle vier Pflicht) je betroffener Lernkarte vorher = nachher; (6) Zahl freigegebener Aufgaben je Einheit/Vorrat/Lernkarte gleich;
-- (7) Einheitszeile nach dem Statuswechsel Spalte für Spalte gleich. GRENZEN (ehrlich): xmin sieht keine Löschungen, Sequenzänderungen, externe Effekte, fremde Schemas und nicht
-- zuverlässig Untertransaktionen; die Trigger-Textsuche sieht delegierte/dynamische Schreibvorgänge nicht (dafür (3)); versuch/karte_stand/… haben wegen laufender Kinder-Aktivität
-- keinen Fingerabdruck, nur (3); eine nach Verweisprüfung 2 gezogene Mischkarte schließt nur die Lernpause aus.
select set_config('lock_timeout', '3s', true), set_config('statement_timeout', '170s', true);
-- NUR SPERREN ohne Ersatz (2 Aufgaben: BB4-11, BB4-12; Entscheidung nach der Blindlösung). Eigener Block vor dem Paar-Block, gleiche Transaktion.
-- Je Aufgabe: Erkennung über den Inhalt (genau 1), Kennnummer gleich, Tipp/Lösungsweg wie erwartet, keine Fehlbilder, Gegenprobe Einheit/Stufe/Vorrat/Antworttyp/
-- Teilfähigkeit, nicht in schule.aufgabe_vtest; offener Verweis (Mischkarte, laufende Testsitzung, falscher 1. Anlauf ohne Folgeversuch) = Abbruch (alle oder keins).
-- VORRAT: Lernkarten-Regeln (karte_ziel, karte_typen_noetig, karte_schwer_noetig, karte_anwenden_noetig) vorher = nachher, Übungen je Etappe genau um 1 weniger;
-- Einheitszeile nach dem Statuswechsel gleich; alle übrigen Zeilen von aufgabe, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest unverändert. Schon gesperrt = fertig.
do $bb4s$
declare z record; a schule.aufgabe; fehler text[] := '{}'; gef text[]; d text; cnt bigint; n_sp int := 0; n_fertig int := 0; kk record; wert text; trg text; fn text;
  v_vor jsonb; v_nach jsonb; fp_vor text[]; fp_nach text[]; tr record;
begin
  create temp table bb4s_p on commit drop as select x.*, null::bigint alt_id, null::text zustand from (values
    ('BB4-11', 36561::bigint, 27, 'uebung', 'intervall', 'zahl', $bbj${"text": "Eine Jugendgruppe übernachtet: 18 € pro Person und Nacht, dazu einmal 40 € Endreinigung. Es stehen 410 € zur Verfügung. Wie viele Personen können höchstens übernachten?"}$bbj$::jsonb, null::jsonb, $bbj${"wert": 20}$bbj$::jsonb, $bbj${"tipp": "Kann eine halbe Person mitfahren?", "loesungsweg": "Gegeben: 40 + 18x ≤ 410. Gesucht: größte Personenzahl. Ansatz: Umformen und auf ganze Personen abrunden. Rechnung: 18x ≤ 370 ⇒ x ≤ 20,6. Antwort: Höchstens 20 Personen."}$bbj$::jsonb, $bbj${"einheit_id": 27, "stufe": 3, "pool": "uebung", "antworttyp": "zahl", "teilfaehigkeit": "intervall"}$bbj$::jsonb),
    ('BB4-12', 36185::bigint, 16, 'uebung', 'graph_lesen', 'zahl', $bbj${"text": "Der Graph einer Wanderung zeigt: nach 2 h 8 km, nach 3 h 11 km, danach geht es gleichmäßig weiter. Die Wanderung beginnt um 9 Uhr auf 450 m Höhe. Wie viele km sind es nach 5 h?"}$bbj$::jsonb, null::jsonb, $bbj${"wert": 17, "einheit": "km"}$bbj$::jsonb, $bbj${"tipp": "Wie viele km schafft man in einer Stunde?", "loesungsweg": "Gegeben: 2 h → 8 km, 3 h → 11 km; Uhrzeit und Höhe spielen keine Rolle. Gesucht: Weg nach 5 h. Ansatz: km pro Stunde ablesen, fortsetzen. Rechnung: 3 km pro Stunde; 11 + 2 · 3 = 17. Antwort: Nach 5 h sind es 17 km."}$bbj$::jsonb, $bbj${"einheit_id": 16, "stufe": 3, "pool": "uebung", "antworttyp": "zahl", "teilfaehigkeit": "graph_lesen"}$bbj$::jsonb)
  ) x(bb, kn, e, pool, l, y, af, aa, ao, soll, live);
  for z in select * from bb4s_p order by bb collate "C" loop
    select count(*), min(x.id) into cnt, d from schule.aufgabe x where x.einheit_id = z.e and x.pool is not distinct from z.pool and x.variante_gruppe is not distinct from z.l
       and x.antworttyp is not distinct from z.y and x.frage is not distinct from z.af and x.antworten is not distinct from z.aa and x.loesung is not distinct from z.ao;
    if cnt <> 1 then fehler := fehler || format('%s: alte Aufgabe %s-mal über den Inhalt gefunden (erwartet 1)', z.bb, cnt); continue; end if;
    select * into a from schule.aufgabe where id = d::bigint;
    if z.kn is not null and a.id <> z.kn then fehler := fehler || format('%s: über den Inhalt erkannt %s, Kennnummer %s', z.bb, a.id, z.kn); continue; end if;
    d := concat_ws(', ', case when a.tipp is distinct from z.soll->>'tipp' then 'Tipp' end, case when a.loesungsweg is distinct from z.soll->>'loesungsweg' then 'Lösungsweg' end,
      case when exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = a.id) then 'Fehlbilder' end,
      case when exists (select 1 from jsonb_each_text(z.live) g where (to_jsonb(a)->>g.key) is distinct from g.value) then 'Gegenprobe ' || z.live::text end,
      case when exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id or k.ersetzt_test = a.id) then 'steht in schule.aufgabe_vtest' end,
      case when (select status from schule.einheit where id = z.e) is distinct from 'freigegeben' then 'Einheit nicht freigegeben' end);
    if d <> '' then fehler := fehler || format('%s: alte Aufgabe %s nicht im erwarteten Stand: %s', z.bb, a.id, d); continue; end if;
    update bb4s_p set alt_id = a.id, zustand = case when a.freigegeben then 'neu' else 'fertig' end where bb = z.bb;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH (nur sperren), alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  select count(*) into n_fertig from bb4s_p where zustand = 'fertig';
  perform 1 from schule.einheit where id in (select e from bb4s_p where zustand = 'neu') order by id for no key update;
  for z in select * from bb4s_p where zustand = 'neu' order by bb collate "C" loop
    gef := '{}';
    if exists (select 1 from schule.misch_ausgabe m where m.aufgabe_id = z.alt_id and m.eingeloest_am is null and m.verfallen_am is null and m.ausgegeben_am > now() - interval '24 hours') then gef := gef || 'offene Mischkarte'::text; end if;
    if exists (select 1 from schule.testsitzung s where z.alt_id = any(s.aufgaben) and s.status <> 'abgeschlossen' and s.abgeschlossen_am is null) then gef := gef || 'laufende Testsitzung'::text; end if;
    if exists (select 1 from schule.versuch v where v.aufgabe_id = z.alt_id and v.anlauf = 1 and not v.richtig and v.testsitzung_id is null and v.am > now() - interval '2 hours'
         and not exists (select 1 from schule.versuch w where w.lernender_id = v.lernender_id and w.aufgabe_id = v.aufgabe_id and w.am > v.am)) then gef := gef || 'falscher 1. Anlauf ohne zweiten Versuch'::text; end if;
    if array_length(gef, 1) > 0 then fehler := fehler || format('%s (Aufgabe %s): %s', z.bb, z.alt_id, array_to_string(gef, ', ')); end if;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH (nur sperren), alles zurückgerollt: offener Verweis – alle oder keins. Lernpause abwarten. Betroffen: %', array_to_string(fehler, ' | '); end if;
  create temp table bb4s_v on commit drop as select distinct e, l, pool, null::text karte_vor, null::text karte_nach, null::bigint frei_vor, null::bigint frei_nach,
    (select count(*) from bb4s_p y where y.e = x.e and y.l = x.l and y.pool = x.pool and y.zustand = 'neu') n from bb4s_p x where zustand = 'neu';
  for kk in select * from bb4s_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    update bb4s_v set karte_vor = wert, frei_vor = (select count(*) from schule.aufgabe x where x.einheit_id = kk.e and x.pool = kk.pool and x.variante_gruppe = kk.l and x.freigegeben)
     where e = kk.e and l = kk.l and pool = kk.pool;
  end loop;
  fp_vor := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bb4s_p)),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x)];
  create temp table bb4s_a on commit drop as select x.id, to_jsonb(x) - 'freigegeben' vor from schule.aufgabe x where x.id in (select alt_id from bb4s_p where zustand = 'neu');
  for tr in select distinct e from bb4s_p where zustand = 'neu' order by e loop
    select to_jsonb(x) into v_vor from schule.einheit x where x.id = tr.e;
    update schule.einheit set status = 'geprueft' where id = tr.e;
    update schule.aufgabe set freigegeben = false where id in (select alt_id from bb4s_p where zustand = 'neu' and e = tr.e) and freigegeben;
    get diagnostics cnt = row_count; n_sp := n_sp + cnt;
    update schule.einheit set status = 'freigegeben' where id = tr.e;
    select to_jsonb(x) into v_nach from schule.einheit x where x.id = tr.e;
    if v_nach is distinct from v_vor then fehler := fehler || format('Einheit %s hat sich durch den Statuswechsel verändert', tr.e); end if;
  end loop;
  if n_sp <> (select count(*) from bb4s_p where zustand = 'neu') then fehler := fehler || format('%s statt %s Aufgaben gesperrt', n_sp, (select count(*) from bb4s_p where zustand = 'neu')); end if;
  if exists (select 1 from bb4s_a x join schule.aufgabe y on y.id = x.id where y.freigegeben or to_jsonb(y) - 'freigegeben' is distinct from x.vor) then
    fehler := fehler || 'eine zu sperrende Aufgabe ist nicht gesperrt oder hat sich in einer anderen Spalte verändert'::text; end if;
  for kk in select * from bb4s_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    update bb4s_v set karte_nach = wert, frei_nach = (select count(*) from schule.aufgabe x where x.einheit_id = kk.e and x.pool = kk.pool and x.variante_gruppe = kk.l and x.freigegeben)
     where e = kk.e and l = kk.l and pool = kk.pool;
  end loop;
  if exists (select 1 from bb4s_v where karte_vor is distinct from karte_nach or frei_nach <> frei_vor - n) then
    fehler := fehler || ('Vorrat trägt das Sperren nicht (Lernkarten-Regeln oder Zahl ändern sich anders als erwartet): ' || (select string_agg(format('Einheit %s/%s/%s: %s -> %s (freigegeben %s -> %s)',
      e, l, pool, karte_vor, karte_nach, frei_vor, frei_nach), ' | ') from bb4s_v where karte_vor is distinct from karte_nach or frei_nach <> frei_vor - n)); end if;
  fp_nach := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bb4s_p)),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x)];
  if fp_vor is distinct from fp_nach then fehler := fehler || 'Fingerabdruck der übrigen Zeilen (aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest) hat sich geändert'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH (nur sperren), alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  create temp table bb4s_bericht on commit drop as select jsonb_build_object('gesperrt', n_sp, 'schon_gesperrt', n_fertig,
    'ids', (select jsonb_object_agg(bb, alt_id order by bb) from bb4s_p), 'einheiten', (select coalesce(jsonb_agg(distinct e), '[]') from bb4s_p where zustand = 'neu'),
    'vorrat', (select coalesce(jsonb_agg(jsonb_build_object('einheit', e, 'lernkarte', l, 'vorrat', pool, 'freigegeben_vorher', frei_vor, 'freigegeben_nachher', frei_nach,
               'lernkarten_regeln', karte_nach) order by e, l), '[]') from bb4s_v)) sb;
end $bb4s$;
do $bb4$
declare vt_vor jsonb; vt_nach jsonb; n_vt int := 0; zv record; n_soll_regel int; n_soll_fb int; zw record; ka schule.aufgabe; z record; z2 record; alt schule.aufgabe; neu schule.aufgabe; fehler text[] := '{}'; zurueck text[] := '{}';
  n_alt int; n_neu int; cnt bigint; f jsonb; v jsonb; b jsonb; v_vor jsonb; v_nach jsonb; xid_ xid := pg_current_xact_id()::xid; d text;
  n_neu_ges int := 0; n_gesperrt int := 0; n_fertig int := 0; n_regel_neu int := 0; n_fb_neu int := 0; tr record; trg text; trg_vor text; trg_nach text; gef text[] := '{}';
  v_bericht jsonb; audit jsonb := '{}'; erw jsonb; tab text; kk record; wert text; fn text; fp_vor text[]; fp_nach text[]; n_soll_ok int := 0; n_fb_ok int := 0;
begin
  -- Voraussetzungen (RB-S, FT-S, NF-S, Karten-Funktionen, Tabellen)
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null
     or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null
     or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null then
    raise exception 'BB4: erst RB-S (20261204_rb_s_regelbezug.sql) und FT-S einspielen'; end if;
  if (select count(*) from pg_attribute where attrelid = 'schule.aufgabe'::regclass and attname in ('form', 'zaehlt', 'freigegeben', 'typ', 'expedition_id', 'teil') and not attisdropped) <> 6
     or position('x->>''form''' in pg_get_functiondef('schule.aufgaben_einfuegen(bigint, jsonb)'::regprocedure)) = 0 then
    raise exception 'BB4: erst FT-S einspielen (Spalten form/zaehlt, aufgaben_einfuegen)'; end if;
  if to_regclass('schule.misch_ausgabe') is null or to_regclass('schule.testsitzung') is null or to_regclass('schule.versuch') is null then
    raise exception 'BB4 ABBRUCH: Tabellen misch_ausgabe/testsitzung/versuch fehlen (Verweisprüfung nicht möglich)'; end if;
  foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
    if to_regprocedure('schule.' || fn || '(bigint, text)') is null then raise exception 'BB4 ABBRUCH: schule.%(bigint, text) fehlt (Pflichtprüfung der Lernkarten-Regeln)', fn; end if;
  end loop;
  if to_regprocedure('schule.nachtest_auswahl(bigint, bigint, text, integer)') is null or to_regprocedure('schule.nachtest_stand(bigint, bigint)') is null
     or to_regprocedure('schule.test_starten_intern(bigint, jsonb)') is null
     or md5((select prosrc from pg_proc where oid = to_regprocedure('schule.test_starten_intern(bigint, jsonb)'))) is distinct from 'fd87f0545441a31dd83d309d8dc73867'
     or md5((select prosrc from pg_proc where oid = to_regprocedure('schule.nachtest_auswahl(bigint, bigint, text, integer)'))) is distinct from 'fe77413f22a7575844100f0ff0b38d29'
     or md5((select prosrc from pg_proc where oid = to_regprocedure('schule.nachtest_stand(bigint, bigint)'))) is distinct from 'a0c9666e3ce1bb5bc8426a38c3192155' then
    raise exception 'BB4 ABBRUCH: erst VTEST-S einspielen (nachtest_auswahl, nachtest_stand und test_starten_intern müssen exakt die Fassung NACH NF-S und VTEST-S haben, mit Freigabefilter; der reine NF-S-Stand gilt nicht mehr)'; end if;
  if to_regclass('schule.aufgabe_vtest') is null then raise exception 'BB4 ABBRUCH: Tabelle schule.aufgabe_vtest fehlt (erst VTEST-S einspielen)'; end if;
  create temp table bb4_p on commit drop as
    select x.*, null::bigint alt_id, null::bigint neu_id, null::text zustand, null::text grund_zurueck from (values
    ('BB4-01', 'A4-V038', 27, 'uebung', 'umdrehen', 'auswahl', $bbj${"text": "Es gilt −6 < −3. Multipliziere beide Seiten mit (−2). Was stimmt dann?"}$bbj$::jsonb, $bbj$["12 > 6", "−12 < −6", "12 = 6", "12 < 6"]$bbj$::jsonb, $bbj${"index": 0}$bbj$::jsonb, null::int, $bbj${"l": "umdrehen", "t": "umdrehen", "p": "uebung", "s": 1, "g": "erkennen", "y": "auswahl", "f": {"text": "Es gilt −6 < −3. Multipliziere beide Seiten mit (−2). Welche Ungleichung kommt heraus?"}, "a": ["12 > 6", "−12 < −6", "12 > −3", "12 < 6"], "o": {"index": 0}, "h": "Rechne beide Seiten aus. Was passiert mit dem Zeichen, wenn du mit einer negativen Zahl malnimmst?", "w": "−6 · (−2) = 12 und −3 · (−2) = 6. Mal eine negative Zahl dreht das Zeichen um: aus < wird >. Es kommt 12 > 6 heraus.", "r": 90647, "form": null, "zaehlt": null}$bbj$::jsonb, 90647, $bbj${"text": "Es gilt −6 < −3. Multipliziere beide Seiten mit (−2). Welche Ungleichung kommt heraus?"}$bbj$::jsonb, $bbj$["12 > 6", "−12 < −6", "12 > −3", "12 < 6"]$bbj$::jsonb, null, $bbj$[{"nr": 1, "art": "index", "luecke": null, "wert": "1", "text": "das Minus übersehen: mal 2 statt mal (−2) gerechnet (−12 und −6) und darum das Zeichen nicht umgedreht", "fehlbild": null, "regel": null}, {"nr": 2, "art": "index", "luecke": null, "wert": "2", "text": "nur die linke Seite gerechnet (−6 · (−2) = 12), die −3 rechts nicht, und das Zeichen umgedreht", "fehlbild": null, "regel": null}, {"nr": 3, "art": "index", "luecke": null, "wert": "3", "text": "richtig gerechnet (−6 · (−2) = 12, −3 · (−2) = 6), aber das Zeichen < nicht umgedreht", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB4-02', 'A4-V039', 27, 'uebung', 'umdrehen', 'auswahl', $bbj${"text": "Es gilt 1 < 9. Multipliziere beide Seiten mit (−1). Was stimmt dann?"}$bbj$::jsonb, $bbj$["−1 > −9", "1 < 9", "−1 < −9", "−1 = −9"]$bbj$::jsonb, $bbj${"index": 0}$bbj$::jsonb, null::int, $bbj${"l": "umdrehen", "t": "umdrehen", "p": "uebung", "s": 1, "g": "erkennen", "y": "auswahl", "f": {"text": "Es gilt 1 < 9. Multipliziere beide Seiten mit (−1). Welche Ungleichung kommt heraus?"}, "a": ["−1 > −9", "1 > −9", "−1 < −9", "1 < 9"], "o": {"index": 0}, "h": "Rechne beide Seiten aus. Was passiert mit dem Zeichen, wenn du mit einer negativen Zahl malnimmst?", "w": "1 · (−1) = −1 und 9 · (−1) = −9. Mal eine negative Zahl dreht das Zeichen um: aus < wird >. Es kommt −1 > −9 heraus.", "r": 90648, "form": null, "zaehlt": null}$bbj$::jsonb, 90648, $bbj${"text": "Es gilt 1 < 9. Multipliziere beide Seiten mit (−1). Welche Ungleichung kommt heraus?"}$bbj$::jsonb, $bbj$["−1 > −9", "1 > −9", "−1 < −9", "1 < 9"]$bbj$::jsonb, null, $bbj$[{"nr": 1, "art": "index", "luecke": null, "wert": "1", "text": "nur die rechte Seite gerechnet (9 · (−1) = −9), die 1 links nicht, und das Zeichen umgedreht", "fehlbild": null, "regel": null}, {"nr": 2, "art": "index", "luecke": null, "wert": "2", "text": "richtig gerechnet (1 · (−1) = −1, 9 · (−1) = −9), aber das Zeichen < nicht umgedreht", "fehlbild": null, "regel": null}, {"nr": 3, "art": "index", "luecke": null, "wert": "3", "text": "das Minus übersehen: mal 1 statt mal (−1) gerechnet (1 und 9) und darum das Zeichen nicht umgedreht", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB4-03', 'A4-V040', 27, 'test', 'umdrehen', 'auswahl', $bbj${"text": "Es gilt 2 < 5. Multipliziere beide Seiten mit (−5). Was stimmt dann?"}$bbj$::jsonb, $bbj$["−10 > −25", "−10 = −25", "10 < 25", "−10 < −25"]$bbj$::jsonb, $bbj${"index": 0}$bbj$::jsonb, null::int, $bbj${"l": "umdrehen", "t": "umdrehen", "p": "test", "s": 2, "y": "auswahl", "f": {"text": "Es gilt −12 < 8. Teile beide Seiten durch (−4). Welche Ungleichung kommt heraus?"}, "a": ["3 > −2", "3 < −2", "−3 < 2", "3 < 8"], "o": {"index": 0}, "w": "−12 : (−4) = 3 und 8 : (−4) = −2. Teilen durch eine negative Zahl dreht das Zeichen um: aus < wird >. Es kommt 3 > −2 heraus.", "r": 90649, "form": null, "zaehlt": null}$bbj$::jsonb, 90649, $bbj${"text": "Es gilt −12 < 8. Teile beide Seiten durch (−4). Welche Ungleichung kommt heraus?"}$bbj$::jsonb, $bbj$["3 > −2", "3 < −2", "−3 < 2", "3 < 8"]$bbj$::jsonb, null, $bbj$[{"nr": 1, "art": "index", "luecke": null, "wert": "1", "text": "richtig gerechnet (−12 : (−4) = 3, 8 : (−4) = −2), aber das Zeichen < nicht umgedreht", "fehlbild": null, "regel": null}, {"nr": 2, "art": "index", "luecke": null, "wert": "2", "text": "das Minus übersehen: durch 4 statt durch (−4) gerechnet (−3 und 2) und darum das Zeichen nicht umgedreht", "fehlbild": null, "regel": null}, {"nr": 3, "art": "index", "luecke": null, "wert": "3", "text": "nur die linke Seite gerechnet (−12 : (−4) = 3), die 8 rechts nicht, Zeichen nicht umgedreht", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB4-04', 'A4-V041', 27, 'korrektur', 'umdrehen', 'auswahl', $bbj${"text": "Es gilt 2 < 3. Multipliziere beide Seiten mit (−2). Was stimmt dann?"}$bbj$::jsonb, $bbj$["−4 < −6", "−4 > −6", "−4 = −6", "4 < 6"]$bbj$::jsonb, $bbj${"index": 1}$bbj$::jsonb, null::int, $bbj${"l": "umdrehen", "t": "umdrehen", "p": "korrektur", "s": 2, "y": "auswahl", "f": {"text": "Es gilt 2 < 3. Multipliziere beide Seiten mit (−2). Welche Ungleichung kommt heraus?"}, "a": ["−4 < −6", "−4 > −6", "2 > −6", "4 < 6"], "o": {"index": 1}, "w": "2 · (−2) = −4 und 3 · (−2) = −6. Mal eine negative Zahl dreht das Zeichen um: aus < wird >. Es kommt −4 > −6 heraus.", "r": 90650, "form": null, "zaehlt": null}$bbj$::jsonb, 90650, $bbj${"text": "Es gilt 2 < 3. Multipliziere beide Seiten mit (−2). Welche Ungleichung kommt heraus?"}$bbj$::jsonb, $bbj$["−4 < −6", "−4 > −6", "2 > −6", "4 < 6"]$bbj$::jsonb, null, $bbj$[{"nr": 1, "art": "index", "luecke": null, "wert": "0", "text": "richtig gerechnet (2 · (−2) = −4, 3 · (−2) = −6), aber das Zeichen < nicht umgedreht", "fehlbild": null, "regel": null}, {"nr": 2, "art": "index", "luecke": null, "wert": "2", "text": "nur die rechte Seite gerechnet (3 · (−2) = −6), die 2 links nicht, und das Zeichen umgedreht", "fehlbild": null, "regel": null}, {"nr": 3, "art": "index", "luecke": null, "wert": "3", "text": "das Minus übersehen: mal 2 statt mal (−2) gerechnet (4 und 6) und darum das Zeichen nicht umgedreht", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB4-05', 'A4-V042', 27, 'korrektur', 'umdrehen', 'auswahl', $bbj${"text": "Es gilt −8 < 0. Teile beide Seiten durch (−4). Was stimmt dann?"}$bbj$::jsonb, $bbj$["2 > 0", "2 < 0", "−2 < 0", "2 = 0"]$bbj$::jsonb, $bbj${"index": 0}$bbj$::jsonb, null::int, $bbj${"l": "umdrehen", "t": "umdrehen", "p": "korrektur", "s": 2, "y": "auswahl", "f": {"text": "Es gilt −8 < 0. Teile beide Seiten durch (−4). Welche Ungleichung kommt heraus?"}, "a": ["2 > 0", "−2 < 0", "2 < 0", "−8 < 0"], "o": {"index": 0}, "w": "−8 : (−4) = 2 und 0 : (−4) = 0. Teilen durch eine negative Zahl dreht das Zeichen um: aus < wird >. Es kommt 2 > 0 heraus.", "r": 90651, "form": null, "zaehlt": null}$bbj$::jsonb, 90651, $bbj${"text": "Es gilt −8 < 0. Teile beide Seiten durch (−4). Welche Ungleichung kommt heraus?"}$bbj$::jsonb, $bbj$["2 > 0", "−2 < 0", "2 < 0", "−8 < 0"]$bbj$::jsonb, null, $bbj$[{"nr": 1, "art": "index", "luecke": null, "wert": "1", "text": "das Minus übersehen: durch 4 statt durch (−4) gerechnet (−2 und 0) und darum das Zeichen nicht umgedreht", "fehlbild": null, "regel": null}, {"nr": 2, "art": "index", "luecke": null, "wert": "2", "text": "richtig gerechnet (−8 : (−4) = 2, 0 : (−4) = 0), aber das Zeichen < nicht umgedreht", "fehlbild": null, "regel": null}, {"nr": 3, "art": "index", "luecke": null, "wert": "3", "text": "nur die rechte Seite gerechnet (0 : (−4) = 0), die −8 links nicht, Zeichen nicht umgedreht", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB4-06', 'A4-V043', 27, 'sicherung', 'umdrehen', 'auswahl', $bbj${"text": "Es gilt 3 < 9. Multipliziere beide Seiten mit (−5). Was stimmt dann?"}$bbj$::jsonb, $bbj$["−15 = −45", "15 < 45", "−15 > −45", "−15 < −45"]$bbj$::jsonb, $bbj${"index": 2}$bbj$::jsonb, null::int, $bbj${"l": "umdrehen", "t": "umdrehen", "p": "sicherung", "s": 2, "y": "auswahl", "f": {"text": "Es gilt 3 < 9. Multipliziere beide Seiten mit (−5). Welche Ungleichung kommt heraus?"}, "a": ["3 > −45", "15 < 45", "−15 > −45", "−15 < −45"], "o": {"index": 2}, "w": "3 · (−5) = −15 und 9 · (−5) = −45. Mal eine negative Zahl dreht das Zeichen um: aus < wird >. Es kommt −15 > −45 heraus.", "r": 90652, "form": null, "zaehlt": null}$bbj$::jsonb, 90652, $bbj${"text": "Es gilt 3 < 9. Multipliziere beide Seiten mit (−5). Welche Ungleichung kommt heraus?"}$bbj$::jsonb, $bbj$["3 > −45", "15 < 45", "−15 > −45", "−15 < −45"]$bbj$::jsonb, null, $bbj$[{"nr": 1, "art": "index", "luecke": null, "wert": "0", "text": "nur die rechte Seite gerechnet (9 · (−5) = −45), die 3 links nicht, und das Zeichen umgedreht", "fehlbild": null, "regel": null}, {"nr": 2, "art": "index", "luecke": null, "wert": "1", "text": "das Minus übersehen: mal 5 statt mal (−5) gerechnet (15 und 45) und darum das Zeichen nicht umgedreht", "fehlbild": null, "regel": null}, {"nr": 3, "art": "index", "luecke": null, "wert": "3", "text": "richtig gerechnet (3 · (−5) = −15, 9 · (−5) = −45), aber das Zeichen < nicht umgedreht", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB4-07', 'A4-V044', 27, 'sicherung', 'umdrehen', 'auswahl', $bbj${"text": "Es gilt −12 < 3. Teile beide Seiten durch (−3). Was stimmt dann?"}$bbj$::jsonb, $bbj$["−4 < 1", "4 > −1", "4 < −1", "4 = −1"]$bbj$::jsonb, $bbj${"index": 1}$bbj$::jsonb, null::int, $bbj${"l": "umdrehen", "t": "umdrehen", "p": "sicherung", "s": 2, "y": "auswahl", "f": {"text": "Es gilt −12 < 3. Teile beide Seiten durch (−3). Welche Ungleichung kommt heraus?"}, "a": ["−4 < 1", "4 > −1", "4 > 3", "4 < −1"], "o": {"index": 1}, "w": "−12 : (−3) = 4 und 3 : (−3) = −1. Teilen durch eine negative Zahl dreht das Zeichen um: aus < wird >. Es kommt 4 > −1 heraus.", "r": 90653, "form": null, "zaehlt": null}$bbj$::jsonb, 90653, $bbj${"text": "Es gilt −12 < 3. Teile beide Seiten durch (−3). Welche Ungleichung kommt heraus?"}$bbj$::jsonb, $bbj$["−4 < 1", "4 > −1", "4 > 3", "4 < −1"]$bbj$::jsonb, null, $bbj$[{"nr": 1, "art": "index", "luecke": null, "wert": "0", "text": "das Minus übersehen: durch 3 statt durch (−3) gerechnet (−4 und 1) und darum das Zeichen nicht umgedreht", "fehlbild": null, "regel": null}, {"nr": 2, "art": "index", "luecke": null, "wert": "2", "text": "nur die linke Seite gerechnet (−12 : (−3) = 4), die 3 rechts nicht, und das Zeichen umgedreht", "fehlbild": null, "regel": null}, {"nr": 3, "art": "index", "luecke": null, "wert": "3", "text": "richtig gerechnet (−12 : (−3) = 4, 3 : (−3) = −1), aber das Zeichen < nicht umgedreht", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB4-08', 'A4-V045', 27, 'uebung', 'umdrehen', 'auswahl', $bbj${"text": "Es gilt −9 < 12. Teile beide Seiten durch (−3). Was stimmt dann?"}$bbj$::jsonb, $bbj$["3 < −4", "3 = −4", "−3 < 4", "3 > −4"]$bbj$::jsonb, $bbj${"index": 3}$bbj$::jsonb, null::int, $bbj${"l": "umdrehen", "t": "umdrehen", "p": "uebung", "s": 1, "g": "erkennen", "y": "auswahl", "f": {"text": "Es gilt −9 < 12. Teile beide Seiten durch (−3). Welche Ungleichung kommt heraus?"}, "a": ["3 < −4", "3 < 12", "−3 < 4", "3 > −4"], "o": {"index": 3}, "h": "Rechne beide Seiten aus. Was passiert mit dem Zeichen, wenn du durch eine negative Zahl teilst?", "w": "−9 : (−3) = 3 und 12 : (−3) = −4. Teilen durch eine negative Zahl dreht das Zeichen um: aus < wird >. Es kommt 3 > −4 heraus.", "r": 90654, "form": null, "zaehlt": null}$bbj$::jsonb, 90654, $bbj${"text": "Es gilt −9 < 12. Teile beide Seiten durch (−3). Welche Ungleichung kommt heraus?"}$bbj$::jsonb, $bbj$["3 < −4", "3 < 12", "−3 < 4", "3 > −4"]$bbj$::jsonb, null, $bbj$[{"nr": 1, "art": "index", "luecke": null, "wert": "0", "text": "richtig gerechnet (−9 : (−3) = 3, 12 : (−3) = −4), aber das Zeichen < nicht umgedreht", "fehlbild": null, "regel": null}, {"nr": 2, "art": "index", "luecke": null, "wert": "1", "text": "nur die linke Seite gerechnet (−9 : (−3) = 3), die 12 rechts nicht, Zeichen nicht umgedreht", "fehlbild": null, "regel": null}, {"nr": 3, "art": "index", "luecke": null, "wert": "2", "text": "das Minus übersehen: durch 3 statt durch (−3) gerechnet (−3 und 4) und darum das Zeichen nicht umgedreht", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB4-09', 'F1-V021', 16, 'uebung', 'mengen', 'auswahl', $bbj${"text": "Ein Taxi kostet 4 € Grundpreis und 2 € pro km. Jemand sagt über die Wertemenge von Strecke → Preis: „Der Preis kann jeden Betrag ab 0 € annehmen.“ Was stimmt?"}$bbj$::jsonb, $bbj$["Falsch: Der Preis liegt immer zwischen 0 € und 4 €.", "Falsch: Der Preis ist mindestens 2 €.", "Falsch: Der Preis ist mindestens 4 €, weil der Grundpreis immer anfällt.", "Richtig."]$bbj$::jsonb, $bbj${"index": 2}$bbj$::jsonb, null::int, $bbj${"l": "mengen", "t": "mengen", "p": "uebung", "s": 3, "g": "fehler", "y": "auswahl", "f": {"text": "Ein Taxi kostet 4 € Grundpreis und 2 € pro km. Den Grundpreis zahlt man bei jeder Fahrt, auch bei einer sehr kurzen. Jemand sagt über die Wertemenge von Strecke → Preis: „Der Preis kann jeden Betrag ab 0 € annehmen.“ Was stimmt?"}, "a": ["Falsch: Er liegt immer zwischen 0 € und 4 €.", "Falsch: Er beträgt immer genau 6 €.", "Falsch: Er beträgt immer mindestens 4 €.", "Richtig: Auch 1 € oder 2 € sind möglich."], "o": {"index": 2}, "h": "Was kostet die kürzeste mögliche Fahrt?", "w": "Gegeben: Preis = 4 + 2x bei x km, der Grundpreis fällt bei jeder Fahrt an. Gesucht: richtige Wertemenge. Ansatz: Kleinsten Preis bestimmen. Rechnung: Bei einer sehr kurzen Fahrt kostet es fast genau 4 €; mit jedem km wird es teurer. Antwort: Der Preis ist mindestens 4 €; die Aussage ist falsch.", "r": 90744, "form": null, "zaehlt": null}$bbj$::jsonb, 90744, $bbj${"text": "Ein Taxi kostet 4 € Grundpreis und 2 € pro km. Den Grundpreis zahlt man bei jeder Fahrt, auch bei einer sehr kurzen. Jemand sagt über die Wertemenge von Strecke → Preis: „Der Preis kann jeden Betrag ab 0 € annehmen.“ Was stimmt?"}$bbj$::jsonb, $bbj$["Falsch: Er liegt immer zwischen 0 € und 4 €.", "Falsch: Er beträgt immer genau 6 €.", "Falsch: Er beträgt immer mindestens 4 €.", "Richtig: Auch 1 € oder 2 € sind möglich."]$bbj$::jsonb, null, $bbj$[{"nr": 1, "art": "index", "luecke": null, "wert": "0", "text": "den Grundpreis 4 € als höchsten statt als kleinsten Preis genommen", "fehlbild": null, "regel": null}, {"nr": 2, "art": "index", "luecke": null, "wert": "1", "text": "Grundpreis und Kilometerpreis zu einem festen Preis 4 € + 2 € = 6 € zusammengezählt, als ob jede Fahrt genau 1 km lang wäre", "fehlbild": null, "regel": null}, {"nr": 3, "art": "index", "luecke": null, "wert": "3", "text": "übersehen, dass der Grundpreis immer anfällt; weniger als 4 € kommt nie heraus", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB4-10', 'A4-V046', 27, 'uebung', 'sachaufgabe', 'zahl', $bbj${"text": "Ein Aufzug trägt höchstens 400 kg. Eine Person (73 kg) will 10 gleich schwere Kisten mitnehmen. Wie schwer darf eine Kiste höchstens sein? Runde auf eine Nachkommastelle (abrunden)."}$bbj$::jsonb, null::jsonb, $bbj${"wert": 32.7, "einheit": "kg", "toleranz": 0.1}$bbj$::jsonb, null::int, $bbj${"l": "sachaufgabe", "t": "sachaufgabe", "p": "uebung", "s": 2, "g": "umkehr", "y": "zahl", "f": {"text": "Ein Aufzug trägt höchstens 400 kg. Eine Person (73 kg) will 10 gleich schwere Kisten mitnehmen. Wie schwer darf eine Kiste höchstens sein? Gib das Gewicht auf eine Nachkommastelle genau an."}, "o": {"wert": 32.7, "einheit": "kg"}, "h": "Gesucht ist diesmal das Gewicht einer Kiste, nicht die Anzahl.", "w": "Eine Kiste wiegt k kg. Gegeben: 73 + 10k ≤ 400. Gesucht: größtes k. Rechnung: 10k ≤ 327, also k ≤ 32,7. Antwort: Eine Kiste darf höchstens 32,7 kg wiegen.", "r": 90655, "form": null, "zaehlt": null}$bbj$::jsonb, 90655, $bbj${"text": "Ein Aufzug trägt höchstens 400 kg. Eine Person (73 kg) will 10 gleich schwere Kisten mitnehmen. Wie schwer darf eine Kiste höchstens sein? Gib das Gewicht auf eine Nachkommastelle genau an."}$bbj$::jsonb, null::jsonb, null, $bbj$[{"nr": 1, "art": "zahl", "luecke": null, "wert": "32", "text": "auf ganze kg abgerundet, obwohl ein Gewicht keine Stückzahl ist; 32,7 kg sind erlaubt", "fehlbild": null, "regel": null}, {"nr": 2, "art": "zahl", "luecke": null, "wert": "40", "text": "die Person vergessen: 400 : 10", "fehlbild": null, "regel": null}, {"nr": 3, "art": "zahl", "luecke": null, "wert": "47.3", "text": "das Gewicht der Person dazugezählt statt abgezogen: (400 + 73) : 10", "fehlbild": null, "regel": null}]$bbj$::jsonb),
    ('BB4-13', 'A4-V047', 40, 'uebung', 'schreiben', 'auswahl', $bbj${"text": "Jemand schreibt −9 ≤ x ≤ 6 als ]−9; 6[. Was stimmt?"}$bbj$::jsonb, $bbj$["Falsch: richtig ist [−9; 6[.", "Falsch: richtig ist ]−9; 6].", "Falsch: die Klammer an einer Grenze zeigt in die falsche Richtung, richtig ist [−9; 6].", "Richtig."]$bbj$::jsonb, $bbj${"index": 2}$bbj$::jsonb, null::int, $bbj${"l": "schreiben", "t": "schreiben", "p": "uebung", "s": 3, "g": "fehler", "y": "auswahl", "f": {"text": "Jemand schreibt −9 ≤ x ≤ 6 als ]−9; 6[. Was stimmt?"}, "a": ["Falsch: richtig ist [−9; 6[.", "Falsch: richtig ist ]−9; 6].", "Falsch: richtig ist [−9; 6].", "Richtig: es bleibt ]−9; 6[."], "o": {"index": 2}, "h": "Übersetze selbst und vergleiche Klammer für Klammer.", "w": "−9 ≤ x ≤ 6: Beide Grenzen gehören dazu, also zeigen beide Klammern nach innen: [−9; 6]. Bei ]−9; 6[ zeigen beide nach außen.", "r": 90502, "form": null, "zaehlt": null}$bbj$::jsonb, 90502, $bbj${"text": "Jemand schreibt −9 ≤ x ≤ 6 als ]−9; 6[. Was stimmt?"}$bbj$::jsonb, $bbj$["Falsch: richtig ist [−9; 6[.", "Falsch: richtig ist ]−9; 6].", "Falsch: richtig ist [−9; 6].", "Richtig: es bleibt ]−9; 6[."]$bbj$::jsonb, null, $bbj$[{"nr": 1, "art": "index", "luecke": null, "wert": "0", "text": "nur die Klammer bei −9 berichtigt; die Klammer bei 6 zeigt weiter nach außen, obwohl 6 dazugehört", "fehlbild": null, "regel": null}, {"nr": 2, "art": "index", "luecke": null, "wert": "1", "text": "nur die Klammer bei 6 berichtigt; die Klammer bei −9 zeigt weiter nach außen, obwohl −9 dazugehört", "fehlbild": null, "regel": null}, {"nr": 3, "art": "index", "luecke": null, "wert": "3", "text": "≤ wie < gelesen: die Grenzen −9 und 6 ausgeschlossen", "fehlbild": null, "regel": null}]$bbj$::jsonb)
  ) x(bb, k, e, pool, l, y, af, aa, ao, ar, nrow, nr, nf, na, regel, fb);
  create temp table bb4_z on commit drop as select x.* from (values
    ('BB4-01', $bbj${"id": 16424, "einheit_id": 27, "stufe": 1, "pool": "uebung", "antworttyp": "auswahl", "teilfaehigkeit": "umdrehen"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": "Rechne beide Zahlen aus und vergleiche sie auf dem Zahlenstrahl.", "loesungsweg": "−6 → 12 und −3 → 6. 12 liegt rechts von 6 auf dem Zahlenstrahl, also 12 > 6. Das Zeichen hat sich umgedreht."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB4-02', $bbj${"id": 16442, "einheit_id": 27, "stufe": 1, "pool": "uebung", "antworttyp": "auswahl", "teilfaehigkeit": "umdrehen"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": "Rechne beide Zahlen aus und vergleiche sie auf dem Zahlenstrahl.", "loesungsweg": "1 → −1 und 9 → −9. −1 liegt rechts von −9 auf dem Zahlenstrahl, also −1 > −9. Das Zeichen hat sich umgedreht."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB4-03', $bbj${"id": 16393, "einheit_id": 27, "stufe": 2, "pool": "test", "antworttyp": "auswahl", "teilfaehigkeit": "umdrehen"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": null, "loesungsweg": "2 → −10 und 5 → −25. −10 liegt rechts von −25 auf dem Zahlenstrahl, also −10 > −25. Das Zeichen hat sich umgedreht."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB4-04', $bbj${"id": 16388, "einheit_id": 27, "stufe": 2, "pool": "korrektur", "antworttyp": "auswahl", "teilfaehigkeit": "umdrehen"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": null, "loesungsweg": "2 → −4 und 3 → −6. −4 liegt rechts von −6 auf dem Zahlenstrahl, also −4 > −6. Das Zeichen hat sich umgedreht."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB4-05', $bbj${"id": 16407, "einheit_id": 27, "stufe": 2, "pool": "korrektur", "antworttyp": "auswahl", "teilfaehigkeit": "umdrehen"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": null, "loesungsweg": "−8 → 2 und 0 → 0. 2 liegt rechts von 0 auf dem Zahlenstrahl, also 2 > 0. Das Zeichen hat sich umgedreht."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB4-06', $bbj${"id": 16403, "einheit_id": 27, "stufe": 2, "pool": "sicherung", "antworttyp": "auswahl", "teilfaehigkeit": "umdrehen"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": null, "loesungsweg": "3 → −15 und 9 → −45. −15 liegt rechts von −45 auf dem Zahlenstrahl, also −15 > −45. Das Zeichen hat sich umgedreht."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB4-07', $bbj${"id": 16491, "einheit_id": 27, "stufe": 2, "pool": "sicherung", "antworttyp": "auswahl", "teilfaehigkeit": "umdrehen"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": null, "loesungsweg": "−12 → 4 und 3 → −1. 4 liegt rechts von −1 auf dem Zahlenstrahl, also 4 > −1. Das Zeichen hat sich umgedreht."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB4-08', $bbj${"id": 16437, "einheit_id": 27, "stufe": 1, "pool": "uebung", "antworttyp": "auswahl", "teilfaehigkeit": "umdrehen"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": "Rechne beide Zahlen aus und vergleiche sie auf dem Zahlenstrahl.", "loesungsweg": "−9 → 3 und 12 → −4. 3 liegt rechts von −4 auf dem Zahlenstrahl, also 3 > −4. Das Zeichen hat sich umgedreht."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB4-09', $bbj${"id": 37182, "einheit_id": 16, "stufe": 3, "pool": "uebung", "antworttyp": "auswahl", "teilfaehigkeit": "mengen"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": "Was kostet die kürzeste mögliche Fahrt?", "loesungsweg": "Gegeben: Preis = 4 + 2x, x ≥ 0. Gesucht: richtige Wertemenge. Ansatz: Kleinsten Preis bestimmen. Rechnung: Bei x = 0: 4 €; mit jedem km wird es teurer. Antwort: Die Wertemenge enthält nur Beträge ab 4 €; die Aussage ist falsch."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB4-10', $bbj${"id": 33829, "einheit_id": 27, "stufe": 2, "pool": "uebung", "antworttyp": "zahl", "teilfaehigkeit": "sachaufgabe"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": "Gesucht ist diesmal das Gewicht einer Kiste, nicht die Anzahl.", "loesungsweg": "73 + 10k ≤ 400 ⇒ 10k ≤ 327 ⇒ k ≤ 32,7 kg."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb),
    ('BB4-13', $bbj${"id": 17366, "einheit_id": 40, "stufe": 3, "pool": "uebung", "antworttyp": "auswahl", "teilfaehigkeit": "schreiben"}$bbj$::jsonb, 'Themen-Aufgabe', $bbj${"tipp": "Übersetze selbst und vergleiche Klammer für Klammer.", "loesungsweg": "−9 ≤ x ≤ 6 → [−9; 6]. Gezeigt war ]−9; 6[."}$bbj$::jsonb, $bbj$[]$bbj$::jsonb)
  ) x(bb, live, vorgaenger, soll_alt, fb_alt);
  if (select count(*) from bb4_z) <> (select count(*) from bb4_p) or exists (select 1 from bb4_p p where not exists (select 1 from bb4_z w where w.bb = p.bb)) then
    raise exception 'BB4 ABBRUCH: Zusatzdaten (Kennnummer/erwarteter Stand) passen nicht zu den Paaren'; end if;
  -- 1. Erkennen und Zustand je Paar
  for z in select * from bb4_p order by bb collate "C" loop
    select w.* into zw from bb4_z w where w.bb = z.bb;
    -- Kennnummer-Probe: Zeile mit der live gelesenen Kennnummer, erwarteter Stand, alter Platz eindeutig
    if zw.live ? 'id' then
    select * into ka from schule.aufgabe where id = (zw.live->>'id')::bigint;
    if ka.id is null then fehler := fehler || format('%s: Kennnummer %s (%s) nicht vorhanden', z.bb, zw.live->>'id', zw.vorgaenger); continue; end if;
    d := concat_ws(', ', case when ka.einheit_id is distinct from z.e then 'Einheit' end, case when ka.pool is distinct from z.pool then 'Vorrat' end,
      case when ka.variante_gruppe is distinct from z.l then 'Lernkarte' end, case when ka.antworttyp is distinct from z.y then 'Antworttyp' end,
      case when ka.frage is distinct from z.af then 'Frage' end, case when ka.antworten is distinct from z.aa then 'Antworten' end,
      case when ka.loesung is distinct from z.ao then 'Lösung' end, case when ka.tipp is distinct from zw.soll_alt->>'tipp' then 'Tipp' end,
      case when ka.loesungsweg is distinct from zw.soll_alt->>'loesungsweg' then 'Lösungsweg' end,
      case when z.ar is not null and ka.reihenfolge is distinct from z.ar then 'Platz' end,
      case when (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = ka.id) <> jsonb_array_length(zw.fb_alt)
             or exists (select 1 from jsonb_array_elements(zw.fb_alt) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = ka.id
               and x.nr = (y->>'nr')::smallint and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel)
               is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel'))) then 'alte Fehlbilder' end);
    if d <> '' then fehler := fehler || format('%s: Kennnummer %s (%s) hat nicht den erwarteten Stand, abweichend: %s', z.bb, ka.id, zw.vorgaenger, d); continue; end if;
    end if;
    select count(*), min(x.id) into n_alt, cnt from schule.aufgabe x
     where x.einheit_id = z.e and x.pool is not distinct from z.pool and x.variante_gruppe is not distinct from z.l and x.antworttyp is not distinct from z.y
       and x.frage is not distinct from z.af and x.antworten is not distinct from z.aa and x.loesung is not distinct from z.ao and (z.ar is null or x.reihenfolge is not distinct from z.ar);
    update bb4_p set alt_id = cnt where bb = z.bb;
    select count(*), min(x.id) into n_neu, cnt from schule.aufgabe x where x.einheit_id = z.e and x.frage is not distinct from z.nf and x.antworten is not distinct from z.na;
    update bb4_p set neu_id = cnt where bb = z.bb;
    if n_alt > 1 or n_neu > 1 then fehler := fehler || format('%s: %s alte / %s neue Aufgaben gefunden (erwartet höchstens je eine)', z.bb, n_alt, n_neu); continue; end if;
    select * into alt from schule.aufgabe where id = (select alt_id from bb4_p where bb = z.bb);
    select * into neu from schule.aufgabe where id = (select neu_id from bb4_p where bb = z.bb);
    if n_alt = 1 then
      d := concat_ws(', ', case when alt.tipp is distinct from zw.soll_alt->>'tipp' then 'Tipp' end,
        case when alt.loesungsweg is distinct from zw.soll_alt->>'loesungsweg' then 'Lösungsweg' end,
        case when (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = alt.id) <> jsonb_array_length(zw.fb_alt)
               or exists (select 1 from jsonb_array_elements(zw.fb_alt) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = alt.id
                 and x.nr = (y->>'nr')::smallint and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel)
                 is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel'))) then 'alte Fehlbilder' end,
        case when exists (select 1 from schule.aufgabe x where x.einheit_id = alt.einheit_id and x.reihenfolge = alt.reihenfolge and x.id <> alt.id) then 'alter Platz doppelt belegt' end);
      if d <> '' then fehler := fehler || format('%s: alte Aufgabe %s (%s) über den Inhalt erkannt, aber abweichend: %s', z.bb, alt.id, zw.vorgaenger, d); continue; end if;
      if exists (select 1 from schule.aufgabe_vtest k where (k.aufgabe_id = alt.id or k.ersetzt_test = alt.id)
                   and not (z.bb = 'BB4-03' and k.kennung = 'VT1B-170' and k.aufgabe_id = 52098 and k.ersetzt_test = alt.id)) then   -- einzige erlaubte Ausnahme
        fehler := fehler || format('%s: alte Aufgabe %s (%s) steht in schule.aufgabe_vtest (als neue Verstehens-Aufgabe oder als ersetzte Test-Aufgabe) – nicht sperren, erst klären', z.bb, alt.id, zw.vorgaenger); continue; end if;
      if exists (select 1 from jsonb_each_text(zw.live) g where (to_jsonb(alt)->>g.key) is distinct from g.value) then
        fehler := fehler || format('%s: alte Aufgabe %s über den Inhalt erkannt, weicht aber von der Gegenprobe ab (erwartet %s, gefunden %s)', z.bb, alt.id,
          zw.live::text, (select jsonb_object_agg(g.key, to_jsonb(alt)->g.key)::text from jsonb_each(zw.live) g)); continue; end if;
    end if;
    -- gemeinsame Voraussetzung für „neu“ UND „fertig“: die Einheit ist freigegeben (ein Paar ohne Fund wird unten ohnehin gemeldet)
    if (n_alt + n_neu) > 0 and (select status from schule.einheit where id = z.e) is distinct from 'freigegeben' then
      fehler := fehler || format('%s: Einheit %s ist nicht freigegeben', z.bb, z.e); continue; end if;
    if n_alt = 1 and n_neu = 0 then
      if not alt.freigegeben then fehler := fehler || format('%s: alte Aufgabe %s ist schon gesperrt, die neue fehlt', z.bb, alt.id); continue; end if;
      if exists (select 1 from schule.aufgabe x where x.einheit_id = z.e and x.reihenfolge = z.nr) then fehler := fehler || format('%s: Platz %s in Einheit %s schon belegt', z.bb, z.nr, z.e); continue; end if;
      update bb4_p set zustand = 'neu' where bb = z.bb;
    elsif n_alt = 1 and n_neu = 1 then
      if alt.freigegeben then fehler := fehler || format('%s: alte (%s) und neue (%s) Aufgabe sind beide gültig – Zwischenstand, nicht von diesem Paket', z.bb, alt.id, neu.id); continue; end if;
      -- fertig: neue Aufgabe VOLLSTÄNDIG gleich dem Soll (alle Felder), Regel und Fehlbilder gleich dem Soll
      if (neu.einheit_id, neu.freigegeben, neu.pool, neu.variante_gruppe, neu.antworttyp, neu.loesung, neu.reihenfolge, neu.frage, neu.antworten, neu.stufe, neu.typ, neu.form, neu.zaehlt,
          neu.teilfaehigkeit, neu.tipp, neu.loesungsweg, neu.expedition_id, neu.teil)
         is distinct from (z.e, true, z.pool, z.l, z.y, z.nrow->'o', z.nr, z.nf, z.na, (z.nrow->>'s')::smallint, z.nrow->>'g', z.nrow->>'form', z.nrow->>'zaehlt',
          z.nrow->>'t', z.nrow->>'h', z.nrow->>'w', null::bigint, null::text)
         or (neu.thema_id, neu.art, neu.punkte_max, neu.expedition_id, neu.teil) is distinct from (alt.thema_id, alt.art, alt.punkte_max, alt.expedition_id, alt.teil) then
        fehler := fehler || format('%s: neue Aufgabe %s steht schon da, weicht aber vom Soll ab (Einheit, Vorrat, Lernkarte, Antworttyp, Frage, Antworten, Lösung, Platz, Stufe, Typ, Form, zählt, Teilfähigkeit, Tipp, Lösungsweg, Expedition, Teil)', z.bb, neu.id); continue; end if;
      if (select r.regel from schule.aufgabe_regel r where r.aufgabe_id = neu.id) is distinct from z.regel
         or (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = neu.id) <> jsonb_array_length(z.fb)
         or exists (select 1 from jsonb_array_elements(z.fb) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = neu.id and x.nr = (y->>'nr')::smallint
              and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel) is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel'))) then
        fehler := fehler || format('%s: neue Aufgabe %s hat andere Regel/Fehlbilder als das Soll', z.bb, neu.id); continue; end if;
      update bb4_p set zustand = 'fertig' where bb = z.bb;
    elsif n_alt = 0 and n_neu = 1 then
      fehler := fehler || format('%s: neue Aufgabe %s steht da, die alte wird nicht erkannt (verändert?)', z.bb, neu.id);
    else
      fehler := fehler || format('%s: weder alte noch neue Aufgabe gefunden (Einheit %s, Vorrat %s, Lernkarte %s)', z.bb, z.e, z.pool, z.l);
    end if;
  end loop;
  -- 1c. VTEST-Verweis (nur BB4-03): VT1B-170 (aufgabe_id 52098) muss genau einmal da sein; ersetzt_test = alte Aufgabe (Zustand neu) bzw. = neue Aufgabe (fertig)
  select to_jsonb(k) into vt_vor from schule.aufgabe_vtest k where k.kennung = 'VT1B-170';
  select * into zv from bb4_p where bb = 'BB4-03';
  if vt_vor is null or (vt_vor->>'aufgabe_id')::bigint is distinct from 52098
     or (select count(*) from schule.aufgabe_vtest k where k.kennung = 'VT1B-170' or k.aufgabe_id = 52098) <> 1 then
    fehler := fehler || format('BB4-03: Zeile VT1B-170 (aufgabe_id 52098) in schule.aufgabe_vtest nicht genau einmal wie erwartet (gefunden %s)', coalesce(vt_vor::text, 'keine'));
  elsif zv.zustand = 'neu' and (vt_vor->>'ersetzt_test')::bigint is distinct from zv.alt_id then
    fehler := fehler || format('BB4-03: VT1B-170.ersetzt_test ist %s, erwartet die alte Aufgabe %s', vt_vor->>'ersetzt_test', zv.alt_id);
  elsif zv.zustand = 'fertig' and (vt_vor->>'ersetzt_test')::bigint is distinct from zv.neu_id then
    fehler := fehler || format('BB4-03: schon berichtigt, aber VT1B-170.ersetzt_test ist %s statt der neuen Aufgabe %s', vt_vor->>'ersetzt_test', zv.neu_id);
  elsif zv.zustand = 'fertig' and exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = zv.neu_id or k.aufgabe_id = zv.alt_id or k.ersetzt_test = zv.alt_id) then
    fehler := fehler || format('BB4-03: neue (%s) oder alte (%s) Aufgabe steht zusätzlich in schule.aufgabe_vtest', zv.neu_id, zv.alt_id);
  end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 1b. Einheitszeilen der zu ändernden Paare sperren (FOR NO KEY UPDATE: Fremdschlüssel-Einfügungen der Kinder werden nicht blockiert); erst DANACH die Verweisprüfung
  perform 1 from schule.einheit where id in (select e from bb4_p where zustand = 'neu') order by id for no key update;
  -- 2. Verweisprüfung 1 -> Paar zurückstellen
  for z in select * from bb4_p where zustand = 'neu' order by bb collate "C" loop
    gef := '{}';
    if exists (select 1 from schule.misch_ausgabe m where m.aufgabe_id = z.alt_id and m.eingeloest_am is null and m.verfallen_am is null and m.ausgegeben_am > now() - interval '24 hours') then gef := gef || 'offene Mischkarte'::text; end if;
    if exists (select 1 from schule.testsitzung s where z.alt_id = any(s.aufgaben) and s.status <> 'abgeschlossen' and s.abgeschlossen_am is null) then gef := gef || 'laufende Testsitzung'::text; end if;
    if exists (select 1 from schule.versuch v where v.aufgabe_id = z.alt_id and v.anlauf = 1 and not v.richtig and v.testsitzung_id is null and v.am > now() - interval '2 hours'
         and not exists (select 1 from schule.versuch w where w.lernender_id = v.lernender_id and w.aufgabe_id = v.aufgabe_id and w.am > v.am)) then gef := gef || 'falscher 1. Anlauf ohne zweiten Versuch'::text; end if;
    if array_length(gef, 1) > 0 then
      update bb4_p set zustand = 'zurueckgestellt', grund_zurueck = array_to_string(gef, ', ') where bb = z.bb;
      zurueck := zurueck || (z.bb || ' (Aufgabe ' || z.alt_id || '): ' || array_to_string(gef, ', '));
    end if;
  end loop;
  -- ALLE ODER KEINS (Urteil 1264): ein offener Verweis auf eine alte Aufgabe bricht den ganzen Lauf ab, kein Teillauf
  if array_length(zurueck, 1) > 0 then raise exception 'BB4 ABBRUCH, alles zurückgerollt: offener Verweis – es werden alle % Paare oder keins berichtigt. Lernpause abwarten und nochmals ausführen. Betroffen: %', (select count(*) from bb4_p), array_to_string(zurueck, ' | '); end if;
  select count(*) into n_neu_ges from bb4_p where zustand = 'neu';
  select count(*) into n_fertig from bb4_p where zustand = 'fertig';
  -- 3. Vorher-Stand (nur für Paare, die geändert werden)
  create temp table bb4_k on commit drop as select distinct e, l, pool from bb4_p where zustand = 'neu';
  create temp table bb4_v on commit drop as select kx.e, kx.l, kx.pool, null::text karte_vor, null::text karte_nach,
    (select count(*) from schule.aufgabe x where x.einheit_id = kx.e and x.pool = kx.pool and x.variante_gruppe = kx.l and x.freigegeben) frei_vor, null::bigint frei_nach from bb4_k kx;
  for kk in select * from bb4_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    update bb4_v set karte_vor = wert where e = kk.e and l = kk.l and pool = kk.pool;
  end loop;
  select coalesce(string_agg(cl.relname || ':' || g.tgname || ':' || md5(pg_get_triggerdef(g.oid)) || ':' || md5(p.prosrc), ',' order by cl.relname, g.tgname), '') into trg_vor
    from pg_trigger g join pg_class cl on cl.oid = g.tgrelid join pg_proc p on p.oid = g.tgfoid
   where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild');
  -- Trigger auf einheit/aufgabe/aufgabe_regel/aufgabe_fehlbild dürfen weder schreiben noch melden (Textsuche in der Funktion); die bekannten Schutz-Trigger sind harmlos
  for tr in select cl.relname, tg.tgname, p.proname, p.prosrc from pg_trigger tg join pg_class cl on cl.oid = tg.tgrelid join pg_proc p on p.oid = tg.tgfoid
            where not tg.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild') loop
    if tr.prosrc ~* '(insert\s+into|delete\s+from|update\s+[a-z_.]+\s+set|pg_notify|net\.http|http_|dblink|truncate)' then
      fehler := fehler || format('Trigger %s.%s (Funktion %s) schreibt oder meldet vielleicht – von Hand prüfen (select prosrc from pg_proc where proname = ''%s'')', tr.relname, tr.tgname, tr.proname, tr.proname); end if;
  end loop;
  -- FESTE Soll-Liste der Schutz-Trigger (Tabelle:Name): genau diese fünf, keine weiteren, keine fehlenden
  if exists (select 1 from (select cl.relname || ':' || g.tgname as n from pg_trigger g join pg_class cl on cl.oid = g.tgrelid
                             where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild')) ist
              full join (select unnest(array['einheit:einheit_schutz', 'aufgabe:aufgabe_schutz', 'aufgabe:aufgabe_bedingung_schutz', 'aufgabe_regel:aufgabe_regel_schutz', 'aufgabe_fehlbild:aufgabe_fehlbild_schutz']) as n) soll
                     on ist.n = soll.n where ist.n is null or soll.n is null) then   -- Mengenvergleich in beide Richtungen: unabhängig von der Kollation der Datenbank
    fehler := fehler || format('Trigger auf einheit/aufgabe/aufgabe_regel/aufgabe_fehlbild weichen von der festen Soll-Liste ab (erwartet einheit_schutz, aufgabe_schutz, aufgabe_bedingung_schutz, aufgabe_regel_schutz, aufgabe_fehlbild_schutz); gefunden: %s',
      coalesce((select string_agg(cl.relname || ':' || g.tgname, ', ' order by cl.relname, g.tgname) from pg_trigger g join pg_class cl on cl.oid = g.tgrelid
       where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild')), '(keine)')); end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  create temp table bb4_e on commit drop as select x.id from (select distinct e id from bb4_p where zustand = 'neu') x;
  create temp table bb4_a on commit drop as select x.id, to_jsonb(x) - 'freigegeben' vor, null::jsonb nach from schule.aufgabe x where x.id in (select alt_id from bb4_p where zustand = 'neu');
  -- Fingerabdruck der unberührten Zeilen (vorher)
  fp_vor := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bb4_p where zustand = 'neu')),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select id from bb4_e)),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x where x.kennung is distinct from 'VT1B-170')];
  -- 4. Neue Aufgaben einfügen, Regel und Fehlbilder schreiben
  for z in select * from bb4_p where zustand = 'neu' order by bb collate "C" loop
    select * into alt from schule.aufgabe where id = z.alt_id;
    n_neu := schule.aufgaben_einfuegen(z.e, jsonb_build_array(z.nrow));
    if n_neu <> 1 then fehler := fehler || format('%s: %s statt 1 Aufgabe eingefügt', z.bb, n_neu); continue; end if;
    select * into neu from schule.aufgabe x where x.einheit_id = z.e and x.frage is not distinct from z.nf and x.antworten is not distinct from z.na;
    update bb4_p set neu_id = neu.id where bb = z.bb;
    if neu.id is null or (neu.einheit_id, neu.freigegeben, neu.pool, neu.variante_gruppe, neu.antworttyp, neu.loesung, neu.reihenfolge, neu.frage, neu.antworten, neu.stufe, neu.typ, neu.form, neu.zaehlt,
          neu.teilfaehigkeit, neu.tipp, neu.loesungsweg, neu.expedition_id, neu.teil)
         is distinct from (z.e, true, z.pool, z.l, z.y, z.nrow->'o', z.nr, z.nf, z.na, (z.nrow->>'s')::smallint, z.nrow->>'g', z.nrow->>'form', z.nrow->>'zaehlt',
          z.nrow->>'t', z.nrow->>'h', z.nrow->>'w', null::bigint, null::text) then
      fehler := fehler || format('%s: eingefügte Aufgabe %s hat nicht die Werte des Pakets', z.bb, neu.id); continue; end if;
    -- Alt/Neu-Gleichheit: zählt NULL und 'ja' gelten als gleich (fachlich: schule.aufgabe_zaehlt = „zaehlt is distinct from 'nein'“, FT-S Regel 5); alles andere exakt
    if (alt.thema_id, alt.art, alt.stufe, alt.variante_gruppe, alt.antworttyp, alt.pool, alt.punkte_max, coalesce(alt.zaehlt, 'ja'), alt.expedition_id, alt.teil)
       is distinct from (neu.thema_id, neu.art, neu.stufe, neu.variante_gruppe, neu.antworttyp, neu.pool, neu.punkte_max, coalesce(neu.zaehlt, 'ja'), neu.expedition_id, neu.teil) then
      fehler := fehler || format('%s: neue Aufgabe %s unterscheidet sich von der alten %s in Thema/Art/Stufe/Lernkarte/Typ/Vorrat/Punkte/zählt', z.bb, neu.id, alt.id); continue; end if;
    if z.regel is not null then
      insert into schule.aufgabe_regel (aufgabe_id, regel) values (neu.id, z.regel) on conflict do nothing;
      get diagnostics cnt = row_count; n_regel_neu := n_regel_neu + cnt;
    end if;
    for f in select * from jsonb_array_elements(z.fb) loop
      insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
      values (neu.id, (f->>'nr')::smallint, f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel') on conflict do nothing;
      get diagnostics cnt = row_count; n_fb_neu := n_fb_neu + cnt;
    end loop;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 4b. Antwortprobe über die Bewertungsfunktion (neue UND schon vorhandene neue): Soll-Antwort richtig, jede Fehlantwort gültig und falsch und als genau dieses Fehlbild erkannt
  for z in select * from bb4_p where zustand in ('neu', 'fertig') order by bb collate "C" loop
    select * into neu from schule.aufgabe where id = z.neu_id;
    v := case z.y when 'zahl' then jsonb_build_object('wert', replace(z.nrow->'o'->>'wert', '.', ',')) when 'luecken' then jsonb_build_object('werte', z.nrow->'o'->'werte')
                  when 'auswahl' then jsonb_build_object('index', z.nrow->'o'->'index') end;
    b := schule.antwort_bewerten(neu, v);
    if coalesce((b->>'format_ok')::boolean, false) and coalesce((b->>'richtig')::boolean, false) then n_soll_ok := n_soll_ok + 1;
    else fehler := fehler || format('%s: die Soll-Antwort %s wird nicht als richtig bewertet (%s)', z.bb, v, b); end if;
    for f in select * from jsonb_array_elements(z.fb) loop
      v := schule.fehlbild_probeantwort(neu, f->>'art', (f->>'luecke')::int, f->>'wert');
      b := schule.antwort_bewerten(neu, v);
      if not coalesce((b->>'format_ok')::boolean, false) or coalesce((b->>'richtig')::boolean, true) then
        fehler := fehler || format('%s: Fehlbild %s – Antwort %s wird nicht als gültig und falsch bewertet (%s)', z.bb, f->>'nr', v, b); continue; end if;
      if schule.fehlbild_finden(neu, v) is distinct from (f->>'nr')::smallint then fehler := fehler || format('%s: Fehlbild %s wird an der Antwort %s nicht wiedererkannt', z.bb, f->>'nr', v); continue; end if;
      n_fb_ok := n_fb_ok + 1;
    end loop;
    if (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = neu.id) <> jsonb_array_length(z.fb)
       or (select r.regel from schule.aufgabe_regel r where r.aufgabe_id = neu.id) is distinct from z.regel then
      fehler := fehler || format('%s: Aufgabe %s hat andere Regel/Fehlbilder in der Datenbank als im Paket', z.bb, neu.id); end if;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 5. Alte Aufgaben sperren (je Einheit: Verweisprüfung 2, dann kurz 'geprueft', freigegeben = false, zurück 'freigegeben'; Einheitszeile danach unverändert)
  for tr in select id from bb4_e order by id loop
    perform 1 from schule.einheit where id = tr.id for no key update;
    for z2 in select * from bb4_p where zustand = 'neu' and e = tr.id order by bb collate "C" loop
    gef := '{}';
    if exists (select 1 from schule.misch_ausgabe m where m.aufgabe_id = z2.alt_id and m.eingeloest_am is null and m.verfallen_am is null and m.ausgegeben_am > now() - interval '24 hours') then gef := gef || 'offene Mischkarte'::text; end if;
    if exists (select 1 from schule.testsitzung s where z2.alt_id = any(s.aufgaben) and s.status <> 'abgeschlossen' and s.abgeschlossen_am is null) then gef := gef || 'laufende Testsitzung'::text; end if;
    if exists (select 1 from schule.versuch v where v.aufgabe_id = z2.alt_id and v.anlauf = 1 and not v.richtig and v.testsitzung_id is null and v.am > now() - interval '2 hours'
         and not exists (select 1 from schule.versuch w where w.lernender_id = v.lernender_id and w.aufgabe_id = v.aufgabe_id and w.am > v.am)) then gef := gef || 'falscher 1. Anlauf ohne zweiten Versuch'::text; end if;
      if array_length(gef, 1) > 0 then
        raise exception 'BB4 ABBRUCH, alles zurückgerollt: % hat nach der ersten Prüfung einen offenen Verweis bekommen (Aufgabe %: %) – Lernpause einhalten und nochmals ausführen', z2.bb, z2.alt_id, array_to_string(gef, ', ');
      end if;
    end loop;
    select to_jsonb(x) into v_vor from schule.einheit x where x.id = tr.id;
    if v_vor->>'status' <> 'freigegeben' then fehler := fehler || format('Einheit %s ist nicht freigegeben', tr.id); continue; end if;
    update schule.einheit set status = 'geprueft' where id = tr.id;
    update schule.aufgabe set freigegeben = false where id in (select alt_id from bb4_p where zustand = 'neu' and e = tr.id) and freigegeben;
    get diagnostics cnt = row_count;
    n_gesperrt := n_gesperrt + cnt;
    if cnt <> (select count(*) from bb4_p where zustand = 'neu' and e = tr.id) then fehler := fehler || format('Einheit %s: %s statt %s Aufgaben gesperrt', tr.id, cnt, (select count(*) from bb4_p where zustand = 'neu' and e = tr.id)); end if;
    update schule.einheit set status = 'freigegeben' where id = tr.id;
    select to_jsonb(x) into v_nach from schule.einheit x where x.id = tr.id;
    if v_nach is distinct from v_vor then fehler := fehler || format('Einheit %s hat sich durch den Statuswechsel verändert (Nebenwirkung): vorher %s, nachher %s', tr.id, left(v_vor::text, 300), left(v_nach::text, 300)); end if;
  end loop;
  -- 5b. VTEST-Verweis umhängen (nur BB4-03, nur wenn eben berichtigt): VT1B-170.ersetzt_test alte -> neue Aufgabe, genau 1 Zeile, sonst Spalte für Spalte gleich
  select * into zv from bb4_p where bb = 'BB4-03';
  if zv.zustand = 'neu' then
    update schule.aufgabe_vtest set ersetzt_test = zv.neu_id where kennung = 'VT1B-170' and aufgabe_id = 52098 and ersetzt_test = zv.alt_id;
    get diagnostics n_vt = row_count;
    select to_jsonb(k) into vt_nach from schule.aufgabe_vtest k where k.kennung = 'VT1B-170';
    if n_vt <> 1 or (vt_nach - 'ersetzt_test') is distinct from (vt_vor - 'ersetzt_test') or (vt_nach->>'ersetzt_test')::bigint is distinct from zv.neu_id then
      fehler := fehler || format('BB4-03: VT1B-170 nicht wie erwartet umgehängt (%s Zeilen; vorher %s, nachher %s)', n_vt, vt_vor::text, coalesce(vt_nach::text, 'keine')); end if;
    if exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = zv.neu_id or k.aufgabe_id = zv.alt_id or k.ersetzt_test = zv.alt_id) then
      fehler := fehler || format('BB4-03: nach dem Umhängen steht die neue (%s) oder alte (%s) Aufgabe noch in schule.aufgabe_vtest', zv.neu_id, zv.alt_id); end if;
  end if;
  update bb4_a set nach = (select to_jsonb(x) - 'freigegeben' from schule.aufgabe x where x.id = bb4_a.id);
  if exists (select 1 from bb4_a x where x.nach is distinct from x.vor) or exists (select 1 from schule.aufgabe x where x.id in (select id from bb4_a) and x.freigegeben) then
    fehler := fehler || 'eine alte Aufgabe ist nicht gesperrt oder hat sich in einer anderen Spalte als freigegeben verändert'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  -- 6. Nachher: Lernkarten-Regeln, Zählungen, Trigger, Fingerabdruck, Schreib-Prüfung über das ganze Schema
  for kk in select * from bb4_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    select count(*) into cnt from schule.aufgabe x where x.einheit_id = kk.e and x.pool = kk.pool and x.variante_gruppe = kk.l and x.freigegeben;
    update bb4_v set karte_nach = wert, frei_nach = cnt where e = kk.e and l = kk.l and pool = kk.pool;
  end loop;
  if exists (select 1 from bb4_v where karte_vor is distinct from karte_nach or frei_vor <> frei_nach) then
    fehler := fehler || ('Lernkarten-Regeln ändern sich: ' || (select string_agg(format('Einheit %s/%s/%s: %s -> %s (freigegeben %s -> %s)', e, l, pool, karte_vor, karte_nach, frei_vor, frei_nach), ' | ')
                                                                from bb4_v where karte_vor is distinct from karte_nach or frei_vor <> frei_nach)); end if;
  select coalesce(string_agg(cl.relname || ':' || g.tgname || ':' || md5(pg_get_triggerdef(g.oid)) || ':' || md5(p.prosrc), ',' order by cl.relname, g.tgname), '') into trg_nach
    from pg_trigger g join pg_class cl on cl.oid = g.tgrelid join pg_proc p on p.oid = g.tgfoid
   where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild');
  if trg_vor <> trg_nach then fehler := fehler || 'der Trigger-Satz hat sich während des Pakets verändert'::text; end if;
  fp_nach := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bb4_p where zustand = 'neu')
                      and x.id not in (select neu_id from bb4_p where zustand = 'neu')),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select id from bb4_e)),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x where x.aufgabe_id not in (select neu_id from bb4_p where zustand = 'neu')),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x where x.aufgabe_id not in (select neu_id from bb4_p where zustand = 'neu')),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x where x.kennung is distinct from 'VT1B-170')];
  if fp_vor is distinct from fp_nach then fehler := fehler || 'Fingerabdruck der unberührten Zeilen (aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest) hat sich geändert (fremde Änderung oder Nebenwirkung)'::text; end if;
  erw := jsonb_build_object('aufgabe', n_neu_ges * 2 + (select (x.sb->>'gesperrt')::int from bb4s_bericht x), 'aufgabe_regel', n_regel_neu, 'aufgabe_fehlbild', n_fb_neu, 'einheit', (select count(*) from (select id from bb4_e union select jsonb_array_elements_text(x.sb->'einheiten')::bigint from bb4s_bericht x) u), 'aufgabe_vtest', n_vt);
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using xid_;
    if cnt > 0 or erw ? tab then audit := audit || jsonb_build_object(tab, cnt); end if;
    if cnt <> coalesce((erw->>tab)::int, 0) then fehler := fehler || format('Tabelle schule.%s: %s von diesem Paket geschriebene Zeilen, erwartet %s (Nebenwirkung?)', tab, cnt, coalesce((erw->>tab)::int, 0)); end if;
  end loop;
  if n_neu_ges > 0 and (select count(*) from schule.aufgabe x join bb4_p p on p.neu_id = x.id where p.zustand = 'neu' and x.freigegeben) <> n_neu_ges then fehler := fehler || 'Zahl der neuen gültigen Aufgaben stimmt nicht'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  select coalesce(sum(case when regel is not null then 1 else 0 end), 0), coalesce(sum(jsonb_array_length(fb)), 0) into n_soll_regel, n_soll_fb from bb4_p where zustand = 'neu';
  if n_gesperrt <> n_neu_ges then fehler := fehler || format('Zählprüfung: %s neu eingefügt, aber %s alte gesperrt', n_neu_ges, n_gesperrt); end if;
  if n_regel_neu <> n_soll_regel or n_fb_neu <> n_soll_fb then fehler := fehler || format('Zählprüfung: Regeln %s (Soll %s), Fehlbilder %s (Soll %s)', n_regel_neu, n_soll_regel, n_fb_neu, n_soll_fb); end if;
  if n_neu_ges + n_fertig + coalesce(array_length(zurueck, 1), 0) <> (select count(*) from bb4_p)
     or exists (select 1 from bb4_p where zustand is distinct from 'neu' and zustand is distinct from 'fertig' and zustand is distinct from 'zurueckgestellt') then
    fehler := fehler || 'Zählprüfung: Zustände der Paare ergeben nicht die Gesamtzahl'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  v_bericht := jsonb_build_object('paare', (select count(*) from bb4_p), 'neu_eingefuegt', n_neu_ges, 'alte_gesperrt', n_gesperrt, 'schon_berichtigt', n_fertig, 'zurueckgestellt', to_jsonb(zurueck),
    'regeln_neu', n_regel_neu, 'fehlbilder_neu', n_fb_neu, 'einheiten_geaendert', (select count(*) from bb4_e), 'sollantworten_richtig', n_soll_ok, 'fehlantworten_gueltig_und_falsch', n_fb_ok,
    'trigger', trg_nach, 'schreibzeilen_je_tabelle', audit, 'lernkarten_regeln_gleich', true, 'fingerabdruck_unberuehrter_zeilen_gleich', true, 'nf_s_vorhanden', true,
    'grenzen', 'xmin sieht keine Löschungen, Sequenzänderungen, externe Effekte, fremde Schemas, nicht zuverlässig Untertransaktionen; Trigger-Textsuche sieht delegierte/dynamische Schreibvorgänge nicht; kein Fingerabdruck für versuch/karte_stand (laufende Kinder-Aktivität); Mischkarte nach Verweisprüfung 2 nur durch Lernpause ausgeschlossen',
    'nur_sperren', (select x.sb from bb4s_bericht x), 'vtest_umgehaengt', n_vt, 'vt1b_170_ersetzt_test', jsonb_build_object('vorher', vt_vor->'ersetzt_test', 'nachher', (select to_jsonb(k.ersetzt_test) from schule.aufgabe_vtest k where k.kennung = 'VT1B-170')),
    'kennnummern_geprueft', true, 'alte_ids', (select jsonb_object_agg(bb, alt_id order by bb) from bb4_p), 'fehler', 0);
  raise exception 'PROBELAUF bestanden, ALLES zurückgerollt (nichts eingespielt): %', v_bericht::text;
end $bb4$;
select count(*) filter (where freigegeben) as neu_gueltig, count(*) as neu_gesamt from schule.aufgabe where (einheit_id, reihenfolge) in ((27, 90647), (27, 90648), (27, 90649), (27, 90650), (27, 90651), (27, 90652), (27, 90653), (27, 90654), (16, 90744), (27, 90655), (40, 90502));
