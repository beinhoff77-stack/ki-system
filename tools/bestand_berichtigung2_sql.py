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
  * Kennnummer-Probe (Urteil 1250): alle fünf Paare sind Pflicht. Die Zeile mit der live gelesenen Kennnummer muss da sein und den erwarteten Stand
    haben: Einheit, Vorrat, Lernkarte, Antworttyp, Frage-JSON, Antworten, Lösung, Tipp, Lösungsweg, alte Fehlbilder (Menge gleich), bei Runden-Aufgaben
    der Platz; der alte Platz darf von keiner anderen Aufgabe belegt sein. Sonst Abbruch (kein Überspringen).
  * Zählprüfungen am Ende: neu = gesperrt, Regeln und Fehlbilder = Soll der neu eingefügten Paare, neu + fertig + zurückgestellt = alle.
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
    """Paare wie B1.daten (dieselben Prüfungen der Zuordnung), Kennung/Platz im Anschluss an BB1, dazu live und der erwartete Stand der alten Aufgabe."""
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
    aus_, _ = R.eingespielt()
    rep_ = R.repo_eintraege()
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
        p['live'] = v['ersetzt']['live']
        assert isinstance(p['live'].get('id'), int), (p['bb'], 'Kennnummer fehlt (alle Paare sind Pflicht)')
        # erwarteter Stand der alten Aufgabe (so, wie sie eingespielt wurde): Tipp, Lösungsweg, alte Fehlbilder
        if p['alt_kennung']:
            arow = aus_[(e, p['ar'])]
            fb_alt, weg = R.fehlbilder(rep_[p['alt_kennung']], arow)        # dieselbe Regel wie beim Nachtrag rb_nachtrag_r*.sql
            assert not weg and arow['f'] == p['af'], p['bb']
        else:
            arow = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
            fb_alt = []                                                    # Themen-Aufgaben: keine Fehlbilder geschrieben
        p['soll_alt'] = {'tipp': arow.get('h'), 'loesungsweg': arow.get('w')}
        p['fb_alt'] = fb_alt
        assert p['live']['einheit_id'] == e and p['live']['stufe'] == p['s'] and p['live']['pool'] == p['pool'] and p['live']['antworttyp'] == p['y'], p['bb']
        assert p['row'].get('t') == p['live'].get('teilfaehigkeit', p['row'].get('t')), (p['bb'], 'Teilfähigkeit neu ≠ live')
    return paare


