"""EINST-WDH – zwei vorhandene Server-Schalter in den Katalog der Einstellungsseite aufnehmen (wdh_rueckfall, wdh_fragen_zaehlen) und die Seite gegen nicht-kanonische Zahlen absichern.

Teil A, Katalog: zwei Zeilen in schule.regel_katalog (typ zahl 0..1, schreibbar, stufe 1, Gruppe Wiederholung / „Wiederholungsstufen“). Die Werte in schule.regel bleiben, wie sie sind
  (JSON-Zahl 0/1). Die Leser (schule.wd_regel('wdh_rueckfall', 0) in karte_buchen/ueb_s2_*, schule.wd_regel('wdh_fragen_zaehlen', 1) in karte_wdh_zaehler) bleiben unverändert.
  Rücknahme LÖSCHT die Zeilen nicht, sondern schaltet sie ab (einstellbar nein-technisch, schreibbar false): die Katalog-Revision bleibt stehen und zählt (Trigger auf schule.regel)
  auch dann weiter, wenn der Wert nach der Rücknahme direkt in schule.regel geändert wird; erneutes Einspielen schaltet ein und erhöht die Revision um 1 – ein vor der Rücknahme
  gelesenes Formular (alte Revision) wird damit nie wieder gültig (EINST_STAND_VERALTET).
Teil B, Zahlendarstellung (gilt für ALLE schreibbaren Zahl-Einträge): schule.wd_regel und schule.sterne_regel wandeln den TEXT der JSON-Zahl mit ::int um; '12.0' (JSON 12.0) ist kein
  gültiger int – ein über die Seiten-Schnittstelle akzeptierter Wert 12.0 ließe jede Antwort scheitern. Lösung auf beiden Seiten, Verhalten für alle heutigen Werte gleich:
  (a) schule.einst_wert_fehler lehnt bei Ganzzahl-Typen jede nicht-kanonische Darstellung ab (Text der JSON-Zahl muss ^-?[0-9]+$ sein; sonst EINST_GANZZAHL) – auch bei „aus“-Werten;
  (b) schule.wd_regel und schule.sterne_regel lesen ganzzahlige Zahlen mit Skala (12.0) als int; alles andere (1.5, Text, true, null …) wirft wie bisher.
  Ersetzt werden damit drei Funktionen (md5 vorher/nachher unten; gleiche Attribute, Rechte und Eigentümer); die Rücknahme stellt die alten Funktionstexte EXAKT wieder her.
Erzeugt
  supabase/migrations/20270102_einst_wdh.sql = tools/tests/aus/einst_wdh_einspielen.sql   Einspielen
  tools/tests/aus/einst_wdh_probe.sql       Probelauf an der echten Datenbank: legt an/ersetzt, schreibt A>B>A über die Seiten-Funktion und direkt, rollt ALLES zurück
  tools/tests/aus/einst_wdh_ruecknahme.sql  Rücknahme: Katalogzeilen abschalten (Revision bleibt), alte Funktionstexte wiederherstellen
Aufruf:  python3 -I tools/tests/einst_wdh_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20270102_einst_wdh.sql'
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import einst_s1_einspielen as E  # noqa: E402  (Katalog-Hilfen: gleiche Prüfsumme wie bei EINST-S1)

NEU = ['wdh_rueckfall', 'wdh_fragen_zaehlen']
STUFE1 = sorted(E.STUFE1)
# unveränderte, strikt gebundene Funktionen – live gelesen am 6.12.2026
BIND = {'schule.einst_berechtigt(text)': '0e88595d0336305a8429e4b7c84dbfd5',
        'schule.einst_regel_geaendert()': '6a5f10cd9d5cdd43f068fea30ad622b9',
        'schule.einst_lesen()': '5f28b5757c2c35c5814626710917db4a',
        'schule.einst_setzen(bigint, text, jsonb)': '63e29f2396333868e9c554d7776b6a6c',
        'api.schule_einstellungen_lesen(text, jsonb)': 'c9e3ebd4024e185a33644f2a46e32aa0',
        'api.schule_einstellungen_setzen(text, jsonb)': 'eeac2ad25bbfc1a84cf1955d135e498a'}

# ---- die drei ersetzten Funktionen: alter Text (live, md5 geprüft) und neuer Text ----
EWF = 'schule.einst_wert_fehler(schule.regel_katalog, jsonb)'
WDR = 'schule.wd_regel(text, integer)'
STR = 'schule.sterne_regel(text)'
EWF_ALT = E.prosrc('20261226_einst_s1.sql', 'create or replace function schule.einst_wert_fehler(')
WDR_ALT = "\n  select coalesce((select (r.wert #>> '{}')::int from schule.regel r where r.schluessel = p), p_std);\n"
STR_ALT = "\n  select coalesce((select (wert #>> '{}')::int from schule.regel where schluessel = p), 0) "
ALT_MD5 = {EWF: '4cedba60620ab4cd457ff20983148d95', WDR: '5ce743b025555520c3628db48545f309', STR: '865548baa8a88c981b1ceb7d2014b9c1'}

_ANKER = "  if k.hat_aus and w = k.aus_wert then return null; end if;"
_NEU_ZEILE = ("  -- EINST-WDH: Ganzzahl-Typen nur in kanonischer Darstellung (12 statt 12.0, 1.00 …): schule.wd_regel/sterne_regel wandeln den Text der JSON-Zahl in int um;\n"
              "  -- gilt vor dem „aus“-Vergleich (jsonb: 0.0 = 0).\n"
              "  if jsonb_typeof(w) = 'number' and (k.typ in ('zahl', 'zahl_oder_aus', 'schalter3') or (k.typ = 'schalter' and coalesce(k.json_typ, 'zahl') = 'zahl'))\n"
              "     and ((w #>> '{}') collate \"C\") !~ '^-?[0-9]+$' then return 'EINST_GANZZAHL'; end if;\n")
assert EWF_ALT.count(_ANKER) == 1
EWF_NEU = EWF_ALT.replace(_ANKER, _NEU_ZEILE + _ANKER)
WDR_NEU = ("\n  select coalesce((select case when jsonb_typeof(r.wert) = 'number' and (r.wert #>> '{}')::numeric = trunc((r.wert #>> '{}')::numeric)\n"
           "                          then (r.wert #>> '{}')::numeric::int else (r.wert #>> '{}')::int end\n"
           "                    from schule.regel r where r.schluessel = p), p_std);\n")
STR_NEU = ("\n  select coalesce((select case when jsonb_typeof(wert) = 'number' and (wert #>> '{}')::numeric = trunc((wert #>> '{}')::numeric)\n"
           "                          then (wert #>> '{}')::numeric::int else (wert #>> '{}')::int end\n"
           "                    from schule.regel where schluessel = p), 0) ")


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


assert md5(EWF_ALT) == ALT_MD5[EWF] and md5(WDR_ALT) == ALT_MD5[WDR] and md5(STR_ALT) == ALT_MD5[STR], 'alte Funktionstexte = live'
NEU_MD5 = {EWF: md5(EWF_NEU), WDR: md5(WDR_NEU), STR: md5(STR_NEU)}
KOPF = {EWF: "schule.einst_wert_fehler(k schule.regel_katalog, w jsonb)\n returns text language plpgsql immutable set search_path to '' set jit to 'off'",
        WDR: "schule.wd_regel(p text, p_std integer)\n returns integer language sql stable set search_path to ''",
        STR: "schule.sterne_regel(p text)\n returns integer language sql stable set search_path to ''"}
BODY_ALT = {EWF: EWF_ALT, WDR: WDR_ALT, STR: STR_ALT}
BODY_NEU = {EWF: EWF_NEU, WDR: WDR_NEU, STR: STR_NEU}
for _b in list(BODY_ALT.values()) + list(BODY_NEU.values()):
    assert '$function$' not in _b and '$ewx$' not in _b


def fn_sql(sig, neu):
    return f"create or replace function {KOPF[sig]}\nas $function$" + (BODY_NEU if neu else BODY_ALT)[sig] + "$function$"


def zeilen(abgeschaltet=False):
    """Die zwei Katalogzeilen in der Form von einst_s1_einspielen.zeilen() (Spalten E.KAT_SPALTEN); abgeschaltet = Zustand nach der Rücknahme."""
    basis = {'gruppe': 'wiederholung', 'untergruppe': 'Wiederholungsstufen', 'einstellbar': 'nein-technisch' if abgeschaltet else 'ja', 'stufe': 1, 'block': None,
             'typ': 'zahl', 'json_typ': None, 'min': 0, 'max': 1, 'schritt': 1, 'aus_wert': None, 'hat_aus': False, 'wirkung_ab': 'sofort', 'bedingungen': [],
             'schreibbar': not abgeschaltet}
    return [
        dict(basis, schluessel='wdh_rueckfall', standard=0, risiko='mittel', info={
            'titel': 'Falsche Wiederholung: eine Wiederholung zurück',
            'einheit': '',
            'erklaerung': 'Wert 0 = Aus (heute): Wird eine Wiederholung falsch beantwortet, bleibt die Etappe auf derselben Wiederholung (A–E) und kommt am nächsten '
                          'Lerntag noch einmal. Wert 1 = An: Die Etappe fällt eine Wiederholung zurück (z. B. von C auf B) – so war es bis zum 5.12.2026. '
                          'In beiden Fällen geht die Etappe beim zweiten Fehler in Folge wieder auf.',
            'risiko_grund': 'ändert für alle Kinder, wie streng eine falsche Wiederholung gewertet wird (nur neue Antworten, nichts geht verloren)',
            'heutiger_wert': 0,
            'repo_standard': 0,
            'anmerkung': 'JSON-Zahl 0 oder 1 (nicht true/false, nicht 1.0): schule.wd_regel liest den Wert mit ::int.',
            'wirkung_hinweis': 'Gilt ab der nächsten Antwort, nicht rückwirkend: bereits gebuchte Wiederholungen bleiben, wie sie sind.',
            'bereich_geschaetzt': False}),
        dict(basis, schluessel='wdh_fragen_zaehlen', standard=1, risiko='niedrig', info={
            'titel': 'Fragen je Wiederholung mitzählen',
            'einheit': '',
            'erklaerung': 'Wert 1 = An (heute): Der Überblick zählt in den Kästchen A–E je Wiederholung mit, wie viele Fragen richtig, falsch oder mit Tipp beantwortet '
                          'wurden. Wert 0 = Aus: Es wird nicht mehr gezählt; schon gezählte Werte bleiben stehen, die Kästchen zeigen für neue Wiederholungen nur einen '
                          'Haken. Wird mitten in einer Wiederholung aus- und wieder eingeschaltet, zählt es ab dann weiter; die dazwischen gegebenen Antworten werden '
                          'nicht nachgezählt, die angezeigten Zahlen können dann unvollständig sein. Ändert nichts am Lernen.',
            'risiko_grund': 'nur ein Zähler für die Auswertung im Überblick – ändert nichts am Lernen',
            'heutiger_wert': 1,
            'repo_standard': 1,
            'anmerkung': 'JSON-Zahl 0 oder 1 (nicht true/false, nicht 1.0): schule.wd_regel liest den Wert mit ::int.',
            'wirkung_hinweis': 'Gilt ab der nächsten Antwort; schon gezählte Werte bleiben erhalten, Ausgelassenes wird nicht nachgezählt.',
            'bereich_geschaetzt': False}),
    ]


def arr(liste):
    return 'array[' + ', '.join(E.sq(x) for x in liste) + ']'


FKT3 = [EWF, WDR, STR]


def kopf(art, zusatz):
    return f"""-- EINST-WDH – zwei Server-Schalter in den Katalog der Einstellungsseite und Schutz vor nicht-kanonischen Zahlen ({art}).
