"""HEFT-K7: Empfindlichkeit der Heft-Aufgaben (Fehlerfortpflanzung). Je Aufgabe ein Modell der Konstruktion: der Messwert als Funktion der
Größen, die das Kind zeichnet (Längen in cm der Zeichnung, Winkel in Grad, dazu Abweichungen der konstruierten Hilfslinien).
Worst Case = Summe über alle Konstruktionsschritte der größten Änderung bei 1 mm bzw. 1° + Ablesefehler (1 mm bzw. 1°, im Maßstab umgerechnet).
Regel (bauen.py): Toleranz ≥ Worst Case, Toleranz mindestens 0,3 cm bzw. 3° (im Maßstab umgerechnet), jedes Fehlbild ≥ 2 × Toleranz vom Sollwert."""
import math
import geo

D_L, D_W = 0.1, 1.0      # 1 mm, 1° je Konstruktionsschritt


def _dreh(v, grad):
    c, s = math.cos(math.radians(grad)), math.sin(math.radians(grad))
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)


def _halb(S, P, Q, dev=0.0):
    u = ((P[0] - S[0]) / geo.ab(S, P), (P[1] - S[1]) / geo.ab(S, P))
    v = ((Q[0] - S[0]) / geo.ab(S, Q), (Q[1] - S[1]) / geo.ab(S, Q))
    return _dreh((u[0] + v[0], u[1] + v[1]), dev)


def _msenk(P, Q, dev=0.0, versatz=0.0):
    """Mittelsenkrechte von [PQ]: Punkt und Richtung (gedreht um dev Grad, Mitte um versatz cm entlang PQ verschoben)."""
    d = geo.ab(P, Q)
    e = ((Q[0] - P[0]) / d, (Q[1] - P[1]) / d)
    M = ((P[0] + Q[0]) / 2 + versatz * e[0], (P[1] + Q[1]) / 2 + versatz * e[1])
    return M, _dreh((-e[1], e[0]), dev)


# ---------- Modelle: Formel (wie in th_*.py) -> (Funktion, Parameter, Arten, Faktor) ----------
def m_lot_sss(a, b, c, lot_w):
    A, B, C = geo.sss(a, b, c)
    F = geo.geraden(C, _dreh((0.0, -1.0), lot_w), A, (1.0, 0.0))
    return geo.ab(C, F)


def m_ms_bc(c, al, b, ms_w, ms_v):
    A, B, C = (0.0, 0.0), (c, 0.0), geo.pol(b, al)
    M, r = _msenk(A, B, ms_w, ms_v)
    S = geo.geraden(M, r, B, (C[0] - B[0], C[1] - B[1]))
    return geo.ab(A, S)


def m_haltestelle(ab, al, ms_w, ms_v):
    A, B = (0.0, 0.0), (ab, 0.0)
    M, r = _msenk(A, B, ms_w, ms_v)
    return geo.ab(A, geo.geraden(A, geo.pol(1, al), M, r))


def m_wh_abstand(w, wh_w, sp, lot_w):
    P = geo.pol(sp, w / 2 + wh_w)
    return geo.ab(P, geo.geraden(P, _dreh((0.0, -1.0), lot_w), (0.0, 0.0), (1.0, 0.0)))


def m_wh_bd(a, b, c, wh_w):
    A, B, C = geo.sss(a, b, c)
    D = geo.geraden(A, _halb(A, B, C, wh_w), B, (C[0] - B[0], C[1] - B[1]))
    return geo.ab(B, D)


def m_laterne(w, wh_w, abst):
    th = w / 2 + wh_w
    return abst / math.sin(math.radians(th))


def m_gs_basiswinkel(basis, s1, s2):
    A, B, C = geo.sss(s2, s1, basis)
    return geo.winkel(A, B, C)


def m_gs_schenkel(basis, w1, w2):
    C = geo.geraden((0.0, 0.0), geo.pol(1, w1), (basis, 0.0), geo.pol(1, 180 - w2))
    return geo.ab((0.0, 0.0), C)


def m_giebel(sp, s1, s2):
    return geo.ab(geo.pol(s1, 90 - sp / 2), geo.pol(s2, 90 + sp / 2))


def m_sss_gamma(a, b, c):
    A, B, C = geo.sss(a, b, c)
    return geo.winkel(C, A, B)


def m_sws(b, c, al):
    return geo.ab(geo.pol(b, al), (c, 0.0))


def m_wsw_b(c, al, be):
    C = geo.geraden((0.0, 0.0), geo.pol(1, al), (c, 0.0), geo.pol(1, 180 - be))
    return geo.ab((0.0, 0.0), C)


def m_ssw(c, al, a, lang=True):
    # Schnitt des Kreises um B(c|0) mit Radius a mit dem Strahl unter al
    p = c * math.cos(math.radians(al))
    q = a * a - (c * math.sin(math.radians(al))) ** 2
    return p + math.sqrt(q) if lang else p - math.sqrt(q)


