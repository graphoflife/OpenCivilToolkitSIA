"""
opencivil/web/schneewinddaten.py -- was die Oberflaeche von Schnee und Wind zeichnet.

VERANTWORTUNG:
Je Gebäude die Zahlen seines Bilds, wie der Kern sie gerechnet hat
(:class:`~opencivil.einwirkungen.schnee.Schneebefund`,
:class:`~opencivil.einwirkungen.wind.Windbefund`), in kN und m: je Lastbild
des Schnees die Last über jeder Dachseite von ``von`` bis ``bis``, das
Dreieck am Höhensprung; je Windrichtung der grösste und der kleinste Druck
jeder Fläche und innen; dazu je eine Legende und die Hinweise. Masse und Form des Dachs
liest die Oberfläche aus dem Eintrag: so steht das Gebäude auch da, solange
es nicht rechnet. Gerechnet wird hier nichts.
"""

from __future__ import annotations

from typing import Any, Dict, List, Sequence

from opencivil.core.einheiten import EINHEITSLOS, KN, KN_PRO_M, KN_PRO_M2, M
from opencivil.core.latex import zahlformel
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import stellungen
from opencivil.einwirkungen.herleitung import lastbilder
from opencivil.einwirkungen.hilfe import HILFE
from opencivil.einwirkungen.schnee import (
    Dachform, Hoehensprung, Hoehenzuschlag, Schneebefund, Schneefang, Windlage,
)
from opencivil.einwirkungen.lastwahl import (
    DACHFLAECHEN, Druckwahl, GenommeneLast, Lastbild, Lastquelle, Querachse, Seite, Windflaeche,
    Windrichtung,
)
from opencivil.einwirkungen.nutzlast import Nutzung
from opencivil.einwirkungen.werk import befunde_von
from opencivil.einwirkungen.wind import (
    PSI, Beiwertwahl, Gelaende, Staudruck, Undichtheit, Windbefund, Windrechnen,
)
from opencivil.einwirkungen.windbeiwerte import DACH, WAENDE
from opencivil.einwirkungen.windherleitung import richtung
from opencivil.projekt import Aufbau
from opencivil.web.anzeige import si, zeile


def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Was die Zeichnung eines Gebäudes bekommt, das nicht rechnet: nur, warum."""
    return {"gerechnet": False, "schnee": [], "sprung": None, "legende": [], "wind": None,
            "meldungen": meldungen}


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was die Zeichnung eines Gebäudes braucht -- leer, solange der Lauf es nicht gerechnet hat."""
    befund, windbefund = befunde_von(loesung, aufbau.bauteil(kennung).objekt)
    if befund is None:
        return leer([])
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
        "wind": None if windbefund is None else _wind(windbefund),
        "meldungen": [m.als_dict() for m in befund.meldungen],
    }


def _wind(befund: Windbefund) -> Dict[str, Any]:
    """Je Windrichtung die Drücke der grossen Flächen und innen, dazu die Legende."""
    return {
        "richtungen": [{"phi": bild.phi, "name": richtung(bild.phi),
                        "aussen": {f: bild.q_e[f] for f in (*WAENDE, *DACH)}, "innen": bild.q_i,
                        "legende": [zeile(T("Kräfte auf das ganze Gebäude: {Q_1} quer, {Q_2} längs, "
                                            "{Q_3} lotrecht.", **{
                                                f"Q_{i + 1}": zahlformel(f"Q_{{k,{i + 1}}}", si(q, KN), KN, 1)
                                                for i, q in enumerate(bild.Q)}))]}
                       for bild in befund.bilder],
        "legende": [
            zeile(T("Charakteristische Winddrücke in kN/m², Druck positiv, Sog negativ; der "
                    "Staudruck ist {q_p}.", q_p=zahlformel("q_p", si(befund.q_p, KN_PRO_M2),
                                                           KN_PRO_M2, 2))),
            zeile(T("Beiwerte der Tabelle {nummer}: {form}.", nummer=befund.tabelle.nummer,
                    form=Beiwertwahl(str(befund.tabelle.nummer)).erklaerung)),
            zeile(T("Reduktionsbeiwerte {psi_0}, {psi_1} und {psi_2}.", **{
                f"psi_{i}": zahlformel(rf"\psi_{i}", psi, EINHEITSLOS, 1)
                for i, psi in enumerate(PSI)})),
        ],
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


def genommen(lasten: Sequence[GenommeneLast]) -> List[Dict[str, Any]]:
    """
    Die Lasten eines Balkensystems oder einer Decke, die aus einem Gebäude
    kommen oder aus der Nutzung, wie die Zeichnung sie statt der Zahl an der Last zeigt: ``last``
    in kN/m oder kN/m², Druck positiv, und dieselbe positiv in ihrer
    Richtung, ``wert``; ``q`` die Flächenlast dahinter, ``name``, woher sie
    ist -- und am Stab, wohin sie zeigt.
    """
    return [{"kennung": g.kennung, "lastfall": g.lastfall, "last": g.last,
             "wert": g.wert, "q": g.flaechenlast.q,
             "name": g.name, "projiziert": g.projiziert,
             "richtung": None if g.richtung is None else g.richtung.value} for g in lasten]


def katalog() -> Dict[str, Any]:
    """Die Wahlen eines Gebäudes, je ein Schalter, die Form des Dachs mit ihrem Bild, und die Hilfe."""
    return {
        "zuschlaege": stellungen(Hoehenzuschlag),
        "windlagen": stellungen(Windlage),
        "dachformen": stellungen(Dachform, bild="dachform"),
        "schneefaenge": stellungen(Schneefang),
        "hoehenspruenge": stellungen(Hoehensprung),
        "winde": stellungen(Windrechnen),
        "staudruecke": stellungen(Staudruck),
        "gelaende": stellungen(Gelaende),
        "undichtheiten": stellungen(Undichtheit),
        "beiwerte": stellungen(Beiwertwahl),
        # Was eine Last eines Balkensystems oder einer Decke von einem Gebäude nimmt.
        "last": {
            "quellen": stellungen(Lastquelle),
            "lastbilder": stellungen(Lastbild),
            "seiten": stellungen(Seite),
            "richtungen": stellungen(Windrichtung),
            "flaechen": stellungen(Windflaeche),
            "dachflaechen": [f.value for f in DACHFLAECHEN],
            "druecke": stellungen(Druckwahl),
            "querachsen": stellungen(Querachse),
            # Dazu bei jeder, was neben ihrer Flächenlast zu prüfen bleibt.
            "nutzungen": stellungen(Nutzung, beschriftung=lambda n: verbunden((n.value, n.beschriftung), " "),
                                    einzellast=lambda n: n.einzellast),
        },
        "hilfe": HILFE,
    }
