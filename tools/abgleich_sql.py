#!/usr/bin/env python3
"""Abgleich mit Drift-Schutz (Auftrag Generator-Sperre, Werkstatt 1962).

Warum: Themendateien kennen mehrere per Paket direkt in die Datenbank eingespielte Etappen/Aufgaben nicht („Altdrift“).
einheit_abgleichen ersetzt die Erklärungen (etappen, abschnitte, merke, ziel, teilfaehigkeiten) ganz, überschreibt gleiche Aufgaben und sperrt/löscht
bei 'sperren'/'loeschen' alles, was nicht in der Datei steht. Dieses Werkzeug misst das vorher (nur lesend) und bricht bei Verlust ab.

Aufrufe (alle erzeugen nur Text; Ausführen macht der Haupt-Chat):
  python3 -I tools/abgleich_sql.py --messen inhalte/themen/<thema>.json [--fehlende lassen|sperren|loeschen] > messen.sql
      reiner SELECT mit der Messung als Ergebnis (jsonb). Ohne Migration, ohne Schreibzugriff, einfach per execute_sql ausführen.
  python3 -I tools/abgleich_sql.py --abgleich inhalte/themen/<thema>.json [--fehlende ...] [--erlaube code=n[,code=n|code=alle]] > abgleich.sql
      select schule.einheit_abgleichen_geschuetzt(…): misst, bricht bei nicht erlaubtem Verlust ab, sonst wie einheit_abgleichen.
      Braucht die Migration 20261219_abgleich_drift.sql (Funktionen) – sie schreibt nichts in Tabellen.
  python3 -I tools/abgleich_sql.py --auswerten ergebnis.json
      liest das Ergebnis von --messen (JSON) und gibt eine lesbare Kurzfassung aus; Rückgabewert 1, wenn "verlust" nicht leer ist.
  python3 -I tools/abgleich_sql.py --migration drift|sperre
      gibt den Text der Migrationen aus (supabase/migrations/20261219_abgleich_drift.sql bzw. …_abgleich_sperre.sql).

Verlust-Codes (siehe tools/abgleich_drift_body.sql): etappen_nur_db, etappen_geaendert, etappen_in_anderer_einheit, teilfaehigkeiten_nur_db,
schluessel_fehlen, aufgaben_geaendert, aufgaben_in_anderer_einheit, aufgaben_nur_db_frei (nur bei 'sperren'/'loeschen').
--erlaube nennt je Code die höchste Zahl, die bewusst in Kauf genommen wird (oder alle). Alles andere bricht ab.
"""
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
BODY = (WURZEL / 'tools' / 'abgleich_drift_body.sql').read_text(encoding='utf-8')
CODES = ('etappen_nur_db', 'etappen_geaendert', 'etappen_in_anderer_einheit', 'teilfaehigkeiten_nur_db', 'schluessel_fehlen',
         'aufgaben_geaendert', 'aufgaben_in_anderer_einheit', 'aufgaben_nur_db_frei')
KOPF_DRIFT = """-- Drift-Messung vor einheit_abgleichen (Auftrag Generator-Sperre, Werkstatt 1962). Nur lesend, keine Tabelle wird geändert.
-- Erzeugt von tools/abgleich_sql.py --migration drift. Der Text der Funktion steht in tools/abgleich_drift_body.sql.
-- Nicht ausgeführt – der Haupt-Chat spielt ein (nur Funktionen, kein DROP, kein DELETE, kein UPDATE auf Daten).
"""
KOPF_SPERRE = """-- Sperre: einheit_abgleichen läuft nur noch über schule.einheit_abgleichen_geschuetzt (Drift-Prüfung davor). Ändert nur die Funktion einheit_abgleichen
-- (eine Zeile am Anfang). Erst NACH 20261219_abgleich_drift.sql und nach erfolgreichem Rauchtest einspielen. Rückweg: Zeile "abgleich_geprueft" aus der Funktion nehmen.
-- Erzeugt von tools/abgleich_sql.py --migration sperre. Nicht ausgeführt.
"""


def dollar(s, tag):
    assert f'${tag}$' not in s, tag
    return f'${tag}${s}${tag}$'


def lade(pfad):
    d = json.loads(Path(pfad).read_text(encoding='utf-8'))
    for k in ('thema_schluessel', 'thema_id', 'inhalt', 'aufgaben'):
        if k not in d: raise SystemExit(f'{pfad}: Feld {k} fehlt')
    return json.dumps(d, ensure_ascii=False, separators=(',', ':'))


def messen_sql(pfad, fehlende='lassen'):
    assert fehlende in ('lassen', 'sperren', 'loeschen')
    js = dollar(lade(pfad), 'abgl')
    assert BODY.count('$1::jsonb') == 1 and BODY.count('$2::text') == 1
    return BODY.replace('$1::jsonb', f'{js}::jsonb').replace('$2::text', f"'{fehlende}'::text")


def erlaubt_json(s):
    out = {}
    for teil in filter(None, (s or '').split(',')):
        k, _, v = teil.partition('=')
        if k not in CODES: raise SystemExit(f'--erlaube: unbekannter Code {k}; erlaubt: {", ".join(CODES)}')
        out[k] = 'alle' if v == 'alle' else int(v)
    return json.dumps(out)


