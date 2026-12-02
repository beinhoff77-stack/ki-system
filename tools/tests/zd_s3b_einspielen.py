"""ZD-S3b – Grundtempo aus dem Stand am BEGINN des Starttags (Berichtigung zu ZD-S3; ZD-S3 ist live, md5 f91a5fe2…).

Befund (Werkstatt): Die belegten Anfangswerte (142/166) wurden am Abend des 02.12. gemessen und enthalten die Landungen des Starttags. Gewollt ist der
Stand vor dem ersten Lernen am Starttag. Kind 1 landete am 02.12. fünf zählende Etappen -> Startstand 147 (Werkstatt-Rechnung), Kind 2 bleibt 166.

Erzeugt
  tools/tests/aus/zd_s3b_startstand_lesen.sql   reine SELECT-Abfrage: offen jetzt, seit Beginn des Starttags gelandete zählende Etappen, offen am Beginn
                                                (zwei Lesarten, wenn ein Flugtest am Starttag einen Flug pauschal gutgeschrieben haben kann), Grundtempo
  tools/tests/aus/zd_s3b_einspielen.sql         Berichtigung Ziel 1 (Konstante STARTWERT_ZIEL_1), Ziel 2 nur prüfen; Abbruch, wenn die Rechnung im Paket
                                                etwas anderes ergibt oder nicht eindeutig ist; danach pflegen
  tools/tests/aus/zd_s3b_probe.sql              dasselbe, rollt am Ende zurück; zeigt je Kind Grundtempo und Prognose alt -> neu
Keine Funktion, keine Spalte, kein Trigger wird geändert – nur zwei Werte in schule.ziel (grund_offen, grund_tempo von Ziel 1). Kein DROP/DELETE.
Aufruf:  python3 -I tools/tests/zd_s3b_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'

# >>> Von der Werkstatt nach der Lese-Abfrage zu bestätigen: offener Bestand von Ziel 1 / Kind 1 am Beginn des 02.12.2026 (Werkstatt-Rechnung 142 + 5).
STARTWERT_ZIEL_1 = 147
STARTWERT_ZIEL_2 = 166            # nur geprüft, nicht geändert
JETZT = {1: 142, 2: 166}           # Stand ZD-S3 live (belegte Abendwerte)
ZIELE = [(1, 1, '3c39dc9161dc5029369b8719b670236e'), (2, 2, 'a7974eec0bade6b60d996927148fd1e5')]   # Ziel-ID, Kind-ID, md5(bedingungen::text) wie ZD-S3
TAGE, LW, TAG, ZIELDATUM = 89, 5, '2026-12-02', '2027-02-28'


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def sq(s):
    return "'" + s.replace("'", "''") + "'"


# Offener Bestand nach der Regel von schule.ziel_rechnen_aus (ZD-S1/S2/S3, unverändert übernommen), für eine Flug-Tabelle mit Spalte g (gelandet)
def offen_sql(x):
    return f"""(with b as (select t.o::int nr, t.e->>'schulart' sa, (t.e->>'klasse')::int kl, (t.e->>'prozent')::int soll
                  from jsonb_array_elements(z.bedingungen) with ordinality t(e, o)),
      x as (select * from {x} where {x}.ziel_id = z.id),
      bt as (select b.nr, x.thema_id from b join x on x.schulart = b.sa and x.klasse = b.kl),
      th as (select distinct on (x.thema_id) x.thema_id, greatest(0, x.etappen - x.g) offen from x order by x.thema_id),
      bs as (select b.nr, b.sa, b.kl, b.soll, coalesce(sum(x.etappen), 0)::int e, coalesce(sum(x.g), 0)::int g
               from b left join x on x.schulart = b.sa and x.klasse = b.kl group by b.nr, b.sa, b.kl, b.soll),
      bd as (select bs.*, greatest(0, (bs.soll * bs.e + 99) / 100 - bs.g) fehlt from bs),
      u as (select distinct bt.thema_id from bt join bd on bd.nr = bt.nr where bd.soll = 100 and bd.fehlt > 0),
      tl as (select bd.nr, greatest(0, bd.fehlt - coalesce((select sum(th.offen) from th where th.thema_id in (select bt.thema_id from bt where bt.nr = bd.nr)
                                                                                     and th.thema_id in (select u.thema_id from u)), 0))::int r
               from bd where bd.soll < 100 and bd.fehlt > 0)
     select (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select u.thema_id from u))
            + least((select coalesce(sum(tl.r), 0)::int from tl),
                    (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select bt.thema_id from bt join tl on tl.nr = bt.nr)
                                                                     and th.thema_id not in (select u.thema_id from u))))"""


# Flüge der Ziele mit gelandet jetzt und am Beginn des Starttags (Lesart A und B)
FLUEGE = """
  zz as (select z.*, coalesce(l.zeitzone, 'UTC') tz, (z.start_tag::timestamp at time zone coalesce(l.zeitzone, 'UTC')) start_ts
           from schule.ziel z join schule.lernender l on l.id = z.lernender_id where z.status <> 'abgeloest'),
  f0 as (select zz.id ziel_id, zz.lernender_id l, zz.start_ts, f.schulart, f.klasse, f.thema_id, f.etappen, f.gelandet, f.fertig, f.stufe,
                schule.thema_einheit(f.thema_id) e
           from zz cross join lateral schule.schuljahr_fluege_alle(zz.lernender_id, false) f where f.mit_einheit and f.pflicht),
  f1 as (select f0.*, lz.lz_alle,
                -- eigene Landungen (auch „kann schon“-Setzungen) seit Beginn des Starttags, nur Etappen, die heute sitzen
                (select coalesce(array_agg(ks.lernziel order by ks.lernziel), '{}') from schule.karte_stand ks
                  where ks.lernender_id = f0.l and ks.einheit_id = f0.e and ks.sitzt and ks.lernziel = any(lz.lz_alle)
                    and coalesce(ks.sitzt_am, ks.gesetzt_am) >= f0.start_ts) seit,
                (select count(*)::int from schule.karte_stand ks where ks.lernender_id = f0.l and ks.einheit_id = f0.e and ks.sitzt and ks.lernziel = any(lz.lz_alle)
                    and coalesce(ks.sitzt_am, ks.gesetzt_am) < f0.start_ts) sitz_vor,
                -- Flugtest (blocktest) mit Antwort seit Beginn des Starttags: kann den Flug pauschal gutgeschrieben haben
                exists (select 1 from schule.testsitzung t where t.lernender_id = f0.l and t.einheit_id = f0.e and t.art = 'blocktest'
                          and exists (select 1 from schule.versuch v where v.testsitzung_id = t.id and v.am >= f0.start_ts)) test_seit
           from f0 cross join lateral (select array(select q->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q
                                                     where e.id = f0.e) lz_alle) lz),
  fx as (select f1.*, f1.gelandet g_jetzt,
                case when f1.stufe = 'wiederholung' and f1.test_seit then least(f1.etappen, f1.sitz_vor)       -- A: Gutschrift erst am Starttag
                     when f1.stufe = 'wiederholung' then f1.etappen                                              -- gutgeschrieben vor dem Start: Landungen zählen nicht
                     else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_a,
                case when f1.stufe = 'wiederholung' then f1.etappen                                              -- B: Gutschrift schon vor dem Start
                     else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_b
           from f1),
  xj as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_jetzt g from fx),
  xa as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_a g from fx),
  xb as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_b g from fx),
  rs as (select z.id ziel_id, z.lernender_id, z.start_tag, z.zieldatum, z.lerntage_woche, z.grund_offen, z.grund_tempo, md5(z.bedingungen::text) bed_md5,
               """ + offen_sql('xj') + """ offen_jetzt, """ + offen_sql('xa') + """ offen_start_a, """ + offen_sql('xb') + """ offen_start_b,
               (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', fx.e, 'lernziele', to_jsonb(fx.seit), 'stufe', fx.stufe) order by fx.e), '[]'::jsonb)
                  from (select distinct on (fx.e) fx.* from fx where fx.ziel_id = z.id and cardinality(fx.seit) > 0 order by fx.e) fx) seit_start_gelandet,
               (select coalesce(jsonb_agg(distinct fx.e), '[]'::jsonb) from fx where fx.ziel_id = z.id and fx.test_seit) flugtest_seit_start
          from zz z)"""

LESEN = """-- ZD-S3b: offener Bestand je Ziel am BEGINN des Starttags nachrechnen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/zd_s3b_einspielen.py.
-- Regel für „offen“ wie schule.ziel_rechnen_aus (Pflicht-Flüge je Bedingung aus schule.schuljahr_fluege_alle, 100-%-Bedingungen alle offenen Etappen,
-- Teil-Bedingungen aufgerundete Lücke, Flug zählt einmal). „gelandet am Beginn“ je Flug:
--   - nicht gutgeschrieben: gelandet jetzt − eigene Landungen (auch „kann schon“) seit Beginn des Starttags (Zone des Kindes);
--   - Stufe „wiederholung“ (Flugtest bestanden, Flug gutgeschrieben): alle Etappen; Landungen darin zählen nicht –
--     ABER: gab es am/seit dem Starttag eine Flugtest-Antwort in diesem Flug, kann die Gutschrift erst am Starttag gekommen sein:
--     Lesart A = vor dem Start nur die damals sitzenden Etappen, Lesart B = schon vorher gutgeschrieben. eindeutig = beide Lesarten gleich.
-- Grenzen: karte_stand kennt je Etappe nur die letzte Landung (am Starttag wieder geöffnete Etappen fehlen); seit dem Starttag geänderte Inhalte
-- (neue/entfallene Etappen, LUECKEN58) und geänderte Pausen werden nicht zurückgerechnet – die Ausgabe nennt dafür die Zahl der Etappen je Flug heute.
with """ + FLUEGE.strip() + """
select jsonb_build_object('ziel_id', r.ziel_id, 'lernender_id', r.lernender_id, 'start_tag', r.start_tag, 'bedingungen_md5', r.bed_md5,
         'offen_jetzt', r.offen_jetzt, 'offen_jetzt_laut_ziel', (select (schule.ziel_abruf(r.lernender_id))->'offene_etappen'),
         'seit_start_gelandet', r.seit_start_gelandet, 'flugtest_seit_start', r.flugtest_seit_start,
         'offen_start_a', r.offen_start_a, 'offen_start_b', r.offen_start_b, 'eindeutig', r.offen_start_a = r.offen_start_b,
         'grund_offen_gespeichert', r.grund_offen, 'grund_tempo_gespeichert', round(r.grund_tempo, 6),
         'tage_ohne_pause_heute_gerechnet', schule.ziel_freie_tage(r.start_tag, r.zieldatum,
             (select coalesce(range_agg(daterange(p.von, p.bis, '[]')), '{}'::datemultirange) from schule.pause p where p.lernender_id = r.lernender_id and p.geloescht_am is null)),
         'grundtempo_a', round(r.offen_start_a::numeric * 7 / (""" + f"{TAGE} * {LW}" + """), 6),
         'grundtempo_b', round(r.offen_start_b::numeric * 7 / (""" + f"{TAGE} * {LW}" + """), 6))::text startstand
  from rs r order by r.ziel_id;
