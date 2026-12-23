"""
opencivil/verbindungen/arten/auflage.py -- woran ein Träger geschraubt ist, und ob dort Platz ist.

VERANTWORTUNG:
Der Flansch oder der Steg des tragenden Bauteils, an den ein Kopf des
Trägers geschraubt ist, mit zwei Spalten Schrauben beidseits des Trägerstegs:
seine Dicke, wie er in den Nachweisen heisst und ob die Schrauben in ihm
Platz haben. Stirnplatte und Winkelanschluss teilen sich, was hier steht.

EINHEITEN:
SI-Basis; die Masse der Profile kommen in mm.
"""

from __future__ import annotations

from typing import Any, List

from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.wahl import Wahl
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen import nachweise as pruefungen
from opencivil.verbindungen.arten.traegerende import TOLERANZ
from opencivil.verbindungen.mittel.schraube import TABELLE_17, Schraube

#: Von der Achse einer Schraube bis zum Rand ihrer Mutter über die Ecken, als
#: Teil des Schraubendurchmessers.
HALBE_MUTTER = 0.9


class Auflage(Wahl):
    """Woran der Kopf des Trägers geschraubt ist."""

    STUETZENFLANSCH = ("stuetzenflansch", beschriftung(T("Flansch der Stütze")),
                       T("Die Schrauben sitzen beidseits des Stegs der Stütze"))
    STUETZENSTEG = ("stuetzensteg", beschriftung(T("Steg der Stütze")),
                    T("Der Träger liegt zwischen den Flanschen der Stütze"))
    TRAEGERSTEG = ("traegersteg", beschriftung(T("Steg eines Hauptträgers")),
                   T("Der Träger liegt zwischen den Flanschen des Hauptträgers"))

    @property
    def am_steg(self) -> bool:
        return self is not Auflage.STUETZENFLANSCH

    @property
    def blech(self) -> str:
        """Das Blech, an dem geschraubt wird, wie es in den Nachweisen heisst."""
        return {Auflage.STUETZENFLANSCH: T("Flansch der Stütze"),
                Auflage.STUETZENSTEG: T("Steg der Stütze"),
                Auflage.TRAEGERSTEG: T("Steg des Hauptträgers")}[self]

    def dicke(self, tragend: Profil) -> float:
        """Die Dicke des Flanschs oder Stegs, m."""
        return tragend.masse["t_w" if self.am_steg else "t_f"] * 1e-3

    def neben_dem_steg(self, tragend: Profil, d: float) -> float:
        """Wie weit eine Schraube von der Achse einer Stütze weg muss, damit ihre Mutter flach liegt."""
        m = tragend.masse
        return 0.0 if self.am_steg else (m["t_w"] / 2.0 + m["r"]) * 1e-3 + HALBE_MUTTER * d

    def rand(self, tragend: Profil, w: float, schraube: Schraube) -> List[str]:
        """Ob im Flansch einer Stütze neben den Spalten, um ``w`` auseinander, genug Rand bleibt."""
        mm, rand = 1e3, tragend.masse["b"] * 1e-3 / 2.0 - w / 2.0
        ab = schraube.groesse.mindest.e_2 * 1e-3
        if self.am_steg or rand >= ab - TOLERANZ:
            return []
        return [T("Im Flansch des {profil} bleiben neben den Schrauben {rand:.0f} mm bis zum Rand, "
                  "nötig sind {ab:.0f} mm ({stelle}).", profil=tragend.name, rand=rand * mm,
                  ab=ab * mm, stelle=normstelle(TABELLE_17))]

    def nicht_geprueft(self) -> List[str]:
        """Was am tragenden Bauteil offen bleibt, je ein Satz."""
        saetze = [T("Der Hauptträger selbst, auch seine Verdrehung durch den einseitigen "
                    "Anschluss.") if self is Auflage.TRAEGERSTEG
                  else T("Die Stütze selbst, auch ihr Moment aus dem Anschluss neben ihrer Achse.")]
        if self.am_steg:
            saetze.append(T("Ein zweiter Träger auf der anderen Seite des Stegs: der Steg bekommt "
                            "dann beide Querkräfte."))
        return saetze


def gebraucht(alle: List[pruefungen.Verbindungsnachweis],
              verbindung: Any) -> List[pruefungen.Verbindungsnachweis]:
    """
    Von den Nachweisen eines Trägers an einer Auflage die, die etwas zu sagen
    haben: die Normalkraft nur, wo eine Kombination sie so hat, dass sie etwas
    biegt, den Rest des Trägers nur, wo er ausgeklinkt ist.
    """
    biegt = any(k.N.si > pruefungen.NICHTS
                or verbindung.anschluss.am_steg and k.N.si < -pruefungen.NICHTS
                for k in verbindung.kombinationen)
    weg = [n for n, da in ((pruefungen.Stirnkraft, biegt),
                           (pruefungen.Ausklinkung, verbindung.ausklinkung.schneidet)) if not da]
    return [n for n in alle if type(n) not in weg]
