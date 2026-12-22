"""
opencivil/projekt/beispiele_einfach.py -- was nur die Sandbox lädt.

VERANTWORTUNG:
Die Beispiele der Sandbox (:mod:`~opencivil.projekt.beispielsammlung`), die
weder das Startbeispiel noch das Prüfprojekt hat (:mod:`.beispiele`): ein
Durchlaufträger und ein Rahmen im Raum zum Einstieg, ein Stützenkopf beim
Durchstanzen, ein Turm, dessen Geschosse alle denselben Kern nehmen -- die
Sandbox hat je App nur einen Eintrag --, Fälle aus dem Lehrbuch für das
Balkensystem analytisch und die Skripte der App «Python».
Gebaut über die Fassade, wie ein Benutzer es in Python täte.
"""

from __future__ import annotations

from opencivil.core.sprache import T
from opencivil.projekt.materialfelder import erstes_material
from opencivil.projekt.projekt import Projekt
from opencivil.projekt.querschnittsanalyse import QuerschnittsanalyseEintrag
from opencivil.projekt.skript import VORLAGE

#: Ein Skript, das eine Platte anlegt, rechnet und ihre Nachweise liest.
PLATTE_RECHNEN = '''# Eine Platte ganz in Python: anlegen, rechnen, die Nachweise lesen.
# Strg+Enter führt aus.
from opencivil import Projekt

p = Projekt("Platte aus Python")
p.beton("C30/37")
p.stahl("B500B")
# 260 mm dick; x unten ⌀14 und oben ⌀12, y unten und oben ⌀10.
decke = p.platte("Decke", h=260, x=[14, 12], y=[10, 10])
decke.einwirkung("Feld", M_Ed=80, V_Ed=60)
decke.einwirkung("Stütze", M_Ed=-60, V_Ed=90)

ergebnis = p.rechnen()
print(ergebnis.zusammenfassung())

# Jeder Nachweis einzeln: R/E ab 1 erfüllt.
for u in ergebnis.urteile_von("Decke"):
    print(f"{u.name}: {u.erfuellungsgrad.si:.2f}")
'''

#: Ein Skript, das dieselbe Platte für mehrere Dicken rechnet und zeichnet.
WIE_DICK = '''# Wie dick muss die Decke sein? Je Dicke rechnen und den kleinsten
# Erfüllungsgrad zeichnen -- ab 1 gehen alle Nachweise auf.
from opencivil import Projekt
import zeichnen as plt


def kleinster_grad(h):
    p = Projekt("Studie")
    p.beton("C30/37")
    p.stahl("B500B")
    decke = p.platte("Decke", h=h, x=[14, 12], y=[10, 10])
    decke.einwirkung("Feld", M_Ed=80, V_Ed=70)
    return min(u.erfuellungsgrad.si for u in p.rechnen().urteile if u.stand != "offen")


dicken = list(range(200, 321, 20))
grade = [kleinster_grad(h) for h in dicken]
reicht = [h for h, g in zip(dicken, grade) if g >= 1]
print(f"Es reicht ab h = {reicht[0]} mm." if reicht else "Keine dieser Dicken reicht.")

plt.plot(dicken, grade, "o-", label="kleinster Erfüllungsgrad")
plt.axhline(1.0, color="red")
plt.xlabel("h [mm]")
plt.ylabel("R/E")
plt.grid()
plt.legend()
'''

#: Ein Skript, das einen Träger rechnet und seine Momentenlinie zeichnet.
MOMENTENLINIE = '''# Ein Träger auf zwei Lagern, 6 m, 20 kN/m: rechnen, die Momentenlinie
# zeichnen und gegen die Handrechnung q·L²/8 prüfen.
from opencivil import Projekt
import zeichnen as plt

p = Projekt("Träger aus Python")
beton = p.beton("C30/37")
s = p.balkensystem("Träger")
balken = s.querschnitt("Balken 300×500", "rechteck", b=300.0, h=500.0)
traeger = s.linie((0, 0), (6, 0), querschnitt=balken, material=s.beton(beton))
s.lager_an((0, 0), "gelenkig")
s.lager_an((6, 0), "verschieblich")
last = s.lastfall("Last")
s.stablast(last, traeger, wert=20.0)

# Die Verläufe je Stab, in SI: das Moment in N·m und, wie im Raum, als M_y.
befund = p.rechnen().balkensystem("Träger")
verlauf = befund.verlaeufe("Last")[traeger.kennung]
x = [i * verlauf.L / 30 for i in range(31)]
M = [verlauf.bei(stelle)["M_y"] / 1000 for stelle in x]

print(f"M_max = {max(M, key=abs):.1f} kNm, von Hand q·L²/8 = {20 * 6 ** 2 / 8:.1f} kNm")
plt.plot(x, M, label="M [kNm]")
plt.xlabel("x [m]")
plt.ylabel("M [kNm]")
plt.grid()
plt.legend()
'''

