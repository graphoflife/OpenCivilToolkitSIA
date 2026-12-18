"""
opencivil/geotechnik/profil.py -- ein Bodenprofil als Zahlen: Schichten, Raumlasten, Wasser.

VERANTWORTUNG:
Die Schichten eines Baugrunds untereinander, vom Terrain an
(:class:`Profil`): ihre Grenzen, ihre Raumlasten über und unter dem
Grundwasser, und daraus die Spannungen in jeder Tiefe -- dazu die Stücke,
in die ein Pfahl oder eine Wand die Schichten am Grundwasserspiegel teilt
(:class:`Stueck`). Der Pfahl rechnet damit seine Mantelreibung, seinen
Fuss und seinen Erdwiderstand quer; die Dübel einer Böschung ihren
Erdwiderstand. Bis 2026-12-18 stand es beim Pfahl
(:mod:`opencivil.pfahl.boden`), mit einer Raumlast je Schicht über und
unter dem Wasser.

TIEFEN UND WASSER:
z zählt ab Oberkante Terrain nach unten, in m; die Schichten liegen vom
Terrain an untereinander. Über dem Grundwasserspiegel t_w wiegt eine
Schicht feucht, γ, darunter gesättigt, γ_g (wie die Böschung und das Buch,
Lang, Huder, Amann, Puzrin, Bodenmechanik und Grundbau, 8. Aufl. 2007,
S. 111). Dort steht das Porenwasser unter u = γ_w · (z − t_w), und es zählt
die wirksame Spannung σ'_v = σ_v − u: unter dem Wasser also γ_g − γ_w.

DIE STÜCKE DES MANTELS:
Je Schicht der Teil des Pfahls, der in ihr steckt, am Grundwasserspiegel
noch einmal geteilt: innerhalb eines Stücks ändert sich σ'_v linear, der Wert
in seiner Mitte ist also sein Mittel, und die Summe über die Stücke das
Integral der Mantelreibung. Das Buch rechnet mit der Spannung auf halber
Einbindetiefe (Kap. 12.5) -- dasselbe, solange kein Wasserspiegel das Stück
teilt.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple

from opencivil.core.sprache import T


@dataclass(frozen=True)
class Stueck:
    """Ein Stück des Mantels in einer Schicht, auf einer Seite des Wassers -- z in m."""

    schicht: int
    """Die Schicht, in der es liegt: ihr Platz in der Liste, ab null."""

    z_o: float
    z_u: float

    @property
    def h(self) -> float:
        return self.z_u - self.z_o

    @property
    def mitte(self) -> float:
        return 0.5 * (self.z_o + self.z_u)


def grenzen(dicken: Sequence[float]) -> List[Tuple[float, float]]:
    """
    Ober- und Unterkante jeder Schicht, die Schichten untereinander ab null
    -- in der Einheit der Dicken. Für das Profil und die Bettung; bis
    2026-12-11 zählte jedes selbst.
    """
    heraus: List[Tuple[float, float]] = []
    oben = 0.0
    for d in dicken:
        heraus.append((oben, oben + d))
        oben += d
    return heraus


class Profil:
    """
    Die Schichten als Zahlen: ihre Grenzen, ihre Raumlasten über dem Wasser
    (``raumlasten``) und darunter (``gesaettigt``, ohne Angabe dieselben) und
    das Wasser, in SI-Basis -- woraus die Spannungen in jeder Tiefe folgen.
    """

    def __init__(self, dicken: Sequence[float], raumlasten: Sequence[float], t_w: float,
                 gamma_w: float, gesaettigt: Optional[Sequence[float]] = None) -> None:
        self.grenzen = grenzen(dicken)
        self.raumlasten = tuple(raumlasten)
        self.gesaettigt = self.raumlasten if gesaettigt is None else tuple(gesaettigt)
        self.t_w = t_w
        self.gamma_w = gamma_w

    @property
    def tiefe(self) -> float:
        """Wie tief die unterste Schicht reicht."""
        return self.grenzen[-1][1] if self.grenzen else 0.0

    def schicht_bei(self, z: float) -> int:
        """
        Die Schicht, in der die Tiefe z liegt -- an einer Grenze die untere:
        ein Fuss auf der Grenze steht auf ihr.
        """
        for i, (_, unten) in enumerate(self.grenzen):
            if z < unten:
                return i
        raise ValueError(T("z = {z:g} m liegt unter der untersten Schicht.", z=z))

    def sigma_v(self, z: float) -> float:
        """
        Die totale Spannung aus dem Gewicht des Bodens darüber: jede Schicht
        mit γ, und unter dem Wasser um γ_g − γ schwerer. So geschrieben, damit
        mit γ_g = γ dieselbe Zahl herauskommt wie bis 2026-12-18, Bit für
        Bit -- der Zuschlag ist dann genau null.
        """
        summe = 0.0
        for (oben, unten), gamma in zip(self.grenzen, self.raumlasten):
            if z <= oben:
                break
            summe += gamma * (min(z, unten) - oben)
        for (oben, unten), gamma, gamma_g in zip(self.grenzen, self.raumlasten, self.gesaettigt):
            von, bis = max(oben, self.t_w), min(z, unten)
            if bis > von:
                summe += (gamma_g - gamma) * (bis - von)
        return summe

    def u(self, z: float) -> float:
        """Der Porenwasserdruck unter dem Grundwasserspiegel."""
        return self.gamma_w * max(0.0, z - self.t_w)

    def sigma_v_wirksam(self, z: float) -> float:
        return self.sigma_v(z) - self.u(z)

    def stuecke(self, oben: float, unten: float) -> List[Stueck]:
        """Der Mantel von ``oben`` bis ``unten`` in Stücken, je Schicht und Seite des Wassers."""
        stuecke = []
        for i, (z_o, z_u) in enumerate(self.grenzen):
            a, b = max(z_o, oben), min(z_u, unten)
            if b <= a:
                continue
            if a < self.t_w < b:
                stuecke += [Stueck(i, a, self.t_w), Stueck(i, self.t_w, b)]
            else:
                stuecke.append(Stueck(i, a, b))
        return stuecke
