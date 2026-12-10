# Protokoll Nachbesserung Übung-Ziel-Zuordnung (Fassung 1 -> 2), Stand 11.12.

Arbeitsgrundlage: Kopien der Bestandsdateien in `skripte/feinarbeit4/eingang/`. Skripte: `s1_entscheidungen.py` (alle Entscheidungen), `s2_bauen.py`, `s3_pruefen.py`, `s4_berichte.py`. Geändert im Bestand: `uebung_ziel_zuordnung.json`, `uebung_ziel_zuordnung_bericht.md` (Kopien der Fassung 1 in `alt_v1/` mit `_fassung1`).

Schreibweise: Ziele ohne Präfix `Z-`; `[hoch/mittel]` = Sicherheit des Eintrags; `+W-Bereich Lx-y` = Feld `wortschatz_bereich`. "alt" und "neu" beziehen sich auf `ziele_zugeordnet`. Bei Ergänzungen (ADD) bleibt die Sicherheit des Eintrags; ist die Ergänzung unsicherer, steht `sicherheit_ergaenzung` im Eintrag. Neue Zuordnungen auf Randkennungs-Übungen behalten `quelle_zuordnung` = `randkennung`; die Ergänzungen stehen in `ergaenzte_ziele`.

Regeln dieser Nachbesserung: Wortschatz-Ziele nur bei genannten Wörtern (Lektion aus `lemmata.json`, erste Einführung) oder bei Wortschatz-Wiederholung im Lektionsbereich des Abschnitts (dann `wortschatz_bereich`, Sicherheit mittel). Obergrenze der Lektion bei Zwischenübungen: höchste Lektion des Teilabschnitts nach Übungsnummer.

## 0. Zahlen

Geänderte Einträge: 158 (c: neu zugeordnet 56, bleibt ohne Ziel mit Grund 55, Zwischenübung ergänzt 4; d: Ergänzungen 34; e: Korrekturen 9). Verknüpfungen: +117 / -6. Siehe Bericht Abschnitt 5.

## 1. c) Übungen ohne Ziel (Fassung 1: "niedrig") - jetzt mit Ziel(en)

