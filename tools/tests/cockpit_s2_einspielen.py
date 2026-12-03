"""COCKPIT-S2 – Server für das Lehrer-Cockpit „Was wackelt“, Schritt 2: Besprechung, „Besprochen“, Ablage, Neue Aufgabe, Nachprüfung, „wieder da“.

Grundlage: inhalte/plan/cockpit-schnittstelle.md (Schritt 2), Entwurf 5j (Zweig helfer-design-ww5, besprechung.html), Festlegungen des Nutzers.
Setzt COCKPIT-S1 (live) und WD-6 (live) voraus.
Erzeugt die Migration supabase/migrations/20261222_cockpit_s2.sql und die Pakete
  tools/tests/aus/cockpit_s2_probe.sql       Probelauf: legt an, prüft und endet IMMER mit einer Ausnahme („bestanden“ nur, wenn ALLES geprüft ist,
                                             sonst „NICHT vollständig (…)“). ALLES zurückgerollt.
  tools/tests/aus/cockpit_s2_einspielen.sql  dasselbe, bleibt bei Erfolg eingespielt
  tools/tests/aus/cockpit_s2_md5_lesen.sql   reine SELECT-Abfrage (Stand live)
Geändert werden NUR: schule.cockpit_lesen (S1) und schule.mischkarten (WD-6). schule.mischkarten_waehlen bleibt UNVERÄNDERT (Voraussetzung über md5).
Ohne besprochene Etappe läuft mischkarten Schritt für Schritt wie bisher (die Nachprüfungskarten werden nur vorangestellt, wenn es welche gibt);
die Selbstprüfung vergleicht je aktivem Kind die Ausgabe von mischkarten vorher/nachher bei gleichem Zufallsstart (in Untertransaktionen).
Weiche: alles alt -> anlegen/ersetzen; alles neu -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion, lock_timeout 3 s, kein DROP/DELETE.
Aufruf:  python3 -I tools/tests/cockpit_s2_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import cockpit_s1_einspielen as S1  # noqa: E402
import wd6_einspielen as W  # noqa: E402

MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = MIG / '20261222_cockpit_s2.sql'
sq = S1.sq


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def rep(b, a, n_, anzahl=1):
    assert b.count(a) == anzahl, (a[:100], b.count(a))
    return b.replace(a, n_)


# Einstellbare Regeln (schule.regel, gelesen über schule.wd_regel): (Schlüssel, Standard, kleinster, größter, Hinweis)
REGELN = [
    ('cockpit_nachpruefung_anzahl', 3, 1, 10, 'COCKPIT-S2: höchstens so viele Nachprüfungs-Antworten (je Lerntag eine, je Aufgabe einmal) nach „Besprochen“'),
    ('cockpit_nachpruefung_richtig', 2, 1, 10, 'COCKPIT-S2: so viele richtige Nachprüfungs-Antworten = bestanden (höchstens cockpit_nachpruefung_anzahl); ist das nicht mehr erreichbar = nicht bestanden (wieder da)'),
    ('cockpit_nachpruefung_lerntage', 10, 3, 60, 'COCKPIT-S2: Frist der Nachprüfung in Lerntagen ab dem Besprechungstag; danach „überfällig“ (bleibt offen)'),
    ('cockpit_nachpruefung_je_lerntag', 3, 1, 10, 'COCKPIT-S2: höchstens so viele Nachprüfungskarten je Lerntag (je Etappe und Lerntag höchstens eine)'),
]

MW, MK = W.MW, W.MK
MW_LIVE = W.NEU[MW]                       # mischkarten_waehlen (WD-6) – bleibt unverändert
MK_ALT = W.NEU[MK]                        # mischkarten (WD-6) – wird ergänzt
LESEN_F = 'schule.cockpit_lesen(bigint)'
LESEN_ALT = S1.LESEN_BODY
LESEN_KOPF = S1.LESEN[1]
API_KOPF = S1.API_KOPF

# ---------- neue Funktionen ----------
NP_AUFGABE = ('schule.cockpit_np_aufgabe(schule.aufgabe, bigint[])',
              "create or replace function schule.cockpit_np_aufgabe(a schule.aufgabe, p_ohne bigint[])\n"
              " returns boolean language sql immutable set search_path to ''\n", """
  -- Gegenprüfung 1372: EINE Aufgabenmenge für Wertung und Auswahl der Nachprüfung: freigegeben, zählend (zaehlt nicht 'nein'), Übung/Test/Korrektur/
  -- Sicherung, keine Knobelaufgabe, nicht in p_ohne (Fehler-Aufgaben der Besprechung und Neue Aufgabe). Die Auswahl verlangt zusätzlich Übung, Stufe 2/3.
  select a.freigegeben and schule.aufgabe_zaehlt(a) and a.pool in ('uebung', 'test', 'korrektur', 'sicherung') and coalesce(a.typ, '') <> 'knobel'
         and not (a.id = any(coalesce(p_ohne, '{}')));
""", 'COCKPIT-S2: zulässige Aufgabe der Nachprüfung (gleiche Menge für Wertung und Auswahl) – nur lesen')

VORHER = ('schule.cockpit_versuch_erstwert()',
          "create or replace function schule.cockpit_versuch_erstwert()\n returns trigger language plpgsql security definer set search_path to ''\n", """
-- COCKPIT-S2 (Gegenprüfungen 1372, 1374, 1378), Trigger AFTER INSERT auf schule.versuch, für JEDE neue Antwort (1378): hält den Erstwert der
-- tatsächlich eingetragenen Antwort fest (richtig, Tipp, Anlauf, leer) mit der EREIGNISZEIT clock_timestamp() – nicht new.am (= Beginn der Transaktion).
-- Feuert nur beim echten INSERT (ein UPSERT, der eine vorhandene Zeile ändert, feuert ihn nicht). Nimmt KEINE Sperre: Antwortwege bekommen durch S2 keine
-- neue Sperrfolge. Die Ereigniszeit entsteht, während die Antwort die Tabellensperre ROW EXCLUSIVE auf schule.versuch hält; „Besprochen“/„Zurücknehmen“
-- nehmen ihre Zeit unter SHARE auf schule.versuch – so sind beide eindeutig geordnet. Leer = Server-Zeile für eine unbeantwortete Testaufgabe
-- (client_id 'srv:leer…' oder Testantwort ohne antwort). Zeilen OHNE Erstwert sind vor dem Einspielen entstanden und zählen nie (1378).
begin
  insert into schule.cockpit_np_erstwert (versuch_id, lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, zeile_am, testsitzung_id, leer)
  values (new.id, new.lernender_id, new.aufgabe_id, new.richtig, new.hilfe, new.anlauf, clock_timestamp(), new.am, new.testsitzung_id,
          coalesce(new.client_id, '') like 'srv:leer%' or (new.testsitzung_id is not null and new.antwort is null))
  on conflict (versuch_id) do nothing;
  return null;
end """, 'COCKPIT-S2: Trigger nach dem Eintragen einer Antwort – Erstwert mit Ereigniszeit für die Nachprüfung (keine Sperre)')

SEITHER = ('schule.cockpit_np_seither(bigint, bigint, text, timestamp with time zone)',
           "create or replace function schule.cockpit_np_seither(p_l bigint, p_e bigint, p_lz text, p_seit timestamp with time zone)\n"
           " returns boolean language sql stable set search_path to ''\n", """
  -- Gegenprüfung 1378: hat das Kind in der Etappe nach p_seit geantwortet? Dieselbe Grundlage wie die Nachprüfung: nur Antworten mit Erstwert (beim
  -- Eintragen nach dem Einspielen festgehalten; Zeilen ohne Erstwert stammen von vorher), Ereigniszeit des Erstwerts, leere Server-Testzeilen zählen nicht.
  -- Eine echte Antwort mit Tipp zählt hier (sperrt die Rücknahme), auch wenn sie in der Nachprüfung ausgelassen wird.
  select exists (select 1 from schule.cockpit_np_erstwert ew join schule.aufgabe a on a.id = ew.aufgabe_id
                  where ew.lernender_id = p_l and a.einheit_id = p_e and a.variante_gruppe = p_lz and not ew.leer and ew.am > p_seit);
""", 'COCKPIT-S2: Antwort in der Etappe seit einem Zeitpunkt (Erstwert, ohne leere Testzeilen) – für das Zurücknehmen; nur lesen')

NACHPRUEFUNG = ('schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])',
                "create or replace function schule.cockpit_nachpruefung(p_l bigint, p_e bigint, p_lz text, p_seit timestamp with time zone, p_stufe smallint, p_ohne bigint[])\n"
                " returns jsonb language plpgsql stable set search_path to ''\n", """
-- Nachprüfung einer besprochenen Etappe (rechnet aus den Antworten, schreibt nichts). Gezählt werden nach „Besprochen“, in der Reihenfolge, in der
-- Antworten endgültig werden, Erstantworten (1. Anlauf bzw. Testantwort, nie der 2. Anlauf) auf ANDERE Aufgaben derselben Etappe aus der Menge
-- schule.cockpit_np_aufgabe (p_ohne = Fehler-Aufgaben der Besprechung und Neue Aufgabe) – jede Stufe, gleich über welchen Weg. p_stufe nur mitgegeben.
-- Gegenprüfung 1372:
--   - Wertung = Erstwert beim Eintragen (schule.cockpit_np_erstwert), nicht der heutige Stand der Zeile;
--   - Testantworten erst, wenn die Testsitzung abgeschlossen ist; Zeitpunkt und Lerntag = Abschluss der Sitzung (laufende Tests zählen nicht);
--   - Antwort mit Tipp wird ausgelassen (zählt weder richtig noch falsch);
--   - Gegenprüfung 1374: Zeit = Ereigniszeit des Erstwerts (nach dem Eintragen genommen, nicht Transaktionsbeginn); leere Server-Zeilen unbeantworteter
--     Testaufgaben (srv:leer, ohne antwort) werden ausgelassen – weder gezählt noch falsch noch „heute“.
-- Je Lerntag höchstens eine, jede Aufgabe einmal. Ergebnis, sobald es feststeht: cockpit_nachpruefung_richtig richtige -> bestanden; so viele falsche,
-- dass das nicht mehr erreichbar ist -> nicht_bestanden; sonst offen (überfällig nach cockpit_nachpruefung_lerntage). zu_wenige_aufgaben: „bestanden“ mit
-- den übrigen Aufgaben nicht mehr erreichbar – bleibt offen, nie stillschweigend bestanden.
declare v_soll int := schule.wd_regel('cockpit_nachpruefung_anzahl', 3); v_frist int := schule.wd_regel('cockpit_nachpruefung_lerntage', 10);
  v_noetig int; v_falsch_max int; r record; v_tage date[] := '{}'; v_aufg bigint[] := '{}'; v_ant jsonb := '[]'::jsonb; v_ok int := 0; v_n int := 0;
  v_verf int; v_lt int; v_status text := 'offen'; v_ende timestamptz; v_heute date := schule.heute_tag(p_l); v_heute_n int := 0; v_tipp int := 0;
