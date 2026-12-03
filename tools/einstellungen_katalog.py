# -*- coding: utf-8 -*-
"""Erzeugt aus den Daten dieser Datei: inhalte/plan/einstellungen-katalog.json und .md, inhalte/plan/einstellungen-bereiche.md
und ersetzt NUR den eingebetteten Katalog (<script id="katalog">) in inhalte/design/einstellungen/entwurf4/index.html.
Der übrige Entwurf (Info-Knopf, Blöcke, Stufen) wird nicht angefasst. Aufruf: python3 -I tools/einstellungen_katalog.py
Nur Dateien, keine Datenbank, kein App-Code. Stand: 4.12.2026, Berichtigungen laut Gegenprüfung 1403."""
import json, re, sys
from collections import OrderedDict
from pathlib import Path
G = {
 'besprechen': 'Besprechen',
 'ueben': 'Üben und Landung',
 'wiederholung': 'Wiederholung',
 'tests': 'Tests',
 'sterne': 'Sterne',
 'advent': 'Advent',
}
R = []
def E(k, gruppe, einstellbar, titel, erkl, typ=None, min=None, max=None, schritt=None, einheit='', std=None, heute=None,
      abh=None, wirkung=None, wirk_hinweis='', risiko=('niedrig',''), quelle=None, geschaetzt=False, unter=None, **extra):
    d = dict(schluessel=k, gruppe=gruppe, untergruppe=unter, einstellbar=einstellbar, titel=titel, erklaerung=erkl, typ=typ,
             min=min, max=max, schritt=schritt, einheit=einheit, standard=std, heutiger_wert=heute if heute is not None else std,
             abhaengigkeit=abh or [], wirkung_ab=wirkung, wirkung_hinweis=wirk_hinweis,
             risiko=risiko[0], risiko_grund=risiko[1], quelle=quelle or [], bereich_geschaetzt=geschaetzt)
    d.update(extra)
    R.append(d)
M = 'supabase/migrations/'
P = 'inhalte/plan/'
def H(bed, text, art='hart'): return dict(bedingung=bed, art=art, text=text)

# ---------------- BESPRECHEN ----------------
E('cockpit_fehler','besprechen','ja','Zu besprechen ab … Fehlern',
  'Ab so vielen Fehlern in den letzten Lerntagen steht eine Etappe im Cockpit unter „Zu besprechen“. Höher: nur deutliche Fälle stehen oben; niedriger: schon wenige Fehler fallen auf. Fehler im Flugtest zählen doppelt.',
  'zahl',1,10,1,'Fehler',2,wirkung='sofort',wirk_hinweis='Das Cockpit rechnet bei jedem Öffnen neu.',
  risiko=('niedrig','ändert nur, was der Lehrer oben sieht'),quelle=[M+'20261220_cockpit_s1.sql:83,195',P+'cockpit-schnittstelle.md'])
E('cockpit_lerntage','besprechen','ja','Zeitraum des Cockpits: letzte … Lerntage',
  'So viele Lerntage zurück werden Fehler im Cockpit gezählt. Länger: auch ältere Fehler bleiben sichtbar (auch bei längst Gelandetem); kürzer: nur Frisches zählt.',
  'zahl',3,60,1,'Lerntage',20,wirkung='sofort',wirk_hinweis='Das Cockpit rechnet bei jedem Öffnen neu.',
  risiko=('niedrig','ändert nur die Anzeige im Cockpit'),quelle=[M+'20261220_cockpit_s1.sql:84,195',P+'cockpit-schnittstelle.md (Tabelle „Einstellbare Regeln“)'],
  repo_standard=10, anmerkung='Im Repo war 10 als Standard dokumentiert; der Nutzer hat am 3.12.2026 20 festgelegt. Standard und „Zurücksetzen“ = 20.')
E('cockpit_nachpruefung_anzahl','besprechen','ja','Nachprüfung: so viele Aufgaben insgesamt',
  'Nach „Besprochen“ prüft die App mit so vielen Aufgaben nach (höchstens eine je Lerntag), ob die Etappe sitzt. Mehr: gründlicher, aber länger offen; weniger: schnelleres Urteil.',
  'zahl',1,10,1,'Aufgaben',3,abh=[H('cockpit_nachpruefung_richtig <= cockpit_nachpruefung_anzahl','Die geforderte Zahl richtiger Antworten darf nicht größer sein als die Zahl der Aufgaben.')],
  wirkung='sofort',wirk_hinweis='Das Ergebnis einer Nachprüfung wird beim Abruf gerechnet; laufende Nachprüfungen können dadurch kippen.',
  risiko=('mittel','kann laufende Nachprüfungen von „offen“ zu „bestanden“ oder „nicht bestanden“ drehen'),quelle=[M+'20261222_cockpit_s2.sql:140,319-323'])
E('cockpit_nachpruefung_richtig','besprechen','ja','Nachprüfung bestanden bei … richtigen Antworten',
  'So viele richtige Antworten braucht die Nachprüfung zum Bestehen. Höher: strenger; niedriger: schneller bestanden. Ist es nicht mehr erreichbar, kommt die Etappe wieder nach oben.',
  'zahl',1,10,1,'richtige',2,abh=[H('cockpit_nachpruefung_richtig <= cockpit_nachpruefung_anzahl','Nicht mehr richtige verlangen, als es Aufgaben gibt (der Server kappt sonst auf die Aufgabenzahl).')],
  wirkung='sofort',wirk_hinweis='Das Ergebnis wird beim Abruf gerechnet; laufende Nachprüfungen können kippen.',
  risiko=('mittel','entscheidet, wann eine besprochene Etappe als erledigt gilt oder wiederkommt'),quelle=[M+'20261222_cockpit_s2.sql:141,323'])
E('cockpit_nachpruefung_lerntage','besprechen','ja','Frist der Nachprüfung in Lerntagen',
  'Nach so vielen Lerntagen ab dem Besprechungstag gilt die Nachprüfung als „überfällig“ (sie bleibt trotzdem offen). Länger: mehr Zeit; kürzer: früher ein Hinweis an den Lehrer.',
  'zahl',3,60,1,'Lerntage',10,wirkung='sofort',risiko=('niedrig','ändert nur die Kennzeichnung „überfällig“'),quelle=[M+'20261222_cockpit_s2.sql:142,319'])
E('cockpit_nachpruefung_je_lerntag','besprechen','ja','Nachprüfungskarten je Lerntag: höchstens …',
  'So viele Etappen werden an einem Lerntag höchstens nachgeprüft. Mehr: Nachprüfungen sind schneller durch, verdrängen aber neue Aufgaben; weniger: ruhiger für das Kind.',
  'zahl',1,10,1,'Etappen',3,wirkung='nächster Lerntag',wirk_hinweis='Das Tagesbudget wird aus dem Ausgabe-Protokoll des laufenden Tages gezählt; heute schon Ausgegebenes bleibt.',
  risiko=('mittel','mehr Nachprüfungskarten verdrängen am selben Tag neue Aufgaben'),quelle=[M+'20261222_cockpit_s2.sql:143,387,421'])

# ---------------- ÜBEN UND LANDUNG ----------------
E('anwenden_pflicht','ueben','ja','Sachaufgabe zum Landen verlangen',
  'An: Eine Lernkarte gilt erst als gelandet, wenn das Kind mindestens eine Sachaufgabe gelöst hat (nur dort, wo es solche Übungen gibt). Aus: wie bisher.',
  'schalter',0,1,1,'',0,wirkung='nur neue Fälle',wirk_hinweis='Gilt nur für Karten, die noch nicht gelandet sind; Geschafftes wird nicht zurückgenommen.',
  risiko=('hoch','Kinder können Karten ohne passende Sachaufgabe nicht mehr landen; Vorrat an Sachaufgaben muss reichen'),
  quelle=[M+'20261203_ft_s_form_takt.sql:76-78',P+'form-takt.md (Regel 6)'])
E('form_jede','ueben','ja','Aufgabe in neuer Form: jede … Aufgabe',
  'Innerhalb einer Lernkarte kommt jede so-vielte Aufgabe in einer neuen Form (wenn eine ungelöste da ist). Kleiner: mehr Abwechslung; größer: seltener. 0 schaltet den Takt aus.',
  'zahl',0,10,1,'. Aufgabe',3,wirkung='sofort',wirk_hinweis='Gilt ab der nächsten Bordkarte.',geschaetzt=True,
  risiko=('niedrig','ändert nur die Reihenfolge der Aufgabenformen'),quelle=[M+'20261203_ft_s_form_takt.sql:74',P+'form-takt.md',
  'lernen.js:625'],anmerkung='0 = kein Takt (lernen.js:625). Die Obergrenze 10 ist geschätzt; 1 hieße „jede Aufgabe in neuer Form“.')
E('landung_sauber_fehler_max','ueben','ja','Saubere Landung: höchstens … Fehler',
  'Mit so vielen endgültigen Fehlern gilt eine Landung noch als „sauber“ (nicht „Sturmflug“). Höher: mehr Landungen zählen als sauber; niedriger: strenger. Hängt am Erlass von Wiederholungen.',
  'zahl',0,4,1,'Fehler',2,wirkung='nur neue Fälle',wirk_hinweis='Die Landungsart wird bei der Landung gespeichert; frühere Landungen ändern sich nicht.',geschaetzt=True,
  risiko=('mittel','steuert Abzeichen und – über „sauber gelandet“ – den Erlass von Wiederholungen'),quelle=[M+'20261120_ab_s_abschluss.sql:40,92-97'])
E('landung_sauber_mehr_max','ueben','ja','Saubere Landung: höchstens … Bordkarten mehr als nötig',
  'So viele Bordkarten über dem Ziel darf das Kind brauchen und trotzdem „sauber“ landen. Höher: großzügiger; niedriger: strenger.',
  'zahl',0,10,1,'Bordkarten',4,wirkung='nur neue Fälle',geschaetzt=True,risiko=('mittel','wie „Höchstens … Fehler“: beeinflusst Abzeichen und Erlass'),quelle=[M+'20261120_ab_s_abschluss.sql:41,93'])
