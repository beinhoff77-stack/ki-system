"""Test des Austausch-Pakets Welle 1 (tools/vtest_sql.py --austausch w1): tools/tests/aus/vtest_w1_austausch{_probe,}.sql – zwölf eingespielte Verstehens-Aufgaben
(Test: VT1A-031, VT1A-051, VT1B-027, VT1B-032, VT1B-037, VT2-038, VT2-098; Korrektur: VT1B-028, VT1B-033, VT1B-039; Sicherung: VT1B-030, VT1B-040) werden nach dem Muster der Bestands-Berichtigung berichtigt: neue Aufgabe einfügen, alte sperren, Kennzeichen umhängen, nichts löschen
(Bericht inhalte/mathe-profi/vtest-1/bericht-welle1-nachbesserung.md).

Teil 1 (immer): Pakete auf dem Stand und deterministisch; Welle 1/2 eingefroren und auf dem Stand; genau die zwölf Kennungen mit den Live-ids (Ersatzweg über den Inhalt im Nachbau geprüft);
  kein DELETE im Paket; neue Plätze = alte + 100 (alle Pools).
Teil 2 (nur mit lokalem Postgres; NACHBAU, NICHT die echte Datenbank), C und ICU de-DE: VTEST-S, Welle 1 (eingefrorenes Paket) eingespielt; Versuche an VT2-038;
  Paket mit den ids des Nachbaus (sonst byte-gleich); falsche Kennnummer -> Abbruch; laufende Sitzung -> Abbruch; Probe rollt zurück; Einspielen: 12 neu, 12 gesperrt,
  12 Kennzeichen umgehängt; alte Zeilen bis auf freigegeben unverändert; Versuche, Sitzungen, übrige Zeilen byteidentisch; Flugtest Schalter 0 unverändert, Schalter 1
  je Etappe genau eine (die neue) Verstehens-Aufgabe, gesperrte nie; Korrektur (Schalter 1, wiederholte Korrekturtests bis der Vorrat
  durch ist) und Nachtest-Auswahl (Schalter 1 und 0) ziehen die neuen statt der alten; Zweitlauf „schon berichtigt“.
Aufruf: python3 -I tools/tests/vtest_w1_austausch_test.py   (endet mit OK)
"""
import hashlib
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
K = sorted(W.AUSTAUSCH['w1']['kennungen'])
KT = ['VT1A-031', 'VT1A-051', 'VT1B-027', 'VT1B-032', 'VT1B-037', 'VT2-038', 'VT2-098']   # Test-Rolle
KK, KS = ['VT1B-028', 'VT1B-033', 'VT1B-039'], ['VT1B-030', 'VT1B-040']                    # Korrektur, Sicherung
assert sorted(KT + KK + KS) == K and sorted(W.AUSTAUSCH['w1']['ids']) == K                  # alle zwölf mit Live-ids (Werkstatt 1307)
err, wert, flug = W1.err, W1.wert, W1.flug


