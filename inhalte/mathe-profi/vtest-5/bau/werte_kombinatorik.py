# ======================= stochastik.kombinatorik (VT5-001 bis 035), unabhängig durch Aufzählen =======================
import itertools as it
from math import comb, perm

# systematisch
def outfits(h, t): return len(list(it.product(range(h), range(t))))
bleibt = [outfits(3 - h, 4 - (2 - h)) for h in range(0, 3) if 3 - h >= 0 and 4 - (2 - h) >= 0]      # h Hosen und 2 − h T-Shirts verschenkt
assert sorted(bleibt) == [4, 6, 6]
X[1] = max(bleibt) - min(bleibt)
alle2 = list(it.product("123", repeat=2))
liste_kind = [a + b for a in "12" for b in "123"] + ["31", "32"]
assert len(alle2) == 9 and set(a + b for a, b in alle2) - set(liste_kind) == {"33"}
X[2] = [3, len(alle2)]
paare = [(h, t) for h in range(1, 8) for t in range(1, 8) if h < t and h + t == 7 and h * t == 12]
assert paare == [(3, 4)]
X[3] = list(paare[0])
voll = {h + t for h in "BS" for t in "rwg"}
def gut(l): return len(l) == len(set(l)) and set(l) == voll
listen = ["Br, Bw, Bg, Sr, Sw, Sg", "Br, Bw, Bg, Sr, Sw, Br", "Br, Bw, Sr, Sw, Bg", "Br, Bw, Bg, Sr, Sg"]
assert [gut([x.strip() for x in l.split(",")]) for l in listen] == [True, False, False, False]
X[4] = opt(listen[0])
X[5] = [len([b for b in range(1, 7)]), len([(r, b) for r in range(1, 7) for b in range(1, 7) if r + b == 8])]
assert X[5] == [6, 5]
# zaehlprinzip
sl_alt = len(list(it.product(range(10), repeat=3))); sl_neu = len(list(it.product(range(6), repeat=4)))
assert (sl_alt, sl_neu) == (1000, 1296)
X[6] = opt("Das neue, denn")
assert sl_neu > sl_alt and 10 * 3 > 6 * 4
X[7] = [3, len(list(it.product(range(2), range(4), range(3))))]
hg = next(h for h in range(1, 50) if 2 * h * 3 == 24)
X[8] = hg
g = {"Vorspeisen": (4, 4, 2), "Hauptspeisen": (3, 5, 2), "Nachspeisen": (3, 4, 3)}
bestes = max(g, key=lambda k: g[k][0] * g[k][1] * g[k][2])
assert bestes == "Nachspeisen" and g[bestes][0] * g[bestes][1] * g[bestes][2] == 36 and sorted(a * b * c for a, b, c in g.values()) == [30, 32, 36]
X[9] = opt("Bei den Nachspeisen")
wege_alle = 3 * 2 * 4
assert wege_alle == len(list(it.product(range(3), range(2), range(4)))) and len(list(it.product(range(2), range(2), range(4)))) == 16
X[10] = [24, 16]
# reihenfolgen
n_ = next(n for n in range(2, 40) if perm(n, 2) == 20)
assert n_ == 5
X[11] = perm(n_ + 1, 2)
X[12] = [3, len(list(it.permutations(range(6), 3)))]
assert len(list(it.permutations(range(4)))) == 24 and 4 ** 4 == 256
X[13] = opt("Ben, denn")
assert len(list(it.permutations(range(5)))) == 120 and 5 ** 5 == 3125 and 5 + 4 + 3 + 2 + 1 == 15 and len(list(it.permutations(range(5), 3))) == 60
X[14] = opt("Falsch: Es sind 5 · 4 · 3 · 2 · 1 = 120")
X[15] = [len(list(it.permutations(range(7), 2))), len(list(it.permutations(range(7), 3)))]
# baumdiagramm
pf = ["".join(p) for p in it.product("KZ", repeat=4)]
X[16] = [sum(1 for p in pf if p.count("K") == 1), sum(1 for p in pf if p.count("K") == 2)]
zi = list(it.permutations("123", 2))
X[17] = [2, len(zi)]
pf3 = ["".join(p) for p in it.product("KZ", repeat=3)]
X[18] = [sum(1 for p in pf3 if p[-1] == "Z"), sum(1 for p in pf3 if p[0] == "K" and p[-1] == "K")]
assert sum(2 ** k for k in range(1, 4)) == 14 and 4 + 8 == 12 and 14 // 2 == 7 and len(pf3) == 8
X[19] = opt("Weil nur ganze Pfade")
gesch = {"Münze werfen, eine Kugel aus 3 Kugeln ziehen, noch einmal Münze werfen.": (2, 3, 2), "Dreimal hintereinander eine Münze werfen und die Ergebnisse notieren.": (2, 2, 2),
         "Zweimal eine Kugel aus 3 Kugeln ziehen, danach eine Münze werfen.": (3, 3, 2), "Eine Münze werfen, danach zweimal eine Kugel aus 3 Kugeln ziehen.": (2, 3, 3)}
