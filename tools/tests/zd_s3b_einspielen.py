"""ZD-S3b – Grundtempo aus dem Stand am BEGINN des Starttags (Berichtigung zu ZD-S3; ZD-S3 ist live, md5 f91a5fe2…).

Befund (Werkstatt): Die belegten Anfangswerte (142/166) wurden am Abend des 02.12. gemessen und enthalten die Landungen des Starttags. Gewollt ist der
Stand vor dem ersten Lernen am Starttag. Kind 1 landete am 02.12. fünf zählende Etappen -> Startstand 147 (Werkstatt-Rechnung), Kind 2 bleibt 166.

Erzeugt
  tools/tests/aus/zd_s3b_startstand_lesen.sql   reine SELECT-Abfrage: offen jetzt, seit Beginn des Starttags gelandete zählende Etappen, offen am Beginn
                                                (zwei Lesarten, wenn ein Flugtest am Starttag einen Flug pauschal gutgeschrieben haben kann), Grundtempo
  tools/tests/aus/zd_s3b_einspielen.sql         Berichtigung Ziel 1 und Ziel 2 (Konstanten STARTWERT_ZIEL_1/_2, Platzhalter = Abbruch); Abbruch, wenn die
                                                Rechnung im Paket etwas anderes ergibt; danach pflegen
  tools/tests/aus/zd_s3b_probe.sql              dasselbe, rollt am Ende zurück; zeigt je Kind Grundtempo und Prognose alt -> neu
Keine Funktion, keine Spalte, kein Trigger wird geändert – nur zwei Werte in schule.ziel (grund_offen, grund_tempo von Ziel 1). Kein DROP/DELETE.
Aufruf:  python3 -I tools/tests/zd_s3b_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'

# >>> Von der Werkstatt nach der Lese-Abfrage einzutragen: offener Bestand beim Setzen des Ziels (ziel.am, 02.12. 00:24 Ortszeit, vor jedem Lernen).
#     Solange der Platzhalter steht, brechen Paket und Probe sofort ab. Danach neu erzeugen: python3 -I tools/tests/zd_s3b_einspielen.py
STARTWERT_ZIEL_1 = 147   # Ziel-ID 1 / Kind-ID 1 (Abendwert war 142) – Lese-Abfrage live 03.12.: offen_beim_setzen 147
STARTWERT_ZIEL_2 = 171   # Ziel-ID 2 / Kind-ID 2 (Abendwert war 166) – Lese-Abfrage live 03.12.: offen_beim_setzen 171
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


# Flüge der Ziele: gelandet jetzt und zum Zeitpunkt des Setzens (ziel.am); Liste der seither gelandeten Etappen mit „zählt / warum“
FLUEGE = """
  zz as (select z.*, z.am start_ts from schule.ziel z where z.status <> 'abgeloest'),
  f0 as (select distinct on (zz.id, f.schulart, f.klasse, f.thema_id) zz.id ziel_id, zz.lernender_id l, zz.start_ts, f.schulart, f.klasse, f.thema_id,
                f.etappen, f.gelandet, f.fertig, f.stufe, schule.thema_einheit(f.thema_id) e
           from zz cross join lateral schule.schuljahr_fluege_alle(zz.lernender_id, false) f where f.mit_einheit and f.pflicht),
  f1 as (select f0.*, lz.lz_alle,
                -- eigene Landungen (auch „kann schon“-Setzungen) seit dem Setzen des Ziels, nur Etappen, die heute sitzen
                (select coalesce(array_agg(ks.lernziel order by ks.lernziel), '{}') from schule.karte_stand ks
                  where ks.lernender_id = f0.l and ks.einheit_id = f0.e and ks.sitzt and ks.lernziel = any(lz.lz_alle)
                    and coalesce(ks.sitzt_am, ks.gesetzt_am) >= f0.start_ts) seit,
                (select count(*)::int from schule.karte_stand ks where ks.lernender_id = f0.l and ks.einheit_id = f0.e and ks.sitzt and ks.lernziel = any(lz.lz_alle)
                    and coalesce(ks.sitzt_am, ks.gesetzt_am) < f0.start_ts) sitz_vor,
                -- Flug seit dem Setzen durch einen Flugtest erstmals gutgeschrieben (testsitzung.flug_geschafft, Zeitpunkt = letzte Antwort der Sitzung)
                exists (select 1 from schule.testsitzung t where t.lernender_id = f0.l and t.einheit_id = f0.e and t.flug_geschafft
                          and (select max(v.am) from schule.versuch v where v.testsitzung_id = t.id) >= f0.start_ts) gutschrift_seit
           from f0 cross join lateral (select array(select q->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q
                                                     where e.id = f0.e) lz_alle) lz),
  fx as (select f1.*,
                -- am Setzen: seither gutgeschrieben -> damals nur die damals sitzenden Etappen; vorher gutgeschrieben -> alle Etappen (Landungen zählen nicht);
                -- sonst gelandet jetzt − seither gelandete
                case when f1.fertig and f1.gutschrift_seit then least(f1.etappen, f1.sitz_vor)
                     when f1.stufe = 'wiederholung' then f1.etappen
                     else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_start,
                -- nur zum Vergleich: alte Lesart (Gutschrift als schon vorher vorhanden angenommen)
                case when f1.stufe = 'wiederholung' then f1.etappen else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_b
           from f1),
  xj as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.gelandet g from fx),
  xa as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_start g from fx),
  xb as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_b g from fx),
  -- alle seit dem Setzen gelandeten Etappen des Kindes mit „zählt / warum“
  ls as (select zz.id ziel_id, ks.einheit_id, ks.lernziel, coalesce(ks.sitzt_am, ks.gesetzt_am) am, ks.gesetzt_am is not null and ks.sitzt_am is null gesetzt,
                (select bool_or(true) from fx where fx.ziel_id = zz.id and fx.e = ks.einheit_id) im_ziel,
                (select bool_or(fx.gutschrift_seit) from fx where fx.ziel_id = zz.id and fx.e = ks.einheit_id) gutschrift_seit,
                (select bool_or(fx.stufe = 'wiederholung' and not fx.gutschrift_seit) from fx where fx.ziel_id = zz.id and fx.e = ks.einheit_id) vorher_gut
           from zz join schule.karte_stand ks on ks.lernender_id = zz.lernender_id and ks.sitzt and coalesce(ks.sitzt_am, ks.gesetzt_am) >= zz.start_ts),
  rs as (select z.id ziel_id, z.lernender_id, z.am, z.start_tag, z.zieldatum, z.lerntage_woche, z.grund_offen, z.grund_tempo, md5(z.bedingungen::text) bed_md5,
               """ + offen_sql('xj') + """ offen_jetzt, """ + offen_sql('xa') + """ offen_start, """ + offen_sql('xb') + """ offen_start_alte_lesart,
               (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', ls.einheit_id, 'lernziel', ls.lernziel, 'am', ls.am,
                         'zaehlt', coalesce(ls.im_ziel, false) and not coalesce(ls.vorher_gut, false),
                         'warum', case when not coalesce(ls.im_ziel, false) then 'flug_nicht_pflicht_im_ziel'
                                       when ls.vorher_gut then 'flug_schon_vorher_gutgeschrieben'
                                       when ls.gutschrift_seit then 'flug_seither_per_flugtest_gutgeschrieben'
                                       else 'zaehlt' end) order by ls.am, ls.einheit_id, ls.lernziel), '[]'::jsonb) from ls where ls.ziel_id = z.id) seit_start_gelandet,
               (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', fx.e, 'etappen', fx.etappen, 'damals_sitzend', fx.sitz_vor)), '[]'::jsonb)
                  from (select distinct on (fx.e) fx.* from fx where fx.ziel_id = z.id and fx.gutschrift_seit order by fx.e) fx) gutschrift_seit_start
          from zz z)"""

LESEN = """-- ZD-S3b: offener Bestand je Ziel zum ZEITPUNKT DES SETZENS (ziel.am) nachrechnen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/zd_s3b_einspielen.py.
-- Regel für „offen“ wie schule.ziel_rechnen_aus (Pflicht-Flüge je Bedingung aus schule.schuljahr_fluege_alle, 100-%-Bedingungen alle offenen Etappen,
-- Teil-Bedingungen aufgerundete Lücke, Flug zählt einmal). „gelandet beim Setzen“ je Flug:
--   - Flug seither per Flugtest erstmals gutgeschrieben (testsitzung.flug_geschafft, letzte Antwort nach ziel.am): damals nur die damals sitzenden
--     Etappen (die Gutschrift hat ALLE übrigen Etappen des Flugs – auch Kür – auf einmal als gelandet gezählt; sie wird zurückgenommen);
--   - Flug schon vorher gutgeschrieben (Stufe „wiederholung“): alle Etappen, Landungen darin zählen nicht;
--   - sonst: gelandet jetzt − eigene Landungen (auch „kann schon“) seit ziel.am.
-- Ausgabe je Ziel: offen jetzt (Kontrolle: = Feld ziel.offene_etappen), seit dem Setzen gelandete Etappen mit zählt/warum, seither gutgeschriebene Flüge,
-- offen beim Setzen, Grundtempo ungerundet; zum Vergleich die alte Lesart (Gutschrift vorher angenommen).
-- Grenzen: karte_stand kennt je Etappe nur die letzte Landung (seither wieder geöffnete Etappen fehlen); seither geänderte Inhalte (neue/entfallene
-- Etappen) und Stufenwechsel ganzer Flüge über „kann schon“ (Route) werden nicht zurückgerechnet.
with """ + FLUEGE.strip() + """
select jsonb_build_object('ziel_id', r.ziel_id, 'lernender_id', r.lernender_id, 'gesetzt_am', r.am, 'start_tag', r.start_tag, 'bedingungen_md5', r.bed_md5,
         'offen_jetzt', r.offen_jetzt, 'offen_jetzt_laut_ziel', (select (schule.ziel_abruf(r.lernender_id))->'offene_etappen'),
         'seit_setzen_gelandet', r.seit_start_gelandet, 'gutschrift_seit_setzen', r.gutschrift_seit_start,
         'offen_beim_setzen', r.offen_start, 'offen_alte_lesart', r.offen_start_alte_lesart,
         'grund_offen_gespeichert', r.grund_offen, 'grund_tempo_gespeichert', round(r.grund_tempo, 6),
         'tage_ohne_pause_heute_gerechnet', schule.ziel_freie_tage(r.start_tag, r.zieldatum,
             (select coalesce(range_agg(daterange(p.von, p.bis, '[]')), '{}'::datemultirange) from schule.pause p where p.lernender_id = r.lernender_id and p.geloescht_am is null)),
         'grundtempo', round(r.offen_start::numeric * 7 / (""" + f"{TAGE} * {LW}" + """), 6))::text startstand
  from rs r order by r.ziel_id;
