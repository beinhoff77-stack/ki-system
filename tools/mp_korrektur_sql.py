#!/usr/bin/env python3
"""MP-Paket KORREKTUR (C2): Einspiel-, Probe- und Rücknahme-SQL, die die 35 am 9.12.2026 eingespielten Aufgaben von Fassung 1 auf Fassung 2 des Mathe-Profis
(origin/mathe-profi badda422) bringen. Je Datei EIN do-Block, EINE Transaktion. Nicht ohne den ausdrücklichen Satz des Nutzers ausführen.

Was geändert wird (nur das, was sich zwischen Fassung 1 und 2 geändert hat; Kennungen, Plätze, Lösungen, Optionen, Lösungswege, Stufen bleiben):
  - Fragetext (schule.aufgabe.frage) von SM1-V001–V004, SM1-V018, SS1-V002, SS1-V003 (7 Aufgaben)
  - Tipp (schule.aufgabe.tipp) von SS1-V004, SS1-V020 (2 Aufgaben)
  - NEUE Fehlbilder (schule.aufgabe_fehlbild, nur INSERT) für die 9 Zahl-Aufgaben SS1-V005–V008, V014, V016–V019 (18 Zeilen)
  - NEUE Regelzuordnungen (schule.aufgabe_regel, nur INSERT) für 34 der 35 Aufgaben (SS1-V020 hat bewusst keine)
Weg: UPDATE der zwei Felder an der Aufgabe (nur bei diesen 9 Aufgaben) unter kurzer Entsperrung der Einheit (freigegeben -> geprueft -> freigegeben; aufgabe_schutz), sonst nur INSERT.
  Abweichung vom Vorbild der früheren Korrekturen (bestand_berichtigung1–8: Ersatz-Aufgabe + alte Aufgabe sperren): hier an Ort und Stelle, weil KEINE Aufgabe einen Versuch,
  eine Wiederholung, Rückmeldung, Mischausgabe, einen Test oder „nicht schwer“ hat (gelesen am 9.12.2026). Hängt bei Ausführung etwas an einer Aufgabe mit geändertem Text -> Abbruch.
Bindung: jede der 35 Aufgaben steht an ihrem Platz (Einheit, Platz, Lernkarte), freigegeben, und hat GENAU den Fassung-1-Zustand (Frage, Tipp, Lösung, Optionen, Lösungsweg, Stufe, Typ,
  Fehlbilder, Regel) – oder schon den Fassung-2-Zustand; Mischzustand = Abbruch. Einheiten GENAU 'freigegeben'. Läuft vor oder nach dem Paket NACHTRAG gleich.
Aufruf: python3 -I tools/mp_korrektur_sql.py [--pruefen]   schreibt (prüft) tools/tests/aus/korrektur_{einspielen,probe,ruecknahme}.sql und die Migration 20270108_mp_korrektur.sql.
"""
import hashlib
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import mp_pakete_sql as M  # noqa: E402

AUS = M.AUS
MIG = M.MIG
MIGRATION = '20270108_mp_korrektur.sql'
T = 'KORREKTUR'
REFERENZEN = (('versuch', 'aufgabe_id'), ('wiederholung', 'aufgabe_id'), ('rueckmeldung', 'aufgabe_id'), ('misch_ausgabe', 'aufgabe_id'),
              ('aufgabe_vtest', 'aufgabe_id'), ('aufgabe_vtest', 'ersetzt_test'), ('aufgabe_nicht_schwer', 'aufgabe_id'))


