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
from opencivil.verbindungen.arten import ARTEN, Paarung, schlitzblech
from opencivil.verbindungen.arten.fahnenblech import (
    Abstandswahl, Anschluss, Blechlage, Gelenk, Spalten,
)
from opencivil.verbindungen.arten.schlitzblech import Schlitzblech
from opencivil.verbindungen.bauteil import Verbindungsbefund
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.hilfe import HILFE
from opencivil.verbindungen.mittel.schraube import Festigkeitsklasse, Scherfuge, Schraubengroesse
from opencivil.verbindungen.mittel.stabduebel import Stabduebelgroesse
from opencivil.web.anzeige import si, zahlformel, zeile


def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Eine Verbindung, die nicht rechnet: nur die Meldungen, warum."""
    return {"sichten": [], "legende": [], "nicht_geprueft": [], "meldungen": meldungen}


def trotzdem(eintrag: VerbindungEintrag) -> Dict[str, Any]:
    """Das Bild aus den eingegebenen Zahlen -- keines, wo ein Profil nicht geht."""
    return {} if any(eintrag.regeln("")) else _bild(eintrag.form())


def _bild(form: Any) -> Dict[str, Any]:
    return {"sichten": [s.als_dict() for s in form.zeichnung()],
            "nicht_geprueft": list(form.nicht_geprueft())}


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was die Zeichnung einer Verbindung braucht."""
    teil = aufbau.bauteil(kennung)
    befund: Optional[Verbindungsbefund] = loesung.befunde.get(teil.objekt.rechnung.id)
    if befund is None:
        return {**leer([]), **trotzdem(teil.eintrag)}
    return {**leer([]), **_bild(befund.form), "legende": _legende(teil.objekt, befund)}


def _legende(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    """Der Hebelarm, und in welcher Kombination eine Schraube oder ein Stabdübel am meisten bekommt."""
    im_holz = isinstance(verbindung, Schlitzblech)
    z = zahlformel("z", si(befund.form.z * 1e3, MM), MM, befund.form.z_stellen if im_holz else 0)
    zeilen = [zeile(T("Der Hebelarm vom Gelenk zu den Stabdübeln ist {z}.", z=z) if im_holz
                    else T("Der Hebelarm von der Naht zu den Schrauben ist {z}.", z=z))]
    if not befund.bereit or not verbindung.kombinationen:
        return zeilen

    def wirkt(k: Any) -> Schnittkraefte:
        wirkung = befund.wirkungen[k.kennung]
        return wirkung.holz if im_holz else wirkung.schrauben

    bild = befund.bausteine.gruppe.bild
    kraft, k = max(((bild.groesste(wirkt(k)), k) for k in verbindung.kombinationen),
                   key=lambda paar: paar[0].F)
    werte = {"name": k.name, "F": zahlformel("F_{Ed}", kraft.F, KN, 1),
             "M": zahlformel("M_{Ed}", abs(wirkt(k).M), KNM, 2)}
    zeilen.append(zeile(
        T("Am meisten bekommt ein Stabdübel in «{name}»: {F}, mit {M} in allen zusammen.", **werte)
        if im_holz else
        T("Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den Schrauben.", **werte)))
    return zeilen


def katalog() -> Dict[str, Any]:
    """
    Die Wahlen einer Verbindung -- je ein Schalter --, zuerst ihre Paarungen,
    je mit ihren Arten, dann je Art die eigenen; die Reihen mit I-Profilen und
    die Hilfe.
    """
    return {
        "paarungen": stellungen(Paarung, bild="vb-paarung",
                                arten=lambda p: stellungen(p.arten, bild="vb-art")),
        "anschluesse": stellungen(Anschluss, bild="vb-anschluss"),
        "gelenke": stellungen(Gelenk),
        "lagen": stellungen(Blechlage),
        "groessen": stellungen(Schraubengroesse),
        "klassen": stellungen(Festigkeitsklasse),
        "fugen": stellungen(Scherfuge),
        "spalten": stellungen(Spalten),
        "abstaende": stellungen(Abstandswahl),
        "reihen": [r.kurz for r in PROFILREIHEN if r.form is I_PROFIL],
        "stabduebel": stellungen(Stabduebelgroesse),
        "holzabstaende": stellungen(schlitzblech.Abstandswahl),
        "blechzahlen": stellungen(schlitzblech.Blechzahl),
        "teilungen": stellungen(schlitzblech.Teilung),
        "duebellagen": stellungen(schlitzblech.Duebellage),
        "verstaerkungen": stellungen(schlitzblech.Verstaerkung),
        "mit_moment": [a.value for a, klasse in ARTEN.items() if klasse.MIT_MOMENT],
        "hilfe": HILFE,
    }
