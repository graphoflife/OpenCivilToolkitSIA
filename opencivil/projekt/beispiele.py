"""
opencivil/projekt/beispiele.py -- die Prüfprojekte: das Beispiel und «Jeder Nachweis».

VERANTWORTUNG:
Das Beispiel, mit dem die Oberflaeche startet (:func:`beispiel`), und das
Pruefprojekt, das jeden Nachweis einmal laut fuehrt (:func:`jeder_nachweis`).
Beide sind ueber die Fassade des Projekts gebaut, wie ein Benutzer es in
Python taete; aus ihnen stammen der Schnappschuss des Berichts und die
Formelsammlung -- und die meisten Beispiele der Sandbox
(:mod:`~opencivil.projekt.beispielsammlung`), dort ohne die gesuchten
Fachwerke (:func:`pruefprojekt`). :meth:`Projekt.beispiel <opencivil.projekt.projekt.Projekt.beispiel>`
und :meth:`Projekt.jeder_nachweis <opencivil.projekt.projekt.Projekt.jeder_nachweis>`
fuehren hierher. Bis 2026-11-10 standen sie in der Klasse des Projekts, die
damit fast neunhundert Zeilen hatte.
"""

from __future__ import annotations

import copy
import math
from functools import lru_cache
from typing import Any, Dict

from opencivil.core.sprache import T
from opencivil.decke.feld import BILDGROESSEN as STREIFENGROESSEN
from opencivil.decke.schnitt import BALKENGROESSEN
from opencivil.fachwerkmodell.verfahren import Verfahren
from opencivil.projekt import beispiele_analysen as analysen
from opencivil.projekt import beispiele_boeschung as boeschung
from opencivil.projekt import beispiele_fundament, beispiele_stuetzmauer, beispiele_verbindung
from opencivil.projekt import beispiele_mauerwerk as mauerwerk
from opencivil.projekt import beispiele_verbund as verbund
from opencivil.projekt.balkensystem import DIAGRAMMGROESSEN
from opencivil.projekt.balkensystem3d import DIAGRAMMGROESSEN as DIAGRAMMGROESSEN3D
from opencivil.projekt.decke import PLATTENGROESSEN
from opencivil.projekt.fachwerkmodell import FachwerkmodellEintrag, GefundenesFachwerk
from opencivil.projekt.eintraege import (
    Gebrauchswahl, KnickVerformungswahl, KnickWiderstandswahl, RechenwahlEintrag,
)
from opencivil.projekt.beispiele_analysen import charakteristisch
from opencivil.projekt.materialfelder import erstes_material
from opencivil.projekt.platte import QuerschnittEintrag
from opencivil.projekt.projekt import Projekt
from opencivil.projekt.querschnittsanalyse import QuerschnittsanalyseEintrag
from opencivil.projekt.schnee_wind import SchneeWindEintrag
from opencivil.projekt.skript import VORLAGE
from opencivil.projekt.staebe import MATERIAL_DES_QUERSCHNITTS
from opencivil.querschnitt.geometrie import Linienart
from opencivil.querschnitt.gesetzwahl import Rechenart, Werkstoffsatz
from opencivil.stabwerk.umhuellende import Umfang


