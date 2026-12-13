# Baustein-Übersetzung: Versuch an 12 Sätzen

Stand 13.12.2026. Daten: `bausteine.json`. Skripte: `skripte/bausteine_daten.py` (Phase 1), `skripte/bausteine_phase2.py` (Phase 2), `skripte/bausteine_pruefung.py` (Prüfung), `skripte/bausteine_bericht.py` (diese Datei). Alles ohne Sprachmodell gerechnet.

**Kennzeichnung:** *gezählt* = vom Skript gegen die 240 Testantworten gezählt; *Urteil* = meine Bewertung; *Annahme* = nicht aus den Daten.

## 1. Was wurde gemacht

- 12 der 30 Versuchssätze (je 4 pro Stufe): S1-01, S1-04, S1-05, S1-09, S2-01, S2-02, S2-06, S2-08, S3-01, S3-03, S3-08, S3-09. Ausgewählt nach Abwechslung der Konstruktionen (Dativ, Präpositionalgruppe, Person/Numerus; Passiv, AcI, Perfekt-Passiv, Nebensatz mit postquam; Ablativus absolutus + Finalsatz, Irrealis, nē-Satz, AcI Futur). S1-02 und S2-04 ließ ich aus, weil ich ihre Testantworten vorher gesehen hatte.
- **Wie das Kind arbeitet:** Es sieht den lateinischen Satz und eine Ablage mit deutschen Bausteinen (Wörter oder kurze Wortgruppen), die richtigen und die Störbausteine gemischt. Es setzt daraus die Übersetzung zusammen. Jeder Baustein gehört zum lateinischen Wort, das er wiedergibt (Rolle). Die App prüft: Sind alle gewählten Bausteine richtig? Sind alle nötigen Rollen da? Steht die Reihenfolge unter den erlaubten? Kein Sprachmodell, nur ein Vergleich.
- **Prüfung an den Testantworten:** Jede der 240 Antworten wird (Skript) in Bausteine zerlegt, so wie ein Kind sie anklicken müsste. Geht das nicht, ist die Antwort mit diesen Bausteinen **nicht baubar**. Geht es, ist sie baubar und wird nach der Regel bewertet. Bei den Tippfehler-Antworten (r3) wird der Tippfehler gedanklich entfernt, weil man Bausteine nicht falsch tippen kann.
- **Zwei Phasen, damit man den Schönfärbungs-Effekt sieht:**
  - **Phase 1:** Bausteinsätze rein nach Regeln (Richtiges aus der Vorlage von Helfer A; Störbausteine aus drei Regeln: andere Kasus-/Zahl-/Zeitform des deutschen Wortes, Verwechslungspartner aus `analyse_verwechslung.json` bis zur Lektion des Satzes, das Wort „nicht“). Gebaut **bevor** ich die falschen Antworten dieser 12 Sätze gelesen habe. Einschränkung: Ich hatte vorher eine Liste der häufigsten Fehlerbeschreibungen aller 240 Antworten gesehen (Texte wie „Tempus: Präteritum statt Präsens“), nicht die Antworten selbst. Ganz blind ist Phase 1 also nicht.
  - **Phase 2:** Nachbesserung, nachdem ich gesehen habe, welche falschen Antworten nicht baubar waren. **Optimistisch**, weil auf den Test zugeschnitten; sie zeigt, was mit Aufwand höchstens erreichbar ist, nicht, was ein Autor vorab trifft.

## 2. Ergebnis in Zahlen (gezählt)

**Falsche Antworten (je 4 pro Satz, 48):** Ist der Fehler mit den Bausteinen machbar und erkennt ihn die App?

| | Phase 1 (regelhaft) | Phase 2 (nachgebessert, optimistisch) |
|---|---|---|
| Fehler machbar und erkannt | 15 von 48 (31 %) | 48 von 48 |
| Fehler nicht machbar (Baustein fehlt) | 33 | 0 |
| Fehler machbar, aber durchgewinkt | 0 | 0 |

Je Fehlertyp des Tests (f1 Kasus/Rollen, f2 Zeit/Zahl/Person, f3 Vokabel/Konstruktion, f4 kleiner Unterschied):

| Typ | Phase 1 erkannt (von 12) | Phase 2 erkannt (von 12) |
|---|---|---|
| f1 | 2 | 12 |
| f2 | 6 | 12 |
| f3 | 1 | 12 |
| f4 | 6 | 12 |

Je Stufe:

| Stufe | Phase 1 erkannt (von 16) | Phase 2 erkannt (von 16) |
|---|---|---|
| 1 | 7 | 16 |
| 2 | 4 | 16 |
| 3 | 4 | 16 |

**Richtige Antworten (je 4 pro Satz, 48):** Kann das Kind die richtige Formulierung mit den Bausteinen bauen?

| | Phase 1 | Phase 2 |
|---|---|---|
| baubar und angenommen | 20 von 48 | 26 von 48 |
| nicht baubar | 28 | 22 |