E('landung_sauber_stufe_gesenkt_max','ueben','ja','Saubere Landung: Stufe höchstens … mal gesenkt',
  'So oft darf die Schwierigkeitsstufe während der Übung sinken (nach je zwei Fehlern in Folge), ohne dass die Landung ihre Auszeichnung „sauber“ verliert. 0: gar nicht.',
  'zahl',0,2,1,'mal',0,wirkung='nur neue Fälle',risiko=('mittel','wie die anderen Regeln der sauberen Landung'),
  quelle=[M+'20261120_ab_s_abschluss.sql:42,75-77,94'],anmerkung='Der Code senkt höchstens zweimal (v_st < 2); darum Obergrenze 2.')
E('landung_sauber_lerntage_max','ueben','ja','Saubere Landung: höchstens … Lerntage',
  'Optionale Zeitgrenze: Länger als so viele Lerntage bis zur Landung zählt nicht mehr als „sauber“. Heute keine Grenze („null“).',
  'zahl_oder_aus',1,30,1,'Lerntage',None,wirkung='nur neue Fälle',geschaetzt=True,risiko=('mittel','eine Grenze macht langsame, aber saubere Landungen zu „Sturmflug“'),
  quelle=[M+'20261120_ab_s_abschluss.sql:43,98'],anmerkung='null = keine Grenze; in der Maske als Schalter „Grenze“ plus Zahl.')
E('landung_wenig_fehler_max','ueben','ja','Landungs-Bonus „wenige Fehler“: bis … Fehler',
  'Bis zu so vielen Fehlern gibt die Landung den mittleren Sternebonus („wenig Fehler“); darüber den kleinen. Höher: mehr Kinder erhalten den mittleren Bonus.',
  'zahl',1,5,1,'Fehler',2,wirkung='nur neue Fälle',geschaetzt=True,risiko=('niedrig','verschiebt nur, welcher Sternebonus gilt'),
  quelle=[M+'20261122_fp_s_faire_punkte.sql:33,68-70'],abh=[H('landung_wenig_fehler_max <= 5','Mehr als fünf Fehler sollen nicht mehr als „wenig“ gelten (Vorschlag).','weich')])
E('verstehen_landung_an','ueben','ja','Landung erst mit Verstehens-Aufgabe',
  'An: Eine bisher nie gelandete Etappe landet erst, wenn das Kind eine Verstehens-Aufgabe richtig gelöst hat. „Nur Testkind“ zum Ausprobieren. Aus: wie bisher.',
  'schalter3',0,2,1,'',0,wirkung='nur neue Fälle',wirk_hinweis='Betrifft nur Etappen, die noch nicht gelandet sind.',
  risiko=('hoch','die App zeigt dieses Verhalten noch nicht an (im Repo „vtest-s2“ offen); ohne App-Teil kann ein Kind scheinbar „hängen“'),
  quelle=[M+'20261212_vtest_s.sql:133',P+'neuer-stil/server-schritt.md (Schalter, (c))'],anmerkung='In lernen.js kommt „verstehen“ nicht vor: die App-Seite fehlt noch.')
E('stufe3_nicht_schwer_an','ueben','ja','Zu leichte Stufe-3-Aufgaben zählen nicht als „schwer“',
  'An: 380 Aufgaben, die die Durchsicht als zu leicht gewertet hat, zählen nicht mehr als „die schwere Aufgabe“ für die Landung (Schutzregel: hat eine Etappe keine andere schwere Aufgabe, zählt jede). Aus: wie bisher.',
  'schalter',0,1,1,'',1,wirkung='nur neue Fälle',wirk_hinweis='Wirkt beim Buchen künftiger Antworten; schon gesetzte „schwer erfüllt“-Vermerke bleiben bis zum Wiederöffnen der Karte.',
  risiko=('mittel','Landungen werden später möglich als bisher bei Aufgaben der Liste'),quelle=[M+'20261223_stufe3_regel.sql:441',P+'stufe3-regel.md'],
  status='in_vorbereitung',anmerkung='Noch nicht in schule.regel eingespielt (Paket gebaut, nicht eingespielt). Standard 1 laut Plan; heutiger Wert: noch nicht vorhanden.')
R[-1]['heutiger_wert']=None
E('leitplanke','ueben','nein-technisch','(unbekannt) Leitplanke',
  'Wert mit dem Aufbau {"modus":"pflicht",…}. Weder in den Migrationen noch im App-Code oder in den Plänen gefunden; die Bedeutung ist nicht belegt.',
  'objekt',std={'modus':'pflicht','…':'Rest im Auftrag abgeschnitten'},quelle=['(kein Fundort im Repo)'],wirkung='unklar',
  risiko=('hoch','Bedeutung unbekannt'),begruendung='Kein Beleg im Repo; ein Objekt mit mehreren Feldern gehört nicht auf eine Elternseite. Erst klären, was die Leitplanke steuert.')

# ---------------- WIEDERHOLUNG ----------------
U1,U2,U3,U4,U5='Tägliche Runde','Mischkarten','Fehlerkarten','Wiederholungsstufen','Innere Regeln'
E('wdh_runde_max','wiederholung','ja','Tägliche Runde: höchstens … Aufgaben',
  'Obergrenze der Wiederholungsaufgaben, die das Kind an einem Tag bekommt (ab Klasse 7). Höher: Wiederholungsstau baut sich schneller ab, die Lernzeit wird länger.',
  'zahl',4,30,1,'Aufgaben',12,abh=[H('wdh_runde_max_bis_kl6 <= wdh_runde_max','Die Obergrenze bis Klasse 6 darf nicht größer sein.')],
  wirkung='nächster Lerntag',wirk_hinweis='Die Größe wird beim Anlegen der Tagesrunde festgelegt; die heutige Runde bleibt wie begonnen.',unter=U1,
  risiko=('mittel','verlängert oder verkürzt die tägliche Lernzeit spürbar'),quelle=[M+'20261122_wd_s_wiederholungen.sql:61,128-134',M+'20261128_wd5_staffel_drosseln.sql:43',P+'wd6-schnittstelle.md'])
E('wdh_runde_max_bis_kl6','wiederholung','ja','Tägliche Runde bis Klasse 6: höchstens … Aufgaben',
  'Wie oben, aber für Kinder bis Klasse 6. Niedriger: kürzere Runden für die Jüngeren.',
  'zahl',3,30,1,'Aufgaben',10,abh=[H('wdh_runde_max_bis_kl6 <= wdh_runde_max','Darf nicht über „Tägliche Runde: höchstens“ liegen.'),H('wdh_runde_min <= wdh_runde_max_bis_kl6','„Alles Fällige bis …“ darf nicht darüber liegen.')],
  wirkung='nächster Lerntag',unter=U1,risiko=('mittel','verlängert oder verkürzt die tägliche Lernzeit'),quelle=[M+'20261122_wd_s_wiederholungen.sql:62,131-134'])
E('wdh_runde_min','wiederholung','ja','Alles Fällige, wenn nur … Aufgaben fällig sind',
  'Sind höchstens so viele Wiederholungen fällig, kommen alle dran. Bei „Teiler 1“ (heute) hat der Wert keine Wirkung, weil ohnehin alle Fälligen bis zur Obergrenze kommen.',
  'zahl',0,12,1,'Aufgaben',6,abh=[H('wdh_runde_min <= wdh_runde_max_bis_kl6','Darf nicht über der Obergrenze bis Klasse 6 liegen.')],
  wirkung='nächster Lerntag',unter=U1,risiko=('niedrig','heute ohne Wirkung (Teiler = 1)'),quelle=[M+'20261122_wd_s_wiederholungen.sql:60,131-134',P+'wd6-schnittstelle.md (Z. 97)'])
E('wdh_runde_teiler','wiederholung','ja','Tagesrunde = Fälliges geteilt durch …',
  '1: alle fälligen Wiederholungen bis zur Obergrenze. 2 bis 5: nur die Hälfte bis ein Fünftel pro Tag (mindestens „Alles Fällige bis …“). Höher: kürzere Runden, der Stau bleibt länger.',
  'zahl',1,5,1,'',1,wirkung='nächster Lerntag',unter=U1,risiko=('mittel','5 war der frühere Wert; 1 baut Stau am schnellsten ab, verlängert aber die Runden'),
  quelle=[M+'20261128_wd5_staffel_drosseln.sql:43-51'],repo_standard=5,anmerkung='Frühere Werte laut Migration: 5 (WD-1), 2 („mildere Stufe“); heute 1 (Entscheidung A). Bereich 1–5 aus diesen dokumentierten Werten.')
E('wdh_gesetzt_je_lerntag','wiederholung','ja','Neu „gesetzte“ Etappen je Lerntag: höchstens …',
  'Etappen, die ohne eigene Übung als „kann das Kind schon“ gesetzt wurden, kommen höchstens so viele je Lerntag erstmals in die Wiederholung. Höher: schneller durch, aber mehr Wiederholungen am Tag.',
  'zahl',1,8,1,'Etappen',3,wirkung='unklar',wirk_hinweis='Wird in schule.wdh_staffel_tag gelesen; wann diese Funktion neu verteilt, ist nicht geprüft.',unter=U1,geschaetzt=True,
  risiko=('mittel','verteilt Wiederholungslast neu'),quelle=[M+'20261128_wd5_staffel_drosseln.sql:39-41',M+'20261122_wd_s4_nacharbeit_921.sql:123'])
E('wdh_nur_selbst','wiederholung','ja','Wiederholung zählt nur, wenn selbst richtig',
  'An: Eine Wiederholung ist nur bestanden, wenn sie im ersten Versuch ohne Tipp richtig war. Aus: auch mit Hilfe oder im zweiten Versuch.',
  'schalter',0,1,1,'',True,wirkung='sofort',wirk_hinweis='Gilt für neue Antworten.',unter=U4,risiko=('mittel','lockert oder verschärft, wann Wiederholungsstufen und Sterne vergeben werden'),
  quelle=[M+'20261122_wd_s3_frische_aufgaben.sql:35'])
