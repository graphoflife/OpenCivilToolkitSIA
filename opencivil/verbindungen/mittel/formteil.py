"""
opencivil/verbindungen/mittel/formteil.py -- ein Blechformteil, dessen Widerstände im Datenblatt stehen.

VERANTWORTUNG:
Was ein Balkenschuh oder ein Winkelverbinder je Richtung trägt. Die
SIA 265:2012 rechnet solche Teile nicht: sie sagt nur, dass gilt, was ihr
Anbieter vorgibt (8.6). Aus einem kennzeichnenden Wert wird der Bemessungswert
nach (1), mit 1.7 für Verbindungen (Tabelle 1), der Holzfeuchte und der Dauer.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Wirken zwei Richtungen zugleich, zählen ihre Anteile linear zusammen. Manche
Zulassungen erlauben mehr.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import NamedTuple, Optional, Tuple

from opencivil.core.einheiten import KN
from opencivil.core.sprache import T, beschriftung
from opencivil.core.vorgaben import Feld
from opencivil.core.wahl import Wahl

#: γ_M/η_M einer Verbindung im Holz.
GAMMA = 1.7

REFERENZ = "SIA 265:2012, 2.2.1, (1); Tabelle 1"
REFERENZ_ANBIETER = "SIA 265:2012, 8.6"

#: Was unter dem Bild jedes Formteils steht.
NUR_ANGEDEUTET = T("Das Blechteil ist nur angedeutet: wie dick es ist und wo genau seine Nägel sitzen, steht "
                   "im Datenblatt.")


class Datenblattwert(Wahl):
    """Was das Datenblatt nennt."""

    KENNZEICHNEND = ("kennzeichnend", beschriftung(T("Kennzeichnend")),
                     T("R_k, wie in einer europäischen Bewertung: die App teilt durch 1.7 und rechnet "
                       "Feuchte und Dauer ein"))
    BEMESSUNG = ("bemessung", beschriftung(T("Bemessungswert")),
                 T("R_d, mit allen Beiwerten: die App ändert ihn nicht mehr"))


def widerstandsfeld(kurz: str, index: str, beschreibung: str, text: str, wert: Datenblattwert,
                    hinweis: str = "") -> Feld:
    """Ein Widerstand aus dem Datenblatt, kennzeichnend oder als Bemessungswert."""
    k = "k" if wert is Datenblattwert.KENNZEICHNEND else "d"
    return Feld(kurz, f"R_{{{index},{k}}}", KN, beschreibung, 1, "nach Vorgabe", beschriftung=text,
                schritt=1, hinweis=hinweis)


@dataclass(frozen=True)
class Richtung:
    """Eine Richtung, in der das Teil trägt."""

    feld: str
    """Das Feld seines Widerstands."""

    kraft: Tuple[str, str]
    """Kennung und Zeichen der Kraft."""

    titel: str
    fehlt: str
    """Was zu sagen ist, wenn das Datenblatt keinen Widerstand nennt."""


class Formteilkraefte(NamedTuple):
    """Was eine Kombination am Formteil bewirkt, N."""

    je_richtung: Tuple[Tuple[Richtung, float], ...]
    """Alles, was nicht null ist, positiv."""

    druck: float
    """Was die Hölzer aneinander drückt."""

    hebt: float
    """Womit das Teil das erste Holz hebt; das zweite zieht es gleich stark hinunter."""


class Queranschluss(NamedTuple):
    """Ein Holz, in dem Nägel quer zur Faser ziehen."""

    rolle: str
    ort: str
    hoehe: str
    """Das Feld seiner Höhe."""

    hebt: Optional[float]
    """Zieht das Teil das Holz hinauf: vom oberen Rand bis zum untersten Nagel, m -- ``None``: es drückt nur."""

    senkt: Optional[float]
    """Zieht es das Holz hinunter: vom unteren Rand bis zum obersten Nagel."""


@dataclass(frozen=True)
class Formteilanschluss:
    """Zwei Hölzer, die ein Formteil verbindet."""

    kennzeichnend: bool
    quelle: str
    kontakt: Tuple[float, float]
    """Die Fläche, auf der die Hölzer aneinander drücken: b und h, m."""

    hoelzer: Tuple[Queranschluss, Queranschluss]
    verstaerkt: bool
    gedrueckt: Tuple[str, ...]
    """Die Rollen der Hölzer, die auf dieser Fläche quer zur Faser gedrückt sind."""

    anzahl: int = 1
    """Wie viele gleiche Teile; die Widerstände gelten für eines."""
