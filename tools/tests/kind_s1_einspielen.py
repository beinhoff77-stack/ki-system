"""KIND-S1 – lesende Zusatzfelder für die Kind-Seite des Lehrers (App 0.99.6). Abwärtsverträglich: nur neue Felder, bestehende unverändert.

1. api.schule_lernstand: neues Feld tage (letzte 14 Ortstage des Kindes einschließlich heute: datum, lerntag, bordkarten, richtig, mit_tipp,
   etappen_gelandet, fluege_bestanden) und neues Feld landungen (je Etappe die gespeicherte Landung). Eingebaut an GENAU EINER Stelle: vor 'woche'.
2. schule.reise_karte: je Flug test_offen (aus schule.thema_stufe – dieselbe Quelle wie die Lehrplan-Matrix), kann_schon_am und wdh_gesetzt_am
   (soweit gespeichert: karte_stand.gesetzt_am / wdh_gesetzt_am). Eingebaut an GENAU EINER Stelle: nach 'golden'.
Ortstag = schule.lern_datum(kind, zeit) bzw. schule.heute_tag(kind) (Zeitzone des Kindes; dieselbe Regel wie Wiederholung, Cockpit, Tagesbudget).
Nicht angefasst: etappen_stand, karte_landet, test_starten_intern, karte_buchen, thema_stufe und alle anderen Funktionen.

Erzeugt
  supabase/migrations/20261224_kind_s1.sql = tools/tests/aus/kind_s1_einspielen.sql
  tools/tests/aus/kind_s1_probe.sql          rollt ALLES zurück; Beispielwerte je Kind (nur ID), Meldung < 600 Zeichen
  tools/tests/aus/kind_s1_lesen.sql          nur SELECT: Stand der zwei Stellen (md5, Anker je Anzahl) und Vorschau der neuen Felder je Kind
Aufruf:  python3 -I tools/tests/kind_s1_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20261224_kind_s1.sql'

LS = 'api.schule_lernstand(text, jsonb)'
RK = 'schule.reise_karte(bigint)'
LS_ANKER = ("'woche', (select jsonb_build_object('aufgaben', count(*), 'richtig', count(*) filter (where v.richtig), "
            "'mit_tipp', count(*) filter (where v.hilfe > 0))")
LS_NEU = "'tage', schule.kind_s1_tage(v_l, null), 'landungen', schule.kind_s1_landungen(v_l), /* KIND-S1 */\n    " + LS_ANKER
RK_ANKER = "'stempel', v_stempel is not null, 'stempel_am', v_stempel, 'golden', v_golden,"
RK_NEU = (RK_ANKER + " 'test_offen', coalesce((v_stufe->>'test_offen')::boolean, false), /* KIND-S1 */\n"
          "        'kann_schon_am', schule.kind_s1_flug_gesetzt(p_l, v_e)->'kann_schon_am', 'wdh_gesetzt_am', schule.kind_s1_flug_gesetzt(p_l, v_e)->'wdh_gesetzt_am',")


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def sq(s):
    return "'" + str(s).replace("'", "''") + "'"


def zahl(ausdruck, text):
    return f"((length({ausdruck}) - length(replace({ausdruck}, {sq(text)}, ''))) / {len(text)})"


TAGE = ('schule.kind_s1_tage(bigint, date)',
        "create or replace function schule.kind_s1_tage(p_l bigint, p_bis date)\n returns jsonb language sql stable set search_path to '' set jit to 'off'\n", """
  -- KIND-S1: die 14 Ortstage des Kindes bis p_bis (null = heute im Ort des Kindes, schule.heute_tag) einschließlich.
  -- bordkarten/richtig/mit_tipp: dieselbe Zählung wie das Feld woche (alle Antwortzeilen von schule.versuch), nur je Ortstag (schule.lern_datum).
  -- lerntag: es gibt eine Zeile in schule.lerntag mit diesem Datum (wie das Feld lerntage).
  -- etappen_gelandet: eigene Landungen (Regel wie ZD-S2: sitzt, nicht gesetzt, landung_art, landung.am = sitzt_am) mit sitzt_am an diesem Ortstag –
  --   karte_stand kennt je Etappe nur die LETZTE Landung; frühere Landungen derselben Etappe fehlen.
  -- fluege_bestanden: Flugtests (blocktest/korrektur), abgeschlossen an diesem Ortstag, flug_geschafft.
  with b as (select coalesce(p_bis, schule.heute_tag(p_l)) bis),
  d as (select (b.bis - g)::date datum from b, generate_series(0, 13) g),
  v as (select schule.lern_datum(p_l, x.am) tag, count(*)::int n, (count(*) filter (where x.richtig))::int r, (count(*) filter (where x.hilfe > 0))::int t
          from schule.versuch x, b
         where x.lernender_id = p_l and x.am >= (b.bis - 15)::timestamp at time zone 'UTC' and x.am < (b.bis + 2)::timestamp at time zone 'UTC'
         group by 1),
  k as (select schule.lern_datum(p_l, ks.sitzt_am) tag, count(*)::int n from schule.karte_stand ks, b
         where ks.lernender_id = p_l and ks.sitzt and ks.gesetzt_am is null and ks.landung_art is not null
           and (ks.landung->>'am') is not null and (ks.landung->>'am')::timestamptz = ks.sitzt_am
           and ks.sitzt_am >= (b.bis - 15)::timestamp at time zone 'UTC' group by 1),
  f as (select schule.lern_datum(p_l, t.abgeschlossen_am) tag, count(*)::int n from schule.testsitzung t, b
         where t.lernender_id = p_l and t.status = 'abgeschlossen' and t.art in ('blocktest', 'korrektur') and t.flug_geschafft
           and t.abgeschlossen_am >= (b.bis - 15)::timestamp at time zone 'UTC' group by 1)
  select coalesce(jsonb_agg(jsonb_build_object('datum', d.datum,
           'lerntag', exists (select 1 from schule.lerntag lt where lt.lernender_id = p_l and lt.datum = d.datum),
           'bordkarten', coalesce(v.n, 0), 'richtig', coalesce(v.r, 0), 'mit_tipp', coalesce(v.t, 0),
           'etappen_gelandet', coalesce(k.n, 0), 'fluege_bestanden', coalesce(f.n, 0)) order by d.datum), '[]'::jsonb)
    from d left join v on v.tag = d.datum left join k on k.tag = d.datum left join f on f.tag = d.datum;
