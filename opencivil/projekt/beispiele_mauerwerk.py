"""
opencivil/projekt/beispiele_mauerwerk.py -- die Wände des Prüfprojekts.

VERANTWORTUNG:
Die Wände aus Mauerwerk, die «Jeder Nachweis»
(:func:`opencivil.projekt.beispiele.jeder_nachweis`) einmal laut führt: jede
mit den frischen Fällen einer Wand -- Eigengewicht, Auflast, Nutzlast, GZT,
«GZT günstig» und «GZG quasi-ständig» --, alle aus Kalksandstein, dem
Mauerwerk ``mw1`` des Prüfprojekts. Bis 2026-11-28 standen sie in
:mod:`opencivil.projekt.beispiele`, die sonst bald tausend Zeilen bekommen
hätte.
"""

from __future__ import annotations

from opencivil.projekt.mauerwerk import rechteck
from opencivil.projekt.projekt import Projekt


def waende(p: Projekt) -> None:
    """
    Die erste Wand, 6 × 2.7 m und 175 mm dick, als Verbandmauerwerk
    vollfugig vermauert, am Fuss eingespannt und rechts gehalten: eine Türe
    mit Betonsturz und zwei Fenster, eines mit vorfabriziertem Sturz. Oben
    liegt die Decke 20 mm ausmittig auf, und über dem vorfabrizierten Sturz
    ein Träger; im Lastfall Wind schiebt die Decke die Wand mit 20 kN nach
    rechts und drückt der Wind mit 1 kN/m² quer zu ihr, in «GZT Wind»
    1.5-fach. Im Lastfall Erdbeben wirkt quer die Ersatzkraft nach Gl. (49),
    im Erdgeschoss eines 6 m hohen Gebäudes, das mit q = 2.0 rechnet -- in
    «GZT Erdbeben» mit 0.3-mal der Nutzlast. Sie trennt beidseitig verputzt
    zwei Brandabschnitte, REI 60: drei ihrer Pfeiler sind schmaler als 1 m.
    Die zweite, ein Pfeiler ohne Öffnung, 1.5 × 2.6 m und 150 mm dick, ist
    am Kopf eingespannt und steht am Fuss gelenkig 15 mm neben der Mitte.
    Die dritte, 2.4 × 2.7 m zwischen zwei Querwänden, trägt den Wind auch
    über ein waagrechtes Gewölbe; als Aussenwand trägt sie die Decke nur auf
    125 mm ihrer Dicke. Die vierte, eine Kellerwand 2 × 2.6 m und 150 mm dick, trägt die Decke 45 mm
    neben ihrer Mitte -- im Gebrauch reisst sie auf --, und der Hang drückt das
    Haus mit 15 kN in ihrer Ebene, ständig: auch im Gebrauch verschiebt sie
    sich, mit der hohen Anforderung der Tabelle 8.
    """
    w = p.wand("Wand aus Kalksandstein", t=175, mauerung="verband", stossfugen="vollfugig",
               fuss="eingespannt", rechts="gehalten", feuerwiderstand="60", raumabschluss="ja",
               verputz="beidseitig")
    w.wand(rechteck(0, 0, 6, 2.7))
    w.oeffnung(rechteck(0.8, 0, 1.8, 2.1))
    w.oeffnung(rechteck(2.8, 0.9, 4.0, 2.1), sturz="vorfabriziert", h_St=250)
    w.oeffnung(rechteck(4.9, 0.9, 5.5, 2.1))
    w.frische_faelle()
    _, auflast, nutzlast = w.lastfaelle
    w.linienlast(auflast, (0, 2.7), (6, 2.7), wert=40, e=20)
    w.linienlast(nutzlast, (0, 2.7), (6, 2.7), wert=15, e=20)
    w.punktlast(auflast, (3.4, 2.7), wert=20)
    wind = w.lastfall("Wind")
    w.kombination("GZT Wind", (w.lastfaelle[0], 1.0), (auflast, 1.0), (wind, 1.5))
    w.punktlast(wind, (6, 2.7), wert=0, H=20)
    w.querlast(wind, wert=1.0)
    erdbeben = w.lastfall("Erdbeben")
    w.querlast(erdbeben, art="erdbeben", zone="Z2", baugrund="C", q="2.0", z_a=1.35, h=6.0)
    w.kombination("GZT Erdbeben", (w.lastfaelle[0], 1.0), (auflast, 1.0), (nutzlast, 0.3),
                  (erdbeben, 1.0))
    s = p.wand("Pfeiler aus Kalksandstein", t=150, kopf="eingespannt", e_u=15)
    s.wand(rechteck(0, 0, 1.5, 2.6))
    s.frische_faelle()
    _, auflast, nutzlast = s.lastfaelle
    s.linienlast(auflast, (0, 2.6), (1.5, 2.6), wert=60)
    s.linienlast(nutzlast, (0, 2.6), (1.5, 2.6), wert=20)
    q = p.wand("Wand zwischen Querwänden", t=175, mauerung="verband", stossfugen="vollfugig",
               links="gehalten", rechts="gehalten", decke="teilweise", a_D=125)
    q.wand(rechteck(0, 0, 2.4, 2.7))
    q.frische_faelle()
    q.linienlast(q.lastfaelle[1], (0, 2.7), (2.4, 2.7), wert=30)
    wind = q.lastfall("Wind")
    q.querlast(wind, wert=1.0)
    q.kombination("GZT Wind", (q.lastfaelle[0], 1.0), (q.lastfaelle[1], 1.0), (wind, 1.5))
    _kellerwand(p)


def _kellerwand(p: Projekt) -> None:
    """Die vierte Wand -- siehe :func:`waende`."""
    k = p.wand("Kellerwand am Hang", t=150, anforderung="hoch")
    k.wand(rechteck(0, 0, 2, 2.6))
    gzg = k.frische_faelle()
    gzt = k.kombinationen[0]
    _, auflast, nutzlast = k.lastfaelle
    k.linienlast(auflast, (0, 2.6), (2, 2.6), wert=30, e=45)
    k.linienlast(nutzlast, (0, 2.6), (2, 2.6), wert=10, e=45)
    hang = k.lastfall("Erddruck")
    k.punktlast(hang, (2, 2.6), wert=0, H=15)
    gzt.faktoren[hang.kennung] = 1.35
    gzg.faktoren[hang.kennung] = 1.0
