"""
opencivil/verbindungen/arten/balkenschuh.py -- ein Nebenträger in einem Balkenschuh.

VERANTWORTUNG:
Die Masse der beiden Hölzer, wie hoch der Schuh reicht und wo seine Nägel
sitzen, und was davon nicht zusammenpasst. Was er trägt, steht in seinem
Datenblatt (:mod:`..mittel.formteil`).

DER SCHUH:
Der Nebenträger liegt mit seiner Unterkante auf dem Boden des Schuhs. Eine
Last nach unten drückt ihn hinein; nur eine, die abhebt, hängt an seinen
Nägeln. Am Hauptträger ziehen die Nägel in beiden Fällen.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Ein Schuh, der niedriger ist als zwei Drittel des Nebenträgers, hält ihn nicht
gegen Verdrehen: die App sagt es.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import List, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen import hilfe
from opencivil.verbindungen.arten import formteil_bild
from opencivil.verbindungen.arten.druck import TOLERANZ, Wahlen, Zahl, feld_mm
from opencivil.verbindungen.arten.feuchte import ImHolz
from opencivil.verbindungen.arten.holzende import Verstaerkung
from opencivil.verbindungen.arten.nebentraeger import haupttraegerfelder, nebentraegerfelder
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindungsbefund
from opencivil.verbindungen.mittel import formteil as regeln
from opencivil.verbindungen.mittel.formteil import (
    Datenblattwert, Formteilanschluss, Formteilkraefte, Queranschluss, Richtung, widerstandsfeld,
)
from opencivil.verbindungen.nachweise import NICHTS
from opencivil.verbindungen.nachweise_formteil import NACHWEISE
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht

#: Ab diesem Teil der Höhe hält der Schuh den Nebenträger gegen Verdrehen.
HOCH_GENUG = 2.0 / 3.0

AB = Richtung("R_ab", ("V_Ed", "V_{Ed}"), T("Was der Schuh nach unten trägt"),
              T("Der Nebenträger drückt nach unten, und der Widerstand dagegen ist null."))
AUF = Richtung("R_auf", ("V_Ed", "V_{Ed}"), T("Was der Schuh nach oben hält"),
               T("Die Querkraft hebt den Nebenträger an, und der Schuh hat keinen Widerstand dagegen."))
ZUG = Richtung("R_N", ("N_Ed", "N_{Ed}"), T("Was der Schuh längs des Nebenträgers hält"),
               T("Der Nebenträger zieht am Schuh, und der Schuh hat keinen Widerstand dagegen."))


def _schuh(wert: Datenblattwert) -> List[Feld]:
    keiner = T("0, wenn das Datenblatt keinen nennt")
    return [feld_mm("h_S", "h_S", T("Höhe des Balkenschuhs, vom Boden aus"), T("Höhe des Schuhs"), 10),
            feld_mm("z_o", "z_o", T("Von der Unterkante des Nebenträgers zum obersten Nagel"),
                    T("Oberster Nagel"), 5),
            feld_mm("z_u", "z_u", T("Von der Unterkante des Nebenträgers zum untersten Nagel"),
                    T("Unterster Nagel"), 5),
            widerstandsfeld("R_ab", "ab", T("Widerstand gegen eine Last nach unten"),
                            T("Nach unten"), wert),
            widerstandsfeld("R_auf", "auf", T("Widerstand gegen Abheben"), T("Nach oben"), wert, keiner),
            widerstandsfeld("R_N", "N", T("Widerstand gegen Zug längs des Nebenträgers"), T("Längs"), wert,
                            keiner)]


VORGABEN = (Gruppe(T("Nebenträger"), nebentraegerfelder, nach=("verstaerkung",)),
            Gruppe(T("Hauptträger"), haupttraegerfelder),
            Gruppe(T("Balkenschuh"), _schuh, nach=("wert",)))


@dataclass(frozen=True)
class Form:
    """Die Masse in m; Höhen am Schuh ab der Unterkante des Nebenträgers."""

    b: float
    h: float
    b_2: float
    h_2: float
    o: float
    h_S: float
    z_o: float
    z_u: float
    verstaerkt: bool

    @classmethod
    def aus(cls, wahlen: Wahlen, zahl: Zahl) -> "Form":
        w = SimpleNamespace(**wahlen)
        return cls(**{k: zahl(k) for k in ("b", "h", "b_2", "h_2", "o", "h_S", "z_o", "z_u")},
                   verstaerkt=w.verstaerkung is Verstaerkung.EIGENE)

    @property
    def unten(self) -> float:
        """Von der Unterkante des Hauptträgers zu der des Nebenträgers."""
        return self.h_2 - self.o - self.h

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        mm, saetze = 1e3, []
        if self.unten < -TOLERANZ:
            saetze.append(T("Der Nebenträger reicht {ist:.0f} mm unter den Hauptträger: dort findet der Schuh "
                            "keinen Halt.", ist=-self.unten * mm))
        if self.h_S > self.h + TOLERANZ:
            saetze.append(T("Der Schuh ist höher als der Nebenträger: höchstens {bis:.0f} mm.", bis=self.h * mm))
        if self.z_o > self.h_S + TOLERANZ:
            saetze.append(T("Der oberste Nagel sitzt über dem Schuh: höchstens {bis:.0f} mm.", bis=self.h_S * mm))
        if self.z_u > self.z_o + TOLERANZ:
            saetze.append(T("Der unterste Nagel sitzt über dem obersten."))
        return saetze

    def hinweise(self) -> List[str]:
        if self.h_S >= HOCH_GENUG * self.h - TOLERANZ:
            return []
        return [T("Der Schuh reicht über {anteil:.0f} % der Höhe: unter zwei Dritteln hält er den Nebenträger "
                  "nicht gegen Verdrehen, das braucht dann einen eigenen Halt.",
                  anteil=100.0 * self.h_S / self.h)]

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Ob Nägel, Hölzer und Einbau so sind, wie es das Datenblatt des Schuhs verlangt."),
                T("Der Hauptträger auf Verdrehen: der Nebenträger hängt nur an einer Seite."),
                T("Eine Kraft quer zum Nebenträger."),
                T("Die Hölzer neben dem Anschluss, auch die Querkraft im Nebenträger."),
                T("Ermüdung, Erdbeben und Brand."))

    def bausteine(self, wert: Datenblattwert, quelle: str) -> Formteilanschluss:
        return Formteilanschluss(
            wert is Datenblattwert.KENNZEICHNEND, quelle, (self.b, self.h),
            (Queranschluss("holz", T("der Nebenträger"), "h", None, self.z_o),
             Queranschluss("holz_2", T("der Hauptträger"), "h_2", self.o + self.h - self.z_u,
                           self.unten + self.z_o)), self.verstaerkt, gedrueckt=("holz_2",))

    def zeichnung(self) -> List[Sicht]:
        return formteil_bild.balkenschuh(self)

    def raumbild(self) -> Raumbild:
        return formteil_bild.schuh_im_raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "nebentraeger": {
        "zeilen": [
            [T("Lage"), T("er liegt auf dem Boden des Schuhs. Eine Last nach unten drückt ihn hinein, nur "
                          "eine, die abhebt, zieht an den Nägeln")],
            [T("Gegen Querzug"), T("eine Verstärkung gilt für beide Träger. Am Hauptträger braucht es sie, "
                                   "wo die Nägel über weniger als 70 % seiner Höhe reichen")],
        ],
    },
    "haupttraeger": {
        "zeilen": [
            hilfe.VERDREHEN,
            hilfe.BUENDIG,
            [T("Querzug"), T("die Nägel ziehen den Hauptträger nach unten. Je höher der oberste sitzt, "
                             "desto weniger reisst das Holz auf")],
        ],
    },
    "schuh": {
        "zeilen": [
            [T("Höhe"), T("mindestens zwei Drittel des Nebenträgers, sonst kann er sich im Schuh "
                          "verdrehen")],
            hilfe.WERT_IM_DATENBLATT,
            [T("Nach oben und längs"), T("viele Schuhe tragen auch dort etwas. Ohne Angabe bleibt es "
                                         "null, und eine solche Kraft bleibt offen")],
            [T("Datenblatt"), T("Produkt, Grösse und Nagelung gehören dazu: voll oder nur zum Teil genagelt "
                                "macht einen grossen Unterschied")],
        ],
    },
    "kombinationen": hilfe.KOMBINATIONEN_IN_DER_FUGE,
}


class Balkenschuh(ImHolz):
    """Ein Nebenträger (``holz``) im Schuh an einem Hauptträger (``holz_2``)."""

    WAS = T("Balkenschuh")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("verstaerkung", "wert", "datenblatt", "feuchteklasse")
    NACHWEISE = NACHWEISE
    MASSE = ("b", "h", "b_2", "h_2", "h_S")
    KRAEFTE = (Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.hebt),
               Kraftspalte(T("Zug am Schuh [kN]"), lambda w: sum(F for r, F in w.je_richtung if r is ZUG)))

    verstaerkung: Verstaerkung
    wert: Datenblattwert
    datenblatt: str

    @staticmethod
    def kraefte(V: float, N: float) -> Formteilkraefte:
        """V nach unten positiv am Nebenträger, N als Zug positiv."""
        return Formteilkraefte(
            tuple((r, F) for r, F in ((AB, V), (AUF, -V), (ZUG, N)) if F > NICHTS), max(-N, 0.0), V)

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        b.bausteine = b.form.bausteine(self.wert, self.datenblatt.strip())
        b.wirkungen = {k.kennung: self.kraefte(k.V.si, k.N.si) for k in self.kombinationen}
        b.hinweise = b.form.hinweise()

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        f: Form = b.form
        p.text(T("Nebenträger {b:.0f} × {h:.0f} mm aus {holz}, stirnseitig in einem Balkenschuh an einem "
                 "Hauptträger {b_2:.0f} × {h_2:.0f} mm aus {holz_2}. V und N wirken in der Fuge.",
                 b=f.b * 1e3, h=f.h * 1e3, holz=self.stoffe["holz"].name, b_2=f.b_2 * 1e3,
                 h_2=f.h_2 * 1e3, holz_2=self.stoffe["holz_2"].name))
        p.text(T("Der Schuh ist {h_S:.0f} mm hoch, seine Nägel sitzen {z_u:.0f} bis {z_o:.0f} mm über der "
                 "Unterkante des Nebenträgers.", h_S=f.h_S * 1e3, z_u=f.z_u * 1e3, z_o=f.z_o * 1e3))
        p.annahme(T("Es gilt, was der Anbieter des Schuhs vorgibt ({stelle}): seine Widerstände schliessen "
                    "Blech, Nägel und den Druck auf dem Boden des Schuhs ein.",
                    stelle=normstelle(regeln.REFERENZ_ANBIETER)))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        return [regeln.NUR_ANGEDEUTET]
