#!/usr/bin/env python3
"""EE1-Nacharbeit: sieben Erklärkarten-Texte (Nr. 26, 29, 32, 33 neu; 12, 20, 30 präzisiert) als Einspiel-Pakete für schule.einheit.inhalt.

Wo die Texte liegen: schule.einheit.inhalt (jsonb) -> etappen[] (je Etappe lernziel, einstieg, regel, schritte, woerter, fehler ...). Die App liest sie zur
Laufzeit aus der Datenbank; die Themen-Dateien inhalte/themen/*.json sind nur Quelle für schule.einheit_abgleichen und gehören nicht zur ausgelieferten App.
Beschreibung, Wortlaute, Prüfung: inhalte/plan/ee1-nacharbeit.md.

Bindung: Der Ausgangszustand wird an einer Datei tools/ee1_nacharbeit_bindung.json gebunden (md5 des jsonb-Textes je Feld, Einheit, Version). Die Datei
liefert der Projektleiter aus den lesenden SELECTs in tools/tests/aus/ee1_nacharbeit_bindung_abfragen.sql. Ohne sie bricht --pakete ab.

Aufruf:  python3 -I tools/ee1_nacharbeit.py                         -> Übersicht (Felder, alt -> neu)
         python3 -I tools/ee1_nacharbeit.py --pakete [--pruefen] [--bindung PFAD]
                                                                    -> tools/tests/aus/ee1_nacharbeit_{probe,einspielen,ruecknahme_probe,ruecknahme}.sql
         python3 -I tools/ee1_nacharbeit.py --themen [--pruefen]    -> neue Wortlaute in inhalte/themen/*.json (Quelle für einheit_abgleichen)
         python3 -I tools/ee1_nacharbeit.py --bindung-nachbau PFAD  -> NUR FÜR TESTS: Pseudo-Bindung aus tools/ee1_nacharbeit_alt.json (keine echten IDs)
"""
import hashlib
import json
import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import erklaerung_sql as E

WURZEL = E.WURZEL
AUS = E.AUS
ALT_DATEI = WURZEL / 'tools/ee1_nacharbeit_alt.json'
BINDUNG = WURZEL / 'tools/ee1_nacharbeit_bindung.json'
ABFRAGEN = AUS / 'ee1_nacharbeit_bindung_abfragen.sql'
NAME = 'EE1-NA'

# ---- die endgültigen Wortlaute (fachlich gegengeprüft, Stand 15.12.2026)
T26 = ('Schreibe in C2 die Formel =A2*B2. Sie multipliziert die Zahlen in A2 und B2. A2 bedeutet Spalte A, Zeile 2. '
       'Kopierst du die Formel eine Zeile nach unten, steht in C3 automatisch =A3*B3.')
S29 = ('Zurück ins Gradmaß: π steht für 180°. Aus π/3 wird 180° : 3 = 60°. '
       'Bei einer Dezimalzahl rechnest du Grad = Bogenmaß · 180° : π, zum Beispiel 2 · 180° : π ≈ 114,6°.')
S32 = ('Neue Aufgabe: Die Gegenkathete ist genau 5,7 m lang, der Winkel α beträgt 35°. Wie lang ist die Hypotenuse c? '
       'Aus sin 35° = 5,7 m : c folgt c = 5,7 m : sin 35° ≈ 9,9 m. Das ist länger als die Gegenkathete.')
R33 = ('Bei positiven Größen gilt: Obere Schranke für das Produkt = ⟦obere · obere⟧. '
       'Für den Quotienten Länge : Breite teilst du für die untere Schranke die kleinste mögliche Länge durch die obere Schranke der Breite. '
       'Für die obere Schranke rechnest du umgekehrt mit der oberen Schranke der Länge und der unteren der Breite.')
# Die vorhandene Lücke der Karte (⟦46,75 cm²⟧, früher eigener Schritt „Das sind …“) bleibt als Lücke im neuen Schritt erhalten.
S33 = ('Die Fläche ist mindestens 33,75 cm² (wird erreicht) und kleiner als ⟦46,75 cm²⟧ (wird nicht erreicht); das Rechteck im Bild, 8,5 cm · 5,5 cm, zeigt diese Grenze. '
       'Länge : Breite ist größer als 7,5 : 5,5 = 15/11 und kleiner als 8,5 : 4,5 = 17/9. Beide Grenzen des Quotienten sind ausgeschlossen.')
