"""
opencivil/verbindungen/arten/lochblech.py -- ein Holz zwischen zwei Lochblechen, genagelt.

VERANTWORTUNG:
Das Ende eines Holzes mit je einem gleichen Lochblech auf beiden Seiten und
Rillennägeln, die nur durch das Blech gehen und im Holz stecken bleiben. Jedes
Blech bekommt die Hälfte. Was es mit den Blechen aussen teilt, auch wo die
Kräfte gelten, steht in :mod:`.holz_an_blech` und :mod:`.holzende`; der Nagel
in :mod:`opencivil.verbindungen.mittel.nagel`.

DIE LÖCHER:
Ein Lochblech hat überall Löcher, auch wo kein Nagel steckt. Jeder Schnitt und
jede Risslinie zählt sie alle: von ihrer Länge bleibt das 1 − d_0/a_L-Fache.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, List, Mapping, Optional

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import MM
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.verbindungen import nachweise as am_blech, nachweise_nagel as am_holz
from opencivil.verbindungen.arten import holz_bild
from opencivil.verbindungen.arten.genagelt import GenagelteForm, MitNaegeln, nagelfelder
from opencivil.verbindungen.arten.holz_an_blech import Blechende, HolzAnBlech, randfelder
from opencivil.verbindungen.arten.holzende import TOLERANZ, holzfelder, regelfelder
from opencivil.verbindungen.mittel import nagel
from opencivil.verbindungen.mittel.nagel import Bohrung, Nagel, Nagelgroesse, Nagellagen
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht


class Nagelabstand(Wahl):
    """Woher die Abstände der Nägel kommen."""

    REGEL = ("regel", beschriftung(T("Regelabstände")),
             T("Die kleinsten der SIA 265, aufgerundet auf ein Lochraster von 20 mm"))
    EIGENE = ("eigene", beschriftung(T("Eigene Abstände")),
              T("Frei, ab den Mindestabständen der SIA 265"))


def _abstaende(groesse: Nagelgroesse, bohrung: Bohrung, abstaende: Nagelabstand) -> List[Feld]:
    return regelfelder(nagel.regelabstaende(groesse.d, bohrung), abstaende is Nagelabstand.REGEL,
                       bohrung.abstandstabelle)


def _bleche() -> List[Feld]:
    return [Feld("t", "t", MM, T("Dicke eines Blechs"), 1, beschriftung=T("Blechdicke"), schritt=0.5),
            Feld("d_0", "d_0", MM, T("Durchmesser der Löcher im Blech"), 1,
                 beschriftung=T("Lochdurchmesser"), schritt=0.5),
            Feld("raster", "a_L", MM, T("Abstand der Löcher im Blech, in beiden Richtungen"), 0,
                 beschriftung=T("Lochraster"), schritt=5,
                 hinweis=T("Das Blech hat überall Löcher, auch wo kein Nagel steckt")),
            *randfelder()]


#: Die Zahlen der Nägel.
VORGABEN_NAEGEL = (
    Gruppe(T("Nägel"), nagelfelder),
    Gruppe(T("Abstände der Nägel"), _abstaende, nach=("groesse", "bohrung", "abstaende")),
)

#: Die Zahlen des Holzes und der Bleche.
VORGABEN_ANSCHLUSS = (
    Gruppe(T("Holz"), holzfelder, nach=("lage", "verstaerkung")),
    Gruppe(T("Lochbleche"), _bleche),
)


@dataclass(frozen=True)
class Form(GenagelteForm, Blechende):
    """Die Masse des Anschlusses in m."""

    stift: Nagel
    lagen: Nagellagen
    raster: float

    BLECH = T("Blech")

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Genagelt.WAHLEN`) und je Feld seiner Zahl in SI."""
        w = SimpleNamespace(**wahlen)
        return cls(stift=Nagel(w.groesse, zahl("l"), zahl("d_0"), w.bohrung),
                   lagen=Nagellagen(zahl("b"), zahl("t")), **cls.gemeinsam(w, zahl), u=zahl("u"),
                   raster=zahl("raster"))

    @property
    def lochraster(self) -> Optional[float]:
        return self.raster

    @property
    def eindringung(self) -> Optional[float]:
        return self.stift.l - self.t

    # -- Ob sie geht --------------------------------------------------------

    def pruefen(self) -> List[str]:
        """Dazu, ob die Nägel in das Lochblech passen."""
        mm, d = 1e3, self.stift.d
        saetze = []
        if self.stift.d_0 < d - TOLERANZ:
            saetze.append(T("Das Loch im Blech ist kleiner als der Nagel: {loch:.1f} statt "
                            "mindestens {d:.1f} mm.", loch=self.stift.d_0 * mm, d=d * mm))
        if self.raster <= self.stift.d_0 + TOLERANZ:
            return [*saetze, T("Das Lochraster muss grösser sein als ein Loch.")]
        return saetze + super().pruefen()

    def neben_dem_raster(self) -> List[str]:
        """Welche Abstände der Nägel kein Vielfaches des Lochrasters sind."""
        heraus = []
        for kurz, zahl, ist in (("a_1", self.bild.spalten, self.bild.p_2),
                                ("a_2", self.bild.reihen, self.bild.p_1)):
            teil = ist / self.raster
            if zahl > 1 and not math.isclose(teil, max(round(teil), 1), abs_tol=1e-6):
                heraus.append(kurz)
        return heraus

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt."""
        return holz_bild.bild_genagelt(self)

    def raumbild(self) -> Raumbild:
        return holz_bild.raum_genagelt(self)


class Genagelt(MitNaegeln, HolzAnBlech):
    """Ein Holz zwischen zwei Lochblechen."""

    WAS = T("Lochbleche")
    WAHLEN = (*HolzAnBlech.WAHLEN, "bohrung")
    VORGABEN = (*VORGABEN_NAEGEL, *VORGABEN_ANSCHLUSS)
    FORM = Form
    MASSE = (*HolzAnBlech.MASSE, "l")
    NACHWEISE = (*am_holz.NACHWEISE, am_blech.Lochleibung, am_blech.Lochriss, am_blech.Blechspannung)

    def _hinweise(self, f: Form) -> List[str]:
        saetze = super()._hinweise(f)
        for kurz in f.neben_dem_raster():
            saetze.append(T("Der Abstand {zeichen} trifft das Lochraster von {raster:.0f} mm nicht.",
                            zeichen=kurz, raster=f.raster * 1e3))
        return saetze

    def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        p.text(T("{holz}, {b:.0f} × {h:.0f} mm, zwischen zwei Lochblechen von {t:.1f} mm, auf jeder "
                 "Seite mit {n} Rillennägeln {nagel}.", holz=self.stoffe["holz"].name, b=f.b * 1e3,
                 h=f.h * 1e3, t=f.t * 1e3, n=f.bild.anzahl, nagel=f.stift.name))

    def annahme(self) -> str:
        stelle = normstelle(nagel.REFERENZ_NAGEL)
        return (T("Das Holz ist vorgebohrt. In den Fugen liegt der volle Schaft, und die Nägel haben "
                  "mindestens 600 N/mm² Zugfestigkeit und auf 8 Durchmessern Rillen ({stelle}).",
                  stelle=stelle) if self.bohrung.vorgebohrt else
                T("Die Nägel sind ohne Vorbohrung eingeschlagen, rechtwinklig zur Faser. Sie haben "
                  "mindestens 600 N/mm² Zugfestigkeit und auf 8 Durchmessern Rillen ({stelle}).",
                  stelle=stelle))
