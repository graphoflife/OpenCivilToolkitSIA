"""
opencivil/core/bereich.py -- wo eine Zahl liegen muss.

VERANTWORTUNG:
Ein :class:`Bereich` sagt von einer Zahl, die jemand eingibt, wie sie heisst,
in welcher Einheit sie gemeint ist und wo sie liegen muss -- und mit welchem
Satz er sie abweist (:meth:`Bereich.grund`). Derselbe Bereich beschreibt das
Feld eines Eintrags (:func:`opencivil.projekt.felder.bereich`), den Kennwert
eines Baustoffs, das Mass einer Vorlage
(:class:`opencivil.querschnitt.vorlagen.Mass`) und den Kennwert eines
Stabquerschnitts von Hand (:class:`opencivil.stabwerk.stabquerschnitt.Kennwert`).
Die Oberflaeche bekommt von jedem dieselbe Angabe (:meth:`Bereich.angabe`)
und weist eine Zahl schon am Feld mit dem Satz ab, der sonst beim Rechnen
kaeme.

Bis 2026-11-20 stand er bei den Feldern des Projekts, und die Vorlagen
prueften ihre Masse selbst: mit eigenen Saetzen, und die Oberflaeche mit
eigenen Mindestwerten -- 1 in der Querschnittsanalyse, 0 im Balkensystem.
"""

from __future__ import annotations

import dataclasses
import math
from typing import Any, Dict, Optional, Tuple

from opencivil.core.einheiten import Einheit
from opencivil.core.sprache import T, aufgezaehlt

#: Was eine Grenze verlangt, je Art, mit ihrer Zahl.
_GRENZEN = (("ueber", lambda g: T("grösser als {grenze}", grenze=g)),
            ("ab", lambda g: T("mindestens {grenze}", grenze=g)),
            ("unter", lambda g: T("kleiner als {grenze}", grenze=g)),
            ("bis", lambda g: T("höchstens {grenze}", grenze=g)))


