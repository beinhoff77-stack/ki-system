#!/usr/bin/env python3
"""Nachbau fuer die Wege-Tests der Tranche 3/4 (h3_luecken_t3_wege_test.py): die sechs Ziel-Einheiten (25, 60, 85, 307, 17, 33) im Vorzustand (h3_luecken_t3_nachbau.py, Inhalt/Staedte/Kann-Saetze echt)
plus die Funktionen der App. Aufbau in drei Schichten:
  1. Geruest und Funktionen wie im Echt-Nachbau der Tranche 2 (h3_luecken_t2_echt_nachbau.py, h3_luecken_t2_lesewege_nachbau.py: 150 echte Texte vom 16.12.2026),
  2. darueber die Texte aus tools/tests/h3_t3_live2 (pg_get_functiondef der echten Datenbank, reine Leseabfrage am 17.12.2026 abends; MANIFEST.json mit md5 und Zeichenzahl), die alles ersetzen, was sich seit
     dem 16.12. geaendert hat oder in Schicht 1 aus dem Repo statt aus der Datenbank stammte,
  3. Pruefung: Die Liste ECHT_SOLL (Name, Argumente, md5 und Laenge von pg_get_functiondef, gelesen am 17.12.2026) wird im Test gegen den Nachbau verglichen; jede Funktion des Nachbaus, die NICHT md5-gleich zur
     Datenbank ist, wird im Test namentlich ausgegeben (Abschnitt "nicht echt").
NICHT echt bleiben die TABELLEN (Gerueste, keine echten Daten), die Fuell-Aufgaben der alten Etappen und alle Kinder (erfunden). Keine echte Datenbank, keine Lerndaten.
Aufruf (nur zum Ansehen): python3 -I tools/tests/h3_luecken_t3_wege_nachbau.py > nachbau.sql"""
import hashlib
import json
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t3 as G  # noqa: E402
import h3_luecken_t3_nachbau as NB  # noqa: E402
import h3_luecken_t1_nachbau as N1  # noqa: E402
import h3_luecken_t2_echt_nachbau as B  # noqa: E402
import h3_luecken_t2_lesewege_nachbau as L  # noqa: E402

LIVE3 = W / 'tools/tests/h3_t3_live2'
LIVE4 = W / 'tools/tests/h3_t3_live3'   # Auflage 2243 D (18.12.2026): echte Texte der drei bisher ersetzten Funktionen, Zusatzflug-, Schuljahr- und Kind-S1-Funktionen
EIDS = [int(k) for k in G.FERTIG]


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def manifest():
    p = LIVE3 / 'MANIFEST.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


def texte3():
    o = []
    for m in manifest():
        s = (LIVE3 / m['datei']).read_text(encoding='utf-8')
        assert md5(s) == m['md5'] and len(s) == m['zeichen'], (m['datei'], md5(s), len(s))
        o.append(s.rstrip().rstrip(';') + ';')
    return o


def texte4():
    m = json.loads((LIVE4 / 'MANIFEST.json').read_text(encoding='utf-8'))['funktionen']; o = []
    for x in m:
        s = (LIVE4 / x['datei']).read_text(encoding='utf-8')
        assert md5(s) == x['md5'] and len(s) == x['zeichen'], (x['datei'], md5(s), len(s))
        o.append(s.rstrip().rstrip(';') + ';')
    return o


# Ausloeser der Zusatzfluege wie in der Datenbank (pg_get_triggerdef, SELECT 18.12.2026)
ZUSATZ4 = """
create trigger karte_zusatz_abschluss AFTER INSERT OR UPDATE OF sitzt, gesetzt_am ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.zusatz_landung_ausloesen();
create trigger route_zusatz_abschluss AFTER INSERT OR UPDATE OF art, status, ausgelassen, geaendert_von ON schule.route FOR EACH ROW EXECUTE FUNCTION schule.zusatz_route_ausloesen();
create trigger lernender_zusatz_abgleich AFTER UPDATE OF schulart, zweig ON schule.lernender FOR EACH ROW EXECUTE FUNCTION schule.zusatz_gruppe_ausloesen();
"""


def cols():
    """Spalten wie im Echt-Nachbau der Tranche 2, aber fuer die sechs Einheiten der Tranche 3/4 (Fuell-Aufgaben: Typen so, dass eine alte Etappe mit drei richtigen Antworten landen kann; je alter Etappe eine Korrektur-Aufgabe)"""
    c = B.COLS
    ids = ', '.join(str(x) for x in EIDS)
    assert c.count('in (67, 19)') == 2
    c = c.replace('in (67, 19)', f'in ({ids})')
    # h3_luecken_t3_nachbau legt je alter Etappe schon EINE Test-Aufgabe an (Reihenfolge 100 + i): hier nur die Korrektur-Aufgabe ergaenzen
    a = "(values ('test'), ('korrektur')) p(pool)"
    assert c.count(a) == 1
    return c.replace(a, "(values ('korrektur')) p(pool)")


ZUSATZ = r"""
-- Ausloeser der echten Datenbank, die dem Geruest der Tranche 2 fehlten (Definition wie pg_get_triggerdef, md5 im Test gegen die Datenbank geprueft)
create trigger versuch_dauer BEFORE INSERT OR UPDATE OF antwort ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.versuch_dauer_merken();
create trigger versuch_fehlbild BEFORE INSERT ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.versuch_fehlbild();
create trigger karte_np_takt BEFORE UPDATE ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.karte_np_takt();
create trigger expedition_lerntag_angebot AFTER INSERT ON schule.lerntag FOR EACH ROW EXECUTE FUNCTION schule.expedition_lerntag_ausloesen();
-- Kinderzeilen des einfachen Nachbaus entfernen (die Wege-Tests legen eigene Kinder an)
delete from schule.karte_stand; delete from schule.lernziel_stand; delete from schule.versuch; delete from schule.route; delete from schule.lernender;
"""


def basis_sql():
    return [N1.DDL + N1.AW + N1.FB_FUNKTIONEN + 'drop function schule.aufgabe_zaehlt(schule.aufgabe) cascade; drop function schule.wd_regel(text, integer) cascade;' + NB.echt_sql() + '\n' + NB.daten_sql(G.FERTIG),
            cols(), B.ROLLEN, B.sql_funktionen(), B.sql_trigger(), L.sql_texte(), L.DDL, 'set check_function_bodies = off;\n' + '\n'.join(texte3()) + '\nreset check_function_bodies;\n', ZUSATZ,
            'set check_function_bodies = off;\n' + '\n'.join(texte4()) + '\nreset check_function_bodies;\n' + ZUSATZ4]


if __name__ == '__main__':
    print('\n'.join(basis_sql()))
