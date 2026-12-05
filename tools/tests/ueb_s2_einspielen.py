"""UEB-S2 – Überblick Stufe 2 (nur lesen, nur Eltern/Lehrer): setzt UEB-S1 voraus und erweitert die Antwort von api.schule_reise_karte (die selbst NICHT angefasst wird).

Neu in wdh_matrix je Etappe: fragen/fragen_falsch/fragen_tipp je Wiederholung (aus karte_stand.wdh_fragen, WDH-R2), weg je bestandener Wiederholung (runde|misch|test|null),
  aufgaben_danach/fehler_danach MIT Flugtest- und Korrekturaufgaben (pool test, korrektur) und getrennt aufgaben_danach_test/fehler_danach_test, landung_alte_regel,
  loesungen_bei_landung, loesungen_ziel_heute, wdh_test_spruenge; oben in wdh_matrix: fragen_ab. In wdh_tage: schleifen_anzahl (echt) und schleifen[] (höchstens 20).

Wie (Entscheidung): NUR schule.ueb_s1_karte(boolean, bigint) wird ersetzt (fester Anknüpfungspunkt der api seit UEB-S1; die api bleibt Byte für Byte). Die S1-Funktionen
  ueb_s1_etappen, ueb_s1_wdh_tage, ueb_s1_r3 bleiben unberührt und ungenutzt-nutzbar (ueb_s2_wdh_tage ruft ueb_s1_wdh_tage auf und setzt die Schleifen dazu).
  Neue Funktionen: schule.ueb_s2_spruenge, ueb_s2_etappen, ueb_s2_schleifen, ueb_s2_wdh_tage, ueb_s2_karte (alle nur lesend, jit off, Rechte wie S1).
  Rücknahme: stellt NUR ueb_s1_karte im UEB-S1-Wortlaut wieder her (kein DROP); ueb_s2_* bleiben ungenutzt.
Bindung: ueb_s1_etappen / ueb_s1_wdh_tage / ueb_s1_r3 müssen genau im UEB-S1-Stand sein (md5(prosrc) aus ueb_s1_einspielen.py), ueb_s1_karte im S1- oder S2-Stand; sonst Abbruch.

Erzeugt: supabase/migrations/20270101_ueb_s2.sql = tools/tests/aus/ueb_s2_einspielen.sql, ueb_s2_probe.sql (rollt ALLES zurück), ueb_s2_ruecknahme.sql, ueb_s2_lesen.sql (nur SELECT)
Aufruf:  python3 -I tools/tests/ueb_s2_einspielen.py [--pruefen] [--fragen-ab JJJJ-MM-TT] [--weg-ab JJJJ-MM-TTTHH:MM:SS.ffffffZ]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import ueb_s1_einspielen as E1  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20270101_ueb_s2.sql'
API = E1.API
WEG_AB = '2026-12-05T06:31:42.996498Z'   # WDH-R2 wirksam (live: Änderung 489, 2026-12-05 06:31:42.996498 UTC); weg nur für Landungen DANACH; --weg-ab ändert es
FRAGEN_AB = '2026-12-05'   # ab hier zählt WDH-R2 (laut Auftrag: 5.12.2026 abends); --fragen-ab ändert es
sq = E1.sq
md5 = E1.md5


def sub(text, alt, neu, n=1):
    assert text.count(alt) == n, (alt[:80], text.count(alt))
    return text.replace(alt, neu)


# ---------------------------------------------------------------------------------------------------------------------------------------------
SPR = ('schule.ueb_s2_spruenge(bigint)',
       "create or replace function schule.ueb_s2_spruenge(p_l bigint)\n returns jsonb language plpgsql stable set search_path to '' set jit to 'off'\n", """
-- UEB-S2: Belege für die Herkunft einer bestandenen Wiederholung: {"s": {"<einheit_id>:<lernziel>": [Zeitpunkte]} oder null, "a": ["<einheit_id>:<lernziel>", …] oder null}.
--   s = Flugtest-Sprünge aus schule.wdh_test_sprung (WD-6: je Testsitzung und Etappe höchstens eine Buchung durch eine richtige Testaufgabe; die Zeile entsteht nur, wenn wirklich
--       gebucht wurde; am = Zeitpunkt der Buchung); null, wenn die Tabelle (oder testsitzung) fehlt.
--   rw0 = heutiger Wert der Regel wdh_rueckfall (0 = kein Rückfall, WDH-R2; 1 = alte Rückfallregel); rp = Änderungsprotokoll dieser Regel aus schule.regel_protokoll (EINST-S1: am, alt, neu) oder null, wenn es das nicht gibt.
--   a = Etappen, die schon einmal abgelegt waren (schule.abgelegt, bezug etappe:<einheit>:<lernziel>; bleibt auch, wenn die Etappe später per Rückfall wieder in den Takt kam); null, wenn die Tabelle fehlt.
declare v jsonb; w jsonb; rp jsonb;
begin
  if to_regclass('schule.regel_protokoll') is not null then
    execute $q$select coalesce(jsonb_agg(jsonb_build_object('am', p.am, 'alt', p.alt, 'neu', p.neu) order by p.am), '[]'::jsonb) from schule.regel_protokoll p where p.schluessel = 'wdh_rueckfall'$q$ into rp;
  end if;
  if to_regclass('schule.wdh_test_sprung') is not null and to_regclass('schule.testsitzung') is not null then
    execute $q$select coalesce(jsonb_object_agg(q.k, q.t), '{}'::jsonb) from (
                 select s.einheit_id::text || ':' || s.lernziel k, jsonb_agg(s.am order by s.am) t
                   from schule.wdh_test_sprung s join schule.testsitzung ts on ts.id = s.testsitzung_id where ts.lernender_id = $1 group by 1) q$q$ into v using p_l;
  end if;
  if to_regclass('schule.abgelegt') is not null then
    execute $q$select coalesce(jsonb_agg(substring(g.bezug from 8)), '[]'::jsonb) from schule.abgelegt g where g.lernender_id = $1 and g.bezug like 'etappe:%'$q$ into w using p_l;
  end if;
  return jsonb_build_object('s', v, 'a', w, 'rw0', schule.wd_regel('wdh_rueckfall', 0), 'rp', rp);
