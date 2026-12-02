"""Test für FT-A „Flugtest erst, wenn alle Etappen geschafft sind“: tools/tests/fta_einspielen.py, Migration 20261218_fta_flugtest_alle_etappen.sql, Pakete aus/fta_*.sql.

Teil 1: Pakete auf dem Stand, Migration = Einspiel-Datei, eine do-Anweisung, kein DROP/DELETE, alte md5 = VTEST-S neu (live), Probe-Meldung kurz.
Teil 2 (lokales PostgreSQL, NACHBAU tools/tests/vtest_s_nachbau.py + VTEST-S-Paket, erfundene Daten – NICHT die echte Datenbank):
  Probelauf (direkt und in einer umschließenden Untertransaktion: gleiche Meldung, alles zurückgerollt); Einspielen; Zweitlauf ändert nichts;
  Fälle: alle sitzen -> Start; Kür offen / Pflicht offen / wieder geöffnet -> etappen_offen ohne Sitzung; Etappe ohne Übungsaufgabe sperrt nicht;
  Nachtragstest nur nach Landung der neuen Pflicht-Etappe; laufende Sitzung unberührt; kann er – wiederholen; Korrektur und Nachtest unverändert; art 'bereit'
  schreibt nichts; Bericht „heute möglich, nach FT-A gesperrt“; Abbruchfälle.
Aufruf: python3 -I tools/tests/fta_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import fta_einspielen as E  # noqa: E402
import vtest_s_nachbau as VN  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'


def text(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def j(pg, sql):
    return json.loads(text(pg, sql).split('\n')[-1])


def fehlerzeile(out):
    z = [x for x in out.split('\n') if 'ERROR:' in x]
    return z[0] if z else ''


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/fta_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'fta_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'fta_einspielen.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'FT-A PROBELAUF %s' in probe and "'NICHT vollständig" in probe and 'PROBELAUF' not in einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b', code)
        assert not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', code)
        assert code.strip().startswith('do $fta$') and code.strip().endswith('end $fta$;')
        assert "perform set_config('lock_timeout', '3s', true)" in code
    st = E.stand()
    assert st[E.TS][0] == E.ALT_LIVE[E.TS] and st[E.TS][0] in einsp and st[E.TS][1] in einsp
    assert 'left(format(' in probe and ', 590)' in probe          # Abschlussmeldung unter 600 Zeichen
    print('Teil 1 bestanden: Pakete auf dem Stand, alt = VTEST-S neu (live), eine do-Anweisung, kein DROP/DELETE')
    return probe, einsp


# Einheit 10: Etappen A, B (Pflicht), K (Kür), N (ohne Übungsaufgabe); Einheit 20 (Thema 2 = Teil 2 eines geteilten Flugs): Etappen P, Q.
# Kind 1 (Klasse 7), Testkind 3. Thema 3 / Einheit 30: „kann er – wiederholen“ für Kind 1.
def _tls():
    t = (WURZEL / 'supabase/migrations/20261123_tl_s_teilung.sql').read_text(encoding='utf-8')
    aus = []
    for anf in ('create or replace function schule.pflicht_schluessel(', 'create or replace function schule.pflicht_lernziele(',
                'create or replace function schule.lernziele_anlegen('):
        i = t.index(anf)
        aus.append(t[i:t.index('$function$;', t.index('as $function$', i)) + len('$function$;')])
    return '\n'.join(aus)


TLS = _tls()
DATEN = """
alter table schule.thema add column teil_nr int, add column teil_von int, add column teil_stamm bigint;
alter table schule.testsitzung add column punkte int;
-- Regeln an schule.einheit wie live (Gegenprüfung 1351)
alter table schule.einheit add constraint einheit_thema_id_version_key unique (thema_id, version),
  add constraint einheit_status_check check (status in ('entwurf', 'geprueft', 'freigegeben', 'ersetzt'));
