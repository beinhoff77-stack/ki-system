-- SS1 Vorrats-Aufgaben des Mathe-Profis (Probelauf – rollt am Ende ALLES zurück). Erzeugt von tools/mp_pakete_sql.py – nicht von Hand ändern. Test: tools/tests/mp_pakete_test.py.
-- 24 Aufgaben terme.aufstellen in Schulsprache (15 Auswahl, 9 Zahl) für 6 Lernkarten; Quelle inhalte/mathe-profi/schulsprache-1/ (Kennungen SS1-V001…V024); Einheiten 59 (terme.aufstellen, max_r 534).
--   15 Auswahl, 9 Zahl, 0 Fehlbilder, 0 Regelzuordnungen. Plätze max_r + 1000·53 + Platz. form = None (leer = Bestand), zaehlt wie in der Datei.
--   Nur INSERT: schule.aufgaben_einfuegen, schule.aufgabe_fehlbild. Kein DROP, kein UPDATE bestehender Zeilen, kein DELETE.
-- BINDUNG (Abbruch „nichts geändert“): Einheit freigegeben, zum Thema passend, Etappe genau einmal, Bestand bis max_r unverändert, Plätze frei,
--   freigegebene Übungen je Lernkarte und Stufe wie am 8.12.2026 gelesen: 59:deuten = 6/10/11, 59:muster = 6/12/10, 59:sachsituation = 10/12/10, 59:struktur = 8/10/10, 59:termwert = 6/15/10, 59:uebersetzen = 6/14/10.
-- PRÜFUNGEN: jede Aufgabe Feld für Feld wie im Paket; richtige Lösung richtig; Auswahl: genau die Soll-Option richtig; jedes Fehlbild an der Datenbank nachgeprüft;
--   Fingerabdrücke aller bestehenden Daten gleich; Karten-Regeln je Etappe gleich; je Kind Stufen aller Flüge, Schuljahr, Ziel, nachbessern gleich.
-- Zustand: keine da -> einspielen; alle da -> „SS1 schon eingespielt, nichts geändert“; sonst Abbruch. Eine Transaktion, lock_timeout 3 s, statement_timeout 300 s.
-- Rücknahme: tools/tests/aus/ss1_ruecknahme.sql. Reihenfolge der drei Pakete egal (eigene Plätze, eigene Einheiten bzw. Lernkarten).
do $mp$
declare
  v_d constant jsonb := $mpj$[{"nr":1,"k":"SS1-V001","e":59,"t":"terme.aufstellen","max_r":534,"r":53535,"lz":"struktur","regel":null,"fb":[],"a":{"l":"struktur","t":"struktur","p":"uebung","s":1,"g":"erkennen","y":"auswahl","f":{"text":"Bestimme die Termart von 5 − 3 · (a + 2)."},"a":["Summe","Produkt","Quotient","Differenz"],"o":{"index":3},"h":"Welche Rechnung führst du ganz zuletzt aus?","w":"Zuerst die Klammer, dann mal 3, zuletzt wird abgezogen: eine Differenz.","form":null,"zaehlt":"ja","r":53535}},{"nr":2,"k":"SS1-V002","e":59,"t":"terme.aufstellen","max_r":534,"r":53536,"lz":"struktur","regel":null,"fb":[],"a":{"l":"struktur","t":"struktur","p":"uebung","s":2,"g":"darstellung","y":"auswahl","f":{"text":"Erstelle einen Gliederungsbaum zu T(x) = (4x + 1) : 7. Bestimme die Termart des Dividenden."},"a":["Produkt","Quotient","Summe","Differenz"],"o":{"index":2},"h":"Der Dividend ist das, was geteilt wird.","w":"Oben steht ein Quotient. Der Dividend ist 4x + 1, dort wird zuletzt addiert: eine Summe.","form":null,"zaehlt":"ja","r":53536}},{"nr":3,"k":"SS1-V003","e":59,"t":"terme.aufstellen","max_r":534,"r":53537,"lz":"struktur","regel":null,"fb":[],"a":{"l":"struktur","t":"struktur","p":"uebung","s":2,"g":"umkehr","y":"auswahl","f":{"text":"Stelle einen Term auf, der eine Differenz ist und dessen Subtrahend ein Produkt ist. Welcher der Terme erfüllt das?"},"a":["12 − (5 + y)","12 − 5y","12 · 5 − y","(12 − 5) · y"],"o":{"index":1},"h":"Der Subtrahend ist das, was abgezogen wird.","w":"Bei 12 − 5y wird zuletzt abgezogen, also eine Differenz, und der Subtrahend 5y ist ein Produkt.","form":null,"zaehlt":"ja","r":53537}},{"nr":4,"k":"SS1-V004","e":59,"t":"terme.aufstellen","max_r":534,"r":53538,"lz":"struktur","regel":null,"fb":[],"a":{"l":"struktur","t":"struktur","p":"uebung","s":3,"g":"begruenden","y":"auswahl","f":{"text":"Entscheide und begründe: Ist 7 + x · 3 eine Summe oder ein Produkt?"},"a":["Eine Summe, weil zuletzt addiert wird.","Ein Produkt, weil ein Malpunkt darin steht.","Ein Produkt, weil Punkt vor Strich gilt.","Eine Summe, weil der Term mit einer Zahl beginnt."],"o":{"index":0},"h":"Die Termart richtet sich nach der Rechnung, die zuletzt an der Reihe ist.","w":"Punkt vor Strich heißt: x · 3 wird zuerst gerechnet. Zuletzt kommt die 7 dazu – also eine Summe. Der Malpunkt allein entscheidet nichts, und der Anfang des Terms auch nicht.","form":null,"zaehlt":"ja","r":53538}},{"nr":5,"k":"SS1-V005","e":59,"t":"terme.aufstellen","max_r":534,"r":53539,"lz":"termwert","regel":null,"fb":[],"a":{"l":"termwert","t":"termwert","p":"uebung","s":1,"g":"direkt","y":"zahl","f":{"text":"Berechne den Termwert von 4a − 7 für a = 3."},"o":{"wert":5},"h":"Setze zuerst ein, rechne dann Punkt vor Strich.","w":"4 · 3 = 12, dann 12 − 7 = 5.","form":null,"zaehlt":"ja","r":53539}},{"nr":6,"k":"SS1-V006","e":59,"t":"terme.aufstellen","max_r":534,"r":53540,"lz":"termwert","regel":null,"fb":[],"a":{"l":"termwert","t":"termwert","p":"uebung","s":2,"g":"mehrschritt","y":"zahl","f":{"text":"Berechne den Termwert von 5 − 2 · (x − 8) für x = 3."},"o":{"wert":15},"h":"In der Klammer steht am Ende eine negative Zahl.","w":"x − 8 = 3 − 8 = −5. Dann 2 · (−5) = −10 und 5 − (−10) = 5 + 10 = 15.","form":null,"zaehlt":"ja","r":53540}},{"nr":7,"k":"SS1-V007","e":59,"t":"terme.aufstellen","max_r":534,"r":53541,"lz":"termwert","regel":null,"fb":[],"a":{"l":"termwert","t":"termwert","p":"uebung","s":2,"g":"einkleidung","y":"zahl","f":{"text":"Eine Werkstatt berechnet den Preis mit dem Term 45 + 28 · h, dabei ist h die Arbeitszeit in Stunden. Berechne den Preis in Euro für eine Arbeitszeit von 4 Stunden."},"o":{"wert":157},"h":"Setze die Stundenzahl für h ein.","w":"45 + 28 · 4 = 45 + 112 = 157 Euro.","form":null,"zaehlt":"ja","r":53541}},{"nr":8,"k":"SS1-V008","e":59,"t":"terme.aufstellen","max_r":534,"r":53542,"lz":"termwert","regel":null,"fb":[],"a":{"l":"termwert","t":"termwert","p":"uebung","s":3,"g":"rueckwaerts","y":"zahl","f":{"text":"Der Term 3x − 12 soll den Wert 0 haben. Bestimme x."},"o":{"wert":4},"h":"Überlege rückwärts: Was muss 3x sein, damit am Ende 0 herauskommt?","w":"Damit 3x − 12 = 0 gilt, muss 3x = 12 sein, also x = 4.","form":null,"zaehlt":"ja","r":53542}},{"nr":9,"k":"SS1-V009","e":59,"t":"terme.aufstellen","max_r":534,"r":53543,"lz":"uebersetzen","regel":null,"fb":[],"a":{"l":"uebersetzen","t":"uebersetzen","p":"uebung","s":1,"g":"direkt","y":"auswahl","f":{"text":"Gib den Term an für: das Dreifache der Summe aus x und 4."},"a":["3x + 4","x + 3 · 4","(3 + x) · 4","3 · (x + 4)"],"o":{"index":3},"h":"Zuerst wird die Summe gebildet, erst danach verdreifacht.","w":"Die Summe aus x und 4 ist x + 4. Das Dreifache davon braucht eine Klammer: 3 · (x + 4).","form":null,"zaehlt":"ja","r":53543}},{"nr":10,"k":"SS1-V010","e":59,"t":"terme.aufstellen","max_r":534,"r":53544,"lz":"uebersetzen","regel":null,"fb":[],"a":{"l":"uebersetzen","t":"uebersetzen","p":"uebung","s":2,"g":"umkehr","y":"auswahl","f":{"text":"Beschreibe den Term 2x + 5 in Worten. Welche Beschreibung trifft zu?"},"a":["die Summe aus x und dem Fünffachen von 2","das Doppelte von x, vermindert um 5","die Summe aus dem Doppelten von x und 5","das Doppelte der Summe aus x und 5"],"o":{"index":2},"h":"Was wird hier zuletzt gerechnet?","w":"2x ist das Doppelte von x, dazu kommt 5. Das Doppelte der Summe wäre 2 · (x + 5) und etwas anderes.","form":null,"zaehlt":"ja","r":53544}},{"nr":11,"k":"SS1-V011","e":59,"t":"terme.aufstellen","max_r":534,"r":53545,"lz":"uebersetzen","regel":null,"fb":[],"a":{"l":"uebersetzen","t":"uebersetzen","p":"uebung","s":2,"g":"darstellung","y":"auswahl","f":{"text":"Stelle den Term auf: Subtrahiere von 20 das Produkt aus 4 und y."},"a":["20 − 4 + y","20 − 4y","4y − 20","(20 − 4) · y"],"o":{"index":1},"h":"Von 20 wird etwas abgezogen – 20 ist also der Minuend.","w":"Das Produkt aus 4 und y ist 4y. Von 20 abgezogen ergibt das 20 − 4y.","form":null,"zaehlt":"ja","r":53545}},{"nr":12,"k":"SS1-V012","e":59,"t":"terme.aufstellen","max_r":534,"r":53546,"lz":"uebersetzen","regel":null,"fb":[],"a":{"l":"uebersetzen","t":"uebersetzen","p":"uebung","s":3,"g":"fehler","y":"auswahl","f":{"text":"Ein Schüler übersetzt „das Doppelte der Differenz aus a und 3“ zu 2a − 3. Prüfe das und begründe deine Entscheidung."},"a":["Falsch: Es muss 2 · (a − 3) heißen, sonst wird nur a verdoppelt.","Falsch: Es muss a − 3 · 2 heißen, weil die Differenz zuerst kommt.","Richtig, denn 2a − 3 und 2 · (a − 3) sind gleichwertig.","Richtig, denn Punkt vor Strich verdoppelt die ganze Differenz."],"o":{"index":0},"h":"Verdoppelt werden soll die ganze Differenz, nicht nur ihr erster Teil.","w":"Verdoppelt wird a − 3, also 2 · (a − 3) = 2a − 6. Der Term 2a − 3 verdoppelt nur a. Für a = 5 ergibt 2 · (5 − 3) = 4, aber 2 · 5 − 3 = 7.","form":null,"zaehlt":"ja","r":53546}},{"nr":13,"k":"SS1-V013","e":59,"t":"terme.aufstellen","max_r":534,"r":53547,"lz":"sachsituation","regel":null,"fb":[],"a":{"l":"sachsituation","t":"sachsituation","p":"uebung","s":1,"g":"direkt","y":"auswahl","f":{"text":"Ein Schwimmbad verlangt 6 Euro Eintritt und 2 Euro je Stunde im Wellenbecken. Stelle einen Term für den Preis bei h Stunden auf."},"a":["2 + 6h","(6 + 2)h","6h + 2h","6 + 2h"],"o":{"index":3},"h":"Der Eintritt fällt einmal an, die Stunden zählen einzeln.","w":"Einmalig 6 Euro, dazu je Stunde 2 Euro: 6 + 2h.","form":null,"zaehlt":"ja","r":53547}},{"nr":14,"k":"SS1-V014","e":59,"t":"terme.aufstellen","max_r":534,"r":53548,"lz":"sachsituation","regel":null,"fb":[],"a":{"l":"sachsituation","t":"sachsituation","p":"uebung","s":2,"g":"einkleidung","y":"zahl","f":{"text":"Ein Verein zahlt 240 Euro Miete im Monat und dazu 15 Euro je Mitglied. Berechne die Kosten in Euro bei 32 Mitgliedern."},"o":{"wert":720},"h":"Erst den Teil ausrechnen, der von der Mitgliederzahl abhängt.","w":"15 · 32 = 480, dazu die Miete 240: zusammen 720 Euro.","form":null,"zaehlt":"ja","r":53548}},{"nr":15,"k":"SS1-V015","e":59,"t":"terme.aufstellen","max_r":534,"r":53549,"lz":"sachsituation","regel":null,"fb":[],"a":{"l":"sachsituation","t":"sachsituation","p":"uebung","s":2,"g":"darstellung","y":"auswahl","f":{"text":"Ein Rechteck ist x Zentimeter breit und 3 Zentimeter länger als breit. Stelle einen Term für den Umfang auf."},"a":["4 · x + 3 · 3","2 · (x + x + 3)","2 · (x + 3) + 3","x · (x + 3) + 2"],"o":{"index":1},"h":"Der Umfang ist zweimal Länge plus zweimal Breite.","w":"Die Länge ist x + 3, die Breite x. Umfang: 2 · (x + (x + 3)) = 4x + 6.","form":null,"zaehlt":"ja","r":53549}},{"nr":16,"k":"SS1-V016","e":59,"t":"terme.aufstellen","max_r":534,"r":53550,"lz":"sachsituation","regel":null,"fb":[],"a":{"l":"sachsituation","t":"sachsituation","p":"uebung","s":3,"g":"verknuepfen","y":"zahl","f":{"text":"Ein Taxi verlangt 12 Euro Grundpreis und 1 Euro je Kilometer. Ein zweites Taxi verlangt keinen Grundpreis, aber 3 Euro je Kilometer. Bestimme die Kilometerzahl, bei der beide Fahrten gleich viel kosten."},"o":{"wert":6},"h":"Stelle für jedes Taxi einen Term auf und setze sie gleich.","w":"Erstes Taxi: 12 + k. Zweites: 3k. Gleichgesetzt: 12 + k = 3k, also 12 = 2k und k = 6. Probe: 12 + 6 = 18 und 3 · 6 = 18.","form":null,"zaehlt":"ja","r":53550}},{"nr":17,"k":"SS1-V017","e":59,"t":"terme.aufstellen","max_r":534,"r":53551,"lz":"muster","regel":null,"fb":[],"a":{"l":"muster","t":"muster","p":"uebung","s":1,"g":"erkennen","y":"zahl","f":{"text":"Eine Figurenfolge hat in Figur n genau 4n + 3 Plättchen. Berechne die Zahl der Plättchen in Figur 6."},"o":{"wert":27},"h":"Setze die Figurennummer für n ein.","w":"4 · 6 = 24, dazu 3: 27 Plättchen.","form":null,"zaehlt":"ja","r":53551}},{"nr":18,"k":"SS1-V018","e":59,"t":"terme.aufstellen","max_r":534,"r":53552,"lz":"muster","regel":null,"fb":[],"a":{"l":"muster","t":"muster","p":"uebung","s":2,"g":"mehrschritt","y":"zahl","f":{"text":"Eine Figurenfolge beginnt mit 5, 9, 13, 17 Plättchen. Je Schritt kommt dieselbe Zahl dazu. Berechne die Zahl der Plättchen in Figur 20."},"o":{"wert":81},"h":"Wie viele Schritte liegen zwischen Figur 1 und Figur 20?","w":"Je Schritt kommen 4 dazu. Von Figur 1 bis Figur 20 sind es 19 Schritte: 5 + 4 · 19 = 81.","form":null,"zaehlt":"ja","r":53552}},{"nr":19,"k":"SS1-V019","e":59,"t":"terme.aufstellen","max_r":534,"r":53553,"lz":"muster","regel":null,"fb":[],"a":{"l":"muster","t":"muster","p":"uebung","s":3,"g":"rueckwaerts","y":"zahl","f":{"text":"Für eine Figurenfolge gilt der Term 6n − 2. Bestimme die Nummer der Figur, die genau 100 Plättchen hat."},"o":{"wert":17},"h":"Rechne rückwärts: Was muss 6n sein?","w":"6n − 2 = 100 heißt 6n = 102, also n = 17. Probe: 6 · 17 − 2 = 100.","form":null,"zaehlt":"ja","r":53553}},{"nr":20,"k":"SS1-V020","e":59,"t":"terme.aufstellen","max_r":534,"r":53554,"lz":"muster","regel":null,"fb":[],"a":{"l":"muster","t":"muster","p":"uebung","s":3,"g":"begruenden","y":"auswahl","f":{"text":"Zu einer Figurenfolge gehört der Term 3n + 1. Ein Kind behauptet, es gebe eine Figur mit genau 60 Plättchen. Entscheide und begründe."},"a":["Nein, denn 60 − 1 = 59 ist nicht durch 3 teilbar.","Nein, denn 60 ist nicht durch 3 teilbar.","Ja, denn 3 · 20 = 60 ergibt Figur 20.","Ja, denn zwischen Figur 19 und 20 liegt eine Figur mit 60."],"o":{"index":0},"h":"Welche Zahl müsste durch 3 teilbar sein, damit n eine ganze Zahl wird?","w":"Aus 3n + 1 = 60 folgt 3n = 59. Das ist nicht durch 3 teilbar, es gibt also keine solche Figur. Figur 20 hat 3 · 20 + 1 = 61 Plättchen.","form":null,"zaehlt":"ja","r":53554}},{"nr":21,"k":"SS1-V021","e":59,"t":"terme.aufstellen","max_r":534,"r":53555,"lz":"deuten","regel":null,"fb":[],"a":{"l":"deuten","t":"deuten","p":"uebung","s":1,"g":"erkennen","y":"auswahl","f":{"text":"Für einen Handwerker gilt der Preisterm 50 + 35h. Beschreibe, wofür die 35 steht."},"a":["für den Preis der Anfahrt","für die Zahl der Stunden","für den Preis bei einer Stunde","für den Preis je Stunde"],"o":{"index":3},"h":"Welche Zahl steht neben dem Buchstaben?","w":"Die 35 wird mit der Stundenzahl h malgenommen, ist also der Preis je Stunde. Die 50 fällt einmal an. Bei einer Stunde wären es 85 Euro.","form":null,"zaehlt":"ja","r":53555}},{"nr":22,"k":"SS1-V022","e":59,"t":"terme.aufstellen","max_r":534,"r":53556,"lz":"deuten","regel":null,"fb":[],"a":{"l":"deuten","t":"deuten","p":"uebung","s":2,"g":"darstellung","y":"auswahl","f":{"text":"Zwei Kinder beschreiben dieselbe Fläche: A(x) = 8 · 5 − 2 · x und B(x) = 5 · (8 − x) + 3 · x. Entscheide, ob beide Terme denselben Wert haben, und begründe."},"a":["Ja, aber nur für x = 0.","Nein, B enthält ein Plus und A ein Minus.","Ja, beide ergeben 40 − 2x.","Nein, A ist stets kleiner als B."],"o":{"index":2},"h":"Multipliziere bei B die Klammer aus und fasse zusammen.","w":"B(x) = 40 − 5x + 3x = 40 − 2x, und A(x) = 40 − 2x. Beide Terme sind gleichwertig.","form":null,"zaehlt":"ja","r":53556}},{"nr":23,"k":"SS1-V023","e":59,"t":"terme.aufstellen","max_r":534,"r":53557,"lz":"deuten","regel":null,"fb":[],"a":{"l":"deuten","t":"deuten","p":"uebung","s":3,"g":"begruenden","y":"auswahl","f":{"text":"Ein Term für eine Fläche lautet 12 · 9 − 2 · x · 6. Erkläre, wie dieser Term entstanden ist."},"a":["Von der Fläche 12 · 9 wird ein Streifen der Breite x und der Höhe 12 abgezogen.","Von der ganzen Fläche 12 · 9 werden zwei Streifen der Breite x und der Höhe 6 abgezogen.","Zwei Rechtecke mit den Seiten x und 6 werden zur Fläche 12 · 9 addiert.","Die Fläche 12 · 9 wird zweimal um x verkleinert."],"o":{"index":1},"h":"Was bedeutet der Faktor 2 vor x · 6?","w":"12 · 9 ist das ganze Rechteck. Abgezogen wird 2 · (x · 6), also zwei Streifen, jeder x breit und 6 hoch.","form":null,"zaehlt":"ja","r":53557}},{"nr":24,"k":"SS1-V024","e":59,"t":"terme.aufstellen","max_r":534,"r":53558,"lz":"deuten","regel":null,"fb":[],"a":{"l":"deuten","t":"deuten","p":"uebung","s":3,"g":"pruefung","y":"auswahl","f":{"text":"Für eine Figur gilt F(x) = 4 · (x + 2). Ein Kind rechnet F(3) = 4 · 3 + 2 = 14. Prüfe die Rechnung und begründe deine Entscheidung."},"a":["Falsch: Die Klammer wird zuerst gerechnet, F(3) = 4 · 5 = 20.","Falsch: Richtig ist F(3) = 4 · 3 · 2 = 24.","Richtig, denn Punkt vor Strich erlaubt es, die Klammer wegzulassen.","Falsch: Richtig ist F(3) = 4 + 3 + 2 = 9."],"o":{"index":0},"h":"Was passiert zuerst, wenn eine Klammer dasteht?","w":"x + 2 = 5 wird zuerst gerechnet, dann 4 · 5 = 20. Punkt vor Strich gilt erst, wenn keine Klammer mehr im Weg steht.","form":null,"zaehlt":"ja","r":53558}}]$mpj$::jsonb;
  v_bind constant jsonb := $mpj${"einheiten":[{"e":59,"t":"terme.aufstellen","max_r":534,"block_frei":false,"lo":53534}],"karten":{"59:deuten":[6,10,11],"59:muster":[6,12,10],"59:sachsituation":[10,12,10],"59:struktur":[8,10,10],"59:termwert":[6,15,10],"59:uebersetzen":[6,14,10]}}$mpj$::jsonb;
  v_probe constant boolean := true;
  x jsonb; f jsonb; r record; q record; fehler text[] := '{}'; v_stop text[] := '{}'; v_n int; v_id bigint; v_da int := 0; v_zustand text; v_b jsonb; v_v jsonb;
  v_fp text; v_reg_vor jsonb; v_reg_nach jsonb; v_kind_vor jsonb; v_kind_nach jsonb; v_n_rg int := 0; v_n_fb int := 0; v_vp jsonb := '[]'::jsonb; v_kurz jsonb;
  v_takt_vor jsonb; v_takt_nach jsonb; v_st text; v_ids bigint[]; v_ref bigint; v_einheit jsonb; v_pruef int := 0;
