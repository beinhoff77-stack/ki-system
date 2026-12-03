"""EINST-S1 – Server für die Einstellungsseite des Lehrers, Stufe 1 (Gegenprüfung 1403).

Einzige Quelle: inhalte/plan/einstellungen-katalog.json (erzeugt von tools/einstellungen_katalog.py). Dieser Erzeuger macht daraus das SQL für
schule.regel_katalog (alle 64 Schlüssel). Schreibbar ist nur Stufe 1 (FREIGABE_STUFE): cockpit_fehler, cockpit_lerntage und die 13 Sterne-Tarife.
Neu: Tabellen schule.regel_katalog (Katalog + Revision je Regel), schule.regel_protokoll, schule.regel_anfrage; Funktionen schule.einst_*;
api.schule_einstellungen_lesen / api.schule_einstellungen_setzen. schule.regel und alle Leser (schule.wd_regel …) bleiben unverändert.
Erzeugt
  supabase/migrations/20261226_einst_s1.sql = tools/tests/aus/einst_s1_einspielen.sql   Einspielen
  tools/tests/aus/einst_s1_probe.sql     Probelauf an echten Daten (rollt ALLES zurück, Meldung < 600 Zeichen)
  tools/tests/aus/einst_s1_lesen.sql     reine SELECT-Abfrage: Spalten/Trigger von schule.regel, Rechte-Funktionen (md5), Logins je Rolle, Werte der Stufe 1
Aufruf:  python3 -I tools/tests/einst_s1_einspielen.py [--pruefen]
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'
MIG = WURZEL / 'supabase/migrations'
MIGRATION = MIG / '20261226_einst_s1.sql'
KATALOG = WURZEL / 'inhalte/plan/einstellungen-katalog.json'
FREIGABE_STUFE = 1
STUFE1 = ['cockpit_fehler', 'cockpit_lerntage', 'sterne_uebung_richtig', 'sterne_uebung_mit_hilfe', 'sterne_wdh_richtig', 'sterne_test_richtig',
          'sterne_bonus_richtig', 'sterne_landung_ohne_fehler', 'sterne_landung_wenig_fehler', 'sterne_landung_sonst', 'sterne_etappe_abgelegt',
          'sterne_flug_abgelegt', 'sterne_ort_geschafft', 'sterne_expedition_geschafft', 'sterne_expedition_fehlerfrei']
EINSTELLBAR = ('ja', 'spaeter', 'nein-gesperrt', 'nein-innere-Regel', 'nein-technisch')
VERLAUF_MAX = 50


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def sq(s):
    return "'" + str(s).replace("'", "''") + "'"


def jq(v):
    """jsonb-Literal (oder SQL null für „kein Eintrag“)"""
    return sq(json.dumps(v, ensure_ascii=False)) + '::jsonb'


# ---------- Katalog ----------
def katalog():
    return json.loads(KATALOG.read_text(encoding='utf-8'))


BED = re.compile(r'^([a-z0-9_]+)(?:\s*\+\s*(\d+)\s*Tage)?\s*(<=|>=)\s*([a-z0-9_]+)(?:\s*\+\s*(\d+)\s*Tage)?$')


def bedingungen(r):
    """Abhängigkeiten in prüfbarer Form: {links, links_tage, op, rechts, rechts_tage, art, text}; nicht lesbare -> unterstuetzt false."""
    out = []
    for a in r['abhaengigkeit']:
        m = BED.match(a['bedingung'].strip())
        if m:
            out.append({'links': m.group(1), 'links_tage': int(m.group(2) or 0), 'op': m.group(3), 'rechts': m.group(4), 'rechts_tage': int(m.group(5) or 0),
                        'art': a['art'], 'bedingung': a['bedingung'], 'text': a.get('text', '')})
        else:
            out.append({'unterstuetzt': False, 'art': a['art'], 'bedingung': a['bedingung'], 'text': a.get('text', '')})
    return out


INFO = ['titel', 'erklaerung', 'einheit', 'wirkung_hinweis', 'risiko_grund', 'anmerkung', 'begruendung', 'stufe_grund', 'status', 'optionen', 'aus_label',
        'an_label', 'an_standard', 'nur_verlaengern', 'null_bedeutung', 'laenge_min', 'laenge_max', 'bereich_geschaetzt', 'heutiger_wert', 'repo_standard']


def zeilen():
    k = katalog()
    alle = {r['schluessel'] for r in k['regeln']}
    out = []
    for r in k['regeln']:
        assert r['einstellbar'] in EINSTELLBAR, r['schluessel']
        b = bedingungen(r)
        for x in b:
            if 'links' in x:
                assert x['links'] in alle and x['rechts'] in alle, x
        schreibbar = r['einstellbar'] == 'ja' and r['stufe'] is not None and r['stufe'] <= FREIGABE_STUFE
        if schreibbar:   # alles, was der Server für schreibbare Schlüssel prüfen muss, muss er auch prüfen können
            assert r['typ'] in ('zahl', 'zahl_oder_aus', 'schalter', 'schalter3', 'datum'), r['schluessel']
            assert all(x.get('unterstuetzt', True) for x in b if x['art'] == 'hart'), r['schluessel']
        z = {'schluessel': r['schluessel'], 'gruppe': r['gruppe'], 'untergruppe': r['untergruppe'], 'einstellbar': r['einstellbar'], 'stufe': r['stufe'],
             'block': r['block'], 'typ': r['typ'], 'json_typ': r.get('json_typ'), 'min': r['min'], 'max': r['max'], 'schritt': r['schritt'],
             'standard': r['standard'], 'aus_wert': r.get('aus_wert'), 'hat_aus': 'aus_wert' in r, 'risiko': r['risiko'], 'wirkung_ab': r['wirkung_ab'],
             'bedingungen': b, 'info': {x: r[x] for x in INFO if x in r}, 'schreibbar': schreibbar}
        out.append(z)
    assert sorted(x['schluessel'] for x in out if x['schreibbar']) == sorted(STUFE1), 'Stufe 1 = genau die 15 Werte'
    return k, out


KAT_SPALTEN = ['schluessel', 'gruppe', 'untergruppe', 'einstellbar', 'stufe', 'block', 'typ', 'json_typ', 'min', 'max', 'schritt', 'standard', 'aus_wert', 'hat_aus',
               'risiko', 'wirkung_ab', 'bedingungen', 'info', 'schreibbar']
KAT_TYP = {'stufe': 'smallint', 'min': 'jsonb', 'max': 'jsonb', 'schritt': 'jsonb', 'standard': 'jsonb', 'aus_wert': 'jsonb', 'hat_aus': 'boolean',
           'bedingungen': 'jsonb', 'info': 'jsonb', 'schreibbar': 'boolean'}


def katalog_werte(z):
    """VALUES-Zeilen des Katalogs (Spalten KAT_SPALTEN)."""
    w = []
    for x in z:
        w.append('    (' + ', '.join([sq(x['schluessel']), sq(x['gruppe']), 'null::text' if x['untergruppe'] is None else sq(x['untergruppe']), sq(x['einstellbar']),
                                     'null::smallint' if x['stufe'] is None else f"{x['stufe']}::smallint", 'null::text' if x['block'] is None else sq(x['block']), sq(x['typ']),
                                     'null::text' if x['json_typ'] is None else sq(x['json_typ']), jq(x['min']), jq(x['max']), jq(x['schritt']), jq(x['standard']),
                                     jq(x['aus_wert']) if x['hat_aus'] else 'null::jsonb', 'true' if x['hat_aus'] else 'false', sq(x['risiko']),
                                     'null::text' if x['wirkung_ab'] is None else sq(x['wirkung_ab']), jq(x['bedingungen']), jq(x['info']),
                                     'true' if x['schreibbar'] else 'false']) + ')')
    return ',\n'.join(w)


def meta(a):
    """SQL: Prüfsumme der tatsächlichen Katalog-Metadaten (ohne Revision) einer Quelle mit Alias a – gleich gebildet für Tabelle und Soll."""
    teile = " || '|' || ".join(f"coalesce({a}.{c}::{KAT_TYP.get(c, 'text')}::text, '∅')" for c in KAT_SPALTEN)
    return f"md5(string_agg({teile}, chr(10) order by {a}.schluessel))"


def soll_sql(z):
    return f"(select {meta('v')} from (values\n{katalog_werte(z)}) v({', '.join(KAT_SPALTEN)}))"


TABELLEN = [
    ('schule.regel_katalog', """create table schule.regel_katalog (
  schluessel text primary key,       -- = schule.regel.schluessel (ohne Fremdschlüssel)
  gruppe text not null, untergruppe text,
  einstellbar text not null check (einstellbar in ('ja', 'spaeter', 'nein-gesperrt', 'nein-innere-Regel', 'nein-technisch')),
  stufe smallint, block text, typ text not null, json_typ text,
  min jsonb, max jsonb, schritt jsonb, standard jsonb, aus_wert jsonb, hat_aus boolean not null default false,
  risiko text not null check (risiko in ('niedrig', 'mittel', 'hoch')), wirkung_ab text,
  bedingungen jsonb not null default '[]',   -- Abhängigkeiten in prüfbarer Form (hart = Server prüft am Zielzustand, weich = nur Hinweis)
  info jsonb not null default '{}',          -- Titel, Erklärung, Einheit, Hinweise: dieselben Texte wie im Katalog-JSON
  schreibbar boolean not null default false, -- Schreibfreigabe (Stufe 1: genau 15 Schlüssel); spätere Stufen schaltet ein eigenes Paket frei
  revision integer not null default 0 check (revision >= 0),   -- dauerhaft: der Trigger auf schule.regel erhöht sie bei JEDER Wertänderung (auch Pakete)
  geaendert_am timestamptz)""", [],
     'EINST-S1: Katalog der Serverregeln für die Einstellungsseite (aus inhalte/plan/einstellungen-katalog.json) mit dauerhafter Revision je Regel',
     'schluessel:text:NO,gruppe:text:NO,untergruppe:text:YES,einstellbar:text:NO,stufe:smallint:YES,block:text:YES,typ:text:NO,json_typ:text:YES,min:jsonb:YES,'
     'max:jsonb:YES,schritt:jsonb:YES,standard:jsonb:YES,aus_wert:jsonb:YES,hat_aus:boolean:NO,risiko:text:NO,wirkung_ab:text:YES,bedingungen:jsonb:NO,info:jsonb:NO,'
     'schreibbar:boolean:NO,revision:integer:NO,geaendert_am:timestamp with time zone:YES'),
    ('schule.regel_protokoll', """create table schule.regel_protokoll (
  id bigint generated always as identity primary key,
  am timestamptz not null default now(),     -- Serverzeit (Beginn der Transaktion)
  wer_tn bigint,                             -- Seite: Kennung (schule.wer_tn); außen: leer
  wer text not null,                         -- Seite: Rolle:Name (schule.ww_von); außen: 'aussen:' || Datenbank-Nutzer
  anfrage_id text, gruppe_nr bigint,         -- nur Seite: Anfrage und ihre Nummer (schule.regel_anfrage.nr)
  schluessel text not null, art text not null check (art in ('seite', 'aussen')),
  alt jsonb, neu jsonb,                      -- {"w": wert}; null = keine Zeile (angelegt bzw. gelöscht)
  revision_vorher integer, revision_nachher integer,   -- null bei Schlüsseln außerhalb des Katalogs
  wirkt_ab text, bestaetigt boolean not null default false,
  im_katalog boolean not null, db_nutzer text not null,
  unique (schluessel, anfrage_id, art))""", ['create index regel_protokoll_am on schule.regel_protokoll (am desc, id desc)'],
     'EINST-S1: Historie JEDER Wertänderung in schule.regel (Trigger; Seite oder außen); nichts wird gelöscht',
     'id:bigint:NO,am:timestamp with time zone:NO,wer_tn:bigint:YES,wer:text:NO,anfrage_id:text:YES,gruppe_nr:bigint:YES,schluessel:text:NO,art:text:NO,alt:jsonb:YES,'
     'neu:jsonb:YES,revision_vorher:integer:YES,revision_nachher:integer:YES,wirkt_ab:text:YES,bestaetigt:boolean:NO,im_katalog:boolean:NO,db_nutzer:text:NO'),
    ('schule.regel_schreibauftrag', """create table schule.regel_schreibauftrag (
  id bigint generated always as identity primary key,
  txid bigint not null,                      -- txid_current() der schreibenden Transaktion
  anfrage_id text not null, gruppe_nr bigint not null,
  schluessel text not null, alt jsonb, neu jsonb,   -- erwartete Änderung {"w": wert} (null = keine Zeile)
  wer_tn bigint, wer text not null, bestaetigt boolean not null default false,
  angelegt_am timestamptz not null default now(), verbraucht_am timestamptz)""",
     ['create index regel_schreibauftrag_offen on schule.regel_schreibauftrag (txid, schluessel) where verbraucht_am is null'],
     'EINST-S1 (1413): Schreibaufträge der Einstellungsseite – NUR schule.einst_setzen schreibt; der Trigger auf schule.regel ordnet darüber die Seite zu',
     'id:bigint:NO,txid:bigint:NO,anfrage_id:text:NO,gruppe_nr:bigint:NO,schluessel:text:NO,alt:jsonb:YES,neu:jsonb:YES,wer_tn:bigint:YES,wer:text:NO,'
     'bestaetigt:boolean:NO,angelegt_am:timestamp with time zone:NO,verbraucht_am:timestamp with time zone:YES'),
    ('schule.regel_anfrage', """create table schule.regel_anfrage (
  nr bigint generated always as identity primary key,
  anfrage_id text not null unique,
  daten_md5 text not null,                   -- normalisierte Nutzlast + Kennung: gleiche ID mit anderem Inhalt wird abgelehnt
  antwort jsonb not null,
  am timestamptz not null default now())""", [],
     'EINST-S1: erfolgreiche Anfragen der Einstellungsseite (Wiederholung mit gleicher anfrage_id liefert die ursprüngliche Antwort)',
     'nr:bigint:NO,anfrage_id:text:NO,daten_md5:text:NO,antwort:jsonb:NO,am:timestamp with time zone:NO'),
]

# ---------- Funktionen ----------
SQL_KOPF = "\n returns {r} language {l} {v} set search_path to '' set jit to 'off'\n"


def kopf(sig, r, l='plpgsql', v='stable', secdef=False):
    name, args = sig
    return f"create or replace function {name}({args})" + SQL_KOPF.format(r=r, l=l, v=v + (' security definer' if secdef else ''))


BERECHTIGT = ('schule.einst_berechtigt(text)', kopf(('schule.einst_berechtigt', 'p_schluessel text'), 'boolean'), """
-- EINST-S1: Darf dieser Zugang die Einstellungsseite lesen und ändern? Die Werte gelten für ALLE Kinder, daher (engste saubere Regel):
--   Lern-Sitzung: Rolle eltern oder lehrer UND an kein einzelnes Kind gebunden (lern_login.lernender_id leer);
--   App-Sitzung (Council-Zugang): ausdrücklich das Recht „leiten“ (schule.ist_leiter) – „kein Lernzugang“ allein genügt nicht;
--   und in beiden Fällen sichtbar für JEDES aktive Kind (schule.sieht).
declare v_ok boolean;
begin
  if p_schluessel is null or p_schluessel = '' then return false; end if;
  if schule.ist_lern(p_schluessel) then
    v_ok := exists (select 1 from schule.lern_ich(p_schluessel) i where i.rolle in ('eltern', 'lehrer') and i.lernender_id is null);
  else
    v_ok := schule.ist_leiter(p_schluessel);
  end if;
  return coalesce(v_ok, false) and not exists (select 1 from schule.lernender l where l.aktiv and not schule.sieht(p_schluessel, l.id));