def abbildung(paare):
    a = B1.abbildung(paare)
    a.update(stand=STAND, paket='bestand-berichtigung-2',
             hinweis=a['hinweis'].replace('BB1-', 'BB2-') + ' Kennung und Platz setzen die Vergabe von BB1 fort. vorgaenger_id_live = vom Projektleiter an der '
                     'echten Datenbank gelesene Kennnummer (Gegenprobe; alle Paare Pflicht).')
    for x, p in zip(a['aufgaben'], paare):
        x['vorgaenger_id_live'] = p['live'].get('id')
        x['fehlbilder_alt'] = len(p['fb_alt'])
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
    n_fb = sum(len(p['fb']) for p in paare)
    t = ersetze(t, '-- VORAUSSETZUNG:', f'-- Gleiches Verfahren wie Bestands-Berichtigung 1 (tools/bestand_berichtigung2_sql.py), Stand nach Urteil 1250. Alle {len(paare)} Paare sind Pflicht.\n'
                '-- Kennnummer-Probe je Paar: die Zeile mit der live gelesenen Kennnummer muss da sein und den erwarteten Stand haben (Einheit, Vorrat, Lernkarte, Antworttyp,\n'
                '-- Frage-JSON, Antworten, Lösung, Tipp, Lösungsweg, alte Fehlbilder, bei Runden-Aufgaben Platz; alter Platz nicht doppelt belegt), danach die über den INHALT\n'
                '-- erkannte alte Aufgabe = diese Kennnummer mit Einheit/Stufe/Vorrat/Antworttyp (ggf. Teilfähigkeit) wie live gelesen. Jede Abweichung = Abbruch.\n'
                '-- Zählprüfungen am Ende: neu = gesperrt, Regeln/Fehlbilder = Soll, neu + fertig + zurückgestellt = alle Paare.\n'
                '-- BETRIEB: in einer Lernpause, EIN Transaktionsaufruf (die ganze Datei), keine parallelen Inhaltsimporte. Erwarteter Bericht am Live-Stand (Urteil 1250):\n'
                f'-- neu_eingefuegt {len(paare)}, alte_gesperrt {len(paare)}, regeln_neu {sum(1 for p in paare if p["regel"])}, fehlbilder_neu {n_fb}, einheiten_geaendert {len({p["e"] for p in paare})}, '
                'zurueckgestellt [] (zweiter Lauf: schon_berichtigt ' + str(len(paare)) + ').\n'
                '-- VORAUSSETZUNG:')
    # Deklaration
    t = ersetze(t, 'declare z record;', "declare n_soll_regel int; n_soll_fb int; zw record; ka schule.aufgabe; z record;")
    # Zusatzdaten je Paar (eigene Temp-Tabelle, die Wertezeilen von BB1 bleiben unverändert)
    zus = ',\n'.join(f"    ({B1.q(p['bb'])}, {B1.j(p['live'])}, {B1.q(p['alt_kennung'] or 'Themen-Aufgabe')}, {B1.j(p['soll_alt'])}, {B1.j(p['fb_alt'])})" for p in paare)
    t = ersetze(t, '  ) x(bb, k, e, pool, l, y, af, aa, ao, ar, nrow, nr, nf, na, regel, fb);\n',
                '  ) x(bb, k, e, pool, l, y, af, aa, ao, ar, nrow, nr, nf, na, regel, fb);\n'
                '  create temp table bb2_z on commit drop as select x.* from (values\n' + zus + '\n  ) x(bb, live, vorgaenger, soll_alt, fb_alt);\n'
                "  if (select count(*) from bb2_z) <> (select count(*) from bb2_p) or exists (select 1 from bb2_p p where not exists (select 1 from bb2_z w where w.bb = p.bb)) then\n"
                "    raise exception 'BB2 ABBRUCH: Zusatzdaten (Kennnummer/erwarteter Stand) passen nicht zu den Paaren'; end if;\n")
    # Gegenprobe gegen die live gelesenen Werte (erst wenn die alte Aufgabe eindeutig erkannt ist)
    t = ersetze(t, "  for z in select * from bb2_p order by bb collate \"C\" loop\n    select count(*), min(x.id) into n_alt, cnt from schule.aufgabe x\n",
                "  for z in select * from bb2_p order by bb collate \"C\" loop\n"
                "    -- Kennnummer-Probe (Urteil 1250): Zeile mit der live gelesenen Kennnummer, erwarteter Stand, alter Platz eindeutig\n"
                "    select w.* into zw from bb2_z w where w.bb = z.bb;\n"
                "    select * into ka from schule.aufgabe where id = (zw.live->>'id')::bigint;\n"
                "    if ka.id is null then fehler := fehler || format('%s: Kennnummer %s (%s) nicht vorhanden', z.bb, zw.live->>'id', zw.vorgaenger); continue; end if;\n"
                "    d := concat_ws(', ', case when ka.einheit_id is distinct from z.e then 'Einheit' end, case when ka.pool is distinct from z.pool then 'Vorrat' end,\n"
                "      case when ka.variante_gruppe is distinct from z.l then 'Lernkarte' end, case when ka.antworttyp is distinct from z.y then 'Antworttyp' end,\n"
                "      case when ka.frage is distinct from z.af then 'Frage' end, case when ka.antworten is distinct from z.aa then 'Antworten' end,\n"
                "      case when ka.loesung is distinct from z.ao then 'Lösung' end, case when ka.tipp is distinct from zw.soll_alt->>'tipp' then 'Tipp' end,\n"
                "      case when ka.loesungsweg is distinct from zw.soll_alt->>'loesungsweg' then 'Lösungsweg' end,\n"
                "      case when z.ar is not null and ka.reihenfolge is distinct from z.ar then 'Platz' end,\n"
                "      case when (select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = ka.id) <> jsonb_array_length(zw.fb_alt)\n"
                "             or exists (select 1 from jsonb_array_elements(zw.fb_alt) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = ka.id\n"
                "               and x.nr = (y->>'nr')::smallint and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel)\n"
                "               is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel'))) then 'alte Fehlbilder' end);\n"
                "    if d <> '' then fehler := fehler || format('%s: Kennnummer %s (%s) hat nicht den erwarteten Stand, abweichend: %s', z.bb, ka.id, zw.vorgaenger, d); continue; end if;\n"
                "    if exists (select 1 from schule.aufgabe x where x.einheit_id = ka.einheit_id and x.reihenfolge = ka.reihenfolge and x.id <> ka.id) then\n"
                "      fehler := fehler || format('%s: alter Platz %s in Einheit %s ist außer von %s noch von einer anderen Aufgabe belegt', z.bb, ka.reihenfolge, ka.einheit_id, ka.id); continue; end if;\n"
                "    select count(*), min(x.id) into n_alt, cnt from schule.aufgabe x\n")
    t = ersetze(t, "    select * into neu from schule.aufgabe where id = (select neu_id from bb2_p where bb = z.bb);\n",
                "    select * into neu from schule.aufgabe where id = (select neu_id from bb2_p where bb = z.bb);\n"
                "    if n_alt = 1 and exists (select 1 from bb2_z w, jsonb_each_text(w.live) g where w.bb = z.bb and (to_jsonb(alt)->>g.key) is distinct from g.value) then\n"
                "      fehler := fehler || format('%s: alte Aufgabe %s über den Inhalt erkannt, weicht aber von der Gegenprobe ab (erwartet %s, gefunden %s)', z.bb, alt.id,\n"
                "        (select w.live::text from bb2_z w where w.bb = z.bb), (select jsonb_object_agg(g.key, to_jsonb(alt)->g.key)::text from bb2_z w, jsonb_each(w.live) g where w.bb = z.bb)); continue; end if;\n")
    # Zählprüfungen am Ende (vor dem Bericht)
    t = ersetze(t, "  v_bericht := jsonb_build_object('paare', (select count(*) from bb2_p),",
                "  select coalesce(sum(case when regel is not null then 1 else 0 end), 0), coalesce(sum(jsonb_array_length(fb)), 0) into n_soll_regel, n_soll_fb from bb2_p where zustand = 'neu';\n"
                "  if n_gesperrt <> n_neu_ges then fehler := fehler || format('Zählprüfung: %s neu eingefügt, aber %s alte gesperrt', n_neu_ges, n_gesperrt); end if;\n"
                "  if n_regel_neu <> n_soll_regel or n_fb_neu <> n_soll_fb then fehler := fehler || format('Zählprüfung: Regeln %s (Soll %s), Fehlbilder %s (Soll %s)', n_regel_neu, n_soll_regel, n_fb_neu, n_soll_fb); end if;\n"
                "  if n_neu_ges + n_fertig + coalesce(array_length(zurueck, 1), 0) <> (select count(*) from bb2_p)\n"
                "     or exists (select 1 from bb2_p where zustand is distinct from 'neu' and zustand is distinct from 'fertig' and zustand is distinct from 'zurueckgestellt') then\n"
                "    fehler := fehler || 'Zählprüfung: Zustände der Paare ergeben nicht die Gesamtzahl'::text; end if;\n"
                "  if array_length(fehler, 1) > 0 then raise exception 'BB2 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;\n"
                "  v_bericht := jsonb_build_object('paare', (select count(*) from bb2_p),")
    assert 'BB1' not in t and 'bb1' not in t and t.count('$bb2$') == 2
    return t


def uebersicht(paare):
    print(f'{len(paare)} Paare (alle Pflicht); Regeln {sum(1 for p in paare if p["regel"])}, '
          f'Fehlbilder {sum(len(p["fb"]) for p in paare)}, Einheiten {len({p["e"] for p in paare})}')
    for p in paare:
        print(f'{p["bb"]:6} -> {p["kennung"]:9} Einheit {p["e"]:>3} Platz {p["nr"]:>6}  Vorrat {p["pool"]:7} {p["l"]:15} '
              f'Vorgänger {p["alt_kennung"] or "(Themen-Aufgabe)":16} Platz alt {p["ar"]}  live-id {p["live"].get("id")}  alte Fehlbilder {len(p["fb_alt"])}')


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
