# -*- coding: utf-8 -*-
"""Teil 3: saetze.json -> saetze_v2.json (ChatGPT 1803-1806). python3 -I saetze_v2.py"""
import json, copy
D = '/home/claude/latein/plan/aufbau_vorbereitung/versuch_varianten/'
S = json.load(open(D + 'saetze.json', encoding='utf-8'))
out = copy.deepcopy(S); X = {s['id']: s for s in out}
def ers(o, a, b):
    """ersetzt in allen String-Werten rekursiv; gibt Anzahl zurueck"""
    n = 0
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str) and a in v: o[k] = v.replace(a, b); n += v.count(a)
            elif isinstance(v, (dict, list)): n += ers(v, a, b)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, str) and a in v: o[i] = v.replace(a, b); n += v.count(a)
            elif isinstance(v, (dict, list)): n += ers(v, a, b)
    return n
def einmal(s, feld, a, b):
    assert s[feld].count(a) == 1, (s['id'], feld, a, s[feld].count(a)); s[feld] = s[feld].replace(a, b)
for _i in X: X[_i]['aenderung_v2'] = []
def aend(i, t): X[_i if False else i]['aenderung_v2'].append(t)
# --- Latein ---
n = ers(X['S2-10'], 'vēnerīs', 'vēneris'); assert n == 4, n; aend('S2-10', 'Latein, Analyse, Wortnachweis und Zweifel: vēnerīs → vēneris (%d Stellen)' % n)
X['S2-10']['zweifel'] = 'vēneris (Futur II, kurzes i wie fueris in F8 L24; die übliche Schulmarkierung vēnerīs gehört zum Konjunktiv Perfekt, historische Quantitätsschwankungen sind kein Lernziel). Ohne Längenzeichen formgleich mit Konjunktiv Perfekt (erst L45); im sī-Satz auf Stand L35 eindeutig Futur II. ad oppidum nennt zunächst das Ziel, nicht zwingend den Eintritt.'
aend('S2-10', 'Zweifel neu gefasst')
n = ers(X['S3-05'], 'lēgendō', 'legendō'); n2 = ers(X['S3-05'], 'lēgendīs', 'legendīs')
aend('S3-05', 'Latein, Analyse, Wortnachweis, Zweifel: lēgendō → legendō (%d Stellen), lēgendīs → legendīs (%d)' % (n, n2))
s = X['S3-05']; einmal(s, 'analyse', "Erweitertes Gerundium legendō (Abl. Sg., instrumental) mit Akk.-Objekt librōs antīquōs: 'durch das Lesen alter Bücher'.", "Erweitertes Gerundium legendō (Abl. Sg., instrumental, Präsensstamm leg- von legere, nicht Perfektstamm lēg-) mit Akk.-Objekt librōs antīquōs: 'durch das Lesen alter Bücher'; māiōrum = Gen. Pl. 'der Vorfahren' (L30).")
aend('S3-05', 'Analyse: Präsensstamm leg-, māiōrum (L30) ergänzt')
# S3-08: Bestand pruefen
W = json.load(open('/home/claude/latein/bestand/woerter.json', encoding='utf-8')); ws = W if isinstance(W, list) else W['woerter']
b = [w for w in ws if w['id'] == 'W-B1-L17-12'][0]; assert 'iūssī' in b['buch_latein'], b
n = ers(X['S3-08'], 'iussit', 'iūssit'); assert n == 3, n
aend('S3-08', 'Latein, Analyse, Wortnachweis: iussit → iūssit (%d Stellen); Bestand W-B1-L17-12 „iubēre, iubeō, iūssī“ schreibt iūssī, W-B2-L34-04 „iūssī, iussum“' % n)

