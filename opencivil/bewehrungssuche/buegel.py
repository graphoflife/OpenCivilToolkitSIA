"""
opencivil/bewehrungssuche/buegel.py -- die Querkraftbewehrung suchen.

VERANTWORTUNG:
Die duennsten Buegel, mit denen der Querkraftnachweis aufgeht -- nach der
Laengsbewehrung, denn ohne statische Hoehe gibt es keinen
Querkraftwiderstand. Gelten an der Platte die konstruktiven Regeln, sind es
nie weniger als der kleinste Gehalt nach Gl. (116)
(:func:`~opencivil.nachweis.konstruktive_regeln.kleinster_buegelgehalt`).

Gemessen wird nur am Querkraftnachweis. Buegel ziehen auch an der
Laengsbewehrung (:mod:`~opencivil.nachweis.querkraft_buegel`), und reicht
die nicht mehr, hilft kein anderer Buegel, sondern mehr Laengsbewehrung: wer
beides sucht, sucht sie danach noch einmal, mit diesen Buegeln
(``bewehrung_suchen`` in :mod:`opencivil.web.dienst`).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional, Sequence

from opencivil.bewehrungssuche.bewertung import arbeitskopie, bewerte, vorab_pruefen
from opencivil.bewehrungssuche.laengs import TEILUNGEN, teilungen_der_suche
from opencivil.core.einheiten import MM, Groesse
from opencivil.core.sprache import T, normstelle
from opencivil.material.betonstahl import BUEGELDURCHMESSER
from opencivil.nachweis.querkraft import Querkraft
from opencivil.nachweis.konstruktive_regeln import (
    REFERENZ_BUEGEL, buegelgehalt, kleinster_buegelgehalt,
)
from opencivil.projekt.aufbau.kern import kennwert
from opencivil.querschnitt.geometrie import Linienart


# ===========================================================================
# Querkraftbewehrung
# ===========================================================================

@dataclass
class Buegelloesung:
    """Was die Suche nach den Buegeln gefunden hat."""

    gefunden: bool = False
    durchmesser: float = 0.0
    teilung: float = 0.0
    """Teilung in beiden Richtungen -- ein Buegelraster ist quadratisch."""

    stahlvolumen: float = 0.0
    """Buegelquerschnitt je Flaecheneinheit, in mm²/m² -- das Mass, nach dem
    verglichen wird. Bei Buegeln zaehlt nicht die Flaeche je Streifen, sondern
    wie dicht sie stehen."""

    begruendung: str = ""


def buegel_suchen(projekt, kennung: str, *,
                  teilungen: Sequence[float] = TEILUNGEN,
                  durchmesser: Sequence[float] = BUEGELDURCHMESSER) -> Buegelloesung:
    """
    Die duennsten Buegel, mit denen der Querkraftnachweis aufgeht.

    Gesucht wird ueber Durchmesser und Rasterweite; das Raster ist quadratisch
    (``s_x = s_y``), weil eine Platte in beiden Richtungen gleich durchstanzt
    wird. Verglichen wird ueber den Buegelquerschnitt je Flaecheneinheit --
    ein dicker Stab weit auseinander kann weniger Stahl sein als ein duenner
    eng, und teurer ist er trotzdem seltener.

    Geht es ohne Buegel, kommt das heraus: Durchmesser null. Sonst versucht
    sie keinen Buegel unter dem kleinsten Gehalt (:func:`_kleinster_gehalt`)
    und sagt, welche sie darum ausliess, wenn keiner aufgeht. Was an der
    Platte nicht stimmen kann, meldet sich vorab (:func:`vorab_pruefen`).
    """
    vorab_pruefen(projekt, kennung)
    teilungen = teilungen_der_suche(teilungen)
    durchmesser = sorted(d for d in durchmesser if d > 0) or list(BUEGELDURCHMESSER)

    # Mit der vorhandenen Laengsbewehrung: die Buegel kommen danach, und ohne
    # statische Hoehe gibt es keinen Querkraftwiderstand.
    arbeit = arbeitskopie(projekt, kennung, kraefte=True, leeren=False)
    eintrag = arbeit.querschnitt(kennung)
    buegel = eintrag.querkraftbewehrung
    kleinster = (_kleinster_gehalt(arbeit, kennung)
                 if projekt.querschnitt(kennung).konstruktion else None)
    zu_wenig = []

    # Erst ohne: was man nicht braucht, soll nicht eingebaut werden.
    buegel.durchmesser = 0
    if _traegt(arbeit):
        return Buegelloesung(
            gefunden=True, durchmesser=0.0, teilung=0.0,
            begruendung=T("Ohne Bügel erfüllt."))

    beste: Optional[Buegelloesung] = None
    for teilung in teilungen:
        buegel.abstand_x = teilung
        buegel.art_y = Linienart.TEILUNG
        buegel.abstand_y = teilung
        for d in durchmesser:
            if kleinster is not None and _gehalt(d, teilung) < kleinster:
                zu_wenig.append(f"⌀{d:g}@{teilung:g}")
                continue
            buegel.durchmesser = d
            if not _traegt(arbeit):
                continue
            volumen = math.pi * d * d / 4.0 / (teilung * teilung) * 1e6
            if beste is None or volumen < beste.stahlvolumen:
                beste = Buegelloesung(
                    gefunden=True, durchmesser=d, teilung=teilung,
                    stahlvolumen=volumen,
                    begruendung=(f"⌀{d:.0f}@{teilung:.0f} – "
                                 f"{volumen:.0f} mm²/m²."))
            break        # Groessere Durchmesser bei derselben Teilung sind
                         # nur mehr Stahl fuer dieselbe Aussage.
    if beste is None:
        begruendung = T("Kein Bügel aus Liste und Teilungen erfüllt den Querkraftnachweis.")
        if zu_wenig:
            begruendung = T("Kein Bügel aus Liste und Teilungen erfüllt den Querkraftnachweis. "
                            "Unter ρ_w,min = {rho:.3f} % ({stelle}) und darum nicht versucht: "
                            "{liste}.", rho=kleinster * 100, stelle=normstelle(REFERENZ_BUEGEL),
                            liste=", ".join(zu_wenig))
        return Buegelloesung(begruendung=begruendung)
    return beste


def _traegt(arbeit) -> bool:
    """Ob der Querkraftnachweis aufgeht -- auch, wenn keine Kombination einen verlangt."""
    return bewerte(arbeit, art=Querkraft.ART).erfuellt(erwartet=0)


def _gehalt(durchmesser: float, teilung: float) -> float:
    """Der Gehalt eines quadratischen Rasters ⌀ @ Teilung, beide in mm -- wie der Nachweis."""
    phi, s = Groesse(durchmesser, MM).si, Groesse(teilung, MM).si
    return buegelgehalt(math.pi * phi * phi / 4.0, s, s)


def _kleinster_gehalt(arbeit, kennung: str) -> Optional[float]:
    """
    Der kleinste Buegelgehalt der Platte, Gl. (116), mit den Kennwerten, wie
    das Projekt sie rechnet -- ``None``, wo ihr Beton oder Stahl nicht
    rechnet: dann rechnet auch der Nachweis nicht, und die Suche scheitert
    ohnehin an der Bewertung.
    """
    aufbau = arbeit.aufbauen(schnell=True)
    eintrag = arbeit.querschnitt(kennung)
    beton, stahl = aufbau.baustoffe.get(eintrag.beton), aufbau.baustoffe.get(eintrag.stahl)
    if beton is None or stahl is None:
        return None
    return kleinster_buegelgehalt(kennwert(aufbau, beton, "f_ck").si,
                                  kennwert(aufbau, stahl, "f_yk").si)


def buegel_uebernehmen(projekt, kennung: str, loesung: Buegelloesung) -> None:
    """Die gefundenen Buegel in die Platte schreiben."""
    buegel = projekt.querschnitt(kennung).querkraftbewehrung
    buegel.durchmesser = loesung.durchmesser
    if loesung.teilung > 0:
        buegel.abstand_x = loesung.teilung
        buegel.art_y = Linienart.TEILUNG
        buegel.abstand_y = loesung.teilung