begin
  v_noetig := least(greatest(schule.wd_regel('cockpit_nachpruefung_richtig', 2), 1), v_soll);
  v_falsch_max := v_soll - v_noetig + 1;   -- so viele falsche: „bestanden“ nicht mehr erreichbar
  select count(*)::int into v_verf from schule.aufgabe x
   where x.einheit_id = p_e and x.variante_gruppe = p_lz and schule.cockpit_np_aufgabe(x, p_ohne);
  for r in select v.id, v.aufgabe_id, w.zeit, schule.lern_datum(p_l, w.zeit) tag, w.richtig, w.hilfe, v.testsitzung_id is not null test
             from schule.versuch v join schule.aufgabe x on x.id = v.aufgabe_id
             join schule.cockpit_np_erstwert ew on ew.versuch_id = v.id      -- 1378: nur Antworten mit Erstwert (Zeilen von vor dem Einspielen zählen nie)
             left join schule.testsitzung t on t.id = v.testsitzung_id
             cross join lateral (select case when v.testsitzung_id is null then ew.am else t.abgeschlossen_am end zeit,
                                        ew.richtig, coalesce(ew.hilfe, 0) hilfe, coalesce(ew.anlauf, 1) anlauf, ew.am, ew.leer) w
            where v.lernender_id = p_l and x.einheit_id = p_e and x.variante_gruppe = p_lz and w.am > p_seit and w.anlauf <> 2 and not w.leer
              and schule.cockpit_np_aufgabe(x, p_ohne)
              and (v.testsitzung_id is null or (t.status = 'abgeschlossen' and t.abgeschlossen_am is not null))
            order by w.zeit, v.id loop
    exit when v_status <> 'offen';
    if r.hilfe > 0 then v_tipp := v_tipp + 1; continue; end if;   -- mit Tipp: ausgelassen
    continue when r.tag = any(v_tage) or r.aufgabe_id = any(v_aufg);
    v_tage := v_tage || r.tag; v_aufg := v_aufg || r.aufgabe_id; v_n := v_n + 1;
    if r.richtig then v_ok := v_ok + 1; end if;
    if r.tag = v_heute then v_heute_n := v_heute_n + 1; end if;
    v_ant := v_ant || jsonb_build_object('versuch_id', r.id, 'aufgabe_id', r.aufgabe_id, 'tag', r.tag, 'richtig', r.richtig, 'test', r.test);
    if v_ok >= v_noetig then v_status := 'bestanden'; v_ende := r.zeit;
    elsif v_n - v_ok >= v_falsch_max then v_status := 'nicht_bestanden'; v_ende := r.zeit; end if;
  end loop;
  select count(*)::int into v_lt from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik'
     and d.datum >= schule.lern_datum(p_l, p_seit) and d.datum <= v_heute;
  return jsonb_build_object('soll', v_soll, 'richtig_noetig', v_noetig, 'falsch_grenze', v_falsch_max, 'gezaehlt', v_n, 'richtig', v_ok, 'falsch', v_n - v_ok,
           'status', v_status, 'entschieden_am', v_ende, 'fehlerstufe', p_stufe, 'frist_lerntage', v_frist, 'lerntage_seit', v_lt,
           'ueberfaellig', v_status = 'offen' and v_lt > v_frist, 'heute', v_heute_n, 'antworten', v_ant, 'mit_tipp_ausgelassen', v_tipp,
           'aufgaben_verfuegbar', v_verf, 'zu_wenige_aufgaben', v_status = 'offen' and greatest(v_verf - v_n, 0) < v_noetig - v_ok);
end """, 'COCKPIT-S2: Stand der Nachprüfung einer besprochenen Etappe (andere Aufgaben als Fehler-Aufgaben und Neue Aufgabe, jede Stufe, je Lerntag eine, je Aufgabe einmal; 2 von 3 richtig = bestanden) – nur lesen')

STAND = ('schule.cockpit_besprochen_stand(bigint)',
         "create or replace function schule.cockpit_besprochen_stand(p_l bigint)\n"
         " returns table (einheit_id bigint, lernziel text, besprechung_id bigint, besprochen_am timestamp with time zone, stufe smallint, neue_aufgabe_id bigint,\n"
         "                anzahl integer, np jsonb, neuer_fehler boolean, fehler_aufgaben bigint[])\n"
         " language sql stable set search_path to ''\n", """
  -- je Etappe der LETZTE Vermerk „Besprochen“ (nicht entfernt) mit Nachprüfung und ob seither ein neuer endgültiger Fehler kam
  with x as (select distinct on (e.einheit_id, e.lernziel) e.einheit_id, e.lernziel, e.besprechung_id, e.besprochen_am, e.stufe, e.neue_aufgabe_id, e.fehler_aufgaben,
                    (select count(*)::int from schule.cockpit_besprechung_etappe y where y.lernender_id = p_l and y.einheit_id = e.einheit_id
                        and y.lernziel = e.lernziel and y.besprochen_am is not null and y.entfernt_am is null) anzahl
               from schule.cockpit_besprechung_etappe e
              where e.lernender_id = p_l and e.besprochen_am is not null and e.entfernt_am is null
              order by e.einheit_id, e.lernziel, e.besprochen_am desc, e.id desc)
  select x.einheit_id, x.lernziel, x.besprechung_id, x.besprochen_am, x.stufe, x.neue_aufgabe_id, x.anzahl,
         schule.cockpit_nachpruefung(p_l, x.einheit_id, x.lernziel, x.besprochen_am, x.stufe, array_remove(x.fehler_aufgaben || x.neue_aufgabe_id, null)),
         exists (select 1 from schule.cockpit_bearbeitungen(p_l, schule.lern_datum(p_l, x.besprochen_am)) b
                  where b.einheit_id = x.einheit_id and b.lernziel = x.lernziel and b.falsch and b.am > x.besprochen_am),
         x.fehler_aufgaben
    from x;
""", 'COCKPIT-S2: je Etappe der letzte Vermerk „Besprochen“ mit Nachprüfung und neuem Fehler – nur lesen')

NP_KARTEN = ('schule.cockpit_np_karten(bigint, bigint)',
             "create or replace function schule.cockpit_np_karten(p_l bigint, p_einheit bigint)\n"
             " returns jsonb language sql stable set search_path to ''\n", """
  -- Nachprüfungskarten für mischkarten (Vorrang vor allen übrigen Mischkarten): je offener Nachprüfung höchstens EINE Karte, nur gelandete Etappen.
  -- Tagesbudget (Gegenprüfung 1372) je Kind und Lerntag: höchstens cockpit_nachpruefung_je_lerntag Etappen, gezählt aus dem Ausgabe-Log
  -- schule.cockpit_np_ausgabe (jede heute ausgegebene Nachprüfungskarte, auch verfallen, eingelöst oder aus einem anderen Flug) und den heute gezählten
  -- Nachprüfungsantworten aller besprochenen Etappen (auch heute abgeschlossener). Je Etappe und Lerntag höchstens eine: nicht, wenn die Etappe heute im
  -- Budget steht, heute schon dran war oder eine gültige offene Mischkarte hat (dieser Flug, jünger als 24 Stunden – Nachtrag 03.12.).
  -- Aufgabe: Übung, Stufe 2/3 (als Mischkarte zulässig) aus der Menge schule.cockpit_np_aufgabe, nicht schon gezählt; Reihenfolge: Stufe >= Fehlerstufe,
  -- ungesehene, niedrigere Stufe. Format wie mischkarten_waehlen, dazu nachpruefung: true.
  with bs as (select s.* from schule.cockpit_besprochen_stand(p_l) s),
  o as (select bs.* from bs where bs.np->>'status' = 'offen'),
  hd as (select schule.heute_tag(p_l) d),
  heute_et as (select n.einheit_id, n.lernziel from schule.cockpit_np_ausgabe n, hd where n.lernender_id = p_l and n.tag = hd.d
               union
               select bs.einheit_id, bs.lernziel from bs, hd where exists (select 1 from jsonb_array_elements(bs.np->'antworten') g where (g->>'tag')::date = hd.d)),
  k as (
    select o.besprochen_am, o.einheit_id, o.lernziel, a.id aufgabe_id,
           schule.aufgabe_anzeige(a, true) || jsonb_build_object('einheit_id', o.einheit_id,
             'quelle', case when o.einheit_id = p_einheit then 'flug' when b.kontinent_id = (select b2.kontinent_id from schule.einheit e2 join schule.block b2 on b2.id = e2.block_id where e2.id = p_einheit) then 'kontinent' else 'aelter' end,
             'faellig', coalesce(schule.karte_faellig(ks), false), 'stadt', b.stadt,
             'etappe', (select et->>'titel' from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) et where et->>'lernziel' = o.lernziel limit 1),
             'nachpruefung', true) j
      from o join schule.karte_stand ks on ks.lernender_id = p_l and ks.einheit_id = o.einheit_id and ks.lernziel = o.lernziel and ks.sitzt
      join schule.einheit e on e.id = o.einheit_id join schule.block b on b.id = e.block_id
      cross join lateral (select a.* from schule.aufgabe a
                           where a.einheit_id = o.einheit_id and a.variante_gruppe = o.lernziel and a.pool = 'uebung' and a.stufe in (2, 3)
                             and schule.cockpit_np_aufgabe(a, array_remove(o.fehler_aufgaben || o.neue_aufgabe_id, null))
                             and not exists (select 1 from jsonb_array_elements(o.np->'antworten') g where (g->>'aufgabe_id')::bigint = a.id)   -- schon gezählt
                           order by a.stufe < o.stufe, exists (select 1 from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id), a.stufe, a.id limit 1) a
     where e.status in ('geprueft', 'freigegeben')
       and not exists (select 1 from heute_et h where h.einheit_id = o.einheit_id and h.lernziel = o.lernziel)
       and not schule.etappe_heute_beantwortet(p_l, o.einheit_id, o.lernziel)
       and not exists (select 1 from schule.misch_ausgabe m join schule.aufgabe a2 on a2.id = m.aufgabe_id
                        where m.lernender_id = p_l and m.eingeloest_am is null and m.verfallen_am is null and a2.einheit_id = o.einheit_id and a2.variante_gruppe = o.lernziel
                          and m.einheit_id is not distinct from p_einheit and m.ausgegeben_am >= now() - interval '24 hours'))
  select coalesce(jsonb_agg(q.j order by q.besprochen_am, q.einheit_id, q.lernziel), '[]'::jsonb)
    from (select k.* from k order by k.besprochen_am, k.einheit_id, k.lernziel
           limit greatest(schule.wd_regel('cockpit_nachpruefung_je_lerntag', 3) - (select count(*) from heute_et), 0)) q;
""", 'COCKPIT-S2: Nachprüfungskarten eines Kindes für mischkarten (Vorrang, je Etappe eine, Tageshöchstzahl) – nur lesen')

NEUE_AUFGABE = ('schule.cockpit_neue_aufgabe(bigint, bigint, text, smallint, bigint[])',
                "create or replace function schule.cockpit_neue_aufgabe(p_l bigint, p_e bigint, p_lz text, p_stufe smallint, p_ohne bigint[])\n"
                " returns table (aufgabe_id bigint, gesehen_am timestamp with time zone) language sql stable set search_path to ''\n", """
  -- „Neue Aufgabe“ für die Besprechung: gleiche Etappe, Übung, freigegeben, zählend, Stufe >= Fehlerstufe, nicht unter den Fehler-Aufgaben;
  -- vom Kind noch nie beantwortet (niedrigste Stufe, dann id); gibt es keine, die am längsten nicht gesehene (mit Datum)
  select a.id, (select max(v.am) from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id)
    from schule.aufgabe a
   where a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a)
     and least(greatest(coalesce(a.stufe, 2), 1), 3) >= p_stufe and not (a.id = any(coalesce(p_ohne, '{}')))
   order by (select max(v.am) from schule.versuch v where v.lernender_id = p_l and v.aufgabe_id = a.id) nulls first, a.stufe, a.id
   limit 1;
""", 'COCKPIT-S2: Neue Aufgabe für die Besprechung (ungesehen, sonst am längsten nicht gesehen) – nur lesen')

FEHLER_AUFGABEN = ('schule.cockpit_fehler_aufgaben(bigint, bigint, text, timestamp with time zone, timestamp with time zone)',
                   "create or replace function schule.cockpit_fehler_aufgaben(p_l bigint, p_e bigint, p_lz text, p_nach timestamp with time zone, p_bis timestamp with time zone)\n"
                   " returns table (aufgabe_id bigint, stufe smallint, falsch integer, selbst_berichtigt integer, zuletzt timestamp with time zone)\n"
                   " language sql stable set search_path to ''\n", """
  -- Fehler-Aufgaben einer Etappe zwischen dem letzten früheren „Besprochen“ (p_nach) und p_bis (null = jetzt): endgültig falsch oder selbst berichtigt
  select b.aufgabe_id, max(b.stufe)::smallint, (count(*) filter (where b.falsch))::int, (count(*) filter (where b.selbst_berichtigt))::int, max(b.am)
    from schule.cockpit_bearbeitungen(p_l, coalesce(schule.lern_datum(p_l, p_nach), date '2000-01-01')) b
   where b.einheit_id = p_e and b.lernziel = p_lz and (b.falsch or b.selbst_berichtigt)
     and (p_nach is null or b.am > p_nach) and (p_bis is null or b.am <= p_bis)
   group by b.aufgabe_id;
