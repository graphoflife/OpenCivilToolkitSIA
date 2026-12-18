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

from opencivil.core.sprache import T
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt.projekt import Projekt


def boeschungen(p: Projekt) -> None:
    """
    Sieben Böschungen. Ein Hang im Schnitt, 30 m breit: oben eben auf y = 10 m, dann 1 : 2
    hinunter auf y = 5 m. Darin ein drainierter Sand mit etwas Kohäsion und
    darunter, ab y = 4 m nach rechts auf 2 m fallend, ein undrainierter Ton;
    der Grundwasserspiegel liegt links auf 6 m, ab der Mitte auf 5 m, auf der
    Höhe des Fusses. Der Fuss ist ein Knoten beider Linien: das Gelände und
    der Spiegel gehen durch ihn. Ein Gleitkreis um (16, 15) mit r = 12.5 m
    tritt oben auf der Krone ein, unten kurz nach dem Fuss aus und streift
    den Ton. Ein Gleitpolygon gleitet 0.2 m unter der Oberkante des Tons.
    Darüber ein Suchraster von (10, 12) bis (24, 20) mit Radien von 6 bis
    16 m: es findet einen ungünstigeren Kreis, F = 1.49 statt 1.69, und von
    ihm aus nach Janbu ein Gleitpolygon tiefer im Ton, F = 1.19. Der
    Gleitkörper des Kreises reicht bis an den linken Rand des Schnitts; das
    sagt ein grauer Hinweis. Die Kreise gerechnet nach Bishop.

    Dazu der Hang aus Beispiel 17.12 des Buchs, nach Fellenius: 5 m hoch,
    1 : 1.6, der Kreis um (4, 7) mit R = 8.07 m. Mit charakteristischen
    Werten gibt das Buch F = 1.66, aus gerundeten Summen; das Werkzeug sagt
    es zur Auskunft unter dem Nachweis. Ein Suchraster von (0, 6) bis
    (10, 14) mit Radien von 5 bis 15 m findet einen Kreis mit F = 1.08
    statt 1.28 -- ohne Polygonsuche: in einem homogenen Boden dürfen es
    Kreise allein sein (SIA 267:2013, 14.4.3.4).

    Dazu eine Baugrube, 6 m tief in Sand mit φ'_k = 30°: eine Wand vom
    Gelände bis 4 m unter die Sohle, 2 m unter dem Kopf ein Anker, 15 m
    lang, schräg in den Boden, dahinter eine veränderliche Last von 10 kPa.
    Ein Gleitkreis um (0, 2) mit R = 10 m kreuzt Wand und Anker; Wand und
    Anker halten mit, F = 2.15. Ein Suchraster findet einen Kreis knapp
    unter der Sohle, durch die Wand, F = 1.82 -- ebenfalls ohne
    Polygonsuche, der Sand ist homogen.

    Dazu ein Ufer, 8 m hoch, 1 : 3, in Sand mit φ'_k = 32°: der See steht
    auf y = 7 m und wird rasch auf 1 m abgesenkt. Der Kreis um (12, 22)
    mit R = 21 m hat danach F = 1.22; ohne die Absenkung wären es 2.18.

    Dazu ein Hang im Erdbeben, 10 m hoch, 1 : 1.5, nach Fellenius: Zone Z2,
    Baugrund C, Bauwerksklasse II, q_a = q_h = 1.5, also k_h = 1.2 · 1.0 ·
    1.45 / (10 · 1.5 · 1.5) = 0.077. Auf der Krone 10 kPa veränderlich: vier
    Lastfälle. Der Kreis um (8, 18) mit R = 18 m hat ohne Erdbeben
    F = 1.51, im Erdbeben 1.30; ein Gleitpolygon nach Janbu 1.40 und 1.20.

    Dazu zwei unendlich lange Böschungen. Die eine aus Kap. 9.1.8 des Buchs:
    α = 20°, φ'_k = 30°, γ_g = 21 kN/m³, das Wasser strömt hangparallel bis
    zur Oberfläche; mit charakteristischen Werten F = γ' / γ_g · tan φ /
    tan α = 0.83 wie im Buch, mit Bemessungswerten 0.69 -- nicht erfüllt.
    Die andere im Erdbeben, wie oben Z2, C, II: α = 18°, die Gleitfläche
    2.5 m tief, das Wasser 1.5 m unter dem Gelände, φ'_k = 32°,
    c'_k = 5 kPa; ohne Erdbeben F = 1.51, im Erdbeben 1.19.

    Jede Schicht und jeder Hang wählt seinen Boden; der Hang einer
    gezeichneten Böschung, der dort nicht rechnet, das Lockergestein. Die
    Namen der Böden kommen in der Sprache der Seite.
    """
    boden = {name: p.eigener_boden(name=name, **werte).kennung for name, werte in (
        (T("Sand, siltig"), dict(gamma=19.0, gamma_g=20.0, phi_k=32.0, c_k=5.0)),
        (T("Ton"), dict(gamma=19.0, gamma_g=19.5, s_u=40.0)),
        (T("Ton, gesättigt"), dict(gamma=19.0, gamma_g=20.0, phi_k=21.0, c_k=8.0)),
        (T("Sand"), dict(gamma=19.0, gamma_g=20.0, phi_k=30.0, c_k=2.0)),
        (T("Ufersand"), dict(gamma=19.0, gamma_g=20.0, phi_k=32.0, c_k=4.0)),
        (T("Hanglehm"), dict(gamma=20.0, gamma_g=21.0, phi_k=32.0, c_k=8.0)),
        (T("Sand, gesättigt"), dict(gamma=21.0, gamma_g=21.0, phi_k=30.0, c_k=0.0)),
        (T("Gehängelehm"), dict(gamma=20.0, gamma_g=21.0, phi_k=32.0, c_k=5.0)),
    )}
    b = p.boeschung("Hang")
    b.beschreibung = "Ein Hang 1 : 2 über einer Tonschicht, das Grundwasser auf der Höhe des Fusses."
    b.schicht([(0, 10), (10, 10), (20, 5), (30, 5)], boden=boden["Sand, siltig"])
    b.schicht([(0, 4), (30, 2)], boden=boden["Ton"], verhalten=Verhalten.UNDRAINIERT)
    b.grundwasserspiegel([(0, 6), (15, 5), (20, 5), (30, 5)])
    b.gleitkreis((16, 15), r=12.5)
    b.gleitpolygon([(5, 11), (8, 3.25), (20, 2.45), (27, 6)])
    b.suchraster([(10, 12), (24, 20)], r_min=6.0, r_max=16.0)
    b = p.boeschung("Beispiel 17.12", verfahren="fellenius")
    b.beschreibung = "Der Hang aus Beispiel 17.12 des Buchs von Lang, Huder, Amann und Puzrin, nach Fellenius."
    b.schicht([(-5, 0), (0, 0), (8, 5), (20, 5)], boden=boden["Ton, gesättigt"])
    b.gleitkreis((4, 7), r=8.07)
    b.suchraster([(0, 6), (10, 14)], polygon=False)
    b = p.boeschung("Baugrube")
    b.beschreibung = "Eine Baugrube, 6 m tief, mit einer Wand und einer Lage Anker."
    b.schicht([(-20, 0), (0, 0), (0, -6), (15, -6)], boden=boden["Sand"])
    b.last((-12, 0), (-2, 0), q=10.0)
    b.wand((0, 0), (0, -10))
    b.vorgespannter_anker((0, -2), (-15, -6), P_0=300.0, abstand=2.5, l_v=5.0)
    b.gleitkreis((0, 2), r=10.0)
    b.suchraster([(-6, -1), (6, 9)], r_min=6.0, r_max=16.0, polygon=False)
    b = p.boeschung("Ufer")
    b.beschreibung = "Ein Ufer 1 : 3, der See rasch von 7 m auf 1 m abgesenkt."
    b.schicht([(-10, 8), (0, 8), (24, 0), (36, 0)], boden=boden["Ufersand"])
    b.grundwasserspiegel([(-10, 7), (36, 7)])
    b.absenkungsspiegel([(-10, 1), (36, 1)])
    b.gleitkreis((12, 22), r=21.0)
    b = p.boeschung("Hang im Erdbeben", verfahren="fellenius", erdbeben="mit", zone="Z2", baugrund="C",
                    bauwerksklasse="II")
    b.beschreibung = "Ein Hang 1 : 1.5 im Erdbeben, mit Verkehr auf der Krone."
    b.schicht([(-15, 10), (0, 10), (15, 0), (30, 0)], boden=boden["Hanglehm"])
    b.last((-10, 10), (-2, 10), q=10.0)
    b.gleitkreis((8, 18), r=18.0)
    b.gleitpolygon([(-6, 10), (-1, 3), (12, -0.5), (17, 0)])
    b = p.boeschung("Hang ohne Ende")
    b.beschreibung = ("Die unendlich lange Böschung aus Kap. 9.1.8 des Buchs, das Wasser hangparallel bis zur "
                      "Oberfläche.")
    b.unendlich_lang(alpha=20.0, t=3.0, boden=boden["Sand, gesättigt"], grundwasser="hangparallel", t_w=0.0)
    b = p.boeschung("Hang ohne Ende im Erdbeben", erdbeben="mit", zone="Z2", baugrund="C", bauwerksklasse="II")
    b.beschreibung = "Eine unendlich lange Böschung im Erdbeben, das Wasser hangparallel 1.5 m unter dem Gelände."
    b.unendlich_lang(alpha=18.0, t=2.5, boden=boden["Gehängelehm"], grundwasser="hangparallel", t_w=1.5)
