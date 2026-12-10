"""EINST-WDH2 – „Fehler in Folge, bis eine gelandete Etappe wieder offen wird“ einstellbar (2 bis 4; heute fest 2).

Belegt live am 9.12.2026: die Schwelle steckte FEST in schule.karte_buchen (`if k.wdh_fehler >= 1 then` -> wieder offen; sonst `k.wdh_fehler := 1`). wdh_fehler ist ein Zähler (smallint,
0 = keine Fehler in Folge); jede richtige Antwort setzt ihn auf 0. Dieses Paket
  1. legt die Regel wdh_fehler_bis_offen (Standard 2) in schule.regel und in schule.regel_katalog an (Wiederholungsstufen, 2..4, Schritt 1, Stufe 1, schreibbar),
  2. ersetzt schule.karte_buchen so, dass die Schwelle aus schule.wd_regel('wdh_fehler_bis_offen', 2) kommt (zwei Stellen; bei 2 byte-gleiches Verhalten, im Test belegt),
  3. passt den Satz „beim zweiten Fehler in Folge“ in der Erklärung der Regel wdh_rueckfall an (nur diese Textstelle, Revision + 1).
Rücknahme: karte_buchen und der Satz bei wdh_rueckfall im alten Text; die neue Katalogzeile wird abgeschaltet (nicht gelöscht), schule.regel bleibt.
Erzeugt  supabase/migrations/20270110_einst_wdh2.sql = tools/tests/aus/einst_wdh2_einspielen.sql | einst_wdh2_probe.sql (= Einspielen mit v_probe = true) | einst_wdh2_ruecknahme.sql
Aufruf: python3 -I tools/tests/einst_wdh2_einspielen.py [--pruefen]
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import einst_erlass_einspielen as EE  # noqa: E402  (nur die zwei Fingerabdrücke der Erlass-Zeilen)

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20270110_einst_wdh2.sql'
KEY, RF = 'wdh_fehler_bis_offen', 'wdh_rueckfall'
KB = 'schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'
KB_KOPF = ("schule.karte_buchen(p_l bigint, p_aufgabe bigint, p_richtig boolean, p_hilfe smallint, p_zeit timestamp with time zone)\n"
           " returns void language plpgsql set search_path to ''")
KB_ALT_MD5 = '0c3226bf108a394158edb286a86e6fe6'     # live 9.12.2026
RF_LIVE_MD5 = '59d379bdb8ade83d7370f5201d230608'    # wdh_rueckfall live (to_jsonb - revision - geaendert_am)
BIND = {'schule.einst_berechtigt(text)': '0e88595d0336305a8429e4b7c84dbfd5',
        'schule.einst_regel_geaendert()': '6a5f10cd9d5cdd43f068fea30ad622b9',
        'schule.einst_lesen()': '5f28b5757c2c35c5814626710917db4a',
        'schule.einst_setzen(bigint, text, jsonb)': '63e29f2396333868e9c554d7776b6a6c',
        'api.schule_einstellungen_lesen(text, jsonb)': 'c9e3ebd4024e185a33644f2a46e32aa0',
        'api.schule_einstellungen_setzen(text, jsonb)': 'eeac2ad25bbfc1a84cf1955d135e498a',
        'schule.einst_wert_fehler(schule.regel_katalog, jsonb)': 'd51b40cb54023d2cc4f05e4fa0297885',
        'schule.wd_regel(text, integer)': 'b2e045da0269f7c06d0c89e96fea1dcf'}

KB_ALT = (WURZEL / 'tools/tests/einst_wdh2_karte_buchen_alt.prosrc.txt').read_text(encoding='utf-8')
A1 = "      if k.wdh_fehler >= 1 then -- zwei Fehler in der fälligen Wiederholung: wieder offen (H1: überall), Belege bleiben, es fehlen 3 in Folge\n"
N1 = ("      if k.wdh_fehler + 1 >= schule.wd_regel('wdh_fehler_bis_offen', 2) then -- WDH2: so viele Fehler in Folge (Standard 2) in der Wiederholung: wieder offen (H1: überall), "
      "Belege bleiben, es fehlen 3 in Folge\n")
A2 = "        k.wdh_fehler := 1; if schule.wd_regel('wdh_rueckfall', 0) = 1 then"
N2 = "        k.wdh_fehler := k.wdh_fehler + 1; if schule.wd_regel('wdh_rueckfall', 0) = 1 then"
assert KB_ALT.count(A1) == 1 and KB_ALT.count(A2) == 1
KB_NEU = KB_ALT.replace(A1, N1).replace(A2, N2)


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


assert md5(KB_ALT) == KB_ALT_MD5, 'alter Text = live'
KB_NEU_MD5 = md5(KB_NEU)
assert '$kb$' not in KB_ALT + KB_NEU

RF_ERKL_ALT = ('Wert 0 = Aus (heute): Wird eine Wiederholung falsch beantwortet, bleibt die Etappe auf derselben Wiederholung (A–E) und kommt am nächsten Lerntag noch einmal. '
               'Wert 1 = An: Die Etappe fällt eine Wiederholung zurück (z. B. von C auf B) – so war es bis zum 5.12.2026. In beiden Fällen geht die Etappe beim zweiten Fehler in Folge wieder auf.')
_SATZ_ALT = 'In beiden Fällen geht die Etappe beim zweiten Fehler in Folge wieder auf.'
_SATZ_NEU = 'In beiden Fällen geht die Etappe wieder auf, sobald so viele Fehler in Folge gemacht wurden, wie unter „Fehler in Folge, bis eine Etappe wieder offen wird“ eingestellt ist (heute 2).'
RF_ERKL_NEU = RF_ERKL_ALT.replace(_SATZ_ALT, _SATZ_NEU)
assert RF_ERKL_NEU != RF_ERKL_ALT
RF_INFO = {'titel': 'Falsche Wiederholung: eine Wiederholung zurück', 'einheit': '', 'erklaerung': RF_ERKL_ALT,
           'risiko_grund': 'ändert für alle Kinder, wie streng eine falsche Wiederholung gewertet wird (nur neue Antworten, nichts geht verloren)', 'heutiger_wert': 0, 'repo_standard': 0,
           'anmerkung': 'JSON-Zahl 0 oder 1 (nicht true/false, nicht 1.0): schule.wd_regel liest den Wert mit ::int.',
           'wirkung_hinweis': 'Gilt ab der nächsten Antwort, nicht rückwirkend: bereits gebuchte Wiederholungen bleiben, wie sie sind.', 'bereich_geschaetzt': False}
RF_ROW = {'schluessel': RF, 'gruppe': 'wiederholung', 'untergruppe': 'Wiederholungsstufen', 'einstellbar': 'ja', 'stufe': 1, 'block': None, 'typ': 'zahl', 'json_typ': None,
          'min': 0, 'max': 1, 'schritt': 1, 'standard': 0, 'aus_wert': None, 'hat_aus': False, 'risiko': 'mittel', 'wirkung_ab': 'sofort', 'bedingungen': [], 'info': RF_INFO, 'schreibbar': True}
RF_NEU_ROW = dict(RF_ROW, info=dict(RF_INFO, erklaerung=RF_ERKL_NEU))

INFO = {'titel': 'Fehler in Folge, bis eine Etappe wieder offen wird', 'einheit': 'Fehler',
        'erklaerung': 'Wie viele falsche Antworten in Folge in der Wiederholung nötig sind, bis eine gelandete Etappe wieder offen wird; das Kind muss sie dann neu landen (eigene Lösungen bleiben, '
                      'es braucht wieder 3 richtige in Folge). 2 = heute: Beim ersten Fehler kommt die Etappe am nächsten Lerntag wieder, beim zweiten wird sie offen. Bei 3 oder 4 darf sie öfter '
                      'danebenliegen. Eine richtige Antwort setzt die Zählung auf null; richtig mit Tipp zählt bei einer fälligen Wiederholung nicht (Zähler bleibt, die Etappe kommt am nächsten Lerntag wieder). Fehler beim Üben und im Check-in zählen; Fehler im Flugtest und bei Mischkarten zählen hier nicht. '
                      'Ist „Falsche Wiederholung: eine Wiederholung zurück“ an, fällt die Etappe bei jedem Fehler vor dem Offenwerden eine Wiederholung zurück.',
        'risiko_grund': 'Mit einem höheren Wert bleiben unsichere Etappen länger „gelandet“, ohne neu geübt zu werden.', 'heutiger_wert': 2, 'repo_standard': 2,
        'anmerkung': 'Bereich 2 bis 4. Die 1 gibt es nicht (jeder erste Fehler würde die Etappe öffnen, „eine Wiederholung zurück“ hätte keine Wirkung); „nie“ gibt es nicht.',
        'wirkung_hinweis': 'Gilt ab der nächsten Antwort. Etappen mit schon einem oder mehreren Fehlern in Folge zählen mit ihrem Stand weiter (bei niedrigerem Wert kann der nächste Fehler sie '
                           'sofort öffnen). Schon wieder offene Etappen bleiben offen.', 'bereich_geschaetzt': False}
ROW = {'schluessel': KEY, 'gruppe': 'wiederholung', 'untergruppe': 'Wiederholungsstufen', 'einstellbar': 'ja', 'stufe': 1, 'block': None, 'typ': 'zahl', 'json_typ': None,
       'min': 2, 'max': 4, 'schritt': 1, 'standard': 2, 'aus_wert': None, 'hat_aus': False, 'risiko': 'mittel', 'wirkung_ab': 'sofort', 'bedingungen': [], 'info': INFO, 'schreibbar': True}


def pgj(v):
    if isinstance(v, dict):
        return '{' + ', '.join(json.dumps(k, ensure_ascii=False) + ': ' + pgj(v[k]) for k in sorted(v, key=lambda s: (len(s.encode()), s.encode()))) + '}'
    if isinstance(v, list):
        return '[' + ', '.join(pgj(x) for x in v) + ']'
    return json.dumps(v, ensure_ascii=False)


assert md5(pgj(RF_ROW)) == RF_LIVE_MD5, 'wdh_rueckfall wie live'
M_ROW, M_RF_NEU = md5(pgj(ROW)), md5(pgj(RF_NEU_ROW))


def sq(s):
    return "'" + str(s).replace("'", "''") + "'"


def jl(v):
    return sq(json.dumps(v, ensure_ascii=False)) + '::jsonb'


def zeile_sql():
    r = ROW
    return ('(' + ', '.join([sq(KEY), sq(r['gruppe']), sq(r['untergruppe']), sq(r['einstellbar']), '1::smallint', 'null', sq(r['typ']), 'null', jl(r['min']), jl(r['max']), jl(r['schritt']),
                             jl(r['standard']), 'null', 'false', sq(r['risiko']), sq(r['wirkung_ab']), "'[]'::jsonb", jl(r['info']), 'true']) + ')')


ROWX = "(to_jsonb(c) - 'revision' - 'geaendert_am')::text"
ABFRAGE = ("select coalesce((select md5(" + ROWX + ") from schule.regel_katalog c where c.schluessel = '" + KEY + "'), '-'), "
           "(select md5(" + ROWX + ") from schule.regel_katalog c where c.schluessel = '" + RF + "'), "
           "(select md5(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate \"C\")) from schule.regel_katalog c where c.schluessel not in ('" + KEY + "', '" + RF + "')), "
           "(select md5(string_agg(to_jsonb(x)::text, '|' order by x.schluessel collate \"C\")) from schule.regel x where x.schluessel <> '" + KEY + "'), "
           "(select md5(string_agg(p.oid::regprocedure::text || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') "
           "|| p.prolang::text || p.prorettype::text || p.proargtypes::text || case when p.oid = to_regprocedure('" + KB + "') then '' else md5(p.prosrc) end, chr(10) "
           "order by p.oid::regprocedure::text collate \"C\")) from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace)), "
           "(select md5(string_agg(" + ROWX + ", '|' order by c.schluessel collate \"C\")) from schule.regel_katalog c where c.schluessel in ('wdh_erlass_direkt', 'wdh_erlass_sauber'))").replace("'", "''")
ZUST = ("(case when v_k = '-' and v_r = '{RFA}' and v_f = 'alt' then 'A' "
        "when v_k = '{ROW}' and v_r = '{RFN}' and v_f = 'neu' then 'C' else 'X' end)")


def zust():
    return ZUST.replace('{RFA}', RF_LIVE_MD5).replace('{ROW}', M_ROW).replace('{RFN}', M_RF_NEU)


def paket(probe):
    bind = ',\n    '.join(f"({sq(f)}, {sq(m)})" for f, m in BIND.items())
    return f"""-- EINST-WDH2 (9.12.2026): „Fehler in Folge, bis eine Etappe wieder offen wird“ einstellbar (2 bis 4; heute 2). Probelauf = diese Datei mit v_probe = true (rollt alles zurück).
