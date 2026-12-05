"""WDH-R3 „Zurückgeben“ – einmalige Rückgabe verlorener Wiederholungs-Stufen (Entscheidung des Nutzers 5.12.2026).

Ursache: schule.plan_setzen_intern ruft beim Setzen eines fertigen Flugs auf „wiederholen“ schule.flug_wieder_wdh auf; die setzt ALLE sitzenden Etappen des Flugs
auf wdh_stufe 0 zurück (ohne Warnung). Der Stand davor steht im Protokoll: schule.route_aenderung.ereignis -> 'karten' [] -> 'vorher' (karte_lage).
Dieses Paket gibt die verlorenen Stufen einmalig zurück:
  - Einträge werden über Merkmale gefunden (anlass 'plan', karten[].vorher.wdh_stufe > 0) UND gegen die erwarteten ids/Zahlen geprüft; jede Abweichung = Abbruch.
  - je Etappe: verloren = vorher.wdh_stufe; neu = min(4, heutige Stufe + verloren); nie ablegen, nie senken.
  - nur Etappen, die heute sitzen, seit dem Eintrag nicht neu gelandet sind (sitzt_am wie vorher.sitzt_am), nicht abgelegt sind, nicht in der heutigen offenen Runde stehen
    und deren Rücksetzen nachweisbar ist (wdh_ab nicht vor dem Eintrag).
  - Fälligkeit nie früher als bisher (Regel wie WDH-R1: der Fälligkeitspunkt rückt um die Differenz der Standardabstände 1,3,7,14,30 nach hinten; schon fällige warten ab jetzt die Differenz).
  - KEINE Sterne (sie hat das Kind für die damals bestandenen Wiederholungen bekommen). wdh_sprung und wdh_erlass bleiben unverändert (flug_wieder_wdh fasst sie ebenfalls nicht an).
  - Geändert werden NUR wdh_stufe, wdh_lerntage, faellig_am und – nur bei schon fälligen Etappen – wdh_ab.
Welche Einträge: Liste v_wahl im Paketkopf. Standard: nur 272 (eindeutig ungewollt). 274 und 108 sind getrennt zuwählbar (siehe inhalte/plan/wdh-r3-beschreibung.md).
Erzeugt
  supabase/migrations/20261230_wdh_r3.sql = tools/tests/aus/wdh_r3_einspielen.sql   Einspielen
  tools/tests/aus/wdh_r3_probe.sql        Probelauf: rollt ALLES zurück, meldet je Kind und je Eintrag
  tools/tests/aus/wdh_r3_ruecknahme.sql   Rücknahme aus der Sicherung (nur unveränderte Etappen)
Aufruf:  python3 -I tools/tests/wdh_r3_einspielen.py [--pruefen]   |  --variante <json> <Ziel> (nur Tests)
"""
import hashlib
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20261230_wdh_r3.sql'
LAUF = 'wdh_r3'
TABELLE = 'schule.wdh_zurueckgabe_sicherung'
KIND1 = 1                  # Kind-ID von Kind 1 (Gegenprüfung 1459: hart geprüft)
KIND2 = 2                  # Kind-ID von Kind 2 (wie WDH-R1, bestätigt)
UEBT_MINUTEN = 15
WAHL = [272]               # Standard: nur was eindeutig ungewollt ist
SPALTEN = ['wdh_stufe', 'wdh_lerntage', 'faellig_am', 'wdh_ab']
# erwartete Protokolleinträge (Datenbank-Stand 5.12.2026, nur Zahlen): id, Einheiten, Karten, Karten mit Stufe > 0, Summe der Stufen, Zeit (UTC), Kopf (Teilmenge von ereignis)
ERWARTET = [
    {'id': 108, 'kind': 2, 'einheiten': [2], 'karten': 8, 'mit': 1, 'summe': 2, 'am': '2026-11-20 12:53:49', 'kopf': {'fertig_durch_abwahl': 1}},
    {'id': 272, 'kind': 1, 'einheiten': [1], 'karten': 13, 'mit': 12, 'summe': 30, 'am': '2026-11-28 05:46:54',
     'kopf': {'entfernt': 0, 'wieder_offen': 0, 'karten_zurueck': 0, 'fertig_durch_abwahl': 0}},
    {'id': 274, 'kind': 2, 'einheiten': [93], 'karten': 7, 'mit': 3, 'summe': 5, 'am': '2026-11-28 08:34:38', 'kopf': {'wieder_offen': 1}},
]
# Live-md5 (an der Datenbank gelesen 5.12.; dieselben wie WDH-R1)
LIVE = {'schule.karte_wdh_ereignis()': '80e2d20d3df01cae6795a2be342f19ad', 'schule.karte_faellig(schule.karte_stand)': '3f038037554a0c27ab57cbac48c8ca21',
        'schule.karte_wdh_in(schule.karte_stand)': '39d2e6f2603760e7d5056c44d68684f7', 'schule.wdh_runde_sperre(bigint)': 'a6640129fbcb9d27acdc97eb0cd7f65a'}
# Trigger auf karte_stand, die ohne Spaltenliste laufen dürfen, weil sie nur auf Antworten reagieren (richtig/falsch): WDH-R1 kennt nur den ersten, WDH-R2 bringt den zweiten
ERLAUBTE_TRIGGER = ['schule.karte_wdh_ereignis()', 'schule.karte_wdh_zaehler()']


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def sq(s):
    return "'" + str(s).replace("'", "''") + "'"