""", 'KIND-S1: die letzten 14 Ortstage eines Kindes (Bordkarten, richtig, Lerntag, eigene Landungen, bestandene Flugtests) – nur lesen')

LANDUNGEN = ('schule.kind_s1_landungen(bigint)',
             "create or replace function schule.kind_s1_landungen(p_l bigint)\n returns jsonb language sql stable set search_path to '' set jit to 'off'\n", """
  -- KIND-S1: je Etappe die GESPEICHERTEN Landungen: {"<einheit_id>": {"<lernziel>": [ … ]}}. Gespeichert ist nur die letzte Landung je Etappe
  -- (karte_stand.sitzt_am, landung_art, landung, gesetzt_am, wdh_gesetzt_am); frühere Landungen derselben Etappe gibt es in keiner Tabelle
  -- (wird nicht rekonstruiert). eigene = selbst gelandet (Regel wie ZD-S2), gesetzt = „Kann er“ gesetzt.
  select coalesce(jsonb_object_agg(q.e, q.j), '{}'::jsonb) from (
    select ks.einheit_id::text e, jsonb_object_agg(ks.lernziel, jsonb_build_array(jsonb_strip_nulls(jsonb_build_object(
             'am', ks.sitzt_am, 'tag', schule.lern_datum(p_l, ks.sitzt_am), 'art', ks.landung_art,
             'eigene', ks.gesetzt_am is null and ks.landung_art is not null and (ks.landung->>'am') is not null and (ks.landung->>'am')::timestamptz = ks.sitzt_am,
             'gesetzt_am', ks.gesetzt_am, 'wdh_gesetzt_am', ks.wdh_gesetzt_am, 'landung', ks.landung)))) j
      from schule.karte_stand ks where ks.lernender_id = p_l and ks.sitzt and ks.sitzt_am is not null
     group by ks.einheit_id) q;
""", 'KIND-S1: gespeicherte Landungen je Etappe eines Kindes (nur die letzte je Etappe ist gespeichert) – nur lesen')

GESETZT = ('schule.kind_s1_flug_gesetzt(bigint, bigint)',
           "create or replace function schule.kind_s1_flug_gesetzt(p_l bigint, p_e bigint)\n returns jsonb language sql stable set search_path to '' set jit to 'off'\n", """
  -- KIND-S1: wann „Kann er“ (gesetzt) bzw. „Kann er – aber wiederholen“ für einen Flug gesetzt wurde, soweit gespeichert: frühestes gesetzt_am bzw.
  -- wdh_gesetzt_am der Etappen des Flugs. Etappen, die schon vorher saßen, bekommen beim „Kann er“ kein gesetzt_am – ist keine Etappe gesetzt, null.
  select jsonb_build_object('kann_schon_am', min(ks.gesetzt_am), 'wdh_gesetzt_am', min(ks.wdh_gesetzt_am))
    from schule.karte_stand ks where ks.lernender_id = p_l and ks.einheit_id = p_e;