def abgleich_sql(pfad, fehlende='lassen', erlaubt=''):
    assert fehlende in ('lassen', 'sperren', 'loeschen')
    return (f"select schule.einheit_abgleichen_geschuetzt({dollar(lade(pfad), 'abgl')}::jsonb, '{fehlende}', '{erlaubt_json(erlaubt)}'::jsonb);\n")


def migration(art):
    if art == 'drift':
        return KOPF_DRIFT + f"""
create or replace function schule.abgleich_drift(p jsonb, p_fehlende text default 'lassen') returns jsonb
language sql stable security definer set search_path to '' as {dollar(BODY.rstrip(), 'abgd')};
revoke all on function schule.abgleich_drift(jsonb, text) from public, anon, authenticated;

create or replace function schule.einheit_abgleichen_geschuetzt(p jsonb, p_fehlende text default 'lassen', p_erlaubt jsonb default '{{}}'::jsonb) returns jsonb
language plpgsql security definer set search_path to '' as $abgg$
declare d jsonb; v record; r jsonb;
begin
  d := schule.abgleich_drift(p, p_fehlende);
  for v in select key k, (value #>> '{{}}')::int n from jsonb_each(coalesce(d->'verlust', '{{}}'::jsonb)) loop
    if not coalesce(p_erlaubt->>v.k = 'alle' or (p_erlaubt->>v.k ~ '^[0-9]+$' and (p_erlaubt->>v.k)::int >= v.n), false) then
      raise exception 'Abgleich abgebrochen (Drift %: %). Messung: %', v.k, v.n, d;
    end if;
  end loop;
  perform set_config('schule.abgleich_geprueft', 'ja', true);
  r := schule.einheit_abgleichen(p, p_fehlende);
  perform set_config('schule.abgleich_geprueft', '', true);
  return r || jsonb_build_object('drift', d);
end $abgg$;
revoke all on function schule.einheit_abgleichen_geschuetzt(jsonb, text, jsonb) from public, anon, authenticated;
comment on function schule.abgleich_drift(jsonb, text) is 'Misst vor einheit_abgleichen, was Datei und Datenbank unterscheidet (nur lesend)';
comment on function schule.einheit_abgleichen_geschuetzt(jsonb, text, jsonb) is 'einheit_abgleichen mit Drift-Prüfung; bricht bei nicht erlaubtem Verlust ab';
"""
    if art == 'sperre':
        return KOPF_SPERRE + """
do $$
declare d text; alt text := E'begin\\n  if p_fehlende not in';
  neu text := E'begin\\n  if coalesce(current_setting(''schule.abgleich_geprueft'', true), '''') <> ''ja'' then raise exception ''einheit_abgleichen nur über einheit_abgleichen_geschuetzt (Drift-Prüfung)''; end if;\\n  if p_fehlende not in';
begin
  d := pg_get_functiondef('schule.einheit_abgleichen(jsonb, text)'::regprocedure);
  if position('abgleich_geprueft' in d) > 0 then raise exception 'einheit_abgleichen ist schon gesperrt'; end if;
  if (length(d) - length(replace(d, alt, ''))) / length(alt) <> 1 then raise exception 'einheit_abgleichen: Anfang nicht gefunden'; end if;
  execute replace(d, alt, neu);
end $$;
"""
    raise SystemExit('--migration drift|sperre')


def auswerten(pfad):
    d = json.loads(Path(pfad).read_text(encoding='utf-8'))
    while isinstance(d, (list, str)) or (isinstance(d, dict) and 'verlust' not in d and len(d) == 1):
        d = json.loads(d) if isinstance(d, str) else (d[0] if isinstance(d, list) else next(iter(d.values())))
    e, i, a = d['etappen'], d['inhalt'], d['aufgaben']
    print(f"Einheit {d['einheit_id']}, Modus {d['modus']}")
    print(f"Etappen: Datei {e['datei']}, DB {e['db']}; nur DB {e['nur_db']}; geändert {e['geaendert']}; schon in anderer Einheit {e['in_anderer_einheit']}")
    print(f"Inhalt: Teilfähigkeiten nur DB {i['teilfaehigkeiten_nur_db']}; Schlüssel fehlen {i['schluessel_fehlen']}; Abschnitte anders {i['abschnitte_anders']}")
    print(f"Aufgaben: Datei {a['datei']}, DB {a['db']} (frei {a['db_frei']}); gleicher Schlüssel {a['gleicher_schluessel']} davon geändert {a['geaendert']}; "
          f"neu {a['neu']}; in anderer Einheit {a['in_anderer_einheit']}; nur DB {a['nur_db']} (frei {a['nur_db_frei']})")
    if d['verlust']:
        print('VERLUST:', ', '.join(f'{k}={v}' for k, v in d['verlust'].items()))
        return 1
    print('kein Verlust')
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(1)
    fehl = a[a.index('--fehlende') + 1] if '--fehlende' in a else 'lassen'
    erl = a[a.index('--erlaube') + 1] if '--erlaube' in a else ''
    if a[0] == '--messen': sys.stdout.write(messen_sql(a[1], fehl))
    elif a[0] == '--abgleich': sys.stdout.write(abgleich_sql(a[1], fehl, erl))
    elif a[0] == '--auswerten': sys.exit(auswerten(a[1]))
    elif a[0] == '--migration': sys.stdout.write(migration(a[1]))
    else: print(__doc__); sys.exit(1)
