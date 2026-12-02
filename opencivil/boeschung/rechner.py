"""
opencivil/boeschung/rechner.py -- womit jeder Gleitkörper einer Böschung gerechnet wird.

VERANTWORTUNG:
Der :class:`Rechner` einer Böschung schneidet eine Gleitfläche zum
Gleitkörper (:func:`~opencivil.boeschung.lamellen.gleitkoerper`) und rechnet,
wie sicher er ist (:mod:`~opencivil.boeschung.verfahren`) -- mit allem, was
dazu gehört, an einer Stelle geregelt, für den Gleitkörper von Hand wie für
jeden der Suche:

- das Wasser, mit seiner Raumlast γ_w;
- die Lasten auf dem Gelände: die ständigen 1.0-fach wie das Gewicht des
  Bodens, die veränderlichen γ_Q-fach (SIA 260:2013, 4.4.3.4, Tabelle 1,
  Typ 3; :data:`~opencivil.boeschung.verfahren.REFERENZ_GAMMA_Q`). Ist ein
  Gleitkörper ohne die veränderlichen ungünstiger -- sie liegen etwa auf
  seinem Fuss --, gilt das: ein zweiter Lastfall ohne sie
  (:attr:`Rechner.faelle`), und das kleinere F zählt. Die veränderlichen
  zählen alle zusammen oder keine -- nach Vorgabe, nicht nachgeschlagen;
- Wände und Anker: was sie halten, ΔR_d (:mod:`~opencivil.boeschung.halt`),
  zieht sich vom Treiben ab: F = Σ R_i / (E − ΔR_d).
"""

from __future__ import annotations

from dataclasses import replace
from typing import Optional, Tuple, Union

from opencivil.boeschung.halt import Halt
from opencivil.boeschung.lamellen import Gleitflaeche, Gleitkoerper, gleitkoerper
from opencivil.boeschung.modell import Boeschung
from opencivil.boeschung.verfahren import (
    CHARAKTERISTISCH, Lamellenverfahren, Sicherheit, Teilfaktoren, sicherheit, zahl,
)


class Rechner:
    """Siehe Dateikopf."""

    def __init__(self, b: Boeschung, gamma_w: float, faktoren: Teilfaktoren) -> None:
        """``faktoren``: die Partialfaktoren des Bodens und γ_Q, mit denen der Nachweis rechnet."""
        self.b, self.gamma_w, self.faktoren = b, gamma_w, faktoren
        self.faelle: Tuple[Teilfaktoren, ...] = (
            (faktoren, replace(faktoren, gamma_Q=0.0)) if b.mit_veraenderlichen else (faktoren,))
        """Die Lastfälle: mit den veränderlichen Lasten -- und, wo es welche gibt, ohne sie."""
        self.halt = Halt(b, gamma_w)

    def koerper(self, flaeche: Gleitflaeche) -> Union[Gleitkoerper, str]:
        """Der Gleitkörper der Gleitfläche -- oder, warum es keinen gibt, als Satzteil."""
        return gleitkoerper(self.b, flaeche, self.gamma_w)

    def zahl(self, k: Gleitkoerper, verfahren: Lamellenverfahren) -> float:
        """Nur F im ungünstigeren Lastfall, wie die Suche es braucht."""
        halt = self.halt.summe(k)
        return min(zahl(k, verfahren, f, halt) for f in self.faelle)

    def lastfaelle(self, k: Gleitkoerper, verfahren: Lamellenverfahren,
                   halt: Optional[float] = None) -> Tuple[Sicherheit, ...]:
        """
        Wie sicher ``k`` ist, je Lastfall (:attr:`faelle`) -- mit ``halt``,
        was Wände und Anker halten, wo es schon gerechnet ist.
        """
        halt = self.halt.summe(k) if halt is None else halt
        return tuple(sicherheit(k, verfahren, f, halt) for f in self.faelle)

    def sicherheit(self, k: Gleitkoerper, verfahren: Lamellenverfahren,
                   halt: Optional[float] = None) -> Sicherheit:
        """Wie sicher ``k`` ist, im ungünstigeren Lastfall -- siehe :meth:`lastfaelle`."""
        return min(self.lastfaelle(k, verfahren, halt), key=lambda s: s.F)

    @staticmethod
    def charakteristisch(k: Gleitkoerper, s: Sicherheit) -> Sicherheit:
        """Wie ``s``, aber mit den charakteristischen Werten der Festigkeit und der Lasten -- im selben Lastfall."""
        f = replace(CHARAKTERISTISCH, gamma_Q=1.0 if s.faktoren.gamma_Q > 0.0 else 0.0)
        return sicherheit(k, s.verfahren, f, s.halt)

    @staticmethod
    def anders(k: Gleitkoerper, s: Sicherheit, verfahren: Lamellenverfahren) -> Sicherheit:
        """Wie ``s``, aber nach ``verfahren`` -- zum Vergleich, im selben Lastfall."""
        return sicherheit(k, verfahren, s.faktoren, s.halt)
