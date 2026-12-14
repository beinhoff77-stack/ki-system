"""STUFE3-EINSCHALTEN v2 – Schalter stufe3_nicht_schwer_an 0 -> 1 samt Textkorrektur der EINEN Katalogzeile, gebunden an den Live-Stand vom 12.12.2026.
Erzeugt (die Dateien der Fassung 1 bleiben unverändert):
  tools/tests/aus/stufe3_regel_einschalten_v2.sql          Einspielen (v_probe := false)
  tools/tests/aus/stufe3_regel_einschalten_v2_probe.sql    Probelauf = dieselbe Datei mit v_probe := true (rollt ALLES zurück)
  tools/tests/aus/stufe3_regel_zuruecksetzen_v2.sql        Rücknahme: Schalter wieder 0 + alter Katalogtext (NICHT zu verwechseln mit stufe3_regel_zuruecksetzen.sql = Variante b)
  tools/tests/aus/stufe3_regel_zuruecksetzen_v2_probe.sql  deren Probelauf
Bindungen (Live 12.12.2026, nur gelesen): karte_buchen md5 090da56f... (EINST-WDH2) mit der STUFE3-Zeile genau einmal; einheit_lesen_intern md5 dbd307dd... mit genau einem Aufruf von
stufe3_uebungen_markieren; zwei Helfer-md5; Tabelle 380 Zeilen; Auslöser regel_einst_revision (volle Definition) und seine zwei Funktionen; Katalogzeile wie live (alt) bzw. wie vom Paket (neu).
Aufruf: python3 -I tools/tests/stufe3_einschalten_v2.py [--pruefen]
"""
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import stufe3_regel_einspielen as E  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
KEY = 'stufe3_nicht_schwer_an'
KB_MD5 = '090da56fe3d62ca19dfee8716dd552ef'      # karte_buchen live 12.12.2026 (EINST-WDH2)
EL_MD5 = 'dbd307ddf4c1b6701103edffc6307f01'      # einheit_lesen_intern live 12.12.2026 (Stelle genau einmal)
EL_OHNE = '842c0310caf98465077cae45738db520'     # dasselbe mit der Stelle zurückersetzt (= Stand der Fassung 1)
EINST_LESEN_MD5 = '5f28b5757c2c35c5814626710917db4a'
EINST_TRG_MD5 = '6a5f10cd9d5cdd43f068fea30ad622b9'
TRIGGERDEF = 'CREATE TRIGGER regel_einst_revision AFTER INSERT OR DELETE OR UPDATE ON schule.regel FOR EACH ROW EXECUTE FUNCTION schule.einst_regel_geaendert()'
ZEILE_ALT = 'e1189b113014a20ebc24270c9060e825'   # md5((to_jsonb(zeile) - 'revision' - 'geaendert_am')::text) live
ZEILE_NEU = '4cb3621e86dc5d58627d5582d269d8ff'   # nach der Textkorrektur (im Test gegen den Nachbau mit Live-Zeile bestätigt)
B_ALT = 'Inzwischen live mit Wert 0. Einschalten läuft über ein eigenes Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen.'
B_NEU = ('Eingeschaltet (Wert 1) über das eigene Einschalt-Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen über die Seite. '
         'Zurück auf 0 nur über das eigene Rücknahme-Paket.')
sq = E.sq

# gemeinsame SQL-Bausteine (nur lesend)
ROW = f"(select md5((to_jsonb(c) - 'revision' - 'geaendert_am')::text) from schule.regel_katalog c where c.schluessel = '{KEY}')"
REST = ("(select md5(coalesce(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate \"C\"), '')) from schule.regel_katalog c "
        f"where c.schluessel <> '{KEY}')")
REG = ("(select md5(coalesce(string_agg(r.schluessel || '=' || r.wert::text || '=' || coalesce(r.hinweis, ''), '|' order by r.schluessel collate \"C\"), '')) "
       f"from schule.regel r where r.schluessel <> '{KEY}')")
REV = f"(select c.revision from schule.regel_katalog c where c.schluessel = '{KEY}')"
PROT = f"(select count(*) from schule.regel_protokoll p where p.schluessel = '{KEY}')"
GELB = ("(select count(*) from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id where " + E.SCHWER_A +
        " and not schule.aufgabe_schwer_zaehlt(a))")