| uebung_id | alt | neu | Grund |
|---|---|---|---|
| U-B1-L25-03 | - [niedrig] | B1-L18-G2S-1, B1-L22-G3S-1 [mittel] | Zeitangaben (Akk. der Zeitdauer, Abl. der Zeit) den Textstellen zuordnen; Thema "Zeitangaben im Text". |
| U-B1-Z35-10 | - [niedrig] | - [mittel +W-Bereich L1-5] | Spiel mit Verben und Substantiven (Wortschatz); Üb. 10 deckt L1-5. |
| U-B1-Z35-11 | - [niedrig] | - [mittel +W-Bereich L1-5] | Gegensatzpaare zu vorgegebenen Wörtern; Üb. 11 deckt L1-5. |
| U-B1-Z35-14 | - [niedrig] | - [mittel +W-Bereich L1-5] | Außenseiter in Wortfeldern (Wortschatz); Üb. 14 deckt L1-5. |
| U-B1-Z35-16 | - [niedrig] | - [mittel +W-Bereich L1-5] | Lateinische Wörter nennen, Formen bilden, Sätze hinübersetzen; Wortschatz L1-5 (Formen nicht benannt). |
| U-B1-Z61-08 | - [niedrig] | - [mittel +W-Bereich L6-10] | Gegensatzpaare mit Bedeutungen; Üb. 8 deckt L6-10. |
| U-B1-Z61-09 | - [niedrig] | - [mittel +W-Bereich L6-10] | Außenseiter in Wortreihen begründen (Wortschatz); Üb. 9 deckt L6-10. |
| U-B1-Z61-11 | - [niedrig] | - [mittel +W-Bereich L6-10] | Mehrdeutige Verben im Satz übersetzen (Wortschatz, Wörter nicht genannt); Üb. 11 deckt L6-10. |
| U-B1-Z87-11 | - [niedrig] | - [mittel +W-Bereich L11-15] | Italienische Wörter mit lateinischen Ursprungswörtern verbinden, Bedeutung nennen; Wortschatz L11-15 (Wörter nicht genannt). |
| U-B1-Z87-12 | - [niedrig] | - [mittel +W-Bereich L11-15] | Teil (a) Bedeutung vorgegebener Vokabeln = Wortschatz L11-15; Teil (b) Sinnrichtungen: Ziel fehlt (siehe vorschlag_neue_ziele). |
| U-B1-Z87-13 | - [niedrig] | B1-L07-W, B1-L11-W, B1-L12-W [hoch] | Mehrdeutige Wörter: petere (L7), cognoscere (L11), quaerere (L12) laut lemmata.json. |
| U-B1-Z87-14 | - [niedrig] | - [mittel +W-Bereich L11-15] | Redetipps mit mehrdeutigen Wörtern übersetzen (Wörter nicht genannt); Üb. 14 deckt L11-15. |
| U-B1-Z119-02 | - [niedrig] | B1-L01-W, B1-L13-W, B1-L17-W [mittel] | Synonyme zu perdere (L13), amicus (L1), putare (L17) nennen ("z. B." nur Beispiele). |
| U-B1-Z119-14 | - [niedrig] | - [mittel +W-Bereich L16-21] | Außenseiter in Wortreihen begründen (Wortschatz); Üb. 14 deckt L16-21. |
| U-B1-Z140-06 | - [niedrig] | B1-L01-W, B1-L03-W, B1-L22-W [mittel] | Spruch "ubi bene, ibi patria": ubi (L1), bene (L3), patria (L22). |
| U-B2-L50-05 | - [niedrig] | B2-L45-GESCHAFFT-1, B2-L48-WH2F-1 [mittel] | Text übersetzen, Thema "Zeiten und Modi": Wiederholung von Konjunktiv-Tempora (L45) und Zeit/Modus der kons. Konjugation (L48), Ziele aus L45/L48 jetzt zugelassen (gleicher Band). |
| U-B2-Z26-30-06 | - [niedrig] | B1-L02-G2F-2 [mittel] | Klosterregel (Imperative) übersetzen; Thema Imperativ, Ziel aus Band 1. |
| U-B2-Z26-30-10 | - [niedrig] | B1-L13-W [hoch] | animus steht in der Beschreibung; erste Einführung B1 L13 (lemmata.json). |
| U-B2-Z26-30-19 | - [niedrig] | B1-L10-W, B2-L27-W, B2-L28-W [mittel] | Sinnspruch "Fortes fortuna adiuvat": fortuna (B1 L10), adiuvare (L27), fortis (L28). |
| U-B2-Z31-35-01 | - [niedrig] | B1-L11-G1F-2 [mittel +W-Bereich L31-35] | Eigenschaften (Adjektive) zuordnen und in KNG-Form bilden: Wortschatz L31-35 und KNG-Kongruenz (Ziel aus Band 1). |
| U-B2-Z31-35-02 | - [niedrig] | - [mittel +W-Bereich L31-35] | Sachfeld Kunst, Wendungen bilden: Wortschatz L31-35. |
| U-B2-Z31-35-05 | - [niedrig] | - [mittel +W-Bereich L31-35] | Sachfeld Sieg, Sätze über Marcellus: Wortschatz L31-35. |
| U-B2-Z31-35-06 | - [niedrig] | - [mittel +W-Bereich L31-35] | Rangfolge von Personen/Ämtern: Wortschatz L31-35. |
| U-B2-Z31-35-08 | - [niedrig] | B1-L14-G2S-2 [mittel] | Ausspruch "Noli turbare circulos meos" erschließen: nōlī + Infinitiv als Verbot (Ziel aus Band 1). |
| U-B2-Z31-35-11 | - [niedrig] | B2-L30-W, B2-L32-W, B1-L18-W [mittel] | occidere/occidere (L30 und L32) und necare (B1 L18). |
| U-B2-Z31-35-12 | - [niedrig] | - [mittel +W-Bereich L31-35] | Wortschatz-Quiz, Wörter umschreiben: Wortschatz L31-35. |
| U-B2-Z31-35-16 | - [niedrig] | B1-L02-W, B1-L06-W, B2-L26-W [mittel] | Mehrdeutigkeit: cibus (B1 L2), forum (B1 L6), hostis (L26); weitere Wörter nicht genannt. |
| U-B2-Z36-39-01 | - [niedrig] | B1-L02-W, B1-L06-W, B1-L07-W, B1-L13-W, B1-L21-W [hoch] | Lückenwörter nondum (B1 L6), unde (B1 L21), denique (B1 L7), tum (B1 L2), magis (B1 L13): Wiederholungswortschatz aus Band 1. |
| U-B2-Z36-39-02 | - [niedrig] | B2-L30-G1F-1 [mittel] | Fremdwortelemente auf lateinische PPP zurückführen: PPP erkennen/auf Stammform zurückführen; der Fremdwort-Anteil hat kein Ziel (siehe vorschlag_neue_ziele). |
| U-B2-Z36-39-04 | - [niedrig] | B2-L26-GESCHAFFT-1 [mittel +W-Bereich L36-39] | Substantive nach Deklinationen ordnen, verwandtes Verb nennen (Wortfamilien L36-39). |
| U-B2-Z36-39-07 | - [niedrig] | B2-L28-W, B2-L30-W, B2-L38-W [mittel] | Konjunktionen neque...neque, an (L28), ac/atque (L30), at (L38); weitere "..." nicht genannt. |
| U-B2-Z36-39-09 | - [niedrig] | - [mittel +W-Bereich L36-39] | Sachfeld Natur/Elemente: Wortschatz L36-39. |
| U-B2-Z36-39-11 | - [niedrig] | B1-L05-G2F-2 [mittel] | Verben durch Verben mit passendem Präfix ersetzen: Kompositum aus Präfix + Simplex (Ziel aus Band 1). |
| U-B2-Z36-39-12 | - [niedrig] | B2-L30-G1F-1 [mittel] | Teil (b) Wörter, die von einem PPP abgeleitet sind; Fremdwort-Anteil (a) hat kein Ziel (siehe vorschlag_neue_ziele). |
| U-B2-Z36-39-13 | - [niedrig] | B2-L26-GESCHAFFT-1 [mittel +W-Bereich L36-39] | Wörter nach Kasus und Deklination zuordnen, Lernform und Bedeutung nennen (Wortschatz L36-39); Kasus-Teil nur grob gedeckt. |
| U-B2-Z40-42-04 | - [niedrig] | B2-L40-W [hoch] | interest/interfuit: interesse steht im Wortschatz L40. |
| U-B2-Z40-42-06 | - [niedrig] | - [mittel +W-Bereich L40-42] | Gegenteile nennen: Wortschatz L40-42. |
| U-B2-Z40-42-10 | - [niedrig] | B2-L30-G1F-1 [mittel] | PPP erkennen (Thema), Ziel aus L30. |
| U-B2-Z43-44-06 | - [niedrig] | B1-L01-G1F-3 [mittel] | Infinitive nennen und nach a-/e-Konjugation sortieren: Konjugation am Stammauslaut (Ziel aus Band 1). |
| U-B2-Z45-50-06 | - [niedrig] | B1-L19-W, B2-L29-W [hoch] | Mehrdeutigkeit demittere (B1 L19) und transire (L29). |
| U-B3-L57-08 | - [niedrig] | B2-L31-G1S-1, B1-L17-G1S-2 [mittel] | Doppeldeutiger Orakelspruch (AcI, Subjekts-/Objektsakkusativ): Ziele aus Band 1 und 2 (AcI-Mehrdeutigkeit). |
| U-B3-L64-08 | - [niedrig] | B3-L64-G1F-3 [mittel] | Sprüche diskutieren, Thema nennt fieri. |
| U-B3-Z51-54-10 | - [niedrig] | - [mittel +W-Bereich L51-54] | Gegensatzpaare, lateinisches Gegenteil nennen: Wortschatz L51-54. |
| U-B3-Z51-54-12 | - [niedrig] | B3-L51-W, B3-L54-W, B2-L50-W [hoch] | Mehrdeutig: inducit (L51), effert (L54), amplam (amplus B2 L50). |
| U-B3-Z51-54-14 | - [niedrig] | B2-L27-G1F-1, B2-L27-G2F-1, B2-L30-G2F-1 [mittel] | Alle Passivformen in Buchstabenkette finden: Passiv Präsens (L27), Imperfekt/Futur (L27), Perfektstamm-Passiv (L30). |
| U-B3-Z55-58-01 | - [niedrig] | - [mittel +W-Bereich L55-58] | Gegensatzpaare aus Wörterliste: Wortschatz L55-58. |
| U-B3-Z55-58-10 | - [niedrig] | B3-L56-W, B3-L58-W [hoch] | Mehrdeutig: attingere (L56), deficere/mirari/vereri (L58). |
| U-B3-Z59-63-01 | - [niedrig] | - [mittel +W-Bereich L59-63] | Ähnlich aussehende Wörter unterscheiden (Wortschatz); Wörter nicht genannt, Abschnitt deckt L59-63. |
| U-B3-Z59-63-10 | - [niedrig] | B3-L56-G2S-1, B3-L57-G1S-1 [mittel] | Thema nennt Wunsch-/Jussivsätze (Martial-Text): erfüllbarer Wunsch (L56) und Jussiv (L57) erkennen. |
| U-B3-Z59-63-13 | - [niedrig] | - [mittel +W-Bereich L59-63] | Sachfeld Religion erstellen: Wortschatz L59-63. |
| U-B3-Z64-68-01 | - [niedrig] | - [mittel +W-Bereich L64-68] | Sachfeld Erinnerung: Wortschatz L64-68. |
| U-B3-Z64-68-10 | - [niedrig] | B1-L02-G2F-2 [mittel] | Aufforderungen übersetzen; Thema Imperativ (Ziel aus Band 1). |
| U-B3-Z64-68-11 | - [niedrig] | B2-L50-W [hoch] | Doppeldeutigkeit von probare (B2 L50). |
| U-B3-Z64-68-13 | - [niedrig] | B3-L65-G1F-1, B3-L65-G1F-2 [mittel] | oderint = Perfektpräsens von odi (L65); der Teil dum + Konjunktiv hat kein Ziel (siehe vorschlag_neue_ziele). |
| U-B3-Z64-68-15 | - [niedrig] | B3-L62-GF-1, B3-L62-WHF-1 [mittel] | Verbformen und nd-Formen bestimmen und übersetzen (Thema). |
| U-B3-Z64-68-16 | - [niedrig] | B3-L62-GF-1 [mittel] | Spruch mit Gerundiv/Partizip (Thema): Gerundivum erkennen und vom PPA unterscheiden. |

