"""
opencivil/verbindungen/arten/gekreuzt.py -- zwei Hölzer kreuzen sich, mit Bolzen verbunden.

VERANTWORTUNG:
Ein Stab endet an einem zweiten Holz, das unter einem Winkel durchläuft: beide
liegen nebeneinander, oder eines ist eine Zange aus zwei gleichen Hölzern und
fasst das andere. Was er mit den Blechen und Laschen teilt, steht in
:mod:`.holzende`.

DIE KRÄFTE:
V, N und M sind die des Stabs, im Schnittpunkt der Achsen. Dort liegt die
Mitte der Bolzen, und der Stab geht um seinen Endabstand darüber hinaus: einen
Hebelarm gibt es nicht. Ein Holz einer Zange bekommt die Hälfte.

ZWEI FASERN:
Dieselbe Kraft liegt in jedem Holz unter einem anderen Winkel zur Faser; davon
hängen Lochleibung, Abstände und Querzug ab. Was für den Stab quer ist, ist
für ein rechtwinklig durchlaufendes Holz längs: darum verlangt die Regel in
beide Richtungen sieben Durchmesser.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Tabelle 20 nennt den Abstand zweier Bolzen längs und quer zur Faser; schräg
dazu gilt eine Ellipse mit diesen Halbachsen. Das Verschiebungsmodul gilt
längs des Stabs, mit dem Winkel des zweiten Holzes.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, Iterator, List, Mapping, Sequence, Tuple, Union

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import GRAD, MM, N_PRO_MM, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert
from opencivil.material.holz import Holzart
from opencivil.verbindungen import hilfe, nachweise_holz as am_holz
from opencivil.verbindungen.arten import kreuz_bild
from opencivil.verbindungen.arten.holzende import (
    TOLERANZ, Holzende, Stiftlage, Verstaerkung, anzahlfelder, querschnitt_und,
)
from opencivil.verbindungen.arten.mit_bolzen import REFERENZ_LOCHSPIEL, MitBolzen, bolzen
from opencivil.verbindungen.bausteine import Bausteine, Holzanschluss, Stiftanschluss
from opencivil.verbindungen.legende import am_meisten
from opencivil.verbindungen.mittel.holz_an_holz import Einzellagen, Laschenlagen
from opencivil.verbindungen.mittel.stabduebel import TABELLE_20, TABELLE_21, Stiftgroesse
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht

#: Zwischen diesen Winkeln kreuzen sich die Hölzer, Grad: flacher ist es kein Kreuzen mehr.
WINKEL_AB, WINKEL_BIS = 30.0, 150.0


class Anordnung(Wahl):
    """Wie die Hölzer nebeneinander liegen."""

    EINZELN = ("einzeln", beschriftung(T("Nebeneinander")),
               T("Zwei Hölzer liegen aneinander: eine Scherfuge"))
    ZANGE = ("zange", beschriftung(T("Stab als Zange")),
             T("Der Stab besteht aus zwei gleichen Hölzern, eines auf jeder Seite des zweiten"))
    MITTE = ("mitte", beschriftung(T("Stab in der Mitte")),
             T("Das zweite Holz besteht aus zwei gleichen, der Stab liegt dazwischen"))


class Kreuzabstand(Wahl):
    """Woher die Abstände der Bolzen kommen."""

    REGEL = ("regel", beschriftung(T("Regelabstände")),
             T("Nach Tabelle 20 der SIA 265, in beide Richtungen 7 Durchmesser: quer zum einen "
               "Holz ist oft längs zum anderen"))
    EIGENE = ("eigene", beschriftung(T("Eigene Abstände")),
              T("Frei, ab den Mindestabständen der Tabelle 20 in beiden Hölzern"))


def _abstaende(groesse: Stiftgroesse, abstaende: Kreuzabstand) -> List[Feld]:
    regel, fest = groesse.regel, abstaende is Kreuzabstand.REGEL
    return [Feld(kurz, kurz, MM, beschreibung, 0, TABELLE_20, beschriftung=gesagt, schritt=5,
                 bis=zahl if fest else None, fest=fest)
            for kurz, zahl, beschreibung, gesagt in (
                ("a_1", regel.a_1, T("Abstand untereinander, längs der Faser des Stabs"),
                 T("Längs des Stabs")),
                ("a_2", regel.a_1, T("Abstand der Reihen, quer zur Faser des Stabs"),
                 T("Quer zum Stab")),
                ("a_3", regel.a_3, T("Von der äussersten Spalte bis zum Hirnholz des Stabs"),
                 T("Bis zum Hirnholz")))]


#: Die Zahlen der Bolzen.
VORGABEN_BOLZEN = (
    Gruppe(T("Bolzen"), anzahlfelder),
    Gruppe(T("Abstände der Bolzen"), _abstaende, nach=("groesse", "abstaende")),
)


def _stab(lage: Stiftlage, verstaerkung: Verstaerkung) -> List[Feld]:
    return querschnitt_und(None, lage, verstaerkung)


def _zweites() -> List[Feld]:
    return [Feld("b_2", "b_2", MM, T("Breite des zweiten Holzes, bei zweien die eines einzelnen"), 0,
                 beschriftung=T("Breite"), schritt=20),
            Feld("h_2", "h_2", MM, T("Höhe des zweiten Holzes, quer zu seiner Faser"), 0,
                 beschriftung=T("Höhe"), schritt=20),
            Feld("gamma", r"\gamma", GRAD, T("Winkel zwischen Stab und zweitem Holz"), 0,
                 beschriftung=T("Winkel zum Stab"), schritt=5,
                 hinweis=T("Vom Stab aus nach oben gedreht, 90° ist rechtwinklig"))]


#: Die Zahlen der beiden Hölzer.
VORGABEN_ANSCHLUSS = (
    Gruppe(T("Stab"), _stab, nach=("lage", "verstaerkung")),
    Gruppe(T("Zweites Holz"), _zweites),
)


@dataclass(frozen=True)
class Form(Holzende):
    """Die Masse der Kreuzung in m, ihr Schnittpunkt bei null."""

    lagen: Union[Laschenlagen, Einzellagen]
    anordnung: Anordnung
    b_2: float
    h_2: float
    gamma: float
    """Der Winkel des zweiten Holzes, Grad."""

    dreht: bool
    """Ob eine Kombination ein Moment in die Bolzen bringt."""

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """Die Form aus den Wahlen (:attr:`Gekreuzt.WAHLEN`) und je Feld seiner Zahl in SI."""
        w = SimpleNamespace(**wahlen)
        teile = cls.gemeinsam(w, zahl)
        b, b_2 = zahl("b"), zahl("b_2")
        lagen = {Anordnung.EINZELN: Einzellagen(b, b_2), Anordnung.ZANGE: Laschenlagen(b, b_2),
                 Anordnung.MITTE: Laschenlagen(b_2, b)}[w.anordnung]
        return cls(stift=bolzen(w), lagen=lagen, anordnung=w.anordnung, b_2=b_2, h_2=zahl("h_2"),
                   gamma=math.degrees(zahl("gamma")), dreht=w.dreht,
                   u=-(teile["a_3"] + teile["bild"].breite / 2.0), **teile)

    @property
    def zweites_doppelt(self) -> bool:
        """Ob das zweite Holz aus zweien besteht, zwischen denen der Stab liegt."""
        return self.anordnung is Anordnung.MITTE

    def zweites(self, art: Holzart) -> Holzanschluss:
        """Das durchlaufende Holz, eines davon, wo es zwei sind."""
        paar = self.zweites_doppelt
        return self.holz(art, h=self.h_2, dicke=self.b_2, rolle="holz_2", anteil=0.5 if paar else 1.0,
                         ort=T("ein Holz des zweiten") if paar else T("das zweite Holz"),
                         winkel=self.gamma, hoehe="h_2")

    @property
    def orte_im_zweiten(self) -> List[Tuple[float, float]]:
        """Wo die Bolzen im zweiten Holz sitzen: längs seiner Faser und über seiner Achse, m."""
        c, q = math.cos(math.radians(self.gamma)), math.sin(math.radians(self.gamma))
        return [(x * c + (z + self.versatz) * q, (z + self.versatz) * c - x * q)
                for x, z in self.bild.punkte()]

    # -- Ob sie geht --------------------------------------------------------

    def pruefen(self) -> List[str]:
        """Dazu die Abstände im zweiten Holz: zu seinem Rand und untereinander."""
        saetze, m = super().pruefen(), self.stift.groesse.mindest
        orte = self.orte_im_zweiten
        rand = self.h_2 / 2.0 - max(abs(z) for _, z in orte)
        if rand < m.a_4 * 1e-3 - TOLERANZ:
            saetze.append(T("Im zweiten Holz ist ein Bolzen zu nah am Rand: {ist:.0f} mm, es braucht "
                            "mindestens {ab:.0f} mm ({stelle}).", ist=rand * 1e3, ab=m.a_4,
                            stelle=normstelle(TABELLE_20)))
        ist, anteil = min(self._luecken(orte), key=lambda x: x[1], default=(0.0, 1.0))
        if anteil < 1.0 - 1e-9:
            saetze.append(T("Im zweiten Holz sind zwei Bolzen zu nah beieinander: {ist:.0f} mm, es "
                            "braucht in dieser Richtung mindestens {ab:.0f} mm ({stelle}).",
                            ist=ist * 1e3, ab=math.ceil(ist * 1e3 / anteil),
                            stelle=normstelle(TABELLE_20)))
        return saetze

    def _luecken(self, orte: List[Tuple[float, float]]) -> Iterator[Tuple[float, float]]:
        """
        Je Abstand zweier Bolzen im zweiten Holz, m, wie viel des kleinsten er
        ist. Vom obersten und vom untersten der ersten Spalte aus kommen alle vor.
        """
        m = self.stift.groesse.mindest
        for a, b in {orte[0], orte[self.bild.reihen - 1]}:
            for x, z in orte:
                if math.hypot(x - a, z - b) > TOLERANZ:
                    yield math.hypot(x - a, z - b), math.hypot((x - a) / m.a_1, (z - b) / m.a_2) * 1e3

    def nur_einer(self) -> List[str]:
        """Ein Gelenk darf ein einzelner Bolzen sein: gegen Verdrehen hält ihn, was am Stab sonst hängt."""
        return [T("Ein einzelner Bolzen trägt kein Moment: es braucht mindestens zwei.")
                ] if self.dreht else []

    def nicht_geprueft(self) -> Sequence[str]:
        schief = [T("Das Verdrehen der Hölzer um ihre eigene Achse, weil sie nebeneinander liegen.")
                  ] if self.anordnung is Anordnung.EINZELN else []
        return (T("Das zweite Holz unter seinen eigenen Kräften, geschwächt durch die Löcher; auch, "
                  "dass es auf beiden Seiten weit genug weiterläuft."), *schief,
                *super().nicht_geprueft())

    # -- Für die Nachweise --------------------------------------------------

    def bausteine(self, holzart: Callable[[str], Holzart]) -> Bausteine:
        zange = self.anordnung is Anordnung.ZANGE
        stab = self.holz(holzart("holz"), dicke=self.b, anteil=0.5 if zange else 1.0,
                         ort=T("ein Holz des Stabs") if zange else T("der Stab"),
                         ausmitte=0.0 if self.zweites_doppelt else self.b / 2.0)
        zweites = self.zweites(holzart("holz_2"))
        folge = (zweites, stab) if self.zweites_doppelt else (stab, zweites)
        return Bausteine(gruppen=(), schnitte=(), stifte=Stiftanschluss(
            self.stift, self.bild, self.lagen, folge))

    def zeichnung(self) -> List[Sicht]:
        """Die Kreuzung von der Seite und der Schnitt längs des Stabs."""
        return kreuz_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return kreuz_bild.raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "holz": {
        "zeilen": [
            [T("Der Stab"), T("das Holz, das hier endet: V, N und M sind seine Kräfte, im "
                              "Schnittpunkt der beiden Achsen. Dort liegt auch die Mitte der "
                              "Bolzen")],
            *hilfe.HOLZENDE["zeilen"][1:],
        ],
    },
    "zweites": {
        "zeilen": [
            [T("Was"), T("das Holz, an dem der Stab hängt. Es läuft auf beiden Seiten weiter")],
            [T("Winkel"), T("vom Stab aus nach oben gedreht. Bei 90° drückt der Bolzen hier quer "
                            "zur Faser, wenn er im Stab längs drückt: das trägt weniger")],
            [T("Querzug"), T("zieht der Stab quer zur Faser, reisst er dieses Holz auf. Sitzen "
                             "die Bolzen weit genug vom gezogenen Rand weg, braucht es "
                             "keine Verstärkung")],
        ],
    },
    "bolzen": hilfe.BOLZEN,
    "abstaende": {
        "zeilen": [
            [T("Zwei Hölzer"), T("die Abstände müssen in beiden stimmen. Darum sind die üblichen "
                                 "in beide Richtungen gleich")],
            *hilfe.STIFTABSTAENDE["zeilen"],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte am Ende des Stabs")],
            ["V", T("die Querkraft des Stabs, quer zu seiner Faser")],
            ["N", T("die Normalkraft des Stabs, Zug ist positiv")],
            ["M", T("ein Moment, das die Bolzen drehen; in einem Gelenk null")],
            hilfe.KOMBINATIONEN_AM_HOLZ["zeilen"][-1],
        ],
    },
}


class Gekreuzt(MitBolzen):
    """Ein Stab an einem zweiten Holz -- ``stoffe`` je Rolle: ``holz`` und ``holz_2``."""

    WAS = T("Gekreuzte Hölzer")
    HILFE = HILFE
    VORGABEN = (*VORGABEN_BOLZEN, *VORGABEN_ANSCHLUSS)
    FORM = Form
    MASSE = (*MitBolzen.MASSE, "b_2", "h_2")
    NACHWEISE = am_holz.MIT_BOLZEN
    STEIFIGKEIT = T("Der ganzen Kreuzung längs des Stabs, mit der Holzfeuchte")
    WAHLEN = (*MitBolzen.WAHLEN, "anordnung", "dreht")

    anordnung: Anordnung
    dreht: bool

    def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        zahlen = dict(holz=self.stoffe["holz"].name, b=f.b * 1e3, h=f.h * 1e3,
                      zweites=self.stoffe["holz_2"].name, b_2=f.b_2 * 1e3, h_2=f.h_2 * 1e3,
                      gamma=f.gamma, n=f.bild.anzahl, bolzen=f.stift.name, klasse=self.klasse.value)
        if f.anordnung is Anordnung.EINZELN:
            p.text(T("{holz}, {b:.0f} × {h:.0f} mm, neben {zweites}, {b_2:.0f} × {h_2:.0f} mm, unter "
                     "{gamma:.0f}°, mit {n} {bolzen} {klasse}.", **zahlen))
        elif f.anordnung is Anordnung.ZANGE:
            p.text(T("Eine Zange aus zweimal {holz}, je {b:.0f} × {h:.0f} mm, um {zweites}, {b_2:.0f} × "
                     "{h_2:.0f} mm, unter {gamma:.0f}°, mit {n} {bolzen} {klasse}.", **zahlen))
        else:
            p.text(T("{holz}, {b:.0f} × {h:.0f} mm, zwischen zweimal {zweites}, je {b_2:.0f} × "
                     "{h_2:.0f} mm, unter {gamma:.0f}°, mit {n} {bolzen} {klasse}.", **zahlen))
        self.schlupf_schreiben(p)

    def hebelarm_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        p.text(T("V, N und M gelten im Schnittpunkt der Achsen. Dort liegt die Mitte der Bolzen: es "
                 "gibt keinen Hebelarm."))

    def annahme(self) -> str:
        return T("Die Hölzer sind miteinander gebohrt, 1 mm grösser als der Bolzen ({stelle}). In den "
                 "Fugen liegt der glatte Schaft, unter Kopf und Mutter je eine Unterlagsscheibe. Dass "
                 "die Hölzer aufeinander reiben, zählt nicht.", stelle=normstelle(REFERENZ_LOCHSPIEL))

    def schraeg_schreiben(self, K_1: Wert, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Wert:
        """Quer zur Faser ist ein Bolzen halb so steif, schräg geradlinig dazwischen (Tabelle 21)."""
        gamma = math.degrees(e.g("gamma").si)
        spitz = min(gamma, 180.0 - gamma)
        teil = 1.0 - spitz / 180.0
        zahl = e["gamma"] if gamma <= 90.0 else w.wert("gamma_s", r"\gamma'", Groesse(spitz, GRAD), 0)
        K = w.wert("K_g", r"K_{ser,1,\gamma}", Groesse(K_1.groesse.si / 1e3 * teil, N_PRO_MM), 0)
        p.formel(K, r"@K \cdot \left(1 - 0.5 \cdot \frac{@g}{90^{\circ}}\right)",
                 {"K": K_1, "g": zahl}, titel=T("Im zweiten Holz liegt die Kraft schräg oder quer"),
                 referenz=TABELLE_21, name="Verschiebungsmodul eines Stifts schräg zur Faser")
        return K

    def legende(self, b: Verbindungsbefund) -> List[str]:
        werte = am_meisten(self, b, lambda w: w.holz)
        return [T("Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen zusammen.",
                  **werte)] if werte else []