end;
""", 'UEB-S2: Belege für die Herkunft bestandener Wiederholungen (Flugtest-Sprünge, schon abgelegt gewesen) (nur lesen)')

def etappen_bauen():
    global WEG_AB
    src = '_e = E1.ETAPPEN[2]\n_e = sub(_e, "  -- UEB-S1: je Etappe, die sitzt", """  -- UEB-S2 (gegenüber UEB-S1 geändert/neu, alles andere wörtlich wie S1):\n  --   aufgaben_danach/fehler_danach zählen jetzt auch Flugtest- und Korrekturaufgaben (pool test, korrektur; Zuordnung wie Übungsaufgaben: aufgabe.einheit_id + variante_gruppe = lernziel,\n  --   Versuche mit oder ohne Testsitzung) seit der ersten Landung; Fehler = nicht richtig (bei Testsitzung gibt es keine Wertung „falsch“: schule.versuch_wertung liefert dort „test“); dazu getrennt aufgaben_danach_test/fehler_danach_test (nur dieser Teil). Knobel (bonus), Sicherung, Expeditionen nicht.\n  --   wdh[]: fragen/fragen_falsch/fragen_tipp aus karte_stand.wdh_fragen für den Buchstaben (nur wenn dort gezählt wurde, sonst null; die Zahlen werden nie zurückgesetzt, gelten also über alle\n  --   Landungen); weg = runde|misch|test|null (nur bestandene) NUR dort, wo die Position zeitlich belegt ist: Sprung-Zeiten (wdh_test_sprung) gegen wdh_erlass.am; Positionen vor dem Vermerk = Sprünge,\n  --   die Position des Vermerks = dessen weg, spätere nur \'test\', wenn alle weiteren bestandenen Positionen Sprünge waren; nie bei R1, R3-Rückgabe, Fehlstart, wieder aufgegangen, gesetzt, Rückfall.\n  --   landung_alte_regel: selbst gelandet (nicht gesetzt) mit weniger eigenen Lösungen (karte_stand.gezaehlt bis zur Landung) als schule.karte_ziel heute verlangt; bei wieder gelandeten nur true, sonst null.\n  -- UEB-S1: je Etappe, die sitzt""")\n_e = sub(_e, "returns jsonb", "returns jsonb") if False else _e\n# z-CTE\ni = _e.index("  z as (\\n"); j = _e.index("  r3 as (")\nZ = """  z as (\n    select g.einheit_id, g.lernziel,\n           count(*) filter (where a.pool = \'uebung\' and v.testsitzung_id is null and v.am <= g.l_zeit and not v.misch and coalesce(v.anlauf, 1) <> 2)::int ab,\n           count(*) filter (where a.pool = \'uebung\' and v.testsitzung_id is null and v.am <= g.l_zeit and not v.misch and not v.richtig and schule.versuch_wertung(v) = \'falsch\')::int fb,\n           count(*) filter (where a.pool = \'uebung\' and v.testsitzung_id is null and v.am > g.l_zeit and coalesce(v.anlauf, 1) <> 2)::int ad,\n           count(*) filter (where a.pool = \'uebung\' and v.testsitzung_id is null and v.am > g.l_zeit and not v.richtig and schule.versuch_wertung(v) = \'falsch\')::int fd,\n           count(*) filter (where a.pool in (\'test\', \'korrektur\') and v.am > g.l_zeit and coalesce(v.anlauf, 1) <> 2)::int adt,\n           count(*) filter (where a.pool in (\'test\', \'korrektur\') and v.am > g.l_zeit and coalesce(v.anlauf, 1) <> 2 and not v.richtig and (v.testsitzung_id is not null or schule.versuch_wertung(v) = \'falsch\'))::int fdt\n      from g join schule.aufgabe a on a.einheit_id = g.einheit_id and a.variante_gruppe = g.lernziel and a.pool in (\'uebung\', \'test\', \'korrektur\')\n             join schule.versuch v on v.aufgabe_id = a.id and v.lernender_id = p_l\n     group by g.einheit_id, g.lernziel),\n"""\n_e = _e[:i] + Z + _e[j:]\n_e = sub(_e, "  r3 as (select schule.ueb_s1_r3(p_l) m),\\n  r as (", "  r3 as (select schule.ueb_s1_r3(p_l) m),\\n  tsp as (select schule.ueb_s2_spruenge(p_l) m),\\n  r0 as (")\n_e = sub(_e, "coalesce(z.fb, 0) fb, coalesce(z.ad, 0) ad, coalesce(z.fd, 0) fd,",\n         "coalesce(z.fb, 0) fb, coalesce(z.ad, 0) ad, coalesce(z.fd, 0) fd, coalesce(z.adt, 0) adt, coalesce(z.fdt, 0) fdt,\\n"\n         "           (select count(*) from jsonb_each_text(case when jsonb_typeof(g.gezaehlt) = \'object\' then g.gezaehlt else \'{}\'::jsonb end) x\\n"\n         "             where case when x.value ~ \'^[0-9]{4}-[0-9]{2}-[0-9]{2}\' then x.value::timestamptz <= g.l_zeit else false end)::int n_at,\\n"\n         "           schule.karte_ziel(g.einheit_id, g.lernziel) ziel,\\n"\n         "           case when jsonb_typeof(tsp.m->\'s\') = \'object\' then (select coalesce(array_agg(x::timestamptz order by x::timestamptz), \'{}\'::timestamptz[])\\n"\n         "                  from jsonb_array_elements_text(coalesce(tsp.m->\'s\'->(g.einheit_id::text || \':\' || g.lernziel), \'[]\'::jsonb)) x where x::timestamptz > g.sitzt_am) end jt,\\n"\n         "           (jsonb_typeof(tsp.m->\'s\') = \'object\' and jsonb_typeof(tsp.m->\'a\') = \'array\' and not (tsp.m->\'a\' ? (g.einheit_id::text || \':\' || g.lernziel))) beleg_ok,\\n"\n         "           (jsonb_typeof(tsp.m->\'rp\') = \'array\' and (tsp.m->>\'rw0\')::int = 0 and not coalesce((select (q->\'neu\'->>\'w\') = \'1\' from jsonb_array_elements(case when jsonb_typeof(tsp.m->\'rp\') = \'array\' then tsp.m->\'rp\' else \'[]\'::jsonb end) q\\n"\n         "                                                      where (q->>\'am\')::timestamptz <= g.sitzt_am order by (q->>\'am\')::timestamptz desc limit 1), false)\\n"\n         "            and not exists (select 1 from jsonb_array_elements(case when jsonb_typeof(tsp.m->\'rp\') = \'array\' then tsp.m->\'rp\' else \'[]\'::jsonb end) q\\n"\n         "                             where (q->>\'am\')::timestamptz > g.sitzt_am and (q->\'alt\'->>\'w\' = \'1\' or q->\'neu\'->>\'w\' = \'1\'))) rf_ok,")\n_e = sub(_e, "left join z on z.einheit_id = g.einheit_id and z.lernziel = g.lernziel cross join r3)",\n         """left join z on z.einheit_id = g.einheit_id and z.lernziel = g.lernziel cross join r3 cross join tsp),\n  r1 as (   -- Weg der Wiederholung nur dort, wo die Position zeitlich belegt ist: nicht Rückwirkung (R1), keine R3-Rückgabe, nicht wieder aufgegangen, nicht gesetzt, nie abgelegt gewesen\n            -- (Rückfall), Belege lesbar, Landung NACH WDH-R2 (WEG_AB, davor kann ein Stufenverlust nach der alten Rückfallregel Sprünge und Aufstiege vertauschen), Rückfallregel (wdh_rueckfall)\n            -- seit der Landung nie an (rf_ok: heute 0 und laut Protokoll keine 1-Phase seit der Landung). Zeitpunkt der ersten fälligen Wiederholung = wdh_erlass.am.\n    select r0.*, cardinality(r0.jt) nt,\n           (not r0.rw and r0.ret = 0 and not r0.wieder and not r0.gesetzt and r0.beleg_ok and r0.rf_ok and r0.sitzt_am > timestamptz \'@@WEG_AB@@\') wok,\n           case when jsonb_typeof(r0.wdh_erlass) = \'object\' and (r0.wdh_erlass->>\'am\') ~ \'^[0-9]{4}-[0-9]{2}-[0-9]{2}\' then (r0.wdh_erlass->>\'am\')::timestamptz end e_am\n      from r0),\n  r2 as (\n    select r1.*,\n           (select count(*) from unnest(r1.jt) t where r1.e_am is not null and t < r1.e_am - interval \'1 second\')::int jk,\n           (select count(*) from unnest(r1.jt) t where r1.e_am is not null and abs(extract(epoch from t - r1.e_am)) <= 1)::int j0,\n           (select count(*) from unnest(r1.jt) t where r1.e_am is not null and t > r1.e_am + interval \'1 second\')::int ja\n      from r1),\n  r as (\n    select r2.*,\n           -- Fall 1: noch keine fällige Wiederholung (kein Vermerk): jede bestandene Position kam durch einen Sprung, wenn Sprünge = bestandene Positionen\n           (r2.wok and r2.wdh_erlass is null and r2.passed > 0 and r2.nt = r2.passed) w_all,\n           -- Fall 2: Vermerk der ersten fälligen Wiederholung, bestanden (kein Fehlstart): davor nur Sprünge (jk Positionen), dann die Buchung des Vermerks (checkin/misch/test),\n           --   danach Sprünge nur, wenn ALLE weiteren bestandenen Positionen Sprünge waren (reihenfolgeunabhängig)\n           case when r2.wok and jsonb_typeof(r2.wdh_erlass) = \'object\' and (r2.wdh_erlass->>\'bestanden\') = \'true\' and r2.e_am is not null\n                     and case r2.wdh_erlass->>\'weg\' when \'checkin\' then r2.j0 = 0 when \'misch\' then r2.j0 = 0 when \'test\' then r2.j0 = 1 else false end\n                     and (r2.erl_n = 0 or r2.jk = 0) and r2.passed >= r2.jk + 1 + r2.erl_n then r2.jk end w_k,\n           case r2.wdh_erlass->>\'weg\' when \'checkin\' then \'runde\' when \'misch\' then \'misch\' when \'test\' then \'test\' end w_pos\n      from r2)""")\n# Ausgabe\n_alt_w = _e[_e.index("             \'aufgaben_danach\', r.ad,"):_e.index("             \'erlass_genau\'")]\nFR = "case when jsonb_typeof(r.wdh_fragen) = \'object\' and r.wdh_fragen ? chr(65 + i) and jsonb_typeof(r.wdh_fragen->chr(65 + i)) = \'object\' then {x} end"\nneu_w = """             \'aufgaben_danach\', r.ad + r.adt,\n             \'fehler_danach\', r.fd + r.fdt,\n             \'aufgaben_danach_test\', r.adt,\n             \'fehler_danach_test\', r.fdt,\n             \'landung_alte_regel\', case when r.gesetzt or coalesce(r.gezaehlt, \'{}\'::jsonb) = \'{}\'::jsonb then null when r.n_at < r.ziel then true when r.wieder then null else false end,\n             \'loesungen_bei_landung\', case when r.gesetzt or r.wieder or coalesce(r.gezaehlt, \'{}\'::jsonb) = \'{}\'::jsonb then null else r.n_at end,\n             \'loesungen_ziel_heute\', r.ziel,\n             \'wdh_test_spruenge\', r.nt,\n             \'wdh\', (select jsonb_agg(jsonb_build_object(\'name\', chr(65 + i),\n                       \'fragen\', """ + FR.format(x="coalesce((r.wdh_fragen->chr(65 + i)->>\'richtig\')::int, 0) + coalesce((r.wdh_fragen->chr(65 + i)->>\'falsch\')::int, 0) + coalesce((r.wdh_fragen->chr(65 + i)->>\'tipp\')::int, 0)") + """,\n                       \'fragen_falsch\', """ + FR.format(x="coalesce((r.wdh_fragen->chr(65 + i)->>\'falsch\')::int, 0)") + """,\n                       \'fragen_tipp\', """ + FR.format(x="coalesce((r.wdh_fragen->chr(65 + i)->>\'tipp\')::int, 0)") + """,\n                       \'status\', s.st,\n                       \'weg\', case when s.st <> \'bestanden\' then null when r.w_all then \'test\'\n                                   when r.w_k is not null then case when i < r.w_k then \'test\' when i = r.w_k then r.w_pos\n                                                                    when i >= r.w_k + 1 + r.erl_n and r.ja > 0 and r.ja = r.passed - r.w_k - 1 - r.erl_n then \'test\' end end) order by i)\n                       from generate_series(0, 4) i cross join lateral (select case when i < r.passed then case when i >= r.ret and i >= r.erl_start and i < r.erl_start + r.erl_n then \'erlassen\' else \'bestanden\' end\n                                                                                    when i = r.passed then \'dran\' else \'spaeter\' end st) s),\n"""\n_e = _e.replace(_alt_w, neu_w)\nETAPPEN = (\'schule.ueb_s2_etappen(bigint)\', "create or replace function schule.ueb_s2_etappen(p_l bigint)\\n returns jsonb language sql stable set search_path to \'\' set jit to \'off\'\\n", _e,\n           \'UEB-S2: je Etappe wie UEB-S1, dazu Fragen und Weg je Wiederholung, Test-/Korrekturaufgaben danach, alte Landeregel (nur lesen)\')\n\n'
    ns = {'E1': E1, 'sub': sub, 'sq': sq, 'WEG_AB': WEG_AB}
    exec(src, ns)
    f, kopf, t, k = ns['ETAPPEN']
    assert t.count('@@WEG_AB@@') == 1
    return (f, kopf, t.replace('@@WEG_AB@@', WEG_AB), k)