def beispiel() -> Projekt:
    """
    Ein lauffähiges Beispiel, damit die Oberfläche nicht leer startet.

    Gebaut über dieselben Methoden, die man ohne Oberfläche benutzt. So
    steht die Fassade an einer Stelle vorgeführt -- und der
    Schnappschuss-Test prüft sie mit: baute sie etwas anderes als die
    Einträge von Hand, die hier vorher standen, änderte sich der Bericht.
    """
    projekt = Projekt(name="OCT Projekt")
    projekt.beton("C30/37")
    projekt.stahl("B500B")
    projekt.fluessigkeit()
    # Der Baugrund unter der Stütze, je Schicht ein Boden: Grundbruch,
    # Setzung und Pfahl wählen dieselben. Davor das Lockergestein -- es
    # bekommt, was neu angelegt wird. Die Namen der Böden und der
    # Schichten, die wie sie heissen, kommen in der Sprache der Seite.
    projekt.boden()
    auffuellung = projekt.eigener_boden(name=T("Auffüllung"), gamma=19.0, gamma_g=20.0, E_s=10.0)
    kies = projekt.eigener_boden(name=T("Kies, sandig"), gamma=21.0, gamma_g=22.0, phi_k=32.0,
                                 M_E=60.0, M_E_strich=180.0, E_s=60.0)
    silt = projekt.eigener_boden(name=T("Silt, tonig"), M_E=15.0, M_E_strich=45.0)
    moraene = projekt.eigener_boden(name=T("Moräne"), gamma=22.0, gamma_g=23.0, phi_k=36.0,
                                    c_k=5.0, M_E=100.0, M_E_strich=250.0, E_s=120.0)
    # Aussen y, innen x -- der übliche Fall: die Querrichtung läuft unten
    # und oben durch, die Tragrichtung liegt dazwischen und verliert
    # dadurch statische Höhe. Die 2. Lage trägt eine Zulage.
    platte = projekt.platte("Decke über EG", h=300,
                            x=[18, 12], x_zulage=[12, 0], y=[12, 12])
    # Die Werte sind so gewählt, dass das Beispiel grün startet.
    platte.einwirkung("Feld", M_Ed=100.0)
    platte.einwirkung("Feld mit Druck", M_Ed=100.0, N_Ed=-300.0)
    platte.einwirkung("Stütze", M_Ed=-50.0)
    # Die Durchbiegung im Feld, mit E_cm gerechnet -- der
    # Vergrösserungsfaktor macht sie gut viermal grösser.
    platte.verformungsfall("Feld", w=3.5, laenge=6.0)
    # Ein gezeichneter Querschnitt: der Unterzug, 300 × 600 mm. Vier
    # Schubwände auf der Bügelachse umschliessen eine Zelle -- so trägt
    # er auch Torsion; jede Wand kreuzt ein Schenkel des Bügels. Unten
    # ein Stab mehr als bei einem neuen: Querkraft und Torsion ziehen an
    # der Längsbewehrung mit.
    unterzug = projekt.analyse("Unterzug")
    unterzug.stablinien[0].anzahl += 1
    stahl = unterzug.stablinien[0].stahl
    for von, bis in (([50.0, 50.0], [250.0, 50.0]), ([250.0, 50.0], [250.0, 550.0]),
                     ([250.0, 550.0], [50.0, 550.0]), ([50.0, 550.0], [50.0, 50.0])):
        unterzug.schubwand(von, bis, dicke=100.0, durchmesser=10.0, teilung=150.0,
                           schnitte=1, stahl=stahl)
    unterzug.lastfall("Feld", M_y_Ed=150.0, V_z_Ed=150.0, T_Ed=15.0)
    # Ein Rahmen: zwei Stützen von 4 m und ein Riegel von 6 m mit dem
    # Querschnitt des Unterzugs. Links eingespannt, rechts eine
    # Pendelstütze; das Eigengewicht von selbst, eine Auflast auf dem
    # Riegel, Wind auf der linken Stütze -- kombiniert in GZT und GZG,
    # dazu die Diagramme eines neuen Systems und die Lagerkräfte.
    rahmen = projekt.balkensystem("Rahmen")
    beton = rahmen.beton("b1")
    stuetze = rahmen.querschnitt("Stütze 300×300", "rechteck", b=300.0, h=300.0)
    riegel = rahmen.querschnitt_aus("Unterzug", "analyse", unterzug)
    links = rahmen.linie((0, 0), (0, 4), querschnitt=stuetze, material=beton)
    balken = rahmen.linie((0, 4), (6, 4), querschnitt=riegel, material=beton)
    rahmen.linie((6, 4), (6, 0), querschnitt=stuetze, material=beton, gelenk_anfang=True)
    rahmen.lager_an((0, 0), "eingespannt")
    rahmen.lager_an((6, 0), "gelenkig")
    eigengewicht = rahmen.lastfall("Eigengewicht", eigengewicht=True)
    auflast = rahmen.lastfall("Auflast")
    wind = rahmen.lastfall("Wind")
    rahmen.stablast(auflast, balken, wert=20.0)
    rahmen.stablast(wind, links, wert=3.0, richtung="waagrecht")
    gzt = rahmen.kombination("GZT", (eigengewicht, 1.35), (auflast, 1.35), (wind, 1.5))
    gzg = rahmen.kombination("GZG", (eigengewicht, 1.0), (auflast, 1.0), (wind, 1.0), art="selten")
    rahmen.kombination(T("Quasi-ständig"), (eigengewicht, 1.0), (auflast, 1.0), art="quasi_staendig")
    # Der Unterzug nimmt daraus, was am Riegel massgebend ist: die GZT für die
    # Tragsicherheit, die quasi-ständige für die Stahlspannung.
    unterzug.aus_system.system = rahmen.kennung
    for groesse in ("M", "V", "N", "lagerkraefte"):
        rahmen.diagramm(gzt, groesse)
    rahmen.diagramm(gzg, "verschiebung")
    # Ein Einzelfundament 2.0 × 2.5 m, 1.2 m tief im Kies, das Grundwasser
    # tiefer als der Gleitkörper -- grün, wie der Rest.
    fundament = projekt.grundbruch("Fundament Stütze", boden=kies.kennung, b=2.0, L=2.5,
                                   t=1.2, t1=5.0)
    fundament.kombination("Tragsicherheit", N_Ed=1500.0, T_Ed=150.0)
    # Und seine Setzung: bis zur Sohle 1.2 m Aushub, das ist die
    # Wiederbelastung; der Rest der Pressung belastet den Boden zum
    # ersten Mal. Unter dem Kies ein weicher Silt, darunter Moräne.
    setzung = projekt.setzung("Fundament Stütze", B=2.0, L=2.5, q_W=24.0, q_E=196.0,
                              s_zul=25.0)
    setzung.schicht(T("Kies, sandig"), d=2.0, boden=kies.kennung)
    setzung.schicht(T("Silt, tonig"), d=3.0, boden=silt.kennung)
    setzung.schicht(T("Moräne"), d=4.0, boden=moraene.kennung)
    # Und als Pfahl gegründet: ein Bohrpfahl ⌀ 900 durch die Auffüllung, die
    # nicht trägt, und den Kies bis in die Moräne, am Kopf auch quer belastet
    # -- grün, wie der Rest. Der Spitzendruck gerechnet, wie vor 2026-11-27.
    # Unter dem Grundwasser zählt je Schicht γ_g − γ_w.
    pfahl = projekt.pfahl("Pfahl Stütze", D=900.0, L=12.0, t_K=1.5, t_w=3.0, spitze="rechnen")
    pfahl.schicht(T("Auffüllung"), d=2.0, boden=auffuellung.kennung, mantel="eingeben", q_s=0.0)
    pfahl.schicht(T("Kies, sandig"), d=6.0, boden=kies.kennung, K=0.44)
    pfahl.schicht(T("Moräne"), d=15.0, boden=moraene.kennung, K=0.41)
    pfahl.kombination("Tragsicherheit", N_Ed=2000.0, H_Ed=100.0)
    # Und zwei Wände: eine Kellerwand, von den Decken gehalten -- auf sie
    # drückt der Ruhedruck --, hinter ihr die Auffüllung über dem Kies, das
    # Grundwasser 1.8 m tief, auf dem Gelände Verkehr. Und der Erdwiderstand
    # vor dem Fuss einer Stützmauer, 1.5 m tief in der Moräne.
    keller = projekt.erddruck(T("Kellerwand"), art="ruhe", H=3.0, q_Q=10.0, grundwasser="mit",
                              t_w=1.8)
    keller.schicht(T("Auffüllung"), d=1.0, boden=auffuellung.kennung)
    keller.schicht(T("Kies, sandig"), d=2.5, boden=kies.kennung)
    mauer = projekt.erddruck(T("Stützmauer"), art="passiv", H=1.5)
    mauer.schicht(T("Moräne"), d=2.0, boden=moraene.kennung)
    # Und eine Winkelstützmauer von 4 m im Kies, gegründet auf der Moräne,
    # auf dem Gelände Verkehr, hinter ihr eine Drainage -- grün, wie der
    # Rest; am knappsten im Gleiten.
    winkel = projekt.stuetzmauer(T("Winkelstützmauer"), l_H=2.1)
    winkel.schicht(T("Kies, sandig"), d=3.4, boden=kies.kennung)
    winkel.schicht(T("Moräne"), d=6.0, boden=moraene.kennung)
    # Daneben eine Schwergewichtsmauer von 3 m im selben Boden, unbewehrt,
    # vorn stärker geneigt als hinten -- am knappsten im Kern der Sohle.
    schwer = projekt.stuetzmauer(T("Schwergewichtsmauer"), bauart="gewicht", H=3.0, d_o=0.5,
                                 a_V=1.1, a_H=0.4)
    schwer.schicht(T("Kies, sandig"), d=2.4, boden=kies.kennung)
    schwer.schicht(T("Moräne"), d=6.0, boden=moraene.kennung)
    # Ihr Grundbruch und ihre Setzung bekommen ihre Kennungen gleich, wie
    # nach jeder Tat in der Seite.
    projekt.gebundene_vergeben()
    # Und die Schneelast auf einer Halle mit Satteldach auf 600 m, links flach
    # genug, dass der Schnee ganz liegen bleibt, rechts so steil, dass die
    # Hälfte abgleitet.
    halle = projekt.lastgebaeude(T("Halle mit Satteldach"), H_M=600.0, b=30.0, d=15.0, h=10.0,
                                 alpha_1=20.0, alpha_2=45.0)
    _hallenbinder(projekt, halle)
    # Ein Träger an einer Stütze, mit einem Fahnenblech und drei Schrauben M20
    # -- grün; am knappsten sind die Schrauben.
    knoten = projekt.verbindung(T("Träger an Stütze"), fahnenblech={"a": 7.0})
    knoten.kombination("GZT", V=100.0)
    # Und ein Zugstab aus Brettschichtholz an einem Schlitzblech mit zwölf
    # Stabdübeln -- grün; am knappsten sind die Stabdübel.
    stab = projekt.verbindung(T("Zugstab am Schlitzblech"), art="schlitzblech",
                              holz=projekt.holz("GL24h").kennung)
    stab.kombination("GZT", V=0.0, N=110.0)
    # Und eine Stütze auf ihrem Fundament: die Reibung hält die Querkraft
    # -- grün; am knappsten ist der Druck unter der Platte.
    fuss = projekt.verbindung(T("Stützenfuss"), art="stuetzenfuss", stuetzenfuss={"a": 6.0})
    fuss.kombination("GZT", V=40.0, N=-1100.0)
    # Und ein Träger in einem Rahmen, dessen Anschluss V und N von dort nimmt.
    _stahlrahmen(projekt)
    # Und die Diagonale eines Verbands: ein Winkel mit drei Schrauben an einem
    # Knotenblech -- grün; am knappsten sind die Schrauben.
    strebe = projekt.verbindung(T("Verband am Knotenblech"), art="knotenblech")
    strebe.kombination("GZT", V=0.0, N=130.0)
    # Und ein Träger mit kurzer Stirnplatte an derselben Stütze wie der erste --
    # grün; am knappsten ist sein Steg neben der Naht.
    platte = projekt.verbindung(T("Träger mit Stirnplatte"), art="stirnplatte")
    platte.kombination("GZT", V=150.0)
    # Derselbe Träger an zwei Winkeln -- grün; am knappsten ist die
    # Lochleibung in seinem Steg.
    winkel = projekt.verbindung(T("Träger an zwei Winkeln"), art="winkelanschluss")
    winkel.kombination("GZT", V=150.0)
    # Und ein Zugstab aus Brettschichtholz zwischen zwei Blechen, mit sechs
    # Bolzen -- grün; am knappsten sind die Bolzen.
    zange = projekt.verbindung(T("Zugstab zwischen zwei Blechen"), art="aussenbleche",
                               holz=stab.holz)
    zange.kombination("GZT", V=0.0, N=80.0)
    # Derselbe Stab in der Länge gestossen, mit zwei Laschen von 80 mm -- grün;
    # am knappsten sind wieder die Bolzen.
    stoss = projekt.verbindung(T("Zugstab mit Laschen"), art="laschenstoss", holz=stab.holz,
                               holz_2=stab.holz, laschenstoss={"t_L": 80.0})
    stoss.kombination("GZT", V=0.0, N=60.0)
    # Und eine Zange aus zweimal 60 × 200 mm um eine Stütze 120 × 200 mm aus
    # demselben Holz, mit vier Bolzen M12 -- grün; am knappsten sind die Bolzen.
    kreuz = projekt.verbindung(T("Zange an der Stütze"), art="gekreuzt", holz=stab.holz,
                               holz_2=stab.holz)
    kreuz.kombination("GZT", V=0.0, N=20.0)
    # Zwei Stellen, an denen Holz auf Holz drückt, aus demselben Holz: eine
    # Stütze 140 × 140 auf ihrer Schwelle und ein Träger 140 × 240, am Auflager
    # unten 40 mm ausgeklinkt -- dort ist er am knappsten.
    fuss = projekt.verbindung(T("Stütze auf der Schwelle"), art="schwelle", holz=stab.holz,
                              holz_2=stab.holz)
    fuss.kombination("GZT", V=0.0, N=-40.0)
    ende = projekt.verbindung(T("Träger auf dem Unterzug"), art="holzauflager", holz=stab.holz,
                              holz_2=stab.holz, holzauflager={"ausklinkung": "unten"})
    ende.kombination("GZT", V=20.0)
    # Und eine Strebe 140 × 160 unter 45°, 40 mm tief in einen Gurt 140 × 200
    # versetzt -- grün; am knappsten ist die Stirn des Einschnitts.
    strebe = projekt.verbindung(T("Strebe im Versatz"), art="versatz", holz=stab.holz,
                                holz_2=stab.holz)
    strebe.kombination("GZT", V=0.0, N=-45.0)
    # Und eine eingespannte Stütze mit Moment: zwei gerippte Stäbe auf jeder
    # Seite -- grün; am knappsten ist die Länge der Anker im Beton.
    mast = projekt.verbindung(T("Eingespannte Stütze"), art="einspannung")
    mast.kombination("GZT", N=-300.0, V=30.0, M=40.0)
    # Und eine Wand auf ihrem Fundament: ein Meter der Fuge mit Anschlussbewehrung -- grün;
    # am knappsten ist die Länge der Stäbe.
    wand = projekt.verbindung(T("Wand auf Fundament"), art="bewehrungsanschluss")
    wand.kombination("GZT", N=-150.0, V=60.0, M=35.0)
    # Und eine Holzstütze auf Beton, am Boden feucht, gegen Wind im Stützenschuh
    # gehalten -- grün; am knappsten ist der Schuh, wenn der Wind abhebt.
    pfosten = projekt.verbindung(T("Holzstütze auf Beton"), art="holzstuetze", holz=stab.holz, holzstuetze={
        "feuchteklasse": "2", "halt": "produkt", "V_R": 12.0, "Z_R": 20.0,
        "datenblatt": T("angenommen, für das Beispiel")})
    pfosten.kombination("GZT", V=5.0, N=-120.0)
    pfosten.kombination(T("Wind hebt ab"), V=6.0, N=8.0)
    # Und derselbe IPE 300, biegesteif an die HEA 200 geschweisst, ohne Rippen --
    # grün; am knappsten ist die Naht am Steg, die ihren Teil vom Moment trägt.
    rahmen = projekt.verbindung(T("Träger biegesteif an Stütze"), art="rahmenknoten")
    rahmen.kombination("GZT", V=80.0, M=-60.0)

    # Und dasselbe Profil, neben der Stütze mit Laschen gestossen -- grün; am
    # knappsten ist der gezogene Flansch an seinen Schraubenlöchern.
    stoss = projekt.verbindung(T("Träger mit Laschen gestossen"), art="traegerstoss")
    stoss.kombination("GZT", V=60.0, M=70.0)

    # Und eine Stütze HEB 200, deren Stücke aufeinander stehen -- grün; der Druck
    # geht durch die Fuge, die Laschen tragen das Moment und die Querkraft.
    stuetzenstoss = projekt.verbindung(T("Stütze mit Kontakt gestossen"), art="stuetzenstoss")
    stuetzenstoss.kombination("GZT", N=-800.0, V=20.0, M=25.0)
    stuetzenstoss.kombination(T("Wind hebt ab"), N=60.0, V=20.0, M=15.0)

    # Und ein Nebenträger 140 × 200, mit zwei gekreuzten Paaren ⌀ 8 stirnseitig an
    # einem Hauptträger 140 × 240 -- grün; am knappsten ist das Gewinde.
    neben = projekt.verbindung(
        T("Nebenträger mit schrägen Schrauben"), art="vollgewinde", holz=stab.holz, holz_2=stab.holz,
        vollgewinde={"alpha": 45.0, "l_1": 120.0, "l_2": 120.0, "spalten": 2, "a_y": 56.0, "c": 12.0,
                     "produkt": "datenblatt", "datenblatt": T("angenommen, für das Beispiel")})
    neben.kombination("GZT", V=12.0)
    # Der Zugstab zwischen zwei genagelten Lochblechen -- grün; am knappsten
    # reissen die Blöcke mit den Nägeln aus.
    lochblech = projekt.verbindung(T("Zugstab mit Lochblechen"), art="lochblech", holz=stab.holz)
    lochblech.kombination("GZT", V=0.0, N=30.0)
    # Und ein Zugstab 100 × 200, mit genagelten Laschen von 40 mm gestossen --
    # grün; am knappsten reisst der Block mit den Nägeln aus.
    genagelt = projekt.verbindung(T("Zugstab mit genagelten Laschen"), art="nagelstoss", holz=stab.holz,
                                  holz_2=stab.holz)
    genagelt.kombination("GZT", V=0.0, N=30.0)
    # Und derselbe Nebenträger, 100 × 200 im Balkenschuh -- grün; seine Widerstände sind angenommen.
    schuh = projekt.verbindung(T("Nebenträger im Balkenschuh"), art="balkenschuh", holz=stab.holz,
                               holz_2=stab.holz, balkenschuh={
                                   "datenblatt": T("angenommen, für das Beispiel")})
    schuh.kombination("GZT", V=8.0)
    # Ein Balken 100 × 200 quer auf 140 × 200, zwei Winkel gegen den Wind -- grün; ihre Widerstände
    # und die der Verstärkung sind angenommen.
    winkel = projekt.verbindung(T("Balken mit zwei Winkeln"), art="winkelverbinder", holz=stab.holz,
                                holz_2=stab.holz, winkelverbinder={
                                    "verstaerkung": "eigene", "R_90": 5.0,
                                    "datenblatt": T("angenommen, für das Beispiel")})
    winkel.kombination(T("Volle Last"), V=12.0)
    winkel.kombination(T("Wind hebt ab"), V=-4.0, N=1.0)
    # Und derselbe IPE 300 mit seinem anderen Ende auf einer Wand -- grün; am knappsten ist der
    # Druck unter der Lagerplatte.
    auf_wand = projekt.verbindung(T("Träger auf der Wand"), art="stahlauflager")
    auf_wand.kombination("GZT", V=100.0, N=5.0)

    # Und eine Konsole an einer Stütze, die einen Träger der Fassade hält -- grün; am knappsten sind die
    # Stäbe des Zugbands in der Konsole.
    projekt.verbindung(T("Konsole an der Stütze"), art="konsole").kombination("GZT", V=250.0, N=50.0)

    # Der Träger darauf, am Ende ausgeklinkt: grün; am knappsten sind wieder die Stäbe der Nase, vorn am Lager.
    projekt.verbindung(T("Ausgeklinkter Träger"), art="betonauflager").kombination("GZT", V=200.0, N=40.0)

    # Ein Träger an der Wand, über eine Ankerplatte: grün; am knappsten ist der Beton, mit Zug und Schub zusammen.
    projekt.verbindung(T("Träger an der Wand"), art="ankerplatte").kombination("GZT", V=80.0, N=20.0)

    # Eine Hallenstütze im Köcher: grün; am knappsten ist, wie tief sie steckt.
    projekt.verbindung(T("Stütze im Köcher"), art="koecher").kombination("GZT", V=30.0, N=-600.0, M=150.0)

    # Und die HEA 200 mit beiden Trägern: rechts der biegesteife, links der am
    # Fahnenblech -- grün; am knappsten ist ihr Steg, auf den beide drücken.
    projekt.verbindung(T("Stütze mit zwei Trägern"), art="stahlknoten", stahlknoten={"anschluesse": [
        {"verbindung": rahmen.kennung, "seite": "rechts"}, {"verbindung": knoten.kennung, "seite": "links"},
    ]}).kombination("GZT", V=0.0, N=-250.0)

    # Eine Strebe aus einem Rohr, geschlitzt an ihrem Blech: grün; am knappsten sind die Nähte am Rohr.
    projekt.verbindung(T("Strebe aus einem Rohr"), art="rohranschluss").kombination("GZT", V=0.0, N=320.0)

    # Dasselbe Haus unten: eine Strebe des Verbands zieht gleich über der Fussplatte an der Stütze. Der Knoten
    # sagt, was in der Stütze bleibt, und der Fuss nimmt es von ihm -- beide grün.
    verband = projekt.verbindung(T("Strebe des Verbands"), art="knotenblech", tragend="HEB 200")
    verband.kombination(T("Mit Wind"), V=0.0, N=60.0)
    ueber_dem_fuss = projekt.verbindung(T("Stütze über dem Fuss"), art="stahlknoten", tragend="HEB 200",
                                        stahlknoten={"anschluesse": [{"verbindung": verband.kennung}]})
    ueber_dem_fuss.kombination(T("Mit Wind"), V=0.0, N=-400.0)
    projekt.verbindung(T("Fuss mit Strebe"), art="einspannung", einspannung={
        "vom_knoten": {"knoten": ueber_dem_fuss.kennung, "z": -200.0}})

    # Zwei Streben, die sich auf einem Blech an der Stütze treffen, frei zusammengesetzt: die obere zieht, die
    # untere drückt -- grün; am knappsten sind die Schrauben der oberen.
    def strebe(kennung: str, name: str, auf: float) -> Dict[str, Any]:
        return {"kennung": kennung, "name": name, "art": "blech", "b": 80.0, "t": 12.0, "l": 220.0, "x": 170.0,
                "y": 12.0, "z": auf * 60.0, "neigung": auf * 35.0}

    projekt.verbindung(T("Zwei Streben an einem Blech"), art="freierknoten", freierknoten={
        "teile": [{"kennung": "T1", "name": T("Stütze"), "profil": "HEB 200", "l": 1000.0, "z": -500.0,
                   "neigung": 90.0},
                  {"kennung": "T2", "name": T("Knotenblech"), "art": "blech", "b": 400.0, "t": 12.0, "l": 250.0,
                   "x": 100.0},
                  strebe("T3", T("Obere Strebe"), 1.0), strebe("T4", T("Untere Strebe"), -1.0)],
        "fugen": [{"teil": "T2", "an": "T1"}, *({"art": "schrauben", "teil": x, "an": "T2", "x": 70.0}
                                                for x in ("T3", "T4"))],
        "gehalten": {"teil": "T1"}, "last": {"teil": "T3"},
        "kraefte": [{"kombination": "GZT", "teil": "T4", "N": -40.0}]}).kombination("GZT", V=0.0, N=140.0)

    # Und das Haus im Erdbeben: vier Geschosse auf einem Kern aus vier
    # getrennten Wänden 5000 × 250 mm, zwei in x an den Längsseiten, zwei
    # in y an den Stirnseiten, gezeichnet wie im Grundriss, jede an beiden
    # Seiten mit ⌀ 12 alle 150 mm. Jede zählt um ihren eigenen Schwerpunkt;
    # am Fuss trägt jede nach ihrem Anteil. Grund- und Aufriss regelmässig,
    # T₁ weit unter 4·T_C -- grün, wie der Rest.
    kern = QuerschnittsanalyseEintrag.neu(kennung=projekt.freie_kennung("a"),
                                          name="Kern aus vier Wänden")
    for wand in ((3500, 0, 8500, 250), (3500, 9750, 8500, 10000), (0, 2500, 250, 7500),
                 (11750, 2500, 12000, 7500)):
        _wand(kern, *wand, beton=_erstes(projekt, "beton"),
              stahl=_erstes(projekt, "betonstahl"))
    projekt.querschnittsanalysen.append(kern)
    haus = projekt.gebaeude("Wohnhaus")
    for name in ("EG", "1. OG", "2. OG"):
        haus.geschoss(name, h=3.0, G_k=2500.0, Q_k=800.0, kern=kern.kennung)
    haus.geschoss("Dach", h=3.0, G_k=2000.0, kern=kern.kennung)

    # Ein Skript für die App «Python», mit einem Diagramm -- ohne Download.
    projekt.skript("Skript 1", VORLAGE)
    return projekt


