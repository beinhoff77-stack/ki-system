# -*- coding: utf-8 -*-
"""Fassung 8, Teil C: Teilkarten-Spezifikation (aus 1785/1786), regel_offen-Angaben.
TS[id] = Liste von Karten: dict(t=Titel, src=Nr der Vorschlagskarte (1-basiert), ops=[...], d='tabelle' (optional)).
Vorgehen im Bau: Vorschlagskarte nehmen, alle Teilersetzungen des Gesamttextes (A/B) automatisch anwenden, dann ops.
ops: ('R',alt,neu) | ('DEL',text) | ('APPEND',text) | ('PREPEND',text) | ('KEEP_BEFORE',marke) | ('KEEP_FROM',marke) | ('PART',k) (Split an Zeilenumbruch)"""
T = 'tabelle'
TS = {}
TS['G-B1-L01-G2F'] = [
 dict(t='Nomen, Substantiv und Deklination', src=1),
 dict(t='Der Bauplan eines Substantivs', src=2),
 dict(t='Nominativ Singular: a- und o-Deklination', src=3),
 dict(t='Artikel und Genus', src=4, ops=[('DEL','Wichtig: Entscheidend ist die Endung, sie verrät dir Kasus, Numerus und oft das Genus. ')]),
]
TS['G-B1-L04-G2F'] = [
 dict(t='Konsonantische Konjugation mit kurzem i', src=1),
 dict(t='Der Imperativ', src=2),
 dict(t='Konjugation erkennen, Betonung', src=3, d=T),
 dict(t='Verwechslungsfallen und Selbsttest', src=4, ops=[('R','Geschafft!: Damit sind fünf Verbtypen komplett','Selbsttest: Damit sind fünf Verbtypen komplett. Kannst du jedem Verbtyp sein Beispiel zuordnen?')]),
]
TS['G-B1-L05-G2S'] = [
 dict(t='esse als Bindewort (Kopula)', src=1),
 dict(t='esse als Vollverb', src=2),
 dict(t='Attribut oder Prädikatsnomen', src=3, ops=[('DEL','Geschafft!: ')]),
]
TS['G-B1-L13-G2F'] = [
 dict(t='Perfektstamm bei der konsonantischen Konjugation', src=1),
 dict(t='Stammformen lesen', src=2, d=T),
 dict(t='esse und posse', src=3, d=T),
]
TS['G-B1-L15-G2F'] = [
 dict(t='Dehnungsperfekt', src=1),
 dict(t='Perfekt ohne Veränderung des Stammes', src=2),
 dict(t='Geschafft: alle Perfektarten', src=3, d=T),
]
TS['G-B1-L17-G1S'] = [
 dict(t='Was ist ein AcI?', src=1),
 dict(t='Wann steht ein AcI?', src=2),
 dict(t='Übersetzen und unterscheiden', src=3),
 dict(t='Zeitverhältnis: Gleichzeitigkeit', src=4),
]
TS['G-B1-L19-G1F'] = [
 dict(t='Drei Gruppen: ein-, zwei- und dreiendig', src=1, d=T),
 dict(t='Kongruenz und Endungen', src=2),
 dict(t='Drei typische Endungen', src=3, ops=[('DEL',' Bei den Adjektiven der kons. Deklination merkst du dir also drei Besonderheiten: Ablativ Singular -ī, Genitiv Plural -ium, Nom./Akk. Plural Neutrum -ia.')]),
 dict(t='Lernform und Überblick', src=4),
]
TS['G-B1-L20-G1S'] = [
 dict(t='Possessivpronomina im Lateinischen', src=1),
 dict(t='Reflexiv oder nicht?', src=2),
 dict(t='Lateinisch genauer: suus oder eius', src=3),
]
TS['G-B1-L22-G1F'] = [
 dict(t='Plusquamperfekt Aktiv', src=1),
 dict(t='-erant und -ērunt im Vergleich', src=2),
 dict(t='Weitere Formen: velle, nōlle, mālle, īre', src=3, d=T),
]
TS['G-B1-L23-G1F'] = [
 dict(t='Futur I der i- und konsonantischen Konjugation', src=1),
 dict(t='Formen von agere und capere', src=2, d=T),
 dict(t='esse und posse', src=3, d=T),
 dict(t='velle, nōlle, mālle und īre', src=4, d=T),
]
TS['G-B1-L24-G1S'] = [
 dict(t='Beiordnung und Unterordnung', src=1),
 dict(t='Adverbialsatz und Sinnrichtungen', src=2, d=T),
 dict(t='dum und postquam: Zeitverhältnis', src=3),
 dict(t='Nebensätze erkennen', src=4),
]
TS['G-B1-L24-G2S'] = [
 dict(t='Futur II', src=1),
 dict(t='Alle Tempora im Überblick', src=2, d=T),
]
TS['G-B2-L27-G2F'] = [
 dict(t='Imperfekt Passiv', src=1),
 dict(t='Futur I Passiv: a- und e-Konjugation', src=2),
 dict(t='Futur I Passiv: i- und konsonantische Konjugation', src=3, d=T),
]
TS['G-B2-L29-G1S'] = [
 dict(t='Substantiv als Prädikativum', src=1, ops=[('DEL',' Bei prīmus und ūnus passt oft „als Erster“ oder „als Einziger“.')]),
 dict(t='Adjektiv als Prädikativum', src=2, ops=[('APPEND',' Bei prīmus und ūnus passt oft „als Erster“ oder „als Einziger“.')]),
]
TS['G-B2-L29-G2F'] = [
 dict(t='11 bis 19', src=1, d=T),
 dict(t='Zehner von 20 bis 90', src=2, d=T),
 dict(t='Hunderter', src=3, ops=[('PART',0),('R','100 bis 2000:','100 bis 999:')]),
 dict(t='1000, 2000 und 2359', src=3, ops=[('PART',1)]),
]
TS['G-B2-L30-G1F'] = [
 dict(t='PPP bilden', src=1),
 dict(t='Unregelmäßiges PPP und Stammformen', src=2),
 dict(t='Das PPP als Adjektiv', src=3, d=T),
]
TS['G-B2-L32-G1S'] = [
 dict(t='Das PC als Attribut', src=1),
 dict(t='Vorzeitigkeit und Wortstellung', src=2),
 dict(t='Wörtlich oder als Relativsatz', src=3),
]
TS['G-B2-L32-G2S'] = [
 dict(t='PC als Adverbiale', src=1),
 dict(t='Zeit oder Grund?', src=2),
 dict(t='Hat das Partizip ein Bezugswort?', src=3, ops=[('APPEND',' Übe die Übersetzung jetzt am Beispiel mit Carneades.')]),
]
TS['G-B2-L34-G2S'] = [
 dict(t='Beiordnung', src=1),
 dict(t='Präpositionalausdruck', src=2),
 dict(t='Ablativ der Empfindung', src=3, d=T),
]
TS['G-B2-L35-WHF'] = [
 dict(t='Zeiten aus dem Präsensstamm', src=1, d=T, ops=[('R',' Personalendungen aktiv:','\nPersonalendungen aktiv:')]),
 dict(t='Zeiten aus dem Perfektstamm (Aktiv)', src=2, ops=[('R','Zeiten aus dem Perfektstamm (Aktiv) und dem PPP (Passiv) werden','Zeiten aus dem Perfektstamm (Aktiv) werden'),('R',' Endungen -ō/-m','\nEndungen -ō/-m')]),
 dict(t='Passiv mit dem Partizip Perfekt Passiv (PPP)', src=3, d=T, ops=[('PREPEND','Die Zeiten des Passivs aus dem PPP werden in allen Konjugationen gleich gebildet. ')]),
]
TS['G-B2-L36-G2F'] = [
 dict(t='Konjunktiv Plusquamperfekt Aktiv', src=1),
 dict(t='Konjunktiv Plusquamperfekt Passiv', src=2, ops=[('KEEP_BEFORE',' Zum Abschluss die drei Modi')]),
 dict(t='Die drei Modi', src=2, ops=[('KEEP_FROM','Zum Abschluss die drei Modi')]),
]
TS['G-B2-L38-G1S'] = [
 dict(t='Wunsch und Aufforderung mit ut oder nē', src=1),
 dict(t='Absicht mit ut oder nē', src=2),
 dict(t='Folge mit ut oder ut nōn', src=3),
]
TS['G-B2-L43-GS'] = [
 dict(t='Aufbau des Ablativus absolutus', src=1),
 dict(t='Unterschied zum PC', src=2),
 dict(t='Übersetzen, Sinnrichtung, Zeitverhältnis', src=3),
 dict(t='Zusätze und aktive Übersetzung', src=4),
]
TS['G-B3-L51-G1F'] = [
 dict(t='Die drei Steigerungsstufen', src=1),
 dict(t='Komparativ', src=2, ops=[('R','Komparativ: Man setzt','Man setzt')]),
 dict(t='Superlativ', src=3, d=T, ops=[('R','Superlativ: Meist hängst du','Meist hängst du')]),
]
TS['G-B3-L53-WHS'] = [
 dict(t='Passivformen mit dem Partizip Perfekt Passiv (PPP)', src=1, d=T, ops=[('KEEP_BEFORE',' Zeitverhältnisse der Partizipien:')]),
 dict(t='Zeitverhältnisse der Partizipien', src=1, ops=[('KEEP_FROM','Zeitverhältnisse der Partizipien:')]),
 dict(t='Attribut und Adverbiale', src=2),
 dict(t='Übersetzungsarten', src=3),
]
TS['G-B3-L68-G2S'] = [
 dict(t='Verschränkter Relativsatz mit AcI', src=1),
 dict(t='Übersetzungsmöglichkeiten beim AcI', src=2, ops=[('PREPEND','Beispiel: Legite philosophōs antīquōs, quōs dē nātūrā hūmānā bene cōgitāvisse scīmus – „Lest die alten Philosophen, von denen wir wissen, dass sie gut über die menschliche Natur nachgedacht haben.“ ')]),
 dict(t='Verschränkung mit dem Ablativus absolutus', src=3),
 dict(t='Ablativ des Vergleichs und freier Hauptsatz', src=4),
]

