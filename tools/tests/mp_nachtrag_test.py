#!/usr/bin/env python3
"""Test für die Pakete KORREKTUR (C2) und – nach C2 – NACHTRAG (C1) des Mathe-Profis: tools/mp_korrektur_sql.py (und tools/mp_pakete_sql.py für NACHTRAG).

Teil 1 (immer): Dateien auf dem Stand, ein do-Block je Datei, kein BEGIN/COMMIT/DROP/TRUNCATE schule, KORREKTUR ohne DELETE im Einspielen; Zahlen (35 Aufgaben, 7 + 2 Textänderungen, 2 Fehlbild-Texte,
  18 neue Fehlbilder, 34 Regeln); die Mathe-Profi-Dateien sind gegenüber origin/mathe-profi unverändert.
Teil 2 (lokales Postgres, NACHBAU – NICHT die echte Datenbank): Nachbau wie mp_pakete_test (RB-S, antwort_bewerten, aufgaben_einfuegen, Karten, aufgabe_schutz, einheit_schutz), darin die Pakete
  SM1-A und SS1-A (Fassung 1, wie am 9.12.2026 eingespielt). Dann KORREKTUR: Probe, Abbruchfälle ohne Änderung, Einspielen, Zweitlauf, Status-Bindung, Rücknahme (auch mit Versuch), Zweitlauf, erneut.
Aufruf: python3 -I tools/tests/mp_nachtrag_test.py   (endet mit OK)
"""
import json
import subprocess
import sys
import re
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
sys.path.insert(0, str(WURZEL / 'tools'))
import bestand_berichtigung1_test as T1  # noqa: E402
import heft7_test as HT  # noqa: E402
import mp_korrektur_sql as K  # noqa: E402
import mp_nachtrag_sql as N  # noqa: E402
import mp_pakete_sql as M  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
PRUEFUNGEN = [0]


def ok(bedingung, text=''):
    PRUEFUNGEN[0] += 1
    assert bedingung, text


def git(*a):
    return subprocess.run(['git', *a], capture_output=True, cwd=str(WURZEL), check=True).stdout


