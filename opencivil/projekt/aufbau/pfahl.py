"""
opencivil/projekt/aufbau/pfahl.py -- ein Pfahl wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.pfahl.PfahlEintrag` der Pfahl, seine
beiden Nachweise längs der Achse, äusserer und innerer Widerstand, seine
Steifigkeit und die beiden quer dazu (:func:`bauen`).
"""

from __future__ import annotations

from functools import partial
from typing import TYPE_CHECKING

from opencivil.core.sprache import T
from opencivil.pfahl.aussen import AeussererWiderstand
from opencivil.pfahl.boden import Pfahlschicht
from opencivil.pfahl.innen import InnererWiderstand
from opencivil.pfahl.innen_quer import InnererQuerwiderstand
from opencivil.pfahl.pfahl import Kombination, Pfahl
from opencivil.pfahl.quer import AeussererQuerwiderstand
from opencivil.pfahl.steifigkeit import Pfahlsteifigkeit
from opencivil.projekt.felder import als_groesse
from opencivil.projekt.meldung import ort_unter, ort_von
from opencivil.projekt.pfahl import PfahlEintrag

from opencivil.projekt.aufbau.kern import (
    Aufbau, Bauteil, material_von, ohne_kombination, schwerer_als_wasser, tragender_boden,
)

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart

#: Die Felder ihrer Nachweise, in der Folge der Herleitung
#: (:attr:`~opencivil.projekt.aufbau.Bauteilart.felder`): laengs, dann quer,
#: je aussen und innen.
FELDER = ("pfahl_aussen", "pfahl_innen", "pfahl_quer", "pfahl_innen_quer")


def bauen(art: "Bauteilart", eintrag: PfahlEintrag, aufbau: Aufbau) -> Bauteil:
    """
    Ein Pfahl und seine beiden Nachweise, sobald eine Kombination
    eingeschaltet ist -- ohne sie steht er allein da, wie ein Grundbruch
    ohne Kombination. Seine Steifigkeit, gleich ob mit Kombinationen, sobald
    unter dem Fuss Boden ist; sie liest nur die Schichten, auch wenn R_a,k
    aus einem Versuch kommt. Mit ihr der äussere und der innere Widerstand
    quer, sobald eine Kombination quer belastet: beide lesen ihre Verläufe
    und den Querschnitt des inneren Widerstands. Jede Zahl in der Einheit ihres Feldes
    (:func:`~opencivil.projekt.felder.als_groesse`). Je Schicht ihr Boden;
    wo die Schichten tragen, muss er es mit ihrem Verhalten tun
    (:func:`~opencivil.projekt.aufbau.kern.tragender_boden`) und gesättigt
    schwerer sein als das Wasser.
    """
    g = partial(als_groesse, eintrag)
    wo = ort_von(eintrag)
    wasser = material_von(aufbau.baustoffe, eintrag, "wasser", wo, T("Wasser"))
    schichten = []
    for i, s in enumerate(eintrag.schichten, start=1):
        schicht = ort_unter(wo, T("Schicht {nummer}", nummer=i))
        boden = material_von(aufbau.baustoffe, s, "boden", schicht, T("Boden"))
        if eintrag.schichten_tragen:
            tragender_boden(aufbau, boden, s.verhalten, schicht)
            schwerer_als_wasser(boden, wasser, aufbau, schicht)
        schichten.append(Pfahlschicht(
            name=s.name, boden=boden, verhalten=s.verhalten, mantel=s.mantel,
            **{k: als_groesse(s, k) for k in ("d", "q_s", "K", "delta_faktor", "alpha")}))
    pfahl = Pfahl(
        name=eintrag.name, praefix=f"{art.raum}.{eintrag.kennung}", art=eintrag.art,
        D=g("D"), L=g("L"), t_K=g("t_K"), t_w=g("t_w"), wasser=wasser,
        schichten=schichten, grundlage=eintrag.grundlage, umrechnung=eintrag.umrechnung,
        eta_a=g("eta_a"), R_ak=g("R_ak"),
        R_ak_zug=g("R_ak_zug"), spitze=eintrag.spitze, abscheren=eintrag.abscheren,
        q_b=g("q_b"), eta_i=g("eta_i"),
        stahl=material_von(aufbau.baustoffe, eintrag, "stahl", wo,
                           T("Längsbewehrung") if eintrag.bohrpfahl else T("Stahl")),
        beton=material_von(aufbau.baustoffe, eintrag, "beton", wo, T("Beton")),
        n=g("n"), phi_l=g("phi_l"), c=g("c"), phi_w=g("phi_w"), s_w=g("s_w"),
        tragglied=eintrag.tragglied,
        d_a=g("d_a"), t_r=g("t_r"), dt=g("dt"), kopf=eintrag.kopf, t_red=g("t_red"),
        eta_tr=g("eta_tr"))
    pfahl.ins_rechenwerk(aufbau.werk)
    teil = Bauteil(eintrag, art, pfahl)
    kombinationen = [Kombination(name=k.name, **{n: als_groesse(k, n)
                                                 for n in ("N_Ed", "H_Ed", "M_Ed")})
                     for k in eintrag.kombinationen if k.aktiv]
    innen = None
    if kombinationen:
        aufbau.eintragen(teil, "pfahl_aussen", eintrag.kennung,
                         AeussererWiderstand(pfahl, kombinationen))
        innen = InnererWiderstand(pfahl, kombinationen)
        aufbau.eintragen(teil, "pfahl_innen", eintrag.kennung, innen)
    else:
        aufbau.ohne_nachweis(teil, wo, ohne_kombination(eintrag.kombinationen))
    if eintrag.boden_unter_dem_fuss:
        steifigkeit = Pfahlsteifigkeit(pfahl, kombinationen)
        aufbau.kennzahlen_eintragen(teil, steifigkeit)
        if innen is not None and any(pfahl.quer_belastet(k) for k in kombinationen):
            befunde = {"steifigkeit": steifigkeit.id, "innen": innen.id}
            aufbau.eintragen(teil, "pfahl_quer", eintrag.kennung,
                             AeussererQuerwiderstand(pfahl, kombinationen, **befunde))
            aufbau.eintragen(teil, "pfahl_innen_quer", eintrag.kennung,
                             InnererQuerwiderstand(pfahl, kombinationen, **befunde))
    else:
        quer = any(pfahl.quer_belastet(k) for k in kombinationen)
        if quer:
            aufbau.warnen(teil.raum, T("{wo}: die Schichten reichen nicht bis unter den Fuss → "
                                       "keine Steifigkeit und kein Widerstand quer.", wo=wo))
        else:
            aufbau.warnen(teil.raum, T("{wo}: die Schichten reichen nicht bis unter den Fuss → "
                                       "keine Steifigkeit.", wo=wo))
    return teil
