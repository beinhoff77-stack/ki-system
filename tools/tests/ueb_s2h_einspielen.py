"""UEB-S2H – Härtung der bestehenden Leser des Überblicks: kein gespeicherter JSON-/Textwert (Zähler, Zeiten, Etappenliste, Regelwert, Klasse) löst mehr einen Fehler aus. Setzt UEB-S1/S2 (live) voraus.

Was (S2H): NEU drei kleine Hilfsfunktionen (schule.ueb_ganz, schule.ueb_zaehler_zahl, schule.ueb_zeit; nur lesend, werfen nie) und ERSETZT vier Funktionen, die NUR im Eltern-/Lehrer-Pfad laufen
  (ueb_s2_etappen, ueb_s2_schleifen, ueb_s1_r3, ueb_s1_wdh_tage; Aufrufgraph und Diff: inhalte/plan/ueb-s2h-kette.md). Bei gültigen Werten ist jede Antwort Byte für Byte wie vorher.
  Ein unzuverlässiger Zähler (zu groß, negativ, Bruch, Text, Boolean, Liste ...) macht NUR die Fragenzahl dieser Wiederholung zu „nicht gezählt“ (null); ein ungültiger Zeitpunkt gilt wie „nicht da“.
Was (S2K, VORBEREITET, NICHT FREIGEGEBEN): ERSETZT sechs Funktionen (reise_karte, rk_d_basis, nachbessern, etappen_alle, stufe_etappen, wd_regel) gegen unbrauchbare Handwerte in einheit.inhalt,
  thema.klasse_fest, schule.regel; NEU nur ueb_ganz. Betrifft die Kind-Ansicht und den zentralen Regelleser.
api.schule_reise_karte, ueb_s1_karte, ueb_s2_karte (auch mit UEB-S3) und alle schreibenden Funktionen bleiben in beiden Paketen unberührt. Rücknahme: stellt die Funktionen im bisherigen (live) Wortlaut wieder her
  (Hilfsfunktionen bleiben, kein DROP). Bindung: jede Funktion im Stand ALT (md5(prosrc) live) oder NEU, Hilfsfunktionen fehlen oder sind NEU; sonst Abbruch ohne Änderung. S2H, S2K und UEB-S3 sind voneinander
  unabhängig (beliebige Reihenfolge).

Erzeugt (je Paket): supabase/migrations/20270103_ueb_s2h.sql bzw. 20270104_ueb_s2k.sql = tools/tests/aus/ueb_s2?_einspielen.sql, _probe.sql (rollt ALLES zurück), _ruecknahme.sql, _lesen.sql, _vergleich.sql (nur SELECT)
Aufruf:  python3 -I tools/tests/ueb_s2h_einspielen.py [--pruefen]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ueb_s2h_funktionen as F  # noqa: E402
from ueb_s2h_funktionen import md5  # noqa: E402

WURZEL, AUS = F.WURZEL, F.WURZEL / 'tools/tests/aus'
NACHBARN = ['schule.ueb_s2_karte(boolean, bigint)', 'schule.ueb_s1_karte(boolean, bigint)', 'api.schule_reise_karte(text, jsonb)', 'schule.versuch_wertung(schule.versuch)',
            'schule.karte_ziel(bigint, text)', 'schule.ueb_s2_spruenge(bigint)', 'schule.ueb_s2_wdh_tage(bigint)', 'schule.thema_stufe(bigint, bigint)']
_KS = [('karte_stand', c) for c in ('lernender_id', 'einheit_id', 'lernziel', 'wdh_fragen', 'wdh_erlass', 'landung', 'gezaehlt', 'sitzt', 'sitzt_am')]


class Pk:
    """Ein Paket: S2H (Eltern-Pfad, freigegeben zur Einreichung) oder S2K (vorbereitet, nicht freigegeben)."""
    def __init__(self, h):
        self.h = h
        self.name = 'UEB-S2H' if h else 'UEB-S2K'
        self.stem = 'ueb_s2h' if h else 'ueb_s2k'
        self.tag = 'ub2h' if h else 'ub2k'
        self.migration = WURZEL / ('supabase/migrations/20270103_ueb_s2h.sql' if h else 'supabase/migrations/20270104_ueb_s2k.sql')
        self.ersetzt = F.ERSETZT_H if h else F.ERSETZT_K
        self.fkt = [(n, f"schule.{n}({F.SIGNATUR[n]})") for n in self.ersetzt]
        self.hil = [(k, F.HILFEN[k]) for k in (F.HILFEN_H if h else F.HILFEN_K)]
        self.titel = 'Härtung der Eltern-/Lehrer-Leser des Überblicks (Zähler, Zeiten, Erlass, Sicherungen)' if h else 'Härtung von Kind-Ansicht und Regelleser (Etappenliste, Klasse, Regelwert)'
        self.anzahl = {4: 'vier', 6: 'sechs'}[len(self.ersetzt)]
        self.aufrufe = ['etappen', 'schleifen', 'r3', 'wdh_tage'] if h else ['karte', 'nachbessern', 'rk_d', 'stufe', 'alle', 'regel']
        self.spalten = (_KS + [('sterne', 'bezug'), ('wdh_rueckwirkung_sicherung', 'vorher'), ('wdh_zurueckgabe_sicherung', 'vorher'), ('wdh_zurueckgabe_sicherung', 'nachher')]) if h else \
                       [('einheit', 'inhalt'), ('thema', 'klasse_fest'), ('regel', 'wert'), ('karte_stand', 'lernender_id'), ('karte_stand', 'einheit_id'), ('karte_stand', 'lernziel')]


H, K = Pk(True), Pk(False)

ZUSICHERUNG = (
    '-- ZUSICHERUNG (genau so gemeint): Nach UEB-S2H + UEB-S3 kann ein unbrauchbarer Wert in karte_stand.wdh_fragen und in den übrigen von ueb_s2_etappen, ueb_s2_schleifen, ueb_s1_r3 und ueb_s1_wdh_tage\n'
    '-- gelesenen Feldern (wdh_erlass, landung, gezaehlt, Sterne-Bezug, Sicherungstabellen) den Eltern-Überblick nicht mehr abbrechen.\n'
    '-- NICHT abgedeckt, bekannte Restrisiken (heute gibt es keinen solchen Wert): einheit.inhalt.etappen keine Liste (reise_karte, auch Kind-Ansicht; nur durch Import/Hand) -> UEB-S2K;\n'
    '-- thema.klasse_fest (rk_d_basis) -> UEB-S2K; Regelwerte von Hand als Bruch/Text (wd_regel-Restzweig) -> UEB-S2K; Zeitzonen-Text (lernender/lerntag.zeitzone) -> späteres CHECK-Paket.\n'
    '-- Belege und Aufrufgraph (diese Funktionen laufen nur im Eltern-/Lehrer-Pfad): inhalte/plan/ueb-s2h-kette.md.\n')
KOPFZEILE_K = ('-- STATUS: vorbereitet, NICHT zur Einspielung freigegeben. Betrifft die Kind-Ansicht (reise_karte) und den zentralen Regelleser (wd_regel). Auslöser wären nur von Hand geschriebene unbrauchbare Werte\n'
               '-- in einheit.inhalt, thema.klasse_fest bzw. schule.regel (heute gibt es keinen, laut SELECT-Vergleich). Erst nach ausdrücklicher Freigabe durch den Projektleiter einspielen.\n')


def sq(s):
    return "'" + s.replace("'", "''") + "'"


def stand():
    return {'alt': F.ALT_MD5, 'neu': F.NEU_MD5, 'hilfe': F.HILFE_MD5}


# Alle Aufrufe, die vorher/nachher verglichen werden (Schlüssel k, SQL q): Leiter-Teile, Kind-Basis, Regeln
AUF = {
    'etappen': r"""select 'etappen:' || l.id k, format('select schule.ueb_s2_etappen(%s)', l.id) q from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)""",
    'schleifen': r"""select 'schleifen:' || l.id, format('select schule.ueb_s2_schleifen(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)""",
    'r3': r"""select 'r3:' || l.id, format('select schule.ueb_s1_r3(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)""",
    'wdh_tage': r"""select 'wdh_tage:' || l.id, format('select schule.ueb_s1_wdh_tage(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)""",
    'karte': r"""select 'karte:' || l.id, format('select schule.reise_karte(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)""",
    'nachbessern': r"""select 'nachbessern:' || l.id, format('select schule.nachbessern(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)""",
    'rk_d': r"""select 'rk_d:' || l.id, format('select schule.rk_d_basis(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)""",
    'stufe': r"""select 'stufe:' || x.l || ':' || x.e, format('select to_jsonb(schule.stufe_etappen(%s, %s))', x.l, x.e) from (select distinct ks.lernender_id l, ks.einheit_id e from schule.karte_stand ks) x""",
    'alle': r"""select 'alle:' || e.id, format('select to_jsonb(schule.etappen_alle(%s))', e.id) from schule.einheit e""",
    'regel': r"""select 'regel:' || rg.schluessel, format('select to_jsonb(schule.wd_regel(%L, 7))', rg.schluessel) from schule.regel rg""",
}


