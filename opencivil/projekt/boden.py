"""
opencivil/projekt/boden.py -- womit ein Boden traegt, wie die Oberflaeche ihn beschreibt.

VERANTWORTUNG:
Die Festigkeit eines Bodens als Felder eines Eintrags (:class:`Festigkeitswerte`):
das Verhalten und je nachdem phi'_k und c'_k oder s_u,k -- geerbt von der
Schicht eines Pfahls, vom Boden unter einem Fundament und vom Boden einer
Boeschung. Bis 2026-12-11 standen die vier Felder dreimal da, mit drei
Beschriftungen: «φ'_k», «φ_k» und «Reibungswinkel φ'_k», «c'_k» und
«Kohäsion c». Die Raumlast bleibt bei jeder App: ihre Vorgabe und was sie
unter dem Wasser bedeutet, sind verschieden.
"""

from __future__ import annotations

from dataclasses import dataclass

from opencivil.core.einheiten import GRAD, KPA
from opencivil.core.sprache import T
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.felder import bereich


@dataclass(kw_only=True)
class Festigkeitswerte(Beschreibung):
    """
    Womit der Boden traegt (:class:`~opencivil.geotechnik.verhalten.Verhalten`):
    drainiert mit phi'_k und c'_k, undrainiert mit s_u,k -- die Felder des
    anderen Verhaltens stehen da und gehen nicht ein. Was einem Boden
    fehlt, damit er traegt, sagt
    :func:`~opencivil.geotechnik.verhalten.fehlende_festigkeit`. Nur mit
    Namen anzugeben: sonst kaemen sie den Feldern der Erben in die Quere.
    """

    verhalten: Verhalten = Verhalten.DRAINIERT
    phi_k: float = bereich(30.0, heisst=T("Reibungswinkel φ'_k"), einheit=GRAD, ab=0.0, unter=90.0,
                           zeichen="φ'_k")
    """Der effektive Reibungswinkel, charakteristisch, in Grad -- drainiert."""

    c_k: float = bereich(0.0, heisst=T("Kohäsion c'_k"), einheit=KPA, ab=0.0, zeichen="c'_k")
    """Die effektive Kohaesion, charakteristisch, in kPa -- drainiert."""

    s_u: float = bereich(50.0, heisst=T("Scherfestigkeit s_u,k"), einheit=KPA, ab=0.0,
                         zeichen="s_u,k")
    """Die undrainierte Scherfestigkeit, charakteristisch, in kPa -- undrainiert."""