def _hallenbinder(p: Projekt, halle: SchneeWindEintrag) -> None:
    """
    Ein Binder der Halle, alle 5 m einer: Schnee und Wind kommen von ihr,
    als Flächenlast mal Einflussbreite, dazu die Nutzlast des Dachs. Jeder
    Lastfall sagt, welche Einwirkung er ist, und die Kombinationen bilden
    sich selbst. Der First liegt, wo sich die beiden Dachneigungen treffen,
    11 m von links.
    """
    s = p.balkensystem(T("Hallenbinder"))
    stahl = s.baustahl(p.baustahl("S355").kennung)
    profil = s.stahlprofil("HEA 300", "HEA 300", "y")
    punkte = ((0, 0), (0, 6), (11, 10), (15, 6), (15, 0))
    wand_links, dach_links, dach_rechts, wand_rechts = (
        s.linie(von, bis, querschnitt=profil, material=stahl) for von, bis in zip(punkte, punkte[1:]))
    for fuss in (punkte[0], punkte[-1]):
        s.lager_an(fuss, "eingespannt")
    s.lastfall(T("Eigengewicht"), eigengewicht=True)
    schnee = s.lastfall(T("Schnee"), einwirkung="schnee")
    wind = s.lastfall(T("Wind"), einwirkung="wind")
    nutzlast = s.lastfall(T("Nutzlast"), einwirkung="nutzlast", kategorie="H")
    for stab, seite in ((dach_links, "links"), (dach_rechts, "rechts")):
        s.stablast(schnee, stab, aus={"quelle": "schnee", "gebaeude": halle.kennung, "seite": seite})
        s.stablast(nutzlast, stab, aus={"quelle": "nutzlast", "nutzung": "H"})
    for stab, flaeche in ((wand_links, "A"), (dach_links, "F"), (dach_rechts, "H"), (wand_rechts, "B")):
        s.stablast(wind, stab, aus={"quelle": "wind", "gebaeude": halle.kennung, "phi": "0",
                                    "flaeche": flaeche})
    s.automatisch = True
    for groesse in ("M", "N", "lagerkraefte"):
        s.diagramm(Umfang.TRAGSICHERHEIT.value, groesse)


def _stahlrahmen(p: Projekt) -> None:
    """
    Ein Träger von 6 m zwischen zwei Stützen, an beiden Enden gelenkig, und
    sein Anschluss: ein Fahnenblech, das V und N von beiden Trägerenden
    nimmt, je Kombination, die sich selbst bildet.
    """
    s = p.balkensystem(T("Stahlrahmen"))
    stahl = s.baustahl(_erstes(p, "baustahl"))
    stuetze = s.stahlprofil("HEA 200", "HEA 200")
    profil = s.stahlprofil("IPE 300", "IPE 300")
    s.linie((0, 0), (0, 4), querschnitt=stuetze, material=stahl)
    traeger = s.linie((0, 4), (6, 4), querschnitt=profil, material=stahl, gelenk_anfang=True,
                      gelenk_ende=True)
    s.linie((6, 0), (6, 4), querschnitt=stuetze, material=stahl)
    for x in (0, 6):
        s.lager_an((x, 0), "eingespannt")
    s.lastfall(T("Eigengewicht"), eigengewicht=True)
    s.stablast(s.lastfall(T("Auflast"), einwirkung="staendig"), traeger, wert=8.0)
    s.stablast(s.lastfall(T("Nutzlast"), einwirkung="nutzlast"), traeger, wert=12.0)
    s.automatisch = True
    s.diagramm(Umfang.TRAGSICHERHEIT.value, "V")
    anschluss = p.verbindung(T("Träger im Stahlrahmen"))
    anschluss.von_stabenden.system = s.kennung
    anschluss.von_stabenden.anfaenge = [traeger.kennung]
    anschluss.von_stabenden.enden = [traeger.kennung]