# Hinweise je Schritt (Teilkarten): Dinge, die ChatGPT verlangt, die aber nicht ohne neuen Inhalt umsetzbar sind
TEIL_HINWEIS = {
 'G-B1-L15-G2F': 'Karte 3: Übersicht der sechs Perfektarten mit je einem Beispiel als Tabelle darstellen (1785); Beispiele je Art nicht ergänzt.',
 'G-B1-L24-G1S': 'Karte 2: die vier bisherigen Sinnrichtungen (kausal, konditional, konzessiv, temporal) als Tabelle (1785).',
 'G-B2-L38-G1S': 'Zusätzlich verlangt 1786 eine Wiederholungstabelle Sinn / positiv / negativ (Wunsch, Final, Konsekutiv); nicht erfunden, App-Aufgabe. Karte 1 bleibt ein Fragment (nē ... parceret), bis der Druck vorliegt.',
 'G-B3-L51-G1F': 'Karte 3: Vergleichstabelle mit -ior/-ius, -issimus und -rimus (1786); nicht erfunden, App-Aufgabe.',
 'G-B3-L53-WHS': 'Karte 1: Tabelle mit ausgeschriebenen Zeiten und Modi (1785); "PC und Ablativus absolutus auch einzeln erläutern" (1786) nicht umgesetzt (neuer Inhalt).',
 'G-B2-L34-G2S': 'Karte 3: weitere Beispiele als Tabelle (1786); die Formentabelle des Schritts (timōre impulsus, īrā mōtus, amōre incēnsus) liefert sie.',
 'G-B1-L04-G2F': 'Karte 3: Verbtypen einmal tabellarisch; Karte 4 als Selbsttest ohne Wiederholung der Tabelle (1786).',
}

