"""
Eine Stütze im Köcher gegen Zahlen, die von Hand gerechnet sind (nach Leonhardt
und Mönnig, aus dem Handbuch von FRILO; der Beton nach SIA 262:2025).
"""

import math
import unittest

from opencivil.projekt.projekt import Projekt
from opencivil.verbindungen.koecher import Koecher, Schalung, ausmitte, gleichgewicht, tiefenbeiwert
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile

TIEFE, FUSS, WAND = "Tiefe der Stütze im Köcher", "Druck unter dem Fuss der Stütze", "Druck der Stütze gegen den Köcher"
OBEN, UNTEN, QUER = "Ringe oben im Köcher", "Ringe unten im Köcher", "Biegung der Querwand"
STREBE, SENKRECHT = "Strebe in den Längswänden", "Senkrechte Stäbe des Köchers"

#: C30/37 und B500B, N/mm²; der Verguss mit f_ck = 30 N/mm² trägt 0.6 · 20.
F_CD, F_YD, F_M = 20.0, 500.0 / 1.15, 12.0


def koecher(V=30.0, N=-600.0, M=150.0, **felder):
    p = Projekt("Köcher")
    v = p.verbindung("Stütze", art="koecher", beton=p.beton("C30/37").kennung,
                     betonstahl=p.stahl("B500B").kennung, koecher=felder)
    v.kombination("GZT", V=V, N=N, M=M)
    return p, v


def rechne(**angaben):
    p, v = koecher(**angaben)
    return gerechnet(p), v


def grade(**angaben):
    return urteile(*rechne(**angaben))


def bild(schalung=Schalung.GLATT, t=0.95):
    return Koecher(h=0.4, b=0.4, t=t, d_w=0.25, t_m=0.075, schalung=schalung, n_o=4, n_u=4, D_r=0.014, c=0.035,
                   n_v=6, D_v=0.014)


def stab(D):
    return math.pi * D ** 2 / 4.0


class TestGleichgewicht(unittest.TestCase):

    def test_glatt_nach_der_quelle(self):
        """H_o = 1.5 · M/t + 1.25 · V, H_u = 1.5 · M/t + 0.25 · V."""
        s = gleichgewicht(bild(), 600e3, 30e3, 150e3)
        self.assertAlmostEqual(s.H_o, 1.5 * 150e3 / 0.95 + 1.25 * 30e3)
        self.assertAlmostEqual(s.H_u, 1.5 * 150e3 / 0.95 + 0.25 * 30e3)

    def test_rau_nach_der_quelle(self):
        """H_o = 1.2 · M/t + 1.2 · V, H_u = 1.2 · M/t + 0.2 · V."""
        s = gleichgewicht(bild(Schalung.RAU, 0.75), 600e3, 30e3, 150e3)
        self.assertAlmostEqual(s.H_o, 1.2 * 150e3 / 0.75 + 1.2 * 30e3)
        self.assertAlmostEqual(s.H_u, 1.2 * 150e3 / 0.75 + 0.2 * 30e3)

    def test_die_vorzeichen_zaehlen_nicht(self):
        self.assertEqual(gleichgewicht(bild(), 0.0, -30e3, 150e3), gleichgewicht(bild(), 0.0, 30e3, -150e3))

    def test_die_neigung_der_strebe(self):
        """tan α = z/(0.85 · a_0 − d_w/2), a_0 = 400 + 2 · (75 + 250) = 1050 mm."""
        self.assertAlmostEqual(bild().tan_alpha, (0.95 * 2.0 / 3.0) / (0.85 * 1.05 - 0.125))


class TestTiefe(unittest.TestCase):

    def test_zwischen_den_ausmitten(self):
        rau = bild(Schalung.RAU)
        for e, k in ((0.0, 1.5), (0.15, 1.5), (1.075, 1.75), (2.0, 2.0), (5.0, 2.0), (None, 2.0)):
            with self.subTest(e=e):
                self.assertAlmostEqual(tiefenbeiwert(rau, e), k)
                self.assertAlmostEqual(tiefenbeiwert(bild(), e), 1.4 * k)

    def test_ohne_normalkraft_ist_die_ausmitte_beliebig_gross(self):
        k = bild()
        self.assertIsNone(ausmitte(k, gleichgewicht(k, 0.0, 10e3, 20e3)))
        self.assertIsNone(ausmitte(k, gleichgewicht(k, -40e3, 0.0, 20e3)))
        self.assertEqual(ausmitte(k, gleichgewicht(k, 600e3, 0.0, 0.0)), 0.0)

    def test_der_nachweis(self):
        """M/(N · h) = 0.625: 1.4 · 1.628 · 400 = 912 mm."""
        k = 1.4 * (1.5 + 0.5 * (0.625 - 0.15) / 1.85)
        self.assertAlmostEqual(grade()[TIEFE], 950.0 / (k * 400.0), delta=0.006)

    def test_mindestens_500(self):
        self.assertAlmostEqual(grade(V=0.0, M=0.0, h=300.0, schalung="rau", t=600.0)[TIEFE], 600.0 / 500.0)


