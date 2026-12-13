"""Erzeugt die Einspiel-Pakete der Expeditions-Staffelung (Probe/Einspielen/Rücknahme) aus den ECHTEN Funktionstexten.
Aufruf: python3 -I tools/expedition_staffel.py [--schreiben | --pruefen | --abgleich]
Pakete (je Datei EINE do-Anweisung, unter 20 000 Bytes, Probe = Einspielen bis auf v_probe):
  ex_staffel_regel_*       Regel expedition_abstand_lerntage (schule.regel + schule.regel_katalog) und Texte der Einstellungsseite (einst_lesen: Gruppe, Stufen-Text)
  ex_staffel_funktionen_*  Staffelung selbst: 4 neue Funktionen, 3 geänderte, 1 Trigger auf schule.lerntag, Bestandsangebote als Zeilen
Die alten Texte stammen aus tools/tests/expedition_staffel/nachbau_schema.sql (= echte prosrc; --abgleich erzeugt die SELECT-Abfrage, die sie gegen die echte Datenbank prüft)."""
import hashlib
import re
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent
NACHBAU = W / 'tools/tests/expedition_staffel/nachbau_schema.sql'
AUS = W / 'tools/tests/aus'
MD5 = lambda s: hashlib.md5(s.encode('utf-8')).hexdigest()
KEY = 'expedition_abstand_lerntage'

# ---- echte alte Texte (Kopf = Attribute, Rumpf = prosrc) --------------------------------------------------------------
_T = NACHBAU.read_text(encoding='utf-8')
KOEPFE, ALT = {}, {}
for m in re.finditer(r'CREATE OR REPLACE FUNCTION schule\.(\w+)\((.*?)AS \$function\$(.*?)\$function\$;', _T, re.S):
    KOEPFE[m.group(1)] = 'CREATE OR REPLACE FUNCTION schule.' + m.group(1) + '(' + m.group(2) + 'AS $function$'
    ALT[m.group(1)] = m.group(3)
ALT_MD5 = {k: MD5(v) for k, v in ALT.items()}


def ersetze(text, a, b):
    assert text.count(a) == 1, a
    return text.replace(a, b)


NEU = {}
NEU['expedition_zustand'] = ersetze(ALT['expedition_zustand'], "              when schule.expedition_voraussetzungen_ok(p_lernender, x) then 'angeboten'\n",
    "              when schule.expedition_voraussetzungen_ok(p_lernender, x)\n"
    "                   and (schule.wd_regel('expedition_abstand_lerntage', 15) <= 0   -- STAFFEL: sichtbar erst mit Angebotszeile (0 = keine Staffelung wie früher)\n"
    "                        or exists (select 1 from schule.expedition_angebot a where a.lernender_id = p_lernender and a.expedition_id = x.id)) then 'angeboten'\n")
NEU['expedition_angebot_pruefen'] = ersetze(ALT['expedition_angebot_pruefen'], "begin\n  insert into schule.expedition_angebot",
    "begin\n  if schule.wd_regel('expedition_abstand_lerntage', 15) > 0 then   -- STAFFEL: höchstens eine neue Expedition je N Lerntage; bei 0 der alte Weg unten\n"
    "    return schule.expedition_staffel_nachziehen(p_l);\n  end if;\n  insert into schule.expedition_angebot")
NEU['expedition_stand'] = ersetze(ALT['expedition_stand'], "from x where an->>'angeboten_am' is not null));\n",
    "from x where an->>'angeboten_am' is not null)) || schule.expedition_staffel(p_l);   -- STAFFEL: abstand_lerntage, wartend, bald_lerntage\n")
NEU['einst_lesen'] = ersetze(ersetze(ALT['einst_lesen'], '"advent": "Advent"}\'', '"advent": "Advent", "expedition": "Expeditionen"}\''),
    '"1": "Anzeigegrenzen des Cockpits und alle Sterne-Tarife"', '"1": "Anzeigegrenzen des Cockpits, alle Sterne-Tarife und der Abstand der Expeditionen"')
NEU_MD5 = {k: MD5(v) for k, v in NEU.items()}

# ---- neue Funktionen ---------------------------------------------------------------------------------------------------
BEREIT = ("coalesce((select max(k.sitzt_am) from jsonb_array_elements(x.voraussetzungen) v\n"
          "                     join schule.thema t on coalesce(t.teil_stamm, t.id) = schule.thema_familie((v->>'thema_id')::bigint)\n"
          "                     join schule.einheit e on e.thema_id = t.id\n"
          "                     join schule.karte_stand k on k.einheit_id = e.id and k.lernender_id = p_l and k.lernziel = v->>'lernziel' and k.sitzt), 'infinity'::timestamptz)")
NF = {}
NF['expedition_wartend'] = ("CREATE OR REPLACE FUNCTION schule.expedition_wartend(p_l bigint)\n RETURNS TABLE(id bigint, schluessel text, bereit timestamp with time zone)\n LANGUAGE sql\n STABLE\n SET search_path TO ''\nAS $function$\n"
    "  -- STAFFEL: bereit = Voraussetzungen erfüllt, noch keine Angebotszeile; bereit-Zeit = späteste Landung ('infinity' wenn unbekannt)\n"
    "  select x.id, x.schluessel, " + BEREIT + " bereit\n"
    "    from schule.expedition x\n"
    "   where schule.expedition_sichtbar(p_l, x) and schule.expedition_voraussetzungen_ok(p_l, x)\n"
    "     and not exists (select 1 from schule.expedition_angebot a where a.lernender_id = p_l and a.expedition_id = x.id)\n"
    "     and coalesce(schule.expedition_zustand(p_l, x), 'angeboten') = 'angeboten';\n$function$\n")
