"""
opencivil/projekt/mappe.py -- mehrere Projekte in einer Datei.

VERANTWORTUNG:
Die :class:`Mappe` haelt die Projekte, die zusammen gespeichert und geoeffnet
werden -- «Wohnhaus», «Halle». Gerechnet wird je Projekt, jedes fuer sich;
die Mappe prueft nur, was zwischen ihnen gilt: es gibt mindestens eines, und
jedes heisst anders. Am Namen erkennt man ein Projekt in der Oberflaeche, in
Meldungen und im Zwischenspeicher des Dienstes (:mod:`opencivil.web.speicher`).

MIT IHRER DATENFASSUNG:
Seit 2026-12-04 schreibt die Mappe die Nummer ihrer Form mit:
``{"datenfassung": 1, "projekte": [...]}`` (:mod:`.datenfassung`).
:meth:`Mappe.aus_dict` liest nur die Form von heute, das Gegenstueck zu
:meth:`Mappe.als_dict`; eine Datei, wie sie auch frueher gespeichert sein
mag, oeffnet :meth:`Mappe.oeffnen` -- und sagt, was dabei angepasst ist.
Eine Datei mit einem einzelnen Projekt, wie bis 2026-11-20 gespeichert,
wird so eine Mappe mit diesem einen.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Mapping, Tuple

from opencivil.core.sprache import T
from opencivil.projekt.aufbau import BAUTEILE
from opencivil.projekt.datenfassung import DATENFASSUNG, datenfassung_von, hochbringen
from opencivil.projekt.feldkatalog import dateiform
from opencivil.projekt.meldung import ProjektFehler, im_projekt, projekt_ort
from opencivil.projekt.projekt import Projekt

#: Woran ein Projekt in einer Datei zu erkennen ist -- mindestens eines davon
#: muss dastehen. Jedes Feld eines Projekts hat eine Vorgabe, ``{}`` liest
#: sich darum als leeres Projekt: wer beim Oeffnen eine falsche Datei
#: erwischte, bekaeme wortlos ein leeres und haette seine Arbeit verloren.
KENNFELDER = ("name", "materialien", *(art.liste for art in BAUTEILE))


def projekt_aus_datei(roh: Any) -> Projekt:
    """
    Ein Projekt, wie es in einer Datei steht: erkannt (:data:`KENNFELDER`),
    gelesen und geprueft -- durch denselben Leser wie alles andere
    (:mod:`opencivil.projekt.lesen`), nicht durch eine zweite Pruefung in
    JavaScript. Er liest nur die Form von heute: eine aeltere bringt vorher
    :meth:`Mappe.oeffnen` hoch, und eine fremde Datei nennt das erste Feld,
    das er nicht kennt.
    """
    if not isinstance(roh, Mapping):
        raise ProjektFehler(T("Die Beschreibung muss ein JSON-Objekt sein."))
    if not any(feld in roh for feld in KENNFELDER):
        raise ProjektFehler(T("Das sieht nicht nach einem Projekt aus – keines der Felder "
                              "{felder} ist vorhanden.", felder=", ".join(KENNFELDER)))
    projekt = Projekt.aus_dict(roh)
    projekt.pruefen()
    return projekt


@dataclass
class Mappe:
    """Die Projekte einer Datei, in der Reihenfolge, in der die Oberflaeche sie zeigt."""

    projekte: List[Projekt] = field(default_factory=list)

    # -- Pruefung -----------------------------------------------------------

    def pruefen(self) -> None:
        """Prueft jedes Projekt (:meth:`Projekt.pruefen`) und was zwischen ihnen gilt."""
        for i, projekt in enumerate(self.projekte):
            with im_projekt(projekt_ort({"name": projekt.name}, i)):
                projekt.pruefen()
        self._zwischen_pruefen()

    def _zwischen_pruefen(self) -> None:
        """
        Mindestens ein Projekt, und jedes mit eigenem Namen: an ihm waehlt man
        es aus. Ein leerer Name hiesse in der Oberflaeche ein leerer Knopf.
        """
        if not self.projekte:
            raise ProjektFehler(T("Darin steht kein Projekt – es braucht mindestens eines."))
        gesehen: Dict[str, int] = {}
        for i, projekt in enumerate(self.projekte):
            if not projekt.name.strip():
                raise ProjektFehler(T("ein Projekt braucht einen Namen."), wo=projekt_ort({}, i))
            if projekt.name in gesehen:
                raise ProjektFehler(
                    T("Das {erstes}. und das {i}. Projekt heissen beide "
                      "'{projekt.name}'. Jedes Projekt braucht seinen eigenen Namen.",
                      erstes=gesehen[projekt.name] + 1, i=i + 1, projekt=projekt))
            gesehen[projekt.name] = i

    # -- Datei --------------------------------------------------------------

    def als_dict(self) -> Dict[str, Any]:
        return {"datenfassung": DATENFASSUNG, "projekte": [p.als_dict() for p in self.projekte]}

    @staticmethod
    def form() -> Dict[str, Dict[str, Any]]:
        """
        Die Form einer gespeicherten Mappe von heute, Pfad fuer Pfad
        (:func:`~opencivil.projekt.feldkatalog.dateiform`) -- je Datenfassung
        eingefroren (:mod:`~opencivil.projekt.datenfassung`).
        """
        return {"datenfassung": {"art": "ganz"},
                "projekte": {"art": "liste", "von": {"art": "eintrag"}},
                **dateiform(Projekt, "projekte[].")}

    @classmethod
    def oeffnen(cls, roh: Any) -> Tuple["Mappe", List[str]]:
        """
        Eine Mappe aus einer Datei, aus welcher Datenfassung auch immer:
        hochgebracht (:func:`~opencivil.projekt.datenfassung.hochbringen`),
        gelesen und geprueft -- dazu die Saetze, was dabei angepasst ist,
        keine, wo die Datei schon in der Form von heute dasteht.
        """
        roh, angepasst = hochbringen(roh)
        return cls.aus_dict(roh), angepasst

    @classmethod
    def aus_dict(cls, roh: Any) -> "Mappe":
        """
        Eine Mappe in der Form von heute, gelesen und geprueft -- das
        Gegenstueck zu :meth:`als_dict`. Eine Datei einer aelteren
        Datenfassung oeffnet :meth:`oeffnen`.
        """
        if not isinstance(roh, Mapping):
            raise ProjektFehler(T("Die Beschreibung muss ein JSON-Objekt sein."))
        if datenfassung_von(roh) != DATENFASSUNG:
            raise ProjektFehler(T("Die Mappe hat nicht die Datenfassung {DATENFASSUNG} – eine "
                                  "Datei einer älteren öffnet Mappe.oeffnen.",
                                  DATENFASSUNG=DATENFASSUNG))
        for schluessel in roh:
            if schluessel not in ("datenfassung", "projekte"):
                raise ProjektFehler(T("Neben der Datenfassung und der Liste 'projekte' steht "
                                      "nichts, auch kein Feld '{schluessel}'.",
                                      schluessel=schluessel))
        if not isinstance(roh.get("projekte"), list):
            raise ProjektFehler(T("'projekte' muss eine Liste von Projekten sein."))
        projekte = []
        for i, eintrag in enumerate(roh["projekte"]):
            with im_projekt(projekt_ort(eintrag, i)):
                projekte.append(projekt_aus_datei(eintrag))
        mappe = cls(projekte)
        mappe._zwischen_pruefen()
        return mappe