Z = {  # id -> (zusatz_richtig, hinweise)
 'S1-01': (['Die Herrin gibt dem Sklaven etwas Wein.', 'Die Herrin reicht dem Sklaven Wein.'], ['1803: Muster richtig; unbestimmte Menge („etwas Wein“) und „reicht“ fehlten.']),
 'S1-02': (['Die Eltern loben ihre Kinder mit Freude.'], ['1803: Muster richtig. ChatGPT nennt außerdem „Ihre Kinder loben die Eltern gerne.“ nur als Beispiel für die deutsche Kasusgleichheit (Nominativ = Akkusativ): nicht als zusätzliche richtige Lösung übernommen (die Rollen wären vertauscht, in der Vorlage ausdrücklich ausgeschlossen); Kontext nicht als verlässlichen Rollentest verwenden.']),
 'S1-03': (['Warum ist der Senator nicht auf dem Forum?', 'Wieso fehlt der Senator auf dem Marktplatz?'], ['1803: Muster „auf dem Forum da“ unnötig doppelt: Musterlösung ohne „da“. Hilfe-Lesart von adesse ohne erkennbaren Empfänger nicht als Standard werten. 1806: „ohne da akzeptieren“ ist damit durch zusatz_richtig gedeckt; „Marktplatz“ ist eine Wiedergabe von forum, die die Vorlage bisher nicht führt.']),
 'S1-04': (['Die Sklaven beeilen sich, mit ihrem Herrn zum Forum zu kommen.', 'Die Diener eilen zusammen mit dem Herrn zum Forum.'], ['1803: Muster richtig.']),
 'S1-05': (['Der Dieb läuft durch die Tür ins Geschäft.'], ['1803: beide Richtungsangaben richtig; porta und taberna im Bestand passend.']),
 'S1-06': (['Auf dem Forum zu schlafen ist dem Sklaven nicht erlaubt.', 'Der Sklave hat keine Erlaubnis, auf dem Forum zu schlafen.'], ['1803: „Möglichkeit“ als Buchbedeutung von licet vorhanden, „Erlaubnis“ naheliegender.']),
 'S1-07': (['Komm zu mir, mein Freund, und öffne die Tür!'], ['1803: Vokativ und beide Imperative richtig.']),
 'S1-08': (['Der Sohn des Senators sitzt gemeinsam mit seinen Freunden im Theater.'], ['1803: amīcīs isoliert auch feminin möglich (so schon aufgenommen).']),
 'S1-09': (['Wir hören dich, doch ihr schweigt.', 'Wir hören dich, aber ihr sagt nichts.'], ['1803: Personenwechsel richtig.']),
 'S1-10': (['Noch sehen wir sie in der Gasse nicht.', 'Bis jetzt sehen wir sie im Dorf nicht.'], ['1803: eam Akk. Sg. f., nōndum korrekt; ohne Kontext muss keine bestimmte Person ergänzt werden. Stufe 1 gesamt: bereits bei vier Wörtern entstehen Lücken; als Positivliste brauchbar, bei Nichttreffer keine automatische Fehlermeldung.']),
 'S2-01': (['Viele Bürger hören sich auf dem Forum gern die Rede des Konsuls an.'], ['1804: korrekt, audītur kongruiert mit ōrātiō.']),
 'S2-02': (['Der Bote rief, dass die Feinde den Stadttoren bereits näherkommen.', 'Der Bote rief, die Feinde rückten schon an die Stadttore heran.'], ['1804: appropinquāre mit ad + Akk. möglich, auch portīs urbis als Dativ. Zusammenschreibung („näherkommen“) zusätzlich prüfen. ChatGPTs Fassung „… seien schon auf dem Weg zu den Stadttoren und kämen ihnen näher“ wäre unnötig erweitert und ist nicht aufgenommen.']),
 'S2-03': (['Der Lehrer denkt, dass die Jungen die Geschichte vom Krieg nicht begriffen haben.'], ['1804: intellēxisse vorzeitig. Nicht jede Buchbedeutung passt: „die Geschichte erkannt“ nicht generell freigeben (Vorlage prüfen, nicht geändert).']),
 'S2-04': (['Nachdem sein Herr ihn gerufen hatte, lief der Sklave sofort zum Forum.'], ['1804: aktive Auflösung im Nebensatz fehlte. Annahme: eine sinngleiche aktive Umformung zählt, außer die Aufgabenstellung verlangt Passiv. S2-04/05/07 brauchen Alternativen für den Satzbau.']),
 'S2-05': (['Die Mutter beobachtete ihren Sohn lange, während er im Bett schlief.'], ['1804: PPA gleichzeitig zu spectābat; Muster richtig.']),
 'S2-06': (['Die Feinde überwältigten die Stadt, doch die Bürger verloren nicht die Hoffnung.'], ['1804: oppressa est und dēspērāvērunt korrekt; Aktivform zählt (Annahme siehe S2-04).']),
 'S2-07': (['Der Anführer dachte, dass so wenige Soldaten diese Stadt nicht verteidigen könnten.'], ['1804: nōn verneint die Möglichkeit, nicht primär die Personengruppe; „nicht von wenigen“ nicht pauschal mit „von wenigen nicht“ gleichsetzen. Die Wiedergabe enthält „so“, das im Latein nicht steht; von ChatGPT so genannt, unverändert übernommen.']),
 'S2-08': (['Nachdem der Bote vom Sieg berichtet hatte, liefen die Bürger voller Freude zum Tempel.'], ['1804: postquam + Perfekt, laetī kongruent.']),
 'S2-09': (['Heute sollst du die Bücher lesen, die dein Vater dir geschenkt hat.', 'Du musst heute die Bücher lesen, die dir dein Vater schenkte.'], ['1804: quōs Akk. Pl.; dēbēre als Verpflichtung. 1806: der Relativsatz muss auch im Nachfeld akzeptiert werden (einziger verschachtelter Baustein, Regressionstest vorsehen).']),
 'S2-10': (['Wenn du bei der Stadt angekommen bist, wirst du meine Freunde auf dem Forum finden.'], ['1804: Latein geändert zu vēneris (Futur II mit kurzem i wie fueris in F8 L24; vēnerīs ist die übliche Schulmarkierung des Konjunktiv Perfekt; historische Quantitätsschwankungen sind kein Lernziel). ad bezeichnet zunächst das Ziel, nicht zwingend den Eintritt: die Musterlösung „in die Stadt gekommen“ bleibt sinngemäß möglich.']),
 'S3-01': (['Nach dem Sieg über die Feinde kehrte der Feldherr mit seinen Soldaten zur Stadt zurück, um den Senat um eine Belohnung zu bitten.'], ['1805: Analyse „Nebenzeitigkeit“ ersetzt durch „Nebentempus nach historischem Perfekt, angestrebtes Ziel“; Muster „zur Stadt“ genauer als „in die Stadt“.']),
 'S3-02': (['Während der Konsul auf dem Forum eine Rede hielt, war plötzlich lautes Geschrei zu hören.'], ['1805: cum narrativum, audītus est kongruent; Muster verständlich, die Zusatzfassung ist natürlicher.']),
 'S3-03': (['Wäre der Bote nicht so spät an den Stadttoren angekommen, hätten die Bürger ihre Heimat retten können.'], ['1805: Irrealis im Muster bewahrt. „nicht zu spät“ nicht automatisch für nōn tam sērō werten. 1806: „zu den Stadttoren angekommen“ wird durch freie Kombination erzeugbar, richtig sind „an den Stadttoren angekommen“ oder „zu den Stadttoren gekommen“; Ort und Verb koppeln (Vorlage nicht geändert).']),
 'S3-04': (['Der Lehrer fragte die Jungen, was in dem kleinen Buch stand, aber keiner traute sich zu antworten.'], ['1805: audēre IST Semideponens, audēbat ist aktives Imperfekt (Analyse korrigiert). „geschrieben stehe“ als Zustand möglich, zeigt Vorzeitigkeit nicht sicher; Leitlösung „… was in das Büchlein geschrieben worden war …“ (Musterlösung entsprechend, mit „in dem“, siehe aenderungen_v2.md).']),
 'S3-05': (['Indem die jungen Männer alte Bücher lesen, können sie viel über das Leben ihrer Vorfahren lernen.'], ['1805: zwingend lēgendō → legendō (Präsensstamm leg-, nicht Perfektstamm lēg-); instrumentaler Ablativ des Gerundiums darf librōs antīquōs als Akkusativobjekt haben; Gerundivum librīs antīquīs legendīs möglich, aber erst L62; māiōrum gemäß L30. Vgl. Bennett New Latin Grammar §338–339 und F8 L55 G2 S (Quellen von ChatGPT genannt).']),
 'S3-06': (['Ich wünschte, mein Sohn wäre jetzt hier zu Hause! Ich vermisse ihn nämlich ständig.'], ['1805: Muster besser in zwei Sätzen (Musterlösung geteilt); utinam + Impf., domī Lokativ korrekt. Die Zusatzfassung enthält „hier“, das nicht im Latein steht; von ChatGPT so genannt.']),
 'S3-07': (['Ein gewisser alter Mann, der schon viele Jahre im Dorf lebte, klagte, sein Sohn habe ihn verlassen.'], ['1805: Zeitdauer Akk., querēbātur Deponens, sē verweist auf senex. 1806: Aktivlösung mit Sohn als Handelndem akzeptieren, vertauschte Rollen zurückweisen.']),
 'S3-08': (['Der Konsul befürchtete, die Feinde könnten die Stadt vor Tagesanbruch erobern. Deshalb gab er den Soldaten den Befehl, die Mauern zu bewachen.'], ['1805: iussit → iūssit nach Bestand (iūssī in W-B1-L17-12; ChatGPT nennt W-B1-L17-18, das ist iuvenis). nē hier positiv; 1806: ein zusätzliches „nicht“ muss auffallen.']),
 'S3-09': (['Der Heerführer wusste, dass die Feinde bald beim Lager eintreffen würden. Darum wollte er sich nicht ausruhen.'], ['1805: ventūrōs bezieht sich auf hostēs; ad castra nicht zwingend „ins Lager“. 1806: DUX/ER wie vorgesehen koppeln, bei „Anführerin … er“ prüfen.']),
 'S3-10': (['Während sich die Königin für die Gefangenen einsetzte, beschloss der König trotz seines Zorns, sie freizulassen.'], ['1805: ōrāre prō aliquō belegt (Lewis & Short s. v. oro, Quelle von ChatGPT); Muster „für die Gefangenen bat“ wenig natürlich (Musterlösung unverändert gelassen); auch „Fürbitte“ möglich; Beten und Kausalität nur bei passender Kontextlesart, nicht erzwingen.']),
}
assert set(Z) == set(X)
for i, (zs, h) in Z.items():
    X[i]['zusatz_richtig'] = zs; X[i]['chatgpt_hinweise'] = h
