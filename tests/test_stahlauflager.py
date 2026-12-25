"""
Ein Stahlträger auf Beton gegen Zahlen, die von Hand gerechnet sind (SIA 263:2013, SIA 262:2025).
"""

import math
import unittest

from opencivil.projekt.projekt import Projekt
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile

DRUCK, STEG, LAENGS = "Druck unter der Lagerplatte", "Steg über dem Auflager", "Kraft längs des Trägers"

#: 0.6 · f_cd des Mörtels mit f_ck = 50, und f_yd von S235, N/mm².
MOERTEL = 0.6 * (40.0 / 50.0) ** (1.0 / 3.0) * 50.0 / 1.5
F_YD = 235.0 / 1.05

#: Der IPE 300, mm.
H, B, T_W, T_F = 300.0, 150.0, 7.1, 10.7


def auflager(V=100.0, N=0.0, M=0.0, traeger="IPE 300", **felder):
    p = Projekt("Auflager")
    stahl = p.baustahl("S235").kennung
    v = p.verbindung("Wand", art="stahlauflager", traeger=traeger, stahl_traeger=stahl, stahl_blech=stahl,
                     beton=p.beton("C25/30").kennung, stahlauflager=felder)
    v.kombination("GZT", V=V, N=N, M=M)
    return p, v


def grade(**angaben):
    p, v = auflager(**angaben)
    return urteile(gerechnet(p), v)


def stand(**angaben):
    p, v = auflager(**angaben)
    return staende(gerechnet(p), v)


class TestDruck(unittest.TestCase):

    def test_flansch_und_platte_biegen_sich_neben_dem_steg_weg(self):
        """150 × 200 × 20: vorn 100 mm lang, t_w + 2c breit; der Mörtel ist schwächer als der Beton mit k_c."""
        c = math.sqrt((T_F ** 2 + 20.0 ** 2) * F_YD / (3.0 * MOERTEL))
        self.assertAlmostEqual(grade()[DRUCK], 100.0 * (T_W + 2.0 * c) * MOERTEL / 1e5, delta=0.01)

    def test_eine_dicke_platte_drueckt_auf_ganzer_breite(self):
        self.assertAlmostEqual(grade(t=80.0)[DRUCK], 100.0 * 200.0 * MOERTEL / 1e5, delta=0.02)

    def test_neben_dem_flansch_haelt_nur_die_platte(self):
        """Ein HEM 100 auf einer Platte von 2 mm und schwachem Mörtel: sie drückt b + 2c_p breit."""
        f = 0.6 * 20.0 / 1.5
        c_p = 2.0 * math.sqrt(F_YD / (3.0 * f))
        self.assertAlmostEqual(grade(V=20.0, traeger="HEM 100", t=2.0, f_ckm=20.0)[DRUCK],
                               100.0 * (106.0 + 2.0 * c_p) * f / 2e4, delta=0.01)

    def test_am_rand_zaehlt_der_beton_ohne_erhoehung(self):
        """a_R = 0: k_c = 1, f_cd = 16.7 N/mm² ist kleiner als der Mörtel."""
        f = 25.0 / 1.5
        c = math.sqrt((T_F ** 2 + 20.0 ** 2) * F_YD / (3.0 * f))
        self.assertAlmostEqual(grade(a_R=0.0)[DRUCK], 100.0 * (T_W + 2.0 * c) * f / 1e5, delta=0.01)

    def test_abheben_bleibt_offen(self):
        self.assertEqual(stand(V=-5.0), {DRUCK: "offen", STEG: "ohne", LAENGS: "ohne"})


class TestSteg(unittest.TestCase):

    def test_am_ende_des_traegers(self):
        """Der Steg weicht aus, bevor er fliesst: (15) mit fünf Sechsteln, die Kraft steht 100 mm vor dem Ende."""
        fliessen = (100.0 + 5.0 * T_F + 50.0) * T_W * F_YD / 1e3
        beta = (B / 2.0 / (5.0 * T_F)) ** 0.25 * math.sqrt(60.0 * T_W / (H - T_F)) * (1.0 + 100.0 / (H - T_F))
        weicht = 0.5 * T_W ** 2 * 235.0 * math.sqrt(210000.0 / 235.0 * T_F / T_W) * beta / 1.05 * (
            0.5 + 100.0 / H) / 1e3
        self.assertLess(weicht, fliessen)
        self.assertAlmostEqual(grade()[STEG], weicht / 100.0, delta=0.01)

    def test_mit_ueberstand_traegt_er_mehr(self):
        """Ab der halben Höhe hinter der Kraft gilt (15) ganz: dann fliesst er zuerst."""
        fliessen = (100.0 + 10.0 * T_F) * T_W * F_YD / 1e5
        self.assertAlmostEqual(grade(ue=60.0)[STEG], fliessen, delta=0.01)


class TestReibung(unittest.TestCase):

    def test_mit_der_auflagerkraft(self):
        """0.20 · 100 kN gegen 10 kN, in beiden Richtungen."""
        for N in (10.0, -10.0):
            self.assertAlmostEqual(grade(N=N)[LAENGS], 2.0, delta=0.01)
        self.assertEqual(stand()[LAENGS], "ohne")

    def test_ohne_auflagerkraft_haelt_nichts(self):
        self.assertEqual(stand(V=0.0, N=5.0), {DRUCK: "ohne", STEG: "ohne", LAENGS: "verfehlt"})


class TestMasse(unittest.TestCase):

    def test_was_nicht_passt_rechnet_nicht(self):
        for felder, satz in (({"a_R": 120.0}, "d muss mindestens 270 mm"), ({"B": 150.0}, "B muss mindestens 200 mm")):
            p, _ = auflager(**felder)
            (ist, falsch), = unfertig(p).values()
            self.assertIn(satz, ist)
            self.assertTrue(falsch)

    def test_kein_moment_und_kein_rohr(self):
        for angaben, satz in (({"M": 5.0}, "trägt keines"), ({"traeger": "RHS 100x100x5"}, "RHS 100x100x5")):
            p, _ = auflager(**angaben)
            (ist, falsch), = unfertig(p).values()
            self.assertIn(satz, ist)
            self.assertTrue(falsch)


if __name__ == "__main__":
    unittest.main()
