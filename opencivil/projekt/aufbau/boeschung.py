"""
opencivil/projekt/aufbau/boeschung.py -- eine Böschung wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.boeschung.BoeschungEintrag` die
Böschung des Modells (:func:`boeschung_von`) und das Bauteil im Rechenwerk
(:func:`bauen`). Was ihrer Zeichnung fehlt -- ein Knoten, auf den eine
Linie zeigt, eine Kennung, die zwei Teile tragen --, steht in ihren
Meldungen, und der Rest des Projekts rechnet.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional, Tuple

from opencivil.boeschung.modell import Boden, Boeschung, Linie, Schicht
from opencivil.boeschung.werk import Boeschungsobjekt
from opencivil.projekt.boeschung import BoeschungEintrag
from opencivil.projekt.lesen import ort_von
from opencivil.stabwerk.system import Meldung

from opencivil.projekt.aufbau.faelle import doppelte_kennungen
from opencivil.projekt.aufbau.kern import Aufbau, Bauteil

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart

#: Warum die Böschung noch keinen Nachweis führt -- bis die Gleitkreise kommen
#: (Plan vom 2026-11-27, Schritt 15 b).
OHNE_NACHWEIS = "die Gleitkreise rechnet das Werkzeug noch nicht"


def boeschung_von(eintrag: BoeschungEintrag) -> Tuple[Boeschung, List[Meldung]]:
    """
    Die Böschung der Beschreibung: Orte in m, der Boden je Schicht. Eine
    Linie, die auf einen Knoten zeigt, den es nicht gibt, fehlt in der
    Böschung; die Meldung sagt es.
    """
    lagen = eintrag.lagen()
    meldungen: List[Meldung] = []
    for was, liste in (("Knoten", eintrag.knoten), ("Schichten", eintrag.schichten),
                       ("Grundwasserspiegel", eintrag.grundwasser)):
        meldungen.extend(doppelte_kennungen(was, liste))

    def linie(teil) -> Optional[Linie]:
        fehlt = [k for k in teil.knoten if k not in lagen]
        if fehlt:
            meldungen.append(Meldung(f"{teil.kennung} zeigt auf {', '.join(fehlt)} – einen solchen "
                                     f"Knoten gibt es nicht.", (teil.kennung,)))
            return None
        return Linie(teil.kennung, tuple(lagen[k] for k in teil.knoten))

    schichten = tuple(
        Schicht(li, Boden(gamma=s.gamma, gamma_g=s.gamma_g, verhalten=s.verhalten, phi_k=s.phi_k,
                          c_k=s.c_k, s_u=s.s_u))
        for s in eintrag.schichten if (li := linie(s)) is not None)
    grundwasser = tuple(li for w in eintrag.grundwasser if (li := linie(w)) is not None)
    return Boeschung(schichten, grundwasser), meldungen


def bauen(art: "Bauteilart", eintrag: BoeschungEintrag, aufbau: Aufbau) -> Bauteil:
    """Eine Böschung: ihre Zeichnung, angemeldet im Rechenwerk -- noch ohne Nachweis."""
    boeschung, meldungen = boeschung_von(eintrag)
    objekt = Boeschungsobjekt(
        name=eintrag.name, kennung=eintrag.kennung, praefix=f"{art.raum}.{eintrag.kennung}",
        boeschung=boeschung, meldungen=meldungen)
    objekt.ins_rechenwerk(aufbau.werk)
    teil = Bauteil(eintrag, art, objekt, weitere_ziele=objekt.ziele())
    aufbau.ohne_nachweis(teil, ort_von(eintrag), OHNE_NACHWEIS)
    return teil
