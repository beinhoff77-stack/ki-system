"""DAUER-S „Die Dauer messen wir ab jetzt“ (Entscheidung des Nutzers 02.12.2026). Schnittstelle: inhalte/plan/dauer-schnittstelle.md.

Erfasst zu jeder Antwort (schule.versuch) die Bearbeitungszeit, die die App mitschickt: neue Spalten dauer_ms (integer, null erlaubt, kein Default, kein
Rückfüllen) und dauer_unterbrochen (boolean, null erlaubt). Weg: Die Edge-Funktion lernen-api legt bei schule_uebung_pruefen und schule_test_antwort die
Felder daten.dauer_ms / daten.dauer_unterbrochen als transaktionslokale Einstellung ab (schule.antwort_dauer, schule.antwort_unterbrochen); ein neuer
BEFORE-INSERT-Trigger an schule.versuch (versuch_dauer) übernimmt sie in die EINE Zeile, die diese Antwort anlegt, prüft sie (ganze Zahl 0 … 3 600 000,
sonst null) und leert die Einstellung. Keine bestehende Funktion wird geändert (die Antwort-Funktionen stehen nicht vollständig im Repo) – damit gilt die
Erfassung für alle Wege, die über diese zwei Aktionen buchen: Übung, Check-in/Wiederholung, Mischkarte, Knobel, Expedition, Nachbessern, Flugtest,
Nachtragstest, Korrektur, Nachtest (Sicherung). Wertung, Sterne, Karten bleiben unberührt.

Erzeugt die Migration supabase/migrations/20261219_dauer_s_antwortdauer.sql und die Pakete
  tools/tests/aus/dauer_probe.sql       Probelauf: ändert, prüft Fälle (je in eigener Untertransaktion) und endet IMMER mit
                                        „DAUER-S PROBELAUF bestanden – …“ nur bei 11 von 11, sonst „… NICHT vollständig (…)“ (unter 600 Zeichen) – ALLES zurückgerollt
  tools/tests/aus/dauer_einspielen.sql  dieselbe Änderung, bleibt bei Erfolg eingespielt
  tools/tests/aus/dauer_md5_lesen.sql   reine SELECT-Abfrage (Stand live)
Weiche: Funktion fehlt -> anlegen, neu -> nichts, sonst Abbruch; Spalten: beide fehlen -> anlegen, beide da (richtiger Typ) -> nichts; Trigger: fehlt ->
anlegen, vorhanden auf der neuen Funktion -> nichts; Mischstand = Abbruch.
Aufruf:  python3 -I tools/tests/dauer_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = MIG / '20261219_dauer_s_antwortdauer.sql'
VD = 'schule.versuch_dauer_merken()'
MAX_MS = 3600000


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def sq(s):
    return "'" + s.replace("'", "''") + "'"


VD_BODY = f"""
declare v_d text := coalesce(current_setting('schule.antwort_dauer', true), ''); v_u text := coalesce(current_setting('schule.antwort_unterbrochen', true), '');
  v_offen text := coalesce(current_setting('schule.antwort_dauer_offen', true), '');
begin
  -- DAUER-S: Bearbeitungszeit der Antwort (von der App über die Edge-Funktion als transaktionslokale Einstellung; '-' = nicht gemessen).
  --          Nur eine ganze Zahl 0 … {MAX_MS} ms wird übernommen, sonst null. Wertung, Sterne, Karten: unberührt.
  if tg_op = 'INSERT' then
    if v_d = '' and v_u = '' then return new; end if;   -- nicht über eine Antwort-Aktion der Edge-Funktion
    new.dauer_ms := case when length(v_d) between 1 and 7 and (v_d collate "C") !~ '[^0-9]' and v_d::int <= {MAX_MS} then v_d::int end;
    new.dauer_unterbrochen := case when v_u in ('true', 'false') then v_u::boolean end;
    -- Gegenprüfung 1351: Gibt es die Testantwort schon, überschreibt test_antwort_intern die vorhandene Zeile (Konfliktzweig) – die vorgeschlagene Zeile
    -- wird dann nicht angelegt. Darum die Werte für GENAU diese Zeile (Kind, Aufgabe, Testsitzung) merken; der Update-Zweig unten übernimmt sie.
    perform set_config('schule.antwort_dauer', '', true), set_config('schule.antwort_unterbrochen', '', true),
            set_config('schule.antwort_dauer_offen', concat_ws('|', new.lernender_id, new.aufgabe_id, coalesce(new.testsitzung_id::text, '')) || '#'
                       || coalesce(new.dauer_ms::text, '') || '#' || coalesce(new.dauer_unterbrochen::text, ''), true);
    return new;
  end if;
  -- UPDATE OF antwort: nur die Zeile dieser Antwort, nur bei einer echten Antwortänderung; dann beide Felder gemeinsam
  if v_offen = '' or split_part(v_offen, '#', 1) <> concat_ws('|', old.lernender_id, old.aufgabe_id, coalesce(old.testsitzung_id::text, '')) then return new; end if;
  if new.antwort is not distinct from old.antwort then return new; end if;   -- unveränderter Wiederholungsaufruf: Dauer bleibt
  new.dauer_ms := nullif(split_part(v_offen, '#', 2), '')::int;
  new.dauer_unterbrochen := nullif(split_part(v_offen, '#', 3), '')::boolean;
  perform set_config('schule.antwort_dauer_offen', '', true);
  return new;
