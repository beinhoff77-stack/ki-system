"""UEB-S3 – Überblick: Lesefeld `arten` („Aufgaben nach Art“, nur Eltern/Lehrer, nur lesen). Setzt UEB-S1 und UEB-S2 (live) voraus.

Was: schule.reise_karte-Antwort der Leiter-Ansicht bekommt oben das Feld `arten` (Liste je Kind: etappe, bonus, wdh_a bis wdh_e, misch, test, gesamt; je Zeile aufgaben, falsch,
  stufe_mittel, bei wdh_* auch seit). Format: inhalte/plan/ueberblick-arten-entwurf.md; Anzeige: lernArtenBlock in lernen.js.
Wie: NEU schule.ueb_s3_arten(bigint) (nur lesend, jit off); ERSETZT wird genau EINE Funktion: schule.ueb_s2_karte(boolean, bigint) (hängt `arten` an die Leiter-Antwort an).
  api.schule_reise_karte, schule.ueb_s1_karte (leitet an ueb_s2_karte weiter), reise_karte, alle ueb_s1_*/ueb_s2_*-Innenfunktionen und alle schreibenden Funktionen bleiben unberührt.
  Kind-Ansicht (p_leiter false): unverändert genau schule.reise_karte(p_l). Keine Tabelle wird geändert, kein Index angelegt.
Rücknahme: stellt NUR ueb_s2_karte im bisherigen (live) Wortlaut wieder her; ueb_s3_arten bleibt ungenutzt (kein DROP).
Bindung: ueb_s2_karte muss im Stand ALT (md5(prosrc) 01baa145…) oder NEU sein, sonst Abbruch ohne Änderung; ebenso müssen die Voraussetzungen da sein.

Erzeugt: supabase/migrations/20270102_ueb_s3.sql = tools/tests/aus/ueb_s3_einspielen.sql, ueb_s3_probe.sql (rollt ALLES zurück), ueb_s3_ruecknahme.sql, ueb_s3_lesen.sql (nur SELECT)
Aufruf:  python3 -I tools/tests/ueb_s3_einspielen.py [--pruefen] [--seit JJJJ-MM-TT]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20270102_ueb_s3.sql'
ALT_DATEI = WURZEL / 'tools/tests/ueb_s3_alt_karte2.prosrc.txt'   # prosrc von schule.ueb_s2_karte, live gelesen am 6.12.2026 (md5 siehe ALT_MD5)
ALT_MD5 = '01baa1452615f2fe81d0d07d087f1fee'
ALT_FUNKTIONSTEXT_MD5 = '14411503b458862d535b2325cb9afdb3'   # md5(pg_get_functiondef) live, nur zur Information in der Meldung
ARTEN = 'schule.ueb_s3_arten(bigint)'
KARTE2 = 'schule.ueb_s2_karte(boolean, bigint)'
API = 'api.schule_reise_karte(text, jsonb)'
SEIT = '2026-12-05'   # Rückfall, wenn schule.regel_protokoll keinen Eintrag zu wdh_fragen_zaehlen (w = 1) hat; sonst Datum des ersten Eintrags (live: 2026-12-05 06:31:25 UTC)
VORAUS_F = [KARTE2, 'schule.ueb_s1_karte(boolean, bigint)', 'schule.reise_karte(bigint)', API]
VORAUS_S = [('versuch', c) for c in ('lernender_id', 'aufgabe_id', 'testsitzung_id', 'richtig', 'misch')] + [('aufgabe', c) for c in ('id', 'pool', 'stufe')] + \
           [('karte_stand', c) for c in ('lernender_id', 'wdh_fragen')] + [('regel_protokoll', c) for c in ('schluessel', 'am', 'neu')]


def sq(s):
    return "'" + s.replace("'", "''") + "'"


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


ALT = ALT_DATEI.read_text(encoding='utf-8')
assert md5(ALT) == ALT_MD5, 'Ausgangstext von ueb_s2_karte nicht auf dem Stand'
_A = "         || jsonb_build_object('wdh_tage', schule.ueb_s2_wdh_tage(p_l));\n"
assert ALT.count(_A) == 1
NEU_KARTE2 = ALT.replace("-- und oben wdh_tage.", "-- und oben wdh_tage und (UEB-S3) arten = schule.ueb_s3_arten(p_l) (Aufgaben nach Art).", 1).replace(
    _A, "         || jsonb_build_object('wdh_tage', schule.ueb_s2_wdh_tage(p_l), 'arten', schule.ueb_s3_arten(p_l));\n")
assert NEU_KARTE2 != ALT and "-- und oben wdh_tage und (UEB-S3)" in NEU_KARTE2
KOPF_KARTE2 = "create or replace function schule.ueb_s2_karte(p_leiter boolean, p_l bigint)\n returns jsonb language plpgsql stable set search_path to '' set jit to 'off'\n"
KOMM_KARTE2_ALT = 'UEB-S2: Reisekarte mit wdh_matrix (mit Fragen, Weg, alter Regel) und wdh_tage (mit Schleifen), nur für Eltern/Lehrer (nur lesen)'
KOMM_KARTE2_NEU = 'UEB-S3: wie UEB-S2, dazu arten (Aufgaben nach Art), nur für Eltern/Lehrer (nur lesen)'
KOPF_ARTEN = "create or replace function schule.ueb_s3_arten(p_l bigint)\n returns jsonb language plpgsql stable set search_path to '' set jit to 'off'\n"
KOMM_ARTEN = 'UEB-S3: Aufgaben nach Art je Kind (Etappenfragen, Bonuskarten, Wiederholung A-E, davon Mischfragen, Tests, Gesamt) (nur lesen)'


def zahl(x):   # SQL: Zahl aus einem jsonb-Wert, sonst 0 (nur Zahlen >= 0 zählen)
    return f"case when jsonb_typeof({x}) = 'number' then greatest(0, trunc(({x} #>> '{{}}')::numeric))::int else 0 end"


def arten_text(seit):
    r, f, t = (zahl(f"ks.wdh_fragen->b.b->'{k}'") for k in ('richtig', 'falsch', 'tipp'))
    return f"""