## 2. b)/c) Übungen ohne Ziel - bleiben ohne Ziel, jetzt `nicht_zugeordnet` mit `grund_ohne_ziel`

| uebung_id | alt | neu | Grund |
|---|---|---|---|
| U-B1-L01-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=methode | Fachbegriffe den deutschen Ausdrücken zuordnen: Methodenwissen, kein einzelnes Ziel. |
| U-B1-L03-09 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=methode | Großgeschriebenen Text ohne Wortgrenzen lesen: Lesemethode. |
| U-B1-L06-09 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Aussagen drei Göttern zuordnen, recherchieren: Sachwissen. |
| U-B1-L07-02 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=methode | Wörter in Buchstabentext finden, Wortarten nennen: Methode/Wortarten, im Bestand kein Ziel. |
| U-B1-L19-09 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Wahr/Falsch zum Herkules-Text: reines Textverständnis ohne sprachliches Ziel. |
| U-B1-L24-10 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=beschreibung_zu_duenn | Aussagen des Mars übersetzen (Mehrdeutigkeit, Hinweis H): Beschreibung nennt keinen Stoff. |
| U-B1-L25-01 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=methode | Text lesen und Inhalt erfassen ohne schriftliche Übersetzung: Lesemethode. |
| U-B1-L25-02 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Sprechblasen Personen zuordnen: Textverständnis. |
| U-B1-L25-04 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Beobachtungen in Reihenfolge bringen: Textverständnis. |
| U-B1-L25-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=beschreibung_zu_duenn | Satz den Aussagen zuordnen: Satz und Stoff nicht genannt. |
| U-B1-L25-09 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=ziel_fehlt_im_bestand | Fremdwörter auf lateinischen Ursprung zurückführen: im Bestand kein Ziel. |
| U-B1-L25-10 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Sprecher erschließen: Textverständnis. |
| U-B1-Z61-16 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Graffiti-Inschrift passend zu Üb. 8 wählen: Textverständnis. |
| U-B1-Z87-03 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=ziel_fehlt_im_bestand | Fremdwörter in lateinische Bestandteile zerlegen: im Bestand kein Ziel. |
| U-B1-Z87-15 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Nicht wörtlich übersetzbare Formulierungen sammeln, englische Parallelen: Sprachvergleich/Redewendungen, kein Ziel im Bestand. |
| U-B1-Z87-16 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Inschriften in Süditalien begründen: Sachwissen. |
| U-B1-Z148-01 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Orte und Wesen zuordnen: Landeskunde. |
| U-B1-Z148-02 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Helden von Herculaneum nennen: Sachwissen. |
| U-B1-Z148-03 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Recherche zu Aeneis-Ortsnamen: Sachwissen. |
| U-B2-L26-10 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Ennius-Zitat, alte Sitten: Sachwissen. |
| U-B2-L26-11 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Scherzfrage "Rom rückwärts" erklären: Wortspiel. |
| U-B2-L29-08 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Hercules/Hannibal: Sachwissen. |
| U-B2-L30-11 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Ennius-Zitat verstehen, Feldherrn nennen: Textverständnis. |
| U-B2-L31-09 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=methode | Vers laut lesen, Wirkung beschreiben, Übersetzung verbessern: Methode. |
| U-B2-L39-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Personen/Orte des Unterweltwegs auswählen: Sachwissen. |
| U-B2-L40-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=freies_schreiben_sprechen | Hero-Shop: Wörter erschließen, ähnliche Produkte ausdenken: kreatives Schreiben. |
| U-B2-L43-09 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Name Ödipus aus griechischen Wörtern erklären: Etymologie eines Eigennamens. |
| U-B2-L46-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Caesar gegen Pompeius: Ereignisse ordnen, Sachwissen. |
| U-B2-L47-08 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Lucan über Alexander: Textverständnis/Charakterisierung. |
| U-B2-L50-06 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Res-gestae-Zitat lesen und auswerten: Textverständnis/Quellenarbeit. |
| U-B2-Z26-30-04 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=ziel_fehlt_im_bestand | Wortarten bestimmen/unterscheiden (Wiederholung): im Bestand kein Ziel. |
| U-B2-Z26-30-11 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=ziel_fehlt_im_bestand | Fremdwörter auf Ursprung zurückführen: im Bestand kein Ziel. |
| U-B2-Z31-35-04 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Catos Leben als Zeitstrahl: Geschichtswissen. |
| U-B2-Z31-35-13 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Antike Parallelen zu Kommunikationsmitteln: Sachwissen. |
| U-B2-Z36-39-08 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Gottheiten anhand von Namen zuordnen: Sachwissen (Mythos). |
| U-B2-Z45-50-05 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=beschreibung_zu_duenn | Politische Graffiti: Zitat nicht genannt, nur Übersetzen/Textverständnis. |
| U-B2-Z45-50-09 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Obelisk-Inschrift, Abkürzungen: Epigraphik/Sachwissen. |
| U-B3-L54-08 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=ziel_fehlt_im_bestand | Relativsatz ohne Bezugswort (Hinweis H) in L54: das Ziel L68-G1S-1 liegt in einer späteren Lektion und ist nicht zugelassen. |
| U-B3-L59-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Zitate letzter Worte Kaisern zuordnen: Sachwissen. |
| U-B3-L60-06 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Bauwerke Domitians recherchieren: Sachwissen. |
| U-B3-L62-08 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Inschrift des Konstantinsbogens auswerten: Textverständnis. |
| U-B3-L63-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Monogramm Karls entschlüsseln: Rätsel. |
| U-B3-L65-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Sokratische Wende, Philosophiegeschichte: Sachwissen. |
| U-B3-L66-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=sonstiges | Seneca-Zitate auswählen und begründen: Textverständnis. |
| U-B3-L67-06 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Aussagen Stoikern/Epikureern zuordnen: Sachwissen. |
| U-B3-L68-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=freies_schreiben_sprechen | Eigenen Namen latinisieren: freies Schreiben. |
| U-B3-Z51-54-08 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=ziel_fehlt_im_bestand | Englische Wörter auf lateinischen Ursprung zurückführen: im Bestand kein Ziel. |
| U-B3-Z51-54-09 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=beschreibung_zu_duenn | Unpassendes Wort in Wortreihen (Wortarten/Formen): Beschreibung nennt die Formen nicht. |
| U-B3-Z51-54-15 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=ziel_fehlt_im_bestand | Wörter auf lateinischen Ursprung zurückführen, Recherche: im Bestand kein Ziel. |
| U-B3-Z55-58-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=ziel_fehlt_im_bestand | Spanische Substantive auf lateinische zurückführen: im Bestand kein Ziel. |
| U-B3-Z59-63-07 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=kultur_oder_sachwissen | Römische Werte, Mark Aurel: Sachwissen. |
| U-B3-Z59-63-14 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=beschreibung_zu_duenn | Zwei Versionen übersetzen und zuordnen: Texte und Stoff nicht genannt. |
| U-B3-Z64-68-02 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=ziel_fehlt_im_bestand | Fremdwörter auf lateinischen Ursprung zurückführen: im Bestand kein Ziel. |
| U-B3-Z64-68-05 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=beschreibung_zu_duenn | Text über Anaxagoras übersetzen: Stoff nicht genannt. |
| U-B3-Z64-68-12 | - [niedrig] | nicht_zugeordnet, grund_ohne_ziel=beschreibung_zu_duenn | Gedanken aus drei Jahrtausenden übersetzen: Stoff nicht genannt. |

