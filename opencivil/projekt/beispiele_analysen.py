"""
opencivil/projekt/beispiele_analysen.py -- die gezeichneten Querschnitte des Pruefprojekts.

VERANTWORTUNG:
Fuenf Querschnittsanalysen, die «Jeder Nachweis»
(:func:`opencivil.projekt.beispiele.jeder_nachweis`) einmal laut fuehrt:
ein Kastentraeger und eine Stuetze aus Stahlbeton, ein Traeger mit
Spanngliedern, ein Stahltraeger und ein Holztraeger. Sie zeigen auf die
Materialien des Pruefprojekts: ``b1`` C30/37, ``s1`` B500B, ``sp1`` Y1860,
``st1`` S355 und ``h1`` GL24h. Die Querschnitte im Verbund stehen in
:mod:`opencivil.projekt.beispiele_verbund`. Bis 2026-12-11 standen diese
fuenf in :mod:`opencivil.projekt.beispiele`, die damit fast tausend Zeilen
hatte.
"""

from __future__ import annotations

from opencivil.material.holz import Feuchteklasse
from opencivil.projekt.querschnittsanalyse import QuerschnittsanalyseEintrag
from opencivil.querschnitt.gesetzwahl import Werkstoffsatz


def charakteristisch(eintrag) -> dict:
    """Charakteristische Werte fuer jedes Material, auf das der Eintrag zeigt."""
    return {kennung: Werkstoffsatz.CHARAKTERISTISCH for kennung in eintrag.materialien()}


def kastentraeger(kennung: str) -> QuerschnittsanalyseEintrag:
    """
    Ein Kastentraeger mit Aussparung, Bewehrung in allen drei Arten, vier
    Schubwaenden als Zelle, Torsion, schiefer Biegung und Laengszugkraft,
    gerechnet mit dem Spannungsblock, dazu jeder Gebrauchsnachweis bei
    erhoehter Anforderung.
    """
    a = QuerschnittsanalyseEintrag(
        kennung=kennung, name="Kastenträger",
        rechenarten={"b1": "block"},
        laengszugkraft=True, duktilitaet=True, sproede=True, sproede_zug=True,
        rissanforderung="erhoeht", zwaengung=True, zwaengung_begrenzt=True,
        zwaengung_biegung=True, zwaengung_biegung_kriechzahl=1.0)
    a.polygon([[0, 0], [800, 0], [800, 600], [0, 600]], material="b1")
    a.polygon([[150, 150], [650, 150], [650, 450], [150, 450]])
    a.stablinie([50, 50], [750, 50], art="teilung", durchmesser=16, teilung=150,
                stahl="s1")
    a.stablinie([60, 550], [740, 550], art="anzahl", durchmesser=12, anzahl=4,
                starteisen=False, endeisen=False, stahl="s1")
    a.stablinie([40, 150], [40, 450], art="flaeche", flaeche=400, stahl="s1")
    a.stablinie([110, 150], [110, 450], art="flaeche", verschmiert="staebe",
                durchmesser=10, teilung=200, stahl="s1")
    a.stab(760, 300, durchmesser=20, stahl="s1")
    for e, f in (([75, 75], [725, 75]), ([725, 75], [725, 525]),
                 ([725, 525], [75, 525]), ([75, 525], [75, 75])):
        a.schubwand(e, f, dicke=150, durchmesser=10, teilung=150, schnitte=1, stahl="s1")
    a.lastfall("Feld", M_y_Ed=300.0, V_z_Ed=250.0, T_Ed=60.0)
    a.lastfall("Schief", N_Ed=-1500.0, M_y_Ed=250.0, M_z_Ed=150.0, V_y_Ed=100.0)
    # Spannung-Dehnung-Analysen, je Zugseite: ein Bild und eine Linie mit
    # ihrer Herleitung -- um z unter Druck, und der Modul unter Zug bei
    # negativem Moment, wo der gedrückte Rand reisst.
    a.spannungsfall("Schnitt", art="schnittgroessen", N_Ed=-500.0, M_Ed=200.0)
    a.spannungsfall("Seitlich", art="moment_kruemmung", N_Ed=-500.0, richtung="links",
                    kriechzahl=1.0)
    a.spannungsfall("Zugsteifigkeit", art="normalkraft_emodul", M_Ed=-50.0,
                    werkstoffsaetze=charakteristisch(a), rechenarten={"b1": "block"})
    # Die Stahlspannungen: quasi-ständig aus der Tragsicherheit und ein
    # eigener Fall, häufig ein schiefer -- die Nulllinie dreht.
    a.quasistaendig.aus_tragsicherheit = True
    a.quasistaendig.lastfall("Dauer", N_Ed=-300.0, M_y_Ed=120.0, M_z_Ed=60.0)
    a.haeufig.lastfall("Häufig schief", N_Ed=-500.0, M_y_Ed=200.0, M_z_Ed=100.0)
    return a