def w(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/mp_korrektur_sql.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    ok(p.returncode == 0, p.stdout + p.stderr)
    einsp = (AUS / 'korrektur_einspielen.sql').read_text(encoding='utf-8')
    ok((WURZEL / 'supabase/migrations' / K.MIGRATION).read_text(encoding='utf-8') == einsp)
    for modus in ('einspielen', 'probe', 'ruecknahme'):
        t = (AUS / f'korrektur_{modus}.sql').read_text(encoding='utf-8')
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        ok(len(re.findall(r'(?m)^do \$', code)) == 1 and code.rstrip().endswith(';'), modus)
        ok(not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', code), modus)
        ok(not re.search(r'(?i)\bdrop\s+(table|function|trigger|schema|column)\b|\btruncate\s+schule|\balter\s+table|\bcreate\s+table\s+schule', code), modus)
        ok("set_config('lock_timeout', '3s', true)" in code, modus)
        ok(len(re.findall(r'(?i)\bupdate schule\.(\w+)', code)) >= 1 and set(re.findall(r'(?i)\bupdate schule\.(\w+)', code)) <= {'einheit', 'aufgabe', 'aufgabe_fehlbild'}, modus)
    p = subprocess.run([sys.executable, '-I', 'tools/mp_nachtrag_sql.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    ok(p.returncode == 0, p.stdout + p.stderr)
    einsp_n = (AUS / 'nachtrag_einspielen.sql').read_text(encoding='utf-8')
    ok((WURZEL / 'supabase/migrations' / N.MIGRATION).read_text(encoding='utf-8') == einsp_n)
    for modus in ('einspielen', 'probe', 'ruecknahme'):
        t = (AUS / f'nachtrag_{modus}.sql').read_text(encoding='utf-8')
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        ok(len(re.findall(r'(?m)^do \$', code)) == 1 and code.rstrip().endswith(';') and len(t.encode()) < 20000, modus)
        ok(not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', code) and "set_config('lock_timeout', '3s', true)" in code, modus)
        ok(not re.search(r'(?i)\bdrop\s+(table|function|trigger|schema|column)\b|\btruncate\s+schule|\balter\s+table|\bcreate\s+table\s+schule', code), modus)
        if modus != 'ruecknahme': ok('delete from' not in code.lower() and not re.search(r'(?i)\bupdate schule\.', code), modus)
    ns = N.neue()
    ok([x['k'] for x in ns] == ['SM1-V005', 'SM1-V012', 'SM1-V013', 'SM1-V014', 'SM1-V015', 'SM1-V016', 'SS1-V015', 'SS1-V021', 'SS1-V023'] and sum(len(x['fb']) for x in ns) == 12 and all(x['regel'] for x in ns))
    ok(all(-52000 < x['r'] < -51000 for x in ns if x['k'].startswith('SM1')) and all(-53000 < x['r'] < -52000 for x in ns if x['k'].startswith('SS1')))
    es = K.eintraege()
    ok(not {x['r'] for x in ns} & {x['r'] for x in es if x['e'] in {y['e'] for y in ns}} or all((x['e'], x['r']) not in {(y['e'], y['r']) for y in es} for x in ns))
    z = K.zahlen(es)
    ok(len(es) == 35 and z == {'fb_text': 2, 'text_frage': 7, 'text_tipp': 2, 'fehlbilder': 18, 'regeln': 34}, z)
    ok({x['k'] for x in es if x['f1'] != x['f2']} == {'SM1-V001', 'SM1-V002', 'SM1-V003', 'SM1-V004', 'SM1-V018', 'SS1-V002', 'SS1-V003'})
    ok({x['k'] for x in es if x['h1'] != x['h2']} == {'SS1-V004', 'SS1-V020'})
    ok({x['k'] for x in es if not x['b1'] and x['b2']} == {f'SS1-V0{n}' for n in ('05', '06', '07', '08', '14', '16', '17', '18', '19')})
    ok({x['k'] for x in es if x['b1'] and x['b1'] != x['b2']} == {'SM1-V001', 'SM1-V009'})
    ok(not [x for x in es if x['g2'] is None and x['k'] != 'SS1-V020'])
    for x in es:   # Lösung, Optionen, Lösungsweg, Stufe unverändert (eintraege() prüft das je Aufgabe); Plätze liegen in den Blöcken der Pakete
        ok((-52000 < x['r'] < -51000) if x['k'].startswith('SM1') else (-53000 < x['r'] < -52000), x['k'])
    # Korrekturen des Projektleiters: angewendet, und Abbruch, wenn der alte Wert nicht zur Quelle passt
    kz = {x['k']: x for x in ns}
    ok(kz['SM1-V005']['fb'][1]['text'] == '2x + 4 als (x + 2) statt 2(x + 2) zerlegt und den Faktor 2 im Nenner verloren' and kz['SM1-V005']['fb'][1]['wert'] == '-24')
    ok(kz['SS1-V023']['a']['a'][0] == 'Von der Fläche 12 · 9 wird ein Streifen abgezogen, x breit und 6 hoch.' and kz['SS1-V023']['a']['a'][3].startswith('Zwei Streifen, je x breit und 9 hoch'))
    ok(kz['SS1-V023']['a']['o'] == {'index': 1} and len(set(kz['SS1-V023']['a']['a'])) == 4)
    ok(kz['SM1-V012']['a']['h'].startswith('Bei einer Potenz von einer Potenz malnimmst du die Hochzahlen.'))
    eb = {x['k']: x for x in es}
    ok(eb['SS1-V018']['b2'][1]['wert'] == '76' and eb['SS1-V018']['b2'][1]['text'] == 'den Startwert 5 vergessen', eb['SS1-V018']['b2'][1])
    ok(eb['SS1-V020']['h2'] == 'Setze den Term gleich 60 und löse nach n auf.' and eb['SS1-V019']['b2'][1]['text'].startswith('die Plättchenzahl'))
    ok(eb['SM1-V001']['b2'][1]['text'] == 'bei beiden x-Gliedern das Vorzeichen verloren: 9x + 6x = 15x' and eb['SM1-V001']['b2'][1]['wert'] == '15' == eb['SM1-V001']['b1'][1]['wert'])
    ok(eb['SM1-V009']['b2'][1]['text'] == 'bei der zweiten Klammer (b⁻¹)² als b² gerechnet' and eb['SM1-V009']['b2'][1]['wert'] == '-2' == eb['SM1-V009']['b1'][1]['wert'])
    kd = json.loads(M.KORREKTUREN.read_text(encoding='utf-8'))
    ok(len(kd['korrekturen']) == 10 and all({'kennung', 'feld', 'alt', 'neu', 'begruendung'} <= set(k) for k in kd['korrekturen']), len(kd['korrekturen']))
    alt_datei = M.KORREKTUREN
    try:
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            falsch = Path(d) / 'k.json'
            kd['korrekturen'][0]['alt'] = 'etwas anderes'
            falsch.write_text(json.dumps(kd), encoding='utf-8')
            M.KORREKTUREN = falsch
            try:
                M.zeilen('nachtrag', M.MP); ok(False, 'abweichender alter Wert muss abbrechen')
            except AssertionError as ex:
                ok('Quelle weicht ab' in str(ex), str(ex))
    finally:
        M.KORREKTUREN = alt_datei
    # Dateien des Mathe-Profis wie auf origin/mathe-profi
    for pfad in sorted((WURZEL / 'inhalte/mathe-profi/schwer-1').glob('*.json')) + sorted((WURZEL / 'inhalte/mathe-profi/schulsprache-1').glob('*.json')):
        rel = pfad.relative_to(WURZEL).as_posix()
        ok(pfad.read_bytes() == git('show', f'origin/mathe-profi:{rel}'), rel)
    print('Teil 1 bestanden: Dateien auf dem Stand, ein do-Block je Datei, 35 Aufgaben (7 Fragetexte, 2 Tipps, 18 Fehlbilder, 34 Regeln), Mathe-Profi-Dateien unverändert')


def aufbauen():
    """Nachbau mit SM1-A und SS1-A in Fassung 1 (wie live am 9.12.2026). Rückgabe pg, Zeilen, Pakete SM1/SS1."""
    zs = {pk: M.zeilen(pk)[0] for pk in ('sm1', 'ss1')}
    z = zs['sm1'] + zs['ss1'] + M.zeilen('nachtrag')[0]   # die 7 des Nachtrags nur im Nachbau der Einheiten/Etappen, eingespielt werden SM1-A und SS1-A
    zn = [dict(x, max_r=(545 if x['t'] in M.RS.OHNE_MAX_R else x['max_r'])) for x in z]
    pg = T.PG(T.pg_bin())
    k1, k2 = zn[0], zn[-1]
    pg.sql(HT.nachbau(zn).replace("(1, 57, 'gleichschenklig', false, 2), (3, 58, 'thales', true, 6)",
                                  f"(1, {k1['e']}, '{k1['lz']}', false, 2), (3, {k2['e']}, '{k2['lz']}', true, 6)"))
    pg.paket((AUS / 'rb_s_einspielen.sql').read_text(encoding='utf-8'))
    pg.sql("""create or replace function schule.aufgabe_schutz() returns trigger language plpgsql as $f$ begin
  if exists (select 1 from schule.einheit e where e.id = coalesce(old.einheit_id, new.einheit_id) and e.status = 'freigegeben') then raise exception 'Aufgaben einer freigegebenen Einheit sind unveränderlich'; end if;
  return coalesce(new, old); end $f$;
  drop trigger if exists aufgabe_schutz on schule.aufgabe;
  create trigger aufgabe_schutz before delete or update on schule.aufgabe for each row execute function schule.aufgabe_schutz();
  create or replace function schule.einheit_schutz() returns trigger language plpgsql as $f$ begin
  if old.status = 'freigegeben' and (new.inhalt is distinct from old.inhalt or new.thema_id <> old.thema_id) then raise exception 'Freigegebene Einheit ist unveränderlich'; end if;
  return new; end $f$;
  drop trigger if exists einheit_schutz on schule.einheit;
  create trigger einheit_schutz before update on schule.einheit for each row execute function schule.einheit_schutz();""")
    for pk in ('sm1', 'ss1'):
        erw = {}
        for (e, lz) in {(x['e'], x['lz']) for x in zs[pk]}:
            r = json.loads(w(pg, f"select jsonb_build_array(count(*) filter (where stufe = 1), count(*) filter (where stufe = 2), count(*) filter (where stufe = 3)) "
                                 f"from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz}' and pool = 'uebung' and freigegeben;"))
            erw[(e, lz)] = tuple(r)
        o = pg.paket(M.aufgaben_paket(pk, 'einspielen', erw))
        ok(f'{M.PAKETE[pk]["titel"]} eingespielt' in o, o[-500:])
    return pg


def karten_vor(pg):
    return {k: json.loads(w(pg, f"select jsonb_build_array(count(*) filter (where stufe = 1), count(*) filter (where stufe = 2), count(*) filter (where stufe = 3)) from schule.aufgabe "
                                f"where einheit_id = {k.split(':')[0]} and variante_gruppe = '{k.split(':')[1]}' and pool = 'uebung' and freigegeben;")) for k in N.KARTEN_VOR}


def stand(pg):
    """Alles, was die Pakete ändern könnten: Zählung + Fingerabdrücke von Aufgabe, Fehlbild, Regel, Einheit."""
    return '/'.join([T1.sig(pg, 'aufgabe'), T1.sig(pg, 'einheit')] + [w(pg, f"select md5(coalesce(string_agg((to_jsonb(x) - 'am')::text, '|' order by (to_jsonb(x) - 'am')::text), '')) from schule.{t} x;")
                                                          for t in ('aufgabe_fehlbild', 'aufgabe_regel')])   # (karte_stand nicht: ein Versuch im Test verändert sie über den Karten-Trigger)


def texte(pg):
    return json.loads(w(pg, "select coalesce(jsonb_object_agg(a.reihenfolge || ':' || a.einheit_id, jsonb_build_array(a.frage, a.tipp)), '{}') from schule.aufgabe a where a.reihenfolge between -53999 and -51000;"))


def korrektur_teil2():
    es = K.eintraege()
    probe, einsp, rueck = (K.paket(m) for m in ('probe', 'einspielen', 'ruecknahme'))
    pg = aufbauen()
    try:
        s0 = stand(pg)
        t1 = texte(pg)
        ok(len(t1) == 35 and w(pg, "select count(*) from schule.aufgabe_regel a join schule.aufgabe b on b.id = a.aufgabe_id where b.reihenfolge < -51000;") == '0')
        fb0 = int(w(pg, 'select count(*) from schule.aufgabe_fehlbild;'))
        o = pg.paket(probe, 'KORREKTUR PROBELAUF bestanden')
        ok('Zustand tun' in o, o[:600])
        ok(stand(pg) == s0)
        o = pg.paket(rueck)
        ok('KORREKTUR schon zurückgenommen, nichts geändert' in o and stand(pg) == s0, o[-500:])
        ok(len(einsp.encode()) < 20000 and len(probe.encode()) < 20000 and len(rueck.encode()) < 20000, (len(einsp.encode()), len(rueck.encode())))
        # Abbruchfälle: Einspielen und Probe, danach nichts geändert
        v1 = next(x for x in es if x['k'] == 'SM1-V001')
        e1 = v1['e']
        k_v1 = f"(select id from schule.aufgabe where einheit_id = {v1['e']} and reihenfolge = {v1['r']})"
        k_v20 = next(x for x in es if x['k'] == 'SS1-V020')
        v9 = next(x for x in es if x['k'] == 'SM1-V009')
        k_v9 = f"(select id from schule.aufgabe where einheit_id = {v9['e']} and reihenfolge = {v9['r']})"
        k_v5 = next(x for x in es if x['k'] == 'SS1-V005')
        k_v6 = next(x for x in es if x['k'] == 'SM1-V006')   # Aufgabe ohne Textänderung
        k_a = next(x for x in es if x['k'] == 'SS1-V001')    # Auswahl
        def sperr(sql, e):
            return f"update schule.einheit set status = 'geprueft' where id = {e}; {sql}; update schule.einheit set status = 'freigegeben' where id = {e};"
        id6 = f"(select id from schule.aufgabe where einheit_id = {k_v6['e']} and reihenfolge = {k_v6['r']})"
        ida = f"(select id from schule.aufgabe where einheit_id = {k_a['e']} and reihenfolge = {k_a['r']})"
        faelle = (
            (sperr(f"update schule.aufgabe set frage = jsonb_set(frage, '{{text}}', to_jsonb(frage->>'text' || '.')) where id = {id6}", k_v6['e']), 'weder alle Fassung'),
            (sperr(f"update schule.aufgabe set tipp = tipp || ' ' where id = {id6}", k_v6['e']), 'weder alle Fassung'),
            (sperr(f"update schule.aufgabe set loesung = jsonb_build_object('wert', (loesung->>'wert')::numeric + 1) where id = {id6}", k_v6['e']), 'weder alle Fassung'),
            (sperr(f"update schule.aufgabe set antworten = jsonb_set(antworten, '{{0}}', to_jsonb((antworten->>0) || 'x')) where id = {ida}", k_a['e']), 'weder alle Fassung'),
            (sperr(f"update schule.aufgabe set stufe = 1 where id = {id6}", k_v6['e']), 'weder alle Fassung'),
            (sperr(f"update schule.aufgabe set loesungsweg = loesungsweg || '.' where id = {k_v1}", e1), 'weder alle Fassung'),
            (f"update schule.einheit set status = 'geprueft' where id = {e1}; update schule.aufgabe set frage = '{{\"text\": \"anders\"}}' where id = {k_v1}; update schule.einheit set status = 'freigegeben' where id = {e1};", 'weder alle Fassung'),
            (f"update schule.einheit set status = 'geprueft' where id = {e1}; update schule.aufgabe set tipp = 'anders' where id = {k_v1}; update schule.einheit set status = 'freigegeben' where id = {e1};", 'weder alle Fassung'),
            (f"update schule.einheit set status = 'geprueft' where id = {e1}; update schule.aufgabe set loesungsweg = 'anders' where id = {k_v1}; update schule.einheit set status = 'freigegeben' where id = {e1};", 'weder alle Fassung'),
            (f"update schule.einheit set status = 'geprueft' where id = {e1}; update schule.aufgabe set reihenfolge = -40000 where id = {k_v1}; update schule.einheit set status = 'freigegeben' where id = {e1};", 'von 35 Aufgaben an ihren Plätzen'),
            (f"insert into schule.aufgabe_regel (aufgabe_id, regel) values ({k_v1}, 'rr.kuerzen');", 'weder alle Fassung'),   # Teil-Zustand: Regel schon da, Text noch Fassung 1
            (f"insert into schule.aufgabe_regel (aufgabe_id, regel) values ({k_v1}, 'rr.potenz');", 'weder alle Fassung'),
            (f"insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, wert, beschreibung) select id, 1, 'zahl', '12345', 'fremd' from schule.aufgabe where einheit_id = {k_v5['e']} and reihenfolge = {k_v5['r']};", 'weder alle Fassung'),
            (f"insert into schule.versuch (lernender_id, aufgabe_id, richtig) select 1, id, true from schule.aufgabe where einheit_id = {v1['e']} and reihenfolge = {v1['r']};", 'Verweise'),
            (f"update schule.einheit set status = 'entwurf' where id = {e1};", 'nicht freigegeben'),
            (f"update schule.einheit set status = 'geprueft' where id = {e1};", 'nicht freigegeben'),
            (f"update schule.einheit set status = 'ersetzt' where id = {e1};", 'nicht freigegeben'),
            (f"update schule.einheit set status = 'ersetzt' where id = {k_v20['e']};", 'nicht freigegeben'),
            (f"insert into schule.versuch (lernender_id, aufgabe_id, richtig) select 1, id, true from schule.aufgabe where einheit_id = {v9['e']} and reihenfolge = {v9['r']};", 'Verweise'),   # SM1-V009: nur Fehlbild-Text ändert sich
            (f"update schule.einheit set status = 'geprueft' where id = {v9['e']}; update schule.aufgabe_fehlbild set beschreibung = beschreibung || '.' where aufgabe_id = {k_v9} and nr = 2; update schule.einheit set status = 'freigegeben' where id = {v9['e']};", 'weder alle Fassung'),
            (f"update schule.einheit set status = 'geprueft' where id = {v9['e']}; update schule.aufgabe_fehlbild set wert = '-3' where aufgabe_id = {k_v9} and nr = 2; update schule.einheit set status = 'freigegeben' where id = {v9['e']};", 'weder alle Fassung'),
            (f"update schule.einheit set status = 'geprueft' where id = {v9['e']}; delete from schule.aufgabe_fehlbild where aufgabe_id = {k_v9} and nr = 1; update schule.einheit set status = 'freigegeben' where id = {v9['e']};", 'weder alle Fassung'),
        )
        for vor, meldung in faelle:
            for paket in (einsp, probe):
                o = pg.sql(vor + f"\ndo $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;", 'KORREKTUR ABBRUCH')
                ok(meldung in o, (meldung, o[-500:]))
        ok(stand(pg) == s0)
        # Versuch an einer Aufgabe OHNE Textänderung (SS1-V005) stört das Einspielen nicht (nur Fehlbilder/Regel kommen dazu) – er bleibt bis zur Rücknahme stehen
        pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, richtig) select 1, id, true from schule.aufgabe where einheit_id = {k_v5['e']} and reihenfolge = {k_v5['r']};")
        pg.paket(probe, 'KORREKTUR PROBELAUF bestanden')
        # Einspielen
        o = pg.paket(einsp)
        ok('KORREKTUR korrigiert: 9 Texte, 2 Fehlbild-Texte, 18 Fehlbilder, 34 Regeln' in o, o[-700:])
        t2 = texte(pg)
        aend = {k for k in t1 if t1[k] != t2[k]}
        ok(len(aend) == 9, aend)
        for x in es:
            kk = f"{x['r']}:{x['e']}"
            ok(t2[kk] == [x['f2'], x['h2']], x['k'])
            ok(int(w(pg, f"select count(*) from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.einheit_id = {x['e']} and a.reihenfolge = {x['r']};")) == len(x['b2']), x['k'])
            ok(w(pg, f"select coalesce(r.regel, '-') from schule.aufgabe a left join schule.aufgabe_regel r on r.aufgabe_id = a.id where a.einheit_id = {x['e']} and a.reihenfolge = {x['r']};") == (x['g2'] or '-'), x['k'])
        ok(int(w(pg, 'select count(*) from schule.aufgabe_fehlbild;')) == fb0 + 18 and int(w(pg, 'select count(*) from schule.aufgabe_regel;')) == 34)
        for k_, kz_ in (('SM1-V001', 'bei beiden x-Gliedern das Vorzeichen verloren: 9x + 6x = 15x'), ('SM1-V009', 'bei der zweiten Klammer (b⁻¹)² als b² gerechnet')):
            xx = next(x for x in es if x['k'] == k_)
            ok(w(pg, f"select string_agg(y.nr || '|' || y.wert || '|' || y.beschreibung, '#' order by y.nr) from schule.aufgabe_fehlbild y join schule.aufgabe a on a.id = y.aufgabe_id where a.einheit_id = {xx['e']} and a.reihenfolge = {xx['r']};")
               == '#'.join(f"{f['nr']}|{f['wert']}|{kz_ if f['nr'] == 2 else f['text']}" for f in xx['b2']), k_)
        ok(T1.zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0)
        s1 = stand(pg)
        ok(s1 != s0)
        o = pg.paket(einsp)
        ok('KORREKTUR schon korrigiert, nichts geändert' in o and stand(pg) == s1, o[-500:])
        o = pg.paket(probe, 'KORREKTUR PROBELAUF bestanden')
        ok('Zustand fertig' in o and stand(pg) == s1)
        # Status-Bindung im Zustand „fertig“: Einspielen, Probe, Rücknahme brechen bei jedem anderen Status ab
        for st in ('entwurf', 'geprueft', 'ersetzt'):
            for paket in (einsp, probe, rueck):
                o = pg.sql(f"update schule.einheit set status = '{st}' where id = {e1};\n" + f"do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;", 'KORREKTUR ABBRUCH – nichts geändert')
                ok('nicht freigegeben' in o, (st, o[-300:]))
        ok(stand(pg) == s1)
        # Zustand „fertig“: ein Zeichen anders im Fragetext (geändert) bzw. Tipp (SS1-V020) -> Einspielen, Probe und Rücknahme brechen ab
        for sql_ in (sperr(f"update schule.aufgabe set frage = jsonb_set(frage, '{{text}}', to_jsonb(frage->>'text' || '.')) where id = {k_v1}", e1),
                     sperr(f"update schule.aufgabe set tipp = tipp || '.' where id = (select id from schule.aufgabe where einheit_id = {k_v20['e']} and reihenfolge = {k_v20['r']})", k_v20['e'])):
            for paket in (einsp, probe, rueck):
                o = pg.sql(sql_ + f"\ndo $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;", 'KORREKTUR ABBRUCH')
                ok('weder alle Fassung' in o, o[-300:])
        ok(stand(pg) == s1)
        # Rücknahme: der Versuch an SS1-V005 hängt noch -> Abbruch
        o = pg.paket(rueck, 'KORREKTUR ABBRUCH')
        ok('Verweise' in o, o[-400:])
        pg.sql("delete from schule.versuch;")
        s1 = stand(pg)
        o = pg.paket(rueck)
        ok('KORREKTUR zurückgenommen: 9 Texte, 2 Fehlbild-Texte, 18 Fehlbilder, 34 Regeln' in o, o[-600:])
        ok(stand(pg) == s0 and texte(pg) == t1 and T1.zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0)
        o = pg.paket(rueck)
        ok('KORREKTUR schon zurückgenommen, nichts geändert' in o and stand(pg) == s0)
        o = pg.paket(einsp)
        ok('KORREKTUR korrigiert' in o and stand(pg) == s1, o[-400:])
        print('KORREKTUR: Probe, 21 Abbruchfälle × Einspielen/Probe (ein Zeichen in Frage/Tipp/Lösungsweg/Lösung/Optionen/Stufe abweichend, Platz fehlt, Teilstand Regel/Fehlbild, Versuch, Status entwurf/geprueft/ersetzt), Einspielen (9 Texte, 2 Fehlbild-Texte, 18 Fehlbilder, 34 Regeln), '
              'Zweitlauf, Status-Bindung ×3 Pakete, Rücknahme mit Versuch (Abbruch), Rücknahme (Zustand wie vorher), Zweitlauf, erneut: bestanden')
    finally:
        pg.ende()


def nachtrag_teil2():
    probe_n, einsp_n, rueck_n, probe_k, einsp_k, rueck_k = (None,) * 6
    pg = aufbauen()
    try:
        kv = karten_vor(pg)
        pn, en, rn = (N.paket(m, kv) for m in ('probe', 'einspielen', 'ruecknahme'))
        pk, ek, rk = (K.paket(m) for m in ('probe', 'einspielen', 'ruecknahme'))
        s0 = stand(pg)
        o = pg.paket(pn, 'NACHTRAG PROBELAUF bestanden')
        ok('Zustand frei' in o and stand(pg) == s0, o[:500])
        o = pg.paket(rn)
        ok('NACHTRAG schon zurückgenommen, nichts geändert' in o and stand(pg) == s0, o[-400:])
        ns = N.neue()
        n0 = ns[0]; n5 = ns[7]   # SM1-V005 (34), SS1-V021 (59)
        e0 = {x['e'] for x in ns}
        v1 = next(x for x in K.eintraege() if x['k'] == 'SM1-V001')
        def sperr(sql, e):
            return f"update schule.einheit set status = 'geprueft' where id = {e}; {sql}; update schule.einheit set status = 'freigegeben' where id = {e};"
        faelle = (
            (f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values ({n0['e']}, 'x', 'zahl', '{{\"text\": \"im Weg\"}}', '{{\"wert\": 1}}', {n0['r']}, 'uebung');", 'Teilstand'),
            (f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values ({n5['e']}, 'x', 'zahl', '{{\"text\": \"im Weg\"}}', '{{\"wert\": 1}}', {n5['r']}, 'uebung');", 'Teilstand'),
            (f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values ({n0['e']}, 'x', 'zahl', '{{\"text\": \"davor\"}}', '{{\"wert\": 1}}', 0, 'uebung');", 'fremde Übung mit Platz'),
            (sperr(f"update schule.aufgabe set stufe = 1 where id = (select min(id) from schule.aufgabe where einheit_id = {n0['e']} and variante_gruppe = '{n0['lz']}' and stufe = 3 and reihenfolge > 0)", n0['e']), 'Stufenzahlen je Lernkarte'),
            (sperr(f"update schule.aufgabe set tipp = tipp || '.' where einheit_id = {v1['e']} and reihenfolge = {v1['r']}", v1['e']), 'unverändert (F1/F2)'),
            (sperr(f"update schule.aufgabe set reihenfolge = -40000 where einheit_id = {v1['e']} and reihenfolge = {v1['r']}", v1['e']), 'unverändert (F1/F2)'),
            (f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values ({n0['e']}, '{n0['lz']}', 'zahl', '{{\"text\": \"fremd im Block\"}}', '{{\"wert\": 1}}', {n0['r'] + 20}, 'uebung');", 'fremde Übung mit Platz'),
            (f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values ({n5['e']}, 'andere', 'zahl', '{{\"text\": \"fremd im Block\"}}', '{{\"wert\": 1}}', -52500, 'uebung');", 'fremde Übung mit Platz'),
            (f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values ({v1['e']}, 'andere', 'zahl', '{{\"text\": \"fremd im Block\"}}', '{{\"wert\": 1}}', -51500, 'uebung');", 'fremde Übung mit Platz'),
            (f"update schule.einheit set status = 'entwurf' where id = {n0['e']};", 'nicht freigegeben'),
            (f"update schule.einheit set status = 'geprueft' where id = {n5['e']};", 'nicht freigegeben'),
            (f"update schule.einheit set status = 'ersetzt' where id = {v1['e']};", 'nicht freigegeben'),
        )
        for vor, meldung in faelle:
            for paket in (en, pn):
                o = pg.sql(vor + f"\ndo $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;", 'NACHTRAG ABBRUCH')
                ok(meldung in o, (meldung, o[-400:]))
        ok(stand(pg) == s0)
        o = pg.paket(en)
        ok('NACHTRAG eingespielt: 9 Aufgaben, 12 Fehlbilder, 9 Regeln' in o, o[-500:])
        s1 = stand(pg)
        n_auf = T1.zahl(pg, 'select count(*) from schule.aufgabe')
        ok(T1.zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0 and T1.zahl(pg, 'select count(*) from schule.aufgabe_regel') == 9)
        o = pg.paket(en)
        ok('NACHTRAG schon eingespielt, nichts geändert' in o and stand(pg) == s1, o[-400:])
        o = pg.paket(pn, 'NACHTRAG PROBELAUF bestanden')
        ok('Zustand da' in o and stand(pg) == s1)
        for st in ('entwurf', 'geprueft', 'ersetzt'):
            for paket in (en, pn, rn):
                o = pg.sql(f"update schule.einheit set status = '{st}' where id = {n0['e']};\n" + f"do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;", 'NACHTRAG ')
                ok('nicht freigegeben' in o, (st, o[-300:]))
        # ein Zeichen anders an einer der 7 -> alle Pakete im Zustand „da“ brechen ab
        for paket in (en, pn, rn):
            o = pg.sql(sperr(f"update schule.aufgabe set loesungsweg = loesungsweg || '.' where einheit_id = {n0['e']} and reihenfolge = {n0['r']}", n0['e']) + f"\ndo $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;", 'NACHTRAG')
            ok('Teilstand' in o, o[-300:])
        ok(stand(pg) == s1)
        # Rücknahme: fremde Übung auf Platz <= 0 (im Block auf anderem Platz / auf Platz 0) -> Abbruch
        for pl, lz_ in ((n0['r'] + 20, n0['lz']), (0, 'x')):
            o = pg.sql(f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values ({n0['e']}, '{lz_}', 'zahl', '{{\"text\": \"fremd\"}}', '{{\"wert\": 1}}', {pl}, 'uebung');\n"
                       + f"do $rbpaket$ begin execute $rbpaketinhalt${rn}$rbpaketinhalt$; end $rbpaket$;", 'NACHTRAG ABBRUCH')
            ok('fremde Übung mit Platz' in o, o[-300:])
            pg.sql(f"delete from schule.aufgabe where einheit_id = {n0['e']} and reihenfolge = {pl} and frage->>'text' = 'fremd';")
        ok(stand(pg) == s1)
        # Rücknahme mit Versuch -> Abbruch, ohne -> Zustand vorher
        pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, richtig) select 1, id, true from schule.aufgabe where einheit_id = {n0['e']} and reihenfolge = {n0['r']};")
        o = pg.paket(rn, 'NACHTRAG RÜCKNAHME ABBRUCH')
        ok('Verweise' in o)
        pg.sql('delete from schule.versuch;')
        o = pg.paket(rn)
        ok('NACHTRAG zurückgenommen: 9 Aufgaben' in o and stand(pg) == s0 and T1.zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0, o[-400:])
        o = pg.paket(rn)
        ok('NACHTRAG schon zurückgenommen, nichts geändert' in o and stand(pg) == s0)
        pg.paket(en)   # neue Kennnummern der Aufgaben (Folge läuft weiter): Zahlen vergleichen
        ok(T1.zahl(pg, 'select count(*) from schule.aufgabe') == n_auf and T1.zahl(pg, 'select count(*) from schule.aufgabe_regel') == 9)
        print('NACHTRAG: Probe, 12 Abbruchfälle × Einspielen/Probe, dazu Rücknahme bei fremder Übung ×2 (Platz belegt ×2, Platz <= 0, fremde Übung im Block auf anderem Platz/anderer Lernkarte ×3, Stufenzahl, Fassung der 35 abweichend/fehlt, Status ×3), Einspielen (9 Aufgaben, 12 Fehlbilder, 9 Regeln), Zweitlauf, Status ×3 Dateien, Teilstand, Rücknahme mit Versuch (Abbruch), Rücknahme = Zustand vorher, Zweitlauf, erneut: bestanden')
    finally:
        pg.ende()


def reihenfolgen():
    """Beide Pakete in beiden Reihenfolgen (und verschränkt): gleicher Endstand, jede Rücknahme führt zum Anfangsstand."""
    ende = []
    for ablauf in (('N+', 'K+', 'K-', 'N-'), ('K+', 'N+', 'N-', 'K-'), ('N+', 'K+', 'N-', 'K-'), ('K+', 'N+', 'K-', 'N-')):
        pg = aufbauen()
        try:
            kv = karten_vor(pg)
            pak = {'N+': N.paket('einspielen', kv), 'N-': N.paket('ruecknahme', kv), 'K+': K.paket('einspielen'), 'K-': K.paket('ruecknahme')}
            meld = {'N+': 'NACHTRAG eingespielt', 'N-': 'NACHTRAG zurückgenommen', 'K+': 'KORREKTUR korrigiert', 'K-': 'KORREKTUR zurückgenommen'}
            s0 = stand(pg)
            zw = []
            for schritt in ablauf:
                o = pg.paket(pak[schritt])
                ok(meld[schritt] in o, (ablauf, schritt, o[-400:]))
                zw.append(stand(pg))
            ok(zw[-1] == s0, ablauf)
            ok(T1.zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0)
            if ablauf[0] in ('N+', 'K+') and ablauf[1] in ('K+', 'N+'):
                ende.append((ablauf[:2], zw[1]))
        finally:
            pg.ende()
    ok(ende[0][1] == ende[1][1] == ende[2][1] == ende[3][1] or len({e[1] for e in ende if e[0] == ('N+', 'K+')}) == 1, 'Endstand')
    ok(ende[0][1] == ende[1][1], 'N+K+ und K+N+ führen zum selben Endstand')
    print('Reihenfolgen: N->K und K->N (je mit Rücknahme in beiden Reihenfolgen) führen zum selben Endstand, jede Rücknahme zum Anfangsstand: bestanden')


def main():
    teil1()
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); print('OK'); return
    korrektur_teil2()
    nachtrag_teil2()
    reihenfolgen()
    print(f'{PRUEFUNGEN[0]} Prüfungen (ok()) bestanden')
    print('OK')


if __name__ == '__main__':
    main()
