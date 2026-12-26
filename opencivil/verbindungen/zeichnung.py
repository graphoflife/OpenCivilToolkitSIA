"""
opencivil/verbindungen/zeichnung.py -- woraus das Bild einer Verbindung besteht.

VERANTWORTUNG:
Die Wörter, in denen eine Art (:mod:`opencivil.verbindungen.arten`) ihr Bild
beschreibt: eine Ansicht (:class:`Sicht`) aus Flächen, Kreisen und Linien,
jede mit ihrer Rolle, und aus Massen. Die Oberfläche kennt nur diese Wörter
und keine Art; eine neue Art braucht so kein neues Bild in JavaScript.

EINHEITEN UND ACHSEN:
mm; x nach rechts, die zweite Achse nach oben. Alle Sichten eines Bilds
stehen im selben Massstab untereinander und teilen x.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from enum import Enum
from typing import Any, Dict, List, Optional, Sequence, Tuple

from opencivil.stahlprofile.lage import Profillage

Punkt = Tuple[float, float]


def umriss(name: str, x: float, y: float, drehung: int = 0) -> List[Punkt]:
    """Der Umriss eines Profils, seine Mitte bei (x, y) -- um 90° gedreht liegt der Steg längs x."""
    return [(a + x, b + y) for a, b in Profillage(name, drehung=drehung).umrisse[0]]


class Rolle(Enum):
    """Was ein Teil des Bilds ist -- danach färbt ihn die Oberfläche."""

    TRAGEND = "tragend"
    TRAEGER = "traeger"
    BLECH = "blech"
    HOLZ = "holz"
    LASCHE = "lasche"
    """Ein zweites Holz, das vor dem ersten liegt."""

    SCHLITZ = "schlitz"
    BETON = "beton"
    MOERTEL = "moertel"
    WIRKSAM = "wirksam"
    """Die Fläche, die unter einer Platte wirklich drückt."""

    NAHT = "naht"
    SCHRAUBE = "schraube"
    """Auch ein Stabdübel."""

    KANTE = "kante"
    VERDECKT = "verdeckt"
    ACHSE = "achse"


@dataclass(frozen=True)
class Mass:
    """
    Eine Masslinie von ``von`` nach ``bis`` in der Stufe ``stufe`` ausserhalb
    der Sicht, waagrecht darunter oder lotrecht rechts daneben. ``mindestens``
    ist gesetzt, wo das Mass kleiner ist als erlaubt: dann steht es rot.
    """

    zeichen: str
    von: float
    bis: float
    lotrecht: bool
    stufe: int = 0
    mindestens: Optional[float] = None

    def als_dict(self) -> Dict[str, Any]:
        return {"zeichen": self.zeichen, "von": self.von, "bis": self.bis,
                "wert": abs(self.bis - self.von), "lotrecht": self.lotrecht, "stufe": self.stufe,
                "mindestens": self.mindestens}


@dataclass
class Sicht:
    """Eine Ansicht oder ein Schnitt; was zuerst kommt, liegt zuunterst."""

    titel: str
    teile: List[Dict[str, Any]] = field(default_factory=list)
    masse: List[Mass] = field(default_factory=list)
    vom_tragenden: int = 0
    """Wie viele der ersten Teile das tragende Bauteil sind -- an einem Knoten zeichnet sie nur einer."""

    def flaeche(self, rolle: Rolle, punkte: Sequence[Punkt]) -> None:
        self.teile.append({"rolle": rolle.value, "flaeche": [list(p) for p in punkte]})

    def rechteck(self, rolle: Rolle, x: Punkt, y: Punkt) -> None:
        self.flaeche(rolle, [(x[0], y[0]), (x[1], y[0]), (x[1], y[1]), (x[0], y[1])])

    def linie(self, rolle: Rolle, *punkte: Punkt) -> None:
        self.teile.append({"rolle": rolle.value, "linie": [list(p) for p in punkte]})

    def kreis(self, rolle: Rolle, mitte: Punkt, r: float) -> None:
        self.teile.append({"rolle": rolle.value, "kreis": list(mitte), "r": r})

    def aufrecht(self) -> "Sicht":
        """Dieselbe Sicht, gekippt: was waagrecht lag, steht."""
        def teil(t: Dict[str, Any]) -> Dict[str, Any]:
            return {**t, **{k: [p[::-1] for p in t[k]] for k in ("flaeche", "linie") if k in t},
                    **({"kreis": t["kreis"][::-1]} if "kreis" in t else {})}

        return Sicht(self.titel, [teil(t) for t in self.teile],
                     [replace(m, lotrecht=not m.lotrecht) for m in self.masse], self.vom_tragenden)

    def als_dict(self) -> Dict[str, Any]:
        """Für die Oberfläche, mit dem Rahmen um alle Teile."""
        punkte = [p for t in self.teile for p in t.get("flaeche", t.get("linie", []))]
        x, y = [p[0] for p in punkte], [p[1] for p in punkte]
        return {"titel": self.titel, "teile": self.teile,
                "masse": [m.als_dict() for m in self.masse],
                "rahmen": [min(x), min(y), max(x), max(y)]}