OBJEKTE = [('aufgabe', "to_regclass('schule.aufgabe')::oid"), ('einheit', "to_regclass('schule.einheit')::oid"), ('karte_stand', "to_regclass('schule.karte_stand')::oid"),
           ('aufgabe_nicht_schwer', "to_regclass('schule.aufgabe_nicht_schwer')::oid"), ('regel', "to_regclass('schule.regel')::oid"),
           ('regel_katalog', "to_regclass('schule.regel_katalog')::oid"), ('regel_protokoll', "to_regclass('schule.regel_protokoll')::oid"),
           ('karte_buchen', "to_regprocedure('schule.karte_buchen(bigint,bigint,boolean,smallint,timestamptz)')::oid"), ('einheit_lesen_intern', "to_regprocedure('schule.einheit_lesen_intern(bigint,bigint)')::oid"),
           ('aufgabe_schwer_zaehlt', "to_regprocedure('schule.aufgabe_schwer_zaehlt(schule.aufgabe)')::oid"), ('stufe3_uebungen_markieren', "to_regprocedure('schule.stufe3_uebungen_markieren(jsonb)')::oid"),
           ('aufgabe_zaehlt', "to_regprocedure('schule.aufgabe_zaehlt(schule.aufgabe)')::oid"), ('wd_regel', "to_regprocedure('schule.wd_regel(text, integer)')::oid"),
           ('einst_lesen', "to_regprocedure('schule.einst_lesen()')::oid"), ('einst_regel_geaendert', "to_regprocedure('schule.einst_regel_geaendert()')::oid")]


def fehlt_pruefung(titel):
    w = ', '.join(f"({sq(n)}, {o})" for n, o in OBJEKTE)
    return (f"  v_fehlt := (select string_agg(b.n, ', ') from (values {w}) b(n, o) where b.o is null);\n"
            f"  if v_fehlt is not null then raise exception '{titel} ABBRUCH – nichts geändert: fehlt: %', v_fehlt; end if;\n")
BIND_EINST = f"""  if exists (select 1 from (values ('schule.einst_lesen()', '{EINST_LESEN_MD5}'), ('schule.einst_regel_geaendert()', '{EINST_TRG_MD5}')) b(f, m) where (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) is distinct from b.m)
     or (select count(*) from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and not t.tgisinternal and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()')
         and pg_get_triggerdef(t.oid) = '{TRIGGERDEF}') <> 1
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then
    raise exception '@@T@@ ABBRUCH – nichts geändert: Einstellungs-Funktionen oder Auslöser regel_einst_revision nicht im geprüften Stand'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel_katalog c where c.schluessel = '{KEY}' for update;
  if (select count(*) from schule.regel_katalog c where c.schluessel = '{KEY}' and not c.schreibbar and c.einstellbar = 'nein-gesperrt') <> 1 then
    raise exception '@@T@@ ABBRUCH – nichts geändert: Katalogzeile {KEY} fehlt oder ist nicht gesperrt'; end if;
  v_z := case {ROW} when '{ZEILE_ALT}' then 'alt' when '{ZEILE_NEU}' then 'neu' else 'abweichend' end;
  if v_z is distinct from 'alt' and v_z is distinct from 'neu' then raise exception '@@T@@ ABBRUCH – nichts geändert: Katalogzeile {KEY} weder wie live (12.12.2026) noch wie vom Paket'; end if;
  v_rev0 := {REV}; v_kat0 := (select count(*) from schule.regel_katalog); v_rest0 := {REST}; v_reg0 := {REG}; v_prot0 := {PROT};
"""


def wirkung_probe(st):
    """Wirkungsprobe des Erzeugers der Fassung 1, aber ohne 'nicht geprüft': jede Lücke ist ein Abbruch (nichts geändert), NULL zählt als Fehler."""
    w = E.wirkung(st).replace('STUFE3-REGEL PROBELAUF ABBRUCH', 'STUFE3-REGEL EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert')
    ab = "raise exception 'STUFE3-REGEL EINSCHALTEN PROBELAUF ABBRUCH – nichts geändert: Wirkungsprobe nicht möglich (%)', "
    w = w.replace("if v_a is null then v_nicht := 'Wirkung (kein Testkind oder keine passende Aufgabe)';", "if v_a is null or v_b is null then " + ab + "'kein Testkind oder keine passende Aufgabe';")
    w = re.sub(r"elsif sqlerrm = 'S3_OK\|nein' then v_nicht := '[^']*';", "elsif sqlerrm = 'S3_OK|nein' then " + ab + "'verbleibende schwere Aufgabe setzte schwer_ok nicht';", w)
    w = re.sub(r"elsif sqlerrm like 'S3_NICHT\|%' then v_nicht := substr\(sqlerrm, 10, 100\);", "elsif sqlerrm like 'S3_NICHT|%' then " + ab + "substr(sqlerrm, 10, 100);", w)
    w = w.replace("else v_nicht := 'Wirkung: ' || left(sqlerrm, 100); end if;", "else " + ab + "left(sqlerrm, 100); end if;")
    w, k = re.subn(r"if (\(select k\.schwer_ok .*?\)) then raise exception 'S3_FALSCH\|Schalter 1", r"if \1 is distinct from false then raise exception 'S3_FALSCH|Schalter 1", w, flags=re.S)
    assert k == 1 and 'v_nicht' not in w, (k, w[-900:])
    return w


