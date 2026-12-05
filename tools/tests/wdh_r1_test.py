"""Test für WDH-R1: tools/tests/wdh_r1_einspielen.py, Migration 20261228_wdh_r1.sql, Paket/Probe/Rücknahme unter tools/tests/aus/.

Teil 1: Dateien auf dem Stand; eine do-Anweisung ohne DROP/DELETE/Trigger/Abschalten; kein Aufruf von wdh_ablegen.
Teil 2 (lokales PostgreSQL, NACHBAU – NICHT die echte Datenbank): WD-6-Nachbau (wd6_test) mit echtem Trigger karte_wdh_ereignis, Paket-Variante mit den
  md5 des Nachbaus. Fälle: direkt/sauber/sturm/ohne Art/gesetzt, wdh_sprung 1 und 2, Stufe 3 (+1 bis 4, nie ablegen), Stufe 0 bei A (nicht), fällige Etappe,
  gesetzt ohne wdh_ab (übersprungen), Etappe in der offenen Runde von heute (übersprungen), Testkind (unverändert), Sterne nur A, streng/großzügig in der Probe,
  übt gerade -> Abbruch, Zweitlauf nichts, Rücknahme (nur unveränderte, Sterne gegengebucht), Zweitlauf der Rücknahme.
Aufruf: python3 -I tools/tests/wdh_r1_test.py   (endet mit OK)
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import wdh_r1_einspielen as E  # noqa: E402
import wd6_test as W6T  # noqa: E402
import cockpit_s1_test as C1T  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
text, j, fehlerzeile, funktion = C1T.text, C1T.j, C1T.fehlerzeile, C1T.funktion


def ohne_kommentar(t):
    return '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/wdh_r1_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    for name in ('wdh_r1_einspielen.sql', 'wdh_r1_probe.sql', 'wdh_r1_ruecknahme.sql'):
        code = ohne_kommentar((AUS / name).read_text(encoding='utf-8'))
        assert code.strip().startswith('do $wr1') and code.strip().endswith(';'), name
        assert not re.search(r'(?i)\bdrop\s+\w+|\bdelete\s+from\b|\btruncate\s|create trigger|disable trigger|wdh_ablegen', code), name
    assert E.MIGRATION.read_text(encoding='utf-8') == (AUS / 'wdh_r1_einspielen.sql').read_text(encoding='utf-8')
    print('Teil 1 bestanden: Dateien auf dem Stand, eine do-Anweisung, kein DROP/DELETE/Trigger, kein wdh_ablegen')


EXTRA = """
insert into schule.lernender (id, ist_test, zeitzone, klasse) values (2, false, 'Europe/Berlin', 8) on conflict do nothing;
insert into schule.lerntag select 2, 'Mathematik', (now() at time zone 'Europe/Berlin')::date - d, 'Europe/Berlin' from generate_series(1, 40) d on conflict do nothing;
create or replace function schule.wdh_runde_sperre(p_l bigint) returns void language sql set search_path to '' as $$ select pg_advisory_xact_lock(hashtext('schule.wdh_runde'), p_l::int) $$;
"""


def karte(l, e, lz, stufe, art=None, erlass='{"vor_wd6": true}', sprung=0, gesetzt=False, ab_tage=10, lerntage=None, faellig_tage=None, altweg=False):
    lt = lerntage if lerntage is not None else (1, 3, 7, 14, 30)[stufe]
    ab = 'null' if ab_tage is None else f"now() - interval '{ab_tage} days'"
    fa = f"now() + interval '{faellig_tage} days'" if faellig_tage is not None else ('null' if ab_tage is None else f"now() - interval '{ab_tage} days' + interval '{lt} days'")
    return (f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, wdh_ab, wdh_lerntage, faellig_am, wdh_erlass, wdh_sprung, "
            f"landung_art, landung, gesetzt_am, wdh_gesetzt_am) values ({l}, {e}, '{lz}', true, now() - interval '40 days', {stufe}, {ab}, {'null' if ab_tage is None or altweg else lt}, {fa}, "
            f"{'null' if erlass is None else repr(erlass) + '::jsonb'}, {sprung}, {'null' if art is None else repr(art)}, "
            f"jsonb_build_object('am', now() - interval '40 days'), {'now() - interval ' + repr('30 days') if gesetzt else 'null'}, "
            f"{'now() - interval ' + repr('30 days') if gesetzt else 'null'}) "
            f"on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = excluded.sitzt_am, wdh_stufe = excluded.wdh_stufe, wdh_ab = excluded.wdh_ab, "
            f"wdh_lerntage = excluded.wdh_lerntage, faellig_am = excluded.faellig_am, wdh_erlass = excluded.wdh_erlass, wdh_sprung = excluded.wdh_sprung, "
            f"landung_art = excluded.landung_art, landung = excluded.landung, gesetzt_am = excluded.gesetzt_am, wdh_gesetzt_am = excluded.wdh_gesetzt_am;\n")


LAGE = (
    # Kind 1 (A)
    karte(1, 10, 'A', 2, 'direkt') + karte(1, 10, 'B', 1, 'sauber') + karte(1, 10, 'C', 2, 'sturm') + karte(1, 11, 'X', 2, None)
    + karte(1, 11, 'Y', 3, 'direkt') + karte(1, 12, 'P', 2, 'direkt', sprung=1) + karte(1, 12, 'R', 2, 'sauber', sprung=2) + karte(1, 12, 'Q', 0, 'direkt')
    # Kind 2: gesetzte (B), A fällig, gesetzt ohne wdh_ab, Etappe der offenen Runde von heute
    + karte(2, 10, 'A', 0, None, erlass=None, gesetzt=True) + karte(2, 10, 'B', 2, None, gesetzt=True) + karte(2, 10, 'C', 1, None, gesetzt=True)
    + karte(2, 11, 'X', 1, 'direkt', ab_tage=5) + karte(2, 11, 'Y', 0, None, gesetzt=True, ab_tage=None) + karte(2, 12, 'P', 1, 'sauber')
    # gestaffelt (WD-5): gesetzt, Stufe 0, gestreckter Abstand 12 Lerntage, wdh_ab vor 6 Tagen, nicht fällig – nach altem Standardabstand (7) wäre sie sofort fällig
    + karte(2, 12, 'Q', 0, None, gesetzt=True, ab_tage=6, lerntage=12)
    # Altweg (wdh_lerntage leer, nur faellig_am in 5 Tagen): Kind 1 10/B sauber Stufe 1
    + karte(1, 10, 'B', 1, 'sauber', altweg=True, faellig_tage=5)
    # Rundenfilter (Gegenprüfung 1452): Eintrag 1/12/S steht unbearbeitet in einer GESCHLOSSENEN Runde von heute (fertig_am gesetzt) -> wird NICHT übersprungen
    + karte(1, 12, 'S', 2, 'direkt')
    + "insert into schule.wdh_runde (lernender_id, tag, ziel, faellig, fertig_am) values (1, schule.heute_tag(1), 1, 1, now() - interval '1 hour') on conflict do nothing;\n"
    + "insert into schule.wdh_runde_etappe (lernender_id, tag, nr, einheit_id, lernziel) values (1, schule.heute_tag(1), 1, 12, 'S');\n"
    # Testkind
    + karte(3, 10, 'A', 2, 'direkt')
    + "insert into schule.wdh_runde (lernender_id, tag, ziel, faellig) values (2, schule.heute_tag(2), 1, 1) on conflict do nothing;\n"
    + "insert into schule.wdh_runde_etappe (lernender_id, tag, nr, einheit_id, lernziel) values (2, schule.heute_tag(2), 1, 12, 'P');\n"
)


def zustand(pg):
    return {(r['l'], r['e'], r['lz']): r for r in j(pg, "select jsonb_agg(jsonb_build_object('l', lernender_id, 'e', einheit_id, 'lz', lernziel, 'stufe', wdh_stufe, "
                                                         "'sprung', wdh_sprung, 'lt', wdh_lerntage, 'erlass', wdh_erlass, 'faellig', schule.karte_faellig(k), 'ab', extract(epoch from wdh_ab), "
                                                         "'fa', extract(epoch from faellig_am)))::text "
                                                         "from schule.karte_stand k where sitzt;")}


def blocker(pg, sql, sekunden):
    """Zweite Verbindung: eigene Transaktion, nimmt die Sperre (sql) und hält sie `sekunden` Sekunden, dann commit. Kehrt zurück, wenn die Sperre gehalten wird."""
    f = Path(pg.dir) / 'blocker.sql'
    f.write_text(f"begin;\n{sql}\nselect pg_sleep({sekunden}) /* BLOCKER_MARKE */;\ncommit;\n", encoding='utf-8'); os.chmod(f, 0o644)
    prozess = subprocess.Popen([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-f', str(f)],
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    for _ in range(100):
        if text(pg, "select count(*) from pg_stat_activity where state = 'active' and query like '%BLOCKER_MARKE%' and query not like '%pg_stat_activity%';") == '1':
            break
        time.sleep(0.05)
    else:
        raise AssertionError('Blocker hält keine Sperre')
    return prozess


FORTSETZUNG = """
do $f$
declare ok text := ''; e jsonb; k schule.karte_stand; n int;
begin
  -- fällig machen (Lerntage-Weg): Beginn weit zurück, alles andere (Vermerk!) bleibt wie nach R1
  update schule.karte_stand set wdh_ab = now() - interval '30 days', wdh_lerntage = 1, faellig_am = now() - interval '29 days'
   where (lernender_id, einheit_id, lernziel) in ((1, 10, 'B'), (1, 10, 'A'), (1, 11, 'Y'), (2, 10, 'A'));
  -- 1) sauber/R1, Stufe 2 -> richtige Antwort: Stufe 3, Vermerk unverändert, KEIN zweiter Erlass, nur die normalen Wiederholungs-Sterne
  select * into k from schule.karte_stand where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';
  if k.wdh_stufe <> 2 or k.wdh_erlass->>'weg' <> 'rueckwirkung' or not schule.karte_faellig(k) then raise exception 'FORTSETZUNG ABBRUCH 1 Ausgangslage %', to_jsonb(k); end if;
  insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, client_id) values (1, 111, true, 0, 1, now(), 'fort1');
  select * into k from schule.karte_stand where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';
  if k.wdh_stufe <> 3 or k.wdh_sprung <> 1 or k.wdh_erlass->>'weg' <> 'rueckwirkung' or (k.wdh_erlass->>'erlassen')::int <> 1 then raise exception 'FORTSETZUNG ABBRUCH 1 Karte %', to_jsonb(k); end if;
  e := current_setting('schule.wdh_ergebnis')::jsonb;
  if e->>'erlassen' is not null or (e->>'bestanden')::boolean is not true or (e->>'stufe_neu')::int <> 3 then raise exception 'FORTSETZUNG ABBRUCH 1 Ergebnis %', e; end if;
  if (select count(*) from schule.sterne s where s.lernender_id = 1 and s.bezug like 'wdh_erlass:10:B:%') <> 0
     or (select count(*) from schule.sterne s where s.lernender_id = 1 and s.bezug like 'wdh:10:B:%') <> 1 then raise exception 'FORTSETZUNG ABBRUCH 1 Sterne'; end if;
  ok := ok || ' sauber->Stufe3 ohne zweiten Erlass;';
  -- 2) gesetzt/R1 (Kind 2), Stufe 2 -> richtig: Stufe 3, kein Erlass-Sterne-Eintrag
  insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, client_id) values (2, 101, true, 0, 1, now(), 'fort2');
  select * into k from schule.karte_stand where lernender_id = 2 and einheit_id = 10 and lernziel = 'A';
  if k.wdh_stufe <> 3 or k.wdh_erlass->>'art' <> 'gesetzt' or (select count(*) from schule.sterne s where s.lernender_id = 2 and s.bezug like 'wdh_erlass:%') <> 0 then
    raise exception 'FORTSETZUNG ABBRUCH 2 Karte %', to_jsonb(k); end if;
  ok := ok || ' gesetzt->Stufe3;';
  -- 3) direkt/R1 auf Stufe 4 (nie abgelegt durch das Paket): echte fünfte Wiederholung bestanden -> jetzt abgelegt, Vermerk unberührt
  if (select count(*) from schule.abgelegt where lernender_id = 1 and bezug = 'etappe:10:A') <> 0 then raise exception 'FORTSETZUNG ABBRUCH 3 schon abgelegt'; end if;
  insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, client_id) values (1, 101, true, 0, 1, now(), 'fort3');
  if (select count(*) from schule.abgelegt where lernender_id = 1 and bezug = 'etappe:10:A') <> 1 then raise exception 'FORTSETZUNG ABBRUCH 3 nicht abgelegt'; end if;
  ok := ok || ' Stufe4->abgelegt erst mit der echten 5. Wiederholung;';
  -- 4) direkt/R1, Stufe 4, falsche Antwort: normaler Rückfall um eine Stufe, Vermerk bleibt, kein neuer Erlass
  insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, client_id) values (1, 211, false, 0, 1, now(), 'fort4');
  select * into k from schule.karte_stand where lernender_id = 1 and einheit_id = 11 and lernziel = 'Y';
  if k.wdh_erlass->>'weg' <> 'rueckwirkung' or k.wdh_sprung <> 1 or (select count(*) from schule.sterne s where s.lernender_id = 1 and s.bezug like 'wdh_erlass:11:Y:%') <> 0 then
    raise exception 'FORTSETZUNG ABBRUCH 4 Karte %', to_jsonb(k); end if;
  ok := ok || ' Fehler lässt den Vermerk unberührt;';
  -- 5) neue Landung setzt den Vermerk zurück (Anspruch neu): sitzt_am ändern -> wdh_erlass null, wdh_sprung 0
  update schule.karte_stand set sitzt_am = now() where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';
  select * into k from schule.karte_stand where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';
  if k.wdh_erlass is not null or k.wdh_sprung <> 0 then raise exception 'FORTSETZUNG ABBRUCH 5 Karte %', to_jsonb(k); end if;
  ok := ok || ' neue Landung setzt zurück;';
  raise exception 'FORTSETZUNG OK –%', ok;
