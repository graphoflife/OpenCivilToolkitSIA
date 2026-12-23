"""
Verbindungen: Schrauben und Kehlnaht gegen Zahlen von Hand, die Kräfte im
Schraubenbild im Gleichgewicht, und ein Fahnenblech, Nachweis um Nachweis von
Hand gerechnet. Eintrag, Aufbau und Seite prüft tests/test_verbindung_app.py.
"""

import math
import unittest

from opencivil.projekt import Projekt
from opencivil.verbindungen.gruppe import Schnittkraefte, Schraubenbild
from opencivil.verbindungen.mittel import kehlnaht
from opencivil.verbindungen.mittel.schraube import (
    Festigkeitsklasse, Scherfuge, Schraube, Schraubengroesse, beta_lang, lochleibung)
from tests.test_verbindung_app import anschluss, gerechnet, staende, urteile

G_M2 = 1.25
F_U = {"S235": 360e6, "S275": 430e6, "S355": 510e6}
F_Y = {"S235": 235e6, "S275": 275e6, "S355": 355e6}


class TestSchraube(unittest.TestCase):

    def test_abscheren_je_groesse(self):
        """F_v,Rd in kN nach (73) bis (75): Gewinde in 4.6, 8.8, 10.9, Schaft in 8.8, 10.9."""
        von_hand = {"M12": (16.2, 32.4, 33.7, 43.4, 54.3), "M16": (30.1, 60.3, 62.8, 77.2, 96.5),
                    "M20": (47.0, 94.1, 98.0, 120.6, 150.8),
                    "M24": (67.8, 135.6, 141.2, 173.7, 217.1),
                    "M27": (88.1, 176.3, 183.6, 219.9, 274.8)}
        wahl = [("4.6", "gewinde"), ("8.8", "gewinde"), ("10.9", "gewinde"),
                ("8.8", "schaft"), ("10.9", "schaft")]
        for groesse, zahlen in von_hand.items():
            for (klasse, fuge), zahl in zip(wahl, zahlen, strict=True):
                with self.subTest(groesse=groesse, klasse=klasse, fuge=fuge):
                    s = Schraube(Schraubengroesse(groesse), Festigkeitsklasse(klasse),
                                 Scherfuge(fuge))
                    self.assertAlmostEqual(
                        s.faktor * s.flaeche * s.klasse.f_ub * 1e6 / G_M2 / 1e3, zahl, delta=0.06)

    def test_lochleibung_mit_den_regelabstaenden(self):
        """F_b,Rd in kN nach (76) für 10 mm Blech."""
        von_hand = {"M12": (52.5, 62.7, 74.3), "M16": (76.2, 91.0, 107.9),
                    "M20": (89.0, 106.3, 126.1), "M24": (113.0, 135.0, 160.1),
                    "M27": (121.2, 144.7, 171.7)}
        for groesse, zahlen in von_hand.items():
            g = Schraubengroesse(groesse)
            for f_u, zahl in zip(F_U.values(), zahlen, strict=True):
                with self.subTest(groesse=groesse, f_u=f_u):
                    F = lochleibung(e=g.regel.e_1 * 1e-3, p=g.regel.p * 1e-3, d=g.d * 1e-3,
                                    d_0=g.d_0 * 1e-3, t=0.010, f_u=f_u, gamma_M2=G_M2)
                    self.assertAlmostEqual(F / 1e3, zahl, delta=0.06)

    def test_lochleibung_hat_eine_obere_grenze(self):
        F = lochleibung(e=0.5, p=None, d=0.020, d_0=0.022, t=0.010, f_u=360e6, gamma_M2=G_M2)
        self.assertAlmostEqual(F, 2.4 * 360e6 / G_M2 * 0.020 * 0.010)

    def test_ein_langer_anschluss_traegt_weniger(self):
        self.assertEqual(beta_lang(0.300, 0.020), 1.0)
        self.assertAlmostEqual(beta_lang(0.500, 0.020), 0.95)
        self.assertEqual(beta_lang(3.0, 0.020), 0.75)


class TestKehlnaht(unittest.TestCase):

    def test_widerstand_je_mm(self):
        """N/mm nach (87) und (88): Wurzel mit f_uE = 510, Schenkel in S235, S275, S355."""
        for a, wurzel, schenkel in ((3, 734, (638, 747, 964)), (4, 979, (851, 996, 1285)),
                                    (5, 1224, (1063, 1245, 1607)), (6, 1469, (1276, 1493, 1928)),
                                    (8, 1958, (1702, 1991, 2570))):
            with self.subTest(a=a):
                self.assertAlmostEqual(kehlnaht.wurzel(a * 1e-3, 510e6, G_M2) / 1e3, wurzel,
                                       delta=0.6)
                for f_y, zahl in zip(F_Y.values(), schenkel, strict=True):
                    self.assertAlmostEqual(kehlnaht.schenkel(a * 1e-3, f_y, G_M2) / 1e3, zahl,
                                           delta=0.6)

    def test_ab_wann_sie_so_stark_ist_wie_das_blech(self):
        for stahl, zahl in (("S235", 0.53), ("S275", 0.54), ("S355", 0.69)):
            with self.subTest(stahl):
                self.assertAlmostEqual(
                    kehlnaht.voll_ab(1.0, F_Y[stahl], 1.05, 510e6, G_M2), zahl, delta=0.006)


