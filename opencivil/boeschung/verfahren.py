"""
opencivil/boeschung/verfahren.py -- wie sicher ein Gleitkörper ist: nach Fellenius und nach Bishop.

VERANTWORTUNG:
Der Faktor F, durch den sich die Festigkeit des Bodens noch teilen liesse,
bis der Gleitkörper rutscht (:func:`sicherheit`) -- nach der schwedischen
Methode von Fellenius (Kap. 9.1.3 des Buches) oder nach dem vereinfachten
Verfahren von Bishop (Kap. 9.1.5); dazu die Festigkeit, mit der beide
rechnen (:func:`festigkeit`), und die Zahlen des Nachweises
(:data:`VORGABEN`), in der Maske die Kachel «Nachweis».

FELLENIUS:
F = Σ [c · Δl + ((G + V) · cos α − u · Δl) · tan φ] / E mit Δl = Δx / cos α:
die Kräfte zwischen den Lamellen zählen nicht.

BISHOP:
F = Σ [c · Δx + (G + V − u · Δx) · tan φ] / m_α / E mit
m_α = cos α · (1 + tan φ · tan α / F): die lotrechten Kräfte zwischen den
Lamellen heben sich auf. F steht auf beiden Seiten; die Rechnung beginnt
mit dem F nach Fellenius und setzt das neue ein, bis es sich um weniger als
0.0001 ändert (nach Vorgabe, nicht nachgeschlagen).

In beiden ist E = Σ (G + V) · sin α + Σ H · a / R die Summe der Kräfte, die
den Körper längs der Gleitfläche treiben, mit dem Wasser, das an seinen
Enden drückt (:class:`~opencivil.boeschung.lamellen.Wasserdruck`).

WO DIE FORMELN AN GRENZEN STOSSEN -- nach Vorgabe, nicht nachgeschlagen:

- Drückt das Porenwasser stärker, als die Lamelle auf die Gleitfläche
  drückt, zählt dort keine Reibung: die wirksame Normalkraft ist nie
  kleiner als null.
- Wo die Gleitfläche am Fuss ansteigt, kann m_α gegen null gehen, und eine
  einzelne Lamelle trüge rechnerisch beliebig viel -- das Buch warnt davor
  (Kap. 9.1.7). Dort zählt m_α mindestens 0.2 (:data:`M_ALPHA_MIN`), auf der
  sicheren Seite.

DIE FESTIGKEIT:
Drainiert c = c'_k / γ_c und tan φ = tan φ'_k / γ_φ, undrainiert c = s_u,k / γ_cu
und φ = 0 -- mit den Partialfaktoren der Tabelle 1 (SIA 267:2013, 5.3.2.2)
die Bemessungswerte, mit 1.0 die charakteristischen (:data:`CHARAKTERISTISCH`).
Undrainiert gelten totale Spannungen: das Porenwasser wirkt dort nicht.

EINHEITEN:
Kräfte in kN je m Böschung, Drücke in kPa.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Optional, Tuple

from opencivil.boeschung.lamellen import Gleitkoerper, Lamelle
from opencivil.boeschung.modell import Boden
from opencivil.core.einheiten import EINHEITSLOS
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.geotechnik.verhalten import Verhalten

#: Wo die Partialfaktoren des Bodens stehen.
TABELLE_1 = "SIA 267:2013, 5.3.2.2, Tabelle 1"

#: Der Nachweis des Geländebruchs, im Grenzzustand Typ 3.
REFERENZ_GL_19 = "SIA 267:2013, 5.2.1, 5.4.4.1, Gl. (19)"

#: Der Widerstandsbeiwert des Geländebruchs, und wie man ihn wählt.
REFERENZ_GAMMA_R = "SIA 267:2013, 5.4.4.2, Gl. (20); 5.3.5.4"

#: Unter diesem m_α zählt eine Lamelle bei Bishop nicht mehr -- siehe Dateikopf.
M_ALPHA_MIN = 0.2

#: Wie genau Bishop F sucht, und wie oft er höchstens neu einsetzt.
GENAUIGKEIT = 1e-4
HOECHSTENS = 100

#: Unter diesem Betrag in kN/m treibt nichts.
NULL = 1e-9


class Kreisverfahren(Wahl):
    """Wie die Sicherheit eines Gleitkreises gerechnet wird -- siehe Dateikopf."""

    BISHOP = "bishop"
    FELLENIUS = "fellenius"

    @property
    def beschriftung(self) -> str:
        return {Kreisverfahren.BISHOP: "Bishop", Kreisverfahren.FELLENIUS: "Fellenius"}[self]

    @property
    def erklaerung(self) -> str:
        return {
            Kreisverfahren.BISHOP: "Vereinfacht nach Bishop: die Lamellen stützen einander "
                                   "waagrecht – meist genauer, F etwas grösser",
            Kreisverfahren.FELLENIUS: "Schwedische Methode: jede Lamelle für sich, ohne Kräfte "
                                      "zwischen ihnen – einfacher, F meist etwas kleiner",
        }[self]

    @property
    def anderes(self) -> "Kreisverfahren":
        """Das andere Verfahren -- zum Vergleich."""
        return (Kreisverfahren.FELLENIUS if self is Kreisverfahren.BISHOP
                else Kreisverfahren.BISHOP)


#: Die Zahlen des Nachweises, in der Maske die Kachel «Nachweis», in der Herleitung ein Kasten.
VORGABEN = (Gruppe("Nachweis", lambda: (
    Feld("gamma_phi", r"\gamma_{\varphi}", EINHEITSLOS, "Partialfaktor des Reibungswinkels", 2,
         TABELLE_1, beschriftung="Partialfaktor tan φ'", schritt=0.05,
         hinweis="teilt tan φ'_k der drainierten Schichten"),
    Feld("gamma_c", r"\gamma_c", EINHEITSLOS, "Partialfaktor der Kohäsion", 2, TABELLE_1,
         beschriftung="Partialfaktor c'", schritt=0.05,
         hinweis="teilt c'_k der drainierten Schichten"),
    Feld("gamma_cu", r"\gamma_{cu}", EINHEITSLOS, "Partialfaktor der undrainierten Scherfestigkeit",
         2, TABELLE_1, beschriftung="Partialfaktor s_u", schritt=0.05,
         hinweis="teilt s_u,k der undrainierten Schichten"),
    Feld("gamma_R", r"\gamma_R", EINHEITSLOS, "Widerstandsbeiwert des Geländebruchs", 2,
         REFERENZ_GAMMA_R, beschriftung="Widerstandsbeiwert", schritt=0.05,
         hinweis="in der Regel 1.0 bis 1.2 – gegen 1.2, wo das Modell den Bruch nur grob "
                 "trifft oder auf die Festigkeit empfindlich reagiert"),
)),)


@dataclass(frozen=True)
class Teilfaktoren:
    """Womit die Festigkeit des Bodens geteilt wird -- 1.0: charakteristisch."""

    gamma_phi: float = 1.0
    gamma_c: float = 1.0
    gamma_cu: float = 1.0


#: Die charakteristische Festigkeit: ungeteilt.
CHARAKTERISTISCH = Teilfaktoren()


def festigkeit(boden: Boden, f: Teilfaktoren) -> Tuple[float, float]:
    """c in kPa und tan φ, mit denen eine Lamelle trägt -- siehe Dateikopf."""
    if boden.verhalten is Verhalten.UNDRAINIERT:
        return boden.s_u / f.gamma_cu, 0.0
    return boden.c_k / f.gamma_c, math.tan(math.radians(boden.phi_k)) / f.gamma_phi


@dataclass(frozen=True)
class Anteil:
    """Was eine Lamelle zum Widerstand beiträgt."""

    c: float
    """Die Kohäsion an ihrer Sohle, in kPa -- undrainiert s_u."""

    tan_phi: float
    m_alpha: Optional[float]
    """Bei Bishop m_α, wie es zählt -- sonst None."""

    R: float
    """Ihr Widerstand längs der Gleitfläche, in kN/m."""

    begrenzt: bool = False
    """Ob m_α auf :data:`M_ALPHA_MIN` gehoben ist."""

    ohne_reibung: bool = False
    """Ob das Porenwasser die Normalkraft aufhebt: es zählt keine Reibung."""


@dataclass(frozen=True)
class Sicherheit:
    """Wie sicher ein Gleitkörper ist, nach einem Verfahren und mit einer Festigkeit."""

    verfahren: Kreisverfahren
    F: float
    """Durch wie viel sich die Festigkeit noch teilen liesse -- ∞, wo nichts treibt."""

    E: float
    """Was den Körper treibt, Σ (G + V) · sin α + Σ H · a / R, in kN/m."""

    R: float
    """Was ihn hält, Σ der Widerstände der Lamellen, in kN/m -- bei Bishop mit dem gefundenen F."""

    anteile: Tuple[Anteil, ...]
    schritte: Tuple[float, ...] = ()
    """Bei Bishop F nach jedem Einsetzen, mit dem F nach Fellenius zuerst."""

    gefunden: bool = True
    """Ob Bishop sein F gefunden hat, ehe :data:`HOECHSTENS` erreicht war."""

    @property
    def treibt(self) -> bool:
        return self.E > NULL


def treibend(k: Gleitkoerper) -> float:
    """Was den Körper längs der Gleitfläche treibt, in kN/m -- siehe Dateikopf."""
    return (sum((l.G + l.V) * math.sin(l.alpha) for l in k.lamellen)
            + sum(w.H * w.a for w in k.wasserdruecke) / k.kreis.r)


def sicherheit(k: Gleitkoerper, verfahren: Kreisverfahren, f: Teilfaktoren) -> Sicherheit:
    """Wie sicher der Gleitkörper ``k`` ist, nach ``verfahren`` mit der Festigkeit nach ``f``."""
    E = treibend(k)
    werte = [festigkeit(l.schicht.boden, f) for l in k.lamellen]
    fellenius = [_fellenius(l, c, tan_phi) for l, (c, tan_phi) in zip(k.lamellen, werte)]
    R = sum(a.R for a in fellenius)
    if E <= NULL:
        # Nichts treibt, F ist unbeschränkt: bei Bishop gilt sein Grenzwert m_α = cos α.
        anteile = fellenius if verfahren is Kreisverfahren.FELLENIUS else [
            _bishop(l, c, tan_phi, math.inf) for l, (c, tan_phi) in zip(k.lamellen, werte)]
        return Sicherheit(verfahren, math.inf, E, sum(a.R for a in anteile), tuple(anteile))
    F = R / E
    if verfahren is Kreisverfahren.FELLENIUS:
        return Sicherheit(verfahren, F, E, R, tuple(fellenius))
    schritte, gefunden = [F], False
    for _ in range(HOECHSTENS):
        anteile = [_bishop(l, c, tan_phi, max(F, 1e-3))
                   for l, (c, tan_phi) in zip(k.lamellen, werte)]
        R = sum(a.R for a in anteile)
        neu = R / E
        schritte.append(neu)
        gefunden = abs(neu - F) < GENAUIGKEIT
        F = neu
        if gefunden:
            break
    return Sicherheit(verfahren, F, E, R, tuple(anteile), tuple(schritte), gefunden)


def _fellenius(l: Lamelle, c: float, tan_phi: float) -> Anteil:
    dl = l.b / math.cos(l.alpha)
    normal = (l.G + l.V) * math.cos(l.alpha) - l.u * dl
    ohne = tan_phi > 0.0 and normal < 0.0
    return Anteil(c, tan_phi, None, c * dl + max(0.0, normal) * tan_phi, ohne_reibung=ohne)


def _bishop(l: Lamelle, c: float, tan_phi: float, F: float) -> Anteil:
    m = math.cos(l.alpha) + math.sin(l.alpha) * tan_phi / F
    begrenzt = l.alpha < 0.0 and m < M_ALPHA_MIN
    if begrenzt:
        m = M_ALPHA_MIN
    normal = l.G + l.V - l.u * l.b
    ohne = tan_phi > 0.0 and normal < 0.0
    return Anteil(c, tan_phi, m, (c * l.b + max(0.0, normal) * tan_phi) / m, begrenzt, ohne)


def begrenzte(s: Sicherheit) -> List[int]:
    """Die Nummern der Lamellen, ab 1, deren m_α auf :data:`M_ALPHA_MIN` gehoben ist."""
    return [i for i, a in enumerate(s.anteile, 1) if a.begrenzt]


def ohne_reibung(s: Sicherheit) -> List[int]:
    """Die Nummern der Lamellen, ab 1, an denen das Porenwasser die Reibung aufhebt."""
    return [i for i, a in enumerate(s.anteile, 1) if a.ohne_reibung]
