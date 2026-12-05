"""UEB-S1 – Überblick Stufe 1: Wiederholungs-Matrix je fertigem Flug (wdh_matrix) und Wiederholungs-Leiste (wdh_tage) in der Antwort von
api.schule_reise_karte. NUR LESEN, nur für Eltern/Lehrer (schule.ist_leiter); das Kind bekommt die Antwort wie bisher, Byte für Byte.

Neu (nur lesen, jit off)
  schule.ueb_s1_etappen(bigint)      je Etappe: erste Landung, Landungsart, wieder aufgegangen, Aufgaben/Fehler bis zur Landung und danach,
                                     Wiederholungen A–E (bestanden | erlassen | dran | spaeter), nächste in … Lerntagen
  schule.ueb_s1_wdh_tage(bigint)     15 Tage (7 zurück, heute, 7 voraus), Rückstand, Abbau, fällig in 7 Tagen, Verteilung A–E
  schule.ueb_s1_karte(boolean, bigint)  schule.reise_karte(kind) und, nur wenn der Aufrufer Eltern/Lehrer ist, wdh_matrix je Flug + wdh_tage
Geändert an GENAU EINER Stelle (Anker genau einmal, sonst Abbruch)
  api.schule_reise_karte(text, jsonb): "schule.reise_karte(v_l);" -> "schule.ueb_s1_karte(schule.ist_leiter(p_schluessel), v_l); /* UEB-S1 */"
Nicht angefasst: schule.reise_karte und alle schreibenden Funktionen/Regeln (WDH-R1/R2, karte_buchen, karte_wdh_ereignis …), die Edge lernen-api.

Erzeugt
  supabase/migrations/20261231_ueb_s1.sql = tools/tests/aus/ueb_s1_einspielen.sql   Einspielen (mit Selbstprüfung je Kind)
  tools/tests/aus/ueb_s1_probe.sql        Probelauf (rollt ALLES zurück, Meldung < 600 Zeichen)
  tools/tests/aus/ueb_s1_ruecknahme.sql   Rücknahme: api.schule_reise_karte zurück auf den Stand vorher (neue Funktionen bleiben, ungenutzt)
  tools/tests/aus/ueb_s1_lesen.sql        nur SELECT: Stand der geänderten Funktion und Voraussetzungen vor dem Einspielen
Aufruf:  python3 -I tools/tests/ueb_s1_einspielen.py [--pruefen] [--live-md5 <md5 von api.schule_reise_karte vor dem Einspielen>]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20261231_ueb_s1.sql'

API = 'api.schule_reise_karte(text, jsonb)'
API_ANKER = 'schule.reise_karte(v_l);'
API_NEU = 'schule.ueb_s1_karte(schule.ist_leiter(p_schluessel), v_l); /* UEB-S1 */'
# Der Live-Stand von api.schule_reise_karte steht NICHT im Repo (nur die RD-S-Fassung, 20261125_rd_s_reise.sql). Ohne --live-md5 bindet das Paket
# nur an den Anker (genau einmal, keine UEB-S1-Marke); mit --live-md5 zusätzlich an den dort gelesenen Ausgangs-md5 (ueb_s1_lesen.sql liefert ihn).
LIVE_API_MD5 = None


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def sq(s):
    return "'" + str(s).replace("'", "''") + "'"


def zahl(ausdruck, text):
    return f"((length({ausdruck}) - length(replace({ausdruck}, {sq(text)}, ''))) / {len(text)})"


# ---------------------------------------------------------------------------------------------------------------------------------------------
ETAPPEN = ('schule.ueb_s1_etappen(bigint)',
           "create or replace function schule.ueb_s1_etappen(p_l bigint)\n returns jsonb language sql stable set search_path to '' set jit to 'off'\n", """
  -- UEB-S1: je Etappe, die sitzt (gelandet oder abgelegt): {"<einheit_id>": [ {lernziel, landung_am, landung_genau, landung_art, wieder_auf_am,
  --   aufgaben_bis, fehler_bis, aufgaben_danach, fehler_danach, wdh [5 x {name, status, fragen}], naechste_in} … ]} in der Reihenfolge der Etappen des Flugs.
  -- eigene Landung (Regel wie ZD-S2/KIND-S1): gesetzt_am UND wdh_gesetzt_am leer, landung_art da, landung.am = sitzt_am.
  -- gesetzt = gesetzt_am ODER wdh_gesetzt_am gefüllt (auch bei vorher eigener Landung): landung_art gesetzt, Datum = das frühere der beiden, keine Zahlen bis zur Landung.
  -- wieder: Etappe ging wieder auf und wurde erneut gelandet (geoeffnet_am < sitzt_am). Dann ist sitzt_am die LETZTE Landung; die erste wird aus Spuren geschätzt:
  --   früheste Wiederholungs-Sterne-Buchung (Bezug wdh:/wdh_erlass:/wdh_r1: <einheit>:<lernziel>:<Epoche>) oder früheste Mischkarte VOR dem Wiederöffnen
  --   (beides gibt es erst nach einer Landung, die Landung liegt also davor). Ohne Spur: gespeicherte Landung. landung_genau ist dann false.
  -- Zählung wie schule.landung_zaehlen: Bordkarten = Antwortzeilen ohne 2. Anlauf, Fehler = endgültige (versuch_wertung = falsch); bis = Übungsaufgaben ohne
  --   Mischkarten und Tests bis zur ersten Landung; danach = alles andere seit der Landung (Runden, Mischkarten, weiteres Üben) ohne Test-Antworten.
  -- Wiederholungen: wdh_stufe 0-4 = bestandene (oder erlassene); abgelegt (nichts mehr geplant, Stufe 4) = alle fünf. Erlassen, Zahl aus wdh_erlass.erlassen:
  --   normaler Erlass (WD-6: weg checkin/misch/test) = die Positionen direkt nach der ersten bestandenen (ab B);
  --   WDH-R1-Rückwirkung (weg rueckwirkung, Teil A und B) = die Positionen alte Stufe .. alte Stufe + erlassen - 1, alte Stufe aus schule.wdh_rueckwirkung_sicherung
  --   (nur die Zeile mit gleichem Zeitpunkt am wie der Vermerk, ohne zurueck_am). Fehlt sie: die LETZTEN erreichten Positionen, erlass_genau false.
  --   Zurückgegebene Stufen (WDH-R3, ändert wdh_erlass nicht) und alles andere Erreichte sind bestanden. Neue Landung/Wiederöffnen setzt wdh_erlass auf null (Trigger).
  --   Vorrang „bestanden“ (WDH-R3, nur wenn schule.wdh_zurueckgabe_sicherung existiert): hat R3 für die Etappe ret Stufen zurückgegeben (nachher - vorher, Zeile lauf wdh_r3 ohne
  --   zurueck_am, Landung seit R3 unverändert), sind die Positionen A.. bis ret bestanden – auch wenn der Erlass sie früher abdeckte. Erlass nur dort, wo nie bestanden wurde.
  --   Genau eine Position ist dran (die nächste), bei abgelegten keine.
  with k as (
    select ks.*, (ks.sitzt_am is not null and ks.geoeffnet_am is not null and ks.geoeffnet_am < ks.sitzt_am) wieder,
           (ks.gesetzt_am is null and ks.wdh_gesetzt_am is null and ks.landung_art is not null and (ks.landung->>'am') is not null
            and (ks.landung->>'am')::timestamptz = ks.sitzt_am) eigene,
           (ks.gesetzt_am is not null or ks.wdh_gesetzt_am is not null) gesetzt,
           case when jsonb_typeof(ks.wdh_erlass) = 'object' and (ks.wdh_erlass->>'erlassen') ~ '^[0-9]+$' then (ks.wdh_erlass->>'erlassen')::int else 0 end erl_n,
           coalesce(jsonb_typeof(ks.wdh_erlass) = 'object' and ks.wdh_erlass->>'weg' = 'rueckwirkung', false) rw,
           case when ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4 then 5 else ks.wdh_stufe end passed,
           (ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4) abgelegt,
           schule.karte_wdh_in(ks) wdh_in
      from schule.karte_stand ks where ks.lernender_id = p_l and ks.sitzt and ks.sitzt_am is not null),
  sp as (
    select k.einheit_id, k.lernziel, min(x.t) t
      from k join lateral (
             select to_timestamp(substring(s.bezug from ':([0-9]+)$')::bigint) t from schule.sterne s
              where s.lernender_id = p_l and s.grund = 'wdh' and s.bezug ~ ':[0-9]+$'
                and substring(s.bezug from '^(?:wdh|wdh_erlass|wdh_r1):(.*):[0-9]+$') = k.einheit_id::text || ':' || k.lernziel
             union all
             select v.am from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
              where v.lernender_id = p_l and v.misch and v.testsitzung_id is null and a.einheit_id = k.einheit_id and a.variante_gruppe = k.lernziel) x
             on x.t < k.geoeffnet_am
     where k.wieder group by k.einheit_id, k.lernziel),
  sc as (   -- WDH-R1-Rückwirkung: die alte Stufe vor dem Sprung, nur die Sicherungszeile DIESES Vermerks (gleiche Zeit am), nicht zurückgenommen
    select k.einheit_id, k.lernziel, (s.vorher->>'wdh_stufe')::int alt
      from k join schule.wdh_rueckwirkung_sicherung s on s.lauf = 'wdh_r1' and s.lernender_id = p_l and s.einheit_id = k.einheit_id and s.lernziel = k.lernziel
     where k.rw and s.zurueck_am is null and s.nachher->'wdh_erlass'->>'am' = k.wdh_erlass->>'am' and (s.vorher->>'wdh_stufe') ~ '^[0-9]+$'),
  f as (
    select k.*, sp.t spur, sc.alt erl_alt
      from k left join sp on sp.einheit_id = k.einheit_id and sp.lernziel = k.lernziel left join sc on sc.einheit_id = k.einheit_id and sc.lernziel = k.lernziel),
  g as (
    select f.*, case when f.gesetzt then least(f.gesetzt_am, f.wdh_gesetzt_am) when f.wieder then coalesce(f.spur, f.sitzt_am) else f.sitzt_am end l_zeit
      from f),
  z as (
    select g.einheit_id, g.lernziel,
           count(*) filter (where v.am <= g.l_zeit and not v.misch and coalesce(v.anlauf, 1) <> 2)::int ab,
           count(*) filter (where v.am <= g.l_zeit and not v.misch and not v.richtig and schule.versuch_wertung(v) = 'falsch')::int fb,
           count(*) filter (where v.am > g.l_zeit and coalesce(v.anlauf, 1) <> 2)::int ad,
           count(*) filter (where v.am > g.l_zeit and not v.richtig and schule.versuch_wertung(v) = 'falsch')::int fd
      from g join schule.aufgabe a on a.einheit_id = g.einheit_id and a.variante_gruppe = g.lernziel and a.pool = 'uebung'
             join schule.versuch v on v.aufgabe_id = a.id and v.lernender_id = p_l and v.testsitzung_id is null
     group by g.einheit_id, g.lernziel),
  r3 as (select schule.ueb_s1_r3(p_l) m),
  r as (
    select g.*, coalesce(z.ab, 0) ab,
           case when r3.m->(g.einheit_id::text || ':' || g.lernziel) is not null and g.sitzt_am < (r3.m->(g.einheit_id::text || ':' || g.lernziel)->>'am')::timestamptz
                then least(greatest((r3.m->(g.einheit_id::text || ':' || g.lernziel)->>'ret')::int, 0), g.passed) else 0 end ret, coalesce(z.fb, 0) fb, coalesce(z.ad, 0) ad, coalesce(z.fd, 0) fd,
           case when g.rw then coalesce(g.erl_alt, greatest(g.passed - g.erl_n, 0)) else 1 end erl_start,
           (select q.o from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality q(x, o)
             where e.id = g.einheit_id and q.x->>'lernziel' = g.lernziel limit 1) nr
      from g left join z on z.einheit_id = g.einheit_id and z.lernziel = g.lernziel cross join r3)
  select coalesce(jsonb_object_agg(q.e, q.j), '{}'::jsonb) from (
    select r.einheit_id::text e, jsonb_agg(jsonb_build_object(
             'lernziel', r.lernziel,
             'landung_am', schule.lern_datum(p_l, r.l_zeit),
             'landung_genau', not r.wieder or r.gesetzt,
             'landung_art', case when r.eigene then r.landung_art when r.gesetzt then 'gesetzt' end,
             'wieder_auf_am', case when r.wieder then schule.lern_datum(p_l, r.geoeffnet_am) end,
             'aufgaben_bis', case when r.gesetzt then null else r.ab end,
             'fehler_bis', case when r.gesetzt then null else r.fb end,
             'aufgaben_danach', r.ad,
             'fehler_danach', r.fd,
             'wdh', (select jsonb_agg(jsonb_build_object('name', chr(65 + i), 'fragen', null,
                       'status', case when i < r.passed then case when i >= r.ret and i >= r.erl_start and i < r.erl_start + r.erl_n then 'erlassen' else 'bestanden' end
                                      when i = r.passed then 'dran' else 'spaeter' end) order by i)
                       from generate_series(0, 4) i),
             'erlass_genau', not (r.rw and r.erl_alt is null and r.erl_n > 0),
             'naechste_in', case when r.abgelegt then null else r.wdh_in end) order by r.nr nulls last, r.lernziel) j
      from r group by r.einheit_id) q;