def stuetze(kennung: str) -> QuerschnittsanalyseEintrag:
    """
    Eine Stuetze, einachsig, mit charakteristischen Werten, normaler
    Anforderung und Knicken.
    """
    a = QuerschnittsanalyseEintrag(
        kennung=kennung, name="Stütze",
        werkstoffsaetze={"b1": "charakteristisch", "s1": "charakteristisch"},
        einachsig=True, zwaengung=True)
    a.polygon([[0, 0], [400, 0], [400, 400], [0, 400]], material="b1")
    for z in (50, 350):
        a.stablinie([50, z], [350, z], art="anzahl", durchmesser=20, anzahl=3, stahl="s1")
    a.lastfall("Druck", N_Ed=-2500.0, M_y_Ed=120.0)
    a.lastfall("Zug", N_Ed=400.0)
    a.spannungsfall("Randdehnungen", art="dehnungen", eps_oben=-2.0, eps_unten=5.0,
                    richtung="oben")
    a.spannungsfall("Biegesteifigkeit", art="moment_emodul", N_Ed=-800.0,
                    richtung="oben", werkstoffsaetze=charakteristisch(a))
    # Quasi-ständig präzise, wie vorgegeben: σ_s,adm ist bei normaler
    # Anforderung f_yk.
    a.quasistaendig.lastfall("Dauer", N_Ed=-600.0, M_y_Ed=80.0)
    # Knicken unten und seitlich, die Verformung mit Kriechen.
    a.knicken_wahl_verformung.kriechzahl = 1.5
    a.knickfall("Stütze", N_Ed=-1500.0, M_Ed_1=30.0, laenge=4.0)
    a.knickfall("Seitlich", N_Ed=-1200.0, M_Ed_1=10.0, laenge=5.0, knicklaenge=3.5,
                richtung="links")
    return a


def spannbeton(kennung: str) -> QuerschnittsanalyseEintrag:
    """
    Ein Träger 400 × 800 mm mit Betonstahl oben und unten und drei
    Spanngliedern aus Y1860, je eines in jedem Gesetz: vier Litzen mit
    Vordehnung und Verbund, die Faktoren der Spannungen nach Vorgabe; eines
    ohne Verbund mit eingegebener Fläche, 280 mm² wie zwei Litzen ⌀15.3, und
    eigenen Faktoren; zwei schlaff mit Restfestigkeit. Die
    Duktilität sieht unten und links Spannstahl in der Zugzone, nach rechts
    nur Betonstahl, und dort geht x/d über die Grenze; sprödes Versagen und
    Zwängung messen am Rissmoment mit Vorspannung, die Stahlspannung gilt
    dem Betonstahl, und die Linie beginnt bei der Krümmung, die die
    Vorspannung allein weckt. Am Auflager trägt das erste Glied, um 5°
    geneigt, die Querkraft mit; das zweite, um -4° geneigt und neben dem
    Schwerpunkt, wirkt ihr entgegen und dreht den Kasten der Schubwände; das
    schlaffe zählt seine Neigung nicht.
    """
    a = QuerschnittsanalyseEintrag(kennung=kennung, name="Spannbeton", duktilitaet=True,
                                   sproede=True, zwaengung_biegung=True)
    a.polygon([[0, 0], [400, 0], [400, 800], [0, 800]], material="b1")
    a.stablinie([50, 50], [350, 50], art="anzahl", durchmesser=14, anzahl=4, stahl="s1")
    a.stablinie([50, 750], [350, 750], art="anzahl", durchmesser=12, anzahl=3, stahl="s1")
    a.spannglied(200, 120, stahl="sp1", durchmesser=15.7, anzahl=4, neigung=5.0)
    a.spannglied(120, 160, stahl="sp1", flaechenangabe="flaeche", flaeche=280.0, art="litze",
                 verbund="ohne", anteil_p0=0.73, anteil_pinf=0.81, neigung=-4.0)
    a.spannglied(280, 160, stahl="sp1", durchmesser=12.9, anzahl=2, wirkung="restfestigkeit",
                 neigung=3.0)
    ecken = [[50, 50], [350, 50], [350, 750], [50, 750]]
    for von, bis in zip(ecken, ecken[1:] + ecken[:1]):
        a.schubwand(von, bis, dicke=100.0, durchmesser=10.0, teilung=150.0, schnitte=1,
                    stahl="s1")
    a.lastfall("Feld", M_y_Ed=600.0)
    a.lastfall("Auflager", M_y_Ed=150.0, V_z_Ed=450.0)
    a.quasistaendig.lastfall("Dauer", M_y_Ed=550.0)
    a.spannungsfall("Biegung", art="moment_kruemmung")
    return a


