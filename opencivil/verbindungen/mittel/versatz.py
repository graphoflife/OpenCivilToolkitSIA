"""
opencivil/verbindungen/mittel/versatz.py -- eine Strebe, die in einem Einschnitt auf einen Gurt drückt.

VERANTWORTUNG:
Die Geometrie eines Versatzes und seine Regeln (SIA 265:2012, 6.9.2): wie tief
der Einschnitt sein darf, wie lang das Holz davor abschert, und wie viel Holz
unter einem Winkel zur Faser trägt.

DIE FORM:
Einfach: die Stirn halbiert den stumpfen Winkel zwischen Strebe und Gurt, so
drückt sie auf beide Hölzer unter β/2 zur Faser. Doppelt: vorn eine solche
Stirn, dahinter eine zweite, rechtwinklig zur Strebe und tiefer. Beide
Einschnitte teilen sich die Länge, auf der die Strebe steht.

EINHEITEN:
m und rad.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional, Tuple

REFERENZ_VORHOLZ = "SIA 265:2012, 6.9.2.1, (114)"
REFERENZ_EINSCHNITT = "SIA 265:2012, 6.9.2.1, (115)"
REFERENZ_STREBE = "SIA 265:2012, 6.9.2.1, (116)"
REFERENZ_SCHIEF = "SIA 265:2012, 6.9.1.2, (113)"
REFERENZ_TIEFE = "SIA 265:2012, 6.9.2.2, Tabelle 38"

#: So lang ist das Vorholz mindestens, m (Figur 40).
VORHOLZ_AB = 0.150

#: Um so viel liegt die zweite Stirn tiefer als die erste, m.
STUFE = 0.010

#: Was ein Stoss von Holz auf Holz längs der Faser trägt, bezogen auf f_c,0,d.
LAENGS = 0.8


def schief(f_0: float, f_90: float, alpha: float) -> float:
    """Die Druckfestigkeit unter dem Winkel ``alpha`` zur Faser, (113)."""
    laengs = LAENGS * f_0
    return laengs * f_90 / (laengs * math.sin(alpha) ** 2 + f_90 * math.cos(alpha) ** 2)


@dataclass(frozen=True)
class Versatz:
    """Ein einfacher Versatz -- mit ``t_2`` ein doppelter."""

    b: float
    """Die Breite, auf der Strebe und Gurt aufeinander liegen."""

    d: float
    """Die Höhe der Strebe."""

    h: float
    """Die Höhe des Gurts."""

    beta: float
    a_v: float
    """Das Vorholz an der Oberkante des Gurts, bis zum Einschnitt."""

    t_1: float
    t_2: Optional[float]
    abheben: str
    """Was gilt, wenn die Strebe zieht statt drückt, ein Satz."""

    @property
    def tiefen(self) -> Tuple[float, ...]:
        return (self.t_1,) if self.t_2 is None else (self.t_1, self.t_2)

    @property
    def t(self) -> float:
        """Was an Tiefe zusammen drückt."""
        return sum(self.tiefen)

    @property
    def e(self) -> float:
        """Die Länge, auf der die Strebe auf dem Gurt steht."""
        return self.d / math.sin(self.beta)

    @property
    def hinten(self) -> float:
        """Vom Beginn des Einschnitts bis unter die hinterste Stirn."""
        if self.t_2 is None:
            return self.t_1 * math.tan(self.beta / 2.0)
        return self.e / 2.0 + self.t_2 * math.tan(self.beta)

    @property
    def a(self) -> float:
        """Die Länge, auf der das Vorholz abschert, bis zur Spitze des tiefsten Einschnitts."""
        return self.a_v + self.hinten

    @property
    def alpha(self) -> float:
        """Unter welchem Winkel zur Faser die Stirn im Mittel drückt."""
        return self.beta * (0.5 if self.t_2 is None else 0.75)

    @property
    def tiefst(self) -> float:
        return max(self.tiefen)

    @property
    def h_net(self) -> float:
        return self.h - self.tiefst

    def grenzen(self) -> Tuple[float, ...]:
        """Je Einschnitt seine grösste Tiefe (Tabelle 38)."""
        if self.t_2 is not None:
            return self.h / 6.0, self.h / 4.0
        anteil = min(max((math.degrees(self.beta) - 50.0) / 10.0, 0.0), 1.0)
        return (self.h * (1.0 / 4.0 - anteil * (1.0 / 4.0 - 1.0 / 6.0)),)

    def passt(self) -> bool:
        """Ob die Einschnitte auf der Länge Platz haben, auf der die Strebe steht."""
        if self.t_2 is None:
            return self.hinten < self.e
        haelfte = self.e / 2.0
        return (self.t_1 * math.tan(self.beta / 2.0) < haelfte
                and self.t_2 * math.tan(self.beta) < haelfte)
