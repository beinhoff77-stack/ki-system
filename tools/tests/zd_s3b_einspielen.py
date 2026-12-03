"""ZD-S3b – Grundtempo aus dem Stand am BEGINN des Starttags (Berichtigung zu ZD-S3; ZD-S3 ist live, md5 f91a5fe2…).

Befund (Werkstatt): Die belegten Anfangswerte (142/166) wurden am Abend des 02.12. gemessen und enthalten die Landungen des Starttags. Gewollt ist der
Stand vor dem ersten Lernen am Starttag. Kind 1 landete am 02.12. fünf zählende Etappen -> Startstand 147 (Werkstatt-Rechnung), Kind 2 bleibt 166.

Erzeugt
  tools/tests/aus/zd_s3b_startstand_lesen.sql   reine SELECT-Abfrage: offen jetzt, seit Beginn des Starttags gelandete zählende Etappen, offen am Beginn
                                                (zwei Lesarten, wenn ein Flugtest am Starttag einen Flug pauschal gutgeschrieben haben kann), Grundtempo
  tools/tests/aus/zd_s3b_einspielen.sql         Berichtigung Ziel 1 und Ziel 2 (Konstanten STARTWERT_ZIEL_1/_2, Platzhalter = Abbruch); Abbruch, wenn die
                                                Rechnung im Paket etwas anderes ergibt; danach pflegen
  tools/tests/aus/zd_s3b_probe.sql              dasselbe, rollt am Ende zurück; zeigt je Kind Grundtempo und Prognose alt -> neu
Keine Funktion, keine Spalte, kein Trigger wird geändert – nur grund_offen/grund_tempo von Ziel 1 und 2 (und ziel_cache über schule.ziel_pflegen). Kein DROP/DELETE.

Umbau nach Gegenprüfung 1365 (NEIN zum Einspielen) und dem Abbruch nach LUECKEN58 (Nachrechnung 152/175 statt 147/171):
- Belege: Die Startwerte 147/171 sind vom Prüfer live bestätigt (Werkstatt-Urteil 1365): Ziel 2 – Einheit 93 damals 3 von 8 gelandet, erster
  erfolgreicher Flugtest nach dem Setzen; Ziel 1 – Einheit 41 damals 1 von 7, Einheit 44 14 von 14. Gesetzt am 2026-12-01 13:54 UTC (02.12. 00:24
  Ortszeit), vor jedem Lernen; Grundtempo 147 ÷ 63,57 = 2,312360 und 171 ÷ 63,57 = 2,689888 (63,57 = 89 Tage ohne Pause × 5/7).
- Die Nachrechnung aus dem HEUTIGEN Katalog ist kein Abbruchgrund mehr: Sie nimmt heutige Pflicht-Flüge und heute sitzende Etappen; spätere
  Inhaltsänderungen (LUECKEN58, 5 neue Etappen) verändern sie. Es gibt keine belastbare Spalte mit dem Anlagezeitpunkt einer Etappe (Etappen stehen in
  einheit.inhalt, ohne Zeitstempel). Das Paket zeigt die Nachrechnung nur als Plausibilität: heute (mit Differenz) und „Katalog beim Setzen“ = heute
  ohne die ausdrücklich benannten, nach ziel.am hinzugekommenen Etappen (NEU_NACH_SETZEN, Liste aus der LUECKEN58-Migration 20261218).
- Harte Bindungen statt Nachrechnung: Ziel-IDs/Kind-IDs, Bedingungs-Fingerabdrücke, ziel.am (Minute, UTC), Starttag, Zieldatum, 5 Lerntage je Woche,
  grund_tag, grund_lerntage 63,57, 89 Tage ohne Pause (keine aktive Pause), bisherige Werte 142/166 (oder schon 147/171 = Zweitlauf), genau zwei Ziele.
- Sperren VOR jeder Prüfung wie der reguläre Ziel-Schreibweg (schule.lernender … for update), Kind-ID 1 vor 2; erst danach Ziele lesen und prüfen.
  Ein gleichzeitiges Setzen wartet auf das Paket – oder das Paket wartet höchstens 3 s (lock_timeout) und liest danach den neuen Stand (Abbruch).
- Cache NULL-sicher prüfen (is distinct from): Ziel-ID, offen_am_start, Tempo, Lerntage; fehlt er oder widerspricht er, wird gezielt gepflegt
  (schule.ziel_pflegen) und erneut geprüft, sonst Abbruch.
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
GESETZT_AM = {1: '2026-12-01 13:54', 2: '2026-12-01 13:54'}   # ziel.am auf die Minute, UTC (Werkstatt: ziel.am = 2026-12-01 13:54 UTC; mit der Lese-Abfrage gegenlesen)
# nach ziel.am hinzugekommene Etappen (LUECKEN58, eingespielt 03.12.; Werkstatt-Nachricht): einheit_id/lernziel – nur für die Plausibilität
NEU_NACH_SETZEN = ['44/zahlenfolge', '67/verhaeltnis', '304/graph', '304/faktor', '93/herleiten']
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
                          and (select max(v.am) from schule.versuch v where v.testsitzung_id = t.id) >= f0.start_ts) gutschrift_seit,
                -- Etappen dieses Flugs, die erst nach ziel.am in den Katalog kamen (ausdrücklich benannte Liste)
                (select count(*)::int from unnest(lz.lz_alle) q where (f0.e || '/' || q) = any(%(neu)s)) neu_n,
                -- für den Katalog beim Setzen: Stand der ALTEN Etappen (ohne die neuen) – sitzend, sicher – und die übrigen Stufen-Bedingungen von
                -- schule.thema_stufe (kein laufender Test, kein Lernziel-Fehler, keine Rückreise, Blocktest abgeschlossen)
                (select count(*)::int from schule.karte_stand ks where ks.lernender_id = f0.l and ks.einheit_id = f0.e and ks.sitzt and ks.lernziel = any(lz.lz_alle)
                    and not ((f0.e || '/' || ks.lernziel) = any(%(neu)s))) alt_sitz,
                (select count(*)::int from schule.karte_stand ks where ks.lernender_id = f0.l and ks.einheit_id = f0.e and schule.karte_sicher(ks) and ks.lernziel = any(lz.lz_alle)
                    and not ((f0.e || '/' || ks.lernziel) = any(%(neu)s))) alt_sicher,
                not exists (select 1 from schule.testsitzung t where t.lernender_id = f0.l and t.einheit_id = f0.e and t.status = 'laeuft')
                  and not exists (select 1 from schule.lernziel_stand lzs where lzs.lernender_id = f0.l and lzs.einheit_id = f0.e and lzs.status = 'fehler')
                  and not exists (select 1 from schule.route ro join schule.block_thema bt on bt.block_id = ro.block_id and bt.thema_id = f0.thema_id
                                   where ro.lernender_id = f0.l and ro.art = 'rueckreise' and ro.status not in ('fertig', 'entfernt')) stufe_frei,
                exists (select 1 from schule.testsitzung t where t.lernender_id = f0.l and t.einheit_id = f0.e and t.art = 'blocktest' and t.status = 'abgeschlossen') blocktest
           from f0 cross join lateral (select array(select q->>'lernziel' from schule.einheit e, jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) q
                                                     where e.id = f0.e) lz_alle) lz),
  fx as (select f1.*,
                -- am Setzen: seither gutgeschrieben -> damals nur die damals sitzenden Etappen; vorher gutgeschrieben -> alle Etappen (Landungen zählen nicht);
                -- sonst gelandet jetzt − seither gelandete
                case when f1.fertig and f1.gutschrift_seit then least(f1.etappen, f1.sitz_vor)
                     when f1.stufe = 'wiederholung' then f1.etappen
                     else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_start,
                -- nur zum Vergleich: alte Lesart (Gutschrift als schon vorher vorhanden angenommen)
                case when f1.stufe = 'wiederholung' then f1.etappen else greatest(f1.gelandet - cardinality(f1.seit), 0) end g_b,
                -- Flug war vor den neuen Etappen fertig (alle alten Etappen sitzen; komplett = alle sicher, sonst wiederholung mit abgeschlossenem Blocktest)
                -- und ist es heute nur wegen der neuen, noch nicht gelandeten Etappe nicht mehr (Stufe „dran“): damals galt die Fertig-Regel
                f1.neu_n > 0 and not f1.fertig and f1.etappen - f1.neu_n > 0 and f1.alt_sitz = f1.etappen - f1.neu_n and f1.stufe_frei
                  and (f1.alt_sicher = f1.etappen - f1.neu_n or f1.blocktest) damals_fertig
           from f1),
  fk as (select fx.*, fx.etappen - fx.neu_n e_damals,
                case when not fx.damals_fertig then least(fx.g_start, fx.etappen - fx.neu_n)
                     when fx.gutschrift_seit then least(fx.etappen - fx.neu_n, fx.sitz_vor)                                   -- seither gutgeschrieben
                     when fx.alt_sicher = fx.etappen - fx.neu_n                                                               -- komplett: gelandet − seither
                       then greatest(fx.etappen - fx.neu_n - cardinality(array(select x from unnest(fx.seit) x where not ((fx.e || '/' || x) = any(%(neu)s)))), 0)
                     else fx.etappen - fx.neu_n end g_damals                                                                   -- wiederholung: alle
           from fx),
  xj as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.gelandet g from fx),
  xa as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_start g from fx),
  xb as (select fx.ziel_id, fx.schulart, fx.klasse, fx.thema_id, fx.etappen, fx.g_b g from fx),
  -- Katalog beim Setzen: ohne die nach ziel.am hinzugekommenen Etappen (sie waren damals weder offen noch gelandet)
  xk as (select fk.ziel_id, fk.schulart, fk.klasse, fk.thema_id, fk.e_damals etappen, fk.g_damals g from fk),
  -- alle seit dem Setzen gelandeten Etappen des Kindes mit „zählt / warum“
  ls as (select zz.id ziel_id, ks.einheit_id, ks.lernziel, coalesce(ks.sitzt_am, ks.gesetzt_am) am, ks.gesetzt_am is not null and ks.sitzt_am is null gesetzt,
                (select bool_or(true) from fx where fx.ziel_id = zz.id and fx.e = ks.einheit_id) im_ziel,
                (select bool_or(fx.gutschrift_seit) from fx where fx.ziel_id = zz.id and fx.e = ks.einheit_id) gutschrift_seit,
                (select bool_or((fk.stufe = 'wiederholung' or (fk.damals_fertig and fk.alt_sicher < fk.e_damals)) and not fk.gutschrift_seit
                                    and not ((fk.e || '/' || ks.lernziel) = any(%(neu)s)))
                   from fk where fk.ziel_id = zz.id and fk.e = ks.einheit_id) vorher_gut
           from zz join schule.karte_stand ks on ks.lernender_id = zz.lernender_id and ks.sitzt and coalesce(ks.sitzt_am, ks.gesetzt_am) >= zz.start_ts),
  rs as (select z.id ziel_id, z.lernender_id, z.am, z.start_tag, z.zieldatum, z.lerntage_woche, z.grund_offen, z.grund_tempo, z.grund_lerntage, md5(z.bedingungen::text) bed_md5,
               """ + offen_sql('xj') + """ offen_jetzt, """ + offen_sql('xa') + """ offen_start, """ + offen_sql('xb') + """ offen_start_alte_lesart, """ + offen_sql('xk') + """ offen_start_katalog_damals,
               (select coalesce(jsonb_agg(distinct q.e || '/' || q.lz), '[]'::jsonb) from fx cross join lateral (select fx.e, u lz from unnest(fx.lz_alle) u) q
                 where fx.ziel_id = z.id and (q.e || '/' || q.lz) = any(%(neu)s)
                   and exists (select 1 from jsonb_array_elements(z.bedingungen) bd where bd->>'schulart' = fx.schulart and (bd->>'klasse')::int = fx.klasse)) neu_nach_setzen,
               -- je benannte neue Etappe: gehört zum Ziel (Flug in einer Bedingung), in „heute“ als offen gezählt (Flug-Ebene), in „damals“ abgezogen
               (select coalesce(jsonb_agg(jsonb_build_object('etappe', n.x,
                         'gehoert_zum_ziel', exists (select 1 from fk where fk.ziel_id = z.id and (fk.e || '/' || split_part(n.x, '/', 2)) = n.x and split_part(n.x, '/', 2) = any(fk.lz_alle)
                                                       and exists (select 1 from jsonb_array_elements(z.bedingungen) bd where bd->>'schulart' = fk.schulart and (bd->>'klasse')::int = fk.klasse)),
                         'fluege', (select coalesce(jsonb_agg(distinct jsonb_build_object('schulart', fk.schulart, 'klasse', fk.klasse, 'thema_id', fk.thema_id, 'stufe', fk.stufe,
                                       'fertig', fk.fertig, 'gutschrift_seit', fk.gutschrift_seit, 'etappen', fk.etappen, 'g_heute', fk.g_start, 'etappen_damals', fk.e_damals,
                                       'g_damals', fk.g_damals, 'damals_fertig', fk.damals_fertig,
                                       'in_bedingung', exists (select 1 from jsonb_array_elements(z.bedingungen) bd where bd->>'schulart' = fk.schulart and (bd->>'klasse')::int = fk.klasse),
                                       'sitzt', exists (select 1 from schule.karte_stand ks where ks.lernender_id = z.lernender_id and ks.einheit_id = fk.e and ks.lernziel = split_part(n.x, '/', 2) and ks.sitzt),
                                       'in_heute_offen', fk.g_start < fk.etappen and not exists (select 1 from schule.karte_stand ks where ks.lernender_id = z.lernender_id and ks.einheit_id = fk.e
                                                                                                  and ks.lernziel = split_part(n.x, '/', 2) and ks.sitzt and coalesce(ks.sitzt_am, ks.gesetzt_am) < fk.start_ts),
                                       'in_damals_abgezogen', fk.neu_n > 0)), '[]'::jsonb)
                                     from fk where fk.ziel_id = z.id and (fk.e || '/' || split_part(n.x, '/', 2)) = n.x and split_part(n.x, '/', 2) = any(fk.lz_alle)))
                         order by n.x), '[]'::jsonb) from unnest(%(neu)s) n(x)) neu_etappen,
               -- Flüge, deren „gelandet beim Setzen“ heute und mit dem Katalog beim Setzen verschieden gerechnet wird (außer durch die neuen Etappen selbst)
               (select coalesce(jsonb_agg(distinct jsonb_build_object('einheit_id', fk.e, 'thema_id', fk.thema_id, 'stufe', fk.stufe, 'etappen', fk.etappen, 'g_heute', fk.g_start,
                         'etappen_damals', fk.e_damals, 'g_damals', fk.g_damals, 'damals_fertig', fk.damals_fertig, 'seit', to_jsonb(fk.seit))), '[]'::jsonb)
                  from fk where fk.ziel_id = z.id and fk.neu_n > 0) fluege_mit_neuen,
               (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', ls.einheit_id, 'lernziel', ls.lernziel, 'am', ls.am,
                         'zaehlt', coalesce(ls.im_ziel, false) and not coalesce(ls.vorher_gut, false),
                         'warum', case when not coalesce(ls.im_ziel, false) then 'flug_nicht_pflicht_im_ziel'
                                       when ls.vorher_gut then 'flug_schon_vorher_gutgeschrieben'
                                       when ls.gutschrift_seit then 'flug_seither_per_flugtest_gutgeschrieben'
                                       else 'zaehlt' end) order by ls.am, ls.einheit_id, ls.lernziel), '[]'::jsonb) from ls where ls.ziel_id = z.id) seit_start_gelandet,
               (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', fx.e, 'etappen', fx.etappen, 'damals_sitzend', fx.sitz_vor)), '[]'::jsonb)
                  from (select distinct on (fx.e) fx.* from fx where fx.ziel_id = z.id and fx.gutschrift_seit order by fx.e) fx) gutschrift_seit_start
          from zz z)"""