def eintraege():
    """Die 35 Aufgaben: Fassung 1 (eingespielt) und Fassung 2 nebeneinander."""
    out = []
    for qk in ('sm1', 'ss1'):
        z1, _ = M.zeilen(qk)           # Fassung 1 (tools/tests/fassung1)
        z2, _ = M.zeilen(qk, M.MP)     # Fassung 2 (inhalte/mathe-profi)
        f2 = {x['k']: x for x in z2}
        for x in z1:
            y = f2[x['k']]
            assert (x['e'], x['r'], x['lz'], x['t']) == (y['e'], y['r'], y['lz'], y['t']), x['k']
            gleich = ('s', 'g', 'y', 'a', 'o', 'w', 'l', 't', 'p', 'form', 'zaehlt', 'c')
            for f in gleich:
                assert x['a'].get(f) == y['a'].get(f), (x['k'], f)   # Lösung, Optionen, Lösungsweg, Stufe, Typ unverändert
            assert x['a']['f'].keys() == {'text'} and y['a']['f'].keys() == {'text'}, x['k']
            assert x['regel'] is None, x['k']                        # Fassung 1 hatte nirgends eine Regel
            assert x['fb'] == [] or (len(x['fb']) == len(y['fb']) and all({k: v for k, v in u.items() if k != 'text'} == {k: v for k, v in w.items() if k != 'text'} for u, w in zip(x['fb'], y['fb']))), x['k']   # neue Fehlbilder kommen nur dazu; vorhandene ändern höchstens ihren Text
            out.append({'k': x['k'], 'e': x['e'], 'r': x['r'], 'lz': x['lz'], 't': x['t'], 'max_r': x['max_r'],
                        'f1': x['a']['f'], 'f2': y['a']['f'], 'h1': x['a'].get('h'), 'h2': y['a'].get('h'),
                        'b1': x['fb'], 'b2': y['fb'], 'g1': None, 'g2': y['regel'],
                        'rest': {'y': x['a']['y'], 's': x['a']['s'], 'o': x['a']['o'], 'a': x['a'].get('a'), 'w': x['a'].get('w'), 'form': x['a'].get('form'), 'zaehlt': x['a']['zaehlt']}})
    assert len(out) == 35
    for x in out:
        assert x['f1'] != x['f2'] or x['h1'] != x['h2'] or x['b1'] != x['b2'] or x['g1'] != x['g2'], x['k']
    assert sorted(x['k'] for x in out if x['b1'] and x['b1'] != x['b2']) == ['SM1-V001', 'SM1-V009']   # live Fehlbilder, nur Text (beschreibung) geändert
    return out


def zahlen(es):
    return {'fb_text': sum(1 for x in es if x['b1'] and x['b1'] != x['b2']), 'text_frage': sum(1 for x in es if x['f1'] != x['f2']), 'text_tipp': sum(1 for x in es if x['h1'] != x['h2']),
            'fehlbilder': sum(len(x['b2']) - len(x['b1']) for x in es), 'regeln': sum(1 for x in es if x['g2'])}


def fp(x, f, h):
    """Fingerabdruck einer Aufgabe wie schule.mp_fpa() (SQL, unten) – nur aus Text-Feldern, damit die jsonb-Darstellung nicht eingeht. f = Frage-Objekt, h = Tipp."""
    rest, e, r, lz = x['rest'], x['e'], x['r'], x['lz']
    assert set(f) == {'text'} and set(rest['o']) <= {'wert', 'index'}, x['k']
    o = rest['o']
    teile = [f['text'], h, rest['w'], json.dumps(o['wert']) if 'wert' in o else None, json.dumps(o['index']) if 'index' in o else None,
             '\x1e'.join(rest['a']) if rest['a'] is not None else None, str(rest['s']), rest['y'], lz, rest['form'], rest['zaehlt'], 'uebung', 'true', str(e), str(r), '{}', '{}']
    return hashlib.md5('\x1f'.join(t for t in teile if t is not None).encode('utf-8')).hexdigest()[:16]


FPA = """create or replace function pg_temp.mp_fpa(a schule.aufgabe) returns text language sql immutable as $f$
  select left(md5(concat_ws(chr(31), a.frage->>'text', a.tipp, a.loesungsweg, a.loesung->>'wert', a.loesung->>'index',
    (select string_agg(t.x, chr(30) order by t.o) from jsonb_array_elements_text(a.antworten) with ordinality t(x, o)), a.stufe::text, a.antworttyp, a.variante_gruppe, a.form, a.zaehlt, a.pool,
    a.freigegeben::text, a.einheit_id::text, a.reihenfolge::text, (a.frage - 'text')::text, (a.loesung - 'wert' - 'index')::text)), 16) $f$;"""