-- UEB-S3: Aufgaben nach Art für ein Kind (Überblick, nur Eltern/Lehrer; reines Lesen). Antwort: Liste in fester Reihenfolge
--   etappe, bonus, wdh_a, wdh_b, wdh_c, wdh_d, wdh_e, misch, test, gesamt; je Zeile {{art, aufgaben, falsch, stufe_mittel}}, bei wdh_* zusätzlich seit (JJJJ-MM-TT).
-- Zählweise: jede Antwort (jede Zeile in schule.versuch des Kindes, auch Zweitversuche) zählt einzeln; Fehler = versuch.richtig ist falsch (richtig mit Tipp ist KEIN Fehler);
--   stufe_mittel = Durchschnitt aufgabe.stufe (1 bis 3), null wo nicht ermittelbar (keine Antworten oder keine Stufe).
--   gesamt  = alle Antworten des Kindes, direkt gezählt (Zeitraum: seit Beginn der Aufzeichnung).
--   test    = versuch.testsitzung_id gesetzt (Flugtest- und Korrekturaufgaben).
--   bonus   = ohne Test, aufgabe.pool = 'bonus'.
--   misch   = ohne Test, versuch.misch wahr (Hinweiszeile, im Zähler der Wiederholungen schon enthalten; NICHT zusätzlich in Summen).
--   wdh_a..e = AUSSCHLIESSLICH der Zähler karte_stand.wdh_fragen (WDH-R2; je Buchstabe richtig/falsch/tipp), über alle Karten des Kindes summiert; aufgaben = richtig + falsch + tipp,
--             falsch = falsch, stufe_mittel immer null (der Zähler kennt die Stufe nicht); seit = Datum, ab dem gezählt wird (erster Eintrag w = 1 zu wdh_fragen_zaehlen im Regelprotokoll,
--             sonst {seit}).
--   etappe  = gesamt - bonus - test - Summe wdh_a..e (höchstens auf 0 begrenzt, nie negativ): alle übrigen Übungsantworten, also auch Wiederholungsantworten VOR dem Zähler, Antworten auf gelandete, noch nicht
--             fällige Etappen (zählt der Zähler nicht) und Mischfragen, die der Zähler nicht erfasst. falsch entsprechend; stufe_mittel aus den Übungsantworten (ohne Test und Bonus) einschließlich
--             der Wiederholungsantworten, weil der Zähler die Stufe nicht kennt.
declare v_seit date; v_r jsonb;
begin
  if to_regclass('schule.regel_protokoll') is not null then
    execute $q$select (min(p.am) at time zone 'UTC')::date from schule.regel_protokoll p where p.schluessel = 'wdh_fragen_zaehlen' and p.neu->>'w' = '1'$q$ into v_seit;
  end if;
  v_seit := coalesce(v_seit, date {sq(seit)});
  with v as (
    select a.pool, a.stufe, (x.testsitzung_id is not null) t, coalesce(x.misch, false) m, (x.richtig is false) f
      from schule.versuch x left join schule.aufgabe a on a.id = x.aufgabe_id
     where x.lernender_id = p_l),
  s as (
    select count(*)::int gn, (count(*) filter (where f))::int gf, avg(stufe) gs,
           (count(*) filter (where not t and pool = 'bonus'))::int bn, (count(*) filter (where not t and pool = 'bonus' and f))::int bf, avg(stufe) filter (where not t and pool = 'bonus') bs,
           (count(*) filter (where t))::int tn, (count(*) filter (where t and f))::int tf, avg(stufe) filter (where t) ts,
           (count(*) filter (where not t and m))::int mn, (count(*) filter (where not t and m and f))::int mf, avg(stufe) filter (where not t and m) ms,
           (count(*) filter (where not t and pool is distinct from 'bonus'))::int un, (count(*) filter (where not t and pool is distinct from 'bonus' and f))::int uf,
           avg(stufe) filter (where not t and pool is distinct from 'bonus') us
      from v),
  z as (
    select b.b, coalesce(sum({r}), 0)::int zr, coalesce(sum({f}), 0)::int zf, coalesce(sum({t}), 0)::int zt
      from (values ('A'), ('B'), ('C'), ('D'), ('E')) b(b)
      left join schule.karte_stand ks on ks.lernender_id = p_l and jsonb_typeof(ks.wdh_fragen) = 'object' and jsonb_typeof(ks.wdh_fragen->b.b) = 'object'
     group by b.b),
  ae as (select sum(zr + zf + zt)::int an, sum(zf)::int af from z),
  zeilen as (
    select 1 o, 'etappe' art, greatest(0, s.un - ae.an) n, least(greatest(0, s.uf - ae.af), greatest(0, s.un - ae.an)) fa, s.us st, null::date sd from s, ae
    union all select 2, 'bonus', s.bn, s.bf, s.bs, null from s
    union all select 2 + (ascii(z.b) - 64), 'wdh_' || lower(z.b), z.zr + z.zf + z.zt, z.zf, null::numeric, v_seit from z
    union all select 8, 'misch', s.mn, s.mf, s.ms, null from s
    union all select 9, 'test', s.tn, s.tf, s.ts, null from s
    union all select 10, 'gesamt', s.gn, s.gf, s.gs, null from s)
  select jsonb_agg(jsonb_build_object('art', art, 'aufgaben', n, 'falsch', fa, 'stufe_mittel', round(st, 4))
                   || case when sd is not null then jsonb_build_object('seit', to_char(sd, 'YYYY-MM-DD')) else '{{}}'::jsonb end order by o)
    into v_r from zeilen;
  return v_r;
