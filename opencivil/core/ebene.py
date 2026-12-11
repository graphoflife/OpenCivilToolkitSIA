"""
opencivil/core/ebene.py -- Punkte und Vielecke in der Ebene, ohne Einheit.

VERANTWORTUNG:
Was Querschnitt, Decke, Fachwerkmodell, Durchstanzen, Stahlbau, Verbund und
Böschung an ebener Geometrie gemeinsam brauchen, einmal: Fläche,
Schwerpunkt und Umlaufsinn eines Vielecks, wo ein Punkt zu ihm liegt und
wie weit er von einer Strecke ist, wo sich zwei Geraden kreuzen, das
Abschneiden an einer Halbebene und an einem konvexen Vieleck, die konvexe
Hülle und das Stück einer Geraden in einem Rechteck. Was nur eine App
braucht, bleibt bei ihr (:mod:`opencivil.querschnitt.geometrie`,
:mod:`opencivil.decke.geometrie`). Bis 2026-12-11 stand das meiste davon
zwei- bis viermal da: das Abschneiden an einer Geraden etwa in Querschnitt,
Decke, Durchstanzen und im Bild der Druckzone, mit zwei Regeln für eine
Ecke auf der Geraden.

PUNKTE UND VIELECKE:
Ein Punkt ist ein Paar ``(x, y)``, x nach rechts, y nach oben -- im
Querschnitt heissen sie y und z. Ein Vieleck ist eine Folge von Ecken, die
erste am Ende nicht wiederholt; gegen den Uhrzeigersinn ist seine Fläche
positiv.

EINHEIT UND TOLERANZ:
Keine Einheit: der Querschnitt rechnet in mm, Decke und Durchstanzen in m.
Was als «auf dem Rand» gilt, sagt darum, wer fragt, in seiner Einheit
(:func:`lage`, :func:`schwerpunkt`); jede App hält ihr ``TOLERANZ`` an
einer Stelle. Ob zwei Geraden parallel sind, misst :func:`kreuzung` an
ihren eigenen Längen.
"""

from __future__ import annotations

import math
from typing import Iterator, List, Optional, Sequence, Tuple

Punkt = Tuple[float, float]

Rechteck = Tuple[float, float, float, float]
"""``(x_min, y_min, x_max, y_max)`` -- ein Rechteck mit Seiten längs der Achsen."""

#: Unter welchem Anteil des Produkts ihrer Längen das Kreuzprodukt zweier
#: Richtungen als null gilt: dann sind sie parallel.
PARALLEL = 1e-12


def kanten(punkte: Sequence[Punkt]) -> Iterator[Tuple[Punkt, Punkt]]:
    """Die Kanten eines Vielecks -- die letzte schliesst zur ersten Ecke."""
    n = len(punkte)
    for i in range(n):
        yield punkte[i], punkte[(i + 1) % n]


