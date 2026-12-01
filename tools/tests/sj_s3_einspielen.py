"""SJ-S3 „Prozent überall“: schuljahr_stand liefert den Etappen-Prozent-Stand für ALLE drei Schularten und ALLE Klassen (neues Feld `schularten`).
Das bisherige Feld `klassen` (eigene Schulart, Hauptklasse −1/+1) bleibt in Form und Inhalt unverändert (live laufende App).

Erzeugt die Migration supabase/migrations/20261201_sj_s3_prozent_alle.sql und die Pakete
  tools/tests/aus/sj_s3_probe.sql       Probelauf: ändert, prüft für ALLE vorhandenen Lernenden und endet IMMER mit
                                        „SJ-S3 PROBELAUF bestanden … ALLES zurückgerollt“ (oder „SJ-S3 ABBRUCH …“ / „SJ-S3 PROBELAUF ABBRUCH …“)
  tools/tests/aus/sj_s3_einspielen.sql  dieselben Änderungen mit der Pflichtprüfung „klassen vorher = nachher“ für alle Lernenden; bleibt bei Erfolg
                                        eingespielt („SJ-S3 eingespielt …“ bzw. „SJ-S3 schon eingespielt, nichts geändert“)
Die Migration ist byteidentisch zur Einspiel-Datei. Jedes Paket ist EINE do-Anweisung (= eine Transaktion), lock_timeout am Anfang, kein DROP/DELETE.

Zustände (prosrc-md5): schuljahr_stand alt -> ersetzen, neu -> nichts; die zwei neuen Hilfsfunktionen fehlt -> anlegen, neu -> nichts.
Alles andere (abweichender Live-Stand, Zwischenzustand) = Abbruch ohne Änderung.

Live gegenlesen (reine SELECT-Abfrage, ändert nichts):
  select p.oid::regprocedure as funktion, md5(p.prosrc) as md5 from pg_proc p
   where p.oid in (to_regprocedure('schule.schuljahr_stand(bigint)'), to_regprocedure('schule.schuljahr_fluege(bigint)'),
                   to_regprocedure('schule.schuljahr_fluege_alle(bigint, boolean)'), to_regprocedure('schule.schuljahr_gruppe(bigint, text)'))
   order by 1;
  Erwartet vor dem Einspielen: schuljahr_stand = SS_ALT_MD5, schuljahr_fluege = SF_MD5, die beiden anderen fehlen (keine Zeile).

Aufruf:  python3 -I tools/tests/sj_s3_einspielen.py            -> schreibt Migration und Pakete, druckt Größe/md5
         python3 -I tools/tests/sj_s3_einspielen.py --pruefen  -> schreibt nichts; Rückgabe 1, wenn eine Datei nicht dem Stand entspricht
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = MIG / '20261201_sj_s3_prozent_alle.sql'
SJ_MIGRATION = MIG / '20261127_sj_s_schuljahr.sql'

SS = 'schule.schuljahr_stand(bigint)'
SF = 'schule.schuljahr_fluege(bigint)'
FA = 'schule.schuljahr_fluege_alle(bigint, boolean)'
GR = 'schule.schuljahr_gruppe(bigint, text)'
SS_ALT_MD5 = 'f65ea53a8b5dfb2a96cb6fd30ed5fb31'   # aus dem Repo nachgerechnet (SJ-S, Stand 600609c = HEAD, eingespielt 23.11.); live gegenlesen
SF_MD5 = 'bcbc2a453fb4d5c66f1552b01d211642'


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def body(datei, anfang, q='$$'):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(anfang)
    j = s.index('as ' + q, i) + len('as ' + q)
    return s[j:s.index(q, j)]


def stand_alt():
    return body(SJ_MIGRATION.name, 'create or replace function schule.schuljahr_stand(')


def fluege_alt():
    return body(SJ_MIGRATION.name, 'create or replace function schule.schuljahr_fluege(')


# ---------- neue Funktionen ----------
# Gruppe je Schulart: eigene Schulart = Gruppe des Kindes (kind_gruppe, wie bisher); fremde Schulart = Standard-Gruppe dieser Schulart
# (gym_by; Realschule rs_I; IB myp_standard – wie kind_zweig ohne Zweig und wie lernKindGruppe in der App).
GR_BODY = """
  select case when p_sa = coalesce(l.schulart, 'gym_by') then schule.kind_gruppe(l.id)
              when p_sa = 'gym_by' then 'gym_by'
              else schule.kind_zweig(p_sa, null) end
    from schule.lernender l where l.id = p_l;
