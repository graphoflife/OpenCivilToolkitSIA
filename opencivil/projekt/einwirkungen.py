"""
opencivil/projekt/einwirkungen.py -- Lastfälle mit ihrer Einwirkung, und Kombinationen, die sich daraus bilden.

VERANTWORTUNG:
Was die beiden Balkensysteme, die Decke und die Wand an ihren Fällen mehr
haben als das Balkensystem analytisch (:mod:`opencivil.projekt.faelle`): ein
Lastfall sagt, welche Einwirkung er ist (:class:`EinwirkungsfallEintrag`),
eine Kombination, wofür sie gilt (:class:`ArtkombinationEintrag`), und der
Schalter ``automatisch``, ob sich dazu alle Kombinationen nach SIA 260 selbst
bilden (:mod:`opencivil.einwirkungen.kombinationen`). Die von Hand bleiben
daneben und zählen gleich (Benutzer, 2026-12-22). Gebildet werden sie beim
Bauen (:mod:`opencivil.projekt.aufbau.faelle`); gespeichert sind sie nie.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Mapping

from opencivil.core.einheiten import M
from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.einwirkungen.kombinationen import (
    GAMMA_G_SUP, GAMMA_Q, PSI_TEMPERATUR, PSI_WIND, Einwirkung, Einwirkungsfall, Grenzzustand,
    kennung, psi_schnee,
)
from opencivil.einwirkungen.nutzlast import Kategorie
from opencivil.projekt.faelle import LastfallEintrag, LastkombinationEintrag, MitFaellen
from opencivil.projekt.felder import bereich


@dataclass
class EinwirkungsfallEintrag(LastfallEintrag):
    """Ein Lastfall und welche Einwirkung er ist. Das Eigengewicht ist ständig, was hier auch steht."""

    einwirkung: Einwirkung = Einwirkung.OFFEN
    kategorie: Kategorie = Kategorie.A
    """Nur bei einer Nutzlast."""

    h_0: float = bereich(500.0, heisst=T("Bezugshöhe h₀"), einheit=M, ueber=0.0)
    """
    Nur beim Schnee, und nur, solange keine seiner Lasten aus einem Gebäude
    der App «Schnee und Wind» kommt: sonst gilt dessen Höhe.
    """

    gamma: float = bereich(GAMMA_Q, heisst="γ_Q", ab=0.0)
    psi_0: float = bereich(0.7, heisst="ψ_0", ab=0.0, bis=1.0)
    psi_1: float = bereich(0.7, heisst="ψ_1", ab=0.0, bis=1.0)
    psi_2: float = bereich(0.7, heisst="ψ_2", ab=0.0, bis=1.0)
    """
    Nur bei eigenen Beiwerten. Vorgegeben sind die ψ von Erd- und Wasserdruck
    (SIA 260:2013, Tabelle 2).
    """

    @property
    def wirkt(self) -> Einwirkung:
        """Welche Einwirkung er ist."""
        return Einwirkung.STAENDIG if self.eigengewicht else self.einwirkung


@dataclass
class ArtkombinationEintrag(LastkombinationEintrag):
    """Eine Kombination von Hand, und wofür sie gilt."""

    art: Grenzzustand = Grenzzustand.TRAGSICHERHEIT


class MitEinwirkungen(MitFaellen):
    """Der Baukasten dazu -- für ein Bauteil mit dem Schalter ``automatisch``."""

    LASTFALL = EinwirkungsfallEintrag
    KOMBINATION = ArtkombinationEintrag

    AUTOMATISCH: Mapping[Grenzzustand, Wahl] = {a: a for a in Grenzzustand}
    """Welche Kombinationen sich bilden, und welche ``art`` sie an diesem Bauteil haben."""

    automatisch: bool
    lastfaelle: List[EinwirkungsfallEintrag]

    def _standardlastfaelle(self, sprache: str) -> List[EinwirkungsfallEintrag]:
        g, auflast, nutzlast = super()._standardlastfaelle(sprache)
        g.einwirkung = auflast.einwirkung = Einwirkung.STAENDIG
        nutzlast.einwirkung = Einwirkung.NUTZLAST
        return [g, auflast, nutzlast]

    def automatische_faelle(self, sprache: str = "de") -> Dict[Grenzzustand, str]:
        """
        Die Fälle eines Bauteils, wie der Benutzer es angelegt bekommt:
        Eigengewicht, Auflast und Nutzlast, und die Kombinationen bilden sich
        selbst (Benutzer, 2026-12-22). Zurück kommt je Grenzzustand die
        Kennung der Kombination mit der Nutzlast, ungünstig -- für seine
        ersten Diagramme.
        """
        *_, nutzlast = self._standardlastfaelle(sprache)
        self.automatisch = True
        return {art: kennung(art, GAMMA_G_SUP if art is Grenzzustand.TRAGSICHERHEIT else 1.0,
                             *(((), (nutzlast,)) if art is Grenzzustand.QUASISTAENDIG
                               else ((nutzlast,), ()))) for art in self.AUTOMATISCH}

    def einwirkungsfaelle(self, hoehen: Mapping[str, tuple]) -> List[Einwirkungsfall]:
        """
        Die Lastfälle mit ihren Beiwerten -- ohne die, deren Einwirkung noch
        offen ist. ``hoehen``: je Lastfall Schnee, dessen Lasten aus einem
        Gebäude kommen, dessen Name und Bezugshöhe in m.
        """
        return [_fall(lf, hoehen.get(lf.kennung)) for lf in self.lastfaelle
                if lf.wirkt is not Einwirkung.OFFEN]


def _fall(lf: EinwirkungsfallEintrag, hoehe: Any) -> Einwirkungsfall:
    """Ein Lastfall mit den Beiwerten seiner Einwirkung."""
    art = lf.wirkt
    felder: Dict[str, Any] = {}
    if art is Einwirkung.NUTZLAST:
        felder = {"psi": lf.kategorie.psi, "gruppe": f"{art.value} {lf.kategorie.value}",
                  "herkunft": lf.kategorie.beschriftung}
    elif art is Einwirkung.SCHNEE:
        name, h_0 = hoehe or ("", lf.h_0)
        felder = {"psi": psi_schnee(h_0), "gruppe": art.value, "gebaeude": name,
                  "herkunft": T("h₀ = {h_0:g} m aus «{name}»", h_0=h_0, name=name) if hoehe
                  else T("h₀ = {h_0:g} m", h_0=h_0)}
    elif art is Einwirkung.WIND:
        felder = {"psi": PSI_WIND, "gruppe": art.value}
    elif art is Einwirkung.TEMPERATUR:
        felder = {"psi": PSI_TEMPERATUR, "gruppe": art.value}
    elif art is Einwirkung.EIGEN:
        felder = {"psi": (lf.psi_0, lf.psi_1, lf.psi_2), "gamma": lf.gamma}
    return Einwirkungsfall(lf.kennung, lf.name, art, **felder)