""", 'UEB-S1: je Etappe erste Landung, Landungsart, Aufgaben/Fehler bis und nach der Landung, Wiederholungen A-E (nur lesen)')


TAGE = ('schule.ueb_s1_wdh_tage(bigint)',
        "create or replace function schule.ueb_s1_wdh_tage(p_l bigint)\n returns jsonb language plpgsql stable set search_path to '' set jit to 'off'\n", """
-- UEB-S1: Wiederholungs-Leiste. tage = 15 KALENDERtage des Kindes (Ortstag, schule.heute_tag): Index 0-6 die 7 Tage davor, Index 7 heute, Index 8-14 die 7 Tage danach.
-- Vergangenheit/heute aus schule.wdh_runde / wdh_runde_etappe: in_runde = Etappen der Runde, gemacht = davon bearbeitet, faellig = wdh_runde.faellig (ALLE an dem Tag
--   fälligen inklusive liegen gebliebener), liegen_geblieben = faellig - gemacht (>= 0), uebertrag = liegen_geblieben des Vortags (erster Tag: 0, Vortag nicht im Fenster
--   -> er wird mitgelesen), neu_faellig = faellig - uebertrag (>= 0; Mischkarten/freiwillige Wiederholungen am Vortag machen das nur näherungsweise).
--   Tag OHNE Runde (runde false): nichts bekannt über neu fällige -> neu_faellig 0, Übertrag bleibt liegen. Heute ohne Runde: faellig live (karte_faellig), in_runde = Rundengröße.
-- Zukunft (voraussichtlich true): Annahme JEDER Tag ist Lerntag und JEDE Runde wird voll gemacht; heutige Runde gilt als gemacht. Je Etappe: karte_wdh_in (Lerntage bis fällig),
--   nach einer simulierten bestandenen Wiederholung der nächste Abstand 1/3/7/14/30 (mit Erlass wie karte_wdh_ereignis, WD-6). Runde = schule.wdh_runde_groesse, älteste zuerst.
-- Kopfwerte: rueckstand_heute = liegen_geblieben heute, rueckstand_vor_7 = liegen_geblieben vor 7 Tagen, abbau_lerntage = Zahl der Lerntage ab heute (heute zählt), nach denen
--   bei voller Runde nichts mehr liegt (0 = kein Rückstand, null = in 90 Tagen nicht), faellig_7 = Summe neu_faellig der 7 Tage danach, schaffbar_7 = 7 x runde_max,
--   verteilung = nächste anstehende Wiederholung je Etappe nach A-E (ohne abgelegte), schleifen_anzahl null (Stufe 2).
declare
  v_heute date := schule.heute_tag(p_l);
  v_klasse int := (select l.klasse from schule.lernender l where l.id = p_l);
  v_max int := case when coalesce(v_klasse, 99) <= 6 then schule.wd_regel('wdh_runde_max_bis_kl6', 10) else schule.wd_regel('wdh_runde_max', 12) end;
  v_sprmax int := schule.wd_regel('wdh_spruenge_max', 2);
  v_gap int[] := array[1, 3, 7, 14, 30];
  p_run boolean[] := array_fill(false, array[9]); p_fa int[] := array_fill(0, array[9]); p_in int[] := array_fill(0, array[9]); p_gem int[] := array_fill(0, array[9]);
  p_ne int[] := array_fill(0, array[9]); p_ue int[] := array_fill(0, array[9]); p_li int[] := array_fill(0, array[9]);
  f_ne int[] := array_fill(0, array[7]); f_ue int[] := array_fill(0, array[7]); f_in int[] := array_fill(0, array[7]); f_li int[] := array_fill(0, array[7]);
  w record; k record; j int; x int; d int; s int; e int; n int; v_n_due int := 0; v_gespeichert boolean;
  i_off int[] := '{}'; i_st int[] := '{}'; i_erst boolean[] := '{}'; i_erl int[] := '{}'; i_spr int[] := '{}'; i_akt boolean[] := '{}'; i_due boolean[] := '{}'; i_heute boolean[] := '{}';
  vt int[] := array[0, 0, 0, 0, 0]; v_c int := 0; n_i int := 0; pick int[]; v_fae int; v_neu int; v_abbau int; v_lt date[]; v_tage jsonb := '[]'::jsonb; v_f7 int := 0;
