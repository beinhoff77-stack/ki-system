"""SACHPFLICHT – Paket-Entwurf (17.12.2026): Regel anwenden_pflicht 0 -> 1 (Einschalten) und 1 -> 0 (Rücknahme), samt Text der EINEN Katalogzeile.
NUR ENTWURF: nichts eingespielt, nichts gepusht. Muster: tools/tests/stufe3_einschalten_v2.py (Schalter-Paket) und die h3_luecken-Pakete (v_probe, Fingerabdrücke).
Erzeugt in diesem Ordner:
  sachpflicht_einschalten.sql / sachpflicht_einschalten_probe.sql     (unterscheiden sich nur in v_probe)
  sachpflicht_ruecknahme.sql  / sachpflicht_ruecknahme_probe.sql      (unterscheiden sich nur in v_probe)
Aufruf: python3 -I erzeugen.py [--pruefen]
Bindungen (md5 des Funktionstextes, gelesen aus der echten Datenbank am 17.12.2026, nur SELECT):
"""
import hashlib
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
KEY = 'anwenden_pflicht'
# kleine Regel-Funktionen: fest gebunden (sie SIND die Regel)
MD5 = [
    ('schule.karte_anwenden_pflicht(schule.karte_stand, bigint, text)', '898b0fd05ad1623afb913321d3976b05'),
    ('schule.karte_anwenden_noetig(bigint, text)', '6e1ae98b21faed338e7c5a1af12e5860'),
    ('schule.karte_anwenden_ok(schule.karte_stand)', 'edf9dc24505dc38c350325c07da8742a'),
    ('schule.aufgabe_anwenden(schule.aufgabe)', 'd0e351771c3b700756f412bec18368a0'),
    ('schule.aufgabe_zaehlt(schule.aufgabe)', 'd0acd1fcd29eb0ce9e66ed7a7764b3fe'),
    ('schule.karte_landet(schule.karte_stand)', 'ec70b75fe167055b90990ad413d16bbd'),
    ('schule.wd_regel(text, integer)', 'b2e045da0269f7c06d0c89e96fea1dcf'),
]
EINST = [('schule.einst_lesen()', '5f28b5757c2c35c5814626710917db4a'), ('schule.einst_regel_geaendert()', '6a5f10cd9d5cdd43f068fea30ad622b9')]
KB = 'schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'
ES = 'schule.etappen_stand(bigint, bigint)'
UP = 'schule.uebung_pruefen_intern(bigint, jsonb)'
# große Funktionen: nur die Stelle gebunden (sie ändern sich durch andere Pakete; das Paket soll dann nicht unnötig brechen)
KB_STELLE = 'elsif not v_war_gelandet and schule.karte_landet(k) then'
FELD_STELLE = "''anwenden_noetig'', schule.karte_anwenden_pflicht(k, "
OK_STELLE = "''anwenden_ok'', "
ZEILE_ALT = '00eff0fbcf739354d85bf431a070f91d'   # md5((to_jsonb(zeile) - 'revision' - 'geaendert_am')::text) live 17.12.2026
ZEILE_NEU = '3462335a1bc15e213c4f1644db19b229'   # dieselbe Zeile mit heutiger_wert 1 und anmerkung (auf der echten Datenbank nur gerechnet, nicht geschrieben)
HINWEIS_MD5 = 'a6572dc550cbd755c13bfebc148fd088'  # md5(schule.regel.hinweis) dieser Zeile live 17.12.2026 – bleibt unverändert
ANM = 'Eingeschaltet (Wert 1) über das eigene Einschalt-Paket, nicht über die Seite. Zurück auf 0 nur über das eigene Rücknahme-Paket.'
ROW = f"(select md5((to_jsonb(c) - 'revision' - 'geaendert_am')::text) from schule.regel_katalog c where c.schluessel = '{KEY}')"
REST = f"(select md5(coalesce(string_agg(to_jsonb(c)::text, '|' order by c.schluessel collate \"C\"), '')) from schule.regel_katalog c where c.schluessel is distinct from '{KEY}')"
REG = f"(select md5(coalesce(string_agg(r.schluessel || '=' || r.wert::text || '=' || coalesce(r.hinweis, ''), '|' order by r.schluessel collate \"C\"), '')) from schule.regel r where r.schluessel is distinct from '{KEY}')"
PROT = f"(select count(*) from schule.regel_protokoll p where p.schluessel = '{KEY}')"
TRG = 'CREATE TRIGGER regel_einst_revision AFTER INSERT OR DELETE OR UPDATE ON schule.regel FOR EACH ROW EXECUTE FUNCTION schule.einst_regel_geaendert()'
SACH = "a.typ in ('einkleidung', 'transfer', 'pruefung')"
ZAEHLT = "a.pool = 'uebung' and a.freigegeben and a.zaehlt is distinct from 'nein'"