E('wdh_test_arten','wiederholung','ja','Richtige Testaufgaben zählen als Wiederholung für …',
  'Eine richtige Testaufgabe (erster Versuch, ohne Tipp) bringt eine gelandete Etappe eine Wiederholungsstufe voran. Hier wählen, welche Tests das tun: Flugtest und Nachtragstest, Korrektur, Nachtest. Nichts gewählt: aus.',
  'liste_auswahl',std=['blocktest'],optionen=[dict(wert='blocktest',text='Flugtest und Nachtragstest'),dict(wert='korrektur',text='Korrektur'),dict(wert='nachtest',text='Nachtest')],
  wirkung='sofort',wirk_hinweis='Gilt für neue Testantworten.',unter=U4,risiko=('mittel','mehr Testarten = mehr übersprungene Wiederholungen'),
  quelle=[M+'20261217_wd6_wiederholung_gezielt.sql:123,102',P+'wd6-schnittstelle.md (Z. 51, 85)'])
E('misch_jede','wiederholung','ja','Mischkarte: beim Üben jede … Bordkarte',
  'Beim Üben ist jede so-vielte Bordkarte eine Mischkarte aus einer schon gelandeten Etappe (Klasse 7 und höher). Kleiner: mehr Mischkarten; größer: seltener.',
  'zahl',2,10,1,'. Bordkarte',4,wirkung='sofort',unter=U2,risiko=('niedrig','verändert nur den Mix der Übungskarten'),quelle=[M+'20261118_w176_t3_mischkarten.sql:21',M+'20261217_wd6_wiederholung_gezielt.sql (misch_takt)'])
E('misch_jede_bis_kl6','wiederholung','ja','Mischkarte bis Klasse 6: jede … Bordkarte',
  'Wie oben, aber für Kinder bis Klasse 6 (dort seltener, damit das Neue Vorrang hat).',
  'zahl',2,10,1,'. Bordkarte',6,wirkung='sofort',unter=U2,risiko=('niedrig','verändert nur den Mix der Übungskarten'),quelle=[M+'20261118_w176_t3_mischkarten.sql:22'])
E('misch_ab_gelandet','wiederholung','ja','Mischkarten erst ab … gelandeten Etappen im Flug',
  'Mischkarten erscheinen erst, wenn im aktuellen Flug so viele Etappen gelandet sind. 0: gleich von Anfang an. Höher: Mischkarten beginnen später.',
  'zahl',0,10,1,'Etappen',3,wirkung='sofort',unter=U2,risiko=('niedrig','verändert nur, wann Mischkarten anfangen'),quelle=[M+'20261118_w176_t3_mischkarten.sql:23'])
E('fehlerkarten_an','wiederholung','ja','Fehler-Bordkarten bevorzugt wiederholen',
  'An: Aufgaben, die das Kind falsch hatte, kommen in der Wiederholung und als Mischkarte bevorzugt wieder – bis es sie selbst richtig löst. „Nur Testkind“ zum Ausprobieren. Aus: wie bisher.',
  'schalter3',0,2,1,'',1,wirkung='sofort',unter=U3,risiko=('mittel','verändert die Auswahl der Wiederholungs- und Mischkarten für alle Kinder'),
  quelle=[M+'20261210_fb_s_fehlerkarten.sql:99',P+'fehlerkarten.md (Z. 52, 57)'],repo_standard=0,anmerkung='Beim Einspielen war der Schalter 0 (aus); heute 1 (an).')
E('fehlerkarten_max','wiederholung','ja','Fehlerkarte: höchstens … Mal hintereinander bevorzugt',
  'So oft kommt eine Fehlerkarte bevorzugt zurück, solange das Kind sie nicht selbst löst; danach läuft die normale Auswahl. 0: nie bevorzugt. Höher: hartnäckigeres Nachfassen, aber auch Frust.',
  'zahl',0,6,1,'Mal',3,wirkung='sofort',unter=U3,geschaetzt=True,risiko=('mittel','zu hohe Werte lassen dieselbe schwere Aufgabe immer wiederkehren'),
  quelle=[M+'20261210_fb_s_fehlerkarten.sql:101',P+'fehlerkarten.md (Z. 54)'],anmerkung='Der Server erlaubt 0–20; hier vorsichtig 0–6 vorgeschlagen.')
# innere
BG='Innere Regel (Sperrfrist, Stau-Takt oder Erlass): bleibt laut Entscheidung des Nutzers außen vor.'
E('wdh_sperre_lerntage','wiederholung','nein-innere-Regel','Sperre für frisch beantwortete Aufgaben',
  'Eine Aufgabe, die in den letzten Lerntagen beantwortet wurde, kommt nicht wieder (heute 3 Lerntage).','zahl',std=3,unter=U5,quelle=[M+'20261122_wd_s3_frische_aufgaben.sql:36,44'],wirkung='sofort',begruendung=BG+' Sperrfrist: schützt davor, Antworten aus dem Kopf von gestern zu wiederholen.',risiko=('hoch','würde Wiederholung entwerten'))
E('misch_jede_stau','wiederholung','nein-innere-Regel','Stau-Takt: Mischkarte jede n-te Bordkarte',
  'Bei Wiederholungsstau kommt häufiger eine Mischkarte (heute jede 3.).','zahl',std=3,unter=U5,quelle=[M+'20261217_wd6_wiederholung_gezielt.sql:120'],wirkung='sofort',begruendung=BG+' Stau-Takt.',risiko=('mittel','Stau-Abbau'))
E('misch_stau_ab','wiederholung','nein-innere-Regel','Stau-Takt: ab wie viel Überhang Stau gilt',
  'Ab welchem Überhang an fälligen Wiederholungen der Stau-Takt greift (heute 0).','zahl',std=0,unter=U5,quelle=[M+'20261217_wd6_wiederholung_gezielt.sql:121'],wirkung='sofort',begruendung=BG+' Stau-Takt.',risiko=('mittel','Stau-Abbau'))
E('misch_ab_stau','wiederholung','nein-innere-Regel','Stau-Takt: Mischkarten schon ab … gelandeten Etappen',
  'Bei Stau beginnen Mischkarten früher (heute 0).','zahl',std=0,unter=U5,quelle=[M+'20261217_wd6_wiederholung_gezielt.sql:122'],wirkung='sofort',begruendung=BG+' Stau-Takt.',risiko=('mittel','Stau-Abbau'))
E('wdh_erlass_direkt','wiederholung','nein-innere-Regel','Erlass nach direkter Landung',
  'Wie viele Wiederholungen nach direkter Landung und bestandener erster Wiederholung entfallen (heute 2).','zahl',std=2,unter=U5,quelle=[M+'20261217_wd6_wiederholung_gezielt.sql:124',P+'wd6-schnittstelle.md (Abschnitt 7)'],wirkung='nur neue Fälle',begruendung=BG+' Erlass.',risiko=('hoch','Gelerntes würde zu früh nicht mehr wiederholt'))
E('wdh_erlass_sauber','wiederholung','nein-innere-Regel','Erlass nach sauberer Landung',
  'Wie viele Wiederholungen nach sauberer Landung entfallen (heute 1).','zahl',std=1,unter=U5,quelle=[M+'20261217_wd6_wiederholung_gezielt.sql:125'],wirkung='nur neue Fälle',begruendung=BG+' Erlass.',risiko=('hoch','Gelerntes würde zu früh nicht mehr wiederholt'))
E('wdh_erlass_sterne','wiederholung','nein-innere-Regel','Erlass: Sterne für erlassene Wiederholungen',
  'Ob für erlassene Wiederholungen die Wiederholungs-Sterne gutgeschrieben werden (heute an).','schalter',std=1,unter=U5,quelle=[M+'20261217_wd6_wiederholung_gezielt.sql:100',P+'wd6-schnittstelle.md (Z. 154)'],wirkung='nur neue Fälle',begruendung=BG+' Teil des Erlasses; im Plan als „Vorschlag und Standard“ entschieden.',risiko=('mittel','Sternegerechtigkeit'))
E('wdh_spruenge_max','wiederholung','nein-innere-Regel','Erlass: Obergrenze übersprungener Wiederholungen',
  'Wie viele Wiederholungen je Landung insgesamt übersprungen werden dürfen (heute 2).','zahl',std=2,unter=U5,quelle=[M+'20261217_wd6_wiederholung_gezielt.sql:126',P+'wd6-schnittstelle.md (Z. 142)'],wirkung='nur neue Fälle',begruendung=BG+' Erlass.',risiko=('hoch','Gelerntes würde zu früh nicht mehr wiederholt'))
E('fehlerkarten_pause_lerntage','wiederholung','nein-innere-Regel','Fehlerkarten: Pause nach dem Fehler',
  'Lerntage Pause, bevor eine Fehlerkarte wiederkehrt (heute 2). Die Sperre für frisch beantwortete Aufgaben gilt zusätzlich.','zahl',std=2,unter=U5,quelle=[M+'20261210_fb_s_fehlerkarten.sql:100',P+'fehlerkarten.md (Z. 36, 53)'],wirkung='sofort',begruendung=BG+' Sperrfrist; läuft gemeinsam mit der Sperre „3 Lerntage“.',risiko=('mittel','Abruf aus dem Gedächtnis'))

# ---------------- TESTS ----------------
E('nachtest_abstaende_lerntage','tests','ja','Nachtest: Abstand in Lerntagen',
  'Nach wie vielen Lerntagen ein Nachtest fällig wird: erster, zweiter, dritter Nachtest (danach gilt der letzte Abstand). Heute steht dort ein Wert (9999), der Nachtests praktisch abschaltet; üblich waren 10, 25 und 60.',
  'zahlenliste',1,365,1,'Lerntage',[9999],abh=[H('liste aufsteigend','Jeder Abstand mindestens so groß wie der vorige.')],
  wirkung='sofort',wirk_hinweis='Fälligkeit wird bei jedem Abruf neu gerechnet; schon abgeschlossene Flüge können sofort Nachtests fällig haben.',geschaetzt=True,
  risiko=('hoch','von „praktisch aus“ auf 10/25/60 gestellt macht sehr viele Nachtests auf einmal fällig; der Aufgabenvorrat muss reichen'),
  quelle=[M+'20261208_nf_s_nachtest_freigegeben.sql:79,98-113',P+'neuer-stil/bestand.md (Z. 96)'],repo_standard=[10,25,60],
  laenge_min=1,laenge_max=3,aus_wert=9999,anmerkung='Bedeutung von 9999 = „aus“ ist aus dem Code abgeleitet (Fälligkeit ab 9999 Lerntagen), nicht ausdrücklich dokumentiert.')