"""


def paket(probe, start=None, ziele=None):
    """start: (Startwert Ziel 1, Startwert Ziel 2) nur für Test-Varianten; sonst die Konstanten (Platzhalter = sofortiger Abbruch)."""
    s1, s2 = start or (STARTWERT_ZIEL_1, STARTWERT_ZIEL_2)
    zl = ziele or ZIELE
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    werte = ', '.join(f"({zid}, {kid}, {sq(m)}, {JETZT[zid]})" for zid, kid, m in zl)
    s = f"""-- ZD-S3b – Grundtempo aus dem offenen Bestand beim Setzen des Ziels ({titel}).
-- >>> ZUERST: die zwei Konstanten c_startwert_ziel_1/_2 (erste Zeilen nach „declare“) = offener Bestand beim Setzen (ziel.am), gelesen mit
--     tools/tests/aus/zd_s3b_startstand_lesen.sql („offen_beim_setzen“). Mit Platzhalter bricht das Paket sofort ab. Das Paket rechnet selbst nach
--     und bricht ab, wenn es nicht dieselben Werte erhält.
-- Erzeugt von tools/tests/zd_s3b_einspielen.py – nicht von Hand ändern. Test: tools/tests/zd_s3b_test.py.
-- Ändert für Ziel 1/Kind 1 und Ziel 2/Kind 2: grund_offen (Abendwert {JETZT[1]}/{JETZT[2]}) -> Startwert, grund_tempo = Startwert × 7 ÷ ({TAGE} × {LW}).
-- Bindung wie ZD-S3: genau die aktuellen Ziele 1/1 und 2/2, Start {TAG}, Zieldatum {ZIELDATUM}, {LW} Lerntage je Woche, Fingerabdruck der Bedingungen.
-- Weiche je Ziel: Abendwert (alt) -> ändern; = Startwert (neu) -> nichts; sonst Abbruch. Danach (nur beim Ändern) beide Ziele pflegen.
-- Keine Funktion, keine Spalte, kein Trigger. Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
do $zd3b$
declare
  c_startwert_ziel_1 constant text := {sq(str(s1))};   -- Ziel-ID 1 / Kind-ID 1
  c_startwert_ziel_2 constant text := {sq(str(s2))};   -- Ziel-ID 2 / Kind-ID 2
  fehler text[] := '{{}}'; r record; n_alt int := 0; v_kurz text := ''; v_vorher jsonb := '{{}}'::jsonb; v_a jsonb; n int := 0; v_soll int; v_start int[];
