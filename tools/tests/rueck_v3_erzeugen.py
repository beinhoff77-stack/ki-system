"""Rücknahme-Fassungen v3 (Nacharbeit nach Gegenprüfung 1712; v2-Dateien und eingespielte Dateien bleiben unverändert):
  aus/einst_np_werte_ruecknahme_v3.sql  EINST-NP Teil A: fehlende Hülle (v_z NULL) bricht ab (coalesce + is distinct from); Sicherungsstand cockpit_nachpruefung_np0 und np_runde_ab werden per md5 geprüft;
                                        „nichts zu tun“ nur, wenn auch kein Auslöser gleichen Namens hängt.
  aus/np_runde_ruecknahme_v3.sql        NP-RUNDE: alle fünf *_np0-Funktionen werden vor jeder Änderung per md5 gegen die Originale verglichen (nicht nur Existenz); die drei neuen Funktionen per md5;
                                        Auslöser karte_np_takt MUSS fehlerfrei hängen (fehlender Auslöser = Abbruch statt stillschweigend weiter).
Aufruf: python3 -I tools/tests/rueck_v3_erzeugen.py [--pruefen]"""
import sys, hashlib
from pathlib import Path
AUS = Path(__file__).resolve().parent / 'aus'
def md5(t): return hashlib.md5(t.encode('utf-8')).hexdigest()
def ers(t, alt, neu):
    assert t.count(alt) == 1, alt[:80]; return t.replace(alt, neu)
TRG_N = "CREATE TRIGGER karte_np_takt BEFORE UPDATE ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.karte_np_takt()"
NP0_MD5 = '9bc59733d448a4bb0cc3428e1b1d7e43'; ABMD5 = '7fd4be9326e6524c2aa3fbae8d3d641c'
def a_v3():
    t = (AUS / 'einst_np_werte_ruecknahme_v2.sql').read_text(encoding='utf-8')
    t = ers(t, "-- EINST-NP Teil A RÜCKNAHME v2 (", "-- EINST-NP Teil A RÜCKNAHME v3 (NULL-sicher: fehlende Hülle = Abbruch, Sicherungsstand np0/np_runde_ab per md5; v2: ")
    t = ers(t, "v_z := (select case md5(p.prosrc)", "v_z := coalesce((select case md5(p.prosrc)")
    t = ers(t, "else 'fremd' end from pg_proc p where p.oid = to_regprocedure('schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])'));",
            "else 'fremd' end from pg_proc p where p.oid = to_regprocedure('schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])')), 'fehlt');")
    t = ers(t, "if v_z = 'alt' and to_regprocedure('schule.np_werte_festhalten()') is null then",
            "if v_z = 'alt' and to_regprocedure('schule.np_werte_festhalten()') is null and not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.cockpit_besprechung_etappe'::regclass and t.tgname = 'np_werte_festhalten') then")
    t = ers(t, "if v_z <> 'neu' or not exists", "if v_z is distinct from 'neu' or not exists")
    t = ers(t, "    raise exception 'EINST-NP A RÜCKNAHME ABBRUCH – nichts geändert: Zustand weder eingespielt noch wie vor dem Paket'; end if;\n",
            "    raise exception 'EINST-NP A RÜCKNAHME ABBRUCH – nichts geändert: Zustand weder eingespielt noch wie vor dem Paket (Hülle: %)', v_z; end if;\n"
            "  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.cockpit_nachpruefung_np0(bigint, bigint, text, timestamp with time zone, smallint, bigint[])')) is distinct from '" + NP0_MD5 + "'\n"
            "     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('schule.np_runde_ab()')) is distinct from '" + ABMD5 + "' then\n"
            "    raise exception 'EINST-NP A RÜCKNAHME ABBRUCH – nichts geändert: Sicherungsstand cockpit_nachpruefung_np0 oder np_runde_ab nicht wie von NP-RUNDE angelegt'; end if;\n")
    return t
