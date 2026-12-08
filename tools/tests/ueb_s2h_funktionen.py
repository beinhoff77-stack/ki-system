"""UEB-S2H – die Funktionstexte: ALT (live gelesen, Fixtures unter tools/tests/ueb_s2h_live/) und NEU (ALT + gezielte Ersetzungen an den Lese-/Cast-Stellen), dazu die Hilfsfunktionen.

Nur Text, keine Paketlogik (die steht in ueb_s2h_einspielen.py). Jede Ersetzung wird auf genau EINE Fundstelle geprüft; stimmt der Ausgangstext nicht (md5 gegen die Fixture-Liste), bricht der Import ab.
"""
import hashlib
import json
import re
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
LIVE = WURZEL / 'tools/tests/ueb_s2h_live'
ZAEHLER_MAX = 1000000   # Obergrenze je Zählerfeld (wie UEB-S3): weit über jeder echten Karte; Summen von drei Feldern bleiben in int


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


MANIFEST = json.loads((LIVE / 'manifest.json').read_text(encoding='utf-8'))


def lade(name):
    """(Kopf bis vor 'AS $function$', Körper) der Fixture schule.<name>; md5(Körper) muss dem Live-Stand entsprechen."""
    t = (LIVE / f'schule.{name}.sql').read_text(encoding='utf-8')
    m = re.match(r'(.*?)AS \$function\$(.*)\$function\$;\n$', t, re.S)
    assert m, name
    kopf, koerper = m.group(1), m.group(2)
    assert md5(koerper) == MANIFEST[f'schule.{name}'], f'{name}: Fixture nicht auf dem Live-Stand'
    return kopf, koerper


def ersetze(text, alt, neu, n=1):
    assert text.count(alt) == n, f'Fundstellen {text.count(alt)} statt {n}: {alt[:80]}'
    return text.replace(alt, neu)


# ---- Hilfsfunktionen (neu) -------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Alle drei: reine Funktionen von ihrem Argument, search_path leer, nie ein Fehler (kein Cast ohne vorherige Prüfung im selben CASE; Zeit mit Ausnahmebehandlung).
HILFEN = {
    'schule.ueb_ganz(text)': dict(
        kopf="create or replace function schule.ueb_ganz(p text)\n returns integer language sql immutable set search_path to ''\n",
        text="""
  -- UEB-S2H: ganze Zahl aus einem gespeicherten Text, nur wenn es 1 bis 7 Ziffern sind (0 bis 9 999 999); sonst NULL. Kein Fehler, nie ein Überlauf.
  select case when p ~ '^[0-9]{1,7}$' then p::int end;
""",
        komm='UEB-S2H: ganze Zahl (1 bis 7 Ziffern) aus Text, sonst NULL (wirft nie)'),
    'schule.ueb_zaehler_zahl(jsonb)': dict(
        kopf="create or replace function schule.ueb_zaehler_zahl(j jsonb)\n returns integer language sql immutable set search_path to ''\n",
        text=f"""
  -- UEB-S2H: Zählerwert aus karte_stand.wdh_fragen (je Buchstabe richtig/falsch/tipp). Feld fehlt (SQL-NULL) oder JSON null: 0 (wie bisher). JSON-Zahl, ganzzahlig (nur Ziffern, 1 bis 7), 0 bis {ZAEHLER_MAX}: diese Zahl.
  -- Alles andere (zu groß, negativ, Bruch, Text, Boolean, Liste, Objekt): NULL = nicht verlässlich gezählt. Kein Fehler, kein Überlauf; Summen von drei Feldern bleiben weit unter int.
  select case when j is null then 0
              else case jsonb_typeof(j)
                     when 'null' then 0
                     when 'number' then case when (j #>> '{{}}') ~ '^[0-9]{{1,7}}$' then case when (j #>> '{{}}')::int <= {ZAEHLER_MAX} then (j #>> '{{}}')::int end end
                   end
         end;
""",
        komm=f'UEB-S2H: Zählerwert (JSON-Zahl 0 bis {ZAEHLER_MAX}, fehlend/null = 0) oder NULL, wenn nicht verlässlich (wirft nie)'),
    'schule.ueb_zeit(text)': dict(
        kopf="create or replace function schule.ueb_zeit(p text)\n returns timestamp with time zone language plpgsql stable set search_path to ''\n",
        text="""
-- UEB-S2H: Zeitpunkt aus einem gespeicherten Text (ISO-Form JJJJ-MM-TT...), sonst NULL; wirft nie (auch nicht bei 2026-13-45 oder zu großem Jahr).
begin
  if p is null or p !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' then return null; end if;
  return p::timestamptz;
exception when others then
  return null;
end;
""",
        komm='UEB-S2H: Zeitpunkt aus ISO-Text, sonst NULL (wirft nie)'),
}

