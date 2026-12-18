"""
opencivil/geotechnik/boden.py -- die Zahlen eines Bodens in der Rechnung eines Bauteils.

VERANTWORTUNG:
Grundbruch, Setzung und Pfahl rechnen mit den Zahlen ihres Bodens, eines
Materials des Projekts (:mod:`opencivil.material.boden`). Ein
:class:`Bodenwert` setzt eine Zahl des Bauteils gleich einem Kennwert des
Bodens, als eigene Zeile der Herleitung, deren Titel den Boden nennt -- wie
die Raumlast des Grundwassers (:mod:`opencivil.geotechnik.wasser`). Wer
einen Kennwert des Bodens ueberschreibt, rechnet so auch hier mit seiner
Zahl.

Die Zahl heisst im Bauteil wie bis 2026-12-18 ihr Feld -- ``phi_k``,
``M_E_2`` --, mit demselben Zeichen und derselben Beschreibung
(:class:`~opencivil.core.vorgaben.Feld`): die Rechnung dahinter liest sie
wie vorher, nur kommt sie nicht mehr aus dem Eintrag.
"""

from __future__ import annotations

from typing import Mapping

from opencivil.core.berechnung import Berechnung, Eingabebezug, Eingaben
from opencivil.core.einheiten import Groesse
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld
from opencivil.core.wert import Quelle, WertDef
from opencivil.material.basis import Baustoff


class Bodenwert(Berechnung):
    """
    Die Zahl ``feld`` des Bauteils mit dem Namensraum ``praefix``: der
    Kennwert ``kennwert`` des Bodens ``boden`` -- im Kasten ``kasten`` der
    Herleitung, wie zuvor die Vorgabe des Felds. Ohne ``kennwert`` der
    gleichnamige.
    """

    def __init__(self, feld: Feld, praefix: str, abschnitt: Abschnitt, kasten: str,
                 boden: Baustoff, kennwert: str = "") -> None:
        self.ausgabe = WertDef(id=f"{praefix}.{feld.kurz}", symbol=feld.zeichen,
                               einheit=feld.einheit, beschreibung=feld.beschreibung,
                               referenz=feld.referenz, stellen=feld.stellen)
        super().__init__(
            self.ausgabe.id, ausgaben=[self.ausgabe],
            bezuege=[Eingabebezug("wert", boden.id_von(kennwert or feld.kurz))],
            titel=T("{was}, «{boden}»", was=feld.beschreibung, boden=boden.name),
            abschnitt=abschnitt)
        self.kasten = kasten

    def rechne(self, e: Eingaben, p: Protokoll) -> Mapping[str, Groesse]:
        # Die Zahl unveraendert, nur in der Einheit des Felds dargestellt.
        groesse = Groesse.aus_si(e.g("wert").si, self.ausgabe.einheit)
        wert = self.ausgabe.belegen(groesse, Quelle.BERECHNET, herkunft=self.id)
        p.wert(wert, titel=self.titel, referenz=self.referenz, gruppe=self.kasten)
        return {self.ausgabe.id: groesse}
