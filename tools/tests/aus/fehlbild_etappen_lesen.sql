-- Fehlbild-Nachtrag, Auswahl der ersten Etappen: REINE SELECT-Abfrage, ändert nichts, braucht kein Paket. Nur IDs und Zählungen (keine Texte, keine Antworten).
-- Je Kind (lernender_id 1, 2) zwei JSON-Zeilen:
--   fehler_etappen   die Etappen (einheit_id, lernziel) mit den meisten falschen Versuchen an Aufgaben OHNE hinterlegtes Fehlbild (höchstens 30), je Etappe:
--                    fehler (alle falschen Versuche, ohne Knobel/Expedition), endgueltig, fehler_ohne_fb, letzter (Tag), sitzt (Etappe gelandet),
--                    aufgaben (freigegeben, Pools uebung/sicherung/korrektur/test), ohne_fb, ohne_fb_je_typ {zahl, auswahl, luecken, …}
--   naechste_etappen die nächsten noch nicht gelandeten Etappen (höchstens 3 je Flug) in den Flügen, in denen das Kind in den letzten 14 Tagen
--                    gearbeitet hat, in Fahrplan-Reihenfolge (Platz in inhalt.etappen): nr, aufgaben, ohne_fb, ohne_fb_je_typ, fehler bisher
with
k as (select unnest(array[1, 2]::bigint[]) l),
a0 as (   -- Aufgaben je Etappe mit Fehlbild-Abdeckung
  select a.id, a.einheit_id, a.variante_gruppe lz, a.antworttyp,
         exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = a.id) mit_fb
    from schule.aufgabe a
   where coalesce(a.freigegeben, true) and a.pool in ('uebung', 'sicherung', 'korrektur', 'test') and coalesce(a.typ, '') <> 'knobel'),
et as (   -- Abdeckung je Etappe
  select einheit_id, lz, count(*) aufgaben, count(*) filter (where not mit_fb) ohne_fb,
         (select jsonb_object_agg(t, n) from (select y.antworttyp t, count(*) n from a0 y where y.einheit_id = a0.einheit_id and y.lz = a0.lz and not y.mit_fb
                                              group by y.antworttyp) q) ohne_fb_je_typ
    from a0 group by einheit_id, lz),
f as (    -- falsche Versuche der Kinder (ohne Knobel und Expedition)
  select v.lernender_id l, a.einheit_id, a.variante_gruppe lz, v.am, schule.fehler_endgueltig_am(v) is not null endgueltig,
         exists (select 1 from schule.aufgabe_fehlbild x where x.aufgabe_id = a.id) mit_fb
    from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
   where v.lernender_id in (1, 2) and v.richtig = false and a.pool <> 'expedition' and a.pool <> 'bonus' and coalesce(a.typ, '') <> 'knobel'),
fe as (
  select l, einheit_id, lz, count(*) fehler, count(*) filter (where endgueltig) endgueltig, count(*) filter (where not mit_fb) fehler_ohne_fb,
         max(am)::date letzter
    from f group by l, einheit_id, lz),
-- Fahrplan: Etappen der Flüge, in denen das Kind zuletzt gearbeitet hat
fl as (select distinct v.lernender_id l, a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
        where v.lernender_id in (1, 2) and v.am >= now() - interval '14 days'),
nx as (
  select fl.l, fl.einheit_id, q.x->>'lernziel' lz, q.nr,
         row_number() over (partition by fl.l, fl.einheit_id order by q.nr) rang
    from fl join schule.einheit e on e.id = fl.einheit_id
    cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality q(x, nr)
   where not exists (select 1 from schule.karte_stand s where s.lernender_id = fl.l and s.einheit_id = fl.einheit_id and s.lernziel = q.x->>'lernziel' and s.sitzt))
select jsonb_build_object('teil', 'fehler_etappen', 'lernender_id', k.l, 'etappen',
         (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('einheit_id', x.einheit_id, 'lernziel', x.lz, 'fehler', x.fehler, 'endgueltig', x.endgueltig,
                    'fehler_ohne_fb', x.fehler_ohne_fb, 'letzter', x.letzter,
                    'sitzt', (select s.sitzt from schule.karte_stand s where s.lernender_id = k.l and s.einheit_id = x.einheit_id and s.lernziel = x.lz),
                    'aufgaben', coalesce(et.aufgaben, 0), 'ohne_fb', coalesce(et.ohne_fb, 0), 'ohne_fb_je_typ', et.ohne_fb_je_typ))
                    order by x.fehler_ohne_fb desc, x.fehler desc, x.letzter desc), '[]'::jsonb)
            from (select * from fe where fe.l = k.l and fe.fehler_ohne_fb > 0 order by fe.fehler_ohne_fb desc, fe.fehler desc, fe.letzter desc limit 30) x
            left join et on et.einheit_id = x.einheit_id and et.lz = x.lz))::text abfrage
  from k
union all
select jsonb_build_object('teil', 'naechste_etappen', 'lernender_id', k.l, 'etappen',
         (select coalesce(jsonb_agg(jsonb_strip_nulls(jsonb_build_object('einheit_id', nx.einheit_id, 'lernziel', nx.lz, 'nr', nx.nr,
                    'aufgaben', coalesce(et.aufgaben, 0), 'ohne_fb', coalesce(et.ohne_fb, 0), 'ohne_fb_je_typ', et.ohne_fb_je_typ,
                    'fehler', (select fe.fehler from fe where fe.l = k.l and fe.einheit_id = nx.einheit_id and fe.lz = nx.lz)))
                    order by nx.einheit_id, nx.nr), '[]'::jsonb)
            from nx left join et on et.einheit_id = nx.einheit_id and et.lz = nx.lz
           where nx.l = k.l and nx.rang <= 3))::text
  from k
order by 1;