def stahltraeger(kennung: str) -> QuerschnittsanalyseEintrag:
    """
    Ein IPE 600 aus S355, zweiachsig, jede Klasse einmal (SIA 263:2013):
    im Feld plastisch, schief, mit einer Querkraft über der Hälfte von V_Rd,
    die dem Steg nimmt, und mit Torsion, die nur ein Hinweis ist; mit mehr
    Druck nach (54), mit noch mehr am wirksamen Querschnitt nach (60), und
    reiner Druck nach (55).

    Dazu Knicken und Kippen, wieder jede Klasse: im Feld nach (50) und (51),
    mit Kippen unter einem dreieckigen Moment; mit Druck in Klasse 3; am
    wirksamen Querschnitt nach (62) und (63); reiner Druck nach 5.3.8; und
    seitlich gehalten nur (50).
    """
    a = QuerschnittsanalyseEintrag(kennung=kennung, name="Stahlträger")
    a.profil(0, 0, "IPE 600", stahl="st1")
    a.lastfall("Feld", N_Ed=-1000.0, M_y_Ed=300.0, M_z_Ed=20.0, V_z_Ed=900.0, T_Ed=2.0)
    a.lastfall("Druck mit Biegung", N_Ed=-3000.0, M_y_Ed=100.0)
    a.lastfall("Beulen", N_Ed=-4000.0, M_y_Ed=50.0)
    a.lastfall("Druck", N_Ed=-4000.0)
    kurz = {"L_K_y": 6.0, "L_K_z": 1.5, "L_D": 1.5}
    a.stabilitaetsfall("Feld", N_Ed=-1000.0, M_y_Ed=300.0, M_z_Ed=20.0, psi_y=0.0,
                       L_K_y=6.0, L_K_z=3.0, L_D=3.0)
    a.stabilitaetsfall("Druck mit Biegung", N_Ed=-3000.0, M_y_Ed=100.0, **kurz)
    a.stabilitaetsfall("Beulen", N_Ed=-3500.0, M_y_Ed=30.0, **{**kurz, "L_K_y": 3.0})
    a.stabilitaetsfall("Druck", N_Ed=-3000.0, **kurz)
    a.stabilitaetsfall("Gehalten", N_Ed=-1000.0, M_y_Ed=300.0, L_K_y=6.0, L_K_z=0.0, L_D=0.0)
    return a


def holztraeger(kennung: str) -> QuerschnittsanalyseEintrag:
    """
    Ein Rechteck 160 × 400 mm aus GL24h in Feuchteklasse 2, zweiachsig, jede
    Gleichung von SIA 265:2012, 4.2 einmal: Zug mit Biegung nach (21) und
    Querkraft in beiden Richtungen mit Torsion nach (25); Druck mit Biegung
    nach (22) und Querkraft allein nach (23); stossartig Biegung allein nach
    (14) und Torsion allein nach (24); Zug allein nach (6), Druck allein
    nach (10). Unter 600 mm Hoehe mit k_h.

    Dazu ein Stab: Druck und Biegung mit Knicken und Kippen nach (37), Druck
    allein nach (29), stossartig Biegung allein nach (38), mit k_m < 1.
    """
    a = QuerschnittsanalyseEintrag(kennung=kennung, name="Holzträger",
                                   feuchteklasse=Feuchteklasse.ZWEI)
    a.polygon([(0, 0), (160, 0), (160, 400), (0, 400)], material="h1")
    a.lastfall("Feld", N_Ed=100.0, M_y_Ed=30.0, M_z_Ed=2.0, V_y_Ed=5.0, V_z_Ed=40.0, T_Ed=1.0)
    a.lastfall("Druck mit Biegung", N_Ed=-300.0, M_y_Ed=20.0, V_z_Ed=30.0)
    a.lastfall("Stoss", M_y_Ed=40.0, T_Ed=2.0, stossartig=True)
    a.lastfall("Zug", N_Ed=200.0)
    a.lastfall("Druck", N_Ed=-500.0)
    a.stabilitaetsfall("Stütze", N_Ed=-300.0, M_y_Ed=10.0, L_K_y=4.0, L_K_z=4.0, L_D=4.0)
    a.stabilitaetsfall("Druck", N_Ed=-300.0, L_K_y=4.0, L_K_z=4.0, L_D=0.0)
    a.stabilitaetsfall("Träger", M_y_Ed=40.0, L_K_y=0.0, L_K_z=0.0, L_D=12.0, stossartig=True)
    return a