Je Art der richtigen Antwort (r1 wortnah, r2 frei, r3 mit Tippfehlern, r4 umständlich):

| Art | Phase 1 baubar (von 12) | Phase 2 baubar (von 12) |
|---|---|---|
| r1 | 10 | 12 |
| r2 | 0 | 1 |
| r3 | 9 | 12 |
| r4 | 1 | 1 |

Je Stufe: Stufe 1: Phase 1 9/16, Phase 2 10/16; Stufe 2: Phase 1 6/16, Phase 2 8/16; Stufe 3: Phase 1 5/16, Phase 2 8/16.

**Die 22 Antworten, die auch nach der Nachbesserung nicht baubar sind** (Urteil): 13 wegen Wortwahl/Füllwörtern (mit Zusatzbausteinen lösbar, aber jede Zusatzvariante macht die Ablage größer) und 9 wegen Umbau des Satzes (Aktiv statt Passiv, Nebensatz statt Hauptsatz, andere Zeitform, Inversion). Alle 22 sind r2 (frei) oder r4 (umständlich); nur je eine r2 und eine r4 ist baubar. **Die Ausdrucksfreiheit ist also genau dort eingeschränkt, wo das Kind frei formuliert.**

## 3. Die Fehler im Einzelnen (gezählt)

Spalten: Soll-Fehlerart = Beschriftung der Testantwort; Phase 1/2 = Ergebnis (abgelehnt = Fehler erkannt, nicht_baubar = Fehler mit den Bausteinen nicht machbar); Code = Fehlerart laut Störbaustein; Quelle = woher der tragende Störbaustein stammt (auto = Regel/Bestandsdaten, regel = Regel hätte es erzeugen müssen, hand = nur von Hand).