#: Die Skripte der App «Python», je mit ihrem Namen in der Quelle.
SKRIPTE = (("Erstes Diagramm", VORLAGE), ("Eine Platte rechnen", PLATTE_RECHNEN),
           ("Wie dick muss die Decke sein?", WIE_DICK), ("Momentenlinie", MOMENTENLINIE))


def einfache() -> Projekt:
    """Die Beispiele dieser Datei in einem Projekt, aus C30/37 und B500B."""
    p = Projekt(name="Einfache Beispiele")
    p.beton("C30/37")
    p.stahl("B500B")
    _durchlauftraeger(p)
    _rahmen_im_raum(p)
    _stuetzenkopf(p)
    _turm(p)
    _lehrbuch(p)
    for name, code in SKRIPTE:
        p.skript(name, code)
    return p


def _durchlauftraeger(p: Projekt) -> None:
    """
    Ein Balken 300 × 600 mm über drei Felder, 5, 6 und 5 m, links gelenkig,
    sonst verschieblich gelagert: das Eigengewicht von selbst, eine Auflast
    auf allen Feldern und eine Nutzlast nur im mittleren, kombiniert in GZT
    und GZG.
    """
    s = p.balkensystem("Durchlaufträger")
    beton = s.beton(erstes_material(p.materialien, "beton"))
    balken = s.querschnitt("Balken 300×600", "rechteck", b=300.0, h=600.0)
    stellen = (0.0, 5.0, 11.0, 16.0)
    felder = [s.linie((a, 0), (b, 0), querschnitt=balken, material=beton)
              for a, b in zip(stellen, stellen[1:])]
    s.lager_an((0, 0), "gelenkig")
    for x in stellen[1:]:
        s.lager_an((x, 0), "verschieblich")
    eigengewicht = s.lastfall("Eigengewicht", eigengewicht=True)
    auflast = s.lastfall("Auflast")
    nutzlast = s.lastfall("Nutzlast im Mittelfeld")
    for feld in felder:
        s.stablast(auflast, feld, wert=10.0)
    s.stablast(nutzlast, felder[1], wert=15.0)
    gzt = s.kombination("GZT", (eigengewicht, 1.35), (auflast, 1.35), (nutzlast, 1.5))
    gzg = s.kombination("GZG", (eigengewicht, 1.0), (auflast, 1.0), (nutzlast, 1.0), art="selten")
    for groesse in ("M", "V", "lagerkraefte"):
        s.diagramm(gzt, groesse)
    s.diagramm(gzg, "verschiebung")


def _rahmen_im_raum(p: Projekt) -> None:
    """
    Vier Stützen 300 × 300 mm, 3.5 m hoch, am Fuss eingespannt, oben ein
    Kranz aus Riegeln 300 × 500 mm über 6 × 4 m, alles aus Beton: das
    Eigengewicht von selbst, eine Nutzlast auf den Riegeln und Wind in y an
    den beiden vorderen Ecken, kombiniert in GZT.
    """
    s = p.balkensystem3d("Rahmen im Raum")
    beton = s.beton(erstes_material(p.materialien, "beton"))
    stuetze = s.querschnitt("Stütze 300×300", "rechteck", b=300.0, h=300.0)
    riegel = s.querschnitt("Riegel 300×500", "rechteck", b=300.0, h=500.0)
    ecken = ((0.0, 0.0), (6.0, 0.0), (6.0, 4.0), (0.0, 4.0))
    for x, y in ecken:
        s.linie((x, y, 0.0), (x, y, 3.5), querschnitt=stuetze, material=beton)
        s.lager_an((x, y, 0.0), "eingespannt")
    kranz = [s.linie((*a, 3.5), (*b, 3.5), querschnitt=riegel, material=beton)
             for a, b in zip(ecken, ecken[1:] + ecken[:1])]
    eigengewicht = s.lastfall("Eigengewicht", eigengewicht=True)
    nutzlast = s.lastfall("Nutzlast")
    wind = s.lastfall("Wind in y")
    for r in kranz:
        s.stablast(nutzlast, r, wert=8.0)
    for x, y in ecken[:2]:
        s.knotenlast(wind, (x, y, 3.5), 10.0, richtung="y")
    gzt = s.kombination("GZT", (eigengewicht, 1.35), (nutzlast, 1.5), (wind, 1.5))
    for groesse in ("M_y", "M_z", "N", "verschiebung", "lagerkraefte"):
        s.diagramm(gzt, groesse)