## 3. c) Zwischenübungen mit Ziel - ergänzt

| uebung_id | alt | neu | Grund |
|---|---|---|---|
| U-B1-Z35-03 | B1-L01-G3Fa-1, B1-L01-G3Fb-1, B1-L01-G3Fb-2 [hoch] | B1-L01-G3Fa-1, B1-L01-G3Fb-1, B1-L01-G3Fb-2, B1-L01-G3Fa-2 [hoch] | Sätze werden übersetzt: 3.-Person-Formen mit Personalpronomen übersetzen. |
| U-B1-Z61-03 | B1-L06-G2F-1, B1-L06-G1S-1 [mittel] | B1-L06-G2F-1, B1-L06-G1S-1, B1-L06-G2F-2 [mittel] | Wer kann was: Sätze mit posse übersetzen lassen. |
| U-B2-Z26-30-01 | B2-L26-GESCHAFFT-1 [mittel] | B2-L26-GESCHAFFT-1, B2-L26-W, B2-L27-W [mittel] | Thema nennt ausdrücklich Wiederholung L26-27 (Wortschatz). |
| U-B2-Z45-50-08 | B2-L49-G2F-2, B2-L49-W [mittel] | B2-L49-G2F-2, B2-L49-W, B2-L45-G1S-3 [mittel] | Lücken sinnvoll ergänzen (Thema nennt ut-Sätze): Konjunktiv Präsens im Nebensatz einsetzen. |

## 4. d) Ergänzungen für Ziele ohne Übung (Gruppen A, B, E und Geschafft-Ziele)