def jeder_nachweis() -> Projekt:
    """
    Jeder Nachweis einmal laut -- und die Fälle, die das Beispiel nie zeigt:
    das :func:`pruefprojekt` mit den Fachwerken der Wandscheiben, wie
    «Fachwerk suchen» sie findet.

    Zusammen mit :func:`beispiel` führt es jeden Nachweis einmal laut; ein
    Test wacht darüber. Aus den beiden stammen der Schnappschuss des
    Berichts und die Formelsammlung der Oberfläche -- darum steht es hier
    und nicht bei den Tests.
    """
    p = pruefprojekt()
    for f, (_, art) in zip(p.fachwerkmodelle, WANDSCHEIBEN):
        f.fachwerk = copy.deepcopy(_fachwerk_der_wandscheibe(art))
    return p


def pruefprojekt() -> Projekt:
    """
    «Jeder Nachweis einmal», die Fachwerke der Wandscheiben noch nicht
    gesucht. Daraus lädt die Sandbox die meisten ihrer Beispiele: die Suche
    dauert mit SIMP Sekunden, und dort soll man ihr zusehen.

    Erhöhte Anforderung mit allen Schaltern und begrenzter rissaktiver
    Dicke, häufige und quasi-ständige Lastfälle abgeleitet und eigene, Bügel
    mit Stabzahl in y, ein Knickfall, die Verformung im Feld und am
    Kragarm; eine zweite Platte mit x aussen und b = 500 mm, die im Feld
    nicht aufgeht, auch nicht in der Durchbiegung, und deren Stahl unter
    Dauerlast fliesst, dazu Querkraft ohne Bügel -- einmal über m_Rd,
    einmal darunter, mit Einlage; eine dritte ohne x-Bewehrung; eine vierte mit
    Querkraft ohne Einlage, einer Einwirkung, die am kürzesten Abstand
    gemessen wird, und ⌀40 in y unter der x-Bewehrung -- die fliesst bei
    x = h/2 nicht. Gebaut über die Fassade, wie ein Benutzer es in Python
    täte.
    """
    p = Projekt(name="Jeder Nachweis einmal")
    p.beton("C30/37")
    p.stahl("B500B")
    p.baustahl("S355")
    p.baustahl("S460")
    p.spannstahl("Y1860")
    p.holz("GL24h")
    p.profilblech("SE 350 G")
    p.fluessigkeit()
    p.mauerwerk("MK")
    p.boden()
    decke = p.platte("Decke", h=300, x=[18, 12], x_zulage=[12, 0], y=[12, 12],
                     rissanforderung="erhoeht", duktilitaet=True, sproede=True,
                     sproede_zug=True, zwaengung=True, zwaengung_begrenzt=True,
                     zwaengung_biegung=True)
    decke.querkraftbewehrung.durchmesser = 8.0
    decke.querkraftbewehrung.art_y = Linienart.ANZAHL
    decke.querkraftbewehrung.anzahl_y = 5.0
    decke.einwirkung("Feld", M_Ed=150, V_Ed=80)
    decke.einwirkung("Feld mit Druck", M_Ed=120, N_Ed=-300)
    decke.einwirkung("Stütze", M_Ed=-60, V_Ed=60)
    decke.haeufig.aus_tragsicherheit = True
    decke.haeufig.lastfall("Gebrauch", M_Ed=90)
    decke.quasistaendig.aus_tragsicherheit = True
    decke.quasistaendig.lastfall("Dauerlast", M_Ed=70)
    decke.knickfall("Wand", N_Ed=-800, M_Ed_1=20, laenge=3.0)
    # Die Verformung im Feld und am Kragarm -- einmal je gezogene Seite.
    decke.verformungsfall("Feld", w=3.0, laenge=6.0)
    decke.verformungsfall("Kragarm", w=0.8, laenge=2.5, zugseite="oben")
    # Die Kapitel der Decke rechnen mit φ = 2, wie bis 2026-10-09 die
    # Platte.
    decke.zwaengung_biegung_kriechzahl = 2.0
    decke.haeufig.wahl.kriechzahl = decke.quasistaendig.wahl.kriechzahl = 2.0
    decke.knicken_wahl_verformung.kriechzahl = 2.0
    # Zwei Linien der Spannung-Dehnung-Analyse -- sie schreiben ihre
    # Herleitung für die Formelsammlung: präzise, und mit der
    # 0.85·x-Vereinfachung und charakteristischen Werten. Eine
    # Handrechnung gibt es dort nicht mehr (2026-10-12).
    decke.spannungsfall("Biegung mit Druck", art="moment_kruemmung", N_Ed=-300,
                        kriechzahl=2.0)
    decke.spannungsfall("Zug mit Moment", art="normalkraft_dehnung", M_Ed=30,
                        kriechzahl=1.0, werkstoffsaetze=charakteristisch(decke),
                        rechenarten={decke.beton: Rechenart.BLOCK})
    # Der äquivalente E-Modul, einmal über dem Moment und einmal über der
    # Normalkraft bei festem Moment -- dort zählt er ab dem Zustand ohne N.
    decke.spannungsfall("Biegesteifigkeit", art="moment_emodul",
                        werkstoffsaetze=charakteristisch(decke))
    decke.spannungsfall("Dehnsteifigkeit", art="normalkraft_emodul", M_Ed=30,
                        werkstoffsaetze=charakteristisch(decke))

    # Ein Streifen von 500 mm: M und N je b, V je Meter. Mit halben
    # Momenten sind es dieselben Grade wie bei 1000 mm -- nur die
    # Lagentabelle zeigt, dass x je b und y je Laufmeter gilt.
    dach = p.platte("Dach", h=200, x=[10, 10], y=[8, 8], x_innen=False,
                    einlagenhoehe=40, b=500)
    dach.einwirkung("Feld", M_Ed=40, V_Ed=40)
    dach.einwirkung("Rand", M_Ed=10, V_Ed=30)
    dach.quasistaendig.lastfall("Dauerlast", M_Ed=20)
    # Mit φ = 2 fliesst hier der Stahl -- der Fall soll laut bleiben.
    dach.quasistaendig.wahl.kriechzahl = 2.0
    # Die Durchbiegung geht nicht auf, mit einem eigenen φ.
    dach.verformung.kriechzahl = 1.5
    dach.verformungsfall("Feld", w=2.0, laenge=5.0)

    # Jede Rechenwahl einmal laut. Die Platte «Parabel» haelt die
    # Tragsicherheit praezise mit charakteristischen Werten -- M_Rk, und
    # dazu die Linie mit Bemessungswerten fuer die Querkraft und das
    # sproede Versagen --, rechnet die
    # Stahlspannungen mit 0.85·x und praezise und knickt mit eigener
    # Linie: Verformung mit charakteristischen Werten, Widerstand praezise
    # mit Bemessungswerten. Die «Decke» knickt mit der Vorgabe 0.85·x
    # gegen ihre Handrechnung, also ebenfalls mit eigener Linie.
    genau = p.platte("Parabel", h=250, x=[12, 10], y=[10, 10],
                     rissanforderung="erhoeht", sproede=True)
    genau.tragsicherheit_wahl = RechenwahlEintrag(
        kriechzahl=1.0, werkstoffsaetze=charakteristisch(genau),
        rechenarten={genau.beton: Rechenart.PARABEL})
    genau.einwirkung("Feld", M_Ed=60, N_Ed=-200, V_Ed=50)
    genau.quasistaendig.lastfall("Dauerlast", M_Ed=30)
    genau.quasistaendig.wahl = Gebrauchswahl(kriechzahl=1.0,
                                             rechenarten={genau.beton: Rechenart.BLOCK})
    genau.haeufig.lastfall("Gebrauch", M_Ed=45)
    genau.haeufig.wahl = Gebrauchswahl(kriechzahl=2.0)
    genau.knickfall("Stütze", N_Ed=-600, M_Ed_1=10, laenge=3.0)
    genau.knicken_wahl_verformung = KnickVerformungswahl(
        werkstoffsaetze=charakteristisch(genau))
    genau.knicken_wahl_widerstand = KnickWiderstandswahl(
        rechenarten={genau.beton: Rechenart.PARABEL})

    # Die Platte «Block» haelt die Tragsicherheit mit der 0.85·x-Vereinfachung,
    # einmal bei festem Moment -- dort zeigt die Probe die Normalkraft --,
    # rechnet die Stahlspannung von Hand und knickt gegen dieselbe Linie.
    block = p.platte("Block", h=220, x=[10, 10], y=[8, 8])
    block.tragsicherheit_wahl = RechenwahlEintrag(rechenarten={block.beton: Rechenart.BLOCK})
    block.einwirkung("Feld", M_Ed=25, V_Ed=30)
    block.einwirkung("Rand", M_Ed=-15, N_Ed=-100).art = "M_konstant"
    block.quasistaendig.lastfall("Dauerlast", M_Ed=12)
    block.quasistaendig.wahl = Gebrauchswahl(
        rechenarten={block.beton: Rechenart.HANDRECHNUNG})
    block.knickfall("Wand", N_Ed=-400, M_Ed_1=5, laenge=2.5)
    block.knicken_wahl_widerstand = KnickWiderstandswahl()

    ohne = p.platte("Ohne x", h=250, x=[0, 0], y=[12, 12])
    ohne.einwirkung("Feld", M_Ed=30, V_Ed=20)
    ohne.verformungsfall("Feld", w=2.0, laenge=4.0)

    konsole = p.platte("Konsole", h=250, x=[12, 12], y=[40, 10])
    konsole.einwirkung("Feld", M_Ed=40, V_Ed=50)
    konsole.einwirkung("Schräg", M_Ed=30, N_Ed=-500).art = "naechster_Punkt"

    # Gemischte Werte, je Material gewählt (2026-11-20): in der Tragsicherheit
    # der Beton charakteristisch und der Stahl mit Bemessungswerten, von
    # Hand -- ein Widerstand heisst dann R --, in der Stahlspannung umgekehrt,
    # dazu eine Spannung-Dehnung-Analyse.
    gemischt = p.platte("Gemischt", h=250, x=[12, 10], y=[10, 10])
    gemischt.tragsicherheit_wahl = RechenwahlEintrag(
        werkstoffsaetze={gemischt.beton: Werkstoffsatz.CHARAKTERISTISCH})
    gemischt.einwirkung("Feld", M_Ed=50, V_Ed=40)
    gemischt.quasistaendig.lastfall("Dauerlast", M_Ed=25)
    gemischt.quasistaendig.wahl = Gebrauchswahl(
        werkstoffsaetze={gemischt.beton: Werkstoffsatz.BEMESSUNG})
    gemischt.spannungsfall("Gemischt", art="moment_kruemmung",
                           werkstoffsaetze={gemischt.beton: Werkstoffsatz.CHARAKTERISTISCH})

    # Die gezeichneten Querschnitte: so steht jede Wahl einmal da. Fünf
    # aus Stahlbeton, Spannbeton, Stahl und Holz (:mod:`.beispiele_analysen`),
    # dazu zwei im Verbund, einer mit Dübeln.
    p.querschnittsanalysen.append(analysen.kastentraeger(p.freie_kennung("a")))
    p.querschnittsanalysen.append(analysen.stuetze(p.freie_kennung("a")))
    p.querschnittsanalysen.append(analysen.spannbeton(p.freie_kennung("a")))
    p.querschnittsanalysen.append(analysen.stahltraeger(p.freie_kennung("a")))
    p.querschnittsanalysen.append(analysen.holztraeger(p.freie_kennung("a")))
    p.querschnittsanalysen.append(verbund.traeger(p.freie_kennung("a")))
    p.querschnittsanalysen.append(verbund.traeger_mit_duebeln(p.freie_kennung("a")))

    # Zwei Balkensysteme: eines, das alles einmal braucht, und eines, das
    # sich nicht rechnen lässt -- dazu ein Rahmen im Raum. Dazu jede Lage
    # beim Durchstanzen, eine Wandscheibe als Fachwerkmodell, eine Wand aus
    # Mauerwerk, jede Spielart von Grundbruch, Setzung und Pfahl, ein Hang und
    # die Wände für ihren Erddruck, dazu Gebäude im Schnee.
    _alles_einmal(p, decke, p.querschnittsanalysen[0])
    _beweglich(p)
    _raumrahmen(p, decke, p.querschnittsanalysen[0])
    _analytisch(p)
    _decken(p)
    _durchstanzstellen(p)
    _fachwerkmodell(p)
    mauerwerk.waende(p)
    boden = _boeden(p)
    _grundbrueche(p, boden)
    _setzungen(p, boden)
    _pfaehle(p, boden)
    boeschung.boeschungen(p)
    _erddruecke(p, boden)
    _lastgebaeude(p)
    _gebaeude(p)
    # Zwei Verbundstützen und zwei Blechverbunddecken zuletzt: so behalten
    # die Analysen davor ihre Kennung.
    p.querschnittsanalysen.append(verbund.stuetze(p.freie_kennung("a")))
    p.querschnittsanalysen.append(verbund.rohr(p.freie_kennung("a")))
    p.querschnittsanalysen.append(verbund.blechdecke(p.freie_kennung("a")))
    p.querschnittsanalysen.append(verbund.hinterschnittene_blechdecke(p.freie_kennung("a")))
    # Die Fundamente ganz zuletzt, und nach ihnen die Stützmauern, mit ihren eigenen Böden: so behält jedes
    # Material davor seine Kennung.
    beispiele_fundament.fundamente(p)
    beispiele_stuetzmauer.stuetzmauern(p)
    beispiele_verbindung.verbindungen(p)
    return p


