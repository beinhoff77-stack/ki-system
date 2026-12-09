"""EINST-ERLASS – die zwei Erlass-Regeln wdh_erlass_direkt und wdh_erlass_sauber auf der Einstellungsseite einstellbar machen (reine Katalog-Änderung).

Was sich ändert: zwei Zeilen in schule.regel_katalog (von „Innere Regeln, gesperrt“ nach „Wiederholungsstufen, einstellbar“: typ zahl 0..2, Schritt 1, Stufe 1, schreibbar,
neue Texte, Revision + 1). Nichts sonst: keine Funktion, schule.regel (Werte 2 und 1), alle anderen Katalogzeilen und die Obergrenze wdh_spruenge_max / wdh_erlass_sterne bleiben.
Belegt am 9.12.2026 live (siehe inhalte/plan/einst-erlass.md): gelesen wird der Wert von schule.karte_wdh_ereignis (Trigger) im Augenblick der ersten bestandenen fälligen
Wiederholung, nicht bei der Landung; 0 = nichts wird übersprungen, Werte über wdh_spruenge_max (2) und über „4 − Stufe“ werden gekappt; kein Fehler, keine Division.
Erzeugt
  supabase/migrations/20270109_einst_erlass.sql = tools/tests/aus/einst_erlass_einspielen.sql   Einspielen
  tools/tests/aus/einst_erlass_probe.sql        wie Einspielen, nur v_probe = true: rollt ALLES zurück, meldet „PROBELAUF bestanden“
  tools/tests/aus/einst_erlass_ruecknahme.sql   stellt die zwei Katalogzeilen wieder her (Revision bleibt stehen)
Aufruf: python3 -I tools/tests/einst_erlass_einspielen.py [--pruefen]
"""
import hashlib
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20270109_einst_erlass.sql'
KEYS = ['wdh_erlass_direkt', 'wdh_erlass_sauber']
LIVE_MD5 = '14fb6315891b3019bb0cd3be0f64097a'   # md5 der zwei Zeilen live 9.12.2026 (to_jsonb(k) - revision - geaendert_am, '|', nach Schlüssel)
BIND = {'schule.einst_berechtigt(text)': '0e88595d0336305a8429e4b7c84dbfd5',
        'schule.einst_regel_geaendert()': '6a5f10cd9d5cdd43f068fea30ad622b9',
        'schule.einst_lesen()': '5f28b5757c2c35c5814626710917db4a',
        'schule.einst_setzen(bigint, text, jsonb)': '63e29f2396333868e9c554d7776b6a6c',
        'api.schule_einstellungen_lesen(text, jsonb)': 'c9e3ebd4024e185a33644f2a46e32aa0',
        'api.schule_einstellungen_setzen(text, jsonb)': 'eeac2ad25bbfc1a84cf1955d135e498a',
        'schule.einst_wert_fehler(schule.regel_katalog, jsonb)': 'd51b40cb54023d2cc4f05e4fa0297885',
        'schule.wd_regel(text, integer)': 'b2e045da0269f7c06d0c89e96fea1dcf',
        'schule.karte_wdh_ereignis()': '80e2d20d3df01cae6795a2be342f19ad'}

# Zeilen wie live (Zustand „alt“): nur die Spalten, die das Paket ändert, plus info
ALT = {
    'wdh_erlass_direkt': {'untergruppe': 'Innere Regeln', 'einstellbar': 'nein-innere-Regel', 'stufe': None, 'min': None, 'max': None, 'schritt': None, 'schreibbar': False,
        'info': {'titel': 'Erlass nach direkter Landung', 'einheit': '',
                 'erklaerung': 'Wie viele Wiederholungen nach direkter Landung und bestandener erster Wiederholung entfallen (heute 2).',
                 'begruendung': 'Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Erlass.',
                 'risiko_grund': 'Gelerntes würde zu früh nicht mehr wiederholt', 'heutiger_wert': 2, 'wirkung_hinweis': '', 'bereich_geschaetzt': False}},
    'wdh_erlass_sauber': {'untergruppe': 'Innere Regeln', 'einstellbar': 'nein-innere-Regel', 'stufe': None, 'min': None, 'max': None, 'schritt': None, 'schreibbar': False,
        'info': {'titel': 'Erlass nach sauberer Landung', 'einheit': '',
                 'erklaerung': 'Wie viele Wiederholungen nach sauberer Landung entfallen (heute 1).',
                 'begruendung': 'Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Erlass.',
                 'risiko_grund': 'Gelerntes würde zu früh nicht mehr wiederholt', 'heutiger_wert': 1, 'wirkung_hinweis': '', 'bereich_geschaetzt': False}},
}
GILT = ('Gilt ab der nächsten bestandenen ersten Wiederholung einer Etappe – auch für Etappen, die schon gelandet sind, deren erste Wiederholung aber noch aussteht. '
        'Schon gebuchte Erlasse bleiben. Nur bei eigener Landung (nicht gesetzt, nicht wieder gelandet); je Landung entfallen insgesamt höchstens 2 Wiederholungen (nicht einstellbar).')