E('nachtest_wiederholung_lerntage','tests','ja','Nachtest wiederholen nach … Lerntagen',
  'War ein Nachtest nicht bestanden, kommt die nächste Runde nach so vielen Lerntagen (ab der Korrektur). Kürzer: schnelleres Nachhaken; länger: mehr Zeit zum Üben.',
  'zahl',1,14,1,'Lerntage',3,wirkung='sofort',geschaetzt=True,risiko=('mittel','verschiebt Fälligkeiten bereits nicht bestandener Nachtests'),quelle=[M+'20261208_nf_s_nachtest_freigegeben.sql:80,94-96'])
E('nachtest_min_aufgaben','tests','ja','Nachtest: mindestens … Aufgaben je Flug',
  'Gesamtzahl der Nachtest-Aufgaben eines Flugs; sie wird auf die Pflicht-Etappen verteilt (aufgerundet, mindestens 1 je Etappe). Mehr: gründlicher, braucht mehr Aufgabenvorrat.',
  'zahl',3,10,1,'Aufgaben',5,wirkung='nur neue Fälle',wirk_hinweis='Die Anzahl wird beim Start einer Testsitzung festgelegt.',geschaetzt=True,
  risiko=('mittel','mehr Aufgaben verbrauchen den Vorrat schneller („Vorrat erschöpft“)'),quelle=[M+'20261124_nt_s_nachtest_menge.sql:11-19'])
E('schwelle_gesichert','tests','ja','Test bestanden ab … % richtig',
  'Ab diesem Anteil richtiger Antworten gilt eine Etappe nach dem Test als gesichert. Höher: strenger. (Bedeutung aus der früheren Entwurfsseite übernommen; im Repo nicht belegt.)',
  'anteil',0.5,1.0,0.05,'%',0.8,abh=[H('schwelle_rueckreise <= schwelle_gesichert - 0.05','Die Rückreise-Grenze muss mindestens 5 Prozentpunkte unter der Bestehensgrenze liegen.')],
  wirkung='unklar',wirk_hinweis='Die Auswertung steht nicht im Repo (Live-Datenbank).',
  risiko=('hoch','Schlüssel im Repo nicht gefunden, Auswirkung nicht belegt; entscheidet, ob Etappen gesichert gelten'),
  quelle=['(kein Fundort im Repo)','inhalte/design/einstellungen/entwurf2/umsetzung.md (Bereich 50–100 %, 5er-Schritte)'],
  anmerkung='Bereich 50–100 % in 5er-Schritten ist vom Nutzer für den Entwurf 2 festgelegt; Bedeutung und Wirkstelle sind unbelegt.')
E('schwelle_rueckreise','tests','ja','Rückreise, wenn Test unter … % richtig',
  'Liegt das Testergebnis unter diesem Anteil, muss das Kind zurück in die Übung („Rückreise“). Höher: öfter zurück. (Bedeutung aus der früheren Entwurfsseite übernommen; im Repo nicht belegt.)',
  'anteil',0.1,0.95,0.05,'%',0.6,abh=[H('schwelle_rueckreise <= schwelle_gesichert - 0.05','Mindestens 5 Prozentpunkte unter der Bestehensgrenze.')],
  wirkung='unklar',wirk_hinweis='Die Auswertung steht nicht im Repo (Live-Datenbank).',
  risiko=('hoch','Schlüssel im Repo nicht gefunden; schickt Kinder zurück in die Übung'),quelle=['(kein Fundort im Repo)','inhalte/design/einstellungen/entwurf2/umsetzung.md (Bereich 10–95 %)'],
  anmerkung='Bereich 10–95 % ist vom Nutzer für den Entwurf 2 festgelegt; Bedeutung und Wirkstelle sind unbelegt.')
E('verstehen_test_an','tests','ja','Tests mit Verstehens-Aufgaben',
  'An: In Verstehens-Etappen zieht der Test die Verstehens-Aufgabe, und die Korrektur kommt in gleicher Art. „Nur Testkind“ zum Ausprobieren. Aus: wie bisher.',
  'schalter3',0,2,1,'',1,wirkung='nur neue Fälle',wirk_hinweis='Gilt für Testsitzungen, die ab jetzt gestartet werden.',
  risiko=('mittel','ändert, welche Aufgaben im Flugtest kommen'),quelle=[M+'20261212_vtest_s.sql:132',P+'neuer-stil/server-schritt.md (Z. 45, 78)'],repo_standard=0,anmerkung='Beim Einspielen war der Schalter 0; heute 1.')
E('regel_version','tests','nein-technisch','Regel-Version der Testsitzung',
  'Versionsnummer, die jede neue Testsitzung zur Nachvollziehbarkeit mitschreibt.','zahl',std=1,quelle=[M+'20261208_nf_s_nachtest_freigegeben.sql:194',M+'20261218_fta_flugtest_alle_etappen.sql:224'],wirkung='nur neue Fälle',
  begruendung='Technische Kennzahl (Protokoll), keine Lernregel; eine Änderung würde Testprotokolle verwirren.',risiko=('mittel','Protokoll'))
E('nachtest_folgerunden','tests','nein-technisch','Nachtest: Abstand der Folgerunden',
  'Textwert „letzter_abstand“; im Code gilt für weitere Runden schon fest der letzte Abstand der Liste.','text',std='letzter_abstand',quelle=['(Schlüssel im Repo nicht gefunden)',M+'20261208_nf_s_nachtest_freigegeben.sql:98,113 (festes Verhalten)'],wirkung='unklar',
  begruendung='Schlüssel wird im Repo nirgends gelesen; das Verhalten ist fest im Code. Keine bekannten weiteren Werte.',risiko=('niedrig','kein bekannter Effekt'))

# ---------------- STERNE ----------------
def S(k,titel,erkl,std,quelle,abh=None,unklar=False,gr='Üben und Wiederholen',stufe=('niedrig','ändert nur künftig vergebene Sterne')):
    E(k,'sterne','ja',titel,erkl,'zahl',0,500,5,'Sterne',std,abh=abh,wirkung='nur neue Fälle',
      wirk_hinweis=('Bereits gebuchte Sterne bleiben. '+('Die Stelle, die den Wert liest, steht nicht im Repo.' if unklar else '')).strip(),
      risiko=stufe,quelle=quelle,unter=gr)
    if unklar: R[-1]['wirkung_ab']='unklar'
    return
S('sterne_uebung_richtig','Übung richtig (erster Versuch, ohne Tipp)','Sterne für eine selbst richtig gelöste Übungsaufgabe. Höher: das Kind sammelt schneller.',10,[M+'20261122_fp_s_faire_punkte.sql','lernen.js:681'])
S('sterne_uebung_mit_hilfe','Übung richtig mit Tipp oder im 2. Versuch','Sterne, wenn die Übung erst im zweiten Versuch oder mit Tipp richtig war.',5,[M+'20261122_fp_s_faire_punkte.sql:29'],abh=[H('sterne_uebung_mit_hilfe <= sterne_uebung_richtig','Mit Hilfe sollte nicht mehr bringen als ohne.','weich')])
S('sterne_wdh_richtig','Wiederholung bestanden','Sterne je bestandener Wiederholung.',10,[M+'20261122_wd_s_wiederholungen.sql:65'])
S('sterne_test_richtig','Testaufgabe richtig','Sterne je richtiger Testaufgabe.',20,['supabase/tests/ab_s_abschluss_rauchtest.sql:173','supabase/tests/w177_nachtragstest_rauchtest.sql'],unklar=True,gr='Tests und Knobeln')
S('sterne_bonus_richtig','Knobel-Aufgabe richtig','Sterne für eine Knobel-Bordkarte, die im ersten Versuch richtig war (je Aufgabe einmal).',30,[M+'20261118_w150_f_stufen_typ_bonus.sql:35'],gr='Tests und Knobeln')
S('sterne_landung_ohne_fehler','Landung ohne Fehler','Landungs-Bonus ohne Fehler.',80,[M+'20261122_fp_s_faire_punkte.sql:30,69'],abh=[H('sterne_landung_ohne_fehler >= sterne_landung_wenig_fehler','Ohne Fehler sollte nicht weniger bringen als mit wenigen.','weich')],gr='Landung einer Etappe')
S('sterne_landung_wenig_fehler','Landung mit wenigen Fehlern','Landungs-Bonus mit 1 bis „wenig Fehler“-Grenze Fehlern.',40,[M+'20261122_fp_s_faire_punkte.sql:31,69'],abh=[H('sterne_landung_wenig_fehler >= sterne_landung_sonst','Wenige Fehler sollten nicht weniger bringen als viele.','weich')],gr='Landung einer Etappe')
S('sterne_landung_sonst','Landung sonst','Landungs-Bonus bei mehr Fehlern.',10,[M+'20261122_fp_s_faire_punkte.sql:32,70'],gr='Landung einer Etappe')
S('sterne_etappe_abgelegt','Etappe abgelegt','Sterne, wenn eine Etappe nach den Wiederholungen abgelegt wird.',30,[M+'20261122_wd_s_wiederholungen.sql:66'],gr='Ablegen und Abschließen')
S('sterne_flug_abgelegt','Flug abgelegt','Sterne, wenn alle Etappen eines Flugs abgelegt sind.',100,[M+'20261122_wd_s_wiederholungen.sql:67'],gr='Ablegen und Abschließen')
S('sterne_ort_geschafft','Ort geschafft','Sterne, wenn der letzte Flug eines Orts geschafft ist (einmal je Ort).',100,[M+'20261126_zp_s_zusatz_plan.sql:9,109'],gr='Ablegen und Abschließen')
S('sterne_expedition_geschafft','Expedition geschafft','Sterne, wenn alle Teile einer Expedition erledigt sind.',150,[M+'20261125_ex_s_expedition.sql:17','lernen.js:758'],gr='Expedition')
S('sterne_expedition_fehlerfrei','Expedition fehlerfrei','Sterne, wenn jeder Teil im ersten Versuch ohne Tipp richtig war (statt „geschafft“).',200,[M+'20261125_ex_s_expedition.sql:18','lernen.js:758'],abh=[H('sterne_expedition_fehlerfrei >= sterne_expedition_geschafft','Fehlerfrei sollte nicht weniger bringen.','weich')],gr='Expedition')

