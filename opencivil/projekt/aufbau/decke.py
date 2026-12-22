"""
opencivil/projekt/aufbau/decke.py -- eine Decke wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.decke.DeckeEintrag` das Modell der
Streifenmethode in SI (:func:`modell_von`) und das Bauteil im Rechenwerk
(:func:`bauen`). Hart scheitert nur ein Verweis auf einen Beton, den es im
Projekt nicht gibt -- wie im Balkensystem. Was der Decke selbst fehlt --
ein Knoten, eine Platte ohne Beton, ein Lastfall --, steht in ihren
Meldungen, und der Rest des Projekts rechnet. Die Regeln der Lastfaelle
teilt sie mit dem Balkensystem (:mod:`opencivil.projekt.aufbau.faelle`).
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Dict, List, Optional, Tuple

from opencivil.core.einheiten import KN_PRO_M2, Groesse
from opencivil.core.sprache import T
from opencivil.decke.modell import (
    Decke, Flaechenlast, Kombination, Last, Lastfall, Linienlager, Linienlast, Platte, Punktlast,
    Stuetze, Traeger, Zone,
)
from opencivil.decke.werk import Deckensystem
from opencivil.material.basis import Baustoff
from opencivil.projekt.decke import DeckeEintrag
from opencivil.stabwerk.system import Meldung

from opencivil.projekt.aufbau.aus_schnee_wind import Gebaeudelasten
from opencivil.projekt.aufbau.faelle import Faelle, faelle_von, ohne_lastfall
from opencivil.projekt.aufbau.kern import Aufbau, Bauteil, materialgrund
from opencivil.projekt.aufbau.zeichnung import verortet
from opencivil.projekt.materialfelder import stoffe_des_felds

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart


def modell_von(eintrag: DeckeEintrag, gebaeude: Optional[Gebaeudelasten] = None,
               faelle: Optional[Faelle] = None,
               ) -> Tuple[Decke, List[Meldung]]:
    """
    Die Decke der Beschreibung in SI -- E und Gewicht der Platten null, die
    kommen beim Rechnen von ihrem Beton. Ein Teil, das auf einen Knoten
    zeigt, den es nicht gibt, fehlt im Modell; die Meldung sagt es -- auch
    bei einem Schnitt, der sonst in keine Rechnung eingeht. Eine
    Last heisst im Modell nach ihrer Kennung, eine auf der ganzen Platte
    nach dieser; eine Last, deren Lastfall es nicht gibt, und ein Beiwert
    dafuer bleiben mit einem Hinweis weg.
    """
    teile, zeichnung = verortet(eintrag)
    gebaeude = gebaeude or Gebaeudelasten({}, {})
    faelle = faelle or faelle_von(eintrag, gebaeude.gebaeude)
    meldungen = faelle.meldungen + zeichnung
    platten = [Platte(p.kennung, ecken, p.si("h"), 0.0, 0.0, (p.si("richtung_1"), p.si("richtung_2")),
                      von_selbst=not p.richtungen_von_hand) for p, ecken in teile["platten"]]
    linienlager = [Linienlager(l.kennung, *ab, vertikal=l.vertikal, eingespannt=l.eingespannt)
                   for l, ab in teile["linienlager"]]
    stuetzen = [Stuetze(s.kennung, ort, s.si("b_x"), s.si("b_y"),
                        *((s.si("l_x"), s.si("l_y")) if s.bereich_von_hand else (None, None)))
                for s, (ort,) in teile["stuetzen"]]
    traeger = [Traeger(u.kennung, *ab, u.si("breite"), u.stufe, hoehe=u.si("h_T"))
               for u, ab in teile["traeger"]]
    zonen = [Zone(z.kennung, ecken, z.si("anteil")) for z, ecken in teile["zonen"]]
    # Je Last ``(Kennung, Lastfall, Last)`` -- die auf einer ganzen Platte heisst nach dieser.
    lasten: List[Tuple[str, str, Last]] = []
    bekannt = {lf.kennung for lf in eintrag.lastfaelle}
    for q, kennung, wo in [*((q, p.kennung, {"platte": p.kennung})
                             for p in eintrag.platten for q in p.lasten),
                           *((f, f.kennung, {"ecken": ecken})
                             for f, ecken in teile["flaechenlasten"])]:
        wert = q.si("wert")
        if q.aus_schnee_wind and q.lastfall in bekannt:
            g = gebaeude.nehmen(q.aus, kennung, q.lastfall)
            if g is None:
                continue
            wert = Groesse(g.wert, KN_PRO_M2).si
        lasten.append((kennung, q.lastfall, Flaechenlast(kennung, wert, **wo)))
    meldungen.extend(gebaeude.meldungen)
    lasten += [(l.kennung, l.lastfall, Linienlast(l.kennung, *ab, l.si("wert")))
               for l, ab in teile["linienlasten"]]
    lasten += [(e.kennung, e.lastfall,
                Punktlast(e.kennung, ort, e.si("wert"), e.si("l_x"), e.si("l_y")))
               for e, (ort,) in teile["punktlasten"]]
    je_fall: Dict[str, List[Last]] = {lf.kennung: [] for lf in eintrag.lastfaelle}
    for kennung, lastfall, last in lasten:
        if lastfall in je_fall:
            je_fall[lastfall].append(last)
        else:
            meldungen.append(ohne_lastfall(kennung))
    decke = Decke(platten=platten, linienlager=linienlager, stuetzen=stuetzen,
                  traeger=traeger, zonen=zonen,
                  lastfaelle=[Lastfall(lf.name, je_fall[lf.kennung], lf.eigengewicht)
                              for lf in eintrag.lastfaelle],
                  kombinationen=[Kombination(name, je_fall) for name, je_fall in faelle.faktoren],
                  streifenbreite=eintrag.si("streifenbreite"), aufteilung=eintrag.aufteilung,
                  anteil=eintrag.si("anteil"), bandbreite=eintrag.si("bandbreite"),
                  verfahren=eintrag.verfahren, netzweite=eintrag.si("netzweite"))
    return decke, meldungen


def _betone(eintrag: DeckeEintrag, aufbau: Aufbau) -> Tuple[Dict[str, Baustoff], List[Meldung]]:
    """
    Je Platte ihr Beton -- und eine Meldung an jeder Platte, deren Wahl nicht
    stimmt, nach derselben Regel wie bei jedem Bauteil (:func:`materialgrund`).
    Bis 2026-11-19 hielt ein geloeschter Beton die ganze Decke an, ohne zu
    sagen, an welcher Platte -- und das Zeichenfenster zeigte nichts mehr.
    """
    betone: Dict[str, Baustoff] = {}
    meldungen: List[Meldung] = []
    for p in eintrag.platten:
        stoff = aufbau.baustoffe.get(p.beton)
        grund = materialgrund(p.beton, None if stoff is None else (stoff.art.value, stoff.name),
                              stoffe_des_felds(type(p), "beton"))
        if grund:
            meldungen.append(Meldung(T("Platte {p.kennung}: Beton: {grund.text}.", p=p,
                                       grund=grund), (p.kennung,),
                                     fehler=grund.falsch, unfertig=not grund.falsch))
        else:
            betone[p.kennung] = stoff
    return betone, meldungen


def bauen(art: "Bauteilart", eintrag: DeckeEintrag, aufbau: Aufbau) -> Bauteil:
    """Eine Decke: ihr Modell, ihre Betone, angemeldet im Rechenwerk."""
    gebaeude = Gebaeudelasten.von(aufbau)
    faelle = faelle_von(eintrag, gebaeude.gebaeude)
    decke, meldungen = modell_von(eintrag, gebaeude, faelle)
    betone, ohne = _betone(eintrag, aufbau)
    system = Deckensystem(name=eintrag.name, kennung=eintrag.kennung,
                          praefix=f"{art.raum}.{eintrag.kennung}", decke=decke, betone=betone,
                          meldungen=meldungen + ohne, aus_schnee_wind=gebaeude.genommen,
                          gebildet=faelle.gebildet)
    system.ins_rechenwerk(aufbau.werk)
    return Bauteil(eintrag, art, system, weitere_ziele=system.ziele())
