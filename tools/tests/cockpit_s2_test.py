"""Test für COCKPIT-S2 (Lehrer-Cockpit Schritt 2): tools/tests/cockpit_s2_einspielen.py, Migration 20261222_cockpit_s2.sql, Pakete aus/cockpit_s2_*.sql.

Teil 1: Pakete auf dem Stand, eine do-Anweisung, kein DROP/DELETE/BEGIN/COMMIT, mischkarten_waehlen wird nicht angefasst.
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten – NICHT die echte Datenbank):
  Nachbau = WD-6-Nachbau (tools/tests/wd6_test.py: Mischkarten, Wiederholung, karte_buchen) + WD-6 eingespielt + echter Wertungstrigger (I-3:
  versuch_karte, offene_entscheiden, versuch_buchen; Buchung der Expedition als Stummel) + Voraussetzungen von COCKPIT-S1 + COCKPIT-S1 eingespielt.
  mischkarten ohne Besprechung: Probelauf in vielen zufälligen Lagen (fällig/nicht fällig, Stau, Fehlerkarten) – Ausgabe vorher = nachher.
  Einspielen, Zweitlauf. Besprechung: aufnehmen (anfrage_id, Wiederholung, andere Anfrage gleiche ID), Neue Aufgabe, in_besprechung, Besprechung lesen
  (Fehler-Aufgaben ohne Antwort des Kindes), entfernen, besprochen (Ablage), Nachprüfungskarte vorn (Vorrang vor fällig), je Etappe/Tag eine,
  Tageshöchstzahl, Zurücknehmen nur ohne Antwort und nur letzte Besprechung, Nachprüfung zählt Erstantwort je Lerntag (2. Anlauf nicht; Neue Aufgabe
  und Fehler-Aufgaben nicht; jede Stufe, auch Stufe 1 bei Fehlerstufe 3), 1 falsch + 2 richtig = bestanden -> verschwindet, einzelner Fehler während
  der Nachprüfung holt nicht nach oben, 2 falsch = wieder da (oben), nach bestanden normale Eingangsregel, überfällig, zu wenige Aufgaben; Rechte; Abbruchfälle.
Aufruf: python3 -I tools/tests/cockpit_s2_test.py   (endet mit OK)
"""
import json
import random
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import cockpit_s2_einspielen as E  # noqa: E402
import cockpit_s1_test as C1T  # noqa: E402
import wd6_test as W6T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j, fehlerzeile, funktion = W6T.text, W6T.j, W6T.fehlerzeile, C1T.funktion


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/cockpit_s2_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'cockpit_s2_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'cockpit_s2_einspielen.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'COCKPIT-S2 PROBELAUF %s' in probe and 'PROBELAUF' not in einsp
    dg = (AUS / 'cockpit_s2_diagnose_lesen.sql').read_text(encoding='utf-8')
    dcode = '\n'.join(z for z in dg.split('\n') if not z.lstrip().startswith('--'))
    assert dcode.strip().startswith('with') and not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|truncate|perform|temp|temporary)\b', dcode)
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?i)\b(drop|delete)\b', code)
        assert not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', code)
        assert code.strip().startswith('do $ck2$') and code.strip().endswith('end $ck2$;')
        assert 'function schule.mischkarten_waehlen' not in code
        assert re.findall(r'create trigger \w+', code) == ['create trigger cockpit_versuch_erstwert'], 'genau ein Trigger (Gegenprüfung 1374)'
    ms = (AUS / 'cockpit_s2_messung_lesen.sql').read_text(encoding='utf-8')
    mcode = '\n'.join(z for z in ms.split('\n') if not z.lstrip().startswith('--'))
    assert 'begin transaction read only;' in mcode and mcode.strip().endswith('rollback;')
    assert not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|truncate|perform|commit)\b|\bschule\.mischkarten\(', mcode)
    print('Teil 1 bestanden: Pakete auf dem Stand, eine do-Anweisung, kein DROP/DELETE, mischkarten_waehlen und Trigger unberührt')
    return probe, einsp


EXTRA = r"""
alter table schule.aufgabe add column antworten jsonb, add column loesung jsonb default '{"wert": 1}', add column loesungsweg text;
alter table schule.versuch add column dauer_ms integer, add column dauer_unterbrochen boolean;
alter table schule.testsitzung add column flug_geschafft boolean, add column if not exists abgeschlossen_am timestamptz;
create table schule.thema (id bigint primary key, schluessel text not null, unterthema text, fach text default 'Mathematik');
create table schule.etappe_text (thema_id bigint, lernziel text, kann text, primary key (thema_id, lernziel));
create table schule.aufgabe_regel (aufgabe_id bigint primary key, regel text not null, am timestamptz not null default now());
insert into schule.aufgabe_regel values (101, 'rr.test.regel');
insert into schule.thema values (1, 'flug10', 'Flug Zehn'), (2, 'flug11', 'Flug Elf'), (3, 'flug12', 'Flug Zwölf');
update schule.einheit set thema_id = id - 9 where id in (10, 11, 12);
insert into schule.etappe_text values (1, 'A', 'Du kannst A');
create role council_mcp nologin;
create schema if not exists api;
create function schule.wer_tn(p text) returns bigint language plpgsql set search_path to '' as $$
begin if p not in ('eltern', 'kind', 'fremd') then raise exception 'Nicht angemeldet' using errcode = 'P0001'; end if; return 1; end $$;
create function schule.ist_leiter(p text) returns boolean language sql set search_path to '' as $$ select p in ('eltern', 'fremd') $$;
create function schule.zugriff(p text, l bigint) returns bigint language plpgsql set search_path to '' as $$
begin if p = 'fremd' then raise exception 'Kein Zugriff auf diesen Lernenden' using errcode = 'P0001'; end if; return l; end $$;
create function schule.ww_von(p text) returns text language sql set search_path to '' as $$ select 'eltern:App' $$;
create or replace function schule.expedition_buchen(p_l bigint, p_aufgabe bigint, p_richtig boolean, p_hilfe smallint, p_anlauf smallint, p_zeit timestamptz)
 returns void language sql set search_path to '' as $$ select $$;
-- weitere Aufgaben in Etappe A (Stufe 2/3), damit es eine ungesehene „Neue Aufgabe“ und eigene Nachprüfungsaufgaben gibt
insert into schule.aufgabe (id, einheit_id, variante_gruppe, stufe, zaehlt, pool) values
  (104, 10, 'A', 2, null, 'uebung'), (105, 10, 'A', 3, null, 'uebung'), (106, 10, 'A', 2, null, 'uebung'), (107, 10, 'A', 3, null, 'uebung'),
  (108, 10, 'A', 1, null, 'uebung'),   -- Stufe 1: zählt in der Nachprüfung (jede Stufe), kommt aber nie als Mischkarte
  (114, 10, 'B', 2, null, 'uebung'), (115, 10, 'B', 3, null, 'uebung'), (116, 10, 'B', 2, null, 'uebung'), (124, 10, 'C', 2, null, 'uebung'), (125, 10, 'C', 3, null, 'uebung');
"""


def nachbau(pg):
    pg.sql(W6T.nachbau_sql() + W6T.GRUND)
    pg.paket((AUS / 'wd6_einspielen.sql').read_text(encoding='utf-8'))
    # echter Wertungstrigger (I-3) statt des Buchungs-Stummels; Buchung wie live über versuch_buchen
    pg.sql(EXTRA
           + funktion('20261202_bd_s2_bedingung_ausgabe.sql', 'create or replace function schule.loesung_sicht(') + '\n'
           + funktion('20261123_lw_s_wackelt_status.sql', 'create or replace function schule.fehler_endgueltig_am(') + '\n'
           + funktion('20261120_i3_lernregeln_nachpruefung.sql', 'create or replace function schule.versuch_buchen(') + '\n'
           + funktion('20261120_i3_lernregeln_nachpruefung.sql', 'create or replace function schule.offene_entscheiden(') + '\n'
           + funktion('20261120_i3_lernregeln_nachpruefung.sql', 'create or replace function schule.versuch_karte(') + '\n')
    pg.paket((AUS / 'cockpit_s1_einspielen.sql').read_text(encoding='utf-8'))


def v(l, a, richtig=True, tage=0, minuten=0, anlauf=None, misch=False, hilfe=0, ts=None):
    """Antwort im Nachbau. Zurückdatiert (tage > 0) steht sie für eine Antwort von damals: dann ist auch ihre Ereigniszeit (Erstwert) die damalige."""
    nach = (f"do $ew$ begin if to_regclass('schule.cockpit_np_erstwert') is not null then "
            f"update schule.cockpit_np_erstwert e set am = x.am from schule.versuch x where x.id = e.versuch_id and x.lernender_id = {l} "
            f"and x.aufgabe_id = {a} and e.am > x.am + interval '1 minute'; end if; end $ew$;") if tage > 0 else ''
    return nach_einfuegen(l, a, richtig, tage, minuten, anlauf, misch, hilfe, ts) + nach


def nach_einfuegen(l, a, richtig, tage, minuten, anlauf, misch, hilfe, ts):
    return (f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, misch, testsitzung_id, am, client_id, antwort) values "
            f"({l}, {a}, {str(richtig).lower()}, {hilfe}, {'null' if anlauf is None else anlauf}, {str(misch).lower()}, {'null' if ts is None else ts}, "
            f"now() - interval '{tage} days {minuten} minutes', gen_random_uuid()::text, '{{\"wert\": \"7\"}}');")


