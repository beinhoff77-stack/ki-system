from kern import *

# Welle 1, Runde 2 (nach Vorprüfung W1 und Urteil 1222): je Lernziel 5 Aufgaben (1 Test, 2 Korrektur, 2 Sicherung).
# Kennungen VT2-085 … VT2-119. Zuordnung alt → neu und Abarbeitung der Befunde: korrektur-nach-vorpruefung-w1.md.


def bauen():
    einheit('zahlen.natuerlich')
    LP = 'M5 1 (Natürliche Zahlen)'
    # ---------------- stellenwert ----------------
    lz = 'stellenwert'
    Z(lz, 'test', 'rueckwaerts', None, 3, LP,
      'Eine sechsstellige Zahl enthält die Ziffer 4 genau zweimal. Die vordere 4 ist 1 000-mal so viel wert wie die hintere 4. Die vier übrigen Ziffern sind alle voneinander verschieden. Wie heißt die größte Zahl, für die das alles gilt?',
      984764, '900000 + 80000 + 4000 + 700 + 60 + 4',
      [(987644, '987644', 'die beiden Vieren nebeneinander ans Ende gesetzt; dann ist die vordere 4 nur 10-mal so viel wert wie die hintere'),
       (987464, '987464', 'zwei Stellen Abstand gewählt; dann ist die vordere 4 nur 100-mal so viel wert wie die hintere'),
       (948764, '948764', 'vier Stellen Abstand gewählt, weil 1 000 vier Ziffern hat; dann ist die vordere 4 sogar 10 000-mal so viel wert'),
       (948746, '948746', 'den Abstand von drei Stellen richtig gewählt, die Vieren aber an die 2. und 5. statt an die 3. und 6. Stelle gesetzt')],
      '1 000-mal so viel wert heißt: Die vordere 4 steht drei Stellen weiter links als die hintere (zum Beispiel Tausender und Einer). '
      'In einer sechsstelligen Zahl geht das an den Stellen 1 und 4, 2 und 5 oder 3 und 6 (von links gezählt). Damit die Zahl groß wird, sollen vorn '
      'möglichst große Ziffern stehen: 9 und 8 vor der vorderen 4, dann 7 und 6 auf die übrigen Plätze: 984 764. Probe: Die vordere 4 ist 4 000 wert, '
      'die hintere 4 ist 4 wert, das ist 1 000-mal so viel. Mit den Vieren an Stelle 2 und 5 wäre die größte Zahl nur 948 746.',
      'Die Übungen fragen nach dem Wert einer Ziffer an einer genannten Stelle; hier muss aus einem Wertverhältnis der Abstand zweier Stellen erschlossen und daraus die größte passende Zahl gebaut werden.')
    A(lz, 'korrektur', 'begruenden', None, 2, LP,
      'In einer Zahl tauschen die Ziffer an der Zehntausenderstelle und die Ziffer an der Tausenderstelle ihre Plätze; alle anderen Ziffern bleiben, wie sie sind. Dadurch wird die Zahl um genau 36 000 größer. Welche Aussage folgt sicher daraus?',
      ['Die Tausenderziffer war um 4 größer als die Zehntausenderziffer, denn jeder Unterschied von 1 bringt hier 9 000.',
       'Die beiden Ziffern waren 0 und 4, denn nur dann wird die Zahl durch den Tausch um genau 36 000 größer.',
       'Die Zehntausenderziffer war um 4 größer als die Tausenderziffer, denn beim Tausch wächst eine Zahl nur, wenn die größere Ziffer nach hinten rückt.',
       'Über die beiden Ziffern lässt sich nichts sagen, denn der Zuwachs hängt auch von den übrigen Ziffern ab.'], 0,
      {1: 'Hält ein passendes Beispiel für das einzige: Auch 1 und 5, 2 und 6 bis 5 und 9 ergeben 36 000, denn es zählt nur der Unterschied der beiden Ziffern.',
       2: 'Verwechselt die Richtung: Rückt die größere Ziffer von der Zehntausender- an die Tausenderstelle, wird die Zahl kleiner, nicht größer.',
       3: 'Übersieht, dass die übrigen Ziffern an ihrem Platz bleiben und zum Zuwachs nichts beitragen.'},
      'Nur die beiden getauschten Stellen ändern sich. Ist die Tausenderziffer um 1 größer als die Zehntausenderziffer, so gewinnt die Zahl nach dem Tausch an der '
      'Zehntausenderstelle 10 000 und verliert an der Tausenderstelle 1 000, zusammen 9 000. Bei einem Unterschied von 4 sind es 4 · 9 000 = 36 000. '
      'Die Tausenderziffer war also um 4 größer; welche zwei Ziffern es genau waren (0 und 4, 1 und 5, …, 5 und 9), lässt sich nicht sagen.',
      'Die Übungen tauschen zwei Ziffern einer gegebenen Zahl und rechnen den Zuwachs aus; hier wird aus dem Zuwachs geschlossen, was über die Ziffern sicher feststeht und was offen bleibt.')
    L(lz, 'korrektur', 'fehler', 'fehler_detektiv', 2, LP,
      'Ben bestimmt den Wert der Ziffer 6 in der Zahl 360 482. Zeile 1: Die 6 ist die zweite Ziffer von links. Zeile 2: Die zweite Stelle von links ist die Tausenderstelle. Zeile 3: Also ist die 6 hier 6 · 1 000 = 6 000 wert. In welcher Zeile steckt der erste Fehler, und wie viel ist die 6 wirklich wert?',
      'Fehler in Zeile □, die 6 ist □ wert', [2, 60000], ['2', '6 · 10000'],
      [(2, 6000, '6 · 1000', 'wie Ben die Tausenderstelle genommen'),
       (2, 600000, '6 · 100000', 'die Hunderttausenderstelle genommen'),
       (2, 6, '6', 'nur die Ziffer selbst als Wert genommen'),
       (1, 1, '1', 'Zeile 1 für falsch gehalten, obwohl die 6 wirklich an zweiter Stelle von links steht')],
      'Die Zahl 360 482 hat sechs Stellen: 3 Hunderttausender, 6 Zehntausender, 0 Tausender, 4 Hunderter, 8 Zehner, 2 Einer. Die zweite Stelle von links ist die Zehntausenderstelle. Die 6 ist 6 · 10 000 = 60 000 wert.',
      'Fehler-Detektiv bei der Zuordnung Stelle ↔ Stellenwert; die Übungen lesen Ziffern an einer genannten Stelle ab.')
    A(lz, 'sicherung', 'begruenden', None, 2, LP,
      'Welche Aussage über die beiden Nullen in der Zahl 7 090 stimmt?',
      ['Die Nullen dürfen weggelassen werden, denn ohne sie ändert sich die Zahl nicht: 7 090 ist wie 79.',
       'Die Nullen halten Hunderter- und Einerstelle frei, denn ohne sie wäre die Zahl nur 79.',
       'Nur die mittlere Null wird gebraucht, die Null am Ende darf wegfallen, denn 709 ist so viel wie 7 090.',
       'Nur die Null am Ende wird gebraucht, denn eine Null in der Mitte verschiebt keine Ziffer: 7 090 ist wie 790.'], 1,
      {0: 'Die Nullen sind selbst nichts wert, bestimmen aber, an welchen Stellen die 7 und die 9 stehen; 79 ist viel kleiner als 7 090.',
       2: 'Auch die Null am Ende hält eine Stelle frei: Ohne sie rücken 7, 0 und 9 eine Stelle nach rechts, 709 ist zehnmal kleiner als 7 090.',
       3: 'Was man nicht spricht, kann trotzdem nötig sein: Ohne die mittlere Null stünde die 7 an der Hunderterstelle, 790 ist viel kleiner.'},
      '7 090 = 7 Tausender + 0 Hunderter + 9 Zehner + 0 Einer. Beide Nullen halten Stellen frei: Lässt man eine von ihnen weg, rücken die Ziffern davor nach rechts (709 oder 790), ohne beide wird die Zahl 79.',
      'Die Rolle beider Nullen als Platzhalter wird begründet, auch der nicht gesprochenen; die Übungen lesen Ziffern ab oder schreiben eine Zahl aus einer Stellenwerttafel.')
    L(lz, 'sicherung', 'transfer', None, 3, LP,
      'In eine Stellenwerttafel mit den Spalten T (Tausender), H, Z und E werden genau 12 gleiche Plättchen gelegt. In einer Spalte dürfen höchstens 9 Plättchen liegen, eine Spalte darf auch leer bleiben. Die Zahl der Plättchen in einer Spalte ist die Ziffer an dieser Stelle. Welches ist die kleinste und welches die größte Zahl, die man so legen kann?',
      'kleinste Zahl □; größte Zahl □', [39, 9300], ['3 · 10 + 9', '9 · 1000 + 3 · 100'],
      [(1, 12, '12', 'alle 12 Plättchen in die Einerspalte gelegt und die Grenze von 9 Plättchen je Spalte übersehen'),
       (1, 93, '9 · 10 + 3', '9 Plättchen in die Zehner- und 3 in die Einerspalte gelegt; umgekehrt wird die Zahl kleiner'),
       (1, 66, '6 · 10 + 6', 'die Plättchen gleichmäßig auf Zehner und Einer verteilt'),
       (2, 3900, '3 · 1000 + 9 · 100', '9 Plättchen in die Hunderter- und nur 3 in die Tausenderspalte gelegt'),
       (2, 3333, '3 · 1000 + 3 · 100 + 3 · 10 + 3', 'die Plättchen gleichmäßig auf alle vier Spalten verteilt'),
       (2, 12000, '12 · 1000', 'alle 12 Plättchen in die Tausenderspalte gelegt, obwohl höchstens 9 erlaubt sind')],
      'Ein Plättchen ist umso weniger wert, je weiter rechts es liegt. Für die kleinste Zahl legt man so viele wie möglich nach rechts: 9 in die Einerspalte, die übrigen 3 in die Zehnerspalte: 39. '
      'Mit nur einer Spalte geht es nicht, weil dort höchstens 9 Plättchen liegen dürfen. Für die größte Zahl legt man so viele wie möglich nach links: 9 in die Tausenderspalte, 3 in die Hunderterspalte: 9 300.',
      'Die Übungen lesen eine fertige Stellenwerttafel ab; hier muss man den Wert der Spalten nutzen, um mit einer festen Zahl von Plättchen die kleinste und die größte Zahl zu bauen.')

    # ---------------- ziffern_zu_zahlwort ----------------
    lz = 'ziffern_zu_zahlwort'
    Z(lz, 'sicherung', 'transfer', None, 2, LP,
      'Betrachtet werden alle natürlichen Zahlen, die größer als eine Million und kleiner als zwei Millionen sind. Bei wie vielen dieser Zahlen fehlt im Zahlwort das Wort „tausend“? Dabei zählt auch „tausend“ als Teil eines Wortes, etwa in „dreitausend“ oder „hunderttausend“.',
      999, '1000999 − 1000001 + 1',
      [(1000, '999 + 1', 'die Zahl 1 000 000 mitgezählt, obwohl sie nicht größer als eine Million ist'),
       (0, '0', 'gemeint, in jeder siebenstelligen Zahl komme das Wort „tausend“ vor'),
       (999000, '999999 − 999', 'die Zahlen gezählt, in denen „tausend“ vorkommt, statt die ohne')],
      'Alle diese Zahlen haben sieben Stellen: Millionengruppe 1, dann Tausendergruppe und Einergruppe. Das Wort „tausend“ fällt genau dann weg, wenn die Tausendergruppe 000 ist; '
      'eine leere Dreiergruppe wird nicht gesprochen. Das sind die Zahlen 1 000 001 („eine Million eins“) bis 1 000 999 („eine Million neunhundertneunundneunzig“), also 1 000 999 − 1 000 001 + 1 = 999 Zahlen. '
      'Schon 1 001 000 heißt „eine Million eintausend“.',
      'Die Übungen lesen einzelne Zahlen; hier muss man aus dem Aufbau des Zahlworts nach Dreiergruppen erschließen, wann ein Wort wegfällt, und alle passenden Zahlen eines Bereichs zählen.')
    Z(lz, 'korrektur', 'transfer', None, 2, LP,
      'In der Zahl 7 000 000 wird genau eine der sechs Nullen durch eine 5 ersetzt. Bei wie vielen der sechs möglichen Stellen kommt danach im Zahlwort das Wort „tausend“ vor (auch als Teil eines Wortes)?',
      3, '6 − 3',
      [(6, '6', 'gemeint, bei jeder Stelle komme „tausend“ vor, weil die Zahl größer als tausend ist'),
       (1, '1', 'nur die Tausenderstelle selbst gezählt, nicht Zehntausender- und Hunderttausenderstelle'),
       (4, '3 + 1', 'auch die Hunderterstelle mitgezählt, weil dort „fünfhundert“ entsteht')],
      'Das Wort „tausend“ wird nur gesprochen, wenn die Tausendergruppe nicht leer ist. Zu ihr gehören die Tausender-, die Zehntausender- und die Hunderttausenderstelle: 7 005 000 („sieben Millionen fünftausend“), 7 050 000, 7 500 000. '
      'Steht die 5 in der Einergruppe (7 000 005, 7 000 050, 7 000 500), heißt die Zahl „sieben Millionen fünf“, „… fünfzig“, „… fünfhundert“. Also 3 Stellen.',
      'Die Übungen lesen eine fertige Zahl; hier wird überlegt, an welchen Stellen eine einzige Ziffer ein Gruppenwort hervorruft.')
    A(lz, 'korrektur', 'fehler', 'fehler_detektiv', 2, LP,
      'Nina liest die Zahl 3 000 900. Zeile 1: Die Zahl hat sieben Stellen, also drei Dreiergruppen: Millionengruppe, Tausendergruppe und Einergruppe. Zeile 2: Die Millionengruppe ist 3, die Tausendergruppe besteht nur aus Nullen. Zeile 3: Die 9 steht deshalb an der Hunderttausenderstelle: neunhunderttausend. Zeile 4: Nina liest also „drei Millionen neunhunderttausend“. In welcher Zeile steckt der erste Fehler, und warum?',
      ['In Zeile 1, weil eine siebenstellige Zahl keine Millionengruppe hat, sondern nur eine Tausendergruppe.',
       'In Zeile 2, weil eine Dreiergruppe nicht nur aus Nullen bestehen darf; man müsste dort eine Ziffer ergänzen.',
       'In Zeile 3, weil die 9 in der Einergruppe steht und nur die Tausendergruppe aus Nullen besteht.',
       'In Zeile 4, weil man das Wort „Millionen“ nie mit dem Wort „hundert“ verbinden darf.'], 2,
      {0: 'Eine siebenstellige Zahl hat sehr wohl eine Millionengruppe (7 Stellen = 1 + 3 + 3).',
       1: 'Eine Dreiergruppe kann aus Nullen bestehen; man spricht sie dann nicht aus.',
       3: 'Das Wort „Millionen“ kann mit jedem anderen Zahlwort verbunden werden; der Fehler liegt schon bei der Stelle der 9.'},
      'Von rechts in Dreiergruppen: 3 | 000 | 900. Die Tausendergruppe ist 000 und wird nicht gesprochen. Die 900 steht in der Einergruppe: neunhundert. Richtig: drei Millionen neunhundert.',
      'Fehler-Detektiv beim Lesen einer Zahl mit ausgefallener Tausendergruppe; die Übungen haben keine ganze Nullgruppe.')
    Z(lz, 'test', 'transfer', None, 3, LP,
      'Tim teilt eine Zahl zum Lesen von links in Dreiergruppen ein statt von rechts und liest die Gruppen dann wie üblich mit „Millionen“ und „tausend“. Aus 45 000 120 macht er so 450 | 001 | 20. Wie viele der natürlichen Zahlen von 1 000 bis 999 999 liest Tim trotzdem richtig?',
      900000, '999999 − 100000 + 1',
      [(999000, '999999 − 1000 + 1', 'alle Zahlen von 1 000 bis 999 999 gezählt, als ändere die Einteilung von links nichts'),
       (0, '0', 'gemeint, eine Einteilung von links führe immer zu einem falschen Zahlwort'),
       (990000, '999999 − 10000 + 1', 'die fünfstelligen Zahlen mitgezählt; bei ihnen bekommt die erste Gruppe von links aber drei statt zwei Ziffern')],
      'Die Dreiergruppen (Einer, Tausender, Millionen) beginnen immer rechts bei den Einern. Teilt man von links ein, entstehen nur dann dieselben Dreiergruppen, wenn die Stellenzahl ein Vielfaches von 3 ist (3, 6, 9, 12, …). Von den vier-, fünf- und sechsstelligen Zahlen der Aufgabe sind das nur die sechsstelligen. '
      'Von 1 000 bis 999 999 sind das die sechsstelligen Zahlen 100 000 bis 999 999, also 999 999 − 100 000 + 1 = 900 000 Zahlen. Bei vier- und fünfstelligen Zahlen geht es schief: 4 500 würde zu 450 | 0, also „vierhundertfünfzigtausend“.',
      'Die Übungen teilen von rechts in Dreiergruppen; hier wird untersucht, warum gerade von rechts und wann eine falsche Einteilung zufällig dasselbe ergibt.')
    L(lz, 'sicherung', 'transfer', None, 3, LP,
      'Eine natürliche Zahl, die kleiner als eine Milliarde ist, wird laut gelesen. Wie oft kann das Wort „hundert“ im Zahlwort höchstens vorkommen (auch als Teil eines Wortes wie „dreihundert“ oder „hunderttausend“)? Wie heißt die kleinste Zahl, bei der es so oft vorkommt?',
      'höchstens □-mal; kleinste Zahl □', [3, 100100100], ['3', '100000000 + 100000 + 100'],
      [(1, 9, '9', 'für jede der neun Stellen ein „hundert“ angenommen'),
       (1, 6, '3 · 2', 'gemeint, jede Dreiergruppe könne „hundert“ zweimal enthalten'),
       (2, 111111111, '111111111', 'an jeder Stelle eine 1 gesetzt; Zehner- und Einerziffern dürfen aber 0 sein'),
       (2, 100100, '100000 + 100', 'nur Tausender- und Einergruppe beachtet, die Millionengruppe vergessen')],
      'Jede Dreiergruppe (Millionen, Tausender, Einer) wird wie eine dreistellige Zahl gelesen. „hundert“ kommt in einer Dreiergruppe genau einmal vor, wenn ihre Hunderterziffer nicht 0 ist, sonst gar nicht. '
      'Eine Zahl unter einer Milliarde hat höchstens drei Dreiergruppen, also kommt „hundert“ höchstens dreimal vor. Dafür muss in jeder Dreiergruppe die Hunderterziffer mindestens 1 sein; am kleinsten wird die Zahl, '
      'wenn alle anderen Ziffern 0 sind: 100 100 100 („einhundert Millionen einhunderttausendeinhundert“).',
      'Die Übungen zählen, wie oft ein Wort in einer gegebenen Zahl vorkommt; hier wird über alle Zahlen hinweg die Höchstzahl begründet und die kleinste passende Zahl gebaut.')

    # ---------------- strahl_eintragen ----------------
    lz = 'strahl_eintragen'
    Z(lz, 'sicherung', 'umkehr', None, 2, LP,
      'Dieselben zwei Zahlen sind auf zwei Zahlenstrahlen A und B eingetragen; beide Strahlen haben gleich große Abschnitte. Auf A liegen die beiden eingetragenen Zahlen 6 cm auseinander, auf B nur 4 cm. Auf A steht 1 cm für 50. Für welche Zahl steht 1 cm auf B?',
      75, '6 · 50 : 4',
      [(50, '50', 'gemeint, 1 cm stehe auf beiden Strahlen für dieselbe Zahl'),
       (300, '6 · 50', 'den Unterschied der beiden Zahlen statt des Werts je cm angegeben'),
       (200, '4 · 50', 'die 4 cm von B mit dem Wert von 1 cm auf A malgenommen'),
       (100, '50 · (6 − 4)', 'mit dem Unterschied der beiden cm-Angaben malgenommen')],
      'Die beiden Zahlen sind auf beiden Strahlen dieselben, also auch ihr Unterschied. Auf A sind es 6 cm zu je 50, der Unterschied ist 6 · 50 = 300. Auf B verteilen sich dieselben 300 auf nur 4 cm: 300 : 4 = 75. '
      'Weniger cm für denselben Unterschied heißt: Jeder cm steht für mehr.',
      'Die Übungen bestimmen den Wert eines Abschnitts aus Anfang und Ende eines Strahls; hier sind die Zahlen unbekannt, und man muss erkennen, dass ihr Unterschied auf beiden Strahlen derselbe ist.')
    A(lz, 'korrektur', 'begruenden', None, 2, LP,
      'Ein Zahlenstrahl beginnt bei 300; die Striche haben gleiche Abstände und sind der Reihe nach mit 300, 500, 700, 900, … beschriftet. Tim behauptet: „Wenn eine Zahl auf einem Strich liegt, dann liegt auch das Doppelte dieser Zahl auf einem Strich.“ Welche Aussage stimmt?',
      ['Das stimmt nie, denn Striche tragen 3, 5, 7, … Hunderter, die Doppelten 600, 1 000, 1 400, … liegen zwischen zwei Strichen.',
       'Das stimmt immer, denn verdoppelt man eine Zahl, die auf einem Strich liegt, kommt man jedes Mal wieder genau auf einen Strich.',
       'Das stimmt manchmal, denn runde Zahlen wie Tausender liegen auf jedem Zahlenstrahl auf einem Strich.',
       'Das lässt sich nicht entscheiden, denn dafür bräuchte man die Länge eines Abstands in Zentimetern.'], 0,
      {1: 'Aus der Aufgabe: 300 liegt auf einem Strich, das Doppelte 600 liegt aber zwischen den Strichen 500 und 700.',
       2: '1 000 liegt zwischen den Strichen 900 und 1 100; eine runde Zahl muss nicht auf einem Strich liegen.',
       3: 'Ob eine Zahl auf einem Strich liegt, hängt nur von den Zahlen an den Strichen ab, nicht von der Länge in cm.'},
      'Die Striche gehören zu 300, 500, 700, 900, 1 100, …: jedes Mal eine ungerade Anzahl von Hundertern (3, 5, 7, 9, 11, …). Verdoppelt man eine solche Zahl, entsteht eine gerade Anzahl von Hundertern: '
      '600, 1 000, 1 400, 1 800, … Diese Zahlen liegen genau in der Mitte zwischen zwei Strichen. Tims Satz stimmt also für keine einzige Strichzahl.',
      'Die Übungen tragen einzelne Zahlen ein; hier wird für alle Strichzahlen entschieden, ob eine Eigenschaft gilt, wenn der Strahl nicht bei 0 beginnt.')
    A(lz, 'korrektur', 'begruenden', None, 2, LP,
      'Ein Zahlenstrahl beginnt bei 0, seine Striche haben den Abstand 10. Lena trägt eine Zahl, die auf einem Strich liegt (nicht die 0), so ein: Sie teilt die Zahl durch 10 und zählt so viele Striche ab, wobei sie den Strich bei 0 als ersten Strich mitzählt. Welche Aussage über die Stellen, an denen Lena einträgt, stimmt?',
      ['Jeder ihrer Einträge liegt genau 10 zu weit links, denn Lena zählt immer einen Abstand zu wenig.',
       'Ihre Einträge liegen richtig, denn der Strich bei 0 gehört beim Zählen zur Zahl dazu.',
       'Je größer die Zahl ist, desto weiter liegt ihr Eintrag daneben, denn der Fehler wächst mit jedem Strich.',
       'Nur bei großen Zahlen liegt ihr Eintrag daneben, denn bei kleinen Zahlen fällt ein Strich nicht ins Gewicht.'], 0,
      {1: 'Gezählt werden müssen die Abstände, nicht die Striche: Für 30 zählt Lena die Striche bei 0, 10 und 20 und landet bei 20.',
       2: 'Lena zählt bei jeder Zahl genau einen Abstand zu wenig; der Fehler ist immer derselbe, nämlich 10.',
       3: 'Auch bei kleinen Zahlen fehlt ein Abstand: Für 10 zählt Lena nur den Strich bei 0 und landet bei 0.'},
      'Zur Zahl 30 gehören 3 Abstände von 0 aus, also der Strich bei 30. Lena zählt Striche und beginnt beim Strich 0: 0, 10, 20 – sie landet bei 20. '
      'Weil sie bei jeder Zahl den Strich bei 0 mitzählt, fehlt ihr immer genau ein Abstand: Jeder Eintrag liegt 10 zu weit links.',
      'Die Übungen zählen Abschnitte bei einer einzelnen Zahl; hier wird die Folge einer falschen Zählregel für alle Zahlen beurteilt.')
    # Nachbesserung Welle 1, Runde 5 (Gegenprüfung 1307): vorher genügten (400 − 340) : 3 und (520 − 400) : 20.
    # Jetzt muss man eine zulässige Schrittweite selbst finden (größte, die passt) und dann vom Anfang aus Abschnitte zählen; zwei Lücken trennen beide Schritte.
    L(lz, 'test', 'parameter', None, 3, LP,
      'Ein Zahlenstrahl beginnt bei 340 und hat gleich große Abschnitte. Die Zahlen 400 und 520 sollen genau auf einem Strich liegen. Zwischen den Strichen bei 340 und 400 sollen mindestens 3 weitere Striche liegen. '
      'Ein Abschnitt soll dabei so groß wie möglich sein. Wie groß ist dann ein Abschnitt, und wie viele Abschnitte sind es vom Anfang bis zur 520?',
      'ein Abschnitt: □; Abschnitte vom Anfang bis zur 520: □', [15, 12], ['(400 − 340) : 4', '(520 − 340) : 15'],
      [(1, 20, '(400 − 340) : 3', 'die 3 Striche als 3 Abschnitte gezählt; 3 Striche dazwischen sind aber 4 Abschnitte'),
       (1, 60, '400 − 340', 'die Bedingung mit den Strichen nicht beachtet und nur gesehen, dass 400 und 520 auf einem Strich liegen'),
       (2, 9, '(520 − 340) : 20', 'mit einem Abschnitt von 20 gezählt (Striche statt Abschnitte)'),
       (2, 8, '(520 − 400) : 15', 'von 400 aus gezählt statt vom Anfang 340'),
       (2, 13, '(520 − 340) : 15 + 1', 'Striche statt Abschnitte gezählt und den Anfangsstrich mitgezählt')],
      'Mindestens 3 Striche zwischen 340 und 400 heißt: mindestens 4 Abschnitte auf diesem Stück. Ein Abschnitt ist also höchstens (400 − 340) : 4 = 60 : 4 = 15. '
      'Mit 15 liegt 400 auf einem Strich (4 Abschnitte), und auch 520 liegt auf einem Strich, denn 520 − 340 = 180 und 180 : 15 = 12. Also ist ein Abschnitt 15, und vom Anfang bis zur 520 sind es 12 Abschnitte. '
      'Ein größerer Abschnitt, etwa 20, ließe zwischen 340 und 400 nur 2 Striche.',
      'Die Übungen tragen eine Zahl ein, wenn Anfang und Abschnitt bekannt sind, oder suchen bei festem Anfang und fester Abschnittszahl das kürzeste Ende; hier muss man aus zwei Bedingungen (Zahlen auf Strichen, Mindestzahl an Strichen) den größten zulässigen Abschnitt bestimmen, dabei Abschnitte statt Striche zählen und dann vom Anfang aus eintragen.')
    A(lz, 'sicherung', 'begruenden', None, 3, LP,
      'Mia zeichnet einen Strahl mit gleich großen Abständen zwischen den Strichen und beschriftet die Striche der Reihe nach mit 0, 10, 100 und 1 000. Welche Aussage über Mias Zahlenstrahl stimmt?',
      ['Er ist falsch beschriftet, denn gleich lange Abschnitte müssen gleich große Unterschiede haben, hier sind es 10, 90 und 900.',
       'Er ist richtig beschriftet, denn auf einem Zahlenstrahl dürfen gleich lange Abschnitte durchaus ganz verschiedene Unterschiede haben.',
       'Nur der erste Abschnitt passt nicht, denn 10, 100 und 1 000 haben untereinander gleiche Abstände, nur die 0 stört.',
       'Das lässt sich nicht entscheiden, denn dafür müsste man wissen, wie viele Zentimeter ein Abschnitt lang ist.'], 0,
      {1: 'Auf einem Zahlenstrahl gehören gleich lange Strecken zu gleichen Unterschieden, nicht zu gleichen Vervielfachungen: 0 bis 10 ist ein Unterschied von 10, 100 bis 1 000 einer von 900.',
       2: 'Auch 10, 100 und 1 000 haben verschiedene Unterschiede (90 und 900); der Abschnitt von 100 bis 1 000 müsste 10-mal so lang sein wie der von 10 bis 100.',
       3: 'Die Länge in cm spielt keine Rolle; schon die Zahlen zeigen, dass gleich lange Abschnitte hier verschiedene Unterschiede hätten.'},
      'Auf einem Zahlenstrahl entspricht jeder gleich lange Abschnitt demselben Unterschied. Bei Mia sind die Unterschiede 10 − 0 = 10, 100 − 10 = 90 und 1 000 − 100 = 900, obwohl die Abschnitte gleich lang sind. '
      'Richtig wäre zum Beispiel 0, 10, 20, 30; für 0, 10, 100 und 1 000 müssten die Abschnitte 1-, 9- und 90-mal so lang sein wie der erste.',
      'Der Maßstabsgedanke (gleiche Strecken = gleiche Zahlenunterschiede) wird an einer falschen, aber „regelmäßig“ wirkenden Beschriftung begründet; die Übungen tragen Zahlen auf einer richtigen Skala ein.')

    # ---------------- runden_regel ----------------
    lz = 'runden_regel'
    Z(lz, 'test', 'transfer', None, 3, LP,
      'Für wie viele natürliche Zahlen von 1 bis 100 ergibt das Runden auf Zehner dieselbe Zahl wie das Runden auf Hunderter? (Auch 0 kann als Ergebnis des Rundens herauskommen.)',
      10, '4 + 6',
      [(6, '100 − 95 + 1', 'nur die Zahlen 95 bis 100 gezählt, die kleinen Zahlen 1 bis 4 vergessen (beide Rundungen ergeben dort 0)'),
       (4, '4', 'nur die Zahlen 1 bis 4 gezählt, die Zahlen 95 bis 100 vergessen'),
       (11, '4 + 6 + 1', 'die 5 mitgezählt, obwohl sie auf Zehner 10, auf Hunderter aber 0 ergibt')],
      'Auf Hunderter gerundet ergeben die Zahlen 1 bis 49 den Wert 0 und die Zahlen 50 bis 100 den Wert 100. Auf Zehner gerundet ergeben 1 bis 4 den Wert 0, und 95 bis 100 den Wert 100 (95 wird zu 100). Nur dort stimmen beide Rundungen überein: 1, 2, 3, 4 und 95, 96, 97, 98, 99, 100, das sind 4 + 6 = 10 Zahlen.',
      'Zwei Rundungen auf verschiedene Stellen werden für einen ganzen Zahlenbereich verglichen; die Übungen runden einzelne Zahlen oder zählen die Zahlen zu einem Rundungsergebnis.')
    Z(lz, 'korrektur', 'begruenden', None, 2, LP,
      'Eine natürliche Zahl wird auf Hunderter gerundet. Um wie viel kann die gerundete Zahl höchstens von der ursprünglichen Zahl abweichen?',
      50, '100 : 2',
      [(49, '50 − 1', 'den Fall 4 950, der nach 5 000 aufrundet, übersehen'),
       (100, '100', 'die ganze Stufe 100 als größte Abweichung genommen'),
       (99, '100 − 1', 'die Zahl direkt unter der nächsten Stufe als Abweichung genommen')],
      'Beim Runden auf Hunderter liegt jede Zahl höchstens bis zur Mitte (50) von der gerundeten Zahl entfernt. 4 950 wird zu 5 000 aufgerundet, Abweichung 50. 4 949 wird zu 4 900 abgerundet, Abweichung 49. Größer als 50 geht nicht.',
      'Der größtmögliche Rundungsfehler wird über die Grenzfälle der Regel bestimmt; die Übungen runden einzelne Zahlen.')
    L(lz, 'korrektur', 'fehler', 'fehler_detektiv', 2, LP,
      'Jonas rundet 4 949 auf Hunderter. Zeile 1: Zum Runden auf Hunderter schaut man auf die Zehnerstelle. Zeile 2: Die Zehnerstelle ist 4, das ist kleiner als 5, also wird aufgerundet. Zeile 3: Aufgerundet ergibt 4 949 gerundet 5 000. In welcher Zeile steckt der erste Fehler, und wie lautet die richtig gerundete Zahl?',
      'Fehler in Zeile □, richtig gerundet: □', [2, 4900], ['2', '4900'],
      [(2, 5000, '5000', 'wie Jonas aufgerundet'),
       (2, 4950, '4950', 'auf Zehner statt auf Hunderter gerundet'),
       (2, 4940, '4940', 'auf Zehner abgerundet statt auf Hunderter gerundet'),
       (1, 1, '1', 'Zeile 1 für falsch gehalten, obwohl man auf die Zehnerstelle schaut')],
      'Zeile 1 stimmt. In Zeile 2: Eine Ziffer kleiner als 5 bedeutet abrunden. Die Zehnerstelle 4 gibt abrunden: 4 949 ≈ 4 900.',
      'Fehler-Detektiv beim Entscheidungsschritt der Rundungsregel (Aufrunden bei Ziffer < 5); die Übungen runden direkt.')
    A(lz, 'sicherung', 'begruenden', None, 2, LP,
      'Eine natürliche Zahl wird auf Zehntausender gerundet. Kann die gerundete Zahl größer als die ursprüngliche Zahl sein, kleiner als sie oder gleich groß? Welche Aussage stimmt?',
      ['Sie ist immer größer, denn gerundete Zahlen sind „voller“ als die ursprüngliche Zahl.',
       'Jeder der drei Fälle kommt vor, denn entscheidend sind die Stellen hinter der Zehntausenderstelle.',
       'Sie ist nie größer, denn beim Runden werden hinten Stellen einfach weggeschnitten.',
       'Sie ist nie gleich, denn eine gerundete Zahl ist stets eine andere Zahl als die ursprüngliche Zahl vor dem Runden.'], 1,
      {0: 'Wird abgerundet, ist die gerundete Zahl kleiner: 64 000 wird zu 60 000.',
       2: 'Wird aufgerundet, ist die gerundete Zahl größer: 66 000 wird zu 70 000.',
       3: 'Liegt die Zahl schon auf einem Zehntausender, bleibt sie gleich: 60 000 bleibt 60 000.'},
      'Beispiele: 64 000 wird zu 60 000 (kleiner), 66 000 wird zu 70 000 (größer), 60 000 bleibt 60 000 (gleich); ebenso bei kleinen Zahlen: 3 000 → 0, 6 000 → 10 000, 10 000 → 10 000. Ob auf- oder abgerundet wird, entscheidet die erste Stelle hinter der Zehntausenderstelle; gleich bleibt die Zahl nur, wenn alle Stellen dahinter 0 sind.',
      '„Immer, manchmal, nie“ mit Gegenbeispielen für alle drei Fälle; die Übungen runden eine Zahl.')
    A(lz, 'sicherung', 'begruenden', None, 3, LP,
      'Zwei natürliche Zahlen a und b mit a < b werden beide auf Hunderter gerundet. Welche Aussage über die gerundeten Zahlen stimmt?',
      ['Die gerundete Zahl von a ist nie größer als die von b und manchmal gleich, denn die Bereiche liegen in derselben Reihenfolge.',
       'Die gerundete Zahl von a ist stets kleiner als die von b, denn aus a < b folgt auch gerundet a < b.',
       'Die gerundete Zahl von a kann größer sein als die von b, denn eine kleinere Zahl kann beim Runden eine größere überholen.',
       'Die gerundeten Zahlen sind immer gleich, wenn a und b weniger als 100 auseinanderliegen, denn sie liegen dann im selben Bereich.'], 0,
      {1: 'Nahe beieinander liegende Zahlen werden oft gleich gerundet: 4 760 und 4 770 ergeben beide 4 800.',
       2: 'a kann b nicht überholen (aus 4 849 → 4 800 und 4 850 → 4 900 sieht man, dass die kleinere Zahl höchstens denselben Wert bekommt), und gleich ist möglich: 4 760 und 4 770 ergeben beide 4 800.',
       3: 'Auch nah beieinander können sie verschieden gerundet werden: 4 849 ergibt 4 800, 4 850 schon 4 900.'},
      'Beim Runden auf Hunderter gehört jede Zahl zu einem Bereich, zum Beispiel 4 750 bis 4 849 zu 4 800. Die Bereiche liegen in derselben Reihenfolge wie die Zahlen. Ist a < b, liegt a im selben oder in einem früheren Bereich als b, also ist gerundet a höchstens so groß wie gerundet b. Beispiel: 4 760 und 4 770 ergeben beide 4 800.',
      'Eine Eigenschaft des Rundens (Reihenfolge bleibt erhalten, Gleichheit ist möglich) wird begründet; die Übungen runden einzelne Zahlen.')
    # ---------------- runden_sinnvoll ----------------
    lz = 'runden_sinnvoll'
    L(lz, 'test', 'transfer', 'anwenden', 3, LP,
      'Ein Schlauch ist auf Zehner gerundet 30 m lang (die Länge ist eine ganze Zahl in Metern). Er wird in Stücke zu je 3 m zerschnitten; ein Rest, der kürzer als 3 m ist, wird nicht gezählt. Wie viele Stücke sind mindestens und höchstens möglich?',
      'mindestens □ Stücke, höchstens □ Stücke', [8, 11], ['(25 − 1) : 3', '(34 − 1) : 3'],
      [(1, 10, '30 : 3', 'mit der gerundeten Länge 30 m gerechnet'),
       (1, 9, '27 : 3', 'als kleinste Länge 27 m angesetzt'),
       (2, 10, '30 : 3', 'mit der gerundeten Länge 30 m gerechnet'),
       (2, 12, '36 : 3', 'als größte Länge 36 m angesetzt')],
      'Auf Zehner gerundet 30 m heißt: von 25 m bis 34 m. Bei 25 m gibt es 25 : 3 = 8 Stücke (Rest 1 m), bei 34 m gibt es 34 : 3 = 11 Stücke (Rest 1 m). Zwischen 8 und 11 Stücke sind möglich; 10 Stücke sind möglich, aber nicht sicher.',
      'Ein Rundungsbereich wird durch eine Zahl geteilt, wobei der Rest wegfällt; die Übungen runden Summen und Produkte.')
    L(lz, 'korrektur', 'transfer', 'anwenden', 2, LP,
      'Beide Aufgaben beruhen auf derselben Rechnung 1 000 : 36 = 27 Rest 28. Aufgabe A: Ein Verein hat 1 000 € und kauft Trikots zu je 36 €. Wie viele Trikots kann er höchstens kaufen? Aufgabe B: 1 000 Kinder bekommen je eine Flasche, die es nur in Kisten zu je 36 Stück gibt. Wie viele Kisten muss man mindestens kaufen?',
      'Aufgabe A: □ Trikots; Aufgabe B: □ Kisten', [27, 28], ['27', '28'],
      [(1, 28, '28', 'bei A aufgerundet, obwohl 28 Trikots 1 008 € kosten'),
       (2, 27, '27', 'bei B abgerundet; dann fehlen 28 Flaschen'),
       (1, 36, '36', 'den Preis eines Trikots als Anzahl angegeben'),
       (2, 36, '36', 'die Größe einer Kiste als Anzahl der Kisten angegeben')],
      '1 000 : 36 = 27 Rest 28. A: Man kann nur ganze Trikots kaufen; 27 Trikots kosten 972 €, 28 wären mit 1 008 € zu teuer, also bleibt es bei 27. B: 27 Kisten haben nur 972 Flaschen, für die übrigen 28 Kinder braucht man noch eine Kiste, also 28 Kisten.',
      'Dieselbe Rechnung führt je nach Sachzusammenhang zu Abrunden oder Aufrunden; die Übungen runden nach der Regel oder kennen nur eine der beiden Richtungen.')
    A(lz, 'korrektur', 'begruenden', None, 2, LP,
      'Ein Marathon hatte 22 817 Läufer. Eine Zeitung schreibt „rund 23 000 Läufer“, eine andere „rund 20 000 Läufer“. Welche Aussage stimmt?',
      ['Beide Angaben sind falsch, denn eine Läuferzahl wie 22 817 darf man nie runden.',
       'Beide sind richtig gerundet, denn jede Angabe ist auf ihre Stelle gerundet, die erste ist nur genauer.',
       'Nur die erste ist richtig, denn auf Zehntausender gerundet ergäbe 22 817 nicht 20 000, sondern 30 000.',
       'Nur die zweite ist richtig, denn auf Tausender gerundet ergäbe 22 817 nicht 23 000, sondern 22 000.'], 1,
      {0: 'Für einen Zeitungsbericht reicht eine ungefähre Angabe der Läuferzahl; dafür ist Runden sinnvoll.',
       2: 'Auf Zehntausender gerundet ergibt 22 817 die Zahl 20 000 (Tausenderstelle 2, also abrunden); auch die zweite Angabe ist richtig gerundet.',
       3: 'Auf Tausender gerundet ergibt 22 817 die Zahl 23 000 (Hunderterstelle 8, also aufrunden); auch die erste Angabe ist richtig gerundet.'},
      '22 817 auf Tausender: Hunderterstelle 8, also aufrunden: 23 000. Auf Zehntausender: Tausenderstelle 2, also abrunden: 20 000. Beide Angaben sind richtig gerundet, die erste weicht weniger ab.',
      'Zwei Rundungsstellen werden mit der Genauigkeit begründet verglichen; die Übungen runden nach Vorgabe.')
    A(lz, 'sicherung', 'begruenden', None, 3, LP,
      'Tom schätzt das Ergebnis einer Malaufgabe mit zwei natürlichen Zahlen; keine der beiden Zahlen endet auf 0. Er rundet beide Zahlen nach der Rundungsregel auf Zehner. Dabei wird eine Zahl aufgerundet und die andere abgerundet. Was lässt sich über Toms Schätzung sagen, ohne seine Zahlen zu kennen?',
      ['Das lässt sich nicht sagen, denn je nach Zahlen wiegt das Aufrunden oder das Abrunden mehr.',
       'Sie ist zu groß, denn beim Runden wird insgesamt etwas dazugerechnet und nicht weggenommen.',
       'Sie ist zu klein, denn beim Malnehmen wiegt das Abrunden schwerer als das Aufrunden.',
       'Sie ist genau richtig, denn Aufrunden und Abrunden gleichen sich beim Malnehmen aus.'], 0,
      {1: 'Toms Schätzung kann auch zu klein sein: 12 · 19 = 228, geschätzt 10 · 20 = 200.',
       2: 'Toms Schätzung kann auch zu groß sein: 18 · 11 = 198, geschätzt 20 · 10 = 200.',
       3: 'Auf- und Abrunden gleichen sich beim Malnehmen nicht immer aus: 12 · 19 = 228, aber 10 · 20 = 200.'},
      'Eine Zahl wird größer, die andere kleiner. Je nach Zahlen überwiegt das eine oder das andere, oder es gleicht sich genau aus: 12 · 19 = 228 wird zu 10 · 20 = 200 (zu klein), '
      '18 · 11 = 198 wird zu 20 · 10 = 200 (zu groß), und 12 · 25 = 300 wird zu 10 · 30 = 300 (genau gleich). Ohne Toms Zahlen lässt sich also nicht sagen, ob seine Schätzung zu groß, zu klein oder genau richtig ist.',
      'Die Übungen rechnen eine Schätzung aus; hier wird ohne Zahlen über die Richtung des Schätzfehlers entschieden, auch dass sie bei gemischtem Runden offen bleibt.')
    A(lz, 'sicherung', 'begruenden', None, 3, LP,
      'Klasse A meldet „rund 300 € gesammelt“ (auf Hunderter gerundet), Klasse B meldet „rund 280 € gesammelt“ (auf Zehner gerundet). Beide Beträge sind ganze Euro. Welche Aussage über die Beträge, die die Klassen wirklich gesammelt haben, stimmt?',
      ['Das lässt sich nicht sagen, denn A kann 250 € bis 349 € gesammelt haben, B 275 € bis 284 €.',
       'Klasse A hat sicher mehr gesammelt, denn eine auf Hunderter gerundete Zahl liegt nie unter einer auf Zehner gerundeten.',
       'Klasse B hat sicher mehr gesammelt, denn A kann in Wirklichkeit nicht mehr als 300 € gesammelt haben.',
       'Beide haben gleich viel gesammelt, denn beim Runden verschwinden die Unterschiede zwischen den Beträgen.'], 0,
      {1: '300 ist zwar größer als 280, aber die tatsächlichen Beträge können von den gerundeten Angaben abweichen: A kann auch nur 260 € haben, B 282 €.',
       2: 'Auf Hunderter gerundet 300 € heißt 250 € bis 349 €; A kann also auch mehr als 300 € haben, zum Beispiel 340 €.',
       3: 'Beim Runden verschwinden die Unterschiede nicht: A kann 250 € bis 349 € haben, B 275 € bis 284 €.'},
      '„Rund 300 €“ auf Hunderter heißt 250 € bis 349 €, „rund 280 €“ auf Zehner heißt 275 € bis 284 €. Die beiden Bereiche überschneiden sich: A kann mehr haben (340 € gegen 280 €) oder weniger (260 € gegen 282 €). '
      'Die gerundete Zahl 300 ist zwar größer als 280, aber sie ist gröber gerundet. Welche Klasse wirklich mehr gesammelt hat, lässt sich deshalb nicht sagen.',
      'Die Übungen bestimmen den Bereich einer einzelnen gerundeten Zahl; hier werden zwei verschieden genau gerundete Angaben verglichen, und die Entscheidung bleibt offen.')
    # ---------------- roemisch_schreiben ----------------
    lz = 'roemisch_schreiben'
    L(lz, 'test', 'rueckwaerts', None, 3, LP,
      'Lea schreibt eine Zahl zweimal römisch. Beim ersten Mal benutzt sie keine Paare zum Abziehen. Ein Zeichen darf dann beliebig oft hintereinander stehen, aber sie nimmt möglichst wenige Zeichen. Beim zweiten Mal schreibt sie nach den üblichen Regeln mit den Paaren zum Abziehen. Bei genau zwei Zahlen von 10 bis 99 braucht sie beim zweiten Mal genau 5 Zeichen weniger. Welche Zahlen sind es?',
      'kleinere Zahl □, größere Zahl □', [49, 94], ['49', '94'],
      [(1, 44, '44', 'nur auf die Vieren geachtet; 44 spart 4 Zeichen (XXXXIIII gegen XLIV)'),
       (1, 19, '19', 'nur die Ersparnis bei der 9 gesehen; 19 spart 3 Zeichen (XVIIII gegen XIX)'),
       (2, 99, '99', 'die Zahl mit den meisten Neunen genommen; 99 spart 6 Zeichen'),
       (2, 90, '90', 'gemeint, bei 90 spare man am meisten; LXXXX gegen XC spart nur 3 Zeichen')],
      'Zehner und Einer werden getrennt geschrieben. Gespart wird nur bei den Ziffern 4 und 9: Bei einer 4 spart Lea 2 Zeichen (IIII → IV, XXXX → XL), bei einer 9 spart sie 3 Zeichen (VIIII → IX, LXXXX → XC). '
      'Genau 5 Zeichen = 2 + 3: Eine Ziffer muss 4, die andere 9 sein. Das sind 49 (XXXXVIIII → XLIX) und 94 (LXXXXIIII → XCIV).',
      'Die Übungen schreiben Zahlen nach den üblichen Regeln; hier wird rückwärts aus der Ersparnis der Subtraktionsregel auf die Ziffern geschlossen.')
    A(lz, 'korrektur', 'darstellung', None, 2, LP,
      'Es gelten die Regeln: Ein Zeichen steht höchstens dreimal hintereinander. Ein kleineres Zeichen links von einem größeren wird abgezogen, aber nur I vor V oder X, X vor L oder C und C vor D oder M. Welche der vier römischen Zahlen ist nach diesen Regeln falsch geschrieben?',
      ['XLIV', 'CDXC', 'VC', 'MCMXC'], 2,
      {0: 'XLIV = 40 + 4 = 44 ist richtig geschrieben (XL und IV).',
       1: 'CDXC = 400 + 90 = 490 ist richtig geschrieben (CD und XC).',
       3: 'MCMXC = 1 000 + 900 + 90 = 1 990 ist richtig geschrieben (M, CM, XC).'},
      'V darf nicht vor C stehen, denn vor einem größeren Zeichen darf nur I, X oder C stehen, und V gehört nicht dazu. 95 schreibt man XCV. Die anderen drei Zahlen halten die Regeln ein.',
      'Regelgerechtheit statt Umwandlung; die Übungen schreiben eine Zahl um.')
    A(lz, 'korrektur', 'begruenden', None, 2, LP,
      'Ben behauptet: „Addiert man zu einer Zahl 1, so wird ihre römische Schreibweise (nach den üblichen Regeln) nie kürzer.“ Welche Aussage stimmt?',
      ['Ben irrt sich, denn III hat drei Zeichen, IV dagegen nur zwei.',
       'Ben hat recht, denn auch beim Schritt von IV zu V kommt ein Zeichen dazu.',
       'Die Schreibweise wird sogar jedes Mal länger, denn beim Schritt von VIII zu IX kommt ein Zeichen dazu.',
       'Sie wird länger, wenn die Zahl eine Ziffer mehr bekommt, denn beim Schritt von IX zu X kommt ein Zeichen dazu.'], 0,
      {1: 'Beim Schritt von IV (zwei Zeichen) zu V (ein Zeichen) wird die Schreibweise kürzer, es kommt kein Zeichen dazu.',
       2: 'VIII hat vier Zeichen, IX nur zwei: Die Schreibweise wird kürzer, nicht länger.',
       3: 'IX hat zwei Zeichen, X nur eines: Obwohl 10 eine Ziffer mehr hat als 9, wird die römische Schreibweise kürzer.'},
      'Beim Addieren von 1 wird die Schreibweise oft länger (XI → XII), aber nicht immer: Kommt ein Paar wie IV oder ein neues Zeichen wie V oder X ins Spiel, kann sie kürzer werden. '
      'Zum Beispiel: III hat drei Zeichen, IV nur zwei; ebenso IV → V und XIV → XV. Ben irrt sich.',
      'Die Übungen schreiben einzelne Zahlen; hier wird eine allgemeine Behauptung über das Schreiben nach den Regeln geprüft; jede Möglichkeit führt ein Beispiel an, nur das der richtigen stimmt.')
    Z(lz, 'sicherung', 'transfer', None, 2, LP,
      'Es gelten die üblichen Regeln für römische Zahlen. Es gibt die Zeichen I, V, X, L, C, D und M. M = 1 000 ist das größte Zeichen. Die Zeichen stehen der Größe nach. Nur bei den Paaren zum Abziehen (IV, IX, XL, XC, CD, CM) steht ein kleineres Zeichen vorn. I, X, C und M stehen höchstens dreimal hintereinander. V, L und D stehen höchstens einmal. Welches ist die größte Zahl, die man so schreiben kann?',
      3999, '3000 + 900 + 90 + 9',
      [(3000, '1000 + 1000 + 1000', 'nur die drei M gezählt und die Hunderter, Zehner und Einer vergessen'),
       (3888, '3000 + 800 + 80 + 8', 'die längste Schreibweise MMMDCCCLXXXVIII mit der größten Zahl verwechselt'),
       (4999, '4000 + 900 + 90 + 9', 'vier M zugelassen, obwohl ein Zeichen höchstens dreimal hintereinander stehen darf'),
       (3333, '3000 + 300 + 30 + 3', 'überall dreimal dasselbe Zeichen genommen')],
      'Für Tausender gibt es kein größeres Zeichen als M, und M darf höchstens dreimal stehen: mehr als 3 000 Tausender-Anteil geht nicht. Danach nimmt man die größten Hunderter, Zehner und Einer: CM = 900, XC = 90, IX = 9. '
      'Die größte Zahl ist MMMCMXCIX = 3 999; schon 4 000 bräuchte vier M.',
      'Die Übungen schreiben einzelne Zahlen; hier wird aus den Regeln selbst erschlossen, wo die römische Schrift an ihre Grenze kommt.')
    Z(lz, 'sicherung', 'parameter', None, 3, LP,
      'Römische Zahlen werden nach den üblichen Regeln geschrieben: Ein Zeichen steht höchstens dreimal hintereinander, und ein kleineres Zeichen vor einem größeren wird abgezogen, aber nur I vor V oder X und X vor L oder C (zum Beispiel 4 = IV, 9 = IX, 19 = XIX). Wie heißt die kleinste natürliche Zahl, deren römische Schreibweise aus genau sechs Zeichen besteht?',
      28, '28',
      [(18, '18', 'XVIII für sechsstellig gehalten; es sind nur fünf Zeichen'),
       (38, '38', 'XXXVIII genommen; das hat schon sieben Zeichen, und XXVIII ist kleiner'),
       (23, '23', 'XXIII für sechsstellig gehalten; es sind nur fünf Zeichen')],
      'Bis 17 hat keine Zahl mehr als vier Zeichen (VIII, XIII, XVII). 18 = XVIII hat fünf, 23 = XXIII und 27 = XXVII haben fünf. 28 = XXVIII hat genau sechs Zeichen, und keine kleinere Zahl hat sechs.',
      'Die Zeichenzahl wird über viele Zahlen hinweg gesucht; die Übungen schreiben eine einzelne Zahl.')

    # ---------------- dualsystem ----------------
    lz = 'dualsystem'
    L(lz, 'test', 'rueckwaerts', None, 3, LP,
      'Lisa schreibt eine Zweierzahl mit genau fünf Ziffern auf (vorn darf auch eine 0 stehen). Darunter schreibt sie die Zweierzahl, die entsteht, wenn man jede 0 durch eine 1 und jede 1 durch eine 0 ersetzt. Als gewöhnliche Zahlen unterscheiden sich die Werte der beiden Zweierzahlen um 7. Welche Werte haben die beiden Zahlen?',
      'größere Zahl □, kleinere Zahl □', [19, 12], ['(31 + 7) : 2', '(31 − 7) : 2'],
      [(1, 31, '31', 'die Summe beider Zahlen für die größere Zahl gehalten'),
       (1, 35, '(63 + 7) : 2', 'mit sechs statt fünf Stellen gerechnet (Summe 63)'),
       (2, 24, '31 − 7', 'den Unterschied von der Summe abgezogen, ohne zu halbieren'),
       (2, 28, '(63 − 7) : 2', 'mit sechs statt fünf Stellen gerechnet (Summe 63)')],
      'An jeder der fünf Stellen steht in genau einer der beiden Zahlen eine 1. Zusammen sind die beiden Zahlen also 16 + 8 + 4 + 2 + 1 = 31 wert, ganz gleich, welche Zahl Lisa aufgeschrieben hat. '
      'Summe 31 und Unterschied 7: Die größere ist (31 + 7) : 2 = 19, die kleinere (31 − 7) : 2 = 12. Probe: 19 = 10011, 12 = 01100.',
      'Die Übungen rechnen einzelne Zweierzahlen um; hier muss man erkennen, dass eine Zahl und ihre „Gegenzahl“ zusammen immer 11111 ergeben, und daraus rückwärts schließen.')
    A(lz, 'korrektur', 'begruenden', None, 2, LP,
      'Welche Aussage über die Zweierzahlen 0111 und 111 stimmt?',
      ['0111 ist größer, denn eine Null vorn verdoppelt den Wert der Zahl.',
       '0111 und 111 haben denselben Wert, denn eine Null vorn ändert nichts.',
       '0111 ist kleiner, denn eine Null vorn macht die Zahl nicht gleich groß, sondern kleiner.',
       'Man kann 0111 gar nicht bewerten, denn eine Zweierzahl darf nicht mit einer 0 beginnen.'], 1,
      {0: 'Eine Null vorn trägt 0 · 8 = 0 bei und verdoppelt nichts; 0111 hat den Wert 7.',
       2: 'Die Null vorn steht an der Stelle mit dem Wert 8 und zählt 0 · 8 = 0; sie ändert nichts.',
       3: 'Eine Null vorn ist erlaubt und liefert 0 · 8 = 0; 0111 hat wie 111 den Wert 7.'},
      '0111 = 0 · 8 + 1 · 4 + 1 · 2 + 1 · 1 = 7 und 111 = 4 + 2 + 1 = 7. Eine führende Null liefert 0 und ändert den Wert nicht, wie bei gewöhnlichen Zahlen 007 = 7.',
      'Führende Nullen bei Zweierzahlen; die Übungen wandeln Zahl für Zahl um.')
    A(lz, 'korrektur', 'begruenden', None, 2, LP,
      'Die Zweierzahl A enthält mehr Einsen als die Zweierzahl B (beide beginnen mit 1). Was folgt daraus für ihre Werte?',
      ['Nichts Sicheres, denn aus der Anzahl der Einsen allein folgt nicht, welche der beiden Zahlen größer ist.',
       'A ist größer, denn jede Eins ist gleich viel wert, ganz egal, an welcher Stelle sie steht.',
       'A ist nur dann größer, wenn A auch mehr Stellen hat als B, denn bei gleich vielen Stellen zählen die Einsen nicht.',
       'B ist größer, denn wer mit weniger Einsen auskommt, braucht dafür mehr Stellen und ist deshalb größer.'], 0,
      {1: 'Es kommt darauf an, wo die Einsen stehen: 111 = 7 hat drei Einsen, 1000 = 8 nur eine und ist trotzdem größer.',
       2: 'Auch bei gleich vielen Stellen kann A größer sein: 11 = 3 hat mehr Einsen als 10 = 2 und ist größer.',
       3: 'Weniger Einsen bedeuten nicht mehr Stellen: 10 hat weniger Einsen als 11 und ist kleiner.'},
      'Welche Zahl größer ist, hängt davon ab, an welchen Stellen die Einsen stehen; aus ihrer Anzahl allein folgt es nicht. 111 = 4 + 2 + 1 = 7 hat drei Einsen, 1000 = 8 nur eine; trotzdem ist 1000 größer. 11 = 3 hat mehr Einsen als 10 = 2 und ist größer. '
      'Aus der Zahl der Einsen allein folgt also nichts über die Größe.',
      'Die Übungen vergleichen zwei gegebene Zweierzahlen durch Umrechnen; hier wird allgemein entschieden, ob die Zahl der Einsen etwas über die Größe sagt.')
    Z(lz, 'sicherung', 'transfer', None, 3, LP,
      'Ein Zähler hat fünf Lampen für die Stellenwerte 16, 8, 4, 2 und 1; eine leuchtende Lampe bedeutet 1, eine dunkle 0. Die Lampe für den Stellenwert 4 ist kaputt und bleibt immer dunkel. Wie viele der natürlichen Zahlen von 0 bis 31 kann der Zähler trotzdem richtig anzeigen?',
      16, '2 · 2 · 2 · 2',
      [(31, '32 − 1', 'nur die Zahl 4 selbst für verloren gehalten'),
       (28, '32 − 4', 'nur die Zahlen 4, 5, 6 und 7 für verloren gehalten'),
       (8, '32 : 4', 'durch den Wert der kaputten Lampe geteilt'),
       (27, '31 − 4', 'von der größten Zahl den Wert der kaputten Lampe abgezogen')],
      'Jede Zahl von 0 bis 31 hat genau eine Schreibweise mit fünf Lampen. Richtig anzeigen kann der Zähler nur die Zahlen, bei denen die Lampe für 4 dunkel ist. Für die vier übrigen Lampen gibt es je zwei Möglichkeiten: 2 · 2 · 2 · 2 = 16 Zahlen. '
      'Das ist genau die Hälfte: Zu jeder Zahl ohne die 4 gehört eine Zahl, die 4 mehr ist und die Lampe braucht (0 und 4, 1 und 5, …, 27 und 31).',
      'Die Übungen lesen eine Lampenreihe ab; hier wird überlegt, welche Zahlen eine bestimmte Stelle brauchen, und dass das genau die Hälfte ist.')
    L(lz, 'sicherung', 'darstellung', None, 2, LP,
      'Eine natürliche Zahl hat im Zweiersystem genau zehn Ziffern (die erste ist eine 1). Wie viele Ziffern kann sie als gewöhnliche Zahl geschrieben mindestens und wie viele höchstens haben?',
      'mindestens □ Ziffern, höchstens □ Ziffern', [3, 4], ['3', '4'],
      [(1, 4, '4', 'nur an die größte zehnstellige Zweierzahl 1111111111 = 1 023 gedacht'),
       (1, 512, '512', 'die kleinste Zahl selbst statt ihrer Ziffernzahl angegeben'),
       (2, 3, '3', 'nur an die kleinste zehnstellige Zweierzahl 1000000000 = 512 gedacht'),
       (2, 10, '10', 'gemeint, die Zahl habe als Zweierzahl und als gewöhnliche Zahl gleich viele Ziffern')],
      'Die kleinste Zweierzahl mit zehn Ziffern ist 1000000000; ihre 1 steht an der Stelle mit dem Wert 512 (1, 2, 4, …, 256, 512). Die größte ist 1111111111 = 1 023, eins weniger als 1 024. '
      'Alle Zahlen von 512 bis 1 023 haben im Zweiersystem zehn Ziffern. Als gewöhnliche Zahlen haben sie 3 Ziffern (512 bis 999) oder 4 Ziffern (1 000 bis 1 023).',
      'Die Übungen bestimmen die Stellenzahl einer einzelnen Zahl; hier wird eine Stellenzahl im Zweiersystem über den Wertebereich in eine Stellenzahl im Zehnersystem übersetzt.')