NEU = {
    'wdh_erlass_direkt': {'untergruppe': 'Wiederholungsstufen', 'einstellbar': 'ja', 'stufe': 1, 'min': 0, 'max': 2, 'schritt': 1, 'schreibbar': True,
        'info': {'titel': 'Erlass nach direkter Landung', 'einheit': 'Wiederholungen',
                 'erklaerung': 'Wie viele Wiederholungen übersprungen werden, wenn eine Etappe direkt (ohne Fehler) gelandet ist und die erste Wiederholung bestanden wurde. '
                               '0 = keine überspringen, 2 = heute: Nach der bestandenen Wiederholung A entfallen B und C, als Nächstes kommt D. '
                               'Für übersprungene Wiederholungen gibt es heute trotzdem die Wiederholungs-Sterne (eigene Regel, hier nicht einstellbar).',
                 'risiko_grund': 'Mit einem höheren Wert wird Gelerntes seltener wiederholt.', 'heutiger_wert': 2,                  'wirkung_hinweis': GILT, 'bereich_geschaetzt': False}},
    'wdh_erlass_sauber': {'untergruppe': 'Wiederholungsstufen', 'einstellbar': 'ja', 'stufe': 1, 'min': 0, 'max': 2, 'schritt': 1, 'schreibbar': True,
        'info': {'titel': 'Erlass nach sauberer Landung', 'einheit': 'Wiederholungen',
                 'erklaerung': 'Wie viele Wiederholungen übersprungen werden, wenn eine Etappe sauber gelandet ist (nur wenige Fehler) und die erste Wiederholung bestanden wurde. '
                               '0 = keine überspringen, 1 = heute: Nach der bestandenen Wiederholung A entfällt B, als Nächstes kommt C. '
                               'Sinnvoll ist ein Wert, der nicht höher ist als bei direkter Landung.',
                 'risiko_grund': 'Mit einem höheren Wert wird Gelerntes seltener wiederholt.', 'heutiger_wert': 1,                  'wirkung_hinweis': GILT, 'bereich_geschaetzt': False}},
}
# unveränderte Spalten beider Zeilen (live)
FEST = {'wdh_erlass_direkt': {'schluessel': 'wdh_erlass_direkt', 'gruppe': 'wiederholung', 'block': None, 'typ': 'zahl', 'json_typ': None, 'standard': 2, 'aus_wert': None, 'hat_aus': False,
                              'risiko': 'hoch', 'wirkung_ab': 'nur neue Fälle', 'bedingungen': []},
        'wdh_erlass_sauber': {'schluessel': 'wdh_erlass_sauber', 'gruppe': 'wiederholung', 'block': None, 'typ': 'zahl', 'json_typ': None, 'standard': 1, 'aus_wert': None, 'hat_aus': False,
                              'risiko': 'hoch', 'wirkung_ab': 'nur neue Fälle', 'bedingungen': []}}


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def pgj(v):
    """Text wie PostgreSQL jsonb::text (Schlüssel nach Länge, dann Bytes; „, “ und „: “)."""
    if isinstance(v, dict):
        return '{' + ', '.join(json.dumps(k, ensure_ascii=False) + ': ' + pgj(v[k]) for k in sorted(v, key=lambda s: (len(s.encode()), s.encode()))) + '}'
    if isinstance(v, list):
        return '[' + ', '.join(pgj(x) for x in v) + ']'
    return json.dumps(v, ensure_ascii=False)


def volle_zeile(k, teil):
    z = dict(FEST[k]); z.update({c: teil[c] for c in ('untergruppe', 'einstellbar', 'stufe', 'min', 'max', 'schritt', 'schreibbar', 'info')})
    return z


def zeilen_md5(d):
    return md5('|'.join(pgj(volle_zeile(k, d[k])) for k in sorted(KEYS)))


assert zeilen_md5(ALT) == LIVE_MD5, 'ALT muss die Live-Zeilen sein'
NEU_MD5 = zeilen_md5(NEU)


def sq(s):
    return "'" + str(s).replace("'", "''") + "'"


def jl(v):
    return sq(json.dumps(v, ensure_ascii=False)) + '::jsonb'


