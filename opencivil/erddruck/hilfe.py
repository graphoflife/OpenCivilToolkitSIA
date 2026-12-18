"""
opencivil/erddruck/hilfe.py -- was hinter dem Fragezeichen eines Erddrucks steht.

VERANTWORTUNG:
Die Hilfe je Kapitel der Maske eines Erddrucks -- Wand, Gelände und
Auflast, Schichten, Grundwasser, Erddruck, Bemessung --, je mit ihren
Zeilen und, wo es eine gibt, der Formel. Die Seite zeigt sie nur
(web/js/erddruck.js, ``katalog.erddruck.hilfe``), wie beim Pfahl.

EINE STELLE:
Jede Zahl darin ist die Konstante, mit der der Kern rechnet, jeder Verweis
der aus :mod:`opencivil.geotechnik.erddruck` oder
:mod:`opencivil.erddruck.wand`.
"""

from __future__ import annotations

from typing import Dict

from opencivil.core.sprache import T
from opencivil.erddruck import wand
from opencivil.geotechnik import erddruck as regeln

#: Was ein Kapitel zeigt: ``zeilen`` je Zeichen und Satz, dazu ``formel``.
HILFE: Dict[str, dict] = {
    "wand": {
        "zeilen": [
            ["H", T("lotrecht vom Kopf bis zum Fuss; gerechnet wird je Meter Wand")],
            ["α", T("gegen die Lotrechte, positiv, wo der Kopf der Wand über den Boden hängt "
                    "({stelle})", stelle=regeln.KAP_COULOMB)],
        ],
    },
    "gelaende": {
        "zeilen": [
            ["β", T("positiv, wo das Gelände von der Wand weg ansteigt ({stelle})",
                    stelle=regeln.KAP_COULOMB)],
            ["q_G, q_Q", T("gleichmässig und unbegrenzt auf dem Gelände, je m² Grundriss "
                           "({stelle}); q_Q zählt im Erdwiderstand nicht – dort wirkt sie "
                           "günstig und liegt nicht immer", stelle=regeln.KAP_AUFLAST)],
        ],
    },
    "schichten": {
        "zeilen": [
            [T("Folge"), T("vom Kopf der Wand an nach unten, mit waagrechten Grenzen; die unterste "
                           "reicht mindestens bis zum Fuss")],
            [T("Boden"), T("je Schicht ein Boden aus den Materialien: seine Raumlasten und seine "
                           "Festigkeit gelten für sie")],
            [T("Verhalten"), T("drainiert mit φ'_k und c'_k, undrainiert mit s_u,k ohne Reibung – "
                               "dann nur bei waagrechtem Gelände ({stelle})",
                               stelle=regeln.KAP_UNDRAINIERT)],
            [T("Grenzen"), T("an einer Grenze springt der Erddruck mit dem Beiwert der Schicht "
                             "darunter; die Schichten darüber drücken wie eine Auflast ({stelle})",
                             stelle=regeln.KAP_SCHICHTEN)],
        ],
    },
    "grundwasser": {
        "zeilen": [
            ["t_w", T("ab dem Kopf der Wand lotrecht nach unten; darunter steht das Wasser "
                      "hydrostatisch und drückt auf die Wand")],
            [T("Wasser"), T("eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast")],
            ["γ_g", T("unter dem Spiegel rechnet der Erddruck mit der gesättigten Raumlast unter "
                      "Auftrieb")],
        ],
        "formel": "γ' = γ_g − γ_w",
    },
    "erddruck": {
        "zeilen": [
            [T("aktiv"), T("nach Coulomb, mit ebener Gleitfläche ({kap}; {sia})",
                           kap=regeln.KAP_COULOMB, sia=regeln.SIA_AKTIV)],
            [T("erhöht aktiv"), T("e = e_a + μ · (e_0 − e_a), je Komponente; μ = {mu:g} nach "
                                  "Vorgabe – die Norm nennt keine Zahl", mu=wand.MU)],
            [T("in Ruhe"), T("mit K_0, ohne Kohäsion ({sia})", sia=regeln.SIA_RUHE)],
            [T("passiv"), T("der Erdwiderstand nach Coulomb, mit ebener Gleitfläche ({kap}; {sia})",
                            kap=regeln.KAP_COULOMB, sia=regeln.SIA_PASSIV)],
            [T("Wandreibung"), T("rau: δ nach {sia}; glatt: δ = 0", sia=regeln.SIA_WANDREIBUNG)],
            [T("Zugzone"), T("wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückt: "
                             "mindestens {e:g} kN/m² oder ohne Kohäsion ({sia})",
                             e=regeln.MINDESTDRUCK, sia=regeln.SIA_ZUGZONE)],
        ],
    },
    "bemessung": {
        "zeilen": [
            ["γ_G,Q", T("für den Erddruck aus Boden und Auflast, ungünstig, Typ 2: {wert:.2f} "
                        "({sia})", wert=wand.GAMMA_ERDDRUCK, sia=wand.SIA_LASTBEIWERTE)],
            ["γ_W", T("für den Wasserdruck, ungünstig, Typ 2: {wert:.2f} ({sia})",
                      wert=wand.GAMMA_WASSER, sia=wand.SIA_LASTBEIWERTE)],
            ["γ_M", T("der Erdwiderstand ist ein Widerstand, R_d = R_k / γ_M: {wert:.2f} ({sia})",
                      wert=regeln.GAMMA_M, sia=regeln.SIA_WIDERSTAND)],
            [T("Komponenten"), T("jede Kraft mit allen ihren Komponenten und demselben Beiwert "
                                 "({sia})", sia=wand.SIA_KOMPONENTEN)],
        ],
    },
}
