"""COCKPIT-S1 – Server für das Lehrer-Cockpit „Was wackelt“ (Nachbesprechung), Schritt 1: Lesen, Eingangsregel, Beobachten/Zurückholen, Zahlen je Stufe.

Vorlage: Entwurf 5j (Zweig helfer-design-ww5, inhalte/design/wackelt/entwurf5/), Festlegungen des Nutzers 02.12.2026. Schnittstelle: inhalte/plan/cockpit-schnittstelle.md.
Erzeugt die Migration supabase/migrations/20261220_cockpit_s1.sql und die Pakete
  tools/tests/aus/cockpit_s1_probe.sql       Probelauf: legt an, prüft (Selbstprüfung, Lernlogik unberührt, Beobachten/Zurückholen am Testkind in einer
                                             Untertransaktion) und endet IMMER mit einer Ausnahme: „COCKPIT-S1 PROBELAUF bestanden – …“ nur, wenn ALLES geprüft
                                             ist, sonst „… NICHT vollständig (…)“; je Kind nur Zahlen (Etappen oben/unten). ALLES zurückgerollt.
  tools/tests/aus/cockpit_s1_einspielen.sql  dasselbe, bleibt bei Erfolg eingespielt
  tools/tests/aus/cockpit_s1_md5_lesen.sql   reine SELECT-Abfrage (Stand live)
Nur NEUE Objekte (eine Tabelle, sieben Funktionen); keine bestehende Funktion, kein Trigger, keine Regel, keine Lernlogik wird geändert.
Weiche: alles fehlt -> anlegen; alles im neuen Stand -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion, lock_timeout 3 s, kein DROP/DELETE.
Aufruf:  python3 -I tools/tests/cockpit_s1_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = MIG / '20261220_cockpit_s1.sql'

# Einstellbare Serverregeln (Tabelle schule.regel, gelesen über schule.wd_regel; Entscheidung des Nutzers 02.12.): (Schlüssel, Standard, kleinster, größter,
# Rücknahmewert, Hinweis). Die Antwort nennt die geltenden Werte unter „regeln“.
REGELN = [
    ('cockpit_fehler', 2, 1, 10, 3, 'COCKPIT-S1: Eingang „Zu besprechen“ ab so vielen gewichteten Fehlern (Flugtest/Nachtragstest doppelt, selbst berichtigte nicht) '
                                    'im Fenster; Rücknahme auf die erste Festlegung: 3'),
    ('cockpit_lerntage', 10, 3, 60, 10, 'COCKPIT-S1: Fenster des Cockpits = die letzten so vielen Lerntage des Kindes'),
]
STD = {k: w for k, w, *_ in REGELN}
MEDIAN_MIN = 5       # „üblich“ erst ab 5 ungestörten Messungen des Kindes (Etappe und Stufe; sonst Stufe über den ganzen Flug; sonst keine Ampel)
AMPEL = (1.3, 2.0)   # Zeit-Ampel: bis 1,3 × üblich grün, bis 2 × gelb, darüber rot (Vorschlag des Entwurfs)


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def sq(s):
    return "'" + s.replace("'", "''") + "'"


# ---------- neue Funktionen: (Signatur, Kopf, Text, Kommentar) ----------
ZD = ('schule.cockpit_zahlendreher(jsonb, jsonb)', "create or replace function schule.cockpit_zahlendreher(p_antwort jsonb, p_loesung jsonb)\n returns boolean language sql immutable set search_path to ''\n", """
  -- Zahlendreher: dieselben Ziffern (mindestens zwei) in anderer Reihenfolge als die Lösung
  select coalesce(length(x.a) >= 2 and x.a <> x.l
           and (select string_agg(c, '' order by c) from regexp_split_to_table(x.a, '') c) = (select string_agg(c, '' order by c) from regexp_split_to_table(x.l, '') c), false)
    from (select regexp_replace(coalesce(p_antwort->>'wert', case when jsonb_typeof(p_antwort) in ('string', 'number') then p_antwort #>> '{}' end, ''), '[^0-9]', '', 'g') a,
                 regexp_replace(coalesce(p_loesung->>'wert', case when jsonb_typeof(p_loesung) in ('string', 'number') then p_loesung #>> '{}' end, ''), '[^0-9]', '', 'g') l) x;
""", 'COCKPIT-S1: Zahlendreher (gleiche Ziffern, andere Reihenfolge) – zählt im Cockpit nicht als Fehler')

FENSTER = ('schule.cockpit_fenster(bigint)', "create or replace function schule.cockpit_fenster(p_l bigint)\n returns date language sql stable set search_path to ''\n", f"""
  -- erster Tag des Fensters: der älteste der letzten n Lerntage (Mathematik) bis heute, n = Regel cockpit_lerntage (Standard {STD['cockpit_lerntage']}); ohne Lerntage: heute
  select coalesce((select min(x.datum) from (select t.datum from schule.lerntag t where t.lernender_id = p_l and t.fach = 'Mathematik' and t.datum <= schule.heute_tag(p_l)
                                              order by t.datum desc limit schule.wd_regel('cockpit_lerntage', {STD['cockpit_lerntage']})) x), schule.heute_tag(p_l));
""", 'COCKPIT-S1: erster Tag des Fensters (letzte n Lerntage des Kindes, Regel cockpit_lerntage)')

BEARB = ('schule.cockpit_bearbeitungen(bigint, date)', "create or replace function schule.cockpit_bearbeitungen(p_l bigint, p_von date)\n"
         " returns table (versuch_id bigint, am timestamptz, tag date, aufgabe_id bigint, einheit_id bigint, lernziel text, stufe smallint, test_art text, gewicht int,\n"
         "                falsch boolean, selbst_berichtigt boolean, zahlendreher boolean, antwort jsonb, erst_antwort jsonb, dauer_ms integer, dauer_unterbrochen boolean)\n"
         " language sql stable set search_path to ''\n", """
  -- Bearbeitungen des Kindes ab p_von (Tag in der Zone des Kindes): je Bordkarte EINE Zeile (1. Anlauf bzw. Testantwort; der 2. Anlauf gehört dazu:
  -- er wird genau dem falschen 1. Anlauf derselben Aufgabe zugeordnet, auf den er direkt folgt – nie einer richtigen Antwort, nie doppelt, und nur,
  -- wenn die Lernwertung diesen 1. Anlauf als „ersetzt“ führt; ist er schon endgültig „falsch“ festgeschrieben, bleibt er ein Fehler).
  -- Nicht gezählt: Knobel (Vorrat bonus oder Typ knobel), Expedition. Lernphase zählt (auch vor der Landung).
  -- falsch = endgültig falsch (schule.fehler_endgueltig_am; der 2. Anlauf entscheidet), ohne Zahlendreher; selbst berichtigt = 1. Anlauf falsch, 2. richtig.
  -- gewicht: Flugtest (Testsitzung art blocktest, auch Nachtragstest) doppelt.
  with b as (
    select v.id, v.am, v.aufgabe_id, a.einheit_id, a.variante_gruppe lz, least(greatest(coalesce(a.stufe, 2), 1), 3)::smallint stufe /* Stufe 1–3, ohne Angabe 2 */, a.loesung, v.richtig, v.antwort, v.dauer_ms, v.dauer_unterbrochen,
           (select t.art from schule.testsitzung t where t.id = v.testsitzung_id) test_art, schule.fehler_endgueltig_am(v) end_am, n.richtig n_richtig, n.antwort n_antwort, n.id n_id
      from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
      left join lateral (select n.id, n.richtig, n.antwort from schule.versuch n
                          where v.testsitzung_id is null and v.anlauf = 1 and not v.richtig   -- nur ein falscher 1. Anlauf mit zweiter Chance hat einen 2. Anlauf (Gegenprüfung 1359)
                            and schule.versuch_wertung(v) = 'ersetzt'   -- Gegenprüfung 1361: nur ein regulär ersetzter 1. Anlauf; festgeschrieben „falsch“ bleibt falsch
                            and n.lernender_id = v.lernender_id and n.aufgabe_id = v.aufgabe_id and n.testsitzung_id is null and n.anlauf = 2
                            and (n.am, n.id) > (v.am, v.id) and n.am <= v.am + interval '30 minutes'
                            and not exists (select 1 from schule.versuch m where m.lernender_id = v.lernender_id and m.aufgabe_id = v.aufgabe_id and m.testsitzung_id is null
                                              and (m.am, m.id) > (v.am, v.id) and (m.am, m.id) < (n.am, n.id))   -- direkt der nächste Versuch dieser Aufgabe: jeder 2. Anlauf höchstens einmal
                          order by n.am, n.id limit 1) n on true
     where v.lernender_id = p_l and v.am >= p_von::timestamp - interval '2 days' and schule.lern_datum(p_l, v.am) >= p_von
       and coalesce(v.anlauf, 1) <> 2 and a.pool in ('uebung', 'test', 'korrektur', 'sicherung') and coalesce(a.typ, '') <> 'knobel')
  select b.id, b.am, schule.lern_datum(p_l, b.am), b.aufgabe_id, b.einheit_id, b.lz, b.stufe, b.test_art, case when b.test_art = 'blocktest' then 2 else 1 end,
         f.roh and not f.dreher, not b.richtig and b.n_id is not null and coalesce(b.n_richtig, false), f.roh and f.dreher,
         f.antw, case when b.n_id is not null then b.antwort end, b.dauer_ms, b.dauer_unterbrochen
    from b cross join lateral (select case when b.n_id is not null then not coalesce(b.n_richtig, false) else b.end_am is not null and b.end_am <= now() end roh,
                                      case when b.n_id is not null and not coalesce(b.n_richtig, false) then b.n_antwort else b.antwort end antw) f0
    cross join lateral (select f0.roh, f0.antw, f0.roh and schule.cockpit_zahlendreher(f0.antw, b.loesung) dreher) f;
""", 'COCKPIT-S1: Bearbeitungen eines Kindes im Fenster (eine Zeile je Bordkarte), mit falsch / selbst berichtigt / Zahlendreher / Gewicht (Flugtest doppelt)')

UEBLICH = ('schule.cockpit_ueblich(bigint, bigint, text, smallint)', "create or replace function schule.cockpit_ueblich(p_l bigint, p_e bigint, p_lz text, p_stufe smallint)\n returns jsonb language sql stable set search_path to ''\n", f"""
  -- üblich = Median der ungestörten Messungen DES KINDES (1. Anlauf bzw. Testantwort, alle Zeiten): zuerst dieselbe Etappe und Stufe (ab {MEDIAN_MIN} Messungen),
  -- sonst dieselbe Stufe über alle Etappen des Flugs (ab {MEDIAN_MIN}), sonst keine Angabe (keine Ampel). Knobel und Expedition zählen nicht.
  with m as (select a.variante_gruppe lz, v.dauer_ms from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
              where v.lernender_id = p_l and a.einheit_id = p_e and least(greatest(coalesce(a.stufe, 2), 1), 3) = p_stufe and v.dauer_ms is not null
                and not coalesce(v.dauer_unterbrochen, false) and coalesce(v.anlauf, 1) <> 2 and a.pool in ('uebung', 'test', 'korrektur', 'sicherung')
                and coalesce(a.typ, '') <> 'knobel'),
  e as (select count(*) n, percentile_cont(0.5) within group (order by m.dauer_ms) md from m where m.lz = p_lz),
  f as (select count(*) n, percentile_cont(0.5) within group (order by m.dauer_ms) md from m)
  select case when e.n >= {MEDIAN_MIN} then jsonb_build_object('ms', round(e.md)::int, 'basis', 'etappe', 'messungen', e.n)
              when f.n >= {MEDIAN_MIN} then jsonb_build_object('ms', round(f.md)::int, 'basis', 'flug', 'messungen', f.n) end
    from e, f;
""", f'COCKPIT-S1: übliche Bearbeitungszeit des Kindes (Median ab {MEDIAN_MIN} ungestörten Messungen; Etappe+Stufe, sonst Stufe im Flug, sonst keine)')

LESEN_BODY = f"""
declare v_von date := schule.cockpit_fenster(p_l); v_erg jsonb;
  v_schwelle int := schule.wd_regel('cockpit_fehler', {STD['cockpit_fehler']}); v_lt int := schule.wd_regel('cockpit_lerntage', {STD['cockpit_lerntage']});
begin
  with b as (select * from schule.cockpit_bearbeitungen(p_l, v_von)),
  bo as (select x.* from schule.cockpit_beobachten x where x.lernender_id = p_l and x.zurueck_am is null),
  -- je Etappe (im Fenster bearbeitet oder beobachtet)
  ep as (select b.einheit_id, b.lernziel lz from b union select bo.einheit_id, bo.lernziel from bo),
  ea as (select ep.einheit_id, ep.lz,
                (select count(*) from b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) bearbeitet,
                (select count(*) filter (where b.falsch) from b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) falsch,
                (select coalesce(sum(b.gewicht) filter (where b.falsch), 0) from b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) gewicht,
                (select count(*) filter (where b.selbst_berichtigt) from b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) selbst,
                (select max(b.am) filter (where b.falsch) from b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz) letzter_fehler,
                exists (select 1 from b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz and b.falsch group by b.aufgabe_id having count(distinct b.tag) >= 2) gleiche_aufgabe,
                (select jsonb_build_object('id', bo.id, 'am', bo.am, 'von', bo.von) from bo where bo.einheit_id = ep.einheit_id and bo.lernziel = ep.lz) beob
           from ep),
  eb as (select ea.*,
                array_remove(array[case when ea.gewicht >= v_schwelle then 'fehler' end,   -- Regel cockpit_fehler (Standard {STD['cockpit_fehler']})
                                   case when ea.gleiche_aufgabe then 'gleiche_aufgabe' end], null) gruende,
                coalesce(ea.beob is not null and ea.letzter_fehler > (ea.beob->>'am')::timestamptz, false) neu_nach_beob
           from ea),
  ec as (select eb.*,
                case when eb.beob is not null then case when eb.neu_nach_beob then 'oben' else 'unten' end
                     when cardinality(eb.gruende) > 0 then 'oben'
                     when eb.falsch > 0 or eb.selbst > 0 then 'unten' end bereich,
                case when eb.beob is not null and not eb.neu_nach_beob then 'beobachtet'
                     when eb.beob is not null then 'neu_nach_beobachten'
                     when cardinality(eb.gruende) > 0 then 'zu_besprechen'
                     when eb.falsch > 0 then 'einzelne_fehler'
                     when eb.selbst > 0 then 'nur_selbst_berichtigt' end zustand
           from eb),
  ej as (select ec.einheit_id, ec.lz, ec.bereich, ec.gewicht, ec.falsch,
                jsonb_strip_nulls(jsonb_build_object('lernziel', ec.lz,
                  'titel', (select q->>'titel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = ec.einheit_id and q->>'lernziel' = ec.lz limit 1),
                  'kann', (select x.kann from schule.einheit e join schule.etappe_text x on x.thema_id = e.thema_id and x.lernziel = ec.lz where e.id = ec.einheit_id),
                  'bereich', ec.bereich, 'zustand', ec.zustand, 'gruende', to_jsonb(ec.gruende),
                  'beobachtet', ec.beob, 'falsch', ec.falsch, 'gewicht', ec.gewicht, 'bearbeitet', ec.bearbeitet, 'selbst_berichtigt', ec.selbst,
                  'stufen', (select jsonb_object_agg(s::text, jsonb_build_object(
                                 'falsch', (select count(*) from b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.falsch and b.stufe = s),
                                 'bearbeitet', (select count(*) from b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.stufe = s))) from generate_series(1, 3) s),
                  'fehler', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('versuch_id', b.versuch_id, 'am', b.am, 'tag', b.tag, 'stufe', b.stufe,
                                    'test', b.test_art, 'gewicht', b.gewicht, 'selbst_berichtigt', case when b.selbst_berichtigt then true end,
                                    'aufgabe', jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                                                  'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg),
                                    'antwort', b.antwort, 'erst_antwort', case when not b.selbst_berichtigt then b.erst_antwort end,
                                    'dauer_ms', case when not coalesce(b.dauer_unterbrochen, false) then b.dauer_ms end,
                                    'dauer_unterbrochen', case when b.dauer_unterbrochen then true end,
                                    'ueblich_ms', u.ms, 'ueblich_basis', u.basis,
                                    'ampel', case when b.dauer_ms is null or coalesce(b.dauer_unterbrochen, false) or u.ms is null or u.ms = 0 then null
                                                  when b.dauer_ms <= u.ms * {AMPEL[0]} then 'gruen' when b.dauer_ms <= u.ms * {AMPEL[1]} then 'gelb' else 'rot' end))
                                    order by b.am desc, b.versuch_id desc), '[]'::jsonb)
                               from b join schule.aufgabe a on a.id = b.aufgabe_id
                               cross join lateral (select (x->>'ms')::int ms, x->>'basis' basis from schule.cockpit_ueblich(p_l, b.einheit_id, b.lernziel, b.stufe) x) u
                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt)))) j
           from ec where ec.bereich is not null),
  -- je Flug (Einheit): Zahlen über den GANZEN Flug im Fenster, Etappen-Zahlen über den Katalog
  fl as (select b.einheit_id, count(*) bearbeitet, count(*) filter (where b.falsch) falsch from b group by b.einheit_id),
  ges as (select count(*) bearbeitet, count(*) filter (where b.falsch) falsch from b),
  fx as (select e.id einheit_id, e.thema_id, (select coalesce(t.unterthema, t.schluessel) from schule.thema t where t.id = e.thema_id) titel,
                jsonb_array_length(coalesce(e.inhalt->'etappen', '[]'::jsonb)) etappen_gesamt
           from schule.einheit e where e.id in (select ej.einheit_id from ej))
  select jsonb_build_object('ok', true, 'stand', 1, 'lernender_id', p_l, 'heute', schule.heute_tag(p_l), 'fenster', jsonb_build_object('lerntage', v_lt, 'von', v_von),
    'regeln', jsonb_build_object('fehler', v_schwelle, 'lerntage', v_lt, 'flugtest_gewicht', 2,
                                 'ampel', jsonb_build_object('gelb_ab', {AMPEL[0]}, 'rot_ab', {AMPEL[1]}), 'ueblich_ab_messungen', {MEDIAN_MIN},
                                 'ueblich_basis', jsonb_build_array('etappe', 'flug')),
    'zahlen', jsonb_build_object('oben', (select count(*) from ej where ej.bereich = 'oben'), 'unten', (select count(*) from ej where ej.bereich = 'unten')),
    'gesamt', (select jsonb_build_object('falsch', ges.falsch, 'bearbeitet', ges.bearbeitet) from ges),
    'fluege', coalesce((select jsonb_agg(jsonb_strip_nulls(jsonb_build_object('einheit_id', fx.einheit_id, 'thema_id', fx.thema_id, 'titel', fx.titel,
                 'etappen_gesamt', fx.etappen_gesamt,
                 'etappen_oben', (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'oben'),
                 'etappen_unten', (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'unten'),
                 'etappen_ohne_fehler', greatest(fx.etappen_gesamt - (select count(*) from ej where ej.einheit_id = fx.einheit_id), 0),
                 'falsch', coalesce(fl.falsch, 0), 'bearbeitet', coalesce(fl.bearbeitet, 0),
                 'schnitt_ohne_flug', jsonb_build_object('falsch', ges.falsch - coalesce(fl.falsch, 0), 'bearbeitet', ges.bearbeitet - coalesce(fl.bearbeitet, 0)),
                 'stufen', (select jsonb_object_agg(s::text, jsonb_build_object(
                                'falsch', (select count(*) from b where b.einheit_id = fx.einheit_id and b.falsch and b.stufe = s),
                                'bearbeitet', (select count(*) from b where b.einheit_id = fx.einheit_id and b.stufe = s))) from generate_series(1, 3) s),
                 'etappen', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id)))
               order by (select count(*) from ej where ej.einheit_id = fx.einheit_id and ej.bereich = 'oben') desc, coalesce(fl.falsch, 0) desc, fx.einheit_id)
             from fx left join fl on fl.einheit_id = fx.einheit_id cross join ges), '[]'::jsonb))
    into v_erg;
  return v_erg;