end """
VD_KOPF = "create or replace function schule.versuch_dauer_merken()\n returns trigger language plpgsql set search_path to ''\n"
VD_KOMMENTAR = ('DAUER-S: übernimmt die Bearbeitungszeit (Einstellung schule.antwort_dauer, schule.antwort_unterbrochen) in die neue Antwort-Zeile; '
                'überschreibt test_antwort_intern eine vorhandene Testantwort mit einer geänderten Antwort, werden beide Felder gemeinsam erneuert')
TRIGGER = "create trigger versuch_dauer before insert or update of antwort on schule.versuch for each row execute function schule.versuch_dauer_merken()"
TRIGGER_DEF = 'BEFORE INSERT OR UPDATE OF antwort ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.versuch_dauer_merken()'


def stand():
    assert '$dsx$' not in VD_BODY and '$function$' not in VD_BODY
    return {VD: (None, md5(VD_BODY))}


PROBE_FAELLE = r"""
  -- ---------- nur Probelauf: Fälle am Testkind (jeder in eigener Untertransaktion; danach ohnehin alles zurückgerollt) ----------
  select l.id into v_l from schule.lernender l where l.ist_test order by l.id limit 1;
  select a.id into v_a from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
   where v_l is not null and a.pool = 'uebung' and a.freigegeben and e.status in ('geprueft', 'freigegeben') order by a.id limit 1;
  if v_a is null then
    v_kurz := v_kurz || ' Fälle nicht geprüft (kein Testkind/keine Aufgabe);';
  else
    foreach v_fall in array array['12345|true|12345|true', '0||0|', '3600000|false|3600000|false', '3600001||-|', '-5||-|', '12.5||-|', 'abc|ja|-|-',
                                  '||-|-', 'zweite|-|-|-'] loop
      begin
        perform set_config('schule.antwort_dauer', case when split_part(v_fall, '|', 1) = 'zweite' then '777' else split_part(v_fall, '|', 1) end, true);
        perform set_config('schule.antwort_unterbrochen', split_part(v_fall, '|', 2), true);
        if split_part(v_fall, '|', 1) = 'zweite' then   -- erste Zeile nimmt den Wert, eine zweite Zeile derselben Transaktion nicht
          insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, client_id, antwort) values (v_l, v_a, false, 0, 1, 'dauer-probe-1', '"0"'::jsonb);
        end if;
        insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, client_id, antwort) values (v_l, v_a, false, 0, 1, 'dauer-probe', '"0"'::jsonb)
        returning dauer_ms, dauer_unterbrochen into v_d, v_u;
        if coalesce(v_d::text, '-') = split_part(v_fall, '|', 3) and coalesce(v_u::text, '-') = coalesce(nullif(split_part(v_fall, '|', 4), ''), '-')
           and coalesce(current_setting('schule.antwort_dauer', true), '') = '' then raise exception 'DS_OK'; end if;
        raise exception 'DS_FALSCH|%|% %', v_fall, v_d, v_u;
      exception when others then
        if sqlerrm = 'DS_OK' then n_ok := n_ok + 1;
        elsif sqlerrm like 'DS_FALSCH|%' then v_falsch := v_falsch || sqlerrm;
        else v_nicht := v_nicht || (v_fall || ': ' || left(sqlerrm, 60)); end if;
      end;
    end loop;
    -- Antwortänderung (wie der Konfliktzweig von test_antwort_intern: vorhandene Zeile wird mit neuer Antwort überschrieben) und unveränderter Wiederholungsaufruf
    foreach v_fall in array array['geaendert|4200|false|4200|false', 'gleich|4200|false|1000|true'] loop
      begin
        perform set_config('schule.antwort_dauer', '1000', true), set_config('schule.antwort_unterbrochen', 'true', true);
        insert into schule.versuch (lernender_id, aufgabe_id, richtig, hilfe, anlauf, client_id, antwort) values (v_l, v_a, false, 0, 1, 'dauer-probe', '"1"'::jsonb)
        returning id into v_id;
        -- zweiter Aufruf: die Edge-Funktion setzt die neuen Werte, der Insert-Zweig merkt sie für diese Zeile, der Konfliktzweig überschreibt die Antwort
        perform set_config('schule.antwort_dauer_offen', concat_ws('|', v_l, v_a, '') || '#' || split_part(v_fall, '|', 2) || '#' || split_part(v_fall, '|', 3), true);
        update schule.versuch set antwort = case when split_part(v_fall, '|', 1) = 'geaendert' then '"2"'::jsonb else antwort end, am = clock_timestamp()
         where id = v_id returning dauer_ms, dauer_unterbrochen into v_d, v_u;
        if v_d::text = split_part(v_fall, '|', 4) and v_u::text = split_part(v_fall, '|', 5) then raise exception 'DS_OK'; end if;
        raise exception 'DS_FALSCH|%|% %', v_fall, v_d, v_u;
      exception when others then
        if sqlerrm = 'DS_OK' then n_ok := n_ok + 1;
        elsif sqlerrm like 'DS_FALSCH|%' then v_falsch := v_falsch || sqlerrm;
        else v_nicht := v_nicht || (split_part(v_fall, '|', 1) || ': ' || left(sqlerrm, 60)); end if;
      end;
    end loop;
    if cardinality(v_falsch) > 0 then raise exception 'DAUER-S PROBELAUF ABBRUCH: %', left(array_to_string(v_falsch, ' / '), 800); end if;
  end if;