S33Q = 'Bei positiven Größen ist die obere Schranke für a : b die obere Schranke von a geteilt durch die untere Schranke von b, sofern diese positiv ist.'
F33 = ('Obere Schranke für die Geschwindigkeit = obere Wegschranke geteilt durch die positive untere Zeitschranke. '
       'Obere Strecke : obere Zeit ist falsch, denn durch ⟦weniger⟧ teilen ergibt mehr.')
E33 = ('Eine Fliese ist 8 cm lang und 5 cm breit, beides auf ganze cm gerundet. Wie klein kann die Fläche sein und unter welcher Grenze bleibt sie? '
       'Man rechnet mit den ⟦Schranken⟧.')
W12 = ['Querschnitt', 'die Fläche, die entsteht, wenn du das Prisma parallel zur Grundfläche durchschneidest. '
                      'Beim geraden Prisma ist sie überall so groß wie die Grundfläche G.']
R20 = ('Für f(x) = a/(x + b) + c mit a ≠ 0 sind die Asymptoten ⟦x = −b⟧ und ⟦y = c⟧. '
       'Steht unten x − 3, ist die senkrechte Asymptote x = 3.')
W30 = ['π', 'die Kreiszahl, etwa 3,14159… Am genauesten rechnest du mit der π-Taste. 3,14 ist nur ein Näherungswert, das Ergebnis weicht ein wenig ab.']


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def jtext(x):
    """Text, wie ihn jsonb::text liefert: Schlüssel nach Länge, dann Bytes sortiert; ', ' und ': ' als Trenner; Zahlen unverändert."""
    if isinstance(x, dict):
        ks = sorted(x, key=lambda k: (len(k.encode('utf-8')), k.encode('utf-8')))
        return '{' + ', '.join(f'{json.dumps(k, ensure_ascii=False)}: {jtext(x[k])}' for k in ks) + '}'
    if isinstance(x, (list, tuple)):
        return '[' + ', '.join(jtext(v) for v in x) + ']'
    if isinstance(x, Decimal): return str(x)
    if isinstance(x, float): return repr(x)
    return json.dumps(x, ensure_ascii=False)


def gleich(a, b):
    return jtext(a) == jtext(b)


# ---- Änderungen: je Feld eine Funktion alt -> neu; sie prüft die Form des alten Werts (sonst AssertionError = Abbruch)
def _paar_ersetzen(alt, paar):
    i = [n for n, w in enumerate(alt) if w[0] == paar[0]]
    assert len(i) == 1, f'Wort {paar[0]} nicht genau einmal im Wörterbuch'
    return alt[:i[0]] + [paar] + alt[i[0] + 1:]


def f26(alt):
    assert isinstance(alt, list) and all(w[0] != '=A2*B2' for w in alt), 'Wörterbuch hat =A2*B2 schon'
    return alt + [['=A2*B2', T26]]


def f29(alt):
    assert isinstance(alt, str) and alt.startswith('360° entsprechen 2π') and 'Zurück ins Gradmaß' not in alt, 'Regel nicht wie erwartet'
    return alt + ' ' + S29


def f32(alt):
    assert isinstance(alt, list) and alt and all(isinstance(s, dict) for s in alt) and not any(s.get('text', '').startswith('Neue Aufgabe') for s in alt)
    return alt + [{'text': S32}]


def f33r(alt):
    assert alt == 'Größtes Produkt: ⟦obere · obere⟧. Größter Quotient: obere : untere.', 'Regel nicht wie erwartet'
    return R33


def f33s(alt):
    assert isinstance(alt, list) and len(alt) == 4 and alt[0].get('text', '').startswith('Größte Fläche') and alt[1].get('text') == 'Das sind ⟦46,75 cm²⟧.' \
        and alt[3].get('text') == 'Beim Quotienten a : b ist der größte Wert obere(a) : untere(b).', 'Schritte nicht wie erwartet'
    b = alt[0].get('bild')
    assert b and b['punkte'] == {'_A': [0, 0], '_B': [8.5, 0], '_C': [8.5, 5.5], '_D': [0, 5.5]}, 'Bild des alten Schritts nicht das Rechteck 8,5 x 5,5'
    # Das Bild (Rechteck 8,5 cm x 5,5 cm = die nicht erreichte Grenze) bleibt, jetzt am neuen Schritt, der es als Grenze benennt.
    return [{'text': S33, 'bild': b}, alt[2], {'text': S33Q}]