NF['expedition_staffel_nachziehen'] = ("CREATE OR REPLACE FUNCTION schule.expedition_staffel_nachziehen(p_l bigint)\n RETURNS integer\n LANGUAGE plpgsql\n SECURITY DEFINER\n SET search_path TO ''\nAS $function$\n"
    "declare v_abst int := schule.wd_regel('expedition_abstand_lerntage', 15); v_letzte timestamptz; v_n int;\n"
    "begin\n"
    "  -- STAFFEL: höchstens EINE wartende Expedition frei, wenn seit dem letzten Angebot N Lerntage vergangen sind (N = 0: alle)\n"
    "  if p_l is null then return 0; end if;\n"
    "  perform pg_advisory_xact_lock(hashtext('schule.expedition_staffel'), (p_l % 2000000000)::int);   -- eine Vergabe je Kind zur Zeit\n"
    "  if v_abst > 0 then\n"
    "    select max(a.angeboten_am) into v_letzte from schule.expedition_angebot a where a.lernender_id = p_l;\n"
    "    if v_letzte is not null and schule.lerntage_seit(p_l, v_letzte) < v_abst then return 0; end if;\n"
    "  end if;\n"
    "  insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am)\n"
    "  select p_l, w.id, case when v_abst > 0 then now() else coalesce(nullif(w.bereit, 'infinity'), now()) end\n"
    "    from schule.expedition_wartend(p_l) w order by w.bereit, w.id limit case when v_abst > 0 then 1 else 2147483647 end\n"
    "  on conflict (lernender_id, expedition_id) do nothing;\n"
    "  get diagnostics v_n = row_count;\n  return v_n;\nend $function$\n")
NF['expedition_staffel'] = ("CREATE OR REPLACE FUNCTION schule.expedition_staffel(p_l bigint)\n RETURNS jsonb\n LANGUAGE sql\n STABLE\n SET search_path TO ''\nAS $function$\n"
    "  -- STAFFEL: Anzeige „bald“: wartend = Schlüssel in Vergabe-Reihenfolge, bald_lerntage = Lerntage bis zur nächsten Vergabe (mindestens 1)\n"
    "  with n as (select schule.wd_regel('expedition_abstand_lerntage', 15) abst, (select max(a.angeboten_am) from schule.expedition_angebot a where a.lernender_id = p_l) letzte),\n"
    "       w as (select * from schule.expedition_wartend(p_l))\n"
    "  select jsonb_build_object('abstand_lerntage', n.abst,\n"
    "           'wartend', case when n.abst > 0 then coalesce((select jsonb_agg(w.schluessel order by w.bereit, w.id) from w), '[]'::jsonb) else '[]'::jsonb end,\n"
    "           'bald_lerntage', case when n.abst > 0 and exists (select 1 from w)\n"
    "                                 then case when n.letzte is null then 1 else greatest(n.abst - schule.lerntage_seit(p_l, n.letzte), 1) end end)\n"
    "    from n;\n$function$\n")
NF['expedition_lerntag_ausloesen'] = ("CREATE OR REPLACE FUNCTION schule.expedition_lerntag_ausloesen()\n RETURNS trigger\n LANGUAGE plpgsql\n SECURITY DEFINER\n SET search_path TO ''\nAS $function$\n"
    "begin\n"
    "  -- STAFFEL: zweiter Anstoß beim ersten Versuch eines Lerntags; ein Fehler hier darf die Antwort nie verlieren (nur Warnung)\n"
    "  if new.fach = 'Mathematik' then\n"
    "    begin perform schule.expedition_staffel_nachziehen(new.lernender_id);\n"
    "    exception when others then raise warning 'expedition_staffel: %', sqlerrm; end;\n"
    "  end if;\n  return null;\nend $function$\n")
NF_BODY = {k: re.search(r'AS \$function\$(.*)\$function\$\n$', v, re.S).group(1) for k, v in NF.items()}
NF_MD5 = {k: MD5(v) for k, v in NF_BODY.items()}
NF_SIG = {'expedition_wartend': 'bigint', 'expedition_staffel_nachziehen': 'bigint', 'expedition_staffel': 'bigint', 'expedition_lerntag_ausloesen': ''}
TRIGGER = "CREATE TRIGGER expedition_lerntag_angebot AFTER INSERT ON schule.lerntag FOR EACH ROW EXECUTE FUNCTION schule.expedition_lerntag_ausloesen()"
GEAENDERT = ['expedition_zustand', 'expedition_angebot_pruefen', 'expedition_stand']
# Bindung der Hilfsfunktionen (Inhalt, nicht Name): alles, was die neue Logik benutzt
BIND_F = {'expedition_voraussetzungen_ok': 'bigint, schule.expedition', 'expedition_sichtbar': 'bigint, schule.expedition', 'expedition_teil_erledigt': 'bigint, bigint',
          'expedition_angebot_json': 'bigint, bigint', 'expedition_angebot_ausloesen': '', 'lerntage_seit': 'bigint, timestamp with time zone', 'wd_regel': 'text, integer',
          'thema_familie': 'bigint', 'kind_heute': 'bigint'}