begin
  perform set_config('lock_timeout', '3s', true); perform set_config('statement_timeout', '300s', true);
  -- 0. Vorbedingungen
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null
     or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null or to_regprocedure('schule.aufgabe_zaehlt(schule.aufgabe)') is null
     or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null
     or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.karte_ziel(bigint, text)') is null
     or not exists (select 1 from information_schema.columns where table_schema = 'schule' and table_name = 'aufgabe' and column_name = 'zaehlt')
     or position('zaehlt' in pg_get_functiondef('schule.aufgaben_einfuegen(bigint, jsonb)'::regprocedure)) = 0 then
    raise exception 'SS1 ABBRUCH – nichts geändert: Voraussetzung fehlt (RB-S, FT-S: form/zaehlt in aufgaben_einfuegen)'; end if;
  create temp table if not exists mp_zeile (nr int primary key, k text, e bigint, t text, max_r int, r int, lz text, regel text, fb jsonb, a jsonb) on commit drop;
  create temp table if not exists mp_neu (id bigint primary key, nr int) on commit drop;
  truncate mp_zeile; truncate mp_neu;   -- nur die Hilfstabellen dieser Sitzung
  insert into mp_zeile select (z->>'nr')::int, z->>'k', (z->>'e')::bigint, z->>'t', (z->>'max_r')::int, (z->>'r')::int, z->>'lz', z->>'regel', z->'fb', z->'a'
    from jsonb_array_elements(v_d) z;
  execute $mph$create or replace function pg_temp.mp_fp() returns text language plpgsql as $f$
