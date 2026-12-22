"""
opencivil/projekt/aufbau/aus_schnee_wind.py -- die Lasten eines Bauteils aus Schnee, Wind und Nutzung.

VERANTWORTUNG:
Was eine Last aus einem Gebäude der App «Schnee und Wind» nimmt
(:class:`~opencivil.projekt.aus_schnee_wind.AusSchneeWindEintrag`), wird
hier zu einer Flächenlast (:meth:`Gebaeudelasten.nehmen`). Die Gebäude sind
vor den Balkensystemen und Decken gebaut (:data:`~opencivil.projekt.aufbau.
BAUTEILE`), und ihre Befunde stehen fest, bevor das Rechenwerk läuft
(:meth:`~opencivil.einwirkungen.werk.Lastgebaeude.vorab`).

OHNE LAST:
Ist noch kein Gebäude gewählt, gibt es das gewählte nicht mehr, rechnet es
nicht oder hat es die gewählte Last nicht, sagt es eine graue Meldung an der
Last, und das Bauteil rechnet nicht: ohne die Last wären seine Ergebnisse zu
klein.
"""

from __future__ import annotations

import math
from typing import Any, List, Mapping, NamedTuple, Optional, Union

from opencivil.core.sprache import T
from opencivil.einwirkungen.lastwahl import (
    Flaechenlast, GenommeneLast, Lastquelle, Querachse, gegen_die_flaeche, nutzlast,
    schneelast, windlast,
)
from opencivil.einwirkungen.werk import Lastgebaeude
from opencivil.projekt.aus_schnee_wind import AusSchneeWindEintrag
from opencivil.projekt.meldung import gemeldet
from opencivil.stabwerk.art import EBENE, RAUM
from opencivil.stabwerk.raum import TOLERANZ
from opencivil.stabwerk.system import Meldung

from opencivil.projekt.aufbau.kern import Aufbau


class Vektorpunkt(NamedTuple):
    """Ein Punkt im System, wie die Achsen eines Stabs ihn nehmen -- in der Ebene mit y = 0."""

    x: float = 0.0
    y: float = 0.0
    z: float = 0.0


class Gebaeudelasten:
    """Löst die Lasten eines Bauteils auf und merkt sich, was es nahm und was fehlt."""

    def __init__(self, gebaeude: Mapping[str, Lastgebaeude], unfertige: Mapping[str, Any]) -> None:
        self.gebaeude, self.unfertige = gebaeude, unfertige
        self.genommen: List[GenommeneLast] = []
        self.meldungen: List[Meldung] = []

    @classmethod
    def von(cls, aufbau: Aufbau) -> "Gebaeudelasten":
        """Aus den Gebäuden, die ``aufbau`` schon gebaut hat."""
        return cls(aufbau.objekte("schnee_wind"), aufbau.unfertige)

    def am_stab(self, system: Any, linie: Any, last: Any) -> Optional[GenommeneLast]:
        """
        Die Last ``last`` auf der Linie ``linie`` eines Balkensystems: Schnee
        und Nutzlast lotrecht je m Grundriss, Wind quer zum Stab
        (:func:`~opencivil.einwirkungen.lastwahl.gegen_die_flaeche`).
        """
        aus, richtungen = last.aus, type(last.richtung)
        stab = {"breite": aus.breite}
        if aus.quelle is not Lastquelle.WIND:
            stab.update(richtung=richtungen.SENKRECHT, projiziert=True)
        else:
            a, b = (Vektorpunkt(**dict(zip(system.ACHSEN, ende))) for ende in system.enden(linie))
            if math.dist(a, b) <= TOLERANZ:
                return None   # Ein Stab ohne Länge: das meldet der Rechenkern.
            im_raum = len(system.ACHSEN) == 3
            _, (_, y, z) = (RAUM.achsen(a, b, math.radians(linie.drehung)) if im_raum
                            else EBENE.achsen(a, b, 0.0))
            # Aus der Ebene heraus wirkt nichts: dort ist quer immer z.
            quer = {"y": y, "z": z} if im_raum else {"z": z}
            if im_raum and aus.quer is not Querachse.SELBST:
                quer = {aus.quer.value: quer[aus.quer.value]}
            achse, vorzeichen = gegen_die_flaeche(aus.flaeche, quer, im_raum)
            stab.update(richtung=next(r for r in richtungen if r.stabachse == achse),
                        vorzeichen=-vorzeichen if aus.umgekehrt else vorzeichen)
        return self.nehmen(aus, last.kennung or linie.kennung, last.lastfall, **stab)

    def nehmen(self, aus: AusSchneeWindEintrag, kennung: str, lastfall: str,
               **stab: Any) -> Optional[GenommeneLast]:
        """
        Die Last ``kennung`` -- ``None``, wo es sie nicht gibt; dann steht in
        :attr:`meldungen`, warum. ``stab``: Einflussbreite, Vorzeichen und
        Richtung einer Linienlast.
        """
        last = self._flaechenlast(aus)
        if not isinstance(last, Flaechenlast):
            self.meldungen.append(Meldung(gemeldet(kennung, last), (kennung,), fehler=False,
                                          unfertig=True))
            return None
        self.genommen.append(GenommeneLast(kennung, lastfall, self.gebaeude[aus.gebaeude].name
                                           if aus.quelle.aus_gebaeude else "", last, **stab))
        return self.genommen[-1]

    def _flaechenlast(self, aus: AusSchneeWindEintrag) -> Union[Flaechenlast, str]:
        if aus.quelle is Lastquelle.NUTZLAST:
            return nutzlast(aus.nutzung)
        if not aus.gebaeude:
            return T("Noch kein Gebäude aus «Schnee und Wind» gewählt.")
        gebaeude = self.gebaeude.get(aus.gebaeude)
        if gebaeude is None:
            unfertig = self.unfertige.get(aus.gebaeude)
            if unfertig is None:
                return T("Das gewählte Gebäude gibt es nicht mehr – ein anderes wählen.")
            return T("Das Gebäude «{name}» rechnet nicht – warum, steht bei ihm.",
                     name=unfertig.name)
        if aus.quelle is Lastquelle.SCHNEE:
            return schneelast(gebaeude.name, gebaeude.schnee, aus.lastbild, aus.seite)
        return windlast(gebaeude.name, gebaeude.windlast, aus.phi, aus.flaeche, aus.druck)
