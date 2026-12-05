"""WDH-R2 (ENTWURF) – kein Rückfall mehr in der Wiederholung, Zähler je Wiederholung A–E, Schalter wdh_rueckfall.

1. Regel: Der erste Fehler in einer Wiederholung senkt die Stufe NICHT mehr. wdh_stufe bleibt, wdh_fehler := 1, wdh_ab / wdh_lerntage / faellig_am wie bisher
   (die GLEICHE Wiederholung kommt am nächsten Lerntag noch einmal). Der zweite Fehler in Folge öffnet die Etappe wie bisher.
   Geändert wird NUR schule.karte_buchen, an genau einer Stelle (md5-gebunden; Stand NB-S2 oder NB-S2 + STUFE3-REGEL).
2. Zähler: neue Spalte schule.karte_stand.wdh_fragen jsonb ({"A": {"richtig": n, "falsch": n, "tipp": n}, ...}); gezählt von einem NEUEN Trigger
   schule.karte_wdh_zaehler (BEFORE UPDATE, nach karte_wdh_ereignis), nur für Antworten auf FÄLLIGE gelandete Etappen. Keine bestehende Funktion liest die Spalte.
3. Schalter schule.regel: wdh_rueckfall (0 = Stufe bleibt, Standard; 1 = alte Regel: Stufe sinkt um eins), wdh_fragen_zaehlen (1 = zählen, Standard; 0 = aus).
Erzeugt
  supabase/migrations/20261229_wdh_r2.sql = tools/tests/aus/wdh_r2_einspielen.sql   Einspielen (mit Selbsttest am Testkind, zurückgerollt)
  tools/tests/aus/wdh_r2_probe.sql        Probelauf (rollt ALLES zurück)
  tools/tests/aus/wdh_r2_ruecknahme.sql   Rücknahme der Regel OHNE Funktionswechsel (Schalter wdh_rueckfall = 1)
Aufruf:  python3 -I tools/tests/wdh_r2_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import nb_s2_einspielen as NB2  # noqa: E402
import stufe3_regel_einspielen as S3  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20261229_wdh_r2.sql'
KB = 'schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'
ANKER = "k.wdh_fehler := 1; k.wdh_stufe := greatest(k.wdh_stufe - 1, 0); k.faellig_am := p_zeit + interval '1 day';"
NEU = ("k.wdh_fehler := 1; if schule.wd_regel('wdh_rueckfall', 0) = 1 then k.wdh_stufe := greatest(k.wdh_stufe - 1, 0); end if; "
       "k.faellig_am := p_zeit + interval '1 day'; -- WDH-R2")
FN_ZAEHLER = 'schule.karte_wdh_zaehler()'
ZAEHLER_SRC = """
declare v_b text; v_art text; v_alt jsonb;
begin
  -- WDH-R2: nur zählen, nie etwas verhindern. Gezählt wird eine Antwort auf eine FÄLLIGE gelandete Etappe (wie karte_wdh_ereignis: „Wiederholung“),
  -- ausgenommen Mischkarten ohne gültige Ausgabe (schule.kein_wdh). Wiederholung A–E = wdh_stufe 0–4 zum Zeitpunkt der Antwort.
  if (new.richtig <= old.richtig and new.falsch <= old.falsch) or not old.sitzt then return new; end if;
  if schule.wd_regel('wdh_fragen_zaehlen', 1) <> 1 then return new; end if;
  if coalesce(current_setting('schule.kein_wdh', true), '') = '1' then return new; end if;
  if old.wdh_stufe is null or old.wdh_stufe not between 0 and 4 then return new; end if;
  begin
    if not coalesce(schule.karte_faellig(old), false) then return new; end if;
    v_b := chr(65 + old.wdh_stufe);
    v_art := case when new.falsch > old.falsch then 'falsch'
                  when coalesce(nullif(current_setting('schule.antwort_hilfe', true), ''), '0')::int > 0 then 'tipp' else 'richtig' end;
    v_alt := coalesce(new.wdh_fragen, '{}'::jsonb);
    new.wdh_fragen := jsonb_set(v_alt, array[v_b], coalesce(v_alt->v_b, '{}'::jsonb)
                                 || jsonb_build_object(v_art, coalesce((v_alt->v_b->>v_art)::int, 0) + 1), true);
  exception when others then
    null;   -- ein Fehler im Zähler darf keine Antwort verhindern
  end;
  return new;
