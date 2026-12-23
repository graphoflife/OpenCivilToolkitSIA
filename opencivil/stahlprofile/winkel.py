"""
opencivil/stahlprofile/winkel.py -- die Winkelprofile, für die Verbindungen.

VERANTWORTUNG:
Welche Winkel es gibt, je mit ihren Massen, ihrer Fläche und dem Abstand
ihres Schwerpunkts (:class:`Winkelprofil`), gesucht nach dem Namen
(:func:`winkel`). Ein Winkel heisst wie die Rohre nach seinen Massen:
«L 80 x 80 x 8», der längere Schenkel zuerst.

NICHT IN DER PROFILTABELLE:
Balkensystem und Querschnittsanalyse (:mod:`opencivil.stahlprofile.tabelle`)
kennen keine Winkel. Ihre Achsen stehen längs der Schenkel, ein Winkel knickt
aber um seine schräge, schwächere Achse: L 80 x 80 x 8 hat dort 30 statt
72 cm⁴. Ohne sie rechnete das Knicken zu günstig.

QUELLE:
Die Masse stehen in :data:`opencivil.stahlprofile.zeilen.WINKEL`. A und der
Schwerpunkt sind gerechnet, die Rundungen mit dem Zwickel der anderen Profile
(:data:`~opencivil.stahlprofile.formen.ZWICKEL`); das trifft die Werte der
Quelle auf ihre drei Stellen.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple

from opencivil.core.sprache import T
from opencivil.stahlprofile import zeilen
from opencivil.stahlprofile.formen import ZWICKEL, Punkt, ausgerundet


@dataclass(frozen=True)
class Winkelprofil:
    """Ein Winkel, seine Masse in mm: ``h`` der längere Schenkel, ``b`` der andere."""

    name: str
    h: float
    b: float
    t: float
    r_1: float
    """Die Ausrundung zwischen den Schenkeln."""

    r_2: float
    """Die Rundung innen an den Spitzen."""

    @property
    def gleichschenklig(self) -> bool:
        return self.h == self.b

    @property
    def A(self) -> float:
        """Die Fläche in mm²."""
        return ((self.h + self.b - self.t) * self.t
                + ZWICKEL[0] * (self.r_1 ** 2 - 2.0 * self.r_2 ** 2))

    def schwerpunkt(self, lang: bool = True) -> float:
        """Vom Rücken bis zum Schwerpunkt, längs des längeren oder des anderen Schenkels gemessen, mm."""
        l, quer = (self.h, self.b) if lang else (self.b, self.h)
        a, e = ZWICKEL[0], ZWICKEL[1]
        t, r_1, r_2 = self.t, self.r_1, self.r_2
        moment = (l * t * l / 2.0 + (quer - t) * t * t / 2.0
                  + a * r_1 ** 2 * (t + e * r_1)
                  - a * r_2 ** 2 * ((l - e * r_2) + (t - e * r_2)))
        return moment / self.A

    def umriss(self) -> List[Punkt]:
        """Der Rücken unten links bei null, der längere Schenkel nach oben."""
        h, b, t = self.h, self.b, self.t
        return ausgerundet([(0, 0), (b, 0), (b, t), (t, t), (t, h), (0, h)],
                           [0, 0, self.r_2, self.r_1, self.r_2, 0])


def _tabelle() -> Tuple[Winkelprofil, ...]:
    profile = []
    for zeile in zeilen.WINKEL.strip().splitlines():
        name = zeile.split()
        profile.append(Winkelprofil(f"L {name[0]} x {name[1]} x {name[2]}", *map(float, name)))
    return tuple(profile)


#: Alle Winkel nach ihrem Namen, die gleichschenkligen zuerst.
WINKEL: Dict[str, Winkelprofil] = {w.name: w for w in _tabelle()}


def winkel(name: str) -> Winkelprofil:
    """Der Winkel dieses Namens -- einen anderen sagt ein ``KeyError``, als Satz."""
    if name not in WINKEL:
        raise KeyError(T("Einen Winkel «{name}» gibt es nicht.", name=name))
    return WINKEL[name]