def ddl_alt(name):
    return KOEPFE[name] + ALT[name] + '$function$'


def ddl_neu(name):
    return KOEPFE[name] + NEU[name] + '$function$'


KOPF_ALLG = """-- {titel}. Probelauf = diese Datei mit v_probe = true (rollt alles zurück). Erzeugt von tools/expedition_staffel.py; Konzept: inhalte/plan/expeditionen-staffelung.md.
"""

FP_TABELLEN = ['lernender', 'lerntag', 'expedition', 'karte_stand', 'aufgabe', 'versuch', 'thema', 'einheit', 'regel', 'regel_katalog', 'sterne']


# ======================================================================================================================
def T(vorlage, **kw):
    for k, v in kw.items():
        vorlage = vorlage.replace('@@%s@@' % k, str(v))
    assert '@@' not in vorlage, re.findall(r'@@\w+@@', vorlage)
    return vorlage


def kopf(titel, zeilen):
    return '-- %s. Probelauf = diese Datei mit v_probe = true (rollt alles zurück). Erzeugt von tools/expedition_staffel.py; Konzept: inhalte/plan/expeditionen-staffelung.md.\n' % titel + ''.join('-- %s\n' % z for z in zeilen)


import json
INFO = {
    "titel": "Neue Expedition frühestens alle … Lerntage", "einheit": "Lerntage",
    "erklaerung": "Wie viele Lerntage (Tage, an denen das Kind Mathematik geübt hat) mindestens zwischen zwei neuen Expeditionen liegen. Erfüllt ein Kind die Voraussetzungen mehrerer Expeditionen, wird nur eine sichtbar angeboten; die anderen warten als „bald“ und kommen der Reihe nach: zuerst die, die am längsten bereit ist, bei Gleichstand die mit der kleineren Nummer. Gezählt wird ab dem Angebot der letzten Expedition, egal ob sie schon gespielt wurde. 0 = keine Staffelung: alles erscheint sofort, wenn es bereit ist (so war es bis zu dieser Regel).",
    "risiko_grund": "ändert nur, wann eine fertig vorbereitete Expedition erscheint; Lernstand, Sterne und Wiederholung bleiben unberührt, schon sichtbare Expeditionen bleiben",
    "heutiger_wert": 15, "repo_standard": 15,
    "anmerkung": "Bereich 0 bis 40. Sinnvoll sind etwa 5 bis 40; 0 schaltet die Staffelung aus. Ziel 6 bis 8 Expeditionen je Schuljahr: bei etwa 5 Lerntagen je Woche passen 15 bis 25. Zählung in Lerntagen des Kindes, nicht in Kalendertagen.",
    "wirkung_hinweis": "Die Anzeige „bald“ und die Tage bis zur nächsten Expedition gelten sofort. Eine wartende Expedition erscheint bei der nächsten Landung oder beim ersten Üben eines Lerntags. Schon sichtbare Expeditionen werden nie zurückgenommen, auch nicht bei einem größeren Wert.",
    "bereich_geschaetzt": False}
INFO_SQL = json.dumps(INFO, ensure_ascii=False).replace("'", "''")
PA1, PB1 = "\"advent\": \"Advent\"}'", "\"advent\": \"Advent\", \"expedition\": \"Expeditionen\"}'"
PA2, PB2 = "\"1\": \"Anzeigegrenzen des Cockpits und alle Sterne-Tarife\"", "\"1\": \"Anzeigegrenzen des Cockpits, alle Sterne-Tarife und der Abstand der Expeditionen\""

R_VQ = """select array[
    coalesce((select md5((to_jsonb(c) - 'revision' - 'geaendert_am')::text) from schule.regel_katalog c where c.schluessel = '@@K@@'), '-'),
    coalesce((select md5(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel <> '@@K@@'), '-'),
    coalesce((select md5(string_agg(to_jsonb(x)::text, '|' order by x.schluessel collate "C")) from schule.regel x where x.schluessel <> '@@K@@'), '-'),
    coalesce((select md5(string_agg(p.oid::regprocedure::text || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') || p.prolang::text || p.prorettype::text || p.proargtypes::text
       || case when p.proname = 'einst_lesen' and p.pronamespace = 'schule'::regnamespace then '' else md5(p.prosrc) end, chr(10) order by p.oid::regprocedure::text collate "C")) from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace)), '-'),
    coalesce((select md5(string_agg(md5(x::text), '|' order by x::text collate "C")) from schule.expedition_angebot x), '-'),
    coalesce((select md5(string_agg(md5(x::text), '|' order by x::text collate "C")) from schule.lerntag x), '-'),
    coalesce((select md5(string_agg(md5(x::text), '|' order by x.id)) from schule.regel_protokoll x where x.schluessel <> '@@K@@'), '-')]"""