declare v jsonb := '{}'; t text; s text;
begin
  v := v || jsonb_build_object('aufgabe', (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select id from mp_neu)));
  v := v || jsonb_build_object('aufgabe_fehlbild', (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x where x.aufgabe_id not in (select id from mp_neu)));
  v := v || jsonb_build_object('aufgabe_regel', (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x where x.aufgabe_id not in (select id from mp_neu)));
  foreach t in array array['karte_stand', 'lernziel_stand', 'sterne', 'route', 'testsitzung', 'versuch', 'misch_ausgabe', 'einheit', 'thema', 'etappe_text', 'zuordnung',
                           'reise_stadt', 'regel', 'aufgabe_vtest', 'ziel', 'ziel_cache', 'wdh_runde', 'wdh_runde_etappe', 'abgelegt'] loop
    if to_regclass('schule.' || t) is not null then
      execute format('select md5(coalesce(string_agg(x::text, %L order by x::text), %L)) from schule.%I x', '|', '', t) into s;
      v := v || jsonb_build_object(t, s);
    end if;
  end loop;
  return v::text;
end $f$;
create or replace function pg_temp.mp_fp_diff(p_vor text) returns text language sql as $f$
  select string_agg(k, ', ') from jsonb_each_text(pg_temp.mp_fp()::jsonb) n(k, v) where p_vor::jsonb->>k is distinct from n.v;