""", 'KIND-S1: Datum „Kann er“ / „Kann er – aber wiederholen“ eines Flugs (soweit gespeichert) – nur lesen')

NEU = [TAGE, LANDUNGEN, GESETZT]
STELLEN = [(LS, LS_ANKER, LS_NEU), (RK, RK_ANKER, RK_NEU)]
# Live-Stand vor dem Einspielen (Lese-Datei kind_s1_lesen.sql an der echten Datenbank, 03.12.)
LIVE_MD5 = {LS: 'e1576bedfd35ac4b9b9a18dae1f4fa06', RK: '83b4bcd8ca47f71095f7c83e60dacbcd'}


def stand():
    return {f: md5(t) for f, _, t, _ in NEU}


def paket(probe, live=None):
    live = live or LIVE_MD5
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- KIND-S1 – lesende Zusatzfelder für die Kind-Seite des Lehrers ({titel}).
-- Erzeugt von tools/tests/kind_s1_einspielen.py – nicht von Hand ändern. Test: tools/tests/kind_s1_test.py. Schnittstelle: inhalte/plan/kind-s1-schnittstelle.md.
-- Neu (nur lesen, jit off): """ + ', '.join(f'{f} (md5 {st[f]})' for f in st) + f"""
-- Geändert an je GENAU EINER Stelle (Anker genau einmal, sonst Abbruch), jit off für die beiden Funktionen:
--   {LS}: vor 'woche' die Felder tage und landungen
--   {RK}: nach 'golden' je Flug test_offen, kann_schon_am, wdh_gesetzt_am
-- Bestehende Felder bleiben unverändert. Weiche: alles alt -> einbauen; alles neu -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion;
-- lock_timeout 3 s. Kein DROP, kein DELETE, kein Trigger, keine Daten.
do $ks1$
declare fehler text[] := '{{}}'; z text[] := '{{}}'; d text; r record; v_kurz text := ''; n_alt int; n_neu int; v_md5 jsonb := '{{}}'::jsonb; v_x jsonb; v_t jsonb;
  v_vor jsonb; v_nach jsonb; n_k int := 0;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array[{sq(LS)}, {sq(RK)}, 'schule.lern_datum(bigint, timestamp with time zone)', 'schule.heute_tag(bigint)', 'schule.thema_stufe(bigint, bigint)'] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if exists (select 1 from (values ('karte_stand', 'gesetzt_am'), ('karte_stand', 'wdh_gesetzt_am'), ('karte_stand', 'landung_art'), ('karte_stand', 'landung'),
                                   ('testsitzung', 'abgeschlossen_am'), ('testsitzung', 'flug_geschafft'), ('lerntag', 'datum')) c(t, s)
              where not exists (select 1 from information_schema.columns x where x.table_schema = 'schule' and x.table_name = c.t and x.column_name = c.s)) then
    fehler := fehler || text 'Voraussetzung fehlt: Spalten in karte_stand/testsitzung/lerntag'; end if;
  if cardinality(fehler) > 0 then raise exception 'KIND-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
"""
    for i, (f, kopf, t, k) in enumerate(NEU):
        s += f"""  z := z || case when to_regprocedure({sq(f)}) is null then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(st[f])} then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text '{f} vorhanden, aber nicht im geprüften Stand'; end if;
"""
    for f, a, n in STELLEN:
        s += f"""  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure({sq(f)}));
  v_md5 := v_md5 || jsonb_build_object({sq(f)}, md5(d));
  z := z || case when {zahl('d', n)} = 1 and position('KIND-S1' in replace(d, {sq(n)}, '')) = 0 then 'neu'
                 when {zahl('d', a)} = 1 and position('KIND-S1' in d) = 0 then 'alt' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || format('%s: Stelle nicht genau einmal (md5 %s)', {sq(f)}, md5(d)); end if;
  -- harte Bindung: vorher genau {live[f]}; Zweitlauf: Zurückersetzen der einen Stelle ergibt genau diesen Stand
  if z[cardinality(z)] = 'alt' and md5(d) <> {sq(live[f])} then
    fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet {live[f]})', {sq(f)}, md5(d)); end if;
  if z[cardinality(z)] = 'neu' and md5(replace(d, {sq(n)}, {sq(a)})) <> {sq(live[f])} then
    fehler := fehler || format('%s: neuer Stand passt nicht zum geprüften (md5 %s)', {sq(f)}, md5(d)); end if;
"""
    s += """  n_alt := (select count(*) from unnest(z) x where x = 'alt'); n_neu := (select count(*) from unnest(z) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  if cardinality(fehler) > 0 then raise exception 'KIND-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Reisekarte vorher (für den Vergleich: bestehende Felder unverändert)
  v_vor := (select coalesce(jsonb_object_agg(l.id, schule.reise_karte(l.id)), '{}'::jsonb) from schule.lernender l where l.aktiv);
  if n_alt = 0 then v_kurz := 'schon eingespielt, nichts geändert';
  else
"""
    for f, kopf, t, k in NEU:
        s += f"""    execute $ks1x${kopf}as $function${t}$function$
$ks1x$;
    execute $ks1x$revoke all on function {f} from public$ks1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ks1x$revoke all on function {f} from anon$ks1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ks1x$revoke all on function {f} from authenticated$ks1x$; end if;
    execute $ks1x$comment on function {f} is {sq(k)}$ks1x$;
"""
    for f, a, n in STELLEN:
        s += f"""    execute replace(pg_get_functiondef(to_regprocedure({sq(f)})), {sq(a)}, {sq(n)});
    execute $ks1x$alter function {f} set jit to 'off'$ks1x$;
"""
    s += """    v_kurz := 'eingespielt';
  end if;
  -- Selbstprüfung: Stellen da, Funktionen im Stand, Reisekarte je aktivem Kind: alle bisherigen Felder unverändert, neue Felder da; Lernstand-Teile je Kind
"""
    for f, a, n in STELLEN:
        s += f"""  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure({sq(f)}));
  if {zahl('d', n)} <> 1 then raise exception 'KIND-S1 ABBRUCH – nichts geändert: %% nicht umgestellt', {sq(f)}; end if;
  v_md5 := jsonb_set(v_md5, array[{sq(f)}], to_jsonb((v_md5->>{sq(f)}) || ' -> ' || md5(d)));
""".replace('%%', '%')
    s += ''.join(f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(st[f])} then
    raise exception 'KIND-S1 ABBRUCH – nichts geändert: {f} nicht im Stand'; end if;
