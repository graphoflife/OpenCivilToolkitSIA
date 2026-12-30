"""
opencivil/verbindungen/arten/stuetzenstoss.py -- eine Stütze, mit geschraubten Laschen gestossen.

VERANTWORTUNG:
Der Stoss von :mod:`opencivil.verbindungen.arten.profilstoss`, aufrecht: zwei gleiche
Stücke einer Stütze, mit Laschen an beiden Flanschen und am Steg. Der Druck geht
durch die Laschen, oder die Stücke stehen aufeinander und er geht durch die Fuge
(SIA 263:2013, 6.5.2). Was die Laschen dann noch tragen, sagt
:mod:`opencivil.verbindungen.stoss`.

EINHEITEN:
SI-Basis; die Masse der Profile kommen in mm.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import ClassVar, List, Sequence

from opencivil.core.einheiten import KN, KNM
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.sprache import T, beschriftung
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen import hilfe, nachweise_stoss as pruefungen
from opencivil.verbindungen.arten import profilstoss_bild
from opencivil.verbindungen.arten.fahnenblech import Abstandswahl
from opencivil.verbindungen.arten.profilstoss import (
    LASCHEN, SCHRAUBEN, Form as Stossform, Traegerstoss, abstandsfelder,
)
from opencivil.verbindungen.bauteil import Kraftspalte
from opencivil.verbindungen.legende import massgebende
from opencivil.verbindungen.mittel.schraube import Schraubengroesse
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht


class Druckweg(Wahl):
    """Wie der Druck von einem Stück ins andere geht."""

    LASCHEN = ("laschen", beschriftung(T("Durch die Laschen")),
               T("Zwischen den Stücken bleibt eine Fuge, und die Laschen tragen alles"))
    KONTAKT = ("kontakt", beschriftung(T("Durch Kontakt")),
               T("Die Stücke sind eben gesägt und stehen aufeinander: die Laschen halten Moment, Zug und "
                 "Querkraft"))


def _abstaende(groesse: Schraubengroesse, abstaende: Abstandswahl, druckweg: Druckweg) -> List[Feld]:
    return abstandsfelder(groesse, abstaende,
                          T("Fuge zwischen den beiden Stücken") if druckweg is Druckweg.LASCHEN else "")


#: Die Zahlen eines Stützenstosses: ohne Fuge, wo die Stücke aufeinander stehen.
VORGABEN = (SCHRAUBEN, Gruppe(T("Abstände der Schrauben"), _abstaende, nach=("groesse", "abstaende", "druckweg")),
            *LASCHEN)


@dataclass(frozen=True)
class Form(Stossform):
    """Dieselben Masse, von einer Stütze."""

    ROLLE: ClassVar[str] = "stuetze"
    FLANSCH: ClassVar[str] = T("Flansch der Stütze")
    STEG: ClassVar[str] = T("Steg der Stütze")

    @classmethod
    def _mit_kontakt(cls, wahl: SimpleNamespace) -> bool:
        return wahl.druckweg is Druckweg.KONTAKT

    def zeichnung(self) -> List[Sicht]:
        return profilstoss_bild.aufrecht(self)

    def raumbild(self) -> Raumbild:
        return profilstoss_bild.raum(self, stehend=True)

    def nicht_geprueft(self) -> Sequence[str]:
        saetze = [T("Die Stütze selbst, auch ihr Knicken: M und N im Stoss sind die Werte aus der Rechnung, die "
                    "es enthält, mit dem Moment aus der Verformung."),
                  T("Das Rutschen im Spiel der Löcher: die Stütze knickt am Stoss etwas ab. Wo das stört, "
                    "braucht es vorgespannte Schrauben, die nicht gleiten."),
                  T("Biegung quer zum Steg und Torsion."), T("Ermüdung, Erdbeben und Brand.")]
        if self.kontakt:
            saetze.insert(0, T("Ob die Enden eben genug sind und sich beim Bauen nicht verschieben: das gehört in "
                               "die Pläne und in die Kontrolle."))
        return saetze


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "stuetze": {
        "zeilen": [
            [T("Stütze"), T("ein I-Profil, unter und über dem Stoss dasselbe")],
            [T("Wo stossen"), T("gleich über einer Decke, wo die Stütze seitlich gehalten ist: dort biegt sie "
                                "sich beim Knicken am wenigsten")],
        ],
    },
    "druck": {
        "zeilen": [
            [T("Durch Kontakt"), T("üblich: die Enden werden gesägt, und die Laschen bleiben kurz. Erlaubt nur "
                                   "neben einem seitlich gehaltenen Punkt")],
            [T("Durch die Laschen"), T("braucht keine ebenen Enden, aber viel mehr Schrauben: der ganze Druck "
                                       "muss über die Fuge")],
            [T("Zug"), T("geht immer durch die Laschen, etwa wenn der Wind abhebt")],
        ],
    },
    "schrauben": {
        "zeilen": [
            [T("Am Flansch"), T("je Seite des Stosses zwei Reihen, eine auf jeder Seite des Stegs. Bei Kontakt "
                                "tragen sie nur das Moment und Zug")],
            [T("Am Steg"), T("sie tragen die Querkraft und scheren immer in zwei Fugen ab")],
        ],
    },
    "abstaende": hilfe.STOSS_ABSTAENDE,
    "am_flansch": {
        "zeilen": [
            [T("Dicke"), T("bei Kontakt meist so dick wie der halbe Flansch, mindestens 8 mm. Geht der Druck "
                           "durch die Laschen, zusammen etwa so stark wie der Flansch")],
        ],
    },
    "am_steg": hilfe.STOSS_AM_STEG,
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte in der Mitte des Stosses")],
            ["N", T("die Normalkraft in der Stütze: Druck ist negativ, etwa −800")],
            ["V", T("die Querkraft; bei Kontakt zählen mindestens 2.5 % des Drucks")],
            ["M", T("das Moment um die starke Achse, mit dem Anteil aus der Verformung (Theorie 2. Ordnung)")],
        ],
    },
}


class Stuetzenstoss(Traegerstoss):
    """Eine Stütze, mit Laschen gestossen -- ``stoffe`` je Rolle: ``stuetze`` und ``blech``."""

    WAS = T("Stützenstoss")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("stuetze", *Traegerstoss.WAHLEN[1:], "druckweg")
    NACHWEISE = (*pruefungen.NACHWEISE, pruefungen.Kontakt)
    KRAEFTE = (
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.N - w.kontakt),
        Kraftspalte(T("Druck durch Kontakt [kN]"), lambda w: w.kontakt),
        Kraftspalte(T("V in den Laschen [kN]"), lambda w: w.V),
        *Traegerstoss.KRAEFTE[2:],
    )

    stuetze: Profil
    druckweg: Druckweg

    def nachweise(self) -> List[pruefungen.Verbindungsnachweis]:
        """Den Kontakt nur, wo es einen gibt."""
        ohne = self.druckweg is not Druckweg.KONTAKT
        return [n for n in super().nachweise() if not (ohne and isinstance(n, pruefungen.Kontakt))]

    @staticmethod
    def zum_druck(f: Form) -> Sequence[str]:
        if not f.kontakt:
            return Traegerstoss.zum_druck(f)
        return (T("Druck geht durch die Fuge, von Stück zu Stück. Das ist nur dort erlaubt, wo die Stütze gleich "
                  "neben dem Stoss seitlich gehalten ist, und mit ebenen Enden."),
                T("Die Laschen tragen das ganze Moment, als gäbe es keinen Druck, der es entlastet. Quer halten sie "
                  "in jeder Richtung mindestens 2.5 % des Drucks."))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        groesste = massgebende(self, b, lambda w: w.kontakt)
        if groesste is None or not groesste[1].kontakt:
            return super().legende(b)
        name, s = groesste
        return [T("In «{name}» gehen {N} durch die Fuge von Stück zu Stück. Die Laschen halten quer {V} und tragen "
                  "das Moment {M}.", name=name, N=zahlformel("N_{Ed}", -s.kontakt, KN, 0),
                  V=zahlformel("V_{Ed}", s.V, KN, 0), M=zahlformel("M_{Ed}", s.M, KNM, 1))]