| uebung_id | alt | neu | Grund |
|---|---|---|---|
| U-B1-L01-02 | B1-L01-G2F-2, B1-L01-G2F-3 [hoch] | B1-L01-G2F-2, B1-L01-G2F-3, B1-L01-G2F-1 [hoch] | Genus an der Endung bestimmen setzt Trennung von Basisteil und Endung voraus. |
| U-B1-L02-08 | B1-L02-G3F-1 [hoch] | B1-L02-G3F-1, B1-L02-G3F-2 [hoch] | Plural der i-Konjugation (Kennung G3): Bindevokal -u- in der 3. P. Pl. |
| U-B1-L08-07 | B1-L08-G2S-1, B1-L08-G2S-2 [hoch] | B1-L08-G2S-1, B1-L08-G2S-2, B1-L08-G1S-1 [hoch] | Ablativfunktionen in Sätzen bestimmen = Adverbiale erkennen. |
| U-B1-L18-03 | B1-L18-G1S-1, B1-L18-G1S-2 [hoch] | B1-L18-G1S-1, B1-L18-G1S-2, B1-L18-G1F-1 [hoch] | Vor- oder Gleichzeitigkeit im AcI entscheiden setzt Erkennen des Infinitivs Perfekt (-isse) voraus. |
| U-B1-L20-04 | B1-L20-G2F-2, B1-L20-G2S-2 [hoch] | B1-L20-G2F-2, B1-L20-G2S-2, B1-L20-G2F-1 [hoch] | Reflexivpronomina einsetzen: sibi/sē/sēcum erkennen. |
| U-B2-L27-07 | B2-L27-G1F-2, B2-L27-G1Sb-1 [hoch] | B2-L27-G1F-2, B2-L27-G1Sb-1, B2-L27-G1Sa-2 [hoch] | Passivsätze ins Lateinische übertragen: Urheber mit ā/ab anschließen. |
| U-B2-L28-06 | B2-L28-G2S-1, B2-L28-G1F-3 [hoch] | B2-L28-G2S-1, B2-L28-G1F-3, B2-L28-G2F-3 [hoch] | Sätze mit hic/ille übersetzen (Coriolan): ille mit jener/jene/jenes wiedergeben. |
| U-B2-L28-09 | B2-L28-G+S-1, B2-L28-G+S-2 [hoch] | B2-L28-G+S-1, B2-L28-G+S-2, B2-L28-G+S-3 [hoch] | Passiv mit reflexivem deutschem Verb treffend übersetzen: reflexive Aussage formulieren. |
| U-B2-L29-06 | B2-L29-G2F-3, B2-L29-G2F-2 [hoch] | B2-L29-G2F-3, B2-L29-G2F-2, B2-L29-G2F-1 [hoch] | Zahlwörter 11-2000 in Lücken einsetzen (Numeralia): Bausteine erkennen. |
| U-B2-L31-05 | B2-L31-G1S-3, B2-L31-G1S-2 [hoch] | B2-L31-G1S-3, B2-L31-G1S-2, B2-L31-G1S-1 [hoch] | AcI sinnvoll ins Passiv umwandeln: Mehrdeutigkeit der Akkusative über Infinitiv Passiv klären. |
| U-B2-L31-06 | B2-L31-G1F-3, B2-L31-G1S-2 [hoch] | B2-L31-G1F-3, B2-L31-G1S-2, B2-L31-GESCHAFFT-1 [hoch] | Zeitverhältnisse im AcI beachten (Infinitive und Zeitverhältnis zuordnen). |
| U-B2-L34-03 | B2-L34-G1S-1, B2-L34-G1S-2 [hoch] | B2-L34-G1S-1, B2-L34-G1S-2, B2-L34-G1S-3 [hoch] | Sinnrichtung wählen und begründen = passende deutsche Subjunktion einsetzen. |
| U-B2-L34-05 | B2-L34-G2S-1, B2-L34-G2S-2 [hoch] | B2-L34-G2S-1, B2-L34-G2S-2, B2-L34-G2S-3 [hoch] | Sätze mit Beiordnung bzw. Präpositionalausdruck übersetzen = PC so formulieren. |
| U-B2-L35-05 | B2-L35-GS-1, B2-L35-GS-2 [hoch] | B2-L35-GS-1, B2-L35-GS-2, B2-L35-GS-3 [hoch] | Auf zwei Arten sinnvoll übersetzen: passende deutsche Ergänzung formulieren. |
| U-B2-L35-07 | B2-L35-GS-1, B2-L35-GS-2 [hoch] | B2-L35-GS-1, B2-L35-GS-2, B2-L35-GS-3 [hoch] | Teil (d) ansprechende Übersetzung formulieren. |
| U-B2-L36-07 | B2-L36-G2S-1, B2-L36-G2S-2 [hoch] | B2-L36-G2S-1, B2-L36-G2S-2, B2-L36-G2F-3 [hoch] | Formen im Konj. Plusquamperfekt auswählen und übersetzen (hätte/wäre). |
| U-B2-L36-10 | B2-L36-G1F-2, B2-L36-G2F-2 [hoch] | B2-L36-G1F-2, B2-L36-G2F-2, B2-L36-G1S-3 [hoch] | Teil (a) Sätze in den Konjunktiv Imperfekt verwandeln. |
| U-B2-L39-04 | B2-L39-G1S-2, B2-L39-G1S-3 [hoch] | B2-L39-G1S-2, B2-L39-G1S-3, B2-L39-G1S-4 [hoch] | cum-Sätze: Sinnrichtung entscheiden und passenden deutschen Nebensatz wählen. |
| U-B2-L39-06 | B2-L39-G2S-2, B2-L38-G1S-3 [mittel] | B2-L39-G2S-2, B2-L38-G1S-3, B2-L39-G2S-3 [mittel] | Lücken cum/ut/ne ergänzen: passende Wortgruppe oder Nebensatzstruktur wählen. |
| U-B2-L40-03 | B2-L40-G1S-2, B2-L40-G1F-3 [hoch] | B2-L40-G1S-2, B2-L40-G1F-3, B2-L40-G1S-1 [hoch] | Sätze mit ipse übersetzen: ipse als hervorhebendes Demonstrativpronomen erkennen. |
| U-B2-L42-05 | B2-L42-G2S-2, B2-L42-G1S-2 [mittel] | B2-L42-G2S-2, B2-L42-G1S-2, B2-L42-G1S-3 [mittel] | Rede ergänzen (Dativ des Zwecks/Vorteils): Person/Sache im Dativ anschließen. |
| U-B2-L43-03 | B2-L43-WHS-2, B2-L43-WHS-1 [hoch] | B2-L43-WHS-2, B2-L43-WHS-1, B2-L43-WHS-3 [hoch] | Übersetzungen ins angemessene Deutsch bringen = eine der Satzformen bilden. |
| U-B2-L44-03 | B2-L44-G1S-1, B2-L44-G1S-2 [hoch] | B2-L44-G1S-1, B2-L44-G1S-2, B2-L44-G1S-3 [hoch] | Teil (b) Abl. abs. mit Präpositionalausdruck wiedergeben = Partizipialvorgang nominalisieren. |
| U-B2-L45-07 | B2-L45-G1S-2, B2-L45-G2Sb-2 [mittel] | B2-L45-G1S-2, B2-L45-G2Sb-2, B2-L45-G2Sa-2, B2-L45-G2Sb-1 [mittel] | Konjunktivsätze im Nebensatz übersetzen: Zeitverhältnis und Konj. Perfekt (Beschreibung knapp). |
| U-B2-L46-05 | B2-L46-W, B2-L46-G2S-2 [hoch] | B2-L46-W, B2-L46-G2S-2, B2-L46-G2S-1, B2-L46-G2S-3 [hoch] | Kennung G2: Wendungen mit Adjektiv + Genitiv bilden und übersetzen. |
| U-B2-L47-02 | B2-L47-G1F-1, B2-L47-G1S-1 [hoch] | B2-L47-G1F-1, B2-L47-G1S-1, B2-L47-G1F-2 [hoch] | Pronomina nach KNG bestimmen: Formen des Interrogativpronomens kennen. |
| U-B2-L47-07 | B2-L47-G2S-3, B2-L47-G2S-2 [hoch] | B2-L47-G2S-3, B2-L47-G2S-2, B2-L47-G1S-3 [hoch] | Fragen aus Sätzen bilden: Fragesatz mit/ohne Bezugsnomen bilden. |
| U-B2-L50-02 | B2-L50-WH1F-1, B2-L50-WH1F-2 [hoch] | B2-L50-WH1F-1, B2-L50-WH1F-2, B2-L50-WH2S-3 [hoch] | Teil (b) Adjektive in KNG angleichen. |
| U-B2-L50-04 | B2-L50-WH2F-1, B2-L50-WH2S-2 [hoch] | B2-L50-WH2F-1, B2-L50-WH2S-2, B2-L50-WH2S-1 [hoch] | Teil (c) Adjektive passenden Substantiven zuordnen: Bezugswort und Kongruenz erkennen. |
| U-B3-L51-10 | B3-L51-G1S-1, B3-L51-G1F-2 [mittel] | B3-L51-G1S-1, B3-L51-G1F-2, B3-L51-G1F-3 [mittel] | Teil (b) eigenes Motto aus lateinischen Komparativen bilden (Beschreibung knapp). |
| U-B3-L60-05 | B3-L60-G2S-2, B3-L60-G2F-1 [hoch] | B3-L60-G2S-2, B3-L60-G2F-1, B3-L60-G2S-1, B3-L60-G2F-2 [hoch] | quidam übersetzen (Erkennen) und Formen im anderen Numerus angeben (Bilden). |
| U-B3-L62-07 | B3-L62-GS-1, B3-L62-GS-2 [hoch] | B3-L62-GS-1, B3-L62-GS-2, B3-L62-GF-2 [hoch] | Präposition/Substantiv mit nd-Formen zusammenfügen: Gerundivum in KNG bilden. |
| U-B3-L64-05 | B3-L64-G1F-3, B3-L64-G1S-2 [mittel] | B3-L64-G1F-3, B3-L64-G1S-2, B3-L64-G1S-1 [mittel] | Sätze mit fieri übersetzen; Gegenstück zu G1S-2 (fit/factum est + ut). |
| U-B3-L64-06 | B3-L64-G1F-3, B3-L64-G1S-2 [mittel] | B3-L64-G1F-3, B3-L64-G1S-2, B3-L64-G1S-1 [mittel] | Text mit fieri übersetzen; Gegenstück zu G1S-2. |

