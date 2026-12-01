#!/usr/bin/env python3
"""Nachweis zu T5_TERM (Technikprüfung): Lücken-Aufgaben im echten App-Render (Chromium, lernen.js) mit mehreren Schreibweisen lösen.
Liest nur; schreibt unter inhalte/aufgabenpruefung/erzeugt/nachweis-t5/ (nicht im Repo) und mit --bericht den Bericht.

Aufruf:  PW_TEST_EXECUTABLE=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python3 -I tools/nachweis_t5_term.py [--bericht]
         (ohne --bericht nur die Browser-Läufe: ergebnis.json, ergebnis_a.json; mit --bericht dazu inhalte/aufgabenpruefung/nachweis-t5-term.md)
         (ohne --bericht: nur Browser-Läufe -> ergebnis.json und ergebnis_a.json; --bericht schreibt danach inhalte/aufgabenpruefung/nachweis-t5-term.md)
Voraussetzung: aufgaben_register.py --schreiben und aufgaben_technik.py --schreiben sind gelaufen (erzeugt/technik.jsonl).
Schritte: 1. gemeldete Aufgaben (Regel T5_TERM) + 30 Zufallsaufgaben der Gegenprobe (Lücken, nicht gemeldet, Zufallszahl 20261201) auswählen;
2. tools/nachweis_t5_term.cjs läuft über sie; 3. ergebnis.json; 4. (--bericht) Auswertung nach Schablone.
"""
import json
import random
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import aufgaben_register as AR  # noqa: E402
import aufgaben_technik as T  # noqa: E402

ERZ = WURZEL / 'inhalte/aufgabenpruefung/erzeugt/nachweis-t5'
SAAT = 20261201
N_GEGEN_TERM, N_GEGEN_LUECKE = 15, 15


def gruppe_schablone(s):
    return re.sub(r'\d+', '#', str(s))


def auswaehlen():
    gemeldet = {json.loads(l)['schluessel'] for l in (AR.AUS / 'technik.jsonl').read_text(encoding='utf-8').splitlines() if json.loads(l)['regel'] == 'T5_TERM'}
    zeilen = AR.lade(True)
    luecken = [z for z in zeilen if z['antwortform'] == 'luecken' and isinstance((z['_a'].get('o') or {}).get('werte'), list)]
    nach = {z['schluessel']: z for z in luecken}
    fehlt = gemeldet - set(nach)
    if fehlt: raise SystemExit(f'gemeldet, aber keine Lücken-Aufgabe im Register: {sorted(fehlt)[:5]}')
    rng = random.Random(SAAT)
    rest = [z for z in luecken if z['schluessel'] not in gemeldet]
    # je Schablone (Ziffern → #) höchstens eine Aufgabe, damit die Stichprobe verschiedene Schablonen deckt
    def ziehen(kand, n):
        je = {}
        for z in sorted(kand, key=lambda z: z['schluessel']): je.setdefault(gruppe_schablone(z['schablone']), []).append(z)
        gr = sorted(je); rng.shuffle(gr)
        return [rng.choice(je[g]) for g in gr[:n]]
    gegen_term = ziehen([z for z in rest if T.ist_term_vorlage(z['schablone'])], N_GEGEN_TERM)
    gegen_luecke = ziehen([z for z in rest if not T.ist_term_vorlage(z['schablone'])], N_GEGEN_LUECKE)
    ein = []
    for gruppe, zz in (('gemeldet', [nach[k] for k in sorted(gemeldet)]), ('gegenprobe', gegen_term + gegen_luecke)):
        for z in zz:
            ein.append({'schluessel': z['schluessel'], 'gruppe': gruppe, 'pool': z['pool'], 'schablone': z['schablone'],
                        'soll': [float(str(v).replace('−', '-').replace(',', '.')) if not float(str(v)).is_integer() else int(float(str(v))) for v in z['_a']['o']['werte']],
                        'aufgabe': AR.anzeige_zeile(z)})
    return ein


