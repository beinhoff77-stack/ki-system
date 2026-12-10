"""Hilfen fuer die Rechen-Stichprobe H3 (nur Rechnen, kein Zugriff auf Datenbank oder Dateien)."""
from fractions import Fraction as F
import math
ZEILEN = []
FEHLER = []

def A(x):
    return F(str(x).replace(',', '.')) if not isinstance(x, F) else x

def zahl(key, ort, frage, rechnung, wert, soll, einheit=''):
    """Zahl-/Luecken-Aufgabe: rechnung = Text der Rechnung, wert = eigener Wert, soll = gespeicherter Wert."""
    ok = F(wert) == F(str(soll)) if not isinstance(wert, F) else wert == F(str(soll))
    ZEILEN.append((key, ort, 'zahl', frage, rechnung, f'{float(F(wert)):g}', f'{soll}', 'OK' if ok else 'ABWEICHUNG'))
    if not ok: FEHLER.append(key)

def auswahl(key, ort, frage, optionen, soll_idx, tipp=''):
    """optionen = [(Text, wahr:boolean, Begruendung)]; genau die Option soll_idx muss wahr sein."""
    wahre = [i for i, o in enumerate(optionen) if o[1]]
    ok = wahre == [soll_idx]
    teil = ' | '.join(f"{i}:{'WAHR' if o[1] else 'falsch'} ({o[2]})" for i, o in enumerate(optionen))
    ZEILEN.append((key, ort, 'auswahl', frage, teil, f'wahr={wahre}', f'index={soll_idx}', 'OK' if ok else 'ABWEICHUNG'))
    if not ok: FEHLER.append(key)

def befund(key, ort, text):
    ZEILEN.append((key, ort, 'befund', '', text, '', '', 'BEFUND'))

def ausgabe(einheit):
    out = []
    for z in ZEILEN:
        if z[7] == 'BEFUND':
            out.append(f'| {z[0]} | {z[1]} | BEFUND | {z[4]} |')
        else:
            out.append(f'| {z[0]} | {z[1]} | {z[2]} {z[3]} | {z[4]} -> {z[5]}; Soll {z[6]}; {z[7]} |')
    return '\n'.join(out)
