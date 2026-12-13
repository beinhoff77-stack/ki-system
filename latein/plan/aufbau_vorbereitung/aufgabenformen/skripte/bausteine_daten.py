# -*- coding: utf-8 -*-
"""Bausteinsaetze fuer 12 Versuchssaetze (Phase 1 = rein regelhaft erzeugt, VOR dem Lesen der falschen
Testantworten dieser 12 Saetze). Phase 2 steht in bausteine_phase2.py (NACH dem Lesen, optimistisch).

Aufbau je Satz:
  ok   : (rolle, text)                       richtige Bausteine (Buchbedeutungen / Vorlage Helfer A)
  dis  : (rolle, text, fehlercode, quelle)   Stoerbausteine; gehoeren zur Rolle des Wortes, das sie verfehlen
  pat  : erlaubte Reihenfolgen als Rollenfolgen. Schreibweise: ROLLE | [ROLLE] optional |
         <A B C> beliebige Reihenfolge | (X Y|Z) Alternativen
Fehlercodes: K Kasus/Artikel, N Numerus, P Person, T Tempus/Modus/Diathese, V Vokabelverwechslung,
             NEG Verneinung, U Richtung/Praeposition/kleiner Sinnunterschied
Quellen der Stoerbausteine (Phase 1 nur regelhafte):
  auto:K   andere Kasusform desselben deutschen Wortes (braucht deutsches Formenlexikon)
  auto:N   Singular/Plural-Gegenstueck (dto.)
  auto:T   andere Zeit/Person der deutschen Verbform (dto.)
  auto:VW  Verwechslungspartner aus analyse_verwechslung.json, Lektion <= Stand des Satzes (Bestandsdaten)
  auto:NEG festes Baustein 'nicht' (immer dabei)
"""

NEGD = ("NEGT", "nicht", "NEG", "auto:NEG")

