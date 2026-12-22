"""
opencivil/stuetzmauer/baugrund.py -- die Nachweise einer Stützmauer an der Sohle: Kippen und Kern.

VERANTWORTUNG:
Mit der Ausmitte an der Sohle (:mod:`opencivil.geotechnik.ausmitte`), wie am
Streifenfundament (:mod:`opencivil.fundament.baugrund`):

- Kippen als Grenzzustand Typ 1 (SIA 267:2013, 12.5.1.2, 8.5.3.6): das
  Gewicht mit γ_G,inf nach Typ 1, der Erddruck mit γ_G,Q;
- Kern im Gebrauch (SIA 267:2013, 12.5.4.3): die Fuge klafft nicht.

Grundbruch, Gleiten und Setzung rechnen ihre Apps aus den Kräften des
Befunds (:mod:`opencivil.projekt.aufbau.stuetzmauer`).

EINHEITEN:
Der Befund in m und kN, die Werte der Herleitung in SI.
"""

from __future__ import annotations

from typing import Callable, List

from opencivil.core.berechnung import Ausfuehrung, Befundbezug, Eingaben
from opencivil.core.nachweis import VERFEHLT, Nachweis, grad_def, Fallausgang
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.geotechnik import ausmitte
from opencivil.stuetzmauer.bauteil import Stuetzmauer
from opencivil.stuetzmauer.herleitung import breite_schreiben, summe_schreiben
from opencivil.stuetzmauer.kraefte import Befund, Sohlfall

REFERENZ_KIPPEN = "SIA 267:2013, 12.5.1.2"
REFERENZ_KERN = "SIA 267:2013, 12.5.4.3"


class Einzelnachweis(Nachweis):
    """Ein Nachweis mit einem Grad, der den Befund der Mauer liest -- auch :mod:`.unbewehrt`."""

    FELD: str
    REFERENZ = ""

    def __init__(self, mauer: Stuetzmauer) -> None:
        self.mauer = mauer
        basis = f"{mauer.id}.nachweis.{self.FELD}"
        self.d_ausnutzung = grad_def(f"{basis}.erfuellungsgrad", rf"\alpha_{{eff,{self.ART}}}",
                                     T("Erfüllungsgrad {thema}", thema=self.THEMA),
                                     self.REFERENZ)
        super().__init__(basis, ausgaben=[self.d_ausnutzung], bezuege=mauer.bezuege(),
                         befunde=[Befundbezug("mauer", mauer.rechnung.id)],
                         titel=verbunden((self.THEMA, mauer.name), " – "),
                         abschnitt=mauer.abschnitt)

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        p.titel(self.THEMA)
        erg = self.ergebnis(e, p, Zwischenwerte(self.id), e.befund("mauer"))
        erg.schluss(p, self.d_ausnutzung)
        return Ausfuehrung({}, [self.urteil(self.d_ausnutzung, "", erg.ausgang,
                                            erg.begruendung)])

    def ergebnis(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Befund) -> Fallausgang:
        raise NotImplementedError


class Sohlnachweis(Einzelnachweis):
    """Die Ausmitte eines Sohlfalls gegen ihre Grenze -- Kippen oder Kern."""

    FALL: Sohlfall
    GRENZE: Callable

    def ergebnis(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Befund) -> Fallausgang:
        s = b.sohlen[self.FALL]
        N, M = summe_schreiben(p, w, s)
        if s.N <= 0.0:
            return Fallausgang(ausgang=VERFEHLT,
                               begruendung=T("Ohne Druck an der Sohle hebt die Mauer ab."))
        e_x = ausmitte.ausmitte_schreiben(p, w, M=M, N=N, name="e_x", symbol="e")
        return Fallausgang(
            ausgang=type(self).GRENZE(p, w, e_x=e_x, B_x=breite_schreiben(p, w, e, b)),
            begruendung=T("Ausmitte der Resultierenden an der Sohle."))


class Kippen(Sohlnachweis):
    """Kippen als Grenzzustand Typ 1: die Ausmitte höchstens die doppelte Kernweite."""

    THEMA = T("Kippen", zusammenhang="fundament")
    LANGNAME = T("Kippen der Mauer")
    ART = "KF"
    FELD = "kippen"
    FALL = Sohlfall.KIPPEN
    REFERENZ = REFERENZ_KIPPEN
    GRENZE = ausmitte.kippen_schreiben


class Kern(Sohlnachweis):
    """Im Gebrauch liegt die Resultierende im Kern: die Fuge klafft nicht."""

    THEMA = T("Resultierende im Kern")
    ART = "KW"
    FELD = "kern"
    FALL = Sohlfall.KERN
    REFERENZ = REFERENZ_KERN
    GRENZE = ausmitte.kern_schreiben


#: Die Nachweise der Mauer an der Sohle, in der Folge ihrer Herleitung.
KLASSEN = (Kippen, Kern)


def nachweise(mauer: Stuetzmauer) -> List[Sohlnachweis]:
    return [klasse(mauer) for klasse in KLASSEN]
