#!/usr/bin/env python3
"""Ganze Zahlen subtrahieren, Nacharbeit: Erklärkarte der Etappe `subtrahieren` (Einheit 39, Etappe Nr. 7, Thema zahlen.ganz) als Einspiel-Paket für schule.einheit.inhalt.

Fünf Felder (etappen[].einstieg, regel, schritte, fehler, woerter) werden ersetzt; bild, fehler_bild, titel bleiben. Wortlaute: inhalte/generatoren/_ganz_subtrahieren_neu.py (KARTE),
Beschreibung, alter und neuer Wortlaut, Aufgaben, Einspielweg: inhalte/plan/ganz-subtrahieren-nacharbeit.md. Muster: tools/ganz_subtrahieren.py.

Bindung: Der Ausgangszustand wird an tools/ganz_subtrahieren_bindung.json gebunden (md5 des jsonb-Textes je Feld, Einheit, Version). Die Datei liefert der Projektleiter aus der
rein lesenden Abfrage tools/tests/aus/ganz_subtrahieren_bindung_abfragen.sql. Ohne sie bricht --pakete ab. Die Einheit muss 39 sein, sonst Abbruch.

Aufruf:  python3 -I tools/ganz_subtrahieren.py                          -> Übersicht (Felder, alt -> neu)
         python3 -I tools/ganz_subtrahieren.py --pakete [--pruefen] [--bindung PFAD]
                                                                     -> tools/tests/aus/ganz_subtrahieren_{probe,einspielen,ruecknahme_probe,ruecknahme}.sql
         python3 -I tools/ganz_subtrahieren.py --themen [--pruefen]  -> Karte (5 Felder) und 16 neue Übungen (die 3 Test-Aufgaben erst nach Entscheidung) in inhalte/themen/zahlen.ganz.json (Quelle für einheit_abgleichen; KEIN Einspielweg)
         python3 -I tools/ganz_subtrahieren.py --fehlbilder [--pruefen] -> inhalte/plan/ganz-subtrahieren-fehlbilder.json
         python3 -I tools/ganz_subtrahieren.py --bindung-nachbau PFAD -> NUR FÜR TESTS: Pseudo-Bindung aus tools/ganz_subtrahieren_alt.json (Einheit 39)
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
sys.path.insert(0, str(WURZEL / 'inhalte/generatoren'))
import _ganz_subtrahieren_neu as G  # noqa: E402

ALT_DATEI = WURZEL / 'tools/ganz_subtrahieren_alt.json'
BINDUNG = WURZEL / 'tools/ganz_subtrahieren_bindung.json'
ABFRAGEN = AUS / 'ganz_subtrahieren_bindung_abfragen.sql'
FEHLBILD_DATEI = WURZEL / 'inhalte/plan/ganz-subtrahieren-fehlbilder.json'
NAME = 'GS-NA'
EINHEIT = 39
THEMA = 'zahlen.ganz'
LZ = 'subtrahieren'


# ---- Änderungen: je Feld eine Funktion alt -> neu; sie prüft die Form des alten Werts (sonst AssertionError = Abbruch)
def _fn(feld):
    def f(alt):
        assert alt == alt_snapshot()[f'GS/{feld}'], f'{feld} nicht wie erwartet (Themen-Datei-Stand vom 15.12.2026)'
        return json.loads(json.dumps(G.KARTE[feld]))
    return f


ITEMS = [dict(k='GS', thema=THEMA, lz=LZ, feld=f, fn=_fn(f)) for f in G.KARTE_FELDER]
for _i in ITEMS:
    _i['fk'] = f"{_i['k']}/{_i['feld']}"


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


def alt_snapshot():
    return json.loads(ALT_DATEI.read_text(encoding='utf-8'))


def vorstand(thema, lz, feld, cur):
    """Für erklaerung_sql.aenderungen(): Steht in der Themen-Datei schon der Wortlaut dieser Nacharbeit, ist der Stand vom 15.12.2026 der Snapshot."""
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
    if not (isinstance(d, dict) and d.get('format') == 'ganz_subtrahieren_bindung_v1' and isinstance(d.get('felder'), list)):
        raise SystemExit('ABBRUCH: Bindungsdatei hat nicht das erwartete Format (ganz_subtrahieren_bindung_v1).')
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
        if int(t['einheit_id']) != EINHEIT: raise SystemExit(f"ABBRUCH: Treffer liegt in Einheit {t['einheit_id']}, erwartet {EINHEIT}.")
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
                       'treffer': [{'einheit_id': (ids or {}).get(it['thema'], EINHEIT), 'thema_schluessel': it['thema'], 'status': 'freigegeben', 'version': '3',
                                    'etappe_idx': 0, 'alt': alt, 'md5': md5(jtext(alt))}]})
    Path(pfad).write_text(json.dumps({'format': 'ganz_subtrahieren_bindung_v1', 'felder': felder}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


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


KOPF = """-- Ganz-subtrahieren-Nacharbeit ({modus}): Erklärkarte Etappe subtrahieren (Einheit 39, Nr. 7), 5 Felder in schule.einheit.inhalt (etappen[].einstieg/regel/schritte/fehler/woerter).
-- Erzeugt von tools/ganz_subtrahieren.py; Beschreibung: inhalte/plan/ganz-subtrahieren-nacharbeit.md. NICHT ohne den ausdrücklichen Satz des Projektleiters einspielen.
-- Aufruf: begin; set local statement_timeout = '120s'; do-Block mit execute des Pakettextes; commit;  (frische Transaktion, ohne eigene Schreibvorgänge davor)
-- {kopf2}
-- Bindung: md5 des jsonb-Textes je Feld, Einheit-ID und Version laut tools/ganz_subtrahieren_bindung.json; alles andere = Abbruch ohne Änderung.
do $gsn$
declare
  v_probe boolean := {probe};
  z record; r record; tab text; cnt bigint; v_f text[] := '{{}}'; v_xid xid; v_cur jsonb; v_ver text; v_neu jsonb; v_vor jsonb; v_nach jsonb; v_soll jsonb;
  v_sql text; v_ids bigint[]; v_fp_vor text[]; v_fp_nach text[]; v_audit jsonb := '{{}}'; v_n int := 0; v_fertig int := 0; v_bericht jsonb;
