"""EINST-ERLASS Rücknahme v2 (neue Datei, die alte einst_erlass_ruecknahme.sql bleibt unverändert liegen).
Unterschied zur alten Datei: die Selbstprüfung zählt RELATIV (Zeilenzahl nachher = vorher, schreibbar nachher = vorher - 2) statt starr 66 und 17, und hat dazu eine Rest-md5 über alle Funktionstexte
und alle Trigger-Definitionen in schule (vorher = nachher), wie EINST-WDH2 Fassung 3. Damit läuft die Rücknahme in jeder Lage (auch mit EINST-WDH2/-NP oder späteren Katalogzeilen).
Aufruf: python3 -I tools/tests/einst_erlass_ruecknahme_v2.py [--pruefen]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import einst_erlass_einspielen as E
AUSDATEI = E.AUS / 'einst_erlass_ruecknahme_v2.sql'
REST = ("select md5(coalesce((select string_agg(p.oid::regprocedure::text || md5(p.prosrc), '|' order by p.oid::regprocedure::text collate \"C\") from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace)), '') || '#' || "
        "coalesce((select string_agg(t.tgrelid::regclass::text || pg_get_triggerdef(t.oid) || t.tgenabled::text, '|' order by t.tgrelid::regclass::text, t.tgname) from pg_trigger t where not t.tgisinternal and t.tgrelid::regclass::text like 'schule.%'), ''))")
def ersetzen(t, alt, neu):
    assert t.count(alt) == 1, alt[:60]; return t.replace(alt, neu)
def text():
    t = E.ruecknahme()
    t = ersetzen(t, "-- EINST-ERLASS RÜCKNAHME – ", "-- EINST-ERLASS RÜCKNAHME v2 (relative Zählung, läuft in jeder Lage; ersetzt einst_erlass_ruecknahme.sql, die alte Datei bleibt unverändert) – ")
    t = ersetzen(t, "-- Abbruch „nichts geändert“:", "-- Selbstprüfung relativ: Zeilenzahl vorher = nachher, schreibbar nachher = vorher - 2, Rest-md5 aller Funktionen und Trigger in schule gleich. Abbruch „nichts geändert“:")
    t = ersetzen(t, "v_z1 text; v_a1 text; v_b1 text;", "v_z1 text; v_a1 text; v_b1 text; v_n0 int; v_s0 int; v_f0 text;")
    t = ersetzen(t, "  v_rev := array(", "  v_n0 := (select count(*) from schule.regel_katalog); v_s0 := (select count(*) from schule.regel_katalog where schreibbar); execute '" + REST.replace("'", "''") + "' into v_f0;\n  v_rev := array(")
    alt = "or (select count(*) from schule.regel_katalog where schreibbar) <> 17 or (select count(*) from schule.regel_katalog) <> 66 then"
    neu = "or (select count(*) from schule.regel_katalog) <> v_n0 or (select count(*) from schule.regel_katalog where schreibbar) <> v_s0 - 2\n     or (select x.f from (select md5(coalesce((select string_agg(p.oid::regprocedure::text || md5(p.prosrc), '|' order by p.oid::regprocedure::text collate \"C\") from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace)), '') || '#' || coalesce((select string_agg(t.tgrelid::regclass::text || pg_get_triggerdef(t.oid) || t.tgenabled::text, '|' order by t.tgrelid::regclass::text, t.tgname) from pg_trigger t where not t.tgisinternal and t.tgrelid::regclass::text like 'schule.%'), '')) f) x) is distinct from v_f0 then"
    t = ersetzen(t, alt, neu)
    t = ersetzen(t, "Selbstprüfung (Zeilen wie live, Revision, andere Zeilen, schule.regel, 17 schreibbar) nicht bestanden", "Selbstprüfung (Zeilen wie live, Revision, andere Zeilen, schule.regel, Zeilenzahl, schreibbar - 2, Funktionen und Trigger) nicht bestanden")
    t = ersetzen(t, "schreibbar 17; Werte in schule.regel unverändert'", "schreibbar % (vorher %); Werte in schule.regel unverändert', (select count(*) from schule.regel_katalog where schreibbar), v_s0")
    return t
def main():
    t = text()
    if '--pruefen' in sys.argv:
        return 0 if AUSDATEI.exists() and AUSDATEI.read_text(encoding='utf-8') == t else 1
    AUSDATEI.write_text(t, encoding='utf-8'); print(AUSDATEI, len(t.encode()), E.md5(t)); return 0
if __name__ == '__main__': sys.exit(main())