def _decken(p: Projekt) -> None:
    """
    Drei Decken. Die des Kolloquiums 4 (Stahlbeton II): eine Platte auf
    einer Wand und drei Stützen, Träger in zwei Stufen, fest
    30 % in x, und als einziger Lastfall q_d = 18.6 kN/m² auf der ganzen
    Platte, das Eigengewicht darin. Und eine, die jede Wahl einmal braucht:
    zwei Platten verschiedener Dicke in einem L, automatisch aufgeteilt, mit
    einer Zone, einer eingespannten Wand, einem Rand an einer Symmetrieachse
    und einer Stütze mit Stützenbereich von Hand -- daneben eine schiefe
    Platte, deren Streifen ihren Rändern folgen. Sie hat die Lastfälle und
    Kombinationen einer frischen Decke und jede Art Last: auf einer ganzen
    Platte, gezeichnet, längs einer Linie und an einem Punkt. Die erste
    zeigt m_x, m_y, die Lager und M und V des Trägers T4, der auf den drei
    anderen liegt; die zweite jedes Bild der Streifenmethode einmal. Die
    dritte ist die erste nach der FEM, T4 als Unterzug 300 mm unter der
    Platte, mit einem Schnitt quer durch die Felder: sie zeigt jedes Bild
    der Platte einmal, auch die Durchbiegung, das längs des Schnitts und M
    und V von T4.
    """
    beton = _erstes(p, "beton")
    k4 = p.decke("Kolloquium 4", aufteilung="fest", anteil=30.0)
    k4.platte([(0, 0), (9, 0), (9, 5.5), (0, 5.5)], beton=beton, h=240)
    k4.lager((0, 0), (9, 0))
    for x in (0.5, 4.5, 8.5):
        k4.stuetze((x, 5.0))
        k4.traeger_legen((x, 0), (x, 5.5), stufe=2)
    k4.traeger_legen((0, 5.0), (9, 5.0))
    q_d = k4.lastfall("q_d")
    k4.plattenlast(q_d, "P1", 18.6)
    for groesse in ("m_x", "m_y", "lager"):
        k4.diagramm(q_d, groesse)
    for groesse in BALKENGROESSEN:
        k4.diagramm(q_d, groesse, "T4")

    el = p.decke("Jede Wahl", streifenbreite=0.5)
    el.platte([(0, 0), (6, 0), (6, 4), (0, 4)], beton=beton, h=220)
    el.platte([(0, 4), (6, 4), (6, 7), (3, 7), (0, 7)], beton=beton, h=280)
    el.lager((0, 0), (6, 0))
    el.lager((6, 0), (6, 4), eingespannt=True)
    el.lager((0, 0), (0, 7))
    el.lager((0, 7), (3, 7))
    el.lager((3, 7), (6, 7), vertikal=False, eingespannt=True)
    el.stuetze((6, 7), b_x=400, b_y=250, bereich_von_hand=True, l_x=1.2, l_y=0.8)
    el.zone([(0, 0), (2, 0), (2, 4), (0, 4)], anteil=100.0)
    schief = [(9.0, 0.0), (13.0, 0.0), (14.0, 3.0), (10.0, 3.0)]
    el.platte(schief, beton=beton, h=200, richtungen_von_hand=True, richtung_1=0.0,
              richtung_2=math.degrees(math.atan2(3.0, 1.0)))
    for a, b in zip(schief, schief[1:] + schief[:1]):
        el.lager(a, b)
    gzt = el.standardfaelle()
    for groesse in (*STREIFENGROESSEN, "lager"):
        el.diagramm(gzt, groesse)
    _, auflast, nutzlast = el.lastfaelle
    el.plattenlast(auflast, "P2", 1.5)
    el.linienlast(auflast, (1, 6.5), (5, 6.5), wert=8.0)
    el.flaechenlast(nutzlast, [(3, 1), (5, 1), (5, 3), (3, 3)], wert=5.0)
    el.punktlast(nutzlast, (12.5, 2.0), wert=30.0)

    fem = p.decke("Kolloquium 4 nach FEM", verfahren="fem", netzweite=0.5)
    fem.platte([(0, 0), (9, 0), (9, 5.5), (0, 5.5)], beton=beton, h=240)
    fem.lager((0, 0), (9, 0))
    for x in (0.5, 4.5, 8.5):
        fem.stuetze((x, 5.0))
        fem.traeger_legen((x, 0), (x, 5.5))
    fem.traeger_legen((0, 5.0), (9, 5.0), h_T=300.0)
    schnitt = fem.schnitt((0, 2.5), (9, 2.5))
    q_d = fem.lastfall("q_d")
    fem.plattenlast(q_d, "P1", 18.6)
    for groesse in PLATTENGROESSEN:
        fem.diagramm(q_d, groesse)
    fem.diagramm(q_d, "m_x", schnitt)
    for groesse in BALKENGROESSEN:
        fem.diagramm(q_d, groesse, "T4")


#: Die drei Wandscheiben des Fachwerkmodells, je mit ihrem Namen und wie sie
#: gesucht wird (:func:`_wandscheibe`).
WANDSCHEIBEN = (("Wandscheibe mit Türe", "gs"),
                ("Wandscheibe, Zug waagrecht und senkrecht", "zug"),
                ("Wandscheibe mit Türe, SIMP", "simp"))


def _fachwerkmodell(p: Projekt) -> None:
    """
    Eine Wandscheibe 6 × 3 m mit einer Türe, links fest, rechts auf einem
    Rollenlager, oben zwei Lasten -- eine schräg. Gesucht im Raster von 1 m;
    dieselbe Wand noch einmal mit «Zug nur waagrecht und senkrecht», im
    Raster von 0.5 m, und ein drittes Mal nach dem Verfahren SIMP, im Netz
    von 0.2 m. Ihre Fachwerke sucht erst :func:`jeder_nachweis`.
    """
    for name, art in WANDSCHEIBEN:
        _wandscheibe(p.fachwerkmodell(name), art)


@lru_cache(maxsize=None)
def _fachwerk_der_wandscheibe(art: str) -> GefundenesFachwerk:
    """Je Lauf einmal gesucht -- mit SIMP drei Sekunden, und das Beispiel entsteht oft."""
    f = FachwerkmodellEintrag(kennung="f", name="Wandscheibe")
    _wandscheibe(f, art)
    return f.suchen()


def _wandscheibe(f: FachwerkmodellEintrag, art: str = "gs") -> None:
    """
    Die Wand -- ``art`` sagt, wie sie gesucht wird: ``gs`` mit der Ground
    Structure, ``zug`` ebenso mit «Zug nur waagrecht und senkrecht», ``simp``
    nach dem Verfahren SIMP.
    """
    f.rasterweite = 0.5 if art == "zug" else 1.0
    f.zug_achsparallel = art == "zug"
    if art == "simp":
        f.verfahren, f.netzweite = Verfahren.SIMP, 0.2
    f.scheibe([(0, 0), (6, 0), (6, 3), (0, 3)])
    f.loch([(3.5, 0), (4.5, 0), (4.5, 2.2), (3.5, 2.2)])
    f.lager_setzen((0, 0))
    f.lager_setzen((6, 0), "y")
    f.last((2, 3), F_v=300)
    f.last((5, 3), F_h=50, F_v=200)


def _durchstanzstellen(p: Projekt) -> None:
    """
    Jede Lage der gestützten Fläche, jede Form der Stütze, jede
    Näherungsstufe und beide Wege zu k_e: eine Innenstütze mit Flächenlast;
    eine Rundstütze am Rand, k_e aus der Exzentrizität; eine Eckstütze, die
    ohne Durchstanzbewehrung aufgeht, mit den Randstreifen bis zum zweiten
    Rand (Figur 25); eine Randstütze in Stufe 3, deren r_s senkrecht zum Rand
    auf 2/3 · b_sr steigt; eine lange Ovalstütze in einer Bodenplatte, mit
    Momenten von Hand und einer Aussparung neben der Ecke; ein Wandende und
    eine Wandecke, an denen Stufe 2 wie Stufe 1 rechnet und für die es noch
    keinen Vorschlag gibt. Innen-, Rand- und Ovalstütze brauchen
    Durchstanzbewehrung; eine zweite Innenstütze trägt so viel, dass es einen
    Stahlpilz braucht.
    """
    p.durchstanzen("Innenstütze", b_x=400, b_y=400, V_d=900.0, q_d=14.0)
    p.durchstanzen("Mit Stahlpilz", b_x=400, b_y=400, V_d=1000.0)
    p.durchstanzen("Randstütze", lage="rand", form="rund", D=450, a_y=100, h=300,
                   ke="exzentrizitaet", e_y=80, V_d=500.0, q_d=12.0)
    p.durchstanzen("Eckstütze", lage="ecke", V_d=80.0)
    p.durchstanzen("Randstütze in Stufe 3", lage="rand", stufe="3", r_sx=0.8, r_sy=0.4,
                   m_sdx=40.0, m_sdy=60.0, V_d=150.0)
    oval = p.durchstanzen("Ovalstütze", plattenart="bodenplatte", form="oval", b_x=1200,
                          b_y=300, h=400, c=40, phi_x=20, phi_y=20, stufe="3", r_sx=2.0,
                          r_sy=1.6, m_sdx=180.0, m_sdy=150.0, V_d=1400.0, q_d=150.0)
    oval.aussparung([[700, 300], [1000, 300], [1000, 600], [700, 600]])
    p.durchstanzen("Wandende", lage="wandende", t=250, V_d=400.0)
    p.durchstanzen("Wandecke", lage="wandecke", t=250, V_d=300.0)


