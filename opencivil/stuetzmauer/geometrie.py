"""
opencivil/stuetzmauer/geometrie.py -- die Form einer Stützmauer und ihre Körper.

VERANTWORTUNG:
Die Masse der Mauer je Bauart (:class:`Winkelform`, :class:`Gewichtsform`),
was an ihnen nicht stimmt (:func:`pruefen`), und die Körper, die auf die
Sohle drücken: der Beton (:meth:`Form.beton`), der Boden dahinter und davor
(:func:`boden_hinten`, :func:`boden_vorn`), je mit Gewicht und Lage
(:class:`Koerper`).

DIE MAUER IM SCHNITT:
Je Meter. x zählt ab der Vorderkante der Sohle nach hinten, zum Boden, den
die Mauer stützt; z ab der Oberkante der Mauer nach unten, bis zur Sohle in
der Tiefe H. Das Gelände hinter der Mauer beginnt an ihrer Oberkante und
steigt unter β; vorn liegt es waagrecht, die Sohle t darunter.

- Winkelstützmauer: eine Wand auf einer Fussplatte. Die Rückseite der Wand
  ist lotrecht, die Vorderseite geneigt, wo die Wand unten dicker ist als
  oben.
- Schwergewichtsmauer: ein Trapez, oben d_o breit. Unten reicht die
  Vorderseite um a_V weiter nach vorn, die Rückseite um a_H weiter nach
  hinten -- negativ, wo sich die Mauer an den Boden lehnt.

DER BODEN:
Die Schichten liegen ab der Oberkante der Mauer waagrecht untereinander,
vorn wie hinten. Was über der Oberkante liegt, ist die oberste. Unter dem
Grundwasserspiegel wiegt der Boden gesättigt, γ_g; das Wasser unter der
Sohle hebt für sich (:mod:`.kraefte`).

EINHEITEN:
Längen in m, Raumlasten in kN/m³, Kräfte in kN/m, Winkel in Grad -- blanke
Zahlen, wie beim Erddruck (:mod:`opencivil.erddruck.wand`).
"""

from __future__ import annotations

import math
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple

from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.erddruck.wand import Schicht

#: Wie nah zwei Längen beieinander liegen dürfen, um als dieselbe zu gelten, in m.
TOLERANZ = 1e-9


class Bauart(Wahl):
    """Womit die Mauer den Boden hält."""

    WINKEL = ("winkel", T("Winkelstützmauer"),
              T("Eine bewehrte Wand auf einer Fussplatte: der Boden auf der Platte hält sie."))
    GEWICHT = ("gewicht", T("Schwergewichtsmauer"),
               T("Eine dicke Mauer aus unbewehrtem Beton: ihr eigenes Gewicht hält sie."))


@dataclass(frozen=True)
class Koerper:
    """Ein Körper, der auf die Sohle drückt: sein Gewicht je Meter und wo es angreift."""

    kurz: str
    name: str
    zeichen: str
    """Sein Zeichen in der Herleitung, etwa ``G_W``."""

    G: float
    """In kN/m."""

    x: float
    """Ab der Vorderkante der Sohle, in m."""


class Form(ABC):
    """Was die Rechnung an der Sohle von jeder Bauart braucht -- siehe Dateikopf."""

    VORN: str
    """Wie der Boden heisst, der vorn auf ihr liegt."""

    H: float
    """Von der Sohle bis zur Oberkante, in m."""

    B: float
    """Die Breite der Sohle."""

    l_H: float
    """Wie weit hinter der Mauer Boden auf ihrer Fussplatte liegt -- null ohne Platte."""

    x_R: float
    """Die Rückseite an der Oberkante, ab der Vorderkante der Sohle."""

    x_kopf: float
    """Die Mitte der Mauer an ihrer Oberkante: dort greift eine Last am Kopf an."""

    h_W: float
    """Wie hoch die Wand ist: von der Oberkante bis zur Fussplatte, ohne Platte bis zur Sohle."""

    alpha: float
    """Die Neigung der Fläche, auf die der Erddruck wirkt, in Grad, wie beim Erddruck gezählt."""

    @abstractmethod
    def vorderseite(self, z: float) -> float:
        """Wo die Vorderseite in der Tiefe z liegt."""

    @abstractmethod
    def druckflaeche(self, z: float) -> float:
        """Wo die Fläche, auf die der Erddruck wirkt, in der Tiefe z liegt."""

    @abstractmethod
    def beton(self, gamma: float) -> List[Koerper]:
        """Der Beton, mit seiner Raumlast ``gamma``."""

    @abstractmethod
    def pruefen(self) -> List[str]:
        """Was an den Massen nicht stimmt, je ein Satz."""