## 5. e) Korrekturen (falsche Zuordnungen, zweifelhafte Zusatzziele)

Die vier Fälle "vorhandene Zuordnung falsch" der Stichprobe stehen hier: U-B1-Z61-13, U-B2-Z40-42-01, U-B3-L68-06, U-B3-Z55-58-09. Zweifelhafte Zusatzziele, denen ich zustimme: U-B1-L08-05, U-B1-L05-11, U-B3-Z64-68-07 (entfernt) und U-B1-L03-07 (ergänzt). U-B3-Z51-54-13 (Ausweichziel ersetzt) gehört zu f).

| uebung_id | alt | neu | Grund |
|---|---|---|---|
| U-B1-Z61-13 | B1-L06-G1S-1, B1-L06-W [mittel] | B1-L06-G1S-1, B1-L08-W [mittel] | licet steht im Wortschatz der L8 (woerter.json/lemmata.json), nicht in L6. |
| U-B2-Z40-42-01 | - [niedrig] | B2-L39-W, B2-L40-W, B2-L42-W [mittel] | Wortfeld Wissen/Erkennen: noscere (L39), cernere (L40), reperire (L42). |
| U-B3-Z51-54-13 | B3-L54-G3S-3 [mittel] | B2-L45-GESCHAFFT-1 [mittel] | Wiederholung der Konjunktiv-Tempora aus Band 2 (L45); die Ausweichzuordnung L54-G3S-3 trägt die Beschreibung nicht (G3S-3 ist über Z51-54-07 weiter geübt). |
| U-B3-Z55-58-09 | - [niedrig] | B3-L55-W, B3-L57-W, B1-L10-W [hoch] | Mehrdeutig: excedere (L55), continere (L57), convenire (B1 L10). |
| U-B3-L68-06 | B3-L68-W [mittel] | B3-L61-W, B1-L13-W [hoch] | animus gehört zu B1 L13, anima zu L61; im Wortschatz L68 stehen beide nicht. |
| U-B1-L03-07 | B1-L03-G2F-2, B1-L03-G2S-1 [hoch] | B1-L03-G2F-2, B1-L03-G2S-1, B1-L03-G2F-1 [hoch] | Unsinnige Sätze durch Korrektur des Kasus (Akkusativ bilden) sinnvoll machen; G2F-2 bleibt plausibel (mehrdeutige Endungen), Akkusativbildung fehlte. |
| U-B1-L08-05 | B1-L08-G1F-1, B1-L08-G2S-1 [hoch] | B1-L08-G1F-1 [hoch] | Reine Bildeübung (Ablativ bilden); Funktionsziel über die Frage wird kaum geübt. |
| U-B1-L05-11 | B1-L05-W, B1-L05-G2F-1 [mittel] | B1-L05-W [mittel] | Szene mit vorgegebenen Wörtern: Beschreibung nennt kein Grammatikziel, esse nur geraten. |
| U-B3-Z64-68-07 | B3-L66-G1F-1, B3-L66-G1F-2 [hoch] | B3-L66-G1F-1 [hoch] | Relativpronomina nur auswählen und bestimmen; "bilden" wird nicht verlangt. |

