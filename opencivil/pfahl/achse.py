"""
opencivil/pfahl/achse.py -- was die Nachweise längs der Pfahlachse teilen.

VERANTWORTUNG:
:class:`Achsnachweis`: je Kombination ein Erfüllungsgrad, und wie ein Fall
ausgeht -- N_Ed ≥ 0 drückt und steht gegen den Widerstand auf Druck,
N_Ed < 0 zieht und steht als Z_Ed = −N_Ed gegen den auf Zug
(:meth:`Achsnachweis.faelle`). Äusserer und innerer Widerstand
unterscheiden sich nur darin, woher die beiden Widerstände kommen.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from typing import List, Sequence

from opencivil.core.berechnung import Eingabebezug
from opencivil.core.nachweis import Nachweis, NachweisUrteil, Vergleich, grade_je_fall
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Wert
from opencivil.pfahl.pfahl import Kombination, Pfahl


class Achsnachweis(Nachweis):
    """Siehe Dateikopf."""

    INDEX: str = ""
    """Der Index des Widerstands: «a» für R_a,d, «i» für R_i,d."""

    TITEL: str = ""
    """Wie die Herleitung ihn überschreibt: «Äusserer Widerstand»."""

    WORT: str = ""
    """Wie ein Satz ihn nennt: «äusserer Widerstand»."""

    def __init__(self, pfahl: Pfahl, kombinationen: Sequence[Kombination], *, basis: str,
                 bezuege: Sequence[Eingabebezug]) -> None:
        if not kombinationen:
            raise ValueError(T("Ein Pfahlnachweis braucht mindestens eine Kombination."))
        self.pfahl = pfahl
        self.kombinationen = list(kombinationen)
        self.d_ausnutzung = grade_je_fall(basis, self.kombinationen, f"eff,{self.INDEX}",
                                          T("Erfüllungsgrad {self.WORT}", self=self))
        super().__init__(basis, ausgaben=list(self.d_ausnutzung.values()),
                         bezuege=list(bezuege), titel=verbunden((self.TITEL, pfahl.name), " – "),
                         abschnitt=pfahl.abschnitt)

    def faelle(self, p: Protokoll, R: Wert, R_zug: Wert) -> List[NachweisUrteil]:
        """Je Kombination ihre Normalkraft gegen den Widerstand ihrer Richtung."""
        return [self._fall(p, k, R, R_zug) for k in self.kombinationen]

    def _fall(self, p: Protokoll, k: Kombination, R_druck: Wert,
              R_zug: Wert) -> NachweisUrteil:
        werte = Zwischenwerte(f"{self.id}.{k.kennung}")
        p.titel(verbunden((self.TITEL, k.name), " – "), ebene=3)
        N = k.N_Ed.si
        if N >= 0.0:
            E = werte.kraft("N_Ed", "N_{Ed}", N, T("Druckkraft am Kopf"))
            R, was, namen = R_druck, T("Druck", zusammenhang="richtung"), ("N_Ed", f"R_{self.INDEX},d")
        else:
            p.text(T("N_Ed ist negativ: der Pfahl wird gezogen, mit Z_Ed = −N_Ed."))
            E = werte.kraft("Z_Ed", "Z_{Ed}", -N, T("Zugkraft am Kopf"))
            R, was, namen = R_zug, T("Zug", zusammenhang="richtung"), ("Z_Ed", f"R_{self.INDEX},d,Z")
        v = Vergleich(E, R)
        v.bedingung(p, T("Einwirkung gegen Widerstand auf {was}", was=was))
        v.zeile(p, self.d_ausnutzung[k.name])
        return self.urteil(self.d_ausnutzung[k.name], k.name, v,
                           f"{namen[0]} = {E.formatiert()} kN {'≤' if v.erfuellt else '>'} "
                           f"{namen[1]} = {R.formatiert()} kN.")