def aufrufe(pk):
    return 'select u.k, u.q from (' + '\n    union all '.join(AUF[x] for x in pk.aufrufe) + ') u(k, q)'


ZF_H = "Kinder mit unzuverlässigem Zähler %s (dort nur Fragenzahl/Schleifen anders: %s Antworten)%s"
ZA_H = ", cardinality(v_auff), v_sk, ''"
ZF_K = "alle fehlerfrei gewesenen Antworten sind identisch geblieben"
V_AUFF_H = """  -- Kinder mit unzuverlässigem Zähler (ein Feld richtig/falsch/tipp einer Wiederholung ist keine Zahl 0 bis 1 000 000)
  v_auff := coalesce((select array_agg(distinct ks.lernender_id) from schule.karte_stand ks cross join lateral jsonb_each(case when jsonb_typeof(ks.wdh_fragen) = 'object' then ks.wdh_fragen else '{}'::jsonb end) x
                       where jsonb_typeof(x.value) = 'object' and (schule.ueb_zaehler_zahl(x.value->'richtig') is null or schule.ueb_zaehler_zahl(x.value->'falsch') is null or schule.ueb_zaehler_zahl(x.value->'tipp') is null)), '{}');
"""
# S2H: der Überblick (Leiter-Ansicht) darf nicht werfen. Wirft schon die Kind-Ansicht (reise_karte, Auslöser nur Etappenliste/Klasse/Regelwert von Hand = UEB-S2K), ist das nicht Sache dieses Pakets: dann wird nur dieser Teil übersprungen.
KINDER_H = """  for r in select l.id from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id) order by l.id loop
    v_rkf := false;
    begin v_rk := schule.reise_karte(r.id); exception when others then v_rkf := true; end;
    if not v_rkf then
      begin
        v_x := schule.ueb_s2_karte(true, r.id);
        if schule.ueb_s2_karte(false, r.id) is distinct from v_rk then raise exception 'Kind-Ansicht von Kind % weicht von reise_karte ab', r.id; end if;
      exception when others then raise exception '{NAME} ABBRUCH – nichts geändert: ueb_s2_karte für Kind % wirft oder weicht ab: %', r.id, sqlerrm;
      end;
    end if;
  end loop;
"""
KINDER_K = """  for r in select l.id from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id) order by l.id loop
    begin
      if schule.ueb_s2_karte(false, r.id) is distinct from schule.reise_karte(r.id) then raise exception 'Kind-Ansicht von Kind % weicht von reise_karte ab', r.id; end if;
    exception when others then raise exception '{NAME} ABBRUCH – nichts geändert: Kind-Ansicht für Kind % wirft oder weicht ab: %', r.id, sqlerrm;
    end;
  end loop;
"""