# ---- ersetzte Funktionen ------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Aufteilung (Entscheidung des Projektleiters): UEB-S2H = nur Funktionen im reinen Eltern-/Lehrer-Pfad (nie im Kind-Pfad, nie in einem schreibenden Weg);
# UEB-S2K = die übrigen sechs (Kind-Ansicht, zentraler Regelleser) – vorbereitet, NICHT zur Einspielung freigegeben.
ERSETZT_H = ['ueb_s2_etappen', 'ueb_s2_schleifen', 'ueb_s1_r3', 'ueb_s1_wdh_tage']
ERSETZT_K = ['reise_karte', 'rk_d_basis', 'nachbessern', 'etappen_alle', 'stufe_etappen', 'wd_regel']
ERSETZT = ERSETZT_H + ERSETZT_K
HILFEN_H = ['schule.ueb_ganz(text)', 'schule.ueb_zaehler_zahl(jsonb)', 'schule.ueb_zeit(text)']
HILFEN_K = ['schule.ueb_ganz(text)']   # rk_d_basis nutzt nur ueb_ganz (selber Text wie in S2H: beide Pakete dürfen die Hilfsfunktion anlegen, in beliebiger Reihenfolge)
SIGNATUR = {'ueb_s2_etappen': 'bigint', 'ueb_s2_schleifen': 'bigint', 'ueb_s1_r3': 'bigint', 'ueb_s1_wdh_tage': 'bigint', 'reise_karte': 'bigint', 'rk_d_basis': 'bigint',
            'nachbessern': 'bigint', 'etappen_alle': 'bigint', 'stufe_etappen': 'bigint, bigint', 'wd_regel': 'text, integer'}

_ARRAY_ALT = "jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb))"
_ARRAY_NEU = "jsonb_array_elements(case when jsonb_typeof(e.inhalt->'etappen') = 'array' then e.inhalt->'etappen' else '[]'::jsonb end)"
_FELD = "r.wdh_fragen->chr(65 + i)"
_VOR = f"jsonb_typeof(r.wdh_fragen) = 'object' and r.wdh_fragen ? chr(65 + i) and jsonb_typeof({_FELD}) = 'object'"


