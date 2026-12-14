"""Tests STUFE3-EINSCHALTEN v3 (Liste = Basisbestand + 0 oder 3 H3T1-Zeilen). Baut auf dem Nachbau der v2-Tests auf (stufe3_einschalten_v2_test.bauen).
Aufruf: python3 -I tools/tests/stufe3_einschalten_v3_test.py"""
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import stufe3_einschalten_v2_test as T  # noqa: E402
import stufe3_einschalten_v3 as V3  # noqa: E402

ok, S = T.ok, T.S
H3_ROWS = "insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, grund, quelle) select a.id, 'H3T1:bruch.brueche#' || a.reihenfolge, 'g', 'q' from schule.aufgabe a where a.einheit_id = 9 and a.reihenfolge in (381, 382, 384);"
ETAPPE = ("insert into schule.thema (id, schluessel, kurz) values (902, 't.zwei', 'k'); insert into schule.einheit (id, thema_id, status, inhalt) values (9, 902, 'freigegeben', '{}'::jsonb);"
          " insert into schule.aufgabe (id, einheit_id, variante_gruppe, pool, freigegeben, stufe, zaehlt, typ, antworttyp, frage, reihenfolge) values "
          "(9101, 9, 'aufteilen', 'uebung', true, 3, true, 'fehler', 'zahl', '{\"text\": \"x\"}', 381), (9102, 9, 'aufteilen', 'uebung', true, 3, true, 'begruenden', 'zahl', '{\"text\": \"x\"}', 382), "
          "(9103, 9, 'aufteilen', 'uebung', true, 3, true, 'transfer', 'zahl', '{\"text\": \"x\"}', 384), (9104, 9, 'aufteilen', 'uebung', true, 3, true, 'rueckwaerts', 'zahl', '{\"text\": \"x\"}', 49);")