BOARDS = {
"S1-01": dict(
  ok=[("DOM","die Herrin"),("SERV","dem Sklaven"),("SERV","dem Diener"),("VIN","Wein"),("VIN","den Wein"),("VERB","gibt")],
  dis=[("DOM","der Herrin","K","auto:K"),("DOM","die Herrinnen","N","auto:N"),("DOM","der Herr","V","auto:VW"),
       ("SERV","der Sklave","K","auto:K"),("SERV","den Sklaven","K","auto:K"),("SERV","die Sklaven","N","auto:N"),
       ("VIN","der Wein","K","auto:K"),
       ("VERB","geben","N","auto:T"),("VERB","gab","T","auto:T"),("VERB","gibst","P","auto:T"),NEGD],
  pat=["DOM VERB SERV VIN","DOM VERB VIN SERV","SERV VERB DOM VIN","VIN VERB DOM SERV"]),
"S1-04": dict(
  ok=[("SERV","die Sklaven"),("SERV","die Diener"),("VERB","eilen"),("CUM","mit dem Herrn"),("AD","zum Forum")],
  dis=[("SERV","der Sklave","N","auto:N"),("SERV","den Sklaven","K","auto:K"),
       ("VERB","eilt","N","auto:T"),("VERB","eilte","T","auto:T"),
       ("CUM","mit den Herren","N","auto:N"),("CUM","mit der Herrin","V","auto:VW"),
       ("AD","zu den Foren","N","auto:N"),NEGD],
  pat=["SERV VERB CUM AD","SERV VERB AD CUM","CUM VERB SERV AD","AD VERB SERV CUM"]),
"S1-05": dict(
  ok=[("FUR","der Dieb"),("VERB","rennt"),("VERB","läuft"),("PORT","durch die Tür"),("PORT","durch das Tor"),
      ("TAB","in den Laden"),("TAB","ins Wirtshaus"),("HIN","hinein")],
  dis=[("FUR","die Diebe","N","auto:N"),("FUR","den Dieb","K","auto:K"),
       ("VERB","rennen","N","auto:T"),("VERB","rannte","T","auto:T"),
       ("PORT","durch die Türen","N","auto:N"),
       ("TAB","in dem Laden","K","auto:K"),("TAB","in die Läden","N","auto:N"),NEGD],
  pat=["FUR VERB PORT TAB [HIN]","PORT VERB FUR TAB","TAB VERB FUR PORT"]),
"S1-09": dict(
  ok=[("WIR","wir"),("HOER","hören"),("DICH","dich"),("ABER","aber"),("ABER","jedoch"),("IHR","ihr"),("SCHW","schweigt")],
  dis=[("WIR","uns","K","auto:K"),("WIR","ich","P","auto:T"),
       ("HOER","hörst","P","auto:T"),("HOER","hörte","T","auto:T"),
       ("DICH","dir","K","auto:K"),("DICH","du","K","auto:K"),
       ("IHR","euch","K","auto:K"),
       ("SCHW","schweigen","P","auto:T"),("SCHW","schwieg","T","auto:T"),NEGD],
  pat=["(WIR HOER DICH|DICH HOER WIR) ABER (IHR SCHW|SCHW IHR)","WIR HOER DICH IHR ABER SCHW",
       "(IHR SCHW|SCHW IHR) ABER (WIR HOER DICH|DICH HOER WIR)"]),
"S2-01": dict(
  ok=[("RED","die Rede des Konsuls"),("VON","von vielen Bürgern"),("ORT","auf dem Forum"),("ORT","auf dem Marktplatz"),
      ("ADV","gern"),("ADV","gerne"),("AUX","wird"),("PP","gehört"),("PP","angehört")],
  dis=[("RED","die Reden des Konsuls","N","auto:N"),("RED","die Rede der Konsuln","N","auto:N"),
       ("VON","viele Bürger","K","auto:K"),("VON","von dem Bürger","N","auto:N"),
       ("ORT","auf das Forum","K","auto:K"),("ORT","auf den Foren","N","auto:N"),
       ("AUX","wurde","T","auto:T"),("AUX","werden","N","auto:T"),
       ("PP","hörte","T","auto:T"),NEGD],
  pat=["RED AUX <VON ORT ADV> PP","ORT AUX RED <VON ADV> PP"]),
"S2-02": dict(
  ok=[("NUN","der Bote"),("RIEF","rief"),("DASS","dass"),("FEI","die Feinde"),("SICH","sich"),("ISCH","schon"),("ISCH","bereits"),
      ("TOR","den Toren der Stadt"),("TOR","den Stadttoren"),("NAH","näherten"),("NAH","nähern")],
  dis=[("NUN","die Boten","N","auto:N"),("NUN","den Boten","K","auto:K"),
       ("RIEF","ruft","T","auto:T"),("RIEF","riefen","N","auto:T"),
       ("FEI","der Feind","N","auto:N"),("FEI","den Feinden","K","auto:K"),
       ("TOR","dem Tor der Stadt","N","auto:N"),("TOR","den Toren der Städte","N","auto:N"),
       ("NAH","näherte","N","auto:T"),("NAH","nähert","N","auto:T"),NEGD],
  pat=["NUN RIEF DASS (FEI SICH|SICH FEI) <ISCH TOR> NAH"]),
"S2-06": dict(
  ok=[("STADT","die Stadt"),("AUX","wurde"),("VON","von den Feinden"),("PP","überwältigt"),("PP","überfallen"),
      ("ABER","aber"),("ABER","jedoch"),("CIV","die Bürger"),("VERZ","verzweifelten"),("NICHT","nicht"),
      ("AUXI","ist"),("WORD","worden"),("HAB","haben"),("VERZP","verzweifelt")],
  dis=[("STADT","die Städte","N","auto:N"),("STADT","der Stadt","K","auto:K"),
       ("AUX","wird","T","auto:T"),("AUX","wurden","N","auto:T"),
       ("VON","von dem Feind","N","auto:N"),("VON","die Feinde","K","auto:K"),
       ("PP","überwältigte","T","auto:T"),
       ("CIV","der Bürger","N","auto:N"),("CIV","den Bürgern","K","auto:K"),
       ("VERZ","verzweifeln","T","auto:T"),("VERZ","verzweifelte","N","auto:T"),
       ("NICHT","denn","V","auto:VW")],
  pat=["STADT (AUX VON PP|AUXI VON PP WORD) ABER CIV (VERZ NICHT|HAB NICHT VERZP)",
       "STADT (AUX VON PP|AUXI VON PP WORD) CIV (VERZ NICHT|HAB NICHT VERZP)",
       "STADT (AUX VON PP|AUXI VON PP WORD) CIV ABER (VERZ NICHT|HAB NICHT VERZP)",
       "STADT (AUX VON PP|AUXI VON PP WORD) CIV (VERZ NICHT ABER|VERZ ABER NICHT)"]),
"S2-08": dict(
  ok=[("KONJ","nachdem"),("KONJ","als"),("NUN","der Bote"),("DEV","vom Sieg"),("NARR","erzählt hatte"),("NARR","berichtet hatte"),
      ("CIV","die Bürger"),("FROH","froh"),("FROH","fröhlich"),("ZUM","zum Tempel"),("VPR","rannten"),("VPR","liefen")],
  dis=[("NUN","die Boten","N","auto:N"),("NUN","den Boten","K","auto:K"),
       ("DEV","vom Sieger","V","auto:VW"),("DEV","von den Siegen","N","auto:N"),
       ("NARR","erzählte","T","auto:T"),("NARR","erzählen","T","auto:T"),
       ("CIV","der Bürger","N","auto:N"),("CIV","den Bürgern","K","auto:K"),
       ("ZUM","zur Zeit","V","auto:VW"),("ZUM","zu den Tempeln","N","auto:N"),
       ("VPR","rannte","N","auto:T"),("VPR","rennen","T","auto:T")],
  pat=["KONJ NUN DEV NARR VPR CIV <FROH ZUM>","CIV VPR <FROH ZUM> KONJ NUN DEV NARR"]),
"S3-01": dict(
  ok=[("KONJ","nachdem"),("KONJ","als"),("FEI","die Feinde"),("BES","besiegt worden waren"),("BES","besiegt wurden"),
      ("PRP","nach dem Sieg über die Feinde"),
      ("IMP","der Feldherr"),("KEHR","kehrte"),("KEHR","ging"),("CUM","mit den Soldaten"),("AD","zur Stadt"),("AD","in die Stadt"),
      ("ZUR","zurück"),("UM","um"),("SEN","vom Senat"),("PRA","eine Belohnung"),("PRA","die Belohnung"),("PET","zu fordern"),("PET","zu verlangen")],
  dis=[("FEI","den Feinden","K","auto:K"),
       ("BES","besiegt werden","T","auto:T"),("BES","gesehen worden waren","V","auto:VW"),("BES","besiegt hatten","T","auto:T"),
       ("IMP","die Feldherren","N","auto:N"),
       ("KEHR","kehrten","N","auto:T"),("KEHR","gab","V","auto:VW"),
       ("CUM","mit dem Soldaten","N","auto:N"),
       ("AD","in der Stadt","K","auto:K"),("AD","zu den Städten","N","auto:N"),
       ("SEN","vom Senator","V","auto:VW"),("SEN","dem Senat","K","auto:K"),
       ("PRA","die Belohnungen","N","auto:N"),
       ("PET","zurückzuverlangen","V","auto:VW"),NEGD],
  pat=["KONJ FEI BES KEHR IMP <CUM AD> ZUR UM <SEN PRA> PET",
       "IMP KEHR <CUM AD> ZUR KONJ FEI BES UM <SEN PRA> PET",
       "PRP KEHR IMP <CUM AD> ZUR UM <SEN PRA> PET"]),
"S3-03": dict(
  ok=[("WENN","wenn"),("WENN","falls"),("BOTE","der Bote"),("NICHT","nicht"),("SOSP","so spät"),("SOSP","zu spät"),
      ("TOR","zu den Toren der Stadt"),("TOR","zu den Stadttoren"),("GEK","gekommen wäre"),
      ("HAET","hätten"),("CIV","die Bürger"),("PAT","ihre Heimat"),("PAT","ihr Vaterland"),("SERV","retten"),("KOENN","können")],
  dis=[("BOTE","die Boten","N","auto:N"),("BOTE","den Boten","K","auto:K"),
       ("GEK","gekommen ist","T","auto:T"),("GEK","gekommen war","T","auto:T"),("GEK","käme","T","auto:T"),
       ("HAET","haben","T","auto:T"),("HAET","hatten","T","auto:T"),
       ("CIV","der Bürger","N","auto:N"),
       ("PAT","seine Heimat","P","auto:T"),("PAT","deine Heimat","V","auto:VW"),
       ("SERV","dienen","V","auto:VW"),
       ("KOENN","konnten","T","auto:T"),("KOENN","stellen","V","auto:VW"),
       ("SOSP","dann","V","auto:VW"),
       ("TOR","zum Tor der Stadt","N","auto:N"),("TOR","zu den Dichtern der Stadt","V","auto:VW")],
  pat=["WENN BOTE (NICHT SOSP TOR|TOR NICHT SOSP) GEK HAET CIV PAT SERV KOENN",
       "HAET CIV PAT SERV KOENN WENN BOTE (NICHT SOSP TOR|TOR NICHT SOSP) GEK"]),
"S3-08": dict(
  ok=[("CONS","der Konsul"),("FUE","fürchtete"),("DASS","dass"),("FEI","die Feinde"),("ST","die Stadt"),("TAG","vor Tagesanbruch"),
      ("KON","erobern würden"),("KON","erobern könnten"),("KON","eroberten"),("UND","und"),("BEF","befahl"),("DAHER","daher"),("DAHER","deshalb"),
      ("ER","er"),("SOLD","den Soldaten"),("MAU","die Mauern"),("BEW","zu bewachen")],
  dis=[("CONS","die Konsuln","N","auto:N"),
       ("FUE","fürchtet","T","auto:T"),("FUE","fürchteten","N","auto:T"),
       ("FEI","der Feind","N","auto:N"),
       ("ST","der Stadt","K","auto:K"),("ST","die Städte","N","auto:N"),
       ("TAG","vor dem Gesetz","V","auto:VW"),
       ("KON","erobert","T","auto:T"),
       ("BEF","befiehlt","T","auto:T"),("BEF","befahlen","N","auto:T"),
       ("ER","sie","P","auto:T"),
       ("SOLD","die Soldaten","K","auto:K"),("SOLD","dem Soldaten","N","auto:N"),
       ("MAU","die Mauer","N","auto:N"),
       ("BEW","bewacht","T","auto:T"),NEGD],
  pat=["CONS FUE DASS FEI <ST TAG> KON [UND] BEF DAHER SOLD MAU BEW",
       "CONS FUE DASS FEI <ST TAG> KON [UND] ER BEF DAHER SOLD MAU BEW",
       "CONS FUE DASS FEI <ST TAG> KON [UND] DAHER BEF ER SOLD MAU BEW",
       "CONS FUE DASS FEI <ST TAG> KON [UND] BEF ER DAHER SOLD MAU BEW"]),
"S3-09": dict(
  ok=[("DUX","der Anführer"),("WUSSTE","wusste"),("DASS","dass"),("FEI","die Feinde"),("MOX","bald"),("ZUM","zum Lager"),
      ("KOM","kommen würden"),("KOM","kämen"),("UND","und"),("WOLLTE","wollte"),("DAHER","daher"),("DAHER","deshalb"),
      ("ER","er"),("NICHT","nicht"),("RUH","ruhen"),("RUH","ausruhen")],
  dis=[("DUX","die Anführer","N","auto:N"),("DUX","den Anführer","K","auto:K"),("DUX","das Licht","V","auto:VW"),
       ("WUSSTE","weiß","T","auto:T"),("WUSSTE","wusste nicht","V","auto:VW"),
       ("FEI","der Feind","N","auto:N"),
       ("ZUM","zu den Lagern","N","auto:N"),
       ("KOM","kamen","T","auto:T"),("KOM","geschehen würden","V","auto:VW"),("KOM","finden würden","V","auto:VW"),
       ("WOLLTE","will","T","auto:T"),("WOLLTE","wollten","N","auto:T"),
       ("ER","sie","P","auto:T")],
  pat=["DUX WUSSTE DASS FEI <MOX ZUM> KOM [UND] WOLLTE DAHER NICHT RUH",
       "DUX WUSSTE DASS FEI <MOX ZUM> KOM [UND] ER WOLLTE DAHER NICHT RUH",
       "DUX WUSSTE DASS FEI <MOX ZUM> KOM [UND] DAHER WOLLTE ER NICHT RUH",
       "DUX WUSSTE DASS FEI <MOX ZUM> KOM [UND] WOLLTE ER DAHER NICHT RUH"]),
}