end $f$;
"""


def variante(live):
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'live.json').write_text(json.dumps(live), encoding='utf-8')
        p = subprocess.run([sys.executable, '-I', 'tools/tests/wdh_r1_einspielen.py', '--variante', str(Path(d) / 'live.json'), d + '/aus'],
                           capture_output=True, text=True, cwd=str(WURZEL))
        assert p.returncode == 0, p.stderr
        return {f.name: f.read_text(encoding='utf-8') for f in (Path(d) / 'aus').iterdir()}


def teil2():
    if not T.pg_bin():
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(T.pg_bin())
    try:
        pg.sql(W6T.nachbau_sql() + W6T.GRUND)
        pg.paket((AUS / 'wd6_einspielen.sql').read_text(encoding='utf-8'))
        pg.sql(EXTRA + funktion('20261119_la_4_kann_schon_fluege.sql', 'create or replace function schule.karte_wdh_in(') + '\n')
        # streng: Kind 1 10/A erste Antwort später richtig; 10/B erste Antwort später falsch (1. Anlauf); Antworten zurückdatiert (kein Buchungsweg)
        pg.sql("insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, client_id) values "
               "(1, 101, true, 0, 1, now() - interval '30 days', 'a1'), (1, 111, false, 0, 1, now() - interval '30 days', 'b1'), (1, 112, true, 0, 1, now() - interval '29 days', 'b2');")
        pg.sql(LAGE)
        live = {f: text(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure({E.sq(f)});") for f in E.LIVE}
        assert live['schule.karte_wdh_ereignis()'] == E.LIVE['schule.karte_wdh_ereignis()'], 'Nachbau-Trigger = live'
        v = variante(live)
        # gebundene md5 (live) passen nicht zum Nachbau -> Abbruch
        assert 'nicht im geprüften Stand' in fehlerzeile(pg.paket((AUS / 'wdh_r1_einspielen.sql').read_text(encoding='utf-8'), 'ERROR:'))
        # übt gerade -> Abbruch
        pg.sql("insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, client_id) values (2, 201, true, 0, 1, now() - interval '2 minutes', 'jetzt');")
        assert 'übt gerade' in fehlerzeile(pg.paket(v['wdh_r1_einspielen.sql'], 'ERROR:'))
        pg.sql("update schule.versuch set am = now() - interval '1 day' where client_id = 'jetzt';")
        vorher = zustand(pg)
        sterne0 = text(pg, "select coalesce(sum(menge), 0) from schule.sterne;")
        # Schreib-Rennen (Gegenprüfung 1452) a) zweite Verbindung hält EINE Kartenzeile gesperrt -> sauberer Abbruch nach lock_timeout, nichts geändert, Sicherungstabelle nicht angelegt
        b = blocker(pg, "update schule.karte_stand set wdh_stufe = wdh_stufe where lernender_id = 2 and einheit_id = 12 and lernziel = 'Q';", 6)
        t0 = time.time()
        o = fehlerzeile(pg.paket(v['wdh_r1_einspielen.sql'], 'ERROR:'))
        dt = time.time() - t0
        b.wait()
        assert 'Sperrkonflikt' in o and 2.5 < dt < 5.5, (o, dt)
        assert zustand(pg) == vorher and text(pg, "select coalesce(sum(menge), 0) from schule.sterne;") == sterne0
        assert text(pg, "select to_regclass('schule.wdh_rueckwirkung_sicherung') is null;") == 't', 'Abbruch rollt auch die Sicherungstabelle zurück'
        # a2) dasselbe mit gesperrter Rundensperre eines Kindes (Runde startet gerade)
        b = blocker(pg, "select schule.wdh_runde_sperre(2);", 6)
        o = fehlerzeile(pg.paket(v['wdh_r1_einspielen.sql'], 'ERROR:')); b.wait()
        assert 'Sperrkonflikt' in o and zustand(pg) == vorher, o
        # b) zweite Verbindung bucht VOR der Sperre (Karte gesperrt, committet während das Paket wartet): Probe rechnet mit dem neuen Stand (1/10/A Stufe 2 -> 3: nur noch 1 erlassen)
        b = blocker(pg, "update schule.karte_stand set wdh_stufe = 3 where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';", 2)
        o = fehlerzeile(pg.paket(v['wdh_r1_probe.sql'], 'ERROR:')); b.wait()
        assert 'WDH-R1 PROBELAUF bestanden' in o and 'K1 A5/6 B0/0 St60 1>2:1,2>3:1,2>4:1,3>4:2 fäl' in o, o
        pg.sql("update schule.karte_stand set wdh_stufe = 2 where lernender_id = 1 and einheit_id = 10 and lernziel = 'A';")
        assert zustand(pg) == vorher, 'Stand für die weiteren Tests wiederhergestellt'
        print('Schreib-Rennen bestanden: gesperrte Karte -> Abbruch ohne Änderung (%.1f s), gesperrte Rundensperre -> Abbruch, Buchung vor der Sperre -> Paket rechnet mit neuem Stand' % dt)
        # Probe
        o = fehlerzeile(pg.paket(v['wdh_r1_probe.sql'], 'ERROR:'))
        assert 'WDH-R1 PROBELAUF bestanden' in o, o
        assert 'K1 gr A5/7 B0/0 | st A1/2 B0/0' in o and 'K2 gr A2/3 B5/10 | st A1/2 B5/10' in o, o   # Kandidaten vor den Ausschlüssen (Runde, ohne wdh_ab)
        assert 'K1 A5/7 B0/0 St70 1>2:1,2>3:1,2>4:2,3>4:1 fäl' in o and 'K2 A1/2 B4/8 St20 0>2:2,1>3:2,2>4:1 fäl' in o and 'in(1-5/6-10/11-20/>20)' in o, o
        assert all(int(a) >= int(b) for a, b in re.findall(r'fäl(\d+)>(\d+)', o)), 'nie mehr fällig'
        assert zustand(pg) == vorher and text(pg, "select coalesce(sum(menge), 0) from schule.sterne;") == sterne0, 'Probe zurückgerollt'
        print('Probe bestanden und zurückgerollt:', o[o.index('WDH-R1'):][:400])
        # Einspielen
        out = pg.paket(v['wdh_r1_einspielen.sql'])
        assert 'WDH-R1 10 Etappen, 90 Sterne' in out, out[-600:]
        assert 'ohne_wdh_ab:2/11/Y' in out and 'in_runde:2/12/P' in out and 'obergrenze:1/12/R' in out and 'in_runde:1/12/S' not in out, out[-600:]   # S: Runde geschlossen -> verarbeitet
        z = zustand(pg)
        erwartet = {(1, 10, 'A'): (4, 2), (1, 10, 'B'): (2, 1), (1, 11, 'Y'): (4, 1), (1, 12, 'P'): (3, 2), (1, 12, 'S'): (4, 2),
                    (2, 10, 'A'): (2, 2), (2, 10, 'B'): (4, 2), (2, 10, 'C'): (3, 2), (2, 11, 'X'): (3, 2), (2, 12, 'Q'): (2, 2)}
        A = (1, 3, 7, 14, 30)
        for k, (st, sp) in erwartet.items():
            v0, z1 = vorher[k], z[k]
            diff = A[st] - A[v0['stufe']]
            assert (z1['stufe'], z1['sprung']) == (st, sp) and z1['erlass']['weg'] == 'rueckwirkung' and not z1['faellig'], (k, z1)
            if v0['faellig']:   # war fällig: wartet ab jetzt die Differenz
                assert z1['ab'] > v0['ab'] and (z1['lt'] == diff or (v0['lt'] is None and z1['lt'] is None)), (k, v0, z1)
            else:               # bisheriger Punkt + Differenz, wdh_ab bleibt
                assert z1['ab'] == v0['ab'] and z1['lt'] == (None if v0['lt'] is None else v0['lt'] + diff) and abs(z1['fa'] - v0['fa'] - diff * 86400) < 1, (k, v0, z1)
        assert vorher[(2, 12, 'Q')]['faellig'] is False and z[(2, 12, 'Q')]['lt'] == 18, z[(2, 12, 'Q')]   # gestaffelt: 12 + (7 − 1)
        assert vorher[(1, 10, 'B')]['lt'] is None and z[(1, 10, 'B')]['lt'] is None, 'Altweg bleibt Altweg'
        assert any(vorher[k]['faellig'] for k in erwartet), 'mindestens eine vorher fällige Etappe im Test'
        for k in ((1, 10, 'C'), (1, 11, 'X'), (1, 12, 'R'), (1, 12, 'Q'), (2, 11, 'Y'), (2, 12, 'P'), (3, 10, 'A')):
            assert z[k] == vorher[k], k
        assert z[(2, 10, 'A')]['erlass']['art'] == 'gesetzt' and z[(2, 10, 'A')]['erlass']['sterne'] == 0 and z[(1, 10, 'A')]['erlass']['sterne'] == 20
        assert z[(2, 10, 'B')]['erlass']['vorher'] == {'vor_wd6': True}
        # Sterne nur A: 1/10A 20, 1/10B 10, 1/11Y 10, 1/12P 10 (direkt, sprung 1 -> 1 erlassen), 1/12S 20 (geschlossene Runde: nicht übersprungen), 2/11X 20 = 90; B ohne Sterne
        assert text(pg, "select string_agg(lernender_id || ':' || menge, ',' order by lernender_id, bezug) from schule.sterne where bezug like 'wdh_r1:%';") \
            == '1:20,1:10,1:10,1:10,1:20,2:20'
        assert text(pg, "select count(*) from schule.abgelegt;") == '0'
        # nie früher fällig: keine Etappe nachher fällig, die vorher nicht fällig war
        assert not [k for k in z if z[k]['faellig'] and not vorher[k]['faellig']]
        # Zweitlauf
        assert 'WDH-R1 0 Etappen, 0 Sterne (schon gelaufen oder nichts zu tun)' in pg.paket(v['wdh_r1_einspielen.sql'])
        print('Einspielen bestanden: direkt/sauber/sprung/Obergrenze 4, gesetzte ohne Sterne, sturm/ohne Art/Stufe 0/ohne wdh_ab/in Runde/Testkind unverändert, '
              'Fälligkeit nie früher (gestaffelt 12 -> 18, schon fällige warten die Differenz ab jetzt, Altweg verschoben), nichts abgelegt; Zweitlauf nichts')
        # Weiterverwendung des Vermerks nach R1 (Gegenprüfung 1452, Punkt 3): echte Buchungen über versuch -> karte_buchen -> Trigger karte_wdh_ereignis; alles wird zurückgerollt
        o = pg.sql(FORTSETZUNG, 'FORTSETZUNG OK')
        print('Fortsetzung bestanden:', fehlerzeile(o)[-260:])
        # Rücknahme: eine Etappe seither verändert -> bleibt; übrige zurück, Sterne gegengebucht
        pg.sql("update schule.karte_stand set wdh_stufe = 1 where lernender_id = 1 and einheit_id = 10 and lernziel = 'B';")
        b = blocker(pg, "update schule.karte_stand set wdh_stufe = wdh_stufe where lernender_id = 2 and einheit_id = 12 and lernziel = 'Q';", 5)
        assert 'Sperrkonflikt' in fehlerzeile(pg.paket(v['wdh_r1_ruecknahme.sql'], 'ERROR:')); b.wait()
        assert text(pg, "select count(*) from schule.wdh_rueckwirkung_sicherung where zurueck_am is not null;") == '0', 'Rücknahme-Abbruch ändert nichts'
        out = pg.paket(v['wdh_r1_ruecknahme.sql'])
        assert 'WDH-R1 RÜCKNAHME 9 Etappen zurückgesetzt' in out and '1 seither verändert und belassen: 1/10/B' in out, out[-400:]
        z2 = zustand(pg)
        for k in erwartet:
            if k != (1, 10, 'B'):
                assert {x: z2[k][x] for x in ('stufe', 'sprung', 'lt', 'erlass', 'ab', 'fa')} == {x: vorher[k][x] for x in ('stufe', 'sprung', 'lt', 'erlass', 'ab', 'fa')}, k
        summe = text(pg, "select coalesce(sum(menge), 0) from schule.sterne where bezug like 'wdh_r1%';")
        assert summe == text(pg, "select coalesce(sum(sterne_menge), 0) from schule.wdh_rueckwirkung_sicherung where zurueck_am is null;"), summe
        assert 'WDH-R1 RÜCKNAHME 0 Etappen zurückgesetzt' in pg.paket(v['wdh_r1_ruecknahme.sql'])
        print('Rücknahme bestanden: nur unveränderte Etappen zurück, veränderte gemeldet, Sterne gegengebucht; Zweitlauf nichts')
    finally:
        pg.ende()


if __name__ == '__main__':
    teil1()
    teil2()
    print('OK')
