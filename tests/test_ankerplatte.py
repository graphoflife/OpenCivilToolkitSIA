"""
Eine Ankerplatte mit Kopfbolzen gegen Zahlen, die von Hand gerechnet sind
(SIA 263:2013, SIA 264:2014; der Beton nach SN EN 1992-4, aus zweiter Hand).
"""

import math
import unittest

from opencivil.projekt.projekt import Projekt
from opencivil.verbindungen.ankerplatte import gleichgewicht
from opencivil.verbindungen.mittel.kopfbolzen import Betonrand, Betonzustand, Bolzen, Bolzenbild, kante, kegel
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile

BLECH, NAHT, DRUCK, BIEGUNG = "Spannung im Blech", "Kehlnaht", "Druck unter der Ankerplatte", "Biegung der Ankerplatte"
STAHL, ZUG, SCHUB, BEIDES = "Stahl der Kopfbolzen", "Beton auf Zug", "Beton auf Schub", "Beton auf Zug und Schub"

#: C30/37 und S235, N/mm².
F_CD, F_CK, F_YD = 20.0, 30.0, 235.0 / 1.05

#: Zwei mal zwei Kopfbolzen 22 × 150 mit 120 und 160 mm Abstand, h_ef = 140 mm.
H_EF = 140.0


def platte(V=80.0, N=20.0, M=0.0, **felder):
    p = Projekt("Ankerplatte")
    v = p.verbindung("Wand", art="ankerplatte", beton=p.beton("C30/37").kennung,
                     stahl_blech=p.baustahl("S235").kennung, ankerplatte=felder)
    v.kombination("GZT", V=V, N=N, M=M)
    return p, v


def rechne(**angaben):
    p, v = platte(**angaben)
    return gerechnet(p), v


def grade(**angaben):
    g, v = rechne(**angaben)
    return urteile(g, v)


def zug_von_hand(V=80.0, N=20.0, e=60.0):
    """T in kN: der Druck am unteren Rand der Platte, 89 mm breit; er reicht bis zu ihrem Rand."""
    c = 20.0 * math.sqrt(F_YD / (3.0 * F_CD))
    b_c, D = 12.0 + 2.0 * c, 80.0 + 130.0
    y = D - math.sqrt(D ** 2 - 2.0 * (V * e - N * 80.0) * 1e3 / (b_c * F_CD))
    return b_c * y * F_CD / 1e3 + N


def bild(**felder):
    werte = {"d": 0.022, "h": 0.150, "d_K": 0.035, "k": 0.010, "f_u": 450e6, "f_y": 350e6, **felder}
    return Bolzenbild(Bolzen(**werte), 2, 0.12, 0.16)


class TestGleichgewicht(unittest.TestCase):

    def test_der_zug_der_bolzen(self):
        self.assertAlmostEqual(zug_von_hand(), 35.6, delta=0.1)
        self.assertAlmostEqual(grade()[ZUG], von_hand_kegel(1) / zug_von_hand(), delta=0.01)

    def test_kraefte_und_momente_gehen_auf(self):
        """Druck oben, unten, gar keiner, und eine Platte, die nur drückt."""
        p, v = platte()
        b = v.form().bausteine(F_YD * 1e6, F_CD * 1e6)
        for V, N in ((80e3, 20e3), (-80e3, 20e3), (5e3, 60e3), (0.0, 50e3), (30e3, -5e3), (10e3, -150e3)):
            with self.subTest(V=V, N=N):
                k = gleichgewicht(b, V, N, 0.06)
                self.assertAlmostEqual(k.T + k.T_2 - k.C, N, delta=1.0)
                if k.T > 0.0 and k.C > 0.0:
                    hebel = k.T * 0.08 + k.C * (b.r_c - k.y / 2.0)
                    self.assertAlmostEqual(hebel, abs(V) * 0.06, delta=1.0)
                elif k.T > 0.0:
                    self.assertAlmostEqual((k.T - k.T_2) * 0.08, abs(V) * 0.06, delta=1.0)
                self.assertEqual(k.nach_unten, V >= 0.0)


def von_hand_kegel(reihen, k_1=8.9):
    """N_Rd,c in kN, weit weg von jedem Rand."""
    N_0 = k_1 * math.sqrt(F_CK) * H_EF ** 1.5
    return N_0 * (420.0 + (reihen - 1) * 160.0) * (420.0 + 120.0) / 420.0 ** 2 / 1.5 / 1e3


