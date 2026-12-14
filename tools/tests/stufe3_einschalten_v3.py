"""STUFE3-EINSCHALTEN v3 – wie v2 (Schalter 0 -> 1, Textkorrektur der einen Katalogzeile), aber die Liste aufgabe_nicht_schwer wird nicht mehr auf 'genau 380 Zeilen' geprüft.
Grund: das Paket H3-T1 etappe (Etappe aufteilen) legt DREI weitere Zeilen an (Schlüssel H3T1:...), nach der Aktivierung hat die Tabelle 383 Zeilen.
Prüfung v3: (a) Basisbestand = alle Zeilen ohne Präfix H3T1: genau 380 und md5 über (aufgabe_id, schluessel, grund, quelle) = Wert der echten Datenbank (SELECT 13.12.2026);
(b) je nach Aktivierungszustand der Etappe aufteilen (eine freigegebene Aufgabe zu aufteilen in Einheit 9 da) EXAKT 0 oder genau die drei erwarteten H3T1-Zuordnungen (Schlüssel, Einheit 9, Platz 381/382/384);
jede unbekannte Zusatzzeile bricht ab. Alles Übrige ist die Fassung v2 (Bindungen, Weiche, Wirkungsprobe) unverändert; die Rücknahme stufe3_regel_zuruecksetzen_v2.sql prüft dynamisch und bleibt gültig.
Erzeugt: tools/tests/aus/stufe3_regel_einschalten_v3.sql und _v3_probe.sql.  Aufruf: python3 -I tools/tests/stufe3_einschalten_v3.py [--pruefen]
"""
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import stufe3_einschalten_v2 as V  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
BASIS = '380|425f55cdada4a0a91c99d9e5f82ee955'   # count + md5 der 380 Zweitdurchsicht-Zeilen, gelesen aus der echten Datenbank 13.12.2026
H3 = 'H3T1:bruch.brueche#381@9@381;H3T1:bruch.brueche#382@9@382;H3T1:bruch.brueche#384@9@384'
LIST = "schule.aufgabe_nicht_schwer n"
BASIS_SQL = "(select count(*) || '|' || md5(string_agg(n.aufgabe_id || n.schluessel || coalesce(n.grund, '') || n.quelle, ';' order by n.aufgabe_id)) from " + LIST + " where n.schluessel not like 'H3T1:%')"
H3_SQL = ("(select coalesce(string_agg(n.schluessel || '@' || a.einheit_id || '@' || a.reihenfolge, ';' order by a.reihenfolge), '') from " + LIST + " join schule.aufgabe a on a.id = n.aufgabe_id where n.schluessel like 'H3T1:%')")
AKTIV = "exists (select 1 from schule.aufgabe a where a.einheit_id = 9 and a.variante_gruppe = 'aufteilen' and a.freigegeben)"


def sql_v3(probe, n=None, basis=BASIS):
    s = V.sql_einschalten(probe, n)
    kopf, rest = s.split('do $s3e$', 1)
    kopf = (f"-- STUFE3-REGEL EINSCHALTEN v3 (Probe = dieselbe Datei mit v_probe := true): wie v2 (Schalter 0 -> 1), Liste = 380 Basiszeilen (md5) + 0 oder 3 H3T1-Zeilen. Erzeuger stufe3_einschalten_v3.py.\n"
            "-- Eine do-Anweisung = eine Transaktion; lock_timeout 3 s; kein DROP, kein DELETE. Rücknahme: stufe3_regel_zuruecksetzen_v2.sql.\n")
    alt = [l for l in rest.split('\n') if "Tabelle nicht mit" in l]
    assert len(alt) == 1, alt
    neu = (f"  if {BASIS_SQL} is distinct from '{basis}' then fehler := fehler || text 'Basis der Liste (380) nicht wie geprüft'; end if;\n"
           f"  if {H3_SQL} is distinct from (case when {AKTIV} then '{H3}' else '' end) then fehler := fehler || text 'H3T1-Zeilen nicht wie erwartet'; end if;")
    return kopf + 'do $s3e$' + rest.replace(alt[0], neu).replace('v_probe boolean :=', 'v_probe boolean :=', 1)


def dateien():
    return {AUS / 'stufe3_regel_einschalten_v3.sql': sql_v3(False), AUS / 'stufe3_regel_einschalten_v3_probe.sql': sql_v3(True)}


if __name__ == '__main__':
    d = dateien()
    if '--pruefen' in sys.argv:
        bad = [p.name for p, t in d.items() if not p.exists() or p.read_text(encoding='utf-8') != t]
        print('Dateien auf dem Stand' if not bad else f'ABWEICHEND: {bad}'); sys.exit(1 if bad else 0)
    import hashlib
    for p, t in d.items():
        p.write_text(t, encoding='utf-8'); print(p.name, len(t.encode('utf-8')), hashlib.md5(t.encode()).hexdigest())