begin
  v_lt := array(select lt.datum from schule.lerntag lt where lt.lernender_id = p_l and lt.fach = 'Mathematik' and lt.datum between v_heute - 8 and v_heute);
  for w in select r.tag, r.faellig,
                  (select count(*)::int from schule.wdh_runde_etappe e where e.lernender_id = r.lernender_id and e.tag = r.tag) n,
                  (select count(*)::int from schule.wdh_runde_etappe e where e.lernender_id = r.lernender_id and e.tag = r.tag and e.bearbeitet_am is not null) g
             from schule.wdh_runde r where r.lernender_id = p_l and r.tag between v_heute - 8 and v_heute loop
    j := (w.tag - (v_heute - 8)) + 1; p_run[j] := true; p_fa[j] := w.faellig; p_in[j] := w.n; p_gem[j] := w.g;
  end loop;
  v_gespeichert := p_run[9];
  -- Etappen im Takt (sitzt, nicht abgelegt)
  for k in select ks.einheit_id, ks.lernziel, ks.wdh_stufe, ks.faellig_am, ks.wdh_erlass, coalesce(ks.wdh_sprung, 0) spr, schule.karte_faellig(ks) due, schule.karte_wdh_in(ks) win,
                  (ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4) abg,
                  (ks.wdh_erlass is null and ks.sitzt_am is not null) erst,
                  case when ks.gesetzt_am is null and ks.wdh_gesetzt_am is null and not coalesce((ks.landung->>'wieder_gelandet')::boolean, false)
                            and (ks.landung->>'am')::timestamptz is not distinct from ks.sitzt_am
                       then case ks.landung_art when 'direkt' then schule.wd_regel('wdh_erlass_direkt', 2) when 'sauber' then schule.wd_regel('wdh_erlass_sauber', 1) end end erl,
                  exists (select 1 from schule.wdh_runde_etappe e where e.lernender_id = p_l and e.tag = v_heute and e.einheit_id = ks.einheit_id and e.lernziel = ks.lernziel) in_heute,
                  (select (coalesce(l.zeitzone, 'Europe/Berlin')) from schule.lernender l where l.id = p_l) tz
             from schule.karte_stand ks where ks.lernender_id = p_l and ks.sitzt
            order by ks.faellig_am nulls first, ks.wdh_stufe, ks.einheit_id, ks.lernziel loop
    if k.abg then continue; end if;
    vt[least(greatest(k.wdh_stufe, 0), 4) + 1] := vt[least(greatest(k.wdh_stufe, 0), 4) + 1] + 1;
    n_i := n_i + 1;
    i_st := i_st || k.wdh_stufe::int; i_erst := i_erst || coalesce(k.erst, false); i_erl := i_erl || coalesce(k.erl, 0); i_spr := i_spr || k.spr::int;
    i_due := i_due || coalesce(k.due, false); i_heute := i_heute || coalesce(k.in_heute, false);
    if coalesce(k.due, false) then i_off := i_off || 0; i_akt := i_akt || true; v_n_due := v_n_due + 1;
    elsif k.win is not null then i_off := i_off || k.win; i_akt := i_akt || true;
    elsif k.faellig_am is not null then i_off := i_off || greatest(1, (k.faellig_am at time zone k.tz)::date - v_heute); i_akt := i_akt || true;
    else i_off := i_off || 0; i_akt := i_akt || false; end if;
  end loop;
  -- heute ohne gespeicherte Runde: live
  if not v_gespeichert then
    p_fa[9] := v_n_due; p_in[9] := least(schule.wdh_runde_groesse(p_l, v_n_due), v_n_due); p_gem[9] := 0; p_run[9] := true;
  end if;
  -- Vergangenheit und heute durchrechnen
  for j in 1..9 loop
    p_ue[j] := case when j = 1 then 0 else p_li[j - 1] end;
    if p_run[j] then
      p_ne[j] := greatest(p_fa[j] - p_ue[j], 0); p_li[j] := greatest(p_fa[j] - p_gem[j], 0);
    else
      p_ne[j] := 0; p_in[j] := 0; p_gem[j] := 0; p_li[j] := p_ue[j];
    end if;
  end loop;
  -- Vorschau: D = 0 (heute, Runde gilt als gemacht), dann bis 90 Tage; Abbau = erster Tag mit liegen_geblieben 0
  v_abbau := null;
  for d in 0..90 loop
    if d = 0 then
      pick := array(select q.idx::int from unnest(i_due) with ordinality q(b, idx)
                     where q.b and ((v_gespeichert and i_heute[q.idx]) or (not v_gespeichert and false)) order by q.idx);
      if not v_gespeichert then
        pick := (select coalesce(array_agg(t.idx order by t.idx), '{}') from (select q.idx::int from unnest(i_due) with ordinality q(b, idx) where q.b order by q.idx limit p_in[9]) t);
      end if;
      v_fae := v_n_due; v_neu := 0;
    else
      v_fae := (select count(*) from unnest(i_off) with ordinality q(o, idx) where i_akt[q.idx] and q.o <= d);
      v_neu := (select count(*) from unnest(i_off) with ordinality q(o, idx) where i_akt[q.idx] and q.o = d);
      n := least(schule.wdh_runde_groesse(p_l, v_fae), v_fae);
      pick := (select coalesce(array_agg(t.idx order by t.o, t.idx), '{}') from (select q.o, q.idx::int idx from unnest(i_off) with ordinality q(o, idx)
                where i_akt[q.idx] and q.o <= d order by q.o, q.idx limit n) t);
    end if;
    if d between 1 and 7 then
      f_ne[d] := v_neu; f_ue[d] := v_fae - v_neu; f_in[d] := coalesce(cardinality(pick), 0); f_li[d] := v_fae - coalesce(cardinality(pick), 0); v_f7 := v_f7 + v_neu;
    end if;
    if v_abbau is null and v_fae - coalesce(cardinality(pick), 0) <= 0 then v_abbau := d + 1; end if;
    if d >= 7 and v_abbau is not null then exit; end if;
    -- die gewählten bestehen: nächste Stufe und Abstand
    foreach x in array pick loop
      if i_st[x] >= 4 then i_akt[x] := false;
      else
        s := i_st[x] + 1;
        if i_erst[x] then
          e := least(greatest(coalesce(i_erl[x], 0), 0), greatest(v_sprmax - i_spr[x], 0), 4 - s);
          if e > 0 then s := s + e; i_spr[x] := i_spr[x] + e; end if;
          i_erst[x] := false;
        end if;
        i_st[x] := s; i_off[x] := d + v_gap[s + 1];
      end if;
    end loop;
  end loop;
  if p_li[9] = 0 then v_abbau := 0; end if;
  for j in 2..9 loop
    v_tage := v_tage || jsonb_build_array(jsonb_build_object('datum', v_heute - (9 - j), 'lerntag', (v_heute - (9 - j)) = any(v_lt),
      'neu_faellig', p_ne[j], 'uebertrag', p_ue[j], 'in_runde', p_in[j], 'gemacht', p_gem[j], 'liegen_geblieben', p_li[j], 'runde_max', v_max,
      'runde', case when j = 9 then v_gespeichert else p_run[j] end, 'voraussichtlich', false));
  end loop;
  for d in 1..7 loop
    v_tage := v_tage || jsonb_build_array(jsonb_build_object('datum', v_heute + d, 'lerntag', true, 'neu_faellig', f_ne[d], 'uebertrag', f_ue[d], 'in_runde', f_in[d],
      'gemacht', null, 'liegen_geblieben', f_li[d], 'runde_max', v_max, 'runde', false, 'voraussichtlich', true));
  end loop;
  return jsonb_build_object('tage', v_tage, 'rueckstand_heute', p_li[9], 'rueckstand_vor_7', p_li[2], 'abbau_lerntage', v_abbau, 'faellig_7', v_f7,
    'schaffbar_7', 7 * v_max, 'verteilung', jsonb_build_object('A', vt[1], 'B', vt[2], 'C', vt[3], 'D', vt[4], 'E', vt[5]), 'schleifen_anzahl', null);
