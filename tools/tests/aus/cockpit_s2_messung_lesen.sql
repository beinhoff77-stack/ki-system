-- COCKPIT-S2: Laufzeit-Messung für die Produktivdatenbank VOR dem Einspielen (Gegenprüfung 1372) – nur lesen: eine Transaktion READ ONLY, endet mit rollback.
-- Erzeugt von tools/tests/cockpit_s2_einspielen.py. Misst je aktivem Kind die schon live vorhandenen Bausteine, auf denen S2 aufsetzt:
-- schule.cockpit_lesen (S1), schule.cockpit_bearbeitungen (S1, 60 Tage), schule.mischkarten_waehlen (WD-6) – einmal mit den eingestellten JIT-Werten,
-- einmal mit jit = off. Zu vergleichen: „Execution Time“ und ein Block „JIT:“ (Kompilierzeit). Im Nachbau kostete erzwungenes JIT 12–32 s, ohne JIT
-- Millisekunden; S2 setzt deshalb jit = off an seinen Einstiegsfunktionen (schule.cockpit_lesen, schule.mischkarten, cockpit_np_karten usw.).
-- Nach dem Einspielen dieselbe Datei noch einmal: beide Durchläufe sollten dann für cockpit_lesen gleich schnell sein.
begin transaction read only;
select version(), pg_jit_available() jit_verfuegbar, current_setting('jit') jit, current_setting('jit_above_cost') jit_above_cost,
       current_setting('jit_inline_above_cost') jit_inline_above_cost, current_setting('jit_optimize_above_cost') jit_optimize_above_cost,
       (select count(*) from schule.lernender where aktiv) kinder;
-- 1. wie eingestellt
explain (analyze, buffers, settings) select l.id, length(schule.cockpit_lesen(l.id)::text) from schule.lernender l where l.aktiv;
explain (analyze, buffers, settings) select l.id, (select count(*) from schule.cockpit_bearbeitungen(l.id, current_date - 60)) from schule.lernender l where l.aktiv;
explain (analyze, buffers, settings) select l.id, jsonb_array_length(schule.mischkarten_waehlen(l.id,
    (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.lernender_id = l.id and v.testsitzung_id is null
      order by v.am desc, v.id desc limit 1), 50)) from schule.lernender l where l.aktiv;
-- 2. ohne JIT (nur in dieser Transaktion)
set local jit = off;
explain (analyze, buffers, settings) select l.id, length(schule.cockpit_lesen(l.id)::text) from schule.lernender l where l.aktiv;
explain (analyze, buffers, settings) select l.id, (select count(*) from schule.cockpit_bearbeitungen(l.id, current_date - 60)) from schule.lernender l where l.aktiv;
explain (analyze, buffers, settings) select l.id, jsonb_array_length(schule.mischkarten_waehlen(l.id,
    (select a.einheit_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.lernender_id = l.id and v.testsitzung_id is null
      order by v.am desc, v.id desc limit 1), 50)) from schule.lernender l where l.aktiv;
rollback;