def main():
    # Dateien
    p, e = (V3.AUS / 'stufe3_regel_einschalten_v3_probe.sql'), (V3.AUS / 'stufe3_regel_einschalten_v3.sql')
    a, b = p.read_text(encoding='utf-8'), e.read_text(encoding='utf-8')
    ok('t1', all(x.read_text(encoding='utf-8') == t for x, t in V3.dateien().items()), 'Dateien nicht auf dem Stand des Erzeugers')
    ok('t1', len(a.encode()) < 20000 and len(b.encode()) < 20000 and len(re.findall(r'(?m)^do \$', b)) == 1, 'Größe/eine do-Anweisung')
    d = [(x, y) for x, y in zip(a.splitlines(), b.splitlines()) if x != y]
    ok('t1', len(a.splitlines()) == len(b.splitlines()) and len(d) == 1 and 'v_probe boolean := true' in d[0][0], 'Probe/Einspielen nur v_probe verschieden')
    ok('t1', '380' in b and V3.BASIS in b and 'H3T1' in b and ' is distinct from 380' not in b, 'feste 380-Prüfung ersetzt')
    pg = T.bauen()
    try:
        basis = S(pg, "select count(*) || '|' || md5(string_agg(n.aufgabe_id || n.schluessel || coalesce(n.grund, '') || n.quelle, ';' order by n.aufgabe_id)) from schule.aufgabe_nicht_schwer n where n.schluessel not like 'H3T1:%'")
        ein, einp = V3.sql_v3(False, 4, basis), V3.sql_v3(True, 4, basis)
        zur = T.lies('stufe3_regel_zuruecksetzen_v2.sql')
        ok('t2', basis.startswith('4|'), 'Testliste 4 Zeilen')
        # 1. Probe ändert nichts, Einschalten ohne Etappe
        s0 = S(pg, T.SNAP)
        pg.sql(einp, erwartet_fehler='PROBELAUF bestanden – ')
        ok('t2', S(pg, T.SNAP) == s0, 'Probe ändert nichts')
        # 2. Abbrüche (nichts geändert)
        T.szenario(pg, 'Zusatzzeile ohne Präfix', "insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, quelle) values (9002, 'X:fremd', 'q');", ein, 'Basis der Liste')
        T.szenario(pg, 'Basiszeile fehlt', 'delete from schule.aufgabe_nicht_schwer where aufgabe_id = 9004;', ein, 'Basis der Liste')
        T.szenario(pg, 'Basiszeile verändert (grund)', "update schule.aufgabe_nicht_schwer set grund = 'anders' where aufgabe_id = 9004;", ein, 'Basis der Liste')
        T.szenario(pg, 'Zusatzzeile mit Präfix, Etappe nicht aktiv', "insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, quelle) values (9002, 'H3T1:bruch.brueche#381', 'q');", ein, 'H3T1-Zeilen')
        # 3. Etappe aktiv: genau die drei Zeilen
        akt = ETAPPE
        T.szenario(pg, 'Etappe aktiv, keine H3T1-Zeilen', akt, ein, 'H3T1-Zeilen')
        T.szenario(pg, 'Etappe aktiv, nur 2 H3T1-Zeilen', akt + H3_ROWS + "delete from schule.aufgabe_nicht_schwer where schluessel = 'H3T1:bruch.brueche#384';", ein, 'H3T1-Zeilen')
        T.szenario(pg, 'Etappe aktiv, vierte H3T1-Zeile (Platz 49)', akt + H3_ROWS + "insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, quelle) values (9104, 'H3T1:bruch.brueche#49', 'q');", ein, 'H3T1-Zeilen')
        T.szenario(pg, 'Etappe aktiv, Schlüssel passt nicht zum Platz', akt + H3_ROWS + "update schule.aufgabe_nicht_schwer set schluessel = 'H3T1:bruch.brueche#382' where schluessel = 'H3T1:bruch.brueche#381';", ein, 'H3T1-Zeilen')
        T.szenario(pg, 'Etappe aktiv, Zeile an falscher Aufgabe (Platz 49 statt 381)', akt + H3_ROWS + "update schule.aufgabe_nicht_schwer set aufgabe_id = 9104 where schluessel = 'H3T1:bruch.brueche#381';", ein, 'H3T1-Zeilen')
        # 4. Etappe aktiv und korrekt: Einschalten läuft, Zweitlauf nichts, Rücknahme v2 dynamisch
        pg.sql(akt + H3_ROWS)
        n0 = S(pg, "select count(*) from schule.aufgabe_nicht_schwer")
        ok('t2', n0 == '7', 'Liste hat 4 + 3 Zeilen: ' + n0)
        out = pg.sql(ein)
        ok('t2', 'eingeschaltet; Schalter 1' in out and S(pg, "select wert::text from schule.regel where schluessel = 'stufe3_nicht_schwer_an'") == '1', 'Einschalten mit aktiver Etappe: ' + out[-300:])
        s1 = S(pg, T.SNAP)
        out = pg.sql(ein)
        ok('t2', 'schon eingeschaltet, nichts geändert' in out and S(pg, T.SNAP) == s1, 'Zweitlauf nichts')
        out = pg.sql(zur)
        ok('t2', S(pg, "select wert::text from schule.regel where schluessel = 'stufe3_nicht_schwer_an'") == '0', 'Rücknahme v2 (prüft dynamisch) mit 7 Zeilen: ' + out[-300:])
        out = pg.sql(ein)
        ok('t2', 'eingeschaltet; Schalter 1' in out, 'erneutes Einschalten nach Rücknahme (Kreis) mit 7 Zeilen')
        # 5. altes v2 würde mit 7 Zeilen abbrechen (Beleg für den Grund von v3)
        pg.sql(zur)
        out = pg.sql(V3.V.sql_einschalten(False, 4), erwartet_fehler='Tabelle nicht mit 4 Einträgen')
        print('Teil bestanden:', T.ZAHL)
    finally:
        pg.ende()


if __name__ == '__main__':
    main()
    print('OK')
