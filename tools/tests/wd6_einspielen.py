"""WD-6 „Wiederholung gezielt“: Mischkarten bauen fällige Wiederholungen ab, Stau-Takt, richtige Flugtest-Aufgaben bringen die Etappe eine Stufe
nach vorn, Check-in kleiner (8 / bis Kl. 6: 6).

Entscheidungen des Nutzers (02.12.2026), Auftrag WD-6 (KEIN Erlass).
Schnittstelle: inhalte/plan/wd6-schnittstelle.md. Test: tools/tests/wd6_test.py.
Erzeugt die Migration supabase/migrations/20261217_wd6_wiederholung_gezielt.sql und die Pakete
  tools/tests/aus/wd6_probe.sql       Probelauf: ändert, prüft (auch an einer NUR in der Transaktion gesetzten Karte des Testkinds) und endet IMMER mit
                                      „WD-6 PROBELAUF bestanden – {…} … ALLES zurückgerollt“ (zeigt je Lernendem vorher → nachher)
  tools/tests/aus/wd6_einspielen.sql  dieselben Änderungen, bleibt bei Erfolg eingespielt
  tools/tests/aus/wd6_md5_lesen.sql   reine SELECT-Abfrage: md5 der berührten Funktionen, Trigger, Regelwerte live
Migration = Einspiel-Datei. Jedes Paket ist EINE do-Anweisung (= eine Transaktion), lock_timeout 3 s, kein DROP/DELETE.
Weiche je Funktion (prosrc-md5): alt -> ersetzen, neu -> nichts, sonst Abbruch; neue Funktionen: fehlen -> anlegen, neu -> nichts; Trigger versuch_test_wdh:
fehlt -> anlegen, vorhanden (auf der neuen Funktion) -> nichts; Mischstand = Abbruch. Neue Regeln: fehlen -> anlegen, vorhanden -> gültig?
Check-in-Regeln wdh_runde_max / _bis_kl6: alt (12/10) -> neu (8/6), neu -> nichts, sonst Abbruch.
Alte md5 = aus dem Repo nachgerechnet (fb_einspielen: mischkarten FB-S neu, mischkarten_waehlen) und vom Projektleiter am 02.12. live bestätigt.
Aufruf:  python3 -I tools/tests/wd6_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import fb_einspielen as FB  # noqa: E402

MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = MIG / '20261217_wd6_wiederholung_gezielt.sql'

MW = 'schule.mischkarten_waehlen(bigint, bigint, integer)'
MK = 'schule.mischkarten(bigint, bigint, integer)'
MT = 'schule.misch_takt(bigint)'
VT = 'schule.versuch_test_wdh()'
GEAENDERT = [MW, MK]
NEU_FN = [MT, VT]
ALT_LIVE = {MW: '27cd8e750a8cb324168da53eeb351a69', MK: 'b5674cbb53d0636617275c3b833596d9'}
TEST_ARTEN_ALLE = ('blocktest', 'korrektur', 'nachtest')   # Arten in schule.testsitzung (Nachtragstest = art blocktest nach abgeschlossenem Flugtest)
TEST_POOLS = ('test', 'korrektur', 'sicherung')

# Check-in-Obergrenzen (Entscheidung des Nutzers): alt -> neu; neu -> nichts; sonst Abbruch. Rücknahme: Werte zurücksetzen (12 / 10).
RUNDE = [('wdh_runde_max', 12, 8), ('wdh_runde_max_bis_kl6', 10, 6)]   # wdh_runde_min (6) bleibt: bei Teiler 1 ohne Wirkung, und 6 <= 6

NEUE_REGELN = [   # (Schlüssel, Wert, kleinster, größter, Hinweis); kleinster None = Liste von Testarten
    ('misch_jede_stau', '3', 1, 20, 'WD-6: bei Stau (fällige Wiederholungen über dem Check-in) jede n-te Bordkarte als Mischkarte (alle Klassen)'),
    ('misch_stau_ab', '0', 0, 99, 'WD-6: Stau, wenn fällige − im Check-in (offene Etappen der heutigen Runde; vor der Runde: Rundengröße) größer als dieser Wert'),
    ('misch_ab_stau', '0', 0, 20, 'WD-6: bei Stau Mischkarten schon ab so vielen gelandeten Etappen im Flug (ohne Stau gilt misch_ab_gelandet)'),
    ('wdh_test_arten', '["blocktest"]', None, None,
     'WD-6: Testarten, deren richtige Aufgabe (1. Versuch, ohne Tipp) eine gelandete Etappe eine Wiederholungsstufe nach vorn bringt '
     '(blocktest = Flugtest und Nachtragstest; zuschaltbar nachtest, korrektur); [] = aus'),
]


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


sq = FB.sq


def rep(b, a, n_, anzahl=1):
    assert b.count(a) == anzahl, (a[:90], b.count(a))
    return b.replace(a, n_)


# ---------- alte Texte (Repo-Nachrechnung) ----------
def mw_alt():
    return FB.mischkarten_waehlen_alt()


def mk_alt():
    return FB.mischkarten_neu()          # FB-S neu = live


# ---------- 1. Mischkarten: fällige zuerst, die am längsten fälligen zuerst (wie das „älteste Drittel“ in wdh_runde_holen) ----------
def mw_neu():
    b = mw_alt()
    b = rep(b, "    select k.einheit_id, k.lernziel, e.inhalt, b.stadt, schule.karte_faellig(k) faellig, -- WD-3\n",
            "    select k.einheit_id, k.lernziel, e.inhalt, b.stadt, schule.karte_faellig(k) faellig, k.faellig_am, k.wdh_stufe, -- WD-3; WD-6: Alter der Fälligkeit\n")
    b = rep(b, "  select coalesce(jsonb_agg(x.j order by x.vorrang, x.rang, x.zufall), '[]'::jsonb) from (",
            "  select coalesce(jsonb_agg(x.j order by x.vorrang, x.f_am nulls first, x.f_stufe, x.f_e, x.f_lz, x.rang, x.zufall), '[]'::jsonb) from (")
    b = rep(b, "           case when kand.faellig then 0 else 1 end vorrang, case kand.quelle when 'flug' then 1 when 'kontinent' then 2 else 3 end rang, random() zufall\n",
            "           case when kand.faellig then 0 else 1 end vorrang, case kand.quelle when 'flug' then 1 when 'kontinent' then 2 else 3 end rang, random() zufall,\n"
            "           -- WD-6: fällige flugübergreifend, die am längsten fälligen zuerst (faellig_am, Stufe, Etappe – wie wdh_runde_holen); sonst wie bisher\n"
            "           case when kand.faellig then kand.faellig_am end f_am, case when kand.faellig then kand.wdh_stufe end f_stufe,\n"
            "           case when kand.faellig then kand.einheit_id end f_e, case when kand.faellig then kand.lernziel end f_lz\n")
    b = rep(b, "     order by vorrang, rang, zufall limit p_anzahl) x;",
            "     order by vorrang, f_am nulls first, f_stufe, f_e, f_lz, rang, zufall limit p_anzahl) x;")
    return b


MK_SCHRITT4 = """  -- 4. Antwort (Anzeige der Bordkarte + einheit_id, quelle, stadt, etappe) in VERBINDLICHER Reihenfolge (WD-6): fällige zuerst, die am längsten fälligen
  --    zuerst (faellig_am, Stufe, Etappe – wie mischkarten_waehlen), danach dieser Flug, dieser Kontinent, älter. Je Karte: rang (1..n), faellig und der Takt
  --    dieses Abrufs (misch_jede, misch_ab, stau aus schule.misch_takt). Die App nimmt die Karten in der Reihenfolge von rang.
  v_takt := schule.misch_takt(p_lernender);
  return (select coalesce(jsonb_agg(z.j || jsonb_build_object('rang', z.pos, 'faellig', z.vorrang = 0, 'misch_jede', v_takt->'jede', 'misch_ab', v_takt->'ab',
                                                              'stau', v_takt->'stau') order by z.pos), '[]'::jsonb) from (
    select y.*, row_number() over (order by y.vorrang, y.f_am nulls first, y.f_stufe, y.f_e, y.f_lz, y.rang, y.nr) pos from (
    select schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', a.einheit_id,
             'quelle', case when a.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 'kontinent' else 'aelter' end,
             'stadt', b.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = a.variante_gruppe limit 1)) j,
           case when a.einheit_id = p_einheit then 1 when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 2 else 3 end rang,
           u.nr, case when f.ja then 0 else 1 end vorrang, -- WD-3
           case when f.ja then k.faellig_am end f_am, case when f.ja then k.wdh_stufe end f_stufe, case when f.ja then a.einheit_id end f_e, case when f.ja then a.variante_gruppe end f_lz
      from unnest(v_ids) with ordinality u(id, nr) join schule.aufgabe a on a.id = u.id join schule.einheit e on e.id = a.einheit_id join schule.block b on b.id = e.block_id
      left join schule.karte_stand k on k.lernender_id = p_lernender and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
      cross join lateral (select k.lernender_id is not null and coalesce(schule.karte_faellig(k), false) ja) f) y) z);
