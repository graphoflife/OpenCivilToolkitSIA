"""
opencivil/projekt/artteil.py -- was die Masse jeder Art einer Verbindung gemeinsam haben.

VERANTWORTUNG:
:class:`Artteil`: ein Teil des Eintrags einer Verbindung
(:mod:`opencivil.projekt.verbindung`) unter dem Namen ihrer Art. Er sagt, wo
ihre Vorgaben stehen, welche Wahlen der Kern bekommt und was nur für sie gilt.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Dict, Iterator, Tuple

from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.meldung import ProjektFehler

if TYPE_CHECKING:
    from opencivil.projekt.verbindung import VerbindungEintrag


class Artteil(Beschreibung):
    """Die Masse einer Art, mit ihren Schrauben oder Stabdübeln in einem Teil davon."""

    def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]:
        """Die Teile, deren Felder die Vorgaben der Art sind."""
        raise NotImplementedError

    def wahlen(self, eintrag: "VerbindungEintrag") -> Dict[str, Any]:
        """Die Wahlen der Art, wie der Kern sie nimmt."""
        raise NotImplementedError

    def regeln_der_art(self, eintrag: "VerbindungEintrag", wo: str) -> Iterator[ProjektFehler]:
        """Was am ganzen Eintrag nur für diese Art gilt -- ohne eigene Regel nichts."""
        return iter(())

    def laengs_des_stegs(self) -> bool:
        """Ob ihr V längs des Stegs wirkt -- sonst längs der Flansche."""
        return True

    def profil_des_stabs(self, eintrag: "VerbindungEintrag") -> str:
        """Das Stahlprofil des angeschlossenen Bauteils -- leer, wo es keines ist."""
        return ""