# --- Analysen / Musterloesungen ---
s = X['S1-03']; einmal(s, 'musterloesung', 'nicht auf dem Forum da?', 'nicht auf dem Forum?'); aend('S1-03', 'Musterlösung: „da“ gestrichen (jetzt „%s“)' % s['musterloesung'])
s['analyse'] += ' Die Hilfe-Lesart (adesse = helfen) ohne erkennbaren Empfänger ist nicht als Standardübersetzung zu werten.'; aend('S1-03', 'Analyse: Hilfe-Lesart ergänzt')
s = X['S3-01']; einmal(s, 'analyse', 'Nebenzeitigkeit nach Perfekt', 'Nebentempus nach historischem Perfekt, angestrebtes Ziel'); aend('S3-01', 'Analyse: „Nebenzeitigkeit nach Perfekt“ → „Nebentempus nach historischem Perfekt, angestrebtes Ziel“')
einmal(s, 'musterloesung', 'in die Stadt zurück', 'zur Stadt zurück'); aend('S3-01', 'Musterlösung: „in die Stadt“ → „zur Stadt“')
s = X['S3-04']; einmal(s, 'analyse', 'audēbat (3. Sg. Impf., Semideponens-nah, aktiv)', 'audēbat (3. Sg. Impf., aktiv; audēre IST Semideponens: audeō, audēre, ausus sum, nur das Perfekt ist deponential)'); aend('S3-04', 'Analyse: Semideponens korrigiert')
einmal(s, 'musterloesung', 'was im Büchlein geschrieben stehe', 'was in dem Büchlein geschrieben worden war'); aend('S3-04', 'Musterlösung: „geschrieben stehe“ → „geschrieben worden war“ (Vorzeitigkeit; ChatGPT-Leitlösung)')
s = X['S3-06']; assert s['musterloesung'] == 'Wäre mein Sohn doch jetzt zu Hause, denn ich vermisse ihn immer.', s['musterloesung']
s['musterloesung'] = 'Wäre mein Sohn doch jetzt zu Hause! Ich vermisse ihn nämlich immer.'; aend('S3-06', 'Musterlösung in zwei Sätze geteilt')
json.dump(out, open(D + 'saetze_v2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# Pruefungen
assert [x['id'] for x in out] == [x['id'] for x in S] and len(out) == 30
geaend = {}
for a, b2 in zip(S, out):
    f = sorted(k for k in set(a) | set(b2) if a.get(k, '<f>') != b2.get(k, '<f>'))
    geaend[a['id']] = f
json.dump(geaend, open('/home/claude/skripte/feinarbeit11/f9/saetze_diff.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print({k: v for k, v in geaend.items() if set(v) - {'zusatz_richtig', 'chatgpt_hinweise', 'aenderung_v2'}})
print('rest', sum(1 for s in out if s['zusatz_richtig']), sum(len(s['zusatz_richtig']) for s in out))