end """


def mk_neu():
    b = mk_alt()
    b = rep(b, "declare v_lz text; v_ids bigint[] := '{}'; v_neu jsonb; v_x jsonb; v_etappen text[] := '{}'; v_test boolean;",
            "declare v_lz text; v_ids bigint[] := '{}'; v_neu jsonb; v_x jsonb; v_etappen text[] := '{}'; v_test boolean; v_takt jsonb;")
    b = rep(b, "     and (m.einheit_id is distinct from p_einheit or m.ausgegeben_am < now() - interval '24 hours'\n",
            "     and (m.einheit_id is distinct from p_einheit or m.ausgegeben_am < now() - interval '24 hours'\n"
            "          or schule.lern_datum(p_lernender, m.ausgegeben_am) < schule.heute_tag(p_lernender) -- WD-6: Ausgabe von einem früheren Lerntag (heute ist anderes fällig)\n")
    i = b.index('  -- 4. Antwort wie bisher')
    assert b.endswith('\nend ') and b.count('  -- 4. Antwort wie bisher') == 1
    return b[:i] + MK_SCHRITT4


MT_BODY = """
  with f as (select count(*)::int n from schule.karte_stand k where k.lernender_id = p_l and schule.karte_faellig(k)),
  r as (select w.ziel from schule.wdh_runde w where w.lernender_id = p_l and w.tag = schule.heute_tag(p_l)),
  o as (select count(*)::int n from schule.wdh_runde_etappe x
          join schule.karte_stand k on k.lernender_id = x.lernender_id and k.einheit_id = x.einheit_id and k.lernziel = x.lernziel
         where x.lernender_id = p_l and x.tag = schule.heute_tag(p_l) and x.bearbeitet_am is null and schule.karte_faellig(k)),
  u as (select f.n faellig, case when exists (select 1 from r) then (select o.n from o) else schule.wdh_runde_groesse(p_l, f.n) end im_checkin,
               coalesce((select l.klasse from schule.lernender l where l.id = p_l), 99) <= 6 klein from f),
  s as (select u.*, u.faellig - u.im_checkin > schule.wd_regel('misch_stau_ab', 0) stau from u)
  select jsonb_build_object('stau', s.stau, 'faellig', s.faellig, 'im_checkin', s.im_checkin, 'ueberhang', greatest(s.faellig - s.im_checkin, 0),
           'jede', case when s.stau then schule.wd_regel('misch_jede_stau', 3) when s.klein then schule.wd_regel('misch_jede_bis_kl6', 6)
                        else schule.wd_regel('misch_jede', 4) end,
           'ab', case when s.stau then schule.wd_regel('misch_ab_stau', 0) else schule.wd_regel('misch_ab_gelandet', 3) end)
    from s;
