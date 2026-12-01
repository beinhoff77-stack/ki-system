-- NB-S: Nachbessern – eine wieder geöffnete Etappe schließt nach 3 eigenen richtigen Lösungen in Folge.
-- Anlass: Die Anzeige (schule.nachbessern: folge / folge_noetig = least(3, karte_ziel)) zeigte „3 von 3", die Etappe blieb aber offen,
-- weil schule.karte_buchen zum Wieder-Landen die volle Landeregel (schule.karte_landet) verlangte. Bei Etappen, die nach einer
-- früheren, niedrigeren Regel gelandet waren, fehlten dafür Belege. Der Kommentar im Code nennt als Absicht bereits
-- „wieder offen …, Belege bleiben, es fehlen 3 in Folge".
-- Änderung: genau eine Zeile in schule.karte_buchen. „Wieder geöffnet" = nicht gelandet, war schon einmal gelandet (sitzt_am gesetzt)
-- und wurde über die Wiederholung geöffnet (geoeffnet_am gesetzt; nur karte_buchen setzt diese Lage und stellt dabei folge auf 0).
-- Alles andere (erste Landung nach voller Regel, Wiederholung, Rücknahme gesetzter Etappen) bleibt unverändert.
-- Das Paket ändert keine Daten. Es bricht ab, wenn die Funktion nicht mehr dem geprüften Stand entspricht.
do $nb$
declare
  v_oid regprocedure := 'schule.karte_buchen(bigint,bigint,boolean,smallint,timestamp with time zone)'::regprocedure;
  v_src text; v_def text;
  v_alt constant text := 'if not v_war_gelandet and schule.karte_landet(k) then -- gemeinsame Landeregel';
  v_neu constant text := 'if not v_war_gelandet and (schule.karte_landet(k) or (k.sitzt_am is not null and k.geoeffnet_am is not null and k.folge >= least(3, v_ziel))) then -- gemeinsame Landeregel; NB-S: wieder geöffnete Etappe schließt nach 3 in Folge';
begin
  select prosrc into v_src from pg_proc where oid = v_oid;
  if md5(v_src) <> 'e4c479c2c50b33c73548aa5a94e6ef4c' then
    raise exception 'NB-S: schule.karte_buchen hat nicht den geprüften Stand (md5 %)', md5(v_src);
  end if;
  if (length(v_src) - length(replace(v_src, v_alt, ''))) / length(v_alt) <> 1 then
    raise exception 'NB-S: die zu ändernde Zeile kommt nicht genau einmal vor';
  end if;
  v_def := pg_get_functiondef(v_oid);
  execute replace(v_def, v_alt, v_neu);
  select prosrc into v_src from pg_proc where oid = v_oid;
  if position(v_neu in v_src) = 0 or position(v_alt in v_src) > 0 then
    raise exception 'NB-S: Änderung nicht angekommen';
  end if;
end $nb$;