def api(pg, f, daten, schl='eltern', fehler=None):
    sql = f"select api.{f}('{schl}', {E.sq(json.dumps(daten))}::jsonb);"
    return pg.sql(sql, fehler) if fehler else j(pg, sql)


def etappen(c):
    return {(f['einheit_id'], e['lernziel']): e for f in c['fluege'] for e in f['etappen']}


def lage_zufall(pg, rnd):
    """zufällige Lage der Karten von Kind 1 und Testkind 3 (gelandet, fällig seit n Tagen, nicht fällig, Stufe) und offene Ausgaben"""
    sql = ["delete from schule.misch_ausgabe;" if False else "update schule.misch_ausgabe set verfallen_am = now() where verfallen_am is null and eingeloest_am is null;"]
    for l in (1, 3):
        for e, lz in ((10, 'A'), (10, 'B'), (10, 'C'), (11, 'X'), (11, 'Y'), (12, 'P'), (12, 'R')):
            w = rnd.random()
            if w < 0.25:
                sql.append(f"update schule.karte_stand set sitzt = false where lernender_id = {l} and einheit_id = {e} and lernziel = '{lz}';")
            elif w < 0.65:
                sql.append(W6T.karte(l, e, lz, tage_faellig=rnd.randint(0, 9), stufe=rnd.randint(0, 3)))
            else:
                sql.append(W6T.karte(l, e, lz, nicht_faellig=True, stufe=rnd.randint(0, 3)))
    sql.append(f"update schule.regel set wert = '{rnd.choice([0, 0, 1])}' where schluessel = 'fehlerkarten_an';")
    pg.sql('\n'.join(sql))