R_KOPF = """do $ex$
declare
  v_probe boolean := @@PROBE@@;   -- true = Probelauf: am Ende ALLES zurückrollen
  k constant text := '@@K@@'; r record; fehler text[] := '{}'; v_z text; v_f text; v_m text; v_n0 int; v_s0 int; v_e text := ''; v_w text; v_y jsonb; v_t text; a0 text[]; a1 text[]; v_rev int;
  v_q constant text := $vq$@@VQ@@$vq$;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null or to_regclass('schule.expedition_angebot') is null or to_regclass('schule.lerntag') is null or to_regclass('schule.regel_protokoll') is null then
    raise exception '@@N@@ ABBRUCH – nichts geändert: Tabellen fehlen'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    ('schule.einst_wert_fehler(schule.regel_katalog, jsonb)', '@@M_WF@@'), ('schule.einst_regel_geaendert()', '@@M_RG@@'), ('schule.wd_regel(text, integer)', '@@M_WD@@')) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()')
                    and pg_get_triggerdef(t.oid) = 'CREATE TRIGGER regel_einst_revision AFTER INSERT OR DELETE OR UPDATE ON schule.regel FOR EACH ROW EXECUTE FUNCTION schule.einst_regel_geaendert()')
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then fehler := fehler || text 'Trigger nicht wie erwartet'; end if;
  if cardinality(fehler) > 0 then raise exception '@@N@@ ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));   -- gleiche Sperre wie die Einstellungsseite
  perform 1 from schule.regel x where x.schluessel = k for update;
  perform 1 from schule.regel_katalog c where c.schluessel = k for update;
  v_f := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()'));
  v_z := case when v_f is not distinct from '@@M_ALT@@' and not exists (select 1 from schule.regel where schluessel = k) and not exists (select 1 from schule.regel_katalog where schluessel = k) then 'A'
              when v_f is not distinct from '@@M_NEU@@' and exists (select 1 from schule.regel where schluessel = k) and exists (select 1 from schule.regel_katalog where schluessel = k) then 'C' else 'X' end;
  if v_z = 'X' then raise exception '@@N@@ ABBRUCH – nichts geändert: Zustand weder A (wie live / zurückgenommen) noch C (eingespielt): einst_lesen %, Regel %, Katalogzeile %', coalesce(v_f, 'fehlt'),
    (select count(*) from schule.regel where schluessel = k), (select count(*) from schule.regel_katalog where schluessel = k); end if;
  v_w := (select x.wert #>> '{}' from schule.regel x where x.schluessel = k);
  if v_z = 'C' and (v_w is null or (select jsonb_typeof(x.wert) from schule.regel x where x.schluessel = k) <> 'number' or v_w !~ '^[0-9]+$' or v_w::int > 40) then
    raise exception '@@N@@ ABBRUCH – nichts geändert: %: Wert fehlt oder ist keine Zahl 0 bis 40', k; end if;
  v_n0 := (select count(*) from schule.regel_katalog); v_s0 := (select count(*) from schule.regel_katalog where schreibbar);   -- relative Zählung, keine festen Zahlen
  v_rev := (select c.revision from schule.regel_katalog c where c.schluessel = k);
  execute v_q into a0;
"""

R_EINSPIELEN = R_KOPF + """  if v_z = 'A' then
    insert into schule.regel (schluessel, wert, hinweis) values (k, '15'::jsonb, 'EX-STAFFEL: höchstens eine neue Expedition je so viele Lerntage des Kindes (0 = keine Staffelung)');
    insert into schule.regel_katalog (schluessel, gruppe, untergruppe, einstellbar, stufe, block, typ, json_typ, min, max, schritt, standard, aus_wert, hat_aus, risiko, wirkung_ab, bedingungen, info, schreibbar)
    values (k, 'expedition', 'Staffelung', 'ja', 1::smallint, null, 'zahl', null, '0'::jsonb, '40'::jsonb, '1'::jsonb, '15'::jsonb, null, false, 'niedrig', 'nächster Lerntag', '[]'::jsonb, '@@INFO@@'::jsonb, true);
    execute format('create or replace function schule.einst_lesen() returns jsonb language plpgsql stable set search_path to '''' set jit to ''off'' as %L',
      replace(replace((select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()')), $q$@@A1@@$q$, $q$@@B1@@$q$), $q$@@A2@@$q$, $q$@@B2@@$q$));
    v_m := 'Regel, Katalogzeile und Seitentexte angelegt';
  else v_m := 'schon eingespielt, nichts geändert'; end if;
  -- Selbstprüfung (Erst- und Zweitlauf)
  execute v_q into a1;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()')) is distinct from '@@M_NEU@@' or a1[2] is distinct from a0[2] or a1[3] is distinct from a0[3] or a1[4] is distinct from a0[4]
     or a1[5] is distinct from a0[5] or a1[6] is distinct from a0[6] or a1[7] is distinct from a0[7]
     or (select count(*) from schule.regel_katalog) <> v_n0 + (case v_z when 'A' then 1 else 0 end) or (select count(*) from schule.regel_katalog where schreibbar) <> v_s0 + (case v_z when 'A' then 1 else 0 end)
     or (select c.revision from schule.regel_katalog c where c.schluessel = k) is distinct from (case v_z when 'A' then 0 else v_rev end)
     or schule.wd_regel(k, 99) is distinct from (select (x.wert #>> '{}')::int from schule.regel x where x.schluessel = k) then
    raise exception '@@N@@ ABBRUCH – nichts geändert: Selbstprüfung (Rest-md5 von Katalog, Regeln, Funktionen samt Attributen, Angeboten, Lerntagen, Protokoll; Zählung; Revision; Wert) nicht bestanden'; end if;
  for r in select * from (values ('0', null), ('15', null), ('40', null), ('41', 'EINST_BEREICH'), ('-1', 'EINST_BEREICH'), ('2.5', 'EINST_GANZZAHL'), ('"3"', 'EINST_TYP'), ('null', 'EINST_NULL_NICHT_ERLAUBT')) t(w, c) loop
    v_t := schule.einst_wert_fehler((select c from schule.regel_katalog c where c.schluessel = k), r.w::jsonb);
    if v_t is distinct from r.c then v_e := v_e || format('; %s: %s statt %s', r.w, coalesce(v_t, 'gültig'), coalesce(r.c, 'gültig')); end if;
  end loop;
  v_y := schule.einst_lesen();
  if v_e <> '' or (select count(*) from jsonb_array_elements(v_y->'regeln') e where e->>'schluessel' = k and (e->>'schreibbar')::boolean and e->>'typ' = 'zahl' and e->>'gruppe' = 'expedition'
        and jsonb_typeof(e->'wert') = 'number' and e->>'titel' is not null and e->>'erklaerung' is not null and e->>'risiko_grund' is not null and e->>'wirkung_hinweis' is not null) <> 1
     or v_y->'gruppen'->>'expedition' is distinct from 'Expeditionen' then
    raise exception '@@N@@ ABBRUCH – nichts geändert: Seiten-Lesefunktion oder Wertprüfung nicht wie erwartet%', v_e; end if;
  if v_probe then raise exception '@@N@@ PROBELAUF bestanden – alles zurückgerollt (nichts geändert): %', v_m; end if;
  raise notice '@@N@@: %', v_m;
end
$ex$;
"""

