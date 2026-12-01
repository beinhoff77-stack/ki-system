#!/usr/bin/env python3
"""Einspiel-Paket für Bestands-Berichtigung 4 (13 berichtigte Themen-Aufgaben, inhalte/mathe-profi/bestand-berichtigung-4/vorschlag.json).

FÜNFTE FASSUNG (Gegenprüfung 1307): BB4-03 ist ausgesetzt (AUSGESETZT) – 10 Paare + 2 nur sperren, kein Umhänge-Block für VT1B-170, strenge
Regel „kein Vorgänger in aufgabe_vtest“ für alle; Kennung und Platz von BB4-03 bleiben reserviert (abbildung.json, Feld ausgesetzt).
Die Abschnitte unten zu BB4-03/VT1B-170 beschreiben die vierte Fassung.

Aufruf:  python3 -I tools/bestand_berichtigung4_sql.py [--ohne-kennnummern]        -> Übersicht (BB4-… -> endgültige Kennung, Platz, Vorrat alt = neu, Zählungen)
         python3 -I tools/bestand_berichtigung4_sql.py --kennnummern-sql [--schreiben]
                                                                                  -> kennnummern_lesen.sql nach stdout bzw. in den Ordner (nur SELECT; geht
                                                                                     OHNE Kennnummern – sie wird ja gebraucht, um sie zu lesen)
         python3 -I tools/bestand_berichtigung4_sql.py --sql [--probe]               -> Paket nach stdout (nur mit allen 13 Kennnummern)
         python3 -I tools/bestand_berichtigung4_sql.py --pakete                      -> schreibt tools/tests/aus/bestand_berichtigung4_{probe,einspielen}.sql,
                                                                                     abbildung.json und kennnummern_lesen.sql, druckt Größe/md5
         python3 -I tools/bestand_berichtigung4_sql.py --pakete --pruefen            -> schreibt nichts; Rückgabe 1, wenn die Dateien nicht dem Stand entsprechen

KENNNUMMERN ZUERST: Solange in inhalte/mathe-profi/bestand-berichtigung-4/kennnummern.json eine Kennnummer fehlt, bricht --sql/--pakete ab. Es gibt
KEINE Paket-Dateien ohne Kennnummern (anders als BB3 Teil 1). Der Schalter --ohne-kennnummern gilt nur für die Übersicht und den Test (Paket im Speicher;
das Einspiel-Paket verweigert dann die Arbeit, solange nicht bb4.ohne_kennnummern = 'ja' gesetzt ist). Ablauf: kennnummern_lesen.sql an der echten
Datenbank, Nummern in kennnummern.json, bauen.py, dann --pakete.

NICHT AUSFÜHREN ohne den ausdrücklichen Satz des Nutzers. Das Paket ändert nichts an App-Code, Kinder-Lernständen oder Quelldateien.
Gleiches Verfahren wie Bestands-Berichtigung 3 (Teil 1): tools/bestand_berichtigung3_sql.py und tools/bestand_berichtigung1_sql.py werden NUR importiert (nicht
geändert). Das Paket ist das BB3-Paket (B3.paket: Inhaltsprobe, Kennnummer-Probe, alle oder keins, Zählprüfungen, Vorbedingung VTEST-S, Vorgänger nicht in
schule.aufgabe_vtest) mit dem Namen BB4. Hier kommt dazu:
  * Kennungen und Plätze setzen die Vergabe von BB1, BB2 und BB3 fort (frei gegenüber Runden, BB1–BB3, vtest-Ordnern und allen „r“ der übrigen Pakete).
  * Vorrat (Pool) der neuen Aufgabe = Vorrat der alten, je Paar geprüft (BB4-03 ist die einzige reguläre Test-Aufgabe ihrer Etappe: bleibt „test“).
    Das Paket prüft zusätzlich (aus BB1), dass die Zahl freigegebener Aufgaben je Einheit/Lernkarte/Vorrat und die Lernkarten-Regeln gleich bleiben.
  * Einzige Ausnahme von „kein Vorgänger in schule.aufgabe_vtest“ (Entscheidung des Nutzers): BB4-03. VT1B-170 (aufgabe_id 52098, VTEST-W3, live) hat
    ersetzt_test = Vorgänger von BB4-03; das Paket prüft die Zeile und hängt ersetzt_test auf die neue Aufgabe um (genau 1 Zeile; Fingerabdruck über
    aufgabe_vtest ohne diese Zeile; Schreibprüfung 1 Zeile). Alle anderen Paare: strenge BB3-Regel.
  * BB4-10: neue Lösung ohne Toleranz (Wert gleich); die Erkennung der alten Aufgabe nutzt die alte Lösung (mit Toleranz), die neue wird mit ihrer Lösung geprüft.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import bestand_berichtigung1_sql as B1  # noqa: E402
import bestand_berichtigung3_sql as B3  # noqa: E402
import regelbezug_sql as R  # noqa: E402

BB = WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-4'
AUS = WURZEL / 'tools/tests/aus'
STAND = '2026-12-01'
PRAEFIX_THEMEN = {'gleichungen.ungleichungen': 'A4', 'zahlen.intervalle': 'A4', 'funktionen.grundbegriffe': 'F1'}
N_PAARE = 11                               # Paare in vorschlag.json; dazu 2 nur-Sperren-Fälle (BB4-11, BB4-12; zweite Fassung nach der Blindlösung)
RESERVIERT = []                            # von daten() gefüllt: Kennung/Einheit/Platz der ausgesetzten Paare
AUSGESETZT = ('BB4-03',)                   # fünfte Fassung (Gegenprüfung 1307): Test-Aufgabe nicht anspruchsvoll genug – kommt in das Paket BBT1;
                                           # damit entfällt auch der Umhänge-Block für VT1B-170. Kennung und Platz von BB4-03 bleiben ungenutzt.
N_SPERREN = 2
FRUEHER = (B1.BB, B3.BB2, B3.BB)          # abbildung.json von BB1, BB2, BB3
# Einzige Ausnahme von „kein Vorgänger in schule.aufgabe_vtest“ (Entscheidung des Nutzers 01.12.): VTEST-W3 ist live, VT1B-170 (aufgabe_id 52098) hat
# ersetzt_test = Vorgänger von BB4-03 (16393). Das Paket hängt diesen einen Verweis auf die neue berichtigte Test-Aufgabe um; sonst bleibt aufgabe_vtest unverändert.
VT = {'bb': 'BB4-03', 'kennung': 'VT1B-170', 'aufgabe_id': 52098}


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def fremde_kennungen():
    """Kennungen, die schon vergeben sind: Runden (Repo), BB1, BB2, BB3, vtest-Ordner."""
    k = B3.fremde_kennungen()
    k |= {a['kennung_neu'] for a in json.loads((B3.BB / 'abbildung.json').read_text(encoding='utf-8'))['aufgaben']}
    return k


def fremde_plaetze():
    """(Einheit, Platz) von BB1–BB3 und Plätze („r“) aller übrigen Pakete in tools/tests/aus (ohne die eigenen)."""
    ep = set()
    for p in FRUEHER:
        ep |= {(a['einheit_id'], a['platz_neu']) for a in json.loads((p / 'abbildung.json').read_text(encoding='utf-8'))['aufgaben']}
    nur_r = set()
    for p in sorted(AUS.glob('*.sql')):
        if p.name.startswith('bestand_berichtigung4_'): continue
        nur_r |= {int(x) for x in re.findall(r'"r": (\d+)', p.read_text(encoding='utf-8'))}
    return ep, nur_r


def daten(ohne_kennnummern=False, live_ids=None):
    """Paare wie B1.daten; Kennung/Platz im Anschluss an BB1–BB3; live = Gegenprobe; erwarteter Stand der alten Aufgabe.
    live_ids (nur Test): {bb: id} ersetzt die Kennnummern aus vorschlag.json."""
    alt_bb, alt_tp = B1.BB, dict(B1.THEMEN_PRAEFIX)
    try:
        B1.BB = BB
        B1.THEMEN_PRAEFIX.update(PRAEFIX_THEMEN)
        paare = B1.daten()
    finally:
        B1.BB = alt_bb
        B1.THEMEN_PRAEFIX.clear(); B1.THEMEN_PRAEFIX.update(alt_tp)
    assert len(paare) == N_PAARE, len(paare)
    vs = {v['kennung']: v for v in json.loads((BB / 'vorschlag.json').read_text(encoding='utf-8'))['aufgaben']}
    ab = [a for p in FRUEHER for a in json.loads((p / 'abbildung.json').read_text(encoding='utf-8'))['aufgaben']]
    plan = json.loads((WURZEL / 'inhalte/plan/rollend-einheiten.json').read_text(encoding='utf-8'))['einheiten']
    belegt = fremde_kennungen()
    nummer = {}
    for k in belegt:
        m = re.match(r'^([A-Z0-9]+)-V(\d+)$', k)
        if m: nummer[m.group(1)] = max(nummer.get(m.group(1), 0), int(m.group(2)))
    ep, nur_r = fremde_plaetze()
    aus_, _ = R.eingespielt()
    platz = {}
    for a in ab: platz[a['einheit_id']] = max(platz.get(a['einheit_id'], 0), a['platz_neu'])
    fehlt = []
    for p in paare:
        v = vs[p['bb']]
        assert p['alt_kennung'] is None, (p['bb'], 'nur Themen-Aufgaben')
        praefix = p['kennung'].split('-V')[0]
        nummer[praefix] = nummer.get(praefix, 0) + 1
        p['kennung'] = f'{praefix}-V{nummer[praefix]:03d}'
        assert p['kennung'] not in belegt; belegt.add(p['kennung'])
        e = p['e']
        platz[e] = max(platz.get(e, 0), plan[p['thema']]['max_r'] + B1.BLOCK) + 1
        while platz[e] in nur_r or (e, platz[e]) in ep or (e, platz[e]) in aus_: platz[e] += 1
        p['nr'] = p['row']['r'] = platz[e]
        live = dict(v['ersetzt']['live'])
        if live_ids is not None: live['id'] = live_ids.get(p['bb'])
        if live.get('id') is None:
            if p['bb'] not in AUSGESETZT: fehlt.append(p['bb'])
            live.pop('id', None)
        p['live'] = live
        p['gruppe'] = v['gruppe']
        arow = json.loads((WURZEL / p['datei']).read_text(encoding='utf-8'))['aufgaben'][p['alt_idx']]
        p['soll_alt'] = {'tipp': arow.get('h'), 'loesungsweg': arow.get('w')}
        p['fb_alt'] = []                                                   # Themen-Aufgaben: keine Fehlbilder geschrieben
        assert live['einheit_id'] == e and live['stufe'] == p['s'] and live['pool'] == p['pool'] and live['antworttyp'] == p['y'], p['bb']
        assert p['row']['p'] == p['pool'] == arow['p'] == v['pool_alt'] == v['pool_neu'], (p['bb'], 'Vorrat alt ≠ neu')
        assert p['row'].get('t') == live.get('teilfaehigkeit'), (p['bb'], 'Teilfähigkeit neu ≠ alt')
        assert p['ao'] == arow['o'], p['bb']
    if fehlt and not ohne_kennnummern:
        raise SystemExit(f'BB4: {len(fehlt)} von {len(paare)} Kennnummern fehlen ({", ".join(fehlt[:5])}{" …" if len(fehlt) > 5 else ""}). Erst mit '
                         'inhalte/mathe-profi/bestand-berichtigung-4/kennnummern_lesen.sql an der echten Datenbank lesen, in kennnummern.json eintragen und '
                         'bauen.py laufen lassen. (Die Lese-Datei schreibt: --kennnummern-sql --schreiben.)')
    if not fehlt:
        ks = [p['live']['id'] for p in paare if p['bb'] not in AUSGESETZT]
        assert len(set(ks)) == len(ks), 'Kennnummer doppelt'
    RESERVIERT[:] = [{'bb': p['bb'], 'kennung_neu': p['kennung'], 'einheit_id': p['e'], 'platz_neu': p['nr']} for p in paare if p['bb'] in AUSGESETZT]
    return [p for p in paare if p['bb'] not in AUSGESETZT]


def sperren_daten(ohne_kennnummern=False, live_ids=None):
    """Die nur-Sperren-Fälle (vorschlag.json, nur_sperren): Erkennung über den Inhalt, Gegenprobe, Kennnummer."""
    vs = json.loads((BB / 'vorschlag.json').read_text(encoding='utf-8'))['nur_sperren']
    assert len(vs) == N_SPERREN, len(vs)
    out, fehlt = [], []
    for v in vs:
        er = v['ersetzt']
        arow = json.loads((WURZEL / er['datei']).read_text(encoding='utf-8'))['aufgaben'][er['index_in_datei']]
        assert arow['f'] == er['alte_frage_json'] and arow['o'] == er['alte_loesung'] and arow['p'] == v['pool'], v['kennung']
        assert v['vorrat']['karte_vorher'] == v['vorrat']['karte_nachher'], (v['kennung'], 'Vorrat trägt das Sperren nicht')
        live = dict(er['live'])
        if live_ids is not None: live['id'] = live_ids.get(v['kennung'])
        if live.get('id') is None: fehlt.append(v['kennung']); live.pop('id', None)
        out.append(dict(bb=v['kennung'], e=er['einheit_id'], pool=v['pool'], l=v['lernkarte'], y=arow['y'], af=arow['f'], aa=arow.get('a'), ao=arow['o'],
                        soll_alt=er['soll_alt'], live=live, thema=v['thema'], datei=er['datei'], alt_idx=er['index_in_datei'], vorrat=v['vorrat'], gruppe=v['gruppe']))
    if fehlt and not ohne_kennnummern:
        raise SystemExit(f'BB4: Kennnummern fehlen ({", ".join(fehlt)}) – erst eintragen.')
    return out


def sperren_sql(sp):
    """Eigener Block VOR dem Paar-Block (gleiche Transaktion): nur SPERREN ohne Ersatz, mit Vorratsprüfung. Der Probelauf rollt ihn mit zurück
    (der Paar-Block endet dort mit einer Ausnahme)."""
    werte = ',\n'.join(f"    ({B1.q(x['bb'])}, {x['live'].get('id', 'null')}::bigint, {x['e']}, {B1.q(x['pool'])}, {B1.q(x['l'])}, {B1.q(x['y'])}, {B1.j(x['af'])}, "
                        f"{B1.jn(x['aa'])}, {B1.j(x['ao'])}, {B1.j(x['soll_alt'])}, {B1.j({k: v for k, v in x['live'].items() if k != 'id'})})" for x in sp)
    return f"""-- NUR SPERREN ohne Ersatz ({len(sp)} Aufgaben: {', '.join(x['bb'] for x in sp)}; Entscheidung nach der Blindlösung). Eigener Block vor dem Paar-Block, gleiche Transaktion.