class TestSchraubenbild(unittest.TestCase):

    def test_im_gleichgewicht(self):
        """Die Kräfte der Schrauben geben zusammen N, V und M."""
        for reihen, spalten in ((2, 1), (3, 1), (4, 2), (7, 2)):
            for s in (Schnittkraefte(0.0, 100e3, 5e3), Schnittkraefte(-40e3, 80e3, 12e3),
                      Schnittkraefte(60e3, 0.0, 0.0)):
                with self.subTest(reihen=reihen, spalten=spalten, s=s):
                    k = Schraubenbild(reihen, spalten, 0.06, 0.06).kraefte(s)
                    self.assertAlmostEqual(sum(q.F_x for q in k), s.N, places=3)
                    self.assertAlmostEqual(sum(q.F_z for q in k), -s.V, places=3)
                    self.assertAlmostEqual(sum(q.x * q.F_z - q.z * q.F_x for q in k), s.M,
                                           places=3)

    def test_drei_schrauben_von_hand(self):
        """V = 100 kN am Arm 50 mm: 33.3 kN lotrecht und 5/0.12 = 41.7 kN waagrecht, zusammen 53.4 kN."""
        k = Schraubenbild(3, 1, 0.06, 0.0).groesste(Schnittkraefte(0.0, 100e3, 5e3))
        self.assertAlmostEqual(k.F, math.hypot(100.0 / 3.0, 5.0 / 0.12) * 1e3, places=3)
        self.assertAlmostEqual(k.F / 1e3, 53.4, delta=0.05)


class TestFahnenblech(unittest.TestCase):
    """
    IPE 300 an HEA 200, Fahnenblech 200 × 10, 3 × M20 8.8, Naht a = 6,
    alles S235, V = 100 kN.
    """

    def test_von_hand(self):
        """
        Die Ausnutzungen: Abscheren 53.4/94.1 = 0.57; Lochleibung im Steg,
        7.1 mm, (33.3/77.4)² + (41.7/63.2)² → 0.79; Blech 114.6/223.8 = 0.51;
        Naht 451/1276 = 0.35.
        """
        p, v = anschluss()
        ist = urteile(gerechnet(p), v)
        for name, ausnutzung in (("Abscheren der Schrauben", 0.57), ("Lochleibung", 0.79),
                                 ("Spannung im Blech", 0.51), ("Kehlnaht", 0.35)):
            with self.subTest(name):
                self.assertAlmostEqual(1.0 / ist[name], ausnutzung, delta=0.006)
        # V an den Löchern: der Block im Blech 248.8, das Blech netto 200.5, der Steg 207.0 kN.
        self.assertAlmostEqual(ist["Riss durch die Löcher"], 2.0, delta=0.02)

    def test_mehr_als_127_kN_traegt_er_nicht(self):
        for V, gut in ((126.0, True), (128.0, False)):
            with self.subTest(V=V):
                p, v = anschluss(V=V)
                self.assertEqual(min(urteile(gerechnet(p), v).values()) >= 1.0, gut)

    def test_das_gelenk_verteilt_das_moment(self):
        """An der Naht tragen die Schrauben V · z, in den Schrauben die Naht; «beides» beide."""
        je = {}
        for gelenk in ("beides", "naht", "schrauben"):
            p, v = anschluss(fahnenblech={"gelenk": gelenk})
            je[gelenk] = urteile(gerechnet(p), v)
        schrauben, naht = "Abscheren der Schrauben", "Kehlnaht"
        self.assertEqual(je["beides"][schrauben], je["naht"][schrauben])
        self.assertEqual(je["beides"][naht], je["schrauben"][naht])
        # Ohne Moment nur V: 94.1 · 3 / 100.
        self.assertAlmostEqual(je["schrauben"][schrauben], 2.82, delta=0.01)
        self.assertGreater(je["naht"][naht], je["beides"][naht])

    def test_das_vorzeichen_von_V_spielt_keine_rolle(self):
        p, v = anschluss(V=100.0)
        q, u = anschluss(V=-100.0)
        self.assertEqual(urteile(gerechnet(p), v), urteile(gerechnet(q), u))

    def test_unter_druck_bleibt_das_knicken_offen(self):
        """Das Blech rechnet unter Druck nicht «erfüllt»: das Knicken ist nicht geprüft."""
        p, v = anschluss(N=-20.0)
        offen = {n for n, stand in staende(gerechnet(p), v).items() if stand == "offen"}
        self.assertEqual(offen, {"Spannung im Blech"})
        p, v = anschluss(N=20.0)
        self.assertNotIn("offen", staende(gerechnet(p), v).values())

    def test_zu_schwaches_schweissgut_gibt_keine_naht(self):
        p, v = anschluss(fahnenblech={"f_uE": 300.0})
        self.assertEqual({n for n, stand in staende(gerechnet(p), v).items() if stand != "erfuellt"},
                         {"Kehlnaht"})

    def test_am_steg_bleibt_seine_biegung_offen(self):
        """Zug oder ein Moment biegt den Steg der Stütze quer: dafür gibt es keine Formel."""
        for N, gelenk, stand in ((0.0, "naht", "erfuellt"), (20.0, "naht", "offen"),
                                 (0.0, "schrauben", "offen")):
            with self.subTest(N=N, gelenk=gelenk):
                p, v = anschluss(N=N, traeger="IPE 200", tragend="HEA 300",
                                 fahnenblech={"anschluss": "stuetzensteg", "gelenk": gelenk,
                                              "g": 20.0, "schrauben": {"reihen": 2}})
                self.assertEqual(staende(gerechnet(p), v)["Steg am Blech"], stand)


if __name__ == "__main__":
    unittest.main()
