"""22 neue Sachaufgaben (Typ einkleidung/transfer) für 11 Etappen mit dünnem Sachaufgaben-Angebot (Vorarbeit für die Regel „Sachaufgaben-Pflicht“, Schalter anwenden_pflicht).

KEIN Generator im üblichen Sinn: Diese Datei wird nicht als Thema ausgeführt und erzeugt keine Themen-Datei neu. Sie ist die EINE Quelle der 22 Aufgaben für
  tools/sachaufgaben13.py           (Paket-Entwürfe Probe/Einspielen/Rücknahme, Themen-Dateien ergänzen)
  tools/sachaufgaben13_nachweis.py  (Nachrechnen auf zwei unabhängigen Wegen, Nachweis der Fehlbilder)
Befund der Datenbank (gelesen 17.12.2026, nur lesend), je Etappe freigegebene, zählende Übungen der Art anwenden (einkleidung/transfer/pruefung) nach Stufe:
  nur EINE:      E22 loesung_parameter (S2: 1) · E58 beweis (S3: 1) · E68 umlaufsinn (S2: 1)
  nur Stufe 3:   E49 uhr (3) · E50 zeit (4) · E51 kommaschreibweise (2) · E54 winkelhalbierende (3) · E7 dreisatz (4; Teilfähigkeit rechnen) · E30 lage (4) · E30 pyramide (4) · E58 umkreis_inkreis (3)
Regel der Themen-Bausätze (inhalte/README.md): Die Stufe folgt aus dem Typ. Sachaufgabe auf Stufe 2 = einkleidung, auf Stufe 3 = transfer/pruefung; auf Stufe 1 gibt es keinen Sachaufgaben-Typ.
Darum: „nur eine“ -> danach 2 x Stufe 2 und 1 x Stufe 3; „nur Stufe 3“ -> 2 x einkleidung auf Stufe 2.

Felder wie in inhalte/themen/*.json (l, t, p, s, g, y, f, a, o, c, h, w) plus
  th  Thema-Schlüssel, e  Einheit, r  Platz (reihenfolge) vor der ersten freigegebenen Übung derselben Etappe und Stufe, rg  Regel-Kennung (wie die Nachbar-Aufgaben der Etappe),
  fb  Fehlbilder: (art, luecke, wert, beschreibung, kennung, rechnung) – rechnung = Ausdruck, der den falschen Wert liefert (bei Auswahl: None; Begründung steht in der Beschreibung).
Die Lösung o steht NICHT hier, sondern wird aus c berechnet (zahl, luecken) bzw. aus dem Feld richtig (auswahl: Text der richtigen Option).
"""
from fractions import Fraction
import ast
import re

FBV = 'fb.verhaeltnis.falsche_richtung'
FBA = 'fb.verhaeltnis.addiert_statt_malgenommen'
FBS = 'fb.stellenwert.eine_stelle_daneben'
HL = 'Haben die beiden dieselbe Richtung? Gibt es einen Punkt, der auf beiden liegt?'

