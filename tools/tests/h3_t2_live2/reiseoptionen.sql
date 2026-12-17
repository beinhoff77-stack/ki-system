CREATE OR REPLACE FUNCTION schule.reiseoptionen(p_lernender bigint)
 RETURNS jsonb
 LANGUAGE sql
 STABLE
AS $function$
  with l as (select * from schule.lernender where id = p_lernender),
  st as (select r.block_id, r.status, r.kann_schon, r.art from schule.route r where r.lernender_id = p_lernender),
  ok as (select block_id from st where status = 'fertig' or kann_schon
         union select u.block_id from schule.visum_uebergang u where u.lernender_id = p_lernender /* TL-S 6: Visum-Übergang */),
  naechste as (
    select distinct on (b.kontinent_id) b.id, b.kontinent_id, b.titel, b.ziel_klasse, b.module, s.art, s.status
    from schule.block b join st s on s.block_id = b.id
    where s.status <> 'fertig' and not s.kann_schon and s.art <> 'zusatz' and not schule.zusatz_ort(p_lernender, b.id) /* ZP-S */
    order by b.kontinent_id, b.reihenfolge
  ),
  bewertet as (
    select n.*, k.titel as kontinent, k.reihenfolge as kord,
      coalesce((select jsonb_agg(jsonb_build_object('ort', bb.titel, 'kontinent', kk.titel))
                from schule.v_ort_visum v join schule.block bb on bb.id = v.braucht_ort_id join schule.kontinent kk on kk.id = bb.kontinent_id
                where v.ort_id = n.id and v.braucht_ort_id not in (select block_id from ok) and v.gruppe = schule.kind_gruppe((select id from l)) /* TL-S: Visum je Gruppe */), '[]'::jsonb) as fehlt,
      (n.ziel_klasse is not null and n.ziel_klasse < (select klasse from l)) as rueckstand
    from naechste n join schule.kontinent k on k.id = n.kontinent_id
  ),
  rueck as (select r.block_id from schule.route r where r.lernender_id = p_lernender and r.art = 'rueckreise' and r.status in ('offen','laeuft'))
  select jsonb_build_object(
    'klasse', (select klasse from l),
    'modus', case when exists (select 1 from rueck) then 'rueckreise'
                  when exists (select 1 from bewertet where rueckstand and fehlt = '[]'::jsonb) then 'pflicht' else 'frei' end,
    'optionen', coalesce((select jsonb_agg(jsonb_build_object('ort_id', id, 'ort', titel, 'kontinent', kontinent, 'klasse', ziel_klasse,
                     'rueckstand', rueckstand, 'visum_fehlt', fehlt, 'laeuft', status = 'laeuft') order by rueckstand desc, ziel_klasse nulls last, kord)
              from bewertet
              where (not exists (select 1 from bewertet where rueckstand and fehlt = '[]'::jsonb) or rueckstand)), '[]'::jsonb)
  )
$function$
