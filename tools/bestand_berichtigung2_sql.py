#!/usr/bin/env python3
"""Einspiel-Paket für Bestands-Berichtigung 2 (5 berichtigte Aufgaben, inhalte/mathe-profi/bestand-berichtigung-2/vorschlag.json).

Aufruf:  python3 -I tools/bestand_berichtigung2_sql.py                -> Übersicht (Zuordnung BB2-… -> endgültige Kennung, Zählungen), schreibt nichts
         python3 -I tools/bestand_berichtigung2_sql.py --sql          -> Einspiel-Paket (ein Aufruf, eine Transaktion) nach stdout
         python3 -I tools/bestand_berichtigung2_sql.py --sql --probe  -> Probelauf: dieselben Prüfungen, am Ende absichtlich Fehler = ALLES zurückgerollt
         python3 -I tools/bestand_berichtigung2_sql.py --abbildung    -> abbildung.json nach stdout
         python3 -I tools/bestand_berichtigung2_sql.py --pakete       -> schreibt tools/tests/aus/bestand_berichtigung2_{probe,einspielen}.sql und abbildung.json, druckt Größe/md5
         python3 -I tools/bestand_berichtigung2_sql.py --pakete --pruefen -> schreibt nichts; Rückgabe 1, wenn die Dateien nicht dem Stand entsprechen

NICHT AUSFÜHREN ohne den ausdrücklichen Satz des Nutzers. Das Paket ändert nichts an App-Code, Kinder-Lernständen oder Quelldateien.

Gleiches Verfahren wie Bestands-Berichtigung 1: tools/bestand_berichtigung1_sql.py wird NUR importiert (nicht geändert). Daten (daten) und SQL (paket)
kommen von dort; hier kommt dazu:
  * Kennungen und Plätze setzen die Vergabe von BB1 fort (BB1 ist geplant, vielleicht noch nicht live: keine Doppelvergabe in beiden Reihenfolgen).
  * Themen-Aufgaben aus terme.bruchterme bekommen das Präfix K8 (Hauptrunde des Themas, rollend-7), wie BB1 K5A/K6.
  * Gegenprobe gegen die live gelesenen Werte (ersetzt.live: id, Einheit, Stufe, Vorrat, Antworttyp, ggf. Teilfähigkeit): weicht die über den INHALT
    erkannte alte Aufgabe davon ab -> Abbruch.
  * Wahlpaar (ersetzt.pflicht = false, hier R5-V123): fehlt die alte Aufgabe UND die neue UND steht in der Einheit kein Aufgabentext gleich dem alten
    oder neuen -> Zustand „uebersprungen“, im Bericht gemeldet, kein Abbruch. Steht der Text da, aber das Paar wird nicht erkannt -> Abbruch wie Pflicht.
  * Zählprüfungen am Ende: neu = gesperrt, Regeln und Fehlbilder = Soll der neu eingefügten Paare, neu + fertig + zurückgestellt + übersprungen = alle.
Die Ergänzungen werden als Textersetzungen in das BB1-Paket eingesetzt; jede Ersetzung muss genau einmal treffen (sonst bricht der Bau ab).
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import bestand_berichtigung1_sql as B1  # noqa: E402
import regelbezug_sql as R  # noqa: E402

BB = WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-2'
AUS = WURZEL / 'tools/tests/aus'
STAND = '2026-11-29'
PRAEFIX_THEMEN = {'terme.bruchterme': 'K8'}


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def daten():
    """Paare wie B1.daten (dieselben Prüfungen der Zuordnung), Kennung/Platz im Anschluss an BB1, dazu live/pflicht."""
    alt_bb, alt_tp = B1.BB, dict(B1.THEMEN_PRAEFIX)
    try:
        B1.BB = BB
        B1.THEMEN_PRAEFIX.update(PRAEFIX_THEMEN)
        paare = B1.daten()
    finally:
        B1.BB = alt_bb
        B1.THEMEN_PRAEFIX.clear(); B1.THEMEN_PRAEFIX.update(alt_tp)
    vs = {v['kennung']: v for v in json.loads((BB / 'vorschlag.json').read_text(encoding='utf-8'))['aufgaben']}
    bb1 = json.loads((B1.BB / 'abbildung.json').read_text(encoding='utf-8'))['aufgaben']
    plan = json.loads((WURZEL / 'inhalte/plan/rollend-einheiten.json').read_text(encoding='utf-8'))['einheiten']
    belegt = set(R.repo_eintraege()) | {a['kennung_neu'] for a in bb1}
    nummer = {}
    for k in belegt:
        m = re.match(r'^([A-Z0-9]+)-V(\d+)$', k)
        if m: nummer[m.group(1)] = max(nummer.get(m.group(1), 0), int(m.group(2)))
    platz = {}
    for a in bb1: platz[a['einheit_id']] = max(platz.get(a['einheit_id'], 0), a['platz_neu'])
    for p in paare:
        v = vs[p['bb']]
        praefix = p['kennung'].split('-V')[0]
        nummer[praefix] = nummer.get(praefix, 0) + 1
        p['kennung'] = f'{praefix}-V{nummer[praefix]:03d}'
        assert p['kennung'] not in belegt; belegt.add(p['kennung'])
        e = p['e']
        platz[e] = max(platz.get(e, 0), plan[p['thema']]['max_r'] + B1.BLOCK) + 1
        p['nr'] = p['row']['r'] = platz[e]
        p['live'], p['pflicht'] = v['ersetzt']['live'], v['ersetzt']['pflicht']
        assert p['live']['einheit_id'] == e and p['live']['stufe'] == p['s'] and p['live']['pool'] == p['pool'] and p['live']['antworttyp'] == p['y'], p['bb']
        assert p['row'].get('t') == p['live'].get('teilfaehigkeit', p['row'].get('t')), (p['bb'], 'Teilfähigkeit neu ≠ live')
    return paare


def abbildung(paare):
    a = B1.abbildung(paare)
    a.update(stand=STAND, paket='bestand-berichtigung-2',
             hinweis=a['hinweis'].replace('BB1-', 'BB2-') + ' Kennung und Platz setzen die Vergabe von BB1 fort. vorgaenger_id_live = vom Projektleiter an der '
                     'echten Datenbank gelesene Kennnummer (Gegenprobe; null = unbekannt). pflicht = false: fehlt die alte Aufgabe, wird das Paar übersprungen.')
    for x, p in zip(a['aufgaben'], paare):
        x['vorgaenger_id_live'] = p['live'].get('id')
        x['pflicht'] = p['pflicht']
    return a


def ersetze(t, alt, neu, anzahl=1):
    assert t.count(alt) == anzahl, (alt[:80], t.count(alt))
    return t.replace(alt, neu)


def paket(paare, probe=False):
    t = B1.paket(paare, probe)
    # Namen (Temp-Tabellen, Dollar-Marke, Meldungen) und Kopf
    daten_text = json.dumps([{k: v for k, v in p.items()} for p in paare], ensure_ascii=False, default=str).lower()
    assert 'bb1' not in daten_text and '$bb2$' not in daten_text      # die Umbenennung trifft nur den Paket-Rahmen, nie Aufgabendaten
    t = t.replace('BB1', 'BB2').replace('bb1', 'bb2').replace('bestand-berichtigung-1/einspielen.md', 'bestand-berichtigung-2/README.md')
    t = ersetze(t, '-- Bestands-Berichtigung 1 (', '-- Bestands-Berichtigung 2 (')
    n_pf = sum(1 for p in paare if p['pflicht'])
    t = ersetze(t, '-- VORAUSSETZUNG:', f'-- Gleiches Verfahren wie Bestands-Berichtigung 1 (tools/bestand_berichtigung2_sql.py). {n_pf} Pflichtpaare, {len(paare) - n_pf} Wahlpaar(e) '
                f'({", ".join(p["alt_kennung"] or p["bb"] for p in paare if not p["pflicht"])}): fehlt dort die alte Aufgabe ganz, wird das Paar übersprungen und im Bericht\n'
                '-- gemeldet (kein Abbruch). Zusätzliche Gegenprobe: die über den Inhalt erkannte alte Aufgabe muss die live gelesenen Werte haben (Kennnummer, Einheit, Stufe,\n'
                '-- Vorrat, Antworttyp, ggf. Teilfähigkeit), sonst Abbruch. Zählprüfungen am Ende: neu = gesperrt, Regeln/Fehlbilder = Soll, Summe der Zustände = alle Paare.\n'
                '-- VORAUSSETZUNG:')
    # Deklaration
    t = ersetze(t, 'declare z record;', "declare uebersprungen text[] := '{}'; n_soll_regel int; n_soll_fb int; z record;")
    # Zusatzdaten je Paar (eigene Temp-Tabelle, die Wertezeilen von BB1 bleiben unverändert)
    zus = ',\n'.join(f"    ({B1.q(p['bb'])}, {'true' if p['pflicht'] else 'false'}, {B1.j(p['live'])}, {B1.q(p['alt_kennung'] or 'Themen-Aufgabe')})" for p in paare)
    t = ersetze(t, '  ) x(bb, k, e, pool, l, y, af, aa, ao, ar, nrow, nr, nf, na, regel, fb);\n',
                '  ) x(bb, k, e, pool, l, y, af, aa, ao, ar, nrow, nr, nf, na, regel, fb);\n'
                '  create temp table bb2_z on commit drop as select x.* from (values\n' + zus + '\n  ) x(bb, pflicht, live, vorgaenger);\n'
                "  if (select count(*) from bb2_z) <> (select count(*) from bb2_p) or exists (select 1 from bb2_p p where not exists (select 1 from bb2_z w where w.bb = p.bb)) then\n"
                "    raise exception 'BB2 ABBRUCH: Zusatzdaten (pflicht/live) passen nicht zu den Paaren'; end if;\n")
    # Gegenprobe gegen die live gelesenen Werte (erst wenn die alte Aufgabe eindeutig erkannt ist)
    t = ersetze(t, "    select * into neu from schule.aufgabe where id = (select neu_id from bb2_p where bb = z.bb);\n",
                "    select * into neu from schule.aufgabe where id = (select neu_id from bb2_p where bb = z.bb);\n"
                "    if n_alt = 1 and exists (select 1 from bb2_z w, jsonb_each_text(w.live) g where w.bb = z.bb and (to_jsonb(alt)->>g.key) is distinct from g.value) then\n"
                "      fehler := fehler || format('%s: alte Aufgabe %s über den Inhalt erkannt, weicht aber von der Gegenprobe ab (erwartet %s, gefunden %s)', z.bb, alt.id,\n"
                "        (select w.live::text from bb2_z w where w.bb = z.bb), (select jsonb_object_agg(g.key, to_jsonb(alt)->g.key)::text from bb2_z w, jsonb_each(w.live) g where w.bb = z.bb)); continue; end if;\n")
    # Wahlpaar: weder alt noch neu und kein gleicher Text in der Einheit -> überspringen
    t = ersetze(t, "    else\n      fehler := fehler || format('%s: weder alte noch neue Aufgabe gefunden (Einheit %s, Vorrat %s, Lernkarte %s)', z.bb, z.e, z.pool, z.l);\n",
                "    elsif not (select w.pflicht from bb2_z w where w.bb = z.bb)\n"
                "          and not exists (select 1 from schule.aufgabe x where x.einheit_id = z.e and x.frage->>'text' in (z.af->>'text', z.nf->>'text')) then\n"
                "      update bb2_p set zustand = 'uebersprungen' where bb = z.bb;\n"
                "      uebersprungen := uebersprungen || (z.bb || ' (' || (select w.vorgaenger from bb2_z w where w.bb = z.bb) || ' -> ' || z.k || '): alte Aufgabe nicht im Bestand (Einheit ' || z.e || '), Paar übersprungen');\n"
                "    else\n      fehler := fehler || format('%s: weder alte noch neue Aufgabe gefunden (Einheit %s, Vorrat %s, Lernkarte %s)', z.bb, z.e, z.pool, z.l);\n")
    # Zählprüfungen am Ende (vor dem Bericht)
    t = ersetze(t, "  v_bericht := jsonb_build_object('paare', (select count(*) from bb2_p),",
                "  select coalesce(sum(case when regel is not null then 1 else 0 end), 0), coalesce(sum(jsonb_array_length(fb)), 0) into n_soll_regel, n_soll_fb from bb2_p where zustand = 'neu';\n"
                "  if n_gesperrt <> n_neu_ges then fehler := fehler || format('Zählprüfung: %s neu eingefügt, aber %s alte gesperrt', n_neu_ges, n_gesperrt); end if;\n"
                "  if n_regel_neu <> n_soll_regel or n_fb_neu <> n_soll_fb then fehler := fehler || format('Zählprüfung: Regeln %s (Soll %s), Fehlbilder %s (Soll %s)', n_regel_neu, n_soll_regel, n_fb_neu, n_soll_fb); end if;\n"
                "  if n_neu_ges + n_fertig + coalesce(array_length(zurueck, 1), 0) + coalesce(array_length(uebersprungen, 1), 0) <> (select count(*) from bb2_p)\n"
                "     or exists (select 1 from bb2_p where zustand is distinct from 'neu' and zustand is distinct from 'fertig' and zustand is distinct from 'zurueckgestellt' and zustand is distinct from 'uebersprungen')\n"
                "     or exists (select 1 from bb2_p p join bb2_z w on w.bb = p.bb where w.pflicht and p.zustand = 'uebersprungen') then\n"
                "    fehler := fehler || 'Zählprüfung: Zustände der Paare ergeben nicht die Gesamtzahl (oder ein Pflichtpaar wurde übersprungen)'::text; end if;\n"
                "  if array_length(fehler, 1) > 0 then raise exception 'BB2 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;\n"
                "  v_bericht := jsonb_build_object('paare', (select count(*) from bb2_p),")
    t = ersetze(t, "'zurueckgestellt', to_jsonb(zurueck),", "'zurueckgestellt', to_jsonb(zurueck), 'uebersprungen', to_jsonb(uebersprungen),")
    assert 'BB1' not in t and 'bb1' not in t and t.count('$bb2$') == 2
    return t


def uebersicht(paare):
    print(f'{len(paare)} Paare ({sum(1 for p in paare if p["pflicht"])} Pflicht); Regeln {sum(1 for p in paare if p["regel"])}, '
          f'Fehlbilder {sum(len(p["fb"]) for p in paare)}, Einheiten {len({p["e"] for p in paare})}')
    for p in paare:
        print(f'{p["bb"]:6} -> {p["kennung"]:9} Einheit {p["e"]:>3} Platz {p["nr"]:>6}  Vorrat {p["pool"]:7} {p["l"]:15} '
              f'Vorgänger {p["alt_kennung"] or "(Themen-Aufgabe)":16} Platz alt {p["ar"]}  live-id {p["live"].get("id")}  {"Pflicht" if p["pflicht"] else "Wahl"}')


def pakete(paare):
    return [('bestand_berichtigung2_probe.sql', paket(paare, True)), ('bestand_berichtigung2_einspielen.sql', paket(paare, False))]


def main():
    paare = daten()
    if '--abbildung' in sys.argv:
        print(json.dumps(abbildung(paare), ensure_ascii=False, indent=1)); return
    if '--sql' in sys.argv:
        print(paket(paare, '--probe' in sys.argv), end=''); return
    if '--pakete' in sys.argv:
        out = pakete(paare)
        abb = json.dumps(abbildung(paare), ensure_ascii=False, indent=1) + '\n'
        for n, t in out:
            assert len(t.encode('utf-8')) < 1_500_000 and not re.search(r'^\s*\\', t, re.M) and not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I), n
            assert not re.search(r'^\s*(drop|delete|truncate)\s', t, re.M | re.I) and not re.search(r'\b(delete\s+from|drop\s+(table|function|trigger))\s+schule', t, re.I), n
        if '--pruefen' in sys.argv:
            alt = [n for n, t in out if not (AUS / n).exists() or (AUS / n).read_text(encoding='utf-8') != t]
            if not (BB / 'abbildung.json').exists() or (BB / 'abbildung.json').read_text(encoding='utf-8') != abb: alt.append('abbildung.json')
            if alt: print('nicht auf dem Stand:', ', '.join(alt), file=sys.stderr); sys.exit(1)
            print('OK'); return
        print('| Datei | Bytes | md5 |\n|---|---|---|')
        for n, t in out:
            (AUS / n).write_text(t, encoding='utf-8')
            print(f'| `tools/tests/aus/{n}` | {len(t.encode("utf-8"))} | `{md5(t)}` |')
        (BB / 'abbildung.json').write_text(abb, encoding='utf-8')
        return
    uebersicht(paare)


if __name__ == '__main__':
    main()