def q(s):
    return s.replace("'", "''")


def kopf_pruefung(T):
    namen = ["('aufgabe', to_regclass('schule.aufgabe')::oid)", "('einheit', to_regclass('schule.einheit')::oid)", "('karte_stand', to_regclass('schule.karte_stand')::oid)",
             "('lernender', to_regclass('schule.lernender')::oid)", "('regel', to_regclass('schule.regel')::oid)", "('regel_katalog', to_regclass('schule.regel_katalog')::oid)",
             "('regel_protokoll', to_regclass('schule.regel_protokoll')::oid)"]
    for f, _ in MD5 + EINST:
        namen.append(f"('{f.split('(')[0].split('.')[1]}', to_regprocedure('{f}')::oid)")
    for f in (KB, ES, UP, 'schule.karte_verstehen_pflicht(schule.karte_stand, bigint, bigint, text)', 'schule.karte_ziel(bigint, text)'):
        namen.append(f"('{f.split('(')[0].split('.')[1]}', to_regprocedure('{f}')::oid)")
    md5 = '\n'.join(f"  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure('{f}')) is distinct from '{m}' then fehler := fehler || text '{f.split('(')[0]} nicht im geprüften Stand'; end if;" for f, m in MD5)
    einst = ', '.join(f"('{f}', '{m}')" for f, m in EINST)
    return f"""  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_fehlt := (select string_agg(b.n, ', ') from (values {', '.join(namen)}) b(n, o) where b.o is null);
  if v_fehlt is not null then raise exception '{T} ABBRUCH – nichts geändert: fehlt: %', v_fehlt; end if;
  v_w := (select r.wert from schule.regel r where r.schluessel = '{KEY}');
{md5}
  d_kb := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('{KB}'));
  d_es := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('{ES}'));
  d_up := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('{UP}'));
  if ((length(d_kb) - length(replace(d_kb, '{KB_STELLE}', ''))) / {len(KB_STELLE)}) is distinct from 1 then fehler := fehler || text 'karte_buchen ruft die gemeinsame Landeregel nicht genau einmal an der geprüften Stelle'; end if;
  if coalesce(position('{FELD_STELLE}' in d_es), 0) = 0 or coalesce(position('{OK_STELLE}' in d_es), 0) = 0 then fehler := fehler || text 'etappen_stand liefert anwenden_noetig/anwenden_ok nicht mehr wie geprüft'; end if;
  if coalesce(position('{FELD_STELLE}' in d_up), 0) = 0 or coalesce(position('{OK_STELLE}' in d_up), 0) = 0 then fehler := fehler || text 'uebung_pruefen_intern liefert anwenden_noetig/anwenden_ok nicht mehr wie geprüft'; end if;
  if v_w is null or v_w not in ('0'::jsonb, '1'::jsonb) then fehler := fehler || format('Regel {KEY} fehlt oder unerwarteter Wert %s', v_w); end if;
  if (select md5(r.hinweis) from schule.regel r where r.schluessel = '{KEY}') is distinct from '{HINWEIS_MD5}' then fehler := fehler || text 'Hinweistext der Regel {KEY} nicht wie geprüft'; end if;
  if cardinality(fehler) > 0 then raise exception '{T} ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if exists (select 1 from (values {einst}) b(f, m) where (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure(b.f)) is distinct from b.m)
     or (select count(*) from pg_trigger t where t.tgrelid = 'schule.regel'::regclass and t.tgname = 'regel_einst_revision' and t.tgenabled = 'O' and not t.tgisinternal and t.tgfoid = to_regprocedure('schule.einst_regel_geaendert()')
         and pg_get_triggerdef(t.oid) = '{TRG}') is distinct from 1
     or exists (select 1 from pg_trigger t where t.tgrelid = 'schule.regel_katalog'::regclass and not t.tgisinternal) then
    raise exception '{T} ABBRUCH – nichts geändert: Einstellungs-Funktionen oder Auslöser regel_einst_revision nicht im geprüften Stand'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel_katalog c where c.schluessel = '{KEY}' for update;
  if (select count(*) from schule.regel_katalog c where c.schluessel = '{KEY}' and not c.schreibbar) is distinct from 1 then
    raise exception '{T} ABBRUCH – nichts geändert: Katalogzeile {KEY} fehlt oder ist über die Seite schreibbar'; end if;
  v_z := case {ROW} when '{ZEILE_ALT}' then 'alt' when '{ZEILE_NEU}' then 'neu' else 'abweichend' end;
  if v_z is distinct from 'alt' and v_z is distinct from 'neu' then raise exception '{T} ABBRUCH – nichts geändert: Katalogzeile {KEY} weder wie live (17.12.2026) noch wie vom Paket'; end if;
  v_rev0 := (select c.revision from schule.regel_katalog c where c.schluessel = '{KEY}'); v_kat0 := (select count(*) from schule.regel_katalog); v_rest0 := {REST}; v_reg0 := {REG}; v_prot0 := {PROT};
  v_karten0 := (select md5(coalesce(string_agg(to_jsonb(s)::text, '|' order by s.lernender_id, s.einheit_id, s.lernziel), '')) from schule.karte_stand s);"""