"""
MT_KOPF = "create or replace function schule.misch_takt(p_l bigint)\n returns jsonb language sql stable set search_path to ''\n"
MT_KOMMENTAR = ('WD-6: Mischkarten-Takt dieses Abrufs: stau = fällige − im Check-in (offene Etappen der heutigen Runde; vor der Runde: Rundengröße) > misch_stau_ab; '
                'jede = misch_jede_stau bei Stau, sonst misch_jede(_bis_kl6); ab = misch_ab_stau bei Stau, sonst misch_ab_gelandet')

# ---------- 4. Testaufgaben zählen als Wiederholung (neuer Trigger an schule.versuch; bestehende Funktionen bleiben) ----------
VT_BODY = """
declare a schule.aufgabe; v_art text; v_zeit timestamptz := now();
begin
  -- WD-6: richtige Testaufgabe (1. Versuch, ohne Tipp) aus einer Testart der Liste wdh_test_arten bringt eine GELANDETE Etappe IMMER eine Wiederholungsstufe
  --       nach vorn (Entscheidung des Nutzers), neuer Abstand ab heute. Fällig: das ist eine bestandene Wiederholung (Sterne, nach der fünften abgelegt –
  --       bucht der Trigger karte_wdh_ereignis). Nicht fällig: nur der Sprung, ohne Sterne; auf der letzten Stufe und nicht fällig: nichts (kein vorzeitiges Ablegen).
  --       Höchstens ein Sprung je Etappe und Testsitzung. Falsch, mit Tipp oder im 2. Versuch: nichts (ein Test verschlechtert den Takt nie).
  --       Nachweis/lernziel_stand bucht der Test wie bisher.
  if not coalesce(new.richtig, false) or coalesce(new.hilfe, 0) <> 0 or coalesce(new.anlauf, 1) <> 1 then return new; end if;
  select t.art into v_art from schule.testsitzung t where t.id = new.testsitzung_id;
  if v_art is null or not coalesce((select r.wert from schule.regel r where r.schluessel = 'wdh_test_arten') ? v_art, false) then return new; end if;
  select * into a from schule.aufgabe x where x.id = new.aufgabe_id;
  if a.id is null or a.pool not in ('test', 'korrektur', 'sicherung') or not schule.aufgabe_zaehlt(a) then return new; end if;   -- Heft (zaehlt = nein) nie
  -- je Etappe und Testsitzung höchstens ein Sprung (schon eine richtige eigene Antwort dieser Sitzung auf dieselbe Etappe)
  if exists (select 1 from schule.versuch v join schule.aufgabe x on x.id = v.aufgabe_id
              where v.testsitzung_id = new.testsitzung_id and v.id <> new.id and v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1
                and x.einheit_id = a.einheit_id and x.variante_gruppe = a.variante_gruppe) then return new; end if;
  -- Buchung wie misch_buchen (WD-3) bei „richtig, selbst“, ohne Mischkarten-Beleg; zusätzlich für nicht fällige Etappen (dann ohne Sterne: der Trigger
  -- karte_wdh_ereignis wertet nur fällige als Wiederholung)
  update schule.karte_stand k set richtig = k.richtig + 1, zuletzt = v_zeit, wdh_fehler = 0, wdh_stufe = least(k.wdh_stufe + 1, 4),
         faellig_am = v_zeit + (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1] * interval '1 day',
         wdh_ab = v_zeit, wdh_lerntage = (array[1, 3, 7, 14, 30])[least(k.wdh_stufe + 1, 4) + 1]
   where k.lernender_id = new.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe and k.sitzt
     and (k.wdh_ab is not null or k.faellig_am is not null) and (schule.karte_faellig(k) or k.wdh_stufe < 4);   -- abgelegt (ohne Takt) oder letzte Stufe und nicht fällig: nichts
  perform set_config('schule.wdh_karte', '', true);      -- der Merker ist nur für Übungs-Versuche (sterne_aus_versuch)
  perform set_config('schule.wdh_ergebnis', '', true);   -- die Antwort des Tests bleibt wie bisher (keine Wiederholungs-Einblendung)
  return new;