-- Je Aufgabe: Erkennung über den Inhalt (genau 1), Kennnummer gleich, Tipp/Lösungsweg wie erwartet, keine Fehlbilder, Gegenprobe Einheit/Stufe/Vorrat/Antworttyp/
-- Teilfähigkeit, nicht in schule.aufgabe_vtest; offener Verweis (Mischkarte, laufende Testsitzung, falscher 1. Anlauf ohne Folgeversuch) = Abbruch (alle oder keins).
-- VORRAT: Lernkarten-Regeln (karte_ziel, karte_typen_noetig, karte_schwer_noetig, karte_anwenden_noetig) vorher = nachher, Übungen je Etappe genau um 1 weniger;
-- Einheitszeile nach dem Statuswechsel gleich; alle übrigen Zeilen von aufgabe, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest unverändert. Schon gesperrt = fertig.
do $bb4s$
declare z record; a schule.aufgabe; fehler text[] := '{{}}'; gef text[]; d text; cnt bigint; n_sp int := 0; n_fertig int := 0; kk record; wert text; trg text; fn text;
  v_vor jsonb; v_nach jsonb; fp_vor text[]; fp_nach text[]; tr record;
begin
  create temp table bb4s_p on commit drop as select x.*, null::bigint alt_id, null::text zustand from (values
{werte}
  ) x(bb, kn, e, pool, l, y, af, aa, ao, soll, live);
  for z in select * from bb4s_p order by bb collate "C" loop
    select count(*), min(x.id) into cnt, d from schule.aufgabe x where x.einheit_id = z.e and x.pool is not distinct from z.pool and x.variante_gruppe is not distinct from z.l
       and x.antworttyp is not distinct from z.y and x.frage is not distinct from z.af and x.antworten is not distinct from z.aa and x.loesung is not distinct from z.ao;
    if cnt <> 1 then fehler := fehler || format('%s: alte Aufgabe %s-mal über den Inhalt gefunden (erwartet 1)', z.bb, cnt); continue; end if;
    select * into a from schule.aufgabe where id = d::bigint;
    if z.kn is not null and a.id <> z.kn then fehler := fehler || format('%s: über den Inhalt erkannt %s, Kennnummer %s', z.bb, a.id, z.kn); continue; end if;
    d := concat_ws(', ', case when a.tipp is distinct from z.soll->>'tipp' then 'Tipp' end, case when a.loesungsweg is distinct from z.soll->>'loesungsweg' then 'Lösungsweg' end,
      case when exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = a.id) then 'Fehlbilder' end,
      case when exists (select 1 from jsonb_each_text(z.live) g where (to_jsonb(a)->>g.key) is distinct from g.value) then 'Gegenprobe ' || z.live::text end,
      case when exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id or k.ersetzt_test = a.id) then 'steht in schule.aufgabe_vtest' end,
      case when (select status from schule.einheit where id = z.e) is distinct from 'freigegeben' then 'Einheit nicht freigegeben' end);
    if d <> '' then fehler := fehler || format('%s: alte Aufgabe %s nicht im erwarteten Stand: %s', z.bb, a.id, d); continue; end if;
    update bb4s_p set alt_id = a.id, zustand = case when a.freigegeben then 'neu' else 'fertig' end where bb = z.bb;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH (nur sperren), alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  select count(*) into n_fertig from bb4s_p where zustand = 'fertig';
  perform 1 from schule.einheit where id in (select e from bb4s_p where zustand = 'neu') order by id for no key update;
  for z in select * from bb4s_p where zustand = 'neu' order by bb collate "C" loop
{B1.VERWEIS('z')}
    if array_length(gef, 1) > 0 then fehler := fehler || format('%s (Aufgabe %s): %s', z.bb, z.alt_id, array_to_string(gef, ', ')); end if;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH (nur sperren), alles zurückgerollt: offener Verweis – alle oder keins. Lernpause abwarten. Betroffen: %', array_to_string(fehler, ' | '); end if;
  create temp table bb4s_v on commit drop as select distinct e, l, pool, null::text karte_vor, null::text karte_nach, null::bigint frei_vor, null::bigint frei_nach,
    (select count(*) from bb4s_p y where y.e = x.e and y.l = x.l and y.pool = x.pool and y.zustand = 'neu') n from bb4s_p x where zustand = 'neu';
  for kk in select * from bb4s_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    update bb4s_v set karte_vor = wert, frei_vor = (select count(*) from schule.aufgabe x where x.einheit_id = kk.e and x.pool = kk.pool and x.variante_gruppe = kk.l and x.freigegeben)
     where e = kk.e and l = kk.l and pool = kk.pool;
  end loop;
  fp_vor := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bb4s_p)),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x)];
  create temp table bb4s_a on commit drop as select x.id, to_jsonb(x) - 'freigegeben' vor from schule.aufgabe x where x.id in (select alt_id from bb4s_p where zustand = 'neu');
  for tr in select distinct e from bb4s_p where zustand = 'neu' order by e loop
    select to_jsonb(x) into v_vor from schule.einheit x where x.id = tr.e;
    update schule.einheit set status = 'geprueft' where id = tr.e;
    update schule.aufgabe set freigegeben = false where id in (select alt_id from bb4s_p where zustand = 'neu' and e = tr.e) and freigegeben;
    get diagnostics cnt = row_count; n_sp := n_sp + cnt;
    update schule.einheit set status = 'freigegeben' where id = tr.e;
    select to_jsonb(x) into v_nach from schule.einheit x where x.id = tr.e;
    if v_nach is distinct from v_vor then fehler := fehler || format('Einheit %s hat sich durch den Statuswechsel verändert', tr.e); end if;
  end loop;
  if n_sp <> (select count(*) from bb4s_p where zustand = 'neu') then fehler := fehler || format('%s statt %s Aufgaben gesperrt', n_sp, (select count(*) from bb4s_p where zustand = 'neu')); end if;
  if exists (select 1 from bb4s_a x join schule.aufgabe y on y.id = x.id where y.freigegeben or to_jsonb(y) - 'freigegeben' is distinct from x.vor) then
    fehler := fehler || 'eine zu sperrende Aufgabe ist nicht gesperrt oder hat sich in einer anderen Spalte verändert'::text; end if;
  for kk in select * from bb4s_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    update bb4s_v set karte_nach = wert, frei_nach = (select count(*) from schule.aufgabe x where x.einheit_id = kk.e and x.pool = kk.pool and x.variante_gruppe = kk.l and x.freigegeben)
     where e = kk.e and l = kk.l and pool = kk.pool;
  end loop;
  if exists (select 1 from bb4s_v where karte_vor is distinct from karte_nach or frei_nach <> frei_vor - n) then
    fehler := fehler || ('Vorrat trägt das Sperren nicht (Lernkarten-Regeln oder Zahl ändern sich anders als erwartet): ' || (select string_agg(format('Einheit %s/%s/%s: %s -> %s (freigegeben %s -> %s)',
      e, l, pool, karte_vor, karte_nach, frei_vor, frei_nach), ' | ') from bb4s_v where karte_vor is distinct from karte_nach or frei_nach <> frei_vor - n)); end if;
  fp_nach := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bb4s_p)),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x)];
  if fp_vor is distinct from fp_nach then fehler := fehler || 'Fingerabdruck der übrigen Zeilen (aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest) hat sich geändert'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH (nur sperren), alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  create temp table bb4s_bericht on commit drop as select jsonb_build_object('gesperrt', n_sp, 'schon_gesperrt', n_fertig,
    'ids', (select jsonb_object_agg(bb, alt_id order by bb) from bb4s_p), 'einheiten', (select coalesce(jsonb_agg(distinct e), '[]') from bb4s_p where zustand = 'neu'),
    'vorrat', (select coalesce(jsonb_agg(jsonb_build_object('einheit', e, 'lernkarte', l, 'vorrat', pool, 'freigegeben_vorher', frei_vor, 'freigegeben_nachher', frei_nach,
               'lernkarten_regeln', karte_nach) order by e, l), '[]') from bb4s_v)) sb;
