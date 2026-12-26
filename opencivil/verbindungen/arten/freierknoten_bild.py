"""
opencivil/verbindungen/arten/freierknoten_bild.py -- Ansichten eines selbst zusammengesetzten Knotens.

VERANTWORTUNG:
Die Wände der Teile, die Nähte und die Schrauben einer
:class:`~opencivil.verbindungen.arten.freierknoten.Form` von vorn und von oben, als
Umrisse ihrer Quader, was hinten liegt zuerst; und als Körper im Raum. Gerechnet wird
hier nichts.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List, Sequence, Tuple

from opencivil.core.sprache import T
from opencivil.verbindungen.frei.bausteine import flach
from opencivil.verbindungen.frei.fugen import Naht, Schraubengruppe, aus_der_flaeche
from opencivil.verbindungen.frei.raum import Vektor, betrag, kreuz, mal, minus, plus, punkt
from opencivil.verbindungen.frei.teile import Teil, Wand
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Punkt, Rolle, Sicht, umriss

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.freierknoten import Form

MM = 1e3


def _rolle(t: Teil) -> Rolle:
    return Rolle.BLECH if t.profil is None else Rolle.TRAGEND if t.offen else Rolle.TRAEGER


def _ecken(t: Teil, w: Wand) -> List[Vektor]:
    """Die acht Ecken einer Wand, mm."""
    return [mal(MM, t.achsen.ort((x, w.y + a * w.b_y / 2.0, w.z + b * w.b_z / 2.0)))
            for x in (0.0, t.l) for a in (-1.0, 1.0) for b in (-1.0, 1.0)]


def _huelle(punkte: Sequence[Punkt]) -> List[Punkt]:
    """Der Umriss um Punkte einer Ebene."""
    sortiert = sorted({(round(x, 6), round(y, 6)) for x, y in punkte})

    def halb(folge: Sequence[Punkt]) -> List[Punkt]:
        kette: List[Punkt] = []
        for p in folge:
            while len(kette) > 1 and ((kette[-1][0] - kette[-2][0]) * (p[1] - kette[-2][1])
                                      - (kette[-1][1] - kette[-2][1]) * (p[0] - kette[-2][0])) <= 0.0:
                kette.pop()
            kette.append(p)
        return kette[:-1]

    return halb(sortiert) + halb(sortiert[::-1])


def bild(f: "Form") -> List[Sicht]:
    """Von vorn und von oben -- ohne Teile keine."""
    if not f.teile:
        return []
    return [_sicht(f, T("Von vorn"), 0, 2, (0.0, -1.0, 0.0)), _sicht(f, T("Von oben"), 0, 1, (0.0, 0.0, 1.0))]


def _sicht(f: "Form", titel: str, waagrecht: int, lotrecht: int, zum_auge: Vektor) -> Sicht:
    s = Sicht(titel)

    def flach_auf(p: Vektor) -> Punkt:
        return p[waagrecht], p[lotrecht]

    dinge: List[Tuple[float, Rolle, List[Punkt]]] = []
    for t in f.teile:
        for w in t.waende:
            ecken = _ecken(t, w)
            dinge.append((max(punkt(p, zum_auge) for p in ecken), _rolle(t), _huelle([flach_auf(p) for p in ecken])))
    for fuge in f.fugen:
        if isinstance(fuge, Naht):
            for grund, weg in _naehte(f, fuge):
                ecken = [*grund, *(plus(p, weg) for p in grund)]
                dinge.append((max(punkt(p, zum_auge) for p in ecken) + 0.5, Rolle.NAHT,
                              _huelle([flach_auf(p) for p in ecken])))
    for _, rolle, flaeche in sorted(dinge, key=lambda d: d[0]):
        if len(flaeche) > 2:
            s.flaeche(rolle, flaeche)
    for fuge in f.fugen:
        if not isinstance(fuge, Naht):
            r = fuge.schraube.d * MM / 2.0
            quer = betrag(kreuz(fuge.achse, zum_auge)) > 0.5
            for von, bis in _schrauben(f, fuge):
                if quer:
                    s.linie(Rolle.ACHSE, flach_auf(von), flach_auf(bis))
                else:
                    s.kreis(Rolle.SCHRAUBE, flach_auf(von), r)
    return s


def _naehte(f: "Form", n: Naht) -> List[Tuple[List[Vektor], Vektor]]:
    """Je Naht das Dreieck an ihrem Anfang und wohin sie läuft, mm."""
    eines, s = f.teile[n.teile[0]], n.a * MM * math.sqrt(2.0)
    liegt, heraus = bool(flach(f.teile, n)), []
    for x in n.anlagen:
        weg = mal(MM, minus(x.strecke.bis, x.strecke.von))
        aussen = aus_der_flaeche(f.teile, n, x)
        entlang = mal(1.0 / betrag(weg), kreuz(weg, aussen))
        mitte = eines.achsen.ort((eines.l / 2.0, 0.0, 0.0)) if liegt else n.verteilung.mitte
        if punkt(entlang, minus(x.strecke.von, mitte)) < 0.0:
            entlang = mal(-1.0, entlang)
        ecke = mal(MM, x.strecke.von)
        heraus.append(([ecke, plus(ecke, mal(s, aussen)), plus(ecke, mal(s, entlang))], weg))
    return heraus


def _schrauben(f: "Form", g: Schraubengruppe) -> List[Tuple[Vektor, Vektor]]:
    """Je Schraube, von wo bis wo sie klemmt, mm."""
    vorn, hinten = (w.t * MM for w in g.waende)
    return [(plus(mal(MM, o), mal(-hinten, g.achse)), plus(mal(MM, o), mal(vorn, g.achse)))
            for o in g.orte]


def raum(f: "Form") -> Raumbild:
    r = Raumbild()
    for t in f.teile:
        if t.offen:
            assert t.profil is not None
            grund = [mal(MM, t.achsen.ort((0.0, y / MM, z / MM))) for y, z in umriss(t.profil.name, 0.0, 0.0)]
            r.prisma(_rolle(t), grund, mal(t.l * MM, t.achsen.e[0]))
            continue
        for w in t.waende:
            r.prisma(_rolle(t), [mal(MM, t.achsen.ort((0.0, w.y + a * w.b_y / 2.0, w.z + b * w.b_z / 2.0)))
                                      for a, b in ((-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0))],
                          mal(t.l * MM, t.achsen.e[0]))
    for fuge in f.fugen:
        if isinstance(fuge, Naht):
            for grund, weg in _naehte(f, fuge):
                r.prisma(Rolle.NAHT, grund, weg)
        else:
            for von, bis in _schrauben(f, fuge):
                r.schraube(von, bis, fuge.schraube.d * MM)
    return r