def _boeden(p: Projekt) -> Dict[str, str]:
    """
    Die Böden von Grundbruch, Setzung und Pfahl, je Name die Kennung. Was
    ein Boden nicht nennt, hat er vom Lockergestein; gesättigt wiegt er
    1 kN/m³ mehr. Auffüllung und Seeton wählen der Damm und ein Pfahl
    gemeinsam. Die Namen kommen in der Sprache der Seite.
    """
    boeden = (
        (T("Hangschutt"), dict(gamma=21.0, gamma_g=22.0, phi_k=33.0, c_k=6.0)),
        (T("Silt, sandig"), dict(gamma=21.0, gamma_g=22.0, phi_k=28.0, c_k=3.0)),
        (T("Seeton, vorbelastet"), dict(gamma=21.0, gamma_g=22.0, s_u=40.0)),
        (T("Ton, mittelsteif"), dict(gamma=21.0, gamma_g=22.0, s_u=60.0)),
        (T("Kiessand"), dict(M_E=1000.0, M_E_strich=3000.0)),
        (T("Ton, weich"), dict(M_E=4.0, M_E_strich=24.0)),
        (T("Auffüllung"), dict(gamma=19.0, gamma_g=20.0, M_E=8.0, M_E_strich=30.0, E_s=8.0)),
        (T("Seeton"), dict(gamma=18.0, gamma_g=19.0, s_u=25.0, M_E=5.0, M_E_strich=25.0,
                           E_s=6.0)),
        (T("Ton, siltig"), dict(M_E=7.0, M_E_strich=35.0)),
        (T("Kies, sandig"), dict(gamma=21.0, gamma_g=22.0, phi_k=34.0, E_s=50.0)),
        (T("Moräne"), dict(gamma=22.0, gamma_g=23.0, phi_k=36.0, c_k=5.0, E_s=100.0)),
        (T("Ton, steif"), dict(gamma=20.0, gamma_g=21.0, s_u=110.0, E_s=40.0)),
        (T("Kies"), dict(gamma=21.0, gamma_g=22.0, phi_k=35.0, E_s=80.0)),
    )
    return {name: p.eigener_boden(name=name, **werte).kennung for name, werte in boeden}


def _grundbrueche(p: Projekt, boden: Dict[str, str]) -> None:
    """
    Jede Lage des Grundwassers und beide Arten des Bodens: drainiert mit
    Kohäsion, geneigter Sohle, geneigtem Gelände, Auflast und dem
    Wasser im Gleitkörper, dazu eine Last, so schräg, dass die Klammer
    eines Lastneigungsfaktors unter null fällt; das Wasser über der Sohle
    -- im Lockergestein -- und auf ihrer Höhe, dort ein langer Streifen;
    undrainiert flach und tief eingebunden, einmal so schräg belastet,
    dass es keinen Widerstand gibt. Seit 2026-12-18 ein Streifen, je
    Meter, örtlich abgeschert, mit einem Moment wie im Beispiel 17.14 des
    Buches und einem so grossen, dass er kippt; dazu ein Rechteck,
    ausmittig in beiden Richtungen, einmal so weit längs, dass L' kürzer
    wird als b'.
    """
    hang = p.grundbruch("Hang", boden=boden["Hangschutt"], b=1.6, L=4.0, t=0.8, t1=2.0,
                        alpha=5.0, beta=15.0, q_Ed=10.0, delta_faktor=0.67)
    hang.kombination("Normal", N_Ed=900.0, T_Ed=120.0)
    hang.kombination("Steil", N_Ed=150.0, T_Ed=300.0)
    p.grundbruch("Ufer", b=1.5, L=1.5, t=1.0, t1=0.4).kombination(
        "Tragsicherheit", N_Ed=1200.0, T_Ed=100.0)
    p.grundbruch("Kai", boden=boden["Silt, sandig"], b=2.0, L=20.0, t=1.5,
                 t1=1.5).kombination("Tragsicherheit", N_Ed=2000.0, T_Ed=80.0)
    seeton = p.grundbruch("Seeton", boden=boden["Seeton, vorbelastet"], verhalten="undrainiert",
                          b=1.5, L=2.0, t=0.8, alpha=4.0, beta=10.0)
    seeton.kombination("Normal", N_Ed=300.0, T_Ed=40.0)
    seeton.kombination("Zu schräg", N_Ed=300.0, T_Ed=200.0)
    p.grundbruch("Schacht", boden=boden["Ton, mittelsteif"], verhalten="undrainiert", b=1.2,
                 L=1.2, t=2.0).kombination("Tragsicherheit", N_Ed=900.0, T_Ed=30.0)
    gabionen = p.grundbruch(T("Gabionen"), boden=boden["Kies"], form="streifen",
                            abscheren="oertlich", b=1.0, t=0.5, t1=5.0)
    gabionen.kombination(T("Tragsicherheit"), N_Ed=47.1, T_Ed=13.5, M_b=7.5)
    gabionen.kombination(T("Zu ausmittig"), N_Ed=47.1, T_Ed=13.5, M_b=20.0)
    stuetze = p.grundbruch(T("Stütze, ausmittig"), boden=boden["Moräne"], b=2.0, L=3.0, t=1.0,
                           t1=5.0)
    stuetze.kombination(T("Tragsicherheit"), N_Ed=1500.0, T_Ed=100.0, M_b=200.0, M_L=600.0)
    stuetze.kombination(T("Längs ausmittig"), N_Ed=1500.0, T_Ed=100.0, M_b=200.0, M_L=1200.0)


def _setzungen(p: Projekt, boden: Dict[str, str]) -> None:
    """
    Das Beispiel der Tabelle 8.4 des Kapitels -- ein Bauwerk 15 × 8 m, starr,
    auf Kiessand über Ton; der Kiessand setzt sich dort nicht, hier fast
    nicht --, das mit 20 mm nicht aufgeht; dazu ein schlaffer Damm mit
    Wiederbelastung, eine Berechnung ohne Schicht und, seit 2026-12-18, ein
    starrer Streifen.
    """
    bauwerk = p.setzung("Bauwerk", B=8.0, L=15.0, q_E=60.0, s_zul=20.0, dz=1.0)
    bauwerk.schicht("Kiessand", d=5.0, boden=boden["Kiessand"])
    bauwerk.schicht("Ton", d=4.0, boden=boden["Ton, weich"])
    damm = p.setzung("Damm", B=6.0, L=40.0, steifigkeit="schlaff", q_W=20.0, q_E=80.0,
                     s_zul=120.0)
    damm.schicht("Auffüllung", d=1.5, boden=boden["Auffüllung"])
    damm.schicht("Seeton", d=6.0, boden=boden["Seeton"])
    damm.schicht("Ton", d=4.0, boden=boden["Ton, siltig"])
    p.setzung("Ohne Schicht")
    streifen = p.setzung(T("Streifen", zusammenhang="fundament"), form="streifen", B=1.2,
                         q_W=20.0, q_E=100.0, s_zul=30.0)
    streifen.schicht(T("Auffüllung"), d=1.0, boden=boden["Auffüllung"])
    streifen.schicht(T("Ton"), d=5.0, boden=boden["Ton, siltig"])


def _pfaehle(p: Projekt, boden: Dict[str, str]) -> None:
    """
    Jede Spielart des Pfahls. Ein Bohrpfahl im Kies, das Grundwasser teilt
    eine Schicht, die oberste trägt nicht; sein Fuss schert örtlich ab, in
    der Moräne liegt K über K_0, und er wird auch gezogen, quer mit einem
    Moment am frei drehbaren Kopf. Ein Bohrpfahl im Ton, undrainiert an
    Mantel und Fuss, der auf Druck nicht aufgeht, der Kopf eingespannt --
    sein Moment zählt dann nicht. Ein Mikropfahl mit Rohr aus einem
    statischen Versuch, ohne Schichten und darum ohne Steifigkeit, mit
    Abrostung und η_i über dem Regelwert; einer mit Vollstab aus Erfahrung,
    die Mantelreibung aus dem geotechnischen Bericht, der Spitzendruck
    eingegeben, quer leicht belastet -- und schon das trägt er nicht: ein
    gezogener Stab hält quer wenig, und am Terrain drückt er den Kies
    stärker, als dieser hält.
    """
    kies = p.pfahl("Kies, örtlich", D=900.0, L=12.0, t_K=1.0, t_w=4.0, spitze="rechnen")
    kies.schicht("Auffüllung", d=2.5, boden=boden["Auffüllung"], mantel="eingeben", q_s=0.0)
    kies.schicht("Kies, sandig", d=7.0, boden=boden["Kies, sandig"], K=0.44)
    kies.schicht("Moräne", d=20.0, boden=boden["Moräne"], K=0.6, delta_faktor=0.8)
    kies.kombination("Druck", N_Ed=2000.0, H_Ed=150.0, M_Ed=80.0)
    kies.kombination("Zug", N_Ed=-300.0)

    ton = p.pfahl("Ton, undrainiert", D=1200.0, L=15.0, t_K=0.5, t_w=1.0, spitze="rechnen",
                  abscheren="allgemein", n=16, phi_l=26.0, kopf="eingespannt")
    ton.schicht("Seeton", d=8.0, boden=boden["Seeton"], verhalten="undrainiert", alpha=0.6)
    ton.schicht("Ton, steif", d=20.0, boden=boden["Ton, steif"], verhalten="undrainiert",
                alpha=0.9)
    ton.kombination("Druck", N_Ed=6000.0, H_Ed=300.0, M_Ed=200.0)

    rohr = p.pfahl("Mikropfahl, Versuch", art="mikropfahl", D=200.0, L=8.0, t_K=0.5,
                   grundlage="statisch", R_ak=900.0, R_ak_zug=700.0, d_a=88.9, t_r=8.0,
                   dt=1.0, eta_i=0.9)
    rohr.kombination("Druck", N_Ed=450.0)
    rohr.kombination("Zug", N_Ed=-380.0)

    stab = p.pfahl("Mikropfahl, Stab", art="mikropfahl", D=150.0, L=6.0, t_K=0.0, t_w=10.0,
                   grundlage="erfahrung", tragglied="stab", d_a=40.0, dt=2.0,
                   spitze="eingeben", q_b=2500.0)
    stab.schicht("Kies", d=12.0, boden=boden["Kies"], mantel="eingeben", q_s=120.0)
    stab.kombination("Zug", N_Ed=-150.0, H_Ed=5.0)