# ---------------- ADVENT ----------------
Q=M+'20261209_advent_s.sql'
E('advent_aktiv','advent','ja','Adventskalender',
  'Aus: der Kalender ist nicht aktiv und bucht nichts. An: alle Kinder sehen ihn. „Nur Testkind“ zum Ausprobieren.',
  'schalter3',0,2,1,'',1,wirkung='sofort',wirk_hinweis='Der Kalender liest die Einstellung bei jedem Aufruf.',
  risiko=('mittel','Abschalten verbirgt den Kalender; geöffnete Türchen und Gutscheine gehen dabei nicht verloren, sind aber nicht sichtbar'),quelle=[Q+':184,205-210',P+'release-0.97.md'],repo_standard=0,anmerkung='Beim Einspielen war der Kalender aus (0).')
E('advent_start','advent','ja','Erstes Türchen ab',
  'Ab diesem Tag (Ortszeit des Kindes) ist Türchen 1 fällig, Türchen n ab Start + n − 1. Später: alles verschiebt sich.',
  'datum','2026-11-01','2026-12-31',1,'Tag','2026-12-01',abh=[H('advent_start <= advent_nachholen_bis','Start nicht nach dem Nachhol-Ende.'),H('advent_nachholen_bis <= advent_start + 60 Tage','Nachholzeitraum höchstens 60 Tage.')],
  wirkung='sofort',wirk_hinweis='Verschiebt die Fälligkeit aller Türchen; was mit schon geöffneten Türchen passiert, ist nicht geprüft.',geschaetzt=True,
  risiko=('mittel','verschiebt die Fälligkeit aller Türchen'),quelle=[Q+':185,205-210,214'])
E('advent_nachholen_bis','advent','ja','Türchen nachholen bis (einschließlich)',
  'Bis zu diesem Tag gehen Türchen auf oder können nachgeholt werden; danach verfallen geschlossene. Früher: das Kind hat weniger Zeit zum Nachholen.',
  'datum','2026-12-24','2027-02-28',1,'Tag','2027-01-06',abh=[H('advent_start <= advent_nachholen_bis','Nicht vor dem Start.'),H('advent_nachholen_bis <= advent_sichtbar_bis','Nicht nach „Kalender sichtbar bis“.'),H('advent_nachholen_bis <= advent_start + 60 Tage','Höchstens 60 Tage nach dem Start.')],
  wirkung='sofort',geschaetzt=True,risiko=('hoch','Ein früheres Datum lässt geschlossene Türchen verfallen – das ist nicht umkehrbar'),quelle=[Q+':186,205-210,214'])
E('advent_sichtbar_bis','advent','ja','Kalender sichtbar bis (einschließlich)',
  'Bis zu diesem Tag ist der Kalender zu sehen; danach nur noch „Meine Gutscheine“, solange einer offen ist.',
  'datum','2026-12-24','2027-03-31',1,'Tag','2027-01-06',abh=[H('advent_nachholen_bis <= advent_sichtbar_bis','Nicht vor dem Nachhol-Ende.')],
  wirkung='sofort',geschaetzt=True,risiko=('niedrig','ändert nur, wie lange der Kalender zu sehen ist'),quelle=[Q+':187,205-210,214'])
E('advent_max_pro_tag','advent','ja','Türchen je Kind und Tag: höchstens …',
  'So viele Türchen kann ein Kind an einem Tag öffnen (je Türchen eine eigene Etappe). Höher: Nachholen geht schneller, mehr Lernlast an einem Tag.',
  'zahl',1,5,1,'Türchen',2,wirkung='sofort',risiko=('niedrig','begrenzt nur die Tageslast'),quelle=[Q+':188,205-210,214'],anmerkung='Der Server erlaubt 1–24; 1–5 ist vom Nutzer für Entwurf 2 festgelegt.')
E('advent_tausch','advent','ja','Tauschkarte',
  'An: Ein Kind kann Gutscheine mit dem Geschwister tauschen, ohne dessen Zustimmung. Aus: kein Tausch.',
  'schalter',0,1,1,'',1,wirkung='sofort',risiko=('mittel','Tausch ohne Zustimmung des Geschwisters; schon getauschte Gutscheine bleiben getauscht'),quelle=[Q+':189,205-210','lernen-advent.js:757'],repo_standard=0,anmerkung='Beim Einspielen war der Tausch aus (0).')

R_ORDER = ['besprechen','ueben','wiederholung','tests','sterne','advent']
R.sort(key=lambda d: R_ORDER.index(d['gruppe']))  # stabil

SPAETER = {
 'nachtest_abstaende_lerntage':'Erste Fassung ohne diese Regel: heute steht der Wert auf „praktisch aus“ (9999); Einschalten macht auf einen Schlag viele Nachtests fällig (Entscheidung des Nutzers 3.12.2026).',
 'schwelle_gesichert':'Im Repo nicht gefunden; erst klären, wo die Schwelle wirkt (Entscheidung des Nutzers 3.12.2026).',
 'schwelle_rueckreise':'Im Repo nicht gefunden; erst klären, wo die Schwelle wirkt (Entscheidung des Nutzers 3.12.2026).',
 'verstehen_landung_an':'Die App kann das noch nicht; erst anbieten, wenn der App-Teil fertig ist (Entscheidung des Nutzers 3.12.2026).'}
for _x in R:
    if _x['schluessel'] in SPAETER:
        _x['einstellbar']='spaeter'; _x['begruendung']=SPAETER[_x['schluessel']]
FEHLT = [
 dict(schluessel_vorschlag='cockpit_knobel_zaehlt',titel='Knobel-Aufgaben zählen mit',heute_fest='nein (Knobel-Aufgaben zählen nicht)',typ='schalter',fundstelle=[M+'20261220_cockpit_s1.sql:158,179',P+'cockpit-schnittstelle.md (Abschnitt „Nicht gezählt“)']),
 dict(schluessel_vorschlag='cockpit_selbst_berichtigt_zaehlt',titel='Selbst berichtigte Fehler zählen mit',heute_fest='nein (1. Anlauf falsch, 2. richtig: zählt nicht für den Eingang)',typ='schalter',fundstelle=[M+'20261220_cockpit_s1.sql:143,205,230',P+'cockpit-schnittstelle.md (Abschnitt „Selbst berichtigt“)']),
 dict(schluessel_vorschlag='cockpit_zahlendreher_zaehlt',titel='Zahlendreher zählen mit',heute_fest='nein (gleiche Ziffern, andere Reihenfolge: zählt nicht, erscheint nicht)',typ='schalter',fundstelle=[M+'20261220_cockpit_s1.sql:108-121,164']),
 dict(schluessel_vorschlag='cockpit_flugtest_gewicht',titel='Flugtest-Fehler zählen doppelt',heute_fest='ja, Gewicht 2 (Flugtest und Nachtragstest, Testart blocktest)',typ='zahl 1–3 oder schalter',fundstelle=[M+'20261220_cockpit_s1.sql:144,159,256']),
 dict(schluessel_vorschlag='cockpit_expedition_zaehlt',titel='Expeditionen zählen mit',heute_fest='nein (Vorrat expedition ausgeschlossen)',typ='schalter',fundstelle=[M+'20261220_cockpit_s1.sql:142,158']),
 dict(schluessel_vorschlag='cockpit_gleiche_aufgabe_tage',titel='Dieselbe Aufgabe an zwei Tagen falsch bringt die Etappe nach oben',heute_fest='ja, ab 2 verschiedenen Tagen im Fenster',typ='schalter oder zahl 2–5',fundstelle=[M+'20261220_cockpit_s1.sql:207,212']),
 dict(schluessel_vorschlag='(weitere feste Zahlen im Cockpit)',titel='Ampel „gelb ab 1,3 × üblich, rot ab 2 × üblich“ und „üblich erst ab 5 Messungen“',heute_fest='1,3 / 2,0 / 5',typ='zahlen',fundstelle=[M+'20261220_cockpit_s1.sql:182-183,243,257'],hinweis='Nicht im Auftrag genannt, aber ebenfalls fest im Code.'),
]
ZIEL = 'Zieldatum-Werte (Lerntage je Woche, Tempo, Mindest-Lerntage, Schwelle in Tagen) liegen je Ziel in schule.ziel, nicht in schule.regel; sie gehören nicht auf diese Seite (nur erwähnt). Quelle: '+M+'20261213_zd_s1_zieldatum.sql:158-171,553.'

def kontrolle():
    e=[x['schluessel'] for x in R]
    assert len(e)==len(set(e)),'doppelt'
    return e

# =====================================================================
# Berichtigungen und Festlegungen laut Gegenprüfung 1403 (4.12.2026)
# =====================================================================
STUFEN = {1: 'Anzeigegrenzen des Cockpits und alle Sterne-Tarife',
          2: 'Üben und Landung, Wiederholung, Tests (drei Werte)',
          3: 'Nachprüfung (erst nach Speichern von Kriterien und Frist je Besprechung) und Advent mit Saisonregeln'}
STUFE3_NACHPR = 'Erst nachdem Kriterien und Frist beim Anlegen einer Besprechung gespeichert werden; heute werden alte Besprechungen bei einer Änderung neu gewertet.'
STUFE3_ADVENT = 'Erst mit den Saisonregeln für den Advent (Start fest, Enddaten nur verlängern).'
BY = {x['schluessel']: x for x in R}
def O(k, **kw):
    x = BY[k]
    for a, b in kw.items(): x[a] = b
def ab(k, text, art='hart', bed=None):
    BY[k]['abhaengigkeit'] = [H(bed or '', text, art)] if bed else []
