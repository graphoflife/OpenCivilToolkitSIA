"""
opencivil/nachweis/ueberdeckung.py -- welche Überdeckung c_nom die Norm für einen Betonstahl verlangt.

VERANTWORTUNG:
Die Überdeckung ist eine Eingabe, kein Nachweis (Benutzer, 2026-12-21):
die Hilfe an ihrem Feld sagt, welche die Norm wann verlangt
(:data:`HILFE`). Je nach Umgebung des Betons nach Tabelle 18 (SIA
262:2025, 5.2.2.4), wo er gegen den Boden kommt nach 5.2.2.5 -- direkt
auf den Boden 90 mm, auf vorbereiteten Untergrund 50 mm, auf eine genügend
ebene Sauberkeitsschicht die Zahl der Tabelle --, immer mehr als Grösstkorn
und Durchmesser der Stäbe (5.2.2.2); von allem gilt die grösste (5.2.2.1).
Ein Fundament im Boden ist meist XC2 (Tabelle 1, 2.5.2.1). Die Zahlen am
Seitenbild geprüft (2026-12-21).

Bis 2026-12-21 war die Überdeckung am Fundament ein Nachweis, mit dem
Untergrund und der Expositionsklasse als Wahl.
"""

from __future__ import annotations

from typing import Dict, List, Tuple

from opencivil.core.sprache import T, normstelle, verbunden

REFERENZ_IMMER = "SIA 262:2025, 5.2.2.1; 5.2.2.2"
REFERENZ_TABELLE = "SIA 262:2025, 5.2.2.4, Tabelle 18"
REFERENZ_BODEN = "SIA 262:2025, 5.2.2.5"
REFERENZ_KLASSEN = "SIA 262:2025, 2.5.2.1, Tabelle 1"

#: c_nom direkt auf den Boden und auf vorbereiteten Untergrund (5.2.2.5), in mm.
AUF_DEN_BODEN = 90
AUF_VORBEREITETEN_UNTERGRUND = 50

#: Tabelle 18, Betonstahl: c_nom in mm je Expositionsklasse.
TABELLE_18 = {"XC1": 20, "XC2": 35, "XC3": 35, "XC4": 40, "XD1": 40, "XD2a": 40, "XD2b": 55,
              "XD3": 55}


def _tabelle() -> str:
    """Tabelle 18 in einer Zeile: gleiche Zahlen zusammen, «XC2, XC3: 35 mm»."""
    je_zahl: Dict[int, List[str]] = {}
    for klasse, c in TABELLE_18.items():
        je_zahl.setdefault(c, []).append(klasse)
    return verbunden([T("{klassen}: {c} mm", klassen=verbunden(klassen, ", "), c=c)
                      for c, klassen in je_zahl.items()], "; ")


#: Die Hilfe an den Feldern der Überdeckung: je Zeile ein Stichwort und was gilt.
HILFE: Tuple[Tuple[str, str], ...] = (
    (T("Gegen den Boden"),
     T("direkt auf den Boden betoniert mindestens {boden} mm, auf vorbereiteten Untergrund "
       "{untergrund} mm, auf eine ebene Sauberkeitsschicht wie nach der Umgebung ({stelle})",
       boden=AUF_DEN_BODEN, untergrund=AUF_VORBEREITETEN_UNTERGRUND,
       stelle=normstelle(REFERENZ_BODEN))),
    (T("Nach der Umgebung"),
     T("{tabelle} ({stelle})", tabelle=_tabelle(), stelle=normstelle(REFERENZ_TABELLE))),
    (T("Fundament im Boden"),
     T("meist XC2: nass, selten trocken ({stelle})", stelle=normstelle(REFERENZ_KLASSEN))),
    (T("Immer"),
     T("mehr als das Grösstkorn und der Durchmesser der Stäbe; von allem gilt die grösste "
       "({stelle})", stelle=normstelle(REFERENZ_IMMER))),
)