SCHL = ('schule.ueb_s2_schleifen(bigint)',
        "create or replace function schule.ueb_s2_schleifen(p_l bigint)\n returns jsonb language sql stable set search_path to '' set jit to 'off'\n", """
  -- UEB-S2: Etappen in einer Schleife: für mindestens eine Wiederholung 3 oder mehr Fragen laut Zähler (richtig + falsch + tipp aus karte_stand.wdh_fragen) ODER wieder aufgegangen
  --   (geoeffnet_am gesetzt oder landung.wieder_gelandet), und NICHT abgelegt (abgelegt = gelandet, Stufe 4, kein wdh_ab/wdh_lerntage/faellig_am; eine gerade offene Etappe ist nicht abgelegt).
  --   {anzahl, liste [{einheit_id, lernziel, grund fragen|wieder_auf|beides, fragen_max}] höchstens 20, beides zuerst}. Der Zähler gilt seit WDH-R2 und wird nie zurückgesetzt.
  with s as (
    select ks.einheit_id, ks.lernziel,
           coalesce((select max(coalesce((x.value->>'richtig')::int, 0) + coalesce((x.value->>'falsch')::int, 0) + coalesce((x.value->>'tipp')::int, 0))
                       from jsonb_each(case when jsonb_typeof(ks.wdh_fragen) = 'object' then ks.wdh_fragen else '{}'::jsonb end) x where jsonb_typeof(x.value) = 'object'), 0) fmax,
           (ks.geoeffnet_am is not null or coalesce(ks.landung->>'wieder_gelandet', 'false') = 'true') wieder
      from schule.karte_stand ks
     where ks.lernender_id = p_l and not (ks.sitzt and ks.wdh_ab is null and ks.wdh_lerntage is null and ks.faellig_am is null and ks.wdh_stufe >= 4)),
  t as (select s.*, case when s.fmax >= 3 and s.wieder then 'beides' when s.fmax >= 3 then 'fragen' else 'wieder_auf' end grund from s where s.fmax >= 3 or s.wieder)
  select jsonb_build_object('anzahl', (select count(*) from t),
           'liste', coalesce((select jsonb_agg(jsonb_build_object('einheit_id', q.einheit_id, 'lernziel', q.lernziel, 'grund', q.grund, 'fragen_max', q.fmax) order by q.o, q.einheit_id, q.lernziel)
                                from (select t.*, case t.grund when 'beides' then 0 else 1 end o from t order by case t.grund when 'beides' then 0 else 1 end, t.einheit_id, t.lernziel limit 20) q), '[]'::jsonb));
""", 'UEB-S2: Etappen in einer Schleife (3 oder mehr Fragen je Wiederholung oder wieder aufgegangen, nicht abgelegt) (nur lesen)')

