CREATE OR REPLACE FUNCTION schule.test_antwort_intern(p_lernender bigint, p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
AS $function$
declare t schule.testsitzung; a schule.aufgabe; b jsonb;
begin
  select * into t from schule.testsitzung where id = (p_daten->>'sitzung_id')::bigint and lernender_id = p_lernender for update;
  if t.id is null then raise exception 'Testsitzung nicht gefunden' using errcode = 'P0001'; end if;
  if t.status <> 'laeuft' then raise exception 'Der Test ist schon abgegeben' using errcode = 'P0001'; end if;
  select * into a from schule.aufgabe where id = (p_daten->>'aufgabe_id')::bigint;
  if a.id is null or not (a.id = any(t.aufgaben)) then raise exception 'Aufgabe gehört nicht zu diesem Test' using errcode = 'P0001'; end if;
  b := schule.antwort_bewerten(a, p_daten->'antwort');
  if not (b->>'format_ok')::boolean then
    return jsonb_build_object('ok', true, 'format_ok', false, 'hinweis', b->>'hinweis');
  end if;
  insert into schule.versuch(lernender_id, aufgabe_id, testsitzung_id, client_id, antwort, richtig, punkte, punkte_max, hilfe, versuch_nr)
  values (p_lernender, a.id, t.id, coalesce(nullif(p_daten->>'client_id',''), 'srv:' || gen_random_uuid()), p_daten->'antwort', (b->>'richtig')::boolean,
          case when (b->>'richtig')::boolean then 1 else 0 end, 1, 0, 1)
  on conflict (testsitzung_id, aufgabe_id) where testsitzung_id is not null
  do update set antwort = excluded.antwort, richtig = excluded.richtig, punkte = excluded.punkte, am = now();
  return jsonb_build_object('ok', true, 'format_ok', true, 'gespeichert', true,
    'beantwortet', (select count(*) from schule.versuch v where v.testsitzung_id = t.id), 'gesamt', cardinality(t.aufgaben));
end $function$
