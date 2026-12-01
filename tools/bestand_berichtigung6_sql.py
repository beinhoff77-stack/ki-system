#!/usr/bin/env python3
"""Bestands-Berichtigung 6 (π-Paket Klasse 9/10, Grenzfälle T3), Stufe 1: Lese-Abfragen für Kennnummer, Einheit, Freigabe und Live-Vorrat.

Aufruf:  python3 -I tools/bestand_berichtigung6_sql.py --kennnummern-sql [--schreiben | --pruefen]
           -> inhalte/mathe-profi/bestand-berichtigung-6/kennnummern_lesen/NN.sql (je ≤ 4 kB, nur SELECT; ohne Schalter nach stdout)
Pakete (Probe/Einspielen) erst in Stufe 2, nach den gelesenen Kennnummern (Verfahren wie tools/bestand_berichtigung5_sql.py).

Je Vorgänger eine Zeile: Suche über Einheit (null = alle Einheiten: Themen außerhalb von rollend-einheiten.json), Vorrat, Lernkarte, Antworttyp,
md5(Fragetext), Lösung (wert als Text). Spalten: treffer (alle Fassungen mit diesem Inhalt), treffer_frei (davon freigegeben; erwartet 1),
kennnummer (die freigegebene, sonst die kleinste), alle_ids, einheit, freigegeben, tipp_gleich / weg_gleich (md5), keine_fehlbilder, in_aufgabe_vtest,
vorrat, vorrat_frei / vorrat_gesamt (Live-Vorrat der Etappe: freigegebene bzw. alle Aufgaben derselben Einheit, Lernkarte und desselben Vorrats),
eintrag (Zeile für kennnummern.json, nur bei genau einer freigegebenen Fassung).
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
BB = WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-6'
KN_DIR = BB / 'kennnummern_lesen'
KN_MAX = 4000


def md5(t):
    return hashlib.md5(t.encode('utf-8')).hexdigest()


def q(s):
    return 'null' if s is None else "'" + str(s).replace("'", "''") + "'"


def zeilen():
    vs = json.loads((BB / 'vorschlag.json').read_text(encoding='utf-8'))
    out = []
    for v in sorted(vs['aufgaben'], key=lambda x: x['kennung']):
        er = v['ersetzt']
        alt = json.loads((WURZEL / er['datei']).read_text(encoding='utf-8'))['aufgaben'][er['index_in_datei']]
        assert alt['f'] == er['alte_frage_json'] and alt['y'] == 'zahl', v['kennung']
        e = er['einheit_id']
        out.append(f"('{v['kennung']}', {e if e is not None else 'null'}::bigint, {q(alt['p'])}, {q(alt['l'])}, {q(alt['y'])}, '{md5(alt['f']['text'])}', "
                   f"{q(json.dumps(alt['o']['wert']))}, '{md5(alt.get('h') or '')}', '{md5(alt.get('w') or '')}')")
    return out


def abfrage(nr, gesamt, z):
    return f"""-- Bestands-Berichtigung 6: Kennnummern und Live-Vorrat lesen, Abfrage {nr} von {gesamt} (nur SELECT). Je Vorgänger eine Zeile; erwartet:
