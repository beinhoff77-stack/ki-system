#!/usr/bin/env python3
"""MP-Paket NACHTRAG (C1, kompakt): die 7 am 9.12.2026 zurückgestellten Aufgaben des Mathe-Profis (Fassung 2) auf ihre freien Plätze – SM1-V012–V016 (−52000 + Platz), SS1-V021, V023 (−53000 + Platz).
SM1-V005 und SS1-V015 bleiben draußen (Funde der Nachprüfung). Je Datei EIN do-Block. Nicht ohne den ausdrücklichen Satz des Nutzers ausführen.
Aufruf: python3 -I tools/mp_nachtrag_sql.py [--pruefen]   schreibt tools/tests/aus/nachtrag_{einspielen,probe,ruecknahme}.sql und supabase/migrations/20270107_mp_nachtrag.sql.
Läuft vor oder nach dem Paket KORREKTUR (tools/mp_korrektur_sql.py) gleich: die 35 eingespielten Aufgaben müssen mit Fassung 1 ODER Fassung 2 (Fingerabdruck) an ihren Plätzen stehen.
"""
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import mp_korrektur_sql as K  # noqa: E402
import mp_pakete_sql as M  # noqa: E402

AUS, MIG = M.AUS, M.MIG
MIGRATION = '20270107_mp_nachtrag.sql'
T = 'NACHTRAG'
# Stufenzahlen der Lernkarten (freigegebene Übungen je Stufe) am 9.12.2026, gelesen per SELECT an der echten Datenbank – VOR dem Nachtrag
KARTEN_VOR = {'3:produkte': [5, 12, 11], '112:exponent_und_potenz': [7, 12, 13], '59:deuten': [6, 11, 12]}


def neue():
    z, weg = M.zeilen('nachtrag')
    assert len(z) == 7 and not weg
    out = []
    for x in z:
        a = dict(x['a'])
        kk = {'e': x['e'], 'r': x['r'], 'lz': x['lz'], 'rest': {'y': a['y'], 's': a['s'], 'o': a['o'], 'a': a.get('a'), 'w': a.get('w'), 'form': a.get('form'), 'zaehlt': a['zaehlt']}}
        f = K.fp(kk, a['f'], a.get('h'))
        out.append({'k': x['k'], 'e': x['e'], 'r': x['r'], 'lz': x['lz'], 't': x['t'], 'fp': f, 'regel': x['regel'], 'fb': x['fb'], 'a': {k: v for k, v in a.items() if v is not None}})
    return out


def karten_nach(ns, vor=None):
    nach = {k: list(v) for k, v in (vor or KARTEN_VOR).items()}
    for x in ns:
        nach[f"{x['e']}:{x['lz']}"][x['a']['s'] - 1] += 1
    return nach


