"""
opencivil/web/werkstoffkurven.py -- die Spannung-Dehnung-Linie je Material, als JSON.

VERANTWORTUNG:
Was der Reiter «Diagramme» unter «Werkstoffgesetze» zeichnet: je Material
seine Linie, aus denselben Gesetzen, mit denen der Querschnitt rechnet --
gebaut an derselben Stelle (:func:`~opencivil.querschnitt.werkstoffe.stoffgesetz`),
in ‰ und N/mm². Welche Art welche Linie hat, steht in :data:`KURVEN` -- eine
neue Materialart ohne Linie faellt im Test auf, nicht erst beim Rechnen. Bis
2026-12-11 baute jede Linie ihr Gesetz aus Kennwerten, die sie selbst nannte.

Bis 2026-11-26 stand das in :mod:`opencivil.web.diagrammdaten`, das damit
an tausend Zeilen kam.
"""

from __future__ import annotations

from functools import partial
from typing import Callable, Dict, Optional

from opencivil.core.einheiten import N_PRO_MM2, PROMILLE
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T, normstelle
from opencivil.material.basis import Baustoff, Baustoffart
from opencivil.material.spannstahl import SPANNSTAHLSORTEN, Erzeugnisart
from opencivil.projekt import Aufbau
from opencivil.querschnitt.gesetzwahl import (
    Holzrechnung, Holzrechnungen, Rechenart, Rechenarten, Rechenwahl,
)
from opencivil.querschnitt.werkstoffe import kennwerte, stoffgesetz
from opencivil.querschnitt.werkstoffgesetz import BLOCKANTEIL, Betongesetz, Gesetz, Stahlgesetz
from opencivil.web.anzeige import zahl

#: Womit die Linien rechnen: mit Bemessungswerten, der Beton als Parabel
#: ohne Kriechen, das Holz linear -- dazu je eine zweite Linie: der Beton als
#: Spannungsblock, das Holz auf Druck elastisch-plastisch.
LINIE = Rechenwahl(arten=Rechenarten.alle(Rechenart.PARABEL))
BLOCK = Rechenwahl(arten=Rechenarten.alle(Rechenart.BLOCK))
PLASTISCH = Rechenwahl(holz=Holzrechnungen.alle(Holzrechnung.PLASTISCH))

#: Der Wert eines Kennwerts in SI -- ``None``, wo die Loesung ihn nicht hat.
Kennwert = Callable[[str], Optional[float]]


def werkstoffgesetze(aufbau: Aufbau, loesung: Loesung) -> dict:
    """
    Punktfolgen der Spannungs-Dehnungs-Beziehungen, je Material.

    Gerechnet wird mit denselben Gesetzen wie im Nachweis -- die Kurve zeigt
    also genau das, was der Querschnittsintegration zugrunde liegt, und nicht
    eine zweite, nachgebaute Fassung.

    Vorzeichen wie im ganzen Werkzeug: Zug positiv. Der Beton liegt damit im
    dritten Quadranten, der Stahl spannt sich ueber beide.

    Welche Kurve ein Material hat, sagt seine Art (:data:`KURVEN`); fehlt ein
    Kennwert in der Loesung, hat es noch keine. Bis 2026-11-26 galt alles,
    was nicht Beton war, als Betonstahl, und ein Baustahl fiel still weg,
    weil ihm dessen Kennwerte fehlten.

    Ausser Punkten und Marken kann eine Kurve einen ``hinweis`` tragen: was
    das Bild nicht zeigt -- beim Spannstahl der flachere Anstieg der Litzen --,
    und eine ``zweite`` Linie, die ein Schalter zeigt: beim Beton den
    Spannungsblock, beim Holz den Druck elastisch-plastisch.
    """
    ergebnis: Dict[str, dict] = {}

    for kennung, stoff in aufbau.baustoffe.items():
        def wert(kurzname: str, stoff: Baustoff = stoff) -> Optional[float]:
            eintrag = loesung.werte.get(stoff.id_von(kurzname))
            return eintrag.groesse.si if eintrag else None

        eintrag = KURVEN[stoff.art](stoff, wert)
        if eintrag:
            eintrag["name"] = stoff.name
            eintrag["art"] = stoff.art.value
            ergebnis[kennung] = eintrag
    return ergebnis


def _gesetz(stoff: Baustoff, wert: Kennwert, wahl: Rechenwahl = LINIE) -> Optional[Gesetz]:
    """
    Das Gesetz eines Materials, wie der Querschnitt es baut -- ``None``,
    solange einer seiner Kennwerte fehlt: dann hat es noch keine Linie.
    """
    werte = {rolle: wert(k) for rolle, k in kennwerte(stoff, wahl).items()}
    return None if None in werte.values() else stoffgesetz(stoff, werte, wahl)