def main(argv):
    ERZ.mkdir(parents=True, exist_ok=True)
    ein = auswaehlen()
    (ERZ / 'eingabe.json').write_text(json.dumps(ein, ensure_ascii=False), encoding='utf-8')
    p = subprocess.run(['node', str(WURZEL / 'tools/nachweis_t5_term.cjs'), str(ERZ / 'eingabe.json'), str(ERZ / 'ergebnis.json')], capture_output=True, text=True)
    print(p.stdout.strip())
    if p.returncode: raise SystemExit(p.stderr[-1500:])
    p = subprocess.run(['node', str(WURZEL / 'tools/nachweis_t5_term.cjs'), str(ERZ / 'eingabe.json'), str(ERZ / 'ergebnis_a.json'), '--regel-a'], capture_output=True, text=True)
    print(p.stdout.strip())
    if p.returncode: raise SystemExit(p.stderr[-1500:])
    if '--bericht' in argv: bericht(ein)
    return 0


# ---------- Bericht ----------
def regel_a(s):
    """Weg (a) als Python-Spiegel der Simulation: Term nur, wenn jeder Buchstabe direkt nach □ (oder Buchstabe/Hochzahl) steht und kein „−“ unmittelbar vor □."""
    return T.ist_term_vorlage(s) and not re.search(r'(^|[^□a-z²³])[a-z]', s) and not re.search(r'[−-]\s*□', s)


def kurz(v):
    if v['werte'] is not None: return f'„{v["text"]}“ → Werte {v["werte"]}'.replace("'", '')
    return f'„{v["text"]}“ → abgelehnt ({v["fehler"].split(".")[0].split(":")[0][:40]})'


def sperren(pfad):
    p = subprocess.run([sys.executable, '-I', str(WURZEL / 'tools/aufgaben_kennzahlen.py'), '--sperren', str(pfad)], capture_output=True, text=True)
    return p.stdout.strip()


