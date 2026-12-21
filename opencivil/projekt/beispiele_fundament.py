"""
opencivil/projekt/beispiele_fundament.py -- die Fundamente des Prüfprojekts.

VERANTWORTUNG:
Die Einzel- und Streifenfundamente, die «Jeder Nachweis»
(:func:`opencivil.projekt.beispiele.jeder_nachweis`) einmal laut führt, und
aus denen die Sandbox ihre Beispiele lädt -- in einer eigenen Datei wie die
Böschungen (:mod:`opencivil.projekt.beispiele_boeschung`), damit
:mod:`opencivil.projekt.beispiele` unter tausend Zeilen bleibt.

Ihre beiden Böden legen sie selbst an, nach allen anderen Materialien des
Prüfprojekts: so behält jedes Material davor seine Kennung. Die Kennungen
ihrer Grundbrüche und Setzungen vergeben sie zuletzt, nach allen freien.
"""

from __future__ import annotations

from opencivil.core.sprache import T
from opencivil.fundament.bauteil import Kombinationsart
from opencivil.projekt.projekt import Projekt

GEBRAUCH = Kombinationsart.GEBRAUCH


def fundamente(p: Projekt) -> None:
    """
    Sechs Fundamente auf siltigem Kies und steifem Lehm, aus C30/37 und
    B500B. Wie die Stäbe am Rand enden, wählt die Rechnung: aufgebogen, wo
    3·d_v vom Rand der Stütze keine gerade Länge bleibt, beim breiten
    Streifen gerade.

    Eine Stütze 400 × 400 mm mit Moment auf einem Fundament 2.6 × 2.2 m,
    1.2 m tief, oben und unten bewehrt. Im Wind (N = 800 kN, M_x = 420 kNm,
    V_x = 60 kN) liegt die Resultierende ausserhalb des Kerns: die Fuge
    klafft am Rand, mit γ_G,inf mehr als mit γ_G,sup. Dazu eine Nutzlast mit
    Momenten in beiden Richtungen und eine quasi-ständige Kombination für
    die Setzung.

    Eine runde Stütze ⌀400 in der Bodenplatte: die Vertiefung 2.2 × 2.2 m,
    0.7 m dick, mit senkrechten Seiten unter einer Platte von 0.3 m. Durch
    den Schnitt in der Platte geht, was die Pressung unter der Sohle
    ausserhalb von ihm trägt. Dieselbe Vertiefung mit schrägen Seiten: der
    Schnitt umschliesst die ganze Sohle, und durch die Platte geht nichts;
    der Querschnitt ist kein Rechteck mehr.

    Ein Streifen unter einer Aussenwand von 300 mm: 1.2 m breit, 0.5 m
    dick, die Bodenplatte nur innen, auf der Seite in +x; ausserhalb der Wand
    0.5 m Auffüllung über dem Fundament, die Sohle 1.0 m unter dem Terrain, im
    Lehm. Die Wand bringt N = 200 kN/m, M = 10 kNm/m und V = 12 kN/m.

    Ein breiter, dünner Streifen unter einer Wand von 250 mm, 3.0 × 0.35 m,
    auf dem Lehm: so weit hinaus bleibt gerade Länge.

    Ein Streifen 2.0 × 0.5 m unter einer Wand von 300 mm mit Moment, oben
    und unten bewehrt, auf dem Kies: mit N = 150 kN/m, M = 60 kNm/m und
    V = 20 kN/m klafft die Fuge, und die obere Bewehrung trägt das Gewicht
    über dem abgehobenen Rand.

    Alle sechs erfüllt, mit ihrem Grundbruch und ihrer Setzung. Die beiden
    letzten kamen am 2026-12-21 dazu und vergeben ihre gebundenen Kennungen
    nach den vier ersten: so behalten diese ihre.
    """
    kies = p.eigener_boden(name=T("Kies, siltig"), gamma=21.0, gamma_g=22.0, phi_k=33.0,
                           M_E=50.0, M_E_strich=150.0).kennung
    lehm = p.eigener_boden(name=T("Lehm, steif"), gamma=20.0, gamma_g=21.0, phi_k=27.0, c_k=5.0,
                           M_E=15.0, M_E_strich=45.0).kennung

    moment = p.einzelfundament(T("Stütze mit Moment"), B_x=2.6, B_y=2.2, h=0.6, c_x=0.4,
                               c_y=0.4, t=1.2, t1=3.5, h_A=0.6, phi_x=16.0, s_x=150.0,
                               phi_y=16.0, s_y=150.0, oben=True, phi_o=16.0, s_o=150.0)
    moment.schicht(T("Kies, siltig"), d=2.5, boden=kies)
    moment.schicht(T("Lehm, steif"), d=6.0, boden=lehm)
    moment.kombination(T("Wind"), N=800.0, M_x=420.0, V_x=60.0)
    moment.kombination(T("Nutzlast"), N=1300.0, M_x=90.0, M_y=50.0, V_x=15.0, V_y=10.0)
    moment.kombination(T("Quasi-ständig"), art=GEBRAUCH, N=900.0, M_x=40.0)

    platte = p.einzelfundament(T("Stütze in der Bodenplatte"), form="vertiefung",
                               seiten="senkrecht", B_x=2.2, B_y=2.2, h=0.7, h_P=0.3,
                               stuetzenform="rund", D=0.4, t=0.7, t1=3.0, h_A=0.0, phi_x=16.0,
                               s_x=150.0, phi_y=16.0, s_y=150.0)
    platte.schicht(T("Kies, siltig"), d=8.0, boden=kies)
    platte.kombination(T("Tragsicherheit"), N=1000.0, M_x=30.0, V_x=20.0)
    platte.kombination(T("Quasi-ständig"), art=GEBRAUCH, N=1000.0)

    wand = p.streifenfundament(T("Aussenwand"), form="vertiefung", seiten="geneigt",
                               plattenseiten="eine", B_x=1.2, h=0.5, h_P=0.3, c_x=0.3, t=1.0,
                               t1=3.0, h_A=0.5, phi_x=14.0, s_x=125.0, phi_y=14.0, s_y=125.0)
    wand.schicht(T("Lehm, steif"), d=8.0, boden=lehm)
    wand.kombination(T("Tragsicherheit"), N=200.0, M=10.0, V=12.0)
    wand.kombination(T("Quasi-ständig"), art=GEBRAUCH, N=150.0, M=5.0)

    breit = p.streifenfundament(T("Innenwand"), B_x=3.0, h=0.35, c_x=0.25, t=0.8,
                                t1=3.0, h_A=0.45, phi_x=12.0, s_x=125.0, phi_y=12.0, s_y=125.0)
    breit.schicht(T("Lehm, steif"), d=8.0, boden=lehm)
    breit.kombination(T("Tragsicherheit"), N=250.0)
    breit.kombination(T("Quasi-ständig"), art=GEBRAUCH, N=180.0)
    # Die Kennungen der gebundenen Einträge gleich, wie nach jeder Tat in der
    # Seite: eine Datei dieses Projekts trägt sie schon, und beim Öffnen
    # kommt keine dazu.
    p.gebundene_vergeben()

    schraeg = p.einzelfundament(T("Vertiefung mit schrägen Seiten"), form="vertiefung",
                                seiten="geneigt", B_x=2.2, B_y=2.2, h=0.7, h_P=0.3,
                                stuetzenform="rund", D=0.4, t=0.7, t1=3.0, h_A=0.0, phi_x=16.0,
                                s_x=150.0, phi_y=16.0, s_y=150.0)
    schraeg.schicht(T("Kies, siltig"), d=8.0, boden=kies)
    schraeg.kombination(T("Tragsicherheit"), N=1000.0, M_x=30.0, V_x=20.0)
    schraeg.kombination(T("Quasi-ständig"), art=GEBRAUCH, N=1000.0)

    kragt = p.streifenfundament(T("Wand mit Moment"), B_x=2.0, h=0.5, c_x=0.3, t=1.0, t1=3.0,
                                h_A=0.5, phi_x=14.0, s_x=125.0, phi_y=14.0, s_y=125.0, oben=True,
                                phi_o=14.0, s_o=125.0)
    kragt.schicht(T("Kies, siltig"), d=8.0, boden=kies)
    kragt.kombination(T("Tragsicherheit"), N=150.0, M=60.0, V=20.0)
    kragt.kombination(T("Quasi-ständig"), art=GEBRAUCH, N=110.0, M=15.0)
    p.gebundene_vergeben()
