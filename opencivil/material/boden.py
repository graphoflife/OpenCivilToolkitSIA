"""
opencivil/material/boden.py -- Boeden: das Lockergestein und eigene.

VERANTWORTUNG:
Ein Boden ist der Baugrund aus Lockergestein (SIA 267:2013, 1.1). Er traegt
mit seiner Scherfestigkeit und wiegt mit seiner Raumlast; Grundbruch,
Setzung, Pfahl und Boeschung waehlen ihn je Eintrag oder Schicht aus den
Materialien des Projekts. Bis 2026-12-18 stand jede seiner Zahlen an jedem
Eintrag und jeder Schicht, mit je eigener Vorgabe: γ = 21 kN/m³ im
Grundbruch, 20 im Pfahl.

Seine Kennwerte sind alle Eingaben, keiner wird gerechnet -- jede Zahl
bleibt so in der Einheit, in der sie die Apps vorher hatten:

    gamma, gamma_g   die Raumlast feucht, ueber dem Grundwasser, und
                     gesaettigt, darunter -- gamma nicht ueber gamma_g
    phi_k, c_k       der Reibungswinkel und die Kohaesion, charakteristisch:
                     womit der Boden drainiert traegt
    s_u              die undrainierte Scherfestigkeit, charakteristisch: null
                     heisst, der Boden hat keine -- undrainiert traegt er dann
                     nicht (:func:`~opencivil.geotechnik.verhalten.fehlende_festigkeit`)
    M_E, M_E_strich  der Zusammendrueckungsmodul bei Erst- und Wiederbelastung:
                     woraus die Setzung folgt
    E_s              der Steifemodul, charakteristisch: woraus die Bettung eines
                     Pfahls folgt

Ob ein Boden drainiert oder undrainiert traegt, ist keine Eigenschaft von
ihm, sondern eine Wahl der Rechnung -- kurz nach dem Belasten oder lange
danach (SIA 267:2013, 8.5.1.5, 8.5.1.6). Darum bleibt das Verhalten am
Eintrag (:class:`~opencivil.projekt.boden.Bodenwahl`).

DIE ZEICHEN:
Wie SIA 267:2013, 1.2.1: M_E heisst dort Zusammendrueckungsmodul, E_s
Steifemodul, meist aus dem Oedometer -- etwas anderes als der
Verformungsmodul E_V. Bis 2026-12-18 hiess E_s,k am Pfahl Verformungsmodul.
s_u,k heisst in der Norm c_u; hier s_u,k, wie im Buch (Lang, Huder, Amann,
Puzrin, Bodenmechanik und Grundbau, 8. Aufl. 2007), nach dem Grundbruch und
Pfahl rechnen.

DIE SORTEN:
Nur das Lockergestein, eine feste Sorte wie das Wasser
(:mod:`opencivil.material.fluessigkeit`): ein mitteldicht gelagerter Boden
ohne Kohaesion -- φ'_k = 30°, c'_k = 0, keine undrainierte
Scherfestigkeit --, γ = 20 und γ_g = 21 kN/m³ wie die Vorgabe der
Boeschung. Die Moduln sind nach Vorgabe, nicht nachgeschlagen: weder das
Buch noch SIA 267 nennen eine Tabelle. M_E = 30 MN/m² ist vorsichtig, zu
φ'_k = 30° passend -- das einzige Beispiel des Buches nimmt fuer Sand 50
(S. 290); M'_E = 3 · M_E wie die Vorgabe der Setzung bis 2026-12-18, das
Buch nennt grob das 8- bis 10-Fache (Kap. 5.3), was weniger vorsichtig
waere; E_s,k = 30 MN/m² wie die Vorgabe des Pfahls. Einen anderen Boden legt
man als eigenen an: BO1, BO2 ...
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict

from opencivil.core.einheiten import GRAD, KN_PRO_M3, KPA, MN_PRO_M2, Groesse
from opencivil.core.sprache import T
from opencivil.material.basis import Baustoff, Baustoffart, KennwertVorlage, Sorte, erzeuge


@dataclass(frozen=True)
class Bodensorte(Sorte):
    """Ein Boden: seine Raumlasten in kN/m³, seine Festigkeit in Grad und kPa, seine Moduln in MN/m²."""

    gamma: float
    gamma_g: float
    phi_k: float
    c_k: float
    s_u: float
    M_E: float
    M_E_strich: float
    E_s: float

    def werte(self) -> Dict[str, Groesse]:
        return {"gamma": Groesse(self.gamma, KN_PRO_M3), "gamma_g": Groesse(self.gamma_g, KN_PRO_M3),
                "phi_k": Groesse(self.phi_k, GRAD), "c_k": Groesse(self.c_k, KPA),
                "s_u": Groesse(self.s_u, KPA), "M_E": Groesse(self.M_E, MN_PRO_M2),
                "M_E_strich": Groesse(self.M_E_strich, MN_PRO_M2),
                "E_s": Groesse(self.E_s, MN_PRO_M2)}


#: Die Boeden, die das Werkzeug kennt -- siehe Dateikopf.
BODENSORTEN: Dict[str, Bodensorte] = {
    "Lockergestein": Bodensorte(gamma=20.0, gamma_g=21.0, phi_k=30.0, c_k=0.0, s_u=0.0,
                                M_E=30.0, M_E_strich=90.0, E_s=30.0),
}

#: Wie eine Sorte heisst: in jeder Sprache ihr Wort. In der Datei steht
#: weiter der Schluessel, «Lockergestein».
SORTENNAMEN: Dict[str, str] = {"Lockergestein": T("Lockergestein")}

#: Womit ein neuer Boden anfaengt: die erste Sorte, das Lockergestein.
ERSTER_BODEN = next(iter(BODENSORTEN))

#: Die Raumlasten und Festigkeiten: wie die Apps sie bis 2026-12-18 hatten.
_TABELLE_1 = "SIA 267:2013, 5.3.2.2, Tabelle 1"

#: Die Moduln -- ihre Zeichen nach der Norm, ihre Zahlen nach dem Buch.
_MODUL = "Kap. 5.3, 8.5; SIA 267:2013, 5.3.2.8"


BODEN_VORLAGEN: tuple[KennwertVorlage, ...] = (
    KennwertVorlage(kurzname="gamma", symbol=r"\gamma", einheit=KN_PRO_M3,
                    beschreibung=T("Raumlast über dem Grundwasser, feucht"),
                    referenz=_TABELLE_1, stellen=1, heisst=T("Raumlast γ"),
                    bis_kennwert="gamma_g"),
    KennwertVorlage(kurzname="gamma_g", symbol=r"\gamma_g", einheit=KN_PRO_M3,
                    beschreibung=T("Raumlast unter dem Grundwasser, gesättigt"),
                    referenz=_TABELLE_1, stellen=1, heisst=T("Raumlast gesättigt γ_g")),
    KennwertVorlage(kurzname="phi_k", symbol=r"\varphi'_k", einheit=GRAD,
                    beschreibung=T("Reibungswinkel, charakteristisch"),
                    referenz="SIA 267:2013, 1.2.1", stellen=1,
                    heisst=T("Reibungswinkel φ'_k"), ueber=None, ab=0.0, unter=90.0),
    KennwertVorlage(kurzname="c_k", symbol="c'_k", einheit=KPA,
                    beschreibung=T("Kohäsion, charakteristisch"),
                    referenz="SIA 267:2013, 1.2.1", stellen=1, heisst=T("Kohäsion c'_k"),
                    ueber=None, ab=0.0),
    KennwertVorlage(kurzname="s_u", symbol="s_{u,k}", einheit=KPA,
                    beschreibung=T("Undrainierte Scherfestigkeit, charakteristisch"),
                    stellen=1, heisst=T("Scherfestigkeit s_u,k"), ueber=None, ab=0.0),
    KennwertVorlage(kurzname="M_E", symbol="M_E", einheit=MN_PRO_M2,
                    beschreibung=T("Zusammendrückungsmodul, Erstbelastung"),
                    referenz=_MODUL, stellen=1, heisst=T("Zusammendrückungsmodul M_E")),
    KennwertVorlage(kurzname="M_E_strich", symbol="M'_E", einheit=MN_PRO_M2,
                    beschreibung=T("Zusammendrückungsmodul, Wiederbelastung"),
                    referenz=_MODUL, stellen=1, heisst=T("Zusammendrückungsmodul M'_E")),
    KennwertVorlage(kurzname="E_s", symbol="E_{s,k}", einheit=MN_PRO_M2,
                    beschreibung=T("Steifemodul, charakteristisch"),
                    referenz="SIA 267:2013, 1.2.1", stellen=0, heisst=T("Steifemodul E_s,k")),
)


def boden(sorte: str = ERSTER_BODEN, **angaben: Any) -> Baustoff:
    """
    Ein Boden aus :data:`BODENSORTEN`, etwa ``'Lockergestein'`` -- Name,
    Namensraum, Abweichungen und Index wie bei
    :func:`~opencivil.material.basis.erzeuge`; abweichen darf bei einem
    eigenen Boden jede Zahl.
    """
    return erzeuge(Baustoffart.BODEN, BODENSORTEN, BODEN_VORLAGEN, sorte, **angaben)
