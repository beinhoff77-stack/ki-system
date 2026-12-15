-- H3-T2: Kindersicht VOR dem ETAPPE-Paket - reine SELECT-Abfragen (nichts wird geschrieben), für die echte Datenbank.
-- Zweck: zeigen, dass ein Kind für Einheit 67 (Etappe einheitsrate) und Einheit 19 (Etappe strecken) derzeit KEINE der neuen Aufgaben abrufen kann.
--
-- WARUM direkte SELECTs: schule.einheit_lesen_intern (die Lesefunktion der App) SCHREIBT: sie ruft schule.lernziele_anlegen (insert in lernziel_stand) und schule.offene_entscheiden auf.
-- schule.mischkarten schreibt in misch_ausgabe, schule.test_starten_intern legt Testsitzungen an. Keine dieser Funktionen darf hier aufgerufen werden.
-- Die Abfragen unten benutzen dieselben Filter wie die Funktionen der App (einheit_lesen_intern: pool = 'uebung' bzw. 'bonus' UND freigegeben; test_starten_intern/nachtest_*: pool test/korrektur/sicherung UND freigegeben;
-- etappen kommen aus einheit.inhalt->'etappen'; Kann-Satz aus etappe_text; Karte aus reise_stadt).
-- Aufgaben der neuen Etappen: teilfaehigkeit bzw. variante_gruppe = 'einheitsrate' (Einheit 67) und = 'strecken' (Einheit 19).
-- Lesen Sie die Ergebnisse so: "Soll" steht hinter jeder Abfrage. Jede Zeile "ok" muss true sein, die Zahlen müssen genau stimmen.

-- A1. Sichtbare Aufgaben der neuen Etappen je Einheit und Pool. SOLL: ZEILE JE (Einheit, Pool) mit sichtbar = 0. (Die Aufgaben sind nach AUF_A/B/C vorhanden = insgesamt > 0, aber alle unsichtbar.)
select a.einheit_id, a.pool, count(*) as vorhanden, count(*) filter (where a.freigegeben) as sichtbar
  from schule.aufgabe a
 where (a.einheit_id = 67 and (a.variante_gruppe = 'einheitsrate' or a.teilfaehigkeit = 'einheitsrate'))
    or (a.einheit_id = 19 and (a.variante_gruppe = 'strecken' or a.teilfaehigkeit = 'strecken'))
 group by 1, 2 order by 1, 2;
-- SOLL (vorhanden): Einheit 19: bonus 2, korrektur 3, sicherung 6, test 1, uebung 18, Summe 30; Einheit 67: bonus 2, korrektur 3, sicherung 6, test 1, uebung 25, Summe 37; in allen Zeilen sichtbar = 0.
-- Bei Zeilen mit sichtbar > 0 ist das ETAPPE-Paket (oder etwas anderes) schon gelaufen bzw. die Aufgaben sind schon sichtbar.

-- A2. Genau die Aufgaben, die einheit_lesen_intern an ein Kind liefern würde (Feld uebungen und bonus): freigegeben UND Pool uebung/bonus UND Etappe der neuen Gruppe. SOLL: beide Zahlen 0.
select 'einheitsrate in Einheit 67' as etappe, count(*) as lesbar_fuer_kinder
  from schule.aufgabe a where a.einheit_id = 67 and a.pool in ('uebung', 'bonus') and a.freigegeben and a.variante_gruppe = 'einheitsrate'
union all
select 'strecken in Einheit 19', count(*)
  from schule.aufgabe a where a.einheit_id = 19 and a.pool in ('uebung', 'bonus') and a.freigegeben and a.variante_gruppe = 'strecken';
-- SOLL: 0 und 0.

-- A3. Genau die Aufgaben, die ein Test (Flugtest, Nachtragstest, Korrektur, Nachtest-Sicherung) ziehen könnte. SOLL: beide Zahlen 0.
select 'einheitsrate in Einheit 67' as etappe, count(*) as testbar
  from schule.aufgabe a where a.einheit_id = 67 and a.pool in ('test', 'korrektur', 'sicherung') and a.freigegeben and a.variante_gruppe = 'einheitsrate'
