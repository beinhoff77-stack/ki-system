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
            assert x['fb'] == [] or x['fb'] == y['fb'], x['k']       # neue Fehlbilder kommen nur dazu
            out.append({'k': x['k'], 'e': x['e'], 'r': x['r'], 'lz': x['lz'], 't': x['t'], 'max_r': x['max_r'],
                        'f1': x['a']['f'], 'f2': y['a']['f'], 'h1': x['a'].get('h'), 'h2': y['a'].get('h'),
                        'b1': x['fb'], 'b2': y['fb'], 'g1': None, 'g2': y['regel'],
                        'rest': {'y': x['a']['y'], 's': x['a']['s'], 'o': x['a']['o'], 'a': x['a'].get('a'), 'w': x['a'].get('w'), 'form': x['a'].get('form'), 'zaehlt': x['a']['zaehlt']}})
    assert len(out) == 35
    for x in out:
        assert x['f1'] != x['f2'] or x['h1'] != x['h2'] or x['b1'] != x['b2'] or x['g1'] != x['g2'], x['k']
    return out


def zahlen(es):
    return {'text_frage': sum(1 for x in es if x['f1'] != x['f2']), 'text_tipp': sum(1 for x in es if x['h1'] != x['h2']),
            'fehlbilder': sum(len(x['b2']) - len(x['b1']) for x in es), 'regeln': sum(1 for x in es if x['g2'])}