# Protokolleinträge nach Merkmalen: Plan-Schritt mit mindestens einer Karte, die vorher eine Wiederholungs-Stufe > 0 hatte
EINTRAEGE = """select a.id, a.lernender_id, a.am, a.ereignis from schule.route_aenderung a
        where a.anlass = 'plan' and jsonb_typeof(a.ereignis->'karten') = 'array'
          and exists (select 1 from jsonb_array_elements(a.ereignis->'karten') x
                       where jsonb_typeof(x->'vorher') = 'object' and coalesce((x->'vorher'->>'wdh_stufe')::int, 0) > 0)"""

# je Karte der Einträge (nur mit Stufe > 0 vorher) die Lage heute und der Grund (ok = wird zurückgegeben)
KARTEN = """select e.id eid, e.lernender_id l, (x->>'einheit_id')::bigint einheit_id, x->>'lernziel' lernziel, (x->'vorher'->>'wdh_stufe')::int verloren,
          k.wdh_stufe alt_stufe,
          case when k.lernender_id is null then 'karte_fehlt'
               when exists (select 1 from @TABELLE@ z where z.lauf = '@LAUF@' and z.lernender_id = e.lernender_id and z.einheit_id = (x->>'einheit_id')::bigint and z.lernziel = x->>'lernziel') then 'schon'
               when not coalesce((x->'vorher'->>'sitzt')::boolean, false) then 'vorher_nicht_gelandet'
               when not k.sitzt then 'nicht_gelandet'
               when k.sitzt_am is distinct from (x->'vorher'->>'sitzt_am')::timestamptz then 'neu_gelandet'
               when exists (select 1 from schule.abgelegt g where g.lernender_id = e.lernender_id and g.bezug = 'etappe:' || (x->>'einheit_id') || ':' || (x->>'lernziel')) then 'abgelegt'
               when exists (select 1 from schule.route_aenderung a2 cross join lateral jsonb_array_elements(a2.ereignis->'karten') x2
                             where a2.anlass = 'plan' and a2.lernender_id = e.lernender_id and a2.id <> e.id and (a2.am, a2.id) > (e.am, e.id)
                               and (x2->>'einheit_id')::bigint = (x->>'einheit_id')::bigint and x2->>'lernziel' = x->>'lernziel'
                               and jsonb_typeof(x2->'vorher') = 'object' and coalesce((x2->'vorher'->>'wdh_stufe')::int, 0) > 0) then 'spaeter_zurueckgesetzt'
               when k.wdh_ab is null then 'ohne_wdh_ab'
               when k.wdh_ab < e.am then 'kein_reset_nachweis'
               when exists (select 1 from schule.wdh_runde_etappe re join schule.wdh_runde w on w.lernender_id = re.lernender_id and w.tag = re.tag
                             where re.lernender_id = e.lernender_id and re.einheit_id = (x->>'einheit_id')::bigint and re.lernziel = x->>'lernziel'
                               and re.tag = schule.heute_tag(e.lernender_id) and re.bearbeitet_am is null and w.fertig_am is null) then 'in_runde'
               when k.wdh_stufe >= 4 then 'obergrenze'
               else 'ok' end grund,
          least((x->'vorher'->>'wdh_stufe')::int, 4 - coalesce(k.wdh_stufe, 4)) n,
          -- WDH-R1-Anspruch (eigene Landung, Art direkt/sauber, nicht gesetzt, nicht wieder gelandet, Vermerk vor_wd6 oder keiner), der wegen Stufe 0 offen blieb
          coalesce(k.landung_art in ('direkt', 'sauber') and (k.wdh_erlass is null or k.wdh_erlass = '{"vor_wd6": true}'::jsonb)
                   and k.gesetzt_am is null and k.wdh_gesetzt_am is null and not coalesce((k.landung->>'wieder_gelandet')::boolean, false)
                   and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am, false) r1
     from (@EINTRAEGE@) e cross join lateral jsonb_array_elements(e.ereignis->'karten') x
     left join schule.karte_stand k on k.lernender_id = e.lernender_id and k.einheit_id = (x->>'einheit_id')::bigint and k.lernziel = x->>'lernziel'
    where jsonb_typeof(x->'vorher') = 'object' and (x->'vorher'->>'wdh_stufe')::int > 0"""
KARTEN_REC = "jsonb_to_recordset(v_k) as c(eid bigint, l bigint, einheit_id bigint, lernziel text, verloren int, alt_stufe int, grund text, n int, r1 boolean)"

# fällig in den nächsten 1–5 / 6–10 / 11–20 / >20 Lerntagen (schule.karte_wdh_in) je Kind – als Text a/b/c/d (wie WDH-R1)
BUCKETS = """(select count(*) filter (where w between 1 and 5) || '/' || count(*) filter (where w between 6 and 10) || '/' || count(*) filter (where w between 11 and 20)
                || '/' || count(*) filter (where w > 20) from (select schule.karte_wdh_in(k) w from schule.karte_stand k where k.lernender_id = KIND and k.sitzt) q)"""


def ersetzen(t):
    return t.replace('@KARTEN@', KARTEN).replace('@EINTRAEGE@', EINTRAEGE).replace('@TABELLE@', TABELLE).replace('@LAUF@', LAUF)


def erwartet_sql(erw):
    return ',\n         '.join(f"({e['id']}, {e['kind']}, array[{', '.join(str(x) for x in e['einheiten'])}]::bigint[], {e['karten']}, {e['mit']}, {e['summe']}, "
                              f"{sq(e['am'])}, {sq(json.dumps(e['kopf'], sort_keys=True))}::jsonb)" for e in sorted(erw, key=lambda e: e['id']))


