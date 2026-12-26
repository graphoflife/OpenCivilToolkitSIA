"""
opencivil/verbindungen/arten/blechform.py -- das Knotenblech, an dem ein Stab sitzt.

VERANTWORTUNG:
Was ein Knotenblech ist, welcher Stab auch daran sitzt -- ein Winkel mit
Schrauben (:mod:`.knotenblech`) oder ein Rohr mit Nähten (:mod:`.rohr`): seine
Zahlen, sein Umriss, die Naht am Gurt oder an der Stütze, was N in ihr bewirkt
und wie es an einer Stütze zieht.

DIE FORM:
x längs des Stabs, null, wo seine Systemlinie die Naht trifft, zum Stab hin;
z quer dazu nach oben, null auf der Systemlinie. Die Naht läuft unter dem
Winkel α durch den Nullpunkt; ihre Mitte liegt e_N daneben. Zwischen ihr und
dem Ende des Blechs sind die Ränder gerade.

WIE BREIT ES TRÄGT (nach Vorgabe, nicht nachgeschlagen):
Die Kraft breitet sich im Blech unter 30° aus, höchstens bis zum näheren Rand.
Die SIA 263 verlangt ein Tragmodell im Gleichgewicht (5.4.1.8), nennt aber
keine Breite.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import List, Tuple

from opencivil.core.einheiten import GRAD, MM, N_PRO_MM2
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld
from opencivil.verbindungen.arten.fahnenblech import TOLERANZ
from opencivil.verbindungen.bausteine import Nahtpaar
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.stuetzenknoten import Knotenanschluss
from opencivil.verbindungen.zeichnung import Punkt

#: Unter diesem Winkel breitet sich die Kraft im Knotenblech aus -- siehe Dateikopf.
AUSBREITUNG = math.radians(30.0)


def blechfelder() -> List[Feld]:
    """Die Zahlen des Knotenblechs und seiner Naht."""
    return [
        Feld("t", "t", MM, T("Dicke des Knotenblechs"), 0, beschriftung=T("Blechdicke"), schritt=1),
        Feld("b_K", "b_K", MM, T("Breite des Blechs an seinem Ende, quer zum Stab"), 0,
             beschriftung=T("Breite am Ende"), schritt=10),
        Feld("alpha", r"\alpha", GRAD, T("Winkel zwischen Stab und Naht"), 0,
             beschriftung=T("Winkel zur Naht"), schritt=5),
        Feld("g", "g", MM, T("Von der Naht zum Ende des Stabs, auf der Systemlinie"), 0,
             beschriftung=T("Naht bis Stab"), schritt=5),
        Feld("l_K", "l_K", MM, T("Länge der Naht"), 0, beschriftung=T("Länge der Naht"),
             schritt=10),
        Feld("e_N", "e_N", MM, T("Von der Systemlinie zur Mitte der Naht, längs der Naht"), 0,
             beschriftung=T("Versatz der Naht"), schritt=5,
             hinweis=T("Null, wo die Systemlinie die Mitte der Naht trifft; positiv zum Stab hin")),
        Feld("a", "a", MM, T("Dicke der Kehlnaht, auf jeder Seite des Blechs"), 0,
             beschriftung=T("Kehlnaht"), schritt=1),
        Feld("f_uE", "f_{uE}", N_PRO_MM2, T("Zugfestigkeit des Schweissguts"), 0,
             "SIA 263:2013, 6.3.2.2", beschriftung=T("Schweissgut"), schritt=10,
             hinweis=T("In der Regel 510 N/mm²; für S460 mindestens so viel wie der Stahl"))]


class Blechform:
    """
    Das Knotenblech in der Form eines Anschlusses. Sie hat die Felder ``b_K``, ``alpha``,
    ``l_K``, ``e_N``, ``a`` und ``t``, und dazu, was der Stab bestimmt.
    """

    b_K: float
    alpha: float
    l_K: float
    e_N: float
    a: float
    t: float

    @property
    def ende(self) -> float:
        """Wo das Blech endet."""
        raise NotImplementedError

    @property
    def mitte(self) -> float:
        """Wie weit die Mitte des Blechs an seinem Ende über der Systemlinie liegt."""
        return 0.0

    def auf_der_naht(self, s: float) -> Punkt:
        """Der Punkt der Naht, ``s`` vom Nullpunkt."""
        return s * math.cos(self.alpha), s * math.sin(self.alpha)

    @property
    def umriss(self) -> List[Punkt]:
        """Das Knotenblech: unten an der Naht, unten und oben am Ende, oben an der Naht."""
        halb = self.b_K / 2.0
        return [self.auf_der_naht(self.e_N - self.l_K / 2.0), (self.ende, self.mitte - halb),
                (self.ende, self.mitte + halb), self.auf_der_naht(self.e_N + self.l_K / 2.0)]

    @property
    def passt(self) -> bool:
        """Ob das Blech neben dem Stab von der Naht bis zu seinem Ende reicht."""
        a, _, _, d = self.umriss
        return max(a[0], d[0]) <= self.ende - TOLERANZ and a[1] < self.mitte < d[1]

    def raender(self, x: float) -> Tuple[float, float]:
        """Bei ``x`` von der Mitte quer zum Stab zu den beiden Rändern des Blechs."""
        ecken, schnitte = self.umriss, []
        for (x_0, z_0), (x_1, z_1) in zip(ecken, ecken[1:] + ecken[:1]):
            if min(x_0, x_1) - TOLERANZ <= x <= max(x_0, x_1) + TOLERANZ and x_0 != x_1:
                schnitte.append(z_0 + (z_1 - z_0) * (x - x_0) / (x_1 - x_0))
        return (self.mitte - min(schnitte), max(schnitte) - self.mitte) if schnitte else (0.0, 0.0)

    @property
    def nahtpaar(self) -> Nahtpaar:
        return Nahtpaar(self.a, self.l_K, ("blech", "tragend"))

    def in_der_naht(self, N: float) -> Schnittkraefte:
        """Was N im Stab an der Naht bewirkt: ihr N quer zu ihr, V längs."""
        quer = N * math.sin(self.alpha)
        return Schnittkraefte(quer, N * math.cos(self.alpha), quer * self.e_N)

    def an_der_stuetze(self) -> Knotenanschluss:
        """N wirkt längs des Stabs durch den Punkt, wo seine Systemlinie die Naht trifft."""
        blech = (self.e_N - self.l_K / 2.0, self.e_N + self.l_K / 2.0)
        return Knotenanschluss(None, *blech, richtung=(math.sin(self.alpha), math.cos(self.alpha)), blech=blech,
                               dicke=self.t)