def m_lot_schenkel(c, al, lot_w):
    B = (c, 0.0)
    F = geo.geraden(B, _dreh(geo.pol(1, al + 90), lot_w), (0.0, 0.0), geo.pol(1, al))
    return geo.ab(B, F)


def m_hc_alpha(h, al):
    return geo.ab((0.0, 0.0), geo.geraden((0.0, 0.0), geo.pol(1, al), (0.0, h), (1.0, 0.0)))


def m_hc_b(c, h, b):
    x = math.sqrt(b * b - h * h)
    return geo.ab((c, 0.0), (x, h))


def m_thales_h(c, h, mv):
    m = c / 2 + mv
    r = c / 2
    x = m - math.sqrt(r * r - h * h)
    return min(geo.ab((0.0, 0.0), (x, h)), geo.ab((c, 0.0), (x, h)))


def m_thales_bc(ab, ac, mv):
    C = geo.kreise((0.0, 0.0), ac, (ab / 2 + mv, 0.0), ab / 2)[0]
    return geo.ab(C, (ab, 0.0))


def m_thales_a(c, al, mv):
    M = (c / 2 + mv, 0.0)
    # Schnitt des Strahls unter al mit dem Kreis um M, Radius c/2 (zweiter Schnittpunkt neben A)
    u = geo.pol(1, al)
    t = 2 * (u[0] * M[0] + u[1] * M[1]) - 0.0
    t = (u[0] * M[0] + u[1] * M[1]) + math.sqrt((u[0] * M[0] + u[1] * M[1]) ** 2 - (M[0] ** 2 - (c / 2) ** 2))
    return geo.ab((t * u[0], t * u[1]), (c, 0.0))


def m_thales_alpha(c, a, mv):
    C = geo.kreise((c / 2 + mv, 0.0), c / 2, (c, 0.0), a)[0]
    return geo.winkel((0.0, 0.0), (c, 0.0), C)


def m_tangente_mp(r, pb, t_w):
    B = (r, 0.0)
    P = (B[0] + pb * math.sin(math.radians(t_w)), pb * math.cos(math.radians(t_w)))
    return geo.ab((0.0, 0.0), P)


def m_tangente_pt(r, mp, hv):
    T = geo.kreise((0.0, 0.0), r, (mp / 2 + hv, 0.0), mp / 2)[0]
    return geo.ab(T, (mp, 0.0))


def m_tangente_tt(r, mp, hv):
    T1, T2 = geo.kreise((0.0, 0.0), r, (mp / 2 + hv, 0.0), mp / 2)
    return geo.ab(T1, T2)


def m_umkreis(a, b, c, w1, w2):
    A, B, C = geo.sss(a, b, c)
    M1, r1 = _msenk(A, B, w1)
    M2, r2 = _msenk(B, C, w2)
    return geo.ab(geo.geraden(M1, r1, M2, r2), A)


def m_inkreis(a, b, c, w1, w2, lot_w):
    A, B, C = geo.sss(a, b, c)
    W = geo.geraden(A, _halb(A, B, C, w1), B, _halb(B, A, C, w2))
    F = geo.geraden(W, _dreh((0.0, -1.0), lot_w), A, (1.0, 0.0))
    return geo.ab(W, F)


def m_brunnen(ab, bc, be, w1, w2):
    A, B = (0.0, 0.0), (ab, 0.0)
    C = (ab - bc * math.cos(math.radians(be)), bc * math.sin(math.radians(be)))
    M1, r1 = _msenk(A, B, w1)
    M2, r2 = _msenk(B, C, w2)
    return 10 * geo.ab(geo.geraden(M1, r1, M2, r2), A)