def kreuz(o: Punkt, a: Punkt, b: Punkt) -> float:
    """Das Kreuzprodukt ``(a − o) × (b − o)``: positiv, wenn ``b`` links von ``o → a`` liegt."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


# ===========================================================================
# Fläche, Schwerpunkt, Umlaufsinn
# ===========================================================================


def flaeche(punkte: Sequence[Punkt]) -> float:
    """Die Fläche mit Vorzeichen: gegen den Uhrzeigersinn positiv (Gauss)."""
    summe = 0.0
    for (x1, y1), (x2, y2) in kanten(punkte):
        summe += x1 * y2 - x2 * y1
    return summe / 2.0


def schwerpunkt(punkte: Sequence[Punkt], toleranz: float) -> Punkt:
    """
    Der Flächenschwerpunkt -- bei einem Vieleck, dessen Fläche kleiner ist
    als ``toleranz`` im Quadrat, das Mittel seiner Ecken: so auch bei einem
    Punkt oder einer Strecke.
    """
    a = flaeche(punkte)
    if abs(a) < toleranz ** 2:
        n = len(punkte)
        return (sum(p[0] for p in punkte) / n, sum(p[1] for p in punkte) / n)
    sx = sy = 0.0
    for (x1, y1), (x2, y2) in kanten(punkte):
        k = x1 * y2 - x2 * y1
        sx += (x1 + x2) * k
        sy += (y1 + y2) * k
    return (sx / (6.0 * a), sy / (6.0 * a))


def gegen_uhrzeiger(punkte: Sequence[Punkt]) -> List[Punkt]:
    """Das Vieleck gegen den Uhrzeigersinn -- umgedreht, wenn es andersherum läuft."""
    return list(punkte) if flaeche(punkte) >= 0.0 else list(reversed(punkte))


def konvexe_huelle(punkte: Sequence[Punkt]) -> Tuple[Punkt, ...]:
    """
    Die konvexe Hülle gegen den Uhrzeigersinn, ohne Ecken auf einer Geraden
    mit ihren Nachbarn (Andrew) -- bei weniger als drei Punkten die Punkte
    selbst.
    """
    p = sorted(set(punkte))
    if len(p) <= 2:
        return tuple(p)
    unten: List[Punkt] = []
    for q in p:
        while len(unten) >= 2 and kreuz(unten[-2], unten[-1], q) <= 1e-15:
            unten.pop()
        unten.append(q)
    oben: List[Punkt] = []
    for q in reversed(p):
        while len(oben) >= 2 and kreuz(oben[-2], oben[-1], q) <= 1e-15:
            oben.pop()
        oben.append(q)
    return tuple(unten[:-1] + oben[:-1])


# ===========================================================================
# Abschneiden
# ===========================================================================


def halbebene(punkte: Sequence[Punkt], r: Punkt, c: float) -> List[Punkt]:
    """
    Was vom Vieleck in ``p·r ≤ c`` liegt, im selben Umlaufsinn -- leer, wo
    nichts davon liegt (Sutherland-Hodgman). Das gilt auch für ein Vieleck,
    das nicht konvex ist: zerfällt der Teil in Stücke, verbinden sie Kanten
    auf der Geraden, die hin und zurück laufen und sich in Fläche und
    statischen Momenten aufheben. Eine Ecke auf der Geraden zählt einmal.
    """
    heraus: List[Punkt] = []
    for p, q in kanten(punkte):
        dp = p[0] * r[0] + p[1] * r[1] - c
        dq = q[0] * r[0] + q[1] * r[1] - c
        if dp <= 0.0:
            heraus.append(p)
        if (dp < 0.0 < dq) or (dq < 0.0 < dp):
            u = dp / (dp - dq)
            heraus.append((p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])))
    return heraus


def in_konvex(punkte: Sequence[Punkt], konvex: Sequence[Punkt]) -> List[Punkt]:
    """
    Was vom Vieleck im konvexen Vieleck ``konvex`` liegt, das gegen den
    Uhrzeigersinn läuft -- je seiner Kanten :func:`halbebene`; leer, sobald
    weniger als drei Ecken bleiben.
    """
    heraus = list(punkte)
    for a, b in kanten(konvex):
        # Innen liegt links der Kante: (b − a) × (p − a) ≥ 0.
        r = (b[1] - a[1], -(b[0] - a[0]))
        heraus = halbebene(heraus, r, a[0] * r[0] + a[1] * r[1])
        if len(heraus) < 3:
            return []
    return heraus


# ===========================================================================
# Geraden und Strecken
# ===========================================================================


def kreuzung_der_geraden(a: Punkt, d: Punkt, p: Punkt, e: Punkt) -> Optional[Tuple[float, float]]:
    """
    Wo sich die Geraden ``a + u·d`` und ``p + k·e`` schneiden, als ``(u, k)``
    -- ``None``, wenn sie parallel sind (:data:`PARALLEL`).
    """
    nenner = d[0] * e[1] - d[1] * e[0]
    if abs(nenner) <= PARALLEL * math.hypot(*d) * math.hypot(*e):
        return None
    w = (p[0] - a[0], p[1] - a[1])
    return (w[0] * e[1] - w[1] * e[0]) / nenner, (w[0] * d[1] - w[1] * d[0]) / nenner


def kreuzung(a: Punkt, b: Punkt, p: Punkt, q: Punkt) -> Optional[Tuple[float, float]]:
    """
    Wo sich die Geraden durch ``a → b`` und ``p → q`` schneiden, als
    Parameter ``(u, k)`` mit ``a + u·(b − a) = p + k·(q − p)`` -- ``None``,
    wenn sie parallel sind. Ob der Schnitt auf den Strecken liegt, sagen
    ``u`` und ``k`` in ``[0, 1]``.
    """
    return kreuzung_der_geraden(a, (b[0] - a[0], b[1] - a[1]), p, (q[0] - p[0], q[1] - p[1]))


def gerade_im_rechteck(stuetz: Punkt, richtung: Punkt,
                       rechteck: Rechteck) -> Optional[Tuple[Punkt, Punkt]]:
    """
    Das Stück der Geraden ``stuetz + s·richtung`` im Rechteck -- ``None``,
    wo keines (Liang-Barsky).
    """
    von, bis = -math.inf, math.inf
    for achse in (0, 1):
        d, a = richtung[achse], stuetz[achse]
        unten, oben = rechteck[achse], rechteck[achse + 2]
        if abs(d) < 1e-12:
            if not unten <= a <= oben:
                return None
            continue
        s1, s2 = (unten - a) / d, (oben - a) / d
        von, bis = max(von, min(s1, s2)), min(bis, max(s1, s2))
    if von >= bis:
        return None
    return ((stuetz[0] + von * richtung[0], stuetz[1] + von * richtung[1]),
            (stuetz[0] + bis * richtung[0], stuetz[1] + bis * richtung[1]))


def naechster_auf_strecke(p: Punkt, a: Punkt, b: Punkt) -> Punkt:
    """Der Punkt der Strecke ``a``–``b``, der ``p`` am nächsten liegt."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    laenge2 = dx * dx + dy * dy
    if laenge2 == 0.0:
        return a
    t = min(1.0, max(0.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / laenge2))
    return (a[0] + t * dx, a[1] + t * dy)