def werte(d):
    """VALUES für update … from: Schlüssel und alle geänderten Spalten."""
    z = []
    for k in KEYS:
        t = d[k]
        z.append('    (' + ', '.join([sq(k), sq(t['untergruppe']), sq(t['einstellbar']), 'null::smallint' if t['stufe'] is None else f"{t['stufe']}::smallint",
                                       'null::jsonb' if t['min'] is None else jl(t['min']), 'null::jsonb' if t['max'] is None else jl(t['max']),
                                       'null::jsonb' if t['schritt'] is None else jl(t['schritt']), 'true' if t['schreibbar'] else 'false', jl(t['info'])]) + ')')
    return ',\n'.join(z)


SPALTEN = 'k, ug, ei, st, mi, ma, sc, sb, info'
SETZEN = 'untergruppe = v.ug, einstellbar = v.ei, stufe = v.st, min = v.mi, max = v.ma, schritt = v.sc, schreibbar = v.sb, info = v.info'
ZEILEN = "(select md5(string_agg((to_jsonb(c) - 'revision' - 'geaendert_am')::text, '|' order by c.schluessel collate \"C\")) from schule.regel_katalog c where c.schluessel = any(k))"
ANDERE = "(select md5(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate \"C\")) from schule.regel_katalog c where c.schluessel <> all(k))"
REGEL = "(select md5(string_agg(to_jsonb(x)::text, '|' order by x.schluessel collate \"C\")) from schule.regel x)"


ABFRAGE = ('select ' + ZEILEN + ', ' + ANDERE + ', ' + REGEL).replace('(k)', "(array['wdh_erlass_direkt', 'wdh_erlass_sauber'])").replace("'", "''")   # eine Abfrage: Zeilen, andere Zeilen, schule.regel (als Prüfsummen)


