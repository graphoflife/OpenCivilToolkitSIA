"""
opencivil/web/setzungsdaten.py -- was die Oberflaeche von einer Setzung zeichnet.

VERANTWORTUNG:
Je Fundament die Zahlen der Situationszeichnung, in den Einheiten der
Anzeige -- m und mm: wo gerechnet wurde, wie die Zusatzspannung mit der
Tiefe abnimmt und was jede Schicht zur Setzung beitraegt, mit den M_E-Werten
ihres Bodens. Dazu die Legende unter dem Bild (:mod:`opencivil.web.anzeige`):
der Punkt, die Setzung gegen die zulaessige mit dem Urteil, was die Linie
zeigt, und die Laenge -- am Streifen, dass er unendlich lang ist. Die
Abmessungen selbst liest die Oberflaeche aus dem Eintrag; was der Kern
daraus macht, kommt von hier. Am Streifen liegt der Punkt laengs im
Unendlichen: ``lage`` hat dort fuer x nichts (``None``).

Gerechnet wird hier nichts, was nicht der Kern schon weiss: die Linie des
Einflussfaktors kommt aus :func:`opencivil.geotechnik.setzung.einflusslinie`,
mit denselben L, B und demselben Punkt wie die Tabelle der Teilschichten.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional

from opencivil.core.einheiten import EINHEITSLOS, MM, MN_PRO_M2, M, Groesse
from opencivil.core.latex import Mathe
from opencivil.core.nachweis import Stand
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T
from opencivil.core.wahl import stellungen
from opencivil.geotechnik import setzung
from opencivil.geotechnik.fundamentform import Fundamentform
from opencivil.geotechnik.setzung import Steifigkeit
from opencivil.projekt import Aufbau
from opencivil.web.anzeige import masszahl, urteil, zahl, zahlformel, zeile


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Was die Zeichnung eines Fundaments braucht. Ohne Schicht gibt es keinen
    Nachweis und keinen Befund -- dann zeichnet sie nur das Fundament.
    """
    fundament = aufbau.setzungen[kennung]
    nachweis = aufbau.feld("setzung").get(kennung)
    befund: Optional[setzung.Setzungsbefund] = (
        loesung.befunde.get(nachweis.id) if nachweis is not None else None)
    if fundament.form.streifen:
        laenge = zeile(T("Streifen, senkrecht zum Schnitt unendlich lang."))
    else:
        laenge = zeile(T("Länge des Fundaments {L}, senkrecht zum Schnitt.",
                         L=zahlformel("L", fundament.L.si, M, 2)))
    if befund is None:
        return {"punkt": fundament.steifigkeit.zeichen, "lage": None, "linie": [],
                "schichten": [], "legende": [zeile(T("Ohne Schicht keine Setzung.")), laenge]}
    werte = loesung.werte
    B = werte[fundament.id_von("B")].groesse.si
    L = math.inf if fundament.form.streifen else werte[fundament.id_von("L")].groesse.si
    x, y = befund.punkt
    tiefe = befund.schichten[-1].z_u
    gefunden = next(u for u in loesung.urteile if u.raum == nachweis.id)

    def modul(kurz: str) -> Optional[float]:
        wert = werte.get(fundament.id_von(kurz))
        return wert.groesse.in_einheit(MN_PRO_M2) if wert is not None else None

    return {
        "punkt": fundament.steifigkeit.zeichen,
        "lage": [None if math.isinf(x) else x, y],
        "linie": [list(p) for p in setzung.einflusslinie(L, B, x, y, tiefe)],
        "J_fuss": befund.J_fuss,
        "schichten": [{"name": s.name, "z_o": s.z_o, "z_u": s.z_u, "s_W": zahl(s.s_W, MM),
                       "s_E": zahl(s.s_E, MM), "s": zahl(s.s, MM),
                       "M_E": modul(f"M_E_{i}"), "M_E_strich": modul(f"M_E_strich_{i}")}
                      for i, s in enumerate(befund.schichten, start=1)],
        "legende": [*_legende(fundament, befund, werte[fundament.id_von("s_zul")].groesse.si,
                              gefunden), laenge],
    }


def _legende(fundament: setzung.Setzungsfundament, befund: setzung.Setzungsbefund,
             s_zul: float, gefunden) -> List[list]:
    """Wo gerechnet wurde, die Setzung gegen die zulaessige, was die Linie zeigt."""
    if fundament.steifigkeit is setzung.Steifigkeit.SCHLAFF:
        punkt = zeile(T("Schlaff: gerechnet unter der Mitte – dort ist die Setzung am "
                        "grössten (Kap. 8.10)."))
    elif fundament.form.streifen:
        punkt = zeile(T("Starr: gerechnet im Punkt K, {y} vom Rand des Streifens – seine Setzung "
                        "ist die mittlere des Fundaments (Kap. 8.10, Bild 8.15).",
                        y=Mathe(masszahl(befund.punkt[1], M, 2))))
    else:
        x, y = befund.punkt
        punkt = zeile(T("Starr: gerechnet im Punkt K, {x} längs {L} und {y} längs {B} von einer "
                        "Ecke – seine Setzung ist die mittlere des Fundaments (Kap. 8.10, "
                        "Bild 8.15).", x=Mathe(masszahl(x, M, 2)), L=Mathe("L"),
                        y=Mathe(masszahl(y, M, 2)), B=Mathe("B")))
    teile = " + ".join(Groesse.aus_si(t, MM).formatiert(1) for t in (befund.s_W, befund.s_E))
    # Ohne Pressung gibt es keinen Nachweis: die Legende sagt es wie die
    # Zusammenfassung, statt «0 mm ≤ s_zul – erfüllt» (bis 2026-12-18).
    vergleich = (zeile(gefunden.hinweis) if gefunden.stand is Stand.OHNE else
                 zeile(*urteil(rf"s = s_W + s_E = {teile} = {masszahl(befund.s, MM, 1)}", r"\le",
                               f"s_{{zul}} = {masszahl(s_zul, MM, 1)}", gefunden.erfuellt,
                               gefunden.gradtext(latex=True))))
    return [
        punkt,
        vergleich,
        zeile(T("Die Linie zeigt {J} über die Tiefe: {formel}. Am Fuss der untersten Schicht "
                "noch {J_fuss}; darunter gilt der Baugrund als unzusammendrückbar.", J=Mathe("J"),
                formel=Mathe(r"\Delta\sigma'_z = J \cdot q"),
                J_fuss=zahlformel("J", befund.J_fuss, EINHEITSLOS, 3))),
    ]


def katalog() -> Dict[str, Any]:
    """
    Wie ein Fundament der Setzung folgt -- und wo darum gerechnet wird --,
    und ob es ein Rechteck ist oder ein Streifen.
    """
    return {"steifigkeiten": stellungen(Steifigkeit, bild="setzung"),
            "formen": stellungen(Fundamentform, bild="form")}
