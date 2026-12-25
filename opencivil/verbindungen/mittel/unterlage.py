"""
opencivil/verbindungen/mittel/unterlage.py -- worauf ein Fuss steht: Mörtel, der Beton darunter und die Platte darüber.

VERANTWORTUNG:
Was unter einer gedrückten Fläche drücken darf (:func:`tragfaehig`), und wie
weit eine Platte neben ihrer Stütze noch drückt, je mit ihrer Herleitung: für
Stützen und Träger aus Stahl und für Hölzer auf Beton.

WAS SIE TRÄGT:
Das Kleinere von k_c · f_cd des Betons (SIA 262:2025, 4.2.1.11) und
0.6 · f_cd des Mörtels (4.3.4.3.2; Benutzer, 2026-12-22). Der Mörtel hat
dieselben Beiwerte wie der Beton.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from typing import List, Optional

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import MM, N_PRO_MM2
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld
from opencivil.core.wert import Wert
from opencivil.nachweis import oertliche_pressung
from opencivil.nachweis.oertliche_pressung import Teilflaeche

REFERENZ_MOERTEL = "SIA 262:2025, 4.3.4.3.2"
REFERENZ_FUGE = "SIA 262:2025, 5.5.5.5"

#: Wie viel seiner Druckfestigkeit der Mörtel in einer Fuge trägt (4.3.4.3.2).
K_MOERTEL = 0.6

#: Wie dick eine Mörtelfuge höchstens sein soll, bezogen auf ihre Breite (5.5.5.5).
FUGE_BIS = 0.15

#: Unter diesem Abstand gelten zwei Masse als gleich, m.
TOLERANZ = 1e-9


def moertelfelder(hinweis: str) -> List[Feld]:
    """Die Vorgaben einer Mörtelfuge -- ``hinweis``, wie dick sie höchstens sein soll."""
    return [
        Feld("t_m", "t_m", MM, T("Dicke der Mörtelfuge"), 0, REFERENZ_FUGE,
             beschriftung=T("Mörtelfuge"), schritt=5, hinweis=hinweis),
        Feld("f_ckm", "f_{ck,m}", N_PRO_MM2, T("Druckfestigkeit des Mörtels, charakteristisch"), 0,
             REFERENZ_FUGE, beschriftung=T("Mörtelfestigkeit"), schritt=5,
             hinweis=T("Am Zylinder, aus dem Datenblatt; mindestens 20 N/mm²"))]


def moertelfestigkeit(e: Eingaben) -> float:
    """f_cd des Mörtels in N/m², wie beim Beton (SIA 262:2025, 2.4.2.3, 4.2.1.2)."""
    f_ck = e.g("f_ckm").si
    return min(1.0, (40e6 / f_ck) ** (1.0 / 3.0)) * e.g("eta_t_beton").si * f_ck / e.g("gamma_c_beton").si


def tragfaehig(e: Eingaben, k_c: float = 1.0) -> float:
    """Was unter der Fläche drücken darf, N/m²."""
    return min(k_c * e.g("f_cd_beton").si, K_MOERTEL * moertelfestigkeit(e))


def fugenhinweis(t_m: float, breite: float) -> List[str]:
    """Eine Fuge, die dicker ist, als die Norm empfiehlt."""
    bis = FUGE_BIS * breite
    if t_m <= bis + TOLERANZ:
        return []
    return [T("Eine Mörtelfuge soll höchstens 15 % ihrer Breite dick sein, hier {bis:.0f} mm ({stelle}).",
              bis=bis * 1e3, stelle=normstelle(REFERENZ_FUGE))]


def tragfaehig_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, f: float,
                         fl: Optional[Teilflaeche] = None, L: float = 0.0, belastet: str = "",
                         laenge: Optional[Wert] = None, querzug: str = T(
                             "Die Querzugkräfte unter der Stütze nehmen Querdruck oder Bewehrung auf, "
                             "wie 4.2.1.11 es verlangt.")) -> None:
    """
    Die Herleitung von :func:`tragfaehig`, ``f`` -- mit k_c, wo eine
    Teilfläche ``fl`` drückt, ``L`` die Seite des Betons längs ihrer ersten,
    ``laenge`` ihr Wert, wo er nicht die Vorgabe L ist.
    """
    zahlen, vorlage = {"f": e["f_cd_beton"]}, r"\min\left[@f;\ 0.6 \cdot @m\right]"
    if fl is not None:
        _, zahlen["k"] = oertliche_pressung.beiwert_schreiben(
            p, w, fl, seite=(laenge or e["L"]) if abs(fl.a - L) <= TOLERANZ else e["B"], h=e["H"], belastet=belastet)
        vorlage = r"\min\left[@k \cdot @f;\ 0.6 \cdot @m\right]"
        if fl.k_c > 1.0:
            p.annahme(querzug)
    zahlen["m"] = _moertel_schreiben(p, w, e)
    p.formel(w.spannung("f_Rd", "f_{Rd}", f, stellen=2), vorlage, zahlen,
             titel=(T("Was unter der Platte drücken darf: Beton oder Mörtel") if fl is not None else
                    T("Was unter dem Holz drücken darf: Beton oder Mörtel")),
             referenz=REFERENZ_MOERTEL, name=("Druckfestigkeit unter einer Fussplatte" if fl is not None else
                                              "Druckfestigkeit unter einer Schwelle"))


def _moertel_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben) -> Wert:
    zahlen = {k: e[n] for k, n in (("f", "f_ckm"), ("t", "eta_t_beton"), ("g", "gamma_c_beton"))}
    f_cdm = w.spannung("f_cdm", "f_{cd,m}", moertelfestigkeit(e), stellen=2)
    p.formel(f_cdm, r"\min\left[\left(\frac{40\,\mathrm{N}/\mathrm{mm}^{2}}{@f}\right)^{1/3};\ "
                    r"1.0\right] \cdot \frac{@t \cdot @f}{@g}", zahlen,
             titel=T("Druckfestigkeit des Mörtels, gerechnet wie Beton"),
             referenz="SIA 262:2025, 2.4.2.3, (2)", name="Druckfestigkeit eines Fugenmörtels")
    return f_cdm


def ueberstand_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, c: float, f: float,
                         titel: str) -> Wert:
    """Wie weit die Platte neben ihrer Stütze drückt (:func:`~opencivil.verbindungen.fuss.ueberstand`)."""
    wert = w.laenge("c", "c", c)
    p.formel(wert, r"@t \cdot \sqrt{\frac{@y}{3 \cdot @f}}",
             {"t": e["t"], "y": e["f_yd_blech"], "f": w.spannung("f_Rd", "f_{Rd}", f, stellen=2)},
             titel=titel, referenz="nach Vorgabe", name="Wirksamer Überstand eines Blechs")
    return wert