def fluege(neu):
    """FLUEGE mit der Liste der nach ziel.am hinzugekommenen Etappen (text[]-Literal)."""
    arr = "array[" + ", ".join(sq(x) for x in neu) + "]::text[]" if neu else "'{}'::text[]"
    return FLUEGE.strip().replace('%(neu)s', arr)


def lesen(neu=None):
    neu = NEU_NACH_SETZEN if neu is None else neu
    return """-- ZD-S3b: offener Bestand je Ziel zum ZEITPUNKT DES SETZENS (ziel.am) nachrechnen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/zd_s3b_einspielen.py.
-- Regel für „offen“ wie schule.ziel_rechnen_aus (Pflicht-Flüge je Bedingung aus schule.schuljahr_fluege_alle, 100-%-Bedingungen alle offenen Etappen,
-- Teil-Bedingungen aufgerundete Lücke, Flug zählt einmal). „gelandet beim Setzen“ je Flug:
--   - Flug seither per Flugtest erstmals gutgeschrieben (testsitzung.flug_geschafft, letzte Antwort nach ziel.am): damals nur die damals sitzenden
--     Etappen (die Gutschrift hat ALLE übrigen Etappen des Flugs – auch Kür – auf einmal als gelandet gezählt; sie wird zurückgenommen);
--   - Flug schon vorher gutgeschrieben (Stufe „wiederholung“): alle Etappen, Landungen darin zählen nicht;
--   - sonst: gelandet jetzt − eigene Landungen (auch „kann schon“) seit ziel.am.
-- Ausgabe je Ziel: offen jetzt (Kontrolle: = Feld ziel.offene_etappen), seit dem Setzen gelandete Etappen mit zählt/warum, seither gutgeschriebene Flüge,
-- offen beim Setzen (heutiger Katalog), offen beim Setzen mit dem Katalog beim Setzen (heute ohne die benannten, nach ziel.am hinzugekommenen
-- Etappen: """ + ', '.join(neu) + """), Grundtempo ungerundet; zum Vergleich die alte Lesart (Gutschrift vorher angenommen).
-- Grenzen: karte_stand kennt je Etappe nur die letzte Landung (seither wieder geöffnete Etappen fehlen); einen Anlagezeitpunkt je Etappe gibt es nicht
-- (darum die benannte Liste); Stufenwechsel ganzer Flüge über „kann schon“ (Route) werden nicht zurückgerechnet. Die Startwerte 147/171 sind vom
-- Prüfer live belegt (1365); diese Abfrage ist Plausibilität, kein Beweis.
with """ + fluege(neu) + """
select jsonb_build_object('ziel_id', r.ziel_id, 'lernender_id', r.lernender_id, 'gesetzt_am', r.am,
         'gesetzt_am_minute_utc', to_char(r.am at time zone 'UTC', 'YYYY-MM-DD HH24:MI'), 'start_tag', r.start_tag, 'bedingungen_md5', r.bed_md5,
         'offen_jetzt', r.offen_jetzt, 'offen_jetzt_laut_ziel', (select (schule.ziel_abruf(r.lernender_id))->'offene_etappen'),
         'seit_setzen_gelandet', r.seit_start_gelandet, 'gutschrift_seit_setzen', r.gutschrift_seit_start,
         'offen_beim_setzen', r.offen_start, 'offen_beim_setzen_katalog_damals', r.offen_start_katalog_damals, 'nach_setzen_hinzugekommen', r.neu_nach_setzen,
         'neu_etappen', r.neu_etappen, 'fluege_mit_neuen', r.fluege_mit_neuen,
         'offen_alte_lesart', r.offen_start_alte_lesart,
         'grund_offen_gespeichert', r.grund_offen, 'grund_tempo_gespeichert', round(r.grund_tempo, 6), 'grund_lerntage_gespeichert', r.grund_lerntage,
         'pausen_aktiv', (select count(*) from schule.pause p where p.lernender_id = r.lernender_id and p.geloescht_am is null),
         'tage_ohne_pause_heute_gerechnet', schule.ziel_freie_tage(r.start_tag, r.zieldatum,
             (select coalesce(range_agg(daterange(p.von, p.bis, '[]')), '{}'::datemultirange) from schule.pause p where p.lernender_id = r.lernender_id and p.geloescht_am is null)),
         'cache', (select jsonb_build_object('ziel_id', c.ziel_id, 'offen_am_start', c.ergebnis->'grundtempo'->'offen_am_start',
                                             'tempo', c.ergebnis->'grundtempo'->'etappen_je_lerntag', 'lerntage', c.ergebnis->'grundtempo'->'lerntage', 'gerechnet_am', c.gerechnet_am)
                     from schule.ziel_cache c where c.lernender_id = r.lernender_id),
         'grundtempo', round(r.offen_start::numeric * 7 / (""" + f"{TAGE} * {LW}" + """), 6))::text startstand
  from rs r order by r.ziel_id;
"""


