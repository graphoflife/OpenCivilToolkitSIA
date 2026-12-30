"""
opencivil/verbindungen/arten/versatz.py -- eine Strebe aus Holz drückt in einem Versatz auf einen Gurt.

VERANTWORTUNG:
Die Masse der beiden Hölzer und des Einschnitts, und was davon nicht
zusammenpasst. Die Regeln des Versatzes stehen in :mod:`..mittel.versatz`, was
er mit den anderen Fugen teilt, in :mod:`.druck`.

EINHEITEN:
SI-Basis, Winkel in rad.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence

from opencivil.core.einheiten import GRAD, MM
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.verbindungen.arten import druck_bild
from opencivil.verbindungen.arten.druck import (
    TOLERANZ, Fugenform, Fugenverbindung, Wahlen, Zahl, feld_mm,
)
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindungskombination
from opencivil.verbindungen.mittel import versatz as regeln
from opencivil.verbindungen.nachweise_versatz import NACHWEISE
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht


class Versatzform(Wahl):
    """Wie oft der Gurt eingeschnitten ist."""

    EINFACH = ("einfach", beschriftung(T("Einfach")), T("Ein Einschnitt vorn an der Strebe"))
    DOPPELT = ("doppelt", beschriftung(T("Doppelt")),
               T("Zwei Einschnitte hintereinander, der hintere tiefer: für grössere Kräfte"))


def _strebe() -> List[Feld]:
    return [feld_mm("b", "b", T("Breite der Strebe"), T("Breite")),
            feld_mm("d", "d", T("Höhe der Strebe, quer zu ihrer Achse"), T("Höhe")),
            Feld("beta", r"\beta", GRAD, T("Winkel zwischen Strebe und Gurt"), 0,
                 beschriftung=T("Winkel zum Gurt"), schritt=5)]


def _gurt() -> List[Feld]:
    return [feld_mm("b_2", "b_2", T("Breite des Gurts"), T("Breite")),
            feld_mm("h", "h", T("Höhe des Gurts"), T("Höhe")),
            feld_mm("a_v", "a_v", T("Vorholz des Gurts, von seinem Ende bis zum Einschnitt"),
                    T("Vorholz"),
                    hinweis=T("Auf dieser Länge kann das Holz vor der Strebe abscheren"))]


def _einschnitt(versatz: Versatzform) -> List[Feld]:
    if versatz is Versatzform.EINFACH:
        return [feld_mm("t_v", "t_v", T("Tiefe des Einschnitts"), T("Tiefe"), 5)]
    return [feld_mm("t_1", "t_1", T("Tiefe des vorderen Einschnitts"), T("Tiefe vorn"), 5),
            feld_mm("t_2", "t_2", T("Tiefe des hinteren Einschnitts"), T("Tiefe hinten"), 5)]


VORGABEN = (Gruppe(T("Strebe"), _strebe), Gruppe(T("Gurt"), _gurt),
            Gruppe(T("Einschnitt"), _einschnitt, nach=("versatz",)))


@dataclass(frozen=True)
class Form(Fugenform):
    """Die Masse in m, der Beginn des Einschnitts an der Oberkante des Gurts bei null."""

    b: float
    d: float
    beta: float
    b_2: float
    h: float
    a_v: float
    t_v: float
    """Die Tiefe des einzigen oder des vorderen Einschnitts."""

    t_2: Optional[float]

    ABHEBEN = T("Zug zieht die Strebe aus dem Versatz: das braucht eine andere Verbindung, und die ist "
                "hier nicht geprüft.")

    @classmethod
    def aus(cls, wahlen: Wahlen, zahl: Zahl) -> "Form":
        doppelt = wahlen["versatz"] is Versatzform.DOPPELT
        return cls(**{k: zahl(k) for k in ("b", "d", "beta", "b_2", "h", "a_v")},
                   t_v=zahl("t_1" if doppelt else "t_v"), t_2=zahl("t_2") if doppelt else None)

    def bausteine(self) -> regeln.Versatz:
        return regeln.Versatz(min(self.b, self.b_2), self.d, self.h, self.beta, self.a_v, self.t_v,
                              self.t_2, self.ABHEBEN)

    def zu_klein(self) -> Dict[str, float]:
        return ({"a_v": regeln.VORHOLZ_AB} if self.a_v < regeln.VORHOLZ_AB - TOLERANZ else {})

    def pruefen(self) -> List[str]:
        v, mm = self.bausteine(), 1e3
        saetze = [T("Das Vorholz ist zu kurz: mindestens {ab:.0f} mm ({stelle}).", ab=ab * mm,
                    stelle=normstelle("SIA 265:2012, 6.9.2, Figur 40"))
                  for ab in self.zu_klein().values()]
        for tiefe, bis in zip(v.tiefen, v.grenzen()):
            if tiefe > bis + TOLERANZ:
                saetze.append(T("Ein Einschnitt von {ist:.0f} mm ist zu tief: hier sind höchstens "
                                "{bis:.0f} mm erlaubt ({stelle}).", ist=tiefe * mm,
                                bis=math.floor(bis * mm + 1e-6), stelle=normstelle(regeln.REFERENZ_TIEFE)))
        if v.t_2 is not None and v.t_1 >= v.t_2 - regeln.STUFE - TOLERANZ:
            saetze.append(T("Der hintere Einschnitt muss mehr als {um:.0f} mm tiefer sein als der "
                            "vordere ({stelle}).", um=regeln.STUFE * mm,
                            stelle=normstelle(regeln.REFERENZ_TIEFE)))
        if not v.passt():
            saetze.append(T("Der Einschnitt ist länger, als die Strebe breit auf dem Gurt steht: "
                            "weniger tief schneiden oder eine höhere Strebe wählen."))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Die Strebe selbst, auch ihr Knicken."),
                T("Der Gurt neben dem Einschnitt, und was die Kraft quer zu ihm hält: sein Auflager "
                  "gehört unter den Schnittpunkt der Achsen."),
                T("Was die Strebe seitlich hält und gegen Abheben sichert, etwa ein Bolzen."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        return druck_bild.versatz(self)

    def raumbild(self) -> Raumbild:
        return druck_bild.versatz_im_raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "strebe": {
        "zeilen": [
            [T("Winkel"), T("zwischen den Achsen der beiden Hölzer. Je flacher die Strebe, desto "
                            "mehr schiebt sie das Holz davor weg")],
            [T("Breite"), T("ist eines der Hölzer schmaler, drückt es nur dort, wo beide liegen")],
        ],
    },
    "gurt": {
        "zeilen": [
            [T("Vorholz"), T("das Holz zwischen dem Einschnitt und dem Ende des Gurts. Ist es zu "
                             "kurz, schert es ab; die Norm verlangt mindestens 150 mm")],
            [T("Restquerschnitt"), T("unter dem Einschnitt bleibt weniger Holz für den Zug, den "
                                     "die Strebe in den Gurt bringt")],
        ],
    },
    "einschnitt": {
        "zeilen": [
            [T("Einfach"), T("die Stirn halbiert den stumpfen Winkel zwischen Strebe und Gurt: so "
                             "drückt sie auf beide Hölzer gleich schräg")],
            [T("Doppelt"), T("die hintere Stirn steht rechtwinklig zur Strebe. Beide drücken "
                             "zusammen, dafür müssen sie genau passen")],
            [T("Grenzen"), T("ein einfacher Einschnitt geht höchstens auf ein Viertel der Höhe, bei "
                             "steilen Streben auf ein Sechstel")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination der Bemessungswert in der Achse der Strebe")],
            ["N", T("die Normalkraft, Druck ist negativ. Zug zieht die Strebe heraus: das prüft die "
                    "App nicht und sagt es")],
        ],
    },
}


class Strebenversatz(Fugenverbindung):
    """Eine Strebe (``holz``) in einem Versatz auf einem Gurt (``holz_2``)."""

    WAS = T("Versatz")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("versatz",)
    NACHWEISE = NACHWEISE
    MASSE = ("b", "d", "beta", "b_2", "h", "a_v", "t_v", "t_1", "t_2")
    KRAEFTE = (Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: -w.F),)
    NIMMT = ("N",)

    versatz: Versatzform

    def kraft(self, k: Verbindungskombination) -> float:
        return -k.N.si

    def lage_schreiben(self, f: Form, p: Protokoll) -> None:
        p.text(T("Strebe {b:.0f} × {d:.0f} mm aus {holz}, unter {beta:.0f}° auf einem Gurt "
                 "{b_2:.0f} × {h:.0f} mm aus {holz_2}. N ist die Kraft in der Strebe.",
                 b=f.b * 1e3, d=f.d * 1e3, holz=self.stoffe["holz"].name,
                 beta=math.degrees(f.beta), b_2=f.b_2 * 1e3, h=f.h * 1e3,
                 holz_2=self.stoffe["holz_2"].name))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        return [T("Hervorgehoben ist die Stirn, die drückt. Das Vorholz schert auf {a} ab.",
                  a=zahlformel("a", b.bausteine.a, MM, 0))]
