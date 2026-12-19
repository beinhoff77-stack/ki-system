-- Drift-Messung vor einheit_abgleichen (Auftrag Generator-Sperre, Werkstatt 1962). Nur lesend, keine Tabelle wird geändert.
-- Erzeugt von tools/abgleich_sql.py --migration drift. Der Text der Funktion steht in tools/abgleich_drift_body.sql.
-- Nicht ausgeführt – der Haupt-Chat spielt ein (nur Funktionen, kein DROP, kein DELETE, kein UPDATE auf Daten).

create or replace function schule.abgleich_drift(p jsonb, p_fehlende text default 'lassen') returns jsonb
language sql stable security definer set search_path to '' as $abgd$-- Drift-Messung vor einheit_abgleichen (nur lesend). $1 = Themendatei als jsonb, $2 = p_fehlende ('lassen' | 'sperren' | 'loeschen').
-- Quelle für schule.abgleich_drift (Migration, von tools/abgleich_sql.py --migration erzeugt) und für den Inline-Aufruf (tools/abgleich_sql.py --messen).
-- Ergebnis: Zahlen und Listen; "verlust" nennt, was der Abgleich der Datenbank entziehen oder überschreiben würde.
with pp as (select $1::jsonb p, $2::text m),
e as (select e.id, e.inhalt, coalesce(t.teil_stamm, t.id) fam
        from schule.einheit e join schule.thema t on t.id = e.thema_id, pp
       where e.thema_id = (pp.p->>'thema_id')::bigint and t.schluessel = pp.p->>'thema_schluessel' and e.status <> 'ersetzt'
       order by e.version desc limit 1),
fe as (select x->>'lernziel' lz, x from pp, jsonb_array_elements(pp.p->'inhalt'->'etappen') x),
de as (select x->>'lernziel' lz, x from e, jsonb_array_elements(e.inhalt->'etappen') x),
ft as (select x->>'k' k from pp, jsonb_array_elements(coalesce(pp.p->'inhalt'->'teilfaehigkeiten', '[]'::jsonb)) x),
dt as (select x->>'k' k from e, jsonb_array_elements(coalesce(e.inhalt->'teilfaehigkeiten', '[]'::jsonb)) x),
anderswo as (select x->>'lernziel' lz from schule.einheit e2 join schule.thema t2 on t2.id = e2.thema_id, e, jsonb_array_elements(e2.inhalt->'etappen') x
              where coalesce(t2.teil_stamm, t2.id) = e.fam and e2.id <> e.id and e2.status <> 'ersetzt'),
fa as (select a, a->'f' fr, case when a ? 'a' then a->'a' end an from pp, jsonb_array_elements(pp.p->'aufgaben') a),
da as (select b.* from schule.aufgabe b, e where b.einheit_id = e.id and b.pool is distinct from 'expedition'),
tf_a as (select b.id from schule.aufgabe b join schule.einheit e2 on e2.id = b.einheit_id join schule.thema t2 on t2.id = e2.thema_id, e
          where coalesce(t2.teil_stamm, t2.id) = e.fam and e2.id <> e.id and b.pool is distinct from 'expedition'
            and exists (select 1 from fa where fa.fr = b.frage and fa.an is not distinct from b.antworten)
            and not exists (select 1 from da where da.frage = b.frage and da.antworten is not distinct from b.antworten)),
m as (select fa.a, da.id did, da.freigegeben,
             (da.loesung, da.tipp, da.loesungsweg, da.stufe, da.variante_gruppe, da.pool, da.typ)
               is distinct from (fa.a->'o', fa.a->>'h', fa.a->>'w', (fa.a->>'s')::smallint, fa.a->>'l', fa.a->>'p', fa.a->>'g') geaendert
        from fa left join da on da.frage = fa.fr and da.antworten is not distinct from fa.an),
z as (select
  (select count(*) from fe) et_datei, (select count(*) from de) et_db,
  (select coalesce(jsonb_agg(lz order by lz), '[]') from de where lz not in (select lz from fe)) et_nur_db,
  (select coalesce(jsonb_agg(fe.lz order by fe.lz), '[]') from fe join de on de.lz = fe.lz where fe.x is distinct from de.x) et_geaendert,
  (select coalesce(jsonb_agg(distinct fe.lz), '[]') from fe where fe.lz not in (select lz from de) and fe.lz in (select lz from anderswo)) et_in_teil,
  (select coalesce(jsonb_agg(k order by k), '[]') from dt where k not in (select k from ft)) tf_nur_db,
  (select coalesce(jsonb_agg(k), '[]') from (select k from (values ('etappen'), ('abschnitte'), ('merke'), ('ziel'), ('teilfaehigkeiten')) v(k), e, pp
     where e.inhalt ? k and not (pp.p->'inhalt' ? k)) s) schluessel_fehlen,
  (select e.inhalt->'abschnitte' is distinct from pp.p->'inhalt'->'abschnitte' from e, pp) abschnitte_anders,
  (select e.inhalt->'teilfaehigkeiten' is distinct from pp.p->'inhalt'->'teilfaehigkeiten' from e, pp) teilfaehigkeiten_anders,
  (select count(*) from fa) au_datei,
  (select count(*) from da) au_db,
  (select count(*) from da where freigegeben) au_db_frei,
  (select count(*) from m where did is not null) au_gleicher_schluessel,
  (select count(*) from m where did is not null and geaendert) au_geaendert,
  (select coalesce(jsonb_agg(distinct a->>'l'), '[]') from m where did is not null and geaendert) au_geaendert_lz,
  (select count(*) from m where did is null) au_neu_in_einheit,
  (select count(*) from da where not exists (select 1 from fa where fa.fr = da.frage and fa.an is not distinct from da.antworten)) au_nur_db,
  (select count(*) from da where da.freigegeben and not exists (select 1 from fa where fa.fr = da.frage and fa.an is not distinct from da.antworten)) au_nur_db_frei,
  (select coalesce(jsonb_object_agg(l, n), '{}') from (select coalesce(da.variante_gruppe, '~') l, count(*) n from da
     where da.freigegeben and not exists (select 1 from fa where fa.fr = da.frage and fa.an is not distinct from da.antworten) group by 1) s) au_nur_db_frei_je_lernziel),
