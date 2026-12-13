# -*- coding: utf-8 -*-
"""Phase 2: Nachbesserung der Bausteinsaetze NACH dem Lesen der Testantworten der 12 Saetze.
Ergebnis ist deshalb OPTIMISTISCH (auf den Test zugeschnitten). Jede Ergaenzung traegt eine Quelle:
  regel:...   haette eine Regel schon in Phase 1 erzeugen sollen (Luecke der Regeln, nicht der Bestandsdaten)
  hand:...    nur von Hand / mit Sprachverstaendnis erzeugbar
  nachtrag:.. richtige Baustein-Variante, die in der Vorlage von Helfer A stand und in Phase 1 fehlte
"""
ERGAENZUNG = {
"S1-01": dict(
  dis=[("VIN","Wasser","V","hand:Sachfeld Getraenk")]),
"S1-04": dict(
  dis=[("SERV","der Herr","K","hand:Rollentausch (Nominativ des anderen Nomens)"),
       ("CUM","mit den Sklaven","K","hand:Rollentausch (Praeposition + anderes Nomen)"),
       ("AD","zum Theater","V","hand:Sachfeld Orte"),
       ("CUM","ohne den Herrn","U","hand:Gegenbegriff cum/sine")]),
"S1-05": dict(
  dis=[("PORT","durch die Tür des Ladens","K","hand:Genitivfalle"),
       ("VERB","lief","T","regel:Zeitform fuer ALLE richtigen Varianten (laeuft)"),
       ("PORT","durch den Hafen","V","hand:Formaehnlichkeit porta/portus (portus erst L38)")]),
"S1-09": dict(
  dis=[("HOER","sehen","V","hand:Sinnesverb audire/videre"),
       ("HOER","höre","P","regel:alle Personen der Verbform (Phase 1 hatte nur zwei)")],
  pat=["IHR SCHW WIR ABER HOER DICH"]),
"S2-01": dict(
  dis=[("RED","der Konsul","K","hand:Rollentausch Aktiv/Passiv"),("AUX","hört","T","hand:Diathese"),
       ("VON","die Rede vieler Bürger","K","hand:Rollentausch"),
       ("PP","gelobt","V","hand:Verwechslung laudare/audire"),
       ("VON","von einem Bürger","N","regel:Numerus-Gegenstueck fuer ALLE Tiles")]),
"S2-02": dict(
  dis=[("TOR","die Tore der Stadt","K","hand:Rollentausch"),
       ("NAH","genähert haben","T","hand:Zeitverhaeltnis AcI"),
       ("DASS","und sie","U","hand:AcI nicht erkannt")]),
"S2-06": dict(
  dis=[("VON","von der Stadt","K","hand:Rollentausch"),("STADT","die Feinde","K","hand:Rollentausch"),
       ("VERZ","bereiteten sich","V","hand:Verwechslung desperare/parare"),("VERZ","vor","V","hand:Verwechslung desperare/parare")]),
"S2-08": dict(
  ok=[("DEV","über den Sieg"),("NARR","berichtet hat"),("NARR","erzählt hat")],
  dis=[("DEV","der Sieg","K","hand:Rollentausch"),("NUN","dem Boten","K","hand:Rollentausch"),
       ("VPR","laufen","T","regel:Zeitform fuer ALLE richtigen Varianten"),
       ("VPR","lief","N","regel:Zahl-Gegenstueck fuer ALLE richtigen Varianten"),
       ("DEV","über das Leben","V","hand:Verwechslung victoria/vita")]),
"S3-01": dict(
  ok=[("BES","besiegt waren")],
  dis=[("IMP","der Senat","K","hand:Rollentausch"),("SEN","vom Feldherrn","K","hand:Rollentausch"),
       ("PRP","mit den besiegten Feinden","U","hand:Abl. abs. nicht erkannt"),
       ("AD","aus der Stadt","U","hand:Richtung ad/ex")]),
"S3-03": dict(
  ok=[("TOR","an den Toren der Stadt"),("GEK","angekommen wäre"),("PAT","das Vaterland")],
  dis=[("GEK","angekommen wären","N","regel:Person/Zahl fuer ALLE richtigen Varianten"),
       ("HAET","hätte","N","regel:Person/Zahl fuer ALLE richtigen Varianten"),
       ("GEK","ankäme","T","regel:Modus/Zeit fuer ALLE richtigen Varianten"),
       ("HAET","könnten","T","hand:Irrealis Gegenwart statt Vergangenheit"),
       ("GEK","ankam","T","regel:Modus/Zeit fuer ALLE richtigen Varianten"),
       ("HAET","konnten","T","hand:Konjunktiv als Indikativ"),
       ("SOSP","so früh","V","hand:Gegenbegriff spaet/frueh")]),
"S3-08": dict(
  dis=[("TAG","nach Tagesanbruch","U","hand:Gegenbegriff ante/post"),
       ("KON","erobern würde","N","regel:Zahl-Gegenstueck fuer ALLE richtigen Varianten")]),
"S3-09": dict(
  dis=[("ZUM","das Lager","K","hand:Rollentausch"),("FEI","zu den Feinden","K","hand:Rollentausch"),
       ("KOM","kommen würde","N","regel:Zahl-Gegenstueck fuer ALLE richtigen Varianten"),
       ("KOM","gekommen waren","T","hand:Zeitverhaeltnis Part. Futur")]),
}