end;
""", 'UEB-S1: Wiederholungs-Leiste (7 Tage zurück, heute, 7 voraus), Rückstand und Verteilung (nur lesen)')

KARTE = ('schule.ueb_s1_karte(boolean, bigint)',
         "create or replace function schule.ueb_s1_karte(p_leiter boolean, p_l bigint)\n returns jsonb language plpgsql stable set search_path to '' set jit to 'off'\n", """
-- UEB-S1: die Reisekarte des Kindes; nur wenn p_leiter (Eltern/Lehrer, schule.ist_leiter des Aufrufers): je Flug mit Stufe komplett/wiederholung wdh_matrix {etappen}
-- und oben wdh_tage. Sonst genau schule.reise_karte(p_l) (Kind-Ansicht und Zugänge ohne Leitung bekommen nichts Neues).
declare v jsonb := schule.reise_karte(p_l); m jsonb;
begin
  if not coalesce(p_leiter, false) then return v; end if;
  m := schule.ueb_s1_etappen(p_l);
  return jsonb_set(v, '{kontinente}', coalesce((select jsonb_agg(case when jsonb_typeof(k->'fluege') = 'array' then jsonb_set(k, '{fluege}', coalesce(
            (select jsonb_agg(case when f->>'stufe' in ('komplett', 'wiederholung')
                                   then f || jsonb_build_object('wdh_matrix', jsonb_build_object('etappen', coalesce(m->(schule.thema_einheit((f->>'thema_id')::bigint))::text, '[]'::jsonb)))
                                   else f end order by fo) from jsonb_array_elements(k->'fluege') with ordinality q(f, fo)), '[]'::jsonb)) else k end order by ko)
          from jsonb_array_elements(v->'kontinente') with ordinality p(k, ko)), '[]'::jsonb))
         || jsonb_build_object('wdh_tage', schule.ueb_s1_wdh_tage(p_l));
