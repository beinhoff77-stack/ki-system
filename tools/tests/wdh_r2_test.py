"""Test für WDH-R2 (Entwurf): tools/tests/wdh_r2_einspielen.py, Migration 20261229_wdh_r2.sql, Paket/Probe/Rücknahme unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; eine do-Anweisung ohne DROP/DELETE; nur karte_buchen wird ersetzt.
Teil 2 (lokales PostgreSQL, NACHBAU – NICHT die echte Datenbank): WD-6-Nachbau (wd6_test) mit echtem karte_buchen (NB-S2-Stand, md5 28265ece…), echtem Trigger
  karte_wdh_ereignis, echten Wegen versuch -> karte_buchen / misch_buchen / versuch_test_wdh. Fälle: Probe rollt zurück; Einspielen; Zweitlauf; übrige Funktionen gleich;
  kein Rückfall (Stufe bleibt, dieselbe Wiederholung am nächsten Lerntag, dann Stufe + 1); zweiter Fehler öffnet; Schalter alt/neu; Rücknahme ohne Funktionswechsel;
  Zähler A–E (Runde, Mischkarte, Flugtest-Weg; richtig/falsch/Tipp; nicht fällig nicht; Wiederaufgehen summiert weiter); Zähler an/aus ändert nichts anderes;
  keine Funktion außer dem Zähler liest wdh_fragen; Weiche bei fremdem Stand -> Abbruch; Stand NB-S2 + STUFE3-REGEL.
Aufruf: python3 -I tools/tests/wdh_r2_test.py   (endet mit OK)
"""
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import wdh_r2_einspielen as E  # noqa: E402
import wd6_test as W6T  # noqa: E402
import cockpit_s1_test as C1T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import stufe3_regel_einspielen as S3  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j, fehlerzeile = C1T.text, C1T.j, C1T.fehlerzeile


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/wdh_r2_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    for name in ('wdh_r2_einspielen.sql', 'wdh_r2_probe.sql', 'wdh_r2_ruecknahme.sql'):
        code = ohne_kommentar((AUS / name).read_text(encoding='utf-8'))
        assert code.strip().startswith('do $wr2') and code.strip().endswith(';'), name
        assert not re.search(r'(?i)\bdrop\s+\w+|\bdelete\s+from\b|\btruncate\s', code), name
    code = ohne_kommentar((AUS / 'wdh_r2_einspielen.sql').read_text(encoding='utf-8'))
    assert E.MIGRATION.read_text(encoding='utf-8') == (AUS / 'wdh_r2_einspielen.sql').read_text(encoding='utf-8')
    assert len(re.findall(r'create or replace function', code)) == 1 and 'karte_wdh_ereignis()' in code and code.count('execute replace(v_def') == 1
    print('Teil 1 bestanden: Dateien auf dem Stand, eine do-Anweisung, kein DROP/DELETE, genau eine bestehende Funktion (karte_buchen) wird ersetzt')


def karte(l, e, lz, stufe, faellig=True, erlass="'{\"vor_wd6\": true}'::jsonb", fehler=0):
    ab = "now() - interval '3 days'" if faellig else "now()"
    lt = 1 if faellig else (1, 3, 7, 14, 30)[stufe]
    fa = "now() - interval '2 days'" if faellig else f"now() + interval '{lt} days'"
    return (f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, wdh_ab, wdh_lerntage, faellig_am, wdh_erlass, wdh_fehler, landung_art) "
            f"values ({l}, {e}, '{lz}', true, now() - interval '40 days', {stufe}, {ab}, {lt}, {fa}, {erlass}, {fehler}, 'direkt') "
            f"on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = excluded.sitzt_am, wdh_stufe = excluded.wdh_stufe, wdh_ab = excluded.wdh_ab, "
            f"wdh_lerntage = excluded.wdh_lerntage, faellig_am = excluded.faellig_am, wdh_erlass = excluded.wdh_erlass, wdh_fehler = excluded.wdh_fehler, landung_art = excluded.landung_art;\n")


def faellig_machen(l, e, lz):
    return (f"update schule.karte_stand set wdh_lerntage = 1, wdh_ab = now() - interval '9 days', faellig_am = now() - interval '2 days' "
            f"where lernender_id = {l} and einheit_id = {e} and lernziel = '{lz}';\n")


def kz(pg, l, e, lz):
    return j(pg, f"select jsonb_build_object('stufe', wdh_stufe, 'fehler', wdh_fehler, 'lt', wdh_lerntage, 'sitzt', sitzt, 'fragen', wdh_fragen, 'faellig', schule.karte_faellig(k), "
                 f"'morgen', faellig_am > now() and wdh_ab > now() - interval '1 minute') from schule.karte_stand k where lernender_id = {l} and einheit_id = {e} and lernziel = '{lz}';")