@dataclass(frozen=True)
class Winkelform(Form):
    """Die Masse einer Winkelstützmauer. Der Erddruck wirkt am Ende ihrer Fussplatte."""

    VORN = T("Boden auf der Fussplatte vorn")

    H: float
    """Von der Sohle bis zur Oberkante, in m."""

    d_o: float
    """Dicke der Wand oben."""

    d_u: float
    """Dicke der Wand unten, an der Fussplatte."""

    h_F: float
    """Dicke der Fussplatte."""

    l_V: float
    """Wie weit die Fussplatte vor die Wand reicht."""

    l_H: float
    """Wie weit sie hinter die Wand reicht."""

    @property
    def B(self) -> float:
        """Die Breite der Sohle."""
        return self.l_V + self.d_u + self.l_H

    @property
    def h_W(self) -> float:
        """Die Höhe der Wand über der Fussplatte."""
        return self.H - self.h_F

    @property
    def x_R(self) -> float:
        """Die Rückseite der Wand, ab der Vorderkante der Sohle."""
        return self.l_V + self.d_u

    @property
    def x_kopf(self) -> float:
        """Die Mitte der Wand an ihrer Oberkante: dort greift eine Last am Kopf an."""
        return self.x_R - self.d_o / 2.0

    def dicke(self, z: float) -> float:
        """Die Dicke der Wand in der Tiefe z."""
        return self.d_o + (self.d_u - self.d_o) * z / self.h_W

    @property
    def alpha(self) -> float:
        return 0.0

    def vorderseite(self, z: float) -> float:
        return self.x_R - self.dicke(z)

    def druckflaeche(self, z: float) -> float:
        return self.B

    def beton(self, gamma: float) -> List[Koerper]:
        """Wand und Fussplatte."""
        d_o, d_u = self.d_o, self.d_u
        # Der Schwerpunkt des Trapezes ab der lotrechten Rückseite.
        s = (d_o ** 2 + d_o * d_u + d_u ** 2) / (3.0 * (d_o + d_u))
        return [Koerper("wand", T("Wand"), "G_W", gamma * 0.5 * (d_o + d_u) * self.h_W,
                        self.x_R - s),
                Koerper("platte", T("Fussplatte"), "G_F", gamma * self.B * self.h_F,
                        self.B / 2.0)]

    def pruefen(self) -> List[str]:
        saetze = []
        if self.h_F >= self.H - TOLERANZ:
            saetze.append(T("Die Fussplatte ist mit h_F = {h_F:g} m so dick wie die ganze Mauer "
                            "mit H = {H:g} m: für die Wand bleibt nichts.", h_F=self.h_F,
                            H=self.H))
        if self.d_o > self.d_u + TOLERANZ:
            saetze.append(T("Die Wand ist oben mit d_o = {d_o:g} m dicker als unten mit d_u = "
                            "{d_u:g} m.", d_o=self.d_o, d_u=self.d_u))
        return saetze


@dataclass(frozen=True)
class Gewichtsform(Form):
    """Die Masse einer Schwergewichtsmauer. Der Erddruck wirkt auf ihre Rückseite."""

    VORN = T("Boden auf der Vorderseite")

    H: float
    d_o: float
    """Die Breite oben."""

    a_V: float
    """Wie weit die Vorderseite unten weiter nach vorn reicht als oben."""

    a_H: float
    """Wie weit die Rückseite unten weiter nach hinten reicht als oben -- negativ: weniger weit."""

    @property
    def B(self) -> float:
        return self.a_V + self.d_o + self.a_H

    @property
    def l_H(self) -> float:
        return 0.0

    @property
    def x_R(self) -> float:
        return self.a_V + self.d_o

    @property
    def x_kopf(self) -> float:
        return self.a_V + self.d_o / 2.0

    @property
    def h_W(self) -> float:
        return self.H

    @property
    def alpha(self) -> float:
        return -math.degrees(math.atan2(self.a_H, self.H))

    def vorderseite(self, z: float) -> float:
        return self.a_V * (1.0 - z / self.H)

    def druckflaeche(self, z: float) -> float:
        return self.x_R + self.a_H * z / self.H

    def bis(self, z: float) -> "Gewichtsform":
        """Die Mauer über der Tiefe ``z``: wieder eine Schwergewichtsmauer, ihre Sohle ist die Fuge."""
        return Gewichtsform(z, self.d_o, self.a_V * z / self.H, self.a_H * z / self.H)

    def beton(self, gamma: float) -> List[Koerper]:
        # Drei Teile: das Dreieck vorn, das Rechteck, das Dreieck hinten -- fehlt es, zieht es ab.
        teile = [(self.a_V / 2.0, self.a_V * 2.0 / 3.0), (self.d_o, self.x_kopf),
                 (self.a_H / 2.0, self.x_R + self.a_H / 3.0)]
        breite = sum(b for b, _ in teile)
        return [Koerper("mauer", T("Mauer", zusammenhang="koerper"), "G_M",
                        gamma * breite * self.H, sum(b * x for b, x in teile) / breite)]

    def pruefen(self) -> List[str]:
        if self.B > TOLERANZ:
            return []
        return [T("Die Rückseite läuft mit a_H = {a_H:g} m so weit nach vorn, dass unten keine "
                  "Breite bleibt.", a_H=self.a_H)]


