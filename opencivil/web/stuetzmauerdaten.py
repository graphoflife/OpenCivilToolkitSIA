"""
opencivil/web/stuetzmauerdaten.py -- was die Oberfläche von einer Stützmauer zeichnet.

VERANTWORTUNG:
Je Mauer die Zahlen ihres Schnitts, wie der Kern sie gerechnet hat
(:class:`~opencivil.stuetzmauer.kraefte.Befund`), in kN und m, je Meter: je
Körper sein Gewicht und wo es angreift, und je Sohlfall die Pressung unter
der Sohle -- x ab der Vorderkante nach hinten --, die Resultierende und der
Erddruck, der dort gilt: je Strecke der Druck aus Boden, veränderlicher
Auflast und Wasser an der gedachten Ebene, die Tiefe ab der Oberkante der
Mauer. Dazu die Legende unter dem Bild (:mod:`opencivil.web.anzeige`) und
die Hinweise des Kerns. Mauer, Gelände, Schichten und Wasserspiegel liest
die Oberfläche aus dem Eintrag: so steht die Mauer auch da, solange sie
nicht rechnet.

Gerechnet wird hier nichts, was nicht der Kern schon weiss.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from opencivil.core.einheiten import KN_PRO_M, KN_PRO_M2, KNM_PRO_M, M
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T
from opencivil.core.wahl import stellungen
from opencivil.erddruck import wand as erddruck
from opencivil.erddruck.werk import Grundwasser
from opencivil.projekt import Aufbau
from opencivil.stuetzmauer.hilfe import HILFE
from opencivil.stuetzmauer.kraefte import Befund, Mauerdruck, Sohle, Sohlfall
from opencivil.web.anzeige import si, zahlformel, zeile


#: Der Sohlfall auf dem Schalter über dem Bild; was er heisst, steht darüber.
KNOPF = {Sohlfall.SUP: T("Gewicht ungünstig"), Sohlfall.INF: T("Gewicht günstig"),
         Sohlfall.KIPPEN: T("Kippen", zusammenhang="fundament"),
         Sohlfall.KERN: T("Kern", zusammenhang="sohle"), Sohlfall.SETZUNG: T("Setzung")}


def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Eine Mauer, die nicht rechnet: nichts vom Kern, nur die Meldungen, warum."""
    return {"gerechnet": False, "koerper": [], "faelle": [], "legende": [],
            "meldungen": meldungen}


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was die Zeichnung einer Mauer braucht -- leer, solange der Lauf sie nicht gerechnet hat."""
    befund: Optional[Befund] = loesung.befunde.get(aufbau.bauteil(kennung).objekt.rechnung.id)
    if befund is None or not befund.bereit:
        return leer([m.als_dict() for m in befund.meldungen] if befund is not None else [])
    return {
        "gerechnet": True,
        "koerper": [{"zeichen": k.zeichen, "G": k.G, "x": k.x} for k in befund.koerper],
        "faelle": [_fall(befund, s) for s in befund.sohlen.values()],
        "legende": _legende(befund),
        "meldungen": [m.als_dict() for m in befund.meldungen],
    }


def _fall(befund: Befund, s: Sohle) -> Dict[str, Any]:
    """
    Ein Sohlfall: sein Name, die Pressung längs x mit ihrem grössten Wert
    -- keine, wo die Resultierende die Sohle verlässt --, wo die
    Resultierende steht, der Erddruck, der in ihm gilt, und seine Zeile der
    Legende.
    """
    druck = befund.erddruck_gebrauch if s.fall.gebrauch else befund.erddruck
    p, B = s.pressung, befund.mauer.form.B
    return {
        "fall": s.fall.value,
        "name": s.fall.beschriftung,
        "knopf": KNOPF[s.fall],
        # Der Kern zählt x in der Pressung ab der Mitte nach vorn.
        "verlauf": [] if p is None else sorted([B / 2.0 - x, sigma / 1e3] for x, sigma in p.laengs_x()),
        "groesste": None if p is None else p.maximum / 1e3,
        "resultierende": None if s.e is None else {"N": s.N, "x": B / 2.0 - s.e},
        "art": druck.wand.art.beschriftung,
        "strecken": _strecken(druck, befund.mauer.ueber_kopf),
        "legende": _fallzeile(s),
    }


def _strecken(druck: erddruck.Befund, ueber_kopf: float) -> List[Dict[str, Any]]:
    """Der Druck je Strecke, charakteristisch, die Tiefe ab der Oberkante der Mauer."""
    return [{"oben": s.oben - ueber_kopf, "unten": s.unten - ueber_kopf, "e": list(s.e_h),
             "e_q": list(s.e_h_q), "w": list(s.w)} for s in druck.strecken]


def _fallzeile(s: Sohle) -> List[dict]:
    """Die Zeile des gezeigten Sohlfalls: N, T und M an der Sohle, Ausmitte und grösste Pressung."""
    werte = dict(fall=s.fall.beschriftung, N=zahlformel("N", si(s.N, KN_PRO_M), KN_PRO_M, 0),
                 T=zahlformel("T", si(s.H, KN_PRO_M), KN_PRO_M, 0),
                 M=zahlformel("M", si(s.M, KNM_PRO_M), KNM_PRO_M, 0))
    if s.pressung is None:
        return zeile(T("{fall}: {N}, {T}, {M} – die Resultierende liegt nicht innerhalb der "
                       "Sohle, keine Pressung.", **werte))
    return zeile(T("{fall}: {N}, {T}, {M}, {e}, {sigma}", **werte, e=zahlformel("e", s.e, M, 2),
                   sigma=zahlformel(r"\sigma_{max}", s.pressung.maximum, KN_PRO_M2, 0)))


def _legende(befund: Befund) -> List[list]:
    """Die Zeilen, die für jeden Sohlfall gelten."""
    zeilen = [zeile(T("Gestrichelt die gedachte Ebene am Ende der Fussplatte, rechts daran der "
                      "Erddruck waagrecht, charakteristisch, in kN/m²; heller der Teil aus der "
                      "veränderlichen Auflast."))]
    if befund.mauer.wasser is not None:
        zeilen.append(zeile(T("Aussen daran der Wasserdruck.")))
    zeilen.append(zeile(T("Die Pfeile sind die Gewichte, charakteristisch; unter der Sohle die "
                          "Pressung mit den Beiwerten des gewählten Falls und wo ihre "
                          "Resultierende steht. Alles je Meter Mauer.")))
    return zeilen


def katalog() -> Dict[str, Any]:
    """Die Wahlen einer Stützmauer -- je ein Schalter -- und die Hilfe je Kapitel."""
    return {
        "druecke": stellungen(Mauerdruck, bild="erddruckart"),
        "grundwasser": stellungen(Grundwasser),
        "hilfe": HILFE,
    }
