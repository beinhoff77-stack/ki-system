"""Test der Runde mit Namen „rollend-formeln“ (Ordner inhalte/mathe-profi/rollend-formeln/, 40 Übungsaufgaben RFO-V001…040 für gleichungen.formeln, Einheit 21):
tools/rollend_sql.py (NAMENSRUNDEN formeln = 50, OHNE_MAX_R) und tools/rollend_paket_sql.py --runde formeln -> tools/tests/aus/rollend_formeln_{probe,einspielen}.sql,
rb_nachtrag_formeln{_probe,}.sql.

Teil 1 (immer): Pakete auf dem Stand (--pruefen); ALLE bisherigen Pakete unter tools/tests/aus byte-gleich zu origin/lernen-app und Runde 15 weiter auf dem Stand;
  Plätze 50001…50040 (über dem Bestand 545, unter den Verstehens-Testplätzen 80000 + …, nicht negativ); Kopf nennt Runde formeln, 1 Einheit.
Teil 2 (nur mit lokalem Postgres; NACHBAU wie tools/tests/regelbezug_sql_test.py – NICHT die echte Datenbank), C und ICU de-DE: Einheit 21 mit Bestand bis 545 und
  Verstehens-Aufgaben bei 82001… und −97999…; Probe rollt zurück; Nachtrag vor den Aufgaben bricht ab; Einspielen (+40 Aufgaben, Fehlbilder fest);
  Wiederholung bricht ab; Nachtrag-Probe, Nachtrag, Wiederholung 0; Negativfall: eine Aufgabe (anderer Vorrat) im Platzblock 50000…50999 -> Abbruch, nichts geändert.
Aufruf: python3 -I tools/tests/rollend_formeln_test.py   (endet mit OK; ohne den Ordner rollend-formeln: übersprungen)
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import rollend_sql as RS  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
ORDNER = WURZEL / 'inhalte/mathe-profi/rollend-formeln'
DATEIEN = ['rollend_formeln_probe.sql', 'rollend_formeln_einspielen.sql', 'rb_nachtrag_formeln_probe.sql', 'rb_nachtrag_formeln.sql']
E = 21


def py(*a):
    return subprocess.run([sys.executable, '-I', *a], capture_output=True, text=True, cwd=str(WURZEL))


def err(out):
    z = [x for x in out.splitlines() if 'ERROR:' in x]
    assert z, out[-600:]
    return z[0]


def teil1():
    for r in ('15', 'formeln'):
        p = py('tools/rollend_paket_sql.py', '--runde', r, '--pruefen')
        assert p.returncode == 0, (r, p.stderr[-500:])
    namen = subprocess.run(['git', 'ls-tree', '--name-only', 'origin/lernen-app', 'tools/tests/aus/'], capture_output=True, text=True, cwd=str(WURZEL), check=True).stdout.split()
    for n in namen:
        alt = subprocess.run(['git', 'show', f'origin/lernen-app:{n}'], capture_output=True, cwd=str(WURZEL), check=True).stdout
        assert hashlib.md5((WURZEL / n).read_bytes()).hexdigest() == hashlib.md5(alt).hexdigest(), f'{n} nicht byte-gleich'
    assert RS.runde_von('inhalte/mathe-profi/rollend-formeln/x.json') == 50 and RS.runde_von('inhalte/mathe-profi/rollend-7/x.json') == 7 and RS.runden_name(50) == 'formeln'
    t = {n: (AUS / n).read_text(encoding='utf-8') for n in DATEIEN}
    rs = sorted(int(x) for x in re.findall(r'"r": (\d+)', t['rollend_formeln_einspielen.sql']))
    assert rs == list(range(50001, 50041)), rs[:3]
    assert 'Runde formeln: 40 Aufgaben (1 Einheit' in t['rollend_formeln_einspielen.sql'] and '(ohne max_r): im Platzblock' in t['rollend_formeln_einspielen.sql']
    assert 'PROBELAUF bestanden' in t['rollend_formeln_probe.sql'] and 'PROBELAUF bestanden' in t['rb_nachtrag_formeln_probe.sql']
    for n in DATEIEN:
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', t[n]), n
    m = re.search(r'FEST GEPRÜFT: \+40 Aufgaben, \+(\d+) Fehlbilder', t['rollend_formeln_einspielen.sql'])
    n_r = int(re.search(r'\+(\d+) Regelzuordnungen beim Erstlauf', t['rb_nachtrag_formeln.sql']).group(1))
    print(f'Teil 1: Pakete auf dem Stand, {len(namen)} bisherige Pakete byte-gleich, Plätze 50001…50040, {m.group(1)} Fehlbilder, {n_r} Regeln im Nachtrag')
    return t, int(m.group(1)), n_r


def zahl(pg, sql):
    return int(pg.sql('\\pset tuples_only on\n' + sql).split()[0])


def teil2(t, n_f, n_r, icu):
    if icu: os.environ['RB_PG_ICU'] = icu
    else: os.environ.pop('RB_PG_ICU', None)
    pg = T.PG(T.pg_bin())
    try:
        pg.sql(T.nachbau_sql())
        pg.paket((AUS / 'rb_s_einspielen.sql').read_text(encoding='utf-8'))   # RB-S (aufgabe_regel, aufgabe_fehlbild)
        plan = json.loads((WURZEL / 'inhalte/plan/rollend-einheiten.json').read_text(encoding='utf-8'))
        lz = plan['einheiten']['gleichungen.formeln']['lz']
        kb = T.auszug('20261118_w150_f_stufen_typ_bonus.sql', 'create or replace function schule.aufgaben_einfuegen(', '$function$;\n')
        for alt, neu in (("reihenfolge, pool, typ)", "reihenfolge, pool, typ, form, zaehlt)"), ("x->>'g' from q", "x->>'g', x->>'form', x->>'zaehlt' from q")):
            kb = kb.replace(alt, neu)
        pg.sql(kb)
        etappen = json.dumps({'etappen': [{'lernziel': l} for l in lz]}, ensure_ascii=False)
        pg.sql(f"""update schule.einheit set inhalt = $j${etappen}$j$::jsonb where id = {E};
insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, tipp, loesungsweg, reihenfolge, pool) values
  ({E}, '{lz[0]}', 'zahl', '{{"text": "Bestand 21 u"}}', '{{"wert": 1}}', 't', 'w', 540, 'uebung'),
  ({E}, '{lz[0]}', 'zahl', '{{"text": "Bestand 21 t"}}', '{{"wert": 1}}', 't', 'w', 545, 'test'),
  ({E}, '{lz[0]}', 'zahl', '{{"text": "Verstehen test"}}', '{{"wert": 1}}', 't', 'w', 82001, 'test'),
  ({E}, '{lz[0]}', 'zahl', '{{"text": "Verstehen korrektur"}}', '{{"wert": 1}}', 't', 'w', -97999, 'korrektur');""")
        stand = lambda: tuple(zahl(pg, f'select count(*) from schule.{x};') for x in ('aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel'))   # noqa: E731
        a0, f0, r0 = stand()
        # Negativfall Platzblock (anderer Vorrat): Abbruch, nichts geblieben
        out = pg.sql(f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values ({E}, '{lz[0]}', 'zahl', '{{\"text\": \"im Block\"}}', '{{\"wert\": 2}}', 50500, 'sicherung');\n"
                     f'do $rbpaket$ begin execute $rbpaketinhalt${t["rollend_formeln_einspielen.sql"]}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='ABBRUCH')
        assert 'im Platzblock des Pakets liegt schon eine Aufgabe' in err(out), err(out)[:400]
        assert stand() == (a0, f0, r0)
        out = err(pg.paket(t['rollend_formeln_probe.sql'], erwartet_fehler='PROBELAUF bestanden'))
        assert f'Runde formeln Aufgaben-Paket: 40 Aufgaben, {n_f} Fehlbilder, 0 Regelzuordnungen neu' in out, out[:600]
        assert stand() == (a0, f0, r0)
        assert '0 Übungsaufgaben an Einheit 21' in err(pg.paket(t['rb_nachtrag_formeln.sql'], erwartet_fehler='RB-S Regelbezug ABBRUCH'))
        out = pg.paket(t['rollend_formeln_einspielen.sql'])
        assert f'Runde formeln Aufgaben-Paket: 40 Aufgaben, {n_f} Fehlbilder, 0 Regelzuordnungen neu' in out
        assert stand() == (a0 + 40, f0 + n_f, r0)
        assert zahl(pg, f"select count(*) from schule.aufgabe where einheit_id = {E} and reihenfolge between 50001 and 50040 and pool = 'uebung'") == 40
        assert 'schon belegt' in err(pg.paket(t['rollend_formeln_einspielen.sql'], erwartet_fehler='schon belegt'))
        out = err(pg.paket(t['rb_nachtrag_formeln_probe.sql'], erwartet_fehler='PROBELAUF bestanden'))
        assert f'{n_r} Regelzuordnungen neu' in out and stand() == (a0 + 40, f0 + n_f, r0), out[:600]
        assert f'Runde formeln Regel-Nachtrag: 0 Aufgaben, 0 Fehlbilder, {n_r} Regelzuordnungen neu' in pg.paket(t['rb_nachtrag_formeln.sql'])
        assert '0 Aufgaben, 0 Fehlbilder, 0 Regelzuordnungen neu' in pg.paket(t['rb_nachtrag_formeln.sql'])
        assert stand() == (a0 + 40, f0 + n_f, r0 + n_r)
        print(f'[{icu or "C"}] Platzblock belegt -> Abbruch; Probe; Nachtrag vor Aufgaben -> Abbruch; Einspielen (+40, +{n_f}); Wiederholung bricht ab; Nachtrag (+{n_r}), Wiederholung 0')
    finally:
        pg.ende()


def main():
    if not ORDNER.exists():
        print('übersprungen: Ordner inhalte/mathe-profi/rollend-formeln fehlt (kommt über den Schreiber-Zweig)'); print('OK'); return
    a = teil1()
    if T.pg_bin():
        alt = os.environ.get('RB_PG_ICU')
        try:
            for icu in (None, 'de-DE'): teil2(*a, icu)
        finally:
            if alt is None: os.environ.pop('RB_PG_ICU', None)
            else: os.environ['RB_PG_ICU'] = alt
    print('OK')


if __name__ == '__main__':
    main()