R_RUECK = R_KOPF + """  if v_z = 'C' then
    delete from schule.regel_katalog where schluessel = k;
    delete from schule.regel where schluessel = k;
    execute format('create or replace function schule.einst_lesen() returns jsonb language plpgsql stable set search_path to '''' set jit to ''off'' as %L',
      replace(replace((select p.prosrc from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()')), $q$@@B2@@$q$, $q$@@A2@@$q$), $q$@@B1@@$q$, $q$@@A1@@$q$));
    v_m := 'zurückgenommen (Regel, Katalogzeile, Seitentexte)';
  else v_m := 'schon zurückgenommen, nichts geändert'; end if;
  execute v_q into a1;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.einst_lesen()')) is distinct from '@@M_ALT@@' or a1[1] is distinct from '-' or a1[2] is distinct from a0[2] or a1[3] is distinct from a0[3] or a1[4] is distinct from a0[4]
     or a1[5] is distinct from a0[5] or a1[6] is distinct from a0[6] or a1[7] is distinct from a0[7]
     or (select count(*) from schule.regel_katalog) <> v_n0 - (case v_z when 'C' then 1 else 0 end) or (select count(*) from schule.regel_katalog where schreibbar) <> v_s0 - (case v_z when 'C' then 1 else 0 end)
     or exists (select 1 from schule.regel where schluessel = k) then
    raise exception '@@N@@ ABBRUCH – nichts geändert: Selbstprüfung der Rücknahme nicht bestanden'; end if;
  if v_probe then raise exception '@@N@@ PROBELAUF bestanden – alles zurückgerollt (nichts geändert): %', v_m; end if;
  raise notice '@@N@@: %', v_m;
end
$ex$;
"""


def regel_sql(modus, probe=False):
    m = dict(PROBE='true' if probe else 'false', K=KEY, VQ=T(R_VQ, K=KEY), N='EX-STAFFEL-REGEL' + ('-RUECKNAHME' if modus == 'rueck' else ''), M_WF=ALT_MD5['einst_wert_fehler'], M_RG=ALT_MD5['einst_regel_geaendert'],
             M_WD=ALT_MD5['wd_regel'], M_ALT=ALT_MD5['einst_lesen'], M_NEU=NEU_MD5['einst_lesen'], INFO=INFO_SQL, A1=PA1, B1=PB1, A2=PA2, B2=PB2)
    if modus == 'rueck':
        k = kopf('EX-STAFFEL-REGEL Rücknahme', ['Entfernt Regel + Katalogzeile expedition_abstand_lerntage und stellt einst_lesen (md5 %s) wieder her. Zustand C (eingespielt) -> A; ist A, passiert nichts; sonst Abbruch.' % ALT_MD5['einst_lesen'],
                                                  'Der gesetzte Wert geht verloren (Standard ohne Regel: 15 im Code). Protokollzeilen der Regel bleiben (nicht im Katalog sichtbar).'])
        return k + T(R_RUECK, **m)
    k = kopf('EX-STAFFEL-REGEL: Regel expedition_abstand_lerntage (Standard 15, 0 = aus) samt Katalogzeile und Texten der Einstellungsseite',
             ['Ändert: neue Zeile schule.regel (15) + schule.regel_katalog (schreibbar, Stufe 1, Gruppe expedition), einst_lesen (nur zwei Textstellen: Gruppenname, Stufen-Text; md5 %s -> %s).' % (ALT_MD5['einst_lesen'], NEU_MD5['einst_lesen']),
              'Zustände: A = wie live | C = eingespielt; sonst Abbruch „nichts geändert“. Katalogzählung RELATIV (n/m -> n+1/m+1). Rest-md5 vorher = nachher: andere Katalogzeilen, andere Regeln, alle anderen Funktionen samt Attributen, expedition_angebot, lerntag, Protokoll.',
              'Nicht erkannt: Löschungen in anderen Tabellen als den genannten (kein Fingerabdruck); fremde Katalogzeilen, die vor dem Einspielen dazukamen (Zählung relativ). Trigger regel_einst_revision schreibt eine Protokollzeile (erwartet).'])
    return k + T(R_EINSPIELEN, **m)