end """
LESEN = ('schule.cockpit_lesen(bigint)', "create or replace function schule.cockpit_lesen(p_l bigint)\n returns jsonb language plpgsql stable set search_path to ''\n", LESEN_BODY,
         'COCKPIT-S1: Cockpit „Was wackelt“ eines Kindes – Etappen oben (zu besprechen) / unten (unter Beobachtung), Zahlen je Flug, Etappe und Stufe; nur lesen')

BEOB_BODY = """
declare v_alt schule.cockpit_beobachten; v_neu schule.cockpit_beobachten; v_w schule.cockpit_beobachten;
begin
  if p_e is null or coalesce(p_lz, '') = '' then raise exception 'einheit_id und lernziel nötig' using errcode = 'P0001'; end if;
  if coalesce(p_anfrage, '') !~ '^[A-Za-z0-9_.:-]{8,100}$' then raise exception 'anfrage_id: 8–100 Zeichen (Buchstaben, Ziffern, _ . : -)' using errcode = 'P0001'; end if;
  if p_zurueck and p_beob_id is null then raise exception 'beobachten_id nötig (welcher Vermerk zurückgeholt wird)' using errcode = 'P0001'; end if;
  if not exists (select 1 from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = p_e and q->>'lernziel' = p_lz) then
    raise exception 'Etappe nicht gefunden' using errcode = 'P0001'; end if;
  -- Aufrufe für dasselbe Kind nacheinander (Anfrage-ID und „höchstens ein gültiger Vermerk je Etappe“)
  perform pg_advisory_xact_lock(hashtext('schule.cockpit_beobachten'), p_l::int);
  -- Gegenprüfung 1357: dieselbe Anfrage (anfrage_id) noch einmal -> dieselbe Antwort, nichts geändert
  select * into v_w from schule.cockpit_beobachten x where x.lernender_id = p_l and x.anfrage_id = p_anfrage;
  if v_w.id is not null then
    if p_zurueck or v_w.einheit_id <> p_e or v_w.lernziel <> p_lz then
      raise exception 'anfrage_id schon für eine andere Anfrage verwendet' using errcode = 'P0001'; end if;
    return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', false, 'wiederholt', true, 'beobachten_id', v_w.id, 'am', v_w.am, 'aktiv', v_w.zurueck_am is null);
  end if;
  select * into v_w from schule.cockpit_beobachten x where x.lernender_id = p_l and x.zurueck_anfrage_id = p_anfrage;
  if v_w.id is not null then
    if not p_zurueck or v_w.id <> p_beob_id then raise exception 'anfrage_id schon für eine andere Anfrage verwendet' using errcode = 'P0001'; end if;
    return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', false, 'wiederholt', true, 'beobachten_id', v_w.id);
  end if;
  select * into v_alt from schule.cockpit_beobachten x where x.lernender_id = p_l and x.einheit_id = p_e and x.lernziel = p_lz and x.zurueck_am is null;
  if p_zurueck then   -- Zurückholen: nur den Vermerk, den die Seite kennt (beobachten_id); ein inzwischen neuerer bleibt
    if v_alt.id is null then return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', false, 'grund', 'nicht beobachtet'); end if;
    if v_alt.id <> p_beob_id then
      return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', false, 'grund', 'neuerer Vermerk', 'beobachten_id', v_alt.id, 'am', v_alt.am); end if;
    update schule.cockpit_beobachten set zurueck_am = now(), zurueck_von = p_von, zurueck_anfrage_id = p_anfrage where id = v_alt.id;
    return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', true, 'beobachten_id', v_alt.id);
  end if;
  -- Beobachten (neue Anfrage): ein vorhandener Vermerk wird ersetzt (neuer Zeitpunkt: erst Fehler danach holen die Etappe wieder nach oben)
  if v_alt.id is not null then update schule.cockpit_beobachten set zurueck_am = now(), zurueck_von = 'ersetzt' where id = v_alt.id; end if;
  insert into schule.cockpit_beobachten (lernender_id, einheit_id, lernziel, von, anfrage_id) values (p_l, p_e, p_lz, p_von, p_anfrage) returning * into v_neu;
  return jsonb_build_object('ok', true, 'stand', 1, 'geaendert', true, 'beobachten_id', v_neu.id, 'am', v_neu.am, 'ersetzt_id', v_alt.id);