def _betonkurve(stoff: Baustoff, wert: Kennwert, schritte: int = 80) -> Optional[dict]:
    """
    Parabel-Rechteck-Beziehung, von null bis zur Bruchdehnung -- mit
    Bemessungswerten, ohne Kriechen, gebaut wie in jeder Rechnung: der
    Beiwert aus ``E_cm`` (:meth:`Betongesetz.mit_modul`).
    """
    gesetz = _gesetz(stoff, wert)
    if gesetz is None:
        return None
    f_cd, eps_c1d, eps_c2d = gesetz.f_cd, gesetz.eps_c1d, gesetz.eps_c2d
    punkte = []
    for i in range(schritte + 1):
        eps = -eps_c2d * i / schritte
        punkte.append({"eps": zahl(eps, PROMILLE), "sigma": zahl(gesetz.spannung(eps), N_PRO_MM2)})

    return {
        "punkte": punkte,
        "x_titel": "ε [‰]",
        "y_titel": "σ [N/mm²]",
        "titel": T("Beton – Parabel-Rechteck-Beziehung"),
        "referenz": normstelle(Betongesetz.REFERENZ),
        "marken": [
            {"eps": zahl(-eps_c1d, PROMILLE), "sigma": zahl(-f_cd, N_PRO_MM2), "text": "ε_c1d"},
            {"eps": zahl(-eps_c2d, PROMILLE), "sigma": zahl(-f_cd, N_PRO_MM2), "text": "ε_c2d"},
        ],
        "zweite": _spannungsblock(stoff, wert),
    }


def _spannungsblock(stoff: Baustoff, wert: Kennwert) -> dict:
    """
    Der vereinfachte, rechteckige Spannungsverlauf.

    Unterhalb von ``(1 - 0.85) * eps_c2d`` wird keine Spannung angesetzt,
    darueber durchgehend ``f_cd``. Das ist dieselbe Vereinfachung, die auch der
    Handrechnung zugrunde liegt -- dort als Druckzone der Hoehe ``0.85 x``.
    Beide Bilder gehoeren zusammen, und genau deshalb steht die Stufe hier neben
    der Parabel: man sieht, was man aufgibt, wenn man von Hand rechnet.
    """
    block = _gesetz(stoff, wert, BLOCK)
    ecken = [
        (0.0, 0.0),
        (-block.eps_knick, 0.0),
        (-block.eps_knick, -block.f_cd),
        (-block.eps_c2d, -block.f_cd),
    ]
    return {
        "punkte": [{"eps": zahl(e, PROMILLE), "sigma": zahl(s, N_PRO_MM2)} for e, s in ecken],
        "titel": T("vereinfacht (Spannungsblock)"),
        "beschreibung": (
            T("σ = 0 bis {blockanteil:.2f}·ε_c2d, darüber f_cd. Entspricht der Druckzone "
              "{BLOCKANTEIL}·x der Handrechnung.",
              blockanteil=1 - BLOCKANTEIL, BLOCKANTEIL=BLOCKANTEIL)
        ),
    }


def _knickkurve(stoff: Baustoff, wert: Kennwert, *, titel: str,
                fliessen: str = "ε_yd") -> Optional[dict]:
    """
    Eine Linie ohne Verfestigung, aus ihrem Gesetz: der Betonstahl bilinear,
    auf Zug und Druck getrennt begrenzt; Baustahl und Profilblechstahl
    elastisch -- ideal plastisch, in Zug und Druck gleich, mit
    ``f_yd = f_y / gamma_M1`` und ``f_ypd = f_yp / gamma_ap``. Fuenf
    Eckpunkte genuegen -- dazwischen ist sie gerade, und mehr Punkte wuerden
    nur vortaeuschen, dass etwas gekruemmt waere.
    """
    gesetz: Optional[Stahlgesetz] = _gesetz(stoff, wert)
    if gesetz is None:
        return None
    f, f_druck, eps_ud = gesetz.f_yd, gesetz.f_yd_druck, gesetz.eps_ud
    eps_yd = gesetz.eps_yd
    ecken = [(-eps_ud, -f_druck), (-f_druck / gesetz.E_s, -f_druck), (0.0, 0.0), (eps_yd, f), (eps_ud, f)]
    return {
        "punkte": [{"eps": zahl(e, PROMILLE), "sigma": zahl(s, N_PRO_MM2)} for e, s in ecken],
        "x_titel": "ε [‰]",
        "y_titel": "σ [N/mm²]",
        "titel": titel,
        "referenz": normstelle(gesetz.REFERENZ),
        "marken": [
            {"eps": zahl(eps_yd, PROMILLE), "sigma": zahl(f, N_PRO_MM2), "text": fliessen},
            {"eps": zahl(eps_ud, PROMILLE), "sigma": zahl(f, N_PRO_MM2), "text": "ε_ud"},
        ],
    }


