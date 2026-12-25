"""
opencivil/verbindungen/stoss.py -- woraus der Stoss eines I-Profils mit Laschen für seine Nachweise besteht.

VERANTWORTUNG:
Die Schraubengruppen und Bleche eines Stosses (:class:`Stoss`), und wie sich N,
V und M auf seine Flansche und den Steg verteilen (:meth:`Stoss.wirkung`).
Schrauben und Löcher prüfen die gemeinsamen Nachweise (:mod:`.nachweise`), den
Flansch neben den Laschen und deren Druck eigene (:mod:`.nachweise_stoss`).

DAS MODELL:
N, V und M gelten in der Mitte des Stosses. Vom Moment und von der Normalkraft
nimmt der Steg den Teil, der ihm nach seiner Steifigkeit zukommt, κ_M und κ_N;
der Rest geht als Kräftepaar und je zur Hälfte durch die Flansche. Auf Wunsch
tragen die Flansche das ganze Moment. V geht durch den Steg, und weil die
Schrauben dort neben der Mitte sitzen, bekommen sie dazu V · e_S. Das ist ein
Gleichgewicht, wie es SIA 263:2013, 6.6.3.1 verlangt; ein Verfahren nennt die
Norm nicht (nach Vorgabe, nicht nachgeschlagen).

Stehen die Stücke aufeinander (:attr:`Stoss.kontakt`), geht der Druck durch die
Fuge (6.5.2.1). Die Laschen tragen das ganze Moment, ohne dass der Druck es
entlastet, und quer in jeder Richtung mindestens 2.5 % des Drucks (6.5.2.2).

EINHEITEN:
SI-Basis; N als Zug positiv.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import NamedTuple, Tuple

from opencivil.verbindungen.bausteine import Blechschnitt, Schraubengruppe
from opencivil.verbindungen.gruppe import Schnittkraefte

NICHTS = Schnittkraefte(0.0, 0.0, 0.0)

#: So viel vom Druck durch den Kontakt müssen die Laschen quer übernehmen können (6.5.2.2).
QUER_ANTEIL = 0.025


@dataclass(frozen=True)
class Flansch:
    """Der Flansch des gestossenen Profils am äussersten Loch, wo noch keine Lasche hilft."""

    stahl: str
    """Die Rolle seines Stahls."""

    b: float
    t: float
    loecher: int
    d_0: float
    x_a: float
    """Von der Mitte des Stosses bis zu diesem Loch."""

    @property
    def A(self) -> float:
        return self.b * self.t

    @property
    def A_net(self) -> float:
        return (self.b - self.loecher * self.d_0) * self.t


@dataclass(frozen=True)
class Druckblech:
    """Laschen, die unter Druck zwischen zwei Schraubenreihen ausknicken können."""

    kurz: str
    """Der Index an ihren Zeichen."""

    ort: str
    t: float
    b: float
    """Ihre Breite, zwei nebeneinander zusammen -- am Steg ihre Höhe."""

    L_K: float
    n: int = 1
    """Auf wie viele solche sich die Kraft verteilt."""

    am_steg: bool = False


class Stosskraefte(NamedTuple):
    """Was eine Kombination in den Laschen bewirkt, N und Nm -- den Druck im Kontakt nennt ``kontakt``."""

    N: float
    V: float
    M: float
    zug: float
    """Im gezogenen Flansch -- null, wo beide gedrückt sind."""

    druck: float
    """Im gedrückten, als Betrag -- null, wo beide gezogen sind."""

    zug_aussen: float
    """Im gezogenen Flansch am äussersten Loch: dort hat V das Moment schon vergrössert."""

    mitte: Schnittkraefte
    """Was die Laschen am Steg in der Mitte des Stosses übertragen."""

    steg: Schnittkraefte
    """Dasselbe im Schwerpunkt der Schrauben einer Seite."""

    schrauben: Tuple[Schnittkraefte, ...]
    """Je :attr:`Stoss.gruppen`, in derselben Folge."""

    schnitte: Tuple[Schnittkraefte, ...]
    """Je :attr:`Stoss.schnitte`."""

    kontakt: float = 0.0
    """Der Druck, der von Stück zu Stück geht, als Betrag."""


@dataclass(frozen=True)
class Stoss:
    """Ein Stoss mit Laschen an beiden Flanschen und am Steg."""

    z: float
    """Zwischen den Achsen der Flansche."""

    kappa_M: float
    """Welcher Teil des Moments durch den Steg geht."""

    kappa_N: float
    """Welcher der Normalkraft."""

    e_S: float
    """Von der Mitte des Stosses zum Schwerpunkt der Schrauben einer Seite des Stegs."""

    gruppen: Tuple[Schraubengruppe, ...]
    """Am gezogenen Flansch, am gedrückten und am Steg."""

    schnitte: Tuple[Blechschnitt, ...]
    flansch: Flansch
    laschen: Tuple[Druckblech, ...]
    kontakt: bool = False
    """Ob der Druck durch die Fuge geht, statt durch die Laschen."""

    A: float = 0.0
    """Die Fläche des Profils, auf der es dann aufliegt."""

    e_f: float = 0.0
    """Von der Mitte des Stosses zum Schwerpunkt der Schrauben einer Seite des Flanschs."""

    def im_flansch(self, N: float, M: float) -> float:
        """Der Zug im gezogenen Flansch; mit ``-N`` der Druck im gedrückten."""
        return (1.0 - self.kappa_M) * abs(M) / self.z + (1.0 - self.kappa_N) * N / 2.0

    def wirkung(self, N: float, V: float, M: float) -> Stosskraefte:
        durch_kontakt = -N if self.kontakt and N < 0.0 else 0.0
        if durch_kontakt:
            N, V = 0.0, max(abs(V), QUER_ANTEIL * durch_kontakt)
        # Quer zum Steg halten die Laschen an den Flanschen, je zur Hälfte.
        quer = QUER_ANTEIL * durch_kontakt / 2.0
        zug, druck = max(self.im_flansch(N, M), 0.0), max(self.im_flansch(-N, M), 0.0)
        mitte = Schnittkraefte(self.kappa_N * N, V, self.kappa_M * abs(M))
        steg = mitte._replace(M=mitte.M + abs(V) * self.e_S)
        aussen = max(self.im_flansch(N, abs(M) + abs(V) * self.flansch.x_a), 0.0)
        # Beide Flansche haben dieselben Schrauben: der gedrückte zählt nur, wo er mehr bekommt.
        am_zug = Schnittkraefte(zug, quer, quer * self.e_f) if zug else NICHTS
        am_druck = (Schnittkraefte(-druck, quer, quer * self.e_f)
                    if druck > zug * (1.0 + 1e-9) or quer and not zug else NICHTS)
        am_flansch = Schnittkraefte(max(zug, druck) / self.lagen, quer / self.lagen, 0.0) if quer else NICHTS
        return Stosskraefte(N, V, M, zug, druck, aussen, mitte, steg, (am_zug, am_druck, steg),
                            (mitte, am_flansch)[:len(self.schnitte)], durch_kontakt)

    @property
    def lagen(self) -> int:
        """Auf wie viele Lagen Laschen sich die Kraft eines Flanschs verteilt."""
        return self.laschen[0].n
