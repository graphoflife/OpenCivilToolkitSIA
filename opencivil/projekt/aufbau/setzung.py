"""
opencivil/projekt/aufbau/setzung.py -- eine Setzungsberechnung wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.setzung.SetzungEintrag` das Fundament
und sein Nachweis, die Setzung (:func:`bauen`).
"""

from __future__ import annotations

from functools import partial
from typing import TYPE_CHECKING

from opencivil.core.sprache import T
from opencivil.geotechnik.setzung import Schicht, Setzung, Setzungsfundament
from opencivil.projekt.felder import als_groesse
from opencivil.projekt.meldung import ort_unter, ort_von
from opencivil.projekt.setzung import SetzungEintrag

from opencivil.projekt.aufbau.kern import Aufbau, Bauteil, material_von

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart

#: Das Feld ihres Nachweises (:attr:`~opencivil.projekt.aufbau.Bauteilart.felder`).
FELDER = ("setzung",)


def bauen(art: "Bauteilart", eintrag: SetzungEintrag, aufbau: Aufbau) -> Bauteil:
    """
    Ein Fundament und seine Setzung, sobald es eine Schicht gibt. Ohne sie
    steht das Fundament allein da, wie ein Grundbruch ohne Kombination.
    Jede Zahl in der Einheit ihres Feldes
    (:func:`~opencivil.projekt.felder.als_groesse`); je Schicht ihr Boden,
    ein Material -- fehlt er einer, steht das am Ort der Schicht.
    """
    g = partial(als_groesse, eintrag)
    wo = ort_von(eintrag)
    schichten = [Schicht(name=s.name, d=als_groesse(s, "d"), boden=material_von(
        aufbau.baustoffe, s, "boden", ort_unter(wo, T("Schicht {nummer}", nummer=i)), T("Boden")))
                 for i, s in enumerate(eintrag.schichten, start=1)]
    fundament = Setzungsfundament(
        name=eintrag.name, form=eintrag.form, B=g("B"), L=g("L"), q_W=g("q_W"), q_E=g("q_E"),
        s_zul=g("s_zul"), dz=g("dz"), steifigkeit=eintrag.steifigkeit,
        schichten=schichten, praefix=f"{art.raum}.{eintrag.kennung}")
    fundament.ins_rechenwerk(aufbau.werk)
    teil = Bauteil(eintrag, art, fundament)
    if eintrag.schichten:
        aufbau.eintragen(teil, "setzung", eintrag.kennung, Setzung(fundament))
    else:
        aufbau.ohne_nachweis(teil, T("Setzung '{eintrag.name}'", eintrag=eintrag),
                             T("noch keine Schicht – unter «Schichten» eine anlegen"))
    return teil