$f$;
-- Karten-Regeln je Etappe (müssen gleich bleiben) und Verstehens-Regel (VTEST-S2) je Etappe
create or replace function pg_temp.mp_regeln() returns jsonb language plpgsql as $f$
declare z record; v jsonb := '{}'; w jsonb;
begin
  for z in select distinct e, lz from mp_zeile order by e, lz loop
    w := jsonb_build_object('ziel', schule.karte_ziel(z.e, z.lz));
    if to_regprocedure('schule.karte_typen_noetig(bigint, text)') is not null then w := w || jsonb_build_object('typen_noetig', schule.karte_typen_noetig(z.e, z.lz)); end if;
    if to_regprocedure('schule.karte_schwer_noetig(bigint, text)') is not null then w := w || jsonb_build_object('schwer_noetig', schule.karte_schwer_noetig(z.e, z.lz)); end if;
    if to_regprocedure('schule.karte_anwenden_noetig(bigint, text)') is not null then w := w || jsonb_build_object('anwenden_noetig', schule.karte_anwenden_noetig(z.e, z.lz)); end if;
    if to_regprocedure('schule.karte_verstehen_noetig(bigint, text)') is not null then w := w || jsonb_build_object('verstehen_noetig', schule.karte_verstehen_noetig(z.e, z.lz)); end if;
    v := v || jsonb_build_object(z.e || ':' || z.lz, w);
  end loop;
  return v;