end;
""", 'UEB-S1: Reisekarte mit wdh_matrix und wdh_tage, nur für Eltern/Lehrer (nur lesen)')

R3 = ('schule.ueb_s1_r3(bigint)',
      "create or replace function schule.ueb_s1_r3(p_l bigint)\n returns jsonb language plpgsql stable set search_path to '' set jit to 'off'\n", """
-- UEB-S1: die von WDH-R3 zurückgegebenen Stufen je Etappe {"<einheit_id>:<lernziel>": {ret, am}}, nur Zeilen lauf wdh_r3 ohne zurueck_am. Die Tabelle
-- schule.wdh_zurueckgabe_sicherung gibt es erst mit R3: fehlt sie, liefert die Funktion {} (Verhalten wie ohne R3). Dynamisch gelesen, damit das Paket nicht von R3 abhängt.
declare v jsonb;
begin
  if to_regclass('schule.wdh_zurueckgabe_sicherung') is null then return '{}'::jsonb; end if;
  execute $q$select coalesce(jsonb_object_agg(z.einheit_id::text || ':' || z.lernziel, jsonb_build_object('ret', greatest((z.nachher->>'wdh_stufe')::int - (z.vorher->>'wdh_stufe')::int, 0), 'am', z.am)), '{}'::jsonb)
               from schule.wdh_zurueckgabe_sicherung z where z.lauf = 'wdh_r3' and z.lernender_id = $1 and z.zurueck_am is null$q$ into v using p_l;
  return v;