TAGE = ('schule.ueb_s2_wdh_tage(bigint)',
        "create or replace function schule.ueb_s2_wdh_tage(p_l bigint)\n returns jsonb language sql stable set search_path to '' set jit to 'off'\n", """
  -- UEB-S2: wdh_tage von UEB-S1 (unverändert) mit echtem schleifen_anzahl und schleifen[] (höchstens 20) aus schule.ueb_s2_schleifen.
  with s as materialized (select schule.ueb_s2_schleifen(p_l) v)
  select schule.ueb_s1_wdh_tage(p_l) || jsonb_build_object('schleifen_anzahl', s.v->'anzahl', 'schleifen', s.v->'liste') from s;
""", 'UEB-S2: Wiederholungs-Leiste wie UEB-S1 mit Schleifen (nur lesen)')


def karte2():
    k = E1.KARTE[2]
    k = sub(k, "-- UEB-S1: die Reisekarte des Kindes;", "-- UEB-S2 (wie UEB-S1, mit ueb_s2_etappen/ueb_s2_wdh_tage und wdh_matrix.fragen_ab): die Reisekarte des Kindes;")
    k = sub(k, "m := schule.ueb_s1_etappen(p_l);", "m := schule.ueb_s2_etappen(p_l);")
    k = sub(k, "jsonb_build_object('etappen', coalesce(m->(schule.thema_einheit((f->>'thema_id')::bigint))::text, '[]'::jsonb))",
            "jsonb_build_object('etappen', coalesce(m->(schule.thema_einheit((f->>'thema_id')::bigint))::text, '[]'::jsonb), 'fragen_ab', " + sq(FRAGEN_AB) + ", 'weg_ab', " + sq(WEG_AB) + ")")
    k = sub(k, "schule.ueb_s1_wdh_tage(p_l)", "schule.ueb_s2_wdh_tage(p_l)")
    return k


