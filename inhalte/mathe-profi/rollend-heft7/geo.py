"""HEFT-K7: unabhängige Zweitrechnung der Sollwerte über Koordinaten (Gleitkomma). Die Sollwerte selbst stehen in den th_*.py als Formeln
(Kosinussatz, Sinussatz, Pythagoras …) und werden mit kern.rd gerundet; bauen.py vergleicht beide Rechnungen (Abstand höchstens die Toleranz).
Nur zur Berechnung der Sollwerte – das Kind misst im Heft."""
import math


def pol(r, grad, start=(0.0, 0.0)):
    return (start[0] + r * math.cos(math.radians(grad)), start[1] + r * math.sin(math.radians(grad)))


def ab(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def winkel(s, p, q):
    """Winkel (Grad) bei s zwischen sp und sq."""
    u = (p[0] - s[0], p[1] - s[1])
    v = (q[0] - s[0], q[1] - s[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))


def kreise(m1, r1, m2, r2):
    """Schnittpunkte zweier Kreise (oberer zuerst)."""
    d = ab(m1, m2)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(r1 * r1 - a * a)
    ex, ey = (m2[0] - m1[0]) / d, (m2[1] - m1[1]) / d
    px, py = m1[0] + a * ex, m1[1] + a * ey
    return sorted([(px - h * ey, py + h * ex), (px + h * ey, py - h * ex)], key=lambda p: -p[1])


def geraden(p1, r1, p2, r2):
    """Schnittpunkt der Geraden p1 + t·r1 und p2 + s·r2."""
    det = r1[0] * (-r2[1]) - r1[1] * (-r2[0])
    t = ((p2[0] - p1[0]) * (-r2[1]) - (p2[1] - p1[1]) * (-r2[0])) / det
    return (p1[0] + t * r1[0], p1[1] + t * r1[1])


def sss(a, b, c):
    """Dreieck mit A(0|0), B(c|0), C oben."""
    return (0.0, 0.0), (float(c), 0.0), kreise((0.0, 0.0), b, (float(c), 0.0), a)[0]


def lot(p, q1, q2):
    """Abstand von p zur Geraden durch q1, q2."""
    return abs((q2[0] - q1[0]) * (q1[1] - p[1]) - (q1[0] - p[0]) * (q2[1] - q1[1])) / ab(q1, q2)


def umkreis(A, B, C):
    m1 = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    m2 = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    U = geraden(m1, (-(B[1] - A[1]), B[0] - A[0]), m2, (-(C[1] - B[1]), C[0] - B[0]))
    return U, ab(U, A)


def inkreis(A, B, C):
    def halb(S, P, Q):
        u = ((P[0] - S[0]) / ab(S, P), (P[1] - S[1]) / ab(S, P))
        v = ((Q[0] - S[0]) / ab(S, Q), (Q[1] - S[1]) / ab(S, Q))
        return (u[0] + v[0], u[1] + v[1])
    W = geraden(A, halb(A, B, C), B, halb(B, A, C))
    return W, lot(W, A, B)