begin
  if c_startwert_ziel_1 !~ '^[0-9]{{1,4}}$' or c_startwert_ziel_2 !~ '^[0-9]{{1,4}}$' then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: Startwerte nicht eingetragen (c_startwert_ziel_1 = %, c_startwert_ziel_2 = %). Bitte aus tools/tests/aus/zd_s3b_startstand_lesen.sql („offen_beim_setzen“) eintragen.',
      c_startwert_ziel_1, c_startwert_ziel_2; end if;
  v_start := array[c_startwert_ziel_1::int, c_startwert_ziel_2::int];
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name = 'grund_offen') then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: ZD-S3 fehlt (schule.ziel.grund_offen)'; end if;
  -- Bindung und Weiche
  for r in select z.*, w.kind, w.bed, w.jetzt, count(*) over () anzahl
             from schule.ziel z left join (values {werte}) w(ziel, kind, bed, jetzt) on w.ziel = z.id
            where z.status <> 'abgeloest' order by z.id loop
    if r.kind is null or r.kind <> r.lernender_id or r.anzahl <> {len(ZIELE)} or r.status <> 'aktiv' or r.start_tag <> date '{TAG}' or r.zieldatum <> date '{ZIELDATUM}'
       or r.lerntage_woche <> {LW} or md5(r.bedingungen::text) <> r.bed or r.grund_tag is distinct from date '{TAG}' then
      fehler := fehler || format('Ziel %s (Kind-ID %s) ist nicht eines der belegten Ziele 1/1, 2/2 oder weicht ab', r.id, r.lernender_id); continue; end if;
    v_soll := v_start[r.id];
    if r.grund_offen = v_soll and r.grund_tempo = v_soll::numeric * 7 / ({TAGE} * {LW}) then null;                                   -- schon neu
    elsif r.grund_offen = r.jetzt and r.grund_tempo = r.jetzt::numeric * 7 / ({TAGE} * {LW}) then n_alt := n_alt + 1;              -- alt (Abendwert)
    else fehler := fehler || format('Ziel %s: Grundtempo-Basis %s (Tempo %s) weder alt (%s) noch neu (%s)', r.id, r.grund_offen, round(r.grund_tempo, 6), r.jetzt, v_soll); end if;
    v_vorher := v_vorher || jsonb_build_object(r.lernender_id::text, (select jsonb_build_object('prognose', a->>'prognose_datum', 'lage', a->>'lage') from (select schule.ziel_abruf(r.lernender_id) a) q));
    n := n + 1;
  end loop;
  if n <> {len(ZIELE)} then fehler := fehler || format('erwartet die %s belegten Ziele, gefunden %s', {len(ZIELE)}, n); end if;
  -- eigene Nachrechnung des Bestands beim Setzen (dieselbe Rechnung wie die Lese-Abfrage)
  if cardinality(fehler) = 0 then
    for r in with {FLUEGE.strip()} select * from rs order by 1 loop
      if r.offen_start is distinct from v_start[r.ziel_id] then
        fehler := fehler || format('Ziel %s: nachgerechneter Bestand beim Setzen %s statt eingetragen %s', r.ziel_id, r.offen_start, v_start[r.ziel_id]); end if;
    end loop;
  end if;
  if cardinality(fehler) > 0 then raise exception 'ZD-S3b ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if n_alt > 0 then
    update schule.ziel z set grund_offen = v_start[z.id], grund_tempo = v_start[z.id]::numeric * 7 / ({TAGE} * {LW}) where z.id in (1, 2) and z.status <> 'abgeloest';
    perform schule.ziel_pflegen(1);
    perform schule.ziel_pflegen(2);
    v_kurz := 'geändert';
  else
    v_kurz := 'schon berichtigt, nichts geändert';
  end if;
  -- Selbstprüfung
  for r in select z.id, z.lernender_id, z.grund_offen, z.grund_tempo from schule.ziel z where z.id in (1, 2) and z.status <> 'abgeloest' order by z.id loop
    v_a := schule.ziel_abruf(r.lernender_id);
    if r.grund_offen <> v_start[r.id] or (v_a->'grundtempo'->>'offen_am_start')::int <> r.grund_offen then
      raise exception 'ZD-S3b ABBRUCH – nichts geändert: Ziel % nicht angekommen oder nicht gepflegt', r.id; end if;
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
    if '--variante' in sys.argv:   # nur für Tests: Paket und Probe mit anderen Startwerten/Fingerabdrücken in ein (temporäres) Verzeichnis, nie nach aus/
        i = sys.argv.index('--variante')
        s1, s2, m1, m2, ziel = sys.argv[i + 1:i + 6]
        ziel = Path(ziel).resolve()
        assert ziel != AUS.resolve(), 'Varianten nicht in das ausgelieferte Verzeichnis schreiben'
        ziel.mkdir(parents=True, exist_ok=True)
        zl = [(1, 1, m1), (2, 2, m2)]
        (ziel / 'zd_s3b_einspielen.sql').write_text(paket(False, (s1, s2), zl), encoding='utf-8')
        (ziel / 'zd_s3b_probe.sql').write_text(paket(True, (s1, s2), zl), encoding='utf-8')
        print(f'Variante in {ziel}')
        return 0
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