def selbst(T, alt, neu, zeile, was):
    return f"""    if (select c.revision from schule.regel_katalog c where c.schluessel = '{KEY}') is distinct from v_rev0 + 1 or {PROT} is distinct from v_prot0 + 1 or (select count(*) from schule.regel_katalog) is distinct from v_kat0 or {REST} is distinct from v_rest0 or {REG} is distinct from v_reg0 or {ROW} is distinct from '{zeile}'
       or (select md5(r.hinweis) from schule.regel r where r.schluessel = '{KEY}') is distinct from '{HINWEIS_MD5}'
       or not exists (select 1 from schule.regel_protokoll p where p.schluessel = '{KEY}' and p.alt = '{{"w": {alt}}}'::jsonb and p.neu = '{{"w": {neu}}}'::jsonb and p.revision_nachher = v_rev0 + 1 and p.im_katalog) then
      raise exception '{T} ABBRUCH – nichts geändert: Selbstprüfung (Revision +1, Protokoll, Katalog-Rest, Regel-Rest, {was}) nicht bestanden'; end if;"""


# Lesende Wirkungsprüfung an einer gedachten Karte (kein Schreiben): alles für die Landung beisammen, nur die Sachaufgabe nicht
def gedachte_karte(T, an):
    erwartet = ("""  if schule.karte_anwenden_pflicht(v_k, v_e, v_lz) is distinct from true or schule.karte_landet(v_k) is distinct from false then
    raise exception '@T@ ABBRUCH – nichts geändert: Wirkung: Karte ohne Sachaufgabe landet trotz Schalter 1 (Etappe %/%)', v_e, v_lz; end if;
  v_k.sitzt_am := now();   -- früher gelandet, wieder offen: Pflicht gilt nicht
  if schule.karte_anwenden_pflicht(v_k, v_e, v_lz) is distinct from false then raise exception '@T@ ABBRUCH – nichts geändert: Wirkung: Pflicht gilt für eine wieder geöffnete Karte'; end if;
  v_k.sitzt_am := null; v_k.gezaehlt := jsonb_build_object(v_s::text, now());   -- mit gezählter Sachaufgabe
  if schule.karte_anwenden_ok(v_k) is distinct from true or (not v_vs and schule.karte_landet(v_k) is distinct from true) then
    raise exception '@T@ ABBRUCH – nichts geändert: Wirkung: Karte mit gezählter Sachaufgabe landet nicht (Etappe %/%)', v_e, v_lz; end if;""" if an else
                """  if schule.karte_anwenden_pflicht(v_k, v_e, v_lz) is distinct from false or (not v_vs and schule.karte_landet(v_k) is distinct from true) then
    raise exception '@T@ ABBRUCH – nichts geändert: Wirkung: Karte ohne Sachaufgabe landet bei Schalter 0 nicht (Etappe %/%)', v_e, v_lz; end if;""").replace('@T@', T)
    return f"""  select l.id into v_l from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1;
  select a.einheit_id, a.variante_gruppe, min(a.id) filter (where {SACH}), min(a.id) filter (where not coalesce({SACH}, false))
    into v_e, v_lz, v_s, v_o
    from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
   where {ZAEHLT} and e.status = 'freigegeben'
   group by a.einheit_id, a.variante_gruppe
  having count(*) filter (where {SACH}) > 0 and count(*) filter (where not coalesce({SACH}, false)) > 0
   order by a.einheit_id, a.variante_gruppe limit 1;
  if v_e is null or v_s is null or v_o is null then raise exception '{T} ABBRUCH – nichts geändert: Wirkungsprüfung nicht möglich (keine freigegebene Etappe mit Sachaufgabe und anderer Aufgabe)'; end if;
  v_ziel := schule.karte_ziel(v_e, v_lz);
  v_k.lernender_id := coalesce(v_l, 0); v_k.einheit_id := v_e; v_k.lernziel := v_lz; v_k.sitzt := false; v_k.sitzt_am := null; v_k.eigene_loesungen := v_ziel;
  v_k.typen := array['probe_a', 'probe_b']; v_k.schwer_ok := true; v_k.folge := 3; v_k.gezaehlt := '{{}}'::jsonb;
  v_vs := schule.karte_verstehen_pflicht(v_k, v_k.lernender_id, v_e, v_lz);   -- nur falls die Verstehens-Regel für diese Karte gilt: Landung dann nicht geprüft
{erwartet}"""


