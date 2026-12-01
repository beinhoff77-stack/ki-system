#!/usr/bin/env python3
"""Einspiel-Paket für Bestands-Berichtigung 6 (π-Paket Klasse 9/10 und Grenzfälle; inhalte/mathe-profi/bestand-berichtigung-6/vorschlag.json: 47 Paare,
keine nur-Sperren; 19 Vorgänger sind live schon gesperrt und entfallen, vorschlag.json Feld entfallen).

Aufruf:  python3 -I tools/bestand_berichtigung6_sql.py [--ohne-kennnummern]        -> Übersicht (BB6-… -> endgültige Kennung, Platz, Vorrat alt = neu)
         python3 -I tools/bestand_berichtigung6_sql.py --kennnummern-sql --pruefen  -> die Lese-Abfragen kennnummern_lesen/01–08.sql (Stufe 1, Commit
                                                                                     1f1fdf36, live gelaufen) sind unverändert (md5)
         python3 -I tools/bestand_berichtigung6_sql.py --sql [--probe]               -> Paket nach stdout
         python3 -I tools/bestand_berichtigung6_sql.py --pakete [--pruefen]          -> schreibt/prüft tools/tests/aus/bestand_berichtigung6_{probe,einspielen}.sql
                                                                                     und abbildung.json

NICHT AUSFÜHREN ohne den ausdrücklichen Satz des Nutzers. Ändert nichts an App-Code, Kinder-Lernständen oder Quelldateien.
Verfahren wie BB5 (Paket von tools/bestand_berichtigung3_sql.py unter dem Namen BB6), ohne Block „nur sperren“; kein Vorgänger darf in
schule.aufgabe_vtest stehen. Kennungen und Plätze setzen BB1–BB5 fort; Einheit je Lernkarte (bauen.py::einheit_thema; raum.schraegbilder rotation ->
Teil-Einheit 310); Themen außerhalb von rollend-einheiten.json (funktionen.trig 62, stochastik.mehrstufig 66, zahlen.schranken 91, live gelesen) aus
kennnummern.json, Plätze dort ab 90 001. Art toleranz: Wert gleich, Toleranz neu bzw. gestrichen; Art berichtigt (BB6-46 neue Zahlen, BB6-57 neue Lösung).
Jede neue Fassung hat einen anderen Text (π-Satz bzw. Rundungssatz), daran erkennt das Paket sie.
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

BB = WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-6'
AUS = WURZEL / 'tools/tests/aus'
STAND = '2026-12-02'
# Schema der Runden desselben Themas bzw. der Teil-Einheit; Themen ohne Runden: eigenes Präfix (wie FGB in BB5)
PRAEFIX_THEMEN = {'raum.pyramide_kegel_kugel': 'K9B', 'messen.prisma_zylinder': 'K8', 'raum.schraegbilder_teil2': 'K7', 'trigo.pythagoras': 'K9B',
                  'trigo.rechtwinklig': 'K9B', 'funktionen.trig': 'FTR', 'stochastik.mehrstufig': 'SMS', 'zahlen.schranken': 'ZSC'}
N_PAARE = 47
N_SPERREN = 0
FRUEHER = (B1.BB, B3.BB2, B3.BB, WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-4', WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-5')

def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def fremde_kennungen():
    """Kennungen, die schon vergeben sind: Runden (Repo), BB1, BB2, BB3, vtest-Ordner."""
    k = B3.fremde_kennungen()
    for p in FRUEHER[2:]:
        ab_ = json.loads((p / 'abbildung.json').read_text(encoding='utf-8'))
        k |= {a['kennung_neu'] for a in ab_['aufgaben'] + ab_.get('ausgesetzt', [])}
    return k


def fremde_plaetze():
    """(Einheit, Platz) von BB1–BB3 und Plätze („r“) aller übrigen Pakete in tools/tests/aus (ohne die eigenen)."""
    ep = set()
    for p in FRUEHER:
        ab_ = json.loads((p / 'abbildung.json').read_text(encoding='utf-8'))
        ep |= {(a['einheit_id'], a['platz_neu']) for a in ab_['aufgaben'] + ab_.get('ausgesetzt', [])}
    nur_r = set()
    for p in FRUEHER:                                   # Plätze ausgesetzter Paare früherer Pakete bleiben belegt (BB4 fünfte, BB5 vierte Fassung)
        nur_r |= {a['platz_neu'] for a in json.loads((p / 'abbildung.json').read_text(encoding='utf-8')).get('ausgesetzt', [])}
    for p in sorted(AUS.glob('*.sql')):
        if p.name.startswith('bestand_berichtigung6_'): continue
        nur_r |= {int(x) for x in re.findall(r'"r": (\d+)', p.read_text(encoding='utf-8'))}
    return ep, nur_r


def daten(ohne_kennnummern=False, live_ids=None):
    """Paare wie B1.daten; Kennung/Platz im Anschluss an BB1–BB3; live = Gegenprobe; erwarteter Stand der alten Aufgabe.
    live_ids (nur Test): {bb: id} ersetzt die Kennnummern aus vorschlag.json."""
    alt_bb, alt_tp, alt_lesen = B1.BB, dict(B1.THEMEN_PRAEFIX), B1.lesen
    plan_voll = plan_lesen()

    def lesen_mit_plan(pfad):
        if str(pfad).endswith('rollend-einheiten.json'): return {'einheiten': plan_voll}
        if Path(pfad) == BB / 'vorschlag.json':
            vs = vorschlag_lesen()                           # B1 sucht Einheit, max_r und Schema über v['thema']: hier der Planeintrag der Einheit
            for v in vs['aufgaben']: v['thema'] = v['einheit_thema']
            return vs
        return alt_lesen(pfad)
    try:
        B1.BB = BB
        B1.THEMEN_PRAEFIX.update(PRAEFIX_THEMEN)
        B1.lesen = lesen_mit_plan
        paare = B1.daten()
    finally:
        B1.BB, B1.lesen = alt_bb, alt_lesen
        B1.THEMEN_PRAEFIX.clear(); B1.THEMEN_PRAEFIX.update(alt_tp)
    assert len(paare) == N_PAARE, len(paare)
    vs = {v['kennung']: v for v in vorschlag_lesen()['aufgaben']}
    ab = [a for p in FRUEHER for a in json.loads((p / 'abbildung.json').read_text(encoding='utf-8'))['aufgaben']]
    plan = plan_voll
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
            fehlt.append(p['bb']); live.pop('id', None)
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
        raise SystemExit(f'BB6: {len(fehlt)} von {len(paare)} Kennnummern fehlen ({", ".join(fehlt[:5])}{" …" if len(fehlt) > 5 else ""}). Erst mit '
                         'inhalte/mathe-profi/bestand-berichtigung-6/kennnummern_lesen.sql an der echten Datenbank lesen, in kennnummern.json eintragen und '
                         'bauen.py laufen lassen. (Die Lese-Datei schreibt: --kennnummern-sql --schreiben.)')
    if not fehlt: assert len({p['live']['id'] for p in paare}) == len(paare), 'Kennnummer doppelt'
    return paare


def sperren_daten(ohne_kennnummern=False, live_ids=None):
    """Die nur-Sperren-Fälle (vorschlag.json, nur_sperren): Erkennung über den Inhalt, Gegenprobe, Kennnummer."""
    vs = vorschlag_lesen()['nur_sperren']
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
        raise SystemExit(f'BB6: Kennnummern fehlen ({", ".join(fehlt)}) – erst eintragen.')
    return out


def sperren_sql(sp):
    """Eigener Block VOR dem Paar-Block (gleiche Transaktion): nur SPERREN ohne Ersatz, mit Vorratsprüfung. Der Probelauf rollt ihn mit zurück
    (der Paar-Block endet dort mit einer Ausnahme)."""
    werte = ',\n'.join(f"    ({B1.q(x['bb'])}, {x['live'].get('id', 'null')}::bigint, {x['e']}, {B1.q(x['pool'])}, {B1.q(x['l'])}, {B1.q(x['y'])}, {B1.j(x['af'])}, "
                        f"{B1.jn(x['aa'])}, {B1.j(x['ao'])}, {B1.j(x['soll_alt'])}, {B1.j({k: v for k, v in x['live'].items() if k != 'id'})})" for x in sp)
    return f"""-- NUR SPERREN ohne Ersatz ({len(sp)} Aufgaben: {', '.join(x['bb'] for x in sp)}; Entscheidung nach der Blindlösung). Eigener Block vor dem Paar-Block, gleiche Transaktion.