@dataclasses.dataclass(frozen=True)
class Bereich:
    """
    Wo eine Zahl liegen muss -- jede Grenze darf fehlen, ``ueber`` und
    ``unter`` schliessen die Grenze aus, ``ab`` und ``bis`` ein.
    """

    heisst: str
    """Wie die Zahl in der Meldung heisst -- wie an der Maske: «Dicke h»."""

    einheit: Optional[Einheit] = None
    ueber: Optional[float] = None
    ab: Optional[float] = None
    bis: Optional[float] = None
    unter: Optional[float] = None

    bis_feld: Optional[str] = None
    """
    Ein Feld desselben Eintrags, dessen Zahl diese nicht uebersteigen darf:
    α_min nicht ueber α_max. Die Regel steht so einmal, beim kleineren Feld
    (:meth:`grund_gegen`). Gefragt wird sie vor dem Rechnen und an beiden
    Feldern, bevor sie eine Zahl nehmen (``eintrag_pruefen`` im Dienst).
    """

    bis_faktor: float = 1.0
    """
    Das Wievielfache der Zahl von :attr:`bis_feld` diese hoechstens ist: der
    Durchmesser eines Kopfbolzenduebels ein Viertel seiner Laenge. Sonst eins.
    """

    bis_offen: bool = False
    """
    Ob die Grenze von :attr:`bis_feld` ausgeschlossen ist: die Breite einer
    Rippe unten muss kleiner sein als ihr Abstand, gleich stiessen die
    Rippen aneinander (:func:`~opencivil.projekt.felder.bereich`, ``unter_feld``).
    """

    quer_zu: Optional[Tuple[str, float]] = None
    """
    Ein Feld desselben Eintrags mit einem Winkel in Grad, und um wie viel
    Grad dieser hier mindestens von ihm abweicht -- als Linie: 180° weiter
    ist dieselbe. Die zwei Richtungen einer Deckenplatte etwa liegen
    mindestens 5° auseinander, sonst trügen sie kaum anders als eine. Wie
    bei :attr:`bis_feld` steht die Regel einmal, an einem der beiden
    Felder (:meth:`grund_quer`).
    """

    def grund(self, wert: float, text: Optional[str] = None) -> str:
        """
        Was an ``wert`` nicht geht, als Satz mit Punkt -- leer, wenn er im
        Bereich liegt. ``text``: wie die Zahl dasteht, wo sie nicht als
        Kommazahl eingegeben ist -- «-1/3» (:func:`~opencivil.projekt.felder.bruchfeld`).
        """
        if ((self.ueber is None or wert > self.ueber) and (self.ab is None or wert >= self.ab)
                and (self.bis is None or wert <= self.bis)
                and (self.unter is None or wert < self.unter)):
            return ""
        return T("{heisst} {verlangt}, angegeben ist {zahl}.", heisst=self.heisst,
                 verlangt=self.verlangt, zahl=self.zahl(wert) if text is None else text)

    def grund_ganz(self, wert: float) -> str:
        """
        Der Satz, wenn ein Feld fuer ganze Zahlen eine Kommazahl bekommt:
        «α_min muss eine ganze Zahl sein, angegeben ist 37.5°». Fuer die
        Vorlage eines Querschnitts und fuer den Leser eines Eintrags, den
        auch das Zahlenfeld fragt -- dort stand bis 2026-12-11 die Kennung,
        «'alpha_min' muss …».
        """
        return T("{heisst} muss eine ganze Zahl sein, angegeben ist {zahl}.", heisst=self.heisst,
                 zahl=self.zahl(wert))

    @property
    def verlangt(self) -> str:
        """Was die Grenzen verlangen: «muss grösser als null sein»."""
        grenzen = [(art, satz, getattr(self, art)) for art, satz in _GRENZEN
                   if getattr(self, art) is not None]
        if [(art, g) for art, _, g in grenzen] == [("ab", 0.0)]:
            return T("kann nicht negativ sein")
        return T("muss {grenzen} sein", grenzen=aufgezaehlt(
            [satz(T("null") if g == 0.0 else self.zahl(g)) for _, satz, g in grenzen]))

    def grund_gegen(self, wert: Optional[float], anderer: Bereich,
                    grenze: Optional[float]) -> str:
        """
        Was :attr:`bis_feld` verletzt -- die Zahl ueber der des anderen
        Feldes, ``anderer`` --, als Satz mit Punkt; leer, wenn nichts: «α_min
        darf nicht grösser sein als α_max», mit einem Faktor «… als 0.25 ·
        Länge h_D». Bis 2026-12-11 gab es den Satz auch vom anderen Feld
        aus, fuer die Maske, die selbst pruefte.
        """
        if wert is None or grenze is None:
            return ""
        oben = self.bis_faktor * grenze
        if not (wert > oben or (self.bis_offen and wert == oben)):
            return ""
        grenze_ = (anderer.heisst if self.bis_faktor == 1.0
                   else T("{faktor:g} · {heisst}", faktor=self.bis_faktor, heisst=anderer.heisst))
        werte = {"heisst": self.heisst, "grenze": grenze_, "a": self.zahl(wert),
                 "b": anderer.zahl(grenze)}
        if self.bis_offen:
            return T("{heisst} muss kleiner sein als {grenze}, angegeben sind {a} und {b}.",
                     **werte)
        return T("{heisst} darf nicht grösser sein als {grenze}, angegeben sind {a} und {b}.",
                 **werte)

    def grund_quer(self, wert: Optional[float], anderer: Bereich, winkel: Optional[float]) -> str:
        """
        Was :attr:`quer_zu` verletzt -- ``wert`` als Linie zu nahe an
        ``winkel``, dem Winkel des anderen Feldes ``anderer`` --, als Satz
        mit Punkt; leer, wenn nichts: «Richtung 2 muss um mindestens 5° von
        Richtung 1 abweichen».
        """
        if wert is None or winkel is None:
            return ""
        abstand = math.fmod(abs(wert - winkel), 180.0)
        if min(abstand, 180.0 - abstand) >= self.quer_zu[1]:
            return ""
        return T("{heisst} muss um mindestens {abstand} von {anderer} abweichen – 0° und 180° "
                 "sind dieselbe Linie; angegeben sind {a} und {b}.", heisst=self.heisst,
                 abstand=self.zahl(self.quer_zu[1]), anderer=anderer.heisst, a=self.zahl(wert),
                 b=anderer.zahl(winkel))

    def zahl(self, wert: float) -> str:
        """Eine Zahl mit der Einheit: «300 mm», «30°», «0.9»."""
        if self.einheit is None or self.einheit.name in ("", "-"):
            return f"{wert:g}"
        return f"{wert:g}{'' if self.einheit.klebt else ' '}{self.einheit.beschriftung}"

    def angabe(self) -> Dict[str, Any]:
        """
        Was die Oberflaeche von ihm wissen muss -- die Einheit, ob sie an der
        Zahl klebt («30°»), und, hat er Grenzen, sie und seinen Namen: bis zu
        ihnen gehen die Pfeile eines Feldes. Eine Zahl darueber hinaus weist
        der Kern ab (``eintrag_pruefen`` im Dienst); bis 2026-12-11 tat es
        die Oberflaeche selbst, mit einem Satz von hier.
        """
        angabe: Dict[str, Any] = {}
        if self.einheit is not None and self.einheit.name not in ("", "-"):
            angabe["einheit"] = self.einheit.beschriftung
            if self.einheit.klebt:
                angabe["klebt"] = True
        grenzen = {grenze: getattr(self, grenze) for grenze in ("ueber", "ab", "bis", "unter")
                   if getattr(self, grenze) is not None}
        if grenzen:
            angabe.update(grenzen, heisst=self.heisst)
        return angabe
