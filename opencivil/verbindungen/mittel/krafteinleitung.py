"""
opencivil/verbindungen/mittel/krafteinleitung.py -- eine Kraft, die durch einen Flansch in den Steg geht.

VERANTWORTUNG:
Was Steg und Anschlussteil ohne Rippe tragen (SIA 263:2013, 4.6.2 und 4.6.3):
die Breite, auf die sich die Kraft im Flansch verteilt, (14), und wann der
Steg unter Druck ausweicht, mit der Herleitung davon: von einer Seite (15), von
beiden (16). Dazu ein Rippenpaar mit dem Stück Steg, das mit ihm knickt (4.6.5).

AM ENDE DES PROFILS:
Die Breite endet dort, wo das Profil endet, und (15) gilt am Ende halb, ab der
halben Profilhöhe ganz, dazwischen linear (4.6.3.2).

NACH VORGABE, NICHT NACHGESCHLAGEN:
Das Rippenpaar knickt nach der Kurve c, wie ein Vollquerschnitt.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import Dict, NamedTuple, Optional, Tuple

from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.stahlbau.stabilitaet import ALPHA_K, LAMBDA_0_KNICKEN, abminderung

REFERENZ_BREITE = "SIA 263:2013, 4.6.2.1, Figur 10"
REFERENZ_FESTIGKEIT = "SIA 263:2013, 4.6.2.1, (14)"
REFERENZ_STABILITAET = "SIA 263:2013, 4.6.3.1, (15)"
REFERENZ_BEIDSEITIG = "SIA 263:2013, 4.6.3.1, (16)"
REFERENZ_BEIWERTE = "SIA 263:2013, 4.6.3.1"
REFERENZ_ENDE = "SIA 263:2013, 4.6.3.2"
REFERENZ_RIPPE = "SIA 263:2013, 4.6.5.2"

#: Wie viel Steg mit einem Rippenpaar knickt, als Vielfaches seiner Dicke: im Profil und an seinem Ende.
STREIFEN, STREIFEN_AM_ENDE = 25.0, 12.0

#: Die kleinste Knicklänge einer Rippe, bezogen auf h − t_f (4.6.5.2).
KNICKLAENGE = 0.75


def breite(s_s: float, t_f: float, frei: float = math.inf) -> float:
    """
    Auf welche Breite sich eine Kraft unter dem Flansch verteilt, 1:5 nach
    beiden Seiten -- ``frei`` ist, wie weit das Profil auf einer Seite noch geht.
    """
    return s_s + 5.0 * t_f + min(5.0 * t_f, frei)


class Ausweichen(NamedTuple):
    """Wann der Steg unter einer einseitigen Druckkraft ausweicht, (15), mit seinen Beiwerten."""

    beta_1: float
    beta_2: float
    beta_3: float
    beta_4: float
    ende: float
    """Eins, am Ende des Profils ein halb."""

    F: float
    """Der Bemessungswert, N."""


def ausweichen(*, s_s: float, t_w: float, t_f: float, h: float, b: float, f_y: float, E: float,
               gamma_M1: float, eta: float, vom_ende: float = math.inf) -> Ausweichen:
    """
    (15) am Profil ``h``, ``b``, ``t_w``, ``t_f`` -- ``eta`` ist seine
    Längsdruckspannung am Flansch als Teil von f_y/γ_M1, ``vom_ende``, wie weit
    die Kraft vor seinem Ende steht.
    """
    beta = (min(1.25, (b / 2.0 / (5.0 * t_f)) ** 0.25), max(1.0, math.sqrt(60.0 * t_w / (h - t_f))),
            min(1.5, 1.0 + s_s / (h - t_f)), min(1.0, 1.5 - eta))
    ende = min(1.0, 0.5 + vom_ende / h)
    F = 0.5 * t_w ** 2 * f_y * math.sqrt(E / f_y * t_f / t_w) * math.prod(beta) * ende / gamma_M1
    return Ausweichen(*beta, ende, F)


def beidseitig(frei: Ausweichen, *, t_w: float, t_f: float, h: float, f_y: float, E: float,
               gamma_M1: float) -> float:
    """(16): wann derselbe Steg ausweicht, wenn von beiden Seiten gleich viel drückt, N."""
    return (3.0 * t_w ** 2 * f_y * math.sqrt(E * t_f / (f_y * (h - t_f))) * frei.beta_1 * frei.beta_3
            * frei.beta_4 * frei.ende / gamma_M1)


def ausweichen_schreiben(p: Protokoll, w: Zwischenwerte, frei: Ausweichen, *, F: Wert, ende: Tuple[str, str],
                         s_s: Wert, t_w: Wert, t_f: Wert, h: Wert, b: Wert, f_y: Wert, E: Wert, gamma_M1: Wert,
                         titel: str, titel_ende: str, eta: Optional[Wert] = None, titel_eta: str = "",
                         kurz: str = "") -> Dict[str, Wert]:
    """
    Die Herleitung von :func:`ausweichen`: ``F`` ist ihr Ergebnis, ``ende``
    Name und Zeichen des Teils, der am Ende des Profils gilt. Ohne ``eta`` hat
    das Profil keine Längsspannung, und β₄ entfällt. ``kurz`` hält die Beiwerte
    mehrerer Stellen auseinander. Zurück kommt, woraus sie rechnet.
    """
    masse = {"b": b, "t": t_f, "w": t_w, "h": h, "s": s_s}
    zeilen = [(r"\min\left[\sqrt[4]{\frac{@b / 2}{5 \cdot @t}};\ 1.25\right]", "bt",
               T("Beiwert für die Schlankheit des Flanschs"), "Beiwert β₁ einer Krafteinleitung"),
              (r"\max\left[\sqrt{\frac{60 \cdot @w}{@h - @t}};\ 1\right]", "wht",
               T("Beiwert für die Schlankheit des Stegs"), "Beiwert β₂ einer Krafteinleitung"),
              (r"\min\left[1 + \frac{@s}{@h - @t};\ 1.5\right]", "sht",
               T("Beiwert für die Länge, auf der die Kraft angreift"), "Beiwert β₃ einer Krafteinleitung")]
    if eta is not None:
        masse["e"] = eta
        zeilen.append((r"\min\left[1.5 - @e;\ 1\right]", "e", titel_eta, "Beiwert β₄ einer Krafteinleitung"))
    werte = {"w": t_w, "f": f_y, "E": E, "t": t_f, "g": gamma_M1}
    vorlage = (r"\frac{0.5 \cdot \left(@w\right)^{2} \cdot @f}{@g} \cdot \sqrt{\frac{@E}{@f} \cdot "
               r"\frac{@t}{@w}}")
    for nummer, (formel, zeichen, was, name) in enumerate(zeilen, 1):
        wert = werte[f"b{nummer}"] = w.zahl(f"beta_{nummer}{kurz}", rf"\beta_{nummer}", frei[nummer - 1])
        p.formel(wert, formel, {z: masse[z] for z in zeichen}, titel=was, referenz=REFERENZ_BEIWERTE, name=name)
        vorlage += rf" \cdot @b{nummer}"
    name = "Krafteinleitung, bis der Steg ausweicht"
    if frei.ende < 1.0:
        werte["k"] = w.zahl(*ende, frei.ende)
        p.wert(werte["k"], titel=titel_ende, referenz=REFERENZ_ENDE)
        vorlage, name = vorlage + r" \cdot @k", "Krafteinleitung am Ende eines Profils"
    p.formel(F, vorlage, werte, titel=titel, referenz=REFERENZ_STABILITAET, name=name)
    return werte


def beidseitig_schreiben(p: Protokoll, werte: Dict[str, Wert], *, F: Wert, h: Wert, titel: str) -> None:
    """Die Herleitung von :func:`beidseitig` nach der von (15), deren ``werte`` sie braucht."""
    p.formel(F, r"\frac{3 \cdot \left(@w\right)^{2} \cdot @f}{@g} \cdot \sqrt{\frac{@E \cdot @t}{@f \cdot "
                r"\left(@h - @t\right)}} \cdot " + r" \cdot ".join(f"@{z}" for z in ("b1", "b3", "b4", "k")
                                                                     if z in werte),
             {**{z: x for z, x in werte.items() if z != "b2"}, "h": h}, titel=titel, referenz=REFERENZ_BEIDSEITIG,
             name="Krafteinleitung von beiden Seiten" + (" am Ende eines Profils" if "k" in werte else ""))


class Rippenknicken(NamedTuple):
    """Ein Rippenpaar mit seinem Stück Steg, als Stab quer zum Steg."""

    streifen: float
    A: float
    I: float
    L_K: float
    lam: float
    chi: float
    N: float
    """Der Bemessungswert, N."""


def rippenknicken(*, b_R: float, t_R: float, t_w: float, streifen: float, hoehe: float, f_y: float,
                  E: float, gamma_M1: float) -> Rippenknicken:
    """Zwei Rippen ``b_R`` × ``t_R`` beidseits eines Stegs, über ``hoehe`` = h − t_f."""
    A = 2.0 * b_R * t_R + streifen * t_w
    I = (t_R * (2.0 * b_R + t_w) ** 3 + max(0.0, streifen - t_R) * t_w ** 3) / 12.0
    L_K = KNICKLAENGE * hoehe
    lam = L_K / (math.pi * math.sqrt(I / A)) * math.sqrt(f_y / E)
    _, chi = abminderung(lam, ALPHA_K["c"], LAMBDA_0_KNICKEN)
    return Rippenknicken(streifen, A, I, L_K, lam, chi, chi * A * f_y / gamma_M1)
