"""
opencivil/verbindungen/stuetzenknoten.py -- eine Stütze aus Stahl unter allem, was an einem Knoten an ihr hängt.

VERANTWORTUNG:
Was die Anschlüsse eines Knotens in die Stütze bringen (:class:`Angriff`), was
daraus in ihr von oben nach unten wird (:func:`verlauf`), und was sie an jeder
Stelle trägt (:class:`Stuetze`). Davon lesen die Nachweise
(:mod:`.nachweise_stahlknoten`). Die Verbindungen selbst weisen sich bei sich nach.

DAS MODELL (SIA 263:2013, 6.6.3.1):
Reines Gleichgewicht. Oben am Knoten kommen N, V und M der Stütze an. Jeder
Anschluss gibt auf seiner Höhe eine waagrechte und eine lotrechte Kraft und
vielleicht ein Moment dazu; ein biegesteifer Träger zwei waagrechte Kräfte, auf
der Höhe seiner Flansche. Zwischen zwei Höhen ändert sich nur M, mit V. Was
unten herauskommt, braucht die Stütze: es ist gerechnet und nicht eingegeben.

VORZEICHEN:
x zeigt in der Ansicht nach rechts, y vom Betrachter weg, z nach oben. In einem
Schnitt gilt, was der obere Teil der Stütze auf den unteren gibt: V nach rechts,
N als Zug positiv, M positiv, wenn es den rechten Flansch zieht. Quer zum Steg
dasselbe mit y: V_y nach hinten, M_z zieht hinten.

DAS SCHUBFELD (6.6.3):
Zwischen den Flanschen eines biegesteifen Trägers ist V der Schub im Schubfeld,
hier mit der Querkraft der Stütze und den Trägern auf beiden Seiten. Dort zählt
nur der Schub: das Moment fällt in ihm von einem Flansch zum anderen ab, und
geführt ist es darüber und darunter.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, List, NamedTuple, Optional, Sequence, Tuple

from opencivil.core.einheiten import groesstes
from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl
from opencivil.querschnitt.analyse import Flaechenteil
from opencivil.querschnitt.biegung import EINACHSIG, SCHIEF
from opencivil.querschnitt.zugseite import Zugseite
from opencivil.stahlbau import widerstand as wd
from opencivil.stahlbau.querschnitt import Stahlquerschnitt
from opencivil.stahlprofile.lage import Profillage
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen.bausteine import Lochblech
from opencivil.verbindungen.gruppe import Schnittkraefte, Schraubenbild
from opencivil.verbindungen.mittel.schraube import Schraube

#: Höhen, die sich um weniger unterscheiden, sind dieselbe, m.
GLEICH = 1e-6


class Angriff(NamedTuple):
    """Was an einer Stelle an der Stütze zieht, drückt oder dreht, N und Nm."""

    s: float
    """Von der Achse der Stütze weg: nach rechts, bei ``quer`` nach hinten, m."""

    z: float
    H: float
    """Waagrecht, in der Richtung von ``s``."""

    F: float
    """Lotrecht, nach oben."""

    C: float = 0.0
    """Ein Moment, das ``s`` nach oben dreht."""

    quer: bool = False
    """Ob es quer zum Steg der Stütze wirkt."""


class Schubfeld(NamedTuple):
    """Zwischen den Flanschen eines biegesteifen Trägers."""

    unten: float
    oben: float
    V_bleche: float
    """Was Stegbleche dort dazu tragen, N."""


@dataclass(frozen=True)
class Knotenanschluss:
    """
    Wie ein Anschluss an der Stütze zieht, in seinen eigenen Achsen: von ihrer
    Fläche weg und nach oben, null auf der Achse des Trägers oder wo die
    Systemlinie eines Stabs die Fläche trifft, m.
    """

    am_steg: Optional[bool]
    """Ob er am Steg der Stütze sitzt oder an ihrem Flansch -- ``None``: beides geht."""

    unten: float
    oben: float
    """Von wo bis wo er an der Stütze Platz braucht."""

    hebel: float = 0.0
    """Wie weit vor der Fläche seine Querkraft angreift."""

    richtung: Tuple[float, float] = (1.0, 0.0)
    """Wohin N zeigt: von der Fläche weg und nach oben."""

    z: Optional[float] = None
    """Der Hebelarm, wo sein Moment als Kräftepaar durch zwei Flansche geht."""

    V_bleche: float = 0.0
    schrauben: Optional["Lochreihe"] = None
    """Die im Steg der Stütze -- sonst keine."""

    blech: Tuple[float, float] = (0.0, 0.0)
    """Von wo bis wo ein Blech an die Stütze geschweisst ist."""

    dicke: float = 0.0
    """Die des Blechs, oder die der Flansche eines Trägers, die ohne Rippen auf den Steg der Stütze drücken."""

    endet: bool = False
    """Ob er mit einer Stütze rechnet, die über ihm endet."""

    def angriffe(self, seite: "Seite", flaeche: float, hoehe: float, V: float, N: float,
                 M: float) -> Tuple[Angriff, ...]:
        """
        Was er in die Stütze bringt, deren Fläche ``flaeche`` neben ihrer Achse
        liegt. V drückt sie nach unten, N zieht an ihr, M zieht unten.
        """
        r, quer = seite.richtung, seite.am_steg
        weg, hoch = self.richtung
        gemeinsam = Angriff(r * flaeche, hoehe, r * N * weg, N * hoch, quer=quer)
        lotrecht = Angriff(r * (flaeche + self.hebel), hoehe, 0.0, -V, quer=quer)
        if self.z is None:
            return tuple(a for a in (gemeinsam, lotrecht._replace(C=r * M)) if any(a[2:5]))
        oben, unten = (Angriff(r * flaeche, hoehe + z * self.z / 2.0, r * (N / 2.0 - z * M / self.z), 0.0, quer=quer)
                       for z in (1.0, -1.0))
        return oben, unten, lotrecht


    def blechkraft(self, seite: "Seite", V: float, N: float, M: float) -> "Blechkraft":
        """
        Was sein Blech in die Mitte seiner Naht bringt. Am Steg ohne den Hebel der
        Querkraft: er ist weich und dreht mit, das Gelenk liegt dort an der Naht.
        """
        weg, hoch = self.richtung
        H, hebel = N * weg, 0.0 if seite.am_steg else self.hebel
        return Blechkraft(H, V - N * hoch, M + V * hebel - H * sum(self.blech) / 2.0)

    def druckstellen(self, name: str, seite: "Seite", hoehe: float, N: float, M: float) -> List["Druckstelle"]:
        """Wo die Flansche eines biegesteifen Trägers ohne Rippen drücken."""
        if not (self.z and self.dicke):
            return []
        kraefte = ((hoehe + r * self.z / 2.0, r * M / self.z - N / 2.0) for r in (1.0, -1.0))
        return [Druckstelle(name, seite, z, self.dicke, F) for z, F in kraefte if F > GLEICH]


class Seite(Wahl):
    """An welcher Seite der Stütze ein Anschluss sitzt, wie man in der Ansicht auf ihren Steg schaut."""

    LINKS = ("links", beschriftung(T("Links")), T("Am linken Flansch der Stütze"))
    RECHTS = ("rechts", beschriftung(T("Rechts")), T("Am rechten Flansch der Stütze"))
    VORN = ("vorn", beschriftung(T("Vorn")), T("Am Steg der Stütze, zum Betrachter hin"))
    HINTEN = ("hinten", beschriftung(T("Hinten")), T("Am Steg der Stütze, vom Betrachter weg"))

    @property
    def am_steg(self) -> bool:
        return self in (Seite.VORN, Seite.HINTEN)

    @property
    def richtung(self) -> float:
        """Nach rechts und nach hinten positiv."""
        return 1.0 if self in (Seite.RECHTS, Seite.HINTEN) else -1.0


class Schnitt(NamedTuple):
    """Ein waagrechter Schnitt durch die Stütze gleich über oder unter einer Höhe."""

    z: float
    darunter: bool
    N: float
    V: float
    M: float
    V_y: float = 0.0
    M_z: float = 0.0
    feld: Optional[Schubfeld] = None
    """In welchem Schubfeld er liegt -- ausserhalb keines."""


def verlauf(angriffe: Sequence[Angriff], felder: Sequence[Schubfeld], N: float, V: float,
            M: float) -> Tuple[Schnitt, ...]:
    """
    Die Schnitte von oben nach unten: auf jeder Höhe, auf der etwas angreift,
    einer gleich darüber und einer gleich darunter. ``N``, ``V`` und ``M``
    gelten gleich über der obersten.
    """
    hoehen: List[float] = []
    for z in sorted((a.z for a in angriffe), reverse=True):
        if not hoehen or hoehen[-1] - z > GLEICH:
            hoehen.append(z)
    schnitte: List[Schnitt] = []
    jetzt = Schnitt(0.0, False, N, V, M)
    for i, z in enumerate(hoehen):
        if i:
            tiefer = hoehen[i - 1] - z
            jetzt = jetzt._replace(M=jetzt.M - tiefer * jetzt.V, M_z=jetzt.M_z - tiefer * jetzt.V_y)
        schnitte.append(jetzt._replace(z=z, darunter=False,
                                       feld=_feld(felder, z, hoehen[i - 1]) if i else None))
        for a in angriffe:
            if abs(a.z - z) > GLEICH:
                continue
            moment = a.s * a.F + a.C
            jetzt = (jetzt._replace(N=jetzt.N + a.F, V_y=jetzt.V_y + a.H, M_z=jetzt.M_z + moment) if a.quer else
                     jetzt._replace(N=jetzt.N + a.F, V=jetzt.V + a.H, M=jetzt.M + moment))
        schnitte.append(jetzt._replace(
            z=z, darunter=True, feld=_feld(felder, hoehen[i + 1], z) if i + 1 < len(hoehen) else None))
    return tuple(schnitte)


def _feld(felder: Sequence[Schubfeld], unten: float, oben: float) -> Optional[Schubfeld]:
    """
    Das Schubfeld, in dem der ganze Abschnitt von ``unten`` bis ``oben`` liegt. Liegt er
    in zweien, von links und von rechts, ist es derselbe Steg mit denselben Blechen: sie
    zählen einmal, auch wenn nur der eine Anschluss sie nennt.
    """
    drin = [f for f in felder if f.unten <= unten + GLEICH and oben <= f.oben + GLEICH]
    return groesstes(drin, lambda f: f.V_bleche, default=None)


# ===========================================================================
# Was die Stütze trägt
# ===========================================================================


@dataclass(frozen=True)
class Ausgenuetzt:
    """Ein Schnitt unter N und M, und was ihm gegenübersteht."""

    schnitt: Schnitt
    klasse: int
    fall: wd.Fall
    """Woraus die Klasse kommt."""

    N_Rd: float
    M_Rd: float
    """Um die starke Achse, ohne Querkraft."""

    M_z_Rd: float
    M_V: float
    """Dasselbe neben einer grossen Querkraft (43) -- sonst ``M_Rd``."""

    M_z_V: float
    M_N: Optional[float]
    """Neben N allein (45) -- ``None``, wo linear zusammengezählt wird, (44)."""

    @property
    def n(self) -> float:
        return abs(self.schnitt.N) / self.N_Rd

    @property
    def eta(self) -> float:
        """Die Ausnützung: an ihr misst sich, welcher Schnitt massgebend ist."""
        s = self.schnitt
        if self.M_N is not None:
            return abs(s.M) / self.M_N if self.M_N > 0.0 else math.inf
        return self.n + _anteil(s.M, self.M_V) + _anteil(s.M_z, self.M_z_V)


def _anteil(M: float, M_Rd: float) -> float:
    return 0.0 if not M else abs(M) / M_Rd if M_Rd > 0.0 else math.inf


def als_querschnitt(profil: Profil, stoff: object) -> Stahlquerschnitt:
    """Ein Profil allein als Querschnitt, in mm."""
    lage = Profillage(profil.name)
    umriss, *loch = lage.umrisse
    return Stahlquerschnitt([Flaechenteil(profil.name, "stab", tuple(umriss), stoff, lage),
                             *(Flaechenteil(profil.name, "loch", tuple(x), None) for x in loch)],
                            [None, *(0 for _ in loch)])


@dataclass(frozen=True)
class Stuetze:
    """Das Profil der Stütze mit seinen Widerständen, N und m."""

    profil: Profil
    stahl: Stahlquerschnitt
    f_yd: float
    eps: float
    """``ε = √(235/f_y)``."""

    V_Rd: float
    """Der Steg auf Schub."""

    V_y_Rd: float
    """Die Flansche auf Schub, quer zum Steg."""

    @classmethod
    def aus(cls, profil: Profil, stoff: object, *, f_yd: float, eps: float, V_Rd: float,
            V_y_Rd: float) -> "Stuetze":
        return cls(profil, als_querschnitt(profil, stoff), f_yd, eps, V_Rd, V_y_Rd)

    def _mass(self, zeichen: str) -> float:
        return self.profil.masse[zeichen] * 1e-3

    @property
    def A(self) -> float:
        return self.stahl.werte().A * 1e-6

    @property
    def a(self) -> float:
        """Der Anteil des Stegs an der Fläche (5.1.6.2), höchstens die Hälfte."""
        return min(0.5, (self.A - 2.0 * self._mass("b") * self._mass("t_f")) / self.A)

    @property
    def xi(self) -> float:
        return 1.0 / (1.0 - 0.5 * self.a)

    @property
    def W_y(self) -> float:
        """Das elastische Widerstandsmoment um die starke Achse."""
        return wd.elastische(self.stahl, [self.f_yd / 1e6]).M[Zugseite.UNTEN] / 1e3 / self.f_yd

    def laengs(self, s: Schnitt, seite: Optional[Seite] = None) -> float:
        """
        Die Längsspannung aus N und M als Teil von f_yd, höchstens eins: der
        Druck am Flansch ``seite``, ohne sie die grösste im Profil.
        """
        n, m = s.N / self.A, s.M / self.W_y
        sigma = abs(n) + abs(m) if seite is None else -(n + seite.richtung * m)
        return min(1.0, max(0.0, sigma / self.f_yd))

    def M_flansche(self) -> float:
        """Was die Flansche allein tragen, der erste Teil von (43)."""
        return self._mass("b") * self._mass("t_f") * (self._mass("h") - self._mass("t_f")) * self.f_yd

    def M_steg(self) -> float:
        """Was der Steg dazu trägt, der zweite Teil von (43) ohne Querkraft."""
        return (self._mass("h") - 2.0 * self._mass("t_f")) ** 2 * self._mass("t_w") * self.f_yd / 4.0

    def schub(self, s: Schnitt) -> float:
        """Was der Steg in diesem Schnitt auf Schub trägt, im Schubfeld mit seinen Blechen."""
        return self.V_Rd + (s.feld.V_bleche if s.feld else 0.0)

    def ausgenuetzt(self, s: Schnitt) -> Ausgenuetzt:
        """Ein Schnitt unter N, M_y und M_z -- siehe :mod:`.nachweise_stahlknoten`."""
        f = [self.f_yd / 1e6]
        biegung = SCHIEF if s.M_z else EINACHSIG
        fall = wd.rechnen(self.stahl, f, [self.eps], s.N, s.M * 1e3, s.M_z * 1e3, (), (0.0, 0.0), biegung)
        w = (wd.plastische if fall.klasse <= 2 else wd.elastische)(self.stahl, f)
        N_Rd, M, M_z = w.N_druck, w.M[Zugseite.UNTEN] / 1e3, w.M[Zugseite.LINKS] / 1e3
        gross, gross_y = (abs(V) > wd.HALBE_QUERKRAFT * R for V, R in ((s.V, self.V_Rd), (s.V_y, self.V_y_Rd)))
        M_V, M_z_V, M_N = M, M_z, None
        if gross:
            rest = max(0.0, 1.0 - (s.V / self.V_Rd) ** 2)
            # In Klasse 3 im selben Verhältnis wie plastisch.
            M_V = min(M, (self.M_flansche() + self.M_steg() * rest)
                      * (1.0 if fall.klasse <= 2 else M / (self.M_flansche() + self.M_steg())))
        if gross_y:
            M_z_V = M_z * max(0.0, 1.0 - (s.V_y / self.V_y_Rd) ** 2)
        if fall.klasse <= 2 and not gross and not s.M_z and s.M:
            M_N = max(0.0, min(M, M * self.xi * (1.0 - abs(s.N) / N_Rd)))
        return Ausgenuetzt(s, fall.klasse, fall, N_Rd, M, M_z, M_V, M_z_V, M_N)


# ===========================================================================
# Der Steg zwischen zwei Anschlüssen
# ===========================================================================


@dataclass(frozen=True)
class Lochreihe:
    """Die Schrauben eines Anschlusses im Steg der Stütze, in zwei Spalten."""

    schraube: Schraube
    bild: Schraubenbild
    """Die einer Kraft: alle zusammen, oder die eines von zwei Winkeln."""

    gruppen: int
    w: float
    """Zwischen den Spalten."""

    oben: float
    """Wo die oberste sitzt."""

    steg: Lochblech
    """Der Steg der Stütze, wie er an ihnen reissen kann."""

    kraefte: Callable[[float, float, float], Schnittkraefte]
    """Aus V, N und M des Anschlusses, was ein Bild davon bekommt."""

    def passt_zu(self, andere: "Lochreihe", versatz: float) -> bool:
        """Ob dieselben Schrauben beide halten, ``andere`` um ``versatz`` höher."""
        a, b = self.bild, andere.bild
        gleich = ((a.reihen * a.spalten * self.gruppen, b.reihen * b.spalten * andere.gruppen), (a.reihen, b.reihen),
                  (a.p_1, b.p_1), (self.w, andere.w), (self.oben, andere.oben + versatz))
        return self.schraube == andere.schraube and all(abs(x - y) <= GLEICH for x, y in gleich)


@dataclass(frozen=True)
class Stegpaar:
    """Zwei Anschlüsse, die von vorn und hinten am selben Stück des Stegs sitzen."""

    namen: Tuple[str, str]
    t: float
    """Die Dicke des Stegs."""

    schrauben: Optional[Tuple[Lochreihe, Lochreihe]] = None
    """Wo dieselben Schrauben beide halten."""

    hoehe: float = 0.0
    """Wo beide geschweisst sind, die Höhe des kürzeren Blechs -- sonst null."""


# ===========================================================================
# Wo ein Blech auf die Stütze trifft
# ===========================================================================


class Blechstelle(NamedTuple):
    """Ein Blech, längs an die Stütze geschweisst."""

    name: str
    seite: Seite
    unten: float
    oben: float
    t: float
    ueber: float
    """Wie weit der Steg hinter dem Flansch über seine beiden Enden hinaus mitträgt."""

    vom_ende: float
    """Wie weit seine Mitte unter dem Ende der Stütze liegt -- geht sie weiter, unendlich."""

    @property
    def l(self) -> float:
        return self.oben - self.unten

    @property
    def b(self) -> float:
        """Auf dieser Länge trägt der Steg hinter dem Flansch."""
        return self.l + 2.0 * self.ueber


class Blechkraft(NamedTuple):
    """Was ein Blech an der Stütze zieht: ``H`` von ihr weg, ``V`` längs, ``M`` zieht oben."""

    H: float
    V: float
    M: float

    def druck(self, b: float) -> float:
        """Der grösste Druck auf die Länge ``b``, als wäre er überall so gross."""
        return max(0.0, 6.0 * abs(self.M) / b - self.H)


class Druckstelle(NamedTuple):
    """Wo ein Anschluss auf einen Flansch der Stütze drückt."""

    name: str
    seite: Seite
    z: float
    s: float
    """Auf welcher Länge."""

    F: float

    def trifft(self, andere: "Druckstelle", t_f: float) -> bool:
        """Ob beide denselben Steg drücken, von links und von rechts: ihre Breiten nach (14) überdecken sich."""
        return (self.seite is not andere.seite
                and abs(self.z - andere.z) < (self.s + andere.s) / 2.0 + 10.0 * t_f - GLEICH)


@dataclass(frozen=True)
class Stegzug:
    """Bleche am Steg der Stütze, die ihn zusammen nach derselben Seite biegen."""

    stellen: Tuple[Blechstelle, ...]
    kraefte: Tuple[Blechkraft, ...]

    @property
    def l(self) -> float:
        """Auf welcher Länge sie zusammen an ihm sitzen."""
        laenge, bis = 0.0, -math.inf
        for s in sorted(self.stellen, key=lambda s: s.unten):
            laenge, bis = laenge + max(0.0, s.oben - max(bis, s.unten)), max(bis, s.oben)
        return laenge


def stegzuege(stellen: Sequence[Tuple[Blechstelle, Blechkraft]], breite: float) -> List[Stegzug]:
    """
    Was am Steg miteinander biegt: nach derselben Seite, und so nah, dass sich
    ihre Fliesslinien berühren können. ``breite`` ist die des Stegs.
    """
    heraus: List[List[Tuple[Blechstelle, Blechkraft]]] = []
    for nach_hinten in (True, False):
        bis = -math.inf
        for s, k in sorted(stellen, key=lambda x: x[0].unten):
            if not (abs(k.H) > GLEICH and (k.H * s.seite.richtung > 0.0) is nach_hinten):
                continue
            if s.unten - bis > math.sqrt(2.0) * breite:
                heraus.append([])
            heraus[-1].append((s, k))
            bis = max(bis, s.oben) if len(heraus[-1]) > 1 else s.oben
    return [Stegzug(*zip(*gruppe)) for gruppe in heraus]


@dataclass(frozen=True)
class Knotenbausteine:
    """Woraus die Nachweise eines Knotens rechnen."""

    stuetze: Stuetze
    felder: Tuple[Schubfeld, ...]
    paare: Tuple[Stegpaar, ...]
    bleche: Tuple[Blechstelle, ...] = ()
    ende: float = math.inf
    """Wo die Stütze aufhört -- geht sie weiter, unendlich."""


@dataclass(frozen=True)
class Knotenwirkung:
    """Was eine Kombination in der Stütze bewirkt."""

    angriffe: Tuple[Tuple[str, Angriff], ...]
    """Was von welchem Anschluss kommt."""

    schnitte: Tuple[Schnitt, ...]
    paare: Tuple[Tuple[Schnittkraefte, Schnittkraefte], ...]
    """Je Stegpaar, was die zwei Anschlüsse dort übertragen."""

    bleche: Tuple[Blechkraft, ...] = ()
    """Je Blechstelle."""

    druck: Tuple[Druckstelle, ...] = ()
    """Wo auf die Flansche der Stütze gedrückt wird."""

    def neben(self, unten: float, oben: float) -> Tuple[Schnitt, ...]:
        """Die Schnitte zwischen zwei Höhen, und der nächste darüber und darunter."""
        drin = [s for s in self.schnitte if unten - GLEICH <= s.z <= oben + GLEICH]
        darueber = [s for s in self.schnitte if s.z > oben + GLEICH][-1:]
        darunter = [s for s in self.schnitte if s.z < unten - GLEICH][:1]
        return (*darueber, *drin, *darunter)

    @property
    def ausserhalb(self) -> Tuple[Schnitt, ...]:
        """Wo N und M zählen: ausserhalb der Schubfelder."""
        return tuple(s for s in self.schnitte if s.feld is None)

    @property
    def oben(self) -> Schnitt:
        return self.schnitte[0]

    @property
    def unten(self) -> Schnitt:
        return self.schnitte[-1]

    @property
    def V(self) -> float:
        """Der grösste Schub im Steg."""
        return max(abs(s.V) for s in self.schnitte)

    @property
    def M(self) -> float:
        """Das grösste Moment um die starke Achse, ausserhalb der Schubfelder."""
        return max(abs(s.M) for s in self.ausserhalb)