def abstand_zur_strecke(p: Punkt, a: Punkt, b: Punkt) -> float:
    """Der kürzeste Abstand von ``p`` zur Strecke ``a``–``b``."""
    q = naechster_auf_strecke(p, a, b)
    return math.hypot(p[0] - q[0], p[1] - q[1])


def abstand_zum_rand(p: Punkt, punkte: Sequence[Punkt]) -> float:
    """Der kürzeste Abstand von ``p`` zum Rand des Vielecks."""
    return min(abstand_zur_strecke(p, a, b) for a, b in kanten(punkte))


def lage(p: Punkt, punkte: Sequence[Punkt], toleranz: float) -> int:
    """
    Wo ``p`` zum Vieleck liegt: +1 innen, 0 auf dem Rand -- höchstens
    ``toleranz`` von ihm entfernt --, -1 aussen.

    Nach dem Rand ein Strahl nach rechts: jede Kante, die er kreuzt,
    wechselt zwischen innen und aussen. Die Kanten sind halb offen, unten
    mit und oben ohne ihre Ecke, damit ein Strahl durch eine Ecke nicht
    doppelt zählt.
    """
    if abstand_zum_rand(p, punkte) <= toleranz:
        return 0
    x, y = p
    innen = False
    for (x1, y1), (x2, y2) in kanten(punkte):
        if (y1 > y) != (y2 > y):
            x_schnitt = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if x_schnitt > x:
                innen = not innen
    return 1 if innen else -1