def paket(modus):
    es = eintraege()
    probe, rueck = modus == 'probe', modus == 'ruecknahme'
    a, b = ('2', '1') if rueck else ('1', '2')   # von -> ziel (Einspielen/Probe: F1 -> F2; Rücknahme: F2 -> F1)
    z = zahlen(es)
    chg = [x for x in es if x['f1'] != x['f2'] or x['h1'] != x['h2']]
    upd = [x for x in es if x['b1'] and x['b1'] != x['b2']]   # live Fehlbilder, nur beschreibung geändert
    ins = [x for x in es if not x['b1'] and x['b2']]
    vt = [[x['e'], x['r'], fp(x, x['f1'], x['h1']), '' if fp(x, x['f1'], x['h1']) == fp(x, x['f2'], x['h2']) else fp(x, x['f2'], x['h2'])] for x in es]
    vx = [[x['e'], x['r'], x['f' + b]['text'] if x['f1'] != x['f2'] else None, x['h' + b] if x['h1'] != x['h2'] else None] for x in chg]
    vf = [[x['e'], x['r'], [[f['nr'], f['art'], f.get('luecke'), str(f['wert']), f['text'], f.get('fehlbild'), f.get('regel')] for f in x['b2']]] for x in ins]
    vu = [[x['e'], x['r'], [[f['nr'], f['art'], f.get('luecke'), str(f['wert']), f['text'], f.get('fehlbild'), f.get('regel'), g['text']] for f, g in zip(x['b1'], x['b2'])]] for x in upd]
    vg = {}
    for x in es:
        if x['g2']: vg.setdefault(x['g2'], []).append(f"{x['e']}:{x['r']}")
    toggle = sorted({x['e'] for x in es}) if rueck else sorted({x['e'] for x in chg + upd})
    einh = sorted({(x['e'], x['t']) for x in es})
    dj = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    assert all('$mpj$' not in dj(o) for o in (vt, vx, vf, vu, vg))
    if rueck:
        von, ziel = ('txt2 and rg2 and fb2', 'txt1 and rg1 and fb1')
    else:
        von, ziel = ('txt1 and rg1 and fb1', 'txt2 and rg2 and fb2')
    ez = 'F2' if rueck else 'F1'; zz = 'F1' if rueck else 'F2'
    titel = {'einspielen': 'Einspielen; Probelauf = v_probe true', 'probe': 'Einspielen; Probelauf = v_probe true', 'ruecknahme': 'Rücknahme'}[modus]
    nfb = sum(len(v[2]) for v in vf)
    ok_ids = "select id from mp_t" if rueck else "select id from mp_t where chg"
    bew = '' if rueck else """  for r in select t.id, t.e, t.r, m.nr, m.art, m.luecke, m.wert from mp_f m join mp_t t on t.e = m.e and t.r = m.r order by t.id, m.nr loop
    select * into ag from schule.aufgabe where id = r.id;
    v_v := schule.fehlbild_probeantwort(ag, r.art, r.luecke::int, r.wert); v_b := schule.antwort_bewerten(ag, v_v);
    if not coalesce((v_b->>'format_ok')::boolean, false) or coalesce((v_b->>'richtig')::boolean, true) then fehler := fehler || format('Einheit %s Platz %s Fehlbild %s: %s nicht gültig und falsch', r.e, r.r, r.nr, v_v);
    elsif schule.fehlbild_finden(ag, v_v) is distinct from r.nr then fehler := fehler || format('Einheit %s Platz %s Fehlbild %s nicht wiedererkannt', r.e, r.r, r.nr); end if;
  end loop;
"""
    s = f"""-- {T} ({titel}): die 35 am 9.12.2026 eingespielten SM1-A/SS1-A-Aufgaben {'Fassung 2 -> Fassung 1 (Rücknahme)' if rueck else 'Fassung 1 -> Fassung 2'} des Mathe-Profis. tools/mp_korrektur_sql.py, Test tools/tests/mp_nachtrag_test.py.
-- Schreibt: {len(chg)} Aufgaben (frage/tipp) und {len(upd)} Fehlbild-Zeilen (nur beschreibung), UPDATE unter kurzer Entsperrung der Einheit, {nfb} Fehlbilder und {z['regeln']} Regeln ({'gelöscht' if rueck else 'INSERT'}). Nicht ohne den Satz des Nutzers.
-- Bindung: je Aufgabe (Einheit, Platz) 16-Zeichen-Fingerabdruck über Frage, Tipp, Lösungsweg, Lösung, Optionen, Stufe, Typ, Karte, Form = {ez} (oder schon {zz}); Einheiten genau 'freigegeben'; gemischt/abweichend/Verweis (Versuch usw.) = Abbruch, nichts geändert.
-- Daten: v_t [Einheit, Platz, Fingerabdruck F1, F2 (leer = gleich)]; v_x [Einheit, Platz, Frage|null, Tipp|null] (Zieltext); v_f neue Fehlbilder [Einheit, Platz, [[nr, art, Lücke, Wert, Text, Kennung, Regel]]]; v_u vorhandene Fehlbilder, Text neu [Einheit, Platz, [[nr, art, Lücke, Wert, Text F1, Kennung, Regel, Text F2]]]; v_g Regel -> ["Einheit:Platz"].
do $mp$
declare
  v_t constant jsonb := $mpj${dj(vt)}$mpj$;
  v_x constant jsonb := $mpj${dj(vx)}$mpj$;
  v_f constant jsonb := $mpj${dj(vf)}$mpj$;
  v_u constant jsonb := $mpj${dj(vu)}$mpj$;
  v_g constant jsonb := $mpj${dj(vg)}$mpj$;
  v_probe constant boolean := {'true' if probe else 'false'};
  r record; q record; ag schule.aufgabe; fehler text[] := '{{}}'; v_n int; v_zu text; v_rest text; v_ein jsonb; v_fb0 bigint; v_rg0 bigint; v_b jsonb; v_v jsonb; v_ref bigint; v_k int; v_upd int := 0; v_c int := 0; v_d int;
begin
  perform set_config('lock_timeout', '3s', true); perform set_config('statement_timeout', '120s', true);
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null
     or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null then
    raise exception '{T} ABBRUCH – nichts geändert: Voraussetzung fehlt (RB-S)'; end if;
  {FPA}
  create temp table mp_p on commit drop as select (x->>0)::bigint e, (x->>1)::int r, x->>2 f1, coalesce(nullif(x->>3, ''), x->>2) f2 from jsonb_array_elements(v_t) x;
  create temp table mp_x on commit drop as select (x->>0)::bigint e, (x->>1)::int r, x->>2 frage, x->>3 tipp from jsonb_array_elements(v_x) x;
  create temp table mp_f on commit drop as select (x->>0)::bigint e, (x->>1)::int r, (y->>0)::smallint nr, y->>1 art, (y->>2)::smallint luecke, y->>3 wert, y->>4 txt, y->>5 fehlbild, y->>6 regel
    from jsonb_array_elements(v_f) x, jsonb_array_elements(x->2) y;
  create temp table mp_u on commit drop as select (x->>0)::bigint e, (x->>1)::int r, (y->>0)::smallint nr, y->>1 art, (y->>2)::smallint luecke, y->>3 wert, y->>4 t1, y->>7 t2, y->>5 fehlbild, y->>6 regel
    from jsonb_array_elements(v_u) x, jsonb_array_elements(x->2) y;
  create temp table mp_g on commit drop as select (split_part(p, ':', 1))::bigint e, (split_part(p, ':', 2))::int r, g.key regel from jsonb_each(v_g) g, jsonb_array_elements_text(g.value) p;
  create temp table mp_t (e bigint, r int, id bigint, chg boolean, txt1 boolean, txt2 boolean, rg1 boolean, rg2 boolean, fb1 boolean, fb2 boolean) on commit drop;
  create function pg_temp.mp_fbs(i bigint) returns text language sql as $f$ select string_agg(concat_ws(chr(31), y.nr, y.art, y.luecke, y.wert, y.beschreibung, y.fehlbild, y.regel), chr(30) order by y.nr) from schule.aufgabe_fehlbild y where y.aufgabe_id = i $f$;
  create function pg_temp.mp_fuellen() returns void language plpgsql as $f$ begin
    truncate mp_t;
    insert into mp_t select p.e, p.r, a.id, exists (select 1 from mp_x x where x.e = p.e and x.r = p.r) or exists (select 1 from mp_u x where x.e = p.e and x.r = p.r), pg_temp.mp_fpa(a) = p.f1, pg_temp.mp_fpa(a) = p.f2,
      not exists (select 1 from schule.aufgabe_regel g where g.aufgabe_id = a.id),
      coalesce((select g.regel from schule.aufgabe_regel g where g.aufgabe_id = a.id), '') = coalesce((select m.regel from mp_g m where m.e = p.e and m.r = p.r), ''),
      case when exists (select 1 from mp_f m where m.e = p.e and m.r = p.r) then not exists (select 1 from schule.aufgabe_fehlbild y where y.aufgabe_id = a.id)
        when exists (select 1 from mp_u m where m.e = p.e and m.r = p.r) then pg_temp.mp_fbs(a.id) = (select string_agg(concat_ws(chr(31), m.nr, m.art, m.luecke, m.wert, m.t1, m.fehlbild, m.regel), chr(30) order by m.nr) from mp_u m where m.e = p.e and m.r = p.r) else true end,
      case when exists (select 1 from mp_f m where m.e = p.e and m.r = p.r) then pg_temp.mp_fbs(a.id) = (select string_agg(concat_ws(chr(31), m.nr, m.art, m.luecke, m.wert, m.txt, m.fehlbild, m.regel), chr(30) order by m.nr) from mp_f m where m.e = p.e and m.r = p.r)
        when exists (select 1 from mp_u m where m.e = p.e and m.r = p.r) then pg_temp.mp_fbs(a.id) = (select string_agg(concat_ws(chr(31), m.nr, m.art, m.luecke, m.wert, m.t2, m.fehlbild, m.regel), chr(30) order by m.nr) from mp_u m where m.e = p.e and m.r = p.r) else true end
      from mp_p p join schule.aufgabe a on a.einheit_id = p.e and a.reihenfolge = p.r;
  end $f$;
  create function pg_temp.mp_rest() returns text language sql as $f$ select md5(concat_ws('#',
    (select md5(coalesce(string_agg(to_jsonb(a)::text, '|' order by a.id), '')) from schule.aufgabe a where a.id not in (select id from mp_t where chg)),
    (select md5(coalesce(string_agg((to_jsonb(a) - 'frage' - 'tipp')::text, '|' order by a.id), '')) from schule.aufgabe a where a.id in (select id from mp_t where chg)),
    (select md5(coalesce(string_agg(to_jsonb(y)::text, '|' order by y.aufgabe_id, y.nr), '')) from schule.aufgabe_fehlbild y where y.aufgabe_id not in (select t.id from mp_t t join (select e, r from mp_f union select e, r from mp_u) m on m.e = t.e and m.r = t.r)),
    (select md5(coalesce(string_agg((to_jsonb(y) - 'beschreibung')::text, '|' order by y.aufgabe_id, y.nr), '')) from schule.aufgabe_fehlbild y where y.aufgabe_id in (select t.id from mp_t t join mp_u m on m.e = t.e and m.r = t.r)),
    (select md5(coalesce(string_agg(to_jsonb(g)::text, '|' order by g.aufgabe_id), '')) from schule.aufgabe_regel g where g.aufgabe_id not in (select t.id from mp_t t join mp_g m on m.e = t.e and m.r = t.r)),
    (select md5(coalesce(string_agg(to_jsonb(en)::text, '|' order by en.id), '')) from schule.einheit en))) $f$;
  -- Einheiten genau 'freigegeben' (Sperre bis zum Ende)
  for r in select * from (values {', '.join(f"({e}, '{t}')" for e, t in einh)}) y(e, t) loop
    perform 1 from schule.einheit en join schule.thema th on th.id = en.thema_id where en.id = r.e and th.schluessel = r.t and en.status = 'freigegeben' for share of en;
    if not found then fehler := fehler || format('Einheit %s gehört nicht zu %s oder ist nicht freigegeben (Status: %s)', r.e, r.t, coalesce((select en.status from schule.einheit en where en.id = r.e), 'fehlt')); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(fehler, ' | '); end if;
  -- Zustand: alle 35 genau {ez} (tun) oder alle genau {zz} (fertig), sonst Abbruch
  perform pg_temp.mp_fuellen();
  select count(*), count(*) filter (where {von}), count(*) filter (where {ziel}) into v_n, v_k, v_upd from mp_t;
  if v_n <> {len(es)} or (select count(distinct id) from mp_t) <> {len(es)} then raise exception '{T} ABBRUCH – nichts geändert: % von {len(es)} Aufgaben an ihren Plätzen gefunden', v_n; end if;
  v_zu := case when v_k = {len(es)} then 'tun' when v_upd = {len(es)} then 'fertig' end;
  if v_zu is null then raise exception '{T} ABBRUCH – nichts geändert: weder alle Fassung {ez[1:]} noch alle Fassung {zz[1:]} (Teilstand oder abweichend); weder-noch: %',
    (select string_agg(format('%s:%s [Text %s/%s Regel %s/%s Fehlbilder %s/%s]', e, r, txt1, txt2, rg1, rg2, fb1, fb2), ' ') from mp_t where not ({von}) and not ({ziel})); end if;
  if v_zu = 'tun' then   -- Verweise an Aufgaben mit {'(Rücknahme: allen 35)' if rueck else 'geändertem Text'} -> Abbruch
    for q in select tab, col from (values {', '.join(f"('{t}', '{c}')" for t, c in REFERENZEN)}) y(tab, col) loop
      if to_regclass('schule.' || q.tab) is not null then
        execute format('select count(*) from schule.%I where %I in ({ok_ids})', q.tab, q.col) into v_ref;
        if v_ref > 0 then fehler := fehler || format('%s.%s: %s Verweise', q.tab, q.col, v_ref); end if; end if;
    end loop;
    if cardinality(fehler) > 0 then raise exception '{T} ABBRUCH – nichts geändert: % (schon in Gebrauch: Ersatz-Aufgabe, von Hand)', array_to_string(fehler, ' | '); end if;
  end if;
  v_rest := pg_temp.mp_rest(); select count(*) into v_fb0 from schule.aufgabe_fehlbild; select count(*) into v_rg0 from schule.aufgabe_regel;
  if v_zu = 'tun' then
    for r in select e from unnest(array{toggle}::bigint[]) e order by e loop
      select to_jsonb(en) into v_ein from schule.einheit en where en.id = r.e;
      update schule.einheit set status = 'geprueft' where id = r.e;   -- aufgabe_schutz, regelbezug_schutz
      update schule.aufgabe a set frage = case when x.frage is null then a.frage else jsonb_build_object('text', x.frage) end, tipp = coalesce(x.tipp, a.tipp)
        from mp_x x join mp_t t on t.e = x.e and t.r = x.r where a.id = t.id and t.e = r.e;
{"      delete from schule.aufgabe_fehlbild where aufgabe_id in (select t.id from mp_t t join mp_f m on m.e = t.e and m.r = t.r where t.e = r.e);" + chr(10) + "      delete from schule.aufgabe_regel where aufgabe_id in (select t.id from mp_t t join mp_g m on m.e = t.e and m.r = t.r where t.e = r.e);" if rueck else ""}
      update schule.aufgabe_fehlbild y set beschreibung = m.t{b} from mp_u m join mp_t t on t.e = m.e and t.r = m.r where y.aufgabe_id = t.id and y.nr = m.nr and t.e = r.e and m.t1 <> m.t2;
      get diagnostics v_d = row_count; v_c := v_c + v_d;
      update schule.einheit set status = 'freigegeben' where id = r.e;
      if (select to_jsonb(en) from schule.einheit en where en.id = r.e) is distinct from v_ein then fehler := fehler || format('Einheit %s: Zeile nach der Entsperrung verändert', r.e); end if;
    end loop;
{"" if rueck else """    insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel) select t.id, m.nr, m.art, m.luecke, m.wert, m.txt, m.fehlbild, m.regel from mp_f m join mp_t t on t.e = m.e and t.r = m.r;
    insert into schule.aufgabe_regel (aufgabe_id, regel) select t.id, m.regel from mp_g m join mp_t t on t.e = m.e and t.r = m.r;
