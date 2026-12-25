"""
opencivil/verbindungen/mittel/krafteinleitung.py -- eine Kraft, die durch einen Flansch in den Steg geht.

VERANTWORTUNG:
Was Steg und Anschlussteil ohne Rippe tragen (SIA 263:2013, 4.6.2 und 4.6.3):
die Breite, auf die sich die Kraft im Flansch verteilt, (14), und wann der
Steg unter Druck ausweicht, (15). Dazu ein Rippenpaar mit dem Stück Steg, das
mit ihm knickt (4.6.5).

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
from typing import NamedTuple

from opencivil.stahlbau.stabilitaet import ALPHA_K, LAMBDA_0_KNICKEN, abminderung

REFERENZ_BREITE = "SIA 263:2013, 4.6.2.1, Figur 10"
REFERENZ_FESTIGKEIT = "SIA 263:2013, 4.6.2.1, (14)"
REFERENZ_STABILITAET = "SIA 263:2013, 4.6.3.1, (15)"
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