-- Erzeugt von tools/tests/einst_wdh_einspielen.py – nicht von Hand ändern. Test: tools/tests/einst_wdh_test.py.
-- A) Katalog: zwei Zeilen in schule.regel_katalog: wdh_rueckfall (Falsche Wiederholung: eine Wiederholung zurück; 0 = bleibt, 1 = fällt eine zurück) und wdh_fragen_zaehlen
--   (Fragen je Wiederholung mitzählen; 1 = an, 0 = aus). Gruppe wiederholung, „Wiederholungsstufen“, einstellbar ja, schreibbar, stufe 1 (freigegeben_stufen bleibt [1]), typ zahl 0..1
--   Schritt 1 (die App bedient nur typ zahl), wirkt sofort (ab der nächsten Antwort), Risiko mittel bzw. niedrig. schule.regel (Werte, Hinweise) bleibt unverändert.
--   Zustände: Zeilen fehlen (Revision 0 beim Anlegen) | da und gleich Soll | abgeschaltet nach Rücknahme (einstellbar nein-technisch, schreibbar false; sonst gleich Soll) ->
--   wieder eingeschaltet, Revision + 1 (alte Formulare werden ungültig). Gemischt/abweichend: Abbruch.
-- B) Funktionen (ersetzt, gleiche Attribute/Rechte/Eigentümer; md5 prosrc alt -> neu):
--   schule.einst_wert_fehler(schule.regel_katalog, jsonb)  {ALT_MD5[EWF]} -> {NEU_MD5[EWF]}   (Ganzzahl-Typen nur kanonisch: sonst EINST_GANZZAHL, auch bei „aus“-Werten)
--   schule.wd_regel(text, integer)  {ALT_MD5[WDR]} -> {NEU_MD5[WDR]}   (ganzzahlige Zahl mit Skala, z. B. 12.0, wird als int gelesen; sonst wie bisher)
--   schule.sterne_regel(text)  {ALT_MD5[STR]} -> {NEU_MD5[STR]}   (wie wd_regel)
-- Unverändert: alle anderen Funktionen (Prüfsumme über Text, Attribute, Rechte), der Trigger regel_einst_revision, Rechte, alle anderen Katalogzeilen, schule.regel.
-- Vorbedingungen (sonst Abbruch „nichts geändert“): md5 der sechs gebundenen Funktionen {{einst_berechtigt, einst_regel_geaendert, einst_lesen, einst_setzen, api.schule_einstellungen_lesen/_setzen}};
--   die drei ersetzten Funktionen alle im alten oder alle im neuen Stand; Trigger regel_einst_revision an; keine Trigger auf schule.regel_katalog; Katalog 64 Zeilen (Zeilen fehlen) bzw. 66;
--   schreibbar 15 Stufe-1-Werte (+ die zwei neuen, wenn eingeschaltet); beide Schlüssel in schule.regel als kanonische JSON-ZAHL 0 oder 1; jede der beiden Regeln wird von mindestens
--   einer Funktion in schema schule über wd_regel gelesen.
-- Selbstprüfung (Erst- und Zweitlauf): Katalog 66, schreibbar 17; die zwei Zeilen = Soll (Prüfsumme der tatsächlichen Spalten); alle anderen Katalogzeilen und Revisionen unverändert; alle
--   anderen Funktionen unverändert; Attribute der drei ersetzten unverändert; schule.regel unverändert; einst_wert_fehler: 0, 1 und 1e0 gültig; true, Text, 2, -1, 0.5, null, 1.0, 0.0, 1.00,
--   -0.0 abgelehnt; einst_lesen liefert beide Schlüssel schreibbar mit Zahl, freigegeben_stufen [1]. {zusatz}
-- Eine do-Anweisung = eine Transaktion; lock_timeout 3 s; gleiche Sperre wie die Seite (schule.regel_einstellungen). Kein DROP, kein DELETE.
-- Hinweise: (1) Der Stufe-Text zu gesperrten Einträgen steht fest verdrahtet in schule.einst_lesen() (nicht geändert; ändert sich nur mit einem eigenen Paket). (2) Protokollzeilen mit
--   im_katalog = false (früher, vor dem Eintrag in den Katalog) erscheinen im Verlauf der Seite nicht. (3) ueb_s2_spruenge rechnet durch dieses Paket nicht anders: es liest die Schalter
--   weiter über schule.wd_regel und bekommt für alle heute vorhandenen Werte dasselbe wie vorher.
"""


def funktions_hash(bedingung, mit_text):
    """SQL-Ausdruck: Prüfsumme der Funktionen (pg_proc p) mit der Bedingung; mit Text oder nur Attribute (Rechte, Eigentümer, Konfiguration, Signatur)."""
    teile = ("p.oid::regprocedure::text || '|' || p.provolatile::text || p.prosecdef::text || p.proowner::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, '') "
             "|| p.prolang::text || p.prorettype::text || p.proargtypes::text")
    if mit_text:
        teile += " || '|' || md5(p.prosrc)"
    return f"(select md5(coalesce(string_agg({teile}, chr(10) order by p.oid::regprocedure::text collate \"C\"), '')) from pg_proc p where {bedingung})"


def paket(probe):
    z = zeilen()
    z_aus = zeilen(True)
    sollzeilen = E.katalog_werte(z)
    spalten = ', '.join(E.KAT_SPALTEN)
    bind = ',\n    '.join(f"({E.sq(f)}, {E.sq(m)})" for f, m in BIND.items())
    keys = arr(NEU)
    meta_alle = E.meta('k')
    art = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    zusatz = ('Probelauf: zusätzlich A>B>A je Schlüssel über schule.einst_setzen (Revision, Protokoll, Leser sieht den neuen Wert), Ablehnungen, Direktschreiben von 12.0/1.0 und Lesen '
              'durch wd_regel/sterne_regel, dann raise exception mit Kurzmeldung – nichts bleibt.' if probe else 'Meldung per raise notice.')
    ersetzt = ' or '.join(f"p.oid = to_regprocedure({E.sq(f)})" for f in FKT3)
    nicht_ersetzt = f"p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace) and not ({ersetzt})"
    nur_ersetzt = f"({ersetzt})"
    ersetzen = '\n'.join(f"      execute $ewx${fn_sql(f, True)}$ewx$;" for f in FKT3)
    fn_neu_md5 = ', '.join(f"({E.sq(f)}, {E.sq(ALT_MD5[f])}, {E.sq(NEU_MD5[f])})" for f in FKT3)
    if probe:
        probe_teil = f"""
  -- Probe: je Schlüssel A > B > A über die Funktion der Seite (alles in dieser Transaktion, wird zurückgerollt)
  v_nicht := '{{}}';
  for r in select k.schluessel s, k.revision rev, x.wert w from schule.regel_katalog k join schule.regel x on x.schluessel = k.schluessel where k.schluessel = any({keys}) order by 1 loop
    -- Ablehnungen (ändern nichts); nicht-kanonische Darstellungen werden VOR dem Schreiben abgelehnt
    for q in select * from (values (1, 'true', 'EINST_TYP'), (2, '"1"', 'EINST_TYP'), (3, '2', 'EINST_BEREICH'), (4, '-1', 'EINST_BEREICH'), (5, '0.5', 'EINST_GANZZAHL'),
                                   (6, 'null', 'EINST_NULL_NICHT_ERLAUBT'), (7, '1.0', 'EINST_GANZZAHL'), (8, '0.0', 'EINST_GANZZAHL'), (9, '1.00', 'EINST_GANZZAHL'),
                                   (10, '-0.0', 'EINST_GANZZAHL'), (11, '100e-2', 'EINST_GANZZAHL')) t(nr, w, c) loop
      v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-ew-' || r.s || '-' || q.nr, 'aenderungen',
               jsonb_build_array(jsonb_build_object('schluessel', r.s, 'wert', q.w::jsonb, 'revision', r.rev))));
      if v_y->'fehler'->0->>'code' is distinct from q.c then v_nicht := v_nicht || format('Ablehnung %s %s: %s', r.s, q.w, coalesce(v_y->'fehler'->0->>'code', 'angenommen')); end if;
    end loop;
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-ew-alt-' || r.s, 'aenderungen',
             jsonb_build_array(jsonb_build_object('schluessel', r.s, 'wert', 1 - (r.w #>> '{{}}')::int, 'revision', r.rev + 7))));
    if v_y->'fehler'->0->>'code' is distinct from 'EINST_STAND_VERALTET' then v_nicht := v_nicht || format('Revision %s', r.s); end if;
    -- A > B (Zielwert in Exponentenschreibweise 1e0 / 0e0: kanonisch gespeichert)
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-ew-ab-' || r.s, 'aenderungen',
             jsonb_build_array(jsonb_build_object('schluessel', r.s, 'wert', case when (r.w #>> '{{}}')::int = 0 then '1e0'::jsonb else '0e0'::jsonb end, 'revision', r.rev))));
    if not coalesce((v_y->>'ok')::boolean, false) or not coalesce((v_y->>'geaendert')::boolean, false) or (v_y->'aenderungen'->0->>'revision')::int <> r.rev + 1
       or schule.wd_regel(r.s, 9) <> 1 - (r.w #>> '{{}}')::int
       or (select x.wert::text from schule.regel x where x.schluessel = r.s) <> (1 - (r.w #>> '{{}}')::int)::text then v_nicht := v_nicht || format('A>B %s', r.s); end if;
    -- B > A
    v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-ew-ba-' || r.s, 'aenderungen',
             jsonb_build_array(jsonb_build_object('schluessel', r.s, 'wert', (r.w #>> '{{}}')::int, 'revision', r.rev + 1))));
    if not coalesce((v_y->>'ok')::boolean, false) or (v_y->'aenderungen'->0->>'revision')::int <> r.rev + 2 or schule.wd_regel(r.s, 9) <> (r.w #>> '{{}}')::int
       or (select x.wert::text from schule.regel x where x.schluessel = r.s) <> (r.w #>> '{{}}') then v_nicht := v_nicht || format('B>A %s', r.s); end if;
    if (select count(*) from schule.regel_protokoll p where p.schluessel = r.s and p.art = 'seite' and p.im_katalog and p.revision_nachher > r.rev) <> 2 then v_nicht := v_nicht || format('Protokoll %s', r.s); end if;
    v_ok := v_ok + 1;
  end loop;
  -- beide Schlüssel in einer Anfrage (alles oder nichts)
  v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-ew-beide', 'aenderungen', jsonb_build_array(
           jsonb_build_object('schluessel', 'wdh_rueckfall', 'wert', 1 - (select (x.wert #>> '{{}}')::int from schule.regel x where x.schluessel = 'wdh_rueckfall'),
                              'revision', (select k.revision from schule.regel_katalog k where k.schluessel = 'wdh_rueckfall')),
           jsonb_build_object('schluessel', 'wdh_fragen_zaehlen', 'wert', 5, 'revision', (select k.revision from schule.regel_katalog k where k.schluessel = 'wdh_fragen_zaehlen')))));
  if coalesce((v_y->>'ok')::boolean, true) or v_y->'fehler'->0->>'code' is distinct from 'EINST_BEREICH'
     or (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x where x.schluessel = any({keys})) is distinct from (select jsonb_object_agg(e.key, e.value) from jsonb_each(v_vor) e where e.key = any({keys})) then
    v_nicht := v_nicht || text 'alles oder nichts'; end if;
  -- bestehender Schlüssel (größerer Bereich): 12.0 wird abgelehnt, gespeichert wird nichts
  v_y := schule.einst_setzen(0, 'probe', jsonb_build_object('anfrage_id', 'probe-ew-sterne', 'aenderungen', jsonb_build_array(
           jsonb_build_object('schluessel', 'sterne_uebung_richtig', 'wert', 12.0, 'revision', (select k.revision from schule.regel_katalog k where k.schluessel = 'sterne_uebung_richtig')))));
  if v_y->'fehler'->0->>'code' is distinct from 'EINST_GANZZAHL' then v_nicht := v_nicht || text 'sterne 12.0'; end if;
  -- Leser: nicht-kanonische Werte, direkt in schule.regel geschrieben (Paket/Hand) – wd_regel und sterne_regel lesen sie als ganze Zahl; 1.5 und Text werfen wie bisher
  update schule.regel set wert = '12.0'::jsonb where schluessel = 'sterne_uebung_richtig';
  update schule.regel set wert = '1.0'::jsonb where schluessel = 'wdh_rueckfall';
  if schule.sterne_regel('sterne_uebung_richtig') <> 12 or schule.wd_regel('wdh_rueckfall', 9) <> 1 or schule.wd_regel('sterne_uebung_richtig', 9) <> 12 then v_nicht := v_nicht || text 'Leser 12.0'; end if;
  update schule.regel set wert = '1.5'::jsonb where schluessel = 'wdh_rueckfall';
  begin perform schule.wd_regel('wdh_rueckfall', 9); v_nicht := v_nicht || text 'Leser 1.5 wirft nicht'; exception when others then null; end;
  update schule.regel set wert = '"3"'::jsonb where schluessel = 'wdh_rueckfall';
  if schule.wd_regel('wdh_rueckfall', 9) <> 3 then v_nicht := v_nicht || text 'Leser Text'; end if;
  update schule.regel set wert = (v_vor->'wdh_rueckfall') where schluessel = 'wdh_rueckfall';
  update schule.regel set wert = (v_vor->'sterne_uebung_richtig') where schluessel = 'sterne_uebung_richtig';
  if (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x) is distinct from v_vor then v_nicht := v_nicht || text 'Werte nicht wie vorher'; end if;
  if exists (select 1 from schule.regel_schreibauftrag a where a.verbraucht_am is null) then v_nicht := v_nicht || text 'Schreibauftrag offen'; end if;
  v_kurz := v_kurz || format('; A>B>A %s/2, Protokoll %s Zeilen dieser Schlüssel', v_ok, (select count(*) from schule.regel_protokoll p where p.schluessel = any({keys})));
  raise exception '%', left(format('EINST-WDH PROBELAUF %s – %s – ALLES zurückgerollt',
    case when cardinality(v_nicht) = 0 then 'bestanden' else 'NICHT vollständig (' || array_to_string(v_nicht, ', ') || ')' end, v_kurz), 595);
"""
    else:
        probe_teil = "\n  raise notice 'EINST-WDH %', v_kurz;\n"
    return kopf(art, zusatz) + f"""do $ew$
declare
  fehler text[] := '{{}}'; n_da int; v_kurz text; r record; q record; v_y jsonb; v_x jsonb; v_vor jsonb; v_kv jsonb; v_meta0 text; v_nicht text[] := '{{}}'; v_ok int := 0;
  v_zust text; v_fz text; v_fn_alt int; v_fn_neu int; v_soll text := {E.soll_sql(z)}; v_soll_aus text := {E.soll_sql(z_aus)}; v_m text;
  v_fn_andere text; v_fn_attr text;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  -- Voraussetzungen
  if to_regclass('schule.regel') is null or to_regclass('schule.regel_katalog') is null or to_regclass('schule.regel_protokoll') is null or to_regclass('schule.regel_schreibauftrag') is null then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: EINST-S1 (Katalog, Protokoll, Schreibauftrag) ist nicht eingespielt'; end if;
  for r in select b.f, b.m, (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) ist from (values
    {bind}) b(f, m) loop
    if r.ist is distinct from r.m then fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet %s)', r.f, coalesce(r.ist, 'fehlt'), r.m); end if;
  end loop;
  -- die drei ersetzten Funktionen: alle alt oder alle neu
  select count(*) filter (where (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(f.f)) = f.alt),
         count(*) filter (where (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(f.f)) = f.neu) into v_fn_alt, v_fn_neu
    from (values {fn_neu_md5}) f(f, alt, neu);
  if v_fn_alt = 3 then v_fz := 'alt'; elsif v_fn_neu = 3 then v_fz := 'neu';
  else fehler := fehler || format('wd_regel/sterne_regel/einst_wert_fehler weder alle im geprüften alten noch alle im neuen Stand (alt %s, neu %s von 3)', v_fn_alt, v_fn_neu); end if;
  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and not t.tgisinternal
                  and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()') and t.tgenabled = 'O' and t.tgtype = 29 and t.tgqual is null and t.tgattr::text = '') then
    fehler := fehler || text 'Trigger regel_einst_revision fehlt, ist abgeschaltet oder anders gebaut'; end if;
  if exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then
    fehler := fehler || text 'schule.regel_katalog hat Trigger (nicht erwartet)'; end if;
  if cardinality(fehler) > 0 then raise exception 'EINST-WDH ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- gleiche Sperre wie die Seite, dann die betroffenen Zeilen in fester Reihenfolge (schule.regel, dann Katalog)
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel x where x.schluessel = any({keys}) order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel = any({keys}) order by c.schluessel for update;
  n_da := (select count(*) from schule.regel_katalog k where k.schluessel = any({keys}));
  if n_da = 0 then v_zust := 'neu';
  elsif n_da = 2 then
    v_m := (select {meta_alle} from schule.regel_katalog k where k.schluessel = any({keys}));
    v_zust := case when v_m = v_soll then 'aktiv' when v_m = v_soll_aus then 'aus' else 'abweichend' end;
    if v_zust = 'abweichend' then raise exception 'EINST-WDH ABBRUCH – nichts geändert: die zwei Katalogzeilen weichen vom Soll ab (Metadaten) – weder eingeschaltet noch abgeschaltet wie vom Paket'; end if;
  else raise exception 'EINST-WDH ABBRUCH – nichts geändert: nur eine der zwei Katalogzeilen ist da (Teilzustand) – bitte prüfen'; end if;
  if (select count(*) from schule.regel_katalog) <> 64 + n_da then
    fehler := fehler || format('Katalog hat %s Zeilen, erwartet %s', (select count(*) from schule.regel_katalog), 64 + n_da); end if;
  if (select array_agg(k.schluessel order by k.schluessel) from schule.regel_katalog k where k.schreibbar)
       is distinct from (select array_agg(x order by x) from unnest({arr(STUFE1)} || case when v_zust = 'aktiv' then {keys} else '{{}}'::text[] end) x) then
    fehler := fehler || text 'schreibbar ist nicht genau die erwartete Menge (15 Stufe-1-Werte, eingeschaltet + die zwei neuen)'; end if;
  -- beide Schlüssel in schule.regel: kanonische JSON-ZAHL 0 oder 1 (nicht true/false, nicht 1.0: schule.wd_regel castet den Text mit ::int)
  for r in select s, x.wert, x.schluessel is null fehlt from unnest({keys}) s left join schule.regel x on x.schluessel = s loop
    if r.fehlt then fehler := fehler || format('%s fehlt in schule.regel', r.s);
    elsif jsonb_typeof(r.wert) <> 'number' or (r.wert #>> '{{}}') not in ('0', '1') then fehler := fehler || format('%s: Wert %s ist keine JSON-Zahl 0 oder 1 in kanonischer Schreibweise', r.s, r.wert::text); end if;
  end loop;
  -- lesende Stellen: mindestens eine Funktion in schema schule liest den Schlüssel über wd_regel
  for r in select s from unnest({keys}) s loop
    if not exists (select 1 from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.prosrc like '%wd\\_regel(''' || r.s || '''%' escape '\\') then
      fehler := fehler || format('keine Funktion in schule liest %s über wd_regel', r.s); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'EINST-WDH ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Stand vorher (für „alles andere unverändert“)
  v_vor := (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x);
  v_kv := (select jsonb_object_agg(k.schluessel, k.revision) from schule.regel_katalog k where k.schluessel <> all({keys}));
  v_meta0 := (select {meta_alle} from schule.regel_katalog k where k.schluessel <> all({keys}));
  v_fn_andere := {funktions_hash(nicht_ersetzt, True)};
  v_fn_attr := {funktions_hash(nur_ersetzt, False)};
  v_kurz := '';
  -- ändern: Funktionen
  if v_fz = 'alt' then
{ersetzen}
    v_kurz := 'Funktionen ersetzt (3)';
  else
    v_kurz := 'Funktionen schon neu';
  end if;
  -- ändern: Katalog
  if v_zust = 'neu' then
    insert into schule.regel_katalog ({spalten})
    values
{sollzeilen};
    v_kurz := v_kurz || '; Katalogzeilen angelegt (Revision 0)';
  elsif v_zust = 'aus' then
    update schule.regel_katalog k set einstellbar = 'ja', schreibbar = true, revision = k.revision + 1 where k.schluessel = any({keys});   -- Revision +1: alte Formulare sind ungültig
    v_kurz := v_kurz || '; Katalogzeilen wieder eingeschaltet (Revision +1)';
  else
    v_kurz := v_kurz || '; Katalogzeilen schon da';
  end if;
  if v_fz = 'neu' and v_zust = 'aktiv' then v_kurz := 'schon eingespielt, nichts geändert'; end if;
  -- Selbstprüfung (Erst- und Zweitlauf)
  if (select count(*) from schule.regel_katalog) <> 66 then raise exception 'EINST-WDH ABBRUCH – nichts geändert: Katalog hat nicht 66 Zeilen'; end if;
  if (select {meta_alle} from schule.regel_katalog k where k.schluessel = any({keys})) is distinct from v_soll then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: die zwei Katalogzeilen weichen vom Soll ab (Metadaten)'; end if;
  if (select {meta_alle} from schule.regel_katalog k where k.schluessel <> all({keys})) is distinct from v_meta0
     or (select jsonb_object_agg(k.schluessel, k.revision) from schule.regel_katalog k where k.schluessel <> all({keys})) is distinct from v_kv then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: andere Katalogzeilen haben sich verändert'; end if;
  if (select array_agg(k.schluessel order by k.schluessel) from schule.regel_katalog k where k.schreibbar)
       is distinct from (select array_agg(x order by x) from unnest({arr(STUFE1)} || {keys}) x) then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: schreibbar ist nicht genau 15 + 2'; end if;
  if (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x) is distinct from v_vor then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: schule.regel hat sich verändert'; end if;
  if {funktions_hash(nicht_ersetzt, True)} is distinct from v_fn_andere then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: andere Funktionen haben sich verändert'; end if;
  if {funktions_hash(nur_ersetzt, False)} is distinct from v_fn_attr then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: Attribute, Rechte oder Eigentümer der ersetzten Funktionen haben sich verändert'; end if;
  for r in select f.f, f.neu from (values {fn_neu_md5}) f(f, alt, neu) loop
    if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(r.f)) is distinct from r.neu then
      raise exception 'EINST-WDH ABBRUCH – nichts geändert: % ist nicht im neuen Stand', r.f; end if;
  end loop;
  -- Typ und Bereich nach dem Katalog: 0 und 1 gültig, alles andere abgelehnt (heutiger Wert muss gültig sein); nicht-kanonische Schreibweisen abgelehnt
  for r in select k.schluessel, k from schule.regel_katalog k where k.schluessel = any({keys}) loop
    if schule.einst_wert_fehler(r.k, '0'::jsonb) is not null or schule.einst_wert_fehler(r.k, '1'::jsonb) is not null or schule.einst_wert_fehler(r.k, '1e0'::jsonb) is not null
       or schule.einst_wert_fehler(r.k, (select x.wert from schule.regel x where x.schluessel = r.schluessel)) is not null
       or schule.einst_wert_fehler(r.k, 'true'::jsonb) is distinct from 'EINST_TYP' or schule.einst_wert_fehler(r.k, '"1"'::jsonb) is distinct from 'EINST_TYP'
       or schule.einst_wert_fehler(r.k, '2'::jsonb) is distinct from 'EINST_BEREICH' or schule.einst_wert_fehler(r.k, '-1'::jsonb) is distinct from 'EINST_BEREICH'
       or schule.einst_wert_fehler(r.k, '0.5'::jsonb) is distinct from 'EINST_GANZZAHL' or schule.einst_wert_fehler(r.k, 'null'::jsonb) is distinct from 'EINST_NULL_NICHT_ERLAUBT'
       or schule.einst_wert_fehler(r.k, '1.0'::jsonb) is distinct from 'EINST_GANZZAHL' or schule.einst_wert_fehler(r.k, '0.0'::jsonb) is distinct from 'EINST_GANZZAHL'
       or schule.einst_wert_fehler(r.k, '1.00'::jsonb) is distinct from 'EINST_GANZZAHL' or schule.einst_wert_fehler(r.k, '-0.0'::jsonb) is distinct from 'EINST_GANZZAHL' then
      raise exception 'EINST-WDH ABBRUCH – nichts geändert: Typ-/Bereichsprüfung für % passt nicht', r.schluessel; end if;
  end loop;
  -- die Seite sieht beide Einträge schreibbar, mit Zahl als Wert; Stufenfreigabe unverändert
  v_x := schule.einst_lesen();
  if v_x->'freigegeben_stufen' <> '[1]'::jsonb
     or (select count(*) from jsonb_array_elements(v_x->'regeln') e where e->>'schluessel' = any({keys}) and (e->>'schreibbar')::boolean and e->>'typ' = 'zahl'
                and jsonb_typeof(e->'wert') = 'number' and (e->>'wert_vorhanden')::boolean and e->>'gruppe' = 'wiederholung' and e->>'untergruppe' = 'Wiederholungsstufen'
                and e->>'titel' is not null and e->>'erklaerung' is not null and (e->>'min')::int = 0 and (e->>'max')::int = 1 and (e->>'schritt')::int = 1) <> 2
     or jsonb_array_length(v_x->'regeln') <> (select count(*) from schule.regel_katalog k where k.einstellbar in ('ja', 'nein-gesperrt')) then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: die Seiten-Lesefunktion liefert die zwei Einträge nicht wie erwartet'; end if;
  if (select count(*) from pg_class c where c.oid = to_regclass('schule.regel_katalog') and (not c.relrowsecurity
        or exists (select 1 from aclexplode(c.relacl) a where a.grantee = 0 or a.grantee in (select o.oid from pg_roles o where o.rolname in ('anon', 'authenticated', 'council_mcp'))))) > 0 then
    raise exception 'EINST-WDH ABBRUCH – nichts geändert: Rechte oder RLS von schule.regel_katalog nicht wie erwartet'; end if;
  v_kurz := format('%s; Katalog %s (schreibbar %s); heutige Werte wdh_rueckfall=%s, wdh_fragen_zaehlen=%s', v_kurz, (select count(*) from schule.regel_katalog),
                   (select count(*) from schule.regel_katalog k where k.schreibbar), (select x.wert::text from schule.regel x where x.schluessel = 'wdh_rueckfall'),
                   (select x.wert::text from schule.regel x where x.schluessel = 'wdh_fragen_zaehlen'));{probe_teil}end $ew$;
"""


def ruecknahme():
    z = zeilen()
    z_aus = zeilen(True)
    keys = arr(NEU)
    meta_alle = E.meta('k')
    ersetzt = ' or '.join(f"p.oid = to_regprocedure({E.sq(f)})" for f in FKT3)
    nicht_ersetzt = f"p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace) and not ({ersetzt})"
    nur_ersetzt = f"({ersetzt})"
    zurueck = '\n'.join(f"      execute $ewx${fn_sql(f, False)}$ewx$;" for f in FKT3)
    fn_neu_md5 = ', '.join(f"({E.sq(f)}, {E.sq(ALT_MD5[f])}, {E.sq(NEU_MD5[f])})" for f in FKT3)
    return f"""-- EINST-WDH RÜCKNAHME – schaltet die zwei Katalogzeilen wdh_rueckfall und wdh_fragen_zaehlen ab und stellt die drei Funktionen im alten Text wieder her.
-- Erzeugt von tools/tests/einst_wdh_einspielen.py. Die Katalogzeilen werden NICHT gelöscht, sondern abgeschaltet (einstellbar nein-technisch, schreibbar false): die Revision bleibt stehen und
-- zählt weiter (Trigger auf schule.regel), auch wenn der Wert nach der Rücknahme direkt in schule.regel geändert wird; beim erneuten Einspielen steigt sie um 1 – eine vor der Rücknahme
-- gelesene Revision wird nie wieder gültig. Die Seite zeigt die zwei Einträge nicht mehr (in den Fußzeilen-Zahlen „innere Regeln“ zählen sie dann mit), ein Schreibversuch ergibt EINST_GESPERRT.
-- schule.regel (Werte) und Protokoll bleiben unverändert: auf der Seite geänderte Werte bleiben stehen (die Leser lesen sie weiter), sie werden NICHT auf 0 bzw. 1 zurückgesetzt.
-- Funktionen (md5 prosrc neu -> alt): schule.einst_wert_fehler(schule.regel_katalog, jsonb)  {NEU_MD5[EWF]} -> {ALT_MD5[EWF]}; schule.wd_regel(text, integer)  {NEU_MD5[WDR]} -> {ALT_MD5[WDR]};
--   schule.sterne_regel(text)  {NEU_MD5[STR]} -> {ALT_MD5[STR]}. Danach gilt wieder die Lücke: die Seiten-Schnittstelle nähme 12.0 an und wd_regel würde daran scheitern.
-- Abbruch „nichts geändert“: nur eine Zeile da; Zeilen weder wie vom Paket eingeschaltet noch abgeschaltet; die drei Funktionen weder alle im neuen noch alle im alten Stand; danach nicht
--   die erwartete Zeilenzahl / 15 schreibbar / Werte, alle anderen Funktionen und Katalogzeilen unverändert. Zweitlauf: nichts mehr zu tun. Eine do-Anweisung; lock_timeout 3 s. Kein DELETE.
do $ewz$
declare n_da int; v_m text; v_zust text; v_fz text; v_fn_alt int; v_fn_neu int; v_vor jsonb; v_meta0 text; v_kv jsonb; v_fn_andere text; v_fn_attr text; r record; v_kurz text;
  v_soll text := {E.soll_sql(z)}; v_soll_aus text := {E.soll_sql(z_aus)};
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel_katalog') is null or to_regclass('schule.regel') is null then raise exception 'EINST-WDH RÜCKNAHME ABBRUCH – nichts geändert: EINST-S1 ist nicht eingespielt'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel x where x.schluessel = any({keys}) order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel = any({keys}) order by c.schluessel for update;
  select count(*) filter (where (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(f.f)) = f.alt),
         count(*) filter (where (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(f.f)) = f.neu) into v_fn_alt, v_fn_neu
    from (values {fn_neu_md5}) f(f, alt, neu);
  if v_fn_neu = 3 then v_fz := 'neu'; elsif v_fn_alt = 3 then v_fz := 'alt';
  else raise exception 'EINST-WDH RÜCKNAHME ABBRUCH – nichts geändert: wd_regel/sterne_regel/einst_wert_fehler weder alle im neuen noch alle im alten Stand (alt %, neu % von 3)', v_fn_alt, v_fn_neu; end if;
  n_da := (select count(*) from schule.regel_katalog k where k.schluessel = any({keys}));
  if n_da = 0 then v_zust := 'neu';
  elsif n_da = 2 then
    v_m := (select {meta_alle} from schule.regel_katalog k where k.schluessel = any({keys}));
    v_zust := case when v_m = v_soll then 'aktiv' when v_m = v_soll_aus then 'aus' else 'abweichend' end;
    if v_zust = 'abweichend' then raise exception 'EINST-WDH RÜCKNAHME ABBRUCH – nichts geändert: die zwei Katalogzeilen weichen vom Paket ab (inzwischen geändert) – nicht abgeschaltet'; end if;
  else raise exception 'EINST-WDH RÜCKNAHME ABBRUCH – nichts geändert: nur eine der zwei Katalogzeilen ist da (Teilzustand) – bitte prüfen'; end if;
  if v_zust <> 'aktiv' and v_fz = 'alt' then raise notice 'EINST-WDH RÜCKNAHME: nichts zu tun (Katalogzeilen %, Funktionen im alten Stand)', case v_zust when 'neu' then 'nicht angelegt' else 'schon abgeschaltet' end; return; end if;
  v_vor := (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x);
  v_kv := (select jsonb_object_agg(k.schluessel, k.revision) from schule.regel_katalog k where k.schluessel <> all({keys}));
  v_meta0 := (select {meta_alle} from schule.regel_katalog k where k.schluessel <> all({keys}));
  v_fn_andere := {funktions_hash(nicht_ersetzt, True)};
  v_fn_attr := {funktions_hash(nur_ersetzt, False)};
  v_kurz := (select string_agg(k.schluessel || ' Revision ' || k.revision, ', ' order by k.schluessel) from schule.regel_katalog k where k.schluessel = any({keys}));
  if v_zust = 'aktiv' then
    update schule.regel_katalog k set einstellbar = 'nein-technisch', schreibbar = false where k.schluessel = any({keys});
  end if;
  if v_fz = 'neu' then
{zurueck}
  end if;
  -- Selbstprüfung
  if (select count(*) from schule.regel_katalog) <> (case when n_da = 0 then 64 else 66 end) then raise exception 'EINST-WDH RÜCKNAHME ABBRUCH – nichts geändert: Katalog hat nicht die erwartete Zeilenzahl'; end if;
  if n_da = 2 and ((select {meta_alle} from schule.regel_katalog k where k.schluessel = any({keys})) is distinct from v_soll_aus
     or (select string_agg(k.schluessel || ' Revision ' || k.revision, ', ' order by k.schluessel) from schule.regel_katalog k where k.schluessel = any({keys})) is distinct from v_kurz) then
    raise exception 'EINST-WDH RÜCKNAHME ABBRUCH – nichts geändert: die zwei Katalogzeilen sind nicht abgeschaltet (oder die Revision hat sich geändert)'; end if;
  if (select {meta_alle} from schule.regel_katalog k where k.schluessel <> all({keys})) is distinct from v_meta0
     or (select jsonb_object_agg(k.schluessel, k.revision) from schule.regel_katalog k where k.schluessel <> all({keys})) is distinct from v_kv then
    raise exception 'EINST-WDH RÜCKNAHME ABBRUCH – nichts geändert: andere Katalogzeilen haben sich verändert'; end if;
  if (select array_agg(k.schluessel order by k.schluessel) from schule.regel_katalog k where k.schreibbar) is distinct from (select array_agg(x order by x) from unnest({arr(STUFE1)}) x)
     or (select jsonb_object_agg(x.schluessel, x.wert) from schule.regel x) is distinct from v_vor then
    raise exception 'EINST-WDH RÜCKNAHME ABBRUCH – nichts geändert: schreibbar nicht genau die 15 Stufe-1-Werte oder schule.regel verändert'; end if;
  if {funktions_hash(nicht_ersetzt, True)} is distinct from v_fn_andere or {funktions_hash(nur_ersetzt, False)} is distinct from v_fn_attr then
    raise exception 'EINST-WDH RÜCKNAHME ABBRUCH – nichts geändert: andere Funktionen oder die Attribute der ersetzten haben sich verändert'; end if;
  for r in select f.f, f.alt from (values {fn_neu_md5}) f(f, alt, neu) loop
    if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(r.f)) is distinct from r.alt then
      raise exception 'EINST-WDH RÜCKNAHME ABBRUCH – nichts geändert: % ist nicht im alten Stand', r.f; end if;
  end loop;
  raise notice 'EINST-WDH RÜCKNAHME: Katalogzeilen abgeschaltet (%); Funktionen im alten Text; Katalog %, schreibbar %; Werte in schule.regel unverändert: wdh_rueckfall=%, wdh_fragen_zaehlen=%', v_kurz,
    (select count(*) from schule.regel_katalog), (select count(*) from schule.regel_katalog k where k.schreibbar),
    (select x.wert::text from schule.regel x where x.schluessel = 'wdh_rueckfall'), (select x.wert::text from schule.regel x where x.schluessel = 'wdh_fragen_zaehlen');
end $ewz$;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'einst_wdh_einspielen.sql': e, AUS / 'einst_wdh_probe.sql': paket(True), AUS / 'einst_wdh_ruecknahme.sql': ruecknahme()}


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
