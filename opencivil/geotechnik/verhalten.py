"""
opencivil/geotechnik/verhalten.py -- wie ein Boden traegt.

VERANTWORTUNG:
Die eine Wahl, die Pfahl, Grundbruch und Boeschung teilen (:class:`Verhalten`):
drainiert mit wirksamen Spannungen, Reibungswinkel phi'_k und Kohaesion
c'_k; undrainiert mit totalen Spannungen und der undrainierten
Scherfestigkeit s_u,k. Alle zeigen sie als denselben Schalter (Benutzer,
2026-11-19); bis dahin hiess im Grundbruch phi = 0 undrainiert.

Dazu, welche Kennwerte eines Bodens je Verhalten gelten
(:attr:`Verhalten.festigkeiten`), und was ihm fehlt, damit er traegt
(:func:`fehlende_festigkeit`) -- bis 2026-12-11 stand beides je App da, im
Pfahl, im Grundbruch, in der Boeschung und in der Zeichnung des Pfahls. Der
Boden selbst ist seit 2026-12-18 ein Material (:mod:`opencivil.material.boden`);
das Verhalten bleibt eine Wahl des Eintrags.

ZEICHEN:
Wie SIA 267:2013, 1.2.1: phi'_k und c'_k, die charakteristischen Werte des
effektiven Reibungswinkels und der effektiven Kohaesion. Die undrainierte
Scherfestigkeit heisst dort c_u; hier s_u,k, wie im Buch, nach dem
Grundbruch und Pfahl rechnen. Bis 2026-12-11 schrieb der Grundbruch phi_k
und c_k ohne Strich.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Protocol, Tuple

from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl


class Verhalten(Wahl):
    """Womit ein Boden traegt: drainiert mit Reibung und Kohaesion, undrainiert mit s_u."""

    DRAINIERT = "drainiert"
    UNDRAINIERT = "undrainiert"

    @property
    def beschriftung(self) -> str:
        return {Verhalten.DRAINIERT: T("drainiert"), Verhalten.UNDRAINIERT: T("undrainiert")}[self]

    @property
    def erklaerung(self) -> str:
        return {Verhalten.DRAINIERT: T("Wirksame Spannungen, mit dem Reibungswinkel φ'_k und der "
                                       "Kohäsion c'_k"),
                Verhalten.UNDRAINIERT: T("Totale Spannungen, mit der undrainierten "
                                         "Scherfestigkeit s_u,k")}[self]

    @property
    def festigkeiten(self) -> Tuple[str, ...]:
        """Die Kennwerte, mit denen ein Boden so traegt -- in der Folge der Herleitung."""
        return {Verhalten.DRAINIERT: ("phi_k", "c_k"), Verhalten.UNDRAINIERT: ("s_u",)}[self]


class MitFestigkeit(Protocol):
    """
    Was :func:`fehlende_festigkeit` liest: der Boden einer Boeschung oder die
    Zahlen eines Bodens, wie ein Aufbau sie hat (:class:`Festigkeit`).
    """

    verhalten: Verhalten
    phi_k: float
    c_k: float
    s_u: float


@dataclass(frozen=True)
class Festigkeit:
    """Womit ein Boden mit einem Verhalten traegt, als Zahlen -- Winkel in Grad, sonst in kPa."""

    verhalten: Verhalten
    phi_k: float
    c_k: float
    s_u: float


def fehlende_festigkeit(boden: MitFestigkeit, name: str, *,
                        kohaesion_genuegt: bool = False) -> Optional[str]:
    """
    Was dem Boden ``name`` fehlt, damit er mit seinem Verhalten traegt, als
    Satz ohne Punkt -- None, wenn ihm nichts fehlt. Drainiert braucht er
    Reibung; eine Boeschung haelt auch mit Kohaesion allein
    (``kohaesion_genuegt``), Grundbruch und Pfahl rechnen ohne Reibung
    undrainiert. Undrainiert braucht er s_u,k. Seit 2026-12-18 sind die
    Zahlen die eines Bodens, eines Materials: der Satz nennt ihn, denn
    aendern muss man ihn dort -- oder das Verhalten.
    """
    if boden.verhalten is Verhalten.UNDRAINIERT:
        return None if boden.s_u > 0.0 else T(
            "der Boden «{name}» hat keine undrainierte Scherfestigkeit s_u,k", name=name)
    if boden.phi_k > 0.0 or (kohaesion_genuegt and boden.c_k > 0.0):
        return None
    if kohaesion_genuegt:
        return T("der Boden «{name}» hat weder Reibungswinkel φ'_k noch Kohäsion c'_k", name=name)
    return T("der Boden «{name}» hat keinen Reibungswinkel φ'_k; ohne Reibung undrainiert "
             "rechnen, mit s_u,k", name=name)