# ======================================================================================================================
# Paket 2: Funktionen
# ======================================================================================================================
NEUE = ['expedition_wartend', 'expedition_staffel_nachziehen', 'expedition_staffel', 'expedition_lerntag_ausloesen']
SIG = {'expedition_wartend': 'bigint', 'expedition_staffel_nachziehen': 'bigint', 'expedition_staffel': 'bigint', 'expedition_lerntag_ausloesen': '',
       'expedition_zustand': 'bigint, schule.expedition', 'expedition_angebot_pruefen': 'bigint, bigint', 'expedition_stand': 'bigint'}
ALLE_NAMEN = NEUE + GEAENDERT


def md5_wert_liste(namen, tabelle):
    return ',\n    '.join("('schule.%s(%s)', '%s')" % (n, SIG.get(n, BIND_F.get(n, '')), tabelle[n]) for n in namen)


F_TAB = FP_TABELLEN
F_NAMEN = ['sichtbar', 'stand', 'angebot', 'funktionen', 'attribute'] + F_TAB
F_VQ = """select array[
    coalesce((select md5(string_agg(l.id || ':' || x.id || ':' || coalesce(schule.expedition_zustand(l.id, x), '-'), ',' order by l.id, x.id)) from schule.lernender l cross join schule.expedition x), '-'),
    coalesce((select md5(string_agg((schule.expedition_stand(l.id) - 'abstand_lerntage' - 'wartend' - 'bald_lerntage')::text, '|' order by l.id)) from schule.lernender l), '-'),
    coalesce((select md5(string_agg(md5(x::text), '|' order by x::text collate "C")) from schule.expedition_angebot x), '-'),
    coalesce((select md5(string_agg(p.oid::regprocedure::text || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') || p.prolang::text || p.prorettype::text || p.proargtypes::text || md5(p.prosrc), chr(10) order by p.oid::regprocedure::text collate "C"))
       from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace) and p.proname not in (@@NAMEN@@)), '-'),
    coalesce((select md5(string_agg(p.proname || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') || p.prolang::text || p.prorettype::text || p.proargtypes::text, chr(10) order by p.proname))
       from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ('expedition_zustand', 'expedition_angebot_pruefen', 'expedition_stand')), '-')"""
F_TABSQL = """, coalesce((select md5(string_agg(md5(x::text), '|' order by x::text collate "C")) from schule.%I x), '-')"""

F_KOPF = """do $ex$
declare
  v_probe boolean := @@PROBE@@;   -- true = Probelauf: am Ende ALLES zurückrollen
  r record; fehler text[] := '{}'; v_z text; v_m text; v_d text; v_bf int := 0; v_n int; v_i int; v_tx text := (txid_current() % 4294967296)::text; a0 text[]; a1 text[]; v_rows0 text[]; v_cnt0 int; v_acl text;
  v_nm constant text[] := array[@@NM@@];
  v_q text := $vq$@@VQ@@$vq$;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  for r in select unnest(array[@@TABS@@]) t loop v_q := v_q || format($f$@@TABSQL@@$f$, r.t); end loop; v_q := v_q || ']';
  if to_regclass('schule.expedition_angebot') is null or to_regclass('schule.lerntag') is null or to_regclass('schule.karte_stand') is null or to_regclass('schule.regel') is null then
    raise exception '@@N@@ ABBRUCH – nichts geändert: Tabellen fehlen'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    @@BIND@@) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and t.tgname = 'karte_expedition_angebot' and t.tgenabled = 'O' and t.tgfoid = to_regprocedure('schule.expedition_angebot_ausloesen()')
                    and pg_get_triggerdef(t.oid) = 'CREATE TRIGGER karte_expedition_angebot AFTER INSERT OR UPDATE OF sitzt ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.expedition_angebot_ausloesen()')
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.expedition_angebot'::regclass and not t.tgisinternal) then fehler := fehler || text 'Trigger auf karte_stand/expedition_angebot nicht wie erwartet'; end if;
  if cardinality(fehler) > 0 then raise exception '@@N@@ ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  lock table schule.expedition_angebot in share row exclusive mode;   -- keine Angebote und keine Landungen währenddessen
  v_z := case when (select count(*) from (values @@ALT3@@) b(f, m) join pg_proc p on p.oid = to_regprocedure(b.f) and md5(p.prosrc) = b.m) = 3
                and (select count(*) from unnest(array[@@NEUFN@@]) f where to_regprocedure(f) is not null) = 0 and not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and not t.tgisinternal) then 'A'
              when (select count(*) from (values @@NEU7@@) b(f, m) join pg_proc p on p.oid = to_regprocedure(b.f) and md5(p.prosrc) = b.m) = 7
                and (select count(*) from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and not t.tgisinternal and t.tgname = 'expedition_lerntag_angebot' and t.tgenabled = 'O'
                       and t.tgfoid = to_regprocedure('schule.expedition_lerntag_ausloesen()') and pg_get_triggerdef(t.oid) = '@@TRG@@') = 1
                and (select count(*) from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and not t.tgisinternal) = 1 then 'C' else 'X' end;
  if v_z = 'X' then raise exception '@@N@@ ABBRUCH – nichts geändert: Zustand weder A (wie live / zurückgenommen) noch C (eingespielt): Funktionen oder Trigger auf schule.lerntag sind anders'; end if;
  v_rows0 := array(select x::text from schule.expedition_angebot x order by x::text collate "C"); v_cnt0 := cardinality(v_rows0);
  execute v_q into a0;
"""

