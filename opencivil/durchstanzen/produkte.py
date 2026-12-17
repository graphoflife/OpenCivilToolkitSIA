"""
opencivil/durchstanzen/produkte.py -- Durchstanzbewehrung und Stahlpilze, wie man sie kaufen kann.

VERANTWORTUNG:
Die Produkte, aus denen die Bemessung wählt, mit ihren Regeln -- Typen,
Durchmesser, Höhen, Abstände, der Faktor des Gutachtens -- und woher jede
Zahl stammt. Gerechnet wird hier nichts, was über ein Produkt hinausgeht:
welches System die Stelle nimmt, sagt :mod:`.systeme`, die Anordnung um die
Stütze steht in :mod:`.bewehrung`, der Nachweis in :mod:`.nachweis`.

ANCOPLUS (AncoTech AG):
Doppelkopfanker aus B500B auf einer Montageleiste, je Leiste 2 bis 9 Anker
gleichen Durchmessers. Die Typen «D…» haben ungleiche Abstände: der erste Anker
liegt 0.375·d vom Rand der Stütze, bis und mit dem dritten folgen sie sich
im Abstand 0.60·d, danach 0.75·d. So hat es das Gutachten Muttoni /
Fernández Ruiz von 2007 für die erhöhte Obergrenze 3·k_r festgelegt
(Bericht 07-A05-R1c, zu SIA 262:2003, S. 5–6). Ein neueres Gutachten zu
SIA 262:2025 war nicht lesbar; die Regeln gelten darum **nach Vorgabe,
nicht nachgeschlagen**.

HALFEN HDB (Leviat):
Doppelkopfanker aus Betonstahl B500 auf einer Montageleiste, mit den
Durchmessern 12, 14, 16, 20 und 25 mm (Produktinformation Technik 09/2026,
S. 4–5). Den Faktor 3.5 anstelle der 2 in Gleichung (70) nennt die
Unterlage nach einem Gutachten, das nicht vorliegt; Abstände und Höhen
nennt sie nicht. Wie das Werkzeug HDB darum anordnet, sagt :mod:`.systeme`.

ZEUS (AncoTech AG):
Stahlpilze aus Stahlprofilen, als einfaches Kreuz, Doppelkreuz oder H-Kreuz,
s × s im Grundriss, Höhe h. Aus der Preisliste 12.2018 (S. 8–9). Profile,
Armlängen und Widerstände sind nicht veröffentlicht: den Widerstand des
Pilzes selbst (SIA 262:2025, 4.3.6.6.1) bestätigt der Hersteller.

EINHEITEN:
SI-Basis, Längen in m.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional, Tuple

from opencivil.core.sprache import T

#: Woher die Regeln von ancoPLUS stammen -- so steht es in der Herleitung, in
#: der Sprache der Seite; Namen, Jahr und Nummer bleiben.
QUELLE_ANCOPLUS = T("AncoTech, Gutachten Muttoni / Fernández Ruiz 2007 (07-A05-R1c) und "
                    "Preisliste ancoPLUS")
QUELLE_ZEUS = T("AncoTech, Preisliste ZEUS 12.2018")
QUELLE_HDB = "Leviat, Produktinformation Technik Halfen HDB, 09/2026"


@dataclass(frozen=True)
class Element:
    """
    Ein Durchmesser eines Systems der Durchstanzbewehrung (:mod:`.systeme`):
    ⌀, die lieferbaren Höhen h_A und bei ancoPLUS der Kennbuchstabe. Ein
    Bügel hat jede Höhe und keinen Buchstaben.
    """

    durchmesser: float
    h_min: float = 0.0
    h_max: float = math.inf
    buchstabe: str = ""

    @property
    def flaeche(self) -> float:
        """Die Querschnittsfläche eines Ankers."""
        return math.pi * self.durchmesser ** 2 / 4.0


#: Die Typen von ancoPLUS mit ihren Höhen h_A (Preisliste ancoPLUS, S. 6).
#: Bei 22, 25 und 28 mm nennt die Liste mehrere Buchstaben und für 25/28 auch
#: 26/30 mm; genommen ist der erste Buchstabe und der kleinere Durchmesser.
ANKERTYPEN: Tuple[Element, ...] = (
    Element(0.010, 0.125, 0.295, "X"),
    Element(0.012, 0.125, 0.315, "A"),
    Element(0.014, 0.125, 0.405, "B"),
    Element(0.016, 0.195, 0.405, "C"),
    Element(0.020, 0.215, 0.455, "G"),
    Element(0.022, 0.295, 0.455, "J"),
    Element(0.025, 0.345, 0.455, "O"),
    Element(0.028, 0.345, 0.455, "T"),
)

#: So viele Anker trägt eine Leiste -- nur ganze Elemente sind lieferbar.
ANKER_JE_LEISTE = range(2, 10)

#: Die Abstände der Typen «D…», in Vielfachen von d (siehe Dateikopf): vom
#: Rand der Stütze zum ersten Anker, bis zum dritten, danach.
ABSTAND_ERSTER = 0.375
ABSTAND_BIS_DRITTER = 0.60
ABSTAND_DANACH = 0.75

#: Höchstens so weit stehen zwei Leisten beim zweiten Anker auseinander, in
#: Vielfachen von d_v: das Gutachten 2007 (Regel 5) misst in d, SIA 262:2025,
#: 5.5.3.9, in d_v. An der Stütze ist das dasselbe, um einen Stahlpilz ist
#: d_v kleiner.
TANGENTIAL = 1.5

#: Die Durchmesser je statischer Höhe d (Gutachten 2007, Tabelle 1): bis zu
#: diesem d höchstens dieser Durchmesser; unter 0.160 m keiner.
GROESSTER_DURCHMESSER: Tuple[Tuple[float, float], ...] = (
    (0.180, 0.014), (0.220, 0.016), (0.260, 0.018), (0.340, 0.020), (0.600, 0.025),
    (math.inf, 0.030),
)
KLEINSTES_D = 0.160

#: Der Faktor des Gutachtens anstelle der 2 in Gleichung (70); die
#: Obergrenze 3.5 bleibt. Für Innenstützen, Wandenden und einspringende
#: Ecken 3·k_r, wenn die Köpfe auf der Druckseite höchstens d/10 tief liegen;
#: bei d/6 gilt wieder 2·k_r, dazwischen linear (Gutachten 2007, S. 5–7).
#: Für Rand- und Eckstützen 2.0 wie in der Norm -- die Software von 2026 nennt
#: dort 3.0, ein Gutachten dazu war nicht lesbar.
K_SYS_HOCH = 3.0
K_SYS_NORM = 2.0
GRENZE = 3.5

#: Die Durchmesser von HALFEN HDB in mm, dünnste zuerst (Produktinformation, S. 5).
HDB_DURCHMESSER: Tuple[float, ...] = (12, 14, 16, 20, 25)

#: Der Faktor anstelle der 2 in Gleichung (70), den die Produktinformation
#: für HDB nennt (S. 4). Er gilt mit den Regeln eines Gutachtens, das nicht
#: vorliegt; gerechnet wird darum mit der 2 (:class:`.systeme.HalfenHdb`).
HDB_FAKTOR = 3.5

#: Die Höhen h_A enden auf 5 mm, in Schritten von 10 mm (Preisliste).
HOEHENSCHRITT = 0.010

#: Der Stahl der Anker (Herstellerangabe, nach Vorgabe, nicht nachgeschlagen).
#: In (67) und (69) gilt seine Fliessgrenze, nicht die der Biegebewehrung
#: (SIA 262:2025, 4.3.6.5.4).
STAHL = "B500B"


def groesster_durchmesser(d: float) -> Optional[float]:
    """Der grösste Ankerdurchmesser, den das Gutachten bei dieser statischen Höhe zulässt."""
    if d < KLEINSTES_D:
        return None
    return next(phi for bis, phi in GROESSTER_DURCHMESSER if d <= bis)


def ankerhoehe(h: float, c_zug: float, c_druck: float) -> float:
    """
    Die Höhe h_A der Anker: die Plattendicke ohne beide Überdeckungen, auf
    eine lieferbare Höhe abgerundet -- auf 5 mm, in Schritten von 10 mm.
    Nach der Zulassung ETA-13/0196 und zwei Beispielen von AncoTech, nach
    Vorgabe, nicht nachgeschlagen.
    """
    frei = h - c_zug - c_druck
    return round(math.floor(round((frei - 0.005) / HOEHENSCHRITT, 9)) * HOEHENSCHRITT + 0.005, 6)


def k_sys(c_druck: float, d: float, mit_ausnahme: bool) -> float:
    """
    Der Faktor anstelle der 2 in Gleichung (70) -- siehe :data:`K_SYS_HOCH`.
    ``mit_ausnahme``: Innenstütze, Wandende oder einspringende Ecke.
    """
    if not mit_ausnahme:
        return K_SYS_NORM
    if c_druck <= d / 10.0:
        return K_SYS_HOCH
    if c_druck >= d / 6.0:
        return K_SYS_NORM
    t = (c_druck - d / 10.0) / (d / 6.0 - d / 10.0)
    return K_SYS_HOCH + t * (K_SYS_NORM - K_SYS_HOCH)


def abstaende(d: float, anzahl: int) -> Tuple[float, ...]:
    """
    Die Abstände einer Leiste vom Rand der Stütze an, auf 5 mm abgerundet --
    der erste vom Rand zum ersten Anker, dann von Anker zu Anker.
    """
    def runden(x: float) -> float:
        return round(math.floor(round(x / 0.005, 9)) * 0.005, 6)
    folge = [runden(ABSTAND_ERSTER * d)]
    for i in range(1, anzahl):
        folge.append(runden((ABSTAND_BIS_DRITTER if i < 3 else ABSTAND_DANACH) * d))
    return tuple(folge)


def typname(typ: Element, anzahl: int, h_A: float) -> str:
    """«DA3-0215»: ungleiche Abstände, Typ, Anker je Leiste, Höhe h_A in mm."""
    return f"D{typ.buchstabe}{anzahl}-{round(h_A * 1e3):04d}"


# ===========================================================================
# ZEUS
# ===========================================================================


@dataclass(frozen=True)
class Stahlpilz:
    """Ein ZEUS-Stahlpilz: Art, s × s im Grundriss, Höhe h, Abstand g der Doppelstege."""

    art: str
    s: float
    h: float
    g: float = 0.0

    @property
    def name(self) -> str:
        """«ZEUS Kreuz 650 × 650, h = 160 mm»."""
        s, h = round(self.s * 1e3), round(self.h * 1e3)
        if self.g:
            return T("ZEUS {art} {s} × {s} mm, h = {h} mm, g = {g} mm", art=self.art, s=s, h=h,
                     g=round(self.g * 1e3))
        return T("ZEUS {art} {s} × {s} mm, h = {h} mm", art=self.art, s=s, h=h)

    def stege(self) -> Tuple[Tuple[Tuple[float, float], Tuple[float, float]], ...]:
        """Die Stege als Strecken im Grundriss -- fürs Bild: beim Kreuz zwei, sonst vier."""
        a = self.s / 2.0
        if not self.g:
            return (((-a, 0.0), (a, 0.0)), ((0.0, -a), (0.0, a)))
        b = self.g / 2.0
        return (((-a, -b), (a, -b)), ((-a, b), (a, b)), ((-b, -a), (-b, a)), ((b, -a), (b, a)))

    def armenden(self) -> Tuple[Tuple[float, float], ...]:
        """
        Wo die Stege enden, von der Stützenachse aus: beim Kreuz die vier
        Armenden, beim Doppel- und H-Kreuz je Arm zwei im Abstand g. Sie
        umschliessen die gestützte Fläche ausserhalb des Pilzes
        (SIA 262:2025, 4.3.6.6.2).
        """
        a = self.s / 2.0
        if not self.g:
            return ((a, 0.0), (0.0, a), (-a, 0.0), (0.0, -a))
        b = self.g / 2.0
        return ((a, -b), (a, b), (b, a), (-b, a), (-a, b), (-a, -b), (-b, -a), (b, -a))


def _pilze(art: str, s_mm: float, hoehen_mm, g_mm: float = 0.0) -> Tuple[Stahlpilz, ...]:
    return tuple(Stahlpilz(art, s_mm / 1e3, h / 1e3, g_mm / 1e3) for h in hoehen_mm)


#: Die ZEUS-Pilze der Preisliste, kleinste zuerst. Die Sondertypen (Rechteck)
#: und der Doppelkreuz ohne g sind weggelassen.
STAHLPILZE: Tuple[Stahlpilz, ...] = tuple(sorted(
    _pilze(T("Kreuz"), 470, (100, 120)) + _pilze(T("Kreuz"), 530, (120, 140, 160, 220))
    + _pilze(T("Kreuz"), 650, (160, 180, 200, 230, 240)) + _pilze(T("Kreuz"), 730, (180, 200, 220, 240))
    + _pilze(T("Kreuz"), 780, (240, 260)) + _pilze(T("Kreuz"), 800, (350, 400))
    + _pilze(T("Kreuz"), 850, (260, 280, 300)) + _pilze(T("Kreuz"), 900, (350, 400))
    + _pilze(T("Kreuz"), 1000, (380, 400, 450)) + _pilze(T("Kreuz"), 1060, (300, 320, 350))
    + _pilze(T("Kreuz"), 1100, (440,)) + _pilze(T("Kreuz"), 1200, (460, 500))
    + _pilze(T("Kreuz"), 1360, (350, 400))
    + _pilze(T("Doppelkreuz"), 530, (100, 120, 140), 150)
    + _pilze(T("Doppelkreuz"), 650, (120, 140, 160, 180, 200), 150)
    + _pilze(T("Doppelkreuz"), 730, (120, 140, 160, 180, 200, 220), 150)
    + _pilze(T("Doppelkreuz"), 850, (180, 200, 220, 240), 150)
    + _pilze(T("Doppelkreuz"), 1060, (220, 240, 260, 280), 150)
    + _pilze(T("Doppelkreuz"), 1360, (280,), 150) + _pilze(T("Doppelkreuz"), 1360, (300, 320), 200)
    + _pilze(T("Doppelkreuz"), 1360, (350, 400), 250) + _pilze(T("Doppelkreuz"), 1360, (380,), 300)
    + _pilze(T("H-Kreuz"), 730, (120, 140, 160, 180), 150)
    + _pilze(T("H-Kreuz"), 850, (180, 200, 220, 240), 150)
    + _pilze(T("H-Kreuz"), 1060, (240, 260, 280), 150) + _pilze(T("H-Kreuz"), 1360, (280, 300), 150)
    + _pilze(T("H-Kreuz"), 1060, (300,), 200) + _pilze(T("H-Kreuz"), 1360, (320,), 200)
    + _pilze(T("H-Kreuz"), 1360, (350, 400), 250),
    key=lambda p: (p.s, p.g, p.h)))

#: Unter dem Pilz bleiben 20 mm Beton, über ihm 50 mm bis zur Oberfläche --
#: die Vorgaben der AncoTech-Software (Theorie 2010, S. 11, aus dem Bild).
PILZ_UNTEN = 0.020
PILZ_OBEN = 0.050

#: So weit müssen die Stege mindestens über die Stütze hinausreichen, sonst
#: vergrössert der Pilz die gestützte Fläche kaum (nach Vorgabe, nicht
#: nachgeschlagen).
PILZ_UEBERSTAND = 0.050