def f33f(alt):
    assert alt == 'Größte Geschwindigkeit als obere Strecke : obere Zeit ist falsch. Durch ⟦weniger⟧ teilen ergibt mehr: obere Strecke : untere Zeit.', 'Fehlerhinweis nicht wie erwartet'
    return F33


def f33e(alt):
    assert alt == 'Eine Fliese ist 8 cm lang und 5 cm breit, beides auf ganze cm gerundet. Wie groß ist sie höchstens? Man rechnet mit den ⟦Schranken⟧.', 'Einstieg nicht wie erwartet'
    return E33


def f12(alt):
    return _paar_ersetzen(alt, W12)


def f20(alt):
    assert isinstance(alt, str) and alt.startswith('Asymptoten: ⟦x = −b⟧ und ⟦y = c⟧.') and alt.endswith('liegt die senkrechte Asymptote bei x = 3.'), 'Regel nicht wie erwartet'
    return R20


def f30(alt):
    return _paar_ersetzen(alt, W30)


ITEMS = [
    dict(k='26', thema='groessen.indirekt', lz='unterscheiden', feld='woerter', fn=f26),
    dict(k='29', thema='funktionen.trig', lz='bogenmass', feld='regel', fn=f29),
    dict(k='32', thema='trigo.rechtwinklig', lz='seite', feld='schritte', fn=f32),
    dict(k='33', thema='zahlen.schranken', lz='produkt', feld='regel', fn=f33r),
    dict(k='33', thema='zahlen.schranken', lz='produkt', feld='schritte', fn=f33s),
    dict(k='12', thema='messen.prisma_zylinder', lz='prisma_volumen', feld='woerter', fn=f12),
    dict(k='20', thema='funktionen.gebrochen', lz='asymptoten', feld='regel', fn=f20),
    dict(k='30', thema='raum.pyramide_kegel_kugel', lz='kugel', feld='woerter', fn=f30),
    dict(k='33', thema='zahlen.schranken', lz='produkt', feld='fehler', fn=f33f),
    dict(k='33', thema='zahlen.schranken', lz='produkt', feld='einstieg', fn=f33e),
]
for _i in ITEMS:
    _i['fk'] = f"{_i['k']}/{_i['feld']}"


def alt_snapshot():
    return json.loads(ALT_DATEI.read_text(encoding='utf-8'))


def vorstand(thema, lz, feld, cur):
    """Für erklaerung_sql.aenderungen(): Steht in der Themen-Datei schon der Wortlaut dieser Nacharbeit, ist der Stand von EE1-29 der Snapshot."""
    snap = alt_snapshot()
    for it in ITEMS:
        if (it['thema'], it['lz'], it['feld']) == (thema, lz, feld) and gleich(cur, it['fn'](snap[it['fk']])):
            return snap[it['fk']]
    return cur


# ---- Bindung
def bindung_laden(pfad):
    p = Path(pfad)
    if not p.exists():
        raise SystemExit(f'ABBRUCH: {p.relative_to(WURZEL) if p.is_absolute() and WURZEL in p.parents else p} fehlt. Der Projektleiter führt die rein lesenden SELECTs aus '
                         f'{ABFRAGEN.relative_to(WURZEL)} gegen die Datenbank aus und speichert das eine JSON unverändert unter diesem Namen; dann --pakete erneut.')
    d = json.loads(p.read_text(encoding='utf-8'), parse_float=Decimal)
    if isinstance(d, list) and len(d) == 1: d = d[0]
    if isinstance(d, dict) and 'bindung' in d: d = d['bindung']
    if isinstance(d, str): d = json.loads(d, parse_float=Decimal)
    if not (isinstance(d, dict) and d.get('format') == 'ee1_nacharbeit_bindung_v1' and isinstance(d.get('felder'), list)):
        raise SystemExit('ABBRUCH: Bindungsdatei hat nicht das erwartete Format (ee1_nacharbeit_bindung_v1).')
    return d