def _stuetzenkopf(p: Projekt) -> None:
    """
    Eine Innenstütze 400 × 400 mm unter einer Platte von 240 mm, darüber ein
    Stützenkopf 1200 × 1200 mm, 320 mm dick: gerechnet wird an der Stütze
    mit der Dicke des Kopfs und an seiner Kante mit der der Platte. Ohne den
    Kopf bräuchte die Stütze Durchstanzbewehrung.
    """
    kopf = p.durchstanzen("Stützenkopf", b_x=400, b_y=400, h=240, stufe="1", V_d=300.0)
    kopf.plattenbereich([[-600, -600], [600, -600], [600, 600], [-600, 600]], 320.0)


def _turm(p: Projekt) -> None:
    """
    Ein schlanker Turm, acht Geschosse auf einem Kern aus einer Winkelwand,
    deren y und z keine Hauptachsen sind, in Zone Z2 auf Baugrund D, duktil
    bemessen mit q = 3.0.
    """
    kern = QuerschnittsanalyseEintrag.neu(kennung=p.freie_kennung("a"), name="Winkelwand")
    kern.polygon([[0, 0], [4000, 0], [4000, 250], [250, 250], [250, 2000], [0, 2000]],
                 material=erstes_material(p.materialien, "beton"))
    p.querschnittsanalysen.append(kern)
    turm = p.gebaeude("Turm", zone="Z2", baugrund="D", q_x=3.0, q_y=3.0)
    for i in range(1, 9):
        turm.geschoss(f"{i}. OG", h=3.0, G_k=600.0, Q_k=200.0, kern=kern.kennung, eta_EI=0.4)


def _lehrbuch(p: Projekt) -> None:
    """
    Vier Balkensysteme analytisch, wie sie im Lehrbuch stehen: ein Balken auf
    zwei Lagern unter q, ein Zweifeldträger, ein Balken unter einer
    Dreieckslast und ein Rahmen, dessen Riegel sich weder biegt noch dehnt.
    Was ihre Beschreibung in der Sammlung verspricht, prüft
    ``test_beispielsammlung.py`` an der Rechnung. Ein System heisst wie sein
    Titel in der Sammlung, über dieselbe Vorlage, und ein Lastfall nach dem
    Zeichen seiner Last: ein deutscher Name hoebe die Sperrklinke der
    Sprachen.
    """
    balken = p.balkensystem_analytisch(T("Einfacher Balken"))
    stab = balken.linie((0, 0), (1, 0))
    balken.lager_an((0, 0), "gelenkig")
    balken.lager_an((1, 0), "verschieblich")
    gleichlast = balken.lastfall("q")
    balken.stablast(gleichlast, stab)
    for groesse in ("M", "V", "uz", "lagerkraefte"):
        balken.diagramm(gleichlast, groesse)

    zwei = p.balkensystem_analytisch(T("Zweifeldträger"))
    felder = [zwei.linie((0, 0), (1, 0)), zwei.linie((1, 0), (2, 0))]
    zwei.lager_an((0, 0), "gelenkig")
    zwei.lager_an((1, 0), "verschieblich")
    zwei.lager_an((2, 0), "verschieblich")
    gleichlast = zwei.lastfall("q")
    for feld in felder:
        zwei.stablast(gleichlast, feld)
    for groesse in ("M", "V", "lagerkraefte"):
        zwei.diagramm(gleichlast, groesse)

    dreieck = p.balkensystem_analytisch(T("Dreieckslast"))
    stab = dreieck.linie((0, 0), (1, 0))
    dreieck.lager_an((0, 0), "gelenkig")
    dreieck.lager_an((1, 0), "verschieblich")
    last = dreieck.lastfall("q")
    dreieck.stablast(last, stab, wert=0, wert_b=1)
    for groesse in ("M", "V", "uz"):
        dreieck.diagramm(last, groesse)

    rahmen = p.balkensystem_analytisch(T("Rahmen mit starrem Riegel"))
    rahmen.linie((0, 0), (0, 1), ea="∞")
    rahmen.linie((0, 1), (1, 1), ei="∞", ea="∞")
    rahmen.linie((1, 1), (1, 0), ea="∞")
    rahmen.lager_an((0, 0), "eingespannt")
    rahmen.lager_an((1, 0), "eingespannt")
    wind = rahmen.lastfall("F")
    rahmen.knotenlast(wind, (0, 1), 1, art="kraft", richtung="waagrecht")
    for groesse in ("M", "V", "verschiebung"):
        rahmen.diagramm(wind, groesse)