""", 'COCKPIT-S2: Fehler-Aufgaben einer Etappe seit dem letzten früheren „Besprochen“ – nur lesen')

ETAPPE_BODY = """
declare v_b schule.cockpit_besprechung; v_x schule.cockpit_besprechung_etappe; v_nach timestamptz; v_stufe smallint; v_fa bigint[]; v_neu record;
begin
  if p_e is null or coalesce(p_lz, '') = '' then raise exception 'einheit_id und lernziel nötig' using errcode = 'P0001'; end if;
  if not exists (select 1 from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = p_e and q->>'lernziel' = p_lz) then
    raise exception 'Etappe nicht gefunden' using errcode = 'P0001'; end if;
  select * into v_b from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  if p_entfernen then
    if v_b.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'keine offene Besprechung'); end if;
    select * into v_x from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null;
    if v_x.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'nicht in der Besprechung', 'besprechung_id', v_b.id); end if;
    if v_x.besprochen_am is not null then raise exception 'Etappe ist schon besprochen – erst zurücknehmen' using errcode = 'P0001'; end if;
    update schule.cockpit_besprechung_etappe set entfernt_am = clock_timestamp() where id = v_x.id;
    perform schule.cockpit_besprechung_ablegen(v_b.id);
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id);
  end if;
  if v_b.id is null then
    insert into schule.cockpit_besprechung (lernender_id, von) values (p_l, p_von) returning * into v_b;
  end if;
  if exists (select 1 from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null) then
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'schon in der Besprechung', 'besprechung_id', v_b.id);
  end if;
  -- Fehlerstufe und Fehler-Aufgaben seit dem letzten früheren „Besprochen“ dieser Etappe; Neue Aufgabe (nur gezeigt, gespeichert wird welche)
  select max(y.besprochen_am) into v_nach from schule.cockpit_besprechung_etappe y
   where y.lernender_id = p_l and y.einheit_id = p_e and y.lernziel = p_lz and y.besprochen_am is not null and y.entfernt_am is null;
  select coalesce(max(f.stufe), 2)::smallint, coalesce(array_agg(f.aufgabe_id), '{}') into v_stufe, v_fa
    from schule.cockpit_fehler_aufgaben(p_l, p_e, p_lz, v_nach, null) f;
  select * into v_neu from schule.cockpit_neue_aufgabe(p_l, p_e, p_lz, v_stufe, v_fa);
  insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_von, stufe, neue_aufgabe_id, neue_gesehen_am)
  values (v_b.id, p_l, p_e, p_lz, p_von, v_stufe, v_neu.aufgabe_id, v_neu.gesehen_am) returning * into v_x;
  return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'etappe_id', v_x.id);
end """

ABLEGEN_BODY = """
  -- abgelegt, wenn die Besprechung Etappen hat und alle besprochen sind (kein automatisches Ablegen nach Zeit)
  update schule.cockpit_besprechung b set abgelegt_am = now()
   where b.id = p_b and b.abgelegt_am is null
     and exists (select 1 from schule.cockpit_besprechung_etappe x where x.besprechung_id = p_b and x.entfernt_am is null)
     and not exists (select 1 from schule.cockpit_besprechung_etappe x where x.besprechung_id = p_b and x.entfernt_am is null and x.besprochen_am is null)
  returning b.abgelegt_am is not null;
"""

BESPROCHEN_BODY = """
declare v_b schule.cockpit_besprechung; v_x schule.cockpit_besprechung_etappe; v_nach timestamptz; v_stufe smallint; v_abgelegt boolean; v_fa bigint[];
  v_zeit timestamptz;
begin
  -- Gegenprüfungen 1372/1374: Tabellensperre SHARE auf schule.versuch (wartet auf alle laufenden Antwort-Transaktionen, hält neue bis zum Ende dieser
  -- Aktion an; höchstens 3 s, sonst Abbruch „bitte erneut versuchen“), danach die Zeit. Jede Antwort hat damit eine Ereigniszeit eindeutig vor oder nach
  -- „Besprochen“/„Zurücknehmen“. Die Antwortwege bekommen keine neue Sperre und keine neue Sperrfolge.
  perform set_config('lock_timeout', '3s', true);
  lock table schule.versuch in share mode;
  v_zeit := clock_timestamp();
  select * into v_b from schule.cockpit_besprechung b where b.id = p_b and b.lernender_id = p_l;
  if v_b.id is null then raise exception 'Besprechung nicht gefunden' using errcode = 'P0001'; end if;
  select * into v_x from schule.cockpit_besprechung_etappe x where x.besprechung_id = p_b and x.einheit_id = p_e and x.lernziel = p_lz and x.entfernt_am is null;
  if v_x.id is null then raise exception 'Etappe ist nicht in dieser Besprechung' using errcode = 'P0001'; end if;
  if p_zurueck then
    -- Zurücknehmen: nur in der zuletzt angelegten Besprechung des Kindes und nur, solange das Kind in der Etappe seither nichts beantwortet hat
    if v_x.besprochen_am is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'nicht besprochen'); end if;
    if v_b.id <> (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l) then
      raise exception 'Zurücknehmen nur in der zuletzt angelegten Besprechung' using errcode = 'P0001'; end if;
    if schule.cockpit_np_seither(p_l, p_e, p_lz, v_x.besprochen_am) then
      raise exception 'Nachprüfung läuft schon – das Kind hat in der Etappe seither geantwortet' using errcode = 'P0001'; end if;
    update schule.cockpit_besprechung_etappe set besprochen_am = null, besprochen_von = null, zurueck_am = v_zeit, fehler_aufgaben = '{}' where id = v_x.id;
    update schule.cockpit_besprechung set abgelegt_am = null where id = v_b.id and abgelegt_am is not null;
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'offen', true);
  end if;
  if v_x.besprochen_am is not null then
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'schon besprochen', 'besprochen_am', v_x.besprochen_am); end if;
  -- Fehlerstufe neu (bis jetzt aufgelaufene Fehler); alle bisherigen Fehler der Etappe gelten ab jetzt als erledigt
  select max(y.besprochen_am) into v_nach from schule.cockpit_besprechung_etappe y
   where y.lernender_id = p_l and y.einheit_id = p_e and y.lernziel = p_lz and y.besprochen_am is not null and y.entfernt_am is null;
  select coalesce(max(f.stufe), v_x.stufe)::smallint, coalesce(array_agg(f.aufgabe_id order by f.aufgabe_id), '{}') into v_stufe, v_fa
    from schule.cockpit_fehler_aufgaben(p_l, p_e, p_lz, v_nach, null) f;
  -- die Fehler-Aufgaben dieser Besprechung werden festgehalten: sie zählen nicht als Nachprüfung und kommen nicht als Nachprüfungskarte
  update schule.cockpit_besprechung_etappe set besprochen_am = v_zeit, besprochen_von = p_von, stufe = greatest(v_stufe, v_x.stufe), fehler_aufgaben = v_fa
   where id = v_x.id;
  v_abgelegt := coalesce(schule.cockpit_besprechung_ablegen(v_b.id), false);
  return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'besprochen_am', v_zeit, 'abgelegt', v_abgelegt);
end """

BLESEN_BODY = """
declare v_b schule.cockpit_besprechung;
begin
  if p_b is null then select * into v_b from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  else select * into v_b from schule.cockpit_besprechung b where b.id = p_b and b.lernender_id = p_l;
       if v_b.id is null then raise exception 'Besprechung nicht gefunden' using errcode = 'P0001'; end if; end if;
  return jsonb_build_object('ok', true, 'stand', 2, 'lernender_id', p_l,
    'besprechung', case when v_b.id is not null then jsonb_strip_nulls(jsonb_build_object('id', v_b.id, 'angelegt_am', v_b.angelegt_am, 'von', v_b.von,
      'abgelegt_am', v_b.abgelegt_am, 'offen', v_b.abgelegt_am is null,
      'zuletzt_angelegt', v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l),
      'etappen', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object(
          'einheit_id', x.einheit_id, 'lernziel', x.lernziel, 'hinzugefuegt_am', x.hinzugefuegt_am, 'stufe', x.stufe,
          'flug', (select coalesce(t.unterthema, t.schluessel) from schule.einheit e join schule.thema t on t.id = e.thema_id where e.id = x.einheit_id),
          'titel', (select q->>'titel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q where e.id = x.einheit_id and q->>'lernziel' = x.lernziel limit 1),
          'kann', (select y.kann from schule.einheit e join schule.etappe_text y on y.thema_id = e.thema_id and y.lernziel = x.lernziel where e.id = x.einheit_id),
          'erklaerung', jsonb_build_object('einheit_id', x.einheit_id, 'lernziel', x.lernziel),
          'besprochen_am', x.besprochen_am, 'besprochen_von', x.besprochen_von,
          'zuruecknehmbar', x.besprochen_am is not null and v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l)
                            and not schule.cockpit_np_seither(p_l, x.einheit_id, x.lernziel, x.besprochen_am),
          'nachpruefung', case when x.besprochen_am is not null then schule.cockpit_nachpruefung(p_l, x.einheit_id, x.lernziel, x.besprochen_am, x.stufe, array_remove(x.fehler_aufgaben || x.neue_aufgabe_id, null)) end,
          -- Fehler-Aufgaben: dieselbe Aufgabe OHNE Antwort des Kindes, mit Lösung und Lösungsweg (zum Aufklappen) und Regel-Kennung
          'fehler_aufgaben', (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                  'stufe', f.stufe, 'falsch', f.falsch, 'selbst_berichtigt', f.selbst_berichtigt, 'zuletzt', f.zuletzt,
                                  'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg,
                                  'regel', (select r.regel from schule.aufgabe_regel r where r.aufgabe_id = a.id)))
                                  order by f.zuletzt desc, a.id), '[]'::jsonb)
                                from schule.cockpit_fehler_aufgaben(p_l, x.einheit_id, x.lernziel,
                                       (select max(y.besprochen_am) from schule.cockpit_besprechung_etappe y where y.lernender_id = p_l and y.einheit_id = x.einheit_id
                                           and y.lernziel = x.lernziel and y.besprochen_am is not null and y.entfernt_am is null and y.id <> x.id
                                           and y.besprochen_am < coalesce(x.besprochen_am, 'infinity')),
                                       x.besprochen_am) f join schule.aufgabe a on a.id = f.aufgabe_id),
          'neue_aufgabe', (select jsonb_strip_nulls(jsonb_build_object('id', a.id, 'antworttyp', a.antworttyp, 'frage', a.frage, 'antworten', a.antworten,
                                  'stufe', a.stufe, 'loesung', schule.loesung_sicht(a), 'loesungsweg', a.loesungsweg, 'schon_gesehen_am', x.neue_gesehen_am))
                             from schule.aufgabe a where a.id = x.neue_aufgabe_id)))
          order by x.hinzugefuegt_am, x.id), '[]'::jsonb)
          from schule.cockpit_besprechung_etappe x where x.besprechung_id = v_b.id and x.entfernt_am is null))) end,
    'fruehere', (select coalesce(jsonb_agg(jsonb_build_object('id', b.id, 'angelegt_am', b.angelegt_am, 'abgelegt_am', b.abgelegt_am,
                   'etappen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = b.id and x.entfernt_am is null),
                   'besprochen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = b.id and x.entfernt_am is null and x.besprochen_am is not null))
                   order by b.id desc), '[]'::jsonb)
                   from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is not null));
end """

ANFRAGE = """
  -- Gegenprüfung 1357: dieselbe Anfrage (anfrage_id) noch einmal -> dieselbe Antwort, nichts geändert; andere Anfrage mit gleicher ID -> Fehler
  if coalesce(p_daten->>'anfrage_id', '') !~ '^[A-Za-z0-9_.:-]{8,100}$' then raise exception 'anfrage_id: 8–100 Zeichen (Buchstaben, Ziffern, _ . : -)' using errcode = 'P0001'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.cockpit_besprechung'), v_l::int);
  v_md5 := md5(%(aktion)s || ':' || (p_daten - 'anfrage_id')::text);
  select * into v_a from schule.cockpit_anfrage x where x.lernender_id = v_l and x.anfrage_id = p_daten->>'anfrage_id';
  if v_a.anfrage_id is not null then
    if v_a.daten_md5 <> v_md5 then raise exception 'anfrage_id schon für eine andere Anfrage verwendet' using errcode = 'P0001'; end if;
    return v_a.antwort || jsonb_build_object('geaendert', false, 'wiederholt', true);
  end if;
"""
ANFRAGE_ENDE = """
  insert into schule.cockpit_anfrage (lernender_id, anfrage_id, aktion, daten_md5, antwort) values (v_l, p_daten->>'anfrage_id', %(aktion)s, v_md5, v_ant);
  return v_ant;
