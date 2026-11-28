"""
opencivil/projekt/beispiele_boeschung.py -- die Böschungen des Prüfprojekts.

VERANTWORTUNG:
Die Böschungen, die «Jeder Nachweis»
(:func:`opencivil.projekt.beispiele.jeder_nachweis`) einmal laut führt -- in
einer eigenen Datei wie die Wände aus Mauerwerk
(:mod:`opencivil.projekt.beispiele_mauerwerk`), damit
:mod:`opencivil.projekt.beispiele` unter tausend Zeilen bleibt.
"""

from __future__ import annotations

from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt.projekt import Projekt


def boeschungen(p: Projekt) -> None:
    """
    Ein Hang im Schnitt, 30 m breit: oben eben auf y = 10 m, dann 1 : 2
    hinunter auf y = 5 m. Darin ein drainierter Sand mit etwas Kohäsion und
    darunter, ab y = 4 m nach rechts auf 2 m fallend, ein undrainierter Ton;
    der Grundwasserspiegel liegt links auf 6 m, ab der Mitte auf 5 m, auf der
    Höhe des Fusses. Der Fuss ist ein Knoten beider Linien: das Gelände und
    der Spiegel gehen durch ihn.
    """
    b = p.boeschung("Hang")
    b.beschreibung = "Ein Hang 1 : 2 über einer Tonschicht, das Grundwasser auf der Höhe des Fusses."
    b.schicht([(0, 10), (10, 10), (20, 5), (30, 5)], gamma=19.0, gamma_g=20.0, phi_k=32.0, c_k=5.0)
    b.schicht([(0, 4), (30, 2)], gamma=19.0, gamma_g=19.5, verhalten=Verhalten.UNDRAINIERT, s_u=40.0)
    b.grundwasserspiegel([(0, 6), (15, 5), (20, 5), (30, 5)])