"""


def paket(probe):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- DAUER-S „Bearbeitungszeit je Antwort“ ({titel}).
-- Erzeugt von tools/tests/dauer_einspielen.py – nicht von Hand ändern. Test: tools/tests/dauer_test.py. Schnittstelle: inhalte/plan/dauer-schnittstelle.md.
-- WAS: schule.versuch + dauer_ms integer (null), dauer_unterbrochen boolean (null) – kein Default, alte Zeilen bleiben null;
--      neu {VD} (md5 {st[VD][1]}) und Trigger versuch_dauer (before insert or update of antwort on schule.versuch):
--      neue Zeile -> Werte übernehmen; geänderte Testantwort (Konfliktzweig in test_antwort_intern) -> beide Felder gemeinsam erneuern;
--      unveränderter Wiederholungsaufruf -> nichts. Andere Zeilen und andere Spalten-Updates: nichts.
--      Keine bestehende Funktion wird geändert. Werte kommen erst, wenn die Edge-Funktion sie setzt (lernen-api, siehe Schnittstelle) und die App sie schickt.
-- Kein DROP, kein DELETE, keine Daten geändert. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s (die Spalten brauchen kurz eine Sperre auf
-- schule.versuch – ohne Default ist das nur eine Katalog-Änderung, kein Umschreiben der Tabelle), statement_timeout 120 s.
do $ds$
declare
  m_vd constant text := '{st[VD][1]}';
  fehler text[] := '{{}}'; z_fn text; z_sp text; z_tr text; d text; n_neu int; n_alt int; v_kurz text := ''; v_ein text; n_zeilen bigint;
  v_l bigint; v_a bigint; v_fall text; v_d int; v_u boolean; v_id bigint; n_ok int := 0; v_falsch text[] := '{{}}'; v_nicht text[] := '{{}}';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.versuch') is null then raise exception 'DAUER-S ABBRUCH – nichts geändert: schule.versuch fehlt'; end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(VD)});
  z_fn := case when d is null then 'alt' when d = m_vd then 'neu' else 'sonst' end;
  if z_fn = 'sonst' then fehler := fehler || format('{VD} ist vorhanden, aber nicht im neuen Stand (md5 %s)', d); end if;
  z_sp := case (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'versuch'
                  and ((c.column_name = 'dauer_ms' and c.data_type = 'integer') or (c.column_name = 'dauer_unterbrochen' and c.data_type = 'boolean'))
                  and c.is_nullable = 'YES' and c.column_default is null)
            when 0 then 'alt' when 2 then 'neu' else 'sonst' end;
  if z_sp = 'alt' and exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'versuch' and c.column_name in ('dauer_ms', 'dauer_unterbrochen')) then z_sp := 'sonst'; end if;
  if z_sp = 'sonst' then fehler := fehler || text 'Spalten dauer_ms/dauer_unterbrochen nur teilweise oder anders vorhanden'; end if;
  z_tr := (select case when t.oid is null then 'alt' when t.tgfoid = to_regprocedure({sq(VD)}) and t.tgenabled <> 'D' and pg_get_triggerdef(t.oid) like {sq('%' + TRIGGER_DEF)} then 'neu' else 'sonst' end
             from (select 1) x left join pg_trigger t on t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_dauer' and not t.tgisinternal);
  if z_tr = 'sonst' then fehler := fehler || text 'Trigger versuch_dauer vorhanden, aber nicht auf der neuen Funktion, abgeschaltet oder anders definiert'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(array[z_fn, z_sp, z_tr]) x where x = 'neu');
    n_alt := (select count(*) from unnest(array[z_fn, z_sp, z_tr]) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: Funktion %s, Spalten %s, Trigger %s', z_fn, z_sp, z_tr); end if;
  end if;
  if cardinality(fehler) > 0 then raise exception 'DAUER-S ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  if n_alt = 0 then
    v_ein := 'schon eingespielt, nichts geändert';
  else
    execute 'alter table schule.versuch add column dauer_ms integer, add column dauer_unterbrochen boolean';
    execute $dsx$comment on column schule.versuch.dauer_ms is 'DAUER-S: Bearbeitungszeit dieser Antwort (dieses Anlaufs) in ms – von der Anzeige bis zum Abschicken, ohne Hintergrund-/Bildschirm-aus-Zeit; 0 … 3 600 000, sonst null; null = nicht gemessen (alte App/alte Zeilen)'$dsx$;
    execute $dsx$comment on column schule.versuch.dauer_unterbrochen is 'DAUER-S: true = während der Bearbeitung war die App im Hintergrund oder der Bildschirm aus (die Zeit fehlt in dauer_ms); null = unbekannt'$dsx$;
    execute $dsx${VD_KOPF}as $function${VD_BODY}$function$
$dsx$;
    execute $dsx$revoke all on function {VD} from public$dsx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $dsx$revoke all on function {VD} from anon$dsx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $dsx$revoke all on function {VD} from authenticated$dsx$; end if;
    execute $dsx$comment on function {VD} is {sq(VD_KOMMENTAR)}$dsx$;
    execute $dsx${TRIGGER}$dsx$;
    v_ein := 'eingespielt';
  end if;
  -- Selbstprüfung: Funktion, Spalten, Trigger im neuen Stand; keine Zeile hat einen Wert (kein Rückfüllen)
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(VD)})) is distinct from m_vd
     or (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'versuch' and c.column_name in ('dauer_ms', 'dauer_unterbrochen') and c.column_default is null) <> 2
     or not exists (select 1 from pg_trigger t where t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_dauer' and t.tgfoid = to_regprocedure({sq(VD)}) and t.tgenabled <> 'D'
                      and pg_get_triggerdef(t.oid) like {sq('%' + TRIGGER_DEF)}) then
    raise exception 'DAUER-S ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  if n_alt > 0 and exists (select 1 from schule.versuch v where v.dauer_ms is not null or v.dauer_unterbrochen is not null) then
    raise exception 'DAUER-S ABBRUCH – nichts geändert: alte Zeilen haben einen Wert'; end if;
  select count(*) into n_zeilen from schule.versuch v where v.dauer_ms is not null;
"""
    if probe:
        s += PROBE_FAELLE
        # Gegenprüfung 1353: „bestanden“ nur bei 11 von 11; sonst „NICHT vollständig“ mit den ungeprüften Fällen (nie „nicht geprüft“ hinter einer Erfolgsmeldung)
        s += ("  raise exception '%', left(format('DAUER-S PROBELAUF %s – %s; %s von 11 Fällen ok%s; Zeilen mit Dauer: %s – ALLES zurückgerollt (nichts eingespielt)',\n"
              "    case when n_ok = 11 then 'bestanden' else 'NICHT vollständig' || case when cardinality(v_nicht) > 0 then ' (nicht geprüft: ' || array_to_string(v_nicht, ', ') || ')' else '' end end,\n"
              "    case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_ok, v_kurz, n_zeilen), 590);\n")
    else:
        s += "  raise notice 'DAUER-S % (Zeilen mit Dauer: %)', v_ein, n_zeilen;\n"
    s += 'end $ds$;\n'
    return s


MD5_LESEN = f"""-- DAUER-S: Stand live gegenlesen (reine SELECT-Abfrage, ändert nichts). Erzeugt von tools/tests/dauer_einspielen.py.
-- Vor dem Einspielen erwartet: keine Zeile.
select 'funktion' art, p.oid::regprocedure::text name, md5(p.prosrc) wert from pg_proc p where p.oid = to_regprocedure({sq(VD)})
union all select 'spalte', c.column_name, c.data_type from information_schema.columns c
 where c.table_schema = 'schule' and c.table_name = 'versuch' and c.column_name in ('dauer_ms', 'dauer_unterbrochen')
union all select 'trigger', t.tgname, t.tgfoid::regprocedure::text from pg_trigger t where t.tgrelid = 'schule.versuch'::regclass and t.tgname = 'versuch_dauer'
order by 1, 2;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'dauer_einspielen.sql': e, AUS / 'dauer_probe.sql': paket(True), AUS / 'dauer_md5_lesen.sql': MD5_LESEN}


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
        print(f'{VD}: neu {stand()[VD][1]}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
