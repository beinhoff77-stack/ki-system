#!/usr/bin/env python3
"""Einspiel-Paket für Bestands-Berichtigung 7 (inhalte/mathe-profi/bestand-berichtigung-7/vorschlag.json): 6 nur sperren (Würfelnetze), 2 verschieben
(Quader-Volumen von messen.koerper_berechnung nach messen.volumen), 23 Paare (Formeln im Text, Scheitelform, Altfassung live 30971, Viertelbogen-Grafik).

Aufruf:  python3 -I tools/bestand_berichtigung7_sql.py                      -> Übersicht (Kennung, Einheit, Platz, alte Kennnummer)
         python3 -I tools/bestand_berichtigung7_sql.py --sql [--probe]      -> Paket nach stdout
         python3 -I tools/bestand_berichtigung7_sql.py --pakete [--pruefen] -> schreibt/prüft tools/tests/aus/bb7/bestand_berichtigung7_{probe,einspielen}.sql
                                                                              und abbildung.json; prüft die Lese-Abfragen (md5 Stufe 1)

NICHT AUSFÜHREN ohne den ausdrücklichen Satz des Nutzers. Ändert nichts an App-Code, Kinder-Lernständen oder Quelldateien.
Eine Transaktion, drei Blöcke (alle oder keins; der Probelauf endet im letzten Block mit einer Ausnahme und rollt alle zurück):
  1. NUR SPERREN (Block aus BB5): Erkennung über den Inhalt, Kennnummer, Gegenprobe; Vorrat je Etappe genau um die Sperrungen weniger und danach
     mindestens Übung 6 / Korrektur 2 (Korrektur netz: 4 -> 3 ohne BB5, 3 -> 2 mit BB5-07); Lernkarten-Regeln gleich.
  2. VERSCHIEBEN (eigener Block): alte Runden-Aufgabe in Einheit 52 (Platz, Inhalt, alte Fehlbilder, Kennnummer) sperren, neue in Einheit 95 einfügen
     (Regel, Fehlbilder, Antwortprobe); Vorrat beider Etappen: alt −1, neu +1 je Aufgabe, Lernkarten-Regeln gleich, Übung danach ≥ 6.
  3. PAARE (Paket von tools/bestand_berichtigung3_sql.py unter dem Namen BB7, Platz-Regel BB6). BB7-11: Die Altfassung (mit Vornamen) steht NICHT im
     Repo – erkannt über Kennnummer 30971 und md5 des alten Fragetexts (Frage hat nur das Feld text), sonst wie alle (Antworten, Lösung, Tipp, Weg).
Kennungen und Plätze setzen BB1–BB6 und BBT1 fort (auch die reservierten Plätze); Plätze über dem live höchsten Platz (kennnummern.json).
Dateien in tools/tests/aus/bb7/ (Unterordner: die Platz-Suche von BB4–BB6 liest nur tools/tests/aus/*.sql).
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
import bestand_berichtigung5_sql as B5  # noqa: E402
import bestand_berichtigung6_sql as B6  # noqa: E402
import regelbezug_sql as R  # noqa: E402

BB = WURZEL / 'inhalte/mathe-profi/bestand-berichtigung-7'
AUS = WURZEL / 'tools/tests/aus/bb7'
STAND = '2026-12-01'
PRAEFIX = {'gleichungen.formeln': 'RFO', 'groessen.indirekt': 'K8', 'messen.prisma_zylinder': 'K8', 'funktionen.quadratisch': 'K9A',
           'sonder.graphentheorie': 'SGT', 'messen.kreisberechnung': 'K9B'}
FRUEHER = [WURZEL / f'inhalte/mathe-profi/bestand-berichtigung-{n}' for n in range(1, 7)] + [WURZEL / 'inhalte/mathe-profi/testaufgaben-1']
KN_MD5 = {'01.sql': '7e5382731feb6ec6e4de8277106a8229', '02.sql': '1b7a0ca865eb4410daecf9b201c967aa', '03.sql': '6b0cb30bf37c48f3f2d691c79917f3ad',
          '04.sql': '8e2937723d7475ed053331eff72eeca6', '05.sql': '52620555e1b1ba2cd57427f6eaf6ce90'}   # Stufe 1, live gelaufen
SONDER = 'BB7-11'


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def lesen(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def kn():
    return lesen(BB / 'kennnummern.json')


def belegung():
    """Vergebene Kennungen und Plätze (BB1–BB6, BBT1 samt ausgesetzt/reserviert; Runden; vtest; alle „r“ in tools/tests/aus/*.sql und bbt1/)."""
    ks = set(B3.fremde_kennungen())
    ep, nur_r = set(), set()
    for p in FRUEHER:
        ab = lesen(p / 'abbildung.json')
        for a in ab['aufgaben'] + ab.get('ausgesetzt', []):
            ks.add(a['kennung_neu']); ep.add((a['einheit_id'], a['platz_neu']))
        nur_r |= {a['platz_neu'] for a in ab.get('ausgesetzt', [])}
    for p in sorted(list(WURZEL.glob('tools/tests/aus/*.sql')) + list(WURZEL.glob('tools/tests/aus/bbt1/*.sql'))):
        nur_r |= {int(x) for x in re.findall(r'"r": (\d+)', p.read_text(encoding='utf-8'))}
    return ks, ep, nur_r


class Vergabe:
    def __init__(self):
        self.ks, self.ep, self.nur_r = belegung()
        self.aus, _ = R.eingespielt()
        self.nummer = {}
        for k in self.ks:
            m = re.match(r'^([A-Z0-9]+)-V(\d+)$', k)
            if m: self.nummer[m.group(1)] = max(self.nummer.get(m.group(1), 0), int(m.group(2)))
        self.plan = lesen(WURZEL / 'inhalte/plan/rollend-einheiten.json')['einheiten']
        self.live_max = {int(e): v for e, v in kn()['platz_live_hoechster'].items()}
        self.platz = {}

    def kennung(self, praefix):
        self.nummer[praefix] = self.nummer.get(praefix, 0) + 1
        k = f'{praefix}-V{self.nummer[praefix]:03d}'
        assert k not in self.ks; self.ks.add(k)
        return k

    def platz_neu(self, e, thema):
        max_r = (self.plan.get(thema) or {}).get('max_r') or 0
        start = max([max_r + B1.BLOCK, self.live_max[e]] + [r for (ee, r) in self.ep if ee == e])
        p = max(self.platz.get(e, 0), start) + 1
        while p in self.nur_r or (e, p) in self.ep or (e, p) in self.aus: p += 1
        self.platz[e] = p; self.ep.add((e, p))
        return p


def daten(live_ids=None):
    """(sperren, verschieben, paare). live_ids (nur Test): {bb: id}."""
    vs = lesen(BB / 'vorschlag.json')
    k = kn()
    ids = dict(k['kennnummern']); ids.update(live_ids or {})
    V = Vergabe()
    sp = []
    for v in vs['nur_sperren']:
        er = v['ersetzt']
        a = lesen(WURZEL / er['datei'])['aufgaben'][er['index_in_datei']]
        assert a['f'] == er['alte_frage_json'] and a['o'] == er['alte_loesung'] and a['p'] == v['pool']
        live = {**er['live'], 'id': ids[v['kennung']]}
        sp.append(dict(bb=v['kennung'], e=28, pool=a['p'], l=a['l'], y=a['y'], af=a['f'], aa=a.get('a'), ao=a['o'], soll_alt=er['soll_alt'], live=live))
    rep = R.repo_eintraege()
    vv = []
    for v in vs['verschieben']:
        kalt = v['ersetzt']['kennung']; ar = k['platz_alt_runden'][v['kennung']]
        arow = V.aus[(52, ar)]
        e_alt = rep[kalt]
        assert arow['f'] == e_alt['aufgabe']['f'] == v['ersetzt']['alte_frage_json'], v['kennung']
        fb_alt, weg = R.fehlbilder(e_alt, arow)
        assert not weg and len(fb_alt) == 3
        neu = v['aufgabe']
        row = {f: neu[f] for f in B1.FELDER if neu.get(f) is not None}
        row['form'], row['zaehlt'] = v['form'], v['zaehlt']
        row['r'] = V.platz_neu(95, 'messen.volumen')
        fb, weg = R.fehlbilder({'fehlbilder': v['fehlbilder']}, row)
        assert not weg and len(fb) == 3
        vv.append(dict(bb=v['kennung'], kn=ids[v['kennung']], ea=52, la='quader', ar=ar, en=95, ln=v['lernkarte_neu'], y=arow['y'], af=arow['f'], aa=arow.get('a'),
                       ao=arow['o'], soll={'tipp': arow.get('h'), 'loesungsweg': arow.get('w')}, fb_alt=fb_alt,
                       live={'einheit_id': 52, 'stufe': arow['s'], 'pool': 'uebung', 'antworttyp': arow['y']},   # Runden-Import: teilfaehigkeit nicht gesetzt
                       row=row, nr=row['r'], nf=neu['f'], na=neu.get('a'), regel=v['regel'], fb=fb, kennung=V.kennung(kalt.split('-V')[0]), kennung_alt=kalt))
    paare = []
    for v in vs['aufgaben']:
        er, neu = v['ersetzt'], v['aufgabe']
        alt = lesen(WURZEL / er['datei'])['aufgaben'][er['index_in_datei']]
        e = k['einheiten'][v['thema']]
        if v['kennung'] == SONDER:
            assert er['alt_hash']['md5_fragetext'] and alt == neu
        else:
            assert alt['f'] == er['alte_frage_json'] and (alt['f'] != neu['f'] or alt.get('a') != neu.get('a')), v['kennung']
        assert (alt['l'], alt.get('t'), alt['p'], alt['s'], alt['y']) == (neu['l'], neu.get('t'), neu['p'], neu['s'], neu['y']), v['kennung']
        row = {f: neu[f] for f in B1.FELDER if neu.get(f) is not None}
        row['form'], row['zaehlt'] = None, None
        row['r'] = V.platz_neu(e, v['thema'])
        fb, weg = R.fehlbilder({'fehlbilder': v['fehlbilder']}, row)
        assert not weg and len(fb) == len(v['fehlbilder']) and fb, v['kennung']
        live = {'id': ids[v['kennung']], 'einheit_id': e, 'stufe': alt['s'], 'pool': alt['p'], 'antworttyp': alt['y'], 'teilfaehigkeit': alt.get('t')}
        paare.append(dict(bb=v['kennung'], kennung=V.kennung(PRAEFIX[v['thema']]), e=e, thema=v['thema'], pool=alt['p'], l=alt['l'], y=alt['y'], s=alt['s'],
                          af=alt['f'], aa=alt.get('a'), ao=alt['o'], ar=None, alt_kennung=None, alt_idx=er['index_in_datei'], row=row, nr=row['r'],
                          nf=neu['f'], na=neu.get('a'), regel=None, fb=fb, grund=None, datei=er['datei'], live=live, gruppe=str(v['punkt']),
                          soll_alt={'tipp': alt.get('h'), 'loesungsweg': alt.get('w')}, fb_alt=[], alt_hash=er.get('alt_hash')))
    assert len({p['live']['id'] for p in paare} | {x['live']['id'] for x in sp} | {x['kn'] for x in vv}) == len(paare) + len(sp) + len(vv)
    return sp, vv, paare


def ersetze(t, alt, neu, anzahl=1):
    assert t.count(alt) == anzahl, (alt[:90], t.count(alt))
    return t.replace(alt, neu)


KARTE = """    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into trg using kk.e, kk.l; wert := wert || fn || '=' || trg || ';';
    end loop;"""
FP = """array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select alt_id from bb7v_p where alt_id is not null)
                                            and x.id not in (select neu_id from bb7v_p where zustand = 'neu' and neu_id is not null)),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x where x.aufgabe_id not in (select neu_id from bb7v_p where zustand = 'neu' and neu_id is not null)),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x where x.aufgabe_id not in (select neu_id from bb7v_p where zustand = 'neu' and neu_id is not null)),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_vtest x)]"""
FB_GLEICH = """(select count(*) from schule.aufgabe_fehlbild x where x.aufgabe_id = @ID) <> jsonb_array_length(@FB)
             or exists (select 1 from jsonb_array_elements(@FB) y where not exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = @ID
               and x.nr = (y->>'nr')::smallint and (x.art, x.luecke, x.wert, x.beschreibung, x.fehlbild, x.regel)
               is not distinct from (y->>'art', (y->>'luecke')::smallint, y->>'wert', y->>'text', y->>'fehlbild', y->>'regel')))"""


def fbg(id_, fb):
    return FB_GLEICH.replace('@ID', id_).replace('@FB', fb)


def verschieben_sql(vv):
    q, j, jn = B1.q, B1.j, B1.jn
    werte = ',\n'.join(f"    ({q(x['bb'])}, {x['kn']}::bigint, {x['ea']}, {q(x['la'])}, {x['ar']}, {x['en']}, {q(x['ln'])}, {q(x['y'])}, {j(x['af'])}, {jn(x['aa'])}, "
                       f"{j(x['ao'])}, {j(x['soll'])}, {j(x['fb_alt'])}, {j(x['live'])}, {j(x['row'])}, {x['nr']}, {j(x['nf'])}, {jn(x['na'])}, {q(x['regel'])}, "
                       f"{j(x['fb'])})" for x in vv)
    nsoll = """(e.e, true, 'uebung', z.ln, z.y, z.nrow->'o', z.nr, z.nf, z.na, (z.nrow->>'s')::smallint, z.nrow->>'g', z.nrow->>'form', z.nrow->>'zaehlt',
          z.nrow->>'t', z.nrow->>'h', z.nrow->>'w', null::bigint, null::text)""".replace('e.e', 'z.en')
    nist = """(n.einheit_id, n.freigegeben, n.pool, n.variante_gruppe, n.antworttyp, n.loesung, n.reihenfolge, n.frage, n.antworten, n.stufe, n.typ, n.form, n.zaehlt,
          n.teilfaehigkeit, n.tipp, n.loesungsweg, n.expedition_id, n.teil)"""
    return f"""-- VERSCHIEBEN ({len(vv)} Aufgaben: {', '.join(f"{x['bb']} {x['kennung_alt']} (Einheit {x['ea']}/{x['la']}, Platz {x['ar']}) -> {x['kennung']} (Einheit {x['en']}/{x['ln']}, Platz {x['nr']})" for x in vv)}).
-- Eigener Block (gleiche Transaktion). Je Aufgabe: alte über Inhalt + Platz erkannt (genau 1), Kennnummer gleich, Tipp/Lösungsweg/alte Fehlbilder wie erwartet,
-- Gegenprobe, nicht in aufgabe_vtest; Zustand neu (alte frei, neue fehlt; Platz frei) | fertig (alte gesperrt, neue = Soll samt Regel und Fehlbildern) | sonst Abbruch.
-- Offener Verweis auf die alte = Abbruch. Neue über schule.aufgaben_einfuegen, Regel, Fehlbilder, Antwortprobe; alte gesperrt (Einheit kurz 'geprueft', Zeile danach gleich).
-- VORRAT beider Etappen: Übung alt genau −n, neu genau +n, Übung danach ≥ 6, Lernkarten-Regeln vorher = nachher; übrige Zeilen (Fingerabdruck) unverändert.
do $bb7v$
declare z record; a schule.aufgabe; n schule.aufgabe; fehler text[] := '{{}}'; gef text[]; d text; cnt bigint; n_alt int; n_neu int; n_ein int := 0; n_sp int := 0;
  n_fertig int := 0; n_regel int := 0; n_fb int := 0; f jsonb; v jsonb; b jsonb; kk record; wert text; trg text; fn text; v_vor jsonb; v_nach jsonb; tr record;
  fp_vor text[]; fp_nach text[]; n_ok int := 0; n_fb_ok int := 0;
begin
  create temp table bb7v_p on commit drop as select x.*, null::bigint alt_id, null::bigint neu_id, null::text zustand from (values
{werte}
  ) x(bb, kn, ea, la, ar, en, ln, y, af, aa, ao, soll, fb_alt, live, nrow, nr, nf, na, regel, fb);
  for z in select * from bb7v_p order by bb collate "C" loop
    select count(*), min(x.id) into n_alt, cnt from schule.aufgabe x where x.einheit_id = z.ea and x.pool = 'uebung' and x.variante_gruppe = z.la
       and x.antworttyp = z.y and x.frage = z.af and x.antworten is not distinct from z.aa and x.loesung = z.ao and x.reihenfolge = z.ar;
    update bb7v_p set alt_id = cnt where bb = z.bb;
    select count(*), min(x.id) into n_neu, cnt from schule.aufgabe x where x.einheit_id = z.en and x.frage = z.nf and x.antworten is not distinct from z.na;
    update bb7v_p set neu_id = cnt where bb = z.bb;
    if n_alt <> 1 or n_neu > 1 then fehler := fehler || format('%s: %s alte / %s neue Aufgaben gefunden (erwartet 1 / höchstens 1)', z.bb, n_alt, n_neu); continue; end if;
    select * into a from schule.aufgabe where id = (select alt_id from bb7v_p where bb = z.bb);
    d := concat_ws(', ', case when a.id <> z.kn then format('Kennnummer %s statt %s', a.id, z.kn) end,
      case when a.tipp is distinct from z.soll->>'tipp' then 'Tipp' end, case when a.loesungsweg is distinct from z.soll->>'loesungsweg' then 'Lösungsweg' end,
      case when {fbg('a.id', 'z.fb_alt')} then 'alte Fehlbilder' end,
      case when exists (select 1 from jsonb_each_text(z.live) g where (to_jsonb(a)->>g.key) is distinct from g.value) then 'Gegenprobe ' || z.live::text end,
      case when exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id or k.ersetzt_test = a.id) then 'steht in schule.aufgabe_vtest' end,
      case when (select status from schule.einheit where id = z.ea) is distinct from 'freigegeben' or (select status from schule.einheit where id = z.en) is distinct from 'freigegeben'
           then 'Einheit nicht freigegeben' end);
    if d <> '' then fehler := fehler || format('%s: alte Aufgabe %s nicht im erwarteten Stand: %s', z.bb, a.id, d); continue; end if;
    if a.freigegeben and n_neu = 0 then
      if exists (select 1 from schule.aufgabe x where x.einheit_id = z.en and x.reihenfolge = z.nr) then fehler := fehler || format('%s: Platz %s in Einheit %s schon belegt', z.bb, z.nr, z.en); continue; end if;
      update bb7v_p set zustand = 'neu' where bb = z.bb;
    elsif not a.freigegeben and n_neu = 1 then
      select * into n from schule.aufgabe where id = (select neu_id from bb7v_p where bb = z.bb);
      if {nist} is distinct from {nsoll}
         or (select r.regel from schule.aufgabe_regel r where r.aufgabe_id = n.id) is distinct from z.regel or {fbg('n.id', 'z.fb')} then
        fehler := fehler || format('%s: neue Aufgabe %s steht schon da, weicht aber vom Soll ab', z.bb, n.id); continue; end if;
      update bb7v_p set zustand = 'fertig' where bb = z.bb;
    else
      fehler := fehler || format('%s: Zwischenstand (alte %s freigegeben = %s, neue %s-mal da)', z.bb, a.id, a.freigegeben, n_neu);
    end if;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB7 ABBRUCH (verschieben), alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  select count(*) into n_fertig from bb7v_p where zustand = 'fertig';
  perform 1 from schule.einheit where id in (select ea from bb7v_p where zustand = 'neu' union select en from bb7v_p where zustand = 'neu') order by id for no key update;
  for z in select * from bb7v_p where zustand = 'neu' order by bb collate "C" loop
{B1.VERWEIS('z')}
    if array_length(gef, 1) > 0 then fehler := fehler || format('%s (Aufgabe %s): %s', z.bb, z.alt_id, array_to_string(gef, ', ')); end if;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB7 ABBRUCH (verschieben), alles zurückgerollt: offener Verweis – alle oder keins. Lernpause abwarten. Betroffen: %', array_to_string(fehler, ' | '); end if;
  create temp table bb7v_v on commit drop as select u.e, u.l, sum(u.dn)::int delta, null::text karte_vor, null::text karte_nach, null::bigint frei_vor, null::bigint frei_nach from (
    select ea e, la l, -1 dn from bb7v_p where zustand = 'neu' union all select en, ln, 1 from bb7v_p where zustand = 'neu') u group by u.e, u.l;
  for kk in select * from bb7v_v loop
{KARTE}
    update bb7v_v set karte_vor = wert, frei_vor = (select count(*) from schule.aufgabe x where x.einheit_id = kk.e and x.pool = 'uebung' and x.variante_gruppe = kk.l and x.freigegeben)
     where e = kk.e and l = kk.l;
  end loop;
  fp_vor := {FP};
  create temp table bb7v_a on commit drop as select x.id, to_jsonb(x) - 'freigegeben' vor from schule.aufgabe x where x.id in (select alt_id from bb7v_p where zustand = 'neu');
  -- einfügen, Regel, Fehlbilder, Antwortprobe
  for z in select * from bb7v_p where zustand = 'neu' order by bb collate "C" loop
    cnt := schule.aufgaben_einfuegen(z.en, jsonb_build_array(z.nrow));
    if cnt <> 1 then fehler := fehler || format('%s: %s statt 1 Aufgabe eingefügt', z.bb, cnt); continue; end if;
    select * into n from schule.aufgabe x where x.einheit_id = z.en and x.frage = z.nf and x.antworten is not distinct from z.na;
    update bb7v_p set neu_id = n.id where bb = z.bb;
    n_ein := n_ein + 1;
    if n.id is null or {nist} is distinct from {nsoll} then
      fehler := fehler || format('%s: eingefügte Aufgabe %s hat nicht die Werte des Pakets', z.bb, n.id); continue; end if;
    if z.regel is not null then insert into schule.aufgabe_regel (aufgabe_id, regel) values (n.id, z.regel) on conflict do nothing; get diagnostics cnt = row_count; n_regel := n_regel + cnt; end if;
    for f in select * from jsonb_array_elements(z.fb) loop
      insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
      values (n.id, (f->>'nr')::smallint, f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel') on conflict do nothing;
      get diagnostics cnt = row_count; n_fb := n_fb + cnt;
    end loop;
  end loop;
  for z in select * from bb7v_p order by bb collate "C" loop
    select * into n from schule.aufgabe where id = z.neu_id;
    b := schule.antwort_bewerten(n, jsonb_build_object('wert', replace(z.nrow->'o'->>'wert', '.', ',')));
    if coalesce((b->>'format_ok')::boolean, false) and coalesce((b->>'richtig')::boolean, false) then n_ok := n_ok + 1;
    else fehler := fehler || format('%s: Soll-Antwort wird nicht als richtig bewertet (%s)', z.bb, b); end if;
    for f in select * from jsonb_array_elements(z.fb) loop
      v := schule.fehlbild_probeantwort(n, f->>'art', (f->>'luecke')::int, f->>'wert'); b := schule.antwort_bewerten(n, v);
      if not coalesce((b->>'format_ok')::boolean, false) or coalesce((b->>'richtig')::boolean, true) or schule.fehlbild_finden(n, v) is distinct from (f->>'nr')::smallint then
        fehler := fehler || format('%s: Fehlbild %s nicht gültig, falsch und wiedererkannt (%s)', z.bb, f->>'nr', b); else n_fb_ok := n_fb_ok + 1; end if;
    end loop;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'BB7 ABBRUCH (verschieben), alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  -- alte sperren
  for tr in select distinct ea e from bb7v_p where zustand = 'neu' order by 1 loop
    select to_jsonb(x) into v_vor from schule.einheit x where x.id = tr.e;
    update schule.einheit set status = 'geprueft' where id = tr.e;
    update schule.aufgabe set freigegeben = false where id in (select alt_id from bb7v_p where zustand = 'neu' and ea = tr.e) and freigegeben;
    get diagnostics cnt = row_count; n_sp := n_sp + cnt;
    update schule.einheit set status = 'freigegeben' where id = tr.e;
    select to_jsonb(x) into v_nach from schule.einheit x where x.id = tr.e;
    if v_nach is distinct from v_vor then fehler := fehler || format('Einheit %s hat sich durch den Statuswechsel verändert', tr.e); end if;
  end loop;
  if n_sp <> (select count(*) from bb7v_p where zustand = 'neu') or n_ein <> n_sp then fehler := fehler || format('%s eingefügt, %s gesperrt, erwartet je %s', n_ein, n_sp, (select count(*) from bb7v_p where zustand = 'neu')); end if;
  if exists (select 1 from bb7v_a x join schule.aufgabe y on y.id = x.id where y.freigegeben or to_jsonb(y) - 'freigegeben' is distinct from x.vor) then
    fehler := fehler || 'eine alte Aufgabe ist nicht gesperrt oder hat sich in einer anderen Spalte verändert'::text; end if;
  for kk in select * from bb7v_v loop
{KARTE}
    update bb7v_v set karte_nach = wert, frei_nach = (select count(*) from schule.aufgabe x where x.einheit_id = kk.e and x.pool = 'uebung' and x.variante_gruppe = kk.l and x.freigegeben)
     where e = kk.e and l = kk.l;
  end loop;
  if exists (select 1 from bb7v_v where karte_vor is distinct from karte_nach or frei_nach <> frei_vor + delta or frei_nach < 6) then
    fehler := fehler || ('Vorrat trägt das Verschieben nicht: ' || (select string_agg(format('Einheit %s/%s: %s -> %s (Übung %s -> %s, erwartet %s)', e, l, karte_vor, karte_nach,
      frei_vor, frei_nach, frei_vor + delta), ' | ') from bb7v_v where karte_vor is distinct from karte_nach or frei_nach <> frei_vor + delta or frei_nach < 6)); end if;
  fp_nach := {FP};
  if fp_vor is distinct from fp_nach then fehler := fehler || 'Fingerabdruck der übrigen Zeilen (aufgabe, einheit, aufgabe_regel, aufgabe_fehlbild, aufgabe_vtest) hat sich geändert'::text; end if;
  if array_length(fehler, 1) > 0 then raise exception 'BB7 ABBRUCH (verschieben), alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  create temp table bb7v_bericht on commit drop as select jsonb_build_object('eingefuegt', n_ein, 'gesperrt', n_sp, 'schon_verschoben', n_fertig, 'regeln', n_regel,
    'fehlbilder', n_fb, 'sollantworten_richtig', n_ok, 'fehlantworten_gueltig_und_falsch', n_fb_ok,
    'ids', (select jsonb_object_agg(bb, jsonb_build_object('alt', alt_id, 'neu', neu_id)) from bb7v_p),
    'einheiten', (select coalesce(jsonb_agg(distinct ea), '[]') from bb7v_p where zustand = 'neu'),   -- geschriebene Einheitszeilen (Statuswechsel nur beim Sperren)
    'vorrat', (select coalesce(jsonb_agg(jsonb_build_object('einheit', e, 'lernkarte', l, 'uebung_vorher', frei_vor, 'uebung_nachher', frei_nach, 'lernkarten_regeln', karte_nach)
               order by e, l), '[]') from bb7v_v)) vb;
end $bb7v$;
"""


def sonder(t, p):
    """BB7-11: alte Fassung über md5(frage->>'text') statt Frage-JSON (sie steht nicht im Repo; ihre Frage hat nur das Feld text)."""
    h = p['alt_hash']['md5_fragetext']
    t = ersetze(t, "and x.antworttyp is not distinct from z.y\n       and x.frage is not distinct from z.af and",
                f"and x.antworttyp is not distinct from z.y\n       and (case when z.bb = '{SONDER}' then md5(x.frage->>'text') = '{h}' and (select array_agg(k) from jsonb_object_keys(x.frage) k) = array['text']\n"
                f"            else x.frage is not distinct from z.af end) and")
    t = ersetze(t, "case when ka.frage is distinct from z.af then 'Frage' end",
                f"case when (case when z.bb = '{SONDER}' then md5(ka.frage->>'text') is distinct from '{h}' or (select array_agg(k) from jsonb_object_keys(ka.frage) k) <> array['text']\n"
                f"                  else ka.frage is distinct from z.af end) then 'Frage' end")
    return t


def paket(sp, vv, paare, probe=False):
    txt = json.dumps([sp, vv, paare], ensure_ascii=False, default=str)
    assert not re.search(r'bb[1-6][a-z]?_|\$bb[1-7]|BB[1-6] (ABBRUCH|eingespielt)', txt), 'Umbenennung träfe Aufgabendaten'
    t = B3.paket(paare, probe)
    t = ersetze(t, '$bbj$::jsonb, null, $bbj${"l": ', '$bbj$::jsonb, null::int, $bbj${"l": ', len(paare))
    t = t.replace('bestand-berichtigung-3/', 'bestand-berichtigung-7/').replace('bestand_berichtigung3_sql.py', 'bestand_berichtigung7_sql.py')
    t = t.replace('BB3', 'BB7').replace('bb3', 'bb7')
    t = ersetze(t, '-- Bestands-Berichtigung 3, Teil 1 (', '-- Bestands-Berichtigung 7 (')
    t = ersetze(t, 'statement_timeout 170 s (12 Einheiten,\n-- 60 Paare, Fingerabdruck über die ganzen Tabellen; der Live-Probelauf lief unter 120 s, 170 s lässt Reserve)',
                f'statement_timeout 170 s (wie Bestands-Berichtigung 3:\n-- Fingerabdruck über die ganzen Tabellen; dort lief der Live-Probelauf mit 60 Paaren unter 120 s; hier {len(paare)} Paare und zwei Vorblöcke)')
    t = ersetze(t, 'Gleiches Verfahren wie Bestands-Berichtigung 1/2 (tools/bestand_berichtigung7_sql.py)',
                'Gleiches Verfahren wie Bestands-Berichtigung 1 bis 6 (tools/bestand_berichtigung7_sql.py; Paket von tools/bestand_berichtigung3_sql.py übernommen)')
    t = sonder(t, next(p for p in paare if p['bb'] == SONDER))
    t = B6.platz_regel(t)
    # Vorblöcke: nur sperren (Block aus BB5) und verschieben
    s5 = B5.sperren_sql(sp).replace('bb5s', 'bb7s').replace('BB5', 'BB7').replace('Entscheidung nach der Blindlösung', 'Würfelnetze, Entscheidung des Nutzers')
    t = ersetze(t, '\ndo $bb7$\n', '\n' + s5 + verschieben_sql(vv) + 'do $bb7$\n')
    t = ersetze(t, "erw := jsonb_build_object('aufgabe', n_neu_ges * 2,",
                "erw := jsonb_build_object('aufgabe', n_neu_ges * 2 + (select (x.sb->>'gesperrt')::int from bb7s_bericht x) + (select (x.vb->>'eingefuegt')::int + (x.vb->>'gesperrt')::int from bb7v_bericht x),")
    t = ersetze(t, "'aufgabe_regel', n_regel_neu, 'aufgabe_fehlbild', n_fb_neu,",
                "'aufgabe_regel', n_regel_neu + (select (x.vb->>'regeln')::int from bb7v_bericht x), 'aufgabe_fehlbild', n_fb_neu + (select (x.vb->>'fehlbilder')::int from bb7v_bericht x),")
    t = ersetze(t, "'einheit', (select count(*) from bb7_e));",
                "'einheit', (select count(*) from (select id from bb7_e union select jsonb_array_elements_text(x.sb->'einheiten')::bigint from bb7s_bericht x\n"
                "                      union select jsonb_array_elements_text(x.vb->'einheiten')::bigint from bb7v_bericht x) u));")
    t = ersetze(t, "    'kennnummern_geprueft', ", "    'nur_sperren', (select x.sb from bb7s_bericht x), 'verschieben', (select x.vb from bb7v_bericht x),\n    'kennnummern_geprueft', ")
    kopf = (f'-- DREI BLÖCKE in einer Transaktion: NUR SPERREN ({", ".join(x["bb"] for x in sp)}), VERSCHIEBEN ({", ".join(x["bb"] for x in vv)}), PAARE (BB7-01 … -23);\n'
            '-- Bericht unter „nur_sperren“, „verschieben“ und den Paar-Zahlen. BB7-14 ist die Test-Aufgabe der Etappe 29/zusammengesetzt: reine Grafik-Berichtigung,\n'
            '-- 1:1 im Vorrat test (Zahl freigegebener Test-Aufgaben vorher = nachher). BB7-11: alte Fassung über Kennnummer und md5 des Fragetexts erkannt.\n'
            '-- VORAUSSETZUNG:')
    t = ersetze(t, '-- VORAUSSETZUNG:', kopf)
    assert not re.search(r'BB[1-6] (ABBRUCH|eingespielt)|bb[1-6]s?_|\$bb[1-6]', t) and t.count('$bb7$') == 2 and t.count('$bb7s$') == 2 and t.count('$bb7v$') == 2
    return t


def abbildung(sp, vv, paare):
    a = B1.abbildung(paare)
    a.update(stand=STAND, paket='bestand-berichtigung-7', hinweis='BB7-… -> Kennung und Platz (Fortsetzung von BB1–BB6 und BBT1); vorgaenger_id_live = Kennnummer live.')
    for x, p in zip(a['aufgaben'], paare):
        x.update(gruppe=f'Punkt {p["gruppe"]}', vorgaenger_id_live=p['live']['id'], vorrat_alt=p['pool'], vorrat_neu=p['pool'], fehlbilder_alt=0)
    a['verschieben'] = [{'bb': x['bb'], 'kennung_alt': x['kennung_alt'], 'vorgaenger_id_live': x['kn'], 'einheit_alt': x['ea'], 'platz_alt': x['ar'],
                         'kennung_neu': x['kennung'], 'einheit_id': x['en'], 'lernkarte': x['ln'], 'platz_neu': x['nr'], 'regel': x['regel'], 'fehlbilder': len(x['fb'])} for x in vv]
    a['nur_sperren'] = [{'bb': x['bb'], 'id_live': x['live']['id'], 'einheit_id': x['e'], 'vorrat': x['pool']} for x in sp]
    a['offen'] = kn()['offen']
    return a


def kn_pruefen():
    return {p.name: md5(p.read_text(encoding='utf-8')) for p in sorted((BB / 'kennnummern_lesen').glob('*.sql'))} == KN_MD5


def main():
    sp, vv, paare = daten()
    if '--sql' in sys.argv:
        print(paket(sp, vv, paare, '--probe' in sys.argv), end=''); return
    if '--pakete' in sys.argv:
        out = [('bestand_berichtigung7_probe.sql', paket(sp, vv, paare, True)), ('bestand_berichtigung7_einspielen.sql', paket(sp, vv, paare, False))]
        for n, t in out:
            assert len(t.encode('utf-8')) < 1_500_000 and not re.search(r'^\s*\\', t, re.M) and not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I), n
            assert not re.search(r'^\s*(drop|delete|truncate)\s', t, re.M | re.I) and not re.search(r'\b(delete\s+from|drop\s+(table|function|trigger))\s+schule', t, re.I), n
        dateien = [(AUS / n, t) for n, t in out] + [(BB / 'abbildung.json', json.dumps(abbildung(sp, vv, paare), ensure_ascii=False, indent=1) + '\n')]
        if '--pruefen' in sys.argv:
            alt = [str(p.relative_to(WURZEL)) for p, t in dateien if not p.exists() or p.read_text(encoding='utf-8') != t]
            if not kn_pruefen(): alt.append('kennnummern_lesen/ (md5 ≠ Stufe 1)')
            if alt: print('nicht auf dem Stand:', ', '.join(alt), file=sys.stderr); sys.exit(1)
            print('OK'); return
        assert kn_pruefen(), 'kennnummern_lesen/ verändert'
        print('| Datei | Bytes | md5 |\n|---|---|---|')
        for p, t in dateien:
            p.parent.mkdir(exist_ok=True); p.write_text(t, encoding='utf-8')
            print(f'| `{p.relative_to(WURZEL)}` | {len(t.encode("utf-8"))} | `{md5(t)}` |')
        return
    for x in sp: print(f"{x['bb']:7} NUR SPERREN  Einheit {x['e']} {x['pool']:9} live {x['live']['id']}")
    for x in vv: print(f"{x['bb']:7} VERSCHIEBEN  {x['kennung_alt']} (52/quader, Platz {x['ar']}, live {x['kn']}) -> {x['kennung']} 95/{x['ln']} Platz {x['nr']}")
    for p in paare: print(f"{p['bb']:7} -> {p['kennung']:9} Einheit {p['e']:>3} Platz {p['nr']} {p['pool']:9} {p['l']:16} live {p['live']['id']} Fehlbilder {len(p['fb'])}")


if __name__ == '__main__':
    main()