"""}  end if;
  -- Selbstprüfung: alle 35 im Zielzustand, genau diese Zeilenzahlen, alles Übrige unverändert, Fehlbilder bewertet
  perform pg_temp.mp_fuellen();
  if (select count(*) filter (where {ziel}) from mp_t) <> {len(es)} then fehler := fehler || 'nicht alle 35 Aufgaben im Zielzustand'; end if;
  if (select count(*) from schule.aufgabe_fehlbild) - v_fb0 <> {'-' if rueck else ''}(case when v_zu = 'tun' then {nfb} else 0 end) or (select count(*) from schule.aufgabe_regel) - v_rg0 <> {'-' if rueck else ''}(case when v_zu = 'tun' then (select count(*) from mp_g) else 0 end) then
    fehler := fehler || 'Zeilenzahl Fehlbilder/Regeln nicht wie erwartet'; end if;
  if v_c <> (case when v_zu = 'tun' then {len(upd)} else 0 end) then fehler := fehler || format('%s statt {len(upd)} Fehlbild-Zeilen geändert', v_c); end if;
  if pg_temp.mp_rest() is distinct from v_rest then fehler := fehler || 'andere Aufgaben, Fehlbilder, Regeln oder Einheiten verändert'; end if;
{bew}  if cardinality(fehler) > 0 then raise exception '{T} ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:20], ' | '); end if;
  if v_probe then raise exception '{T} PROBELAUF bestanden – Zustand %, ALLES zurückgerollt (nichts geändert)', v_zu; end if;
  raise notice '{T} %', case v_zu when 'tun' then '{'zurückgenommen' if rueck else 'korrigiert'}: {len(chg)} Texte, {len(upd)} Fehlbild-Texte, {nfb} Fehlbilder, {z['regeln']} Regeln' else '{'schon zurückgenommen' if rueck else 'schon korrigiert'}, nichts geändert' end;
end $mp$;
"""
    return s


def dateien():
    d = {AUS / f'korrektur_{m}.sql': paket(m) for m in ('einspielen', 'probe', 'ruecknahme')}
    d[MIG / MIGRATION] = d[AUS / 'korrektur_einspielen.sql']
    return d


def main(argv):
    pruefen = '--pruefen' in argv
    falsch = 0
    for pfad, inhalt in dateien().items():
        if pruefen:
            if not pfad.exists() or pfad.read_text(encoding='utf-8') != inhalt:
                print('ABWEICHUNG', pfad.relative_to(WURZEL)); falsch += 1
        else:
            pfad.write_text(inhalt, encoding='utf-8')
            print(f'| `{pfad.relative_to(WURZEL)}` | {len(inhalt.encode())} | `{M.md5(inhalt)}` |')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
