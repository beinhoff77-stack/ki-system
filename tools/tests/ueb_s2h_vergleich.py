"""UEB-S2H: Vergleichsabfrage für die ECHTE Datenbank – reines SELECT: für jede geänderte Lese-/Cast-Stelle werden ALTER und NEUER Ausdruck über ALLE gespeicherten Werte ausgewertet.
Erwartet: abweichungen = 0 in jeder Zeile. Der alte Ausdruck steht wörtlich da (wirft er auf einem Wert, bricht die Abfrage ab – das wäre ein Befund); der neue ist die Hilfsfunktion als Ausdruck
(ueb_ganz / ueb_zaehler_zahl; ueb_zeit nur als Gleichwertigkeit: Wert beginnt mit JJJJ-MM-TT, und der alte Cast lief durch)."""
from ueb_s2h_funktionen import ZAEHLER_MAX

# Schlüssel, mit denen schule.wd_regel('...') in schule/api-Funktionen aufgerufen wird (Textsuche in pg_proc.prosrc, live gelesen am 8.12.2026); andere Regelwerte (z. B. Anteile wie 0.8) liest wd_regel nie
WD_REGEL_SCHLUESSEL = ['anwenden_pflicht', 'cockpit_fehler', 'cockpit_lerntage', 'cockpit_nachpruefung_anzahl', 'cockpit_nachpruefung_je_lerntag', 'cockpit_nachpruefung_lerntage', 'cockpit_nachpruefung_richtig',
                       'form_jede', 'landung_wenig_fehler_max', 'misch_ab_gelandet', 'misch_ab_stau', 'misch_jede', 'misch_jede_bis_kl6', 'misch_jede_stau', 'misch_stau_ab', 'sterne_etappe_abgelegt',
                       'sterne_expedition_fehlerfrei', 'sterne_expedition_geschafft', 'sterne_flug_abgelegt', 'sterne_landung_ohne_fehler', 'sterne_landung_sonst', 'sterne_landung_wenig_fehler',
                       'sterne_uebung_mit_hilfe', 'sterne_uebung_richtig', 'sterne_wdh_richtig', 'stufe3_nicht_schwer_an', 'wdh_erlass_direkt', 'wdh_erlass_sauber', 'wdh_erlass_sterne', 'wdh_fragen_zaehlen',
                       'wdh_gesetzt_je_lerntag', 'wdh_rueckfall', 'wdh_runde_max', 'wdh_runde_max_bis_kl6', 'wdh_runde_min', 'wdh_runde_teiler', 'wdh_sperre_lerntage', 'wdh_spruenge_max']


def ganz(x):
    return f"(case when ({x}) ~ '^[0-9]{{1,7}}$' then ({x})::int end)"


def zaehler(j):
    return (f"(case when ({j}) is null then 0 else case jsonb_typeof({j}) when 'null' then 0 when 'number' then case when (({j}) #>> '{{}}') ~ '^[0-9]{{1,7}}$' "
            f"then case when (({j}) #>> '{{}}')::int <= {ZAEHLER_MAX} then (({j}) #>> '{{}}')::int end end end end)")


def zeit(x):
    return f"(case when ({x}) ~ '^[0-9]{{4}}-[0-9]{{2}}-[0-9]{{2}}' then ({x})::timestamptz end)"


