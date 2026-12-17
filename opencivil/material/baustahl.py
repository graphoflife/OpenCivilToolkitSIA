"""
opencivil/material/baustahl.py -- Baustahl nach SIA 263:2013.

VERANTWORTUNG:
Sortentabelle und Kennwerte fuer Baustahl, aufgebaut wie Beton und
Betonstahl (:mod:`opencivil.material.basis`): jeder Kennwert ist eine eigene,
einzeln ueberschreibbare Berechnung.

DIE SORTENTABELLE:
SIA 263:2013, 3.2.2.3, Tabelle 1 nennt fuer S235, S275, S355 und S460 die
Streckgrenze, die Fliessschubspannung und die Zugfestigkeit, je fuer Dicken
bis 40 mm und fuer 40 mm < t ≤ 100 mm. Beide Spalten stehen als Kennwerte da;
welche gilt, haengt an der Dicke des Erzeugnisses, nicht am Material. Am
2026-11-15 gegen die gedruckte Tabelle geprueft.

DIE NORMVORGABEN:
Dichte, Elastizitaetsmodul, Schubmodul und Querdehnungszahl stehen in
3.2.2.1, die Widerstandsbeiwerte in 4.1.3. Die Waermedehnzahl (3.2.2.2) fehlt
noch: das Werkzeug kennt keine Temperatur als Einheit, und keine Rechnung
braucht sie.

DAS GESETZ:
Fuer die Spannung-Dehnung-Linie (:class:`~opencivil.querschnitt.werkstoffgesetz.Baustahlgesetz`)
kommen der Bemessungswert der Streckgrenze ``f_yd = f_y / gamma_M1`` (4.1.1,
Gleichung (1), mit 4.1.3) und eine Grenzdehnung dazu. Die Norm nennt keine
Linie und keine Grenzdehnung; nach Vorgabe, nicht nachgeschlagen, endet sie
bei :data:`DUKTILITAET` mal der Fliessdehnung -- so viel verlangt 3.2.2.4
mindestens, wo plastisch gerechnet wird, und die Sorten der Tabelle 1
erfuellen es.

EIGENSTAENDIG NUTZBAR::

    from opencivil.core.rechenwerk import Rechenwerk
    from opencivil.material.baustahl import baustahl

    werk = Rechenwerk()
    s355 = baustahl("S355").ins_rechenwerk(werk)
    print(werk.loese(s355.id_von("eps_y")).wert(s355.id_von("eps_y")))
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from functools import partial
from typing import Any, Dict

from opencivil.core.einheiten import EINHEITSLOS, KG_PRO_M3, N_PRO_MM2, PROMILLE, Groesse
from opencivil.core.sprache import T
from opencivil.material.basis import (
    Baustoff, Baustoffart, KennwertVorlage, Sorte, erzeuge, tabellenwert,
)
from opencivil.material.betonstahl import FLIESSDEHNUNG

#: Wo die Sortentabelle steht -- jeder Wert aus ihr nennt diese Stelle.
TABELLE_1 = "SIA 263:2013, 3.2.2.3, Tabelle 1"


@dataclass(frozen=True)
class Baustahlsorte(Sorte):
    """Eine Zeile von Tabelle 1, in N/mm² -- links bis 40 mm Dicke, rechts darueber."""

    f_y: float
    tau_y: float
    f_u: float
    f_y_dick: float
    tau_y_dick: float
    f_u_dick: float

    def werte(self) -> Dict[str, Groesse]:
        return {kurz: Groesse(zahl, N_PRO_MM2) for kurz, zahl in asdict(self).items()}


#: Baustahlsorten nach SIA 263:2013, Tabelle 1.
BAUSTAHLSORTEN: Dict[str, Baustahlsorte] = {
    "S235": Baustahlsorte(235.0, 135.0, 360.0, 215.0, 124.0, 340.0),
    "S275": Baustahlsorte(275.0, 160.0, 430.0, 255.0, 147.0, 410.0),
    "S355": Baustahlsorte(355.0, 205.0, 510.0, 335.0, 193.0, 490.0),
    "S460": Baustahlsorte(460.0, 265.0, 550.0, 430.0, 248.0, 530.0),
}

#: Womit ein neuer Baustahl anfaengt: die Folge der Tabelle.
ERSTER_BAUSTAHL = "S235"


# ===========================================================================
# Kennwerte
# ===========================================================================


_tabellenwert = partial(tabellenwert, referenz=TABELLE_1, stellen=0)


#: Was ueber 40 mm Dicke gilt, steht unter demselben Zeichen mit ``t>40`` oben.
DICK = T("für 40 mm < t ≤ 100 mm")

#: Ab welcher Dicke die rechte Spalte von Tabelle 1 gilt, in mm. Welche Dicke
#: ein gezeichnetes Teil hat, sagt
#: :attr:`~opencivil.querschnitt.analyse.Flaechenteil.dicke`.
DICK_AB = 40.0

#: Wie viele Fliessdehnungen weit die Linie reicht: das Verhaeltnis von
#: Bruch- zu Fliessdehnung, das SIA 263:2013, 3.2.2.4 fuer die plastischen
#: Verfahren mindestens verlangt -- als Grenzdehnung nach Vorgabe, nicht
#: nachgeschlagen.
DUKTILITAET = 15.0

BAUSTAHL_VORLAGEN: tuple[KennwertVorlage, ...] = (
    # -- Eingaben aus der Sortentabelle ------------------------------------
    _tabellenwert("f_y", "f_y", T("Streckgrenze")),
    _tabellenwert("tau_y", r"\tau_y", T("Fliessschubspannung")),
    _tabellenwert("f_u", "f_u", T("Zugfestigkeit")),
    _tabellenwert("f_y_dick", "f_y^{t>40}", T("Streckgrenze {DICK}", DICK=DICK)),
    _tabellenwert("tau_y_dick", r"\tau_y^{t>40}", T("Fliessschubspannung {DICK}", DICK=DICK)),
    _tabellenwert("f_u_dick", "f_u^{t>40}", T("Zugfestigkeit {DICK}", DICK=DICK)),
    # -- Normvorgaben -------------------------------------------------------
    KennwertVorlage(
        kurzname="E_a",
        symbol="E_a",
        einheit=N_PRO_MM2,
        beschreibung=T("Elastizitätsmodul des Baustahls"),
        referenz="SIA 263:2013, 3.2.2.1",
        stellen=0,
        festwert=Groesse(210000, N_PRO_MM2),
    ),
    KennwertVorlage(
        kurzname="G_a",
        symbol="G_a",
        einheit=N_PRO_MM2,
        beschreibung=T("Schubmodul des Baustahls"),
        referenz="SIA 263:2013, 3.2.2.1",
        stellen=0,
        festwert=Groesse(81000, N_PRO_MM2),
    ),
    KennwertVorlage(
        kurzname="nu_a",
        symbol=r"\nu_a",
        beschreibung=T("Querdehnungszahl des Baustahls"),
        referenz="SIA 263:2013, 3.2.2.1",
        stellen=1,
        festwert=Groesse(0.3, EINHEITSLOS),
    ),
    KennwertVorlage(
        kurzname="rho_a",
        symbol=r"\rho_a",
        einheit=KG_PRO_M3,
        beschreibung=T("Dichte des Baustahls"),
        referenz="SIA 263:2013, 3.2.2.1",
        stellen=0,
        festwert=Groesse(7850, KG_PRO_M3),
    ),
    KennwertVorlage(
        kurzname="gamma_M1",
        symbol=r"\gamma_{M1}",
        beschreibung=T("Widerstandsbeiwert für Festigkeits- und Stabilitätsnachweise"),
        referenz="SIA 263:2013, 4.1.3",
        stellen=2,
        festwert=Groesse(1.05, EINHEITSLOS),
    ),
    KennwertVorlage(
        kurzname="gamma_M2",
        symbol=r"\gamma_{M2}",
        beschreibung=T("Widerstandsbeiwert für Verbindungsmittel und Nettoquerschnitt"),
        referenz="SIA 263:2013, 4.1.3",
        stellen=2,
        festwert=Groesse(1.25, EINHEITSLOS),
    ),
    # -- Abgeleitete Kennwerte ---------------------------------------------
    KennwertVorlage(
        kurzname="eps_y",
        symbol=r"\varepsilon_y",
        einheit=PROMILLE,
        beschreibung=T("Fliessdehnung des Baustahls"),
        referenz="SIA 263:2013, 3.2.2.4",
        name=FLIESSDEHNUNG,
        stellen=2,
        eingaben=("f_y", "E_a"),
        vorlage_latex=r"\frac{@f_y}{@E_a}",
        funktion=lambda f_y, E_a: f_y / E_a,
    ),
    KennwertVorlage(
        kurzname="f_yd",
        symbol="f_{yd}",
        einheit=N_PRO_MM2,
        beschreibung=T("Bemessungswert der Streckgrenze"),
        referenz="SIA 263:2013, 4.1.1, (1); 4.1.3",
        stellen=0,
        eingaben=("f_y", "gamma_M1"),
        vorlage_latex=r"\frac{@f_y}{@gamma_M1}",
        funktion=lambda f_y, gamma_M1: f_y / gamma_M1,
    ),
    KennwertVorlage(
        kurzname="eps_ud",
        symbol=r"\varepsilon_{ud}",
        einheit=PROMILLE,
        beschreibung=T("Grenzdehnung des Baustahls"),
        referenz="SIA 263:2013, 3.2.2.4; als Grenzdehnung nach Vorgabe",
        stellen=1,
        eingaben=("eps_y",),
        vorlage_latex=rf"{DUKTILITAET:g} \cdot @eps_y",
        funktion=lambda eps_y: DUKTILITAET * eps_y,
        begruendung=T("Nach Vorgabe, nicht nachgeschlagen: die Norm nennt keine Grenzdehnung. "
                      "Die Linie endet bei {duktilitaet:g} Fliessdehnungen – so weit dehnen sich "
                      "die Sorten der Tabelle 1 nach 3.2.2.4 mindestens.", duktilitaet=DUKTILITAET),
    ),
)


# ===========================================================================
# Erzeugung
# ===========================================================================


def baustahl(sorte: str = ERSTER_BAUSTAHL, **angaben: Any) -> Baustoff:
    """
    Ein Baustahl aus :data:`BAUSTAHLSORTEN`, etwa ``'S355'`` -- Name, Namensraum,
    Abweichungen und Index wie bei :func:`~opencivil.material.basis.erzeuge`.
    """
    return erzeuge(Baustoffart.BAUSTAHL, BAUSTAHLSORTEN, BAUSTAHL_VORLAGEN, sorte, **angaben)
