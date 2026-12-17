"""
opencivil/erdbeben/standort.py -- der Standort im Erdbeben nach SIA 261:2020, 16.2 und 16.3.

VERANTWORTUNG:
Zone, Baugrundklasse und Bauwerksklasse: die drei Wahlen, ihre Zahlen aus
der Norm und wie sie in eine Herleitung gehen (:meth:`Standort.schreiben`)
-- einmal fuer alle, die mit dem Erdbeben rechnen: das Gebaeude nach dem
Ersatzkraftverfahren (:mod:`.ersatzkraft`), die Boeschung
(:mod:`opencivil.boeschung.erdbeben`) und die Querlast einer Wand aus
Mauerwerk (:mod:`opencivil.mauerwerk.querlast`). Boeschung und Wand
brauchen davon dasselbe Produkt gamma_f * a_gd * S
(:attr:`Standort.beschleunigung`), das Gebaeude dazu die Eckperioden des
Spektrums (:attr:`Baugrundklasse.werte`).

Bis 2026-12-11 standen die Wahlen im Ersatzkraftverfahren, und jede der
drei Rechnungen schrieb a_gd, S und gamma_f selbst ins Protokoll -- die
Wand mit eigenen Verweisen und ohne die Wahl im Titel.

QUELLE:
SIA 261:2020, 16.2.1.2 (a_gd je Zone), 16.2.2 mit Tabelle 24 (die
Baugrundklassen, S und die Eckperioden) und 16.3 mit Tabelle 25 (die
Bauwerksklassen und ihr gamma_f fuer die Tragsicherheit).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

from opencivil.core.einheiten import EINHEITSLOS, M_PRO_S2, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert

SIA = "SIA 261:2020"
ZIFFER_ZONE = f"{SIA}, 16.2.1.2"
ZIFFER_BAUGRUND = f"{SIA}, 16.2.2, Tabelle 24"
ZIFFER_BWK = f"{SIA}, 16.3, Tabelle 25"


class Erdbebenzone(Wahl):
    """Die Zone des Standorts (16.2.1) -- sie gibt die Bodenbeschleunigung a_gd."""

    Z1A = "Z1a"
    Z1B = "Z1b"
    Z2 = "Z2"
    Z3A = "Z3a"
    Z3B = "Z3b"

    @property
    def a_gd(self) -> float:
        """Der Bemessungswert der Bodenbeschleunigung in m/s² (16.2.1.2)."""
        return _A_GD[self]

    @property
    def erklaerung(self) -> str:
        return T("Zone {self.value}: a_gd = {self.a_gd:.1f} m/s²", self=self)


_A_GD = {Erdbebenzone.Z1A: 0.6, Erdbebenzone.Z1B: 0.8, Erdbebenzone.Z2: 1.0,
         Erdbebenzone.Z3A: 1.3, Erdbebenzone.Z3B: 1.6}


@dataclass(frozen=True)
class Spektrumwerte:
    """Was eine Baugrundklasse dem Spektrum gibt (Tabelle 24): S, und T_B, T_C, T_D in s."""

    S: float
    T_B: float
    T_C: float
    T_D: float


class Baugrundklasse(Wahl):
    """
    Die Klasse des Baugrunds (16.2.2, Tabelle 24). Klasse F gibt es hier
    nicht: dort braucht es eine spektrale Standortstudie (16.2.2.2).
    """

    A = "A"
    B = "B"
    C = "C"
    D = "D"
    E = "E"

    @property
    def werte(self) -> Spektrumwerte:
        return _SPEKTRUM[self]

    @property
    def erklaerung(self) -> str:
        """Der Baugrund der Klasse, kurz und in eigenen Worten -- fuer den Titel des Schalters."""
        return _BAUGRUND[self]


_SPEKTRUM = {Baugrundklasse.A: Spektrumwerte(1.00, 0.07, 0.25, 2.0),
             Baugrundklasse.B: Spektrumwerte(1.20, 0.08, 0.35, 2.0),
             Baugrundklasse.C: Spektrumwerte(1.45, 0.10, 0.40, 2.0),
             Baugrundklasse.D: Spektrumwerte(1.70, 0.10, 0.50, 2.0),
             Baugrundklasse.E: Spektrumwerte(1.70, 0.09, 0.25, 2.0)}

_BAUGRUND = {
    Baugrundklasse.A: T("Fels, darüber höchstens 5 m Lockergestein"),
    Baugrundklasse.B: T("sehr dichter Kies oder Sand, sehr steifer Ton – einige zehn Meter "
                        "mächtig"),
    Baugrundklasse.C: T("dichter bis mitteldichter Kies oder Sand, steifer Ton – mächtig"),
    Baugrundklasse.D: T("lockere bis mitteldichte oder weiche bis steife Ablagerungen"),
    Baugrundklasse.E: T("5 bis 20 m Lockergestein wie C oder D über steiferem Grund"),
}


class Bauwerksklasse(Wahl):
    """Die Bauwerksklasse (16.3, Tabelle 25) -- sie gibt den Bedeutungsbeiwert gamma_f."""

    I = "I"  # noqa: E741 -- so heisst die Klasse
    II = "II"
    III = "III"

    @property
    def gamma_f(self) -> float:
        """Der Bedeutungsbeiwert fuer die Tragsicherheit."""
        return {Bauwerksklasse.I: 1.0, Bauwerksklasse.II: 1.2, Bauwerksklasse.III: 1.5}[self]

    @property
    def erklaerung(self) -> str:
        return {
            Bauwerksklasse.I: T("Wohn-, Büro- und Gewerbebauten, Industrie, Parkhäuser – alle "
                                "übrigen Bauwerke"),
            Bauwerksklasse.II: T("grössere Gebäude, viele Personen, Schulen, Spitäler ohne "
                                 "lebenswichtige Aufgabe"),
            Bauwerksklasse.III: T("lebenswichtige Infrastruktur: Akutspitäler, Feuerwehr, "
                                  "Versorgung"),
        }[self]


@dataclass(frozen=True)
class Standort:
    """Was am Standort eines Bauwerks im Erdbeben gewaehlt ist -- die Zahlen geben die Wahlen."""

    zone: Erdbebenzone
    baugrund: Baugrundklasse
    bauwerksklasse: Bauwerksklasse

    @property
    def beschleunigung(self) -> float:
        """gamma_f * a_gd * S in m/s² -- der Teil der Ersatzkraft, den der Standort gibt."""
        return self.bauwerksklasse.gamma_f * self.zone.a_gd * self.baugrund.werte.S

    def schreiben(self, p: Protokoll, zw: Zwischenwerte, vorsilbe: str = "") -> Dict[str, Wert]:
        """
        a_gd, S und gamma_f als Werte ins Protokoll, je mit der Wahl, die sie
        gibt, und ihrer Stelle in der Norm -- fuer die Formel, die sie
        braucht, unter ``a_gd``, ``S`` und ``gamma_f``. ``vorsilbe`` haelt
        ihre Namen auseinander, wo eine Rechnung mehr als einen Standort
        schreibt, etwa je Querlast einer Wand.
        """
        werte = {
            "a_gd": zw.wert(f"{vorsilbe}a_gd", "a_{gd}", Groesse(self.zone.a_gd, M_PRO_S2), 1,
                            T("Bemessungswert der Bodenbeschleunigung")),
            "S": zw.wert(f"{vorsilbe}S", "S", Groesse(self.baugrund.werte.S, EINHEITSLOS), 2,
                         T("Bodenparameter")),
            "gamma_f": zw.wert(f"{vorsilbe}gamma_f", r"\gamma_f",
                               Groesse(self.bauwerksklasse.gamma_f, EINHEITSLOS), 1,
                               T("Bedeutungsbeiwert")),
        }
        p.wert(werte["a_gd"], titel=T("Erdbebenzone {zone}", zone=self.zone.value),
               referenz=ZIFFER_ZONE)
        p.wert(werte["S"], titel=T("Baugrundklasse {klasse}", klasse=self.baugrund.value),
               referenz=ZIFFER_BAUGRUND)
        p.wert(werte["gamma_f"], titel=T("Bauwerksklasse {klasse}", klasse=self.bauwerksklasse.value),
               referenz=ZIFFER_BWK)
        return werte