in_teil as (select count(*) n from (select distinct fa.a from fa join tf_a on true
              join schule.aufgabe b on b.id = tf_a.id and b.frage = fa.fr and fa.an is not distinct from b.antworten) s)
select jsonb_build_object(
  'einheit_id', (select id from e), 'modus', (select m from pp),
  'etappen', jsonb_build_object('datei', z.et_datei, 'db', z.et_db, 'nur_db', z.et_nur_db, 'geaendert', z.et_geaendert, 'in_anderer_einheit', z.et_in_teil),
  'inhalt', jsonb_build_object('teilfaehigkeiten_nur_db', z.tf_nur_db, 'schluessel_fehlen', z.schluessel_fehlen, 'abschnitte_anders', z.abschnitte_anders, 'teilfaehigkeiten_anders', z.teilfaehigkeiten_anders),
  'aufgaben', jsonb_build_object('datei', z.au_datei, 'db', z.au_db, 'db_frei', z.au_db_frei, 'gleicher_schluessel', z.au_gleicher_schluessel,
      'geaendert', z.au_geaendert, 'geaendert_lernziele', z.au_geaendert_lz, 'in_anderer_einheit', (select n from in_teil), 'neu', z.au_neu_in_einheit,
      'nur_db', z.au_nur_db, 'nur_db_frei', z.au_nur_db_frei, 'nur_db_frei_je_lernziel', z.au_nur_db_frei_je_lernziel),
  'verlust', (select coalesce(jsonb_object_agg(k, n), '{}') from (values
      ('etappen_nur_db', jsonb_array_length(z.et_nur_db)),
      ('etappen_geaendert', jsonb_array_length(z.et_geaendert)),
      ('etappen_in_anderer_einheit', jsonb_array_length(z.et_in_teil)),
      ('teilfaehigkeiten_nur_db', jsonb_array_length(z.tf_nur_db)),
      ('schluessel_fehlen', jsonb_array_length(z.schluessel_fehlen)),
      ('aufgaben_geaendert', z.au_geaendert),
      ('aufgaben_in_anderer_einheit', (select n from in_teil)),
      ('aufgaben_nur_db_frei', case when (select m from pp) in ('sperren', 'loeschen') then z.au_nur_db_frei else 0 end)) v(k, n) where n > 0))
from z$abgd$;
revoke all on function schule.abgleich_drift(jsonb, text) from public, anon, authenticated;

create or replace function schule.einheit_abgleichen_geschuetzt(p jsonb, p_fehlende text default 'lassen', p_erlaubt jsonb default '{}'::jsonb) returns jsonb
language plpgsql security definer set search_path to '' as $abgg$
declare d jsonb; v record; r jsonb;
begin
  d := schule.abgleich_drift(p, p_fehlende);
  for v in select key k, (value #>> '{}')::int n from jsonb_each(coalesce(d->'verlust', '{}'::jsonb)) loop
    if not coalesce(p_erlaubt->>v.k = 'alle' or (p_erlaubt->>v.k ~ '^[0-9]+$' and (p_erlaubt->>v.k)::int >= v.n), false) then
      raise exception 'Abgleich abgebrochen (Drift %: %). Messung: %', v.k, v.n, d;
    end if;
  end loop;
  perform set_config('schule.abgleich_geprueft', 'ja', true);
  r := schule.einheit_abgleichen(p, p_fehlende);
  perform set_config('schule.abgleich_geprueft', '', true);
  return r || jsonb_build_object('drift', d);
end $abgg$;
revoke all on function schule.einheit_abgleichen_geschuetzt(jsonb, text, jsonb) from public, anon, authenticated;
comment on function schule.abgleich_drift(jsonb, text) is 'Misst vor einheit_abgleichen, was Datei und Datenbank unterscheidet (nur lesend)';
comment on function schule.einheit_abgleichen_geschuetzt(jsonb, text, jsonb) is 'einheit_abgleichen mit Drift-Prüfung; bricht bei nicht erlaubtem Verlust ab';