end """
API_DECL = "\ndeclare v_l bigint := case when coalesce(p_daten->>'lernender_id', '') ~ '^[0-9]{1,18}$' then (p_daten->>'lernender_id')::bigint end;\n  v_a schule.cockpit_anfrage; v_md5 text; v_ant jsonb;"
PRUEF_ETAPPE = """
  if coalesce(p_daten->>'einheit_id', '') !~ '^[0-9]{1,18}$' then raise exception 'einheit_id: Zahl' using errcode = 'P0001'; end if;"""


def api(name, aktion, mitte, kommentar, args):
    body = (API_DECL + API_KOPF.split('\n', 2)[2].replace('begin', 'begin', 1)).rstrip('\n') + '\n'
    body = API_DECL + "\nbegin" + API_KOPF[API_KOPF.index('\nbegin') + 6:]
    return (f'api.{name}(text, jsonb)', f"create or replace function api.{name}(p_schluessel text, p_daten jsonb default null)\n returns jsonb language plpgsql security definer set search_path to ''\n",
            body + mitte + ANFRAGE % {'aktion': sq(aktion)} + f"  v_ant := {args};\n" + ANFRAGE_ENDE % {'aktion': sq(aktion)}, kommentar)


API_BLESEN = ('api.schule_cockpit_besprechung_lesen(text, jsonb)',
              "create or replace function api.schule_cockpit_besprechung_lesen(p_schluessel text, p_daten jsonb default null)\n returns jsonb language plpgsql security definer set search_path to ''\n",
              API_KOPF + """  if p_daten ? 'besprechung_id' and coalesce(p_daten->>'besprechung_id', '') !~ '^[0-9]{1,18}$' then raise exception 'besprechung_id: Zahl' using errcode = 'P0001'; end if;
  return schule.cockpit_besprechung_lesen(v_l, (p_daten->>'besprechung_id')::bigint);