ROH = [
    # ------------------------------------------------------------ Einheit 22 gleichungen.lgs2 / loesung_parameter (Gym 8, RS 9)
    dict(th='gleichungen.lgs2', e=22, l='loesung_parameter', t='loesung_parameter', s=2, g='einkleidung', y='zahl', r=342, rg='id.algebra.gleichung_loesen', einheit='Stunden',
         text='Ein Elektriker verlangt 30 € für die Anfahrt und 40 € pro Stunde. Eine Elektrikerin verlangt nichts für die Anfahrt, aber k € pro Stunde. Für k = 50: Nach wie vielen Stunden kosten beide gleich viel?',
         c='30 / (50 - 40)', h='Stelle für beide die Kosten nach x Stunden auf und setze sie gleich.',
         w='40x + 30 = 50x ⇒ (50 − 40) · x = 30 ⇒ x = 30 : 10 = 3 Stunden. Probe: 40 · 3 + 30 = 150 und 50 · 3 = 150.',
         fb=[('zahl', None, 'nur durch k geteilt (30 : 50), statt erst k − 40 zu bilden', None, '30 / 50'),
             ('zahl', None, 'durch den Stundenpreis des Elektrikers geteilt: 30 : 40', None, '30 / 40'),
             ('zahl', None, 'nur den Unterschied der Stundenpreise 50 − 40 angegeben', None, '50 - 40')]),
    dict(th='gleichungen.lgs2', e=22, l='loesung_parameter', t='loesung_parameter', s=3, g='transfer', y='auswahl', r=341, rg='id.algebra.gleichung_loesen',
         text='Zwei große Wasserbecken werden gleichzeitig gefüllt. In Becken A sind schon 20 Liter, pro Minute kommen 8 Liter dazu. Becken B ist leer, pro Minute kommen k Liter dazu. Für welche k ist nach einiger Zeit in beiden Becken genau gleich viel Wasser?',
         a=['für jedes k über 0', 'nur für k = 8', 'nur für k > 8', 'nur für k < 8'], richtig='nur für k > 8',
         h='Stelle die Gleichung für die Zeit x auf. Wann ist der Term vor x null, wann wird x negativ?',
         w='8x + 20 = k · x ⇒ (k − 8) · x = 20 ⇒ x = 20 : (k − 8). Für k = 8 steht da 0 · x = 20: keine Lösung. Für k < 8 wäre x negativ. Nur für k > 8 gibt es einen Zeitpunkt x > 0.',
         fb=[('index', 'für jedes k über 0', 'nicht geprüft, wann k − 8 null oder negativ wird', None, None),
             ('index', 'nur für k = 8', 'genau verkehrt: Für k = 8 steht da 0 · x = 20, das hat keine Lösung', None, None),
             ('index', 'nur für k < 8', 'für k < 8 ist k − 8 negativ, also auch x = 20 : (k − 8): kein Zeitpunkt in der Zukunft', None, None)]),
    # ------------------------------------------------------------ Einheit 58 geometrie.kreis / beweis (Klasse 7)
    dict(th='geometrie.kreis', e=58, l='beweis', t='beweis', s=2, g='einkleidung', y='auswahl', r=334, rg='id.geometrie.deckungsgleich',
         text='Ein runder Platz hat den Mittelpunkt M. Am Rand stehen drei Laternen A, B und C; A und B stehen sich genau gegenüber. Tim misst bei C den Winkel zwischen den Richtungen zu A und zu B: 89°. Er sagt: „Dann gilt der Satz des Thales hier nicht.“ Was stimmt?',
         a=['Tim hat recht: Eine Messung von 89° widerlegt den Satz.', 'Der Satz gilt nur ungefähr: Alles von 89° bis 91° ist erlaubt.',
            'Der Satz ist bewiesen: Der Winkel ist genau 90°, Tim misst ungenau.', 'Erst wenn man sehr oft 90° misst, ist der Satz bewiesen.'],
         richtig='Der Satz ist bewiesen: Der Winkel ist genau 90°, Tim misst ungenau.',
         h='Was zählt mehr: eine einzelne Messung oder ein Beweis?',
         w='A und B stehen sich gegenüber, also ist [AB] ein Durchmesser, und C liegt auf dem Kreis. Der Satz des Thales ist bewiesen (gleich lange Radien, gleichschenklige Dreiecke): Der Winkel bei C ist genau 90°. Messen ist nie ganz genau; 89° ist ein Messfehler, kein Gegenbeispiel.',
         fb=[('index', 'Tim hat recht: Eine Messung von 89° widerlegt den Satz.', 'Messfehler mit Gegenbeispiel verwechselt: Ein bewiesener Satz gilt immer', None, None),
             ('index', 'Der Satz gilt nur ungefähr: Alles von 89° bis 91° ist erlaubt.', 'aus der Messungenauigkeit eine Regel gemacht: Der Satz sagt genau 90°', None, None),
             ('index', 'Erst wenn man sehr oft 90° misst, ist der Satz bewiesen.', 'Messen liefert nur eine Vermutung; auch viele Messungen sind kein Beweis', None, None)]),
    dict(th='geometrie.kreis', e=58, l='beweis', t='beweis', s=2, g='einkleidung', y='zahl', r=335, rg='id.geometrie.deckungsgleich', einheit='°',
         text='Am Rand eines kreisrunden Teichs mit Mittelpunkt M liegen drei Bojen A, B und C. A und B liegen sich genau gegenüber. Von C sind Seile zu A, zu B und zu M gespannt. Der Winkel ∠BAC ist 35° groß. Wie groß ist der Winkel ∠MCB zwischen den Seilen nach M und nach B?',
         c='90 - 35', h='MA und MC sind Radien. Was weißt du über das Dreieck AMC – und über den ganzen Winkel bei C?',
         w='MA = MC (Radien), also ist das Dreieck AMC gleichschenklig: ∠ACM = ∠BAC = 35°. Der ganze Winkel bei C ist nach dem Satz des Thales 90°. Also ∠MCB = 90° − 35° = 55°.',
         fb=[('zahl', None, 'den Winkel ∠ACM angegeben (Basiswinkel im Dreieck AMC); gefragt ist ∠MCB', None, '35'),
             ('zahl', None, 'den ganzen Winkel bei C (Satz des Thales) angegeben', None, '90'),
             ('zahl', None, 'den Mittelpunktswinkel ∠BMC = 2 · 35° angegeben', None, '2 * 35'),
             ('zahl', None, '180° − 35° gerechnet', None, '180 - 35')]),
    # ------------------------------------------------------------ Einheit 68 abbildungen.determinanten2 / umlaufsinn (RS 7)
    dict(th='abbildungen.determinanten2', e=68, l='umlaufsinn', t='umlaufsinn', s=2, g='einkleidung', y='zahl', r=0, rg='id.geometrie.deckungsgleich', einheit='m²',
         text='Ein Vermesser läuft die drei Grenzsteine eines Grundstücks in der Reihenfolge A(10 | 20), B(30 | 50), C(40 | 10) ab (Angaben in Metern). Berechne den Flächeninhalt des Grundstücks mit der Determinante aus AB und AC.',
         c='abs((20) * (-10) - (30) * (30)) / 2', h='Die Determinante wird hier negativ. Was sagt das Vorzeichen, und was ist dann die Fläche?',
         w='Vektor AB = (20 | 30), Vektor AC = (30 | −10). Determinante: 20 · (−10) − 30 · 30 = −1 100. Negativ: A → B → C läuft im Uhrzeigersinn. Fläche = ½ · |−1 100| = 550 m².',
         fb=[('zahl', None, 'Betrag vergessen: Eine Fläche ist nie negativ', None, '((20) * (-10) - (30) * (30)) / 2'),
             ('zahl', None, 'nicht halbiert: Der Betrag der Determinante gehört zum Parallelogramm', None, 'abs((20) * (-10) - (30) * (30))'),
             ('zahl', None, 'die Determinante selbst angegeben', None, '(20) * (-10) - (30) * (30)'),
             ('zahl', None, 'Vorzeichenfehler in der Determinante: −200 + 900 statt −200 − 900', None, 'abs((20) * (-10) + (30) * (30)) / 2')]),
    dict(th='abbildungen.determinanten2', e=68, l='umlaufsinn', t='umlaufsinn', s=3, g='transfer', y='auswahl', r=-1, rg='id.geometrie.deckungsgleich',
         text='Ein Mähroboter soll den Rand einer dreieckigen Rasenfläche gegen den Uhrzeigersinn abfahren. Die Ecken sind P(1 | 1), Q(3 | 6) und R(7 | 2); er startet in P. In welcher Reihenfolge muss er fahren?',
         a=['P → Q → R → P', 'P → R → Q → P', 'Beide Reihenfolgen laufen gegen den Uhrzeigersinn.', 'Keine: P, Q und R liegen auf einer Geraden.'], richtig='P → R → Q → P',
         h='Berechne die Determinante aus PQ und PR. Was sagt ihr Vorzeichen über P → Q → R?',
         w='Vektor PQ = (2 | 5), Vektor PR = (6 | 1). Determinante: 2 · 1 − 5 · 6 = −28. Negativ: P → Q → R läuft im Uhrzeigersinn. Andersherum, also P → R → Q, läuft es gegen den Uhrzeigersinn (Determinante aus PR und PQ: 6 · 5 − 1 · 2 = 28).',
         fb=[('index', 'P → Q → R → P', 'Vorzeichen falsch gedeutet: Die Determinante aus PQ und PR ist −28, P → Q → R läuft also im Uhrzeigersinn', None, None),
             ('index', 'Beide Reihenfolgen laufen gegen den Uhrzeigersinn.', 'Umkehren der Reihenfolge dreht den Umlaufsinn um: Es stimmt nur eine Richtung', None, None),
             ('index', 'Keine: P, Q und R liegen auf einer Geraden.', 'auf einer Geraden lägen die Punkte nur bei Determinante 0; hier ist sie −28', None, None)]),
    # ------------------------------------------------------------ Einheit 49 geometrie.winkel / uhr (Klasse 5)
    dict(th='geometrie.winkel', e=49, l='uhr', t='uhr', s=2, g='einkleidung', y='zahl', r=341, rg='id.geometrie.winkel', einheit='°',
         text='Die erste Schulstunde dauert 45 Minuten. Um wie viel Grad dreht sich der Minutenzeiger der Klassenuhr in dieser Zeit?',
         c='45 * 6', h='Der Minutenzeiger schafft in 60 Minuten eine ganze Drehung.', w='Der Minutenzeiger dreht sich um 6° pro Minute: 45 · 6° = 270°.',
         fb=[('zahl', None, 'Minuten und Grad gleichgesetzt', None, '45'),
             ('zahl', None, 'mit dem Stundenzeiger gerechnet: 45 : 2', None, '45 / 2'),
             ('zahl', None, 'mit 30° pro Minute gerechnet; 30° gehören zu einem Stundenabstand', None, '45 * 30'),
             ('zahl', None, 'den Rest zur vollen Drehung angegeben: 360° − 270°', None, '360 - 45 * 6')]),
    dict(th='geometrie.winkel', e=49, l='uhr', t='uhr', s=2, g='einkleidung', y='zahl', r=342, rg='id.geometrie.winkel', einheit='°',
         text='Ein Kuchen muss 50 Minuten im Ofen bleiben. Um wie viel Grad dreht sich der Stundenzeiger der Küchenuhr in dieser Zeit?',
         c='50 / 60 * 30', h='Der Stundenzeiger braucht 60 Minuten für 30°.', w='Der Stundenzeiger dreht sich in 60 Minuten um 30°, also um 1° in 2 Minuten: (50 : 2)° = 25°.',
         fb=[('zahl', None, 'mit dem Minutenzeiger gerechnet: 50 · 6', None, '50 * 6'),
             ('zahl', None, '50 · 2 statt 50 : 2 gerechnet', None, '50 * 2'),
             ('zahl', None, 'Minuten und Grad gleichgesetzt', None, '50'),
             ('zahl', None, '50 · 30 gerechnet; 30° schafft der Stundenzeiger erst in einer ganzen Stunde', None, '50 * 30')]),
    # ------------------------------------------------------------ Einheit 50 groessen.einheiten / zeit (Klasse 5)
    dict(th='groessen.einheiten', e=50, l='zeit', t='zeit', s=2, g='einkleidung', y='luecken', r=347, rg='id.verhaeltnisse.groesse',
         text='Ein Regionalzug fährt um 9:47 Uhr ab und kommt um 12:05 Uhr an. Wie lange dauert die Fahrt?', schablone='□ h □ min', hinweis='Erst die Stunden, dann die Minuten.',
         c=['(12 * 60 + 5 - (9 * 60 + 47)) // 60', '(12 * 60 + 5 - (9 * 60 + 47)) % 60'], h='Rechne zuerst bis zur nächsten vollen Stunde.',
         w='Bis 10:00 Uhr sind es 13 min. Von 10:00 Uhr bis 12:00 Uhr: 2 h. Bis 12:05 Uhr: 5 min. Zusammen 2 h 18 min.',
         fb=[('luecke', 1, '12 − 9 = 3 Stunden gerechnet, ohne auf die Minuten zu achten', None, '12 - 9'),
             ('luecke', 2, '47 − 5 gerechnet, statt über die volle Stunde zu gehen', None, '47 - 5'),
             ('luecke', 2, 'nur die 13 min bis zur vollen Stunde; die 5 min danach fehlen', None, '60 - 47'),
             ('luecke', 2, '47 + 5 gerechnet; es zählen die 13 min bis 10:00 Uhr, nicht die 47', None, '47 + 5')]),
    dict(th='groessen.einheiten', e=50, l='zeit', t='zeit', s=2, g='einkleidung', y='luecken', r=348, rg='id.verhaeltnisse.groesse',
         text='Ein Fußballspiel beginnt um 15:30 Uhr. Es dauert zweimal 45 Minuten, dazwischen sind 15 Minuten Pause. Wann ist das Spiel zu Ende?', schablone='□:□ Uhr',
         hinweis='Stunde ins erste Feld, Minuten ins zweite.',
         c=['(15 * 60 + 30 + 2 * 45 + 15) // 60', '(15 * 60 + 30 + 2 * 45 + 15) % 60'], h='Wie viele Minuten vergehen insgesamt? Über 60 min gibt es eine Stunde mehr.',
         w='2 · 45 min + 15 min = 105 min = 1 h 45 min. 15:30 Uhr + 1 h = 16:30 Uhr, + 45 min = 17:15 Uhr.',
         fb=[('luecke', 1, 'eine Stunde zu früh: zum Beispiel nur eine Halbzeit gerechnet (15:30 Uhr + 45 min = 16:15 Uhr)', None, '(15 * 60 + 30 + 45) // 60'),
             ('luecke', 2, 'die Pause vergessen: 15:30 Uhr + 90 min = 17:00 Uhr', None, '(15 * 60 + 30 + 2 * 45) % 60')]),
    # ------------------------------------------------------------ Einheit 51 messen.flaechen / kommaschreibweise (Klasse 5)
    dict(th='messen.flaechen', e=51, l='kommaschreibweise', t='kommaschreibweise', s=2, g='einkleidung', y='zahl', r=318, rg='rr.stellenwert', einheit='m²',
         text='Ein Teppich ist 8 m² 5 dm² groß. Auf dem Preisschild soll die Fläche in m² mit Komma stehen. Welche Zahl gehört auf das Schild?',
         c='8 + 5 / 100', h='Bei Flächen bekommt die kleinere Einheit zwei Stellen.', w='dm² bekommen zwei Stellen: Aus 5 wird 05. 8 m² 5 dm² = 8,05 m².',
         fb=[('zahl', None, 'die 5 dm² als nur eine Stelle geschrieben; bei Flächen sind es zwei Stellen', None, '8 + 5 / 10'),
             ('zahl', None, 'alles in dm² angegeben statt in m²', None, '8 * 100 + 5'),
             ('zahl', None, 'drei Stellen für die kleinere Einheit genommen, wie bei kg und g', None, '8 + 5 / 1000')]),
    dict(th='messen.flaechen', e=51, l='kommaschreibweise', t='kommaschreibweise', s=2, g='einkleidung', y='zahl', r=319, rg='rr.stellenwert', einheit='m²',
         text='Ein Schulgarten ist 6,4 a groß. Im Antrag für den neuen Zaun muss die Fläche in m² stehen. Wie viele m² sind das?',
         c='64 * 100 / 10', h='Mal 100 verschiebt das Komma um zwei Stellen.', w='1 a = 100 m². Mal 100: Komma zwei Stellen nach rechts. 6,4 a = 640 m².',
         fb=[('zahl', None, 'nur mal 10 gerechnet: Komma eine Stelle verschoben', FBS, '64 * 10 / 10'),
             ('zahl', None, 'mal 1 000 gerechnet: drei Stellen statt zwei', None, '64 * 1000 / 10'),
             ('zahl', None, 'als 6 a 4 m² gelesen; die 4 steht aber für 40 m²', None, '6 * 100 + 4'),
             ('zahl', None, 'durch 100 geteilt statt mal 100', None, '64 / 10 / 100')]),
    # ------------------------------------------------------------ Einheit 54 abbildungen.kongruenz / winkelhalbierende (RS 6, Gym 7)
    dict(th='abbildungen.kongruenz', e=54, l='winkelhalbierende', t='winkelhalbierende', s=2, g='einkleidung', y='zahl', r=471, rg='id.geometrie.abstand', einheit='°',
         text='Zwei gerade Straßen treffen sich an einer Kreuzung unter einem Winkel von 64°. Ein Radweg beginnt an der Kreuzung und verläuft genau auf der Winkelhalbierenden. Wie groß ist der Winkel zwischen dem Radweg und jeder der beiden Straßen?',
         c='64 / 2', h='Die Winkelhalbierende teilt den Winkel in zwei gleich große Teile.', w='Die Winkelhalbierende halbiert den Winkel: 64° : 2 = 32°.',
         fb=[('zahl', None, 'verdoppelt statt halbiert', None, '64 * 2'),
             ('zahl', None, 'den ganzen Winkel angegeben, nicht halbiert', None, '64'),
             ('zahl', None, 'den Nebenwinkel 180° − 64° berechnet', None, '180 - 64'),
             ('zahl', None, 'den Nebenwinkel halbiert: (180° − 64°) : 2', None, '(180 - 64) / 2')]),
    dict(th='abbildungen.kongruenz', e=54, l='winkelhalbierende', t='winkelhalbierende', s=2, g='einkleidung', y='zahl', r=472, rg='id.geometrie.abstand', einheit='m',
         text='Zwei gerade Wege gehen von einem Tor aus. Ein Brunnen steht genau auf der Winkelhalbierenden zwischen den Wegen. Vom Brunnen zum linken Weg sind es auf dem kürzesten Weg 12 m. Ein Kind läuft vom Brunnen auf dem kürzesten Weg zum rechten Weg und wieder zurück. Wie viele Meter läuft es?',
         c='2 * 12', h='Was gilt für die Abstände eines Punktes auf der Winkelhalbierenden zu den beiden Schenkeln?',
         w='Jeder Punkt der Winkelhalbierenden ist von beiden Schenkeln gleich weit entfernt: Auch zum rechten Weg sind es 12 m. Hin und zurück: 2 · 12 m = 24 m.',
         fb=[('zahl', None, 'nur den Hinweg gerechnet', None, '12'),
             ('zahl', None, 'den Abstand halbiert; halbiert wird der Winkel, die Abstände sind gleich', None, '12 / 2'),
             ('zahl', None, 'den Abstand zum rechten Weg doppelt so groß angenommen', None, '2 * (2 * 12)')]),
    # ------------------------------------------------------------ Einheit 7 groessen.indirekt / dreisatz (Teilfähigkeit rechnen; RS 7, Gym 8)
    dict(th='groessen.indirekt', e=7, l='dreisatz', t='rechnen', s=2, g='einkleidung', y='zahl', r=335, rg='rr.verhaeltnis', einheit='Tage',
         text='Der Heuvorrat eines Reitstalls reicht für 12 Pferde genau 15 Tage. Jedes Pferd frisst täglich gleich viel. Wie viele Tage reicht derselbe Vorrat für 9 Pferde?',
         c='12 * 15 / 9', h='Über die Einheit: Wie lange reicht der Vorrat für ein Pferd allein?', w='Ein Pferd: 15 · 12 = 180 Tage. 9 Pferde: 180 : 9 = 20 Tage.',
         fb=[('zahl', None, 'direkt proportional gerechnet: 15 · 9 : 12', FBV, '15 * 9 / 12'),
             ('zahl', None, '15 + 3 gerechnet: 3 Pferde weniger, also 3 Tage mehr', FBA, '15 + (12 - 9)'),
             ('zahl', None, '15 − 3 gerechnet', None, '15 - (12 - 9)'),
             ('zahl', None, 'beim Vorrat für ein Pferd stehen geblieben', None, '12 * 15')]),
    dict(th='groessen.indirekt', e=7, l='dreisatz', t='rechnen', s=2, g='einkleidung', y='zahl', r=336, rg='rr.verhaeltnis', einheit='€',
         text='Für die Klassenfahrt wird ein Bus gemietet. Der Bus kostet immer gleich viel, egal wie viele mitfahren. Bei 24 Kindern zahlt jedes Kind 15 €. Wie viel zahlt jedes Kind, wenn 30 Kinder mitfahren?',
         c='24 * 15 / 30', h='Wie viel kostet der Bus insgesamt?', w='Der Bus kostet 24 · 15 € = 360 €. Bei 30 Kindern: 360 € : 30 = 12 €.',
         fb=[('zahl', None, 'direkt proportional gerechnet: 15 · 30 : 24', FBV, '15 * 30 / 24'),
             ('zahl', None, '15 + 6 gerechnet: 6 Kinder mehr, also 6 € mehr', FBA, '15 + (30 - 24)'),
             ('zahl', None, '15 − 6 gerechnet', None, '15 - (30 - 24)'),
             ('zahl', None, 'den Gesamtpreis des Busses angegeben', None, '24 * 15')]),
    # ------------------------------------------------------------ Einheit 30 raum.schraegbilder / lage (RS 7)
    dict(th='raum.schraegbilder', e=30, l='lage', t='lage', s=2, g='einkleidung', y='auswahl', r=335, rg='id.flaeche_raum.haut',
         text='Eine Turnhalle hat die Form eines Quaders. Ein Seil ist am Boden entlang der vorderen Wand gespannt (von links nach rechts). An der Decke hängt eine Leuchtröhre entlang der rechten Seitenwand (von vorne nach hinten). Wie liegen die Geraden von Seil und Leuchtröhre zueinander?',
         a=['parallel', 'schneiden sich', 'windschief', 'identisch'], richtig='windschief', h=HL,
         w='Das Seil läuft quer, die Leuchtröhre nach hinten: nicht parallel. Das Seil liegt am Boden, die Leuchtröhre an der Decke: kein gemeinsamer Punkt. Also windschief.',
         fb=[('index', 'parallel', 'verschiedene Richtungen übersehen: quer und nach hinten ist nicht parallel', None, None),
             ('index', 'schneiden sich', 'beide Kanten enden über- bzw. untereinander an der vorderen rechten Ecke, aber eine am Boden und eine an der Decke: kein gemeinsamer Punkt', None, None),
             ('index', 'identisch', 'identisch wären sie nur, wenn es dieselbe Gerade wäre', None, None)]),
    dict(th='raum.schraegbilder', e=30, l='lage', t='lage', s=2, g='einkleidung', y='auswahl', r=336, rg='id.flaeche_raum.haut',
         text='Ein Bücherregal hat die Form eines Quaders. Betrachte die vordere Kante des obersten Bretts und die hintere Kante des untersten Bretts. Beide Kanten laufen von links nach rechts. Wie liegen die Geraden durch diese Kanten zueinander?',
         a=['windschief', 'schneiden sich', 'identisch', 'parallel'], richtig='parallel', h=HL,
         w='Beide Kanten laufen von links nach rechts: gleiche Richtung. Sie liegen an verschiedenen Stellen (oben vorne und unten hinten) und haben keinen gemeinsamen Punkt. Also parallel.',
         fb=[('index', 'windschief', 'verschiedene Höhe und Tiefe heißt nicht windschief: Die Richtung ist gleich, also parallel', None, None),
             ('index', 'schneiden sich', 'Geraden mit gleicher Richtung und verschiedener Lage haben keinen gemeinsamen Punkt', None, None),
             ('index', 'identisch', 'gleiche Richtung, aber zwei verschiedene Geraden', None, None)]),
    # ------------------------------------------------------------ Einheit 30 raum.schraegbilder / pyramide (RS 7)
    dict(th='raum.schraegbilder', e=30, l='pyramide', t='pyramide', s=2, g='einkleidung', y='zahl', r=6, rg='id.flaeche_raum.haut', einheit='Stangen',
         text='Ein Zelt hat die Form einer Pyramide mit einem sechseckigen Boden. An jeder Kante des Zeltes verläuft eine Stange – auch am Boden. Wie viele Stangen hat das Zelt?',
         c='2 * 6', h='Zähle die Kanten am Boden und die Kanten zur Spitze getrennt.', w='Sechseck-Pyramide: 6 Kanten am Boden und 6 Seitenkanten zur Spitze, zusammen 2 · 6 = 12 Stangen.',
         fb=[('zahl', None, 'nur die Bodenkanten oder nur die Seitenkanten gezählt', None, '6'),
             ('zahl', None, 'die Ecken gezählt (6 + 1) statt der Kanten', None, '6 + 1'),
             ('zahl', None, 'wie beim Prisma gerechnet: 3 · 6', None, '3 * 6')]),
    dict(th='raum.schraegbilder', e=30, l='pyramide', t='pyramide', s=2, g='einkleidung', y='zahl', r=8, rg='id.flaeche_raum.haut', einheit='Papierteile',
         text='Ein Lampenschirm hat die Form einer Pyramide mit achteckiger Grundfläche. Jede Fläche wird einzeln aus Papier ausgeschnitten, auch die Grundfläche. Wie viele Papierteile sind das?',
         c='8 + 1', h='Wie viele Dreiecke treffen sich an der Spitze? Vergiss die Grundfläche nicht.', w='Achteck-Pyramide: 8 Dreiecke als Seitenflächen und 1 Grundfläche, zusammen 8 + 1 = 9 Papierteile.',
         fb=[('zahl', None, 'die Grundfläche vergessen', None, '8'),
             ('zahl', None, 'die Kanten gezählt (2 · 8) statt der Flächen', None, '2 * 8'),
             ('zahl', None, 'wie beim Prisma gerechnet: 8 + 2', None, '8 + 2')]),
    # ------------------------------------------------------------ Einheit 58 geometrie.kreis / umkreis_inkreis (Klasse 7)
    dict(th='geometrie.kreis', e=58, l='umkreis_inkreis', t='umkreis_inkreis', s=2, g='einkleidung', y='auswahl', r=332, rg='id.geometrie.abstand',
         text='In ein dreieckiges Blumenbeet soll ein möglichst großes rundes Wasserbecken gebaut werden. Es soll alle drei Ränder des Beetes berühren. Wo liegt der Mittelpunkt des Beckens?',
         a=['im Schnittpunkt der Mittelsenkrechten', 'in der Mitte der längsten Seite', 'im Schnittpunkt der Winkelhalbierenden', 'in der Ecke mit dem größten Winkel'],
         richtig='im Schnittpunkt der Winkelhalbierenden', h='Der Mittelpunkt muss von allen drei Seiten gleich weit entfernt sein.',
         w='Das Becken ist der Inkreis des Dreiecks. Sein Mittelpunkt ist von allen drei Seiten gleich weit entfernt: Er ist der Schnittpunkt der Winkelhalbierenden.',
         fb=[('index', 'im Schnittpunkt der Mittelsenkrechten', 'Umkreis und Inkreis verwechselt: Die Mittelsenkrechten liefern den Punkt, der von den Ecken gleich weit entfernt ist', None, None),
             ('index', 'in der Mitte der längsten Seite', 'die Mitte einer Seite liegt auf dem Rand: Abstand 0 zu dieser Seite', None, None),
             ('index', 'in der Ecke mit dem größten Winkel', 'eine Ecke liegt auf zwei Rändern zugleich; dort passt kein Kreis hinein', None, None)]),
    dict(th='geometrie.kreis', e=58, l='umkreis_inkreis', t='umkreis_inkreis', s=2, g='einkleidung', y='luecken', r=333, rg='id.geometrie.abstand',
         text='Drei Dörfer liegen auf einer Karte bei A(0 | 0), B(8 | 0) und C(0 | 6). Ein Funkmast soll von allen drei Dörfern gleich weit entfernt stehen. Bestimme seinen Standort M.',
         schablone='M(□ | □)', hinweis='Trage die x- und die y-Koordinate ein.',
         c=['8 / 2', '6 / 2'], h='Welche Punkte sind von A und B gleich weit entfernt? Welche von A und C?',
         w='Mittelsenkrechte von [AB]: alle Punkte mit x = 4. Mittelsenkrechte von [AC]: alle Punkte mit y = 3. Schnittpunkt: M(4 | 3). Probe: Von M sind es zu A, B und C jeweils 5 Längeneinheiten.',
         fb=[('luecke', 1, 'den Inkreismittelpunkt (2 | 2) bestimmt; er ist von den Seiten gleich weit entfernt, nicht von den Ecken', None, '(8 + 6 - 10) / 2'),
             ('luecke', 1, 'x = 0 gewählt: Punkte auf der y-Achse (wie die Mitte von [AC]) sind von A und B nicht gleich weit entfernt', None, '0'),
             ('luecke', 2, 'y = 0 gewählt: Die Mitte von [AB] ist nur von A und B gleich weit entfernt, nicht von C', None, '0')]),
]