# regel_offen: am_druck_pruefen (Hinweis je Schritt) - Druckpruefliste 1787/1788 und ChatGPT-Ersaetze mit Druckvorbehalt
AM_DRUCK = {
 'G-B1-L04-G2F': 'cupĕre/cupiō: Regeltext jetzt „konsonantische Konjugation mit kurzem i“; die Formentabelle (Feld formen) und regel_alt tragen noch „kons. Konj. (ī)“; am Druck Makron/Breve/Punkt unterscheiden, bloßes i oder ĭ nicht zu ī normalisieren (1787).',
 'G-B1-L13-G1F': 'Betonungskasten S.208: vocāvimus, audīvimus, monuimus / vocāvērunt, audīvērunt, monuērunt; Akzente je Wort erfassen; „i von -imus kurz“ ist Ergänzung nach der Quantitätsregel (1787).',
 'G-B1-L23-G1F': 'S.231: Tabellenkopf „kons. Konj. (ī) (capere ...)“ bleibt in formen; capiēs mit kurzem i und langem ē (nicht capīēs) prüfen (1787).',
 'G-B2-L27-G1F': 'S.188: Tabellen „kons. Konj. (ī) Präsens Passiv“ (formen) unverändert; Klassenname im Regeltext „mit kurzem i“; capī hat die Infinitivendung -ī (1788).',
 'G-B2-L27-G2F': 'S.190: Randhinweis „agēris ↔ agēris“: erster Wert Präsens agĕris (U+0115), zweiter Futur agēris; ĕ, nicht ě (U+011B); Abgleich mit caperis/capiēris (1788).',
 'G-B2-L29-G1S': 'S.195: Randhinweis prīmus/ūnus „immer ein als“ im Druck; im Regeltext als häufige Übersetzung formuliert (1788).',
 'G-B2-L29-G2F': 'S.196: „cum duōbus mīlibus mīlitibus“ bleibt wie gedruckt; ChatGPT bevorzugt mīlitum; Endung -um/-ibus und mögliche Alternativangabe prüfen; 900: „nōn-gentēsimus“ (Regel) gegen „nongentēsimus“ (Tabellenzelle) auf Makron und Trennstrich prüfen (1788).',
 'G-B2-L32-G2S': 'S.203–204: Wo steht „PC ohne direktes Bezugswort“, welches Beispiel gehört zu Ü7? Philosophus ist Bezugswort von rogātus (1788).',
 'G-B2-L32-GESCHAFFT': 'S.204: „Carneadēs ab Athēniēnsibus missus in urbem Rōmam vēnit.“; prüfen, ob die sieben Schritte nur einmal gedruckt und doppelt zugeordnet sind (1788).',
 'G-B2-L36-G1F': 'S.211: „kons. Konjugation (ī)“ (Regeltext jetzt „mit kurzem i“, Tabellen unverändert), Moduszeichen -re-/-rē- nach Form unterscheiden, Reihe caperem ... caperent (1788).',
 'G-B2-L37-G1S': 'S.215: vollständigen Satz mit cōnspēxit und zugehöriger Subjunktion aufnehmen; gilt die Aussage nur für „sobald“? (1788).',
 'G-B2-L38-G1S': 'S.217: „nē ... parceret“ vollständig mit regierendem Verb, Dativobjekt, deutscher Übersetzung suchen; adeō nur im Merkteil neben tantus? (1788).',
 'G-B2-L43-GS': 'S.228: „Iocastā amante Oedipūs abdūcitur“, „nicht Teil des Satzes“, „niemals wörtlich oder als Relativsatz“; Definition ausdrücklich für den Typ mit Partizip? (1788).',
 'G-B2-L45-G1S': 'S.231: „tritt in der Regel in Nebensätzen auf“: einschränkender Kontext davor? (1788).',
 'G-B2-L45-G2Sa': 'S.232: wie G1S, Perfekt/Vorzeitigkeit (1788).',
 'G-B2-L45-G2F': 'S.232: -eri- in der Tabelle und Länge bei -eris/-erimus/-eritis abgleichen (1788).',
 'G-B2-L46-G1F': 'S.234: „unmittelbarer Nähe des Sprechers“ bei iste: Sprecher oder Angesprochener? (1788).',
 'G-B2-L47-G2S': 'S.236: „immer im Konjunktiv“ bei indirekten Fragen im Druck (1788).',
 'G-B2-L48-WH2F': 'S.237: „kons. und kons. (ī)“, Moduszeichen -rē, „ag-e-re-t, ag-e-rē-tur; cape-re-t, cape-rē-tur“, „agĕris <-> agēris“, Stammformen capere, capiō, cēpī, captum (1788).',
}

