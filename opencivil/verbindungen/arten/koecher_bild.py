"""
opencivil/verbindungen/arten/koecher_bild.py -- Schnitt und Grundriss einer Stütze im Köcher.

VERANTWORTUNG:
Aus dem :class:`~opencivil.verbindungen.koecher.Koecher` das Bild in den Wörtern
von :mod:`opencivil.verbindungen.zeichnung`: der Schnitt in der Richtung der
Querkraft, daneben der Köcher von oben. Gerechnet wird hier nichts.

ACHSEN:
In mm; x in der Richtung der Querkraft ab der Mitte der Stütze, y quer dazu,
die Höhe null ist der obere Rand des Köchers.
"""

from __future__ import annotations

from typing import List, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.koecher import Koecher
from opencivil.verbindungen.raumbild import Raumbild, rechteck
from opencivil.verbindungen.zeichnung import Mass, Rolle, Sicht

#: Wie weit die Stütze über den Köcher hinaus gezeichnet ist, wie dick die
#: Fundamentplatte und wie weit sie vorsteht, mm.
DARUEBER, PLATTE, VOR = 300.0, 250.0, 200.0


def _ringhoehen(k: Koecher) -> List[float]:
    """Wo die Ringe liegen: im oberen Drittel, und bei glatter Schalung auch im unteren."""
    def lagen(n: int) -> List[float]:
        s = k.ringabstand(n)
        return [(k.c + k.D_r / 2.0 + i * s) * 1e3 for i in range(n)]
    return ([-z for z in lagen(k.n_o)] + ([-k.t * 1e3 + z for z in lagen(k.n_u)] if k.glatt else []))


def _ring(k: Koecher) -> Tuple[float, float]:
    """Wie weit die Achse eines Rings von der Mitte liegt, in x und in y."""
    innen = (k.c + k.D_r / 2.0) * 1e3
    return k.a_0 * 500.0 - innen, k.b_0 * 500.0 - innen


def _senkrechte(k: Koecher) -> Tuple[float, List[float]]:
    """Wo die senkrechten Stäbe einer Seite stehen: ihr x und je Stab sein y, innen an den Ringen."""
    x, y = _ring(k)
    innen = (k.D_r + k.D_v) * 500.0
    aussen = y - innen
    return x - innen, [aussen * (2.0 * i / (k.n_v - 1) - 1.0) for i in range(k.n_v)]


def bild(k: Koecher) -> List[Sicht]:
    h, b, t, fuge = k.h * 500.0, k.b * 500.0, k.t * 1e3, k.t_m * 1e3
    a_0, b_0, unten = k.a_0 * 500.0, k.b_0 * 500.0, -t - fuge
    D_r, D_v = k.D_r * 1e3, k.D_v * 1e3
    x_v, stellen = _senkrechte(k)

    schnitt = Sicht(T("Schnitt in der Richtung der Querkraft"))
    schnitt.rechteck(Rolle.BETON, (-a_0 - VOR, a_0 + VOR), (unten - PLATTE, unten))
    for seite in (-1.0, 1.0):
        schnitt.rechteck(Rolle.BETON, tuple(sorted((seite * (h + fuge), seite * a_0))), (unten, 0.0))
    schnitt.rechteck(Rolle.MOERTEL, (-h - fuge, h + fuge), (unten, 0.0))
    schnitt.rechteck(Rolle.TRAGEND, (-h, h), (-t, DARUEBER))
    for x in (-x_v, x_v):
        schnitt.rechteck(Rolle.SCHRAUBE, (x - D_v / 2.0, x + D_v / 2.0), (unten - PLATTE + 50.0, -k.c * 1e3))
    for z in _ringhoehen(k):
        for x in (-_ring(k)[0], _ring(k)[0]):
            schnitt.kreis(Rolle.SCHRAUBE, (x, z), D_r / 2.0)
    schnitt.masse = [Mass("t_m", h, h + fuge, False), Mass("d_w", -a_0, -h - fuge, False),
                     Mass("h", -h, h, False, 1), Mass("t", -t, 0.0, True)]

    grundriss = Sicht(T("Der Köcher von oben"))
    grundriss.rechteck(Rolle.BETON, (-a_0, a_0), (-b_0, b_0))
    grundriss.rechteck(Rolle.MOERTEL, (-h - fuge, h + fuge), (-b - fuge, b + fuge))
    grundriss.rechteck(Rolle.TRAGEND, (-h, h), (-b, b))
    x_r, y_r = _ring(k)
    for y in (-y_r, y_r):
        grundriss.rechteck(Rolle.SCHRAUBE, (-x_r - D_r / 2.0, x_r + D_r / 2.0), (y - D_r / 2.0, y + D_r / 2.0))
    for x in (-x_r, x_r):
        grundriss.rechteck(Rolle.SCHRAUBE, (x - D_r / 2.0, x + D_r / 2.0), (-y_r - D_r / 2.0, y_r + D_r / 2.0))
    for x in (-x_v, x_v):
        for y in stellen:
            grundriss.kreis(Rolle.SCHRAUBE, (x, y), D_v / 2.0)
    grundriss.masse = [Mass("a_0", -a_0, a_0, False), Mass("b", -b, b, True), Mass("b_0", -b_0, b_0, True, 1)]
    return [schnitt, grundriss]


def raum(k: Koecher) -> Raumbild:
    r, h, b, t, fuge = Raumbild(), k.h * 500.0, k.b * 500.0, k.t * 1e3, k.t_m * 1e3
    a_0, b_0, unten = k.a_0 * 500.0, k.b_0 * 500.0, -t - fuge
    r.quader(Rolle.BETON, (-a_0 - VOR, a_0 + VOR), (-b_0 - VOR, b_0 + VOR), (unten - PLATTE, unten))
    innen_x, innen_y = h + fuge, b + fuge
    for seite in (-1.0, 1.0):
        r.quader(Rolle.BETON, tuple(sorted((seite * innen_x, seite * a_0))), (-b_0, b_0), (unten, 0.0))
        r.quader(Rolle.BETON, (-innen_x, innen_x), tuple(sorted((seite * innen_y, seite * b_0))), (unten, 0.0))
        r.quader(Rolle.MOERTEL, tuple(sorted((seite * h, seite * innen_x))), (-innen_y, innen_y), (unten, 0.0))
        r.quader(Rolle.MOERTEL, (-h, h), tuple(sorted((seite * b, seite * innen_y))), (unten, 0.0))
    r.quader(Rolle.MOERTEL, (-h, h), (-b, b), (unten, -t))
    r.quader(Rolle.TRAGEND, (-h, h), (-b, b), (-t, DARUEBER))
    x_r, y_r = _ring(k)
    ecken = rechteck((-x_r, x_r), (-y_r, y_r))
    for z in _ringhoehen(k):
        for von, nach in zip(ecken, ecken[1:] + ecken[:1]):
            r.stift((*von, z), (*nach, z), k.D_r * 1e3)
    x_v, stellen = _senkrechte(k)
    for x in (-x_v, x_v):
        for y in stellen:
            r.stift((x, y, unten - PLATTE + 50.0), (x, y, -k.c * 1e3), k.D_v * 1e3)
    return r