end $bb4s$;
"""


def mit_kennnummern(paare):
    return all('id' in p['live'] for p in paare)


def abbildung(paare):
    a = B1.abbildung(paare)
    a['ausgesetzt'] = list(RESERVIERT)     # Kennung und Platz bleiben reserviert (spätere Pakete weichen aus, Plätze stabil)
    a.update(stand=STAND, paket='bestand-berichtigung-4',
             hinweis=a['hinweis'].replace('BB1-', 'BB4-') + ' Kennung und Platz setzen die Vergabe von BB1, BB2 und BB3 fort. vorgaenger_id_live = vom '
                     'Projektleiter an der echten Datenbank gelesene Kennnummer. vorrat = Vorrat der alten UND der neuen Aufgabe.')
    for x, p in zip(a['aufgaben'], paare):
        x['gruppe'] = p['gruppe']
        x['vorgaenger_id_live'] = p['live'].get('id')
        x['vorrat_alt'] = x['vorrat_neu'] = p['pool']
        x['fehlbilder_alt'] = 0
    return a


def ersetze(t, alt, neu, anzahl=1):
    assert t.count(alt) == anzahl, (alt[:80], t.count(alt))
    return t.replace(alt, neu)


def paket(paare, probe=False, sp=None):
    """Das BB3-Paket mit dem Namen BB4 (alle Prüfungen von BB3 Teil 1), davor der Block „nur sperren“ (sp = sperren_daten(); ohne Angabe: aus vorschlag.json
    mit denselben Kennnummern wie die Paare)."""
    if sp is None: sp = sperren_daten(ohne_kennnummern=not mit_kennnummern(paare))
    daten_text = json.dumps(paare, ensure_ascii=False, default=str).lower()
    assert 'bb3' not in daten_text and '$bb4$' not in daten_text          # die Umbenennung trifft nur den Paket-Rahmen, nie Aufgabendaten
    t = B3.paket(paare, probe)
    # Alle Vorgänger sind Themen-Aufgaben (Platz unbekannt, ar = null): ohne Typangabe läse Postgres die Spalte ar als text (BB3 hatte Runden-Plätze)
    t = ersetze(t, '$bbj$::jsonb, null, $bbj${"l": ', '$bbj$::jsonb, null::int, $bbj${"l": ', len(paare))
    t = t.replace('bestand-berichtigung-3/', 'bestand-berichtigung-4/').replace('bestand_berichtigung3_sql.py', 'bestand_berichtigung4_sql.py')
    t = t.replace('BB3', 'BB4').replace('bb3', 'bb4')                        # Paket-Rahmen: Meldungen, temporäre Tabellen, Schalter bb4.ohne_kennnummern
    t = ersetze(t, '-- Bestands-Berichtigung 3, Teil 1 (', '-- Bestands-Berichtigung 4 (')
    t = ersetze(t, 'statement_timeout 170 s (12 Einheiten,\n-- 60 Paare, Fingerabdruck über die ganzen Tabellen; der Live-Probelauf lief unter 120 s, 170 s lässt Reserve)',
                f'statement_timeout 170 s (wie Bestands-Berichtigung 3:\n-- Fingerabdruck über die ganzen Tabellen; dort lief der Live-Probelauf mit 60 Paaren unter 120 s; hier {len(paare)} Paare)')
    t = ersetze(t, 'Gleiches Verfahren wie Bestands-Berichtigung 1/2 (tools/bestand_berichtigung4_sql.py)',
                'Gleiches Verfahren wie Bestands-Berichtigung 1 bis 3 (tools/bestand_berichtigung4_sql.py; Paket von tools/bestand_berichtigung3_sql.py übernommen)')
    if VT['bb'] in {p['bb'] for p in paare}: t = vtest_umhaengen(t)
    vor = ('-- VORRAT: Jede neue Aufgabe kommt in denselben Vorrat wie die alte (Pool alt = Pool neu, auch „test“); das Paket prüft, dass die Zahl freigegebener\n'
           '-- Aufgaben je Einheit/Lernkarte/Vorrat gleich bleibt – die einzige reguläre Test-Aufgabe einer Etappe wird so durch ihre berichtigte Fassung ersetzt.\n'
           '-- VORAUSSETZUNG:')
    t = ersetze(t, '-- VORAUSSETZUNG:', vor)
    t = nur_sperren(t, sp)
    assert 'BB3' not in t and 'bb3' not in t and 'BB1' not in t and 'bb1' not in t and t.count('$bb4$') == 2 and 'Teil 1' not in t
    return t


def vtest_umhaengen(t):
    """Ausnahme für genau ein Paar (VT): Verweis VT1B-170.ersetzt_test erlaubt, geprüft und auf die neue Aufgabe umgehängt; alle anderen Paare streng."""
    bb, kg, vid = VT['bb'], VT['kennung'], VT['aufgabe_id']
    t = ersetze(t, "-- Keiner der Vorgänger darf in schule.aufgabe_vtest stehen (aufgabe_id oder ersetzt_test); aufgabe_vtest ist im Fingerabdruck (unverändert) und in der Schreibprüfung.",
                f"-- Kein Vorgänger darf in schule.aufgabe_vtest stehen (aufgabe_id oder ersetzt_test) – mit GENAU EINER Ausnahme (Entscheidung des Nutzers): {bb}. Die Zeile\n"
                f"-- {kg} (aufgabe_id {vid}) muss vorher ersetzt_test = alter Vorgänger von {bb} haben; das Paket setzt ersetzt_test auf die neue berichtigte Aufgabe\n"
                f"-- (genau 1 Zeile, sonst nichts in aufgabe_vtest; die neue Aufgabe selbst kommt nicht in aufgabe_vtest). Fingerabdruck über aufgabe_vtest ohne diese Zeile,\n"
                f"-- die Zeile selbst Spalte für Spalte (nur ersetzt_test anders); Schreibprüfung erwartet in aufgabe_vtest genau diese 1 Zeile (zweiter Lauf: 0).")
    t = ersetze(t, "-- (3) in KEINER Tabelle des Schemas schule steht eine von dieser Transaktion geschriebene Zeile (xmin) außer aufgabe (neu + gesperrt), aufgabe_regel, aufgabe_fehlbild, einheit;",
                f"-- (3) in KEINER Tabelle des Schemas schule steht eine von dieser Transaktion geschriebene Zeile (xmin) außer aufgabe (neu + gesperrt), aufgabe_regel, aufgabe_fehlbild, einheit\n"
                f"--     und der einen Zeile {kg} in aufgabe_vtest;")
    t = ersetze(t, 'declare n_soll_regel int;', 'declare vt_vor jsonb; vt_nach jsonb; n_vt int := 0; zv record; n_soll_regel int;')
    t = ersetze(t, "      if exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = alt.id or k.ersetzt_test = alt.id) then\n",
                f"      if exists (select 1 from schule.aufgabe_vtest k where (k.aufgabe_id = alt.id or k.ersetzt_test = alt.id)\n"
                f"                   and not (z.bb = '{bb}' and k.kennung = '{kg}' and k.aufgabe_id = {vid} and k.ersetzt_test = alt.id)) then   -- einzige erlaubte Ausnahme\n")
    pruef = (f"  -- 1c. VTEST-Verweis (nur {bb}): {kg} (aufgabe_id {vid}) muss genau einmal da sein; ersetzt_test = alte Aufgabe (Zustand neu) bzw. = neue Aufgabe (fertig)\n"
             f"  select to_jsonb(k) into vt_vor from schule.aufgabe_vtest k where k.kennung = '{kg}';\n"
             f"  select * into zv from bb4_p where bb = '{bb}';\n"
             f"  if vt_vor is null or (vt_vor->>'aufgabe_id')::bigint is distinct from {vid}\n"
             f"     or (select count(*) from schule.aufgabe_vtest k where k.kennung = '{kg}' or k.aufgabe_id = {vid}) <> 1 then\n"
             f"    fehler := fehler || format('{bb}: Zeile {kg} (aufgabe_id {vid}) in schule.aufgabe_vtest nicht genau einmal wie erwartet (gefunden %s)', coalesce(vt_vor::text, 'keine'));\n"
             f"  elsif zv.zustand = 'neu' and (vt_vor->>'ersetzt_test')::bigint is distinct from zv.alt_id then\n"
             f"    fehler := fehler || format('{bb}: {kg}.ersetzt_test ist %s, erwartet die alte Aufgabe %s', vt_vor->>'ersetzt_test', zv.alt_id);\n"
             f"  elsif zv.zustand = 'fertig' and (vt_vor->>'ersetzt_test')::bigint is distinct from zv.neu_id then\n"
             f"    fehler := fehler || format('{bb}: schon berichtigt, aber {kg}.ersetzt_test ist %s statt der neuen Aufgabe %s', vt_vor->>'ersetzt_test', zv.neu_id);\n"
             f"  elsif zv.zustand = 'fertig' and exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = zv.neu_id or k.aufgabe_id = zv.alt_id or k.ersetzt_test = zv.alt_id) then\n"
             f"    fehler := fehler || format('{bb}: neue (%s) oder alte (%s) Aufgabe steht zusätzlich in schule.aufgabe_vtest', zv.neu_id, zv.alt_id);\n"
             f"  end if;\n")
    anker = "  -- 1b. Einheitszeilen der zu ändernden Paare sperren"
    t = ersetze(t, "  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;\n" + anker,
                pruef + "  if array_length(fehler, 1) > 0 then raise exception 'BB4 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;\n" + anker)
    t = ersetze(t, "(select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x)];",
                f"(select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x where x.kennung is distinct from '{kg}')];", 2)
    um = (f"  -- 5b. VTEST-Verweis umhängen (nur {bb}, nur wenn eben berichtigt): {kg}.ersetzt_test alte -> neue Aufgabe, genau 1 Zeile, sonst Spalte für Spalte gleich\n"
          f"  select * into zv from bb4_p where bb = '{bb}';\n"
          f"  if zv.zustand = 'neu' then\n"
          f"    update schule.aufgabe_vtest set ersetzt_test = zv.neu_id where kennung = '{kg}' and aufgabe_id = {vid} and ersetzt_test = zv.alt_id;\n"
          f"    get diagnostics n_vt = row_count;\n"
          f"    select to_jsonb(k) into vt_nach from schule.aufgabe_vtest k where k.kennung = '{kg}';\n"
          f"    if n_vt <> 1 or (vt_nach - 'ersetzt_test') is distinct from (vt_vor - 'ersetzt_test') or (vt_nach->>'ersetzt_test')::bigint is distinct from zv.neu_id then\n"
          f"      fehler := fehler || format('{bb}: {kg} nicht wie erwartet umgehängt (%s Zeilen; vorher %s, nachher %s)', n_vt, vt_vor::text, coalesce(vt_nach::text, 'keine')); end if;\n"
          f"    if exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = zv.neu_id or k.aufgabe_id = zv.alt_id or k.ersetzt_test = zv.alt_id) then\n"
          f"      fehler := fehler || format('{bb}: nach dem Umhängen steht die neue (%s) oder alte (%s) Aufgabe noch in schule.aufgabe_vtest', zv.neu_id, zv.alt_id); end if;\n"
          f"  end if;\n")
    t = ersetze(t, "  update bb4_a set nach = (select to_jsonb(x) - 'freigegeben' from schule.aufgabe x where x.id = bb4_a.id);\n",
                um + "  update bb4_a set nach = (select to_jsonb(x) - 'freigegeben' from schule.aufgabe x where x.id = bb4_a.id);\n")
    t = ersetze(t, "'einheit', (select count(*) from bb4_e));", "'einheit', (select count(*) from bb4_e), 'aufgabe_vtest', n_vt);")
    t = ersetze(t, "    'kennnummern_geprueft', ",
                f"    'vtest_umgehaengt', n_vt, 'vt1b_170_ersetzt_test', jsonb_build_object('vorher', vt_vor->'ersetzt_test', 'nachher', "
                f"(select to_jsonb(k.ersetzt_test) from schule.aufgabe_vtest k where k.kennung = '{kg}')),\n    'kennnummern_geprueft', ")
    return t


def nur_sperren(t, sp):
    """Block „nur sperren“ vor den Paar-Block; Schreibprüfung und Bericht des Paar-Blocks kennen die gesperrten Zeilen."""
    t = ersetze(t, '\ndo $bb4$\n', '\n' + sperren_sql(sp) + 'do $bb4$\n')
    t = ersetze(t, "erw := jsonb_build_object('aufgabe', n_neu_ges * 2,", "erw := jsonb_build_object('aufgabe', n_neu_ges * 2 + (select (x.sb->>'gesperrt')::int from bb4s_bericht x),")
    if 'vtest_umgehaengt' in t:
        t = ersetze(t, "'einheit', (select count(*) from bb4_e), 'aufgabe_vtest', n_vt);",
                    "'einheit', (select count(*) from (select id from bb4_e union select jsonb_array_elements_text(x.sb->'einheiten')::bigint from bb4s_bericht x) u), 'aufgabe_vtest', n_vt);")
        t = ersetze(t, "    'vtest_umgehaengt', n_vt,", "    'nur_sperren', (select x.sb from bb4s_bericht x), 'vtest_umgehaengt', n_vt,")
    else:
        t = ersetze(t, "'einheit', (select count(*) from bb4_e));",
                    "'einheit', (select count(*) from (select id from bb4_e union select jsonb_array_elements_text(x.sb->'einheiten')::bigint from bb4s_bericht x) u));")
        t = ersetze(t, "    'kennnummern_geprueft', ", "    'nur_sperren', (select x.sb from bb4s_bericht x),\n    'kennnummern_geprueft', ")
    t = ersetze(t, '-- VORRAT: Jede neue Aufgabe', f'-- NUR SPERREN (ohne Ersatz, eigener Block vor dem Paar-Block): {", ".join(x["bb"] for x in sp)}; Bericht unter „nur_sperren“.\n-- VORRAT: Jede neue Aufgabe')
    return t


def kennnummern_sql(paare, sp=None):
    """Nur lesend: je Paar die über den Inhalt erkannte alte Aufgabe (Kennnummer), ob Tipp und Lösungsweg dem erwarteten Stand entsprechen, ob sie
    Fehlbilder hat (erwartet keine), ihr Vorrat und ob sie in schule.aufgabe_vtest steht (erwartet nein, sonst bricht das Paket für dieses Paar ab)."""
    if sp is None: sp = sperren_daten(ohne_kennnummern=True)
    werte = ',\n'.join(f"  ({B1.q(p['bb'])}, {p['e']}, {B1.q(p['pool'])}, {B1.q(p['l'])}, {B1.q(p['y'])}, {B1.j(p['af'])}, {B1.jn(p['aa'])}, {B1.j(p['ao'])}, "
                       f"{B1.j(p['soll_alt'])})" for p in sorted(paare + sp, key=lambda x: x['bb']))
    return f"""-- Bestands-Berichtigung 4: Kennnummern der {len(paare) + len(sp)} Vorgänger ({len(paare)} Paare, {len(sp)} nur sperren: {', '.join(x['bb'] for x in sp)}) an der echten Datenbank LESEN (nur SELECT, schreibt nichts).