def paket(pk, probe):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = (KOPFZEILE_K if not pk.h else ZUSICHERUNG) + f"""-- {pk.name} – {pk.titel}: kein gespeicherter Wert löst mehr einen Fehler aus ({titel}). Setzt UEB-S1 und UEB-S2 voraus; unabhängig von UEB-S3 und von {'UEB-S2K' if pk.h else 'UEB-S2H'}.
-- Erzeugt von tools/tests/ueb_s2h_einspielen.py (erzeugt S2H und S2K) – nicht von Hand ändern. Test: tools/tests/ueb_s2h_test.py (Teil S2H und Teil S2K). Inventar und Diff: inhalte/plan/ueb-s2h-kette.md.
-- Neu (nur lesen, werfen nie): {', '.join(f"{k} (md5(prosrc) {F.HILFE_MD5[k]})" for k, _ in pk.hil)}.
-- Ersetzt {pk.anzahl} Funktionen (md5(prosrc) ALT live -> NEU): {'; '.join(f"{n} {F.ALT_MD5[n]} -> {F.NEU_MD5[n]}" for n, _ in pk.fkt)}.
-- Unberührt: api.schule_reise_karte, ueb_s1_karte, ueb_s2_karte, alle schreibenden Funktionen, Regeln, Tabellen, Edge. Kein Index. MD5 hier = md5(prosrc), nicht md5(pg_get_functiondef).
-- Weiche je Funktion: ALT -> einbauen; NEU -> nichts; sonst Abbruch ohne Änderung. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Kein DROP, kein DELETE, kein Trigger, keine Daten geändert.
-- Selbstprüfung im Paket: für alle Kinder (aktiv oder mit Karten) werden vorher und nachher alle geänderten Lesepfade aufgerufen; war vorher kein Fehler, muss die Antwort IDENTISCH sein; nachher darf nichts werfen.
do ${pk.tag}$
declare fehler text[] := '{{}}'; d text; r record; v_x jsonb; v_vor jsonb := '{{}}'::jsonb; v_nach jsonb; v_n int := 0; v_gl int := 0; v_vf int := 0; v_fm text[] := '{{}}'; v_ab text := ''; zs text; v_auff bigint[] := '{{}}'; v_sk int := 0; v_rk jsonb; v_rkf boolean;
  v_api0 text; v_s1_0 text; v_k20 text; v_neu boolean := false; v_alt boolean := false;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '240s', true);
  foreach d in array array[{', '.join(sq(f) for _, f in pk.fkt)}, {', '.join(sq(f) for f in NACHBARN)}] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if exists (select 1 from (values {', '.join(f"({sq(t)}, {sq(c)})" for t, c in pk.spalten)}) c(t, s)
              where not exists (select 1 from information_schema.columns x where x.table_schema = 'schule' and x.table_name = c.t and x.column_name = c.s)) then
    fehler := fehler || text 'Voraussetzung fehlt: Spalten (karte_stand, einheit, thema, regel, sterne, Sicherungstabellen)'; end if;
  if cardinality(fehler) > 0 then raise exception '{pk.name} ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
"""
    for n, f in pk.fkt:
        s += f"""  zs := case when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(F.ALT_MD5[n])} then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(F.NEU_MD5[n])} then 'neu' else 'sonst' end;
  if zs = 'sonst' then fehler := fehler || text '{f} weder im UEB-S2-Stand (live) noch im {pk.name}-Stand'; end if;
  if zs = 'alt' then v_alt := true; else v_neu := true; end if;
"""
    for k, _ in pk.hil:
        s += f"""  zs := case when to_regprocedure({sq(k)}) is null then 'fehlt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(k)})) = {sq(F.HILFE_MD5[k])} then 'neu' else 'sonst' end;
  if zs = 'sonst' then fehler := fehler || text '{k} vorhanden, aber nicht im geprüften Stand'; end if;
"""
    s += f"""  if cardinality(fehler) > 0 then raise exception '{pk.name} ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  v_api0 := md5(pg_get_functiondef(to_regprocedure({sq('api.schule_reise_karte(text, jsonb)')})));
  v_s1_0 := md5(pg_get_functiondef(to_regprocedure({sq('schule.ueb_s1_karte(boolean, bigint)')})));
  v_k20 := md5(pg_get_functiondef(to_regprocedure({sq('schule.ueb_s2_karte(boolean, bigint)')})));
  -- Vorher: alle Lesepfade (ein Fehler wird nur vermerkt, nicht weitergegeben)
  if v_alt then
    for r in {aufrufe(pk)} loop
      begin execute r.q into v_x; v_vor := v_vor || jsonb_build_object(r.k, coalesce(v_x, 'null'::jsonb));
      exception when others then v_vor := v_vor || jsonb_build_object(r.k, jsonb_build_object('__fehler', sqlerrm)); v_vf := v_vf + 1; v_fm := v_fm || (r.k || ': ' || sqlerrm);
      end;
    end loop;
  end if;
  if not v_alt then v_ab := 'schon eingespielt, nichts geändert';
  else
    v_ab := 'eingespielt';
"""
    for k, h in pk.hil:
        s += f"""    execute $ux${h['kopf']}as $function$""" + h['text'] + f"""$function$
$ux$;
    execute $ux$revoke all on function {k} from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function {k} from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function {k} from authenticated$ux$; end if;
    execute $ux$comment on function {k} is {sq(h['komm'])}$ux$;
"""
    for n, f in pk.fkt:
        s += f"""    if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(F.ALT_MD5[n])} then
      execute $ux${F.KOPF[n]}AS $function$""" + F.NEU[n] + """$function$
$ux$;
    end if;
"""
    s += f"""  end if;
  -- Selbstprüfung
"""
    for n, f in pk.fkt:
        s += f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(F.NEU_MD5[n])} then raise exception '{pk.name} ABBRUCH – nichts geändert: {f} nicht umgestellt'; end if;
