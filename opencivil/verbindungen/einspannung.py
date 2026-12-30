"""
opencivil/verbindungen/einspannung.py -- woraus ein eingespannter Stützenfuss für seine Nachweise besteht.

VERANTWORTUNG:
Der Fuss einer Stütze (:class:`~opencivil.verbindungen.fuss.Fuss`), dazu die
Anker und ihre Hebelarme (:class:`Einspannung`), und wie sich N und M auf
Druck und Zug verteilen (:func:`druck_und_zug`).

DAS MODELL (nach Vorgabe, nicht nachgeschlagen):
Ein Kräftepaar. Der Druck liegt in der Mitte des Streifens unter einem Flansch
(z_c neben der Achse), der Zug in den Ankern der anderen Seite (z_t). Was unter
dem Steg drückt, zählt nicht. Hält der Druck das Moment allein, drücken beide
Flansche, und die Anker bekommen nichts; zieht die Stütze so stark, dass keiner
drückt, ziehen beide Reihen. Jede Verteilung steht im Gleichgewicht mit N und
M. Sie setzt voraus, dass die Anker fliessen, bevor etwas reisst (SIA 263:2013,
6.8.2.1).

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import NamedTuple, Tuple

from opencivil.verbindungen.fuss import Fuss
from opencivil.verbindungen.mittel.anker import Ankerreihe


def druck_und_zug(P: float, M: float, z_c: float, z_t: float) -> Tuple[float, float]:
    """
    Der grösste Druck unter einem Flansch und der grösste Zug einer Ankerreihe
    -- ``P`` als Druck positiv, ``M`` nie negativ.
    """
    if P >= 0.0 and M <= P * z_c:
        return P / 2.0 + M / (2.0 * z_c), 0.0
    if P < 0.0 and M <= -P * z_t:
        return 0.0, -P / 2.0 + M / (2.0 * z_t)
    T = (M - P * z_c) / (z_t + z_c)
    return T + P, T


@dataclass(frozen=True, kw_only=True)
class Einspannung(Fuss):
    """Die Bausteine eines Fusses mit Ankern beidseits der Stütze."""

    anker: Ankerreihe
    z_c: float
    """Von der Achse der Stütze zur Mitte des Drucks unter einem Flansch."""

    z_t: float
    """Von der Achse der Stütze zu den Ankern."""

    m: float
    """Von der Aussenseite des Flanschs zu den Ankern: so weit kragt die Platte aus."""

    b_t: float
    """Wie breit die Platte am Flansch den Zug einer Reihe trägt."""

    c_x: float
    """Überdeckung der Anker zum Rand des Betons, in der Richtung des Moments."""

    c_y: float
    """Überdeckung der Anker zum Rand des Betons, quer dazu."""

    @property
    def C_Rd(self) -> float:
        """Was der Streifen unter einem Flansch trägt."""
        return self.aufstand.b_f * self.aufstand.d_f * self.f

    def je_anker(self, T: float) -> float:
        """Was ein Anker vom Zug seiner Reihe bekommt."""
        return T / self.anker.n


class Einspannwirkung(NamedTuple):
    """
    Was eine Kombination an der Unterkante der Fussplatte bewirkt. ``N``, ``V``
    und ``M`` heissen wie beim gelenkigen Fuss
    (:class:`~opencivil.verbindungen.fuss.Fusswirkung`).
    """

    N: float
    V: float
    M: float
    """Aus der Knagge, V · z -- null, wo die Reibung V hält."""

    M_Ed: float
    """Das Moment der Kombination, ohne Vorzeichen."""

    C: float
    """Der grösste Druck unter einem Flansch."""

    T: float
    """Der grösste Zug einer Ankerreihe."""

    @property
    def M_ges(self) -> float:
        return self.M_Ed + self.M
