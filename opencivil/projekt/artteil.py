"""
opencivil/projekt/artteil.py -- was die Masse jeder Art einer Verbindung gemeinsam haben.

VERANTWORTUNG:
:class:`Artteil`: ein Teil des Eintrags einer Verbindung
(:mod:`opencivil.projekt.verbindung`) unter dem Namen ihrer Art. Er sagt, wo
ihre Vorgaben stehen, welche Wahlen der Kern bekommt und was nur für sie gilt. Dazu die Regel,
die mehrere Arten teilen: ein Profil braucht einen Steg (:func:`nur_i_profile`).
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Dict, Iterable, Iterator, List, Tuple

from opencivil.core.sprache import T, ohne_punkt
from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.meldung import ProjektFehler
from opencivil.stahlprofile.formen import I_PROFIL, Bauart
from opencivil.stahlprofile.tabelle import profil

if TYPE_CHECKING:
    from opencivil.projekt.verbindung import VerbindungEintrag

#: Woran man ein Rohr erkennt.
ROHRE = (Bauart.KASTEN, Bauart.RUNDROHR)


def nur_i_profile(namen: Iterable[str], wo: str) -> Iterator[ProjektFehler]:
    """Jedes Profil gibt es, und es hat einen Steg zwischen zwei Flanschen."""
    for name in namen:
        try:
            form = profil(name).form
        except KeyError as grund:
            yield ProjektFehler(ohne_punkt(grund.args[0]), wo=wo, falsch=True)
            continue
        if form is not I_PROFIL:
            yield ProjektFehler(T("{profil} ist kein I-Profil – dieser Anschluss braucht einen "
                                  "Steg zwischen zwei Flanschen", profil=name), wo=wo,
                                falsch=True)


def nur_rohre(name: str, wo: str) -> Iterator[ProjektFehler]:
    """Das Profil gibt es, und es ist ein Rohr."""
    try:
        form = profil(name).form
    except KeyError as grund:
        yield ProjektFehler(ohne_punkt(grund.args[0]), wo=wo, falsch=True)
        return
    if form.bauart not in ROHRE:
        yield ProjektFehler(T("{profil} ist kein Rohr", profil=name), wo=wo, falsch=True)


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

    def fehlt(self, eintrag: "VerbindungEintrag") -> str:
        """Was an ihr noch nicht gewählt ist, ein Satzteil -- leer, wo nichts fehlt."""
        return ""

    vom_knoten = None
    """Der Stahlknoten, dessen Kräfte sie nimmt -- nur an einem Stützenfuss ein Teil."""

    def bezuege(self) -> List[str]:
        """Die anderen Verbindungen, auf die ihre Masse zeigen -- ein Knoten oder ein Fuss unter ihm."""
        return []

    def laengs_des_stegs(self) -> bool:
        """Ob ihr V längs des Stegs wirkt -- sonst längs der Flansche."""
        return True

    def profil_des_stabs(self, eintrag: "VerbindungEintrag") -> str:
        """Das Stahlprofil des angeschlossenen Bauteils -- leer, wo es keines ist."""
        return ""
