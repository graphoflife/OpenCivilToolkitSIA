"""
opencivil/stabwerk/eben.py -- das ebene Stabwerk in SI, und wie es eines im Raum wird.

VERANTWORTUNG:
Was ein ebenes Balkensystem beschreibt, ohne Oberflaeche und ohne Projekt:
Knoten, Staebe, Lager und Lasten in der x-z-Ebene, in N, m und rad. Aus der
Beschreibung baut sie :mod:`opencivil.projekt.balkensystem`. Gerechnet wird
es als System im Raum (:func:`im_raum`), das in seiner x-z-Ebene liegt
(:data:`~opencivil.stabwerk.art.EBENE`). Was Ebene und Raum teilen -- Halt,
Arten der Lasten, Lastfall und Kombination --, steht in
:mod:`~opencivil.stabwerk.modell`. Bis 2026-12-11 hiess diese Datei
``stabwerk/modell.py``, und :func:`im_raum` stand in der Art.

DIE ACHSEN DES SYSTEMS:
``x`` nach rechts, ``z`` nach oben, Drehungen im Gegenuhrzeigersinn.
Verschiebungen und Lagerkraefte sind positiv entlang dieser Achsen; eine
Lagerkraft nach oben ist positiv.

LASTEN MIT RICHTUNG:
Eine Kraftlast traegt ihre Richtung und ist positiv in Pfeilrichtung
(:class:`Lastrichtung`): «senkrecht» nach unten, wie die Schwerkraft,
«waagrecht» nach rechts, «quer» zur gestrichelten Faser des Stabs, «laengs»
vom Anfang zum Ende. Momentlasten drehen im Gegenuhrzeigersinn. Senkrechte und
waagrechte Lasten gelten je Meter Stab -- oder, mit ``projiziert``, je Meter
der Projektion, wie Schnee auf einem geneigten Dach.

IN DEN RAUM:
Ein Knoten ``(x, z)`` liegt bei ``(x, 0, z)``; ``EI`` wird ``EI_y``,
``EI_z`` und ``GI_T`` bleiben null, und ein Linienlager quer haelt in z des
Stabs. Ein Lager haelt die Drehung um y. Eine Kraft bleibt, wohin sie
zeigt -- quer heisst quer in z des Stabs --, ein Moment im
Gegenuhrzeigersinn dreht um ``-y``, ebenso die Drehung eines Lagers, das
sich bewegt (:class:`Lagerverschiebung`). Was die Ebene nicht kennt, bleibt
null; die :data:`~opencivil.stabwerk.art.EBENE` rechnet es nicht.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import List, Optional, Tuple, Union

from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.stabwerk import modell
from opencivil.stabwerk.modell import FREI, Halt, Kombination, Lastart, Lastfall


class Lastrichtung(Wahl):
    """Wohin eine Kraftlast zeigt, wenn ihr Wert positiv ist."""

    SENKRECHT = "senkrecht"
    WAAGRECHT = "waagrecht"
    QUER = "quer"
    LAENGS = "laengs"

    @property
    def beschriftung(self) -> str:
        return {
            Lastrichtung.SENKRECHT: T("↓ senkrecht"),
            Lastrichtung.WAAGRECHT: T("→ waagrecht"),
            Lastrichtung.QUER: T("quer zum Stab"),
            Lastrichtung.LAENGS: T("längs zum Stab"),
        }[self]

    @property
    def stabachse(self) -> Optional[str]:
        """
        In welcher Achse des Stabs sie liegt: ``x`` laengs, ``z`` quer -- zur
        gestrichelten Faser. Keine, wenn sie im System liegt.
        """
        return {Lastrichtung.LAENGS: "x", Lastrichtung.QUER: "z"}.get(self)

    @property
    def im_system(self) -> bool:
        """Ob sie in den Achsen des Systems liegt -- und nicht in denen des Stabs."""
        return self.stabachse is None

    @property
    def systemvektor(self) -> Optional[Tuple[float, float]]:
        """Die Richtung ``(x, z)``, wenn sie im System liegt."""
        return {Lastrichtung.SENKRECHT: (0.0, -1.0), Lastrichtung.WAAGRECHT: (1.0, 0.0)}.get(self)


@dataclass(frozen=True)
class Knoten:
    name: str
    x: float
    z: float


@dataclass(frozen=True)
class Lager:
    """Ein Lager an einem Knoten -- je Richtung frei, fest oder Feder."""

    name: str
    knoten: str
    x: Halt = FREI
    """In N/m, wenn Feder."""

    z: Halt = FREI
    phi: Halt = FREI
    """In Nm/rad, wenn Feder."""


@dataclass(frozen=True)
class Stab:
    """
    Eine Linie des Systems -- ein Stab, der traegt, oder nur ein Linienlager.

    ``quer`` und ``laengs`` sind die Linienlager: frei, fest oder eine
    Bettung in N/m². Die Gelenke gelten fuer das Moment am Ende.
    """

    name: str
    a: str
    b: str
    EA: float = 0.0
    """N."""

    EI: float = 0.0
    """Nm²."""

    traegt: bool = True
    gelenk_a: bool = False
    gelenk_b: bool = False
    quer: Halt = FREI
    laengs: Halt = FREI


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

    richtung: Lastrichtung = Lastrichtung.SENKRECHT
    von: float = 0.0
    bis: Optional[float] = None
    projiziert: bool = False

    def mal(self, faktor: float) -> "Stablast":
        return replace(self, wert_a=self.wert_a * faktor,
                       wert_b=None if self.wert_b is None else self.wert_b * faktor)


@dataclass(frozen=True)
class Knotenlast:
    """Eine Last an einem Knoten, in den Achsen des Systems: N, N, Nm."""

    knoten: str
    Fx: float = 0.0
    Fz: float = 0.0
    M: float = 0.0

    def mal(self, faktor: float) -> "Knotenlast":
        return replace(self, Fx=self.Fx * faktor, Fz=self.Fz * faktor, M=self.M * faktor)


@dataclass(frozen=True)
class Lagerverschiebung:
    """
    Ein Lager, das sich verschiebt und dreht, in den Achsen des Systems: m, m
    und rad, die Drehung im Gegenuhrzeigersinn (:class:`modell.Lagerverschiebung`).
    """

    knoten: str
    ux: float = 0.0
    uz: float = 0.0
    phi: float = 0.0

    def mal(self, faktor: float) -> "Lagerverschiebung":
        return replace(self, ux=self.ux * faktor, uz=self.uz * faktor, phi=self.phi * faktor)


Last = Union[Stablast, Knotenlast, Lagerverschiebung]


@dataclass
class System:
    knoten: List[Knoten] = field(default_factory=list)
    staebe: List[Stab] = field(default_factory=list)
    lager: List[Lager] = field(default_factory=list)
    lastfaelle: List[Lastfall] = field(default_factory=list)
    kombinationen: List[Kombination] = field(default_factory=list)


#: Je Richtung einer Kraft in der Ebene die im Raum: quer heisst dort quer in z des Stabs.
_RICHTUNG_IM_RAUM = {
    Lastrichtung.SENKRECHT: modell.Richtung.SENKRECHT,
    Lastrichtung.WAAGRECHT: modell.Richtung.X,
    Lastrichtung.QUER: modell.Richtung.QUER_Z,
    Lastrichtung.LAENGS: modell.Richtung.LAENGS,
}


def im_raum(system: System) -> modell.System:
    """Das ebene System als eines im Raum, in der x-z-Ebene -- siehe Dateikopf."""
    return modell.System(
        knoten=[modell.Knoten(k.name, k.x, 0.0, k.z) for k in system.knoten],
        staebe=[modell.Stab(s.name, s.a, s.b, EA=s.EA, EI_y=s.EI, traegt=s.traegt,
                            gelenk_a=s.gelenk_a, gelenk_b=s.gelenk_b, laengs=s.laengs,
                            quer_z=s.quer)
                for s in system.staebe],
        lager=[modell.Lager(l.name, l.knoten, x=l.x, z=l.z, phi_y=l.phi) for l in system.lager],
        lastfaelle=[Lastfall(f.name, [_last_im_raum(l) for l in f.lasten])
                    for f in system.lastfaelle],
        kombinationen=list(system.kombinationen))


def _last_im_raum(last: Last) -> modell.Last:
    """
    Eine Last der Ebene im Raum. Ein Moment im Gegenuhrzeigersinn dreht um
    ``-y`` des Systems -- an einem Stab um sein ``y``, das in der Ebene
    ``-y`` ist (:func:`~opencivil.stabwerk.raumstab.achsen_eben`).
    """
    if isinstance(last, Knotenlast):
        return modell.Knotenlast(last.knoten, F=(last.Fx, 0.0, last.Fz), M=(0.0, -last.M, 0.0))
    if isinstance(last, Lagerverschiebung):
        return modell.Lagerverschiebung(last.knoten, u=(last.ux, 0.0, last.uz),
                                        phi=(0.0, -last.phi, 0.0))
    richtung = _RICHTUNG_IM_RAUM[last.richtung] if last.art.kraft else modell.Richtung.QUER_Y
    return modell.Stablast(last.stab, last.art, last.wert_a, last.wert_b, richtung, last.von,
                           last.bis, last.projiziert)