def aus_text():
    return None


KARTE2 = ('schule.ueb_s2_karte(boolean, bigint)',
          "create or replace function schule.ueb_s2_karte(p_leiter boolean, p_l bigint)\n returns jsonb language plpgsql stable set search_path to '' set jit to 'off'\n", None,
          'UEB-S2: Reisekarte mit wdh_matrix (mit Fragen, Weg, alter Regel) und wdh_tage (mit Schleifen), nur für Eltern/Lehrer (nur lesen)')
KARTE_ALT = E1.KARTE   # ueb_s1_karte im UEB-S1-Wortlaut (Rücknahme und Ausgangsstand)


def baue():
    global KARTE2, NEU, KARTE_NEU, FRAGEN_AB, WEG_AB, ETAPPEN
    k2 = (KARTE2[0], KARTE2[1], karte2(), KARTE2[3])
    KARTE2 = k2
    # ueb_s1_karte (neu) delegiert nur
    KARTE_NEU = (E1.KARTE[0], E1.KARTE[1], "\n-- UEB-S2: die Reisekarte kommt jetzt aus schule.ueb_s2_karte (UEB-S1-Wortlaut: siehe Rücknahme). Rechte wie bisher: nur wenn p_leiter.\nbegin\n  return schule.ueb_s2_karte(p_leiter, p_l);\nend;\n",
                 'UEB-S2: leitet an schule.ueb_s2_karte weiter (UEB-S1: Reisekarte mit wdh_matrix und wdh_tage, nur für Eltern/Lehrer)')
    ETAPPEN = etappen_bauen()
    NEU = [SPR, ETAPPEN, SCHL, TAGE, KARTE2]


baue()
S1_STAND = E1.stand()   # md5(prosrc) der UEB-S1-Funktionen
KARTE_ALT_MD5 = md5(E1.KARTE[2])


def stand():
    return {f: md5(t) for f, _, t, _ in NEU}


def neu_karte_md5():
    return md5(KARTE_NEU[2])


FUNKTIONEN_S1_FEST = ['schule.ueb_s1_etappen(bigint)', 'schule.ueb_s1_wdh_tage(bigint)', 'schule.ueb_s1_r3(bigint)']
KARTE1 = E1.KARTE[0]
VORAUS_F = [API, 'schule.reise_karte(bigint)', 'schule.karte_ziel(bigint, text)', 'schule.versuch_wertung(schule.versuch)', 'schule.thema_einheit(bigint)', 'schule.ist_leiter(text)',
            'schule.karte_wdh_in(schule.karte_stand)'] + FUNKTIONEN_S1_FEST + [KARTE1]
VORAUS_S = [('karte_stand', c) for c in ('gezaehlt', 'wdh_fragen', 'geoeffnet_am', 'landung', 'wdh_erlass', 'eigene_loesungen')] + [('aufgabe', c) for c in ('pool', 'variante_gruppe', 'einheit_id')] + \
           [('versuch', c) for c in ('anlauf', 'richtig', 'am', 'testsitzung_id')] + \
           [('regel_protokoll', c) for c in ('am', 'schluessel', 'alt', 'neu')]


def norm(v):
    """SQL-Ausdruck: die ganze Antwort v, normalisiert: ohne die in UEB-S2 bewusst geänderten/neuen Felder (an allen Stellen), sonst unverändert (zum Vergleich mit der UEB-S1-Antwort)."""
    neu = ['aufgaben_danach', 'fehler_danach', 'aufgaben_danach_test', 'fehler_danach_test', 'landung_alte_regel', 'loesungen_bei_landung', 'loesungen_ziel_heute', 'wdh_test_spruenge']
    et = (f"(select coalesce(jsonb_agg(((e - array[{', '.join(sq(x) for x in neu)}, 'wdh']) || jsonb_build_object('wdh', (select jsonb_agg(w - array['fragen', 'fragen_falsch', 'fragen_tipp', 'weg'] order by o) "
          f"from jsonb_array_elements(e->'wdh') with ordinality qw(w, o)))) order by eo), '[]'::jsonb) from jsonb_array_elements(coalesce(f->'wdh_matrix'->'etappen', '[]'::jsonb)) with ordinality qe(e, eo))")
    return (f"jsonb_set(jsonb_set({v}, '{{wdh_tage}}', coalesce(({v}->'wdh_tage') - array['schleifen_anzahl', 'schleifen'], 'null'::jsonb)), '{{kontinente}}', "
            f"(select coalesce(jsonb_agg(case when jsonb_typeof(k->'fluege') = 'array' then jsonb_set(k, '{{fluege}}', (select coalesce(jsonb_agg(case when f ? 'wdh_matrix' "
            f"then jsonb_set(f, '{{wdh_matrix}}', jsonb_build_object('etappen', {et})) else f end order by fo), '[]'::jsonb) from jsonb_array_elements(k->'fluege') with ordinality q(f, fo))) else k end order by ko), '[]'::jsonb) "
            f"from jsonb_array_elements({v}->'kontinente') with ordinality p(k, ko)))")