NUR = 'Gilt bei der nächsten Landungswertung, auch für laufende Übungen.'
# --- Besprechen
O('cockpit_fehler', stufe=1, erklaerung='Ab so vielen gewichteten Fehlern (Flugtest und Nachtragstest doppelt, selbst berichtigte nicht) in den letzten Lerntagen steht eine Etappe im Cockpit unter „Zu besprechen“. Höher: nur deutliche Fälle stehen oben; niedriger: schon wenige Fehler fallen auf.', bereich_geschaetzt=False)
O('cockpit_lerntage', stufe=1, sql_rueckfall=10, anmerkung='Standard 20 (Entscheidung 3.12.2026). Achtung: Der Rückfallwert im SQL-Code (schule.wd_regel(\'cockpit_lerntage\', 10)) ist noch 10 und gilt nur, wenn die Regel fehlt; die Seite zeigt immer den Wert aus schule.regel.')
O('cockpit_nachpruefung_anzahl', max=5, stufe=3, stufe_grund=STUFE3_NACHPR, block='nachpruefung')
O('cockpit_nachpruefung_richtig', max=5, stufe=3, stufe_grund=STUFE3_NACHPR, block='nachpruefung')
O('cockpit_nachpruefung_lerntage', stufe=3, stufe_grund=STUFE3_NACHPR, erklaerung='Nach so vielen Lerntagen ab dem Besprechungstag gilt die Nachprüfung als „überfällig“, aber erst bei MEHR als dieser Frist (sie bleibt trotzdem offen). Länger: mehr Zeit; kürzer: früher ein Hinweis an den Lehrer.')
O('cockpit_nachpruefung_je_lerntag', max=5, stufe=3, stufe_grund=STUFE3_NACHPR, wirkung_ab='sofort', wirkung_hinweis='Wirkt schon bei der nächsten Ausgabe, gerechnet gegen das heutige Budget.')
# --- Üben und Landung
O('form_jede', typ='zahl_oder_aus', min=2, max=10, aus_wert=0, aus_label='Takt aus', an_label='Takt an', an_standard=3, stufe=2, bereich_geschaetzt=False, erklaerung='Innerhalb einer Lernkarte kommt jede so-vielte Aufgabe in einer neuen Form (wenn eine ungelöste da ist). Kleiner: mehr Abwechslung; größer: seltener. 0 (Takt aus) schaltet das ab; 1 ist nicht erlaubt.', anmerkung='Erlaubt 0 (aus) oder 2–10 (lernen.js:625: 0 = kein Takt).')
for k in ('landung_sauber_fehler_max','landung_sauber_mehr_max','landung_sauber_stufe_gesenkt_max','landung_sauber_lerntage_max','landung_wenig_fehler_max'):
    O(k, stufe=2, bereich_geschaetzt=False, wirkung_ab='sofort', wirkung_hinweis=NUR)
O('landung_sauber_fehler_max', max=4); O('landung_sauber_mehr_max', max=10); O('landung_sauber_stufe_gesenkt_max', max=2)
O('landung_sauber_lerntage_max', typ='zahl_oder_aus', min=1, max=30, aus_wert=None, aus_label='keine Grenze', an_label='Grenze an', an_standard=10, null_bedeutung='JSON-null = keine Grenze; fehlende oder leere Eingabe ist ungültig und wird nicht zu null',
  erklaerung='Optionale Zeitgrenze: Es zählen verschiedene Übungstage; mehr als so viele Tage bis zur Landung zählen nicht mehr als „sauber“. Heute keine Grenze (JSON-null).',
  anmerkung='null ist ein gültiger, gewollter Wert („keine Grenze“) und etwas anderes als eine fehlende Eingabe. Maske: Schalter „Grenze“ plus Zahl; eine leere Zahl wird abgelehnt, nicht als null gespeichert.')
O('landung_wenig_fehler_max', min=1, max=5, abhaengigkeit=[])
O('anwenden_pflicht', stufe=2, wirkung_ab='sofort', wirkung_hinweis='Gilt auch für begonnene, nie gelandete Etappen; Geschafftes wird nicht zurückgenommen.')
O('stufe3_nicht_schwer_an', einstellbar='nein-gesperrt', status='live', standard=0, heutiger_wert=0, stufe=None,
  begruendung='Inzwischen live mit Wert 0. Einschalten läuft über ein eigenes Paket, nicht über die Seite (laut Gegenprüfung 1403); gesperrt, kein Zurücksetzen.',
  anmerkung='Standard 0. Zeigt die Seite nur als gesperrte Zeile.', wirkung_hinweis='Wirkt nur über das eigene Einschalt-Paket.', risiko='mittel')
# --- Wiederholung
for k, hi in (('wdh_runde_max', 20), ('wdh_runde_max_bis_kl6', 15), ('wdh_runde_min', 10)):
    O(k, max=hi, stufe=2, block='runde', bereich_geschaetzt=False, wirkung_ab='nächster Lerntag', wirkung_hinweis='Wirkt beim Erzeugen der nächsten Runde; die heute begonnene Runde behält ihre Größe.')
O('wdh_runde_teiler', stufe=2, wirkung_ab='nächster Lerntag', wirkung_hinweis='Wirkt beim Erzeugen der nächsten Runde.')
O('wdh_gesetzt_je_lerntag', max=6, stufe=2, bereich_geschaetzt=False, wirkung_ab='nur neue Fälle', wirkung_hinweis='Gilt ab der nächsten Staffelung; bestehende Termine bleiben.')
O('wdh_nur_selbst', json_typ='boolean', stufe=2, anmerkung='JSON-Boolean (true/false), nicht 0/1.')
O('wdh_test_arten', stufe=2, anmerkung='Beliebige Teilmenge von blocktest, korrektur, nachtest (auch leer = aus).')
O('misch_jede', stufe=2); O('misch_jede_bis_kl6', stufe=2, abhaengigkeit=[H('misch_jede_bis_kl6 >= misch_jede','Für Jüngere sollte der Abstand nicht kleiner sein als für Ältere.','weich')])
O('misch_ab_gelandet', min=1, stufe=2, anmerkung='0 erst erlaubt, wenn der ältere App-Pfad 0 verträgt.')
O('fehlerkarten_an', stufe=2)
O('fehlerkarten_max', stufe=2, bereich_geschaetzt=False, erklaerung='Begrenzt die Serie nicht selbst gelöster Erstversuche, in der eine Aufgabe bevorzugt zurückkommt (nicht die Zahl der Anzeigen). 0: nie bevorzugt. Höher: hartnäckigeres Nachfassen, aber auch Frust.', anmerkung='Der Server erlaubt 0–20; die Seite 0–6.')
# --- Tests
NT = ' Wirkt praktisch nicht, solange Nachtests aus sind.'
O('nachtest_wiederholung_lerntage', stufe=2, bereich_geschaetzt=False, erklaerung=BY['nachtest_wiederholung_lerntage']['erklaerung'] + NT)
O('nachtest_min_aufgaben', stufe=2, bereich_geschaetzt=False, erklaerung='Zielwert für die Zahl der Nachtest-Aufgaben eines Flugs; sie wird auf die Pflicht-Etappen verteilt (aufgerundet, mindestens 1 je Etappe). Mehr: gründlicher, braucht mehr Aufgabenvorrat.' + NT)
O('verstehen_test_an', stufe=2)
# --- Sterne
SB = {'sterne_uebung_richtig':50,'sterne_uebung_mit_hilfe':50,'sterne_wdh_richtig':50,'sterne_test_richtig':50,'sterne_bonus_richtig':100,'sterne_landung_ohne_fehler':200,'sterne_landung_wenig_fehler':150,
      'sterne_landung_sonst':100,'sterne_etappe_abgelegt':100,'sterne_flug_abgelegt':250,'sterne_ort_geschafft':250,'sterne_expedition_geschafft':300,'sterne_expedition_fehlerfrei':300}
NULL_ST = 'Achtung: 0 Sterne kann den einmaligen Bezug verbrauchen.'
for k, hi in SB.items():
    O(k, max=hi, stufe=1, bereich_geschaetzt=False, wirkung_hinweis=('Bereits gebuchte Sterne bleiben. ' + NULL_ST))
O('sterne_test_richtig', wirkung_ab='sofort', wirkung_hinweis='Gilt beim Testabschluss, auch für vorher gestartete Tests. ' + NULL_ST)
O('sterne_uebung_mit_hilfe', abhaengigkeit=[H('sterne_uebung_mit_hilfe <= sterne_uebung_richtig','Mit Hilfe sollte nicht mehr bringen als selbst gelöst.','weich')])
# --- Advent
AD0 = ('advent_aktiv','advent_tausch','advent_max_pro_tag','advent_nachholen_bis','advent_sichtbar_bis')
for k in AD0: O(k, stufe=3, stufe_grund=STUFE3_ADVENT, bereich_geschaetzt=False)
O('advent_max_pro_tag', wirkung_ab='sofort', wirkung_hinweis='Senken wirkt frühestens am nächsten Ortstag des Kindes.')
O('advent_start', einstellbar='nein-gesperrt', stufe=None, begruendung='In der laufenden Saison fest (1.12.2026, gesperrt); Verschieben würde die Fälligkeit aller Türchen ändern (laut Gegenprüfung 1403).', typ='datum', min=None, max=None, abhaengigkeit=[], bereich_geschaetzt=False)
O('advent_nachholen_bis', min='2027-01-06', max='2027-01-30', block='advent_ende', nur_verlaengern=True,
  abhaengigkeit=[H('advent_start + 23 Tage <= advent_nachholen_bis','Mindestens 23 Tage nach dem Start.'),H('advent_nachholen_bis <= advent_start + 60 Tage','Höchstens 60 Tage nach dem Start.'),H('advent_nachholen_bis <= advent_sichtbar_bis','Nicht nach „Kalender sichtbar bis“.')],
  wirkung_hinweis='Nach Beginn der Saison nur verlängern, nicht verkürzen.')
O('advent_sichtbar_bis', min='2027-01-06', max='2027-03-31', block='advent_ende', nur_verlaengern=True,
  abhaengigkeit=[H('advent_nachholen_bis <= advent_sichtbar_bis','Nicht vor dem Nachhol-Ende.')], wirkung_hinweis='Nach Beginn der Saison nur verlängern, nicht verkürzen.')
# json_typ für Schalter
for x in R:
    if x['typ'] in ('schalter', 'schalter3') and 'json_typ' not in x: x['json_typ'] = 'zahl'
    x.setdefault('stufe', None); x.setdefault('block', None)
    if x['einstellbar'] != 'ja': x['stufe'] = None
