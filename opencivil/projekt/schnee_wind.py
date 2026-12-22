"""
opencivil/projekt/schnee_wind.py -- ein Gebäude für Schnee und Wind, wie die Oberfläche es beschreibt.

VERANTWORTUNG:
Der :class:`SchneeWindEintrag`: der Ort mit Meereshöhe, Zuschlag aus der
Karte und Lage zum Wind, das Gebäude in Grundriss und Höhe, sein Dach mit
Form, Neigungen und Schneefang, ob es an einen höheren Bau stösst und, wo
auch der Wind gerechnet wird, Staudruck, Gelände und Beiwerte. Als
speicherbare Datenklasse. Gerechnet wird in :mod:`opencivil.einwirkungen`.

DIE VORGABEN:
Ein neues Gebäude steht auf 500 m, ohne Zuschlag und normal im Wind, misst
20 × 10 m, ist 8 m hoch und hat ein Satteldach mit 20° je Seite, von dem der
Schnee gleiten kann; der Wind kommt mit q_p0 = 0.9 kN/m² über freies Feld -- gesetzt, damit sich gleich etwas rechnen lässt, aus keiner
Quelle.
"""

from __future__ import annotations

from dataclasses import dataclass

from opencivil.core.einheiten import GRAD, KN_PRO_M2, M
from opencivil.core.sprache import T
from opencivil.einwirkungen.schnee import (
    Dachform, Hoehensprung, Hoehenzuschlag, Schneefang, Windlage,
)
from opencivil.einwirkungen.werk import VORGABEN
from opencivil.einwirkungen.wind import (
    Beiwertwahl, Gelaende, Staudruck, Undichtheit, Windrechnen,
)
from opencivil.projekt.eintraege import BauteilEintrag
from opencivil.projekt.felder import bereich


@dataclass
class SchneeWindEintrag(BauteilEintrag):
    """Ein Gebäude an seinem Ort -- siehe Dateikopf."""

    BEZEICHNUNG = T("Schnee und Wind")
    STAMM = T("Gebäude")
    VORGABEN = VORGABEN

    kennung: str
    name: str

    H_M: float = bereich(500.0, heisst=T("Meereshöhe H_M"), einheit=M, ab=0.0)
    """In m über Meer; über 2000 m sagt der Kern, warum er nicht rechnet."""

    zuschlag: Hoehenzuschlag = Hoehenzuschlag.NULL
    windlage: Windlage = Windlage.NORMAL

    b: float = bereich(20.0, heisst=T("Breite b"), einheit=M, ueber=0.0)
    """Längs des Firsts, in m."""

    d: float = bereich(10.0, heisst=T("Tiefe d"), einheit=M, ueber=0.0)
    """Quer zum First, in m."""

    h: float = bereich(8.0, heisst=T("Höhe h"), einheit=M, ueber=0.0)
    """Bis zum höchsten Punkt des Dachs, in m -- nur für den Wind."""

    dachform: Dachform = Dachform.SATTEL
    alpha: float = bereich(10.0, heisst=T("Neigung des Pultdachs α"), einheit=GRAD, ab=0.0,
                           unter=90.0)
    """Nur am Pultdach."""

    alpha_1: float = bereich(20.0, heisst=T("Neigung der linken Dachseite α_1"), einheit=GRAD,
                             ab=0.0, unter=90.0)
    alpha_2: float = bereich(20.0, heisst=T("Neigung der rechten Dachseite α_2"), einheit=GRAD,
                             ab=0.0, unter=90.0)
    """Beide nur am Satteldach."""

    schneefang: Schneefang = Schneefang.OHNE
    C_T: float = bereich(1.0, heisst=T("Thermischer Beiwert C_T"), ueber=0.0, bis=1.0)

    hoehensprung: Hoehensprung = Hoehensprung.OHNE
    delta_h: float = bereich(3.0, heisst=T("Höhenunterschied Δh"), einheit=M, ueber=0.0)
    """Nur mit Höhensprung gebraucht, in m."""

    wind: Windrechnen = Windrechnen.MIT
    staudruck: Staudruck = Staudruck.Q09
    q_p0: float = bereich(1.5, heisst=T("Staudruck q_p0"), einheit=KN_PRO_M2, ueber=0.0)
    """Nur, wo er selbst eingegeben ist, in kN/m²."""

    gelaende: Gelaende = Gelaende.LAND
    undichtheit: Undichtheit = Undichtheit.GLEICH
    beiwerte: Beiwertwahl = Beiwertwahl.NAECHSTE
    c_d: float = bereich(1.0, heisst=T("Dynamischer Faktor c_d"), ueber=0.0)

    beschreibung: str = ""
    """Freier Text -- geht in keine Rechnung ein."""