end """
BEOB = ('schule.cockpit_beobachten_setzen(bigint, bigint, text, boolean, text, text, bigint)',
        "create or replace function schule.cockpit_beobachten_setzen(p_l bigint, p_e bigint, p_lz text, p_zurueck boolean, p_von text, p_anfrage text, p_beob_id bigint)\n"
        " returns jsonb language plpgsql set search_path to ''\n",
        BEOB_BODY, 'COCKPIT-S1: Etappe beobachten (unten bis zum nächsten Fehler) bzw. zurückholen (nur der genannte Vermerk); Anfrage-ID macht Wiederholungen wirkungslos; Verlauf bleibt')

API_KOPF = """
declare v_l bigint := case when coalesce(p_daten->>'lernender_id', '') ~ '^[0-9]{1,18}$' then (p_daten->>'lernender_id')::bigint end;
begin
  perform schule.wer_tn(p_schluessel);
  if not schule.ist_leiter(p_schluessel) then raise exception 'Nur Eltern/Lehrer' using errcode = 'P0001'; end if;
  perform schule.zugriff(p_schluessel, v_l);
  if not exists (select 1 from schule.lernender where id = v_l and aktiv) then raise exception 'Kind nicht gefunden' using errcode = 'P0001'; end if;
"""
API_LESEN = ('api.schule_cockpit_lesen(text, jsonb)', "create or replace function api.schule_cockpit_lesen(p_schluessel text, p_daten jsonb default null)\n returns jsonb language plpgsql security definer set search_path to ''\n",
             API_KOPF + "  return schule.cockpit_lesen(v_l);\nend ", 'COCKPIT-S1: Cockpit lesen (nur Eltern/Lehrer)')
API_BEOB = ('api.schule_cockpit_beobachten(text, jsonb)', "create or replace function api.schule_cockpit_beobachten(p_schluessel text, p_daten jsonb default null)\n returns jsonb language plpgsql security definer set search_path to ''\n",
            API_KOPF + """  if p_daten ? 'zurueck' and jsonb_typeof(p_daten->'zurueck') <> 'boolean' then raise exception 'zurueck: true oder false' using errcode = 'P0001'; end if;
  if coalesce(p_daten->>'einheit_id', '') !~ '^[0-9]{1,18}$' then raise exception 'einheit_id: Zahl' using errcode = 'P0001'; end if;
  if p_daten ? 'beobachten_id' and coalesce(p_daten->>'beobachten_id', '') !~ '^[0-9]{1,18}$' then raise exception 'beobachten_id: Zahl' using errcode = 'P0001'; end if;
  return schule.cockpit_beobachten_setzen(v_l, (p_daten->>'einheit_id')::bigint, p_daten->>'lernziel', coalesce((p_daten->>'zurueck')::boolean, false), schule.ww_von(p_schluessel),
                                          p_daten->>'anfrage_id', (p_daten->>'beobachten_id')::bigint);