def bindungen(pfad):
    """Je Feld: Einheit, Version, alter Wert (aus der Datenbank), md5; geprüft gegen Aufbau, Wortlaut-Funktion und Themen-Datei."""
    d = bindung_laden(pfad)
    out = []
    for it in ITEMS:
        es = [f for f in d['felder'] if f.get('k') == it['k'] and f.get('feld') == it['feld']]
        if len(es) != 1: raise SystemExit(f"ABBRUCH: Bindung enthält {len(es)} Einträge für Nr. {it['k']} / {it['feld']}, erwartet 1.")
        f = es[0]
        if (f.get('thema'), f.get('lernziel')) != (it['thema'], it['lz']): raise SystemExit(f"ABBRUCH: Bindung Nr. {it['k']}: Thema/Lernziel passen nicht.")
        if len(f['treffer']) != 1:
            raise SystemExit(f"ABBRUCH: Nr. {it['k']} / {it['feld']}: {len(f['treffer'])} Treffer in der Datenbank (Einheiten: "
                             f"{[t['einheit_id'] for t in f['treffer']]}), erwartet genau 1.")
        t = f['treffer'][0]
        alt = t['alt']
        if t.get('md5') != md5(jtext(alt)):
            raise SystemExit(f"ABBRUCH: Nr. {it['k']} / {it['feld']}: md5 der Bindungsdatei ({t.get('md5')}) passt nicht zum gespeicherten Text ({md5(jtext(alt))}); "
                             'Datei verändert oder JSON-Schreibweise weicht von jsonb ab.')
        th = E.etappe(E.lesen(E.datei(it['thema'])), it['lz'])[it['feld']]
        try:
            neu = it['fn'](alt)
        except AssertionError as ex:
            if gleich(alt, th): raise SystemExit(f"ABBRUCH: Nr. {it['k']} / {it['feld']} steht in der Datenbank schon im neuen Wortlaut; kein Paket nötig.")
            raise SystemExit(f"ABBRUCH: Nr. {it['k']} / {it['feld']}: Ausgangstext in der Datenbank ist nicht der erwartete ({ex}); alter md5 {t['md5']}.")
        if not gleich(neu, th):
            raise SystemExit(f"ABBRUCH: Nr. {it['k']} / {it['feld']}: neuer Wortlaut weicht von der Themen-Datei ab (Themen-Datei nachziehen oder Bindung prüfen).")
        out.append(dict(it, e_id=int(t['einheit_id']), ver=t.get('version'), status=t.get('status'), alt=alt, neu=neu, m_alt=t['md5'], m_neu=md5(jtext(neu))))
    return out


