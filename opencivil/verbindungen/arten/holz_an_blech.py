"""
opencivil/verbindungen/arten/holz_an_blech.py -- ein Holz, das an Blechen hängt.

VERANTWORTUNG:
Was Schlitzblech (:mod:`.schlitzblech`) und Bleche aussen
(:mod:`.aussenbleche`) über das Holz hinaus (:mod:`.holzende`) teilen: die
Ränder der Bleche, ihre Bausteine und welches Blech wie viel bekommt.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, ClassVar, Dict, List, Optional, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import MM
from opencivil.core.latex import zahlformel
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld
from opencivil.material.holz import Holzart
from opencivil.verbindungen import nachweise as am_blech, nachweise_holz as am_holz
from opencivil.verbindungen.arten.holzende import TOLERANZ, Holzende, Holzverbindung
from opencivil.verbindungen.bausteine import (
    Bausteine, Blechschnitt, Lochblech, Schraubengruppe, Stiftanschluss, Wirkung, am_gelenk,
    risse_am_ende,
)
from opencivil.verbindungen.bauteil import Verbindungsbefund, Verbindungskombination
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.legende import am_meisten
from opencivil.verbindungen.mittel.stabduebel import blechanteil

#: So viele Lochdurchmesser bis zum Rand des Blechs, mindestens (nach Vorgabe,
#: wie bei den Schrauben des Stahlbaus).
BLECHRAND = 1.4


def randfelder() -> List[Feld]:
    """Die Ränder der Bleche."""
    return [Feld("e_x", "e_x", MM, T("Randabstand im Blech zu seinem Ende"), 0,
                 beschriftung=T("Ende des Blechs"), schritt=5),
            Feld("e_z", "e_z", MM, T("Randabstand im Blech oben und unten"), 0,
                 beschriftung=T("Rand oben, unten"), schritt=5)]


@dataclass(frozen=True)
class Blechende(Holzende):
    """Dazu die Bleche: ihre Dicke und ihre Ränder."""

    t: float
    e_x: float
    e_z: float

    BLECH: ClassVar[str] = ""
    """Wie ein Blech in den Nachweisen heisst."""

    @staticmethod
    def gemeinsam(w: SimpleNamespace, zahl: Any) -> Dict[str, Any]:
        return {**Holzende.gemeinsam(w, zahl), **{k: zahl(k) for k in ("t", "e_x", "e_z")}}

    @property
    def h_p(self) -> float:
        """Die Höhe der Bleche."""
        return self.bild.hoehe + 2.0 * self.e_z

    def zu_klein(self) -> Dict[str, float]:
        """Dazu die Ränder im Blech."""
        ab = BLECHRAND * self.stift.d_0
        return {**super().zu_klein(), **{kurz: ab for kurz, ist in (("e_x", self.e_x),
                                                                    ("e_z", self.e_z))
                                         if ist < ab - TOLERANZ}}

    def pruefen(self) -> List[str]:
        saetze = super().pruefen()
        for kurz, ab in self.zu_klein().items():
            if kurz in ("e_x", "e_z"):
                saetze.append(T("Der Abstand {zeichen} im Blech ist zu klein: mindestens {ab:.0f} "
                                "mm.", zeichen=kurz, ab=math.ceil(ab * 1e3 - 1e-6)))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        return (T("Wie die Bleche auf der anderen Seite befestigt sind."),
                T("Das Knicken der Bleche unter Druck."), *super().nicht_geprueft())

    @property
    def lochraster(self) -> Optional[float]:
        """Wo die Bleche Lochbleche sind: der Abstand ihrer Löcher."""
        return None

    @property
    def eindringung(self) -> Optional[float]:
        """Wie tief die Stifte von jeder Seite her im Holz stecken, wo sie nicht durchgehen."""
        return None

    def bausteine(self, holzart: Callable[[str], Holzart]) -> Bausteine:
        raster, d_0 = self.lochraster, self.stift.d_0
        # In einem Lochblech ist das nächste Loch näher als der nächste Nagel.
        bis = math.inf if raster is None else raster - d_0 / 2.0
        blech = Lochblech(self.BLECH, "p", "blech", self.t, min(self.e_x, bis), min(self.e_z, bis),
                          risse_am_ende(self.bild, self.e_x, self.h_p, self.bild.hoehe + self.e_z,
                                        raster), hoehe=self.h_p, raster=raster)
        holz = self.holz(holzart("holz"), dicke=self.lagen.dicke, geschlitzt=self.GESCHLITZT,
                         eindringung=self.eindringung)
        schnitt = Blechschnitt("blech", self.t, self.h_p,
                               loecher=None if raster is None else (d_0, raster))
        return Bausteine(gruppen=(Schraubengruppe(self.stift, self.bild, (blech,)),),
                         schnitte=(schnitt,),
                         stifte=Stiftanschluss(self.stift, self.bild, self.lagen, (holz,)))

    GESCHLITZT: ClassVar[bool] = False
    """Ob das Holz Schlitze hat."""

    def wirkung(self, k: Verbindungskombination, je_blech: float) -> Wirkung:
        """
        Dasselbe, und was davon das Blech mit dem Anteil ``je_blech`` bekommt:
        in seinen Löchern und am Gelenk.
        """
        s = self.kraefte(k)
        schrauben, naht = (Schnittkraefte(*(je_blech * x for x in teil))
                           for teil in (s, s._replace(M=k.M.si + k.N.si * self.versatz)))
        return Wirkung((schrauben,), naht, am_gelenk(schrauben, naht), holz=s)


class HolzAnBlech(Holzverbindung):
    """Ein Holz an Blechen -- ``stoffe`` je Rolle: ``holz`` und ``blech``."""

    MASSE = (*Holzverbindung.MASSE, "t")

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Blechende = b.form
        b.bausteine = f.bausteine(self.holzart)
        alle = [am_holz.stifttrag(b.bausteine.stifte, am_holz.rohdichte(e), k)
                for kombination in self.kombinationen
                for k in f.bild.kraefte(f.kraefte(kombination)) if k.F > am_blech.NICHTS]
        b.je_blech = blechanteil(f.lagen, alle) if alle else 1.0 / f.lagen.bleche
        b.wirkungen = {k.kennung: f.wirkung(k, b.je_blech) for k in self.kombinationen}
        b.hinweise = self._hinweise(f)

    def _hinweise(self, f: Any) -> List[str]:
        saetze = super()._hinweise(f)
        if min(f.rand_oben, f.rand_unten) < f.e_z - TOLERANZ:
            saetze.insert(0, T("Das Blech ist höher als das Holz und steht daraus vor."))
        return saetze

    def legende(self, b: Verbindungsbefund) -> List[str]:
        saetze = [T("Der Hebelarm vom Gelenk zu den Stiften ist {z}.",
                    z=zahlformel("z", b.form.z, MM, b.form.z_stellen))]
        werte = am_meisten(self, b, lambda w: w.holz)
        if werte:
            saetze.append(T("Am meisten bekommt ein Stift in «{name}»: {F}, mit {M} in allen "
                            "zusammen.", **werte))
        return saetze