def _etappen(t):
    # (1) eigene Landung: landung.am nur als gültiger Zeitpunkt
    t = ersetze(t, "and (ks.landung->>'am')::timestamptz = ks.sitzt_am) eigene,", "and coalesce(schule.ueb_zeit(ks.landung->>'am') = ks.sitzt_am, false)) eigene,")
    # (2) Erlass-Zahl: nur 1 bis 7 Ziffern (sonst 0), kein Überlauf in den Rechnungen mit erl_n
    t = ersetze(t, "case when jsonb_typeof(ks.wdh_erlass) = 'object' and (ks.wdh_erlass->>'erlassen') ~ '^[0-9]+$' then (ks.wdh_erlass->>'erlassen')::int else 0 end erl_n,",
                "case when jsonb_typeof(ks.wdh_erlass) = 'object' then coalesce(schule.ueb_ganz(ks.wdh_erlass->>'erlassen'), 0) else 0 end erl_n,")
    # (3) Sterne-Bezug: Epoche höchstens 10 Ziffern (kein bigint-Überlauf, to_timestamp im Bereich)
    t = ersetze(t, "to_timestamp(substring(s.bezug from ':([0-9]+)$')::bigint) t", "to_timestamp(substring(s.bezug from ':([0-9]{1,10})$')::bigint) t")
    t = ersetze(t, "and s.bezug ~ ':[0-9]+$'", "and s.bezug ~ ':[0-9]{1,10}$'")
    # (4) Rückwirkungs-Sicherung: alte Stufe nur 1 bis 7 Ziffern
    t = ersetze(t, "select k.einheit_id, k.lernziel, (s.vorher->>'wdh_stufe')::int alt", "select k.einheit_id, k.lernziel, schule.ueb_ganz(s.vorher->>'wdh_stufe') alt")
    t = ersetze(t, "and (s.vorher->>'wdh_stufe') ~ '^[0-9]+$')", "and schule.ueb_ganz(s.vorher->>'wdh_stufe') is not null)")
    # (5) gezaehlt: Zeitpunkte nur als gültige Zeit
    t = ersetze(t, "where case when x.value ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' then x.value::timestamptz <= g.l_zeit else false end)::int n_at,",
                "where coalesce(schule.ueb_zeit(x.value) <= g.l_zeit, false))::int n_at,")
    # (6) Etappen-Liste der Einheit nur, wenn sie eine Liste ist
    t = ersetze(t, _ARRAY_ALT, _ARRAY_NEU)
    # (7) wdh_erlass.am nur als gültige Zeit
    t = ersetze(t, "case when jsonb_typeof(r0.wdh_erlass) = 'object' and (r0.wdh_erlass->>'am') ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' then (r0.wdh_erlass->>'am')::timestamptz end e_am",
                "case when jsonb_typeof(r0.wdh_erlass) = 'object' then schule.ueb_zeit(r0.wdh_erlass->>'am') end e_am")
    # (8) Zähler je Wiederholung: richtig/falsch/tipp über schule.ueb_zaehler_zahl; ein unzuverlässiger Wert macht die ganze Wiederholung zu „nicht gezählt“ (null)
    alt8 = f"""                       'fragen', case when {_VOR} then coalesce(({_FELD}->>'richtig')::int, 0) + coalesce(({_FELD}->>'falsch')::int, 0) + coalesce(({_FELD}->>'tipp')::int, 0) end,
                       'fragen_falsch', case when {_VOR} then coalesce(({_FELD}->>'falsch')::int, 0) end,
                       'fragen_tipp', case when {_VOR} then coalesce(({_FELD}->>'tipp')::int, 0) end,
"""
    neu8 = """                       'fragen', case when w.z[1] is not null and w.z[2] is not null and w.z[3] is not null then w.z[1] + w.z[2] + w.z[3] end,
                       'fragen_falsch', case when w.z[1] is not null and w.z[2] is not null and w.z[3] is not null then w.z[2] end,
                       'fragen_tipp', case when w.z[1] is not null and w.z[2] is not null and w.z[3] is not null then w.z[3] end,
"""
    t = ersetze(t, alt8, neu8)
    alt9 = "else 'spaeter' end st) s),"
    neu9 = (f"else 'spaeter' end st) s\n"
            f"                       cross join lateral (select case when {_VOR} then array[schule.ueb_zaehler_zahl({_FELD}->'richtig'), schule.ueb_zaehler_zahl({_FELD}->'falsch'), schule.ueb_zaehler_zahl({_FELD}->'tipp')] end z) w),")
    t = ersetze(t, alt9, neu9)
    return t