end """, 'COCKPIT-S2: Besprechung lesen – offene (ohne besprechung_id) oder frühere; nur Eltern/Lehrer')
API_ETAPPE = api('schule_cockpit_besprechung_etappe', 'etappe', PRUEF_ETAPPE + """
  if p_daten ? 'entfernen' and jsonb_typeof(p_daten->'entfernen') <> 'boolean' then raise exception 'entfernen: true oder false' using errcode = 'P0001'; end if;""",
                 'COCKPIT-S2: Etappe in die offene Besprechung aufnehmen (legt sie an) oder entfernen; anfrage_id; nur Eltern/Lehrer',
                 "schule.cockpit_besprechung_etappe_setzen(v_l, (p_daten->>'einheit_id')::bigint, p_daten->>'lernziel', coalesce((p_daten->>'entfernen')::boolean, false), schule.ww_von(p_schluessel))")
API_BESPROCHEN = api('schule_cockpit_besprochen', 'besprochen', PRUEF_ETAPPE + """
  if coalesce(p_daten->>'besprechung_id', '') !~ '^[0-9]{1,18}$' then raise exception 'besprechung_id: Zahl' using errcode = 'P0001'; end if;
  if p_daten ? 'zurueck' and jsonb_typeof(p_daten->'zurueck') <> 'boolean' then raise exception 'zurueck: true oder false' using errcode = 'P0001'; end if;""",
                     'COCKPIT-S2: Etappe „Besprochen“ vermerken bzw. zurücknehmen; anfrage_id; nur Eltern/Lehrer',
                     "schule.cockpit_besprochen_setzen(v_l, (p_daten->>'besprechung_id')::bigint, (p_daten->>'einheit_id')::bigint, p_daten->>'lernziel', "
                     "coalesce((p_daten->>'zurueck')::boolean, false), schule.ww_von(p_schluessel))")

NEU_FUNKTIONEN = [
    NP_AUFGABE, VORHER, SEITHER, NACHPRUEFUNG, STAND, NP_KARTEN, NEUE_AUFGABE, FEHLER_AUFGABEN,
    ('schule.cockpit_besprechung_ablegen(bigint)', "create or replace function schule.cockpit_besprechung_ablegen(p_b bigint)\n returns boolean language sql set search_path to ''\n",
     ABLEGEN_BODY, 'COCKPIT-S2: Besprechung ablegen, wenn alle ihre Etappen besprochen sind'),
    ('schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)',
     "create or replace function schule.cockpit_besprechung_etappe_setzen(p_l bigint, p_e bigint, p_lz text, p_entfernen boolean, p_von text)\n returns jsonb language plpgsql set search_path to ''\n",
     ETAPPE_BODY, 'COCKPIT-S2: Etappe in die offene Besprechung aufnehmen bzw. entfernen'),
    ('schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)',
     "create or replace function schule.cockpit_besprochen_setzen(p_l bigint, p_b bigint, p_e bigint, p_lz text, p_zurueck boolean, p_von text)\n returns jsonb language plpgsql set search_path to ''\n",
     BESPROCHEN_BODY, 'COCKPIT-S2: „Besprochen“ vermerken / zurücknehmen (nur letzte Besprechung, nur ohne Antwort seither)'),
    ('schule.cockpit_besprechung_lesen(bigint, bigint)',
     "create or replace function schule.cockpit_besprechung_lesen(p_l bigint, p_b bigint)\n returns jsonb language plpgsql stable set search_path to ''\n",
     BLESEN_BODY, 'COCKPIT-S2: Besprechung lesen (Fehler-Aufgaben ohne Antwort des Kindes, Neue Aufgabe, Nachprüfung) – nur lesen'),
    API_BLESEN, API_ETAPPE, API_BESPROCHEN]


# ---------- geänderte Funktionen ----------
def lesen_neu():
    b = LESEN_ALT
    b = rep(b, "  with b as (select * from schule.cockpit_bearbeitungen(p_l, v_von)),\n",
            "  with b as (select * from schule.cockpit_bearbeitungen(p_l, v_von)),\n"
            "  -- COCKPIT-S2: letzter „Besprochen“-Vermerk je Etappe (mit Nachprüfung) und Etappen der offenen Besprechung; Fehler bis „Besprochen“ sind erledigt\n"
            "  bs as (select * from schule.cockpit_besprochen_stand(p_l)),\n"
            "  ib as (select x.besprechung_id, x.einheit_id, x.lernziel from schule.cockpit_besprechung_etappe x join schule.cockpit_besprechung y on y.id = x.besprechung_id\n"
            "          where y.lernender_id = p_l and y.abgelegt_am is null and x.entfernt_am is null and x.besprochen_am is null),\n"
            "  -- nach bestandener Nachprüfung gilt für spätere Fehler (nach der entscheidenden Antwort) wieder die normale Eingangsregel\n"
            "  be as (select b.* from b left join bs on bs.einheit_id = b.einheit_id and bs.lernziel = b.lernziel\n"
            "          where bs.besprochen_am is null or b.am > case when bs.np->>'status' = 'bestanden' then (bs.np->>'entschieden_am')::timestamptz else bs.besprochen_am end),\n")
    b = rep(b, "  ep as (select b.einheit_id, b.lernziel lz from b union select bo.einheit_id, bo.lernziel from bo),",
            "  ep as (select b.einheit_id, b.lernziel lz from be b union select bo.einheit_id, bo.lernziel from bo\n"
            "         union select bs.einheit_id, bs.lernziel from bs where bs.np->>'status' <> 'bestanden' union select ib.einheit_id, ib.lernziel from ib),")
    b = rep(b, "from b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz", "from be b where b.einheit_id = ep.einheit_id and b.lernziel = ep.lz", 6)
    b = rep(b, "                (select jsonb_build_object('id', bo.id, 'am', bo.am, 'von', bo.von) from bo where bo.einheit_id = ep.einheit_id and bo.lernziel = ep.lz) beob\n",
            "                (select jsonb_build_object('id', bo.id, 'am', bo.am, 'von', bo.von) from bo where bo.einheit_id = ep.einheit_id and bo.lernziel = ep.lz) beob,\n"
            "                (select to_jsonb(bs) from bs where bs.einheit_id = ep.einheit_id and bs.lernziel = ep.lz) bsp,\n"
            "                (select ib.besprechung_id from ib where ib.einheit_id = ep.einheit_id and ib.lernziel = ep.lz) ib_id\n")
    b = rep(b, """  ec as (select eb.*,
                case when eb.beob is not null then case when eb.neu_nach_beob then 'oben' else 'unten' end""",
            """  -- COCKPIT-S2: Besprochen (neuer als ein Beobachten-Vermerk) geht vor, solange die Nachprüfung nicht bestanden ist: nicht bestanden (2 von 3 falsch)
  -- -> wieder da (oben); laufend -> unten mit Nachprüfung, auch bei einem einzelnen neuen Fehler; bestanden -> normale Eingangsregel für spätere Fehler,
  -- ohne solche nicht mehr gezeigt (Verlauf bleibt gespeichert). Etappe in der offenen Besprechung: Zustand in_besprechung.
  ed as (select eb.*, eb.bsp is not null and (eb.beob is null or (eb.beob->>'am')::timestamptz < (eb.bsp->>'besprochen_am')::timestamptz)
                      and eb.bsp->'np'->>'status' <> 'bestanden' mit_bsp
           from eb),
  ec0 as (select eb.*,
                case when eb.mit_bsp then case when eb.bsp->'np'->>'status' = 'nicht_bestanden' then 'oben' else 'unten' end
                     when eb.beob is not null then case when eb.neu_nach_beob then 'oben' else 'unten' end""")
    b = rep(b, """                     when eb.falsch > 0 or eb.selbst > 0 then 'unten' end bereich,
                case when eb.beob is not null and not eb.neu_nach_beob then 'beobachtet'""",
            """                     when eb.falsch > 0 or eb.selbst > 0 then 'unten' end bereich,
                case when eb.mit_bsp then case when eb.bsp->'np'->>'status' = 'nicht_bestanden' then 'wieder_da'
                                               when (eb.bsp->'np'->>'ueberfaellig')::boolean then 'nachpruefung_ueberfaellig'
                                               when (eb.bsp->'np'->>'gezaehlt')::int > 0 then 'nachpruefung' else 'besprochen' end
                     when eb.beob is not null and not eb.neu_nach_beob then 'beobachtet'""")
    b = rep(b, """                     when eb.selbst > 0 then 'nur_selbst_berichtigt' end zustand
           from eb),""",
            """                     when eb.selbst > 0 then 'nur_selbst_berichtigt' end zustand
           from ed eb),
  ec as (select ec0.*, case when ec0.ib_id is not null then coalesce(ec0.bereich, 'unten') else ec0.bereich end bereich2,
                case when ec0.ib_id is not null then 'in_besprechung' else ec0.zustand end zustand2 from ec0),""")
    b = rep(b, """                  'bereich', ec.bereich, 'zustand', ec.zustand, 'gruende', to_jsonb(ec.gruende),""",
            """                  'bereich', ec.bereich2, 'zustand', ec.zustand2, 'gruende', to_jsonb(ec.gruende),
                  'besprechung', case when ec.ib_id is not null then jsonb_build_object('id', ec.ib_id, 'zustand_vorher', ec.zustand) end,
                  'verlauf', case when ec.bsp is not null then jsonb_build_object('besprochen_anzahl', ec.bsp->'anzahl', 'besprochen_am', ec.bsp->'besprochen_am',
                                    'besprechung_id', ec.bsp->'besprechung_id', 'nachpruefung', ec.bsp->'np') end,""")
    b = rep(b, "                                 'falsch', (select count(*) from b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.falsch and b.stufe = s),\n"
               "                                 'bearbeitet', (select count(*) from b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.stufe = s))) from generate_series(1, 3) s),",
            "                                 'falsch', (select count(*) from be b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.falsch and b.stufe = s),\n"
            "                                 'bearbeitet', (select count(*) from be b where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and b.stufe = s))) from generate_series(1, 3) s),")
    b = rep(b, "                               from b join schule.aufgabe a on a.id = b.aufgabe_id", "                               from be b join schule.aufgabe a on a.id = b.aufgabe_id")
    b = rep(b, "  ej as (select ec.einheit_id, ec.lz, ec.bereich, ec.gewicht, ec.falsch,", "  ej as (select ec.einheit_id, ec.lz, ec.bereich2 bereich, ec.gewicht, ec.falsch,")
    b = rep(b, "           from ec where ec.bereich is not null),", "           from ec where ec.bereich2 is not null),")
    b = rep(b, "  select jsonb_build_object('ok', true, 'stand', 1, 'lernender_id', p_l,",
            "  select jsonb_build_object('ok', true, 'stand', 2, 'lernender_id', p_l,\n"
            "    'besprechung', jsonb_build_object('offen', (select jsonb_build_object('id', y.id, 'angelegt_am', y.angelegt_am,\n"
            "                       'etappen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = y.id and x.entfernt_am is null),\n"
            "                       'besprochen', (select count(*) from schule.cockpit_besprechung_etappe x where x.besprechung_id = y.id and x.entfernt_am is null and x.besprochen_am is not null))\n"
            "                     from schule.cockpit_besprechung y where y.lernender_id = p_l and y.abgelegt_am is null),\n"
            "                   'fruehere', (select count(*) from schule.cockpit_besprechung y where y.lernender_id = p_l and y.abgelegt_am is not null)),")
    return b


def mk_neu():
    b = MK_ALT
    b = rep(b, "declare v_lz text; v_ids bigint[] := '{}'; v_neu jsonb; v_x jsonb; v_etappen text[] := '{}'; v_test boolean; v_takt jsonb;",
            "declare v_lz text; v_ids bigint[] := '{}'; v_neu jsonb; v_x jsonb; v_etappen text[] := '{}'; v_test boolean; v_takt jsonb;\n"
            "  v_np jsonb := '[]'::jsonb; v_np_et text[] := '{}'; v_mid bigint;   -- COCKPIT-S2: Nachprüfungskarten (nur wenn es besprochene Etappen gibt)")
    b = rep(b, """      insert into schule.misch_ausgabe(lernender_id, aufgabe_id, einheit_id, lernziel) values (p_lernender, (v_x->>'id')::bigint, p_einheit, v_lz)
      on conflict (lernender_id, aufgabe_id) where eingeloest_am is null
      do update set ausgegeben_am = now(), verfallen_am = null, einheit_id = excluded.einheit_id, lernziel = excluded.lernziel;""",
            """      insert into schule.misch_ausgabe(lernender_id, aufgabe_id, einheit_id, lernziel) values (p_lernender, (v_x->>'id')::bigint, p_einheit, v_lz)
      on conflict (lernender_id, aufgabe_id) where eingeloest_am is null
      do update set ausgegeben_am = now(), verfallen_am = null, einheit_id = excluded.einheit_id, lernziel = excluded.lernziel
      returning id into v_mid;
      -- COCKPIT-S2 (Gegenprüfung 1372): ausgegebene Nachprüfungskarte ins Log – Grundlage für Kennzeichnung und Tagesbudget je Kind und Etappe
      if (v_x->>'nachpruefung')::boolean is true then
        insert into schule.cockpit_np_ausgabe (lernender_id, einheit_id, lernziel, aufgabe_id, misch_ausgabe_id, tag)
        values (p_lernender, (v_x->>'einheit_id')::bigint, (select a.variante_gruppe from schule.aufgabe a where a.id = (v_x->>'id')::bigint), (v_x->>'id')::bigint,
                v_mid, schule.heute_tag(p_lernender));
      end if;""")
    b = rep(b, "    v_neu := schule.mischkarten_waehlen(p_lernender, p_einheit, 50);",
            "    -- COCKPIT-S2: Nachprüfungskarten mit Vorrang vor allen übrigen Mischkarten; ohne besprochene Etappe bleibt alles wie bisher\n"
            "    if exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = p_lernender and x.besprochen_am is not null and x.entfernt_am is null) then\n"
            "      -- Gegenprüfung 1374: Budget prüfen und Log schreiben nur mit der Reservierungs-Sperre je Kind; läuft gleichzeitig ein anderer Abruf desselben\n"
            "      -- Kindes, gibt dieser Abruf keine Nachprüfungskarte aus (kein Warten, keine neue Sperrfolge)\n"
            "      if pg_try_advisory_xact_lock(hashtext('schule.cockpit_np_ausgabe'), p_lernender::int) then\n"
            "        v_np := schule.cockpit_np_karten(p_lernender, p_einheit);\n"
            "      end if;\n"
            "    end if;\n"
            "    v_neu := v_np || schule.mischkarten_waehlen(p_lernender, p_einheit, 50);")
    b = rep(b, "  v_takt := schule.misch_takt(p_lernender);",
            "  v_takt := schule.misch_takt(p_lernender);\n"
            "  if exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = p_lernender and x.besprochen_am is not null and x.entfernt_am is null) then\n"
            "    v_np_et := array(select s.einheit_id || '/' || s.lernziel from schule.cockpit_besprochen_stand(p_lernender) s where s.np->>'status' = 'offen');\n"
            "  end if;")
    b = rep(b, "  return (select coalesce(jsonb_agg(z.j || jsonb_build_object('rang', z.pos, 'faellig', z.vorrang = 0, 'misch_jede', v_takt->'jede', 'misch_ab', v_takt->'ab',\n"
               "                                                              'stau', v_takt->'stau') order by z.pos), '[]'::jsonb) from (",
            "  return (select coalesce(jsonb_agg(z.j || jsonb_build_object('rang', z.pos, 'faellig', z.f_ja, 'misch_jede', v_takt->'jede', 'misch_ab', v_takt->'ab',\n"
            "                                                              'stau', v_takt->'stau')\n"
            "                                     || case when z.np then jsonb_build_object('nachpruefung', true) else '{}'::jsonb end order by z.pos), '[]'::jsonb) from (")
    b = rep(b, "           u.nr, case when f.ja then 0 else 1 end vorrang, -- WD-3",
            "           u.nr, case when np.ja then -1 when f.ja then 0 else 1 end vorrang, f.ja f_ja, np.ja np, -- WD-3; COCKPIT-S2: Nachprüfung vor fällig")
    b = rep(b, "      cross join lateral (select k.lernender_id is not null and coalesce(schule.karte_faellig(k), false) ja) f) y) z);",
            "      cross join lateral (select k.lernender_id is not null and coalesce(schule.karte_faellig(k), false) ja) f\n"
            "      -- Gegenprüfung 1372: Nachprüfung NUR für die tatsächlich als Nachprüfungskarte ausgegebene Aufgabe (Log, diese Ausgabe) einer noch offenen Nachprüfung\n"
            "      cross join lateral (select (a.einheit_id || '/' || a.variante_gruppe) = any(v_np_et)\n"
            "                                 and exists (select 1 from schule.cockpit_np_ausgabe n join schule.misch_ausgabe m on m.id = n.misch_ausgabe_id\n"
            "                                              where n.lernender_id = p_lernender and n.aufgabe_id = a.id and m.eingeloest_am is null and m.verfallen_am is null\n"
            "                                                and n.am >= m.ausgegeben_am) ja) np) y) z);")
    return b


GEAENDERT = {LESEN_F: (LESEN_KOPF, LESEN_ALT, lesen_neu(), 'COCKPIT-S2: Cockpit „Was wackelt“ eines Kindes mit Besprechung, Nachprüfung, wieder da – nur lesen'),
             MK: (W.KOEPFE[MK], MK_ALT, mk_neu(), None)}
LESEN_KOMMENTAR_ALT = S1.LESEN[3]

# Gegenprüfung 1372 (Laufzeit): mit JIT brauchten Cockpit und Mischkarten im Nachbau 12–32 s (jede Abfrage kompiliert), ohne JIT Millisekunden.
# Die Einstiegsfunktionen schalten JIT für ihre Dauer ab (set jit to 'off' gilt auch für alle darin gerufenen Funktionen); prosrc bleibt davon unberührt.
OHNE_JIT = ['schule.cockpit_nachpruefung(bigint, bigint, text, timestamp with time zone, smallint, bigint[])', 'schule.cockpit_besprochen_stand(bigint)',
            'schule.cockpit_np_karten(bigint, bigint)', 'schule.cockpit_neue_aufgabe(bigint, bigint, text, smallint, bigint[])',
            'schule.cockpit_fehler_aufgaben(bigint, bigint, text, timestamp with time zone, timestamp with time zone)',
            'schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)', 'schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)',
            'schule.cockpit_besprechung_lesen(bigint, bigint)', 'api.schule_cockpit_besprechung_lesen(text, jsonb)', 'api.schule_cockpit_besprechung_etappe(text, jsonb)',
            'api.schule_cockpit_besprochen(text, jsonb)', LESEN_F, MK]


def ohne_jit(kopf):
    assert kopf.count(" set search_path to ''\n") == 1, kopf
    return kopf.replace(" set search_path to ''\n", " set search_path to '' set jit to 'off'\n")


NEU_FUNKTIONEN = [(f, ohne_jit(k) if f in OHNE_JIT else k, t, c) for f, k, t, c in NEU_FUNKTIONEN]
GEAENDERT = {f: (ohne_jit(k), alt, neu, c) for f, (k, alt, neu, c) in GEAENDERT.items()}
assert all(f in [x[0] for x in NEU_FUNKTIONEN] or f in GEAENDERT for f in OHNE_JIT)

TABELLEN = [
    ('schule.cockpit_besprechung', """create table schule.cockpit_besprechung (
  id bigint generated always as identity primary key,
  lernender_id bigint not null,   -- ohne Fremdschlüssel (wie S1): keine internen Trigger an bestehenden Tabellen
  angelegt_am timestamptz not null default now(),
  von text not null,
  abgelegt_am timestamptz)""",
     ["create unique index cockpit_besprechung_offen on schule.cockpit_besprechung (lernender_id) where abgelegt_am is null"],
     'COCKPIT-S2: Besprechung im Lehrer-Cockpit (höchstens eine offene je Kind; abgelegt, wenn alle Etappen besprochen sind); nichts wird gelöscht',
     'id:bigint:NO,lernender_id:bigint:NO,angelegt_am:timestamp with time zone:NO,von:text:NO,abgelegt_am:timestamp with time zone:YES'),
    ('schule.cockpit_besprechung_etappe', """create table schule.cockpit_besprechung_etappe (
  id bigint generated always as identity primary key,
  besprechung_id bigint not null references schule.cockpit_besprechung(id),
  lernender_id bigint not null,
  einheit_id bigint not null,
  lernziel text not null,
  hinzugefuegt_am timestamptz not null default now(),
  hinzugefuegt_von text not null,
  entfernt_am timestamptz,
  stufe smallint not null,          -- Fehlerstufe (höchste Stufe der Fehler); Nachprüfung auf dieser Stufe oder höher
  neue_aufgabe_id bigint,           -- „Neue Aufgabe“ (nur gezeigt; gespeichert wird welche); von der Nachprüfung ausgeschlossen
  neue_gesehen_am timestamptz,      -- nur, wenn es keine ungesehene gab: wann das Kind sie zuletzt sah
  fehler_aufgaben bigint[] not null default '{}',   -- beim „Besprochen“ festgehalten: zählen nicht als Nachprüfung, keine Nachprüfungskarte
  besprochen_am timestamptz,
  besprochen_von text,
  zurueck_am timestamptz)""",
     ["create unique index cockpit_besprechung_etappe_einmal on schule.cockpit_besprechung_etappe (besprechung_id, einheit_id, lernziel) where entfernt_am is null",
      "create index cockpit_besprechung_etappe_kind on schule.cockpit_besprechung_etappe (lernender_id, einheit_id, lernziel)"],
     'COCKPIT-S2: Etappen einer Besprechung; besprochen_am = alle Fehler bis hierher erledigt, Nachprüfung läuft; entfernt/zurück setzen nur Zeitpunkte',
     'id:bigint:NO,besprechung_id:bigint:NO,lernender_id:bigint:NO,einheit_id:bigint:NO,lernziel:text:NO,hinzugefuegt_am:timestamp with time zone:NO,'
     'hinzugefuegt_von:text:NO,entfernt_am:timestamp with time zone:YES,stufe:smallint:NO,neue_aufgabe_id:bigint:YES,neue_gesehen_am:timestamp with time zone:YES,fehler_aufgaben:ARRAY:NO,'
     'besprochen_am:timestamp with time zone:YES,besprochen_von:text:YES,zurueck_am:timestamp with time zone:YES'),
    ('schule.cockpit_np_ausgabe', """create table schule.cockpit_np_ausgabe (
  id bigint generated always as identity primary key,
  lernender_id bigint not null,
  einheit_id bigint not null,
  lernziel text not null,
  aufgabe_id bigint not null,
  misch_ausgabe_id bigint,
  tag date not null,                -- Lerntag des Kindes bei der Ausgabe (Tagesbudget)
  am timestamptz not null default now())""",
     ["create index cockpit_np_ausgabe_tag on schule.cockpit_np_ausgabe (lernender_id, tag)",
      "create index cockpit_np_ausgabe_aufgabe on schule.cockpit_np_ausgabe (lernender_id, aufgabe_id)"],
     'COCKPIT-S2: ausgegebene Nachprüfungskarten (Kennzeichnung der Karte, Tagesbudget je Kind und Etappe über Flugwechsel und Abschluss hinweg); nichts wird gelöscht',
     'id:bigint:NO,lernender_id:bigint:NO,einheit_id:bigint:NO,lernziel:text:NO,aufgabe_id:bigint:NO,misch_ausgabe_id:bigint:YES,tag:date:NO,am:timestamp with time zone:NO'),
    ('schule.cockpit_np_erstwert', """create table schule.cockpit_np_erstwert (
  versuch_id bigint primary key,
  lernender_id bigint not null,
  aufgabe_id bigint not null,
  richtig boolean not null,
  hilfe smallint,
  anlauf smallint,
  am timestamptz not null,          -- Ereigniszeit (clock_timestamp beim Eintragen), nicht versuch.am
  zeile_am timestamptz,             -- versuch.am beim Eintragen (nur zur Kontrolle)
  testsitzung_id bigint,
  leer boolean not null default false)""",
     ["create index cockpit_np_erstwert_kind on schule.cockpit_np_erstwert (lernender_id, am)"],
     'COCKPIT-S2: Erstwert jeder Antwort beim Eintragen (ab dem Einspielen) – Wertung der Nachprüfung ändert sich nachträglich nicht',
     'versuch_id:bigint:NO,lernender_id:bigint:NO,aufgabe_id:bigint:NO,richtig:boolean:NO,hilfe:smallint:YES,anlauf:smallint:YES,am:timestamp with time zone:NO,'
     'zeile_am:timestamp with time zone:YES,testsitzung_id:bigint:YES,leer:boolean:NO'),
    ('schule.cockpit_anfrage', """create table schule.cockpit_anfrage (
  lernender_id bigint not null,
  anfrage_id text not null,
  aktion text not null,
  daten_md5 text not null,
  antwort jsonb not null,
  am timestamptz not null default now(),
  primary key (lernender_id, anfrage_id))""",
     [], 'COCKPIT-S2: beantwortete Anfragen (anfrage_id) der Besprechungs-Aktionen – Wiederholung liefert dieselbe Antwort, ändert nichts',
     'lernender_id:bigint:NO,anfrage_id:text:NO,aktion:text:NO,daten_md5:text:NO,antwort:jsonb:NO,am:timestamp with time zone:NO'),
]


def stand():
    for f, kopf, t, k in NEU_FUNKTIONEN:
        assert '$ckx$' not in t and '$function$' not in t and '$ck2$' not in t, f
    for f, (kopf, alt, neu, k) in GEAENDERT.items():
        assert '$ckx$' not in neu and '$function$' not in neu
    return {'neu': {f: md5(t) for f, _, t, _ in NEU_FUNKTIONEN}, 'geaendert': {f: (md5(alt), md5(neu)) for f, (_, alt, neu, _) in GEAENDERT.items()},
            'mw': md5(MW_LIVE)}


VORAUS_F = ['schule.cockpit_bearbeitungen(bigint, date)', 'schule.cockpit_fenster(bigint)', 'schule.wd_regel(text, integer)', 'schule.lern_datum(bigint, timestamp with time zone)',
            'schule.heute_tag(bigint)', 'schule.loesung_sicht(schule.aufgabe)', 'schule.aufgabe_zaehlt(schule.aufgabe)', 'schule.aufgabe_anzeige(schule.aufgabe, boolean)',
            'schule.karte_faellig(schule.karte_stand)', 'schule.etappe_heute_beantwortet(bigint, bigint, text)', 'schule.misch_takt(bigint)',
            'schule.wer_tn(text)', 'schule.ist_leiter(text)', 'schule.zugriff(text, bigint)', 'schule.ww_von(text)']

FINGER = S1.FINGER.replace("and c.relname <> 'cockpit_beobachten'", "and c.relname not in ('cockpit_beobachten', 'cockpit_besprechung', 'cockpit_besprechung_etappe', 'cockpit_anfrage', 'misch_ausgabe', "
                           "'cockpit_np_ausgabe', 'cockpit_np_erstwert')")

# Selbstprüfung „mischkarten unverändert ohne Besprechung“: je aktivem Kind (aktueller Flug = Flug der letzten Übungsantwort) die Ausgabe von
# schule.mischkarten bei gleichem Zufallsstart, jede in einer eigenen Untertransaktion (die Ausgabe schreibt misch_ausgabe – wird zurückgerollt).


def mk_lauf(phase):
    return f"""
  for r in select l.id, (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.lernender_id = l.id and v.testsitzung_id is null
                          order by v.am desc, v.id desc limit 1) e
             from schule.lernender l where l.aktiv order by l.id loop
    continue when r.e is null;
    begin
      perform setseed(0.4242);
      v_x := schule.mischkarten(r.id, r.e, 8);
      raise exception 'CK2_MK';
    exception when others then
      if sqlerrm <> 'CK2_MK' then v_x := to_jsonb('Fehler: ' || left(sqlerrm, 80)); end if;
    end;
    v_mk_{phase} := v_mk_{phase} || jsonb_build_object(r.id::text, v_x);
  end loop;"""


def paket(probe):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    neu_l = list(NEU_FUNKTIONEN)
    dekl = '\n'.join([f"  n_{i} constant text := '{st['neu'][f]}';" for i, (f, _, _, _) in enumerate(neu_l)]
                     + [f"  g_alt_{i} constant text := '{st['geaendert'][f][0]}'; g_neu_{i} constant text := '{st['geaendert'][f][1]}';" for i, f in enumerate(GEAENDERT)])
    zust = '\n'.join([f"""  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(f)});
  z := z || case when d is null then 'alt' when d = n_{i} then 'neu' else 'sonst' end;
  if d is not null and d <> n_{i} then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', {sq(f)}, d); end if;"""
                      for i, (f, _, _, _) in enumerate(neu_l)]
                     + [f"""  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(f)});
  z := z || case when d = g_alt_{i} then 'alt' when d = g_neu_{i} then 'neu' else 'sonst' end;
  if d is null or (d <> g_alt_{i} and d <> g_neu_{i}) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', {sq(f)}, d, g_alt_{i}, g_neu_{i}); end if;"""
                        for i, f in enumerate(GEAENDERT)])
    tab = '\n'.join(f"""  z := z || case when to_regclass({sq(t)}) is null then 'alt'
                 when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                        where c.table_schema = 'schule' and c.table_name = {sq(t.split('.')[1])}) = {sq(spalten)} then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text {sq(t + ' vorhanden, aber anders gebaut')}; end if;""" for t, _, _, _, spalten in TABELLEN)
    tab_anlegen = '\n'.join(f"""    execute $ckx${ddl}$ckx$;
""" + ''.join(f"    execute $ckx${ix}$ckx$;\n" for ix in idx) + f"""    execute 'alter table {t} enable row level security';
    execute 'revoke all on table {t} from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table {t} from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table {t} from authenticated'; end if;
    execute $ckx$comment on table {t} is {sq(k)}$ckx$;""" for t, ddl, idx, k, _ in TABELLEN)
    anlegen = '\n'.join(f"""    execute $ckx${kopf}as $function${t}$function$
$ckx$;
    execute $ckx$revoke all on function {f} from public$ckx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ckx$revoke all on function {f} from anon$ckx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ckx$revoke all on function {f} from authenticated$ckx$; end if;
    execute $ckx$comment on function {f} is {sq(k)}$ckx$;""" + (f"""
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then execute $ckx$grant execute on function {f} to council_mcp$ckx$; end if;""" if f.startswith('api.') else '')
                        for f, kopf, t, k in neu_l)
    ersetzen = '\n'.join(f"""    execute $ckx${kopf.replace('create function', 'create or replace function', 1)}as $function${neu}$function$
$ckx$;""" + (f"""
    execute $ckx$comment on function {f} is {sq(k)}$ckx$;""" if k else '') for f, (kopf, alt, neu, k) in GEAENDERT.items())
    nachher = '\n     or '.join([f"(select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(f)})) is distinct from n_{i}" for i, (f, _, _, _) in enumerate(neu_l)]
                                + [f"(select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(f)})) is distinct from g_neu_{i}" for i, f in enumerate(GEAENDERT)])
    voraus = ', '.join(sq(x) for x in VORAUS_F)
    regeln = ',\n'.join(f"    ({sq(k)}, {sq(str(w))}::jsonb, {lo}, {hi}, {sq(h)})" for k, w, lo, hi, h in REGELN)
    s = f"""-- COCKPIT-S2 – Lehrer-Cockpit „Was wackelt“, Schritt 2: Besprechung, Besprochen, Nachprüfung ({titel}).
-- Erzeugt von tools/tests/cockpit_s2_einspielen.py – nicht von Hand ändern. Test: tools/tests/cockpit_s2_test.py. Schnittstelle: inhalte/plan/cockpit-schnittstelle.md.
-- Voraussetzung: COCKPIT-S1 (live), WD-6 (live; schule.mischkarten_waehlen md5 {st['mw']} bleibt UNVERÄNDERT).
-- Neu: Tabellen {', '.join(t for t, *_ in TABELLEN)}; Funktionen (md5 prosrc):
""" + '\n'.join(f"--   {f}  {st['neu'][f]}" for f, _, _, _ in neu_l) + """
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
""" + '\n'.join(f"--   {f}  {a} -> {n}" for f, (a, n) in st['geaendert'].items()) + f"""
-- Regeln (schule.regel, nur angelegt, wenn sie fehlen): """ + ', '.join(f'{k} = {w}' for k, w, *_ in REGELN) + f"""
-- schule.mischkarten: Nachprüfungskarten werden nur dann vorangestellt (Vorrang vor fällig), wenn es besprochene Etappen gibt; sonst läuft jeder
-- Schritt wie bisher. Selbstprüfung: je aktivem Kind Ausgabe von mischkarten vorher = nachher (gleicher Zufallsstart, Untertransaktionen).
-- Kein DROP, kein DELETE. Genau ein neuer Trigger: cockpit_versuch_erstwert (AFTER INSERT auf schule.versuch, nimmt keine Sperre).
-- Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s.
do $ck2$
declare
{dekl}
  m_mw constant text := '{st['mw']}';
  fehler text[] := '{{}}'; z text[] := '{{}}'; d text; r record; n_alt int; n_neu int; v_kurz text := ''; v_c jsonb; n_k int := 0; v_zahlen text := '';
  v_fp text; v_ma text; n_ma int := 0; v_t0 timestamptz; v_ms text := ''; v_x jsonb; v_l bigint; v_e bigint; v_lz text; v_b bigint; v_ok int := 0; v_nicht text[] := '{{}}'; n_regel int := 0; n_mk int := 0; n_mk_gleich int := 0;
  v_mk_vorher jsonb := '{{}}'::jsonb; v_mk_nachher jsonb := '{{}}'::jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array[{voraus}] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if to_regclass('schule.cockpit_beobachten') is null then fehler := fehler || text 'COCKPIT-S1 fehlt'; end if;
  if to_regclass('schule.aufgabe_regel') is null or to_regclass('schule.etappe_text') is null then fehler := fehler || text 'Voraussetzung fehlt: schule.aufgabe_regel (RB-S) / schule.etappe_text'; end if;
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.mischkarten_waehlen(bigint, bigint, integer)')) is distinct from m_mw then
    fehler := fehler || text 'schule.mischkarten_waehlen hat nicht den geprüften Stand (WD-6)'; end if;
{zust}
{tab}
  -- Trigger nach dem Eintragen einer Antwort (Gegenprüfung 1374): fehlt -> alt; vorhanden mit genau dieser Funktion (AFTER INSERT, je Zeile) -> neu;
  -- sonst Abbruch. Der Vorgänger aus 1372 (cockpit_versuch_vorher) darf nicht vorhanden sein.
  z := z || case when not exists (select 1 from pg_trigger g where g.tgname = 'cockpit_versuch_erstwert' and g.tgrelid = 'schule.versuch'::regclass) then 'alt'
                 when exists (select 1 from pg_trigger g where g.tgname = 'cockpit_versuch_erstwert' and g.tgrelid = 'schule.versuch'::regclass and not g.tgisinternal
                                and g.tgfoid = to_regprocedure('schule.cockpit_versuch_erstwert()') and g.tgenabled = 'O' and g.tgtype = 5) then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text 'Trigger cockpit_versuch_erstwert vorhanden, aber anders gebaut'; end if;
  if exists (select 1 from pg_trigger g where g.tgname = 'cockpit_versuch_vorher' and g.tgrelid = 'schule.versuch'::regclass) then
    fehler := fehler || text 'Trigger cockpit_versuch_vorher (Stand vor Gegenprüfung 1374) ist vorhanden'; end if;
  for r in select g.k, g.lo, g.hi, x.wert from (values
{regeln}) g(k, w, lo, hi, h) join schule.regel x on x.schluessel = g.k loop
    if jsonb_typeof(r.wert) is distinct from 'number' or (r.wert #>> '{{}}')::numeric not between r.lo and r.hi or (r.wert #>> '{{}}')::numeric <> trunc((r.wert #>> '{{}}')::numeric) then
      fehler := fehler || format('Regel %s hat einen ungültigen Wert %s (erlaubt ganze Zahl %s–%s)', r.k, r.wert, r.lo, r.hi); end if;
  end loop;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(z) x where x = 'neu'); n_alt := (select count(*) from unnest(z) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  end if;
  if cardinality(fehler) > 0 then raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  insert into schule.regel (schluessel, wert, hinweis) select g.k, g.w, g.h from (values
{regeln}) g(k, w, lo, hi, h) order by g.k on conflict (schluessel) do nothing;
  get diagnostics n_regel = row_count;
{mk_lauf('vorher')}
  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
{tab_anlegen}
{anlegen}
{ersetzen}
    execute 'create trigger cockpit_versuch_erstwert after insert on schule.versuch for each row execute function schule.cockpit_versuch_erstwert()';
    v_kurz := 'eingespielt';
  end if;
  if {nachher}
     or not exists (select 1 from pg_trigger g where g.tgname = 'cockpit_versuch_erstwert' and g.tgrelid = 'schule.versuch'::regclass
                      and g.tgfoid = to_regprocedure('schule.cockpit_versuch_erstwert()') and g.tgenabled = 'O' and g.tgtype = 5)
     or exists (select 1 from unnest(array[{', '.join(sq(f) for f in OHNE_JIT)}]) q(f)
                 where not coalesce((select 'jit=off' = any(p.proconfig) from pg_proc p where p.oid = to_regprocedure(q.f)), false)) then
    raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
{mk_lauf('nachher')}
  -- ohne besprochene Etappe: mischkarten liefert vorher und nachher dasselbe (Kinder mit Besprechung zählen nicht – beim Ersteinspielen gibt es keine)
  select count(*), count(*) filter (where v.value = v_mk_nachher->v.key) into n_mk, n_mk_gleich
    from jsonb_each(v_mk_vorher) v
   where not exists (select 1 from schule.cockpit_besprechung_etappe x where x.lernender_id = v.key::bigint and x.besprochen_am is not null and x.entfernt_am is null);
  if n_mk_gleich <> n_mk then raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: mischkarten liefert ohne Besprechung etwas anderes (%/% gleich)', n_mk_gleich, n_mk; end if;

  -- ---------- Selbstprüfung: Lesen je aktivem Kind läuft und ist stimmig, Lernlogik unberührt ----------
  v_fp := {FINGER};
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_c := schule.cockpit_lesen(r.id);
    if v_c is null or (v_c->>'stand')::int <> 2 or jsonb_typeof(v_c->'fluege') <> 'array' or v_c->'besprechung' is null
       or (v_c->'zahlen'->>'oben')::int <> (select count(*) from jsonb_array_elements(v_c->'fluege') f, jsonb_array_elements(coalesce(f->'etappen', '[]')) e where e->>'bereich' = 'oben')
       or (v_c->'zahlen'->>'unten')::int <> (select count(*) from jsonb_array_elements(v_c->'fluege') f, jsonb_array_elements(coalesce(f->'etappen', '[]')) e where e->>'bereich' = 'unten')
       or exists (select 1 from jsonb_array_elements(v_c->'fluege') f
                   where (f->>'falsch')::int <> (select sum((s.value->>'falsch')::int) from jsonb_each(f->'stufen') s)
                      or (f->>'falsch')::int < (select coalesce(sum((e->>'falsch')::int), 0) from jsonb_array_elements(f->'etappen') e)) then
      raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: Cockpit für Kind % unstimmig', r.id; end if;
    v_x := schule.cockpit_besprechung_lesen(r.id, null);
    if (v_x->>'ok')::boolean is not true then raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: Besprechung lesen für Kind %', r.id; end if;
    v_zahlen := v_zahlen || format(' %s:%s/%s', r.id, v_c->'zahlen'->>'oben', v_c->'zahlen'->>'unten');
    n_k := n_k + 1;
  end loop;
  if {FINGER} is distinct from v_fp then raise exception 'COCKPIT-S2 ABBRUCH – nichts geändert: Lesen hat Daten verändert'; end if;
"""
    if probe:
        s += r"""
  -- ---------- nur Probelauf: Besprechung am Testkind (eigene Untertransaktion): aufnehmen, Wiederholung, besprochen, Nachprüfungskarte vorn, zurücknehmen ----------
  select l.id into v_l from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1;
  -- Lage selbst suchen und herstellen (live nicht garantiert): gelandete Etappe des Testkinds, heute noch nicht dran, mit mindestens einer möglichen
  -- Nachprüfungskarte (Übung, freigegeben, zählend, Stufe 2/3, keine Fehler-Aufgabe, nicht die Neue Aufgabe) – dieselben Größen wie cockpit_np_karten.
  -- Offene Mischkarten des Testkinds in dieser Etappe schließt die Probe in ihrer Untertransaktion ab (verfallen); nur beim Testkind, alles zurückgerollt.
  select q.einheit_id, q.lernziel into v_e, v_lz
    from (select k.einheit_id, k.lernziel from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id
           where v_l is not null and k.lernender_id = v_l and k.sitzt and e.status in ('geprueft', 'freigegeben')
             and not schule.etappe_heute_beantwortet(v_l, k.einheit_id, k.lernziel)
             and exists (select 1 from schule.aufgabe a where a.einheit_id = k.einheit_id and a.variante_gruppe = k.lernziel and a.pool = 'uebung' and a.freigegeben
                           and schule.aufgabe_zaehlt(a) and a.stufe in (2, 3))
           order by k.einheit_id, k.lernziel offset 0) q
    cross join lateral (select coalesce(array_agg(f.aufgabe_id), '{}') fa, coalesce(max(f.stufe), 2)::smallint st
                          from schule.cockpit_fehler_aufgaben(v_l, q.einheit_id, q.lernziel, null, null) f) f
   where exists (select 1 from schule.aufgabe a where a.einheit_id = q.einheit_id and a.variante_gruppe = q.lernziel and a.pool = 'uebung' and a.freigegeben
                   and schule.aufgabe_zaehlt(a) and a.stufe in (2, 3) and not (a.id = any(f.fa))
                   and a.id is distinct from (select n.aufgabe_id from schule.cockpit_neue_aufgabe(v_l, q.einheit_id, q.lernziel, f.st, f.fa) n))
   limit 1;
  if v_l is null then v_nicht := v_nicht || 'Besprechung (kein aktives Testkind)'::text;
  elsif v_e is null then v_nicht := v_nicht || 'Besprechung (keine geeignete Etappe des Testkinds – Kartenprüfung übersprungen)'::text;
  else
    v_ma := (select md5(coalesce(string_agg(m::text, '|' order by m.id), '')) from schule.misch_ausgabe m where m.lernender_id = v_l);
    begin
      if not coalesce((select l.ist_test from schule.lernender l where l.id = v_l), false) then raise exception 'CK_FALSCH|kein Testkind'; end if;
      -- Lage herstellen: offene Mischkarten des Testkinds in der gewählten Etappe abschließen (nur in dieser Untertransaktion)
      update schule.misch_ausgabe m set verfallen_am = now()
       where m.lernender_id = v_l and m.eingeloest_am is null and m.verfallen_am is null
         and m.aufgabe_id in (select a.id from schule.aufgabe a where a.einheit_id = v_e and a.variante_gruppe = v_lz);
      get diagnostics n_ma = row_count;
      v_fp := """ + FINGER + r""";
      v_x := schule.cockpit_besprechung_etappe_setzen(v_l, v_e, v_lz, false, 'probe');
      v_b := (v_x->>'besprechung_id')::bigint;
      if not (v_x->>'geaendert')::boolean or ((schule.cockpit_besprechung_etappe_setzen(v_l, v_e, v_lz, false, 'probe'))->>'geaendert')::boolean then
        raise exception 'CK_FALSCH|Aufnehmen'; end if;
      v_c := schule.cockpit_lesen(v_l);
      if not exists (select 1 from jsonb_array_elements(v_c->'fluege') f, jsonb_array_elements(f->'etappen') e
                      where (f->>'einheit_id')::bigint = v_e and e->>'lernziel' = v_lz and e->>'zustand' = 'in_besprechung') then
        raise exception 'CK_FALSCH|in_besprechung: %', left(v_c::text, 200); end if;
      v_x := schule.cockpit_besprochen_setzen(v_l, v_b, v_e, v_lz, false, 'probe');
      if not (v_x->>'abgelegt')::boolean then raise exception 'CK_FALSCH|Ablegen'; end if;
      v_c := schule.cockpit_lesen(v_l);
      if not exists (select 1 from jsonb_array_elements(v_c->'fluege') f, jsonb_array_elements(f->'etappen') e
                      where (f->>'einheit_id')::bigint = v_e and e->>'lernziel' = v_lz and e->>'zustand' = 'besprochen' and e->>'bereich' = 'unten') then
        raise exception 'CK_FALSCH|besprochen: %', left(v_c::text, 200); end if;
      v_t0 := clock_timestamp(); v_x := schule.cockpit_np_karten(v_l, v_e); v_ms := round(extract(epoch from clock_timestamp() - v_t0) * 1000)::int || ' ms Karten';
      v_t0 := clock_timestamp(); perform schule.cockpit_lesen(v_l); v_ms := v_ms || ', ' || round(extract(epoch from clock_timestamp() - v_t0) * 1000)::int || ' ms Cockpit';
      -- die Lage ist so gesucht, dass es genau eine Karte geben MUSS: keine Karte ist hier ein echter Fehler in cockpit_np_karten
      if jsonb_array_length(v_x) <> 1 or (v_x->0->>'nachpruefung')::boolean is not true or (v_x->0->>'einheit_id')::bigint <> v_e then
        raise exception 'CK_FALSCH|Nachprüfungskarte für %/% (% offene Mischkarten abgeschlossen): %', v_e, v_lz, n_ma, left(v_x::text, 140); end if;
      v_x := schule.cockpit_besprochen_setzen(v_l, v_b, v_e, v_lz, true, 'probe');
      if not (v_x->>'geaendert')::boolean or (select abgelegt_am from schule.cockpit_besprechung where id = v_b) is not null then raise exception 'CK_FALSCH|Zurücknehmen'; end if;
      if """ + FINGER + r""" is distinct from v_fp then raise exception 'CK_FALSCH|Besprechung hat andere Daten verändert'; end if;
      raise exception 'CK_OK %', v_ms;
    exception when others then
      if sqlerrm like 'CK_OK%' then v_ok := v_ok + 1; v_ms := substr(sqlerrm, 7);
      elsif sqlerrm like 'CK_FALSCH|%' then raise exception 'COCKPIT-S2 PROBELAUF ABBRUCH: %', sqlerrm;
      else v_nicht := v_nicht || ('Besprechung: ' || left(sqlerrm, 80)); end if;
    end;
    -- Endkontrolle: die Mischkarten-Ausgaben des Testkinds sind nach dem Zurückrollen der Untertransaktion unverändert
    if (select md5(coalesce(string_agg(m::text, '|' order by m.id), '')) from schule.misch_ausgabe m where m.lernender_id = v_l) is distinct from v_ma then
      raise exception 'COCKPIT-S2 PROBELAUF ABBRUCH: Mischkarten des Testkinds nach dem Zurückrollen verändert'; end if;
  end if;
  if n_mk = 0 then v_nicht := v_nicht || 'mischkarten-Vergleich (kein Kind mit Übungsantwort)'::text; end if;
  raise exception '%', left(format('COCKPIT-S2 PROBELAUF %s – %s; mischkarten ohne Besprechung gleich %s/%s; %s Kinder gelesen (Kind:oben/unten)%s; Besprechung %s%s – ALLES zurückgerollt (nichts eingespielt)',
    case when cardinality(v_nicht) = 0 and v_ok = 1 then 'bestanden' else 'NICHT vollständig (nicht geprüft: ' || array_to_string(v_nicht, ', ') || ')' end,
    case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_mk_gleich, n_mk, n_k, v_zahlen, case when v_ok = 1 then 'ok' else 'offen' end,
    case when v_ok = 1 then format(' (Testkind %s, Etappe %s/%s, %s offene Mischkarten in der Probe abgeschlossen; %s)', v_l, v_e, v_lz, n_ma, v_ms) else '' end), 590);
"""
    else:
        s += "  raise notice 'COCKPIT-S2 % – Regeln neu angelegt: %; mischkarten ohne Besprechung gleich %/%; % Kinder gelesen (Kind:oben/unten)%', v_kurz, n_regel, n_mk_gleich, n_mk, n_k, v_zahlen;\n"
    s += 'end $ck2$;\n'
    return s


