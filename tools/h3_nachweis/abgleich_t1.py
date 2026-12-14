#!/usr/bin/env python3
"""Abgleich: jeder in die Pakete eingebettete Erwartungswert (Vorher-Hash) gegen die ECHTE Datenbank.
Erzeugt (1) eine reine SELECT-Abfrage (tools/tests/abgleich_t1.sql), die jeden Wert mit den echten Spaltentypen der Datenbank berechnet
(Aufgaben- und Fehlbild-Zeilen über jsonb_populate_record auf den echten Tabellentypen, Städte und Inhalt direkt aus den echten Zeilen),
und (2) die Erwartungswerte der Pakete. Aufruf: python3 -I tools/h3_nachweis/abgleich_t1.py [--vergleich ergebnis.json]
Das Ergebnis der Abfrage (Spalten n, v) wird als JSON-Liste übergeben; Ausgabe: je Wert 'Paket erwartet X, echte Datenbank liefert Y'."""
import json, sys
from pathlib import Path
W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t1 as G  # noqa: E402

NORM = "(to_jsonb(s) || jsonb_build_object('breite', trim_scale(s.breite), 'laenge', trim_scale(s.laenge)))"
TRGQ = ("select md5(string_agg(c.relname||'.'||t.tgname||'.'||t.tgenabled::text||'.'||pg_get_triggerdef(t.oid)||'.'||md5(p.prosrc), ' ; ' order by c.relname, t.tgname)) from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid "
        "where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal and c.relname in (" + ', '.join("'" + t + "'" for t in G.TRG_TABS) + ")")


def erwartet():
    rows, et = G.daten(); hz = G.zustaende(rows)
    e = {'inhalt_alt': G.M_ALT, 'trigger': G.TRG_MD5, 'staedte_alt': G.ST_ALT, 'staedte_neu': G.ST_NEU, 'fehlbilder': G.fb_hash(G.fb_daten())}
    for i in range(5): e[f'zustand{i}'] = f'{hz[i][0]}:{hz[i][1]}'
    return e


def sql():
    rows, et = G.daten()
    wj = json.dumps([{'k': G.teil_von(r), 'r': G.kanon(r, False)} for r in rows], ensure_ascii=False, separators=(',', ':'))
    fj = json.dumps([{'p': p, 'r': {'aufgabe_id': 0, 'nr': n, 'art': a, 'luecke': l, 'wert': str(w), 'beschreibung': t}} for p, n, a, l, w, t in G.fb_daten()], ensure_ascii=False, separators=(',', ':'))
    assert '$j$' not in wj + fj
    zs = []
    for z in range(5):
        sel = "r || '{\"freigegeben\":true}'::jsonb" if z == 4 else 'r'
        cond = '' if z == 4 else f" where k <= {z - 1}" if z > 0 else ' where false'
        zs.append(f"select 'zustand{z}' n, count(*) || ':' || coalesce(md5(string_agg(h, ',' order by h)), '') v from (select md5((to_jsonb(jsonb_populate_record(null::schule.aufgabe, {sel})) - 'id')::text) h from w{cond}) q")
    return ("with w as (select (e->>'k')::int k, e->'r' r from jsonb_array_elements($j$" + wj + "$j$::jsonb) e),\n"
            "f as (select (e->>'p')::int p, jsonb_populate_record(null::schule.aufgabe_fehlbild, e->'r') x from jsonb_array_elements($j$" + fj + "$j$::jsonb) e)\n"
            "select 'inhalt_alt' n, md5(inhalt::text) v from schule.einheit where id = 9\n"
            "union all select 'trigger', (" + TRGQ + ")\n"
            "union all select 'staedte_alt', md5(string_agg(" + NORM + "::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe'\n"
            "union all select 'staedte_neu', md5(string_agg((" + NORM + " || jsonb_build_object('reihenfolge', s.reihenfolge + case when s.reihenfolge >= " + str(G.STADT['reihenfolge']) + " then 1 else 0 end))::text, '|' order by s.reihenfolge)) from schule.reise_stadt s where s.land_id = 6 and s.art = 'etappe'\n"
            "union all select 'fehlbilder', md5(string_agg(p || (to_jsonb(x) - 'am' - 'aufgabe_id')::text, ';' order by p, (x).nr)) from f\n"
            "union all " + '\nunion all '.join(zs))


if __name__ == '__main__':
    e = erwartet()
    if len(sys.argv) > 2 and sys.argv[1] == '--vergleich':
        echt = {r['n']: r['v'] for r in json.loads(Path(sys.argv[2]).read_text())}
        bad = 0
        for k, v in e.items():
            ok = echt.get(k) == v; bad += not ok
            print(f"{k:<12} Paket erwartet {v}, echte Datenbank liefert {echt.get(k)}  {'GLEICH' if ok else 'ABWEICHUNG'}")
        sys.exit(1 if bad else 0)
    (W / 'tools/tests/abgleich_t1.sql').write_text(sql() + '\n', encoding='utf-8')
    print(json.dumps(e, indent=1))