end
"""
KOPF_ZAEHLER = "create or replace function schule.karte_wdh_zaehler()\n returns trigger\n language plpgsql\n set search_path to ''\n"
REGELN = (('wdh_rueckfall', 0, 'WDH-R2: 0 = nach dem ersten Fehler in einer Wiederholung bleibt die Stufe, dieselbe Wiederholung kommt am nächsten Lerntag noch einmal (Standard); '
                               '1 = alte Regel: die Stufe sinkt um eins. Der zweite Fehler in Folge öffnet die Etappe in beiden Fällen'),
          ('wdh_fragen_zaehlen', 1, 'WDH-R2: 1 = Fragen je Wiederholung A–E in karte_stand.wdh_fragen mitzählen (Standard), 0 = nicht zählen'))
STUFE_B = None


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def sq(s):
    return "'" + str(s).replace("'", "''") + "'"


def staende():
    a = NB2.karte_buchen_neu()
    b = a.replace(S3.ANKER, S3.NEU)
    assert a.count(ANKER) == 1 and a.count(S3.ANKER) == 1 and NEU not in a
    return {'alt': [md5(a), md5(b)], 'neu': [md5(a.replace(ANKER, NEU)), md5(b.replace(ANKER, NEU))]}


def zahl(ausdruck, text):
    return f"((length({ausdruck}) - length(replace({ausdruck}, {sq(text)}, ''))) / {len(text)})"


SELBSTTEST = r"""
  -- Selbsttest am Testkind in einer Untertransaktion – am Ende zurückgerollt (nichts bleibt). Echte Funktionen: karte_buchen, Trigger karte_wdh_ereignis/karte_wdh_zaehler.
  select l.id into v_l from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1;
  select a.id, a.einheit_id, a.variante_gruppe into v_a, v_e, v_lz from schule.aufgabe a
   where a.pool = 'uebung' and schule.aufgabe_zaehlt(a) and not exists (select 1 from schule.karte_stand k where k.lernender_id = v_l and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe)
   order by a.id limit 1;
  if v_l is null or v_a is null then v_nicht := v_nicht || text 'Selbsttest (kein Testkind oder keine Übungsaufgabe)';
  else
    begin
      -- Weg A: Regel neu (wdh_rueckfall 0). Karte Stufe 2 (= Wiederholung C), fällig.
      update schule.regel set wert = '0'::jsonb where schluessel = 'wdh_rueckfall';
      update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_fragen_zaehlen';
      insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, wdh_ab, wdh_lerntage, faellig_am, wdh_erlass)
      values (v_l, v_e, v_lz, true, now() - interval '20 days', 2, now() - interval '3 days', 1, now() - interval '2 days', '{"vor_wd6": true}'::jsonb);
      perform schule.karte_buchen(v_l, v_a, false, 0::smallint, now());
      select * into v_k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      if not v_k.sitzt or v_k.wdh_stufe <> 2 or v_k.wdh_fehler <> 1 or v_k.wdh_lerntage <> 1 or v_k.faellig_am <= now() or schule.karte_faellig(v_k)
         or v_k.wdh_fragen is distinct from '{"C": {"falsch": 1}}'::jsonb then raise exception 'WR2_FALSCH|erster Fehler %', to_jsonb(v_k); end if;
      -- am nächsten Lerntag: richtig -> dieselbe Wiederholung bestanden (Stufe 3), Zähler C richtig 1
      update schule.karte_stand set wdh_ab = now() - interval '3 days', faellig_am = now() - interval '2 days' where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      perform schule.karte_buchen(v_l, v_a, true, 0::smallint, now());
      select * into v_k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      if v_k.wdh_stufe <> 3 or v_k.wdh_fehler <> 0 or v_k.wdh_lerntage <> 14 or v_k.wdh_fragen is distinct from '{"C": {"falsch": 1, "richtig": 1}}'::jsonb then
        raise exception 'WR2_FALSCH|Wiederholung nach Fehler %', to_jsonb(v_k); end if;
      -- Tipp zählt getrennt (Wiederholung D, Stufe 3 fällig machen)
      update schule.karte_stand set wdh_lerntage = 1, wdh_ab = now() - interval '9 days', faellig_am = now() - interval '2 days' where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      perform set_config('schule.antwort_hilfe', '1', true);
      perform schule.karte_buchen(v_l, v_a, true, 1::smallint, now());
      perform set_config('schule.antwort_hilfe', '0', true);
      select * into v_k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      if v_k.wdh_stufe <> 3 or (v_k.wdh_fragen->'D'->>'tipp') is distinct from '1' then raise exception 'WR2_FALSCH|Tipp %', to_jsonb(v_k); end if;
      -- zwei Fehler in Folge: die Etappe wird geöffnet (unverändert), Zähler läuft weiter (Wiederholung D)
      update schule.karte_stand set wdh_lerntage = 1, wdh_ab = now() - interval '9 days', faellig_am = now() - interval '2 days', wdh_fehler = 0 where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      perform schule.karte_buchen(v_l, v_a, false, 0::smallint, now());
      update schule.karte_stand set wdh_ab = now() - interval '3 days', faellig_am = now() - interval '2 days' where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      perform schule.karte_buchen(v_l, v_a, false, 0::smallint, now());
      select * into v_k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      if v_k.sitzt or v_k.wdh_stufe <> 0 or (v_k.wdh_fragen->'D'->>'falsch') is distinct from '2' then raise exception 'WR2_FALSCH|zweiter Fehler %', to_jsonb(v_k); end if;
      -- Weg B: Regel alt (wdh_rueckfall 1): Stufe sinkt um eins
      update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_rueckfall';
      update schule.karte_stand set sitzt = true, sitzt_am = now() - interval '20 days', wdh_stufe = 2, wdh_fehler = 0, wdh_ab = now() - interval '3 days', wdh_lerntage = 1,
             faellig_am = now() - interval '2 days', wdh_erlass = '{"vor_wd6": true}'::jsonb where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      perform schule.karte_buchen(v_l, v_a, false, 0::smallint, now());
      select * into v_k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      if v_k.wdh_stufe <> 1 or v_k.wdh_fehler <> 1 then raise exception 'WR2_FALSCH|alte Regel %', to_jsonb(v_k); end if;
      -- Zähler aus: nichts gezählt, sonst alles gleich
      update schule.regel set wert = '0'::jsonb where schluessel = 'wdh_fragen_zaehlen';
      v_vorz := v_k.wdh_fragen;
      update schule.karte_stand set wdh_ab = now() - interval '3 days', faellig_am = now() - interval '2 days' where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      perform schule.karte_buchen(v_l, v_a, true, 0::smallint, now());
      select * into v_k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      if v_k.wdh_fragen is distinct from v_vorz then raise exception 'WR2_FALSCH|Zähler aus %', to_jsonb(v_k); end if;
      raise exception 'WR2_OK';
    exception when others then
      if sqlerrm like 'WR2_FALSCH|%' then raise exception 'WDH-R2 ABBRUCH – nichts geändert: Selbsttest %', sqlerrm;
      elsif sqlerrm <> 'WR2_OK' then v_nicht := v_nicht || ('Selbsttest: ' || left(sqlerrm, 160)); end if;
    end;
  end if;