def teil1():
    for a in (['--austausch', 'w1'], ['--welle', '1', '--pakete'], ['--welle', '2', '--pakete']):
        p = W2.py('tools/vtest_sql.py', *a, '--pruefen')
        assert p.returncode == 0, (a, p.stderr[-500:])
    p = W2.py('tools/vtest_sql.py', '--welle', '1', '--pakete')
    assert p.returncode != 0 and 'eingefroren' in p.stderr, 'Welle 1 darf nicht neu geschrieben werden'
    e1, e2 = W.austausch_paket('w1', False), W.austausch_paket('w1', False)
    assert e1 == e2 == (AUS / 'vtest_w1_austausch.sql').read_text(encoding='utf-8'), 'nicht deterministisch'
    pr = (AUS / 'vtest_w1_austausch_probe.sql').read_text(encoding='utf-8')
    assert 'PROBELAUF bestanden' in pr and 'PROBELAUF' not in e1
    alt = e1[e1.index('create temp table vt_a'):e1.index('create temp table vt_x')]
    paare = re.findall(r"^    \('(VT[^']+)', (\d+), ", alt, re.M)
    assert sorted(paare) == sorted((k, str(W.AUSTAUSCH['w1']['ids'][k])) for k in K), paare
    assert 'reservierung' in e1.lower() and 'KEINE Reservierung' in e1
    neu = e1[e1.index('create temp table vt_x'):e1.index('update vt_x x set alt_id')]
    alt_nr = {k: (pl, nr) for k, pl, nr in re.findall(r"^    \('(VT[^']+)', (?:\d+|null::bigint), \d+, '[^']+', '(\w+)', \$vtj\$.*?\$vtj\$::jsonb, (-?\d+), ", alt, re.M)}
    neu_nr = {k: (pl, nr) for k, pl, nr in re.findall(r"^    \('(VT[^']+)', null::bigint, \d+, '[^']+', '(\w+)', \$vtj\$.*?\$vtj\$::jsonb, (-?\d+), ", neu, re.M)}
    assert {k for k in K if alt_nr[k][0] == 'test'} == set(KT) and {k for k in K if alt_nr[k][0] == 'korrektur'} == set(KK) and {k for k in K if alt_nr[k][0] == 'sicherung'} == set(KS), alt_nr
    assert all(alt_nr[k][0] == neu_nr[k][0] for k in K)
    alt_nr, neu_nr = {k: v[1] for k, v in alt_nr.items()}, {k: v[1] for k, v in neu_nr.items()}
    assert sorted(alt_nr) == sorted(neu_nr) == sorted(K) and all(int(neu_nr[k]) == int(alt_nr[k]) + W.PLATZ_VERSATZ for k in K), (alt_nr, neu_nr)
    assert not re.search(r'(?im)^\s*delete\s', e1 + pr), 'kein DELETE'
    assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', e1 + pr)
    md = {n: hashlib.md5((AUS / n).read_bytes()).hexdigest() for n in ('vtest_w1_austausch_probe.sql', 'vtest_w1_austausch.sql')}
    print(f'Teil 1: Pakete auf dem Stand und deterministisch {md}; Welle 1/2 eingefroren; 12 Kennungen mit Live-ids; neue Plätze = alte + 100; kein DELETE')


def korrektur_zuege(pg, e=20, n=12):
    """Schalter 1, Lernender 2, Einheit e, alle Etappen 'fehler': Flugtest, dann n Korrekturtests nacheinander (jeweils abgeschlossen, so dass jede gezogene Aufgabe als
    gestellt gilt). Zwei Läufe: Art Verstehen (V-Aufgaben falsch, R richtig) und Art Rechnen (umgekehrt) – so kommen V- und R-Korrekturen (auch Schema-Aufgaben) dran.
    Ergebnis: Menge aller gezogenen Aufgaben-ids (zurückgerollt)."""
    alle = set()
    for v_falsch in ('true', 'false'):
        out = wert(pg, f"""update schule.regel set wert = '1' where schluessel in ('verstehen_test_an', 'verstehen_landung_an');
do $k$ declare r jsonb; i int; t bigint; begin
  update schule.lernziel_stand set status = 'fehler' where lernender_id = 2 and einheit_id = {e};
  insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, status) select distinct 2, {e}, a.variante_gruppe, 'fehler' from schule.aufgabe a where a.einheit_id = {e}
    and not exists (select 1 from schule.lernziel_stand s where s.lernender_id = 2 and s.einheit_id = {e} and s.lernziel = a.variante_gruppe);
  create temp table kz_zug (id bigint) on commit drop;
  for i in 0..{n} loop
    r := schule.test_starten_intern(2, jsonb_build_object('einheit_id', {e}, 'art', case when i = 0 then 'blocktest' else 'korrektur' end));
    if r->'aufgaben' is null then exit; end if;
    if i > 0 then insert into kz_zug select (x->>'id')::bigint from jsonb_array_elements(r->'aufgaben') x; end if;
    update schule.testsitzung set status = 'abgeschlossen', gestartet_am = now() - make_interval(days => 60 - i), abgeschlossen_am = now() - make_interval(days => 60 - i)
     where lernender_id = 2 and status = 'laeuft' returning id into t;
    insert into schule.versuch (lernender_id, aufgabe_id, client_id, richtig, hilfe, anlauf, testsitzung_id, am)
      select 2, a.id, 'kz-' || t || '-' || a.id, schule.aufgabe_verstehen(a) <> {v_falsch}, 0, 1, t, now() - make_interval(days => 60 - i)
        from schule.aufgabe a where a.id in (select (x->>'id')::bigint from jsonb_array_elements(r->'aufgaben') x);
  end loop;
end $k$;
select string_agg(distinct id::text, ',') from kz_zug;
rollback;""")
        alle |= {int(x) for x in [z for z in out.splitlines() if not z.startswith(('WARNING', 'NOTICE'))][-1].split(',') if x}
    return alle