"""
GR_KOMMENTAR = ('SJ-S3: Gruppe, mit der schuljahr_stand eine Schulart zählt – eigene Schulart: Gruppe des Kindes (kind_gruppe); '
                'fremde Schulart: Standard-Gruppe (gym_by, rs_I, myp_standard)')

# Je Schulart × Thema der Klassen 5–10 (IB: MYP-Jahr + 5) eine Zeile, Rechnung je Flug wie schuljahr_fluege (SJ-S).
# Je Thema EINMAL gerechnet (thema_stufe, gelandete Karten), dann auf die Schularten verteilt. thema_stufe nur, wenn nötig:
#   alt (eigene Schulart, Klasse −1/Haupt/+1 – die Zeilen des Feldes klassen, immer genau wie bisher), p_voll, oder das Kind hat eine Spur
#   in diesem Flug: eine Karte der Einheit, oder ein Plan-Eintrag eines Orts des Themas mit „kann schon“/„kann wiederholen“, oder ein
#   Plan-Eintrag bei einem Zusatz-Thema der Gruppe des Kindes (eingeplanter Zusatz). Ohne Spur ist der Flug nach thema_stufe weder komplett
#   noch Wiederholung (beides braucht gelandete Karten oder „kann schon“/„kann wiederholen“), gelandet = 0 und kein eingeplanter Zusatz –
#   die Zeile ist ohne Aufruf dieselbe (stufe bleibt dann leer). Der Probelauf prüft das für alle Lernenden gegen p_voll = true.
# pflicht = Basisquelle der Schulart (auch IB, Urteil 1314) und nicht Zusatz der Gruppe; pflicht_alt = bisherige Regel (IB: jedes Thema mit MYP-Jahr) für klassen.
# Pflicht-Etappen (etappen_pflicht/kuer, SJ-S 2): alt-Zeilen wie bisher über stufe_etappen(p_l, e); sonst dieselbe Regel (pflicht_lernziele)
#   mit den Schlüsseln [Gruppe der Schulart, Schulart] – für die eigene Schulart sind das genau pflicht_schluessel des Kindes.
FA_BODY = """
  with k as (select l.id, coalesce(l.schulart, 'gym_by') sa, l.klasse kl, schule.kind_gruppe(l.id) gr from schule.lernender l where l.id = p_l),
  s as (select x.sa, schule.schuljahr_gruppe(p_l, x.sa) gr, x.sa = k.sa eigen, case when x.sa = 'ib_myp' then 5 else 0 end plus
          from k cross join (values ('gym_by'), ('rs_by'), ('ib_myp')) x(sa)),
  t as (
    select t.id, t.zusatz, j.jg, ein.id e, ein.inhalt->'bewertung' bw,
           array(select x->>'lernziel' from jsonb_array_elements(coalesce(ein.inhalt->'etappen', '[]'::jsonb)) x) lz_alle,
           array(select distinct ql.schulart from (select z0.eintrag_id from schule.zuordnung z0 where z0.thema_id = t.id offset 0) z
                   join schule.eintrag e on e.id = z.eintrag_id join schule.quelle ql on ql.id = e.quelle_id
                  where ql.aktiv and ql.rolle = 'basis' and not coalesce(e.archiviert, false)) basis
      from schule.thema t
      cross join lateral (select schule.thema_jahrgang(t.id) jg offset 0) j
      left join schule.einheit ein on ein.id = schule.thema_einheit(t.id)   -- auch Themen ohne Inhalt (zählen in der Lehrplan-Menge, nicht im Prozent)
     where t.fach = 'Mathematik'),
  ts as (
    select s.sa, s.gr, t.id, t.e, t.bw, t.lz_alle, c.klasse,
           coalesce(s.sa = any(t.basis), false) basis,
           coalesce(s.sa = any(t.basis), false) and not coalesce(s.gr = any(t.zusatz), false) pflicht,                      -- SJ-S3: Basisquelle auch für IB
           (s.sa = 'ib_myp' or coalesce(s.sa = any(t.basis), false)) and not coalesce(s.gr = any(t.zusatz), false) pflicht_alt,  -- bisherige Regel (Feld klassen)
           s.eigen and t.e is not null and c.klasse between greatest(k.kl - 1, 5) and least(k.kl + 1, 10) alt
      from k cross join s cross join t
      cross join lateral (select (t.jg->>s.sa)::int + s.plus klasse) c
     where t.jg->>s.sa is not null and c.klasse between 5 and 10),
  th as (select t.id, t.e, t.lz_alle, t.zusatz, x.alt from t join (select ts.id, bool_or(ts.alt) alt from ts where ts.e is not null group by ts.id) x on x.id = t.id),
  f as (
    select th.id, th.lz_alle, st.st, n.n, fe.fertig, g.sitz
      from k cross join th
      cross join lateral (select p_voll or th.alt
                                 or exists (select 1 from schule.karte_stand ks where ks.lernender_id = p_l and ks.einheit_id = th.e)
                                 or exists (select 1 from schule.route r join schule.block_thema bt on bt.block_id = r.block_id and bt.thema_id = th.id
                                             where r.lernender_id = p_l and (r.kann_schon or th.id = any(r.kann_schon_themen) or th.id = any(r.kann_wdh_themen)
                                                                             or coalesce(k.gr = any(th.zusatz), false))) rechnen offset 0) r
      cross join lateral (select case when r.rechnen then schule.thema_stufe(p_l, th.id) end st offset 0) st
      cross join lateral (select coalesce(nullif(cardinality(th.lz_alle), 0), nullif((st.st->>'etappen')::int, 0), 1) n) n
      cross join lateral (select coalesce(st.st->>'stufe' in ('komplett', 'wiederholung'), false) fertig) fe
      cross join lateral (select array(select ks.lernziel from schule.karte_stand ks
                                        where ks.lernender_id = p_l and ks.einheit_id = th.e and ks.sitzt and ks.lernziel = any(th.lz_alle)) sitz offset 0) g)
  select ts.sa, ts.gr, ts.klasse, ts.id, ts.e is not null, ts.basis, ts.pflicht, ts.pflicht_alt, ts.alt, coalesce((f.st->>'zusatz_eingeplant')::boolean, false), f.st->>'stufe',
         coalesce(f.n, 0),
         case when f.fertig then f.n else least(coalesce(f.n, 0), coalesce((f.st->>'gelandet')::int, 0)) end,
         coalesce(f.fertig, false),
         cardinality(p.pf), case when f.fertig then cardinality(p.pf) else g.pf end,
         cardinality(ts.lz_alle) - cardinality(p.pf), case when f.fertig then cardinality(ts.lz_alle) - cardinality(p.pf) else g.kuer end
    from ts left join f on f.id = ts.id
    cross join lateral (
      select case when ts.alt then schule.stufe_etappen(p_l, ts.e)
                  when li.liste is null then ts.lz_alle
                  else array(select x from unnest(ts.lz_alle) x where x = any(array(select jsonb_array_elements_text(li.liste)))) end pf
        from (select case when jsonb_typeof(ts.bw #> array['pflicht_je_schulart', ts.gr]) = 'array' then ts.bw #> array['pflicht_je_schulart', ts.gr]
                          when jsonb_typeof(ts.bw #> array['pflicht_je_schulart', ts.sa]) = 'array' then ts.bw #> array['pflicht_je_schulart', ts.sa]
                          when jsonb_typeof(ts.bw -> 'lernziele_pflicht') = 'array' then ts.bw -> 'lernziele_pflicht' end liste) li
       offset 0) p
    cross join lateral (select count(*) filter (where x = any(p.pf))::int pf, count(*) filter (where not (x = any(p.pf)))::int kuer from unnest(coalesce(f.sitz, '{}')) x) g;
"""
FA_KOMMENTAR = ('SJ-S3: je Schulart (gym_by, rs_by, ib_myp) und Thema der Klassen 5–10 ein Flug mit Pflicht/Zusatz, Etappen, gelandet, fertig '
                '(Rechnung wie schuljahr_fluege); alt = Zeile des bisherigen Feldes klassen; p_voll = thema_stufe für jedes Thema (nur zum Prüfen)')

RECHNUNG = ("'Prozent = gelandete Etappen ÷ alle Etappen der Pflicht-Flüge der Klasse. Fertige Flüge (Wiederholung oder „kann er“) zählen mit allen "
            "Etappen. Zusatz-Flüge zählen nicht mit.'")

# Ein Baustein je Klasse (gleich dem bisherigen Feld klassen; myp_jahr nach der Schulart der Zeile). klassen = Bausteine der eigenen Schulart
# mit Klasse −1/Haupt/+1 und mindestens einem Flug (wie bisher „Klassen mit Flügen“); schularten = alle Bausteine je Schulart.
SS_BODY = """
  with l as (select coalesce(l.schulart, 'gym_by') sa, l.klasse kl from schule.lernender l where l.id = p_l),
  x as materialized (select * from schule.schuljahr_fluege_alle(p_l, false)),
  s as (select v.sa, v.o, schule.schuljahr_gruppe(p_l, v.sa) gr from (values ('gym_by', 1), ('rs_by', 2), ('ib_myp', 3)) v(sa, o)),
  kl as (select 'neu' art, s.sa, c.klasse from s cross join lateral (
           select generate_series(case when s.sa = 'ib_myp' then 6 else 5 end, 10) klasse
           union select x.klasse from x where x.schulart = s.sa) c
         union all   -- Feld klassen: eigene Schulart, −1/Haupt/+1, bisherige Pflicht-Regel (pflicht_alt)
         select distinct 'alt', x.schulart, x.klasse from x where x.alt),
  je as (
    select kl.art, kl.sa, kl.klasse,
      jsonb_build_object('fluege', lp.n, 'ohne_inhalt', lp.ohne, 'ohne_basisquelle', lp.ohne_b, 'pflicht', lp.np, 'pflicht_ohne_inhalt', lp.np_ohne) lehrplan,
      jsonb_build_object(
        'klasse', kl.klasse, 'myp_jahr', case when kl.sa = 'ib_myp' then kl.klasse - 5 end, 'haupt', kl.klasse = l.kl,
        'fluege', jsonb_build_object('gesamt', p.n, 'fertig', p.f, 'offen', p.n - p.f),
        'etappen', jsonb_build_object('gesamt', p.e, 'gelandet', p.g, 'offen', p.e - p.g),
        'prozent', case when p.e > 0 then round(100.0 * p.g / p.e)::int end,
        'etappen_pflicht', jsonb_build_object('gesamt', p.ep, 'gelandet', p.gp, 'offen', p.ep - p.gp),
        'prozent_pflicht', case when p.ep > 0 then round(100.0 * p.gp / p.ep)::int end,
        'kuer', jsonb_build_object('gesamt', p.ek, 'gelandet', p.gk, 'offen', p.ek - p.gk),
        'ring', jsonb_build_object('kann', p.kann, 'wdh', p.wdh, 'an', p.g - p.kann - p.wdh),
        'zusatz', jsonb_build_object('fluege', jsonb_build_object('gesamt', z.n, 'fertig', z.f, 'offen', z.n - z.f, 'eingeplant', z.ein),
                                     'etappen', jsonb_build_object('gesamt', z.e, 'gelandet', z.g, 'offen', z.e - z.g))) j
      from l cross join kl
      cross join lateral (select count(*)::int n, count(*) filter (where x.fertig)::int f, coalesce(sum(x.etappen), 0)::int e, coalesce(sum(x.gelandet), 0)::int g,
                                 coalesce(sum(x.etappen) filter (where x.stufe = 'komplett'), 0)::int kann, coalesce(sum(x.etappen) filter (where x.stufe = 'wiederholung'), 0)::int wdh,
                                 coalesce(sum(x.etappen_pflicht), 0)::int ep, coalesce(sum(x.gelandet_pflicht), 0)::int gp,
                                 coalesce(sum(x.kuer), 0)::int ek, coalesce(sum(x.gelandet_kuer), 0)::int gk
                            from x where x.schulart = kl.sa and x.klasse = kl.klasse and x.mit_einheit and case when kl.art = 'alt' then x.pflicht_alt else x.pflicht end) p
      cross join lateral (select count(*)::int n, count(*) filter (where x.fertig)::int f, count(*) filter (where x.eingeplant)::int ein,
                                 coalesce(sum(x.etappen), 0)::int e, coalesce(sum(x.gelandet), 0)::int g
                            from x where x.schulart = kl.sa and x.klasse = kl.klasse and x.mit_einheit and not case when kl.art = 'alt' then x.pflicht_alt else x.pflicht end) z
      cross join lateral (select count(*)::int n, count(*) filter (where x.pflicht)::int np, count(*) filter (where not x.mit_einheit)::int ohne,
                                 count(*) filter (where not x.basis)::int ohne_b,
                                 count(*) filter (where x.pflicht and not x.mit_einheit)::int np_ohne
                            from x where x.schulart = kl.sa and x.klasse = kl.klasse) lp)
  select jsonb_build_object('schulart', l.sa, 'klasse', l.kl,
    'rechnung', RECHNUNG,
    'klassen', coalesce((select jsonb_agg(je.j order by je.klasse) from je where je.art = 'alt'), '[]'::jsonb),
    -- SJ-S3 „Prozent überall“: je Schulart alle Klassen (5–10; IB MYP-Jahr 1–5 = Klasse 6–10), gleiche Felder und Rechnung wie klassen
    'schularten', (select jsonb_object_agg(s.sa, jsonb_build_object('eigen', s.sa = l.sa, 'gruppe', s.gr,
                     'klassen', coalesce((select jsonb_agg(je.j || jsonb_build_object('lehrplan', je.lehrplan) order by je.klasse) from je where je.art = 'neu' and je.sa = s.sa), '[]'::jsonb))) from s))
  from l;
""".replace('RECHNUNG', RECHNUNG)

KOPF_SS = "create or replace function schule.schuljahr_stand(p_l bigint)\n returns jsonb language sql stable set search_path to ''\nas $function$"
KOPF_FA = ("create function schule.schuljahr_fluege_alle(p_l bigint, p_voll boolean default false)\n"
           " returns table (schulart text, gruppe text, klasse int, thema_id bigint, mit_einheit boolean, basis boolean, pflicht boolean, pflicht_alt boolean, alt boolean, eingeplant boolean, stufe text,\n"
           "                etappen int, gelandet int, fertig boolean, etappen_pflicht int, gelandet_pflicht int, kuer int, gelandet_kuer int)\n"
           " language sql stable set search_path to ''\nas $function$")
KOPF_GR = "create function schule.schuljahr_gruppe(p_l bigint, p_sa text)\n returns text language sql stable set search_path to ''\nas $function$"


def sq(s):
    return "'" + s.replace("'", "''") + "'"


def stand():
    a = stand_alt()
    assert md5(a) == SS_ALT_MD5, 'Repo-Nachrechnung von schuljahr_stand passt nicht'
    assert md5(fluege_alt()) == SF_MD5, 'Repo-Nachrechnung von schuljahr_fluege passt nicht'
    for t in (GR_BODY, FA_BODY, SS_BODY):
        assert '$sj3' not in t and '$sjx$' not in t and '$function$' not in t
    return {'ss': (md5(a), md5(SS_BODY)), 'fa': md5(FA_BODY), 'gr': md5(GR_BODY), 'sf': md5(fluege_alt())}


# Prüfungen für alle Lernenden (beide Pakete): bisheriges Feld byte-gleich, alle übrigen Schlüssel gleich, eigene Schulart im neuen Feld = altes Feld.
PFLICHT = r"""
  -- ---------- Pflichtprüfung für ALLE Lernenden: bisheriges Feld unverändert, neues Feld eigene Schulart = altes Feld ----------
  for r in select l.id, coalesce(l.schulart, 'gym_by') sa from schule.lernender l order by l.id loop
    t := clock_timestamp();
    v_neu := schule.schuljahr_stand(r.id);
    v_ms_neu := v_ms_neu || extract(epoch from clock_timestamp() - t) * 1000;
    v_alt1 := v_vorher->(r.id::text);
    if (v_neu->'klassen')::text is distinct from (v_alt1->'klassen')::text then
      raise exception 'SJ-S3 ABBRUCH – nichts geändert: Lernender %: Feld klassen vorher ≠ nachher', r.id; end if;
    if (v_neu - 'schularten')::text is distinct from (v_alt1 - 'schularten')::text then
      raise exception 'SJ-S3 ABBRUCH – nichts geändert: Lernender %: übrige Felder vorher ≠ nachher', r.id; end if;
    if v_neu is not null then
      if (select array_agg(k order by k) from jsonb_object_keys(v_neu->'schularten') k) is distinct from array['gym_by', 'ib_myp', 'rs_by'] then
        raise exception 'SJ-S3 ABBRUCH – nichts geändert: Lernender %: schularten ohne die drei Schularten', r.id; end if;
      -- eigene Schulart: dieselben Bausteine wie klassen (für die Klassen in klassen) – außer IB: dort verlangt das neue Feld die
      -- MYP-Basisquelle (Urteil 1314), klassen behält die bisherige Regel (jedes Thema mit MYP-Jahr)
      if r.sa <> 'ib_myp' and coalesce((select jsonb_agg(j - 'lehrplan' order by (j->>'klasse')::int) from jsonb_array_elements(v_neu->'schularten'->r.sa->'klassen') j
                    where (j->>'klasse')::int in (select (o->>'klasse')::int from jsonb_array_elements(v_neu->'klassen') o)), '[]'::jsonb)::text
         is distinct from (v_neu->'klassen')::text then
        raise exception 'SJ-S3 ABBRUCH – nichts geändert: Lernender %: neues Feld (eigene Schulart) ≠ klassen', r.id; end if;
      -- … und klassen hat jede Klasse −1/Haupt/+1 der eigenen Schulart mit Flügen
      if (select count(*) from jsonb_array_elements(v_neu->'schularten'->r.sa->'klassen') j
           where (j->>'klasse')::int between greatest((v_neu->>'klasse')::int - 1, 5) and least((v_neu->>'klasse')::int + 1, 10)
             and (j->'fluege'->>'gesamt')::int + (j->'zusatz'->'fluege'->>'gesamt')::int > 0) <> jsonb_array_length(v_neu->'klassen') then
        raise exception 'SJ-S3 ABBRUCH – nichts geändert: Lernender %: Klassen von klassen ≠ Klassen mit Flügen im neuen Feld', r.id; end if;
      -- Form: alle Klassen 5–10 (IB 6–10); Prozent nur mit Nenner, 0–100
      if exists (select 1 from jsonb_each(v_neu->'schularten') sa
                  where not (select array_agg((j->>'klasse')::int) from jsonb_array_elements(sa.value->'klassen') j)
                            @> case when sa.key = 'ib_myp' then array[6, 7, 8, 9, 10] else array[5, 6, 7, 8, 9, 10] end
                     or exists (select 1 from jsonb_array_elements(sa.value->'klassen') j
                                 where ((j->'etappen'->>'gesamt')::int = 0) <> (j->'prozent' = 'null'::jsonb)
                                    or (j->>'prozent')::int not between 0 and 100
                                    or (j->'etappen'->>'gelandet')::int > (j->'etappen'->>'gesamt')::int)) then
        raise exception 'SJ-S3 ABBRUCH – nichts geändert: Lernender %: Form des neuen Feldes falsch', r.id; end if;
    end if;
    n_l := n_l + 1;
  end loop;
"""

# Nur im Probelauf: Zeilen gegen schuljahr_fluege (bisher) und gegen die volle Rechnung (thema_stufe für jedes Thema).
SELBSTTEST = r"""
  -- ---------- Selbsttests (nur im Probelauf), für ALLE Lernenden ----------
  for r in select l.id, coalesce(l.schulart, 'gym_by') sa from schule.lernender l order by l.id loop
    -- (1) Zeilen des bisherigen Feldes: schuljahr_fluege (unverändert) = schuljahr_fluege_alle, Spalte alt
    if exists ((select klasse, thema_id, pflicht, eingeplant, stufe, etappen, gelandet, fertig, etappen_pflicht, gelandet_pflicht, kuer, gelandet_kuer
                  from schule.schuljahr_fluege(r.id)
                except all
                select klasse, thema_id, pflicht_alt, eingeplant, stufe, etappen, gelandet, fertig, etappen_pflicht, gelandet_pflicht, kuer, gelandet_kuer
                  from schule.schuljahr_fluege_alle(r.id, false) where alt)
               union all
               (select klasse, thema_id, pflicht_alt, eingeplant, stufe, etappen, gelandet, fertig, etappen_pflicht, gelandet_pflicht, kuer, gelandet_kuer
                  from schule.schuljahr_fluege_alle(r.id, false) where alt
                except all
                select klasse, thema_id, pflicht, eingeplant, stufe, etappen, gelandet, fertig, etappen_pflicht, gelandet_pflicht, kuer, gelandet_kuer
                  from schule.schuljahr_fluege(r.id))) then
      raise exception 'SJ-S3 PROBELAUF ABBRUCH (1): Lernender %: Zeilen alt ≠ schuljahr_fluege', r.id; end if;
    -- (2) Abkürzung ohne Spur: gleiche Zeilen wie mit thema_stufe für jedes Thema (stufe zählt nur als komplett/wiederholung)
    if exists ((select schulart, gruppe, klasse, thema_id, mit_einheit, basis, pflicht, pflicht_alt, alt, eingeplant, case when stufe in ('komplett', 'wiederholung') then stufe end,
                       etappen, gelandet, fertig, etappen_pflicht, gelandet_pflicht, kuer, gelandet_kuer from schule.schuljahr_fluege_alle(r.id, false)
                except all
                select schulart, gruppe, klasse, thema_id, mit_einheit, basis, pflicht, pflicht_alt, alt, eingeplant, case when stufe in ('komplett', 'wiederholung') then stufe end,
                       etappen, gelandet, fertig, etappen_pflicht, gelandet_pflicht, kuer, gelandet_kuer from schule.schuljahr_fluege_alle(r.id, true))
               union all
               (select schulart, gruppe, klasse, thema_id, mit_einheit, basis, pflicht, pflicht_alt, alt, eingeplant, case when stufe in ('komplett', 'wiederholung') then stufe end,
                       etappen, gelandet, fertig, etappen_pflicht, gelandet_pflicht, kuer, gelandet_kuer from schule.schuljahr_fluege_alle(r.id, true)
                except all
                select schulart, gruppe, klasse, thema_id, mit_einheit, basis, pflicht, pflicht_alt, alt, eingeplant, case when stufe in ('komplett', 'wiederholung') then stufe end,
                       etappen, gelandet, fertig, etappen_pflicht, gelandet_pflicht, kuer, gelandet_kuer from schule.schuljahr_fluege_alle(r.id, false))) then
      raise exception 'SJ-S3 PROBELAUF ABBRUCH (2): Lernender %: Abkürzung ohne Spur ändert Zeilen', r.id; end if;
    -- (3) Pflicht-Etappen der eigenen Schulart auch außerhalb −1/+1 nach der Regel des Kindes (stufe_etappen)
    if exists (select 1 from schule.schuljahr_fluege_alle(r.id, false) x
                where x.schulart = r.sa and x.mit_einheit and x.etappen_pflicht <> cardinality(schule.stufe_etappen(r.id, schule.thema_einheit(x.thema_id)))) then
      raise exception 'SJ-S3 PROBELAUF ABBRUCH (3): Lernender %: Pflicht-Etappen der eigenen Schulart ≠ stufe_etappen', r.id; end if;
    -- (4) Gruppe: eigene Schulart = kind_gruppe
    if schule.schuljahr_gruppe(r.id, r.sa) is distinct from schule.kind_gruppe(r.id) then
      raise exception 'SJ-S3 PROBELAUF ABBRUCH (4): Lernender %: Gruppe der eigenen Schulart ≠ kind_gruppe', r.id; end if;
  end loop;
"""


def zeit_text():
    return ("format('Laufzeit schuljahr_stand je Abruf: vorher Mittel %s ms (höchstens %s ms), nachher Mittel %s ms (höchstens %s ms)', "
            "round((select avg(x) from unnest(v_ms_alt) x)::numeric, 1), round((select max(x) from unnest(v_ms_alt) x)::numeric, 1), "
            "round((select avg(x) from unnest(v_ms_neu) x)::numeric, 1), round((select max(x) from unnest(v_ms_neu) x)::numeric, 1))")


def paket(probe):
    st = stand()
    ss_a, ss_n = st['ss']
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- SJ-S3 „Prozent überall“: schuljahr_stand mit dem Etappen-Prozent-Stand für alle Schularten und Klassen ({titel}).
-- Erzeugt von tools/tests/sj_s3_einspielen.py – nicht von Hand ändern. Test: tools/tests/sj_s3_test.py. Schnittstelle: inhalte/plan/sj-s3-schnittstelle.md.
--
-- WAS: schule.schuljahr_stand(lernender) (Feld schuljahr_stand in schule_konto und je Kind in schule_uebersicht) bekommt das zusätzliche Feld
--   schularten = {{"gym_by"|"rs_by"|"ib_myp": {{"eigen", "gruppe", "klassen": [Baustein je Klasse]}}}} mit ALLEN Klassen 5–10 (IB: MYP-Jahr 1–5 =
--   Klasse 6–10, dazu jede weitere Klasse, in der es Flüge gibt). Baustein = dieselben Felder und dieselbe Rechnung wie bisher in klassen
--   (klasse, myp_jahr, haupt, fluege, etappen, prozent, etappen_pflicht, prozent_pflicht, kuer, ring, zusatz).
--   Das bisherige Feld klassen (eigene Schulart, Hauptklasse −1/+1, nur Klassen mit Flügen) und alle übrigen Felder bleiben byte-gleich
--   (beide Pakete prüfen das für ALLE Lernenden und brechen sonst ab).
-- Regeln im neuen Feld (begründet in inhalte/plan/sj-s3-schnittstelle.md; Urteil 1314):
--   Klasse eines Flugs = thema_jahrgang je Schulart (IB: MYP-Jahr + 5). Pflicht-Flug der Schulart = aktive Basis-Lehrplanquelle DIESER Schulart
--   (auch für IB – eine gesetzte Klassenstufe allein, klasse_fest, ist keine Pflichtzuordnung) und nicht Zusatz der Gruppe dieser Schulart
--   (eigene: Gruppe des Kindes; fremde: gym_by, rs_I, myp_standard). Nenner nur mit Inhalt: Einheit im Status geprueft oder freigegeben
--   (neueste Version, schule.thema_einheit – dieselben Einheiten, die die App Kindern zeigt; Entwürfe nicht).
--   Hauptring (etappen/prozent): alle Etappen der Pflicht-Flüge; fertig (thema_stufe komplett oder wiederholung, gleich in jeder Schulart) zählt
--   mit allen Etappen, sonst thema_stufe.gelandet des Kindes. Getrennt etappen_pflicht/prozent_pflicht: Pflichtliste der Gruppe der Schulart.
--   Zusatz-Flüge getrennt (zählen nicht). Klasse ohne Pflicht-Etappen: prozent null (nie 0/0 als geschafft).
--   Das Feld klassen behält die bisherige Regel (IB: jedes Thema mit MYP-Jahr ist Pflicht); für Kinder der Schulart IB weicht das neue Feld
--   daher in der eigenen Schulart von klassen ab, für alle anderen ist es gleich (geprüft).
-- Laufzeit: je Thema einmal gerechnet; thema_stufe nur für die bisherigen Klassen und für Flüge mit einer Spur des Kindes (Karte oder
--   Plan-Eintrag mit „kann schon“/„kann wiederholen“ oder eingeplanter Zusatz) – ohne Spur ist das Ergebnis ohne
--   Aufruf dasselbe (Probelauf prüft es gegen die volle Rechnung). Messung: Meldung am Ende.
--
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
--   {SS}  alt {ss_a} -> neu {ss_n}
--   neu {GR}  md5 {st['gr']}
--   neu {FA}  md5 {st['fa']}
--   unverändert {SF}  md5 {st['sf']} (bleibt; der Probelauf vergleicht mit ihr)
-- Kein DROP, kein DELETE, keine Daten- oder Tabellenänderung. Rechte von schuljahr_stand bleiben (create or replace); neue Funktionen ohne Rechte
-- für public, anon, authenticated. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s.
-- Zweiter Lauf: „SJ-S3 schon eingespielt, nichts geändert“.
do $sj3$
declare
  m_ss_alt constant text := '{ss_a}'; m_ss_neu constant text := '{ss_n}';
  m_gr constant text := '{st['gr']}'; m_fa constant text := '{st['fa']}';
  fehler text[] := '{{}}'; z_ss text; z_gr text; z_fa text; d text; n_neu int; n_alt int; r record;
  v_vorher jsonb; v_neu jsonb; v_alt1 jsonb; t timestamptz; v_ms_alt float8[] := '{{}}'; v_ms_neu float8[] := '{{}}'; n_l int := 0; v_kurz text := '';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  -- Vorbedingungen
  for r in select * from (values ('thema', 'zusatz'), ('thema', 'fach'), ('lernender', 'schulart'), ('lernender', 'klasse'), ('karte_stand', 'sitzt'),
                                 ('route', 'block_id'), ('block_thema', 'thema_id'), ('quelle', 'schulart'), ('zuordnung', 'thema_id')) x(t, s) loop
    if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.t and c.column_name = r.s) then
      fehler := fehler || format('Spalte fehlt: schule.%s.%s', r.t, r.s); end if;
  end loop;
  for r in select * from (values ('schule.thema_stufe(bigint, bigint)'), ('schule.stufe_etappen(bigint, bigint)'), ('schule.kind_gruppe(bigint)'),
                                 ('schule.kind_zweig(text, text)'), ('schule.thema_jahrgang(bigint)'), ('schule.thema_einheit(bigint)'),
                                 ({sq(SF)})) x(f) loop
    if to_regprocedure(r.f) is null then fehler := fehler || format('Bezugsfunktion fehlt: %s', r.f); end if;
  end loop;
  -- Zustände
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(SS)});
  z_ss := case when d is null then 'fehlt' when d = m_ss_alt then 'alt' when d = m_ss_neu then 'neu' else 'sonst' end;
  if z_ss in ('fehlt', 'sonst') then fehler := fehler || format('schuljahr_stand hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', d, m_ss_alt, m_ss_neu); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(GR)});
  z_gr := case when d is null then 'alt' when d = m_gr then 'neu' else 'sonst' end;
  if z_gr = 'sonst' then fehler := fehler || format('schuljahr_gruppe ist vorhanden, aber nicht im neuen Stand (md5 %s)', d); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(FA)});
  z_fa := case when d is null then 'alt' when d = m_fa then 'neu' else 'sonst' end;
  if z_fa = 'sonst' then fehler := fehler || format('schuljahr_fluege_alle ist vorhanden, aber nicht im neuen Stand (md5 %s)', d); end if;
  if exists (select 1 from pg_proc p join pg_namespace n on n.oid = p.pronamespace
              where n.nspname = 'schule' and p.proname in ('schuljahr_gruppe', 'schuljahr_fluege_alle')
                and p.oid <> coalesce(to_regprocedure({sq(GR)}), 0) and p.oid <> coalesce(to_regprocedure({sq(FA)}), 0)) then
    fehler := fehler || 'schuljahr_gruppe/schuljahr_fluege_alle gibt es mit anderen Parametern'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (z_ss = 'neu')::int + (z_gr = 'neu')::int + (z_fa = 'neu')::int;
    n_alt := (z_ss = 'alt')::int + (z_gr = 'alt')::int + (z_fa = 'alt')::int;
    if n_neu > 0 and n_alt > 0 then
      fehler := fehler || format('Zwischenzustand: schuljahr_stand %s, schuljahr_gruppe %s, schuljahr_fluege_alle %s', z_ss, z_gr, z_fa); end if;
  end if;
  if cardinality(fehler) > 0 then
    raise exception 'SJ-S3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  -- Stand vorher für alle Lernenden (mit Laufzeit je Abruf)
  v_vorher := '{{}}'::jsonb;
  for r in select l.id from schule.lernender l order by l.id loop
    t := clock_timestamp();
    v_neu := schule.schuljahr_stand(r.id);
    v_ms_alt := v_ms_alt || extract(epoch from clock_timestamp() - t) * 1000;
    v_vorher := v_vorher || jsonb_build_object(r.id::text, v_neu);
  end loop;

  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    execute $sjx${KOPF_GR}{GR_BODY}$function$
$sjx$;
    execute $sjx${KOPF_FA}{FA_BODY}$function$
$sjx$;
    execute $sjx$revoke all on function schule.schuljahr_gruppe(bigint, text), schule.schuljahr_fluege_alle(bigint, boolean) from public$sjx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then
      execute $sjx$revoke all on function schule.schuljahr_gruppe(bigint, text), schule.schuljahr_fluege_alle(bigint, boolean) from anon$sjx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then
      execute $sjx$revoke all on function schule.schuljahr_gruppe(bigint, text), schule.schuljahr_fluege_alle(bigint, boolean) from authenticated$sjx$; end if;
    execute $sjx$comment on function schule.schuljahr_gruppe(bigint, text) is {sq(GR_KOMMENTAR)}$sjx$;
    execute $sjx$comment on function schule.schuljahr_fluege_alle(bigint, boolean) is {sq(FA_KOMMENTAR)}$sjx$;
    execute $sjx${KOPF_SS}{SS_BODY}$function$
$sjx$;
    v_kurz := 'eingespielt';
  end if;
  -- Nachher: alles im neuen Stand
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(SS)})) is distinct from m_ss_neu
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(GR)})) is distinct from m_gr
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(FA)})) is distinct from m_fa then
    raise exception 'SJ-S3 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
{PFLICHT}"""
    if probe:
        s += SELBSTTEST
        s += (f"  raise exception 'SJ-S3 PROBELAUF bestanden – Änderung % – % Lernende geprüft (klassen vorher = nachher, neues Feld eigene Schulart = klassen, "
              f"Zeilen = schuljahr_fluege, Abkürzung = volle Rechnung) – % – ALLES zurückgerollt (nichts eingespielt)', "
              f"case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_l, {zeit_text()};\n")
    else:
        s += ("  if n_alt = 0 then raise notice 'SJ-S3 schon eingespielt, nichts geändert';\n"
              f"  else raise notice 'SJ-S3 eingespielt – schuljahr_stand mit schularten; % Lernende geprüft (klassen vorher = nachher) – %', n_l, {zeit_text()}; end if;\n")
    s += 'end $sj3$;\n'
    return s


MD5_LESEN = f"""-- SJ-S3: live gültige md5 der Funktionskörper gegenlesen (reine SELECT-Abfrage, ändert nichts).
-- Erwartet VOR dem Einspielen: schuljahr_stand(bigint) = {SS_ALT_MD5}, schuljahr_fluege(bigint) = {SF_MD5};
-- schuljahr_fluege_alle und schuljahr_gruppe: keine Zeile. Nach dem Einspielen: Werte wie im Kopf von sj_s3_einspielen.sql.
select p.oid::regprocedure as funktion, md5(p.prosrc) as md5, length(p.prosrc) as laenge
  from pg_proc p
 where p.oid in (to_regprocedure('schule.schuljahr_stand(bigint)'), to_regprocedure('schule.schuljahr_fluege(bigint)'),
                 to_regprocedure('schule.schuljahr_fluege_alle(bigint, boolean)'), to_regprocedure('schule.schuljahr_gruppe(bigint, text)'))
 order by 1;
"""


def plausi_sql():
    """Reine SELECT-Abfrage (vor dem Einspielen lauffähig): neue Zahl je Schulart/Klasse neben der heutigen Flug-Zahl der App und dem heutigen
    Prozent (nur eigene Schulart, −1/+1). Rechnet mit demselben Text wie schuljahr_fluege_alle (Kind-ID in par eintragen)."""
    fa = FA_BODY.strip().rstrip(';')
    fa = fa.replace("schule.schuljahr_gruppe(p_l, x.sa)",
                    "case when x.sa = k.sa then schule.kind_gruppe(k.id) when x.sa = 'gym_by' then 'gym_by' else schule.kind_zweig(x.sa, null) end")
    fa = fa.replace('p_voll', 'false').replace('p_l', '(select kind from par)')
    assert 'schuljahr_gruppe' not in fa and 'p_l' not in fa
    fa = '\n'.join('    ' + z if z.strip() else z for z in fa.split('\n'))
    return f"""-- SJ-S3 Plausibilitätsprobe (reine SELECT-Abfrage, ändert nichts, vor dem Einspielen lauffähig). Erzeugt von tools/tests/sj_s3_einspielen.py.
-- Kind-ID unten in par eintragen. Je Schulart und Klasse:
--   app_fluege      = heutige Flug-Zahl der App („3/10 Flüge“: alle Mathe-Themen mit thema_jahrgang[Schulart] = Klasse bzw. MYP-Jahr; lernStandModell.zahl)
--   ohne_inhalt     = davon ohne Einheit im Status geprueft/freigegeben (keine Etappen; zählen nicht im Prozent)
--   ohne_basisquelle= davon ohne aktive Basis-Lehrplanquelle dieser Schulart (nur klasse_fest; zählen als Zusatz, auch bei IB)
--   pflicht_fluege  = Nenner-Flüge der neuen Zahl (Pflicht laut Lehrplan dieser Schulart, mit Inhalt), fertig = davon fertig
--   zusatz_fluege   = übrige Flüge mit Inhalt (Zusatz dieser Gruppe oder nur klasse_fest ohne Basis-Lehrplan)
--   etappen_gesamt, etappen_gelandet, prozent_neu = neue Zahl; prozent_heute = heutiger Wert aus schuljahr_stand (nur eigene Schulart, −1/+1)
with par as (select 0::bigint as kind),   -- <<< Kind-ID hier eintragen
fa (schulart, gruppe, klasse, thema_id, mit_einheit, basis, pflicht, pflicht_alt, alt, eingeplant, stufe, etappen, gelandet, fertig, etappen_pflicht, gelandet_pflicht, kuer, gelandet_kuer) as (
FA_HIER
),
heute as (select j from par, jsonb_array_elements(schule.schuljahr_stand(par.kind)->'klassen') j)
select fa.schulart, fa.gruppe, fa.klasse, case when fa.schulart = 'ib_myp' then fa.klasse - 5 end as myp_jahr,
       count(*) as app_fluege, count(*) filter (where not fa.mit_einheit) as ohne_inhalt, count(*) filter (where not fa.basis) as ohne_basisquelle,
       count(*) filter (where fa.pflicht and fa.mit_einheit) as pflicht_fluege,
       count(*) filter (where fa.pflicht and fa.mit_einheit and fa.fertig) as fertig,
       count(*) filter (where not fa.pflicht and fa.mit_einheit) as zusatz_fluege,
       coalesce(sum(fa.etappen) filter (where fa.pflicht and fa.mit_einheit), 0) as etappen_gesamt,
       coalesce(sum(fa.gelandet) filter (where fa.pflicht and fa.mit_einheit), 0) as etappen_gelandet,
       case when coalesce(sum(fa.etappen) filter (where fa.pflicht and fa.mit_einheit), 0) > 0
            then round(100.0 * sum(fa.gelandet) filter (where fa.pflicht and fa.mit_einheit) / sum(fa.etappen) filter (where fa.pflicht and fa.mit_einheit))::int end as prozent_neu,
       (select (h.j->>'prozent')::int from heute h, schule.lernender l, par
         where l.id = par.kind and coalesce(l.schulart, 'gym_by') = fa.schulart and (h.j->>'klasse')::int = fa.klasse) as prozent_heute
  from fa
 group by fa.schulart, fa.gruppe, fa.klasse
 order by case fa.schulart when 'gym_by' then 1 when 'rs_by' then 2 else 3 end, fa.klasse;
""".replace('FA_HIER', fa)


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'sj_s3_einspielen.sql': e, AUS / 'sj_s3_probe.sql': paket(True),
            AUS / 'sj_s3_md5_lesen.sql': MD5_LESEN, AUS / 'sj_s3_plausi.sql': plausi_sql()}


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