def flach(v):
    return (f"select f->>'thema_id' t, e->>'lernziel' lz, e from jsonb_array_elements({v}->'kontinente') k, jsonb_array_elements(k->'fluege') f, "
            f"jsonb_array_elements(coalesce(f->'wdh_matrix'->'etappen', '[]'::jsonb)) e")


def paket(probe):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- UEB-S2 – Überblick Stufe 2: Fragen/Weg je Wiederholung, Test- und Korrekturaufgaben „danach“, alte Landeregel, Schleifen ({titel}). Setzt UEB-S1 voraus.
-- Erzeugt von tools/tests/ueb_s2_einspielen.py – nicht von Hand ändern. Test: tools/tests/ueb_s2_test.py. Schnittstelle: inhalte/plan/ueb-s2-schnittstelle.md.
-- Neu (nur lesen, jit off): """ + ', '.join(f'{f} (md5 {st[f]})' for f in st) + f"""
-- Ersetzt GENAU EINE Funktion: schule.ueb_s1_karte(boolean, bigint) – md5 {KARTE_ALT_MD5} (UEB-S1) -> {neu_karte_md5()} (leitet an ueb_s2_karte weiter).
-- api.schule_reise_karte und alle UEB-S1-Funktionen außer ueb_s1_karte bleiben Byte für Byte unberührt; schule.reise_karte, schreibende Funktionen, Regeln und die Edge ebenso.
-- Bindung: ueb_s1_etappen {S1_STAND['schule.ueb_s1_etappen(bigint)']}, ueb_s1_wdh_tage {S1_STAND['schule.ueb_s1_wdh_tage(bigint)']}, ueb_s1_r3 {S1_STAND['schule.ueb_s1_r3(bigint)']} (md5(prosrc), UEB-S1-Stand);
--   ueb_s1_karte im UEB-S1- oder UEB-S2-Stand; jeder andere Stand: Abbruch ohne Änderung.
-- MD5 IN DIESEM PAKET = md5(prosrc) (Quelltext zwischen den Dollarzeichen), NICHT md5(pg_get_functiondef) (mit Kopf; anderer Wert). Probe/Einspielen melden beide Werte vorher -> nachher.
-- Weiche: alles alt -> einbauen; alles neu -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Kein DROP, kein DELETE, kein Trigger, keine Daten geändert.
do $ub2$
declare fehler text[] := '{{}}'; zs text[] := '{{}}'; zk text; d text; r record; v_kurz text := ''; n_alt int; n_neu int; v_msg text; v_api0 text; v_kf0 text; v_kp0 text;
  v_vor jsonb := '{{}}'::jsonb; v_s1 jsonb; v_s2 jsonb; v_kind jsonb; v_t jsonb; v_bad int; v_et int; v_zd int; v_alt int; v_tst int; v_vorhanden boolean;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array[{', '.join(sq(f) for f in VORAUS_F)}] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if exists (select 1 from (values {', '.join(f"({sq(t)}, {sq(c)})" for t, c in VORAUS_S)}) c(t, s)
              where not exists (select 1 from information_schema.columns x where x.table_schema = 'schule' and x.table_name = c.t and x.column_name = c.s)) then
    fehler := fehler || text 'Voraussetzung fehlt: Spalten in karte_stand/aufgabe/versuch/regel_protokoll (WDH-R2, W176 H3, EINST-S1: schule.regel_protokoll)'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
"""
    for f in FUNKTIONEN_S1_FEST:
        s += f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(S1_STAND[f])} then
    fehler := fehler || text '{f} nicht im UEB-S1-Stand'; end if;
"""
    s += f"""  zk := case when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE1)})) = {sq(KARTE_ALT_MD5)} then 'alt'
             when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE1)})) = {sq(neu_karte_md5())} then 'neu' else 'sonst' end;
  if zk = 'sonst' then fehler := fehler || text '{KARTE1} weder im UEB-S1- noch im UEB-S2-Stand'; end if;
"""
    for f, kopf, t, k in NEU:
        s += f"""  zs := zs || case when to_regprocedure({sq(f)}) is null then 'alt' when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(st[f])} then 'neu' else 'sonst' end;
  if zs[cardinality(zs)] = 'sonst' then fehler := fehler || text '{f} vorhanden, aber nicht im geprüften Stand'; end if;
"""
    s += f"""  n_alt := (select count(*) from unnest(zs) x where x = 'alt'); n_neu := (select count(*) from unnest(zs) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(zs, ',')); end if;
  if cardinality(fehler) = 0 and zk = 'neu' and n_alt > 0 then fehler := fehler || text 'ueb_s1_karte umgestellt, aber ueb_s2-Funktionen fehlen'; end if;
  if cardinality(fehler) > 0 then raise exception 'UEB-S2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  v_api0 := md5(pg_get_functiondef(to_regprocedure({sq(API)})));
  v_kp0 := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE1)})); v_kf0 := md5(pg_get_functiondef(to_regprocedure({sq(KARTE1)})));
  -- UEB-S1-Antworten (Leiter-Ansicht) aller aktiven Kinder VOR der Änderung merken, wenn ueb_s1_karte noch im S1-Stand ist
  if zk = 'alt' then
    for r in select l.id from schule.lernender l where l.aktiv order by l.id loop v_vor := v_vor || jsonb_build_object(r.id::text, schule.ueb_s1_karte(true, r.id)); end loop;
  end if;
  if n_alt = 0 and zk = 'neu' then v_kurz := 'schon eingespielt, nichts geändert';
  else
    v_kurz := 'eingespielt';
    if n_alt > 0 then
"""
    for f, kopf, t, k in NEU:
        s += f"    execute $ux${kopf}as $function$" + t + "$function$\n$ux$;\n"
        s += f"    execute $ux$revoke all on function {f} from public$ux$;\n"
        s += f"    if exists (select 1 from pg_roles where rolname = 'anon') then execute $ux$revoke all on function {f} from anon$ux$; end if;\n"
        s += f"    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $ux$revoke all on function {f} from authenticated$ux$; end if;\n"
        s += f"    execute $ux$comment on function {f} is {sq(k)}$ux$;\n"
    s += f"""    end if;
    if zk = 'alt' then
      execute $ux${KARTE_NEU[1]}as $function$""" + KARTE_NEU[2] + f"""$function$
$ux$;
      execute $ux$comment on function {KARTE1} is {sq(KARTE_NEU[3])}$ux$;
    end if;
  end if;
  -- Selbstprüfung
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE1)})) is distinct from {sq(neu_karte_md5())} then raise exception 'UEB-S2 ABBRUCH – nichts geändert: ueb_s1_karte nicht umgestellt'; end if;
  if md5(pg_get_functiondef(to_regprocedure({sq(API)}))) <> v_api0 then raise exception 'UEB-S2 ABBRUCH – nichts geändert: api.schule_reise_karte hat sich geändert'; end if;
"""
    for f in st:
        s += f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(st[f])} then raise exception 'UEB-S2 ABBRUCH – nichts geändert: {f} nicht im Stand'; end if;
