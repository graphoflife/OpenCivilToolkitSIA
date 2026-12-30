"""
opencivil/verbindungen/legende.py -- was die Sätze unter dem Bild einer Verbindung teilen.

VERANTWORTUNG:
Jede Art sagt selbst, was unter ihrem Bild steht
(:meth:`~opencivil.verbindungen.bauteil.Verbindung.legende`). Hier steht, was
mehrere dazu brauchen: in welcher Kombination am meisten wirkt
(:func:`massgebende`), und was dort die Schraube oder der Stift mit der
grössten Kraft bekommt (:func:`am_meisten`).
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Callable, Dict, Optional, Tuple

from opencivil.core.einheiten import KN, KNM, groesstes
from opencivil.core.latex import zahlformel
from opencivil.verbindungen.gruppe import Schnittkraefte

if TYPE_CHECKING:
    from opencivil.verbindungen.bauteil import Verbindung, Verbindungsbefund


def massgebende(verbindung: "Verbindung", b: "Verbindungsbefund",
                mass: Callable[[Any], float]) -> Optional[Tuple[str, Any]]:
    """
    Der Name der Kombination, deren Wirkung das grösste ``mass`` hat, und diese
    Wirkung -- ``None``, wo keine gerechnet ist.
    """
    if not b.wirkungen:
        return None
    return groesstes(((k.name, b.wirkungen[k.kennung]) for k in verbindung.kombinationen),
                     lambda stelle: mass(stelle[1]), default=None)


def am_meisten(verbindung: "Verbindung", b: "Verbindungsbefund",
               wirkt: Callable[[Any], Schnittkraefte]) -> Dict[str, Any]:
    """In welcher Kombination eine Schraube oder ein Stift am meisten bekommt, und wie viel -- leer ohne eine."""
    bild = b.bausteine.bild
    groesste = massgebende(verbindung, b, lambda w: bild.groesste(wirkt(w)).F)
    if groesste is None:
        return {}
    name, s = groesste[0], wirkt(groesste[1])
    return {"name": name, "F": zahlformel("F_{Ed}", bild.groesste(s).F, KN, 1),
            "M": zahlformel("M_{Ed}", abs(s.M), KNM, 2)}