def teil2(probe, einsp):
    pg = T.PG(T.pg_bin())
    fa = []
    try:
        nachbau(pg)
        # Kind 1 hat schon gelernt (aktueller Flug 10): Übungsantworten, damit mischkarten im Vergleich läuft
        pg.sql(v(1, 101, True, tage=2) + v(3, 101, True, tage=2))
        # ---------- mischkarten ohne Besprechung: vorher = nachher, viele zufällige Lagen (Probelauf vergleicht je Kind) ----------
        rnd = random.Random(1361)
        for i in range(int(__import__('os').environ.get('CK2_LAGEN', '12'))):
            lage_zufall(pg, rnd)
            out = fehlerzeile(pg.paket(probe, 'ERROR:'))
            m = re.search(r'mischkarten ohne Besprechung gleich (\d+)/(\d+)', out)
            assert m and m.group(1) == m.group(2) and int(m.group(2)) == 2, out
        assert 'COCKPIT-S2 PROBELAUF bestanden – angewandt' in out, out
        assert len(out[out.index('COCKPIT-S2 PROBELAUF'):]) < 600
        fa.append('mischkarten ohne Besprechung: 12 zufällige Lagen × 2 Kinder, Ausgabe vorher = nachher; Probelauf bestanden, < 600 Zeichen')
        # Probe ohne geeignete Etappe (Testkind ohne gelandete Etappe): meldet „NICHT vollständig … Kartenprüfung übersprungen“, kein Abbruch
        o3 = fehlerzeile(pg.sql("update schule.karte_stand set sitzt = false where lernender_id = 3;\n" + probe, 'ERROR:'))
        assert 'COCKPIT-S2 PROBELAUF NICHT vollständig' in o3 and 'keine geeignete Etappe des Testkinds' in o3 and 'ABBRUCH' not in o3, o3
        # Diagnose-Abfrage (nur SELECT, braucht nur S1): Entscheidungsgrößen der Probe-Lage
        dg = j(pg, (AUS / 'cockpit_s2_diagnose_lesen.sql').read_text(encoding='utf-8'))
        assert dg['kind_id'] == 3 and dg['etappen_mit_karte_moeglich'] >= 1 and dg['probe_waehlt'] and all('gruende' in x for x in dg['etappen']), dg
        # wie live: offene Mischkarten des Testkinds (aktuell und veraltet) in allen Etappen -> Diagnose nennt den Grund; die Probe stellt ihre Lage selbst her
        mk3 = j(pg, "select schule.mischkarten(3, 10, 8);")
        assert mk3, 'Testkind bekommt Mischkarten'
        pg.sql("update schule.misch_ausgabe set ausgegeben_am = now() - interval '2 days' where lernender_id = 3 and eingeloest_am is null and verfallen_am is null "
               "and id = (select min(id) from schule.misch_ausgabe where lernender_id = 3 and eingeloest_am is null and verfallen_am is null);")
        dg = j(pg, (AUS / 'cockpit_s2_diagnose_lesen.sql').read_text(encoding='utf-8'))
        gr = {g for x in dg['etappen'] for g in x['gruende']}
        assert {'offene_mischkarte_aktuell', 'offene_mischkarte_veraltet'} <= gr and dg['offene_mischkarten']['aktuell'] >= 1, dg
        ma0 = text(pg, "select md5(string_agg(m::text, '|' order by m.id)) from schule.misch_ausgabe m where lernender_id = 3;")
        o4 = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'COCKPIT-S2 PROBELAUF bestanden' in o4 and 'offene Mischkarten in der Probe abgeschlossen' in o4, o4
        assert text(pg, "select md5(string_agg(m::text, '|' order by m.id)) from schule.misch_ausgabe m where lernender_id = 3;") == ma0
        pg.sql("update schule.misch_ausgabe set verfallen_am = now() where lernender_id = 3 and verfallen_am is null and eingeloest_am is null;")
        fa.append('Probe ohne geeignete Etappe: NICHT vollständig; mit offenen Mischkarten des Testkinds: Probe schließt sie in der Untertransaktion ab, '
                  'Karte geprüft, Ausgaben danach unverändert; Diagnose nennt die Gründe je Etappe')
        out2 = fehlerzeile(pg.sql(f"do $u$ begin begin execute $p${probe}$p$; exception when others then raise exception '%', sqlerrm; end; end $u$;", 'ERROR:'))
        assert out2[out2.index('COCKPIT-S2 PROBELAUF'):].split(';')[0] == out[out.index('COCKPIT-S2 PROBELAUF'):].split(';')[0]
        fa.append('Probelauf auch in einer umschließenden Untertransaktion')

        out = pg.paket(einsp)
        assert 'COCKPIT-S2 eingespielt – Regeln neu angelegt: 4; mischkarten ohne Besprechung gleich 2/2' in out, out[-500:]
        z = lambda: text(pg, "select md5(string_agg(p.oid::regprocedure::text || md5(p.prosrc), '|' order by 1)) from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace);")  # noqa: E731
        z1 = z()
        assert 'schon eingespielt, nichts geändert' in pg.paket(einsp) and z() == z1
        assert 'war schon eingespielt' in fehlerzeile(pg.paket(probe, 'ERROR:'))
        fa.append('Einspielen; Zweitlauf und Probe danach ändern nichts')

        # ---------- Besprechung ----------
        pg.sql("update schule.regel set wert = '0' where schluessel = 'fehlerkarten_an';")
        # Fehler in A (zwei Aufgaben, endgültig: ohne zweite Chance), in B einer, in C einer (vor Tagen); danach die Karten (gelandet, A/B/C nicht fällig)
        pg.sql(v(1, 101, False, tage=8) + v(1, 102, False, tage=7) + v(1, 111, False, tage=7) + v(1, 121, False, tage=9))
        pg.sql(W6T.karte(1, 10, 'A', nicht_faellig=True, stufe=2) + W6T.karte(1, 10, 'B', nicht_faellig=True, stufe=2) + W6T.karte(1, 10, 'C', nicht_faellig=True, stufe=2)
               + W6T.karte(1, 11, 'X', tage_faellig=3, stufe=1))
        c = j(pg, "select schule.cockpit_lesen(1);")
        assert etappen(c)[(10, 'A')]['zustand'] == 'zu_besprechen' and c['besprechung'] == {'offen': None, 'fruehere': 0}, (etappen(c)[(10, 'A')], c['besprechung'])
        api(pg, 'schule_cockpit_besprechung_etappe', {'lernender_id': 1, 'einheit_id': 10, 'lernziel': 'A'}, fehler='anfrage_id')
        r = api(pg, 'schule_cockpit_besprechung_etappe', {'lernender_id': 1, 'einheit_id': 10, 'lernziel': 'A', 'anfrage_id': 'seite-0001'})
        bid = r['besprechung_id']
        assert r['geaendert'] and bid
        r2 = api(pg, 'schule_cockpit_besprechung_etappe', {'lernender_id': 1, 'einheit_id': 10, 'lernziel': 'A', 'anfrage_id': 'seite-0001'})
        assert r2['wiederholt'] and not r2['geaendert'] and r2['besprechung_id'] == bid
        api(pg, 'schule_cockpit_besprechung_etappe', {'lernender_id': 1, 'einheit_id': 10, 'lernziel': 'B', 'anfrage_id': 'seite-0001'}, fehler='schon für eine andere Anfrage')
        for lz, an in (('B', 'seite-0002'), ('C', 'seite-0003')):
            assert api(pg, 'schule_cockpit_besprechung_etappe', {'lernender_id': 1, 'einheit_id': 10, 'lernziel': lz, 'anfrage_id': an})['besprechung_id'] == bid
        e = etappen(j(pg, "select schule.cockpit_lesen(1);"))
        assert e[(10, 'A')]['zustand'] == 'in_besprechung' and e[(10, 'A')]['besprechung']['zustand_vorher'] == 'zu_besprechen', e[(10, 'A')]
        b = api(pg, 'schule_cockpit_besprechung_lesen', {'lernender_id': 1})['besprechung']
        ea = next(x for x in b['etappen'] if x['lernziel'] == 'A')
        assert sorted(f['id'] for f in ea['fehler_aufgaben']) == [101, 102] and not any('antwort' in f or 'erst_antwort' in f for f in ea['fehler_aufgaben']) and ea['kann'] == 'Du kannst A', ea
        assert ea['neue_aufgabe']['id'] in (104, 106) and 'schon_gesehen_am' not in ea['neue_aufgabe'] and ea['erklaerung'] == {'einheit_id': 10, 'lernziel': 'A'}
        neue_a = ea['neue_aufgabe']['id']
        # entfernen (C) und wieder aufnehmen geht; Rechte
        assert api(pg, 'schule_cockpit_besprechung_etappe', {'lernender_id': 1, 'einheit_id': 10, 'lernziel': 'C', 'anfrage_id': 'seite-0004', 'entfernen': True})['geaendert']
        api(pg, 'schule_cockpit_besprechung_lesen', {'lernender_id': 1}, schl='kind', fehler='Nur Eltern/Lehrer')
        api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'besprechung_id': bid, 'einheit_id': 10, 'lernziel': 'A', 'anfrage_id': 'x-00000001'}, schl='fremd', fehler='Kein Zugriff')
        fa.append('Besprechung: aufnehmen (legt an), anfrage_id idempotent / andere Anfrage abgewiesen, in_besprechung, Fehler-Aufgaben ohne Antwort, Neue Aufgabe ungesehen, entfernen, Rechte')

        # besprochen A und B -> Ablage; Fehler erledigt; Zustand besprochen (unten)
        r = api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'besprechung_id': bid, 'einheit_id': 10, 'lernziel': 'A', 'anfrage_id': 'seite-0005'})
        assert r['geaendert'] and not r['abgelegt']
        r = api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'besprechung_id': bid, 'einheit_id': 10, 'lernziel': 'B', 'anfrage_id': 'seite-0006'})
        assert r['abgelegt'] is True
        c = j(pg, "select schule.cockpit_lesen(1);")
        e = etappen(c)
        assert e[(10, 'A')]['zustand'] == 'besprochen' and e[(10, 'A')]['bereich'] == 'unten' and e[(10, 'A')]['falsch'] == 0, e[(10, 'A')]
        assert e[(10, 'A')]['verlauf']['besprochen_anzahl'] == 1 and e[(10, 'A')]['verlauf']['nachpruefung']['soll'] == 3
        assert c['besprechung'] == {'offen': None, 'fruehere': 1}, c['besprechung']
        fa.append('Besprochen: Fehler erledigt, unten als besprochen mit Verlauf; Besprechung abgelegt, frühere zählen')

        # Nachprüfungskarten: Vorrang vor fällig (X ist fällig), je Etappe eine, nicht die Neue Aufgabe; Stufe >= Fehlerstufe wird bevorzugt (A: Fehlerstufe 3
        # gesetzt -> Karte aus Stufe 3, obwohl Stufe-2-Aufgaben ungesehen da sind), nie Stufe 1 (keine zulässige Mischkarte)
        pg.sql("update schule.cockpit_besprechung_etappe set stufe = 3 where lernender_id = 1 and lernziel = 'A';")
        mk = j(pg, "select schule.mischkarten(1, 10, 8);")
        np = [x for x in mk if x.get('nachpruefung')]
        assert [x['rang'] for x in np] == [1, 2] and {x['einheit_id'] for x in np} == {10} and all(x['id'] not in (neue_a, 101, 102, 111, 108) for x in np), mk   # keine Fehler-Aufgabe, nicht die Neue
        assert any(x['id'] in (105, 107) for x in np), np   # A: Stufe 3 bevorzugt
        assert j(pg, "select to_jsonb(fehler_aufgaben) from schule.cockpit_besprechung_etappe where lernender_id = 1 and lernziel = 'A';") == [101, 102]
        assert mk[2].get('faellig') is True and not mk[2].get('nachpruefung'), mk   # danach die fälligen Wiederholungen
        assert text(pg, "select count(*) from schule.misch_ausgabe where lernender_id = 1 and eingeloest_am is null and verfallen_am is null and aufgabe_id in ("
                        + ', '.join(str(x['id']) for x in np) + ");") == '2'
        # Tagesbudget aus dem Ausgabe-Log (Gegenprüfung 1372): A und B haben heute je eine Karte -> heute keine weitere, auch nachdem die Karten verfallen sind
        assert text(pg, "select count(*) from schule.cockpit_np_ausgabe where lernender_id = 1 and tag = schule.heute_tag(1);") == '2'
        pg.sql("update schule.misch_ausgabe set verfallen_am = now() where lernender_id = 1 and eingeloest_am is null;")
        assert jsonb_len(j(pg, "select schule.cockpit_np_karten(1, 10);")) == 0, 'Log hält das Budget je Etappe über das Verfallen hinweg'
        assert jsonb_len(j(pg, "select schule.cockpit_np_karten(1, 11);")) == 0, '… und über einen Flugwechsel hinweg'
        # Ausgaben von gestern zählen heute nicht; Tageshöchstzahl 1: nur eine Nachprüfungskarte (die ältere Besprechung zuerst)
        pg.sql("update schule.cockpit_np_ausgabe set tag = tag - 1 where lernender_id = 1;")
        pg.sql("update schule.regel set wert = '1' where schluessel = 'cockpit_nachpruefung_je_lerntag';")
        assert jsonb_len(j(pg, "select schule.cockpit_np_karten(1, 10);")) == 1
        # veraltete offene Ausgabe (älter als 24 h) und Ausgabe aus einem anderen Flug blockieren nicht (Nachtrag 03.12.)
        pg.sql("update schule.misch_ausgabe set verfallen_am = null, ausgegeben_am = now() - interval '2 days' where lernender_id = 1 and eingeloest_am is null "
               "and id in (select max(id) from schule.misch_ausgabe where lernender_id = 1 group by aufgabe_id);")
        assert jsonb_len(j(pg, "select schule.cockpit_np_karten(1, 10);")) == 1, 'veraltete Ausgabe blockiert nicht'
        pg.sql("update schule.misch_ausgabe set ausgegeben_am = now(), einheit_id = 11 where lernender_id = 1 and eingeloest_am is null and verfallen_am is null;")
        assert jsonb_len(j(pg, "select schule.cockpit_np_karten(1, 10);")) == 1, 'Ausgabe eines anderen Flugs blockiert nicht'
        assert jsonb_len(j(pg, "select schule.cockpit_np_karten(1, 11);")) == 0, 'im selben Flug blockiert sie'
        pg.sql("update schule.misch_ausgabe set verfallen_am = now() where lernender_id = 1 and eingeloest_am is null and verfallen_am is null;")
        pg.sql("update schule.regel set wert = '3' where schluessel = 'cockpit_nachpruefung_je_lerntag';")
        fa.append('Offene Mischkarte blockiert nur, solange sie gültig ist (dieser Flug, jünger als 24 h)')
        fa.append('Nachprüfungskarten vor der fälligen Wiederholung (rang 1, 2), je Etappe eine, ohne Neue Aufgabe; Tageshöchstzahl mit offenen Ausgaben')

        # Antwort heute in A (Mischkarte, richtig): gezählt 1 -> Zustand nachpruefung; heute keine weitere Karte für A; Zurücknehmen geht nicht mehr
        np_a = next(x['id'] for x in np if text(pg, f"select variante_gruppe from schule.aufgabe where id = {x['id']};") == 'A')
        pg.sql(v(1, np_a, True, misch=True, anlauf=1))
        e = etappen(j(pg, "select schule.cockpit_lesen(1);"))
        assert e[(10, 'A')]['zustand'] == 'nachpruefung' and e[(10, 'A')]['verlauf']['nachpruefung']['gezaehlt'] == 1, e[(10, 'A')]
        assert all(x['lernziel'] != 'A' for x in j(pg, "select schule.cockpit_np_karten(1, 10);") for _ in [0] if 'lernziel' in x)
        assert not any(text(pg, f"select variante_gruppe from schule.aufgabe where id = {x['id']};") == 'A' for x in j(pg, "select schule.cockpit_np_karten(1, 10);"))
        api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'besprechung_id': bid, 'einheit_id': 10, 'lernziel': 'A', 'anfrage_id': 'seite-0007', 'zurueck': True},
            fehler='Nachprüfung läuft schon')
        # B: Zurücknehmen geht (keine Antwort seither, letzte Besprechung) -> Besprechung wieder offen; dann wieder besprochen
        r = api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'besprechung_id': bid, 'einheit_id': 10, 'lernziel': 'B', 'anfrage_id': 'seite-0008', 'zurueck': True})
        assert r['geaendert'] and j(pg, "select schule.cockpit_lesen(1);")['besprechung']['offen']['id'] == bid
        assert api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'besprechung_id': bid, 'einheit_id': 10, 'lernziel': 'B', 'anfrage_id': 'seite-0009'})['abgelegt']
        fa.append('Antwort zählt (nachpruefung 1/3), heute keine zweite Karte der Etappe; Zurücknehmen: nach Antwort abgewiesen, ohne Antwort erlaubt (wieder offen)')

        # Nachprüfung über Tage (A, Fehlerstufe 3): besprochen vor 5 Tagen; vor 4 Tagen falsch (andere Aufgabe), vor 3 Tagen falsch auf der Fehler-Aufgabe
        # (zählt nicht), heute richtig (Mischkarte) -> 1 falsch, 1 richtig: offen, bleibt unten (ein einzelner Fehler holt nicht nach oben)
        pg.sql("update schule.cockpit_besprechung_etappe set besprochen_am = now() - interval '5 days' where lernender_id = 1 and lernziel = 'A';")
        andere = [x for x in (104, 105, 106, 107) if x not in (neue_a, np_a)]   # andere Aufgaben der Etappe: nicht Fehler-Aufgabe, nicht Neue, nicht die schon gezählte
        pg.sql(v(1, andere[0], False, tage=4) + v(1, andere[1], True, tage=4, minuten=-5, anlauf=1)   # zweite am selben Lerntag zählt nicht
               + v(1, 102, False, tage=3)                                                              # Fehler-Aufgabe der Besprechung: zählt nicht
               + v(1, neue_a, True, tage=3, minuten=-5, anlauf=1))                                     # Neue Aufgabe: zählt nicht
        st = j(pg, "select np from schule.cockpit_besprochen_stand(1) where lernziel = 'A';")
        assert st['status'] == 'offen' and st['gezaehlt'] == 2 and st['falsch'] == 1 and st['richtig'] == 1 and not st['zu_wenige_aufgaben'], st
        e = etappen(j(pg, "select schule.cockpit_lesen(1);"))
        assert e[(10, 'A')]['zustand'] == 'nachpruefung' and e[(10, 'A')]['bereich'] == 'unten', e[(10, 'A')]
        # Stufe-1-Aufgabe (108) an einem anderen Tag richtig: zählt trotz Fehlerstufe 3 -> 1 falsch + 2 richtig = bestanden, verschwindet
        pg.sql(v(1, 108, True, tage=1, anlauf=1))
        st = j(pg, "select np from schule.cockpit_besprochen_stand(1) where lernziel = 'A';")
        assert st['status'] == 'bestanden' and st['gezaehlt'] == 3 and st['falsch'] == 1 and st['fehlerstufe'] == 3 and st['entschieden_am'], st
        assert 108 in {x['aufgabe_id'] for x in st['antworten']} and len({x['tag'] for x in st['antworten']}) == 3, st
        assert not {x['aufgabe_id'] for x in st['antworten']} & {101, 102, neue_a}, st
        assert (10, 'A') not in etappen(j(pg, "select schule.cockpit_lesen(1);"))
        fa.append('Nachprüfung: nur andere Aufgaben (nicht Fehler-Aufgaben, nicht die Neue), jede Stufe (Stufe 1 bei Fehlerstufe 3), je Lerntag eine; '
                  'einzelner Fehler -> bleibt unten; 1 falsch + 2 richtig -> bestanden, verschwindet')

        # B: 1. Anlauf falsch, 2. Anlauf richtig (selbst berichtigt) -> zählt falsch; ein Fehler: offen, unten; weiterer Übungsfehler am selben Tag: zählt nicht,
        # holt nicht nach oben; zweiter falscher an einem anderen Tag -> 2 falsch = nicht bestanden -> wieder da (oben), keine Nachprüfungskarte mehr
        pg.sql("update schule.cockpit_besprechung_etappe set besprochen_am = now() - interval '3 days' where lernender_id = 1 and lernziel = 'B';")
        pg.sql(v(1, 114, False, minuten=-1, anlauf=1))   # in Echtzeit (nach allen bisherigen Antworten): der Wertungstrigger lässt den 1. Anlauf offen
        pg.sql(v(1, 114, True, minuten=-2, anlauf=2))
        e = etappen(j(pg, "select schule.cockpit_lesen(1);"))
        assert e[(10, 'B')]['zustand'] == 'nachpruefung' and e[(10, 'B')]['bereich'] == 'unten' and e[(10, 'B')]['verlauf']['nachpruefung']['falsch'] == 1, e[(10, 'B')]
        pg.sql(v(1, 115, False, minuten=30))              # endgültiger Übungsfehler heute (selber Lerntag)
        e = etappen(j(pg, "select schule.cockpit_lesen(1);"))
        assert e[(10, 'B')]['zustand'] == 'nachpruefung' and e[(10, 'B')]['bereich'] == 'unten' and e[(10, 'B')]['falsch'] >= 1, e[(10, 'B')]
        assert any(text(pg, f"select variante_gruppe from schule.aufgabe where id = {x['id']};") == 'B' for x in j(pg, "select schule.cockpit_np_karten(1, 11);")) \
            or text(pg, "select schule.etappe_heute_beantwortet(1, 10, 'B');") == 't'
        pg.sql(v(1, 116, False, tage=2))   # andere Aufgabe (112 ist die Neue Aufgabe von B)
        st = j(pg, "select np from schule.cockpit_besprochen_stand(1) where lernziel = 'B';")
        assert st['status'] == 'nicht_bestanden' and st['falsch'] == 2 and st['gezaehlt'] == 2, st
        e = etappen(j(pg, "select schule.cockpit_lesen(1);"))
        assert e[(10, 'B')]['zustand'] == 'wieder_da' and e[(10, 'B')]['bereich'] == 'oben' and e[(10, 'B')]['verlauf']['besprochen_anzahl'] == 1, e[(10, 'B')]
        assert not any(text(pg, f"select variante_gruppe from schule.aufgabe where id = {x['id']};") == 'B' for x in j(pg, "select schule.cockpit_np_karten(1, 11);"))
        fa.append('B: einzelner Fehler (auch selbst berichtigt, auch weiterer Übungsfehler) -> bleibt unten; 2 falsch -> nicht bestanden, wieder da (oben), keine Karte mehr')

        # C: neue Besprechung, besprochen vor 8 Tagen (nach dem Fehler vor 9 Tagen), keine Antwort -> überfällig (bleibt offen, Karte kommt weiter)
        r = api(pg, 'schule_cockpit_besprechung_etappe', {'lernender_id': 1, 'einheit_id': 10, 'lernziel': 'C', 'anfrage_id': 'seite-0010'})
        assert r['besprechung_id'] != bid
        api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'besprechung_id': r['besprechung_id'], 'einheit_id': 10, 'lernziel': 'C', 'anfrage_id': 'seite-0011'})
        pg.sql("update schule.cockpit_besprechung_etappe set besprochen_am = now() - interval '8 days' where lernender_id = 1 and lernziel = 'C' and besprochen_am is not null;")
        pg.sql("update schule.regel set wert = '5' where schluessel = 'cockpit_nachpruefung_lerntage';")   # Frist 5 Lerntage, seither 8 -> überfällig
        e = etappen(j(pg, "select schule.cockpit_lesen(1);"))
        assert e[(10, 'C')]['zustand'] == 'nachpruefung_ueberfaellig' and e[(10, 'C')]['verlauf']['nachpruefung']['ueberfaellig'], e.get((10, 'C'))
        assert any(text(pg, f"select variante_gruppe from schule.aufgabe where id = {x['id']};") == 'C' for x in j(pg, "select schule.cockpit_np_karten(1, 10);"))
        # Zurücknehmen in einer älteren Besprechung: abgewiesen
        api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'besprechung_id': bid, 'einheit_id': 10, 'lernziel': 'B', 'anfrage_id': 'seite-0012', 'zurueck': True},
            fehler='nur in der zuletzt angelegten')
        fr = api(pg, 'schule_cockpit_besprechung_lesen', {'lernender_id': 1, 'besprechung_id': bid})
        assert fr['besprechung']['offen'] is False and len(fr['fruehere']) == 2, fr['fruehere']
        fa.append('überfällig: bleibt offen, Karte kommt weiter; Zurücknehmen nur in der letzten Besprechung; frühere Besprechung lesbar')

        # zu wenige andere Aufgaben (C: 5 richtige nötig, weniger andere Aufgaben da): bleibt offen, zu_wenige_aufgaben, nie stillschweigend bestanden
        pg.sql("update schule.regel set wert = '9' where schluessel = 'cockpit_nachpruefung_anzahl'; update schule.regel set wert = '5' where schluessel = 'cockpit_nachpruefung_richtig';")
        st = j(pg, "select np from schule.cockpit_besprochen_stand(1) where lernziel = 'C';")
        assert st['status'] == 'offen' and st['zu_wenige_aufgaben'] and st['aufgaben_verfuegbar'] < 5, st
        pg.sql("update schule.regel set wert = '3' where schluessel = 'cockpit_nachpruefung_anzahl'; update schule.regel set wert = '2' where schluessel = 'cockpit_nachpruefung_richtig';")
        assert not j(pg, "select np from schule.cockpit_besprochen_stand(1) where lernziel = 'C';")['zu_wenige_aufgaben']
        fa.append('zu wenige andere Aufgaben: Nachprüfung bleibt offen mit zu_wenige_aufgaben (vorsichtige Variante)')

        # nach bestandener Nachprüfung (A): ein späterer Fehler läuft über die normale Eingangsregel (nicht wieder_da, keine Nachprüfung)
        pg.sql(v(1, 106 if neue_a != 106 else 104, False))   # jetzt, nach der entscheidenden Antwort
        e = etappen(j(pg, "select schule.cockpit_lesen(1);"))
        assert (10, 'A') in e and e[(10, 'A')]['zustand'] not in ('wieder_da', 'nachpruefung', 'besprochen', 'nachpruefung_ueberfaellig') and e[(10, 'A')]['falsch'] == 1, e.get((10, 'A'))
        fa.append('nach bestanden: späterer Fehler -> normale Eingangsregel (%s)' % e[(10, 'A')]['zustand'])

        def negativ(vor, erwartet, was):
            out = pg.sql(f"do $n$ begin {vor} execute $p${einsp}$p$; raise exception 'NEGATIV DURCHGELAUFEN'; end $n$;", 'ERROR:')
            assert erwartet in fehlerzeile(out), (was, fehlerzeile(out)[:600])
            fa.append(f'Abbruch: {was}')
        negativ("create or replace function schule.mischkarten_waehlen(p_lernender bigint, p_einheit bigint, p_anzahl integer default 8) returns jsonb "
                "language sql volatile set search_path to '' as $f$ select '[]'::jsonb $f$;", 'mischkarten_waehlen hat nicht den geprüften Stand', 'mischkarten_waehlen anders')
        negativ("alter table schule.cockpit_anfrage rename column am to am_x;", 'anders gebaut', 'Tabelle anders')
        negativ("update schule.regel set wert = '0' where schluessel = 'cockpit_nachpruefung_anzahl';", 'ungültigen Wert', 'Regel ungültig')
    finally:
        pg.ende()
    return fa