union all
select 'strecken in Einheit 19', count(*)
  from schule.aufgabe a where a.einheit_id = 19 and a.pool in ('test', 'korrektur', 'sicherung') and a.freigegeben and a.variante_gruppe = 'strecken';
-- SOLL: 0 und 0.

-- A4. Die Etappen stehen nicht im Inhalt der Einheit (die App baut daraus Etappenliste, Pflicht-Listen und Karte) und haben keinen Kann-Satz und keine Stadt. SOLL: alle vier Spalten false bzw. 0.
select e.id as einheit_id,
       exists (select 1 from jsonb_array_elements(e.inhalt->'etappen') x where x->>'lernziel' in ('einheitsrate', 'strecken')) as etappe_im_inhalt,
       (e.inhalt#>'{bewertung,lernziele_pflicht}') ?| array['einheitsrate', 'strecken'] as in_pflichtliste,
       (select count(*) from schule.etappe_text t where t.thema_id = e.thema_id and t.lernziel in ('einheitsrate', 'strecken')) as kann_saetze,
       (select count(*) from schule.reise_stadt s where s.thema_id = e.thema_id and s.lernziel in ('einheitsrate', 'strecken')) as staedte
  from schule.einheit e where e.id in (67, 19) order by e.id;
-- SOLL: je Zeile (Einheit 19 und 67): etappe_im_inhalt = f, in_pflichtliste = f, kann_saetze = 0, staedte = 0.

-- A5. Stand der Kinder: kein Kind hat eine Zeile, einen Versuch oder eine Testsitzung zu den neuen Aufgaben (sonst wäre sie für ein Kind erreichbar gewesen). SOLL: alle Zahlen 0.
select (select count(*) from schule.lernziel_stand s where (s.einheit_id = 67 and s.lernziel = 'einheitsrate') or (s.einheit_id = 19 and s.lernziel = 'strecken')) as zielstaende,
       (select count(*) from schule.karte_stand k where (k.einheit_id = 67 and k.lernziel = 'einheitsrate') or (k.einheit_id = 19 and k.lernziel = 'strecken')) as karten,
       (select count(*) from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id
         where (a.einheit_id = 67 and a.variante_gruppe = 'einheitsrate') or (a.einheit_id = 19 and a.variante_gruppe = 'strecken')) as versuche,
       (select count(*) from schule.testsitzung t join schule.aufgabe a on a.id = any(t.aufgaben)
         where (a.einheit_id = 67 and a.variante_gruppe = 'einheitsrate') or (a.einheit_id = 19 and a.variante_gruppe = 'strecken')) as testsitzungen_mit_neuen_aufgaben;
-- SOLL: 0, 0, 0, 0.

-- A6. Für ein bestimmtes Kind (Kennung statt 12345 eintragen): dieselbe Aussage aus Sicht dieses Kindes; Einheit des Kindes, bisherige Zielstände, nichts zur neuen Etappe. SOLL: neue_zeilen = 0.
select s.einheit_id, count(*) as zielstaende_gesamt, count(*) filter (where s.lernziel in ('einheitsrate', 'strecken')) as neue_zeilen
  from schule.lernziel_stand s where s.lernender_id = 12345 and s.einheit_id in (67, 19) group by 1 order by 1;
-- SOLL: neue_zeilen = 0 in jeder Zeile (keine Zeile = Kind hat die Einheit noch nicht geöffnet, auch gut).

-- A7. Hinweis zur Lücke "Antwort auf eine bekannte Aufgaben-Kennung": uebung_pruefen_intern wertet in einer FREIGEGEBENEN Einheit auch eine Aufgabe mit freigegeben = false (Absicht der Regel vom 18.11.).
-- Ein Kind bekommt die Kennungen der neuen Aufgaben aber nirgends geliefert (A2, A3 = 0). Prüfen Sie, dass seit dem Einspielen von AUF_A bis heute kein Versuch auf eine neue Aufgabe entstanden ist: das ist A5 (versuche = 0).
