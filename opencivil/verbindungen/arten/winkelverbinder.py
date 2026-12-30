"""
opencivil/verbindungen/arten/winkelverbinder.py -- ein Holz auf einem anderen, mit Winkeln gehalten.

VERANTWORTUNG:
Die Masse der beiden Hölzer, die sich rechtwinklig kreuzen, wie viele Winkel
sie halten und wie weit deren Nägel ins Holz reichen. Was ein Winkel trägt,
steht in seinem Datenblatt (:mod:`..mittel.formteil`).

DIE WINKEL:
Sie stehen auf dem unteren Holz und liegen seitlich am oberen. Eine Last nach
unten geht von Holz zu Holz; die Winkel halten nur, was abhebt oder längs des
oberen Holzes schiebt.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Zwei Winkel tragen je die Hälfte. Längs schiebt in beiden Richtungen gleich.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import List, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import KN
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.verbindungen import hilfe
from opencivil.verbindungen.arten import formteil_bild
from opencivil.verbindungen.arten.druck import TOLERANZ, Wahlen, Zahl, feld_mm
from opencivil.verbindungen.arten.feuchte import ImHolz
from opencivil.verbindungen.arten.holzende import Verstaerkung
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindungsbefund
from opencivil.verbindungen.mittel import formteil as regeln
from opencivil.verbindungen.mittel.formteil import (
    Datenblattwert, Formteilanschluss, Formteilkraefte, Queranschluss, Richtung, widerstandsfeld,
)
from opencivil.verbindungen.nachweise import NICHTS
from opencivil.verbindungen.nachweise_formteil import NACHWEISE
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht

AUF = Richtung("R_auf", ("V_Ed", "V_{Ed}"), T("Was ein Winkel gegen Abheben hält"),
               T("Das obere Holz hebt ab, und die Winkel haben keinen Widerstand dagegen."))
LAENGS = Richtung("R_H", ("N_Ed", "N_{Ed}"), T("Was ein Winkel längs des oberen Holzes hält"),
                  T("Das obere Holz schiebt längs, und die Winkel haben keinen Widerstand dagegen."))


class Winkelzahl(Wahl):
    """Wie viele Winkel ein Holz auf dem anderen halten."""

    EINER = ("1", beschriftung(T("Einer", zusammenhang="winkel")), T("Nur auf einer Seite des oberen Holzes"))
    ZWEI = ("2", beschriftung(T("Zwei", zusammenhang="winkel")), T("Auf beiden Seiten des oberen Holzes, "
                                                                   "einander gegenüber"))

    @property
    def n(self) -> int:
        return int(self.value)


def _oberes(verstaerkung: Verstaerkung) -> List[Feld]:
    felder = [feld_mm("b", "b", T("Breite des oberen Holzes"), T("Breite")),
              feld_mm("h", "h", T("Höhe des oberen Holzes"), T("Höhe"))]
    if verstaerkung is Verstaerkung.EIGENE:
        felder.append(Feld("R_90", "R_{90,d}", KN,
                           T("Widerstand der Verstärkung gegen Querzug, als Bemessungswert"), 1,
                           beschriftung=T("Widerstand quer"), schritt=1))
    return felder


def _unteres() -> List[Feld]:
    return [feld_mm("b_2", "b_2", T("Breite des unteren Holzes"), T("Breite")),
            feld_mm("h_2", "h_2", T("Höhe des unteren Holzes"), T("Höhe"))]


def _winkel(wert: Datenblattwert) -> List[Feld]:
    keiner = T("0, wenn das Datenblatt keinen nennt")
    return [feld_mm("z_o", "z_o", T("Von der Fuge zwischen den Hölzern zum obersten Nagel"),
                    T("Oberster Nagel"), 5),
            feld_mm("z_u", "z_u", T("Wie tief die Nägel von oben ins untere Holz reichen"),
                    T("Nägel nach unten"), 5),
            widerstandsfeld("R_auf", "auf", T("Widerstand eines Winkels gegen Abheben"), T("Nach oben"), wert,
                            keiner),
            widerstandsfeld("R_H", "H", T("Widerstand eines Winkels längs des oberen Holzes"), T("Längs"), wert,
                            keiner)]


VORGABEN = (Gruppe(T("Oberes Holz"), _oberes, nach=("verstaerkung",)),
            Gruppe(T("Unteres Holz"), _unteres),
            Gruppe(T("Winkelverbinder"), _winkel, nach=("wert",)))


@dataclass(frozen=True)
class Form:
    """Die Masse in m; ``z_o`` und ``z_u`` ab der Fuge zwischen den Hölzern."""

    b: float
    h: float
    b_2: float
    h_2: float
    z_o: float
    z_u: float
    n: int
    verstaerkt: bool

    @classmethod
    def aus(cls, wahlen: Wahlen, zahl: Zahl) -> "Form":
        w = SimpleNamespace(**wahlen)
        return cls(**{k: zahl(k) for k in ("b", "h", "b_2", "h_2", "z_o", "z_u")}, n=w.anzahl.n,
                   verstaerkt=w.verstaerkung is Verstaerkung.EIGENE)

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm, saetze = 1e3, []
        if self.z_o > self.h + TOLERANZ:
            saetze.append(T("Der oberste Nagel sitzt über dem oberen Holz: höchstens {bis:.0f} mm.",
                            bis=self.h * mm))
        if self.z_u > self.h_2 + TOLERANZ:
            saetze.append(T("Die Nägel schauen unten aus dem unteren Holz: höchstens {bis:.0f} mm.",
                            bis=self.h_2 * mm))
        return saetze

    def hinweise(self) -> List[str]:
        if self.n > 1:
            return []
        return [T("Ein einzelner Winkel zieht neben der Mitte: das obere Holz darf sich dabei nicht drehen "
                  "können.")]

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Ob Nägel, Hölzer und Einbau so sind, wie es das Datenblatt des Winkels verlangt."),
                T("Eine Kraft quer zum oberen Holz."),
                T("Der Querzug im unteren Holz aus der Kraft längs des oberen."),
                T("Die Hölzer neben dem Anschluss."),
                T("Ermüdung, Erdbeben und Brand."))

    def bausteine(self, wert: Datenblattwert, quelle: str) -> Formteilanschluss:
        return Formteilanschluss(
            wert is Datenblattwert.KENNZEICHNEND, quelle, (self.b, self.b_2),
            (Queranschluss("holz", T("das obere Holz"), "h", None, self.z_o),
             Queranschluss("holz_2", T("das untere Holz"), "h_2", self.z_u, None)), self.verstaerkt,
            gedrueckt=("holz", "holz_2"), anzahl=self.n)

    def zeichnung(self) -> List[Sicht]:
        return formteil_bild.winkelverbinder(self)

    def raumbild(self) -> Raumbild:
        return formteil_bild.winkel_im_raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "oben": {
        "zeilen": [
            [T("Lage"), T("es liegt quer auf dem unteren. Eine Last nach unten geht direkt ins untere Holz, "
                          "die Winkel halten nur, was abhebt oder schiebt")],
            [T("Gegen Querzug"), T("hebt das Holz ab, ziehen die Nägel beide Hölzer quer zur Faser "
                                   "auseinander. Die Verstärkung gilt für beide")],
        ],
    },
    "unten": {
        "zeilen": [
            [T("Druck"), T("die Fläche ist b mal b_2, ohne Zuschlag für das Holz daneben. Genauer rechnet es "
                           "das Trägerauflager")],
        ],
    },
    "winkel": {
        "zeilen": [
            [T("Zwei"), T("einander gegenüber halten sie das Holz in der Mitte. Ein einzelner zieht daneben: "
                          "dann muss etwas anderes das Verdrehen halten")],
            hilfe.WERT_IM_DATENBLATT,
            [T("Je Winkel"), T("nennt das Datenblatt den Wert für ein Paar, gibt man die Hälfte ein")],
            [T("Nägel nach unten"), T("sie stecken von oben im unteren Holz. Reichen sie über weniger als "
                                      "70 % seiner Höhe, braucht es beim Abheben eine Verstärkung")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte in der Fuge")],
            ["V", T("was das obere Holz nach unten drückt; negativ, wo es abhebt")],
            ["N", T("was es längs seiner Achse schiebt, in beiden Richtungen gleich")],
        ],
    },
}


class Winkelverbinder(ImHolz):
    """Ein Holz (``holz``) quer auf einem anderen (``holz_2``), mit Winkeln gehalten."""

    WAS = T("Winkelverbinder")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("verstaerkung", "wert", "anzahl", "datenblatt", "feuchteklasse")
    NACHWEISE = NACHWEISE
    MASSE = ("b", "h", "b_2", "h_2", "z_o")
    KRAEFTE = (Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.druck + w.hebt),
               Kraftspalte(T("Längs an den Winkeln [kN]"),
                           lambda w: sum(F for r, F in w.je_richtung if r is LAENGS)))

    verstaerkung: Verstaerkung
    wert: Datenblattwert
    anzahl: Winkelzahl
    datenblatt: str

    @staticmethod
    def kraefte(V: float, N: float) -> Formteilkraefte:
        """V nach unten positiv am oberen Holz, N längs dazu."""
        return Formteilkraefte(tuple((r, F) for r, F in ((AUF, -V), (LAENGS, abs(N))) if F > NICHTS),
                               max(V, 0.0), min(V, 0.0))

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        b.bausteine = b.form.bausteine(self.wert, self.datenblatt.strip())
        b.wirkungen = {k.kennung: self.kraefte(k.V.si, k.N.si) for k in self.kombinationen}
        b.hinweise = b.form.hinweise()

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        f: Form = b.form
        p.text(T("Oben {b:.0f} × {h:.0f} mm aus {holz}, quer auf {b_2:.0f} × {h_2:.0f} mm aus {holz_2}, "
                 "gehalten mit {n} {n:Winkel|Winkeln}. V und N wirken in der Fuge.",
                 b=f.b * 1e3, h=f.h * 1e3, holz=self.stoffe["holz"].name, b_2=f.b_2 * 1e3,
                 h_2=f.h_2 * 1e3, holz_2=self.stoffe["holz_2"].name, n=f.n))
        p.annahme(T("Es gilt, was der Anbieter des Winkels vorgibt ({stelle}): seine Widerstände schliessen "
                    "Blech und Nägel ein. Drückt das obere Holz nach unten, geht das von Holz zu Holz.",
                    stelle=normstelle(regeln.REFERENZ_ANBIETER)))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        return [regeln.NUR_ANGEDEUTET]
