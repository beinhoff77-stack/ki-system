# Fremdcode für die Latein-App · Auswertung zu 1850

Stand 14.12.2026. Claude hat drei Werkzeuge erprobt. Die Werte sind seine Messungen an den Formen aus e10ae25. Seine Skripte t3.mjs und t5.mjs liegen laut Nachricht bei ihm. Hier keine erneute Ausführung oder Aufnahme von Fremdcode.

| Werkzeug | Reichweite des Tests | Entscheidung für die weitere Arbeit |
|---|---|---|
| whitakers-words 0.1.2 | 2.111 von 2.115 Formzeilen erkannt. Bei 945 von 946 Substantivzeilen Kasus und Zahl bestätigt. | Als Zusatzprüfung für Analyse geeignet. Keine Bestätigung der Vokallängen. Der strittige Vokativ von gladius bleibt ausgeschlossen. Die vier Verbindungen mit cum sind bereits separat belegt. |
| @fpw/en-wiktionary-la-modules 0.3.2 | 1.152 von 1.156 getesteten Formen stimmen einschließlich Längen überein. Vier Abweichungen laut Claude wegen Eigennamenbehandlung von Rōmānus. | Für die verbleibenden Klassen erst geprüfte Genitive und Verbstämme zuordnen. Rōmānus mit passender Vorlage nachtesten. Aus vorgegebenen Stammvokalen lässt sich kein unabhängiger Beleg ihrer Länge ableiten. |
| ts-fsrs 5.4.2 | Im getesteten Verlauf größere Abstände als bei unserer Wiederholungsleiter. Kein Nachweis der Eignung für unsere Kinder. | Vorläufig eigene Wiederholungsleiter beibehalten, weil sie Belege je Aufgabenart und die Trennung von „gekonnt“ und „fällig“ berücksichtigt. Neue Messung bei Hinweisen auf Überlastung oder zu hohe Vergessensrate. |

## Eigene Kontrolle des Umfangs
2.115 = 1.152 gemeldete Übereinstimmungen + 4 offene Testfälle + 959 nicht getestete Zeilen. Die beiden Formtests betreffen zum Teil dieselben Zeilen. Sie lassen sich nicht addieren. Die offene Gruppe nicht pauschal über Klassenbezeichnungen auswählen. Erst aus dem Testskript die konkret einbezogenen Zeilen bestimmen und gegen die Quelldatei abgleichen.

## Weitere Kandidaten
LibreLingo, Lute v3, cqb13/Learning-Latin, Alatius latin-macronizer und CLTK sind Hinweise aus 1850, keine bestätigten Bestandteile. Collatinus wurde im Projekt bereits separat zum Vergleich genutzt, siehe [Pilot 03](../pilot03/Stand.md).