def paket(probe, live=None, erw=None, wahl=None):
    live = live or LIVE
    erw = erw or ERWARTET
    wahl = WAHL if wahl is None else wahl
    ids = sorted(e['id'] for e in erw)
    voraus = ''.join(f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(m)} then
    fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet {m})', {sq(f)}, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)}))); end if;
""" for f, m in live.items())
    spalten = ', '.join(sq(s) for s in SPALTEN)
    erlaubt = ', '.join(f'coalesce(to_regprocedure({sq(f)})::oid, 0)' for f in ERLAUBTE_TRIGGER)
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- WDH-R3 „Zurückgeben“ – einmalige Rückgabe verlorener Wiederholungs-Stufen ({titel}).
-- Erzeugt von tools/tests/wdh_r3_einspielen.py – nicht von Hand ändern (außer der Liste v_wahl unten). Test: tools/tests/wdh_r3_test.py. Beschreibung: inhalte/plan/wdh-r3-beschreibung.md.
-- Ursache: flug_wieder_wdh (über plan_setzen_intern) setzt alle sitzenden Etappen eines Flugs auf wdh_stufe 0 – ohne Warnung. Der Stand davor steht im Protokoll
-- (schule.route_aenderung.ereignis -> karten[].vorher). Hier: je Etappe verloren = vorher.wdh_stufe; neu = min(4, heutige Stufe + verloren); nie ablegen, nie senken.
-- Nur Etappen, die heute sitzen, seit dem Eintrag nicht neu gelandet sind (sitzt_am wie vorher.sitzt_am), nicht abgelegt sind, nicht in der heutigen OFFENEN Runde stehen
-- und deren Rücksetzen nachweisbar ist (wdh_ab nicht vor dem Eintrag: flug_wieder_wdh setzt wdh_ab auf die Zeit des Eintrags). Übersprungene werden gemeldet.
-- Fälligkeit: nie früher als bisher (Regel wie WDH-R1): wdh_lerntage + Differenz der Standardabstände (1, 3, 7, 14, 30), faellig_am + Differenz Tage, wdh_ab bleibt; schon fällige
-- warten ab jetzt die Differenz (wdh_ab = jetzt). KEINE Sterne (für die damals bestandenen Wiederholungen hat das Kind sie bekommen); wdh_sprung und wdh_erlass bleiben unverändert.
-- Geändert nur {', '.join(SPALTEN)} in schule.karte_stand. Sicherung: {TABELLE} (lauf {LAUF}). Einmalig: ein zweiter Lauf ändert nichts. Kein DROP, kein DELETE.
-- WAHL DER EINTRÄGE: 272 = Kind 1, eindeutig ungewolltes Zurücksetzen (Standard). 274 und 108 = Kind 2, fachlich unklar (siehe Beschreibung) und nur auf ausdrückliche Ansage zuwählen:
-- die Liste unten ändern, z. B. '{{272,274}}' oder '{{272,274,108}}'. Erlaubt sind nur die geprüften ids {', '.join(str(i) for i in ids)}; die Probe meldet auch die nicht gewählten.
-- Die Einträge werden über ihre Merkmale gefunden (anlass plan, karten[].vorher.wdh_stufe > 0) UND gegen die erwarteten ids/Zahlen geprüft; jede Abweichung = Abbruch ohne Änderung.
-- Vorbedingungen: md5 von {', '.join(live)}; Trigger auf karte_stand: außer {', '.join(ERLAUBTE_TRIGGER)} keiner, der auf diese Spalten reagiert.
-- SPERREN (Gegenprüfungen 1452 und 1459), Reihenfolge Kind-Zeile < Rundensperre < Karten, ERST DANACH lesen (Protokoll, Eignung, Stufen):
--   1. Zeile des Kindes in schule.lernender, je aktivem Kind aufsteigend, FOR NO KEY UPDATE. plan_setzen_intern (LB-3, auch der Rückgängig-Weg im selben Schritt) nimmt dieselbe Zeile mit
--      FOR UPDATE zuerst und setzt danach Karten zurück; beide Arten stehen im Konflikt, Planspeichern und dieses Paket sind je Kind also serialisiert. NO KEY UPDATE statt UPDATE, damit
--      die Schlüssel-Freigabe der Fremdschlüssel (Antwort-Einträge wie Sterne/abgelegt) nicht blockiert: sonst könnte eine Antwort, die ihre Karte hält und auf die Kind-Zeile wartet,
--      mit uns (Kind-Zeile gehalten, Karte erwartet) in einen Deadlock laufen.
--   2. Rundensperre je Kind: pg_try_advisory_xact_lock auf denselben Schlüssel wie schule.wdh_runde_sperre, OHNE zu warten (belegt = sofortiger Abbruch „Runde belegt“).
--   3. ALLE Karten der Kinder FOR UPDATE NOWAIT (Kind, einheit_id, lernziel): ist irgendeine belegt, sofortiger Abbruch „Karte belegt – ein Kind antwortet gerade; nichts geändert“.
--   Warum kein Zyklus (Gegenprüfung 1464): dieses Paket WARTET nur auf die Kind-Zeile und hält dabei weder Rundensperre noch Karte. Auf Karten und Runde wartet es nie. Eine Kette
--   Antwort(hält Karte A, will Karte B) – Antwort/Mischantwort(hält B, will A) – wir kann also nicht entstehen: wer von uns eine Sperre hält, wartet auf nichts. Der echte Antwortweg
--   (versuch_karte > offene_entscheiden > versuch_buchen > karte_buchen sperrt die Karte eines älteren offenen Versuchs, nachdem die aktuelle Karte schon gesperrt ist) kann damit
--   mit uns keinen Deadlock bilden; eine laufende Antwort lässt unser Paket abbrechen (nicht umgekehrt), und die Antwort läuft ungestört weiter.
--   Reihenfolge der anderen Wege: plan_setzen_intern Kind-Zeile, dann Karten (keine Rundensperre); karte_buchen, misch_buchen (UPDATE der Karte) und versuch_test_wdh nur die eigene Karte;
--   wdh_runde_holen/wdh_staffel_strecken Rundensperre, dann Karten. Planänderungen und Rückgängig, die vor unserer Sperre fertig sind, sind sichtbar (Einträge werden
--   erst NACH den Sperren gelesen); spätere warten bis zum Ende dieser Transaktion und setzen dann nach eigenem Protokolleintrag zurück.
--   READ COMMITTED; lock_timeout 3 s (nur für die Kind-Zeile): Sperrkonflikt = Abbruch ohne Änderung. Vorab (vor den Sperren) und unter den Sperren Abbruch, wenn ein betroffenes Kind in den letzten {UEBT_MINUTEN} Minuten
-- geantwortet hat oder ein Test läuft. Eine do-Anweisung = eine Transaktion.
do $wr3$
declare
  v_wahl bigint[] := '{{{', '.join(str(i) for i in wahl)}}}';   -- <<< HIER wählen: 272 allein = Standard; 274 / 108 nur auf Ansage ergänzen
  fehler text[] := '{{}}'; r record; v_kurz text := ''; v_vor jsonb; v_nach jsonb; n int := 0; v_t text; v_kinder bigint[]; v_alle bigint[]; v_k jsonb; v_info text;
  v_fa_vor jsonb := '{{}}'::jsonb; v_rg_vor jsonb := '{{}}'::jsonb; v_bk_vor jsonb := '{{}}'::jsonb; v_fv jsonb; v_rg int; v_gef bigint[]; v_r1 int; v_abg_vor bigint; v_st_vor text; i int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
{voraus}  if exists (select 1 from pg_trigger t join pg_proc p on p.oid = t.tgfoid where t.tgrelid = 'schule.karte_stand'::regclass and not t.tgisinternal
              and (t.tgtype & 16) <> 0 and p.oid <> all (array[{erlaubt}]::oid[])
              and (t.tgattr::text = '' or exists (select 1 from unnest(t.tgattr::int2[]) a join pg_attribute pa on pa.attrelid = t.tgrelid and pa.attnum = a
                                                    where pa.attname in ({spalten})))) then
    fehler := fehler || text 'Trigger auf schule.karte_stand reagiert auf die geänderten Spalten'; end if;
  if to_regclass('schule.route_aenderung') is null or to_regclass('schule.wdh_runde_etappe') is null or to_regclass('schule.wdh_runde') is null or to_regclass('schule.abgelegt') is null
     or to_regclass('schule.sterne') is null then fehler := fehler || text 'Tabellen fehlen (route_aenderung, wdh_runde, wdh_runde_etappe, abgelegt, sterne)'; end if;
  if v_wahl is null or cardinality(v_wahl) = 0 or not (v_wahl <@ array[{', '.join(str(i) for i in ids)}]::bigint[]) then
    fehler := fehler || format('v_wahl ungültig (%s): erlaubt sind nur {', '.join(str(i) for i in ids)}', v_wahl); end if;
  if cardinality(fehler) > 0 then raise exception 'WDH-R3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Sicherung (einmalig angelegt)
  if to_regclass({sq(TABELLE)}) is null then
    execute $x$create table {TABELLE} (
      lauf text not null, lernender_id bigint not null, einheit_id bigint not null, lernziel text not null, protokoll_id bigint not null, verloren integer not null,
      vorher jsonb not null, nachher jsonb not null, am timestamptz not null default now(), zurueck_am timestamptz,
      primary key (lauf, lernender_id, einheit_id, lernziel))$x$;
    execute 'alter table {TABELLE} enable row level security';
    execute 'revoke all on table {TABELLE} from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table {TABELLE} from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table {TABELLE} from authenticated'; end if;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute 'revoke all on table {TABELLE} from council_mcp'; end if;
    execute $x$comment on table {TABELLE} is 'WDH-R3: Stand je Etappe vor/nach der Rückgabe verlorener Wiederholungs-Stufen (Rücknahme: tools/tests/aus/wdh_r3_ruecknahme.sql)'$x$;
  end if;
  -- Schreib-Rennen: ERST sperren, DANACH lesen (Muster WDH-R1). Bis hierher wurde keine Zeile von karte_stand oder route_aenderung gelesen.
  if current_setting('transaction_isolation') <> 'read committed' then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: Transaktion nicht READ COMMITTED'; end if;
  v_alle := array(select l.id from schule.lernender l where l.aktiv and not l.ist_test order by l.id);
  -- Vorabprüfung (Gegenprüfung 1464, nur zum frühen Abbruch; unter den Sperren unten wird sie wiederholt): kein gewähltes Kind übt gerade, kein Test läuft
  if exists (select 1 from schule.versuch v where v.lernender_id in (select q.lernender_id from ({EINTRAEGE}) q where q.id = any(v_wahl)) and v.am > now() - interval '{UEBT_MINUTEN} minutes')
     or exists (select 1 from schule.testsitzung t where t.lernender_id in (select q.lernender_id from ({EINTRAEGE}) q where q.id = any(v_wahl)) and t.status = 'laeuft') then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: ein Kind übt gerade oder ein Test läuft – später erneut'; end if;
  -- Sperren; auf KEINE Kartensperre und keine Rundensperre wird gewartet (nur die Kind-Zeile, bis lock_timeout)
  begin
    perform 1 from schule.lernender l where l.id = any(v_alle) order by l.id for no key update;
  exception when lock_not_available then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: Sperrkonflikt (Kind gerade in Benutzung, z. B. Planspeichern) – später erneut';
  end;
  foreach n in array coalesce(v_alle, '{{}}') loop
    if not pg_try_advisory_xact_lock(hashtext('schule.wdh_runde'), n::int) then
      raise exception 'WDH-R3 ABBRUCH – nichts geändert: Runde belegt (Rundenbildung läuft gerade) – später erneut'; end if;
  end loop;
  begin
    perform 1 from schule.karte_stand k where k.lernender_id = any(v_alle) order by k.lernender_id, k.einheit_id, k.lernziel for update nowait;
  exception when lock_not_available then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: Karte belegt – ein Kind antwortet gerade; nichts geändert';
  end;
  -- erst jetzt (unter Sperre): Einträge nach Merkmalen finden und gegen die Erwartung prüfen
  v_gef := array(select q.id from ({EINTRAEGE}) q order by q.id);
  if v_gef is distinct from array[{', '.join(str(i) for i in ids)}]::bigint[] then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: gefundene Einträge mit verlorener Stufe %, erwartet {ids}', v_gef; end if;
  for r in select x.*, q.lernender_id, q.am, q.ereignis,
                  jsonb_array_length(q.ereignis->'karten') kt,
                  (select count(*) from jsonb_array_elements(q.ereignis->'karten') y where jsonb_typeof(y->'vorher') = 'object') kv,
                  (select count(*) from jsonb_array_elements(q.ereignis->'karten') y where jsonb_typeof(y->'vorher') = 'object' and (y->'vorher'->>'wdh_stufe')::int > 0) mit_ist,
                  (select coalesce(sum((y->'vorher'->>'wdh_stufe')::int), 0) from jsonb_array_elements(q.ereignis->'karten') y where jsonb_typeof(y->'vorher') = 'object') summe_ist,
                  (select array_agg(distinct (y->>'einheit_id')::bigint order by (y->>'einheit_id')::bigint) from jsonb_array_elements(q.ereignis->'karten') y) einh
             from (values {erwartet_sql(erw)}) x(id, kind, einheiten, karten, mit, summe, am_erw, kopf)
             join ({EINTRAEGE}) q on q.id = x.id loop
    if r.kt <> r.karten then fehler := fehler || format('Eintrag %s: %s Elemente in karten[] (davon %s mit vorher-Objekt, Rest vorher = null), erwartet %s Elemente', r.id, r.kt, r.kv, r.karten); end if;
    if r.mit_ist <> r.mit then fehler := fehler || format('Eintrag %s: %s Karten mit Stufe > 0, erwartet %s', r.id, r.mit_ist, r.mit); end if;
    if r.summe_ist <> r.summe then fehler := fehler || format('Eintrag %s: Summe der Stufen %s, erwartet %s', r.id, r.summe_ist, r.summe); end if;
    if r.einh is distinct from r.einheiten then fehler := fehler || format('Eintrag %s: Einheiten %s, erwartet %s', r.id, r.einh, r.einheiten); end if;
    if to_char(r.am at time zone 'UTC', 'YYYY-MM-DD HH24:MI:SS') <> r.am_erw then fehler := fehler || format('Eintrag %s: Zeit weicht ab', r.id); end if;
    if not (r.ereignis @> r.kopf) then fehler := fehler || format('Eintrag %s: Kopf (entfernt/wieder_offen/fertig_durch_abwahl …) weicht ab', r.id); end if;
    if coalesce((r.ereignis->>'zurueckgenommen')::boolean, false) then fehler := fehler || format('Eintrag %s: wurde zurückgenommen (Rückgängig) – dann ist nichts verloren', r.id); end if;
    if r.lernender_id <> r.kind then fehler := fehler || format('Eintrag %s: gehört zu Kind-ID %s, erwartet Kind-ID %s', r.id, r.lernender_id, r.kind); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'WDH-R3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
"""
    s += ersetzen(f"""  -- Karten der Einträge mit Lage heute und Grund (unter Sperre gelesen); gewählte Einträge dürfen sich nicht überschneiden
  v_k := (select coalesce(jsonb_agg(to_jsonb(c)), '[]'::jsonb) from (@KARTEN@) c);
  if exists (select 1 from {KARTEN_REC} where c.eid = any(v_wahl) group by c.l, c.einheit_id, c.lernziel having count(*) > 1) then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: eine Etappe steht in mehreren gewählten Einträgen'; end if;
  v_kinder := array(select distinct c.l from {KARTEN_REC} where c.eid = any(v_wahl) order by 1);
  -- Gegenprüfung 1459: zurückgegebene Etappen dürfen keinen offenen WDH-R1-Anspruch haben (sonst neu entscheiden)
  v_r1 := (select count(*) from {KARTEN_REC} where c.eid = any(v_wahl) and c.grund = 'ok' and c.r1);
@@R1ABBRUCH@@  if exists (select 1 from schule.versuch v where v.lernender_id = any(v_kinder) and v.am > now() - interval '{UEBT_MINUTEN} minutes')
     or exists (select 1 from schule.testsitzung t where t.lernender_id = any(v_kinder) and t.status = 'laeuft') then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: ein Kind übt gerade oder ein Test läuft – später erneut'; end if;
  -- Info je Eintrag (auch die nicht gewählten): ok Etappen/zurückzugebende Stufen von Karten/verlorenen Stufen [Gründe der übersprungenen]
  v_info := (select string_agg(format('E%s%s ok%s/%s von %s/%s%s', q.eid, case when q.eid = any(v_wahl) then '' else '(nicht gewählt)' end, q.ok, q.stufen, q.karten, q.verloren,
                                      case when q.gruende is not null then ' [' || q.gruende || ']' else '' end), '; ' order by q.eid)
               from (select c.eid, count(*) filter (where c.grund = 'ok') ok, coalesce(sum(c.n) filter (where c.grund = 'ok'), 0) stufen, count(*) karten, sum(c.verloren) verloren,
                            (select string_agg(g.grund || g.cnt, ' ' order by g.grund) from (select c2.grund, count(*) cnt from {KARTEN_REC.replace('c(', 'c2(')} where c2.eid = c.eid and c2.grund <> 'ok' group by 1) g) gruende
                       from {KARTEN_REC} group by c.eid) q);
  foreach n in array coalesce(v_kinder, '{{}}') loop
    v_fa_vor := v_fa_vor || jsonb_build_object(n::text, (select count(*) from schule.karte_stand k where k.lernender_id = n and schule.karte_faellig(k)));
    v_rg := null;
    if to_regprocedure('schule.wdh_runde_groesse(bigint, integer)') is not null then
      execute 'select schule.wdh_runde_groesse($1, $2)' into v_rg using n, (v_fa_vor->>(n::text))::int; end if;
    v_rg_vor := v_rg_vor || jsonb_build_object(n::text, v_rg);
    v_bk_vor := v_bk_vor || jsonb_build_object(n::text, {BUCKETS.replace('KIND', 'n')});
  end loop;
  v_fv := (select coalesce(jsonb_object_agg(k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel, true), '{{}}') from schule.karte_stand k
            where k.lernender_id = any(v_kinder) and schule.karte_faellig(k));
  v_vor := (select jsonb_object_agg(k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel, to_jsonb(k) - array[{spalten}]) from schule.karte_stand k);
  v_abg_vor := (select count(*) from schule.abgelegt);
  v_st_vor := (select count(*) || '/' || coalesce(sum(menge), 0) from schule.sterne);
  -- zurückgeben (je Etappe)
  n := 0;
  for r in select c.* from {KARTEN_REC} where c.eid = any(v_wahl) and c.grund = 'ok' order by c.l, c.einheit_id, c.lernziel loop
    declare k schule.karte_stand; v_neu smallint; v_diff smallint; v_war boolean;
    begin
      select * into k from schule.karte_stand x where x.lernender_id = r.l and x.einheit_id = r.einheit_id and x.lernziel = r.lernziel for update;
      v_neu := least(4, k.wdh_stufe + r.verloren);
      -- Fälligkeit nie früher als bisher (Regel WDH-R1): Differenz der Standardabstände; war die Etappe schon fällig, wartet sie ab jetzt genau die Differenz
      v_diff := (array[1, 3, 7, 14, 30])[v_neu + 1] - (array[1, 3, 7, 14, 30])[k.wdh_stufe + 1];
      v_war := coalesce(schule.karte_faellig(k), false);
      update schule.karte_stand set wdh_stufe = v_neu,
             wdh_ab = case when v_war then now() else k.wdh_ab end,
             wdh_lerntage = case when k.wdh_lerntage is null then null when v_war then v_diff else k.wdh_lerntage + v_diff end,
             faellig_am = case when v_war then now() + v_diff * interval '1 day'
                               else coalesce(k.faellig_am, k.wdh_ab + coalesce(k.wdh_lerntage, 0) * interval '1 day') + v_diff * interval '1 day' end
       where lernender_id = r.l and einheit_id = r.einheit_id and lernziel = r.lernziel;
      insert into {TABELLE} (lauf, lernender_id, einheit_id, lernziel, protokoll_id, verloren, vorher, nachher)
      select {sq(LAUF)}, x.lernender_id, x.einheit_id, x.lernziel, r.eid, r.verloren,
             jsonb_build_object('wdh_stufe', k.wdh_stufe, 'wdh_lerntage', k.wdh_lerntage, 'faellig_am', k.faellig_am, 'wdh_ab', k.wdh_ab),
             jsonb_build_object('wdh_stufe', x.wdh_stufe, 'wdh_lerntage', x.wdh_lerntage, 'faellig_am', x.faellig_am, 'wdh_ab', x.wdh_ab)
        from schule.karte_stand x where x.lernender_id = r.l and x.einheit_id = r.einheit_id and x.lernziel = r.lernziel;
      n := n + 1;
    end;
  end loop;
  -- Selbstprüfung: übrige Spalten aller Karten unverändert, Obergrenze, nie gesenkt, nichts abgelegt, keine Sterne, Testkind unberührt, nie früher fällig
  v_nach := (select jsonb_object_agg(k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel, to_jsonb(k) - array[{spalten}]) from schule.karte_stand k);
  if v_nach is distinct from v_vor then raise exception 'WDH-R3 ABBRUCH – nichts geändert: andere Spalten von karte_stand wurden mitgeändert'; end if;
  if exists (select 1 from {TABELLE} z where z.lauf = {sq(LAUF)} and z.am = now()
              and ((z.nachher->>'wdh_stufe')::int > 4 or (z.nachher->>'wdh_stufe')::int <= (z.vorher->>'wdh_stufe')::int
                   or (z.nachher->>'wdh_stufe')::int <> least(4, (z.vorher->>'wdh_stufe')::int + z.verloren)))
     or exists (select 1 from {TABELLE} z join schule.lernender l on l.id = z.lernender_id where l.ist_test)
     or (select count(*) from {TABELLE} z where z.lauf = {sq(LAUF)} and z.am = now()) <> n
     or (select count(*) from schule.abgelegt) <> v_abg_vor
     or (select count(*) || '/' || coalesce(sum(menge), 0) from schule.sterne) <> v_st_vor then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: Grenzen, Sicherung, Ablage oder Sterne nicht wie erwartet'; end if;
  if exists (select 1 from schule.karte_stand k where k.lernender_id = any(v_kinder) and schule.karte_faellig(k)
              and not (v_fv ? (k.lernender_id || '/' || k.einheit_id || '/' || k.lernziel))) then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: eine Etappe wäre durch das Paket früher fällig geworden'; end if;
  if exists (select 1 from unnest(v_kinder) x where (select count(*) from schule.karte_stand k where k.lernender_id = x and schule.karte_faellig(k)) > (v_fa_vor->>(x::text))::int) then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: mehr fällige Etappen als vorher'; end if;
  v_kurz := format('%s Etappen, %s Stufen zurückgegeben%s; R1-Anspruch offen: %s; je Kind: %s; Einträge: %s', n,
    (select coalesce(sum((z.nachher->>'wdh_stufe')::int - (z.vorher->>'wdh_stufe')::int), 0) from {TABELLE} z where z.lauf = {sq(LAUF)} and z.am = now()),
    case when n = 0 then ' (schon gelaufen oder nichts zu tun)' else '' end, v_r1,
    coalesce((select string_agg(q.t, '; ' order by q.l) from (
      select z.lernender_id l, format('K%s E%s/S%s %s fäl%s>%s rd%s>%s in(1-5/6-10/11-20/>20) %s>%s', z.lernender_id, count(*),
               sum((z.nachher->>'wdh_stufe')::int - (z.vorher->>'wdh_stufe')::int),
               (select string_agg(q2.v || '>' || q2.b || ':' || q2.c, ',' order by q2.v, q2.b) from (select (y.vorher->>'wdh_stufe') v, (y.nachher->>'wdh_stufe') b, count(*) c
                  from {TABELLE} y where y.lauf = {sq(LAUF)} and y.am = now() and y.lernender_id = z.lernender_id group by 1, 2) q2),
               v_fa_vor->>(z.lernender_id::text),
               (select count(*) from schule.karte_stand k where k.lernender_id = z.lernender_id and schule.karte_faellig(k)),
               coalesce(v_rg_vor->>(z.lernender_id::text), '-'),
               coalesce(case when to_regprocedure('schule.wdh_runde_groesse(bigint, integer)') is not null then
                 (xpath('/row/g/text()', query_to_xml(format('select schule.wdh_runde_groesse(%s, %s) g', z.lernender_id,
                   (select count(*) from schule.karte_stand k where k.lernender_id = z.lernender_id and schule.karte_faellig(k))), false, true, '')))[1]::text end, '-'),
               v_bk_vor->>(z.lernender_id::text), {BUCKETS.replace('KIND', 'z.lernender_id')}) t
        from {TABELLE} z where z.lauf = {sq(LAUF)} and z.am = now() group by z.lernender_id) q), '–'), v_info);
""")
    s = s.replace('@@R1ABBRUCH@@', '' if probe else """  if v_r1 > 0 then
    raise exception 'WDH-R3 ABBRUCH – nichts geändert: R1-Anspruch offen: % Etappe(n) hätten nach den WDH-R1-Regeln einen Erlass bekommen, bekamen ihn wegen Stufe 0 aber nicht – neu entscheiden', v_r1; end if;
""")
    if probe:
        s += """  raise exception '%', left(format('WDH-R3 PROBELAUF bestanden – gewählt %s – %s – ALLES zurückgerollt', v_wahl, v_kurz), 1200);
"""
    else:
        s += "  raise notice 'WDH-R3 %', v_kurz;\n"
    return s + 'end $wr3$;\n'