end $f$;
-- je Kind (liest nur): Stufen aller Flüge, Schuljahr (alle Schularten/Klassen), Ziel, nachbessern, Verstehens-Pflicht je neue Etappe, Etappen-Stand der drei Einheiten
create or replace function pg_temp.mp_kinder() returns jsonb language plpgsql as $f$
declare l record; z record; v jsonb := '[]'; vp jsonb; es jsonb; st text; sj text; ss text; zl text; nb text;
begin
  for l in select x.id from schule.lernender x order by x.id loop
    vp := '{}'; es := '{}';
    if to_regprocedure('schule.karte_verstehen_pflicht(schule.karte_stand, bigint, bigint, text)') is not null then
      for z in select distinct e, lz from mp_zeile order by e, lz loop
        vp := vp || jsonb_build_object(z.e || ':' || z.lz, (select schule.karte_verstehen_pflicht(k, l.id, z.e, z.lz)
                                                              from (select 1) d left join schule.karte_stand k on k.lernender_id = l.id and k.einheit_id = z.e and k.lernziel = z.lz));
      end loop;
    end if;
    if to_regprocedure('schule.etappen_stand(bigint, bigint)') is not null then
      for z in select distinct e from mp_zeile order by e loop es := es || jsonb_build_object(z.e::text, md5(coalesce(schule.etappen_stand(l.id, z.e)::text, ''))); end loop;
    end if;
    st := null; sj := null; ss := null; zl := null; nb := null;   -- optionale Funktionen je eigenem Zweig (erst beim Ausführen geplant)
    if to_regprocedure('schule.thema_stufe(bigint, bigint)') is not null then
      select md5(coalesce(string_agg(t.id || ':' || coalesce(schule.thema_stufe(l.id, t.id)::text, ''), '|' order by t.id), '')) into st from schule.thema t; end if;
    if to_regprocedure('schule.schuljahr_fluege_alle(bigint, boolean)') is not null then
      select md5(coalesce(string_agg(f::text, '|' order by f::text), '')) into sj from schule.schuljahr_fluege_alle(l.id, false) f; end if;
    if to_regprocedure('schule.schuljahr_stand(bigint)') is not null then ss := md5(coalesce(schule.schuljahr_stand(l.id)::text, '')); end if;
    if to_regprocedure('schule.ziel_rechnen(bigint)') is not null then zl := md5(coalesce((schule.ziel_rechnen(l.id) - 'gerechnet_am')::text, '')); end if;
    if to_regprocedure('schule.nachbessern(bigint)') is not null then nb := md5(coalesce(schule.nachbessern(l.id)::text, '')); end if;
    v := v || jsonb_build_object('l', l.id, 'stufen', st, 'schuljahr', sj, 'schuljahr_stand', ss, 'ziel', zl, 'nachbessern', nb,
      'verstehen_pflicht', vp, 'etappen_stand', es);
  end loop;
  return v;