end;
"""


def stand(seit=SEIT):
    return {'arten': md5(arten_text(seit)), 'karte2_neu': md5(NEU_KARTE2), 'karte2_alt': ALT_MD5}


def paket(probe, seit=SEIT):
    st = stand(seit)
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- UEB-S3 – Überblick: Lesefeld `arten` „Aufgaben nach Art“ ({titel}). Setzt UEB-S1 und UEB-S2 voraus.
-- Erzeugt von tools/tests/ueb_s3_einspielen.py – nicht von Hand ändern. Test: tools/tests/ueb_s3_test.py. Format: inhalte/plan/ueberblick-arten-entwurf.md.
-- Neu (nur lesen, jit off): schule.ueb_s3_arten(bigint) (md5 {st['arten']}).
-- Ersetzt GENAU EINE Funktion: schule.ueb_s2_karte(boolean, bigint) – md5(prosrc) {ALT_MD5} (UEB-S2, live) -> {st['karte2_neu']} (hängt `arten` an die Leiter-Antwort).
-- api.schule_reise_karte, schule.ueb_s1_karte, schule.reise_karte, alle übrigen ueb_s1_*/ueb_s2_*-Funktionen, schreibende Funktionen, Regeln, Tabellen und Edge bleiben unberührt. Kein Index.
-- MD5 IN DIESEM PAKET = md5(prosrc) (Quelltext zwischen den Dollarzeichen), NICHT md5(pg_get_functiondef) (mit Kopf; live für ueb_s2_karte {ALT_FUNKTIONSTEXT_MD5}).
-- Weiche: ueb_s2_karte ALT -> einbauen; NEU (und ueb_s3_arten im Stand) -> nichts; sonst Abbruch ohne Änderung. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Kein DROP, kein DELETE, kein Trigger, keine Daten geändert.
do $ub3$
declare fehler text[] := '{{}}'; d text; r record; zk text; za text; v_kurz text := ''; v_k0 text; v_f0 text; v_api0 text; v_vor jsonb := '{{}}'::jsonb; v_n jsonb; v_a jsonb; v_kind jsonb; v_e jsonb; v_g jsonb;
  v_ue int; v_ae int; v_ar jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array[{', '.join(sq(f) for f in VORAUS_F)}] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if exists (select 1 from (values {', '.join(f"({sq(t)}, {sq(c)})" for t, c in VORAUS_S)}) c(t, s)
              where not exists (select 1 from information_schema.columns x where x.table_schema = 'schule' and x.table_name = c.t and x.column_name = c.s)) then
    fehler := fehler || text 'Voraussetzung fehlt: Spalten in versuch/aufgabe/karte_stand/regel_protokoll'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  zk := case when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE2)})) = {sq(ALT_MD5)} then 'alt'
             when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE2)})) = {sq(st['karte2_neu'])} then 'neu' else 'sonst' end;
  if zk = 'sonst' then fehler := fehler || text '{KARTE2} weder im UEB-S2-Stand (live) noch im UEB-S3-Stand'; end if;
  za := case when to_regprocedure({sq(ARTEN)}) is null then 'fehlt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(ARTEN)})) = {sq(st['arten'])} then 'neu' else 'sonst' end;
  if za = 'sonst' then fehler := fehler || text '{ARTEN} vorhanden, aber nicht im geprüften Stand'; end if;
  if zk = 'neu' and za <> 'neu' then fehler := fehler || text '{KARTE2} umgestellt, aber ueb_s3_arten fehlt'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  v_api0 := md5(pg_get_functiondef(to_regprocedure({sq(API)})));
  v_k0 := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE2)})); v_f0 := md5(pg_get_functiondef(to_regprocedure({sq(KARTE2)})));
  -- Antworten (Leiter-Ansicht) aller aktiven Kinder VOR der Änderung merken, wenn ueb_s2_karte noch im alten Stand ist
  if zk = 'alt' then
    for r in select l.id from schule.lernender l where l.aktiv order by l.id loop v_vor := v_vor || jsonb_build_object(r.id::text, schule.ueb_s2_karte(true, r.id)); end loop;
  end if;
  if zk = 'neu' then v_kurz := 'schon eingespielt, nichts geändert';
  else
    v_kurz := 'eingespielt';
    execute $ux${KOPF_ARTEN}as $function$""" + arten_text(seit) + f"""$function$
$ux$;
    execute $ux$revoke all on function {ARTEN} from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function {ARTEN} from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function {ARTEN} from authenticated$ux$; end if;
    execute $ux$comment on function {ARTEN} is {sq(KOMM_ARTEN)}$ux$;
    execute $ux${KOPF_KARTE2}as $function$""" + NEU_KARTE2 + f"""$function$
$ux$;
    execute $ux$comment on function {KARTE2} is {sq(KOMM_KARTE2_NEU)}$ux$;
  end if;
  -- Selbstprüfung
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE2)})) is distinct from {sq(st['karte2_neu'])} then raise exception 'UEB-S3 ABBRUCH – nichts geändert: ueb_s2_karte nicht umgestellt'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(ARTEN)})) is distinct from {sq(st['arten'])} then raise exception 'UEB-S3 ABBRUCH – nichts geändert: ueb_s3_arten nicht im Stand'; end if;
  if md5(pg_get_functiondef(to_regprocedure({sq(API)}))) <> v_api0 then raise exception 'UEB-S3 ABBRUCH – nichts geändert: api.schule_reise_karte hat sich geändert'; end if;
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_kind := schule.ueb_s2_karte(false, r.id);
    if v_kind is distinct from schule.reise_karte(r.id) or v_kind ? 'arten' then raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind-Ansicht für Kind % hat sich geändert', r.id; end if;
    v_n := schule.ueb_s2_karte(true, r.id);
    if v_vor ? r.id::text and (v_n - 'arten') is distinct from (v_vor->(r.id::text)) then raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: bisherige Felder der Leiter-Antwort verändert', r.id; end if;
    v_a := v_n->'arten';
    if jsonb_typeof(v_a) <> 'array' or jsonb_array_length(v_a) <> 10
       or (select string_agg(e->>'art', ',' order by o) from jsonb_array_elements(v_a) with ordinality q(e, o)) <> 'etappe,bonus,wdh_a,wdh_b,wdh_c,wdh_d,wdh_e,misch,test,gesamt' then
      raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: arten hat nicht die erwartete Form', r.id; end if;
    if exists (select 1 from jsonb_array_elements(v_a) e where jsonb_typeof(e->'aufgaben') <> 'number' or jsonb_typeof(e->'falsch') <> 'number' or (e->>'falsch')::int > (e->>'aufgaben')::int or (e->>'aufgaben')::int < 0
                  or (e->>'stufe_mittel') is not null and ((e->>'stufe_mittel')::numeric < 1 or (e->>'stufe_mittel')::numeric > 3)
                  or ((e->>'art') like 'wdh\\_%') <> ((e->>'seit') is not null) or (e->>'art') like 'wdh\\_%' and (e->>'stufe_mittel') is not null) then
      raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: Zeilen von arten unplausibel', r.id; end if;
    -- Summenprobe: Etappe + Bonus + Wiederholung A-E + Tests = Gesamt (Mischfragen nicht addiert) und Gesamt = Zahl der Versuche des Kindes (direkt gezählt)
    select coalesce(sum((e->>'aufgaben')::int) filter (where (e->>'art') in ('etappe', 'bonus', 'test') or (e->>'art') like 'wdh\\_%'), 0), max((e->>'aufgaben')::int) filter (where (e->>'art') = 'gesamt')
      into v_ue, v_ae from jsonb_array_elements(v_a) e;
    -- Ausnahme: Zähler A-E größer als die Übungsantworten (dann ist Etappenfragen auf 0 begrenzt und die Summe liegt über Gesamt; wird in der Meldung genannt)
    if (v_ue <> v_ae and not (v_ue > v_ae and (select (e->>'aufgaben')::int from jsonb_array_elements(v_a) e where e->>'art' = 'etappe') = 0))
       or v_ae <> (select count(*) from schule.versuch x where x.lernender_id = r.id) then
      raise exception 'UEB-S3 ABBRUCH – nichts geändert: Kind %: Summe der Zeilen (%) ist nicht Gesamt (%) oder nicht die Zahl der Antworten', r.id, v_ue, v_ae; end if;
    v_kurz := v_kurz || format('; K%s ges %s%s', r.id, v_ae, case when v_ue > v_ae then ' (Etappenfragen auf 0 begrenzt)' else '' end);
  end loop;
  v_kurz := format('%s; ueb_s2_karte md5(prosrc) %s -> %s, md5(pg_get_functiondef) %s -> %s, api.schule_reise_karte unverändert (%s)', v_kurz, v_k0,
                   (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE2)})), v_f0, md5(pg_get_functiondef(to_regprocedure({sq(KARTE2)}))), v_api0);
"""
    if probe:
        s += "  raise exception '%', left(format('UEB-S3 PROBELAUF bestanden, ALLES zurückgerollt – %s', v_kurz), 590);\n"
    else:
        s += "  raise notice 'UEB-S3 %', v_kurz;\n"
    return s + 'end $ub3$;\n'