def paket(probe, start=None, ziele=None, am=None, neu=None):
    """start: (Startwert Ziel 1, Startwert Ziel 2), ziele: [(Ziel-ID, Kind-ID, md5)], am: {Ziel-ID: 'YYYY-MM-DD HH24:MI' UTC}, neu: Etappen-Liste –
    nur für Test-Varianten; sonst die Konstanten (Platzhalter = sofortiger Abbruch)."""
    s1, s2 = start or (STARTWERT_ZIEL_1, STARTWERT_ZIEL_2)
    zl = ziele or ZIELE
    am = am or GESETZT_AM
    neu = NEU_NACH_SETZEN if neu is None else neu
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    werte = ', '.join(f"({zid}, {kid}, {sq(m)}, {JETZT[zid]}, {sq(am[zid])})" for zid, kid, m in zl)
    gl = f"round({TAGE} * ({LW}::numeric / 7), 2)"   # 63,57 wie api.schule_ziel_setzen
    s = f"""-- ZD-S3b – Grundtempo aus dem offenen Bestand beim Setzen des Ziels ({titel}).
-- Startwerte (Konstanten c_startwert_ziel_1/_2) = offener Bestand beim Setzen (ziel.am), BELEGT durch die Gegenprüfung 1365 (Werkstatt-Urteil):
--   Ziel 1 / Kind-ID 1: 147 (Einheit 41 damals 1 von 7 gelandet, Einheit 44 14 von 14) -> 147 ÷ 63,57 = 2,312360
--   Ziel 2 / Kind-ID 2: 171 (Einheit 93 damals 3 von 8 gelandet, erster erfolgreicher Flugtest nach dem Setzen) -> 171 ÷ 63,57 = 2,689888
--   gesetzt am 2026-12-01 13:54 UTC (02.12. 00:24 Ortszeit), vor jedem Lernen; 63,57 = {TAGE} Tage ohne Pause × {LW}/7.
-- Die Nachrechnung aus dem heutigen Katalog ist NUR Plausibilität (kein Abbruchgrund): Seit dem Setzen kamen Etappen hinzu (LUECKEN58:
--   {', '.join(neu) or '–'}); einen Anlagezeitpunkt je Etappe gibt es im Schema nicht. Gemeldet werden heute nachgerechnet (mit Differenz)
--   und „Katalog beim Setzen“ (heute ohne diese Etappen).
-- Harte Bindungen (nach der Sperre geprüft): genau zwei Ziele, Ziel-/Kind-IDs 1/1 und 2/2, Fingerabdruck der Bedingungen, ziel.am (Minute, UTC),
--   Start {TAG}, Zieldatum {ZIELDATUM}, {LW} Lerntage je Woche, grund_tag {TAG}, grund_lerntage 63,57, {TAGE} Tage ohne Pause (keine aktive Pause),
--   Basis bisher {JETZT[1]}/{JETZT[2]} (alt -> ändern) oder schon Startwert (neu -> nichts); sonst Abbruch.
-- Sperren: zuerst schule.lernender 1, dann 2 (for update) – wie der reguläre Ziel-Schreibweg (api.schule_ziel_setzen, ziel_pflegen); erst danach lesen.
--   Läuft gleichzeitig ein Setzen, wartet das Paket höchstens 3 s (lock_timeout, dann Abbruch) und liest danach den neuen Stand.
-- Cache (schule.ziel_cache) NULL-sicher geprüft (Ziel-ID, offen_am_start, Tempo, Lerntage); fehlt er oder widerspricht er: gezielt pflegen, erneut prüfen.
-- Erzeugt von tools/tests/zd_s3b_einspielen.py – nicht von Hand ändern. Test: tools/tests/zd_s3b_test.py. Lese-Abfrage: tools/tests/aus/zd_s3b_startstand_lesen.sql.
-- Keine Funktion, keine Spalte, kein Trigger. Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
do $zd3b$
declare
  c_startwert_ziel_1 constant text := {sq(str(s1))};   -- Ziel-ID 1 / Kind-ID 1 (Beleg 1365)
  c_startwert_ziel_2 constant text := {sq(str(s2))};   -- Ziel-ID 2 / Kind-ID 2 (Beleg 1365)
  fehler text[] := '{{}}'; r record; n_alt int := 0; n_neu int := 0; n_upd int; v_kurz text := ''; v_plaus text := ''; v_vorher jsonb := '{{}}'::jsonb; v_a jsonb;
  n int := 0; v_soll int; v_start int[]; v_ok boolean; v_gepflegt text := '';
begin
  if c_startwert_ziel_1 !~ '^[0-9]{{1,4}}$' or c_startwert_ziel_2 !~ '^[0-9]{{1,4}}$' then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: Startwerte nicht eingetragen (c_startwert_ziel_1 = %, c_startwert_ziel_2 = %).',
      c_startwert_ziel_1, c_startwert_ziel_2; end if;
  v_start := array[c_startwert_ziel_1::int, c_startwert_ziel_2::int];
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if current_setting('transaction_isolation') <> 'read committed' then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: nur unter read committed (jede Prüfung liest nach der Sperre den neuesten Stand)'; end if;
  if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name = 'grund_offen') then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: ZD-S3 fehlt (schule.ziel.grund_offen)'; end if;
  -- 1. Sperren wie der reguläre Ziel-Schreibweg, feste Reihenfolge – VOR jeder Prüfung
  perform 1 from schule.lernender where id = 1 for update;
  if not found then raise exception 'ZD-S3b ABBRUCH – nichts geändert: Kind-ID 1 fehlt'; end if;
  perform 1 from schule.lernender where id = 2 for update;
  if not found then raise exception 'ZD-S3b ABBRUCH – nichts geändert: Kind-ID 2 fehlt'; end if;
  -- 2. Bindung und Weiche (nach der Sperre)
  if (select count(*) from schule.ziel z where z.status <> 'abgeloest') <> {len(ZIELE)} then
    fehler := fehler || format('erwartet genau die %s belegten Ziele, gefunden %s', {len(ZIELE)}, (select count(*) from schule.ziel z where z.status <> 'abgeloest')); end if;
  for r in select z.*, w.kind, w.bed, w.jetzt, w.am_min
             from schule.ziel z left join (values {werte}) w(ziel, kind, bed, jetzt, am_min) on w.ziel = z.id
            where z.status <> 'abgeloest' order by z.id loop
    if r.kind is null or r.kind <> r.lernender_id or r.status <> 'aktiv' or r.start_tag <> date '{TAG}' or r.zieldatum <> date '{ZIELDATUM}'
       or r.lerntage_woche <> {LW} or md5(r.bedingungen::text) <> r.bed or r.grund_tag is distinct from date '{TAG}'
       or r.grund_lerntage is distinct from {gl} or to_char(r.am at time zone 'UTC', 'YYYY-MM-DD HH24:MI') <> r.am_min then
      fehler := fehler || format('Ziel %s (Kind-ID %s) ist nicht eines der belegten Ziele 1/1, 2/2 oder weicht ab (gesetzt %s UTC, Zieldatum %s)', r.id, r.lernender_id,
                                 to_char(r.am at time zone 'UTC', 'YYYY-MM-DD HH24:MI'), r.zieldatum); continue; end if;
    if exists (select 1 from schule.pause p where p.lernender_id = r.lernender_id and p.geloescht_am is null)
       or schule.ziel_freie_tage(r.start_tag, r.zieldatum, '{{}}'::datemultirange) <> {TAGE} then
      fehler := fehler || format('Ziel %s: aktive Pause oder nicht {TAGE} Tage ohne Pause', r.id); continue; end if;
    v_soll := v_start[r.id];
    if r.grund_offen = v_soll and r.grund_tempo = v_soll::numeric * 7 / ({TAGE} * {LW}) then n_neu := n_neu + 1;                       -- schon neu
    elsif r.grund_offen = r.jetzt and r.grund_tempo = r.jetzt::numeric * 7 / ({TAGE} * {LW}) then n_alt := n_alt + 1;                  -- alt (Abendwert)
    else fehler := fehler || format('Ziel %s: Grundtempo-Basis %s (Tempo %s) weder alt (%s) noch neu (%s)', r.id, r.grund_offen, round(r.grund_tempo, 6), r.jetzt, v_soll); end if;
    v_vorher := v_vorher || jsonb_build_object(r.lernender_id::text, (select jsonb_build_object('prognose', a->>'prognose_datum', 'lage', a->>'lage') from (select schule.ziel_abruf(r.lernender_id) a) q));
    n := n + 1;
  end loop;
  if n <> {len(ZIELE)} and cardinality(fehler) = 0 then fehler := fehler || format('erwartet die %s belegten Ziele, gefunden %s', {len(ZIELE)}, n); end if;
  if cardinality(fehler) > 0 then raise exception 'ZD-S3b ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- 3. Plausibilität (KEIN Abbruchgrund): Nachrechnung heute und mit dem Katalog beim Setzen
  for r in with {fluege(neu)} select * from rs order by 1 loop
    v_plaus := v_plaus || format('; Z%s heute %s (%s), damals %s, neu %s', r.ziel_id, r.offen_start,
                                 case when r.offen_start >= v_start[r.ziel_id] then '+' else '' end || (r.offen_start - v_start[r.ziel_id]), r.offen_start_katalog_damals,
                                 (select coalesce(string_agg(x, ' '), '–') from jsonb_array_elements_text(r.neu_nach_setzen) x));
  end loop;
  -- 4. Ändern (nur alt), mit denselben Bindungen in der Bedingung; genau die erwartete Zahl Zeilen
  if n_alt > 0 then
    update schule.ziel z set grund_offen = v_start[z.id], grund_tempo = v_start[z.id]::numeric * 7 / ({TAGE} * {LW})
     where z.status = 'aktiv' and z.zieldatum = date '{ZIELDATUM}' and z.lerntage_woche = {LW} and z.start_tag = date '{TAG}'
       and ((z.id = 1 and z.lernender_id = 1 and z.grund_offen = {JETZT[1]}) or (z.id = 2 and z.lernender_id = 2 and z.grund_offen = {JETZT[2]}));
    get diagnostics n_upd = row_count;
    if n_upd <> n_alt then raise exception 'ZD-S3b ABBRUCH – nichts geändert: % statt % Ziele geändert', n_upd, n_alt; end if;
    v_kurz := 'geändert (' || n_alt || ' Ziele)';
  else
    v_kurz := 'schon berichtigt, nichts geändert';
  end if;
  -- 5. Cache NULL-sicher prüfen; beim Ändern, fehlend oder widersprüchlich: gezielt pflegen und erneut prüfen
  for r in select z.id, z.lernender_id, z.grund_offen, z.grund_tempo, z.grund_lerntage from schule.ziel z where z.status <> 'abgeloest' order by z.id loop
    for i in 1..2 loop
      select c.ziel_id is not distinct from r.id
             and (c.ergebnis->'grundtempo'->>'offen_am_start')::int is not distinct from v_start[r.id]
             and (c.ergebnis->'grundtempo'->>'etappen_je_lerntag')::numeric is not distinct from round(v_start[r.id]::numeric * 7 / ({TAGE} * {LW}), 6)
             and (c.ergebnis->'grundtempo'->>'lerntage')::numeric is not distinct from r.grund_lerntage
             and (c.ergebnis->'grundtempo'->>'gespeichert')::boolean is not distinct from true
        into v_ok from schule.ziel z left join schule.ziel_cache c on c.lernender_id = z.lernender_id where z.id = r.id;
      exit when v_ok and not (i = 1 and n_alt > 0);
      if i = 2 then raise exception 'ZD-S3b ABBRUCH – nichts geändert: Cache von Ziel % nach dem Pflegen nicht stimmig', r.id; end if;
      perform schule.ziel_pflegen(r.lernender_id);
      if n_alt = 0 then v_gepflegt := v_gepflegt || ' ' || r.lernender_id; end if;
    end loop;
  end loop;
  if v_gepflegt <> '' then v_kurz := v_kurz || '; Cache gepflegt (Kind-ID' || v_gepflegt || ')'; end if;
  -- 6. Endkontrolle: genau zwei Ziele, Werte angekommen, Abruf aus dem Cache
  if (select count(*) from schule.ziel z where z.status <> 'abgeloest') <> {len(ZIELE)}
     or (select count(*) from schule.ziel z where z.status <> 'abgeloest' and z.id in (1, 2) and z.grund_offen = v_start[z.id]
            and z.grund_tempo = v_start[z.id]::numeric * 7 / ({TAGE} * {LW})) <> {len(ZIELE)} then
    raise exception 'ZD-S3b ABBRUCH – nichts geändert: Endkontrolle – nicht genau zwei berichtigte Ziele'; end if;
  for r in select z.id, z.lernender_id, z.grund_offen, z.grund_tempo from schule.ziel z where z.status <> 'abgeloest' order by z.id loop
    v_a := schule.ziel_abruf(r.lernender_id);
    if (v_a->>'ziel_id')::bigint is distinct from r.id or (v_a->'grundtempo'->>'offen_am_start')::int is distinct from r.grund_offen or v_a->>'lage' is not distinct from 'wird_berechnet' then
      raise exception 'ZD-S3b ABBRUCH – nichts geändert: Ziel % nicht angekommen oder nicht gepflegt', r.id; end if;
    v_kurz := v_kurz || format('; Kind-ID %s: %s = %s ÷ 63,57, Prognose %s/%s→%s/%s', r.lernender_id,
      replace(round(r.grund_tempo, 6)::text, '.', ','), r.grund_offen,
      coalesce(v_vorher->r.lernender_id::text->>'prognose', '–'), v_vorher->r.lernender_id::text->>'lage', coalesce(v_a->>'prognose_datum', '–'), v_a->>'lage');
  end loop;
  v_kurz := v_kurz || '. Nachrechnung (nur Plausibilität)' || v_plaus;
"""
    if probe:
        s += "  raise exception 'ZD-S3b PROBELAUF bestanden – %  ALLES zurückgerollt (nichts eingespielt)', left(v_kurz, 525);\n"
    else:
        s += "  raise notice 'ZD-S3b %', v_kurz;\n"
    return s + 'end $zd3b$;\n'


