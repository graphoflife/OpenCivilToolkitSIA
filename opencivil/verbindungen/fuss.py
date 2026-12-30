"""
opencivil/verbindungen/fuss.py -- woraus der Fuss einer Stahlstütze auf Beton für seine Nachweise besteht.

VERANTWORTUNG:
Die Fläche, die unter der Fussplatte wirklich drückt (:class:`Aufstand`), und
die Knagge darunter (:class:`Knagge`), je mit dem, was ein Nachweis
(:mod:`.nachweise_fuss`) davon liest.

DIE WIRKSAME FLÄCHE (nach Vorgabe, nicht nachgeschlagen):
Eine Platte ist nicht starr: neben Flansch und Steg biegt sie sich weg. Sie
drückt nur so weit, wie sie als Kragarm elastisch hält,
``f · c²/2 = t²/6 · f_yd``, also ``c = t · √(f_yd/(3 f))``
(:func:`ueberstand`). Wirksam sind Flansche und Steg, ringsum um c breiter,
aber nie über die Platte hinaus und nie doppelt. SIA 263 nennt für
Fussplatten keine Regel. Dieselbe Überlegung gilt am Flansch der Knagge.

NEBEN DER MITTE:
Eine Knagge gibt V tiefer ab, als es ankommt; das Moment daraus nimmt N auf,
indem es um e = M/N neben die Mitte rückt. Dann drückt nur der Teil der
wirksamen Fläche, dessen Schwerpunkt dort liegt: am anderen Rand fällt ein
Streifen weg (:meth:`Aufstand.ohne_pressung`). Das ist ein Zustand im
Gleichgewicht, ohne Anker.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import NamedTuple, Optional

from opencivil.stahlprofile.tabelle import Profil


def ueberstand(t: float, f_yd: float, f: float) -> float:
    """Wie weit ein Blech der Dicke ``t`` neben seiner Stütze die Pressung ``f`` elastisch hält."""
    return t * math.sqrt(f_yd / (3.0 * f))


class Streifen(NamedTuple):
    """Der Streifen am Rand, der nicht drückt."""

    breite: float
    """Wie lang der Rand ist, an dem er liegt."""

    hoehe: float
    """Wie weit die wirksame Fläche in der Richtung des Moments reicht."""

    delta: float


@dataclass(frozen=True)
class Aufstand:
    """Die wirksame Fläche eines I-Profils: zwei Flanschstreifen, dazwischen der Stegstreifen."""

    b_f: float
    """Länge eines Flanschstreifens."""

    d_f: float
    """Seine Tiefe, in der Richtung des Stegs."""

    b_s: float
    """Breite des Stegstreifens."""

    l_s: float
    """Seine Länge zwischen den Flanschstreifen."""

    @property
    def A(self) -> float:
        return 2.0 * self.b_f * self.d_f + self.b_s * self.l_s

    def ohne_pressung(self, e: float, laengs: bool) -> Optional[Streifen]:
        """
        Der Streifen, ohne den der Schwerpunkt um ``e`` neben der Mitte liegt,
        ``laengs`` des Stegs oder quer dazu -- ``None``, wo er breiter wäre
        als der Flanschstreifen: das hielten nur noch Anker.
        """
        laenge = 2.0 * self.d_f + self.l_s
        voll = self.l_s <= 0.0 or self.b_s >= self.b_f
        if laengs:
            breite, hoehe, bis = self.b_f, laenge, laenge if voll else self.d_f
        else:
            breite, hoehe = laenge if voll else 2.0 * self.d_f, self.b_f
            bis = self.b_f if voll else (self.b_f - self.b_s) / 2.0
        s = hoehe / 2.0 + e
        unter_der_wurzel = s * s - 2.0 * e * self.A / breite
        if unter_der_wurzel < 0.0:
            return None
        delta = s - math.sqrt(unter_der_wurzel)
        return Streifen(breite, hoehe, delta) if delta < bis - 1e-9 else None


@dataclass(frozen=True)
class Naht:
    """Eine Kehlnaht rings um ein I-Profil."""

    profil: Profil

    def mm(self, mass: str) -> float:
        return self.profil.masse[mass] * 1e-3

    @property
    def umfang(self) -> float:
        return (4.0 * self.mm("b") + 2.0 * self.mm("h") - 2.0 * self.mm("t_w")
                - (8.0 - 2.0 * math.pi) * self.mm("r"))

    @property
    def am_steg(self) -> float:
        """Beidseits des Stegs, wo er gerade ist."""
        return 2.0 * (self.mm("h") - 2.0 * self.mm("t_f") - 2.0 * self.mm("r"))

    @property
    def am_flansch(self) -> float:
        """An einem Flansch, aussen und innen."""
        return 2.0 * self.mm("b") - self.mm("t_w") - 2.0 * self.mm("r")


@dataclass(frozen=True)
class Knagge:
    """Ein Stück I-Profil unter der Fussplatte, sein Steg in der Richtung von V."""

    profil: Profil
    h_n: float
    """Wie tief sie im Beton steckt -- der Mörtel darüber zählt nicht."""

    z: float
    """Von der Unterkante der Fussplatte zur Mitte der Pressung."""

    b_eff: float
    """Wie breit ihr Flansch drückt."""

    f: float
    """Was Beton und Verguss vor ihr tragen."""


@dataclass(frozen=True)
class Fuss:
    """Die Bausteine eines Stützenfusses -- ohne Knagge hält die Reibung V."""

    aufstand: Aufstand
    f: float
    """Was Mörtel und Beton unter der Platte tragen."""

    laengs: bool
    """Ob V längs des Stegs wirkt -- sonst längs der Flansche."""

    kontakt: bool
    """Ob der Druck über Kontakt in die Platte geht, nicht über die Naht."""

    naht: Naht
    knagge: Optional[Knagge] = None

    def traegt(self, A: float) -> float:
        """Was die Fläche ``A`` der Platte auf den Mörtel bringt."""
        return A * self.f

    @property
    def l_V(self) -> float:
        """Die Länge der Naht an der Stütze, die in der Richtung von V liegt."""
        return self.naht.am_steg if self.laengs else 2.0 * self.naht.am_flansch


class Fusswirkung(NamedTuple):
    """Was eine Kombination an der Unterkante der Fussplatte bewirkt, N als Zug positiv."""

    N: float
    V: float
    M: float
    """Aus der Knagge, V · z -- null, wo die Reibung V hält."""