def vergleich(h=True):
    def zeile(name, quelle, alt, neu, wo='true'):
        return (f"  select {name!r}::text stelle, count(*) zeilen, count(*) filter (where ({alt}) is distinct from ({neu})) abweichungen, count(*) filter (where ({neu}) is null) neu_null\n"
                f"    from {quelle} where {wo}")
    f = "w.v"
    teile = [
        # Zähler: je Karte und Buchstabe A-E, nur Objekte (wie die Funktion); alt = Summe mit coalesce(.., 0) und Cast, neu = Summe der Hilfswerte (null, wenn ein Teil unzuverlässig)
        zeile('wdh_fragen A-E: Summe richtig+falsch+tipp',
              "(select ks.wdh_fragen->b.b v from schule.karte_stand ks, (values ('A'), ('B'), ('C'), ('D'), ('E')) b(b) where jsonb_typeof(ks.wdh_fragen) = 'object' and ks.wdh_fragen ? b.b and jsonb_typeof(ks.wdh_fragen->b.b) = 'object') w",
              f"coalesce(({f}->>'richtig')::int, 0) + coalesce(({f}->>'falsch')::int, 0) + coalesce(({f}->>'tipp')::int, 0)",
              f"{zaehler(f + '->' + chr(39) + 'richtig' + chr(39))} + {zaehler(f + '->' + chr(39) + 'falsch' + chr(39))} + {zaehler(f + '->' + chr(39) + 'tipp' + chr(39))}"),
        # Schleifen: alle Schlüssel mit Objektwert
        zeile('wdh_fragen alle Schlüssel (Schleifen): Summe',
              "(select x.value v from schule.karte_stand ks, jsonb_each(case when jsonb_typeof(ks.wdh_fragen) = 'object' then ks.wdh_fragen else '{}'::jsonb end) x where jsonb_typeof(x.value) = 'object') w",
              f"coalesce(({f}->>'richtig')::int, 0) + coalesce(({f}->>'falsch')::int, 0) + coalesce(({f}->>'tipp')::int, 0)",
              f"{zaehler(f + '->' + chr(39) + 'richtig' + chr(39))} + {zaehler(f + '->' + chr(39) + 'falsch' + chr(39))} + {zaehler(f + '->' + chr(39) + 'tipp' + chr(39))}"),
        zeile('wdh_erlass.erlassen (erl_n)', "schule.karte_stand ks",
              "case when jsonb_typeof(ks.wdh_erlass) = 'object' and (ks.wdh_erlass->>'erlassen') ~ '^[0-9]+$' then (ks.wdh_erlass->>'erlassen')::int else 0 end",
              f"case when jsonb_typeof(ks.wdh_erlass) = 'object' then coalesce({ganz(chr(40) + 'ks.wdh_erlass->>' + chr(39) + 'erlassen' + chr(39) + chr(41))}, 0) else 0 end"),
        zeile('landung.am (nur wo nicht null)', "schule.karte_stand ks", "(ks.landung->>'am')::timestamptz", zeit("ks.landung->>'am'"), "(ks.landung->>'am') is not null"),
        zeile('landung.wieder_gelandet', "schule.karte_stand ks", "coalesce((ks.landung->>'wieder_gelandet')::boolean, false)", "coalesce(ks.landung->>'wieder_gelandet' = 'true', false)"),
        zeile('wdh_erlass.am', "schule.karte_stand ks",
              "case when jsonb_typeof(ks.wdh_erlass) = 'object' and (ks.wdh_erlass->>'am') ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' then (ks.wdh_erlass->>'am')::timestamptz end",
              f"case when jsonb_typeof(ks.wdh_erlass) = 'object' then {zeit('ks.wdh_erlass->>' + chr(39) + 'am' + chr(39))} end"),
        zeile('gezaehlt: Zeitwerte', "(select x.value v from schule.karte_stand ks, jsonb_each_text(case when jsonb_typeof(ks.gezaehlt) = 'object' then ks.gezaehlt else '{}'::jsonb end) x) w",
              "case when w.v ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}' then w.v::timestamptz end", zeit('w.v')),
        zeile('sterne.bezug: Epoche (grund wdh)', "schule.sterne s",
              "case when s.bezug ~ ':[0-9]+$' then substring(s.bezug from ':([0-9]+)$')::bigint end", "case when s.bezug ~ ':[0-9]{1,10}$' then substring(s.bezug from ':([0-9]{1,10})$')::bigint end", "s.grund = 'wdh'"),
        zeile('wdh_rueckwirkung_sicherung.vorher.wdh_stufe', "schule.wdh_rueckwirkung_sicherung s",
              "case when (s.vorher->>'wdh_stufe') ~ '^[0-9]+$' then (s.vorher->>'wdh_stufe')::int end", ganz("s.vorher->>'wdh_stufe'")),
        zeile('wdh_zurueckgabe_sicherung: nachher minus vorher', "schule.wdh_zurueckgabe_sicherung z",
              "greatest((z.nachher->>'wdh_stufe')::int - (z.vorher->>'wdh_stufe')::int, 0)",
              f"greatest({ganz('z.nachher->>' + chr(39) + 'wdh_stufe' + chr(39))} - {ganz('z.vorher->>' + chr(39) + 'wdh_stufe' + chr(39))}, 0)"),
        zeile('thema.klasse_fest: alle Werte', "(select x.value v from schule.thema t, jsonb_each_text(case when jsonb_typeof(t.klasse_fest) = 'object' then t.klasse_fest else '{}'::jsonb end) x) w",
              "w.v::int", ganz('w.v'), "w.v is not null"),
        zeile('einheit.inhalt.etappen: Liste statt Nicht-Liste', "schule.einheit e",
              "coalesce(jsonb_array_length(coalesce(e.inhalt->'etappen', '[]'::jsonb)), -1)",
              "case when jsonb_typeof(e.inhalt->'etappen') = 'array' then jsonb_array_length(e.inhalt->'etappen') else 0 end", "jsonb_typeof(e.inhalt->'etappen') is not distinct from 'array' or e.inhalt->'etappen' is null"),
        zeile('regel.wert (wd_regel)', "schule.regel r",
              "case when jsonb_typeof(r.wert) = 'number' and (r.wert #>> '{}')::numeric = trunc((r.wert #>> '{}')::numeric) then (r.wert #>> '{}')::numeric::int else (r.wert #>> '{}')::int end",
              "case jsonb_typeof(r.wert) when 'number' then case when (r.wert #>> '{}')::numeric = trunc((r.wert #>> '{}')::numeric) and abs((r.wert #>> '{}')::numeric) <= 999999999 then (r.wert #>> '{}')::numeric::int end "
              "when 'string' then case when (r.wert #>> '{}') ~ '^-?[0-9]{1,9}$' then (r.wert #>> '{}')::int end end", "jsonb_typeof(r.wert) in ('number', 'string') and r.schluessel in (" + ', '.join("'" + k + "'" for k in WD_REGEL_SCHLUESSEL) + ")"),
    ]
    teile = teile[:10] if h else teile[10:]
    return (("" if h else "-- STATUS: vorbereitet, NICHT zur Einspielung freigegeben (UEB-S2K).\n") + f"-- {'UEB-S2H' if h else 'UEB-S2K'}: Gleichheitsprüfung auf der echten Datenbank – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/ueb_s2h_vergleich.py.\n"
            "-- Je geänderte Stelle: alter und neuer Ausdruck über ALLE gespeicherten Werte; abweichungen muss überall 0 sein (neu_null = Werte, die jetzt als nicht verlässlich gelten).\n"
            "select * from (\n" + "\n  union all\n".join(teile) + "\n) q order by 1;\n")
