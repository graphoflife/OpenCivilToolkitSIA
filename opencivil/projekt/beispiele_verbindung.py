"""
opencivil/projekt/beispiele_verbindung.py -- die Verbindungen des Prüfprojekts.

VERANTWORTUNG:
Die Verbindungen, die «Jeder Nachweis»
(:func:`opencivil.projekt.beispiele.jeder_nachweis`) einmal laut führt, und
aus denen die Sandbox ihre Beispiele lädt -- in einer eigenen Datei wie die
Stützmauern (:mod:`opencivil.projekt.beispiele_stuetzmauer`).
"""

from __future__ import annotations

from opencivil.core.sprache import T
from opencivil.projekt.projekt import Projekt


def verbindungen(p: Projekt) -> None:
    """
    Was die Verbindung des Beispiels nie zeigt.

    Ein Nebenträger am Steg eines Hauptträgers, zwei Lochreihen
    nebeneinander, eigene Abstände, das Gelenk an der Naht. Ein Träger mit
    Zug, das Blech über der Mitte. Ein Träger am Steg einer Stütze unter Druck: das Knicken des Blechs ist nicht
    geprüft, und mit dem Gelenk in den Schrauben auch die Biegung im Steg der
    Stütze nicht. Ein Anschluss mit zu wenigen und zu dünnen Schrauben. Und
    einer, dessen Schrauben zu nah am Rand stehen.
    """
    haupt = p.verbindung(T("Nebenträger am Hauptträger"), traeger="IPE 360", tragend="IPE 500",
                         fahnenblech={"anschluss": "traegersteg", "gelenk": "naht", "t": 12.0,
                                      "g": 100.0, "lage": "eigene", "a_o": 50.0,
                                      "schrauben": {"spalten": "zwei", "reihen": 4,
                                                    "abstaende": "eigene", "p_1": 65.0,
                                                    "p_2": 70.0, "e_1": 35.0, "e_2": 45.0,
                                                    "e_T": 45.0}})
    haupt.kombination(T("Volle Last"), V=150.0)
    haupt.kombination(T("Bauzustand"), V=40.0)

    zug = p.verbindung(T("Träger mit Zug"), fahnenblech={
        "t": 12.0, "lage": "eigene", "a_o": 40.0, "schrauben": {"spalten": "zwei"}})
    zug.kombination(T("Volle Last"), V=80.0, N=50.0)

    druck = p.verbindung(T("Träger unter Druck"), traeger="IPE 240", tragend="HEB 260",
                         fahnenblech={"anschluss": "stuetzensteg", "gelenk": "schrauben",
                                      "schrauben": {"groesse": "M16", "reihen": 2,
                                                    "klasse": "10.9", "fuge": "schaft"}})
    druck.kombination(T("Mit Wind"), V=40.0, N=-20.0)

    schwach = p.verbindung(T("Zu schwacher Anschluss"),
                           fahnenblech={"t": 6.0, "a": 3.0,
                                        "schrauben": {"groesse": "M16", "klasse": "4.6",
                                                      "reihen": 2}})
    schwach.kombination(T("Volle Last"), V=120.0)

    eng = p.verbindung(T("Zu nah am Rand"),
                       fahnenblech={"schrauben": {"abstaende": "eigene", "e_2": 20.0}})
    eng.kombination(T("Volle Last"), V=60.0)
