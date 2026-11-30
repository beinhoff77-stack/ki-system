"""Test der Einspiel-Pakete Welle 3 „Verstehen in Tests“ (tools/vtest_sql.py --welle 3): tools/tests/aus/vtest_w3_{probe,einspielen}.sql.
Sechs Einheiten: vtest-1a gleichungen.einfach (6), groessen.einheiten (50), messen.flaechen (51) – VT1A-146…200; vtest-1b gleichungen.ungleichungen (27),
zahlen.intervalle (40), bruch.prozent_grundwert (55) – VT1B-170…219 (diese drei stehen noch nicht in vtest-1/auswahl.json: AUSWAHL_NACHTRAG im Werkzeug).

Teil 1 (immer): Pakete Welle 3 auf dem Stand, Wellen 1 und 2 auf dem Stand UND byte-gleich zu origin/lernen-app (Welle 2 ist eingespielt); Abgrenzung (Einheiten,
  105 Aufgaben, Kennungen, keine aus Welle 1/2); je Lernziel genau eine Test-Aufgabe, höchstens ein Schema, nie die Test-Aufgabe; Regeln im Katalog; feste Zählung.
Teil 2 (nur mit lokalem Postgres; NACHBAU, NICHT die echte Datenbank), C und ICU de-DE: Bestand aller 18 Einheiten, VTEST-S, Wellen 1 und 2 eingespielt; Welle 3:
  Zwischenstand = Abbruch, nichts geblieben; Probelauf rollt zurück; Einspielen; Zweitlauf „fertig“; Wellen 1/2 weiter „fertig“; Bestand byteidentisch;
  Flugtest je Einheit Schalter 0 = nur Bestand, Schalter 1 = je Verstehens-Lernziel die ersetzende Aufgabe.
Aufruf: python3 -I tools/tests/vtest_w3_test.py   (endet mit OK)
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import vtest_sql as W  # noqa: E402
import vtest_s_einspielen as VSE  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import bestand_berichtigung1_test as BT  # noqa: E402
import vtest_w1_test as W1  # noqa: E402
import vtest_w2_test as W2  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
EINHEITEN = {'gleichungen.einfach': 6, 'groessen.einheiten': 50, 'messen.flaechen': 51, 'gleichungen.ungleichungen': 27, 'zahlen.intervalle': 40, 'bruch.prozent_grundwert': 55}
err, wert, flug = W1.err, W1.wert, W1.flug


def teil1():
    for nr in ('1', '2', '3'):
        p = W2.py('tools/vtest_sql.py', '--welle', nr, '--pakete', '--pruefen')
        assert p.returncode == 0, (nr, p.stderr)
    for n in [f'vtest_w1_{x}.sql' for x in ('probe', 'einspielen', 'ueberschlag_probe', 'ueberschlag_einspielen')] + ['vtest_w2_probe.sql', 'vtest_w2_einspielen.sql']:
        alt = subprocess.run(['git', 'show', f'origin/lernen-app:tools/tests/aus/{n}'], capture_output=True, cwd=str(WURZEL), check=True).stdout
        assert (AUS / n).read_bytes() == alt, f'{n} nicht byte-gleich zu origin/lernen-app'
    gruppen, kontexte = W.welle_daten('3', [])
    kn = [it['k'] for g in gruppen for it in g['items']]
    soll_kn = [f'VT1A-{i}' for i in range(146, 201)] + [f'VT1B-{i}' for i in range(170, 220)]
    assert sorted(kn) == sorted(soll_kn) and len(kn) == 105, sorted(set(kn) ^ set(soll_kn))
    frueher = {it['k'] for nr in ('1', '2') for g in W.welle_daten(nr, [])[0] for it in g['items']}
    assert not frueher & set(kn)
    assert {g['e'] for g in gruppen} == set(EINHEITEN.values())
    for g in gruppen:
        assert [it['pool'] for it in g['items']].count('test') == 1 and sum(it['schema'] for it in g['items']) <= 1, g['gk']
        assert not any(it['schema'] and it['pool'] == 'test' for it in g['items']), g['gk']
    assert not W.regel_ohne_katalog(gruppen)
    nach = sorted(s for k, _ in kontexte for s in k.get('nachgetragen', []))
    texte = {n: (AUS / n).read_text(encoding='utf-8') for n in ('vtest_w3_probe.sql', 'vtest_w3_einspielen.sql')}
    n_fb = sum(len(it['fb']) for g in gruppen for it in g['items'])
    n_rg = sum(1 for g in gruppen for it in g['items'] if it['regel'])
    n_sch = sum(1 for g in gruppen for it in g['items'] if it['schema'])
    quelle = W.quelle_commit(kontexte)
    for n, t in texte.items():
        assert f'Inhalts-Commit {quelle}' in t and f"'aufgaben', 105, 'fehlbilder', {n_fb}, 'regeln', {n_rg}, 'schema', {n_sch}" in t, n
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', t) and ' exception when ' not in t.lower() and 'for update' not in t.lower(), n
        assert 'freigegeben = false' not in t and 'set status' not in t, n
    assert 'PROBELAUF bestanden' in texte['vtest_w3_probe.sql'] and 'PROBELAUF' not in texte['vtest_w3_einspielen.sql']
    print(f'Teil 1: Welle 3 auf dem Stand (Inhalts-Commit {quelle}), {len(gruppen)} Lernziele, 105 Aufgaben, {n_fb} Fehlbilder, {n_rg} Regeln, {n_sch} Schema; '
          f'Auswahl im Speicher nachgetragen: {nach or "keine"}; Wellen 1 und 2 byte-gleich')
    return gruppen, texte, n_fb, n_rg, n_sch


def teil2(gruppen, texte, n_fb, n_rg, n_sch, icu):
    if icu: os.environ['RB_PG_ICU'] = icu
    else: os.environ.pop('RB_PG_ICU', None)
    pg = T.PG(T.pg_bin())
    name = icu or 'C'
    try:
        BT.aufbauen(pg, [])
        W2.bestand(pg, list(W2.W1_EINHEITEN) + list(W2.EINHEITEN) + list(EINHEITEN))
        probe, einsp = texte['vtest_w3_probe.sql'], texte['vtest_w3_einspielen.sql']
        assert 'erst VTEST-S einspielen' in err(pg.paket(einsp, erwartet_fehler='erst VTEST-S einspielen'))
        pg.sql(VSE.kern_sql())
        for n in ('vtest_w1_einspielen.sql', 'vtest_w2_einspielen.sql'):
            pg.paket((AUS / n).read_text(encoding='utf-8'))
        best = wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x where not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id)")
        alles = wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x") + wert(pg, "select count(*) from schule.aufgabe_vtest")
        flug0 = {e: flug(pg, e, 0) for e in EINHEITEN.values()}
        g0 = gruppen[0]
        out = pg.sql(f"select schule.aufgaben_einfuegen({g0['e']}, $j${json.dumps([g0['items'][1]['row']], ensure_ascii=False)}$j$::jsonb);\n"
                     f'do $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='VTW3 ABBRUCH')
        assert 'Zwischenstand' in err(out), err(out)[:400]
        assert wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x") + wert(pg, "select count(*) from schule.aufgabe_vtest") == alles
        L = len(gruppen)
        kopf = (f'VTW3 BERICHT: Lernziele {L} (neu {L}, schon fertig 0) | Aufgaben neu 105 (test {L}, korrektur {2 * L}, sicherung {2 * L}), Kennzeichen 105 (Schema {n_sch}) | '
                f'Regeln {n_rg}, Fehlbilder {n_fb} | Einheiten 6 | Bestand unverändert, nichts gesperrt')
        out = err(pg.paket(probe, erwartet_fehler='PROBELAUF bestanden'))
        assert 'PROBELAUF bestanden' in out and kopf in out and '"sollantworten_richtig": 105' in out and f'"fehlantworten_gueltig_und_falsch": {n_fb}' in out, out[:1500]
        assert wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x") + wert(pg, "select count(*) from schule.aufgabe_vtest") == alles
        out = pg.paket(einsp)
        assert kopf in out and 'eingespielt' in out, out[-800:]
        assert wert(pg, "select md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x where not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id)") == best
        assert f'Lernziele {L} (neu 0, schon fertig {L}) | Aufgaben neu 0' in pg.paket(einsp)
        assert 'schon fertig 25' in pg.paket((AUS / 'vtest_w1_einspielen.sql').read_text(encoding='utf-8'))
        assert 'schon fertig 27' in pg.paket((AUS / 'vtest_w2_einspielen.sql').read_text(encoding='utf-8'))
        for e in EINHEITEN.values():
            assert flug(pg, e, 0) == flug0[e], e
            f1 = flug(pg, e, 1)
            q = (f"from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id where a.einheit_id = {e} and k.ersetzt_test is not null")
            neu = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.aufgabe_id::text, ','), '') {q}").split(',') if x}
            ersetzt = {int(x) for x in wert(pg, f"select coalesce(string_agg(k.ersetzt_test::text, ','), '') {q}").split(',') if x}
            assert neu and ersetzt <= set(flug0[e]) and set(f1) == (set(flug0[e]) - ersetzt) | neu and len(f1) == len(flug0[e]), (e, f1, flug0[e])
        print(f'[{name}] ohne VTEST-S Abbruch; Zwischenstand bricht ab; Probe/Einspielen/Zweitlauf; Wellen 1/2 weiter fertig; Bestand byteidentisch; Flugtest je Modus')
    finally:
        pg.ende()


def main():
    fehlt = [s for s in ('gleichungen.ungleichungen', 'zahlen.intervalle', 'bruch.prozent_grundwert') if not (WURZEL / f'inhalte/mathe-profi/vtest-1b/{s}.json').exists()]
    if fehlt:
        print(f'übersprungen: Lieferung vtest-1b fehlt noch ({", ".join(fehlt)} – kommt über den Schreiber-Zweig)'); print('OK'); return
    a = teil1()
    if not T.pg_bin():
        print('Teil 2 übersprungen (kein Postgres)')
    else:
        alt = os.environ.get('RB_PG_ICU')
        try:
            for icu in (None, 'de-DE'):
                teil2(*a, icu)
        finally:
            if alt is None: os.environ.pop('RB_PG_ICU', None)
            else: os.environ['RB_PG_ICU'] = alt
    print('OK')


if __name__ == '__main__':
    main()