L, W = "l", "w"
MODELLE = {
    "2 * sqrt(11 * 7 * 3 * 1) / 10": (m_lot_sss, dict(a=4, b=8, c=10, lot_w=0), dict(a=L, b=L, c=L, lot_w=W), 1),
    "sqrt(16 + (4 * 6 * sin(70) / (8 - 6 * cos(70))) ** 2)": (m_ms_bc, dict(c=8, al=70, b=6, ms_w=0, ms_v=0), dict(c=L, al=W, b=L, ms_w=W, ms_v=L), 1),
    "3.5 / cos(30)": (m_haltestelle, dict(ab=7, al=30, ms_w=0, ms_v=0), dict(ab=L, al=W, ms_w=W, ms_v=L), 1),
    "6 * sin(35)": (m_wh_abstand, dict(w=70, wh_w=0, sp=6, lot_w=0), dict(w=W, wh_w=W, sp=L, lot_w=W), 1),
    "6 * 7 / (3 + 7)": (m_wh_bd, dict(a=6, b=3, c=7, wh_w=0), dict(a=L, b=L, c=L, wh_w=W), 1),
    "acos(5 / 7)": (m_gs_basiswinkel, dict(basis=10, s1=7, s2=7), dict(basis=L, s1=L, s2=L), 1),
    "3.5 / cos(40)": (m_gs_schenkel, dict(basis=7, w1=40, w2=40), dict(basis=L, w1=W, w2=W), 1),
    "acos((81 + 64 - 100) / 144)": (m_sss_gamma, dict(a=9, b=8, c=10), dict(a=L, b=L, c=L), 1),
    "sqrt(36 + 64 - 96 * cos(35))": (m_sws, dict(b=6, c=8, al=35), dict(b=L, c=L, al=W), 1),
    "6 * sin(40)": (m_lot_schenkel, dict(c=6, al=40, lot_w=0), dict(c=L, al=W, lot_w=W), 1),
    "4 / sin(55)": (m_hc_alpha, dict(h=4, al=55), dict(h=L, al=W), 1),
    "sqrt((7 - 4) ** 2 + 9)": (m_hc_b, dict(c=7, h=3, b=5), dict(c=L, h=L, b=L), 1),
    "sqrt((4 - sqrt(16 - 9)) ** 2 + 9)": (m_thales_h, dict(c=8, h=3, mv=0), dict(c=L, h=L, mv=L), 1),
    "sqrt(64 - 25)": (m_thales_bc, dict(ab=8, ac=5, mv=0), dict(ab=L, ac=L, mv=L), 1),
    "9 * sin(35)": (m_thales_a, dict(c=9, al=35, mv=0), dict(c=L, al=W, mv=L), 1),
    "asin(5 / 9)": (m_thales_alpha, dict(c=9, a=5, mv=0), dict(c=L, a=L, mv=L), 1),
    "sqrt(2.5 ** 2 + 25)": (m_tangente_mp, dict(r=2.5, pb=5, t_w=0), dict(r=L, pb=L, t_w=W), 1),
    "sqrt(49 - 9)": (m_tangente_pt, dict(r=3, mp=7, hv=0), dict(r=L, mp=L, hv=L), 1),
    "2 * 3 * sqrt(40) / 7": (m_tangente_tt, dict(r=3, mp=7, hv=0), dict(r=L, mp=L, hv=L), 1),
    "6 * 7 * 8 / (4 * sqrt(10.5 * 4.5 * 3.5 * 2.5))": (m_umkreis, dict(a=6, b=7, c=8, w1=0, w2=0), dict(a=L, b=L, c=L, w1=W, w2=W), 1),
    "sqrt(9 * 4 * 3 * 2) / 9": (m_inkreis, dict(a=5, b=6, c=7, w1=0, w2=0, lot_w=0), dict(a=L, b=L, c=L, w1=W, w2=W, lot_w=W), 1),
    "10 * sqrt(81 + 36 - 108 * cos(60)) / (2 * sin(60))": (m_brunnen, dict(ab=9, bc=6, be=60, w1=0, w2=0), dict(ab=L, bc=L, be=W, w1=W, w2=W), 10),
    "2.5 / sin(40)": (m_laterne, dict(w=80, wh_w=0, abst=2.5), dict(w=W, wh_w=W, abst=L), 1),
    "2 * 5.5 * sin(55)": (m_giebel, dict(sp=110, s1=5.5, s2=5.5), dict(sp=W, s1=L, s2=L), 1),
    "75 * sin(64) / sin(68)": (lambda c, al, be: 10 * m_wsw_b(c, al, be), dict(c=7.5, al=48, be=64), dict(c=L, al=W, be=W), 10),
    "(5 + sqrt(4 * 6.6 ** 2 - 75)) / 2": (lambda c, al, a: m_ssw(c, al, a), dict(c=5, al=60, a=6.6), dict(c=L, al=W, a=L), 1),
    "6 * cos(30) + sqrt(25 - (6 * sin(30)) ** 2)": (lambda c, al, a: m_ssw(c, al, a), dict(c=6, al=30, a=5), dict(c=L, al=W, a=L), 1),
}


def worst(formel, winkel_antwort):
    """(Wert des Modells, Worst Case, Anteile je Schritt). Ablesefehler: 1° bzw. 1 mm · Faktor."""
    fn, p, arten, faktor = MODELLE[formel]
    v0 = fn(**p)
    teile = {}
    for k, art in arten.items():
        d = D_L if art == L else D_W
        teile[k] = max(abs(fn(**{**p, k: p[k] + d}) - v0), abs(fn(**{**p, k: p[k] - d}) - v0))
    ablesen = 1.0 if winkel_antwort else D_L * faktor
    return v0, sum(teile.values()) + ablesen, teile


def toleranz(formel, winkel_antwort):
    """Kleinste Toleranz ≥ Worst Case, mindestens 0,3 cm bzw. 3° (Längen im Maßstab umgerechnet); Längen auf 0,1 · Faktor, Winkel auf 1° aufgerundet."""
    fn, p, arten, faktor = MODELLE[formel]
    v0, wc, teile = worst(formel, winkel_antwort)
    if winkel_antwort:
        return v0, wc, max(3, math.ceil(wc - 1e-9))
    schritt = 0.1 * faktor
    return v0, wc, max(0.3 * faktor, math.ceil(wc / schritt - 1e-9) * schritt)