TABELLE = {
 'G-B1-L04-G2F': 'Verbtypen einmal tabellarisch (1785/1786); keine Tabelle erfunden.',
 'G-B1-L13-G2F': 'Stammformen: Tabelle mit Infinitiv, Präsens, Perfekt, Stamm und Bedeutung (1785).',
 'G-B1-L15-G2F': 'Übersicht aller sechs Perfektarten mit je einem Beispiel (1785).',
 'G-B1-L19-G1F': 'Tabelle mit den drei Geschlechtern (1785).',
 'G-B1-L22-G1F': 'Vier Formenreihen als echte Tabelle mit Übersetzung (1785).',
 'G-B1-L23-G1F': 'Sechs Personen tabellarisch (1785).',
 'G-B1-L24-G1S': 'Vier Sinnrichtungen als Tabelle (1785).',
 'G-B1-L24-G2S': 'Übersicht der sechs Zeiten mit Stamm und Verwendung, Infinitive gesondert (1785).',
 'G-B2-L27-G2F': 'Präsens und Futur zweispaltig (1786).',
 'G-B2-L29-G2F': 'Je Tabelle Grundzahl/Ordnungszahl (1786).',
 'G-B2-L30-G1F': 'Drei Beispiele als Tabelle mit Geschlecht (1786).',
 'G-B2-L34-G2S': 'Weitere Beispiele (Ablativ der Empfindung) als Tabelle (1786).',
 'G-B2-L35-WHF': 'Tabelle Konjugation × Tempus; Tabelle Zeit von esse → Ergebnis (1786).',
 'G-B2-L38-G1S': 'Wiederholungstabelle Sinn / positiv / negativ (1786).',
 'G-B3-L51-G1F': 'Vergleichstabelle -ior/-ius, -issimus, -rimus (1786).',
 'G-B3-L53-WHS': 'Passivformen als Tabelle mit ausgeschriebenen Zeiten und Modi (1785).',
}
FRAGMENT = {'G-B2-L38-G1S': 'Satz zu „nē ... parceret“ ist ein Fragment (1782), bis der Druck vorliegt.'}