-- Je Aufgabe: Erkennung über den Inhalt (genau 1), Kennnummer gleich, Tipp/Lösungsweg wie erwartet, keine Fehlbilder, Gegenprobe Einheit/Stufe/Vorrat/Antworttyp/
-- Teilfähigkeit, nicht in schule.aufgabe_vtest; offener Verweis (Mischkarte, laufende Testsitzung, falscher 1. Anlauf ohne Folgeversuch) = Abbruch (alle oder keins).
-- VORRAT: Lernkarten-Regeln (karte_ziel, karte_typen_noetig, karte_schwer_noetig, karte_anwenden_noetig) vorher = nachher, je Etappe/Vorrat genau um die
-- Zahl der Sperrungen weniger und danach mindestens: Übung 6 (karte_ziel voll), Sicherung 5 (größte Nachtest-Menge), Korrektur 2;
-- Einheitszeile nach dem Statuswechsel gleich; alle übrigen Zeilen von aufgabe, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest unverändert. Schon gesperrt = fertig.
do $bb6s$
declare z record; a schule.aufgabe; fehler text[] := '{{}}'; gef text[]; d text; cnt bigint; n_sp int := 0; n_fertig int := 0; kk record; wert text; trg text; fn text;
  v_vor jsonb; v_nach jsonb; fp_vor text[]; fp_nach text[]; tr record;