"""


def paket(probe):
    st = staende()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    alt_in = ', '.join(sq(x) for x in st['alt'])
    neu_in = ', '.join(sq(x) for x in st['neu'])
    z_src = ZAEHLER_SRC
    assert '$wr2x$' not in z_src and '$function$' not in z_src and NEU.count('$') == 0
    regeln = ', '.join(f"({sq(k)}, {sq(str(w))}::jsonb, {sq(h)})" for k, w, h in REGELN)
    s = f"""-- WDH-R2 (ENTWURF, nicht eingespielt) – kein Rückfall in der Wiederholung, Zähler je Wiederholung A–E, Schalter ({titel}).
-- Erzeugt von tools/tests/wdh_r2_einspielen.py – nicht von Hand ändern. Test: tools/tests/wdh_r2_test.py. Beschreibung: inhalte/plan/wdh-r2-beschreibung.md.
-- 1. {KB}: GENAU EINE Stelle (Fehlerzweig der Wiederholung): die Stufe sinkt nur noch, wenn die Regel wdh_rueckfall = 1 ist (alte Regel). Standard 0: Stufe bleibt,
--    wdh_fehler 1, wdh_ab / wdh_lerntage 1 / faellig_am +1 Tag wie bisher. Zweiter Fehler in Folge: unverändert (Etappe wird geöffnet).
--    Bindung: prosrc-md5 vorher {st['alt'][0]} (NB-S2) oder {st['alt'][1]} (NB-S2 + STUFE3-REGEL); nachher {st['neu'][0]} bzw. {st['neu'][1]}; sonst Abbruch.
-- 2. Neu: Spalte schule.karte_stand.wdh_fragen jsonb not null default '{{}}', Funktion + Trigger karte_wdh_zaehler (BEFORE UPDATE, nach karte_wdh_ereignis), zählt Antworten auf
--    fällige gelandete Etappen je Wiederholung A–E (richtig / falsch / tipp). Keine bestehende Funktion liest die Spalte. Neue Regeln wdh_rueckfall (0), wdh_fragen_zaehlen (1).
-- 3. Alle übrigen Funktionen bleiben unverändert. Vorher/Nachher: alle Karten aller Kinder (ohne wdh_fragen) und Sterne gleich. Selbsttest am Testkind (Untertransaktion, zurückgerollt).
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s (ALTER TABLE / CREATE TRIGGER brauchen kurz eine Tabellensperre: möglichst, wenn niemand übt).
do $wr2$
declare
  fehler text[] := '{{}}'; d text; v_def text; v_kurz text := ''; z_kb text; z_sp text; z_fn text; z_tr text; v_vor jsonb; v_nach jsonb; v_st_vor jsonb; n_k int; r record;
  v_nicht text[] := '{{}}'; v_l bigint; v_a bigint; v_e bigint; v_lz text; v_k schule.karte_stand; v_vorz jsonb; v_eig_vor text; v_kb_eig text;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regprocedure({sq(KB)}) is null or to_regprocedure('schule.karte_faellig(schule.karte_stand)') is null or to_regprocedure('schule.karte_wdh_ereignis()') is null
     or to_regprocedure('schule.wd_regel(text, integer)') is null or to_regclass('schule.regel') is null then
    raise exception 'WDH-R2 ABBRUCH – nichts geändert: Voraussetzungen fehlen (karte_buchen, karte_faellig, karte_wdh_ereignis, wd_regel, regel)'; end if;
  -- Weiche karte_buchen: alt (Stelle genau einmal, bekannter Stand) / neu (Marke genau einmal, Zurückersetzen ergibt bekannten Stand) / sonst
  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure({sq(KB)}));
  z_kb := case when {zahl('d', ANKER)} = 1 and {zahl('d', NEU)} = 0 and md5(d) in ({alt_in}) then 'alt'
               when {zahl('d', ANKER)} = 0 and {zahl('d', NEU)} = 1 and md5(replace(d, {sq(NEU)}, {sq(ANKER)})) in ({alt_in}) then 'neu' else 'sonst' end;
  if z_kb = 'sonst' then fehler := fehler || format('karte_buchen nicht im geprüften Stand (md5 %s; erwartet {st['alt'][0]} oder {st['alt'][1]}, bzw. schon eingespielt)', md5(d)); end if;
  -- Spalte, Funktion, Trigger
  z_sp := case when not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'karte_stand' and c.column_name = 'wdh_fragen') then 'alt'
               when exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'karte_stand' and c.column_name = 'wdh_fragen'
                             and c.data_type = 'jsonb' and c.is_nullable = 'NO') then 'neu' else 'sonst' end;
  if z_sp = 'sonst' then fehler := fehler || text 'karte_stand.wdh_fragen vorhanden, aber anders gebaut'; end if;
  z_fn := case when to_regprocedure({sq(FN_ZAEHLER)}) is null then 'alt'
               when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(FN_ZAEHLER)})) = {sq(md5(ZAEHLER_SRC))} then 'neu' else 'sonst' end;
  if z_fn = 'sonst' then fehler := fehler || text 'karte_wdh_zaehler vorhanden, aber nicht im geprüften Stand'; end if;
  z_tr := case when not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and t.tgname = 'karte_wdh_zaehler') then 'alt'
               when exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and t.tgname = 'karte_wdh_zaehler' and not t.tgisinternal
                             and t.tgfoid = to_regprocedure({sq(FN_ZAEHLER)}) and (t.tgtype & 2) <> 0 and (t.tgtype & 16) <> 0 and (t.tgtype & 1) <> 0) then 'neu' else 'sonst' end;
  if z_tr = 'sonst' then fehler := fehler || text 'Trigger karte_wdh_zaehler vorhanden, aber anders gebaut'; end if;
  -- Trigger-Reihenfolge: karte_wdh_ereignis muss VOR dem Zähler laufen (Namensreihenfolge), und kein anderer BEFORE-UPDATE-Trigger dazwischen/danach, der Antworten umdeutet
  if exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and not t.tgisinternal and (t.tgtype & 2) <> 0 and (t.tgtype & 16) <> 0
               and t.tgname > 'karte_wdh_ereignis' and t.tgname <> 'karte_wdh_zaehler') then
    fehler := fehler || text 'ein anderer BEFORE-UPDATE-Trigger auf karte_stand läuft nach karte_wdh_ereignis'; end if;
  -- Regeln: fehlen -> anlegen; vorhanden -> gültig (ganze Zahl 0/1)
  for r in select g.k, x.wert from (values ('wdh_rueckfall'), ('wdh_fragen_zaehlen')) g(k) join schule.regel x on x.schluessel = g.k loop
    if jsonb_typeof(r.wert) is distinct from 'number' or (r.wert #>> '{{}}') not in ('0', '1') then fehler := fehler || format('Regel %s hat einen ungültigen Wert %s (erlaubt 0 oder 1)', r.k, r.wert); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'WDH-R2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- vorher: alle Karten aller Kinder, Sterne, alle übrigen Funktionen (außer den geänderten)
  v_vor := (select coalesce(jsonb_object_agg(k2.lernender_id || '/' || k2.einheit_id || '/' || k2.lernziel, to_jsonb(k2) - 'wdh_fragen'), '{{}}'::jsonb) from schule.karte_stand k2);
  v_st_vor := (select coalesce(jsonb_object_agg(s.lernender_id::text, jsonb_build_array(s.n, s.m)), '{{}}'::jsonb) from (select lernender_id, count(*) n, sum(menge) m from schule.sterne group by 1) s);
  v_eig_vor := (select md5(string_agg(p.oid::regprocedure::text || md5(p.prosrc) || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, ''), '|' order by p.oid::regprocedure::text collate "C"))
                  from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname in ('schule', 'api') and p.oid <> to_regprocedure({sq(KB)}) and p.oid <> coalesce(to_regprocedure({sq(FN_ZAEHLER)}), 0::oid));
  v_kb_eig := (select p.prosecdef::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') || p.provolatile::text || pg_get_function_result(p.oid) from pg_proc p where p.oid = to_regprocedure({sq(KB)}));
  if z_kb = 'neu' and z_sp = 'neu' and z_fn = 'neu' and z_tr = 'neu' then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    if z_sp = 'alt' then execute $wr2x$alter table schule.karte_stand add column wdh_fragen jsonb not null default '{{}}'::jsonb$wr2x$; end if;
    execute $wr2x$comment on column schule.karte_stand.wdh_fragen is 'WDH-R2: Fragen je Wiederholung A–E (wdh_stufe 0–4 bei der Antwort), nur Antworten auf fällige Etappen: {{"A": {{"richtig": n, "falsch": n, "tipp": n}}}}; wird nie zurückgesetzt, nur gelesen von der Anzeige'$wr2x$;
    if z_fn = 'alt' then execute $wr2x${KOPF_ZAEHLER}as $function${ZAEHLER_SRC}$function$
$wr2x$; end if;
    execute $wr2x$comment on function {FN_ZAEHLER} is 'WDH-R2: zählt Antworten auf fällige Wiederholungen je Wiederholung A–E in karte_stand.wdh_fragen (rein zusätzlich)'$wr2x$;
    if z_tr = 'alt' then execute $wr2x$create trigger karte_wdh_zaehler before update on schule.karte_stand for each row execute function schule.karte_wdh_zaehler()$wr2x$; end if;
    insert into schule.regel (schluessel, wert, hinweis) values {regeln} on conflict (schluessel) do nothing;
    if z_kb = 'alt' then
      v_def := pg_get_functiondef(to_regprocedure({sq(KB)}));
      if {zahl('v_def', ANKER)} <> 1 then raise exception 'WDH-R2 ABBRUCH – nichts geändert: Stelle in karte_buchen nicht genau einmal'; end if;
      execute replace(v_def, {sq(ANKER)}, {sq(NEU)});
    end if;
    v_kurz := 'eingespielt';
  end if;
  -- Selbstprüfung
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KB)})) not in ({neu_in})
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(FN_ZAEHLER)})) is distinct from {sq(md5(ZAEHLER_SRC))}
     or not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and t.tgname = 'karte_wdh_zaehler' and t.tgenabled = 'O')
     or (select count(*) from schule.regel where schluessel in ('wdh_rueckfall', 'wdh_fragen_zaehlen')) <> 2 then
    raise exception 'WDH-R2 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  if (select p.prosecdef::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') || p.provolatile::text || pg_get_function_result(p.oid) from pg_proc p where p.oid = to_regprocedure({sq(KB)})) is distinct from v_kb_eig then
    raise exception 'WDH-R2 ABBRUCH – nichts geändert: Eigenschaften von karte_buchen verändert'; end if;
  v_nach := (select coalesce(jsonb_object_agg(k2.lernender_id || '/' || k2.einheit_id || '/' || k2.lernziel, to_jsonb(k2) - 'wdh_fragen'), '{{}}'::jsonb) from schule.karte_stand k2);
  if v_nach is distinct from v_vor then raise exception 'WDH-R2 ABBRUCH – nichts geändert: Karten verändert'; end if;
  if exists (select 1 from schule.karte_stand k2 where k2.wdh_fragen is distinct from '{{}}'::jsonb) and v_kurz = 'eingespielt' then raise exception 'WDH-R2 ABBRUCH – nichts geändert: wdh_fragen nicht leer'; end if;
  if (select coalesce(jsonb_object_agg(s.lernender_id::text, jsonb_build_array(s.n, s.m)), '{{}}'::jsonb) from (select lernender_id, count(*) n, sum(menge) m from schule.sterne group by 1) s) is distinct from v_st_vor then
    raise exception 'WDH-R2 ABBRUCH – nichts geändert: Sterne verändert'; end if;
  if (select md5(string_agg(p.oid::regprocedure::text || md5(p.prosrc) || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, ''), '|' order by p.oid::regprocedure::text collate "C"))
        from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname in ('schule', 'api') and p.oid <> to_regprocedure({sq(KB)}) and p.oid <> to_regprocedure({sq(FN_ZAEHLER)})) is distinct from v_eig_vor then
    raise exception 'WDH-R2 ABBRUCH – nichts geändert: eine andere Funktion hat sich geändert'; end if;
  select count(*) into n_k from schule.karte_stand;
{SELBSTTEST}  if cardinality(v_nicht) > 0 then raise exception 'WDH-R2 ABBRUCH – nichts geändert: %', array_to_string(v_nicht, '; '); end if;
  v_kurz := format('%s; karte_buchen %s -> neu; %s Karten und alle Sterne gleich, übrige Funktionen gleich; wdh_rueckfall=%s, wdh_fragen_zaehlen=%s; Selbsttest Testkind bestanden (Regel neu, alte Regel, Tipp, 2. Fehler, Zähler an/aus)',
                   v_kurz, z_kb, n_k, schule.wd_regel('wdh_rueckfall', 0), schule.wd_regel('wdh_fragen_zaehlen', 1));