"""
    for k, _ in pk.hil:
        s += f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(k)})) is distinct from {sq(F.HILFE_MD5[k])} then raise exception '{pk.name} ABBRUCH – nichts geändert: {k} nicht im Stand'; end if;
"""
    s += f"""  if md5(pg_get_functiondef(to_regprocedure({sq('api.schule_reise_karte(text, jsonb)')}))) <> v_api0 or md5(pg_get_functiondef(to_regprocedure({sq('schule.ueb_s1_karte(boolean, bigint)')}))) <> v_s1_0
     or md5(pg_get_functiondef(to_regprocedure({sq('schule.ueb_s2_karte(boolean, bigint)')}))) <> v_k20 then
    raise exception '{pk.name} ABBRUCH – nichts geändert: api/ueb_s1_karte/ueb_s2_karte haben sich geändert'; end if;
  -- Kinder mit unzuverlässigem Zähler (ein Feld richtig/falsch/tipp einer Wiederholung ist keine Zahl 0 bis 1 000 000)
{V_AUFF_H if pk.h else "  v_auff := '{}';" + chr(10)}  -- Nachher: nichts wirft; war vorher kein Fehler, ist die Antwort identisch
  for r in {aufrufe(pk)} loop
    begin execute r.q into v_x;
    exception when others then raise exception '{pk.name} ABBRUCH – nichts geändert: % wirft nach der Härtung: %', r.k, sqlerrm;
    end;
    v_n := v_n + 1;
    if v_alt then
      if v_vor->r.k ? '__fehler' then null;
      elsif (v_vor->r.k) is distinct from coalesce(v_x, 'null'::jsonb) then
        -- erlaubt NUR: Fragenzahl/Schleifen eines Kindes mit unzuverlässigem Zähler (die alte Funktion hat dort einen kaputten Wert still mitgerechnet, z. B. -1); alles andere muss identisch sein
        if split_part(r.k, ':', 1) in ('etappen', 'schleifen') and split_part(r.k, ':', 2)::bigint = any(v_auff) then v_sk := v_sk + 1;
        else raise exception '{pk.name} ABBRUCH – nichts geändert: % hat sich verändert (war fehlerfrei)', r.k; end if;
      else v_gl := v_gl + 1; end if;
    end if;
  end loop;
{(KINDER_H if pk.h else KINDER_K).replace('{NAME}', pk.name)}  v_ab := format('%s; Aufrufe nachher %s ohne Fehler; vorher identisch %s, vorher mit Fehler %s (jetzt ohne)%s; {ZF_H if pk.h else ZF_K}; md5(prosrc) alt -> neu: {'; '.join(f"{n} {F.ALT_MD5[n][:8]} -> {F.NEU_MD5[n][:8]}" for n, _ in pk.fkt)}',
                 v_ab, v_n, v_gl, v_vf, case when v_vf > 0 then ' [' || left(array_to_string(v_fm, ' | '), 500) || ']' else '' end{ZA_H if pk.h else ''});
"""
    if probe:
        s += f"  raise exception '%', left(format('{pk.name} PROBELAUF bestanden, ALLES zurückgerollt – %s', v_ab), 2500);\n"
    else:
        s += f"  raise notice '{pk.name} %', v_ab;\n"
    return s + f'end ${pk.tag}$;\n'


