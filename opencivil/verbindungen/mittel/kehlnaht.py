"""
opencivil/verbindungen/mittel/kehlnaht.py -- was eine Kehlnaht trägt.

VERANTWORTUNG:
Der Widerstand je Länge nach SIA 263:2013, 6.3.2: im Wurzelschnitt (87) mit
dem Schweissgut, im Schenkelschnitt (88) mit dem schwächeren Stahl, beide
unabhängig von der Richtung der Kraft; ab welcher Dicke zwei Kehlnähte so
stark sind wie ihr Blech; und was die Norm für die Dicke empfiehlt (6.3.6).

EINHEITEN:
SI-Basis, Nahtdicken in m, Widerstände in N/m.
"""

from __future__ import annotations

import math

from opencivil.core.einheiten import N_PRO_MM, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert

REFERENZ_WURZEL = "SIA 263:2013, 6.3.2.2, (87)"
REFERENZ_SCHENKEL = "SIA 263:2013, 6.3.2.2, (88)"
REFERENZ_LAENGE = "SIA 263:2013, 6.3.2.5"
REFERENZ_GUT = "SIA 263:2013, 6.3.2.3"
REFERENZ_DICKE = "SIA 263:2013, 6.3.6.3"
REFERENZ_EMPFOHLEN = "SIA 263:2013, 6.3.6.4"

#: Kürzere Nähte zählen nicht (6.3.2.5), m.
LAENGE_AB = 0.040

#: Wie dick eine Kehlnaht in der Regel höchstens ist, bezogen auf das dünnere Teil (6.3.6.3).
DICKE_BIS = 0.7


def wurzel(a: float, f_uE: float, gamma_M2: float) -> float:
    """Der Widerstand je Länge im Wurzelschnitt (87)."""
    return a * 0.6 * f_uE / gamma_M2


def schenkel(a: float, f_y: float, gamma_M2: float) -> float:
    """Der Widerstand je Länge im Schenkelschnitt (88), die Schenkel gleich lang: s = a · √2."""
    return a * math.sqrt(2.0) * 0.8 * f_y / gamma_M2


def voll_ab(t: float, f_y: float, gamma_M1: float, f_uE: float, gamma_M2: float) -> float:
    """Ab welcher Dicke zwei Kehlnähte so viel tragen wie ihr Blech der Dicke ``t``, f_y t / γ_M1."""
    je_naht = t * f_y / gamma_M1 / 2.0
    return je_naht / min(wurzel(1.0, f_uE, gamma_M2), schenkel(1.0, f_y, gamma_M2))


def empfohlen(t_max: float) -> float:
    """Die kleinste empfohlene Dicke nach dem dickeren Teil (6.3.6.4), m -- null, wo die Norm keine nennt."""
    mm = t_max * 1e3
    return 0.0 if mm < 13.0 else 0.004 if mm < 18.0 else 0.005 if mm < 26.0 else 0.006


def widerstand_schreiben(p: Protokoll, w: Zwischenwerte, *, a: Wert, f_uE: Wert, f_y: Wert,
                         gamma_M2: Wert) -> Wert:
    """Der kleinere Widerstand der beiden Schnitte je Länge -- ``f_y`` der des schwächeren Stahls."""
    def je_laenge(name: str, symbol: str, si: float) -> Wert:
        return w.wert(name, symbol, Groesse.aus_si(si, N_PRO_MM), 0)

    zahlen = a.groesse.si, gamma_M2.groesse.si
    F_w = je_laenge("F_w", "F_{w,Rd}", wurzel(zahlen[0], f_uE.groesse.si, zahlen[1]))
    p.formel(F_w, r"@a \cdot \frac{0.6 \cdot @f}{@g}", {"a": a, "f": f_uE, "g": gamma_M2},
             titel=T("Widerstand einer Kehlnaht je Länge, Wurzelschnitt"),
             referenz=REFERENZ_WURZEL, name="Kehlnaht im Wurzelschnitt")
    F_s = je_laenge("F_s", "F_{s,Rd}", schenkel(zahlen[0], f_y.groesse.si, zahlen[1]))
    p.formel(F_s, r"@a \cdot \sqrt{2} \cdot \frac{0.8 \cdot @f}{@g}",
             {"a": a, "f": f_y, "g": gamma_M2},
             titel=T("Widerstand einer Kehlnaht je Länge, Schenkelschnitt"),
             referenz=REFERENZ_SCHENKEL, name="Kehlnaht im Schenkelschnitt")
    return min(F_w, F_s, key=lambda f: f.groesse.si)
