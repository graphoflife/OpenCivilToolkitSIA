"""
opencivil/verbindungen/arten/schwelle.py -- eine Stütze aus Holz steht auf einer Schwelle.

VERANTWORTUNG:
Die Stirn der Stütze drückt quer zur Faser auf ein liegendes Holz. Beides wird
geprüft: die Schwelle und die Stirn. Was sie mit dem Trägerauflager teilt,
steht in :mod:`.druck`.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import List, Sequence

from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen import hilfe
from opencivil.verbindungen.arten import druck_bild
from opencivil.verbindungen.arten.druck import (
    Druckform, Druckverbindung, Wahlen, Zahl, feld_mm,
)
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindungskombination
from opencivil.verbindungen.mittel.querdruck import Druckflaeche, Stirnflaeche, Verfahren
from opencivil.verbindungen.nachweise_druck import Querdruck
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht


def _stuetze() -> List[Feld]:
    return [feld_mm("b", "b", T("Breite der Stütze, quer zur Schwelle"), T("Quer zur Schwelle")),
            feld_mm("h", "h", T("Tiefe der Stütze, längs der Schwelle"), T("Längs der Schwelle"))]


def _schwelle(verfahren: Verfahren) -> List[Feld]:
    felder = [feld_mm("b_2", "b_2", T("Breite der Schwelle"), T("Breite")),
              feld_mm("h_2", "h_2", T("Höhe der Schwelle"), T("Höhe")),
              feld_mm("v_l", "v_l", T("Vorholz der Schwelle links der Stütze"), T("Vorholz links"),
                      hinweis=T("So weit geht die Schwelle neben der Stütze weiter")),
              feld_mm("v_r", "v_r", T("Vorholz der Schwelle rechts der Stütze"), T("Vorholz rechts"))]
    if verfahren is Verfahren.ANHANG_C:
        felder.append(feld_mm("l_1", "l_1", T("Lichter Abstand zur nächsten Stütze auf der Schwelle"),
                              T("Bis zur nächsten Stütze"), 100))
    return felder


VORGABEN = (Gruppe(T("Stütze"), _stuetze), Gruppe(T("Schwelle"), _schwelle, nach=("verfahren",)))


@dataclass(frozen=True)
class Form(Druckform):
    """Die Masse in m, die Achse der Stütze bei null."""

    b: float
    h: float
    b_2: float
    h_2: float
    v_l: float
    v_r: float
    l_1: float

    ABHEBEN = T("Zug hebt die Stütze ab: das braucht eine Verankerung, und die ist hier nicht "
                "geprüft.")

    @classmethod
    def aus(cls, wahlen: Wahlen, zahl: Zahl) -> "Form":
        teile = cls.gemeinsam(SimpleNamespace(**wahlen))
        return cls(**teile, **{k: zahl(k) for k in ("b", "h", "b_2", "h_2", "v_l", "v_r")},
                   l_1=zahl("l_1") if teile["anhang_c"] else 0.0)

    @property
    def b_K(self) -> float:
        """Die Breite, auf der es drückt."""
        return min(self.b, self.b_2)

    def flaechen(self) -> tuple:
        return (Druckflaeche("holz_2", T("die Schwelle"), self.b_K, self.h, (self.v_l, self.v_r),
                             self.l_1, self.h_2, auflager=False),
                Stirnflaeche("holz", T("die Stirn der Stütze"), self.b_K, self.h))

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Die Stütze selbst, auch ihr Knicken."),
                T("Was die Stütze seitlich hält, und eine Kraft, die sie abhebt."),
                T("Was unter der Schwelle liegt."), T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        return druck_bild.schwelle(self)

    def raumbild(self) -> Raumbild:
        return druck_bild.schwelle_im_raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "stuetze": {
        "zeilen": [
            [T("Stirn"), T("die Stütze drückt mit ihrer Stirn längs der Faser: dort trägt sie viel "
                           "mehr als die Schwelle quer dazu")],
            [T("Breite"), T("ist eines der Hölzer schmaler, drückt es nur dort, wo beide liegen")],
        ],
    },
    "schwelle": {
        "zeilen": [
            [T("Vorholz"), T("geht das Holz auf beiden Seiten mindestens 100 mm weiter, helfen die Fasern "
                             "daneben mit, und es trägt mehr")],
            *hilfe.QUERDRUCK,
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination der Bemessungswert in der Achse der Stütze")],
            ["N", T("die Normalkraft, Druck ist negativ. Zug hebt die Stütze ab: das prüft die App "
                    "nicht und sagt es")],
        ],
    },
}


class Schwelle(Druckverbindung):
    """Eine Stütze (``holz``) auf einer Schwelle (``holz_2``)."""

    WAS = T("Stütze auf Schwelle")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    NACHWEISE = (Querdruck,)
    MASSE = ("b", "h", "b_2", "h_2", "v_l", "v_r", "l_1")
    KRAEFTE = (Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: -w.F),)
    NIMMT = ("N",)

    def kraft(self, k: Verbindungskombination) -> float:
        return -k.N.si

    def lage_schreiben(self, f: Form, p: Protokoll) -> None:
        p.text(T("Stütze {b:.0f} × {h:.0f} mm aus {holz} auf einer Schwelle {b_2:.0f} × {h_2:.0f} mm "
                 "aus {holz_2}. N wirkt in der Achse der Stütze.", b=f.b * 1e3, h=f.h * 1e3,
                 holz=self.stoffe["holz"].name, b_2=f.b_2 * 1e3, h_2=f.h_2 * 1e3,
                 holz_2=self.stoffe["holz_2"].name))
