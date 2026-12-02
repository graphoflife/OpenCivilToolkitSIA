"""
opencivil/boeschung/lamellen.py -- ein Gleitkörper, in Lamellen geteilt.

VERANTWORTUNG:
Was eine Gleitfläche aus der Böschung schneidet (:func:`gleitkoerper`) --
ein Gleitkreis oder ein Gleitpolygon, ein Polygonzug --: den Gleitkörper
zwischen ihr und dem Gelände, geteilt in senkrechte Lamellen
(:class:`Lamelle`), je mit dem Gewicht ihres Bodens, der Last darauf, der
Neigung der Gleitfläche, der Schicht und dem Porenwasserdruck an ihrer
Sohle -- dazu, was das Wasser an den Enden waagrecht gegen ihn drückt
(:class:`Wasserdruck`). Schneidet sie keinen Gleitkörper, sagt
ein Satzteil, warum. Was die Verfahren daraus rechnen, steht in
:mod:`~opencivil.boeschung.verfahren`.

WANN EIN KREIS EINEN GLEITKÖRPER SCHNEIDET:
Der Gleitkörper liegt über dem unteren Halbkreis und unter dem Gelände, in
einem Stück. Schneidet der Kreis das Gelände nirgends oder an mehr als zwei
Stellen, gibt es keinen; ebenso, wenn das Gelände dort, wo der Halbkreis
endet, noch über ihm liegt -- der Körper wäre oben offen --, oder wenn er
über den Rand des Schnitts hinaus reicht. Dass der obere Halbkreis nie
zählt, ist nach Vorgabe, nicht nachgeschlagen: eine Gleitfläche, die über
den Mittelpunkt stiege, liefe gegen die Drehung.

WANN EIN GLEITPOLYGON EINEN SCHNEIDET:
Ebenso: der Gleitkörper liegt über dem Polygonzug und unter dem Gelände, in
einem Stück, innerhalb des Schnitts. Liegt ein Ende des Zugs unter dem
Gelände, wäre der Körper offen. Senkrecht springen darf der Zug -- am
oberen Ende etwa wie ein Riss im Boden --, zurück laufen nicht
(:mod:`~opencivil.boeschung.pruefen`).

DIE RICHTUNG UND DIE NEIGUNG:
Ein Gleitkreis dreht sich um den Mittelpunkt, dorthin, wohin ihn sein
Gewicht und das Wasser an seinen Enden treiben. Ein Gleitpolygon gleitet
ohne zu drehen, dorthin, wohin sie ihn waagrecht schieben (Buch, Kap.
9.1.6). α ist die Neigung der Gleitfläche, positiv, wo sie in Richtung der
Bewegung abfällt: beim Kreis sin α = (x − x_M)/R für einen Körper, der
nach links rutscht, mit umgekehrtem Vorzeichen nach rechts -- wie im Buch,
Bild 9.1.6 und Tabelle 17.16 --, beim Polygonzug tan α = dy/dx nach links,
−dy/dx nach rechts.

DIE LAMELLEN:
Ihre Grenzen liegen an jeder Stelle, an der eine Linie knickt, zwei sich
kreuzen oder die Gleitfläche eine schneidet oder knickt: dazwischen ist
jede Linie gerade, und die Mitte steht für die ganze Lamelle. Wo ein
Abschnitt breiter ist als ein Zwanzigstel des Gleitkörpers
(:data:`LAMELLEN`), teilen weitere Grenzen ihn gleichmässig; Stellen, die
näher als ein Zehntel davon beisammen liegen, sind eine -- nach Vorgabe,
nicht nachgeschlagen: das Buch teilt, wo sich die Randbedingungen ändern,
und hält eine allzu feine Teilung für sinnlos (Kap. 9.1.3). Wo die
Gleitfläche knickt oder eine Linie schneidet, bleibt die Grenze dabei immer:
dort ändert sich ihre Neigung oder die Schicht an ihrer Sohle, und die Mitte
stünde sonst nicht für die ganze Lamelle.

DAS WASSER:
Unter dem Grundwasserspiegel wiegt der Boden γ_g, und an der Sohle drückt
das Porenwasser mit u = γ_w · (y_w − y), aus der lotrechten Tiefe unter dem
Spiegel -- nach Vorgabe, nicht nachgeschlagen: strömt das Wasser, ist u
kleiner (Kap. 9.1.4 des Buches, mit cos² β), die Zahl liegt also auf der
sicheren Seite. Steht der Spiegel über dem Gelände, liegt das Wasser als
Last auf den Lamellen. An jedem Ende des Gleitkörpers, wo der Spiegel über
der Gleitfläche steht -- über dem Gelände oder in einem Riss, wo ein
Gleitpolygon senkrecht endet --, drückt es waagrecht mit ½ · γ_w · (y_w − y)²
gegen ihn, von der Gleitfläche bis zum Spiegel: totale Gewichte mit
absoluten Porenwasserdrücken, wie in Kap. 9.1.4. Den Riss füllt es bis zum
Spiegel -- nach Vorgabe, nicht nachgeschlagen.

EINHEITEN:
Orte in m, Gewichte und Kräfte in kN je m Böschung, Drücke in kPa, Winkel
im Bogenmass.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Iterable, List, NamedTuple, Optional, Tuple, Union

from opencivil.boeschung.modell import TOLERANZ, Boeschung, Gleitkreis, Linie, Punkt, Schicht, kreuzungen

#: In wie viele Lamellen der Gleitkörper mindestens geteilt wird -- siehe Dateikopf.
LAMELLEN = 20

#: Eine Gleitfläche: ein Gleitkreis oder ein Gleitpolygon, ein Polygonzug.
Gleitflaeche = Union[Gleitkreis, Linie]

#: Warum eine Gleitfläche keinen Gleitkörper schneidet -- je ein Satzteil hinter
#: «Der Gleitkreis G1» oder «Das Gleitpolygon P1».
KEIN_SCHNITT = "schneidet das Gelände nicht"
MEHRFACH = "schneidet das Gelände an mehr als zwei Stellen – der Gleitkörper zerfiele in Teile"
OFFEN = ("tritt höher als sein Mittelpunkt aus dem Gelände – der Mittelpunkt muss höher liegen "
         "oder der Radius kleiner sein")
UNTER_GELAENDE = ("endet unter dem Gelände – der Gleitkörper wäre offen: seine Enden müssen auf oder "
                  "über dem Gelände liegen")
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
    """Das Wasser, das an einem Ende waagrecht gegen den Gleitkörper drückt: über dem Gelände oder in einem Riss."""

    x: float
    """An welchem Ende, in m."""

    H: float
    """Wie stark, in kN/m."""

    y: float
    """Wo es angreift, in m: ein Drittel seiner Höhe über der Gleitfläche."""

    nach: int
    """Wohin es drückt: +1 nach rechts -- am linken Ende --, -1 nach links."""

    a: Optional[float] = None
    """
    Beim Gleitkreis sein Hebelarm um den Mittelpunkt, in m, mit Vorzeichen:
    positiv, wo es den Körper in seine Richtung dreht -- ``H · a / R``
    zählt zu den treibenden Kräften. Beim Gleitpolygon None: es zählt
    waagrecht, ``H · nach · richtung``.
    """

    im_riss: bool = False
    """Ob es in einem Riss steht: die Gleitfläche endet dort unter dem Gelände."""


@dataclass(frozen=True)
class Gleitkoerper:
    """Was eine Gleitfläche aus der Böschung schneidet, in Lamellen."""

    flaeche: Gleitflaeche
    lamellen: Tuple[Lamelle, ...]
    richtung: int
    """Wohin er rutscht: -1 nach links, +1 nach rechts."""

    ein: Punkt
    """Wo die Gleitfläche links aus dem Gelände tritt, in m."""

    aus: Punkt
    """Wo rechts."""

    wasserdruecke: Tuple[Wasserdruck, ...] = ()

    @property
    def kreis(self) -> bool:
        """Ob seine Gleitfläche ein Kreis ist -- sonst ein Polygonzug."""
        return isinstance(self.flaeche, Gleitkreis)

    def unten(self, x: float) -> float:
        """Wo seine Gleitfläche bei ``x`` liegt, in m -- ``x`` zwischen :attr:`ein` und :attr:`aus`."""
        return self.flaeche.hoehe(x)

    def linie(self, bogenstuecke: int) -> List[Punkt]:
        """
        Die Gleitfläche als Linienzug von :attr:`ein` bis :attr:`aus`, in m:
        beim Polygon mit jedem Knick dazwischen, beim Kreis aus
        ``bogenstuecke`` gleich langen Stücken.
        """
        if isinstance(self.flaeche, Gleitkreis):
            (xm, ym), r = self.flaeche.mitte, self.flaeche.r
            # Beide Enden liegen auf dem unteren Halbkreis: der Winkel aus x allein.
            a, e = (-math.acos(max(-1.0, min(1.0, (x - xm) / r))) for x in (self.ein[0], self.aus[0]))
            return [(xm + r * math.cos(t), ym + r * math.sin(t))
                    for t in (a + (e - a) * i / bogenstuecke for i in range(bogenstuecke + 1))]
        innen = [p for p in self.flaeche.geordnet if self.ein[0] < p[0] < self.aus[0]]
        return [self.ein, *innen, self.aus]


def gleitkoerper(b: Boeschung, flaeche: Gleitflaeche,
                 gamma_w: float = 0.0) -> Union[Gleitkoerper, str]:
    """
    Der Gleitkörper, den ``flaeche`` aus der Böschung ``b`` schneidet --
    oder, warum es keinen gibt, als Satzteil. ``gamma_w`` in kN/m³ zählt nur
    am Grundwasser. ``b`` muss gezeichnet sein: ihre Linien lassen sich lesen.
    """
    if isinstance(flaeche, Gleitkreis):
        return _kreiskoerper(b, flaeche, gamma_w)
    return _polygonkoerper(b, flaeche, gamma_w)


#: Ein Rohling einer Lamelle, noch ohne Neigung: Mitte, Breite, Gleitfläche, Höhe, G, V, u, Schicht.
Rohling = Tuple[float, float, float, float, float, float, float, Schicht]

#: Ein Wasserdruck, noch ohne Richtung des Körpers: Ende, H, wo es angreift, wohin es drückt, ob im Riss.
Wasserrohling = Tuple[float, float, float, int, bool]


def _kreiskoerper(b: Boeschung, kreis: Gleitkreis, gamma_w: float) -> Union[Gleitkoerper, str]:
    """Der Gleitkörper eines Kreises -- siehe Dateikopf."""
    bereich = _kreisbereich(b, kreis)
    if isinstance(bereich, str):
        return bereich
    xa, xb = bereich
    paare = _paare(_grenzen(b, xa, xb, _kreisstellen(b, kreis, xa, xb)))
    roh = [_roh(b, x0, x1, kreis.hoehe((x0 + x1) / 2.0), gamma_w) for x0, x1 in paare]
    enden = ((xa, kreis.hoehe(xa)), (xb, kreis.hoehe(xb)))
    druecke = _wasser(b, enden, gamma_w)
    (xm, ym), r = kreis.mitte, kreis.r
    # Rechtsdrehend positiv: das Gewicht rechts vom Mittelpunkt, das Wasser
    # unter ihm, das nach links drückt.
    drehung = sum((G + V) * (x - xm) for x, _, _, _, G, V, _, _ in roh)
    drehung += sum(-nach * H * (ym - y) for _, H, y, nach, _ in druecke)
    s = 1.0 if drehung >= 0.0 else -1.0
    lamellen = tuple(
        Lamelle(x=x, b=dx, y=y, h=h, alpha=math.asin(max(-1.0, min(1.0, s * (x - xm) / r))),
                G=G, V=V, u=u, schicht=schicht)
        for x, dx, y, h, G, V, u, schicht in roh)
    wasser = tuple(Wasserdruck(x=x, H=H, y=y, nach=nach, a=s * (-nach) * (ym - y), im_riss=riss)
                   for x, H, y, nach, riss in druecke)
    return Gleitkoerper(kreis, lamellen, -int(s), enden[0], enden[1], wasser)


def _polygonkoerper(b: Boeschung, zug: Linie, gamma_w: float) -> Union[Gleitkoerper, str]:
    """Der Gleitkörper eines Gleitpolygons -- siehe Dateikopf."""
    bereich = _polygonbereich(b, zug)
    if isinstance(bereich, str):
        return bereich
    xa, xb = bereich
    paare = _paare(_grenzen(b, xa, xb, [*kreuzungen(_linien(b), mit=zug), *(x for x, _ in zug.geordnet)]))
    roh = [_roh(b, x0, x1, zug.hoehe((x0 + x1) / 2.0), gamma_w) for x0, x1 in paare]
    # Zwischen zwei Grenzen ist der Zug gerade: seine Steigung aus beiden.
    steigungen = [(zug.hoehe(x1) - zug.hoehe(x0, rechts=True)) / (x1 - x0) for x0, x1 in paare]
    enden = ((xa, zug.hoehe(xa, rechts=True)), (xb, zug.hoehe(xb)))
    druecke = _wasser(b, enden, gamma_w)
    # Nach rechts positiv: das Gewicht, wo der Zug nach rechts fällt, und
    # das Wasser, das nach rechts drückt.
    schub = -sum((r[4] + r[5]) * k for r, k in zip(roh, steigungen))
    schub += sum(H * nach for _, H, _, nach, _ in druecke)
    s = 1 if schub >= 0.0 else -1
    lamellen = tuple(
        Lamelle(x=x, b=dx, y=y, h=h, alpha=math.atan(-s * k), G=G, V=V, u=u, schicht=schicht)
        for (x, dx, y, h, G, V, u, schicht), k in zip(roh, steigungen))
    wasser = tuple(Wasserdruck(x=x, H=H, y=y, nach=nach, im_riss=riss) for x, H, y, nach, riss in druecke)
    return Gleitkoerper(zug, lamellen, s, enden[0], enden[1], wasser)


def _wasser(b: Boeschung, enden: Tuple[Punkt, Punkt], gamma_w: float) -> List[Wasserrohling]:
    """
    Das Wasser an den Enden des Körpers, wo der Spiegel über ihrer
    Gleitfläche steht (``enden``): links drückt es nach rechts, rechts nach
    links -- in einem Riss, wo die Gleitfläche unter dem Gelände endet.
    """
    druecke = []
    for (x, y), nach in zip(enden, (1, -1)):
        y_w = b.wasserspiegel(x)
        if y_w is not None and y_w > y + TOLERANZ:
            riss = b.gelaende(x, rechts=nach > 0) > y + TOLERANZ
            druecke.append((x, 0.5 * gamma_w * (y_w - y) ** 2, y + (y_w - y) / 3.0, nach, riss))
    return druecke


# ===========================================================================
# Wo die Gleitfläche das Gelände schneidet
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


def _kreisbereich(b: Boeschung, kreis: Gleitkreis) -> Union[Tuple[float, float], str]:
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
            if ya + k * (mitte - xa) > kreis.hoehe(mitte) + 1e-9:
                _anfuegen(teile, p, q)
    stueck = _ein_stueck(teile)
    return stueck if isinstance(stueck, str) else _kreisenden(b, kreis, stueck, lo, hi)


def _kreisenden(b: Boeschung, kreis: Gleitkreis, teil: Tuple[float, float], lo: float,
                hi: float) -> Union[Tuple[float, float], str]:
    """Ein Ende, an dem das Gelände noch über dem Bogen liegt: dort endet der Schnitt -- oder der Halbkreis."""
    (xm, _), r = kreis.mitte, kreis.r
    xa, xb = teil
    for x, rand, innen, am_schnitt in ((xa, lo, True, lo > xm - r + TOLERANZ),
                                       (xb, hi, False, hi < xm + r - TOLERANZ)):
        if abs(x - rand) <= TOLERANZ and b.gelaende(x, rechts=innen) > kreis.hoehe(x) + TOLERANZ:
            return RAND if am_schnitt else OFFEN
    return xa, xb


def _polygonbereich(b: Boeschung, zug: Linie) -> Union[Tuple[float, float], str]:
    """
    Von wo bis wo das Gelände über dem Polygonzug liegt, in m -- oder, warum
    es keinen Gleitkörper gibt. Beide sind zwischen ihren Punkten gerade:
    dort ändert ihr Abstand sein Vorzeichen höchstens einmal.
    """
    x0, x1 = b.breite
    lo, hi = max(zug.x0, x0), min(zug.x1, x1)
    if hi - lo <= TOLERANZ:
        return KEIN_SCHNITT
    teile: List[List[float]] = []
    xs = sorted({lo, hi, *(x for x, _ in b.gelaendelinie + zug.geordnet if lo < x < hi)})
    for p, q in zip(xs, xs[1:]):
        dp = b.gelaende(p, rechts=True) - zug.hoehe(p, rechts=True)
        dq = b.gelaende(q) - zug.hoehe(q)
        drin_p, drin_q = dp > 1e-9, dq > 1e-9
        if not (drin_p or drin_q):
            continue
        # Dazwischen ist der Abstand gerade: wo er null wird, kreuzen sich Zug und Gelände.
        kreuzung = p + (q - p) * dp / (dp - dq) if drin_p != drin_q else None
        _anfuegen(teile, p if drin_p else kreuzung, q if drin_q else kreuzung)
    stueck = _ein_stueck(teile)
    if isinstance(stueck, str):
        return stueck
    xa, xb = stueck
    # Ein Ende, an dem das Gelände noch über dem Zug liegt: dort endet der
    # Schnitt -- oder der Zug, unter dem Gelände.
    for x, rand, innen, y, am_schnitt in ((xa, lo, True, zug.hoehe(lo), lo > zug.x0 + TOLERANZ),
                                          (xb, hi, False, zug.hoehe(hi, rechts=True),
                                           hi < zug.x1 - TOLERANZ)):
        if abs(x - rand) <= TOLERANZ and b.gelaende(x, rechts=innen) > y + TOLERANZ:
            return RAND if am_schnitt else UNTER_GELAENDE
    return xa, xb


def _anfuegen(teile: List[List[float]], von: float, bis: float) -> None:
    """Ein Stück, in dem das Gelände über der Gleitfläche liegt -- am vorigen angehängt, wo es an ihm beginnt."""
    if teile and von - teile[-1][1] <= TOLERANZ:
        teile[-1][1] = bis
    else:
        teile.append([von, bis])


def _ein_stueck(teile: List[List[float]]) -> Union[Tuple[float, float], str]:
    """Das eine Stück, über dem das Gelände liegt -- oder, warum keines: keines, oder mehr als eines."""
    teile = [t for t in teile if t[1] - t[0] > TOLERANZ]
    if not teile:
        return KEIN_SCHNITT
    return MEHRFACH if len(teile) > 1 else (teile[0][0], teile[0][1])


# ===========================================================================
# Die Lamellen
# ===========================================================================


def _linien(b: Boeschung) -> List[Linie]:
    """Die Linien des Schnitts, an denen sich etwas ändert: die Oberkanten der Schichten, das Grundwasser."""
    return [s.linie for s in b.schichten] + list(b.grundwasser)


def _kreisstellen(b: Boeschung, kreis: Gleitkreis, xa: float, xb: float) -> List[float]:
    """Wo der untere Halbkreis eine Linie schneidet, zwischen ``xa`` und ``xb``: x, in m."""
    ym, xs = kreis.mitte[1], []
    for linie in _linien(b):
        for (pa, pb) in zip(linie.geordnet, linie.geordnet[1:]):
            if pb[0] - pa[0] <= TOLERANZ:
                continue
            k = (pb[1] - pa[1]) / (pb[0] - pa[0])
            xs += [x for x in _schnitte(pa[0], pa[1], k, kreis)
                   if max(pa[0], xa) < x < min(pb[0], xb) and pa[1] + k * (x - pa[0]) <= ym]
    return xs


def _grenzen(b: Boeschung, xa: float, xb: float, fest: Iterable[float]) -> List[float]:
    """
    Die Grenzen der Lamellen von ``xa`` bis ``xb``, an den Stellen der
    Böschung und denen der Gleitfläche (``fest``), wo sie knickt oder eine
    Linie schneidet -- siehe Dateikopf.
    """
    fest = {xa, xb, *(x for x in fest if xa < x < xb)}
    xs = fest | {x for x in b.stellen if xa < x < xb}
    breit = (xb - xa) / LAMELLEN
    # Was näher als ein Zehntel einer Lamelle beisammen liegt, ist eine Grenze:
    # sonst stünden Lamellen von wenigen Zentimetern in der Tabelle. Eine
    # Stelle der Gleitfläche verdrängt dabei eine der Böschung; zwei der
    # Gleitfläche bleiben beide.
    punkte = [xa]
    for x in sorted(xs)[1:]:
        if x - punkte[-1] >= breit / 10.0 or (x in fest and punkte[-1] in fest):
            punkte.append(x)
        elif x in fest:
            punkte[-1] = x
    grenzen = [punkte[0]]
    for p, q in zip(punkte, punkte[1:]):
        n = max(1, math.ceil((q - p) / breit - 1e-9))
        grenzen += [p + (q - p) * i / n for i in range(1, n + 1)]
    return grenzen


def _paare(grenzen: List[float]) -> List[Tuple[float, float]]:
    """Je Lamelle ihre Grenzen links und rechts."""
    return [(x0, x1) for x0, x1 in zip(grenzen, grenzen[1:]) if x1 - x0 > TOLERANZ]


def _roh(b: Boeschung, x0: float, x1: float, y: float, gamma_w: float) -> Rohling:
    """
    Eine Lamelle von ``x0`` bis ``x1`` über der Gleitfläche, die in ihrer
    Mitte auf ``y`` liegt -- noch ohne Neigung: die hängt an der Richtung
    des ganzen Körpers.
    """
    x, dx = (x0 + x1) / 2.0, x1 - x0
    teile = b.saeule(x, y)
    y_w = b.wasserspiegel(x)
    gewicht = 0.0
    for s, oben, unten in teile:
        nass = max(0.0, min(oben, y_w) - unten) if y_w is not None else 0.0
        gewicht += s.boden.gamma * (oben - unten - nass) + s.boden.gamma_g * nass
    # Berührt die Gleitfläche das Gelände gerade in der Mitte, steht dort kein Boden über ihr.
    gelaende, schicht = (teile[0][1], teile[-1][0]) if teile else (y, b.hoehen(x)[0][1])
    ueber = max(0.0, y_w - gelaende) if y_w is not None else 0.0
    u = gamma_w * max(0.0, y_w - y) if y_w is not None else 0.0
    return x, dx, y, gelaende - y, gewicht * dx, gamma_w * ueber * dx, u, schicht