begin
  create temp table bb6s_p on commit drop as select x.*, null::bigint alt_id, null::text zustand from (values
{werte}
  ) x(bb, kn, e, pool, l, y, af, aa, ao, soll, live);
  for z in select * from bb6s_p order by bb collate "C" loop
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
    update bb6s_p set alt_id = a.id, zustand = case when a.freigegeben then 'neu' else 'fertig' end where bb = z.bb;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB6 ABBRUCH (nur sperren), alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  select count(*) into n_fertig from bb6s_p where zustand = 'fertig';
  perform 1 from schule.einheit where id in (select e from bb6s_p where zustand = 'neu') order by id for no key update;
  for z in select * from bb6s_p where zustand = 'neu' order by bb collate "C" loop
{B1.VERWEIS('z')}
    if array_length(gef, 1) > 0 then fehler := fehler || format('%s (Aufgabe %s): %s', z.bb, z.alt_id, array_to_string(gef, ', ')); end if;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB6 ABBRUCH (nur sperren), alles zurückgerollt: offener Verweis – alle oder keins. Lernpause abwarten. Betroffen: %', array_to_string(fehler, ' | '); end if;
  create temp table bb6s_v on commit drop as select distinct e, l, pool, null::text karte_vor, null::text karte_nach, null::bigint frei_vor, null::bigint frei_nach,
    (select count(*) from bb6s_p y where y.e = x.e and y.l = x.l and y.pool = x.pool and y.zustand = 'neu') n from bb6s_p x where zustand = 'neu';
  for kk in select * from bb6s_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    update bb6s_v set karte_vor = wert, frei_vor = (select count(*) from schule.aufgabe x where x.einheit_id = kk.e and x.pool = kk.pool and x.variante_gruppe = kk.l and x.freigegeben)
     where e = kk.e and l = kk.l and pool = kk.pool;
  end loop;
  fp_vor := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bb6s_p)),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x)];
  create temp table bb6s_a on commit drop as select x.id, to_jsonb(x) - 'freigegeben' vor from schule.aufgabe x where x.id in (select alt_id from bb6s_p where zustand = 'neu');
  for tr in select distinct e from bb6s_p where zustand = 'neu' order by e loop
    select to_jsonb(x) into v_vor from schule.einheit x where x.id = tr.e;
    update schule.einheit set status = 'geprueft' where id = tr.e;
    update schule.aufgabe set freigegeben = false where id in (select alt_id from bb6s_p where zustand = 'neu' and e = tr.e) and freigegeben;
    get diagnostics cnt = row_count; n_sp := n_sp + cnt;
    update schule.einheit set status = 'freigegeben' where id = tr.e;
    select to_jsonb(x) into v_nach from schule.einheit x where x.id = tr.e;
    if v_nach is distinct from v_vor then fehler := fehler || format('Einheit %s hat sich durch den Statuswechsel verändert', tr.e); end if;
  end loop;
  if n_sp <> (select count(*) from bb6s_p where zustand = 'neu') then fehler := fehler || format('%s statt %s Aufgaben gesperrt', n_sp, (select count(*) from bb6s_p where zustand = 'neu')); end if;
  if exists (select 1 from bb6s_a x join schule.aufgabe y on y.id = x.id where y.freigegeben or to_jsonb(y) - 'freigegeben' is distinct from x.vor) then
    fehler := fehler || 'eine zu sperrende Aufgabe ist nicht gesperrt oder hat sich in einer anderen Spalte verändert'::text; end if;
  for kk in select * from bb6s_v loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;
    update bb6s_v set karte_nach = wert, frei_nach = (select count(*) from schule.aufgabe x where x.einheit_id = kk.e and x.pool = kk.pool and x.variante_gruppe = kk.l and x.freigegeben)
     where e = kk.e and l = kk.l and pool = kk.pool;
  end loop;
  if exists (select 1 from bb6s_v where karte_vor is distinct from karte_nach or frei_nach <> frei_vor - n
               or frei_nach < case pool when 'uebung' then 6 when 'sicherung' then 5 when 'korrektur' then 2 else 0 end) then
    fehler := fehler || ('Vorrat trägt das Sperren nicht (Lernkarten-Regeln oder Zahl ändern sich anders als erwartet): ' || (select string_agg(format('Einheit %s/%s/%s: %s -> %s (freigegeben %s -> %s)',
      e, l, pool, karte_vor, karte_nach, frei_vor, frei_nach), ' | ') from bb6s_v where karte_vor is distinct from karte_nach or frei_nach <> frei_vor - n
      or frei_nach < case pool when 'uebung' then 6 when 'sicherung' then 5 when 'korrektur' then 2 else 0 end)); end if;
  fp_nach := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bb6s_p)),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x)];
  if fp_vor is distinct from fp_nach then fehler := fehler || 'Fingerabdruck der übrigen Zeilen (aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest) hat sich geändert'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB6 ABBRUCH (nur sperren), alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  create temp table bb6s_bericht on commit drop as select jsonb_build_object('gesperrt', n_sp, 'schon_gesperrt', n_fertig,
    'ids', (select jsonb_object_agg(bb, alt_id order by bb) from bb6s_p), 'einheiten', (select coalesce(jsonb_agg(distinct e), '[]') from bb6s_p where zustand = 'neu'),
    'vorrat', (select coalesce(jsonb_agg(jsonb_build_object('einheit', e, 'lernkarte', l, 'vorrat', pool, 'freigegeben_vorher', frei_vor, 'freigegeben_nachher', frei_nach,
               'lernkarten_regeln', karte_nach) order by e, l), '[]') from bb6s_v)) sb;
