"""Test für VTEST-S2 (Verstehen nur mit Kennzeichen): tools/tests/vtest_s2_einspielen.py, Migration 20261214_vtest_s2_verstehen_kennzeichen.sql,
Pakete tools/tests/aus/vtest_s2_*.sql.

Teil 1 (immer): Pakete und Migration auf dem Stand, Migration = Einspiel-Datei, neuer Text = alter Text + genau eine Einfügung, Übungs-Zweig unverändert,
  kein DROP/DELETE/BEGIN/COMMIT, keine Schlüssel.
Teil 2 (nur mit lokalem Postgres; NACHBAU tools/tests/vtest_s_nachbau.py + VTEST-S-Paket + erfundene Daten aus vtest_s_test.py – NICHT die echte Datenbank):
  ohne TYP1: Probelauf meldet 0 Abweichungen; mit TYP1-artigen Denk-Arten an alten Test-/Korrektur-/Sicherungs-Aufgaben: vorher zählen sie als Verstehen
  und ändern die Korrektur-Auswahl, der Probelauf weist die Abweichung je Kind × Etappe aus (auch Testkind) und rollt zurück; Einspielen; danach ist die
  Menge der Verstehens-Aufgaben außerhalb der Übung genau die gekennzeichnete (V-Art, keine Schema-Aufgabe); Übung (karte_verstehen_*, etappen_stand)
  unverändert; zweiter Lauf ändert nichts; abweichender md5 -> Abbruch ohne Änderung.
Aufruf: python3 -I tools/tests/vtest_s2_test.py   (endet mit OK)
"""
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
sys.path.insert(0, str(WURZEL / 'tools'))
import regelbezug_sql_test as T  # noqa: E402
import vtest_s2_einspielen as E  # noqa: E402
import vtest_s_nachbau as NB  # noqa: E402
import vtest_s_test as VT  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/vtest_s2_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'vtest_s2_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'vtest_s2_einspielen.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp
    assert 'PROBELAUF bestanden' in probe and 'PROBELAUF' not in einsp and 'VTEST-S2 eingespielt' in einsp and 'schon eingespielt, nichts geändert' in einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', code)
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b', code)
        assert code.strip().startswith('do $vs2$') and code.strip().endswith('end $vs2$;')
        assert "perform set_config('lock_timeout', '3s', true)" in code
    alt, neu = E.av_alt(), E.av_neu()
    assert E.md5(alt) == 'a15fa09d55d5577109cf4b28443bdd61' and neu.replace(E.EIN, '') == alt and neu.count('VTEST-S2') == 1
    assert "a.pool = 'uebung' or" in E.EIN, 'Übungs-Vorrat: alte Regel unverändert'
    assert E.md5(alt) in einsp and E.md5(neu) in einsp and E.md5(neu) in probe
    assert not re.search(r'(?i)(eyJ[a-z0-9]{20}|sk-[a-z0-9]{20}|service_role)', einsp + probe)
    print(f'Teil 1 bestanden: Pakete auf dem Stand, aufgabe_verstehen {E.md5(alt)} -> {E.md5(neu)} (eine Einfügung)')
    return probe, einsp


def w(pg, sql):
    return VT.wert(pg, sql)


def av_md5(pg):
    return w(pg, "select md5(prosrc) from pg_proc where oid = 'schule.aufgabe_verstehen(schule.aufgabe)'::regprocedure;")


V_SOLL = ("select coalesce(string_agg(a.id::text, ',' order by a.id), '') from schule.aufgabe a join schule.aufgabe_vtest k on k.aufgabe_id = a.id "
          "where a.pool <> 'uebung' and not k.schema and a.form is distinct from 'lueckenweg' and (a.typ in ('begruenden','fehler','darstellung','parameter','umkehr',"
          "'rueckwaerts','transfer') or a.form in ('fehler_detektiv','verfahren_waehlen','zwei_wege','bruecke','umkehren','viele_antworten'));")
V_IST = "select coalesce(string_agg(a.id::text, ',' order by a.id), '') from schule.aufgabe a where a.pool <> 'uebung' and schule.aufgabe_verstehen(a);"
UEBUNG = ("select string_agg(x, ';' order by x) from (select l.id || ':' || u.lz || ':' || schule.karte_verstehen_noetig(u.e, u.lz)::text || ':' "
          "|| coalesce(schule.karte_verstehen_ok(k)::text, '-') || ':' || (schule.etappen_stand(l.id, u.e)->u.lz)::text x "
          "from schule.lernender l cross join (select distinct einheit_id e, variante_gruppe lz from schule.aufgabe where pool = 'uebung') u "
          "left join schule.karte_stand k on k.lernender_id = l.id and k.einheit_id = u.e and k.lernziel = u.lz) q;")


def korrektur(pg, l):
    return VT.ids(VT.lauf(pg, ('', VT.start(l, 1, 'korrektur'))))


