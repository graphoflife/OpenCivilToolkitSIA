"""
opencivil/projekt/aufbau/balkensystem_analytisch.py -- ein Balkensystem in Zeichen wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.balkensystem_analytisch.BalkensystemAnalytischEintrag`
das genaue Modell (:func:`modell_von`, :mod:`opencivil.analytisch.modell`)
mit seinen Meldungen, und daraus das Bauteil im Rechenwerk (:func:`bauen`).
Jeder Text wird hier zur genauen Zahl
(:func:`~opencivil.algebra.text.bruch`); dass er sich lesen laesst, hat
die Pruefung vor dem Bauen schon gesagt
(:func:`~opencivil.projekt.lesen.inhalt_pruefen`).

WIE IM BALKENSYSTEM:
Dieselben Regeln fuer Faelle und Kennungen, eine Last ohne Lastfall und
die Beiwerte einer Kombination (:mod:`opencivil.projekt.aufbau.faelle`);
eine Kraft und eine Lagerverschiebung am Knoten zeigen wie dort in ihre
Richtung (:attr:`~opencivil.stabwerk.eben.Lastrichtung.systemvektor`). Ein
Beiwert ist eine Kommazahl, wie im Balkensystem; genau gilt er als die
Dezimalzahl, als die er dasteht -- 1.35 ist 27/20.
"""

from __future__ import annotations

from fractions import Fraction
from typing import TYPE_CHECKING, Dict, List, Tuple, Union

from opencivil.algebra.text import bruch
from opencivil.analytisch.modell import (
    Kombination, Knoten, Knotenlast, Lager, Lagerverschiebung, Lastfall, Stab, Stablast, System,
    Vereinfachung,
)
from opencivil.analytisch.werk import AnalytischesSystem
from opencivil.core.sprache import T, aufgezaehlt
from opencivil.projekt.balkensystem import Lagerhalt
from opencivil.projekt.balkensystem_analytisch import (
    AnalytischeKnotenlastEintrag, AnalytischesLagerEintrag, BalkensystemAnalytischEintrag,
)
from opencivil.stabwerk.modell import FEST, FREI, Halt, feder
from opencivil.stabwerk.system import Meldung

from opencivil.projekt.aufbau.faelle import beiwerte, doppelte_kennungen, faelle_pruefen, ohne_lastfall
from opencivil.projekt.aufbau.kern import Aufbau, Bauteil

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart


def modell_von(eintrag: BalkensystemAnalytischEintrag) -> Tuple[System, List[Meldung]]:
    """Das genaue Modell der Beschreibung und was an ihr nicht stimmt -- siehe Dateikopf."""
    e = eintrag
    meldungen = list(faelle_pruefen(e.lastfaelle, e.kombinationen))
    meldungen.extend(doppelte_kennungen(
        (T("Knoten"), e.knoten), *((art.mehrzahl, e.teile_der(art)) for art in e.TEILE)))
    eigen = [lf.name for lf in e.lastfaelle if lf.eigengewicht]
    if eigen:
        meldungen.append(Meldung(T("Ein Eigengewicht gibt es hier nicht – ohne Material wiegt "
                                   "kein Stab etwas; {faelle} {n:bekommt|bekommen} keines.",
                                   faelle=aufgezaehlt([T("«{name}»", name=name) for name in eigen]),
                                   n=len(eigen)), fehler=False))
    lasten: Dict[str, List[Union[Stablast, Knotenlast, Lagerverschiebung]]] = {
        lf.kennung: [] for lf in e.lastfaelle}
    for l in e.linien:
        for last in l.lasten:
            if last.lastfall not in lasten:
                meldungen.append(ohne_lastfall(last.kennung or l.kennung))
                continue
            lasten[last.lastfall].append(Stablast(
                l.kennung, last.art, bruch(last.wert_a),
                bruch(last.wert_b) if last.verteilt and last.wert_b is not None else None,
                richtung=last.richtung,
                von=Fraction(0) if last.verteilt else bruch(last.stelle),
                projiziert=last.projiziert))
    for p in e.knotenlasten:
        if p.lastfall not in lasten:
            meldungen.append(ohne_lastfall(p.kennung))
            continue
        lasten[p.lastfall].append(_knotenlast(p))
    faktoren, hinweise = beiwerte(e.kombinationen, e.lastfaelle)
    meldungen.extend(hinweise)
    system = System(
        knoten=[Knoten(k.kennung, bruch(k.x), bruch(k.z)) for k in e.knoten],
        staebe=[Stab(l.kennung, l.von, l.bis, EI=bruch(l.ei, unendlich=True),
                     EA=bruch(l.ea, unendlich=True), gelenk_a=l.gelenk_anfang,
                     gelenk_b=l.gelenk_ende) for l in e.linien],
        lager=[_lager(a) for a in e.lager],
        lastfaelle=[Lastfall(lf.name, lasten[lf.kennung]) for lf in e.lastfaelle],
        kombinationen=[Kombination(name, {lf: Fraction(repr(float(b))) for lf, b in je.items()})
                       for name, je in faktoren],
        vereinfachung=Vereinfachung(
            steifigkeit=e.steifigkeit_in, lasten=e.lasten_in, ea=bruch(e.ea), k=bruch(e.k),
            k_phi=bruch(e.k_phi), f=bruch(e.f), m=bruch(e.m)))
    return system, meldungen


def _lager(a: AnalytischesLagerEintrag) -> Lager:
    """Ein Lager, je Richtung frei, fest oder eine Feder mit ihrem Vielfachen von k oder k_φ."""
    def halt(richtung: str) -> Halt:
        art = getattr(a, richtung)
        if art == Lagerhalt.FEST:
            return FEST
        if art == Lagerhalt.FEDER:
            return feder(bruch(getattr(a, f"k_{richtung}")))
        return FREI
    return Lager(a.kennung, a.knoten, x=halt("x"), z=halt("z"), phi=halt("phi"))


def _knotenlast(p: AnalytischeKnotenlastEintrag) -> Union[Knotenlast, Lagerverschiebung]:
    """
    Ein Moment, eine Kraft waagrecht nach rechts oder senkrecht nach unten --
    oder ein Lager, das sich so dreht oder verschiebt, wie im Balkensystem
    (:func:`opencivil.projekt.aufbau.balkensystem._knotenlast`).
    """
    wert = bruch(p.wert)
    if p.art.dreht:
        return Lagerverschiebung(p.knoten, phi=wert) if p.art.zwang else Knotenlast(p.knoten, M=wert)
    x, z = (wert * Fraction(r) for r in p.richtung.systemvektor)
    if p.art.zwang:
        return Lagerverschiebung(p.knoten, ux=x, uz=z)
    return Knotenlast(p.knoten, Fx=x, Fz=z)


def bauen(art: "Bauteilart", eintrag: BalkensystemAnalytischEintrag, aufbau: Aufbau) -> Bauteil:
    """
    Ein analytisches Balkensystem: sein Modell, angemeldet im Rechenwerk.
    Was ihm fehlt, steht in seinen Meldungen, und der Rest des Projekts
    rechnet.
    """
    system, meldungen = modell_von(eintrag)
    rechnung = AnalytischesSystem(name=eintrag.name, kennung=eintrag.kennung,
                                  praefix=f"{art.raum}.{eintrag.kennung}", system=system,
                                  meldungen=meldungen)
    rechnung.ins_rechenwerk(aufbau.werk)
    return Bauteil(eintrag, art, rechnung, weitere_ziele=rechnung.ziele())
