"""
opencivil/web/schneewinddaten.py -- was die Oberflaeche von Schnee und Wind zeichnet.

VERANTWORTUNG:
Je Gebäude die Zahlen seines Bilds, wie der Kern sie gerechnet hat
(:class:`~opencivil.einwirkungen.schnee.Schneebefund`), in kN und m: je
Lastbild die Last über jeder Dachseite von ``von`` bis ``bis``, das Dreieck
am Höhensprung, dazu die Legende und die Hinweise. Masse und Form des Dachs
liest die Oberfläche aus dem Eintrag: so steht das Gebäude auch da, solange
es nicht rechnet. Gerechnet wird hier nichts.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from opencivil.core.einheiten import EINHEITSLOS, KN_PRO_M, KN_PRO_M2, M
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T
from opencivil.core.wahl import stellungen
from opencivil.einwirkungen.herleitung import lastbilder
from opencivil.einwirkungen.hilfe import HILFE
from opencivil.einwirkungen.schnee import (
    Dachform, Hoehensprung, Hoehenzuschlag, Schneebefund, Schneefang, Windlage,
)
from opencivil.einwirkungen.werk import befund_von
from opencivil.projekt import Aufbau
from opencivil.web.anzeige import si, zahlformel, zeile


def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Was die Zeichnung eines Gebäudes bekommt, das nicht rechnet: nur, warum."""
    return {"gerechnet": False, "schnee": [], "sprung": None, "legende": [],
            "meldungen": meldungen}


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was die Zeichnung eines Gebäudes braucht -- leer, solange der Lauf es nicht gerechnet hat."""
    befund: Optional[Schneebefund] = befund_von(loesung, aufbau.bauteil(kennung).objekt)
    if befund is None or not befund.gerechnet:
        return leer([m.als_dict() for m in befund.meldungen] if befund is not None else [])
    dach, sprung = befund.dach, befund.sprung
    grenzen = [0.0, *([dach.first] if dach.first is not None else []), dach.d]
    return {
        "gerechnet": True,
        "schnee": [{"name": name, "seiten": [{"von": von, "bis": bis, "q": q} for von, bis, q
                                             in zip(grenzen, grenzen[1:], lasten)]}
                   for name, lasten in lastbilder(befund)],
        "sprung": None if sprung is None else {
            "l_s": sprung.l_s, "q_1": sprung.q_1, "q_max": sprung.q_max, "q_rand": sprung.q_rand},
        "legende": _legende(befund),
        "meldungen": [m.als_dict() for m in befund.meldungen],
    }


def _legende(befund: Schneebefund) -> List[Any]:
    """Unter dem Bild: s_k, was die Lastbilder heissen, Dreieck und Überhang, die ψ."""
    zeilen: List[Any] = [zeile(T(
        "Charakteristische Schneelasten in kN/m² Grundriss; auf dem Gelände liegen {s_k}.",
        s_k=zahlformel("s_k", si(befund.s_k, KN_PRO_M2), KN_PRO_M2, 2)))]
    if len(befund.seiten) > 1:
        zeilen.append(zeile(T("Lastmodell 2: Der Wind hat von einer Seite die Hälfte des Schnees "
                              "weggetragen. Jedes der drei Bilder kann massgebend sein.")))
    if befund.sprung is not None:
        zeilen.append(zeile(T("Neben dem höheren Bau liegen {q}, das Dreieck reicht {l_s} weit.",
                              q=zahlformel(r"q_{k,\max}", si(befund.sprung.q_max, KN_PRO_M2),
                                           KN_PRO_M2, 2),
                              l_s=zahlformel("l_s", si(befund.sprung.l_s, M), M, 2))))
    if befund.ueberhang is not None:
        zeilen.append(zeile(T("Kragt das Dach aus, kommt an seinem Rand der Überhang dazu: {Q}.",
                              Q=zahlformel(r"Q_{k,\mathrm{U}}", si(befund.ueberhang.Q, KN_PRO_M),
                                           KN_PRO_M, 2))))
    zeilen.append(zeile(T("Reduktionsbeiwerte {psi_0}, {psi_1} und {psi_2}.", **{
        f"psi_{i}": zahlformel(rf"\psi_{i}", psi, EINHEITSLOS, 2)
        for i, psi in enumerate(befund.psi)})))
    return zeilen


def katalog() -> Dict[str, Any]:
    """Die Wahlen eines Gebäudes, je ein Schalter, die Form des Dachs mit ihrem Bild, und die Hilfe."""
    return {
        "zuschlaege": stellungen(Hoehenzuschlag),
        "windlagen": stellungen(Windlage),
        "dachformen": stellungen(Dachform, bild="dachform"),
        "schneefaenge": stellungen(Schneefang),
        "hoehenspruenge": stellungen(Hoehensprung),
        "hilfe": HILFE,
    }
