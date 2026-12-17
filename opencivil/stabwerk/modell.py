"""
opencivil/stabwerk/modell.py -- was gerechnet wird: das Stabwerk in SI, im Raum.

VERANTWORTUNG:
Die Eingabe des Rechenkerns, ohne Oberflaeche und ohne Projekt: Knoten,
Staebe, Lager, Lasten, Lastfaelle und Kombinationen, alles in N, m und rad.
Gerechnet wird in :mod:`~opencivil.stabwerk.system`, immer im Raum. Ein
ebenes System beschreibt :mod:`~opencivil.stabwerk.eben` und wird dort zu
einem im Raum. Was beide teilen -- wie eine Richtung gehalten ist
(:class:`Halt`), die Arten der Lasten, Lastfall und Kombination --, steht
hier. Bis 2026-12-11 stand dieses Modell in ``stabwerk3d/modell.py`` und
an dieser Stelle das ebene.

DIE ACHSEN DES SYSTEMS:
``x`` und ``y`` waagrecht, ``z`` nach oben, ein Rechtssystem; Drehungen im
Rechtssinn um ihre Achse. Verschiebungen und Lagerkraefte sind positiv
entlang dieser Achsen. Liegt ein Rahmen in der x-z-Ebene, sieht man ihn wie
im 2D-Balkensystem: x nach rechts, z nach oben -- ``y`` zeigt dann vom
Betrachter weg, und eine Drehung im Gegenuhrzeigersinn ist eine um ``-y``.

LASTEN MIT RICHTUNG:
Eine Kraftlast ist positiv in ihrer Richtung (:class:`Richtung`):
«senkrecht» nach unten, wie die Schwerkraft, in x, y oder z des Systems,
oder laengs, quer y oder quer z in den Achsen des Stabs
(:mod:`~opencivil.stabwerk.raumstab`). Eine Momentlast dreht im Rechtssinn um
ihre Richtung -- laengs ist sie ein Torsionsmoment. Lasten in Richtungen des
Systems gelten je Meter Stab -- oder, mit ``projiziert``, je Meter seiner
Projektion auf die Ebene senkrecht zur Richtung, wie Schnee auf einem
geneigten Dach.

HALT:
Ein Lager haelt je Richtung fest (:data:`FEST`), federnd (:func:`feder`)
oder gar nicht (:data:`FREI`) -- dieselbe Wahl fuer die Linienlager eines
Stabs, quer und laengs (:class:`Halt`). Eine Feder in N/m bzw. Nm/rad, eine
Bettung in N/m je m Stab. Bis 2026-10-25 war «fest» eine unendliche
Federzahl und «frei» ``None``, und das System uebersetzte beides an 17
Stellen zurueck.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, replace
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union

from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.stabwerk.raum import Vektor


@dataclass(frozen=True)
class Halt:
    """Wie eine Richtung gehalten ist: frei, fest oder mit einer Feder -- siehe Dateikopf."""

    fest: bool = False
    """Ob sie sich nicht verschiebt."""

    feder: float = 0.0
    """Die Steifigkeit der Feder, die sie haelt -- frei und fest null."""

    @property
    def frei(self) -> bool:
        return not self.fest and self.feder == 0.0


#: Nicht gehalten.
FREI = Halt()

#: Fest gehalten -- eine Richtung ohne Verschiebung.
FEST = Halt(fest=True)


def feder(steifigkeit: float) -> Halt:
    """Von einer Feder gehalten, mit dieser Steifigkeit."""
    return Halt(feder=steifigkeit)


class Lastart(Wahl):
    """Was fuer eine Last auf einem Stab liegt."""

    LINIENLAST = "linienlast"
    """Kraft je Laenge, von ``wert_a`` nach ``wert_b`` linear -- gleichmaessig oder als Dreieck."""

    EINZELLAST = "einzellast"
    MOMENT = "moment"
    """Ein Einzelmoment, im Gegenuhrzeigersinn."""

    LINIENMOMENT = "linienmoment"
    """Moment je Laenge, linear."""

    @property
    def beschriftung(self) -> str:
        return {
            Lastart.LINIENLAST: T("Linienlast"),
            Lastart.EINZELLAST: T("Einzellast"),
            Lastart.MOMENT: T("Einzelmoment"),
            Lastart.LINIENMOMENT: T("Linienmoment"),
        }[self]

    @property
    def verteilt(self) -> bool:
        return self in (Lastart.LINIENLAST, Lastart.LINIENMOMENT)

    @property
    def kraft(self) -> bool:
        return self in (Lastart.LINIENLAST, Lastart.EINZELLAST)


class Richtung(Wahl):
    """Wohin eine Kraftlast zeigt -- oder um welche Achse eine Momentlast dreht --, wenn ihr Wert positiv ist."""

    SENKRECHT = "senkrecht"
    X = "x"
    Y = "y"
    Z = "z"
    LAENGS = "laengs"
    QUER_Y = "quer_y"
    QUER_Z = "quer_z"

    @property
    def beschriftung(self) -> str:
        return {
            Richtung.SENKRECHT: T("↓ senkrecht"),
            Richtung.X: T("in x"),
            Richtung.Y: T("in y"),
            Richtung.Z: T("in z"),
            Richtung.LAENGS: T("längs zum Stab"),
            Richtung.QUER_Y: T("quer, in y des Stabs"),
            Richtung.QUER_Z: T("quer, in z des Stabs"),
        }[self]

    @property
    def stabachse(self) -> Optional[str]:
        """In welcher Achse des Stabs sie liegt -- keine, wenn sie im System liegt."""
        return {Richtung.LAENGS: "x", Richtung.QUER_Y: "y", Richtung.QUER_Z: "z"}.get(self)

    @property
    def im_system(self) -> bool:
        """Ob sie in den Achsen des Systems liegt -- und nicht in denen des Stabs."""
        return self.stabachse is None

    @property
    def systemvektor(self) -> Optional[Vektor]:
        """Die Richtung, wenn sie im System liegt."""
        return {
            Richtung.SENKRECHT: (0.0, 0.0, -1.0),
            Richtung.X: (1.0, 0.0, 0.0),
            Richtung.Y: (0.0, 1.0, 0.0),
            Richtung.Z: (0.0, 0.0, 1.0),
        }.get(self)

    def vektor(self, achsen: Sequence[Vektor]) -> Vektor:
        """Die Richtung als Einheitsvektor im System, fuer einen Stab mit den Achsen ``(x, y, z)``."""
        return self.systemvektor or dict(zip("xyz", achsen))[self.stabachse]

    def projektion(self, achsen: Sequence[Vektor]) -> float:
        """
        Laenge der Projektion je Meter Stab, auf die Ebene senkrecht zu dieser
        Richtung -- in der Ebene ``|cos α|`` fuer senkrecht, ``|sin α|`` fuer
        waagrecht.
        """
        e, x = self.vektor(achsen), achsen[0]
        kosinus = sum(a * b for a, b in zip(e, x))
        return math.sqrt(max(0.0, 1.0 - kosinus * kosinus))


@dataclass(frozen=True)
class Knoten:
    name: str
    x: float
    y: float
    z: float


@dataclass(frozen=True)
class Lager:
    """Ein Lager an einem Knoten -- je Richtung des Systems frei, fest oder Feder."""

    name: str
    knoten: str
    x: Halt = FREI
    """In N/m, wenn Feder."""

    y: Halt = FREI
    z: Halt = FREI
    phi_x: Halt = FREI
    """In Nm/rad, wenn Feder."""

    phi_y: Halt = FREI
    phi_z: Halt = FREI

    @property
    def verschiebungen(self) -> Tuple[Halt, Halt, Halt]:
        return (self.x, self.y, self.z)

    @property
    def drehungen(self) -> Tuple[Halt, Halt, Halt]:
        return (self.phi_x, self.phi_y, self.phi_z)


@dataclass(frozen=True)
class Stab:
    """
    Eine Linie des Systems -- ein Stab, der traegt, oder nur ein Linienlager.

    ``drehung`` ist der Drehwinkel β seiner Achsen um x, in rad. Die
    Linienlager halten laengs und quer in y und z des Stabs: frei, fest oder
    eine Bettung in N/m². Ein Gelenk loest am Stabende alle drei Momente,
    wie ein Kugelgelenk; mit Gelenken an beiden Enden traegt der Stab keine
    Torsion (:mod:`~opencivil.stabwerk.system`).
    """

    name: str
    a: str
    b: str
    EA: float = 0.0
    """N."""

    EI_y: float = 0.0
    """Nm² -- Biegung um y, in der x-z-Ebene des Stabs."""

    EI_z: float = 0.0
    """Nm² -- Biegung um z, in der x-y-Ebene des Stabs."""

    GI_T: float = 0.0
    """Nm² -- Torsion."""

    drehung: float = 0.0
    traegt: bool = True
    gelenk_a: bool = False
    gelenk_b: bool = False
    laengs: Halt = FREI
    quer_y: Halt = FREI
    quer_z: Halt = FREI


@dataclass(frozen=True)
class Stablast:
    """
    Eine Last auf einem Stab. Stellen in m ab seinem Anfang; ``bis = None``
    heisst bis zum Ende. Einzellast und Einzelmoment stehen bei ``von``.
    Werte in N/m, N, Nm oder Nm/m, positiv in ihrer Richtung.
    """

    stab: str
    art: Lastart
    wert_a: float
    wert_b: Optional[float] = None
    """Am Ende des belasteten Bereichs -- ``None``: wie am Anfang."""

    richtung: Richtung = Richtung.SENKRECHT
    von: float = 0.0
    bis: Optional[float] = None
    projiziert: bool = False

    def mal(self, faktor: float) -> "Stablast":
        return replace(self, wert_a=self.wert_a * faktor,
                       wert_b=None if self.wert_b is None else self.wert_b * faktor)


@dataclass(frozen=True)
class Knotenlast:
    """Eine Last an einem Knoten, in den Achsen des Systems: N und Nm."""

    knoten: str
    F: Vektor = (0.0, 0.0, 0.0)
    M: Vektor = (0.0, 0.0, 0.0)

    def mal(self, faktor: float) -> "Knotenlast":
        return replace(self, F=tuple(f * faktor for f in self.F),
                       M=tuple(m * faktor for m in self.M))


@dataclass(frozen=True)
class Lagerverschiebung:
    """
    Ein Lager, das sich um ``u`` verschiebt und um ``phi`` dreht, in den
    Achsen des Systems: m und rad -- eine Setzung etwa. Es wirkt nur, wo das
    Lager haelt: fest gibt es die Verschiebung dem Tragwerk vor, eine Feder
    verschiebt ihren Fusspunkt (Benutzer, 2026-12-17: als Last in einem
    Lastfall, damit jeder Fall eine eigene hat und eine Kombination sie mit
    ihrem Beiwert nimmt).
    """

    knoten: str
    u: Vektor = (0.0, 0.0, 0.0)
    phi: Vektor = (0.0, 0.0, 0.0)

    def mal(self, faktor: float) -> "Lagerverschiebung":
        return replace(self, u=tuple(v * faktor for v in self.u),
                       phi=tuple(v * faktor for v in self.phi))


Last = Union[Stablast, Knotenlast, Lagerverschiebung]


@dataclass
class Lastfall:
    name: str
    lasten: List[Any] = field(default_factory=list)
    """
    Seine Lasten -- im Raum (:data:`Last`) oder in der Ebene
    (:data:`~opencivil.stabwerk.eben.Last`).
    """


@dataclass
class Kombination:
    """Eine Kombination: je Lastfall ein Beiwert. Was nicht dasteht, zaehlt null."""

    name: str
    faktoren: Dict[str, float] = field(default_factory=dict)


@dataclass
class System:
    knoten: List[Knoten] = field(default_factory=list)
    staebe: List[Stab] = field(default_factory=list)
    lager: List[Lager] = field(default_factory=list)
    lastfaelle: List[Lastfall] = field(default_factory=list)
    kombinationen: List[Kombination] = field(default_factory=list)


def kombiniert(lastfaelle: Sequence[Lastfall], kombination: Kombination) -> Lastfall:
    """
    Eine Kombination als Lastfall: jede Last ihres Lastfalls mal dessen
    Beiwert. So laeuft sie durch dieselbe Rechnung wie ein Lastfall -- und
    weil alles linear ist, ist das Ergebnis die Summe der mit ihren Beiwerten
    gewichteten Lastfaelle. Eben wie raeumlich: eine Last kann ``mal``.
    """
    nach_name = {f.name: f for f in lastfaelle}
    lasten: List[Any] = []
    for name, faktor in kombination.faktoren.items():
        fall = nach_name.get(name)
        if fall is None or not faktor:
            continue
        lasten.extend(last.mal(faktor) for last in fall.lasten)
    return Lastfall(kombination.name, lasten)