"""
    s += f"""  v_msg := format('ueb_s1_karte md5(prosrc) %s -> %s, md5(pg_get_functiondef) %s -> %s, api.schule_reise_karte unverändert (%s)', v_kp0,
                  (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE1)})), v_kf0, md5(pg_get_functiondef(to_regprocedure({sq(KARTE1)}))), v_api0);
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_kind := schule.ueb_s1_karte(false, r.id);
    if v_kind is distinct from schule.reise_karte(r.id) then raise exception 'UEB-S2 ABBRUCH – nichts geändert: Kind-Ansicht für Kind % hat sich geändert', r.id; end if;
    v_s2 := schule.ueb_s1_karte(true, r.id);
    v_vorhanden := v_vor ? r.id::text;
    if v_vorhanden then
      v_s1 := v_vor->(r.id::text);
      -- alles Bisherige gleich: die GANZE Antwort (normalisiert: ohne die bewusst geänderten/neuen Felder), nicht nur ausgewählte Teile
      if {norm('v_s1')} is distinct from {norm('v_s2')} then raise exception 'UEB-S2 ABBRUCH – nichts geändert: Kind %: bisherige Felder der Reisekarte verändert', r.id; end if;
      if exists (select 1 from ({flach('v_s1')}) a join ({flach('v_s2')}) n using (t, lz)
                  where (n.e->>'aufgaben_danach')::int <> (a.e->>'aufgaben_danach')::int + (n.e->>'aufgaben_danach_test')::int
                     or (n.e->>'fehler_danach')::int <> (a.e->>'fehler_danach')::int + (n.e->>'fehler_danach_test')::int) then
        raise exception 'UEB-S2 ABBRUCH – nichts geändert: Kind %: aufgaben_danach nicht = bisher + Test/Korrektur', r.id; end if;
    end if;
    select count(*) filter (where (e->>'fehler_danach_test')::int > (e->>'aufgaben_danach_test')::int or (e->>'fehler_danach')::int > (e->>'aufgaben_danach')::int
                              or (e->>'aufgaben_danach_test')::int > (e->>'aufgaben_danach')::int or (e->>'fehler_danach_test')::int > (e->>'fehler_danach')::int
                              or (e->>'loesungen_ziel_heute') is null or (e->>'landung_alte_regel') is not null and jsonb_typeof(e->'landung_alte_regel') <> 'boolean'
                              or (e->>'landung_alte_regel') = 'true' and (e->>'loesungen_bei_landung') is not null and (e->>'loesungen_bei_landung')::int >= (e->>'loesungen_ziel_heute')::int
                              or (e->>'landung_alte_regel') = 'false' and (e->>'loesungen_bei_landung')::int < (e->>'loesungen_ziel_heute')::int
                              or (e->>'landung_art' = 'gesetzt' and (e->>'landung_alte_regel') is not null)
                              or exists (select 1 from jsonb_array_elements(e->'wdh') w where jsonb_typeof(w->'weg') not in ('null', 'string') or (w->>'weg') not in ('runde', 'misch', 'test') and (w->>'weg') is not null
                                          or (w->>'weg') is not null and w->>'status' <> 'bestanden'
                                          or ((w->>'fragen') is null) <> ((w->>'fragen_falsch') is null) or ((w->>'fragen') is null) <> ((w->>'fragen_tipp') is null)
                                          or (w->>'fragen') is not null and (w->>'fragen')::int < (w->>'fragen_falsch')::int + (w->>'fragen_tipp')::int)),
           count(*), count(*) filter (where exists (select 1 from jsonb_array_elements(e->'wdh') w where (w->>'fragen') is not null)),
           count(*) filter (where e->>'landung_alte_regel' = 'true'), coalesce(sum((e->>'aufgaben_danach_test')::int), 0)
      into v_bad, v_et, v_zd, v_alt, v_tst
      from jsonb_array_elements(v_s2->'kontinente') k, jsonb_array_elements(k->'fluege') f, jsonb_array_elements(coalesce(f->'wdh_matrix'->'etappen', '[]'::jsonb)) e;
    if v_bad > 0 then raise exception 'UEB-S2 ABBRUCH – nichts geändert: % unplausible Etappen für Kind %', v_bad, r.id; end if;
    if exists (select 1 from jsonb_array_elements(v_s2->'kontinente') k, jsonb_array_elements(k->'fluege') f
                where (f ? 'wdh_matrix') and (f->'wdh_matrix'->>'fragen_ab') is distinct from {sq(FRAGEN_AB)}) then
      raise exception 'UEB-S2 ABBRUCH – nichts geändert: Kind %: fragen_ab fehlt', r.id; end if;
    v_t := v_s2->'wdh_tage';
    if jsonb_typeof(v_t->'schleifen_anzahl') <> 'number' or (v_t->>'schleifen_anzahl')::int < 0 or jsonb_array_length(v_t->'schleifen') <> least((v_t->>'schleifen_anzahl')::int, 20) then
      raise exception 'UEB-S2 ABBRUCH – nichts geändert: Kind %: schleifen_anzahl/schleifen unstimmig', r.id; end if;
    v_kurz := v_kurz || format('; K%s Et%s Zd%s Sch%s Alt%s T%s', r.id, v_et, v_zd, v_t->>'schleifen_anzahl', v_alt, v_tst);
  end loop;