def nachtest_zuege(pg, schalter, e=20):
    """nachtest_auswahl je Etappe der Einheit e mit der ganzen Menge (alle ungestellt) – Lernender 2, zurückgerollt."""
    out = wert(pg, f"""update schule.regel set wert = '{schalter}' where schluessel = 'verstehen_test_an';
select string_agg(x::text, ',') from (select distinct unnest(schule.nachtest_auswahl(2, {e}, l, n::int)) x from (select variante_gruppe l, count(*) n from schule.aufgabe
  where einheit_id = {e} and pool = 'sicherung' and freigegeben and (schule.verstehen_an(2, 'verstehen_test_an') or not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = id)) group by 1) q) z;
rollback;""")
    return {int(x) for x in [z for z in out.splitlines() if not z.startswith(('WARNING', 'NOTICE'))][-1].split(',') if x}


def teil2(icu):
    if icu: os.environ['RB_PG_ICU'] = icu
    else: os.environ.pop('RB_PG_ICU', None)
    pg = T.PG(T.pg_bin())
    try:
        BT.aufbauen(pg, [])
        W2.bestand(pg, list(W2.W1_EINHEITEN))
        pg.sql(VSE.kern_sql())
        pg.paket((AUS / 'vtest_w1_einspielen.sql').read_text(encoding='utf-8'))
        ids = {k: int(wert(pg, f"select aufgabe_id from schule.aufgabe_vtest where kennung = '{k}'")) for k in K}
        idt = dict(ids)
        pr, ein = W.austausch_paket('w1', True, idt), W.austausch_paket('w1', False, idt)
        live = W.austausch_paket('w1', False)
        for k in K: live = live.replace(f"('{k}', {W.AUSTAUSCH['w1']['ids'][k]}, ", f"('{k}', {ids[k]}, ")
        assert live == ein, 'Testpaket unterscheidet sich vom gelieferten nicht nur in den ids'
        pg.sql(f"insert into schule.testsitzung (lernender_id, art, einheit_id, aufgaben, status, abgeschlossen_am) values (2, 'blocktest', 3, array[{ids['VT2-038']}], 'abgeschlossen', now());\n"
               f"insert into schule.versuch (lernender_id, aufgabe_id, client_id, antwort, richtig, anlauf, testsitzung_id, fehlbild_nr) values (2, {ids['VT2-038']}, 'a1', '{{}}', false, 1, "
               "(select max(id) from schule.testsitzung), 1);")
        sig = lambda t, wo='true': wert(pg, f"select md5(coalesce(string_agg(x::text, '|' order by x::text), '')) from schule.{t} x where {wo}")   # noqa: E731
        idl = ','.join(map(str, ids.values()))
        alt_ohne_frei = lambda: wert(pg, f"select md5(string_agg((to_jsonb(x) - 'freigegeben')::text, '|' order by x.id)) from schule.aufgabe x where id in ({idl})")   # noqa: E731
        mx = int(wert(pg, 'select max(id) from schule.aufgabe'))
        fest = lambda: (sig('aufgabe', f'id not in ({idl}) and id <= {mx}'), sig('aufgabe_fehlbild', f'aufgabe_id <= {mx}'), sig('aufgabe_regel', f'aufgabe_id <= {mx}'),   # noqa: E731
                        sig('aufgabe_vtest', "kennung not in ('" + "','".join(K) + "')"), sig('einheit'), sig('versuch'), sig('testsitzung'), alt_ohne_frei())
        alles = lambda: (sig('aufgabe'), sig('aufgabe_fehlbild'), sig('aufgabe_regel'), sig('aufgabe_vtest'), sig('einheit'), sig('versuch'), sig('testsitzung'))   # noqa: E731
        a0 = alles()
        flug0 = {e: flug(pg, e, 0) for e in (1, 3, 20, 44)}
        korr0, nt0 = korrektur_zuege(pg), nachtest_zuege(pg, 1)
        assert {ids[k] for k in KK} <= korr0 and {ids[k] for k in KS} <= nt0 and not {ids[k] for k in KS} & nachtest_zuege(pg, 0), (korr0, nt0)
        falsch = W.austausch_paket('w1', False, {**idt, 'VT2-098': ids['VT2-098'] + 1})
        out = err(pg.paket(falsch, erwartet_fehler='VTA1 ABBRUCH'))
        assert 'VT2-098' in out and ('nicht den eingespielten Inhalt' in out or 'Einheit/Etappe/Pool' in out), out[:400]
        out = pg.sql(f"insert into schule.testsitzung (lernender_id, art, einheit_id, aufgaben, status) values (2, 'blocktest', 20, array[{ids['VT1B-027']}], 'laeuft');\n"
                     f'do $rbpaket$ begin execute $rbpaketinhalt${ein}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='VTA1 ABBRUCH')
        assert 'laufende Testsitzung' in err(out), err(out)[:400]
        # Verweise auf die alten Korrektur-/Sicherungs-Aufgaben (ids zur Laufzeit gefunden): laufende Korrektur- und Nachtestsitzung, offene Mischkarte, falscher 1. Anlauf
        for k, vor, was in (('VT1B-028', f"insert into schule.testsitzung (lernender_id, art, einheit_id, aufgaben, status) values (2, 'korrektur', 20, array[{ids['VT1B-028']}], 'laeuft');", 'laufende Testsitzung'),
                            ('VT1B-040', f"insert into schule.testsitzung (lernender_id, art, einheit_id, aufgaben, status) values (2, 'nachtest', 20, array[{ids['VT1B-040']}], 'laeuft');", 'laufende Testsitzung'),
                            ('VT1B-039', f"insert into schule.misch_ausgabe (lernender_id, aufgabe_id) values (2, {ids['VT1B-039']});", 'offene Mischkarte'),
                            ('VT1B-030', f"insert into schule.versuch (lernender_id, aufgabe_id, client_id, richtig, hilfe, anlauf, am) values (2, {ids['VT1B-030']}, 'w1x', false, 0, 1, now());",
                             'falscher 1. Anlauf')):
            out = err(pg.sql(vor + f'\ndo $rbpaket$ begin execute $rbpaketinhalt${ein}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='VTA1 ABBRUCH'))
            assert k in out and was in out, (k, out[:400])
        assert alles() == a0
        # Platz +100 belegt: Abbruch (dieselbe Prüfung läuft nach den Sperren noch einmal)
        nb = int(wert(pg, f"select reihenfolge + {W.PLATZ_VERSATZ} from schule.aufgabe where id = {ids['VT1B-040']}"))
        out = pg.sql(f"update schule.einheit set status = 'geprueft' where id = 20;\n"
                     f"insert into schule.aufgabe (einheit_id, pool, variante_gruppe, reihenfolge, frage, antworttyp, loesung, freigegeben, stufe) "
                     f"select einheit_id, pool, variante_gruppe, {nb}, frage, antworttyp, loesung, false, stufe from schule.aufgabe where id = {ids['VT1B-040']};\n"
                     f"update schule.einheit set status = 'freigegeben' where id = 20;\n"
                     f'do $rbpaket$ begin execute $rbpaketinhalt${ein}$rbpaketinhalt$; end $rbpaket$;', erwartet_fehler='VTA1 ABBRUCH')
        assert f'VT1B-040: Platz {nb} in Einheit 20 ist schon belegt' in err(out), err(out)[:400]
        assert alles() == a0
        assert alles() == a0
        # Ersatzweg ohne bekannte id (alte Aufgabe über den Inhalt): Probe mit ids nur für die Test-Rollen besteht ebenso
        out = err(pg.paket(W.austausch_paket('w1', True, {k: ids[k] for k in KT}), erwartet_fehler='PROBELAUF bestanden'))
        assert 'neu eingefügt 12, alte gesperrt 12, Kennzeichen umgehängt 12' in out, out[:600]
        assert alles() == a0
        out = err(pg.paket(pr, erwartet_fehler='PROBELAUF bestanden'))
        assert 'PROBELAUF bestanden' in out and 'alt -> berichtigt | neu eingefügt 12, alte gesperrt 12, Kennzeichen umgehängt 12' in out, out[:800]
        assert alles() == a0
        f0 = fest()
        out = pg.paket(ein)
        m = re.search(r'neu eingefügt (\d+), alte gesperrt (\d+), Kennzeichen umgehängt (\d+), Fehlbilder neu (\d+), Regeln neu (\d+)', out)
        assert m and m.groups()[:3] == ('12', '12', '12') and 'eingespielt' in out, out[-800:]
        assert fest() == f0, 'übrige Zeilen, Versuche, Sitzungen oder die alten Zeilen (außer freigegeben) verändert'
        assert wert(pg, f"select count(*) from schule.aufgabe where id in ({idl}) and not freigegeben") == '12'
        neu_ids = {k: int(wert(pg, f"select aufgabe_id from schule.aufgabe_vtest where kennung = '{k}'")) for k in K}
        assert not set(neu_ids.values()) & set(ids.values())
        assert wert(pg, f"select antworttyp || '/' || coalesce(antworten::text, '-') from schule.aufgabe where id = {neu_ids['VT1B-027']}") == 'luecken/-'
        for e in (1, 3, 20, 44):
            assert flug(pg, e, 0) == flug0[e], e
            f1 = flug(pg, e, 1)
            assert not set(ids.values()) & set(f1) and len(f1) == len(flug0[e]), (e, f1)
            assert {x for x in neu_ids.values() if x in f1} <= {neu_ids[k] for k in K if int(wert(pg, f"select einheit_id from schule.aufgabe where id = {neu_ids[k]}")) == e}, e
            assert {neu_ids[k] for k in KT if int(wert(pg, f"select einheit_id from schule.aufgabe where id = {neu_ids[k]}")) == e} <= set(f1), e
        korr1, nt1 = korrektur_zuege(pg), nachtest_zuege(pg, 1)
        alt_ks, neu_ks = {ids[k] for k in KK + KS}, {neu_ids[k] for k in KK + KS}
        assert {neu_ids[k] for k in KK} <= korr1 and not korr1 & alt_ks, korr1
        assert korr1 - {neu_ids[k] for k in KK} == korr0 - {ids[k] for k in KK}, 'Korrektur: übrige Züge verändert'
        assert {neu_ids[k] for k in KS} <= nt1 and not nt1 & alt_ks and nt1 - neu_ks == nt0 - alt_ks, (nt0, nt1)
        assert not neu_ks & nachtest_zuege(pg, 0), 'Schalter 0: gekennzeichnete Sicherung darf nicht gezogen werden'
        for k in KK + KS:
            assert wert(pg, f"select pool || '/' || coalesce(k.ersetzt_test::text, '-') || '/' || k.schema from schule.aufgabe a join schule.aufgabe_vtest k on k.aufgabe_id = a.id where a.id = {neu_ids[k]}") \
                == ('korrektur' if k in KK else 'sicherung') + '/-/' + ('true' if k == 'VT1B-033' else 'false'), k
        assert 'schon berichtigt, nichts geändert' in pg.paket(ein)
        print(f'[{icu or "C"}] falsche Kennnummer / laufende Sitzung (Flug, Korrektur, Nachtest) / Mischkarte / falscher 1. Anlauf -> Abbruch; Platz belegt -> Abbruch; Probe; Berichtigung: 12 neu, 12 gesperrt, 12 umgehängt, Fehlbilder {m.group(4)}, '
              f'Regeln {m.group(5)}; übrige Zeilen und Versuche byteidentisch; Flugtest Schalter 0 unverändert, Schalter 1 nimmt die neuen; Korrektur {len(korr1)} Züge und '
              f'Nachtest {len(nt1)} Züge mit den neuen statt der alten; Zweitlauf nichts')
    finally:
        pg.ende()


def main():
    teil1()
    if T.pg_bin():
        alt = os.environ.get('RB_PG_ICU')
        try:
            for icu in (None, 'de-DE'): teil2(icu)
        finally:
            if alt is None: os.environ.pop('RB_PG_ICU', None)
            else: os.environ['RB_PG_ICU'] = alt
    print('OK')


if __name__ == '__main__':
    main()
