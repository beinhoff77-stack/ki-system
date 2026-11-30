# Korrektur nach der Gegenprüfung (Urteil 1248) – Einheit 20 `gleichungen.bruch`

Geändert sind nur Erklärtexte und Formulierungen. Sollwerte, Antwortformen, Pools und Typen bleiben gleich, das hat das Bauskript bestätigt. Andere Einheiten und Vorrat sind byte-gleich.

## Befund → geschlossen wie

| Befund | geschlossen wie |
|---|---|
| 034: Der erste Satz behauptete, bei den genannten Schritten falle eine Einschränkung weg | Jetzt heißt es: Bei diesen Schritten **kann** eine Zahl, die in der Ausgangsgleichung ausgeschlossen ist, in der umgeformten Gleichung erlaubt sein. Darum prüft man jede errechnete Zahl an der Ausgangsgleichung. In der Fehlrückmeldung ist „Nennernullstellen“ ersetzt durch „Zahlen, bei denen ein Nenner der Ausgangsgleichung 0 wird“. |
| 028: Die Aussage über gleiche Zähler war zu weit | Sie gilt jetzt nur noch für „denselben Zähler ungleich 0“. |
| 029: Erklärung zum Verlust einer Lösung beim Kehrwertbilden war ungenau | Jetzt heißt es: Eine Lösung geht nur dann verloren, wenn an einer erlaubten Lösung beide Seiten 0 sind; hier kann keine Seite 0 werden. Im Aufgabentext ist „Kehrwert“ bei der ersten Verwendung erklärt: „sie vertauscht Zähler und Nenner“. |
| 024: Wortschatz | Im Lösungsweg steht statt „Über Kreuz“ jetzt „Beide Seiten mit x(x − 3) malnehmen“. Im Text heißt die Frage jetzt „größer als welche Zahl muss x … sein“, die Lücke heißt weiter „x > □“. Sollantwort [2; 3; 9] und Antwortform bleiben, die Gegenrechnung ist grün. |
| 025: „Lösungsmenge“ war nicht erklärt | Bei der ersten Verwendung steht jetzt „(die Menge aller Zahlen, die die Gleichung erfüllen)“. |
| 038: „additives oder multiplikatives Modell“ führt die Karte nicht ein | Der Satz lautet jetzt: Beim Alter bleibt der Unterschied gleich, beim Rezept das Verhältnis. |
| „Bruchzahl“ | In 022, 025, 027, 028, 033 und 034 steht jetzt „Bruchzahl (auch negativ, ganz oder 0)“ (in 028: „auch negativ oder ganz“, weil a ≠ 0). Die Nennerbedingung steht jeweils gesondert dabei: „…, für die kein Nenner 0 wird“. Damit sind alle sechs eindeutig. 032 und 036 sind wie vorgegeben unverändert. Sie bleiben eindeutig, weil die Grenzen dort über die Nenner bestimmt werden; die Erklärung zu „Bruchzahl“ fehlt dort aber. |

## Prüfläufe

- `bauen.py` endet mit OK.
- `gegenrechnung.py` meldet 0 Abweichungen.
- `tools/vtest_pruefen.py --runde 1b` meldet „OK – keine Fehler“.
- `pruefen-aufgabentexte.py vtest-1b/gleichungen.bruch.json` meldet 20 geprüft, 0 auffällig.