end """, 'COCKPIT-S1: Etappe beobachten / zurückholen (nur Eltern/Lehrer)')

FUNKTIONEN = [ZD, FENSTER, BEARB, UEBLICH, LESEN, BEOB, API_LESEN, API_BEOB]

TABELLE = """create table schule.cockpit_beobachten (
  id bigint generated always as identity primary key,
  lernender_id bigint not null,   -- bewusst ohne Fremdschlüssel (wie schule.fehler_erledigt): keine internen Trigger an bestehenden Tabellen
  einheit_id bigint not null,
  lernziel text not null,
  am timestamptz not null default now(),
  von text not null,
  zurueck_am timestamptz,
  zurueck_von text,
  anfrage_id text not null,       -- Gegenprüfung 1357: Anfrage-ID des Beobachtens (je Kind eindeutig) – Wiederholung ändert nichts
  zurueck_anfrage_id text)        -- Anfrage-ID des Zurückholens"""
TAB_SPALTEN = ('id:bigint:NO,lernender_id:bigint:NO,einheit_id:bigint:NO,lernziel:text:NO,am:timestamp with time zone:NO,von:text:NO,'
               'zurueck_am:timestamp with time zone:YES,zurueck_von:text:YES,anfrage_id:text:NO,zurueck_anfrage_id:text:YES')


def stand():
    for _, _, t, _ in FUNKTIONEN:
        assert '$ckx$' not in t and '$function$' not in t and '$ck1$' not in t
    return {f: md5(t) for f, _, t, _ in FUNKTIONEN}


VORAUS = ['schule.wd_regel(text, integer)', 'schule.versuch_wertung(schule.versuch)', 'schule.fehler_endgueltig_am(schule.versuch)', 'schule.lern_datum(bigint, timestamp with time zone)', 'schule.heute_tag(bigint)',
          'schule.loesung_sicht(schule.aufgabe)', 'schule.wer_tn(text)', 'schule.ist_leiter(text)', 'schule.zugriff(text, bigint)', 'schule.ww_von(text)']

FINGER = """(select md5(string_agg(t.relname || ':' || t.n, '|' order by t.relname)) from (
     select c.relname, (xpath('/row/n/text()', query_to_xml(format('select md5(coalesce(string_agg(x::text, ''|'' order by x::text), '''')) n from schule.%I x', c.relname), false, true, '')))[1]::text n
       from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r' and c.relname <> 'cockpit_beobachten') t)"""


def paket(probe):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    dekl = '\n'.join(f"  m_{i} constant text := '{st[f]}';" for i, (f, _, _, _) in enumerate(FUNKTIONEN))
    zust = '\n'.join(f"""  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(f)});
  z := z || case when d is null then 'alt' when d = m_{i} then 'neu' else 'sonst' end;
  if d is not null and d <> m_{i} then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', {sq(f)}, d); end if;"""
                     for i, (f, _, _, _) in enumerate(FUNKTIONEN))
    anlegen = '\n'.join(f"""    execute $ckx${kopf}as $function${t}$function$
$ckx$;
    execute $ckx$revoke all on function {f} from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function {f} from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function {f} from authenticated$ckx$; end if;
    execute $ckx$comment on function {f} is {sq(k)}$ckx$;""" + (f"""
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute $ckx$grant execute on function {f} to council_mcp$ckx$; end if;""" if f.startswith('api.') else '')
                        for f, kopf, t, k in FUNKTIONEN)
    nachher = '\n     or '.join(f"(select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(f)})) is distinct from m_{i}" for i, (f, _, _, _) in enumerate(FUNKTIONEN))
    voraus = ', '.join(sq(x) for x in VORAUS)
    regeln = ',\n'.join(f"    ({sq(k)}, {sq(str(w))}::jsonb, {lo}, {hi}, {sq(h)})" for k, w, lo, hi, _, h in REGELN)
    s = f"""-- COCKPIT-S1 – Lehrer-Cockpit „Was wackelt“, Schritt 1 ({titel}).
-- Erzeugt von tools/tests/cockpit_s1_einspielen.py – nicht von Hand ändern. Test: tools/tests/cockpit_s1_test.py. Schnittstelle: inhalte/plan/cockpit-schnittstelle.md.
-- Voraussetzung: LW-S 2 (fehler_endgueltig_am), WD-S 3 (lern_datum), WW-S2 (ww_von), Lern-Zugänge, DAUER-S (versuch.dauer_ms/dauer_unterbrochen).
-- NUR NEUE Objekte: Tabelle schule.cockpit_beobachten; Funktionen (md5 prosrc):
""" + '\n'.join(f"--   {f}  {st[f]}" for f, _, _, _ in FUNKTIONEN) + f"""
-- Regeln (schule.regel, nur angelegt, wenn sie fehlen): """ + ', '.join(f'{k} = {w} (Rücknahme {rw})' for k, w, lo, hi, rw, h in REGELN) + f"""
-- Keine bestehende Funktion, kein Trigger, kein vorhandener Regelwert wird geändert; die Lernlogik der Kinder bleibt unberührt (Probe: Fingerabdruck aller schule-Daten).
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s.
do $ck1$
declare
{dekl}
  fehler text[] := '{{}}'; z text[] := '{{}}'; z_tab text; d text; r record; n_alt int; n_neu int; v_kurz text := ''; v_c jsonb; n_k int := 0; v_zahlen text := '';
  v_fp text; v_x jsonb; v_e bigint; v_lz text; v_l bigint; v_ok int := 0; v_nicht text[] := '{{}}'; n_regel int := 0; v_id bigint;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array[{voraus}] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  foreach d in array array['schule.versuch', 'schule.aufgabe', 'schule.einheit', 'schule.thema', 'schule.lerntag', 'schule.testsitzung', 'schule.lernender',
                           'schule.regel', 'schule.etappe_text'] loop
    if to_regclass(d) is null then fehler := fehler || format('Tabelle fehlt: %s', d); end if;
  end loop;
  if (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'versuch' and c.column_name in ('dauer_ms', 'dauer_unterbrochen')) <> 2 then
    fehler := fehler || text 'Voraussetzung fehlt: DAUER-S (schule.versuch.dauer_ms/dauer_unterbrochen)'; end if;
{zust}
  z_tab := case when to_regclass('schule.cockpit_beobachten') is null then 'alt'
                when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                       where c.table_schema = 'schule' and c.table_name = 'cockpit_beobachten') = {sq(TAB_SPALTEN)}
                 and exists (select 1 from pg_indexes i where i.schemaname = 'schule' and i.indexname = 'cockpit_beobachten_gueltig')
                 and exists (select 1 from pg_indexes i where i.schemaname = 'schule' and i.indexname = 'cockpit_beobachten_anfrage') then 'neu' else 'sonst' end;
  if z_tab = 'sonst' then fehler := fehler || text 'Tabelle schule.cockpit_beobachten vorhanden, aber anders gebaut'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(z || z_tab) x where x = 'neu'); n_alt := (select count(*) from unnest(z || z_tab) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: Funktionen %s, Tabelle %s', array_to_string(z, ','), z_tab); end if;
  end if;
  -- Regeln: vorhanden -> gültig? (ganze Zahl im erlaubten Bereich)
  for r in select g.k, g.lo, g.hi, x.wert from (values
{regeln}) g(k, w, lo, hi, h) join schule.regel x on x.schluessel = g.k loop
    if jsonb_typeof(r.wert) is distinct from 'number' or (r.wert #>> '{{}}')::numeric not between r.lo and r.hi or (r.wert #>> '{{}}')::numeric <> trunc((r.wert #>> '{{}}')::numeric) then
      fehler := fehler || format('Regel %s hat einen ungültigen Wert %s (erlaubt ganze Zahl %s–%s)', r.k, r.wert, r.lo, r.hi); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'COCKPIT-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Regeln anlegen, wo sie fehlen (vorhandene Werte bleiben; Zweitlauf ändert nichts)
  insert into schule.regel (schluessel, wert, hinweis) select g.k, g.w, g.h from (values
{regeln}) g(k, w, lo, hi, h) order by g.k on conflict (schluessel) do nothing;
  get diagnostics n_regel = row_count;

  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    execute $ckx${TABELLE}$ckx$;
    execute $ckx$create unique index cockpit_beobachten_gueltig on schule.cockpit_beobachten (lernender_id, einheit_id, lernziel) where zurueck_am is null$ckx$;
    execute $ckx$create unique index cockpit_beobachten_anfrage on schule.cockpit_beobachten (lernender_id, anfrage_id)$ckx$;
    execute 'alter table schule.cockpit_beobachten enable row level security';
    execute 'revoke all on table schule.cockpit_beobachten from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.cockpit_beobachten from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.cockpit_beobachten from authenticated'; end if;
    execute $ckx$comment on table schule.cockpit_beobachten is 'COCKPIT-S1: „Beobachten“ einer Etappe im Lehrer-Cockpit (unten bis zum nächsten Fehler); Zurückholen/Ersetzen setzt zurueck_am, nichts wird gelöscht'$ckx$;
{anlegen}
    v_kurz := 'eingespielt';
  end if;
  if {nachher} or to_regclass('schule.cockpit_beobachten') is null then
    raise exception 'COCKPIT-S1 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;

  -- ---------- Selbstprüfung (beide Pakete): Lesen je aktivem Kind läuft, Zahlen stimmig, Lernlogik unberührt (Fingerabdruck aller schule-Daten) ----------
  v_fp := {FINGER};
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_c := schule.cockpit_lesen(r.id);
    if v_c is null or (v_c->>'ok')::boolean is not true or jsonb_typeof(v_c->'fluege') <> 'array'
       or (v_c->'zahlen'->>'oben')::int <> (select count(*) from jsonb_array_elements(v_c->'fluege') f, jsonb_array_elements(coalesce(f->'etappen', '[]')) e where e->>'bereich' = 'oben')
       or (v_c->'zahlen'->>'unten')::int <> (select count(*) from jsonb_array_elements(v_c->'fluege') f, jsonb_array_elements(coalesce(f->'etappen', '[]')) e where e->>'bereich' = 'unten')
       or exists (select 1 from jsonb_array_elements(v_c->'fluege') f
                   where (f->>'falsch')::int <> (select sum((s.value->>'falsch')::int) from jsonb_each(f->'stufen') s)
                      or (f->>'bearbeitet')::int <> (select sum((s.value->>'bearbeitet')::int) from jsonb_each(f->'stufen') s)
                      or (f->>'etappen_oben')::int + (f->>'etappen_unten')::int + (f->>'etappen_ohne_fehler')::int < (f->>'etappen_gesamt')::int
                      or (f->>'falsch')::int < (select coalesce(sum((e->>'falsch')::int), 0) from jsonb_array_elements(f->'etappen') e)) then
      raise exception 'COCKPIT-S1 ABBRUCH – nichts geändert: Cockpit für Kind % unstimmig', r.id; end if;
    v_zahlen := v_zahlen || format(' %s:%s/%s', r.id, v_c->'zahlen'->>'oben', v_c->'zahlen'->>'unten');
    n_k := n_k + 1;
  end loop;
  if {FINGER} is distinct from v_fp then raise exception 'COCKPIT-S1 ABBRUCH – nichts geändert: Lesen hat Daten verändert'; end if;
"""
    if probe:
        s += r"""
  -- ---------- nur Probelauf: Beobachten / Zurückholen am Testkind (eigene Untertransaktion), Rechte-Grundsatz, Lernlogik unberührt ----------
  select l.id into v_l from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1;
  select e.id, q->>'lernziel' into v_e, v_lz from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q
   where v_l is not null and e.status in ('geprueft', 'freigegeben') order by e.id limit 1;
  if v_e is null then v_nicht := v_nicht || 'Beobachten (kein Testkind/keine Etappe)'::text;
  else
    begin
      v_fp := """ + FINGER + r""";
      v_x := schule.cockpit_beobachten_setzen(v_l, v_e, v_lz, false, 'probe', 'probe-ck1-a', null);
      v_id := (v_x->>'beobachten_id')::bigint;
      v_c := schule.cockpit_lesen(v_l);
      if not exists (select 1 from jsonb_array_elements(v_c->'fluege') f, jsonb_array_elements(f->'etappen') e
                      where (f->>'einheit_id')::bigint = v_e and e->>'lernziel' = v_lz and e->>'bereich' = 'unten' and e->>'zustand' = 'beobachtet') then
        raise exception 'CK_FALSCH|beobachtet nicht unten: %', left(v_c::text, 300); end if;
      v_x := schule.cockpit_beobachten_setzen(v_l, v_e, v_lz, false, 'probe', 'probe-ck1-a', null);   -- dieselbe Anfrage noch einmal: nichts geändert
      if (v_x->>'geaendert')::boolean or not (v_x->>'wiederholt')::boolean or (v_x->>'beobachten_id')::bigint <> v_id then raise exception 'CK_FALSCH|Wiederholung'; end if;
      v_x := schule.cockpit_beobachten_setzen(v_l, v_e, v_lz, false, 'probe', 'probe-ck1-b', null);   -- neue Anfrage ersetzt
      if (select count(*) from schule.cockpit_beobachten b where b.lernender_id = v_l and b.einheit_id = v_e and b.lernziel = v_lz and b.zurueck_am is null) <> 1
         or (v_x->>'ersetzt_id')::bigint is distinct from v_id then raise exception 'CK_FALSCH|Ersetzen'; end if;
      v_x := schule.cockpit_beobachten_setzen(v_l, v_e, v_lz, true, 'probe', 'probe-ck1-c', v_id);    -- Zurückholen des alten Vermerks: der neuere bleibt
      if (v_x->>'geaendert')::boolean or v_x->>'grund' <> 'neuerer Vermerk' then raise exception 'CK_FALSCH|Zurückholen alter Vermerk'; end if;
      v_id := (v_x->>'beobachten_id')::bigint;
      v_x := schule.cockpit_beobachten_setzen(v_l, v_e, v_lz, true, 'probe', 'probe-ck1-d', v_id);    -- zurückholen
      if not (v_x->>'geaendert')::boolean or exists (select 1 from schule.cockpit_beobachten b where b.lernender_id = v_l and b.zurueck_am is null and b.von = 'probe') then
        raise exception 'CK_FALSCH|Zurückholen'; end if;
      v_x := schule.cockpit_beobachten_setzen(v_l, v_e, v_lz, true, 'probe', 'probe-ck1-d', v_id);    -- Wiederholung des Zurückholens
      if (v_x->>'geaendert')::boolean or not (v_x->>'wiederholt')::boolean then raise exception 'CK_FALSCH|Zurückholen wiederholt'; end if;
      if """ + FINGER + r""" is distinct from v_fp then raise exception 'CK_FALSCH|Beobachten hat andere Daten verändert'; end if;
      raise exception 'CK_OK';
    exception when others then
      if sqlerrm = 'CK_OK' then v_ok := v_ok + 1;
      elsif sqlerrm like 'CK_FALSCH|%' then raise exception 'COCKPIT-S1 PROBELAUF ABBRUCH: %', sqlerrm;
      else v_nicht := v_nicht || ('Beobachten: ' || left(sqlerrm, 80)); end if;
    end;
  end if;
  raise exception '%', left(format('COCKPIT-S1 PROBELAUF %s – %s; Regeln %s/%s (Fehler/Lerntage); %s Kinder gelesen (Kind:oben/unten)%s; Beobachten/Zurückholen %s – ALLES zurückgerollt (nichts eingespielt)',
    case when cardinality(v_nicht) = 0 and v_ok = 1 then 'bestanden' else 'NICHT vollständig (nicht geprüft: ' || array_to_string(v_nicht, ', ') || ')' end,
    case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, schule.wd_regel('cockpit_fehler', 0), schule.wd_regel('cockpit_lerntage', 0), n_k, v_zahlen,
    case when v_ok = 1 then 'ok' else 'offen' end), 590);
"""
    else:
        s += "  raise notice 'COCKPIT-S1 % – Regeln neu angelegt: %; % Kinder gelesen (Kind:oben/unten)%', v_kurz, n_regel, n_k, v_zahlen;\n"
    s += 'end $ck1$;\n'
    return s


MD5_LESEN = """-- COCKPIT-S1: Stand live gegenlesen (reine SELECT-Abfrage). Erzeugt von tools/tests/cockpit_s1_einspielen.py. Vor dem Einspielen: keine Zeile.
select 'funktion' art, p.oid::regprocedure::text name, md5(p.prosrc) wert from pg_proc p
 where p.oid in (""" + ', '.join(f"to_regprocedure({sq(f)})" for f, _, _, _ in FUNKTIONEN) + """)
union all select 'tabelle', c.relname, null from pg_class c where c.oid = to_regclass('schule.cockpit_beobachten')
union all select 'regel', r.schluessel, r.wert::text from schule.regel r where r.schluessel like 'cockpit\\_%'
order by 1, 2;
"""


def dreher_sql(antw, loes):
    """Zahlendreher-Prüfung als Ausdruck (gleicher Text wie schule.cockpit_zahlendreher) – für die Auswertung ohne eingespieltes Paket."""
    t = ZD[2].strip().split('\n', 1)[1].strip().rstrip(';')
    return '(' + t.replace('p_antwort', antw).replace('p_loesung', loes) + ')'


ZAEHLT = "b1.pool in ('uebung', 'test', 'korrektur', 'sicherung') and b1.typ <> 'knobel'"


def auswertung():
    s = STD['cockpit_fehler']
    lt = STD['cockpit_lerntage']
    fen = lambda n: (f"(select min(x.d) from (select t.datum d from schule.lerntag t where t.lernender_id = k.id and t.fach = 'Mathematik' "
                     f"and t.datum <= schule.heute_tag(k.id) order by t.datum desc limit {n}) x)")
    stufen = ', '.join(f"'{i}', jsonb_build_array(count(*) filter (where b.in10 and b.falsch and b.stufe = {i}), count(*) filter (where b.in10 and b.stufe = {i}))" for i in (1, 2, 3))
    return f"""-- COCKPIT: Auswertung der Eingangsregel an den echten Daten – REINE SELECT-Abfrage, ändert nichts, braucht das Cockpit-Paket NICHT (nur live vorhandene
-- Funktionen heute_tag, lern_datum, fehler_endgueltig_am). Erzeugt von tools/tests/cockpit_s1_einspielen.py. Je aktivem Kind vier JSON-Zeilen (nur lernender_id):
--   oben       Etappen „Zu besprechen“ nach der Hauptregel ({s} gewichtete Fehler in {lt} Lerntagen ODER dieselbe Aufgabe an zwei Tagen falsch; Flugtest/Nachtragstest
--              doppelt; selbst berichtigte, Zahlendreher, Knobel, Expedition nicht): Flug, Etappe (Titel wie in der App, dazu „kann“), Grund, Fehler gewichtet/
--              ungewichtet, Antworten, je Stufe [falsch, bearbeitet]
--   knapp      Etappen knapp darunter (genau {s - 1} gewichteter Fehler, sonst nicht oben)
--   varianten  Zahl der Etappen oben: haupt; schwelle_3; fenster_20; selbst_mit (selbst berichtigte zählen als Fehler); fenster_20_selbst_mit
--   wegfall    Fehler im Fenster, die nicht zählen: zahlendreher, knobel, selbst_berichtigt, expedition
-- Ohne „Beobachten“ (gibt es erst mit dem Paket). Keine Aufgabentexte, keine Antworten der Kinder.
with k as (select l.id from schule.lernender l where l.aktiv),
f as (select k.id l, {fen(lt)} von10, {fen(20)} von20 from k),
b0 as (
  select f.l, v.id, v.am, v.aufgabe_id, a.einheit_id, a.variante_gruppe lz, least(greatest(coalesce(a.stufe, 2), 1), 3) stufe, a.pool, coalesce(a.typ, '') typ, a.loesung,
         v.richtig, v.antwort, (select t.art from schule.testsitzung t where t.id = v.testsitzung_id) test_art, schule.fehler_endgueltig_am(v) end_am,
         n.richtig n_richtig, n.antwort n_antwort, n.id n_id, schule.lern_datum(f.l, v.am) tag, f.von10
    from f join schule.versuch v on v.lernender_id = f.l join schule.aufgabe a on a.id = v.aufgabe_id
    left join lateral (select n.id, n.richtig, n.antwort from schule.versuch n
                        where v.testsitzung_id is null and v.anlauf = 1 and not v.richtig   -- nur ein falscher 1. Anlauf mit zweiter Chance hat einen 2. Anlauf (Gegenprüfung 1359)
                          and schule.versuch_wertung(v) = 'ersetzt'   -- Gegenprüfung 1361: nur ein regulär ersetzter 1. Anlauf; festgeschrieben „falsch“ bleibt falsch
                          and n.lernender_id = v.lernender_id and n.aufgabe_id = v.aufgabe_id and n.testsitzung_id is null and n.anlauf = 2
                          and (n.am, n.id) > (v.am, v.id) and n.am <= v.am + interval '30 minutes'
                          and not exists (select 1 from schule.versuch m where m.lernender_id = v.lernender_id and m.aufgabe_id = v.aufgabe_id and m.testsitzung_id is null
                                            and (m.am, m.id) > (v.am, v.id) and (m.am, m.id) < (n.am, n.id))   -- direkt der nächste Versuch dieser Aufgabe: jeder 2. Anlauf höchstens einmal
                        order by n.am, n.id limit 1) n on true
   where f.von20 is not null and v.am >= f.von20::timestamp - interval '2 days' and schule.lern_datum(f.l, v.am) >= f.von20 and coalesce(v.anlauf, 1) <> 2),
b1 as (select b0.*, case when b0.n_id is not null then not coalesce(b0.n_richtig, false) else b0.end_am is not null and b0.end_am <= now() end roh,
              case when b0.n_id is not null and not coalesce(b0.n_richtig, false) then b0.n_antwort else b0.antwort end antw from b0),
b2 as (select b1.*, {ZAEHLT} zaehlt, b1.roh and {dreher_sql('b1.antw', 'b1.loesung')} dreher,
              not b1.richtig and b1.n_id is not null and coalesce(b1.n_richtig, false) selbst, b1.tag >= b1.von10 in10,
              case when b1.test_art = 'blocktest' then 2 else 1 end gewicht from b1),
b as (select b2.*, b2.roh and not b2.dreher falsch from b2),
ga as (select b.l, b.einheit_id, b.lz, b.aufgabe_id,
              count(distinct b.tag) filter (where b.in10 and b.falsch) t10, count(distinct b.tag) filter (where b.falsch) t20,
              count(distinct b.tag) filter (where b.in10 and (b.falsch or b.selbst)) ts10, count(distinct b.tag) filter (where b.falsch or b.selbst) ts20
         from b where b.zaehlt group by 1, 2, 3, 4),
e as (select b.l, b.einheit_id, b.lz,
             coalesce(sum(b.gewicht) filter (where b.in10 and b.falsch), 0) g10, count(*) filter (where b.in10 and b.falsch) n10, count(*) filter (where b.in10) a10,
             coalesce(sum(b.gewicht) filter (where b.falsch), 0) g20, coalesce(sum(b.gewicht) filter (where b.in10 and (b.falsch or b.selbst)), 0) gs10,
             coalesce(sum(b.gewicht) filter (where b.falsch or b.selbst), 0) gs20,
             jsonb_build_object({stufen}) stufen
        from b where b.zaehlt group by 1, 2, 3),
eg as (select e.*, coalesce(g.t10 >= 2, false) gl10, coalesce(g.t20 >= 2, false) gl20, coalesce(g.ts10 >= 2, false) gls10, coalesce(g.ts20 >= 2, false) gls20
         from e left join (select ga.l, ga.einheit_id, ga.lz, max(ga.t10) t10, max(ga.t20) t20, max(ga.ts10) ts10, max(ga.ts20) ts20 from ga group by 1, 2, 3) g
           on g.l = e.l and g.einheit_id = e.einheit_id and g.lz = e.lz),
ev as (select eg.*, eg.g10 >= {s} or eg.gl10 haupt, eg.g10 >= 3 or eg.gl10 s3, eg.g20 >= {s} or eg.gl20 f20, eg.gs10 >= {s} or eg.gls10 sm, eg.gs20 >= {s} or eg.gls20 f20sm,
              (select coalesce(t.unterthema, t.schluessel) from schule.einheit x join schule.thema t on t.id = x.thema_id where x.id = eg.einheit_id) flug,
              (select q->>'titel' from schule.einheit x, jsonb_array_elements(coalesce(x.inhalt->'etappen', '[]'::jsonb)) q where x.id = eg.einheit_id and q->>'lernziel' = eg.lz limit 1) etappe,
              (select y.kann from schule.einheit x join schule.etappe_text y on y.thema_id = x.thema_id and y.lernziel = eg.lz where x.id = eg.einheit_id) kann
         from eg),
aus as (
  select k.id l, 1 nr, jsonb_build_object('lernender_id', k.id, 'teil', 'oben', 'regel', jsonb_build_object('fehler', {s}, 'lerntage', {lt}),
           'anzahl', (select count(*) from ev where ev.l = k.id and ev.haupt),
           'etappen', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('einheit_id', ev.einheit_id, 'lernziel', ev.lz, 'flug', ev.flug, 'etappe', ev.etappe,
                         'kann', ev.kann, 'grund', to_jsonb(array_remove(array[case when ev.g10 >= {s} then 'fehler' end, case when ev.gl10 then 'gleiche_aufgabe' end], null)),
                         'fehler_gewichtet', ev.g10, 'fehler', ev.n10, 'antworten', ev.a10, 'stufen', ev.stufen)) order by ev.g10 desc, ev.flug, ev.lz), '[]'::jsonb)
                         from ev where ev.l = k.id and ev.haupt)) j from k
  union all
  select k.id, 2, jsonb_build_object('lernender_id', k.id, 'teil', 'knapp', 'fehler_gewichtet', {s - 1},
           'anzahl', (select count(*) from ev where ev.l = k.id and not ev.haupt and ev.g10 = {s - 1}),
           'etappen', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('einheit_id', ev.einheit_id, 'lernziel', ev.lz, 'flug', ev.flug, 'etappe', ev.etappe,
                         'antworten', ev.a10)) order by ev.flug, ev.lz), '[]'::jsonb) from ev where ev.l = k.id and not ev.haupt and ev.g10 = {s - 1})) from k
  union all
  select k.id, 3, jsonb_build_object('lernender_id', k.id, 'teil', 'varianten',
           'haupt', (select count(*) from ev where ev.l = k.id and ev.haupt), 'schwelle_3', (select count(*) from ev where ev.l = k.id and ev.s3),
           'fenster_20', (select count(*) from ev where ev.l = k.id and ev.f20), 'selbst_mit', (select count(*) from ev where ev.l = k.id and ev.sm),
           'fenster_20_selbst_mit', (select count(*) from ev where ev.l = k.id and ev.f20sm)) from k
  union all
  select k.id, 4, jsonb_build_object('lernender_id', k.id, 'teil', 'wegfall', 'fenster_von', (select f.von10 from f where f.l = k.id),
           'zahlendreher', (select count(*) from b where b.l = k.id and b.in10 and b.zaehlt and b.dreher),
           'knobel', (select count(*) from b where b.l = k.id and b.in10 and b.roh and (b.pool = 'bonus' or b.typ = 'knobel')),
           'selbst_berichtigt', (select count(*) from b where b.l = k.id and b.in10 and b.zaehlt and b.selbst),
           'expedition', (select count(*) from b where b.l = k.id and b.in10 and b.roh and b.pool = 'expedition')) from k)
select aus.j::text auswertung from aus order by aus.l, aus.nr;
"""


AUSWERTUNG = auswertung()


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'cockpit_s1_einspielen.sql': e, AUS / 'cockpit_s1_probe.sql': paket(True), AUS / 'cockpit_s1_md5_lesen.sql': MD5_LESEN,
            AUS / 'cockpit_auswertung_lesen.sql': AUSWERTUNG}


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
        for f, m in stand().items():
            print(f'{f}: {m}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