def dateien():
    return {AUS / 'zd_s3b_startstand_lesen.sql': lesen(), AUS / 'zd_s3b_einspielen.sql': paket(False), AUS / 'zd_s3b_probe.sql': paket(True)}


def main():
    if '--variante' in sys.argv:   # nur für Tests: Paket, Probe und Lese-Abfrage mit anderen Werten (JSON) in ein (temporäres) Verzeichnis, nie nach aus/
        import json
        i = sys.argv.index('--variante')
        v, ziel = json.loads(sys.argv[i + 1]), Path(sys.argv[i + 2]).resolve()
        assert ziel != AUS.resolve(), 'Varianten nicht in das ausgelieferte Verzeichnis schreiben'
        ziel.mkdir(parents=True, exist_ok=True)
        zl = [(1, 1, v['m1']), (2, 2, v['m2'])]
        am = {1: v['am1'], 2: v['am2']} if 'am1' in v else None
        neu = v.get('neu')
        (ziel / 'zd_s3b_einspielen.sql').write_text(paket(False, (v['s1'], v['s2']), zl, am, neu), encoding='utf-8')
        (ziel / 'zd_s3b_probe.sql').write_text(paket(True, (v['s1'], v['s2']), zl, am, neu), encoding='utf-8')
        (ziel / 'zd_s3b_startstand_lesen.sql').write_text(lesen(neu), encoding='utf-8')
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
