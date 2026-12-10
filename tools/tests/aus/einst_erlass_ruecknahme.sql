-- EINST-ERLASS RÜCKNAHME – stellt die zwei Katalogzeilen wdh_erlass_direkt und wdh_erlass_sauber im Zustand vom 9.12.2026 wieder her (innere Regeln, gesperrt; Texte wie vorher).
-- Erzeugt von tools/tests/einst_erlass_einspielen.py. Revision wird NICHT zurückgesetzt (bleibt stehen, damit alte Formulare nie wieder gültig werden). schule.regel (Werte) bleibt: auf der Seite
-- geänderte Werte bleiben stehen und wirken weiter (der Leser karte_wdh_ereignis liest sie), sie werden NICHT auf 2 bzw. 1 zurückgesetzt. Funktionen und andere Zeilen werden nicht angefasst.
-- Abbruch „nichts geändert“: Zeilen weder wie vom Paket noch wie live; Zweitlauf: nichts zu tun. Eine do-Anweisung; lock_timeout 3 s; kein DELETE.
do $ez$
declare k text[] := array['wdh_erlass_direkt', 'wdh_erlass_sauber']; v_z text; v_a text; v_b text; v_rev int[]; v_z1 text; v_a1 text; v_b1 text;
  v_neu constant text := '731b991bb49042386c9d3cb69a06aef8'; v_alt constant text := '14fb6315891b3019bb0cd3be0f64097a'; v_q constant text := 'select (select md5(string_agg((to_jsonb(c) - ''revision'' - ''geaendert_am'')::text, ''|'' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel = any(array[''wdh_erlass_direkt'', ''wdh_erlass_sauber''])), (select md5(string_agg(to_jsonb(c)::text, ''|'' order by c.schluessel collate "C")) from schule.regel_katalog c where c.schluessel <> all(array[''wdh_erlass_direkt'', ''wdh_erlass_sauber''])), (select md5(string_agg(to_jsonb(x)::text, ''|'' order by x.schluessel collate "C")) from schule.regel x)';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.regel_katalog') is null then raise exception 'EINST-ERLASS RÜCKNAHME ABBRUCH – nichts geändert: EINST-S1 fehlt'; end if;
  perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
  perform 1 from schule.regel x where x.schluessel = any(k) order by x.schluessel for update;
  perform 1 from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel for update;
  if (select count(*) from schule.regel_katalog c where c.schluessel = any(k)) <> 2 then raise exception 'EINST-ERLASS RÜCKNAHME ABBRUCH – nichts geändert: die zwei Zeilen fehlen'; end if;
  execute v_q into v_z1, v_a, v_b;
  v_z := case v_z1 when v_alt then 'alt' when v_neu then 'neu' else 'abweichend' end;
  if v_z = 'abweichend' then raise exception 'EINST-ERLASS RÜCKNAHME ABBRUCH – nichts geändert: die zwei Zeilen sind weder wie vom Paket noch wie vorher (inzwischen geändert)'; end if;
  if v_z = 'alt' then raise notice 'EINST-ERLASS RÜCKNAHME: nichts zu tun (Zeilen schon im alten Zustand)'; return; end if;
  v_rev := array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C");
  update schule.regel_katalog c set untergruppe = v.ug, einstellbar = v.ei, stufe = v.st, min = v.mi, max = v.ma, schritt = v.sc, schreibbar = v.sb, info = v.info from (values
    ('wdh_erlass_direkt', 'Innere Regeln', 'nein-innere-Regel', null::smallint, null::jsonb, null::jsonb, null::jsonb, false, '{"titel": "Erlass nach direkter Landung", "einheit": "", "erklaerung": "Wie viele Wiederholungen nach direkter Landung und bestandener erster Wiederholung entfallen (heute 2).", "begruendung": "Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Erlass.", "risiko_grund": "Gelerntes würde zu früh nicht mehr wiederholt", "heutiger_wert": 2, "wirkung_hinweis": "", "bereich_geschaetzt": false}'::jsonb),
    ('wdh_erlass_sauber', 'Innere Regeln', 'nein-innere-Regel', null::smallint, null::jsonb, null::jsonb, null::jsonb, false, '{"titel": "Erlass nach sauberer Landung", "einheit": "", "erklaerung": "Wie viele Wiederholungen nach sauberer Landung entfallen (heute 1).", "begruendung": "Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor. Erlass.", "risiko_grund": "Gelerntes würde zu früh nicht mehr wiederholt", "heutiger_wert": 1, "wirkung_hinweis": "", "bereich_geschaetzt": false}'::jsonb)) v(k, ug, ei, st, mi, ma, sc, sb, info) where c.schluessel = v.k;
  execute v_q into v_z1, v_a1, v_b1;
  if v_z1 is distinct from v_alt or v_a1 is distinct from v_a or v_b1 is distinct from v_b
     or array(select c.revision from schule.regel_katalog c where c.schluessel = any(k) order by c.schluessel collate "C") is distinct from v_rev
     or (select count(*) from schule.regel_katalog where schreibbar) <> 17 or (select count(*) from schule.regel_katalog) <> 66 then
    raise exception 'EINST-ERLASS RÜCKNAHME ABBRUCH – nichts geändert: Selbstprüfung (Zeilen wie live, Revision, andere Zeilen, schule.regel, 17 schreibbar) nicht bestanden'; end if;
  raise notice 'EINST-ERLASS RÜCKNAHME: zwei Katalogzeilen wie vor dem Paket (Revision bleibt); schreibbar 17; Werte in schule.regel unverändert';
end $ez$;