class TestNachweise(unittest.TestCase):

    def test_die_platte_biegt_sich_neben_dem_blech(self):
        """Ein Bolzen je Seite, 54 mm neben dem Blech; mittragend 54 mm zur Mitte und 30 mm bis zum Ende des Blechs."""
        M_Rd = (54.0 + 30.0) * 20.0 ** 2 / 4.0 * F_YD / 1e6
        self.assertAlmostEqual(grade()[BIEGUNG], M_Rd / (zug_von_hand() / 2.0 * 0.054), delta=0.01)

    def test_drei_bolzen_nebeneinander(self):
        """Der mittlere sitzt hinter dem Blech und biegt die Platte nicht."""
        ist = grade(n=3, g=80.0)
        M_Rd = (74.0 + 30.0) * 20.0 ** 2 / 4.0 * F_YD / 1e6
        self.assertAlmostEqual(ist[BIEGUNG], M_Rd / (zug_von_hand() / 3.0 * 0.074), delta=0.01)

    def test_der_schaft_unter_zug_und_schub(self):
        A = math.pi * 22.0 ** 2 / 4.0
        N_Rd, V_Rd = A * 450.0 / (1.2 * 450.0 / 350.0) / 1e3, 0.8 * 450.0 * A / 1.25 / 1e3
        eta = math.hypot(zug_von_hand() / 2.0 / N_Rd, 20.0 / V_Rd)
        self.assertAlmostEqual(grade()[STAHL], 1.0 / eta, delta=0.02)
        self.assertAlmostEqual(grade(V=0.0, N=80.0)[STAHL], N_Rd / 20.0, delta=0.02)

    def test_der_beton_hinter_den_bolzen(self):
        """Weit weg von jedem Rand: das Doppelte des Kegels aller vier."""
        self.assertAlmostEqual(grade()[SCHUB], 2.0 * von_hand_kegel(2) / 80.0, delta=0.01)

    def test_zug_und_schub_im_beton(self):
        beta_N, beta_V = zug_von_hand() / von_hand_kegel(1), 80.0 / (2.0 * von_hand_kegel(2))
        self.assertAlmostEqual(grade()[BEIDES], (beta_N ** 1.5 + beta_V ** 1.5) ** (-2.0 / 3.0), delta=0.01)

    def test_ungerissen_traegt_mehr(self):
        self.assertAlmostEqual(grade(zustand="ungerissen")[ZUG] / grade()[ZUG], 12.7 / 8.9, delta=0.01)

    def test_der_kopf_zieht_durch_den_beton(self):
        """Mit einem kleinen Kopf, bevor der Kegel ausbricht."""
        A_h = math.pi / 4.0 * (25.0 ** 2 - 22.0 ** 2)
        self.assertAlmostEqual(grade(d_K=25.0)[ZUG], 7.5 * A_h * F_CK / 1.5 / 1e3 / (zug_von_hand() / 2.0), delta=0.01)

    def test_nach_oben_wie_nach_unten(self):
        oben, unten = grade(V=-80.0), grade()
        for name in (BLECH, NAHT, DRUCK, BIEGUNG, STAHL, ZUG, SCHUB):
            self.assertAlmostEqual(oben[name], unten[name], places=6)

    def test_was_nicht_gefragt_ist(self):
        nur_zug = staende(*rechne(V=0.0, N=60.0))
        self.assertEqual({nur_zug[x] for x in (DRUCK, SCHUB, BEIDES)}, {"ohne"})
        nur_druck = staende(*rechne(V=0.0, N=-60.0))
        self.assertEqual({nur_druck[x] for x in (BIEGUNG, STAHL, ZUG, SCHUB, BEIDES)}, {"ohne"})
        self.assertEqual(nur_druck[DRUCK], "erfuellt")