-- Erzeugt mit tools/bestand_berichtigung4_sql.py --kennnummern-sql --schreiben. Ergebnis je Paar eine Zeile:
--   treffer = Zahl der Aufgaben mit genau diesem Inhalt (Einheit, Vorrat, Lernkarte, Antworttyp, Frage-JSON, Antworten, Lösung) – erwartet 1;
--   kennnummer = schule.aufgabe.id; freigegeben (erwartet true); tipp_gleich, weg_gleich, fehlbilder_gleich (= keine Fehlbilder; erwartet true);
--   vorrat = Pool der alten Aufgabe (die neue kommt in denselben); in_aufgabe_vtest = die alte Aufgabe steht in schule.aufgabe_vtest (aufgabe_id oder
--   ersetzt_test): erwartet false, NUR bei BB4-03 true (VTEST-W3 live: VT1B-170 ersetzt sie; das Paket hängt diesen Verweis um, Entscheidung des Nutzers);
--   eintrag = Zeile für kennnummern.json.
-- Nur Zeilen mit treffer = 1, freigegeben, allen drei Gleich-Spalten true und in_aufgabe_vtest wie oben eintragen; sonst die Zeile an den Helfer geben.
with p(bb, e, pool, l, y, af, aa, ao, soll) as (values
{werte}
), t as (
  select p.bb, x.id, x.freigegeben, x.pool,
         x.tipp is not distinct from p.soll->>'tipp' as tipp_gleich, x.loesungsweg is not distinct from p.soll->>'loesungsweg' as weg_gleich,
         not exists (select 1 from schule.aufgabe_fehlbild f where f.aufgabe_id = x.id) as fehlbilder_gleich,
         exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) as in_vtest
    from p join schule.aufgabe x on x.einheit_id = p.e and x.pool is not distinct from p.pool and x.variante_gruppe is not distinct from p.l
     and x.antworttyp is not distinct from p.y and x.frage is not distinct from p.af and x.antworten is not distinct from p.aa and x.loesung is not distinct from p.ao
)
select p.bb, count(t.id) as treffer, min(t.id) as kennnummer, bool_and(t.freigegeben) as freigegeben, bool_and(t.tipp_gleich) as tipp_gleich,
       bool_and(t.weg_gleich) as weg_gleich, bool_and(t.fehlbilder_gleich) as fehlbilder_gleich, min(p.pool) as vorrat, bool_or(t.in_vtest) as in_aufgabe_vtest,
       format('"%s": %s,', p.bb, coalesce(case when count(t.id) = 1 then min(t.id)::text end, 'null')) as eintrag
  from p left join t on t.bb = p.bb group by p.bb order by p.bb collate "C";
