-- Probelauf Lehrplan beider Kinder (Soll-Liste Mathe-Profi 8aff7f72, Auftrag 9)
-- Läuft in einem DO-Block und endet IMMER mit einer Ausnahme -> alles wird zurückgerollt.
-- Vorher prüfen: select lernender_id, now() - max(am) from schule.versuch where lernender_id in (1,2) group by 1;  (mindestens 30 Minuten Ruhe)
-- Revisionen beim Lesen am 26.11.: Kind 1 = 14, Kind 2 = 60. Ändert sich das, Liste neu abgleichen.
do $$
declare
  k1 jsonb := '{"revision":14,"eintraege":[
    {"block_id":49},{"block_id":83},{"block_id":48},{"block_id":64},{"block_id":96},
    {"block_id":55},{"block_id":81},{"block_id":87},{"block_id":54},{"block_id":231},{"block_id":95},
    {"block_id":85},{"block_id":86,"ausgelassen":[101]},{"block_id":63},
    {"block_id":47},{"block_id":46},{"block_id":94},{"block_id":45},{"block_id":82},
    {"block_id":53},{"block_id":114},{"block_id":44},{"block_id":52}]}';
  k2 jsonb := '{"revision":60,"eintraege":[
    {"block_id":60},{"block_id":82},{"block_id":61},{"block_id":108},{"block_id":231},{"block_id":73},
    {"block_id":80},{"block_id":72},{"block_id":59},{"block_id":107},{"block_id":71},{"block_id":92},
    {"block_id":79},{"block_id":236},{"block_id":84},{"block_id":86,"ausgelassen":[]},{"block_id":112},{"block_id":111},
    {"block_id":233},{"block_id":234},{"block_id":235},
    {"block_id":62},{"block_id":232},{"block_id":63},
    {"block_id":44},{"block_id":53},{"block_id":96},{"block_id":94},{"block_id":114},{"block_id":52},
    {"block_id":49},{"block_id":48},{"block_id":47},{"block_id":46},{"block_id":45},{"block_id":55},{"block_id":54},
    {"block_id":64},{"block_id":83},{"block_id":87},{"block_id":85},{"block_id":95},
    {"block_id":81,"kann_wdh_themen":[43]},
    {"block_id":238},{"block_id":93}]}';
  v_vor jsonb; v_nach jsonb; r1 jsonb; r2 jsonb;
begin
  select jsonb_build_object(
    'route', (select jsonb_agg(jsonb_build_object('k', lernender_id, 'b', block_id, 'art', art, 'st', status, 'ks', kann_schon, 'kw', kann_wdh_themen, 'aus', ausgelassen) order by lernender_id, art, position) from schule.route where lernender_id in (1,2) and status <> 'entfernt'),
    'sterne', (select jsonb_object_agg(lernender_id, s) from (select lernender_id, sum(menge) s from schule.sterne where lernender_id in (1,2) group by 1) x),
    'sterne_n', (select count(*) from schule.sterne where lernender_id in (1,2)),
    'versuche', (select count(*) from schule.versuch where lernender_id in (1,2)),
    'karten', (select jsonb_object_agg(lernender_id, n) from (select lernender_id, count(*) n from schule.karte_stand where lernender_id in (1,2) group by 1) x),
    'karten_sitzt', (select jsonb_object_agg(lernender_id, n) from (select lernender_id, count(*) n from schule.karte_stand where lernender_id in (1,2) and sitzt group by 1) x),
    'andere', (select md5(string_agg(r::text, '|' order by id)) from schule.route r where lernender_id not in (1,2))
  ) into v_vor;
  r1 := schule.plan_setzen_intern(1, k1, 'projektleiter-probe');
  r2 := schule.plan_setzen_intern(2, k2, 'projektleiter-probe');
  set constraints all immediate;
  select jsonb_build_object(
    'route', (select jsonb_agg(jsonb_build_object('k', r.lernender_id, 'pos', r.position, 'f', b.schluessel, 'art', r.art, 'st', r.status, 'ks', r.kann_schon, 'kw', r.kann_wdh_themen, 'aus', r.ausgelassen) order by r.lernender_id, r.art, r.position) from schule.route r join schule.block b on b.id = r.block_id where r.lernender_id in (1,2) and r.status <> 'entfernt' and r.art = 'normal'),
    'sterne', (select jsonb_object_agg(lernender_id, s) from (select lernender_id, sum(menge) s from schule.sterne where lernender_id in (1,2) group by 1) x),
    'sterne_n', (select count(*) from schule.sterne where lernender_id in (1,2)),
    'versuche', (select count(*) from schule.versuch where lernender_id in (1,2)),
    'karten', (select jsonb_object_agg(lernender_id, n) from (select lernender_id, count(*) n from schule.karte_stand where lernender_id in (1,2) group by 1) x),
    'karten_sitzt', (select jsonb_object_agg(lernender_id, n) from (select lernender_id, count(*) n from schule.karte_stand where lernender_id in (1,2) and sitzt group by 1) x),
    'andere', (select md5(string_agg(r::text, '|' order by id)) from schule.route r where lernender_id not in (1,2))
  ) into v_nach;
  raise exception 'PROBE (zurückgerollt) r1=% r2=% VOR=% NACH=%', r1, r2, v_vor - 'route', v_nach;
end $$;