"""
    if probe:
        s += "  raise exception '%', left(format('UEB-S2 PROBELAUF bestanden, ALLES zurückgerollt – %s – %s', v_msg, v_kurz), 590);\n"
    else:
        s += "  raise notice 'UEB-S2 % – %', v_kurz, v_msg;\n"
    return s + 'end $ub2$;\n'


def ruecknahme():
    return f"""-- UEB-S2 RÜCKNAHME – schule.ueb_s1_karte(boolean, bigint) zurück im UEB-S1-Wortlaut (md5(prosrc) {neu_karte_md5()} -> {KARTE_ALT_MD5}).
-- Erzeugt von tools/tests/ueb_s2_einspielen.py. Die App braucht dafür nichts (sie liest die neuen Felder nur, wenn sie da sind). api.schule_reise_karte wird nicht angefasst.
-- Bleiben (kein DROP): schule.ueb_s2_spruenge, ueb_s2_etappen, ueb_s2_schleifen, ueb_s2_wdh_tage, ueb_s2_karte – danach ungenutzt.
-- Weiche: S2 -> zurück; S1 -> nichts; sonst Abbruch. Eine do-Anweisung, lock_timeout 3 s. Kein DROP, kein DELETE.
do $ub2r$
declare v_md5 text; z text;
begin
  perform set_config('lock_timeout', '3s', true);
  v_md5 := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE1)}));
  if v_md5 is null then raise exception 'UEB-S2 RÜCKNAHME ABBRUCH – nichts geändert: {KARTE1} fehlt'; end if;
  z := case v_md5 when {sq(neu_karte_md5())} then 'neu' when {sq(KARTE_ALT_MD5)} then 'alt' else 'sonst' end;
  if z = 'sonst' then raise exception 'UEB-S2 RÜCKNAHME ABBRUCH – nichts geändert: {KARTE1} weder im UEB-S2- noch im UEB-S1-Stand (md5(prosrc) %)', v_md5; end if;
  if z = 'alt' then raise notice 'UEB-S2 Rücknahme: war schon zurückgenommen, nichts geändert (md5(prosrc) %)', v_md5; return; end if;
  execute $ux${E1.KARTE[1]}as $function$""" + E1.KARTE[2] + f"""$function$
$ux$;
  execute $ux$comment on function {KARTE1} is {sq(E1.KARTE[3])}$ux$;
  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(KARTE1)})) <> {sq(KARTE_ALT_MD5)} then raise exception 'UEB-S2 RÜCKNAHME ABBRUCH – nichts geändert: Rücknahme nicht gelungen'; end if;
  raise notice 'UEB-S2 zurückgenommen (md5(prosrc) % -> %; md5(pg_get_functiondef) jetzt %)', v_md5, {sq(KARTE_ALT_MD5)}, md5(pg_get_functiondef(to_regprocedure({sq(KARTE1)})));
end $ub2r$;
"""


def lesen():
    fs = ', '.join(sq(f) for f in VORAUS_F)
    return f"""-- UEB-S2: Stand vor dem Einspielen – REINE SELECT-Abfrage, ändert nichts. Erzeugt von tools/tests/ueb_s2_einspielen.py.
-- Liefert md5(prosrc) und md5(pg_get_functiondef) der vier UEB-S1-Funktionen (erwartet: {S1_STAND['schule.ueb_s1_etappen(bigint)']} / {S1_STAND['schule.ueb_s1_wdh_tage(bigint)']} / {S1_STAND['schule.ueb_s1_r3(bigint)']} / ueb_s1_karte {KARTE_ALT_MD5}),
-- md5 der api.schule_reise_karte, fehlende Voraussetzungen, vorhandene ueb_s2-Funktionen, Zahl aktiver Kinder, Etappen mit Zählerdaten (wdh_fragen nicht leer).
select jsonb_build_object(
  'funktionen', (select coalesce(jsonb_object_agg(f, jsonb_build_object('md5_prosrc', md5(p.prosrc), 'md5_funktionstext', md5(pg_get_functiondef(p.oid)))), '{{}}'::jsonb)
                   from unnest(array['schule.ueb_s1_etappen(bigint)', 'schule.ueb_s1_wdh_tage(bigint)', 'schule.ueb_s1_r3(bigint)', {sq(KARTE1)}, {sq(API)}]) f
                   join pg_proc p on p.oid = to_regprocedure(f)),
  'fehlende_funktionen', (select coalesce(jsonb_agg(f), '[]'::jsonb) from unnest(array[{fs}]) f where to_regprocedure(f) is null),
  'ueb_s2_vorhanden', (select coalesce(jsonb_agg(p.proname), '[]'::jsonb) from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname = 'schule' and p.proname like 'ueb\\_s2\\_%'),
  'kinder', (select count(*) from schule.lernender l where l.aktiv),
  'etappen_mit_zaehler', (select count(*) from schule.karte_stand k where k.wdh_fragen is distinct from '{{}}'::jsonb)
)::text ueb_s2;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'ueb_s2_einspielen.sql': e, AUS / 'ueb_s2_probe.sql': paket(True), AUS / 'ueb_s2_ruecknahme.sql': ruecknahme(), AUS / 'ueb_s2_lesen.sql': lesen()}


def main():
    global FRAGEN_AB, WEG_AB
    if '--fragen-ab' in sys.argv or '--weg-ab' in sys.argv:
        if '--fragen-ab' in sys.argv:
            FRAGEN_AB = sys.argv[sys.argv.index('--fragen-ab') + 1]
        if '--weg-ab' in sys.argv:
            WEG_AB = sys.argv[sys.argv.index('--weg-ab') + 1]
        baue()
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