MD5_LESEN = """-- COCKPIT-S2: Stand live gegenlesen (reine SELECT-Abfrage). Erzeugt von tools/tests/cockpit_s2_einspielen.py.
select 'funktion' art, p.oid::regprocedure::text name, md5(p.prosrc) || coalesce(' ' || array_to_string(p.proconfig, ' '), '') wert from pg_proc p
 where p.oid in (""" + ', '.join(f"to_regprocedure({sq(f)})" for f in [f for f, *_ in NEU_FUNKTIONEN] + list(GEAENDERT) + [MW]) + """)
union all select 'tabelle', c.relname, null from pg_class c where c.oid in (""" + ', '.join(f"to_regclass({sq(t)})" for t, *_ in TABELLEN) + """)
union all select 'trigger', g.tgname, g.tgfoid::regprocedure::text || ' typ ' || g.tgtype::text || ' ' || g.tgenabled::text from pg_trigger g
 where g.tgrelid = 'schule.versuch'::regclass and g.tgname in ('cockpit_versuch_erstwert', 'cockpit_versuch_vorher')
union all select 'regel', r.schluessel, r.wert::text from schule.regel r where r.schluessel like 'cockpit\\_%'
order by 1, 2;
"""


DIAGNOSE = """-- COCKPIT-S2: Diagnose „Nachprüfungskarte möglich?“ für das Testkind – REINE SELECT-Abfrage (ein JSON), schreibt nichts, keine temporären Objekte.
-- Erzeugt von tools/tests/cockpit_s2_einspielen.py. Braucht nur COCKPIT-S1 (live): die Größen von schule.cockpit_np_karten sind hier ausgeschrieben.
-- Testkind = erstes aktives Kind mit ist_test (nur ID). Je gelandeter Etappe die Gründe, warum keine Karte möglich wäre:
--   nicht_geprueft (Einheit nicht geprüft/freigegeben), heute_dran, offene_mischkarte_aktuell (jünger als 24 h – blockiert auch nach dem Nachtrag),
--   offene_mischkarte_veraltet (älter als 24 h, noch nicht als verfallen markiert – blockierte bis Stand 2b25775e, jetzt nicht mehr),
--   keine_uebung_stufe_2_3, nicht_zaehlend, keine_kandidaten (alle übrigen sind Fehler-Aufgaben oder die Neue Aufgabe);
--   tageshoechstzahl: aktuelle offene Mischkarten aller Etappen >= Regel (obere Schätzung; gezählt werden nur Etappen mit offener Nachprüfung).
with kind as (select l.id from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1),
  et as (select k.einheit_id e, k.lernziel lz, e.status from kind join schule.karte_stand k on k.lernender_id = kind.id and k.sitzt join schule.einheit e on e.id = k.einheit_id),
  b as (select b.einheit_id, b.lernziel, b.aufgabe_id, max(b.stufe) stufe from kind cross join lateral schule.cockpit_bearbeitungen(kind.id, date '2000-01-01') b
         where b.falsch or b.selbst_berichtigt group by 1, 2, 3),
  ma as (select a.einheit_id e, a.variante_gruppe lz, m.ausgegeben_am >= now() - interval '24 hours' aktuell from kind
           join schule.misch_ausgabe m on m.lernender_id = kind.id and m.eingeloest_am is null and m.verfallen_am is null join schule.aufgabe a on a.id = m.aufgabe_id),
  e2 as (select et.*, (select coalesce(array_agg(b.aufgabe_id order by b.aufgabe_id), '{}') from b where b.einheit_id = et.e and b.lernziel = et.lz) fa,
                (select coalesce(max(b.stufe), 2) from b where b.einheit_id = et.e and b.lernziel = et.lz) st,
                schule.etappe_heute_beantwortet((select id from kind), et.e, et.lz) heute_dran,
                (select count(*) from ma where ma.e = et.e and ma.lz = et.lz and ma.aktuell) misch_aktuell,
                (select count(*) from ma where ma.e = et.e and ma.lz = et.lz and not ma.aktuell) misch_veraltet,
                (select count(*) from schule.aufgabe a where a.einheit_id = et.e and a.variante_gruppe = et.lz and a.pool = 'uebung' and a.freigegeben and a.stufe in (2, 3)) n_uebung,
                (select count(*) from schule.aufgabe a where a.einheit_id = et.e and a.variante_gruppe = et.lz and a.pool = 'uebung' and a.freigegeben and a.stufe in (2, 3)
                    and schule.aufgabe_zaehlt(a)) n_zaehlend
           from et),
  e3 as (select e2.*, (select a.id from schule.aufgabe a, kind
                        where a.einheit_id = e2.e and a.variante_gruppe = e2.lz and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a)
                          and least(greatest(coalesce(a.stufe, 2), 1), 3) >= e2.st and not (a.id = any(e2.fa))
                        order by (select max(v.am) from schule.versuch v where v.lernender_id = kind.id and v.aufgabe_id = a.id) nulls first, a.stufe, a.id limit 1) neu
           from e2),
  e4 as (select e3.*, (select count(*) from schule.aufgabe a where a.einheit_id = e3.e and a.variante_gruppe = e3.lz and a.pool = 'uebung' and a.freigegeben
                          and schule.aufgabe_zaehlt(a) and a.stufe in (2, 3) and not (a.id = any(e3.fa)) and a.id is distinct from e3.neu) kandidaten
           from e3),
  e5 as (select e4.*, array_remove(array[
                  case when e4.status not in ('geprueft', 'freigegeben') then 'nicht_geprueft' end,
                  case when e4.heute_dran then 'heute_dran' end,
                  case when e4.misch_aktuell > 0 then 'offene_mischkarte_aktuell' end,
                  case when e4.misch_veraltet > 0 then 'offene_mischkarte_veraltet' end,
                  case when e4.n_uebung = 0 then 'keine_uebung_stufe_2_3' end,
                  case when e4.n_uebung > 0 and e4.n_zaehlend = 0 then 'nicht_zaehlend' end,
                  case when e4.n_zaehlend > 0 and e4.kandidaten = 0 then 'keine_kandidaten' end,
                  case when (select count(*) from ma where ma.aktuell) >= schule.wd_regel('cockpit_nachpruefung_je_lerntag', 3) then 'tageshoechstzahl' end], null) gruende
           from e4)
select jsonb_build_object(
  'kind_id', (select id from kind),
  'regel_je_lerntag', schule.wd_regel('cockpit_nachpruefung_je_lerntag', 3),
  'offene_mischkarten', jsonb_build_object('aktuell', (select count(*) from ma where ma.aktuell), 'veraltet', (select count(*) from ma where not ma.aktuell),
                                           'aelteste', (select min(m.ausgegeben_am) from kind join schule.misch_ausgabe m on m.lernender_id = kind.id and m.eingeloest_am is null and m.verfallen_am is null)),
  'etappen_gelandet', (select count(*) from e5),
  -- nach dem Nachtrag (veraltete offene Mischkarten blockieren nicht mehr) bzw. vorher
  'etappen_mit_karte_moeglich', (select count(*) from e5 where cardinality(array_remove(e5.gruende, 'offene_mischkarte_veraltet')) = 0),
  'etappen_mit_karte_moeglich_vorher', (select count(*) from e5 where cardinality(e5.gruende) = 0),
  -- die neue Probe schließt offene Mischkarten der gewählten Etappe in ihrer Untertransaktion ab: sie braucht nur Status, nicht heute dran, Kandidaten
  'probe_waehlt', (select jsonb_build_object('einheit_id', e5.e, 'lernziel', e5.lz) from e5
                    where e5.status in ('geprueft', 'freigegeben') and not e5.heute_dran and e5.kandidaten > 0 order by e5.e, e5.lz limit 1),
  'etappen', (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', e5.e, 'lernziel', e5.lz, 'gruende', to_jsonb(e5.gruende), 'kandidaten', e5.kandidaten,
                 'aufgaben_uebung_2_3', e5.n_uebung, 'fehler_aufgaben', cardinality(e5.fa), 'neue_aufgabe', e5.neu, 'offene_mischkarten', e5.misch_aktuell + e5.misch_veraltet)
                 order by e5.e, e5.lz), '[]'::jsonb) from e5))::text diagnose;
"""