def sql_einschalten(probe, n=None):
    """n: nur für den Nachbau-Test (kleine Testliste); echte Dateien: 380."""
    st = E.stand(E.liste_lesen())
    if n:
        st['n'] = n
    f, fm = E.FUNKTION[0], E.MARKIEREN[0]
    kopf = f"""-- ÜBERHOLT durch stufe3_regel_einschalten_v3.sql (feste Prüfung auf 380 Zeilen bricht nach der Etappe aufteilen ab: nichts geändert).
-- STUFE3-REGEL EINSCHALTEN v2 – Schalter {KEY} 0 -> 1 und Textkorrektur dieser EINEN Katalogzeile (Stand 12.12.2026). {'PROBELAUF: Datei mit v_probe := true, rollt am Ende ALLES zurück.' if probe else 'EINSPIELEN (v_probe := false). Der Probelauf ist dieselbe Datei mit v_probe := true.'}
-- Erzeugt von tools/tests/stufe3_einschalten_v2.py. Ersetzt stufe3_regel_einschalten.sql (Bindung karte_buchen 28265ece... bricht seit EINST-WDH2). NUR NACH: App mit schwer_zaehlt live.
-- Bindungen und Ablauf: inhalte/plan/stufe3-einschalten-v2.md. Kern: karte_buchen {KB_MD5[:8]}..., einheit_lesen_intern {EL_MD5[:8]}... (Stelle genau einmal), Helfer, Tabelle {st['n']} Zeilen, Auslöser regel_einst_revision, Katalogzeile wie live.
-- Weiche: Wert 0 -> 1 (Revision +1, Katalogtext korrigiert); Wert 1 und Text neu -> nichts geändert; sonst Abbruch. Rücknahme: stufe3_regel_zuruecksetzen_v2.sql.
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
"""
    s = kopf + f"""do $s3e$
declare
  v_probe boolean := {'true' if probe else 'false'};
  fehler text[] := '{{}}'; v_fehlt text; d_kb text; d_el text; v_w jsonb; v_z text; n int; n_neu int; v_kurz text; v_l bigint; v_a bigint; v_b bigint; v_j jsonb;
  v_rev0 int; v_kat0 int; v_rest0 text; v_reg0 text; v_prot0 int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
{fehlt_pruefung('STUFE3-REGEL EINSCHALTEN')}  v_w := (select r.wert from schule.regel r where r.schluessel = '{KEY}');
  d_kb := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('{E.KB}'));
  d_el := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('{E.EL}'));
  if (select count(*) from schule.aufgabe_nicht_schwer) <> {st['n']} then fehler := fehler || text 'Tabelle nicht mit {st['n']} Einträgen'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) <> {sq(st['funktion'])} then fehler := fehler || text '{f} nicht im geprüften Stand'; end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(fm)})) <> {sq(st['markieren'])} then fehler := fehler || text '{fm} nicht im geprüften Stand'; end if;
  if md5(d_kb) <> '{KB_MD5}' or {E.zahl('d_kb', E.NEU)} <> 1 then fehler := fehler || format('karte_buchen nicht im Stand EINST-WDH2 (md5 %s)', md5(d_kb)); end if;
  if md5(d_el) <> '{EL_MD5}' or {E.zahl('d_el', E.EL_NEU)} <> 1 or coalesce(position({sq(E.EL_ANKER)} in d_el), 1) > 0 then fehler := fehler || format('einheit_lesen_intern nicht im geprüften Stand (md5 %s)', md5(d_el)); end if;
  if v_w is null or v_w not in ('0'::jsonb, '1'::jsonb) then fehler := fehler || format('Regel {KEY} fehlt oder unerwarteter Wert %s', v_w); end if;
  if cardinality(fehler) > 0 then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
""".replace('@@T@@', 'STUFE3-REGEL EINSCHALTEN') + BIND_EINST.replace('@@T@@', 'STUFE3-REGEL EINSCHALTEN') + f"""  if v_w is not distinct from '1'::jsonb and v_z is not distinct from 'neu' then v_kurz := 'schon eingeschaltet, nichts geändert';
  elsif v_w is not distinct from '1'::jsonb or v_z is not distinct from 'neu' then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Schalter und Katalogtext passen nicht zusammen (Schalter %, Text %)', v_w, v_z;
  else
    update schule.regel set wert = '1'::jsonb where schluessel = '{KEY}' and wert = '0'::jsonb;
    get diagnostics n = row_count;
    if n <> 1 then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Regel nicht genau einmal geändert'; end if;
    update schule.regel_katalog c set info = c.info || jsonb_build_object('heutiger_wert', 1, 'begruendung', {sq(B_NEU)}) where c.schluessel = '{KEY}' and c.info->>'begruendung' = {sq(B_ALT)};
    get diagnostics n = row_count;
    if n <> 1 then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Katalogzeile nicht genau einmal geändert'; end if;
    if {REV} <> v_rev0 + 1 or {PROT} <> v_prot0 + 1 or (select count(*) from schule.regel_katalog) <> v_kat0 or {REST} <> v_rest0 or {REG} <> v_reg0 or {ROW} <> '{ZEILE_NEU}'
       or not exists (select 1 from schule.regel_protokoll p where p.schluessel = '{KEY}' and p.alt = '{{"w": 0}}'::jsonb and p.neu = '{{"w": 1}}'::jsonb and p.revision_nachher = v_rev0 + 1 and p.im_katalog) then
      raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Selbstprüfung (Revision +1, Protokoll, Katalog-Rest, Regel-Rest, neue Zeile) nicht bestanden'; end if;
    v_kurz := 'eingeschaltet';
  end if;
  -- Selbstprüfung: Regel wirkt, Seiten-Lesefunktion zeigt den neuen Text
  if schule.wd_regel('{KEY}', 0) <> 1 then raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Schalter nicht 1'; end if;
  if (select count(*) from jsonb_array_elements(schule.einst_lesen()->'regeln') e where e->>'schluessel' = '{KEY}' and e->'wert' = '1'::jsonb and e->'heutiger_wert' = '1'::jsonb and e->>'begruendung' = {sq(B_NEU)}) <> 1 then
    raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt Wert und Text nicht wie erwartet'; end if;
  select count(*) filter (where not schule.aufgabe_schwer_zaehlt(a)), count(*) filter (where schule.aufgabe_schwer_zaehlt(a))
    into n, n_neu from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id where {E.SCHWER_A};
  if n <> (select count(*) from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id where {E.SCHWER_A} and {E.REST}) then
    raise exception 'STUFE3-REGEL EINSCHALTEN ABBRUCH – nichts geändert: Wirkung passt nicht zur Schutzregel'; end if;
  v_kurz := format('%s; Schalter %s; %s gelistet, davon zählen %s nicht mehr als schwer, %s weiter (Schutzregel oder kein schwerer Typ)',
                   v_kurz, schule.wd_regel('{KEY}', 0), (select count(*) from schule.aufgabe_nicht_schwer), n, n_neu);
  if v_probe then
"""
    s += wirkung_probe(st) + """  raise exception 'STUFE3-REGEL EINSCHALTEN PROBELAUF bestanden – % – ALLES zurückgerollt (nichts eingespielt)', left(v_kurz, 400);
  end if;
  raise notice 'STUFE3-REGEL EINSCHALTEN %', v_kurz;
end $s3e$;
"""
    return s.replace(' <> ', ' is distinct from ')