def _erddruecke(p: Projekt, boden: Dict[str, str]) -> None:
    """
    Was die Wände des Beispiels nie zeigen. Eine Stützmauer, um 10° geneigt,
    hinter ihr Gelände, das um 20° ansteigt, mit Auflast, auf Hangschutt
    über Moräne: der Keil knickt an der Grenze, wo die Kohäsion den Erddruck
    unter null drückte, gilt er ohne sie, und ein Hinweis nennt für so
    steiles Gelände den erhöhten aktiven Erddruck. Eine glatte Wand im
    Kies, erhöht aktiv, das Gelände fallend, mit Grundwasser. Eine Wand im
    Seeton, undrainiert, oben mit dem kleinsten Erddruck von 5 kN/m². Der
    Erdwiderstand mit Wasser und Kohäsion, ohne die veränderliche Auflast
    in der Bemessung. Und eine Wand ohne Schicht, die sagt, was fehlt.
    """
    mauer = p.erddruck(T("Geneigte Stützmauer"), H=5.0, alpha=10.0, beta=20.0, q_G=5.0,
                       q_Q=10.0, zugzone="ohne_kohaesion")
    for name, d in ((T("Hangschutt"), 2.0), (T("Moräne"), 4.0)):
        mauer.schicht(name, d=d, boden=boden[name])
    kies = p.erddruck(T("Erhöht aktiv"), art="erhoeht", H=4.0, alpha=-5.0, beta=-10.0,
                      wandreibung="glatt", grundwasser="mit", t_w=2.0)
    kies.schicht(T("Kies"), d=4.5, boden=boden["Kies"])
    ton = p.erddruck(T("Undrainierter Ton"), H=3.0, q_Q=5.0)
    ton.schicht(T("Seeton"), d=3.0, boden=boden["Seeton"], verhalten="undrainiert")
    passiv = p.erddruck(T("Erdwiderstand mit Wasser"), art="passiv", H=2.5, q_Q=10.0,
                        grundwasser="mit", t_w=0.5)
    passiv.schicht(T("Silt, sandig"), d=3.0, boden=boden["Silt, sandig"])
    p.erddruck(T("Wand ohne Schicht"))


def _lastgebaeude(p: Projekt) -> None:
    """
    Was die Halle des Beispiels nie zeigt. Ein grosses Flachdach in den
    Bergen, dem Wind ausgesetzt, neben einem höheren Bau: der höhere
    Beiwert, das Dreieck und der Überhang am Dachrand. Ein steiles
    Pultdach mit Schneefang, geschützt und tief gelegen, wo der kleinste
    Wert gilt; das Dreieck reicht über das Dach hinaus. Eine Hütte über
    2000 m: dort gilt die Norm nicht, und sie sagt es. Im Wind steht das
    Flachdach am See, mit Toren links, das Pultdach in der Stadt, mit einem
    Staudruck von Hand; ein Turm dort ist so schlank, dass keine Tabelle gut
    passt und c_d nicht ohne Weiteres 1.0 ist.
    """
    p.lastgebaeude(T("Flachdach neben Hochbau"), H_M=1000.0, zuschlag="+200",
                   windlage="ausgesetzt", b=30.0, d=24.0, dachform="flach", hoehensprung="mit",
                   delta_h=4.0, h=9.0, staudruck="1.3", gelaende="II", undichtheit="A")
    p.lastgebaeude(T("Pultdach mit Schneefang"), H_M=350.0, zuschlag="-200",
                   windlage="geschuetzt", b=12.0, d=5.0, dachform="pult", alpha=40.0,
                   schneefang="mit", C_T=0.9, hoehensprung="mit", delta_h=3.0, h=8.0,
                   staudruck="eigen", q_p0=2.4, gelaende="IV")
    p.lastgebaeude(T("Hütte über 2000 m"), H_M=2400.0)
    p.lastgebaeude(T("Turm in der Stadt"), H_M=450.0, b=10.0, d=6.0, dachform="flach", h=36.0,
                   gelaende="IV", beiwerte="34")


def _gebaeude(p: Projekt) -> None:
    """
    Was das Wohnhaus des Beispiels nie zeigt. Ein Lager mit T_1 von Hand und
    ohne Kern -- die Kraefte je Geschoss bleiben ohne Verteilung --, in
    Zone Z3b auf Baugrund E, Bauwerksklasse III: in x liegt T_1 unter T_B
    (31), in y zwischen T_C und T_D (33) und ueber 4 T_C, (39) geht dort
    nicht auf. Sein Grundriss ist nicht regelmaessig und das Dach schwerer
    als das Erdgeschoss: das Verfahren gilt nicht. Ein schlanker Turm auf
    einem Kern aus einer Winkelwand, deren y und z keine Hauptachsen sind,
    oben duenner als unten -- in y schwingt er langsamer als T_D (34) --,
    duktil bemessen mit q = 3.0: dafuer steht der graue Satz zu den Waenden.
    Und ein Gebaeude, dessen Dach noch keinen Kern hat: es rechnet nicht.
    """
    lager = p.gebaeude("Lager, von Hand", zone="Z3b", baugrund="E", bauwerksklasse="III",
                       q_x=2.0, schwingzeit="hand", T1_x=0.05, T1_y=1.2,
                       grundriss_regelmaessig=False)
    lager.geschoss("Halle", h=5.0, G_k=1200.0, Q_k=2000.0, psi_2=0.8)
    lager.geschoss("Dach", h=4.0, G_k=3000.0)
    winkel, duenn = (_tragwand(p.freie_kennung("a"), name,
                               [[0, 0], [4000, 0], [4000, t], [t, t], [t, 2000], [0, 2000]],
                               _erstes(p, "beton"))
                     for name, t in (("Winkelwand", 250), ("Winkelwand, oben", 200)))
    p.querschnittsanalysen += [winkel, duenn]
    turm = p.gebaeude("Turm", zone="Z2", baugrund="D", q_x=3.0, q_y=3.0)
    for i in range(1, 9):
        turm.geschoss(f"{i}. OG", h=3.0, G_k=600.0, Q_k=200.0,
                      kern=(winkel if i <= 4 else duenn).kennung, eta_EI=0.4)
    ohne = p.gebaeude("Kern ohne Querschnitt")
    ohne.geschoss("EG", h=3.0, G_k=1000.0, kern=winkel.kennung)
    ohne.geschoss("Dach", h=3.0, G_k=800.0)


def _tragwand(kennung: str, name: str, ecken: list, beton: str) -> QuerschnittsanalyseEintrag:
    """Ein Kern fuer das Erdbeben: ein Polygon aus Beton, ohne Bewehrung und ohne Lastfall."""
    a = QuerschnittsanalyseEintrag.neu(kennung=kennung, name=name)
    a.polygon(ecken, material=beton)
    return a


def _wand(a: QuerschnittsanalyseEintrag, y1: float, z1: float, y2: float, z2: float, *,
          beton: str, stahl: str) -> None:
    """
    Eine Wand eines Kerns: ein Rechteck von (y1, z1) bis (y2, z2) in mm, an
    beiden langen Seiten Staebe ⌀ 12 alle 150 mm, die Achsen 50 mm vom Rand.
    """
    a.polygon([[y1, z1], [y2, z1], [y2, z2], [y1, z2]], material=beton)
    in_y = y2 - y1 >= z2 - z1
    for lage in ((z1 + 50, z2 - 50) if in_y else (y1 + 50, y2 - 50)):
        anfang, ende = (([y1 + 50, lage], [y2 - 50, lage]) if in_y
                        else ([lage, z1 + 50], [lage, z2 - 50]))
        a.stablinie(anfang, ende, art="teilung", durchmesser=12, teilung=150, stahl=stahl)


def _erstes(p: Projekt, art: str) -> str:
    """Die Kennung des ersten Materials dieser Art im Projekt -- kurz, weil oft gebraucht."""
    return erstes_material(p.materialien, art)


