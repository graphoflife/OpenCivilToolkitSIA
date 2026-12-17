"""
opencivil/geotechnik/verhalten.py -- wie ein Boden traegt.

VERANTWORTUNG:
Die eine Wahl, die Pfahl, Grundbruch und Boeschung teilen (:class:`Verhalten`):
drainiert mit wirksamen Spannungen, Reibungswinkel phi'_k und Kohaesion
c'_k; undrainiert mit totalen Spannungen und der undrainierten
Scherfestigkeit s_u,k. Alle zeigen sie als denselben Schalter (Benutzer,
2026-11-19); bis dahin hiess im Grundbruch phi = 0 undrainiert.

Dazu, welche Felder ein Boden je Verhalten liest (:attr:`Verhalten.festigkeiten`),
und was ihm fehlt, damit er traegt (:func:`fehlende_festigkeit`) -- bis
2026-12-11 stand beides je App da, im Pfahl, im Grundbruch, in der Boeschung
und in der Zeichnung des Pfahls.

ZEICHEN:
Wie SIA 267:2013, 1.2.1: phi'_k und c'_k, die charakteristischen Werte des
effektiven Reibungswinkels und der effektiven Kohaesion. Die undrainierte
Scherfestigkeit heisst dort c_u; hier s_u,k, wie im Buch, nach dem
Grundbruch und Pfahl rechnen. Bis 2026-12-11 schrieb der Grundbruch phi_k
und c_k ohne Strich.
"""

from __future__ import annotations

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
        """Die Felder, mit denen ein Boden so traegt -- in der Folge von Maske und Herleitung."""
        return {Verhalten.DRAINIERT: ("phi_k", "c_k"), Verhalten.UNDRAINIERT: ("s_u",)}[self]


class MitFestigkeit(Protocol):
    """Was :func:`fehlende_festigkeit` liest: ein Eintrag oder der Boden einer Boeschung."""

    verhalten: Verhalten
    phi_k: float
    c_k: float
    s_u: float


def fehlende_festigkeit(boden: MitFestigkeit, *, kohaesion_genuegt: bool = False) -> Optional[str]:
    """
    Was einem Boden fehlt, damit er traegt, als Satz ohne Punkt -- None,
    wenn ihm nichts fehlt. Drainiert braucht er Reibung; eine Boeschung
    haelt auch mit Kohaesion allein (``kohaesion_genuegt``), Grundbruch und
    Pfahl rechnen ohne Reibung undrainiert. Undrainiert braucht er s_u,k.
    """
    if boden.verhalten is Verhalten.UNDRAINIERT:
        return None if boden.s_u > 0.0 else T("undrainiert braucht s_u,k über null")
    if boden.phi_k > 0.0 or (kohaesion_genuegt and boden.c_k > 0.0):
        return None
    if kohaesion_genuegt:
        return T("drainiert braucht φ'_k oder c'_k über null")
    return T("drainiert braucht φ'_k über null; ohne Reibung undrainiert rechnen, mit s_u,k")