begin
  if pg_current_xact_id_if_assigned() is not null then
    raise exception '{name} ABBRUCH, nichts geändert: Die Transaktion hat schon eine Transaktions-ID (frühere Schreibvorgänge oder verkettete Pakete). Paket allein in frischer Transaktion ausführen.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  create temp table gs_n on commit drop as select x.*, null::bigint e_id, null::int idx, null::bigint tz, null::text zustand, null::jsonb neu from (values
{werte}
  ) x(fk, k, th, lz, feld, s, n, ins, m_von, m_nach, e_soll, ver);
  v_sql := $q$select array[
    (select md5(coalesce(string_agg(md5((to_jsonb(e) - 'inhalt')::text), '|' order by e.id), '')) from schule.einheit e),
    (select md5(coalesce(string_agg(md5(e.inhalt::text), '|' order by e.id), '')) from schule.einheit e where e.id not in (select e_id from gs_n)),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.id), '')) from schule.aufgabe x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
    (select md5(coalesce(string_agg(md5((e.inhalt - 'etappen')::text), '|' order by e.id), '')) from schule.einheit e where e.id in (select e_id from gs_n)),
    (select md5(coalesce(string_agg(md5((x.et - coalesce((select array_agg(p.feld) from gs_n p where p.e_id = e.id and p.idx = x.o - 1), '{{}}'::text[]))::text), '|' order by e.id, x.o), ''))
       from schule.einheit e cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o) where e.id in (select e_id from gs_n))]$q$;
  for i in 1..2 loop
    update gs_n p set (tz, e_id, idx) = (select count(*), min(e.id), min(x.o - 1) from schule.thema t join schule.einheit e on e.thema_id = t.id and e.status <> 'ersetzt'
       cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o)
       where t.schluessel in (p.th, p.th || '_teil2', p.th || '_teil3') and x.et->>'lernziel' = p.lz);
    if i = 1 then perform 1 from schule.einheit where id in (select e_id from gs_n where e_id is not null) order by id for no key update;
      v_ids := array(select distinct e_id from gs_n order by 1);
    elsif v_ids is distinct from array(select distinct e_id from gs_n order by 1) then
      raise exception '{name} ABBRUCH, nichts geändert: Ziel-Einheiten nach dem Sperren andere als vorher (vorher %, jetzt %)', v_ids, array(select distinct e_id from gs_n order by 1); end if;
  end loop;
  select array_agg(format('Nr. %s: %s Treffer für Etappe %s in %s, erwartet genau 1', k, tz, lz, th) order by fk) into v_f from gs_n where tz is distinct from 1;
  if v_f is not null then raise exception '{name} ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_f := '{{}}';
  for z in select * from gs_n order by fk loop
    select e.inhalt->'etappen'->z.idx->z.feld, to_jsonb(e)->>'version' into v_cur, v_ver from schule.einheit e where e.id = z.e_id;
    if z.e_id is distinct from z.e_soll then v_f := v_f || format('%s: Einheit %s, gebunden war %s', z.fk, z.e_id, z.e_soll);
    elsif md5(v_cur::text) is not distinct from z.m_nach then update gs_n set zustand = 'fertig' where fk = z.fk; v_fertig := v_fertig + 1;
    elsif md5(v_cur::text) is not distinct from z.m_von then
      if v_ver is distinct from z.ver then v_f := v_f || format('%s: Version der Einheit %s ist %s, gebunden war %s', z.fk, z.e_id, coalesce(v_ver, 'NULL'), coalesce(z.ver, 'NULL'));
      else
        v_neu := case when z.s is null then z.ins else (select coalesce(jsonb_agg(w order by g, o), '[]'::jsonb) from (
            select w, o, 1 g from jsonb_array_elements(v_cur) with ordinality a(w, o) where o <= z.s
            union all select w, o, 2 from jsonb_array_elements(z.ins) with ordinality b(w, o)
            union all select w, o, 3 from jsonb_array_elements(v_cur) with ordinality c(w, o) where o > z.s + z.n) t) end;
        if md5(v_neu::text) is distinct from z.m_nach then v_f := v_f || format('%s: Soll-Feld ergibt nicht den erwarteten md5', z.fk);
        else update gs_n set zustand = 'arbeit', neu = v_neu where fk = z.fk; end if;
      end if;
    else v_f := v_f || format('%s: Einheit %s, Etappe %s, Feld %s weicht vom erwarteten Zustand ab (md5 %s, erwartet %s oder %s): %s', z.fk, z.e_id, z.lz, z.feld,
         coalesce(md5(v_cur::text), 'NULL'), z.m_von, z.m_nach, left(coalesce(v_cur::text, 'NULL'), 200)); end if;
  end loop;
  if v_fertig > 0 and v_fertig < (select count(*) from gs_n) then v_f := v_f || format('gemischter Zustand: %s Felder schon im Zielzustand, %s nicht', v_fertig, (select count(*) from gs_n) - v_fertig); end if;
  if array_length(v_f, 1) > 0 then raise exception '{name} ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  execute v_sql into v_fp_vor;
  for r in select distinct e_id from gs_n where zustand = 'arbeit' order by e_id loop
    select to_jsonb(e) into v_vor from schule.einheit e where e.id = r.e_id;
    v_soll := v_vor->'inhalt';
    for z in select * from gs_n where e_id = r.e_id and zustand = 'arbeit' order by fk loop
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
  for z in select * from gs_n order by fk loop
    select e.inhalt->'etappen'->z.idx->z.feld into v_cur from schule.einheit e where e.id = z.e_id;
    if md5(v_cur::text) is distinct from z.m_nach then v_f := v_f || format('%s: Endzustand md5 stimmt nicht', z.fk); end if;
  end loop;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_n = 0 then '{{}}'::jsonb else jsonb_build_object('einheit', (select count(distinct e_id) from gs_n where zustand = 'arbeit')) end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception '{name} ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('felder', (select count(*) from gs_n), 'geaendert', v_n, 'schon_im_zielzustand', v_fertig,
    'einheiten_geaendert', (select count(distinct e_id) from gs_n where zustand = 'arbeit'), 'schreibzeilen_je_tabelle', v_audit, 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden ({name} {modus_kurz}): alles zurückgerollt, nichts geändert. Bericht: %', v_bericht::text; end if;
  raise notice '{name} {modus_kurz} fertig: %', v_bericht::text;