end;
""", 'UEB-S1: von WDH-R3 zurückgegebene Stufen je Etappe, falls die R3-Sicherung existiert (nur lesen)')

NEU = [R3, ETAPPEN, TAGE, KARTE]
VORAUSSETZUNG_F = [API, 'schule.reise_karte(bigint)', 'schule.karte_faellig(schule.karte_stand)', 'schule.karte_wdh_in(schule.karte_stand)', 'schule.heute_tag(bigint)',
                   'schule.lern_datum(bigint, timestamp with time zone)', 'schule.wdh_runde_groesse(bigint, integer)', 'schule.wd_regel(text, integer)',
                   'schule.versuch_wertung(schule.versuch)', 'schule.thema_einheit(bigint)', 'schule.ist_leiter(text)']
VORAUSSETZUNG_S = [('karte_stand', c) for c in ('wdh_erlass', 'wdh_sprung', 'geoeffnet_am', 'gesetzt_am', 'wdh_gesetzt_am', 'landung_art', 'landung', 'wdh_ab', 'wdh_lerntage',
                                                 'wdh_stufe', 'faellig_am', 'sitzt_am')] + \
                  [('versuch', c) for c in ('misch', 'anlauf', 'testsitzung_id', 'am', 'richtig')] + [('wdh_runde', c) for c in ('tag', 'faellig', 'fertig_am')] + \
                  [('wdh_runde_etappe', c) for c in ('tag', 'bearbeitet_am')] + [('wdh_rueckwirkung_sicherung', c) for c in ('lauf', 'lernender_id', 'einheit_id', 'lernziel', 'vorher', 'nachher', 'zurueck_am')] + [('lerntag', 'datum'), ('lerntag', 'fach'), ('sterne', 'bezug'), ('sterne', 'grund'),
                                                                                   ('lernender', 'klasse'), ('lernender', 'zeitzone')]


def stand():
    return {f: md5(t) for f, _, t, _ in NEU}


NEU_API = 'position(' + sq('UEB-S1') + ' in d) > 0'


def paket(probe, live_api=None):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- UEB-S1 – Überblick Stufe 1: wdh_matrix je fertigem Flug und wdh_tage in schule_reise_karte, nur für Eltern/Lehrer ({titel}).
-- Erzeugt von tools/tests/ueb_s1_einspielen.py – nicht von Hand ändern. Test: tools/tests/ueb_s1_test.py. Schnittstelle: inhalte/plan/ueb-s1-schnittstelle.md.
-- Neu (nur lesen, jit off): """ + ', '.join(f'{f} (md5 {st[f]})' for f in st) + f"""
-- Geändert an GENAU EINER Stelle (Anker genau einmal, sonst Abbruch): {API}: "{API_ANKER}" -> "{API_NEU}"
-- schule.reise_karte, alle schreibenden Funktionen und die Edge bleiben unberührt. Bestehende Felder unverändert; Kind-Ansicht Byte für Byte gleich.
-- MD5 IN DIESEM PAKET = md5(prosrc), also der Quelltext zwischen den Dollarzeichen (pg_proc.prosrc), NICHT md5(pg_get_functiondef) (das enthält den Kopf und ist ein anderer Wert).
-- Probe und Einspielen melden beide Werte vorher -> nachher. Weiche: alles alt -> einbauen; alles neu -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Kein DROP, kein DELETE, kein Trigger, keine Daten.
do $ub1$
declare fehler text[] := '{{}}'; z text[] := '{{}}'; zf text[] := '{{}}'; za text; d text; r record; v_kurz text := ''; n_alt int; n_neu int; v_md5 text; v_p0 text; v_f0 text;
  v_vor jsonb; v_kind jsonb; v_lt jsonb; v_ohne jsonb; v_t jsonb; n_k int := 0; v_n int; v_ung int; v_ges int; v_bad int; v_fl int; v_dran int; v_vsum int; v_erw int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array[{', '.join(sq(f) for f in VORAUSSETZUNG_F)}] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if exists (select 1 from (values {', '.join(f"({sq(t)}, {sq(c)})" for t, c in VORAUSSETZUNG_S)}) c(t, s)
              where not exists (select 1 from information_schema.columns x where x.table_schema = 'schule' and x.table_name = c.t and x.column_name = c.s)) then
    fehler := fehler || text 'Voraussetzung fehlt: Spalten in karte_stand/versuch/wdh_runde/wdh_runde_etappe/lerntag/sterne/lernender'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
"""
    for f, kopf, t, k in NEU:
        s += f"""  zf := zf || case when to_regprocedure({sq(f)}) is null then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(st[f])} then 'neu' else 'sonst' end;
  if zf[cardinality(zf)] = 'sonst' then fehler := fehler || text '{f} vorhanden, aber nicht im geprüften Stand'; end if;
"""
    s += f"""  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure({sq(API)}));
  v_p0 := md5(d); v_f0 := md5(pg_get_functiondef(to_regprocedure({sq(API)})));   -- prosrc und Funktionstext vorher
  za := case when {zahl('d', API_NEU)} = 1 and position('UEB-S1' in replace(d, {sq(API_NEU)}, '')) = 0 then 'neu'
                 when {zahl('d', API_ANKER)} = 1 and position('UEB-S1' in d) = 0 then 'alt' else 'sonst' end;
  if za = 'sonst' then fehler := fehler || format('%s: Stelle nicht genau einmal (md5 %s)', {sq(API)}, md5(d)); end if;
"""
    if live_api:
        s += f"""  if za = 'alt' and md5(d) <> {sq(live_api)} then
    fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet {live_api})', {sq(API)}, md5(d)); end if;
  if za = 'neu' and md5(replace(d, {sq(API_NEU)}, {sq(API_ANKER)})) <> {sq(live_api)} then
    fehler := fehler || format('%s: neuer Stand passt nicht zum geprüften (md5 %s)', {sq(API)}, md5(d)); end if;
"""
    s += """  -- Neue Funktionen: alle da oder alle fehlen (nach einer Rücknahme bleiben sie); api neu setzt die Funktionen voraus
  n_alt := (select count(*) from unnest(zf) x where x = 'alt'); n_neu := (select count(*) from unnest(zf) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(zf, ',')); end if;
  if cardinality(fehler) = 0 and za = 'neu' and n_alt > 0 then fehler := fehler || text 'api.schule_reise_karte umgestellt, aber neue Funktionen fehlen'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if n_alt = 0 and za = 'neu' then v_kurz := 'schon eingespielt, nichts geändert';
  else
    v_kurz := 'eingespielt';
    if n_alt > 0 then
"""
    for f, kopf, t, k in NEU:
        s += f"    execute $ux${kopf}as $function$" + t + f"$function$\n$ux$;\n"
        s += f"    execute $ux$revoke all on function {f} from public$ux$;\n"
        s += f"    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function {f} from anon$ux$; end if;\n"
        s += f"    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function {f} from authenticated$ux$; end if;\n"
        s += f"    execute $ux$comment on function {f} is {sq(k)}$ux$;\n"
    s += f"""    end if;
    if za = 'alt' then execute replace(pg_get_functiondef(to_regprocedure({sq(API)})), {sq(API_ANKER)}, {sq(API_NEU)}); end if;
  end if;
  -- Selbstprüfung: Stelle da, Funktionen im Stand, je aktivem Kind: Kind-Ansicht unverändert, Leiter-Ansicht = bisherige Felder + neue, Form und Plausibilität
  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure({sq(API)}));
  if {zahl('d', API_NEU)} <> 1 then raise exception 'UEB-S1 ABBRUCH – nichts geändert: % nicht umgestellt', {sq(API)}; end if;
  v_md5 := format('md5(prosrc) %s -> %s; md5(pg_get_functiondef) %s -> %s', v_p0, md5(d), v_f0, md5(pg_get_functiondef(to_regprocedure({sq(API)}))));
"""
    for f in st:
        s += f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(st[f])} then
    raise exception 'UEB-S1 ABBRUCH – nichts geändert: {f} nicht im Stand'; end if;