NEUF = (('schule.np_runde_ergaenzen(bigint,date)', '2967d00e4e7f2c70f507f86b9d490ee0'), ('schule.np_runde_ab()', ABMD5), ('schule.karte_np_takt()', '408c8b09b380b065bcff5f9f4496bd1b'))
def n_v3():
    t = (AUS / 'np_runde_ruecknahme_v2.sql').read_text(encoding='utf-8')
    t = ers(t, "-- NP-RUNDE Rücknahme v2 (", "-- NP-RUNDE Rücknahme v3 (alle fünf *_np0-Funktionen und die drei neuen Funktionen werden vor jeder Änderung per md5 verglichen, Auslöser muss hängen; v2: ")
    t = ers(t, "declare r record; m text;", "declare r record; m text; m0 text;")
    t = ers(t, ", 'schule.versuch_buchen_np0(schule.versuch)'), ('schule.wdh_runde_holen(bigint,date)', 'ecd5becda7eac6ab4293d06b4dfd10ca', 'schule.wdh_runde_holen_np0(bigint,date)'",
            ", 'schule.versuch_buchen_np0(schule.versuch)', '0b40466274776ba2d99b2711a18b825f'), ('schule.wdh_runde_holen(bigint,date)', 'ecd5becda7eac6ab4293d06b4dfd10ca', 'schule.wdh_runde_holen_np0(bigint,date)', 'd094f6b69cc961bf885c41e6f7f73f52'")
    t = ers(t, "'schule.wdh_aufgabe_waehlen_np0(bigint,bigint,text,boolean)'),\n", "'schule.wdh_aufgabe_waehlen_np0(bigint,bigint,text,boolean)', '79812f106f135beece303734f68fe351'),\n")
    t = ers(t, "'schule.cockpit_np_karten_np0(bigint,bigint)'), ('schule.cockpit_nachpruefung(bigint,bigint,text,timestamptz,smallint,bigint[])', 'd4d8d985103b850c9d64efe22a39db78', 'schule.cockpit_nachpruefung_np0(bigint,bigint,text,timestamptz,smallint,bigint[])')) v(s, neu, np0) loop",
            "'schule.cockpit_np_karten_np0(bigint,bigint)', 'e8a21e173f87fe237e8e59d78d64bfbc'), ('schule.cockpit_nachpruefung(bigint,bigint,text,timestamptz,smallint,bigint[])', 'd4d8d985103b850c9d64efe22a39db78', 'schule.cockpit_nachpruefung_np0(bigint,bigint,text,timestamptz,smallint,bigint[])', '" + NP0_MD5 + "')) v(s, neu, np0, orig) loop")
    t = ers(t, "    if m is distinct from r.neu or to_regprocedure(r.np0) is null then z := z || r.s; end if;\n  end loop;\n",
            "    select md5(p.prosrc) into m0 from pg_proc p where p.oid = to_regprocedure(r.np0);\n"
            "    if m is distinct from r.neu then z := z || r.s; end if;\n"
            "    if m0 is distinct from r.orig then z := z || ('Sicherungsstand ' || r.np0); end if;   -- Hülle im NP-RUNDE-Stand UND Sicherungsstand (np0) exakt das Original\n  end loop;\n"
            "  for r in select * from (values " + ", ".join(f"('{s}', '{h}')" for s, h in NEUF) + ") v(s, h) loop\n"
            "    select md5(p.prosrc) into m from pg_proc p where p.oid = to_regprocedure(r.s);\n"
            "    if m is distinct from r.h then z := z || r.s; end if;\n  end loop;\n")
    t = ers(t, "  if exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and t.tgname = 'karte_np_takt' and (t.tgenabled <> 'O' or t.tgisinternal or t.tgfoid is distinct from to_regprocedure('schule.karte_np_takt()') or pg_get_triggerdef(t.oid) <> '" + TRG_N + "')) then\n",
            "  if not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.karte_stand'::regclass and t.tgname = 'karte_np_takt' and t.tgenabled = 'O' and not t.tgisinternal and t.tgfoid = to_regprocedure('schule.karte_np_takt()') and pg_get_triggerdef(t.oid) = '" + TRG_N + "') then\n")
    t = ers(t, "Auslöser karte_np_takt hängt nicht richtig (nicht wie von NP-RUNDE angelegt)", "Auslöser karte_np_takt hängt nicht richtig (fehlt oder nicht wie von NP-RUNDE angelegt)")
    return t
def dateien(): return {AUS / 'einst_np_werte_ruecknahme_v3.sql': a_v3(), AUS / 'np_runde_ruecknahme_v3.sql': n_v3()}
def main():
    falsch = 0
    for p, t in dateien().items():
        if '--pruefen' in sys.argv:
            if not p.exists() or p.read_text(encoding='utf-8') != t: print('nicht auf dem Stand', p, file=sys.stderr); falsch += 1
        else: p.write_text(t, encoding='utf-8'); print(p.name, len(t.encode()), md5(t))
    return 1 if falsch else 0
if __name__ == '__main__': sys.exit(main())