def sql_zurueck(probe):
    kopf = f"""-- STUFE3-REGEL RÜCKNAHME v2 – Schalter {KEY} 1 -> 0 und alter Katalogtext dieser EINEN Zeile (Stand 12.12.2026). {'PROBELAUF: Datei mit v_probe := true, rollt am Ende ALLES zurück.' if probe else 'EINSPIELEN (v_probe := false). Der Probelauf ist dieselbe Datei mit v_probe := true.'}
-- Erzeugt von tools/tests/stufe3_einschalten_v2.py. Gegenstück zu stufe3_regel_einschalten_v2.sql. NICHT zu verwechseln mit stufe3_regel_zuruecksetzen.sql (Variante b, setzt Karten zurück).
-- Bindung: Einstellungs-Funktionen und Auslöser regel_einst_revision wie live; Katalogzeile wie vom Einschalt-Paket (oder schon wie live vorher). Bestehendes schwer_ok bleibt unberührt.
-- Weiche: Wert 1 und Text neu -> 0 und alter Text; Wert 0 und Text alt -> nichts geändert; sonst Abbruch. Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
"""
    s = kopf + f"""do $s3z$
declare
  v_probe boolean := {'true' if probe else 'false'};
  v_w jsonb; v_z text; v_fehlt text; n int; v_kurz text; v_rev0 int; v_kat0 int; v_rest0 text; v_reg0 text; v_prot0 int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
{fehlt_pruefung('STUFE3-REGEL RÜCKNAHME')}  v_w := (select r.wert from schule.regel r where r.schluessel = '{KEY}');
  if v_w is null or v_w not in ('0'::jsonb, '1'::jsonb) then raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Regel {KEY} fehlt oder unerwarteter Wert'; end if;
""" + BIND_EINST.replace('@@T@@', 'STUFE3-REGEL RÜCKNAHME') + f"""  if v_w is not distinct from '0'::jsonb and v_z is not distinct from 'alt' then v_kurz := 'schon ausgeschaltet, nichts geändert';
  elsif v_w is not distinct from '0'::jsonb or v_z is not distinct from 'alt' then raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Schalter und Katalogtext passen nicht zusammen (Schalter %, Text %)', v_w, v_z;
  else
    update schule.regel set wert = '0'::jsonb where schluessel = '{KEY}' and wert = '1'::jsonb;
    get diagnostics n = row_count;
    if n <> 1 then raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Regel nicht genau einmal geändert'; end if;
    update schule.regel_katalog c set info = c.info || jsonb_build_object('heutiger_wert', 0, 'begruendung', {sq(B_ALT)}) where c.schluessel = '{KEY}' and c.info->>'begruendung' = {sq(B_NEU)};
    get diagnostics n = row_count;
    if n <> 1 then raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Katalogzeile nicht genau einmal geändert'; end if;
    if {REV} <> v_rev0 + 1 or {PROT} <> v_prot0 + 1 or (select count(*) from schule.regel_katalog) <> v_kat0 or {REST} <> v_rest0 or {REG} <> v_reg0 or {ROW} <> '{ZEILE_ALT}'
       or not exists (select 1 from schule.regel_protokoll p where p.schluessel = '{KEY}' and p.alt = '{{"w": 1}}'::jsonb and p.neu = '{{"w": 0}}'::jsonb and p.revision_nachher = v_rev0 + 1 and p.im_katalog) then
      raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Selbstprüfung (Revision +1, Protokoll, Katalog-Rest, Regel-Rest, alte Zeile) nicht bestanden'; end if;
    v_kurz := 'zurückgenommen (Schalter 0, alter Text)';
  end if;
  if schule.wd_regel('{KEY}', 0) <> 0 or {GELB} <> 0 then raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: Schalter nicht 0 oder gelistete Aufgaben zählen nicht wie vor dem Einschalten'; end if;
  if (select count(*) from jsonb_array_elements(schule.einst_lesen()->'regeln') e where e->>'schluessel' = '{KEY}' and e->'wert' = '0'::jsonb and e->'heutiger_wert' = '0'::jsonb and e->>'begruendung' = {sq(B_ALT)}) <> 1 then
    raise exception 'STUFE3-REGEL RÜCKNAHME ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt Wert und Text nicht wie erwartet'; end if;
  if v_probe then
    raise exception 'STUFE3-REGEL RÜCKNAHME PROBELAUF bestanden – % – ALLES zurückgerollt (nichts eingespielt)', v_kurz; end if;
  raise notice 'STUFE3-REGEL RÜCKNAHME %', v_kurz;
end $s3z$;
"""
    return s.replace(' <> ', ' is distinct from ')


def dateien():
    return {
        AUS / 'stufe3_regel_einschalten_v2.sql': sql_einschalten(False),
        AUS / 'stufe3_regel_einschalten_v2_probe.sql': sql_einschalten(True),
        AUS / 'stufe3_regel_zuruecksetzen_v2.sql': sql_zurueck(False),
        AUS / 'stufe3_regel_zuruecksetzen_v2_probe.sql': sql_zurueck(True),
    }


if __name__ == '__main__':
    d = dateien()
    if '--pruefen' in sys.argv:
        bad = [p.name for p, t in d.items() if not p.exists() or p.read_text(encoding='utf-8') != t]
        print('Dateien auf dem Stand' if not bad else f'ABWEICHEND: {bad}')
        sys.exit(1 if bad else 0)
    for p, t in d.items():
        p.write_text(t, encoding='utf-8')
        print(p.name, len(t.encode('utf-8')))
