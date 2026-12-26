"""
opencivil/verbindungen/arten/blechform_bild.py -- das Knotenblech im Bild, mit seiner Naht und dem Gurt.

VERANTWORTUNG:
Was jede Verbindung mit einem Knotenblech (:mod:`.blechform`) davon zeichnet:
in der Ansicht, im Schnitt längs des Stabs und im Raum. Gerechnet wird hier nichts.

ACHSEN:
Wie in der Form; im Schnitt liegt 0 in der Mitte des Blechs. In mm.
"""

from __future__ import annotations

import math

from opencivil.verbindungen.arten.blechform import Blechform
from opencivil.verbindungen.arten.fahnenblech_bild import UEBERSTAND
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Punkt, Rolle, Sicht

#: Wie dick der Gurt und wie weit er neben der Naht im Bild ist, mm.
GURT, GURT_NEBEN = 50.0, 40.0


class _Naht:
    """Wo die Naht im Bild liegt: ihr Anfang, ihr Schluss und die Richtungen längs und zum Blech hin."""

    def __init__(self, f: Blechform) -> None:
        self.anfang, self.schluss = (f.e_N - f.l_K / 2.0) * 1e3, (f.e_N + f.l_K / 2.0) * 1e3
        self.laengs, self.quer = (math.cos(f.alpha), math.sin(f.alpha)), (math.sin(f.alpha), -math.cos(f.alpha))
        self.schenkel = f.a * 1e3 * math.sqrt(2.0)

    def ort(self, l: float, d: float) -> Punkt:
        return l * self.laengs[0] + d * self.quer[0], l * self.laengs[1] + d * self.quer[1]

    def streifen(self, neben: float, dicke: float) -> "list[Punkt]":
        """Ein Streifen längs der Naht, ``neben`` weiter als sie und ``dicke`` zum Blech hin."""
        von, bis = self.anfang - neben, self.schluss + neben
        return [self.ort(von, 0.0), self.ort(bis, 0.0), self.ort(bis, dicke), self.ort(von, dicke)]


def in_der_ansicht(s: Sicht, f: Blechform) -> None:
    """Der Gurt, das Blech und die Naht dazwischen."""
    naht = _Naht(f)
    s.flaeche(Rolle.TRAGEND, naht.streifen(GURT_NEBEN, -GURT))
    s.vom_tragenden = len(s.teile)
    s.flaeche(Rolle.BLECH, [(x * 1e3, z * 1e3) for x, z in f.umriss])
    s.flaeche(Rolle.NAHT, naht.streifen(0.0, naht.schenkel))


def im_schnitt(s: Sicht, f: Blechform, halb: float) -> None:
    """Dasselbe von oben, in der Mitte des Blechs geschnitten, das ``2 halb`` dick ist."""
    x, schraeg, schenkel = f.mitte * 1e3 / math.tan(f.alpha), 1.0 / math.sin(f.alpha), _Naht(f).schenkel
    breit = halb + UEBERSTAND
    s.rechteck(Rolle.TRAGEND, (x - GURT * schraeg, x), (-breit, breit))
    s.rechteck(Rolle.BLECH, (x, f.ende * 1e3), (-halb, halb))
    for seite in (-1.0, 1.0):
        s.flaeche(Rolle.NAHT, [(x, seite * halb), (x + schenkel * schraeg, seite * halb),
                               (x, seite * (halb + schenkel))])


def im_raum(r: Raumbild, f: Blechform, halb: float) -> None:
    """Dasselbe im Raum."""
    naht, breit = _Naht(f), halb + UEBERSTAND
    r.quer(Rolle.TRAGEND, naht.streifen(GURT_NEBEN, -GURT), (-breit, breit))
    r.quer(Rolle.BLECH, [(x * 1e3, z * 1e3) for x, z in f.umriss], (-halb, halb))
    (x_0, z_0), lang = naht.ort(naht.anfang, 0.0), naht.schluss - naht.anfang
    for seite in (-1.0, 1.0):
        r.naht((x_0, seite * halb, z_0), (lang * naht.laengs[0], 0.0, lang * naht.laengs[1]),
               (naht.schenkel * naht.quer[0], 0.0, naht.schenkel * naht.quer[1]), (0.0, seite * naht.schenkel, 0.0))
