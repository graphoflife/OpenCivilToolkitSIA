"""
opencivil/nachweis/ueberdeckung.py -- die kleinste Überdeckung c_nom des Betonstahls.

VERANTWORTUNG:
Was die Bewehrungsüberdeckung c_nom eines Betonstahls mindestens ist: je
Expositionsklasse nach Tabelle 18 (SIA 262:2025, 5.2.2.4), und wo der Beton
gegen den Boden kommt, nach 5.2.2.5 -- direkt auf den Boden 90 mm, auf
vorbereiteten Untergrund 50 mm, auf eine genügend ebene Sauberkeitsschicht
die Zahl der Tabelle.

EINHEITEN:
SI-Basis: m.
"""

from __future__ import annotations

from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl

REFERENZ_TABELLE = "SIA 262:2025, 5.2.2.4, Tabelle 18"
REFERENZ_BODEN = "SIA 262:2025, 5.2.2.5"

#: c_nom direkt auf den Boden und auf vorbereiteten Untergrund (5.2.2.5), in m.
AUF_DEN_BODEN = 0.090
AUF_VORBEREITETEN_UNTERGRUND = 0.050


class Expositionsklasse(Wahl):
    """Die Expositionsklasse nach Tabelle 1, so weit sie Tabelle 18 unterscheidet."""

    XC1 = "XC1"
    XC2 = "XC2"
    XC3 = "XC3"
    XC4 = "XC4"
    XD1 = "XD1"
    XD2A = "XD2a"
    XD2B = "XD2b"
    XD3 = "XD3"


#: Tabelle 18, Betonstahl: c_nom in m je Expositionsklasse.
TABELLE_18 = {
    Expositionsklasse.XC1: 0.020, Expositionsklasse.XC2: 0.035, Expositionsklasse.XC3: 0.035,
    Expositionsklasse.XC4: 0.040, Expositionsklasse.XD1: 0.040, Expositionsklasse.XD2A: 0.040,
    Expositionsklasse.XD2B: 0.055, Expositionsklasse.XD3: 0.055,
}


class Untergrund(Wahl):
    """Worauf der Beton einer Fundation kommt (5.2.2.5)."""

    SAUBERKEITSSCHICHT = "sauberkeitsschicht"
    VORBEREITET = "vorbereitet"
    BODEN = "boden"

    @property
    def beschriftung(self) -> str:
        return beschriftung({Untergrund.SAUBERKEITSSCHICHT: T("Sauberkeitsschicht"),
                             Untergrund.VORBEREITET: T("vorbereiteter Untergrund"),
                             Untergrund.BODEN: T("direkt auf den Boden")}[self])

    @property
    def erklaerung(self) -> str:
        return {Untergrund.SAUBERKEITSSCHICHT: T("Auf eine genügend ebene Sauberkeitsschicht: "
                                                 "c_nom nach Tabelle 18."),
                Untergrund.VORBEREITET: T("Auf vorbereiteten Untergrund: c_nom mindestens "
                                          "50 mm."),
                Untergrund.BODEN: T("Direkt gegen das Erdreich betoniert: c_nom mindestens "
                                    "90 mm.")}[self]


def kleinste_ueberdeckung(untergrund: Untergrund, klasse: Expositionsklasse) -> float:
    """
    c_nom, das die Norm mindestens verlangt, auf der Seite gegen den Boden
    -- in m. Gegen den Boden und auf vorbereitetem Untergrund ist es ein
    Mindestwert; verlangt die Tabelle 18 für die Expositionsklasse mehr,
    gilt das Grössere (nach Vorgabe, nicht nachgeschlagen).
    """
    if untergrund is Untergrund.BODEN:
        return max(AUF_DEN_BODEN, TABELLE_18[klasse])
    if untergrund is Untergrund.VORBEREITET:
        return max(AUF_VORBEREITETEN_UNTERGRUND, TABELLE_18[klasse])
    return TABELLE_18[klasse]


def referenz(untergrund: Untergrund) -> str:
    """Wo die Zahl steht: 5.2.2.5, dazu die Tabelle."""
    return f"{REFERENZ_BODEN}; {REFERENZ_TABELLE}"
