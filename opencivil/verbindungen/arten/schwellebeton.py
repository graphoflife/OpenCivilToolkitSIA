"""
opencivil/verbindungen/arten/schwellebeton.py -- eine Schwelle aus Holz auf Beton.

VERANTWORTUNG:
Ein liegendes Holz auf einem Mörtelbett, etwa unter einer Holzwand: gerechnet
wird ein Streifen seiner Länge. Es drückt auf ganzer Länge quer zur Faser.
Verankert ist es mit einem Produkt in gleichen Abständen, oder nur durch
Reibung. Was es mit der Holzstütze auf Beton teilt, steht in :mod:`.holz_beton`.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import KN
from opencivil.core.latex import zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen import hilfe
from opencivil.verbindungen.arten import holz_beton_bild
from opencivil.verbindungen.arten.druck import Fugenform, Wahlen, Zahl, feld_mm
from opencivil.verbindungen.arten.holz_beton import Holzfussverbindung, haltfelder
from opencivil.verbindungen.bauteil import Verbindungsbefund
from opencivil.verbindungen.holzfuss import Halt, Holzfuss
from opencivil.verbindungen.mittel import unterlage
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht


def _schwelle() -> List[Feld]:
    return [feld_mm("l", "l", T("Länge des Streifens, für den die Kräfte gelten"), T("Streifen"), 100,
                    T("Mit 1000 mm sind es Kräfte je Meter")),
            feld_mm("b", "b", T("Breite der Schwelle"), T("Breite")),
            feld_mm("h", "h", T("Höhe der Schwelle"), T("Höhe"))]


def _moertel() -> List[Feld]:
    return unterlage.moertelfelder(T("Höchstens 15 % der Breite der Schwelle"))


def _halt(halt: Halt) -> List[Feld]:
    felder = haltfelder(halt, T("Widerstand eines Ankers der Schwelle gegen die Querkraft"),
                        T("Widerstand eines Ankers der Schwelle gegen Zug"))
    if halt is Halt.PRODUKT:
        felder.append(feld_mm("s_A", "s_A", T("Abstand der Anker längs der Schwelle"),
                              T("Abstand der Anker"), 50, T("Von Anker zu Anker")))
    return felder


VORGABEN = (Gruppe(T("Schwelle"), _schwelle), Gruppe(T("Mörtel und Beton"), _moertel),
            Gruppe(T("Querkraft und Abheben"), _halt, nach=("halt",)))


@dataclass(frozen=True)
class Form(Fugenform):
    """Die Masse eines Streifens der Schwelle, in m."""

    l: float
    b: float
    h: float
    t_m: float
    s_A: float = 0.0
    """Null, wo nur die Reibung hält."""

    @classmethod
    def aus(cls, wahlen: Wahlen, zahl: Zahl) -> "Form":
        return cls(*(zahl(k) for k in ("l", "b", "h", "t_m")),
                   s_A=zahl("s_A") if wahlen["halt"] is Halt.PRODUKT else 0.0)

    @property
    def fugenbreite(self) -> float:
        return self.b

    def nicht_geprueft(self) -> Sequence[str]:
        an_den_ankern = (T("Die Schwelle zwischen den Ankern und unter ihren Unterlagsscheiben, wenn sie "
                           "abhebt."),) if self.s_A else ()
        return (T("Was von oben auf die Schwelle drückt: eine einzelne Stütze braucht dort weniger Fläche. "
                  "Das rechnet die Art «Stütze auf Schwelle»."),
                T("Das Kippen der Schwelle, wenn V quer zu ihr wirkt."), *an_den_ankern,
                T("Der Rand des Betons neben der Schwelle, und das Fundament selbst."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        return holz_beton_bild.schwelle(self)

    def raumbild(self) -> Raumbild:
        return holz_beton_bild.schwelle_im_raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "schwelle": {
        "zeilen": [
            [T("Streifen"), T("die Kräfte gelten für diese Länge. Mit 1000 mm sind es Kräfte je Meter")],
            hilfe.FEUCHTE_AM_FUSS,
        ],
    },
    "beton": {
        "zeilen": [
            [T("Mörtel"), T("er zählt mit 60 % seiner Festigkeit. Meist ist trotzdem das Holz schwächer: quer "
                            "zur Faser trägt es wenig")],
        ],
    },
    "halt": {"zeilen": [*hilfe.HOLZFUSS_HALT,
                        [T("Abstand der Anker"), T("im Streifen zählen so viele Anker, wie ihr Abstand "
                                                   "hineinpasst, auch Bruchteile")]]},
    "kombinationen": hilfe.KOMBINATIONEN_AUF_BETON,
}


class SchwelleAufBeton(Holzfussverbindung):
    """Eine Schwelle (``holz``) auf ``beton``."""

    WAS = T("Schwelle auf Beton")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("halt",)
    MASSE = ("l", "b", "h", "t_m", "mu", "V_R", "Z_R", "s_A")

    def fuss(self, f: Form, e: Eingaben) -> Holzfuss:
        zahl = f.l / f.s_A if f.s_A else 0.0
        return Holzfuss(f.b * f.l, e.g("f_c_90_d_holz").si, False, f.b * f.l, unterlage.tragfaehig(e),
                        self.halt, *((zahl * e.g("V_R").si, zahl * e.g("Z_R").si) if f.s_A else ()))

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        f: Form = b.form
        fuss: Holzfuss = b.bausteine
        p.text(T("Schwelle {b:.0f} × {h:.0f} mm aus {holz} auf {t_m:.0f} mm Mörtel. N und V gelten für "
                 "einen Streifen von {l:.0f} mm, an der Unterkante der Schwelle, N in ihrer Mitte.",
                 b=f.b * 1e3, h=f.h * 1e3, holz=self.stoffe["holz"].name, t_m=f.t_m * 1e3, l=f.l * 1e3))
        p.formel(w.flaeche("A_eff", "A_{eff}", fuss.A_B), r"@b \cdot @l", {"b": e["b"], "l": e["l"]},
                 titel=T("Fläche, die unter der Schwelle drückt"), name="Fläche unter einer Schwelle")
        unterlage.tragfaehig_schreiben(p, w, e, fuss.f_B)
        if fuss.halt is Halt.REIBUNG:
            return
        for kurz, zeichen, gesamt, titel, name in (
                ("V_R", "V_{Rd}", fuss.V_R, T("Widerstand der Anker im Streifen gegen die Querkraft"),
                 "Querkraftwiderstand der Anker in einem Streifen"),
                ("Z_R", "Z_{Rd}", fuss.Z_R, T("Widerstand der Anker im Streifen gegen Zug"),
                 "Zugwiderstand der Anker in einem Streifen")):
            p.formel(w.kraft(f"{kurz}_l", zeichen, gesamt), r"@R \cdot \frac{@l}{@s}",
                     {"R": e[kurz], "l": e["l"], "s": e["s_A"]}, titel=titel, referenz="nach Vorgabe",
                     name=name)

    def legende(self, b: Verbindungsbefund) -> List[str]:
        saetze = [T("Unter der Schwelle tragen Mörtel und Beton {N} im Streifen.",
                    N=zahlformel("R_{B,d}", b.bausteine.R_B, KN, 0))]
        if b.bausteine.halt is Halt.PRODUKT:
            saetze.append(T("Die Anker sind nur angedeutet: ihre Form steht im Datenblatt."))
        return saetze