ZAHLEN = f"""  select count(*), count(*) filter (where x.n_sach = 1), count(*) filter (where x.s_min = 3) into n_et, n_1, n_s3
    from (select count(*) filter (where {SACH}) n_sach, min(a.stufe) filter (where {SACH}) s_min
            from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id where {ZAEHLT} and e.status = 'freigegeben' group by a.einheit_id, a.variante_gruppe) x where x.n_sach > 0;
  n_off := (select count(*) from schule.karte_stand s join schule.lernender l on l.id = s.lernender_id where not l.ist_test and not coalesce(s.sitzt, false) and s.sitzt_am is null
             and coalesce(s.eigene_loesungen, 0) > 0 and schule.karte_anwenden_noetig(s.einheit_id, s.lernziel) and not schule.karte_anwenden_ok(s));"""


def sql_einschalten(probe):
    T = 'SACHPFLICHT EINSCHALTEN'
    return f"""-- SACHPFLICHT EINSCHALTEN – Regel {KEY} 0 -> 1 („Eine Etappe landet erst mit einer gezählten Sachaufgabe“) samt Text der EINEN Katalogzeile. {'PROBELAUF (v_probe := true): rollt ALLES zurück.' if probe else 'EINSPIELEN (v_probe := false). Der Probelauf ist dieselbe Datei mit v_probe := true.'}
-- ENTWURF vom 17.12.2026, erzeugt von erzeugen.py. NUR NACH ausdrücklichem Satz des Nutzers. Vorher: App mit „Eine Sachaufgabe fehlt noch“ live, Info-Seite angepasst (siehe Bericht des Helfers vom 17.12.2026).
-- Gilt für: nie gelandete Etappen (sitzt_am leer, nicht sitzt) mit mindestens einer freigegebenen, zählenden Übung vom Typ einkleidung/transfer/pruefung. Gelandetes, Gesetztes und wieder Geöffnetes bleibt unberührt.
-- Bindungen: 7 Regel-Funktionen per md5; karte_buchen, etappen_stand, uebung_pruefen_intern nur an der Stelle; Einstellungs-Funktionen und Auslöser regel_einst_revision wie live; Katalogzeile wie live (alt) oder wie vom Paket (neu).
-- Weiche: Wert 0 und Text alt -> 1 und neuer Text; Wert 1 und Text neu -> nichts geändert; sonst Abbruch. Revision und Protokollzeile schreibt der Auslöser. Kein DROP, kein DELETE, keine Karte wird geändert.
-- Eine do-Anweisung = eine Transaktion; lock_timeout 3 s; keine Untertransaktion, kein EXECUTE. Rücknahme: sachpflicht_ruecknahme.sql.
do $sp$
declare
  v_probe boolean := {'true' if probe else 'false'};
  fehler text[] := '{{}}'; v_fehlt text; d_kb text; d_es text; d_up text; v_w jsonb; v_z text; n int; v_kurz text;
  v_rev0 int; v_kat0 int; v_rest0 text; v_reg0 text; v_prot0 int; v_karten0 text;
  v_l bigint; v_e bigint; v_lz text; v_s bigint; v_o bigint; v_ziel int; v_vs boolean; v_k schule.karte_stand; n_et int; n_1 int; n_s3 int; n_off int;
begin
{kopf_pruefung(T)}
  if v_w is not distinct from '1'::jsonb and v_z is not distinct from 'neu' then v_kurz := 'schon eingeschaltet, nichts geändert';
  elsif v_w is not distinct from '1'::jsonb or v_z is not distinct from 'neu' then raise exception '{T} ABBRUCH – nichts geändert: Schalter und Katalogtext passen nicht zusammen (Schalter %, Text %)', v_w, v_z;
  else
    update schule.regel set wert = '1'::jsonb where schluessel = '{KEY}' and wert = '0'::jsonb;
    get diagnostics n = row_count;
    if n is distinct from 1 then raise exception '{T} ABBRUCH – nichts geändert: Regel nicht genau einmal geändert'; end if;
    update schule.regel_katalog c set info = c.info || jsonb_build_object('heutiger_wert', 1, 'anmerkung', '{q(ANM)}') where c.schluessel = '{KEY}' and not (c.info ? 'anmerkung') and c.info->'heutiger_wert' = '0'::jsonb;
    get diagnostics n = row_count;
    if n is distinct from 1 then raise exception '{T} ABBRUCH – nichts geändert: Katalogzeile nicht genau einmal geändert'; end if;
{selbst(T, 0, 1, ZEILE_NEU, 'neue Zeile')}
    v_kurz := 'eingeschaltet';
  end if;
  -- Selbstprüfung: Regel wirkt, Seiten-Lesefunktion zeigt Wert und Text, keine Karte geändert
  if schule.wd_regel('{KEY}', 0) is distinct from 1 then raise exception '{T} ABBRUCH – nichts geändert: Schalter nicht 1'; end if;
  if (select count(*) from jsonb_array_elements(schule.einst_lesen()->'regeln') e where e->>'schluessel' = '{KEY}' and e->'wert' = '1'::jsonb and e->'heutiger_wert' = '1'::jsonb) is distinct from 1 then
    raise exception '{T} ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt den Wert nicht wie erwartet'; end if;
{gedachte_karte(T, True)}
  if (select md5(coalesce(string_agg(to_jsonb(s)::text, '|' order by s.lernender_id, s.einheit_id, s.lernziel), '')) from schule.karte_stand s) is distinct from v_karten0 then
    raise exception '{T} ABBRUCH – nichts geändert: Lernstände (karte_stand) haben sich geändert'; end if;
{ZAHLEN}
  v_kurz := format('%s; Schalter %s; %s Etappen mit Pflicht (davon %s mit nur einer Sachaufgabe, %s mit Sachaufgaben nur auf Stufe 3); %s begonnene, nie gelandete Karten echter Kinder brauchen jetzt noch eine Sachaufgabe',
                   v_kurz, schule.wd_regel('{KEY}', 0), n_et, n_1, n_s3, n_off);
  if v_probe then
    -- nur Probelauf: echte Buchung am Testkonto (wird mit zurückgerollt). Karte: alles beisammen, nur die Sachaufgabe nicht.
    if v_l is null then raise exception '{T} PROBELAUF ABBRUCH – nichts geändert: kein aktives Testkonto für die Buchungsprobe'; end if;
    if v_vs then raise exception '{T} PROBELAUF ABBRUCH – nichts geändert: Buchungsprobe nicht möglich (Verstehens-Regel gilt für das Testkonto)'; end if;
    insert into schule.karte_stand (lernender_id, einheit_id, lernziel) values (v_l, v_e, v_lz) on conflict (lernender_id, einheit_id, lernziel) do nothing;
    update schule.karte_stand s set sitzt = false, sitzt_am = null, gesetzt_am = null, geoeffnet_am = null, eigene_loesungen = v_ziel, typen = array['probe_a', 'probe_b'], schwer_ok = true,
           folge = 3, fehler_folge = 0, gezaehlt = '{{}}'::jsonb
     where s.lernender_id = v_l and s.einheit_id = v_e and s.lernziel = v_lz;
    perform schule.karte_buchen(v_l, v_o, true, 0::smallint, clock_timestamp());   -- andere Aufgabe, eigene richtige Lösung: darf NICHT landen
    if (select s.sitzt from schule.karte_stand s where s.lernender_id = v_l and s.einheit_id = v_e and s.lernziel = v_lz) is distinct from false then
      raise exception '{T} PROBELAUF ABBRUCH – nichts geändert: Buchungsprobe: Karte landet ohne Sachaufgabe (Etappe %/%, Aufgabe %)', v_e, v_lz, v_o; end if;
    perform schule.karte_buchen(v_l, v_s, true, 1::smallint, clock_timestamp());   -- Sachaufgabe mit Tipp: zählt nicht, darf NICHT landen
    if (select s.sitzt from schule.karte_stand s where s.lernender_id = v_l and s.einheit_id = v_e and s.lernziel = v_lz) is distinct from false then
      raise exception '{T} PROBELAUF ABBRUCH – nichts geändert: Buchungsprobe: Karte landet mit Sachaufgabe mit Tipp (Etappe %/%, Aufgabe %)', v_e, v_lz, v_s; end if;
    perform schule.karte_buchen(v_l, v_s, true, 0::smallint, clock_timestamp());   -- dieselbe Sachaufgabe später ohne Tipp: zählt, Karte landet
    if (select s.sitzt from schule.karte_stand s where s.lernender_id = v_l and s.einheit_id = v_e and s.lernziel = v_lz) is distinct from true then
      raise exception '{T} PROBELAUF ABBRUCH – nichts geändert: Buchungsprobe: Karte landet nach der Sachaufgabe nicht (Etappe %/%, Aufgabe %)', v_e, v_lz, v_s; end if;
    raise exception '{T} PROBELAUF bestanden – % – Buchungsprobe am Testkonto bestanden – ALLES zurückgerollt (nichts eingespielt)', left(v_kurz, 400);
  end if;
  raise notice '{T} %', v_kurz;
end $sp$;
"""