-- Erzeugt von tools/tests/einst_wdh2_einspielen.py. Die Schwelle war fest in schule.karte_buchen (wdh_fehler >= 1). Ändert: karte_buchen ({KB_ALT_MD5} -> {KB_NEU_MD5}, zwei Stellen; bei Wert 2
-- gleiches Verhalten), neue Regel {KEY} (schule.regel 2 + Katalogzeile), Erklärung von {RF} (ein Satz, Revision + 1).
-- Zustände: A = wie live bzw. nach Rücknahme | C = eingespielt; Erlass-Zeilen {EE.LIVE_MD5} (ERLASS nicht eingespielt) oder {EE.NEU_MD5} (eingespielt), sonst Abbruch „nichts geändert“.
-- Reihenfolge: ERLASS zuerst. Katalogzählung RELATIV (n/m -> n+1/m+1; Rücknahme n-1/m-1); exakt gebunden: karte_buchen, 8 Funktionen, Trigger, wdh_rueckfall, Erlass-Zeilen (2 Zustände); Rest-md5 (andere Zeilen, schule.regel, andere Funktionen) vorher = nachher. Nicht erkannt: fremde zusätzliche Katalogzeilen vor dem Einspielen. Die starren ERLASS-Dateien lehnen bei eingespieltem WDH2 ab – erst WDH2 zurück.
-- Selbstprüfung: Rest unverändert, Attribute von karte_buchen gleich; einst_setzen im Savepoint: 2, 3, 4 angenommen, 1, 5, 2.5, 3.0, Text, null abgelehnt (zurückgesetzt).
do $ew$
declare
  v_probe boolean := {'true' if probe else 'false'};   -- true = Probelauf: am Ende ALLES zurückrollen
  k constant text := '{KEY}'; r record; q record; fehler text[] := '{{}}'; v_f text; v_z text; v_y jsonb; v_m text; v_e text := ''; v_n int; v_w text; v_i int; v_j int; v_o text;
  v_k text; v_r text; v_c text; v_x text; v_p text; v_el text; w_k text; w_r text; w_c text; w_x text; w_p text; w_el text; v_ne int; v_n0 int; v_s0 int; v_q constant text := '{ABFRAGE}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null or to_regclass('schule.regel_schreibauftrag') is null then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: EINST-S1 ist nicht eingespielt'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    {bind}) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  v_f := (select case md5(p.prosrc) when '{KB_ALT_MD5}' then 'alt' when '{KB_NEU_MD5}' then 'neu' else 'fremd' end from pg_proc p where p.oid = to_regprocedure('{KB}'));
  if v_f is distinct from 'alt' and v_f is distinct from 'neu' then fehler := fehler || text 'schule.karte_buchen weder im geprüften alten noch im neuen Stand'; end if;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()'))
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then fehler := fehler || text 'Trigger nicht wie erwartet'; end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));   -- gleiche Sperre wie die Seite, dann Zeilen in fester Reihenfolge
  perform 1 from schule.regel x where x.schluessel in (k, '{RF}') order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel in (k, '{RF}') order by c.schluessel for update;
  execute v_q into v_k, v_r, v_c, v_x, v_p, v_el;
  v_z := {zust()}; v_ne := case v_el when '{EE.LIVE_MD5}' then 0 when '{EE.NEU_MD5}' then 2 end;
  if v_ne is null then raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: die zwei Erlass-Zeilen sind weder wie live noch wie von EINST-ERLASS'; end if;
  if v_z = 'X' then raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: Zustand weder A (wie live / nach Rücknahme) noch C (eingespielt): Funktion %, neue Katalogzeile %, wdh_rueckfall %', v_f, left(v_k, 6), left(v_r, 6); end if;
  v_w := (select x.wert #>> '{{}}' from schule.regel x where x.schluessel = k);
  if (v_z = 'C' and v_w is null) or (v_w is not null and v_w not in ('2', '3', '4')) or (v_w is not null and (select jsonb_typeof(x.wert) from schule.regel x where x.schluessel = k) <> 'number') then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: %: Wert fehlt oder ist keine Zahl 2 bis 4', k; end if;
  v_n0 := (select count(*) from schule.regel_katalog); v_s0 := (select count(*) from schule.regel_katalog where schreibbar);   -- relative Zählung
  v_i := (select c.revision from schule.regel_katalog c where c.schluessel = k); v_j := (select c.revision from schule.regel_katalog c where c.schluessel = '{RF}');
  -- ändern
  if v_z = 'A' then
    if v_w is null then insert into schule.regel (schluessel, wert, hinweis) values (k, '2'::jsonb, 'EINST-WDH2: Fehler in Folge, bis eine Etappe wieder offen wird'); end if;
    insert into schule.regel_katalog (schluessel, gruppe, untergruppe, einstellbar, stufe, block, typ, json_typ, min, max, schritt, standard, aus_wert, hat_aus, risiko, wirkung_ab, bedingungen, info, schreibbar)
    values {zeile_sql()};
  end if;
  if v_z <> 'C' then
    update schule.regel_katalog c set info = jsonb_set(c.info, '{{erklaerung}}', to_jsonb({sq(RF_ERKL_NEU)}::text)), revision = c.revision + 1 where c.schluessel = '{RF}';
    execute $kb${'create or replace function ' + KB_KOPF}
as $function$"""+KB_NEU+f"""$function$$kb$;
    v_m := 'Funktion ersetzt, Regel angelegt, Erklärung von {RF} angepasst';
  else v_m := 'schon eingespielt, nichts geändert'; end if;
  -- Selbstprüfung (Erst- und Zweitlauf)
  execute v_q into w_k, w_r, w_c, w_x, w_p, w_el;
  if w_k is distinct from '{M_ROW}' or w_r is distinct from '{M_RF_NEU}' or w_c is distinct from v_c or w_x is distinct from v_x or w_p is distinct from v_p or w_el is distinct from v_el
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('{KB}')) is distinct from '{KB_NEU_MD5}' then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: Selbstprüfung (Zeilen, andere Zeilen, schule.regel, andere Funktionen, Attribute, Text von karte_buchen) nicht bestanden'; end if;
  if (select c.revision from schule.regel_katalog c where c.schluessel = k) is distinct from (case v_z when 'A' then 0 else v_i end)
     or (select c.revision from schule.regel_katalog c where c.schluessel = '{RF}') is distinct from v_j + (case v_z when 'C' then 0 else 1 end) or (select count(*) from schule.regel_katalog) <> v_n0 + (case v_z when 'A' then 1 else 0 end)
     or (select count(*) from schule.regel_katalog where schreibbar) <> v_s0 + (case v_z when 'A' then 1 else 0 end) or schule.wd_regel(k, 9) <> (select (x.wert #>> '{{}}')::int from schule.regel x where x.schluessel = k) then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: Revision, Zeilenzahl oder Wert nicht wie erwartet'; end if;
  v_y := schule.einst_lesen();
  if (select count(*) from jsonb_array_elements(v_y->'regeln') e where e->>'schluessel' in (k, '{RF}') and (e->>'schreibbar')::boolean and e->>'typ' = 'zahl' and e->>'untergruppe' = 'Wiederholungsstufen'
        and jsonb_typeof(e->'wert') = 'number' and e->>'titel' is not null and e->>'erklaerung' is not null) <> 2 then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt die Einträge nicht wie erwartet'; end if;
  -- einst_setzen im Savepoint (zurückgesetzt)
  v_n := (select count(*) from schule.regel_protokoll) + (select count(*) from schule.regel_anfrage) + (select count(*) from schule.regel_schreibauftrag);
  begin
    for q in select * from (values (1, '2', ''), (2, '3', ''), (3, '4', ''), (4, '1', 'EINST_BEREICH'), (5, '5', 'EINST_BEREICH'), (6, '2.5', 'EINST_GANZZAHL'), (7, '3.0', 'EINST_GANZZAHL'),
                                    (8, '"3"', 'EINST_TYP'), (9, 'null', 'EINST_NULL_NICHT_ERLAUBT')) t(nr, w, c) loop
      v_o := (select x.wert::text from schule.regel x where x.schluessel = k);
      v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'wdh2-probe-' || q.nr, 'aenderungen', jsonb_build_array(
               jsonb_build_object('schluessel', k, 'wert', q.w::jsonb, 'revision', (select c.revision from schule.regel_katalog c where c.schluessel = k)))));
      if q.c = '' then
        if not coalesce((v_y->>'ok')::boolean, false) or (select x.wert::text from schule.regel x where x.schluessel = k) <> q.w then v_e := v_e || format('; %s nicht angenommen', q.w); end if;
      elsif coalesce((v_y->>'ok')::boolean, true) or v_y->'fehler'->0->>'code' is distinct from q.c or (select x.wert::text from schule.regel x where x.schluessel = k) <> v_o then
        v_e := v_e || format('; %s: %s statt %s', q.w, coalesce(v_y->'fehler'->0->>'code', 'angenommen'), q.c); end if;
    end loop;
    raise exception 'EE_ZURUECK';
  exception when others then
    if sqlerrm <> 'EE_ZURUECK' then raise; end if;
  end;
  execute v_q into w_k, w_r, w_c, w_x, w_p, w_el;
  if v_e <> '' or w_el is distinct from v_el or w_k is distinct from '{M_ROW}' or w_c is distinct from v_c or w_x is distinct from v_x
     or v_n <> (select count(*) from schule.regel_protokoll) + (select count(*) from schule.regel_anfrage) + (select count(*) from schule.regel_schreibauftrag) then
    raise exception 'EINST-WDH2 ABBRUCH – nichts geändert: einst_setzen verhält sich nicht wie erwartet oder der Savepoint hat nicht alles zurückgesetzt%', v_e; end if;
  if v_probe then raise exception 'EINST-WDH2 PROBELAUF bestanden – ALLES zurückgerollt (%; einst_setzen 9 Aufrufe geprüft)', v_m; end if;
  raise notice 'EINST-WDH2: %; Katalog %, schreibbar %; Wert heute %', v_m, (select count(*) from schule.regel_katalog), (select count(*) from schule.regel_katalog where schreibbar), (select x.wert::text from schule.regel x where x.schluessel = k);