""" for f in st)
    s += """  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_nach := schule.reise_karte(r.id);
    -- ohne die neuen Felder je Flug muss die Reisekarte gleich sein wie vorher
    if (select jsonb_set(v_nach, '{kontinente}', coalesce((select jsonb_agg(jsonb_set(k, '{fluege}', coalesce((select jsonb_agg(f - array['test_offen', 'kann_schon_am', 'wdh_gesetzt_am'] order by o)
                                         from jsonb_array_elements(k->'fluege') with ordinality q(f, o)), '[]'::jsonb)) order by ko)
                                         from jsonb_array_elements(v_nach->'kontinente') with ordinality p(k, ko)), '[]'::jsonb))) is distinct from v_vor->(r.id::text)
       and n_alt > 0 then
      raise exception 'KIND-S1 ABBRUCH – nichts geändert: Reisekarte für Kind % hat bisherige Felder geändert', r.id; end if;
    if exists (select 1 from jsonb_array_elements(v_nach->'kontinente') k, jsonb_array_elements(k->'fluege') f where not f ? 'test_offen') then
      raise exception 'KIND-S1 ABBRUCH – nichts geändert: Reisekarte für Kind % ohne test_offen', r.id; end if;
    v_t := schule.kind_s1_tage(r.id, null);
    if jsonb_array_length(v_t) <> 14 or (v_t->13->>'datum')::date <> schule.heute_tag(r.id) then
      raise exception 'KIND-S1 ABBRUCH – nichts geändert: tage für Kind % unstimmig', r.id; end if;
    n_k := n_k + 1;
    v_kurz := v_kurz || format('; K%s: LT %s, BK %s (h %s), gel %s, FT %s, Land %s, to %s, ks %s', r.id,
      (select count(*) from jsonb_array_elements(v_t) x where (x->>'lerntag')::boolean), (select sum((x->>'bordkarten')::int) from jsonb_array_elements(v_t) x),
      v_t->13->>'bordkarten', (select sum((x->>'etappen_gelandet')::int) from jsonb_array_elements(v_t) x),
      (select sum((x->>'fluege_bestanden')::int) from jsonb_array_elements(v_t) x),
      (select count(*) from jsonb_each(schule.kind_s1_landungen(r.id)) e, jsonb_each(e.value) l),
      (select count(*) from jsonb_array_elements(v_nach->'kontinente') k, jsonb_array_elements(k->'fluege') f where (f->>'test_offen')::boolean),
      (select count(*) from jsonb_array_elements(v_nach->'kontinente') k, jsonb_array_elements(k->'fluege') f where f->>'kann_schon_am' is not null));
  end loop;