"""
    if probe:
        s += "  raise exception '%', left(format('WDH-R2 PROBELAUF bestanden – %s – ALLES zurückgerollt', v_kurz), 1200);\n"
    else:
        s += "  raise notice 'WDH-R2 %', v_kurz;\n"
    return s + 'end $wr2$;\n'


def ruecknahme():
    return """-- WDH-R2 RÜCKNAHME der Regel OHNE Funktionswechsel: Schalter wdh_rueckfall = 1 (alte Regel: die Stufe sinkt nach dem ersten Fehler um eins).
-- Erzeugt von tools/tests/wdh_r2_einspielen.py. Bleibt (kein DROP): Spalte wdh_fragen, Funktion/Trigger karte_wdh_zaehler, die geänderte karte_buchen (mit Schalter).
-- Zähler stoppen: zusätzlich wdh_fragen_zaehlen = 0 (hier nicht gesetzt: die Zahlen sind harmlos und für die Anzeige nützlich).
-- Zweitlauf: nichts mehr zu tun. Eine do-Anweisung, lock_timeout 3 s.
do $wr2r$
declare v_alt text; n int;
begin
  perform set_config('lock_timeout', '3s', true);
  if not exists (select 1 from schule.regel where schluessel = 'wdh_rueckfall') then raise exception 'WDH-R2 RÜCKNAHME ABBRUCH – nichts geändert: WDH-R2 ist nicht eingespielt (Regel fehlt)'; end if;
  v_alt := (select wert #>> '{}' from schule.regel where schluessel = 'wdh_rueckfall');
  update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_rueckfall' and wert is distinct from '1'::jsonb;
  get diagnostics n = row_count;
  raise notice 'WDH-R2 RÜCKNAHME wdh_rueckfall % -> 1 (%): neue Fehler senken die Stufe wieder um eins', v_alt, case when n = 0 then 'war schon zurückgenommen' else 'gesetzt' end;
end $wr2r$;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'wdh_r2_einspielen.sql': e, AUS / 'wdh_r2_probe.sql': paket(True), AUS / 'wdh_r2_ruecknahme.sql': ruecknahme()}


def main():
    pruefen = '--pruefen' in sys.argv
    falsch = 0
    for pfad, inhalt in dateien().items():
        if pruefen:
            if not pfad.exists() or pfad.read_text(encoding='utf-8') != inhalt:
                print(f'nicht auf dem Stand: {pfad.relative_to(WURZEL)}', file=sys.stderr); falsch += 1
        else:
            pfad.write_text(inhalt, encoding='utf-8')
            print(f'{pfad.relative_to(WURZEL)}  {len(inhalt.encode())} Bytes  md5 {md5(inhalt)}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