assert [k for k, v in gesch.items() if v == (2, 3, 2)] == ["Münze werfen, eine Kugel aus 3 Kugeln ziehen, noch einmal Münze werfen."]
X[20] = opt("Münze werfen, eine Kugel aus 3 Kugeln ziehen, noch einmal Münze werfen.")
# bedingungen
z5 = [p for p in it.permutations("01234", 3) if p[0] != "0" and int(p[-1]) % 2 == 0]
X[21] = len(z5)
assert len([p for p in it.permutations("01234", 3) if int(p[-1]) % 2 == 0]) == 30 + 6 and len([p for p in it.permutations("01234", 3) if p[0] != "0"]) == 48
assert len(list(it.permutations("12345", 3))) == 60 and 5 * 5 * 3 == 75
v4 = [n for n in range(0, 10000) if len(str(n)) == 4]
X[22] = [2, len(v4)]
g3 = [p for p in it.permutations("12345", 3) if int(p[-1]) % 2 == 0]
assert len(g3) == 24 and 5 * 4 * 2 == 40
X[23] = opt("fängt bei der letzten Stelle an")
X[24] = len(list(it.product(range(10), repeat=3))) - len([c for c in it.product(range(10), repeat=3) if c[0] != 0])
X[25] = [len(list(it.permutations(range(1, 7), 3))), len([c for c in it.product(range(1, 7), repeat=3) if c[0] % 2 == 0])]
# grenzen
mitglieder = next(n for n in range(2, 60) if comb(n, 2) == 28)
assert mitglieder == 8
X[26] = [mitglieder, comb(mitglieder + 2, 2) - comb(mitglieder, 2)]
assert 6 * 5 // 2 == 15 and len(list(it.combinations(range(6), 2))) == 15
X[27] = [4, comb(6, 2)]
X[28] = [comb(4, 2), perm(4, 2)]
assert comb(4, 2) == 6 and perm(4, 2) == 12
X[29] = opt("Handschläge 6, Bilder 12")
X[30] = comb(6, 2) - comb(4, 2)
# verstehen
aussagen = {"5 Kinder geben sich alle einmal die Hand": comb(5, 2) == 10, "Aus 5 Kindern werden ein Sprecher": perm(5, 2) == 10,
            "Aus den Ziffern 1, 2, 3 gibt es 6": len(list(it.product("123", repeat=2))) == 6, "5 Kinder können sich auf 25 Arten": len(list(it.permutations(range(5)))) == 25}
assert [k for k, v in aussagen.items() if v] == ["5 Kinder geben sich alle einmal die Hand"]
X[31] = opt("5 Kinder geben sich alle einmal die Hand")
d3 = list(it.permutations("1234", 3))
X[32] = [2, len(d3)]
assert 4 * 4 * 2 == 32 and 4 ** 3 == 64
assert comb(3, 2) == 3 and perm(3, 2) == 6
X[33] = opt("Nein, denn Paare gibt es 3,")
X[34] = [len(list(it.permutations("1234", 2))), len(list(it.product("1234", repeat=2)))]
opts35 = {"Aus 4 Kindern werden die Plätze 1, 2 und 3 vergeben.": perm(4, 3), "Eine Münze wird 4-mal geworfen und alles aufgeschrieben.": 2 ** 4,
          "Ein Zahlenschloss hat 3 Rädchen, jedes mit 0 bis 9.": 10 ** 3, "4 Kinder geben sich alle einmal die Hand, keines doppelt.": comb(4, 2)}
assert [k for k, v in opts35.items() if v == 4 * 3 * 2] == ["Aus 4 Kindern werden die Plätze 1, 2 und 3 vergeben."]
X[35] = opt("Aus 4 Kindern werden die Plätze 1, 2 und 3 vergeben")
