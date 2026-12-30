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
- das Erdbeben, wo es verlangt ist: ein Lastfall mehr, mit der Ersatzkraft
  k_h und den veränderlichen Lasten ψ_2-fach statt γ_Q-fach, und wo es
  veränderliche gibt, auch er ohne sie
  (:mod:`~opencivil.boeschung.erdbeben`). Das kleinste F aller Lastfälle
  zählt: im Erdbeben gelten dieselben Partialfaktoren und dasselbe γ_R
  (SIA 267:2013, 7.5.3.1);
- Wände und Anker: was sie halten, ΔR_d (:mod:`~opencivil.boeschung.halt`),
  zieht sich vom Treiben ab: F = Σ R_i / (E − ΔR_d).
"""

from __future__ import annotations

from dataclasses import replace
from typing import Optional, Sequence, Tuple, Union

from opencivil.boeschung.erdbeben import Ersatzkraft
from opencivil.boeschung.halt import Halt
from opencivil.boeschung.lamellen import Gleitflaeche, Gleitkoerper, gleitkoerper
from opencivil.boeschung.modell import Boeschung
from opencivil.boeschung.verfahren import Lamellenverfahren, Sicherheit, Teilfaktoren, sicherheit, zahl
from opencivil.core.einheiten import kleinstes
from opencivil.core.sprache import T, verbunden


def lastfaelle(faktoren: Teilfaktoren, ersatzkraft: Optional[Ersatzkraft],
               veraenderliche: bool) -> Tuple[Teilfaktoren, ...]:
    """
    Die Lastfälle: mit den veränderlichen Lasten -- und, wo es welche gibt
    (``veraenderliche``), ohne sie --, mit Erdbeben (``ersatzkraft``) ebenso
    im Erdbeben, die veränderlichen dort ψ_2-fach.
    """
    situationen = [faktoren]
    if ersatzkraft is not None:
        situationen.append(replace(faktoren, gamma_Q=ersatzkraft.psi_2, k_h=ersatzkraft.k_h))
    return tuple(f for s in situationen
                 for f in ((s, replace(s, gamma_Q=0.0)) if veraenderliche and s.gamma_Q > 0.0 else (s,)))


def lastfallname(f: Teilfaktoren, faelle: Sequence[Teilfaktoren], veraenderliche: bool) -> str:
    """
    Der Lastfall ``f`` unter ``faelle`` in Worten: «im Erdbeben, mit den
    veränderlichen Lasten ψ_2-fach» -- leer, wo es nur einen gibt. Die
    Zahlen der Faktoren stehen bei den Vorgaben.
    """
    teile = []
    if any(g.erdbeben for g in faelle):
        teile.append(T("im Erdbeben") if f.erdbeben else T("ohne Erdbeben"))
    if veraenderliche:
        teile.append(T("ohne die veränderlichen Lasten") if f.gamma_Q == 0.0 else
                     T("mit den veränderlichen Lasten {faktor}-fach",
                       faktor="ψ_2" if f.erdbeben else "γ_Q"))
    return verbunden(teile, ", ")


class Rechner:
    """Siehe Dateikopf."""

    def __init__(self, b: Boeschung, gamma_w: float, faktoren: Teilfaktoren,
                 ersatzkraft: Optional[Ersatzkraft] = None) -> None:
        """
        ``faktoren``: die Partialfaktoren des Bodens und γ_Q, mit denen der
        Nachweis rechnet; ``ersatzkraft`` die des Erdbebens -- None ohne.
        """
        self.b, self.gamma_w, self.faktoren = b, gamma_w, faktoren
        self.faelle = lastfaelle(faktoren, ersatzkraft, b.mit_veraenderlichen)
        """Die Lastfälle -- siehe :func:`lastfaelle`."""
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
        return kleinstes(self.lastfaelle(k, verfahren, halt), lambda s: s.F)

    def lastfall(self, f: Teilfaktoren) -> str:
        """Der Lastfall ``f`` in Worten, wie es ihn hier gibt -- siehe :func:`lastfallname`."""
        return lastfallname(f, self.faelle, self.b.mit_veraenderlichen)

    @staticmethod
    def charakteristisch(k: Gleitkoerper, s: Sicherheit) -> Sicherheit:
        """
        Wie ``s``, aber mit den charakteristischen Werten, im selben Lastfall
        -- siehe :meth:`~opencivil.boeschung.verfahren.Teilfaktoren.charakteristisch`.
        """
        return sicherheit(k, s.verfahren, s.faktoren.charakteristisch(), s.halt)

    @staticmethod
    def anders(k: Gleitkoerper, s: Sicherheit, verfahren: Lamellenverfahren) -> Sicherheit:
        """Wie ``s``, aber nach ``verfahren`` -- zum Vergleich, im selben Lastfall."""
        return sicherheit(k, verfahren, s.faktoren, s.halt)