for f in FEHLT: f['stufe'] = None
# Reihenfolge Advent: start zuerst (nach Datum), dann Rest
GR = ['besprechen','ueben','wiederholung','tests','sterne','advent']
R.sort(key=lambda d: GR.index(d['gruppe']))
def kontrolle2():
    for x in R:
        if x['einstellbar'] == 'ja': assert x['stufe'] in (1, 2, 3), x['schluessel']
        if x['block']: assert x['einstellbar'] == 'ja', x['schluessel']
kontrolle(); kontrolle2()

# =====================================================================
# Erzeugung
# =====================================================================
ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / 'inhalte' / 'plan'
HTML = ROOT / 'inhalte' / 'design' / 'einstellungen' / 'entwurf4' / 'index.html'
AB = {'sofort': 'S', 'nächster Lerntag': 'L', 'nur neue Fälle': 'N', 'unklar': '?'}

def zaehlung():
    z = OrderedDict()
    for g, n in G.items():
        a = [x for x in R if x['gruppe'] == g]
        z[g] = dict(name=n, gesamt=len(a), einstellbar=sum(x['einstellbar'] == 'ja' for x in a), spaeter=sum(x['einstellbar'] == 'spaeter' for x in a),
                    gesperrt=sum(x['einstellbar'] == 'nein-gesperrt' for x in a), innere_regel=sum(x['einstellbar'] == 'nein-innere-Regel' for x in a), technisch=sum(x['einstellbar'] == 'nein-technisch' for x in a))
    return z
def je_stufe():
    return {s: sum(1 for x in R if x['einstellbar'] == 'ja' and x['stufe'] == s) for s in (1, 2, 3)}
def schreibe_json():
    ja = [x for x in R if x['einstellbar'] == 'ja']
    meta = dict(titel='Katalog der einstellbaren Serverregeln (Einstellungsseite für den Lehrer)', stand='2026-12-04', status='Entwurf – nichts gebaut, nichts eingespielt; berichtigt laut Gegenprüfung 1403',
      geltung='Alle Werte gelten gemeinsam für alle Kinder (Tabelle schule.regel: schluessel, wert jsonb, hinweis).',
      grundsaetze=['Innere Regeln (Sperrfristen, Stau-Takt, Erlass) bleiben außen vor.', 'Je Wert ein erlaubter Bereich, ein Standard mit „Zurücksetzen“, jede Änderung mit Datum.',
        'standard = heutiger Wert (Entscheidung des Nutzers 3.12.2026, auch cockpit_lerntage = 20; der SQL-Rückfallwert im Code ist noch 10). Wo der Wert beim Einspielen anders war, steht er in repo_standard.',
        'Die Bereiche sind für Fassung 1 festgelegt (Gegenprüfung 1403); bereich_geschaetzt = true bleibt nur, wo ein Bereich nicht festgelegt ist.',
        'Abhängige Werte (block) werden in EINEM Aufruf gemeinsam gespeichert; der Server prüft den ganzen Zielzustand.'],
      felder={'einstellbar': 'ja | spaeter (nicht in Fassung 1) | nein-gesperrt (sichtbar, gesperrt) | nein-innere-Regel | nein-technisch',
              'typ': 'zahl | zahl_oder_aus (aus_wert: null oder 0) | anteil | schalter (json_typ: zahl 0/1 oder boolean) | schalter3 (0 aus, 1 an, 2 nur Testkind) | datum | zahlenliste | liste_auswahl | objekt | text',
              'stufe': '1 | 2 | 3 = Stufe der Schreibfreigabe (bis dahin gesperrt sichtbar)', 'block': 'gleiche Kennung = gemeinsam speichern', 'wirkung_ab': 'sofort | nächster Lerntag | nur neue Fälle | unklar',
              'risiko': 'niedrig | mittel | hoch (bei hoch: Rückfrage, Server verlangt bestaetigt=true)', 'abhaengigkeit.art': 'hart = Server und Maske prüfen; weich = nur Hinweis'},
      stufen=STUFEN,
      zaehlung=dict(regeln_in_datenbank=63, regeln_im_katalog=len(R), einstellbar=len(ja), je_stufe=je_stufe(), spaeter=sum(x['einstellbar'] == 'spaeter' for x in R), gesperrt=sum(x['einstellbar'] == 'nein-gesperrt' for x in R),
                    nicht_einstellbar=sum(x['einstellbar'].startswith('nein') for x in R), nein_innere_regel=sum(x['einstellbar'] == 'nein-innere-Regel' for x in R), nein_technisch=sum(x['einstellbar'] == 'nein-technisch' for x in R), je_gruppe=zaehlung()))
    fe = [dict(f, einstellbar='spaeter', grund='Eigenes Paket nach der ersten Fassung der Seite (Entscheidung des Nutzers 3.12.2026).') for f in FEHLT]
    doc = OrderedDict(meta=meta, gruppen=G, regeln=R, fehlt_noch_als_regel=fe, zieldatum_hinweis=ZIEL)
    (PLAN / 'einstellungen-katalog.json').write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    return meta, fe

def wert(x, v):
    if v is None: return 'null' if x['typ'] == 'zahl_oder_aus' else '–'
    if x['typ'] == 'anteil': return f'{round(v * 100)} %'
    if x['typ'] == 'schalter3': return {0: 'aus', 1: 'an', 2: 'nur Testkind'}.get(v, str(v))
    if x['typ'] == 'schalter': return ('true' if v else 'false') if x.get('json_typ') == 'boolean' else ('an' if v in (1, True) else 'aus')
    if isinstance(v, (list, dict)): return json.dumps(v, ensure_ascii=False)
    return f'{v}{" " + x["einheit"] if x["einheit"] and x["typ"] in ("zahl", "zahl_oder_aus") and len(x["einheit"]) > 1 else ""}'
def bereich(x):
    if x['einstellbar'] != 'ja': return '–'
    t = x['typ']
    if t == 'zahl': return f'{x["min"]}–{x["max"]} (Schritt {x["schritt"]})'
    if t == 'zahl_oder_aus': return f'{"null" if x["aus_wert"] is None else x["aus_wert"]} (aus) oder {x["min"]}–{x["max"]}'
    if t == 'datum': return f'{x["min"]} bis {x["max"]}'
    if t == 'schalter3': return '0 aus · 1 an · 2 nur Testkind'
    if t == 'schalter': return 'true/false' if x.get('json_typ') == 'boolean' else '0/1'
    if t == 'liste_auswahl': return 'beliebige Teilmenge von ' + ', '.join(o['wert'] for o in x['optionen'])
    return '–'

def schreibe_md(meta, fe):
    L = ['# Katalog der einstellbaren Serverregeln\n']
    L.append('Stand 04.12.2026, berichtigt laut Gegenprüfung 1403. **Entwurf, nichts gebaut, nichts eingespielt.** Maschinenlesbar: `inhalte/plan/einstellungen-katalog.json` (diese Datei ist daraus erzeugt, Erzeuger: `tools/einstellungen_katalog.py`). Kompakte Tabelle: `inhalte/plan/einstellungen-bereiche.md`. Entwurf der Seite: `inhalte/design/einstellungen/entwurf4/index.html`.\n')
    L.append('Alle Werte gelten **gemeinsam für alle Kinder** (Tabelle `schule.regel`). Innere Regeln (Sperrfristen, Stau-Takt, Erlass) bleiben außen vor; je Wert ein erlaubter Bereich, ein Standard mit „Zurücksetzen“, jede Änderung mit Datum.\n')
    z = meta['zaehlung']; js = z['je_stufe']
    L.append(f'## Zählung\n\n63 Regeln stehen in der Datenbank, dazu `stufe3_nicht_schwer_an` (inzwischen live, Wert 0) = {z["regeln_im_katalog"]} Einträge in 63 + 1; **einstellbar: {z["einstellbar"]}** (Stufe 1: {js[1]}, Stufe 2: {js[2]}, Stufe 3: {js[3]}), gesperrt sichtbar: {z["gesperrt"]}, später: {z["spaeter"]}, nicht einstellbar: {z["nicht_einstellbar"]} ({z["nein_innere_regel"]} innere Regeln, {z["nein_technisch"]} technisch). Dazu 6 Besprechen-Zusatzpunkte als eigenes Paket (unten).\n')
    L.append('Stufen der Schreibfreigabe: ' + ' · '.join(f'**{s}** {t}' for s, t in STUFEN.items()) + '. Alle Gruppen bleiben sichtbar; was noch nicht freigegeben ist, erscheint gesperrt mit „kommt mit Stufe n“.\n')
    L.append('| Gruppe | Einträge | einstellbar | gesperrt sichtbar | später | nicht einstellbar (innere / technisch) |\n|---|---|---|---|---|---|')
    for g, v in z['je_gruppe'].items(): L.append(f'| {v["name"]} | {v["gesamt"]} | {v["einstellbar"]} | {v["gesperrt"]} | {v["spaeter"]} | {v["innere_regel"] + v["technisch"]} ({v["innere_regel"]} / {v["technisch"]}) |')
    L.append('\nLesehilfe: **Standard** = heutiger Wert. **Wirkt ab**: sofort · nächster Lerntag · nur neue Fälle · unklar. **Risiko hoch** = Rückfrage, Server verlangt `bestaetigt`. **Block** = gemeinsam in einem Aufruf speichern.\n')
    for g, n in G.items():
        L.append(f'## {n}\n')
        a = [x for x in R if x['gruppe'] == g and x['einstellbar'] == 'ja']
        L.append('| Regel | Was sich für das Kind ändert | Typ · Bereich | Standard (heute) | Stufe | Wirkt ab | Risiko |\n|---|---|---|---|---|---|---|')
        for x in a:
            he = '' if x['heutiger_wert'] == x['standard'] else f' (heute {wert(x, x["heutiger_wert"])})'
            b = bereich(x) + ('~' if x['bereich_geschaetzt'] else '')
            L.append(f'| **{x["titel"]}**<br>`{x["schluessel"]}` | {x["erklaerung"]} | {x["typ"]} · {b} | {wert(x, x["standard"])}{he} | {x["stufe"]}{" · Block " + x["block"] if x["block"] else ""} | {x["wirkung_ab"]} | {x["risiko"]}: {x["risiko_grund"]} |')
        L.append('')
        for x in a:
            det = []
            if x['abhaengigkeit']: det.append('Abhängigkeit: ' + '; '.join(f'`{d["bedingung"]}` ({d["art"]}) – {d["text"]}' for d in x['abhaengigkeit']))
            if x.get('wirkung_hinweis'): det.append('Wirkung: ' + x['wirkung_hinweis'])
            if x.get('anmerkung'): det.append('Anmerkung: ' + x['anmerkung'])
            if x.get('stufe_grund'): det.append('Stufe ' + str(x['stufe']) + ': ' + x['stufe_grund'])
            if x.get('repo_standard') is not None: det.append(f'Wert beim Einspielen / Repo-Standard: {wert(x, x["repo_standard"])}')
            det.append('Quelle: ' + '; '.join(f'`{q}`' if not q.startswith('(') else q for q in x['quelle']))
            L.append(f'- `{x["schluessel"]}` – ' + ' · '.join(det))
        L.append('')
    L.append('## Gesperrt sichtbar, später, nicht einstellbar\n')
    L.append('| Regel | heutiger Wert | Art | Begründung |\n|---|---|---|---|')
    for x in R:
        if x['einstellbar'] != 'ja': L.append(f'| `{x["schluessel"]}` ({G[x["gruppe"]]}) | {wert(x, x["heutiger_wert"] if x["heutiger_wert"] is not None else x["standard"])} | {x["einstellbar"]} | {x["begruendung"]} |')
    L.append('')
    L.append('## Später: fehlt noch als Regel (heute fest im Code)\n')
    L.append('Alle Punkte der Gruppe Besprechen; sie wären neue Zeilen in `schule.regel` und müssten im Code (`schule.cockpit_bearbeitungen`, `schule.cockpit_lesen`) statt der festen Bedingung gelesen werden. Eigenes Paket nach der ersten Fassung; nichts davon ist gebaut.\n')
    L.append('| Vorschlag Schlüssel | Titel | heute fest | Fundstelle |\n|---|---|---|---|')
    for f in fe: L.append(f'| `{f["schluessel_vorschlag"]}` | {f["titel"]} | {f["heute_fest"]} | {"; ".join("`" + q + "`" for q in f["fundstelle"])} |')
    L.append('\n## Nicht in `schule.regel`\n\n' + ZIEL + '\n')
    L.append('## Annahmen und offene Punkte\n')
    L.append('- Vier Schlüssel (`leitplanke`, `nachtest_folgerunden`, `schwelle_gesichert`, `schwelle_rueckreise`) kommen im Repo nirgends vor; sie stammen aus der Live-Datenbank. Die Bedeutung der beiden Schwellen ist unbelegt.')
    L.append('- `sterne_uebung_richtig`, `sterne_test_richtig`: der Anlegepunkt ist nicht in den Migrationen des Repos.')
    L.append('- Bereiche für Fassung 1: festgelegt laut Gegenprüfung 1403 (ganzzahlig, Sterne in 5er-Schritten); Server-Obergrenzen bleiben weiter (Cockpit 1–10 / 3–60, Nachprüfung 1–10, Fehlerkarten 0–20, Advent 1–24).')
    L.append('- Die Seite sendet immer den vollen Wert; Bereich und harte Abhängigkeiten prüft der Server selbst (siehe `einstellungen-server-vorschlag.md`).')
    (PLAN / 'einstellungen-katalog.md').write_text('\n'.join(L) + '\n', encoding='utf8')

