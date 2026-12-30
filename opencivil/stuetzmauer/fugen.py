"""
opencivil/stuetzmauer/fugen.py -- die Fugen in einer Schwergewichtsmauer.

VERANTWORTUNG:
Wo eine Schwergewichtsmauer waagrecht geschnitten wird, was dort wirkt und
was der unbewehrte Beton widersteht, in Zahlen -- die Herleitung schreiben
die Nachweise (:mod:`.unbewehrt`).

WAS WIRKT (nach Vorgabe, dem Benutzer am 2026-12-22 vorgeschlagen):
Der Teil der Mauer über einer Fuge ist selbst eine Schwergewichtsmauer, die
Fuge ihre Sohle: dieselbe Rechnung (:mod:`.kraefte`) gibt, was in ihr wirkt.
Geschnitten wird in :data:`STELLEN` Fugen gleichen Abstands, die unterste
an der Sohle. Es gilt der Erddruck für Beton und Gebrauch, in der Regel der
erhöhte aktive; das Wasser drückt auch in die Fuge, zwischen den Spiegeln
hinten und vorn geradlinig verteilt. Der Erdwiderstand vor dem Fuss zählt
nicht. Die Fälle der Tragsicherheit wie in der Fussplatte einer
Winkelstützmauer (:func:`~.kraefte.betonfaelle`).

WAS WIDERSTEHT:
- Druck: der Beton zieht nicht, und seine Druckfestigkeit zählt um 20 %
  abgemindert (SIA 262:2025, 5.5.1.2, 5.5.1.3). Im Gleichgewicht steht die
  Resultierende mitten im Spannungsblock, N = f · (d − 2·e): das begrenzt
  die Ausmitte.
- Klaffen im Gebrauch: höchstens bis zur Mitte der Fuge, |e| ≤ d/3 -- nach
  Vorgabe, nicht nachgeschlagen: 5.5.1 nennt keine Grenze.
- Abscheren: die Schubfestigkeit einer Fuge (Gl. (54), Tabelle 11) auf der
  gedrückten Breite d − 2·e. Ihre obere Grenze rechnet mit k_c = 0.5
  (4.3.4.3.1): das ist die sichere Seite.

EINHEITEN:
Die Fugen in m und kN wie :mod:`.kraefte`, die Widerstände in SI, je Meter.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import List, Optional, Sequence, Tuple

from opencivil.core.einheiten import kleinstes
from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.erddruck import wand as erddruck
from opencivil.stuetzmauer.kraefte import (
    Befund, Betonfall, Mauer, Sohle, Sohlfall, betonfaelle, druckwand, einwirkungen, koerper,
    sohle,
)

REFERENZ_FUGE = "SIA 262:2025, 4.3.4.3.2, (54), Tabelle 11"

#: In so vielen Fugen gleichen Abstands ist die Mauer geschnitten, die unterste an der Sohle.
STELLEN = 10

#: Um so viel zählt die Druckfestigkeit des unbewehrten Betons weniger (SIA 262:2025, 5.5.1.2).
ABMINDERUNG = 0.8

#: Die Grenze der Ausmitte im Gebrauch, bezogen auf d: die Fuge klafft bis zur Mitte.
KLAFFGRENZE = 1.0 / 3.0

#: Die obere Grenze der Schubfestigkeit einer Fuge, bezogen auf k_c · f_cd (SIA 262:2025, (54)).
SCHUBGRENZE = 0.30

#: Womit f_cd in einer Fuge zählt (SIA 262:2025, 4.3.4.3.1).
K_C = 0.5


class Fugenflaeche(Wahl):
    """Wie rau eine Betonierfuge ist (SIA 262:2025, Tabelle 11)."""

    SEHR_GLATT = ("sehr_glatt", T("sehr glatt"),
                  T("Gegen eine Schalung aus Stahl, Kunststoff oder behandeltem Holz betoniert"))
    GLATT = "glatt", T("glatt", zusammenhang="fuge"), T("Der Beton ist nicht nachbehandelt")
    RAU = "rau", T("rau", zusammenhang="fuge"), T("Die Oberfläche ist stark aufgeraut")
    FORMSCHLUESSIG = ("formschluessig", T("verzahnt"),
                      T("Schubnocken, mindestens 10 mm tief"))

    @property
    def beiwerte(self) -> Tuple[float, float]:
        """k_cτ und k_cσ."""
        return {Fugenflaeche.SEHR_GLATT: (0.033, 0.5), Fugenflaeche.GLATT: (0.27, 0.6),
                Fugenflaeche.RAU: (0.50, 0.7), Fugenflaeche.FORMSCHLUESSIG: (0.50, 0.9)}[self]


@dataclass(frozen=True)
class Fuge:
    """Eine Fuge: die Mauer über ihr, mit ihren Fällen."""

    mauer: Mauer
    faelle: Tuple[Betonfall, ...]
    kern: Sohle
    """Der Gebrauch, mit der grössten Ausmitte."""

    @property
    def z(self) -> float:
        """Die Tiefe unter der Oberkante der Mauer, in m."""
        return self.mauer.form.H

    @property
    def d(self) -> float:
        """Die Dicke der Mauer in der Fuge, in m."""
        return self.mauer.form.B


def fugen(m: Mauer) -> List[Fuge]:
    """Die Fugen einer Schwergewichtsmauer, von oben nach unten."""
    return [_fuge(m, m.form.H * i / STELLEN) for i in range(1, STELLEN + 1)]


def _fuge(m: Mauer, z: float) -> Fuge:
    teil = replace(m, form=m.form.bis(z), t=m.t - (m.form.H - z), erdwiderstand=False,
                   sohle_undrainiert=False)
    alle = einwirkungen(teil, Befund(teil, koerper=koerper(teil)),
                        erddruck.rechne(druckwand(teil, m.druck_gebrauch)))
    return Fuge(teil, betonfaelle(teil, alle), sohle(teil, Sohlfall.KERN, alle))


# ===========================================================================
# Was widersteht
# ===========================================================================


@dataclass(frozen=True)
class Stelle:
    """Eine Fuge in einem Fall, mit dem Grad ihres Nachweises -- null, wo es kein Gleichgewicht gibt."""

    fuge: Fuge
    sohle: Sohle
    fall: Optional[Betonfall]
    """Der Fall der Tragsicherheit -- ``None`` im Gebrauch."""

    widerstand: float
    """Die grösste Ausmitte in m oder die Schubkraft in N/m, die aufzunehmen ist."""

    grad: float


def _grad(widerstand: float, einwirkung: float) -> float:
    if widerstand <= 0.0:
        return 0.0
    return widerstand / abs(einwirkung) if abs(einwirkung) > 1e-12 else math.inf


def _knappste(stellen: Sequence[Stelle]) -> Stelle:
    return kleinstes(stellen, lambda s: s.grad)


def druck(alle: Sequence[Fuge], f_cd: float) -> Stelle:
    """Wo die Ausmitte ihrer Grenze am nächsten kommt: e_Rd = d/2 · (1 − N/(d · 0.8 · f_cd))."""
    def stelle(fuge: Fuge, fall: Betonfall) -> Stelle:
        s = fall.sohle
        e_Rd = fuge.d / 2.0 * (1.0 - 1e3 * s.N / (fuge.d * ABMINDERUNG * f_cd))
        if s.e is None:
            return Stelle(fuge, s, fall, 0.0, 0.0)
        return Stelle(fuge, s, fall, e_Rd, _grad(e_Rd, s.e))

    return _knappste([stelle(fuge, fall) for fuge in alle for fall in fuge.faelle])


def klaffen(alle: Sequence[Fuge]) -> Stelle:
    """Wo die Fuge im Gebrauch am weitesten klafft."""
    def stelle(fuge: Fuge) -> Stelle:
        grenze = KLAFFGRENZE * fuge.d
        e = fuge.kern.e
        return Stelle(fuge, fuge.kern, None, grenze, 0.0 if e is None else _grad(grenze, e))

    return _knappste([stelle(fuge) for fuge in alle])


def schubfestigkeit(flaeche: Fugenflaeche, sigma: float, *, tau_cd: float, f_cd: float) -> float:
    """Die Schubfestigkeit einer Fuge unter dem Druck ``sigma`` ≥ 0, in Pa (Gl. (54))."""
    k_tau, k_sigma = flaeche.beiwerte
    return min(k_tau * tau_cd + k_sigma * sigma, SCHUBGRENZE * K_C * f_cd)


def abscheren(alle: Sequence[Fuge], flaeche: Fugenflaeche, *, tau_cd: float,
              f_cd: float) -> Stelle:
    """Wo der Schub seinem Widerstand am nächsten kommt, auf der gedrückten Breite d − 2·|e|."""
    def stelle(fuge: Fuge, fall: Betonfall) -> Stelle:
        s = fall.sohle
        breite = 0.0 if s.e is None else fuge.d - 2.0 * abs(s.e)
        if breite <= 0.0:
            return Stelle(fuge, s, fall, 0.0, 0.0)
        V_Rd = breite * schubfestigkeit(flaeche, 1e3 * s.N / breite, tau_cd=tau_cd, f_cd=f_cd)
        return Stelle(fuge, s, fall, V_Rd, _grad(V_Rd, 1e3 * s.H))

    return _knappste([stelle(fuge, fall) for fuge in alle for fall in fuge.faelle])