F_PRUEF = """  execute v_q into a1;
  select string_agg(v_nm[i], ', ') into v_d from generate_subscripts(a0, 1) i where a0[i] is distinct from a1[i] and v_nm[i] <> 'angebot' @@EXTRA@@;
  if v_d is not null then raise exception '@@N@@ ABBRUCH – nichts geändert: Selbstprüfung: Fingerabdruck geändert bei: %', v_d; end if;
  if exists (select 1 from unnest(v_rows0) u where not exists (select 1 from schule.expedition_angebot x where x::text = u)) or (select count(*) from schule.expedition_angebot) <> v_cnt0 + v_bf then
    raise exception '@@N@@ ABBRUCH – nichts geändert: Selbstprüfung: vorhandene Angebotszeilen verändert oder gelöscht, oder Zeilenzahl nicht Vorher + %', v_bf; end if;
  for r in select c.relname from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r' and c.relname <> 'expedition_angebot' loop   -- Nebenwirkung: neue/geänderte Zeilen anderer Tabellen
    execute format('select count(*) from schule.%I where xmin::text = $1', r.relname) into v_n using v_tx;
    if v_n > 0 then raise exception '@@N@@ ABBRUCH – nichts geändert: Zeilen in schule.% neu oder geändert (%)', r.relname, v_n; end if;
  end loop;
"""

F_EIN = F_KOPF + """  if v_z = 'A' then
    for r in select * from (values @@NEUDDL@@) t(d) loop execute r.d; end loop;
    foreach v_m in array array[@@NEUFN@@] loop execute format('revoke all on function %s from public', v_m); end loop;
    insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am)   -- Bestand: schon sichtbare, aber zeilenlose Expeditionen bekommen ihre Zeile (bleiben sichtbar)
    select l.id, w.id, coalesce(nullif(w.bereit, 'infinity'), now()) from schule.lernender l cross join lateral schule.expedition_wartend(l.id) w;
    get diagnostics v_bf = row_count;
    execute $kb$@@TRG@@$kb$;
    v_m := 'eingespielt: 4 Funktionen neu, 3 geändert, Trigger auf schule.lerntag, ' || v_bf || ' Bestandsangebote';
  else v_m := 'schon eingespielt, nichts geändert'; end if;
""" + F_PRUEF + """  for r in select p.proname, p.proacl::text a, p.proowner::regrole::text o from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in (@@NEUNAMEN@@) loop
    if r.a is distinct from '{' || r.o || '=X/' || r.o || '}' then raise exception '@@N@@ ABBRUCH – nichts geändert: Rechte von % nicht auf den Eigentümer beschränkt (%)', r.proname, r.a; end if;
  end loop;
  if exists (select 1 from schule.lernender l where jsonb_typeof(schule.expedition_staffel(l.id)->'wartend') is distinct from 'array' or not (schule.expedition_stand(l.id) ?& array['abstand_lerntage', 'wartend', 'bald_lerntage'])) then
    raise exception '@@N@@ ABBRUCH – nichts geändert: Stand liefert die neuen Felder nicht'; end if;
  if v_probe then raise exception '@@N@@ PROBELAUF bestanden – alles zurückgerollt (nichts geändert): %', v_m; end if;
  raise notice '@@N@@: %', v_m;
end
$ex$;
"""

F_RUECK = F_KOPF + """  if v_z = 'C' then
    drop trigger expedition_lerntag_angebot on schule.lerntag;
    for r in select * from (values @@ALTDDL@@) t(d) loop execute r.d; end loop;
    foreach v_m in array array[@@DROPFN@@] loop execute format('drop function %s', v_m); end loop;
    v_m := 'zurückgenommen: Trigger und 4 Funktionen entfernt, 3 Funktionen im alten Text (Angebotszeilen bleiben)';
  else v_m := 'schon zurückgenommen, nichts geändert'; end if;
""" + F_PRUEF + """  if (select count(*) from (values @@ALT3@@) b(f, m) join pg_proc p on p.oid = to_regprocedure(b.f) and md5(p.prosrc) = b.m) <> 3
     or (select count(*) from unnest(array[@@NEUFN@@]) f where to_regprocedure(f) is not null) > 0 or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.lerntag'::regclass and not t.tgisinternal) then
    raise exception '@@N@@ ABBRUCH – nichts geändert: Selbstprüfung der Rücknahme nicht bestanden'; end if;
  if v_probe then raise exception '@@N@@ PROBELAUF bestanden – alles zurückgerollt (nichts geändert): %', v_m; end if;
  raise notice '@@N@@: %', v_m;
end
$ex$;
"""