def paket(modus):
    es = eintraege()
    probe, rueck = modus == 'probe', modus == 'ruecknahme'
    # von -> ziel: Einspielen/Probe: Fassung 1 -> 2; Rücknahme: Fassung 2 -> 1
    a, b = ('2', '1') if rueck else ('1', '2')
    z = zahlen(es)
    items = [{'nr': i + 1, 'k': x['k'], 'e': x['e'], 't': x['t'], 'max_r': x['max_r'], 'r': x['r'], 'lz': x['lz'], 'fv': x['f' + a], 'fz': x['f' + b], 'hv': x['h' + a], 'hz': x['h' + b],
              'bv': x['b' + a], 'bz': x['b' + b], 'gv': x['g' + a], 'gz': x['g' + b], 'rest': x['rest']} for i, x in enumerate(es)]
    einheiten = sorted({(x['e'], x['t']) for x in es})
    text_e = sorted({x['e'] for x in es if x['f1'] != x['f2'] or x['h1'] != x['h2']})
    toggle = [e for e, _ in einheiten] if rueck else text_e   # Rücknahme löscht Fehlbilder/Regeln (regelbezug_schutz) -> alle Einheiten; Einspielen: nur die mit Textänderung
    js = json.dumps(items, ensure_ascii=False, separators=(',', ':'))
    bj = json.dumps({'einheiten': [{'e': e, 't': t} for e, t in einheiten], 'toggle': [{'e': e} for e in toggle]}, ensure_ascii=False, separators=(',', ':'))
    assert '$mpj$' not in js + bj and '$mp$' not in js and '$mph$' not in M.HILFEN
    titel = {'einspielen': 'Einspielen', 'probe': 'Probelauf – rollt am Ende ALLES zurück', 'ruecknahme': 'Rücknahme'}[modus]
    s = f"""-- {T} Korrektur der 35 am 9.12.2026 eingespielten Aufgaben SM1-A/SS1-A auf Fassung 2 des Mathe-Profis ({titel}). Erzeugt von tools/mp_korrektur_sql.py – nicht von Hand ändern. Test: tools/tests/mp_nachtrag_test.py.
-- {'RÜCKNAHME: Fassung 2 -> Fassung 1 (Frage/Tipp zurück, die ' + str(z['fehlbilder']) + ' neuen Fehlbilder und ' + str(z['regeln']) + ' Regelzuordnungen gelöscht).' if rueck else 'Fassung 1 -> Fassung 2.'}
--   Fragetext: {z['text_frage']} Aufgaben (SM1-V001–V004, SM1-V018, SS1-V002, SS1-V003); Tipp: {z['text_tipp']} Aufgaben (SS1-V004, SS1-V020); neue Fehlbilder: {z['fehlbilder']} (SS1-V005–V008, V014, V016–V019); Regelzuordnungen: {z['regeln']}.
--   Geändert wird sonst nichts: Kennungen, Plätze, Lösungen, Optionen, Lösungswege, Stufen, Typen, Karten, Stufenzahlen bleiben. Quelle Fassung 2: inhalte/mathe-profi/{{schwer-1,schulsprache-1}} (badda422), Fassung 1: tools/tests/fassung1.
-- BINDUNG (Abbruch „nichts geändert“): Einheiten GENAU 'freigegeben'; jede Aufgabe an ihrem Platz mit genau dem Zustand {'Fassung 2' if rueck else 'Fassung 1'} (Frage, Tipp, Lösung, Optionen, Lösungsweg, Stufe, Typ, Fehlbilder, Regel) –
--   alle schon {'Fassung 1' if rueck else 'Fassung 2'}: „{'schon zurückgenommen' if rueck else 'schon korrigiert'}, nichts geändert“; gemischt oder abweichend: Abbruch. Hängt ein Versuch/eine Wiederholung/Rückmeldung/Mischausgabe/ein Test/„nicht schwer“ an
--   {'einer der 35 Aufgaben' if rueck else 'einer Aufgabe mit geändertem Text'}, bricht das Paket ab (dann Ersatz-Aufgabe statt Änderung: von Hand entscheiden).
-- Weg: {'Einheit kurz auf geprueft und zurück (aufgabe_schutz, regelbezug_schutz), Text zurück, Fehlbilder/Regeln gelöscht.' if rueck else 'Fragetext/Tipp der ' + str(len(set(x["k"] for x in es if x["f1"] != x["f2"] or x["h1"] != x["h2"]))) + ' Aufgaben per UPDATE unter kurzer Entsperrung der Einheit (freigegeben -> geprueft -> freigegeben, Einheitszeile danach unverändert); Fehlbilder und Regeln nur INSERT.'}
-- PRÜFUNGEN: alle übrigen Felder der 35 Aufgaben unverändert; Fehlbilder an der Datenbank nachgeprüft (fehlbild_probeantwort, antwort_bewerten falsch, fehlbild_finden); Lösung richtig bewertet, Auswahl: genau die Soll-Option;
--   Fingerabdrücke aller übrigen Daten gleich; Karten-Regeln und Übungen je Karte gleich; je Kind Stufen, Schuljahr, Ziel, nachbessern gleich. Eine Transaktion, lock_timeout 3 s, statement_timeout 300 s.
-- Reihenfolge zum Paket NACHTRAG egal. Rücknahme: tools/tests/aus/korrektur_ruecknahme.sql.
do $mp$
declare
  v_d constant jsonb := $mpj${js}$mpj$::jsonb;
  v_bind constant jsonb := $mpj${bj}$mpj$::jsonb;
  v_probe constant boolean := {'true' if probe else 'false'};
  x jsonb; f jsonb; it jsonb; r record; q record; ag schule.aufgabe; fehler text[] := '{{}}'; v_stop text[] := '{{}}'; v_n int; v_id bigint; v_zustand text; v_b jsonb; v_v jsonb;
  v_fp text; v_reg_vor jsonb; v_reg_nach jsonb; v_kind_vor jsonb; v_kind_nach jsonb; v_vp jsonb := '[]'::jsonb; v_kurz jsonb; v_takt_vor jsonb; v_takt_nach jsonb;
  v_ids bigint[]; v_ref bigint; v_einheit jsonb; v_n_von int := 0; v_n_ziel int := 0; v_upd int := 0; v_ins_fb int := 0; v_ins_rg int := 0; v_del_fb int := 0; v_del_rg int := 0;
  v_fb_vor bigint; v_fb_nach bigint; v_rg_vor bigint; v_rg_nach bigint; fr_v boolean; fr_z boolean; tp_v boolean; tp_z boolean; fb_v boolean; fb_z boolean; rg_v boolean; rg_z boolean; v_pruef int := 0;
begin
  perform set_config('lock_timeout', '3s', true); perform set_config('statement_timeout', '300s', true);
  -- 0. Vorbedingungen
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null
     or to_regprocedure('schule.aufgabe_zaehlt(schule.aufgabe)') is null
     or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null
     or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.karte_ziel(bigint, text)') is null then
    raise exception '{T} ABBRUCH – nichts geändert: Voraussetzung fehlt (RB-S, antwort_bewerten, karte_ziel)'; end if;
  create temp table if not exists mp_zeile (nr int primary key, k text, e bigint, t text, max_r int, r int, lz text, regel text, fb jsonb, a jsonb) on commit drop;
  create temp table if not exists mp_neu (id bigint primary key, nr int) on commit drop;
  create temp table if not exists mp_vor (id bigint primary key, j jsonb) on commit drop;
  truncate mp_zeile; truncate mp_neu; truncate mp_vor;   -- nur die Hilfstabellen dieser Sitzung
  insert into mp_zeile select (z->>'nr')::int, z->>'k', (z->>'e')::bigint, z->>'t', (z->>'max_r')::int, (z->>'r')::int, z->>'lz', z->>'gz', z->'bz', z from jsonb_array_elements(v_d) z;
  execute $mph${M.HILFEN}$mph$;
  create or replace function pg_temp.mp_fbtxt(p jsonb) returns text language sql immutable as $f$
    select coalesce(string_agg(concat_ws('~', y->>'nr', y->>'art', coalesce(y->>'luecke', ''), y->>'wert', y->>'text', coalesce(y->>'fehlbild', ''), coalesce(y->>'regel', '')), '|' order by (y->>'nr')::int), '')
      from jsonb_array_elements(p) y $f$;
  create or replace function pg_temp.mp_fbdb(p bigint) returns text language sql stable as $f$
    select coalesce(string_agg(concat_ws('~', y.nr, y.art, coalesce(y.luecke::text, ''), y.wert, y.beschreibung, coalesce(y.fehlbild, ''), coalesce(y.regel, '')), '|' order by y.nr), '')
      from schule.aufgabe_fehlbild y where y.aufgabe_id = p $f$;
  -- 1. Einheiten: GENAU 'freigegeben' (Sperre bis zum Ende)
  for r in select * from jsonb_to_recordset(v_bind->'einheiten') as y(e bigint, t text) order by e loop
    perform 1 from schule.einheit en join schule.thema th on th.id = en.thema_id where en.id = r.e and th.schluessel = r.t and en.status = 'freigegeben' for share of en;
    if not found then
      fehler := fehler || format('Einheit %s gehört nicht zu %s oder ist nicht freigegeben (Status: %s)', r.e, r.t, coalesce((select en.status from schule.einheit en where en.id = r.e), 'nicht vorhanden')); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(fehler[1:30], ' | '); end if;
  -- 2. Zustand je Aufgabe: genau „von“ ({'Fassung 2' if rueck else 'Fassung 1'}) oder genau „ziel“ ({'Fassung 1' if rueck else 'Fassung 2'}), sonst Abbruch
  for r in select z.nr, z.k, z.e, z.r, z.lz, z.a it from mp_zeile z order by z.nr loop
    it := r.it;
    select count(*), min(t.id) into v_n, v_id from schule.aufgabe t where t.einheit_id = r.e and t.reihenfolge = r.r;
    if v_n <> 1 then fehler := fehler || format('%s: an Platz %s in Einheit %s liegen %s Aufgaben statt 1', r.k, r.r, r.e, v_n); continue; end if;
    select * into ag from schule.aufgabe t where t.id = v_id;
    if ag.pool <> 'uebung' or not ag.freigegeben or ag.variante_gruppe is distinct from r.lz or ag.antworttyp is distinct from it#>>'{{rest,y}}' or ag.stufe is distinct from (it#>>'{{rest,s}}')::smallint
       or ag.loesung is distinct from it#>'{{rest,o}}' or ag.antworten is distinct from nullif(it#>'{{rest,a}}', 'null'::jsonb) or ag.loesungsweg is distinct from it#>>'{{rest,w}}'
       or ag.form is distinct from it#>>'{{rest,form}}' or ag.zaehlt is distinct from it#>>'{{rest,zaehlt}}' then
      fehler := fehler || format('%s: Aufgabe %s ist nicht die eingespielte (Lernkarte, Typ, Stufe, Lösung, Optionen, Lösungsweg, Form oder Zählung weichen ab)', r.k, v_id); continue; end if;
    fr_v := ag.frage = it->'fv'; fr_z := ag.frage = it->'fz';
    tp_v := ag.tipp is not distinct from it->>'hv'; tp_z := ag.tipp is not distinct from it->>'hz';
    fb_v := pg_temp.mp_fbdb(v_id) = pg_temp.mp_fbtxt(it->'bv'); fb_z := pg_temp.mp_fbdb(v_id) = pg_temp.mp_fbtxt(it->'bz');
    rg_v := (select g.regel from schule.aufgabe_regel g where g.aufgabe_id = v_id) is not distinct from it->>'gv';
    rg_z := (select g.regel from schule.aufgabe_regel g where g.aufgabe_id = v_id) is not distinct from it->>'gz';
    if fr_v and tp_v and fb_v and rg_v then v_n_von := v_n_von + 1;
    elsif fr_z and tp_z and fb_z and rg_z then v_n_ziel := v_n_ziel + 1;
    else fehler := fehler || format('%s: Aufgabe %s hat weder genau den Zustand %s noch %s (Frage %s, Tipp %s, Fehlbilder %s, Regel %s)', r.k, v_id,
                                    '{'Fassung 2' if rueck else 'Fassung 1'}', '{'Fassung 1' if rueck else 'Fassung 2'}', case when fr_v then 'von' when fr_z then 'ziel' else 'ANDERS' end,
                                    case when tp_v then 'von' when tp_z then 'ziel' else 'ANDERS' end, case when fb_v then 'von' when fb_z then 'ziel' else 'ANDERS' end,
                                    case when rg_v then 'von' when rg_z then 'ziel' else 'ANDERS' end); end if;
    insert into mp_neu values (v_id, r.nr);
    insert into mp_vor values (v_id, to_jsonb(ag) - 'frage' - 'tipp');
  end loop;
  v_zustand := case when v_n_von = {len(es)} then 'tun' when v_n_ziel = {len(es)} then 'fertig' else 'teil' end;
  if v_zustand = 'teil' and cardinality(fehler) = 0 then fehler := fehler || format('Teilstand: %s Aufgaben im Zustand „von“, %s im Zustand „ziel“ (gemischt)', v_n_von, v_n_ziel); end if;
  if cardinality(fehler) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(fehler[1:30], ' | '); end if;
  select array_agg(id order by id) into v_ids from mp_neu;
  -- 3. Verweise: Versuche usw. an Aufgaben, deren Text sich ändert (Rücknahme: an allen 35) -> Abbruch
  if v_zustand = 'tun' then
    for q in select tab, col from (values {', '.join(f"('{t}', '{c}')" for t, c in REFERENZEN)}) y(tab, col) loop
      if to_regclass('schule.' || q.tab) is not null then
        execute format('select count(*) from schule.%I where %I = any($1)', q.tab, q.col) into v_ref
          using (select coalesce(array_agg(n.id), '{{}}'::bigint[]) from mp_neu n join mp_zeile z on z.nr = n.nr {'' if rueck else "where z.a->'fv' is distinct from z.a->'fz' or z.a->>'hv' is distinct from z.a->>'hz'"});
        if v_ref > 0 then fehler := fehler || format('%s.%s: %s Verweise auf {'die 35 Aufgaben' if rueck else 'Aufgaben mit geändertem Text'}', q.tab, q.col, v_ref); end if;
      end if;
    end loop;
    if cardinality(fehler) > 0 then raise exception '{T} ABBRUCH – nichts geändert: % (die Aufgaben sind schon in Gebrauch: Ersatz-Aufgabe statt Änderung von Hand entscheiden)', array_to_string(fehler, ' | '); end if;
  end if;

  -- 4. Stand vorher
  v_fp := pg_temp.mp_fp(); v_reg_vor := pg_temp.mp_regeln(); v_kind_vor := pg_temp.mp_kinder();
  select count(*) into v_fb_vor from schule.aufgabe_fehlbild; select count(*) into v_rg_vor from schule.aufgabe_regel;
  select jsonb_object_agg(qq.k, qq.w) into v_takt_vor from (
    select z.e || ':' || z.lz k, jsonb_build_object('uebung', count(a.id), 'zaehlend', count(a.id) filter (where schule.aufgabe_zaehlt(a)),
             'stufe', jsonb_build_array(count(a.id) filter (where a.stufe = 1), count(a.id) filter (where a.stufe = 2), count(a.id) filter (where a.stufe = 3))) w
      from (select distinct e, lz from mp_zeile) z left join schule.aufgabe a on a.einheit_id = z.e and a.variante_gruppe = z.lz and a.pool = 'uebung' and a.freigegeben
     group by z.e, z.lz) qq;

  -- 5. Ausführen
  if v_zustand = 'tun' then
    for r in select e from jsonb_to_recordset(v_bind->'toggle') as y(e bigint) order by e loop
      select to_jsonb(en) into v_einheit from schule.einheit en where en.id = r.e;
      if v_einheit->>'status' is distinct from 'freigegeben' then raise exception '{T} ABBRUCH – nichts geändert: Einheit % ist nicht freigegeben (Status: %)', r.e, v_einheit->>'status'; end if;
      update schule.einheit set status = 'geprueft' where id = r.e;
      for q in select n.id, z.a it from mp_neu n join mp_zeile z on z.nr = n.nr where z.e = r.e order by n.id loop
        if q.it->'fv' is distinct from q.it->'fz' or q.it->>'hv' is distinct from q.it->>'hz' then
          update schule.aufgabe set frage = q.it->'fz', tipp = q.it->>'hz' where id = q.id; v_upd := v_upd + 1; end if;
        for f in select * from jsonb_array_elements(q.it->'bv') loop   -- Fehlbilder, die es im Ziel nicht gibt (nur Rücknahme)
          if not exists (select 1 from jsonb_array_elements(q.it->'bz') y where y->>'nr' = f->>'nr') then
            delete from schule.aufgabe_fehlbild where aufgabe_id = q.id and nr = (f->>'nr')::smallint; v_del_fb := v_del_fb + 1; end if;
        end loop;
        if q.it->>'gv' is not null and q.it->>'gz' is null then delete from schule.aufgabe_regel where aufgabe_id = q.id; v_del_rg := v_del_rg + 1; end if;
      end loop;
      update schule.einheit set status = 'freigegeben' where id = r.e;
      if (select to_jsonb(en) from schule.einheit en where en.id = r.e) is distinct from v_einheit then fehler := fehler || format('Einheit %s: Zeile nach der Entsperrung verändert', r.e); end if;
    end loop;
    for q in select n.id, z.a it from mp_neu n join mp_zeile z on z.nr = n.nr order by n.id loop   -- neue Fehlbilder und Regeln: nur INSERT
      for f in select * from jsonb_array_elements(q.it->'bz') loop
        if not exists (select 1 from jsonb_array_elements(q.it->'bv') y where y->>'nr' = f->>'nr') then
          insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
          values (q.id, (f->>'nr')::smallint, f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel'); v_ins_fb := v_ins_fb + 1; end if;
      end loop;
      if q.it->>'gz' is not null and q.it->>'gv' is null then insert into schule.aufgabe_regel (aufgabe_id, regel) values (q.id, q.it->>'gz'); v_ins_rg := v_ins_rg + 1; end if;
    end loop;
  end if;
  -- 6. Prüfen: übrige Felder gleich, Text/Fehlbilder/Regel = Ziel, Fehlbilder an der Datenbank, Lösung, Auswahl-Optionen
  for r in select z.nr, z.k, z.a it, n.id, ag2 as aufg from mp_zeile z join mp_neu n on n.nr = z.nr join schule.aufgabe ag2 on ag2.id = n.id loop
    v_pruef := v_pruef + 1;
    if (to_jsonb(r.aufg) - 'frage' - 'tipp') is distinct from (select j from mp_vor where id = r.id) then fehler := fehler || format('%s: andere Felder der Aufgabe %s verändert', r.k, r.id); end if;
    if (r.aufg).frage is distinct from r.it->'fz' or (r.aufg).tipp is distinct from r.it->>'hz' then fehler := fehler || format('%s: Frage/Tipp nicht wie im Ziel', r.k); end if;
    if pg_temp.mp_fbdb(r.id) <> pg_temp.mp_fbtxt(r.it->'bz') then fehler := fehler || format('%s: Fehlbilder nicht wie im Ziel', r.k); end if;
    if (select g.regel from schule.aufgabe_regel g where g.aufgabe_id = r.id) is distinct from r.it->>'gz' then fehler := fehler || format('%s: Regel nicht wie im Ziel', r.k); end if;
    for f in select * from jsonb_array_elements(r.it->'bz') loop
      v_v := schule.fehlbild_probeantwort(r.aufg, f->>'art', (f->>'luecke')::int, f->>'wert');
      v_b := schule.antwort_bewerten(r.aufg, v_v);
      if not coalesce((v_b->>'format_ok')::boolean, false) or coalesce((v_b->>'richtig')::boolean, true) then
        fehler := fehler || format('%s: Fehlbild %s – %s nicht gültig und falsch (%s)', r.k, f->>'nr', v_v, v_b); continue; end if;
      if schule.fehlbild_finden(r.aufg, v_v) is distinct from (f->>'nr')::smallint then fehler := fehler || format('%s: Fehlbild %s nicht wiedererkannt', r.k, f->>'nr'); end if;
    end loop;
    if (r.aufg).antworttyp = 'zahl' then
      if not coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace(((r.aufg).loesung->>'wert'), '.', ',')))->>'richtig')::boolean, false) then
        fehler := fehler || format('%s: Lösung nicht richtig bewertet', r.k); end if;
      if coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace((((r.aufg).loesung->>'wert')::numeric + 1)::text, '.', ',')))->>'richtig')::boolean, true) then
        fehler := fehler || format('%s: Lösung + 1 als richtig bewertet', r.k); end if;
    elsif (r.aufg).antworttyp = 'auswahl' then
      for v_n in 0 .. jsonb_array_length((r.aufg).antworten) - 1 loop
        if coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('index', v_n))->>'richtig')::boolean, false) is distinct from (v_n = ((r.aufg).loesung->>'index')::int) then
          fehler := fehler || format('%s: Option %s falsch bewertet', r.k, v_n); end if;
      end loop;
    end if;
  end loop;
  select count(*) into v_fb_nach from schule.aufgabe_fehlbild; select count(*) into v_rg_nach from schule.aufgabe_regel;
  if v_fb_nach - v_fb_vor <> v_ins_fb - v_del_fb or v_rg_nach - v_rg_vor <> v_ins_rg - v_del_rg then fehler := fehler || format('Zeilenzahl Fehlbilder/Regeln: %s/%s statt %s/%s', v_fb_nach - v_fb_vor, v_rg_nach - v_rg_vor, v_ins_fb - v_del_fb, v_ins_rg - v_del_rg); end if;
  if (select count(*) from mp_neu) <> {len(es)} then fehler := fehler || format('%s statt {len(es)} Aufgaben', (select count(*) from mp_neu)); end if;
  if cardinality(fehler) > 0 then raise exception '{T} ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;

  -- 7. Stand nachher: alles Übrige, Karten-Regeln, Übungen je Karte, je Kind
  if pg_temp.mp_fp() is distinct from v_fp then raise exception '{T} ABBRUCH – nichts geändert: bestehende Daten verändert: %', pg_temp.mp_fp_diff(v_fp); end if;
  v_reg_nach := pg_temp.mp_regeln(); v_kind_nach := pg_temp.mp_kinder();
  for q in select k, v_reg_vor->k vor, v_reg_nach->k nach from jsonb_object_keys(v_reg_nach) k loop
    if q.vor is distinct from q.nach then fehler := fehler || format('Etappe %s: Karten-Regel geändert %s -> %s', q.k, q.vor, q.nach); end if;
  end loop;
  for x in select jsonb_array_elements(v_kind_nach) loop
    v_v := (select y from jsonb_array_elements(v_kind_vor) y where y->'l' = x->'l');
    if v_v is distinct from x then fehler := fehler || format('Kind %s: Stand geändert (%s)', x->>'l', (select string_agg(k, ', ') from jsonb_object_keys(x) k where v_v->k is distinct from x->k)); end if;
  end loop;
  select jsonb_object_agg(qq.k, qq.w) into v_takt_nach from (
    select z.e || ':' || z.lz k, jsonb_build_object('uebung', count(a.id), 'zaehlend', count(a.id) filter (where schule.aufgabe_zaehlt(a)),
             'stufe', jsonb_build_array(count(a.id) filter (where a.stufe = 1), count(a.id) filter (where a.stufe = 2), count(a.id) filter (where a.stufe = 3))) w
      from (select distinct e, lz from mp_zeile) z left join schule.aufgabe a on a.einheit_id = z.e and a.variante_gruppe = z.lz and a.pool = 'uebung' and a.freigegeben
     group by z.e, z.lz) qq;
  if v_takt_vor is distinct from v_takt_nach then fehler := fehler || format('Übungen je Lernkarte geändert: %s -> %s', v_takt_vor, v_takt_nach); end if;
  if cardinality(fehler) > 0 then raise exception '{T} ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;
  v_kurz := jsonb_build_object('zustand', case v_zustand when 'tun' then '{'zurückgenommen' if rueck else 'korrigiert'}' else '{'schon zurückgenommen' if rueck else 'schon korrigiert'}, nichts geändert' end,
    'aufgaben', (select count(*) from mp_neu), 'geprueft', v_pruef, 'text_geaendert', v_upd, 'fehlbilder_neu', v_ins_fb, 'fehlbilder_geloescht', v_del_fb, 'regeln_neu', v_ins_rg, 'regeln_geloescht', v_del_rg);
  if v_probe then
    raise exception '{T} PROBELAUF bestanden – % – ALLES zurückgerollt (nichts geändert)', v_kurz::text;
  end if;
  raise notice '{T} % – %', case v_zustand when 'tun' then '{'zurückgenommen' if rueck else 'korrigiert'}' else '{'schon zurückgenommen' if rueck else 'schon korrigiert'}, nichts geändert' end, v_kurz::text;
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