def paket(probe):
    bind = ',\n    '.join(f"({sq(f)}, {sq(m)})" for f, m in BIND.items())
    return f"""-- EINST-ERLASS (9.12.2026): wdh_erlass_direkt und wdh_erlass_sauber auf der Einstellungsseite einstellbar (0 bis 2, Schritt 1; 0 = kein Erlass). Nur zwei Katalogzeilen, Revision + 1.
-- Erzeugt von tools/tests/einst_erlass_einspielen.py. Probelauf = diese Datei mit v_probe = true (rollt alles zurück). Nicht angefasst: Funktionen, schule.regel, andere Zeilen.
-- Bindung (sonst Abbruch „nichts geändert“): 9 Funktionen im geprüften Stand, beide Zeilen exakt wie live ({LIVE_MD5}) oder schon wie vom Paket ({NEU_MD5}), Werte 0 bis 2.
-- Selbstprüfung: genau diese 2 Zeilen geändert, alles andere gleich; einst_setzen im Savepoint (zurückgesetzt): 0, 1, 2 angenommen, -1, 3, 1.5, 1.0, Text, null abgelehnt.
do $ee$
declare
  v_probe boolean := {'true' if probe else 'false'};   -- true = Probelauf: am Ende ALLES zurückrollen
  k text[] := array['wdh_erlass_direkt', 'wdh_erlass_sauber']; r record; q record; fehler text[] := '{{}}'; v_z text; v_y jsonb; v_a text; v_b text; v_c text; v_rev int[]; v_n int; v_m text := ''; v_e text := '';
  v_neu constant text := '{NEU_MD5}'; v_alt constant text := '{LIVE_MD5}'; v_q constant text := '{ABFRAGE}'; v_z1 text; v_a1 text; v_b1 text;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null or to_regclass('schule.regel_schreibauftrag') is null then
    raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: EINST-S1 ist nicht eingespielt'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    {bind}) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s md5 %s, erwartet %s', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()'))
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then fehler := fehler || text 'Trigger nicht wie erwartet'; end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));   -- gleiche Sperre wie die Seite, dann Zeilen in fester Reihenfolge
  perform 1 from schule.regel x where x.schluessel = any(k) order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel for update;
  if (select count(*) from schule.regel_katalog) <> 66 or (select count(*) from schule.regel_katalog c where c.schluessel = any(k)) <> 2 then
    raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: Katalog hat nicht 66 Zeilen oder die zwei Zeilen fehlen'; end if;
  execute v_q into v_z1, v_a, v_b;
  v_z := case v_z1 when v_alt then 'alt' when v_neu then 'neu' else 'abweichend' end;
  if v_z = 'abweichend' then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: die zwei Katalogzeilen sind nicht im erwarteten Ausgangszustand (live 9.12.2026)'; end if;
  for r in select s, x.wert from unnest(k) s left join schule.regel x on x.schluessel = s loop
    if r.wert is null or jsonb_typeof(r.wert) <> 'number' or (r.wert #>> '{{}}') not in ('0', '1', '2') then fehler := fehler || format('%s: Wert %s ist keine Zahl 0 bis 2', r.s, coalesce(r.wert::text, 'fehlt')); end if;
  end loop;
  if (select count(*) from schule.regel_katalog where schreibbar) <> (case v_z when 'alt' then 17 else 19 end) then fehler := fehler || text 'Zahl der schreibbaren Einträge nicht wie erwartet'; end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  v_rev := array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C");
  if v_z = 'alt' then
    update schule.regel_katalog c set {SETZEN}, revision = c.revision + 1 from (values
{werte(NEU)}) v({SPALTEN}) where c.schluessel = v.k;
    v_m := 'Katalogzeilen geändert (Revision + 1)';
  else v_m := 'schon eingespielt, nichts geändert'; end if;
  -- Selbstprüfung (Erst- und Zweitlauf)
  execute v_q into v_z1, v_a1, v_b1;
  if v_z1 is distinct from v_neu then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: die zwei Zeilen sind nicht wie vom Paket'; end if;
  if v_a1 is distinct from v_a or v_b1 is distinct from v_b or (select count(*) from schule.regel_katalog) <> 66 or (select count(*) from schule.regel_katalog where schreibbar) <> 19 then
    raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: andere Katalogzeilen oder schule.regel haben sich verändert'; end if;
  if array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C") is distinct from
     (select array_agg(x + case v_z when 'alt' then 1 else 0 end) from unnest(v_rev) x) then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: Revision nicht wie erwartet'; end if;
  v_y := schule.einst_lesen();
  if (select count(*) from jsonb_array_elements(v_y->'regeln') e where e->>'schluessel' = any(k) and (e->>'schreibbar')::boolean and e->>'typ' = 'zahl' and e->>'untergruppe' = 'Wiederholungsstufen'
        and (e->>'min')::int = 0 and (e->>'max')::int = 2 and (e->>'schritt')::int = 1 and jsonb_typeof(e->'wert') = 'number' and e->>'titel' is not null and e->>'erklaerung' is not null) <> 2 then
    raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt die zwei Einträge nicht wie erwartet'; end if;
  -- einst_setzen im Savepoint (zurückgesetzt): 0, 1, 2 angenommen; -1, 3, 1.5, 1.0, Text, null abgelehnt, bei Ablehnung bleibt der Wert
  v_n := (select count(*) from schule.regel_protokoll) + (select count(*) from schule.regel_anfrage) + (select count(*) from schule.regel_schreibauftrag);
  begin
    for r in select s from unnest(k) s loop
      for q in select * from (values (1, '0', ''), (2, '1', ''), (3, '2', ''), (4, '-1', 'EINST_BEREICH'), (5, '3', 'EINST_BEREICH'), (6, '1.5', 'EINST_GANZZAHL'), (7, '1.0', 'EINST_GANZZAHL'),
                                      (8, '"1"', 'EINST_TYP'), (9, 'null', 'EINST_NULL_NICHT_ERLAUBT')) t(nr, w, c) loop
        v_c := (select x.wert::text from schule.regel x where x.schluessel = r.s);
        v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'ee-probe-' || r.s || '-' || q.nr, 'bestaetigt', true, 'aenderungen', jsonb_build_array(
                 jsonb_build_object('schluessel', r.s, 'wert', q.w::jsonb, 'revision', (select c.revision from schule.regel_katalog c where c.schluessel = r.s)))));
        if q.c = '' then
          if not coalesce((v_y->>'ok')::boolean, false) or (select x.wert::text from schule.regel x where x.schluessel = r.s) <> q.w then v_e := v_e || format('; %s %s nicht angenommen', r.s, q.w); end if;
        elsif coalesce((v_y->>'ok')::boolean, true) or v_y->'fehler'->0->>'code' is distinct from q.c or (select x.wert::text from schule.regel x where x.schluessel = r.s) <> v_c then
          v_e := v_e || format('; %s %s: %s statt %s', r.s, q.w, coalesce(v_y->'fehler'->0->>'code', 'angenommen'), q.c); end if;
      end loop;
    end loop;
    raise exception 'EE_ZURUECK';
  exception when others then
    if sqlerrm <> 'EE_ZURUECK' then raise; end if;
  end;
  if v_e <> '' then raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: einst_setzen verhält sich nicht wie erwartet%', v_e; end if;
  execute v_q into v_z1, v_a1, v_b1;
  if v_z1 is distinct from v_neu or v_b1 is distinct from v_b or v_a1 is distinct from v_a or v_n <> (select count(*) from schule.regel_protokoll) + (select count(*) from schule.regel_anfrage) + (select count(*) from schule.regel_schreibauftrag) then
    raise exception 'EINST-ERLASS ABBRUCH – nichts geändert: der Savepoint hat nicht alles zurückgesetzt'; end if;
  if v_probe then raise exception 'EINST-ERLASS PROBELAUF bestanden – ALLES zurückgerollt (%; einst_setzen 2 x 9 Aufrufe geprüft)', v_m; end if;
  raise notice 'EINST-ERLASS: %; Katalog 66, schreibbar 19; Werte heute wdh_erlass_direkt=%, wdh_erlass_sauber=%', v_m,
    (select x.wert::text from schule.regel x where x.schluessel = 'wdh_erlass_direkt'), (select x.wert::text from schule.regel x where x.schluessel = 'wdh_erlass_sauber');
end $ee$;
"""


