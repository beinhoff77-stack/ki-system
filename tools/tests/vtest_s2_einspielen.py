"""VTEST-S2 (Verstehen nur mit Kennzeichen): In den Vorräten außerhalb der Übung (test, korrektur, sicherung …) gilt eine Aufgabe nur dann als
„Verstehen“, wenn sie eigens dafür gebaut und gekennzeichnet ist (Zeile in schule.aufgabe_vtest). Die Denk-Art (typ/form) einer alten Aufgabe allein
macht sie dort nicht mehr zur Verstehens-Aufgabe. Im Übungs-Vorrat bleibt die Regel unverändert (Verstehens-Landung, karte_verstehen_*).
Anlass: TYP1 (Zweig helfer-typ1, 505237f7) trägt bei alten Test-/Korrektur-/Sicherungs-Aufgaben Denk-Arten nach (darstellung, umkehr …).
Schnittstellen-Notiz: inhalte/plan/neuer-stil/vtest-s2.md.

Erzeugt die Migration supabase/migrations/20261214_vtest_s2_verstehen_kennzeichen.sql und die Pakete
  tools/tests/aus/vtest_s2_probe.sql       Probelauf: ändert, vergleicht, endet IMMER mit „VTEST-S2 PROBELAUF bestanden … ALLES zurückgerollt“ (oder „VTEST-S2 ABBRUCH …“)
  tools/tests/aus/vtest_s2_einspielen.sql  dasselbe, bleibt bei Erfolg eingespielt („VTEST-S2 eingespielt …“ bzw. „VTEST-S2 schon eingespielt, nichts geändert …“)
Die Migration ist byteidentisch zur Einspiel-Datei. Jedes Paket = EINE do-Anweisung (eine Transaktion), lock_timeout am Anfang, kein DROP/DELETE.

Geändert (prosrc-md5: alt -> ersetzen, neu -> nichts, sonst Abbruch): schule.aufgabe_verstehen(schule.aufgabe) – eine eingefügte Bedingung.
Aufruf:  python3 -I tools/tests/vtest_s2_einspielen.py            -> schreibt Migration und Pakete, druckt Größe/md5
         python3 -I tools/tests/vtest_s2_einspielen.py --pruefen  -> schreibt nichts; Rückgabe 1, wenn eine Datei nicht dem Stand entspricht
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import vtest_s_einspielen as VS  # noqa: E402

MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = MIG / '20261214_vtest_s2_verstehen_kennzeichen.sql'
AV = 'schule.aufgabe_verstehen(schule.aufgabe)'
AV_ALT_MD5 = 'a15fa09d55d5577109cf4b28443bdd61'   # = 20261212_vtest_s.sql (vs_hilfe)
ANKER = "                   and a.form is distinct from 'lueckenweg'\n"
EIN = ("                   and (a.pool = 'uebung' or exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)) "
       "-- VTEST-S2: außerhalb der Übung nur gekennzeichnete Aufgaben\n")
KOMMENTAR = ('VTEST-S: Verstehens-Aufgabe (Klasse V aus inhalte/plan/neuer-stil/didaktik.md Abschnitt 2 = tools/vtest_pruefen.py); Lückenweg nie; '
             'ohne typ/form = Rechnen; Schema-Aufgabe (aufgabe_vtest.schema) nie. VTEST-S2: außerhalb des Übungs-Vorrats nur Aufgaben mit Kennzeichen '
             '(schule.aufgabe_vtest) – die Denk-Art einer alten Aufgabe allein genügt dort nicht')


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def av_alt():
    t = [h for h in VS.HILFEN if h[0] == AV][0][3]
    assert md5(t) == AV_ALT_MD5
    return t


def av_neu():
    t = av_alt()
    assert t.count(ANKER) == 1
    return t.replace(ANKER, ANKER + EIN)


def sq(s):
    return "'" + s.replace("'", "''") + "'"


# Auswahl im Verstehens-Modus (v_vt = wahr) für JEDES Kind × JEDE Etappe mit Test-/Korrektur-Aufgaben, genau nach den Befehlen in
# schule.test_starten_intern (VTEST-S Teil a Nachtragstest, Teil b Korrektur) und schule.verstehen_korrektur_art – nur lesend.
# Ergebnis: {"<kind>:<einheit>:<lernziel>": [art, korrektur, nachtrag]}; dazu je Etappe die Art (Verstehen ja/nein) jeder Aufgabe nicht nötig.
AUSWAHL = """select coalesce(jsonb_object_agg(l.id || ':' || g.e || ':' || g.lz, jsonb_build_array(va.art, kr.id, nt.id)), '{}'::jsonb)
  from schule.lernender l
  cross join (select distinct a.einheit_id e, a.variante_gruppe lz from schule.aufgabe a where a.pool in ('test', 'korrektur') and a.freigegeben) g
  cross join lateral (select schule.verstehen_korrektur_art(l.id, g.e, g.lz) art) va
  left join lateral (
    select q.id from (
      select a.id, a.reihenfolge, schule.aufgabe_verstehen(a) ist_v,
             not exists (select 1 from schule.versuch v where v.lernender_id = l.id and v.aufgabe_id = a.id)
               and not exists (select 1 from schule.testsitzung x where x.lernender_id = l.id and a.id = any(x.aufgaben)) neu,
             greatest((select max(v.am) from schule.versuch v where v.lernender_id = l.id and v.aufgabe_id = a.id),
                      (select max(x.gestartet_am) from schule.testsitzung x where x.lernender_id = l.id and a.id = any(x.aufgaben))) zuletzt
        from schule.aufgabe a
       where a.einheit_id = g.e and a.variante_gruppe = g.lz and a.pool = 'korrektur' and a.freigegeben) q
     where q.neu or (va.art and q.ist_v)
     order by case when q.neu and (va.art is null or q.ist_v = va.art) then 0 when not q.neu then 1 else 2 end, q.zuletzt nulls first, q.reihenfolge, q.id limit 1) kr on true
  cross join lateral (select exists (select 1 from schule.aufgabe a join schule.aufgabe_vtest k on k.aufgabe_id = a.id where a.einheit_id = g.e and a.variante_gruppe = g.lz
                                       and a.pool = 'test' and a.freigegeben and k.ersetzt_test is not null) ev) ev
  left join lateral (
    select a.id from schule.aufgabe a
     where a.einheit_id = g.e and a.variante_gruppe = g.lz and a.pool in ('test', 'korrektur') and a.freigegeben
       and not exists (select 1 from schule.versuch v where v.lernender_id = l.id and v.aufgabe_id = a.id)
       and not exists (select 1 from schule.testsitzung x where x.lernender_id = l.id and a.id = any(x.aufgaben))
       and not (ev.ev and a.pool = 'test' and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id and k.ersetzt_test is not null))
     order by (ev.ev and schule.aufgabe_verstehen(a)) desc, (a.pool = 'test') desc, a.reihenfolge, a.id limit 1) nt on true"""
# Menge der Verstehens-Aufgaben je Vorrat (ids), außerhalb der Übung; Übung nur als md5 der sortierten id-Liste (muss gleich bleiben)
V_MENGE = """select coalesce(jsonb_object_agg(p.pool, p.ids), '{}'::jsonb) from (
  select a.pool, jsonb_agg(a.id order by a.id) ids from schule.aufgabe a where a.pool <> 'uebung' and schule.aufgabe_verstehen(a) group by a.pool) p"""
UEBUNG_FP = """select md5(coalesce(string_agg(a.id::text || ':' || schule.aufgabe_verstehen(a)::text, ',' order by a.id), '')) from schule.aufgabe a where a.pool = 'uebung'"""


def paket(probe):
    alt, neu = av_alt(), av_neu()
    assert '$vs2' not in neu and '$function$' not in neu
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- VTEST-S2 Verstehen nur mit Kennzeichen ({titel}). Erzeugt von tools/tests/vtest_s2_einspielen.py – nicht von Hand ändern.
-- Test: tools/tests/vtest_s2_test.py. Schnittstellen-Notiz: inhalte/plan/neuer-stil/vtest-s2.md.
-- REGEL: „Verstehen“ im Sinne von VTEST-S zählt außerhalb des Übungs-Vorrats (test, korrektur, sicherung, …) nur für Aufgaben, die eigens dafür gebaut und
-- gekennzeichnet sind (Zeile in schule.aufgabe_vtest) UND wie bisher Klasse V sind (typ/form, kein Lückenweg, keine Schema-Aufgabe). Die Denk-Art einer
-- alten Aufgabe (z. B. von TYP1 nachgetragen) macht sie dort nicht zur Verstehens-Aufgabe. Übungs-Vorrat: unverändert (Verstehens-Landung,
-- karte_verstehen_noetig/_ok, etappen_stand.verstehen_*). Gekennzeichnete Rechen-Aufgaben (ohne V-Art) bleiben Rechnen.
-- Wirkt nur im Verstehens-Modus (Schalter verstehen_test_an 1 oder 2): Korrektur-Auswahl und Art der falschen Aufgabe (verstehen_korrektur_art,
-- test_starten_intern Teil b), Reihenfolge im Nachtragstest (Teil a). Schalter 0: test_starten_intern liest aufgabe_verstehen nicht.
-- Geändert: {AV} – eine Bedingung eingefügt; prosrc-md5 alt {md5(alt)} -> neu {md5(neu)} (sonst Abbruch).
-- Vergleich (vorher/nachher, nur lesend): Verstehens-Aufgaben je Vorrat (jede Abweichung mit Kennnummer) und die Auswahl im Verstehens-Modus für ALLE
-- Kinder × ALLE Etappen mit Test-/Korrektur-Aufgaben (Art der falschen Aufgabe, nächste Korrektur, nächste Nachtragstest-Aufgabe), getrennt gezählt für
-- Testkinder (Schalter 2) und alle (Schalter 1). Selbstprüfung (sonst Abbruch): Übungs-Vorrat unverändert; danach außerhalb der Übung jede
-- Verstehens-Aufgabe gekennzeichnet. Kein DROP, kein DELETE, keine Daten- oder Tabellenänderung; Rechte bleiben (create or replace aus pg_get_functiondef).
-- Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s. Zweiter Lauf: „schon eingespielt, nichts geändert“.
do $vs2$
declare
  m_alt constant text := '{md5(alt)}'; m_neu constant text := '{md5(neu)}';
  d text; z text; v_u_vor text; v_u_nach text; v_m_vor jsonb; v_m_nach jsonb; v_w_vor jsonb; v_w_nach jsonb; v_schalter jsonb;
  v_ab jsonb := '[]'::jsonb; v_ab_test int := 0; v_ab_alle int := 0; v_auf jsonb := '{{}}'::jsonb; v_kurz jsonb; r record;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.aufgabe_vtest') is null or to_regprocedure({sq(AV)}) is null
     or to_regprocedure('schule.verstehen_korrektur_art(bigint, bigint, text)') is null or to_regprocedure('schule.test_starten_intern(bigint, jsonb)') is null then
    raise exception 'VTEST-S2 ABBRUCH – nichts geändert: VTEST-S ist nicht eingespielt (aufgabe_vtest, aufgabe_verstehen, verstehen_korrektur_art, test_starten_intern)'; end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(AV)});
  z := case when d = m_alt then 'alt' when d = m_neu then 'neu' else 'sonst' end;
  if z = 'sonst' then
    raise exception 'VTEST-S2 ABBRUCH – nichts geändert: aufgabe_verstehen hat nicht den geprüften Stand (md5 %, erwartet % oder %)', d, m_alt, m_neu; end if;
  select x.wert into v_schalter from schule.regel x where x.schluessel = 'verstehen_test_an';
  -- vorher
  execute {sq(UEBUNG_FP)} into v_u_vor;
  execute {sq(V_MENGE)} into v_m_vor;
  execute {sq(AUSWAHL)} into v_w_vor;
  if z = 'alt' then
    d := pg_get_functiondef(to_regprocedure({sq(AV)}));
    if (length(d) - length(replace(d, {sq(ANKER)}, ''))) / length({sq(ANKER)}) <> 1 then
      raise exception 'VTEST-S2 ABBRUCH – nichts geändert: Stelle in aufgabe_verstehen nicht genau einmal'; end if;
    execute replace(d, {sq(ANKER)}, {sq(ANKER + EIN)});
    execute $vs2x$comment on function schule.aufgabe_verstehen(schule.aufgabe) is {sq(KOMMENTAR)}$vs2x$;
  end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(AV)})) is distinct from m_neu then
    raise exception 'VTEST-S2 ABBRUCH – nichts geändert: Änderung nicht angekommen'; end if;
  -- nachher
  execute {sq(UEBUNG_FP)} into v_u_nach;
  execute {sq(V_MENGE)} into v_m_nach;
  execute {sq(AUSWAHL)} into v_w_nach;
  if v_u_nach is distinct from v_u_vor then
    raise exception 'VTEST-S2 ABBRUCH – nichts geändert: im Übungs-Vorrat hat sich die Verstehens-Einordnung geändert'; end if;
  if exists (select 1 from schule.aufgabe a where a.pool <> 'uebung' and schule.aufgabe_verstehen(a)
              and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)) then
    raise exception 'VTEST-S2 ABBRUCH – nichts geändert: außerhalb der Übung gilt eine Aufgabe ohne Kennzeichen als Verstehen'; end if;
  -- Abweichungen: Aufgaben je Vorrat
  for r in select p.pool, (select coalesce(jsonb_agg(x order by x::bigint), '[]'::jsonb) from jsonb_array_elements(coalesce(v_m_vor->p.pool, '[]'::jsonb)) x
                            where not coalesce(v_m_nach->p.pool, '[]'::jsonb) @> jsonb_build_array(x)) weg,
                   (select coalesce(jsonb_agg(x order by x::bigint), '[]'::jsonb) from jsonb_array_elements(coalesce(v_m_nach->p.pool, '[]'::jsonb)) x
                            where not coalesce(v_m_vor->p.pool, '[]'::jsonb) @> jsonb_build_array(x)) dazu
             from (select jsonb_object_keys(v_m_vor) pool union select jsonb_object_keys(v_m_nach)) p order by 1 loop
    if jsonb_array_length(r.weg) > 0 or jsonb_array_length(r.dazu) > 0 then
      v_auf := v_auf || jsonb_build_object(r.pool, jsonb_build_object('nicht_mehr_verstehen', r.weg, 'neu_verstehen', r.dazu)); end if;
  end loop;
  -- Abweichungen: Auswahl je Kind × Etappe
  for r in select k.key, v_w_vor->k.key vor, v_w_nach->k.key nach, coalesce(l.ist_test, false) ist_test
             from (select jsonb_object_keys(v_w_vor) key union select jsonb_object_keys(v_w_nach)) k
             left join schule.lernender l on l.id = split_part(k.key, ':', 1)::bigint
            where (v_w_vor->k.key) is distinct from (v_w_nach->k.key) order by 1 loop
    v_ab_alle := v_ab_alle + 1;
    if r.ist_test then v_ab_test := v_ab_test + 1; end if;
    v_ab := v_ab || jsonb_build_object('etappe', r.key, 'testkind', r.ist_test, 'vorher', r.vor, 'nachher', r.nach);
  end loop;
  v_kurz := jsonb_build_object('aufgabe_verstehen', case when z = 'alt' then 'geändert' else 'war schon neu' end, 'schalter_verstehen_test_an', v_schalter,
    'etappen_verglichen', (select count(*) from jsonb_object_keys(v_w_nach)), 'auswahl_abweichungen_alle', v_ab_alle, 'auswahl_abweichungen_testkinder', v_ab_test,
    'verstehen_vorher', (select coalesce(jsonb_object_agg(k, jsonb_array_length(v_m_vor->k)), '{{}}'::jsonb) from jsonb_object_keys(v_m_vor) k),
    'verstehen_nachher', (select coalesce(jsonb_object_agg(k, jsonb_array_length(v_m_nach->k)), '{{}}'::jsonb) from jsonb_object_keys(v_m_nach) k),
    'nicht_gekennzeichnet_vorher', (select count(*) from schule.aufgabe a where a.pool <> 'uebung'
                                     and (v_m_vor->a.pool) @> jsonb_build_array(a.id) and not exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = a.id)));
"""
    if probe:
        s += ("  raise exception 'VTEST-S2 PROBELAUF bestanden – % – Aufgaben: % – Auswahl: % – ALLES zurückgerollt (nichts eingespielt)', v_kurz::text, v_auf::text, v_ab::text;\n")
    else:
        s += ("  if z = 'neu' then raise notice 'VTEST-S2 schon eingespielt, nichts geändert – %', v_kurz::text;\n"
              "  else raise notice 'VTEST-S2 eingespielt – % – Aufgaben: % – Auswahl: %', v_kurz::text, v_auf::text, v_ab::text; end if;\n")
    return s + 'end $vs2$;\n'


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'vtest_s2_einspielen.sql': e, AUS / 'vtest_s2_probe.sql': paket(True)}


def main():
    pruefen = '--pruefen' in sys.argv
    falsch = 0
    for pfad, inhalt in dateien().items():
        if pruefen:
            if not pfad.exists() or pfad.read_text(encoding='utf-8') != inhalt:
                print(f'nicht auf dem Stand: {pfad.relative_to(WURZEL)}', file=sys.stderr); falsch += 1
        else:
            pfad.write_text(inhalt, encoding='utf-8')
            print(f'{pfad.relative_to(WURZEL)}  {len(inhalt.encode())} Bytes  md5 {md5(inhalt)}')
    if not pruefen:
        print(f'aufgabe_verstehen alt {md5(av_alt())} -> neu {md5(av_neu())}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
