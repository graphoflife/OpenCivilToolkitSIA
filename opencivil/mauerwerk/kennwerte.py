"""
opencivil/mauerwerk/kennwerte.py -- mit welchen Werten ihres Mauerwerks eine Wand rechnet.

VERANTWORTUNG:
Die eine Regel, wie die Wahl der Wand die Bemessungswerte ihres Mauerwerks
ändert (:func:`wandwerte`): im Verband gelten alle Werte der Tabelle 7 und
der Gl. (3) mal 0.85 (SIA 266:2015, 4.2.1.1) -- f_xd, f_yd, E_xd und G_d;
μ_d nicht, es steht nicht dort (4.2.1.3). Sind die Stossfugen vollfugig
vermauert, gilt f_yd dieser Zeile der Tabelle 7. Für den Gebrauch rechnet
die Wand mit den kennzeichnenden Moduln E_xk und G_k und dem Endkriechwert
φ (4.2.2.1); im Verband auch die Moduln mal 0.85, wie E_xd und G_d -- nach
Vorgabe, nicht nachgeschlagen: 4.2.1.1 nennt nur die Bemessungswerte. Dazu,
was deklariertes Mauerwerk mindestens haben muss (:func:`unter_mindestwerten`, 3.1.3.1) --
gemessen an den Werten, mit denen die Wand rechnet, also auch an
abweichenden oder überschriebenen eines Standardmauerwerks.

EINHEITEN:
Wie im Material: Festigkeiten und Moduln in N/mm², μ_d ohne Einheit.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Mapping, Tuple

from opencivil.core.sprache import T, normstelle
from opencivil.material.mauerwerk import MINDESTWERTE, REFERENZ_MINDESTWERTE, VERBAND
from opencivil.stabwerk.system import Meldung

#: Wo die Regel des Verbands steht.
REFERENZ_VERBAND = "SIA 266:2015, 4.2.1.1"

#: Was die Wand von ihrem Mauerwerk liest: die Bemessungswerte, die Werte des
#: Gebrauchs und die kennzeichnenden Werte, die deklariertes Mauerwerk
#: mindestens haben muss -- E_xk ist beides.
GELESEN = ("f_xd", "f_yd", "f_yd_v", "E_xd", "G_d", "mu_d", "G_k", "phi",
           *(k for k, _, _ in MINDESTWERTE))

#: Die Zeilen der Tabelle ihrer Werte, je mit Zeichen und Stellen -- über den
#: Nachweisen (:mod:`.uebersicht`) wie in der Herleitung: die Bemessungswerte
#: und, wo die Wand im Gebrauch rechnet, die Werte dazu (:func:`tabellenwerte`).
BEMESSUNGSWERTE = (("f_xd", "f_{xd}", 2), ("f_yd", "f_{yd}", 2), ("E_xd", "E_{xd}", 0),
                   ("G_d", "G_d", 0), ("mu_d", r"\mu_d", 2))
GEBRAUCHSWERTE = (("E_xk", "E_{xk}", 0), ("G_k", "G_k", 0), ("phi", r"\varphi", 1))

#: Was der Faktor des Verbands nicht trifft.
OHNE_FAKTOR = ("mu_d", "phi")


def tabellenwerte(gebrauch: bool) -> Tuple[Tuple[str, str, int], ...]:
    """Die Zeilen der Tabelle: die Bemessungswerte, mit ``gebrauch`` auch die des Gebrauchs."""
    return BEMESSUNGSWERTE + (GEBRAUCHSWERTE if gebrauch else ())


def wertetitel(gebrauch: bool) -> str:
    """Wie die Tabelle heisst -- mit ``gebrauch`` nennt sie die Werte des Gebrauchs."""
    return (T("Bemessungswerte, für den Gebrauch die kennzeichnenden Moduln und φ") if gebrauch
            else T("Bemessungswerte"))


@dataclass(frozen=True)
class Wandwerte:
    """
    Die Werte, mit denen eine Wand rechnet: die Bemessungswerte und die des
    Gebrauchs -- in N/mm², ``mu_d`` und ``phi`` ohne Einheit.
    """

    faktor: float
    """0.85 im Verband, sonst 1."""

    f_xd: float
    f_yd: float
    """Wie die Stossfugen vermauert sind: nicht vollfugig oder vollfugig."""

    E_xd: float
    G_d: float
    mu_d: float
    E_xk: float
    """Für den Gebrauch, wie G_k."""

    G_k: float
    phi: float
    """Der Endkriechwert, ohne Einheit."""


def quelle(kurz: str, vollfugig: bool) -> str:
    """Aus welchem Wert des Mauerwerks der Wert ``kurz`` kommt: vollfugig f_yd aus f_yd_v."""
    return "f_yd_v" if kurz == "f_yd" and vollfugig else kurz


def wandwerte(werte: Mapping[str, float], verband: bool, vollfugig: bool) -> Wandwerte:
    """Siehe Dateikopf -- ``werte`` je Kurzname des Materials seine Zahl."""
    k = VERBAND if verband else 1.0
    return Wandwerte(faktor=k, f_xd=k * werte["f_xd"], f_yd=k * werte[quelle("f_yd", vollfugig)],
                     E_xd=k * werte["E_xd"], G_d=k * werte["G_d"], mu_d=werte["mu_d"],
                     E_xk=k * werte["E_xk"], G_k=k * werte["G_k"], phi=werte["phi"])


def unter_mindestwerten(werte: Mapping[str, float], name: str) -> List[Meldung]:
    """
    Je kennzeichnender Wert unter dem Mindestwert deklarierten Mauerwerks
    eine rote Meldung -- ``name`` ist der des Mauerwerks.
    """
    return [Meldung(T("Das Mauerwerk «{name}» hat {kurz} = {werte_kurz:g} N/mm² – "
                      "{REFERENZ_MINDESTWERTE} verlangt mindestens {mindest:g} N/mm².",
                      name=name, kurz=kurz, werte_kurz=werte[kurz],
                      REFERENZ_MINDESTWERTE=normstelle(REFERENZ_MINDESTWERTE),
                      mindest=mindest))
            for kurz, _, mindest in MINDESTWERTE if werte[kurz] < mindest]
