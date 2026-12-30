"""
opencivil/verbindungen/arten/schlitzblech.py -- ein Holz an Schlitzblechen mit Stabdübeln.

VERANTWORTUNG:
Das Ende eines Holzes mit einem bis vier Blechen in Schlitzen und
Stabdübeln, die durch alles gehen: wie die Bleche das Holz teilen, und was
nur dafür gilt. Alles andere, auch wo die Kräfte gelten, steht in
:mod:`.holz_an_blech` und :mod:`.holzende`.

DIE TEILUNG:
Zwei Seitenhölzer t_1 und zwischen den Blechen Mittelhölzer t_2. Als Regel
ist t_2 = 2 · t_1: so bekommt jedes Blech gleich viel Holz, und die Norm gibt
für beide Fugen eine Formel. Die Schlitze gehen über die ganze Höhe.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, List, Mapping

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import MM, N_PRO_MM2
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.verbindungen import hilfe, nachweise as am_blech, nachweise_holz as am_holz
from opencivil.verbindungen.arten import holz_bild
from opencivil.verbindungen.arten.holz_an_blech import Blechende, HolzAnBlech, randfelder
from opencivil.verbindungen.arten.holzende import (
    TOLERANZ, abstandsfelder, anzahlfelder, holzfelder,
)
from opencivil.verbindungen.mittel.stabduebel import REFERENZ_FLIESSMOMENT, Holzlagen, Stift
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht

REFERENZ_LOCH = "SIA 265:2012, 8.5.4"


# ===========================================================================
# Die Wahlen und Zahlen
# ===========================================================================


class Blechzahl(Wahl):
    """Wie viele Bleche im Holz stecken."""

    EINS = ("1", "1", T("Ein Blech in der Mitte: das Übliche bis etwa 160 mm Holzbreite"))
    ZWEI = ("2", "2", T("Zwei Bleche: vier Scherfugen je Stabdübel"))
    DREI = ("3", "3", T("Drei Bleche: sechs Scherfugen je Stabdübel"))
    VIER = ("4", "4", T("Vier Bleche: acht Scherfugen je Stabdübel"))

    @property
    def anzahl(self) -> int:
        return int(self.value)


class Teilung(Wahl):
    """Wo die Schlitze in der Breite liegen."""

    REGEL = ("regel", beschriftung(T("Gleichmässig")),
             T("Das Holz zwischen den Blechen ist doppelt so dick wie aussen"))
    EIGENE = ("eigene", beschriftung(T("Eigene Teilung")), T("Mit der Dicke t_1 des Seitenholzes"))


def _duebel() -> List[Feld]:
    return [*anzahlfelder(),
            Feld("f_uk", "f_{u,k}", N_PRO_MM2, T("Zugfestigkeit des Stabdübels"), 0,
                 REFERENZ_FLIESSMOMENT, beschriftung=T("Zugfestigkeit"), schritt=10,
                 hinweis=T("360 N/mm² für S235, 510 N/mm² für S355"))]


def _bleche(bleche: Blechzahl, teilung: Teilung) -> List[Feld]:
    eigene = bleche is not Blechzahl.EINS and teilung is Teilung.EIGENE
    return [*([Feld("t_1", "t_1", MM, T("Dicke des Seitenholzes"), 0,
                    beschriftung=T("Seitenholz"), schritt=5)] if eigene else []),
            Feld("t", "t", MM, T("Dicke eines Schlitzblechs"), 0, beschriftung=T("Blechdicke"),
                 schritt=1),
            Feld("s", "s", MM, T("Breite eines Schlitzes"), 0, beschriftung=T("Schlitz"),
                 schritt=1, hinweis=T("Üblich 2 mm mehr als das Blech")),
            *randfelder()]


#: Die Zahlen der Stabdübel, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
VORGABEN_STABDUEBEL = (
    Gruppe(T("Stabdübel"), _duebel),
    Gruppe(T("Abstände der Stabdübel"), abstandsfelder, nach=("groesse", "abstaende")),
)

#: Die Zahlen des Holzes und der Bleche.
VORGABEN_ANSCHLUSS = (
    Gruppe(T("Holz"), holzfelder, nach=("lage", "verstaerkung")),
    Gruppe(T("Schlitzbleche"), _bleche, nach=("bleche", "teilung")),
)


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Form(Blechende):
    """Die Masse des Anschlusses in m."""

    lagen: Holzlagen
    s: float

    BLECH = T("Schlitzblech")
    GESCHLITZT = True

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        """
        Die Form aus den Wahlen (:attr:`Schlitzblech.WAHLEN`) und je Feld
        seiner Zahl in SI -- aus dem Rechenwerk oder dem Eintrag.
        """
        w = SimpleNamespace(**wahlen)
        m, holz = w.bleche.anzahl, zahl("b") - w.bleche.anzahl * zahl("s")
        t_1 = zahl("t_1") if m > 1 and w.teilung is Teilung.EIGENE else holz / (2.0 * m)
        return cls(stift=Stift(w.groesse, zahl("f_uk")),
                   lagen=Holzlagen(m, t_1, (holz - 2.0 * t_1) / (m - 1) if m > 1 else 0.0),
                   s=zahl("s"), **cls.gemeinsam(w, zahl), u=zahl("u"))

    @property
    def blech_x(self) -> List[float]:
        """Die Mitte jedes Blechs in der Breite des Holzes, ab seiner Mitte."""
        erstes, schritt = self.lagen.t_1 + self.s / 2.0 - self.b / 2.0, self.lagen.t_2 + self.s
        return [erstes + i * schritt for i in range(self.lagen.bleche)]

    def pruefen(self) -> List[str]:
        saetze = super().pruefen()
        if self.t > self.s + TOLERANZ:
            saetze.append(T("Das Blech von {t:.0f} mm passt nicht in den Schlitz von {s:.0f} mm.",
                            t=self.t * 1e3, s=self.s * 1e3))
        if self.lagen.t_1 <= TOLERANZ or (self.lagen.bleche > 1 and self.lagen.t_2 <= TOLERANZ):
            saetze.append(T("Neben den Schlitzen bleibt kein Holz: es ist {b:.0f} mm breit.",
                            b=self.b * 1e3))
        return saetze

    def zeichnung(self) -> List[Sicht]:
        """Ansicht und Schnitt."""
        return holz_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return holz_bild.raum(self)


# ===========================================================================
# Das Bauteil
# ===========================================================================


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "holz": hilfe.HOLZENDE,
    "stabduebel": {
        "zeilen": [
            [T("Üblich"), T("⌀12 bis ⌀16 aus S235, das Holz ist vorgebohrt")],
            [T("Hintereinander"), T("mehrere in einer Reihe tragen je weniger, darum hilft eine "
                                    "Reihe mehr als eine Spalte mehr")],
        ],
    },
    "abstaende": hilfe.STIFTABSTAENDE,
    "bleche": {
        "zeilen": [
            [T("Anzahl"), T("jedes Blech gibt zwei Scherfugen mehr, macht aber das Holz "
                            "dazwischen dünner")],
            [T("Schlitz"), T("geht über die ganze Höhe des Holzes, üblich 2 mm breiter als das "
                             "Blech")],
            [T("Teilung"), T("gleichmässig bekommt jedes Blech gleich viel Holz. Weit daneben "
                             "gibt die Norm keine Formel, und die App sagt es")],
        ],
    },
    "kombinationen": hilfe.KOMBINATIONEN_AM_HOLZ,
}


class Schlitzblech(HolzAnBlech):
    """Ein Holz an Schlitzblechen."""

    WAS = T("Schlitzblech")
    HILFE = HILFE
    VORGABEN = (*VORGABEN_STABDUEBEL, *VORGABEN_ANSCHLUSS)
    FORM = Form
    WAHLEN = (*HolzAnBlech.WAHLEN, "bleche", "teilung")
    NACHWEISE = (*am_holz.NACHWEISE, am_blech.Lochleibung, am_blech.Lochriss,
                 am_blech.Blechspannung)

    bleche: Blechzahl
    teilung: Teilung

    def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        p.text(T("{holz}, {b:.0f} × {h:.0f} mm: {bleche} {bleche:Schlitzblech|Schlitzbleche} mit "
                 "{n} Stabdübeln {duebel}.", holz=self.stoffe["holz"].name, b=f.b * 1e3,
                 h=f.h * 1e3, bleche=f.lagen.bleche, n=f.bild.anzahl, duebel=f.stift.name))
        t_1 = w.laenge("t_1", "t_1", f.lagen.t_1)
        m = w.zahl("m", "m", f.lagen.bleche, stellen=0)
        zahlen = {"b": e["b"], "m": m, "s": e["s"]}
        if "t_1" in e:
            t_1 = e["t_1"]
        else:
            p.formel(t_1, r"\frac{@b - @m \cdot @s}{2 \cdot @m}", zahlen,
                     titel=T("Dicke des Seitenholzes"), name="Seitenholz neben Schlitzblechen")
        if f.lagen.bleche > 1:
            p.formel(w.laenge("t_2", "t_2", f.lagen.t_2),
                     r"\frac{@b - @m \cdot @s - 2 \cdot @t}{@m - 1}", {**zahlen, "t": t_1},
                     titel=T("Dicke des Mittelholzes"), name="Mittelholz zwischen Schlitzblechen")

    def annahme(self) -> str:
        return T("Die Stabdübel sind gleich lang wie das Holz breit, das Holz ist vorgebohrt, "
                 "und das Loch im Blech ist 1 mm grösser als der Stabdübel ({stelle}).",
                 stelle=normstelle(REFERENZ_LOCH))