end $f$;
$mph$;
  -- 1. Einheiten, Etappen, Bestand bis max_r (nur wenn noch nichts da ist: sonst stimmt der Bestand an den Karten nicht mehr)
  for r in select * from jsonb_to_recordset(v_bind->'einheiten') as y(e bigint, t text, max_r int, block_frei boolean, lo int) order by e loop
    if not exists (select 1 from schule.einheit en join schule.thema th on th.id = en.thema_id where en.id = r.e and th.schluessel = r.t and en.status in ('freigegeben', 'geprueft')) then
      fehler := fehler || format('Einheit %s gehört nicht zu %s oder ist nicht freigegeben', r.e, r.t); continue; end if;
    if (select coalesce(max(reihenfolge), 0) from schule.aufgabe where einheit_id = r.e and pool = 'uebung' and reihenfolge <= r.max_r) <> r.max_r then
      fehler := fehler || format('Einheit %s: Bestand bis max_r %s nicht wie erwartet', r.e, r.max_r); end if;
    for q in select distinct lz from mp_zeile where e = r.e loop
      if (select count(*) from schule.einheit en, jsonb_array_elements(en.inhalt->'etappen') y where en.id = r.e and y->>'lernziel' = q.lz) <> 1 then
        fehler := fehler || format('Einheit %s: Etappe %s nicht genau einmal', r.e, q.lz); end if;
    end loop;
  end loop;
  -- 2. Zustand
  for r in select * from mp_zeile loop
    select count(*), min(t.id) into v_n, v_id from schule.aufgabe t where t.einheit_id = r.e and t.reihenfolge = r.r;
    if v_n = 0 then continue; end if;
    if v_n = 1 and exists (select 1 from schule.aufgabe t where t.id = v_id and t.pool = 'uebung' and t.frage = r.a->'f' and t.variante_gruppe = r.lz
                              and t.antworttyp = r.a->>'y' and t.loesung = r.a->'o' and t.stufe = (r.a->>'s')::smallint) then
      v_da := v_da + 1; insert into mp_neu values (v_id, r.nr);
    else fehler := fehler || format('%s: Platz %s in Einheit %s schon belegt (fremde Aufgabe)', r.k, r.r, r.e); end if;
  end loop;
  v_zustand := case when v_da = 0 then 'alt' when v_da = 24 then 'neu' else 'teil' end;
  if v_zustand = 'teil' then fehler := fehler || format('Teilstand: %s von 24 schon da', v_da); end if;
  if cardinality(fehler) > 0 then raise exception 'SS1 ABBRUCH – nichts geändert: %', array_to_string(fehler[1:30], ' | '); end if;
  if v_zustand = 'alt' then
    -- Platzblock der Einheit ohne max_r muss ganz frei sein; Zahl freigegebener Übungen je Lernkarte und Stufe wie erwartet
    for r in select * from jsonb_to_recordset(v_bind->'einheiten') as y(e bigint, t text, max_r int, block_frei boolean, lo int) loop
      if r.block_frei and exists (select 1 from schule.aufgabe a where a.einheit_id = r.e and a.reihenfolge between r.lo and r.lo + 999) then
        fehler := fehler || format('Einheit %s (ohne max_r): im Platzblock %s–%s liegt schon eine Aufgabe', r.e, r.lo, r.lo + 999); end if;
    end loop;
    for q in select key k, value v from jsonb_each(v_bind->'karten') loop
      select jsonb_build_array(count(*) filter (where a.stufe = 1), count(*) filter (where a.stufe = 2), count(*) filter (where a.stufe = 3)) into v_v
        from schule.aufgabe a where a.einheit_id = split_part(q.k, ':', 1)::bigint and a.variante_gruppe = split_part(q.k, ':', 2) and a.pool = 'uebung' and a.freigegeben;
      if v_v is distinct from q.v then fehler := fehler || format('Lernkarte %s: Übungen je Stufe %s statt erwartet %s', q.k, v_v, q.v); end if;
    end loop;
    if cardinality(fehler) > 0 then raise exception 'SS1 ABBRUCH – nichts geändert (Ausgangszustand weicht ab): %', array_to_string(fehler[1:30], ' | '); end if;
  end if;

  -- 3. Stand vorher
  v_fp := pg_temp.mp_fp(); v_reg_vor := pg_temp.mp_regeln(); v_kind_vor := pg_temp.mp_kinder();
  select jsonb_object_agg(qq.k, qq.w) into v_takt_vor from (
    select z.e || ':' || z.lz k, jsonb_build_object('uebung', count(a.id), 'zaehlend', count(a.id) filter (where schule.aufgabe_zaehlt(a)),
             'stufe', jsonb_build_array(count(a.id) filter (where a.stufe = 1), count(a.id) filter (where a.stufe = 2), count(a.id) filter (where a.stufe = 3))) w
      from (select distinct e, lz from mp_zeile) z left join schule.aufgabe a on a.einheit_id = z.e and a.variante_gruppe = z.lz and a.pool = 'uebung' and a.freigegeben
     group by z.e, z.lz) qq;

  -- 4. Einspielen
  if v_zustand = 'alt' then
    for r in select e, jsonb_agg(a order by nr) auf, count(*) n from mp_zeile group by e order by e loop
      v_n := schule.aufgaben_einfuegen(r.e, r.auf);
      if v_n <> r.n then raise exception 'SS1 ABBRUCH – nichts geändert: Einheit %: % von % Aufgaben eingefügt', r.e, v_n, r.n; end if;
    end loop;
    for r in select * from mp_zeile loop
      select count(*), min(t.id) into v_n, v_id from schule.aufgabe t
       where t.einheit_id = r.e and t.reihenfolge = r.r and t.pool = 'uebung' and t.frage = r.a->'f' and t.variante_gruppe = r.lz;
      if v_n <> 1 then raise exception 'SS1 ABBRUCH – nichts geändert: % nicht genau einmal gefunden', r.k; end if;
      insert into mp_neu values (v_id, r.nr);
      if r.regel is not null then insert into schule.aufgabe_regel (aufgabe_id, regel) values (v_id, r.regel); v_n_rg := v_n_rg + 1; end if;
      for f in select * from jsonb_array_elements(r.fb) loop
        insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
        values (v_id, (f->>'nr')::smallint, f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel');
        v_n_fb := v_n_fb + 1;
      end loop;
    end loop;
  end if;
  -- 5. Prüfen: Felder, Regel, Fehlbilder, Lösung, Auswahl-Optionen
  for r in select z.*, n.id, ag as aufg from mp_zeile z join mp_neu n on n.nr = z.nr join schule.aufgabe ag on ag.id = n.id loop
    v_pruef := v_pruef + 1;
    if (r.aufg).form is distinct from r.a->>'form' or (r.aufg).zaehlt is distinct from r.a->>'zaehlt' or (r.aufg).loesung is distinct from r.a->'o' or (r.aufg).antworttyp is distinct from r.a->>'y'
       or (r.aufg).stufe is distinct from (r.a->>'s')::smallint or not (r.aufg).freigegeben or (r.aufg).frage is distinct from r.a->'f' or (r.aufg).pool <> 'uebung'
       or (r.aufg).antworten is distinct from r.a->'a' or (r.aufg).tipp is distinct from r.a->>'h' or (r.aufg).loesungsweg is distinct from r.a->>'w' then
      fehler := fehler || format('%s: Felder der Aufgabe %s nicht wie im Paket', r.k, r.id); end if;
    if (select g.regel from schule.aufgabe_regel g where g.aufgabe_id = r.id) is distinct from r.regel then fehler := fehler || format('%s: Regel fehlt/anders', r.k); end if;
    if (select count(*) from schule.aufgabe_fehlbild y where y.aufgabe_id = r.id) <> jsonb_array_length(r.fb) then fehler := fehler || format('%s: Zahl der Fehlbilder', r.k); end if;
    for f in select * from jsonb_array_elements(r.fb) loop
      if not exists (select 1 from schule.aufgabe_fehlbild y where y.aufgabe_id = r.id and y.nr = (f->>'nr')::smallint
                      and (y.art, y.luecke, y.wert, y.beschreibung, y.fehlbild, y.regel) is not distinct from (f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel')) then
        fehler := fehler || format('%s: Fehlbild %s fehlt/anders', r.k, f->>'nr'); continue; end if;
      v_v := schule.fehlbild_probeantwort(r.aufg, f->>'art', (f->>'luecke')::int, f->>'wert');
      v_b := schule.antwort_bewerten(r.aufg, v_v);
      if not coalesce((v_b->>'format_ok')::boolean, false) or coalesce((v_b->>'richtig')::boolean, true) then
        fehler := fehler || format('%s: Fehlbild %s – %s nicht gültig und falsch (%s)', r.k, f->>'nr', v_v, v_b); continue; end if;
      if schule.fehlbild_finden(r.aufg, v_v) is distinct from (f->>'nr')::smallint then fehler := fehler || format('%s: Fehlbild %s nicht wiedererkannt', r.k, f->>'nr'); end if;
    end loop;
    if (r.aufg).antworttyp = 'zahl' then   -- richtige Lösung (Komma als Dezimalzeichen) richtig, eine um 1 verschobene falsch
      if not coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace(((r.aufg).loesung->>'wert'), '.', ',')))->>'richtig')::boolean, false) then
        fehler := fehler || format('%s: Lösung nicht richtig bewertet', r.k); end if;
      if coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace((((r.aufg).loesung->>'wert')::numeric + 1)::text, '.', ',')))->>'richtig')::boolean, true) then
        fehler := fehler || format('%s: Lösung + 1 als richtig bewertet', r.k); end if;
    elsif (r.aufg).antworttyp = 'auswahl' then   -- genau die Soll-Option ist richtig
      for v_n in 0 .. jsonb_array_length((r.aufg).antworten) - 1 loop
        if coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('index', v_n))->>'richtig')::boolean, false) is distinct from (v_n = ((r.aufg).loesung->>'index')::int) then
          fehler := fehler || format('%s: Option %s falsch bewertet', r.k, v_n); end if;
      end loop;
    end if;
  end loop;
  if (select count(*) from mp_neu) <> 24 then fehler := fehler || format('%s statt 24 Aufgaben', (select count(*) from mp_neu)); end if;
  if cardinality(fehler) > 0 then raise exception 'SS1 ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;

  -- 6. Stand nachher: Bestand, Karten-Regeln, je Kind
  if pg_temp.mp_fp() is distinct from v_fp then raise exception 'SS1 ABBRUCH – nichts geändert: bestehende Daten verändert: %', pg_temp.mp_fp_diff(v_fp); end if;
  v_reg_nach := pg_temp.mp_regeln(); v_kind_nach := pg_temp.mp_kinder();
  for q in select k, v_reg_vor->k vor, v_reg_nach->k nach from jsonb_object_keys(v_reg_nach) k loop
    if (q.vor - 'verstehen_noetig') is distinct from (q.nach - 'verstehen_noetig') then fehler := fehler || format('Etappe %s: Karten-Regel geändert %s -> %s', q.k, q.vor, q.nach); end if;
  end loop;
  for x in select jsonb_array_elements(v_kind_nach) loop
    v_v := (select y from jsonb_array_elements(v_kind_vor) y where y->'l' = x->'l');
    for q in select k from unnest(array['stufen', 'schuljahr', 'schuljahr_stand', 'ziel', 'nachbessern']) k loop
      if v_v->q.k is distinct from x->q.k then fehler := fehler || format('Kind %s: %s geändert', x->>'l', q.k); end if;
    end loop;
    for q in select k from jsonb_object_keys(x->'verstehen_pflicht') k loop
      if (v_v#>array['verstehen_pflicht', q.k]) is distinct from (x#>array['verstehen_pflicht', q.k]) then
        v_vp := v_vp || jsonb_build_object('kind', x->'l', 'etappe', q.k, 'vorher', v_v#>array['verstehen_pflicht', q.k], 'nachher', x#>array['verstehen_pflicht', q.k]); end if;
    end loop;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'SS1 ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;
  select jsonb_object_agg(qq.k, qq.w) into v_takt_nach from (
    select z.e || ':' || z.lz k, jsonb_build_object('uebung', count(a.id), 'zaehlend', count(a.id) filter (where schule.aufgabe_zaehlt(a)),
             'stufe', jsonb_build_array(count(a.id) filter (where a.stufe = 1), count(a.id) filter (where a.stufe = 2), count(a.id) filter (where a.stufe = 3))) w
      from (select distinct e, lz from mp_zeile) z left join schule.aufgabe a on a.einheit_id = z.e and a.variante_gruppe = z.lz and a.pool = 'uebung' and a.freigegeben
     group by z.e, z.lz) qq;
  if jsonb_array_length(v_vp) > 0 then v_stop := v_stop || format('Verstehens-Pflicht ändert sich für Kinder: %s', v_vp); end if;
  v_kurz := jsonb_build_object('zustand', case v_zustand when 'alt' then 'eingespielt' else 'schon eingespielt, nichts geändert' end, 'runde', 53,
    'aufgaben', (select count(*) from mp_neu), 'geprueft', v_pruef, 'regeln_neu', v_n_rg, 'fehlbilder_neu', v_n_fb,
    'verstehen_noetig_geaendert',
      (select coalesce(jsonb_agg(k), '[]'::jsonb) from jsonb_object_keys(v_reg_nach) k where v_reg_vor#>array[k, 'verstehen_noetig'] is distinct from v_reg_nach#>array[k, 'verstehen_noetig']),
    'verstehen_pflicht_neu', v_vp, 'uebungen_je_karte_vorher', v_takt_vor, 'uebungen_je_karte_nachher', v_takt_nach);
  if v_probe then
    raise exception 'SS1 PROBELAUF % – % – ALLES zurückgerollt (nichts eingespielt)',
      case when cardinality(v_stop) = 0 then 'bestanden' else 'NICHT bestanden (Einspielen würde abbrechen: ' || array_to_string(v_stop, ' | ') || ')' end, v_kurz::text;
  end if;
  if cardinality(v_stop) > 0 then raise exception 'SS1 ABBRUCH – nichts geändert: %', array_to_string(v_stop, ' | '); end if;
  if v_zustand = 'neu' then raise notice 'SS1 schon eingespielt, nichts geändert – %', v_kurz::text;
  else raise notice 'SS1 eingespielt – %', v_kurz::text; end if;
end $mp$;
