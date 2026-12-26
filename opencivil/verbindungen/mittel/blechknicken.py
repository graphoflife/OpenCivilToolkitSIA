"""
opencivil/verbindungen/mittel/blechknicken.py -- bei welcher Spannung ein gedrücktes Blech knickt.

VERANTWORTUNG:
Ein Streifen Blech zwischen zwei Halten als Druckstab, SIA 263:2013, 4.5.1:
die bezogene Schlankheit aus Knicklänge und Dicke, die Abminderung nach der
Kurve c des Vollquerschnitts und die Druckspannung, die bleibt. Wie lang der
Streifen ist und wie seine Enden gehalten sind, weiss, wer fragt.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math

from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.stahlbau.stabilitaet import ALPHA_K, LAMBDA_0_KNICKEN, abminderung


def _schlankheit(L_K: float, t: float, f_y: float, E: float) -> float:
    return L_K * math.sqrt(12.0) / (math.pi * t) * math.sqrt(f_y / E)


def _chi(lam: float) -> float:
    return abminderung(lam, ALPHA_K["c"], LAMBDA_0_KNICKEN)[1]


def knickspannung(*, L_K: float, t: float, f_y: float, E: float, f_yd: float) -> float:
    """Die Spannung, bei der ein Streifen der Dicke ``t`` knickt."""
    return _chi(_schlankheit(L_K, t, f_y, E)) * f_yd


def knickspannung_schreiben(p: Protokoll, w: Zwischenwerte, *, L_K: Wert, t: Wert, f_y: Wert, E: Wert, f_yd: Wert,
                            kurz: str) -> Wert:
    """``σ_Rd = χ · f_yd`` eines Streifens der Dicke ``t``; ``kurz`` steht im Index seiner Zeichen."""
    lam_si = _schlankheit(L_K.groesse.si, t.groesse.si, f_y.groesse.si, E.groesse.si)
    lam = w.zahl(f"lam_{kurz}", rf"\bar\lambda_{{{kurz}}}", lam_si)
    p.formel(lam, r"\frac{\sqrt{12} \cdot @L}{\pi \cdot @t} \cdot \sqrt{\frac{@f}{@E}}",
             {"L": L_K, "t": t, "f": f_y, "E": E}, titel=T("Bezogene Schlankheit des Blechs quer zu seiner Ebene"),
             referenz="SIA 263:2013, 4.5.1.3, (7)", name="Bezogene Schlankheit eines Blechs")
    chi = w.zahl(f"chi_{kurz}", rf"\chi_{{{kurz}}}", _chi(lam_si))
    p.wert(chi, titel=T("Abminderung nach der Knickspannungskurve c"),
           referenz="SIA 263:2013, 4.5.1.4, (8); Tabelle 8")
    sigma_Rd = w.spannung(f"sigma_{kurz}_Rd", rf"\sigma_{{{kurz},Rd}}", chi.groesse.si * f_yd.groesse.si, stellen=1)
    p.formel(sigma_Rd, r"@x \cdot @f", {"x": chi, "f": f_yd}, titel=T("Druckspannung, bei der es knickt"),
             referenz="SIA 263:2013, 4.5.1.3, (7)", name="Knickspannung eines Blechs")
    return sigma_Rd
