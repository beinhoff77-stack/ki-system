"""UEB-S2H – Härtung der bestehenden Leser des Überblicks: kein gespeicherter JSON-/Textwert (Zähler, Zeiten, Etappenliste, Regelwert, Klasse) löst mehr einen Fehler aus. Setzt UEB-S1/S2 (live) voraus.

Was: NEU drei kleine Hilfsfunktionen (schule.ueb_ganz, schule.ueb_zaehler_zahl, schule.ueb_zeit; nur lesend, werfen nie) und ERSETZT zehn Funktionen an genau den Lese-/Cast-Stellen (Liste und Diff:
  inhalte/plan/ueb-s2h-kette.md): ueb_s2_etappen, ueb_s2_schleifen, ueb_s1_r3, ueb_s1_wdh_tage, reise_karte, rk_d_basis, nachbessern, etappen_alle, stufe_etappen, wd_regel.
  Bei gültigen Werten ist jede Antwort Byte für Byte wie vorher. Ein unzuverlässiger Zähler (zu groß, negativ, Bruch, Text, Boolean, Liste ...) macht NUR die Fragenzahl dieser Wiederholung zu „nicht gezählt“ (null);
  ein ungültiger Zeitpunkt oder eine Nicht-Liste gilt wie „nicht da“. api.schule_reise_karte, ueb_s1_karte, ueb_s2_karte (auch mit UEB-S3) und alle schreibenden Funktionen bleiben unberührt.
Rücknahme: stellt die zehn Funktionen im bisherigen (live) Wortlaut wieder her; die Hilfsfunktionen bleiben ungenutzt (kein DROP).
Bindung: jede der zehn Funktionen muss im Stand ALT (md5(prosrc) live) oder NEU sein, die Hilfsfunktionen fehlen oder sind NEU; sonst Abbruch ohne Änderung. Unabhängig von UEB-S3 (beliebige Reihenfolge).

Erzeugt: supabase/migrations/20270103_ueb_s2h.sql = tools/tests/aus/ueb_s2h_einspielen.sql, ueb_s2h_probe.sql (rollt ALLES zurück), ueb_s2h_ruecknahme.sql, ueb_s2h_lesen.sql, ueb_s2h_vergleich.sql (nur SELECT)
Aufruf:  python3 -I tools/tests/ueb_s2h_einspielen.py [--pruefen]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ueb_s2h_funktionen as F  # noqa: E402
from ueb_s2h_funktionen import md5  # noqa: E402

WURZEL, AUS = F.WURZEL, F.WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20270103_ueb_s2h.sql'
FKT = [(n, f"schule.{n}({F.SIGNATUR[n]})") for n in F.ERSETZT]
HIL = list(F.HILFEN.items())
NACHBARN = ['schule.ueb_s2_karte(boolean, bigint)', 'schule.ueb_s1_karte(boolean, bigint)', 'api.schule_reise_karte(text, jsonb)', 'schule.versuch_wertung(schule.versuch)',
            'schule.karte_ziel(bigint, text)', 'schule.ueb_s2_spruenge(bigint)', 'schule.ueb_s2_wdh_tage(bigint)', 'schule.thema_stufe(bigint, bigint)']
SPALTEN = [('karte_stand', c) for c in ('lernender_id', 'einheit_id', 'lernziel', 'wdh_fragen', 'wdh_erlass', 'landung', 'gezaehlt', 'sitzt', 'sitzt_am')] + [('einheit', 'inhalt'), ('thema', 'klasse_fest'),
          ('regel', 'wert'), ('sterne', 'bezug'), ('wdh_rueckwirkung_sicherung', 'vorher'), ('wdh_zurueckgabe_sicherung', 'vorher'), ('wdh_zurueckgabe_sicherung', 'nachher')]


def sq(s):
    return "'" + s.replace("'", "''") + "'"


def stand():
    return {'alt': F.ALT_MD5, 'neu': F.NEU_MD5, 'hilfe': F.HILFE_MD5}


# Alle Aufrufe, die vorher/nachher verglichen werden (Schlüssel k, SQL q): Leiter-Teile, Kind-Basis, Regeln
AUFRUFE = r"""select 'etappen:' || l.id k, format('select schule.ueb_s2_etappen(%s)', l.id) q from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'schleifen:' || l.id, format('select schule.ueb_s2_schleifen(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'r3:' || l.id, format('select schule.ueb_s1_r3(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'wdh_tage:' || l.id, format('select schule.ueb_s1_wdh_tage(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'karte:' || l.id, format('select schule.reise_karte(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'nachbessern:' || l.id, format('select schule.nachbessern(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'rk_d:' || l.id, format('select schule.rk_d_basis(%s)', l.id) from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id)
    union all select 'stufe:' || x.l || ':' || x.e, format('select to_jsonb(schule.stufe_etappen(%s, %s))', x.l, x.e) from (select distinct ks.lernender_id l, ks.einheit_id e from schule.karte_stand ks) x
    union all select 'alle:' || e.id, format('select to_jsonb(schule.etappen_alle(%s))', e.id) from schule.einheit e
    union all select 'regel:' || rg.schluessel, format('select to_jsonb(schule.wd_regel(%L, 7))', rg.schluessel) from schule.regel rg"""


def paket(probe):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- UEB-S2H – Härtung der Überblick-Leser: kein gespeicherter Wert löst mehr einen Fehler aus ({titel}). Setzt UEB-S1 und UEB-S2 voraus; unabhängig von UEB-S3.
-- Erzeugt von tools/tests/ueb_s2h_einspielen.py – nicht von Hand ändern. Test: tools/tests/ueb_s2h_test.py. Inventar und Diff: inhalte/plan/ueb-s2h-kette.md.
-- Neu (nur lesen, werfen nie): {', '.join(f"{k} (md5(prosrc) {F.HILFE_MD5[k]})" for k, _ in HIL)}.
-- Ersetzt zehn Funktionen (md5(prosrc) ALT live -> NEU): {'; '.join(f"{n} {F.ALT_MD5[n]} -> {F.NEU_MD5[n]}" for n, _ in FKT)}.
-- Unberührt: api.schule_reise_karte, ueb_s1_karte, ueb_s2_karte, alle schreibenden Funktionen, Regeln, Tabellen, Edge. Kein Index. MD5 hier = md5(prosrc), nicht md5(pg_get_functiondef).
-- Weiche je Funktion: ALT -> einbauen; NEU -> nichts; sonst Abbruch ohne Änderung. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Kein DROP, kein DELETE, kein Trigger, keine Daten geändert.
-- Selbstprüfung im Paket: für alle Kinder (aktiv oder mit Karten) werden vorher und nachher alle geänderten Lesepfade aufgerufen; war vorher kein Fehler, muss die Antwort IDENTISCH sein; nachher darf nichts werfen.
do $ub2h$
declare fehler text[] := '{{}}'; d text; r record; v_x jsonb; v_vor jsonb := '{{}}'::jsonb; v_nach jsonb; v_n int := 0; v_gl int := 0; v_vf int := 0; v_fm text[] := '{{}}'; v_ab text := ''; zs text; v_auff bigint[] := '{{}}'; v_sk int := 0;
  v_api0 text; v_s1_0 text; v_k20 text; v_neu boolean := false; v_alt boolean := false;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '240s', true);
  foreach d in array array[{', '.join(sq(f) for _, f in FKT)}, {', '.join(sq(f) for f in NACHBARN)}] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if exists (select 1 from (values {', '.join(f"({sq(t)}, {sq(c)})" for t, c in SPALTEN)}) c(t, s)
              where not exists (select 1 from information_schema.columns x where x.table_schema = 'schule' and x.table_name = c.t and x.column_name = c.s)) then
    fehler := fehler || text 'Voraussetzung fehlt: Spalten (karte_stand, einheit, thema, regel, sterne, Sicherungstabellen)'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S2H ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
"""
    for n, f in FKT:
        s += f"""  zs := case when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(F.ALT_MD5[n])} then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(F.NEU_MD5[n])} then 'neu' else 'sonst' end;
  if zs = 'sonst' then fehler := fehler || text '{f} weder im UEB-S2-Stand (live) noch im UEB-S2H-Stand'; end if;
  if zs = 'alt' then v_alt := true; else v_neu := true; end if;
"""
    for k, _ in HIL:
        s += f"""  zs := case when to_regprocedure({sq(k)}) is null then 'fehlt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(k)})) = {sq(F.HILFE_MD5[k])} then 'neu' else 'sonst' end;
  if zs = 'sonst' then fehler := fehler || text '{k} vorhanden, aber nicht im geprüften Stand'; end if;
"""
    s += f"""  if cardinality(fehler) > 0 then raise exception 'UEB-S2H ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  v_api0 := md5(pg_get_functiondef(to_regprocedure({sq('api.schule_reise_karte(text, jsonb)')})));
  v_s1_0 := md5(pg_get_functiondef(to_regprocedure({sq('schule.ueb_s1_karte(boolean, bigint)')})));
  v_k20 := md5(pg_get_functiondef(to_regprocedure({sq('schule.ueb_s2_karte(boolean, bigint)')})));
  -- Vorher: alle Lesepfade (ein Fehler wird nur vermerkt, nicht weitergegeben)
  if v_alt then
    for r in {AUFRUFE} loop
      begin execute r.q into v_x; v_vor := v_vor || jsonb_build_object(r.k, coalesce(v_x, 'null'::jsonb));
      exception when others then v_vor := v_vor || jsonb_build_object(r.k, jsonb_build_object('__fehler', sqlerrm)); v_vf := v_vf + 1; v_fm := v_fm || (r.k || ': ' || sqlerrm);
      end;
    end loop;
  end if;
  if not v_alt then v_ab := 'schon eingespielt, nichts geändert';
  else
    v_ab := 'eingespielt';
"""
    for k, h in HIL:
        s += f"""    execute $ux${h['kopf']}as $function$""" + h['text'] + f"""$function$
$ux$;
    execute $ux$revoke all on function {k} from public$ux$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function {k} from anon$ux$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function {k} from authenticated$ux$; end if;
    execute $ux$comment on function {k} is {sq(h['komm'])}$ux$;
"""
    for n, f in FKT:
        s += f"""    if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(F.ALT_MD5[n])} then
      execute $ux${F.KOPF[n]}AS $function$""" + F.NEU[n] + """$function$
$ux$;
    end if;
"""
    s += f"""  end if;
  -- Selbstprüfung
"""
    for n, f in FKT:
        s += f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(F.NEU_MD5[n])} then raise exception 'UEB-S2H ABBRUCH – nichts geändert: {f} nicht umgestellt'; end if;
"""
    for k, _ in HIL:
        s += f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(k)})) is distinct from {sq(F.HILFE_MD5[k])} then raise exception 'UEB-S2H ABBRUCH – nichts geändert: {k} nicht im Stand'; end if;
"""
    s += f"""  if md5(pg_get_functiondef(to_regprocedure({sq('api.schule_reise_karte(text, jsonb)')}))) <> v_api0 or md5(pg_get_functiondef(to_regprocedure({sq('schule.ueb_s1_karte(boolean, bigint)')}))) <> v_s1_0
     or md5(pg_get_functiondef(to_regprocedure({sq('schule.ueb_s2_karte(boolean, bigint)')}))) <> v_k20 then
    raise exception 'UEB-S2H ABBRUCH – nichts geändert: api/ueb_s1_karte/ueb_s2_karte haben sich geändert'; end if;
  -- Kinder mit unzuverlässigem Zähler (ein Feld richtig/falsch/tipp einer Wiederholung ist keine Zahl 0 bis 1 000 000)
  v_auff := coalesce((select array_agg(distinct ks.lernender_id) from schule.karte_stand ks cross join lateral jsonb_each(case when jsonb_typeof(ks.wdh_fragen) = 'object' then ks.wdh_fragen else '{{}}'::jsonb end) x
                       where jsonb_typeof(x.value) = 'object' and (schule.ueb_zaehler_zahl(x.value->'richtig') is null or schule.ueb_zaehler_zahl(x.value->'falsch') is null or schule.ueb_zaehler_zahl(x.value->'tipp') is null)), '{{}}');
  -- Nachher: nichts wirft; war vorher kein Fehler, ist die Antwort identisch
  for r in {AUFRUFE} loop
    begin execute r.q into v_x;
    exception when others then raise exception 'UEB-S2H ABBRUCH – nichts geändert: % wirft nach der Härtung: %', r.k, sqlerrm;
    end;
    v_n := v_n + 1;
    if v_alt then
      if v_vor->r.k ? '__fehler' then null;
      elsif (v_vor->r.k) is distinct from coalesce(v_x, 'null'::jsonb) then
        -- erlaubt NUR: Fragenzahl/Schleifen eines Kindes mit unzuverlässigem Zähler (die alte Funktion hat dort einen kaputten Wert still mitgerechnet, z. B. -1); alles andere muss identisch sein
        if split_part(r.k, ':', 1) in ('etappen', 'schleifen') and split_part(r.k, ':', 2)::bigint = any(v_auff) then v_sk := v_sk + 1;
        else raise exception 'UEB-S2H ABBRUCH – nichts geändert: % hat sich verändert (war fehlerfrei)', r.k; end if;
      else v_gl := v_gl + 1; end if;
    end if;
  end loop;
  for r in select l.id from schule.lernender l where l.aktiv or exists (select 1 from schule.karte_stand ks where ks.lernender_id = l.id) order by l.id loop
    begin
      v_x := schule.ueb_s2_karte(true, r.id);
      if schule.ueb_s2_karte(false, r.id) is distinct from schule.reise_karte(r.id) then raise exception 'Kind-Ansicht von Kind % weicht von reise_karte ab', r.id; end if;
    exception when others then raise exception 'UEB-S2H ABBRUCH – nichts geändert: ueb_s2_karte für Kind % wirft oder weicht ab: %', r.id, sqlerrm;
    end;
  end loop;
  v_ab := format('%s; Aufrufe nachher %s ohne Fehler; vorher identisch %s, vorher mit Fehler %s (jetzt ohne)%s; Kinder mit unzuverlässigem Zähler %s (dort nur Fragenzahl/Schleifen anders: %s Antworten)%s; md5(prosrc) alt -> neu: {'; '.join(f"{n} {F.ALT_MD5[n][:8]} -> {F.NEU_MD5[n][:8]}" for n, _ in FKT)}',
                 v_ab, v_n, v_gl, v_vf, case when v_vf > 0 then ' [' || left(array_to_string(v_fm, ' | '), 500) || ']' else '' end, cardinality(v_auff), v_sk, '');
"""
    if probe:
        s += "  raise exception '%', left(format('UEB-S2H PROBELAUF bestanden, ALLES zurückgerollt – %s', v_ab), 2500);\n"
    else:
        s += "  raise notice 'UEB-S2H %', v_ab;\n"
    return s + 'end $ub2h$;\n'


def ruecknahme():
    s = f"""-- UEB-S2H RÜCKNAHME – die zehn Funktionen zurück im bisherigen (live) Wortlaut (md5(prosrc) NEU -> ALT, siehe ueb_s2h_einspielen.sql).
-- Erzeugt von tools/tests/ueb_s2h_einspielen.py. Bleiben (kein DROP): schule.ueb_ganz, schule.ueb_zaehler_zahl, schule.ueb_zeit – danach ungenutzt. Unabhängig von UEB-S3.
-- Weiche je Funktion: NEU -> zurück; ALT -> nichts; sonst Abbruch ohne Änderung. Eine do-Anweisung, lock_timeout 3 s. Kein DROP, kein DELETE.
do $ub2hr$
declare fehler text[] := '{{}}'; zs text; n_z int := 0;
begin
  perform set_config('lock_timeout', '3s', true);
"""
    for n, f in FKT:
        s += f"""  zs := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)}));
  if zs is null then fehler := fehler || text '{f} fehlt'; elsif zs not in ({sq(F.NEU_MD5[n])}, {sq(F.ALT_MD5[n])}) then fehler := fehler || text '{f} weder im UEB-S2H- noch im UEB-S2-Stand'; end if;
"""
    s += "  if cardinality(fehler) > 0 then raise exception 'UEB-S2H RÜCKNAHME ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;\n"
    for n, f in FKT:
        s += f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(F.NEU_MD5[n])} then
    execute $ux${F.KOPF[n]}AS $function$""" + F.ALT[n] + f"""$function$
$ux$;
    n_z := n_z + 1;
  end if;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) <> {sq(F.ALT_MD5[n])} then raise exception 'UEB-S2H RÜCKNAHME ABBRUCH – nichts geändert: {f} nicht zurückgestellt'; end if;
"""
    s += "  raise notice 'UEB-S2H Rücknahme: % Funktionen zurückgestellt (0 = war schon zurückgenommen)', n_z;\nend $ub2hr$;\n"
    return s


def lesen():
    fs = ', '.join(sq(f) for _, f in FKT)
    hs = ', '.join(sq(k) for k, _ in HIL)
    return f"""-- UEB-S2H: Stand vor dem Einspielen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/ueb_s2h_einspielen.py.
-- Erwartet: je Funktion md5_prosrc = ALT (siehe ueb_s2h_einspielen.sql, Kopfzeilen); Hilfsfunktionen noch nicht vorhanden; fehlende_funktionen leer.
select jsonb_build_object(
  'funktionen', (select coalesce(jsonb_object_agg(f, jsonb_build_object('md5_prosrc', md5(p.prosrc), 'md5_funktionstext', md5(pg_get_functiondef(p.oid)))), '{{}}'::jsonb) from unnest(array[{fs}]) f join pg_proc p on p.oid = to_regprocedure(f)),
  'erwartet_alt', {sq(str({n: F.ALT_MD5[n] for n, _ in FKT}).replace("'", '"'))},
  'fehlende_funktionen', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array[{fs}, {', '.join(sq(f) for f in NACHBARN)}]) f where to_regprocedure(f) is null),
  'hilfsfunktionen_vorhanden', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array[{hs}]) f where to_regprocedure(f) is not null),
  'kinder', (select count(*) from schule.lernender l where l.aktiv)
)::text ueb_s2h;
"""


def dateien():
    e = paket(False)
    from ueb_s2h_vergleich import vergleich
    return {MIGRATION: e, AUS / 'ueb_s2h_einspielen.sql': e, AUS / 'ueb_s2h_probe.sql': paket(True), AUS / 'ueb_s2h_ruecknahme.sql': ruecknahme(), AUS / 'ueb_s2h_lesen.sql': lesen(),
            AUS / 'ueb_s2h_vergleich.sql': vergleich()}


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
