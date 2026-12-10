"""Rücknahme-Fassungen v2 (neue Dateien; die eingespielten/ausgelieferten Dateien bleiben unverändert liegen):
  aus/einst_np_werte_ruecknahme_v2.sql  EINST-NP Teil A: Auslöser np_werte_festhalten wird mit pg_get_triggerdef (volle Definition) statt nur tgtype = 23 geprüft (fängt WHEN, UPDATE OF, Argumente).
  aus/np_runde_ruecknahme_v2.sql        NP-RUNDE: (1) Auslöser karte_np_takt wird vor dem Löschen mit pg_get_triggerdef geprüft (fremder Auslöser gleichen Namens: Abbruch);
                                        (2) Zweitlauf: bereits zurückgenommen -> „nichts zu tun“ statt Abbruch.
Aufruf: python3 -I tools/tests/rueck_v2_erzeugen.py [--pruefen]"""
import sys, hashlib
from pathlib import Path
AUS = Path(__file__).resolve().parent / 'aus'
def md5(t): return hashlib.md5(t.encode('utf-8')).hexdigest()
def ers(t, alt, neu):
    assert t.count(alt) == 1, alt[:70]; return t.replace(alt, neu)
TRG_A = "CREATE TRIGGER np_werte_festhalten BEFORE INSERT OR UPDATE ON schule.cockpit_besprechung_etappe FOR EACH ROW EXECUTE FUNCTION schule.np_werte_festhalten()"
TRG_N = "CREATE TRIGGER karte_np_takt BEFORE UPDATE ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.karte_np_takt()"
def a_v2():
    t = (AUS / 'einst_np_werte_ruecknahme.sql').read_text(encoding='utf-8')
    t = ers(t, "-- EINST-NP Teil A RÜCKNAHME – ", "-- EINST-NP Teil A RÜCKNAHME v2 (Auslöser mit voller Definition geprüft: pg_get_triggerdef statt tgtype = 23; sonst wie die erste Fassung) – ")
    return ers(t, "and t.tgtype = 23)", "and pg_get_triggerdef(t.oid) = '" + TRG_A + "')")
def n_v2():
    t = (AUS / 'np_runde_ruecknahme.sql').read_text(encoding='utf-8')
    t = ers(t, "-- NP-RUNDE Rücknahme: ", "-- NP-RUNDE Rücknahme v2 (Auslöser karte_np_takt wird mit pg_get_triggerdef geprüft; Zweitlauf: nichts zu tun; sonst wie die erste Fassung): ")
    nichts = ("  if to_regprocedure('schule.np_runde_ergaenzen(bigint,date)') is null and to_regprocedure('schule.np_runde_ab()') is null and to_regprocedure('schule.karte_np_takt()') is null and to_regprocedure('schule.versuch_buchen_np0(schule.versuch)') is null\n"
              "     and not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and t.tgname = 'karte_np_takt')\n"
              "     and (select count(*) from (values ('schule.versuch_buchen(schule.versuch)', '0b40466274776ba2d99b2711a18b825f'), ('schule.wdh_runde_holen(bigint,date)', 'd094f6b69cc961bf885c41e6f7f73f52'), ('schule.wdh_aufgabe_waehlen(bigint,bigint,text,boolean)', '79812f106f135beece303734f68fe351'),\n"
              "       ('schule.cockpit_np_karten(bigint,bigint)', 'e8a21e173f87fe237e8e59d78d64bfbc'), ('schule.cockpit_nachpruefung(bigint,bigint,text,timestamptz,smallint,bigint[])', '9bc59733d448a4bb0cc3428e1b1d7e43')) o(s, m)\n"
              "       where (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(o.s)) = o.m) = 5 then raise notice 'NP-RUNDE Rücknahme: nichts zu tun (schon zurückgenommen)'; return; end if;\n")
    t = ers(t, "  for r in select * from (values ('schule.versuch_buchen(schule.versuch)'", nichts + "  for r in select * from (values ('schule.versuch_buchen(schule.versuch)'")
    trig = ("  if exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and t.tgname = 'karte_np_takt' and (t.tgenabled <> 'O' or t.tgisinternal or t.tgfoid is distinct from to_regprocedure('schule.karte_np_takt()') or pg_get_triggerdef(t.oid) <> '" + TRG_N + "')) then\n"
            "    raise exception 'NP-RUNDE RÜCKNAHME ABBRUCH – nichts geändert: Auslöser karte_np_takt hängt nicht richtig (nicht wie von NP-RUNDE angelegt)'; end if;\n")
    return ers(t, "  drop trigger if exists karte_np_takt on schule.karte_stand;\n", trig + "  drop trigger if exists karte_np_takt on schule.karte_stand;\n")
def dateien(): return {AUS / 'einst_np_werte_ruecknahme_v2.sql': a_v2(), AUS / 'np_runde_ruecknahme_v2.sql': n_v2()}
def main():
    falsch = 0
    for p, t in dateien().items():
        if '--pruefen' in sys.argv:
            if not p.exists() or p.read_text(encoding='utf-8') != t: print('nicht auf dem Stand', p, file=sys.stderr); falsch += 1
        else: p.write_text(t, encoding='utf-8'); print(p.name, len(t.encode()), md5(t))
    return 1 if falsch else 0
if __name__ == '__main__': sys.exit(main())
