"""
opencivil/verbindungen/frei/teile.py -- die Stäbe und Bleche eines freien Knotens.

VERANTWORTUNG:
Ein :class:`Teil` ist gerade: ein I-Profil, ein Rechteckrohr oder ein Blech, mit
seinen Achsen im Raum. Es besteht aus Wänden (:class:`Wand`), jede ein flacher
Quader: an ihnen liegen die Nähte an, durch sie gehen die Schrauben. Dazu, was sein
Querschnitt elastisch hergibt (:class:`Querschnitt`), auch mit Löchern.

ACHSEN DES QUERSCHNITTS:
z in der Höhe des Profils oder der Breite des Blechs, y quer zum Steg oder zum
Blech; null in der Mitte.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die Schubspannung gleichmässig in der Schubfläche, bei einem Blech im ganzen
Querschnitt. Verdrehen nach St. Venant, ohne Wölbung: offene Profile aus ihren
Blechen, die Ausrundung zählt nicht mit.

EINHEITEN:
SI-Basis; die Masse der Profile kommen in mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, replace
from typing import Any, List, NamedTuple, Optional, Sequence, Tuple

from opencivil.querschnitt.biegung import EINACHSIG, SCHIEF
from opencivil.querschnitt.zugseite import Zugseite
from opencivil.stahlbau import schub
from opencivil.stahlbau import widerstand as wd
from opencivil.stahlprofile.formen import I_PROFIL
from opencivil.stahlprofile.lage import Profillage
from opencivil.stahlprofile.tabelle import Profil
from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl
from opencivil.verbindungen.frei.raum import Achsen, Strecke, Vektor, mal
from opencivil.verbindungen.stuetzenknoten import als_querschnitt


class Teilart(Wahl):
    """Woraus ein Teil ist."""

    STAB = ("stab", beschriftung(T("Stab")), T("Ein I-Profil oder ein Rechteckrohr aus der Tabelle"))
    BLECH = ("blech", beschriftung(T("Blech")), T("Ein rechteckiges Blech"))


class Teilende(Wahl):
    """Eines der beiden Enden eines Teils."""

    ANFANG = ("anfang", beschriftung(T("Anfang")), T("Wo sein Punkt x, y, z liegt"))
    ENDE = ("ende", beschriftung(T("Ende")), T("Das andere Ende"))


class Kante(Wahl):
    """Wo an einem Teil eine Naht läuft."""

    ANFANG = ("anfang", beschriftung(T("Anfang")), T("Rings um das Ende, an dem sein Punkt x, y, z liegt"))
    ENDE = ("ende", beschriftung(T("Ende")), T("Rings um das andere Ende"))
    OBEN = ("oben", beschriftung(T("Oben")), T("Längs, an der oberen Kante eines Blechs"))
    UNTEN = ("unten", beschriftung(T("Unten")), T("Längs, an der unteren Kante eines Blechs"))


@dataclass(frozen=True)
class Wand:
    """Ein flacher Quader längs des Teils: ein Steg, ein Flansch, ein Blech."""

    name: str
    y: float
    z: float
    """Seine Mitte im Querschnitt."""

    b_y: float
    b_z: float
    """Wie breit er in jeder Richtung ist -- die kleinere ist seine Dicke."""

    steg: bool = False
    """Ob es der Steg eines I-Profils ist."""

    @property
    def quer(self) -> int:
        """In welcher Richtung er dick ist: 1 für y, 2 für z."""
        return 1 if self.b_y < self.b_z else 2

    @property
    def t(self) -> float:
        return min(self.b_y, self.b_z)

    @property
    def breite(self) -> float:
        return max(self.b_y, self.b_z)


class Loch(NamedTuple):
    """Eine Bohrung im Querschnitt: ihre Mitte, in welcher Richtung sie geht, wie dick die Wand und sie selbst ist."""

    y: float
    z: float
    quer: int
    t: float
    d_0: float


@dataclass(frozen=True)
class Querschnitt:
    """Was der Querschnitt eines Teils elastisch hergibt, m² und m³."""

    A: float
    W_y: float
    """Gegen Biegung in der Höhe des Querschnitts."""

    W_z: float
    A_vy: float
    A_vz: float
    W_T: float
    """Gegen Verdrehen: Moment durch Schubspannung."""

    s_y: float = 0.0
    s_z: float = 0.0
    """Wo seine Schwerachse liegt: Löcher auf einer Seite rücken sie von der Mitte weg."""

    def um_die_achse(self, s: "Schnittgroessen") -> "Schnittgroessen":
        """Schnittgrössen um die Mitte des vollen Querschnitts, um seine eigene Schwerachse."""
        return s._replace(M_y=s.M_y + s.N * self.s_z, M_z=s.M_z + s.N * self.s_y)

    def spannungen(self, s: "Schnittgroessen") -> Tuple[float, float]:
        """Die grösste Längs- und die grösste Schubspannung, als träfen sie sich -- ``s`` gilt um die Achse."""
        return (abs(s.N) / self.A + abs(s.M_y) / self.W_y + abs(s.M_z) / self.W_z,
                math.hypot(s.V_y / self.A_vy, s.V_z / self.A_vz) + abs(s.M_x) / self.W_T)


class Schnittgroessen(NamedTuple):
    """Was in einem Schnitt wirkt, in den Achsen des Teils: was das hintere Stück am vorderen zieht."""

    N: float
    V_y: float
    V_z: float
    M_x: float
    M_y: float
    M_z: float


@dataclass(frozen=True)
class Teil:
    """Ein gerades Stück aus einem Profil oder Blech."""

    kennung: str
    name: str
    achsen: Achsen
    l: float
    profil: Optional[Profil] = None
    b: float = 0.0
    t: float = 0.0
    """Breite und Dicke eines Blechs."""

    waende: Tuple[Wand, ...] = field(init=False, compare=False)

    def __post_init__(self) -> None:
        object.__setattr__(self, "waende", tuple(self._waende()))

    @property
    def stoff(self) -> str:
        """Die Rolle seines Stahls."""
        return "blech" if self.profil is None else "stab"

    @property
    def offen(self) -> bool:
        """Ob es ein I-Profil ist."""
        return self.profil is not None and self.profil.form is I_PROFIL

    def mass(self, zeichen: str) -> float:
        """Ein Mass des Profils, m."""
        assert self.profil is not None
        return self.profil.masse[zeichen] * 1e-3

    def _waende(self) -> List[Wand]:
        if self.profil is None:
            return [Wand(self.name, 0.0, 0.0, self.t, self.b)]
        h, b = self.mass("h"), self.mass("b")
        if self.offen:
            t_w, t_f = self.mass("t_w"), self.mass("t_f")
            return [Wand(T("Steg"), 0.0, 0.0, t_w, h - 2.0 * t_f, steg=True),
                    *(Wand(T("Flansch"), 0.0, s * (h - t_f) / 2.0, b, t_f) for s in (1.0, -1.0))]
        t = self.mass("t")
        return [*(Wand(T("Wand", zusammenhang="stahlbau"), s * (b - t) / 2.0, 0.0, t, h) for s in (1.0, -1.0)),
                *(Wand(T("Wand", zusammenhang="stahlbau"), 0.0, s * (h - t) / 2.0, b, t) for s in (1.0, -1.0))]

    @property
    def grenzen(self) -> Tuple[float, float]:
        """Wie breit und wie hoch der Querschnitt ist."""
        if self.profil is None:
            return self.t, self.b
        return self.mass("b"), self.mass("h")

    def quer(self) -> "Teil":
        """Dasselbe Blech, um 90° anders gelesen: seine Achse läuft vom unteren zum oberen Rand."""
        e = self.achsen.e
        return replace(self, l=self.b, b=self.l, achsen=Achsen(
            self.achsen.ort((self.l / 2.0, 0.0, -self.b / 2.0)), (e[2], e[1], mal(-1.0, e[0]))))

    # -- Wo Nähte laufen können ----------------------------------------------

    def linien(self, kante: Kante) -> List[Tuple[Strecke, float]]:
        """Je Linie, an der eine Naht laufen kann, sie im Knoten und wie dick das Teil dort ist."""
        if kante in (Kante.OBEN, Kante.UNTEN):
            z = self.b / 2.0 if kante is Kante.OBEN else -self.b / 2.0
            return [(self._strecke((0.0, s * self.t / 2.0, z), (self.l, s * self.t / 2.0, z)), self.t)
                    for s in (1.0, -1.0)]
        x = 0.0 if kante is Kante.ANFANG else self.l
        return [(self._strecke((x, *von), (x, *bis)), t) for von, bis, t in self._umriss()]

    def _strecke(self, von: Vektor, bis: Vektor) -> Strecke:
        return Strecke(self.achsen.ort(von), self.achsen.ort(bis))

    def _umriss(self) -> List[Tuple[Tuple[float, float], Tuple[float, float], float]]:
        """Die Linien rings um ein Ende, (y, z) von, bis, und die Dicke der Wand daran."""
        if self.profil is None:
            return [((s * self.t / 2.0, -self.b / 2.0), (s * self.t / 2.0, self.b / 2.0), self.t) for s in (1.0, -1.0)]
        h, b = self.mass("h") / 2.0, self.mass("b") / 2.0
        if not self.offen:
            t, r = self.mass("t"), self.mass("r_o")
            return [*(((s * b, r - h), (s * b, h - r), t) for s in (1.0, -1.0)),
                    *(((r - b, s * h), (b - r, s * h), t) for s in (1.0, -1.0))]
        t_w, t_f, r = self.mass("t_w"), self.mass("t_f"), self.mass("r")
        innen, hals = h - t_f, t_w / 2.0 + r
        return [*(((-b, s * h), (b, s * h), t_f) for s in (1.0, -1.0)),
                *(((q * hals, s * innen), (q * b, s * innen), t_f) for s in (1.0, -1.0) for q in (1.0, -1.0)),
                *(((q * t_w / 2.0, r - innen), (q * t_w / 2.0, innen - r), t_w) for q in (1.0, -1.0))]

    # -- Der Querschnitt -----------------------------------------------------

    def querschnitt(self, stoff: object, f_y: float, tau_y: float, E: float,
                    loecher: Sequence[Loch] = ()) -> Querschnitt:
        """
        Elastisch, abzüglich der ``loecher``, die ein Schnitt trifft, um die Achse, die dann bleibt --
        ``stoff`` sein Stahl, Festigkeiten in Pa.
        """
        voll = self._voll(stoff, f_y, tau_y, E)
        if not loecher:
            return voll
        y, z = (g / 2.0 for g in self.grenzen)
        A = voll.A - sum(x.t * x.d_0 for x in loecher)
        I_y, I_z = voll.W_y * z, voll.W_z * y
        for x in loecher:
            flaeche = x.t * x.d_0
            I_y -= flaeche * (x.z ** 2 + (x.d_0 if x.quer == 1 else x.t) ** 2 / 12.0)
            I_z -= flaeche * (x.y ** 2 + (x.d_0 if x.quer == 2 else x.t) ** 2 / 12.0)
        s_y, s_z = (-sum(x.t * x.d_0 * getattr(x, r) for x in loecher) / A for r in ("y", "z"))
        rest = A / voll.A
        return Querschnitt(A, (I_y - A * s_z ** 2) / (z + abs(s_z)), (I_z - A * s_y ** 2) / (y + abs(s_y)),
                           voll.A_vy * rest, voll.A_vz * rest, voll.W_T * rest, s_y, s_z)

    def _voll(self, stoff: object, f_y: float, tau_y: float, E: float) -> Querschnitt:
        if self.profil is None:
            A = self.b * self.t
            return Querschnitt(A, A * self.b / 6.0, A * self.t / 6.0, A, A, A * self.t / 3.0)
        stahl = als_querschnitt(self.profil, stoff)
        A = stahl.werte().A
        el = wd.elastische(stahl, [1.0]).M
        A_v = {r: self._schubflaeche(A, r, f_y, tau_y, E) for r in ("y", "z")}
        return Querschnitt(A * 1e-6, el[Zugseite.UNTEN] * 1e-9, el[Zugseite.LINKS] * 1e-9, A_v["y"], A_v["z"],
                           self._W_T())

    def _schubflaeche(self, A: float, richtung: str, f_y: float, tau_y: float, E: float) -> float:
        """Die Schubfläche, um so viel kleiner, wie die Wand vorher beult."""
        assert self.profil is not None
        R = schub.widerstand(Profillage(self.profil.name), A, richtung, f_y=f_y / 1e6, tau_y=tau_y / 1e6, E=E / 1e6)
        return R.flaeche * R.tau / (tau_y / 1e6) * 1e-6

    def _W_T(self) -> float:
        if not self.offen:
            t = self.mass("t")
            return 2.0 * (self.mass("h") - t) * (self.mass("b") - t) * t
        dick = max(w.t for w in self.waende)
        return sum(w.breite * w.t ** 3 for w in self.waende) / 3.0 / dick

    def klasse(self, stoff: object, s: Schnittgroessen, f_yd: float, eps: float) -> int:
        """Die Querschnittsklasse eines Profils unter N und M -- Festigkeit in Pa."""
        assert self.profil is not None
        fall = wd.rechnen(als_querschnitt(self.profil, stoff), [f_yd / 1e6], [eps], s.N, s.M_y * 1e3, s.M_z * 1e3, (),
                          (0.0, 0.0), SCHIEF if s.M_z else EINACHSIG)
        return int(fall.klasse)

    # -- Schnittgrössen ------------------------------------------------------

    def schnittgroessen(self, x: float, kraft: Any) -> Schnittgroessen:
        """Eine Kraft im Knoten als Schnittgrössen an der Stelle ``x``: Zug positiv, M_y zieht unten."""
        N, V_y, V_z = self.achsen.zerlegt(kraft.F)
        M_x, M_y, M_z = self.achsen.zerlegt(kraft.um(self.achsen.ort((x, 0.0, 0.0))))
        return Schnittgroessen(N, V_y, -V_z, M_x, -M_y, M_z)

    def aeussere(self, ende: Teilende, s: Schnittgroessen) -> Tuple[Vektor, Vektor]:
        """Umgekehrt: Schnittgrössen an einem Ende als Kraft und Moment, die am Teil angreifen."""
        r = 1.0 if ende is Teilende.ENDE else -1.0
        return (self.achsen.richtung((r * s.N, r * s.V_y, -r * s.V_z)),
                self.achsen.richtung((r * s.M_x, -r * s.M_y, r * s.M_z)))