def _spannstahlkurve(stoff: Baustoff, wert: Kennwert) -> Optional[dict]:
    """
    Spannstahl: Figur 17, nur auf Zug -- mit dem Modul der Draehte und
    Staebe. Hat die Sorte auch Litzen (Tabelle 7), sagt der Hinweis, dass
    sie flacher ansteigen (195 statt 200 GPa) und wo sie zu fliessen beginnen.
    """
    gesetz, E_litze = _gesetz(stoff, wert), wert("E_p_litze")
    if gesetz is None or E_litze is None:
        return None
    E_p, f_pd, eps_ud = gesetz.E_p, gesetz.f_pd, gesetz.eps_ud
    ecken = [(0.0, 0.0), (gesetz.eps_pd, f_pd), (eps_ud, f_pd)]
    litzen = any(e.art is Erzeugnisart.LITZE for e in SPANNSTAHLSORTEN[stoff.sorte].erzeugnisse)
    return {
        "punkte": [{"eps": zahl(e, PROMILLE), "sigma": zahl(s, N_PRO_MM2)} for e, s in ecken],
        "x_titel": "ε [‰]",
        "y_titel": "σ [N/mm²]",
        "titel": T("Spannstahl – bilineare Beziehung"),
        "referenz": normstelle(gesetz.REFERENZ),
        "marken": [
            {"eps": zahl(gesetz.eps_pd, PROMILLE), "sigma": zahl(f_pd, N_PRO_MM2), "text": "ε_pd"},
            {"eps": zahl(eps_ud, PROMILLE), "sigma": zahl(f_pd, N_PRO_MM2), "text": "ε_ud"},
        ],
        "hinweis": (T("Gezeichnet für Drähte und Stäbe, E_p = {E_p:.0f} N/mm². Litzen steigen "
                      "mit E_p = {E_litze:.0f} N/mm² flacher an und fliessen ab ε_pd = "
                      "{eps_litze:.2f} ‰ statt {eps_pd:.2f} ‰ (SIA 262:2025, 3.3.2.4).",
                      E_p=zahl(E_p, N_PRO_MM2), E_litze=zahl(E_litze, N_PRO_MM2),
                      eps_litze=zahl(f_pd / E_litze, PROMILLE),
                      eps_pd=zahl(gesetz.eps_pd, PROMILLE))
                    if litzen else ""),
    }


def _holzkurve(stoff: Baustoff, wert: Kennwert) -> Optional[dict]:
    """
    Holz: linear bis zum Bruch, auf Zug wie auf Druck (SIA 265:2012,
    3.1.2.1) -- und als zweite Linie der Druck elastisch-plastisch (3.1.2.2),
    bis zur Grenzstauchung nach Vorgabe.
    """
    linear, plastisch = _gesetz(stoff, wert), _gesetz(stoff, wert, PLASTISCH)
    if linear is None:
        return None
    f_t, f_c = linear.f_t, linear.f_c

    def linie(ecken):
        return [{"eps": zahl(e, PROMILLE), "sigma": zahl(s, N_PRO_MM2)} for e, s in ecken]

    return {
        "punkte": linie([(-linear.eps_c, -f_c), (0.0, 0.0), (linear.eps_t, f_t)]),
        "x_titel": "ε [‰]",
        "y_titel": "σ [N/mm²]",
        "titel": T("Holz – linear bis zum Bruch"),
        "referenz": normstelle(linear.REFERENZ),
        "marken": [
            {"eps": zahl(linear.eps_t, PROMILLE), "sigma": zahl(f_t, N_PRO_MM2), "text": "ε_t,0,d"},
            {"eps": zahl(-linear.eps_c, PROMILLE), "sigma": zahl(-f_c, N_PRO_MM2), "text": "ε_c,0,d"},
        ],
        "zweite": {
            "punkte": linie([(-plastisch.eps_cu, -f_c), (-plastisch.eps_c, -f_c), (0.0, 0.0),
                             (plastisch.eps_t, f_t)]),
            "titel": T("auf Druck elastisch-plastisch"),
            "beschreibung": T("Wo das Bauteil plastisch stauchen kann ({referenz}): bei f_c,0,d "
                              "waagrecht bis ε_cu = {eps_cu:.2f} ‰.", referenz=normstelle(plastisch.REFERENZ),
                              eps_cu=zahl(plastisch.eps_cu, PROMILLE)),
        },
    }


#: Je Materialart ihre Spannung-Dehnung-Linie, aus dem Material und den
#: Kennwerten einer Loesung: wo es eines gibt, ein Gesetz des Querschnitts.
#: Beim Spannstahl sagt die Sorte, ob es Litzen gibt. Eine Fluessigkeit
#: traegt nichts und hat keine; ein Mauerwerk auch nicht -- SIA 266:2015
#: nennt fuer seine Nachweise keine Linie --, ein Boden ebenso wenig.
KURVEN: Dict[Baustoffart, Callable[[Baustoff, Kennwert], Optional[dict]]] = {
    Baustoffart.BETON: _betonkurve,
    Baustoffart.BETONSTAHL: partial(_knickkurve, titel=T("Betonstahl – bilineare Beziehung")),
    Baustoffart.BAUSTAHL: partial(_knickkurve, titel=T("Baustahl – elastisch-plastisch")),
    Baustoffart.SPANNSTAHL: _spannstahlkurve,
    Baustoffart.HOLZ: _holzkurve,
    Baustoffart.PROFILBLECH: partial(_knickkurve, titel=T("Profilblechstahl – elastisch-plastisch"),
                                     fliessen="ε_ypd"),
    Baustoffart.FLUESSIGKEIT: lambda stoff, wert: None,
    Baustoffart.MAUERWERK: lambda stoff, wert: None,
    Baustoffart.BODEN: lambda stoff, wert: None,
}
