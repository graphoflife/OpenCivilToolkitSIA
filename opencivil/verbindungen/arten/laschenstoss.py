"""
opencivil/verbindungen/arten/laschenstoss.py -- zwei Hölzer, mit Laschen aus Holz gestossen.

VERANTWORTUNG:
Ein Stab, in der Länge gestossen: beide Enden liegen zwischen zwei gleichen
Laschen aus Holz, Bolzen gehen durch alle drei. Der Stoss ist um seine Mitte
gleich, darum genügt eine Seite. Was er mit den Blechen teilt, steht in
:mod:`.holzende`.

DIE KRÄFTE:
V, N und M gelten in der Mitte des Stosses. Jede Lasche bekommt die Hälfte.
Ihr Hirnholz liegt auf der anderen Seite der Bolzen: von dort aus gesehen
zeigt V in die andere Richtung. Drücken die Stäbe in der Mitte aufeinander,
zählt das nicht: alles geht über die Bolzen.

DIE LASCHEN:
Sie sind so hoch wie der Stab und liegen mit ihm bündig. Die Bolzen drücken an
der Fuge auf sie, nicht in ihrer Achse; das biegt sie quer (SIA 265:2012,
6.1.1.10), mit der halben Dicke als Hebelarm -- der Hebelarm ist nach Vorgabe,
nicht nachgeschlagen.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, List, Mapping, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import MM
from opencivil.core.latex import zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.material.holz import Holzart
from opencivil.verbindungen import hilfe, nachweise_holz as am_holz
from opencivil.verbindungen.arten import holz_bild
from opencivil.verbindungen.arten.holzende import (
    Holzende, Stiftlage, Verstaerkung, querschnitt_und,
)
from opencivil.verbindungen.arten.mit_bolzen import (
    REFERENZ_LOCHSPIEL, VORGABEN_BOLZEN, MitBolzen, bolzen,
)
from opencivil.verbindungen.bausteine import Bausteine, Stiftanschluss
from opencivil.verbindungen.legende import am_meisten
from opencivil.verbindungen.mittel.holz_an_holz import Laschenlagen
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht


def _stab(lage: Stiftlage, verstaerkung: Verstaerkung) -> List[Feld]:
    return querschnitt_und(
        Feld("u", "u", MM, T("Von der Mitte des Stosses bis zum Hirnholz"), 0,
             beschriftung=T("Mitte bis Hirnholz"), schritt=5,
             hinweis=T("Die halbe Fuge zwischen den Stäben, null, wo sie sich berühren")),
        lage, verstaerkung)


def _laschen() -> List[Feld]:
    return [Feld("t_L", "t_L", MM, T("Dicke einer Lasche"), 0, beschriftung=T("Dicke einer Lasche"),
                 schritt=10)]


#: Die Zahlen des Stabs und der Laschen.
VORGABEN_ANSCHLUSS = (
    Gruppe(T("Stab"), _stab, nach=("lage", "verstaerkung")),
    Gruppe(T("Laschen"), _laschen),
)


@dataclass(frozen=True)
class Form(Holzende):
    """Die Masse einer Seite des Stosses in m."""

    lagen: Laschenlagen

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Laschenstoss.WAHLEN`) und je Feld seiner Zahl in SI."""
        w = SimpleNamespace(**wahlen)
        return cls(stift=bolzen(w), lagen=Laschenlagen(zahl("t_L"), zahl("b")),
                   **cls.gemeinsam(w, zahl), u=zahl("u"))

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Das Knicken der Laschen unter Druck."), *super().nicht_geprueft())

    def bausteine(self, holzart: Callable[[str], Holzart]) -> Bausteine:
        t = self.lagen.t_1
        lasche = self.holz(holzart("holz_2"), dicke=t, rolle="holz_2", ort=T("eine Lasche"),
                           anteil=0.5, gegenueber=True, ausmitte=t / 2.0, weiter=self.a_3 + self.u)
        stab = self.holz(holzart("holz"), dicke=self.lagen.t_2, ort=T("der Stab"))
        return Bausteine(gruppen=(), schnitte=(), stifte=Stiftanschluss(
            self.stift, self.bild, self.lagen, (lasche, stab)))

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt der einen Seite."""
        return holz_bild.bild_laschen(self)

    def raumbild(self) -> Raumbild:
        return holz_bild.raum_laschen(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "holz": {
        "zeilen": [
            [T("Mitte des Stosses"), T("dort gelten V, N und M. Bis zu den Bolzen kommt das Moment "
                                       "V · z dazu. Gerechnet ist eine Seite, die andere ist "
                                       "gleich")],
            *hilfe.HOLZENDE["zeilen"][1:],
        ],
    },
    "laschen": {
        "zeilen": [
            [T("Was"), T("zwei gleiche Laschen aus Holz, so hoch wie der Stab, je eine auf jeder "
                         "Seite. Jede bekommt die Hälfte")],
            [T("Üblich"), T("je halb so dick wie der Stab. Unter Zug braucht es oft mehr: die "
                            "Bolzen ziehen an der Innenseite der Lasche und biegen sie")],
        ],
    },
    "bolzen": hilfe.BOLZEN,
    "abstaende": hilfe.STIFTABSTAENDE,
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte in der Mitte des Stosses")],
            ["V", T("die Querkraft, positiv, wenn sie mit dem Hebelarm z Zug unten macht")],
            ["N", T("die Normalkraft, Zug ist positiv. Auch ein Druck geht ganz über die Bolzen, "
                    "nicht von Stab zu Stab")],
            ["M", T("ein Moment, positiv mit Zug unten")],
            hilfe.KOMBINATIONEN_AM_HOLZ["zeilen"][-1],
        ],
    },
}


class Laschenstoss(MitBolzen):
    """Ein Stab zwischen zwei Laschen -- ``stoffe`` je Rolle: ``holz`` und, für die Laschen, ``holz_2``."""

    WAS = T("Laschenstoss")
    HILFE = HILFE
    VORGABEN = (*VORGABEN_BOLZEN, *VORGABEN_ANSCHLUSS)
    FORM = Form
    MASSE = (*MitBolzen.MASSE, "t_L")
    NACHWEISE = am_holz.MIT_BOLZEN
    HEBELARM = T("Hebelarm von der Mitte des Stosses zu den Bolzen")
    STEIFIGKEIT = T("Einer Seite, mit der Holzfeuchte – der ganze Stoss ist halb so steif")

    def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        p.text(T("{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Laschen aus {lasche} von {t:.0f} mm, "
                 "auf jeder Seite des Stosses mit {n} Bolzen {bolzen} {klasse}.",
                 holz=self.stoffe["holz"].name, b=f.b * 1e3, h=f.h * 1e3,
                 lasche=self.stoffe["holz_2"].name, t=f.lagen.t_1 * 1e3, n=f.bild.anzahl,
                 bolzen=f.stift.name, klasse=self.klasse.value))
        self.schlupf_schreiben(p)

    def annahme(self) -> str:
        return T("Stab und Laschen sind miteinander gebohrt, 1 mm grösser als der Bolzen ({stelle}). "
                 "In den Fugen liegt der glatte Schaft, unter Kopf und Mutter je eine "
                 "Unterlagsscheibe. Dass die Stäbe aufeinander drücken, zählt nicht.",
                 stelle=normstelle(REFERENZ_LOCHSPIEL))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        saetze = [T("Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu "
                    "den Bolzen ist {z}.", z=zahlformel("z", b.form.z, MM, b.form.z_stellen))]
        werte = am_meisten(self, b, lambda w: w.holz)
        if werte:
            saetze.append(T("Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen auf "
                            "einer Seite.", **werte))
        return saetze