def sql_ruecknahme(probe):
    T = 'SACHPFLICHT RÜCKNAHME'
    return f"""-- SACHPFLICHT RÜCKNAHME – Regel {KEY} 1 -> 0 und alter Katalogtext dieser EINEN Zeile (Stand 17.12.2026). {'PROBELAUF (v_probe := true): rollt ALLES zurück.' if probe else 'EINSPIELEN (v_probe := false). Der Probelauf ist dieselbe Datei mit v_probe := true.'}
-- ENTWURF vom 17.12.2026, erzeugt von erzeugen.py. Gegenstück zu sachpflicht_einschalten.sql.
-- Wirkung: Ab sofort landen Etappen wieder ohne Sachaufgabe. Keine Karte wird geändert: Was inzwischen gelandet ist, bleibt gelandet; eine Karte, der nur die Sachaufgabe fehlte,
-- landet nicht von selbst, sondern mit der nächsten eigenen richtigen Lösung in dieser Etappe (die Landung wird nur beim Buchen geprüft).
-- Weiche: Wert 1 und Text neu -> 0 und alter Text; Wert 0 und Text alt -> nichts geändert; sonst Abbruch. Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s; keine Untertransaktion, kein EXECUTE.
do $sp$
declare
  v_probe boolean := {'true' if probe else 'false'};
  fehler text[] := '{{}}'; v_fehlt text; d_kb text; d_es text; d_up text; v_w jsonb; v_z text; n int; v_kurz text;
  v_rev0 int; v_kat0 int; v_rest0 text; v_reg0 text; v_prot0 int; v_karten0 text;
  v_l bigint; v_e bigint; v_lz text; v_s bigint; v_o bigint; v_ziel int; v_vs boolean; v_k schule.karte_stand;
begin
{kopf_pruefung(T)}
  if v_w is not distinct from '0'::jsonb and v_z is not distinct from 'alt' then v_kurz := 'schon ausgeschaltet, nichts geändert';
  elsif v_w is not distinct from '0'::jsonb or v_z is not distinct from 'alt' then raise exception '{T} ABBRUCH – nichts geändert: Schalter und Katalogtext passen nicht zusammen (Schalter %, Text %)', v_w, v_z;
  else
    update schule.regel set wert = '0'::jsonb where schluessel = '{KEY}' and wert = '1'::jsonb;
    get diagnostics n = row_count;
    if n is distinct from 1 then raise exception '{T} ABBRUCH – nichts geändert: Regel nicht genau einmal geändert'; end if;
    update schule.regel_katalog c set info = (c.info - 'anmerkung') || jsonb_build_object('heutiger_wert', 0) where c.schluessel = '{KEY}' and c.info->>'anmerkung' = '{q(ANM)}' and c.info->'heutiger_wert' = '1'::jsonb;
    get diagnostics n = row_count;
    if n is distinct from 1 then raise exception '{T} ABBRUCH – nichts geändert: Katalogzeile nicht genau einmal geändert'; end if;
{selbst(T, 1, 0, ZEILE_ALT, 'alte Zeile')}
    v_kurz := 'zurückgenommen (Schalter 0, alter Text)';
  end if;
  if schule.wd_regel('{KEY}', 0) is distinct from 0 then raise exception '{T} ABBRUCH – nichts geändert: Schalter nicht 0'; end if;
  if (select count(*) from jsonb_array_elements(schule.einst_lesen()->'regeln') e where e->>'schluessel' = '{KEY}' and e->'wert' = '0'::jsonb and e->'heutiger_wert' = '0'::jsonb and not (e ? 'anmerkung')) is distinct from 1 then
    raise exception '{T} ABBRUCH – nichts geändert: die Seiten-Lesefunktion zeigt Wert und Text nicht wie erwartet'; end if;
{gedachte_karte(T, False)}
  if (select md5(coalesce(string_agg(to_jsonb(s)::text, '|' order by s.lernender_id, s.einheit_id, s.lernziel), '')) from schule.karte_stand s) is distinct from v_karten0 then
    raise exception '{T} ABBRUCH – nichts geändert: Lernstände (karte_stand) haben sich geändert'; end if;
  if v_probe then
    raise exception '{T} PROBELAUF bestanden – % – ALLES zurückgerollt (nichts eingespielt)', v_kurz; end if;
  raise notice '{T} %', v_kurz;
end $sp$;
"""


def dateien():
    return {HIER / 'sachpflicht_einschalten.sql': sql_einschalten(False), HIER / 'sachpflicht_einschalten_probe.sql': sql_einschalten(True),
            HIER / 'sachpflicht_ruecknahme.sql': sql_ruecknahme(False), HIER / 'sachpflicht_ruecknahme_probe.sql': sql_ruecknahme(True)}


if __name__ == '__main__':
    d = dateien()
    if '--pruefen' in sys.argv:
        bad = [p.name for p, t in d.items() if not p.exists() or p.read_text(encoding='utf-8') != t]
        print('Dateien auf dem Stand' if not bad else f'ABWEICHEND: {bad}'); sys.exit(1 if bad else 0)
    for p, t in d.items():
        p.write_text(t, encoding='utf-8'); print(p.name, len(t.encode('utf-8')), hashlib.md5(t.encode()).hexdigest())
