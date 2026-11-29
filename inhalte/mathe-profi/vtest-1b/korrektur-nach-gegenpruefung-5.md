# Korrektur nach der Gegenprüfung (Urteil 1243) – Einheit 20 `gleichungen.bruch`

Geändert sind nur Erklärtexte (Feld `w`). Sollwerte, Optionen, Fehlbilder, Pools und Etiketten bleiben, wie sie sind. Die anderen Einheiten und der Vorrat sind byte-gleich.

| Befund | geschlossen wie |
|---|---|
| 034: Der erste Satz der Erklärung („Eine Scheinlösung kann nur entstehen, wenn …“) war als allgemeine Aussage falsch. Gegenbeispiel: Wer 1/x = 1 mit (x − 2) malnimmt, lässt D unverändert, und trotzdem erfüllt 2 die neue Gleichung. Falsch war damit auch, dass die Prüfung gegen D als Probe genügt. | Der neue Satz sagt: Bei den angebotenen Schritten (Malnehmen mit einem Term, der 0 werden kann; Kürzen durch einen Term mit x) verbietet die umgeformte Gleichung eine ursprünglich ausgeschlossene Zahl nicht mehr. Diese Zahl kann dann als zusätzlicher Kandidat auftreten, muss es aber nicht (Beispiel 1/x = 1). Ob ein Kandidat wirklich eine Lösung ist, prüft man an der Ausgangsgleichung. |
| Weitere Aussagen der Art „nur wenn“ / „genügt“ in der Einheit | 026: Am Ende wird jeder Kandidat an der Ausgangsgleichung geprüft, nicht mehr nur gegen D. 031: Statt „Über Kreuz darf man nur multiplizieren, wenn …“ steht „Direkt über Kreuz multiplizieren kann man, wenn …“. 036: Statt „Gleichwertig für jedes c ist nur …“ steht „Von den angebotenen Ergänzungen ergibt nur … für jedes c dieselbe Lösungsmenge“. Alle anderen Fundstellen von „nur“, „nie“, „immer“ und „reicht“ habe ich durchgesehen; es sind konkrete Aussagen über die jeweilige Gleichung oder bewusst falsche Ablenker, sie bleiben. |

Prüfläufe:
- `bauen.py` endet mit OK.
- `gegenrechnung.py` meldet 0 Abweichungen.
- `tools/vtest_pruefen.py --runde 1b` meldet „OK – keine Fehler“.