"""
    s += r"""  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_vor := schule.reise_karte(r.id);
    v_kind := schule.ueb_s1_karte(false, r.id);
    v_lt := schule.ueb_s1_karte(true, r.id);
    if v_kind is distinct from v_vor then raise exception 'UEB-S1 ABBRUCH – nichts geändert: Kind-Ansicht für Kind % hat sich geändert', r.id; end if;
    v_ohne := jsonb_set(v_lt - 'wdh_tage', '{kontinente}', coalesce((select jsonb_agg(jsonb_set(k, '{fluege}', coalesce((select jsonb_agg(f - 'wdh_matrix' order by o)
                 from jsonb_array_elements(k->'fluege') with ordinality q(f, o)), '[]'::jsonb)) order by ko) from jsonb_array_elements(v_lt->'kontinente') with ordinality p(k, ko)), '[]'::jsonb));
    if v_ohne is distinct from v_vor then raise exception 'UEB-S1 ABBRUCH – nichts geändert: Reisekarte für Kind % hat bisherige Felder geändert', r.id; end if;
    if exists (select 1 from jsonb_array_elements(v_lt->'kontinente') k, jsonb_array_elements(k->'fluege') f
                where (f->>'stufe' in ('komplett', 'wiederholung')) is distinct from (f ? 'wdh_matrix')) then
      raise exception 'UEB-S1 ABBRUCH – nichts geändert: wdh_matrix bei Kind % nicht genau an den fertigen Flügen', r.id; end if;
    select count(*), count(*) filter (where not (e->>'landung_genau')::boolean), count(*) filter (where e->>'landung_art' = 'gesetzt'),
           count(*) filter (where (select string_agg(case x->>'status' when 'bestanden' then 'b' when 'erlassen' then 'e' when 'dran' then 'd' when 'spaeter' then 's' else '?' end, '' order by o)
                                     from jsonb_array_elements(e->'wdh') with ordinality q(x, o)) !~ '^([be]{5}|[be]{0,4}ds*)$'
                              or jsonb_array_length(e->'wdh') <> 5 or (e->>'landung_am') is null or e->'landung_genau' is null
                              or coalesce(e->>'landung_art', 'x') not in ('direkt', 'sauber', 'sturm', 'gesetzt', 'x')
                              or ((e->>'aufgaben_bis') is not null and (e->>'fehler_bis')::int > (e->>'aufgaben_bis')::int)
                              or (e->>'fehler_danach')::int > (e->>'aufgaben_danach')::int
                              or ((e->>'naechste_in') is not null and (e->>'naechste_in')::int < 0)
                              or (e->>'landung_art' = 'gesetzt' and (e->>'aufgaben_bis') is not null)),
           count(distinct f->>'thema_id')
      into v_n, v_ung, v_ges, v_bad, v_fl
      from jsonb_array_elements(v_lt->'kontinente') k, jsonb_array_elements(k->'fluege') f, jsonb_array_elements(coalesce(f->'wdh_matrix'->'etappen', '[]'::jsonb)) e;
    if v_bad > 0 then raise exception 'UEB-S1 ABBRUCH – nichts geändert: % unplausible Etappen in wdh_matrix bei Kind %', v_bad, r.id; end if;
    v_t := v_lt->'wdh_tage';
    if jsonb_array_length(v_t->'tage') <> 15 or (v_t->'tage'->7->>'datum')::date <> schule.heute_tag(r.id)
       or exists (select 1 from jsonb_array_elements(v_t->'tage') with ordinality q(t, o) where (t->>'datum')::date <> schule.heute_tag(r.id) - 8 + o::int) then
      raise exception 'UEB-S1 ABBRUCH – nichts geändert: wdh_tage für Kind % nicht 15 aufeinanderfolgende Tage mit heute an Index 7', r.id; end if;
    if exists (select 1 from jsonb_array_elements(v_t->'tage') with ordinality q(t, o)
                where (t->>'neu_faellig')::int < 0 or (t->>'uebertrag')::int < 0 or (t->>'liegen_geblieben')::int < 0 or (t->>'in_runde')::int < 0
                   or (o <= 8 and (t->>'gemacht') is null) or (o > 8 and (t->>'gemacht') is not null)
                   or (o between 2 and 8 and (t->>'uebertrag')::int <> (v_t->'tage'->(o::int - 2)->>'liegen_geblieben')::int)) then
      raise exception 'UEB-S1 ABBRUCH – nichts geändert: wdh_tage für Kind % unstimmig (Übertrag/Vorzeichen/gemacht)', r.id; end if;
    if (v_t->>'rueckstand_heute')::int <> (v_t->'tage'->7->>'liegen_geblieben')::int or (v_t->>'rueckstand_vor_7')::int <> (v_t->'tage'->0->>'liegen_geblieben')::int
       or (v_t->>'faellig_7')::int <> (select sum((t->>'neu_faellig')::int) from jsonb_array_elements(v_t->'tage') with ordinality q(t, o) where o > 8)
       or (v_t->>'abbau_lerntage') is not null and (v_t->>'abbau_lerntage')::int < 0 then
      raise exception 'UEB-S1 ABBRUCH – nichts geändert: Kopfwerte von wdh_tage für Kind % unstimmig', r.id; end if;
    v_vsum := (select sum(x::int) from jsonb_each_text(v_t->'verteilung') e(k, x));
    v_erw := (select count(*) from schule.karte_stand ks where ks.lernender_id = r.id and ks.sitzt
                 and not (ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4));
    if v_vsum <> v_erw then raise exception 'UEB-S1 ABBRUCH – nichts geändert: verteilung für Kind % zählt % statt %', r.id, v_vsum, v_erw; end if;
    n_k := n_k + 1;
    v_kurz := v_kurz || format('; K%s Fl%s Et%s ung%s ges%s Rü%s/%s Ab%s F7_%s V%s', r.id, v_fl, v_n, v_ung, v_ges, v_t->>'rueckstand_heute', v_t->>'rueckstand_vor_7',
                               coalesce(v_t->>'abbau_lerntage', 'nie'), v_t->>'faellig_7', v_vsum);
  end loop;