"""
    if probe:
        s += ("  raise exception '%', left(format('KIND-S1 PROBELAUF bestanden – md5 %s – %s (LT Lerntage, BK Bordkarten, h heute, gel eigene Landungen, "
              "FT Flugtests – je 14 Ortstage; Land gespeicherte Landungen, to test_offen, ks Kann-er-Datum) – ALLES zurückgerollt', v_md5, v_kurz), 590);\n")
    else:
        s += "  raise notice 'KIND-S1 % (md5 vorher -> nachher %)', v_kurz, v_md5;\n"
    return s + 'end $ks1$;\n'


def lesen():
    teile = ',\n  '.join(f"""{sq(f)}, (select jsonb_build_object('md5', md5(p.prosrc), 'anker', {zahl('p.prosrc', a)}, 'neu', {zahl('p.prosrc', n)},
              'jit', p.proconfig) from pg_proc p where p.oid = to_regprocedure({sq(f)}))""" for f, a, n in STELLEN)
    return f"""-- KIND-S1: Stand vor dem Einspielen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/kind_s1_einspielen.py.
-- Je geänderter Funktion: md5, wie oft der Anker und die neue Stelle vorkommen (vor dem Einspielen 1/0), Einstellungen. Je aktivem Kind (nur ID):
-- Ortstag heute, Zeitzone gesetzt?, Versuche/Lerntage der letzten 14 Ortstage (dieselbe Rechnung wie das neue Feld tage, hier ausgeschrieben),
-- gespeicherte Landungen, Flüge mit „Kann er“-Datum.
select jsonb_build_object(
  {teile},
  'kinder', (select coalesce(jsonb_agg(jsonb_build_object('id', l.id, 'zeitzone_gesetzt', l.zeitzone is not null, 'heute', schule.heute_tag(l.id),
       'versuche_14_ortstage', (select count(*) from schule.versuch v where v.lernender_id = l.id and schule.lern_datum(l.id, v.am) > schule.heute_tag(l.id) - 14),
       'lerntage_14', (select count(distinct lt.datum) from schule.lerntag lt where lt.lernender_id = l.id and lt.datum > schule.heute_tag(l.id) - 14),
       'lerntag_ohne_versuch_14', (select count(distinct lt.datum) from schule.lerntag lt where lt.lernender_id = l.id and lt.datum > schule.heute_tag(l.id) - 14
                                      and not exists (select 1 from schule.versuch v where v.lernender_id = l.id and schule.lern_datum(l.id, v.am) = lt.datum)),
       'versuchstage_ohne_lerntag_14', (select count(distinct schule.lern_datum(l.id, v.am)) from schule.versuch v where v.lernender_id = l.id
                                           and schule.lern_datum(l.id, v.am) > schule.heute_tag(l.id) - 14
                                           and not exists (select 1 from schule.lerntag lt where lt.lernender_id = l.id and lt.datum = schule.lern_datum(l.id, v.am))),
       'landungen_gespeichert', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and k.sitzt_am is not null),
       'fluege_mit_gesetzt_am', (select count(distinct k.einheit_id) from schule.karte_stand k where k.lernender_id = l.id and k.gesetzt_am is not null))
       order by l.id), '[]'::jsonb) from schule.lernender l where l.aktiv))::text kind_s1;
"""


def dateien(live=None):
    e = paket(False, live)
    return {MIGRATION: e, AUS / 'kind_s1_einspielen.sql': e, AUS / 'kind_s1_probe.sql': paket(True, live), AUS / 'kind_s1_lesen.sql': lesen()}


def main():
    if '--variante' in sys.argv:   # nur für Tests: Paket und Probe mit anderem Ausgangs-md5 (lernstand, reise_karte) in ein temporäres Verzeichnis
        i = sys.argv.index('--variante')
        ziel = Path(sys.argv[i + 3]).resolve()
        assert ziel != AUS.resolve()
        ziel.mkdir(parents=True, exist_ok=True)
        for pfad, inhalt in dateien({LS: sys.argv[i + 1], RK: sys.argv[i + 2]}).items():
            if pfad != MIGRATION:
                (ziel / pfad.name).write_text(inhalt, encoding='utf-8')
        return 0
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