"""


def nur_lesend(kn):
    rumpf = re.sub(r'\$bbj\$.*?\$bbj\$', "''", kn.split('\nwith p(')[1], flags=re.S)
    return not re.search(r'\b(insert|update|delete|drop|truncate|alter|create|grant|do|set_config)\b', rumpf, re.I) and rumpf.count(';') == 1


def uebersicht(paare):
    print(f'{len(paare)} Paare (alle Pflicht; Auftragspunkte ' + ', '.join(f'{g}: {sum(p["gruppe"] == g for p in paare)}' for g in '123456') +
          f'); Regeln {sum(1 for p in paare if p["regel"])}, Fehlbilder {sum(len(p["fb"]) for p in paare)}, Einheiten {len({p["e"] for p in paare})}; '
          f'Kennnummern {"eingetragen" if mit_kennnummern(paare) else "FEHLEN"}')
    for x in sperren_daten(ohne_kennnummern=True):
        print(f'{x["bb"]:7} -> NUR SPERREN  Einheit {x["e"]:>3}  Vorrat {x["pool"]:9} {x["l"]:12} {x["datei"].split("/")[-1][:-5]} [{x["alt_idx"]}]  live-id {x["live"].get("id")}  '
              f'Übungen {x["vorrat"]["uebung_vorher"]} -> {x["vorrat"]["uebung_nachher"]}')
    for p in paare:
        print(f'{p["bb"]:7} -> {p["kennung"]:9} Einheit {p["e"]:>3} Platz {p["nr"]:>6}  Vorrat alt {p["pool"]:9} = neu {p["row"]["p"]:9} {p["l"]:12} '
              f'{p["datei"].split("/")[-1][:-5]} [{p["alt_idx"]}]  live-id {p["live"].get("id")}')


def pakete(paare):
    return [('bestand_berichtigung4_probe.sql', paket(paare, True)), ('bestand_berichtigung4_einspielen.sql', paket(paare, False))]


def main():
    if '--kennnummern-sql' in sys.argv:
        kn = kennnummern_sql(daten(ohne_kennnummern=True))
        assert nur_lesend(kn), 'kennnummern_lesen.sql muss nur lesen'
        if '--schreiben' in sys.argv:
            (BB / 'kennnummern_lesen.sql').write_text(kn, encoding='utf-8')
            print(f'| `{(BB / "kennnummern_lesen.sql").relative_to(WURZEL)}` | {len(kn.encode("utf-8"))} | `{md5(kn)}` |')
        else:
            print(kn, end='')
        return
    if '--sql' in sys.argv or '--pakete' in sys.argv:
        paare = daten()                                   # bricht ab, solange eine Kennnummer fehlt
        assert mit_kennnummern(paare)
        if '--sql' in sys.argv:
            print(paket(paare, '--probe' in sys.argv), end=''); return
        out = pakete(paare)
        abb = json.dumps(abbildung(paare), ensure_ascii=False, indent=1) + '\n'
        kn = kennnummern_sql(paare)
        assert nur_lesend(kn), 'kennnummern_lesen.sql muss nur lesen'
        for n, t in out:
            assert len(t.encode('utf-8')) < 1_500_000 and not re.search(r'^\s*\\', t, re.M) and not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I), n
            assert not re.search(r'^\s*(drop|delete|truncate)\s', t, re.M | re.I) and not re.search(r'\b(delete\s+from|drop\s+(table|function|trigger))\s+schule', t, re.I), n
        dateien = [(AUS / n, t) for n, t in out] + [(BB / 'abbildung.json', abb), (BB / 'kennnummern_lesen.sql', kn)]
        if '--pruefen' in sys.argv:
            alt = [str(p.relative_to(WURZEL)) for p, t in dateien if not p.exists() or p.read_text(encoding='utf-8') != t]
            if alt: print('nicht auf dem Stand:', ', '.join(alt), file=sys.stderr); sys.exit(1)
            print('OK'); return
        print('| Datei | Bytes | md5 |\n|---|---|---|')
        for p, t in dateien:
            p.write_text(t, encoding='utf-8')
            print(f'| `{p.relative_to(WURZEL)}` | {len(t.encode("utf-8"))} | `{md5(t)}` |')
        return
    uebersicht(daten('--ohne-kennnummern' in sys.argv))


if __name__ == '__main__':
    main()