def bindung_nachbau(pfad, ids=None):
    """Pseudo-Bindung für Tests (keine echten IDs): alter Wert aus dem Snapshot, Einheit-ID aus ids[k] bzw. 1000 + Nummer."""
    snap = alt_snapshot()
    felder = []
    for n, it in enumerate(ITEMS):
        alt = snap[it['fk']]
        felder.append({'k': it['k'], 'thema': it['thema'], 'lernziel': it['lz'], 'feld': it['feld'],
                       'treffer': [{'einheit_id': (ids or {}).get(it['thema'], 1000 + n), 'thema_schluessel': it['thema'], 'status': 'freigegeben', 'version': '3',
                                    'etappe_idx': 0, 'alt': alt, 'md5': md5(jtext(alt))}]})
    Path(pfad).write_text(json.dumps({'format': 'ee1_nacharbeit_bindung_v1', 'felder': felder}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


# ---- Paket
def spleissen(alt, neu):
    """Gemeinsamer Anfang/Rest zweier Listen -> (Start, entfernte Elemente, eingefügte Elemente); Strings: (None, alt, neu)."""
    if not isinstance(alt, list): return None, alt, neu
    p = 0
    while p < min(len(alt), len(neu)) and gleich(alt[p], neu[p]): p += 1
    q = 0
    while q < min(len(alt), len(neu)) - p and gleich(alt[-1 - q], neu[-1 - q]): q += 1
    return p, alt[p:len(alt) - q], neu[p:len(neu) - q]


def zeile(b, rueck):
    s, entf, einf = spleissen(b['alt'], b['neu'])
    if rueck: entf, einf = einf, entf
    m_von, m_nach = (b['m_neu'], b['m_alt']) if rueck else (b['m_alt'], b['m_neu'])
    if s is None: n, ins = 'null::int', _j(einf)
    else: n, ins = f'{len(entf)}::int', _j(einf)
    ver = 'null::text' if b['ver'] is None else E.q(b['ver']) + '::text'
    return (f"    ({E.q(b['fk'])}, {E.q(b['k'])}, {E.q(b['thema'])}, {E.q(b['lz'])}, {E.q(b['feld'])}, {'null::int' if s is None else f'{s}::int'}, {n}, {ins}, "
            f"'{m_von}', '{m_nach}', {b['e_id']}::bigint, {ver})")


def _j(x):
    """Wie E.j, aber mit jtext (Decimal-sicher)."""
    t = jtext(x)
    assert '$ej$' not in t
    return f'$ej${t}$ej$::jsonb'


KOPF = """-- EE1-Nacharbeit ({modus}): 7 Erklärkarten-Texte (Nr. 26, 29, 32, 33 neu; 12, 20, 30 präzisiert), 10 Felder in schule.einheit.inhalt (etappen[].woerter/regel/schritte/fehler/einstieg).
-- Erzeugt von tools/ee1_nacharbeit.py; Beschreibung: inhalte/plan/ee1-nacharbeit.md. NICHT ohne den ausdrücklichen Satz des Projektleiters einspielen.
-- Aufruf: begin; set local statement_timeout = '120s'; do-Block mit execute des Pakettextes; commit;  (frische Transaktion, ohne eigene Schreibvorgänge davor)
-- {kopf2}
-- Bindung: md5 des jsonb-Textes je Feld, Einheit-ID und Version laut tools/ee1_nacharbeit_bindung.json; alles andere = Abbruch ohne Änderung.
do $ee1n$
declare
  v_probe boolean := {probe};
  z record; r record; tab text; cnt bigint; v_f text[] := '{{}}'; v_xid xid; v_cur jsonb; v_ver text; v_neu jsonb; v_vor jsonb; v_nach jsonb; v_soll jsonb;
  v_sql text; v_ids bigint[]; v_fp_vor text[]; v_fp_nach text[]; v_audit jsonb := '{{}}'; v_n int := 0; v_fertig int := 0; v_bericht jsonb;
begin
  if pg_current_xact_id_if_assigned() is not null then
    raise exception '{name} ABBRUCH, nichts geändert: Die Transaktion hat schon eine Transaktions-ID (frühere Schreibvorgänge oder verkettete Pakete). Paket allein in frischer Transaktion ausführen.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  create temp table ee1_n on commit drop as select x.*, null::bigint e_id, null::int idx, null::bigint tz, null::text zustand, null::jsonb neu from (values
{werte}
  ) x(fk, k, th, lz, feld, s, n, ins, m_von, m_nach, e_soll, ver);
  v_sql := $q$select array[
    (select md5(coalesce(string_agg(md5((to_jsonb(e) - 'inhalt')::text), '|' order by e.id), '')) from schule.einheit e),
    (select md5(coalesce(string_agg(md5(e.inhalt::text), '|' order by e.id), '')) from schule.einheit e where e.id not in (select e_id from ee1_n)),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.id), '')) from schule.aufgabe x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
    (select md5(coalesce(string_agg(md5((e.inhalt - 'etappen')::text), '|' order by e.id), '')) from schule.einheit e where e.id in (select e_id from ee1_n)),
    (select md5(coalesce(string_agg(md5((x.et - coalesce((select array_agg(p.feld) from ee1_n p where p.e_id = e.id and p.idx = x.o - 1), '{{}}'::text[]))::text), '|' order by e.id, x.o), ''))
       from schule.einheit e cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o) where e.id in (select e_id from ee1_n))]$q$;
  for i in 1..2 loop
    update ee1_n p set (tz, e_id, idx) = (select count(*), min(e.id), min(x.o - 1) from schule.thema t join schule.einheit e on e.thema_id = t.id and e.status <> 'ersetzt'
       cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o)
       where t.schluessel in (p.th, p.th || '_teil2', p.th || '_teil3') and x.et->>'lernziel' = p.lz);
    if i = 1 then perform 1 from schule.einheit where id in (select e_id from ee1_n where e_id is not null) order by id for no key update;
      v_ids := array(select distinct e_id from ee1_n order by 1);
    elsif v_ids is distinct from array(select distinct e_id from ee1_n order by 1) then
      raise exception '{name} ABBRUCH, nichts geändert: Ziel-Einheiten nach dem Sperren andere als vorher (vorher %, jetzt %)', v_ids, array(select distinct e_id from ee1_n order by 1); end if;
  end loop;
  select array_agg(format('Nr. %s: %s Treffer für Etappe %s in %s, erwartet genau 1', k, tz, lz, th) order by fk) into v_f from ee1_n where tz is distinct from 1;
  if v_f is not null then raise exception '{name} ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_f := '{{}}';
  for z in select * from ee1_n order by fk loop
    select e.inhalt->'etappen'->z.idx->z.feld, to_jsonb(e)->>'version' into v_cur, v_ver from schule.einheit e where e.id = z.e_id;
    if z.e_id is distinct from z.e_soll then v_f := v_f || format('%s: Einheit %s, gebunden war %s', z.fk, z.e_id, z.e_soll);
    elsif md5(v_cur::text) is not distinct from z.m_nach then update ee1_n set zustand = 'fertig' where fk = z.fk; v_fertig := v_fertig + 1;
    elsif md5(v_cur::text) is not distinct from z.m_von then
      if v_ver is distinct from z.ver then v_f := v_f || format('%s: Version der Einheit %s ist %s, gebunden war %s', z.fk, z.e_id, coalesce(v_ver, 'NULL'), coalesce(z.ver, 'NULL'));
      else
        v_neu := case when z.s is null then z.ins else (select coalesce(jsonb_agg(w order by g, o), '[]'::jsonb) from (
            select w, o, 1 g from jsonb_array_elements(v_cur) with ordinality a(w, o) where o <= z.s
            union all select w, o, 2 from jsonb_array_elements(z.ins) with ordinality b(w, o)
            union all select w, o, 3 from jsonb_array_elements(v_cur) with ordinality c(w, o) where o > z.s + z.n) t) end;
        if md5(v_neu::text) is distinct from z.m_nach then v_f := v_f || format('%s: Soll-Feld ergibt nicht den erwarteten md5', z.fk);
        else update ee1_n set zustand = 'arbeit', neu = v_neu where fk = z.fk; end if;
      end if;
    else v_f := v_f || format('%s: Einheit %s, Etappe %s, Feld %s weicht vom erwarteten Zustand ab (md5 %s, erwartet %s oder %s): %s', z.fk, z.e_id, z.lz, z.feld,
         coalesce(md5(v_cur::text), 'NULL'), z.m_von, z.m_nach, left(coalesce(v_cur::text, 'NULL'), 200)); end if;
  end loop;
  if v_fertig > 0 and v_fertig < (select count(*) from ee1_n) then v_f := v_f || format('gemischter Zustand: %s Felder schon im Zielzustand, %s nicht', v_fertig, (select count(*) from ee1_n) - v_fertig); end if;
  if array_length(v_f, 1) > 0 then raise exception '{name} ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  execute v_sql into v_fp_vor;
  for r in select distinct e_id from ee1_n where zustand = 'arbeit' order by e_id loop
    select to_jsonb(e) into v_vor from schule.einheit e where e.id = r.e_id;
    v_soll := v_vor->'inhalt';
    for z in select * from ee1_n where e_id = r.e_id and zustand = 'arbeit' order by fk loop
      v_soll := jsonb_set(v_soll, array['etappen', z.idx::text, z.feld], z.neu, false);
      v_n := v_n + 1;
    end loop;
    if (v_vor->>'status') = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = r.e_id; end if;
    update schule.einheit set inhalt = v_soll where id = r.e_id;
    if (v_vor->>'status') = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = r.e_id; end if;
    select to_jsonb(e) into v_nach from schule.einheit e where e.id = r.e_id;
    if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := v_f || format('Einheit %s: Zeile außer inhalt verändert', r.e_id); end if;
    if (v_nach->'inhalt') is distinct from v_soll then v_f := v_f || format('Einheit %s: inhalt nicht wie erwartet', r.e_id); end if;
  end loop;
  execute v_sql into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg((array['Einheitszeilen', 'übrige Einheiten', 'aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'Einheit ohne Etappen', 'Etappen-Rest'])[i], ', ') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
  for z in select * from ee1_n order by fk loop
    select e.inhalt->'etappen'->z.idx->z.feld into v_cur from schule.einheit e where e.id = z.e_id;
    if md5(v_cur::text) is distinct from z.m_nach then v_f := v_f || format('%s: Endzustand md5 stimmt nicht', z.fk); end if;
  end loop;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_n = 0 then '{{}}'::jsonb else jsonb_build_object('einheit', (select count(distinct e_id) from ee1_n where zustand = 'arbeit')) end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{name} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('felder', (select count(*) from ee1_n), 'geaendert', v_n, 'schon_im_zielzustand', v_fertig,
    'einheiten_geaendert', (select count(distinct e_id) from ee1_n where zustand = 'arbeit'), 'schreibzeilen_je_tabelle', v_audit, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden ({name} {modus_kurz}): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{name} {modus_kurz} fertig: %', v_bericht::text;
end $ee1n$;
"""

EIN = ('Einspielen; mit v_probe = true Probelauf, der ALLES zurückrollt', 'Einspielen',
       'Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand (md5) = nichts schreiben. Danach: python3 -I tools/ee1_nacharbeit.py --themen --pruefen.')
RUE = ('Rücknahme; mit v_probe = true Probelauf, der ALLES zurückrollt', 'Rücknahme',
       'Rücknahme und Rücknahme-Probe sind byte-gleich bis auf die Zeile v_probe. Alle Felder müssen im neuen Zustand sein; schon im alten = nichts zu tun.')
MODI = {'probe': (*EIN, 'true', False), 'einspielen': (*EIN, 'false', False),
        'ruecknahme_probe': (*RUE, 'true', True), 'ruecknahme': (*RUE, 'false', True)}


def paket(bs, art):
    modus, kurz, kopf2, probe, rueck = MODI[art]
    werte = ',\n'.join(zeile(b, rueck) for b in bs)
    return KOPF.format(modus=modus, probe=probe, modus_kurz=kurz, kopf2=kopf2, werte=werte, name=NAME)


def pakete(bs):
    return [(f'ee1_nacharbeit_{a}.sql', paket(bs, a)) for a in MODI]


def themen(pruefen):
    snap = alt_snapshot()
    offen = []
    for it in ITEMS:
        p = E.datei(it['thema'])
        d = E.lesen(p)
        e = E.etappe(d, it['lz'])
        neu = it['fn'](snap[it['fk']])
        if gleich(e.get(it['feld']), neu): continue
        assert gleich(e.get(it['feld']), snap[it['fk']]), (it['fk'], 'Themen-Datei weder alt noch neu')
        offen.append(it['fk'])
        if not pruefen:
            e[it['feld']] = neu
            ende = '\n' if p.read_text(encoding='utf-8').endswith('\n') else ''
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ende, encoding='utf-8')
    return offen


def main():
    a = sys.argv[1:]
    if '--themen' in a:
        offen = themen('--pruefen' in a)
        if '--pruefen' in a:
            print(f'{len(ITEMS) - len(offen)} von {len(ITEMS)} Feldern stehen in den Themen-Dateien' + (f'; offen: {", ".join(offen)}' if offen else ''))
            sys.exit(0 if not offen else 1)
        print(f'{len(offen)} Felder geschrieben'); return
    if '--bindung-nachbau' in a:
        bindung_nachbau(a[a.index('--bindung-nachbau') + 1]); return
    if '--pakete' in a:
        pfad = a[a.index('--bindung') + 1] if '--bindung' in a else BINDUNG
        bs = bindungen(pfad)
        E.schreiben([(AUS / n, t) for n, t in pakete(bs)], '--pruefen' in a)
        for n, t in pakete(bs):
            assert len(t.encode('utf-8')) < 19000, (n, len(t.encode('utf-8')))
        return
    snap = alt_snapshot()
    for it in ITEMS:
        print(f"Nr. {it['k']}  {it['thema']}/{it['lz']}  {it['feld']}  alt_md5={md5(jtext(snap[it['fk']]))}  neu_md5={md5(jtext(it['fn'](snap[it['fk']])))}")


if __name__ == '__main__':
    main()