def ruecknahme(seit=SEIT):
    st = stand(seit)
    return f"""-- UEB-S3 RÜCKNAHME – schule.ueb_s2_karte(boolean, bigint) zurück im bisherigen UEB-S2-Wortlaut (md5(prosrc) {st['karte2_neu']} -> {ALT_MD5}).
-- Erzeugt von tools/tests/ueb_s3_einspielen.py. Die App braucht dafür nichts (ohne Feld `arten` zeigt sie den Block nicht). api.schule_reise_karte wird nicht angefasst.
-- Bleibt (kein DROP): schule.ueb_s3_arten – danach ungenutzt.
-- Weiche: UEB-S3 -> zurück; UEB-S2 (alt) -> nichts; sonst Abbruch. Eine do-Anweisung, lock_timeout 3 s. Kein DROP, kein DELETE.
do $ub3r$
declare v_md5 text; z text;
begin
  perform set_config('lock_timeout', '3s', true);
  v_md5 := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE2)}));
  if v_md5 is null then raise exception 'UEB-S3 RÜCKNAHME ABBRUCH – nichts geändert: {KARTE2} fehlt'; end if;
  z := case v_md5 when {sq(st['karte2_neu'])} then 'neu' when {sq(ALT_MD5)} then 'alt' else 'sonst' end;
  if z = 'sonst' then raise exception 'UEB-S3 RÜCKNAHME ABBRUCH – nichts geändert: {KARTE2} weder im UEB-S3- noch im UEB-S2-Stand (md5(prosrc) %)', v_md5; end if;
  if z = 'alt' then raise notice 'UEB-S3 Rücknahme: war schon zurückgenommen, nichts geändert (md5(prosrc) %)', v_md5; return; end if;
  execute $ux${KOPF_KARTE2}as $function$""" + ALT + f"""$function$
$ux$;
  execute $ux$comment on function {KARTE2} is {sq(KOMM_KARTE2_ALT)}$ux$;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE2)})) <> {sq(ALT_MD5)} then raise exception 'UEB-S3 RÜCKNAHME ABBRUCH – nichts geändert: Rücknahme nicht gelungen'; end if;
  raise notice 'UEB-S3 zurückgenommen (md5(prosrc) % -> %; md5(pg_get_functiondef) jetzt %)', v_md5, {sq(ALT_MD5)}, md5(pg_get_functiondef(to_regprocedure({sq(KARTE2)})));
end $ub3r$;
"""


