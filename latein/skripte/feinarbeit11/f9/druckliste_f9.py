# -*- coding: utf-8 -*-
"""Druckpruefliste F9 = F8 (23 Stellen) fortgeschrieben um 1795/1796. Schreibt bestand/druckpruefliste_f9.json und .md"""
import json, copy
B = '/home/claude/latein/bestand/'
E = json.load(open(B + 'druckpruefliste_f8.json', encoding='utf-8'))
ALLG_B1 = 'Seite, Spalte, Zeile, Druckzeichen und abweichende App-Fassung getrennt dokumentieren; bei unlesbarem Zeichen offen lassen; Makron (ī), Breve (ĭ), Punkt (i) und Betonungsakzent unterscheiden.'
ALLG_B2 = 'Seite, Spalte, Zeile, Druckzeichen und abweichende App-Fassung getrennt dokumentieren; bei unlesbarem Zeichen offen lassen; Legende, Randkästen und Tabellen neben dem Fließtext mitprüfen.'
for e in E:
    e['seite_sort'] = int(''.join(c for c in e['seite'].split(',')[0].replace('S.', '').split('–')[0] if c.isdigit()))
    if e['kennung'] == 'G-B1-L21-G2F':
        e['abschrift'] = ('Fassung 9 (nach ChatGPT 1795): „Ohne Längenzeichen sind eo, is und ii mehrdeutig. Sie können zu īre oder zu is, ea, id gehören. Zum Beispiel heißt īs „du gehst“, is dagegen „der“ oder „er“.“ '
                          'Fassung 8 hatte „Mehrdeutig sind eo, is, ii (im Buch ohne Längenzeichen gedruckt)“; die Angabe „im Buch gedruckt“ steht jetzt nicht mehr im Regeltext. Tabelle īre – Perfekt mit i-ī, īstī, i-it, i-imus, īstis, i-ērunt, Infinitiv Perfekt īsse. Die Form īs (2. Sg. Präsens von īre) steht nicht in den Formen des Schritts, sie stammt von ChatGPT.')
        e['erwartet'] = 'eo, is, ii ohne Längenzeichen als mehrdeutige Schreibung; īs (mit Makron) = „du gehst“, is = Nominativ „der/er“ bzw. Form von is, ea, id. Ob eo, is, ii im Druck tatsächlich ohne Längenzeichen stehen, ist nicht gesehen.'
        e['festhalten'] = 'Prüfen, ob eo, is, ii im Druck ohne Längenzeichen stehen und ob īs (oder ein anderes Beispiel) dort gedruckt ist; falls nicht, Regeltext anpassen. ' + ALLG_B1
        e['quelle'] = 'korrekturen_offen.md Feinarbeit 9 (B1 L21 G2 F); ChatGPT 1758; ChatGPT 1795 (Fassung 9)'
E.append(dict(kennung='G-B3-L57-G2F', band=3, seite='S.151', seite_sort=151,
  suchanker=['nach sī, nē, nisī und num', 'sī quid rogāveris', 'T3.4 / T3.5 (Tabellenverweise, in Fassung 9 gestrichen)'],
  abschrift='Regeltext Fassung 9: „Nach sī, nē, nisī und num kann ali- entfallen.“ und „Merke: sī, nē, nisī, num → ali fällt aus.“ Buchbeispiel: „Pythia tibi respondēbit, sī quid rogāveris.“ Die Form nisī steht mit Längenzeichen wie in der Abschrift; die Tabellenkennungen T3.4/T3.5 sind aus dem Regeltext entfernt (kein Ersatzlink).',
  erwartet='ChatGPT 1796: nisī unverändert als Abschrift belassen; die übliche Schulform sei nisi (ohne Längenzeichen). Ob das Buch nisī oder nisi druckt, ist nicht gesehen. T-Nummern und Drucklängen hat ChatGPT nach eigener Angabe nicht am Original verifiziert.',
  festhalten='Druckform von nisī (mit oder ohne Längenzeichen) festhalten; erst danach ändern. Tabellenkennungen T3.4/T3.5 (Interrogativpronomen quis/quī) am Druck prüfen, auf welche Tabelle sich die Randverweise beziehen. ' + ALLG_B1,
  quelle='ChatGPT 1796 (Feinarbeit 11); verweise_ersatz.json'))
E.sort(key=lambda e: (e['band'], e['seite_sort'], e['kennung']))
for n, e in enumerate(E, 1):
    e['nr'] = n; del e['seite_sort']
json.dump(E, open(B + 'druckpruefliste_f9.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
md = ['# Druckprüfliste Fassung 9 (13.12.2026)', '',
      'Fortschreibung von druckpruefliste_f8 (23 Stellen) um zwei Punkte aus Feinarbeit 11 (ChatGPT 1795/1796): G-B1-L21-G2F (neue Formulierung, Form īs) ist aktualisiert, G-B3-L57-G2F (nisī gegen nisi) ist neu. Sortiert nach Band und Seite, durchnummeriert (Nr. 1 bis 23 wie in Fassung 8, neu ist Nr. 24). Der Druck selbst wurde nicht eingesehen; „Abschrift“ meint den Bestand (lernziele.json, woerter.json), „erwartet“ den fachlichen Sollstand laut ChatGPT. Stellen: %d.' % len(E), '',
      '| Nr | Kennung | Band | Seite |', '|---|---|---|---|']
for e in E: md.append('| %d | %s | %d | %s |' % (e['nr'], e['kennung'], e['band'], e['seite']))
for e in E:
    md += ['', '## %d. %s (Band %d, %s)' % (e['nr'], e['kennung'], e['band'], e['seite']), '',
           '- **Suchanker:** ' + '; '.join('„%s“' % a if not a.startswith('„') else a for a in e['suchanker']),
           '- **Laut Abschrift:** ' + e['abschrift'], '- **Fachlich erwartet:** ' + e['erwartet'],
           '- **Am Druck festhalten:** ' + e['festhalten'], '- **Quelle:** ' + e['quelle']]
open(B + 'druckpruefliste_f9.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print(len(E), {b: sum(1 for e in E if e['band'] == b) for b in (1, 2, 3)})