create unique index einheit_eine_freigegebene on schule.einheit (thema_id) where status = 'freigegeben';
-- Pflicht/Kür wie live: pflicht_schluessel, pflicht_lernziele, lernziele_anlegen aus TL-S (Repo-Texte); Status-Default 'offen'
drop function if exists schule.lernziele_anlegen(bigint, bigint);   -- nur Nachbau: Stummel aus vtest_s_nachbau ersetzen
alter table schule.lernender add column if not exists schulart text;
alter table schule.lernziel_stand alter column status set default 'offen';
""" + TLS + """
insert into schule.lernender (id, ist_test, zeitzone) values (1, false, 'Europe/Berlin'), (3, true, 'Europe/Berlin');
insert into schule.thema (id, teil_nr, teil_von, teil_stamm) values (1, null, null, null), (2, 2, 2, 1), (3, null, null, null), (4, null, null, null);
insert into schule.block_thema values (1, 1), (1, 2), (2, 3);
insert into schule.route (lernender_id, block_id, kann_wdh_themen) values (1, 2, '{3}');
insert into schule.einheit (id, thema_id, block_id, status, inhalt) values
  (10, 1, 1, 'freigegeben', '{"etappen": [{"lernziel": "A", "titel": "Etappe A"}, {"lernziel": "B", "titel": "Etappe B"}, {"lernziel": "K", "titel": "Kür K"},
                                          {"lernziel": "N", "titel": "ohne Übung"}], "bewertung": {"lernziele_pflicht": ["A", "B", "N"]}}'),
  (20, 2, 1, 'freigegeben', '{"etappen": [{"lernziel": "P", "titel": "p"}, {"lernziel": "Q", "titel": "q"}], "bewertung": {"lernziele_pflicht": ["P", "Q"]}}'),
  (30, 3, 2, 'freigegeben', '{"etappen": [{"lernziel": "W", "titel": "w"}], "bewertung": {"lernziele_pflicht": ["W"]}}'),
  (40, 4, 3, 'freigegeben', '{"etappen": [{"lernziel": "R", "titel": "r"}, {"lernziel": "S", "titel": "s"}, {"lernziel": "T", "titel": "t"}], "bewertung": {"lernziele_pflicht": ["R", "S", "T"]}}');
insert into schule.aufgabe (id, einheit_id, pool, variante_gruppe, stufe, reihenfolge) values
  (101, 10, 'uebung', 'A', 2, 1), (102, 10, 'test', 'A', 2, 2), (103, 10, 'korrektur', 'A', 2, 3),
  (111, 10, 'uebung', 'B', 2, 1), (112, 10, 'test', 'B', 2, 2), (113, 10, 'korrektur', 'B', 2, 3),
  (121, 10, 'uebung', 'K', 2, 1), (122, 10, 'test', 'K', 2, 2), (132, 10, 'test', 'N', 2, 2), (133, 10, 'korrektur', 'N', 2, 3),
  (201, 20, 'uebung', 'P', 2, 1), (202, 20, 'test', 'P', 2, 2), (211, 20, 'uebung', 'Q', 2, 1), (212, 20, 'test', 'Q', 2, 2),
  (301, 30, 'uebung', 'W', 2, 1), (302, 30, 'test', 'W', 2, 2),
  (401, 40, 'uebung', 'R', 2, 1), (402, 40, 'test', 'R', 2, 2), (403, 40, 'korrektur', 'R', 2, 3), (411, 40, 'uebung', 'S', 2, 1), (412, 40, 'test', 'S', 2, 2),
  (413, 40, 'korrektur', 'S', 2, 3), (421, 40, 'uebung', 'T', 2, 1), (422, 40, 'test', 'T', 2, 2), (423, 40, 'korrektur', 'T', 2, 3);
