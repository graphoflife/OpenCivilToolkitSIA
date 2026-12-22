"""
opencivil/projekt/aufbau/verbindung.py -- eine Verbindung wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.verbindung.VerbindungEintrag` die
Verbindung des Kerns, je nach ihrer Art
(:data:`~opencivil.verbindungen.arten.ARTEN`), mit ihren Nachweisen je
Kombination (:func:`bauen`). Passen die Masse nicht zusammen -- ein Blech
höher als der Steg, ein Abstand unter dem kleinsten --, rechnet sie nicht,
rot, mit den Sätzen des Kerns.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from opencivil.core.sprache import T, ohne_punkt, verbunden
from opencivil.projekt.meldung import ProjektFehler, ort_von
from opencivil.projekt.verbindung import VerbindungEintrag
from opencivil.verbindungen.arten import ARTEN
from opencivil.verbindungen.bauteil import Verbindungsbefund
from opencivil.verbindungen.nachweise import NACHWEISE

from opencivil.projekt.aufbau.kern import Aufbau, Bauteil, material_von, ohne_kombination

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart

#: Die Felder ihrer Nachweise, in der Folge der Herleitung.
FELDER = tuple(f"verbindung_{k.FELD}" for k in NACHWEISE)

#: Je Rolle eines Stahls, wie ihn die Maske nennt.
STAEHLE = {"traeger": T("Stahl des Trägers"), "tragend": T("Stahl des tragenden Bauteils"),
           "blech": T("Stahl des Blechs")}


def bauen(art: "Bauteilart", eintrag: VerbindungEintrag, aufbau: Aufbau) -> Bauteil:
    """Die Verbindung des Kerns und ihre Nachweise -- siehe Dateikopf."""
    wo = ort_von(eintrag)
    kombinationen = [k.fuer_den_kern() for k in eintrag.kombinationen if k.aktiv]
    verbindung = ARTEN[eintrag.art](
        name=eintrag.name, kennung=eintrag.kennung, praefix=f"{art.raum}.{eintrag.kennung}",
        staehle={rolle: material_von(aufbau.baustoffe, eintrag, f"stahl_{rolle}", wo, heisst)
                 for rolle, heisst in STAEHLE.items()},
        kombinationen=kombinationen, vorgaben=eintrag.kernvorgaben(), **eintrag.wahlen())
    verbindung.ins_rechenwerk(aufbau.werk)
    teil = Bauteil(eintrag, art, verbindung)
    befund: Verbindungsbefund = aufbau.befund_im_aufbau(teil)
    if not befund.bereit:
        raise ProjektFehler(ohne_punkt(verbunden(befund.meldungen)), wo=wo, falsch=True)
    teil.hinweise = list(befund.hinweise)
    if not kombinationen:
        aufbau.ohne_nachweis(teil, wo, ohne_kombination(eintrag.kombinationen))
        return teil
    for n in verbindung.nachweise():
        aufbau.eintragen(teil, f"{art.name}_{n.FELD}", eintrag.kennung, n)
    return teil