end $gsn$;
"""

EIN = ('Einspielen; mit v_probe = true Probelauf, der ALLES zurückrollt', 'Einspielen',
       'Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand (md5) = nichts schreiben. Danach: python3 -I tools/ganz_subtrahieren.py --themen --pruefen.')
RUE = ('Rücknahme; mit v_probe = true Probelauf, der ALLES zurückrollt', 'Rücknahme',
       'Rücknahme und Rücknahme-Probe sind byte-gleich bis auf die Zeile v_probe. Alle Felder müssen im neuen Zustand sein; schon im alten = nichts zu tun.')
MODI = {'probe': (*EIN, 'true', False), 'einspielen': (*EIN, 'false', False),
        'ruecknahme_probe': (*RUE, 'true', True), 'ruecknahme': (*RUE, 'false', True)}


def paket(bs, art):
    modus, kurz, kopf2, probe, rueck = MODI[art]
    werte = ',\n'.join(zeile(b, rueck) for b in bs)
    return KOPF.format(modus=modus, probe=probe, modus_kurz=kurz, kopf2=kopf2, werte=werte, name=NAME)


def pakete(bs):
    return [(f'ganz_subtrahieren_{a}.sql', paket(bs, a)) for a in MODI]


def themen(pruefen):
    """Karte (5 Felder) und die 19 neuen Aufgaben in die Themen-Datei. Gibt die noch offenen Posten zurück."""
    snap = alt_snapshot()
    offen = []
    p = E.datei(THEMA)
    d = E.lesen(p)
    for it in ITEMS:
        e = E.etappe(d, it['lz'])
        neu = it['fn'](snap[it['fk']])
        if gleich(e.get(it['feld']), neu): continue
        assert gleich(e.get(it['feld']), snap[it['fk']]), (it['fk'], 'Themen-Datei weder alt noch neu')
        offen.append(it['fk'])
        if not pruefen: e[it['feld']] = neu
    da = {G._schluessel(a) for a in d['aufgaben']}
    fehlt = [a for a in G.NEU if G._schluessel(a) not in da]
    if fehlt: offen.append(f'{len(fehlt)} Aufgaben')
    if not pruefen:
        for a in fehlt: d['aufgaben'].append(json.loads(json.dumps(a)))
        ende = '\n' if p.read_text(encoding='utf-8').endswith('\n') else ''
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ende, encoding='utf-8')
    return offen


def fehlbilder(pruefen):
    """inhalte/plan/ganz-subtrahieren-fehlbilder.json (Format wie h3-luecken-t1-fehlbilder.json; Plätze erst nach dem Lesen der Datenbank)."""
    ziele = []
    for a in G.ALLE:
        ziele.append({'frage': a['f']['text'], 'thema': THEMA, 'lernkarte': a['l'], 'pool': a['p'], 'stufe': a['s'], 'typ': a.get('g'), 'antwortform': a['y'],
                      'platz': None, 'in_themen_datei': a in G.NEU, 'fehlbilder': G.FEHLBILD[a['f']['text']]})
    text = json.dumps({'stand': '2026-12-15', 'auftrag': 'helfer-ganz-subtrahieren',
                       'hinweis': 'Fehlbilder der 19 neuen Aufgaben (3 Test, 16 Übungen; in_themen_datei = steht schon in der Themen-Datei). antwort = falsche Antwort (zahl, luecken: Zahl; auswahl: Text der Option mit index, 0-basiert), luecke 1-basiert, '
                                  'c = Rechnung (exakt nachgerechnet beim Erzeugen), beschreibung = Rückmeldung an das Kind (Prüfauftrag, keine Diagnose). platz folgt aus der Datenbank (reihenfolge nach dem Einspielen).',
                       'aufgaben': ziele}, ensure_ascii=False, indent=1) + '\n'
    if pruefen: return FEHLBILD_DATEI.exists() and FEHLBILD_DATEI.read_text(encoding='utf-8') == text
    FEHLBILD_DATEI.write_text(text, encoding='utf-8')
    return True


def main():
    a = sys.argv[1:]
    if '--themen' in a:
        offen = themen('--pruefen' in a)
        if '--pruefen' in a:
            print(f'{len(ITEMS)} Karten-Felder und {len(G.NEU)} Aufgaben stehen in der Themen-Datei' if not offen else f'offen: {", ".join(offen)}')
            sys.exit(0 if not offen else 1)
        print(f'{len(offen)} Posten geschrieben'); return
    if '--fehlbilder' in a:
        ok = fehlbilder('--pruefen' in a)
        if '--pruefen' in a:
            print('Fehlbilder-Datei aktuell' if ok else 'Fehlbilder-Datei veraltet'); sys.exit(0 if ok else 1)
        return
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
        print(f"{it['thema']}/{it['lz']}  {it['feld']}  alt_md5={md5(jtext(snap[it['fk']]))}  neu_md5={md5(jtext(it['fn'](snap[it['fk']])))}")


if __name__ == '__main__':
    main()
