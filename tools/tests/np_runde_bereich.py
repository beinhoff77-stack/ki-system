# Gruppe j zu EINST-NP: Bereichsbeweis im echten NP-RUNDE-Nachbau (np_runde_e2e: echte Buchungskette, echte Pakettexte).
# Für die Ecken der einstellbaren Bereiche (anzahl 1-3, richtig 1-3 <= anzahl, lerntage 7-30, np_runde_max 3-6 (2 ist Gegenprobe)) läuft ein Kind mit 4 gleichzeitig besprochenen Etappen (wie im Test-Seed) Tag für Tag:
# jede angebotene Nachprüf-Frage wird beantwortet (Muster: alle richtig / zuerst falsch, dann richtig). Geprüft: keine Etappe bleibt hängen (alle erreichen ein Ergebnis), die Fragen kommen höchstens
# je Tag und Etappe und höchstens np_runde_max je Runde, ein falsch beantwortetes Muster endet wie gerechnet (bestanden bzw. nicht bestanden), und die Zahl der Tage bis zum Ergebnis wird ausgegeben.
# Aufruf: python3 -I tools/tests/np_runde_bereich.py   (vom Repo-Wurzelverzeichnis; braucht den Stand von helfer-np-runde)
import sys, json, itertools
import np_runde_e2e as X   # noqa: E402  (liegt im selben Ordner)
FAIL = []; ZAHL = [0]
def chk(name, cond, info=''):
    ZAHL[0] += 1
    if not cond: FAIL.append((name, str(info)[:500])); print('FAIL', name, str(info)[:400])
def stand(s):
    return {r[0]: (r[1], r[2], r[3]) for r in json.loads(s.q("select coalesce(jsonb_agg(jsonb_build_array(s.lernziel, s.np->>'status', (s.np->>'gezaehlt')::int, s.np->>'ueberfaellig') order by s.lernziel), '[]') from schule.cockpit_besprochen_stand(1) s where s.lernziel in ('e1','e2','e3','e4')"))}
def lauf(s, a, r, l, m, muster, tage=16):
    X.neu(s)
    for k, w in (('cockpit_nachpruefung_anzahl', a), ('cockpit_nachpruefung_richtig', r), ('cockpit_nachpruefung_lerntage', l), ('cockpit_np_runde_max', m)):
        s.q(f"insert into schule.regel values ('{k}', '{w}', 'x') on conflict (schluessel) do update set wert = excluded.wert")
    beantwortet = {z: 0 for z in ('e1', 'e2', 'e3', 'e4')}; fertig = {}; max_runde = 0; tag_n = 0; ueber = set()
    for t in range(tage):
        zl = X.zeilen(s); nps = [z for z in zl if z[1] is not None]
        chk(f'{a}/{r}/{l}/{m} {muster} Tag {t}: höchstens np_runde_max Fragen, höchstens eine je Etappe', len(nps) <= m and len({z[0] for z in nps}) == len(nps), nps)
        max_runde = max(max_runde, len(nps))
        for z in nps:
            lz = z[0].split('/')[1]; n = beantwortet[lz]
            falsch = muster == 'erst falsch' and n == 0
            if falsch: X.ans(s, z[1], False, 0, 1); X.ans(s, z[1], False, 0, 2)
            else: X.ans(s, z[1], True)
            beantwortet[lz] += 1
        st = stand(s)
        for lz, (status, g, ue) in st.items():
            if ue == 'true': ueber.add(lz)
            if status != 'offen' and lz not in fertig: fertig[lz] = (t, status)
        if len(fertig) == 4: break
        X.tag(s)
    X.ende(s)
    return fertig, max_runde, ueber
def main():
    X.start(); s = X.lade('npj', False, True)
    kombi = [(a, r) for a in (1, 2, 3) for r in range(1, a + 1)]
    tab = []
    for (a, r), (l, m), muster in itertools.product(kombi, ((7, 2), (7, 3), (7, 4), (7, 6), (30, 2)), ('alle richtig', 'erst falsch')):
        fertig, mr, ueber = lauf(s, a, r, l, m, muster)
        erwartet = 'bestanden'
        chk(f'{a}/{r}/{l}/{m} {muster}: alle 4 Etappen kommen zu einem Ergebnis', len(fertig) == 4, fertig)
        chk(f'{a}/{r}/{l}/{m} {muster}: Ergebnis wie gerechnet ({erwartet}; bei „erst falsch“ und a-r=0 nicht bestanden)',
            all(v[1] == ('nicht_bestanden' if muster == 'erst falsch' and a == r else erwartet) for v in fertig.values()), fertig)
        if l == 7 and m >= 3: chk(f'{a}/{r}/{l}/{m} {muster}: im Bereich (max >= 3, Frist 7) wird bei 4 gleichzeitig besprochenen Etappen keine überfällig', not ueber, ueber)
        if (a, r, l, m) == (3, 2, 7, 2) and muster == 'erst falsch': chk('Gegenprobe max 2: bei 4 Etappen werden Nachprüfungen überfällig (deshalb Untergrenze 3)', len(ueber) > 0, ueber)
        tab.append((a, r, l, m, muster, max((v[0] for v in fertig.values()), default=None), sorted(ueber)))
    for t in tab: print('a/r/lerntage/max', t[:4], t[4], '| Tage bis alle fertig:', t[5], '| irgendwann überfällig:', t[6])
    print('ZAHL', ZAHL[0], 'FAIL', len(FAIL)); s.close()
    return not FAIL
if __name__ == '__main__': sys.exit(0 if main() else 1)
