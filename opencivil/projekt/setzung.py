"""
opencivil/projekt/setzung.py -- eine Setzungsberechnung, wie die Oberflaeche sie beschreibt.

VERANTWORTUNG:
Der :class:`SetzungEintrag`: Lastflaeche, Pressungen aus Wiederbelastung und
Erstbelastung, zulaessige Setzung, die Steifigkeit des Fundaments und die
Schichten des Baugrunds mit Dicke und Boden -- als speicherbare
Datenklasse. Gerechnet wird in :mod:`opencivil.geotechnik.setzung`.

Die Vorgaben der Felder: B = L = 1 m wie beim Grundbruch; keine Pressung --
eine neue Berechnung bringt keine Einwirkung mit, wie ein neuer Lastfall
(Benutzer, 2026-10-19). Die zulaessige Setzung von 20 mm, die Dicke der
Teilschichten von 0.5 m und die Schicht, mit der eine neue Berechnung
beginnt -- 2 m im ersten Boden des Projekts --, sind nicht vom Benutzer,
sondern gesetzt, damit sich gleich etwas rechnen laesst. Keine davon steht
in einer Quelle: s_zul ist je Bauwerk festzulegen (SIA 267:2013, 8.5.4.1).
Bis 2026-12-18 hatte jede Schicht ihre M_E-Werte selbst, mit M_E = 20 und
M'_E = 60 MN/m² als Startwert; seither waehlt sie einen Boden, ein Material
(:mod:`opencivil.material.boden`), und die Werte stehen dort.

Seit 2026-12-18 ist das Fundament ein Rechteck oder ein Streifen
(:class:`~opencivil.geotechnik.fundamentform.Fundamentform`); die Vorgabe
ist das Rechteck, wie vorher. Der Streifen liest L nicht.

Die Namen der Schichten muessen nicht verschieden sein: sie beschriften nur,
die Werte tragen die Nummer der Schicht. Zwei Tonschichten, durch Sand
getrennt, heissen beide «Ton».
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Iterator, List

from opencivil.core.einheiten import KN_PRO_M2, M, MM
from opencivil.core.sprache import T
from opencivil.geotechnik.fundamentform import Fundamentform
from opencivil.geotechnik.setzung import JE_SCHICHT, VORGABEN, Steifigkeit
from opencivil.projekt.boden import MitSchichten
from opencivil.projekt.eintraege import BauteilEintrag, Beschreibung, angehaengt
from opencivil.projekt.felder import bereich
from opencivil.projekt.materialfelder import materialfeld
from opencivil.projekt.meldung import ProjektFehler

#: So viele Teilschichten hat eine Setzung höchstens, über alle Schichten.
HOECHSTENS_TEILE = 2000


@dataclass
class SchichtEintrag(Beschreibung):
    """Eine Schicht des Baugrunds, von der Sohle an nach unten: Dicke und Boden."""

    IM_ORT = T("Schicht")
    VORGABEN = JE_SCHICHT

    name: str
    d: float = bereich(2.0, heisst=T("Dicke d"), einheit=M, ueber=0.0)
    """Dicke der Schicht in m."""

    boden: str = materialfeld("boden")
    """
    Die Kennung des Bodens, eines Materials: seine M_E-Werte gelten für die
    Schicht. Bis 2026-12-18 standen sie hier, M_E und M'_E in MN/m².
    """


@dataclass
class SetzungEintrag(MitSchichten, BauteilEintrag):
    """Ein Flachfundament auf geschichtetem Baugrund, mit seinen Pressungen."""

    BEZEICHNUNG = T("Setzung")
    STAMM = T("Fundament")
    VORGABEN = VORGABEN
    SCHICHT = SchichtEintrag

    kennung: str
    name: str

    form: Fundamentform = Fundamentform.RECHTECK
    """Rechteck L × B oder Streifen, unendlich lang -- bis 2026-12-18 immer ein Rechteck."""

    B: float = bereich(1.0, heisst=T("Breite B"), einheit=M, ueber=0.0)
    """Breite des Fundaments in m."""

    L: float = bereich(1.0, heisst=T("Länge L"), einheit=M, ueber=0.0)
    """Länge des Fundaments in m -- der Streifen liest sie nicht."""

    steifigkeit: Steifigkeit = Steifigkeit.STARR
    """Starr: gerechnet wird im Punkt K; schlaff: unter der Mitte (Kap. 8.10)."""

    q_W: float = bereich(0.0, heisst=T("Pressung aus Wiederbelastung q_W"), einheit=KN_PRO_M2,
                         ab=0.0)
    """Der Teil der Pressung in der Sohle, der den Boden nur wieder belastet, in kN/m²."""

    q_E: float = bereich(0.0, heisst=T("Pressung aus Erstbelastung q_E"), einheit=KN_PRO_M2,
                         ab=0.0)
    """Der Teil, der darüber hinausgeht und den Boden zum ersten Mal belastet, in kN/m²."""

    s_zul: float = bereich(20.0, heisst=T("Zulässige Setzung s_zul"), einheit=MM, ueber=0.0)
    """
    Die Setzung, die das Fundament höchstens erfahren darf, in mm -- je
    Bauwerk festzulegen (SIA 267:2013, 8.5.4.1; Kap. 8.12).
    """

    dz: float = bereich(0.5, heisst=T("Dicke der Teilschichten Δz_max"), einheit=M, ueber=0.0)
    """Wie dick eine Teilschicht höchstens ist, in m -- jede Schicht wird so geteilt."""

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""

    schichten: List[SchichtEintrag] = field(default_factory=list)
    """Von der Sohle an nach unten; darunter gilt der Baugrund als unzusammendrückbar."""

    def regeln(self, wo: str) -> Iterator[ProjektFehler]:
        """
        Nicht mehr als :data:`HOECHSTENS_TEILE` Teilschichten -- je eine Zeile
        der Tabelle: mit Δz_max = 1e-6 m rechnete die Setzung ohne Ende.
        """
        n = sum(math.ceil(s.d / self.dz) for s in self.schichten) if self.dz > 0.0 else 0
        if n > HOECHSTENS_TEILE:
            yield ProjektFehler(
                T("mit Δz_max = {dz:g} m gäbe es {n} Teilschichten, höchstens {grenze} sind "
                  "vorgesehen – Δz_max grösser wählen oder die Schichten dünner.",
                  dz=self.dz, n=n, grenze=HOECHSTENS_TEILE), wo=wo, falsch=True)

    def schicht(self, name: str, *, d: float, boden: str) -> SchichtEintrag:
        """Eine Schicht unten anfügen -- Dicke in m, der Boden als Kennung eines Materials."""
        return angehaengt(self.schichten, SchichtEintrag(name=name, d=d, boden=boden))