end $ew$;
"""


def ruecknahme():
    return f"""-- EINST-WDH2 RÜCKNAHME – schule.karte_buchen wieder im alten Text (md5 {KB_ALT_MD5}; feste Schwelle: der zweite Fehler in Folge öffnet), Satz in der Erklärung von {RF} wieder wie vorher,
-- Katalogzeile {KEY} GELÖSCHT (nicht abgeschaltet: eine übrig bleibende Zeile würde die starre Zählung von EINST-ERLASS-Einspielen/-Rücknahme dauerhaft blockieren). Ihr Wert in schule.regel
-- wird gelöscht, wenn er 2 ist, sonst bleibt er stehen (wird nicht mehr gelesen; bei erneutem Einspielen gilt er wieder). Folgen: (1) schon vorhandene Fehlerzähler 2 oder 3 bleiben in karte_stand;
-- nach der Rücknahme öffnet der nächste Fehler solche Etappen nach der alten Regel (jeder weitere Fehler bei Zähler >= 1). (2) Die Revision der gelöschten Zeile beginnt beim Neueinspielen wieder bei 0.
-- Zustand A: nichts zu tun. EINST-ERLASS muss nicht-eingespielt oder eingespielt sein (Zustand bleibt unberührt). Eine do-Anweisung; lock_timeout 3 s.
do $ez$
declare k constant text := '{KEY}'; v_f text; v_z text; v_k text; v_r text; v_c text; v_x text; v_p text; v_el text; w_k text; w_r text; w_c text; w_x text; w_p text; w_el text; v_j int; v_ne int; v_n0 int; v_s0 int;
  v_q constant text := '{ABFRAGE}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel_katalog') is null then raise exception 'EINST-WDH2 RÜCKNAHME ABBRUCH – nichts geändert: EINST-S1 fehlt'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel x where x.schluessel in (k, '{RF}') order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel in (k, '{RF}') order by c.schluessel for update;
  v_f := (select case md5(p.prosrc) when '{KB_ALT_MD5}' then 'alt' when '{KB_NEU_MD5}' then 'neu' else 'fremd' end from pg_proc p where p.oid = to_regprocedure('{KB}'));
  execute v_q into v_k, v_r, v_c, v_x, v_p, v_el;
  v_z := {zust()}; v_ne := case v_el when '{EE.LIVE_MD5}' then 0 when '{EE.NEU_MD5}' then 2 end;
  if v_ne is null or v_z = 'X' then raise exception 'EINST-WDH2 RÜCKNAHME ABBRUCH – nichts geändert: Zustand weder eingespielt noch wie live (Funktion %, Erlass-Zeilen %)', v_f, coalesce(v_ne::text, 'fremd'); end if;
  if v_z = 'A' then raise notice 'EINST-WDH2 RÜCKNAHME: nichts zu tun (Zustand A)'; return; end if;
  v_j := (select c.revision from schule.regel_katalog c where c.schluessel = '{RF}'); v_n0 := (select count(*) from schule.regel_katalog); v_s0 := (select count(*) from schule.regel_katalog where schreibbar);
  delete from schule.regel_katalog c where c.schluessel = k;
  delete from schule.regel x where x.schluessel = k and x.wert = '2'::jsonb;
  update schule.regel_katalog c set info = jsonb_set(c.info, '{{erklaerung}}', to_jsonb({sq(RF_ERKL_ALT)}::text)) where c.schluessel = '{RF}';
  execute $kb${'create or replace function ' + KB_KOPF}