def teil2(probe, einsp):
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(bindir)
    try:
        pg.sql(NB.sql() + VT.DATEN)
        pg.paket((AUS / 'vtest_s_einspielen.sql').read_text(encoding='utf-8'))
        pg.sql(VT.NEU_SQL)
        assert av_md5(pg) == E.AV_ALT_MD5
        # heute (ohne TYP1): keine alte Aufgabe außerhalb der Übung ist Verstehen -> Probelauf ohne Abweichung
        assert w(pg, V_IST) == w(pg, V_SOLL), (w(pg, V_IST), w(pg, V_SOLL))
        out = pg.paket(probe, 'VTEST-S2 PROBELAUF bestanden')
        assert '"auswahl_abweichungen_alle": 0' in out and 'Aufgaben: {}' in out, out[-1500:]
        assert av_md5(pg) == E.AV_ALT_MD5
        print('ohne TYP1: Probelauf bestanden, 0 Abweichungen (Aufgaben und Auswahl), nichts eingespielt')
        # Schalter 1, Flugtest von Kind 1 und Testkind 3 (101, 102 falsch), Korrektur 203 schon gesehen; dann TYP1-artige Denk-Arten an alten Aufgaben
        vor = VT.regeln(t=1, l=1)
        for l in (1, 3):
            vor += VT.sitzung(l, 'blocktest', [101, 102, 104, 105], 5, richtig=[104], falsch=[101, 102]) + VT.stand(l, VT.ALLE_FEHLER)
            vor += f"insert into schule.versuch (lernender_id, aufgabe_id, client_id, richtig, hilfe, anlauf, am) values ({l}, 203, 'g{l}', true, 0, 1, now() - interval '3 days');\n"
        pg.sql(vor)
        ohne = {l: korrektur(pg, l) for l in (1, 3)}
        u0 = w(pg, UEBUNG)
        pg.sql("update schule.aufgabe set typ = 'umkehr' where id in (101, 202); update schule.aufgabe set typ = 'darstellung' where id in (401, 213);")
        assert w(pg, V_IST) != w(pg, V_SOLL), 'vorher: alte Aufgaben mit Denk-Art zählen als Verstehen'
        mit = {l: korrektur(pg, l) for l in (1, 3)}
        assert ohne[1] == ohne[3] and mit[1] == mit[3] and ohne[1][0] == 201 and mit[1][0] == 202, (ohne, mit)   # Etappe A: alte „Verstehen“-Korrektur 202
        assert w(pg, UEBUNG) == u0
        out = pg.paket(probe, 'VTEST-S2 PROBELAUF bestanden')
        assert '"etappe": "1:1:A"' in out and '"etappe": "3:1:A"' in out and '"auswahl_abweichungen_alle": 2, "schalter_verstehen_test_an": 1, "nicht_gekennzeichnet_vorher": 4, "auswahl_abweichungen_testkinder": 1' in out, out[-2500:]
        assert '"korrektur": {"neu_verstehen": [], "nicht_mehr_verstehen": [202, 213]}' in out and '"test": {"neu_verstehen": [], "nicht_mehr_verstehen": [101]}' in out \
            and '"sicherung": {"neu_verstehen": [], "nicht_mehr_verstehen": [401]}' in out, out[-2500:]
        assert av_md5(pg) == E.AV_ALT_MD5 and mit[1] == korrektur(pg, 1)
        print(f'mit TYP1-Arten: Korrektur Etappe A vorher {mit[1][0]} (alte „Verstehen“-Aufgabe), Probelauf weist 1:1:A und 3:1:A aus und die Aufgaben 101, 202, 213, 401; rollt zurück')
        out = pg.paket(einsp)
        assert 'VTEST-S2 eingespielt' in out and av_md5(pg) == E.md5(E.av_neu()), out[-800:]
        assert w(pg, V_IST) == w(pg, V_SOLL) and w(pg, V_IST), 'nachher: Verstehen außerhalb der Übung = genau die gekennzeichneten V-Aufgaben'
        assert 215 not in map(int, w(pg, V_IST).split(',')), 'Schema-Aufgabe bleibt Rechnen'
        nach = {l: korrektur(pg, l) for l in (1, 3)}
        assert nach == ohne, (nach, ohne)
        assert w(pg, UEBUNG) == u0, 'Übung unverändert'
        acl = w(pg, "select coalesce(proacl::text, '') from pg_proc where oid = 'schule.aufgabe_verstehen(schule.aufgabe)'::regprocedure;")
        out = pg.sql(einsp)
        assert 'VTEST-S2 schon eingespielt, nichts geändert' in out
        assert av_md5(pg) == E.md5(E.av_neu()) and acl == w(pg, "select coalesce(proacl::text, '') from pg_proc where oid = 'schule.aufgabe_verstehen(schule.aufgabe)'::regprocedure;")
        pg.paket(probe, 'VTEST-S2 PROBELAUF bestanden')
        print('Einspielen: Verstehen außerhalb der Übung = gekennzeichnete V-Aufgaben, Korrektur wieder 201, Übung unverändert; zweiter Lauf ändert nichts')
        # abweichender Stand -> Abbruch ohne Änderung
        fremd = ("create or replace function schule.aufgabe_verstehen(a schule.aufgabe) returns boolean language sql stable set search_path to '' "
                 "as $function$ select false $function$;\n")
        for paket in (einsp, probe):
            out = pg.sql(fremd + f'do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;', 'VTEST-S2 ABBRUCH – nichts geändert')
            assert 'nicht den geprüften Stand' in VT.err(out)
        assert av_md5(pg) == E.md5(E.av_neu())
        print('abweichender md5: Abbruch ohne Änderung (Probe und Einspielen)')
    finally:
        pg.ende()


def main():
    probe, einsp = teil1()
    teil2(probe, einsp)
    print('OK')


if __name__ == '__main__':
    main()