| Satz | St. | Typ | Soll-Fehlerart | Phase 1 | Phase 2 | Code | Störbaustein(e) | Quelle |
|---|---|---|---|---|---|---|---|---|
| S1-01 | 1 | f1 | Subjekt und Dativobjekt vertauscht | abgelehnt | abgelehnt | K | der Sklave, der Herrin | auto:K |
| S1-01 | 1 | f2 | Tempus: Praeteritum statt Praesens | abgelehnt | abgelehnt | T | gab | auto:T |
| S1-01 | 1 | f3 | Vokabel falsch: vinum = Wasser | nicht_baubar | abgelehnt | V | Wasser | hand:Sachfeld Getraenk |
| S1-01 | 1 | f4 | Dativ dem/den: Plural statt Singular | abgelehnt | abgelehnt | K | den Sklaven | auto:K |
| S1-04 | 1 | f1 | Subjekt und Ablativ vertauscht | nicht_baubar | abgelehnt | K,N | der Herr, eilt, mit den Sklaven | auto:T; hand:Rollentausch (Nominativ des anderen Nomens); hand:Rollentausch (Praeposition + anderes Nomen) |
| S1-04 | 1 | f2 | Numerus: Singular statt Plural | abgelehnt | abgelehnt | N | der Sklave, eilt | auto:N; auto:T |
| S1-04 | 1 | f3 | Vokabel falsch: forum = Theater | nicht_baubar | abgelehnt | V | zum Theater | hand:Sachfeld Orte |
| S1-04 | 1 | f4 | cum als ohne | nicht_baubar | abgelehnt | U | ohne den Herrn | hand:Gegenbegriff cum/sine |
| S1-05 | 1 | f1 | Kasus: in tabernam als Genitiv | nicht_baubar | abgelehnt | K | durch die Tür des Ladens | hand:Genitivfalle |
| S1-05 | 1 | f2 | Tempus: Praeteritum statt Praesens | nicht_baubar | abgelehnt | T | lief | regel:Zeitform fuer ALLE richtigen Varianten (laeuft |
| S1-05 | 1 | f3 | Vokabel: porta/portus verwechselt | nicht_baubar | abgelehnt | V | durch den Hafen | hand:Formaehnlichkeit porta/portus (portus erst L38 |
| S1-05 | 1 | f4 | Singular/Plural: portam als Plural | abgelehnt | abgelehnt | N | durch die Türen | auto:N |
| S1-09 | 1 | f1 | Subjekt/Objekt (nos/te) vertauscht | abgelehnt | abgelehnt | K,P | du, hörst, uns | auto:K; auto:T |
| S1-09 | 1 | f2 | Person: 1. Sg statt 1. Pl | nicht_baubar | abgelehnt | P | ich, höre | auto:T; regel:alle Personen der Verbform (Phase 1 hatte nur  |
| S1-09 | 1 | f3 | Vokabel: audire/videre | nicht_baubar | abgelehnt | V | sehen | hand:Sinnesverb audire/videre |
| S1-09 | 1 | f4 | dich/euch | abgelehnt | abgelehnt | K | euch | auto:K |
| S2-01 | 2 | f1 | Subjekt/Objekt vertauscht, Passiv nicht erkannt | nicht_baubar | abgelehnt | K,T | der Konsul, hört, die Rede vieler Bürger | hand:Diathese; hand:Rollentausch; hand:Rollentausch Aktiv/Passiv |
| S2-01 | 2 | f2 | Tempus: Praeteritum statt Praesens | abgelehnt | abgelehnt | T | wurde | auto:T |
| S2-01 | 2 | f3 | Vokabel: audire/laudare | nicht_baubar | abgelehnt | V | gelobt | hand:Verwechslung laudare/audire |
| S2-01 | 2 | f4 | Numerus: multis als Singular | nicht_baubar | abgelehnt | N | von einem Bürger | regel:Numerus-Gegenstueck fuer ALLE Tiles |
| S2-02 | 2 | f1 | Subjekt/Dativ vertauscht | nicht_baubar | abgelehnt | K | die Tore der Stadt, den Feinden | auto:K; hand:Rollentausch |
| S2-02 | 2 | f2 | Zeitverhaeltnis: Vorzeitigkeit statt Gleichzeitigkeit | nicht_baubar | abgelehnt | T | genähert haben | hand:Zeitverhaeltnis AcI |
| S2-02 | 2 | f3 | AcI nicht erkannt | nicht_baubar | abgelehnt | U | und sie | hand:AcI nicht erkannt |
| S2-02 | 2 | f4 | Plural/Singular: portas | abgelehnt | abgelehnt | N | dem Tor der Stadt | auto:N |
| S2-06 | 2 | f1 | Subjekt/Agens vertauscht | nicht_baubar | abgelehnt | K,N | die Feinde, wurden, von der Stadt | auto:T; hand:Rollentausch |
| S2-06 | 2 | f2 | Tempus: Praesens statt Perfekt/Praeteritum | abgelehnt | abgelehnt | T | wird, verzweifeln | auto:T |
| S2-06 | 2 | f3 | Vokabel: desperare/parare | nicht_baubar | abgelehnt | V | bereiteten sich, vor | hand:Verwechslung desperare/parare |
| S2-06 | 2 | f4 | nicht weggelassen | abgelehnt | abgelehnt | W | fehlt: nicht | Reihenfolge/Rolle (kein Störbaustein nötig) |
| S2-08 | 2 | f1 | Subjekt/Objekt vertauscht | nicht_baubar | abgelehnt | K | der Sieg, dem Boten | hand:Rollentausch |
| S2-08 | 2 | f2 | Tempus: Praesens im Hauptsatz | nicht_baubar | abgelehnt | T | laufen | regel:Zeitform fuer ALLE richtigen Varianten |
| S2-08 | 2 | f3 | Vokabel: victoria/vita | nicht_baubar | abgelehnt | V | über das Leben | hand:Verwechslung victoria/vita |
| S2-08 | 2 | f4 | Numerus: Singular statt Plural | nicht_baubar | abgelehnt | N | lief, der Bürger | auto:N; regel:Zahl-Gegenstueck fuer ALLE richtigen Varianten |
| S3-01 | 3 | f1 | Subjekt und Agens vertauscht | nicht_baubar | abgelehnt | K | der Senat, vom Feldherrn | hand:Rollentausch |
| S3-01 | 3 | f2 | Numerus: Plural statt Singular | nicht_baubar | abgelehnt | N | kehrten, die Feldherren | auto:N; auto:T |
| S3-01 | 3 | f3 | Abl. abs. nicht erkannt | nicht_baubar | abgelehnt | U | mit den besiegten Feinden | hand:Abl. abs. nicht erkannt |
| S3-01 | 3 | f4 | ad/ex: in die/aus der Stadt | nicht_baubar | abgelehnt | U | aus der Stadt | hand:Richtung ad/ex |
| S3-03 | 3 | f1 | Subjekt vertauscht | nicht_baubar | abgelehnt | N | angekommen wären, hätte | regel:Person/Zahl fuer ALLE richtigen Varianten |
| S3-03 | 3 | f2 | Zeitstufe: Irrealis der Gegenwart statt Vergangenheit | nicht_baubar | abgelehnt | T | ankäme, könnten | hand:Irrealis Gegenwart statt Vergangenheit; regel:Modus/Zeit fuer ALLE richtigen Varianten |
| S3-03 | 3 | f3 | Konjunktiv woertlich als Indikativ | nicht_baubar | abgelehnt | T | ankam, konnten | hand:Konjunktiv als Indikativ; regel:Modus/Zeit fuer ALLE richtigen Varianten |
| S3-03 | 3 | f4 | spaet/frueh | nicht_baubar | abgelehnt | V | so früh | hand:Gegenbegriff spaet/frueh |
| S3-08 | 3 | f1 | Subjekt/Objekt vertauscht | nicht_baubar | abgelehnt | N | erobern würde | regel:Zahl-Gegenstueck fuer ALLE richtigen Varianten |
| S3-08 | 3 | f2 | Tempus: Praesens statt Praeteritum | abgelehnt | abgelehnt | T | befiehlt | auto:T |
| S3-08 | 3 | f3 | ne nach timere als 'dass nicht' | abgelehnt | abgelehnt | NEG | nicht | auto:NEG |
| S3-08 | 3 | f4 | vor/nach | nicht_baubar | abgelehnt | U | nach Tagesanbruch | hand:Gegenbegriff ante/post |
| S3-09 | 3 | f1 | Subjekt/Ziel vertauscht | nicht_baubar | abgelehnt | K,N | das Lager, zu den Feinden, kommen würde | hand:Rollentausch; regel:Zahl-Gegenstueck fuer ALLE richtigen Varianten |
| S3-09 | 3 | f2 | Tempus: Praesens statt Imperfekt | abgelehnt | abgelehnt | T | will | auto:T |
| S3-09 | 3 | f3 | Part. Futur im AcI nicht erkannt (Vorzeitigkeit) | nicht_baubar | abgelehnt | T | gekommen waren | hand:Zeitverhaeltnis Part. Futur |
| S3-09 | 3 | f4 | nicht weggelassen | abgelehnt | abgelehnt | W | fehlt: nicht | Reihenfolge/Rolle (kein Störbaustein nötig) |

Diagnose: Der Code des Störbausteins passt in 46 von 48 Fällen zur Soll-Fehlerart (Urteil, von Hand verglichen). Abweichungen: S3-03 f1 und S3-08 f1 (Soll: Subjekt vertauscht; erkannt über Zahl-Störbausteine, nicht als Rollentausch). Bei f4 „nicht weggelassen“ fehlt die Rolle „nicht“, die App kann das direkt benennen („fehlt: nicht“).

## 4. Die richtigen Antworten im Einzelnen (gezählt, Einstufung der Lücke = Urteil)

W = Wortwahl/Füllwort, U = Umbau. „fehlende Wörter“ = Wörter der Antwort, die in keinem Baustein vorkommen.

| Satz | St. | Typ | Antwort | Phase 1 baubar | Phase 2 baubar | Lücke | fehlende Wörter |
|---|---|---|---|---|---|---|---|
| S1-01 | 1 | r2 | Der Sklave bekommt von der Herrin Wein. | nein | nein | U | bekommt, von |
| S1-04 | 1 | r2 | Zusammen mit ihrem Herrn laufen die Sklaven schnell zum Forum. | nein | nein | W | zusammen, ihrem, laufen, schnell |
| S1-04 | 1 | r4 | Die Sklaven rennen zusammen mit ihrem Herrn zu dem Forum hin. | nein | nein | W | rennen, zusammen, ihrem, hin |
| S1-05 | 1 | r2 | Durch die Tür rennt der Dieb in die Taverne. | nein | nein | W | taverne |
| S1-05 | 1 | r4 | Der Dieb läuft ganz schnell durch das Tor in den Laden hinein. | nein | nein | W | ganz, schnell |
| S1-09 | 1 | r2 | Ihr schweigt, wir aber hören dich. | abgelehnt | ja |  |  |
| S1-09 | 1 | r4 | Wir hören dich ganz gut, aber ihr schweigt einfach. | nein | nein | W | ganz, gut, einfach |
| S2-01 | 2 | r2 | Viele Bürger hören die Rede des Konsuls auf dem Forum gern an. | nein | nein | U | hören, an |
| S2-01 | 2 | r4 | Die Rede von dem Konsul wird auf dem Forum von ganz vielen Bürgern sehr gern angehört. | nein | nein | W | ganz, sehr |
| S2-02 | 2 | r2 | Der Bote hat gerufen, die Feinde nähern sich schon den Stadttoren. | nein | nein | U | hat, gerufen |
| S2-02 | 2 | r4 | Der Bote rief laut, dass die Feinde sich schon den Toren der Stadt nähern. | nein | nein | W | laut |
| S2-06 | 2 | r2 | Die Feinde haben die Stadt überwältigt, doch die Bürger gaben die Hoffnung nicht auf. | nein | nein | U | doch, gaben, hoffnung, auf |
| S2-06 | 2 | r4 | Die Stadt wurde von den Feinden unterworfen, aber die Bürger haben trotzdem nicht verzweifelt. | nein | nein | W | unterworfen, trotzdem |
| S2-08 | 2 | r1 | Nachdem der Bote über den Sieg berichtet hatte, liefen die Bürger froh zum Tempel. | nein | ja |  |  |
| S2-08 | 2 | r2 | Der Bote erzählte vom Sieg, danach rannten die glücklichen Bürger zum Tempel. | nein | nein | U | danach, glücklichen |
| S2-08 | 2 | r3 | nachdem der bote ueber den sig berichtet hat liefen die buerger froh zum tempel | nein | ja |  |  |
| S2-08 | 2 | r4 | Nachdem der Bote über den Sieg etwas erzählt hatte, sind die Bürger voller Freude zu dem Tempel gelaufen. | nein | nein | U | etwas, sind, voller, freude, gelaufen |
| S3-01 | 3 | r2 | Als die Feinde besiegt waren, ist der Feldherr mit seinen Soldaten zur Stadt zurückgekehrt, um vom Senat eine Belohnung zu verlangen. | nein | nein | W | ist, seinen, zurückgekehrt |
| S3-01 | 3 | r3 | nachdem die feinde besiegt waren kehrte der feldherr mit den soldaten in die stadt zurueck um vom senat eine belohnug zu fordern | nein | ja |  |  |
| S3-01 | 3 | r4 | Weil die Feinde besiegt worden waren, kehrte der Feldherr mit seinen ganzen Soldaten wieder zur Stadt zurück, um dort von dem Senat eine Belohnung zu erbitten. | nein | nein | W | weil, seinen, ganzen, wieder, dort, von, erbitten |
| S3-03 | 3 | r1 | Wenn der Bote nicht so spät an den Toren der Stadt angekommen wäre, hätten die Bürger ihr Vaterland retten können. | nein | ja |  |  |
| S3-03 | 3 | r2 | Wäre der Bote nicht so spät bei den Stadttoren eingetroffen, hätten die Bürger ihre Heimat retten können. | nein | nein | U | bei, eingetroffen |
| S3-03 | 3 | r3 | wenn der bote nicht so spaet an den toren der stadt angekommen waere haetten die buerger ihr vaterland retten koennen | nein | ja |  |  |
| S3-03 | 3 | r4 | Falls der Bote nicht so unglaublich spät an den Toren der Stadt angekommen wäre, dann hätten die Bürger ihr eigenes Vaterland retten können. | nein | nein | W | unglaublich, eigenes |
| S3-08 | 3 | r2 | Der Konsul hatte Angst, dass die Feinde die Stadt noch vor dem Morgengrauen einnehmen könnten, darum befahl er den Soldaten, die Mauern zu bewachen. | nein | nein | U | hatte, angst, noch, morgengraün, einnehmen, darum |
| S3-08 | 3 | r4 | Der Konsul hatte ganz große Angst, dass die Feinde die Stadt noch vor dem Licht des Tages erobern würden, und deswegen befahl er den Soldaten, die Mauern zu bewachen. | nein | nein | W | hatte, ganz, grosse, angst, noch, licht, des, tages, deswegen |
| S3-09 | 3 | r2 | Weil der Anführer wusste, dass bald die Feinde ins Lager kommen, wollte er sich nicht ausruhen. | nein | nein | U | weil, ins, sich |
| S3-09 | 3 | r4 | Der Anführer wusste ganz genau, dass die Feinde in Kürze zum Lager kommen werden, deswegen wollte er einfach nicht ausruhen. | nein | nein | W | ganz, genau, in, kürze, werden, deswegen, einfach |

(Nur Zeilen, in denen mindestens eine Phase nicht baubar war; alle anderen Zeilen: baubar und angenommen.)

## 5. Die Bausteinsätze

Größe = Bausteine in Phase 2 (davon Phase 1). Die **erlaubten Reihenfolgen** stehen als Rollenfolgen (`<A B>` = beliebige Reihenfolge, `[A]` = darf fehlen, `(X|Y)` = Alternativen). Vollständige Bausteinliste je Satz in `bausteine.json`.

| Satz | St. | Lateinischer Satz | Richtige Bausteine | Störbausteine | ausgeschriebene Reihenfolgen | Muster |
|---|---|---|---|---|---|---|
| S1-01 | 1 | Domina servō vīnum dat. | 6 | 12 | 4 | 4 |
| S1-04 | 1 | Servī cum dominō ad forum properant. | 5 | 12 | 4 | 4 |
| S1-05 | 1 | Fūr per portam in tabernam currit. | 8 | 11 | 4 | 3 |
| S1-09 | 1 | Nōs tē audīmus, sed vōs tacētis. | 7 | 12 | 10 | 4 |
| S2-01 | 2 | Ōrātiō cōnsulis ā multīs cīvibus in forō libenter audītur. | 9 | 15 | 8 | 2 |
| S2-02 | 2 | Nūntius clāmāvit hostēs iam ad portās urbis appropinquāre. | 11 | 14 | 4 | 1 |
| S2-06 | 2 | Urbs ab hostibus oppressa est, sed cīvēs nōn dēspērāvērunt. | 14 | 16 | 16 | 4 |
| S2-08 | 2 | Postquam nūntius dē victōriā nārrāvit, cīvēs laetī ad templum cucurrērunt. | 15 | 17 | 4 | 2 |
| S3-01 | 3 | Hostibus victīs imperātor cum mīlitibus ad urbem rediit, ut praemium ā senātū peteret. | 20 | 19 | 12 | 3 |
| S3-03 | 3 | Sī nūntius nōn tam sērō ad portās urbis pervēnisset, cīvēs patriam suam servāre potuissent. | 18 | 23 | 4 | 2 |
| S3-08 | 3 | Cōnsul timēbat, nē hostēs urbem ante lūcem expūgnārent, itaque mīlitēs mūrōs custōdīre iūssit. | 17 | 18 | 16 | 4 |
| S3-09 | 3 | Dux sciēbat hostēs mox ad castra ventūrōs esse, itaque quiēscere nōlēbat. | 16 | 17 | 16 | 4 |

Beispiel (S1-01, `Domina servō vīnum dat.`):

| Rolle | Baustein | richtig? | Fehlerart | Herkunft |
|---|---|---|---|---|
| DOM | die Herrin | ja |  | bestand:vorlage |
| SERV | dem Sklaven | ja |  | bestand:vorlage |
| SERV | dem Diener | ja |  | bestand:vorlage |
| VIN | Wein | ja |  | bestand:vorlage |
| VIN | den Wein | ja |  | bestand:vorlage |
| VERB | gibt | ja |  | bestand:vorlage |
| DOM | der Herrin | nein | Kasus/Artikel | auto:K |
| DOM | die Herrinnen | nein | Numerus | auto:N |
| DOM | der Herr | nein | Vokabel | auto:VW |
| SERV | der Sklave | nein | Kasus/Artikel | auto:K |
| SERV | den Sklaven | nein | Kasus/Artikel | auto:K |
| SERV | die Sklaven | nein | Numerus | auto:N |
| VIN | der Wein | nein | Kasus/Artikel | auto:K |
| VERB | geben | nein | Numerus | auto:T |
| VERB | gab | nein | Zeit/Modus/Diathese | auto:T |
| VERB | gibst | nein | Person | auto:T |
| NEGT | nicht | nein | Verneinung | auto:NEG |
| VIN | Wasser | nein | Vokabel | hand:Sachfeld Getraenk |

Erlaubte Reihenfolgen: `DOM VERB SERV VIN`; `DOM VERB VIN SERV`; `SERV VERB DOM VIN`; `VIN VERB DOM SERV` (DOM = Herrin, SERV = Sklave, VIN = Wein, VERB = gibt).

## 6. Aufwand je Satz (Annahme) und automatische Erzeugung

**Annahme für die Minuten:** 2 min Satz lesen und Analyse prüfen + 2 min Gegenprobe durch eine zweite Person + 0,3 min je richtigem Baustein (aus der Vorlage übernehmen und prüfen) + 0,8 min je Reihenfolge-Muster + 0,5 min je Störbaustein von Hand (0,15 min, wenn ein Erzeuger ihn liefert und man nur prüft). Die Zahlen sind meine Schätzung, nicht gemessen. Vergleichswert: die Schätzung von Helfer A für die Variantenlisten desselben Satzes.

| Satz | richtige | Stör (Regel/Bestand) | Stör (Lücke der Regeln) | Stör (nur von Hand) | Muster | min von Hand | min mit Erzeuger | min Variantenliste (Helfer A) |
|---|---|---|---|---|---|---|---|---|
| S1-01 | 6 | 11 | 0 | 1 | 4 | 15.0 | 11.2 | 9.4 |
| S1-04 | 5 | 8 | 0 | 4 | 4 | 14.7 | 11.9 | 10.7 |
| S1-05 | 8 | 8 | 1 | 2 | 3 | 14.3 | 11.2 | 11.3 |
| S1-09 | 7 | 10 | 1 | 1 | 4 | 15.3 | 11.5 | 7.7 |
| S2-01 | 9 | 10 | 1 | 4 | 2 | 15.8 | 11.9 | 13.0 |
| S2-02 | 11 | 11 | 0 | 3 | 1 | 15.1 | 11.2 | 22.1 |
| S2-06 | 14 | 12 | 0 | 4 | 4 | 19.4 | 15.2 | 17.2 |
| S2-08 | 15 | 12 | 2 | 3 | 2 | 18.6 | 13.7 | 21.5 |
| S3-01 | 20 | 15 | 0 | 4 | 3 | 21.9 | 16.6 | 31.9 |
| S3-03 | 18 | 16 | 4 | 3 | 2 | 22.5 | 15.5 | 16.8 |
| S3-08 | 17 | 16 | 1 | 1 | 4 | 21.3 | 15.4 | 32.8 |
| S3-09 | 16 | 13 | 1 | 3 | 4 | 20.5 | 15.6 | 18.9 |
| **Summe 12 Sätze** | | 142 | 11 | 33 | | 214 | 161 | 213 |

Im Mittel 18 min je Satz von Hand, 13 min mit Erzeuger (Annahme). Das ist ähnlich wie die Variantenliste (18 min), bringt aber den Vorteil, dass die Prüfung ohne Wörterbuch-Vergleich auskommt und die Fehlerart sofort bekannt ist.

### Lassen sich Störbausteine aus den Bestandsdaten erzeugen? (gezählt + Urteil)

Von 186 Störbausteinen (Phase 2) stammen 142 aus Regeln/Bestandsdaten (Phase 1), 11 hätte eine verbesserte Regel erzeugt, 33 nur von Hand.

| Art | Quelle | automatisch? |
|---|---|---|
| andere Kasus-/Zahl-/Zeit-/Personenform des deutschen Wortes | Regel | **Ja, aber** mit einem deutschen Formenlexikon: Artikel + Kasus sind aus `buch_deutsch` ableitbar (der/die/das), Mehrzahl und Verbformen (gibt, gab, gegeben) stehen **nicht** im Bestand, sie müssten einmalig für ca. 1 300 Lernwörter ergänzt werden (Annahme: einige Stunden mit Prüfung). Regelfehler: Phase 1 vergaß bei mehreren richtigen Varianten (läuft/rennt) die Gegenstücke; der Erzeuger muss für alle richtigen Varianten rechnen. |
| Verwechslungspartner (ähnliches lateinisches Wort) | `analyse_verwechslung.json` (A: Wortpaare) | **Ja**, vollständig (die Prüfung unten); gilt nur für bekannte Paare bis zur Lektion des Satzes |
| Rollentausch (Subjekt↔Objekt: Nominativform des anderen Nomens) | Regel auf Latein-Bestimmung | **Teilweise**: man braucht die Bestimmung jedes Wortes (im Versuch von Helfer A von Hand, `wortnachweis`) und das Formenlexikon |
| Gegenbegriffe, Richtung (ad/ab, ante/post, früh/spät) | – | **Nein** im Bestand; eine kleine Tabelle (ca. 30 Paare) von Hand wäre möglich |
| Sachfeld-Verwechslung (Wein/Wasser, Forum/Theater) | – | **Nein**: kein Sachfeld im Bestand. Möglichkeit: einmalig beim Erstellen einen Vorschlag vom Sprachmodell holen und von Hand prüfen. Das ist keine Prüfung durch ein Modell im Betrieb, sondern Hilfe beim Schreiben. |
| Konstruktionsfallen (AcI nicht erkannt, Abl. abs. nicht erkannt, Konjunktiv als Indikativ) | Fehlerkatalog (gpt_ideenrunde 1742: 36 Fälle) | **Nur dort, wo ein Katalogeintrag besteht**; sonst von Hand |

**Probe der automatisch erzeugten Verwechslungspartner (gezählt):**

| Satz | Baustein | Wort im Satz | Partner | Lektion Partner | Stand | Partner im Stand? | Paar in der Analyse? |
|---|---|---|---|---|---|---|---|
| S1-01 | der Herr | domina | dominus | 1 | 10 | ja | ja |
| S1-04 | mit der Herrin | dominus | domina | 1 | 10 | ja | ja |
| S2-06 | denn | nōn | nam | 1 | 35 | ja | ja |
| S2-08 | vom Sieger | victōria | victor | 33 | 35 | ja | ja |
| S2-08 | zur Zeit | templum | tempus | 11 | 35 | ja | ja |
| S3-01 | gesehen worden waren | vincere | vidēre | 5 | 60 | ja | ja |
| S3-01 | gab | redīre | reddere | 39 | 60 | ja | ja |
| S3-01 | vom Senator | senātus | senātor | 5 | 60 | ja | ja |
| S3-01 | zurückzuverlangen | petere | repetere | 39 | 60 | ja | ja |
| S3-03 | deine Heimat | suus | tuus | 20 | 60 | ja | ja |
| S3-03 | dienen | servāre | servīre | 17 | 60 | ja | ja |
| S3-03 | stellen | posse | pōnere | 18 | 60 | ja | ja |
| S3-03 | dann | tam | tum | 2 | 60 | ja | ja |
| S3-03 | zu den Dichtern der Stadt | porta | poēta | 18 | 60 | ja | ja |
| S3-08 | vor dem Gesetz | lūx | lēx | 26 | 60 | ja | ja |
| S3-09 | das Licht | dux | lūx | 19 | 60 | ja | ja |
| S3-09 | wusste nicht | scīre | nescīre | 16 | 60 | ja | ja |
| S3-09 | geschehen würden | venīre | ēvenīre | 37 | 60 | ja | ja |
| S3-09 | finden würden | venīre | invenīre | 12 | 60 | ja | ja |

19 von 19 erfüllen beide Bedingungen.

**Probe: Hätten die Bestandsdaten die 7 Vokabel-Fehler (f3) der Testantworten geliefert? (gezählt)**

| Satz | Wort | im Test verwechselt mit | Lektion | Stand | im Stand? | Formabstand | in Verwechslungsliste? |
|---|---|---|---|---|---|---|---|
| S1-01 | vīnum | aqua (Wasser) | 2 | 10 | ja | 4 | nein |
| S1-04 | forum | theātrum (Theater) | 5 | 10 | ja | 5 | nein |
| S1-05 | porta | portus (Hafen) | 38 | 10 | nein | 2 | nein |
| S1-09 | audīre | vidēre (sehen) | 5 | 10 | ja | 3 | nein |
| S2-01 | audīre | laudāre (loben) | 3 | 35 | ja | 2 | nein |
| S2-06 | dēspērāre | parāre (sich vorbereiten) | 12 | 35 | ja | 4 | nein |
| S2-08 | victōria | vīta (Leben) | 5 | 35 | ja | 4 | nein |

**Ergebnis:** Kein einziger der 7 Test-Vokabelfehler steht in der Verwechslungsliste. Eine zusätzliche Regel „Formnachbar bis Abstand 2 und höchstens bis zur Lektion des Satzes“ träfe 1 von 7 (laudāre zu audīre); porta/portus hat Abstand 2, aber portus kommt erst in Lektion 38 und war im Stand des Satzes (Lektion 10) noch nicht gelernt. Die übrigen Test-Verwechslungen sind Sachfeld-Verwechslungen (Wein/Wasser, Forum/Theater, Sehen/Hören) oder Klang-/Inhaltsnähe ohne Formähnlichkeit. Ob echte Kinder diese oder andere Verwechslungen machen, ist offen (die Testantworten sind künstlich). Zur Abdeckung braucht es deshalb Handarbeit, beim Erstellen einen Vorschlag vom Sprachmodell (von Hand geprüft), oder später die echten Fehler der Kinder (Annahme: Die App sammelt falsch gewählte Bausteine und nimmt häufige als feste Störbausteine auf).

## 7. Bewertung (Urteil)

1. **Machbarkeit von Fehlern:** Mit regelhaften Störbausteinen sind 15 von 48 Fehlern messbar (Kasus-, Zahl-, Zeitfehler: je Satz ein bis drei Treffer), nach Nachbesserung alle 48. Der Unterschied liegt bei f1 (Rollentausch), f3 (Vokabel/Konstruktion) und f4 (Gegenbegriffe). Der Zugewinn kam fast nur durch handgeschriebene Bausteine (Phase 2: 33 von Hand, 11 aus Regelverbesserungen).
2. **Keine falsch durchgewinkten Antworten** in beiden Phasen (0): Das System entscheidet exakt, solange die Fehler baubar sind. Variantenliste im Versuch: 118 von 120 abgelehnt (2 durchgewinkt).
3. **Ausdrucksfreiheit:** Wortnahe und mit Tippfehlern geschriebene richtige Antworten (r1, r3) sind nach Nachbesserung zu 100 % baubar (Phase 1: 10 + 9 von 24), freie und umständliche Formulierungen (r2, r4) nur zu 2 von 24. Die Variantenliste erkannte r2 6/30, r4 2/30. Die Bausteine lösen das Tippfehler-Problem vollständig (r3), verlieren aber die freie Formulierung.
4. **Was die Form nicht misst (Urteil):** Das Kind erkennt (Wiedererkennen aus Angebot), es erzeugt nicht. Es kann Störbausteine ausschließen, ohne den lateinischen Satz verstanden zu haben (z. B. „die Herrinnen“ ist bei einer Herrin im Satz offensichtlich falsch). Gegenmittel: Störbausteine, die für sich genommen sinnvolle deutsche Wörter sind und nur im Zusammenspiel mit dem Latein falsch (Phase-1-Regeln leisten das), plus gelegentliche Wiederholung ohne Ablage (dann K).
5. **Kein Ersatz für die Schulaufgabe:** Die Schulaufgabe verlangt eine freie Übersetzung eines zusammenhängenden Textes (Anteil 3/4). Bausteine messen die Entscheidung je Satzteil, nicht den Satz als flüssiges Deutsch und nicht die Auswahl aus eigenem Wortschatz.

## 8. Grenzen

- 12 Sätze, 96 Antworten; die Testantworten wurden von Helfer B künstlich geschrieben; die Soll-Urteile sind nicht von einer Lehrkraft. Echte Kinderantworten sind anders verteilt (unbekannt).
- Phase 2 ist auf diese Antworten zugeschnitten. Die Ausdrucksfreiheit wurde nicht durch Erweitern der Bausteine „erkauft“ (die Phase-2-Erweiterungen dienten nur r1/r3), r2/r4 sind bewusst nicht ergänzt worden, um die Kosten sichtbar zu machen.
- Die Rollenprüfung ist streng nach meinem Bausteinsatz. Beispiele für Strenge, die ein Lehrer anders sehen könnte: „besiegt wurden“ nach „nachdem“ wird akzeptiert (großzügig), „erzählte“ statt „erzählt hatte“ wird abgelehnt.
- Die Ablagegröße wächst: 13–40 Bausteine je Satz in Phase 2 (Stufe 3 bis 40). Auf dem Bildschirm müsste man nach Satzteilen gruppieren (Annahme, nicht erprobt).
