"""
opencivil/projekt/faelle.py -- Lastfaelle und Kombinationen eines Bauteils.

VERANTWORTUNG:
Was Balkensystem, Decke und Wand an Faellen gleich fuehren: der Lastfall --
eine Kennung, auf die die Lasten zeigen, ein Name, und ob er das
Eigengewicht bekommt -- und die Kombination mit je Lastfall einem Beiwert.
Dazu der Baukasten, mit dem ein Bauteil seine Faelle anlegt und loescht
(:class:`MitFaellen`) -- in Python wie mit «+» und × der Seite --, samt den
Faellen, die ein frisches Bauteil mitbringt, und wo seine Lasten stehen
(``LASTEN``). Geprueft werden sie beim Bauen
(:mod:`opencivil.projekt.aufbau.faelle`).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Tuple

from opencivil.core.sprache import T
from opencivil.projekt.eintraege import Beschreibung, angehaengt
from opencivil.projekt.lesen import lesen
from opencivil.projekt.meldung import ProjektFehler, gebauter_ort, ort_von
from opencivil.projekt.namen import kopie_name, naechster_name
from opencivil.projekt.netz import neue_kennung


def kennung_von(eintrag: Any) -> str:
    """Die Kennung eines Eintrags -- oder die Kennung selbst."""
    return eintrag if isinstance(eintrag, str) else eintrag.kennung


@dataclass
class LastfallEintrag(Beschreibung):
    """Ein Lastfall: eine Kennung, auf die die Lasten zeigen, und ein Name."""

    IM_ORT = T("Lastfall")

    kennung: str = ""
    name: str = ""
    eigengewicht: bool = False
    """
    Ob der Lastfall das Eigengewicht bekommt -- von selbst, aus Dichte und
    Querschnitt (Benutzer, 2026-10-23). Ein Bauteil hat einen davon.
    """


@dataclass
class LastkombinationEintrag(Beschreibung):
    """Eine Kombination: je Lastfall (Kennung) ein Beiwert, von Hand."""

    IM_ORT = T("Kombination")

    kennung: str = ""
    name: str = ""
    faktoren: Dict[str, float] = field(default_factory=dict)


class MitFaellen:
    """Der Baukasten der Faelle -- fuer ein Bauteil mit ``lastfaelle`` und ``kombinationen``."""

    LASTFALL: type = LastfallEintrag
    KOMBINATION: type = LastkombinationEintrag
    """
    Die Klassen seiner Faelle -- mit Einwirkung und Art, wo sich die
    Kombinationen selbst bilden (:mod:`opencivil.projekt.einwirkungen`).
    """

    LASTEN: Tuple[str, ...]
    """
    Wo seine Lasten stehen, je ein Pfad: eine Liste des Bauteils oder, mit
    Punkt, je Eintrag einer Liste dessen Liste -- «platten.lasten». Danach
    zaehlt auch die Seite die Lasten je Lastfall (Katalog, ``lastorte``);
    bis 2026-12-11 zaehlte jede App selbst, und jede Klasse hatte ihr
    eigenes :meth:`alle_lasten`.
    """

    lastfaelle: List[LastfallEintrag]
    kombinationen: List[LastkombinationEintrag]

    def lastfall(self, name: str, *, eigengewicht: bool = False, **felder: Any) -> LastfallEintrag:
        """Ein Lastfall; was die Klasse sonst hat, als Stichwort: ``einwirkung="schnee"``."""
        return self._fall_mit("lastfaelle", felder, self.LASTFALL(
            kennung=neue_kennung(self, "LF", (lf.kennung for lf in self.lastfaelle)),
            name=name, eigengewicht=eigengewicht))

    def kombination(self, name: str, *faktoren: Tuple[Any, float],
                    **felder: Any) -> LastkombinationEintrag:
        """
        Eine Kombination -- je Lastfall (Eintrag oder Kennung) ein Beiwert:
        ``(g, 1.35), (w, 1.5)``; was die Klasse sonst hat, als Stichwort.
        """
        return self._fall_mit("kombinationen", felder, self.KOMBINATION(
            kennung=neue_kennung(self, "LK", (k.kennung for k in self.kombinationen)),
            name=name, faktoren={kennung_von(lf): float(beiwert) for lf, beiwert in faktoren}))

    def _fall_mit(self, liste: str, felder: Dict[str, Any], fall: Any) -> Any:
        """``fall`` am Ende der Liste ``liste``, mit den Feldern ``felder`` dazu -- gelesen wie aus der Datei."""
        neben = getattr(self, liste)
        return angehaengt(neben, lesen(type(fall), felder, gebauter_ort(fall, "", liste, len(neben)), fall))

    def alle_lasten(self) -> List[Any]:
        """Jede Last des Bauteils, gleich wo sie steht -- jede zeigt mit ``lastfall`` auf ihren."""
        lasten = []
        for pfad in self.LASTEN:
            teile = [self]
            for name in pfad.split("."):
                teile = [x for t in teile for x in getattr(t, name)]
            lasten.extend(teile)
        return lasten

    def lastfall_anlegen(self, sprache: str = "de") -> LastfallEintrag:
        """«+ Lastfall»: ohne Last, mit dem ersten freien Namen in ``sprache``: «Lastfall 4»."""
        return self.lastfall(naechster_name(T("Lastfall"), (lf.name for lf in self.lastfaelle),
                                            sprache=sprache))

    def kombination_anlegen(self, sprache: str = "de") -> LastkombinationEintrag:
        """
        «+ Kombination»: «Kombination 2» in ``sprache``, jeder Lastfall mit
        1.0 -- was die Klasse sonst hat, nach ihrer Vorgabe: die Kombination
        einer Wand gilt der Tragsicherheit.
        """
        name = naechster_name(T("Kombination"), (k.name for k in self.kombinationen),
                              sprache=sprache)
        return self.kombination(name, *((lf, 1.0) for lf in self.lastfaelle))

    def kombination_uebernehmen(self, name: str, faktoren: Dict[str, float], sprache: str = "de",
                                **felder: Any) -> LastkombinationEintrag:
        """
        ⧉ an einer Kombination, die sich selbst bildete: dieselbe von Hand,
        zum Ändern -- «GZT: Nutzlast (Kopie)», in ``sprache``.
        """
        return self.kombination(kopie_name(name, (k.name for k in self.kombinationen), sprache),
                                *faktoren.items(), **felder)

    def fall_loeschen(self, kennung: str) -> Any:
        """
        × an einem Lastfall oder einer Kombination; gibt ihn zurueck. Ein
        Lastfall geht nicht, solange eine Last zu ihm gehoert, und der mit dem
        Eigengewicht nie: das kommt von selbst, umbenennen laesst er sich
        (Benutzer, 2026-10-23). Mit dem Lastfall gehen seine Beiwerte in den
        Kombinationen. Bis 2026-12-11 stand das in der Seite.
        """
        for i, lastfall in enumerate(self.lastfaelle):
            if lastfall.kennung == kennung:
                wo = gebauter_ort(lastfall, ort_von(self), "lastfaelle", i)
                self._loeschen_pruefen(lastfall, wo)
                for k in self.kombinationen:
                    k.faktoren.pop(kennung, None)
                return self.lastfaelle.pop(i)
        for i, kombination in enumerate(self.kombinationen):
            if kombination.kennung == kennung:
                return self.kombinationen.pop(i)
        raise ProjektFehler(T("einen Lastfall oder eine Kombination '{kennung}' gibt es nicht.",
                              kennung=kennung),
                            wo=ort_von(self))

    def _loeschen_pruefen(self, lastfall: LastfallEintrag, wo: str) -> None:
        """Ein Fehler, wenn der Lastfall bleibt -- mit dem Grund, an seinem Ort ``wo``."""
        if lastfall.eigengewicht:
            raise ProjektFehler(T("das Eigengewicht kommt von selbst und lässt sich umbenennen, "
                                  "nicht löschen."), wo=wo)
        n = sum(last.lastfall == lastfall.kennung for last in self.alle_lasten())
        if n:
            raise ProjektFehler(T("hat noch {n} {n:Last|Lasten} – zuerst diese löschen.", n=n),
                                wo=wo)

    def _standardlastfaelle(self, sprache: str) -> List[LastfallEintrag]:
        """Eigengewicht, Auflast und Nutzlast -- die beiden ohne Last."""
        return [self.lastfall(T("Eigengewicht").auf(sprache), eigengewicht=True),
                self.lastfall(T("Auflast").auf(sprache)), self.lastfall(T("Nutzlast").auf(sprache))]

    def standardfaelle(self, sprache: str = "de") -> LastkombinationEintrag:
        """
        Die Faelle eines Bauteils mit Kombinationen von Hand (Benutzer, 2026-10-23): Eigengewicht
        -- es kommt von selbst --, Auflast und Nutzlast, die beiden ohne Last,
        und die Kombination GZT mit 1.35, 1.35 und 1.5. Dazu «GZT günstig»
        fuer die Stellen, an denen die staendigen Lasten entlasten -- etwa am
        Kragarm oder gegen Abheben --: beide mit 0.80, ohne Nutzlast
        (Benutzer, 2026-11-27). Die Beiwerte sind die des Typs 2 nach
        SIA 260:2013, 4.4.3.4, Tabelle 1; nach ihrer Fussnote 1 nimmt die
        ganze staendige Last den einen oder den anderen. Zurueck kommt die
        GZT. Sie heissen in ``sprache``.
        """
        g, auflast, nutzlast = self._standardlastfaelle(sprache)
        gzt = self.kombination(T("GZT").auf(sprache), (g, 1.35), (auflast, 1.35), (nutzlast, 1.5))
        self.kombination(T("GZT günstig").auf(sprache), (g, 0.80), (auflast, 0.80))
        return gzt

    def gebrauchskombination(self, sprache: str = "de") -> LastkombinationEintrag:
        """
        Die Kombination GZG von Hand, in ``sprache``: jeder
        Lastfall mit 1.0 (Benutzer, 2026-10-23).
        """
        return self.kombination(T("GZG").auf(sprache), *((lf, 1.0) for lf in self.lastfaelle))