-- treffer_frei 1 (sonst live schon gesperrt oder doppelt), tipp_gleich/weg_gleich/keine_fehlbilder true, in_aufgabe_vtest false.
-- vorrat_frei/vorrat_gesamt = Live-Vorrat der Etappe (Einheit, Lernkarte, Vorrat). Suche: Einheit (null = alle), Vorrat, Lernkarte, Antworttyp, md5(Fragetext), Lösung.
with p(bb, e, pool, l, y, mt, lo, mh, mw) as (values
{',\n'.join(z)}
), t as (
  select p.bb, x.id, x.einheit_id, x.variante_gruppe, x.pool, x.freigegeben, md5(coalesce(x.tipp, '')) = p.mh as tg, md5(coalesce(x.loesungsweg, '')) = p.mw as wg,
         not exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as kf,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as vt
    from p join schule.aufgabe x on (p.e is null or x.einheit_id = p.e) and x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y
     and md5(x.frage->>'text') = p.mt and x.loesung->>'wert' = p.lo
), k as (
  select bb, coalesce(min(id) filter (where freigegeben), min(id)) as id from t group by bb
)
select p.bb, count(t.id) as treffer, count(t.id) filter (where t.freigegeben) as treffer_frei, k.id as kennnummer,
       string_agg(t.id::text, ',' order by t.id) as alle_ids, min(t.einheit_id) as einheit, bool_or(t.freigegeben) as freigegeben,
       bool_and(t.tg) filter (where t.id = k.id) as tipp_gleich, bool_and(t.wg) filter (where t.id = k.id) as weg_gleich,
       bool_and(t.kf) filter (where t.id = k.id) as keine_fehlbilder, bool_or(t.vt) as in_aufgabe_vtest, min(p.pool) as vorrat,
       (select count(*) from schule.aufgabe a, schule.aufgabe b where b.id = k.id and a.einheit_id = b.einheit_id and a.variante_gruppe = b.variante_gruppe
          and a.pool = b.pool and a.freigegeben) as vorrat_frei,
       (select count(*) from schule.aufgabe a, schule.aufgabe b where b.id = k.id and a.einheit_id = b.einheit_id and a.variante_gruppe = b.variante_gruppe
          and a.pool = b.pool) as vorrat_gesamt,
       format('"%s": %s,', p.bb, coalesce(case when count(t.id) filter (where t.freigegeben) = 1 then k.id::text end, 'null')) as eintrag
  from p left join t on t.bb = p.bb left join k on k.bb = p.bb group by p.bb, k.id order by p.bb collate "C";
"""


def nur_lesend(t):
    rumpf = t.split('\nwith p(')[1]
    return not re.search(r'\b(insert|update|delete|drop|truncate|alter|create|grant|do|set_config|perform)\b', rumpf, re.I) and rumpf.count(';') == 1


def abfragen():
    alle, stuecke, cur = zeilen(), [], []
    for z in alle:
        if cur and len(abfrage(9, 9, cur + [z]).encode('utf-8')) > KN_MAX:
            stuecke.append(cur); cur = []
        cur.append(z)
    stuecke.append(cur)
    out = [(KN_DIR / f'{i:02d}.sql', abfrage(i, len(stuecke), z)) for i, z in enumerate(stuecke, 1)]
    assert all(len(t.encode('utf-8')) <= KN_MAX and nur_lesend(t) for _, t in out)
    assert sum(t.count("('BB6-") for _, t in out) == len(alle)
    return out


def main():
    if '--kennnummern-sql' not in sys.argv: print(__doc__); return
    d = abfragen()
    if '--pruefen' in sys.argv:
        alt = [str(p.relative_to(WURZEL)) for p, t in d if not p.exists() or p.read_text(encoding='utf-8') != t]
        alt += [str(p.relative_to(WURZEL)) for p in KN_DIR.glob('*.sql') if p not in {x for x, _ in d}]
        if alt: print('nicht auf dem Stand:', ', '.join(alt), file=sys.stderr); sys.exit(1)
        print('OK'); return
    if '--schreiben' not in sys.argv:
        print('\n'.join(t for _, t in d), end=''); return
    KN_DIR.mkdir(exist_ok=True)
    for p in KN_DIR.glob('*.sql'):
        if p not in {x for x, _ in d}: p.unlink()
    print('| Datei | Bytes | md5 |\n|---|---|---|')
    for p, t in d:
        p.write_text(t, encoding='utf-8')
        print(f'| `{p.relative_to(WURZEL)}` | {len(t.encode("utf-8"))} | `{md5(t)}` |')


if __name__ == '__main__':
    main()
