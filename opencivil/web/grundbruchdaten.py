"""
opencivil/web/grundbruchdaten.py -- was die Oberflaeche von einem Grundbruch zeichnet.

VERANTWORTUNG:
Je Fundament die Zahlen der Situationszeichnung, in den Einheiten der
Anzeige -- m, kN, am Streifen kN/m: wie tief und wie weit der Gleitkoerper
reicht, sein Umriss und je Kombination die Kraefte, die drei
Erfuellungsgrade und, steht sie ausmittig, wo die Last steht und auf welcher
wirksamen Breite (``ausmitte``). Dazu die Legende unter dem Bild
(:mod:`opencivil.web.anzeige`): je Kombination ihre Zeile mit der Neigung
der Last, darunter das Grundwasser, wie die Rechnung es eingeordnet hat,
der Gleitkoerper und die Laenge -- am Streifen, dass je Meter gerechnet
ist. Die Abmessungen selbst liest die Oberflaeche aus dem Eintrag; was der
Kern daraus macht, kommt von hier.

Gerechnet wird hier nichts, was nicht der Kern schon weiss: der Umriss kommt
aus :func:`opencivil.geotechnik.grundbruch.gleitkoerper`, mit denselben
Werten b und phi wie die Formeln fuer L_Gl und H_Gl -- beim oertlichen
Abscheren dem ganzen Reibungswinkel (``phi_gl`` im Befund).
"""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional

from opencivil.core.einheiten import GRAD, M, kleinstes
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T
from opencivil.core.wahl import stellungen
from opencivil.geotechnik import grundbruch
from opencivil.geotechnik.fundament import Fundament, Sohle
from opencivil.geotechnik.fundamentform import Fundamentform
from opencivil.geotechnik.grundbruch import HINWEIS_ABSCHEREN
from opencivil.pfahl.pfahl import Abscheren
from opencivil.projekt import Aufbau
from opencivil.projekt.grundbruch import einheiten_der_kombination
from opencivil.web.anzeige import zahl, zeile


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Was die Zeichnung eines Fundaments braucht. Ohne eingeschaltete
    Kombination gibt es keinen Nachweis und keinen Befund -- dann zeichnet
    sie nur das Fundament, ohne Gleitkörper und ohne Kräfte.
    """
    fundament = aufbau.grundbrueche[kennung]
    nachweis = aufbau.feld("grundbruch").get(kennung)
    befund: Optional[grundbruch.Grundbruchbefund] = (
        loesung.befunde.get(nachweis.id) if nachweis is not None else None)
    drainiert = befund is not None and not befund.undrainiert

    def grad_von(feld: str):
        """Der Erfuellungsgrad des Nachweises ``feld`` je Kombination -- ``None`` ohne ihn."""
        weiterer = aufbau.feld(feld).get(kennung)

        def grad(name: str) -> Optional[float]:
            wert = (loesung.werte.get(weiterer.d_ausnutzung[name].id)
                    if weiterer is not None and name in weiterer.d_ausnutzung else None)
            return wert.groesse.si if wert is not None else None
        return grad

    grad_gleiten, grad_kippen = grad_von("gleiten"), grad_von("kippen")

    kraft = fundament.kraft
    faelle = [{
        "name": r.kombination.name,
        "N_Ed": zahl(r.kombination.N_Ed.si, kraft),
        "T_Ed": zahl(r.kombination.T_Ed.si, kraft),
        "grad_grundbruch": r.erfuellungsgrad,
        "grad_gleiten": grad_gleiten(r.kombination.name),
        "grad_kippen": grad_kippen(r.kombination.name),
        "ausmitte": _ausmitte(r.sohle),
        "legende": zeile(T(
            "{name}: {N_Ed} · {T_Ed} · {delta_R} – die Kräfte im Verhältnis zueinander, nicht im "
            "Massstab der Längen", name=r.kombination.name,
            N_Ed=zahlformel("N_{Ed}", r.kombination.N_Ed.si, kraft, 1),
            T_Ed=zahlformel("T_{Ed}", r.kombination.T_Ed.si, kraft, 1),
            delta_R=zahlformel(r"\delta_R", r.delta_R, GRAD, 1))),
    } for r in (befund.ergebnisse if befund is not None else [])]
    # Die Kombination mit dem kleinsten Erfuellungsgrad: Grundbruch, Gleiten oder Kippen.
    massgebend = kleinstes(faelle, lambda f: min(
        f["grad_grundbruch"], *(math.inf if f[n] is None else f[n]
                                for n in ("grad_gleiten", "grad_kippen"))), default=None)
    # Der Umriss mit denselben b und phi wie L_Gl und H_Gl im Befund.
    umriss = (grundbruch.gleitkoerper(loesung.werte[fundament.id_von("b")].groesse.si,
                                      befund.phi_gl)
              if drainiert else [])
    return {
        "L_gl": befund.L_gl if befund is not None else None,
        "H_gl": befund.H_gl if befund is not None else None,
        "umriss": [list(punkt) for punkt in umriss],
        "faelle": faelle,
        "massgebend": massgebend["name"] if massgebend is not None else None,
        "legende": _legende(fundament, befund, gezeichnet=bool(umriss)),
    }


def _ausmitte(sohle: Optional[Sohle]) -> Optional[Dict[str, Any]]:
    """
    Wo eine ausmittige Last steht, fuers Bild: ``e_b`` quer, in m, mit dem
    Vorzeichen von M_b -- positiv zur Seite, zu der T zeigt --, und was quer
    wirkt, ``breite`` mit ``zeichen``: b', oder L', wo die beiden getauscht
    sind. Dazu die Zeile der Legende. Mittig ``None``.
    """
    if sohle is None or not sohle.ausmittig:
        return None
    quer = sohle.quer
    masse = {n: zahlformel(w.symbol, w.groesse.si, M, 2) for n, w in sohle.masse.items()}
    if "L" in masse:
        legende = zeile(T("Ausmittig um {e_b} und {e_L}: gerechnet auf {b} und {L}, wo die Last "
                          "mittig steht.", e_b=zahlformel("e_b", sohle.e_b, M, 3),
                          e_L=zahlformel("e_L", sohle.e_L, M, 3), **masse))
    else:
        legende = zeile(T("Ausmittig um {e_b}: gerechnet auf {b}, wo die Last mittig steht.",
                          e_b=zahlformel("e_b", sohle.e_b, M, 3), **masse))
    return {"e_b": sohle.e_b, "breite": quer.groesse.si,
            "zeichen": quer.symbol.replace("'", "′"), "legende": legende}


def _legende(fundament: Fundament, befund: Optional[grundbruch.Grundbruchbefund],
             *, gezeichnet: bool) -> List[list]:
    """
    Die Zeilen unter dem Bild, die fuer jede Kombination gelten: das
    Grundwasser, der Gleitkoerper -- gezeichnet ist er ohne die Neigungen --
    und die Laenge senkrecht zum Bild, am Streifen, dass er je Meter
    gerechnet ist. Die Zeile der gezeigten Kombination steht bei ihr.
    """
    zeilen = []
    if befund is not None and befund.grundwasser:
        zeilen.append(zeile(befund.grundwasser))
    if gezeichnet:
        masse = dict(H=zahlformel("H_{Gl}", befund.H_gl, M, 2),
                     L=zahlformel("L_{Gl}", befund.L_gl, M, 2))
        if fundament.alpha.si != 0.0 or fundament.beta.si != 0.0:
            zeilen.append(zeile(T("Gleitkörper nach Prandtl: {H} unter der Sohle, {L} neben ihr – "
                                  "gezeichnet für {ohne}", ohne=Mathe(r"\alpha = \beta = 0"),
                                  **masse)))
        else:
            zeilen.append(zeile(T("Gleitkörper nach Prandtl: {H} unter der Sohle, {L} neben ihr",
                                  **masse)))
    elif befund is not None and befund.undrainiert:
        # Ohne phi = 0: das Feld phi_k ist ausgeblendet, kann aber 32° halten.
        zeilen.append(zeile(T("Undrainiert: kein Gleitkörper gezeichnet.")))
    if fundament.form.streifen:
        zeilen.append(zeile(T("Streifen, senkrecht zum Bild unendlich lang: Kräfte und "
                              "Widerstände je Meter.")))
    else:
        zeilen.append(zeile(T("Länge des Fundaments {L}, senkrecht zum Bild.",
                              L=zahlformel("L", fundament.L.si, M, 2))))
    return zeilen


def katalog() -> Dict[str, Any]:
    """
    Ein Fundament im Grundbruch: Rechteck oder Streifen -- je Form die
    Einheiten der Zahlen einer Kombination, am Streifen je Meter --, wie der
    Boden drainiert bricht und was das Buch dazu rät, wo er allgemein
    bricht.
    """
    return {
        "formen": stellungen(Fundamentform, bild="form", einheiten=einheiten_der_kombination),
        "abscheren": stellungen((Abscheren.ALLGEMEIN, Abscheren.OERTLICH)),
        "hinweis_abscheren": HINWEIS_ABSCHEREN,
    }
