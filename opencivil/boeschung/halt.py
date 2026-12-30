"""
opencivil/boeschung/halt.py -- was Wände und Anker einem Gleitkörper entgegenhalten.

VERANTWORTUNG:
Je Gleitkörper, was jede Wand (:class:`Wandhalt`) und jeder Anker
(:class:`Ankerhalt`) gegen seine Bewegung hält, und die Summe ΔR_d: im
Nachweis neben R_d, Gl. (19) von SIA 267:2013, 5.4.4.1. :class:`Halt`
rechnet das für jeden Gleitkörper einer Böschung und merkt sich den Dübel
einer Wand je Stelle, an der eine Gleitfläche sie kreuzt -- die Suche fragt
Tausende Male.

WIE EINE KRAFT ZÄHLT:
Was eine Kraft am Gleitkörper treibt, sagt er selbst
(:meth:`~opencivil.boeschung.lamellen.Gleitkoerper.treibt`): beim Kreis ihr
Moment um den Mittelpunkt, nach Janbu ihre waagrechte Kraft und ihre
lotrechte mal tan α. Was ein Anker hält, ist, was seine Kraft vom Treiben
abzieht: ΔR = −E_K. Die Reibung, die sie quer zur Gleitfläche weckt, zählt
nicht -- nach Vorgabe, nicht nachgeschlagen: das Buch führt die lotrechte
Komponente als Last der Lamelle (Kap. 14.4, Tabelle 14.26), mit ihrer
Reibung; ohne sie liegt ΔR auf der sicheren Seite.

DER ANKER (SIA 267:2013, 10.5):
Vorgespannt mit der Festsetzkraft P_0. Hält das Tragwerk, bis es versagt,
ohne den Anker voll zu dehnen, zählt die Kraft, die dann in ihm steckt:
R_d = γ_A · P_0 (Gl. (58)), höchstens R_k / γ_M (Gl. (60)) -- je Meter
durch den Abstand s der Anker geteilt. Er hält einen Gleitkörper, wenn sein
Kopf an ihm liegt und er die Gleitfläche kreuzt: ganz, wo sie ihn vor dem
Verankerungskörper kreuzt, in diesem linear weniger, bis null an seinem
Ende (10.5.4.2). Kreuzt sie ihn nicht, liegt er ganz im Gleitkörper und
hält nichts.

DIE WAND:
Kreuzt die Gleitfläche eine Wand, wirkt deren Teil darunter wie ein Dübel
(Huder, im Buch Kap. 14.4): Er hält S_d längs der Gleitfläche, gerechnet wie
der Pfahl quer zu seiner Achse (:func:`~opencivil.pfahl.erdwiderstand.brueche`),
mit frei drehbarem Kopf an der Gleitfläche, dem Biegewiderstand M_Rd und
dem Erdwiderstand je Meter Wand::

    p_d = η · (e_p − max(0; e_a)) / γ_M      γ_M = 1.4, η = 1.0  (Gl. (13), (14))

Mit langem Fuss und gleichförmigem p ist der kleinste Bruch ein Gelenk, und
S = √(2 · p · M) -- die Formel des Buchs. Wie beim Pfahldübel gilt der
kleinere der Widerstände von Boden und Bauteil (5.3.5.8): ΔR_d = min(S_d;
V_Rd). Von Hand ist ΔR_d eingegeben. Beim Kreis zählt S längs der
Gleitfläche, also ganz; nach Janbu waagrecht, wie im Buch.

NACH VORGABE, NICHT NACHGESCHLAGEN (notizbuch/Notizen/Annahmen.md):
- Der Erdwiderstand vor der Wand nach Rankine, ohne Wandreibung, aus der
  Säule auf der Seite, auf die der Körper zu rutscht -- dort liegt das
  Gelände an einer Baugrube tiefer, p also kleiner. Über diesem Gelände
  hält nichts.
- Die Wand gilt dabei als lotrecht: die Tiefen zählen lotrecht ab dem
  Gelände an der Stelle, an der die Gleitfläche sie kreuzt.
- Freies Wasser über dem Gelände ändert σ'_v nicht; drainiert zählt σ'_v,
  undrainiert σ_v des Bodens allein.

EINHEITEN:
Kräfte in kN je m Böschung, ein Anker in kN, Momente in kNm/m, Orte in m.
Die Rechnung des Pfahls rechnet in denselben Zahlen: sie kennt keine Einheit.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple, Union

from opencivil.boeschung.lamellen import Gleitkoerper
from opencivil.boeschung.modell import TOLERANZ, Anker, Boeschung, Punkt, Wand, Wandwiderstand
from opencivil.core.einheiten import kleinstes
from opencivil.core.sprache import T
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.geotechnik.profil import Profil
from opencivil.pfahl.erdwiderstand import Bruch, Erdwiderstand, Festigkeit, Linie, brueche

#: Der Widerstandsbeiwert und der Umrechnungsfaktor des Erdwiderstands vor einer Wand.
GAMMA_M = 1.4
ETA = 1.0
REFERENZ_ERDWIDERSTAND = "SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14)"

#: Der kleinere Widerstand von Boden und Bauteil zählt.
REFERENZ_DUEBEL = "SIA 267:2013, 5.3.5.8; Buch, Kap. 14.4"

#: Was ein Anker im Grenzzustand Typ 3 hält.
REFERENZ_ANKER = "SIA 267:2013, 10.5.2.2.3, Gl. (58) bis (60)"
REFERENZ_VERANKERUNG = "SIA 267:2013, 10.5.4.2"

#: Wie fein die Lage eines Bruchs der Wand gesucht wird, in m -- gröber als beim
#: Pfahl: die Suche fragt nach jeder Kreuzung neu, und S ändert sich nahe seinem
#: kleinsten Wert kaum.
SCHRITT = 0.05

def bruchart(i: int, lage: str) -> str:
    """
    Wie der Bruch ``i`` einer Wand heisst, in der Folge, in der :func:`brueche`
    sie gibt -- ein Satzteil hinter «sie», ``lage`` die Lage des Bruchs unter
    der Gleitfläche, in m.
    """
    return (T("dreht sich unter der Gleitfläche als Ganzes, um einen Punkt {lage} m unter ihr",
              lage=lage),
            T("knickt in einem Gelenk {lage} m unter der Gleitfläche", lage=lage),
            T("verschiebt sich als Ganzes"))[i]

#: Wie es heisst, wo vor ihr unter der Gleitfläche kein Boden liegt: dort hält sie nichts.
OHNE_BODEN = T("hat unter der Gleitfläche keinen Boden vor sich")


@dataclass(frozen=True)
class Ankerhalt:
    """Was ein Anker einem Gleitkörper entgegenhält -- oder, warum nichts (:attr:`grund`)."""

    anker: Anker
    grund: str = ""
    """Warum er nichts hält, als Satzteil hinter seinem Namen -- leer, wo er hält."""

    c: Optional[float] = None
    """Wo die Gleitfläche ihn kreuzt, ab seinem Kopf, in m."""

    anteil: float = 0.0
    """Welcher Teil seiner Kraft zählt (10.5.4.2)."""

    T: float = 0.0
    """Die Kraft, die zählt, in kN/m: R_d / s · Anteil."""

    delta_R: float = 0.0
    """Was er vom Treiben abzieht, in kN/m."""

    @property
    def name(self) -> str:
        return self.anker.name

    @property
    def kreuzung(self) -> Optional[Punkt]:
        """Wo die Gleitfläche ihn kreuzt, in m -- None, wo nicht."""
        if self.c is None:
            return None
        a, t = self.anker, self.c / self.anker.laenge
        return (a.kopf[0] + t * (a.ende[0] - a.kopf[0]), a.kopf[1] + t * (a.ende[1] - a.kopf[1]))


@dataclass(frozen=True)
class Wandhalt:
    """Was eine Wand einem Gleitkörper entgegenhält -- oder, warum nichts (:attr:`grund`)."""

    wand: Wand
    grund: str = ""
    kreuzung: Optional[Punkt] = None
    """Wo die Gleitfläche sie kreuzt, in m."""

    einbindung: float = 0.0
    """Wie weit sie darunter reicht, bis zu ihrem Fuss, in m."""

    duebel: Optional["Duebel"] = None
    """Gerechnet: der Dübel unter der Gleitfläche -- von Hand None."""

    delta_R: float = 0.0
    """Was sie hält, in kN/m."""

    @property
    def name(self) -> str:
        return self.wand.name


@dataclass(frozen=True)
class Duebel:
    """Der Teil einer Wand unter der Gleitfläche als Dübel: sein Erdwiderstand und sein Bruch."""

    gelaende: float
    """Wo das Gelände auf der Seite liegt, auf die der Körper rutscht, in m -- ab ihm zählen die Tiefen."""

    tiefe: float
    """Wie tief die Gleitfläche die Wand unter ihm kreuzt, in m -- negativ darüber."""

    linien: Tuple[Linie, ...]
    """p_d über die Tiefe, je Stück linear, in kN/m je m Wand."""

    bruch: Bruch
    """Der kleinste Bruch: S_d = :attr:`Bruch.H`."""

    art: str
    """Wie er bricht, als Satzteil hinter «sie», die Wand (:func:`bruchart`)."""


#: Was ein Gleitkörper von einer Wand oder einem Anker hält.
Haltekraft = Union[Wandhalt, Ankerhalt]


class Halt:
    """
    Die Wände und Anker einer Böschung, bereit für jeden Gleitkörper -- der
    Dübel einer Wand je Stelle gemerkt, an der eine Gleitfläche sie kreuzt.
    """

    def __init__(self, b: Boeschung, gamma_w: float) -> None:
        self.b, self.gamma_w = b, gamma_w
        self._duebel: Dict[Tuple[Wand, float, float, int], Duebel] = {}

    @property
    def leer(self) -> bool:
        """Ob die Böschung weder Wand noch Anker hat: dann hält nichts."""
        return not (self.b.waende or self.b.anker)

    def kraefte(self, k: Gleitkoerper) -> Tuple[Haltekraft, ...]:
        """Je Wand und je Anker, was sie dem Gleitkörper ``k`` entgegenhalten."""
        return (*(self.wand(k, w) for w in self.b.waende), *(anker(k, a) for a in self.b.anker))

    def summe(self, k: Gleitkoerper) -> float:
        """ΔR_d: was Wände und Anker zusammen halten, in kN/m."""
        return 0.0 if self.leer else sum(h.delta_R for h in self.kraefte(k))

    def wand(self, k: Gleitkoerper, w: Wand) -> Wandhalt:
        """Was die Wand ``w`` dem Gleitkörper ``k`` entgegenhält -- siehe Dateikopf."""
        laenge = w.laenge
        d = ((w.fuss[0] - w.kopf[0]) / laenge, (w.fuss[1] - w.kopf[1]) / laenge)
        c = k.austritt(w.kopf, d)
        if c is None or c >= laenge - TOLERANZ:
            return Wandhalt(w, grund=T("die Gleitfläche kreuzt sie nicht"))
        kreuzung = (w.kopf[0] + c * d[0], w.kopf[1] + c * d[1])
        if w.widerstand is Wandwiderstand.VON_HAND:
            return Wandhalt(w, kreuzung=kreuzung, einbindung=laenge - c, delta_R=w.R_d)
        schluessel = (w, round(kreuzung[0], 4), round(kreuzung[1], 4), k.richtung)
        if schluessel not in self._duebel:
            self._duebel[schluessel] = duebel(self.b, w, kreuzung, k.richtung, self.gamma_w)
        d_w = self._duebel[schluessel]
        return Wandhalt(w, kreuzung=kreuzung, einbindung=laenge - c, duebel=d_w,
                        delta_R=min(d_w.bruch.H, w.V_Rd))


def anker(k: Gleitkoerper, a: Anker) -> Ankerhalt:
    """Was der Anker ``a`` dem Gleitkörper ``k`` entgegenhält -- siehe Dateikopf."""
    laenge = a.laenge
    d = ((a.ende[0] - a.kopf[0]) / laenge, (a.ende[1] - a.kopf[1]) / laenge)
    if not k.traegt(a.kopf, d[0]):
        return Ankerhalt(a, grund=T("sein Kopf liegt nicht am Gleitkörper"))
    c = k.austritt(a.kopf, d)
    if c is None or c >= laenge - TOLERANZ:
        return Ankerhalt(a, grund=T("er liegt ganz im Gleitkörper"), c=c)
    frei = laenge - a.l_v
    anteil = 1.0 if c <= frei else (laenge - c) / a.l_v
    kraft = a.je_meter * anteil
    return Ankerhalt(a, c=c, anteil=anteil, T=kraft,
                     delta_R=-k.treibt(a.kopf, (kraft * d[0], kraft * d[1])))


def duebel(b: Boeschung, w: Wand, kreuzung: Punkt, richtung: int, gamma_w: float) -> Duebel:
    """
    Der Teil der Wand ``w`` unter der Gleitfläche, die sie bei ``kreuzung``
    kreuzt, als Dübel -- mit dem Boden auf der Seite ``richtung``, auf die
    der Körper rutscht. Siehe Dateikopf.
    """
    x, rechts = kreuzung[0], richtung > 0
    fuss = min(w.kopf[1], w.fuss[1])
    oben = b.gelaende(x, rechts)
    profil, festigkeiten = _profil(b, x, rechts, fuss, gamma_w)
    tiefe, unten = oben - kreuzung[1], oben - fuss
    erd = Erdwiderstand(profil, festigkeiten, breite=1.0)
    linien = tuple(Linie(li.schicht, li.oben, li.unten, ETA * li.p_oben / GAMMA_M,
                         ETA * li.p_unten / GAMMA_M)
                   for li in erd.linien(max(0.0, tiefe), unten))
    if not linien:
        return Duebel(oben, tiefe, (), Bruch(OHNE_BODEN, None, 0.0), OHNE_BODEN)
    alle = brueche(linien, tiefe, w.M_Rd, eingespannt=False, schritt=SCHRITT)
    i = kleinstes(range(len(alle)), lambda j: alle[j].H)
    lage = alle[i].lage
    return Duebel(oben, tiefe, linien, alle[i], bruchart(i, f"{lage:.2f}" if lage is not None else ""))


def _profil(b: Boeschung, x: float, rechts: bool, unten: float,
            gamma_w: float) -> Tuple[Profil, List[Festigkeit]]:
    """
    Die Säule bei ``x`` bis ``unten`` als Profil des Pfahls -- jede Schicht
    am Grundwasserspiegel geteilt: darüber wiegt sie γ, darunter γ_g --, je
    Stück mit seiner Festigkeit, charakteristisch.
    """
    oben = b.gelaende(x, rechts)
    y_w = b.wasserspiegel(x)
    dicken, raumlasten, festigkeiten = [], [], []
    for s, o, u in b.saeule(x, unten, rechts):
        boden = s.boden
        fest = (Festigkeit(True, phi=math.radians(boden.phi_k), c=boden.c_k)
                if boden.verhalten is Verhalten.DRAINIERT else Festigkeit(False, s_u=boden.s_u))
        teile = [(o, u, boden.gamma)] if y_w is None or y_w >= o else (
            [(o, u, boden.gamma_g)] if y_w <= u else [(o, y_w, boden.gamma), (y_w, u, boden.gamma_g)])
        for ob, un, gamma in teile:
            dicken.append(ob - un)
            raumlasten.append(gamma)
            festigkeiten.append(fest)
    t_w = math.inf if y_w is None else max(0.0, oben - y_w)
    return Profil(dicken, raumlasten, t_w, gamma_w), festigkeiten