class TestVonHand(unittest.TestCase):

    H_o = 1.5 * 150.0 / 0.95 + 1.25 * 30.0
    H_u = H_o - 30.0

    def test_der_verguss(self):
        g = grade()
        self.assertAlmostEqual(g[FUSS], 0.4 * 0.4 * F_M * 1e3 / 600.0, delta=0.006)
        self.assertAlmostEqual(g[WAND], 0.4 * 0.95 / 3.0 * F_M * 1e3 / self.H_o, delta=0.006)

    def test_ein_fester_verguss_hilft_bis_zum_beton(self):
        """0.6 · f_cd von f_ck = 90 N/mm² liegt über den 20 N/mm² des Köchers."""
        self.assertAlmostEqual(grade(f_ckm=90.0)[FUSS], 0.16 * F_CD * 1e3 / 600.0, delta=0.006)

    def test_die_ringe(self):
        R = 2.0 * 4.0 * stab(14.0) * F_YD / 1e3
        g = grade()
        self.assertAlmostEqual(g[OBEN], R / self.H_o, delta=0.006)
        self.assertAlmostEqual(g[UNTEN], R / self.H_u, delta=0.006)

    def test_die_querwand(self):
        """H_o · b_0/8 mit b_0 = 1050 mm gegen vier Schenkel ⌀14 in einer Wand von 250 mm."""
        A = 4.0 * stab(14.0)
        d, x = 250.0 - 35.0 - 7.0, A * F_YD / (950.0 / 3.0 * F_CD)
        self.assertAlmostEqual(grade()[QUER], A * F_YD * (d - x / 2.0) / 1e6 / (self.H_o * 1.05 / 8.0), delta=0.006)

    def test_die_strebe_und_die_senkrechten(self):
        tan = (950.0 * 2.0 / 3.0) / (0.85 * 1050.0 - 125.0)
        cos = 1.0 / math.hypot(1.0, tan)
        g = grade()
        D_Rd = 2.0 * 250.0 * 950.0 / 3.0 * cos * 0.55 * F_CD / 1e3
        self.assertAlmostEqual(g[STREBE], D_Rd * cos / self.H_o, delta=0.006)
        self.assertAlmostEqual(g[SENKRECHT], 6.0 * stab(14.0) * F_YD / 1e3 / (self.H_o * tan), delta=0.006)


class TestWasNichtGeht(unittest.TestCase):

    def test_rau_braucht_unten_keine_ringe(self):
        s = staende(*rechne(schalung="rau", t=750.0))
        self.assertEqual(s.pop(UNTEN), "ohne")
        self.assertEqual(set(s.values()), {"erfuellt"})

    def test_eine_stuetze_die_nach_oben_zieht_bleibt_offen(self):
        s = staende(*rechne(N=40.0))
        self.assertEqual(s[FUSS], "offen")
        self.assertNotEqual(s[OBEN], "offen")

    def test_nur_druck(self):
        s = staende(*rechne(V=0.0, M=0.0))
        self.assertEqual({x for x, stand in s.items() if stand == "erfuellt"}, {TIEFE, FUSS})
        self.assertEqual(set(s.values()), {"erfuellt", "ohne"})

    def test_zu_viele_ringe_in_einer_duennen_wand(self):
        s = staende(*rechne(d_w=200.0, D_r=40.0, D_v=12.0, n_o=6, n_u=6, t=950.0))
        self.assertEqual(s[QUER], "verfehlt")

    def test_masse_die_nicht_passen(self):
        for felder, satz in (({"d_w": 100.0}, "d_w muss mindestens 112 mm sein"),
                             ({"n_o": 20}, "t muss mehr als 945 mm sein"),
                             ({"n_u": 20, "t": 900.0}, "t muss mehr als 945 mm sein")):
            with self.subTest(felder=felder):
                p, v = koecher(**{"t": 900.0, **felder})
                self.assertIn(satz, unfertig(p)[v.kennung][0])

    def test_dichte_ringe(self):
        """(950/3 − 35)/9 − 14 = 17 mm frei, es sollen 20 sein."""
        p, v = koecher(n_o=9)
        self.assertEqual(len(v.form().hinweise()), 1)
        p, v = koecher()
        self.assertEqual(v.form().hinweise(), [])


if __name__ == "__main__":
    unittest.main()