end """, 'EINST-S1: Berechtigung für die Einstellungsseite (Leiter, zuständig für alle aktiven Kinder) – nur lesen')

WERT_FEHLER = ('schule.einst_wert_fehler(schule.regel_katalog, jsonb)', kopf(('schule.einst_wert_fehler', 'k schule.regel_katalog, w jsonb'), 'text', v='immutable'), """
-- EINST-S1: Typ und Bereich eines Werts nach dem Katalog. Ergebnis: null = gültig, sonst Fehlercode. Genau: Zahl = JSON-Zahl, ganzzahlig, im Schritt ab min;
-- Schalter mit json_typ boolean = JSON-Boolean; JSON-null nur, wo der Katalog null als „aus“ führt; Datum = 'JJJJ-MM-TT' im Fenster.
declare n numeric; d date;
begin
  if w is null then return 'EINST_WERT_FEHLT'; end if;
  if k.hat_aus and w = k.aus_wert then return null; end if;                          -- „aus“ (null oder 0) ausdrücklich erlaubt
  if jsonb_typeof(w) = 'null' then return 'EINST_NULL_NICHT_ERLAUBT'; end if;
  if k.typ in ('zahl', 'zahl_oder_aus', 'schalter3') or (k.typ = 'schalter' and coalesce(k.json_typ, 'zahl') = 'zahl') then
    if jsonb_typeof(w) <> 'number' then return 'EINST_TYP'; end if;
    n := (w #>> '{}')::numeric;
    if n <> trunc(n) then return 'EINST_GANZZAHL'; end if;
    if (k.min is not null and jsonb_typeof(k.min) = 'number' and n < (k.min #>> '{}')::numeric)
       or (k.max is not null and jsonb_typeof(k.max) = 'number' and n > (k.max #>> '{}')::numeric) then return 'EINST_BEREICH'; end if;
    if k.schritt is not null and jsonb_typeof(k.schritt) = 'number' and (k.schritt #>> '{}')::numeric > 0
       and mod(n - coalesce((k.min #>> '{}')::numeric, 0), (k.schritt #>> '{}')::numeric) <> 0 then return 'EINST_SCHRITT'; end if;
    return null;
  elsif k.typ = 'schalter' and k.json_typ = 'boolean' then
    return case when jsonb_typeof(w) = 'boolean' then null else 'EINST_TYP' end;
  elsif k.typ = 'datum' then
    if jsonb_typeof(w) <> 'string' or (w #>> '{}') !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' then return 'EINST_TYP'; end if;
    begin d := (w #>> '{}')::date; exception when others then return 'EINST_TYP'; end;
    if d::text <> (w #>> '{}') then return 'EINST_TYP'; end if;
    if (k.min is not null and d < (k.min #>> '{}')::date) or (k.max is not null and d > (k.max #>> '{}')::date) then return 'EINST_BEREICH'; end if;
    return null;
  end if;
  return 'EINST_TYP_NICHT_UNTERSTUETZT';
end """, 'EINST-S1: Typ- und Bereichsprüfung eines Werts nach dem Katalog (null = gültig, sonst Fehlercode)')

TRIGGER_F = ('schule.einst_regel_geaendert()', "create or replace function schule.einst_regel_geaendert()\n returns trigger language plpgsql security definer set search_path to ''\n", """
-- EINST-S1 (Gegenprüfung 1409): EINZIGER Weg zu Revision und Historie. AFTER INSERT/UPDATE/DELETE je Zeile auf schule.regel – jede tatsächliche
-- Wertänderung, gleich von wem (Seite, Paket, Hand), erhöht die Revision im Katalog um 1 und schreibt eine Protokollzeile. Die Revision sinkt nie.
-- Wer (Gegenprüfung 1413): „seite“ NUR, wenn in schule.regel_schreibauftrag – die NUR schule.einst_setzen beschreibt (keine Rechte für andere) – eine
-- unverbrauchte Zeile genau dieser Transaktion (txid_current), dieses Schlüssels und genau dieser Änderung (alt -> neu) liegt; Akteur, Anfrage und Bestätigung
-- kommen ausschließlich aus dieser Zeile, die dabei verbraucht wird. Sonst „aussen“ mit dem Datenbank-Nutzer (session_user). Keine Sitzungseinstellung,
-- nichts wird geparst: eine gewöhnliche Regeländerung kann hier nicht an fremden Angaben scheitern. Schlüssel außerhalb des Katalogs: nur Protokoll (ohne
-- Revision), nie ein Fehler – ein Paket, das eine neue Regel anlegt, scheitert nicht an der Einstellungsseite. Schreibt nur Katalog und Protokoll,
-- nie schule.regel: keine Rekursion. Leser von schule.regel bremst er nicht (feuert nur beim Schreiben).
declare v_s text := coalesce(new.schluessel, old.schluessel); v_alt jsonb; v_neu jsonb; v_rev int; v_a schule.regel_schreibauftrag; v_seite boolean;
begin
  if tg_op = 'UPDATE' and old.schluessel is distinct from new.schluessel then
    raise exception 'EINST-S1: schule.regel.schluessel nicht umbenennen (Revision und Historie hängen daran) – neue Zeile anlegen' using errcode = 'P0001'; end if;
  v_alt := case when tg_op in ('UPDATE', 'DELETE') then jsonb_build_object('w', old.wert) end;
  v_neu := case when tg_op in ('INSERT', 'UPDATE') then jsonb_build_object('w', new.wert) end;
  if v_alt is not distinct from v_neu then return null; end if;   -- gleicher Wert: keine Änderung
  update schule.regel_katalog k set revision = k.revision + 1, geaendert_am = now() where k.schluessel = v_s returning k.revision into v_rev;
  select * into v_a from schule.regel_schreibauftrag a
   where a.txid = txid_current() and a.schluessel = v_s and a.verbraucht_am is null and a.alt is not distinct from v_alt and a.neu is not distinct from v_neu
   order by a.id limit 1 for update;
  v_seite := v_a.id is not null;
  if v_seite then update schule.regel_schreibauftrag set verbraucht_am = clock_timestamp() where id = v_a.id; end if;
  insert into schule.regel_protokoll (wer_tn, wer, anfrage_id, gruppe_nr, schluessel, art, alt, neu, revision_vorher, revision_nachher, wirkt_ab, bestaetigt,
                                      im_katalog, db_nutzer)
  values (case when v_seite then v_a.wer_tn end, case when v_seite then v_a.wer else 'aussen:' || session_user end,
          case when v_seite then v_a.anfrage_id end, case when v_seite then v_a.gruppe_nr end, v_s, case when v_seite then 'seite' else 'aussen' end,
          v_alt, v_neu, v_rev - 1, v_rev, (select k.wirkung_ab from schule.regel_katalog k where k.schluessel = v_s),
          v_seite and v_a.bestaetigt and (select k.risiko from schule.regel_katalog k where k.schluessel = v_s) = 'hoch',
          v_rev is not null, session_user);
  return null;
end """, 'EINST-S1: Trigger auf schule.regel – jede Wertänderung erhöht die Revision im Katalog und kommt ins Protokoll (Seite oder außen)')


def lesen_body():
    return f"""
-- EINST-S1: Einstellungsseite lesen. Katalog (einstellbar ja und gesperrt sichtbar; später, innere und technische Regeln nur als Zahl), geltende Werte,
-- Revision (dauerhaft, vom Trigger auf schule.regel geführt) und „geändert am“ je Regel, Stufen-Freigabe, Verlauf (neueste zuerst, höchstens {VERLAUF_MAX}).
begin
  return jsonb_build_object('ok', true, 'stand', 'einst-s1',
    'freigegeben_stufen', coalesce((select jsonb_agg(distinct k.stufe order by k.stufe) from schule.regel_katalog k where k.schreibbar), '[]'::jsonb),
    'gruppen', {jq(katalog()['gruppen'])}, 'stufen', {jq(katalog()['meta']['stufen'])},
    'regeln', coalesce((select jsonb_agg(jsonb_build_object('schluessel', k.schluessel, 'gruppe', k.gruppe, 'untergruppe', k.untergruppe, 'einstellbar', k.einstellbar,
                 'stufe', k.stufe, 'block', k.block, 'typ', k.typ, 'json_typ', k.json_typ, 'min', k.min, 'max', k.max, 'schritt', k.schritt, 'standard', k.standard,
                 'aus_wert', case when k.hat_aus then k.aus_wert end, 'hat_aus', k.hat_aus, 'risiko', k.risiko, 'wirkung_ab', k.wirkung_ab,
                 'abhaengigkeit', k.bedingungen, 'schreibbar', k.schreibbar,
                 'wert', r.wert, 'wert_vorhanden', r.schluessel is not null, 'revision', k.revision, 'geaendert_am', k.geaendert_am) || k.info
               order by k.gruppe, k.stufe nulls last, k.schluessel)
             from schule.regel_katalog k left join schule.regel r on r.schluessel = k.schluessel
            where k.einstellbar in ('ja', 'nein-gesperrt')), '[]'::jsonb),
    'weitere', (select jsonb_object_agg(x.einstellbar, x.n) from (select k.einstellbar, count(*) n from schule.regel_katalog k
                  where k.einstellbar not in ('ja', 'nein-gesperrt') group by 1) x),
    'verlauf', coalesce((select jsonb_agg(jsonb_build_object('am', p.am, 'wer', p.wer, 'anfrage_id', p.anfrage_id, 'gruppe_nr', p.gruppe_nr, 'schluessel', p.schluessel,
                 'art', p.art, 'alt', p.alt->'w', 'alt_vorhanden', p.alt is not null, 'neu', p.neu->'w', 'neu_vorhanden', p.neu is not null,
                 'revision_vorher', p.revision_vorher, 'revision', p.revision_nachher, 'wirkt_ab', p.wirkt_ab, 'bestaetigt', p.bestaetigt) order by p.am desc, p.id desc)
             from (select * from schule.regel_protokoll p where p.im_katalog order by p.am desc, p.id desc limit {VERLAUF_MAX}) p), '[]'::jsonb));
end """


LESEN = ('schule.einst_lesen()', kopf(('schule.einst_lesen', ''), 'jsonb'), lesen_body(), 'EINST-S1: Einstellungsseite lesen (Katalog, Werte, Revisionen, Verlauf) – nur lesen')

SETZEN = ('schule.einst_setzen(bigint, text, jsonb)', kopf(('schule.einst_setzen', 'p_wer_tn bigint, p_wer text, p_daten jsonb'), 'jsonb', v='volatile'), """
-- EINST-S1: Werte setzen – eine Liste {schluessel, wert, revision} in EINEM Aufruf, alles oder nichts. Berechtigung prüft die api-Funktion.
-- Ablauf: Eingabe -> gemeinsame Sperre (Transaktionssperre, dann Zeilen von schule.regel und schule.regel_katalog in fester Reihenfolge; höchstens 3 s
-- warten, sonst EINST_BESETZT) -> gleiche anfrage_id? -> je Schlüssel Katalog, Freigabe, Typ/Bereich, Revision, Bestätigung -> harte Abhängigkeiten am ganzen
-- Zielzustand -> je Schlüssel Schreibauftrag (txid, Anfrage, Akteur, alt -> neu) in schule.regel_schreibauftrag, dann ändern. Revision und Protokoll schreibt
-- der Trigger auf schule.regel; er ordnet die Änderung nur über den Schreibauftrag der Seite zu. EINST_BESETZT gilt für den GANZEN Schreibweg (Sperren,
-- Wiederanlegen einer extern gelöschten Zeile, Verklemmung): je Sperrwartezeit höchstens 3 s, dann nichts geändert.
declare v_ae jsonb := p_daten->'aenderungen'; v_anfrage text := p_daten->>'anfrage_id'; v_best boolean; v_md5 text; v_a schule.regel_anfrage; v_nr bigint;
  v_fehler jsonb := '[]'::jsonb; v_hinw jsonb := '[]'::jsonb; v_erg jsonb := '[]'::jsonb; x record; b record; k schule.regel_katalog; v_ziel jsonb := '{}'::jsonb;
  v_stand jsonb; v_code text; v_l jsonb; v_r jsonb; v_ok boolean; v_ant jsonb; v_keys text[]; n int := 0; v_rev int;
begin
  -- Eingabe (Fehler hier: Ausnahme, die Seite schickt so etwas nie)
  if v_anfrage is null or v_anfrage !~ '^[A-Za-z0-9_.:-]{8,100}$' then
    raise exception 'EINST_EINGABE: anfrage_id 8–100 Zeichen (Buchstaben, Ziffern, _ . : -)' using errcode = 'P0001'; end if;
  if jsonb_typeof(v_ae) is distinct from 'array' or jsonb_array_length(v_ae) = 0 or jsonb_array_length(v_ae) > 64 then
    raise exception 'EINST_EINGABE: aenderungen = Liste mit 1–64 Einträgen' using errcode = 'P0001'; end if;
  if p_daten ? 'bestaetigt' and jsonb_typeof(p_daten->'bestaetigt') <> 'boolean' then raise exception 'EINST_EINGABE: bestaetigt: true oder false' using errcode = 'P0001'; end if;
  v_best := coalesce((p_daten->>'bestaetigt')::boolean, false);
  if exists (select 1 from jsonb_array_elements(v_ae) e where jsonb_typeof(e) <> 'object' or jsonb_typeof(e->'schluessel') is distinct from 'string'
               or not (e ? 'wert') or jsonb_typeof(e->'revision') is distinct from 'number' or (e->>'revision') !~ '^[0-9]{1,9}$'
               or exists (select 1 from jsonb_object_keys(e) o where o not in ('schluessel', 'wert', 'revision'))) then
    raise exception 'EINST_EINGABE: jeder Eintrag {schluessel (Text), wert (auch null), revision (ganze Zahl)}' using errcode = 'P0001'; end if;
  if (select count(distinct e->>'schluessel') from jsonb_array_elements(v_ae) e) <> jsonb_array_length(v_ae) then
    raise exception 'EINST_EINGABE: ein Schlüssel kommt mehrfach vor' using errcode = 'P0001'; end if;
  v_keys := array(select e->>'schluessel' from jsonb_array_elements(v_ae) e order by 1);
  -- normalisierte Nutzlast (sortiert, nur die drei Felder, bestaetigt) + Kennung
  v_md5 := md5(coalesce(p_wer_tn::text, '-') || '|' || jsonb_build_object('bestaetigt', v_best,
             'aenderungen', (select jsonb_agg(jsonb_build_object('schluessel', e->>'schluessel', 'wert', e->'wert', 'revision', (e->>'revision')::int)
                                              order by e->>'schluessel') from jsonb_array_elements(v_ae) e))::text);
  -- gemeinsame Sperre: alle Einstellungs-Aufrufe nacheinander; dazu die betroffenen Zeilen in fester Reihenfolge (schule.regel, dann Katalog – dieselbe
  -- Reihenfolge wie der Trigger). Ein Paket, das gleichzeitig dieselben Regeln in anderer Reihenfolge ändert, lässt höchstens 3 s warten (lock_timeout);
  -- eine Verklemmung bricht die Datenbank ab; ein gleichzeitiges Wiederanlegen einer extern gelöschten Zeile scheitert erst beim INSERT. Alles: klare
  -- Meldung EINST_BESETZT statt Hänger, nichts geändert (der Handler umfasst den ganzen Weg bis zur Antwort).
  perform set_config('lock_timeout', '3s', true);
  begin
    perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
    perform 1 from schule.regel r where r.schluessel = any(v_keys) order by r.schluessel for update;
    perform 1 from schule.regel_katalog c where c.schluessel = any(v_keys) order by c.schluessel for update;
  select * into v_a from schule.regel_anfrage q where q.anfrage_id = v_anfrage;
  if v_a.nr is not null then
    if v_a.daten_md5 <> v_md5 then
      return jsonb_build_object('ok', false, 'geaendert', false, 'anfrage_id', v_anfrage,
        'fehler', jsonb_build_array(jsonb_build_object('code', 'EINST_ANFRAGE_ANDERS', 'text', 'Diese Anfrage-Nummer wurde schon für andere Werte verwendet.')));
    end if;
    return v_a.antwort || jsonb_build_object('geaendert', false, 'wiederholt', true);
  end if;
  -- je Schlüssel
  for x in select e->>'schluessel' s, e->'wert' w, (e->>'revision')::int rev from jsonb_array_elements(v_ae) e order by e->>'schluessel' loop
    select * into k from schule.regel_katalog c where c.schluessel = x.s;
    select case when r.schluessel is not null then jsonb_build_object('w', r.wert) end into v_stand from schule.regel r where r.schluessel = x.s;
    v_code := case when k.schluessel is null then 'EINST_UNBEKANNT'
                   when k.einstellbar <> 'ja' then 'EINST_GESPERRT'
                   when not k.schreibbar then 'EINST_STUFE_NICHT_FREIGEGEBEN'
                   else schule.einst_wert_fehler(k, x.w) end;
    if v_code is null then
      if x.rev <> k.revision then v_code := 'EINST_STAND_VERALTET';
      elsif k.risiko = 'hoch' and not v_best then v_code := 'EINST_BESTAETIGUNG_FEHLT'; end if;
    end if;
    if v_code is not null then
      v_fehler := v_fehler || jsonb_build_object('code', v_code, 'schluessel', x.s,
        'aktuell', case when k.schluessel is not null then jsonb_build_object('wert', v_stand->'w', 'wert_vorhanden', v_stand is not null, 'revision', k.revision) end);
    end if;
    v_ziel := v_ziel || jsonb_build_object(x.s, x.w);
  end loop;
  -- harte Abhängigkeiten am ganzen Zielzustand (neue Werte + unveränderte Partner; fehlende Zeile = Standard des Katalogs); weiche nur als Hinweis
  if jsonb_array_length(v_fehler) = 0 then
    for b in select distinct on (c->>'bedingung') c from schule.regel_katalog kk, jsonb_array_elements(kk.bedingungen) c
              where c->>'links' = any(v_keys) or c->>'rechts' = any(v_keys) or (c->>'unterstuetzt' = 'false' and kk.schluessel = any(v_keys)) loop
      if b.c->>'unterstuetzt' = 'false' then
        if b.c->>'art' = 'hart' then v_fehler := v_fehler || jsonb_build_object('code', 'EINST_BEDINGUNG_UNBEKANNT', 'bedingung', b.c->>'bedingung'); end if;
        continue;
      end if;
      v_l := coalesce(v_ziel->(b.c->>'links'), (select r.wert from schule.regel r where r.schluessel = b.c->>'links'),
                      (select c2.standard from schule.regel_katalog c2 where c2.schluessel = b.c->>'links'));
      v_r := coalesce(v_ziel->(b.c->>'rechts'), (select r.wert from schule.regel r where r.schluessel = b.c->>'rechts'),
                      (select c2.standard from schule.regel_katalog c2 where c2.schluessel = b.c->>'rechts'));
      v_ok := case when v_l is null or v_r is null or jsonb_typeof(v_l) = 'null' or jsonb_typeof(v_r) = 'null' then true
                   when jsonb_typeof(v_l) = 'number' and jsonb_typeof(v_r) = 'number' then
                     case b.c->>'op' when '<=' then (v_l #>> '{}')::numeric <= (v_r #>> '{}')::numeric else (v_l #>> '{}')::numeric >= (v_r #>> '{}')::numeric end
                   when jsonb_typeof(v_l) = 'string' and jsonb_typeof(v_r) = 'string' then
                     case b.c->>'op' when '<=' then (v_l #>> '{}')::date + (b.c->>'links_tage')::int <= (v_r #>> '{}')::date + (b.c->>'rechts_tage')::int
                                     else (v_l #>> '{}')::date + (b.c->>'links_tage')::int >= (v_r #>> '{}')::date + (b.c->>'rechts_tage')::int end
                   else false end;
      if not v_ok then
        if b.c->>'art' = 'hart' then
          v_fehler := v_fehler || jsonb_build_object('code', 'EINST_ABHAENGIGKEIT', 'bedingung', b.c->>'bedingung', 'text', b.c->>'text',
                                                     'schluessel', jsonb_build_array(b.c->>'links', b.c->>'rechts'));
        else
          v_hinw := v_hinw || jsonb_build_object('bedingung', b.c->>'bedingung', 'text', b.c->>'text');
        end if;
      end if;
    end loop;
  end if;
  if jsonb_array_length(v_fehler) > 0 then
    return jsonb_build_object('ok', false, 'geaendert', false, 'anfrage_id', v_anfrage, 'fehler', v_fehler);
  end if;
  -- ändern: nur schule.regel; Revision und Protokoll schreibt der Trigger (als Seite, nur für die Schlüssel dieser Anfrage)
  insert into schule.regel_anfrage (anfrage_id, daten_md5, antwort) values (v_anfrage, v_md5, '{}'::jsonb) returning nr into v_nr;
  for x in select e->>'schluessel' s, e->'wert' w from jsonb_array_elements(v_ae) e order by e->>'schluessel' loop
    select * into k from schule.regel_katalog c where c.schluessel = x.s;
    select case when r.schluessel is not null then jsonb_build_object('w', r.wert) end into v_stand from schule.regel r where r.schluessel = x.s;
    if v_stand is not distinct from jsonb_build_object('w', x.w) then   -- gleicher Wert: keine Änderung, keine neue Revision
      v_erg := v_erg || jsonb_build_object('schluessel', x.s, 'alt', v_stand->'w', 'neu', x.w, 'revision_vorher', k.revision, 'revision', k.revision, 'unveraendert', true,
                                           'wirkung_ab', k.wirkung_ab);
      continue;
    end if;
    -- Schreibauftrag: nur diese Funktion schreibt ihn; der Trigger erkennt daran (Transaktion, Schlüssel, alt -> neu) die Seite
    insert into schule.regel_schreibauftrag (txid, anfrage_id, gruppe_nr, schluessel, alt, neu, wer_tn, wer, bestaetigt)
    values (txid_current(), v_anfrage, v_nr, x.s, v_stand, jsonb_build_object('w', x.w), p_wer_tn, p_wer, v_best);
    if v_stand is null then
      insert into schule.regel (schluessel, wert, hinweis) values (x.s, x.w, 'EINST-S1: ' || coalesce(k.info->>'titel', x.s));
    else
      update schule.regel set wert = x.w where schluessel = x.s;
    end if;
    select c.revision into v_rev from schule.regel_katalog c where c.schluessel = x.s;
    if v_rev <> k.revision + 1 then raise exception 'EINST-S1: Revision von % nicht fortgeschrieben (Trigger fehlt?)', x.s; end if;
    n := n + 1;
    v_erg := v_erg || jsonb_build_object('schluessel', x.s, 'alt', v_stand->'w', 'alt_vorhanden', v_stand is not null, 'neu', x.w, 'revision_vorher', k.revision,
                                         'revision', v_rev, 'wirkung_ab', k.wirkung_ab);
  end loop;
  if exists (select 1 from schule.regel_schreibauftrag a where a.txid = txid_current() and a.anfrage_id = v_anfrage and a.verbraucht_am is null) then
    raise exception 'EINST-S1: Schreibauftrag nicht verbraucht (Trigger fehlt oder Wert abweichend)'; end if;
  v_ant := jsonb_build_object('ok', true, 'geaendert', n > 0, 'anfrage_id', v_anfrage, 'gruppe_nr', v_nr, 'am', now(), 'aenderungen', v_erg, 'hinweise', v_hinw);
  update schule.regel_anfrage set antwort = v_ant where nr = v_nr;
  return v_ant;
  exception when lock_not_available or deadlock_detected or unique_violation or serialization_failure then
    raise exception 'EINST_BESETZT: Die Regeln werden gerade anderweitig geändert – bitte gleich noch einmal senden (gleiche anfrage_id)' using errcode = 'P0001';
  end;
end """, 'EINST-S1: Werte der Einstellungsseite setzen (Liste, alles oder nichts, Revision, anfrage_id); Revision und Protokoll über den Trigger auf schule.regel')

API_PRUEF = """
begin
  perform schule.wer_tn(p_schluessel);   -- angemeldet? (sonst Ausnahme „Nicht angemeldet“)
  if not schule.einst_berechtigt(p_schluessel) then
    raise exception 'EINST_NICHT_BERECHTIGT: Nur Eltern/Lehrer mit Zuständigkeit für alle Kinder' using errcode = 'P0001'; end if;
"""
API_LESEN = ('api.schule_einstellungen_lesen(text, jsonb)',
             "create or replace function api.schule_einstellungen_lesen(p_schluessel text, p_daten jsonb default null)\n returns jsonb language plpgsql security definer set search_path to '' set jit to 'off'\n",
             API_PRUEF + "  return schule.einst_lesen();\nend ", 'EINST-S1: Einstellungsseite lesen (nur berechtigte Eltern/Lehrer)')
API_SETZEN = ('api.schule_einstellungen_setzen(text, jsonb)',
              "create or replace function api.schule_einstellungen_setzen(p_schluessel text, p_daten jsonb default null)\n returns jsonb language plpgsql security definer set search_path to '' set jit to 'off'\n",
              API_PRUEF + "  return schule.einst_setzen(schule.wer_tn(p_schluessel), schule.ww_von(p_schluessel), coalesce(p_daten, '{}'::jsonb));\nend ",
              'EINST-S1: Werte der Einstellungsseite setzen {aenderungen:[{schluessel, wert, revision}], anfrage_id, bestaetigt?} (nur berechtigte Eltern/Lehrer)')
FUNKTIONEN = [BERECHTIGT, WERT_FEHLER, TRIGGER_F, LESEN, SETZEN, API_LESEN, API_SETZEN]
TRIGGER = 'regel_einst_revision'   # AFTER INSERT OR UPDATE OR DELETE ON schule.regel FOR EACH ROW


# ---------- Voraussetzungen: Rechte-Funktionen, an den Repo-Stand gebunden ----------
def prosrc(datei, anfang):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(anfang)
    m = re.compile(r'as (\$[a-z]*\$)').search(s, i)
    j = s.index(m.group(1), m.end())
    return s[m.end():j]


VORAUS = {   # Funktion -> (Datei, Anfang); md5 des prosrc laut Repo – live mit einst_s1_lesen.sql gegenprüfen, abweichend: hier den Live-Wert eintragen
    'schule.ist_lern(text)': ('20261114_w150_lern_zugaenge_plan.sql', 'create or replace function schule.ist_lern('),
    'schule.lern_ich(text)': ('20261114_w150_lern_zugaenge_plan.sql', 'create or replace function schule.lern_ich('),
    'schule.wer_tn(text)': ('20261114_w150_lern_zugaenge_plan.sql', 'create or replace function schule.wer_tn('),
    'schule.ist_leiter(text)': ('20261114_w150_lern_zugaenge_plan.sql', 'create or replace function schule.ist_leiter('),
    'schule.sieht(text, bigint)': ('20261114_w150_lern_zugaenge_plan.sql', 'create or replace function schule.sieht('),
    'schule.ww_von(text)': ('20261205_ww_s_wackelt.sql', 'create or replace function schule.ww_von('),
}
LIVE_MD5 = {f: md5(prosrc(*v)) for f, v in VORAUS.items()}   # noch nicht live gelesen (Repo-Stand)
REGEL_SPALTEN = 'schluessel:text,wert:jsonb'   # mindestens diese Spalten; weitere nur, wenn sie leer sein dürfen oder einen Standard haben


def stand():
    k, z = zeilen()
    for f, _, t, _ in FUNKTIONEN:
        assert '$e1x$' not in t and '$function$' not in t, f
    werte = katalog_werte(z)
    assert '$e1k$' not in werte
    return {'funktionen': {f: md5(t) for f, _, t, _ in FUNKTIONEN}, 'katalog_werte_md5': md5(werte), 'n': len(z), 'zeilen': z}


INTERN = [f for f, _, _, _ in FUNKTIONEN if not f.startswith('api.')]
API = [f for f, _, _, _ in FUNKTIONEN if f.startswith('api.')]


def rechte_pruefung():
    """SQL-Ausdruck: Anzahl der Rechte-Verstöße (RLS aus; Tabellen-/Funktionsrechte für PUBLIC/anon/authenticated/council_mcp; api nicht für council_mcp)."""
    tab = ', '.join(sq(t) for t, *_ in TABELLEN)
    intern = ', '.join(sq(f) for f in INTERN)
    api = ', '.join(sq(f) for f in API)
    return f"""((select count(*) from unnest(array[{tab}]) t where not (select c.relrowsecurity from pg_class c where c.oid = to_regclass(t)))
      + (select count(*) from unnest(array[{tab}]) t, pg_roles ro where ro.rolname in ('anon', 'authenticated', 'council_mcp')
          and has_table_privilege(ro.oid, to_regclass(t), 'SELECT,INSERT,UPDATE,DELETE,TRUNCATE,REFERENCES,TRIGGER'))
      + (select count(*) from unnest(array[{tab}]) t where exists (select 1 from pg_class c, aclexplode(c.relacl) a where c.oid = to_regclass(t) and a.grantee = 0))
      + (select count(*) from unnest(array[{intern}, {api}]) f where exists (select 1 from pg_proc p, aclexplode(coalesce(p.proacl, acldefault('f', p.proowner))) a
                                                                      where p.oid = to_regprocedure(f) and a.grantee = 0))
      + (select count(*) from unnest(array[{intern}, {api}]) f, pg_roles ro where ro.rolname in ('anon', 'authenticated')
          and has_function_privilege(ro.oid, to_regprocedure(f), 'EXECUTE'))
      + (select count(*) from unnest(array[{intern}]) f, pg_roles ro where ro.rolname = 'council_mcp' and has_function_privilege(ro.oid, to_regprocedure(f), 'EXECUTE'))
      + (select count(*) from unnest(array[{api}]) f, pg_roles ro where ro.rolname = 'council_mcp' and not has_function_privilege(ro.oid, to_regprocedure(f), 'EXECUTE')))"""


def attribute_pruefung():
    """SQL-Ausdruck (Gegenprüfung 1413): Zahl der Abweichungen bei Eigenschaften, die der prosrc-Hash nicht erfasst – je Funktion SECURITY DEFINER wie
    vorgesehen, fester search_path = '' und Eigentümer = Eigentümer von schule.regel; je Tabelle derselbe Eigentümer."""
    teile = []
    for f, kopf_, _, _ in FUNKTIONEN:
        sd = 'true' if 'security definer' in kopf_ else 'false'
        teile.append(f"""(select count(*) from pg_proc p where p.oid = to_regprocedure({sq(f)}) and (p.prosecdef is distinct from {sd}
                     or not coalesce(p.proconfig @> array['search_path=""'], false) or p.proowner <> (select c.relowner from pg_class c where c.oid = 'schule.regel'::regclass)))""")
    for tb, *_ in TABELLEN:
        teile.append(f"(select count(*) from pg_class c where c.oid = to_regclass({sq(tb)}) and c.relowner <> (select c2.relowner from pg_class c2 where c2.oid = 'schule.regel'::regclass))")
    return '(' + '\n      + '.join(teile) + ')'


def trigger_zustand():
    """SQL: 'alt' (kein eigener Trigger), 'neu' (genau unser Trigger: AFTER INSERT/UPDATE/DELETE, je Zeile, aktiv, richtige Funktion), sonst 'sonst'."""
    return f"""case when not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = {sq(TRIGGER)}) then 'alt'
                 when exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = {sq(TRIGGER)} and not t.tgisinternal
                               and t.tgfoid = to_regprocedure({sq(TRIGGER_F[0])}) and t.tgenabled = 'O' and t.tgtype = 29
                               and t.tgqual is null and t.tgattr::text = '') then 'neu' else 'sonst' end"""


def paket(probe):
    st = stand()
    z = st['zeilen']
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    soll = soll_sql(z)
    voraus = ''.join(f"""  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)}));
  if d is distinct from {sq(m)} then fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet {m})', {sq(f)}, coalesce(d, 'fehlt')); end if;
""" for f, m in LIVE_MD5.items())
    zust_t = ''.join(f"""  z := z || case when to_regclass({sq(t)}) is null then 'alt'
                 when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                        where c.table_schema = 'schule' and c.table_name = {sq(t.split('.')[1])}) = {sq(sp)} then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text {sq(t + ' vorhanden, aber anders gebaut')}; end if;
""" for t, _, _, _, sp in TABELLEN)
    zust_f = ''.join(f"""  z := z || case when to_regprocedure({sq(f)}) is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(st['funktionen'][f])} then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text {sq(f + ' vorhanden, aber nicht im geprüften Stand')}; end if;
""" for f, _, _, _ in FUNKTIONEN)
    tab_anlegen = ''.join(f"""    execute $e1x${ddl}$e1x$;
""" + ''.join(f"    execute $e1x${ix}$e1x$;\n" for ix in idx) + f"""    execute 'alter table {t} enable row level security';
    execute 'revoke all on table {t} from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table {t} from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table {t} from authenticated'; end if;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute 'revoke all on table {t} from council_mcp'; end if;
    execute $e1x$comment on table {t} is {sq(k)}$e1x$;
""" for t, ddl, idx, k, _ in TABELLEN)
    fn_anlegen = ''.join(f"""    execute $e1x${kopf_}as $function${t}$function$
$e1x$;
    execute $e1x$revoke all on function {f} from public$e1x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $e1x$revoke all on function {f} from anon$e1x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $e1x$revoke all on function {f} from authenticated$e1x$; end if;
    execute $e1x$comment on function {f} is {sq(k)}$e1x$;
""" + (f"""    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute $e1x$grant execute on function {f} to council_mcp$e1x$; end if;
""" if f.startswith('api.') else '') for f, kopf_, t, k in FUNKTIONEN)
    stufe1 = 'array[' + ', '.join(sq(x) for x in STUFE1) + ']'
    nachher = '\n     or '.join(f"(select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(st['funktionen'][f])}" for f, _, _, _ in FUNKTIONEN)
    s = f"""-- EINST-S1 – Server der Einstellungsseite des Lehrers, Stufe 1 (Gegenprüfungen 1403, 1409) ({titel}).
-- Erzeugt von tools/tests/einst_s1_einspielen.py aus inhalte/plan/einstellungen-katalog.json – nicht von Hand ändern. Test: tools/tests/einst_s1_test.py.
-- Schnittstelle: inhalte/plan/einst-s1-schnittstelle.md.
-- Neu: Tabellen {', '.join(t for t, *_ in TABELLEN)} (RLS an, keine Rechte für Clients); Funktionen (md5 prosrc):
""" + ''.join(f"--   {f}  {m}\n" for f, m in st['funktionen'].items()) + f"""-- Neu: Trigger {TRIGGER} auf schule.regel (AFTER INSERT/UPDATE/DELETE, je Zeile): EINZIGER Weg zu Revision und Historie – jede Wertänderung, auch durch
--   Pakete, erhöht die Revision im Katalog und kommt ins Protokoll (Seite oder außen). Vorbedingung: schule.regel hat keine anderen Trigger.
-- Katalog: {st['n']} Schlüssel, schreibbar NUR Stufe 1 = {len(STUFE1)} Schlüssel: {', '.join(STUFE1)}. Zweitlauf vergleicht die TATSÄCHLICHEN Metadaten
--   (Prüfsumme aus den Spalten der Tabelle gegen dieselbe Prüfsumme der Soll-Werte), RLS und die wirksamen Rechte.
-- Unverändert: Spalten und Werte von schule.regel, schule.wd_regel und alle Leser, Rechte-Funktionen (gebunden: {', '.join(LIVE_MD5)}).
-- Weiche: alles alt -> anlegen; alles neu -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Kein DROP, kein DELETE.
do $e1s$
declare
  fehler text[] := '{{}}'; z text[] := '{{}}'; d text; n_alt int; n_neu int; v_kurz text; r record; v_x jsonb; v_y jsonb; v_nicht text[] := '{{}}';
  v_vor jsonb; v_kv jsonb; n int := 0; v_rev int; v_w jsonb; v_neu jsonb; v_id text; v_ok int := 0; v_soll text;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  -- Voraussetzungen
  if to_regclass('schule.regel') is null or to_regclass('schule.lernender') is null then
    raise exception 'EINST-S1 ABBRUCH – nichts geändert: schule.regel oder schule.lernender fehlt'; end if;
  if (select string_agg(c.column_name || ':' || c.data_type, ',' order by c.column_name) from information_schema.columns c
       where c.table_schema = 'schule' and c.table_name = 'regel' and c.column_name in ('schluessel', 'wert')) is distinct from {sq(REGEL_SPALTEN)} then
    fehler := fehler || text 'schule.regel hat nicht die Spalten schluessel text, wert jsonb'; end if;
  if exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'regel'
              and c.column_name not in ('schluessel', 'wert', 'hinweis') and c.is_nullable = 'NO' and c.column_default is null) then
    fehler := fehler || text 'schule.regel hat weitere Pflichtspalten ohne Standard'; end if;
  if not exists (select 1 from pg_constraint x where x.conrelid = 'schule.regel'::regclass and x.contype in ('p', 'u')
                  and x.conkey = array[(select a.attnum from pg_attribute a where a.attrelid = 'schule.regel'::regclass and a.attname = 'schluessel')]) then
    fehler := fehler || text 'schule.regel: schluessel ist nicht eindeutig'; end if;
  if exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and not t.tgisinternal and t.tgname <> {sq(TRIGGER)}) then
    fehler := fehler || format('schule.regel hat fremde Trigger: %s', (select string_agg(t.tgname, ', ') from pg_trigger t where t.tgrelid = 'schule.regel'::regclass
                                                                         and not t.tgisinternal and t.tgname <> {sq(TRIGGER)})); end if;
{voraus}  if cardinality(fehler) > 0 then raise exception 'EINST-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Zustand
{zust_t}{zust_f}  z := z || {trigger_zustand()};
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'Trigger {TRIGGER} vorhanden, aber anders gebaut oder abgeschaltet'; end if;
  v_soll := {soll};
  if z[1] = 'neu' then   -- tatsächliche Metadaten (Tabelle nur ansprechen, wenn es sie gibt: dynamisch)
    execute $e1k$select {meta('k')} from schule.regel_katalog k$e1k$ into d;
    if d is distinct from v_soll then z[1] := 'sonst'; fehler := fehler || text 'schule.regel_katalog: Metadaten weichen vom Katalog ab'; end if;
  end if;
  n_alt := (select count(*) from unnest(z) x where x = 'alt'); n_neu := (select count(*) from unnest(z) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  v_vor := (select jsonb_object_agg(rg.schluessel, rg.wert) from schule.regel rg);
  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
{tab_anlegen}{fn_anlegen}    insert into schule.regel_katalog ({', '.join(KAT_SPALTEN)}) select * from (values
{katalog_werte(z)}) v;
    execute $e1x$create trigger {TRIGGER} after insert or update or delete on schule.regel for each row execute function {TRIGGER_F[0]}$e1x$;
    v_kurz := 'eingespielt';
  end if;
  -- Selbstprüfung (Erst- und Zweitlauf): Funktionen, Trigger, tatsächliche Metadaten, Freigabe, RLS und Rechte, Werte unverändert
  if {nachher}
     or ({trigger_zustand()}) <> 'neu'
     or (select {meta('k')} from schule.regel_katalog k) is distinct from v_soll
     or (select count(*) from schule.regel_katalog) <> {st['n']}
     or (select array_agg(k.schluessel order by k.schluessel) from schule.regel_katalog k where k.schreibbar) is distinct from
        (select array_agg(x order by x) from unnest({stufe1}) x)
     or (select jsonb_object_agg(rg.schluessel, rg.wert) from schule.regel rg) is distinct from v_vor then
    raise exception 'EINST-S1 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  n := {rechte_pruefung()};
  if n > 0 then raise exception 'EINST-S1 ABBRUCH – nichts geändert: % Rechte-Verstöße (RLS, Tabellen- oder Funktionsrechte)', n; end if;
  n := {attribute_pruefung()};
  if n > 0 then raise exception 'EINST-S1 ABBRUCH – nichts geändert: % Abweichungen bei SECURITY DEFINER, search_path oder Eigentümer', n; end if;
  -- jeder schreibbare Schlüssel steht in schule.regel und hat einen Wert, den der Katalog erlaubt
  for r in select k.schluessel, schule.einst_wert_fehler(k, x.wert) f, x.schluessel is null fehlt from schule.regel_katalog k left join schule.regel x on x.schluessel = k.schluessel
            where k.schreibbar loop
    if r.fehlt or r.f is not null then fehler := fehler || format('%s: %s', r.schluessel, case when r.fehlt then 'fehlt in schule.regel' else r.f end); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'EINST-S1 ABBRUCH – nichts geändert: heutige Werte passen nicht zum Katalog: %', array_to_string(fehler, '; '); end if;
  v_kurz := format('%s; Katalog %s (schreibbar %s); nicht in schule.regel: %s; berechtigt-Logins: %s; Trigger an', v_kurz, (select count(*) from schule.regel_katalog),
                   (select count(*) from schule.regel_katalog k where k.schreibbar),
                   (select count(*) from schule.regel_katalog k where not exists (select 1 from schule.regel x where x.schluessel = k.schluessel)),
                   (select count(*) from schule.lern_login g where g.aktiv and g.rolle in ('eltern', 'lehrer') and g.lernender_id is null));
"""
    if probe:
        s += PROBE
        s += """  raise exception '%', left(format('EINST-S1 PROBELAUF %s – %s – ALLES zurückgerollt',
    case when cardinality(v_nicht) = 0 then 'bestanden' else 'NICHT vollständig (' || array_to_string(v_nicht, ', ') || ')' end, v_kurz), 595);
"""
    else:
        s += "  raise notice 'EINST-S1 %', v_kurz;\n"
    return s + 'end $e1s$;\n'


# Probe: je Stufe-1-Schlüssel A -> B -> A mit Revision, Wiederholung, andere Nutzlast, Ablehnungen; Außenänderungen (Gegenbeispiele 1409);
# am Ende Werte unverändert (dann alles zurück)
PROBE = """
  -- nur Probe: an den echten Werten (das Ende rollt alles zurück)
  v_kv := (select jsonb_object_agg(k.schluessel, k.revision) from schule.regel_katalog k);
  for r in select k.*, x.wert from schule.regel_katalog k join schule.regel x on x.schluessel = k.schluessel where k.schreibbar order by k.schluessel loop
    v_rev := r.revision;
    -- B = ein Schritt höher, am oberen Rand ein Schritt tiefer
    v_neu := to_jsonb(case when (r.wert #>> '{}')::numeric + (r.schritt #>> '{}')::numeric <= (r.max #>> '{}')::numeric
                           then (r.wert #>> '{}')::numeric + (r.schritt #>> '{}')::numeric else (r.wert #>> '{}')::numeric - (r.schritt #>> '{}')::numeric end);
    v_id := 'probe-a-' || r.schluessel;
    v_x := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', v_id, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.schluessel, 'wert', v_neu, 'revision', v_rev))));
    if not (v_x->>'ok')::boolean or (select x.wert from schule.regel x where x.schluessel = r.schluessel) <> v_neu then v_nicht := v_nicht || ('setzen ' || r.schluessel); continue; end if;
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', v_id, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.schluessel, 'wert', v_neu, 'revision', v_rev))));
    if not coalesce((v_y->>'wiederholt')::boolean, false) or (v_y - 'geaendert' - 'wiederholt') <> (v_x - 'geaendert') then v_nicht := v_nicht || ('wiederholt ' || r.schluessel); end if;
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', v_id, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.schluessel, 'wert', r.wert, 'revision', v_rev + 1))));
    if v_y->'fehler'->0->>'code' is distinct from 'EINST_ANFRAGE_ANDERS' then v_nicht := v_nicht || ('andere Nutzlast ' || r.schluessel); end if;
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-c-' || r.schluessel, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.schluessel, 'wert', r.wert, 'revision', v_rev))));
    if v_y->'fehler'->0->>'code' is distinct from 'EINST_STAND_VERALTET' then v_nicht := v_nicht || ('veraltet ' || r.schluessel); end if;
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-b-' || r.schluessel, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.schluessel, 'wert', r.wert, 'revision', v_rev + 1))));
    if not (v_y->>'ok')::boolean or (select x.wert from schule.regel x where x.schluessel = r.schluessel) <> r.wert or (v_y->'aenderungen'->0->>'revision')::int <> v_rev + 2 then
      v_nicht := v_nicht || ('zurück ' || r.schluessel); else v_ok := v_ok + 1; end if;
  end loop;
  -- Außenänderungen (Gegenprüfung 1409) an cockpit_lerntage: Paket setzt B, Seite liest, Paket setzt C -> Auftrag auf Basis von B abgelehnt;
  -- Rückkehr von außen auf den Ausgangswert: Revision steigt weiter; alles im Protokoll als aussen
  select x.wert, k.revision into v_w, v_rev from schule.regel x join schule.regel_katalog k on k.schluessel = x.schluessel where x.schluessel = 'cockpit_lerntage';
  update schule.regel set wert = to_jsonb((v_w #>> '{}')::int + 1) where schluessel = 'cockpit_lerntage';
  v_x := schule.einst_lesen();
  n := (select (e->>'revision')::int from jsonb_array_elements(v_x->'regeln') e where e->>'schluessel' = 'cockpit_lerntage');
  update schule.regel set wert = to_jsonb((v_w #>> '{}')::int + 2) where schluessel = 'cockpit_lerntage';
  v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-aussen-1', 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', 'cockpit_lerntage', 'wert', 5, 'revision', n))));
  if n <> v_rev + 1 or v_y->'fehler'->0->>'code' is distinct from 'EINST_STAND_VERALTET' or (v_y->'fehler'->0->'aktuell'->>'revision')::int <> v_rev + 2 then
    v_nicht := v_nicht || text 'Außenänderung zweimal'; end if;
  update schule.regel set wert = v_w where schluessel = 'cockpit_lerntage';
  if (select k.revision from schule.regel_katalog k where k.schluessel = 'cockpit_lerntage') <> v_rev + 3
     or (select count(*) from schule.regel_protokoll p where p.schluessel = 'cockpit_lerntage' and p.art = 'aussen' and p.revision_nachher > v_rev) <> 3 then
    v_nicht := v_nicht || text 'Rückkehr von außen'; end if;
  -- Ablehnungen: falscher Typ, Schritt, Bereich, unbekannt, gesperrt, nicht freigegebene Stufe, null
  for r in select * from (values ('cockpit_fehler', '"2"'::jsonb, 'EINST_TYP'), ('cockpit_fehler', '2.5'::jsonb, 'EINST_GANZZAHL'), ('sterne_wdh_richtig', '7'::jsonb, 'EINST_SCHRITT'),
                              ('cockpit_lerntage', '61'::jsonb, 'EINST_BEREICH'), ('gibt_es_nicht', '1'::jsonb, 'EINST_UNBEKANNT'), ('stufe3_nicht_schwer_an', '1'::jsonb, 'EINST_GESPERRT'),
                              ('misch_jede', '4'::jsonb, 'EINST_STUFE_NICHT_FREIGEGEBEN'), ('cockpit_fehler', 'null'::jsonb, 'EINST_NULL_NICHT_ERLAUBT')) q(s, w, c) loop
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-f-' || r.s || '-' || r.c, 'aenderungen', jsonb_build_array(jsonb_build_object('schluessel', r.s, 'wert', r.w, 'revision', 0))));
    if v_y->'fehler'->0->>'code' is distinct from r.c then v_nicht := v_nicht || format('Ablehnung %s %s: %s', r.s, r.c, coalesce(v_y->'fehler'->0->>'code', 'angenommen')); end if;
  end loop;
  -- Berechtigung: ohne gültigen Zugang keine Antwort
  begin
    perform api.schule_einstellungen_lesen('probe-kein-zugang', '{}'::jsonb);
    v_nicht := v_nicht || text 'ohne Zugang gelesen';
  exception when others then null;
  end;
  -- lesen
  v_x := schule.einst_lesen();
  if jsonb_array_length(v_x->'regeln') <> (select count(*) from schule.regel_katalog k where k.einstellbar in ('ja', 'nein-gesperrt')) or v_x->'freigegeben_stufen' <> '[1]'::jsonb
     or not exists (select 1 from jsonb_array_elements(v_x->'verlauf') e where e->>'art' = 'aussen') then v_nicht := v_nicht || text 'lesen'; end if;
  -- am Ende: Werte unverändert; Revisionen nie gesunken (+2 je Schlüssel, cockpit_lerntage +5)
  if (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x) is distinct from v_vor then v_nicht := v_nicht || text 'Werte nicht wie vorher'; end if;
  if exists (select 1 from schule.regel_katalog k where k.schreibbar and k.revision <> (v_kv->>k.schluessel)::int + case when k.schluessel = 'cockpit_lerntage' then 5 else 2 end) then
    v_nicht := v_nicht || text 'Revisionen'; end if;
  if exists (select 1 from schule.regel_schreibauftrag a where a.verbraucht_am is null) then v_nicht := v_nicht || text 'Schreibauftrag offen'; end if;
  v_kurz := v_kurz || format('; A>B>A %s/%s, Protokoll %s Zeilen (aussen %s)', v_ok, (select count(*) from schule.regel_katalog k where k.schreibbar),
                             (select count(*) from schule.regel_protokoll), (select count(*) from schule.regel_protokoll p where p.art = 'aussen'));
"""


def lesen():
    st = stand()
    stufe1 = ', '.join(sq(x) for x in STUFE1)
    return f"""-- EINST-S1: Gegenprüfen an der echten Datenbank – REINE SELECT-Abfrage, ändert nichts. Ein JSON. Erzeugt von tools/tests/einst_s1_einspielen.py.
-- Inhalt: Spalten, Schlüssel und Trigger von schule.regel (Vorbedingung des Pakets: keine fremden Trigger); md5 der Rechte-Funktionen (erwartet = Repo-Stand); Zugänge je Rolle (nur Zahlen, keine Namen/Schlüssel);
-- Werte der 15 Stufe-1-Schlüssel; Katalog-Schlüssel, die in schule.regel fehlen; vorhandene Objekte von EINST-S1.
select jsonb_build_object(
  'regel_spalten', (select jsonb_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable || ':' || coalesce(c.column_default, '-') order by c.ordinal_position)
                      from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'regel'),
  'regel_schluessel', (select jsonb_agg(pg_get_constraintdef(x.oid)) from pg_constraint x where x.conrelid = to_regclass('schule.regel')),
  'regel_trigger', (select coalesce(jsonb_agg(t.tgname), '[]') from pg_trigger t where t.tgrelid = to_regclass('schule.regel') and not t.tgisinternal),
  'regel_trigger_fremd', (select count(*) from pg_trigger t where t.tgrelid = to_regclass('schule.regel') and not t.tgisinternal and t.tgname <> {sq(TRIGGER)}),
  'schreibauftraege_offen', case when to_regclass('schule.regel_schreibauftrag') is not null
                              then (xpath('/row/n/text()', query_to_xml('select count(*) n from schule.regel_schreibauftrag where verbraucht_am is null', false, true, '')))[1]::text end,
  'einst_trigger', (select jsonb_build_object('aktiv', t.tgenabled = 'O', 'typ', t.tgtype, 'bedingung', t.tgqual is not null, 'spalten', t.tgattr::text) from pg_trigger t where t.tgrelid = to_regclass('schule.regel') and t.tgname = {sq(TRIGGER)}),
  'regel_zeilen', (select count(*) from schule.regel),
  'rechte_funktionen', (select jsonb_object_agg(f.f, jsonb_build_object('md5', (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(f.f)), 'erwartet', f.m,
                                                    'gleich', (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(f.f)) = f.m))
                          from (values {', '.join(f"({sq(f)}, {sq(m)})" for f, m in LIVE_MD5.items())}) f(f, m)),
  'ist_eltern_md5', (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.ist_eltern(text)')),
  'lern_logins', (select coalesce(jsonb_object_agg(q.k, q.n), '{{}}') from (select g.rolle || case when g.lernender_id is null then ':alle' else ':ein_kind' end
                    || case when g.aktiv then '' else ':inaktiv' end k, count(*) n from schule.lern_login g group by 1) q),
  'council_leiten', (select count(*) from council.zugaenge z where z.aktiv and 'leiten' = any(z.rechte)),
  'aktive_kinder', (select count(*) from schule.lernender l where l.aktiv),
  'stufe1', (select jsonb_object_agg(s.s, (select r.wert from schule.regel r where r.schluessel = s.s)) from unnest(array[{stufe1}]) s(s)),
  'stufe1_fehlt', (select coalesce(jsonb_agg(s.s), '[]') from unnest(array[{stufe1}]) s(s) where not exists (select 1 from schule.regel r where r.schluessel = s.s)),
  'katalog_fehlt_in_regel', (select coalesce(jsonb_agg(s.s order by s.s), '[]') from unnest(array[{', '.join(sq(x['schluessel']) for x in st['zeilen'])}]) s(s)
                               where not exists (select 1 from schule.regel r where r.schluessel = s.s)),
  'regel_nicht_im_katalog', (select coalesce(jsonb_agg(r.schluessel order by r.schluessel), '[]') from schule.regel r
                               where r.schluessel not in ({', '.join(sq(x['schluessel']) for x in st['zeilen'])})),
  'einst_s1', jsonb_build_object('katalog', to_regclass('schule.regel_katalog') is not null, 'protokoll', to_regclass('schule.regel_protokoll') is not null,
                                 'api_lesen', to_regprocedure('api.schule_einstellungen_lesen(text, jsonb)') is not null,
                                 'api_setzen', to_regprocedure('api.schule_einstellungen_setzen(text, jsonb)') is not null))::text einst_s1;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'einst_s1_einspielen.sql': e, AUS / 'einst_s1_probe.sql': paket(True), AUS / 'einst_s1_lesen.sql': lesen()}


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
        st = stand()
        print('Katalog', st['n'], 'Werte-md5', st['katalog_werte_md5']); print(json.dumps(st['funktionen'], indent=1)); print('Rechte (Repo):', json.dumps(LIVE_MD5, indent=1))
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