## 6. d) Status der 67 Ziele ohne Übung aus der Stichprobe

Ergänzt (36): 
B1-L01-G2F-1 <- L01-02; B1-L02-G3F-2 <- L02-08; B1-L08-G1S-1 <- L08-07; B1-L18-G1F-1 <- L18-03; B1-L20-G2F-1 <- L20-04; B2-L27-G1Sa-2 <- L27-07; B2-L28-G+S-3 <- L28-09; B2-L28-G2F-3 <- L28-06; B2-L29-G2F-1 <- L29-06; B2-L31-G1S-1 <- L31-05; B2-L31-GESCHAFFT-1 <- L31-06; B2-L34-G1S-3 <- L34-03; B2-L34-G2S-3 <- L34-05; B2-L35-GS-3 <- L35-05, L35-07; B2-L36-G1S-3 <- L36-10; B2-L36-G2F-3 <- L36-07; B2-L39-G1S-4 <- L39-04; B2-L39-G2S-3 <- L39-06; B2-L40-G1S-1 <- L40-03; B2-L42-G1S-3 <- L42-05; B2-L43-WHS-3 <- L43-03; B2-L44-G1S-3 <- L44-03; B2-L45-G1S-3 <- Z45-50-08; B2-L45-G2Sa-2 <- L45-07; B2-L45-G2Sb-1 <- L45-07; B2-L46-G2S-1 <- L46-05; B2-L46-G2S-3 <- L46-05; B2-L47-G1F-2 <- L47-02; B2-L47-G1S-3 <- L47-07; B2-L50-WH2S-1 <- L50-04; B2-L50-WH2S-3 <- L50-02; B3-L51-G1F-3 <- L51-10; B3-L60-G2F-2 <- L60-05; B3-L60-G2S-1 <- L60-05; B3-L62-GF-2 <- L62-07; B3-L64-G1S-1 <- L64-05, L64-06


Abgelassen (31), jeweils mit Begründung:

- B1-L01-G3S-1: Gruppe A: U-B1-L01-03 nennt Subjekt/Prädikat bestimmen nicht (Sprechblasen übersetzen und zuordnen).
- B1-L02-G+S-1: Gruppe D: Zusatzstoff, keine Übungsbeschreibung der L2 nennt Apposition.
- B1-L02-G+S-2: Gruppe D: wie G+S-1.
- B1-L04-G2F-3: Gruppe C: Betonung der Infinitive, in keiner Beschreibung genannt (Lautlehre).
- B1-L05-G2S-1: Gruppe E: keine Beschreibung der L5 nennt Prädikatsnomen/Apposition.
- B1-L05-G2S-3: Gruppe A: U-B1-L05-06 ("Formen von esse bilden und übersetzen") nennt "es gibt" nicht.
- B1-L08-G1S-2: Gruppe E: keine Beschreibung nennt Satzglieder/Satzgliedteile.
- B1-L08-G+F-1: Gruppe D: Zusatzstoff Neutra, keine Beschreibung der L8 nennt sie.
- B1-L08-G+F-2: Gruppe D: wie G+F-1.
- B1-L10-G1F-3: Gruppe B: U-B1-L10-03 nennt nur "Personalpronomina heraussuchen", mēcum-Bildung wird nicht genannt.
- B1-L12-G2F-3: Gruppe C: drei Arten des Attributs, in keiner Beschreibung genannt.
- B2-L32-GESCHAFFT-1: Gruppe C: Zusammenfassung (PC-Bonbon); keine Beschreibung der L32 nennt das Verfahren.
- B2-L33-G1S-3: Gruppe B: U-B2-L33-04 nennt nur Partizipien/Bezugswörter nennen und übersetzen; Relativsatz bilden wird nicht verlangt (Übersetzen mit Relativsatz ist G1S-2).
- B2-L34-GESCHAFFT-1: Gruppe C: Zusammenfassung, durch G1S/G2S der L34 mitgeübt.
- B2-L37-G2S-3: Gruppe B: U-B2-L37-04 nennt Subjunktionen ersetzen/ordnen, kein quod-Satz-Bilden.
- B2-L37-GESCHAFFT-2: Gruppe C: Zusammenfassung, durch die übrigen Übungen der L37 mitgeübt.
- B2-L38-G2S-3: Gruppe E: U-B2-L38-05 nennt final ut/ne, nicht nē nach Verben des Fürchtens.
- B2-L40-G2S-3: Gruppe E: U-B2-L40-05 nennt Bestimmen/Übersetzen, kein Passiv umformen.
- B2-L44-G2S-3: Gruppe B: U-B2-L44-05 betrifft das Lateinische (Partizipien durch nominale Ausdrücke ersetzen), die deutsche Formulierung wird nicht genannt.
- B2-L44-GESCHAFFT-2: Gruppe C: Zusammenfassung, durch die übrigen Übungen der L44 mitgeübt.
- B2-L45-G1F-3: Gruppe E: keine Beschreibung nennt mehrdeutige Formen.
- B2-L45-G2Sa-3: Gruppe B: U-B2-L45-05 wählt unpassende Form (Erkennen), kein Nebensatztempus wählen.
- B2-L45-G2F-3: Gruppe B: wie G2Sa-3, Beschreibung nennt Erschließen aus dem Zusammenhang nicht.
- B2-L48-WH1S-3: Gruppe E: keine Beschreibung nennt Nebensatzanschluss wählen.
- B2-L50-WH2F-2: Gruppe B: U-B2-L50-03/-04 bilden Adjektiv-Formen bzw. ordnen Substantive; Kasusform aus dem Stamm bilden wird nicht genannt.
- B2-L50-WH2F-3: Gruppe E: keine Beschreibung nennt die Aufgabe des Kasus im Satz.
- B3-L54-G1F-2: Gruppe B: U-B3-L54-03 wählt den Infinitiv aus (Erkennen); Bilden wird nicht genannt.
- B3-L57-G2F-2: Gruppe E: keine Beschreibung nennt sī quid.
- B3-L59-G2F-2: Gruppe E: keine Beschreibung nennt die drei Partizipien eines Deponens nennen.
- B3-L63-GESCHAFFT-1: Gruppe C: Zusammenfassung (vier Dativfunktionen), keine Beschreibung der L63 nennt sie.
- B3-L67-GESCHAFFT-1: Gruppe C: Zusammenfassung der Konjunktiv-Funktionen, durch G1S/G2S der L67 mitgeübt.

