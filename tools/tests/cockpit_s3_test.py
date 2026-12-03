"""Test für COCKPIT-S3: tools/tests/cockpit_s3_einspielen.py, Migration 20261225_cockpit_s3.sql, Pakete und Lese-Datei unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; eine do-Anweisung ohne DROP/DELETE/Trigger/Tabelle; Lese-Datei nur SELECT; Bindung an den COCKPIT-S2-Stand von cockpit_lesen;
  KIND-S1 und STUFE3-REGEL fassen cockpit_lesen nicht an; Edge reicht das Ergebnis unverändert durch.
Teil 2 (lokales PostgreSQL, NACHBAU mit erfundenen Daten – NICHT die echte Datenbank): Nachbau von COCKPIT-S2 (tools/tests/cockpit_s2_test.nachbau)
  + COCKPIT-S2 eingespielt + Spalten/Funktionen aus AB-S, LA-5 (karte_wdh_in echt), KIND-S1 (kind_s1_flug_gesetzt echt), thema_stufe als steuerbarer Stummel.
  Abbruch bei anderem cockpit_lesen; Flugtest mit einer abgeschickten und einer ausgelassenen Aufgabe (leere Zeile zählt nicht bei antworten_gesamt,
  „bearbeitet“ unverändert); wieder offene Etappe ohne Landedatum; Probe bestanden und zurückgerollt; Einspielen, Zweitlauf; je Etappe: eigene Landung (Art, Bordkarten), gesetzt,
  unbekannt, nie gelandet, fällig (faellig_am-Pfad und Lerntage-Pfad), antworten_gesamt = Bearbeitungen ohne Fenster (auch alte Antworten, Test, ohne
  2. Anlauf und Knobel); beobachtete Etappe ohne Antworten im Fenster hat die Felder; je Flug: bei_etappe (etappe_nr), flugtest_offen, fertig (Stempel / gesetzt),
  Flug nicht Einheit seines Themas -> null; bisherige Felder unverändert.
Aufruf: python3 -I tools/tests/cockpit_s3_test.py   (endet mit OK)
"""
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import cockpit_s3_einspielen as E  # noqa: E402
import cockpit_s2_test as C2T  # noqa: E402
import cockpit_s1_test as C1T  # noqa: E402
import kind_s1_einspielen as K1  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j, fehlerzeile, v = C1T.text, C1T.j, C1T.fehlerzeile, C2T.v


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/cockpit_s3_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    einsp = (AUS / 'cockpit_s3_einspielen.sql').read_text(encoding='utf-8')
    probe = (AUS / 'cockpit_s3_probe.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp and 'PROBELAUF' not in einsp and 'COCKPIT-S3 PROBELAUF' in probe
    for t in (einsp, probe):
        code = ohne_kommentar(t)
        assert code.strip().startswith('do $ck3$') and code.strip().endswith('end $ck3$;')
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b|create (trigger|table)|alter table|insert into|update schule', code)
        assert not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', code)
    le = ohne_kommentar((AUS / 'cockpit_s3_lesen.sql').read_text(encoding='utf-8'))
    assert le.strip().startswith('select') and not re.search(r'(?i)\b(insert|update|delete|create|alter|drop|truncate|perform)\b', le)
    # Bindung: alter Stand = COCKPIT-S2 neu; spätere Pakete fassen cockpit_lesen nicht an
    s2 = (AUS / 'cockpit_s2_einspielen.sql').read_text(encoding='utf-8')
    assert f"g_neu_0 constant text := '{E.stand()['alt']}'" in s2 and E.stand()['alt'] in einsp
    for name in ('kind_s1_einspielen.sql', 'stufe3_regel_einspielen.sql'):
        assert 'cockpit_lesen' not in (AUS / name).read_text(encoding='utf-8'), name
    for m in sorted((WURZEL / 'supabase/migrations').glob('*.sql')):
        if m.name > '20261222_cockpit_s2.sql' and m.name != E.MIGRATION.name:
            assert 'cockpit_lesen' not in m.read_text(encoding='utf-8'), m.name
    assert E.LEER_NEW in (WURZEL / 'supabase/migrations/20261222_cockpit_s2.sql').read_text(encoding='utf-8') and E.LEER_V in einsp, 'Leer-Erkennung der Nachprüfung'
    edge = (WURZEL / 'supabase/functions/lernen-api/index.ts').read_text(encoding='utf-8')
    assert "return c.json({ ok: true, ergebnis: r })" in edge and "schule_cockpit_lesen: ['lernender_id']," in edge
    print('Teil 1 bestanden: Dateien auf dem Stand, eine do-Anweisung ohne DROP/DELETE/Tabelle/Trigger, Lese-Datei nur SELECT, '
          'Bindung an COCKPIT-S2-Stand, keine spätere Migration ändert cockpit_lesen, Edge reicht durch')
    return probe, einsp


EXTRA3 = r"""
alter table schule.karte_stand add column if not exists landung_art text, add column if not exists landung jsonb, add column if not exists gesetzt_am timestamptz,
  add column if not exists wdh_gesetzt_am timestamptz;
create table if not exists schule.flug_erstabschluss (lernender_id bigint not null, einheit_id bigint not null, sitzung_id bigint, am timestamptz not null default now(),
  primary key (lernender_id, einheit_id));
create or replace function schule.thema_einheit(p bigint) returns bigint language sql stable set search_path to '' as $$ select min(e.id) from schule.einheit e where e.thema_id = p $$;
-- thema_stufe als steuerbarer Stummel (echte Regel: LB-3); Vorgabe „dran“
create table schule.ts_stub (lernender_id bigint, thema_id bigint, j jsonb, primary key (lernender_id, thema_id));
create function schule.thema_stufe(p_l bigint, p_t bigint) returns jsonb language sql stable set search_path to '' as $$
  select coalesce((select s.j from schule.ts_stub s where s.lernender_id = p_l and s.thema_id = p_t),
                  '{"stufe": "dran", "etappen": 3, "gelandet": 0, "test_offen": false}'::jsonb) $$;
"""


def nachbau(pg):
    C2T.nachbau(pg)
    pg.paket((AUS / 'cockpit_s2_einspielen.sql').read_text(encoding='utf-8'))
    g = K1.GESETZT
    pg.sql(EXTRA3 + C1T.funktion('20261119_la_4_kann_schon_fluege.sql', 'create or replace function schule.karte_wdh_in(') + '\n'
           + g[1] + 'as $function$' + g[2] + '$function$;\n')


def felder(c):
    return {(f['einheit_id'], e['lernziel']): e for f in c['fluege'] for e in f['etappen']}


def teil2(probe, einsp):
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(T.pg_bin())
    try:
        nachbau(pg)
        # Antworten Kind 1: A falsch an zwei Tagen (oben), dazu alte richtige Antwort (außerhalb des Fensters), Test, 2. Anlauf; B, X, P falsch
        pg.sql(v(1, 101, False, tage=2) + v(1, 101, False, tage=3) + v(1, 102, True, tage=30) + v(1, 103, True, tage=31)
               + v(1, 102, True, tage=30, minuten=-1, anlauf=2)
               + v(1, 111, False, tage=3) + v(1, 201, False, tage=2) + v(1, 301, False, tage=2) + v(3, 301, False, tage=2))
        pg.sql("""-- Flugtest mit einer abgeschickten (103, Etappe A) und einer ausgelassenen Aufgabe (113, Etappe B: vom Server angelegte leere Zeile)
insert into schule.testsitzung (id, lernender_id, einheit_id, art, status, aufgaben) values (900, 1, 10, 'blocktest', 'abgeschlossen', '{103,113}');
insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, misch, testsitzung_id, am, client_id, antwort) values
  (1, 103, true, 0, null, false, 900, now() - interval '1 day', 'c3-test-abgeschickt', '{"wert": "1"}'),
  (1, 113, false, 0, null, false, 900, now() - interval '1 day', 'srv:leer:900:113', null);""")
        # Karten Kind 1: A eigene Landung (sauber, 9 Bordkarten), fällig über faellig_am; B „Kann er“ gesetzt; C sitzt ohne gespeicherte Landung,
        # Wiederholung in Lerntagen (noch 2 offen); X nie gelandet
        pg.sql("""
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, landung_art, landung) values
  (1, 10, 'A', true, now() - interval '20 days', 1, now() - interval '1 day', 'sauber', jsonb_build_object('am', now() - interval '20 days', 'bordkarten', 9)),
  (1, 10, 'B', true, now() - interval '10 days', 0, now() + interval '3 days', null, null),
  (1, 12, 'P', true, now() - interval '10 days', 0, now() + interval '3 days', null, null)
on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = excluded.sitzt, sitzt_am = excluded.sitzt_am, wdh_stufe = excluded.wdh_stufe,
  faellig_am = excluded.faellig_am, landung_art = excluded.landung_art, landung = excluded.landung;
update schule.karte_stand set gesetzt_am = sitzt_am where lernender_id = 1 and lernziel in ('B', 'P');
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, wdh_ab, wdh_lerntage) values
  (1, 10, 'C', true, now() - interval '9 days', 2, now() + interval '1 day', now() - interval '1 day', 3)
on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = excluded.sitzt_am, wdh_stufe = 2, faellig_am = excluded.faellig_am,
  wdh_ab = excluded.wdh_ab, wdh_lerntage = 3, landung_art = null, landung = null, gesetzt_am = null;
-- X wieder offen: früher eigene Landung (direkt), sitzt jetzt nicht -> kein altes Landedatum als aktuelle Landung
delete from schule.karte_stand where lernender_id = 1 and einheit_id = 11;
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, faellig_am, landung_art, landung) values
  (1, 11, 'X', false, now() - interval '15 days', 0, null, 'direkt', jsonb_build_object('am', now() - interval '15 days', 'bordkarten', 4));
-- Flüge: Thema 1 (Einheit 10) dran, 2 von 3 gelandet; Thema 2 (11) komplett mit Stempel; Thema 3 (12) Wiederholung, nur gesetzt; Testkind: Thema 3 Flugtest offen
insert into schule.ts_stub values (1, 1, '{"stufe": "dran", "etappen": 3, "gelandet": 2, "test_offen": false}'),
  (1, 2, '{"stufe": "komplett", "etappen": 2, "gelandet": 2, "test_offen": false}'),
  (1, 3, '{"stufe": "wiederholung", "etappen": 3, "gelandet": 3, "test_offen": false, "gesetzt": "wiederholen"}'),
  (3, 3, '{"stufe": "dran", "etappen": 3, "gelandet": 3, "test_offen": true}');
insert into schule.flug_erstabschluss (lernender_id, einheit_id, am) values (1, 11, now() - interval '5 days');
""")
        # C nur beobachtet (keine Antwort): steht trotzdem im Cockpit
        C2T.api(pg, 'schule_cockpit_beobachten', {'lernender_id': 1, 'einheit_id': 10, 'lernziel': 'C', 'anfrage_id': 'c3-test-1'})
        vor1 = j(pg, "select schule.cockpit_lesen(1)::text;")
        vor3 = j(pg, "select schule.cockpit_lesen(3)::text;")
        assert {(10, 'A'), (10, 'C'), (11, 'X'), (12, 'P')} <= set(felder(vor1)), sorted(felder(vor1))
        le = j(pg, (AUS / 'cockpit_s3_lesen.sql').read_text(encoding='utf-8'))
        assert le['cockpit_lesen']['erwartet_vorher'] and le['cockpit_lesen']['stelle1_alt'] == 1 and le['cockpit_lesen']['stelle2_alt'] == 1, le
        assert le['voraussetzungen_fehlen'] == [] and le['kinder']['1']['eigene'] == 1 and le['kinder']['1']['gesetzt'] == 2 and le['kinder']['1']['cockpit_s3'] is None, le
        # Abbruch bei anderem cockpit_lesen (eine Transaktion: alles zurück)
        anders = E.LESEN_ALT.replace('-- je Etappe (im Fenster bearbeitet oder beobachtet)', '-- je Etappe (anders)')
        out = pg.sql("do $x$ begin execute (select replace(pg_get_functiondef('schule.cockpit_lesen(bigint)'::regprocedure), "
                     "'-- je Etappe (im Fenster bearbeitet oder beobachtet)', '-- je Etappe (anders)')); end $x$;\n" + einsp, 'ERROR:')
        assert 'hat nicht den geprüften Stand' in fehlerzeile(out) and anders != E.LESEN_ALT, out[-500:]
        pg.sql("alter function schule.kind_s1_flug_gesetzt(bigint, bigint) rename to kind_s1_weg;\n" + einsp, 'Voraussetzung fehlt: schule.kind_s1_flug_gesetzt')
        print('Abbrüche bestanden: cockpit_lesen nicht im S2-Stand, Voraussetzung fehlt')
        # Probe
        o = fehlerzeile(pg.paket(probe, 'ERROR:'))
        assert 'COCKPIT-S3 PROBELAUF' in o, o
        kern = o[o.index('COCKPIT-S3 PROBELAUF'):]
        assert 'COCKPIT-S3 PROBELAUF bestanden – eingespielt; cl 12ab7e2d>' in kern and len(kern) < 600, kern
        assert 'K1: F3 E' in kern and 'K3: F1 ' in kern, kern
        assert j(pg, (AUS / 'cockpit_s3_lesen.sql').read_text(encoding='utf-8'))['cockpit_lesen']['erwartet_vorher'], 'Probe zurückgerollt'
        print('Probe bestanden und zurückgerollt:', kern[:300])
        # Einspielen, Zweitlauf
        out = pg.paket(einsp)
        assert 'COCKPIT-S3 eingespielt; cl 12ab7e2d>' in out, out[-400:]
        assert 'COCKPIT-S3 schon eingespielt, nichts geändert' in pg.paket(einsp)
        assert 'PROBELAUF bestanden – schon eingespielt' in fehlerzeile(pg.paket(probe, 'ERROR:'))
        le = j(pg, (AUS / 'cockpit_s3_lesen.sql').read_text(encoding='utf-8'))
        assert le['cockpit_lesen']['erwartet_nachher'] and le['kinder']['1']['cockpit_s3']['ohne_stand'] == 0, le
        # Felder
        c1 = j(pg, "select schule.cockpit_lesen(1)::text;")
        f = felder(c1)
        a, b, c, x, p = f[(10, 'A')], f[(10, 'B')], f[(10, 'C')], f[(11, 'X')], f[(12, 'P')]
        heute = text(pg, "select schule.heute_tag(1)::text;")
        tag = lambda n: text(pg, f"select schule.lern_datum(1, now() - interval '{n} days')::text;")   # noqa: E731
        assert a['gelandet_am'] == tag(20) and a['landung_art'] == 'sauber' and a['bordkarten'] == 9 and a['wdh_stufe'] == 1, a
        assert a['wdh_faellig'] is True and a['wdh_in_lerntagen'] == 0 and a['faellig_am'] == tag(1), a
        # A: 101 ×2, 102 (alt), 103 (Test, alt), 103 (Flugtest, abgeschickt) = 5; der 2. Anlauf zählt nicht; im Fenster 3
        assert a['antworten_gesamt'] == 5 and a['bearbeitet'] == 3, a
        # B: 111 = 1; die ausgelassene Testaufgabe 113 zählt NICHT bei antworten_gesamt, „bearbeitet“ (im Fenster) bleibt wie bisher (mit ihr 2)
        assert b['landung_art'] == 'gesetzt' and b['bordkarten'] is None and b['wdh_faellig'] is False and b['antworten_gesamt'] == 1 and b['bearbeitet'] == 2, b
        assert c['landung_art'] == 'unbekannt' and c['gelandet_am'] == tag(9) and c['wdh_stufe'] == 2 and c['wdh_in_lerntagen'] == 2 and c['wdh_faellig'] is False, c
        assert c['antworten_gesamt'] == 0 and c['zustand'] == 'beobachtet' and 'bearbeitet' in c, c
        assert x['gelandet_am'] is None and x['landung_art'] is None and x['wdh_stufe'] is None and x['faellig_am'] is None and x['wdh_faellig'] is False, x
        assert x['antworten_gesamt'] == 1 and x['bordkarten'] is None and x['wdh_in_lerntagen'] is None and p['landung_art'] == 'gesetzt', (x, p)
        assert set(E.NEUE_FELDER) <= set(x), x
        nb = {(r['einheit_id'], r['lernziel']): r['n'] for r in j(pg, "select jsonb_agg(q)::text from (select b.einheit_id, b.lernziel, count(*) n from "
                                                                      "schule.cockpit_bearbeitungen(1, date '1900-01-01') b join schule.versuch v on v.id = b.versuch_id "
                                                                      f"where not ({E.LEER_V}) group by 1, 2) q;")}
        assert all(e['antworten_gesamt'] == nb.get(k, 0) for k, e in f.items()), (nb, {k: e['antworten_gesamt'] for k, e in f.items()})
        st = {fl['einheit_id']: fl['stand'] for fl in c1['fluege']}
        assert st[10] == {'art': 'bei_etappe', 'etappen_gesamt': 3, 'gelandet': 2, 'stufe': 'dran', 'fertig_am': None, 'fertig_quelle': None}, st[10]
        assert st[11]['art'] == 'fertig' and st[11]['fertig_am'] == tag(5) and st[11]['fertig_quelle'] == 'flugtest' and 'etappe_nr' not in st[11], st[11]
        assert st[12]['art'] == 'fertig' and st[12]['fertig_am'] == tag(10) and st[12]['fertig_quelle'] == 'gesetzt', st[12]
        c3 = j(pg, "select schule.cockpit_lesen(3)::text;")
        assert c3['fluege'][0]['stand']['art'] == 'flugtest_offen' and c3['fluege'][0]['stand']['gelandet'] == 3, c3['fluege'][0]['stand']
        assert text(pg, "select coalesce(schule.cockpit_s3_flug(1, 11, 1)::text, 'null');") == 'null', 'Flug nicht Einheit seines Themas'
        assert heute and c1['stand'] == 2
        print('Felder bestanden: Landung eigene/gesetzt/unbekannt/nie/wieder offen (kein altes Datum), leere Testzeile zählt nicht, Bordkarten, fällig (Kalender- und Lerntage-Pfad), antworten_gesamt = Bearbeitungen '
              'ohne Fenster, beobachtete Etappe, Flug bei_etappe/flugtest_offen/fertig (Stempel, gesetzt), null ohne passende Einheit')
        # bisherige Felder unverändert
        for vor, l in ((vor1, 1), (vor3, 3)):
            nach = j(pg, f"select ({E.ohne_neu(f'schule.cockpit_lesen({l})')})::text;")
            assert nach == vor, l
        print('Bisherige Felder unverändert (Kind 1, Testkind)')
    finally:
        pg.ende()


if __name__ == '__main__':
    pr, ei = teil1()
    teil2(pr, ei)
    print('OK')
