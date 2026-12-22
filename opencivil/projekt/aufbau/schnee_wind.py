"""
opencivil/projekt/aufbau/schnee_wind.py -- ein Gebäude mit Schnee und Wind wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.schnee_wind.SchneeWindEintrag` das
Gebäude im Rechenwerk mit seinen Lasten als Kennzahlen (:func:`bauen`). Ob
die Norm für seinen Ort gilt und seine Höhe zum Dach passt, prüft der Kern
(:meth:`~opencivil.einwirkungen.werk.Lastgebaeude.vorab`), mit den Zahlen
des Projekts schon beim Bauen; hält ihn etwas an, bleibt das Gebäude unfertig,
und der Rest rechnet weiter -- wie beim Erddruck
(:mod:`opencivil.projekt.aufbau.erddruck`).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from opencivil.core.sprache import ohne_punkt
from opencivil.einwirkungen.werk import VORGABEN, Lastgebaeude
from opencivil.projekt.felder import als_groesse
from opencivil.projekt.meldung import ProjektFehler, ort_von
from opencivil.projekt.schnee_wind import SchneeWindEintrag

from opencivil.projekt.aufbau.kern import Aufbau, Bauteil

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart


def bauen(art: "Bauteilart", eintrag: SchneeWindEintrag, aufbau: Aufbau) -> Bauteil:
    """Ein Gebäude und seine Lasten, als Kennzahlen angemeldet -- wenn es rechnet."""
    gebaeude = Lastgebaeude(
        name=eintrag.name, kennung=eintrag.kennung, praefix=f"{art.raum}.{eintrag.kennung}",
        zuschlag=eintrag.zuschlag, windlage=eintrag.windlage, dachform=eintrag.dachform,
        schneefang=eintrag.schneefang, hoehensprung=eintrag.hoehensprung, wind=eintrag.wind,
        staudruck=eintrag.staudruck, gelaende=eintrag.gelaende, undichtheit=eintrag.undichtheit,
        beiwerte=eintrag.beiwerte,
        vorgaben={f.kurz: als_groesse(eintrag, f.kurz) for g in VORGABEN for f in g.fuer(eintrag)})
    gebaeude.ins_rechenwerk(aufbau.werk)
    halt = next((m for m in gebaeude.vorab(aufbau.werk) if m.haelt_an), None)
    if halt is not None:
        raise ProjektFehler(ohne_punkt(halt.text), wo=ort_von(eintrag), falsch=halt.fehler)
    teil = Bauteil(eintrag, art, gebaeude)
    for rechnung in gebaeude.rechnungen:
        aufbau.kennzahlen_eintragen(teil, rechnung)
    return teil