## 7. e) Zweifelhafte Zusatzziele, die ich nicht geändert habe

- U-B1-L12-05 (L12-G2F-2): Randkennungs-Übung, Ziele der Randkennung bleiben.
- U-B1-L02-07 (L02-G1F-1): Beschreibung ("Küchenstreit-Text übersetzen, Textveränderung bei anderem Subjekt, Lücke ergänzen") entscheidet weder für noch gegen Vokativ; unverändert.
- U-B2-Z26-30-12 (L30-G1F-2): PPP zu Fremdwörtern nennen setzt PPP-Bildung aus Stammformen voraus (G1F-2 nennt unregelmäßige PPP aus Stammformen); plausibel, unverändert.
- U-B1-L03-07 (L03-G2F-2): bleibt (mehrdeutige Endungen), aber L03-G2F-1 ergänzt (siehe Abschnitt 5).
- Fälle "meine falsch" des Prüfers (U-B1-L13-06, U-B1-L20-06, U-B1-L01-07, U-B3-L56-05): nicht angefasst; U-B1-L01-07 bleibt ohne Ziel (Grund methode).


## 8. f) vorschlag_neue_ziele (keine Ziele erfunden)

Übungen mit `grund_ohne_ziel` = ziel_fehlt_im_bestand: U-B1-L25-09, U-B1-Z87-03, U-B2-Z26-30-04, U-B2-Z26-30-11, U-B3-L54-08, U-B3-Z51-54-08, U-B3-Z51-54-15, U-B3-Z55-58-07, U-B3-Z64-68-02.

| Nr | Was geübt wird | Übungen | Lektion, in die das Ziel sachlich gehört |
|---|---|---|---|
| 1 | Fremd-/Lehnwörter auf lateinische Wörter (Wortstamm, Präfix, PPP) zurückführen und erklären | U-B1-L25-09, U-B1-Z87-03, U-B2-Z26-30-11, U-B2-Z36-39-02 (Teil), U-B2-Z36-39-12 (Teil a), U-B3-Z51-54-08, U-B3-Z51-54-15, U-B3-Z55-58-07, U-B3-Z64-68-02 | je Band ein Ziel: B1 ab L10 (erste Fremdwort-Übungen U-B1-L10-01, U-B1-L18-02), B2 ab L26, B3 ab L51 |
| 2 | Wortarten bestimmen und unterscheiden | U-B2-Z26-30-04, U-B1-L07-02 (dort methode), vermutlich U-B3-Z51-54-09 (dort beschreibung_zu_duenn) | B1 L7, Wiederholung B2 L26-30 |
| 3 | Adverbien, Konjunktionen, Präpositionen den Sinnrichtungen Zeit, Ort, Grund, Art und Weise zuordnen | U-B1-Z87-12 Teil (b) (hat nur Wortschatz-Bereich) | B1 L11-15 (L24-G1S-1 liegt später, nicht zugelassen) |
| 4 | dum mit Konjunktiv (Proviso) | U-B3-Z64-68-13 Teil (hat nur L65-G1F-1/-2 für oderint) | B3 L65-67 |
| 5 | Relativsatz ohne Bezugswort schon in L54 (Hinweis H) | U-B3-L54-08 | B3 L54 als Vorgriff; L68-G1S-1/-2 liegen nach L54 |
| 6 | Redewendungen, die man nicht wörtlich übersetzen kann (Sprachvergleich) | U-B1-Z87-15 (sonstiges), U-B1-Z87-11 (nur Wortschatz-Bereich) | B1 L11-15, niedrige Priorität |

Meta-Hinweis: Reine Textverständnis-Übungen (Inhalt erfassen, Personen zuordnen, wahr/falsch, Zitate auswerten) haben im Bestand keine Ziel-Art; sie stehen als `sonstiges` (14 Übungen). Ob eine Ziel-Art "Textverständnis" gewünscht ist, entscheidet der Projektleiter.

## 9. Wo ich unsicher bin

- Die Übungsbeschreibungen sind knapp (Buchtext nicht vorhanden). Alle 61 neuen/ergänzten Einträge der Sicherheit mittel sind Lesarten der Beschreibung, keine Buchprüfung.
- Die "bilden"-Ziele (-3/-4: deutsche Formulierung wählen/bilden) habe ich nur ergänzt, wenn die Beschreibung eine Formulierungs-, Ergänzungs- oder Auswahlaufgabe nennt; reines "Text übersetzen" reichte nicht.
- Wortschatz-Bereiche (25 Einträge): die Übung wiederholt erkennbar den Wortschatz des Abschnitts, die einzelnen Wörter sind nicht bekannt.
- U-B2-Z36-39-13 und U-B2-Z36-39-04: Kasus-/Deklinationsteil nur grob durch L26-GESCHAFFT-1 gedeckt.
- U-B2-L45-07 (L45-G2Sa-2, G2Sb-1) und U-B3-L51-10 (L51-G1F-3): Beschreibung knapp, vertretbar, nicht belegt.