class TestKante(unittest.TestCase):

    def test_eine_kante_unter_den_bolzen(self):
        """200 mm bis zum unteren Rand, zwei Bolzen nebeneinander, 250 mm Beton."""
        c, l_f, d = 200.0, H_EF, 22.0
        V_0 = 1.7 * d ** (0.1 * (l_f / c) ** 0.5) * l_f ** (0.1 * (d / c) ** 0.2) * F_CK ** 0.5 * c ** 1.5
        breite, hoehe = 2.0 * 300.0 + 120.0, 250.0
        V_Rd = V_0 * breite * hoehe / (4.5 * c ** 2) * math.sqrt(300.0 / 250.0) / 1.5 / 1e3
        ist = grade(c_u=c)
        self.assertAlmostEqual(ist[SCHUB], V_Rd / 80.0, delta=0.01)
        self.assertGreater(grade(c_u=c, V=-80.0)[SCHUB], 2.0 * ist[SCHUB])

    def test_laengs_der_kante_das_doppelte(self):
        rand = Betonrand(3.0, 0.2, 0.2, 1.0)
        hin = kante(bild(), rand, Betonzustand.GERISSEN, 30e6, nach_unten=True)
        laengs = kante(bild(), Betonrand(3.0, 3.0, 0.2, 1.0), Betonzustand.GERISSEN, 30e6, nach_unten=True, laengs=True)
        self.assertAlmostEqual(laengs.V_0, hin.V_0)
        self.assertEqual((hin.psi_V, laengs.psi_V), (1.0, 2.0))

    def test_weit_weg_zaehlt_sie_nicht(self):
        self.assertIsNone(kante(bild(), Betonrand(3.0, 1.5, 3.0, 1.0), Betonzustand.GERISSEN, 30e6, nach_unten=True))

    def test_ein_rand_kuerzt_den_kegel(self):
        """100 mm zur Seite statt 210: weniger Fläche, und der Kegel ist gestört."""
        frei = kegel(bild(), Betonrand(3.0, 3.0, 3.0, 1.0), Betonzustand.GERISSEN, 30e6, reihen=1)
        nahe = kegel(bild(), Betonrand(3.0, 3.0, 0.1, 1.0), Betonzustand.GERISSEN, 30e6, reihen=1)
        self.assertAlmostEqual(nahe.N_Rk / frei.N_Rk, (320.0 / 540.0) * (0.7 + 0.3 * 100.0 / 210.0), places=6)

    def test_kurze_bolzen(self):
        kurz = kegel(bild(h=0.090), Betonrand(3.0, 3.0, 3.0, 1.0), Betonzustand.GERISSEN, 30e6, reihen=1)
        self.assertAlmostEqual(kurz.psi_re, 0.9)


class TestWasNichtGeht(unittest.TestCase):

    def test_koepfe_am_rand_bleiben_offen(self):
        """Bis zur halben Tiefe der Bolzen, 70 mm: dort sprengt der Kopf den Beton zur Seite."""
        s = staende(*rechne(c_s=69.0))
        self.assertEqual((s[ZUG], s[BEIDES]), ("offen", "offen"))
        self.assertNotEqual(staende(*rechne(c_s=70.0))[ZUG], "offen")

    def test_der_druck_hat_keinen_platz(self):
        s = staende(*rechne(V=150.0, N=0.0, e=500.0, t_P=10.0))
        self.assertEqual({s[x] for x in (DRUCK, BIEGUNG, STAHL, ZUG, SCHUB, BEIDES)}, {"offen"})

    def test_ein_moment_traegt_sie_nicht(self):
        p, v = platte(M=10.0)
        self.assertIn("ein Moment von 10 kNm", unfertig(p)[v.kennung][0])

    def test_masse_die_nicht_passen(self):
        for felder, satz in (({"h_B": 280.0}, "h_P muss mindestens 280 mm sein"),
                             ({"b_P": 130.0}, "b_P muss mindestens 142 mm sein"),
                             ({"p": 230.0}, "h_B muss mehr als 230 mm sein"),
                             ({"g": 36.0, "t_B": 16.0}, "g muss grösser sein"),
                             ({"d_K": 20.0}, "d_K muss mehr als 22 mm sein"),
                             ({"p": 34.0}, "g und p müssen mehr als 35 mm sein"),
                             ({"h_D": 80.0}, "h muss mindestens 88 mm sein"),
                             ({"d_W": 160.0}, "d_W muss mehr als 170 mm sein"),
                             ({"f_yB": 460.0}, "grösser als ihre Zugfestigkeit")):
            with self.subTest(felder=felder):
                p, v = platte(**felder)
                self.assertIn(satz, unfertig(p)[v.kennung][0])

    def test_dichte_bolzen(self):
        """5 · 22 = 110 mm übereinander, 4 · 22 = 88 mm nebeneinander."""
        p, v = platte(p=100.0, g=80.0)
        self.assertEqual(len(v.form().hinweise()), 2)
        p, v = platte()
        self.assertEqual(v.form().hinweise(), [])


if __name__ == "__main__":
    unittest.main()