def lesen():
    fs = ', '.join(sq(f) for f in VORAUS_F)
    return f"""-- UEB-S3: Stand vor dem Einspielen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/ueb_s3_einspielen.py.
-- Erwartet: ueb_s2_karte md5_prosrc {ALT_MD5} (md5_funktionstext {ALT_FUNKTIONSTEXT_MD5}); ueb_s3_arten noch nicht vorhanden; fehlende_funktionen leer.
select jsonb_build_object(
  'funktionen', (select coalesce(jsonb_object_agg(f, jsonb_build_object('md5_prosrc', md5(p.prosrc), 'md5_funktionstext', md5(pg_get_functiondef(p.oid)))), '{{}}'::jsonb)
                   from unnest(array[{sq(KARTE2)}, {sq(API)}]) f join pg_proc p on p.oid = to_regprocedure(f)),
  'fehlende_funktionen', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array[{fs}]) f where to_regprocedure(f) is null),
  'ueb_s3_vorhanden', (select coalesce(jsonb_agg(p.proname), '[]'::jsonb) from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname = 'schule' and p.proname like 'ueb\\_s3\\_%'),
  'kinder', (select count(*) from schule.lernender l where l.aktiv)
)::text ueb_s3;
"""


def dateien(seit=SEIT):
    e = paket(False, seit)
    return {MIGRATION: e, AUS / 'ueb_s3_einspielen.sql': e, AUS / 'ueb_s3_probe.sql': paket(True, seit), AUS / 'ueb_s3_ruecknahme.sql': ruecknahme(seit), AUS / 'ueb_s3_lesen.sql': lesen()}


def main():
    seit = SEIT
    if '--seit' in sys.argv:
        seit = sys.argv[sys.argv.index('--seit') + 1]
    falsch = 0
    for pfad, inhalt in dateien(seit).items():
        if '--pruefen' in sys.argv:
            if not pfad.exists() or pfad.read_text(encoding='utf-8') != inhalt:
                print(f'nicht auf dem Stand: {pfad.relative_to(WURZEL)}', file=sys.stderr); falsch += 1
        else:
            pfad.write_text(inhalt, encoding='utf-8')
            print(f'{pfad.relative_to(WURZEL)}  {len(inhalt.encode())} Bytes  md5 {md5(inhalt)}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