def paket(modus, karten_vor=None):
    """karten_vor: nur für den Test (Nachbau hat andere Stufenzahlen als die echte Datenbank)."""
    kvor = karten_vor or KARTEN_VOR
    ns = neue()
    es = K.eintraege()
    probe, rueck = modus == 'probe', modus == 'ruecknahme'
    dj = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    vt = [[x['e'], x['r'], K.fp(x, x['f1'], x['h1']), '' if K.fp(x, x['f1'], x['h1']) == K.fp(x, x['f2'], x['h2']) else K.fp(x, x['f2'], x['h2'])] for x in es]
    vn = [[x['e'], x['r'], x['fp'], x['regel'], x['a']] for x in ns]
    vf = [[x['e'], x['r'], [[f['nr'], f['art'], f.get('luecke'), str(f['wert']), f['text'], f.get('fehlbild'), f.get('regel')] for f in x['fb']]] for x in ns if x['fb']]
    nach = karten_nach(ns, kvor)
    einh = sorted({(x['e'], x['t']) for x in ns})
    assert all('$mpj$' not in dj(o) for o in (vt, vn, vf))
    titel = 'Rücknahme' if rueck else 'Einspielen; Probelauf = v_probe true'
    nfb = sum(len(v[2]) for v in vf)
    bew = """  for r in select a.id, y.e, y.r, a as aufg from mp_n y join schule.aufgabe a on a.einheit_id = y.e and a.reihenfolge = y.r loop
    if (r.aufg).antworttyp = 'zahl' then
      if not coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace(((r.aufg).loesung->>'wert'), '.', ',')))->>'richtig')::boolean, false) then fehler := fehler || format('Einheit %s Platz %s: Lösung nicht richtig bewertet', r.e, r.r); end if;
      if coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace((((r.aufg).loesung->>'wert')::numeric + 1)::text, '.', ',')))->>'richtig')::boolean, true) then fehler := fehler || format('Einheit %s Platz %s: Lösung + 1 richtig bewertet', r.e, r.r); end if;
    else
      for v_k in 0 .. jsonb_array_length((r.aufg).antworten) - 1 loop
        if coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('index', v_k))->>'richtig')::boolean, false) is distinct from (v_k = ((r.aufg).loesung->>'index')::int) then fehler := fehler || format('Einheit %s Platz %s: Option %s falsch bewertet', r.e, r.r, v_k); end if;
      end loop;
    end if;
  end loop;
  for r in select a.id, f.e, f.r, f.nr, f.art, f.luecke, f.wert from mp_f f join schule.aufgabe a on a.einheit_id = f.e and a.reihenfolge = f.r order by a.id, f.nr loop
    select * into ag from schule.aufgabe where id = r.id;
    v_v := schule.fehlbild_probeantwort(ag, r.art, r.luecke::int, r.wert); v_b := schule.antwort_bewerten(ag, v_v);
    if not coalesce((v_b->>'format_ok')::boolean, false) or coalesce((v_b->>'richtig')::boolean, true) then fehler := fehler || format('Einheit %s Platz %s Fehlbild %s: %s nicht gültig und falsch', r.e, r.r, r.nr, v_v);
    elsif schule.fehlbild_finden(ag, v_v) is distinct from r.nr then fehler := fehler || format('Einheit %s Platz %s Fehlbild %s nicht wiedererkannt', r.e, r.r, r.nr); end if;
  end loop;
"""
    refs = ', '.join(f"('{t}', '{c}')" for t, c in K.REFERENZEN)
    s = f"""-- {T} ({titel}): {'löscht die 7' if rueck else 'spielt die 7 zurückgestellten'} Aufgaben SM1-V012–V016, SS1-V021, V023 (Fassung 2) {'samt Fehlbildern und Regeln wieder' if rueck else 'auf ihre freien Plätze (SM1 −52000 + Platz, SS1 −53000 + Platz) ein'}: {nfb} Fehlbilder, 7 Regeln. tools/mp_nachtrag_sql.py, Test tools/tests/mp_nachtrag_test.py.
-- Bindung (sonst Abbruch, nichts geändert): Einheiten 3, 21, 34, 59, 112 genau 'freigegeben'; die 35 eingespielten Aufgaben stehen an ihren Plätzen (Fingerabdruck Fassung 1 ODER 2: KORREKTUR darf vorher/nachher laufen);
--   die 7 Plätze sind alle frei oder alle mit genau diesen Aufgaben besetzt (sonst Teilstand-Abbruch); keine fremde Übung mit Platz <= 0; Lernkarten-Stufenzahlen wie am 9.12.2026 gelesen (v_kv) bzw. danach (v_kn).
-- Selbstprüfung: Fingerabdruck, Regel, Fehlbilder jeder der 7; Lösung richtig/Optionen genau eine richtig; Fehlbilder bewertet; Stufenzahlen wie erwartet; ALLES Übrige unverändert (ein md5). {'Verweise (Versuch usw.) an den 7 = Abbruch.' if rueck else ''}
-- Daten: v_t [Einheit, Platz, Fingerabdruck F1, F2] der 35; v_n neue [Einheit, Platz, Fingerabdruck, Regel, Aufgabe]; v_f Fehlbilder [Einheit, Platz, [[nr, art, Lücke, Wert, Text, Kennung, Regel]]].
do $mp$
declare
  v_t constant jsonb := $mpj${dj(vt)}$mpj$;
  v_n constant jsonb := $mpj${dj(vn)}$mpj$;
  v_f constant jsonb := $mpj${dj(vf)}$mpj$;
  v_kv constant jsonb := '{dj(kvor)}';
  v_kn constant jsonb := '{dj(nach)}';
  v_probe constant boolean := {'true' if probe else 'false'};
  r record; q record; ag schule.aufgabe; fehler text[] := '{{}}'; v_zu text; v_rest text; v_ein jsonb; v_b jsonb; v_v jsonb; v_ref bigint; v_k int; v_m int; v_o int[];
begin
  perform set_config('lock_timeout', '3s', true); perform set_config('statement_timeout', '120s', true);
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null
     or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null
     or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null or position('zaehlt' in pg_get_functiondef('schule.aufgaben_einfuegen(bigint, jsonb)'::regprocedure)) = 0 then
    raise exception '{T} ABBRUCH – nichts geändert: Voraussetzung fehlt (RB-S, FT-S: form/zaehlt in aufgaben_einfuegen)'; end if;
  {K.FPA}
  create temp table mp_p on commit drop as select (x->>0)::bigint e, (x->>1)::int r, x->>2 f1, coalesce(nullif(x->>3, ''), x->>2) f2 from jsonb_array_elements(v_t) x;
  create temp table mp_n on commit drop as select (x->>0)::bigint e, (x->>1)::int r, x->>2 fp, x->>3 regel, x->4 aj, x#>>'{{4,l}}' lz from jsonb_array_elements(v_n) x;
  create temp table mp_f on commit drop as select (x->>0)::bigint e, (x->>1)::int r, (y->>0)::smallint nr, y->>1 art, (y->>2)::smallint luecke, y->>3 wert, y->>4 txt, y->>5 fehlbild, y->>6 regel
    from jsonb_array_elements(v_f) x, jsonb_array_elements(x->2) y;
  create function pg_temp.mp_karten() returns jsonb language sql as $f$ select jsonb_object_agg(k.k, (select jsonb_build_array(count(*) filter (where a.stufe = 1), count(*) filter (where a.stufe = 2), count(*) filter (where a.stufe = 3))
      from schule.aufgabe a where a.einheit_id = split_part(k.k, ':', 1)::bigint and a.variante_gruppe = split_part(k.k, ':', 2) and a.pool = 'uebung' and a.freigegeben)) from jsonb_object_keys('{dj(kvor)}'::jsonb) k(k) $f$;
  create function pg_temp.mp_ok() returns int[] language sql as $f$ select array[(select count(*) from mp_n y join schule.aufgabe a on a.einheit_id = y.e and a.reihenfolge = y.r)::int,
    (select count(*) from mp_n y join schule.aufgabe a on a.einheit_id = y.e and a.reihenfolge = y.r where pg_temp.mp_fpa(a) = y.fp
       and coalesce((select g.regel from schule.aufgabe_regel g where g.aufgabe_id = a.id), '') = coalesce(y.regel, '')
       and coalesce((select string_agg(concat_ws(chr(31), z.nr, z.art, z.luecke, z.wert, z.beschreibung, z.fehlbild, z.regel), chr(30) order by z.nr) from schule.aufgabe_fehlbild z where z.aufgabe_id = a.id), '')
         = coalesce((select string_agg(concat_ws(chr(31), m.nr, m.art, m.luecke, m.wert, m.txt, m.fehlbild, m.regel), chr(30) order by m.nr) from mp_f m where m.e = y.e and m.r = y.r), ''))::int] $f$;
  create function pg_temp.mp_rest() returns text language sql as $f$ select md5(concat_ws('#',
    (select md5(coalesce(string_agg(to_jsonb(a)::text, '|' order by a.id), '')) from schule.aufgabe a where not exists (select 1 from mp_n y where y.e = a.einheit_id and y.r = a.reihenfolge)),
    (select md5(coalesce(string_agg(to_jsonb(z)::text, '|' order by z.aufgabe_id, z.nr), '')) from schule.aufgabe_fehlbild z join schule.aufgabe a on a.id = z.aufgabe_id where not exists (select 1 from mp_n y where y.e = a.einheit_id and y.r = a.reihenfolge)),
    (select md5(coalesce(string_agg(to_jsonb(g)::text, '|' order by g.aufgabe_id), '')) from schule.aufgabe_regel g join schule.aufgabe a on a.id = g.aufgabe_id where not exists (select 1 from mp_n y where y.e = a.einheit_id and y.r = a.reihenfolge)),
    (select md5(coalesce(string_agg(to_jsonb(en)::text, '|' order by en.id), '')) from schule.einheit en))) $f$;
  -- Einheiten genau 'freigegeben' (Sperre bis zum Ende), Etappen genau einmal, keine fremde Übung mit Platz <= 0
  for r in select * from (values {', '.join(f"({e}, '{t}')" for e, t in einh)}, (21, 'gleichungen.formeln'), (34, 'terme.bruchterme')) y(e, t) loop
    perform 1 from schule.einheit en join schule.thema th on th.id = en.thema_id where en.id = r.e and th.schluessel = r.t and en.status = 'freigegeben' for share of en;
    if not found then fehler := fehler || format('Einheit %s gehört nicht zu %s oder ist nicht freigegeben (Status: %s)', r.e, r.t, coalesce((select en.status from schule.einheit en where en.id = r.e), 'fehlt')); end if;
  end loop;
  for r in select distinct e, lz from mp_n loop
    if (select count(*) from schule.einheit en, jsonb_array_elements(en.inhalt->'etappen') y where en.id = r.e and y->>'lernziel' = r.lz) <> 1 then fehler := fehler || format('Einheit %s: Etappe %s nicht genau einmal', r.e, r.lz); end if;
    if exists (select 1 from schule.aufgabe a where a.einheit_id = r.e and a.pool = 'uebung' and a.reihenfolge <= 0 and a.reihenfolge not between -53999 and -50999) then fehler := fehler || format('Einheit %s: fremde Übung mit Platz <= 0', r.e); end if;
  end loop;
  select count(*), count(*) filter (where pg_temp.mp_fpa(a) in (p.f1, p.f2)) into v_m, v_k from mp_p p join schule.aufgabe a on a.einheit_id = p.e and a.reihenfolge = p.r;
  if v_m <> {len(es)} or v_k <> {len(es)} then fehler := fehler || format('von {len(es)} eingespielten Aufgaben stehen %s an ihrem Platz, davon %s unverändert (Fassung 1 oder 2)', v_m, v_k); end if;
  if cardinality(fehler) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(fehler, ' | '); end if;
  -- Zustand der 7: alle frei oder alle genau da
  v_o := pg_temp.mp_ok();
  v_zu := case when v_o[1] = 0 then 'frei' when v_o[1] = 7 and v_o[2] = 7 then 'da' end;
  if v_zu is null then raise exception '{T} ABBRUCH – nichts geändert: Teilstand oder fremde Aufgabe an den 7 Plätzen (% belegt, % davon genau wie im Paket)', v_o[1], v_o[2]; end if;
  if pg_temp.mp_karten() is distinct from (case v_zu when 'frei' then v_kv else v_kn end) then
    raise exception '{T} ABBRUCH – nichts geändert: Übungen je Lernkarte und Stufe nicht wie erwartet: %', pg_temp.mp_karten(); end if;
  v_rest := pg_temp.mp_rest();
"""
    if not rueck:
        s += """  if v_zu = 'frei' then
    for r in select y.e, jsonb_agg(y.aj order by y.r) auf, count(*) n from mp_n y group by y.e order by y.e loop
      v_k := schule.aufgaben_einfuegen(r.e, r.auf);
      if v_k <> r.n then raise exception 'NACHTRAG ABBRUCH – nichts geändert: Einheit %: % von % Aufgaben eingefügt', r.e, v_k, r.n; end if;
    end loop;
    insert into schule.aufgabe_regel (aufgabe_id, regel) select a.id, y.regel from mp_n y join schule.aufgabe a on a.einheit_id = y.e and a.reihenfolge = y.r where y.regel is not null;
    insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel) select a.id, m.nr, m.art, m.luecke, m.wert, m.txt, m.fehlbild, m.regel from mp_f m join schule.aufgabe a on a.einheit_id = m.e and a.reihenfolge = m.r;
  end if;
"""
    else:
        s += f"""  if v_zu = 'da' then
    for q in select tab, col from (values {refs}) y(tab, col) loop
      if to_regclass('schule.' || q.tab) is not null then
        execute format('select count(*) from schule.%I where %I in (select a.id from mp_n y join schule.aufgabe a on a.einheit_id = y.e and a.reihenfolge = y.r)', q.tab, q.col) into v_ref;
        if v_ref > 0 then fehler := fehler || format('%s.%s: %s Verweise auf die 7 Aufgaben', q.tab, q.col, v_ref); end if; end if;
    end loop;
    if cardinality(fehler) > 0 then raise exception '{T} RÜCKNAHME ABBRUCH – nichts geändert: % (schon in Gebrauch: von Hand sperren statt löschen)', array_to_string(fehler, ' | '); end if;
    for r in select distinct e from mp_n order by e loop
      select to_jsonb(en) into v_ein from schule.einheit en where en.id = r.e;
      update schule.einheit set status = 'geprueft' where id = r.e;   -- aufgabe_schutz, regelbezug_schutz
      delete from schule.aufgabe a using mp_n y where a.einheit_id = y.e and a.reihenfolge = y.r and y.e = r.e;   -- Fehlbilder und Regeln über ON DELETE CASCADE
      update schule.einheit set status = 'freigegeben' where id = r.e;
      if (select to_jsonb(en) from schule.einheit en where en.id = r.e) is distinct from v_ein then fehler := fehler || format('Einheit %s: Zeile nach der Entsperrung verändert', r.e); end if;
    end loop;
  end if;
"""
    ziel = 'frei' if rueck else 'da'
    s += f"""  -- Selbstprüfung
  v_o := pg_temp.mp_ok();
  if {'v_o[1] <> 0' if rueck else 'v_o[1] <> 7 or v_o[2] <> 7'} then fehler := fehler || format('Zielzustand nicht erreicht (%s belegt, %s genau wie im Paket)', v_o[1], v_o[2]); end if;
  if pg_temp.mp_karten() is distinct from {'v_kv' if rueck else 'v_kn'} then fehler := fehler || format('Übungen je Lernkarte und Stufe nach der Änderung: %s', pg_temp.mp_karten()); end if;
  if (select count(*) from schule.aufgabe_fehlbild z join schule.aufgabe a on a.id = z.aufgabe_id join mp_n y on y.e = a.einheit_id and y.r = a.reihenfolge) <> {0 if rueck else nfb} then fehler := fehler || 'Zahl der Fehlbilder'; end if;
  if pg_temp.mp_rest() is distinct from v_rest then fehler := fehler || 'andere Aufgaben, Fehlbilder, Regeln oder Einheiten verändert'; end if;
{'' if rueck else bew}  if cardinality(fehler) > 0 then raise exception '{T} ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:20], ' | '); end if;
  if v_probe then raise exception '{T} PROBELAUF bestanden – Zustand %, ALLES zurückgerollt (nichts geändert)', v_zu; end if;
  raise notice '{T} %', case when v_zu = '{'da' if rueck else 'frei'}' then '{'zurückgenommen: 7 Aufgaben' if rueck else f'eingespielt: 7 Aufgaben, {nfb} Fehlbilder, 7 Regeln'}' else '{'schon zurückgenommen' if rueck else 'schon eingespielt'}, nichts geändert' end;
end $mp$;
"""
    return s


def dateien():
    d = {AUS / f'nachtrag_{m}.sql': paket(m) for m in ('einspielen', 'probe', 'ruecknahme')}
    d[MIG / MIGRATION] = d[AUS / 'nachtrag_einspielen.sql']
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