end $bb6s$;
"""


def vorschlag_lesen():
    """vorschlag.json; fehlende Einheit-ids (Einheiten außerhalb von rollend-einheiten.json) aus kennnummern.json bzw. EINHEITEN_TEST ergänzt."""
    vs = json.loads((BB / 'vorschlag.json').read_text(encoding='utf-8'))
    plan = plan_lesen()
    for v in vs['aufgaben'] + vs['nur_sperren']:
        er = v['ersetzt']
        if er['einheit_id'] is None:
            er['einheit_id'] = er['live']['einheit_id'] = plan[v.get('einheit_thema', v['thema'])].get('id')
    return vs


EINHEITEN_TEST = {}      # nur Test am Nachbau: {thema: id} für Einheiten, deren id in kennnummern.json noch fehlt


def plan_lesen():
    """rollend-einheiten.json, ergänzt um kennnummern.json, Feld einheiten (fehlende Einheit-id bzw. max_r)."""
    plan = json.loads((WURZEL / 'inhalte/plan/rollend-einheiten.json').read_text(encoding='utf-8'))['einheiten']
    for th, e in json.loads((BB / 'kennnummern.json').read_text(encoding='utf-8')).get('einheiten', {}).items():
        plan[th] = {**plan.get(th, {}), **e}
        if plan[th].get('id') is None and th in EINHEITEN_TEST: plan[th]['id'] = EINHEITEN_TEST[th]
    return plan


def einheiten_fehlen():
    return [th for th, e in plan_lesen().items() if th in PRAEFIX_THEMEN and e.get('id') is None]


def mit_kennnummern(paare):
    return all('id' in p['live'] for p in paare)


def abbildung(paare):
    a = B1.abbildung(paare)
    a.update(stand=STAND, paket='bestand-berichtigung-6',
             hinweis=a['hinweis'].replace('BB1-', 'BB6-') + ' Kennung und Platz setzen die Vergabe von BB1 bis BB5 fort. vorgaenger_id_live = vom '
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
    """Das BB3-Paket mit dem Namen BB6 (alle Prüfungen von BB3 Teil 1), davor der Block „nur sperren“ (sp = sperren_daten(); ohne Angabe: aus vorschlag.json
    mit denselben Kennnummern wie die Paare)."""
    if sp is None: sp = sperren_daten(ohne_kennnummern=not mit_kennnummern(paare))
    daten_text = json.dumps(paare, ensure_ascii=False, default=str).lower()
    assert 'bb3' not in daten_text and '$bb6$' not in daten_text          # die Umbenennung trifft nur den Paket-Rahmen, nie Aufgabendaten
    t = B3.paket(paare, probe)
    # Alle Vorgänger sind Themen-Aufgaben (Platz unbekannt, ar = null): ohne Typangabe läse Postgres die Spalte ar als text (BB3 hatte Runden-Plätze)
    t = ersetze(t, '$bbj$::jsonb, null, $bbj${"l": ', '$bbj$::jsonb, null::int, $bbj${"l": ', len(paare))
    t = t.replace('bestand-berichtigung-3/', 'bestand-berichtigung-6/').replace('bestand_berichtigung3_sql.py', 'bestand_berichtigung6_sql.py')
    t = t.replace('BB3', 'BB6').replace('bb3', 'bb6')                        # Paket-Rahmen: Meldungen, temporäre Tabellen, Schalter bb6.ohne_kennnummern
    t = ersetze(t, '-- Bestands-Berichtigung 3, Teil 1 (', '-- Bestands-Berichtigung 6 (')
    t = ersetze(t, 'statement_timeout 170 s (12 Einheiten,\n-- 60 Paare, Fingerabdruck über die ganzen Tabellen; der Live-Probelauf lief unter 120 s, 170 s lässt Reserve)',
                f'statement_timeout 170 s (wie Bestands-Berichtigung 3:\n-- Fingerabdruck über die ganzen Tabellen; dort lief der Live-Probelauf mit 60 Paaren unter 120 s; hier {len(paare)} Paare)')
    t = ersetze(t, 'Gleiches Verfahren wie Bestands-Berichtigung 1/2 (tools/bestand_berichtigung6_sql.py)',
                'Gleiches Verfahren wie Bestands-Berichtigung 1 bis 3 (tools/bestand_berichtigung6_sql.py; Paket von tools/bestand_berichtigung3_sql.py übernommen)')
    vor = ('-- VORRAT: Jede neue Aufgabe kommt in denselben Vorrat wie die alte (Pool alt = Pool neu, auch „test“); das Paket prüft, dass die Zahl freigegebener\n'
           '-- Aufgaben je Einheit/Lernkarte/Vorrat gleich bleibt – die einzige reguläre Test-Aufgabe einer Etappe wird so durch ihre berichtigte Fassung ersetzt.\n'
           '-- VORAUSSETZUNG:')
    t = ersetze(t, '-- VORAUSSETZUNG:', vor)
    if sp: t = nur_sperren(t, sp)
    t = platz_regel(t)
    assert 'BB3' not in t and 'bb3' not in t and 'BB1' not in t and 'bb1' not in t and t.count('$bb6$') == 2 and 'Teil 1' not in t
    return t


PLATZ_ALT = ("        case when exists (select 1 from schule.aufgabe x where x.einheit_id = alt.einheit_id and x.reihenfolge = alt.reihenfolge and x.id <> alt.id) "
             "then 'alter Platz doppelt belegt' end);\n")
PLATZ_NEU = ("        case when exists (select 1 from schule.aufgabe x where x.einheit_id = alt.einheit_id and x.reihenfolge = alt.reihenfolge and x.id <> alt.id\n"
             "          and x.pool is not distinct from alt.pool and x.variante_gruppe is not distinct from alt.variante_gruppe and x.antworttyp is not distinct from alt.antworttyp\n"
             "          and x.frage is not distinct from alt.frage and x.antworten is not distinct from alt.antworten and x.loesung is not distinct from alt.loesung)\n"
             "          then 'alter Platz doppelt belegt mit gleichem Inhalt (Erkennung mehrdeutig)' end);\n")


def platz_regel(t):
    """Platz-Prüfung der alten Aufgabe (BB6, nach dem Live-Probelauf vom 02.12.: Einheit 94, reihenfolge 105 trägt zwei freigegebene Aufgaben – 30544 uebung/sach
    und 30575 test/zylinder_oberflaeche, Altzustand). Der Platz ist bei Themen-Vorgängern kein Erkennungsmerkmal: Erkannt wird über Einheit, Vorrat, Lernkarte,
    Antworttyp, Frage, Antworten und Lösung (genau ein Treffer, sonst Abbruch) und gegengeprüft über die Kennnummer; die App ordnet nach reihenfolge, verweist
    aber über die id (Versuche, Karten, Tests). Ein zweiter Eintrag auf demselben Platz macht die Erkennung nur dann mehrdeutig, wenn er in Vorrat, Lernkarte,
    Antworttyp und Inhalt gleich ist – nur dann Abbruch. Der neue Platz muss weiterhin frei sein (unverändert)."""
    t = ersetze(t, 'ihr Platz darf nicht doppelt belegt sein;', 'ihr Platz darf nicht mit gleichem Vorrat, Lernkarte und Inhalt doppelt belegt sein (BB6);')
    return ersetze(t, PLATZ_ALT, PLATZ_NEU)


def nur_sperren(t, sp):
    """Block „nur sperren“ vor den Paar-Block; Schreibprüfung und Bericht des Paar-Blocks kennen die gesperrten Zeilen."""
    t = ersetze(t, '\ndo $bb6$\n', '\n' + sperren_sql(sp) + 'do $bb6$\n')
    t = ersetze(t, "erw := jsonb_build_object('aufgabe', n_neu_ges * 2,", "erw := jsonb_build_object('aufgabe', n_neu_ges * 2 + (select (x.sb->>'gesperrt')::int from bb6s_bericht x),")
    t = ersetze(t, "'einheit', (select count(*) from bb6_e));",
                "'einheit', (select count(*) from (select id from bb6_e union select jsonb_array_elements_text(x.sb->'einheiten')::bigint from bb6s_bericht x) u));")
    t = ersetze(t, "    'kennnummern_geprueft', ", "    'nur_sperren', (select x.sb from bb6s_bericht x),\n    'kennnummern_geprueft', ")
    t = ersetze(t, '-- VORRAT: Jede neue Aufgabe', f'-- NUR SPERREN (ohne Ersatz, eigener Block vor dem Paar-Block): {", ".join(x["bb"] for x in sp)}; Bericht unter „nur_sperren“.\n-- VORRAT: Jede neue Aufgabe')
    return t


KN_DIR = BB / 'kennnummern_lesen'
KN_MD5 = {'01.sql': '710c53c762b256915e65ad7455bf5dae', '02.sql': 'd060795589aa0b5ee06b4c5de0f6cd1c', '03.sql': '612fb70672f241a2ebae050feb306080',
          '04.sql': '30f349843e619bb3914374211c4ed954', '05.sql': '21f56bd687f25482d7bc85afc6ae3682', '06.sql': 'd3c3013c6c620b70f0b2575127847228',
          '07.sql': '30d8a9c26006eadec523d308b4dd71fd', '08.sql': 'edf050a063dbfe674e47b80268534b64'}   # Stufe 1, live gelaufen – nicht neu erzeugen


def kn_pruefen():
    ist = {p.name: md5(p.read_text(encoding='utf-8')) for p in sorted(KN_DIR.glob('*.sql'))}
    return ist == KN_MD5


def nur_lesend(kn):
    rumpf = re.sub(r'\$bbj\$.*?\$bbj\$', "''", kn.split('\nwith p(')[1], flags=re.S)
    return not re.search(r'\b(insert|update|delete|drop|truncate|alter|create|grant|do|set_config)\b', rumpf, re.I) and rumpf.count(';') == 1


def uebersicht(paare):
    import collections
    vs = {v['kennung']: v for v in vorschlag_lesen()['aufgaben']}
    c = collections.Counter(vs[p['bb']]['art'] for p in paare)
    print(f'{len(paare)} Paare ({", ".join(f"{k}: {n}" for k, n in c.items())}) und {N_SPERREN} nur sperren; Fehlbilder {sum(len(p["fb"]) for p in paare)}, '
          f'Einheiten {len({p["e"] for p in paare})}; Kennnummern {"eingetragen" if mit_kennnummern(paare) else "FEHLEN"}; '
          f'Einheit-id fehlt: {", ".join(einheiten_fehlen()) or "keine"}')
    for x in sperren_daten(ohne_kennnummern=True):
        print(f'{x["bb"]:7} -> NUR SPERREN  Einheit {x["e"]!s:>4}  Vorrat {x["pool"]:9} {x["l"]:12} {x["datei"].split("/")[-1][:-5]} [{x["alt_idx"]}]  '
              f'live-id {x["live"].get("id")}  {x["vorrat"]["vorrat"]} {x["vorrat"]["anzahl_vorher"]} -> {x["vorrat"]["anzahl_nachher"]} (mind. {x["vorrat"]["mindest"]})')
    for p in paare:
        print(f'{p["bb"]:7} -> {p["kennung"]:9} {vs[p["bb"]]["art"]:10} Einheit {p["e"]!s:>4} Platz {p["nr"]:>6}  Vorrat alt {p["pool"]:9} = neu {p["row"]["p"]:9} '
              f'{p["l"]:16} {p["datei"].split("/")[-1][:-5]} [{p["alt_idx"]}]  live-id {p["live"].get("id")}')


def pakete(paare):
    return [('bestand_berichtigung6_probe.sql', paket(paare, True)), ('bestand_berichtigung6_einspielen.sql', paket(paare, False))]


def schreiben(dateien, pruefen):
    if pruefen:
        alt = [str(p.relative_to(WURZEL)) for p, t in dateien if not p.exists() or p.read_text(encoding='utf-8') != t]
        if not kn_pruefen(): alt.append('kennnummern_lesen/ (md5 ≠ Stufe 1)')
        if alt: print('nicht auf dem Stand:', ', '.join(alt), file=sys.stderr); sys.exit(1)
        print('OK'); return
    print('| Datei | Bytes | md5 |\n|---|---|---|')
    for p, t in dateien:
        p.write_text(t, encoding='utf-8')
        print(f'| `{p.relative_to(WURZEL)}` | {len(t.encode("utf-8"))} | `{md5(t)}` |')


def main():
    if '--kennnummern-sql' in sys.argv:
        ok = kn_pruefen()
        print('OK' if ok else 'kennnummern_lesen/ verändert (md5 ≠ Stufe 1)'); sys.exit(0 if ok else 1)
    if '--sql' in sys.argv or '--pakete' in sys.argv:
        if einheiten_fehlen(): raise SystemExit(f'BB6: Einheit-id fehlt für {", ".join(einheiten_fehlen())} (kennnummern.json, Feld einheiten)')
        paare = daten()                                   # bricht ab, solange eine Kennnummer fehlt
        assert mit_kennnummern(paare)
        if '--sql' in sys.argv:
            print(paket(paare, '--probe' in sys.argv), end=''); return
        out = pakete(paare)
        abb = json.dumps(abbildung(paare), ensure_ascii=False, indent=1) + '\n'
        for n, t in out:
            assert len(t.encode('utf-8')) < 1_500_000 and not re.search(r'^\s*\\', t, re.M) and not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I), n
            assert not re.search(r'^\s*(drop|delete|truncate)\s', t, re.M | re.I) and not re.search(r'\b(delete\s+from|drop\s+(table|function|trigger))\s+schule', t, re.I), n
        schreiben([(AUS / n, t) for n, t in out] + [(BB / 'abbildung.json', abb)], '--pruefen' in sys.argv)
        return
    uebersicht(daten('--ohne-kennnummern' in sys.argv))


if __name__ == '__main__':
    main()
