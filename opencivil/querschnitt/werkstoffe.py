"""
opencivil/querschnitt/werkstoffe.py -- die Baustoffe eines Querschnitts als Werkstoffe der Interaktion.

VERANTWORTUNG:
Aus einem Baustoff und einer Rechenwahl wird hier der Werkstoff, mit dem die
Interaktion rechnet (:func:`werkstoff`), und sein Gesetz schreibt sich mit
seinen Werten in die Herleitung (:func:`gesetzwerte`,
:func:`gesetz_protokollieren`) -- fuer den gezeichneten Querschnitt
(:mod:`opencivil.querschnitt.analyse`), seine Spannungen und den Pfahl.
Welche Kennwerte die Nachweise dafuer lesen, sagt :data:`KENNWERTE`. Bis
2026-12-10 stand das in :mod:`opencivil.querschnitt.analyse`.

BAUSTAHL IN EINER DICKE:
Ein Baustahl rechnet mit der Spalte von SIA 263:2013, Tabelle 1, die zur
Dicke seines Teils passt (:class:`Gruppe`; welche Dicke ein gezeichnetes Teil
hat, sagt :attr:`~opencivil.querschnitt.analyse.Flaechenteil.dicke`): ueber
40 mm mit ``f_y^{t>40}``, als Bemessungswert durch ``γ_M1`` geteilt (4.1.1,
(1); 4.1.3) -- wie im Stahlbau (:mod:`opencivil.stahlbau.querschnitt`). Bis
2026-12-10 rechnete der gezeichnete Querschnitt jedes Blech mit ``f_y``, der
Stahlbau desselben Querschnitts mit ``f_y^{t>40}``. Die Grenzdehnung bleibt
die des Materials, aus ``f_y`` (nach Vorgabe, nicht nachgeschlagen).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Dict, Optional, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.wert import Wert, kennung_aus
from opencivil.material.basis import Baustoff, Baustoffart
from opencivil.material.baustahl import DICK_AB
from opencivil.querschnitt.gesetzwahl import Rechenwahl, Werkstoffsatz, betongesetz, holzgesetz
from opencivil.querschnitt.interaktion import Werkstoff
from opencivil.querschnitt.werkstoffgesetz import (
    Baustahlgesetz, Gesetz, Profilblechgesetz, Stahlgesetz,
)

#: Die Kennwerte, die die Nachweise eines Werkstoffs lesen -- je Art alle, die
#: eine der Wahlen braucht. Das Rechenwerk rechnet sie ohnehin. Aus ``E_cm``
#: entsteht der Beiwert der Parabel, wie bei der Platte, beim Knicken aus
#: ``E_cd``; der Gebrauchszustand rechnet mit ``E_cm/(1+phi)``. Der Baustahl
#: liest dazu, was ein Teil ueber 40 mm braucht (:class:`Gruppe`).
KENNWERTE = {
    Baustoffart.BETON: ("f_ck", "f_cd", "eps_c1d", "eps_c2d", "f_ctm", "E_cm", "E_cd"),
    Baustoffart.BETONSTAHL: ("f_yk", "f_yd", "f_yk_druck", "f_yd_druck", "E_s", "eps_ud"),
    Baustoffart.SPANNSTAHL: ("f_pk", "f_p01k", "f_pd", "E_p", "E_p_litze", "eps_ud"),
    Baustoffart.BAUSTAHL: ("f_y", "f_yd", "f_y_dick", "gamma_M1", "E_a", "eps_ud"),
    Baustoffart.HOLZ: ("f_t_0_d", "f_c_0_d", "E_0_mean", "eps_cu"),
    Baustoffart.PROFILBLECH: ("f_yp", "f_ypd", "E_a", "eps_ud"),
}


@dataclass(frozen=True)
class Gruppe:
    """
    Ein Baustoff, wie er rechnet: ein Baustahl in einer Dicke, jeder andere,
    wie er ist -- je Gruppe ein Werkstoff im gezeichneten Querschnitt und eine
    Fliessgrenze im Stahlbau. Bis 2026-12-10 kannte nur der Stahlbau sie.
    """

    stoff: Baustoff
    dick: bool = False
    """Ob die rechte Spalte von SIA 263:2013, Tabelle 1 gilt -- nur beim Baustahl."""

    @property
    def name(self) -> str:
        """«S355» -- dick «S355, t > 40 mm»."""
        return f"{self.stoff.name}, t > {DICK_AB:g} mm" if self.dick else self.stoff.name

    @property
    def kennung(self) -> str:
        """Fuer die Kennungen der Herleitung: die des Baustoffs, dick mit ``_dick``."""
        return kennung_aus(self.stoff.id) + ("_dick" if self.dick else "")

    def kennwert(self, kurz: str) -> str:
        """Der Kennwert in dieser Dicke: ``f_y`` oder ``f_y_dick``."""
        return f"{kurz}_dick" if self.dick else kurz

    def zeichen(self, symbol: str) -> str:
        """Ein Zeichen in dieser Dicke -- dick mit ``t>40`` oben, wie die rechte Spalte."""
        return f"{symbol}^{{t>{DICK_AB:g}}}" if self.dick else symbol


def _streckgrenze_dick(stoff: Baustoff, wahl: Rechenwahl) -> Tuple[str, Optional[str]]:
    """
    Woraus die Streckgrenze eines Baustahls ueber 40 mm entsteht: ``f_y_dick``,
    mit Bemessungswerten geteilt durch ``gamma_M1`` (SIA 263:2013, 4.1.1,
    (1)) -- die eine Stelle fuer Werkstoff und Herleitung.
    """
    teiler = "gamma_M1" if wahl.satz(stoff) is Werkstoffsatz.BEMESSUNG else None
    return "f_y_dick", teiler


def werkstoff(gruppe: Gruppe, wert: Callable[[str], float], wahl: Rechenwahl, *,
              ungerissen: bool = False) -> Werkstoff:
    """
    Ein Baustoff als Werkstoff der Interaktion -- die eine Stelle, die ihn
    baut, fuer den gezeichneten Querschnitt und den Pfahl. ``wert`` liefert
    zu einer Wert-ID die Zahl in SI.

    Beton: das Gesetz seiner Rechenart, gebaut wie bei der Platte
    (:func:`~opencivil.querschnitt.gesetzwahl.betongesetz`), der Beiwert der
    Parabel also aus ``E_cm/(1+phi)`` -- oder, ``ungerissen``, linear in
    Druck und Zug mit demselben Modul, aus derselben Stelle; gedrueckt bis
    ``-eps_c2d`` samt Punkt C, verdraengt von den Staeben. Betonstahl: bilinear,
    ``±eps_ud``. Baustahl: elastisch-plastisch, in Zug und Druck gleich,
    ``±eps_ud``, in der Dicke seiner Gruppe. Holz: in Faserrichtung linear bis
    zum Bruch oder, wie die Wahl es sagt, auf Druck elastisch-plastisch bis
    ``-eps_cu`` (:func:`~opencivil.querschnitt.gesetzwahl.holzgesetz`). Der
    Wertesatz bestimmt, wo die Plateaus liegen (``f_cd`` oder ``f_ck``,
    ``f_yd`` oder ``f_yk``, beim Baustahl ``f_yd`` oder ``f_y``); Moduln und
    Dehnungsgrenzen bleiben
    (:class:`~opencivil.querschnitt.gesetzwahl.Werkstoffsatz`). Das Holz hat
    keinen: SIA 265:2012 nennt nur Bemessungswerte. Welche Kennwerte ein
    Gesetz nimmt, sagt :meth:`~opencivil.querschnitt.gesetzwahl.Rechenwahl.kennwerte`.
    Jeder Werkstoff traegt das Wort seiner Art, fuer die Namen seiner Grenzen.

    Bis 2026-10-16 baute die Spannung-Dehnung-Analyse ihre Werkstoffe
    selbst, und der Bruchzustand nahm den Beiwert der Parabel aus ``E_cd``.
    """
    stoff = gruppe.stoff
    w = lambda k: abs(wert(stoff.id_von(k)))
    satz = wahl.satz(stoff)
    if stoff.art is Baustoffart.BETON:
        eps_c1d, eps_c2d = w("eps_c1d"), w("eps_c2d")
        gesetz = betongesetz(wahl, wahl.art_von(stoff), f_c=w(satz.beton), E_c=w(wahl.modul),
                             eps_c1d=eps_c1d, eps_c2d=eps_c2d, ungerissen=ungerissen)
        return Werkstoff(gruppe.name, gesetz, -eps_c2d, math.inf,
                         c_punkt=(eps_c1d, eps_c2d), verdraengbar=True, wort=stoff.art.beschriftung)
    k = wahl.kennwerte(stoff)
    if stoff.art in (Baustoffart.BAUSTAHL, Baustoffart.PROFILBLECH):
        art = Baustahlgesetz if stoff.art is Baustoffart.BAUSTAHL else Profilblechgesetz
        f_yd = w(k["f_s"])
        if gruppe.dick:
            f_y, teiler = _streckgrenze_dick(stoff, wahl)
            f_yd = w(f_y) / (w(teiler) if teiler is not None else 1.0)
        gesetz = art.gleich(E_a=w(k["E_s"]), f_yd=f_yd, eps_ud=w(k["eps_ud"]))
        return Werkstoff(gruppe.name, gesetz, -gesetz.eps_ud, gesetz.eps_ud,
                         wort=stoff.art.beschriftung)
    if stoff.art is Baustoffart.HOLZ:
        gesetz = holzgesetz(wahl.holz_von(stoff), E=w(k["E"]), f_t=w(k["f_t"]), f_c=w(k["f_c"]),
                            eps_cu=w(k["eps_cu"]))
        return Werkstoff(gruppe.name, gesetz, -gesetz.grenzstauchung, gesetz.eps_t,
                         wort=stoff.art.beschriftung)
    gesetz = Stahlgesetz(E_s=w("E_s"), f_yd=w(satz.stahl),
                         f_yd_druck=w(satz.stahl_druck), eps_ud=w("eps_ud"))
    return Werkstoff(gruppe.name, gesetz, -gesetz.eps_ud, gesetz.eps_ud)


def gesetzwerte(p: Protokoll, wert: Callable[[str], Wert], gruppe: Gruppe, wahl: Rechenwahl,
                basis: str) -> Dict[str, Wert]:
    """
    Je Rolle des Gesetzes einer Gruppe ihr Wert
    (:meth:`~opencivil.querschnitt.gesetzwahl.Rechenwahl.kennwerte`) --
    ``wert`` liefert ihn zu einer Wert-ID. Beim Baustahl ueber 40 mm die
    Streckgrenze der rechten Spalte, als Bemessungswert vorher in ``p``
    hergeleitet, unter ``basis``.
    """
    stoff = gruppe.stoff
    werte = {rolle: wert(stoff.id_von(k)) for rolle, k in wahl.kennwerte(stoff).items()}
    if not gruppe.dick:
        return werte
    kurz, teiler = _streckgrenze_dick(stoff, wahl)
    f_y = wert(stoff.id_von(kurz))
    if teiler is None:
        werte["f_s"] = f_y
        return werte
    gamma = wert(stoff.id_von(teiler))
    f_yd = Zwischenwerte(basis).spannung(
        "f_yd", gruppe.zeichen("f_{yd}"), f_y.groesse.si / gamma.groesse.si,
        f"Bemessungswert der Streckgrenze für t > {DICK_AB:g} mm")
    p.formel(f_yd, r"\frac{@f_y}{@gamma_M1}", {"f_y": f_y, "gamma_M1": gamma},
             titel=f"Bemessungswert der Streckgrenze, {gruppe.name}",
             referenz="SIA 263:2013, 4.1.1, (1); 4.1.3; Tabelle 1")
    werte["f_s"] = f_yd
    return werte


def gesetz_protokollieren(p: Protokoll, e: Eingaben, gruppe: Gruppe, gesetz: Gesetz,
                          wahl: Rechenwahl, basis: str) -> None:
    """
    Das Gesetz einer Gruppe in die Herleitung, mit den Kennwerten, aus denen
    es gebaut ist (:func:`werkstoff`, :func:`gesetzwerte`) -- gelesen aus
    ``e``.
    """
    unter = f"{basis}.{gruppe.kennung}"
    gesetz.protokoll(p, gesetzwerte(p, e.nach_id(), gruppe, wahl, unter),
                     titel=f"Werkstoffgesetz {gruppe.name}, {wahl.satz(gruppe.stoff).beschriftung}",
                     basis=unter)
