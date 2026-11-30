-- VTW1-RR Regel rr.ueberschlag für 5 Aufgaben (PROBELAUF (rollt am Ende ALLES zurück)). Erzeugt mit tools/vtest_sql.py (Inhalts-Commit 2b6ffef57796). NICHT ohne den Satz des Nutzers ausführen.
-- Ordnet den Aufgaben VT1A-046, VT1A-047, VT1A-048, VT1A-049, VT1A-050 (Lernziel ueberschlag, Einheit 44) die Regel rr.ueberschlag zu (schule.aufgabe_regel, nur INSERT).
-- Text der Regel (Katalog): inhalte/plan/neuer-stil/katalog-rr-ueberschlag.json – in der Datenbank gibt es keinen Regel-Katalog (aufgabe_regel prüft nur die Schreibweise).
-- VORAUSSETZUNG: Aufgaben-Paket vtest_w1_einspielen.sql eingespielt (die Aufgaben werden über schule.aufgabe_vtest.kennung gefunden). Zustände: alle ohne Regel -> zuordnen;
-- alle mit genau dieser Regel -> nichts; sonst Abbruch. Ein Aufruf, eine Transaktion, kein BEGIN/COMMIT. Keine Lernpause nötig.
select set_config('lock_timeout', '3s', true), set_config('statement_timeout', '60s', true);
do $vtr$
declare n_da int; n_ohne int; n_gleich int; cnt int; v_kurz text; xid_ xid := pg_current_xact_id()::xid;
begin
  if to_regclass('schule.aufgabe_vtest') is null or to_regclass('schule.aufgabe_regel') is null then raise exception 'VTW1-RR ABBRUCH: erst VTEST-S und RB-S einspielen'; end if;
  create temp table vt_r on commit drop as select x.*, (select k.aufgabe_id from schule.aufgabe_vtest k join schule.aufgabe a on a.id = k.aufgabe_id
      where k.kennung = x.k and a.einheit_id = x.e and a.variante_gruppe = x.l) id from (values ('VT1A-046', 44, 'ueberschlag'), ('VT1A-047', 44, 'ueberschlag'), ('VT1A-048', 44, 'ueberschlag'), ('VT1A-049', 44, 'ueberschlag'), ('VT1A-050', 44, 'ueberschlag')) x(k, e, l);
  select count(id), count(*) filter (where id is not null and not exists (select 1 from schule.aufgabe_regel r where r.aufgabe_id = vt_r.id)),
         count(*) filter (where exists (select 1 from schule.aufgabe_regel r where r.aufgabe_id = vt_r.id and r.regel = 'rr.ueberschlag')) into n_da, n_ohne, n_gleich from vt_r;
  if n_da <> 5 then raise exception 'VTW1-RR ABBRUCH: % von 5 Aufgaben gefunden – erst das Aufgaben-Paket der Welle 1 einspielen', n_da; end if;
  if n_ohne = 5 then
    insert into schule.aufgabe_regel (aufgabe_id, regel) select id, 'rr.ueberschlag' from vt_r order by id;
    get diagnostics cnt = row_count;
    if cnt <> 5 then raise exception 'VTW1-RR ABBRUCH: % statt 5 Zuordnungen geschrieben', cnt; end if;
    v_kurz := format('VTW1-RR BERICHT: rr.ueberschlag %s Aufgaben zugeordnet', cnt);
  elsif n_gleich = 5 then v_kurz := 'VTW1-RR BERICHT: schon zugeordnet, nichts geändert';
  else raise exception 'VTW1-RR ABBRUCH: Zwischenstand (ohne Regel %, mit rr.ueberschlag %, andere Regel %)', n_ohne, n_gleich, 5 - n_ohne - n_gleich; end if;
  if (select count(*) from schule.aufgabe_regel where xmin = xid_) <> (case when n_ohne = 5 then 5 else 0 end) then raise exception 'VTW1-RR ABBRUCH: unerwartete Schreibvorgänge'; end if;
  raise exception '% | PROBELAUF bestanden, ALLES zurückgerollt (nichts eingespielt)', v_kurz;
end $vtr$;