_OPS = {ast.Add: lambda a, b: a + b, ast.Sub: lambda a, b: a - b, ast.Mult: lambda a, b: a * b, ast.Div: lambda a, b: a / b,
        ast.FloorDiv: lambda a, b: Fraction(a // b), ast.Mod: lambda a, b: a % b, ast.Pow: lambda a, b: a ** b}


def rechne(ausdruck):
    """Ausdruck (Felder c und Fehlbild-Rechnung) exakt mit Brüchen auswerten: nur Zahlen, + - * / // % **, Klammern, abs/min/max."""
    def ev(n):
        if isinstance(n, ast.Expression): return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool): return Fraction(str(n.value))
        if isinstance(n, ast.BinOp) and type(n.op) in _OPS: return _OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)): return -ev(n.operand) if isinstance(n.op, ast.USub) else ev(n.operand)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ('abs', 'min', 'max') and not n.keywords:
            return {'abs': abs, 'min': min, 'max': max}[n.func.id](*[ev(x) for x in n.args])
        raise ValueError(f'nicht erlaubt im Ausdruck: {ast.dump(n)[:80]}')
    return ev(ast.parse(ausdruck, mode='eval'))


def zahl(q):
    """Bruch als JSON-Zahl: ganze Zahl als int, sonst endliche Dezimalzahl als float (nur wenn exakt)."""
    q = Fraction(q)
    if q.denominator == 1: return int(q)
    n = q.denominator
    while n % 2 == 0: n //= 2
    while n % 5 == 0: n //= 5
    assert n == 1, f'{q} ist keine endliche Dezimalzahl'
    return float(q)