def antwort(pg, l, a, richtig, **kw):
    pg.sql(W6T.versuch(l, a, richtig=richtig, **kw))


def nachbau():
    pg = T.PG(T.pg_bin())
    pg.sql(W6T.nachbau_sql() + W6T.GRUND)
    pg.paket((AUS / 'wd6_einspielen.sql').read_text(encoding='utf-8'))
    return pg


def teil2():
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    st = E.staende()
    assert st['alt'][0] == '28265ece5fe8745fd0d985a1a4312488'
    pg = nachbau()
    try:
        assert text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{E.KB}');") == st['alt'][0], 'Nachbau-karte_buchen = NB-S2-Stand (live 3.12.)'
        pg.sql("insert into schule.lernender (id, ist_test, zeitzone, klasse) values (2, false, 'Europe/Berlin', 8);\ninsert into schule.lerntag select 2, 'Mathematik', (now() at time zone 'Europe/Berlin')::date - d, 'Europe/Berlin' from generate_series(1, 40) d;\n"
               + karte(1, 10, 'A', 2) + karte(1, 10, 'B', 1) + karte(1, 10, 'C', 2, faellig=False) + karte(1, 11, 'X', 2) + karte(1, 11, 'Y', 3) + karte(1, 12, 'P', 1)
               + karte(1, 12, 'R', 0) + karte(2, 10, 'A', 2))
        ohne = (E.KB, E.FN_ZAEHLER)
        kat0 = W6T.katalog(pg, ohne)
        z0 = W6T.zustand(pg)
        # Probe: rollt alles zurück
        o = fehlerzeile(pg.paket((AUS / 'wdh_r2_probe.sql').read_text(encoding='utf-8'), 'ERROR:'))
        assert 'WDH-R2 PROBELAUF bestanden' in o and 'karte_buchen alt -> neu' in o and 'Selbsttest Testkind bestanden' in o, o
        assert W6T.zustand(pg) == z0 and W6T.katalog(pg, ohne) == kat0 and text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{E.KB}');") == st['alt'][0]
        assert text(pg, "select count(*) from information_schema.columns where table_name = 'karte_stand' and column_name = 'wdh_fragen';") == '0'
        print('Probe bestanden und zurückgerollt:', o[o.index('WDH-R2'):][:420])
        # Einspielen
        out = pg.paket((AUS / 'wdh_r2_einspielen.sql').read_text(encoding='utf-8'))
        assert 'WDH-R2 eingespielt; karte_buchen alt -> neu' in out, out[-500:]
        assert text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{E.KB}');") == st['neu'][0]
        assert W6T.katalog(pg, ohne) == kat0, 'alle übrigen Funktionen unverändert'
        assert text(pg, "select count(*) from schule.karte_stand where wdh_fragen <> '{}'::jsonb;") == '0'
        assert text(pg, "select string_agg(schluessel || '=' || wert, ',' order by schluessel) from schule.regel where schluessel in ('wdh_rueckfall', 'wdh_fragen_zaehlen');") == 'wdh_fragen_zaehlen=1,wdh_rueckfall=0'
        # keine bestehende Funktion liest die Spalte
        assert text(pg, "select string_agg(p.oid::regprocedure::text, ',') from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname in ('schule', 'api') "
                        "and p.prosrc like '%wdh_fragen%';") == 'schule.karte_wdh_zaehler()'
        assert 'schon eingespielt, nichts geändert' in pg.paket((AUS / 'wdh_r2_einspielen.sql').read_text(encoding='utf-8'))
        print('Einspielen bestanden: nur karte_buchen ersetzt, Katalog gleich, Zweitlauf nichts, nur der Zähler-Trigger liest wdh_fragen')

        # ---- kein Rückfall ----
        s0 = W6T.sterne(pg, 1)
        antwort(pg, 1, 101, False)                                   # 10/A Stufe 2 (= Wiederholung C) fällig, erster Fehler
        x = kz(pg, 1, 10, 'A')
        assert (x['stufe'], x['fehler'], x['lt'], x['sitzt'], x['faellig']) == (2, 1, 1, True, False) and x['fragen'] == {'C': {'falsch': 1}}, x
        pg.sql(faellig_machen(1, 10, 'A')); antwort(pg, 1, 102, True)  # am nächsten Lerntag richtig: DIESELBE Wiederholung bestanden
        x = kz(pg, 1, 10, 'A')
        assert (x['stufe'], x['fehler'], x['lt']) == (3, 0, 14) and x['fragen'] == {'C': {'falsch': 1, 'richtig': 1}}, x
        assert W6T.sterne(pg, 1) == s0 + 1, 'ein Wiederholungs-Stern'
        # zweiter Fehler in Folge öffnet (unverändert)
        antwort(pg, 1, 111, False); pg.sql(faellig_machen(1, 10, 'B')); antwort(pg, 1, 112, False)
        x = kz(pg, 1, 10, 'B')
        assert (x['stufe'], x['sitzt'], x['fehler']) == (0, False, 0) and x['fragen'] == {'B': {'falsch': 2}}, x
        # Wiederaufgehen: wieder gelandet (sitzt, Stufe 0): weiter aufsummiert (A neu, B bleibt)
        pg.sql("update schule.karte_stand set sitzt = true, sitzt_am = now(), wdh_stufe = 0, wdh_ab = now() - interval '3 days', wdh_lerntage = 1, faellig_am = now() - interval '2 days' "
               "where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';")
        assert kz(pg, 1, 10, 'B')['fragen'] == {'B': {'falsch': 2}}, 'Landung setzt den Zähler nicht zurück'
        antwort(pg, 1, 111, True)
        assert kz(pg, 1, 10, 'B')['fragen'] == {'A': {'richtig': 1}, 'B': {'falsch': 2}}, kz(pg, 1, 10, 'B')
        # Tipp (Runde): richtig mit Hilfe zählt getrennt, Stufe bleibt (WD-S 3)
        pg.sql(karte(1, 12, 'R', 1))
        antwort(pg, 1, 321, True, hilfe=1)
        x = kz(pg, 1, 12, 'R')
        assert x['stufe'] == 1 and x['fragen'] == {'B': {'tipp': 1}}, x
        # nicht fällige Etappe: nichts gezählt
        antwort(pg, 1, 121, True)
        assert kz(pg, 1, 10, 'C')['fragen'] == {}, kz(pg, 1, 10, 'C')
        # Mischkarte auf fällige Etappe (11/X Stufe 2 = C): richtig und falsch
        pg.sql("insert into schule.misch_ausgabe (lernender_id, aufgabe_id) values (1, 201);")
        antwort(pg, 1, 201, True, misch=True)
        assert kz(pg, 1, 11, 'X')['fragen'] == {'C': {'richtig': 1}}, kz(pg, 1, 11, 'X')
        pg.sql("insert into schule.misch_ausgabe (lernender_id, aufgabe_id) values (1, 211);")
        antwort(pg, 1, 211, False, misch=True)                       # 11/Y Stufe 3 = D, falsche Mischkarte: Etappe bleibt Stufe 3 (H8), gezählt
        x = kz(pg, 1, 11, 'Y')
        assert x['stufe'] == 3 and x['fragen'] == {'D': {'falsch': 1}}, x
        # Flugtest-Weg (versuch_test_wdh): richtig auf fälliger Etappe 12/P (Stufe 1 = B) zählt; nicht fällige 10/C nicht
        W6T.test_versuch(pg, 1, 12, 'blocktest', 303, richtig=True)
        x = kz(pg, 1, 12, 'P')
        assert x['stufe'] == 2 and x['fragen'] == {'B': {'richtig': 1}}, x
        W6T.test_versuch(pg, 1, 10, 'blocktest', 123, richtig=True)
        assert kz(pg, 1, 10, 'C')['fragen'] == {} and kz(pg, 1, 10, 'C')['stufe'] == 3, kz(pg, 1, 10, 'C')   # Sprung ohne Zählung
        # Testkind-Fremdkind: Kind 2 hat eigene Zähler
        antwort(pg, 2, 101, False)
        assert kz(pg, 2, 10, 'A')['fragen'] == {'C': {'falsch': 1}} and kz(pg, 1, 10, 'A')['fragen'] == {'C': {'falsch': 1, 'richtig': 1}}
        print('Regel bestanden: Fehler lässt die Stufe, dieselbe Wiederholung am nächsten Lerntag, 2. Fehler öffnet; Zähler: Runde, Tipp, Mischkarte, Flugtest-Weg, nicht fällig nicht, Wiederaufgehen summiert')

        # Zähler an/aus: gleicher Ablauf, gleiche Karten außer wdh_fragen
        pg.sql(karte(2, 10, 'B', 2) + karte(2, 10, 'C', 2))
        pg.sql("do $v$ declare a jsonb; b jsonb; begin "
               "update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_fragen_zaehlen'; "
               "perform schule.karte_buchen(2, 111, false, 0::smallint, now()); update schule.karte_stand set wdh_lerntage = 1, wdh_ab = now() - interval '9 days', faellig_am = now() - interval '2 days' where lernender_id = 2 and einheit_id = 10 and lernziel = 'B'; "
               "perform schule.karte_buchen(2, 111, true, 0::smallint, now()); "
               "update schule.regel set wert = '0'::jsonb where schluessel = 'wdh_fragen_zaehlen'; "
               "perform schule.karte_buchen(2, 121, false, 0::smallint, now()); update schule.karte_stand set wdh_lerntage = 1, wdh_ab = now() - interval '9 days', faellig_am = now() - interval '2 days' where lernender_id = 2 and einheit_id = 10 and lernziel = 'C'; "
               "perform schule.karte_buchen(2, 121, true, 0::smallint, now()); "
               "select to_jsonb(k) - 'wdh_fragen' - 'einheit_id' - 'lernziel' into a from schule.karte_stand k where lernender_id = 2 and einheit_id = 10 and lernziel = 'B'; "
               "select to_jsonb(k) - 'wdh_fragen' - 'einheit_id' - 'lernziel' into b from schule.karte_stand k where lernender_id = 2 and einheit_id = 10 and lernziel = 'C'; "
               "if a is distinct from b then raise exception 'UNGLEICH % %', a, b; end if; "
               "if (select wdh_fragen from schule.karte_stand where lernender_id = 2 and einheit_id = 10 and lernziel = 'B') = '{}'::jsonb then raise exception 'nichts gezählt'; end if; "
               "if (select wdh_fragen from schule.karte_stand where lernender_id = 2 and einheit_id = 10 and lernziel = 'C') <> '{}'::jsonb then raise exception 'trotz aus gezählt'; end if; "
               "update schule.regel set wert = '1'::jsonb where schluessel = 'wdh_fragen_zaehlen'; end $v$;")
        print('Zähler an/aus bestanden: gleiche Karten bis auf wdh_fragen')

        # Schalter alt: Rücknahme ohne Funktionswechsel
        md5_kb = text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{E.KB}');")
        out = pg.paket((AUS / 'wdh_r2_ruecknahme.sql').read_text(encoding='utf-8'))
        assert 'wdh_rueckfall 0 -> 1 (gesetzt)' in out, out
        pg.sql(karte(1, 11, 'Y', 3))
        antwort(pg, 1, 211, False)
        x = kz(pg, 1, 11, 'Y')
        assert (x['stufe'], x['fehler']) == (2, 1), x               # alte Regel: eine Stufe zurück
        assert text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{E.KB}');") == md5_kb, 'kein Funktionswechsel'
        assert 'war schon zurückgenommen' in pg.paket((AUS / 'wdh_r2_ruecknahme.sql').read_text(encoding='utf-8'))
        assert 'schon eingespielt' in pg.paket((AUS / 'wdh_r2_einspielen.sql').read_text(encoding='utf-8'))
        # Weiche: fremder Stand -> Abbruch ohne Änderung
        pg.sql(f"do $x$ declare d text := pg_get_functiondef(to_regprocedure('{E.KB}')); begin execute replace(d, 'v_war_gelandet := k.sitzt;', 'v_war_gelandet := k.sitzt; '); end $x$;")
        fz = fehlerzeile(pg.paket((AUS / 'wdh_r2_einspielen.sql').read_text(encoding='utf-8'), 'ERROR:'))
        assert 'nicht im geprüften Stand' in fz, fz
        print('Rücknahme bestanden (Schalter, ohne Funktionswechsel, Zweitlauf nichts); fremder Stand von karte_buchen -> Abbruch')
    finally:
        pg.ende()
    # Stand NB-S2 + STUFE3-REGEL (zweite Weiche)
    pg = nachbau()
    try:
        pg.sql("create or replace function schule.aufgabe_schwer_zaehlt(a schule.aufgabe) returns boolean language sql stable set search_path to '' as $$ select true $$;\n"
               f"do $x$ declare d text := pg_get_functiondef(to_regprocedure('{E.KB}')); begin execute replace(d, {E.sq(S3.ANKER)}, {E.sq(S3.NEU)}); end $x$;")
        assert text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{E.KB}');") == st['alt'][1]
        out = pg.paket((AUS / 'wdh_r2_einspielen.sql').read_text(encoding='utf-8'))
        assert 'eingespielt' in out and text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{E.KB}');") == st['neu'][1]
        print('Stand mit STUFE3-REGEL bestanden: karte_buchen -> neu (md5 %s)' % st['neu'][1])
    finally:
        pg.ende()


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