def besprechen(pg, l, e, lz, nr):
    r = api(pg, 'schule_cockpit_besprechung_etappe', {'lernender_id': l, 'einheit_id': e, 'lernziel': lz, 'anfrage_id': f'g1372-{nr}-a'})
    api(pg, 'schule_cockpit_besprochen', {'lernender_id': l, 'besprechung_id': r['besprechung_id'], 'einheit_id': e, 'lernziel': lz, 'anfrage_id': f'g1372-{nr}-b'})
    return r['besprechung_id']


def np_stand(pg, lz, l=1):
    return j(pg, f"select np from schule.cockpit_besprochen_stand({l}) where lernziel = '{lz}';")


def sitzung(pg, sql):
    """zweite Sitzung im Hintergrund (eigene Verbindung, eigene Transaktion)"""
    import os
    import time
    f = Path(pg.dir) / 'zweite.sql'
    f.write_text(sql, encoding='utf-8')
    os.chmod(f, 0o644)
    pr = subprocess.Popen([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-f', str(f)],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    time.sleep(1.0)
    return pr


def teil3(einsp):
    """Gegenprüfung 1372: je Freigabehindernis ein Fall (scheitert mit dem Stand vor 1372), frischer Nachbau."""
    pg = T.PG(T.pg_bin())
    fa = []
    try:
        nachbau(pg)
        pg.paket(einsp)
        pg.sql("update schule.regel set wert = '0' where schluessel = 'fehlerkarten_an';")
        pg.sql(''.join(W6T.karte(1, e, lz, nicht_faellig=True, stufe=2) for e, lz in ((10, 'A'), (10, 'B'), (10, 'C'), (11, 'X'), (11, 'Y'))))
        # ---------- 1a: zwei offene Etappen, Tageslimit 1: nur die ausgewählte Nachprüfungs-Aufgabe ist gekennzeichnet ----------
        pg.sql(v(1, 111, False, tage=2))                                 # Fehler in B (endgültig)
        besprechen(pg, 1, 10, 'A', 1)
        besprechen(pg, 1, 10, 'B', 2)
        neue_a = j(pg, "select neue_aufgabe_id from schule.cockpit_besprechung_etappe where lernender_id = 1 and lernziel = 'A';")
        # vor dem Abruf liegt in A schon eine normale, offene Mischkarte (die Neue Aufgabe), B bekommt über die Fehler-Bordkarten die Fehler-Aufgabe angeboten
        pg.sql(f"insert into schule.misch_ausgabe (lernender_id, aufgabe_id, einheit_id, lernziel) values (1, {neue_a}, 10, 'A');")
        pg.sql("update schule.regel set wert = '1' where schluessel = 'fehlerkarten_an'; update schule.regel set wert = '1' where schluessel = 'cockpit_nachpruefung_je_lerntag';")
        mk = j(pg, "select schule.mischkarten(1, 10, 8);")
        npk = [x for x in mk if x.get('nachpruefung')]
        log = json.loads(text(pg, "select coalesce(jsonb_agg(aufgabe_id), '[]') from schule.cockpit_np_ausgabe where lernender_id = 1;"))
        assert len(npk) <= 1 and sorted(x['id'] for x in npk) == sorted(log) and not {x['id'] for x in npk} & {neue_a, 111}, (npk, log, mk)
        assert all(x['rang'] > len(npk) for x in mk if not x.get('nachpruefung')), mk
        mk2 = j(pg, "select schule.mischkarten(1, 10, 8);")                 # erneuter Abruf: dieselbe Kennzeichnung
        assert sorted(x['id'] for x in mk2 if x.get('nachpruefung')) == sorted(log), mk2
        fa.append('1372/1a: zwei offene Etappen, Limit 1 – gekennzeichnet nur die ausgewählte Nachprüfungs-Aufgabe (nicht die offene Neue Aufgabe, nicht die Fehler-Aufgabe)')
        pg.sql("update schule.regel set wert = '0' where schluessel = 'fehlerkarten_an'; update schule.regel set wert = '3' where schluessel = 'cockpit_nachpruefung_je_lerntag';"
               "update schule.misch_ausgabe set verfallen_am = now() where lernender_id = 1 and verfallen_am is null and eingeloest_am is null;")
        # ---------- 1b: Tageslimit 3, drei heute abgeschlossene Nachprüfungen -> keine vierte Karte ----------
        pg.sql("update schule.regel set wert = '1' where schluessel = 'cockpit_nachpruefung_anzahl'; update schule.regel set wert = '1' where schluessel = 'cockpit_nachpruefung_richtig';"
               "update schule.cockpit_np_ausgabe set tag = tag - 1 where lernender_id = 1;")
        besprechen(pg, 1, 10, 'C', 3)
        besprechen(pg, 1, 11, 'X', 4)
        for a in (104 if neue_a != 104 else 106, 114, 124):
            pg.sql(v(1, a, True, minuten=-2, anlauf=1))
        assert all(np_stand(pg, lz)['status'] == 'bestanden' for lz in ('A', 'B', 'C')), [np_stand(pg, lz) for lz in ('A', 'B', 'C')]
        assert np_stand(pg, 'X')['status'] == 'offen'
        assert jsonb_len(j(pg, "select schule.cockpit_np_karten(1, 11);")) == 0, 'drei heute abgeschlossene zählen auf das Tageslimit'
        assert jsonb_len(j(pg, "select schule.cockpit_np_karten(1, 10);")) == 0, '… auch aus einem anderen Flug'
        pg.sql("update schule.regel set wert = '4' where schluessel = 'cockpit_nachpruefung_je_lerntag';")
        assert jsonb_len(j(pg, "select schule.cockpit_np_karten(1, 11);")) == 1
        pg.sql("update schule.regel set wert = '3' where schluessel in ('cockpit_nachpruefung_anzahl', 'cockpit_nachpruefung_je_lerntag'); "
               "update schule.regel set wert = '2' where schluessel = 'cockpit_nachpruefung_richtig';")
        fa.append('1372/1b: Tageslimit 3, drei heute abgeschlossene Nachprüfungen – keine vierte Karte (auch in einem anderen Flug)')
        # ---------- 2: Erstwert, Test erst nach Abschluss, Tipp ausgelassen, nicht zählende Aufgabe ----------
        pg.sql("insert into schule.aufgabe (id, einheit_id, variante_gruppe, stufe, pool) values (215, 11, 'Y', 2, 'uebung'), (216, 11, 'Y', 2, 'uebung');")
        besprechen(pg, 1, 11, 'Y', 5)                                      # Y: 211 Übung (Neue Aufgabe), 213 Test, 214 Sicherung, 215/216 Übung
        assert j(pg, "select neue_aufgabe_id from schule.cockpit_besprechung_etappe where lernender_id = 1 and lernziel = 'Y';") == 211
        pg.sql(v(1, 215, True, minuten=-3, anlauf=1, hilfe=1))             # mit Tipp richtig: ausgelassen
        st = np_stand(pg, 'Y')
        assert st['gezaehlt'] == 0 and st['mit_tipp_ausgelassen'] == 1 and st['status'] == 'offen', st
        pg.sql("update schule.aufgabe set zaehlt = 'nein' where id = 216;")
        pg.sql(v(1, 216, False, tage=-1, anlauf=1))                        # nicht zählende Aufgabe (morgen): weder gezählt noch verfügbar
        st = np_stand(pg, 'Y')
        assert st['gezaehlt'] == 0 and st['aufgaben_verfuegbar'] == 3, st   # 213, 214, 215
        ts = text(pg, "insert into schule.testsitzung (lernender_id, einheit_id, art) values (1, 11, 'blocktest') returning id;").split('\n')[0]
        pg.sql(v(1, 213, True, tage=-2, anlauf=1, ts=ts))                  # Testantwort richtig, Test läuft
        assert np_stand(pg, 'Y')['gezaehlt'] == 0, 'laufender Test zählt nicht'
        pg.sql(f"update schule.versuch set richtig = false, am = now() + interval '3 days' where testsitzung_id = {ts};")   # Testfunktion überschreibt
        pg.sql(f"update schule.testsitzung set status = 'abgeschlossen', abgeschlossen_am = now() + interval '3 days' where id = {ts};")
        st = np_stand(pg, 'Y')
        assert st['gezaehlt'] == 1 and st['antworten'][0]['richtig'] is True and st['antworten'][0]['aufgabe_id'] == 213, st   # Erstwert
        tag0 = st['antworten'][0]['tag']
        pg.sql(f"update schule.versuch set richtig = true, am = now() - interval '1 day' where testsitzung_id = {ts};")
        assert np_stand(pg, 'Y')['antworten'][0]['tag'] == tag0, 'Lerntag bleibt (Abschluss der Sitzung)'
        fa.append('1372/2: Tipp ausgelassen, nicht zählende Aufgabe ausgeschlossen, laufender Test zählt nicht, Erstwert und Lerntag bleiben nach Überschreiben')
        # ---------- 3: Gleichzeitigkeit – Antwort in offener Transaktion, zweite Sitzung nimmt „Besprochen“ zurück ----------
        pg.sql("insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt) values (1, 12, 'P', true) on conflict do nothing;")
        bid = besprechen(pg, 1, 12, 'P', 6)
        pr = sitzung(pg, "begin;\n" + v(1, 302, True, minuten=-1, anlauf=1) + "\nselect pg_sleep(1.5);\ncommit;\n")
        api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'besprechung_id': bid, 'einheit_id': 12, 'lernziel': 'P', 'anfrage_id': 'g1372-6-z', 'zurueck': True},
            fehler='Nachprüfung läuft schon')
        pr.wait(30)
        assert pr.returncode == 0, pr.stderr
        assert text(pg, "select besprochen_am is not null and zurueck_am is null from schule.cockpit_besprechung_etappe where lernender_id = 1 and lernziel = 'P';") == 't'
        assert np_stand(pg, 'P')['gezaehlt'] == 1
        fa.append('1372/3: Antwort in offener Transaktion, gleichzeitiges Zurücknehmen wartet und wird abgewiesen – Ergebnis eindeutig')
        # ---------- 1374/1: leere Server-Zeilen unbeantworteter Testaufgaben werden ausgelassen ----------
        pg.sql("insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt) values (1, 12, 'R', true) on conflict do nothing;")
        pg.sql("insert into schule.aufgabe (id, einheit_id, variante_gruppe, stufe, pool) values (9315, 12, 'R', 2, 'uebung'), (9316, 12, 'R', 2, 'test');")
        besprechen(pg, 1, 12, 'R', 7)
        ts2 = text(pg, "insert into schule.testsitzung (lernender_id, einheit_id, art) values (1, 12, 'blocktest') returning id;").split('\n')[0]
        pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, testsitzung_id, client_id, antwort) "
               f"values (1, 9316, false, 0, 1, {ts2}, 'srv:leer:' || gen_random_uuid(), null);")
        pg.sql(f"update schule.testsitzung set status = 'abgeschlossen', abgeschlossen_am = now() where id = {ts2};")
        st = np_stand(pg, 'R')
        assert st['gezaehlt'] == 0 and st['falsch'] == 0 and st['heute'] == 0, st
        fa.append('1374/1: leere Server-Zeile (srv:leer, ohne antwort) einer unbeantworteten Testaufgabe zählt weder richtig noch falsch noch heute')
        # ---------- 1374/2: Antwort-Transaktion beginnt VOR „Besprochen“, die Antwort wird erst danach eingetragen -> zählt (Ereigniszeit) ----------
        pg.sql("insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt) values (1, 12, 'Q', true) on conflict do nothing;")
        pg.sql("insert into schule.aufgabe (id, einheit_id, variante_gruppe, stufe, pool) values (9321, 12, 'Q', 2, 'uebung'), (9322, 12, 'Q', 2, 'uebung'), "
               "(9323, 12, 'Q', 2, 'uebung');")
        pg.sql(f"update schule.einheit set inhalt = jsonb_set(inhalt, '{{etappen}}', inhalt->'etappen' || '[{{\"lernziel\": \"Q\", \"titel\": \"Q\"}}]'::jsonb) "
               f"where id = 12 and not inhalt->'etappen' @> '[{{\"lernziel\": \"Q\"}}]';")
        rq = api(pg, 'schule_cockpit_besprechung_etappe', {'lernender_id': 1, 'einheit_id': 12, 'lernziel': 'Q', 'anfrage_id': 'g1374-2-a'})
        neu_q = j(pg, "select neue_aufgabe_id from schule.cockpit_besprechung_etappe where lernender_id = 1 and lernziel = 'Q';")
        aq = 9322 if neu_q != 9322 else 9323
        pr = sitzung(pg, "begin;\nselect now();\nselect pg_sleep(2);\n"
                         f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, client_id) values (1, {aq}, true, 0, 1, gen_random_uuid()::text);\ncommit;\n")
        api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'besprechung_id': rq['besprechung_id'], 'einheit_id': 12, 'lernziel': 'Q', 'anfrage_id': 'g1374-2-b'})
        pr.wait(30)
        assert pr.returncode == 0, pr.stderr
        assert text(pg, f"select v.am < x.besprochen_am and e.am > x.besprochen_am from schule.versuch v join schule.cockpit_np_erstwert e on e.versuch_id = v.id, "
                        f"schule.cockpit_besprechung_etappe x where v.aufgabe_id = {aq} and x.lernziel = 'Q' and x.besprochen_am is not null;") == 't'
        assert np_stand(pg, 'Q')['gezaehlt'] == 1, np_stand(pg, 'Q')
        api(pg, 'schule_cockpit_besprochen', {'lernender_id': 1, 'besprechung_id': rq['besprechung_id'], 'einheit_id': 12, 'lernziel': 'Q', 'anfrage_id': 'g1374-2-z',
                                              'zurueck': True}, fehler='Nachprüfung läuft schon')
        fa.append('1374/2: Antwort-Transaktion vor „Besprochen“ begonnen, danach eingetragen – zählt (Ereigniszeit), Zurücknehmen abgewiesen')
        # ---------- 1374/3: Sperrfolge – Mischantwort sperrt Karte vor dem INSERT, gleichzeitig Testantwort (Trigger sperrt danach die Karte) ----------
        pr1 = sitzung(pg, "begin;\nselect 1 from schule.karte_stand where lernender_id = 1 and einheit_id = 10 and lernziel = 'A' for update;\nselect pg_sleep(1.5);\n"
                          "insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, client_id) values (1, 106, true, 0, 1, gen_random_uuid()::text);\ncommit;\n")
        ts3 = text(pg, "insert into schule.testsitzung (lernender_id, einheit_id, art) values (1, 10, 'blocktest') returning id;").split('\n')[0]
        pr2 = sitzung(pg, f"begin;\ninsert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, testsitzung_id, client_id, antwort) "
                          f"values (1, 103, true, 0, 1, {ts3}, gen_random_uuid()::text, '\"7\"');\nselect pg_sleep(0.5);\ncommit;\n")
        e1 = pr1.communicate(timeout=30)[1]
        e2 = pr2.communicate(timeout=30)[1]
        assert pr1.returncode == 0 and pr2.returncode == 0 and 'deadlock' not in e1 + e2, (e1, e2)
        fa.append('1374/3: Karte vor dem INSERT gesperrt (Mischantwort) und gleichzeitige Testantwort – keine Verklemmung')
        # ---------- 1374/4: UPSERT, der eine vorhandene Zeile ändert, legt keinen Erstwert ohne Versuch an ----------
        pg.sql("create unique index if not exists versuch_test_einmal on schule.versuch (testsitzung_id, aufgabe_id) where testsitzung_id is not null;")
        ts4 = text(pg, "insert into schule.testsitzung (lernender_id, einheit_id, art) values (1, 12, 'blocktest') returning id;").split('\n')[0]
        for ri in ('true', 'false'):
            pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, testsitzung_id, client_id, antwort) "
                   f"values (1, 9315, {ri}, 0, 1, {ts4}, gen_random_uuid()::text, '\"7\"') on conflict (testsitzung_id, aufgabe_id) where testsitzung_id is not null "
                   f"do update set richtig = excluded.richtig, antwort = excluded.antwort, am = clock_timestamp();")
        assert text(pg, "select count(*) from schule.cockpit_np_erstwert e where not exists (select 1 from schule.versuch v where v.id = e.versuch_id);") == '0'
        assert text(pg, f"select e.richtig from schule.cockpit_np_erstwert e join schule.versuch v on v.id = e.versuch_id where v.testsitzung_id = {ts4};") == 't'
        fa.append('1374/4: Test-UPSERT (vorhandene Zeile geändert) – kein Erstwert ohne Versuch, Erstwert bleibt der erste')
        # ---------- 1378/1: nach „Besprochen“ nur eine leere Server-Testzeile -> Zurücknehmen geht; eine echte Antwort mit Tipp sperrt es ----------
        pg.sql("insert into schule.lernender (id, ist_test, zeitzone, klasse) values (4, false, 'Europe/Berlin', 8), (5, false, 'Europe/Berlin', 8) on conflict do nothing;")
        pg.sql("insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt) values (4, 10, 'B', true) on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true;")
        b2 = besprechen(pg, 4, 10, 'B', 8)
        ts5 = text(pg, "insert into schule.testsitzung (lernender_id, einheit_id, art) values (4, 10, 'blocktest') returning id;").split('\n')[0]
        pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, testsitzung_id, client_id, antwort) "
               f"values (4, 113, false, 0, 1, {ts5}, 'srv:leer:' || gen_random_uuid(), null);")
        pg.sql(f"update schule.testsitzung set status = 'abgeschlossen', abgeschlossen_am = now() where id = {ts5};")
        st = np_stand(pg, 'B', 4)
        assert st['gezaehlt'] == 0 and st['falsch'] == 0 and st['heute'] == 0, st
        assert api(pg, 'schule_cockpit_besprochen', {'lernender_id': 4, 'besprechung_id': b2, 'einheit_id': 10, 'lernziel': 'B', 'anfrage_id': 'g1378-1-z',
                                                     'zurueck': True})['geaendert']
        api(pg, 'schule_cockpit_besprochen', {'lernender_id': 4, 'besprechung_id': b2, 'einheit_id': 10, 'lernziel': 'B', 'anfrage_id': 'g1378-1-b'})
        pg.sql(v(4, 112, True, minuten=-1, anlauf=1, hilfe=1))            # echte Antwort mit Tipp
        api(pg, 'schule_cockpit_besprochen', {'lernender_id': 4, 'besprechung_id': b2, 'einheit_id': 10, 'lernziel': 'B', 'anfrage_id': 'g1378-1-y',
                                              'zurueck': True}, fehler='Nachprüfung läuft schon')
        fa.append('1378/1: nur leere Server-Testzeile seit „Besprochen“ – Zurücknehmen geht; echte Antwort mit Tipp sperrt es weiter')
        # ---------- 1378/2: Testantwort VOR der ersten Cockpit-Etappe (mit/ohne Erstwert), nach „Besprochen“ per UPSERT korrigiert -> zählt nicht ----------
        pg.sql("create unique index if not exists versuch_test_einmal on schule.versuch (testsitzung_id, aufgabe_id) where testsitzung_id is not null;")
        pg.sql(W6T.karte(5, 10, 'C', nicht_faellig=True, stufe=2))
        ts6 = text(pg, "insert into schule.testsitzung (lernender_id, einheit_id, art) values (5, 10, 'blocktest') returning id;").split('\n')[0]
        ein = lambda a, ri: (f"insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, testsitzung_id, client_id, antwort) "  # noqa: E731
                             f"values (5, {a}, {ri}, 0, 1, {ts6}, gen_random_uuid()::text, '\"7\"') on conflict (testsitzung_id, aufgabe_id) where testsitzung_id is not null "
                             f"do update set richtig = excluded.richtig, antwort = excluded.antwort, am = now();")
        pg.sql(ein(123, 'true'))                                           # Kind ohne Cockpit-Etappe: Erstwert (seit 1378 für jede Antwort)
        pg.sql("alter table schule.versuch disable trigger cockpit_versuch_erstwert;\n" + ein(124, 'true')
               + "\nalter table schule.versuch enable trigger cockpit_versuch_erstwert;")   # wie eine Zeile von vor dem Einspielen: ohne Erstwert
        b5 = besprechen(pg, 5, 10, 'C', 9)
        pg.sql(ein(123, 'false') + ein(124, 'false'))                      # Korrektur nach „Besprochen“ (Konfliktzweig, am = now())
        pg.sql(f"update schule.testsitzung set status = 'abgeschlossen', abgeschlossen_am = now() where id = {ts6};")
        st = np_stand(pg, 'C', 5)
        assert st['gezaehlt'] == 0 and st['falsch'] == 0 and st['heute'] == 0, st
        assert api(pg, 'schule_cockpit_besprochen', {'lernender_id': 5, 'besprechung_id': b5, 'einheit_id': 10, 'lernziel': 'C', 'anfrage_id': 'g1378-2-z',
                                                     'zurueck': True})['geaendert']
        fa.append('1378/2: alte Testantwort (vor der ersten Etappe, mit und ohne Erstwert) nach „Besprochen“ korrigiert – zählt nicht, Zurücknehmen geht')
        # ---------- 1374/5: md5-Abfrage läuft ----------
        out = pg.sql((AUS / 'cockpit_s2_md5_lesen.sql').read_text(encoding='utf-8'))
        assert 'cockpit_versuch_erstwert' in out and 'typ 5 O' in out, out[-600:]
        fa.append('1374/5: md5-Abfrage läuft (Trigger cockpit_versuch_erstwert, typ 5)')
        # Laufzeit: mit erzwungenem JIT (jede Abfrage kompiliert) und ohne – die Cockpit-Funktionen schalten JIT für sich ab (Gegenprüfung 1372)
        z = {}
        for name, setz in (('jit_erzwungen', "set jit = on; set jit_above_cost = 0; set jit_inline_above_cost = 0; set jit_optimize_above_cost = 0;"), ('ohne_jit', "set jit = off;")):
            out = pg.sql(setz + """
do $m$ declare t0 timestamptz; a numeric; b numeric; c numeric; begin
  t0 := clock_timestamp(); perform schule.cockpit_lesen(1); a := extract(epoch from clock_timestamp() - t0) * 1000;
  t0 := clock_timestamp(); perform schule.cockpit_np_karten(1, 10); b := extract(epoch from clock_timestamp() - t0) * 1000;
  t0 := clock_timestamp(); perform schule.mischkarten(1, 10, 8); c := extract(epoch from clock_timestamp() - t0) * 1000;
  raise notice 'ZEIT % % %', round(a), round(b), round(c);
end $m$;""")
            z[name] = re.search(r'ZEIT (\d+) (\d+) (\d+)', out).groups()
        print('  Laufzeit ms (cockpit_lesen, np_karten, mischkarten):', z)
        assert all(int(x) < 3000 for x in z['jit_erzwungen']), z
        fa.append(f'Laufzeit auch mit erzwungenem JIT unter 3 s: {z}')
        out = pg.sql((AUS / 'cockpit_s2_messung_lesen.sql').read_text(encoding='utf-8'))
        assert out.count('Execution Time') == 6, out[-800:]
        fa.append('Lese-Messdatei läuft (READ ONLY, 6 Messungen mit Ausführungszeit)')
    finally:
        pg.ende()
    return fa


def jsonb_len(x):
    return len(x)


def main():
    probe, einsp = teil1()
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    import os
    for z in ([] if os.environ.get('CK2_NUR3') else teil2(probe, einsp)):   # CK2_NUR3=1: nur die Fälle der Gegenprüfung 1372
        print('  ok –', z)
    for z in teil3(einsp):
        print('  ok –', z)
    print('OK')


if __name__ == '__main__':
    main()
