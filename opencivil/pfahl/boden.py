"""
opencivil/pfahl/boden.py -- der Baugrund um einen Pfahl.

VERANTWORTUNG:
Die Schichten des Baugrunds, wie der Pfahl sie braucht (:class:`Pfahlschicht`):
Dicke, Boden -- ein Material des Projekts (:mod:`opencivil.material.boden`),
mit seinen Raumlasten über und unter dem Wasser, seiner Festigkeit und
seinem Steifemodul, auf dem der Pfahl gebettet ist --, das Verhalten --
drainiert mit φ'_k und c'_k, undrainiert mit s_u,k
(:class:`~opencivil.geotechnik.verhalten.Verhalten`, wie im Grundbruch) --
und woher die Mantelreibung kommt: gerechnet oder eingegeben (:class:`Mantel`).
Die Spannungen im Boden und die Stücke des Mantels, über die die
Mantelreibung summiert wird, rechnet das Profil
(:class:`~opencivil.geotechnik.profil.Profil`); bis 2026-12-18 stand es hier.

EINHEITEN:
Die Schichten als Grössen.
"""

from __future__ import annotations

from dataclasses import dataclass

from opencivil.core.einheiten import Groesse
from opencivil.core.sprache import T
from opencivil.pfahl.buch import KAP_MANTEL
from opencivil.core.wahl import Wahl
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.material.basis import Baustoff


class Mantel(Wahl):
    """Woher die Mantelreibung einer Schicht kommt."""

    RECHNEN = "rechnen"
    EINGEBEN = "eingeben"

    @property
    def beschriftung(self) -> str:
        return {Mantel.RECHNEN: T("gerechnet"), Mantel.EINGEBEN: T("eingegeben")}[self]

    @property
    def erklaerung(self) -> str:
        return {Mantel.RECHNEN: T("q_s,k = K · σ'_v · tan δ oder α · s_u,k ({kap})", kap=KAP_MANTEL),
                Mantel.EINGEBEN: T("q_s,k eingegeben, etwa aus dem geotechnischen Bericht")}[self]


@dataclass(frozen=True)
class Pfahlschicht:
    """
    Eine Schicht des Baugrunds, vom Terrain an nach unten gezählt. Welche
    Zahlen ihres Bodens und ihrer Mantelreibung gelten, hängt an Verhalten
    und Mantel (:data:`opencivil.pfahl.pfahl.JE_SCHICHT`,
    :func:`opencivil.pfahl.pfahl.aus_dem_boden`); die übrigen stehen da und
    gehen nicht ein.
    """

    name: str
    d: Groesse
    """Die Dicke der Schicht."""

    boden: Baustoff
    """
    Der Boden, ein Material: seine Raumlasten, seine Festigkeit und sein
    Steifemodul -- bis 2026-12-18 Zahlen der Schicht, mit einer Raumlast
    über und unter dem Wasser.
    """

    verhalten: Verhalten
    mantel: Mantel
    q_s: Groesse
    """Die Mantelreibung, charakteristisch -- eingegeben."""

    K: Groesse
    """Der Erddruckbeiwert am Mantel -- gerechnet, drainiert."""

    delta_faktor: Groesse
    """Der Reibungswinkel zwischen Pfahl und Boden im Verhältnis zu φ'_k -- gerechnet, drainiert."""

    alpha: Groesse
    """Die Adhäsion im Verhältnis zu s_u,k -- gerechnet, undrainiert."""

    @property
    def drainiert(self) -> bool:
        return self.verhalten is Verhalten.DRAINIERT