"""


def lande(pg, l, e, lz, sitzt=True, wieder=False):
    pg.sql(f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, geoeffnet_am) values ({l}, {e}, '{lz}', {str(sitzt and not wieder).lower()}, "
           f"{'now()' if sitzt or wieder else 'null'}, {'now()' if wieder else 'null'}) on conflict (lernender_id, einheit_id, lernziel) do update set "
           f"sitzt = excluded.sitzt, sitzt_am = excluded.sitzt_am, geoeffnet_am = excluded.geoeffnet_am;")


def start(pg, l, e, art='blocktest'):
    return j(pg, f"select schule.test_starten_intern({l}, '{{\"einheit_id\": {e}, \"art\": \"{art}\"}}');")


def sitzungen(pg):
    return int(text(pg, 'select count(*) from schule.testsitzung;'))


def zustand(pg):
    return text(pg, "select md5(coalesce((select string_agg(k::text, '|' order by k::text) from schule.karte_stand k), '') "
                    "|| coalesce((select string_agg(s::text, '|' order by s::text) from schule.lernziel_stand s), '') "
                    "|| coalesce((select string_agg(t::text, '|' order by t.id) from schule.testsitzung t), '') "
                    "|| coalesce((select string_agg(p.oid::regprocedure::text || md5(p.prosrc), '|' order by 1) from pg_proc p where p.pronamespace = 'schule'::regnamespace), ''));")


def teil2(probe, einsp):
    pg = T.PG(T.pg_bin())
    fa = []
    try:
        pg.sql(VN.sql())
        pg.paket((AUS / 'vtest_s_einspielen.sql').read_text(encoding='utf-8'))
        pg.sql(DATEN)
        st = E.stand()
        assert text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{E.TS}');") == st[E.TS][0], 'Nachbau nicht auf dem Live-Stand'
        # Lage vor dem Einspielen: Kind 1 hat in Einheit 10 alle Pflicht-Etappen außer N (ohne Übung) gelandet, Kür K offen -> heute „Test möglich“ für A, B
        pg.sql("select schule.lernziele_anlegen(1, 10); select schule.lernziele_anlegen(1, 30);")
        lande(pg, 1, 10, 'A'); lande(pg, 1, 10, 'B')
        pg.sql("update schule.lernziel_stand set status = 'nachgewiesen' where lernender_id = 1 and einheit_id = 10 and lernziel = 'N';")   # N: nur im Test (nie gelandet)
        # Weg (b) der Probe: keine live vorhandene Etappe ohne Übung -> Kopie der Einheit als Entwurf (N bekommt hier kurz eine Übung)
        pg.sql("insert into schule.aufgabe (id, einheit_id, pool, variante_gruppe, stufe, reihenfolge) values (131, 10, 'uebung', 'N', 2, 1);")
        out = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'FT-A PROBELAUF bestanden – 12 Fälle ok (Etappe ohne Übung: Kopie);' in out, out
        pg.sql("update schule.aufgabe set freigegeben = false where id = 131;")
        # kein Testkind: Kernfälle ungeprüft -> NICHT vollständig
        pg.sql("update schule.lernender set ist_test = false where id = 3;")
        out = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'FT-A PROBELAUF NICHT vollständig (Kernfälle ungeprüft: alle Testkind-Fälle)' in out, out
        pg.sql("update schule.lernender set ist_test = true where id = 3;")
        z0 = zustand(pg)
        out = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'FT-A PROBELAUF bestanden – 12 Fälle ok (Etappe ohne Übung: live);' in out and 'Test möglich, nach FT-A gesperrt' in out and '"1": [{"e": 10, "offen": ["K"]}]' in out, out
        meldung = out[out.index('FT-A PROBELAUF'):]
        assert len(meldung) <= 600, len(meldung)
        assert zustand(pg) == z0
        # in einer umschließenden Untertransaktion: gleiche Meldung
        out2 = fehlerzeile(pg.sql(f"do $u$ begin begin execute $p${probe}$p$; exception when others then raise exception '%', sqlerrm; end; end $u$;", 'ERROR:'))
        assert out2[out2.index('FT-A PROBELAUF'):] == meldung, (out2, meldung)
        assert zustand(pg) == z0
        fa.append('Probelauf: 12 Fälle am Testkind ok, Meldung ≤ 600 Zeichen, gleich in einer Untertransaktion, alles zurückgerollt')

        out = pg.paket(einsp)
        assert 'FT-A eingespielt' in out and '"1": [{"e": 10, "offen": ["K"]}]' in out, out[-800:]
        assert text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{E.TS}');") == st[E.TS][1]
        z1 = zustand(pg)
        assert 'schon eingespielt, nichts geändert' in pg.paket(einsp) and zustand(pg) == z1
        assert 'FT-A PROBELAUF bestanden' in fehlerzeile(pg.paket(probe, 'ERROR:')) and zustand(pg) == z1
        fa.append('Einspielen; Zweitlauf und Probe danach ändern nichts')

        # --- Fälle (Kind 1, Einheit 10)
        n0 = sitzungen(pg)
        b = start(pg, 1, 10, 'bereit')
        assert b['ok'] and not b['test_bereit'] and b['test_art'] == 'blocktest' and [x['lernziel'] for x in b['offene_etappen']] == ['K'] and b['ohne_uebung'] == ['N'], b
        assert not b['offene_etappen'][0]['pflicht'] and sitzungen(pg) == n0
        r = start(pg, 1, 10)
        assert r['ok'] is False and r['grund'] == 'etappen_offen' and [x['lernziel'] for x in r['offene_etappen']] == ['K'] and r['offene_etappen'][0]['titel'] == 'Kür K', r
        assert sitzungen(pg) == n0
        lande(pg, 1, 10, 'B', sitzt=False)
        r = start(pg, 1, 10)
        assert [x['lernziel'] for x in r['offene_etappen']] == ['B', 'K'] and r['offene_etappen'][0]['pflicht'], r
        lande(pg, 1, 10, 'B', wieder=True)
        r = start(pg, 1, 10)
        assert r['offene_etappen'][0] == {'lernziel': 'B', 'titel': 'Etappe B', 'pflicht': True, 'wieder_offen': True}, r
        lande(pg, 1, 10, 'B'); lande(pg, 1, 10, 'K')
        assert start(pg, 1, 10, 'bereit')['test_bereit'] and sitzungen(pg) == n0
        r = start(pg, 1, 10)
        assert r['ok'] and len(r['aufgaben']) == 4 and sitzungen(pg) == n0 + 1, r        # N ohne Übung sperrt nicht, ist aber im Test
        fa.append('Kür offen / Pflicht offen / wieder geöffnet -> etappen_offen (Titel, pflicht, wieder_offen), keine Sitzung; Etappe ohne Übung sperrt nicht; alle sitzen -> Start')
        # laufende Sitzung: Etappe wieder offen -> trotzdem dieselbe Sitzung weiter
        lande(pg, 1, 10, 'A', wieder=True)
        b = start(pg, 1, 10, 'bereit')
        assert b['laeuft'] and not b['test_bereit']
        r2 = start(pg, 1, 10)
        assert r2['ok'] and r2['sitzung_id'] == r['sitzung_id'] and sitzungen(pg) == n0 + 1
        fa.append('laufende Sitzung bleibt unberührt (auch mit offener Etappe)')
        # Flugtest abgeschlossen, neue Pflicht-Etappe ungeübt -> kein Nachtragstest; nach Landung -> Nachtragstest mit einer Bordkarte
        pg.sql(f"update schule.testsitzung set status = 'abgeschlossen', abgeschlossen_am = now() where id = {r['sitzung_id']};"
               "update schule.lernziel_stand set status = 'nachgewiesen' where lernender_id = 1 and einheit_id = 10;"
               "update schule.lernziel_stand set status = 'offen' where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';"   # A gilt als neu (W177)
               "update schule.aufgabe set id = id where false;")
        r = start(pg, 1, 10)
        assert r['grund'] == 'etappen_offen' and r['test_art'] == 'nachtrag' and [x['lernziel'] for x in r['offene_etappen']] == ['A'], r
        lande(pg, 1, 10, 'A')
        b = start(pg, 1, 10, 'bereit')
        assert b['test_bereit'] and b['test_art'] == 'nachtrag' and b['offene_etappen'] == []
        r = start(pg, 1, 10)
        assert r['ok'] and [a['id'] for a in r['aufgaben']] == [103], r      # Test-Aufgabe 102 schon in der Flugtest-Sitzung -> Korrektur-Vorrat
        fa.append('Nachtragstest erst nach Landung der neuen Pflicht-Etappe (vorher etappen_offen mit test_art nachtrag)')
        pg.sql(f"update schule.testsitzung set status = 'abgeschlossen', abgeschlossen_am = now() where id = {r['sitzung_id']};"
               "update schule.lernziel_stand set status = 'nachgewiesen' where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';")
        lande(pg, 1, 10, 'K', sitzt=False)       # Kür offen nach bestandenem Flug: kein Nachtragstest (wie bisher)
        assert start(pg, 1, 10, 'bereit')['test_art'] is None
        r = pg.sql(f"select schule.test_starten_intern(1, '{{\"einheit_id\": 10, \"art\": \"blocktest\"}}');", 'Der Blocktest ist schon abgeschlossen')
        fa.append('bestandener Flug: offene Kür-Etappe löst keinen Nachtragstest aus (wie bisher)')
        # Gegenprüfung 1351: nur noch die neue Pflicht-Etappe N offen, N ohne zählende Übung, aber mit verfügbarer Korrekturkarte -> Auskunft und Start gleich
        lande(pg, 1, 10, 'K')
        pg.sql("update schule.lernziel_stand set status = 'offen' where lernender_id = 1 and einheit_id = 10 and lernziel = 'N';")
        b = start(pg, 1, 10, 'bereit')
        assert b['test_bereit'] and b['test_art'] == 'nachtrag' and b['offene_etappen'] == [] and b['ohne_uebung'] == ['N'], b
        n1 = sitzungen(pg)
        r = start(pg, 1, 10)
        assert r['ok'] and [a['id'] for a in r['aufgaben']] == [133] and sitzungen(pg) == n1 + 1, r
        pg.sql(f"update schule.testsitzung set status = 'abgeschlossen', abgeschlossen_am = now() where id = {r['sitzung_id']};"
               "update schule.lernziel_stand set status = 'nachgewiesen' where lernender_id = 1 and einheit_id = 10 and lernziel = 'N';")
        b = start(pg, 1, 10, 'bereit')
        assert not b['test_bereit'] and b['test_art'] is None
        pg.sql("select schule.test_starten_intern(1, '{\"einheit_id\": 10, \"art\": \"blocktest\"}');", 'Der Blocktest ist schon abgeschlossen')
        fa.append('Nachtrag mit neuer Pflicht-Etappe ohne Übung: Auskunft bereit/nachtrag, Start eröffnet die Sitzung; danach beide „kein Test“')
        # Korrektur und Nachtest: unverändert (kein FT-A-Grund)
        pg.sql("update schule.lernziel_stand set status = 'fehler' where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';")
        r = start(pg, 1, 10, 'korrektur')
        assert r.get('grund') != 'etappen_offen', r
        r = start(pg, 1, 10, 'nachtest')
        assert r.get('grund') != 'etappen_offen', r
        fa.append('Korrektur und Nachtest ohne FT-A-Sperre')
        # Gegenprüfung 1353: Pflicht laut aktueller Gruppenliste, gespeicherte Zeile noch Kür -> Auskunft rechnet den Abgleich vorweg (ohne zu schreiben)
        pg.sql("""update schule.einheit set inhalt = jsonb_set(inhalt, '{bewertung,pflicht_je_schulart}', '{"gym_by": ["R", "S", "T"]}') where id = 40;
                  insert into schule.lernziel_stand (lernender_id, einheit_id, lernziel, status, pflicht) values
                    (1, 40, 'R', 'nachgewiesen', true), (1, 40, 'S', 'nachgewiesen', true), (1, 40, 'T', 'offen', false);
                  insert into schule.testsitzung (lernender_id, einheit_id, art, status, abgeschlossen_am) values (1, 40, 'blocktest', 'abgeschlossen', now());""")
        lande(pg, 1, 40, 'R'); lande(pg, 1, 40, 'S'); lande(pg, 1, 40, 'T', sitzt=False)
        st0 = text(pg, "select string_agg(lernziel || pflicht::text, ',' order by lernziel) from schule.lernziel_stand where lernender_id = 1 and einheit_id = 40;")
        b = start(pg, 1, 40, 'bereit')
        assert not b['test_bereit'] and b['test_art'] == 'nachtrag' and b['offene_etappen'][0]['lernziel'] == 'T' and b['offene_etappen'][0]['pflicht'], b
        assert text(pg, "select string_agg(lernziel || pflicht::text, ',' order by lernziel) from schule.lernziel_stand where lernender_id = 1 and einheit_id = 40;") == st0 == 'Rtrue,Strue,Tfalse'
        r = start(pg, 1, 40)                                                   # (b) nicht gelandet: beide etappen_offen für T
        assert r['grund'] == 'etappen_offen' and r['test_art'] == 'nachtrag' and r['offene_etappen'][0]['lernziel'] == 'T', r
        pg.sql("update schule.lernziel_stand set pflicht = false where lernender_id = 1 and einheit_id = 40 and lernziel = 'T';")   # wieder veraltet
        lande(pg, 1, 40, 'T')                                                  # (a) gelandet: beide Nachtrag
        b = start(pg, 1, 40, 'bereit')
        assert b['test_bereit'] and b['test_art'] == 'nachtrag', b
        r = start(pg, 1, 40)
        assert r['ok'] and [a['id'] for a in r['aufgaben']] == [422], r       # ungesehene Testkarte der Etappe T
        fa.append('veraltete Kür-Zeile, Gruppenliste Pflicht: Auskunft rechnet den Abgleich vorweg (schreibt nichts); nicht gelandet beide etappen_offen, gelandet beide Nachtrag')
        # geteilter Flug (Teil 2 = eigene Einheit 20): nur dessen Etappen zählen
        pg.sql("select schule.lernziele_anlegen(1, 20);")
        lande(pg, 1, 20, 'P')
        assert [x['lernziel'] for x in start(pg, 1, 20)['offene_etappen']] == ['Q']
        lande(pg, 1, 20, 'Q')
        assert start(pg, 1, 20)['ok']
        fa.append('geteilter Flug: die Etappen des eigenen Teils zählen')
        # kann er – wiederholen
        b = start(pg, 1, 30, 'bereit')
        assert b['ohne_test'] and not b['test_bereit']
        assert start(pg, 1, 30)['grund'] == 'nichts_zu_testen'
        fa.append('kann er – wiederholen: kein Test (wie bisher), test_bereit false')
        pg.sql("select schule.test_starten_intern(1, '{\"einheit_id\": 999, \"art\": \"bereit\"}');", 'Einheit nicht gefunden')

        # --- Abbruchfälle
        def negativ(vor, erwartet, was):
            out = pg.sql(f"do $n$ begin {vor} execute $p${einsp}$p$; raise exception 'NEGATIV DURCHGELAUFEN'; end $n$;", 'ERROR:')
            assert erwartet in fehlerzeile(out), (was, fehlerzeile(out)[:1500])
            fa.append(f'Abbruch: {was}')
        negativ("execute $x$create or replace function schule.test_bereit(p_l bigint, p_e bigint) returns jsonb language sql stable set search_path to '' as $f$ select '{}'::jsonb $f$$x$;",
                'nicht im neuen Stand', 'test_bereit fremd')
        negativ(f"execute $x${E.TS_KOPF}as $f${E.ts_alt()}$f$$x$;", 'Zwischenzustand', 'Mischstand (test_starten_intern alt, test_bereit neu)')
        negativ(f"execute $x${E.TS_KOPF}as $f${E.ts_alt()} $f$$x$;", 'nicht den geprüften Stand', 'test_starten_intern fremd')
    finally:
        pg.ende()
    return fa


def main():
    probe, einsp = teil1()
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    for z in teil2(probe, einsp):
        print('  ok –', z)
    print('OK')


if __name__ == '__main__':
    main()