"""
    if probe:
        s += ("  raise exception '%', left(format('UEB-S1 PROBELAUF bestanden – api.schule_reise_karte: %s – %s – ALLES zurückgerollt (Fl Flüge, Et Etappen, ung erste Landung geschätzt, "
              "ges gesetzt, Rü Rückstand heute/vor 7, Ab Abbau, F7 fällig in 7 Tagen, V anstehende Wiederholungen)', v_md5, v_kurz), 590);\n")
    else:
        s += "  raise notice 'UEB-S1 % – api.schule_reise_karte: %', v_kurz, v_md5;\n"
    return s + 'end $ub1$;\n'


def ruecknahme():
    return f"""-- UEB-S1 RÜCKNAHME – api.schule_reise_karte zurück auf den Stand vorher (Anker "{API_ANKER}" statt "{API_NEU}").
-- Erzeugt von tools/tests/ueb_s1_einspielen.py. Die App braucht dafür nichts (sie liest die neuen Felder nur, wenn sie da sind).
-- md5 = md5(prosrc), nicht md5(pg_get_functiondef); die Rücknahme meldet beide.
-- Bleiben (kein DROP): schule.ueb_s1_etappen, schule.ueb_s1_wdh_tage, schule.ueb_s1_karte – danach ungenutzt.
-- Weiche: neu -> zurück; alt -> nichts; sonst Abbruch. Eine do-Anweisung, lock_timeout 3 s. Kein DROP, kein DELETE.
do $ub1r$
declare d text; v_md5 text; z text;
begin
  perform set_config('lock_timeout', '3s', true);
  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure({sq(API)}));
  if d is null then raise exception 'UEB-S1 RÜCKNAHME ABBRUCH – nichts geändert: % fehlt', {sq(API)}; end if;
  v_md5 := md5(d);
  z := case when {zahl('d', API_NEU)} = 1 and position('UEB-S1' in replace(d, {sq(API_NEU)}, '')) = 0 then 'neu'
            when {zahl('d', API_ANKER)} = 1 and position('UEB-S1' in d) = 0 then 'alt' else 'sonst' end;
  if z = 'sonst' then raise exception 'UEB-S1 RÜCKNAHME ABBRUCH – nichts geändert: % weder im UEB-S1-Stand noch im Stand davor (md5(prosrc) %)', {sq(API)}, v_md5; end if;
  if z = 'alt' then raise notice 'UEB-S1 Rücknahme: war schon zurückgenommen, nichts geändert (md5(prosrc) %)', v_md5; return; end if;
  execute replace(pg_get_functiondef(to_regprocedure({sq(API)})), {sq(API_NEU)}, {sq(API_ANKER)});
  d := (select p.prosrc from pg_proc p where p.oid = to_regprocedure({sq(API)}));
  if {zahl('d', API_ANKER)} <> 1 or position('UEB-S1' in d) > 0 then raise exception 'UEB-S1 RÜCKNAHME ABBRUCH – nichts geändert: Rücknahme nicht gelungen'; end if;
  raise notice 'UEB-S1 zurückgenommen (md5(prosrc) % -> %; md5(pg_get_functiondef) jetzt %)', v_md5, md5(d), md5(pg_get_functiondef(to_regprocedure({sq(API)})));
end $ub1r$;
"""


def lesen():
    fs = ', '.join(sq(f) for f in VORAUSSETZUNG_F)
    return f"""-- UEB-S1: Stand vor dem Einspielen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/ueb_s1_einspielen.py.
-- Liefert md5(prosrc) und md5(pg_get_functiondef) von {API} (--live-md5 erwartet md5(prosrc)), wie oft Anker und neue Stelle vorkommen (vor dem Einspielen 1/0),
-- fehlende Funktionen, Zahl aktiver Kinder, Zahl Runden und Etappen im Takt.
select jsonb_build_object(
  'api', (select jsonb_build_object('md5_prosrc', md5(p.prosrc), 'md5_funktionstext', md5(pg_get_functiondef(p.oid)), 'anker', {zahl('p.prosrc', API_ANKER)}, 'neu', {zahl('p.prosrc', API_NEU)}, 'jit', p.proconfig)
            from pg_proc p where p.oid = to_regprocedure({sq(API)})),
  'fehlende_funktionen', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array[{fs}]) f where to_regprocedure(f) is null),
  'kinder', (select count(*) from schule.lernender l where l.aktiv),
  'runden', (select count(*) from schule.wdh_runde), 'etappen_im_takt', (select count(*) from schule.karte_stand k where k.sitzt)
)::text ueb_s1;
"""


def dateien(live_api=None):
    live_api = live_api or LIVE_API_MD5
    e = paket(False, live_api)
    return {MIGRATION: e, AUS / 'ueb_s1_einspielen.sql': e, AUS / 'ueb_s1_probe.sql': paket(True, live_api), AUS / 'ueb_s1_ruecknahme.sql': ruecknahme(),
            AUS / 'ueb_s1_lesen.sql': lesen()}


def main():
    live = sys.argv[sys.argv.index('--live-md5') + 1] if '--live-md5' in sys.argv else None
    pruefen = '--pruefen' in sys.argv
    falsch = 0
    for pfad, inhalt in dateien(live).items():
        if pruefen:
            if not pfad.exists() or pfad.read_text(encoding='utf-8') != inhalt:
                print(f'nicht auf dem Stand: {pfad.relative_to(WURZEL)}', file=sys.stderr); falsch += 1
        else:
            pfad.write_text(inhalt, encoding='utf-8')
            print(f'{pfad.relative_to(WURZEL)}  {len(inhalt.encode())} Bytes  md5 {md5(inhalt)}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