def _alles_einmal(p: Projekt, decke: QuerschnittEintrag,
                  analyse: QuerschnittsanalyseEintrag) -> None:
    """
    Jede Vorlage, Kennwerte von Hand, Platte und Analyse als Querschnitt,
    beide mit E_eq; jede Form der Stahlprofile um beide Achsen -- ohne Stab,
    ausser dem HEB --, das Rundrohr ohne Achse, das Doppel-T ohne Stab; ein
    Beton und ein Baustahl des Projekts und ein eigenes Material, ein
    weicherer Beton; ein Stab mit dem Material gemäss Querschnitt; Gelenke
    und ein Knoten, dessen Drehung keine Steifigkeit hat; Federn am Lager,
    Bettung, feste Linienlager mit und ohne Stab; jede Lastart, auch
    projiziert; Lager, die sich verschieben und drehen -- an einer Feder
    deren Fusspunkt, am festen Lager die Verschiebung selbst.
    """
    s = p.balkensystem("Alles einmal")
    beton = s.beton("b1")
    baustahl = s.baustahl(_erstes(p, "baustahl"))
    weich = s.eigenes_material("Fundamentbeton", E=15000.0, rho=2500.0)
    q = {
        "rechteck": s.querschnitt("Balken 300×500", "rechteck", b=300.0, h=500.0),
        "kreis": s.querschnitt("Rundstütze", "kreis", d=400.0),
        "kreisring": s.querschnitt("Rohr", "kreisring", D=168.3, t=10.0),
        "rechteckrohr": s.querschnitt("Hohlprofil", "rechteckrohr", b=200.0, h=300.0, t=12.5),
        "t": s.querschnitt("Plattenbalken", "t", b=1200.0, h=600.0, b_w=300.0, h_f=200.0),
        "doppel_t": s.querschnitt("Walzprofil", "doppel_t", b=300.0, h=300.0,
                                  t_f=19.0, t_w=11.0),
        "trapez": s.querschnitt("Fundamentbalken", "trapez", b_o=600.0, b_u=400.0, h=500.0),
    }
    s.querschnitt_mit_kennwerten("Von Hand", A=15000.0, I=120.0)
    # E_eq der Platte -- in x, Zug unten --, auch ohne Stab gesucht und hergeleitet.
    s.querschnitt_aus("Deckenstreifen", "platte", decke, E_eq={"M": 20.0})
    kasten = s.querschnitt_aus("Kasten", "analyse", analyse, E_eq={"N": -100.0, "M": 200.0})
    heb = s.stahlprofil("Träger", "HEB 300")
    for profil in ("HEA 200", "UPE 200", "UNP 200", "RRK 200 x 100 x 8"):
        for achse in ("y", "z"):
            s.stahlprofil(f"{profil} um {achse}", profil, achse)
    s.stahlprofil("Rundrohr", "ROR 219.1 x 8", "z")
    gebettet = s.linie((0, 0), (8, 0), querschnitt=q["rechteck"], material=beton,
                       quer="feder", k_quer=20000.0)
    stuetze = s.linie((8, 0), (8, 3), querschnitt=q["kreis"], material=beton)
    sparren = s.linie((8, 3), (12, 5), querschnitt=q["t"], material=beton)
    s.linie((12, 5), (12, 0), querschnitt=q["kreisring"], material=baustahl,
            gelenk_anfang=True, gelenk_ende=True)
    stahl = s.linie((12, 0), (15, 0), querschnitt=heb, material=baustahl,
                    gelenk_anfang=True)
    aufgelegt = s.linie((15, 0), (17, 0), querschnitt=q["trapez"], material=weich,
                        quer="fest")
    s.linie((17, 0), (17, -1), quer="fest")
    s.linie((15, 0), (15, 2), querschnitt=q["rechteckrohr"], material=baustahl)
    s.linie((15, 2), (17, 2), querschnitt=kasten, material=MATERIAL_DES_QUERSCHNITTS)
    s.lager_an((0, 0), "gelenkig", z="feder", k_z=50000.0, phi="feder", k_phi=10000.0)
    s.lager_an((12, 0), "gelenkig")
    g = s.lastfall("Eigengewicht", eigengewicht=True)
    w = s.lastfall("Schnee und Wind")
    s.stablast(g, gebettet, wert=5.0, wert_b=15.0)
    s.stablast(g, gebettet, art="linienmoment", wert=2.0)
    s.stablast(g, sparren, wert=4.0)
    s.stablast(g, aufgelegt, wert=10.0)
    s.knotenlast(g, (8, 3), 5.0, art="moment")
    s.stablast(w, sparren, wert=3.0, projiziert=True)
    s.stablast(w, stuetze, art="einzellast", wert=8.0, stelle=50.0, richtung="quer")
    s.stablast(w, stahl, art="moment", wert=4.0, stelle=50.0)
    s.knotenlast(w, (8, 3), 10.0, richtung="waagrecht")
    # Benannt wie die vorgegebenen Verschiebungen u_s der Herleitung: ein
    # Name, der in jeder Sprache gilt.
    setzung = s.lastfall("u_s")
    s.knotenlast(setzung, (0, 0), 10.0, art="verschiebung")
    s.knotenlast(setzung, (0, 0), 0.001, art="verdrehung")
    s.knotenlast(setzung, (0, 0), 2.0, art="verschiebung", richtung="waagrecht")
    s.knotenlast(setzung, (12, 0), 5.0, art="verschiebung")
    tragsicherheit = s.kombination("Tragsicherheit", (g, 1.35), (w, 1.5))
    # Jede Grösse einmal, eine auch für einen Lastfall allein.
    for groesse in DIAGRAMMGROESSEN:
        s.diagramm(tragsicherheit, groesse)
    s.diagramm(w, "M")
    s.diagramm(setzung, "M")


def _beweglich(p: Projekt) -> None:
    """Ein Träger auf zwei Rollen: nichts hält ihn waagrecht -- eine Meldung statt einer Zahl."""
    s = p.balkensystem("Beweglich")
    traeger = s.linie((0, 0), (5, 0), querschnitt=s.querschnitt("Rechteck", "rechteck"),
                      material=s.beton("b1"))
    s.lager_an((0, 0), "verschieblich")
    s.lager_an((5, 0), "verschieblich")
    s.stablast(s.lastfall("Last"), traeger, wert=10.0)


def _analytisch(p: Projekt) -> None:
    """
    Zwei Balkensysteme analytisch. Ein Rahmen, der vieles einmal braucht --
    ein dehnstarrer Riegel, eine doppelt so steife Stütze mit Gelenk, ein
    Federlager und eine Drehfeder, eine Gleich-, eine Dreieckslast, eine
    Einzellast, ein Moment, ein Lager, das sich senkt, und eine
    Kombination --, vereinfacht in EI und q. Dazu ein einfacher Balken mit
    q und F, allgemein: dort haengt die Stelle des groessten Moments davon
    ab, wie F zu qL steht, und steht nicht da.
    """
    s = p.balkensystem_analytisch(T("Rahmen in Zeichen"), steifigkeit_in="EI", lasten_in="q")
    links = s.linie((0, 0), (0, 1))
    riegel = s.linie((0, 1), (2, 1), ea="∞")
    s.linie((2, 1), (2, 0), ei=2, gelenk_anfang=True)
    s.lager_an((0, 0), "eingespannt", phi="feder", k_phi=3)
    s.lager_an((2, 0), "gelenkig", x="feder", k_x="1/2")
    # Die Lastfaelle heissen nach ihren Zeichen: ein deutscher Name hoebe
    # die Sperrklinke der Sprachen (wie «u_s» im Balkensystem).
    g = s.lastfall("q")
    w = s.lastfall("q, F, M")
    setzung = s.lastfall("u_s")
    s.stablast(g, riegel)
    s.stablast(w, links, wert=0, wert_b=1, richtung="waagrecht")
    s.stablast(w, riegel, art="einzellast", wert=2, stelle="1/3")
    s.knotenlast(w, (2, 1), "1/2", art="moment")
    s.knotenlast(setzung, (2, 0), art="verschiebung")
    tragsicherheit = s.kombination("GZT", (g, 1.35), (w, 1.5))
    for fall, groesse in ((g, "M"), (w, "uz"), (setzung, "M"), (tragsicherheit, "verschiebung")):
        s.diagramm(fall, groesse)

    b = p.balkensystem_analytisch(T("Balken mit q und F"))
    balken = b.linie((0, 0), (1, 0))
    b.lager_an((0, 0), "gelenkig")
    b.lager_an((1, 0), "verschieblich")
    lf = b.lastfall("q und F")
    b.stablast(lf, balken)
    b.stablast(lf, balken, art="einzellast", stelle="1/4")
    b.diagramm(lf, "M")


def _raumrahmen(p: Projekt, decke: QuerschnittEintrag,
                analyse: QuerschnittsanalyseEintrag) -> None:
    """
    Ein Rahmen im Raum, der alles einmal braucht: Stützen aus Beton, Stahl
    und Holz, je mit anderem Lager -- eingespannt, gelenkig mit Drehfeder,
    verschieblich und in y gehalten --, Riegel in x und y, einer gedreht und
    einer mit Gelenk, ein geneigter Kragarm, ein gebetteter Fundamentbalken;
    Querschnitte nach Vorlage, als Profil -- dazu ein Rundrohr ohne Stab,
    mit I_z wie I_y --, von Hand, aus einer Platte mit E_eq und aus einer
    Querschnittsanalyse, deren I_T sie dafür rechnet -- beide mit dem
    Material gemäss Querschnitt --, ein eigenes Material mit G; Lasten in
    jeder Richtung, Torsion, projiziert, an Knoten. Die Analyse nimmt die
    massgebenden Stellen ihres Stabs als Lastfälle zurück, mit M_z, V_y und T.
    """
    s = p.balkensystem3d("Raumrahmen")
    beton = s.beton("b1")
    stahl = s.baustahl(_erstes(p, "baustahl"))
    holz = s.eigenes_material("Brettschichtholz", E=11500.0, rho=480.0, G=650.0)
    balken = s.querschnitt("Balken 300×500", "rechteck", b=300.0, h=500.0)
    heb = s.stahlprofil("Stütze", "HEB 300")
    hand = s.querschnitt_mit_kennwerten("Holzstütze", A=40000.0, I_y=133.3, I_z=133.3,
                                        I_T=225.0)
    streifen = s.querschnitt_aus("Deckenstreifen", "platte", decke, E_eq={"M": 20.0})
    kasten = s.querschnitt_aus("Kasten", "analyse", analyse)
    # Kein Kreis: das System liest die Werte der Analyse, ihre Nachweise seine Stellen.
    analyse.aus_system.system = s.kennung
    s.stahlprofil("Rundrohr", "ROR 219.1 x 8")
    s.linie((0, 0, 0), (0, 0, 3), querschnitt=balken, material=beton)
    s.linie((6, 0, 0), (6, 0, 3), querschnitt=heb, material=stahl, drehung=90.0)
    s.linie((0, 4, 0), (0, 4, 3), querschnitt=hand, material=holz)
    riegel_x = s.linie((0, 0, 3), (6, 0, 3), querschnitt=heb, material=stahl, gelenk_ende=True)
    riegel_y = s.linie((0, 0, 3), (0, 4, 3), querschnitt=balken, material=beton, drehung=30.0)
    kragarm = s.linie((6, 0, 3), (6, 2, 4), querschnitt=heb, material=stahl)
    s.linie((0, 4, 3), (6, 0, 3), querschnitt=kasten, material=MATERIAL_DES_QUERSCHNITTS)
    s.linie((0, 4, 3), (-2, 4, 3), querschnitt=streifen, material=MATERIAL_DES_QUERSCHNITTS)
    fundament = s.linie((0, 0, 0), (6, 0, 0), querschnitt=balken, material=beton,
                        quer_z="feder", k_quer_z=20000.0, laengs="feder", k_laengs=5000.0)
    s.lager_an((0, 0, 0), "eingespannt")
    s.lager_an((6, 0, 0), "gelenkig", phi_z="feder", k_phi_z=5000.0)
    s.lager_an((0, 4, 0), "verschieblich", y="fest", x="feder", k_x=10000.0)
    g = s.lastfall("Eigengewicht", eigengewicht=True)
    q = s.lastfall("Nutzlast und Wind")
    s.stablast(g, riegel_x, wert=8.0)
    s.stablast(q, riegel_x, wert=5.0, wert_b=10.0, richtung="z")
    s.stablast(q, riegel_y, wert=3.0, richtung="quer_y")
    s.stablast(q, kragarm, wert=4.0, projiziert=True)
    s.stablast(q, kragarm, art="einzellast", wert=6.0, stelle=100.0, richtung="quer_z")
    s.stablast(q, riegel_x, art="moment", wert=2.0, stelle=50.0, richtung="laengs")
    s.stablast(q, riegel_y, art="linienmoment", wert=1.0, richtung="x")
    s.stablast(q, fundament, art="einzellast", wert=12.0, stelle=50.0, richtung="laengs")
    s.knotenlast(q, (0, 4, 3), 5.0, richtung="x")
    s.knotenlast(q, (6, 0, 3), 3.0, richtung="y")
    s.knotenlast(g, (0, 0, 3), 4.0, art="moment", richtung="z")
    tragsicherheit = s.kombination("Tragsicherheit", (g, 1.35), (q, 1.5))
    # Jede Grösse einmal, eine auch für einen Lastfall allein.
    for groesse in DIAGRAMMGROESSEN3D:
        s.diagramm(tragsicherheit, groesse)
    s.diagramm(q, "T")