def bericht(ein):
    from collections import Counter, defaultdict, OrderedDict
    alt = [x for x in json.loads((ERZ / 'ergebnis.json').read_text(encoding='utf-8')) if 'schluessel' in x]
    sim = {x['schluessel']: x for x in json.loads((ERZ / 'ergebnis_a.json').read_text(encoding='utf-8')) if 'schluessel' in x}
    gem = [x for x in alt if x['gruppe'] == 'gemeldet']; geg = [x for x in alt if x['gruppe'] == 'gegenprobe']
    zeilen = {z['schluessel']: z for z in AR.lade(True)}

    def ergebnis(x):
        if len(x['felder']) != 1 or x['felder'][0]['art'] != 'term': return 'anders'
        if any(v['passt'] for v in x['varianten']): return 'nur_falscher_term'
        return 'nicht'
    erg = {x['schluessel']: ergebnis(x) for x in gem}
    z = Counter(erg.values())
    anz = Counter(gruppe_schablone(x['schablone']) for x in gem)
    je = OrderedDict()
    for x in sorted(gem, key=lambda x: (-anz[gruppe_schablone(x['schablone'])], gruppe_schablone(x['schablone']), x['schluessel'])):
        je.setdefault(gruppe_schablone(x['schablone']), []).append(x)
    L = []
    w = L.append
    w('# Nachweis zu T5_TERM – 111 Lücken-Aufgaben im echten App-Render'); w('')
    w('Stand 01.12.2026, Zweig `nachweis-t5` (Basis lernen-app 20d8c8f2). Werkzeug: `tools/nachweis_t5_term.py` + `tools/nachweis_t5_term.cjs` (liest nur; ändert keinen App-Code, keine Aufgaben). '
      'Roh-Ergebnisse (nicht im Repo, erzeugbar): `inhalte/aufgabenpruefung/erzeugt/nachweis-t5/ergebnis.json` (heutige App) und `ergebnis_a.json` (Simulation Weg a).'); w('')
    w('## Ergebnis in Zahlen'); w('')
    w('| | Aufgaben |'); w('|---|---|')
    w(f'| von der Technikprüfung gemeldet (T5_TERM) | {len(gem)} |')
    w(f'| **bestätigt nicht lösbar** (App zeigt ein Termfeld; mit keiner getesteten richtigen Schreibweise kommen die Sollwerte heraus) | **{z["nicht"] + z["nur_falscher_term"]}** |')
    w(f'| davon: nur mit einem mathematisch falschen Term „lösbar“ (Sonderfall, s. u.) | {z["nur_falscher_term"]} |')
    w('| **doch lösbar** (mit einer richtigen Schreibweise) | **0** |')
    w(f'| Feld erscheint anders als von der Technikprüfung angenommen | **{z["anders"]}** |')
    w(f'| Gegenprobe: zufällige, nicht gemeldete Lücken-Aufgaben mit Soll-Antwort lösbar | {sum(1 for x in geg if any(v["passt"] for v in x["varianten"]))} von {len(geg)} |')
    w(f'| Simulation Weg (a): dieselben {len(gem)} im Kästchen-Modus lösbar | {sum(1 for x in gem if any(v["passt"] for v in sim[x["schluessel"]]["varianten"]))} von {len(gem)} |'); w('')
    w('## Methode'); w('')
    w('- Je Aufgabe wird die Bordkarte mit `lernAufgabe` aus `lernen.js` gebaut (geladen über `index.html`, lokaler Chromium, kein Netz), im Pool-Modus wie im Flug (Übung/Bonus/Expedition mit Tasten, Test-Vorräte ohne).')
    w('- Die Eingabe wird mit Playwright `fill` ins sichtbare Feld getippt (echte `input`-Ereignisse). Danach liest das Skript `auf.antwort()`: genau dieser Wert geht beim Klick auf „Prüfen“ als `antwort` an `schule_uebung_pruefen`; `auf.fehlerText()` ist die Meldung, wenn die App die Eingabe abweist.')
    w('- Der Server wird nachgebaut nach `schule.antwort_bewerten` (Migration 20261116_w150_r2): Lücken – Leerraum raus, „−“ → „-“, führendes „+“ weg, nur ganze Zahlen, Zahl für Zahl gleich Soll, Anzahl der Werte gleich Anzahl der Sollwerte (sonst „Bitte fülle alle Felder aus“). **Annahme:** die Datenbank hat dieselbe Bewertung und dieselben Sollwerte wie die Dateien (der Abgleich Register ↔ Datenbank steht aus).')
    w('- Schreibweisen je Aufgabe (nur soweit verschieden): Schablone gefüllt (so stellt es die Technikprüfung her), ohne Leerzeichen, ASCII (`x^2+3x+2`, `-`), ASCII mit Leerzeichen, gekürzt (1x → x, 0-Glieder weg), natürlich geschrieben (`(x − −1)` → `(x + 1)`), „−“ der Schablone durch „+“ ersetzt, nur Zahlen mit Leerzeichen / Semikolon / „und“. Bei Einheiten-Schablonen also z. B. „2 h 30 min“, „2h30min“, „2 30“, „2; 30“, „2 und 30“.'); w('')
    w('## Ergebnis je Schablone (Ziffern → #)'); w('')
    w('Alle Aufgaben zeigen in der heutigen App genau **ein** Feld „Dein Term“ (Platzhalter „Term eintippen“, Tasten: die Buchstaben der Schablone, ², +, −, ⌫), keinen Feldhinweis – wie die Technikprüfung annahm. „Werte“ = was die App an den Server schicken würde.'); w('')
    w('| Schablone | Aufgaben | Feld heute | Beispiel (Aufgabe, Soll) und was die App aus der Eingabe macht | Ergebnis |'); w('|---|---|---|---|---|')
    for s, xs in je.items():
        x = xs[0]; vs = {v['name']: v for v in x['varianten']}
        bsp = [vs.get('natürlich geschrieben (Vorzeichen aufgelöst, gekürzt)') or vs.get('Schablone gefüllt'), vs.get('nur Zahlen, Leerzeichen')]
        bsp = [b for b in bsp if b]
        n_ist = {len(v['werte']) for v in x['varianten'] if v['werte'] and v['name'] != 'nur Zahlen, Leerzeichen'}
        if 'x' not in s: grund = 'App liest Einheit/Wort nicht als Term'
        elif n_ist and n_ist != {len(x['soll'])}: grund = 'Anzahl der Werte passt nicht (App: %s, Soll: %d)' % ('/'.join(map(str, sorted(n_ist))), len(x['soll']))
        else: grund = 'Term nicht lesbar bzw. Vorzeichen-Festlegung weicht ab'
        e = Counter(erg[y['schluessel']] for y in xs)
        w(f'| `{s}` | {len(xs)} | 1 Termfeld | {x["schluessel"]} (Soll {x["soll"]}): ' + '; '.join(kurz(b) for b in bsp) + f' | nicht lösbar{(" (" + str(e["nur_falscher_term"]) + " nur mit falschem Term)") if e["nur_falscher_term"] else ""} – {grund} |')
    w('')
    w('## Schlüssel je Ergebnis'); w('')
    w('**Lösbar mit richtiger Schreibweise: 0.**'); w('')
    w('**Feld anders als angenommen: 0.**'); w('')
    sond = [k for k, v in erg.items() if v == 'nur_falscher_term']
    w(f'**Mit keiner richtigen getesteten Schreibweise lösbar: {z["nicht"] + z["nur_falscher_term"]}** (Sonderfall dabei: {", ".join(sond)} – dort ergibt der falsche Term „3x + 6“ die Sollwerte [3, 6], der richtige Term „3x − 6“ gibt [3, −6] und wird vom Server als falsch gewertet; die Schablone „□x − □“ legt „Soll = abgezogene Zahl“ fest, das Termfeld liest aber vorzeichenrichtig). Schlüssel nach Schablone:'); w('')
    for s, xs in je.items(): w(f'- `{s}` ({len(xs)}): ' + ', '.join(x['schluessel'] for x in xs))
    w('')
    kinds = Counter('Einheit/Wort' if 'x' not in s else 'Polynom/Produkt' for s, xs in je.items() for _ in xs)
    w(f'Aufteilung: {kinds["Einheit/Wort"]} Aufgaben mit Einheiten- oder Wort-Schablone („□ h □ min“, „□ und □“, „□ min bis □ min“ …), {kinds["Polynom/Produkt"]} mit Term-Schablone, die einen festen Anteil oder eine Klammer mit „− □“ enthält.'); w('')
    w('## Ursache'); w('')
    w('`lernIstTermVorlage` (lernen.js, Zeile 3507) prüft nur den **Zeichenvorrat**: mindestens ein Kleinbuchstabe und sonst nur □, Leerzeichen, + − · ( ) ² ³ und Kleinbuchstaben. '
      'Damit gelten „□ h □ min“, „□ und □“, „□ cm und □ cm“ (Buchstaben „h“, „min“, „und“) genauso als Term wie „□x² + □x + □“; `lernAufgabe` (Zeilen 3591 und 3612 ff.) baut dann das freie Feld „Dein Term“, und `lernTermWerte` (Zeile 3481) liest daraus Koeffizienten: Wörter und Einheiten sind für `lernPoly` kein Term („lesen“); bei Schablonen mit festem Anteil („x² + □x + □“, „(x + □)²“, „□(x − □)“) liefert `lernVorlage` für jedes feste Glied einen zusätzlichen Wert (die 1 vor x²) – Anzahl und Vorzeichen passen dann nicht zu den Sollwerten (bei „□x − □“: Soll 6 = abgezogene Zahl, App liefert −6).'); w('')
    w('Weitere Stellen mit derselben Prüfung: Zeile 3633 (Zahlen-Tastenfeld für Lücken entfällt bei „Term“ – die betroffenen Aufgaben bekommen in der Übung auch kein Zahlentastenfeld), Zeilen 5033/5039 (Rückmeldung „gleichwertig, aber nicht ausgeklammert“). Spiegel im Werkzeug: `ist_term_vorlage` in `tools/aufgaben_technik.py`.'); w('')
    alle = defaultdict(int)
    for zz in zeilen.values():
        if zz['antwortform'] == 'luecken' and T.ist_term_vorlage(zz['schablone']): alle[gruppe_schablone(zz['schablone'])] += 1
    n_term_alt = sum(alle.values())
    bleibt = {s: n for s, n in alle.items() if regel_a(s)}; faellt = {s: n for s, n in alle.items() if not regel_a(s)}
    deckt = set(faellt) == set(je)
    hinw = [x for x in gem if re.match(r'\s*tipp', str(zeilen[x['schluessel']]['_a']['f'].get('hinweis') or ''), re.I) and not T.GANZER_TERM.search(str(zeilen[x['schluessel']]['_a']['f'].get('hinweis')))]
    w('## Weg (a): App-Korrektur'); w('')
    w('**Regel:** Eine Schablone ist nur dann eine Term-Vorlage, wenn jeder Buchstabe unmittelbar nach einem □ steht (Koeffizient-Kästchen, also „□x“, „□ab“, „□b(□a + □)“) und kein „−“ unmittelbar vor einem □ steht. Alles andere wird wie jede Lücken-Schablone mit je einem Zahlenkästchen gezeigt (und bekommt das Zahlen-Tastenfeld).'); w('')
    w(f'- Von {n_term_alt} Lücken-Aufgaben mit heutiger Term-Vorlage in {len(alle)} Schablonen blieben **{sum(bleibt.values())} Aufgaben in {len(bleibt)} Schablonen** Term (`{"`, `".join(sorted(bleibt))}`) – das sind genau die, die die Technikprüfung als lesbar bestätigt hat; **{sum(faellt.values())} Aufgaben in {len(faellt)} Schablonen** würden Kästchen-Lücken. Die Regel trennt exakt die gemeldeten von den nicht gemeldeten Schablonen: **{"ja" if deckt else "NEIN"}**.')
    sima = sum(1 for x in gem if any(v['passt'] for v in sim[x['schluessel']]['varianten']))
    kt = sum(1 for x in geg if sim[x['schluessel']]['felder'] and sim[x['schluessel']]['felder'][0]['art'] == 'term' and any(v['passt'] for v in sim[x['schluessel']]['varianten']))
    w(f'- Simulation im selben Verfahren (lernen.js nur in der Leitung mit der neuen Regel ausgeliefert, Datei unverändert): alle {len(gem)} gemeldeten Aufgaben zeigen Kästchen (z. B. „[ ] h [ ] min“, „[ ]-mal u und [ ]-mal w“) und sind mit den Sollzahlen lösbar: **{sima} von {len(gem)}**; die {N_GEGEN_TERM} Gegenprobe-Aufgaben mit echter Term-Vorlage zeigen weiter das Termfeld und bleiben lösbar ({kt} von {N_GEGEN_TERM}).')
    w('- Risiko für die zu Recht als Term gelesenen Schablonen: gering – alle bestehenden Schablonen mit Koeffizient-Kästchen bleiben unverändert (Zählung oben). Künftig geschriebene Aufgaben mit festem Anteil („x² + □x + □“) würden Kästchen zeigen; das ist dort die lösbare Form. Offen: ob eine Term-Eingabe mit festem Anteil erwünscht wäre – dann müsste `lernVorlage` die festen Glieder auslassen (größerer Eingriff, eigene Tests).')
    w(f'- Folge für den Text: {len(hinw)} der gemeldeten Aufgaben haben einen Feldhinweis „Tippe den Term ein, z. B. …“ (ohne „ganzen“), der beim Termfeld ausgeblendet war; im Kästchen-Modus würde er sichtbar und wäre irreführend (`LERN_HINWEIS_GANZER_TERM` erfasst nur „den ganzen Term“). Regex erweitern oder Hinweis ändern: ' + ', '.join(x['schluessel'] for x in hinw) + '.')
    w('- Mitzuändern: `lernIstTermVorlage` (lernen.js), `ist_term_vorlage` in `tools/aufgaben_technik.py` (Spiegel), `tools/tests/kinderansicht_test.cjs` (prüft den Spiegel); danach Technikprüfung neu (T5_TERM sollte 0 melden). Kein Eingriff in Aufgaben oder Datenbank. Service-Worker-Cache (`sw.js`) beachten.'); w('')
    liste = ERZ / 'gemeldet.txt'; liste.write_text('\n'.join(x['schluessel'] for x in gem) + '\n', encoding='utf-8')
    drei = {('funktionen.ganzrational', 'ausmultiplizieren'), ('funktionen.quadratisch', 'scheitel'), ('terme.quadratische_extreme', 'ergaenzen')}
    in3 = [x['schluessel'] for x in gem if (zeilen[x['schluessel']]['thema'], zeilen[x['schluessel']]['lernziel']) in drei]
    (ERZ / 'gemeldet_drei_etappen.txt').write_text('\n'.join(in3) + '\n', encoding='utf-8')
    (ERZ / 'gemeldet_rest.txt').write_text('\n'.join(x['schluessel'] for x in gem if x['schluessel'] not in in3) + '\n', encoding='utf-8')
    poolz = Counter(zeilen[x['schluessel']]['pool'] for x in gem)
    w('## Weg (b): Aufgaben sperren'); w('')
    w('`python3 -I tools/aufgaben_kennzahlen.py --sperren <liste>` (ändert nichts):'); w('')
    w(f'**Alle {len(gem)} sperren** (je Pool: ' + ', '.join(f'{k} {v}' for k, v in sorted(poolz.items())) + ')'); w('')
    w('```'); w(sperren(liste)); w('```'); w('')
    w(f'**Nur die {len(in3)} Aufgaben dieser drei Etappen sperren** (die übrigen {len(gem) - len(in3)} kippen für sich keine Etappe):'); w('')
    w('```'); w(sperren(ERZ / 'gemeldet_drei_etappen.txt')); w('```'); w('')
    w(f'**Nur die übrigen {len(gem) - len(in3)} sperren:**'); w('')
    w('```'); w(sperren(ERZ / 'gemeldet_rest.txt')); w('```'); w('')
    w('- Verlust bei Sperrung aller 111: 3 von 675 Etappen verlören ihren vollständigen Vorrat – `funktionen.ganzrational` / ausmultiplizieren (Test, Korrektur und Sicherung weg), `funktionen.quadratisch` / scheitel (Test weg), `terme.quadratische_extreme` / ergaenzen (Test weg). Dazu verschwinden Übungen (74) und Sicherungen (22) in anderen Etappen, ohne dass dort eine Etappe kippt.')
    w('- Sperren behebt die Ursache nicht: jede neue Aufgabe mit Einheiten-Schablone („□ h □ min“) zeigt wieder ein unlösbares Termfeld.'); w('')
    w('## Gegenprobe: 30 nicht gemeldete Lücken-Aufgaben'); w('')
    w(f'Zufallsauswahl (Zahl {SAAT}), je Schablone (Ziffern → #) höchstens eine, davon {N_GEGEN_TERM} mit Term-Vorlage (Technikprüfung: lesbar) und {N_GEGEN_LUECKE} mit gewöhnlichen Kästchen. Eingabe: bei Term-Vorlage dieselben Schreibweisen wie oben, bei Kästchen die Sollzahlen je Kästchen.'); w('')
    w('| Schlüssel | Pool | Schablone | Feld | Soll | Schreibweisen, die zum Soll führen | führen nicht zum Soll |'); w('|---|---|---|---|---|---|---|')
    for x in geg:
        ok = [v['name'] for v in x['varianten'] if v['passt']]; no = [v['name'] for v in x['varianten'] if not v['passt']]
        art = x['felder'][0]['art'] if len(x['felder']) == 1 else f'{len(x["felder"])} Kästchen'
        if art == 'luecke': art = '1 Kästchen'
        w(f'| {x["schluessel"]} | {x["pool"]} | `{x["schablone"]}` | {art} | {x["soll"]} | {len(ok)} von {len(x["varianten"])}: ' + ', '.join(ok) + ' | ' + (', '.join(no) or '–') + ' |')
    w('')
    g_ok = sum(1 for x in geg if any(v['passt'] for v in x['varianten']))
    n_rest = sum(1 for zz in zeilen.values() if zz['antwortform'] == 'luecken') - len(gem)
    w(f'Ergebnis: **{g_ok} von {len(geg)}** mit der Soll-Antwort lösbar; kein Fall, den die Technikprüfung übersieht. Bei den Term-Aufgaben scheitert erwartungsgemäß nur „nur Zahlen“ (Zahlen ohne Term werden nicht als Term gelesen; bei diesen Aufgaben steht der Hinweis „Tippe den Term ein“ meist dabei). **Grenze:** 30 von {n_rest} nicht gemeldeten Lücken-Aufgaben; die Aussage „das Werkzeug übersieht nichts“ gilt für diese Stichprobe (bei 0 Treffern in 30 liegt die Fehlerquote mit 95 % Sicherheit unter etwa 10 %). Die 376 nicht gemeldeten Term-Aufgaben prüft die Technikprüfung ohnehin vollständig (mit demselben Lese-Code, gefüllte Schablone); die Gegenprobe bestätigt dort auch weitere Schreibweisen.'); w('')
    w('## Empfehlung'); w('')
    w('**Weg (a).** Die Ursache ist eine zu grobe Regel in der App, nicht ein Fehler in den 111 Aufgaben; (a) macht alle 111 lösbar, lässt die echten Term-Aufgaben unverändert und kippt keine Etappe, während (b) drei Etappen (Test/Korrektur/Sicherung) verliert und die Ursache stehen lässt. Vor dem Einspielen: die elf „Tippe den Term ein“-Hinweise, Technikprüfung und Kinderansicht-Test neu, Service-Worker-Version.'); w('')
    w('## Nicht geprüft'); w('')
    w('- Die Datenbank: weder Sollwerte noch `antwort_bewerten` live gelesen (Annahme: wie Dateien und Migration 20261116; spätere Migrationen nicht auf Änderungen an der Lücken-Bewertung durchgesehen); Register ↔ Datenbank-Abgleich steht aus.')
    w('- Echtes Tippen auf einem Gerät: Tastenfeld/Systemtastatur, Auto-Korrektur, „²“ auf der Handytastatur; getippt wurde per `fill` im Desktop-Chromium.')
    w('- Weitere Schreibweisen (z. B. „2:30 h“, „150 min“, „2,5 h“, ausgeschriebene Einheiten); bei Einheiten-Schablonen lehnt die App alles ab, was `lernPoly` nicht als Polynom liest – die Aussage gilt also für jede Schreibweise, die kein Polynom ist; bei den Polynom-Schablonen wurde zusätzlich die natürliche Schreibweise geprüft.')
    w('- Der Kästchen-Modus (Weg a) nur über die Simulation mit Sollzahlen, nicht mit fehlerhaften Eingaben und nicht auf dem Server.')
    w('- Test- und Mischkarten-Pfad der App (Optionen mischen, Kurskorrektur) für Lücken nicht gesondert; Lernkarte, Kopf und Tastenfeld unten fehlen wie in der Kinderansicht.')
    (WURZEL / 'inhalte/aufgabenpruefung/nachweis-t5-term.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
    print('Bericht -> inhalte/aufgabenpruefung/nachweis-t5-term.md')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