as $function$"""+KB_ALT+f"""$function$$kb$;
  execute v_q into w_k, w_r, w_c, w_x, w_p, w_el;
  if w_k is distinct from '-' or w_r is distinct from '{RF_LIVE_MD5}' or w_c is distinct from v_c or w_x is distinct from v_x or w_p is distinct from v_p or w_el is distinct from v_el
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('{KB}')) is distinct from '{KB_ALT_MD5}'
     or (select c.revision from schule.regel_katalog c where c.schluessel = '{RF}') is distinct from v_j
     or (select count(*) from schule.regel_katalog) <> v_n0 - 1 or (select count(*) from schule.regel_katalog where schreibbar) <> v_s0 - 1 then
    raise exception 'EINST-WDH2 RÜCKNAHME ABBRUCH – nichts geändert: Selbstprüfung (Zeile weg, wdh_rueckfall wie live, Funktion alt, Revision, andere Zeilen, schule.regel, n-1/m-1) nicht bestanden'; end if;
  raise notice 'EINST-WDH2 RÜCKNAHME: karte_buchen und Erklärung wie vorher; Katalogzeile % gelöscht; Katalog %, schreibbar %', k, v_n0 - 1, v_s0 - 1;
end $ez$;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'einst_wdh2_einspielen.sql': e, AUS / 'einst_wdh2_probe.sql': paket(True), AUS / 'einst_wdh2_ruecknahme.sql': ruecknahme()}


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
