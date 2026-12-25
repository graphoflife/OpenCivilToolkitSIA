"""
opencivil/verbindungen/arten/holz_beton.py -- was eine Holzstütze und eine Schwelle auf Beton teilen.

VERANTWORTUNG:
Beide stehen auf einem Mörtelbett und geben ihren Druck über Kontakt ab; gegen
Schieben und Abheben hält sie die Reibung oder ein Produkt
(:class:`~opencivil.verbindungen.holzfuss.Halt`). Hier stehen die Vorgaben dazu
(:func:`haltfelder`) und der gemeinsame Teil der Rechnung
(:class:`Holzfussverbindung`).

DIE KRÄFTE:
N und V gelten in der Fuge über dem Mörtel, N in der Mitte der Fläche, die
drückt.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Der Reibbeiwert μ = 0.20.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from typing import Any, List

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import EINHEITSLOS, KN
from opencivil.core.latex import Mathe
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld
from opencivil.verbindungen import nachweise_holzfuss
from opencivil.verbindungen.arten.druck import Fugenverbindung
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindungsbefund, Verbindungskombination
from opencivil.verbindungen.holzfuss import Fusskraefte, Halt, Holzfuss
from opencivil.verbindungen.mittel import unterlage


def haltfelder(halt: Halt, V_R: str, Z_R: str) -> List[Feld]:
    """Der Reibbeiwert, oder die Widerstände eines Produkts -- ``V_R`` und ``Z_R`` sagen, wessen."""
    if halt is Halt.REIBUNG:
        return [Feld("mu", r"\mu", EINHEITSLOS, T("Reibbeiwert zwischen Holz oder Stahl und Mörtel"), 2,
                     "nach Vorgabe", beschriftung=T("Reibbeiwert"), schritt=0.05,
                     hinweis=T("einen Wert dafür nennen weder SIA 262 noch SIA 265"))]
    return [Feld("V_R", "V_{R,d}", KN, V_R, 1, "nach Vorgabe", beschriftung=T("Widerstand gegen V"),
                 schritt=1, hinweis=T("Bemessungswert aus dem Datenblatt, für Holz und Beton")),
            Feld("Z_R", "Z_{R,d}", KN, Z_R, 1, "nach Vorgabe", beschriftung=T("Widerstand gegen Zug"),
                 schritt=1, hinweis=T("Bemessungswert aus dem Datenblatt; 0, wenn es keinen nennt"))]


class Holzfussverbindung(Fugenverbindung):
    """Ein Holz auf Mörtel und Beton -- ``stoffe`` je Rolle: ``holz``, ``beton`` und, was die Art dazu nimmt."""

    NACHWEISE = nachweise_holzfuss.NACHWEISE
    KRAEFTE = (
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: -w.P),
        Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.V),
    )

    halt: Halt
    datenblatt: str

    def fuss(self, f: Any, e: Eingaben) -> Holzfuss:
        """Was der Fuss trägt."""
        raise NotImplementedError

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        b.bausteine = self.fuss(b.form, e)
        b.wirkungen = {k.kennung: self._kraefte(k) for k in self.kombinationen}
        b.hinweise = unterlage.fugenhinweis(b.form.t_m, b.form.fugenbreite)
        if self.halt is Halt.PRODUKT and not self.datenblatt.strip():
            b.hinweise.append(T("Zum Widerstand des Produkts fehlt noch, woher er kommt."))

    @staticmethod
    def _kraefte(k: Verbindungskombination) -> Fusskraefte:
        return Fusskraefte(-k.N.si, abs(k.V.si))