def ruecknahme(pk):
    s = (KOPFZEILE_K if not pk.h else '') + f"""-- {pk.name} RÜCKNAHME – die {pk.anzahl} Funktionen zurück im bisherigen (live) Wortlaut (md5(prosrc) NEU -> ALT, siehe {pk.stem}_einspielen.sql).
-- Erzeugt von tools/tests/{pk.stem}_einspielen.py. Bleiben (kein DROP): schule.ueb_ganz, schule.ueb_zaehler_zahl, schule.ueb_zeit – danach ungenutzt. Unabhängig von UEB-S3.
-- Weiche je Funktion: NEU -> zurück; ALT -> nichts; sonst Abbruch ohne Änderung. Eine do-Anweisung, lock_timeout 3 s. Kein DROP, kein DELETE.
do ${pk.tag}r$
declare fehler text[] := '{{}}'; zs text; n_z int := 0;
begin
  perform set_config('lock_timeout', '3s', true);
"""
    for n, f in pk.fkt:
        s += f"""  zs := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)}));
  if zs is null then fehler := fehler || text '{f} fehlt'; elsif zs not in ({sq(F.NEU_MD5[n])}, {sq(F.ALT_MD5[n])}) then fehler := fehler || text '{f} weder im {pk.name}- noch im UEB-S2-Stand'; end if;
"""
    s += f"  if cardinality(fehler) > 0 then raise exception '{pk.name} RÜCKNAHME ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;\n"
    for n, f in pk.fkt:
        s += f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(F.NEU_MD5[n])} then
    execute $ux${F.KOPF[n]}AS $function$""" + F.ALT[n] + f"""$function$
