-- STUFE3-REGEL Variante (b) – schwer_ok nicht gelandeter Karten zurücksetzen, deren schwere Aufgabe NUR mit zu leichten Aufgaben erfüllt war (Probelauf – rollt am Ende ALLES zurück).
-- NUR nach Entscheidung des Nutzers; Voraussetzung: STUFE3-REGEL eingespielt. Gelandete Karten bleiben unberührt (nichts wird aberkannt).
-- Erzeugt von tools/tests/stufe3_regel_einspielen.py. Jede zurückgesetzte Karte wird in schule.stufe3_regel_zurueck festgehalten (Rücknahme möglich).
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Zweitlauf: nichts mehr zu tun.
do $s3z$
declare n int := 0; n_vor int; v_kurz text;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.aufgabe_nicht_schwer') is null or to_regprocedure('schule.aufgabe_schwer_zaehlt(schule.aufgabe)') is null then
    raise exception 'STUFE3-REGEL ZURÜCKSETZEN ABBRUCH – nichts geändert: STUFE3-REGEL ist nicht eingespielt'; end if;
  if to_regclass('schule.stufe3_regel_zurueck') is null then
    execute 'create table schule.stufe3_regel_zurueck (lernender_id bigint not null, einheit_id bigint not null, lernziel text not null, am timestamptz not null default now(), '
            'primary key (lernender_id, einheit_id, lernziel, am))';
    execute 'alter table schule.stufe3_regel_zurueck enable row level security';
    execute 'revoke all on table schule.stufe3_regel_zurueck from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.stufe3_regel_zurueck from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.stufe3_regel_zurueck from authenticated'; end if;
    execute $s3x$comment on table schule.stufe3_regel_zurueck is 'STUFE3-REGEL Variante b: zurückgesetztes schwer_ok nicht gelandeter Karten (zur Rücknahme)'$s3x$;
  end if;
  with gel as (select n.aufgabe_id from schule.aufgabe_nicht_schwer n),
  kk as (select k.lernender_id, k.einheit_id, k.lernziel, k.sitzt, k.gesetzt_am is not null gesetzt,
                 exists (select 1 from jsonb_object_keys(k.gezaehlt) g join schule.aufgabe a on a.id = g::bigint where a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                          and a.id in (select gel.aufgabe_id from gel gel)) mit_zu_leichter,
                 exists (select 1 from jsonb_object_keys(k.gezaehlt) g join schule.aufgabe a on a.id = g::bigint where a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                          and a.id not in (select gel.aufgabe_id from gel gel)) mit_echter,
                 not exists (select 1 from schule.aufgabe b where b.einheit_id = k.einheit_id and b.variante_gruppe = k.lernziel and b.pool = 'uebung' and b.freigegeben
                              and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                              and b.id not in (select gel.aufgabe_id from gel gel)) schutzregel
            from schule.karte_stand k where k.schwer_ok),
  nur as (select * from kk where kk.mit_zu_leichter and not kk.mit_echter and not kk.schutzregel)
  select count(*) into n_vor from nur where not nur.sitzt;
  with gel as (select n.aufgabe_id from schule.aufgabe_nicht_schwer n),
  kk as (select k.lernender_id, k.einheit_id, k.lernziel, k.sitzt, k.gesetzt_am is not null gesetzt,
                 exists (select 1 from jsonb_object_keys(k.gezaehlt) g join schule.aufgabe a on a.id = g::bigint where a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                          and a.id in (select gel.aufgabe_id from gel gel)) mit_zu_leichter,
                 exists (select 1 from jsonb_object_keys(k.gezaehlt) g join schule.aufgabe a on a.id = g::bigint where a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                          and a.id not in (select gel.aufgabe_id from gel gel)) mit_echter,
                 not exists (select 1 from schule.aufgabe b where b.einheit_id = k.einheit_id and b.variante_gruppe = k.lernziel and b.pool = 'uebung' and b.freigegeben
                              and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                              and b.id not in (select gel.aufgabe_id from gel gel)) schutzregel
            from schule.karte_stand k where k.schwer_ok),
  nur as (select * from kk where kk.mit_zu_leichter and not kk.mit_echter and not kk.schutzregel),
  w as (update schule.karte_stand k set schwer_ok = false from nur
         where not nur.sitzt and k.lernender_id = nur.lernender_id and k.einheit_id = nur.einheit_id and k.lernziel = nur.lernziel and not k.sitzt and k.schwer_ok
        returning k.lernender_id, k.einheit_id, k.lernziel)
  insert into schule.stufe3_regel_zurueck (lernender_id, einheit_id, lernziel) select w.lernender_id, w.einheit_id, w.lernziel from w;
  get diagnostics n = row_count;
  if n <> n_vor then raise exception 'STUFE3-REGEL ZURÜCKSETZEN ABBRUCH – nichts geändert: % statt % Karten', n, n_vor; end if;
  if exists (with gel as (select n.aufgabe_id from schule.aufgabe_nicht_schwer n), kk as (select k.lernender_id, k.einheit_id, k.lernziel, k.sitzt, k.gesetzt_am is not null gesetzt,
                 exists (select 1 from jsonb_object_keys(k.gezaehlt) g join schule.aufgabe a on a.id = g::bigint where a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                          and a.id in (select gel.aufgabe_id from gel gel)) mit_zu_leichter,
                 exists (select 1 from jsonb_object_keys(k.gezaehlt) g join schule.aufgabe a on a.id = g::bigint where a.stufe = 3 and (a.typ is null or a.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                          and a.id not in (select gel.aufgabe_id from gel gel)) mit_echter,
                 not exists (select 1 from schule.aufgabe b where b.einheit_id = k.einheit_id and b.variante_gruppe = k.lernziel and b.pool = 'uebung' and b.freigegeben
                              and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in ('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung'))
                              and b.id not in (select gel.aufgabe_id from gel gel)) schutzregel
            from schule.karte_stand k where k.schwer_ok),
  nur as (select * from kk where kk.mit_zu_leichter and not kk.mit_echter and not kk.schutzregel) select 1 from nur where not nur.sitzt) then
    raise exception 'STUFE3-REGEL ZURÜCKSETZEN ABBRUCH – nichts geändert: danach noch Karten übrig'; end if;
  v_kurz := format('%s nicht gelandete Karten zurückgesetzt (je Kind: %s)', n,
                   (select coalesce(string_agg(q.l || ':' || q.n, ', '), '–') from (select z.lernender_id l, count(*) n from schule.stufe3_regel_zurueck z
                     where z.am = now() group by 1 order by 1) q));
  raise exception 'STUFE3-REGEL ZURÜCKSETZEN PROBELAUF bestanden – % – ALLES zurückgerollt (nichts eingespielt)', v_kurz;
end $s3z$;