def _schleifen(t):
    return ersetze(t, "max(coalesce((x.value->>'richtig')::int, 0) + coalesce((x.value->>'falsch')::int, 0) + coalesce((x.value->>'tipp')::int, 0))",
                   "max(coalesce(schule.ueb_zaehler_zahl(x.value->'richtig') + schule.ueb_zaehler_zahl(x.value->'falsch') + schule.ueb_zaehler_zahl(x.value->'tipp'), 0))")


def _r3(t):
    return ersetze(t, "greatest((z.nachher->>'wdh_stufe')::int - (z.vorher->>'wdh_stufe')::int, 0)", "greatest(schule.ueb_ganz(z.nachher->>'wdh_stufe') - schule.ueb_ganz(z.vorher->>'wdh_stufe'), 0)")


def _wdh_tage(t):
    t = ersetze(t, "not coalesce((ks.landung->>'wieder_gelandet')::boolean, false)", "not coalesce(ks.landung->>'wieder_gelandet' = 'true', false)")
    t = ersetze(t, "and (ks.landung->>'am')::timestamptz is not distinct from ks.sitzt_am", "and schule.ueb_zeit(ks.landung->>'am') is not distinct from ks.sitzt_am")
    # Regelwerte sind bis 999 999 999 erlaubt (wd_regel): 7 * runde_max darf nicht als int überlaufen
    return ersetze(t, "'schaffbar_7', 7 * v_max", "'schaffbar_7', 7::bigint * v_max")


def _reise_karte(t):
    return ersetze(t, "jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'))", "jsonb_array_elements(case when jsonb_typeof(e.inhalt->'etappen') = 'array' then e.inhalt->'etappen' else '[]'::jsonb end)")


def _rk_d(t):
    return ersetze(t, "(t.klasse_fest->>v_sa)::int", "schule.ueb_ganz(t.klasse_fest->>v_sa)", 2)


def _array(t):
    return ersetze(t, _ARRAY_ALT, _ARRAY_NEU)


def _wd_regel(t):
    return ersetze(t, """case when jsonb_typeof(r.wert) = 'number' and (r.wert #>> '{}')::numeric = trunc((r.wert #>> '{}')::numeric)
                          then (r.wert #>> '{}')::numeric::int else (r.wert #>> '{}')::int end""",
                   """case jsonb_typeof(r.wert)
                          when 'number' then case when (r.wert #>> '{}')::numeric = trunc((r.wert #>> '{}')::numeric) and abs((r.wert #>> '{}')::numeric) <= 999999999 then (r.wert #>> '{}')::numeric::int end
                          when 'string' then case when (r.wert #>> '{}') ~ '^-?[0-9]{1,9}$' then (r.wert #>> '{}')::int end
                        end""")


_UMBAU = {'ueb_s2_etappen': _etappen, 'ueb_s2_schleifen': _schleifen, 'ueb_s1_r3': _r3, 'ueb_s1_wdh_tage': _wdh_tage, 'reise_karte': _reise_karte, 'rk_d_basis': _rk_d,
          'nachbessern': _array, 'etappen_alle': _array, 'stufe_etappen': _array, 'wd_regel': _wd_regel}

KOPF, ALT, NEU = {}, {}, {}
for _n in ERSETZT:
    KOPF[_n], ALT[_n] = lade(_n)
    NEU[_n] = _UMBAU[_n](ALT[_n])
    assert NEU[_n] != ALT[_n]
ALT_MD5 = {n: md5(ALT[n]) for n in ERSETZT}
NEU_MD5 = {n: md5(NEU[n]) for n in ERSETZT}
HILFE_MD5 = {k: md5(v['text']) for k, v in HILFEN.items()}
for _t in list(ALT.values()) + list(NEU.values()) + [h['text'] for h in HILFEN.values()]:
    assert '$ux$' not in _t and '$ub2h$' not in _t and '$ub2hr$' not in _t and '$function$' not in _t