MESSUNG = """-- COCKPIT-S2: Laufzeit-Messung für die Produktivdatenbank VOR dem Einspielen (Gegenprüfung 1372) – nur lesen: eine Transaktion READ ONLY, endet mit rollback.
-- Erzeugt von tools/tests/cockpit_s2_einspielen.py. Misst je aktivem Kind die schon live vorhandenen Bausteine, auf denen S2 aufsetzt:
-- schule.cockpit_lesen (S1), schule.cockpit_bearbeitungen (S1, 60 Tage), schule.mischkarten_waehlen (WD-6) – einmal mit den eingestellten JIT-Werten,
-- einmal mit jit = off. Zu vergleichen: „Execution Time“ und ein Block „JIT:“ (Kompilierzeit). Im Nachbau kostete erzwungenes JIT 12–32 s, ohne JIT
-- Millisekunden; S2 setzt deshalb jit = off an seinen Einstiegsfunktionen (schule.cockpit_lesen, schule.mischkarten, cockpit_np_karten usw.).
-- Nach dem Einspielen dieselbe Datei noch einmal: beide Durchläufe sollten dann für cockpit_lesen gleich schnell sein.
begin transaction read only;
select version(), pg_jit_available() jit_verfuegbar, current_setting('jit') jit, current_setting('jit_above_cost') jit_above_cost,
       current_setting('jit_inline_above_cost') jit_inline_above_cost, current_setting('jit_optimize_above_cost') jit_optimize_above_cost,
       (select count(*) from schule.lernender where aktiv) kinder;
-- 1. wie eingestellt
explain (analyze, buffers, settings) select l.id, length(schule.cockpit_lesen(l.id)::text) from schule.lernender l where l.aktiv;
explain (analyze, buffers, settings) select l.id, (select count(*) from schule.cockpit_bearbeitungen(l.id, current_date - 60)) from schule.lernender l where l.aktiv;
explain (analyze, buffers, settings) select l.id, jsonb_array_length(schule.mischkarten_waehlen(l.id,
    (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.lernender_id = l.id and v.testsitzung_id is null
      order by v.am desc, v.id desc limit 1), 50)) from schule.lernender l where l.aktiv;
-- 2. ohne JIT (nur in dieser Transaktion)
set local jit = off;
explain (analyze, buffers, settings) select l.id, length(schule.cockpit_lesen(l.id)::text) from schule.lernender l where l.aktiv;
explain (analyze, buffers, settings) select l.id, (select count(*) from schule.cockpit_bearbeitungen(l.id, current_date - 60)) from schule.lernender l where l.aktiv;
explain (analyze, buffers, settings) select l.id, jsonb_array_length(schule.mischkarten_waehlen(l.id,
    (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.lernender_id = l.id and v.testsitzung_id is null
      order by v.am desc, v.id desc limit 1), 50)) from schule.lernender l where l.aktiv;
rollback;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'cockpit_s2_einspielen.sql': e, AUS / 'cockpit_s2_probe.sql': paket(True), AUS / 'cockpit_s2_md5_lesen.sql': MD5_LESEN,
            AUS / 'cockpit_s2_diagnose_lesen.sql': DIAGNOSE, AUS / 'cockpit_s2_messung_lesen.sql': MESSUNG}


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
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
