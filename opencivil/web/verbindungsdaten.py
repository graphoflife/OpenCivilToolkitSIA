"""
opencivil/web/verbindungsdaten.py -- was die Oberfläche von einer Verbindung zeichnet.

VERANTWORTUNG:
Die Sichten ihres Bilds (:mod:`opencivil.verbindungen.zeichnung`), in mm, und
die Legende darunter. Rechnet sie nicht -- ein Abstand ist zu klein, ein Stahl
fehlt --, kommt das Bild aus den eingegebenen Zahlen (:func:`trotzdem`): so
sieht man, welcher Abstand es ist.

Gerechnet wird hier nichts, was nicht der Kern schon weiss.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from opencivil.core.einheiten import KN, KNM, MM
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T
from opencivil.core.wahl import stellungen
from opencivil.projekt import Aufbau
from opencivil.projekt.verbindung import VerbindungEintrag
from opencivil.stahlprofile.formen import I_PROFIL
from opencivil.stahlprofile.tabelle import PROFILREIHEN
from opencivil.verbindungen.arten.fahnenblech import (
    Abstandswahl, Anschluss, Blechlage, Form, Gelenk, Spalten, nicht_geprueft,
)
from opencivil.verbindungen.arten.fahnenblech_bild import bild
from opencivil.verbindungen.bauteil import Verbindungsbefund
from opencivil.verbindungen.hilfe import HILFE
from opencivil.verbindungen.mittel.schraube import Festigkeitsklasse, Scherfuge, Schraubengroesse
from opencivil.web.anzeige import si, zahlformel, zeile


def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Eine Verbindung, die nicht rechnet: nur die Meldungen, warum."""
    return {"sichten": [], "legende": [], "nicht_geprueft": [], "meldungen": meldungen}


def trotzdem(eintrag: VerbindungEintrag) -> Dict[str, Any]:
    """Das Bild aus den eingegebenen Zahlen -- keines, wo ein Profil nicht geht."""
    return {} if any(eintrag.regeln("")) else _bild(eintrag.form())


def _bild(form: Form) -> Dict[str, Any]:
    return {"sichten": [s.als_dict() for s in bild(form)],
            "nicht_geprueft": list(nicht_geprueft(form.anschluss))}


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was die Zeichnung einer Verbindung braucht."""
    teil = aufbau.bauteil(kennung)
    befund: Optional[Verbindungsbefund] = loesung.befunde.get(teil.objekt.rechnung.id)
    if befund is None:
        return {**leer([]), **trotzdem(teil.eintrag)}
    return {**leer([]), **_bild(befund.form), "legende": _legende(teil.objekt, befund)}


def _legende(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    """Der Hebelarm, und in welcher Kombination eine Schraube am meisten bekommt."""
    zeilen = [zeile(T("Der Hebelarm von der Naht zu den Schrauben ist {z}.",
                      z=zahlformel("z", si(befund.form.z * 1e3, MM), MM, 0)))]
    if not befund.bereit or not verbindung.kombinationen:
        return zeilen
    bild_der_schrauben = befund.bausteine.gruppe.bild
    kraft, k = max(((bild_der_schrauben.groesste(befund.wirkungen[k.kennung].schrauben), k)
                    for k in verbindung.kombinationen), key=lambda paar: paar[0].F)
    M = befund.wirkungen[k.kennung].schrauben.M
    zeilen.append(zeile(T("Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den "
                          "Schrauben.", name=k.name, F=zahlformel("F_{Ed}", kraft.F, KN, 1),
                          M=zahlformel("M_{Ed}", M, KNM, 2))))
    return zeilen


def katalog() -> Dict[str, Any]:
    """Die Wahlen einer Verbindung -- je ein Schalter --, die Reihen mit I-Profilen und die Hilfe."""
    return {
        "anschluesse": stellungen(Anschluss, bild="vb-anschluss"),
        "gelenke": stellungen(Gelenk),
        "lagen": stellungen(Blechlage),
        "groessen": stellungen(Schraubengroesse),
        "klassen": stellungen(Festigkeitsklasse),
        "fugen": stellungen(Scherfuge),
        "spalten": stellungen(Spalten),
        "abstaende": stellungen(Abstandswahl),
        "reihen": [r.kurz for r in PROFILREIHEN if r.form is I_PROFIL],
        "hilfe": HILFE,
    }
