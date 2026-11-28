"""
opencivil/boeschung/lamellen.py -- ein Gleitkörper, in Lamellen geteilt.

VERANTWORTUNG:
Was ein Gleitkreis aus der Böschung schneidet (:func:`gleitkoerper`): den
Gleitkörper zwischen dem unteren Bogen des Kreises und dem Gelände, geteilt
in senkrechte Lamellen (:class:`Lamelle`), je mit dem Gewicht ihres Bodens,
der Last darauf, der Neigung der Gleitfläche, der Schicht und dem
Porenwasserdruck an ihrer Sohle -- dazu, was das Wasser über dem Gelände an
den Enden waagrecht gegen ihn drückt (:class:`Wasserdruck`). Schneidet der
Kreis keinen Gleitkörper, sagt ein Satzteil, warum. Was die Verfahren daraus
rechnen, steht in :mod:`~opencivil.boeschung.verfahren`.

WANN EIN KREIS EINEN GLEITKÖRPER SCHNEIDET:
Der Gleitkörper liegt über dem unteren Halbkreis und unter dem Gelände, in
einem Stück. Schneidet der Kreis das Gelände nirgends oder an mehr als zwei
Stellen, gibt es keinen; ebenso, wenn das Gelände dort, wo der Halbkreis
endet, noch über ihm liegt -- der Körper wäre oben offen --, oder wenn er
über den Rand des Schnitts hinaus reicht. Dass der obere Halbkreis nie
zählt, ist nach Vorgabe, nicht nachgeschlagen: eine Gleitfläche, die über
den Mittelpunkt stiege, liefe gegen die Drehung.

DIE RICHTUNG:
Der Gleitkörper dreht sich um den Mittelpunkt, dorthin, wohin ihn sein
Gewicht und das Wasser an seinen Enden treiben. α ist die Neigung der
Gleitfläche, positiv, wo sie in Richtung der Bewegung abfällt: sin α =
(x − x_M)/R für einen Körper, der nach links rutscht, mit umgekehrtem
Vorzeichen nach rechts -- wie im Buch, Bild 9.1.6 und Tabelle 17.16.

DIE LAMELLEN:
Ihre Grenzen liegen an jeder Stelle, an der eine Linie knickt, zwei sich
kreuzen oder der Kreis eine schneidet: dazwischen ist jede Linie gerade,
und die Mitte steht für die ganze Lamelle. Wo ein Abschnitt breiter ist als
ein Zwanzigstel des Gleitkörpers (:data:`LAMELLEN`), teilen weitere Grenzen
ihn gleichmässig; Stellen, die näher als ein Zehntel davon beisammen
liegen, sind eine -- nach Vorgabe, nicht nachgeschlagen: das Buch teilt, wo
sich die Randbedingungen ändern, und hält eine allzu feine Teilung für
sinnlos (Kap. 9.1.3).

DAS WASSER:
Unter dem Grundwasserspiegel wiegt der Boden γ_g, und an der Sohle drückt
das Porenwasser mit u = γ_w · (y_w − y), aus der lotrechten Tiefe unter dem
Spiegel -- nach Vorgabe, nicht nachgeschlagen: strömt das Wasser, ist u
kleiner (Kap. 9.1.4 des Buches, mit cos² β), die Zahl liegt also auf der
sicheren Seite. Steht der Spiegel über dem Gelände, liegt das Wasser als
Last auf den Lamellen, und an jedem Ende des Gleitkörpers, über dem es
steht, drückt es waagrecht mit ½ · γ_w · (y_w − y)² gegen ihn, von der
Gleitfläche bis zum Spiegel: totale Gewichte mit absoluten
Porenwasserdrücken, wie in Kap. 9.1.4.

EINHEITEN:
Orte in m, Gewichte und Kräfte in kN je m Böschung, Drücke in kPa, Winkel
im Bogenmass.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, NamedTuple, Tuple, Union

from opencivil.boeschung.modell import TOLERANZ, Boeschung, Gleitkreis, Punkt, Schicht

#: In wie viele Lamellen der Gleitkörper mindestens geteilt wird -- siehe Dateikopf.
LAMELLEN = 20

#: Warum ein Kreis keinen Gleitkörper schneidet -- je ein Satzteil hinter «Der Gleitkreis G1».
KEIN_SCHNITT = "schneidet das Gelände nicht"
MEHRFACH = "schneidet das Gelände an mehr als zwei Stellen – der Gleitkörper zerfiele in Teile"
OFFEN = ("tritt höher als sein Mittelpunkt aus dem Gelände – der Mittelpunkt muss höher liegen "
         "oder der Radius kleiner sein")
RAND = "reicht über den Rand des Schnitts hinaus"


class Lamelle(NamedTuple):
    """
    Eine Lamelle des Gleitkörpers, gerechnet in ihrer Mitte -- ein Tupel
    statt einer Datenklasse: die Suche legt Hunderttausende an.
    """

    x: float
    """Wo ihre Mitte liegt, in m."""

    b: float
    """Ihre Breite Δx, in m."""

    y: float
    """Wo die Gleitfläche in ihrer Mitte liegt, in m."""

    h: float
    """Wie hoch der Boden über der Gleitfläche steht, in ihrer Mitte, in m."""

    alpha: float
    """Die Neigung der Gleitfläche, im Bogenmass -- positiv, wo sie in Richtung der Bewegung abfällt."""

    G: float
    """Das Gewicht des Bodens in ihr, in kN/m."""

    V: float
    """Die Last auf ihr, in kN/m: das Wasser über dem Gelände."""

    u: float
    """Der Porenwasserdruck an ihrer Sohle, in kPa."""

    schicht: Schicht
    """Die Schicht an ihrer Sohle: ihr Boden trägt."""


@dataclass(frozen=True)
class Wasserdruck:
    """Das Wasser über dem Gelände, das an einem Ende waagrecht gegen den Gleitkörper drückt."""

    x: float
    """An welchem Ende, in m."""

    H: float
    """Wie stark, in kN/m."""

    y: float
    """Wo es angreift, in m: ein Drittel seiner Höhe über der Gleitfläche."""

    a: float
    """
    Sein Hebelarm um den Mittelpunkt, in m, mit Vorzeichen: positiv, wo es
    den Körper in seine Richtung dreht -- ``H · a / R`` zählt zu den
    treibenden Kräften.
    """


@dataclass(frozen=True)
class Gleitkoerper:
    """Was ein Gleitkreis aus der Böschung schneidet, in Lamellen."""

    kreis: Gleitkreis
    lamellen: Tuple[Lamelle, ...]
    richtung: int
    """Wohin er rutscht: -1 nach links, +1 nach rechts."""

    ein: Punkt
    """Wo die Gleitfläche links aus dem Gelände tritt, in m."""

    aus: Punkt
    """Wo rechts."""

    wasserdruecke: Tuple[Wasserdruck, ...] = ()


def bogen(kreis: Gleitkreis, x: float) -> float:
    """Wo der untere Halbkreis bei ``x`` liegt, in m."""
    (xm, ym), r = kreis.mitte, kreis.r
    return ym - math.sqrt(max(0.0, r * r - (x - xm) ** 2))


def gleitkoerper(b: Boeschung, kreis: Gleitkreis,
                 gamma_w: float = 0.0) -> Union[Gleitkoerper, str]:
    """
    Der Gleitkörper, den ``kreis`` aus der Böschung ``b`` schneidet -- oder,
    warum es keinen gibt, als Satzteil. ``gamma_w`` in kN/m³ zählt nur am
    Grundwasser. ``b`` muss gezeichnet sein: ihre Linien lassen sich lesen.
    """
    bereich = _bereich(b, kreis)
    if isinstance(bereich, str):
        return bereich
    xa, xb = bereich
    grenzen = _grenzen(b, kreis, xa, xb)
    roh = [_roh(b, kreis, x0, x1, gamma_w) for x0, x1 in zip(grenzen, grenzen[1:])
           if x1 - x0 > TOLERANZ]
    (xm, ym), r = kreis.mitte, kreis.r
    druecke = []
    # Links drückt das Wasser nach rechts, rechts nach links.
    for x, seite in ((xa, 1.0), (xb, -1.0)):
        y_w, y = b.wasserspiegel(x), bogen(kreis, x)
        if y_w is not None and y_w > y + TOLERANZ:
            H = 0.5 * gamma_w * (y_w - y) ** 2
            druecke.append((x, H, y + (y_w - y) / 3.0, seite))
    # Rechtsdrehend positiv: das Gewicht rechts vom Mittelpunkt, das Wasser
    # unter ihm, das nach links drückt.
    drehung = sum((G + V) * (x - xm) for x, _, _, _, G, V, _, _ in roh)
    drehung += sum(-seite * H * (ym - y) for _, H, y, seite in druecke)
    s = 1.0 if drehung >= 0.0 else -1.0
    lamellen = tuple(
        Lamelle(x=x, b=dx, y=y, h=h, alpha=math.asin(max(-1.0, min(1.0, s * (x - xm) / r))),
                G=G, V=V, u=u, schicht=schicht)
        for x, dx, y, h, G, V, u, schicht in roh)
    wasser = tuple(Wasserdruck(x=x, H=H, y=y, a=s * (-seite) * (ym - y))
                   for x, H, y, seite in druecke)
    return Gleitkoerper(kreis, lamellen, -int(s), (xa, bogen(kreis, xa)),
                        (xb, bogen(kreis, xb)), wasser)


# ===========================================================================
# Wo der Kreis das Gelände schneidet
# ===========================================================================


def _schnitte(xa: float, ya: float, k: float, kreis: Gleitkreis) -> List[float]:
    """Wo die Gerade durch (xa, ya) mit der Steigung k den Kreis schneidet: x, in m."""
    (xm, ym), r = kreis.mitte, kreis.r
    c0 = ya - ym - k * (xa - xm)
    a, bb, c = 1.0 + k * k, 2.0 * c0 * k, c0 * c0 - r * r
    diskriminante = bb * bb - 4.0 * a * c
    if diskriminante < 0.0:
        return []
    w = math.sqrt(diskriminante)
    return [xm + (-bb - w) / (2.0 * a), xm + (-bb + w) / (2.0 * a)]


def _bereich(b: Boeschung, kreis: Gleitkreis) -> Union[Tuple[float, float], str]:
    """
    Von wo bis wo das Gelände über dem unteren Halbkreis liegt, in m -- oder,
    warum es keinen Gleitkörper gibt. Auf jeder geraden Strecke des Geländes
    wechselt das nur, wo sie den Kreis schneidet oder die Höhe des
    Mittelpunkts kreuzt: dazwischen sagt die Mitte, wie es steht.
    """
    (xm, ym), r = kreis.mitte, kreis.r
    x0, x1 = b.breite
    lo, hi = max(xm - r, x0), min(xm + r, x1)
    if hi - lo <= TOLERANZ:
        return KEIN_SCHNITT
    teile: List[List[float]] = []
    linie = b.gelaendelinie
    for (xa, ya), (xb, yb) in zip(linie, linie[1:]):
        von, bis = max(xa, lo), min(xb, hi)
        if bis - von <= TOLERANZ:
            continue
        k = (yb - ya) / (xb - xa)
        stellen = {von, bis, *(x for x in _schnitte(xa, ya, k, kreis) if von < x < bis)}
        if abs(k) > 1e-12 and von < xa + (ym - ya) / k < bis:
            stellen.add(xa + (ym - ya) / k)
        stellen = sorted(stellen)
        for p, q in zip(stellen, stellen[1:]):
            mitte = (p + q) / 2.0
            if ya + k * (mitte - xa) > bogen(kreis, mitte) + 1e-9:
                if teile and p - teile[-1][1] <= TOLERANZ:
                    teile[-1][1] = q
                else:
                    teile.append([p, q])
    teile = [t for t in teile if t[1] - t[0] > TOLERANZ]
    if not teile:
        return KEIN_SCHNITT
    if len(teile) > 1:
        return MEHRFACH
    xa, xb = teile[0]
    # Ein Ende, an dem das Gelände noch über dem Bogen liegt: dort endet der
    # Schnitt -- oder der Halbkreis.
    for x, rand, innen, am_schnitt in ((xa, lo, True, lo > xm - r + TOLERANZ),
                                       (xb, hi, False, hi < xm + r - TOLERANZ)):
        if abs(x - rand) <= TOLERANZ and b.gelaende(x, rechts=innen) > bogen(kreis, x) + TOLERANZ:
            return RAND if am_schnitt else OFFEN
    return xa, xb


# ===========================================================================
# Die Lamellen
# ===========================================================================


def _grenzen(b: Boeschung, kreis: Gleitkreis, xa: float, xb: float) -> List[float]:
    """Die Grenzen der Lamellen von ``xa`` bis ``xb`` -- siehe Dateikopf."""
    ym = kreis.mitte[1]
    xs = {xa, xb, *(x for x in b.stellen if xa < x < xb)}
    for linie in [s.linie for s in b.schichten] + list(b.grundwasser):
        for (pa, pb) in zip(linie.geordnet, linie.geordnet[1:]):
            if pb[0] - pa[0] <= TOLERANZ:
                continue
            k = (pb[1] - pa[1]) / (pb[0] - pa[0])
            for x in _schnitte(pa[0], pa[1], k, kreis):
                if max(pa[0], xa) < x < min(pb[0], xb) and pa[1] + k * (x - pa[0]) <= ym:
                    xs.add(x)
    breit = (xb - xa) / LAMELLEN
    # Was näher als ein Zehntel einer Lamelle beisammen liegt, ist eine Grenze:
    # sonst stünden Lamellen von wenigen Zentimetern in der Tabelle.
    stellen = [xa]
    for x in sorted(xs)[1:]:
        if x - stellen[-1] >= breit / 10.0:
            stellen.append(x)
        elif x == xb:
            stellen[-1] = xb
    grenzen = [stellen[0]]
    for p, q in zip(stellen, stellen[1:]):
        n = max(1, math.ceil((q - p) / breit - 1e-9))
        grenzen += [p + (q - p) * i / n for i in range(1, n + 1)]
    return grenzen


def _roh(b: Boeschung, kreis: Gleitkreis, x0: float, x1: float,
         gamma_w: float) -> Tuple[float, float, float, float, float, float, float, Schicht]:
    """
    Eine Lamelle von ``x0`` bis ``x1``, noch ohne Neigung -- die hängt an der
    Richtung des ganzen Körpers: Mitte, Breite, Gleitfläche, Höhe, G, V, u
    und die Schicht an der Sohle.
    """
    x, dx = (x0 + x1) / 2.0, x1 - x0
    y = bogen(kreis, x)
    teile = b.saeule(x, y)
    y_w = b.wasserspiegel(x)
    gewicht = 0.0
    for s, oben, unten in teile:
        nass = max(0.0, min(oben, y_w) - unten) if y_w is not None else 0.0
        gewicht += s.boden.gamma * (oben - unten - nass) + s.boden.gamma_g * nass
    gelaende = teile[0][1]
    ueber = max(0.0, y_w - gelaende) if y_w is not None else 0.0
    u = gamma_w * max(0.0, y_w - y) if y_w is not None else 0.0
    return x, dx, y, gelaende - y, gewicht * dx, gamma_w * ueber * dx, u, teile[-1][0]