def wert_text(q):
    """Bruch als Text für die Spalte aufgabe_fehlbild.wert (Dezimalpunkt, ohne Exponent, ohne Nachkomma-Nullen)."""
    q = Fraction(q)
    if q.denominator == 1: return str(int(q))
    s = f'{q.numerator / q.denominator:.12f}'.rstrip('0')
    assert Fraction(s) == q, (s, q)
    return s


def aufgaben():
    """Die 22 Aufgaben fertig gerechnet: Themen-Felder (l, t, p, s, g, y, f, a, o, c, w, h) plus th, e, r, rg, fb = [[art, luecke, wert, beschreibung, kennung, regel], …], fbn = Rechnung je Fehlbild."""
    out = []
    for x in ROH:
        f = {'text': x['text']}
        if x['y'] == 'luecken': f.update(schablone=x['schablone'], hinweis=x['hinweis'])
        a = {'th': x['th'], 'e': x['e'], 'r': x['r'], 'rg': x['rg'], 'l': x['l'], 't': x['t'], 'p': 'uebung', 's': x['s'], 'g': x['g'], 'y': x['y'], 'f': f}
        if x['y'] == 'zahl':
            a['o'] = {'wert': zahl(rechne(x['c']))}
            if x.get('einheit'): a['o']['einheit'] = x['einheit']
            a['c'] = x['c']
        elif x['y'] == 'luecken':
            a['o'] = {'werte': [zahl(rechne(c)) for c in x['c']]}
            assert all(isinstance(v, int) for v in a['o']['werte'])
            assert x['schablone'].count('□') == len(x['c'])
            a['c'] = list(x['c'])
        else:
            assert x['a'].count(x['richtig']) == 1 and len(set(x['a'])) == len(x['a']) and 3 <= len(x['a']) <= 4
            a['a'] = list(x['a']); a['o'] = {'index': x['a'].index(x['richtig'])}
        a['w'] = x['w']; a['h'] = x['h']
        fb, fbn = [], []
        for art, zwei, beschr, kenn, rech in x['fb']:
            assert art == {'zahl': 'zahl', 'luecken': 'luecke', 'auswahl': 'index'}[x['y']]
            if art == 'index':
                assert zwei in x['a'] and zwei != x['richtig']
                fb.append(['index', None, str(x['a'].index(zwei)), beschr, kenn, x['rg'] if kenn else None]); fbn.append(None)
            else:
                v = rechne(rech)
                if art == 'luecke': assert v.denominator == 1
                fb.append([art, zwei if art == 'luecke' else None, wert_text(v), beschr, kenn, x['rg'] if kenn else None]); fbn.append(rech)
        if x['y'] == 'auswahl': assert sorted(int(z[2]) for z in fb) == [i for i in range(len(x['a'])) if i != a['o']['index']], 'jede falsche Option braucht genau ein Fehlbild'
        a['fb'] = fb; a['fbn'] = fbn
        out.append(a)
    return out


THEMEN_FELDER = ('l', 't', 'p', 's', 'g', 'y', 'f', 'a', 'o', 'c', 'w', 'h')


def themen_eintrag(a):
    """Aufgabe so, wie sie in inhalte/themen/<thema>.json steht (ohne Platz, Regel, Fehlbilder)."""
    return {k: a[k] for k in THEMEN_FELDER if k in a}


def typografie_ok(t):
    return not re.search(r'\d-\d|(?<=\d) ?\* ?(?=\d)|\d\.\d', t)
