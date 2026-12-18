"""
opencivil/projekt/aufbau/grundbruch.py -- ein Fundament wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.grundbruch.GrundbruchEintrag` das
Fundament und seine beiden Nachweise, Grundbruch und Gleiten (:func:`bauen`).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from functools import partial

from opencivil.core.sprache import T
from opencivil.projekt.grundbruch import GrundbruchEintrag
from opencivil.projekt.felder import als_groesse
from opencivil.projekt.meldung import ort_von
from opencivil.geotechnik.fundament import Fundament, Kombination
from opencivil.geotechnik.gleiten import Gleiten
from opencivil.geotechnik.grundbruch import Grundbruch
from opencivil.geotechnik.kippen import Kippen

from opencivil.projekt.aufbau.kern import (
    Aufbau, Bauteil, material_von, ohne_kombination, schwerer_als_wasser, tragender_boden,
)

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart

#: Die Felder ihrer Nachweise, in der Folge der Herleitung
#: (:attr:`~opencivil.projekt.aufbau.Bauteilart.felder`).
FELDER = ("grundbruch", "gleiten", "kippen")


def bauen(art: "Bauteilart", eintrag: GrundbruchEintrag, aufbau: Aufbau) -> Bauteil:
    """
    Ein Fundament und seine drei Nachweise -- Grundbruch, Gleiten und
    Kippen --, sobald eine Kombination eingeschaltet ist. Ohne sie steht das
    Fundament allein da, wie eine Platte ohne Einwirkung. M_L nur am
    Rechteck: der Streifen hat keine Länge.

    Jede Zahl in der Einheit ihres Feldes (:func:`~opencivil.projekt.felder.als_groesse`)
    -- bis 2026-10-18 stand sie hier ein zweites Mal --, die Lasten am
    Streifen je Meter (:meth:`~opencivil.projekt.grundbruch.GrundbruchEintrag.last`).
    Der Boden muss mit seinem Verhalten tragen
    (:func:`~opencivil.projekt.aufbau.kern.tragender_boden`);
    das Wasser nur, wo es wirkt: drainiert, nicht undrainiert (am Feld
    ``wasser``) -- und dort muss der Boden gesaettigt schwerer sein als es.
    """
    g = partial(als_groesse, eintrag)
    wo = ort_von(eintrag)
    boden = material_von(aufbau.baustoffe, eintrag, "boden", wo, T("Boden"))
    tragender_boden(aufbau, boden, eintrag.verhalten, wo)
    wasser = material_von(aufbau.baustoffe, eintrag, "wasser", wo, T("Wasser"))
    if wasser is not None:
        schwerer_als_wasser(boden, wasser, aufbau, wo)
    fundament = Fundament(
        name=eintrag.name, verhalten=eintrag.verhalten, form=eintrag.form,
        abscheren=eintrag.abscheren, boden=boden,
        gamma_phi=g("gamma_phi"), gamma_c=g("gamma_c"), gamma_cu=g("gamma_cu"),
        wasser=wasser, q_Ed=g("q_Ed"), b=g("b"), L=g("L"),
        t1=g("t1"), t=g("t"), alpha=g("alpha"), beta=g("beta"),
        delta_faktor=g("delta_faktor"), gamma_R=g("gamma_R"),
        praefix=f"{art.raum}.{eintrag.kennung}")
    fundament.ins_rechenwerk(aufbau.werk)
    teil = Bauteil(eintrag, art, fundament)
    kombinationen = [Kombination(name=k.name, N_Ed=eintrag.last(k, "N_Ed"),
                                 T_Ed=eintrag.last(k, "T_Ed"), M_b=eintrag.last(k, "M_b"),
                                 M_L=None if eintrag.form.streifen else eintrag.last(k, "M_L"))
                     for k in eintrag.kombinationen if k.aktiv]
    if kombinationen:
        aufbau.eintragen(teil, "grundbruch", eintrag.kennung, Grundbruch(fundament, kombinationen))
        aufbau.eintragen(teil, "gleiten", eintrag.kennung, Gleiten(fundament, kombinationen))
        aufbau.eintragen(teil, "kippen", eintrag.kennung, Kippen(fundament, kombinationen))
    else:
        aufbau.ohne_nachweis(teil, T("Grundbruch '{eintrag.name}'", eintrag=eintrag),
                             ohne_kombination(eintrag.kombinationen))
    return teil
