"""
opencivil/projekt/aufbau/erddruck.py -- der Erddruck auf eine Wand wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.erddruck.ErddruckEintrag` die Wand im
Rechenwerk mit ihren Kennzahlen, den Bemessungswerten je Meter
(:func:`bauen`). Je Schicht ihr Boden, ein Material -- fehlt er einer,
steht das am Ort der Schicht --, mit Grundwasser seine Flüssigkeit.

Ob der Boden mit seinem Verhalten trägt, ob er gesättigt schwerer ist als
das Wasser, ob die Schichten bis zum Fuss reichen und ob es nach Coulomb
einen Keil gibt, prüft die Wand selbst
(:func:`~opencivil.erddruck.wand.pruefen`), mit den Zahlen des Projekts
schon beim Bauen (:meth:`~opencivil.erddruck.werk.Erddruckwand.vorab`).
Hält sie eine Meldung an, bleibt die Wand unfertig, grau, wo etwas fehlt,
rot, wo es sich widerspricht -- wie die Meldung --, und der Rest rechnet
weiter. Bis 2026-12-18 hielten Grundbruch und Pfahl einen Boden, der nicht
trägt, je mit einer eigenen Regel an
(:func:`~opencivil.projekt.aufbau.kern.tragender_boden`); hier steht sie
einmal, im Kern der Wand.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from opencivil.core.sprache import T, ohne_punkt
from opencivil.erddruck.werk import VORGABEN, Bodenschicht, Erddruckwand
from opencivil.projekt.erddruck import ErddruckEintrag
from opencivil.projekt.felder import als_groesse
from opencivil.projekt.meldung import ProjektFehler, ort_unter, ort_von

from opencivil.projekt.aufbau.kern import Aufbau, Bauteil, material_von

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart


def bauen(art: "Bauteilart", eintrag: ErddruckEintrag, aufbau: Aufbau) -> Bauteil:
    """
    Eine Wand mit dem Boden dahinter und ihre Rechnung, als Kennzahlen
    angemeldet (:meth:`~opencivil.projekt.aufbau.kern.Aufbau.kennzahlen_eintragen`)
    -- wenn sie rechnet, sonst hält die erste Meldung sie an, die das tut.
    Jede Zahl in der Einheit ihres Feldes
    (:func:`~opencivil.projekt.felder.als_groesse`).
    """
    wo = ort_von(eintrag)
    schichten = [Bodenschicht(
        name=s.name, d=als_groesse(s, "d"), verhalten=s.verhalten,
        boden=material_von(aufbau.baustoffe, s, "boden",
                           ort_unter(wo, T("Schicht {nummer}", nummer=i)), T("Boden")))
        for i, s in enumerate(eintrag.schichten, start=1)]
    wand = Erddruckwand(
        name=eintrag.name, kennung=eintrag.kennung, praefix=f"{art.raum}.{eintrag.kennung}",
        art=eintrag.art, wandreibung=eintrag.wandreibung, zugzone=eintrag.zugzone,
        grundwasser=eintrag.grundwasser, schichten=schichten,
        wasser=material_von(aufbau.baustoffe, eintrag, "wasser", wo, T("Wasser")),
        vorgaben={f.kurz: als_groesse(eintrag, f.kurz) for g in VORGABEN for f in g.fuer(eintrag)})
    wand.ins_rechenwerk(aufbau.werk)
    halt = next((m for m in wand.vorab(aufbau.werk).meldungen if m.haelt_an), None)
    if halt is not None:
        raise ProjektFehler(ohne_punkt(halt.text), wo=wo, falsch=halt.fehler)
    teil = Bauteil(eintrag, art, wand)
    aufbau.kennzahlen_eintragen(teil, wand.rechnung)
    return teil