def pruefen(form: Form, t: float) -> List[str]:
    """Was an der Form nicht stimmt, je ein Satz -- leer, wo sie sich rechnen lässt."""
    saetze = form.pruefen()
    if t >= form.H - TOLERANZ:
        saetze.append(T("Die Sohle liegt t = {t:g} m unter dem Gelände vorn, die Mauer ist nur "
                        "H = {H:g} m hoch: sie stützte nichts.", t=t, H=form.H))
    return saetze


def ohne_boden(dicken: Sequence[float], H: float) -> Optional[str]:
    """
    Was an den Schichten fehlt, damit unter der Sohle in der Tiefe ``H``
    Boden liegt -- ein Satz ohne Punkt, ``None``, wo nichts fehlt.
    """
    if not dicken:
        return T("noch keine Schicht – unter «Schichten» eine anlegen")
    if sum(dicken) <= H + TOLERANZ:
        return T("die Schichten enden {tiefe:.2f} m unter der Oberkante der Mauer, die Sohle "
                 "liegt {H:.2f} m tief – unter «Schichten» eine Schicht anlegen oder dicker "
                 "machen", tiefe=sum(dicken), H=H)
    return None


def _lagen(schichten: Sequence[Schicht], t_w: float, oben: float,
           unten: float) -> List[Tuple[float, float, float]]:
    """
    Der Boden zwischen zwei Tiefen in Lagen gleicher Raumlast: von, bis und
    die Raumlast -- über dem Spiegel ``t_w`` feucht, darunter gesättigt.
    """
    lagen, z = [], 0.0
    for s in schichten:
        a, b = max(z, oben), min(z + s.dicke, unten)
        z += s.dicke
        if b - a <= TOLERANZ:
            continue
        mitte = min(max(t_w, a), b)
        lagen += [(von, bis, gamma) for von, bis, gamma in ((a, mitte, s.gamma),
                                                            (mitte, b, s.gamma_g))
                  if bis - von > TOLERANZ]
    return lagen


def boden_hinten(form: Form, schichten: Sequence[Schicht], beta: float,
                 t_w: float) -> List[Koerper]:
    """
    Der Boden auf der Fussplatte hinter der Wand, bis zur Oberkante der
    Mauer, und was unter geneigtem Gelände darüber liegt, ein Dreieck.
    """
    if form.l_H <= TOLERANZ:
        return []
    G = sum(gamma * (bis - von) * form.l_H
            for von, bis, gamma in _lagen(schichten, t_w, 0.0, form.h_W))
    koerper = [Koerper("boden", T("Boden auf der Fussplatte hinten"), "G_B", G,
                       form.x_R + form.l_H / 2.0)]
    keil = 0.5 * form.l_H ** 2 * math.tan(math.radians(beta))
    if keil > TOLERANZ:
        koerper.append(Koerper("keil", T("Boden über der Oberkante der Mauer"), "G_K",
                               schichten[0].gamma * keil, form.x_R + 2.0 * form.l_H / 3.0))
    return koerper


def boden_vorn(form: Form, schichten: Sequence[Schicht], t: float, t_w: float) -> List[Koerper]:
    """
    Der Boden über der Sohle vor der Wand, vom Gelände vorn an: auf der
    Fussplatte und auf einer geneigten Vorderseite -- keiner, wo beides nur
    bis ans Gelände reicht. ``t_w`` ist der Spiegel vorn, ab der Oberkante der
    Mauer.
    """
    G = M = 0.0
    for von, bis, gamma in _lagen(schichten, t_w, form.H - t, form.h_W):
        a, b = form.vorderseite(von), form.vorderseite(bis)
        G += gamma * (bis - von) * (a + b) / 2.0
        M += gamma * (bis - von) * (a * a + a * b + b * b) / 6.0
    if G <= TOLERANZ:
        return []
    return [Koerper("vorn", form.VORN, "G_V", G, M / G)]


def last_vorn(form: Winkelform, schichten: Sequence[Schicht], t: float, t_w: float) -> float:
    """
    Was der Boden vorn je m² auf die Fussplatte drückt. Über einer geneigten
    Vorderseite liegt dazu ein Keil auf der Wand: er gehört nicht hierher.
    """
    return sum(gamma * (bis - von)
               for von, bis, gamma in _lagen(schichten, t_w, form.H - t, form.h_W))