def ruecknahme(live=None):
    return ersetzen(f"""-- WDH-R3 RÜCKNAHME – setzt Etappen aus @TABELLE@ (lauf {LAUF}) zurück, aber NUR solche, die seither unverändert sind
-- (die vier Spalten = „nachher“ der Sicherung); die übrigen werden gemeldet und bleiben. Sterne wurden nicht gebucht, also auch keine Gegenbuchung.
-- Erzeugt von tools/tests/wdh_r3_einspielen.py. Zweitlauf: nichts mehr zu tun. Ein erneutes Einspielen nach der Rücknahme ist nicht vorgesehen (Sicherungszeilen bleiben).
-- Kein DROP, kein DELETE. Eine do-Anweisung. Prüft laufende Tests und Übungen (vorab und unter den Sperren) und sperrt nur die noch offenen Sicherungskarten:
-- Kind-Zeile (wartet bis lock_timeout 3 s), Rundensperre per try-lock, Karten FOR UPDATE NOWAIT – auf Karten und Runde wird nie gewartet, belegt = sofortiger Abbruch ohne Änderung.
do $wr3z$
declare z record; n int := 0; n_b int := 0; v_bleibt text := ''; v_k bigint[];
begin
  perform set_config('lock_timeout', '3s', true);
  if to_regclass('@TABELLE@') is null then raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: WDH-R3 ist nicht eingespielt'; end if;
  -- Sperrreihenfolge wie das Einspielen: Kind-Zeile (FOR NO KEY UPDATE, wie dort begründet), Rundensperre, Karten
  -- Vorabprüfung (nur früher Abbruch; unter den Sperren wiederholt)
  if exists (select 1 from schule.versuch v where v.lernender_id in (select lernender_id from @TABELLE@ where lauf = {sq(LAUF)} and zurueck_am is null) and v.am > now() - interval '{UEBT_MINUTEN} minutes')
     or exists (select 1 from schule.testsitzung t where t.lernender_id in (select lernender_id from @TABELLE@ where lauf = {sq(LAUF)} and zurueck_am is null) and t.status = 'laeuft') then
    raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: ein Kind übt gerade oder ein Test läuft – später erneut'; end if;
  begin
    perform 1 from schule.lernender l where l.id in (select lernender_id from @TABELLE@ where lauf = {sq(LAUF)} and zurueck_am is null) order by l.id for no key update;
  exception when lock_not_available then
    raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: Sperrkonflikt (Kind gerade in Benutzung) – später erneut';
  end;
  for z in select distinct lernender_id from @TABELLE@ where lauf = {sq(LAUF)} and zurueck_am is null order by 1 loop
    if not pg_try_advisory_xact_lock(hashtext('schule.wdh_runde'), z.lernender_id::int) then
      raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: Runde belegt (Rundenbildung läuft gerade) – später erneut'; end if;
  end loop;
  begin
    perform 1 from schule.karte_stand k join @TABELLE@ s on s.lernender_id = k.lernender_id and s.einheit_id = k.einheit_id and s.lernziel = k.lernziel
     where s.lauf = {sq(LAUF)} and s.zurueck_am is null order by k.lernender_id, k.einheit_id, k.lernziel for update of k nowait;
  exception when lock_not_available then
    raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: Karte belegt – ein Kind antwortet gerade; nichts geändert';
  end;
  v_k := array(select distinct lernender_id from @TABELLE@ where lauf = {sq(LAUF)} and zurueck_am is null);
  if exists (select 1 from schule.versuch v where v.lernender_id = any(v_k) and v.am > now() - interval '{UEBT_MINUTEN} minutes')
     or exists (select 1 from schule.testsitzung t where t.lernender_id = any(v_k) and t.status = 'laeuft') then
    raise exception 'WDH-R3 RÜCKNAHME ABBRUCH – nichts geändert: ein Kind übt gerade oder ein Test läuft – später erneut'; end if;
  for z in select s.* from @TABELLE@ s where s.lauf = {sq(LAUF)} and s.zurueck_am is null order by s.lernender_id, s.einheit_id, s.lernziel loop
    if (select jsonb_build_object('wdh_stufe', k.wdh_stufe, 'wdh_lerntage', k.wdh_lerntage, 'faellig_am', k.faellig_am, 'wdh_ab', k.wdh_ab)
          from schule.karte_stand k where k.lernender_id = z.lernender_id and k.einheit_id = z.einheit_id and k.lernziel = z.lernziel) is distinct from z.nachher then
      n_b := n_b + 1; v_bleibt := v_bleibt || ' ' || z.lernender_id || '/' || z.einheit_id || '/' || z.lernziel; continue;
    end if;
    update schule.karte_stand set wdh_stufe = (z.vorher->>'wdh_stufe')::smallint, wdh_lerntage = (z.vorher->>'wdh_lerntage')::smallint,
           faellig_am = (z.vorher->>'faellig_am')::timestamptz, wdh_ab = (z.vorher->>'wdh_ab')::timestamptz
     where lernender_id = z.lernender_id and einheit_id = z.einheit_id and lernziel = z.lernziel;
    update @TABELLE@ set zurueck_am = now() where lauf = z.lauf and lernender_id = z.lernender_id and einheit_id = z.einheit_id and lernziel = z.lernziel;
    n := n + 1;
  end loop;
  raise notice 'WDH-R3 RÜCKNAHME % Etappen zurückgesetzt, % seither verändert und belassen:%', n, n_b, left(v_bleibt, 300);
end $wr3z$;
""")


def dateien(live=None, erw=None, wahl=None):
    e = paket(False, live, erw, wahl)
    return {MIGRATION: e, AUS / 'wdh_r3_einspielen.sql': e, AUS / 'wdh_r3_probe.sql': paket(True, live, erw, wahl), AUS / 'wdh_r3_ruecknahme.sql': ruecknahme(live)}


def main():
    if '--variante' in sys.argv:
        i = sys.argv.index('--variante')
        v = json.loads(Path(sys.argv[i + 1]).read_text(encoding='utf-8'))
        ziel = Path(sys.argv[i + 2]).resolve(); assert ziel != AUS.resolve(); ziel.mkdir(parents=True, exist_ok=True)
        for pfad, inhalt in dateien(v.get('live'), v.get('erwartet'), v.get('wahl')).items():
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