def schreibe_bereiche():
    L = ['# Einstellungsseite Fassung 1: Bereiche der einstellbaren Werte\n', 'Aus `einstellungen-katalog.json` erzeugt (`tools/einstellungen_katalog.py`). Bereiche laut Gegenprüfung 1403, ganzzahlig. Wirkt: S sofort, L nächster Lerntag, N nur neue Fälle. Risiko n/m/h. heute „=“: wie Standard. Stufe/Block: Blöcke werden gemeinsam gespeichert.\n']
    L.append('| Schlüssel | Typ | min | max | Schritt | Standard | heute | Stufe | wirkt | Risiko | gesch. | Abhängigkeit |\n|---|---|---|---|---|---|---|---|---|---|---|---|')
    def w(x, v):
        if v is None: return 'null'
        if x['typ'] == 'schalter': return ('true' if v else 'false') if x.get('json_typ') == 'boolean' else str(int(v))
        return json.dumps(v, ensure_ascii=False, separators=(',', ':')) if isinstance(v, (list, dict)) else str(v)
    for x in R:
        if x['einstellbar'] != 'ja': continue
        t = x['typ']; mn, mx, st = x['min'], x['max'], x['schritt']
        if t == 'schalter3': mn, mx, st = 0, 2, 1
        if t == 'schalter': mn, mx, st = ('false', 'true', '–') if x.get('json_typ') == 'boolean' else (0, 1, 1)
        if t == 'liste_auswahl': mn = mx = st = '–'
        if t == 'zahl_oder_aus': mn = f'{mn} (aus: {"null" if x["aus_wert"] is None else x["aus_wert"]})'
        dep = '; '.join(d['bedingung'].replace('wdh_runde_', '').replace('cockpit_nachpruefung_', 'np_').replace('advent_', 'a_').replace('sterne_', 's_') + (' (weich)' if d['art'] == 'weich' else '') for d in x['abhaengigkeit'])
        L.append(f"| {x['schluessel']} | {t} | {mn} | {mx} | {st} | {w(x, x['standard'])} | {'=' if x['heutiger_wert'] == x['standard'] else w(x, x['heutiger_wert'])} | {x['stufe']}{'/'+x['block'] if x['block'] else ''} | {AB[x['wirkung_ab']]} | {x['risiko'][0]} | {'j' if x['bereich_geschaetzt'] else 'n'} | {dep} |")
    L.append('\nDaten ISO; `a_nachholen`/`a_sichtbar` nach Saisonbeginn nur verlängern. `wdh_test_arten`: Teilmenge von blocktest, korrektur, nachtest.\n')
    L.append('## Abhängigkeiten\n')
    L.append('Blöcke (ein Aufruf): **runde** = wdh_runde_min, wdh_runde_max_bis_kl6, wdh_runde_max · **nachpruefung** = cockpit_nachpruefung_anzahl, _richtig · **advent_ende** = advent_nachholen_bis, advent_sichtbar_bis.\n')
    for a in ['wdh_runde_min <= wdh_runde_max_bis_kl6 <= wdh_runde_max', 'cockpit_nachpruefung_richtig <= cockpit_nachpruefung_anzahl', 'advent_start + 23 Tage <= advent_nachholen_bis <= advent_start + 60 Tage', 'advent_nachholen_bis <= advent_sichtbar_bis']: L.append('- ' + a + ' (hart)')
    L.append('- Weich (nur Hinweis): misch_jede_bis_kl6 >= misch_jede; sterne_uebung_mit_hilfe <= sterne_uebung_richtig; sterne_landung_ohne_fehler >= wenig_fehler >= sonst; sterne_expedition_fehlerfrei >= geschafft')
    L.append('\n## Gesperrt sichtbar / später / nicht einstellbar\n')
    for x in R:
        if x['einstellbar'] == 'nein-gesperrt': L.append(f"- gesperrt `{x['schluessel']}`: {x['begruendung'].split(' (laut')[0]}")
    for x in R:
        if x['einstellbar'] == 'spaeter': L.append(f"- später `{x['schluessel']}`: {x['begruendung'].split(' (Entscheidung')[0]}")
    L.append('- später: 6 Besprechen-Zusatzpunkte (Knobel, selbst berichtigt, Zahlendreher, Flugtest doppelt, Expeditionen, zwei Tage): eigenes Paket')
    inn = [x['schluessel'] for x in R if x['einstellbar'] == 'nein-innere-Regel']
    L.append('- nein, innere Regeln (Sperrfrist, Stau-Takt, Erlass): ' + ', '.join('`' + k + '`' for k in inn))
    for x in R:
        if x['einstellbar'] == 'nein-technisch': L.append(f"- nein, technisch `{x['schluessel']}`: {x['begruendung'].split(';')[0]}")
    t = '\n'.join(L) + '\n'
    (PLAN / 'einstellungen-bereiche.md').write_text(t, encoding='utf8')
    return len(t)

def bette_ein():
    if not HTML.exists(): print('Entwurf fehlt, nichts eingebettet'); return
    keep = ['schluessel', 'gruppe', 'untergruppe', 'einstellbar', 'titel', 'erklaerung', 'typ', 'min', 'max', 'schritt', 'einheit', 'standard', 'heutiger_wert', 'wirkung_ab', 'wirkung_hinweis', 'risiko', 'risiko_grund', 'status',
            'optionen', 'aus_wert', 'aus_label', 'an_label', 'an_standard', 'bereich_geschaetzt', 'stufe', 'stufe_grund', 'block', 'nur_verlaengern', 'json_typ', 'begruendung']
    regeln = []
    for x in R:
        if x['einstellbar'] in ('ja', 'nein-gesperrt') or True:
            d = {k: x[k] for k in keep if k in x}
            if x['einstellbar'] in ('nein-innere-Regel', 'nein-technisch', 'spaeter'):
                d = {k: d[k] for k in ('schluessel', 'gruppe', 'einstellbar', 'titel') if k in d}
            regeln.append(d)
    j = json.dumps(dict(gruppen=G, stufen=STUFEN, regeln=regeln), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    s = HTML.read_text(encoding='utf8')
    n = re.subn(r'(<script type="application/json" id="katalog">).*?(</script>)', lambda m: m.group(1) + j + m.group(2), s, count=1, flags=re.S)
    assert n[1] == 1, 'Katalog-Block nicht gefunden'
    HTML.write_text(n[0], encoding='utf8')

if __name__ == '__main__':
    meta, fe = schreibe_json(); schreibe_md(meta, fe); n = schreibe_bereiche(); bette_ein()
    z = meta['zaehlung']
    print('Einträge', z['regeln_im_katalog'], 'einstellbar', z['einstellbar'], z['je_stufe'], 'gesperrt', z['gesperrt'], 'später', z['spaeter'], 'innere', z['nein_innere_regel'], 'technisch', z['nein_technisch'], 'Bereiche-Zeichen', n)
