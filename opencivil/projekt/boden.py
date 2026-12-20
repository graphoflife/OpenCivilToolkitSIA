"""
opencivil/projekt/boden.py -- welcher Boden traegt und wie, wie die Oberflaeche es beschreibt.

VERANTWORTUNG:
Der Boden eines Eintrags oder einer Schicht als Felder (:class:`Bodenwahl`):
der Boden selbst, ein Material des Projekts (:mod:`opencivil.material.boden`),
und das Verhalten, mit dem er traegt -- geerbt vom Boden unter einem
Fundament, von der Schicht eines Pfahls und vom Boden einer Boeschung. Die
Schicht einer Setzung waehlt nur den Boden: sie traegt nicht, sie
drueckt sich zusammen. Dazu «+ Schicht» der Setzung, des Pfahls und des
Erddrucks (:class:`MitSchichten`).

Bis 2026-12-11 standen die Zahlen der Festigkeit dreimal da, mit drei
Beschriftungen; bis 2026-12-18 hier einmal, als Felder jedes Eintrags --
seither traegt sie der Boden, und hier bleibt die Wahl.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, ClassVar, Iterable, List

from opencivil.core.sprache import T
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt.eintraege import Beschreibung, angehaengt
from opencivil.projekt.lesen import lesen
from opencivil.projekt.materialfelder import materialfeld
from opencivil.projekt.namen import erster_name, naechster_name


@dataclass(kw_only=True)
class Bodenwahl(Beschreibung):
    """
    Der Boden und womit er traegt (:class:`~opencivil.geotechnik.verhalten.Verhalten`):
    drainiert mit φ'_k und c'_k, undrainiert mit s_u,k -- die Zahlen stehen
    am Boden. Was einem Boden fehlt, damit er so traegt, sagt
    :func:`~opencivil.geotechnik.verhalten.fehlende_festigkeit`. Nur mit
    Namen anzugeben: sonst kaemen die Felder denen der Erben in die Quere.
    """

    boden: str = materialfeld("boden")
    """Die Kennung des Bodens, eines Materials -- bis 2026-12-18 standen hier seine Zahlen."""

    verhalten: Verhalten = Verhalten.DRAINIERT


class MitSchichten:
    """
    Ein Eintrag mit Schichten, die je einen Boden waehlen -- Setzung, Pfahl
    und Erddruck: ``schichten`` ist ihre Liste, :attr:`SCHICHT` die Klasse
    einer Schicht.
    """

    SCHICHT: ClassVar[type]
    schichten: List[Any]

    @classmethod
    def neu(cls, kennung: str = "", name: str = "", *, sprache: str = "de") -> Any:
        """Ein frischer Eintrag, wie die Oberflaeche ihn anlegt: mit einer Schicht."""
        return cls(kennung=kennung, name=name,
                   schichten=[cls.SCHICHT(name=erster_name(T("Schicht"), sprache))])

    def schicht(self, name: str, **felder: Any) -> Any:
        """
        Eine Schicht unten anfügen -- den Boden als Kennung eines Materials,
        ``boden="bo1"``, die übrigen Felder wie :attr:`SCHICHT`, ein Wort wie
        in der Datei: ``verhalten="undrainiert"``.
        """
        return angehaengt(self.schichten, lesen(self.SCHICHT, {"name": name, **felder},
                                                T("Schicht '{name}'", name=name)))

    def schicht_anlegen(self, materialien: Iterable[Any] = (), sprache: str = "de") -> Any:
        """
        «+ Schicht»: unten angefuegt, mit dem ersten freien Namen in
        ``sprache`` -- «Schicht 2» -- und dem ersten Boden aus ``materialien``
        (:meth:`~opencivil.projekt.eintraege.Beschreibung.frisch`). Bis
        2026-12-18 legte die Seite sie selbst an, aus der Vorlage des
        Katalogs: ohne Boden.
        """
        schicht = self.SCHICHT.frisch(materialien, sprache)
        schicht.name = naechster_name(T("Schicht"), (s.name for s in self.schichten),
                                      sprache=sprache)
        self.schichten.append(schicht)
        return schicht