end """
VT_KOPF = "create or replace function schule.versuch_test_wdh()\n returns trigger language plpgsql set search_path to ''\n"
VT_KOMMENTAR = ('WD-6: richtige Testaufgabe (1. Versuch, ohne Tipp, Testart in wdh_test_arten) bringt die gelandete Etappe eine Wiederholungsstufe nach vorn '
                '(fällig = bestandene Wiederholung mit Sterne/Ablegen; nicht fällig = nur Sprung; letzte Stufe nicht fällig = nichts; je Etappe und Testsitzung einmal)')
TRIGGER = ("create trigger versuch_test_wdh after insert on schule.versuch for each row when (new.testsitzung_id is not null) "
           "execute function schule.versuch_test_wdh()")

KOEPFE = {
    MW: "create or replace function schule.mischkarten_waehlen(p_lernender bigint, p_einheit bigint, p_anzahl integer default 8)\n"
        " returns jsonb language sql volatile set search_path to ''\n",
    MK: "create or replace function schule.mischkarten(p_lernender bigint, p_einheit bigint, p_anzahl integer default 8)\n"
        " returns jsonb language plpgsql set search_path to ''\n",
}
NEU_DEF = {MT: (MT_KOPF, MT_BODY, MT_KOMMENTAR), VT: (VT_KOPF, VT_BODY, VT_KOMMENTAR)}
ALT = {MW: mw_alt(), MK: mk_alt()}
NEU = {MW: mw_neu(), MK: mk_neu()}


def stand():
    for f in GEAENDERT:
        assert md5(ALT[f]) == ALT_LIVE[f], (f, md5(ALT[f]))
    for t in list(NEU.values()) + [MT_BODY, VT_BODY]:
        assert '$wd6' not in t and '$wdx$' not in t and '$function$' not in t
    return {**{f: (md5(ALT[f]), md5(NEU[f])) for f in GEAENDERT}, **{f: (None, md5(NEU_DEF[f][1])) for f in NEU_FN}}


# Eigenschaften (Sprache|Volatilität|Definer|Ergebnis|Argumente|Einstellungen|Rechte) müssen vor und nach dem Ersetzen gleich sein
EIGEN = ("(select concat_ws('|', l.lanname, p.provolatile, p.prosecdef, pg_get_function_result(p.oid), pg_get_function_arguments(p.oid), "
         "coalesce(p.proconfig::text, ''), coalesce(p.proacl::text, '')) from pg_proc p join pg_language l on l.oid = p.prolang where p.oid = to_regprocedure({f}))")
TRIGGER_ZUSTAND = """(select case when t.oid is null then 'alt' when t.tgfoid = to_regprocedure('schule.versuch_test_wdh()') and t.tgenabled <> 'D' then 'neu' else 'sonst' end
               from (select 1) x left join pg_trigger t on t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_test_wdh' and not t.tgisinternal)"""

# je Lernendem: fällige, Runde heute, Rundengröße, die nächsten Mischkarten (Flug der jüngsten Antwort; f = fällig, q = Quelle, tage = seit fällig)
LISTE = """(select jsonb_agg(jsonb_build_object('f', (x.j->>'faellig')::boolean, 'q', x.j->>'quelle',
                                     'tage', (select (now()::date - k.faellig_am::date) from schule.aufgabe a join schule.karte_stand k
                                                on k.lernender_id = l.id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
                                               where a.id = (x.j->>'id')::bigint and (x.j->>'faellig')::boolean)) order by x.nr)
                  from jsonb_array_elements(schule.mischkarten_waehlen(l.id, e.e, 6)) with ordinality x(j, nr))"""
EINHEIT = """cross join lateral (select (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
                                where v.lernender_id = l.id order by v.am desc, v.id desc limit 1) e) e"""
FAELLIG = "(select count(*)::int from schule.karte_stand k where k.lernender_id = l.id and schule.karte_faellig(k))"
# Testaufgaben der letzten 28 Tage, die nach der neuen Regel eine Wiederholung gebucht hätten (Näherung: „fällig“ nach heutigem Stand)
TEST28 = f"""(select jsonb_build_object('richtig_selbst', count(*), 'auf_gelandeter_etappe', count(*) filter (where k.sitzt_am <= v.am),
                   'davon_heute_faellig_naeherung', count(*) filter (where k.sitzt_am <= v.am and k.sitzt and schule.karte_faellig(k)))
               from schule.versuch v join schule.testsitzung t on t.id = v.testsitzung_id join schule.aufgabe a on a.id = v.aufgabe_id
               left join schule.karte_stand k on k.lernender_id = v.lernender_id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe
              where v.lernender_id = l.id and v.am >= now() - interval '28 days' and v.richtig and coalesce(v.hilfe, 0) = 0 and coalesce(v.anlauf, 1) = 1
                and coalesce((select rg.wert from schule.regel rg where rg.schluessel = 'wdh_test_arten') ? t.art, false)
                and a.pool in {TEST_POOLS} and schule.aufgabe_zaehlt(a))"""
VORHER = f"""(select coalesce(jsonb_object_agg(l.id::text, jsonb_build_object('faellig', {FAELLIG},
                  'runde_heute', (select w.ziel from schule.wdh_runde w where w.lernender_id = l.id and w.tag = schule.heute_tag(l.id)),
                  'rundengroesse', schule.wdh_runde_groesse(l.id, {FAELLIG}),
                  'misch', case when e.e is not null then {LISTE} end)), '{{}}'::jsonb)
             from schule.lernender l {EINHEIT})"""
NACHHER = f"""(select coalesce(jsonb_object_agg(l.id::text, jsonb_build_object('faellig', {FAELLIG},
                  'runde_heute', (select w.ziel from schule.wdh_runde w where w.lernender_id = l.id and w.tag = schule.heute_tag(l.id)),
                  'rundengroesse', schule.wdh_runde_groesse(l.id, {FAELLIG}),
                  'takt', schule.misch_takt(l.id),
                  'misch', case when e.e is not null then {LISTE} end,
                  'test_28_tage', {TEST28})), '{{}}'::jsonb)
             from schule.lernender l {EINHEIT})"""

SELBST = r"""
  -- ---------- Selbstprüfung (beide Pakete) ----------
  -- (a) Trigger hängen an: karte_wdh_ereignis an karte_stand (unverändert nötig), versuch_test_wdh an versuch
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and not t.tgisinternal and t.tgenabled <> 'D'
                   and t.tgfoid = to_regprocedure('schule.karte_wdh_ereignis()')) then
    raise exception 'WD-6 ABBRUCH – nichts geändert: Trigger karte_wdh_ereignis an karte_stand fehlt oder ist abgeschaltet'; end if;
  if """ + TRIGGER_ZUSTAND + r""" <> 'neu' then raise exception 'WD-6 ABBRUCH – nichts geändert: Trigger versuch_test_wdh nicht angekommen'; end if;
  -- (b) je Lernendem: Takt gültig; Mischkarten-Auswahl: fällige vor nicht fälligen, fällige nach faellig_am aufsteigend
  for r in select l.id, e.e from schule.lernender l """ + EINHEIT + r""" loop
    v_t := schule.misch_takt(r.id);
    if v_t is null or (v_t->>'jede')::int < 1 or (v_t->>'ab')::int < 0 or jsonb_typeof(v_t->'stau') <> 'boolean'
       or ((v_t->>'stau')::boolean and (v_t->>'jede')::int <> schule.wd_regel('misch_jede_stau', 3)) then
      raise exception 'WD-6 ABBRUCH – nichts geändert: misch_takt für Lernenden % unstimmig: %', r.id, v_t; end if;
    if r.e is not null then
      select count(*) into n_bad from (
        select (x.j->>'faellig')::boolean f, lag((x.j->>'faellig')::boolean) over (order by x.nr) pf, k.faellig_am fa, lag(k.faellig_am) over (order by x.nr) pfa
          from jsonb_array_elements(schule.mischkarten_waehlen(r.id, r.e, 50)) with ordinality x(j, nr) join schule.aufgabe a on a.id = (x.j->>'id')::bigint
          join schule.karte_stand k on k.lernender_id = r.id and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe) y
       where (y.f and not y.pf) or (y.f and y.pf and y.fa < y.pfa);
      if n_bad > 0 then raise exception 'WD-6 ABBRUCH – nichts geändert: Mischkarten-Reihenfolge für Lernenden % nicht „fällige, älteste zuerst“', r.id; end if;
    end if;
    n_l := n_l + 1;
  end loop;
"""

PROBE_TEST = r"""
  -- ---------- nur Probelauf (ändert Daten NUR in dieser Transaktion) ----------
  -- (c) mischkarten je Lernendem (schreibt Ausgaben – wird zurückgerollt): rang 1..n lückenlos, fällige zuerst, Takt an jeder Karte
  for r in select l.id, e.e from schule.lernender l """ + EINHEIT + r""" where e.e is not null loop
    v_m := schule.mischkarten(r.id, r.e);
    v_t := schule.misch_takt(r.id);
    if exists (select 1 from jsonb_array_elements(v_m) with ordinality x(j, nr)
                where (x.j->>'rang')::int <> x.nr or x.j->'misch_jede' <> v_t->'jede' or x.j->'misch_ab' <> v_t->'ab' or x.j->'stau' <> v_t->'stau'
                   or jsonb_typeof(x.j->'faellig') <> 'boolean')
       or exists (select 1 from jsonb_array_elements(v_m) with ordinality x(j, nr), jsonb_array_elements(v_m) with ordinality y(j, nr)
                   where x.nr < y.nr and not (x.j->>'faellig')::boolean and (y.j->>'faellig')::boolean) then
      raise exception 'WD-6 PROBELAUF ABBRUCH: mischkarten für Lernenden % (rang/faellig/Takt): %', r.id, v_m; end if;
    v_kurz := v_kurz || format(' Lernender %s: %s Mischkarten, davon fällig %s;', r.id, jsonb_array_length(v_m),
                (select count(*) from jsonb_array_elements(v_m) x where (x->>'faellig')::boolean));
  end loop;
  -- (d) Testaufgabe am Testkind (nur in dieser Transaktion): Etappe gelandet; fällig + Flugtest richtig -> Stufe 0 -> 1 (3 Lerntage) mit Wiederholungs-Sternen;
  --     nicht fällig + Flugtest richtig -> Stufe 0 -> 1 ohne Sterne; Flugtest falsch und Korrektur richtig -> Takt unverändert
  select l.id into v_l from schule.lernender l where l.ist_test order by l.id limit 1;
  select a.id, a.einheit_id, a.variante_gruppe into v_a, v_e, v_lz from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
   where v_l is not null and a.pool = 'test' and a.freigegeben and schule.aufgabe_zaehlt(a) and e.status in ('geprueft', 'freigegeben')
   order by a.einheit_id, a.variante_gruppe, a.id limit 1;
  if v_a is null then
    v_kurz := v_kurz || ' Testaufgabe am Testkind nicht geprüft (kein Testkind oder keine Test-Aufgabe);';
  else
    foreach v_fall in array array['korrektur_richtig', 'blocktest_falsch', 'blocktest_richtig', 'blocktest_nichtfaellig'] loop
      insert into schule.karte_stand (lernender_id, einheit_id, lernziel) values (v_l, v_e, v_lz) on conflict do nothing;
      update schule.karte_stand set sitzt = true, sitzt_am = now() - interval '3 days', wdh_stufe = 0, wdh_fehler = 0, wdh_ab = now() - interval '3 days',
             wdh_lerntage = null, faellig_am = now() + case when v_fall = 'blocktest_nichtfaellig' then interval '5 days' else interval '-1 day' end, geoeffnet_am = null
       where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      select count(*) into n_st from schule.sterne s where s.lernender_id = v_l and s.grund = 'wdh';
      begin   -- nur die Anlage von Testsitzung und Versuch ist abgesichert (Spalten des Live-Stands); Fehler aus WD-6 brechen ab (siehe unten)
        insert into schule.testsitzung (lernender_id, einheit_id, art, status) values (v_l, v_e, split_part(v_fall, '_', 1), 'laufend') returning id into v_ts;
        insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, testsitzung_id)
        values (v_l, v_a, v_fall <> 'blocktest_falsch', 0, 1, v_ts);
      exception when others then
        get stacked diagnostics v_ctx = pg_exception_context;
        if v_ctx like '%versuch_test_wdh%' or v_ctx like '%karte_wdh_ereignis%' then
          raise exception 'WD-6 PROBELAUF ABBRUCH: Testaufgabe (%): % / %', v_fall, sqlerrm, v_ctx; end if;
        v_kurz := v_kurz || format(' Testaufgabe am Testkind nicht geprüft (Anlage %s: %s);', v_fall, sqlerrm);
        exit;
      end;
      select * into v_k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
      if (v_fall in ('blocktest_richtig', 'blocktest_nichtfaellig') and ((v_k.wdh_stufe, v_k.wdh_lerntage) is distinct from (1, 3::smallint) or schule.karte_faellig(v_k)
            or (select count(*) from schule.sterne s where s.lernender_id = v_l and s.grund = 'wdh') <> n_st + case when v_fall = 'blocktest_richtig' then 1 else 0 end))
         or (v_fall in ('korrektur_richtig', 'blocktest_falsch') and ((v_k.wdh_stufe, v_k.wdh_lerntage) is distinct from (0, null::smallint) or not schule.karte_faellig(v_k))) then
        raise exception 'WD-6 PROBELAUF ABBRUCH: Testaufgabe % ergibt Stufe %, Lerntage %, fällig %', v_fall, v_k.wdh_stufe, v_k.wdh_lerntage, schule.karte_faellig(v_k); end if;
      if v_fall = 'blocktest_nichtfaellig' then v_kurz := v_kurz || ' Testaufgabe am Testkind: Korrektur/falsch ohne Wirkung, Flugtest richtig: fällig = Wiederholung bestanden, nicht fällig = Sprung ohne Sterne;'; end if;
    end loop;
  end if;
"""


def paket(probe):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    dekl = '\n'.join(f"  m_alt_{i} constant text := '{st[f][0]}'; m_neu_{i} constant text := '{st[f][1]}';" for i, f in enumerate(GEAENDERT))
    dekl += '\n' + '\n'.join(f"  m_fn_{i} constant text := '{st[f][1]}';" for i, f in enumerate(NEU_FN))
    zust = '\n'.join(f"""  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(f)});
  z_f := z_f || case when d = m_alt_{i} then 'alt' when d = m_neu_{i} then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_{i} and d <> m_neu_{i}) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', {sq(f)}, d, m_alt_{i}, m_neu_{i}); end if;
  e_vor := e_vor || jsonb_build_object({sq(f)}, {EIGEN.format(f=sq(f))});""" for i, f in enumerate(GEAENDERT))
    zust += '\n' + '\n'.join(f"""  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(f)});
  z_f := z_f || case when d is null then 'alt' when d = m_fn_{i} then 'neu' else 'sonst' end;
  if d is not null and d <> m_fn_{i} then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', {sq(f)}, d); end if;""" for i, f in enumerate(NEU_FN))
    ersetzen = '\n'.join(f"""    execute $wdx${KOEPFE[f]}as $function${NEU[f]}$function$
$wdx$;""" for f in GEAENDERT)
    anlegen = '\n'.join(f"""    execute $wdx${NEU_DEF[f][0]}as $function${NEU_DEF[f][1]}$function$
$wdx$;
    execute $wdx$revoke all on function {f} from public$wdx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $wdx$revoke all on function {f} from anon$wdx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $wdx$revoke all on function {f} from authenticated$wdx$; end if;
    execute $wdx$comment on function {f} is {sq(NEU_DEF[f][2])}$wdx$;""" for f in NEU_FN)
    nachher = '\n     or '.join([f"(select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(f)})) is distinct from m_neu_{i}" for i, f in enumerate(GEAENDERT)]
                              + [f"(select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(f)})) is distinct from m_fn_{i}" for i, f in enumerate(NEU_FN)]
                              + [f"{EIGEN.format(f=sq(f))} is distinct from e_vor->>{sq(f)}" for f in GEAENDERT])
    RUNDE_WERTE = ', '.join(f"({sq(k)}, {a}, {n})" for k, a, n in RUNDE)
    RUNDE_SETZEN = '\n'.join(f"""  update schule.regel set wert = '{n}'::jsonb where schluessel = {sq(k)} and wert = '{a}'::jsonb;
  get diagnostics n_bad = row_count; n_regel := n_regel + n_bad;""" for k, a, n in RUNDE)
    regeln = ',\n'.join(f"    ({sq(k)}, {sq(w)}::jsonb, {'null::int' if lo is None else lo}, {'null::int' if hi is None else hi}, {sq(h)})" for k, w, lo, hi, h in NEUE_REGELN)
    arten = 'array[' + ', '.join(sq(a) for a in TEST_ARTEN_ALLE) + ']'
    s = f"""-- WD-6 „Wiederholung gezielt“ ({titel}).
-- Erzeugt von tools/tests/wd6_einspielen.py – nicht von Hand ändern. Test: tools/tests/wd6_test.py. Schnittstelle: inhalte/plan/wd6-schnittstelle.md.
-- Voraussetzung: FB-S, WD-S 4 (live). Umfang nach Entscheidung des Nutzers: KEIN Erlass. WAS:
--   1. {MW}: fällige Etappen zuerst, flugübergreifend, die am längsten fälligen zuerst (faellig_am, Stufe, Etappe – wie wdh_runde_holen).
--      {MK}: Ausgaben eines früheren Lerntags verfallen; Antwort in VERBINDLICHER Reihenfolge mit rang, faellig und dem Takt (misch_jede, misch_ab, stau).
--   2. neu {MT}: Stau = fällige − im Check-in > misch_stau_ab; dann jede misch_jede_stau-te (3) Bordkarte, ab misch_ab_stau (0) gelandeten Etappen.
--   3. neu {VT} + Trigger versuch_test_wdh (after insert on schule.versuch, nur Testversuche): richtige Testaufgabe (1. Versuch, ohne Tipp, Testart in
--      wdh_test_arten = Flugtest/Nachtragstest) bringt die gelandete Etappe IMMER eine Stufe nach vorn (fällig: bestandene Wiederholung mit Sternen/Ablegen;
--      nicht fällig: nur Sprung, ohne Sterne; letzte Stufe und nicht fällig: nichts); je Etappe und Testsitzung einmal.
--   4. Check-in kleiner: wdh_runde_max 12 -> 8, wdh_runde_max_bis_kl6 10 -> 6 (alt -> neu, neu -> nichts, sonst Abbruch). wdh_runde_min (6) bleibt.
--      Rücknahme: update schule.regel set wert = '12' where schluessel = 'wdh_runde_max'; update schule.regel set wert = '10' where schluessel = 'wdh_runde_max_bis_kl6';
--   Neue Regeln (fehlen -> anlegen): misch_jede_stau 3, misch_stau_ab 0, misch_ab_stau 0, wdh_test_arten ["blocktest"] (zuschaltbar nachtest, korrektur).
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
""" + '\n'.join(f"--   {f}  {st[f][0]} -> {st[f][1]}" for f in GEAENDERT) + '\n' + '\n'.join(f"--   neu {f}  {st[f][1]}" for f in NEU_FN) + f"""
-- Unverändert (Bezug): karte_wdh_ereignis, karte_buchen, misch_buchen, versuch_karte, wdh_runde_holen, wdh_runde_groesse, misch_gueltig, wdh_aufgabe_waehlen.
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s.
do $wd6$
declare
{dekl}
  fehler text[] := '{{}}'; z_f text[] := '{{}}'; z_tr text; d text; r record; v_k schule.karte_stand; n_neu int; n_alt int; n_l int := 0; n_bad int; n_regel int := 0;
  e_vor jsonb := '{{}}'; v_t jsonb; v_m jsonb; v_kurz text := ''; v_vorher jsonb; v_nachher jsonb;
  v_l bigint; v_a bigint; v_e bigint; v_lz text; v_fall text; v_ts bigint; v_ctx text; n_st int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array['schule.karte_stand', 'schule.misch_ausgabe', 'schule.wdh_runde', 'schule.wdh_runde_etappe', 'schule.regel', 'schule.sterne',
                           'schule.versuch', 'schule.testsitzung', 'schule.aufgabe'] loop
    if to_regclass(d) is null then fehler := fehler || format('Tabelle fehlt: %s', d); end if;
  end loop;
  for r in select * from (values ('versuch', 'testsitzung_id'), ('versuch', 'hilfe'), ('versuch', 'anlauf'), ('testsitzung', 'art'), ('aufgabe', 'pool'),
                                 ('aufgabe', 'zaehlt'), ('karte_stand', 'misch_ok_am'), ('karte_stand', 'wdh_ab'), ('karte_stand', 'wdh_lerntage')) x(t, s) loop
    if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.t and c.column_name = r.s) then
      fehler := fehler || format('Spalte fehlt: schule.%s.%s', r.t, r.s); end if;
  end loop;
  foreach d in array array['schule.wd_regel(text, integer)', 'schule.wdh_runde_groesse(bigint, integer)', 'schule.heute_tag(bigint)', 'schule.aufgabe_zaehlt(schule.aufgabe)',
                           'schule.lern_datum(bigint, timestamp with time zone)', 'schule.karte_faellig(schule.karte_stand)', 'schule.karte_wdh_ereignis()'] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Funktion fehlt: %s', d); end if;
  end loop;
{zust}
  z_tr := {TRIGGER_ZUSTAND};
  if z_tr = 'sonst' then fehler := fehler || text 'Trigger versuch_test_wdh vorhanden, aber nicht auf schule.versuch_test_wdh() oder abgeschaltet'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(z_f || z_tr) x where x = 'neu');
    n_alt := (select count(*) from unnest(z_f || z_tr) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: Funktionen %s, Trigger %s', array_to_string(z_f, ','), z_tr); end if;
  end if;
  -- neue Regeln: fehlen -> anlegen; vorhanden -> gültig?
  for r in select g.k, g.lo, g.hi, x.wert from (values
{regeln}) g(k, w, lo, hi, h) join schule.regel x on x.schluessel = g.k loop
    if r.lo is null then
      if jsonb_typeof(r.wert) is distinct from 'array' or exists (select 1 from jsonb_array_elements(r.wert) y where jsonb_typeof(y) <> 'string' or not (y #>> '{{}}') = any({arten})) then
        fehler := fehler || format('Regel %s hat einen ungültigen Wert %s (erlaubt: Liste aus %s)', r.k, r.wert, {arten}); end if;
    elsif jsonb_typeof(r.wert) is distinct from 'number' or (r.wert #>> '{{}}')::numeric not between r.lo and r.hi or (r.wert #>> '{{}}')::numeric <> trunc((r.wert #>> '{{}}')::numeric) then
      fehler := fehler || format('Regel %s hat einen ungültigen Wert %s (erlaubt ganze Zahl %s–%s)', r.k, r.wert, r.lo, r.hi); end if;
  end loop;
  -- Check-in-Obergrenzen: alt -> neu, neu -> nichts, sonst Abbruch (Rücknahme: alte Werte zurücksetzen)
  for r in select x.k, x.alt, x.neu, g.wert from (values {RUNDE_WERTE}) x(k, alt, neu) left join schule.regel g on g.schluessel = x.k loop
    if r.wert is null or jsonb_typeof(r.wert) <> 'number' or (r.wert #>> '{{}}')::numeric not in (r.alt, r.neu) then
      fehler := fehler || format('Regel %s hat den Wert %s (erwartet %s oder %s)', r.k, r.wert, r.alt, r.neu); end if;
  end loop;
  if schule.wd_regel('wdh_runde_min', 6) > {min(n for _, _, n in RUNDE)} then fehler := fehler || format('wdh_runde_min %s größer als die neue Obergrenze', schule.wd_regel('wdh_runde_min', 6)); end if;
  if cardinality(fehler) > 0 then raise exception 'WD-6 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  v_vorher := {VORHER};
  insert into schule.regel (schluessel, wert, hinweis) select g.k, g.w, g.h from (values
{regeln}) g(k, w, lo, hi, h) order by g.k on conflict (schluessel) do nothing;
  get diagnostics n_regel = row_count;
{RUNDE_SETZEN}
  if n_alt = 0 then
    v_kurz := 'Funktionen und Trigger schon eingespielt, nichts geändert;';
  else
{anlegen}
{ersetzen}
    execute $wdx${TRIGGER}$wdx$;
    execute $wdx$comment on trigger versuch_test_wdh on schule.versuch is 'WD-6: richtige Testaufgabe auf fälliger Etappe = bestandene Wiederholung'$wdx$;
    v_kurz := 'eingespielt;';
  end if;
  v_kurz := v_kurz || format(' Regeln angelegt: %s;', n_regel);
  if {nachher} then
    raise exception 'WD-6 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen (md5 oder Eigenschaften)'; end if;
  v_nachher := {NACHHER};
{SELBST}"""
    if probe:
        s += PROBE_TEST
        s += ("  raise exception 'WD-6 PROBELAUF bestanden – {Änderung: %, Lernende geprüft: %, vorher: %, nachher: %}%  ALLES zurückgerollt (nichts eingespielt)', "
              "case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_l, v_vorher, v_nachher, v_kurz;\n")
    else:
        s += ("  if n_alt = 0 and n_regel = 0 then raise notice 'WD-6 schon eingespielt, nichts geändert (% Lernende geprüft)', n_l;\n"
              "  else raise notice 'WD-6 eingespielt – % % Lernende geprüft; vorher: %; nachher: %', v_kurz, n_l, v_vorher, v_nachher; end if;\n")
    s += 'end $wd6$;\n'
    return s


MD5_LESEN = """-- WD-6: Stand live gegenlesen (reine SELECT-Abfrage, ändert nichts). Erzeugt von tools/tests/wd6_einspielen.py.
-- Vor dem Einspielen erwartet: md5 „alt“ laut Kopf von wd6_einspielen.sql; misch_takt, versuch_test_wdh, Trigger und neue Regeln: keine Zeile.
select 'funktion' as art, p.oid::regprocedure::text as name, md5(p.prosrc) as wert
  from pg_proc p
 where p.oid in (""" + ', '.join(f"to_regprocedure({sq(f)})" for f in GEAENDERT + NEU_FN) + """)
union all
select 'trigger', t.tgname, t.tgfoid::regprocedure::text || ' ' || t.tgenabled from pg_trigger t
 where t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_test_wdh'
union all
select 'regel', r.schluessel, r.wert::text from schule.regel r
 where r.schluessel in ('misch_jede', 'misch_jede_bis_kl6', 'misch_ab_gelandet', 'wdh_runde_max', 'wdh_runde_max_bis_kl6', """ + ', '.join(sq(k) for k, *_ in NEUE_REGELN) + """)
 order by 1, 2;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'wd6_einspielen.sql': e, AUS / 'wd6_probe.sql': paket(True), AUS / 'wd6_md5_lesen.sql': MD5_LESEN}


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
    if not pruefen:
        for f, (a, n) in stand().items():
            print(f'{f}: {a} -> {n}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