def ruecknahme():
    return f"""-- EINST-ERLASS RÜCKNAHME – stellt die zwei Katalogzeilen wdh_erlass_direkt und wdh_erlass_sauber im Zustand vom 9.12.2026 wieder her (innere Regeln, gesperrt; Texte wie vorher).
-- Erzeugt von tools/tests/einst_erlass_einspielen.py. Revision wird NICHT zurückgesetzt (bleibt stehen, damit alte Formulare nie wieder gültig werden). schule.regel (Werte) bleibt: auf der Seite
-- geänderte Werte bleiben stehen und wirken weiter (der Leser karte_wdh_ereignis liest sie), sie werden NICHT auf 2 bzw. 1 zurückgesetzt. Funktionen und andere Zeilen werden nicht angefasst.
-- Abbruch „nichts geändert“: Zeilen weder wie vom Paket noch wie live; Zweitlauf: nichts zu tun. Eine do-Anweisung; lock_timeout 3 s; kein DELETE.
do $ez$
declare k text[] := array['wdh_erlass_direkt', 'wdh_erlass_sauber']; v_z text; v_a text; v_b text; v_rev int[]; v_z1 text; v_a1 text; v_b1 text;
  v_neu constant text := '{NEU_MD5}'; v_alt constant text := '{LIVE_MD5}'; v_q constant text := '{ABFRAGE}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel_katalog') is null then raise exception 'EINST-ERLASS RÜCKNAHME ABBRUCH – nichts geändert: EINST-S1 fehlt'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel x where x.schluessel = any(k) order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel for update;
  if (select count(*) from schule.regel_katalog c where c.schluessel = any(k)) <> 2 then raise exception 'EINST-ERLASS RÜCKNAHME ABBRUCH – nichts geändert: die zwei Zeilen fehlen'; end if;
  execute v_q into v_z1, v_a, v_b;
  v_z := case v_z1 when v_alt then 'alt' when v_neu then 'neu' else 'abweichend' end;
  if v_z = 'abweichend' then raise exception 'EINST-ERLASS RÜCKNAHME ABBRUCH – nichts geändert: die zwei Zeilen sind weder wie vom Paket noch wie vorher (inzwischen geändert)'; end if;
  if v_z = 'alt' then raise notice 'EINST-ERLASS RÜCKNAHME: nichts zu tun (Zeilen schon im alten Zustand)'; return; end if;
  v_rev := array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C");
  update schule.regel_katalog c set {SETZEN} from (values
{werte(ALT)}) v({SPALTEN}) where c.schluessel = v.k;
  execute v_q into v_z1, v_a1, v_b1;
  if v_z1 is distinct from v_alt or v_a1 is distinct from v_a or v_b1 is distinct from v_b
     or array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C") is distinct from v_rev
     or (select count(*) from schule.regel_katalog where schreibbar) <> 17 or (select count(*) from schule.regel_katalog) <> 66 then
    raise exception 'EINST-ERLASS RÜCKNAHME ABBRUCH – nichts geändert: Selbstprüfung (Zeilen wie live, Revision, andere Zeilen, schule.regel, 17 schreibbar) nicht bestanden'; end if;
  raise notice 'EINST-ERLASS RÜCKNAHME: zwei Katalogzeilen wie vor dem Paket (Revision bleibt); schreibbar 17; Werte in schule.regel unverändert';
end $ez$;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'einst_erlass_einspielen.sql': e, AUS / 'einst_erlass_probe.sql': paket(True), AUS / 'einst_erlass_ruecknahme.sql': ruecknahme()}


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