$ux$;
    n_z := n_z + 1;
  end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) <> {sq(F.ALT_MD5[n])} then raise exception '{pk.name} RÜCKNAHME ABBRUCH – nichts geändert: {f} nicht zurückgestellt'; end if;
"""
    s += f"  raise notice '{pk.name} Rücknahme: % Funktionen zurückgestellt (0 = war schon zurückgenommen)', n_z;\nend ${pk.tag}r$;\n"
    return s


def lesen(pk):
    fs = ', '.join(sq(f) for _, f in pk.fkt)
    hs = ', '.join(sq(k) for k, _ in pk.hil)
    return (KOPFZEILE_K if not pk.h else '') + f"""-- {pk.name}: Stand vor dem Einspielen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/{pk.stem}_einspielen.py.
-- Erwartet: je Funktion md5_prosrc = ALT (siehe {pk.stem}_einspielen.sql, Kopfzeilen); Hilfsfunktionen noch nicht vorhanden; fehlende_funktionen leer.
select jsonb_build_object(
  'funktionen', (select coalesce(jsonb_object_agg(f, jsonb_build_object('md5_prosrc', md5(p.prosrc), 'md5_funktionstext', md5(pg_get_functiondef(p.oid)))), '{{}}'::jsonb) from unnest(array[{fs}]) f join pg_proc p on p.oid = to_regprocedure(f)),
  'erwartet_alt', {sq(str({n: F.ALT_MD5[n] for n, _ in pk.fkt}).replace("'", '"'))},
  'fehlende_funktionen', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array[{fs}, {', '.join(sq(f) for f in NACHBARN)}]) f where to_regprocedure(f) is null),
  'hilfsfunktionen_vorhanden', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array[{hs}]) f where to_regprocedure(f) is not null),
  'kinder', (select count(*) from schule.lernender l where l.aktiv)
)::text ueb_s2h;
"""


def dateien():
    from ueb_s2h_vergleich import vergleich
    r = {}
    for pk in (H, K):
        e = paket(pk, False)
        r.update({pk.migration: e, AUS / f'{pk.stem}_einspielen.sql': e, AUS / f'{pk.stem}_probe.sql': paket(pk, True), AUS / f'{pk.stem}_ruecknahme.sql': ruecknahme(pk),
                  AUS / f'{pk.stem}_lesen.sql': lesen(pk), AUS / f'{pk.stem}_vergleich.sql': vergleich(pk.h)})
    return r


def main():
    falsch = 0
    for pfad, inhalt in dateien().items():
        if '--pruefen' in sys.argv:
            if not pfad.exists() or pfad.read_text(encoding='utf-8') != inhalt:
                print(f'nicht auf dem Stand: {pfad.relative_to(WURZEL)}', file=sys.stderr); falsch += 1
        else:
            pfad.write_text(inhalt, encoding='utf-8')
            print(f'{pfad.relative_to(WURZEL)}  {len(inhalt.encode())} Bytes  md5 {md5(inhalt)}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