"""


def paket(probe, start=None, ziele=None):
    """start: (Startwert Ziel 1, Startwert Ziel 2) nur für Test-Varianten; sonst die Konstanten."""
    s1, s2 = start or (STARTWERT_ZIEL_1, STARTWERT_ZIEL_2)
    zl = ziele or ZIELE
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    werte = ', '.join(f"({zid}, {kid}, {sq(m)}, {JETZT[zid]}, {x})" for (zid, kid, m), x in zip(zl, (s1, s2)))
    s = f"""-- ZD-S3b – Grundtempo aus dem Stand am Beginn des Starttags ({titel}).
-- >>> Konstante c_startwert_ziel_1 (erste Zeile nach „declare“) = offener Bestand von Ziel 1 / Kind 1 am Beginn des {TAG}; vorläufig {STARTWERT_ZIEL_1}
--     (Werkstatt-Rechnung). Das Paket rechnet den Startstand selbst nach (wie tools/tests/aus/zd_s3b_startstand_lesen.sql) und bricht ab, wenn das
--     Ergebnis nicht eindeutig ist oder vom eingetragenen Wert abweicht.
-- Erzeugt von tools/tests/zd_s3b_einspielen.py – nicht von Hand ändern. Test: tools/tests/zd_s3b_test.py.
-- Ändert NUR Ziel 1 / Kind 1: grund_offen {JETZT[1]} -> Startwert, grund_tempo = Startwert × 7 ÷ ({TAGE} × {LW}). Ziel 2 / Kind 2 wird nur geprüft ({s2}).
-- Bindung wie ZD-S3: genau die aktuellen Ziele 1/1 und 2/2, Start {TAG}, Zieldatum {ZIELDATUM}, {LW} Lerntage je Woche, Fingerabdruck der Bedingungen.
-- Weiche je Ziel 1: grund_offen {JETZT[1]} (alt) -> ändern; = Startwert (neu) -> nichts; sonst Abbruch. Danach (nur beim Ändern) beide Ziele pflegen.
-- Keine Funktion, keine Spalte, kein Trigger. Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
do $zd3b$
declare
  c_startwert_ziel_1 constant int := {s1};
  fehler text[] := '{{}}'; r record; v_alt boolean; v_kurz text := ''; v_vorher jsonb := '{{}}'::jsonb; v_a jsonb; n int := 0; v_soll int;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name = 'grund_offen') then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: ZD-S3 fehlt (schule.ziel.grund_offen)'; end if;
  -- Bindung und Weiche
  for r in select z.*, w.kind, w.bed, w.jetzt, case when w.ziel = 1 then c_startwert_ziel_1 else w.jetzt end start_soll /* Ziel 2 bleibt */, count(*) over () anzahl
             from schule.ziel z left join (values {werte}) w(ziel, kind, bed, jetzt, start) on w.ziel = z.id
            where z.status <> 'abgeloest' order by z.id loop
    if r.kind is null or r.kind <> r.lernender_id or r.anzahl <> {len(ZIELE)} or r.status <> 'aktiv' or r.start_tag <> date '{TAG}' or r.zieldatum <> date '{ZIELDATUM}'
       or r.lerntage_woche <> {LW} or md5(r.bedingungen::text) <> r.bed or r.grund_tag is distinct from date '{TAG}' then
      fehler := fehler || format('Ziel %s (Kind-ID %s) ist nicht eines der belegten Ziele 1/1, 2/2 oder weicht ab', r.id, r.lernender_id); continue; end if;
    if r.grund_offen = r.start_soll and r.grund_tempo = r.start_soll::numeric * 7 / ({TAGE} * {LW}) then null;                       -- schon neu
    elsif r.id = 1 and r.grund_offen = r.jetzt and r.grund_tempo = r.jetzt::numeric * 7 / ({TAGE} * {LW}) then v_alt := true;        -- alt
    else fehler := fehler || format('Ziel %s: Grundtempo-Basis %s (Tempo %s) weder alt (%s) noch neu (%s)', r.id, r.grund_offen, round(r.grund_tempo, 6), r.jetzt, r.start_soll); end if;
    v_vorher := v_vorher || jsonb_build_object(r.lernender_id::text, (select jsonb_build_object('prognose', a->>'prognose_datum', 'lage', a->>'lage') from (select schule.ziel_abruf(r.lernender_id) a) q));
    n := n + 1;
  end loop;
  if n <> {len(ZIELE)} then fehler := fehler || format('erwartet die %s belegten Ziele, gefunden %s', {len(ZIELE)}, n); end if;
  -- eigene Nachrechnung des Startstands (dieselbe Rechnung wie die Lese-Abfrage)
  for r in with {FLUEGE.strip()} select * from rs order by 1 loop
    v_soll := case r.ziel_id when 1 then c_startwert_ziel_1 when 2 then {s2} end;
    if r.offen_start_a <> r.offen_start_b then
      fehler := fehler || format('Ziel %s: Startstand nicht eindeutig (Lesart A %s, B %s; Flugtest am Starttag in Flug %s)', r.ziel_id, r.offen_start_a, r.offen_start_b, r.flugtest_seit_start);
    elsif r.offen_start_a is distinct from v_soll then
      fehler := fehler || format('Ziel %s: nachgerechneter Startstand %s statt eingetragen %s', r.ziel_id, r.offen_start_a, v_soll);
    end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'ZD-S3b ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if v_alt then
    update schule.ziel set grund_offen = c_startwert_ziel_1, grund_tempo = c_startwert_ziel_1::numeric * 7 / ({TAGE} * {LW}) where id = 1 and lernender_id = 1;
    perform schule.ziel_pflegen(1);
    perform schule.ziel_pflegen(2);
    v_kurz := 'geändert';
  else
    v_kurz := 'schon berichtigt, nichts geändert';
  end if;
  -- Selbstprüfung
  if (select grund_offen from schule.ziel where id = 1) <> c_startwert_ziel_1 or (select grund_offen from schule.ziel where id = 2) <> {JETZT[2]} then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: Werte nicht angekommen'; end if;
  for r in select z.id, z.lernender_id, z.grund_offen, z.grund_tempo from schule.ziel z where z.id in (1, 2) order by z.id loop
    v_a := schule.ziel_abruf(r.lernender_id);
    if (v_a->'grundtempo'->>'offen_am_start')::int <> r.grund_offen then raise exception 'ZD-S3b ABBRUCH – nichts geändert: Ziel % nicht gepflegt', r.id; end if;
    v_kurz := v_kurz || format('; Kind-ID %s: Grundtempo %s (App %s) = %s ÷ 63,57, Prognose %s/%s → %s/%s', r.lernender_id,
      replace(round(r.grund_tempo, 6)::text, '.', ','), replace(round(r.grund_tempo, 1)::text, '.', ','), r.grund_offen,
      coalesce(v_vorher->r.lernender_id::text->>'prognose', '–'), v_vorher->r.lernender_id::text->>'lage', coalesce(v_a->>'prognose_datum', '–'), v_a->>'lage');
  end loop;
"""
    if probe:
        s += "  raise exception 'ZD-S3b PROBELAUF bestanden – %  ALLES zurückgerollt (nichts eingespielt)', left(v_kurz, 520);\n"
    else:
        s += "  raise notice 'ZD-S3b %', v_kurz;\n"
    return s + 'end $zd3b$;\n'


def dateien():
    return {AUS / 'zd_s3b_startstand_lesen.sql': LESEN, AUS / 'zd_s3b_einspielen.sql': paket(False), AUS / 'zd_s3b_probe.sql': paket(True)}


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