def funktionen_sql(modus, probe=False):
    rueck = modus == 'rueck'
    bind = md5_wert_liste(list(BIND_F), ALT_MD5)
    m = dict(TABS=', '.join("'%s'" % x for x in F_TAB), TABSQL=F_TABSQL, PROBE='true' if probe else 'false', N='EX-STAFFEL-FUNKTIONEN' + ('-RUECKNAHME' if rueck else ''), BIND=bind,
             NM=', '.join("'%s'" % n for n in F_NAMEN), VQ=T(F_VQ, NAMEN=', '.join("'%s'" % n for n in ALLE_NAMEN)),
             ALT3=', '.join("('schule.%s(%s)', '%s')" % (n, SIG[n], ALT_MD5[n]) for n in GEAENDERT),
             NEU7=', '.join(["('schule.%s(%s)', '%s')" % (n, SIG[n], NEU_MD5[n]) for n in GEAENDERT] + ["('schule.%s(%s)', '%s')" % (n, SIG[n], NF_MD5[n]) for n in NEUE]),
             NEUFN=', '.join("'schule.%s(%s)'" % (n, SIG[n]) for n in NEUE), TRG=TRIGGER, EXTRA="and v_nm[i] <> 'sichtbar'" if rueck else '')
    if rueck:
        m['ALTDDL'] = ', '.join("($kb$%s$kb$)" % ddl_alt(n) for n in ['expedition_stand', 'expedition_angebot_pruefen', 'expedition_zustand'])
        m['DROPFN'] = ', '.join("'schule.%s(%s)'" % (n, SIG[n]) for n in ['expedition_lerntag_ausloesen', 'expedition_staffel', 'expedition_staffel_nachziehen', 'expedition_wartend'])
        return kopf('EX-STAFFEL-FUNKTIONEN Rücknahme', ['Stellt expedition_zustand, expedition_angebot_pruefen, expedition_stand im alten Text wieder her (md5 %s / %s / %s), entfernt Trigger expedition_lerntag_angebot und die 4 neuen Funktionen.' % (ALT_MD5['expedition_zustand'][:8], ALT_MD5['expedition_angebot_pruefen'][:8], ALT_MD5['expedition_stand'][:8]),
                                                       'Zustand C -> A; ist A, passiert nichts; sonst Abbruch. Angebotszeilen (auch die vom Einspielen) bleiben unverändert; wartende Expeditionen werden dadurch wieder sichtbar (wie vor der Staffelung). Fingerabdruck „sichtbar“ darf sich ändern, alles andere nicht.']) + T(F_RUECK, **m)
    m['NEUDDL'] = ', '.join("($kb$%s$kb$)" % NF[n].rstrip('\n') for n in NEUE) + ', ' + ', '.join("($kb$%s$kb$)" % ddl_neu(n) for n in GEAENDERT)
    m['NEUNAMEN'] = ', '.join("'%s'" % n for n in NEUE)
    return kopf('EX-STAFFEL-FUNKTIONEN: höchstens eine neue Expedition je N Lerntage (N = Regel expedition_abstand_lerntage, Standard 15; 0 = aus)',
                ['Neu: expedition_wartend, expedition_staffel_nachziehen, expedition_staffel, expedition_lerntag_ausloesen, Trigger expedition_lerntag_angebot (AFTER INSERT schule.lerntag). Geändert (Inhalt gebunden): expedition_zustand %s -> %s, expedition_angebot_pruefen %s -> %s, expedition_stand %s -> %s.' % (ALT_MD5['expedition_zustand'][:8], NEU_MD5['expedition_zustand'][:8], ALT_MD5['expedition_angebot_pruefen'][:8], NEU_MD5['expedition_angebot_pruefen'][:8], ALT_MD5['expedition_stand'][:8], NEU_MD5['expedition_stand'][:8]),
                 'Keine neue Spalte: angeboten = Zeile in expedition_angebot, wartend = Voraussetzungen erfüllt ohne Zeile. Bestand: sichtbare zeilenlose Expeditionen bekommen vorher ihre Zeile (Sichtbarkeit je Kind und Expedition vorher = nachher, geprüft). Zustände A (live) / C (eingespielt), sonst Abbruch.',
                 'Vorher/nachher: Fingerabdrücke (Sichtbarkeit, Stand, Funktionen, 11 Tabellen), alte Angebotszeilen unverändert, xmin. Nicht erkannt: Löschungen in Tabellen ohne Fingerabdruck.']) + T(F_EIN, **m)


def dateien():
    return {'ex_staffel_regel_probe.sql': regel_sql('ein', True), 'ex_staffel_regel_einspielen.sql': regel_sql('ein'), 'ex_staffel_regel_ruecknahme.sql': regel_sql('rueck'),
            'ex_staffel_funktionen_probe.sql': funktionen_sql('ein', True), 'ex_staffel_funktionen_einspielen.sql': funktionen_sql('ein'), 'ex_staffel_funktionen_ruecknahme.sql': funktionen_sql('rueck')}


def abgleich_sql():
    """SELECT für die echte Datenbank: Paket erwartet X (hier eingebettet), Datenbank liefert Y."""
    zeilen = ["('%s', '%s')" % (n, ALT_MD5[n]) for n in sorted(ALT_MD5)]
    return ("select e.n, e.m erwartet, md5(p.prosrc) liefert, e.m = md5(p.prosrc) gleich from (values\n  " + ',\n  '.join(zeilen) + ") e(n, m)\n  left join pg_proc p on p.pronamespace = 'schule'::regnamespace and p.proname = e.n order by 1")


if __name__ == '__main__':
    d = dateien()
    if '--abgleich' in sys.argv:
        print(abgleich_sql())
    elif '--schreiben' in sys.argv:
        for n, t in d.items():
            (AUS / n).write_text(t, encoding='utf-8'); print(n, len(t.encode()), MD5(t))
    else:
        for n, t in d.items():
            print(n, len(t.encode()))
